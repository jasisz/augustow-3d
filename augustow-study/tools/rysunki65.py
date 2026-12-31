"""Round 65: houses drawn by hand after Street View, the orthophoto of 2025 and the surface model of 13 May 2025.

Houses of the main streets whose eaves could not be set by a simple change, because a dormer, a porch or a wing would have been spoilt; houses whose ridge runs the other
way; terraces and twin houses. The same means as in rounds 63 and 64: `draw` gives a house a new form in its street frame (t metres along the front from the left, d into the
plot, heights above the ground at the house), `town` and `edit` change what is there. Walls, roof, windows, doors and additions of a house are drawn together.
"""
import json
from copy import deepcopy
from pathlib import Path

from rysunki63 import W, _kit, _shut, flat, fold, move_blocks, shift_windows
from rysunki64 import sheet

HOUSES, TOWN, EDITS, WHY = {}, {}, {}, {}
GLASS = "#4d5a62"
# Old houses that the old view goes on drawing from their earlier shape: the extensions of the yard at Nadrzeczna 134 are of later years, the recesses of Hoża 17 and
# the changed roofs of Rynek Zygmunta Augusta 30 are cut into the form of today only.
OLD_VIEW = ("244872037", "245772716", "246795336")
EARLIER = Path(__file__).resolve().parent.parent / "heritage/before-65.json"


def draw(way, why, keep=lambda b: b["rect_m"][3] < -1.3, kept_by=0):
    def add(f):
        HOUSES[way], WHY[way] = (f, keep, kept_by), why
        return f
    return add


def town(way, why):
    def add(f):
        TOWN[way], WHY[way] = f, why
        return f
    return add


def edit(way, why):
    def add(f):
        EDITS[way], WHY[way] = f, why
        return f
    return add


# What the means of round 64 (okapy64.lean) set right: kind, depth of the ridge, slope, height of the ridge, reach of a hipped ridge, details; and what was wrong before.
LEAN = {
    "247401200": ("gable", 4.8, .68, 11.35, None, {}, "the house stood 2 m too near to the street and 1.8 m too far to the right, its eaves were 0.4 m too low and the ridge in the middle"),
}


def slopes(o, t0, t1, points, base, wall, roof, side=(.35, .35), eave=(.35, .35), axis="d", pattern=None, thick=.14):
    """`fold` with an overhang of its own on each of the four sides."""
    for (a, y), (b, z) in zip(points, points[1:]):
        if min(y, z) < base - .001:
            raise ValueError("the slope runs under the top of the wall")
        if max(y, z) - base > .02:
            _loft(o, axis, a, b, (t0, t1, base - .02, max(y, base)), (t0, t1, base - .02, max(z, base)), wall, pattern)
    (a, y), (b, z) = points[:2]
    first = (a - eave[0], y - eave[0] * (z - y) / (b - a))
    (a, y), (b, z) = points[-2:]
    line = [first, *points[1:-1], (b + eave[1], z + eave[1] * (z - y) / (b - a))]
    if len(points) == 2:
        line = [first, line[-1]]
    for (a, y), (b, z) in zip(line, line[1:]):
        _loft(o, axis, a, b, (t0 - side[0], t1 + side[1], y + .01, y + thick), (t0 - side[0], t1 + side[1], z + .01, z + thick), roof)


def _loft(o, axis, a, b, ends0, ends1, color, pattern=None):
    u0, u1 = min(ends0[0], ends1[0]), max(ends0[1], ends1[1])
    o.block(*((u0, u1, a, b) if axis == "d" else (a, b, u0, u1)), min(ends0[2], ends1[2]), max(ends0[3], ends1[3]), color)
    o.j.blocks[-1].update(shape="loft", axis=axis, ends_m=[list(ends0), list(ends1)], caps=[True, True], **({"pattern": pattern} if pattern else {}))


def ridged(o, a, b, points, base, wall, roof, ends=(None, None), over=.35, axis="d", pattern=None, thick=.14):
    """A roof of two slopes with ends of its own: `points` are eave, ridge and eave as (distance, height) across the house, which runs from `a` to `b`.
    An end is None for a gable or (height, run): from that height up it is clipped by a third slope, `run` metres deep at the ridge."""
    (p0, y0), (pr, top), (p1, y1) = points
    if min(y0, y1) < base:
        raise ValueError("the eaves lie under the top of the wall")
    f, g = (top - y0) / (pr - p0), (top - y1) / (p1 - pr)
    m0, m1 = a + (ends[0][1] if ends[0] else 0), b - (ends[1][1] if ends[1] else 0)
    if m0 > m1 + 1e-6:
        raise ValueError("the clipped ends overlap")

    def part(t0, t1, o0, o1, high):
        """the walls and the slopes of one length, up to `high`"""
        q0, q1 = p0 + (high - y0) / f, p1 - (high - y1) / g
        for (u, y), (v, z) in (((p0, y0), (q0, high)), ((q0, high), (q1, high)), ((q1, high), (p1, y1))):
            if v - u > .01 and max(y, z) - base > .02:
                _loft(o, axis, u, v, (t0, t1, base - .02, max(base, y)), (t0, t1, base - .02, max(base, z)), wall, pattern)
        for (u, y), (v, z) in (((p0 - over, y0 - over * f), (q0, high)), ((q1, high), (p1 + over, y1 - over * g))):
            _loft(o, axis, u, v, (t0 - o0, t1 + o1, y + .01, y + thick), (t0 - o0, t1 + o1, z + .01, z + thick), roof)
        return q0, q1
    if m1 - m0 > .02:
        part(m0, m1, 0 if ends[0] else over, 0 if ends[1] else over, top)
    for n, end in enumerate(ends):
        if not end:
            continue
        high, run = max(end[0], y0, y1), end[1]
        t0, t1 = (a, m0) if n == 0 else (m1, b)
        q0, q1 = part(t0, t1, over if n == 0 else 0, over if n else 0, high)
        t0, t1 = (a - over, m0 + .02) if n == 0 else (m1 - .02, b + over)
        at = (lambda t, d: [round(t, 3), round(d, 3)]) if axis == "d" else (lambda t, d: [round(d, 3), round(t, 3)])
        o.block(*((t0, t1, q0, q1) if axis == "d" else (q0, q1, t0, t1)), high, top + thick - .01, roof)
        line = [at(m0, pr), at(m0 + .02, pr)] if n == 0 else [at(m1 - .02, pr), at(m1, pr)]
        o.j.blocks[-1].update(shape="tent", plan_m=[at(t0, q0), at(t1, q0), at(t1, q1), at(t0, q1)], ridge_m=line)
        o.block(*((t0 + .1, t1, q0 + .05, q1 - .05) if axis == "d" and n == 0 else (t0, t1 - .1, q0 + .05, q1 - .05) if axis == "d" else (q0 + .05, q1 - .05, t0 + .1, t1) if n == 0 else (q0 + .05, q1 - .05, t0, t1 - .1)), high - .1, high, roof)


def _box(t0, t1, d0, d1, y0, y1, color, top=None, **more):
    return dict(rect_m=[t0, t1, d0, d1], from_m=y0, to_m=y1, color=color, top=top or color, **more)


def _drawings(k):
    pane, leaf, stack, flight, slab, upright = k.pane, k.leaf, k.stack, k.flight, k.slab, k.upright

    def panes(o, side, line, items, frame=W):
        """(middle, width, sill, head[, panes])"""
        for t, w, low, high, *n in items:
            pane(o, side, line, t - w / 2, t + w / 2, low, high, frame, panes=n[0] if n else 1 if w < .95 else 2 if w < 1.75 else 3)

    def posts(o, places, low, high, color, size=.14):
        for t, d in places:
            o.block(t - size / 2, t + size / 2, d - size / 2, d + size / 2, low, high, color)

    def balcony(o, line, a, b, out, floor, slab_, bars, high=1.0, step=.18):
        """A slab before the front and an iron rail with uprights round it."""
        o.box("front", line, a, b, 0, out, floor - .14, floor, slab_)
        o.rail("front", line, a, b, out - .04, floor, bars, high, step)
        for t in (a, b - .05):
            for y in (floor + high / 2, floor + high):
                o.box("front", line, t, t + .05, 0, out - .04, y - .03, y + .03, bars)

    @draw("250105389", "the dormer and its balcony stood to the right of the door as wide as half the house, the eaves 1.2 m too high; the front is symmetrical")
    def zygmuntowska_13(o, c):
        wall, roof, trim, iron = "#9a9082", "#97a09b", "#e3ddd0", "#8b5d4c"
        o.body(0, 10.1, 1.2, 11.4, 4.6, color=wall, plinth_m=.8)
        fold(o, 0, 10.1, [(1.2, 4.75), (5.7, 8.65), (11.4, 6.4)], 4.6, wall, roof, .35)
        o.body(.9, 6.9, 11.4, 13.0, 3.0, color=wall, plinth_m=.8)
        slab(o, .7, 7.1, 11.3, 13.3, 4.7, 3.1, "#8a6a55")
        o.body(3.4, 6.5, 0, 1.2, 3.3, color=wall, plinth_m=.8)
        o.block(3.2, 6.7, -.2, 1.2, 3.3, 3.48, "#8a8174")                                # the deck over the porch
        for side, line, a, b in (("front", -.1, 3.3, 6.6), ("left", 3.3, -.1, 1.2), ("right", 6.6, -.1, 1.2)):
            for y in (3.95, 4.4):
                o.box(side, line, a, b, -.05, 0, y, y + .05, iron)
            for n in range(int((b - a) / .22) + 1):
                o.box(side, line, a + .22 * n, a + .22 * n + .03, -.05, 0, 3.48, 4.4, iron)
        o.block(3.75, 6.35, 1.4, 5.2, 4.6, 6.4, wall)                                     # the dormer over the porch
        slab(o, 3.5, 6.6, 1.05, 5.6, 6.3, 8.5, "#6f6257")
        for t in (3.76, 6.34):                                                            # its cheeks up to the slope of the roof
            _loft(o, "d", 1.45, 5.4, (t - .02 if t < 5 else t - .12, t + .12 if t < 5 else t + .02, 6.2, 6.45), (t - .02 if t < 5 else t - .12, t + .12 if t < 5 else t + .02, 6.2, 8.35), wall)
        panes(o, "front", 1.4, [(4.45, .75, 4.35, 5.75, 1), (5.65, .75, 4.35, 5.75, 1)], trim)
        leaf(o, "front", 1.4, 5.05, .5, 3.6, 5.75, "#6b4a35")
        o.box("front", 0, 3.75, 6.25, 0, .04, .95, 3.0, trim)                              # the glazing of the porch
        for a, b in ((3.85, 4.5), (5.5, 6.15)):
            pane(o, "front", 0, a, b, 1.1, 2.9, trim, panes=2)
        leaf(o, "front", 0, 5.0, .9, .35, 2.9, "#e3e1da")
        o.box("front", 0, 4.65, 5.35, 0, .12, 1.4, 2.8, GLASS)
        for t in (2.0, 8.2):
            pane(o, "front", 1.2, t - .85, t + .85, 1.5, 2.95, "#f3f2ec", panes=2, casing=trim)
            pane(o, "front", 1.2, t - .6, t + .6, 3.6, 4.05, "#f3f2ec", panes=2, casing=trim)
        flight(o, "front", 0, 4.3, 5.7, .35, .7, "#8f8b84", 2)
        for side, line in (("left", 0), ("right", 10.1)):
            panes(o, side, line, [(3.6, 1.2, 1.5, 2.9), (8.6, 1.2, 1.5, 2.9), (4.4, 1.0, 4.9, 6.1), (7.6, 1.0, 4.9, 6.1)])
        panes(o, "back", 13.0, [(3.9, 1.3, 1.3, 2.5)])
        panes(o, "back", 11.4, [(8.5, 1.3, 1.5, 2.9), (2.6, 1.2, 4.75, 5.85), (7.4, 1.2, 4.75, 5.85)])
        o.block(2.0, 2.8, 2.35, 3.1, 5.75, 6.55, "#55626a")                               # the roof light
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[2.0, 2.8, 5.8, 5.98], [2.0, 2.8, 6.45, 6.63]], caps=[True, True])
        stack(o, 4.3, 6.3, 8.0, 9.6, (.5, .5), "#8b5d4c")
        stack(o, 5.6, 6.3, 8.0, 9.8, (.7, .5), "#a59c8e")

    @draw("247397628", "the house stands 1.6 m nearer to the street, its eaves were 0.5 m too high; the yard side is one long shallow slope", keep=lambda b: b["rect_m"][3] < -1.85)
    def armii_krajowej_12(o, c):
        wall, roof, dark, pale = "#e8e8e6", "#69443b", "#57342e", "#d9d8d4"
        o.body(0, 10.1, .1, 7.6, 3.4, color=wall, pattern="timber", plinth_m=.45)
        ridged(o, 0, 10.1, [(.1, 3.5), (3.9, 7.1), (7.6, 3.5)], 3.4, wall, roof, ((5.3, 1.3), (5.3, 1.3)), .4, pattern="timber")
        o.body(2.6, 10.1, 7.6, 11.5, 5.0, color=wall, pattern="timber", plinth_m=.45)
        o.block(2.6, 10.1, 4.4, 7.6, 3.4, 5.6, wall)
        o.j.blocks[-1]["pattern"] = "timber"
        fold(o, 2.6, 10.1, [(4.2, 6.15), (11.5, 5.1)], 5.0, wall, roof, .3, pattern="timber")
        a, b, mid = 2.75, 7.25, 5.0
        fold(o, .05, 3.9, [(a, 4.7), (mid, 7.55), (b, 4.7)], 3.4, wall, roof, .3, axis="t", pattern="timber")
        o.body(2.55, 7.45, -1.6, .1, 3.0, color=wall, pattern="timber", plinth_m=.35)
        o.block(2.35, 7.65, -1.8, .1, 3.0, 3.16, pale)
        for t0, t1 in ((2.8, 4.3), (5.75, 7.25)):
            pane(o, "front", -1.6, t0, t1, 1.15, 2.75, dark, panes=3)
        leaf(o, "front", -1.6, 5.02, 1.25, .45, 2.8, dark, frame=wall)
        for t in (4.62, 5.02, 5.42):
            o.box("front", -1.6, t - .13, t + .13, 0, .13, 1.4, 2.65, GLASS)
        flight(o, "front", -1.6, 4.3, 5.75, .45, 1.2, "#a39d93", 4)
        o.rail("front", .1, 2.5, 7.5, 1.75, 3.16, "#4d4a48", .85, .25)
        for t in (2.5, 7.5):
            for y in (3.6, 4.0):
                o.block(t - .02, t + .02, -1.65, .1, y, y + .04, "#4d4a48")
        panes(o, "front", .05, [(3.75, .85, 3.75, 4.9, 1), (6.25, .85, 3.75, 4.9, 1)])
        leaf(o, "front", .05, 5.0, .65, 3.2, 5.0, W)
        o.box("front", .05, 4.8, 5.2, 0, .13, 3.95, 4.85, GLASS)
        panes(o, "front", .1, [(1.45, 1.05, 1.3, 2.75), (8.75, 1.05, 1.3, 2.75)])
        o.box("front", .1, 0, 10.1, 0, .03, 0, .45, "#784d43")
        panes(o, "left", 0, [(2.2, 1.0, 1.3, 2.7), (5.4, 1.0, 1.3, 2.7), (3.9, .9, 3.85, 5.0)])
        panes(o, "right", 10.1, [(2.2, 1.0, 1.3, 2.7), (6.2, 1.0, 1.3, 2.7), (9.4, 1.0, 1.3, 2.7), (3.9, .9, 3.85, 5.0), (8.6, 1.0, 3.6, 4.7)])
        panes(o, "back", 11.5, [(4.6, 1.2, 1.3, 2.7), (8.2, 1.2, 1.3, 2.7), (6.4, 1.2, 3.5, 4.7)])
        leaf(o, "back", 7.6, 1.4, .9, .45, 2.5, "#593c32")
        stack(o, 4.0, 4.1, 6.6, 8.0, (.75, .5), "#895b4e")
        stack(o, 8.4, 8.7, 5.2, 6.8, (1.1, .5), "#895b4e")

    @draw("245481816", "the eaves stood 0.8 m too high; the ends of the roof are clipped and a long lean-to runs into the yard")
    def nadrzeczna_10(o, c):
        wall, roof, pale = "#54403a", "#8d877d", "#cfc3a5"
        o.body(0, 10.1, 1.9, 10.0, 3.8, color=wall, pattern="timber", plinth_m=1.0)
        ridged(o, 0, 10.1, [(1.9, 3.95), (6.1, 7.75), (10.0, 4.0)], 3.8, wall, roof, ((5.6, 1.5), (5.6, 1.5)), .45, pattern="timber")
        o.block(2.55, 7.55, 2.4, 6.0, 3.8, 6.2, "#73463a")                                 # the wide dormer behind its deck
        o.j.blocks[-1]["pattern"] = "timber"
        fold(o, 2.55, 7.55, [(2.4, 6.3), (6.1, 7.75)], 6.2, "#73463a", "#6b5c50", .3, pattern="timber")
        o.body(2.2, 5.9, 10.0, 14.2, 4.1, color=wall, pattern="timber", plinth_m=.6)
        o.block(2.2, 5.9, 7.2, 10.0, 3.8, 5.9, wall)
        o.j.blocks[-1]["pattern"] = "timber"
        fold(o, 2.2, 5.9, [(6.8, 7.45), (14.2, 4.2)], 4.1, wall, "#a39a8c", .25, pattern="timber")
        o.body(2.85, 7.25, 0, 1.9, 3.7, color="#6b5548", pattern="timber", plinth_m=1.0)
        for side, line, a, b in (("front", 0, 2.8, 7.3), ("left", 2.85, 0, 1.9), ("right", 7.25, 0, 1.9)):
            o.box(side, line, a, b, 0, .09, -.1, 1.0, pale)
        o.block(2.7, 7.4, -.2, 2.4, 3.75, 3.92, "#774d41")
        o.box("front", 0, 4.75, 5.35, .08, .13, .1, .9, "#5d8aa4")
        k.bush(o, 1.3, .9, 1.0, 2.3, "#5a3a38")
        panes(o, "front", 0, [(5.6, 1.1, 1.75, 3.3, 2)])
        panes(o, "front", 1.9, [(1.6, 1.2, 1.6, 2.95), (8.8, 1.1, 1.75, 3.15)])
        o.rail("front", 0, 2.8, 7.3, .1, 3.92, "#34302e", .95, .9)
        for t in (2.8, 7.3):
            o.block(t - .03, t + .03, -.1, 2.3, 4.84, 4.9, "#34302e")
        panes(o, "front", 2.4, [(4.0, .85, 4.55, 5.95, 1), (5.05, .85, 4.05, 5.95, 1), (6.1, .85, 4.55, 5.95, 1)])
        panes(o, "left", 0, [(4.0, 1.0, 1.6, 2.95), (7.6, 1.0, 1.6, 2.95), (6.1, 1.0, 4.15, 5.35)])
        panes(o, "right", 10.1, [(4.0, 1.0, 1.6, 2.95), (7.6, 1.0, 1.6, 2.95), (6.1, 1.0, 4.15, 5.35)])
        leaf(o, "right", 5.9, 11.4, .9, .6, 2.6, "#593e32")
        panes(o, "back", 14.2, [(4.0, 1.2, 1.5, 2.8)])
        panes(o, "back", 10.0, [(8.0, 1.2, 1.6, 2.95)])
        stack(o, 3.6, 8.0, 6.6, 8.4, (.9, .5), "#8d8468")

    @draw("247404182", "the middle gable 1.2 m too high, the upper storey runs across the whole front and the yard side falls nearly to the ground floor", keep=lambda b: b["rect_m"][3] < -2.45)
    def partyzantow_28(o, c):
        wall, roof, frame, iron, pale = "#c9d0bf", "#4d5650", "#f1efe8", "#2f3033", "#e6e8df"
        a, b = .6, 12.5
        o.body(a, b, -.3, 7.7, 3.4, color=wall, pattern="timber", plinth_m=.5)
        o.block(a, b, -.3, 4.0, 3.4, 5.6, wall)                                            # the upper storey to the street
        o.j.blocks[-1]["pattern"] = "timber"
        fold(o, a, b, [(-.3, 5.75), (2.6, 6.85), (3.8, 8.05), (7.7, 3.95)], 3.4, wall, roof, .35, pattern="timber")
        for t0, t1 in ((a - .35, 3.3), (9.4, b + .35)):                                     # the narrow roof between the storeys
            slab(o, t0, t1, -1.0, -.3, 3.05, 3.5, roof)
        g0, g1, mid = 3.3, 9.4, 6.35
        fold(o, -.55, 3.7, [(g0, 5.75), (mid, 7.95), (g1, 5.75)], 3.4, wall, roof, .4, axis="t", pattern="timber")
        o.body(4.0, 8.7, -2.1, -.3, 3.1, color=wall, plinth_m=.5)
        o.block(3.75, 8.95, -2.35, -.3, 3.1, 3.3, pale)
        o.rail("front", -.3, 3.85, 8.85, 1.95, 3.3, iron, .95, .2)
        for t in (3.85, 8.85):
            for y in (3.8, 4.25):
                o.block(t - .02, t + .02, -2.25, -.3, y, y + .04, iron)
        panes(o, "front", -2.1, [(4.75, 1.2, 1.1, 2.75, 3), (7.95, 1.2, 1.1, 2.75, 3)], frame)
        leaf(o, "front", -2.1, 6.35, 1.35, .5, 2.8, frame)
        for t in (6.02, 6.68):
            o.box("front", -2.1, t - .22, t + .22, 0, .13, 1.2, 2.65, GLASS)
        flight(o, "front", -2.1, 5.6, 7.1, .5, .9, "#b5b2aa", 3)
        panes(o, "front", -.55, [(4.85, 1.1, 3.85, 5.35, 2), (7.85, 1.1, 3.85, 5.35, 2)], frame)
        leaf(o, "front", -.55, 6.35, .95, 3.4, 5.35, frame)
        o.box("front", -.55, 6.05, 6.65, 0, .13, 3.8, 5.2, GLASS)
        panes(o, "front", -.3, [(1.9, .8, 4.1, 5.05, 1), (11.0, .8, 4.1, 5.05, 1), (2.1, 1.2, 1.35, 2.75), (10.9, 1.2, 1.35, 2.75)], frame)
        for side, line in (("left", a), ("right", b)):
            panes(o, side, line, [(1.8, 1.1, 1.35, 2.75), (5.4, 1.1, 1.35, 2.75), (2.0, 1.0, 4.1, 5.3)], frame)
        panes(o, "back", 7.7, [(3.0, 1.2, 1.35, 2.75), (9.6, 1.2, 1.35, 2.75)], frame)
        leaf(o, "back", 7.7, 6.4, .95, .5, 2.6, "#6a5a4a")
        stack(o, 8.5, 3.0, 6.8, 8.9, (.9, .6), "#845044")

    @draw("247397614", "the house is a metre wider to the right and its rear wing, as high as the front, was drawn as a low flat annexe", keep=lambda b: b["rect_m"][3] < -1.3)
    def armii_krajowej_7(o, c):
        wall, roof, pale = "#6a3836", "#6d706c", "#8a9a8e"
        o.body(-.1, 8.8, 2.4, 7.2, 3.9, color=wall, pattern="timber", plinth_m=.4)
        fold(o, -.1, 8.8, [(2.4, 4.0), (5.0, 6.45), (7.2, 4.2)], 3.9, wall, roof, .35, pattern="timber")
        o.block(2.6, 6.5, 2.45, 4.6, 3.9, 5.2, wall)
        o.j.blocks[-1]["pattern"] = "timber"
        slab(o, 2.35, 6.75, 2.1, 4.9, 5.2, 6.35, roof)
        for t in (2.62, 6.48):
            _loft(o, "d", 2.5, 4.8, (t - .02 if t < 5 else t - .1, t + .1 if t < 5 else t + .02, 5.0, 5.3), (t - .02 if t < 5 else t - .1, t + .1 if t < 5 else t + .02, 5.0, 6.25), wall)
        o.body(-.3, 8.5, 7.2, 13.4, 3.3, color=wall, pattern="timber", plinth_m=.4)
        fold(o, 6.0, 13.4, [(-.3, 3.4), (3.95, 6.5), (8.5, 3.35)], 3.3, wall, "#5c5f5b", .35, axis="t", pattern="timber")
        o.body(2.4, 5.2, 0, 2.4, 2.3, color=wall, pattern="timber", plinth_m=.4)
        slab(o, 2.2, 5.4, -.25, 2.5, 2.35, 2.55, pale)
        panes(o, "front", 0, [(3.2, 1.0, 1.0, 2.1)])
        leaf(o, "front", 0, 4.45, .9, .4, 2.2, "#593c32")
        flight(o, "front", 0, 3.9, 5.0, .4, .6, "#a5a198", 2)
        panes(o, "front", 2.45, [(3.6, 1.0, 4.05, 5.05), (5.5, 1.0, 4.05, 5.05)])
        panes(o, "front", 2.4, [(1.2, 1.1, 1.3, 2.7), (7.0, 1.1, 1.3, 2.7)])
        for side, line in (("left", -.1), ("right", 8.8)):
            panes(o, side, line, [(4.8, 1.1, 1.3, 2.7), (4.95, .8, 4.2, 5.2)])
        for side, line in (("left", -.3), ("right", 8.5)):
            panes(o, side, line, [(8.9, 1.1, 1.3, 2.6), (11.6, 1.1, 1.3, 2.6)])
        panes(o, "back", 13.4, [(1.8, 1.2, 1.3, 2.7), (6.4, 1.2, 1.3, 2.7), (3.95, 1.1, 3.9, 5.2)])
        stack(o, 5.2, 6.4, 5.4, 7.6, (.6, .5), "#895b4e")
        stack(o, 4.3, 11.4, 6.2, 7.5, (.5, .7), "#895b4e")

    @draw("247017970", "the front wall stands 1.6 m further back behind a glazed veranda, which was not drawn", keep=lambda b: b["rect_m"][3] < -1.3)
    def nowomiejska_98(o, c):
        wood, roof, frame, red = "#b5873c", "#8f8d88", "#f0efeb", "#8a4a3a"
        o.body(0, 10.5, 1.6, 9.6, 3.35, color=wood, pattern="timber", plinth_m=.4)
        ridged(o, 0, 10.5, [(1.6, 3.5), (5.5, 7.35), (9.6, 3.45)], 3.35, wood, roof, ((5.5, 1.5), (5.5, 1.5)), .5, pattern="timber")
        o.box("front", 1.55, -.5, 11.0, .3, .5, 3.0, 3.16, red)                             # the red board under the eaves
        o.body(3.1, 7.6, -.4, 1.6, 2.65, color=wood, pattern="timber_upright", plinth_m=.45)
        for side, line, a, b in (("front", -.4, 3.1, 7.6), ("left", 3.1, -.4, 1.6), ("right", 7.6, -.4, 1.6)):
            o.box(side, line, a, b, 0, .09, 0, .45, "#e6e2d8")
        slab(o, 2.9, 7.8, -.75, 1.7, 2.7, 3.15, "#b0604a")
        o.box("front", -.4, 3.2, 7.5, 0, .05, 1.35, 2.6, wood)
        for n in range(4):
            pane(o, "front", -.4, 3.3 + 1.05 * n, 4.23 + 1.05 * n, 1.45, 2.5, frame, panes=3)
        for side, line in (("left", 3.1), ("right", 7.6)):
            pane(o, side, line, -.2, 1.2, 1.45, 2.5, frame, panes=3)
        panes(o, "front", 1.6, [(1.7, 1.1, 1.3, 2.7), (9.1, 1.1, 1.3, 2.7)], frame)
        o.block(9.6, 10.3, .1, 1.1, 0, .2, "#9a958c")
        for side, line in (("left", 0), ("right", 10.5)):
            panes(o, side, line, [(3.6, 1.1, 1.3, 2.7), (7.6, 1.1, 1.3, 2.7), (5.5, 1.0, 3.9, 5.1)], frame)
        panes(o, "back", 9.6, [(2.6, 1.1, 1.3, 2.7), (7.9, 1.1, 1.3, 2.7)], frame)
        leaf(o, "back", 9.6, 5.2, .95, .4, 2.5, "#6b4a35")
        stack(o, 5.3, 5.5, 6.8, 8.1, (1.0, .55), "#b5694c")

    @town("250081602", "the attic storey stood 0.9 m too high on the roof and ended half way, the rear wing was as high as the house")
    def lazienna_44(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        gone = lambda b: b["from_m"] > 8.6 and b["rect_m"][2] < 1  # noqa: E731
        p["blocks"] = [b for b in p["blocks"] if not gone(b) or b["rect_m"][3] <= 0 and b["to_m"] < 8.7]
        p["eave_m"] = 8.5
        p["roof"]["parts"][0].update(rect_m=[0, 8.45, 0, 9.7], ridge_m=10.35)
        p["annexes"] = [dict(rect_m=[2.7, 8.6, 9.7, 11.5], height_m=6.7), dict(rect_m=[2.7, 8.6, 11.5, 12.9], height_m=3.3)]
        p["blocks"] += [_box(1.0, 6.6, .75, 9.0, 8.45, 9.9, wall),
                        _box(.75, 6.85, .4, 4.9, 9.87, 10.55, roof, shape="loft", axis="d", ends_m=[[.75, 6.85, 9.87, 10.02], [.75, 6.85, 10.4, 10.55]], caps=[True, True]),
                        _box(.75, 6.85, 4.9, 9.4, 9.87, 10.55, roof, shape="loft", axis="d", ends_m=[[.75, 6.85, 10.4, 10.55], [.75, 6.85, 9.87, 10.02]], caps=[True, True])]
        for t in (1.05, 6.55):                                                            # the cheeks under the two slopes
            for d0, d1, y0, y1 in ((.8, 4.9, 9.95, 10.45), (4.9, 8.95, 10.45, 9.95)):
                p["blocks"].append(_box(t - .05, t + .05, d0, d1, 9.8, 10.45, wall, shape="loft", axis="d", ends_m=[[t - .05, t + .05, 9.8, y0], [t - .05, t + .05, 9.8, y1]], caps=[True, True]))
        for t in (2.2, 3.85, 5.5):
            p["blocks"] += [_box(t - .72, t + .72, .7, .75, 8.75, 9.75, "#f1efe8"), _box(t - .62, t + .62, .67, .75, 8.85, 9.65, "#8fa59a")]

    @draw("244872037", "both roofs 1 m too high and the two houses divided 0.8 m too far to the right: the gateway belongs to the left end of the right one", keep=lambda b: False)
    def rynek_30(o, c):
        white, pebble, grey, rust, wood, iron, brick = "#efeeea", "#b3a48e", "#4c4f52", "#8a5a44", "#6a4636", "#8d8f92", "#865045"
        m, far, top = 6.2, 13.4, 11.1
        o.body(0, m, 0, far, 6.9, color=white, plinth_m=.5)
        o.body(m, 14.2, 0, far, 6.9, color=pebble, plinth_m=.5)
        o.body(0, 4.75, far, 19.5, 8.3, color=white, plinth_m=.5)
        o.body(9.45, 14.2, far, 18.6, 8.5, color=pebble, plinth_m=.5)
        o.body(9.45, 14.2, 18.6, 21.5, 6.5, color=pebble, plinth_m=.5)
        slopes(o, 0, m, [(0, 7.0), (6.2, top), (far, 9.7)], 6.9, white, grey, (.1, 0), (.35, .1))
        slopes(o, m, 14.2, [(3.0, 9.95), (6.4, top), (far, 9.5)], 6.9, pebble, rust, (0, .1), (0, .15))
        slopes(o, 0, 4.75, [(far, 9.7), (19.5, 8.5)], 8.3, white, "#c9cbca", (.1, .1), (0, .3))
        slopes(o, 9.45, 14.2, [(far, 9.5), (18.6, 8.65)], 8.5, pebble, "#8d7a70", (.1, .1), (0, .1))
        o.block(9.35, 14.3, 18.6, 21.7, 6.5, 6.68, "#a9a5a0")
        o.block(m, 14.2, 0, 3.0, 6.9, 7.12, "#9a8f84")                                     # the terrace on the roof, its rail and the sheet over it
        o.box("front", 0, m, 14.2, 0, .3, 6.82, 7.1, "#5d4a40")
        for t0 in (7.0, 8.7, 10.4, 12.1):
            for (a, y), (b, z) in (((t0, 7.2), (t0 + 1.7, 7.95)), ((t0, 7.95), (t0 + 1.7, 7.2))):
                _loft(o, "t", a, b, (.12, .2, y - .05, y + .05), (.12, .2, z - .05, z + .05), wood)
        o.block(7.0, 13.9, .1, .22, 7.95, 8.08, wood)
        o.block(7.0, 13.9, .1, .22, 7.1, 7.2, wood)
        posts(o, [(t, .2) for t in (7.05, 9.3, 11.6, 13.85)], 7.1, 9.05, wood, .13)
        slab(o, 6.95, 14.0, -.1, 3.1, 9.05, 9.95, "#6f4a3a")
        panes(o, "front", 3.0, [(8.8, 1.2, 7.7, 9.1), (12.0, 1.0, 7.15, 9.2)], wood)
        o.block(1.2, 5.8, 1.2, 5.2, 6.9, 8.95, "#54575a")                                   # the glazed dormer on the left
        slopes(o, 1.2, 5.8, [(1.2, 9.05), (5.0, 10.25)], 8.9, "#54575a", "#43474b", (.15, .15), (.3, 0))
        for n in range(4):
            pane(o, "front", 1.2, 1.35 + 1.1 * n, 2.33 + 1.1 * n, 7.95, 8.85, "#c9cbca", panes=2)
        o.box("front", 0, 0, m, 0, .12, 6.55, 6.85, "#deddd6")
        o.box("front", 0, 0, m, 0, .03, 0, .5, brick)
        for t in (2.95, 4.6):
            leaf(o, "front", 0, t, 1.05, 4.35, 6.35, W)
            o.box("front", 0, t - .4, t + .4, 0, .12, 4.6, 6.2, GLASS)
        balcony(o, 0, 1.6, 5.4, 1.0, 4.3, "#b9b4aa", iron, .95, .22)
        leaf(o, "front", 0, 2.4, 1.1, .4, 2.9, "#4d3a30")
        pane(o, "front", 0, 3.3, 5.1, .75, 2.95, W, panes=2)
        pane(o, "front", 0, .5, 1.5, .75, 2.95, W, panes=1)
        flight(o, "front", 0, 1.3, 3.3, .4, .8, "#92564a", 2)
        o.box("front", 0, 6.45, 8.45, 0, .05, 0, 2.55, "#3a3230")                            # the gateway
        o.box("front", 0, 6.3, 6.45, 0, .08, 0, 2.7, brick)
        o.box("front", 0, 8.45, 8.6, 0, .08, 0, 2.7, brick)
        o.box("front", 0, 6.3, 8.6, 0, .08, 2.55, 2.75, brick)
        o.box("front", 0, 8.6, 14.2, 0, .05, 0, .75, "#8f857a")
        o.box("front", 0, m, 14.2, 0, .04, 3.35, 3.6, "#9a6a58")
        pane(o, "front", 0, 9.3, 11.0, .9, 2.9, W, panes=2)
        leaf(o, "front", 0, 11.85, 1.0, .25, 2.85, W)
        o.box("front", 0, 11.45, 12.25, 0, .12, .6, 2.7, GLASS)
        panes(o, "front", 0, [(7.35, 1.3, 4.75, 6.1, 2), (9.85, 1.2, 4.75, 6.1, 2)])
        leaf(o, "front", 0, 11.6, 1.05, 4.0, 6.15, W)
        o.box("front", 0, 11.2, 12.0, 0, .12, 4.2, 6.0, GLASS)
        balcony(o, 0, 8.8, 12.9, 1.0, 3.95, "#8f7a6a", "#5d4a40", .95, .22)
        o.box("front", 0, m - .05, m + .05, 0, .1, 0, 6.8, "#4d4a48")
        panes(o, "back", 19.5, [(2.4, 1.1, 1.3, 2.8), (2.4, 1.1, 4.6, 6.1)])
        panes(o, "back", 21.5, [(11.8, 1.1, 1.3, 2.7), (11.8, 1.1, 4.2, 5.6)])
        panes(o, "back", far, [(7.1, 1.1, 4.6, 6.1), (7.1, 1.1, 1.3, 2.8)])
        stack(o, 4.2, 7.2, 10.6, 12.4, (.7, .5), "#8a5a4a")
        stack(o, 9.0, 7.4, 10.6, 12.3, (1.4, .5), "#8a5a4a")

    @draw("237779635", "a flat hipped roof drawn over the whole outline: the house is narrower, its roof ends in a gable to the street and in a hip to the yard, low roofs run along both sides", keep=lambda b: b["rect_m"][3] < -3)
    def wybickiego_48(o, c):
        wall, roof, light, frame, stone = "#e3cf9a", "#795144", "#9f6553", "#6a423b", "#a5907a"
        a, b, mid = 1.8, 10.7, 6.3
        o.body(a, b, .2, 9.9, 7.5, color=wall, plinth_m=1.1)
        ridged(o, .2, 9.9, [(a, 8.1), (mid, 10.2), (b, 7.75)], 7.5, wall, roof, (None, (8.0, 4.0)), .6, axis="t")
        panes(o, "front", .2, [(7.8, 1.25, 5.2, 6.6), (9.6, 1.0, 5.2, 6.6), (3.2, 1.3, 5.4, 6.6), (6.3, 1.0, 8.2, 9.2), (7.8, 1.25, 1.9, 3.3), (9.6, 1.0, 1.9, 3.3)], frame)
        leaf(o, "front", .2, 3.6, 1.05, 1.15, 3.3, frame)
        o.body(-.3, 5.4, -2.0, .2, 1.1, color=stone, plinth_m=.4)                            # the porch before the left half
        slab(o, -.6, 5.7, -2.45, .3, 3.5, 5.2, light)
        posts(o, [(-.1, -1.85), (2.4, -1.85), (5.2, -1.85)], 1.1, 3.6, frame)
        o.rail("front", -1.9, -.2, 2.4, 0, 1.1, "#4d4a48", .95, .25)
        flight(o, "front", -2.0, 2.6, 4.6, 1.1, 1.2, stone, 4)
        o.body(-.1, a, .2, 10.4, 3.4, color=wall, plinth_m=1.1)                              # the stairs along the left wall under a roof that rises with them
        slab(o, -.4, a + .05, .2, 7.4, 3.6, 5.75, light)
        slab(o, -.4, a + .05, 7.4, 10.7, 5.75, 5.6, light)
        for d0, d1, y0, y1 in ((.2, 7.4, 3.6, 5.75), (7.4, 10.4, 5.75, 5.65)):
            _loft(o, "d", d0, d1, (-.1, a, 3.3, y0), (-.1, a, 3.3, y1), wall)
        slab(o, b, 13.4, -.2, 7.2, 4.0, 4.4, light)                                          # the roof over the terrace on the right
        o.j.blocks[-1].update(axis="t", ends_m=[[-.2, 7.2, 4.5, 4.62], [-.2, 7.2, 3.4, 3.52]])
        posts(o, [(13.1, .1), (13.1, 3.5), (13.1, 6.9)], 0, 3.45, frame)
        o.body(b, 13.2, 0, 7.0, .9, color=stone, plinth_m=.4)
        panes(o, "right", b, [(2.6, 1.2, 5.2, 6.6), (7.4, 1.2, 5.2, 6.6), (5.0, 1.2, 1.9, 3.3)], frame)
        panes(o, "left", a, [(3.0, 1.0, 6.0, 7.1), (8.2, 1.0, 6.2, 7.1)], frame)
        panes(o, "left", -.1, [(8.8, 1.0, 1.9, 3.2), (4.0, .9, 1.9, 2.9)], frame)
        panes(o, "back", 9.9, [(t, 1.2, y, y + 1.4) for t in (4.0, 8.4) for y in (1.9, 5.2)], frame)
        stack(o, 6.4, 7.7, 8.4, 10.9, (.5, 1.3), "#cdb06a")
        o.skylights = []

    @draw("439609685", "the dormer stood 1.7 m too far to the right and 0.7 m too high, the walls came out to the edge of the porch", keep=lambda b: b["rect_m"][3] < -1.3)
    def zygmuntowska_22a(o, c):
        wall, roof, frame, iron = "#e3e2df", "#3d4349", "#f1efe8", "#34302e"
        o.body(0, 10.3, 1.6, 10.0, 3.6, color=wall, plinth_m=.4)
        fold(o, 0, 10.3, [(1.6, 3.75), (5.8, 8.0), (10.0, 3.7)], 3.6, wall, roof, .35)
        o.body(0, 3.1, 10.0, 12.1, 2.7, color=wall, plinth_m=.4)
        fold(o, 0, 3.1, [(9.6, 3.75), (12.1, 2.85)], 2.7, wall, roof, .25)
        o.block(2.5, 7.6, 1.65, 5.6, 3.6, 6.0, "#dcdbd8")
        fold(o, 2.5, 7.6, [(1.65, 6.1), (5.8, 7.95)], 6.0, "#dcdbd8", roof, .3)
        o.body(3.2, 7.2, 0, 1.6, 3.0, color=wall, plinth_m=.4)
        o.block(3.0, 7.4, -.15, 1.65, 3.0, 3.18, "#a5a8ac")
        o.rail("front", 0, 3.1, 7.3, .05, 3.18, iron, .95, .3)
        for t in (3.1, 7.3):
            for y in (3.65, 4.1):
                o.block(t - .02, t + .02, -.05, 1.65, y, y + .04, iron)
        panes(o, "front", 1.65, [(3.45, .95, 4.3, 5.6), (6.6, .95, 4.3, 5.6)], frame)
        leaf(o, "front", 1.65, 5.05, .95, 3.25, 5.6, frame)
        o.box("front", 1.65, 4.72, 5.38, 0, .12, 3.6, 5.45, GLASS)
        panes(o, "front", 1.6, [(1.65, 1.4, .95, 2.3), (8.75, 1.7, .95, 2.3, 2)], frame)
        panes(o, "front", 0, [(4.3, 1.0, .95, 2.3)], frame)
        leaf(o, "front", 0, 6.2, .95, .3, 2.4, "#593d30")
        flight(o, "front", 0, 5.6, 6.8, .3, .6, "#a5a198", 2)
        panes(o, "right", 10.3, [(3.6, 1.1, .95, 2.3), (7.6, 1.1, .95, 2.3), (5.9, 1.0, 4.2, 5.6)], frame)
        panes(o, "back", 10.0, [(5.2, 1.2, .95, 2.3), (8.4, 1.2, .95, 2.3)], frame)
        stack(o, 5.9, 6.0, 7.2, 8.9, (1.1, .5), "#845044")

    @draw("440049825", "the ridge 1 m too low and 2 m too near to the street; beside the cross gable the front wall stands 2 m back", keep=lambda b: b["rect_m"][3] < -1.3 or b["rect_m"][0] == 11.2 and b["rect_m"][1] > 14 or b["rect_m"][0] > 11.25)
    def rajgrodzka_105(o, c):
        wall, pale, roof, frame, door = "#e0d8c4", "#ecebe4", "#565b5c", "#f0efeb", "#6a4a3a"
        o.body(-.6, 10.4, 2.3, 11.1, 4.6, color=wall, plinth_m=.4)
        fold(o, -.6, 10.4, [(2.3, 4.75), (7.1, 9.75), (11.1, 5.85)], 4.6, wall, roof, .4)
        o.body(4.4, 10.5, .2, 2.3, 4.6, color=pale, plinth_m=.4)
        fold(o, .2, 6.0, [(4.4, 5.35), (7.4, 8.4), (10.5, 5.35)], 4.6, pale, roof, .4, axis="t")
        slab(o, 4.4, 10.5, -.85, .2, 3.4, 3.5, "#cfc9ba")
        o.rail("front", .2, 4.5, 10.4, .95, 3.6, "#4d4a48", .95, .3)
        leaf(o, "front", .2, 6.2, .9, 3.65, 5.7, door)
        panes(o, "front", .2, [(8.4, 1.7, 4.4, 5.75, 2), (7.4, .8, 6.6, 7.4, 1), (6.6, 1.8, 1.15, 2.65, 3), (9.2, 1.3, 1.15, 2.65, 2)], frame)
        panes(o, "front", 2.3, [(1.0, 1.4, 1.15, 2.65)], frame)
        leaf(o, "front", 2.3, 3.4, 1.0, .4, 2.6, door)
        flight(o, "front", 2.3, 2.7, 4.2, .4, .8, "#9a958c", 2)
        for side, line in (("left", -.6), ("right", 10.4)):
            panes(o, side, line, [(4.4, 1.2, 1.15, 2.55), (8.8, 1.2, 1.15, 2.55), (7.0, 1.0, 5.0, 6.4)], frame)
        panes(o, "back", 11.1, [(1.8, 1.2, 1.15, 2.55), (8.4, 1.2, 1.15, 2.55), (5.0, .8, 1.6, 2.5, 1)], frame)
        stack(o, 9.0, 6.0, 7.6, 10.4, (.6, 1.1), "#3f4446")

    @draw("250100620", "a plain gabled roof drawn where both ends are clipped, the dormer too wide and too high, the yard side 0.4 m too short", keep=lambda b: b["rect_m"][3] < -.2)
    def kwasna_41(o, c):
        wall, roof, frame, wood, post, tread = "#d5d5d2", "#465057", "#f1efe8", "#6b4a3f", "#55504e", "#ab6b57"
        o.body(0, 11.9, 1.7, 12.2, 3.6, color=wall, plinth_m=.4)
        ridged(o, 0, 11.9, [(1.7, 3.85), (7.0, 8.25), (12.2, 3.75)], 3.6, wall, roof, ((5.9, 2.3), (5.9, 2.3)), .5)
        a, b, mid = 3.55, 8.0, 5.65
        o.block(a, b, 2.2, 6.0, 3.6, 6.4, wall)
        ridged(o, 2.2, 6.9, [(a, 6.45), (mid, 7.95), (b, 6.45)], 6.4, wall, roof, ((6.45, 1.6), None), .5, axis="t")
        o.block(a - .35, b + .35, -.05, 2.2, 3.3, 3.55, wood)
        for side, line, u, v in (("front", 0, a - .3, b + .3), ("left", a - .3, 0, 2.2), ("right", b + .3, 0, 2.2)):
            for y in (3.62, 4.5):
                o.box(side, line, u, v, -.04, .02, y, y + .06, wood)
            for n in range(int((v - u) / .2) + 1):
                o.box(side, line, u + .2 * n, u + .2 * n + .04, -.03, .01, 3.62, 4.5, wood)
        posts(o, [(a + .1, .25), (b - .1, .25)], 0, 3.3, post, .36)
        panes(o, "front", 2.2, [(4.35, .85, 4.6, 6.1, 1), (7.2, .85, 4.6, 6.1, 1)], frame)
        leaf(o, "front", 2.2, 5.75, 1.0, 3.6, 6.1, frame)
        o.box("front", 2.2, 5.4, 6.1, 0, .12, 4.0, 5.95, GLASS)
        panes(o, "front", 1.7, [(2.4, 1.3, 1.2, 2.7, 2), (9.4, 1.4, 1.2, 2.7, 2)], frame)
        leaf(o, "front", 1.7, 5.75, 1.05, .45, 2.65, frame)
        flight(o, "front", 1.7, 4.8, 6.7, .45, 1.0, tread, 3)
        for side, line in (("left", 0), ("right", 11.9)):
            panes(o, side, line, [(4.2, 1.2, 1.2, 2.6), (9.6, 1.2, 1.2, 2.6), (7.0, 1.1, 4.1, 5.4)], frame)
        o.body(3.0, 6.9, 12.2, 13.7, 3.0, color=wall, plinth_m=.4)
        slab(o, 2.8, 7.1, 12.1, 14.0, 3.45, 3.1, roof)
        panes(o, "back", 13.7, [(4.9, 1.4, 1.2, 2.5)], frame)
        panes(o, "back", 12.2, [(1.5, 1.2, 1.2, 2.6), (9.6, 1.2, 1.2, 2.6)], frame)
        stack(o, 8.1, 7.1, 7.4, 9.1, (1.1, .5), "#54585c")

    @draw("246795336", "one plain roof over the whole plan: to the yard there is a cross gable on the left and a long shallow slope on the right; the dormer 0.4 m too high", keep=lambda b: b["rect_m"][3] < -1.3)
    def nadrzeczna_134(o, c):
        wall, roof, grey, frame = "#d9d3bf", "#583c37", "#b5b0a3", "#f1efe8"
        o.body(0, 11.2, 2.1, 9.8, 3.2, color=wall, pattern="timber", plinth_m=.3)
        slopes(o, 0, 5.3, [(2.1, 3.35), (5.5, 6.35), (9.0, 3.3)], 3.2, wall, roof, (.35, 0), (.4, 0), pattern="timber")
        slopes(o, 5.3, 11.2, [(2.1, 3.35), (5.5, 6.35), (8.2, 4.05), (12.6, 3.15)], 3.1, wall, roof, (0, .35), (.4, .3), pattern="timber")
        o.body(5.3, 11.2, 9.8, 12.6, 3.0, color=wall, pattern="timber", plinth_m=.3)
        o.body(1.4, 5.3, 9.8, 11.9, 3.2, color=wall, pattern="timber", plinth_m=.3)
        slopes(o, 6.6, 11.9, [(1.4, 3.35), (3.5, 5.05), (5.6, 3.35)], 3.2, wall, roof, (0, .35), (.3, 0), axis="t", pattern="timber")
        o.block(2.9, 7.6, 2.3, 5.3, 3.2, 5.35, grey)
        fold(o, 2.9, 7.6, [(2.3, 5.4), (5.5, 6.4)], 5.3, grey, roof, .3)
        panes(o, "front", 2.3, [(5.15, 1.0, 4.1, 5.05, 1)], frame)
        o.body(3.3, 7.6, 0, 2.1, 2.6, color="#c9b89c", plinth_m=.1)
        slab(o, 3.1, 7.8, -.3, 2.3, 2.62, 3.25, "#a9b5bb")
        leaf(o, "front", 0, 3.75, .8, .1, 2.35, frame)
        panes(o, "front", 2.1, [(1.35, .95, 1.0, 2.5)], frame)
        o.box("front", 2.1, 1.9, 2.4, 0, .08, 1.0, 2.5, "#a4614e")
        panes(o, "front", 2.1, [(9.5, 1.0, 1.0, 2.4)], frame)
        panes(o, "left", 0, [(4.0, 1.0, 1.0, 2.4), (7.6, 1.0, 1.0, 2.4), (5.5, .8, 3.8, 4.8)], frame)
        panes(o, "right", 11.2, [(4.0, 1.0, 1.0, 2.4), (8.0, 1.0, 1.0, 2.4), (5.5, .8, 3.8, 4.8)], frame)
        panes(o, "back", 11.9, [(3.4, 1.1, 1.0, 2.4)], frame)
        panes(o, "back", 12.6, [(7.2, 1.0, 1.0, 2.3), (9.8, 1.0, 1.0, 2.3)], frame)
        stack(o, 6.5, 5.6, 5.6, 7.1, (1.0, .5), "#6b6662")

    @draw("247403656", "the front eaves 1.2 m too high, the dormer as wide as half the house and a metre too high; the yard side is long and shallow", keep=lambda b: b["rect_m"][3] < -1.3)
    def partyzantow_20(o, c):
        wall, roof, frame, brown = "#683f3b", "#5f4844", "#f1efe8", "#4d3029"
        top = (6.2, 7.7)
        o.body(0, 10.5, 2.2, 10.4, 3.6, color=wall, pattern="timber", plinth_m=.5)
        slopes(o, 0, 8.8, [(2.2, 3.75), top, (10.4, 6.15)], 3.6, wall, roof, (.05, 0), (.4, .35), pattern="timber")
        slopes(o, 8.8, 10.5, [(2.2, 3.75), top, (12.4, 3.2)], 3.1, wall, roof, (0, .3), (.4, .3), pattern="timber")
        o.body(7.0, 10.5, 10.4, 12.4, 3.1, color=wall, pattern="timber", plinth_m=.5)
        a, b, mid = 3.35, 6.75, 5.05
        o.block(a, b, 2.35, 5.0, 3.6, 5.6, wall)
        o.j.blocks[-1]["pattern"] = "timber"
        ridged(o, 2.35, 5.9, [(a, 5.65), (mid, 7.55), (b, 5.65)], 5.6, wall, roof, ((6.1, .9), None), .35, axis="t", pattern="timber")
        for t in (4.15, 5.05, 5.95):
            pane(o, "front", 2.35, t - .4, t + .4, 4.45, 5.45, "#7a5a4a", panes=1)
        o.body(3.3, 6.9, 0, 2.2, 3.15, color=wall, pattern="timber", plinth_m=.5)
        o.block(3.05, 7.15, -.25, 2.3, 3.15, 3.35, brown)
        for y in (3.5, 3.75, 4.0):
            o.box("front", 0, 3.1, 7.1, .12, .18, y, y + .16, brown)
            for t in (3.1, 7.05):
                o.block(t, t + .05, -.18, 2.2, y, y + .16, brown)
        panes(o, "front", 0, [(5.1, 1.7, 1.3, 2.75, 2)], frame)
        panes(o, "front", 2.2, [(.75, .6, 1.3, 2.7, 1), (8.5, 1.4, 1.3, 2.75, 2)], frame)
        panes(o, "right", 10.5, [(4.4, 1.1, 1.3, 2.7), (8.6, 1.1, 1.3, 2.7), (6.2, 1.0, 4.3, 5.6)], frame)
        panes(o, "back", 10.4, [(1.8, 1.2, 1.3, 2.7), (5.0, 1.2, 1.3, 2.7), (2.6, 1.2, 4.3, 5.5), (5.6, 1.2, 4.3, 5.5)], frame)
        leaf(o, "back", 12.4, 8.6, .95, .5, 2.6, "#593e32")
        stack(o, .9, 5.7, 7.0, 8.9, (.6, .5), "#85534a")
        stack(o, 5.1, 6.6, 7.2, 8.7, (.9, .5), "#85534a")

    @draw("248212759", "the front wall stands 2 m back behind its balconies, the house ends in a hip on the left and is 0.9 m narrower there", keep=lambda b: b["rect_m"][3] < -1.4 and b["to_m"] < 4)
    def raginisa_5(o, c):
        wall, roof, base, frame, slabc, iron = "#e3d9c0", "#4d4340", "#8a584c", "#f1efe8", "#c9c4b8", "#4d4340"
        a, b = .9, 9.8
        o.body(a, b, 2.0, 11.2, 8.7, color=wall, plinth_m=2.4)
        ridged(o, a, b, [(2.0, 9.0), (6.6, 10.75), (11.2, 9.1)], 8.7, wall, roof, ((9.0, 2.4), None), .35)
        o.body(5.1, b, 11.2, 15.0, 8.1, color=wall, plinth_m=2.4)
        slopes(o, 5.1, b, [(11.2, 9.1), (15.0, 8.25)], 8.1, wall, roof, (.25, 0), (0, .3))
        for level, height in ((2.8, 1.0), (5.4, 1.0)):
            o.block(a - .2, b, .65, 2.0, level - .18, level, slabc)
            o.rail("front", 2.0, a - .15, b, 1.3, level, iron, height, .16)
            for y in (level + .5, level + 1.0):
                o.block(a - .17, a - .13, .7, 2.0, y - .03, y + .03, iron)
        slab(o, a - .3, b, .3, 2.1, 7.55, 7.85, "#5d5550")                                   # the light sheet over the upper balcony
        posts(o, [(t, .72) for t in (a - .1, 5.2, b - .1)], 0, 7.6, iron, .09)
        for t in (2.9, 7.4):
            pane(o, "front", 2.0, t - .9, t + .9, .85, 1.9, frame, panes=2)
            pane(o, "front", 2.0, t - .9, t + .3, 3.4, 4.75, frame, panes=2)
            leaf(o, "front", 2.0, t + .65, .7, 2.8, 4.75, frame)
            pane(o, "front", 2.0, t - .9, t + .3, 6.0, 7.35, frame, panes=2)
            leaf(o, "front", 2.0, t + .65, .7, 5.4, 7.35, frame)
            pane(o, "front", 2.0, t - .35, t + .35, 8.05, 8.4, frame, panes=1)
        o.box("front", 2.0, 4.6, 5.8, 0, .04, 2.8, 4.9, "#9a594c")
        panes(o, "left", a, [(4.6, 1.2, y, y + 1.35) for y in (3.4, 6.0)] + [(8.6, 1.2, y, y + 1.35) for y in (3.4, 6.0)] + [(6.6, 1.0, .9, 1.8)], frame)
        leaf(o, "left", 5.1, 13.0, .95, .3, 2.3, "#593c32")
        panes(o, "back", 15.0, [(7.5, 1.6, y, y + 1.35, 2) for y in (3.4, 6.0)], frame)
        panes(o, "back", 11.2, [(3.0, 1.3, y, y + 1.35, 2) for y in (3.4, 6.0)], frame)
        stack(o, 2.6, 6.6, 10.0, 11.9, (1.3, .55), "#845044")
        stack(o, 6.0, 10.2, 9.2, 10.7, (.6, .6), "#845044")

    @town("250086554", "the wing to the street had a flat lid at the height of the eaves; one roof runs on over it to 8.4 m and the outer end is hipped")
    def lazienna_70(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        flat(p, 0, 8.3)
        p["eave_m"] = 8.3
        p["roof"]["parts"][1].update(eave_m=8.3, ridge_m=8.36, overhang_m=0)
        ridged(o, 0, 8.2, [(3.9, 9.35), (8.4, 11.15), (13.05, 9.3)], 8.3, wall, roof, (None, (9.4, 3.3)), .4)
        slopes(o, 0, 5.1, [(0, 8.4), (3.9, 9.35)], 8.3, wall, "#5a6068", (.35, .35), (.4, 0))
        p["blocks"] = [b for b in p["blocks"] if not (b["from_m"] > 8.35 and b["color"] == "#b5a38d")]
        for b in p["blocks"]:
            if b["color"] == "#b5a38d" and b["to_m"] > 8.3:
                b["to_m"] = 8.28

    @town("247397639", "a flat lid as wide as the house over the front; the slope of the hipped roof runs on over the front wing only")
    def armii_krajowej_4a(p, o):
        roof = p["colors"]["roof"]
        p["blocks"] = [b for b in p["blocks"] if not (b["from_m"] == 9.0 and b["rect_m"][2] == 1.8)]
        p["roof"]["parts"][0].update(rect_m=[.5, 11.3, 3.7, 14.4], ridge_m=11.15)
        slab(o, 4.0, 11.8, 1.35, 4.2, 7.95, 9.15, roof, thick=.16)
        o.block(4.0, 11.8, 1.35, 1.45, 7.8, 8.0, roof)

    @town("245867642", "both slopes alike: the front one comes down to 3.6 m, the one to the yard is long and shallow; the dormer 0.4 m too high")
    def wojska_26(p, o):
        wood, roof, wall = p["colors"]["gable"], p["colors"]["roof"], p["colors"]["wall"]
        for n in (0, 1):
            flat(p, n, 3.5)
        p["eave_m"] = 3.5
        p["front"]["gables"] = []
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"][0] >= 2.3 and b["rect_m"][1] <= 7.6 and b["from_m"] > 4.4)]
        slopes(o, 0, .8, [(0, 3.6), (4.8, 6.75), (10.7, 3.55)], 3.5, wood, roof, (.3, 0), (.4, .3), pattern="timber")
        slopes(o, .8, 9.3, [(0, 3.6), (4.8, 6.75), (10.7, 5.4)], 3.5, wood, roof, (0, 0), (.4, .2), pattern="timber")
        slopes(o, 5.3, 9.3, [(10.7, 5.4), (14.2, 4.5)], 3.5, wood, roof, (.1, 0), (0, .3), pattern="timber")
        slopes(o, -.1, 4.6, [(2.3, 5.6), (4.85, 6.75), (7.4, 5.6)], 3.5, wood, roof, (.35, 0), (.35, .35), axis="t", pattern="timber")
        panes(o, "front", -.1, [(4.95, 1.9, 4.35, 5.55, 3)], p["colors"]["frame"])
        o.block(0, 5.25, 10.75, 14.0, 0, 2.55, "#8f959b")
        slab(o, -.15, 5.3, 10.7, 14.2, 2.85, 2.55, "#8f959b")

    @town("439564887", "two gabled dormers of the neighbour drawn here; there is one wide box, flush with the wall of the front")
    def wojska_55(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        p["front"]["gables"] = []
        o.block(3.4, 7.6, -.03, 4.6, 4.1, 6.6, wall)
        slab(o, 3.15, 7.85, -.3, 5.0, 6.6, 8.05, roof)
        for t in (3.42, 7.58):
            lo, hi = (t - .02, t + .1) if t < 5 else (t - .1, t + .02)
            _loft(o, "d", 0, 4.8, (lo, hi, 6.4, 6.68), (lo, hi, 6.4, 7.98), wall)
        panes(o, "front", -.03, [(5.0, 1.35, 5.05, 6.35, 2)], p["colors"]["frame"])

    @edit("247013804", "the front eaves 0.4 m and the porch 0.6 m too high; a wide raised roof over the middle of the yard side was missing")
    def nowomiejska_35(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"] == [0, 9.9, 1.5, 12.7])]
        p["bodies"][0]["height_m"], p["bodies"][1]["height_m"] = 3.85, 3.65
        p["roofs"][0].update(eave_m=3.95, ridge_m=8.1)
        for b in p["blocks"]:
            if b["rect_m"][:2] == [2.8, 6.2] and b["from_m"] > 4:
                b["from_m"], b["to_m"] = 3.65, 3.85
        o.block(3.1, 6.5, 8.8, 12.72, 3.8, 6.2, wall)
        slab(o, 2.85, 6.75, 7.3, 13.0, 7.95, 6.2, roof)
        for t in (3.12, 6.48):
            lo, hi = (t - .02, t + .1) if t < 5 else (t - .1, t + .02)
            _loft(o, "d", 8.0, 12.7, (lo, hi, 5.9, 7.75), (lo, hi, 5.9, 6.3), wall)
        panes(o, "back", 12.72, [(4.8, 1.3, 4.5, 5.8, 2)], p["colors"]["frame"])

    @draw("250081569", "the front wall stands 1.5 m back behind the balconies and one roof runs over all of it; the outer end is hipped", keep=lambda b: b["rect_m"][3] < -1.7)
    def lazienna_36(o, c):
        wall, roof, frame, stone, wood = "#c5beb0", "#6a423b", "#866044", "#d5d0c3", "#5a453f"
        a, b = -.2, 8.4
        o.body(a, b, 1.5, 11.2, 9.0, color=wall, pattern="brick", plinth_m=.4)
        ridged(o, a, b, [(1.5, 9.1), (7.2, 11.25), (11.2, 9.55)], 9.0, wall, roof, ((9.5, 2.7), None), .4)
        slab(o, a - .4, b, -.35, 1.3, 8.4, 9.02, roof)
        o.body(a, b, 0, 1.5, 2.85, color="#c9c5b8", plinth_m=.4)
        for level in (3.0, 5.95):
            o.block(a - .15, b, -.05, 1.5, level - .2, level, stone)
            for n, y in enumerate((.3, .62, .94)):
                o.box("front", 0, a - .1, b, 0, .05, level + y, level + y + .16, wood)
                o.block(a - .12, a - .07, 0, 1.5, level + y, level + y + .16, wood)
        posts(o, [(t, .02) for t in (a - .05, 2.7, 5.5, b - .08)], 3.0, 8.45, wood, .1)
        for t in (1.8, 6.0):
            pane(o, "front", 0, t - 1.35, t + 1.35, .85, 2.25, frame, panes=3)
        for y in (3.0, 5.95):
            for t in (2.4, 6.2):
                pane(o, "front", 1.5, t - 1.1, t + .3, y + .85, y + 2.3, frame, panes=2)
                leaf(o, "front", 1.5, t + .75, .75, y, y + 2.3, frame)
                o.box("front", 1.5, t + .5, t + 1.0, 0, .12, y + .4, y + 2.15, GLASS)
        panes(o, "left", a, [(d, 1.2, y, y + 1.4) for d in (4.2, 9.0) for y in (3.9, 6.8)] + [(6.6, .9, 1.0, 1.9)], frame)
        o.body(0, 6.8, 11.2, 15.2, 5.2, color=wall, plinth_m=.4)
        o.block(-.15, 6.95, 11.2, 15.4, 5.2, 5.38, "#5d5a56")
        panes(o, "back", 15.2, [(t, 1.3, y, y + 1.35) for t in (1.7, 5.0) for y in (1.1, 3.75)], frame)
        panes(o, "back", 11.2, [(2.0, 1.3, 6.8, 8.2), (6.0, 1.3, 6.8, 8.2)], frame)
        stack(o, 1.2, 8.0, 10.2, 12.2, (.6, .9), "#845044")

    @town("250091713", "the roof of the rear wing and the one before the entrance lay flat; both slope")
    def kosciuszki_31a(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        p["blocks"] = [b for b in p["blocks"] if not (b["from_m"] == 7.8 and b["to_m"] == 8.1) and not (b["rect_m"][2] > 8 and b["rect_m"][1] == 5.0 and b["to_m"] > 8)]
        p.setdefault("annexes", []).append(dict(rect_m=[-.3, 4.95, 9.3, 12.1], height_m=6.6))
        _loft(o, "d", 9.3, 11.8, (0, 4.8, 6.6, 7.5), (0, 4.8, 6.6, 6.75), wall)
        slab(o, -.25, 5.05, 8.9, 12.15, 7.75, 6.7, roof)
        slab(o, 4.0, 9.6, -.85, 1.35, 7.25, 7.95, roof)

    @edit("245772716", "the house stood 1.4 m too far to the right, its eaves 0.4 m too high and the ends of the roof clipped at the top only: they are hipped from the eaves up")
    def hoza_17(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        dy = -.32
        for b in p["bodies"]:
            b["height_m"] = 3.9
        p["roofs"] = []
        for b in p["blocks"]:
            if b["rect_m"][3] < -.2:
                continue
            if b.get("shape") == "loft" and b.get("ends_m") and 4 < b["from_m"] < 4.4 or b["from_m"] > 1.9 and b["to_m"] < 4.6:
                b["from_m"], b["to_m"] = round(b["from_m"] + dy, 3), round(b["to_m"] + dy, 3)
                if b.get("outline_m"):
                    b["outline_m"] = [[t, round(y + dy, 3)] for t, y in b["outline_m"]]
            elif 4.2 < b["to_m"] < 4.5:
                b["to_m"] = round(b["to_m"] + dy, 3)
        p["blocks"] = [b for b in p["blocks"] if not (b["to_m"] <= 4.42 and b["to_m"] - b["from_m"] < .35 and b["rect_m"][1] - b["rect_m"][0] > 11 and b["rect_m"][3] - b["rect_m"][2] > 9)]
        p["blocks"] = [b for b in p["blocks"] if not (b["from_m"] > 3.6 and (b["rect_m"][1] < .2 or b["rect_m"][0] > 11.3))]   # no windows in gables that are not there
        ridged(o, 0, 11.5, [(0, 4.0), (5.3, 9.0), (10.8, 3.95)], 3.9, wall, roof, ((4.3, 3.1), (4.3, 3.1)), .6)
        o.block(3.1, 8.2, .02, 1.75, 3.75, 3.9, "#8a7a68")

    @edit("250098897", "the yard side of the roof missing: the house is 1.4 m deeper, its ridge 0.35 m higher")
    def kopernika_7(p, o):
        wood, roof = p["colors"]["wall"], p["colors"]["roof"]
        lift = lambda y: round(3.9 + (y - 3.9) * 1.135, 3)  # noqa: E731
        for b in p["blocks"]:                                                               # the burnt tiles lie on the slope
            if b["from_m"] > 3.95 and b["rect_m"][3] < 3.95:
                high = b["to_m"] - b["from_m"]
                b["from_m"] = lift(b["from_m"])
                b["to_m"] = lift(b["to_m"]) if b.get("shape") == "loft" else round(b["from_m"] + high, 3)
                if b.get("shape") == "loft":
                    b["ends_m"] = [[a, c, *((lift(e), lift(f)) if b.get("axis") in ("t", "d") else (e, f))] for a, c, e, f in b["ends_m"]]
        p["roofs"][0].update(ridge_m=6.85, eave_m=3.9)
        p["bodies"] = [b for b in p["bodies"] if b["rect_m"][2] < 7] + [dict(p["bodies"][0], rect_m=[0, 13.0, 7.15, 8.6], height_m=3.0), dict(p["bodies"][0], rect_m=[4.8, 13.0, 8.6, 9.5], height_m=2.45)]
        p["outline_m"] = [list(b["rect_m"]) for b in p["bodies"]]
        _loft(o, "d", 7.15, 8.6, (0, 13.0, 2.9, 3.86), (0, 13.0, 2.9, 3.05), wood, "timber")
        slab(o, -.35, 13.35, 7.0, 8.95, 4.1, 2.85, roof)
        slab(o, 4.6, 13.2, 8.5, 9.7, 2.9, 2.5, "#7d6a62")
        for b in p["blocks"]:                                                               # the windows of the yard go with the wall
            if b["rect_m"][2] >= 7.15 and b["rect_m"][3] < 7.4:
                dd = 2.35 if b["rect_m"][0] > 4.7 else 1.42
                b["rect_m"][2:] = [round(v + dd, 3) for v in b["rect_m"][2:]]
                if b["to_m"] > 2.4 and dd > 2:
                    b["from_m"], b["to_m"] = round(b["from_m"] - .4, 3), round(b["to_m"] - .4, 3)
        panes(o, "right", 13.0, [(3.6, .9, 4.4, 5.4, 1)])

    @town("244830642", "the round gables 0.45 m too high, the rear wing under a roof of two slopes: one slope falls from the house to the yard")
    def rynek_40(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        for g in p["front"]["gables"][:2]:
            g["eave_m"], g["peak_m"] = 9.45, 10.35
        p["roof"]["parts"][1] = dict(kind="flat", ridge="parallel", rect_m=[0.0, 7.84, 12.77, 18.8], eave_m=6.9, ridge_m=6.96, overhang_m=0)
        p["annexes"] = [*(p.get("annexes") or []), dict(rect_m=[-.3, 7.95, 12.8, 19.1], height_m=6.9)]
        slopes(o, .02, 7.8, [(12.75, 8.3), (18.78, 7.05)], 6.9, wall, roof, (.15, .15), (.1, .3))

    @edit("247029907", "a door and steps drawn where the bay has two large windows, the dormer moved to the left and the eaves 0.65 m too high")
    def nowomiejska_97(p, o):
        wall, roof, dark, iron = p["colors"]["wall"], p["colors"]["roof"], "#4a3830", "#4a3830"
        gone = lambda b: (b["rect_m"] in ([.6, 6.9, 1.6, 6.6], [.3, 7.2, 1.2, 6.8], [0, 10.8, 1.7, 10.8]) or b["rect_m"][2] < -.02 and b["rect_m"][3] < .05 and 4.7 < b["rect_m"][0] and b["rect_m"][1] < 6.2 and b["to_m"] < 3.6  # noqa: E731
                          or b["rect_m"][2] < -.8 and b["rect_m"][0] == 4.0 or b["from_m"] > 4.4 and 1.45 < b["rect_m"][2] < 1.7 and b["rect_m"][3] < 1.71 and b["rect_m"][0] > .9)
        p["blocks"] = [b for b in p["blocks"] if not gone(b)]
        for b in p["blocks"]:
            if b["rect_m"][3] <= 1.75 and b["from_m"] > 4.4:                                # the deck of the bay and its rail
                b["from_m"], b["to_m"] = round(b["from_m"] - .85, 3), round(b["to_m"] - .85, 3)
        p["bodies"][0]["height_m"], p["bodies"][1]["height_m"] = 3.9, 3.65
        p["roofs"][0].update(eave_m=4.0, ridge_m=7.95)
        a, b, mid = 3.4, 7.6, 5.5
        o.block(a, b, 1.72, 5.5, 3.65, 6.3, wall)
        ridged(o, 1.72, 6.2, [(a, 6.35), (mid, 7.2), (b, 6.35)], 6.3, wall, dark, ((6.35, 1.8), None), .45, axis="t")
        panes(o, "front", 1.72, [(6.6, 1.0, 4.5, 5.9, 2)])
        leaf(o, "front", 1.72, 4.7, .95, 3.85, 5.9, W)
        o.box("front", 1.72, 4.4, 5.0, 0, .12, 4.2, 5.75, GLASS)
        panes(o, "front", 0, [(4.4, 1.45, 1.75, 3.35, 2), (6.45, 1.45, 1.75, 3.35, 2)])
        pane(o, "left", 3.3, .5, 1.3, 1.75, 3.35, W, panes=1)

    @town("250080251", "the outer end of the roof is hipped, a small gable stands over the balconies and the yard side runs down over the rear wing")
    def lazienna_28(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        flat(p, 0, 8.35)
        p["eave_m"] = 8.35
        lid = lambda b: b["from_m"] > 9.4 and b["rect_m"][3] - b["rect_m"][2] > 1  # noqa: E731
        p["blocks"] = [b for b in p["blocks"] if not lid(b)]
        ridged(o, 0, 10.1, [(0, 9.55), (4.95, 11.75), (9.4, 9.75)], 8.35, wall, roof, ((9.75, 5.6), None), .35)
        slopes(o, 3.75, 10.1, [(9.4, 9.75), (13.0, 8.4)], 8.35, wall, roof, (.25, .1), (0, .35))
        slab(o, -.8, 9.8, -1.6, .05, 8.8, 9.5, roof)
        ridged(o, -.9, 3.4, [(3.6, 9.62), (5.6, 10.95), (7.6, 9.62)], 9.4, "#c8bfae", roof, (None, None), .3, axis="t")

    @town("246795320", "the ridge stood in the middle: it lies 3.8 m from the street, over the row of windows behind the balcony, and the long slope falls to the yard")
    def nadrzeczna_123b(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        flat(p, 0, 4.7)
        p["eave_m"] = 4.7
        p["blocks"] = [b for b in p["blocks"] if not (b["to_m"] == 7.402 or b["rect_m"][1] - b["rect_m"][0] > 7 and b["from_m"] > 5.1 and b["rect_m"][3] > 3)]
        for b in p["blocks"]:
            if b["rect_m"][3] == .9 and b["from_m"] > 5:
                b["rect_m"][2:] = [round(v + 1.0, 3) for v in b["rect_m"][2:]]
            elif b["from_m"] > 5 and b["rect_m"][3] < .3 and b["to_m"] < 6.4:
                b["rect_m"][2] = round(b["rect_m"][2] + .3, 3)
                b["rect_m"][3] = round(b["rect_m"][3] + (.3 if b["rect_m"][3] < 0 else 1.6), 3)
        slopes(o, 0, 9.3, [(0, 4.9), (3.8, 9.0), (11.4, 5.9)], 4.7, wall, roof, (.3, 0), (.3, .35))
        slopes(o, 9.3, 11.1, [(0, 4.9), (3.8, 9.0), (11.4, 4.75)], 4.7, wall, roof, (0, .3), (.3, .3))
        o.block(2.4, 9.8, 1.9, 4.0, 4.7, 7.5, "#e5e2da")
        slab(o, 2.15, 10.05, 1.5, 3.9, 7.5, 9.0, roof)
        for t in (2.42, 9.78):
            lo, hi = (t - .02, t + .1) if t < 5 else (t - .1, t + .02)
            _loft(o, "d", 1.92, 3.8, (lo, hi, 7.3, 7.75), (lo, hi, 7.3, 8.95), "#e5e2da")

    @town("250091695", "the two gabled dormers too low and too far to the right, the porch wider than its roof and two raised roofs to the yard were missing")
    def kosciuszki_9(p, o):
        wall, roof, board, frame = p["colors"]["wall"], p["colors"]["roof"], "#8a4a44", p["colors"]["frame"]
        flat(p, 0, 2.6)
        p["eave_m"] = 2.6
        p["front"]["gables"] = []
        slopes(o, 0, 9.5, [(0, 3.6), (3.65, 6.6), (9.2, 2.65)], 2.6, wall, roof, (.35, .1), (.35, .1))
        for m in (2.1, 7.25):
            o.block(m - 1.05, m + 1.05, -.03, 2.6, 2.6, 5.05, wall)
            slopes(o, -.03, 3.4, [(m - 1.05, 5.1), (m, 6.1), (m + 1.05, 5.1)], 5.0, board, roof, (.3, 0), (.3, .3), axis="t", pattern="timber_upright")
            panes(o, "front", -.03, [(m, .95, 3.95, 4.95, 1)], frame)
        for a, b, d, y in ((1.6, 3.8, 6.5, 5.95), (4.0, 7.6, 8.2, 6.0)):                    # the raised roofs to the yard
            o.block(a, b, 4.4, d, 2.6, y - .1, wall)
            slab(o, a - .15, b + .15, 3.7, d + .3, 6.6, y - .1, roof)
            panes(o, "back", d, [((a + b) / 2, 1.2, 4.5, 5.6, 2)], frame)
        p["blocks"] = [b for b in p["blocks"] if b.get("shape") != "gable" or b["rect_m"][3] > 0]
        slopes(o, -1.75, 0, [(3.0, 2.85), (4.75, 3.85), (6.5, 2.85)], 2.8, board, roof, (.2, 0), (.35, .35), axis="t", pattern="timber_upright")
        for b in p["blocks"]:
            if b["rect_m"][3] < -1.6 and b["to_m"] == 2.9 and b["rect_m"][1] - b["rect_m"][0] < .2:
                t = 3.15 if b["rect_m"][0] < 3 else 6.2
                b["rect_m"][:2] = [t, round(t + .16, 2)]
            elif 3.0 < b["rect_m"][0] and b["rect_m"][1] < 4.3 and b["rect_m"][3] == 0 and b["to_m"] < 2.8:
                b["rect_m"][:2] = [round(v + 1.15, 3) for v in b["rect_m"][:2]]

    @edit("247029928", "one low roof of 0.6 m over the whole length: the ridge stands 1.6 m over the street eaves and 3.8 m over those of the yard, the right end has a lower roof of its own")
    def nowomiejska_101(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        main, bay, left, right = p["bodies"]
        main.update(rect_m=[0, 14.9, 2.1, 10.2], height_m=3.5)
        p["bodies"].append(dict(main, rect_m=[14.9, 17.7, 2.1, 10.2], height_m=5.0))
        left["height_m"], right["height_m"] = 3.1, 2.6
        p["outline_m"] = [list(b["rect_m"]) for b in p["bodies"]]
        p["roofs"] = []
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"][2] == 10.1 and b["to_m"] - b["from_m"] < .3 or b["rect_m"][:2] == [6.3, 12.3] and b.get("shape") == "loft" or b["rect_m"][3] - b["rect_m"][2] > 7)]
        for b in p["blocks"]:
            r = b["rect_m"]
            if r[3] < 2.3 and r[2] > 1.9 and b["from_m"] > 4.2 and b["to_m"] < 6.2 and r[0] < 14.9:
                b["from_m"], b["to_m"] = round(b["from_m"] - .28, 3), round(b["to_m"] - .28, 3)
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"][2] >= 10.15 and b["from_m"] > 4)]         # no upper windows over the low eaves of the yard
        slopes(o, 0, 14.9, [(2.1, 5.75), (6.1, 7.35), (10.2, 3.6)], 3.5, wall, roof, (.15, .05), (.35, .35))
        _loft(o, "t", 14.9, 17.7, (2.1, 10.2, 4.9, 5.45), (2.1, 10.2, 4.9, 5.1), wall)
        slab(o, 14.9, 18.0, 1.8, 10.5, 5.55, 5.05, roof, axis="t")
        slab(o, 6.3, 12.3, -.4, 2.2, 5.3, 5.85, roof)
        slab(o, 0, 5.3, 10.0, 12.3, 3.55, 3.1, roof)
        slab(o, 14.1, 17.9, 10.1, 12.3, 3.0, 2.6, roof)
        for b in p["blocks"]:                                                               # the windows of the lower right end
            if b["rect_m"][0] > 14.9 and b["from_m"] > 4.2:
                b["from_m"], b["to_m"] = round(b["from_m"] - .7, 3), round(b["to_m"] - .7, 3)
        for b in p["blocks"]:                                                               # the posts under the lower sheet
            if b["rect_m"][3] < 2.2 and b["to_m"] > 6.1 and b["rect_m"][1] - b["rect_m"][0] < .3:
                b["to_m"] = 5.45

    # --- the four whose ridge runs the other way: all four have a hipped roof over a nearly square house
    @draw("246795849", "a gable where the roof is hipped, and the house stood 2.2 m too near to the street and 1.3 m too far to the right: what comes forward is a balcony under a roof of sheet", keep=lambda b: b["rect_m"][3] < -1.35)
    def nad_netta_14(o, c):
        wall, roof, green, frame = "#d9d29f", "#3f5248", "#3f5248", "#f1efe8"
        a, b, line = -1.3, 7.5, 2.2
        o.body(a, b, line, 9.9, 7.75, color=wall, plinth_m=.8)
        o.roof("hip", "parallel", (a, b, line, 9.9), 7.9, 9.65, .4, color=roof)
        slab(o, -.6, 5.6, -.2, line, 6.15, 6.95, "#c9c5b0")                                # the sheet over the balcony, its floor and rail
        o.block(-.4, 5.4, .3, line, 3.95, 4.15, "#c9c29a")
        for n, y in enumerate((4.35, 4.65, 4.95)):
            o.box("front", .3, -.4, 5.4, 0, .06, y, y + .16, green)
            for t in (-.4, 5.34):
                o.block(t, t + .06, .3, line, y, y + .16, green)
        posts(o, [(-.3, .4), (2.5, .4), (5.3, .4)], 0, 6.25, green, .12)
        for t, w, low, high in ((1.4, 2.0, 4.85, 6.3), (1.6, 2.2, 2.0, 3.5), (6.4, 1.1, 4.9, 6.3), (6.4, 1.1, 2.0, 3.4)):
            pane(o, "front", line, t - w / 2, t + w / 2, low, high, frame, panes=2 if w < 1.6 else 3, casing=green)
        leaf(o, "front", line, 3.6, .95, 4.15, 6.3, green)
        o.box("front", line, 3.3, 3.9, 0, .12, 4.5, 6.15, GLASS)
        o.box("front", line, a, b, 0, .05, 7.4, 7.75, green)
        for side, at in (("left", a), ("right", b)):
            panes(o, side, at, [(d, 1.2, y, y + 1.4) for d in (4.2, 7.9) for y in (2.0, 4.9)], frame)
        leaf(o, "right", b, 6.0, .95, .8, 2.9, "#593c32")
        panes(o, "back", 9.9, [(t, 1.3, y, y + 1.4) for t in (.8, 5.4) for y in (2.0, 4.9)], frame)
        stack(o, 4.8, 6.0, 9.0, 10.6, (.7, .5), "#845044")

    @draw("245948018", "the two-storey house stood 1 m too far to the left and its roof 0.6 m too low; a low lean-to runs along each side", keep=lambda b: b["rect_m"][3] < -1.3)
    def rybacka_28(o, c):
        wall, roof, frame, base, lid = "#e9e0ba", "#76594d", "#68483b", "#8a5d50", "#8d8f90"
        a, b, line, far = 1.0, 9.0, .9, 10.4
        o.body(a, b, line, far, 8.65, color=wall, plinth_m=1.3)
        o.roof("hip", "perpendicular", (a, b, line, far), 8.8, 10.35, .4, color=roof)
        for t0, t1, d0, d1 in ((-.4, a, 4.2, far), (b, 10.4, 5.4, far), (.6, 6.4, far, 14.2)):
            o.body(t0, t1, d0, d1, 4.75, color=wall, plinth_m=1.3)
            o.block(t0 - .12, t1 + .12 if t0 > 8 or d0 >= far else t1, d0 - (.12 if d0 < far else 0), d1 + (.12 if d0 >= far else 0), 4.75, 4.92, lid)
        panes(o, "front", line, [(3.8, 1.15, 5.5, 6.95, 1), (3.8, .95, 2.4, 3.8, 1), (3.8, .8, 7.55, 8.05, 1)], frame)
        o.box("front", line, a, b, 0, .04, 4.85, 4.95, "#d6cca4")
        panes(o, "right", b, [(3.2, 1.2, 2.3, 3.7), (3.2, 1.2, 5.5, 6.95), (7.6, 1.2, 5.5, 6.95)], frame)
        panes(o, "left", a, [(2.6, 1.2, 2.3, 3.7), (6.0, 1.2, 5.5, 6.95)], frame)
        panes(o, "left", -.4, [(7.4, 1.2, 2.0, 3.3)], frame)
        panes(o, "right", 10.4, [(8.4, 1.2, 1.9, 3.2)], frame)
        leaf(o, "front", 5.4, 9.7, .9, .9, 2.9, "#593d33", steps=4)
        panes(o, "back", 14.2, [(3.4, 1.4, 1.9, 3.3)], frame)
        panes(o, "back", far, [(3.0, 1.2, 5.6, 6.95), (7.0, 1.2, 5.6, 6.95)], frame)
        stack(o, 5.4, 5.8, 9.4, 11.0, (.7, .55), "#825348")

    @town("440049988", "a gabled roof 0.6 m too low where the roof is hipped, and the corner to the street carried up to the eaves: it is a terrace of one storey")
    def slowackiego(p, o):
        p["eave_m"] = 8.15
        p["roof"]["parts"][0].update(kind="hip", ridge_m=9.7, rect_m=[.2, 8.93, 2.02, 10.07])
        p["roof"]["parts"][1].update(kind="flat", eave_m=4.3, ridge_m=4.36, overhang_m=0)
        p["annexes"] = [*(p.get("annexes") or []), dict(rect_m=[4.6, 9.2, -.3, 2.0], height_m=4.3)]

    @edit("250101332", "a gabled roof with a wide third gable to the street: the roof is hipped, 0.35 m higher at the eaves, with two small gabled dormers")
    def kopernika_36(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        p["bodies"][0]["height_m"] = 8.65
        p["roofs"] = [dict(p["roofs"][0], kind="hip", eave_m=8.75, ridge_m=10.9)]
        p["roofs"][0].pop("verge_m", None)
        p["blocks"] = [b for b in p["blocks"] if not (b["from_m"] >= 8.3 and 3.1 < b["rect_m"][0] and b["rect_m"][1] < 6.3 and b["rect_m"][2] < 0)]
        for t in (3.1, 6.2):
            o.block(t - .75, t + .75, .75, 2.6, 8.7, 9.6, wall)
            slopes(o, .75, 3.6, [(t - .75, 9.6), (t, 10.2), (t + .75, 9.6)], 9.55, wall, roof, (.25, 0), (.25, .25), axis="t")
            panes(o, "front", .75, [(t, .7, 9.1, 9.65, 1)], p["colors"]["frame"])

    # --- halves of twin houses: the outer end of the roof is a third slope, not a gable
    def outer(p, o, base, points, ends, a=0, b=None, over=.4):
        """The first roof of a `town_house` drawn anew with an outer end of its own."""
        flat(p, 0, base)
        p["eave_m"] = base
        ridged(o, a, b, points, base, p["colors"]["wall"], p["colors"]["roof"], ends, over)

    @town("245484520", "a gable at the outer end, which is hipped")
    def nadrzeczna_28(p, o):
        outer(p, o, 8.21, [(0, 8.42), (4.9, 9.55), (9.3, 8.42)], ((8.42, 4.4), None), b=8.88)

    @town("250080262", "a gable at the outer end, which is hipped, and the street eaves 0.5 m too low")
    def lazienna_16(p, o):
        outer(p, o, 8.3, [(0, 9.3), (4.15, 11.95), (9.7, 8.4)], ((9.3, 2.9), None), b=8.3)

    @town("250081588", "a gable at the outer end, which is hipped, and one long slope to the yard instead of a wing with a hipped roof of its own")
    def lazienna_52(p, o):
        outer(p, o, 8.9, [(0, 9.4), (5.1, 11.85), (10.6, 9.25)], ((9.4, 4.8), None), b=7.6)
        ridged(o, 8.2, 14.4, [(0, 9.3), (2.3, 10.35), (4.6, 9.3)], 8.9, p["colors"]["wall"], p["colors"]["roof"], (None, (9.3, 2.3)), .4, axis="t")

    @town("250081593", "a gable at the outer end, which is hipped, and one long slope to the yard instead of a wing with a hipped roof of its own")
    def lazienna_50(p, o):
        outer(p, o, 8.9, [(0, 9.4), (5.1, 11.85), (10.6, 9.25)], (None, (9.4, 5.2)), b=9.8)
        ridged(o, 8.2, 14.5, [(3.2, 9.3), (6.5, 10.35), (9.8, 9.3)], 8.9, p["colors"]["wall"], p["colors"]["roof"], (None, (9.3, 3.0)), .4, axis="t")

    @town("250081599", "one ridge in the middle of the roof: the street slope climbs 1.2 m past the one of the yard, and the right part has a ridge of its own")
    def lazienna_48(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        for n in range(len(p["roof"]["parts"])):
            flat(p, n, 8.6)
        p["eave_m"] = 8.6
        up = lambda d: 9.4 + (d - 2.1) * .685  # noqa: E731
        p["blocks"][0]["to_m"] = 9.25                                                        # the brick wall and the white board end under the tiles
        for b in p["blocks"]:
            if b["rect_m"][0] == .02 and b["rect_m"][1] > 14 and 9.6 < b["from_m"] < 9.65:
                b["rect_m"][1] = 5.5
                drop(b, 9.0, 9.25)
        for b in p["blocks"]:                                                               # the small gables of tiles go with the slope
            if b.get("shape") == "loft" and 9.9 < b["from_m"] < 11.4 and 2.5 < b["rect_m"][2] < 2.7:
                move = 2.3
                rise = up(b["rect_m"][2] + move) - 9.95
                b["rect_m"][2:] = [round(v + move, 3) for v in b["rect_m"][2:]]
                b["from_m"], b["to_m"] = round(b["from_m"] + rise, 3), round(b["to_m"] + rise, 3)
                b["ends_m"] = [[q, r, round(y + (rise if b.get("axis") in ("t", "d") else move), 3), round(z + (rise if b.get("axis") in ("t", "d") else move), 3)] for q, r, y, z in b["ends_m"]]
        slopes(o, 0, 9.3, [(2.1, 9.4), (7.5, 13.1), (7.6, 11.85), (13.1, 8.8)], 8.6, wall, roof, (.4, 0), (.4, .4))
        slopes(o, 9.3, 14.4, [(0, 8.85), (6.4, 12.7), (9.5, 10.7)], 8.6, wall, roof, (0, .4), (.4, .4))
        slopes(o, 5.5, 9.3, [(0, 8.85), (2.1, 9.55)], 8.6, wall, roof, (.2, 0), (.4, 0))

    @town("250086542", "a gable at the outer end, which is hipped, and the low roof over the yard side was missing")
    def lazienna_68(p, o):
        outer(p, o, 7.8, [(3.0, 8.85), (7.4, 11.05), (12.1, 8.85)], ((8.85, 3.0), None), b=8.2)
        slopes(o, 1.7, 8.2, [(12.1, 8.75), (15.8, 7.95)], 7.8, p["colors"]["wall"], "#a9adb0", (.2, 0), (0, .3))

    @town("440050114", "a gable at the outer end, which is hipped")
    def slowackiego_28(p, o):
        outer(p, o, 8.2, [(0, 8.33), (4.9, 10.25), (9.05, 8.4)], (None, (8.4, 3.9)), b=10.2)

    @edit("250098907", "a gable at the outer end, which is hipped, and the roof of the yard running 1.8 m too far")
    def kopernika_12b(p, o):
        wall, roof = p["colors"]["wall"], p["roofs"][0]["color"]
        del p["roofs"][0]
        ridged(o, .2, 10.4, [(2.1, 8.3), (6.0, 10.4), (11.0, 7.85)], 6.7, wall, roof, (None, (8.3, 3.7)), .35)
        slab(o, .1, 10.5, 10.9, 13.0, 6.95, 6.78, roof)

    @town("250098909", "the house stood 0.9 m too far to the left, the right part 1 m too low; a lean-to stands at the left end")
    def kwasna_38(p, o):
        p["roof"]["parts"][1]["ridge_m"] = 6.85
        o.block(-2.0, .02, 2.1, 6.0, 0, 2.95, p["colors"]["wall"])
        o.block(-2.2, .02, 1.9, 6.2, 2.95, 3.1, p["colors"]["roof"])

    # --- the terrace at Mickiewicza 27D-31H: one type, so one drawing for all; `backs` are the middles of the two dormers to the yard
    def terrace(way, backs):
        @edit(way, "the two gabled dormers to the yard missing and the one to the street 0.9 m too high")
        def _(p, o):
            wall, roof = p["colors"]["wall"], p["colors"]["roof"]
            main, front = p["roofs"][:2]
            main["ridge_m"] = 13.0
            front.update(eave_m=10.75, ridge_m=12.2)
            for b in p["blocks"]:
                if 10.0 < b["from_m"] < 10.3 and b["rect_m"][3] < .2:                       # the window of the dormer goes down with it
                    b["from_m"], b["to_m"] = round(b["from_m"] - .65, 3), round(b["to_m"] - .65, 3)
                elif 11.3 < b["to_m"] < 11.45 and b["rect_m"][3] > 4.8 and b["rect_m"][1] - b["rect_m"][0] > 2:
                    b["to_m"] = 10.75
            far = main["rect_m"][3]
            for m in backs:
                o.block(m - .95, m + .95, 7.4, far - 1.35, 9.4, 10.95, wall)
                slopes(o, 6.9, far - 1.35, [(m - .95, 10.95), (m, 12.05), (m + .95, 10.95)], 10.9, front["gable"], roof, (0, .25), (.2, .2), axis="t", pattern="timber")
                panes(o, "back", far - 1.35, [(m, 1.1, 10.0, 11.1, 2)], p["colors"]["frame"])

    for way, backs in (("245782217", (1.4, 5.1)), ("245782220", (1.6, 5.3)), ("245782214", (2.2, 5.7)), ("245781869", (2.0, 5.6)), ("245781870", (2.0, 5.5)),
                       ("245781683", (2.1, 5.6)), ("245782221", (1.4, 5.1)), ("245782215", (1.3, 5.1)), ("244223887", (2.1, 5.7))):
        terrace(way, backs)

    @town("244948452", "one glazed bay and one wide gable where two corner bays stand in fields of brick, with three small gables over the eaves and a cross ridge over the yard")
    def maja_7(p, o):
        brick, white, roof, dark = "#a5523f", "#f0eee8", "#7a4a40", "#3e3a38"
        p["storeys"], p["blocks"] = [], []
        p["front"] = dict(p["front"], doors=[], gables=[])
        p["front"].pop("gate", None)
        p["roof"]["dormers"] = []
        p["colors"].update(wall=white, roof=roof, trim=white, gable=white)
        flat(p, 0, 8.3)
        flat(p, 1, 8.3)
        p["eave_m"] = 8.3
        slopes(o, 0, 14.4, [(0, 8.45), (7.2, 12.3), (11.9, 9.7)], 8.3, white, roof, (.1, .1), (.35, .3))
        slopes(o, 7.4, 16.7, [(3.4, 9.6), (6.2, 11.4), (10.6, 9.0)], 8.3, white, roof, (0, .3), (.3, .3), axis="t")
        for a, b in ((0, 3.7), (10.9, 14.4)):                                               # the brick fields and the bays set on the corner
            m = (a + b) / 2
            o.box("front", 0, a, m - 1.0, 0, .1, 0, 8.4, brick)
            o.box("front", 0, m + 1.0, b, 0, .1, 0, 8.4, brick)
            o.box("front", 0, m - 1.0, m + 1.0, 0, .06, 3.2, 3.8, brick)
            for low, high, color in ((3.8, 5.1, white), (5.1, 6.9, GLASS), (6.9, 8.2, white), (8.2, 9.75, GLASS)):
                _loft(o, "d", -1.0, 0, (m - .22, m + .22, low, high), (m - 1.0, m + 1.0, low, high), color)
            for y in (5.05, 6.85, 8.15, 9.7):
                _loft(o, "d", -1.06, 0, (m - .27, m + .27, y, y + .1), (m - 1.05, m + 1.05, y, y + .1), dark)
            o.block(m - 1.05, m + 1.05, 0, 3.2, 8.3, 9.75, white)
            slopes(o, -.9, 4.2, [(m - 1.05, 9.75), (m, 10.6), (m + 1.05, 9.75)], 9.7, roof, roof, (.15, 0), (.25, .25), axis="t")
        m = 7.2                                                                              # the gable in the middle
        o.block(m - 1.6, m + 1.6, -.02, 2.5, 8.3, 9.6, white)
        slopes(o, -.02, 4.0, [(m - 1.6, 9.6), (m, 10.6), (m + 1.6, 9.6)], 9.5, white, roof, (.25, 0), (.25, .25), axis="t")
        panes(o, "front", -.02, [(6.45, 1.0, 8.6, 9.95, 1), (7.95, 1.0, 8.6, 9.95, 1)], dark)
        panes(o, "front", 0, [(t, 1.05, 5.0, 6.75, 1) for t in (4.75, 6.4, 8.0, 9.65)], dark)
        o.box("front", 0, 3.7, 10.9, 0, .08, 0, 3.7, brick)                                  # the shop between its brick piers
        panes(o, "front", -.08, [(5.4, 2.4, .8, 2.9, 3), (9.0, 2.4, .8, 2.9, 3)], "#7a3a2e")
        o.box("front", 0, .8, 3.0, 0, .06, 0, 3.2, dark)
        leaf(o, "front", -.06, 2.3, 1.0, .1, 2.4, dark)
        o.box("front", 0, 11.2, 14.1, 0, .07, 0, 3.0, "#6d5548")
        for y in (.6, 1.2, 1.8, 2.4):
            o.box("front", 0, 11.2, 14.1, .06, .085, y, y + .05, "#54413a")
        panes(o, "back", 16.7, [(t, 1.2, y, y + 1.5) for t in (5.2, 8.6) for y in (1.6, 4.9)], dark)

    @edit("978800658", "a gable at both ends of the long roof, which are hipped, the cross roof 0.5 m too low and the low part to the yard missing")
    def rajgrodzka_190a(p, o):
        wall, roof = p["colors"]["wall"], p["roofs"][0]["color"]
        p["roofs"] = [dict(p["roofs"][1], ridge_m=7.35)]
        p["blocks"] = [b for b in p["blocks"] if not (b["from_m"] > 4.8 and b["rect_m"][2] > 15.8)]
        ridged(o, .5, 15.9, [(.5, 4.25), (5.95, 8.75), (11.4, 4.25)], 4.05, wall, roof, ((4.25, 5.2), (4.25, 5.0)), .45, axis="t")
        slopes(o, .45, 4.4, [(3.9, 5.2), (5.95, 7.1), (8.0, 5.2)], 4.1, wall, roof, (.4, 0), (.35, .35), axis="t")
        for b in p["blocks"]:
            if b["rect_m"][2] > 15.8 and b["to_m"] < 3:
                b["rect_m"][2:] = [round(v + 4.0, 3) for v in b["rect_m"][2:]]
        o.block(.5, 11.4, 15.9, 19.9, 0, 3.2, wall)
        o.block(.2, 11.7, 15.7, 20.2, 3.2, 3.4, roof)

    @town("245166447", "the round gable 1.2 m too high, and the three dormers to the yard missing")
    def mostowa_8(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        p["front"]["gables"][0].update(eave_m=10.45, peak_m=11.6)
        p["roof"]["dormers"] = []
        for a, b, low, top in ((.5, 3.4, 9.7, 11.0), (6.3, 11.4, 9.7, 11.3), (14.5, 17.6, 9.7, 11.0)):
            o.block(a, b, 9.5, 13.02, 8.9, low, wall)
            slopes(o, 8.0, 13.02, [(a, low), ((a + b) / 2, top), (b, low)], low - .1, wall, roof, (0, .3), (.3, .3), axis="t")
            panes(o, "back", 13.02, [((a + b) / 2, 1.5, 8.6, 10.0, 2)], "#4a4a4a")

    @town("440050147", "a hipped roof where a high gable stands to the street on the left, with a ridge of its own over the whole depth, and the stairs to the porch missing")
    def slowackiego_16b(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        flat(p, 0, 9.5)
        flat(p, 1, 9.5)
        p["eave_m"] = 9.5
        slopes(o, 0, 12.4, [(.0, 9.75), (3.7, 13.1), (6.9, 10.2)], 9.5, wall, roof, (.5, .3), (.35, 0), axis="t")
        slopes(o, 3.7, 12.2, [(0, 9.65), (6.0, 12.5), (15.4, 10.1)], 9.5, wall, roof, (0, .3), (.5, .4))
        slopes(o, 12.2, 15.0, [(0, 9.65), (6.0, 12.5), (12.4, 9.6)], 9.5, wall, roof, (0, .4), (.5, .4))
        panes(o, "front", 0, [(3.7, 1.3, 10.0, 11.4, 2)])
        p["blocks"] = [b for b in p["blocks"] if not (5.0 < b["rect_m"][0] and b["rect_m"][1] < 7.0 and b["to_m"] < 6 and b["rect_m"][2] > -.2)]
        leaf(o, "front", 0, 6.0, 1.1, 3.05, 5.2, "#5f4438")
        for n in range(9):
            o.box("front", 0, 5.1, 6.9, 0, 1.4 + .3 * n, 0, round(3.0 - .33 * n, 2), "#8d5a4c")
        for t in (4.9, 6.9):
            o.block(t, t + .18, -1.35, 0, 0, 5.35, wall)
        slopes(o, -1.4, 0, [(4.8, 5.3), (6.0, 6.0), (7.2, 5.3)], 5.25, wall, roof, (.15, 0), (.2, .2), axis="t")

    @town("244854869", "the house stood 1.1 m too far to the right, and the gable to the yard was missing")
    def nadrzeczna_91(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        o.block(3.15, 6.3, 5.5, 7.95, 0, 5.55, wall)
        slopes(o, 3.75, 7.95, [(3.15, 5.6), (4.72, 7.2), (6.3, 5.6)], 5.5, wall, roof, (0, .6), (.5, .5), axis="t")
        panes(o, "back", 7.95, [(4.72, 1.4, .9, 2.4), (4.72, 1.4, 3.7, 5.3)], "#684437")

    @town("245162691", "the two gabled dormers 1.6 m too high, and the wide one to the yard missing")
    def maja_14(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        for g, m in zip(p["front"]["gables"], (3.2, 9.3)):
            g.update(t0_m=m - 1.4, t1_m=m + 1.4, eave_m=9.75, peak_m=10.75)
            g["openings"][0].update(sill_m=8.85, height_m=1.25)
        o.block(4.4, 7.6, 9.5, 12.12, 8.5, 9.4, wall)
        slopes(o, 9.0, 12.12, [(4.4, 9.4), (6.0, 10.45), (7.6, 9.4)], 9.3, wall, roof, (0, .3), (.3, .3), axis="t")
        panes(o, "back", 12.12, [(6.0, 1.6, 8.0, 9.5, 2)], "#463b35")

    @edit("250101340", "the house stood 1 m too near to the street and the gable to the yard was missing")
    def kopernika_30(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        o.block(3.3, 7.7, 11.5, 13.6, 0, 8.6, wall)
        slopes(o, 7.75, 13.6, [(3.3, 8.6), (5.5, 10.5), (7.7, 8.6)], 8.5, wall, roof, (0, .35), (.4, .4), axis="t")
        panes(o, "back", 13.6, [(5.5, 1.8, y, y + 1.5) for y in (1.0, 4.0, 6.8)], "#4a4e52")

    @town("248213773", "the left part under a hipped roof of its own 1.6 m too high: both parts have one ridge along the street, and the slope of the left one comes forward over the front")
    def raginisa_22(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        flat(p, 0, 5.6)
        flat(p, 1, 5.6)
        p["eave_m"] = 5.6
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"][0] > 5 and -.1 < b["rect_m"][2] < 0 and b["rect_m"][3] == 0)]     # they hung in the air in front of the right part
        o.box("front", 3.4, 7.1, 9.6, 0, .08, .05, 2.6, "#3a302c")
        panes(o, "front", 3.4, [(8.1, 1.9, 3.3, 4.9, 2), (10.0, 1.4, 3.3, 4.9, 2)], "#694339")
        for b in p["blocks"]:
            r = b["rect_m"]
            if r[:2] == [0, 4.662] or r[0] == 0 and 4.6 < r[1] < 4.7:                       # the front of the left part, as wide as its roof
                b["rect_m"][1] = 6.7
                b["to_m"] = min(b["to_m"], 6.6)
            elif r[1] < 3.4 and r[3] < 0 and b["from_m"] > 6:
                b["from_m"], b["to_m"] = round(b["from_m"] - 1.65, 3), round(b["to_m"] - 1.65, 3)
            elif r[1] < 3.4 and r[3] < 0 and b["from_m"] > 2.5:
                b["from_m"], b["to_m"] = round(b["from_m"] - .8, 3), round(b["to_m"] - .8, 3)
        slopes(o, 0, 6.75, [(-.22, 6.6), (7.2, 9.75), (16.2, 6.1)], 5.6, wall, roof, (.4, .15), (.4, .3))
        slopes(o, 6.75, 11.1, [(3.4, 5.75), (8.4, 9.15), (16.2, 6.1)], 5.6, wall, roof, (0, .1), (.45, .3))

    @town("440049818", "two full storeys where the house has one, with two gabled dormers to the street and a low porch")
    def slowackiego_dom(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        p["storeys"] = p["storeys"][:1]
        p["eave_m"] = 4.65
        p["roof"]["parts"][0]["ridge_m"] = 6.7
        for m in (3.5, 10.9):
            o.block(m - 1.1, m + 1.1, -.03, 2.0, 4.6, 5.55, wall)
            slopes(o, -.03, 2.5, [(m - 1.1, 5.55), (m, 6.6), (m + 1.1, 5.55)], 5.5, wall, roof, (.3, 0), (.3, .3), axis="t")
            panes(o, "front", -.03, [(m, 1.1, 4.35, 5.6, 2)])

    # --- small faults
    @town("244872039", "the cornice at the height of the eaves crossing the windows of the second floor on the gabled front")
    def rynek_33(p, o):
        p["cornice"] = {"height_m": .02}

    @town("250115281", "the painted field lying straight while the front runs aslant, so that it ate the cornice and the sills")
    def zygmuntowska_50(p, o):
        lean = .3 / 8.8                                                                      # how fast the front draws back from the line it is measured on
        for b in p["blocks"]:
            t0, t1, d0, d1 = b["rect_m"]
            if b["color"] == "#e9e9e4" and d0 == -.02 and d1 == 0:
                low, high = b["from_m"], b["to_m"]
                b["rect_m"] = [t0, t1, -.02, round(t1 * lean, 3)]
                b.update(shape="loft", axis="t", ends_m=[[round(t0 * lean - .02, 3), round(t0 * lean, 3), low, high], [round(t1 * lean - .02, 3), round(t1 * lean, 3), low, high]])

    @town("439567096", "the railing before the wide window filled in with a black sheet")
    def wojska_polskiego_55c(p, o):
        p["blocks"] = [b for b in p["blocks"] if not (b["color"] == "#1e1e1e" and b["rect_m"][1] - b["rect_m"][0] > 2 and b["to_m"] - b["from_m"] > .5)]

    @edit("250102553", "the strip of sheet along the walls coming up through the tiles")
    def zabia_9(p, o):
        for b in p["bodies"][:2]:
            b["coping"] = False

    # --- side streets
    def drop(b, low, high):
        b["from_m"], b["to_m"] = round(low, 3), round(high, 3)

    @town("247162944", "one hipped roof over the whole house 1.5 m too high over the street: the covered terrace has a low slope of its own, and one rail hung in the air")
    def staszica_30(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        flat(p, 0, 6.5)
        p["eave_m"] = 6.5
        p["blocks"] = [b for b in p["blocks"] if b["from_m"] < 11]
        f = lambda y: y if y < 2.8 else y - .5 if y <= 5.1 else 4.6 + (y - 5.1) * .66  # noqa: E731
        for b in p["blocks"]:
            if b["to_m"] > 10:                                    # the balusters went on through the roof
                b["to_m"] = 6.4
            if b["rect_m"][3] <= .21 and b["rect_m"][2] > -2.1 and b["from_m"] > 2.8:
                drop(b, f(b["from_m"]), f(b["to_m"]))
        for b in p["blocks"]:
            if b["rect_m"] == [-.5, 9.6, -2.0, .2]:
                b["to_m"] = 6.72
        slopes(o, 0, 9.1, [(0, 6.65), (3.4, 7.75)], 6.5, wall, roof, (.45, .45), (1.7, 0))
        ridged(o, 0, 9.1, [(3.4, 8.2), (7.6, 9.95), (12.3, 8.1)], 6.5, wall, roof, ((8.2, 4.2), (8.2, 4.2)), .4)

    @edit("439567036", "the cross gable to the yard 2 m too high, the low part beside it missing")
    def wilcza_21(p, o):
        roof = p["roofs"][0]["color"]
        p["roofs"][1].update(eave_m=3.55, ridge_m=4.75)
        p["blocks"] = [b for b in p["blocks"] if not (b["to_m"] - b["from_m"] < .2 and b["from_m"] > 5 and b["rect_m"][2] < 5) and not (b["from_m"] > 3.3 and b["rect_m"][0] >= 5 and b["rect_m"][3] <= .02)]
        for b in p["blocks"]:
            if b["rect_m"][:3] == [5.2, 8.1, 0] and b["to_m"] > 5:
                b["to_m"] = 3.5
        o.block(.1, 5.2, .3, 2.72, -.4, 2.35, p["colors"]["wall"])
        slab(o, -.1, 5.3, .05, 2.75, 2.4, 2.75, roof)
        panes(o, "front", .3, [(1.5, 1.2, .9, 2.0, 2), (3.9, 1.2, .9, 2.0, 2)])

    @town("247163568", "one hipped roof cut short at the right, over which a low lean-to was drawn: the full height goes on to the right end, and a long slope falls to the yard")
    def konarskiego_24(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        flat(p, 0, 8.3)
        p["eave_m"] = 8.3
        p["annexes"] = []
        ridged(o, 0, 10.8, [(0, 8.85), (5.9, 11.2), (9.4, 9.8)], 8.3, wall, roof, ((9.8, 2.9), (9.8, 2.9)), .5)
        slopes(o, 0, 7.6, [(9.4, 9.8), (13.6, 8.45)], 8.3, wall, roof, (.4, .3), (0, .4))

    @edit("439594799", "a gabled roof where one slope climbs from the street to the yard, with a flat part standing up in the middle of the front")
    def warynskiego_18(p, o):
        wall, roof = p["colors"]["wall"], p["roofs"][0]["color"]
        del p["roofs"][0]
        p["bodies"][0]["height_m"] = 5.5
        p["bodies"][1].update(rect_m=[4.3, 10.2, 0, 2.9], height_m=6.35)
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"][2] > .2 and b["rect_m"][3] < 4 and b["to_m"] > 6.6) and not (b["to_m"] > 6.6 and b["rect_m"][3] < 1)]
        slopes(o, 0, 12.2, [(0, 5.6), (6.1, 8.6)], 5.5, wall, roof, (.4, .4), (.5, .1))
        slab(o, 4.1, 10.4, -.4, 3.1, 6.4, 6.95, roof)

    @town("252116197", "the steep gable too wide and a flat roof beside it: a roof with a ridge along the street, crossed at the left by a steep gable that hangs far over the wall")
    def malinowa_15(p, o):
        wall, roof = p["colors"]["wall"], "#6a6462"
        flat(p, 0, 7.2)
        p["blocks"] = [b for b in p["blocks"] if not (b["from_m"] > 7.1 and b["rect_m"][3] == 10.0 or b.get("shape") == "panel")]
        for b in p["blocks"]:
            if b["from_m"] > 7.6 and b["rect_m"][0] > 4.5 and b["rect_m"][3] <= .01:
                drop(b, b["from_m"] - .5, b["to_m"] - .5)
        slopes(o, 1.9, 7.9, [(0, 8.5), (4.9, 11.5), (10.0, 8.5)], 7.2, wall, roof, (0, 0), (.3, .4))
        slopes(o, 0, 10.0, [(0, 7.8), (1.95, 11.2), (3.55, 8.5)], 7.2, wall, "#3e3632", (.7, .2), (1.3, 0), axis="t", pattern="timber_upright")

    @town("252113641", "a full second storey over the whole front where the roof comes down to the ground floor on the left, and only the right part stands up with its balcony")
    def bociania_12(p, o):
        wall, roof = p["colors"]["wall"], "#a9adb0"
        flat(p, 0, 3.4)
        p["eave_m"] = 3.4
        p["storeys"] = [s for s in p["storeys"] if s["sill_m"] < 3]
        kept = []
        for b in p["blocks"]:
            if -1.65 < b["rect_m"][2] and b["rect_m"][3] <= 0 and b["from_m"] > 2.6:       # the balcony before the raised part only
                if b["rect_m"][1] < 5.1:
                    continue
                b["rect_m"][0] = max(5.1, b["rect_m"][0])
            kept.append(b)
        p["blocks"] = kept
        slopes(o, 0, 9.2, [(0, 3.6), (4.7, 8.0), (9.2, 3.8)], 3.4, wall, roof, (.35, 0), (.35, .35))
        o.block(5.1, 9.2, 0, 4.5, 3.3, 6.2, wall)
        slab(o, 4.95, 9.2, -.3, 4.7, 6.2, 8.0, roof)
        panes(o, "front", 0, [(6.3, 1.5, 4.0, 5.6, 2)], p["colors"]["frame"])
        leaf(o, "front", 0, 8.2, .95, 3.2, 5.6, p["colors"]["frame"])
        o.box("front", 0, 7.9, 8.5, 0, .12, 3.7, 5.45, GLASS)

    @town("439564853", "a roof along the street where the gable stands to the street, and a flat raised part missing on the left")
    def storczykowa(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        p["eave_m"] = 7.5
        p["roof"]["parts"][0].update(ridge="perpendicular", ridge_m=9.85, eave_m=7.5)
        p["roof"]["parts"][1] = dict(kind="flat", ridge="parallel", rect_m=[0.0, 3.35, 9.05, 11.07], eave_m=1.6, ridge_m=1.66, overhang_m=0)
        p["annexes"] = [*(p.get("annexes") or []), dict(rect_m=[-.3, 3.6, 9.06, 11.3], height_m=1.6)]
        o.block(0, 4.5, 1.0, 4.3, 7.4, 9.05, wall)
        o.block(-.2, 4.6, .8, 4.5, 9.05, 9.2, "#b9bec0")
        panes(o, "front", 0, [(4.86, 1.1, 8.0, 8.9, 1)], p["colors"]["frame"])

    @edit("439594859", "a gabled roof 1 m too high and dormers 1.3 m too high, set back from the front: the ends are hipped and the slope to the yard goes on over the low part")
    def gajowa_3a(p, o):
        wall, roof = p["colors"]["wall"], p["roofs"][0]["color"]
        del p["roofs"][0]
        for q in p["roofs"][:2]:
            q["rect_m"][2:] = [.1, 4.3]
            q.update(eave_m=4.95, ridge_m=6.2)
        kept = []
        for b in p["blocks"]:
            r = b["rect_m"]
            if 1.2 < r[2] < 1.5 and b["from_m"] > 4.3:                                       # the dormers stand on the front wall
                r[2:] = [round(r[2] - 1.3, 3), round(r[3] - 1.3, 3)]
                drop(b, b["from_m"] - .95, b["to_m"] - 1.05)
            elif b["from_m"] > 4.5 and (r[1] < .1 or r[0] > 10.9) or b["from_m"] > 2.9 and b["to_m"] < 3.3 and r[2] > 10:
                continue
            kept.append(b)
        p["blocks"] = kept
        p["bodies"][1].update(rect_m=[0.0, 11.0, 11.0, 12.9], height_m=2.6)
        p["outline_m"] = [list(b["rect_m"]) for b in p["bodies"]]
        ridged(o, 0, 11.0, [(0, 3.95), (4.9, 6.75), (8.4, 5.45)], 3.8, wall, roof, ((5.45, 2.8), (5.45, 2.8)), .4)
        slopes(o, 0, 11.0, [(8.4, 5.45), (12.9, 2.8)], 2.6, wall, "#a5453a", (.3, .3), (0, .4))

    @town("237779747", "the house stood 0.6 m too far to the right")
    def grzybieniowa_13(p, o):
        p["roof"]["parts"][0]["ridge_m"] = 11.35

    @edit("439594752", "the ridge along the street where it runs from the street to the yard")
    def saperow_11(p, o):
        p["bodies"][0]["height_m"] = 9.05
        p["roofs"][0].update(ridge="perpendicular", eave_m=9.2, ridge_m=9.95)

    @town("247403343", "a hipped roof with its ridge in the middle: the ridge lies 3.7 m from the street, between a steep slope and a long flat one, and the porch before the door was missing")
    def kasztanowa_30(p, o):
        wall, roof, door, frame = p["colors"]["wall"], p["colors"]["roof"], p["colors"]["door"], p["colors"]["frame"]
        flat(p, 0, 3.4)
        p["eave_m"] = 3.4
        p["front"]["doors"] = []
        p["storeys"][0]["bays_t_m"] = [1.7, 9.1]
        slopes(o, 0, 10.5, [(0, 3.6), (3.7, 6.85), (10.5, 5.85)], 3.4, wall, roof, (.3, .3), (.35, .3))
        o.block(3.4, 7.7, -2.5, 0, 0, 2.95, wall)
        slab(o, 3.15, 7.95, -2.8, .1, 3.0, 3.65, roof)
        panes(o, "front", -2.5, [(4.2, .8, 1.2, 2.6, 2), (6.9, .8, 1.2, 2.6, 2)], frame)
        leaf(o, "front", -2.5, 5.55, 1.0, .35, 2.5, door, steps=1)

    @town("252114478", "the house stood 1.4 m too far to the right and to the street")
    def lakowa_18(p, o):
        p["roof"]["parts"][0]["ridge_m"] = 9.1

    @town("440039932", "one hipped roof over the whole width: it ends 3 m before the right end, where one slope falls over the open corner")
    def klubowa_3(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        flat(p, 0, 6.1)
        p["eave_m"] = 6.1
        for b in p["blocks"]:
            if b["from_m"] == 7.0:
                drop(b, 6.65, 6.85)
            elif b["to_m"] > 7 and b["rect_m"][3] <= 1.7:
                b["to_m"] = 6.65 if b["rect_m"][0] < 5 else 6.0
        ridged(o, 0, 9.5, [(0, 7.0), (5.2, 9.2), (9.74, 7.35)], 6.1, wall, roof, ((7.35, 4.4), (7.45, 4.0)), .4)
        slopes(o, 2.8, 9.74, [(9.5, 7.45), (12.49, 6.2)], 6.1, wall, roof, (1.6, .35), (0, .4), axis="t")

    @town("247160662", "a gable of its own where the house is the right half of one wide gable: a single low slope falls from the wall of the neighbour to the right, 0.5 m lower over the street")
    def dabrowskiej_17(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        flat(p, 0, 7.0)
        p["eave_m"] = 7.0
        p["blocks"] = [b for b in p["blocks"] if not (b["from_m"] == 7.9 and b["to_m"] == 8.5)]
        for s in p["storeys"]:
            if s["sill_m"] == 6.2:
                s.update(sill_m=5.85, height_m=1.05)
        slopes(o, 0, 4.4, [(0, 8.6), (8.3, 7.1)], 7.0, wall, roof, (1.3, 0), (0, .5), axis="t")
        slopes(o, 4.4, 13.3, [(0, 9.15), (8.3, 7.5)], 7.0, wall, roof, (0, .4), (0, .5), axis="t")

    @edit("439594748", "the ridge in the middle of the house: it lies 3.5 m from the street, and behind the steep slopes there is a low part")
    def limanowskiego_6(p, o):
        wall, roof = p["colors"]["wall"], p["roofs"][0]["color"]
        p["roofs"] = []
        p["blocks"] = [b for b in p["blocks"] if not (b["from_m"] > 2.9 and b["rect_m"][2] > .1 and (b["rect_m"][1] < .1 or b["rect_m"][0] > 8))]
        slopes(o, 0, 8.1, [(0, 3.2), (3.5, 6.75), (7.3, 3.5)], 2.75, wall, roof, (.35, .35), (.35, 0))
        slopes(o, 0, 8.1, [(7.3, 3.45), (10.7, 2.95)], 2.75, wall, roof, (.2, .2), (0, .35))

    @edit("440236502", "the ridge 1 m too high and the eaves of the street 1.5 m too low, so that the roof of the raised front stood in the slope")
    def sarnia_11(p, o):
        wall, roof = p["colors"]["wall"], p["roofs"][0]["color"]
        p["roofs"] = []
        slopes(o, 0, 9.6, [(0, 8.1), (4.7, 11.6), (10.6, 8.35)], 6.65, wall, roof, (.35, .35), (.2, .4))
        for b in p["blocks"]:
            if b["rect_m"] == [1.2, 8.2, 1.0, 5.0]:
                b["rect_m"][2], b["to_m"] = 0, 9.35
            elif .85 < b["rect_m"][2] < 1 and b["from_m"] > 6.7:
                b["rect_m"][2:] = [round(v - 1.0, 3) for v in b["rect_m"][2:]]
            elif b["rect_m"] == [.7, 8.7, .4, 5.4]:
                b["rect_m"][2], b["from_m"], b["to_m"] = -.6, 9.35, 9.6

    @town("252118567", "one gable over the whole front: the left part has its eaves to the street, only the right one stands as a steep gable that hangs far over the balconies")
    def agrestowa_6(p, o):
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        flat(p, 0, 7.4)
        p["eave_m"] = 7.4
        for b in p["blocks"]:
            if b["from_m"] > 8.5 and b["rect_m"][3] <= 0:
                b["rect_m"] = [round(b["rect_m"][0] + 4.3, 3), round(b["rect_m"][1] + 4.3, 3), round(b["rect_m"][2] + 1.5, 3), round(b["rect_m"][3] + 1.5, 3)]
                drop(b, b["from_m"] - .35, b["to_m"] - .35)
        slopes(o, 0, 5.6, [(0, 7.75), (4.8, 10.75), (10.1, 8.0)], 7.4, wall, roof, (.25, 0), (.25, .3), pattern="timber")
        slopes(o, 1.5, 10.1, [(4.5, 7.6), (6.75, 10.3), (8.0, 8.75)], 7.4, wall, roof, (1.6, .3), (.1, .9), axis="t", pattern="timber")

    @edit("377721077", "a gabled roof along the street where the ridge runs to the yard, right of the middle, with a long slope falling to the left")
    def mlodosci_47a(p, o):
        wall, roof = p["colors"]["wall"], p["roofs"][0]["color"]
        p["roofs"] = []
        p["bodies"][0]["height_m"] = 4.3
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"][:2] == [0, 9.4] and b["from_m"] > 5.5)]
        for b in p["blocks"]:                                     # the windows of the attic, under the lower side
            if b["from_m"] >= 3.8 and b["to_m"] < 5.4 and (b["rect_m"][1] < .05 or b["rect_m"][2] > 12.3 and b["rect_m"][1] < 5.2):
                low, high = b["from_m"], b["to_m"]
                drop(b, 3.35 + (low - 3.81) * .65, 3.35 + (high - 3.81) * .65)
        slopes(o, 2.5, 12.4, [(0, 4.55), (6.4, 6.65), (9.4, 6.3)], 4.3, wall, roof, (.2, .4), (.35, .35), axis="t")

    @edit("440237509", "a gable where one slope climbs from left to right over two thirds of the house, and the rest is one storey high")
    def bystra_13a(p, o):
        wall, roof = p["colors"]["wall"], p["roofs"][0]["color"]
        p["roofs"] = []
        p["bodies"][0].update(rect_m=[.3, 6.6, 0.0, 8.5], height_m=5.3)
        p["bodies"].append(dict(p["bodies"][0], rect_m=[.3, 6.6, 8.45, 12.1], height_m=2.75))
        p["outline_m"] = [list(b["rect_m"]) for b in p["bodies"]]
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"] == [.3, 6.6, 0.0, 12.1] and b["from_m"] > 4)]
        slopes(o, 0, 8.5, [(.3, 5.45), (6.6, 6.5)], 5.3, wall, roof, (.3, .1), (.3, .3), axis="t")
        slab(o, .1, 6.8, 8.5, 12.4, 3.4, 2.85, roof)

    @edit("439595259", "one gable over the whole house: the steep one stands over the right part only, beside a low slope at the left, and a third roof falls to the yard")
    def stawy_9(p, o):
        wall, roof, gable = p["colors"]["wall"], p["roofs"][0]["color"], p["roofs"][0]["gable"]
        p["roofs"] = []
        p["bodies"][0]["height_m"] = 2.1
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"] == [0, 6.0, 1.0, 10.9] and b["from_m"] > 2) and not (b["from_m"] > 2.9 and b["rect_m"][3] < 1.0)
                       and not (.8 < b["rect_m"][2] < 1 and b["rect_m"][3] < 1.1 and 1.05 < b["from_m"] < 1.2)]   # a blind wall of boards
        for b in p["blocks"]:
            if b["rect_m"][1] < .05 and 2 < b["to_m"] < 2.8:
                drop(b, b["from_m"] - .4, b["to_m"] - .4)
            if b["rect_m"][2] >= 10.85 and b["to_m"] > 2:                       # the wall to the yard is lower than was drawn
                b["from_m"], b["to_m"] = round(b["from_m"] * .72, 3), round(b["to_m"] * .72, 3)
        slopes(o, 1.0, 6.4, [(0, 2.55), (1.9, 2.75), (3.7, 4.15), (6.0, 2.55)], 2.1, gable, roof, (.3, .4), (.35, 0), axis="t", pattern="timber_upright")
        slopes(o, 0, 6.0, [(4.6, 3.3), (6.4, 4.75), (10.9, 2.45)], 2.1, wall, roof, (.3, .3), (0, .4), pattern="timber")

    @edit("377719017", "the ridge in the middle of the house: it lies 2.5 m further to the right, and the right side wall is 1.4 m higher than the left")
    def mlodosci_38a(p, o):
        wall, roof = p["colors"]["wall"], p["roofs"][0]["color"]
        p["roofs"] = []
        p["bodies"][0]["height_m"] = 5.4
        kept = []
        for b in p["blocks"]:
            r = b["rect_m"]
            if r == [0, 10.6, 0, 11.2] and b["from_m"] > 5:
                continue
            if b["from_m"] >= 6.2 and b["to_m"] <= 8.6 and (r[3] <= .03 or r[2] > 11):   # the boards and windows of the gable
                r[0], r[1] = round(r[0] + 1.5, 3), round(r[1] + 1.5, 3)
            kept.append(b)
        p["blocks"] = kept
        slopes(o, 0, 11.2, [(0, 5.55), (6.9, 10.0), (10.6, 7.15)], 5.4, wall, roof, (.6, .5), (.7, .3), axis="t")

    @town("440237305", "a hipped roof with its ridge in the middle: the ridge lies 3.6 m from the street, and behind it a long slope falls gently to the yard over the wing too")
    def wiejska_72(p, o):
        wall, roof = p["colors"]["wall"], "#815240"
        flat(p, 0, 3.8)
        p["eave_m"] = 3.8
        for b in p["blocks"]:
            if 3 < b["from_m"] < 3.6 and 4 < b["rect_m"][0] < 5:                                    # the lantern hangs under the eaves
                drop(b, 2.75, 3.4)
        slopes(o, 0, 10.7, [(0, 4.0), (3.6, 6.5), (6.5, 5.9)], 3.8, wall, roof, (.25, .25), (.4, 0))
        slopes(o, 0, 8.8, [(6.5, 5.9), (8.9, 5.5)], 3.8, wall, roof, (.25, .25), (0, .3))
        slopes(o, 0, 3.5, [(8.9, 5.5), (12.5, 4.95)], 3.8, wall, roof, (.25, .25), (0, .4))

    @edit("246282071", "the wing to the yard twice as high as it is")
    def ustronie_10(p, o):
        p["bodies"][2]["height_m"] = 3.55
        kept = []
        for b in p["blocks"]:
            r = b["rect_m"]
            if r[2] == 10.85 and b["from_m"] > 7:
                b["from_m"], b["to_m"] = 3.55, 3.75
            elif b["from_m"] > 3.3 and r[2] > 11.1 or b["from_m"] < 3.5 < b["to_m"] and r[2] > 13.8:
                continue
            kept.append(b)
        p["blocks"] = kept

    @edit("246282067", "a gabled roof over the whole width and 0.7 m too high: the last 2 m at the right are a low garage with a flat roof")
    def ustronie_9(p, o):
        wall, roof = p["colors"]["wall"], p["roofs"][0]["color"]
        p["roofs"] = []
        p["bodies"][0].update(rect_m=[0.0, 12.5, 1.4, 9.3], height_m=4.3)
        p["bodies"].append(dict(p["bodies"][0], rect_m=[12.45, 14.4, 1.4, 9.3], height_m=3.2))
        p["outline_m"] = [list(b["rect_m"]) for b in p["bodies"]]
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"] == [0.0, 14.4, 1.4, 9.3] and b["from_m"] > 4) and not (b["rect_m"][0] > 14 and b["to_m"] > 2.9)]
        slopes(o, 0, 12.5, [(1.4, 4.75), (5.9, 9.1), (9.3, 6.0)], 4.3, wall, roof, (.4, .4), (.6, .5))
        o.block(12.4, 14.6, 1.2, 9.5, 3.2, 3.38, roof)


def apply(models, h, size=lambda model: None):
    import okapy64
    from market import mellow
    today, k = _kit(h)
    _drawings(k)
    done, earlier = 0, {}
    for model in models:
        way = model["target"].rsplit("-", 1)[-1]
        if way in OLD_VIEW:
            earlier[way] = dict(recipe=model["recipe"], params=deepcopy(model["params"]))
        if way in LEAN:
            *row, more, why = LEAN[way]
            okapy64.lean(model, *row, size=size(model), **more)
            if way not in WHY:
                WHY[way] = why
        said = f"{model['evidence']} Set right after Street View and the surface model of 2025 (round 65): before, {WHY.get(way)}."
        if way in TOWN:
            if model["recipe"] != "town_house":
                raise ValueError(f"{way} is no town_house")
            p, o = deepcopy(model["params"]), today._School(h)
            TOWN[way](p, o)
            p["blocks"] = (p.get("blocks") or []) + o.j.blocks
            model["params"] = p
        elif way in EDITS:
            if model["recipe"] != "estate_block":
                raise ValueError(f"{way} is no estate_block")
            p, o = deepcopy(model["params"]), today._School(h)
            EDITS[way](p, o)
            p["blocks"] = (p.get("blocks") or []) + o.j.blocks
            model["params"] = p
        elif way in HOUSES:
            f, keep, kept_by = HOUSES[way]
            old, o = model["params"], today._School(h)
            o.skylights = []
            f(o, old["colors"])
            fresh = dict(bodies=o.bodies, stacks=o.stacks, paint=o.paint, roofs=o.roofs, lettering=o.letters, blocks=o.j.blocks)
            if o.skylights:
                fresh["skylights"] = o.skylights
            _shut(fresh)
            fresh = mellow(fresh)
            kept = [deepcopy(b) for b in old.get("blocks") or [] if keep(b)]
            for b in kept if kept_by else []:
                b["rect_m"][2:] = [round(v + kept_by, 3) for v in b["rect_m"][2:]]
            wall, roof = fresh["bodies"][0]["color"], old["colors"]["roof"]
            colors = dict(old["colors"], wall=wall, roof=roof, base=wall)
            model.update(recipe="estate_block", params={"front_at": old["front_at"], "base_m": .1, "sills_m": [1.0], "colors": {n: c for n, c in colors.items() if isinstance(c, str) and n not in ("chimney", "stone", "side", "gable")},
                                                        "outline_m": [list(b["rect_m"]) for b in o.bodies], **fresh, "blocks": kept + fresh["blocks"]})
            said = f"{model['evidence']} Drawn anew after Street View and the surface model of 2025 (round 65): before, {WHY[way]}."
        elif way not in LEAN:
            continue
        model["evidence"] = said
        done += 1
    EARLIER.write_text(json.dumps(dict(sorted(earlier.items())), ensure_ascii=False, indent=1) + "\n")
    return done


def old_view(rows):
    """the houses of OLD_VIEW as they were drawn before: the old view starts from that shape"""
    earlier = json.loads(EARLIER.read_text())
    return [dict(m, **deepcopy(earlier[m["target"][17:]])) if m["target"][17:] in earlier else m for m in rows]
