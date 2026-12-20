"""Assign ordinary buildings an Augustów building type from measurements, for building_overrides.
Usage: python typology.py STUDY SCENE.json   (run after gugik_heights.py; rewrites area.json overrides in place)

Derived: the roof form (flat or pitched) from the spread of GUGiK surface heights inside each footprint, the size and
the height class. Estimated: the type each class maps to and every colour (typical local finishes, not surveyed per
building). The palettes follow the Commons photos listed in references/types/meta.json. Reviewed landmarks in architecture.json are left to their own models."""
import hashlib
import json
import sys
from pathlib import Path

from shapely.geometry import shape

# name: (family, roof, wall colours, roof colours, roof material)
TYPES = {
    "blok": ("panel", "flat", ["#ece6d6", "#efe3b0", "#dfe6bd", "#ead2b8", "#e9e9e2", "#e2ddb0", "#d8c9a0", "#cfd8c0"], [None], None),
    "kamienica": ("plaster", "gabled", ["#e3d8be", "#d9c7a6", "#e8e2d2", "#c9b48c", "#d6b79a", "#b9c1ab"],
                  ["#5a5d60", "#5e4638", "#7a4a3e", "#6f7476"], "metal"),
    # Rendered houses: white and cream, but also the yellows, ochres, greys, greens and salmons of local streets.
    "dom": ("plaster", "gabled", ["#f2f0e8", "#efe9da", "#f1e6c8", "#e9d9b8", "#e8cf8a", "#d9b56a", "#c9c5b8", "#b9c4a4",
                                  "#e2b79c", "#d7c9a8", "#a9b3b8", "#e6dfcd"],
            ["#8a4a3c", "#4d4f52", "#6a4a3a", "#9a5540", "#5e6468", "#3f4a44", "#7c7f80"], "metal"),
    # Unrendered houses: red brick, and the pale sand-lime brick common in late 20th century houses.
    "cegla": ("brick", "gabled", ["#a5604a", "#b0705a", "#d8d4c8", "#cfc9b8", "#96584a"], ["#8a4a3c", "#5e6468", "#6a4a3a", "#7c7f80"], "metal"),
    "kostka": ("plaster", "flat", ["#d9d4c6", "#e4dccb", "#cfcabb", "#d8d4c8", "#e8cf8a", "#c4b89c"], [None], None),
    # Boarded timber houses, most of them single storey.
    "drewniany": ("timber", "gabled", ["#6f8466", "#8a6b4a", "#c2a25e", "#9a9488", "#a2503a", "#5d4a3a", "#7d8f93", "#b98a4e", "#4f6b58"],
                  ["#7c7f80", "#8f918d", "#6e5a4c", "#8a4a3c"], "metal"),
    "hala": ("hall", "flat", [None], [None], None),
}
METHOD = ("Building type from the measured roof form (spread of GUGiK NMPT heights in the footprint), size and height; "
          "family and colours are typical local finishes, estimated")


def pick(options, key, salt):
    return options[int(hashlib.sha1(f"{key}{salt}".encode()).hexdigest(), 16) % len(options)]


def classify(kind, area, p50, p90, aspect, key):
    spread = p90 - p50
    flat = spread < 0.7
    if area < 45 or kind in {"garage", "garages", "shed", "outbuilding", "roof", "carport", "hut", "service"}:
        return None
    if kind in {"warehouse", "industrial", "hangar", "supermarket", "retail", "train_station", "school", "kindergarten",
                "church", "chapel", "university", "hospital"}:
        return None
    if area >= 600 and p90 < 9.5 and flat:
        return "hala"
    if kind == "apartments" or (area >= 300 and p50 >= 9.0 and spread < 1.6):
        return "blok"
    if area >= 220 and p50 >= 6.5 and not flat:
        return "kamienica"
    if flat:
        return "kostka" if p90 >= 5.0 else None
    # Shares are illustrative: most single-storey pitched houses are boarded, a fifth of the taller ones too,
    # and a fifth of all pitched houses show bare brick.
    draw = int(hashlib.sha1(f"{key}kind".encode()).hexdigest(), 16) % 100
    if area < 200 and draw < (65 if p90 < 6.5 else 18):
        return "drewniany"
    if draw >= 80:
        return "cegla"
    return "dom"


def main(study, scene_path):
    study = Path(study)
    area = json.loads((study / "area.json").read_text())
    report = json.loads((study / "gugik" / "coverage.json").read_text())
    measured, url = report["buildings"], report["surface_url"]
    counts, out = {}, area["building_overrides"]
    for feature in json.loads(Path(scene_path).read_text())["buildings"]["features"]:
        key, props, m = feature["id"], feature["properties"], measured.get(feature["id"])
        record = out.get(key)
        if not m or record is None:
            continue
        if record.get("finish", {}).get("wall_color_status") == "Observed":   # looked at by eye: keep
            continue
        record.pop("roof_shape", None), record.pop("finish", None)
        box = shape(feature["geometry"]).minimum_rotated_rectangle.exterior.coords
        sides = sorted(((box[i][0] - box[i + 1][0]) ** 2 * 0.59 ** 2 + (box[i][1] - box[i + 1][1]) ** 2) ** 0.5 for i in (0, 1))
        aspect = sides[1] / max(sides[0], 1e-9)
        name = classify(props.get("building_type"), props["footprint_area_m2"], m["p50"], m["p90"], aspect, key)
        counts[name] = counts.get(name, 0) + 1
        if name is None:
            continue
        family, roof, walls, roofs, material = TYPES[name]
        if name in ("dom", "cegla") and aspect < 1.25:
            roof = "hipped"
        finish = dict(family=family, type=name)
        if wall := pick(walls, key, "wall"):
            finish["wall_color"] = wall
        if roof_color := pick(roofs, key, "roof"):
            finish.update(roof_color=roof_color, roof_material=material)
        if props.get("roof_shape") and not record.get("roof_shape") and props.get("roof_source", "").startswith("https://www.openstreetmap"):
            roof = props["roof_shape"]
        record.update(roof_shape=roof, finish=finish, type_method=METHOD)
    (study / "area.json").write_text(json.dumps(area, ensure_ascii=False, indent=1))
    print(counts)


if __name__ == "__main__":
    main(*sys.argv[1:3])
