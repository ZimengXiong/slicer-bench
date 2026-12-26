import csv
import os
import re
import subprocess
import sys
from pathlib import Path

from plate import invoke, validate
from run import prepare
from slicers import CI, ORIGINAL

VERSIONS = ORIGINAL | CI
ORDER = ['old', 'orca', 'prusa', 'cura', 'bambu', 'super', 'gladius']


def hardware():
    text = subprocess.check_output(['lscpu'], text=True, env=os.environ | {'LC_ALL': 'C'})
    info = {key.strip(): value.strip() for key, _, value in (line.partition(':') for line in text.splitlines())}
    memory = int(re.search(r'MemTotal:\s+(\d+)', Path('/proc/meminfo').read_text())[1])
    return dict(cpu=info['Model name'], cores=os.cpu_count(),
                threads_per_core=info['Thread(s) per core'], ram_gib=round(memory / 2**20, 1))


def ticks():
    values = list(map(int, Path('/proc/stat').read_text().split('\n')[0].split()[1:9]))
    return values[7], sum(values)


def fields(machine):
    return ['plate', 'slicer', 'version', 'format', 'trial', 'position', *machine, 'wall_s',
            'model_to_gcode_s', 'pre_open_s', 'cpu_s', 'peak_rss_kib', 'steal_pct', 'layers',
            'extrusion_z_count', 'part_tops', 'max_print_z_mm', 'filament_mm3', 'reported_mm3', 'moves',
            'parts', 'outside', 'valid']


def measure(plate, name, trial, position, machine):
    folder = Path('nine') / str(plate)
    fmt = 'stl' if name == 'cura' else '3mf'
    row = dict(plate=plate, slicer=name, version=VERSIONS[name], format=fmt,
               trial=trial, position=position, valid=False, **machine)
    steal, total = ticks()
    try:
        output, wall, cpu, rss, startup, elapsed = invoke(name, fmt, trial, folder)
        after, end = ticks()
        row.update(wall_s=wall, model_to_gcode_s=elapsed, pre_open_s=startup,
                   cpu_s=round(cpu, 6), peak_rss_kib=rss,
                   steal_pct=round(100 * (after - steal) / max(1, end - total), 3))
        row.update(validate(output, name, folder))
        output.unlink()
    except Exception as error:
        print(repr(error), flush=True)
    if not row['valid']:
        log = folder / fmt / name / str(trial) / 'log'
        if log.exists():
            print(log.read_bytes()[-3000:].decode(errors='replace'), flush=True)
    print(plate, trial, name, row.get('wall_s'), row.get('cpu_s'), row.get('steal_pct'), row['valid'], flush=True)
    return row


def start():
    prepare()
    subprocess.run(['g++', '-O3', '../bench/plate_check.cpp', '-o', 'check-plate'], check=True)
    machine = hardware()
    print(machine, flush=True)
    return machine


if __name__ == '__main__':
    plate = int(sys.argv[1])
    machine = start()
    failed = []
    with open(f'plate-{plate}.csv', 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields(machine), lineterminator='\n')
        writer.writeheader()
        for trial in range(4):
            offset = (trial * 2 + plate - 1) % len(ORDER)
            for position, name in enumerate(ORDER[offset:] + ORDER[:offset]):
                row = measure(plate, name, trial, position, machine)
                if not row['valid']:
                    failed.append((name, trial))
                writer.writerow(row)
                f.flush()
    if failed:
        sys.exit(f'Failed: {failed}')
