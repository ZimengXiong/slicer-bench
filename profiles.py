import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "configs"
OUTPUT = ROOT / "work/configs"
BEAD = 1 - 3.14159265 / 4
THREAD = 3.14159265 * 0.2**2


def cura_widths(layer):
    line, outer = 0.45 - layer * BEAD, 0.42 - layer * BEAD
    walls = round(outer + line, 4)
    keys = [
        "line_width",
        "wall_line_width",
        "wall_line_width_x",
        "skin_line_width",
        "roofing_line_width",
        "infill_line_width",
    ]
    return {key: round(line, 4) for key in keys} | {
        "layer_height": layer,
        "layer_height_0": layer,
        "infill_sparse_thickness": layer,
        "wall_line_width_0": round(outer, 4),
        "top_skin_expand_distance": walls,
        "bottom_skin_expand_distance": walls,
        "xy_offset": round(-layer * BEAD / 2, 4),
        "xy_offset_layer_0": round(-layer * BEAD / 2, 4),
        "bridge_skin_material_flow": round(100 * THREAD / line / layer, 2),
        "bridge_skin_density": round(100 * line / 0.45, 2),
    }


EVERYDAY = {
    "orca": {"wall_loops": "2", "sparse_infill_density": "15%"},
    "prusa": {"perimeters": 2, "fill_density": "15%"},
    "cura": {
        "wall_line_count": 2,
        "infill_sparse_density": 15,
        "infill_line_distance": 2.88,
        "top_skin_expand_distance": 0.7842,
        "bottom_skin_expand_distance": 0.7842,
    },
}
FINE = {
    "orca": {"layer_height": "0.12", "initial_layer_print_height": "0.12"},
    "prusa": {"layer_height": 0.12, "first_layer_height": 0.12},
    "cura": cura_widths(0.12),
}
TREE = {
    "orca": {
        "enable_support": "1",
        "support_type": "tree(auto)",
        "support_style": "organic",
        "support_threshold_angle": "30",
        "support_on_build_plate_only": "0",
        "support_base_pattern": "hollow",
        "support_line_width": "0.45",
        "support_top_z_distance": "0.2",
        "support_bottom_z_distance": "0.2",
        "support_object_xy_distance": "0.35",
        "support_interface_top_layers": "2",
        "support_interface_bottom_layers": "0",
        "support_interface_spacing": "0.2",
        "support_interface_pattern": "rectilinear",
        "support_interface_speed": "100",
        "support_speed": "200",
        "independent_support_layer_height": "0",
        "tree_support_branch_angle": "40",
        "tree_support_branch_angle_organic": "40",
        "tree_support_angle_slow": "25",
        "tree_support_branch_diameter_organic": "2",
        "tree_support_branch_diameter_angle": "5",
        "tree_support_tip_diameter": "0.8",
        "tree_support_top_rate": "30%",
        "tree_support_branch_distance_organic": "1",
        "tree_support_wall_count": "1",
        "support_remove_small_overhang": "0",
        "bridge_no_support": "0",
        "support_critical_regions_only": "0",
    },
    "bambu": {
        "support_style": "tree_organic",
        "tree_support_branch_angle": "40",
        "tree_support_branch_diameter": "2",
        "tree_support_branch_distance": "1",
    },
    "prusa": {
        "support_material": 1,
        "support_material_auto": 1,
        "support_material_style": "organic",
        "support_material_threshold": 30,
        "support_material_buildplate_only": 0,
        "support_material_extrusion_width": 0.45,
        "support_material_contact_distance": 0.2,
        "support_material_bottom_contact_distance": 0.2,
        "support_material_xy_spacing": 0.35,
        "support_material_interface_layers": 2,
        "support_material_bottom_interface_layers": 0,
        "support_material_interface_spacing": 0.2,
        "support_material_interface_pattern": "rectilinear",
        "support_material_speed": 200,
        "support_material_interface_speed": "50%",
        "support_material_synchronize_layers": 1,
        "support_tree_angle": 40,
        "support_tree_angle_slow": 25,
        "support_tree_branch_diameter": 2,
        "support_tree_branch_diameter_angle": 5,
        "support_tree_branch_diameter_double_wall": 0,
        "support_tree_tip_diameter": 0.8,
        "support_tree_top_rate": "30%",
        "support_tree_branch_distance": 1,
        "dont_support_bridges": 0,
    },
    "cura": {
        "support_enable": True,
        "support_structure": "tree",
        "support_type": "everywhere",
        "support_angle": 60,
        "support_line_width": 0.4071,
        "support_interface_line_width": 0.4071,
        "support_roof_line_width": 0.4071,
        "support_z_distance": 0.2,
        "support_top_distance": 0.2,
        "support_bottom_distance": 0.2,
        "support_xy_distance": 0.35,
        "support_xy_distance_overhang": 0.35,
        "support_infill_rate": 0,
        "support_line_distance": 0,
        "support_initial_layer_line_distance": 0,
        "support_infill_sparse_thickness": 0.2,
        "support_offset": 0,
        "support_brim_enable": False,
        "support_use_towers": False,
        "support_z_seam_away_from_model": False,
        "support_z_seam_min_distance": 0,
        **{
            key: 0
            for key in (
                "support_extruder_nr",
                "support_infill_extruder_nr",
                "support_extruder_nr_layer_0",
                "support_interface_extruder_nr",
                "support_roof_extruder_nr",
                "support_bottom_extruder_nr",
            )
        },
        "support_wall_count": 1,
        "support_interface_enable": True,
        "support_roof_enable": True,
        "support_bottom_enable": False,
        "support_roof_height": 0.4,
        "support_interface_height": 0.4,
        "support_roof_line_distance": 0.65,
        "support_roof_pattern": "lines",
        "support_tree_angle": 40,
        "support_tree_angle_slow": 25,
        "support_tree_branch_diameter": 2,
        "support_tree_branch_diameter_angle": 5,
        "support_tree_tip_diameter": 0.8,
        "support_tree_top_rate": 30,
        "speed_support": 200,
        "speed_support_infill": 200,
        "speed_support_roof": 100,
        "speed_support_interface": 100,
        "acceleration_support": 5000,
        "acceleration_support_infill": 5000,
        "acceleration_support_roof": 5000,
        "acceleration_support_interface": 5000,
    },
}
CLASSIC = {
    "orca": {
        "wall_generator": "classic",
        "gap_fill_target": "everywhere",
        "detect_thin_wall": "0",
    },
    "prusa": {"perimeter_generator": "classic", "gap_fill_enabled": 1, "thin_walls": 0},
}
DRAFT = {
    "orca": {"layer_height": "0.28", "initial_layer_print_height": "0.28"},
    "prusa": {"layer_height": 0.28, "first_layer_height": 0.28},
    "cura": cura_widths(0.28),
}
NORMAL = {
    "orca": {
        "support_type": "normal(auto)",
        "support_style": "grid",
        "support_base_pattern": "rectilinear",
        "support_base_pattern_spacing": "2.5",
    },
    "bambu": {"support_style": "grid"},
    "prusa": {"support_material_style": "grid", "support_material_spacing": 2.5},
    "cura": {
        "support_structure": "normal",
        "support_pattern": "lines",
        "support_line_distance": 2.95,
        "support_initial_layer_line_distance": 2.95,
        "support_infill_rate": 14,
        "support_wall_count": 0,
    },
}
PROFILES = {
    "functional": [],
    "standard": [EVERYDAY],
    "fine": [EVERYDAY, FINE],
    "draft": [EVERYDAY, DRAFT],
    "tree": [EVERYDAY, TREE],
    "normal": [EVERYDAY, TREE, NORMAL],
    "classic": [EVERYDAY, CLASSIC],
    "arachne": [EVERYDAY],
}
LAYERS = {"fine": 0.12, "draft": 0.28}
FILES = {
    "orca": ["process.json", "process-bambu.json"],
    "bambu": ["process-bambu.json"],
    "prusa": ["prusa.ini", "super.ini"],
    "cura": ["cura.json"],
}


def change(path, values):
    if path.suffix == ".json":
        path.write_text(
            json.dumps(json.loads(path.read_text()) | values, indent=2) + "\n"
        )
        return
    pairs = dict(
        [part.strip() for part in line.split("=", 1)]
        for line in path.read_text().splitlines()
    )
    path.write_text(
        "".join(f"{key} = {value}\n" for key, value in (pairs | values).items())
    )


def build(name):
    folder = OUTPUT / name
    shutil.rmtree(folder, ignore_errors=True)
    shutil.copytree(SOURCE, folder)
    for layer in PROFILES[name]:
        for family, values in layer.items():
            for file in FILES[family]:
                change(folder / file, values)
    if name == "tree":
        change(folder / "super.ini", {"support_material_style": "grid"})
    return folder
