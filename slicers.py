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
PLATE = {"orca", "bambu", "qidi", "elegoo", "snap", "flash", "any", "creality"}


CONFIGS = Path(__file__).resolve().parent / "configs"
META = {"type", "name", "from", "instantiation", "compatible_printers", "printer_settings_id",
        "print_settings_id", "filament_settings_id"}
SHARED = [CONFIGS / f"{name}.json" for name in ("machine", "process", "filament")]


def text(value):
    return str(value).lower() if isinstance(value, bool) else str(value)


def options(path, flag):
    if path.suffix == ".json":
        pairs = json.loads(path.read_text()).items()
    else:
        pairs = ([part.strip() for part in line.split("=", 1)] for line in path.read_text().splitlines())
    return [word for key, value in pairs for word in (flag, f"{key}={text(value)}")]


def pancake(engine, model, output):
    program = next(p for p in Path(engine).rglob("nonplanar_slice_tool*")
                   if p.is_file() and p.suffix in ("", ".exe"))
    args = [
        program, "--center", "175,175", "--profiles", program.parent / "resources/profiles",
        "--printer", "Voron 2.4 350 0.4 nozzle", "--process", "0.20mm Standard",
        "--filament", "Generic PLA", "--force-planar",
    ]
    for path in SHARED:
        for key, value in json.loads(path.read_text()).items():
            if key not in META:
                args.extend(["--set", f"{key}={','.join(value) if isinstance(value, list) else value}"])
    return [*args, "-o", output, model]


def cura(model, output, env):
    root = Path("cura/squashfs-root").resolve()
    definitions = root / "share/cura/resources/definitions"
    env["LD_LIBRARY_PATH"] = str(root)
    env["CURA_ENGINE_SEARCH_PATH"] = str(definitions)
    settings = options(CONFIGS / "cura.json", "-s")
    return [
        "/lib64/ld-linux-x86-64.so.2", root / "CuraEngine", "slice", "-j", definitions / "fdmprinter.def.json",
        *settings, "-e0", *settings, "-o", output, "-l", model,
    ]


def command(name, model, output, env):
    if name in ("dev", "low", "new", "old"):
        args = pancake("dev" if name == "low" else name, model, output)
        return [args[0], "--low-memory", *args[1:]] if name == "low" else args
    if name == "cura":
        return cura(model, output, env)
    if name == "gladius":
        identity = [[float(i == j) for j in range(4)] for i in range(4)]
        return [
            "gladius/target/x86_64-unknown-linux-gnu/release/gladius_slicer",
            "-s", CONFIGS / "gladius.json", "-o", output,
            json.dumps({"Raw": [str(model), identity]}),
        ]
    if name == "macslice":
        return ["macslice-built/macslice", "slice", model, "-o", output, "--printer", "voron-24-350",
                "--filament", "pla", "--process", "std-020", *options(CONFIGS / "macslice.json", "--set")]
    if name == "mica":
        return ["mica-built/mica", "slice", model, "-o", output,
                *options(CONFIGS / "prusa.ini", "--set"), *options(CONFIGS / "mica.ini", "--set")]
    if name in PLATE:
        app = f"{name}/squashfs-root/AppRun"
        if name == "any":
            env["LD_LIBRARY_PATH"] = str(Path("any/usr/lib").resolve())
            app = "any/usr/bin/AnycubicSlicerNext"
        process = CONFIGS / "process-bambu.json" if name == "bambu" else SHARED[1]
        return [
            app, "--load-settings", f"{SHARED[0]};{process}", "--load-filaments", SHARED[2],
            "--slice", "0", "--orient", "0", "--arrange", "0", "--outputdir", output.parent.resolve(), model,
        ]
    if name == "prusa_flatpak":
        env["FLATPAK_USER_DIR"] = str(Path("flat").resolve())
        program = [
            "flatpak", "run", "--command=prusa-slicer", f"--filesystem={CONFIGS.parent}",
            "com.prusa3d.PrusaSlicer",
        ]
    else:
        program = ["super/superslicer" if name == "super" else "prusa/squashfs-root/AppRun"]
    config = CONFIGS / ("super.ini" if name == "super" else "prusa.ini")
    return [*program, "--export-gcode", "--load", config, "--center", "175,175", "--dont-arrange",
            "--output", output, model]
