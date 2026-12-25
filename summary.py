import csv
import sys
from statistics import mean, median, quantiles

from slicers import VERSIONS

rows = {}
for path in sys.argv[1:] or ["results.csv"]:
    with open(path, newline="") as file:
        for row in csv.DictReader(file):
            name = row["slicer"]
            key = (name, row["part"], int(row["trial"]))
            if key in rows or row["valid"] != "True" or row["exit_code"] != "0":
                raise ValueError(f"Duplicate or invalid slice {key}")
            if row["version"] != VERSIONS[name]:
                raise ValueError(f"Unexpected version for {name}")
            rows[key] = row

parts = sorted({part for _, part, _ in rows})
names = sorted({name for name, _, _ in rows})
trials = [1, 2, 3]
if len(parts) != 155 or len(rows) != 465 * len(names):
    raise ValueError("Expected 155 files and three trials per slicer")


def seconds(name, part, trial):
    return int(rows[name, part, trial]["wall_ns"]) / 1e9


def part_time(name, part):
    return median(seconds(name, part, trial) for trial in trials)


def totals(name):
    return [sum(seconds(name, part, t) for part in parts) for t in trials]


print("Slicer                    Trial 1  Trial 2  Trial 3   Median   Layers   mm³/file")
for name in sorted(names, key=lambda n: median(totals(n))):
    times = totals(name)
    slices = [row for (slicer, _, _), row in rows.items() if slicer == name]
    layers = mean(int(row["layers"]) for row in slices)
    volume = mean(float(row["filament_mm3"]) for row in slices)
    label = f"{name} {VERSIONS[name]}"
    print(f"{label:24}", *(f"{t:8.3f}" for t in [*times, median(times)]),
          f"{layers:8.3f} {volume:10.2f}")

if "old" in names and "new" in names:
    ratios = [part_time("old", part) / part_time("new", part) for part in parts]
    deciles = quantiles(ratios, n=10, method="inclusive")
    print(f"0.6.0 faster on {sum(r > 1 for r in ratios)}/{len(parts)} files")
    print(f"Speedup p10 {deciles[0]:.3f}x, median {median(ratios):.3f}x, p90 {deciles[8]:.3f}x")
