import json
from pathlib import Path

ORIGINAL = {
    "new": "0.6.0",
    "old": "0.5.15",
    "orca": "2.5.4",
    "bambu": "02.09.02.65",
    "prusa": "2.8.1",
    "super": "2.5.59.13",
    "cura": "5.14.1",
}


EXTRA = {
    "qidi": "2.07.02.73",
    "elegoo": "1.5.3.5",
    "snap": "2.4.3",
    "flash": "1.7.8",
    "any": "2.0.0.7",
    "prusa_flatpak": "2.9.8",
    "classic": "1.3.0",
}
CI = {"gladius": "0.3.0a", "dev": "0.6.1-dev"}
VERSIONS = ORIGINAL | EXTRA
PLATE = {"orca", "bambu", "qidi", "elegoo", "snap", "flash", "any"}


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
    if name in ("dev", "new", "old"):
        return pancake(name, model, output)
    if name == "cura":
        return cura(model, output, env)
    if name == "gladius":
        identity = [[float(i == j) for j in range(4)] for i in range(4)]
        return [
            "gladius/target/x86_64-unknown-linux-gnu/release/gladius_slicer",
            "-s", Path("../gladius.json").resolve(), "-o", output,
            json.dumps({"Raw": [str(model), identity]}),
        ]
    if name in PLATE:
        app = f"{name}/squashfs-root/AppRun"
        if name == "any":
            env["LD_LIBRARY_PATH"] = str(Path("any/usr/lib").resolve())
            app = "any/usr/bin/AnycubicSlicerNext"
        return [
            app,
            "--load-settings", "../machine.json;../process.json",
            "--slice", "0", "--orient", "0", "--arrange", "1",
            "--outputdir", output.parent, model,
        ]
    settings = [
        "--nozzle-diameter", "0.4",
        "--filament-diameter", "1.75", "--layer-height", "0.2",
        "--first-layer-height", "0.2", "--perimeters", "4",
        "--fill-density", "40%", "--fill-pattern", "grid" if name == "classic" else "gyroid",
        "--top-solid-layers", "4", "--bottom-solid-layers", "4",
        "--skirts", "0", "--bed-shape", "0x0,350x0,350x350,0x350",
    ]
    if name == "classic":
        env["LD_LIBRARY_PATH"] = str(Path("classic/Slic3r/bin").resolve())
        return [
            "classic/Slic3r/perl-local", "-Iclassic/Slic3r/local-lib/lib/perl5",
            "classic/Slic3r/slic3r.pl", *settings, "--print-center", "175,175",
            "--layer-gcode", "layer.txt", "--output", output, model,
        ]
    if name == "prusa_flatpak":
        env["FLATPAK_USER_DIR"] = str(Path("flat").resolve())
        program = [
            "flatpak", "run", "--command=prusa-slicer", f"--filesystem={Path.cwd()}",
            "com.prusa3d.PrusaSlicer",
        ]
    else:
        program = ["super/superslicer" if name == "super" else "prusa/squashfs-root/AppRun"]
    return [*program, "--export-gcode", *settings, "--center", "175,175", "--output", output, model]
