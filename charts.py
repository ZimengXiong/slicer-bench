import csv
import math

import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from matplotlib.font_manager import fontManager

LABELS = {
    "dev": "Pancake 0.6.2-dev",
    "low": "0.6.2-dev low memory",
    "prev": "Pancake 0.6.1-dev",
    "old": "Pancake 0.5.15",
    "orca": "OrcaSlicer",
    "prusa": "PrusaSlicer",
    "bambu": "Bambu Studio",
    "cura": "CuraEngine",
    "super": "SuperSlicer",
}


def draw(out):
    fonts = {f.name for f in fontManager.ttflist}
    family = next(
        f for f in ["Liberation Sans", "Nimbus Sans", "Inter", "Arial"] if f in fonts
    )
    plt.rcParams.update(
        {
            "font.family": family,
            "font.size": 10,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "savefig.dpi": 300,
            "text.parse_math": False,
        }
    )
    with (out / "summary.csv").open() as f:
        rows = [r for r in csv.DictReader(f) if r["scope"] == "valid"]
    with (out / "cases.csv").open() as f:
        pairs = list(csv.DictReader(f))
    chart = out / "charts"
    chart.mkdir(exist_ok=True)
    overall = [r for r in rows if r["category"] == "Overall"]
    engines = [r["slicer"] for r in overall]
    labels = [LABELS[n] for n in engines]
    colors = [f"C{i}" for i in range(len(engines))]
    cats = list(
        dict.fromkeys(r["category"] for r in rows if r["category"] != "Overall")
    )

    def save(fig, name):
        fig.savefig(chart / (name + ".png"), facecolor="white")
        plt.close(fig)

    def bars(ax, group, key):
        values = [float(r[key]) if r[key] else 0 for r in group]
        bars = ax.barh(range(len(values)), values, color=colors, height=0.68)
        ax.set_yticks(range(len(values)), labels)
        ax.yaxis.set_inverted(True)
        ax.set_xlim(0, max(values + [1]) * 1.33)
        ax.bar_label(
            bars,
            labels=[
                (f"{v:.2f}×" if key == "speed" else f"{v:.0f}") if v else "N/A"
                for v in values
            ],
            padding=4,
            fontsize=9,
        )

    fig, axes = plt.subplots(
        1, 2, figsize=(10.5, 4.6), sharey=True, layout="constrained"
    )
    for ax, key, title in zip(
        axes, ["speed", "rss_mib"], ["Speed relative to OrcaSlicer", "Peak RSS (MiB)"]
    ):
        bars(ax, overall, key)
        ax.set_title(title)
    fig.suptitle("All valid pairs, including parity differences")
    save(fig, "overall")
    cols = min(2, len(cats))
    fig, axes = plt.subplots(
        math.ceil(len(cats) / cols),
        cols,
        figsize=(12, 3.2 * math.ceil(len(cats) / cols)),
        layout="constrained",
        squeeze=False,
    )
    xmax = 1.25 * max([float(r["speed"]) for r in rows if r["speed"]] + [1])
    for ax, cat in zip(axes.flat, cats):
        bars(ax, [r for r in rows if r["category"] == cat], "speed")
        ax.set_xlim(0, xmax)
        ax.set_title(cat)
    for ax in list(axes.flat)[len(cats) :]:
        ax.remove()
    fig.suptitle("Speed relative to OrcaSlicer, including parity differences")
    save(fig, "categories")
    cases = list(dict.fromkeys(r["case"] for r in pairs))
    lookup = {(r["case"], r["slicer"]): r for r in pairs}
    scores = []
    for case in cases:
        scores.append(
            [
                math.log2(float(lookup[case, n]["speed"]))
                if lookup[case, n]["speed"]
                else math.nan
                for n in engines
            ]
        )
    fig, ax = plt.subplots(
        figsize=(max(7, 1.15 * len(labels) + 2), max(4, 0.34 * len(cases) + 2.5)),
        layout="constrained",
    )
    limit = max([1] + [abs(x) for row in scores for x in row if math.isfinite(x)])
    ax.imshow(
        scores,
        aspect="auto",
        cmap="RdBu",
        norm=TwoSlopeNorm(0, -limit, limit),
        interpolation="none",
    )
    for y, case in enumerate(cases):
        for x, n in enumerate(engines):
            v = scores[y][x]
            value = (
                (f"{2**v:.2f}" + ("" if lookup[case, n]["matched"] == "True" else "*"))
                if math.isfinite(v)
                else "Invalid"
            )
            ax.text(
                x,
                y,
                value,
                ha="center",
                va="center",
                color="white" if abs(v) > 0.63 * limit else "black",
                fontsize=9,
            )
    ax.set_xticks(range(len(labels)), labels, rotation=30, ha="right")
    ax.set_yticks(range(len(cases)), [k.replace("_", " ") for k in cases])
    ax.set_title(
        "Speed vs OrcaSlicer     Blue above 1×     Red below 1×     * parity difference",
        pad=10,
        fontsize=11,
    )
    save(fig, "wins-losses")
    with (out / "pairwise.csv").open() as f:
        pairs = {
            (r["candidate"], r["baseline"]): r
            for r in csv.DictReader(f)
            if r["scope"] == "valid"
        }
    fig, ax = plt.subplots(
        figsize=(max(8, len(labels) + 1), max(5, len(labels) * 0.75 + 2)),
        layout="constrained",
    )
    delta = []
    for a in engines:
        line = []
        for b in engines:
            row = pairs[a, b]
            line.append(
                (int(row["speed_wins"]) - int(row["speed_losses"]))
                / max(1, int(row["n"]))
            )
        delta.append(line)
    ax.imshow(delta, aspect="auto", vmin=-1, vmax=1, cmap="RdBu", interpolation="none")
    for y, a in enumerate(engines):
        for x, b in enumerate(engines):
            r = pairs[a, b]
            label = f"{r['speed_wins']} / {r['speed_losses']}" if a != b else "—"
            if int(r["n"]) < len(cases):
                label += "*"
            ax.text(
                x,
                y,
                label,
                ha="center",
                va="center",
                color="white" if abs(delta[y][x]) > 0.58 else "black",
            )
    ax.set_yticks(range(len(labels)), labels)
    ax.set_xticks(range(len(labels)), labels, rotation=30, ha="right")
    ax.set_title(
        f"Row wins / losses against column, including parity differences ({len(cases)} cases)",
        pad=12,
    )
    if any(int(r["n"]) < len(cases) for r in pairs.values()):
        ax.set_xlabel("* Missing or invalid pairs excluded")
    save(fig, "pairwise")
