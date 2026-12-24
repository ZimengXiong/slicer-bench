import csv
import sys
from pathlib import Path
from statistics import geometric_mean

PLATES = [1, 2, 4]
SYSTEMS = {'macos-15': 'macOS arm64 (macos-15)', 'ubuntu-24.04': 'Linux x64 (ubuntu-24.04)'}
rows = []
for path in sorted(Path(sys.argv[1]).rglob('extras.csv')):
    with path.open() as f:
        rows.extend(csv.DictReader(f))
runs = {(r['os'], r['slicer'], int(r['plate'])): r for r in rows}
for r in rows:
    base = runs.get((r['os'], 'PancakeSlicer', int(r['plate'])))
    paired = base and base['valid'] == r['valid'] == 'True'
    r['ratio'] = f"{float(r['wall_s']) / float(base['wall_s']):.4f}" if paired else ''
rows.sort(key=lambda r: (r['os'], int(r['plate']), int(r['position'])))
with open('ci-macos-extras.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)


def table(header, lines):
    print('| ' + ' | '.join(header) + ' |')
    print('| --- |' + ' ---: |' * (len(header) - 1))
    for line in lines:
        print('| ' + ' | '.join(map(str, line)) + ' |')
    print()


def cell(row, key, scale=1, digits=2):
    if not row:
        return 'missing'
    return f'{float(row[key]) / scale:.{digits}f}' if row['valid'] == 'True' else row['status']


missing = False
for system, title in SYSTEMS.items():
    names = list(dict.fromkeys(r['slicer'] for r in rows if r['os'] == system))
    lines = []
    for name in names:
        group = [runs.get((system, name, p)) for p in PLATES]
        found = next(r for r in group if r)
        ratios = [float(r['ratio']) for r in group if r and r['ratio']]
        score = geometric_mean(ratios) if len(ratios) == len(PLATES) else None
        lines.append((score or 1e9, [
            f"{name} {found['version']}", f'{score:.2f}' if score else '',
            *(cell(r, 'ratio') if not r or r['ratio'] or r['valid'] != 'True' else '' for r in group),
            *(cell(r, 'wall_s') for r in group),
            *(cell(r, 'cpu_s') for r in group),
            max((round(int(r['peak_rss_kib']) / 1024) for r in group if r and r['valid'] == 'True'), default=''),
            f"{sum(bool(r) and r['valid'] == 'True' for r in group)}/{len(PLATES)}"]))
    missing |= not names
    print(f'## {title}\n')
    print('Ratio is wall time over PancakeSlicer 0.6.0 on the same VM, above 1 is slower. One timed pass per plate, 90 s cap.\n')
    table(['Slicer', 'Geomean ratio', *(f'P{p} ratio' for p in PLATES), *(f'P{p} wall s' for p in PLATES),
           *(f'P{p} CPU s' for p in PLATES), 'Peak MiB', 'Valid'], [line for _, line in sorted(lines, key=lambda x: x[0])])
    for p in PLATES:
        r = next((r for r in rows if r['os'] == system and int(r['plate']) == p), None)
        if r:
            print(f"Plate {p}: {r['cpu']}, {r['cores']} cores, {r['ram_gib']} GiB\n")
sys.exit(missing)
