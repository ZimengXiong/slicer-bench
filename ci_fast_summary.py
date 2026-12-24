import csv
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from statistics import geometric_mean, median

NAMES = {
    'new': 'PancakeSlicer', 'old': 'PancakeSlicer', 'orca': 'OrcaSlicer', 'prusa': 'PrusaSlicer',
    'cura': 'CuraEngine', 'bambu': 'Bambu Studio', 'super': 'SuperSlicer', 'gladius': 'Gladius',
}
PLATES = [1, 2, 4]
TRIALS = [1, 2, 3]

rows = []
for path in Path(sys.argv[1]).rglob('fast.csv'):
    with path.open() as f:
        rows.extend(csv.DictReader(f))
rows.sort(key=lambda r: (int(r['plate']), int(r['trial']), int(r['position'])))
runs = {(r['slicer'], int(r['plate']), int(r['trial'])): r for r in rows if r['valid'] == 'True'}
for r in rows:
    base = runs.get(('new', int(r['plate']), int(r['trial'])))
    r['ratio'] = f"{float(r['wall_s']) / float(base['wall_s']):.4f}" if base and r['valid'] == 'True' else ''
with open('fast-ci-results.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

cells = [(p, t) for p in PLATES for t in TRIALS]
versions = {r['slicer']: r['version'] for r in rows}
valid = {n: sum((n, p, t) in runs for p, t in cells) for n in NAMES}
complete = [n for n in NAMES if valid[n] == len(cells) and valid['new'] == len(cells)]


def label(name):
    return f'{NAMES[name]} {versions.get(name, "")}'


def values(name, plate, key):
    return [float(runs[name, plate, t][key]) for t in TRIALS]


def score(name):
    return geometric_mean(median(values(name, p, 'ratio')) for p in PLATES)


def table(header, lines):
    print('| ' + ' | '.join(header) + ' |')
    print('| --- |' + ' ---: |' * (len(header) - 1))
    for line in lines:
        print('| ' + ' | '.join(map(str, line)) + ' |')
    print()


print('## Voron 2.4 fast check, plates 1, 2 and 4\n')
print('Ratios are wall time over PancakeSlicer 0.6.0 on the same VM, above 1 is slower.')
print('Each plate ratio is the median of three VMs, with the lowest and highest VM in brackets.\n')
lines = []
for name in sorted(complete, key=score):
    cols = []
    for p in PLATES:
        v = values(name, p, 'ratio')
        cols.append(f'{median(v):.2f} ({min(v):.2f} to {max(v):.2f})')
    lines.append([label(name), f'{score(name):.3f}', *cols, f'{valid[name]}/{len(cells)}'])
table(['Slicer', 'Geomean ratio', *(f'Plate {p}' for p in PLATES), 'Valid'], lines)
for name in NAMES:
    if name not in complete:
        print(f'{label(name)}: {valid[name]}/{len(cells)} valid, left out\n')
print('### Wall seconds\n')
print('Seconds from different VMs are not comparable, use the ratios.\n')
table(['Slicer', *(f'P{p} VM {t}' for p, t in cells)],
      [[label(n), *(f"{float(runs[n, p, t]['wall_s']):.2f}" for p, t in cells)] for n in complete])
print('### Machines\n')
lines = []
for p, t in cells:
    group = [r for r in rows if (int(r['plate']), int(r['trial'])) == (p, t)]
    if group:
        steal = [float(r['steal_pct']) for r in group if r['steal_pct']]
        lines.append([f'Plate {p} VM {t}', group[0]['cpu'], group[0]['cores'], f'{max(steal):.1f}%' if steal else 'n/a'])
    else:
        lines.append([f'Plate {p} VM {t}', 'missing', '', ''])
table(['Job', 'CPU', 'vCPUs', 'Worst steal'], lines)
if 'GITHUB_RUN_ID' in os.environ:
    run = json.loads(subprocess.check_output(
        ['gh', 'api', f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}"]))
    began = datetime.fromisoformat(run['run_started_at'].replace('Z', '+00:00'))
    seconds = round((datetime.now(timezone.utc) - began).total_seconds())
    print(f'Elapsed since trigger: {seconds // 60}m {seconds % 60:02d}s')
sys.exit(len(complete) != len(NAMES))
