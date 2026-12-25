import csv
import os
import re
import statistics
import subprocess
import sys
import time
from pathlib import Path

from interval import FileTimer
from run import prepare
from slicers import command, PLATE, VERSIONS
from validate import reported_volume


def arguments(name, fmt, output, env):
    args = command(name, Path('plate.' + fmt), output, env)
    if name in ('new', 'old'):
        args[1:1] = ['--set', 'printable_area=0x0,1200x0,1200x1200,0x1200', '--center', '600,600']
    elif name in PLATE:
        args[args.index('--load-settings')+1] = 'large.json;../process.json'
        args[args.index('--arrange')+1] = '0'
    elif name == 'cura':
        for axis in ('width', 'depth'):
            args[args.index(f'machine_{axis}=350')] = f'machine_{axis}=1200'
    else:
        args[args.index('--bed-shape')+1] = '0x0,1200x0,1200x1200,0x1200'
        args[args.index('--center')+1] = '600,600'
        if name == 'prusa_flatpak':
            args[2] = '--command=python3'
            args[5:5] = ['-c', 'import subprocess,resource,sys; subprocess.run(["prusa-slicer",*sys.argv[1:]],check=True); u=resource.getrusage(resource.RUSAGE_CHILDREN); print("usage",u.ru_utime+u.ru_stime,u.ru_maxrss)']
    return args


def invoke(name, fmt, trial, folder=None):
    directory = (folder or Path('single')) / fmt / name / str(trial)
    directory.mkdir(parents=True, exist_ok=True)
    output = directory / ('plate_1.gcode' if name in PLATE else 'p.gcode')
    output.unlink(missing_ok=True)
    env = os.environ.copy()
    model = (folder or Path(".")) / ("plate." + fmt)
    if folder:
        args = command(name, model, output, env)
        if name == "super":
            args.append("--dont-arrange")
        if name in PLATE:
            args[args.index("--arrange")+1] = "0"
        elif name in ("new", "old"):
            args[1:1] = ["--center", "175,175"]
    else:
        args = arguments(name, fmt, output, env)
    log = directory / 'log'
    timer = FileTimer(model, output)
    with log.open('wb') as f:
        start = time.perf_counter_ns()
        proc = subprocess.Popen(args, stdout=f, stderr=f, env=env)
        _, status, usage = timer.wait(proc.pid)
        wall = (time.perf_counter_ns() - start) / 1e9
        proc.returncode = os.waitstatus_to_exitcode(status)
    if proc.returncode or not output.exists():
        raise RuntimeError(log)
    cpu = usage.ru_utime + usage.ru_stime
    rss = usage.ru_maxrss
    if name == 'prusa_flatpak':
        _, cpu, rss = next(line.split() for line in log.read_bytes().splitlines() if line.startswith(b'usage '))
    if timer.start is None or timer.end is None or timer.start >= timer.end:
        raise RuntimeError(f'Missing input/output events for {output}')
    return output, wall, float(cpu), int(rss), (timer.start-start)/1e9, (timer.end-timer.start)/1e9


def validate(output, name, folder=Path(".")):
    with output.with_name('coverage').open('w') as errors:
        values = subprocess.check_output([Path("check-plate").resolve(), output.resolve()], cwd=folder, stderr=errors, text=True).split()
    layers, levels, top, volume, moves, parts, outside = values
    with output.open('rb') as f:
        raw = f.read(262144)
        f.seek(max(0, output.stat().st_size - 262144))
        raw += f.read()
    if name == 'cura':
        log = output.with_name('log').read_bytes()
        reported = float(re.search(rb'Filament \(mm\^3\): ([0-9.eE+-]+)', log)[1])
    elif name == 'gladius':
        reported = None
    else:
        reported = reported_volume(output, name, raw)
    boxes = (folder / "boxes.txt").read_text().splitlines()
    height = max(float(b.split()[-1]) for b in boxes)
    valid = (layers == levels and abs(int(layers)*0.2-height) <= 0.21
             and abs(float(top)-height) <= 0.21 and int(parts) == len(boxes)
             and outside == '0' and (reported is None or abs(float(volume)/reported - 1) < 0.02))
    return dict(layers=layers, extrusion_z_count=levels, max_print_z_mm=top,
                filament_mm3=volume, reported_mm3=reported and round(reported, 4), moves=moves,
                parts=parts, outside=outside, valid=valid)


def idle():
    def counters():
        values = list(map(int, Path('/proc/stat').read_text().splitlines()[0].split()[1:9]))
        return values[3], sum(values)
    a, b = counters()
    time.sleep(2)
    c, d = counters()
    return (c-a)/(d-b)


def measure(cases):
    while os.getloadavg()[0] >= 1 or idle() < 0.98:
        time.sleep(15)
    print('Starting', os.getloadavg(), flush=True)
    Path('single.csv').unlink(missing_ok=True)
    Path('single-summary.csv').unlink(missing_ok=True)
    for trial in range(TRIALS+1):
        for name, fmt in cases[trial:] + cases[:trial]:
            while idle() < 0.98:
                time.sleep(5)
            try:
                output, wall, cpu, rss, startup, elapsed = invoke(name, fmt, trial)
                row = dict(slicer=name, version=VERSIONS[name], format=fmt, trial=trial,
                           model_to_gcode_s=elapsed, pre_open_s=startup, wall_s=wall, cpu_s=round(cpu, 6), avg_cores=round(cpu/wall, 4), peak_rss_kib=rss)
                row.update(validate(output, name))
                print(row, flush=True)
                with Path('single.csv').open('a') as f:
                    writer = csv.DictWriter(f, fieldnames=row)
                    if f.tell() == 0:
                        writer.writeheader()
                    writer.writerow(row)
                if row['valid']:
                    output.unlink()
            except Exception as e:
                print(name, fmt, trial, repr(e), flush=True)
        if trial == 0:
            with open('single.csv') as f:
                passed = {(r['slicer'], r['format']) for r in csv.DictReader(f) if r['valid']=='True'}
            cases = [case for case in cases if case in passed]


def summarize():
    with open('single.csv') as file:
        rows = [r for r in csv.DictReader(file) if r['trial'] != '0']
    summaries = []
    for name, fmt in sorted({(r['slicer'], r['format']) for r in rows}):
        group = sorted([r for r in rows if (r['slicer'],r['format']) == (name,fmt)], key=lambda r:int(r['trial']))
        assert [int(r['trial']) for r in group] == list(range(1,TRIALS+1)) and all(r['valid']=='True' for r in group)
        def median(key):
            return statistics.median(float(r[key]) for r in group)
        summary = dict(slicer=name, version=VERSIONS[name], format=fmt, median_model_to_gcode_s=median('model_to_gcode_s'), median_wall_s=median('wall_s'),
                       median_cpu_s=median('cpu_s'), median_cores=median('avg_cores'),
                       peak_rss_kib=max(int(r['peak_rss_kib']) for r in group),
                       layers=group[0]['layers'], max_print_z_mm=group[0]['max_print_z_mm'], parts=group[0]['parts'], median_filament_mm3=median('filament_mm3'))
        summary.update({f"trial_{r['trial']}_s":r['model_to_gcode_s'] for r in group})
        summaries.append(summary)
    with open('single-summary.csv', 'w') as file:
        writer = csv.DictWriter(file, fieldnames=summaries[0])
        writer.writeheader()
        writer.writerows(sorted(summaries, key=lambda r:(r['format'],r['median_model_to_gcode_s'])))


if __name__ == '__main__':
    prepare()
    TRIALS = 3 if len(Path('boxes.txt').read_text().splitlines()) == 16 else 5
    if len(sys.argv) > 1:
        cases = [tuple(item.split('.')) for item in sys.argv[1:]]
    else:
        cases = [(name, 'stl') for name in VERSIONS if name != 'classic']
        cases.extend((name, '3mf') for name in ('new', 'old'))
    subprocess.run(['g++', '-O3', '../plate_check.cpp', '-o', 'check-plate'], check=True)
    measure(cases)
    summarize()
    with open('single.csv') as file:
        results = list(csv.DictReader(file))
    if len(results) != (TRIALS+1)*len(cases) or any(row['valid'] != 'True' for row in results):
        raise RuntimeError('Incomplete plate results')
