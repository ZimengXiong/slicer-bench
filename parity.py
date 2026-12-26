import csv
import json
import math
import os
import re
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor

import profiles
import slicers
from corpus import CASES, PINNED, ROOT, WORK, digest

CHECKER = WORK / ("paths.exe" if os.name == "nt" else "paths")
TARGETS = dict(
    outer=(0.42, 120, 3000),
    inner=(0.45, 200, 5000),
    sparse=(0.45, 200, 5000),
    travel=(0, 350, 7000),
)
KEYS = set(
    [
        "layer_height",
        "initial_layer_print_height",
        "first_layer_height",
        "wall_generator",
        "wall_loops",
        "perimeters",
        "perimeter_generator",
        "fill_pattern",
        "sparse_infill_pattern",
        "sparse_infill_density",
        "fill_density",
        "top_shell_layers",
        "bottom_shell_layers",
        "top_solid_layers",
        "bottom_solid_layers",
        "seam_position",
        "small_perimeter_speed",
        "enable_support",
        "support_material",
        "support_type",
        "support_style",
        "support_material_style",
        "binary_gcode",
    ]
)


def compile_checker():
    WORK.mkdir(exist_ok=True)
    compiler = "g++" if os.name == "nt" else "c++"
    args = ["cc-gate"] if shutil.which("cc-gate") else []
    subprocess.run(
        [*args, compiler, "-std=c++17", "-O3", ROOT / "paths.cpp", "-o", CHECKER],
        check=True,
    )


def write(path, rows):
    keys = dict.fromkeys(k for row in rows for k in row)
    with path.open("w", encoding="utf8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(rows)


def same(a, b):
    a, b = [str(v).strip().strip('"') for v in (a, b)]
    if a == b or (a == "0" and b == "disabled"):
        return True
    try:
        return float(a) == float(b)
    except ValueError:
        return False


def metadata(path, settings):
    with path.open("rb") as f:
        head = f.read(131072)
        f.seek(max(path.stat().st_size - 131072, 0))
        tail = f.read()
    text = (head + b"\n" + tail).decode(errors="replace")
    reported = dict(re.findall(r"^; ([a-z_0-9]+) = ([^\r\n]*)", text, re.MULTILINE))
    changed = {
        k: f"{v} -> {reported[k]}"
        for k, v in settings.items()
        if k in reported and not same(v, reported[k])
    }
    source = re.findall(
        r"^; ?(?:generated (?:by|with)|BambuStudio |pancakeslicer_build =)[^\r\n]+",
        head.decode(errors="replace"),
        re.MULTILINE | re.IGNORECASE,
    )
    complete = any(
        s in tail[-4096:]
        for s in [
            b"config = end",
            b";End of Gcode",
            b"EXECUTABLE_BLOCK_END",
            b"estimated first layer printing time",
            b"CONFIG_BLOCK_END",
        ]
    )
    length = re.search(
        r"^; *(?:total filament length|filament used) *(?:\[mm\])? *[=:] *([\d.]+)(m?)",
        text,
        re.I | re.M,
    )
    reported_volume = (
        float(length[1]) * (1000 if length[2] else 1) * math.pi * 0.875**2
        if length
        else 0
    )
    return dict(
        reported_mm3=reported_volume,
        header=" / ".join(source),
        changed=json.dumps(changed, sort_keys=True),
        unreported=" ".join(sorted(settings.keys() - reported.keys())),
        text=not head.startswith(b"GCDE") and b"\0" not in head + tail,
        complete=complete,
    )


def assess(row, ref, info):
    layer = profiles.LAYERS.get(row["profile"], 0.2)
    fatal = []
    mismatch = []
    note = []
    name = row["slicer"]
    profile = row["profile"]
    if row.get("error"):
        return dict(
            valid=False,
            matched=False,
            errors=row["error"],
            differences="",
            exceptions="",
        )
    expected = {
        "bambu": "BambuStudio 02.09.02.65",
        "orca": "OrcaSlicer 2.5.4",
        "prusa": "PrusaSlicer 2.9.8",
        "super": "SuperSlicer 2.5.59.13",
        "cura": "Cura_SteamEngine 5.14.1",
    }
    if expected.get(name, "pancakeslicer_build =") not in row["header"]:
        fatal.append("unexpected generator")
    if not row["text"] or not row["complete"] or row["invalid"]:
        fatal.append("format or motion")
    if row["moves"] < 10 or row["filament_mm3"] <= 0 or not row["outer_mm"]:
        fatal.append("empty extrusion")
    if abs(row["reported_mm3"] - row["total_mm3"]) > max(0.2, 0.01 * row["total_mm3"]):
        fatal.append("reported filament")
    if row["parts"] != len(info["boxes"]) or row["outside"]:
        fatal.append("part coverage")
    if (
        abs(row["z"] - info["height"]) > 1.1 * layer
        or abs(row["layers"] - info["height"] / layer) > 1.1
    ):
        fatal.append("mesh height or missing layers")
    if (profile in ("tree", "normal")) != (row["support_mm3"] > 0):
        fatal.append("support presence")
    if not ref or ref.get("error"):
        mismatch.append("missing reference")
    else:
        if row["layers"] != ref["layers"] or abs(row["z"] - ref["z"]) > 0.001:
            mismatch.append("layer count or Z")
        for k, tol in [("filament_mm3", 0.05), ("total_mm3", 0.05), ("moves", 0.25)]:
            if abs(row[k] / max(ref[k], 1e-9) - 1) > tol:
                mismatch.append(k)
        if row["iou"] < 0.95:
            mismatch.append("outline")
    for role, (width, speed, accel) in TARGETS.items():
        if not row[role + "_mm"]:
            if ref and ref.get(role + "_mm", 0) > 10:
                mismatch.append(role + " absent")
            continue
        for metric, target, tol in [
            ("width", width, 0.05),
            ("speed", speed, 0.03),
            ("accel", accel, 0.03),
        ]:
            key = role + "_" + metric
            if target and abs(row[key] / target - 1) > tol:
                mismatch.append(key)
        if row[role + "_target_share"] < 0.95:
            mismatch.append(role + " speed share")
    if row["arcs"]:
        mismatch.append("arcs despite disabled fitting")
    changed = json.loads(row["changed"])
    mismatch.extend(sorted(KEYS.intersection(changed)))
    if name == "cura":
        note.append(
            "rectangular flow conversion, gyroid spacing calibrated, no embedded profile"
        )
        if profile == "classic":
            mismatch.append("Arachne only")
    if name == "super" and profile == "tree":
        mismatch.append("grid substituted for tree")
    if name == "prusa":
        note.append("120 mm/s small perimeters can also slow inner walls")
    if profile in ("tree", "normal"):
        note.append("support geometry varies by implementation")
    return dict(
        valid=not fatal,
        matched=not (fatal or mismatch),
        errors=" | ".join(fatal),
        differences=" | ".join(mismatch),
        exceptions=" | ".join(note),
    )


def group(out, meta, case, trial, folders):
    profile = CASES.get(case, {}).get("profile", "standard")
    info = meta["inputs"][case]
    rows = {}
    paths = []
    for n in sorted(meta["engines"], key=lambda n: n != "orca"):
        dest = out / case / str(trial) / n
        row = dict(
            run_id=meta["run_id"],
            case=case,
            trial=trial,
            slicer=n,
            profile=profile,
            category=CASES.get(case, {}).get("category", "Startup"),
        )
        rows[n] = row
        try:
            measurement = json.loads((dest / "measurement.json").read_text())
            if any(
                measurement[k] != row[k] for k in ("case", "trial", "slicer", "profile")
            ):
                raise ValueError("measurement identity")
            args = measurement.pop("args")
            if ("--low-memory" in args) != (n == "low"):
                raise ValueError("memory mode")
            if n in ("dev", "low", "old", "prev") and "--force-planar" not in args:
                raise ValueError("planar slicing required")
            row.update(measurement)
            if (
                row["code"]
                or row["expired"]
                or not row["bytes"]
                or min(row["wall_s"], row["peak_rss_kib"]) <= 0
            ):
                raise ValueError("slicer error or missing output")
            (path,) = dest.glob("*.gcode")
            if path.stat().st_size != row["bytes"] or digest(path) != row["sha256"]:
                raise ValueError("G-code checksum")
            row.update(metadata(path, slicers.settings(n, folders[profile])))
            paths.append(path)
        except (OSError, ValueError, KeyError) as e:
            row["error"] = str(e)
    if paths:
        boxes = "\n".join(" ".join(map(str, b)) for b in info["boxes"])
        values = subprocess.check_output(
            [CHECKER, str(profiles.LAYERS.get(profile, 0.2)), *paths],
            input=boxes,
            text=True,
        )
        for path, line in zip(paths, values.splitlines(), strict=True):
            row = rows[path.parent.name]
            row.update(json.loads(line))
            row["total_mm3"] = row["filament_mm3"] + row["support_mm3"]
            row["rss_mib"] = row["peak_rss_kib"] / 1024
    ref = rows["orca"]
    for row in rows.values():
        row.update(assess(row, ref, info))
        if not ref["valid"]:
            row["matched"] = False
    return list(rows.values())


def verify(out):
    meta = json.loads((out / "run.json").read_text())
    if meta["manifest"] != digest(ROOT / "corpus/manifest.json") or any(
        digest(ROOT / "configs" / k) != v for k, v in meta["configs"].items()
    ):
        raise ValueError("manifest or profiles changed")
    if (
        not 298 <= meta["canary"]["peak_rss_kib"] / 1024 <= 370
        or meta["canary"]["code"]
        or meta["trials"] < 3
    ):
        raise ValueError("RSS canary or trial count")
    for case, info in meta["inputs"].items():
        if info["sha256"] != PINNED[case + ".stl"]:
            raise ValueError(f"unexpected geometry for {case}")
    compile_checker()
    folders = {p: profiles.build(p) for p in profiles.PROFILES}
    tasks = [
        (case, t)
        for case in meta["inputs"]
        for t in range(int(case != "startup"), meta["trials"] + 1)
    ]
    rows = []
    with ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        for batch in pool.map(lambda ct: group(out, meta, *ct, folders), tasks):
            rows.extend(batch)
    write(out / "trials.csv", rows)
    write(
        out / "parity.csv",
        [
            {k: v for k, v in r.items() if k not in ("header", "unreported", "changed")}
            for r in rows
        ],
    )
    failures = [r for r in rows if not r["valid"]]
    differences = [r for r in rows if not r["matched"]]
    print(
        f"{len(rows)} slices, {len(failures)} invalid, {len(differences)} outside parity including invalid"
    )
    if failures:
        raise SystemExit(2)
    if differences:
        raise SystemExit(1)
