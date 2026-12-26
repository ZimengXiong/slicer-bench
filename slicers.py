import json
import platform
from functools import cache

from corpus import WORK

VERSIONS = {
    "dev": "PancakeSlicer 0.6.2-dev",
    "low": "PancakeSlicer 0.6.2-dev --low-memory",
    "prev": "PancakeSlicer 0.6.1-dev",
    "old": "PancakeSlicer 0.5.15",
    "orca": "OrcaSlicer 2.5.4",
    "prusa": "PrusaSlicer 2.9.8",
    "bambu": "Bambu Studio 02.09.02.65",
    "cura": "CuraEngine 5.14.1",
    "super": "SuperSlicer 2.5.59.13",
}
PLATE = {"orca", "bambu"}
SYSTEM = platform.system()
META = {
    "type",
    "name",
    "from",
    "instantiation",
    "compatible_printers",
    "printer_settings_id",
    "print_settings_id",
    "filament_settings_id",
}
WIN = {
    "orca": "orca-slicer.exe",
    "bambu": "bambu-studio.exe",
    "prusa": "prusa-slicer-console.exe",
    "super": "superslicer_console.exe",
    "cura": "CuraEngine.exe",
}
MAC = {
    "orca": "OrcaSlicer",
    "bambu": "BambuStudio",
    "prusa": "PrusaSlicer",
    "super": "SuperSlicer",
    "cura": "CuraEngine",
}
LINUX = {
    "orca": "orca-slicer",
    "bambu": "bambu-studio",
    "super": "superslicer",
    "cura": "CuraEngine",
}


@cache
def program(name):
    root = WORK / ("dev" if name == "low" else name)
    if name not in WIN:
        return next(
            root.rglob(
                "nonplanar_slice_tool.exe"
                if SYSTEM == "Windows"
                else "nonplanar_slice_tool"
            )
        )
    if SYSTEM == "Windows":
        return next(root.rglob(WIN[name]))
    if SYSTEM == "Darwin":
        return next(
            root.glob(
                "*.app/Contents/"
                + ("Frameworks/" if name == "cura" else "MacOS/")
                + MAC[name]
            )
        )
    if name == "prusa":
        return WORK / "prusa-built/prusa-slicer"
    if name == "super":
        return root / "bin/superslicer"
    return root / "squashfs-root" / ("" if name == "cura" else "bin") / LINUX[name]


def settings(name, folder):
    if name == "cura":
        return json.loads((folder / "cura.json").read_text())
    if name in ("prusa", "super"):
        return dict(
            line.split(" = ", 1)
            for line in (folder / (name + ".ini")).read_text().splitlines()
        )
    files = ["machine", "process-bambu" if name == "bambu" else "process", "filament"]
    return {
        k: ",".join(v) if isinstance(v, list) else v
        for f in files
        for k, v in json.loads((folder / (f + ".json")).read_text()).items()
        if k not in META
    }


@cache
def definitions():
    return next((WORK / "cura").rglob("fdmprinter.def.json"))


def command(name, model, output, env, folder):
    exe = program(name)
    args = [exe]
    if name not in WIN:
        if name == "low":
            args.append("--low-memory")
        args.extend(
            [
                "--center",
                "175,175",
                "--profiles",
                exe.parent / "resources/profiles",
                "--printer",
                "Voron 2.4 350 0.4 nozzle",
                "--process",
                "0.20mm Standard",
                "--filament",
                "Generic PLA",
                "--force-planar",
            ]
        )
        for key, value in settings(name, folder).items():
            args.extend(["--set", f"{key}={value}"])
        return [*args, "-o", output, model]
    if name == "cura":
        if SYSTEM == "Linux":
            args.insert(0, "/lib64/ld-linux-x86-64.so.2")
            env["LD_LIBRARY_PATH"] = str(exe.parent)
        env["CURA_ENGINE_SEARCH_PATH"] = str(definitions().parent)
        values = [
            item
            for k, v in settings(name, folder).items()
            for item in ("-s", f"{k}={str(v).lower()}")
        ]
        return [
            *args,
            "slice",
            "-j",
            definitions(),
            *values,
            "-e0",
            *values,
            "-o",
            output,
            "-l",
            model,
        ]
    if name in PLATE:
        if SYSTEM == "Linux":
            args = [exe.parent.parent / "AppRun"]
        process = folder / ("process-bambu.json" if name == "bambu" else "process.json")
        return [
            *args,
            "--load-settings",
            f"{folder / 'machine.json'};{process}",
            "--load-filaments",
            folder / "filament.json",
            "--slice",
            "0",
            "--orient",
            "0",
            "--arrange",
            "0",
            "--outputdir",
            output.parent,
            model,
        ]
    if SYSTEM == "Linux":
        if name == "prusa":
            lib = exe.parent / "lib"
            args = [lib / "ld-linux-x86-64.so.2", "--library-path", lib, exe]
        else:
            env["LD_LIBRARY_PATH"] = str(exe.parent)
    return [
        *args,
        "--export-gcode",
        "--load",
        folder / (name + ".ini"),
        "--center",
        "175,175",
        "--dont-arrange",
        "--output",
        output,
        model,
    ]
