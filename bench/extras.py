import csv
import math
import os
import platform
import re
import resource
import signal
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Timer

import cases
import parity
import profiles
import slicers
from ci_plate import hardware, ticks
from gcode import digest
from run import models, prepare

MAC = platform.system() == 'Darwin'
CAP = 300
SLICERS = {
    'dev': ('PancakeSlicer', '0.6.2-dev', '3mf'),
    'low': ('PancakeSlicer', '0.6.2-dev (low-mem)', '3mf'),
    'prev': ('PancakeSlicer', '0.6.1-dev', '3mf'),
    'old': ('PancakeSlicer', '0.5.15', '3mf'),
    'bambu': ('Bambu Studio', '02.09.02.65', '3mf'),
    'super': ('SuperSlicer', '2.5.59.13', '3mf'),
    'gladius': ('Gladius', '0.3.0a', '3mf'),
    'macslice': ('MacSlice', '6185076', 'stl'),
    'mica': ('Mica', 'ff33da4', '3mf'),
    'three': ('Three_Slicer', '0.5.0', 'stl'),
    'orca': ('OrcaSlicer', '2.5.4', '3mf'),
    'prusa': ('PrusaSlicer', '2.9.8', '3mf'),
    'cura': ('CuraEngine', '5.14.1', 'stl'),
    'qidi': ('QIDI Studio', '2.07.02.73', '3mf'),
    'creality': ('Creality Print', '7.3.3', 'stl'),
    'elegoo': ('ElegooSlicer', '1.5.3.5', '3mf'),
    'goslice': ('GoSlice', '0.5.0', 'stl'),
}
PLATE = {'orca', 'bambu', 'qidi', 'creality', 'elegoo'}
MACHINE = ['os', 'arch', 'cpu', 'cores', 'ram_gib']
RESULT = ['wall_s', 'cpu_s', 'peak_rss_kib', 'steal_pct', 'exit', 'layers', 'extrusion_z_count', 'part_tops',
          'max_print_z_mm', 'filament_mm3', 'reported_mm3', 'moves', 'parts', 'expected_parts',
          'outside', 'half_turn', 'valid', 'parity', 'status', 'gcode_sha']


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
    if name == 'three':
        return ['node', '../bench/three.mjs', model, output]
    if name == 'goslice':
        return ['goslice/goslice', model, '-o', output, '--center', '175000_175000_0',
                '--layer-thickness', '200', '--initial-layer-thickness', '200', '--inset-count', '4',
                '--infill-percent', '40', '--number-top-layers', '4', '--number-bottom-layers', '4',
                '--skirt-count', '0']
    args = slicers.command(name, model, output, env)
    if name == 'creality':
        at = args.index('--orient')
        args = [args[0], '--cli', '--need-gcode-file', *args[1:at], *args[at + 4:]]
    if not MAC or name in ('dev', 'low', 'prev', 'old', 'mica', 'macslice'):
        return args
    if name == 'cura':
        env.pop('LD_LIBRARY_PATH', None)
        definitions = next(Path(name).rglob('fdmprinter.def.json'))
        env['CURA_ENGINE_SEARCH_PATH'] = str(definitions.parent.resolve())
        engine = next(Path(name).glob('*.app/Contents/Frameworks/CuraEngine'))
        return ['arch', '-arm64', engine, 'slice', '-j', definitions, *args[5:]]
    return [*app(name), *args[1:]]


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


def validate(output, name, folder, layer=0.2):
    with output.with_name('coverage').open('w') as errors:
        values = subprocess.check_output([Path('check-plate').resolve(), output.resolve(), str(layer)],
                                         cwd=folder, stderr=errors, text=True).split()
    layers, levels, top, volume, moves, parts, outside, tops = values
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
    valid = (0 <= int(layers) - int(levels) <= 1 and abs((int(layers) - int(tops)) * layer - height) <= layer + 0.01
             and abs(float(top) - height) <= layer + 0.01 and int(parts) == len(boxes) and outside == '0'
             and float(volume) > 0 and (reported is None or abs(float(volume) / reported - 1) < 0.02))
    return dict(layers=layers, extrusion_z_count=levels, part_tops=tops, max_print_z_mm=top, filament_mm3=volume,
                reported_mm3=reported and round(reported, 4), moves=moves, parts=parts,
                expected_parts=len(boxes), outside=outside, valid=valid, status='ok' if valid else 'invalid')


def show(output, row):
    print({key: row.get(key) for key in RESULT}, flush=True)
    for name in ('log', 'coverage'):
        path = output.with_name(name)
        if path.exists():
            print(path.read_bytes()[-2500:].decode(errors='replace'), flush=True)


def inspect(output, name, row, folder, layer):
    if not output:
        return
    try:
        if row['status'] == 'ok':
            row.update(status='invalid')
            row.update(validate(output, name, folder, layer), half_turn=False)
            if name == 'creality' and not row['valid']:
                result = validate(output, name, turned(folder), layer)
                if result['valid']:
                    row.update(result, half_turn=True)
        row['gcode_sha'] = digest(output)
    except Exception as error:
        print(repr(error), flush=True)
    if not row['valid']:
        show(output, row)


first, last = map(int, sys.argv[1].split('-')) if '-' in sys.argv[1] else [int(sys.argv[1])] * 2
names, plates = sys.argv[2].split(','), sys.argv[3:]
skip = set(os.environ.get('SKIP', '').split())
overlap = os.environ.get('OVERLAP', '').split()
prepare()
slicers.use('standard')
parity.build()
subprocess.run(['c++', '-O3', '-std=c++17', '../bench/plate_check.cpp', '-o', 'check-plate'], check=True)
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
    for trial in range(first, last + 1):
        for plate in plates:
            profile = cases.profile(plate)
            slicers.use(profile)
            layer = profiles.LAYERS.get(profile, 0.2)
            offset = (trial * 5 + cases.order(plate) * 3) % len(names)
            rows, outputs, folder = [], {}, cases.folder(plate)
            for position, name in enumerate(names[offset:] + names[:offset]):
                if f'{plate}:{name}' in skip:
                    continue
                title, version, fmt = SLICERS[name]
                row = dict(info, plate=plate, slicer=title, version=version, format=fmt, trial=trial, position=position,
                           valid=False, parity='not checked', status='setup failed')
                if name in ready:
                    try:
                        output, result = invoke(name, folder / f'plate.{fmt}', folder / name)
                        row.update(result)
                        if output.exists():
                            outputs[name] = output
                    except Exception as error:
                        print(repr(error), flush=True)
                        row['status'] = 'error'
                print(plate, trial, title, version, row.get('wall_s'), row.get('cpu_s'), row.get('peak_rss_kib', 0) // 1024, row['status'], flush=True)
                rows.append((name, row))
            with ThreadPoolExecutor(3) as pool:
                list(pool.map(lambda item: inspect(outputs.get(item[0]), *item, folder, layer), rows))
            files = {name: path for name, path in outputs.items() if path.exists()}
            started = time.time()
            tops = {name: int(row.get('part_tops') or 0) for name, row in rows}
            verdicts = parity.after(files, plate, plate in overlap and trial == first, tops)
            print('parity took', round(time.time() - started), 'seconds', flush=True)
            for name, row in rows:
                row['parity'] = verdicts.get(name, 'not checked')
                writer.writerow(row)
                failed = failed or not row['valid'] or row['parity'] != 'ok'
            f.flush()
            for name, path in files.items():
                if os.environ.get('KEEP') and plate in overlap and trial == first:
                    subprocess.run(['zstd', '-T0', '-q', path, '-o', keep / f'{plate}-{name}.gcode.zst'], check=True)
                path.unlink()
own = rss(resource.getrusage(resource.RUSAGE_SELF)) / 1024
print('runner itself peaked at', own, 'MiB', flush=True)
assert own < 64
sys.exit(failed)
