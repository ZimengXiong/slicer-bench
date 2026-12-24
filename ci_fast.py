import csv
import sys
from pathlib import Path

from ci_plate import ORDER, fields, measure, start
from run import models, slice_one

trial = int(sys.argv[1])
plates = list(map(int, sys.argv[2:]))
machine = start()
small = models()[0]
for name in ORDER:
    slice_one(name, small, Path('warm') / name)
print('Warmed up', flush=True)
failed = []
with open('fast.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fields(machine), lineterminator='\n')
    writer.writeheader()
    for plate in plates:
        offset = (trial * 3 + plate) % len(ORDER)
        for position, name in enumerate(ORDER[offset:] + ORDER[:offset]):
            row = measure(plate, name, trial, position, machine)
            if not row['valid']:
                failed.append((plate, name))
            writer.writerow(row)
            f.flush()
if failed:
    sys.exit(f'Failed: {failed}')
