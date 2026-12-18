# SPDX-License-Identifier: GPL-3.0-or-later
"""Small free-standing objects: a monument stacked from simple solids, and a field of graves.

Every measurement comes from `params`; nothing is specific to one object or city. Local metres: x east, z south,
heights above local ground.

    stacked_shapes  {"parts": [{"shape": "box"|"cylinder"|"sphere", "from_m", "to_m", "color",
                                "at_m"?: [east, north], "size_m"?: [width, depth],      # box, sphere
                                "radius_m"?, "top_radius_m"?: radius, "sides"?: 16, "turn_deg"?: 0}]}
    grave_field     {"row_gap_m"?: 3.4, "spacing_m"?: 2.5, "margin_m"?: 2.0, "yaw_deg"?: long side of the outline,
                     "fill"?: 0.85, "aisle_every"?: 6,                       # every n-th row is left as a walk
                     "slab_m"?: [0.9, 1.9, 0.25], "stone_m"?: [0.8, 0.16, 0.9], "colors"?: [hex, ...],
                     "crosses"?: 0.25, "cross_color"?: hex}

A grave field is illustrative: it fills the outline with a regular pattern and does not record real graves.
"""

from hashlib import sha1
from math import atan2, cos, pi, sin

from shapely.geometry import Point, Polygon

from .landmark_generic import _orientation, _require


def stacked_shapes(model, frame):
    where = f"stacked_shapes {frame['id']}"
    for part in _require(frame["params"], "parts", where):
        low, high = float(part["from_m"]), float(part["to_m"])
        if high <= low:
            raise ValueError(f"{where}: a part needs to_m above from_m")
        east, north = part.get("at_m", (0, 0))
        centre, color = (east, (low + high) / 2, -north), _require(part, "color", where)
        shape, turn = part.get("shape", "box"), -float(part.get("turn_deg", 0)) * pi / 180
        if shape == "box":
            width, depth = _require(part, "size_m", where)
            model.box(centre, (width, high - low, depth), color, turn)
        elif shape == "cylinder":
            radius = float(_require(part, "radius_m", where))
            model.cylinder(centre, float(part.get("top_radius_m", radius)), radius, high - low, color,
                           sides=int(part.get("sides", 16)), yaw=turn)
        elif shape == "sphere":
            width, depth = _require(part, "size_m", where)
            model.sphere(centre, (width, high - low, depth), color, sides=12)
        else:
            raise ValueError(f"{where}: unknown shape '{shape}'")


def _draw(key):
    return int(sha1(key.encode()).hexdigest()[:8], 16) / 0xFFFFFFFF


def grave_field(model, frame):
    params = frame.get("params") or {}
    outline = Polygon(frame["ring"]).buffer(0).buffer(-float(params.get("margin_m", 2.0)))
    if outline.is_empty:
        return
    angle = -params["yaw_deg"] * pi / 180 if "yaw_deg" in params else _orientation(frame["ring"])[0]
    ux, uz = cos(angle), sin(angle)       # along a row
    vx, vz = -uz, ux                      # from row to row; a grave lies along it, the headstone at its far end
    row_gap, spacing = float(params.get("row_gap_m", 3.4)), float(params.get("spacing_m", 2.5))
    fill, aisle = float(params.get("fill", 0.85)), int(params.get("aisle_every", 6))
    slab_w, slab_l, slab_h = params.get("slab_m", (0.9, 1.9, 0.25))
    stone_w, stone_t, stone_h = params.get("stone_m", (0.8, 0.16, 0.9))
    colors = params.get("colors") or ["#8d8f90", "#5c5f62", "#2f3133", "#a59a8c", "#7b5a4e", "#b8b5ac"]
    crosses, cross_color = float(params.get("crosses", 0.25)), params.get("cross_color", "#3a3c3d")
    yaw = atan2(-uz, ux)

    def block(u, v, half_u, v0, v1, low, high, color):
        # Plain boxes keep a large field light: one short record each instead of a triangle mesh.
        w = v + (v0 + v1) / 2
        model.box((round(u * ux + w * vx, 2), round((low + high) / 2, 2), round(u * uz + w * vz, 2)),
                  (round(2 * half_u, 2), round(high - low, 2), round(v1 - v0, 2)), color, round(yaw, 3))

    along = [x * ux + z * uz for x, z in outline.exterior.coords]
    across = [x * vx + z * vz for x, z in outline.exterior.coords]
    rows = int((max(across) - min(across)) / row_gap) + 1
    for row in range(rows):
        if aisle and row % aisle == aisle - 1:
            continue
        v = min(across) + row * row_gap
        for column in range(int((max(along) - min(along)) / spacing) + 1):
            u = min(along) + column * spacing
            key = f"{frame['id']}:{row}:{column}"
            if _draw(key) > fill or not outline.contains(Point(u * ux + (v + slab_l / 2) * vx, u * uz + (v + slab_l / 2) * vz)):
                continue
            color = colors[int(_draw(key + "c") * len(colors)) % len(colors)]
            scale = 0.85 + 0.4 * _draw(key + "s")
            block(u, v, slab_w * scale / 2, 0, slab_l, 0, slab_h, color)
            top = slab_h + stone_h * (0.7 + 0.7 * _draw(key + "h"))
            if _draw(key + "x") < crosses:
                block(u, v, 0.06, slab_l, slab_l + 0.12, slab_h, top + 0.5, cross_color)
                block(u, v, 0.3, slab_l, slab_l + 0.12, top, top + 0.12, cross_color)
            else:
                block(u, v, stone_w * scale / 2, slab_l, slab_l + stone_t, slab_h, top, color)


MONUMENTS = {"stacked_shapes": stacked_shapes, "grave_field": grave_field}
