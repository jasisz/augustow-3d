"""Write area-dawny.json: the old town centre, made out of today's city minus what came later plus what is gone.

    python tools/dawny.py && ../Tyaicoon/city build area-dawny.json --tiles

In colour: buildings the heritage lists date to before 1940, and lost ones rebuilt from photographs. Pale: later buildings
and those whose date is not known. Lost buildings did not all stand at once, so each name carries its years."""
import ast
import json
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import bialy_domek
import dates
import drewniane
import garrison
import rozebrane
import nadnetta
import widok
import z_wiezy
import rozebrane_ulice
import willa
import wskazane
from shapely.geometry import Point, Polygon
from shapely.strtree import STRtree

HERE = Path(__file__).resolve().parent.parent
BBOX = [22.9595, 53.8345, 23.1120, 53.8670]        # from the old houses of Rajgrodzka west of the market to the chapel of Studzieniczna, north to the barracks and the yacht club, south to the first streets of Baraki
YEAR = 1939
KX, KY = 111320 * math.cos(math.radians(53.844)), 111132
SE, NE = (.819, -.574), (.574, .819)              # the two directions of the town's old grid
minus = lambda v: (-v[0], -v[1])  # noqa: E731
PALE = dict(wall_color="#dddbd5", roof_color="#cbc9c4")


def joinery():
    """The collector of windows and boards from townhouses.py, without running that file."""
    tree = ast.parse((HERE / "tools/townhouses.py").read_text())
    space = {}
    exec(compile(ast.Module([n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom)) or isinstance(n, ast.ClassDef) and n.name == "_Joinery"], []), "townhouses.py", "exec"), space)
    return space["_Joinery"]


def faded(value):
    """The same entry with every colour bleached, so that later buildings keep their shape and step back."""
    if isinstance(value, dict):
        return {k: faded(v) for k, v in value.items()}
    if isinstance(value, list):
        return [faded(v) for v in value]
    if isinstance(value, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        rgb = [int(value[i:i + 2], 16) for i in (1, 3, 5)]
        grey = .3 * rgb[0] + .59 * rgb[1] + .11 * rgb[2]
        return "#" + "".join(f"{round(.3 * (.35 * c + .65 * grey) + .7 * p):02x}" for c, p in zip(rgb, (224, 221, 214)))
    return value


# Dluga: captions of postcards of 1907-1910. The rest from the heritage list's own notes: "d. ul. Wilcza (późniejsza ul. Polna)", "d. ul. Szewskiej i Ruskiej (ob. Kilińskiego i Sienkiewicza)".
OLD_NAMES = {"Polna": "Wilcza (dziś Polna)", "Jana Kilińskiego": "Szewska (dziś Kilińskiego)", "Henryka Sienkiewicza": "Ruska (dziś Sienkiewicza)",
             "3 Maja": "Długa (dziś 3 Maja)"}
COMMONS = "https://commons.wikimedia.org/wiki/Category:Augustów"


# Modelled by hand and plainly of after the war by their form: pavilions, cube houses, offices, blocks, garages, Atol.
LATER = set("""244913029 1085184707 217424476 228291562 244870505 244948049 244873559 245163301 244869342 244949309 245475204
440039779 245475775 250102561 439609924 439609953 439609919 439610482 439609681 439610499 245150840 228291561 244917846 256564962 291358449
299798341 1389159424 252113630 252113647 244854927 247011212 1354930485 1076846532 1076846536 1076846537 1077415768 245869187""".split())
NEW_KINDS = {"garage", "garages", "supermarket", "construction", "hangar", "kindergarten", "service", "electricity", "greenhouse"}


# Standing houses with an older form known: way -> (form, name in the old view or None, evidence).
OLD_FORMS = {way: (form, rozebrane_ulice.NAMES.get(way), known) for way, (form, known) in rozebrane_ulice.BEFORE.items()} | wskazane.BEFORE | willa.BEFORE


def surely_later(way, t, plan, record, name):
    """Not in Augustow before 1940 beyond reasonable doubt; whatever is merely undated stays, in white.
    The rules are estimates from form: no house of the old town had four full storeys or a wide flat roof."""
    if way in LATER or t.get("building") in NEW_KINDS or re.match(r"19[4-9]\d|20\d\d", t.get("start_date", "")):
        return True
    if name:                                       # modelled from photographs: its name tells
        return bool(re.match(r"(Blok|Pawilon|Biurowiec|Garaż|Sklep|Dom handlowy|Przedszkole|Żłobek|Szkoła|Dom wielorodzinny|Dom z apart)", name))
    height, flat = record.get("height_m", 0), record.get("roof_shape") == "flat"
    storeys = int(t["building:levels"]) if t.get("building:levels", "").isdigit() else 0
    return storeys >= 4 or height >= 14 or flat and (height >= 6 or plan.area >= 400)


def S(side, kind, *at, **more):
    if kind == "window":
        more.setdefault("levels", [0])
    return [dict(side=side, kind=kind, at_m=a, **more) for a in at]


def colors(wall, roof, trim, plinth="#8c877c", **more):
    return dict(dict(wall=wall, roof=roof, trim=trim, glass="#46525a", sheet=roof, plinth=plinth, base=wall, door="#4a3a2c",
                     frame="#ece8dc", accent=trim, rail="#2f2d2b"), **more)


def ghost(number, name, lonlat, facing, width, depth, params, evidence, shift=(0, 0)):
    """A lost building: a rectangle centred on `lonlat` (moved by `shift` metres right and inwards), front towards `facing`."""
    right, inward = (-facing[1], facing[0]), minus(facing)
    at = lambda t, d: (lonlat[0] + (right[0] * t + inward[0] * d) / KX, lonlat[1] + (right[1] * t + inward[1] * d) / KY)  # noqa: E731
    x, y = shift
    ring = [at(x + a * width / 2, y + b * depth / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    return dict(way=str(9_000_000_000 + number), name=name, ring=ring, entry=dict(
        target=f"building-osm-way-{9_000_000_000 + number}", recipe="estate_block", name=name,
        anchors={"front": list(at(x, y - depth / 2 - 8))}, params=dict(dict(front_at="front", base_m=-.4), **params),
        evidence=evidence + " No measurements survive: the plan, the heights and the colours are estimated.",
        sources=[dict(name="Old photographs, Wikimedia Commons (visual reference only)", url=COMMONS, license="See the file pages",
                      date="2026-12-18", status="Estimated")]))


CROSS = dict(height_m=1.8, color="#c9a94e", radius_m=.06, cross=True)


def synagogue():
    W, L = 18, 27
    white, tin = "#e9e5d9", "#a39d90"
    low, high = dict(sill_m=1.0, height_m=.75, width_m=1.3, arched=True), dict(sill_m=5.0, height_m=1.5, width_m=1.1)
    st = S("front", "window", 2.2, 6.0, 12.0, 15.8, **high) + S("front", "window", 2.2, 15.8, **low)
    st += S("front", "window", 9, sill_m=8.0, height_m=.95, width_m=1.8, arched=True, wall_m=7, out_m=.34)
    st += S("right", "window", 8, 11, 14, 17, 20, sill_m=2.3, height_m=3.6, width_m=1.3, arched=True)
    st += S("left", "window", 8, 11, 14, 17, 20, sill_m=2.3, height_m=3.6, width_m=1.3, arched=True)
    st += S("right", "window", 2.4, 23.2, 25.4, **high) + S("left", "window", 2.4, 24.5, **high) + S("back", "window", 3, 7, 11, 15, **high)
    st += S("right", "door", 24.3, width_m=1.4, height_m=2.4, sill_m=.8, steps=4)
    niche = [dict(side="front", from_m=a, to_m=b, low_m=.9, high_m=3.2, color="#d9d4c5") for a, b in ((4.6, 5.8), (7.6, 10.4), (12.2, 13.4))]
    band = [dict(side=s, from_m=.02, to_m=m, low_m=y, high_m=y + .18, color="#f4f1e8", offset_m=.06)
            for s, m in (("front", W - .02), ("right", L - .02), ("left", L - .02)) for y in (3.9, 7.1)]
    return ghost(1, "Wielka Synagoga (1840 – II wojna światowa)", (22.975556, 53.843667), SE, W, L, dict(
        colors=colors(white, tin, "#f4f1e8"), bodies=[dict(rect_m=[0, W, 0, L], height_m=7.5)],
        roofs=[dict(rect_m=[0, W, 0, L], kind="hip", ridge="perpendicular", eave_m=7.5, ridge_m=11.8, overhang_m=.45),
               dict(rect_m=[3.7, 14.3, -.3, 6], kind="gable", ridge="perpendicular", eave_m=7.5, ridge_m=9.9, overhang_m=.35)],
        stacks=st, paint=niche + band),
        "From one photograph taken from above: the pedimented short front, five tall round-headed windows along the street and the low "
        "hipped roof. The place is the point given by Wikipedia and the corner of the former Stodolna and Wilcza (today Polna).", shift=(2, 1.5))


def town_hall():
    W, D = 34, 13
    wall, trim, tin = "#d8c79d", "#f0eadb", "#8d8a84"
    bays = (7.7, 10.5, 14.5, 18.2, 21.4)
    st = S("front", "window", *bays, sill_m=5.0, height_m=1.9, width_m=1.15, lintel=True, surround=True)
    st += S("front", "window", *(b for b in bays if b != 14.5), sill_m=1.2, height_m=2.1, width_m=1.15)
    st += S("front", "door", 14.5, width_m=1.5, height_m=2.6, sill_m=.3, steps=2) + S("front", "door", 32, width_m=1.5, height_m=2.7, sill_m=.2)
    st += S("front", "window", 25.2, 28.8, sill_m=1.2, height_m=2.0, width_m=1.2) + S("front", "window", 1.6, 4.2, sill_m=1.2, height_m=1.6, width_m=1.0)
    st += S("back", "window", *bays, sill_m=5.0, height_m=1.8, width_m=1.1) + S("back", "window", *bays, sill_m=1.2, height_m=2.0, width_m=1.1)
    st += S("left", "window", 4, 8.5, sill_m=5.0, height_m=1.8, width_m=1.1, from_m=5.9) + S("right", "window", 3, 6.5, 10, sill_m=5.1, height_m=1.6, width_m=1.0, from_m=23.1)
    for s, c in (("front", 14.5), ("back", 14.5), ("left", 6.1), ("right", 6.1)):
        st += S(s, "window", c, sill_m=12.3, height_m=2.4, width_m=1.2, arched=True) if s in ("left", "right") else S(s, "roundel", c, sill_m=13.6, width_m=1.2, color="#3c3a36")
        st += S(s, "roundel", c, sill_m=10.0, width_m=1.0, color="#3c3a36") + S(s, "roundel", c, sill_m=17.5, width_m=.95, color="#f6f4ec", frame_m=.1)
    blocks = [dict(rect_m=[14.5 - a, 14.5 + a, 6.1 - a, 6.1 + a], from_m=y, to_m=z, color=trim, top=tin)
              for a, y, z in ((2.95, 11.1, 11.35), (2.85, 15.6, 15.9), (3.1, 15.9, 16.2))]
    rail = "#2f2d2b"
    for y in (16.65, 17.1):
        blocks += [dict(rect_m=r, from_m=y, to_m=y + .06, color=rail, top=rail) for r in
                   ([11.6, 17.4, 3.2, 3.26], [11.6, 17.4, 8.94, 9.0], [11.6, 11.66, 3.2, 9], [17.34, 17.4, 3.2, 9])]
    blocks += [dict(rect_m=[t - .04, t + .04, d - .04, d + .04], from_m=16.2, to_m=17.16, color=rail, top=rail)
               for t in (11.63, 13.55, 15.45, 17.37) for d in (3.23, 5.15, 7.05, 8.97)if t in (11.63, 17.37) or d in (3.23, 8.97)]
    blocks += [dict(rect_m=r, from_m=8, to_m=z, color="#b9a98a", top=trim) for r, z in (([18.4, 19.6, 5.4, 6.4], 11.4), ([21.2, 22.4, 8, 9], 11.0))]
    return ghost(2, "Ratusz (1. połowa XIX w. – 1944)", (22.977056, 53.843639), NE, W, D, dict(
        colors=colors(wall, tin, trim), blocks=blocks, stacks=st,
        bodies=[dict(rect_m=[6, 23, 0, 12.2], height_m=8), dict(rect_m=[0, 6, 1.2, 10], height_m=3.9), dict(rect_m=[23, W, .3, D], height_m=4.3),
                dict(rect_m=[11.8, 17.2, 3.4, 8.8], height_m=11.1), dict(rect_m=[12.1, 16.9, 3.7, 8.5], height_m=15.6),
                dict(rect_m=[13.4, 15.6, 5, 7.2], height_m=18.5, color="#8b8578")],
        roofs=[dict(rect_m=[6, 23, 0, 12.2], kind="hip", eave_m=8, ridge_m=10.2, overhang_m=.5),
               dict(rect_m=[23, W, .3, D], kind="gable", ridge="perpendicular", eave_m=4.3, ridge_m=6.7, overhang_m=.45),
               dict(rect_m=[0, 6, 1.2, 10], kind="gable", eave_m=3.9, ridge_m=6.2, overhang_m=.3)],
        caps=[dict(t_m=14.5, d_m=6.1, base_m=18.5, width_m=2.2, height_m=.8, kind="spire", overhang_m=.5, finial=dict(height_m=2.0, color=rail, radius_m=.04))],
        paint=[dict(side="front", from_m=6.02, to_m=22.98, low_m=4.05, high_m=4.3, color=trim, offset_m=.06), dict(side="front", from_m=6.02, to_m=22.98, low_m=7.6, high_m=7.95, color=trim, offset_m=.06)]),
        "From a postcard of the front: five bays on two floors, a clock tower with a railed gallery and a low wing with a triangular gable on "
        "the right. The place is the point given by Wikipedia, in today's gap in the south-western side of the square. The sources disagree "
        "about the beginning (1836 or 1847).", shift=(0, D / 2))


def market_church():
    W, L = 15, 30
    c, white, trim, tin = W / 2, "#e8e2d0", "#f5f1e6", "#75807c"
    bodies = [dict(rect_m=[c - 3.1, c + 3.1, 0, 6.2], height_m=8.6), dict(rect_m=[c - 2.8, c + 2.8, .3, 5.9], height_m=14.6),
              dict(rect_m=[c - 4, c + 4, 6.2, 13], height_m=6.6), dict(rect_m=[1.9, W - 1.9, 13, 26.4], height_m=8.2), dict(rect_m=[.4, W - .4, 15.9, 23.5], height_m=7.4), dict(rect_m=[c - 3.4, c + 3.4, 26.4, L], height_m=6)]
    roofs = [dict(rect_m=[c - 4, c + 4, 5, 14], kind="gable", ridge="perpendicular", eave_m=6.6, ridge_m=8.9), dict(rect_m=[1.9, W - 1.9, 13, 26.4], kind="hip", eave_m=8.2, ridge_m=11.4, overhang_m=.4),
             dict(rect_m=[c - 3.4, c + 3.4, 24, L], kind="hip", ridge="perpendicular", eave_m=6, ridge_m=8), dict(rect_m=[c - 2.2, c + 2.2, -1.3, 2], kind="gable", ridge="perpendicular", eave_m=5.2, ridge_m=7.4, overhang_m=.25)]
    # The rounded gables of the side arms, each a stack of short slices under a tin barrel.
    blocks = [dict(rect_m=[x0, x1, 19.7 - half, 19.7 + half], from_m=7.4 + k * .42, to_m=7.4 + (k + 1) * .42, color=tin, top=tin)
              for x0, x1 in ((.45, 3.4), (W - 3.4, W - .45)) for k in range(8) for half in [math.sqrt(max(.2, 3.45 ** 2 - ((k + .6) * .42) ** 2))]]
    blocks += [dict(rect_m=[c - 2.1, c - 1.35, -1.2, .1], from_m=-.5, to_m=5.2, color=white, top=trim), dict(rect_m=[c + 1.35, c + 2.1, -1.2, .1], from_m=-.5, to_m=5.2, color=white, top=trim),
              *[dict(rect_m=[c - a, c + a, 3.1 - a, 3.1 + a], from_m=y, to_m=y + .35, color=trim, top=tin) for a, y in ((3.35, 8.5), (3.3, 14.6), (2.5, 18.6))],
              *[dict(rect_m=[c - 2.4, c + 2.4, -1.4 - k * .35, -1.2], from_m=-.5, to_m=.6 - k * .2, color="#a9a59a", top="#a9a59a") for k in range(3)]]
    for way in (-1, 1):                                          # the white wall in line with the front, a gate on each side
        for a, b, high, tint in ((3.1, 7.2, 1.5, white), (7.2, 7.6, 1.8, white), (7.6, 9.2, 1.4, "#4a4744"), (9.2, 9.6, 1.8, white), (9.6, 24, 1.5, white)):
            x0, x1 = sorted((c + way * a, c + way * b))
            blocks.append(dict(rect_m=[x0, x1, .3, .4 if high == 1.4 else .65], from_m=-.5, to_m=high, color=tint, top=trim if tint == white else tint))
    st = S("front", "door", c, width_m=1.7, height_m=3.4, sill_m=.6)
    for s, at in (("front", c), ("back", c), ("left", 3.1), ("right", 3.1)):
        st += S(s, "window", at, sill_m=9.9, height_m=3.2, width_m=1.5, arched=True, surround=True, from_m=None if s != "back" else 23)
    for s in ("left", "right"):
        st += S(s, "window", 9.6, sill_m=2.4, height_m=2.8, width_m=1.2, arched=True, surround=True) + S(s, "window", 18.0, 19.7, 21.4, sill_m=3.4, height_m=3.0, width_m=1.0, arched=True, surround=True) + S(s, "window", 14.4, 25, sill_m=2.6, height_m=2.6, width_m=.9, arched=True)
        st += S(s, "roundel", 19.7, sill_m=7.3, width_m=6.4, half=True, color=white, frame_m=.35, wall_m=7) + S(s, "roundel", 3.1, sill_m=7.2, width_m=1.0)
    return ghost(3, "Cerkiew św. św. Piotra i Pawła (1884–1926)", (22.97894, 53.843839), SE, W, L, dict(
        colors=colors(white, tin, trim), bodies=bodies, roofs=roofs, blocks=blocks, stacks=st,
        caps=[dict(t_m=c, d_m=3.1, base_m=14.9, width_m=4.6, height_m=.01, drum_m=3.8, octagon=True, kind="spire"),
              dict(t_m=c, d_m=3.1, base_m=18.9, width_m=4.5, height_m=6.8, octagon=True, kind="spire", top_m=.9, overhang_m=.3),
              dict(t_m=c, d_m=3.1, base_m=25.6, width_m=1.5, height_m=2.4, kind="onion", finial=CROSS),
              dict(t_m=c, d_m=19.7, base_m=10.4, width_m=3.6, height_m=5.2, drum_m=4.2, octagon=True, kind="onion", finial=CROSS)]),
        "From a postcard: a three-tiered bell tower with an octagon and a spire over the gabled porch, a nave and a square body with rounded "
        "gables under one onion dome. Pulled down in 1926. Wikipedia puts it where the column of Sigismund Augustus stands today. The "
        "tower faces south-east, to the side of the post office: on a German postcard of the First World War (Marktplatz, rechts Feldpost) the lodge that "
        "still stands shows its long side and its north-east end beside the front of the church, so both were seen from the east; a second one from "
        "the south-west agrees. The perspective puts the tower about 15 m south-east of the column, give or take 15 m. Postcards looked at, not copied.")


def river_church():
    W, L = 14, 21
    c, wood, shingle = W / 2, "#a3937d", "#756c60"
    b = dict(pattern="timber")
    bodies = [dict(rect_m=[c - 1.9, c + 1.9, 0, 3.8], height_m=6.6, **b), dict(rect_m=[c - 3.6, c + 3.6, .1, 7.4], height_m=4.0, **b), dict(rect_m=[c - 4.2, c + 4.2, 7.4, 15.4], height_m=4.6, **b),
              dict(rect_m=[0, W, 8.6, 14.2], height_m=4.0, **b), dict(rect_m=[c - 4, c + 4, 15.4, L], height_m=3.8, **b)]
    g = dict(gable=wood, pattern="timber_upright")
    roofs = [dict(rect_m=[c - 3.6, c + 3.6, .1, 8.4], kind="gable", ridge="perpendicular", eave_m=4, ridge_m=6.9, **g), dict(rect_m=[0, W, 8.6, 14.2], kind="gable", eave_m=4, ridge_m=6.9, **g),
             dict(rect_m=[c - 4, c + 4, 14, L], kind="gable", ridge="perpendicular", eave_m=3.8, ridge_m=6.7, overhang_m=.45, **g)]
    post = [dict(rect_m=[c + a - .12, c + a + .12, 1.9 + e - .12, 1.9 + e + .12], from_m=6.6, to_m=9.9, color="#6f5b46", top="#6f5b46")
            for a in (-1.75, 0, 1.75) for e in (-1.75, 0, 1.75) if a or e]
    post += [dict(rect_m=r, from_m=6.6, to_m=7.9, color=wood, top=wood, pattern="timber_upright") for r in
             ([c - 1.8, c + 1.8, .1, .2], [c - 1.8, c + 1.8, 3.6, 3.7], [c - 1.8, c - 1.7, .1, 3.7], [c + 1.7, c + 1.8, .1, 3.7])]
    st = S("front", "door", c, width_m=1.7, height_m=2.8, sill_m=.15, color="#9b8a70")
    for s in ("left", "right"):
        st += S(s, "window", 4.6, sill_m=1.3, height_m=1.8, width_m=.9, from_m=2 if s == "left" else W - 2) + S(s, "window", 11.4, sill_m=1.3, height_m=1.6, width_m=1.3) + S(s, "window", 11.4, sill_m=4.7, height_m=.9, width_m=.6, wall_m=3.5)
    return ghost(4, "Cerkiew Kazańskiej Ikony Matki Bożej (XVIII w. – po 1935)", (22.987112, 53.843546), (-.839, .545), W, L, dict(
        colors=colors(wood, shingle, "#6f5b46", plinth="#6b6459", frame="#cfc7b6"), bodies=bodies, roofs=roofs, blocks=post, stacks=st,
        caps=[dict(t_m=c, d_m=11.4, base_m=4.6, width_m=8.4, height_m=5.4, kind="spire", top_m=2.0, overhang_m=.45),
              dict(t_m=c, d_m=11.4, base_m=9.9, width_m=1.7, height_m=2.6, drum_m=2.0, drum_color=wood, octagon=True, kind="onion", finial=CROSS),
              dict(t_m=c, d_m=1.9, base_m=9.9, width_m=3.8, height_m=.7, kind="spire", top_m=2.6, overhang_m=.6),
              dict(t_m=c, d_m=1.9, base_m=10.6, width_m=2.0, height_m=2.6, kind="spire", top_m=.4, overhang_m=0),
              dict(t_m=c, d_m=1.9, base_m=13.0, width_m=.8, height_m=1.9, kind="onion", finial=CROSS)]),
        "From photographs: log walls, an open belfry over the door, a shingled pyramid roof with one onion, gabled side arms and a plain gable of upright boards behind. "
        "A close view by Henryk Poddębski of 1935 (National Digital Archive, 3/131/0/-/3/19; looked at, not copied) gives the belfry with its boarded parapet, the onions, the weathered boards and the picket fence. "
        "The place comes from two views from the turret of the Water Board, whose cameras were recovered from buildings that still stand and agree within a metre or two; a postcard from the basilica tower gives the same "
        "direction. It is some sixty metres west of today's skatepark.")


SW_WING = (-.573, -.819)                  # its gable in today's outline (way 250102563): 11 m between two mapped corners


def butchers_prayer_house():
    W, L = 11, 17.3
    brick, dark = "#8f5a48", "#6b3f34"
    st = S("front", "window", 1.9, 4.3, 6.7, 9.1, sill_m=3.2, height_m=2.3, width_m=1.1, arched=True) + S("front", "roundel", W / 2, sill_m=8.4, width_m=1.0, wall_m=6)
    for s in ("left", "right"):
        st += S(s, "window", 2.6, 6.6, 10.6, 14.6, sill_m=3.2, height_m=2.3, width_m=1.1, arched=True)
    band = [dict(side=s, from_m=.02, to_m=m, low_m=y, high_m=y + h, color=dark, pattern="brick", offset_m=.07)
            for s, m in (("front", W - .02), ("left", L - .02), ("right", L - .02)) for y, h in ((2.5, .2), (6.7, .45))]
    return ghost(5, "Synagoga Jatke Klojz (1925–1928, dziś tył Urzędu Skarbowego)", (22.976283, 53.842836), SW_WING, W, L, dict(
        colors=colors(brick, "#6b5f57", "#c08a70", plinth="#7a5446"), bodies=[dict(rect_m=[0, W, 0, L], height_m=7.2, pattern="brick")],
        roofs=[dict(rect_m=[0, W, 0, L], kind="gable", ridge="perpendicular", eave_m=7.2, ridge_m=10.4, overhang_m=.4, gable=brick, pattern="brick")],
        stacks=st, paint=band),
        "From photographs of 1945 in the memorial book: a bare brick gable with four round-headed windows and a round one above. The rear wing of "
        "today's tax office, and it stands on that wing's mapped outline.")


def evangelical_church():
    """An octagon under a tent roof with a glazed lantern, a sacristy on one side and the porch on the other; war graves of 1915 before it."""
    R, D, L = 2.8, 12.1, 18.6                                    # the octagon starts at R and is D across
    wall, white, tin, wood = "#ab9370", "#f1ede2", "#80837f", "#8b7355"
    arch = dict(width_m=1.35, sill_m=1.65, height_m=2.45, arched=True)
    st = [dict(kind="facet", body=0, face=k, **arch) for k in (0, 1, 3, 4, 5, 7)]
    st += S("front", "door", 1.3, width_m=1.0, height_m=2.1, sill_m=.35, steps=2, color="#7a6a55")
    st += S("front", "window", 16.1, sill_m=1.5, height_m=1.1, width_m=.6)
    st += S("right", "door", D / 2, width_m=1.6, height_m=2.8, sill_m=.3, steps=2)
    cornice = [[4.95, 5.2, white, .1], [5.2, 5.5, white, .24], [0, .55, white, .07]]
    low = [[4.2, 4.6, white, .12], [0, .55, white, .07]]
    bodies = [dict(rect_m=[R, R + D, 0, D], height_m=5.5, octagon=True, bands=cornice),
              dict(rect_m=[0, 4, 3.55, 8.55], height_m=4.6, bands=low), dict(rect_m=[14, 17.4, 3.55, 8.55], height_m=4.6, bands=low)]
    roofs = [dict(rect_m=[0, 4.4, 3.55, 8.55], kind="hip", eave_m=4.6, ridge_m=5.9, overhang_m=.3),
             dict(rect_m=[13.3, L, 3.55, 8.55], kind="gable", ridge="parallel", eave_m=4.6, ridge_m=6.0, overhang_m=.3, gable=white)]
    c = R + D / 2
    caps = [dict(t_m=c, d_m=D / 2, base_m=5.5, width_m=D, height_m=3.1, kind="spire", octagon=True, overhang_m=.45, top_m=2.6, color=tin),
            dict(t_m=c, d_m=D / 2, base_m=8.3, width_m=2.7, height_m=1.1, kind="spire", octagon=True, overhang_m=.25, drum_m=3.1, drum_color=white,
                 openings=dict(width_m=.72, height_m=1.75, sill_m=.95, color="#46525a"), color=tin, finial=dict(height_m=1.3, color="#c9a94e", radius_m=.05, cross=True))]
    blocks = [dict(rect_m=[17.9, 18.35, d - .22, d + .22], from_m=-.3, to_m=4.25, color=white, top=white) for d in (3.85, 5.2, 6.9, 8.25)]
    blocks += [dict(rect_m=[17.4, L, 3.55, 8.55], from_m=4.2, to_m=4.6, color=white, top=white)]
    grass, sand = "#5f7445", "#d8ceb4"
    for t in (2.2, 5.8, 10.6, 14.2):                             # the graves: turf edges, sand on top, plain timber crosses
        for k in range(9):
            d = -6 - 1.7 * k
            blocks += [dict(rect_m=[t, t + 2.1, d - .95, d], from_m=-.4, to_m=.22, color=grass, top=grass),
                       dict(rect_m=[t + .14, t + 1.96, d - .81, d - .14], from_m=.2, to_m=.26, color=sand, top=sand)]
            h = 1.35 + .12 * ((k * 5 + int(t)) % 4)
            blocks += [dict(rect_m=[t + 2.14, t + 2.21, d - .52, d - .43], from_m=-.4, to_m=h, color=wood, top=wood),
                       dict(rect_m=[t + 2.14, t + 2.2, d - .82, d - .13], from_m=h - .45, to_m=h - .31, color=wood, top=wood)]
    blocks += [dict(rect_m=[19.4 + .22 * k, 19.5 + .22 * k, 3.0, 3.06], from_m=-.4, to_m=1.2, color=white, top=white) for k in range(30)]
    blocks += [dict(rect_m=[19.3, 26, 3.06, 3.1], from_m=y, to_m=y + .09, color=white, top=white) for y in (.2, .8)]
    field, stone = "#8f8a7f", "#b9b4a8"                          # the memorial stone of 1915; its exact spot is not known
    blocks += [dict(rect_m=[19.6, 22.8, -9.4, -8.2], from_m=-.4, to_m=1.1, color=field, top=stone),
               dict(rect_m=[20.65, 21.75, -9, -8.6], from_m=1.1, to_m=2.2, color=stone, top=stone),
               dict(rect_m=[20.8, 21.6, -8.98, -8.62], from_m=2.2, to_m=2.5, color=stone, top=stone)]
    return ghost(12, "Kościół ewangelicki (1841 – II wojna światowa)", (22.983762, 53.845068), (.574, .819), L, D, dict(
        outline_m=[[0, L, 0, D]], colors=dict(colors(wall, tin, white, white), sheet=tin), bodies=bodies, roofs=roofs, caps=caps, blocks=blocks, stacks=st),
        "From a photograph of the First World War found locally, looked at and not copied: an octagon with round-headed windows, a seamed tent roof, "
        "an octagonal glazed lantern, low wings at both ends, one with a white pillar, and rows of German war graves. Sizes follow from the height of a soldier in it "
        "(about 12 m across, walls 5.5 m). Wikipedia after Szlaszynski and Makowski (2007): timber, by Hipolit Kossuth, finished in 1841, sheet roof of 1890-1892. "
        "The colours, the far side, the lantern's top, the number of graves and the compass direction (porch to the former Szewska) are estimated; the memorial "
        "stone follows a photograph of July 1915 (fotopolska.eu b319981).")


def court_house():
    """The former court in Dluga (today 3 Maja): two storeys between two end bays under round gables, a balcony over the middle door."""
    W, D, E = 25, 12, 5.2                                        # E: how wide the end bays are
    wall, trim, tin, iron = "#c9ad78", "#ece2c8", "#6f4a3e", "#2f2d2b"
    bays = [6.6 + 1.967 * k for k in range(7)]
    up, low = dict(sill_m=5.75, height_m=2.15, width_m=1.0, surround=True, lintel=True), dict(sill_m=1.65, height_m=2.1, width_m=1.0, surround=True)
    st = S("front", "window", *(b for k, b in enumerate(bays) if k != 3), **up) + S("front", "window", *(b for k, b in enumerate(bays) if k != 3), **low)
    st += S("front", "window", 12.5, sill_m=4.98, height_m=2.9, width_m=1.2, surround=True, lintel=True)
    st += S("front", "door", 12.5, width_m=1.5, height_m=2.7, sill_m=.75, steps=4)
    for c in (E / 2, W - E / 2):                                 # the paired windows of the end bays and the round light in each gable
        st += S("front", "window", c - .75, c + .75, **dict(up, width_m=.95)) + S("front", "roundel", c, sill_m=10.35, width_m=.8, wall_m=8.5, out_m=.04, color="#4a453d")
    st += S("front", "window", E / 2 - .75, E / 2 + .75, **dict(low, width_m=.95))
    st += S("front", "window", W - E / 2, sill_m=.8, height_m=3.0, width_m=1.5, arched=True, surround=True)
    for s in ("left", "right"):
        st += S(s, "window", 3.2, 8.6, **up) + S(s, "window", 3.2, 8.6, **low)
    st += S("back", "window", 3, 7, 11, 14, 18, 22, **dict(up, lintel=False)) + S("back", "window", 3, 7, 11, 18, 22, **low) + S("back", "door", 14, width_m=1.2, height_m=2.3, sill_m=.6, steps=3)
    blocks, roofs, paint = [], [dict(rect_m=[0, W, 0, D], kind="hip", eave_m=8.8, ridge_m=12.6, overhang_m=.4)], []
    for t in (0, W - E):
        blocks += [dict(rect_m=[t, t + E, -.3, .25], from_m=8.8, to_m=9.75, color=wall, top=trim),
                   dict(rect_m=[t - .12, t + E + .12, -.48, .25], from_m=8.62, to_m=8.82, color=trim, top=trim),
                   dict(rect_m=[t - .06, t + E + .06, -.4, .3], from_m=9.75, to_m=9.9, color=trim, top=trim)]
        for x in (t + .3, t + E - .3):                           # piers with urns beside the gable
            blocks += [dict(rect_m=[x - .25, x + .25, -.32, .2], from_m=9.9, to_m=10.5, color=wall, top=trim),
                       dict(rect_m=[x - .14, x + .14, -.2, .08], from_m=10.5, to_m=11.0, color=trim, top=trim)]
        for x in (t + .28, t + E / 2, t + E - .28):              # pilasters of the upper floor
            blocks += [dict(rect_m=[x - .16, x + .16, -.42, -.3], from_m=4.95, to_m=8.62, color=trim, top=trim)]
        roofs += [dict(rect_m=[t + 1.0, t + E - 1.0, -.3, .25], kind="barrel", ridge="perpendicular", eave_m=9.9, ridge_m=11.5, overhang_m=.08, verge_m=.1, gable=wall, color=trim)]
    for a, b in ((0, E), (E, W - E), (W - E, W)):                # string courses and the grooves of the ground floor
        paint += [dict(side="front", from_m=a + .02, to_m=b - .02, low_m=4.55, high_m=4.85, color=trim, offset_m=.09)]
        paint += [dict(side="front", from_m=a + .02, to_m=b - .02, low_m=y, high_m=y + .05, color="#a98f60", offset_m=.02) for y in (1.4, 2.1, 2.8, 3.5, 4.1)]
    paint += [dict(side="front", from_m=E, to_m=W - E, low_m=8.4, high_m=8.75, color=trim, offset_m=.14)]
    blocks += [dict(rect_m=[10.9, 14.1, -1.15, 0], from_m=4.78, to_m=4.96, color=trim, top=trim)]
    blocks += [dict(rect_m=[t, t + .22, -.8, 0], from_m=4.2, to_m=4.78, color=trim, top=trim) for t in (11.15, 13.63)]
    for y in (5.05, 5.9):
        blocks += [dict(rect_m=r, from_m=y, to_m=y + .05, color=iron, top=iron) for r in ([10.93, 14.07, -1.12, -1.07], [10.93, 10.98, -1.12, 0], [14.02, 14.07, -1.12, 0])]
    blocks += [dict(rect_m=[10.93 + .19 * k, 10.96 + .19 * k, -1.11, -1.08], from_m=4.96, to_m=5.95, color=iron, top=iron) for k in range(17)]
    for a, b in ((0, 11.4), (13.6, W)):                          # the iron fence of the front garden
        blocks += [dict(rect_m=[a, b, -3.02, -2.98], from_m=y, to_m=y + .05, color=iron, top=iron) for y in (.45, 1.25)]
        blocks += [dict(rect_m=[a + .25 * k, a + .25 * k + .03, -3.02, -2.98], from_m=-.3, to_m=1.45, color=iron, top=iron) for k in range(int((b - a) / .25) + 1)]
    blocks += [dict(rect_m=[t, t + .6, 5.7, 6.3], from_m=11, to_m=13.6, color="#8a5340", top="#6b665d") for t in (6.5, 18)]
    return ghost(13, "Dawny sąd, ul. Długa (dziś 3 Maja), miejsce przybliżone", (22.984922, 53.842123), (.55, .835), W, D, dict(
        outline_m=[[0, W, 0, D], [0, E, -.3, 0], [W - E, W, -.3, 0]], colors=colors(wall, tin, trim, "#8f887b"),
        bodies=[dict(rect_m=[0, W, 0, D], height_m=8.8, plinth_m=.8), dict(rect_m=[0, E, -.3, D], height_m=8.8, plinth_m=.8),
                dict(rect_m=[W - E, W, -.3, D], height_m=8.8, plinth_m=.8)],
        roofs=roofs, blocks=blocks, stacks=st, paint=paint),
        "Facade after postcards of 1907, about 1910 and 1915 (fotopolska.eu and jzi.org.pl, looked at, not copied). That it was the court is local knowledge, told to this "
        "project. It stood on the even side of the street: the basilica shows behind it on the left. The spot, about 250 m from the towers, is worked out from the perspective "
        "of one postcard and may be some fifty metres off. The number of windows is read from a slanted view.")


def sawmill():
    """The sawmill in Lipowiec, measured on the GUGiK orthophotos of 2012-2020; walls and windows from press photographs."""
    place = lambda x, y: (23.0372 + x / KX, 53.8549 + y / KY)  # noqa: E731
    south, street, yard = (.461, -.887), (-.461, .887), (.528, -.849)
    plaster, sheet, rust, brick = "#e4dfd1", "#5c5a57", "#74423a", "#96583f"
    press = ("Plan and roofs from the GUGiK orthophotos of 2012-2020, walls from press photographs of 2021-2024 (augustow.org, Radio Bialystok; "
             "looked at, not copied). The sources disagree on the beginning: 1937 by Radio Bialystok. ")
    row = lambda side, length, sill, high, wide, step: S(side, "window", *(step / 2 + step * k for k in range(int(length / step))),  # noqa: E731
                                                          sill_m=sill, height_m=high, width_m=wide)
    W, D, low, mid = 33.2, 62.7, 17.3, 39
    st = [dict(side="front", at_m=t, sill_m=1.4, height_m=1.5, width_m=3.2) for t in (6.6, 12.6, 18.6)]
    st += [dict(side="front", at_m=t, sill_m=5.9, height_m=1.2, width_m=1.75, wall_m=5.3) for t in (8.8, 10.7, 12.6, 14.5, 16.4)]
    st += [dict(side="front", at_m=t, from_m=low - 1, sill_m=10.6, height_m=.8, width_m=.6, wall_m=8.2) for t in (12.6, 15.2)]
    st += [dict(side="left", at_m=d, sill_m=4.2, height_m=.9, width_m=1.5, wall_m=4.6) for d in (2.4, 5.4, 8.4, 11.4, 14.4)]
    st += [dict(side="left", at_m=d, sill_m=1.2, height_m=1.5, width_m=2.2) for d in (3, 7, 11, 15)]
    st += [dict(side="left", at_m=d, sill_m=2.2, height_m=4.6, width_m=1.1) for d in (19.8, 23.4, 27, 30.6, 34.2, 42, 46, 50, 54, 58)]
    st += [dict(side="right", at_m=d, sill_m=2.2, height_m=4.6, width_m=1.1) for d in (19.8, 23.4, 27, 30.6)]
    st += [dict(side="right", at_m=d, sill_m=1.6, height_m=1.2, width_m=2.0) for d in (38, 43, 48, 53, 58)]
    roof = lambda rect, eave, ridge, color: dict(rect_m=rect, kind="barrel", ridge="perpendicular", eave_m=eave, ridge_m=ridge,  # noqa: E731
                                                 overhang_m=.3, color=color)
    tall = ghost(6, "Tartak na Lipowcu, hala (rozebrana w 2021)", place(94, -33), south, W, D, dict(base_m=-1.4,
        colors=colors(plaster, sheet, "#efece2", "#a59f92"),
        bodies=[dict(rect_m=[0, 3.4, 1, low], height_m=3.3), dict(rect_m=[3.4, 21.8, 0, low], height_m=5.4),
                dict(rect_m=[3.4, 24.4, low, mid], height_m=8.4), dict(rect_m=[3.4, 24.4, mid, D], height_m=9.2),
                dict(rect_m=[24.4, W, 35, 61.3], height_m=4.6)],
        roofs=[roof([3.4, 21.8, 0, low], 5.4, 8.3, sheet), roof([3.4, 24.4, low, mid], 8.4, 12.8, rust), roof([3.4, 24.4, mid, D], 9.2, 13.8, rust)],
        caps=[dict(kind="chimney", t_m=12.6, d_m=37, base_m=12.4, width_m=1.7, top_m=1.7, height_m=1.7, color="#7c463a")], stacks=st), press)
    pale = []
    A, B, L, M = 17.6, 27.5, 92, 19.4
    for number, name, at, face, w, d, params in (
            (7, "hala od ulicy", (74.8, 8.6), street, L, M, dict(
                bodies=[dict(rect_m=[0, 21, 0, M], height_m=5.6), dict(rect_m=[21, 46, 0, M], height_m=8.2), dict(rect_m=[46, 76, 0, M], height_m=6.6),
                        dict(rect_m=[76, L, 0, M], height_m=5.0)],
                roofs=[dict(rect_m=[a, b, 0, M], kind="gable", eave_m=e, ridge_m=e + 1.3, overhang_m=.3) for a, b, e in (
                    (0, 21, 5.6), (21, 46, 8.2), (46, 76, 6.6), (76, L, 5.0))],
                stacks=row("front", L, 1.6, 2.2, 1.6, 4.6) + row("back", L - 18, 1.6, 2.2, 1.6, 4.6))),
            (11, "skrzydło", (52.6, -29.45), south, A, B, dict(
                bodies=[dict(rect_m=[0, A, 0, B], height_m=5)], roofs=[dict(rect_m=[0, A, 0, B], kind="gable", ridge="perpendicular", eave_m=5, ridge_m=6.2, overhang_m=.3)],
                stacks=row("left", B, 1.6, 2, 1.6, 4.6) + row("right", B, 1.6, 2, 1.6, 4.6) + S("front", "door", A / 2, width_m=3.4, height_m=3.4, sill_m=0))),
            *((n, "hala północna", at, yard, w, d, dict(
                bodies=[dict(rect_m=[0, w, 0, d], height_m=5.2)], roofs=[roof([0, w, 0, d], 5.2, 9.4, "#5c5f62")],
                stacks=row("left", d, 2.2, 1.6, 2.2, 5) + row("right", d, 2.2, 1.6, 2.2, 5) + S("front", "door", w / 2, width_m=4, height_m=3.8, sill_m=0)))
              for n, at, w, d in ((8, (40.7, 55.7), 23.1, 55.7), (9, (2.2, 50.3), 27, 25.6)))):
        pale.append(ghost(number, f"Tartak na Lipowcu, {name}", place(*at), face, w, d, faded(dict(params, colors=colors(plaster, sheet, "#efece2", "#a59f92"))),
                          press + "The age of this part is unknown, so it stands pale like the later buildings."))
    chimney = ghost(10, "Komin tartaku na Lipowcu (50 m, wysadzony 26 czerwca 2024)", place(113.1, -27.3), south, 4.9, 4.9, dict(
        colors=colors(brick, "#8f8a80", "#efece2"), bodies=[dict(rect_m=[0, 4.9, 0, 4.9], height_m=.35)],
        caps=[dict(kind="chimney", t_m=2.45, d_m=2.45, base_m=.3, width_m=4.2, top_m=2.6, height_m=49.7, color=brick, pattern="brick",
                   rings_m=[3.2 * k for k in range(1, 15)], gallery_m=23.5)]),
        press + "The height of 50 m is reported; the foot is where the leaning shaft and its shadow meet on the orthophotos of 2012, 2019 and 2020.")
    return [tall, *pale, chimney]


def main():
    area = json.loads((HERE / "area.json").read_text())
    # The terrain grid must cover exactly the area: cut whole cells out and move the bounds onto them.
    ground = json.loads((HERE / area["terrain_file"]).read_text())
    (w, south, e, n), cols, rows_n = ground["bbox"], ground["columns"], ground["rows"]
    dx, dy = (e - w) / (cols - 1), (n - south) / (rows_n - 1)
    c0, c1 = round((BBOX[0] - w) / dx), round((BBOX[2] - w) / dx)
    r0, r1 = round((n - BBOX[3]) / dy), round((n - BBOX[1]) / dy)          # rows run from the north
    bbox = [round(v, 7) for v in (w + c0 * dx, n - r1 * dy, w + c1 * dx, n - r0 * dy)]
    root = ET.parse(HERE / "district.osm").getroot()
    everything = {w.get("id") for w in root.iter("way")}
    nodes = {n.get("id"): (float(n.get("lon")), float(n.get("lat"))) for n in root.iter("node")}
    tags = lambda e: {t.get("k"): t.get("v") for t in e.findall("tag")}  # noqa: E731
    metres = lambda c: [((x - 22.98) * KX, (y - 53.844) * KY) for x, y in c]  # noqa: E731
    ways = []
    for way in root.iter("way"):
        if "building" in (t := tags(way)):
            ring = [nodes[n.get("ref")] for n in way.findall("nd") if n.get("ref") in nodes]
            if len(ring) > 3:
                ways.append((way, t, Polygon(metres(ring)).buffer(0)))
    tree = STRtree([w[2] for w in ways])
    covers = lambda p: [ways[i][0].get("id") for i in tree.query(p) if ways[i][2].covers(p)]  # noqa: E731

    def key(street, number):
        """One spelling for the registers' and the map's street names: no titles, first names or ranks."""
        words = re.sub(r"\b(ul\.|ulica|al\.|aleja|ks\.|księdza|ignacego|kard\.|kardynała|stefana|marii|henryka|jana(?= kili)|adama)\s*", "", street.strip().lower())
        return re.sub(r"^i pułku", "1 pułku", words).strip(), number.lower()

    houses = {}
    for way, t, _ in ways:
        if "addr:housenumber" in t:
            houses.setdefault(key(t.get("addr:street", ""), t["addr:housenumber"]), set()).add(way.get("id"))
    for node in root.iter("node"):
        if "addr:housenumber" in (t := tags(node)):
            houses.setdefault(key(t.get("addr:street", ""), t["addr:housenumber"]), set()).update(covers(Point(*metres([nodes[node.get("id")]])[0])))
    listed, listed_dates = [], {}

    def walk(o):
        if isinstance(o, dict):
            if "status" in o and "built" in o:
                listed.append(o)
            else:
                [walk(v) for v in o.values()]
        elif isinstance(o, list):
            [walk(v) for v in o]

    walk(json.loads((HERE / "heritage/list.json").read_text()))
    old, missing = {"244913031", "440042787", "440042781", "245946336", "439594803", "1077415767", "228291565", "198312071", "303728338"}, []          # Tartaczna 24 and 26, the Evangelical parsonage; the lodge of the market church, seen on an old postcard from the basilica tower
    for item in listed:
        years = [int(y) for y in re.findall(r"1[5-9]\d\d", item["built"] or "")]
        early = min(years) < 1940 if years else bool(re.search(r"XVI|XIX|poł|l\. [123]0|pocz", item["built"] or ""))
        if item["status"] != "existing" or not early:
            continue
        match = re.match(r"(.+?)\s+(\d+\w*)$", item["address"] or "")
        found = set(houses.get(key(*match.groups()), ())) if match else set()
        if item.get("lat"):
            found |= set(covers(Point(*metres([(item["lon"], item["lat"])])[0])))
        old |= found
        if span := dates.years(item["built"]):
            listed_dates.update({way: dict(built=span, how="register", note=f"{item['name']}: {item['built']}") for way in found})
        if not found:
            missing.append(item["address"])
    listed_dates["198312071"] = dict(built=[1926, 1927], how="register", note="the teachers' seminary: 1927 (heritage list); bricks of the church on the market, pulled down in 1926")   # the list also gives its address to the yacht club
    # Today's street furniture and car parks go; three streets get the old names that the sources state.
    modern = ({"highway": ("crossing", "traffic_signals", "bus_stop", "street_lamp", "give_way", "stop")}, {"amenity": (
        "parking", "parking_space", "bicycle_parking", "shelter", "charging_station", "parcel_locker", "vending_machine", "fountain")},
        {"building": ("roof", "carport")}, {"service": ("parking_aisle",)}, {"advertising": None}, {"power": None}, {"footway": ("crossing",)}, {"leisure": ("pitch", "playground", "fitness_station")})
    for element in list(root):
        t = tags(element)
        if element.tag != "relation" and any(k in t and (v is None or t[k] in v) for m in modern for k, v in m.items()):
            if element.tag == "way":
                root.remove(element)
            else:
                for tag in element.findall("tag"):
                    element.remove(tag)
        elif element.tag == "relation" and t.get("amenity") == "parking":
            root.remove(element)
        elif "highway" in t and (name := OLD_NAMES.get(t.get("name"))):
            next(x for x in element.findall("tag") if x.get("k") == "name").set("v", name)
    root[:] = [e for e in root if not (e.tag == "node" and tags(e).get("historic") in ("monument", "memorial"))]
    ways = [w for w in ways if w[1].get("building") not in ("roof", "carport")]
    tree = STRtree([w[2] for w in ways])
    ghosts = [synagogue(), town_hall(), market_church(), river_church(), butchers_prayer_house(), evangelical_church(), court_house(), *sawmill(), *widok.houses(ghost), *nadnetta.houses(ghost), *rozebrane.houses(ghost), *rozebrane_ulice.houses(ghost), wskazane.tobacco_barn(ghost, colors)]
    # What the views from the tower add: never on top of a lost house known better, or of an old one that still stands.
    built = dates.load()
    still = [
        (w.get("id"), Polygon([nodes[n.get("ref")] for n in w.iter("nd")])) for w, t, plan in ways
        if w.get("id") not in z_wiezy.REPLACED and (w.get("id") in old or w.get("id") in built and dates.stood(built[w.get("id")], YEAR))]
    ghosts += [z_wiezy.market1(ghost), *z_wiezy.row6(ghost), *z_wiezy.stalls(ghost)]
    ghosts += z_wiezy.houses(ghost, taken=[(g["entry"]["name"], Polygon(g["ring"])) for g in ghosts], kept=still)
    gone = set()
    for g in ghosts:
        plan = Polygon(metres(g["ring"])).buffer(1)
        gone |= {ways[i][0].get("id") for i in tree.query(plan) if ways[i][2].intersects(plan)}
    gone -= z_wiezy.BESIDE                                                                     # they share a wall with a lost house and still stand
    print("replaced by lost buildings:", sorted(gone))
    modelled = {m["target"][17:]: m["name"] for m in json.loads((HERE / "architecture.json").read_text())}
    (HERE / "heritage/dates-register.json").write_text(json.dumps(listed_dates, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    known = dates.load()
    dated = {way: dates.stood(record, YEAR) for way, record in known.items()}
    old |= {way for way, there in dated.items() if there and way in everything} | widok.STILL | set(z_wiezy.BEFORE)
    timber = (drewniane.REBUILT | drewniane.STILL | {drewniane.CHERRY, drewniane.PORCH} | set(wskazane.OLD_HOUSES) | set(rozebrane_ulice.BEFORE) | {"250091702", "1106005748"}) & everything
    print("timber houses dated as post-war, kept all the same:", sorted(w for w in timber if dated.get(w) is False))
    old -= {way for way, there in dated.items() if there is False}
    old |= timber | set(z_wiezy.BEFORE)
    later = {way for way, there in dated.items() if there is False and way in everything} - timber - set(z_wiezy.BEFORE)
    later |= {w.get("id") for w, t, plan in ways if w.get("id") not in old and surely_later(
        w.get("id"), t, plan, area["building_overrides"].get(f"building-osm-way-{w.get('id')}", {}), modelled.get(w.get("id")))}
    print(len(later), "buildings of after the war left out")
    gone |= later | nadnetta.ABSENT | nadnetta.PATHS
    for way in root.iter("way"):
        if way.get("id") in nadnetta.UNPAVED:
            next(x for x in way.findall("tag") if x.get("k") == "surface").set("v", "ground")
    for way in root.iter("way"):
        z_wiezy.old_street(way)
    z_wiezy.pave(root)
    # Shops, offices and other places of today say nothing about the old town; house numbers and streets stay.
    for node in root.iter("node"):
        if any(k in ("shop", "amenity", "office", "craft", "tourism", "healthcare", "leisure", "emergency") for k in tags(node)):
            for tag in node.findall("tag"):
                if not tag.get("k").startswith("addr:"):
                    node.remove(tag)
    root[:] = [e for e in root if not (e.tag == "way" and e.get("id") in gone)]
    present = {e.get("id") for e in root if e.tag == "way"}
    inside = {w[0].get("id") for w in ways if w[0].get("id") in present and w[2].intersects(Polygon(metres([(bbox[0], bbox[1]), (bbox[2], bbox[1]), (bbox[2], bbox[3]), (bbox[0], bbox[3])])))} - gone
    first = next(root.iter("way"))
    place = list(root).index(first)
    for g in ghosts:
        way = ET.Element("way", id=g["way"], version="1", timestamp="2026-12-18T00:00:00Z")
        for k, (lon, lat) in enumerate(g["ring"]):
            node = f"{g['way']}{k}"
            root.insert(place, ET.Element("node", id=node, version="1", timestamp="2026-12-18T00:00:00Z", lat=f"{lat:.7f}", lon=f"{lon:.7f}"))
            place += 1
            ET.SubElement(way, "nd", ref=node)
        ET.SubElement(way, "nd", ref=f"{g['way']}0")
        ET.SubElement(way, "tag", k="building", v="yes")
        ET.SubElement(way, "tag", k="name", v=g["name"])
        root.append(way)
    (HERE / "city").mkdir(exist_ok=True)
    ET.ElementTree(root).write(HERE / "city/dawny.osm", encoding="utf-8")

    # An area relation that lost one of its outlines cannot be drawn: it goes as well.
    left = {e.get("id") for e in root if e.tag == "way"}
    lost = {w for w in everything if w not in left}
    root[:] = [e for e in root if e.tag != "relation" or not any(m.get("type") == "way" and m.get("ref") in lost for m in e.findall("member"))]

    models = json.loads((HERE / "architecture.json").read_text())
    rows = models if isinstance(models, list) else next(v for v in models.values() if isinstance(v, list))
    kept = [m if m["target"][17:] in old else dict(m, **{k: faded(v) for k, v in m.items() if k in ("params", "parts", "model")})
            for m in rows if m["target"].startswith("building-osm-way-") and m["target"][17:] in inside]
    for m in kept:                                               # standing buildings that once looked different
        way = m["target"][17:]
        if way == garrison.WAY:
            m.update(recipe="estate_block", name=garrison.NAME, params=garrison.church(), evidence=garrison.EVIDENCE, sources=garrison.SOURCES)
        elif way in OLD_FORMS:
            form, name, known = OLD_FORMS[way]
            params = form(m["params"])
            m.update(params=params, evidence=known + m["evidence"], **(dict(name=name) if name else {}), **(dict(recipe="estate_block") if "bodies" in params else {}))
        elif way in drewniane.REBUILT and way not in rozebrane_ulice.SAME_IN_2012 and way != rozebrane_ulice.BRICK or way in (drewniane.CHERRY, drewniane.PORCH):
            drewniane.dress(m)
        elif way == "245162694":
            m.update(name="Dom Turka, ul. 3 Maja 16", params=rozebrane.turek(m["params"]), evidence=rozebrane.TUREK + m["evidence"])
        elif way == str(bialy_domek.WAY):
            m.update(params=dict(m["params"], **bialy_domek.house(joinery(), old=True)), evidence=bialy_domek.OLD + m["evidence"])
        elif way in z_wiezy.BEFORE:
            z_wiezy.BEFORE[way](m)
        elif way in widok.BEFORE:
            form, known = widok.BEFORE[way]
            m.update(params=form(m["params"]), evidence=known + m["evidence"])
    rows[:] = [*kept, *(g["entry"] for g in ghosts)]
    (HERE / "architecture-dawny.json").write_text(json.dumps(models, ensure_ascii=False, indent=1))

    overrides = {}
    for target, record in area["building_overrides"].items():
        way = target.rsplit("-", 1)[1]
        if target.startswith("building-osm-way-") and way in inside:
            overrides[target] = record if way in old else dict(record, finish=dict(PALE, **faded(record.get("finish") or {})))
    ground.update(bbox=bbox, columns=c1 - c0 + 1, rows=r1 - r0 + 1,
                  elevations=[v for r in range(r0, r1 + 1) for v in ground["elevations"][r * cols + c0:r * cols + c1 + 1]])
    (HERE / "city/terrain-dawny.json").write_text(json.dumps(ground))
    # Today's trees that stand in or right beside a lost building go.
    plans = [Polygon(metres(g["ring"])).buffer(13) for g in ghosts]
    church = next(w for w in root.iter("way") if w.get("id") == garrison.WAY)      # stood on an open square on both photographs
    plans.append(Polygon(metres([nodes[n.get("ref")] for n in church.iter("nd")])).buffer(42))
    plans += [Polygon(metres([nadnetta.lonlat(*p) for p in c])) for c in (*nadnetta.CLEAR, *z_wiezy.CLEAR)]
    near = lambda lon, lat: any(p.covers(Point(*metres([(lon, lat)])[0])) for p in plans)  # noqa: E731
    trees = json.loads((HERE / area["surveyed_trees_file"]).read_text())
    trees["trees"] = [t for t in trees["trees"] if bbox[0] < t[0] < bbox[2] and bbox[1] < t[1] < bbox[3] and not near(*t[:2])] + rozebrane.POPLARS
    (HERE / "city/trees-dawny.json").write_text(json.dumps(trees))
    for node in list(root.iter("node")):
        if tags(node).get("natural") == "tree" and near(*nodes[node.get("id")]):
            root.remove(node)
    ET.ElementTree(root).write(HERE / "city/dawny.osm", encoding="utf-8")
    for name in ("stories_file", "memorial_nodes", "memorial_ways", "fountains_file", "monuments", "credits_file"):
        area.pop(name, None)
    area.update(id="augustow-dawny", title="Dawny Augustów", bbox=bbox, terrain_file="city/terrain-dawny.json", surveyed_trees_file="city/trees-dawny.json", osm_file="city/dawny.osm", traffic=False,
                water_checks=[], architecture_file="architecture-dawny.json", building_overrides=overrides)
    (HERE / "area-dawny.json").write_text(json.dumps(area, ensure_ascii=False, indent=1))
    print(len(inside), "buildings today,", len(old & inside), "known from before 1940,", len(kept), "of them modelled; no building found for:",
          sorted(set(missing)))


main()
