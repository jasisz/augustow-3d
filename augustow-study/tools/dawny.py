"""Write area-dawny.json: the old town centre, made out of today's city minus what came later plus what is gone.

    python tools/dawny.py && ../Tyaicoon/city build area-dawny.json --tiles

In colour: buildings the heritage lists date to before 1940, and lost ones rebuilt from photographs. Pale: later buildings
and those whose date is not known. Lost buildings did not all stand at once, so each name carries its years."""
import ast
import json
import math
import random
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import bialy_domek
import boki
import dluga
import kasyno
import mlyn
import na_miejscu
import plan1944
import po_obrysie
import stopnie
import ploty
import sluza
import spartak
import plywalnia
import dach1944
import dziury1944
import dates
import dawna_stolarka
import dawne_fronty
import dawne_podworka
import dawne_ulice
import drewniane
import garrison
import hospicjum  # noqa: E402
import robotnicza  # noqa: E402
import rysunki63  # noqa: E402
import rysunki65  # noqa: E402
import rysunki66  # noqa: E402
import rysunki67  # noqa: E402
import wojska_domy  # noqa: E402
import wiek_gpr  # noqa: E402
import powojenne  # noqa: E402
import rozebrane
import nadnetta
import widok
import z_lotu
import chreptowicza
import konopnickiej
import lipowiec
import tartaczna_dawniej
import tartak_dawniej
import mosty
import tory
import od_mostu
import cmentarz
import cmentarze_zydowskie
import cmentarz_parafialny
import cmentarz_studzieniczna
import koszary  # noqa: E402
import studzieniczna  # noqa: E402
import swierkowa
import z_profilu
import z_wiezy
import zarzad_wodny
import przystan
import rozebrane_ulice
import willa
import wskazane
from shapely.affinity import translate
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree

HERE = Path(__file__).resolve().parent.parent
BBOX = [22.9505, 53.8280, 23.1120, 53.8685]        # from the fields west of Rajgrodzka to the chapel of Studzieniczna, north to the barracks and the yacht club, south past Klonownica: every roof read on the 1944 aerial photographs
YEAR = 1944                                                        # the aerial photographs of October 1944 are the latest witness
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
299798341 1389159424 252113630 252113647 244854927 247011212 1354930485 1076846532 1076846536 1076846537 1077415768 245869187
384184420 897141397 1104997369""".split())      # the last row lies beyond the photographs of 1944: a hexagon near Studzieniczna and a stepped pavilion in the woods, both pulled down since, and a long flat-roofed house among the pines; judged by plan and roof only (round 70)
NEW_KINDS = {"garage", "garages", "supermarket", "construction", "hangar", "kindergarten", "service", "electricity", "greenhouse"}


# Standing houses with an older form known: way -> (form, name in the old view or None, evidence).
OLD_FORMS = {way: (form, rozebrane_ulice.NAMES.get(way), known) for way, (form, known) in rozebrane_ulice.BEFORE.items()} | wskazane.BEFORE | willa.BEFORE | z_profilu.BEFORE | lipowiec.BEFORE | chreptowicza.BEFORE | konopnickiej.BEFORE | swierkowa.BEFORE | koszary.BEFORE | tartaczna_dawniej.BEFORE | cmentarz.BEFORE | wojska_domy.BEFORE | dawne_fronty.BEFORE | wiek_gpr.BEFORE | powojenne.BEFORE | dach1944.BEFORE | zarzad_wodny.BEFORE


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
    """Long enough for two parts: the prayer hall with five tall windows to the street, behind it a two-storey porch; a pediment at either end."""
    W, L = 20, 36.5
    white, tin = "#e9e5d9", "#a39d90"
    low, high = dict(sill_m=1.0, height_m=.75, width_m=1.3, arched=True), dict(sill_m=5.0, height_m=1.5, width_m=1.2)
    lune = dict(sill_m=7.95, height_m=1.0, width_m=1.9, arched=True, wall_m=7, out_m=.34)
    st = S("front", "window", 2.2, 6.6, 13.4, 17.8, **high) + S("front", "window", 2.2, 17.8, **low) + S("front", "window", W / 2, **lune)
    st += S("back", "window", 2.2, 6.2, W / 2, 13.8, 17.8, **high) + S("back", "window", W / 2, **lune) + S("back", "window", 6.2, 13.8, sill_m=1.4, height_m=1.5, width_m=1.2)
    st += S("back", "door", W / 2, width_m=2.1, height_m=2.9, sill_m=.3, steps=2)
    for s in ("left", "right"):
        st += S(s, "window", 5.6, 9.3, 13.0, 16.7, 20.4, sill_m=2.3, height_m=3.8, width_m=1.4, arched=True) + S(s, "window", 2.2, 26.0, 29.8, 33.8, **high) + S(s, "window", 26.0, 33.8, sill_m=1.4, height_m=1.5, width_m=1.2)
    st += S("right", "door", 29.8, width_m=1.4, height_m=2.4, sill_m=.8, steps=4)
    niche = [dict(side="front", from_m=a, to_m=b, low_m=.9, high_m=3.2, color="#d9d4c5") for a, b in ((5.4, 6.8), (8.2, 11.8), (13.2, 14.6))]
    band = [dict(side=s, from_m=.02, to_m=m, low_m=y, high_m=y + .18, color="#f4f1e8", offset_m=.06)
            for s, m in (("front", W - .02), ("back", W - .02), ("right", L - .02), ("left", L - .02)) for y in (3.9, 7.1)]
    strips = [dict(side=s, from_m=t - .3, to_m=t + .3, low_m=.5, high_m=7.1, color="#f4f1e8", offset_m=.05) for s in ("front", "back") for t in (.32, 4.1, 15.9, W - .32)]
    return ghost(1, "Wielka Synagoga (1840 – II wojna światowa)", (22.975493, 53.843703), SE, W, L, dict(
        colors=colors(white, tin, "#f4f1e8"), bodies=[dict(rect_m=[0, W, 0, L], height_m=7.5)],
        roofs=[dict(rect_m=[0, W, 0, L], kind="hip", ridge="perpendicular", eave_m=7.5, ridge_m=12.2, overhang_m=.45),
               dict(rect_m=[4.0, 16.0, -.3, 6], kind="gable", ridge="perpendicular", eave_m=7.5, ridge_m=10.0, overhang_m=.35),
               dict(rect_m=[4.0, 16.0, L - 6, L + .3], kind="gable", ridge="perpendicular", eave_m=7.5, ridge_m=10.0, overhang_m=.35)],
        stacks=st, paint=niche + band + strips),
        "The plan is read off its roofless walls on an aerial photograph of 1944: about 36 by 20 m, with a cross wall a third of the way from the north-western end. From a photograph taken "
        "from above, probably from the tower of the town hall, come the pedimented south-eastern end, the five tall round-headed windows along the street and the low hipped roof; from one of 1945, "
        "in the town's memorial book, the north-western front with its door, five windows and a half-round one in the pediment.")


def study_house():
    """Beit midrash: a white gable two storeys high with rows of small windows, tall round-headed ones of the prayer hall along the street, a light sheet roof."""
    W, L = 16.5, 20.5
    white, tin = "#ece8dc", "#a9a597"
    pair = dict(sill_m=4.3, height_m=1.5, width_m=.95)
    st = S("front", "window", *(1.5 + 2.25 * k for k in range(7)), **pair) + S("front", "window", 1.5, 3.75, 6.0, 10.5, 12.75, 15.0, sill_m=1.2, height_m=1.4, width_m=.95)
    st += S("front", "door", 8.25, width_m=1.2, height_m=2.3, sill_m=.2, steps=1) + S("front", "window", 8.0, sill_m=8.0, height_m=1.2, width_m=.8, wall_m=6)
    for s in ("left", "right"):
        st += S(s, "window", 2.2, 5.0, sill_m=4.2, height_m=1.7, width_m=1.0, arched=True) + S(s, "window", 2.2, 5.0, sill_m=1.2, height_m=1.4, width_m=.95)
        st += S(s, "window", 9.0, 11.8, 14.6, 17.4, sill_m=2.2, height_m=3.2, width_m=1.0, arched=True)
    st += S("back", "window", 3.5, 6.5, 10.0, 13.0, sill_m=2.2, height_m=3.2, width_m=1.0, arched=True)
    band = [dict(side=s, from_m=.02, to_m=L - .02, low_m=6.35, high_m=6.6, color="#f6f3ea", offset_m=.07) for s in ("left", "right")]
    return ghost(707, "Bejt Midrasz, dom nauki i modlitwy (nie istnieje)", (22.981364 - 389.4 / 65660, 53.842906 + 134.6 / 111132), (-.84, .54), W, L, dict(
        colors=colors(white, tin, "#f6f3ea"), bodies=[dict(rect_m=[0, W, 0, L], height_m=6.8)],
        roofs=[dict(rect_m=[0, W, 0, L], kind="gable", ridge="perpendicular", eave_m=6.8, ridge_m=12.6, overhang_m=.3, gable=white)],
        blocks=[dict(rect_m=[t - .45, t + .45, d - .35, d + .35], from_m=8.5, to_m=h, color="#9a8f80", top="#5f574e") for t, d, h in ((7.2, .9, 13.5), (9.3, 1.2, 13.4), (12.8, 10.0, 11.0))], stacks=st, paint=band),
        "From one photograph in the town's memorial book, looked at on a local page: a wide white gable with seven windows upstairs and a door below, then along the street two pairs of windows and a row of tall round-headed ones. "
        "The place is an estimate: the book puts it by the front of the Great Synagogue, and roofless walls of fitting size, about 21 by 16 m, stand across the street there on an aerial photograph of 1944.")


def town_hall():
    """Two low wings under pediments on both sides of five tall bays, a slender clock tower close behind the front."""
    W, D, mid = 39, 13, 19.5
    wall, trim, tin, dark, rail = "#d8c79d", "#f0eadb", "#8d8a84", "#3c3a36", "#2f2d2b"
    a, b = 11.0, 28.0                                                                    # the tall middle part
    bays = (12.6, 15.6, 19.5, 23.2, 26.4)
    st = S("front", "window", *bays, sill_m=5.0, height_m=1.95, width_m=1.2, surround=True)
    st += S("front", "window", *(t for t in bays if t != mid), sill_m=1.2, height_m=2.2, width_m=1.2)
    st += S("front", "door", mid, width_m=1.6, height_m=2.7, sill_m=.3, steps=2)
    for s in (-1, 1):                                                                     # in each wing two windows and, at the far end, a tall doorway
        st += S("front", "window", mid + s * 10.6, mid + s * 14.0, sill_m=1.2, height_m=2.1, width_m=1.3) + S("front", "door", mid + s * 17.4, width_m=1.7, height_m=2.9, sill_m=.1)
    st += S("back", "window", *bays, sill_m=5.0, height_m=1.8, width_m=1.1) + S("back", "window", *bays, 3, 6.5, 32.5, 36, sill_m=1.2, height_m=2.0, width_m=1.1)
    st += S("left", "window", 8.0, 10.6, sill_m=5.1, height_m=1.6, width_m=1.0, from_m=a - .1) + S("right", "window", 8.0, 10.6, sill_m=5.1, height_m=1.6, width_m=1.0, from_m=b + .1)
    st += S("left", "window", 3.2, 6.8, 10.4, sill_m=1.2, height_m=1.9, width_m=1.1) + S("right", "window", 3.2, 6.8, 10.4, sill_m=1.2, height_m=1.9, width_m=1.1)
    d0, half = 1.9, 2.15                                                                  # the tower
    c = d0 + half
    for s, at in (("front", mid), ("back", mid), ("left", c), ("right", c)):
        st += S(s, "window", at, sill_m=11.9, height_m=2.4, width_m=1.0, arched=True) if s in ("left", "right") else S(s, "roundel", at, sill_m=13.4, width_m=1.15, color=dark)
        st += S(s, "roundel", at, sill_m=9.9, width_m=.95, color=dark) + S(s, "roundel", at, sill_m=17.75, width_m=1.0, color="#f6f4ec", frame_m=.1)
    blocks = [dict(rect_m=[mid - r, mid + r, c - r, c + r], from_m=y, to_m=z, color=trim, top=tin)
              for r, y, z in ((2.4, 11.0, 11.28), (2.2, 14.9, 15.1), (2.45, 15.1, 15.35), (2.65, 15.35, 15.6))]
    for u in (mid - half - .04, mid + half - .42):                                        # pale corner strips of the tower
        for v in (c - half - .04, c + half - .42):
            blocks += [dict(rect_m=[u, u + .46, v, v + .46], from_m=11.28, to_m=14.9, color=trim, top=trim)]
    for y in (16.0, 16.5):
        blocks += [dict(rect_m=r, from_m=y, to_m=y + .06, color=rail, top=rail) for r in
                   ([mid - 2.5, mid + 2.5, c - 2.5, c - 2.44], [mid - 2.5, mid + 2.5, c + 2.44, c + 2.5], [mid - 2.5, mid - 2.44, c - 2.5, c + 2.5], [mid + 2.44, mid + 2.5, c - 2.5, c + 2.5])]
    for k in range(11):
        u = -2.47 + .494 * k
        blocks += [dict(rect_m=[x - .025, x + .025, y - .025, y + .025], from_m=15.6, to_m=16.5, color=rail, top=rail) for x, y in ((mid + u, c - 2.47), (mid + u, c + 2.47), (mid - 2.47, c + u), (mid + 2.47, c + u))]
    blocks += [dict(rect_m=[mid + x - .13, mid + x + .13, c + y - .13, c + y + .13], from_m=15.6, to_m=16.75, color=trim, top=trim) for x in (-2.4, 2.4) for y in (-2.4, 2.4)]
    for t in (24.0, 27.2):                                                                # two broad chimneys
        blocks += [dict(rect_m=[t - .9, t + .9, 6.0, 7.0], from_m=8, to_m=10.9, color="#b9a98a", top=dark), dict(rect_m=[t - 1.0, t + 1.0, 5.9, 7.1], from_m=10.5, to_m=10.7, color="#a5967a", top=trim)]

    def flat(t0, t1, low, high, color, out=.08, d=0.0):
        return dict(rect_m=[round(t0, 3), round(t1, 3), d - out, d], from_m=low, to_m=high, color=color, top=color)

    blocks += [flat(a - .05, b + .05, 4.05, 4.3, trim), flat(a - .1, b + .1, 4.3, 4.42, trim, .16), flat(a - .1, b + .1, 7.2, 7.4, trim, .1), *(flat(a + .1 + .34 * k, a + .26 + .34 * k, 7.5, 7.68, trim, .22) for k in range(50))]
    blocks += [flat(t - .85, t + .85, 7.1, 7.25, trim, .2) for t in bays] + [flat(t - .8, t + .8, 4.8, 4.95, trim, .14) for t in bays]
    for t in (*bays, *(mid + s * u for s in (-1, 1) for u in (10.6, 14.0, 17.4))):          # wedge-shaped keystones over the ground floor
        top = 4.0 if a < t < b else 3.95
        blocks += [flat(t - .17 - .05 * k, t + .17 + .05 * k, 3.45 + .1 * k, 3.56 + .1 * k, trim, .07) for k in range(int((top - 3.45) / .1))]
    blocks += [flat(a, b, .55 + .42 * k, .585 + .42 * k, "#c4b28a", .015) for k in range(8)]  # the jointed ground floor
    for s in (-1, 1):
        t0, t1 = sorted((mid + s * 8.5, mid + s * 19.5))
        blocks += [flat(t0, t1, 3.95, 4.2, trim, .1), flat(t0 - .1, t1 + .1, 4.2, 4.34, trim, .3), *(flat(t, t + .55, .4, 3.95, trim, .05) for t in (t0 + .02, t1 - .57))]
        blocks += [flat(t0, t1, .55 + .42 * k, .585 + .42 * k, "#c4b28a", .015) for k in range(8)]
        c0 = (t0 + t1) / 2
        blocks += [dict(shape="loft", axis="t", rect_m=[min(u, c0), max(u, c0), -.14, .02], from_m=4.3, to_m=6.9, color=trim, top=trim,
                        ends_m=[[-.14, .02, y0, y0 + .24] for _, y0 in sorted(((u, 4.34), (c0, 6.35)))]) for u in (t0, t1)]
    return ghost(2, "Ratusz (1. połowa XIX w. – 1944)", (22.977056, 53.843639), NE, W, D, dict(
        colors=colors(wall, tin, trim), blocks=blocks, stacks=st,
        bodies=[dict(rect_m=[a, b, 0, 12.2], height_m=8), dict(rect_m=[0, a, .0, D], height_m=4.3), dict(rect_m=[b, W, .0, D], height_m=4.3),
                dict(rect_m=[mid - half - .15, mid + half + .15, c - half - .15, c + half + .15], height_m=11.1), dict(rect_m=[mid - half, mid + half, c - half, c + half], height_m=15.2),
                dict(rect_m=[mid - 1.05, mid + 1.05, c - 1.05, c + 1.05], height_m=18.5, color="#8b8578")],
        roofs=[dict(rect_m=[a, b, 0, 12.2], kind="hip", eave_m=8, ridge_m=10.2, overhang_m=.55),
               *(dict(rect_m=[*r, 0, D], kind="gable", ridge="perpendicular", eave_m=4.34, ridge_m=6.6, overhang_m=.35, verge_m=[.3, .3]) for r in ((0, a), (b, W)))],
        caps=[dict(t_m=mid, d_m=c, base_m=18.5, width_m=2.1, height_m=.6, kind="spire", overhang_m=.4, finial=dict(height_m=1.8, color=rail, radius_m=.04))]),
        "From three postcards of the front, seen from both ends and square on: five bays on two floors between two low wings under triangular gables, wedge-shaped keystones, a slender tower with a round window, "
        "a clock and an iron gallery close behind the front. The place is the point given by Wikipedia, in today's gap in the south-western side of the square. The sources disagree "
        "about the beginning (1836 or 1847).", shift=(-2.5, D / 2))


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
    st = S("front", "window", 1.5, 4.2, 6.9, 9.6, sill_m=4.2, height_m=1.8, width_m=1.2, arched=True) + S("front", "window", W / 2, sill_m=7.75, height_m=1.0, width_m=1.9, arched=True, wall_m=6)
    st += S("front", "window", 1.5, 4.2, 6.9, sill_m=1.1, height_m=1.5, width_m=1.15)
    for s in ("left", "right"):
        st += S(s, "window", 2.2, 4.9, 7.6, 10.3, 13.0, 15.6, sill_m=3.0, height_m=2.4, width_m=1.15, arched=True)
    band = [dict(side=s, from_m=.02, to_m=m, low_m=y, high_m=y + h, color=dark, pattern="brick", offset_m=.07)
            for s, m in (("front", W - .02), ("left", L - .02), ("right", L - .02)) for y, h in ((2.5, .2), (6.7, .45))]
    return ghost(5, "Synagoga Jatke Klojz (1925–1928, dziś tył Urzędu Skarbowego)", (22.976283, 53.842836), SW_WING, W, L, dict(
        colors=colors(brick, "#6b5f57", "#c08a70", plinth="#7a5446"), bodies=[dict(rect_m=[0, W, 0, L], height_m=7.2, pattern="brick"), dict(rect_m=[7.9, 12.3, -3.0, .1], height_m=2.7, pattern="brick")],
        roofs=[dict(rect_m=[0, W, 0, L], kind="gable", ridge="perpendicular", eave_m=7.2, ridge_m=10.4, overhang_m=.4, gable=brick, pattern="brick"),
               dict(rect_m=[7.9, 12.3, -3.0, .1], kind="gable", ridge="perpendicular", eave_m=2.7, ridge_m=4.1, overhang_m=.3, gable=brick, pattern="brick")],
        stacks=st, paint=band),
        "From photographs of 1945 in the memorial book: a bare brick gable with four round-headed windows over a row of square ones, a half-round window above and a little gabled porch at the right, tall windows along the sides under a band of toothed brick. The rear wing of "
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


# The churchyard of the Evangelical church, off the aerial photograph of October 1944: bare pale ground cut off from the gardens behind it. Good to about four metres.
CHURCHYARD = [(6, 43), (24, 26), (14, 3.4), (-2, -19), (-14, -32.6), (-28, -15), (-8.6, 27)]


def hallowed(root, nodes):
    """Graveyards and church grounds, where no gardens, fruit trees or yard fences are laid out. The war cemetery of the Soviet soldiers came only
    in 1949, the one of the ghetto at ul. Waryńskiego in 1941."""
    out = [Polygon([plan1944.metres(22.9838 + x / KX, 53.8451 + y / KY) for x, y in CHURCHYARD])]
    for way in root.iter("way"):
        t = {k.get("k"): k.get("v") for k in way.findall("tag")}
        if way.get("id") not in ("1314900512", "1314692349") and (t.get("landuse") in ("cemetery", "religious") or t.get("amenity") in ("grave_yard", "place_of_worship")):
            ring = [plan1944.metres(*map(float, nodes[n.get("ref")][:2])) for n in way.findall("nd") if n.get("ref") in nodes]
            if len(ring) > 3:
                out.append(Polygon(ring).buffer(8 if "building" in t else 1))
    return out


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
        caps=[dict(kind="chimney", t_m=2.45, d_m=2.45, base_m=.3, width_m=4.2, top_m=2.6, height_m=49.7, color="#d6cfc1",
                   rings_m=[3.2 * k for k in range(1, 15)], gallery_m=23.5)]),
        press + "The height of 50 m is reported; the foot is where the leaning shaft and its shadow meet on the orthophotos of 2012, 2019 and 2020.")
    northern = [p for p in pale if p["way"] == str(9_000_000_008)]   # the only later hall that may have had a predecessor by 1944
    return [*tartak_dawniej.houses(ghost), *northern, chimney]


STREETS = ("primary", "secondary", "tertiary", "residential", "unclassified", "living_street")


def clear_the_streets(root, ghosts, standing, old, metres):
    """No house stands on a carriageway. A lost house read from the air or from the tower lies within a few metres of its true place, so it steps aside;
    one that finds no room goes. A standing house with nothing to show its age, on a street of 1944, is of after the war: its way is returned."""
    tags = lambda e: {t.get("k"): t.get("v") for t in e.findall("tag")}  # noqa: E731
    nodes = {n.get("id"): (float(n.get("lon")), float(n.get("lat"))) for n in root.iter("node")}
    axes = {}
    for way in root.iter("way"):
        if tags(way).get("highway") in STREETS:
            points = [nodes[n.get("ref")] for n in way.findall("nd") if n.get("ref") in nodes]
            if len(points) > 1:
                axes[way] = LineString(metres(points))
    # A nameless street read off the photographs that runs beside a known one, or through houses that stood, is a misread track.
    read = [w for w in axes if w.get("id").startswith("98000") and not tags(w).get("name")]
    firm = unary_union([line for w, line in axes.items() if w not in read]).buffer(26)
    for way in read:
        line = axes[way]
        if line.intersection(firm).length > .65 * line.length and line.length > 60 or sum(p.intersection(line.buffer(2.6, cap_style=2)).area for w, p in standing if w in old and p.distance(line) < 3) > 15:
            print("misread track:", way.get("id"), round(line.length), "m")
            root.remove(way)
            del axes[way]
    lines = [line.buffer(2.6, cap_style=2) for line in axes.values()]
    roads = STRtree(lines)
    covered = lambda plan: sum(lines[i].intersection(plan).area for i in roads.query(plan))  # noqa: E731
    late = {way for way, plan in standing if way not in old and covered(plan) > 5}
    print("undated houses on a street of 1944, left out:", sorted(late))
    plans = {way: plan for way, plan in standing if way not in late} | {g["way"]: Polygon(metres(g["ring"])) for g in ghosts}
    for g in list(ghosts):
        number, plan = int(g["way"]) - 9_000_000_000, plans[g["way"]]
        if not (200 <= number <= 800 or number >= 2000) or number in (287, 288, 289, 702) or covered(plan) < 2:
            continue
        near = [p for way, p in plans.items() if way != g["way"] and p.distance(plan) < 12]
        here = sum(p.intersection(plan).area for p in near)
        for far, turn in ((r, a) for r in range(1, 10) for a in range(16)):
            dx, dy = far * math.cos(turn * math.pi / 8), far * math.sin(turn * math.pi / 8)
            moved = translate(plan, dx, dy)
            if covered(moved) < .5 and sum(p.intersection(moved).area for p in near) <= here + 1:
                step = lambda p: (p[0] + dx / KX, p[1] + dy / KY)  # noqa: E731, B023
                g["ring"] = [step(p) for p in g["ring"]]
                g["entry"]["anchors"] = {k: list(step(v)) for k, v in g["entry"]["anchors"].items()}
                plans[g["way"]] = moved
                print("off the street:", number, far, "m")
                break
        else:
            print("no room beside the street:", number, round(covered(plan)), "m2")
            if 300 <= number < 2000:                              # those read from the air later keep the place the photograph gives them
                ghosts.remove(g)
                del plans[g["way"]]
    return late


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
    old, missing = {"244913031", "440042787", "440042781", "245946336", "439594803", "1077415767", "198312071", "303728338"}, []          # Tartaczna 24 and 26, the Evangelical parsonage; the lodge of the market church, seen on an old postcard from the basilica tower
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
    old -= powojenne.NOT_LISTED
    # Today's street furniture and car parks go; three streets get the old names that the sources state.
    modern = ({"highway": ("crossing", "traffic_signals", "bus_stop", "street_lamp", "give_way", "stop")}, {"amenity": (
        "parking", "parking_space", "bicycle_parking", "shelter", "charging_station", "parcel_locker", "vending_machine", "fountain")},
        {"building": ("roof", "carport")}, {"service": ("parking_aisle",)}, {"advertising": None}, {"power": None}, {"footway": ("crossing",)}, {"leisure": ("pitch", "track", "playground", "fitness_station")})
    for element in list(root):
        t = tags(element)
        if element.tag != "relation" and any(k in t and (v is None or t[k] in v) for m in modern for k, v in m.items()):
            if element.tag == "way":
                root.remove(element)
            else:
                for tag in element.findall("tag"):
                    element.remove(tag)
        elif element.tag == "relation" and (t.get("amenity") == "parking" or "building" in t):          # the one building drawn so is the employment office, of after the war
            root.remove(element)
        elif "building" in t and re.match(r"Starostwo|Żagielek|Augustów Ag1|Dom zakonny|Plebania|Urząd", t.get("name", "")):          # who is in the house today
            element.remove(next(x for x in element.findall("tag") if x.get("k") == "name"))
        elif "highway" in t and (name := OLD_NAMES.get(t.get("name"))):
            next(x for x in element.findall("tag") if x.get("k") == "name").set("v", name)
    root[:] = [e for e in root if not (e.tag == "node" and tags(e).get("historic") in ("monument", "memorial"))]
    ways = [w for w in ways if w[1].get("building") not in ("roof", "carport")]
    tree = STRtree([w[2] for w in ways])
    ghosts = [synagogue(), study_house(), town_hall(), market_church(), river_church(), butchers_prayer_house(), evangelical_church(), *sawmill(), *od_mostu.houses(ghost), *widok.houses(ghost), *nadnetta.houses(ghost), *rozebrane.houses(ghost), *rozebrane_ulice.houses(ghost), wskazane.tobacco_barn(ghost, colors), *studzieniczna.old_well(ghost)]
    # What the views from the tower add: never on top of a lost house known better, or of an old one that still stands.
    built = dates.load()
    still = [
        (w.get("id"), Polygon([nodes[n.get("ref")] for n in w.iter("nd")])) for w, t, plan in ways
        if w.get("id") not in z_wiezy.REPLACED | dziury1944.OPEN and (w.get("id") in old or w.get("id") in built and dates.stood(built[w.get("id")], YEAR))]
    ghosts += [z_wiezy.market1(ghost), *z_wiezy.row6(ghost), *z_wiezy.stalls(ghost), *dluga.houses(ghost), plywalnia.pool(ghost), *kasyno.houses(ghost), *spartak.houses(ghost), *hospicjum.houses(ghost), *mlyn.houses(ghost), *sluza.houses(ghost), *zarzad_wodny.houses(ghost), *przystan.houses(ghost)]
    ghosts = dziury1944.settled(ghosts, KX, KY)
    ghosts += z_wiezy.houses(ghost, taken=[(g["entry"]["name"], Polygon(g["ring"])) for g in ghosts], kept=still)
    ghosts += z_lotu.houses(ghost, taken=[(g["entry"]["name"], Polygon(g["ring"])) for g in ghosts], kept=still)
    gone = set()
    for g in ghosts:
        plan = Polygon(metres(g["ring"])).buffer(1)
        gone |= {ways[i][0].get("id") for i in tree.query(plan) if ways[i][2].intersects(plan)}
        # A house that has stood since then is no hole: a lost one that merely touches it from the side leaves it alone.
        if int(g["way"]) >= 9_000_000_200:
            gone -= {way for way, shape in still if (m := Polygon(metres(list(shape.exterior.coords)))).intersects(plan) and m.intersection(plan).area < .2 * m.area}
    gone -= dziury1944.BESIDE
    gone -= z_wiezy.BESIDE                                                                     # they share a wall with a lost house and still stand
    print("replaced by lost buildings:", sorted(gone))
    modelled = {m["target"][17:]: m["name"] for m in json.loads((HERE / "architecture.json").read_text())}
    (HERE / "heritage/dates-register.json").write_text(json.dumps(listed_dates, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    listed_old = set(old)                                                                     # listed and named old buildings: no aerial reading drops them
    known = dates.load()
    dated = {way: dates.stood(record, YEAR) for way, record in known.items()}
    old |= {way for way, there in dated.items() if there and way in everything} | widok.STILL | set(z_wiezy.BEFORE)
    timber = (drewniane.REBUILT | drewniane.STILL | {drewniane.CHERRY, drewniane.PORCH} | set(wskazane.OLD_HOUSES) | {z_profilu.VILLA, z_profilu.COTTAGE, z_profilu.BURNT, lipowiec.LOGS, *chreptowicza.BEFORE, konopnickiej.SISTERS, *swierkowa.BEFORE, *tartaczna_dawniej.BEFORE} | set(rozebrane_ulice.BEFORE) | set(drewniane.LOOK["stood"]) | {"250091702", "1106005748"}) & everything - wiek_gpr.OPEN - drewniane.OPEN_1944 - powojenne.later() - dach1944.GONE
    print("timber houses dated as post-war, kept all the same:", sorted(w for w in timber if dated.get(w) is False))
    old -= {way for way, there in dated.items() if there is False} - listed_old
    old |= timber | set(z_wiezy.BEFORE)
    later = {way for way, there in dated.items() if there is False and way in everything} - timber - set(z_wiezy.BEFORE) - listed_old
    later |= {w.get("id") for w, t, plan in ways if w.get("id") not in old and known.get(w.get("id"), {}).get("built", [None, None])[1] != 1944 and surely_later(
        w.get("id"), t, plan, area["building_overrides"].get(f"building-osm-way-{w.get('id')}", {}), modelled.get(w.get("id")))}
    print(len(later), "buildings of after the war left out")
    later |= (set(drewniane.LOOK["later"]) - timber) | kasyno.built_later(ways, metres) - old
    reread = {way for way, r in json.loads((HERE / "heritage/dates-partyzantow.json").read_text()).items() if r["built"][1] == YEAR}
    restyled = reread & set(drewniane.LOOK["later"]) | dawne_fronty.RESTYLED           # a roof of this plan stood in 1944, the house looks later: rebuilt or refaced, so white
    restyled |= dach1944.WHITE
    later -= restyled | dach1944.BACK
    later -= set(koszary.ADDED)
    old |= set(koszary.ADDED)
    old -= restyled
    old -= drewniane.OPEN_1944
    later |= drewniane.OPEN_1944 | dach1944.GONE
    gone |= later | dziury1944.OPEN | nadnetta.ABSENT | nadnetta.PATHS
    for way in root.iter("way"):
        if way.get("id") in nadnetta.UNPAVED:
            next(x for x in way.findall("tag") if x.get("k") == "surface").set("v", "ground")
    goose = [nodes[n.get("ref")] for n in next(w for w in root.iter("way") if w.get("id") == "300179570").findall("nd")]
    plan1944.modern(root)
    water, dug, filled = plan1944.shores(root)
    plan1944.streets(root, water)
    plan1944.suburbs(root, [plan.centroid for w, _, plan in ways if w.get("id") not in gone and not (known.get(w.get("id"), {}).get("built", [None])[0] or 0) > 1944], metres)
    # Gesia: a street then, a walk between the blocks now (told by a resident), on the line of that walk.
    lane, spots = ET.Element("way", id="9800009000", version="1", timestamp="2026-12-20T00:00:00Z"), goose
    for k, (lon, lat) in enumerate(spots):
        root.insert(0, ET.Element("node", id=f"98000090000{k:02}", version="1", timestamp="2026-12-20T00:00:00Z", lat=f"{lat:.7f}", lon=f"{lon:.7f}"))
        ET.SubElement(lane, "nd", ref=f"98000090000{k:02}")
    for key, value in (("highway", "residential"), ("name", "Gęsia"), ("surface", "ground"), ("width", "5"), ("lanes", "1")):
        ET.SubElement(lane, "tag", k=key, v=value)
    root.append(lane)
    for way in root.iter("way"):
        z_wiezy.old_street(way)
    gone |= clear_the_streets(root, ghosts, [(w.get("id"), plan) for w, _, plan in ways if w.get("id") not in gone], old, metres)
    root[:] = [e for e in root if not (e.tag == "way" and z_wiezy.old_walk(e))]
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
    for number, (ring, cover) in enumerate(((plywalnia.SAND, "sand"), (kasyno.PARADE, "bare_soil"), (tartak_dawniej.yard_m(), "sand"))):
        patch = ET.Element("way", id=f"90009{number}0000", version="1", timestamp="2026-12-19T00:00:00Z")
        for k, (x, y) in enumerate([*ring, ring[0]]):
            ref = f"90009{number}00001{k % len(ring):02}"
            if k < len(ring):
                lon, lat = plywalnia.lonlat(x, y)
                root.insert(place, ET.Element("node", id=ref, version="1", timestamp="2026-12-19T00:00:00Z", lat=f"{lat:.7f}", lon=f"{lon:.7f}"))
                place += 1
            ET.SubElement(patch, "nd", ref=ref)
        ET.SubElement(patch, "tag", k="natural", v=cover)
        root.append(patch)
    mosty.timber(root)
    tory.before(root)
    for element in [e for e in root if e.tag in ("way", "relation")]:                          # no pier, marina or slipway of today anywhere in the old view
        t = {x.get("k"): x.get("v") for x in element.findall("tag")}
        if t.get("man_made") == "pier" or t.get("leisure") in ("marina", "slipway"):
            root.remove(element)
    cmentarz.shrink(root)                                                                     # the cemetery of 1944 was smaller
    (HERE / "city").mkdir(exist_ok=True)
    ET.ElementTree(root).write(HERE / "city/dawny.osm", encoding="utf-8")

    # An area relation that lost one of its outlines cannot be drawn: it goes as well.
    left = {e.get("id") for e in root if e.tag == "way"}
    lost = {w for w in everything if w not in left}
    root[:] = [e for e in root if e.tag != "relation" or not any(m.get("type") == "way" and m.get("ref") in lost for m in e.findall("member"))]

    models = json.loads((HERE / "architecture.json").read_text())
    rows = models if isinstance(models, list) else next(v for v in models.values() if isinstance(v, list))
    rows[:] = rysunki66.old_view(rysunki67.old_view(rysunki65.old_view(rows)))                                                           # what was drawn anew after today's pictures only
    rows += koszary.added_rows({m["target"] for m in rows})                                    # barracks built up into flats later
    rows += wiek_gpr.added_rows({m["target"] for m in rows})
    rows[:] = [dict(m, params=dawne_fronty.older(m["params"], rozebrane_ulice.PANELS)) if m["target"][17:] not in OLD_FORMS and m["target"][17:] not in z_wiezy.BEFORE else m for m in rows]
    town = na_miejscu.Town()
    rows[:] = [dawne_fronty.bare(m, town.plans[town.at[m["target"]]], na_miejscu.Frame) if (m["target"][17:] not in old or m["target"][17:] in wiek_gpr.PLAIN) and m["target"] in town.at and m["recipe"] in ("town_house", "estate_block")
               and "front" in (m.get("anchors") or {}) else m for m in rows]                    # what is shown in white stands alone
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
        elif way == "439594717":                                                               # the boards over the burnt gable are of our time
            m.update(params=dict(m["params"], blocks=[b for b in m["params"]["blocks"] if b.get("shape") != "panel"]))
        elif way in robotnicza.DATES:
            robotnicza.before(m)
        elif way == "245162697":
            m.update(params=dluga.halicki(m["params"]), evidence=dluga.HALICKI + m["evidence"])
        elif way == "245162693":
            m.update(params=dluga.number18(m["params"]), evidence=dluga.NUMBER18 + m["evidence"])
        elif way == "244949319":
            m.update(params=dluga.number31(m["params"]), evidence=dluga.NUMBER31 + m["evidence"])
        elif way == "245162694":
            m.update(name="Dom Turka, ul. 3 Maja 16", params=rozebrane.turek(m["params"]), evidence=rozebrane.TUREK + m["evidence"])
        elif way == str(bialy_domek.WAY):
            m.update(params=dict(m["params"], **bialy_domek.house(joinery(), old=True)), evidence=bialy_domek.OLD + m["evidence"])
        elif way == "440236838":
            boki.before(m)
        elif way in z_wiezy.BEFORE:
            z_wiezy.BEFORE[way](m)
        elif way in rysunki63.BEFORE:
            form, known = rysunki63.BEFORE[way]
            m.update(params=form(m["params"]), evidence=known + m["evidence"])
        elif way in widok.BEFORE:
            form, known = widok.BEFORE[way]
            m.update(params=form(m["params"]), evidence=known + m["evidence"])
    for m in kept:                                                                             # no solar panels in the old town
        if any(b.get("color") == rozebrane_ulice.PANELS for b in m["params"].get("blocks", [])):
            m["params"] = rozebrane_ulice._no_panels(m["params"])
        if re.search(r"roof window|skylight", m["evidence"], re.I) and m["params"].get("blocks"):
            m["params"] = dict(m["params"], blocks=[b for b in m["params"]["blocks"] if not (b.get("shape") == "loft" and b.get("color") in ("#56646d", "#55616a", "#4f5d66", "#505c62") and b["from_m"] > 2.8)])
        m["params"] = dawne_fronty.older(m["params"], rozebrane_ulice.PANELS)
        if m["params"].get("skylights"):                                                       # nor roof windows
            m["params"] = {k: v for k, v in m["params"].items() if k != "skylights"}
    rows[:] = [*kept, *(dawna_stolarka.before(g["entry"], lost=True) for g in ghosts)]
    overrides = {}
    for target, record in area["building_overrides"].items():
        way = target.rsplit("-", 1)[1]
        if target.startswith("building-osm-way-") and way in inside:
            if record.get("evidence", "").startswith("Not standing: no walls and no roof over the outline"):                  # gone by 2025 (roofs.py) says nothing of 1939
                record = {k: v for k, v in record.items() if k not in ("absent", "evidence")}
            if way in powojenne.ROOFS:
                record = dict(record, finish=dict(record.get("finish") or {}, roof_color=powojenne.ROOFS[way]))
            overrides[target] = record if way in old else dict(record, finish=dict(PALE, **faded(record.get("finish") or {})))
            if way in old and way in drewniane.LOOK["stood"] and way not in modelled and record.get("height_m", 0) < 7.5:      # its roof is on the photographs of 1944; boards and roofing by type
                pick = random.Random(int(way))
                overrides[target] = dict(record, finish=dict(record.get("finish") or {}, family="timber", wall_color=pick.choice(drewniane.WALLS), roof_color=pick.choice(drewniane.ROOFS)))
    ground.update(bbox=bbox, columns=c1 - c0 + 1, rows=r1 - r0 + 1,
                  elevations=[v for r in range(r0, r1 + 1) for v in ground["elevations"][r * cols + c0:r * cols + c1 + 1]])
    plan1944.ground(ground, dug, filled)
    (HERE / "city/terrain-dawny.json").write_text(json.dumps(ground))
    yards = [Polygon([plan1944.metres(*p) for p in ring]) for ring in (
        *(g["ring"] for g in ghosts), *([nodes[n.get("ref")] for n in w.findall("nd")] for w, _, _ in ways if w.get("id") in inside))]
    (HERE / "city/cover-dawny.json").write_text(json.dumps(plan1944.cover(json.loads((HERE / "lawns.json").read_text()), bbox, yards, plan1944.sides(root), spartak.PATHS)))
    # Today's trees that stand in or right beside a lost building go.
    plans = [Polygon(metres(g["ring"])).buffer(13) for g in ghosts if g["way"] != "9000000794"]     # the pines beside the harbour stay, its own ground is in CLEAR
    church = next(w for w in root.iter("way") if w.get("id") == garrison.WAY)      # stood on an open square on both photographs
    plans.append(Polygon(metres([nodes[n.get("ref")] for n in church.iter("nd")])).buffer(42))
    plans += [Polygon(metres([nadnetta.lonlat(*p) for p in c])) for c in (*nadnetta.CLEAR, *z_wiezy.CLEAR, *zarzad_wodny.CLEAR, *przystan.CLEAR)]
    plans.append(Polygon(metres([plywalnia.lonlat(*p) for p in plywalnia.SAND])))
    plans += [Polygon(metres([kasyno.lonlat(*p) for p in yard])) for yard in (kasyno.YARD, spartak.PLOT, sluza.YARD)]
    plans += [Polygon(metres([plan1944.lonlat(*p) for p in part.exterior.coords])) for part in plan1944.pieces(plan1944.treeless(), "Polygon")]
    plans += [Polygon(metres([plan1944.lonlat(*p) for p in LineString(line).buffer(wide).exterior.coords])) for line, wide in ((mosty.BYSTRY, 5), (mosty.DECK, 11))]
    plans.append(Polygon(metres([plan1944.lonlat(*p) for p in [(67.7, 40.7), (90.1, 19.3), (77.3, 5.2), (54.5, 27.0)]])))     # tall trees of today before no. 12: the postcard shows its gable clear
    # Nothing grows between a photograph taken from the street and what it shows: a wedge of 45 m before each low viewpoint.
    def sight(project):
        wedges = []
        for photo in area.get("experience", {}).get("photos", []):
            lon, lat, high, heading, _tilt, fov = photo["camera"][:6]
            if high > 15 or photo.get("image") == "tartaczna-w-sosnach.jpg":       # the pines along that street are what the photograph shows
                continue
            half = math.atan(math.tan(math.radians(fov) / 2) * photo.get("aspect", 1.5)) + .08
            x, y = project(lon, lat)
            reach = [(x + 45 * math.sin(math.radians(heading) + a), y + 45 * math.cos(math.radians(heading) + a)) for a in (-half, -half / 2, 0, half / 2, half)]
            wedges.append(Polygon([(x - 2 * math.sin(math.radians(heading)), y - 2 * math.cos(math.radians(heading))), *reach]))
        return wedges
    plans += sight(lambda lon, lat: metres([(lon, lat)])[0])
    plans.append(Polygon(metres(tartaczna_dawniej.corridor())))
    plans.append(Polygon(tartaczna_dawniej.WOOD44))                                          # and the whole wood about it in 1944
    plans.append(Polygon(metres(tartak_dawniej.yard())))                              # Tartaczna stood in a pine wood: today's garden trees go
    bare = STRtree(plans)
    near = lambda lon, lat: len(bare.query(Point(*metres([(lon, lat)])[0]), predicate="intersects")) > 0  # noqa: E731
    trees = json.loads((HERE / area["surveyed_trees_file"]).read_text())
    trees["trees"] = [t for t in trees["trees"] if bbox[0] < t[0] < bbox[2] and bbox[1] < t[1] < bbox[3] and not near(*t[:2])] + rozebrane.POPLARS + [[*(round(v, 6) for v in spartak.lonlat(x, y)), high, crown, "broadleaf"] for x, y, high, crown in spartak.TREES]
    # Fences, gates, poles and orchards between the houses.
    there = lambda ring: Polygon([plan1944.metres(*p) for p in ring]).buffer(0)  # noqa: E731
    stands = {w.get("id"): there([nodes[n.get("ref")] for n in w.findall("nd")]) for w, _, _ in ways if w.get("id") in inside} | {g["way"]: there(g["ring"]) for g in ghosts}
    kept_free = unary_union([Polygon(plan1944.SQUARE).buffer(6), Polygon(plywalnia.SAND), Polygon(kasyno.YARD), Polygon(kasyno.PARADE), Polygon(spartak.YARD), Polygon(sluza.YARD), *(Polygon(c) for c in (*nadnetta.CLEAR, *z_wiezy.CLEAR, *zarzad_wodny.CLEAR, *przystan.CLEAR))])
    kept_free = unary_union([kept_free, *hallowed(root, nodes)])
    kept_free = unary_union([kept_free, *sight(plan1944.metres)])                              # nobody grows cabbages on a grave
    fences, orchard = ploty.lay(root, [p for way, p in stands.items() if way != spartak.SERVICE_WAY], water.difference(plan1944.BASIN), kept_free, plan1944.treeless(), [plan1944.metres(*t[:2]) for t in trees["trees"]])
    # No fences, beds or fruit trees on the plot of Spartak and in its basin; the others keep their numbers.
    plot = Polygon(spartak.PLOT).buffer(1).union(plan1944.BASIN.buffer(2))
    fences = [(max(plan1944.pieces(f[0].difference(plot), "LineString") if f[1] != "beds" else [], key=lambda part: part.length, default=LineString()), *f[1:]) if f[0].intersects(plot) else f for f in fences]
    orchard = [o for o in orchard if not plot.contains(Point(o[0], o[1]))]
    # The standing houses: gardens without what is of our time, then casements, wooden doors and calmer paint for what the pictures of today gave.
    outline = {w.get("id"): Polygon([((x - na_miejscu.LON) * na_miejscu.KX, (y - na_miejscu.LAT) * na_miejscu.KY) for x, y in (nodes[n.get("ref")] for n in w.findall("nd"))]).buffer(0) for w, _, _ in ways if w.get("id") in inside & old}
    gardens = dawne_podworka.Yards(list(stands.values()), ploty.carriageways(root), unary_union([kept_free, water.buffer(2)]), [(*plan1944.metres(*t[:2]), t[4]) for t in trees["trees"]], fences, plan1944.metres, plan1944.lonlat)
    for k, m in enumerate(rows):
        if (way := m["target"][17:]) in outline and m["target"].startswith("building-osm-way-"):
            rows[k] = dawna_stolarka.before(gardens.tidy(dawne_ulice.mended(m), outline[way]))
    orchard += [t for t in gardens.trees if all(math.dist(t[:2], o[:2]) > 2.6 for o in orchard)]
    pickets = gardens.fences()
    for m in rows:
        if more := pickets.get(m["target"][17:]):
            m.setdefault("fences", []).extend(more)
    print(len(gardens.changed), "gardens of today cleared,", len(gardens.trees), "fruit trees or lilacs,", sum(map(len, pickets.values())), "lengths of pickets")
    ploty.attach(fences, [(m, stands[m["target"][17:]]) for m in rows if m["recipe"] in ("estate_block", "town_house") and m["target"][17:] in stands], plan1944.lonlat)
    wood = Polygon([plan1944.metres(*p) for p in tartaczna_dawniej.corridor()])                 # no orchards in the pine wood of Tartaczna
    works = Polygon([plan1944.metres(*p) for p in tartak_dawniej.yard()])
    forest44 = Polygon(tartaczna_dawniej.WOOD44)
    orchard = [o for o in orchard if not wood.contains(Point(o[0], o[1])) and not works.contains(Point(o[0], o[1])) and not forest44.contains(Point(o[0], o[1]))]
    trees["trees"] += [[*(round(v, 6) for v in plan1944.lonlat(x, y)), high, crown, "broadleaf"] for x, y, high, crown in orchard]
    houses = STRtree(list(stands.values()))
    lines = [[plan1944.metres(*nodes[n.get("ref")]) for n in w.findall("nd") if n.get("ref") in nodes] for w in root.iter("way") if tags(w).get("highway")]
    road = unary_union([LineString(line) for line in lines if len(line) > 1]).buffer(4.5)
    def taken(lon, lat):
        p = Point(*plan1944.metres(lon, lat))
        return road.contains(p) or len(houses.query(p.buffer(3.0), predicate="intersects")) > 0
    pines = tartaczna_dawniej.pines(taken)
    wet = water if hasattr(water, "contains") else unary_union(water)
    pines += tartaczna_dawniej.wood(lambda lon, lat: taken(lon, lat) or wet.contains(Point(*plan1944.metres(lon, lat))), lambda x, y: wood.contains(Point(x, y)))
    trees["trees"] += pines
    sky = [plan1944.lonlat(x, y) for x, y in nadnetta.SKY]
    trees["trees"] = [t for t in trees["trees"] if not any(abs(t[0] - a) * 65660 < 2 and abs(t[1] - b) * 111132 < 2 for a, b in sky)]
    today = {tuple(t) for t in cmentarze_zydowskie.trees()}                                   # the young wood round today's monument, the neighbour's trees
    trees["trees"] = [t for t in trees["trees"] if tuple(t) not in today]
    trees["trees"] += cmentarz.pines()                                                        # and pine wood beyond its fence
    print(len(pines), "pines along ulica Tartaczna")
    print(len(orchard), "fruit trees and saplings planted")
    for m in models:                                                                         # the barracks on Komunalna (later ZSZ nr 2) without the
        if m.get("target") == "building-osm-way-291358448":                                  # plastered post-war wings at its east end (looks: plaster, windows)
            q = m["params"]
            for key in ("bodies", "blocks", "roofs"):
                q[key] = [b for b in q.get(key, []) if not ("rect_m" in b and b["rect_m"][0] >= (97.25 if key == "bodies" else 97.45))]
            q["paint"] = [b for b in q.get("paint", []) if b.get("side") != "right" and b.get("from_m", 0) < 97.25]
            q["stacks"] = [b for b in q.get("stacks", []) if b.get("side") != "right" and b.get("at_m", 0) < 97.25]   # windows and doors
    models = [m for m in models if m.get("target") != "osm-way-9001900000-memorial-0"]
    models.append(cmentarz_studzieniczna.before())
    models.append({"target": "osm-way-9001900000-memorial-0", "recipe": "grave_field", "name": "Cmentarz żydowski (macewy)",
                   "params": {"style": "jewish", "fill": 0.5, "spacing_m": 2.3, "row_gap_m": 3.3, "scatter_m": 0.45, "turn_deg": 8,
                              "clearing_m": 16, "clearings": 0.38, "aisle_every": 5},
                   "evidence": "About 3 ha founded about 1820 (Polish Wikipedia). Stones thinned out, uneven rows and bare patches are an "
                               "illustration: individual graves were not surveyed and only eight matzevot survive.",
                   "sources": ["https://pl.wikipedia.org/wiki/Nowy_cmentarz_%C5%BCydowski_w_Augustowie"]})
    for model in models:
        model["params"].pop("floodlights", None)                                                 # the lamps around the basilica are of our time
    print("slabs of stepped roofs turned into slopes:", stopnie.apply(models))
    print("roofs ended at the outline of the walls:", po_obrysie.apply(models))
    print("fences that crossed a track:", tory.cut_fences(root, models))
    (HERE / "architecture-dawny.json").write_text(json.dumps(models, ensure_ascii=False, indent=1))
    bed = tory.open_ground(root)
    trees["trees"] = [t for t in trees["trees"] if not bed.contains(Point(*plan1944.metres(*t[:2])))]                                   # nor on the railway
    (HERE / "city/trees-dawny.json").write_text(json.dumps(trees))
    for node in list(root.iter("node")):
        if tags(node).get("natural") == "tree" and near(*nodes[node.get("id")]):
            root.remove(node)
    ET.ElementTree(root).write(HERE / "city/dawny.osm", encoding="utf-8")
    for name in ("stories_file", "geographic_overlays_file", "memorial_nodes", "memorial_ways", "fountains_file", "monuments", "credits_file", "osm_signals", "street_lamps", "decorations_file",
                 "building_kinds_file", "building_outlines_file"):                                   # today's garages and garden houses; the measured roofs stay
        area.pop(name, None)
    area["gone_ways"] = [g for g in area.get("gone_ways", []) if g["way"] not in cmentarz_parafialny.GONE]   # the alleys of the old part were there
    area.setdefault("gone_ways", []).append(dict(way="1314900512", evidence="The Soviet war cemetery opened in 1949, after this view."))
    area["gone_ways"].append(dict(way="1314692349", evidence="The cemetery of the ghetto at ul. Waryńskiego dates from 1941-1942 (Virtual Shtetl, POLIN), its stones were laid there in 2014-2016. Some guides put the town's first Jewish cemetery on this ground; no source knows of stones on it in 1939."))
    area.update(id="augustow-dawny", title="Domy Augustowa · dawniej", bbox=bbox, terrain_file="city/terrain-dawny.json", surveyed_cover_file="city/cover-dawny.json", reed_beds_file="reeds-dawny.json", surveyed_trees_file="city/trees-dawny.json", osm_file="city/dawny.osm", traffic=False,
                water_checks=[], architecture_file="architecture-dawny.json", intro_file="intro-dawny.json", building_overrides=overrides,
                grave_field={"style": "old"}, rail_track={"sleepers": "wood"},
                # tiles without buildings (forest, fields, lakes) are joined into packs: far fewer files to publish
                tile_packs=area.get("tile_packs") or {"block": 4},
                # tiles as small binary files instead of JSON: far less to download and to parse on a phone
                binary_tiles=area.get("binary_tiles", True),
                # the light picture of the whole town under the tiles, seen from afar and while tiles load
                stand_in_base=area.get("stand_in_base", True),
                # woods, lakes and roads beyond the border, as far as the map of 1929 shows them (okolica.py)
                stand_in_surroundings="okolica-dawny.json")
    # Winters were longer then: snow from late November to the first days of April (the cold years before the 1950s), so the old
    # view keeps its snow longer than today's calendar
    area.setdefault("experience", {})["seasons"] = {"spring": "04-05", "summer": "06-10", "autumn": "09-10", "winter": "11-20"}
    # Live weather is today's: the old view keeps the snow of its calendar, asks no weather service and has no weather button
    area["experience"].pop("weather", None)
    (HERE / "area-dawny.json").write_text(json.dumps(area, ensure_ascii=False, indent=1))
    print(len(inside), "buildings today,", len(old & inside), "known from before 1940,", len(kept), "of them modelled; no building found for:",
          sorted(set(missing)))


main()
