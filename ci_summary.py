import csv
import sys
from pathlib import Path
from statistics import geometric_mean, median

NAMES = {
    'new': 'PancakeSlicer', 'old': 'PancakeSlicer', 'orca': 'OrcaSlicer', 'prusa': 'PrusaSlicer',
    'cura': 'CuraEngine', 'bambu': 'Bambu Studio', 'super': 'SuperSlicer', 'gladius': 'Gladius',
}
PLATES = range(1, 10)

rows = []
for path in Path(sys.argv[1]).rglob('plate-*.csv'):
    with path.open() as f:
        rows.extend(csv.DictReader(f))
rows.sort(key=lambda r: (int(r['plate']), int(r['trial']), int(r['position'])))
with open('ci-results.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

versions = {r['slicer']: r['version'] for r in rows}
timed = {}
valid = dict.fromkeys(NAMES, 0)
for r in rows:
    if r['valid'] == 'True':
        valid[r['slicer']] += 1
        if r['trial'] != '0':
            timed.setdefault((r['slicer'], int(r['plate'])), []).append(r)
complete = [n for n in NAMES if valid[n] == 36]


def label(name):
    return f'{NAMES[name]} {versions.get(name, "")}'


def mid(name, plate, key):
    return median(float(r[key]) for r in timed[name, plate])


def total(name, key):
    return sum(mid(name, p, key) for p in PLATES)


def ratio(name, plate):
    return mid(name, plate, 'wall_s') / mid('new', plate, 'wall_s')


def table(header, lines):
    print('| ' + ' | '.join(header) + ' |')
    print('| --- |' + ' ---: |' * (len(header) - 1))
    for line in lines:
        print('| ' + ' | '.join(map(str, line)) + ' |')
    print()


print('## Voron 2.4, nine plates\n')
print('Sum of per-plate medians over three timed trials. Every slicer ran on the same VM for a given plate.')
print('Ratios are wall time over PancakeSlicer 0.6.0 on the same VM, above 1 is slower.\n')
if 'new' in complete:
    lines = []
    for name in sorted(complete, key=lambda n: total(n, 'wall_s')):
        ratios = [ratio(name, p) for p in PLATES]
        lines.append([label(name), f"{total(name, 'wall_s'):.2f}", f"{total(name, 'model_to_gcode_s'):.2f}",
                      f'{geometric_mean(ratios):.3f}', f'{min(ratios):.2f} to {max(ratios):.2f}',
                      f"{total(name, 'cpu_s'):.1f}",
                      f"{max(int(r['peak_rss_kib']) for p in PLATES for r in timed[name, p]) / 2**20:.2f}",
                      f'{valid[name]}/36'])
    table(['Slicer', 'Wall s', 'Model to G-code s', 'Geomean ratio', 'Ratio range', 'CPU s', 'Peak RSS GiB', 'Valid'], lines)
    print('### Wall time ratio by plate\n')
    table(['Slicer', *map(str, PLATES)],
          [[label(n), *(f'{ratio(n, p):.2f}' for p in PLATES)] for n in complete])
    print('### Median wall seconds by plate\n')
    table(['Slicer', *map(str, PLATES)],
          [[label(n), *(f"{mid(n, p, 'wall_s'):.2f}" for p in PLATES)] for n in complete])
for name in NAMES:
    if name not in complete:
        print(f'{label(name)}: {valid[name]}/36 valid, left out of the totals\n')
print('### Machines\n')
lines = []
for p in PLATES:
    group = [r for r in rows if int(r['plate']) == p]
    if not group:
        lines.append([p, 'missing', '', '', '', '', ''])
        continue
    spreads = []
    for name in NAMES:
        walls = [float(r['wall_s']) for r in timed.get((name, p), [])]
        if len(walls) == 3:
            spreads.append(100 * (max(walls) / min(walls) - 1))
    steal = max(float(r['steal_pct'] or 0) for r in group)
    lines.append([p, group[0]['cpu'], group[0]['cores'], group[0]['ram_gib'],
                  f'{median(spreads):.1f}%' if spreads else '', f'{max(spreads):.1f}%' if spreads else '',
                  f'{steal:.1f}%'])
table(['Plate', 'CPU', 'vCPUs', 'RAM GiB', 'Median trial spread', 'Worst trial spread', 'Worst steal'], lines)
print('Trial spread is slowest over fastest timed trial for each slicer.')
sys.exit(len(complete) != len(NAMES))
