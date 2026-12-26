import csv
import json
import math
import statistics as st
from collections import Counter, defaultdict

from corpus import CASES
from parity import write


def quantile(values, p):
    a = sorted(values)
    x = (len(a) - 1) * p
    i = int(x)
    return a[i] + (a[math.ceil(x)] - a[i]) * (x - i)


def distribution(rows, key):
    vals = [float(r[key]) for r in rows]
    return {
        key + "_" + k: quantile(vals, p)
        for k, p in [("median", 0.5), ("q1", 0.25), ("q3", 0.75), ("p90", 0.9)]
    }


def read(out):
    folders = (
        [out]
        if (out / "run.json").exists()
        else sorted(p.parent for p in out.glob("*/run.json"))
    )
    meta = []
    rows = []
    done = set()
    for folder in folders:
        m = json.loads((folder / "run.json").read_text())
        if any(prev["run_id"] == m["run_id"] for prev in meta):
            raise ValueError("duplicate run ID")
        if meta and m["platform"].split("-")[0] != meta[0]["platform"].split("-")[0]:
            raise ValueError("do not pool operating systems")
        if meta and any(
            m[k] != meta[0][k] for k in ("manifest", "engines", "configs", "trials")
        ):
            raise ValueError("inconsistent shards")
        plan = m.get("plan") or {
            c: range(1, m["trials"] + 1) for c in m["inputs"] if c != "startup"
        }
        pairs = {(c, t) for c, ts in plan.items() for t in ts}
        if done & pairs:
            raise ValueError("duplicate trials across shards")
        done |= pairs
        meta.append(m)
        with (folder / "trials.csv").open(encoding="utf8") as f:
            batch = list(csv.DictReader(f))
        found = {(r["run_id"], r["case"], int(r["trial"]), r["slicer"]) for r in batch}
        expected = {
            (m["run_id"], case, i, n)
            for case in m["inputs"]
            for i in plan.get(case, range(m["trials"] + 1))
            for n in m["engines"]
        }
        if found != expected or len(found) != len(batch):
            raise ValueError("incomplete or duplicated measurements")
        rows.extend(batch)
    if not meta:
        raise ValueError("run.json missing")
    if done != {(c, t) for c, _ in done for t in range(1, meta[0]["trials"] + 1)}:
        raise ValueError("missing trials")
    if len(meta) > 1:
        write(out / "trials.csv", rows)
    return meta, rows


def geom(rows, key):
    return st.geometric_mean(r[key] for r in rows) if rows else None


def summarize(data, names, categories, mode):
    summary = []
    for name in names:
        totals = []
        for cat in [*categories, "Overall"]:
            group = [
                r
                for r in data
                if r["slicer"] == name and (cat == "Overall" or r["category"] == cat)
            ]
            valid = [r for r in group if r[mode]]
            sample = totals if cat == "Overall" else valid
            row = {
                "scope": mode,
                "slicer": name,
                "category": cat,
                "n": len(valid),
                "cases": len(group),
                "matched": sum(r["matched"] for r in group),
                "categories": len({r["category"] for r in valid}),
            }
            for key in ("speed", "rss_mib", "ram_ratio", "wall_s"):
                row[key] = geom(sample, key)
            for metric, key in [("speed", "speed"), ("memory", "ram_ratio")]:
                row[metric + "_wins"] = sum(r[key] > 1 for r in valid)
                row[metric + "_losses"] = sum(r[key] < 1 for r in valid)
                row[metric + "_ties"] = sum(r[key] == 1 for r in valid)
                for outcome in ("wins", "losses"):
                    row[metric + "_" + outcome + "_pct"] = (
                        100 * row[metric + "_" + outcome] / len(valid)
                        if valid
                        else None
                    )
            if cat != "Overall" and valid:
                totals.append(row)
            summary.append(row)
    return summary


def comparisons(samples, cases, names):
    rows = []
    for candidate in names:
        for baseline in names:
            ratios = []
            for case in cases:
                a, b = samples[case, candidate], samples[case, baseline]
                if not all(r["valid"] == "True" for r in a + b):
                    continue
                ratios.append(
                    {
                        "category": CASES[case]["category"],
                        "matched": all(
                            r["matched"] == "True"
                            for r in a + b + samples[case, "orca"]
                        ),
                        "speed": st.median(
                            float(y["wall_s"]) / float(x["wall_s"])
                            for x, y in zip(a, b, strict=True)
                        ),
                        "ram_ratio": st.median(
                            float(y["rss_mib"]) / float(x["rss_mib"])
                            for x, y in zip(a, b, strict=True)
                        ),
                    }
                )
            for mode in ("valid", "matched"):
                subset = [r for r in ratios if mode == "valid" or r["matched"]]
                cats = sorted({r["category"] for r in subset})
                row = {
                    "candidate": candidate,
                    "baseline": baseline,
                    "scope": mode,
                    "n": len(subset),
                    "cases": len(cases),
                    "categories": len(cats),
                }
                for k in ("speed", "ram_ratio"):
                    means = [
                        geom([r for r in subset if r["category"] == c], k) for c in cats
                    ]
                    row[k] = st.geometric_mean(means) if means else None
                    row[k + "_wins"] = sum(r[k] > 1 for r in subset)
                    row[k + "_losses"] = sum(r[k] < 1 for r in subset)
                    row[k + "_ties"] = sum(r[k] == 1 for r in subset)
                rows.append(row)
    return rows


def versus(samples, cases, names, base="dev"):
    rows = []
    for name in names:
        group = []
        for case in cases:
            mine, ref = samples[case, name], samples[case, base]
            if not all(r["valid"] == "True" for r in mine + ref):
                continue
            ratio = [
                float(a["wall_s"]) / float(b["wall_s"])
                for a, b in zip(mine, ref, strict=True)
            ]
            group.append(
                {
                    "case": case,
                    "category": CASES[case]["category"],
                    "time": st.median(ratio),
                    "time_q1": quantile(ratio, 0.25),
                    "time_q3": quantile(ratio, 0.75),
                    "wall_s": st.median(float(r["wall_s"]) for r in mine),
                    "rss_mib": st.median(float(r["rss_mib"]) for r in mine),
                }
            )
        keys = ["time", "time_q1", "time_q3", "wall_s", "rss_mib"]
        totals = [
            {"case": "", "category": c, "n": len(g)} | {k: geom(g, k) for k in keys}
            for c in dict.fromkeys(r["category"] for r in group)
            for g in [[r for r in group if r["category"] == c]]
        ]
        overall = {"case": "", "category": "Overall", "n": len(group)} | {
            k: geom(totals, k) for k in keys
        }
        rows.extend(
            {"slicer": name, "baseline": base, "n": 1} | r
            for r in [*group, *totals, overall]
        )
    return rows


def fmt(x, places=2):
    return f"{x:.{places}f}" if x is not None else "—"


def generate(out):
    meta, all_rows = read(out)
    main = meta[0]
    names = main["engines"]
    cases = [c for c in CASES if any(c in m["inputs"] for m in meta)]
    categories = list(dict.fromkeys(CASES[k]["category"] for k in cases))
    samples = defaultdict(list)
    for r in all_rows:
        if int(r["trial"]) > 0:
            samples[r["case"], r["slicer"]].append(r)
    data = []
    for case in ["startup", *cases]:
        ref = samples[case, "orca"]
        for name in names:
            rows = samples[case, name]
            matched = all(r["matched"] == "True" for r in rows + ref)
            valid = all(r["valid"] == "True" for r in rows + ref)
            row = {
                "case": case,
                "slicer": name,
                "category": rows[0]["category"],
                "valid": valid,
                "matched": matched,
                "issues": " / ".join(
                    sorted(
                        {
                            r[k]
                            for r in rows + ref
                            for k in ("errors", "differences")
                            if r[k]
                        }
                    )
                ),
            }
            if valid:
                for k in ("wall_s", "rss_mib"):
                    row.update(distribution(rows, k))
                for k, key in [("speed", "wall_s"), ("ram_ratio", "rss_mib")]:
                    row[k] = st.median(
                        float(a[key]) / float(b[key])
                        for a, b in zip(ref, rows, strict=True)
                    )
                row.update(
                    rss_mib=row["rss_mib_median"],
                    wall_s=row["wall_s_median"],
                    worst_iou=min(float(r["iou"]) for r in rows),
                    move_ratio=st.median(
                        float(b["moves"]) / float(a["moves"]) for a, b in zip(ref, rows)
                    ),
                    volume_ratio=st.median(
                        float(b["total_mm3"]) / float(a["total_mm3"])
                        for a, b in zip(ref, rows)
                    ),
                )
            data.append(row)
    startup = data[: len(names)]
    data = data[len(names) :]
    write(out / "startup.csv", startup)
    write(out / "cases.csv", data)
    summary = [
        r
        for mode in ("valid", "matched")
        for r in summarize(data, names, categories, mode)
    ]
    write(out / "summary.csv", summary)
    pairs = comparisons(samples, cases, names)
    write(out / "pairwise.csv", pairs)
    relative = versus(samples, cases, names) if "dev" in names else []
    write(out / "versus-dev.csv", relative)
    invalid = sum(r["valid"] != "True" for r in all_rows)
    unmatched = sum(r["matched"] != "True" and r["valid"] == "True" for r in all_rows)
    loads = [float(r["load1"]) for r in all_rows if r.get("load1")]
    stalls = sum(float(r.get("stall_s") or 0) for r in all_rows)
    elapsed = sum(float(r.get("wall_s") or 0) for r in all_rows)
    measurement_rows = [r for r in all_rows if r["case"] != "startup"]
    measured_matches = sum(r["matched"] == "True" for r in measurement_rows)
    common = [c for c in cases if all(r["matched"] for r in data if r["case"] == c)]
    low = min(m["canary"]["peak_rss_kib"] for m in meta) / 1024
    high = max(m["canary"]["peak_rss_kib"] for m in meta) / 1024
    canary = f"{low:.1f}" if len(meta) == 1 else f"{low:.1f}–{high:.1f}"
    lines = [
        "# Slicer benchmark",
        "",
        f"{len(cases)} cases across {len(categories)} categories, {len(names)} slicer modes and {main['trials']} measured trials per case. "
        + f"Verification covered {len(all_rows)} invocations including startup and warmups. {invalid} invalid, {unmatched} valid with parity differences.",
        "",
        f"{main['platform']} on {len(meta)} {'runner' if len(meta) == 1 else 'runners'}. "
        + ", ".join(sorted({m["cpu"] for m in meta}))
        + ".",
        "",
        f"Peak RSS for the 300 MiB canary including interpreter overhead was {canary} MiB.",
    ]
    if loads:
        lines.extend(
            [
                "",
                f"One-minute system load ranged from {min(loads):.1f} to {max(loads):.1f}.",
            ]
        )
    if stalls:
        lines.extend(
            [
                "",
                f"Memory stalls of the benchmark itself covered {stalls:.1f} s of {elapsed:.1f} s of measurements ({stalls / elapsed:.1%}). Treat close results as uncertain.",
            ]
        )
    lines.extend(
        [
            "",
            f"Of {len(measurement_rows)} scored invocations, {measured_matches} passed parity. {len(common)} of {len(cases)} cases passed for every slicer on every trial.",
            "",
            "## Measurement",
            "",
            "Each process starts fresh. A 4 mm cube warms each executable once. Timed cube runs include slicing and export. No startup time is subtracted. Slicers rotate within each case and trial. Peak memory is the OS process high-water mark (working set on Windows), not the sum of simultaneous processes.",
            "",
            "Speed is OrcaSlicer wall time divided by candidate wall time, paired within the same run, case and trial. Above 1 is faster. RAM is peak MiB, lower is better. Cases use medians, categories use geometric means, and overall gives each represented category equal weight. Wins and losses use the sign of each median paired ratio, with no significance claim. Missing or invalid pairs never count as wins.",
            "",
            "The all-valid comparison includes pairs with unequal work. Matched pairs require both sides to pass every measured trial. Compare coverage before interpreting it. No startup or warmup is scored. With only three measured trials, quartiles and p90 are interpolated descriptions of those trials.",
            "",
            "## Startup and export",
            "",
            "| Slicer | Median ms | Q1–Q3 ms | p90 ms | Peak MiB |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for r in startup:

        def ms(key, r=r):
            return fmt(r["wall_s_" + key] * 1000, 1) if r["valid"] else "—"

        lines.append(
            f"| {names[r['slicer']]['version']} | {ms('median')} | {ms('q1')}–{ms('q3')} | {ms('p90')} | {fmt(r.get('rss_mib'), 1)} |"
        )
    for mode, title in [
        ("valid", "All valid pairs"),
        ("matched", "Matched pairs only"),
    ]:
        lines.extend(
            [
                "",
                "## " + title,
                "",
                "| Slicer | Cases | Categories | Speed × | Peak MiB | Speed W/L/T | Less/more/equal RAM |",
                "|---|---:|---:|---:|---:|---:|---:|",
            ]
        )
        for r in summary:
            if r["category"] == "Overall" and r["scope"] == mode:
                lines.append(
                    f"| {names[r['slicer']]['version']} | {r['n']}/{r['cases']} | {r['categories']} | {fmt(r['speed'])} | {fmt(r['rss_mib'], 1)} | {r['speed_wins']}/{r['speed_losses']}/{r['speed_ties']} | {r['memory_wins']}/{r['memory_losses']}/{r['memory_ties']} |"
                )
    if relative:
        lines.extend(
            [
                "",
                "## Time against PancakeSlicer 0.6.2-dev",
                "",
                "Candidate wall time divided by 0.6.2-dev wall time, paired within the same run, case and trial. Below 1 the candidate is faster than 0.6.2-dev.",
                "",
                "| Category | " + " | ".join(v["version"] for v in names.values()) + " |",
                "|---|" + "---:|" * len(names),
            ]
        )
        for cat in [*categories, "Overall"]:
            cells = [
                next(
                    fmt(r["time"])
                    for r in relative
                    if (r["slicer"], r["case"], r["category"]) == (n, "", cat)
                )
                for n in names
            ]
            lines.append(f"| {cat} | " + " | ".join(cells) + " |")
        faster = [
            f"{names[r['slicer']]['version']} on {r['case']} ({fmt(r['time'])})"
            for r in relative
            if r["case"] and r["time"] < 1
        ]
        lines.extend(["", "Faster than 0.6.2-dev: " + (", ".join(faster) or "none") + "."])
    lines.extend(
        [
            "",
            "## Wins and losses",
            "",
            "Cases where the row is faster / slower than the column, all valid pairs.",
            "",
            "| | " + " | ".join(names) + " |",
            "|---|" + "---:|" * len(names),
        ]
    )
    for a in names:
        cells = [
            f"{r['speed_wins']}/{r['speed_losses']}" if a != r["baseline"] else "—"
            for r in pairs
            if r["candidate"] == a and r["scope"] == "valid"
        ]
        lines.append(f"| {names[a]['version']} | " + " | ".join(cells) + " |")
    lines.extend(
        [
            "",
            "## Parity summary",
            "",
            "| Slicer | Valid cases | Cases in parity | Differences by number of cases |",
            "|---|---:|---:|---|",
        ]
    )
    for n in names:
        mine = [r for r in all_rows if r["slicer"] == n and r["case"] != "startup"]
        bad = {r["case"] for r in mine if r["valid"] != "True"}
        off = {r["case"] for r in mine if r["matched"] != "True"}
        why = Counter(
            w
            for _, w in {
                (r["case"], w)
                for r in mine
                for w in r["differences"].split(" | ")
                if w
            }
        )
        lines.append(
            f"| {names[n]['version']} | {len(cases) - len(bad)}/{len(cases)} | {len(cases) - len(off)}/{len(cases)} | "
            + (", ".join(f"{w} {k}" for w, k in why.most_common()) or "none")
            + " |"
        )
    lines.extend(
        [
            "",
            "## Categories",
            "",
            "Each cell gives speed ×, peak MiB and wins/losses versus OrcaSlicer for all valid pairs.",
            "",
            "| Category | " + " | ".join(v["version"] for v in names.values()) + " |",
            "|---|" + "---:|" * len(names),
        ]
    )
    for cat in categories:
        group = [r for r in summary if r["scope"] == "valid" and r["category"] == cat]
        lines.append(
            "| "
            + cat
            + " | "
            + " | ".join(
                f"{fmt(r['speed'])}× {fmt(r['rss_mib'], 0)} {r['speed_wins']}/{r['speed_losses']}"
                for r in group
            )
            + " |"
        )
    lines.extend(
        [
            "",
            "## Parity",
            "",
            "All slicers consume identical centered binary STLs on a 350 mm bed. Standard uses 0.20 mm layers, two Arachne walls, four top and bottom layers, 15% gyroid and a rear seam. Outer and inner widths are 0.42 and 0.45 mm. Outer, inner and travel targets are 120, 200 and 350 mm/s at 3000, 5000 and 7000 mm/s². Fine and draft use 0.12 and 0.28 mm. Functional uses four walls and 40% gyroid. Classic and Arachne share one socket holder.",
            "",
            "Validity requires intact text output, positive extrusion, agreement with reported filament to 1% or 0.2 mm³, part coverage and height within 1.1 layers of the mesh. Matched pairs require identical layer count and top Z, model and total extrusion volume within 5%, extrusion moves within 25%, and at least 0.95 IoU. IoU pools the intersection and union of outer-wall strokes on each layer, using a 0.42 mm stroke and 0.1 mm pixels. Width comes from flow and path length. Distance-weighted median widths must be within 5%, speeds and accelerations within 3%, with at least 95% of the measured length at target speed after layer one. Arcs and important setting overrides are flagged.",
            "",
            "Cura uses equivalent rectangular bead areas and adjusted gyroid spacing. It emits no full profile and uses Arachne for Classic. SuperSlicer uses grid for tree. Arachne may vary inner widths enough to flag even the reference. Prusa sets small_perimeter_speed to 120 mm/s, which can slow inner walls. Support algorithms produce different quantities of material. Gladius is outside this nine-mode run and has no score.",
            "",
            "The profiles, OS launch adapters and Windows accounting draw on ZimengXiong/slicer-bench at 5841b9d639ddc24a37dd7f065fb7d5b2fa1e9a21. This suite measures end-to-end CLI performance, including desktop initialization, mesh loading and text export. Model sources and transforms are in corpus/manifest.json. The NASA terrain tile and asteroid are scaled to 50% and 20%. Production plates are single meshes with separate shells.",
            "",
            "## Differences by case",
            "",
            "The table includes startup, warmups and all measured trials. trials.csv records every settings mismatch, missing field and exception. cases.csv contains quartiles and p90 for both time and memory. summary.csv includes both scopes. pairwise.csv compares each slicer directly with every other slicer. Its matched rows require both slicers and the OrcaSlicer reference to pass.",
            "",
            "| Case | Slicer | Count | Finding |",
            "|---|---|---:|---|",
        ]
    )
    findings = Counter(
        (r["case"], r["slicer"], r["errors"] or r["differences"] or "reference invalid")
        for r in all_rows
        if r["matched"] != "True"
    )
    for (case, name, why), n in findings.items():
        lines.append(f"| {case} | {name} | {n} | {why.replace(' | ', ', ')} |")
    lines.extend(["", "## Executables", "", "| Slicer | SHA-256 |", "|---|---|"])
    for e in names.values():
        lines.append(f"| {e['version']} | {e['sha256']} |")
    (out / "report.md").write_text("\n".join(lines) + "\n", encoding="utf8")
