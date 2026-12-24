import csv
import sys
from statistics import median, quantiles

path = sys.argv[1] if len(sys.argv) > 1 else "results.csv"
with open(path, newline="") as file:
    rows = list(csv.DictReader(file))

times = {}
versions = {}
for row in rows:
    key = (row["slicer"], row["part"], int(row["trial"]))
    if key in times or row["valid"] != "True" or row["exit_code"] != "0":
        raise ValueError(f"Duplicate or invalid slice {key}")
    times[key] = int(row["wall_ns"])
    versions[row["slicer"]] = row["version"]

parts = sorted({row["part"] for row in rows})
trials = [1, 2, 3]
if len(parts) != 155 or len(versions) != 7 or len(rows) != 3255:
    raise ValueError("Expected 155 files, seven slicers and three trials")


def part_time(name, part):
    return median(times[name, part, trial] for trial in trials)


print("Slicer                  Trial 1  Trial 2  Trial 3   Median (seconds)")
for name, version in versions.items():
    totals = [sum(times[name, part, t] for part in parts) / 1e9 for t in trials]
    label = f"{name} {version}"
    print(f"{label:22}", *(f"{t:8.3f}" for t in [*totals, median(totals)]))

ratios = [part_time("old", part) / part_time("new", part) for part in parts]
deciles = quantiles(ratios, n=10, method="inclusive")
print(f"0.6.0 faster on {sum(r > 1 for r in ratios)}/{len(parts)} files")
print(f"Speedup p10 {deciles[0]:.3f}x, median {median(ratios):.3f}x, p90 {deciles[8]:.3f}x")
