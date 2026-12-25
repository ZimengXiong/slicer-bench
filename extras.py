import csv
import json
import math
import os
import platform
import re
import resource
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path
from threading import Timer

import slicers
from ci_plate import hardware, ticks
from gcode import digest
from run import models, prepare

MAC = platform.system() == 'Darwin'
CAP = 300
SLICERS = {
    'dev': ('PancakeSlicer', '0.6.1-dev', '3mf'),
    'low': ('PancakeSlicer', '0.6.1-dev (low-mem)', '3mf'),
    'new': ('PancakeSlicer', '0.6.0', '3mf'),
    'old': ('PancakeSlicer', '0.5.15', '3mf'),
    'bambu': ('Bambu Studio', '02.09.02.65', '3mf'),
    'super': ('SuperSlicer', '2.5.59.13', '3mf'),
    'gladius': ('Gladius', '0.3.0a', '3mf'),
    'macslice': ('MacSlice', '6185076', 'stl'),
    'mica': ('Mica', 'ff33da4', '3mf'),
    'three': ('Three_Slicer', '0.5.0', 'stl'),
    'orca': ('OrcaSlicer', '2.5.4', '3mf'),
    'prusa': ('PrusaSlicer', '2.9.8' if MAC else '2.8.1', '3mf'),
    'cura': ('CuraEngine', '5.14.1', 'stl'),
    'qidi': ('QIDI Studio', '2.07.02.73', '3mf'),
    'creality': ('Creality Print', '7.3.3', 'stl'),
    'elegoo': ('ElegooSlicer', '1.5.3.5', '3mf'),
    'goslice': ('GoSlice', '0.5.0', 'stl'),
}
PLATE = {'orca', 'bambu', 'qidi', 'creality', 'elegoo'}
MACHINE = ['os', 'arch', 'cpu', 'cores', 'ram_gib']
RESULT = ['wall_s', 'cpu_s', 'peak_rss_kib', 'steal_pct', 'exit', 'layers', 'extrusion_z_count',
          'max_print_z_mm', 'filament_mm3', 'reported_mm3', 'moves', 'parts', 'expected_parts',
          'outside', 'half_turn', 'valid', 'status', 'gcode_sha']


def sysctl(key):
    return subprocess.check_output(['sysctl', '-n', key], text=True).strip()


def machine():
    if MAC:
        info = dict(cpu=sysctl('machdep.cpu.brand_string'), cores=os.cpu_count(),
                    ram_gib=round(int(sysctl('hw.memsize')) / 2**30, 1))
    else:
        info = hardware()
    info.update(os='macos-15' if MAC else 'ubuntu-24.04', arch=platform.machine())
    return {key: info[key] for key in MACHINE}


def app(name):
    if not MAC:
        return [f'{name}/squashfs-root/AppRun']
    found = [p for p in Path(name).glob('*.app/Contents/MacOS/*')
             if re.fullmatch(r'(Orca|Prusa|Elegoo|Super)Slicer|(Bambu|QIDI)Studio|CrealityPrint', p.name)]
    return ['arch', '-arm64', found[0]]


def command(name, model, output, env):
    if name in ('dev', 'low', 'new', 'old'):
        engine = next(p for p in Path('dev' if name == 'low' else name).rglob('nonplanar_slice_tool') if p.is_file()).parent
        args = [engine / 'nonplanar_slice_tool', '--center', '175,175',
                '--profiles', engine / 'resources/profiles',
                '--printer', 'Voron 2.4 350 0.4 nozzle', '--process', '0.20mm Standard',
                '--filament', 'Generic PLA', '--force-planar']
        for key, value in json.loads(Path('../process.json').read_text()).items():
            if key not in {'type', 'name', 'compatible_printers', 'from', 'instantiation'}:
                args.extend(['--set', f'{key}={value}'])
        if name == 'low':
            args.append('--low-memory')
        return [*args, '-o', output, model]
    if name == 'macslice':
        args = ['macslice-built/macslice', 'slice', model, '-o', output,
                '--printer', 'voron-24-350', '--filament', 'pla', '--process', 'std-020']
        for setting in ['layerHeight=0.2', 'firstLayerHeight=0.2', 'wallCount=4', 'topLayers=4',
                        'bottomLayers=4', 'infillDensity=40', 'infillPattern=gyroid',
                        'supportEnabled=false', 'skirtLoops=0', 'brimWidth=0']:
            args.extend(['--set', f'process.{setting}'])
        return args
    if name == 'mica':
        args = ['mica-built/mica', 'slice', model, '-o', output]
        for setting in ['bed_shape=0x0,350x0,350x350,0x350', 'layer_height=0.2', 'first_layer_height=0.2',
                        'perimeters=4', 'fill_density=40%', 'fill_pattern=gyroid', 'support_material=0',
                        'skirts=0', 'top_solid_layers=4', 'bottom_solid_layers=4']:
            args.extend(['--set', setting])
        return args
    if name == 'three':
        return ['node', '../three.mjs', model, output]
    if name == 'goslice':
        return ['goslice/goslice', model, '-o', output, '--center', '175000_175000_0',
                '--layer-thickness', '200', '--initial-layer-thickness', '200', '--inset-count', '4',
                '--infill-percent', '40', '--number-top-layers', '4', '--number-bottom-layers', '4',
                '--skirt-count', '0']
    if name == 'cura':
        args = slicers.cura(model, output, env)
        if not MAC:
            return args
        env.pop('LD_LIBRARY_PATH', None)
        definitions = next(Path(name).rglob('fdmprinter.def.json'))
        env['CURA_ENGINE_SEARCH_PATH'] = str(definitions.parent.resolve())
        engine = next(Path(name).glob('*.app/Contents/Frameworks/CuraEngine'))
        return ['arch', '-arm64', engine, 'slice', '-j', definitions, *args[5:]]
    if name in PLATE:
        extra = ['--cli', '--need-gcode-file'] if name == 'creality' else ['--orient', '0', '--arrange', '0']
        return [*app(name), *extra, '--load-settings', '../machine.json;../process.json', '--slice', '0',
                '--outputdir', output.parent.resolve(), model]
    args = slicers.command(name, model, output, env)
    if name == 'super':
        args.append('--dont-arrange')
    return [*app(name), *args[1:]] if MAC else args


def rss(usage):
    return usage.ru_maxrss // (1024 if MAC else 1)


def invoke(name, model, directory):
    directory.mkdir(parents=True, exist_ok=True)
    output = directory / ('plate_1.gcode' if name in PLATE else 'p.gcode')
    output.unlink(missing_ok=True)
    env = os.environ.copy()
    args = command(name, model, output, env)
    steal, total = (0, 0) if MAC else ticks()
    with (directory / 'log').open('wb') as log:
        start = time.perf_counter_ns()
        proc = subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=log, stderr=log, env=env,
                                start_new_session=True)
        expired = []

        def stop():
            expired.append(True)
            os.killpg(proc.pid, signal.SIGKILL)

        timer = Timer(CAP, stop)
        timer.start()
        _, status, usage = os.wait4(proc.pid, 0)
        wall = (time.perf_counter_ns() - start) / 1e9
        timer.cancel()
        proc.returncode = os.waitstatus_to_exitcode(status)
    row = dict(wall_s=round(wall, 6), cpu_s=round(usage.ru_utime + usage.ru_stime, 6),
               peak_rss_kib=rss(usage), exit=proc.returncode, valid=False)
    if not MAC:
        after, end = ticks()
        row['steal_pct'] = round(100 * (after - steal) / max(1, end - total), 3)
    row['status'] = 'timeout' if expired else 'ok'
    if not expired and (proc.returncode or not output.exists() or not output.stat().st_size):
        row['status'] = 'error'
    return output, row


def turned(folder):
    boxes = [list(map(float, line.split())) for line in (folder / 'boxes.txt').read_text().splitlines()]
    target = folder / 'turned'
    target.mkdir(exist_ok=True)
    (target / 'boxes.txt').write_text(''.join(
        f'{350 - right} {350 - top} {350 - left} {350 - bottom} {height}\n'
        for left, bottom, right, top, height in boxes))
    return target


def validate(output, name, folder):
    with output.with_name('coverage').open('w') as errors:
        values = subprocess.check_output([Path('check-plate').resolve(), output.resolve()],
                                         cwd=folder, stderr=errors, text=True).split()
    layers, levels, top, volume, moves, parts, outside = values
    with output.open('rb') as f:
        raw = f.read(262144)
        f.seek(max(0, output.stat().st_size - 262144))
        raw += f.read()
    reported = None
    if name == 'cura':
        log = output.with_name('log').read_bytes()
        reported = float(re.search(rb'Filament \(mm\^3\): ([0-9.eE+-]+)', log)[1])
    elif name not in ('goslice', 'gladius'):
        found = re.search(rb'; (?:filament used \[mm\] =|total filament length \[mm\] :|filament used:) ([\d.]+)', raw)
        reported = float(found[1]) * math.pi * 0.875**2
    boxes = (folder / 'boxes.txt').read_text().splitlines()
    height = max(float(box.split()[-1]) for box in boxes)
    valid = (layers == levels and abs(int(layers) * 0.2 - height) <= 0.21
             and abs(float(top) - height) <= 0.21 and int(parts) == len(boxes) and outside == '0'
             and float(volume) > 0 and (reported is None or abs(float(volume) / reported - 1) < 0.02))
    return dict(layers=layers, extrusion_z_count=levels, max_print_z_mm=top, filament_mm3=volume,
                reported_mm3=reported and round(reported, 4), moves=moves, parts=parts,
                expected_parts=len(boxes), outside=outside, valid=valid, status='ok' if valid else 'invalid')


def show(output, row):
    print({key: row.get(key) for key in RESULT}, flush=True)
    for name in ('log', 'coverage'):
        path = output.with_name(name)
        if path.exists():
            print(path.read_bytes()[-2500:].decode(errors='replace'), flush=True)


trial, names, plates = int(sys.argv[1]), sys.argv[2].split(','), list(map(int, sys.argv[3:]))
prepare()
subprocess.run(['c++', '-O3', '-std=c++17', '../plate_check.cpp', '-o', 'check-plate'], check=True)
info = machine()
print(info, flush=True)
ready = [name for name in names if Path(f'{name}.ready').exists()]
proc = subprocess.Popen([sys.executable, '-c', "b = bytearray(b'x') * (300 << 20)"])
_, status, usage = os.wait4(proc.pid, 0)
print('300 MiB test process reads', rss(usage) / 1024, 'MiB', flush=True)
assert status == 0 and 300 <= rss(usage) / 1024 < 330
small = models()[0]
for name in ready:
    try:
        output, row = invoke(name, small, Path('warm') / name)
        print('warmup', name, row['wall_s'], row['status'], flush=True)
        if row['status'] != 'ok':
            show(output, row)
    except Exception as error:
        print('warmup', name, repr(error), flush=True)
failed = False
keep = Path('keep')
keep.mkdir(exist_ok=True)
with open('extras.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=[*MACHINE, 'plate', 'slicer', 'version', 'format', 'trial', 'position', *RESULT],
                            lineterminator='\n')
    writer.writeheader()
    for plate in plates:
        offset = (trial * 5 + plate * 3) % len(names)
        for position, name in enumerate(names[offset:] + names[:offset]):
            title, version, fmt = SLICERS[name]
            row = dict(info, plate=plate, slicer=title, version=version, format=fmt, trial=trial, position=position,
                       valid=False, status='setup failed')
            if name in ready:
                folder = Path('nine') / str(plate)
                try:
                    output, result = invoke(name, folder / f'plate.{fmt}', folder / name)
                    row.update(result)
                    if row['status'] == 'ok':
                        row.update(valid=False, status='invalid')
                        row.update(validate(output, name, folder), half_turn=False)
                        if name == 'creality' and not row['valid']:
                            result = validate(output, name, turned(folder))
                            if result['valid']:
                                row.update(result, half_turn=True)
                    if name in ('dev', 'low', 'new', 'old', 'orca') and output.exists():
                        row['gcode_sha'] = digest(output)
                        if os.environ.get('KEEP'):
                            shutil.copy(output, keep / f'{plate}-{name}.gcode')
                    if not row['valid']:
                        show(output, row)
                    output.unlink(missing_ok=True)
                except Exception as error:
                    print(repr(error), flush=True)
                    if row['status'] == 'setup failed':
                        row['status'] = 'error'
            print(plate, trial, title, version, row.get('wall_s'), row.get('cpu_s'), row['status'], flush=True)
            writer.writerow(row)
            f.flush()
            failed = failed or not row['valid']
own = rss(resource.getrusage(resource.RUSAGE_SELF)) / 1024
print('runner itself peaked at', own, 'MiB', flush=True)
assert own < 64
sys.exit(failed)
