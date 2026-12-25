import csv
import json
import os
import subprocess
import sys
from pathlib import Path

import slicers
import winproc
from ci_plate import VERSIONS, fields
from gcode import digest
from plate import validate
from run import models, prepare
from slicers import PLATE

CAP = 300
PROGRAMS = {
    'dev': 'dev/resources/engine/nonplanar_slice_tool.exe',
    'low': 'dev/resources/engine/nonplanar_slice_tool.exe',
    'new': 'new/resources/engine/nonplanar_slice_tool.exe',
    'old': 'old/resources/engine/nonplanar_slice_tool.exe',
    'orca': 'orca/orca-slicer.exe',
    'bambu': 'bambu/bambu-studio.exe',
    'prusa': 'prusa/*/prusa-slicer-console.exe',
    'super': 'super/*/superslicer_console.exe',
    'cura': 'cura/CuraEngine.exe',
}

ORDER = os.environ['SLICERS'].split()


def powershell(script):
    return subprocess.check_output(['powershell', '-NoProfile', '-Command', script], text=True)


def hardware():
    info = json.loads(powershell(
        '$c = Get-CimInstance Win32_Processor | Select-Object -First 1;'
        '$m = Get-CimInstance Win32_ComputerSystem;'
        '@{name=$c.Name; cores=$c.NumberOfCores; threads=$c.NumberOfLogicalProcessors;'
        'memory=$m.TotalPhysicalMemory} | ConvertTo-Json'))
    return dict(cpu=info['name'].strip(), cores=os.cpu_count(),
                threads_per_core=info['threads'] // info['cores'], ram_gib=round(info['memory'] / 2**30, 1))


def command(name, model, output, env):
    program = next(Path().glob(PROGRAMS[name])).resolve()
    if name == 'cura':
        args = slicers.cura(model, output, env)
        definitions = program.parent / 'share/cura/resources/definitions'
        env['CURA_ENGINE_SEARCH_PATH'] = str(definitions)
        return [program, 'slice', '-j', definitions / 'fdmprinter.def.json', *args[5:]]
    if name in ('dev', 'low', 'new', 'old'):
        args = pancake(program.parent, model, output)
        if name == 'low':
            args.append('--low-memory')
        return [program, '--center', '175,175', *args]
    args = slicers.command(name, model, output, env)[1:]
    if name in PLATE:
        args[args.index('--arrange') + 1] = '0'
    if name == 'super':
        args.append('--dont-arrange')
    return [program, *args]


def pancake(engine, model, output):
    args = ['--profiles', engine / 'resources/profiles', '--printer', 'Voron 2.4 350 0.4 nozzle',
            '--process', '0.20mm Standard', '--filament', 'Generic PLA', '--force-planar']
    for key, value in json.loads(Path('../process.json').read_text()).items():
        if key not in {'type', 'name', 'compatible_printers', 'from', 'instantiation'}:
            args.extend(['--set', f'{key}={value}'])
    return [*args, '-o', output, model]


def invoke(name, model, directory):
    directory.mkdir(parents=True, exist_ok=True)
    output = directory / ('plate_1.gcode' if name in PLATE else 'p.gcode')
    output.unlink(missing_ok=True)
    env = os.environ.copy()
    args = list(map(str, command(name, model, output, env)))
    with (directory / 'log').open('wb') as log:
        result = winproc.run(args, log, env, CAP)
    code, expired = result.pop('code'), result.pop('expired')
    result['status'] = 'timeout' if expired else 'ok'
    if not expired and (code or not output.exists() or not output.stat().st_size):
        result['status'] = f'exit {code}'
    return output, result


def show(output):
    for name in ('log', 'coverage'):
        path = output.with_name(name)
        if path.exists():
            print(path.read_bytes()[-3000:].decode(errors='replace'), flush=True)


def measure(plate, name, trial, position, machine):
    folder = Path('nine') / str(plate)
    fmt = 'stl' if name == 'cura' else '3mf'
    row = dict(plate=plate, slicer=name, version=VERSIONS.get(name, '0.6.1-dev (low-mem)'), format=fmt, trial=trial,
               position=position, valid=False, **machine)
    output = folder / name / 'p.gcode'
    try:
        output, result = invoke(name, folder / f'plate.{fmt}', folder / name)
        row.update(result)
        if row['status'] == 'ok':
            row.update(validate(output, name, folder))
            if not row['valid']:
                row['status'] = 'invalid'
    except Exception as error:
        row['status'] = 'error'
        print(repr(error), flush=True)
    if not row['valid']:
        print(row, flush=True)
        show(output)
    if name in ('dev', 'low', 'new', 'old', 'orca') and output.exists():
        row['gcode_sha'] = digest(output)
    output.unlink(missing_ok=True)
    print(plate, trial, name, row.get('wall_s'), row.get('cpu_s'), row.get('peak_rss_kib'), row['status'], flush=True)
    return row


if __name__ == '__main__':
    trial = int(sys.argv[1])
    plates = list(map(int, sys.argv[2:]))
    prepare()
    subprocess.run(['g++', '-O3', '-static', '../plate_check.cpp', '-o', 'check-plate.exe'], check=True)
    os.replace('check-plate.exe', 'check-plate')
    machine = hardware()
    print(machine, flush=True)
    print('Defender realtime off:', powershell('(Get-MpPreference).DisableRealtimeMonitoring').strip(), flush=True)
    with open('memtest', 'wb') as log:
        test = winproc.run([sys.executable, '-c', "b = bytearray(b'x') * (300 << 20)"], log, os.environ.copy(), CAP)
    print('300 MiB test process reads', test['peak_rss_kib'] / 1024, 'MiB', test, flush=True)
    assert test['code'] == 0 and 300 <= test['peak_rss_kib'] / 1024 < 330
    small = models()[0]
    for name in ORDER:
        try:
            output, result = invoke(name, small, Path('warm') / name)
            print('warmup', name, result, flush=True)
            if result['status'] != 'ok':
                show(output)
        except Exception as error:
            print('warmup', name, repr(error), flush=True)
    failed = []
    with open('fast.csv', 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=[*fields(machine), 'processes', 'status', 'gcode_sha'], lineterminator='\n')
        writer.writeheader()
        for plate in plates:
            offset = (trial * 3 + plate * 2) % len(ORDER)
            for position, name in enumerate(ORDER[offset:] + ORDER[:offset]):
                row = measure(plate, name, trial, position, machine)
                if not row['valid']:
                    failed.append((plate, name, row['status']))
                writer.writerow(row)
                f.flush()
    if failed:
        sys.exit(f'Failed: {failed}')
