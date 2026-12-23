# SPDX-License-Identifier: GPL-3.0-or-later
"""Festive lights: decorations that a town puts up for some weeks of the year (docs/SCENES.md, Festive lights).

A study describes a few models in metres (east, north, up) and the places where they stand, and strings of bulbs from post to
post. All of it is one small file beside the scene that the viewer reads in the season of the lights only."""

import json
import math
import re

from .geo import LocalFrame
from .scene_tiles import elevation

PAVED_M = 0.34            # paving is drawn this much above the measured ground (game/src/street-space.js)
_DAY = re.compile(r"(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])")
_COLOR = re.compile(r"#[0-9a-f]{6}")
POST_M = 4.5             # a decoration on a post goes to the drawn lamp, which may stand this far from its surveyed place
PARTS = {"solids", "tubes", "bulbs", "pools"}


def _number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _flat(points, width=3):
    out = []
    for p in points:
        if len(p) != width or not all(map(_number, p)):
            raise ValueError(f"A point of the festive lights needs {width} finite numbers, got {p!r}")
        out.extend(round(v, 3) for v in p)
    return out


def _color(value):
    if not isinstance(value, str) or not _COLOR.fullmatch(value):
        raise ValueError(f"A festive light needs a six-digit lower-case colour, got {value!r}")
    return value


def compile_model(model):
    if set(model) - PARTS:
        raise ValueError(f"Unknown parts of a festive model: {', '.join(sorted(set(model) - PARTS))}")
    out = dict(solids=[], tubes=[], bulbs=[], pools=[])
    for s in model.get("solids", ()):
        count = len(s["vertices"])
        faces = [i for f in s["faces"] for i in f]
        if any(len(f) != 3 for f in s["faces"]) or any(not isinstance(i, int) or not 0 <= i < count for i in faces):
            raise ValueError("The faces of a festive solid are triangles of its own vertices")
        out["solids"].append(dict(color=_color(s["color"]), glow=s.get("glow", 0), vertices=_flat(s["vertices"]), faces=faces))
    for t in model.get("tubes", ()):
        if len(t["path"]) < 2:
            raise ValueError("A festive tube needs two points or more")
        out["tubes"].append(dict(color=_color(t["color"]), radius=t["radius_m"], glow=t.get("glow", 0), path=_flat(t["path"])))
    for b in model.get("bulbs", ()):
        out["bulbs"].append(dict(color=_color(b["color"]), size=b["size_m"], at=_flat(b["at"])))
    for p in model.get("pools", ()):
        out["pools"].append(dict(color=_color(p["color"]), radius=p["radius_m"], strength=p.get("strength", 1), at=_flat([p["at"]])))
    return out


def hang(a, b, sag_m, every_m):
    """The points of a string from a to b: a parabola with a bulb about every `every_m`, both ends left to the posts."""
    n = max(2, round(math.dist(a, b) / every_m))
    return [
        [a[k] + (b[k] - a[k]) * i / n - (sag_m * 4 * (i / n) * (1 - i / n) if k == 2 else 0) for k in range(3)] for i in range(n + 1)
    ]


def compile_festive(document, bbox, terrain, lamps=()):
    """`lamps`: longitude and latitude of the lamps as the scene draws them, for sites and strings `on_posts`."""
    if document.get("version") != 1:
        raise ValueError("Unknown version of the festive lights")
    if any(not isinstance(document.get(k), str) or not _DAY.fullmatch(document[k]) for k in ("from", "to")):
        raise ValueError("Festive lights need from and to as MM-DD")
    west, south, east, north = bbox
    frame = LocalFrame([(west + east) / 2, (south + north) / 2])
    datum = next((z for z in terrain["elevations"] if z is not None and math.isfinite(z)), 0)

    def ground(lon, lat):
        if not (west <= lon <= east and south <= lat <= north):
            raise ValueError(f"A festive light stands outside the area: {lon}, {lat}")
        x, z = frame.project(lon, lat)
        return x, elevation(terrain, datum, lon, lat) + PAVED_M, z

    posts = [frame.project(*p) for p in lamps]

    def place(at, on_posts):
        x, y, z = ground(*at)
        if on_posts:
            near = min(range(len(posts)), key=lambda k: math.dist(posts[k], (x, z)), default=None)
            if near is None or math.dist(posts[near], (x, z)) > POST_M:
                raise ValueError(f"No lamp post near {at[0]}, {at[1]}")
            x, y, z = ground(*lamps[near])
        return x, y, z

    models = {name: compile_model(m) for name, m in document["models"].items()}
    sites = []
    for site in document["sites"]:
        if site["model"] not in models:
            raise ValueError(f"No festive model {site['model']!r}")
        x, y, z = place(site["at"], site.get("on_post"))
        sites.append([site["model"], round(x, 2), round(y + site.get("standing_m", 0), 2), round(z, 2), site.get("turn_deg", 0)])
    for k, string in enumerate(document.get("strings", ())):
        stops = [place(p, string.get("on_posts")) for p in string["path"]]
        if len(stops) < 2:
            raise ValueError("A string of lights needs two posts or more")
        x0, y0, z0 = stops[0]
        local = [(x - x0, z0 - z, y - y0 + string["height_m"]) for x, y, z in stops]
        tubes, bulbs = [], []
        for a, b in zip(local, local[1:]):
            line = hang(a, b, string["sag_m"], string["every_m"])
            tubes.append(dict(color="#202022", radius_m=0.012, path=line))
            bulbs.extend([p[0], p[1], p[2] - 0.08] for p in line[1:-1])
        name = f"string-{k}"
        models[name] = compile_model(dict(tubes=tubes, bulbs=[dict(color=string["color"], size_m=string["size_m"], at=bulbs)]))
        sites.append([name, round(x0, 2), round(y0, 2), round(z0, 2), 0])
    return {"version": 1, "from": document["from"], "to": document["to"], "models": models, "sites": sites}


def festive_lights(context, scene):
    document = json.loads(context.reference(context.config["festive_file"]).read_text())
    known = {s.get("url") for s in scene["sources"]}
    scene["sources"] = scene["sources"] + [s for s in document.get("sources", ()) if s.get("url") not in known]
    lamps = [f["geometry"]["coordinates"] for f in (scene.get("street_lighting") or {}).get("features", ())]
    return compile_festive(document, scene["bbox"], scene["terrain"], lamps)
