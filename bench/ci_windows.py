import csv
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cases
import parity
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
    'prev': 'prev/resources/engine/nonplanar_slice_tool.exe',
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
    args = slicers.command(name, model, output, env)
    if name == 'cura':
        definitions = program.parent / 'share/cura/resources/definitions'
        env['CURA_ENGINE_SEARCH_PATH'] = str(definitions)
        return [program, 'slice', '-j', definitions / 'fdmprinter.def.json', *args[5:]]
    return [program, *args[1:]]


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


def measure(plate, name, trial, position, machine, files):
    folder = cases.folder(plate)
    fmt = 'stl' if name == 'cura' else '3mf'
    row = dict(plate=plate, slicer=name, version=VERSIONS.get(name, '0.6.2-dev (low-mem)'), format=fmt, trial=trial,
               position=position, valid=False, parity='not checked', **machine)
    try:
        output, result = invoke(name, folder / f'plate.{fmt}', folder / name)
        row.update(result)
        if output.exists():
            files[name] = output
    except Exception as error:
        row['status'] = 'error'
        print(repr(error), flush=True)
    print(plate, trial, name, row.get('wall_s'), row.get('cpu_s'), row.get('peak_rss_kib'), row['status'], flush=True)
    return row


def inspect(row, files, folder):
    output = files.get(row['slicer'])
    if not output:
        return
    try:
        if row['status'] == 'ok':
            row['status'] = 'invalid'
            row.update(validate(output, row['slicer'], folder))
            if row['valid']:
                row['status'] = 'ok'
        row['gcode_sha'] = digest(output)
    except Exception as error:
        print(repr(error), flush=True)
    if not row['valid']:
        print(row, flush=True)
        show(output)


if __name__ == '__main__':
    trial = int(sys.argv[1])
    plates = sys.argv[2:]
    overlap = os.environ.get('OVERLAP', '').split()
    prepare()
    slicers.use('standard')
    parity.build()
    subprocess.run(['g++', '-O3', '-static', '../bench/plate_check.cpp', '-o', 'check-plate.exe'], check=True)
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
        writer = csv.DictWriter(f, fieldnames=[*fields(machine), 'processes', 'parity', 'status', 'gcode_sha'], lineterminator='\n')
        writer.writeheader()
        for plate in plates:
            offset = (trial * 3 + int(plate) * 2) % len(ORDER)
            files = {}
            rows = [measure(plate, name, trial, position, machine, files) for position, name in enumerate(ORDER[offset:] + ORDER[:offset])]
            with ThreadPoolExecutor(3) as pool:
                list(pool.map(lambda row: inspect(row, files, cases.folder(plate)), rows))
            verdicts = parity.after(files, plate, plate in overlap, {row['slicer']: int(row.get('part_tops') or 0) for row in rows})
            for row in rows:
                row['parity'] = verdicts.get(row['slicer'], 'not checked')
                if not row['valid'] or row['parity'] != 'ok':
                    failed.append((plate, row['slicer'], row['status'], row['parity']))
                writer.writerow(row)
            f.flush()
            for path in files.values():
                path.unlink()
    if failed:
        sys.exit(f'Failed: {failed}')
