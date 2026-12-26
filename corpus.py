import hashlib
import json
import struct
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORK = ROOT / "work"
MANIFEST = json.loads((ROOT / "corpus/manifest.json").read_text())
MODELS = MANIFEST["models"]
CASES = MANIFEST["cases"]
SHARDS = json.loads((ROOT / "corpus/shards.json").read_text())
INPUTS = WORK / "inputs"
PINNED = {
    name: sha
    for sha, name in (
        line.split()
        for line in (ROOT / "corpus/inputs.sha256").read_text().splitlines()
    )
}
FACE = struct.Struct("<12x9f2x")


def plan(items, trials):
    result = {}
    for item in items:
        name, _, chosen = item.partition(":")
        if name not in CASES:
            raise ValueError(f"unknown case {name}")
        picked = [int(t) for t in chosen.split(",")] if chosen else range(1, trials + 1)
        taken = result.setdefault(name, [])
        if set(taken) & set(picked) or not set(picked) <= set(range(1, trials + 1)):
            raise ValueError(f"repeated or unknown trial in {item}")
        taken.extend(picked)
    return result


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1048576), b""):
            h.update(chunk)
    return h.hexdigest()


def download(key):
    model = MODELS[key]
    path = WORK / "raw" / (key + ".stl")
    if path.exists() and digest(path) == model["sha256"]:
        return
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        target = Path(tmp) / "model"
        subprocess.run(
            [
                "curl",
                "-fsSL",
                "--retry",
                "4",
                "--max-time",
                "180",
                model["url"],
                "-o",
                target,
            ],
            check=True,
        )
        if digest(target) != model["sha256"]:
            raise ValueError(f"{key} checksum mismatch")
        target.replace(path)


def vertices(name, scale):
    if name == "startup":
        for i in range(3):
            for j in (0, 1):
                for a, b in (
                    [(0, 0), (1, 0), (1, 1), (1, 1), (0, 1), (0, 0)]
                    if j
                    else [(0, 0), (0, 1), (1, 1), (1, 1), (1, 0), (0, 0)]
                ):
                    v = [j * 4, a * 4, b * 4]
                    yield tuple(v[-i:] + v[:-i])
        return
    raw = (WORK / "raw" / (name + ".stl")).read_bytes()
    if len(raw) != 84 + 50 * struct.unpack_from("<I", raw, 80)[0]:
        raise ValueError(name)
    turn = MODELS[name]["turn"]
    for t in FACE.iter_unpack(memoryview(raw)[84:]):
        for i in (0, 3, 6):
            x, y, z = t[i : i + 3]
            if turn == "x-":
                x, z = z, -x
            yield x * scale, y * scale, z * scale


def pack(name, case):
    cols = case["columns"]
    rows = (len(case["parts"]) + cols - 1) // cols
    pieces = []
    for i, key in enumerate(case["parts"]):
        lo = [float("inf")] * 3
        hi = [-float("inf")] * 3
        for v in vertices(key, case["scale"]):
            for d in range(3):
                lo[d] = min(lo[d], v[d])
                hi[d] = max(hi[d], v[d])
        width, depth, height = (b - a for a, b in zip(lo, hi))
        if width > 350 / cols - 4 or depth > 350 / rows - 4 or not 0 < height <= 350:
            raise ValueError(key)
        x = 350 * (i % cols + 0.5) / cols - width / 2
        y = 350 * (i // cols + 0.5) / rows - depth / 2
        pieces.append(
            (key, (x - lo[0], y - lo[1], -lo[2]), [x, y, x + width, y + depth, height])
        )
    boxes = [box for _, _, box in pieces]
    dx, dy = [
        175 - (min(b[i] for b in boxes) + max(b[i + 2] for b in boxes)) / 2
        for i in (0, 1)
    ]
    path = INPUTS / (name + ".stl")
    with path.open("wb") as f:
        f.write(bytes(84))
        for key, (x, y, z), box in pieces:
            box[:4] = [a + b for a, b in zip(box, [dx, dy, dx, dy])]
            it = vertices(key, case["scale"])
            for a, b, c in zip(it, it, it):
                f.write(
                    FACE.pack(
                        *(
                            coord + shift
                            for v in (a, b, c)
                            for coord, shift in zip(v, (x + dx, y + dy, z))
                        )
                    )
                )
        count = (f.tell() - 84) // 50
        f.seek(80)
        f.write(struct.pack("<I", count))
    info = {
        "sha256": digest(path),
        "triangles": count,
        "boxes": boxes,
        "height": max(b[4] for b in boxes),
    }
    if info["sha256"] != PINNED[path.name]:
        raise ValueError(f"{name} generated geometry differs from the pinned STL")
    path.with_suffix(".json").write_text(json.dumps(info))
    print(name, count, info["sha256"], flush=True)


def fetch(names):
    INPUTS.mkdir(exist_ok=True, parents=True)
    (WORK / "raw").mkdir(exist_ok=True)
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(download, sorted({k for n in names for k in CASES[n]["parts"]})))
    pack("startup", {"columns": 1, "parts": ["startup"], "scale": 1})
    for n in names:
        pack(n, CASES[n])
