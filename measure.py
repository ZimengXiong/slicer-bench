import json
import os
import platform
import signal
import subprocess
import sys
import time
import uuid
from pathlib import Path
from threading import Timer

import profiles
import slicers
from corpus import CASES, INPUTS, PINNED, ROOT, WORK, digest


def invoke(args, log, env, timeout=240):
    if os.name == "nt":
        import winproc

        return winproc.run(list(map(str, args)), log, env, timeout)
    start = time.perf_counter_ns()
    proc = subprocess.Popen(
        args,
        stdin=subprocess.DEVNULL,
        stdout=log,
        stderr=log,
        env=env,
        start_new_session=True,
    )
    expired = []

    def stop():
        expired.append(True)
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass

    timer = Timer(timeout, stop)
    timer.start()
    _, status, usage = os.wait4(proc.pid, 0)
    wall = (time.perf_counter_ns() - start) / 1e9
    timer.cancel()
    proc.returncode = os.waitstatus_to_exitcode(status)
    return {
        "code": proc.returncode,
        "expired": bool(expired),
        "wall_s": wall,
        "cpu_s": usage.ru_utime + usage.ru_stime,
        "peak_rss_kib": usage.ru_maxrss // (1024 if sys.platform == "darwin" else 1),
    }


def pressure():
    group = Path("/proc/self/cgroup")
    if not group.exists():
        return 0
    path = Path(
        "/sys/fs/cgroup" + group.read_text().strip().split("::")[-1], "memory.pressure"
    )
    if path.exists():
        return int(path.read_text().splitlines()[1].split("total=")[1])
    return 0


def run(out, plan, engines, trials):
    if (
        "orca" not in engines
        or trials < 3
        or len(set(engines)) != len(engines)
    ):
        raise ValueError(
            "Require unique slicers including orca, and at least three trials"
        )
    for name in engines:
        if not slicers.program(name).is_file():
            raise FileNotFoundError(
                f"Missing {name}. Run bench.py fetch --install first."
            )
    out.mkdir(parents=True, exist_ok=False)
    os.chdir(WORK)
    env = os.environ.copy()
    home = out / "home"
    home.mkdir()
    env.update(
        HOME=str(home),
        XDG_CONFIG_HOME=str(home),
        XDG_CACHE_HOME=str(home),
        TMPDIR=str(home),
    )
    with (out / "canary.log").open("wb") as f:
        test = invoke(
            [
                sys.executable,
                "-c",
                "a=bytearray(300*1024**2); a[::4096]=bytes([1])*76800",
            ],
            f,
            env,
        )
    if test["code"] or not 298 <= test["peak_rss_kib"] / 1024 <= 370:
        raise RuntimeError(test)
    cases = ["startup", *plan]
    inputs = {}
    for case in cases:
        info = json.loads((INPUTS / (case + ".json")).read_text())
        if (
            not digest(INPUTS / (case + ".stl"))
            == info["sha256"]
            == PINNED[case + ".stl"]
        ):
            raise ValueError(case)
        inputs[case] = info
    cpu = platform.processor()
    if Path("/proc/cpuinfo").exists():
        cpu = next(
            (
                line.split(":")[1].strip()
                for line in Path("/proc/cpuinfo").read_text().splitlines()
                if "model name" in line
            ),
            cpu,
        )
    meta = {
        "run_id": uuid.uuid4().hex,
        "platform": platform.platform(),
        "machine": platform.node(),
        "cpu": cpu,
        "threads": os.cpu_count(),
        "trials": trials,
        "plan": plan,
        "canary": test,
        "inputs": inputs,
        "engines": {
            n: {"version": slicers.VERSIONS[n], "sha256": digest(slicers.program(n))}
            for n in engines
        },
        "manifest": digest(ROOT / "corpus/manifest.json"),
        "configs": {p.name: digest(p) for p in (ROOT / "configs").iterdir()},
    }
    (out / "run.json").write_text(json.dumps(meta, indent=2))
    print("RSS canary", test, flush=True)
    order = ["startup", *CASES]
    for case in cases:
        i = order.index(case)
        profile = CASES.get(case, {}).get("profile", "standard")
        folder = profiles.build(profile)
        for trial in plan.get(case, range(trials + 1)):
            offset = (i + trial * max(1, len(engines) // 3)) % len(engines)
            for position, name in enumerate(engines[offset:] + engines[:offset]):
                dest = out / case / str(trial) / name
                dest.mkdir(parents=True)
                output = dest / (
                    "plate_1.gcode" if name in slicers.PLATE else "p.gcode"
                )
                child = env.copy()
                args = slicers.command(
                    name, INPUTS / (case + ".stl"), output, child, folder
                )
                with (dest / "log").open("wb") as log:
                    before = pressure()
                    row = {
                        "case": case,
                        "trial": trial,
                        "slicer": name,
                        "position": position,
                        "profile": profile,
                        "start": time.time(),
                        "load1": os.getloadavg()[0]
                        if hasattr(os, "getloadavg")
                        else None,
                    }
                    row.update(invoke(args, log, child))
                    row["stall_s"] = (pressure() - before) / 1e6
                row.update(
                    bytes=output.stat().st_size if output.exists() else 0,
                    sha256=digest(output) if output.exists() else "",
                    args=list(map(str, args)),
                )
                (dest / "measurement.json").write_text(json.dumps(row))
                print(
                    case,
                    trial,
                    name,
                    round(row["wall_s"], 3),
                    row["code"],
                    row["bytes"],
                    flush=True,
                )
        (out / case / "done").touch()
