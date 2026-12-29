"""Round 63: houses drawn anew after Street View and the surface model of 13 May 2025.

Lifting single parts was not enough here: the old drawing had another plan than the roof, a wing was missing, or the slopes of the two sides differ.
Each function draws one house in its street frame (t metres along the front from the left, d into the plot, heights above the ground at the house).
What was well drawn before the front (fences, bushes, steps) stays; `keep` says which of the old boxes do.
"""
from copy import deepcopy

HOUSES = {}
EDITS = {}
W = "#f1f0eb"
WHY = {}   # way: what was wrong


def draw(way, why, keep=lambda b: b["rect_m"][3] < -1.3, stacks=False, **colors):
    def add(f):
        HOUSES[way], WHY[way] = (f, keep, stacks, colors), why
        return f
    return add


def edit(way, why):
    """A house whose drawn front stays: the function changes its bodies, roofs and boxes in place."""
    def add(f):
        EDITS[way], WHY[way] = f, why
        return f
    return add


def fold(o, t0, t1, points, base, wall, roof, over=.35, axis="d", thick=.14, pattern=None):
    """A roof of any profile: `points` are (distance, height) across it, the walls under it reach up to the slope. axis d: the profile runs into the plot, t: along the front (t0, t1 are then depths)."""
    def loft(a, b, ends0, ends1, color):
        lows, highs = [ends0[2], ends1[2]], [ends0[3], ends1[3]]
        u0, u1 = min(ends0[0], ends1[0]), max(ends0[1], ends1[1])
        o.block(*((u0, u1, a, b) if axis == "d" else (a, b, u0, u1)), min(lows), max(highs), color)
        o.j.blocks[-1].update(shape="loft", axis=axis, ends_m=[ends0, ends1], caps=[True, True])
    for (a, y), (b, z) in zip(points, points[1:]):
        if min(y, z) < base - .001:
            raise ValueError("the slope runs under the top of the wall")
        if max(y, z) - base > .02:
            loft(a, b, [t0, t1, base - .02, max(y, base)], [t0, t1, base - .02, max(z, base)], wall)
            if pattern:
                o.j.blocks[-1]["pattern"] = pattern
    (a, y), (b, z) = points[:2]
    first = (a - over, y - over * (z - y) / (b - a))
    (a, y), (b, z) = points[-2:]
    line = [first, *points[1:-1], (b + over, z + over * (z - y) / (b - a))]
    for (a, y), (b, z) in zip(line, line[1:]):
        loft(a, b, [t0 - over, t1 + over, y + .01, y + thick], [t0 - over, t1 + over, z + .01, z + thick], roof)


def _drawings(k, today, h):
    pane, leaf, stack, flight, slab, boards, upright = k.pane, k.leaf, k.stack, k.flight, k.slab, k.gable_boards, k.upright

    def panes(o, side, line, items, frame=W):
        """(middle, width, sill, head[, panes])"""
        for t, w, low, high, *n in items:
            pane(o, side, line, t - w / 2, t + w / 2, low, high, frame, panes=n[0] if n else 1 if w < .95 else 2 if w < 1.75 else 3)

    def posts(o, places, low, high, color, size=.14):
        for t, d in places:
            o.block(t - size / 2, t + size / 2, d - size / 2, d + size / 2, low, high, color)

    @draw("439594678", "ridge 1.7 m too low, the higher rear part and the right wing missing")
    def jacwieska_3(o, old):
        wall, dark, tin = "#ebe8e0", "#3a302c", "#8f8f8c"
        o.body(2.8, 11.2, 0, 4.7, 4.95, color=wall, plinth_m=.85)
        o.roof("gable", "perpendicular", (2.8, 11.2, 0, 4.7), 5.0, 8.95, .85, color=tin, gable=dark)
        o.body(1.6, 10.6, 4.7, 14.3, 5.95, color=wall, plinth_m=.85)
        o.roof("gable", "perpendicular", (1.6, 10.6, 4.7, 14.3), 6.0, 10.25, .5, color=tin, gable=dark)
        o.body(10.5, 16.2, 4.0, 10.9, 5.55, color=wall, plinth_m=.6)
        o.roof("gable", "parallel", (9.0, 16.2, 4.0, 10.9), 5.6, 8.15, .5, color=tin, gable=wall)
        o.box("front", 0, 2.82, 11.18, 0, .04, 4.1, 5.0, dark)                          # the balcony before the glazed gable
        o.box("front", 0, 3.6, 10.4, 0, 1.0, 4.0, 4.14, "#54463f")
        for y in (4.4, 4.7, 5.0):
            o.box("front", 0, 3.6, 10.4, .93, 1.0, y - .1, y + .06, "#54463f")
        panes(o, "front", 0, [(6.1, 1.5, 4.2, 6.2, 2), (8.0, 1.5, 4.2, 6.2, 2)], "#7a5a44")
        panes(o, "front", 0, [(6.5, 1.35, 2.35, 3.55, 2), (8.35, .7, 2.35, 3.55, 1)] + [(6.9, .85, .15, .65, 1), (9.4, .85, .15, .65, 1)])
        o.box("front", 0, 2.95, 4.5, 0, .03, 1.3, 3.7, "#2e2927")                       # an open recess on the left
        o.box("front", 0, 2.95, 4.5, .03, .1, 1.3, 2.1, "#54463f")
        panes(o, "front", 4.0, [(14.4, 1.0, 4.0, 5.2)])
        leaf(o, "front", 4.0, 12.4, .95, .6, 2.6, "#5a4238")
        slab(o, 11.6, 16.6, -.3, 4.0, 3.2, 3.2, "#6a4a40")                              # the roof of the terrace falls to the right
        o.j.blocks[-1].update(axis="t", ends_m=[[-.3, 4.0, 3.2, 3.3], [-.3, 4.0, 2.35, 2.45]])
        posts(o, [(16.2, 0), (13.9, 0), (11.8, 0)], 0, 2.4, "#6a4a40")
        for side, line in (("left", 1.6), ("right", 10.6)):
            panes(o, side, line, [(12.6, 1.2, 1.7, 3.0)])
        panes(o, "left", 1.6, [(7.0, 1.2, 1.7, 3.0), (9.8, 1.2, 1.7, 3.0)])
        panes(o, "right", 16.2, [(7.4, 1.2, 1.5, 2.8), (7.4, 1.1, 4.2, 5.4)])
        panes(o, "back", 14.3, [(4.0, 1.3, 1.7, 3.0), (8.0, 1.3, 1.7, 3.0), (6.1, 1.5, 4.7, 6.1)])
        stack(o, 4.9, 8.0, 7.5, 10.9, (.8, .6), "#8d8a84")
        stack(o, 8.0, 6.3, 7.5, 10.4, (.6, .6), "#8d8a84")

    @draw("439594698", "the house has grown to the rear by a storey under one long shallow slope", keep=lambda b: b["rect_m"][3] < 1.95 and b["to_m"] < 3.35, stacks="front")
    def jacwieska_1(o, old):
        wall, roof = "#b3b9bd", "#6a4f48"
        o.body(0, 10.8, 1.8, 14.1, 3.3, color=wall, plinth_m=.4)
        fold(o, 0, 10.8, [(1.8, 3.35), (6.0, 7.5), (14.1, 5.95)], 3.3, wall, roof)
        o.body(10.8, 14.4, 8.4, 14.1, 5.6, color=wall, plinth_m=.4)
        fold(o, 10.8, 14.4, [(8.4, 6.7), (14.1, 5.75)], 5.6, wall, roof, .3)
        panes(o, "left", 0, [(5.2, 1.0, 1.2, 2.6), (8.6, 1.2, 1.2, 2.6), (11.8, 1.2, 1.2, 2.6), (8.0, 1.1, 4.1, 5.4), (11.2, 1.1, 4.1, 5.4)])
        panes(o, "right", 14.4, [(11.2, 1.2, 1.2, 2.6), (11.2, 1.2, 3.8, 5.1)])
        panes(o, "back", 14.1, [(t, 1.3, y, y + 1.4) for t in (2.2, 5.4, 8.6, 12.4) for y in (1.1, 3.9)])
        panes(o, "front", 8.4, [(12.6, 1.2, 3.9, 5.2)])
        leaf(o, "front", 8.4, 12.6, 1.0, .4, 2.5, "#7a4038")
        stack(o, 5.6, 6.4, 7.0, 8.2, (.6, .5), "#8a5a4a")

    @draw("246282074", "the hipped roof 2 m too low and laid over the terrace on the right", keep=lambda b: b["rect_m"][3] < -2.5)
    def ustronie_1(o, old):
        wall, red, band = "#c9baa8", "#a8403a", "#ded5c6"
        o.body(0, 9.1, 0, 10.1, 8.5, color=wall, plinth_m=.5)
        o.roof("hip", "perpendicular", (0, 9.1, 0, 10.1), 8.55, 11.5, .45, color=red)
        for side, line, b in (("front", 0, 9.1), ("left", 0, 10.1), ("right", 9.1, 10.1), ("back", 10.1, 9.1)):
            for y in (4.35, 4.75):
                o.box(side, line, 0, b, 0, .04, y, y + .1, band)
        panes(o, "front", 0, [(6.8, 1.15, 5.1, 6.5, 2), (6.8, 1.15, 2.0, 3.4, 2), (2.0, .65, 7.65, 7.95, 1)])
        panes(o, "left", 0, [(3.2, 1.5, 5.1, 6.5, 2), (3.2, 1.5, 1.95, 3.35, 2), (8.3, .85, 5.1, 6.4, 1), (3.2, .9, .5, .95, 1)])
        leaf(o, "left", 0, 5.3, 1.0, 1.4, 3.4, "#5a3a32")
        slab(o, -2.2, 0, 2.2, 6.8, 4.0, 3.15, red)                                      # the porch: a red slope over the stairs along the wall
        o.block(-1.4, 0, 4.4, 5.9, 0, 1.4, "#a39b8e")
        for n in range(6):
            o.block(-1.4, 0, 5.9 + .3 * n, 6.2 + .3 * n, 0, 1.2 - .2 * n, "#a39b8e")
        posts(o, [(-2.0, 2.5), (-2.0, 6.4)], 0, 3.6, "#5a4238", .12)
        o.box("left", -1.4, 4.4, 5.9, -.05, 0, 1.4, 2.3, "#5a4238")
        o.body(9.1, 12.8, 0, 7.0, 1.3, color=wall, plinth_m=.4)                         # the terrace under a red sheet
        slab(o, 9.1, 13.1, -.3, 7.3, 4.2, 4.2, red)
        o.j.blocks[-1].update(axis="t", ends_m=[[-.3, 7.3, 4.45, 4.57], [-.3, 7.3, 4.1, 4.22]])
        posts(o, [(12.7, .1), (12.7, 3.5), (12.7, 6.9), (9.4, .1), (9.4, 6.9)], 1.3, 4.25, "#6a4636")
        for side, line, a, b in (("front", .1, 9.2, 12.8), ("right", 12.8, .1, 7.0)):
            upright(o, side, line, a, b, 1.3, 2.3, ("#6a4636", "#744d3b"), .2, .04)
        panes(o, "right", 9.1, [(8.6, 1.2, 2.0, 3.4), (3.0, 1.2, 5.1, 6.5), (7.4, 1.2, 5.1, 6.5)])
        panes(o, "back", 10.1, [(t, 1.3, y, y + 1.4) for t in (2.4, 6.6) for y in (2.0, 5.1)])
        for d in (4.2, 5.6):
            stack(o, 4.4, d, 10.6, 12.3, (.5, .5), "#8d5a4c")

    @draw("439594665", "the timber house stood where its new annexe is; the house itself lies nearer to the street", keep=lambda b: b["rect_m"][3] < -5.2)
    def sluzowa_8(o, old):
        wood, roof, frame, red = "#dedcd4", "#4b524f", "#b98f4e", "#a85b48"
        o.body(.2, 7.6, -4.1, .5, 3.0, color=wood, pattern="timber", plinth_m=.3)
        o.roof("hip", "parallel", (.2, 7.6, -4.1, .5), 3.1, 5.6, .4, color=roof)
        for t, w in ((2.95, 1.15), (5.05, .95)):
            pane(o, "front", -4.1, t - w / 2, t + w / 2, .95, 2.3, frame, panes=2, transom=.65, casing=frame)
        leaf(o, "front", -4.1, 6.75, .95, .35, 2.45, "#b98f4e")
        flight(o, "front", -4.1, 6.1, 7.4, .35, .9, "#a8a196", 3)
        pane(o, "left", .2, -2.4, -1.4, .95, 2.3, frame, panes=2, transom=.65, casing=frame)
        pane(o, "right", 7.6, -2.4, -1.4, .95, 2.3, frame, panes=2, transom=.65, casing=frame)
        o.body(.3, 9.7, .5, 10.4, 3.3, color="#d9d4c8", plinth_m=.3)                    # the annexe under red sheet: steep to the left, nearly flat above
        fold(o, .5, 10.4, [(.3, 3.45), (3.0, 5.8), (9.7, 5.75)], 3.3, "#d9d4c8", red, .25, axis="t")
        o.body(9.7, 11.7, 3.7, 7.2, 3.15, color="#cfcabf")
        o.block(9.6, 11.9, 3.5, 7.4, 3.15, 3.3, "#8a8782")
        panes(o, "right", 9.7, [(2.2, 1.2, 1.2, 2.6), (8.8, 1.2, 1.2, 2.6)])
        panes(o, "back", 10.4, [(2.6, 1.3, 1.2, 2.6), (6.6, 1.3, 1.2, 2.6)])
        panes(o, "left", .3, [(3.6, 1.1, 1.2, 2.5), (7.4, 1.1, 1.2, 2.5)])
        stack(o, 4.9, 3.6, 5.6, 6.7, (.7, .5), "#9a5b4a")

    @draw("377721101", "ridge drawn into the plot; the roof is nearly flat and the house runs 2.5 m deeper", keep=lambda b: b["rect_m"][3] < 1.45 and b["to_m"] < 7.4, stacks="front")
    def mlodosci_39a(o, old):
        wall, roof, tile = "#d8d6d0", "#4f4a48", "#7a6e5e"
        o.body(3.4, 9.0, 0, 13.5, 7.5, color=wall, plinth_m=.6)
        fold(o, 3.4, 9.0, [(0, 7.6), (6.6, 8.85), (13.5, 7.6)], 7.5, wall, roof, .4)
        o.body(0, 3.4, 1.2, 13.5, 5.0, color=wall, plinth_m=.6)
        fold(o, 0, 3.4, [(1.2, 5.05), (7.0, 8.8), (13.5, 7.55)], 5.0, wall, tile, .35)
        o.body(9.0, 10.6, 2.0, 12.6, 4.4, color=wall, plinth_m=.6)
        slab(o, 9.0, 10.8, 1.8, 12.8, 4.45, 5.2, tile)
        o.block(2.7, 6.3, 7.0, 10.2, 7.5, 10.2, "#5a5654", roof)                         # the box on the roof
        panes(o, "back", 13.5, [(t, 1.3, y, y + 1.35) for t in (1.7, 5.0, 7.6) for y in (1.9, 4.5)])
        panes(o, "left", 0, [(t, 1.1, y, y + 1.35) for t in (5.5, 10.5) for y in (1.9, 4.5)])
        panes(o, "right", 9.0, [(t, 1.1, y, y + 1.35) for t in (3.0, 7.0, 11.0) for y in (1.9, 4.5)])

    @draw("237779580", "the front stands 2.8 m farther from the street and the roof is folded, not gabled", keep=lambda b: b["rect_m"][3] < -.3)
    def ramotowskiego_47(o, old):
        wall, white, roof, frame = "#e9dcbd", "#f0eee6", "#5a4a44", "#7a4a34"
        o.body(4.3, 11.1, 2.8, 14.3, 4.8, color=wall, plinth_m=.4)
        fold(o, 4.3, 11.1, [(2.8, 5.3), (6.3, 6.1), (9.8, 4.95), (14.3, 6.05)], 4.8, wall, roof, .3)
        o.body(0, 4.3, 8.9, 14.3, 4.3, color=white, plinth_m=.3)
        fold(o, 0, 4.3, [(8.9, 4.4), (14.3, 6.05)], 4.3, white, roof, .3)
        o.roof("gable", "perpendicular", (.7, 3.7, 8.8, 13.4), 4.7, 5.9, .3, color=roof, gable=white)
        o.block(.7, 3.7, 8.8, 9.6, 4.2, 4.72, white)
        o.box("front", 8.9, .7, 3.5, 0, .04, .1, 2.35, "#39383a")                         # the garage
        panes(o, "front", 8.8, [(2.2, 1.2, 3.3, 4.5)], frame)
        panes(o, "front", 2.8, [(8.1, 1.4, 3.2, 4.6), (8.1, 1.4, .95, 2.2)], frame)
        panes(o, "left", 4.3, [(4.3, 1.3, 3.2, 4.6), (4.3, 1.3, .95, 2.4), (6.8, .75, 3.3, 4.5)], frame)
        leaf(o, "left", 4.3, 7.8, 1.0, .3, 2.4, "#6a3a2c")
        slab(o, 2.9, 4.3, 7.0, 8.8, 2.75, 2.75, "#7a4038")
        o.j.blocks[-1].update(axis="t", ends_m=[[7.0, 8.8, 2.55, 2.65], [7.0, 8.8, 3.0, 3.1]])
        panes(o, "back", 14.3, [(t, 1.3, y, y + 1.35) for t in (2.1, 6.2, 9.2) for y in (.95, 3.4)], frame)
        stack(o, 7.0, 7.4, 5.2, 6.7, (.6, .5), "#9a6a50")

    @draw("440237478", "the long rear slope was missing: the house is 14 m deep", keep=lambda b: b["rect_m"][3] < -1.2)
    def mysliwska_6(o, old):
        wall, tin, brown = "#cbc0aa", "#8fa0a8", "#5f3f38"
        o.body(0, 8.6, 0, 14.3, 3.5, color=wall, pattern="timber", plinth_m=.4)
        fold(o, 0, 8.6, [(0, 3.6), (4.1, 7.25), (14.3, 5.15)], 3.5, wall, tin, .35, pattern="timber")
        o.block(1.9, 6.1, .35, 3.4, 3.6, 5.6, wall)                                       # the box dormer
        o.j.blocks[-1]["pattern"] = "timber"
        slab(o, 1.7, 6.3, .1, 3.6, 5.62, 6.85, tin)
        for t in (1.9, 6.1):
            o.block(t - .06, t + .06, .28, .36, 3.7, 5.6, brown)
        panes(o, "front", .35, [(4.05, 1.75, 4.25, 5.35, 2)])
        o.box("front", .35, 3.05, 5.05, 0, .03, 4.13, 5.47, brown)
        for t in (1.9, 6.6):
            o.box("front", 0, t - .66, t + .66, 0, .03, 1.2, 2.8, brown)
            panes(o, "front", 0, [(t, 1.1, 1.3, 2.7, 2)])
        for side, line in (("left", 0), ("right", 8.6)):
            panes(o, side, line, [(2.4, 1.0, 1.3, 2.7), (6.2, 1.0, 1.3, 2.7), (10.6, 1.0, 1.3, 2.7), (4.4, 1.0, 4.4, 5.6)])
        panes(o, "back", 14.3, [(2.4, 1.2, 1.3, 2.7), (6.2, 1.2, 1.3, 2.7)])
        o.block(2.7, 8.6, 14.7, 17.6, 2.8, 2.95, "#8d9296")                                 # a lean-to on posts in the yard
        posts(o, [(2.9, 17.4), (8.4, 17.4), (5.6, 17.4)], 0, 2.8, "#6a5a4c")
        stack(o, 4.6, 5.0, 6.4, 8.1, (.6, .6), "#8d5a4c")

    @draw("439567057", "the high middle roof and the slope over the garages were 1-3 m too low", keep=lambda b: b["rect_m"][3] < -.6)
    def wilcza_13(o, old):
        wall, roof, brown = "#e6dcc0", "#5a4238", "#5f3f30"
        o.body(1.1, 13.2, 7.0, 17.2, 5.05, color=wall, plinth_m=.5)
        o.body(1.1, 9.0, 2.2, 7.0, 4.85, color=wall, plinth_m=.5)
        o.roof("hip", "perpendicular", (4.8, 13.2, 7.0, 17.2), 5.2, 8.7, .4, color=roof)
        o.roof("hip", "parallel", (1.1, 9.4, 2.2, 16.6), 5.0, 9.4, .4, color=roof)
        o.roof("hip", "parallel", (4.0, 10.2, 5.8, 12.4), 7.8, 10.0, .02, color=roof)
        o.body(5.0, 9.0, .9, 6.0, 6.9, color=wall, plinth_m=.5)                           # the tower over the entrance
        o.roof("hip", "perpendicular", (5.0, 9.0, .9, 7.6), 6.95, 8.6, .4, color=roof)
        o.body(9.0, 16.2, .1, 8.9, 3.6, color=wall, plinth_m=.4)
        o.roof("gable", "parallel", (9.0, 16.2, .1, 8.9), 3.7, 7.0, .35, color=roof, gable=wall)
        for a in (9.6, 12.9):
            o.box("front", .1, a, a + 2.8, 0, .03, .1, 2.5, brown)
        o.skylights = [dict(roof=4, at_m=t, up=.45, side=-1, width_m=.75, length_m=1.2) for t in (10.8, 12.6, 14.4)]
        panes(o, "front", .9, [(7.0, 1.4, 5.1, 6.4, 2)], brown)
        o.block(5.0, 9.2, -.3, .95, 4.0, 4.25, roof)                                        # the flat canopy over the steps
        leaf(o, "front", .9, 7.4, 1.0, .6, 2.8, brown)
        flight(o, "front", .9, 6.6, 8.4, .6, 1.1, "#b0785a", 3)
        panes(o, "front", 2.2, [(3.2, 1.7, 1.5, 2.9, 2)], brown)
        panes(o, "left", 1.1, [(5.0, 1.3, 1.4, 2.8), (9.0, 1.3, 1.4, 2.8), (13.0, 1.3, 1.4, 2.8)], brown)
        panes(o, "back", 17.2, [(3.6, 1.4, 1.4, 2.8), (7.6, 1.8, .7, 2.8), (11.2, 1.4, 1.4, 2.8)], brown)
        panes(o, "right", 16.2, [(4.5, 1.2, 1.2, 2.4), (4.5, 1.1, 4.4, 5.6)], brown)
        stack(o, 7.9, 9.6, 8.5, 10.7, (.7, .6), "#b98a55")

    @draw("1389277818", "drawn as a plain two-storey block; the house has a hipped upper storey over low hipped wings", keep=lambda b: b["rect_m"][3] < -4)
    def ustronie_19(o, old):
        wall, roof, grey, wood = "#eceae5", "#454a50", "#8f9296", "#8a5638"
        o.body(6.9, 18.3, 3.0, 18.0, 6.3, color=wall, plinth_m=.3)
        o.roof("hip", "perpendicular", (6.9, 18.3, 3.0, 18.0), 6.4, 9.05, .7, color=roof)
        o.body(18.3, 22.2, 5.2, 14.6, 6.2, color=wall, plinth_m=.3)
        o.roof("hip", "parallel", (12.0, 22.2, 5.2, 14.6), 6.35, 8.5, .6, color=roof)
        o.body(.4, 6.9, 8.0, 17.4, 3.3, color=wall, plinth_m=.3)
        o.roof("hip", "parallel", (.4, 9.0, 8.0, 17.4), 3.5, 5.6, .7, color=roof)
        o.body(9.8, 17.4, .2, 3.0, 3.2, color=grey, plinth_m=.3)
        fold(o, 9.8, 17.4, [(-.4, 3.45), (3.0, 5.0)], 3.4, grey, roof, .5)
        o.box("left", 6.9, 3.4, 7.4, 0, .04, 3.6, 5.0, wood)                                # boards beside the window of the upper storey
        panes(o, "left", 6.9, [(5.4, 2.2, 3.7, 4.9, 3), (6.0, 1.6, .9, 2.4), (13.0, 1.0, 5.3, 6.0, 2)], "#4a4d50")
        panes(o, "left", .4, [(10.4, 1.8, .9, 2.4), (14.8, 1.8, .9, 2.4)], "#4a4d50")
        panes(o, "front", 3.0, [(8.4, 1.2, .9, 2.4), (9.0, 1.4, 4.3, 5.7)], "#4a4d50")
        panes(o, "front", 3.0, [(15.4, 1.6, 5.15, 6.1)], "#4a4d50")
        panes(o, "front", .2, [(11.6, 2.2, .5, 2.6, 3)], "#4a4d50")
        leaf(o, "front", .2, 15.2, 1.2, .3, 2.5, "#4a4d50")
        panes(o, "back", 18.0, [(t, 1.6, y, y + 1.5) for t in (9.4, 13.0, 16.4) for y in (.9, 4.1)], "#4a4d50")
        panes(o, "right", 22.2, [(t, 1.5, y, y + 1.5) for t in (7.6, 12.0) for y in (.9, 4.1)], "#4a4d50")
        stack(o, 14.2, 10.6, 8.2, 9.9, (.7, .6), "#5a5d60")

    @draw("439594688", "ridge and eaves 1 m too high, the rear wing missing", keep=lambda b: b["rect_m"][3] < -.25)
    def stawy_2(o, old):
        wall, tin, grey = "#b5b2b0", "#a9adb0", "#84888a"
        o.body(0, 8.4, .3, 5.8, 2.4, color=wall, plinth_m=.3)
        o.roof("gable", "parallel", (0, 7.4, .3, 5.8), 2.55, 5.45, .45, color=tin, gable=wall)
        o.body(8.4, 10.5, .3, 6.4, 2.35, color=wall, plinth_m=.3)                             # the right end: the slope runs on lower
        o.block(7.0, 10.9, -.15, 6.8, 2.36, 5.35, tin)
        o.j.blocks[-1].update(shape="tent", plan_m=[[7.0, -.15], [10.9, -.15], [10.9, 6.8], [7.0, 6.25]], ridge_m=[[7.0, 3.05]])
        o.body(1.8, 6.1, 5.8, 10.5, 2.5, color=wall, plinth_m=.3)
        o.roof("gable", "perpendicular", (1.8, 6.1, 3.6, 10.5), 2.65, 4.35, .35, color=grey, gable=wall)
        for t, w in ((2.0, 1.0), (7.3, .85)):
            panes(o, "front", .3, [(t, w, .95, 2.2, 1)])
            for x in (t - w / 2 - .14, t + w / 2 + .02):
                o.box("front", .3, x, x + .12, 0, .04, .85, 2.3, "#dddbd6")
        panes(o, "front", .3, [(9.5, 1.3, .6, 2.15, 2)])
        panes(o, "left", 0, [(3.0, 1.0, .95, 2.2), (3.0, .8, 3.2, 4.1)])
        panes(o, "left", 1.8, [(8.2, 1.1, .95, 2.2)])
        leaf(o, "right", 6.1, 8.4, .95, .2, 2.2, "#6a5a50")
        panes(o, "back", 10.5, [(4.0, 1.2, .95, 2.2)])
        panes(o, "right", 10.5, [(3.3, 1.1, .95, 2.15)])
        stack(o, 4.3, 3.1, 5.0, 6.1, (.45, .45), "#6d6f72")

    @draw("440236280", "the higher rear part and the roof carried over the arcade were missing", keep=lambda b: b["rect_m"][3] < -1.3)
    def bystra_1a(o, old):
        wall, red, brown = "#e6ddc8", "#a8443a", "#6f4630"
        o.body(0, 4.8, 0, 9.8, 3.1, color=wall, plinth_m=.2)
        o.roof("hip", "perpendicular", (0, 6.4, 0, 13), 3.5, 6.95, .4, color=red)
        o.body(0, 9.0, 9.8, 20.4, 4.0, color=wall, plinth_m=.2)
        o.roof("hip", "perpendicular", (0, 9.0, 9.8, 20.4), 4.1, 8.5, .4, color=red)
        o.roof("gable", "parallel", (4.8, 9.0, 11.6, 14.8), 5.5, 7.4, .3, color=red, gable=wall)
        o.block(8.0, 9.0, 11.6, 14.8, 4.0, 5.52, wall)
        o.block(4.7, 6.35, .02, 9.8, 3.1, 3.38, brown)
        for d in (.2, 3.3, 6.4, 9.4):
            o.block(5.95, 6.3, d - .17, d + .17, 0, 3.1, "#efece3")
        o.box("front", 0, 1.3, 3.5, 0, .04, .1, 2.4, brown)
        panes(o, "right", 4.8, [(5.0, .8, 1.2, 2.2, 1)], brown)
        leaf(o, "right", 4.8, 7.6, 1.0, .2, 2.3, brown)
        panes(o, "front", 9.8, [(7.0, 1.5, 1.0, 2.4)], brown)
        panes(o, "right", 9.0, [(12.0, 1.0, 1.0, 2.4), (14.6, 1.0, 1.0, 2.4), (17.6, 1.4, 1.0, 2.4), (13.2, 1.1, 4.4, 5.6)], brown)
        panes(o, "left", 0, [(3.0, .8, 1.4, 2.2), (7.0, .8, 1.4, 2.2), (12.6, 1.3, 1.0, 2.4), (17.0, 1.3, 1.0, 2.4)], brown)
        panes(o, "back", 20.4, [(2.6, 1.3, 1.0, 2.4), (6.4, 1.8, .4, 2.4)], brown)
        o.skylights = [dict(roof=0, at_m=5.6, up=.45, side=1, width_m=.8, length_m=1.2)]
        stack(o, 3.3, 7.6, 5.6, 7.4, (.6, .6), "#a86a50")
        stack(o, 4.7, 14.0, 7.0, 8.9, (.7, .7), "#a86a50")

    @draw("247013818", "drawn 2 m too wide and up to the pavement", keep=lambda b: False)
    def nowomiejska_29(o, old):
        wall, tile, dark = "#e6e4de", "#a5603c", "#4f423a"
        o.body(2.4, 7.3, 1.9, 9.7, 2.4, color=wall, plinth_m=.4)
        o.roof("gable", "perpendicular", (2.4, 7.3, 1.9, 9.7), 2.55, 5.0, .35, color=tile, gable=dark)
        boards(o, "front", 1.9, 2.4, 7.3, 2.5, 4.95, (dark, "#564840", "#493d36"))
        panes(o, "front", 1.9, [(5.9, .75, 1.3, 2.2, 1)])
        panes(o, "back", 9.7, [(4.9, 1.0, 1.1, 2.2)])
        leaf(o, "left", 2.4, 7.6, .95, .2, 2.2, "#6a4a3a")
        panes(o, "left", 2.4, [(4.6, .9, 1.1, 2.2)])
        panes(o, "right", 7.3, [(4.4, .9, 1.1, 2.2), (7.4, .9, 1.1, 2.2)])
        o.block(2.2, 7.9, .1, .3, 0, .55, "#a39d93")                                          # the low wall and its mesh along the pavement
        for n in range(5):
            t = 2.25 + 1.4 * n
            o.block(t - .03, t + .03, .17, .23, .55, 1.3, "#8d9294")
        for y in (.6, 1.25):
            o.block(2.2, 7.9, .18, .22, y, y + .04, "#8d9294")
        stack(o, 5.3, 6.0, 4.4, 5.8, (.45, .45), "#77726c")

    @draw("246282137", "one long gable roof over a house whose first third is a low annexe; walls green, not beige", keep=lambda b: b["rect_m"][3] < -3)
    def ustronie_17a(o, old):
        wall, roof, wood, low = "#b9c7ab", "#59605a", "#7a5a44", "#8d9a80"
        o.body(6.0, 19.0, 0, 8.4, 5.0, color=wall, plinth_m=.4)
        o.roof("gable", "parallel", (6.0, 19.0, 0, 8.4), 5.05, 8.15, .6, color=roof, gable=wall)
        o.body(5.9, 9.2, 4.6, 9.3, 5.5, color=wall, plinth_m=.4)
        o.roof("gable", "perpendicular", (5.9, 9.2, 4.6, 9.3), 5.6, 6.6, .35, color=roof, gable=wall)
        o.body(0, 6.0, 0, 8.8, 2.3, color=wall, plinth_m=.3)
        fold(o, 0, 8.8, [(0, 2.45), (6.0, 3.3)], 2.3, wall, low, .25, axis="t")
        slab(o, 10.6, 16.6, -1.9, .1, 3.2, 4.3, low)                                           # a canopy over the entrance
        posts(o, [(10.8, -1.7), (16.4, -1.7), (13.6, -1.7)], 0, 3.2, wood)
        leaf(o, "front", 0, 13.0, 1.0, .4, 2.5, "#6a4a3a")
        panes(o, "front", 0, [(8.0, 1.4, 1.2, 2.6), (15.2, 1.4, 1.2, 2.6), (17.6, 1.0, 1.2, 2.6), (3.0, 1.2, 1.0, 2.0)])
        for d in (2.9, 5.4):
            panes(o, "right", 19.0, [(d, 1.35, 4.35, 6.2, 2)])
            panes(o, "right", 19.0, [(d, 1.35, 1.1, 2.6, 2)])
        o.box("right", 19.0, .5, 7.9, 0, 1.2, 4.05, 4.2, wood)
        for y in (4.5, 4.8, 5.1):
            o.box("right", 19.0, .5, 7.9, 1.14, 1.2, y, y + .13, wood)
        for d in (.55, 3.0, 5.4, 7.85):
            o.box("right", 19.0, d - .05, d + .05, 1.1, 1.2, 4.2, 5.25, wood)
        panes(o, "back", 8.4, [(11.4, 1.4, 1.2, 2.6), (14.6, 1.4, 1.2, 2.6), (17.4, 1.0, 1.2, 2.6)])
        panes(o, "back", 9.3, [(7.5, 1.3, 1.2, 2.6), (7.5, 1.2, 3.9, 5.2)])
        stack(o, 8.0, 5.9, 5.8, 8.8, (.6, 1.4), "#a0725a")

    @draw("439594772", "the ridge stands nearer the street and the rear slope breaks into a long lean-to", keep=lambda b: b["rect_m"][3] < 1.2 and b["to_m"] < 3.4, stacks="front")
    def kozi_rynek_6(o, old):
        wall, tin = "#6d6a68", "#8f9a9c"
        o.body(0, 9.0, 0, 9.0, 2.8, color=wall, pattern="timber", plinth_m=.3)
        fold(o, 0, 9.0, [(0, 2.95), (2.9, 6.05), (4.8, 4.3), (9.0, 2.95)], 2.8, wall, tin, .35, pattern="timber")
        for side, line in (("left", 0), ("right", 9.0)):
            panes(o, side, line, [(2.6, 1.0, 1.0, 2.4), (6.4, 1.0, 1.0, 2.3), (2.9, .8, 3.4, 4.4)])
        panes(o, "back", 9.0, [(2.6, 1.0, 1.0, 2.3), (6.2, 1.0, 1.0, 2.3)])
        stack(o, 5.0, 3.2, 5.5, 6.9, (.55, .55), "#77726c")

    @draw("439595264", "the main roof lies over the front half only; the rear is lower by 2 m", keep=lambda b: b["rect_m"][3] < 1.6 and b["to_m"] < 8.6, stacks="front")
    def kanalowa_5(o, old):
        wall, roof = "#b5a588", "#5f4a44"
        o.body(.5, 8.9, 1.4, 8.7, 8.7, color=wall, pattern="brick", plinth_m=1.0)
        o.body(4.0, 8.9, 0, 1.4, 8.7, color=wall, pattern="brick", plinth_m=1.0)
        o.roof("hip", "parallel", (.5, 8.9, 0, 8.7), 8.85, 10.35, .35, color=roof)
        o.block(.4, 9.0, -.05, 8.75, 8.7, 8.84, "#6f5a50")
        o.body(2.2, 8.0, 8.7, 13.3, 7.4, color=wall, pattern="brick", plinth_m=1.0)
        fold(o, 2.2, 8.0, [(8.7, 7.95), (13.3, 7.5)], 7.4, wall, roof, .25)
        panes(o, "back", 13.3, [(t, 1.3, y, y + 1.4) for t in (3.8, 6.4) for y in (2.3, 5.2)])
        panes(o, "left", .5, [(4.4, 1.2, y, y + 1.4) for y in (2.3, 5.9)])
        panes(o, "left", 2.2, [(11.0, 1.2, y, y + 1.4) for y in (2.3, 5.2)])
        panes(o, "right", 8.9, [(t, 1.2, y, y + 1.4) for t in (3.0, 6.4) for y in (2.3, 5.9)])
        stack(o, 5.2, 5.2, 9.6, 11.3, (.6, 1.0), "#8d8a84")

    @draw("247405536", "the rear wing of 4 m was missing", keep=lambda b: True, stacks=True)
    def sosnowa_5(o, old):
        o.bodies, o.roofs = deepcopy(old["bodies"]), deepcopy(old["roofs"])
        wall, roof = "#a5583f", "#6a4438"
        o.body(0, 5.3, 6.2, 14.6, 5.5, color=wall, pattern="brick", plinth_m=.5)
        o.roof("gable", "perpendicular", (0, 5.3, 6.2, 14.6), 5.6, 7.45, .4, color=roof, gable=wall, pattern="brick")
        panes(o, "back", 14.6, [(1.5, 1.2, 1.3, 2.7), (3.8, 1.2, 1.3, 2.7), (2.65, 1.5, 4.1, 5.5)])
        panes(o, "right", 5.3, [(12.8, 1.2, 1.3, 2.7), (12.8, 1.1, 4.0, 5.2)])
        panes(o, "left", 0, [(9.0, 1.2, 1.3, 2.7), (12.6, 1.2, 1.3, 2.7), (12.6, 1.1, 4.0, 5.2)])

    @draw("440237672", "a flat box; the yard house has two levels, both falling to the rear", keep=lambda b: b["to_m"] < 4.6, stacks=True)
    def oficyna_rynek_14(o, old):
        wall, roof = "#d3cab6", "#8a8a86"
        o.body(.1, 10.2, .1, 5.5, 6.5, color=wall, plinth_m=.4)
        fold(o, .1, 10.2, [(.1, 8.25), (5.5, 6.65)], 6.5, wall, roof, .15)
        o.body(10.2, 20.5, .1, 4.9, 4.6, color=wall, plinth_m=.4)
        fold(o, 10.2, 20.5, [(.1, 6.3), (4.9, 4.75)], 4.6, wall, roof, .15)
        panes(o, "front", .1, [(t, 1.1, 5.0, 6.3) for t in (1.8, 4.2, 6.6, 9.0)])


    @draw("1389162666", "the front was a guess: three wrong gables, no grey field, the eaves 1.5 m too low", keep=lambda b: False)
    def trzeciego_maja_56(o, old):
        beige, grey, low, groove, sheet, dark, frame = "#dfd0ae", "#8f8b90", "#716e75", "#57545a", "#8d9093", "#4a474a", "#e9e7e2"
        o.body(0, 13.2, 1.4, 13.6, 9.6, color=grey, plinth_m=.7)
        fold(o, 0, 13.2, [(1.4, 10.15), (7.2, 13.5), (13.6, 9.8)], 9.6, grey, sheet, .25)
        o.body(13.2, 16.4, 1.6, 9.0, 10.0, color=grey, plinth_m=.7)
        fold(o, 13.2, 16.4, [(1.6, 10.2), (7.2, 13.5), (9.0, 12.4)], 10.0, grey, sheet, .02)
        o.body(2.45, 13.0, 0, 14.2, 10.85, color=beige, plinth_m=.7)
        o.roof("gable", "perpendicular", (2.45, 13.0, 0, 14.2), 11.0, 12.85, .45, color=dark, gable=beige)
        o.field("front", 2.45, 13.0, .7, 3.75, low, start=-.1)
        o.field("front", 0, 2.45, .7, 3.75, low, start=1.3)
        for y in (1.55, 2.3, 3.05):                                                        # grooves of the ground floor
            for a, b in ((2.45, 3.95), (5.25, 5.55), (6.95, 8.35), (9.7, 10.05), (11.35, 13.0)):
                o.box("front", 0, a, b, .02, .03, y, y + .05, groove)
        o.box("front", 0, 5.7, 9.75, 0, .025, 3.75, 10.45, grey)                          # the grey field ends in a point, like a house within the house
        o.shape("front", 0, [(5.7, 10.44), (9.75, 10.44), (7.72, 11.4)], grey, out=.025, rows=8)
        for t in (4.8, 7.75, 10.75):
            panes(o, "front", 0, [(t, 1.15, 8.85, 10.3, 1), (t, 1.15, 5.55, 7.05, 1)], frame)
            for y in (5.42, 8.72):
                o.box("front", 0, t - .68, t + .68, 0, .09, y, y + .06, groove)
        for t in (4.6, 10.7):
            pane(o, "front", 0, t - .6, t + .6, .8, 3.65, frame, panes=1, transom=.78)
        for t in (6.25, 9.0):
            pane(o, "front", 0, t - .6, t + .6, 1.6, 3.65, frame, panes=1, transom=.78)
        for a, b in ((3.3, 7.4), (7.9, 11.6)):                                             # thin canopies over the doors
            o.box("front", 0, a, b, 0, .85, 4.0, 4.07, "#8f927c")
        panes(o, "front", 1.4, [(1.65, 1.1, 8.55, 9.4, 1), (1.65, 1.1, 5.35, 6.95, 1)], frame)
        pane(o, "front", 1.4, 1.05, 2.25, .8, 3.65, frame, panes=1, transom=.55)
        o.box("front", 1.4, .1, 2.4, 0, .8, 3.95, 4.02, "#8f927c")
        panes(o, "front", 1.6, [(14.2, 1.2, 8.1, 9.5, 1), (14.2, 1.2, 4.75, 6.2, 1)], frame)
        o.box("front", 1.6, 13.55, 14.85, 0, .03, 6.35, 7.95, "#a9b7bd")
        pane(o, "front", 1.6, 13.5, 14.85, .8, 3.6, frame, panes=2, transom=.8)
        slab(o, 13.0, 16.4, -.3, 1.6, 3.95, 4.35, dark)                                    # the canopy over the shared entrance
        o.box("front", -.3, 13.0, 16.4, -.12, 0, 3.75, 4.05, dark)
        posts(o, [(16.2, -.1)], 0, 3.9, "#5a3f38", .2)
        for n in range(5):                                                                 # the steps before the whole front
            o.block(1.2, 11.9, -1.9 + .3 * n, 0, -.3 if n == 0 else .16 * n, .16 * (n + 1), "#6d6a6c")
        o.block(13.0, 16.4, -1.9, 1.6, -.3, .75, "#6d6a6c")
        o.block(0, 2.45, -.9, 1.4, -.3, .75, "#6d6a6c")
        for a, b, d in ((.1, 1.2, -.8), (13.1, 16.3, -1.8)):
            for y in (1.2, 1.65):
                o.block(a, b, d - .03, d + .03, y, y + .05, "#3f3c3e")
            for t in (a, (a + b) / 2, b):
                o.block(t - .03, t + .03, d - .03, d + .03, .7, 1.7, "#3f3c3e")
        for t in (.12, 13.3):
            o.box("front", 1.4 if t < 1 else 1.6, t, t + .1, .02, .12, .7, 10.0, "#4f4c50")
        for t in (1.2, 4.6, 7.7, 10.8):
            panes(o, "back", 13.6 if t < 2 else 14.2, [(t, 1.2, y, y + 1.5, 1) for y in (1.6, 5.3, 8.4)], frame)
        for d in (4.0, 7.2, 10.4):
            panes(o, "left", 0, [(d, 1.1, y, y + 1.4, 1) for y in (5.4, 8.1)], frame)
        stack(o, 11.6, 9.0, 11.8, 14.0, (.6, .6), "#8d8a84")

    @draw("440236749", "a half-hipped roof over the whole square; the steep roof covers its middle only", keep=lambda b: b["rect_m"][3] < -2)
    def bystra_21(o, old):
        wall, roof = "#cdccc6", "#474b52"
        o.body(.3, 8.8, 1.3, 8.2, 4.75, color=wall, plinth_m=.4)
        o.block(-.1, 9.2, .8, 8.7, 4.6, 8.8, roof)
        o.j.blocks[-1].update(shape="tent", plan_m=[[-.1, .8], [9.2, .8], [9.2, 8.7], [-.1, 8.7]], ridge_m=[[4.2, 3.1], [4.2, 6.9]])
        o.body(5.9, 8.8, 3.0, 5.6, 6.2, color=wall, plinth_m=.4)                            # the wall of two storeys on the right
        slab(o, 5.6, 9.2, 2.7, 5.9, 7.0, 6.2, roof)
        o.j.blocks[-1].update(axis="t", ends_m=[[2.7, 5.9, 7.0, 7.12], [2.7, 5.9, 6.25, 6.37]])
        for t in (6.0, 7.7):
            panes(o, "front", 1.3, [(t, 1.0, 1.3, 2.7), (t, 1.0, 3.3, 4.5)])
        leaf(o, "front", 1.3, 1.5, 1.0, .5, 2.6, "#6a4634")
        slab(o, .8, 3.6, -.3, 1.3, 2.6, 3.2, "#4f6a52")
        posts(o, [(1.0, -.2), (3.4, -.2)], 0, 2.6, "#6a5a4a", .16)
        o.box("left", .3, 1.4, 5.2, 0, .05, .1, 4.0, "#4d7a45")                               # creeper
        panes(o, "left", .3, [(6.6, .8, 1.7, 2.7)])
        panes(o, "right", 8.8, [(2.2, .8, 1.7, 2.7), (4.3, 1.4, 1.3, 2.7), (4.3, 1.1, 4.7, 5.9), (7.0, 1.2, 1.3, 2.7)])
        panes(o, "back", 8.2, [(2.0, 1.2, 1.3, 2.7), (4.5, .8, 1.7, 2.7), (7.0, 1.2, 1.3, 2.7)])
        stack(o, 5.0, 4.6, 7.8, 10.0, (.7, .6), "#8a5244")

    @draw("440236382", "one storey too low by the court, the high rear body 2.5 m too low and without its roof", keep=lambda b: False)
    def oficyna_rynek_33(o, old):
        wall, roof, top = "#d8cfbd", "#8a8d90", "#5f4a44"
        o.body(3.7, 14.2, 2.7, 6.6, 7.4, color=wall, plinth_m=.4)
        o.body(7.0, 14.2, 6.6, 24.8, 7.4, color=wall, plinth_m=.4)
        o.block(3.55, 14.35, 2.55, 6.7, 7.4, 7.65, roof)
        o.block(6.85, 14.35, 6.7, 24.95, 7.4, 7.65, roof)
        o.body(.1, 3.7, 3.1, 7.0, 3.6, color=wall, plinth_m=.3)
        o.block(0, 3.7, 3.0, 7.1, 3.6, 3.8, roof)
        o.body(4.1, 11.3, 16.8, 24.8, 9.0, color=wall, plinth_m=.4)
        o.roof("gable", "perpendicular", (4.1, 11.3, 16.8, 24.8), 9.15, 11.6, .3, color=top, gable=wall)
        panes(o, "front", 2.7, [(t, 1.3, y, y + 1.6) for t in (5.2, 7.6, 10.0, 12.4) for y in (1.2, 4.6)])
        panes(o, "right", 14.2, [(d, 1.3, y, y + 1.6) for d in (5.0, 8.2, 11.4, 14.6, 17.8, 21.0) for y in (1.2, 4.6)])
        panes(o, "left", 7.0, [(d, 1.3, y, y + 1.6) for d in (8.6, 11.4, 14.2) for y in (1.2, 4.6)])
        panes(o, "left", 4.1, [(d, 1.3, y, y + 1.6) for d in (18.8, 22.4) for y in (1.2, 4.2, 7.0)])
        leaf(o, "left", 7.0, 15.6, 1.1, .2, 2.4, "#6a4a3c")
        stack(o, 8.6, 21.0, 10.4, 12.6, (.6, .9), "#8a5a4a")

    @draw("440236428", "one flat roof over sheds of several heights", keep=lambda b: False)
    def garaze_mlynska(o, old):
        wall, grey, red = "#cfc7b6", "#8a8d90", "#a05a48"
        for a, b, points, base, color in ((0, 20.3, [(7.4, 3.0), (12.3, 3.8)], 2.8, grey), (6.7, 13.3, [(12.3, 6.4), (18.8, 5.6)], 5.4, grey),
                                          (13.3, 20.3, [(12.3, 3.85), (18.0, 3.1)], 2.9, red), (0, 6.7, [(12.3, 3.85), (18.2, 3.1)], 2.9, red)):
            o.body(a, b, points[0][0], points[1][0], base, color=wall, plinth_m=.2)
            fold(o, a, b, points, base, wall, color, .06)
        o.body(.3, 5.2, 0, 7.4, 2.2, color=wall, plinth_m=.2)
        fold(o, 0, 7.4, [(.3, 2.35), (5.2, 4.4)], 2.2, wall, grey, .06, axis="t")
        for n in range(4):
            t = 7.0 + 3.3 * n
            o.box("front", 7.4, t, t + 2.5, 0, .03, .05, 2.25, ("#7a4a3c", "#5f6a5f")[n % 2])
        panes(o, "back", 18.8, [(t, 1.3, y, y + 1.3) for t in (8.4, 11.6) for y in (1.2, 3.8)])
        panes(o, "right", 5.2, [(3.4, 1.1, 1.2, 2.2)])

    @edit("237779571", "the steep gable ran 2.5 m past the wall on the right")
    def pradzynskiego_2(p):
        wall, roof = "#e6e4de", "#34373c"
        p["bodies"] = [dict(rect_m=[.2, 6.9, .1, 9.1], height_m=8.5, plinth_m=.5, color=wall)]
        p["roofs"] = [dict(kind="gable", ridge="parallel", rect_m=[.2, 6.0, .1, 9.1], eave_m=8.75, ridge_m=11.5, overhang_m=.35, color=roof, gable=wall)]
        o = today._School(h)
        fold(o, -.3, 9.1, [(3.7, 8.75), (5.9, 11.6), (6.9, 8.6)], 8.5, wall, roof, .3, axis="t")
        size = lambda r: (r[1] - r[0]) * (r[3] - r[2])  # noqa: E731
        old = [b for b in p["blocks"] if not (b["rect_m"][0] > 7.5 and b["rect_m"][2] > -1) and size(b["rect_m"]) < 12]
        p["outline_m"] = [[.2, 6.9, .1, 9.1]]
        for b in old:
            if b["rect_m"][2] > 10:
                b["rect_m"][2:] = [round(v - 1, 3) for v in b["rect_m"][2:]]
        balcony = [b for b in old if -2 < b["rect_m"][2] < 0 and b["rect_m"][1] > 3.9]           # the balconies end with the wall
        far = max([b["rect_m"][1] for b in balcony] + [6.9])
        for b in balcony:
            b["rect_m"][:2] = [round(v if v < 3.9 else 3.9 + (v - 3.9) * 3.0 / (far - 3.9), 3) for v in b["rect_m"][:2]]
        panes(o, "right", 6.9, [(d, 1.2, y, y + 1.4) for d in (2.6, 6.8) for y in (1.75, 4.45)], "#4a3a36")
        p["blocks"] = old + o.j.blocks

    @edit("245895966", "the ridge 0.9 m too high; the house stands 1.8 m nearer to the street")
    def sienkiewicza_7(p):
        for r in p["roofs"]:
            if r["ridge_m"] > 7.5:
                r["ridge_m"] = 7.0
            elif r["ridge_m"] > 7.0:
                r["ridge_m"] = 6.7
            elif r["ridge_m"] > 6.0:
                r["ridge_m"] = 6.0
        for b in p.get("blocks") or []:
            if b["to_m"] > 7.5:
                b["from_m"], b["to_m"] = round(b["from_m"] - .9, 3), round(b["to_m"] - .9, 3)

    @edit("247010341", "one block over the whole plot; the left strip is one or two storeys high and the rear a terrace")
    def nowomiejska_3c(p):
        wall, roof = "#dccdaa", "#39434c"
        o = today._School(h)
        o.body(5.4, 20.6, .9, 18.3, 9.9, color=wall, plinth_m=.2)
        o.body(1.8, 5.4, .9, 11.6, 3.4, color=wall, plinth_m=.2)
        o.body(1.8, 5.4, 11.6, 18.2, 5.7, color=wall, plinth_m=.2)
        fold(o, .9, 18.3, [(5.4, 10.0), (14.0, 12.65), (20.6, 10.6)], 9.9, wall, roof, .02, axis="t")
        for a, b, y in ((.85, 11.6, 3.4), (11.55, 18.25, 5.7)):
            o.block(1.75, 5.4, a, b, y, y + .2, "#8a8d90")
        o.block(0, 20.6, 18.3, 20.7, -.3, 2.3, wall)
        o.block(-.05, 20.65, 18.3, 20.75, 2.3, 2.42, "#8f8a82")
        kept = []
        for b in p["blocks"]:
            r = b["rect_m"]
            if b["color"] == roof and r[2] > 15 and 7 < b["from_m"] < 9.8 and b.get("shape") is None:
                continue                                                 # slanting ends of the old roof over the rear corners
            if r[3] - r[2] > 15 and r[1] - r[0] > 15 or r[2] > 18.2 and r[2] < 20.65 and r[0] < 19:
                continue
            if r[1] < 1.5 and r[2] < 20.65:
                if b["from_m"] < 3.6 or r[2] > 18.0:
                    continue
                r[:2] = [round(v + 5.4, 3) for v in r[:2]]
            elif r[2] > 20.65:
                if r[0] < 5.4:
                    continue
                r[2:] = [round(v - 2.4, 3) for v in r[2:]]
            if r[0] < 20.6 or r[2] < 18.0:
                kept.append(b)
        p.update(bodies=o.bodies, roofs=[], blocks=kept + o.j.blocks, outline_m=[list(b["rect_m"]) for b in o.bodies])

    @edit("1085122207", "two slopes on a flat roof, and the walls 1.8 m too low")
    def pawilon_sanatorium(p):
        k = 10.1 / 8.35
        p["blocks"] = [b for b in p["blocks"] if not (b["to_m"] > 10 and b["rect_m"][1] - b["rect_m"][0] > 5)]
        for b in p["blocks"]:
            b["from_m"], b["to_m"] = (round(v * k, 3) if v > .3 else v for v in (b["from_m"], b["to_m"]))
            if "ends_m" in b:
                raise ValueError("lofts are not stretched here")
        for b in p["bodies"]:
            b["height_m"] = round(b["height_m"] * k, 2)
        for b in p.get("paint") or []:
            b["low_m"], b["high_m"] = (round(v * k, 3) if v > .3 else v for v in (b["low_m"], b["high_m"]))
        for b in p.get("stacks") or []:
            raise ValueError("stacks are not stretched here")
        o = today._School(h)
        o.block(18.0, 20.0, 6.0, 8.0, 10.1, 11.7, "#a9abab")
        o.block(26.0, 28.5, 22.0, 23.6, 10.1, 12.2, "#a9abab")
        p["blocks"] += o.j.blocks

    @edit("1191273902", "two ridges with a valley and the walls 2 m too wide; the block has one broad hipped roof")
    def wypoczynkowa_3(p):
        ft, fd = (lambda t: round(2.0 + (t + 1.9) * (34.6 - 2.0) / 38.4, 3)), (lambda d: round(-.9 + (d + 1.9) * (23.4 + .9) / 27.6, 3))
        for b in p["blocks"]:
            b["rect_m"] = [ft(v) for v in b["rect_m"][:2]] + [fd(v) for v in b["rect_m"][2:]]
            if "plan_m" in b or "ends_m" in b:
                raise ValueError("only boxes are moved here")
        for b in p["bodies"]:
            b["rect_m"] = [ft(v) for v in b["rect_m"][:2]] + [fd(v) for v in b["rect_m"][2:]]
        p["roofs"] = []
        a, b, c = ft(-1.2), ft(35.8), ft(29.4)
        d0, d1, d2 = fd(-1.9), fd(13.5), fd(25.0)
        o = today._School(h)
        o.block(a, b, d0, d2, 12.35, 15.9, "#4b5156")
        o.j.blocks[-1].update(shape="tent", plan_m=[[a, d0], [b, d0], [b, d1], [c, d1], [c, d2], [a, d2]], ridge_m=[[11.5, 13.0], [21.5, 9.5]])
        p["blocks"] += o.j.blocks
        p["outline_m"] = [list(b["rect_m"]) for b in p["bodies"]]

    @edit("245166450", "the front lacked the steep lower part of its roof, the rear wing falls to one side")
    def nowomiejska_1(p):
        wall, roof = "#a59c8c", "#6b3a34"
        o = today._School(h)
        kept = p["roofs"][3:]
        fold(o, 0, 12.2, [(0, 8.95), (.9, 11.5), (8.2, 13.3), (9.65, 12.6)], 8.75, wall, roof, .12)
        fold(o, 12.2, 34.4, [(0, 8.95), (.9, 11.5), (8.2, 13.35), (12.8, 11.9)], 8.75, wall, roof, .12)
        fold(o, 13.4, 29.6, [(25.8, 10.2), (32.2, 6.5)], 6.2, wall, roof, .25, axis="t")
        fold(o, 32.2, 41.8, [(21.0, 6.7), (28.9, 9.6), (29.6, 9.2)], 6.4, wall, roof, .3)
        for b in p["bodies"]:
            r = b["rect_m"]
            if r[2] > 13:
                b["height_m"] = 6.2 if r[0] < 32 else 6.4
                r[3] = min(r[3], 29.6)
            elif r[3] > 13:
                r[3] = 12.8
        p["roofs"] = kept
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"][2] > 13 and b["to_m"] > 6.3) and not (b["to_m"] - b["from_m"] < .3 and b["rect_m"][3] > 8 and b["rect_m"][1] - b["rect_m"][0] > 5)]
        for b in p["blocks"]:
            if b["rect_m"][2] > 31.6:
                b["rect_m"][2:] = [round(v - 2.1, 3) for v in b["rect_m"][2:]]
            if 13.55 < b["rect_m"][2] < 13.8:
                b["rect_m"][2:] = [round(v - .8, 3) for v in b["rect_m"][2:]]
        p["blocks"] += o.j.blocks


# ---- houses of the common recipe (town_house) set right in place

TOWN = {}
MAIN = {   # the main roof as the old view needs it, where the drawing has no single one: rectangle, kind, ridge along the street, eaves, ridge
    "247404180": ([0, 8.3, 0, 6.3], "gable", True, 3.55, 6.75),
}


def _without_annexe(p):
    """Śluzowa 8 before its annexe: only what stands in front of the depth of half a metre."""
    front = lambda b: (b["rect_m"][2] + b["rect_m"][3]) / 2 < .55
    p = dict(p, bodies=[b for b in p["bodies"] if front(b)], roofs=[r for r in p["roofs"] if front(r)], blocks=[b for b in p["blocks"] if front(b)])
    if "outline_m" in p:
        p["outline_m"] = [r for r in p["outline_m"] if (r[2] + r[3]) / 2 < .55]
    p["blocks"].append(dict(rect_m=[4.6, 5.2, -2.1, -1.5], from_m=5.0, to_m=6.3, color="#9a5b4a"))
    return p


def _one_level(p):
    """The yard house of Rynek 14 at the height of its lower half: whether the upper floor of the other half is old, nobody knows."""
    p = deepcopy(p)
    high, low = p["bodies"][:2]
    high.update(height_m=low["height_m"])
    high["rect_m"] = p["outline_m"][0] = [.1, 10.2, .1, 4.9]
    p["blocks"] = [b for b in p["blocks"] if not (b["from_m"] > 4.6 and (b["rect_m"][0] + b["rect_m"][1]) / 2 < 10.25)]
    for b in [b for b in p["blocks"] if b.get("shape") == "loft" and b["rect_m"][0] > 9.9]:
        c = deepcopy(b)
        c["rect_m"][:2] = [round(v - 10.2, 3) for v in b["rect_m"][:2]]
        c["ends_m"] = [[round(e[0] - 10.2, 3), round(e[1] - 10.2, 3), *e[2:]] for e in b["ends_m"]]
        p["blocks"].append(c)
    return p


BEFORE = {   # way: (its form in the old view, what to say of it)
    "439594665": (_without_annexe, "In the old view without the annexe under red sheet, built after 2012. "),
    "440237672": (_one_level, "In the old view all of it has the height of the lower half: the age of the upper floor is not known. "),
}


def town(way, why):
    def add(f):
        TOWN[way], WHY[way] = f, why
        return f
    return add


def shift_windows(p, dy, below=99., doors=True, line=None):
    """Windows, and doors with them, moved up or down as they are; `below`: only pieces that end under this height, `line`: only on walls from this depth on (front pieces)."""
    for s in p.get("storeys") or []:
        if s["sill_m"] + s["height_m"] < below:
            s["sill_m"] = round(s["sill_m"] + dy, 3)
    for s in (p.get("quiet_sides") or {}).get("levels") or []:
        if s["sill_m"] + s["height_m"] < below:
            s["sill_m"] = round(s["sill_m"] + dy, 3)
    for f in (p.get("facades") or {}).values():
        for s in (f.get("openings") or []) + (f.get("storeys") or []):
            if s["sill_m"] > .85 and s["sill_m"] + s["height_m"] < below:
                s["sill_m"] = round(s["sill_m"] + dy, 3)
    for door in (p.get("front") or {}).get("doors") or []:
        if doors:
            n = round(dy / .17)
            door["steps"] = max(0, int(door.get("steps", 0)) + n)
    for b in p.get("blocks") or []:
        (t0, t1, d0, d1), low, high = b["rect_m"], b["from_m"], b["to_m"]
        if d1 < -.75 or min(t1 - t0, d1 - d0) > .13 or t1 - t0 > 3.2 or high > below or high < 1.9 or b.get("shape") in ("bush", "cone", "loft"):
            continue
        if low < .95:
            if not doors:
                continue
            b["from_m"] = round(max(.05, low + dy), 3)
        else:
            b["from_m"] = round(low + dy, 3)
        b["to_m"] = round(high + dy, 3)


def move_blocks(p, dy, test):
    for b in p.get("blocks") or []:
        if test(b):
            b["from_m"], b["to_m"] = round(b["from_m"] + dy, 3), round(b["to_m"] + dy, 3)
            if b.get("outline_m"):
                b["outline_m"] = [[x, round(y + dy, 3)] for x, y in b["outline_m"]]
            if b.get("shape") == "loft" and b.get("axis") in ("t", "d"):
                b["ends_m"] = [[a, c, round(e + dy, 3), round(f + dy, 3)] for a, c, e, f in b["ends_m"]]


def flat(p, n, base):
    """The part of the roof gives way to a drawn one: the walls end at `base`, a flat lid closes them."""
    part = p["roof"]["parts"][n]
    r = part.get("rect_m")
    part.clear()
    part.update(kind="flat", ridge="parallel", ridge_m=round(base + .06, 2), eave_m=base, overhang_m=0)
    if r:
        part["rect_m"] = r
    p["cornice"] = dict(height_m=0, dentils=False)                   # it would run across the drawn walls above the lid
    return r


def _town(today, h):
    def slope(p, t0, t1, points, base, over=.4, color=None, wall=None):
        o = today._School(h)
        fold(o, t0, t1, points, base, wall or p["colors"]["wall"], color or p["colors"]["roof"], over, pattern=p.get("walls"))
        p["blocks"] = (p.get("blocks") or []) + o.j.blocks

    @town("237779722", "the walls to the street stood 2.8 m too high: the front slope is steep and comes down low, the rear one is nearly flat")
    def wybickiego_54(p):
        flat(p, 0, 3.2)
        p["eave_m"], p["plinth_m"] = 3.2, .4
        shift_windows(p, -1.3)
        move_blocks(p, -1.45, lambda b: b["from_m"] > 6)
        slope(p, 0, 10.1, [(0, 3.35), (3.9, 6.45), (8.7, 7.55), (11.0, 7.2), (13.82, 5.95)], 3.2)
        p.setdefault("facades", {})["back"] = {"openings": [dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame="#6b5c3b") for a in (1.8, 5.0, 8.2) for y in (1.2, 4.2)]}

    @town("250105386", "the wall to the street stood 1.3 m too high: the front slope comes down lower than the rear one")
    def zygmuntowska_12(p):                                          # eaves, ridge and sills in one line with number 12A beside it
        flat(p, 0, 3.4)
        p["eave_m"], p["plinth_m"] = 3.4, .45
        shift_windows(p, -.514)
        slope(p, 0, 9.5, [(0, 3.6), (5.5, 7.72), (10.4, 6.2)], 3.4, wall=p["colors"]["gable"])
        for b in p["blocks"]:                                        # no overhang on the roof of 12A
            if b.get("shape") == "loft" and b["rect_m"][0] < 0:
                b["rect_m"][0] = 0
                b["ends_m"] = [[max(0, e[0]), *e[1:]] for e in b["ends_m"]]

    def kreta(p):
        flat(p, 0, 3.3)
        p["eave_m"] = 3.3
        shift_windows(p, .3)
        t1 = 6.3 if p["quiet_sides"]["seed"] == 1246 else 7.1
        slope(p, 0, t1, [(0, 3.4), (5.9, 8.7), (8.4, 6.5), (11.3 if t1 < 7 else 11.6, 5.25)], 3.3, over=.35)
    for way in ("247161246", "247161235"):
        town(way, "the eaves to the street 0.6 m too high and those of the yard too low; windows and door stood too low under the eaves")(kreta)

    @town("247406558", "the side parts stood 1.8 m too high at the street; the middle alone has two storeys")
    def zacisze_1(p):
        flat(p, 0, 3.45)
        p["eave_m"] = 3.45
        p["plinth_m"] = .6
        shift_windows(p, -.7, below=4)
        for b in p["blocks"]:
            if b["rect_m"][:2] == [3.5, 7.7] or (b["from_m"] > 5.5 and b["to_m"] > 7 and b["rect_m"][3] > 3 and b["to_m"] - b["from_m"] > 1):
                b["from_m"] = 3.4
        slope(p, 0, 3.4, [(1.9, 3.6), (6.0, 7.75), (10.6, 3.6)], 3.45, over=.3)
        slope(p, 3.4, 11.0, [(1.9, 3.6), (6.0, 7.75), (10.6, 6.2)], 3.45, over=.3)
        for f in p["facades"].values():
            for door in f.get("doors") or []:
                door["height_m"] = 2.55

    @town("247404180", "the wall to the street stood 1.1 m too high, the rear slope is shallower")
    def partyzantow_30(p):
        flat(p, 0, 3.4)
        p["eave_m"] = 3.4
        shift_windows(p, -.65, below=4)
        p["blocks"] = [b for b in p["blocks"]]
        for b in p["blocks"]:
            if b.get("shape") == "loft" and 3.3 < b["from_m"] < 4.8 and b["rect_m"][2] < 0:
                b["from_m"], b["to_m"] = round(b["from_m"] - .7, 3), round(b["to_m"] - .7, 3)
                b["ends_m"] = [[a, c, round(e - .7, 3), round(f - .7, 3)] for a, c, e, f in b["ends_m"]] if b.get("axis") in ("t", "d") else [[a, c, d, f] for a, c, d, f in b["ends_m"]]
            elif b["from_m"] < 4.6 and b["to_m"] > 5.5 and b["rect_m"][2] < 1:
                b["from_m"] = 3.4
        slope(p, 0, 8.3, [(0, 3.55), (3.15, 6.75), (6.3, 5.55)], 3.4, over=.45, wall=p["colors"]["gable"])

    @town("247397630", "the front stood 1.4 m too high: one storey to the street under a hipped roof, two low storeys to the yard")
    def armii_krajowej_8(p):
        flat(p, 0, 3.8)
        p["eave_m"] = 3.8
        shift_windows(p, -.25, below=4)
        for b in p["blocks"]:
            if b["rect_m"][3] <= 2.25 and 4.2 < b["to_m"] < 5 and b["rect_m"][3] - b["rect_m"][2] > 1:
                b["to_m"] = 3.9 if b["from_m"] < 1 else 4.1
                b["from_m"] = min(b["from_m"], 3.9)
            elif b["rect_m"][2] > 1.3 and b["from_m"] > 5.4 and b["to_m"] > 7.5 and b["to_m"] - b["from_m"] > 1:
                b["from_m"] = 3.9
        move_blocks(p, -.35, lambda b: b.get("shape") == "loft" and b["rect_m"][3] < .7)
        wall, roof = p["colors"]["wall"], p["colors"]["roof"]
        p["blocks"].append(dict(rect_m=[-.5, 12.6, 1.6, 9.0], from_m=3.75, to_m=7.35, color=roof, shape="tent", plan_m=[[-.5, 1.6], [12.6, 1.6], [12.6, 9.0], [-.5, 9.0]], ridge_m=[[3.2, 5.9], [8.9, 5.9]]))
        p["blocks"].append(dict(rect_m=[0, 12.1, 6.6, 12.4], from_m=3.8, to_m=6.12, color=wall, pattern=p.get("walls")))
        p["blocks"].append(dict(rect_m=[8.2, 12.3, 12.4, 17.1], from_m=3.8, to_m=6.2, color=wall, pattern=p.get("walls")))
        p["blocks"].append(dict(rect_m=[8.0, 12.5, 12.4, 17.4], from_m=6.2, to_m=7.25, color=wall, top=roof, shape="gable"))
        for part in p["roof"]["parts"][1:]:
            part.update(eave_m=3.8, ridge_m=3.86, overhang_m=0)
        slope(p, 0, 12.1, [(6.3, 7.15), (12.4, 6.2)], 6.1, over=.35)

    @town("237779655", "the eaves of the low wing and of the front 1.5 m too high; the rear wing under its own gable was missing")
    def grzybieniowa_8(p):
        parts = p["roof"]["parts"]
        parts[0]["eave_m"], parts[0]["overhang_m"] = 4.75, .9
        parts[1]["eave_m"], parts[1]["ridge_m"] = 3.75, 7.8
        parts.append(dict(kind="gable", ridge="perpendicular", rect_m=[5.7, 16.2, 9.0, 16.8], eave_m=4.75, ridge_m=9.1, overhang_m=.4))
        p["eave_m"] = 3.75
        p.setdefault("facades", {})["back"] = {"openings": [dict(at_m=a, width_m=1.3, sill_m=y, height_m=1.4, frame="#4a352a") for a, y in ((3.0, 1.7), (7.2, 1.7), (5.2, 5.3))]}
        for b in p["blocks"]:
            if b["rect_m"][:2] == [9.0, 13.3] and b["to_m"] > 5:
                b["to_m"] = 4.9

    @town("247403348", "the eaves to the street 1 m too high")
    def kasztanowa_26(p):
        p["roof"]["parts"][0]["rect_m"] = [0, 13.9, 0, 9.0]
        p["roof"]["parts"].append(dict(kind="gable", ridge="perpendicular", rect_m=[4.9, 9.3, 4.6, 12.0], eave_m=5.7, ridge_m=8.3, overhang_m=.4))
        p["eave_m"] = 4.05
        for b in p["blocks"]:
            if b["rect_m"][3] > 4 and abs(b["from_m"] - 5) < .1:
                b["from_m"] = 4.0

    @town("247402142", "the eaves 0.7 m too high, the ends of the roof hipped from the eaves up instead of clipped at the top")
    def kasztanowa_8a(p):
        p["eave_m"] = 4.5
        p["roof"]["parts"][0].update(kind="half_hip", ridge_m=8.0, hip_from=.6)
        for b in p["blocks"]:
            if b.get("shape") == "tent" or b["to_m"] > 9:
                b["to_m"] = min(b["to_m"], 8.5)
        for b in p["blocks"]:
            if b["rect_m"][3] > 3.8 and abs(b["from_m"] - 5) < .15:
                b["from_m"] = 4.4

    @town("247405258", "the front eaves 0.8 m too high and the ridge too near to the street")
    def partyzantow_13(p):
        parts = p["roof"]["parts"]
        parts[0].update(rect_m=[0, 11.7, 1.0, 11.0], eave_m=4.35)
        p["eave_m"] = 4.35
        shift_windows(p, -.2, below=4)
        for b in p["blocks"]:
            r = b["rect_m"]
            if r[2] < .9 and r[3] > .8 and b["from_m"] < .1:
                b["to_m"] = 4.45
            elif r[2] > .25 and r[3] > 4 and 5 < b["from_m"] < 5.4:
                b["from_m"] = 4.4
        move_blocks(p, -.75, lambda b: 4.9 < b["from_m"] < 5.95 and b["rect_m"][3] < .25 and b["rect_m"][2] < -.5)

    def lifted(way, dy, below=9., eaves=None):
        @town(way, f"the windows{' and the door' if dy else ''} stood {abs(dy):.2f} m too low under the eaves")
        def f(p):
            shift_windows(p, dy, below=below)
    lifted("247406555", .55, 4)       # Zacisze 6
    lifted("247405256", .85, 4.2)     # Partyzantow 19
    lifted("440042676", 1.0, 4)       # Swierkowa 21
    lifted("247409684", .35, 4.5)     # Zarzecze 3
    lifted("250105392", .7, 4)        # Zygmuntowska 17
    lifted("247162222", .5, 4)        # Cienista 3
    lifted("245868497", .35, 3)       # Wojska Polskiego 17
    lifted("247404170", .33, 3.5)     # Partyzantow 36
    lifted("252113643", .5, 4)        # Bociania 2
    lifted("247401209", .3, 4)        # Portowa 14

    @town("250100616", "the back of the window in the loggia lay in the plane of the wall and flickered")
    def kwasna_33(p):
        for b in p["blocks"]:
            if b["rect_m"][3] == 1.204:
                b["rect_m"][3] = 1.3

    @town("244854905", "the balcony door, the attic lights and the board under the eaves hung in the air 1.7 m before the wall, over the low porch")
    def nadrzeczna_53(p):
        p["annexes"][0]["rect_m"] = [3.31, 6.9, -.4, 1.68]               # the whole low porch: a strip of it stood up to the eaves and hid the balcony door
        for b in p["blocks"]:
            r = b["rect_m"]
            if abs(r[2]) < .1 and abs(r[3]) < .1 and b["from_m"] > 4.1:
                r[2], r[3] = round(r[2] + 1.68, 3), round(r[3] + 1.68, 3)
            elif r[1] - r[0] > 10 and b["from_m"] > 7.5:
                r[2], r[3] = 1.35, 1.72

    @town("252113634", "drawn as a low cottage of the neighbour's colour; the house is a white block of two storeys under a roof that falls to the street")
    def wiejska_14(p):
        white = "#efede7"
        p["colors"].update(wall=white, gable=white, side=white, trim=white, roof="#d3d4d2", frame="#4d4a48")
        base = 2.05                                                    # a low shed on the left, the house beside it
        flat(p, 0, base)
        p["eave_m"], p["plinth_m"] = base, .25
        p["roof"]["parts"][1].update(rect_m=[8.4, 12.6, 0, 1.8], eave_m=base, ridge_m=base + .06, overhang_m=0)
        p["blocks"] = [b for b in p["blocks"] if b["rect_m"][3] < -.75]
        p["chimneys"] = []
        for r in ([2.9, 12.6, 1.78, 7.1], [8.4, 12.6, 0, 1.78]):
            p["blocks"].append(dict(rect_m=r, from_m=base - .02, to_m=5.72, color=white))
        slope(p, 2.9, 8.4, [(1.78, 6.05), (7.1, 6.95)], 5.7, over=.2)
        slope(p, 8.4, 12.6, [(0, 5.85), (1.78, 6.05), (7.1, 6.95)], 5.7, over=.2)
        o = today._School(h)
        pane, dark = _kit(h)[1].pane, "#4d4a48"
        o.box("front", 1.75, 3.6, 4.6, 0, .05, .1, 2.2, "#4a302a")
        for t in (4.4, 6.9):
            pane(o, "front", 1.78, t - .85, t + .85, 4.0, 5.1, dark, panes=2)
        pane(o, "front", 1.78, 5.8, 7.6, 1.0, 2.3, dark, panes=2)
        for y in (1.0, 4.0):
            pane(o, "front", 0, 9.6, 11.4, y, y + 1.2, dark, panes=2)
        for t, y in ((1.2, 4.0), (5.0, 4.0), (5.0, 1.0)):
            pane(o, "right", 12.6, t - .6, t + .6, y, y + 1.2, dark, panes=2)
        for t in (4.4, 7.4, 10.6):
            for y in (1.0, 4.0):
                pane(o, "back", 7.1, t - .65, t + .65, y, y + 1.25, dark, panes=2)
        p["blocks"] += o.j.blocks
        p.pop("quiet_sides", None)
        p["facades"] = {side: {"openings": []} for side in ("left", "right", "back")}

    def ukosna(way, gable, ridge):
        @town(way, "half of a pair: eaves and front gable 1 m too low, the house stands 1.7 m farther from the street")
        def f(p):
            up = .95
            p["eave_m"] = round(p["eave_m"] + up, 2)
            p["roof"]["parts"][0]["ridge_m"] = ridge
            for g in p["front"]["gables"]:
                g.update(t0_m=gable[0], t1_m=gable[1], eave_m=5.6, peak_m=8.85)
                g["window"]["sill_m"] = round(g["window"]["sill_m"] + up, 2)
            move_blocks(p, up, lambda b: b["from_m"] > 4.2)
            for c in p.get("chimneys") or []:
                c["top_m"] = max(c["top_m"], ridge + .8)
    ukosna("247159930", (2.0, 6.0), 10.2)
    ukosna("247159924", (4.0, 8.0), 10.2)

    @town("896785826", "walls and roof 7 % too high, the house stands half a metre nearer to the street")
    def sajenek_5(p):
        low = lambda v: round(v if v < 3.4 else 3.4 + (v - 3.4) * .93 - .1, 3)
        p["eave_m"] = low(p["eave_m"])
        for r in p["roof"].get("parts") or [p["roof"]]:
            for key in ("eave_m", "ridge_m"):
                if r.get(key):
                    r[key] = low(r[key])
        for b in p.get("blocks") or []:
            if b["to_m"] > 3.4 and b.get("shape") not in ("bush", "cone", "loft"):
                b["from_m"], b["to_m"] = low(b["from_m"]), low(b["to_m"])
        for c in p.get("chimneys") or []:
            c["top_m"] = low(c["top_m"])


def _shut(p):
    """The sheet edge on top of a wall would show below the roof: the last strip of the wall becomes a plain box."""
    for body in p["bodies"]:
        t0, t1, d0, d1 = body["rect_m"]
        for roof in p["roofs"]:
            a, b, c, d = roof["rect_m"]
            if 0 <= roof["eave_m"] - body["height_m"] < .25 and a < t0 + .4 and b > t1 - .4 and c < d0 + .4 and d > d1 - .4:
                body["height_m"] = round(roof["eave_m"] - .15, 2)
                p["blocks"].append(dict(rect_m=[t0, t1, d0, d1], from_m=round(roof["eave_m"] - .2, 2), to_m=round(roof["eave_m"] - .01, 2), color=body["color"], top=body["color"]))
                break


def _kit(h):
    import today
    from baraki_most import tools
    return today, tools({**h, "E": []}, "Augustów")


def apply(models, h):
    from market import mellow
    today, k = _kit(h)
    _drawings(k, today, h)
    _town(today, h)
    done = 0
    for model in models:
        way = model["target"].rsplit("-", 1)[-1]
        if way in EDITS and model["recipe"] == "estate_block":
            model["params"] = deepcopy(model["params"])
            EDITS[way](model["params"])
            model["evidence"] = f"{model['evidence']} Set right after Street View and the surface model of 2025 (round 63): before, {WHY[way]}."
            done += 1
            continue
        if way in TOWN and model["recipe"] == "town_house":
            model["params"] = deepcopy(model["params"])
            TOWN[way](model["params"])
            model["evidence"] = f"{model['evidence']} Set right after Street View and the surface model of 2025 (round 63): before, {WHY[way]}."
            done += 1
            continue
        if way not in HOUSES or model["recipe"] != "estate_block":
            continue
        f, keep, stacks, colors = HOUSES[way]
        old = model["params"]
        o = today._School(h)
        o.skylights = []
        f(o, old)
        fresh = dict(bodies=o.bodies, stacks=o.stacks, paint=o.paint, roofs=o.roofs, lettering=o.letters, blocks=o.j.blocks)
        if o.skylights:
            fresh["skylights"] = o.skylights
        _shut(fresh)
        fresh = mellow(fresh)
        fresh["blocks"] = [deepcopy(b) for b in old.get("blocks") or [] if keep(b)] + fresh["blocks"]
        if stacks:
            fresh["stacks"] = [deepcopy(s) for s in old.get("stacks") or [] if stacks is True or s["side"] == stacks] + fresh["stacks"]
            fresh["paint"] = [deepcopy(s) for s in old.get("paint") or [] if stacks is True or s["side"] == stacks] + fresh["paint"]
        gone = {"bodies", "stacks", "paint", "roofs", "lettering", "blocks", "outline_m", "base_cuts", "skylights", "niches", "canopy", "caps"}
        model["params"] = {**{a: b for a, b in old.items() if a not in gone}, "base_m": .1, "outline_m": [list(b["rect_m"]) for b in o.bodies], **fresh}
        model["evidence"] = f"{model['evidence']} Drawn anew after Street View and the surface model of 2025 (round 63): before, {WHY[way]}."
        done += 1
    return done


def cornices(models, plans, frame):
    """The same for roofs written without a rectangle of their own: such a roof covers the whole frame of the plan, so the slope is read off the outline (wysokosci.tuck knows only written rectangles)."""
    from shapely.geometry import Polygon

    import wysokosci
    done = []
    for model in models:
        p = model["params"]
        parts = (p.get("roof") or {}).get("parts") or [] if model["recipe"] == "town_house" else []
        bare = [q for q in parts if not q.get("rect_m") and q.get("ridge_m") and q.get("kind", "gable") != "flat"]
        way = model["target"].rsplit("-", 1)[-1]
        ring = plans.get(way, [])
        if not bare or len(ring) < 4 or p.get("front_at", "front") not in (model.get("anchors") or {}):
            continue
        f = frame(Polygon(ring), model)
        td = [((x - f.o[0]) * f.t[0] + (y - f.o[1]) * f.t[1], (x - f.o[0]) * f.n[0] + (y - f.o[1]) * f.n[1]) for x, y in ring]
        size = [0, max(t for t, _ in td), 0, max(d for _, d in td)]
        trial = {**p, "roof": {"parts": [{**q, "rect_m": q.get("rect_m") or size} for q in parts]}, "cornice": deepcopy(p.get("cornice")) or {}}
        was = trial["cornice"].get("under_m", 0)
        wysokosci.tuck(trial)
        if trial["cornice"].get("under_m", 0) - was > .02:
            p["cornice"] = trial["cornice"]
            done.append(way)
    return done
