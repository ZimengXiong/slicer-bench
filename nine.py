import csv
import os
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Lock

from plate import idle, invoke, validate
from run import prepare
from slicers import ORIGINAL

CCDS = ['0-7,16-23', '8-15,24-31']
ORDER = ['cura', 'super', 'new', 'old', 'orca', 'prusa', 'bambu']
LOCKS = {name: Lock() for name in ORDER}


def lane(ccd, trial):
    cpus = CCDS[ccd]
    os.sched_setaffinity(0, [n for n in range(32) if n % 16 // 8 == ccd])
    rows = []
    for p in range(1, 10):
        offset = (trial * 2 + p - 1) % len(ORDER)
        for name in ORDER[offset:] + ORDER[:offset]:
            if (ORDER.index(name) + p + trial) % 2 != ccd:
                continue
            folder = Path('nine') / str(p)
            fmt = 'stl' if name == 'cura' else '3mf'
            with LOCKS[name]:
                output, wall, cpu, rss, startup, elapsed = invoke(name, fmt, trial, folder)
            row = dict(slicer=name, version=ORIGINAL[name], format=fmt, trial=trial,
                       plate=p, ccd=ccd, cpus=cpus, wall_s=wall, model_to_gcode_s=elapsed,
                       pre_open_s=startup, cpu_s=round(cpu, 6), peak_rss_kib=rss)
            print(trial, ccd, p, name, wall, flush=True)
            rows.append((row, output, folder))
    return rows


prepare()
while os.getloadavg()[0] >= 1 or idle() < 0.98:
    time.sleep(5)
print('Starting', os.getloadavg(), flush=True)
with open('nine.csv', 'w') as f, ThreadPoolExecutor(2) as pool:
    for trial in range(4):
        jobs = [pool.submit(lane, c, trial) for c in range(2)]
        results = [item for job in jobs for item in job.result()]
        assert len(results) == 63
        for row, output, folder in results:
            row.update(validate(output, row['slicer'], folder))
            if not f.tell():
                writer = csv.DictWriter(f, fieldnames=row)
                writer.writeheader()
            writer.writerow(row)
            if not row['valid']:
                print(row, flush=True)
        f.flush()
        assert all(row['valid'] for row, _, _ in results)
        for _, output, _ in results:
            output.unlink()
