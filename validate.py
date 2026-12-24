import math
import re

FILAMENT_AREA = math.pi * (1.75 / 2) ** 2


def reported_volume(path, name, raw):
    if name == "classic":
        return float(re.search(rb"filament used = ([0-9.]+)mm", raw)[1]) * FILAMENT_AREA
    if name == "cura":
        log = path.with_name("log").read_bytes()
        return float(re.search(rb"Filament \(mm\^3\): ([\d.]+)", log)[1])
    pattern = rb"; (?:filament used|total filament length) \[mm\] [=:] ([\d.]+)"
    return float(re.search(pattern, raw)[1]) * FILAMENT_AREA


def inspect_gcode(path, name, height):
    raw = path.read_bytes()
    z = extrusion = length = 0.0
    relative = False
    layers = moves = 0
    heights = set()

    for line in raw.splitlines():
        if line.startswith((b";LAYER_CHANGE", b"; CHANGE_LAYER", b";LAYER:")):
            layers += 1
        code = line.partition(b";")[0].rstrip()
        if not code:
            continue
        parts = code.split()
        op = parts[0]
        if op in (b"M82", b"M83"):
            relative = op == b"M83"
        if op not in (b"G0", b"G1", b"G2", b"G3", b"G92"):
            continue
        fields = {word[:1]: word[1:] for word in parts[1:]}
        if op == b"G92":
            if b"E" in fields:
                extrusion = float(fields[b"E"])
            continue
        if b"Z" in fields:
            z = float(fields[b"Z"])
        if b"E" not in fields:
            continue
        value = float(fields[b"E"])
        delta = value if relative else value - extrusion
        extrusion = extrusion + value if relative else value
        if layers and delta > 0 and (b"X" in fields or b"Y" in fields):
            heights.add(round(z, 3))
            length += delta
            moves += 1

    top = max(heights, default=0)
    return dict(
        valid=moves > 0 and layers == len(heights) and abs(top - height) <= 0.21,
        layers=layers, extrusion_z_count=len(heights), max_print_z_mm=top,
        filament_mm3=round(length * FILAMENT_AREA, 6),
        reported_mm3=round(reported_volume(path, name, raw), 4),
        extruding_moves=moves,
    )
