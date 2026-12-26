import csv
import os
import random
import struct
import subprocess
import sys
import time
from pathlib import Path

from slicers import ORIGINAL, EXTRA, PLATE, VERSIONS, command
from validate import inspect_gcode


def cpu_seconds():
    import resource
    usage = resource.getrusage(resource.RUSAGE_CHILDREN)
    return usage.ru_utime + usage.ru_stime


def slice_one(name, model, directory):
    directory.mkdir(parents=True, exist_ok=True)
    filename = "plate_1.gcode" if name in PLATE else "p.gcode"
    output = directory / filename
    output.unlink(missing_ok=True)
    env = os.environ.copy()
    args = command(name, model, output, env)
    if name in PLATE:
        args[args.index("--arrange") + 1] = "1"
    with (directory / "log").open("wb") as log:
        cpu = cpu_seconds()
        start = time.perf_counter_ns()
        result = subprocess.run(args, stdout=log, stderr=log, env=env)
        elapsed = time.perf_counter_ns() - start
        threads = (cpu_seconds() - cpu) * 1e9 / elapsed
    if result.returncode or not output.exists() or not output.stat().st_size:
        raise RuntimeError(f"Failed to slice {model}. See work/{directory}/log")
    return output, elapsed, round(threads, 2)


def models():
    paths = sorted(Path("kit/STLs").rglob("*.[sS][tT][lL]"), key=lambda p: p.parts)
    random.Random(24).shuffle(paths)
    return paths


def measure(paths, group):
    names = list(group)
    for trial in (1, 2, 3):
        for name in names:
            slice_one(name, paths[0], Path("warm") / name)
        order = list(range(len(paths)))
        if trial > 1:
            random.Random(23 + trial).shuffle(order)
        for index in order:
            offset = (index + 2 * (trial - 1)) % len(names)
            for name in names[offset:] + names[:offset]:
                directory = Path(str(trial)) / str(index) / name
                output, ns, threads = slice_one(name, paths[index], directory)
                yield trial, index, name, output, ns, threads
        print(f"Finished trial {trial}", flush=True)


def geometry(model):
    data = model.read_bytes()
    triangles = struct.unpack_from("<I", data, 80)[0]
    vertices = struct.iter_unpack("<20xf8xf8xf2x", data[84:])
    heights = [z for triangle in vertices for z in triangle]
    return triangles, round(max(heights) - min(heights), 5)


def save(paths, timings, filename="results.csv"):
    shapes = [geometry(model) for model in paths]
    with open(filename, "w", newline="") as file:
        for number, (trial, index, name, output, ns, threads) in enumerate(timings):
            triangles, height = shapes[index]
            row = dict(
                trial=trial, index=index, part=paths[index].relative_to("kit/STLs"),
                triangles=triangles, stl_height_mm=height, slicer=name,
                version=VERSIONS[name], wall_ns=ns, wall_s=f"{ns / 1e9:.9f}",
                cpu_threads=threads, exit_code=0,
            )
            row.update(inspect_gcode(output, name, height))
            if number == 0:
                writer = csv.DictWriter(file, fieldnames=row)
                writer.writeheader()
            writer.writerow(row)


def prepare():
    os.chdir(Path(__file__).resolve().parents[1] / "work")
    home = Path("home").resolve()
    home.mkdir(exist_ok=True)
    os.environ.update(HOME=str(home), XDG_CONFIG_HOME=str(home),
                      XDG_CACHE_HOME=str(home), TMPDIR=str(Path.cwd()))


if __name__ == "__main__":
    prepare()
    paths = models()
    if len(paths) != 155:
        raise ValueError("Expected 155 STL files")
    group = EXTRA if "--extra" in sys.argv else ORIGINAL
    timings = list(measure(paths, group))
    print("Checking G-code", flush=True)
    save(paths, timings, "extra.csv" if group is EXTRA else "results.csv")
