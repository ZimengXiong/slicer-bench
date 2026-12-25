import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from slicers import CONFIGS, META

ROOT = Path(__file__).resolve().parent
NAMES = {
    'dev': 'PancakeSlicer 0.6.1-dev', 'low': 'PancakeSlicer 0.6.1-dev --low-memory', 'new': 'PancakeSlicer 0.6.0',
    'old': 'PancakeSlicer 0.5.15', 'orca': 'OrcaSlicer', 'bambu': 'Bambu Studio', 'prusa': 'PrusaSlicer',
    'super': 'SuperSlicer', 'mica': 'Mica', 'cura': 'CuraEngine', 'macslice': 'MacSlice', 'gladius': 'Gladius',
}
SHARED = ['machine.json', 'process.json', 'filament.json']
FILES = {
    'dev': SHARED, 'low': SHARED, 'new': SHARED, 'old': SHARED, 'orca': SHARED,
    'bambu': ['machine.json', 'process-bambu.json', 'filament.json'],
    'prusa': ['prusa.ini'], 'super': ['super.ini'], 'mica': ['prusa.ini', 'mica.ini'],
}
EXPECT = {'outer': (0.42, 120, 3000), 'inner': (0.45, 200, 5000), 'solid': (0.45, 200, 5000),
          'sparse': (0.45, 200, 5000), 'travel': (0, 350, 7000)}


def wanted(name):
    found = {}
    for file in FILES.get(name, []):
        raw = (CONFIGS / file).read_text()
        if file.endswith('.json'):
            pairs = json.loads(raw).items()
        else:
            pairs = ([part.strip() for part in line.split('=', 1)] for line in raw.splitlines())
        found.update({k: ','.join(v) if isinstance(v, list) else str(v) for k, v in pairs if k not in META})
    return found


def reported(path):
    with path.open('rb') as f:
        raw = f.read(1 << 20)
        f.seek(max(0, path.stat().st_size - (1 << 20)))
        raw += f.read()
    text = raw.decode(errors='replace')
    found = re.search(r'; estimated printing time \(normal mode\) = ([^\r\n]+)', text)
    seconds = re.search(r';TIME:([\d.]+)', text)
    estimate = 0
    if found:
        estimate = sum(int(n) * dict(d=86400, h=3600, m=60, s=1)[u] for n, u in re.findall(r'(\d+)([dhms])', found[1]))
    elif seconds:
        estimate = float(seconds[1])
    return dict(re.findall(r'^; ([a-z_0-9]+) = ([^\r\n]*)', text, re.M)), estimate


def same(a, b):
    a, b = (v.strip().strip('"').replace('disabled', '0') for v in (a, b))
    try:
        return a == b or float(a) == float(b)
    except ValueError:
        return False


def clock(seconds):
    return f'{int(seconds // 3600)}h {round(seconds % 3600 / 60):02d}m' if seconds else 'none'


def measure(plate, name, folder):
    paths = [folder / f'{plate}-{n}.gcode' for n in (name, 'orca', 'prusa')]
    row = json.loads(subprocess.check_output([ROOT / 'work/parity', *paths], text=True))
    config, row['own_seconds'] = reported(paths[0])
    row['ignored'] = [f'{k}: asked {v}, got {config[k]}' for k, v in wanted(name).items()
                      if k in config and not same(v, config[k])]
    row['unknown'] = [k for k in wanted(name) if k not in config]
    return row


def problems(name, row, base):
    found = list(row['ignored'])
    if name == 'gladius':
        return found
    for key in ('layers', 'max_z'):
        if row[key] != base[key]:
            found.append(f'{key} {row[key]}, OrcaSlicer {base[key]}')
    if abs(row['filament_mm3'] / base['filament_mm3'] - 1) > 0.03:
        found.append(f"filament {row['filament_mm3']:.0f} mm3, OrcaSlicer {base['filament_mm3']:.0f}")
    for role, limits in EXPECT.items():
        for key, limit in zip(('width', 'speed', 'accel'), limits):
            if abs(row['roles'][role][key] - limit) > max(0.03 * limit, 1e-9) and not (role == 'solid' and key == 'width'):
                found.append(f"{role} {key} {row['roles'][role][key]}, expected {limit}")
    if min(o['slice'] for o in row['overlap']) < 0.995:
        found.append(f"slice overlap {row['overlap']}")
    return found


if __name__ == '__main__':
    folder = Path(sys.argv[1]).resolve()
    subprocess.run(['c++' if os.name != 'nt' else 'g++', '-O3', '-std=c++17', ROOT / 'parity.cpp', '-o', ROOT / 'work/parity'], check=True)
    jobs = sorted((path.stem.split('-') for path in folder.glob('*.gcode')), key=lambda j: (int(j[0]), list(NAMES).index(j[1])))
    with ThreadPoolExecutor(3) as pool:
        rows = dict(zip(map(tuple, jobs), pool.map(lambda job: measure(*job, folder), jobs)))
    (ROOT / 'work/parity.json').write_text(json.dumps({'-'.join(k): v for k, v in rows.items()}, indent=1))
    failed = []
    for plate in dict.fromkeys(p for p, _ in rows):
        base = rows[plate, 'orca']
        print(f'## Plate {plate}\n')
        print('| Slicer | Layers | Top | Filament | vs Orca | Extrusion moves | Print time, same planner | Own estimate '
              '| Outer wall width | Slice overlap Orca | Slice overlap Prusa | Bead overlap Orca |')
        print('| --- |' + ' ---: |' * 11)
        for (p, name), row in rows.items():
            if p != plate:
                continue
            outer = row['roles'].get('outer', {}).get('width', 0)
            orca, prusa = row['overlap']
            print(f"| {NAMES[name]} | {row['layers']} | {row['max_z']:.1f} mm | {row['filament_mm3'] * 1.24 / 1000:.2f} g "
                  f"| {100 * (row['filament_mm3'] / base['filament_mm3'] - 1):+.2f}% | {row['moves']:,} | {clock(row['seconds'])} "
                  f"| {clock(row['own_seconds'])} | {outer:.3f} mm | {100 * orca['slice']:.2f}% | {100 * prusa['slice']:.2f}% "
                  f"| {'none' if name == 'gladius' else format(100 * orca['shell'], '.2f') + '%'} |")
            failed += [f'plate {plate} {NAMES[name]}: {problem}' for problem in problems(name, row, base)]
        print()
    for name in dict.fromkeys(n for _, n in rows):
        unknown = next(row['unknown'] for (_, n), row in rows.items() if n == name)
        if unknown:
            print(f"{NAMES[name]} does not write back: {', '.join(unknown)}\n")
    print('\n'.join(failed) or 'Every slicer matches the shared settings.')
    sys.exit(bool(failed))
