"""Round 67: the rest of the roofs that did not fit the surface model of 13 May 2025, today's view.

`MOVED`: houses whose outline was moved or drawn anew (outlines-seen.json); what stands in the street frame goes along: metres along the front and into the plot, for the front and for what lies behind it.
`ROOFS`: roofs of several ridges, parts and rules as in rysunki66: what Street View gave a front goes over to the new roof, and where the two disagree the front decides.
`edit` holds the houses where only a piece was wrong.
"""
import json
from copy import deepcopy
from pathlib import Path

from rysunki63 import _kit
from rysunki65 import ridged, slopes
from rysunki66 import _lifted, _moved, _roofed, box, skylights

OLD_VIEW = ("245162694", "439594922")      # drawn there in an older form
EARLIER = Path(__file__).resolve().parent.parent / "heritage/before-67.json"
EDITS = {}


def edit(way, why):
    def add(f):
        EDITS[way] = f, why
        return f
    return add


ASIDE = "the outline stood beside the walls"
MOVED = {      # way: (along, into the plot) for the blocks, bays and doors
    "244948048": (1.9, 0), "439567164": (-2.0, 0), "250091696": (-.1, 0), "440042679": (.3, 0),
}
ONLY_MOVED = {  # way: where the house stands in truth; the model itself stays
    "247401211": "1.4 m to the north-west", "247017963": "1 m to the north", "247406555": "half a metre to the west", "247406575": "0.7 m to the south-west",
    "250087449": "1.8 m to the south-west", "440236615": "1.3 m to the south-west", "440049707": "1.6 m to the south",
    "440236310": "1.1 m to the west", "440042649": "1.1 m to the east", "440049904": "1.3 m to the north-west", "896795288": "0.8 m to the south",
    "247160646": "1.9 m to the east", "1085382102": "1.1 m to the north", "896795286": "1.2 m to the south", "440050157": "half a metre to the north", "440050025": "0.9 m to the west",
}
ON_FRONT = lambda b: b.get("shape") == "panel" and -.3 < b["rect_m"][2] and b["rect_m"][3] < .05  # noqa: E731
ROOFS = {
    "244948048": dict(why="a flat roof, and the front 1.2 m too near to the street; the house is 1.9 m longer and has a low gable roof", lift=(-.53, 12.23), base=11.7, parts=[("d", 0, 19.1, 0, 3.95, 8, 11.72, 12.65, 11.72, None, None)], over=.25),
    "440050233": dict(why="one hipped roof with its ridge across; the ridge runs into the plot, with a cross roof to the street and a flat shelf on the west side", base=4.6, parts=[
        ("d", 5.5, 11.6, 5.1, 8.2, 12, 7.6, 12.2, 7.6, (7.8, 5.0), None), ("d", 19.5, 25.3, 5.1, 8.2, 12, 7.6, 12.2, 7.6, None, (7.8, 5.0)),
        ("t", 7, 41.9, 12.4, 15.6, 24.9, 11.3, 14.15, 4.7, (11.2, 3.6), None),
        ("s", "t", 9.4, 33.8, 7.4, 12.6, 10.85, 11.25),
        ("s", "t", 9.4, 33.8, 6.2, 7.4, 7.6, 7.8),
        ("s", "t", 33.8, 41.9, 6.0, 15.6, 4.9, 14.0),
        ("s", "t", 33.95, 41.9, 0, 6.3, 6.25, 4.75),
        ("d", 15.6, 24.9, 17.4, 20.6, 23.8, 8.2, 11.25, 8.2, None, (7.8, 3.6)),
        ("d", 15.6, 24.9, 29.4, 32.6, 35.8, 8.2, 11.25, 8.2, None, (7.8, 3.6))],
        keep=lambda b: b["rect_m"][0] > 9 and b["rect_m"][1] < 21.8 and b["rect_m"][3] < 9.8 or 4.6 < b["from_m"] < 4.75 and b["to_m"] < 6.1,
        gables=(), dress=lambda o, k: (skylights(o, [(8.9, 9.7), (21.6, 22.4)], 5.9, 6.9, (5.1, 7.6, 1.48)), corner(o))),
    "246273169": dict(why="the house stands 3 m further back; the tall gable runs 12 m deep and the lower wing lies across beside it", parts=[
        ("t", 0, 11.8, 3.9, 7.75, 11.6, 4.7, 7.85, 4.7, None, None), ("d", 0, 7.75, 1.6, 6.7, 11.8, 4.35, 7.5, 4.2, None, None)], gables=("left", "back"), keep=ON_FRONT, drop=lambda b: box(b, 4.1, 6.8, .4, 9, 3.5, 7.1)),
    "250091696": dict(why="the gable stood 1.2 m aside, and the gable on the left and the side wing had no ridges of their own", base=3.0, keep=ON_FRONT, parts=[
        ("t", 0, 8.7, 0, 4.9, 7.7, 3.1, 6.5, 4.2, None, None), ("d", 0, 4.9, 0, 1.9, 4.0, 3.9, 6.1, 3.2, None, None), ("d", 4.9, 12.4, 3.0, 8.4, 10.3, 3.4, 5.15, 4.0, None, None)]),
    "250100615": dict(why="the gable to the street stood 1 m too high and the rear wing was a flat box wider than the house", parts=[
        ("d", 0, 7.6, 0, 6.3, 12.5, 6.45, 12.45, 7.3), ("t", 0, 5.5, 2.9, 5.2, 7.6, 8.7, 10.85, 8.8, None, None), ("s", "d", 3.6, 7.6, 8.4, 13, 10.9, 8.45)], over=.1, gables=("back",),
        drop=lambda b: box(b, 3.5, 7.7, 7.9, 13.3, 6, 11), windows=[("front", 0, [(5.24, .6, 9.3, 10.0, 1)])], dress=lambda o, k: (
            o.block(3.6, 7.6, 13.0, 16.6, 0, 4.1, "#cd906b"), ridged(o, 13.0, 16.6, [(3.6, 4.15), (5.6, 6.0), (7.6, 4.3)], 4.1, "#cd906b", "#6b4a42", over=.25, axis="t"))),
    "247161231": dict(why="one gable roof with a raised box for the loggia; the left part of the front slope is flatter and covers the loggia", base=6.85, parts=[
        ("d", 0, 7.85, 0, 7.0, 11.7, 6.9, 11.75, 8.0, None, None), ("s", "d", 0, 4.5, 1.0, 6.7, 8.75, 11.7)], gables=("left", "right", "back"),
        carry=[(lambda b: box(b, .3, 4.3, .3, 1.01, 8.6, 10.4), 0, 0, -1.75)], drop=lambda b: box(b, -.2, 4.8, .5, 4.3, 7.8, 11.4) and b["rect_m"][3] > 1.1 or b.get("shape") == "gable",
        dress=lambda o, k: o.block(.2, 4.4, 1.0, 2.2, 6.6, 8.7, "#efede6")),
    "246134064": dict(why="a full hip where the ends are clipped halfway, and no dormers on the south side", parts=[
        ("t", 0, 23.7, 0, 6.6, 12.6, 8.6, 13.25, 8.6, (10.4, 2.5), (10.2, 2.6)), ("d", 6.6, 18.6, 6, 11.7, 17.7, 8.5, 13.3, 8.4, None, (10.0, 2.2)),
        *[("d", .5, 5, d - 1.6, d, d + 1.6, 9.9, 11.4, 9.9, None, None) for d in (2.7, 8.7, 14.7, 20.7)]], over=.4, dress=lambda o, k: skylights(o, [(11.5 + i, 12.4 + i) for i in range(6)], 7.0, 9.4, (6, 8.5, .842), "#26303c")),
    "440236918": dict(why="the front right corner lies under a lean-to of its own", base=2.75, parts=[("d", 0, 7.7, 2.3, 4.8, 6.9, 3.2, 5.95, 3.3, None, None), ("s", "d", 3.1, 7.7, 0, 2.4, 2.8, 3.3)],
        drop=lambda b: b.get("shape") == "gable", keep=lambda b: box(b, 1.9, 2.9, 2.4, 3.4, 4.5, 4.8)),
    "1085184698": dict(why="a plain gable and a flat wing: four cross gables stand on the right, two on the left, and the skew wing has its own ridge", base=8.8, parts=[
        ("t", 0, 37.7, 8.5, 13.4, 21.4, 9.6, 13.0, 8.85, None, None),
        *[("d", 13.4, 21.4, d - 3.1, d, d + 3.1, 9.7, 12.0, 9.7, None, None) for d in (6.6, 15.8, 28.0)],
        ("d", 8.5, 13.4, 4.9, 10.1, 15.9, 9.7, 13.0, 9.5, None, None), ("d", 8.5, 13.4, 18.6, 23.3, 28.0, 10.2, 13.0, 10.2, None, None)], over=.5, keep=ON_FRONT, gables=("left", "right"), dress=lambda o, k: skew_wing(o)),
    "247156441": dict(why="two hipped roofs half a metre too low, and the brick bay in the front had no ridge of its own", base=5.2, parts=[
        ("d", 0, 13.5, 1.1, 5.2, 9.8, 5.6, 9.5, 5.35, (6.9, 2.6), (8.0, 1.5)), ("t", 0, 5.2, 5.9, 8.0, 9.6, 6.9, 8.75, 7.2, (7.1, 1.3), None), ("t", 5, 13.9, 5.9, 9.7, 13.75, 5.3, 9.0, 5.3, None, (8.2, 1.2))], over=.45, keep=ON_FRONT),
    "440042679": dict(why="the house stands 3.3 m further back; its left side carries a broad dormer and the wing on the right a ridge of its own", base=3.4, parts=[
        ("t", 0, 12.2, 0, 5.9, 10.4, 3.6, 8.1, 4.9, (6.9, 1.5), None), ("s", "t", 3.4, 9.2, 1.3, 5.5, 6.2, 7.9), ("d", 9.5, 15.9, 5.8, 8.4, 11.6, 3.9, 5.95, 3.8, None, None)], over=.5,
        drop=lambda b: box(b, 10.8, 18.5, 3, 11, 2.3, 5.2), gables=("left", "right", "back"), dress=lambda o, k: terrace(o)),
    "439594922": dict(why="the rear wing stood under a flat roof", base=2.95, parts=[("t", 0, 7.5, 7.0, 9.3, 11.6, 3.1, 5.2, 3.1, None, None), ("d", .1, 9.3, 4.1, 6.0, 7.5, 3.4, 5.1, 3.5, None, None)],
        drop=lambda b: box(b, -.1, 7.3, 3.9, 7.7, 4.5, 4.8), tint={1: "#d9d5c8"}),
}


def skew_wing(o):
    """The wing of Wypusty 45 that stands askew: a tent with its ridge up to both ends, and the white gable at the far one."""
    a, b, c = (21.4, 37.6), (6.1, 45.8), (0, 34.5)                   # corners of the wing; its ridge runs from the middle of b-c into the house
    ux, uy = (b[0] - a[0]) / 17.36, (b[1] - a[1]) / 17.36                            # away from the house
    vx, vy = (c[0] - b[0]) / 12.84, (c[1] - b[1]) / 12.84                            # across
    mid = (b[0] + c[0]) / 2, (b[1] + c[1]) / 2
    spot = lambda s, w: [round(mid[0] + s * ux + w * vx, 3), round(mid[1] + s * uy + w * vy, 3)]  # noqa: E731
    for out, half, low, high, color in ((-.02, 6.4, 8.8, 12.95, "#e3e3e0"), (.5, 6.95, 8.72, 13.1, "#4f5357")):
        ring = [spot(out, -half), spot(out, half), spot(-9.3, half), spot(-9.3, -half)]
        if color == "#e3e3e0":
            ring = [spot(.02, -half), spot(.02, half), spot(-.12, half), spot(-.12, -half)]
            o.block(min(p[0] for p in ring), max(p[0] for p in ring), min(p[1] for p in ring), max(p[1] for p in ring), low, high, color)
            o.j.blocks[-1].update(shape="panel", line_m=[spot(.52, -half), spot(.52, half)], outline_m=[[0, low], [2 * half, low], [half, high]], reach_m=[-.02, .04])
            continue
        o.block(min(p[0] for p in ring), max(p[0] for p in ring), min(p[1] for p in ring), max(p[1] for p in ring), low, high, color)
        o.j.blocks[-1].update(shape="tent", plan_m=ring, ridge_m=[spot(out, 0), spot(-12.5, 0)])


def corner(o):
    """Słowackiego 58: the wall of the slanted corner between the storey that the new roof starts from and the tower."""
    o.block(10.4, 20.6, 0, 9.5, 4.5, 6.35, "#e9d9a4")
    o.j.blocks[-1].update(shape="prism", plan_m=[[10.4, 5.2], [15.7, .02], [20.6, 4.9], [20.6, 9.5], [10.4, 9.5]])


def terrace(o):
    """Świerkowa 16: the tiled roof over the timber terrace over the garage, on four posts."""
    o.block(10.45, 15.9, 1.0, 5.6, -.1, 2.3, "#e3ded2")
    o.block(11.5, 14.6, .94, 1.0, 0, 1.95, "#7a5236")                                    # the garage door
    slopes(o, 10.5, 16.3, [(.8, 3.75), (5.8, 4.15)], 3.7, "#77533e", "#5a4640", (.1, .2), (.2, 0))
    for t in (10.7, 15.7):
        for d in (1.15, 5.3):
            o.block(t - .07, t + .07, d - .07, d + .07, 2.3, 3.75, "#77533e")
    for y in (2.4, 3.2):
        o.block(10.5, 15.8, 1.02, 1.06, y, y + .06, "#694739")
    for n in range(34):                                                                 # the timber rail, pale by pale as before
        o.block(10.52 + .159 * n, 10.55 + .159 * n, 1.03, 1.05, 2.3, 3.2, "#694739")


def _along(p, dt, dd):
    """A town house whose outline begins elsewhere: bays, doors, balconies, gables, chimneys and blocks move with respect to it."""
    for s in p.get("storeys") or []:
        if "bays_t_m" in s:
            s["bays_t_m"] = [round(t + dt, 2) for t in s["bays_t_m"]]
    front = p.get("front") or {}
    for item in [*(front.get("doors") or []), *(front.get("balconies") or []), *(p.get("chimneys") or [])]:
        item["t_m"] = round(item["t_m"] + dt, 2)
        if "d_m" in item:
            item["d_m"] = round(item["d_m"] + dd, 2)
    for g in front.get("gables") or []:
        g["t0_m"], g["t1_m"] = round(g["t0_m"] + dt, 2), round(g["t1_m"] + dt, 2)
    p["blocks"] = [_moved(b, dt, dd, 0) for b in p.get("blocks") or []]


def _box_of(p, key):
    return [b for b in p["blocks"] if key(b)]


def _head(t0, t1, d0, d1, top):
    """The lift head of a tower block: the box and its lid."""
    def f(p, o, k):
        house, lid = [b for b in p["blocks"] if b["to_m"] > 17.5 and b["rect_m"][1] - b["rect_m"][0] < 7]
        house.update(rect_m=[t0, t1, d0, d1], to_m=top)
        lid.update(rect_m=[round(t0 - .1, 2), round(t1 + .1, 2), round(d0 - .1, 2), round(d1 + .1, 2)], from_m=top, to_m=round(top + .15, 2))
    return f


HEAD = "the lift head stood 1.2 m too high and 1.5 m aside"
edit("217424460", HEAD)(_head(5.4, 10.1, 9.2, 16.0, 17.0))
edit("225005376", HEAD)(_head(8.7, 15.0, 5.3, 11.3, 16.75))
edit("225005374", HEAD)(_head(8.7, 15.4, 5.3, 11.2, 16.85))


@edit("244949316", "the house was 2 m too narrow and its arch stood 1.5 m too high with a window the picture does not show")
def apteka(p, o, k):
    for s, bays in zip(p["storeys"], ([1.8, 7.8], [1.5, 4.8, 8.1], [1.5, 4.8, 8.1])):
        s["bays_t_m"] = bays
    for d in p["front"]["doors"] + p["front"]["balconies"]:
        d["t_m"] = 4.8
    for b in p["front"]["balconies"]:
        b["width_m"] = 3.6
    p["front"]["gables"] = []
    p["eave_m"] = 10.1
    p["roof"]["parts"] = [dict(kind="flat", ridge="parallel", ridge_m=10.1)]
    p["blocks"] = []
    y = lambda t: 10.25 + 1.0 * (1 - ((t - 4.8) / 4.8) ** 2)  # noqa: E731
    at = [0, .8, 1.8, 3.2, 4.8, 6.4, 7.8, 8.8, 9.6]
    slopes(o, 0, 4.2, [(t, round(y(t), 3)) for t in at], 10.1, "#ebe1c9", "#55585a", (.3, 0), (.15, .15), "t")
    o.block(.7, 9.58, 4.1, 15.6, 10.1, 12.9, "#ebe1c9")
    o.block(.6, 9.6, 4.0, 15.65, 12.9, 13.05, "#55585a")


@edit("244949318", "its left end stood inside the pharmacy next door, 2.7 m too far, and its front 0.9 m too near to the street")
def maja_19(p, o, k):
    z = 23.25 / 26
    for s in p["storeys"]:
        s["bays_t_m"] = [round(t * z, 2) for t in s["bays_t_m"]]
    for d in p["front"]["doors"] + p["front"]["balconies"]:
        d["t_m"] = round(d["t_m"] * z, 2)
    for g in p["front"]["gables"] + p["back"]["gables"]:
        g["t0_m"], g["t1_m"] = round(g["t0_m"] * z, 2), round(g["t1_m"] * z, 2)
    p["roof"]["parts"][0]["rect_m"] = [0, 23.25, 0, 12.7]
    p["chimneys"][0].update(t_m=7.2, d_m=6.6)
    p["blocks"] = [_moved(b, -2.72, -.9, 0) for b in p["blocks"]]


@edit("1085122141", "two slopes falling to the street stood for two low gable roofs, 0.7 m too low")
def filtrowa(p, o, k):
    blocks = p["blocks"]
    blocks[0]["to_m"], blocks[1]["to_m"] = 6.25, 9.55
    kept = []
    for b in blocks:
        t0, t1, d0, d1 = b["rect_m"]
        if b.get("shape") == "loft" and d1 - d0 > 12:
            continue
        if t1 - t0 > 11 and d1 < -.4 and b["to_m"] - b["from_m"] < .4:
            b = _moved(b, 0, 0, .62)
        kept.append(b)
    p["blocks"] = kept
    wall, roof, seam = "#eceef0", "#8d9296", "#7d8286"
    for t0, t1, low, high in ((-.5, 11.2, 6.25, 7.45), (11.0, 39.6, 9.55, 10.8)):
        a, b = max(t0, 0), min(t1, 39.2)
        slopes(o, a, b, [(0, low + .02), (5.65, high - .16), (11.3, low + .02)], low, wall, roof, (a - t0, t1 - b), (.5, .4))
        n = round((t1 - t0) / 1.19)
        for i in range(1, n):
            t = t0 + (t1 - t0) * i / n
            slopes(o, t - .025, t + .025, [(-.5, low + .05 - .105), (5.65, high - .125), (11.7, low + .05 - .085)], low - .3, roof, seam, (0, 0), (0, 0), thick=.02)


@edit("439610498", "the front stood 2 m too near to the street and the walls 0.9 m too low")
def rajgrodzka_137(p, o, k):
    p["annexes"][0]["rect_m"] = [-1, 11.7, -1, 15]
    f = lambda d: d if d <= 1.5 else round(1.5 + (d - 1.5) * (9.9 - 1.5) / (11.8 - 1.5), 3) if d <= 11.81 else round(d - 1.9, 3)  # noqa: E731
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if d1 < -2 or d1 <= 1.55:
            out.append(_moved(b, 0, -1.9, 0) if d1 < -3 else b)
        elif d1 - d0 < 1.6:                                        # a window, a chimney, the rear wall
            out.append(_moved(b, 0, f((d0 + d1) / 2) - (d0 + d1) / 2, 0))
        else:
            b["rect_m"] = [t0, t1, f(d0) if d0 > 0 else d0, f(d1)]
            if "plan_m" in b:
                b["plan_m"] = [[t, f(d) if d > 0 else d] for t, d in b["plan_m"]]
                b["ridge_m"] = [[t, f(d)] for t, d in b["ridge_m"]]
            out.append(b)
    p["blocks"] = out
    for b in out:
        if b.get("shape") == "tent" and b["from_m"] in (8.0, 8.02):
            b["to_m"] = 10.45 if b["to_m"] > 11 else 9.85


@edit("694993485", "the slanted green body and the rafters stood 0.8 m too low")
def rafters(p, o, k):
    f = lambda y: y if y < 4.85 else round(y + 1.05, 3) if y < 7.3 else round(8.35 + (y - 7.3) * 1.3 / 1.9, 3)  # noqa: E731
    for b in p["blocks"]:
        if b["rect_m"][0] >= .9 and b["rect_m"][1] <= 13.9 and b["to_m"] > 6.9:
            b["from_m"], b["to_m"] = f(b["from_m"]) if b["from_m"] > 4.95 else b["from_m"], f(b["to_m"])
            if "ends_m" in b:
                b["ends_m"] = [[e[0], e[1], f(e[2]), f(e[3])] for e in b["ends_m"]]
            if "outline_m" in b:
                b["outline_m"] = [[u, f(y) if y > 4.95 else y] for u, y in b["outline_m"]]


@edit("299640547", "the plant on the roof was missing")
def tytoniowa(p, o, k):
    for t, d in ((2.8, 9.0), (28.5, 9.0), (33.5, 9.0), (40.5, 9.3)):
        o.block(t - 1.5, t + 1.5, d - 1.5, d + 1.5, 20.9, 23.2, "#dfe2e4")
        o.block(t - 1.1, t + 1.1, d - 1.1, d + 1.1, 23.2, 23.32, "#9ba1a5")


@edit("439567164", "the house was 2 m too wide: on the left only the low terrace reaches so far")
def wojska_polskiego_62(p, o, k):
    p["eave_m"] = 7.8
    p["roof"]["parts"][0].update(ridge_m=11.7, verge_m=[.3, .5])
    p["annexes"] = [*(p.get("annexes") or []), dict(rect_m=[-2.0, 0, 0, 11.8], height_m=2.9)]


@edit("245162694", "the ridge over the street stood 0.6 m too low and the raised half of the rear wing was missing")
def turek(p, o, k):
    p["roof"]["parts"][0]["ridge_m"] = 13.1
    o.block(7.2, 12.28, 14.0, 25.6, 9.3, 11.45, "#efe3b6")
    o.block(7.0, 12.5, 13.8, 25.8, 11.45, 11.6, "#8a9299")


@edit("440039856", "the gable over the balcony stood 0.7 m too high")
def tartaczna_3(p, o, k):
    gone = lambda b: box(b, 4.9, 8.7, -.4, 4.5, 8.0, 10.6) and (b.get("shape") == "gable" or b["rect_m"][3] > 3)  # noqa: E731
    p["blocks"] = [b if not box(b, 5.9, 7.3, .4, .65, 8.4, 10) else _moved(b, .1, 0, -.62) for b in p["blocks"] if not gone(b)]
    ridged(o, .6, 4.6, [(4.7, 7.95), (6.75, 9.85), (8.8, 8.35)], 7.9, "#e8e6e1", "#4a3a37", over=.3, axis="t")


@edit("439564777", "the broad dormer towards the yard was missing")
def slowackiego_10(p, o, k):
    slopes(o, 2.2, 7.6, [(4.1, 7.4), (8.0, 6.45)], 4.4, "#b3927a", "#3f4650", (.2, .2), (0, .25))
    k.pane(o, "back", 8.0, 3.2, 4.5, 4.95, 6.05, "#3a3d42", panes=2)
    k.pane(o, "back", 8.0, 5.3, 6.6, 4.95, 6.05, "#3a3d42", panes=2)


@edit("247162226", "a flat box stood for the roof that crosses the main one, and the roof over the terrace was 0.6 m too high")
def borki_9(p, o, k):
    out = []
    for b in p["blocks"]:
        if box(b, 2.9, 6.9, 2.3, 5.1, 4.9, 7):
            continue
        if box(b, 1.9, 7.7, -.5, 3.1, 6.8, 7.2):
            b = _moved(b, 0, 0, -.6)
        elif b["from_m"] >= 4.4 and abs(b["to_m"] - 6.9) < .05:
            b["to_m"] = 6.3
        out.append(b)
    p["blocks"] = out
    ridged(o, 2.5, 7.2, [(2.9, 7.3), (4.8, 8.85), (6.7, 7.3)], 5.1, "#b9b4a8", "#4d4a50", over=.3, axis="t")


@edit("247405255", "the glazed room stood 1.6 m too high on the ridge; it lies in the front slope over the balconies")
def szpitalna_2(p, o, k):
    for b in p["blocks"]:
        if b.get("shape") == "box" and b["from_m"] > 9:
            b.update(rect_m=[6.3, 8.9, .5, 3.4], from_m=7.7, to_m=9.7)


@edit("439609720", "the gabled bay and the garage roof stood 0.7 m and 1 m too high")
def wisniowa_80(p, o, k):
    bay = lambda y: y if y < 8.58 else round(8.58 + (y - 8.58) * .62, 3)  # noqa: E731
    low = lambda y: y if y < 3.7 else round(3.7 + (y - 3.7) * .72, 3)  # noqa: E731
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        f = bay if t1 <= 7.6 and b["to_m"] > 8.7 else low if t0 >= 7.05 and t1 < 11 and b["to_m"] > 3.7 and d1 > 3 else None
        if f:
            b["from_m"], b["to_m"] = f(b["from_m"]), f(b["to_m"])
            if "ends_m" in b:
                b["ends_m"] = [[e[0], e[1], f(e[2]), f(e[3])] for e in b["ends_m"]]
            if "outline_m" in b:
                b["outline_m"] = [[u, f(y)] for u, y in b["outline_m"]]


@edit("247162224", "the brick house was 1.3 m too low and the cube behind reached 4 m too far to the street, and both stood 0.9 m too far to the north")
def cienista_17(p, o, k):
    p["roofs"][0].update(ridge_m=7.25)
    p["roofs"][1].update(rect_m=[9.8, 18.8, 4, 12.6], eave_m=8.4, ridge_m=10.4)
    p["bodies"][1].update(rect_m=[9.8, 18.8, 4, 12.6], height_m=8.4)
    p["blocks"] = [_moved(b, 0, 4.0, 0) if b["rect_m"][0] > 11 and b["rect_m"][3] < 1 else b for b in p["blocks"]]
    slopes(o, 3.0, 6.6, [(4.6, 7.25), (8.7, 6.45)], 3.1, "#b37356", "#3f4a52", (.2, .2), (0, .25))


@edit("440039660", "the rear wing was a flat box 3.2 m high and has a roof of its own")
def klubowa_7(p, o, k):
    p["annexes"] = []
    o.block(.2, 8.2, 8.7, 13.0, 0, 3.6, "#dcc9a0")
    slopes(o, 6.2, 13.0, [(.2, 3.7), (4.9, 6.5), (8.2, 6.05)], 3.6, "#dcc9a0", "#6a413c", (0, .3), (.3, .3), "t")
    for t in (2.0, 5.6):
        k.pane(o, "back", 13.0, t - .6, t + .6, 1.2, 2.5, "#f1efe8", panes=2)


@edit("439595301", "the ridge ran level to the end; over the first three metres it lies 2 m lower")
def kanalowa_11(p, o, k):
    first = p["roofs"][0]
    p["roofs"] = [{**first, "rect_m": [3.0, 13.0, 1.9, 10.2]}, {**first, "rect_m": [0, 3.0, 1.9, 10.2], "ridge_m": 9.05}]


@edit("247158801", "a flat lid lay on the attic room where the slope goes on")
def wioslarska_8(p, o, k):
    lid = _box_of(p, lambda b: box(b, .8, 6.6, 1.4, 5.3, 7.5, 7.9))
    p["blocks"] = [b for b in p["blocks"] if b not in lid]
    for b in _box_of(p, lambda b: box(b, 1.1, 6.3, 1.7, 5.1, 4.9, 7.7) and b["rect_m"][3] > 4):
        b["to_m"] = 7.2
    slopes(o, 1.2, 6.2, [(1.8, 7.3), (4.9, 8.55)], 7.1, "#d6c083", "#4f3d3a", (.3, .3), (.3, 0))


@edit("237779650", "the main ridge stood 1.6 m too high and the rear wing under a flat lid")
def ramotowskiego_40(p, o, k):
    p["roofs"][0]["ridge_m"] = 7.15
    p["blocks"] = [b for b in p["blocks"] if not box(b, 2.3, 10.7, 8.8, 11.9, 4.4, 4.7)]
    for r, low in ((1, .35), (2, .8), (3, .8)):                       # the dormers go down with the slope they stand on
        p["roofs"][r].update(eave_m=round(p["roofs"][r]["eave_m"] - low, 2), ridge_m=round(p["roofs"][r]["ridge_m"] - low, 2))
    p["blocks"] = [_moved(b, 0, 0, -.35) if box(b, 4.1, 8.1, .5, 5.1, 5.1, 5.6) else _moved(b, 0, 0, -.8) if box(b, 1, 11.4, 2.4, 5.3, 5.9, 7.3) else b for b in p["blocks"]]
    for b in p["blocks"]:
        if box(b, 5.8, 7, 5.6, 6.4, 7, 9.8):
            b.update(from_m=round(b["from_m"] - 1.0, 2), to_m=round(b["to_m"] - 1.0, 2))
    ridged(o, 5.2, 11.7, [(2.5, 4.55), (6.4, 7.45), (10.5, 4.55)], 4.5, "#e9e3d3", "#b0583c", over=.4, axis="t")


@edit("246275412", "the third attic window of the left side, by the rear corner, was missing")
def wybickiego_8(p, o, k):
    k.pane(o, "left", 3.4, 9.25, 10.5, 4.4, 5.6, "#69433d", panes=2)                     # lower than the other two: the eave comes down here


def apply(models, h, outline):
    """`outline`: the plan of an entry in its street frame."""
    today, k = _kit(h)
    done, earlier = 0, {}
    for model in models:
        way = model["target"].rsplit("-", 1)[-1]
        if not (way in ROOFS or way in EDITS or way in ONLY_MOVED):
            continue
        before = deepcopy({"recipe": model["recipe"], "params": model["params"]})
        said = model["evidence"]
        why = f"{ASIDE}, which stand {ONLY_MOVED[way]}" if way in ONLY_MOVED else ""
        if way in ROOFS or way in EDITS:
            model["params"] = deepcopy(model["params"])
            p = model["params"]
            if way in MOVED:
                _along(p, *MOVED[way])
        if way == "246273169":                                      # the fence stays at the street, the garage goes with its wing, the door with the porch
            p["blocks"] = [_moved(b, 0, -3.0, 0) if b["rect_m"][3] < -2 else _moved(b, 0, 1.6, 0) if b["rect_m"][1] < 3.5 and b["rect_m"][3] <= .1 else
                           _moved(b, .55, 0, 0) if b["rect_m"][0] > 5.5 and b["from_m"] > .9 and b["rect_m"][2] > -.2 and not box(b, 5.5, 6.3, -.1, 0, 1, 2.2) else _moved(b, .3, 0, 0) for b in p["blocks"]]
            p["annexes"] = []
        if way == "244948048":
            p["blocks"] = [_moved(b, -1.9, 0, 0) for b in p["blocks"]]
            for b in p["blocks"]:                                   # the hoarding covers the wall up to the two rows of windows
                b["rect_m"][1] = round(b["rect_m"][1] + 1.9, 2)
                b["outline_m"] = [[round(u + 1.9, 2) if u > 5 else u, y] for u, y in b["outline_m"]]
            p["storeys"][0]["bays_t_m"], doors = [2.7, 5.4, 11.3, 16.9], (.9, 9.1, 14.4)
            for d, t in zip(p["front"]["doors"], doors):
                d["t_m"] = t
        if way == "1085184698":
            p["roof"]["parts"] = p["roof"]["parts"][:1]
        if way == "439610498":
            EDITS[way][0](p, None, None)
            _lifted(model, outline(model), .85, 8.0)
            why = EDITS[way][1]
        elif way in ROOFS:
            row = {"over": .35, **ROOFS[way]}
            if "lift" in row:
                _lifted(model, outline(model), *row.pop("lift"))
            row["parts"] = [(*q, None, None) if q[0] in "dt" and len(q) == 9 else q for q in row["parts"]]
            _roofed(model, outline(model), today, h, k, **row)
            why = row["why"]
        elif way in EDITS:
            f, why = EDITS[way]
            o = today._School(h)
            f(p, o, k)
            p["blocks"] = (p.get("blocks") or []) + o.j.blocks
        if way in OLD_VIEW:
            earlier[way] = before
        model["evidence"] = f"{said} Set right after the surface model of 2025 (round 67): before, {why}."
        done += 1
    EARLIER.write_text(json.dumps(dict(sorted(earlier.items())), ensure_ascii=False, indent=1) + "\n")
    return done


def old_view(rows):
    """the houses of OLD_VIEW as they were drawn before: the old view starts from that shape"""
    earlier = json.loads(EARLIER.read_text())
    out = []
    for m in rows:
        if old := deepcopy(earlier.get(m["target"][17:])):
            if "cornice" in old["params"]:                          # hung under its roof later in the run, on the same walls
                old["params"]["cornice"] = m["params"]["cornice"]
            m = dict(m, **old)
        out.append(m)
    return out
