import csv
from decimal import Decimal
from statistics import median

from slicers import ORIGINAL


def total(rows, key):
    return sum(Decimal(r[key]) for r in rows)


with open('voron24-9plates-bear2.csv') as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 252 and all(r['valid'] == 'True' for r in rows)
summaries = []
for name in ORIGINAL:
    trials = []
    for trial in range(4):
        group = sorted((r for r in rows if r['slicer'] == name and int(r['trial']) == trial),
                       key=lambda r: int(r['plate']))
        assert [int(r['plate']) for r in group] == list(range(1, 10))
        assert total(group, 'parts') == 155
        assert {r['ccd'] for r in group} == {'0', '1'}
        if trial:
            trials.append(group)
    walls = [total(group, 'wall_s') for group in trials]
    summary = dict(slicer=name, version=ORIGINAL[name], trial_1_s=walls[0], trial_2_s=walls[1],
                   trial_3_s=walls[2], median_wall_s=median(walls),
                   median_model_to_gcode_s=median(total(g, 'model_to_gcode_s') for g in trials),
                   peak_rss_kib=max(int(r['peak_rss_kib']) for g in trials for r in g),
                   median_filament_mm3=median(total(g, 'filament_mm3') for g in trials))
    for i, plate in enumerate(zip(*trials), 1):
        assert [r['ccd'] for r in plate] in (['0','1','0'], ['1','0','1'])
        summary[f'plate_{i}_median_wall_s'] = median(Decimal(r['wall_s']) for r in plate)
    summaries.append(summary)

with open('nine-summary.csv', 'w') as f:
    writer = csv.DictWriter(f, fieldnames=summaries[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(sorted(summaries, key=lambda r: r['median_wall_s']))

for p in range(1, 10):
    group = [r for r in rows if int(r['plate']) == p and int(r['trial'])]
    volumes = [float(r['filament_mm3']) for r in group]
    print(p, {r['layers'] for r in group}, {r['max_print_z_mm'] for r in group},
          min(volumes), max(volumes), round(100*(max(volumes)/min(volumes)-1), 2))
