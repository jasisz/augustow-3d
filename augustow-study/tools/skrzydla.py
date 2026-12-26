"""Wings and back parts of houses that the map leaves out (round forty-six). The map drew the front half of these houses, their models followed it, and the rest of
the roof was missing: the land register and the survey of May 2025 both have it. Every part has the outline of the register (outlines.json, `part_of`), eaves and ridge
of the survey and the colours of its house. heritage/skrzydla.json holds the measures: rectangles with the height of the wall top at both ends and the walls that
stand free. What a picture shows is drawn below by hand, everything else has plain windows, called a guess in the evidence. None of it is in the old view."""
import json
from math import cos, pi, sin
from pathlib import Path

from shapely import constrained_delaunay_triangles
from shapely.geometry import Polygon

from boki import railing_of
from market import dates as _dates
from schematy11 import on
from schematy12 import colors, unlined
from schematy13 import face
from schematy15 import MONTHS, body, streets
from schematy20 import settle
from schematy23 import clear
from schematy24 import leaf, lit
from schematy25 import foot
from schematy26 import prism, tent
from schematy29 import across
from schematy33 import LOW, slope, writer
from schematy34 import garage
from schematy8 import slab

MONTHS.setdefault("2023-10", "October 2023")
MONTHS.setdefault("2022-07", "July 2022")
HERE = Path(__file__).resolve().parents[1]
WINGS = {r["id"]: r for r in json.loads((HERE / "heritage/skrzydla.json").read_text())}
WHITE, BROWN, DARK = "#f0efeb", "#6a4638", "#3a3d40"
FLOOR = 2.85
SEEN = {}                                                                   # id: (street, date, what the picture shows, options, drawing)


def seen(way, where, date, what, **options):
    def keep(f):
        SEEN[way] = where, date, what, options, f
        return f
    return keep


def plain(*ways, **options):
    """Parts that no picture shows well, but whose kind asks for something other than the windows of a home."""
    for way in ways:
        SEEN[way] = None, None, None, options, None


def line_of(w):
    """A free wall as a line, left end first as seen from outside, and a function from the place in the frame to metres along it."""
    a, z, c = *w["span"], w["at"]
    if w["side"] == "front":
        return ((a, c), (z, c)), lambda t: t - a
    if w["side"] == "back":
        return ((z, c), (a, c)), lambda t: z - t
    if w["side"] == "right":
        return ((c, a), (c, z)), lambda d: d - a
    return ((c, z), (c, a)), lambda d: z - d


def windows(r, w, frame, style):
    """Plain windows on one free wall: one above another on every floor, one in a gable."""
    (line, along), long, b = line_of(w), w["span"][1] - w["span"][0], []
    if style == "hall":
        n, top = round(long / 6), w["low"] - .6
        return lit(line, [(long * (k + .5) / n, 2.4, top - 1.0, top, 3) for k in range(n)], frame) if n and top > 2.4 else []
    if long < 1.7:
        return []
    n, wide = max(1, round(long / 3.4)), 1.15 if long > 2.4 else .8
    floors = max(1, int((w["low"] + .35) / FLOOR))
    places = [long * (k + .5) / n for k in range(n)]
    for f in range(floors):
        sill, head = .95 + FLOOR * f, min(2.3 + FLOOR * f, w["low"] - .25)
        if head - sill > .55:
            b += lit(line, [(s, wide, round(sill, 2), round(head, 2), 2) for s in places], frame)
    low = floors * FLOOR
    if w["high"] - w["low"] > 1.5 and w["high"] - low > 2.0:
        s = min(max(along(w["top_at"]), .8), long - .8)
        sill = max(low + .75, w["low"] - .6)
        if sill + 1.75 < w["high"]:
            b += lit(line, [(s, .85, round(sill, 2), round(sill + 1.05, 2), 1)], frame)
    return b


SKEW = "bdot-1fdcc428-9c17-24ad-e053-ca2ba8c0e5de"


def skew(skin, roof):
    """The wing of Studzieniczna 6A stands askew to its house: a hipped part, a low flat one behind it and a link, each turned by some thirty degrees."""
    head, tail = [(2.0, .0), (7.6, 3.45), (5.6, 6.7), (0, 3.25)], [(3.8, 10.1), (7.6, 12.4), (4.95, 16.75), (.6, 14.1)]
    link = [(4.0, 5.7), (5.75, 6.8), (4.5, 10.5), (2.4, 9.2)]
    wide = lambda ring, by: [(round(x + (x - sum(q[0] for q in ring) / 4) * by, 3), round(y + (y - sum(q[1] for q in ring) / 4) * by, 3)) for x, y in ring]  # noqa: E731
    b = [prism(head, LOW, 4.9, skin), tent(wide(head, .12), [(2.6, 2.4), (5.0, 4.0)], 4.75, 7.4, roof), prism(tail, LOW, 4.7, skin), tent(wide(tail, .1), [(2.9, 12.6), (4.9, 13.9)], 4.6, 5.9, roof), prism(link, LOW, 6.3, skin), prism(wide(link, .05), 6.3, 6.45, roof)]
    b += lit((head[0], head[1]), [(1.7, 1.2, 1.0, 2.4, 2), (4.8, 1.2, 1.0, 2.4, 2)], WHITE) + lit((head[1], head[2]), [(1.9, 1.2, 1.0, 2.4, 2)], WHITE)
    return b + lit((tail[0], tail[1]), [(3.0, 1.2, 1.0, 2.4, 2)], WHITE) + lit((tail[1], tail[2]), [(2.6, 2.2, .9, 2.4, 3)], WHITE) + lit((tail[2], tail[3]), [(2.5, 1.4, 1.0, 2.4, 2)], WHITE)


def shell(r, skin, roof, over, pattern=None):
    """The walls and the roof of every rectangle; a roof runs out over free walls only."""
    b, kw = [], dict(pattern=pattern) if pattern else {}
    if r["id"] == SKEW:
        return skew(skin, roof)
    if hip := r.get("hip"):                                                  # one hipped roof over the whole part
        w, d, eave, high, run = r["w"], r["d"], *hip
        ends = [(w / 2, run), (w / 2, d - run)] if d > w else [(run, d / 2), (w - run, d / 2)]
        return [slab(0, w, 0, d, LOW, eave, skin, **kw), tent([(-over, -over), (w + over, -over), (w + over, d + over), (-over, d + over)], ends, round(eave - .2, 2), high, roof)]
    free = lambda side, c, lo, hi: any(w["side"] == side and abs(w["at"] - c) < .06 and min(w["span"][1], hi) - max(w["span"][0], lo) > .6 * (hi - lo) for w in r["walls"])  # noqa: E731
    if plan := r.get("plan"):                                                # a flat roof over a plan of any shape
        for k, part in enumerate(constrained_delaunay_triangles(Polygon(plan)).geoms):
            ring = [[round(x, 3), round(y, 3)] for x, y in part.exterior.coords[:3]]
            b += [prism(ring, LOW, r["top"], skin, **kw), prism(ring, r["top"], r["top"] + .15, roof)]
        return b
    for k, p in enumerate(r["pieces"]):
        t0, t1, d0, d1 = p["rect"]
        y0, y1 = p["y"]
        out = [over if free(side, c, lo, hi) else 0.0 for side, c, lo, hi in (("left", t0, d0, d1), ("right", t1, d0, d1), ("front", d0, t0, t1), ("back", d1, t0, t1))]
        if p["fall"] == "d":
            b.append(across(t0, t1, [(d0, LOW), (d1, LOW), (d1, y1), (d0, y0)], skin, **kw))
        else:
            b.append(body([(t0, LOW), (t1, LOW), (t1, y1), (t0, y0)], d0, d1, skin, **kw))
        if abs(y1 - y0) < .02:
            o = [min(v, .12) for v in out]
            b.append(slab(t0 - o[0], t1 + o[1], d0 - o[2], d1 + o[3], y0 + .01, y0 + .22 + .003 * (k % 7), roof))
            continue
        fall = (y1 - y0) / ((d1 - d0) if p["fall"] == "d" else (t1 - t0))
        if p["fall"] == "d":
            b += slope(t0 - out[0], t1 + out[1], d0 - out[2], d1 + out[3], y0 - fall * out[2], y1 + fall * out[3], roof, over=(0, 0), thick=.12)
        else:
            b += slope(t0 - out[0], t1 + out[1], d0 - out[2], d1 + out[3], y0 - fall * out[0], y1 + fall * out[1], roof, axis="t", over=(0, 0), thick=.12)
    return b


def wing(street, way, name):
    r = WINGS[way]
    where, date, what, options, draw = SEEN.get(way, (None, None, None, {}, None))
    c = dict(r["colors"], **{k: v for k, v in options.items() if k in r["colors"]})
    b = shell(r, c["wall"], c["roof"], options.get("over", .35), options.get("pattern", r.get("pattern")))
    if options.get("base", .35):
        b += foot([line_of(w)[0] for w in r["walls"] if w["span"][1] - w["span"][0] > 1.2], options.get("base", .35), c["plinth"], .02)
    bare = options.get("bare", ())
    for w in r["walls"]:
        if bare != "all" and w["side"] not in bare:
            b += windows(r, w, c["frame"], options.get("style"))
    if draw:
        b += draw(r, r["w"], r["d"])
    put = writer(street, where or "the survey", date or "2024-09")
    put(way, f"{name}, {options.get('part', 'dalsza część')}",
        f"the part of the house that the map leaves out: outline of the land register, eaves and ridge of the survey of May 2025, colours of the rest of the house. {(what or 'No street shows it well')}. "
        f"The windows{' that no picture shows' if what else ''} are a guess after the rest of the house.",
        r["anchor"], r["w"], r["d"], colors(c["wall"], c["roof"], c["frame"], c["plinth"]), b, cap=[r["pieces"][0]["rect"][0] + .3, r["pieces"][0]["rect"][0] + .6, r["pieces"][0]["rect"][2] + .3, r["pieces"][0]["rect"][2] + .6],
        seen="what is named above" if what else "nothing from close by")


# ---- what the pictures show

@seen("bdot-1fdcc428-ccee-24ad-e053-ca2ba8c0e5de", "ulica Młyńska", "2024-09", "From the car park at Młyńska: a grey lower storey with a white garage door, a yellow upper one with a brown window and two broad blue ones, over it a dark steep roof rim", part="tył", bare=("front",), wall="#d5c78c", frame="#5d4438")
def apteka(r, w, d):
    F = ((0, 0), (w, 0))
    return [on(F, 0, w, -.3, 4.1, "#8c9198", out=.04)] + lit(F, [(2.4, 1.1, 5.0, 6.6, 1), (5.5, 1.35, 5.0, 6.6, 2), (8.1, 1.35, 5.0, 6.6, 2)], "#5d4438", out=.05) + leaf(F, 1.9, 2.4, .05, 2.4, "#d9dad8", "#6f7378") + lit(F, [(5.2, .7, 1.4, 2.5, 1)], "#5d4438", out=.07) + \
        [body([(-.15, 7.55), (w + .15, 7.55), (w - .1, 9.3), (.1, 9.3)], -.2, 9.6, "#3b4048")]


@seen("bdot-e34dbaa6-57a8-4b2d-a7b6-fcf769abc191", "ulica Hoża", "2024-09", "Seen from Hoża over the fences: three white gables in a row without any opening under dark roofs", part="biały pawilon od podwórza", bare=("front",), wall="#f4f4f1", roof="#4a4543", frame=DARK, base=0, over=.12, pattern=None)
def senior(r, w, d):
    return []


@seen("bdot-1fdcc428-d18c-24ad-e053-ca2ba8c0e5de", "ulica Śluzowa", "2012-07", "Over the hedge: a yellow house of two storeys under a brown eave, with a broad and a narrow white window in the upper floor", part="żółta część", bare=("front",), wall="#d1bf92", roof="#5a4a42", frame=WHITE)
def sluzowa(r, w, d):
    F = ((0, 0), (w, 0))
    return lit(F, [(w * .3, 1.7, 4.0, 5.3, 2), (w * .58, .9, 4.0, 5.3, 1), (w * .3, 1.7, 1.0, 2.4, 2), (w * .58, .9, 1.0, 2.4, 1)], WHITE)


@seen("bdot-1fdcc428-5d86-24ad-e053-ca2ba8c0e5de", "ulica Portowa", "2024-09", "From Portowa: yellow walls under a brown rim that bend round the corner with one narrow window above another; the flat wall on the left has none and ivy climbs over half of it", part="skrzydło od Portowej", bare="all", wall="#d6c07c", roof="#5a3a34", frame=WHITE, base=0)
def hotel(r, w, d):
    b, plan = [], r["plan"]
    for p, q in zip(plan, plan[1:] + plan[:1]):                              # the plan runs along the street from left to right
        line, long = (tuple(p), tuple(q)), ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** .5
        if q[0] < p[0] or min(p[1], q[1]) > 4.6:
            continue
        b += [on(line, 0, long, r["top"] - .95, r["top"], "#5a3a34", out=.04), on(line, 0, long, -.1, .5, "#8a7a5c", out=.03)]
        if long > 5.5:                                                       # the flat wall is blank, ivy climbs on it from the inner corner
            b += [face(line, [(1.6, .3), (long - .1, .3), (long - .1, 8.4), (3.6, 6.6), (2.0, 4.6)], "#4a6338", out=.09), face(line, [(2.6, .5), (long - .3, .5), (long - .3, 6.2), (3.4, 4.9)], "#5a7642", out=.13)]
        elif long > 1.2:
            b += lit(line, [(long / 2, round(min(1.15, long * .62), 2), y, y + 1.55, 1) for y in (1.3, 4.1, 6.9)], WHITE)
    return b


@seen("bdot-fa96744f-d5f8-11e8-952b-f01faf546c5e", "ulica Przemysłowa", "2024-09", "The great gable towards the car park: a pale frame along the roof, a deep open porch on the left, a white wall beside it, and on the right dark upright laths over glass with a door framed in lime green; signs left out", part="szczyt od parkingu",
      bare="all", wall="#d9dad9", roof="#7d8084", over=.1, base=0)
def market(r, w, d):
    F = ((0, 0), (w, 0))
    peak = max(max(p["y"]) for p in r["pieces"])
    mid = next(p["rect"][1] if p["y"][1] > p["y"][0] else p["rect"][0] for p in r["pieces"] if max(p["y"]) == peak)
    low = r["pieces"][-1]["y"][1]
    fall = (peak - low) / (w - mid)
    first, rise = r["pieces"][0], .57
    reach = 5.4                                                                 # the roof comes down on the left over an open porch
    b = [slab(-reach, -reach + .45, 0, d, LOW, round(first["y"][0] - rise * (reach - .45), 2), "#d9dad9")]
    b += slope(-reach, first["rect"][0], -.1, d, round(first["y"][0] - rise * reach, 2), first["y"][0], "#7d8084", axis="t", over=(0, 0), thick=.35)
    b += [on(F, mid + .3 + .3 * k, mid + .5 + .3 * k, 3.3, round(max(3.5, peak - fall * (.5 + .3 * k) - .9), 2), "#33363c", out=.08) for k in range(int((w - mid - 1.6) / .3))]
    b += [face(F, [(mid + .2, 3.2), (w - 1.0, 3.2), (w - 1.0, round(peak - fall * (w - 1.0 - mid) - .75, 2)), (mid + .2, round(peak - .95, 2))], "#4a4d54", out=.03)]
    b += lit(F, [(mid + 2.4, 4.0, .15, 3.0, 4), (w - 1.6, 1.2, .15, 3.0, 1)], "#33363c") + [on(F, w - 5.4, w - 2.4, 0, 3.15, "#b5c93a", out=.12), on(F, w - 5.0, w - 2.8, 0, 2.75, "#4a555b", out=.14), on(F, w - 3.93, w - 3.87, 0, 2.75, "#33363c", out=.16)]
    return b


@seen("bdot-1fdcc428-c96c-24ad-e053-ca2ba8c0e5de", "ulica Pensjonatowa", "2024-08", "A pale wing under a dark tiled hipped roof with a broad brown garage door towards the street", part="skrzydło z garażem", bare=("front",), wall="#e0dac8", roof="#4a4442")
def pensjonatowa(r, w, d):
    return garage(((0, 0), (w, 0)), w / 2, 4.9, 2.35, "#5a3630", "#4a2b26")


@seen("bdot-1fdcc428-c71b-24ad-e053-ca2ba8c0e5de", "ulica Złota", "2023-10", "The newer half: white with level grey bands, brown windows, a brown door above steps", part="nowsza połowa", bare=("front",), wall="#e9e9e8", frame="#6d4030")
def borki2(r, w, d):
    F = ((0, 0), (w, 0))
    b = [on(F, 0, w, y, y + .22, "#c3c5c6", out=.02) for y in (3.3, 4.0, 6.2, 7.0)] + lit(F, [(1.7, 1.25, 5.3, 6.75, 2), (4.7, 1.1, 5.3, 6.75, 2), (1.5, 1.25, 2.4, 3.8, 2), (1.0, 1.2, .3, .95, 1)], "#6d4030")
    b += leaf(F, 3.9, .95, 1.3, 3.3, "#9a5f40", "#6d4030", ((.35, .65, .15, .85),)) + [on(F, 4.9, w - .05, .4, 3.4, "#6f7174", out=.03), on(F, 5.05, 5.8, .9, 2.9, "#5a3a2e", out=.05)]
    return b + [slab(3.1, 4.9, -.9 - .3 * (k + 1), -.9 - .3 * k, LOW, 1.25 - .22 * (k + 1), "#a5a198") for k in range(5)] + [slab(3.1, 4.9, -.9, 0, LOW, 1.25, "#a5a198")]


@seen("bdot-ba4dd403-8087-47e8-b471-d41308bc3fd8", "ulica Jeziorna", "2024-08", "The cross wing in brown level boards under green sheet, a small window in its gable", part="skrzydło od wejścia", roof="#5f8a63")
def jeziorna(r, w, d):
    return []


@seen("bdot-1fdcc428-c51e-24ad-e053-ca2ba8c0e5de", "ulica Nadrzeczna", "2024-08", "A low white part under an orange-red roof with one white window", part="niska część", roof="#a85a3c", wall="#ecebe6")
def nadrzeczna122(r, w, d):
    return []


@seen("bdot-1fdcc428-ac19-24ad-e053-ca2ba8c0e5de", "ulica Tadeusza Kościuszki", "2024-08", "A tower clad in red-brown level boards with two low strips of windows on every floor, between two brightly painted porches", part="wieża od Kościuszki", bare=("front",), wall="#6f3f38", roof="#5a5250", frame=WHITE,
      pattern="timber", base=.3, over=.08)
def przedszkole2(r, w, d):
    F, b = ((0, 0), (w, 0)), []
    b += lit(F, [(s, 1.95, y, y + .85, 3) for s in (1.9, 4.85) for y in (3.1, 6.0, 8.8)], WHITE)
    for t0, t1, c in ((-3.0, -.2, "#d9b54a"), (w + .2, w + 3.0, "#d9b54a")):
        b += [slab(t0, t1, .3, 2.6, 2.9, 3.2, c), slab(t0 if t0 < 0 else t1 - .5, (t0 + .5) if t0 < 0 else t1, .3, .8, 0, 2.95, c)]
    return b


@seen("bdot-1fdcc428-adf9-24ad-e053-ca2ba8c0e5de", "ulica Wierzbna", "2024-09", "A low grey part behind a board fence under one slope of brown sheet, one white window", part="niska część", wall="#8d8f92", roof="#5a4640", frame=WHITE)
def wierzbna(r, w, d):
    return []


@seen("bdot-1fdcc428-c10c-24ad-e053-ca2ba8c0e5de", "ulica Nowomiejska", "2024-09", "A shop built before the house: red-brown brick tiles, two broad shop windows with white glazed doors, a brown rim, a terrace with steps and dark rails", part="sklep od ulicy", bare=("front",), wall="#8a4e42", roof="#5a4038", frame=WHITE,
      pattern="brick")
def nowomiejska18(r, w, d):
    F = ((0, 0), (w, 0))
    b = lit(F, [(1.75, 2.2, 1.5, 3.4, 2), (7.2, 2.2, 1.5, 3.4, 2)], WHITE) + leaf(F, 3.4, .95, 1.0, 3.35, WHITE, WHITE, ((.12, .88, .1, .95),)) + leaf(F, 5.5, .95, 1.0, 3.35, WHITE, WHITE, ((.12, .88, .1, .95),))
    b += [slab(0, w, -1.3, 0, LOW, .95, "#8d8a84", top="#a35a48")] + [slab(2.6, 6.3, -1.3 - .32 * (k + 1), -1.3 - .32 * k, LOW, .95 - .19 * (k + 1), "#a35a48") for k in range(4)] + [slab(-.2, w + .2, -.42, -.3, 3.55, 3.95, "#5a4038")]
    for a, z in ((0, 2.5), (6.4, w)):
        b += [slab(a, z, -1.3, -1.25, y, y + .06, "#3d322e") for y in (1.35, 1.6, 1.85)] + [slab(q, q + .07, -1.32, -1.25, .95, 1.9, "#3d322e") for q in (a, z - .07)]
    return b


@seen("bdot-1fdcc428-cd35-24ad-e053-ca2ba8c0e5de", "ulica Wojska Polskiego", "2024-09", "The long pale side towards the car park runs on without an opening but for one brown window under the eave, below the same graphite roof", part="tył", bare="all", frame="#6d4438")
def wojska37(r, w, d):
    q = max(r["walls"], key=lambda q: q["span"][1] - q["span"][0])
    line, long = line_of(q)[0], q["span"][1] - q["span"][0]
    return lit(line, [(long * .45, 1.2, 5.1, 6.5, 2)], "#6d4438")


@seen("bdot-1fdcc428-d25a-24ad-e053-ca2ba8c0e5de", "ulica Ludwika Waryńskiego", "2024-09", "A low part under a red tiled slope that leans on the house, half hidden by a hedge", part="niska część", roof="#96403a")
def warynskiego(r, w, d):
    return []


@seen("bdot-1fdcc428-c660-24ad-e053-ca2ba8c0e5de", "ulica Cicha", "2024-08", "A low flat-roofed garage at the side of the house, a dark grey door of two leaves", part="garaż", bare=("front",), wall="#cdccc7", roof="#5a5e63")
def cicha_garaz(r, w, d):
    return leaf(((0, 0), (w, 0)), w * .42, 2.6, .05, 2.15, "#363b47", "#5a5e63") + [slab(-.15, w + .15, -.18, -.1, 2.3, 2.62, "#4d5157")]


@seen("bdot-6a90185a-e036-41ae-9ff7-69563e56cec0-2", "ulica Tytoniowa", "2022-07", "The low wall beside the entrance carries a great painting: the town seen from the air, a river between dark woods under a blue sky with white clouds. Drawn in large shapes only, its lettering left out", part="skrzydło z malowidłem",
      bare=("front",), wall="#9fcbb8", roof="#7d8688", frame="#7d8a92")
def biurowiec(r, w, d):
    b = []
    for q in (q for q in r["walls"] if q["side"] == "front"):
        line, long, top = line_of(q)[0], q["span"][1] - q["span"][0], q["low"] - .1
        if top > 7:
            b += lit(line, [(long * (k + .5) / 2, 1.7, y, y + 1.4, 3) for k in range(2) for y in (1.2, 3.8, 6.2)], "#7d8a92", case="#8f9aa0", wide=.25)
            continue
        b += [on(line, 0, long, 0, top, "#4b86c2", out=.03, near=.015), face(line, [(0, .1), (long, .1), (long, 3.6), (long * .55, 3.3), (0, 3.4)], "#3f5b3c", out=.045, near=.02), on(line, 0, long, 3.35, 3.6, "#8fb0cc", out=.04, near=.02)]
        b += [face(line, [(long * .1, .2), (long * .3, .2), (long * .42, 1.5), (long * .3, 1.5)], "#8fb8d8", out=.06, near=.02), face(line, [(long * .3, 1.5), (long * .42, 1.5), (long * .5, 3.2), (long * .46, 3.2)], "#8fb8d8", out=.06, near=.02)]
        b += [face(line, [(a, y), (a + .7, y), (a + .8, y + .3), (a + .1, y + .35)], c, out=.06, near=.02) for a, y, c in ((long * .6, 1.1, "#b0564a"), (long * .72, 1.6, "#c4685a"), (long * .82, .9, "#d9d2c4"), (long * .66, 2.2, "#b0564a"), (long * .9, 1.9, "#d9d2c4"))]
        b += [face(line, [(a, y), (a + 1.5, y - .05), (a + 1.7, y + .3), (a + .4, y + .4)], "#e8edf2", out=.05, near=.02) for a, y in ((long * .12, 4.2), (long * .48, 4.4), (long * .76, 4.1))]
    return b


@seen("bdot-1fdcc428-c899-24ad-e053-ca2ba8c0e5de", "parking przy ulicy Wojska Polskiego", "2013-05", "The side towards the car park: white panels between grey pillars without a window, one blue door, a dark rim under the edge of the roof", part="zaplecze", bare="all", wall="#e6e6e4", roof="#6d6a68", base=.35, over=.2, pattern=None)
def zaplecze(r, w, d):
    b = []
    for q in r["walls"]:
        line, long = line_of(q)[0], q["span"][1] - q["span"][0]
        n = max(1, round(long / 4.2))
        b += [on(line, max(0, long * k / n - .2), min(long, long * k / n + .2), 0, q["low"] - .1, "#a7a8a8", out=.1) for k in range(n + 1)] + [on(line, 0, long, q["low"] - .35, q["low"], "#5d5f60", out=.13)]
        if long > 12:
            b += [on(line, long * .74 - .55, long * .74 + .55, .05, 2.15, "#2f5fa8", out=.05)]
    return b


@seen("bdot-1fdcc428-d79f-24ad-e053-ca2ba8c0e5de", "ulica Nowomiejska", "2024-08", "The right end of the timber twin rises to two storeys: brown level boards, a window with a glazed balcony door above it, the balcony with a pale steel rail; its end wall towards the drive is plain white", part="wyższy koniec", bare="all", wall="#a5562c", roof="#7a5244", pattern="timber")
def nowomiejska62(r, w, d):
    b, end = [], next(q for q in r["walls"] if q["side"] == "front")
    for q in (q for q in r["walls"] if q["side"] == "left" and q["span"][0] < 1):
        line, long = line_of(q)[0], q["span"][1] - q["span"][0]
        b += lit(line, [(long / 2, 1.5, 1.0, 2.5, 2)], "#6a4634") + leaf(line, long / 2, 1.5, 3.55, 5.3, "#6a4634", "#4a3a34", ((.08, .46, .08, .94), (.54, .92, .08, .94))) + railing_of(line, long / 2 - 1.35, long / 2 + 1.35, 3.5, 1.0, "#c3c6c9")
    return b + [on(line_of(end)[0], 0, end["span"][1] - end["span"][0], -.2, end["low"] - .05, "#eeeeea", out=.05)]


@seen("bdot-1fdcc428-cb89-24ad-e053-ca2ba8c0e5de", "ulica Wojska Polskiego", "2026-05", "The narrow front: a glazed corner over three floors in dark brown frames on the left half, the right half plain salmon plaster, two sloping panes in the gable; a white rail on the steps", part="front", bare=("front", "left"), wall="#e6c4a6", frame="#2a2c2e")
def biurowiec69(r, w, d):
    F, L, dark = ((0, 0), (w, 0)), ((0, d), (0, 0)), "#3a2f2c"
    b = [on(F, .05, 4.1, .9, 8.4, dark, out=.05), on(L, d - 3.0, d - .02, .9, 8.4, dark, out=.05)]
    b += [on(F, .18 + .98 * k, 1.06 + .98 * k, y, y + 1.38, "#4a565c", out=.07) for k in range(4) for y in (1.0, 2.48, 3.96, 5.44, 6.92)] + [on(L, d - 2.9 + .98 * k, d - 2.02 + .98 * k, y, y + 1.38, "#4a565c", out=.07) for k in range(3) for y in (1.0, 2.48, 3.96, 5.44, 6.92)]
    return b + [face(F, [(1.6, 9.2), (6.3, 9.2), (3.95, 10.7)], dark, out=.05), face(F, [(2.1, 9.3), (3.85, 9.3), (3.85, 10.4)], "#4a565c", out=.07), face(F, [(4.05, 9.3), (5.8, 9.3), (4.05, 10.4)], "#4a565c", out=.07), slab(.2, 3.2, -1.6, 0, LOW, .5, "#a9a59c")]


@seen("bdot-1fdcc428-649d-24ad-e053-ca2ba8c0e5de", "ulica Tytoniowa", "2024-08", "A red-brown tower before the pale house, with one tall glazed strip in bright green frames over both floors; its lettering left out", part="wieża z zieloną szybą", bare="all", wall="#6f3d36", roof="#6a6866", base=.2, over=.05)
def wieza_zielona(r, w, d):
    F, green = ((0, 0), (w, 0)), "#6aa84f"
    b = [slab(0, w, 0, d, 7.7, 8.6, "#6f3d36"), on(F, 2.35, 5.15, .1, 7.0, "#3a4440", out=.04)] + [on(F, s, s + .16, .1, 7.0, green, out=.08) for s in (2.35, 3.4, 4.99)] + [on(F, 2.35, 5.15, y, y + .16, green, out=.08) for y in (.1, 2.2, 2.75, 6.84)]
    return b


@seen("bdot-1fdcc428-649d-24ad-e053-ca2ba8c0e5de-2", "ulica Tytoniowa", "2024-08", "The other red-brown tower, with a yellow sun of flat rays and a strip of glass in blue frames", part="wieża ze słońcem", bare="all", wall="#6f3d36", roof="#6a6866", base=.2, over=.05)
def wieza_slonce(r, w, d):
    F, blue, sun = ((0, 0), (w, 0)), "#3f6fb0", "#e0b040"
    b = [slab(0, w, 0, d, 7.7, 8.6, "#6f3d36"), on(F, 2.5, 3.6, .1, 7.0, "#3a4440", out=.04)] + [on(F, s, s + .12, .1, 7.0, blue, out=.08) for s in (2.5, 3.48)] + [on(F, 2.5, 3.6, y, y + .14, blue, out=.08) for y in (.1, 2.4, 4.6, 6.86)]
    return b + [face(F, [(1.0 + .45 * cos(pi * k / 5), 6.0 + .45 * sin(pi * k / 5)) for k in range(10)], sun, out=.05)] + [face(F, [(1.0 + .6 * cos(a) - .05 * sin(a), 6.0 + .6 * sin(a) + .05 * cos(a)), (1.0 + .6 * cos(a) + .05 * sin(a), 6.0 + .6 * sin(a) - .05 * cos(a)), (1.0 + .95 * cos(a), 6.0 + .95 * sin(a))], sun, out=.05) for a in (2 * pi * k / 8 for k in range(8))]


@seen("978800777", "ulica Pensjonatowa", "2024-08", "The other garage wing, on the left: pale under a dark tiled roof, with a brown door towards the street", part="lewe skrzydło z garażem", bare=("front",), wall="#e0dac8", roof="#4a4442")
def pensjonatowa_left(r, w, d):
    return garage(((0, 0), (w, 0)), w / 2, 4.3, 2.3, "#5a3630", "#4a2b26")


@seen("bdot-1fdcc428-cdf0-24ad-e053-ca2ba8c0e5de", "ulica Wypusty", "2024-08", "The showroom before the workshop: on the left three fifths pale grey panels in level bands with a row of dark windows of different widths over a glazed ground floor between columns, on the right a beige wall with one tall window in a grey strip, a low shop window and a grey panel; the lettering is left out",
      part="front", bare=("front",), wall="#d6cdb5", roof="#6a6d70", frame="#3a3f45", over=.08, base=0)
def salon(r, w, d):
    F, pale, line_, dark = ((0, 0), (w, 0)), "#cbc7bd", "#9d9a92", "#3a3f45"
    b = [slab(0, 13.2, -.5, .05, 2.75, 7.95, pale), slab(-.05, 13.25, -.55, .05, 7.95, 8.1, "#5a5c5e")] + [on(F, 0, 13.2, y, y + .04, line_, out=.51, near=.5) for y in (3.3, 3.95, 6.15, 6.75, 7.35)]
    b += lit(((0, -.5), (w, -.5)), [(1.6, 1.45, 4.2, 5.95, 1), (4.85, 3.1, 4.2, 5.95, 2), (8.8, 3.0, 4.2, 5.95, 3), (11.65, 1.3, 4.2, 5.95, 1)], dark, out=.03) + [on(F, .3, 13.0, .15, 2.7, dark, out=.03)]
    b += [on(F, a + .12, z - .12, .3, 2.55, "#56636b", out=.05) for a, z in ((1.0, 2.3), (3.1, 6.4), (7.2, 9.7), (10.8, 12.0))] + [slab(t, t + .6, -.5, .02, -.3, 2.75, pale) for t in (.1, 2.4, 6.5, 9.9, 12.4)]
    b += [on(F, 15.4, 16.9, 2.7, 8.3, "#8f918f", out=.03), on(F, 19.9, 22.0, 1.05, 2.6, "#8f918f", out=.03), on(F, 13.2, w, 8.1, 8.75, "#8f918f", out=.02)]
    return b + lit(F, [(16.15, 1.35, 3.7, 5.7, 1), (17.6, 4.3, 1.0, 2.5, 4)], dark, out=.05)


plain("bdot-6a90185a-e036-41ae-9ff7-69563e56cec0", wall="#9fcbb8", roof="#7d8688", frame="#7d8a92")
plain("bdot-1fdcc428-6292-24ad-e053-ca2ba8c0e5de", style="hall")
plain("bdot-1fdcc428-9c17-24ad-e053-ca2ba8c0e5de", bare="all", base=0)
plain("bdot-1fdcc428-c435-24ad-e053-ca2ba8c0e5de", part="tył", wall="#d5d3cd", roof="#a3a4a3", frame="#3a3d40", over=.1)
plain("bdot-b818673d-9546-4227-baef-ecc9b3a4a48e", "bdot-1fdcc428-5ed9-24ad-e053-ca2ba8c0e5de", "bdot-1fdcc428-c84b-24ad-e053-ca2ba8c0e5de", "bdot-1fdcc428-afa8-24ad-e053-ca2ba8c0e5de", base=.1)


def entries(h):
    out = []
    street = streets(out, DATES)
    for way in sorted(WINGS):
        wing(street, way, WINGS[way]["name"])
    for e in unlined(out):
        way = e["target"].removeprefix("building-osm-way-")
        e["target"] = f"building-osm-way-{way}" if way.isdigit() else f"building-{way}"
        e["params"]["blocks"] = settle(clear(e["params"]["blocks"], e["params"]["colors"]))
        if way not in SEEN or not SEEN[way][0]:                             # measured only
            e["sources"] = [s for s in e["sources"] if "Street View" not in s["name"]]
            e["evidence"] = e["evidence"].replace("Street front read off Street View: ", "").split(" Seen: ")[0]
    return out


DATES = {way: (1960, 2024, "part of a house that the map leaves out; judged by the house it belongs to") for way in WINGS}


def dates():
    return _dates(DATES)
