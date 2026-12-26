import csv
import sys
from statistics import mean, median

rows = {}
versions = {}
for path in sys.argv[1:] or ["results.csv"]:
    with open(path, newline="") as file:
        for row in csv.DictReader(file):
            name = row["slicer"]
            key = (name, row["part"], int(row["trial"]))
            if key in rows or row["valid"] != "True" or row["exit_code"] != "0":
                raise ValueError(f"Duplicate or invalid slice {key}")
            versions[name] = row["version"]
            rows[key] = row

parts = sorted({part for _, part, _ in rows})
names = sorted({name for name, _, _ in rows})
trials = [1, 2, 3]
if len(parts) != 155 or len(rows) != 465 * len(names):
    raise ValueError("Expected 155 files and three trials per slicer")


def seconds(name, part, trial):
    return int(rows[name, part, trial]["wall_ns"]) / 1e9


def totals(name):
    return [sum(seconds(name, part, t) for part in parts) for t in trials]


print("Slicer                    Trial 1  Trial 2  Trial 3   Median   Layers   mm³/file")
for name in sorted(names, key=lambda n: median(totals(n))):
    times = totals(name)
    slices = [row for (slicer, _, _), row in rows.items() if slicer == name]
    layers = mean(int(row["layers"]) for row in slices)
    volume = mean(float(row["filament_mm3"]) for row in slices)
    label = f"{name} {versions[name]}"
    print(f"{label:24}", *(f"{t:8.3f}" for t in [*times, median(times)]),
          f"{layers:8.3f} {volume:10.2f}")
