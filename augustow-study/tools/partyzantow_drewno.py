"""Two timber houses of ulica Partyzantów that deserve a hand of their own: number 2 on the corner of Kasztanowa, under a broken roof with balconies, and the "Old House" at 34a,
two storeys of green boards under creeper. The map cuts the second one in two.
Read off Street View of May 2013 and August to September 2024 and, for 34a, off a photograph of 2015 by its door."""
from market import dates as _dates
from plain import spruce

VIEW = {"name": "Google Street View, ulica Partyzantów and ulica Kasztanowa, May 2013 and September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
PHOTO = {"name": "Photograph of the door and the windows of 34a on its Google Maps page, 2015 (visual reference only, not copied)",
         "url": "https://www.google.com/maps", "license": "All rights reserved; consulted as reference", "date": "2015-03", "status": "Observed"}
_OLD = (1905, 1938, "two-storey timber house")
DATES = {"247402152": (1978, 1995, "timber-clad villa under a broken roof"), "247404175": _OLD, "247404178": _OLD}
W = "#f1efe8"


def dates():
    return _dates(DATES)


def entries(h):
    import today
    from market import foliage, mellow
    E, add, pane, leaf, stack, many, balcony, levels, place, face, disc, gable_mark, put = today._blocks(h, "ul. Partyzantów, Augustów")

    def slab(o, t0, t1, d0, d1, y0, y1, color, axis="t", thick=.16):
        """A leaning sheet from y0 to y1, along t or along d."""
        o.block(t0, t1, d0, d1, min(y0, y1), max(y0, y1) + thick, color)
        a, b = (d0, d1) if axis == "t" else (t0, t1)
        o.j.blocks[-1].update(shape="loft", axis=axis, ends_m=[[a, b, y0, y0 + thick], [a, b, y1, y1 + thick]], caps=[True, True])

    def bush(o, t0, t1, d0, d1, y0, y1, color):
        o.block(t0, t1, d0, d1, y0, y1, color)
        o.j.blocks[-1]["shape"] = "bush"

    def cone(o, t, d, r, y0, y1, color):
        o.block(t - r, t + r, d - r, d + r, y0, y1, color)
        o.j.blocks[-1]["shape"] = "cone"

    # --- number 2: boards, balconies and a roof with a break
    amber, light, russet, dark, sheet, pale = "#9a5a34", "#a8663c", "#7d4131", "#3f2c24", "#8d8f8e", "#b4bbbf"
    FOOT, BREAK, RIDGE = (1.25, 12.55, 4.6), (2.9, 10.9, 7.8), (6.9, 6.9, 10.75)
    o = today._School(h)

    def edge(y):
        (a, b, low), (c, d, high) = (FOOT, BREAK) if y < BREAK[2] else (BREAK, RIDGE)
        f = min(1, (y - low) / (high - low))
        return a + (c - a) * f, b + (d - b) * f

    o.body(1.5, 12.0, 2.5, 15.6, 4.65, plinth_m=.3, color=amber, pattern="timber")
    y, k = 4.6, 0
    while y < 10.65:                                                                     # the gables are laid board by board, each in two steps that keep close to the roof
        a, b = edge(y + .1)
        o.block(a + .01, b - .01, 2.5, 15.6, y, y + .1, (amber, light, "#94552f")[k // 2 % 3])
        y, k = y + .1, k + 1
    for side, line, color in (("front", 2.5, russet),):                                  # the shaded end is darker, in three belts of boards
        y, k = 2.6, 0
        while y < 10.5:
            a, b = edge(max(y + .2, 4.6)) if y >= 4.5 else (1.5, 12.0)
            upright = 5.1 < y < 6.1 or 7.8 < y < 9.1
            o.box(side, line, a + .14, b - .14, 0, .03, y, y + .2, ("#74392c", russet, "#83463a")[0 if upright else k % 3])
            y, k = y + .2, k + 1
        for y in (5.1, 6.15, 7.8, 9.2):
            a, b = edge(y + .1)
            o.box(side, line, a + .14, b - .14, 0, .05, y, y + .08, "#4f2a22")
    for (a, b, low), (c, d, high) in ((FOOT, BREAK), (BREAK, RIDGE)):                    # the roof: grey sheet, steep below and flatter above
        steep = low < 5
        for p, q, y0, y1, gap in ((a, c, low, high, (5.4, 12.8)), (d, b, high, low, (4.1, 13.5))):
            for d0, d1 in ((2.0, gap[0]), (gap[1], 17.5)) if steep else ((2.0, 17.5),):
                slab(o, p, q, d0, d1, y0, y1, "#85888a" if steep else sheet)
            for d0 in (1.95, 17.4):                                                      # dark boards along the verges
                slab(o, p, q, d0, d0 + .16, y0 - .22, y1 - .22, dark, thick=.4)
    # the long dormers on both slopes
    for line, side, d0, d1, inner in ((12.35, "right", 4.1, 13.5, 10.3), (1.45, "left", 5.4, 12.8, 3.5)):
        a, b = sorted((line, inner))
        for k in range(15):
            o.block(a, b, d0, d1, 4.6 + .2 * k, 4.8 + .2 * k, (amber, light, "#94552f")[k % 3])
        out = line + (.45 if side == "right" else -.45)
        p, q = sorted(((inner, 8.45), (out, 7.45)))
        slab(o, p[0], q[0], d0 - .25, d1 + .25, p[1], q[1], sheet)
        o.box(side, line, d0 - .2, d1 + .2, .3, .5, 7.3, 7.5, dark)
        for at, w in ((6.4, 1.5), (9.6, 2.4)) if side == "right" else ((7.4, 1.4), (10.8, 1.4)):
            pane(o, side, line, at - w / 2, at + w / 2, 5.5, 6.9, dark, panes=3 if w > 2 else 2)
    for a, b, p, q in ((10.6, 13.2, 1.15, 1.2), (10.6, 10.65, 0, 1.2), (13.15, 13.2, 0, 1.2)):
        o.box("right", 12.35, a, b, p, q, 5.3, 6.35, "#e3dcc8")                      # the pale parapet of a small balcony
    for k in range(5):                                                                   # the flat-topped eyebrow window near the ridge
        o.block(7.9, 9.85, 5.7 + .22 * k, 9.9 - .22 * k, 8.75 + .2 * k, 8.95 + .2 * k, dark)
    for k in range(3):
        o.box("right", 9.85, 6.65 + .82 * k, 7.35 + .82 * k, 0, .04, 8.95, 9.55, "#4d5a62")
    slab(o, 7.6, 10.1, 6.5, 9.1, 9.95, 9.75, sheet)
    for d in (4.9, 7.6):                                                                 # two chimneys, white below and brick above
        o.block(7.5, 8.3, d - .55, d + .55, 9.6, 10.9, "#dcd8cd")
        o.block(7.4, 8.4, d - .65, d + .65, 10.9, 11.6, "#8f4a36")
        for q in (-.3, .3):
            o.block(7.8, 8.0, d + q - .1, d + q + .1, 11.6, 11.85, "#5a4a44")
    # the side of Partyzantów
    o.box("front", 2.5, 1.5, 12.0, 0, .06, -.4, 2.6, "#8a7a6c")
    for k in range(34):                                                                  # fieldstones in the cellar wall
        t, y = 1.7 + (k * 37 % 100) / 100 * 9.9, .1 + (k * 53 % 100) / 100 * 2.1
        o.box("front", 2.5, t, t + .4 + .02 * (k % 9), .06, .09, y, y + .28, ("#a08a78", "#7a6a60", "#94806f")[k % 3])
    for t in (5.7, 7.8):
        leaf(o, "front", 2.44, t, 1.1, .2, 2.45, "#e9e7e0", W, steps=1)
    slab(o, 4.2, 9.4, 1.4, 2.5, 2.65, 3.0, "#6a4a40", axis="d", thick=.1)
    for t, w, low, high, frame, n in ((4.4, 1.3, 3.35, 4.75, W, 1), (9.2, 1.3, 3.35, 4.75, W, 1), (4.9, 1.2, 6.25, 7.55, dark, 2), (8.9, 1.2, 6.25, 7.55, dark, 2)):
        pane(o, "front", 2.42, t - w / 2, t + w / 2, low, high, frame, panes=n, transom=.5 if n == 2 else 0)
    # the side of Kasztanowa: attic window, the long balcony and the porch under it
    back = 15.6
    for y in (7.65, 4.6):
        a, b = edge(y)
        o.box("back", back, a + .1, b - .1, 0, .1, y, y + .2, dark)
    for k in range(26):                                                                  # upright boards under the attic window
        o.box("back", back, 4.4 + .19 * k, 4.56 + .19 * k, 0, .03, 7.85, 8.45, (light, amber)[k % 2])
    pane(o, "back", back, 5.75, 6.65, 8.45, 9.75, dark, panes=1)
    pane(o, "back", back, 6.7, 7.4, 7.9, 9.75, dark, panes=1)
    pane(o, "back", back, 7.45, 8.35, 8.45, 9.75, dark, panes=1)
    for t in (9.4, 5.4):
        pane(o, "back", back, t - 1.05, t + 1.05, 4.85, 6.95, dark, panes=4, transom=.66)
        for k in range(4):
            o.box("back", back, t - .98 + .5 * k, t - .55 + .5 * k, .07, .09, 5.75, 5.8, W)
            o.box("back", back, t - .98 + .5 * k, t - .55 + .5 * k, .07, .09, 5.3, 5.35, W)
    leaf(o, "back", back, 2.95, .8, 4.85, 6.8, "#4a3128", dark)
    o.box("back", back, 1.9, 11.7, 0, 1.75, 4.6, 4.8, "#5a4034")

    def planks(side, line, a, b, out, floor, color="#5d4234", n=4, high=1.05):
        for k in range(n):
            y = floor + .14 + (high - .14) * k / n
            o.box(side, line, a, b, out - .05, out, y, y + .13, (color, "#664a3a")[k % 2])
        m = max(1, round((b - a) / 1.9))
        for k in range(m + 1):
            t = a + (b - a) * k / m
            o.box(side, line, t - .05, t + .05, out - .14, out - .05, floor - .15, floor + high + .04, dark)
    planks("back", back, 1.9, 11.7, 1.75, 4.8)
    for t in (1.9, 11.65):
        for k in range(4):
            o.box("back", back, t, t + .05, 0, 1.7, 4.94 + .23 * k, 5.07 + .23 * k, "#5d4234")
    slab(o, .7, 13.0, back, 18.5, 4.5, 4.0, pale, axis="d", thick=.1)
    o.block(.7, 13.0, 18.35, 18.5, 3.85, 4.02, dark)
    for t in (1.0, 4.9, 8.8, 12.7):
        o.block(t - .08, t + .08, 18.1, 18.26, 2.0, 3.95, dark)
    for t, w in ((8.4, 1.9), (5.0, 1.9), (2.6, 1.1)):
        pane(o, "back", back, t - w / 2, t + w / 2, 2.15, 3.95, W, panes=2)
    leaf(o, "back", back, 10.9, 1.0, 2.1, 4.1, "#6a3c28", dark)
    stone, brick = "#8f857a", "#a5583f"
    o.block(-.4, 12.6, back, 18.6, -.5, 2.0, stone, "#a39a8e")                           # the terrace, and the garages cut into it
    o.block(-.4, 6.6, 18.6, 20.8, -.5, 1.85, brick, "#a39a8e")
    o.block(-.55, 6.75, 18.6, 21.0, 1.85, 2.05, "#c5beb2")
    for a, b in ((.25, 2.8), (3.5, 6.05)):
        o.box("back", 20.8, a, b, 0, .05, -.1, 1.72, "#8a4d27")
        for k in range(1, 9):
            o.box("back", 20.8, a + (b - a) * k / 9 - .012, a + (b - a) * k / 9 + .012, .05, .06, -.1, 1.72, "#6e3a1c")
    for t in (.0, 3.15, 6.3):
        o.box("back", 20.8, t - .16, t + .16, 0, .09, -.3, 1.85, "#c9c3b8" if t != 3.15 else brick)
    planks("back", 20.8, -.4, 6.6, 0.0, 2.05)
    planks("left", -.4, 15.8, 20.7, 0.0, 2.05)
    for t in (-.1, .75, 1.6, 4.0, 4.85, 5.7):
        cone(o, t, 20.1, .42, 2.05, 3.65, ("#4a6a38", "#547541")[round(t) % 2])
    bush(o, 2.4, 2.9, 19.0, 19.5, 2.05, 4.1, "#ddd6c8")                                  # the folded parasol
    for k in range(9):                                                                   # open steps up to the porch
        y = 2.0 - .22 * k
        o.block(10.9, 12.3, 18.6 + .29 * k, 18.95 + .29 * k, y - .07, y, "#5a4236")
    for t in (10.85, 12.3):
        for lift in (-.2, .55, .95):
            slab(o, t - .04, t + .04, 18.6, 21.3, 2.0 + lift, .05 + lift, "#4a362c", axis="d", thick=.1)
    greens = ("#4f7036", "#58793c", "#466530", "#5f8042")
    for k in range(8):
        bush(o, 6.7 + .5 * k, 7.7 + .5 * k, 19.2, 20.9, -.3, 2.2 + .12 * (k % 3), greens[k % 4])
    for k in range(22):                                                                  # creeper climbing to the balcony
        t, y = 9.9 + (k * 41 % 100) / 100 * 1.5, 1.2 + k * .155
        bush(o, t - .38, t + .38, 17.9, 18.65, y - .35, y + .35, (*greens, "#8a4a38")[k % 5])
    # the low wing towards the crossing
    for a, b, top in ((12.0, 19.0, 4.75), *((12.0, 18.6 - .7 * k, 4.95 + .075 * k) for k in range(9))):
        o.body(a, b, 5.8, 14.6, top, plinth_m=.6, color="#a4602f", pattern="timber")
    slab(o, 12.35, 19.55, 5.35, 15.05, 5.55, 4.8, pale)
    o.box("right", 19.0, 5.4, 15.0, .35, .55, 4.65, 4.9, dark)
    for side, line, a, b in (("front", 5.8, 12.6, 19.0), ("right", 19.0, 5.8, 14.6), ("back", 14.6, 12.6, 19.0)):
        o.box(side, line, a, b, 0, .05, 1.75, 1.9, dark)
        o.box(side, line, a, b, 0, .04, 4.4, 4.75, dark)
        n = round((b - a) / .2)
        for k in range(n):
            o.box(side, line, a + (b - a) * k / n, a + (b - a) * (k + .9) / n, 0, .03, .62, 1.75, (light, amber)[k % 2])
        o.box(side, line, a, b, 0, .06, -.4, .6, "#8f857a")
        for t in (a + .08, b - .08):
            o.box(side, line, t - .08, t + .08, 0, .07, .6, 4.7, dark)
    for d, w in ((7.4, 1.5), (10.3, 1.1), (12.9, 1.1)):
        pane(o, "right", 19.0, d - w / 2, d + w / 2, 2.1, 3.95, W, panes=2 if w > 1.2 else 1, casing=dark)
    for t in (14.6, 17.2):
        pane(o, "front", 5.8, t - .6, t + .6, 2.1, 3.9, W, panes=2, casing=dark)
    pane(o, "back", 14.6, 15.4, 16.8, 2.1, 3.9, W, panes=2, casing=dark)
    o.body(.1, 2.5, 5.8, 11.2, 4.45, plinth_m=.5, color=amber, pattern="timber")         # the flat-topped annex with a railing
    o.block(0, 2.5, 5.7, 11.3, 4.45, 4.6, "#5a4034")
    planks("left", .05, 5.8, 11.2, 0.0, 4.6)
    pane(o, "left", .1, 7.6, 9.4, 2.1, 3.7, W, panes=2, casing=dark)
    # garden
    for k in range(17):
        bush(o, 21.2, 22.7, -1 + k, .4 + k, -.3, 1.7 + .1 * (k % 3), greens[k % 4])
    for k in range(8):
        bush(o, 13.4 + k, 14.8 + k, 20.3, 21.7, -.3, 1.7 + .1 * (k % 3), greens[k % 4])
    for t, d, high, half in ((14.6, -1.6, 12.2, 2.1), (17.8, -.6, 11.0, 1.9), (20.0, 3.4, 11.8, 2.0), (-2.8, 3.4, 8.6, 1.7), (-2.4, -2.6, 7.4, 1.6)):
        o.j.blocks += spruce(t, d, high, half)
    for t in (3.2, 5.0, 8.6, 10.0):
        o.block(t - .3, t + .3, -6.8, -6.2, -.3, 1.75, "#b7ab9e" if t < 6 else "#8a6a5c", "#8f7f72")
    for a, b in ((3.5, 4.7), (5.3, 8.3), (8.9, 9.7), (-4, 2.9), (10.3, 20)):
        for y in (.3, 1.25):
            o.block(a, b, -6.53, -6.47, y, y + .05, "#3a3a3c")
        for k in range(int((b - a) / .18)):
            o.block(a + .18 * k, a + .18 * k + .03, -6.52, -6.48, .1, 1.45, "#3a3a3c")
    add(o, 247402152, "Drewniana willa pod łamanym dachem, ul. Partyzantów 2", [22.9888654, 53.8478967], [[1.5, 12, 2.5, 15.6], [12, 19, 5.8, 14.6], [.1, 1.5, 5.8, 11.2]], dict(wall=amber, roof=sheet, plinth="#8f857a"),
        "19 x 17.5 m over all; the break of the roof at 7.8 m and the ridge at 10.8 m, the low wing 4.8 to 5.7 m, the terrace at 2 m.",
        "a timber-clad villa on the corner of Kasztanowa: a broken grey sheet roof with long boarded dormers and an eyebrow window, a balcony with plank rails across the whole garden end, a porch and a terrace on top of two garages, and a low boarded wing towards the crossing. "
        "The end towards Partyzantów is darker, over a cellar of fieldstone. The south-east side was hardly seen and is drawn plainly.", "1980s by its shape.", base=0.0)

    # --- 34a, the Old House: one building of 17 metres that the map cuts into two
    moss, dado, plum, tile = "#5e7263", "#5a3a35", "#8a2f42", "#74786f"
    vine, long = ("#3f5f2c", "#4a6b32", "#567a38", "#62853f", "#38552a"), 17.15
    axes, door = (2.4, 6.0, 11.1, 14.7), 8.55

    def flowers(o, side, line, t, y):
        o.box(side, line, t - .5, t + .5, .06, .28, y - .24, y - .04, "#e9e5da")
        for k in range(7):
            o.box(side, line, t - .48 + .14 * k, t - .36 + .14 * k, .08 + .05 * (k % 2), .24, y - .06, y + .06 + .04 * (k % 3), ("#c2405a", "#e7d9dc", "#6b8a45", "#d86a7c")[k % 4])

    o = today._School(h)
    o.body(0, 8.9, 0, 10.1, 7.1, plinth_m=.4, color=moss, pattern="timber")
    o.roof("half_hip", "parallel", (0, long, 0, 10.1), 7.2, 10.35, .5, color=tile, gable="#4d3c36", pattern="timber", hip_from=.7, verge_m=.4)
    o.block(-.45, long + .45, -.48, -.4, 6.95, 7.2, "#4a3530")
    other = today._School(h)
    other.body(0, 8.3, 0, 10.05, 7.1, plinth_m=.4, color=moss, pattern="timber")
    for half, shift, a, b in ((o, 0, 0, 8.9), (other, 8.9, 0, 8.3)):
        for side, line, p, q in (("front", 0, a, b), ("back", 10.1 if half is o else 10.05, a, b), *((("left", 0, 0, 10.1),) if half is o else (("right", 8.3, 0, 10.05),))):
            n = round((q - p) / .16)
            half.box(side, line, p, q, 0, .03, .4, 1.15, dado)
            for k in range(n):                                                           # upright boards below the windows
                half.box(side, line, p + (q - p) * k / n, p + (q - p) * (k + .88) / n, .03, .045, .42, 1.13, "#663f3a")
            half.box(side, line, p, q, 0, .08, 1.13, 1.22, dado)
            half.box(side, line, p, q, 0, .05, 3.95, 4.1, dado)
        for t in axes:
            t -= shift
            if not a < t < b:
                continue
            for low, shutters in ((1.35, True), (4.65, False)):
                pane(half, "front", 0, t - .48, t + .48, low, low + 1.6, W, panes=2, transom=.62, casing=dado, out=.22)
                half.box("front", 0, t - .66, t + .66, 0, .26, low + 1.66, low + 1.78, dado)
                flowers(half, "front", -.12, t, low)
                if shutters:
                    for s in (-1, 1):
                        c = t + s * .86
                        half.box("front", 0, c - .24, c + .24, .1, .26, low - .02, low + 1.62, plum)
                        for y0, y1 in ((.08, .68), (.8, 1.5)):
                            half.box("front", 0, c - .17, c + .17, .26, .275, low + y0, low + y1, "#9c3a4e")
        many(half, "back", 10.1, (2.2, 6.2), .95, (1.35, 4.65), 1.5, panes=2)
    many(o, "left", 0, (2.6, 7.4), .95, (1.35, 4.65), 1.5, out=.2)
    many(o, "left", 0, (5.05,), 1.0, (7.7,), 1.1)
    many(other, "right", 8.3, (2.6, 7.4), .95, (1.35, 4.65), 1.5)
    many(other, "right", 8.3, (5.05,), 1.0, (7.7,), 1.1)
    pane(o, "front", 0, door - .42, door + .42, 4.65, 6.25, W, panes=2, transom=.62, casing=dado, out=.22)
    # the white door in its deep boarded porch, with a lantern
    o.box("front", 0, door - .75, door + .75, 0, .12, .1, 3.5, "#3a2622")
    o.box("front", 0, door - .55, door + .55, .12, .16, .3, 2.6, "#efede6")
    for c in (-.27, .27):
        for y0, y1 in ((.5, 1.05), (1.2, 1.75), (1.9, 2.45)):
            o.box("front", 0, door + c - .19, door + c + .19, .16, .175, y0, y1, "#dcd9d0")
    o.box("front", 0, door - .55, door + .55, .12, .16, 2.72, 3.2, "#6d7a80")
    for s in (-1, 1):
        for k in range(8):                                                               # cheeks that widen towards the top
            o.box("front", 0, door + s * .82 - .05, door + s * .82 + .05, 0, .35 + .1 * k, .3 + .4 * k, .7 + .4 * k, dado)
    slab(o, door - 1.15, door + 1.15, -1.4, 0, 3.35, 3.75, "#4a3530", axis="d", thick=.1)
    o.block(door - .03, door + .03, -.75, -.69, 3.0, 3.5, "#2f2a28")
    o.block(door - .16, door + .16, -.88, -.56, 2.75, 3.0, "#c79a4a")
    for k in range(2):
        o.block(door - .9, door + .9, -1.2 + .35 * k, 0, -.4, .14 * (k + 1), "#9a948a")
    stack(o, 13.1, 5.2, 9.6, 11.3, (.9, .6), "#9a4a36")
    for t in (3.6, 4.0, 7.6, 8.0):
        o.block(t - .06, t + .06, 4.6, 4.72, 9.8, 10.85, "#4f4f4e")
    o.body(6.5, 8.9, 10.1, 12.4, 3.5, plinth_m=.3, color=dado, pattern="timber")
    other.body(0, 1.6, 10.05, 12.4, 3.5, plinth_m=.3, color=dado, pattern="timber")
    slab(o, 6.3, 10.7, 10.1, 12.7, 3.95, 3.5, tile, axis="d", thick=.12)

    def free(t, y):
        """The creeper keeps clear of the windows, the shutters and the door."""
        if any(abs(t - a) < (1.22 if 1.1 < y < 3.1 else .72) and (1.0 < y < 3.15 or 4.3 < y < 6.4) for a in axes):
            return False
        return not (abs(t - door) < 1.2 and y < 4.0 or abs(t - door) < .7 and 4.3 < y < 6.4)

    for b in foliage([(0, long, .1, 6.85)], d=-.04, size=.5, colors=vine):
        t, y = (b["rect_m"][0] + b["rect_m"][1]) / 2, (b["from_m"] + b["to_m"]) / 2
        if free(t, y) and not (t > 13 and y < 3.6 and (t * 7 + y * 3) % 2 < 1):
            o.j.blocks.append(b)
    for b in foliage([(0, 10.1, .1, 6.9), (2.5, 7.6, 7.0, 8.2)], d=-.04, size=.55, colors=vine):      # the whole end towards number 36
        a, c, near, far = b["rect_m"]
        t, y = (a + c) / 2, (b["from_m"] + b["to_m"]) / 2
        if not any(abs(t - q) < .7 and low < y < low + 1.9 for q in (2.6, 7.4) for low in (1.2, 4.5)) and not (abs(t - 5.05) < .7 and y > 7.5):
            o.j.blocks.append(dict(b, rect_m=[near, far, a, c]))
    for k in range(int(21 / .17)):                                                       # the unpainted paling fence
        t = -2 + .17 * k
        if -1.2 < t < 0 or door - .6 < t < door + .6:
            continue
        o.block(t, t + .1, -2.72, -2.68, .05, 1.3 + .05 * (k % 3), ("#6d6456", "#776d5e", "#645b4e")[k % 3])
    for a, b in ((-2, -1.2), (0, door - .6), (door + .6, 19)):
        for y in (.35, 1.0):
            o.block(a, b, -2.68, -2.6, y, y + .09, "#5a5145")
    for t in (.8, 3.9, 12.8, 15.8):
        bush(o, t - .6, t + .6, -1.5, -.4, -.2, .9, "#5f7d40")
    name = "Stary Dom, ul. Partyzantów 34a"
    seen = ("a two-storey timber house of green weatherboards over a dado of upright brown boards, swallowed by creeper: white windows with boxes of flowers, plum-red shutters on the ground floor, a white door in a deep boarded porch under a lantern, "
            "a grey-green tiled roof with clipped ends and an unpainted paling fence. The map cuts it into two halves; the lettering of the guest house is left out. The western end and the back were not seen and are drawn plainly.")
    age = "before October 1944, when its long shadow shows on the aerial photographs; by its boards, casings and shutters probably older than 1939."
    add(o, 247404175, name, [22.9957433, 53.8467627], [[0, 8.9, 0, 10.1], [6.5, 8.9, 10.1, 12.4]], dict(wall=moss, roof=tile, plinth="#a09a8e"), "the eastern half, 8.9 x 10.1 m of a house 17.2 m long; 7.2 m to the eaves and 10.4 m to the ridge.", seen, age, base=0.0)
    add(other, 247404178, name, [22.9956225, 53.8467828], [[0, 8.3, 0, 10.05], [0, 1.6, 10.05, 12.4]], dict(wall=moss, roof=tile, plinth="#a09a8e"), "the western half, 8.3 x 10 m of a house 17.2 m long; the roof over both halves belongs to the eastern one.", seen, age, base=0.0)

    GUGIK = next(s for e in E for s in e["sources"] if "GUGiK" in s["name"])
    for e in E:
        e["sources"] = [GUGIK, VIEW] + ([PHOTO] if "34a" in e["name"] else [])
        e["params"] = mellow(e["params"])
    return E
