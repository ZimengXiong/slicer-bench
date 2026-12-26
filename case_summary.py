import csv
import sys
from pathlib import Path
from statistics import geometric_mean, median

from cases import CASES

BASE = 'PancakeSlicer 0.6.2-dev'
source, name = Path(sys.argv[1]), sys.argv[2]
rows = []
for path in sorted(source.rglob('extras.csv')):
    with path.open() as f:
        rows.extend(dict(r, vm=path.parent.parent.name if path.parent.name == 'work' else path.parent.name) for r in csv.DictReader(f))


def label(r):
    return f"{r['slicer']} {r['version']}"


def good(r):
    return r['valid'] == 'True' and r['parity'] == 'ok'


bases = {(r['vm'], r['plate'], r['trial']): r for r in rows if label(r) == BASE and good(r)}
for r in rows:
    base = bases.get((r['vm'], r['plate'], r['trial']))
    r['ratio'] = f"{float(r['wall_s']) / float(base['wall_s']):.4f}" if base and good(r) else ''
rows.sort(key=lambda r: (list(CASES).index(r['plate']), int(r['trial']), int(r['position'])))
with open(f'{name}.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)

cases = [c for c in CASES if any(r['plate'] == c for r in rows)]
labels = list(dict.fromkeys(map(label, rows)))
runs = {(n, c): [r for r in rows if label(r) == n and r['plate'] == c and r['ratio']] for n in labels for c in cases}
trials = {c: len({r['trial'] for r in rows if r['plate'] == c}) for c in cases}


def cell(n, c, key, digits, scale=1):
    values = [float(r[key]) / scale for r in runs[n, c]]
    return f'{median(values):.{digits}f}' if len(values) == trials[c] else 'none'


def score(n):
    ratios = [median(float(r['ratio']) for r in runs[n, c]) for c in cases if runs[n, c]]
    return geometric_mean(ratios) if len(ratios) == len(cases) else None


def table(title, line, last=()):
    print(f'{title}\n')
    print('| Slicer | ' + ' | '.join([CASES[c]['title'] for c in cases] + [head for head, _ in last]) + ' |')
    print('| --- |' + ' ---: |' * (len(cases) + len(last)))
    for n in sorted(labels, key=lambda n: median(float(r['ratio']) for c in cases for r in runs[n, c]) if any(runs[n, c] for c in cases) else 1e9):
        print(f'| {n} | ' + ' | '.join([line(n, c) for c in cases] + [value(n) for _, value in last]) + ' |')
    print()


print(f'# {name}\n')
table(f'Wall time over {BASE} on the same VM in the same pass. Median of {min(trials.values())} to {max(trials.values())} trials.' if len(set(trials.values())) > 1
      else f'Wall time over {BASE} on the same VM in the same pass. Median of {max(trials.values())} trials.',
      lambda n, c: cell(n, c, 'ratio', 2), [('Geomean', lambda n: f'{score(n):.2f}' if score(n) else 'none')])
table('Median wall seconds', lambda n, c: cell(n, c, 'wall_s', 2))
table('Median peak memory, MiB', lambda n, c: cell(n, c, 'peak_rss_kib', 0, 1024))
bad = [r for r in rows if not good(r)]
print(f'{len(rows) - len(bad)} of {len(rows)} slices are valid and pass the parity check.\n')
for r in bad:
    print(f"- {r['vm']} {r['plate']} trial {r['trial']} {label(r)}: {r['status']}, parity {r['parity']}")
print('\n' + '\n'.join(f'- {vm}: {cpu}' for vm, cpu in sorted({(r['vm'], r['cpu']) for r in rows})))
sys.exit(bool(bad))
