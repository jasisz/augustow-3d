"""Round 68: halves of pairs that stood beside their party wall, houses rebuilt since the map was drawn and roofs of the side streets, after the surface model of 13 May 2025, today's view.

Outlines moved or drawn anew are in outlines-seen.json; `SHIFT` takes what stands in the street frame along where the frame itself begins elsewhere.
What Street View gave a front stays on it: windows, doors, balconies and fences are moved or narrowed with their wall, never dropped.
"""
from copy import deepcopy

from rysunki63 import _kit
from rysunki65 import _loft, ridged, slopes
from rysunki66 import _moved, _roofed, box, skylights

EDITS, SHIFT = {}, {}


def edit(way, why, shift=(0, 0)):
    """`shift`: where the new outline begins, seen from the old one; the drawing is set right in the old frame first."""
    def add(f):
        EDITS[way], SHIFT[way] = (f, why), shift
        return f
    return add


def along(b, f):
    """A block with every place along the front put through `f`."""
    b, r = deepcopy(b), lambda v: round(f(v), 3)  # noqa: E731
    t0, t1, d0, d1 = b["rect_m"]
    b["rect_m"] = [r(t0), r(t1), d0, d1]
    if "line_m" in b:
        (a, da), (z, dz) = b["line_m"]
        if da == dz and "outline_m" in b:
            way = 1 if z > a else -1
            b["outline_m"] = [[round(way * (f(a + way * u) - f(a)), 3), y] for u, y in b["outline_m"]]
        b["line_m"] = [[r(a), da], [r(z), dz]]
    for name in ("plan_m", "ridge_m"):
        if name in b:
            b[name] = [[r(t), d] for t, d in b[name]]
    if "ends_m" in b and b.get("axis") == "d":
        b["ends_m"] = [[r(e[0]), r(e[1]), *e[2:]] for e in b["ends_m"]]
    return b


def line(a, b, x, y):
    """The even stretch that takes a to x and b to y."""
    return lambda t: x + (t - a) * (y - x) / (b - a)


def ribs(o, t0, t1, points, color, step=.331, axis="d"):
    """Joints of a tiled slope: thin strips from edge to edge of the roof, `points` along the fall on the top of the sheet."""
    (a, y), (b, z) = points
    n = round((t1 - t0) / step)
    for i in range(1, n):
        t = t0 + (t1 - t0) * i / n
        _loft(o, axis, a, b, (t - .025, t + .025, y, y + .025), (t - .025, t + .025, z, z + .025), color)


def _of(p, key):
    return [b for b in p["blocks"] if key(b)]


def _drop(p, key):
    p["blocks"] = [b for b in p["blocks"] if not key(b)]


@edit("245162694", "the block at the street was 12.4 m deep with its eaves 1 m too high; it is 14.4 m deep and its ridge lies 1.1 m further back")
def turek(p, o, k):
    z, high = 8.2 / 9.2, 8.2
    up = lambda v: round(v * z, 3)  # noqa: E731
    p["eave_m"], p["string_courses_m"] = high, [4.1]
    p["annexes"] = [*(p.get("annexes") or []), dict(rect_m=[0, 12.3, 14.4, 33.6], height_m=9.2)]
    main, wing = p["roof"]["parts"]
    main.update(rect_m=[0, 15.2, 0, 14.4], ridge_m=13.1, gable_windows=dict(main["gable_windows"], sill_m=9.3))
    wing.update(rect_m=[0, 12.3, 14.4, 33.6], eave_m=9.2)
    for s in [*p["storeys"], *p["facades"]["left"]["storeys"], *p["quiet_sides"]["levels"]]:
        s["sill_m"], s["height_m"] = up(s["sill_m"]), up(s["height_m"])
    p["front"]["balconies"][0]["level_m"] = up(4.7)
    for d in [*p["front"]["doors"], *p["facades"]["left"]["doors"]]:
        d["height_m"] = up(d["height_m"])
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if d1 <= 0 and d0 > -.2 and t0 > 0:                                              # the brick friezes
            b["from_m"], b["to_m"] = up(b["from_m"]), up(b["to_m"])
        elif b["color"] == "#99503d" and t0 < 0:                                          # the two lesenes of the courtyard side
            b.update(from_m=up(b["from_m"]), to_m=high)
            if d0 > 10:
                b["rect_m"] = [t0, t1, 13.7, 14.3]
    p["blocks"] = [_moved(b, 0, 1.1, -.35) if t_round(b) else b for b in p["blocks"]]
    slopes(o, 9.0, 14.45, [(.35, 9.36), (6.15, 12.0), (11.95, 9.36)], 8.2, "#efe3b6", p["colors"]["roof"], (0, 0), (0, 0), "t")      # the wing's ridge runs on into the main slope


def t_round(b):
    return b.get("shape") == "panel" and -.1 < b["rect_m"][0] and b["rect_m"][1] <= 0 and b["from_m"] > 9.5 and b["rect_m"][3] < 10


@edit("246276659", "its outer side stood 1.7 m too far out, and the steep gable ended halfway instead of running through to the yard", (1.75, 0))
def ramotowskiego_16(p, o, k):
    f, g = line(.1, 11, 1.75, 11), line(.1, 5.6, 1.75, 7.5)
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if b.get("shape") == "loft" or d1 < -2.7 or d1 < -1.6 and b["color"] == "#2c2f2e" and d0 < -2:
            out.append(b)
        elif box(b, 2.1, 3.6, -.8, 0, 8.5, 10):                                            # the window of the gable
            out.append(_moved(b, 1.77, 0, 0))
        elif t1 <= 5.61 and b["from_m"] > 7.9 and d0 < 0:
            out.append(along(b, g))
        elif b["color"] in ("#8a5244", "#6f675f") and b["from_m"] > 9:
            out.append(_moved(b, .4, 0, .6))
        else:
            out.append(along(b, f))
    p["blocks"] = out
    p["bodies"][0]["rect_m"] = [1.75, 11, 0, 10.5]
    p["outline_m"] = [[1.75, 11, 0, 10.5]]
    main, gable = p["roofs"]
    main.update(rect_m=[1.75, 11, 0, 10.5], ridge_m=11.4)
    gable.update(rect_m=[1.75, 7.5, -.6, 10.5], ridge_m=11.2, verge_m=[.35, .35])
    o.block(1.75, 7.5, 5, 10.5, 8.1, 8.19, "#c9a186")
    k.pane(o, "back", 10.5, 3.95, 5.25, 8.7, 9.85, "#f0efeb", panes=2)


@edit("246276658", "the steep gable stood 0.8 m too near to the party wall and ended halfway")
def ramotowskiego_14(p, o, k):
    g = line(5, 10.1, 6.15, 10.5)
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if b.get("shape") == "loft" or d1 < -2:
            out.append(b)
        elif box(b, 6.8, 8.3, -.8, 0, 8.5, 10):
            out.append(_moved(b, .8, 0, 0))
        elif t0 >= 4.9 and b["from_m"] > 7.9 and d0 < 0:
            out.append(along(b, g))
        elif t0 > 10.1:                                                                  # windows of the outer side
            out.append(_moved(b, .3, 0, 0))
        elif b["color"] in ("#8a5244", "#6f675f") and b["from_m"] > 9:
            out.append(_moved(b, 0, 0, .5))
        elif d1 - d0 > 9:
            out.append(along(b, line(0, 10.2, 0, 10.5)))
        else:
            out.append(b)
    p["blocks"] = out
    p["bodies"][0]["rect_m"] = [0, 10.5, 0, 10.5]
    p["outline_m"] = [[0, 10.5, 0, 10.5]]
    main, gable = p["roofs"]
    main.update(rect_m=[0, 10.5, 0, 10.5], ridge_m=11.4)
    gable.update(rect_m=[6.15, 10.5, -.6, 10.5], ridge_m=11.2, verge_m=[.35, .35])
    o.block(6.15, 10.5, 5, 10.5, 8, 8.19, "#c3b08b")
    k.pane(o, "back", 10.5, 7.7, 9.0, 8.7, 9.85, "#f0efeb", panes=2)


@edit("439564952", "the ridge of the lopsided gable stood 0.9 m too near to the outer side and its roof ended 0.6 m too early at the front")
def liliowa_29(p, o, k):
    wall, sheet, boards, d0, d1 = "#d2d5d5", "#4c5c62", "#8c543c", -.2, 10.3
    _drop(p, lambda b: b["to_m"] > 8.7 and b["rect_m"][1] <= 4.5 and b["rect_m"][2] < .4)
    wide = [b for b in p["blocks"] if b.get("outline_m") and box(b, -.1, 4.5, 1.4, 10, 6.5, 12)]
    _drop(p, lambda b: b in wide or box(b, -.4, 1.5, 4.5, 10, 7.5, 7.8))
    p["blocks"] = [_moved(b, .95, 0, 0) if box(b, 1.9, 3, 1.4, 1.5, 9.2, 10.4) else b for b in p["blocks"]]
    ridge, left, right = (3.55, 11.85), (1.0, 7.4), (5.0, 9.1)
    fall = lambda t: round(ridge[1] - (ridge[1] - left[1]) * (ridge[0] - t) / (ridge[0] - left[0]) if t < ridge[0] else ridge[1] - (ridge[1] - right[1]) * (t - ridge[0]) / (right[0] - ridge[0]), 3)  # noqa: E731
    for a, b in ((1.42, 3.55), (3.55, 4.43)):
        _loft(o, "t", a, b, (1.5, 9.85, 6.5, fall(a)), (1.5, 9.85, 6.5, fall(b)), wall)
    for a, b in ((.9, 3.55), (3.55, 4.75)):
        _loft(o, "t", a, b, (d0, d1, fall(a) + .01, fall(a) + .15), (d0, d1, fall(b) + .01, fall(b) + .15), sheet)
        _loft(o, "t", a + .04, b, (d0 + .05, 1.5, fall(a + .04) - .05, fall(a + .04)), (d0 + .05, 1.5, fall(b) - .05, fall(b)), boards)
        _loft(o, "t", a, b, (d0 - .05, d0, fall(a) - .1, fall(a) + .17), (d0 - .05, d0, fall(b) - .1, fall(b) + .17), sheet)
    o.block(3.45, 3.65, d0, d1, ridge[1], ridge[1] + .18, sheet)
    _loft(o, "t", 0, 1.5, (4.9, 9.85, 6.5, 7.45), (4.9, 9.85, 6.5, 8.0), wall)                # the flatter piece behind the stairs
    _loft(o, "t", -.4, 1.35, (4.6, 10.2, 7.35, 7.49), (4.6, 10.2, 7.97, 8.11), sheet)


@edit("247159925", "the pair stood 1.1 m too far to one side and the gable to the yard was drawn beside the party wall; it sits over it, half on each house")
def zlota_14(p, o, k):
    p["roofs"] = p["roofs"][:2]
    _drop(p, lambda b: box(b, 3.5, 7.1, 5, 9.3, 5.4, 8))
    slopes(o, 5.1, 9.2, [(4.4, 6.9), (7.1, 9.65)], 5.6, "#c6cace", "#5f443a", (0, .3), (.15, 0), "t")
    k.pane(o, "back", 9.2, 5.6, 6.7, 6.0, 7.3, "#f0efeb", panes=2)


@edit("247159932", "the pair stood 1.1 m too far to one side and the half of the gable to the yard was missing")
def zlota_14a(p, o, k):
    slopes(o, 5.1, 9.0, [(.2, 9.55), (2.7, 6.9)], 5.6, "#a9a59d", "#5f443a", (0, .3), (0, .15), "t")
    k.pane(o, "back", 9.0, .6, 1.7, 6.0, 7.3, "#f0efeb", panes=2)


def _jagodowa(p, o, k, boards, main, peak, wall, roof, back, mirror, outer=.3):
    """One half of Jagodowa 17 and 19: the main roof over `main`, the gabled dormer with its point at `peak`, the gable to the yard with its ridge at `back`."""
    a, b = main
    sides = (outer, .1) if mirror else (.1, outer)
    slopes(o, a, b, [(4.9, 3.7), (11.0, 7.75), (16.4, 4.0)], 2.55, wall, roof, sides, (.55, .5))
    slopes(o, 5.2, 9.2, [(peak - 1.85, 5.5), (peak, 6.8), (peak + 1.85, 5.5)], 3.9, boards, roof, (.6, 0), (.15, .15), "t")
    ridged(o, 11.5, 16.5, [(back - 2.5, 5.4), (back, 7.05), (back + 2.5, 5.4)], 2.55, wall, roof, over=.3, axis="t")
    k.pane(o, "back", 16.5, back - .7, back + .7, 4.2, 5.5, "#694536", panes=2)
    k.pane(o, "back", 16.5, back - 1.0, back + 1.0, 1.0, 2.4, "#694536", panes=3)


@edit("439610353", "the house is drawn up to a party wall that lies 1 m further on, its ridge stood 0.4 m too high, and the gable to the yard was missing")
def jagodowa_19(p, o, k):
    gone = lambda b: b.get("shape") == "loft" and b["rect_m"][1] <= 7.5 and b["rect_m"][3] - b["rect_m"][2] > 4 or b.get("shape") == "panel" and b["from_m"] > 3  # noqa: E731
    _drop(p, gone)
    f = lambda t: round(t + .9, 3) if t < 4.9 else round(5.8 + (t - 4.9) * 3.3 / 2.2, 3) if t < 7.1 else round(9.1 + (t - 7.1) * .7213, 3) if t < 13.2 else t + 0  # noqa: E731
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if d1 < 3:
            out.append(b)
        elif t1 <= 4.9 or t0 >= 7.05 or t1 - t0 > 1.4:
            out.append(along(b, f) if t0 > .2 else _moved(b, 1.0, 0, 0))
        else:                                                                            # the door, the post and the roof window keep their width
            out.append(_moved(b, f((t0 + t1) / 2) - (t0 + t1) / 2, 0, -.1 if box(b, 4.9, 5.9, 7, 8, 5.3, 6.2) else 0))
    p["blocks"] = out
    p["annexes"][0]["rect_m"][0], p["annexes"][1]["rect_m"][0] = -1, 7.84
    _jagodowa(p, o, k, "#d5c78e", (1.0, 9.1), 3.05, "#dccf98", "#975142", 5.0, False)


@edit("439610363", "the party wall lies 1 m further on, the ridge stood 0.4 m too high, and the gable to the yard was missing")
def jagodowa_17(p, o, k):
    gone = lambda b: b.get("shape") == "loft" and b["rect_m"][0] >= 2.2 and b["rect_m"][3] - b["rect_m"][2] > 4 or b.get("shape") == "panel" and b["from_m"] > 3  # noqa: E731
    _drop(p, gone)
    p["blocks"] = [_moved(b, 1.05, 0, 0) if b["rect_m"][0] > 5.8 and b["rect_m"][2] > 3 else _moved(b, .35, 0, -.1) if box(b, 3.8, 4.8, 7, 8, 5.3, 6.2) else b for b in p["blocks"]]
    _jagodowa(p, o, k, "#6d6a60", (2.6, 10.58), 8.6, "#8f8f8a", "#975142", 6.9, True)


@edit("439610090", "the gable stood 0.9 m too near to the party wall", (-2.22, 0))
def jagodowa_8(p, o, k):
    wall, roof = "#b9b7b0", "#66333b"
    big = lambda b: b["rect_m"][3] - b["rect_m"][2] > 9 and b["rect_m"][1] <= 7.6 and b["to_m"] > 4  # noqa: E731
    _drop(p, lambda b: big(b) or b.get("shape") == "loft" and b["rect_m"][1] <= 7.6 and b["to_m"] > 8.5)
    ridged(o, 0, 12, [(-2.22, 5.57), (1.5, 8.75), (5.9, 4.6)], 2.9, wall, roof, over=.4, axis="t")
    for a, y, b, z in ((-2.62, 5.22, 1.5, 8.74), (1.5, 8.74, 6.3, 4.22)):                     # the verge over the front, its boards below
        _loft(o, "t", a, b, (-1.0, -.38, y + .01, y + .15), (-1.0, -.38, z + .01, z + .15), roof)
        _loft(o, "t", a, b, (-.97, 0, y - .04, y + .005), (-.97, 0, z - .04, z + .005), "#5a4238")
        _loft(o, "t", a, b, (-1.05, -1.0, y - .12, y + .16), (-1.05, -1.0, z - .12, z + .16), roof)
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if t1 < -2.5 or t0 >= 6.55 or box(b, 6.3, 7.6, -.5, -.35, 4.8, 6.1) or d1 > 9 and t0 > 6:
            out.append(b)
        elif box(b, 5.5, 6.2, 4.5, 5.3, 7, 9):                                                # a chimney: the survey has it nearer to the ridge
            out.append({**b, "rect_m": [4.7, 5.2, 6.7, 7.3], "from_m": 5.2, "to_m": 9.9})
        elif b.get("shape") == "loft" and t1 - t0 > 5 or box(b, 1.6, 6.6, -1.8, .1, 1, 1.4) and t1 - t0 > 4:          # the roof over the steps and their landing reach the garage
            out.append(along(b, line(t0, t1, t0 - .85, t1)))
        elif b.get("shape") == "loft" and d0 < -1.5 and d1 <= .1:
            out.append(b)
            if t0 < 1.5:
                out.append(_moved(b, -.87, 0, 0))
        elif b.get("shape") in ("loft", "panel") and t0 > 5.8:
            out.append(b)
        elif abs(t0 + 2.1) < .01 and d1 > 9:
            out.append({**b, "rect_m": [-2.22, .2, d0, d1]})
        else:
            b = _moved(b, -.85, 0, 0)
            t0, t1, d0, d1 = b["rect_m"]
            if d0 > -.3 and t0 < -2.22 and not b.get("shape"):                                     # the joints of the blocks end at the corner of the wall
                b["rect_m"][0] = -2.22
            if b["rect_m"][0] < b["rect_m"][1]:
                out.append(b)
    for b in out:
        if b.get("shape") == "loft" and b["rect_m"][0] == 6.15 and b["rect_m"][1] == 9.1:                      # the lower roof runs on to the gable
            b["rect_m"][0] = 5.5
            b["ends_m"] = [[5.5, *e[1:]] for e in b["ends_m"]]
    p["blocks"] = out


@edit("247162931", "the cube stood 2 m too near to the street under a flat lid; it has a low hipped roof")
def staszica_21(p, o, k):
    p["roof"]["parts"] = [dict(kind="hip", ridge="parallel", eave_m=8.2, ridge_m=9.5, overhang_m=.5, rect_m=[0, 9.5, 0, 9.2])]
    p["chimneys"][0]["top_m"] = 10.3
    p["blocks"] = [_moved(b, 0, -2.02, 0) if b["rect_m"][3] < -5 else b for b in p["blocks"]]                 # the fence and its beans stay at the street


@edit("1085184696", "the ridge over the gable to the bend lies 2.5 m further to the right, the garage wing is 10 m deep instead of 6.8 and both are longer")
def targowa_11(p, o, k):
    wall, roof = "#6f6d6c", "#2c3036"
    p["annexes"][0]["rect_m"] = [-1, 6.08, -1, 1.1]
    p["annexes"][1]["rect_m"] = [10.52, 18.5, -1, 2.2]
    p["annexes"][2]["rect_m"] = [-1, 6.08, 11.02, 17]
    _drop(p, lambda b: b["to_m"] > 7 and (b["rect_m"][1] - b["rect_m"][0] > 4) or b.get("shape") == "loft")
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if b.get("shape") == "panel" and t1 <= 0 and d0 > 1.4 and t0 > -.2:                            # the garage gable: wall, trim, gate, windows, door
            b = along_d(b, 1.1, 11.0) if d1 - d0 > 6.5 else _moved(b, 0, 1.1, 0)
        elif t1 <= 0 and t0 > -.2:                                                              # the rain pipe at its corner
            b = _moved(b, 0, -.4, 0)
        elif box(b, 7.3, 9.8, -.1, 0, 4, 5.4):                                                 # the two upper windows stay under the ridge
            b = _moved(b, 2.5, 0, 0)
        elif 1.4 < d0 and d1 < 1.5 and t1 < 5:
            b = _moved(b, 0, -.4, 0)
        elif 8.2 < d0 and d1 < 8.4:
            b = _moved(b, -.6, 2.74, 0)
        elif 15.7 < d0 and d1 < 15.9:
            b = _moved(b, 0, -.49, 0)
        elif box(b, 15.9, 16.3, -.1, .4, -1, 3.4):
            b = _moved(b, .8, 0, 0)
        elif d1 == 2.2 and t1 == 16.4:
            b = {**b, "rect_m": [t0, 17.2, d0, d1]}
        elif b["color"] in ("#33363b", "#4a4c4e") and b["from_m"] > 6:
            b = _moved(b, 0, .4, .4)
        elif box(b, 5.9, 7.2, 3.9, 4.2, 6, 7.1):
            b = _moved(b, 0, 0, -.35)
        elif t1 <= 0 and t0 < -3 and b["to_m"] < .1:                                             # the drive to the gate
            b = _moved(b, 0, 1.1, 0)
        out.append(b)
    p["blocks"] = out
    ridged(o, 0, 9.5, [(1.1, 3.75), (6.0, 7.3), (11.0, 3.75)], 3.3, wall, roof, over=.6)
    for a, b, z in ((1.1, 3.75, 1), (11.0, 3.75, -1)):
        _loft(o, "d", *sorted((a - .6 * z, 6.0)), *(((-.95, 0, *_lid(a - .6 * z, a, b, 6.0, 7.3)), (-.95, 0, 7.31, 7.44))[::z]), roof)
    ridged(o, 0, 15.3, [(6.1, 3.85), (12.1, 7.85), (17.2, 4.35)], 3.3, wall, roof, over=.55, axis="t")
    skylights(o, [(2.77, 3.63)], 2.9, 3.9, (1.1, 3.8, .7245), "#9fb0ba")


def _lid(x, eave, y, ridge, top):
    """Lower and upper face of a slope of 14 cm at the place x."""
    v = y + (x - eave) * (top - y) / (ridge - eave)
    return round(v + .01, 3), round(v + .14, 3)


def along_d(b, d0, d1):
    """A panel on a side wall stretched to new ends into the plot."""
    b, (a, z) = deepcopy(b), b["rect_m"][2:]
    b["rect_m"][2:] = [d0, d1]
    high = [y for _, y in b["outline_m"]]
    (t0, _), (t1, _) = b["line_m"]
    b["line_m"] = [[t0, d0], [t1, d1]]
    b["outline_m"] = [[0, min(high)], [round(d1 - d0, 3), min(high)], [round(d1 - d0, 3), max(high)], [0, max(high)]]
    return b


@edit("439594904", "the dormer stood 1 m too high and 0.9 m behind the front, the low piece on the left does not exist, and the deep wing at the back was missing")
def limanowskiego_29(p, o, k):
    wall, roof, f = "#dfd26a", "#4a4340", line(1.8, 8.9, 1.1, 8.7)
    p["bodies"] = [dict(p["bodies"][0], rect_m=[1.1, 8.7, 0, 11]), dict(p["bodies"][0], rect_m=[0, 5.4, 9.2, 13.4])]
    p["outline_m"], p["roofs"] = [[1.1, 8.7, 0, 11], [0, 5.4, 9.2, 13.4]], []
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if t0 == -.1 and d1 == 8.2 or d1 - d0 > 10 or box(b, 1.8, 9, .4, 5.8, 8.8, 11.3) and t1 - t0 > 5:
            continue
        if d1 < -1.2:
            out.append(b)
        elif d0 > 10.9:
            out.append(_moved(b, 0, 2.4, 0) if t1 < 5 else b)
        elif box(b, 2, 8.9, .7, 1, 9, 11):                                                 # the windows of the dormer
            out.append(_moved(along(b, f), 0, -.55, -1.25))
        elif t1 - t0 < .2 and d0 > 0:                                                     # the side walls
            out.append(_moved(b, -.7 if t0 < 5 else -.2, 0, 0))
        elif b["color"] in ("#8a5244", "#6f675f") and b["from_m"] > 9:
            out.append(_moved(b, -1.0, .6, 0))
        else:
            out.append(along(b, f))
    p["blocks"] = out
    ridged(o, 1.1, 8.7, [(0, 7.45), (6.0, 12.25), (11, 7.5)], 7.45, wall, roof, over=.35)
    o.block(1.6, 7.7, .3, 3, 7.5, 9.35, "#e3d89a")
    slopes(o, 1.6, 7.7, [(.3, 9.35), (5.9, 12.2)], 9.3, "#e3d89a", roof, (.2, .2), (.35, 0))
    slopes(o, 0, 5.4, [(9.2, 10.35), (13.4, 8.85)], 7.45, wall, roof, (.3, .2), (0, .35))
    o.block(5.0, 5.9, 8.1, 8.8, 9.2, 13.5, "#8a5244")
    o.block(4.94, 5.96, 8.04, 8.86, 13.5, 13.6, "#6f675f")


@edit("440039729", "the two upper floors stood 1.7 m too far to the left and were 1.5 m too wide: only the low terrace reaches so far")
def lesna_33(p, o, k):
    wall, roof, f = "#eceded", "#4a3835", line(1.6, 13.7, 4.0, 14.5)
    _drop(p, lambda b: b.get("shape") == "tent" or b["to_m"] > 7.8 and b["rect_m"][1] - b["rect_m"][0] > 8)
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        plant = b.get("shape") in ("bush", "cone", "sphere")
        if plant or d1 < 1.5 and b["to_m"] < 3.4 or t1 < 1.45 or b["to_m"] <= 2.4 and t0 < 13:
            out.append(b)
        elif b.get("shape") == "loft" and t1 - t0 > 8 and d1 < 2:                                  # the skirt of tiles
            out.append(along(b, line(t0, t1, 6.5, 13.2)))
        elif t1 - t0 < .2 and d1 - d0 > .05 and t0 > 13.5:
            out.append(_moved(b, .8, 0, 0))
        elif t1 - t0 < .2 and 1.4 < t0 < 1.6 and d0 > 2:
            out.append(_moved(b, 2.4, 0, 0))
        elif b["from_m"] > 10:
            out.append(_moved(along(b, f), 0, 0, .46))
        elif box(b, 0, 16, 0, 20, 2, 8):
            out.append(along(b, f))
        else:
            out.append(b)
    p["blocks"] = out
    o.block(4.0, 14.5, 1.7, 11.6, 2.4, 8.42, wall)
    o.block(4.0, 12.3, 11.5, 15.4, 2.4, 8.42, wall)
    o.block(12.2, 13.4, 11.5, 14.6, 2.4, 7.55, wall)
    o.block(12.2, 13.6, 11.5, 14.8, 7.55, 7.69, roof)
    ridged(o, 1.7, 11.6, [(4.0, 8.6), (9.25, 12.1), (14.5, 8.6)], 8.4, wall, roof, ((8.6, 5.0), None), .55, "t")
    slopes(o, 11.5, 15.4, [(4.0, 8.6), (9.25, 12.1), (12.3, 10.07)], 8.4, wall, roof, (0, .4), (.55, .1), "t")
    o.block(4.6, 11.2, 15.3, 19.4, 0, 7.5, wall)
    o.block(4.4, 11.4, 15.3, 19.6, 7.5, 7.65, roof)
    o.block(1.6, 4.1, 7.1, 15.4, 2.3, 2.7, "#a8a296")                                       # the terrace beside the house, at the head of the stair


@edit("440049905", "the whole roof stood 1 m too low, and two small gables towards the entrance were missing")
def bagienna_24(p, o, k):
    wall, tile, joint = "#d9d0c6", "#6a625d", "#5b534f"
    _drop(p, lambda b: b["color"] in (tile, joint) and b["to_m"] > 3 or b["color"] == wall or b["color"] == "#5a7088")
    p["blocks"] = [_moved(b, 0, 0, 1.0) if b["color"] in ("#975f4c", "#4a4c4e") and b["from_m"] > 6 else _moved(b, 0, 1.0, 0) if 7.55 < b["rect_m"][2] < 7.7 else b for b in p["blocks"]]
    o.block(0, 16.1, 0, 8.6, -.5, 4.3, wall)
    o.block(4, 10.4, 8.5, 13.3, -.5, 4.5, wall)
    slopes(o, 0, 16.1, [(0, 4.3), (4.3, 8.4), (8.6, 4.35)], 4.3, wall, tile, (.35, .35), (.45, .55))
    ridged(o, 5, 13.3, [(4, 4.55), (7.1, 7.5), (10.4, 4.55)], 4.5, wall, tile, over=.4, axis="t")
    for t in (1.9, 14.1):
        ridged(o, 6.0, 9.0, [(t - 1.2, 5.3), (t, 6.45), (t + 1.2, 5.3)], 4.3, wall, tile, over=.25, axis="t")
        k.pane(o, "back", 9.0, t - .5, t + .5, 4.5, 5.6, "#4a4340", panes=2)
    top = lambda x, a, y, s: round(y + (x - a) * s + .14, 3)  # noqa: E731
    ribs(o, -.35, 16.45, [(-.45, top(-.45, 0, 4.3, .9535)), (4.3, 8.54)], joint)
    ribs(o, -.35, 4.0, [(4.3, 8.54), (9.15, top(9.15, 8.6, 4.35, -.9419))], joint)
    ribs(o, 10.4, 16.45, [(4.3, 8.54), (9.15, top(9.15, 8.6, 4.35, -.9419))], joint)
    ribs(o, 5.3, 13.7, [(3.6, top(3.6, 4, 4.55, .9516)), (7.1, 7.64)], joint, axis="t")
    ribs(o, 5.3, 13.7, [(7.1, 7.64), (10.8, top(10.8, 10.4, 4.55, -.8939))], joint, axis="t")
    skylights(o, [(9.0, 9.75), (10.6, 11.35), (12.2, 12.95)], .9, 2.0, (0, 4.34, .9535), "#5a7088")


@edit("440049904", "the front stood 0.9 m too far forward and the walls 1.3 m too low, and the slope to the yard runs 2.2 m further", (0, .9))
def milkowa_4(p, o, k):
    wall, tile, joint = "#cfc9c3", "#5d5854", "#4f4a47"
    _drop(p, lambda b: b["color"] in (tile, joint) and b["rect_m"][1] - b["rect_m"][0] < 9 and b["to_m"] > 6 and b.get("axis") == "d" or b.get("outline_m") and len(b["outline_m"]) == 5)
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if d1 < -2.5 or t0 > 11:                                                         # the hedge and the tree stay where they grow
            out.append(b)
        elif d1 <= .05:
            out.append(_moved(b, 0, .9, 0))
        elif 9 < d0 < 9.2:
            out.append(_moved(b, 0, 2.3, 0))
        elif b["color"] == "#77716c" and d1 - d0 < 1:                                          # the joints between the white blocks, in their own step of 41 cm
            out.append(_moved(b, 0, .827, 0))
            if d0 > 6.4 and d0 + 3.31 < 11.3:
                out.append(_moved(b, 0, 3.309, 0))
        elif d1 - d0 > 9 and b["to_m"] < 2.3:                                              # the white blocks and the foot of both sides
            out.append(along_d(b, .9, 11.4))
        elif b["color"] in ("#885c4c", "#4a4c4e") and b["from_m"] > 8:
            out.append(_moved(b, 0, .5, .5))
        else:
            out.append(b)
    p["blocks"] = out
    p["annexes"][0]["rect_m"][3] = 12.5
    o.block(0, 8.1, .9, 11.4, -.5, 6.2, wall)
    slopes(o, 0, 8.1, [(.9, 6.75), (5.1, 9.8), (11.4, 6.25)], 6.2, wall, tile, (.3, .3), (.4, .5))
    ribs(o, -.3, 8.4, [(.5, 6.6), (5.1, 9.94)], joint, .348)
    ribs(o, -.3, 8.4, [(5.1, 9.94), (11.9, 6.108)], joint, .348)


@edit("1085382102", "the ridge of the rear wing ran across the plot instead of into it, and the cross gables stood 0.9 m and 0.2 m too near to the street")
def groszkowa_6(p, o, k):
    brick, tile = "#a16d56", "#643339"
    _drop(p, lambda b: b["rect_m"][1] - b["rect_m"][0] > 9 and b["rect_m"][2] >= 13 and b["to_m"] < 7)
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if d1 in (13.6, 13.9) and b["to_m"] > 8:
            b["rect_m"] = [t0, t1, d0, 11.6 if d1 == 13.6 else 11.9]
            if "ends_m" in b:
                b["ends_m"] = [[e[0], 11.9, *e[2:]] for e in b["ends_m"]]
            if "reach_m" in b:
                b["reach_m"] = [-11.6, 0]
    side = lambda b: b["rect_m"][2] >= 1.6 and b["rect_m"][3] <= 8.2 and b["to_m"] > 7.5 and b["rect_m"][1] - b["rect_m"][0] > 4  # noqa: E731
    p["blocks"] = [_moved(b, 0, .2 if b["rect_m"][0] > 5 else .9, 0) if side(b) else b for b in p["blocks"]]
    o.block(0, 10.5, 11.5, 18.55, 2.9, 3.35, brick)
    ridged(o, 11.5, 18.55, [(0, 3.35), (5.3, 6.35), (10.5, 3.35)], 3.3, brick, tile, over=.4, axis="t")
    k.pane(o, "back", 18.55, 4.7, 5.9, 3.9, 5.1, "#593c32", panes=2)
    _loft(o, "t", -3.8, 0, (7.6, 11.3, 2.75, 2.8), (7.6, 11.3, 3.1, 3.15), "#9fb0b8")            # the glazed room reaches as far as the house
    o.block(-3.6, -.05, 7.4, 11.1, 0, .1, "#a59a90")
    for d in (7.4, 11.0):
        o.block(-3.6, -3.48, d, d + .12, .1, 2.75, "#593c32")
    o.block(-3.6, -3.52, 7.4, 11.1, .1, .95, "#593c32")


@edit("247160646", "its front stood 2.9 m too near to the street, where only a low terrace lies, and a flat lid covered a low hipped roof", (0, 2.89))
def dabrowskiej_5(p, o, k):
    p["eave_m"] = 8.25
    p["roof"]["parts"] = [dict(kind="hip", ridge="parallel", rect_m=[0, 9.1, 0, 8.85], ridge_m=10.0, color="#3f3a36")]
    for b in p["blocks"]:
        if b["to_m"] > 8.5:
            b["from_m"], b["to_m"] = (b["from_m"], 8.25) if b["from_m"] < 1 else (8.15, 8.4)
    p["blocks"] = [_moved(b, 0, 2.89, 0) for b in p["blocks"]]


@edit("896795286", "the house was half a metre too wide, its ridge 0.4 m too low, and the broad dormer towards the yard was missing")
def deszczowa_11(p, o, k):
    for b in p["blocks"]:
        if b.get("shape") == "loft" and b["to_m"] > 7 and b["rect_m"][3] - b["rect_m"][2] > 3:
            b["to_m"] = round(b["to_m"] + .35, 3)
            b["ends_m"] = [[e[0], min(e[1], 9.65), *[round(y + .35, 3) if y > 7 else y for y in e[2:]]] if e[1] > 9 else [*e[:2], *[round(y + .35, 3) if y > 7 else y for y in e[2:]]] for e in b["ends_m"]]
            b["rect_m"][1] = max(e[1] for e in b["ends_m"])
            if b["rect_m"][1] == 9.65 and b["color"] == "#9b6d4e":
                b["rect_m"][1] = 9.2
                b["ends_m"] = [[e[0], 9.2, *e[2:]] for e in b["ends_m"]]
    p["blocks"] = [_moved(b, -.5, 0, 0) if b["rect_m"][0] > 9.5 and b["rect_m"][1] < 9.9 and b["rect_m"][2] > -1 else b for b in p["blocks"]]
    slopes(o, 3.0, 6.5, [(4.5, 7.35), (8.4, 6.1)], 2.6, "#9b6d4e", "#625c54", (.25, .25), (0, .35))
    for a, b in ((3.5, 4.6), (4.9, 6.0)):
        k.pane(o, "back", 8.4, a, b, 4.3, 5.6, "#3a2a26", panes=2)


def squeeze(key, y0, z, dt=0, dd=0, dy=0):
    """Blocks of a gable pressed down towards `y0`, and moved."""
    def press(b):
        if not key(b):
            return b
        b, f = deepcopy(b), lambda y: round(y0 + (y - y0) * z if y > y0 else y, 3)  # noqa: E731
        b["from_m"], b["to_m"] = f(b["from_m"]), f(b["to_m"])
        if "outline_m" in b:
            b["outline_m"] = [[u, f(y)] for u, y in b["outline_m"]]
        if "ends_m" in b:
            b["ends_m"] = [[*e[:2], *map(f, e[2:])] for e in b["ends_m"]]
        return _moved(b, dt, dd, dy)
    return press


def _wspolna(b):
    """The two gables of the front with all that hangs on them."""
    t0, t1, d0, d1 = b["rect_m"]
    return b["color"] not in ("#784c43", "#4a4c4e", "#4a4e52", "#9fb0ba") and (t1 < 6.2 and d0 < 0 and d1 < 11.5 or t0 > 6 and t1 < 11 and d0 > 3.1 and d1 < 9.1)


def _zakole13(b):
    """The two dormers with their windows; the railing of the balcony keeps its height."""
    t0, t1, d0, d1 = b["rect_m"]
    return b["from_m"] >= 4.44 and b["color"] not in ("#26262a", "#8d9a52", "#4a4e52", "#9fb0ba") and (t0 > 4.2 and t1 < 9 and -.5 < d0 < .6 and d1 < 6.1 or t0 > 6.4 and d0 > 3.5 and d1 < 8.9 and t1 > 10.8)


def _zakole(b):
    """The gable with its balcony in the middle of the front."""
    return box(b, 3.7, 9.5, -1.5, 5.7, 4.3, 8.8)


def solar(o, k):
    for n in range(6):
        for d in (.7, 2.4):
            y = lambda x: 5.15 + .13 * x  # noqa: E731
            _loft(o, "d", d, d + 1.5, (1 + 1.267 * n, 2.2 + 1.267 * n, y(d) + .12, y(d) + .17), (1 + 1.267 * n, 2.2 + 1.267 * n, y(d + 1.5) + .12, y(d + 1.5) + .17), "#222a36")


ROOFS = {
    "440049534": dict(why="a low gable roof more than 1 m under the real one; the roof is steeper, with a long dormer to the street, a cross roof and a longer wing to the garden", base=3.42, parts=[
        ("d", 0, 11.6, 2.2, 6.6, 11.4, 4.25, 7.45, 4.35), ("s", "d", 3.9, 8.3, 2.0, 6.5, 6.1, 7.4), ("t", 6.6, 10.6, 2.0, 4.0, 6.0, 6.3, 7.45, 6.3),
        ("t", 6.6, 13.9, 7.6, 9.7, 11.6, 6.2, 7.5, 6.3)], carry=[(lambda b: b["rect_m"][2] > 2.1 and b["rect_m"][3] < 2.21, 0, -.22, 0)], keep=lambda b: box(b, 3, 8.4, -.6, 5.5, -.6, 5.9) or b["rect_m"][3] < .4, dress=lambda o, k: (o.block(.5, 7.6, 11.4, 15.5, -.4, 3.42, "#a9b06c"), o.j.blocks[-1].update(level=True), o.block(.35, 7.6, 11.4, 15.65, 3.42, 3.55, "#5a5f69"), skylights(o, [(1.6, 2.4)], 3.4, 4.5, (2.2, 4.25, .7273), "#4d575c"))),
    "440049879": dict(why="a plain gable half a metre too high; both ends are half-hipped, two cross gables look into the yard and the gables of the front stood 0.8 m too high", base=3.35, parts=[
        ("d", 0, 16.6, 4.5, 10.2, 17.1, 4.2, 9.0, 3.4, (7.1, 4.6), (7.0, 4.2)), ("t", 12, 17.1, 1.8, 3.6, 5.4, 4.9, 6.4, 4.9), ("t", 13, 18.4, 6.3, 8.8, 11.3, 4.0, 6.05, 3.9)],
        first=squeeze(_wspolna, 3.4, .8), keep=lambda b: _wspolna(b) or b.get("shape") == "panel" and b["rect_m"][0] > 16.6 and b["rect_m"][1] < 16.7, carry=[(lambda b: b["color"] in ("#4a4e52", "#9fb0ba"), 0, 0, -.13)], drop=lambda b: box(b, 12.5, 17.9, 7.9, 13.7, 2.9, 8.1) and (b.get("shape") == "loft" or "outline_m" in b and b["rect_m"][0] < 13), gables=("left", "right", "back"), over=.3),
    "978800821": dict(why="the eaves stood more than 1 m too low, and the wing to the garden had no ridge of its own", base=4.3, parts=[
        ("d", 4.2, 16.8, 4.4, 9.8, 14.6, 4.6, 8.15, 4.6), ("t", 0, 12, 11.4, 16.8, 21.7, 4.4, 8.0, 4.6, (4.4, 4.6), None), ("d", 16.8, 21.7, 4.4, 7.5, 12, 5.2, 7.65, 4.6),
        ("t", 9, 18.2, 10.2, 14.1, 17.5, 4.5, 6.95, 4.7), ("s", "t", 6.2, 12.85, 0, 4.2, 3.15, 3.7)], gables=("right", "back"), over=.65, chimney=1.5,
        first=lambda b: {**b, "to_m": 3.95} if b["to_m"] == 3.1 and b["rect_m"][3] < -.5 else b,
        drop=lambda b: b["color"] in ("#4a4e52", "#9fb0ba") or b.get("shape") == "loft" and b["rect_m"][1] < 4.5, dress=lambda o, k: (
            skylights(o, [(5.85, 6.75), (6.85, 7.75)], 6.6, 7.6, (4.4, 4.75, .657)), skylights(o, [(9.75, 10.65)], 5.8, 6.8, (4.4, 4.75, .657)),
            skylights(o, [(15.55, 16.45)], 2.6, 3.6, (0, 4.55, .783)), skylights(o, [(18.24, 18.96)], 2.0, 3.0, (0, 4.55, .783)))),
    "440049618": dict(why="the gables of the two dormers stood more than 1 m too high, the ends of the roof were not hipped and the left wing was a plain gable along the street", base=3.85, parts=[
        ("d", 0, 10.9, 1.0, 6.5, 12.1, 4.7, 8.95, 4.8, (4.7, 5.4), (4.7, 5.0)), ("t", 0, 13.5, 0, 3.7, 5.0, 4.7, 7.5, 6.4, (3.95, 3.9), None)],
        first=squeeze(_zakole13, 4.5, .7), keep=lambda b: _zakole13(b) or b.get("shape") == "panel" and (b["rect_m"][3] < 1.02 or b["rect_m"][0] > 10.85 or b["rect_m"][1] < 0),
        gables=("back",), over=.4, dress=lambda o, k: skylights(o, [(9.05, 9.6)], 1.9, 2.6, (1, 4.9, .77))),
    "440050072": dict(why="the eaves stood 1.5 m too low, and the yard side is a cross gable over the wing", base=5.9, parts=[
        ("d", 0, 9.2, 0, 4.1, 9.2, 6.5, 9.4, 6.1), ("t", 4.1, 11.0, 0, 3.1, 7.3, 6.7, 9.4, 6.0)], carry=[(lambda b: box(b, .2, 8.1, .25, .4, 4.9, 8.2) and b["to_m"] < 7.2 and b["rect_m"][3] < .4, 0, -.25, .8), (lambda b: box(b, .2, 8.1, -.4, 4.1, 4.9, 9.2), 0, -.25, 0)], keep=lambda b: b["rect_m"][0] > 9.2 and b["rect_m"][1] < 9.28, gables=("left", "right", "back"), over=.4),
    "440049995": dict(why="the eaves stood 1.5 m too low, and so did the broad gable to the street", base=8.6, parts=[
        ("d", 0, 13.2, 1.3, 6.2, 12.4, 9.75, 13.5, 8.95), ("s", "d", 0, 1.85, 0, 1.4, 8.7, 9.83), ("t", 0, 6, 1.8, 5.65, 9.3, 9.7, 12.6, 9.7)], gables=("left", "right", "back"), over=.45, slabs=[(9.3, 13.65, -.1, 1.4, 8.68, 9.87, "d")],
        keep=lambda b: b["rect_m"][3] <= 1.31 and b.get("shape") != "loft" and b["to_m"] - b["from_m"] < 3 and (b.get("shape") != "panel" or b["rect_m"][1] - b["rect_m"][0] < 3)),
    "978800645": dict(why="one hipped tent over the whole house; its ridge runs into the yard, the left gable stands 3 m further back and the rear corner lies under the same roof", base=4.3, parts=[
        ("d", 0, 12, 1.6, 8, 13.5, 4.5, 9.0, 4.6, (4.4, 5.8), (4.6, 5.8)), ("t", 7, 13.9, 3.3, 6, 8.7, 5.0, 7.65, 5.1), ("d", 0, 6, 5.7, 7.9, 10.2, 5.8, 7.35, 5.7)],
        drop=lambda b: box(b, -.6, 4.6, 2.6, 6.6, 2.9, 7), keep=lambda b: box(b, 7, 14.9, -.8, 7.7, 2.7, 7.1) or box(b, 2.3, 7.2, .3, 6.5, 2.9, 7.6), gables=("back",), windows=[("left", 0, [(7.9, 1.3, 4.7, 6.1)])], over=.4),
    "440039914": dict(why="a hipped roof over the whole plan; it covers the front part, and a lean-to falls from it into the yard", base=7.3, parts=[
        ("d", 0, 8.8, 2.6, 6.7, 10.6, 7.35, 9.1, 7.35, (7.5, 3.5), (7.35, 3.3)), ("s", "d", 0, 7.7, 10.5, 13.9, 7.1, 6.05)], keep=lambda b: b["rect_m"][3] < 2.9, gables=(), over=.45),
    "440049544": dict(why="a plain gable along the street; its ends are hipped with cross gables, and the gable of the front and the chimney stood further to the right and higher", base=3.65, parts=[
        ("d", 0, 12.4, .1, 6.2, 10.7, 4.3, 8.7, 4.6, (4.3, 6.0), (4.2, 5.5)), ("d", 7, 12.9, 3.2, 5.5, 7.9, 5.4, 7.35, 4.9), ("d", 0, 6, 4.8, 6.8, 8.6, 5.4, 7.2, 5.4),
        ("t", 6, 14.7, 0, 4.3, 8.0, 3.75, 6.95, 4.4)], first=lambda b: squeeze(_zakole, 4.6, .7, -1.25)(_moved(b, -1.7, 0, 0) if box(b, 8.8, 10, -.8, .1, -1, 10) else _moved(b, -.6, 0, 0) if box(b, 5.4, 7.8, -.1, 0, 1.8, 3.6) else b),
        keep=lambda b: box(b, 2.4, 8.3, -1.5, 5.7, 4.3, 8.8) or box(b, 7.1, 8.3, -.8, .1, -1, 10), gables=("left", "right", "back"), dress=lambda o, k: skylights(o, [(8.95, 9.75)], 2.4, 3.4, (.1, 4.3, .7213), "#9fb0ba")),
    "440042768": dict(why="two hipped pyramids with their eaves 1 m too low; the lower ridge runs into the higher, and the right end and the yard have gables of their own", base=3.35, parts=[
        ("d", 0, 8, .6, 5.0, 9.7, 3.9, 7.65, 4.0, (3.9, 4.0), None), ("d", 3.3, 14.5, 0, 5.1, 10.1, 4.6, 8.5, 4.6, (4.6, 5.2), (4.6, 4.5)),
        ("d", 10, 14.5, 3.2, 5.0, 6.8, 6.2, 7.75, 6.2), ("t", 5, 11.0, 6.9, 9.0, 11.2, 5.4, 7.7, 5.3)],
        carry=[(lambda b: b["color"] == "#c4ced2" and b["rect_m"][2] < 3, -.35, 0, .52), (lambda b: b["color"] == "#c4ced2", 0, 0, .9)],
        keep=lambda b: box(b, 5.6, 11.6, -2, 1.9, 1.9, 5.2), gables=("right", "back"), over=.6),
    "439594814": dict(why="a gable roof; the wing lies under one slope that rises from the yard to the neighbour's wall", base=5.0, parts=[("s", "d", 0, 10, 0, 5, 5.15, 5.8)], drop=lambda b: b["color"] == "#222a36", gables=(), over=.35, dress=solar),
}


@edit("377719012", "the whole roof stood 0.5 m too high, and the dormer over the porch 6 m too far back")
def lopianowa_55(p, o, k):
    out = []
    for b in p["blocks"]:
        if box(b, 5.2, 9.7, 7.8, 12.6, 4.9, 7.8) and b["rect_m"][0] > 5.1:
            b = _moved(b, 0, -5.9, -.85)
        elif b.get("shape") == "loft" and b["rect_m"][0] < 9 and b["to_m"] > 8.5 or box(b, 2.9, 5.8, -1.2, 14.3, 7.4, 8.9):
            b = _moved(b, -.3, 0, -.4)
        elif b.get("shape") == "panel" and b["rect_m"][0] == 0 and b["to_m"] > 8:
            b = {**b, "to_m": 8.4, "outline_m": [[0.0, 4.7], [8.7, 4.7], [8.7, 4.55], [4.05, 8.4], [0.0, 5.05]]}
        elif box(b, 4, 5.2, 8, 9, 8, 10):
            b = _moved(b, 0, 0, -.5)
        out.append(b)
    p["blocks"] = out


@edit("440039899", "the yard half of the roof was a plain slope and the side annex half its size; a long dormer covers it and the annex reaches from 2.7 to 10.3 m")
def jeziorna_3(p, o, k):
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if box(b, 8.05, 10.8, 4.9, 6.7, -.1, 3.75) and b["rect_m"][3] > 6:
            b["rect_m"], b["to_m"] = [8.1, 12.5, 2.7, 10.3], 3.7
    _drop(p, lambda b: b.get("shape") == "loft" and box(b, 7.9, 10.9, 4.4, 7, 3.6, 4.2))
    p["blocks"] = [_moved(b, 0, -2.3, 0) if box(b, 8.7, 10.8, 4.85, 5.05, .3, 2.7) else b for b in p["blocks"]]
    o.block(8.1, 12.65, 2.55, 10.45, 3.7, 3.9, "#3f454a")
    slopes(o, 2.7, 7.9, [(4.9, 8.5), (10.1, 6.95)], 3.6, "#949aa5", "#3f454a", (.15, .15), (0, .3), "d")
    k.pane(o, "back", 10.1, 3.5, 4.8, 4.6, 5.9, "#f1efe8", panes=2)
    k.pane(o, "back", 10.1, 5.8, 7.1, 4.6, 5.9, "#f1efe8", panes=2)


def _caps(blocks):
    """`_roofed` sets a chimney and its cap to one height: the cap goes back on top, a tenth of a metre thick."""
    for cap in blocks:
        t0, t1, d0, d1 = cap["rect_m"]
        for b in blocks:
            x0, x1, z0, z1 = b["rect_m"]
            if b is not cap and not b.get("shape") and not cap.get("shape") and b["from_m"] == cap["from_m"] and b["to_m"] == cap["to_m"] and t0 < x0 and x1 < t1 and d0 < z0 and z1 < d1 and t1 - t0 < 1.5:
                cap["from_m"], b["to_m"] = round(cap["to_m"] - .1, 3), round(cap["to_m"] - .1, 3)
                break


def apply(models, h, outline):
    """`outline`: the plan of an entry in its street frame."""
    today, k = _kit(h)
    done = 0
    for model in models:
        way = model["target"].rsplit("-", 1)[-1]
        if way not in ROOFS and way not in EDITS:
            continue
        said = model["evidence"]
        model["params"] = p = deepcopy(model["params"])
        if way in EDITS:
            f, why = EDITS[way]
            o = today._School(h)
            f(p, o, k)
            dt, dd = SHIFT[way]
            p["blocks"] = [_moved(b, -dt, -dd, 0) if dt or dd else b for b in [*(p.get("blocks") or []), *o.j.blocks]]
            if dt or dd:
                for r in [*(p.get("bodies") or []), *(p.get("roofs") or []), *(p.get("annexes") or []), *((p.get("roof") or {}).get("parts") or [])]:
                    if "rect_m" in r and way not in OWN_ROOF:
                        t0, t1, d0, d1 = r["rect_m"]
                        r["rect_m"] = [round(t0 - dt, 2), round(t1 - dt, 2), round(d0 - dd, 2), round(d1 - dd, 2)]
                if "outline_m" in p:
                    p["outline_m"] = [[round(r[0] - dt, 2), round(r[1] - dt, 2), round(r[2] - dd, 2), round(r[3] - dd, 2)] for r in p["outline_m"]]
        else:
            row = {"over": .35, **ROOFS[way]}
            row["parts"] = [(*q, None, None) if q[0] in "dt" and len(q) == 9 else q for q in row["parts"]]
            first = row.pop("first", None)
            if first:
                p["blocks"] = [first(b) for b in p["blocks"]]
            _roofed(model, outline(model), today, h, k, **row)
            _caps(model["params"]["blocks"])
            why = row["why"]
        model["evidence"] = f"{said} Set right after the surface model of 2025 (round 68): before, {why}."
        done += 1
    return done


OWN_ROOF = ("247160646",)      # its roof is given in the frame of the new outline
