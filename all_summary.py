import csv
import sys
from pathlib import Path
from statistics import geometric_mean, median

PLATES = [1, 2, 3, 4, 5, 6, 7, 8, 9]
TRIALS = {'ubuntu-24.04': 5, 'macos-15': 4, 'windows-latest': 5}
TITLES = {'ubuntu-24.04': 'Linux x64 (ubuntu-24.04)', 'macos-15': 'macOS arm64 (macos-15)',
          'windows-latest': 'Windows x64 (windows-latest)'}
NAMES = {
    'dev': 'PancakeSlicer', 'low': 'PancakeSlicer', 'prev': 'PancakeSlicer', 'old': 'PancakeSlicer', 'orca': 'OrcaSlicer',
    'prusa': 'PrusaSlicer', 'cura': 'CuraEngine', 'bambu': 'Bambu Studio', 'super': 'SuperSlicer',
}
COLUMNS = ['os', 'arch', 'cpu', 'cores', 'ram_gib', 'plate', 'slicer', 'version', 'format', 'trial', 'position',
           'wall_s', 'cpu_s', 'peak_rss_kib', 'processes', 'steal_pct', 'layers', 'extrusion_z_count', 'part_tops', 'max_print_z_mm',
           'filament_mm3', 'reported_mm3', 'moves', 'parts', 'outside', 'half_turn', 'valid', 'parity', 'status', 'ratio', 'gcode_sha']
DEV = 'PancakeSlicer 0.6.2-dev'

rows = []
for path in sorted(Path(sys.argv[1]).rglob('*.csv')):
    with path.open() as f:
        for r in csv.DictReader(f):
            if path.name == 'fast.csv':
                r.update(os='windows-latest', arch='AMD64', slicer=NAMES[r['slicer']])
            rows.append(r)


def good(r):
    return r['valid'] == 'True' and r['parity'] == 'ok'


def label(r):
    return f"{r['slicer']} {r['version']}"


runs = {(r['os'], label(r), int(r['plate']), int(r['trial'])): r for r in rows}
for r in rows:
    base = runs.get((r['os'], DEV, int(r['plate']), int(r['trial'])))
    paired = base and good(base) and good(r)
    r['ratio'] = f"{float(r['wall_s']) / float(base['wall_s']):.4f}" if paired else ''
rows.sort(key=lambda r: (r['os'], int(r['plate']), int(r['trial']), int(r['position'])))
with open('all-slicers.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=COLUMNS, restval='', extrasaction='ignore', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)


def table(header, lines):
    print('| ' + ' | '.join(header) + ' |')
    print('| ---: | --- |' + ' ---: |' * (len(header) - 2))
    for line in lines:
        print('| ' + ' | '.join(map(str, line)) + ' |')
    print()


complete = True
print('Ratio is wall time over PancakeSlicer 0.6.2-dev on the same VM, above 1 is slower.')
print('Each plate is the median over VMs, with the lowest and highest VM in brackets.\n')
for system, trials in TRIALS.items():
    cells = sorted({(int(r['plate']), int(r['trial'])) for r in rows if r['os'] == system})
    full = all(sum(c[0] == p for c in cells) == trials for p in PLATES)
    ranked, dropped = [], []
    for name in dict.fromkeys(label(r) for r in rows if r['os'] == system):
        group = {c: runs[system, name, *c] for c in cells if (system, name, *c) in runs}
        ratios = {p: [float(group[c]['ratio']) for c in cells if c[0] == p and c in group and group[c]['ratio']]
                  for p in PLATES}
        count = sum(map(len, ratios.values()))
        if count < len(cells):
            dropped.append(f"{name}: {count}/{len(cells)} valid ({', '.join(sorted({r['status'] for r in group.values()}))})")
            continue
        walls = [median(float(group[c]['wall_s']) for c in cells if c[0] == p) for p in PLATES]
        peaks = []
        for p in PLATES:
            values = [int(r['peak_rss_kib']) for r in rows if r['os'] == system and label(r) == name
                      and int(r['plate']) == p and good(r)]
            ran = any(r['os'] == system and label(r) == name and int(r['plate']) == p for r in rows)
            peaks.append(round(median(values) / 1024) if values else 'missing' if ran else 'not run')
        if 'missing' in peaks or 0 in peaks:
            dropped.append(f'{name}: peak memory {peaks}')
            continue
        ranked.append((geometric_mean(median(v) for v in ratios.values()), [
            name, *(f'{median(v):.2f} ({min(v):.2f} to {max(v):.2f})' for v in ratios.values()),
            *(f'{w:.2f}' for w in walls), *peaks, f'{count}/{len(cells)}']))
    ranked.sort(key=lambda x: x[0])
    print(f'## {TITLES[system]}\n')
    table(['#', 'Slicer', 'Geomean ratio', *(f'P{p} ratio' for p in PLATES), *(f'P{p} median s' for p in PLATES),
           *(f'P{p} peak MiB' for p in PLATES), 'Valid'],
          [[i, line[0], f'{score:.3f}', *line[1:]] for i, (score, line) in enumerate(ranked, 1)])
    for line in dropped:
        print(line + ', left out\n')
    for p, t in cells:
        r = next((r for r in rows if r['os'] == system and (int(r['plate']), int(r['trial'])) == (p, t)), None)
        print(f"Plate {p} VM {t}: {r['cpu']}, {r['cores']} cores, {r['ram_gib']} GiB\n" if r else f'Plate {p} VM {t}: missing\n')
    complete &= full and bool(ranked) and not dropped and all((system, DEV, *c) in runs for c in cells)
for system in TRIALS:
    for p in PLATES:
        found = {}
        for r in rows:
            if r['os'] == system and int(r['plate']) == p and r.get('gcode_sha'):
                found.setdefault(label(r), set()).add(r['gcode_sha'])
        print(f'G-code hashes {system} plate {p}:', {k: sorted(v) for k, v in found.items()}, '\n')
bad = [r for r in rows if not good(r)]
print(f'{len(rows) - len(bad)} of {len(rows)} slices are valid and pass the parity check.\n')
for r in bad:
    print(f"- {r['os']} plate {r['plate']} trial {r['trial']} {label(r)}: {r['status']}, parity {r['parity']}")
sys.exit(bool(bad) or not complete)
