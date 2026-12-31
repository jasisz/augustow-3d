"""Round 64: houses drawn after Street View, the orthophoto of 2025 and the surface model of 13 May 2025.

Nine houses with an empty band above their windows, a new house at Bociania 5, the parish house beside the old timber presbytery and three
small faults. The same means as in round 63 (rysunki63.py): `draw` gives a house a new form in its street frame (t metres along the front from the left, d into
the plot, heights above the ground at the house), `town` and `edit` change what is there.
"""
from copy import deepcopy

from rysunki63 import W, _kit, _shut, flat, fold, move_blocks, shift_windows

HOUSES, TOWN, EDITS, WHY = {}, {}, {}, {}
NEW = {   # today another house stands here than the one described before: name, evidence
    "252113647": ("Nowy biały dom pod grafitową blachą, ul. Bociania 5",
                  "A new house in place of an old cottage. Its form from the GUGiK surface model of 13 May 2025 and the orthophoto of 2025, its walls from Street View of August 2024, "
                  "from ulica Zygmuntowska and from two places on ulica Wiejska: white walls on a grey plinth, a steep roof of dark sheet with two gabled dormers to the south, a wide cross "
                  "gable to the north with a small balcony, and a deep open gable to the east over a terrace on concrete posts, then still being built. The front to ulica Bociania is not on "
                  "any picture newer than the house: its openings are guesses.", "2024-08", "ulica Zygmuntowska and ulica Wiejska"),
    "440236964": ("Niski szary dom pod ciemną blachodachówką, ul. Myśliwska 11",
                  "Its form from the GUGiK surface model of 13 May 2025, its front from Street View of September 2024: a low grey house of one storey under a dark roof of sheet tiles, steep to "
                  "the street and long to the yard. The two-storey cube described here before is its neighbour to the right. The sides and the rear are not seen: their openings are guesses.",
                  "2024-09", "ulica Myśliwska"),
}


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


def sheet(o, a, b, points, color, axis="d", over=0, thick=.14):
    """A roof of any profile without walls under it, from `a` to `b`."""
    line = list(points)
    for n, (p, q) in ((0, line[:2]), (-1, line[-2:][::-1])):
        line[n] = (p[0] + over * (1 if p[0] > q[0] else -1), p[1] - over * abs((q[1] - p[1]) / (q[0] - p[0])) * (1 if q[1] > p[1] else -1))
    for (u, y), (v, z) in zip(line, line[1:]):
        o.block(*((a, b, u, v) if axis == "d" else (u, v, a, b)), min(y, z), max(y, z) + thick, color)
        o.j.blocks[-1].update(shape="loft", axis=axis, ends_m=[[a, b, y, y + thick], [a, b, z, z + thick]], caps=[True, True])


def _drawings(k):
    pane, leaf, stack, flight, slab, upright = k.pane, k.leaf, k.stack, k.flight, k.slab, k.upright

    def panes(o, side, line, items, frame=W):
        """(middle, width, sill, head[, panes])"""
        for t, w, low, high, *n in items:
            pane(o, side, line, t - w / 2, t + w / 2, low, high, frame, panes=n[0] if n else 1 if w < .95 else 2 if w < 1.75 else 3)

    def posts(o, places, low, high, color, size=.14):
        for t, d in places:
            o.block(t - size / 2, t + size / 2, d - size / 2, d + size / 2, low, high, color)

    @draw("252113647", "the old cottage, gone since, at the height of the new house")
    def bociania_5(o):
        white, roof, frame, stone, wood = "#eceae5", "#4b4542", "#5a3b2c", "#a5a39d", "#a9562f"
        west, east, foot, peak, mid = -.9, 9.4, 5.4, 11.05, 4.25
        o.body(west, east, .1, 10.6, foot, color=white, plinth_m=1.3)
        line = [(west, 5.5), (mid, peak), (east, 5.5)]
        fold(o, .1, 10.6, line, foot, white, roof, .4, axis="t")
        sheet(o, 11.0, 13.3, line, roof, axis="t", over=.4)                              # the roof runs on over the terrace
        fold(o, west, mid, [(.55, 6.47), (5.6, 10.6), (10.6, 6.5)], foot, white, roof, .4)   # the cross gable
        for d in (2.7, 7.8):                                                              # two gabled dormers standing on the wall
            o.body(7.0, east + .02, d - 1.15, d + 1.15, 7.65, color=white, plinth_m=1.3)
            o.roof("gable", "parallel", (5.4, east + .02, d - 1.15, d + 1.15), 7.7, 8.8, .35, color=roof, gable=white)
            panes(o, "right", east + .02, [(d, 1.3, 6.1, 7.4, 2), (d, 1.5, 2.6, 4.2, 2)], frame)
        o.block(west, east, 10.6, 13.0, 1.1, 1.35, stone)                                 # the terrace, its slab and the open gable
        o.block(west, east, 10.6, 13.0, 4.45, 4.7, stone)
        posts(o, [(t, 12.85) for t in (west + .15, 2.4, 5.9, east - .15)], 0, 4.45, stone, .26)
        posts(o, [(1.4, 12.8), (7.1, 12.8)], 4.7, 7.6, wood, .2)
        o.block(1.2, 7.3, 12.7, 12.9, 7.55, 7.8, wood)
        flight(o, "back", 13.0, 1.8, 5.2, 1.25, 1.9, stone, 6)
        panes(o, "back", 10.6, [(6.9, 2.4, 1.5, 3.9, 2), (2.2, 1.3, 2.4, 3.9, 2)], frame)
        for t in (2.3, 6.2):
            leaf(o, "back", 10.6, t, .95, 4.75, 7.0, "#4d5a62")
        leaf(o, "right", east, 9.9, .9, 1.35, 3.4, "#4d423c")
        panes(o, "left", west, [(7.3, 1.2, 2.5, 4.0, 2), (5.6, .7, 2.5, 3.8, 1), (4.6, .55, 2.5, 3.8, 1), (7.9, .9, 5.7, 6.9, 1), (3.0, .9, 5.7, 6.9, 1), (5.6, .8, 8.3, 9.4, 1)], frame)
        pane(o, "left", west, 5.0, 6.2, 4.75, 7.0, frame, panes=2)
        o.box("left", west, 4.7, 6.5, 0, .9, 4.5, 4.68, "#d8d6d0")
        panes(o, "front", .1, [(2.6, 1.3, 2.5, 4.0), (6.4, 1.3, 2.5, 4.0), (2.6, 1.1, 5.6, 7.0), (6.0, 1.1, 5.6, 7.0)], frame)
        stack(o, 5.1, 9.2, 10.0, 11.9, (.9, .6), "#4b4542")

    @draw("1085122163", "the eaves stood 1 m too high, the garage had no roof of its own and the bay a wrong one", keep=lambda b: b["rect_m"][3] < -1.3)
    def swierkowa_8(o):
        wall, roof, frame = "#cbc7ca", "#2f3135", "#3a3a3d"
        o.body(0, 7.1, 0, 8.3, 2.95, color=wall, plinth_m=.3)
        o.roof("hip", "perpendicular", (0, 7.1, 0, 8.3), 3.05, 6.45, .65, color=roof)
        o.body(4.9, 18.3, 2.9, 14.6, 4.2, color=wall, plinth_m=.3)
        o.roof("hip", "parallel", (4.9, 18.6, 2.9, 14.6), 4.35, 9.3, .75, color=roof)
        o.body(8.8, 14.0, 9.0, 15.6, 4.2, color=wall, plinth_m=.3)
        o.roof("hip", "perpendicular", (8.6, 14.2, 6.0, 15.6), 4.35, 8.2, .6, color=roof)
        o.body(14.4, 18.5, 14.5, 18.4, 2.55, color=wall, plinth_m=.3)                     # the covered terrace at the back
        o.roof("hip", "perpendicular", (14.4, 18.5, 12.5, 18.4), 2.65, 4.2, .5, color=roof)
        a, b, line, peak = 8.45, 13.75, .5, 11.1
        o.body(a, b, line, 6.0, 5.4, color=wall, plinth_m=.3)                             # the bay under its broken gable
        shape = [(a, 5.45), (a + 1.15, 6.85), (peak, 7.85), (b - 1.15, 6.85), (b, 5.45)]
        fold(o, line, 5.6, shape, 5.4, wall, roof, .3, axis="t")
        sheet(o, line - .55, line - .3, shape, roof, axis="t", over=.3)
        o.box("front", line, a - .05, b + .05, 0, .08, 2.62, 2.78, "#dddadb")
        for t in (a + .2, b - .2):
            o.box("front", line, t - .2, t + .2, 0, .07, 0, 2.62, "#dddadb")
        pane(o, "front", line, 10.35, 12.0, 3.05, 5.3, frame, panes=2)
        for y in (3.2, 3.45, 3.7, 3.95):
            o.box("front", line, 10.2, 12.75, .12, .16, y, y + .05, frame)
        for t in (10.2, 12.7):
            o.box("front", line, t, t + .05, 0, .16, 3.05, 4.0, frame)
        panes(o, "front", line, [(11.0, 1.5, .95, 2.35)], frame)
        o.box("front", 0, 1.55, 6.35, 0, .04, .05, 2.5, "#54382e")                         # the garage
        o.box("front", 0, 1.45, 6.45, 0, .03, 2.5, 2.6, frame)
        panes(o, "front", 2.9, [(7.75, 1.0, 1.05, 2.45, 1), (15.7, 1.6, 1.05, 2.45, 2)], frame)
        o.skylights = [dict(roof=0, at_m=4.1, up=.5, side=-1, width_m=.8, length_m=1.1)]
        panes(o, "left", 0, [(3.0, 1.0, 1.2, 2.3), (6.2, 1.0, 1.2, 2.3)], frame)
        panes(o, "right", 18.3, [(5.0, 1.4, 1.05, 2.45), (11.0, 1.4, 1.05, 2.45)], frame)
        panes(o, "back", 15.6, [(11.4, 1.8, .4, 2.5)], frame)
        stack(o, 8.7, 9.6, 8.0, 10.2, (.6, .5), "#3a3a3d")

    @draw("247409682", "the porch as high as the house and the eaves 0.7 m too high", keep=lambda b: b["rect_m"][3] < -.5)
    def zarzecze_5(o):
        wall, roof, pale = "#c9c6bf", "#7f969f", "#d3b9b4"
        o.body(0, 9.1, 1.7, 7.8, 4.25, color=wall, pattern="timber", plinth_m=.7)
        fold(o, 0, 9.1, [(1.7, 4.35), (4.9, 8.0), (7.8, 4.7)], 4.25, wall, roof, .35, pattern="timber")
        o.block(2.7, 5.9, 1.95, 5.0, 4.25, 6.6, wall)                                      # the box dormer
        o.j.blocks[-1]["pattern"] = "timber"
        slab(o, 2.45, 6.15, 1.65, 5.0, 6.6, 7.95, roof)
        o.body(2.7, 5.9, 0, 1.7, 2.95, color=wall, pattern="timber", plinth_m=.7)
        slab(o, 2.45, 6.15, -.3, 1.95, 3.0, 4.75, roof)                                    # one sheet from the porch up to the dormer
        o.j.blocks[-1]["ends_m"] = [[2.45, 6.15, 3.0, 3.12], [2.45, 6.15, 4.75, 4.87]]
        for t in (2.7, 5.9):                                                               # its triangular cheeks
            o.block(t - .02 if t < 4 else t - .1, t + .1 if t < 4 else t + .02, 0, 1.95, 2.9, 4.7, wall)
            o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[*o.j.blocks[-1]["rect_m"][:2], 2.9, 3.2], [*o.j.blocks[-1]["rect_m"][:2], 2.9, 4.72]], caps=[True, True])
        panes(o, "front", 1.95, [(4.3, 1.15, 5.05, 6.4, 1)])
        panes(o, "front", 0, [(4.0, .8, 1.45, 2.8, 1)])
        panes(o, "front", 1.7, [(1.5, 1.1, 1.55, 2.9, 2), (7.5, 1.1, 1.55, 2.9, 2)])
        leaf(o, "left", 2.7, .9, .85, .7, 2.7, "#6a4a3c")
        o.box("right", 9.1, 1.72, 7.78, 0, .03, .7, 4.25, pale)
        o.block(3.0, 6.6, 5.0, 8.6, 4.25, 7.0, wall)                                       # the box dormer to the yard
        slab(o, 2.8, 6.8, 4.95, 8.8, 7.75, 7.0, roof)
        o.body(2.8, 6.9, 7.8, 10.7, 5.05, color=wall, plinth_m=.6)
        slab(o, 2.6, 7.1, 8.6, 11.0, 5.55, 5.1, roof)
        o.body(0, 2.8, 7.8, 10.9, 3.35, color=wall, plinth_m=.6)
        slab(o, -.2, 2.8, 7.7, 11.1, 3.9, 3.4, roof)
        for side, line in (("left", 0), ("right", 9.1)):
            panes(o, side, line, [(4.8, 1.1, 1.55, 2.9), (4.8, .9, 5.0, 6.3)])
        panes(o, "back", 10.7, [(4.8, 1.2, 1.55, 2.9)])
        stack(o, 3.4, 5.1, 7.4, 9.1, (.6, .5), "#4d4240")

    @draw("247156416", "the house stood 1.3 m too far from the street and its eaves were 0.6 m too high", keep=lambda b: b["rect_m"][3] < -1.3, kept_by=1.3)
    def zeglarska_12(o):
        wall, red, brick, frame = "#b4783a", "#8d3f3c", "#8f4732", "#6e2c28"
        o.body(0, 12.9, 0, 7.4, 4.0, color=wall, pattern="timber_upright", plinth_m=.45)
        fold(o, 0, 12.9, [(0, 4.1), (3.55, 7.75), (7.4, 3.8 + .25)], 4.0, wall, red, .55, pattern="timber_upright")
        a, b, top = 2.55, 9.45, 7.75                                                       # the cross gable, its boards out to the edge of the eaves
        fold(o, -.35, 3.6, [(a, 4.1), (6.0, top), (b, 4.1)], 4.0, brick, red, .3, axis="t", pattern="timber")
        slab(o, a, b, -.65, 0, 3.72, 4.05, red)
        o.body(4.2, 8.6, 7.4, 11.9, 4.2, color=wall, pattern="timber_upright", plinth_m=.45)
        fold(o, 6.6, 11.9, [(4.2, 4.3), (6.4, 6.45), (8.6, 4.3)], 4.2, wall, red, .35, axis="t", pattern="timber_upright")
        for t in (2.2, 10.2):
            o.box("front", 0, t - 1.0, t + 1.0, 0, .04, 1.1, 2.95, frame)
            panes(o, "front", 0, [(t, 1.7, 1.22, 2.85, 2)])
        for t in (0, 12.9):
            o.box("front", 0, t - .08, t + .08, 0, .05, .45, 4.0, frame)
        o.box("front", 0, 0, 12.9, 0, .03, .45, .6, frame)
        for side, line in (("left", 0), ("right", 12.9)):
            panes(o, side, line, [(2.0, 1.1, 1.3, 2.8), (5.4, 1.1, 1.3, 2.8), (3.6, .9, 4.6, 5.8)])
        panes(o, "back", 11.9, [(6.4, 1.2, 1.3, 2.7)])
        leaf(o, "right", 8.6, 9.3, .95, .45, 2.5, "#6a3d2c")
        stack(o, 4.9, 3.75, 7.2, 8.7, (.6, .5), "#8a5040")
        stack(o, 6.9, 3.75, 7.2, 8.7, (.6, .5), "#8a5040")

    @draw("440236964", "the two-storey cube of the neighbour stood here, its eaves 3.5 m too high")
    def mysliwska_11(o):
        wall, roof, frame = "#a9a7a6", "#3d3f42", "#efeeea"
        o.body(0, 10, 0, 12.1, 3.1, color=wall, plinth_m=.6)
        fold(o, 0, 10, [(0, 3.25), (4.5, 7.75), (6.2, 6.25), (12.1, 3.25)], 3.1, wall, roof, .3)
        panes(o, "front", 0, [(3.0, 1.6, 1.25, 2.65), (7.3, 1.6, 1.25, 2.65)], frame)
        for side, line in (("left", 0), ("right", 10)):
            panes(o, side, line, [(3.2, 1.1, 1.25, 2.65), (4.6, 1.0, 4.4, 5.6)], frame)
        leaf(o, "right", 10, 7.6, .95, .5, 2.6, "#6d6f72")
        panes(o, "back", 12.1, [(2.8, 1.1, 1.25, 2.55), (7.0, 1.1, 1.25, 2.55)], frame)
        stack(o, 6.2, 4.9, 7.0, 8.4, (.8, .55), "#8d8b89")

    @town("245166448", "both windows stood too low in the wall")
    def mostowa_11(p):
        for s, y in zip(p["storeys"], (2.05, 5.3)):
            s["sill_m"] = y
        for s, y in zip(p["quiet_sides"]["levels"], (2.05, 5.3)):
            s["sill_m"] = y

    @town("244856035", "the upper windows were read too low, the roof falls less to the right")
    def nadrzeczna_112(p):
        for b in p["blocks"]:
            if b["from_m"] > 6.1 and b["to_m"] < 7.6 and b["rect_m"][3] <= 0 and 6 < b["rect_m"][0] < 7:
                b["from_m"], b["to_m"] = round(b["from_m"] + .35, 3), round(b["to_m"] + .35, 3)

    @town("244139889", "a garage door in the house wall: the garage stands beside the house under a roof of its own")
    def dabrowskiego_4a(p):
        dark, wall, roof = "#4d423c", p["colors"]["wall"], p["colors"]["roof"]
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"][0] > 10.6 and b["rect_m"][1] < 13.4 and b["to_m"] < 3 and b["rect_m"][3] == 3.2)]
        box = lambda t0, t1, d0, d1, y0, y1, c: dict(rect_m=[t0, t1, d0, d1], from_m=y0, to_m=y1, color=c, top=c)  # noqa: E731
        high = box(13.62, 16.4, 1.5, 12.9, 3.05, 4.2, roof)
        p["blocks"] += [box(13.64, 16.4, 1.6, 12.8, -.1, 3.0, wall), box(14.0, 16.1, 1.55, 1.6, .05, 2.45, dark), box(14.1, 16.0, 1.52, 1.6, .05, 2.36, "#4a3230"),
                        dict(high, rect_m=[13.62, 16.8, 1.2, 4.2], shape="loft", axis="d", ends_m=[[13.62, 16.8, 2.95, 3.07], [13.62, 14.2, 2.95, 4.35]], caps=[True, True]),
                        dict(high, rect_m=[13.62, 16.8, 4.2, 13.2], shape="loft", axis="t", ends_m=[[4.2, 13.2, 2.95, 4.35], [4.2, 13.2, 2.95, 3.07]], caps=[True, True])]
        move_blocks(p, -.45, lambda b: b["rect_m"][2] > 3.6 and b["from_m"] > 4 and b["rect_m"][0] > 3 and b["rect_m"][1] < 8)
        p["chimneys"] = [dict(p["chimneys"][0], t_m=9.1, d_m=6.2, top_m=11.4)]

    @town("252113635", "the eaves 0.35 m and the wavy gable over the garage 0.7 m too high")
    def wiejska_35(p):
        main, left = p["roof"]["parts"]
        p["eave_m"] = main["eave_m"] = 5.15
        main["ridge_m"] = 10.0
        left.update(eave_m=5.15, ridge_m=9.0, rect_m=[0, 3.6, 1.8, 10.4])
        move_blocks(p, -.35, lambda b: b["rect_m"][1] < 3.9 and b["to_m"] < 5.6 and b["from_m"] > 4)
        move_blocks(p, -.7, lambda b: b["rect_m"][1] < 3.7 and b["from_m"] >= 7.7)
        for b in p["blocks"]:
            if b["rect_m"][1] < 3.7 and b["from_m"] == 5.5:
                b["from_m"], b["to_m"] = 5.15, 7.1
            elif 4.9 < b["from_m"] < 5.0 and b["to_m"] == 5.5:
                pass
            elif .8 < b["rect_m"][0] < 1.1 and b["to_m"] > 7.3 and b["from_m"] < 6.4:
                b["from_m"], b["to_m"] = round(b["from_m"] - .45, 3), round(b["to_m"] - .45, 3)

    @town("247409684", "the rear wing was a storey too low")
    def zarzecze_3(p):
        wall, roof, frame = p["colors"]["wall"], p["colors"]["roof"], p["colors"]["frame"]
        box = lambda t0, t1, d0, d1, y0, y1, c, top=None: dict(rect_m=[t0, t1, d0, d1], from_m=y0, to_m=y1, color=c, top=top or c)  # noqa: E731
        p["annexes"] = [*(p.get("annexes") or []), dict(rect_m=[-.5, 2.88, 8.7, 13.6], height_m=3.0)]
        p["roof"]["parts"].append(dict(kind="gable", ridge="perpendicular", rect_m=[2.9, 9.6, 4.9, 10.6], eave_m=8.4, ridge_m=10.35, overhang_m=.3, on_walls=False))
        p["blocks"] += [box(2.9, 9.58, 8.4, 10.58, 5.9, 8.38, wall), box(2.9, 9.58, 10.58, 13.3, 5.9, 7.7, wall), box(2.7, 9.8, 10.5, 13.5, 7.7, 7.86, roof),
                        box(2.9, 9.58, 5.0, 8.4, 7.4, 8.38, wall)]
        for t in (4.6, 7.8):
            p["blocks"] += [box(t - .7, t + .7, 13.3, 13.36, 5.0, 6.6, frame), box(t - .62, t + .62, 13.3, 13.39, 5.08, 6.52, "#4d5a62")]

    @town("247405258", "the rear gable hung in the air as a red canopy: the walls under it were as low as the front eaves")
    def partyzantow_13(p):
        wall = p["colors"]["wall"]
        rear = p["roof"]["parts"][1]
        rear.update(rect_m=[3.2, 8.6, 5, 10.9], eave_m=6.6, ridge_m=9.3, overhang_m=.35, on_walls=False)
        p["blocks"].append(dict(rect_m=[3.22, 8.58, 6.0, 10.88], from_m=4.2, to_m=6.58, color=wall, top=wall, pattern="timber"))

    @edit("440237585", "two gabled roofs where one long roof runs over the whole depth, the dormer 1.4 m too high")
    def limanowskiego_37(p, o):
        brown, roof = p["bodies"][0].get("color") or p["colors"]["wall"], "#585c60"
        for b in p["bodies"]:
            if b["rect_m"][2] > 9:
                b["height_m"] = 4.85
        p["roofs"] = []
        p["blocks"] = [b for b in p["blocks"] if not (b["rect_m"] == [2.3, 7.0, 1.1, 5.8] or b["rect_m"] == [2.6, 6.7, 1.5, 5.6] or b["rect_m"][2] > 9 and b["to_m"] > 4.1 and b["rect_m"][1] - b["rect_m"][0] > 8 or b["rect_m"] == [0, 9.0, 1.9, 9.6])]
        fold(o, 0, 9.0, [(1.9, 5.0), (5.6, 7.45), (12.4, 6.05)], 4.8, brown, roof, .35, pattern="timber")
        o.block(2.35, 7.25, 1.95, 5.2, 4.8, 6.25, brown)
        o.j.blocks[-1]["pattern"] = "timber"
        o.block(2.1, 7.5, 1.6, 5.5, 6.25, 7.45, roof)
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[2.1, 7.5, 6.25, 6.37], [2.1, 7.5, 7.32, 7.44]], caps=[True, True])
        for b in p["blocks"]:
            if b.get("shape") == "panel" and b["rect_m"][2] > 1 and b["rect_m"][3] < 1.6 and b["from_m"] > 5:      # the windows of the dormer
                b["rect_m"][2:] = [round(v + .45, 3) for v in b["rect_m"][2:]]
                low = lambda y: round(5.0 + (y - 5.48) * .8, 3)  # noqa: E731
                b["from_m"], b["to_m"] = low(b["from_m"]), low(b["to_m"])
                b["line_m"] = [[t, round(d + .45, 3)] for t, d in b["line_m"]]
                b["outline_m"] = [[t, low(y)] for t, y in b["outline_m"]]

    @edit("247030795", "the whole house stands 11 degrees askew to its frame, the roof had two ridges and the right half was too low")
    def nowomiejska_107(p, o):
        wall, red = "#e8e6df", "#9a3438"
        squeeze = lambda t: 8.6 + (t - 6.6) * .9 if t > 6.55 else t + 2.0  # noqa: E731
        kept = []
        for b in p["blocks"]:
            t0, t1, d0, d1 = b["rect_m"]
            if b.get("shape") == "loft" or b["rect_m"] in ([10.8, 13.6, 3.4, 5.1], [0, 6.6, 1.2, 13.0], [6.5, 22.6, 3.6, 13.4], [13.6, 18.0, 3.2, 8.6], [13.3, 18.3, 2.9, 8.8]):
                continue
            if d0 > 12.5:
                dd = -2.0 if t0 > 6.5 else -1.4
            elif t1 < .2:
                dd = -1.4
            elif t0 > 22:
                dd = -2.4
            else:
                dd = -2.1 if t1 < 6.6 else -1.8
            b["rect_m"] = [round(v, 3) for v in (squeeze(t0), squeeze(t1), d0 + dd, d1 + dd)]
            kept.append(b)
        p["blocks"] = kept
        p.update(frame_turn_deg=11.0, roofs=[], bodies=[dict(rect_m=[2.0, 8.6, -.9, 11.6], height_m=6.5, plinth_m=.8, color=wall), dict(rect_m=[8.6, 23.1, 1.8, 11.4], height_m=5.85, plinth_m=.8, color=wall),
                                                      dict(rect_m=[.6, 2.0, 3.2, 11.5], height_m=6.5, plinth_m=.8, color=wall), dict(rect_m=[13.0, 19.2, 11.4, 12.6], height_m=5.85, plinth_m=.8, color=wall)])
        p["outline_m"] = [list(b["rect_m"]) for b in p["bodies"]]
        fold(o, -.9, 5.8, [(2.0, 6.95), (5.05, 10.05), (8.6, 6.55)], 6.5, wall, red, .55, axis="t")
        fold(o, 8.6, 23.1, [(1.8, 5.95), (5.7, 9.95), (7.4, 8.6), (11.4, 6.7)], 5.85, wall, red, .4)
        fold(o, .6, 8.8, [(3.2, 7.3), (5.7, 9.9), (11.6, 8.4)], 6.5, wall, red, .3)
        fold(o, 6.4, 12.6, [(13.0, 6.6), (16.1, 9.45), (19.2, 6.6)], 5.85, wall, red, .35, axis="t")
        o.block(12.4, 14.9, 1.62, 3.6, 0, 7.55, "#3f3a3a")                                  # the dark strip of the stairs, cut by the roof
        o.block(14.95, 18.9, 1.55, 4.4, 5.6, 7.55, wall)                                    # the wide dormer beside it
        o.block(14.7, 19.2, 1.25, 4.6, 7.5, 8.9, red)
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[14.7, 19.2, 7.5, 7.66], [14.7, 19.2, 8.75, 8.9]], caps=[True, True])
        o.block(19.1, 23.3, -1.0, 2.2, 3.1, 6.45, red)                                      # the roof swept down over the right corner
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[19.1, 23.3, 3.1, 3.24], [19.1, 23.3, 6.3, 6.44]], caps=[True, True])
        posts(o, [(19.4, -.75), (23.0, -.75)], 0, 3.25, "#6a5a50", .2)


# Pieces whose back lay in the plane of the wall and flickered with it: by number, set 3 cm into the wall.
INTO = {"250081599": (0,), "245484523": tuple(range(13)), "244870152": (23, 24)}


def apply(models, h):
    from market import mellow
    today, k = _kit(h)
    _drawings(k)
    done = 0
    for model in models:
        way = model["target"].rsplit("-", 1)[-1]
        if way in INTO:
            model["params"] = deepcopy(model["params"])
            for n in INTO[way]:                                                           # nothing of it is seen
                model["params"]["blocks"][n]["rect_m"][3] = round(model["params"]["blocks"][n]["rect_m"][3] + .03, 3)
        said = f"{model['evidence']} Set right after Street View and the surface model of 2025 (round 64): before, {WHY.get(way)}."
        if way in TOWN and model["recipe"] == "town_house":
            model["params"] = deepcopy(model["params"])
            TOWN[way](model["params"])
        elif way in EDITS and model["recipe"] == "estate_block":
            p, o = deepcopy(model["params"]), today._School(h)
            EDITS[way](p, o)
            p["blocks"] = p["blocks"] + o.j.blocks                                    # in the colours the model has already
            model["params"] = p
        elif way in HOUSES:
            f, keep, kept_by = HOUSES[way]
            old, o = model["params"], today._School(h)
            o.skylights = []
            f(o)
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
            said = f"{model['evidence']} Drawn anew after Street View and the surface model of 2025 (round 64): before, {WHY[way]}."
        else:
            continue
        model["evidence"] = said
        if way in NEW:
            model["name"], model["evidence"], date, place = NEW[way]
            model["sources"] = deepcopy(model["sources"])                                 # the houses of a street share them
            for s in model["sources"]:
                if "Street View" in s["name"]:
                    s.update(name=f"Google Street View, {place}, {date} (looked at in a browser; visual reference only, not copied)", date=date)
        done += 1
    return done
