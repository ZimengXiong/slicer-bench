import json
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import slicers
from cases import CASES, profile
from profiles import LAYERS
from slicers import META

ROOT = Path(__file__).resolve().parents[1]
NAMES = {
    'dev': 'PancakeSlicer 0.6.2-dev', 'low': 'PancakeSlicer 0.6.2-dev --low-memory', 'prev': 'PancakeSlicer 0.6.1-dev',
    'old': 'PancakeSlicer 0.5.15', 'orca': 'OrcaSlicer', 'bambu': 'Bambu Studio', 'prusa': 'PrusaSlicer',
    'super': 'SuperSlicer', 'mica': 'Mica', 'cura': 'CuraEngine', 'macslice': 'MacSlice', 'gladius': 'Gladius',
}
SHARED = ['machine.json', 'process.json', 'filament.json']
FILES = {
    'dev': SHARED, 'low': SHARED, 'prev': SHARED, 'old': SHARED, 'orca': SHARED,
    'bambu': ['machine.json', 'process-bambu.json', 'filament.json'],
    'prusa': ['prusa.ini'], 'super': ['super.ini'], 'mica': ['prusa.ini', 'mica.ini'],
}
EXPECT = {'outer': (0.42, 120, 3000), 'inner': (0.45, 200, 5000), 'solid': (0.45, 200, 5000),
          'sparse': (0.45, 200, 5000), 'travel': (0, 350, 7000)}

SHARES = {'outer': 'at_120', 'inner': 'at_200', 'sparse': 'at_200'}
SHARE = 0.97
LIMITS = {'cura': (0.07, 0.98), 'mica': (0.03, 0.99)}


def wanted(name):
    found = {}
    for file in FILES.get(name, []):
        raw = (slicers.CONFIGS / file).read_text()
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


def measure(path, name, layer, others=()):
    row = json.loads(subprocess.check_output([ROOT / 'work/parity', str(layer), path, *others], text=True))
    config, row['own_seconds'] = reported(path)
    row['ignored'] = [f'{k}: asked {v}, got {config[k]}' for k, v in wanted(name).items()
                      if k in config and not same(v, config[k])]
    row['unknown'] = [k for k in wanted(name) if k not in config]
    return row


def problems(name, row, base, tops=0):
    found = list(row['ignored'])
    if name == 'gladius' or not base:
        return found
    filament, overlap = LIMITS.get(name, (0.03, 0.995))
    if row['layers'] - tops != base['layers']:
        found.append(f"layers {row['layers']} with {tops} part tops, OrcaSlicer {base['layers']}")
    if row['max_z'] != base['max_z']:
        found.append(f"max_z {row['max_z']}, OrcaSlicer {base['max_z']}")
    if abs(row['filament_mm3'] / base['filament_mm3'] - 1) > filament:
        found.append(f"filament {row['filament_mm3']:.0f} mm3, OrcaSlicer {base['filament_mm3']:.0f}")
    for role, limits in EXPECT.items():
        for key, limit in zip(('width', 'speed', 'accel'), limits):
            if role in base['roles'] and not (role == 'solid' and key == 'width'):
                value = row['roles'].get(role, {}).get(key, 0)
                if abs(value - limit) > max(0.03 * limit, 1e-9):
                    found.append(f'{role} {key} {value}, expected {limit}')
    for role, key in SHARES.items():
        share = row['roles'].get(role, {}).get(key, 1)
        if share < SHARE and (name, role) != ('prusa', 'inner'):
            found.append(f'{100 * share:.1f}% of {role} {key}')
    if row['overlap'] and min(o['slice'] for o in row['overlap']) < overlap:
        found.append(f"slice overlap {row['overlap']}")
    return found


def build():
    subprocess.run(['c++' if os.name != 'nt' else 'g++', '-O3', '-std=c++17', *['-static'] * (os.name == 'nt'), ROOT / 'bench/parity.cpp',
                    '-o', ROOT / 'work/parity'], check=True)


def check(files, case, overlap, tops):
    layer = LAYERS.get(profile(case), 0.2)
    others = [files[n] for n in ('orca', 'prusa') if n in files] if overlap else []
    with ThreadPoolExecutor(3) as pool:
        rows = dict(zip(files, pool.map(lambda n: measure(files[n], n, layer, others), files)))
    return rows, {n: problems(n, row, rows.get('orca'), tops.get(n, 0)) for n, row in rows.items()}


def table(case, rows):
    base = rows.get('orca')
    title = CASES[case]['title'] if case in CASES else f'Plate {case}'
    lines = [f'## {title}\n', '| Slicer | Layers | Top | Filament | vs Orca | Supports | Extrusion moves | Print time, same planner | Own estimate '
             '| Outer wall width | Slice overlap Orca | Slice overlap Prusa | Bead overlap Orca |', '| --- |' + ' ---: |' * 12]
    for name, row in rows.items():
        orca, prusa = row['overlap'] if len(row['overlap']) == 2 else ({}, {})
        share = lambda o, key: f'{100 * o[key]:.2f}%' if o and not (name == 'gladius' and key == 'shell') else 'none'
        versus = f"{100 * (row['filament_mm3'] / base['filament_mm3'] - 1):+.2f}%" if base else 'none'
        support = row['roles'].get('support', {}).get('mm3', 0)
        lines.append(f"| {NAMES[name]} | {row['layers']} | {row['max_z']:.2f} mm | {row['filament_mm3'] * 1.24 / 1000:.2f} g | {versus} "
                     f"| {support * 1.24 / 1000:.2f} g | {row['moves']:,} | {clock(row['seconds'])} | {clock(row['own_seconds'])} "
                     f"| {row['roles'].get('outer', {}).get('width', 0):.3f} mm | {share(orca, 'slice')} | {share(prusa, 'slice')} | {share(orca, 'shell')} |")
    return '\n'.join(lines) + '\n'


def after(files, case, overlap, tops):
    rows, found = check(files, case, overlap, tops)
    text = table(case, rows)
    text += '\n' + '\n'.join(f'{NAMES[n]}: {p}' for n, ps in found.items() for p in ps or ['matches']) + '\n'
    print(text, flush=True)
    with open('parity.md', 'a', encoding='utf-8') as f:
        f.write(text + '\n')
    path = Path('parity.json')
    data = json.loads(path.read_text()) if path.exists() else {}
    data.setdefault(str(case), []).append(rows)
    path.write_text(json.dumps(data, indent=1))
    return {n: '; '.join(p) or 'ok' for n, p in found.items()}
