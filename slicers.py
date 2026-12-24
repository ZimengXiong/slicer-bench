import json
from pathlib import Path

VERSIONS = {
    "new": "0.6.0",
    "old": "0.5.15",
    "orca": "2.5.4",
    "bambu": "02.09.02.65",
    "prusa": "2.8.1",
    "super": "2.5.59.13",
    "cura": "5.14.1",
}


def pancake(name, model, output):
    engine = next(Path(name).glob("*/resources/engine"))
    args = [
        engine / "nonplanar_slice_tool",
        "--profiles", engine / "resources/profiles",
        "--printer", "Voron 2.4 350 0.4 nozzle",
        "--process", "0.20mm Standard",
        "--filament", "Generic PLA",
        "--force-planar",
    ]
    process = json.loads(Path("../process.json").read_text())
    for key, value in process.items():
        if key not in {"type", "name", "compatible_printers", "from", "instantiation"}:
            args.extend(["--set", f"{key}={value}"])
    return args + ["-o", output, model]


def cura(model, output, env):
    root = Path("cura/squashfs-root").resolve()
    definitions = root / "share/cura/resources/definitions"
    env["LD_LIBRARY_PATH"] = str(root)
    env["CURA_ENGINE_SEARCH_PATH"] = str(definitions)
    args = [
        "/lib64/ld-linux-x86-64.so.2", root / "CuraEngine", "slice",
        "-j", definitions / "fdmprinter.def.json",
    ]
    for setting in [
        "machine_width=350", "machine_depth=350", "machine_height=350",
        "machine_center_is_zero=false", "center_object=true",
        "machine_nozzle_size=0.4", "material_diameter=1.75",
        "layer_height=0.2", "layer_height_0=0.2", "wall_line_count=4",
        "top_layers=4", "bottom_layers=4", "infill_sparse_density=40",
        "infill_pattern=gyroid", "infill_line_distance=1.0", "infill_line_width=0.4",
        "support_enable=false", "roofing_layer_count=0", "flooring_layer_count=0",
        "adhesion_type=none",
    ]:
        args.extend(["-s", setting])
    return args + [
        "-e0", "-s", "material_diameter=1.75", "-s", "machine_nozzle_size=0.4",
        "-o", output, "-l", model,
    ]


def command(name, model, output, env):
    if name in ("new", "old"):
        return pancake(name, model, output)
    if name == "cura":
        return cura(model, output, env)
    if name in ("orca", "bambu"):
        return [
            f"{name}/squashfs-root/AppRun",
            "--load-settings", "../machine.json;../process.json",
            "--slice", "0", "--orient", "0", "--arrange", "1",
            "--outputdir", output.parent, model,
        ]
    program = "super/superslicer" if name == "super" else "prusa/squashfs-root/AppRun"
    return [
        program, "--export-gcode", "--nozzle-diameter", "0.4",
        "--filament-diameter", "1.75", "--layer-height", "0.2",
        "--first-layer-height", "0.2", "--perimeters", "4",
        "--fill-density", "40%", "--fill-pattern", "gyroid",
        "--top-solid-layers", "4", "--bottom-solid-layers", "4",
        "--skirts", "0", "--bed-shape", "0x0,350x0,350x350,0x350",
        "--center", "175,175", "--output", output, model,
    ]
