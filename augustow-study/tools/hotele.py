"""Hotels that the streets had left out: Amber Bay on the neck of land by lake Białe, Augustowia with its annexe at Przewięź, Karmel on the Netta and a guest house on Spacerowa.
Read off Street View, pictures on the map pages of the hotels and a satellite picture; sizes from the surface model."""
from baraki_most import LIC, OLD, URL, W, tools


def _seen(what, date):
    return {"name": f"{what} (looked at in a browser; visual reference only, not copied)", "url": URL, "license": LIC, "date": date}


BAY = _seen("Google Street View, ulica Wypoczynkowa, October 2023; panorama by a visitor of January 2021; satellite picture", "2023")
AUG = _seen("Panorama by a visitor, 2017, and pictures on the map page of the hotel at Przewięź, 2016 and 2023", "2023")
KAR = _seen("Panorama by a visitor from the boulevard on the Netta, October 2019, and a picture of April 2026 on the map page", "2026")
SPA = _seen("Google Street View, ulica Spacerowa, September 2017", "2017")


def dates():
    from market import dates as _dates
    return _dates({"229430031": (1975, 2000, "holiday centre by the lake, enlarged about 2000"), "364882089": (1995, 2008, "hotel under steep roofs of tile sheet"),
                   "364882088": (1998, 2010, "annexe of the hotel"), "247409681": (1968, 1985, "two-storey pavilion"), "247156426": (2000, 2015, "guest house of three storeys")})


def entries(h):
    import today
    from market import mellow
    k = tools(h, "Wypoczynkowa, Augustów")
    E, add, pane, leaf, stack, many, balcony, sheet = k.E, k.add, k.pane, k.leaf, k.stack, k.many, k.balcony, k.sheet
    slab, bush, hedge, fence, flight, upright, gable_boards = k.slab, k.bush, k.hedge, k.fence, k.flight, k.upright, k.gable_boards

    def shaped(o, shape, t, d, r, y0, y1, color, top=None):
        o.block(t - r, t + r, d - r, d + r, y0, y1, color, *([top] if top else []))
        o.j.blocks[-1]["shape"] = shape

    def verge(o, side, line, a, b, eave, top, tiles, board, out=.5, over=.35):
        """The roof carried out over a gable, and the boards at its edge."""
        m = (a + b) / 2
        low = eave - over * (top - eave) / (m - a)
        for p, q, y0, y1 in ((a - over, m, low, top), (m, b + over, top, low)):
            sheet(o, side, line, p, q, (y0 - .12, y0 + .04), (y1 - .12, y1 + .04), tiles, out, -.1)
            sheet(o, side, line, p, q, (y0 - .2, y0 + .06), (y1 - .2, y1 + .06), board, out + .05, out)

    def cross(o, side, a, b, d0, d1, eave, top, wall, tiles, board, over=.35, out=.5, **skin):
        """A gable standing out of a slope: walls from d0 to d1 and a roof across."""
        o.body(a, b, d0, d1, eave, color=wall, plinth_m=.0, **skin)
        o.roof("gable", "perpendicular", (a, b, d0, d1), eave, top, over, color=tiles, gable=skin.get("gable", wall))
        verge(o, side, d0 if side == "front" else d1, a, b, eave, top, tiles, board, out, over)

    def truss(o, side, line, a, b, eave, top, color, out=.42):
        """A king post with two struts under the verge."""
        m, y = (a + b) / 2, top - (top - eave) * .55
        o.box(side, line, m - .08, m + .08, out - .14, out, y - .7, top - .2, color)
        half = (b - a) / 2 * .55
        o.box(side, line, m - half, m + half, out - .12, out, y - .02, y + .14, color)
        for p, q, u, v in ((m - half * .75, m, y, y - .75), (m, m + half * .75, y - .75, y)):
            sheet(o, side, line, p, q, (u, u + .15), (v, v + .15), color, out, out - .12)

    # --- Amber Bay: cream walls and orange tiles, a turret under a cone, a white tower, a wing of crossed gables
    cream, tile, wine, wood, flat, plinth = "#efe5ca", "#c8623f", "#a24b57", "#5c3a2d", "#8c8882", "#b9a68c"
    o = today._School(h)
    skin = dict(color=cream, plinth_m=.5)
    o.body(.3, 54, 33, 50.4, 9.6, **skin)                                                  # the long house with rooms, a flat roof behind its slope
    o.block(.3, 54, 33, 50.4, 9.6, 10.2, "#77736d", flat)
    o.body(.8, 23, 29.6, 33.2, 4.1, **skin)
    bays = ((3.4, 10.4), (13.4, 17.6))
    for a, b in ((.3, 3.4), (10.4, 13.4), (17.6, 29.6)):
        slab(o, a, b, 28.9, 33.6, 4.6, 10.1, tile, thick=.16)
    for a, b in ((.8, 3.4), (10.4, 13.4), (17.6, 23)):                                      # the walls under the slope
        o.block(a, b, 30.1, 33.1, 4.1, 5.6, cream)
        o.block(a, b, 31.6, 33.1, 5.6, 7.3, cream)
    for a, b in bays:
        o.block(a, b, 31.6, 33.1, 4.1, 7.4, cream)
        slab(o, a, b, 31.2, 33.6, 7.4, 10.1, tile, thick=.16)
        n = max(1, round((b - a) / 3.5))
        w = (b - a) / n
        for m in range(n):
            for line, y in ((31.6, 4.15), (29.6, 1.15)):
                pane(o, "front", line, a + m * w + .35, a + (m + 1) * w - 1.3, y + .75, y + 2.1, W, panes=2)
                pane(o, "front", line, a + (m + 1) * w - 1.2, a + (m + 1) * w - .35, y, y + 2.1, W, panes=1)
            o.block(a + (m + 1) * w - .12, a + (m + 1) * w, 29.6, 31.7, 4.1, 6.4, cream)
        for d, y in ((29.5, 4.1), (28.3, 1.0)):
            o.block(a, b, d - .1, 31.6 if y > 2 else 29.7, y - .14, y + .04, "#cfc4ac")
            for m in range(4):
                o.block(a, b, d - .1, d - .04, y + .18 + .22 * m, y + .32 + .22 * m, "#a65c4c")
            for m in range(n + 1):
                t = a + (b - a - .1) * m / n
                o.block(t, t + .1, d - .12, d - .02, y - .9 if y < 2 else y, y + 1.08, "#7c4438")
    many(o, "front", 29.6, (2.1, 11.9, 19.2, 21.4), 1.5, (1.4,), 1.3)
    for t, d in ((8.2, 37), (17.2, 37.5), (25.4, 37)):                                    # tall white chimneys
        o.block(t - .45, t + .45, d - .35, d + .35, 9.9, 13.2, "#eeeae0", "#57534f")
    o.block(21.9, 22.2, 38.8, 39.1, 9.9, 14.8, "#4b4745")
    o.body(29.6, 34.6, 30.6, 37.4, 16.1, color="#f1ecdf", plinth_m=.5)                    # the white tower and its step
    o.body(34.6, 37.8, 31.4, 37.4, 12.8, color="#f1ecdf", plinth_m=.5)
    for r in ((29.4, 34.8, 30.4, 37.6, 16.1, 16.25), (34.6, 38.0, 31.2, 37.6, 12.8, 12.95)):
        o.block(*r, "#ddd6c6", flat)
    for a, b, lo, hi in ((31.2, 33.0, 13.3, 14.7), (31.4, 32.8, 8.6, 10.0), (31.4, 32.8, 5.4, 6.8)):
        pane(o, "front", 30.6, a, b, lo, hi, W, panes=2)
    o.shape("front", 30.6, [(31.2 + .9 + .9 * x, 14.7 + y) for x, y in ((-1, 0), (-.8, .42), (-.4, .68), (0, .78), (.4, .68), (.8, .42), (1, 0))], "#dfe5e7", out=.05, rows=6)
    o.shape("front", 30.6, [(32.1 + .76 * x, 14.7 + y) for x, y in ((-1, 0), (-.8, .34), (-.4, .55), (0, .64), (.4, .55), (.8, .34), (1, 0))], "#74858f", out=.07, rows=6)
    pane(o, "front", 31.4, 35.5, 36.9, 9.6, 11.2, W, panes=2)
    o.body(23.4, 49.3, 21.8, 33.1, 3.3, **skin)                                           # the ground floor with the entrance hall
    o.block(23.4, 49.3, 22.9, 31, 3.2, 4.2, cream, flat)
    slab(o, 22.9, 49.6, 21.2, 23.0, 2.95, 4.35, tile, thick=.14)
    many(o, "front", 21.8, (25.2, 38.2, 42.0, 46.0), 2.0, (1.0,), 1.5, panes=4, transom=.5)
    o.box("front", 21.8, 29.4, 34.6, 0, .05, .3, 2.9, "#6b4636")
    for t in range(4):
        pane(o, "front", 21.8, 29.6 + 1.25 * t, 30.7 + 1.25 * t, .4, 2.75, "#6b4636", panes=1)
    o.block(28.6, 35.4, 18.6, 21.8, 3.0, 3.2, wood, tile)                                  # a canopy over the doors
    for t in (28.9, 34.9):
        o.block(t, t + .2, 18.8, 19.0, -.2, 3.0, wood)
    for t in (40.6, 46.2):
        o.block(t - .75, t + .75, 18.9, 19.4, .42, .5, "#f3f1ea")
        for s in (-.7, .6):
            o.block(t + s, t + s + .1, 18.9, 19.4, -.1, .95, "#f3f1ea")
    slab(o, 37.8, 54.2, 30.0, 33.6, 5.9, 10.1, tile, thick=.16)
    o.block(37.8, 54, 31.0, 33.1, 3.7, 6.6, cream)
    many(o, "front", 31.0, (39.4, 43.6, 47.8), 2.2, (4.5,), .95, panes=4)
    for t in (41.1, 46.6):                                                                # two white boxes with windows in the slope
        o.block(t - 1.3, t + 1.3, 31.0, 34.2, 6.3, 9.75, "#f3efe4", "#d8d2c4")
        pane(o, "front", 31.0, t - .6, t + .6, 7.2, 8.9, W, panes=2)
    shaped(o, "column", 51.0, 26.9, 3.5, -.5, 4.75, cream)                                # the turret
    shaped(o, "column", 51.0, 26.9, 3.54, -.5, .45, plinth)
    shaped(o, "cone", 51.0, 26.9, 4.15, 4.7, 9.7, tile)
    shaped(o, "column", 51.0, 26.9, 4.1, 4.6, 4.75, wood)
    from math import cos, pi, sin
    for m in range(16):
        x, y = 51.0 + 3.62 * cos(pi * m / 8), 26.9 + 3.62 * sin(pi * m / 8)
        o.block(x - .07, x + .07, y - .07, y + .07, 3.75, 4.6, wood)
    for t in (49.3, 51.0, 52.7):
        e = 26.9 - (3.5 ** 2 - (t - 51.0) ** 2) ** .5
        pane(o, "front", e, t - .42, t + .42, 1.2, 2.8, W, panes=2, transom=.5)
        u, v = 4.15 * .72, 4.15 * .5                                                       # roof windows
        x = (t - 51.0) / 3.5
        o.block(51.0 + x * 3.4 - .34, 51.0 + x * 3.4 + .34, 26.9 - u * (1 - .35 * x * x) - .03, 26.9 - v * (1 - .5 * x * x), 6.0, 7.2, "#5d82ad")
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[51.0 + x * 3.2 - .36, 51.0 + x * 3.2 + .36, 6.02, 6.2], [51.0 + x * 2.3 - .3, 51.0 + x * 2.3 + .3, 7.1, 7.3]], caps=[True, True])
    many(o, "left", .3, (36, 40.5, 45), 1.4, (1.4, 4.6, 7.2), 1.4)
    many(o, "back", 50.4, tuple(3 + 4.2 * m for m in range(12)), 1.5, (1.2, 4.2, 7.1), 1.45)

    o.body(56.4, 81, 2.6, 28, 11.3, **skin)                                               # the wing of crossed gables
    o.roof("gable", "parallel", (56.4, 81, 2.6, 28), 11.3, 18.4, .5, color=tile, gable=cream)
    verge(o, "left", 56.4, 2.6, 28, 11.3, 18.4, tile, wood, .7, .5)
    truss(o, "left", 56.4, 11, 19.6, 14.5, 18.4, wood, .6)
    many(o, "left", 56.4, (9.5, 15.3, 21), 1.3, (9.0, 12.6), 1.6)
    o.body(54.1, 56.5, 4.2, 28, 5.6, **skin)                                              # the low roof that runs round its foot
    o.block(54.1, 56.5, 4.2, 28, 5.6, 8.6, tile)
    o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[3.9, 28, 5.4, 5.75], [3.9, 28, 5.4, 8.9]], caps=[True, True])
    many(o, "left", 54.1, (8, 13, 18), 1.6, (1.2,), 1.6)
    shaped(o, "column", 60.0, 5.6, 3.7, -.4, 11.6, cream)                                 # the round bay, wine-red above a skirt of tiles on struts
    shaped(o, "column", 60.0, 5.6, 3.76, 8.3, 11.9, wine)
    shaped(o, "cone", 60.0, 5.6, 4.9, 7.2, 12.0, tile)
    shaped(o, "cone", 60.0, 5.6, 4.35, 11.8, 14.6, tile)
    for m in range(9, 16):
        x, y = cos(pi * m / 12 + pi / 24 * 0 + pi / 12 * 3), sin(pi * m / 12 + pi / 12 * 3)
        if y < 0:
            p, q = sorted((5.6 + 3.7 * y, 5.6 + 4.7 * y))
            o.block(60.0 + 4.2 * x - .07, 60.0 + 4.2 * x + .07, p, q, 6.2, 7.25, wood)
            o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[60.0 + 4.2 * x - .07, 60.0 + 4.2 * x + .07, 7.0, 7.25], [60.0 + 4.2 * x - .07, 60.0 + 4.2 * x + .07, 5.9, 6.15]], caps=[True, True])
    for a, b, eave, top, deep in ((58.2, 61.8, 14.6, 16.9, 12.6), (65.4, 68.8, 13.8, 16.3, 11.5), (71.6, 78.8, 12.7, 17.1, 13.0)):
        line = 3.0 if a < 60 else 2.5
        cross(o, "front", a, b, line, deep, eave, top, cream, tile, wood, over=.4, out=.7)
        truss(o, "front", line, a, b, eave, top, wood, .62)
    pane(o, "front", 3.0, 59.2, 60.8, 12.75, 14.5, W, panes=2, transom=.5)
    pane(o, "front", 2.5, 66.4, 67.8, 12.0, 13.6, W, panes=2, transom=.5)
    o.box("front", 2.5, 73.7, 76.7, 0, .06, 4.0, 13.9, wine)
    for t in (73.4, 77.0):
        pane(o, "front", 2.4, t - .75, t + .75, 11.6, 13.2, W, panes=2, transom=.5)
    many(o, "front", 2.6, (64.9, 67.4, 70.1), 1.4, (4.4, 7.9), 1.6, transom=.5)
    many(o, "front", 2.5, (75.2,), 1.3, (4.6, 8.0), 1.6, transom=.5)
    many(o, "front", 2.6, (66.0, 70.0, 75.2, 79.2), 2.0, (1.0,), 1.7, panes=3)
    for t, d, y in ((63.4, 6.2, 18.1), (70.0, 8.0, 17.9)):                                  # broad chimneys of brick
        o.block(t - 1.0, t + 1.0, d - .5, d + .5, 12, y, "#a95640", "#5b4a44")
        o.block(t - 1.1, t + 1.1, d - .6, d + .6, y, y + .12, "#8d4634")
    for a, b in ((57.2, 61.6), (63.8, 68.2), (70.4, 74.8)):                               # three gables towards the lake
        cross(o, "back", a, b, 19, 28.1, 12.9, 16.1, cream, tile, wood, over=.4, out=.6)
        pane(o, "back", 28.1, (a + b) / 2 - .7, (a + b) / 2 + .7, 11.6, 13.4, W, panes=2, transom=.5)
    many(o, "back", 28, tuple(58.5 + 4 * m for m in range(6)), 1.4, (4.4, 7.9), 1.6)
    cross(o, "front", 80.4, 87.8, 1.4, 14, 11.9, 16.3, cream, tile, wood, over=.4, out=.6)  # the lower part on the right, its roof falling to the east
    truss(o, "front", 1.4, 80.4, 87.8, 11.9, 16.3, wood, .52)
    for t in (83.1, 85.1):
        pane(o, "front", 1.4, t - .6, t + .6, 10.4, 11.9, W, panes=2, transom=.5)
    many(o, "front", 1.4, (82.4, 85.6), 2.6, (4.4, 7.4), 1.6, panes=4, transom=.5)
    many(o, "front", 1.4, (82.4, 85.6), 2.0, (1.0,), 1.7, panes=3)
    o.body(80.9, 91.6, 6, 30.4, 9.1, **skin)
    o.block(80.9, 91.6, 6, 30.4, 9.1, 13.4, cream)
    o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[6, 30.4, 9.1, 13.3], [6, 30.4, 9.1, 9.15]], caps=[True, True])
    slab(o, 80.6, 92.1, 5.8, 30.7, 13.65, 9.0, tile, axis="t", thick=.16)
    many(o, "right", 91.6, (12, 16.5, 21, 25.5), 1.6, (1.2, 4.4, 7.0), 1.5)
    many(o, "back", 30.4, (83, 87.5), 1.6, (1.2, 4.4, 7.0), 1.5)
    shaped(o, "column", 89.4, 4.6, 3.0, -.4, 8.9, cream)
    shaped(o, "cone", 89.4, 4.6, 3.6, 8.8, 12.4, tile)
    for y in (1.2, 4.4, 7.0):
        pane(o, "front", 1.64, 88.9, 89.9, y, y + 1.4, W, panes=2, transom=.5)
    shaped(o, "column", 86.6, -2.6, 2.6, -.4, .9, "#e9e4d6", "#b7ab97")                   # a round terrace
    o.body(54, 60.4, 31, 49.5, 10.0, **skin)                                              # the link and the block behind, under low gables of tiles
    o.block(54, 60.4, 31, 49.5, 10.0, 10.5, "#77736d", flat)
    o.body(60.4, 73.4, 28, 31, 6.6, **skin)
    o.block(60.4, 73.4, 28, 31, 6.6, 6.95, "#77736d", flat)
    o.body(60.4, 73.4, 41.5, 58.6, 7.6, **skin)
    o.roof("gable", "perpendicular", (60.4, 73.4, 41.5, 58.6), 7.6, 11.3, .45, color=tile, gable=cream)
    verge(o, "front", 41.5, 60.4, 73.4, 7.6, 11.3, tile, wood, .5, .45)
    verge(o, "back", 58.6, 60.4, 73.4, 7.6, 11.3, tile, wood, .5, .45)
    o.body(54.6, 60.5, 49.3, 57.8, 6.2, **skin)
    slab(o, 54.1, 60.5, 49.2, 58.2, 5.9, 8.8, tile, axis="t", thick=.16)
    for side, line, places in (("front", 41.5, (64, 70)), ("back", 58.6, (62.5, 67, 71.5)), ("right", 73.4, (45, 50, 55))):
        many(o, side, line, places, 1.5, (1.2, 4.3), 1.5)
    stone = ("#8d857b", "#a2856c", "#7b766f", "#957a66")
    for m in range(26):                                                                   # the fieldstone wall with a timber rail along the drive
        o.block(51.4, 52.0, -24 + .9 * m, -24 + .9 * (m + .97), -.5, .55 + .06 * (m * 7 % 4), stone[m * 5 % 4])
    for m in range(9):
        d = -24 + 2.9 * m
        o.block(51.6, 51.8, d, d + .18, .5, 1.75, "#4d3229")
        if m < 8:
            for y0, y1 in ((.75, 1.5), (1.5, .75)):
                o.block(51.66, 51.74, d + .18, d + 2.9, .7, 1.65, "#553a2f")
                o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[51.66, 51.74, y0, y0 + .13], [51.66, 51.74, y1, y1 + .13]], caps=[True, True])
    o.block(51.55, 51.85, -24, -.6, 1.65, 1.78, "#4d3229")
    from swierkowa import thujas
    o.j.blocks += thujas((49.4,), 20.0, 2.6) + thujas((49.8,), 17.4, 3.0) + thujas((50.0, 47.6), 12.6, 3.4)
    for t, d, r in ((54.5, -1.2, .9), (56.2, -2.0, .7), (2, 26, 1.0), (6, 25.8, .9), (10, 26, 1.0), (14, 25.8, .9), (18, 26, 1.0)):
        bush(o, t, d, r, 1.2 + r * .5)
    add(o, 229430031, "Hotel nad jeziorem Białym, ul. Turystyczna 81", [23.0355419, 53.8576669], [list(b["rect_m"]) for b in o.bodies], dict(wall=cream, roof=tile, plinth=plinth),
        "92 x 59 m; the long house 10.2 m, its tower 16.1 m, ridge of the east wing 18.4 m",
        "cream walls and orange tiles: a long house whose balconies are cut out of the slope of the roof, a white tower, a turret under a cone, and a wing of crossed gables with timber trusses, broad brick chimneys and a round bay painted wine-red. "
        "The sides towards the lake and the forest are known from the satellite picture only, their windows are drawn plainly.", "by its shape, see the date.", base=.0)
    E[-1]["_seen"] = BAY

    # --- Augustowia at Przewięź: cream walls, peach gables, green tile sheet
    cream, peach, green, red, honey = "#f1e8c6", "#c98a63", "#62716a", "#7d3f3b", "#b98655"
    board = "#4a5a54"
    o = today._School(h)
    skin = dict(color=cream, plinth_m=1.0)

    def small(o, side, t, line, y, deep, wall=honey):
        """A little timber dormer."""
        lo, hi = (line, line + deep) if side == "front" else (line - deep, line)
        cross(o, side, t - 1.1, t + 1.1, lo, hi, y + 1.5, y + 2.6, wall, green, board, over=.3, out=.3)
        pane(o, side, line, t - .55, t + .55, y + .55, y + 1.45, "#8a5a38", panes=2)

    o.body(0, 26.1, 21, 33.6, 6.9, **skin)                                                # the long house on the garden
    o.roof("gable", "parallel", (0, 26.1, 21, 33.6), 6.9, 13.0, .5, color=green, gable=peach)
    for side, line in (("left", 0), ("right", 26.1)):
        verge(o, side, line, 21, 33.6, 6.9, 13.0, green, board, .7, .5)
        o.box(side, line, 21, 33.6, 0, .05, -.3, 1.2, red)
        for d, y in ((24, 1.9), (27.3, 1.9), (30.6, 1.9), (24, 4.6), (27.3, 4.6), (30.6, 4.6), (26, 7.6), (28.8, 7.6)):
            pane(o, side, line, d - .42, d + .42, y, y + 1.35, honey, panes=1, casing=peach)
        pane(o, side, line, 26.95, 27.65, 10.4, 11.3, honey, panes=1, casing=peach)
    for t in (9.3, 17.4):                                                                 # two broad peach gables with balconies
        cross(o, "back", t - 2.5, t + 2.5, 27.5, 33.7, 8.9, 11.9, cream, green, board, over=.5, out=1.1, gable=peach)
        pane(o, "back", 33.7, t - .5, t + .5, 9.5, 10.5, honey, panes=2)
        o.box("back", 33.7, t - 2.5, t + 2.5, 0, .04, 6.2, 8.9, cream)
        for s in (-1.15, 1.15):
            pane(o, "back", 33.74, t + s - .75, t + s + .75, 6.35, 8.5, honey, panes=2)
        o.box("back", 33.6, t - 2.7, t + 2.7, 0, 1.2, 6.0, 6.2, "#d8cfb4")
        o.rail("back", 33.6, t - 2.7, t + 2.7, 1.15, 6.2, "#b9aa86", high=1.0, step=.5)
    for t in (3.0, 23.4):
        small(o, "back", t, 32.2, 8.0, 3.4)
    for y in (3.3,):
        o.box("back", 33.6, .6, 25.5, 0, 1.1, y - .2, y, "#d8cfb4")
        o.rail("back", 33.6, .6, 25.5, 1.05, y, "#b9aa86", high=1.0, step=.6)
        for m in range(8):
            t = 2.2 + 3.1 * m
            pane(o, "back", 33.6, t - .95, t - .05, y, y + 2.2, honey, panes=1)
            pane(o, "back", 33.6, t + .05, t + 1.0, y + .8, y + 2.2, honey, panes=1)
    o.box("back", 33.6, 0, 26.1, 0, .05, -.3, 2.9, red)
    for m in range(8):
        pane(o, "back", 33.65, 1.4 + 3.1 * m, 2.9 + 3.1 * m, .5, 2.5, honey, panes=2)
    for t in (5.4,):                                                                      # towards the yard
        cross(o, "front", t - 1.7, t + 1.7, 20.9, 25.5, 8.2, 10.1, cream, green, board, over=.35, out=.5, gable=peach)
        pane(o, "front", 20.9, t - .8, t + .8, 6.3, 7.8, honey, panes=2, casing=peach)
    for t in (2.0, 24.3):
        small(o, "front", t, 22.4, 8.0, 3.2)
    for t in (1.6, 2.9, 22.6, 24.6):
        for y in (1.9, 4.5):
            pane(o, "front", 21, t - .5, t + .5, y, y + 1.3, honey, panes=1, casing=peach)

    o.body(4.3, 19.95, 1.2, 12.7, 6.1, **skin)                                            # the front house, its broad gable to the yard
    o.roof("gable", "parallel", (4.3, 19.95, 1.2, 12.7), 6.1, 11.5, .5, color=green, gable=red.replace("7d3f3b", "a8573f"))
    brick_red = "#a8573f"
    for side, line in (("left", 4.3), ("right", 19.95)):
        verge(o, side, line, 1.2, 12.7, 6.1, 11.5, green, board, .8, .5)
        for d, y, w in ((3.6, 5.2, 1.5), (7.2, 5.0, 1.1), (10.4, 4.7, 1.1)):
            pane(o, side, line, d - w / 2, d + w / 2, y - .4, y + 1.3, honey, panes=2 if w > 1.2 else 1, casing=peach)
        pane(o, side, line, 6.6, 7.4, 8.1, 9.4, W, panes=1, casing=peach)
        pane(o, side, line, 3.0, 4.1, 1.6, 3.4, honey, panes=1, casing=peach)
        pane(o, side, line, 10.0, 11.0, 1.6, 3.4, honey, panes=1, casing=peach)
        for d in (1.2, 12.7 - .35):
            o.box(side, line, d, d + .35, 0, .05, 0, 6.0, peach)
    leaf(o, "right", 19.95, 6.3, 1.2, .5, 2.7, honey, honey)                               # the porch at the gable
    o.body(19.9, 21.7, 5.4, 8.4, .5, color="#a09a90", plinth_m=.1)
    for d in (5.5, 8.2):
        o.block(21.4, 21.6, d - .1, d + .1, .5, 3.0, "#6a4a36")
    o.block(19.9, 22.0, 5.0, 8.8, 2.9, 4.8, green)
    o.j.blocks[-1].update(shape="gable", axis="t")
    sheet(o, "right", 21.95, 5.3, 6.9, (3.0, 3.1), (3.1, 4.5), "#8b5f42", .05)
    sheet(o, "right", 21.95, 6.9, 8.5, (3.1, 4.5), (3.0, 3.1), "#8b5f42", .05)
    cross(o, "front", 10.1, 14.9, 0, 7, 8.0, 10.5, cream, green, board, over=.6, out=.6, gable=peach)  # the cross gable with a balcony
    o.box("front", 0, 10.1, 14.9, 0, .03, -.2, 5.6, cream)
    for y in (3.3, 5.9):
        o.block(9.9, 15.1, -1.1, 0, y - .2, y, "#d8cfb4")
        o.rail("front", 0, 9.9, 15.1, 1.05, y, "#8f8670", high=1.0, step=.4)
        pane(o, "front", 0, 11.0, 12.4, y + .05, y + 2.2, honey, panes=2)
        pane(o, "front", 0, 12.7, 14.0, y + .8, y + 2.2, honey, panes=2)
    for a in (10.7, 13.0):
        pane(o, "front", 0, a, a + 1.3, 1.2, 2.8, honey, panes=2)
    for t in (7.2, 17.6):
        small(o, "front", t, 2.2, 7.4, 3.8)
        for y in (1.5, 4.0):
            pane(o, "front", 1.2, t - .7, t + .7, y, y + 1.45, honey, panes=2, casing=peach)
    o.body(7.6, 17.6, 12.6, 21.1, 6.4, **skin)                                            # the neck between the two
    o.roof("gable", "perpendicular", (7.6, 17.6, 7, 27), 6.5, 10.5, .3, color=green, gable=cream)
    o.body(4.3, 7.7, 12.6, 21.1, 4.2, **skin)
    slab(o, 4.0, 8.2, 12.4, 21.2, 4.5, 5.8, green, axis="t", thick=.14)
    pane(o, "right", 17.6, 14.0, 15.2, 2.0, 3.6, honey, panes=2, casing=peach)
    pane(o, "right", 17.6, 17.2, 18.4, 2.0, 3.6, honey, panes=2, casing=peach)
    pane(o, "right", 17.6, 14.0, 15.2, 4.6, 5.9, honey, panes=2, casing=peach)
    for t, d, y in ((13.2, 6.0, 12.7), (4.6, 25.5, 13.6), (8, 28.5, 13.9), (14.5, 28.5, 13.9), (21.5, 25.6, 13.7), (9.2, 16.6, 10.2)):
        stack(o, t, d, 9, y, (1.0, .65), "#b25a43")
    for t, d, r in ((24.2, 5, 1.2), (24.6, 8, 1.1), (23.6, 11, 1.0), (26.4, 6.4, 1.2), (26.2, 9.6, 1.1), (28.5, 24, .8), (28.5, 26.5, .8), (28.5, 29, .8), (3, 36.5, 1.0), (7, 37, 1.2), (20, 36.8, 1.1)):
        bush(o, t, d, r, r * 1.7)
    for d in (3.2, 4.8, 9.6, 11.2, 12.4):
        o.block(20.5, 21.3, d - .4, d + .4, -.1, 3.4, "#36543a")
        o.j.blocks[-1]["shape"] = "cone"
    add(o, 364882089, "Hotel pod stromymi dachami, Przewięź 23", [23.0947144, 53.8676909], [list(b["rect_m"]) for b in o.bodies], dict(wall=cream, roof=green, plinth=red),
        "26.1 x 33.6 m, ridges 13.0 and 11.5 m", "cream walls on a wine-red foot, windows in honey-coloured timber with peach surrounds, steep roofs of dark green tile sheet with peach gables, little timber dormers and balconies towards the garden", "by its shape, see the date.", base=.0)
    E[-1]["_seen"] = AUG

    o = today._School(h)
    o.body(0, 7.3, 0, 32, 6.3, color=cream, plinth_m=.2)
    o.roof("gable", "perpendicular", (0, 7.3, 0, 32), 6.3, 9.1, .45, color=green, gable=brick_red)
    for side, line in (("front", 0), ("back", 32)):
        verge(o, side, line, 0, 7.3, 6.3, 9.1, green, board, .7, .45)
        o.box(side, line, 0, 7.3, 0, .05, -.3, 1.9, red)
    o.box("left", 0, 0, 32, 0, .05, -.3, 1.9, red)
    o.box("right", 7.3, 0, 32, 0, .05, -.3, 1.9, red)
    for d in (7, 14.4, 21, 29):                                                           # dormers in a row over the yard
        o.body(-.02, 3.4, d - 1.2, d + 1.2, 7.4, color=brick_red, plinth_m=0)
        o.roof("gable", "parallel", (-.02, 3.4, d - 1.2, d + 1.2), 7.4, 8.8, .3, color=green, gable=brick_red)
        verge(o, "left", -.02, d - 1.2, d + 1.2, 7.4, 8.8, green, board, .4, .3)
        pane(o, "left", -.02, d - .55, d + .55, 5.6, 7.2, honey, panes=2, casing=peach)
        stack(o, 5.2, d + 2.4, 7.5, 9.9, (.8, .6), "#b25a43")
    for m in range(9):
        d = 2.4 + 3.4 * m
        pane(o, "left", 0, d - .4, d + .4, 2.9, 4.6, honey, panes=1, casing=peach)
        pane(o, "left", .05 * -1, d - .4, d + .4, .4, 1.5, honey, panes=1)
        pane(o, "right", 7.3, d - .5, d + .5, 3.0, 4.5, honey, panes=2, casing=peach)
    leaf(o, "front", 0, 5.6, 1.0, 2.6, 4.7, "#6a4a36", "#6a4a36")
    o.block(5.2, 8.6, -1.5, 0, 2.4, 2.6, "#8b8177")
    for m in range(8):
        o.block(5.2 - .35 * (m + 1), 5.2 - .35 * m, -1.4, 0, -.3, 2.6 - .32 * (m + 1), "#a3907c")
    o.rail("front", 0, 5.2, 8.6, 1.45, 2.6, "#5c4a3c", high=1.0, step=.4)
    o.block(4.9, 8.4, -1.5, 0, 5.4, 5.6, "#5c4a3c")
    for y in (3.0, 5.9):                                                                  # the balconies on the far gable
        o.box("back", 32, .6, 6.7, 0, 1.3, y - .2, y, "#8b8177")
        o.rail("back", 32, .6, 6.7, 1.25, y, "#7a6a50", high=1.0, step=.4)
        for t in (2.0, 5.3):
            pane(o, "back", 32, t - .7, t + .7, y, y + 2.1, honey, panes=2)
    add(o, 364882088, "Długi pawilon hotelu, Przewięź 23", [23.0945517, 53.8679025], [[0, 7.3, 0, 32]], dict(wall=cream, roof=green, plinth=red), "7.3 x 32 m, eaves 6.3, ridge 9.1 m",
        "the annexe across the yard: cream walls on a wine-red foot, a row of red dormers and an outside stair at the near gable. The side towards the trees was not seen.", "by its shape, see the date.", base=.0)
    E[-1]["_seen"] = AUG

    # --- Karmel on the Netta, seen from the boulevard, with its walrus
    cream, brown, dark, frame = "#eee3c4", "#5b3d33", "#3c2c27", "#4b332b"
    o = today._School(h)
    skin = dict(color=cream, plinth_m=.3)
    o.body(0, 50.1, 5.1, 19.1, 6.7, **skin)
    o.body(0, 7, 0, 5.2, 6.75, **skin)
    o.body(38.6, 50.1, 0, 5.2, 7.0, **skin)
    o.body(6.9, 38.7, 0, 5.2, 3.5, color=brown, plinth_m=.3)
    for r in ((-.1, 50.2, 5.0, 19.2, 6.7, 6.85), (-.1, 7.1, -.1, 5.2, 6.75, 6.9), (38.5, 50.2, -.1, 5.2, 7.0, 7.15), (6.9, 38.7, -.12, 5.2, 3.5, 3.65)):
        o.block(*r, dark, "#85817b")
    for side, line, a, b in (("front", 0, 6.9, 38.7),):
        for m in range(13):
            o.box(side, line, a, b, 0, .03 + .012 * (m % 2), .4 + .24 * m, .61 + .24 * m, ("#654539", "#5b3d33", "#533730")[m % 3])
    for t, w in ((9.6, 3.4), (13.4, 3.4), (17.0, 2.8)):                                    # the dining room behind white curtains
        pane(o, "front", 0, t - w / 2, t + w / 2, .7, 2.8, frame, panes=4)
        for s in (-.38, 0, .38):
            o.box("front", 0, t + s * w - .22, t + s * w + .22, .05, .07, 1.0, 2.7, "#ece8e0")
    leaf(o, "front", 0, 19.6, 1.8, .3, 2.6, frame, "#6f5a50")
    sheet(o, "front", 0, 18.9, 20.5, (2.75, 2.95), (3.3, 3.5), "#e8e4da", .9)
    sheet(o, "front", 0, 20.5, 22.1, (3.3, 3.5), (2.75, 2.95), "#e8e4da", .9)
    for t, w in ((25.0, 3.0), (29.0, 3.0), (33.0, 2.6), (36.6, 1.8)):
        pane(o, "front", 0, t - w / 2, t + w / 2, .8, 2.7, frame, panes=3)
        o.box("front", 0, t - w / 2 + .1, t - w / 2 + .6, .05, .07, .85, 2.65, "#e8e4da")
    wood = "#4a342c"                                                                      # the roofed terrace over the dining room
    o.block(6.9, 18.8, .1, 5.1, 6.0, 6.2, wood, "#57504b")
    for t in (7.1, 9.95, 12.8, 15.65, 18.5):
        o.block(t, t + .16, .2, .36, 3.6, 6.0, wood)
    for y in (3.95, 4.25, 4.55):
        o.block(7.1, 18.6, .22, .28, y, y + .12, wood)
    for m in range(12):                                                                   # the upper storey set back
        t = 8.4 + 2.55 * m
        pane(o, "front", 5.1, t - .75, t + .75, 4.55, 5.75, frame, panes=2)
    o.box("front", 5.1, 18.8, 38.6, 0, .04, 5.95, 6.1, brown)
    for t in (2.0, 5.0):
        for y in (.9, 4.2):
            pane(o, "front", 0, t - 1.0, t + 1.0, y, y + 1.7, frame, panes=2)
    for c in (40.9, 44.4, 47.9):                                                          # three pairs of windows upstairs, two wide ones below
        o.box("front", 0, c - .14, c + .14, 0, .05, 4.15, 6.05, brown)
        for s in (-.75, .75):
            pane(o, "front", 0, c + s - .58, c + s + .58, 4.3, 5.9, frame, panes=2, transom=.7)
    for y in (3.15, 3.5):
        o.box("front", 0, 38.9, 49.8, 0, .03, y, y + .16, "#a88a6c")
    for t in (41.6, 47.4):
        pane(o, "front", 0, t - 1.35, t + 1.35, .35, 2.7, frame, panes=3, transom=.68)
    many(o, "right", 50.1, (3, 7, 11, 15.5), 1.5, (1.0, 4.2), 1.5)
    many(o, "left", 0, (3, 7, 11, 15.5), 1.5, (1.0, 4.2), 1.5)
    many(o, "back", 19.1, tuple(3 + 4 * m for m in range(12)), 1.5, (1.0, 4.2), 1.5)
    o.block(38.0, 38.3, -.5, -.2, 0, 6.2, "#33302f")                                      # a flue of sheet
    for t in (9.2, 13.2, 23.4, 27.2):                                                      # furled umbrellas
        o.block(t - .05, t + .05, -4.05, -3.95, 0, 1.3, "#8c8781")
        o.block(t - .28, t + .28, -4.28, -3.72, 1.1, 3.3, "#eceae4")
        o.j.blocks[-1]["shape"] = "cone"
    for t in (8, 11, 14, 17):
        o.block(t - .9, t + .9, -3.2, -2.5, .68, .76, "#8a5a3a")
        for d in (-3.7, -2.2):
            o.block(t - .9, t + .9, d, d + .3, .4, .46, "#8a5a3a")
        for s in (-.7, .6):
            o.block(t + s, t + s + .1, -3.6, -2.0, 0, .68, "#2e2b2a")
    stone = ("#9b958b", "#8a847b", "#a7a096")                                             # the walrus on its plinth of stone
    for m in range(5):
        o.block(34.2 + .62 * m, 34.2 + .62 * (m + .97), -4.6, -3.2, -.3, 1.05, stone[m % 3])
    o.block(34.0, 37.5, -4.75, -3.05, 1.05, 1.2, "#b1aa9e")
    hide, hide2, ivory = "#4b4f54", "#565a60", "#f0eadb"
    for t, d, r, y0, y1, c in ((36.5, -3.9, .55, 1.15, 1.95, hide), (35.9, -3.9, .66, 1.15, 2.2, hide), (35.2, -3.95, .66, 1.2, 2.55, hide2), (34.75, -4.05, .5, 1.75, 2.85, hide2), (34.5, -4.35, .3, 1.95, 2.45, "#63676c"),
                               (35.3, -4.6, .3, 1.15, 1.4, hide), (35.4, -3.3, .3, 1.15, 1.4, hide), (37.1, -3.9, .3, 1.15, 1.45, hide)):
        bush(o, t, d, r, y1, c, y0)
    for s in (-.13, .13):
        o.block(34.5 + s - .04, 34.5 + s + .04, -4.68, -4.58, 1.45, 2.1, ivory)
        o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[-4.68, -4.58, 1.45, 2.1], [-4.68, -4.58, 1.45, 2.1]], caps=[True, True])
    for s in (-.2, .2):
        o.block(34.6 + s - .04, 34.6 + s + .04, -4.56, -4.5, 2.5, 2.58, "#111111")
    from swierkowa import thujas
    o.j.blocks += thujas((24.0, 26.4, 30.6, 33.0, 38.6, 40.0), -1.4, 1.9)
    fence(o, -2, 52, -10.5, "#2d2a29", "pales", 1.5, (15.5, 19.5), "#9a5a48", "#2d2a29")
    add(o, 247409681, "Pawilon nad Nettą z pomnikiem morsa, ul. Zarzecze 5", [22.984046, 53.8495447], [list(b["rect_m"]) for b in o.bodies], dict(wall=cream, roof="#85817b", plinth="#8f877b"),
        "50.1 x 19.1 m, 6.7-7.0 m; the dining room 3.5 m", "cream walls and dark brown frames; between two wings a low front boarded in brown, a roofed terrace over the dining room, and before the house a walrus of dark stone on a plinth. The end walls and the side towards Zarzecze were not seen.", "by its shape, see the date.", base=.0)
    E[-1]["_seen"] = KAR

    # --- Spacerowa 4: three storeys between two stacks of balconies, behind a wall with a tiled coping
    pale, steel, sheet_ = "#dddcd6", "#a9adb0", "#4a4c50"
    o = today._School(h)
    skin = dict(color=pale, plinth_m=.4)
    o.body(3.3, 9.7, 1.3, 15.2, 9.7, **skin)
    o.body(3.3, 8.5, 0, 1.4, 9.7, **skin)
    o.roof("gable", "perpendicular", (3.3, 9.7, 0, 15.2), 9.6, 11.2, .3, color=sheet_, gable=pale)
    verge(o, "front", 0, 3.3, 9.7, 9.6, 11.2, sheet_, "#33353a", .35, .3)
    o.body(0, 3.4, 2.2, 12.6, 10.0, **skin)
    o.roof("gable", "perpendicular", (0, 3.4, 2.2, 12.6), 10.1, 11.2, .25, color=sheet_, gable=pale)
    verge(o, "front", 2.2, 0, 3.4, 10.1, 11.2, sheet_, "#33353a", .3, .25)
    for t in (3.3, 8.35):
        o.box("front", 0, t, t + .12, 0, .12, 0, 9.5, "#4a4e54")
    for y in (2.0, 5.0, 8.3):
        pane(o, "front", 0, 4.2, 5.4, y, y + .65, "#8a8f94", panes=2)
    for y in (3.5, 6.6):
        pane(o, "front", 0, 6.4, 7.5, y, y + 1.6, "#f0efeb", panes=1)
    leaf(o, "front", 0, 6.2, 1.1, .4, 2.5, "#5a4a42", "#5a4a42")
    o.block(5.6, 8.4, -1.5, 0, 2.7, 3.8, sheet_)
    o.j.blocks[-1].update(shape="gable", axis="d")
    for t in (5.8, 8.1):
        o.block(t, t + .12, -1.4, -1.28, 0, 2.75, "#5a4a42")
    for a, b, line, out in ((.2, 3.2, 2.2, 1.9), (8.6, 10.3, 1.3, 1.2)):                  # balconies in steel with glass roofs
        for y in (3.2, 6.3):
            o.box("front", line, a, b, 0, out, y - .2, y, "#55585c")
            for m in range(5):
                o.box("front", line, a, b, out - .05, out, y + .2 + .19 * m, y + .24 + .19 * m, steel)
            for t in (a, (a + b) / 2, b - .06):
                o.box("front", line, t, t + .06, out - .06, out, y, y + 1.1, steel)
            pane(o, "front", line, a + .4, min(b, 9.7) - .25, y, y + 2.15, W, panes=2 if b < 4 else 1)
        o.box("front", line, a - .05, b + .05, 0, out + .1, 9.1, 9.2, "#8fa3ad")
        for t in (a, b - .08):
            o.box("front", line, t, t + .08, out - .08, out, 6.3, 9.1, "#3d4045")
    pane(o, "front", 2.2, .8, 2.4, 1.0, 2.4, W, panes=2)
    many(o, "left", 0, (4.6, 7.4, 10.2), 1.2, (1.2, 4.2, 7.2), 1.4)
    many(o, "right", 9.7, (4, 8, 12), 1.2, (1.2, 4.2, 7.2), 1.4)
    o.body(5.2, 9.0, 15.1, 18, 4.5, **skin)
    o.block(5.1, 9.1, 15.1, 18.1, 4.5, 4.65, sheet_)
    many(o, "back", 15.2, (4.6, 7.8), 1.2, (5.2, 7.6), 1.3)
    rough, cope = "#b9b1a8", "#a0583f"                                                    # the garden wall
    for a, b in ((.8, 6.0), (7.3, 16)):
        o.block(a, b, -5.2, -4.9, -.4, 2.3, rough)
        for m in range(round((b - a) / .24)):
            o.block(a + .24 * m, a + .24 * m + .2, -5.35, -4.75, 2.3, 2.42 + .02 * (m % 2), cope)
    for t in (3.4, 5.9, 7.3, 12.2):
        o.block(t - .25, t + .25, -5.35, -4.75, -.4, 2.65, rough, cope)
    o.block(5.9, 7.4, -5.35, -4.75, 2.45, 2.9, rough, cope)
    leaf(o, "front", -5.0, 6.1, 1.1, 0, 2.35, "#7a3a2c", "#7a3a2c")
    o.body(-4.2, .8, -5.2, -1.0, 2.3, color="#a59d94", plinth_m=.2)
    slab(o, -4.6, 1.1, -5.8, -.8, 2.35, 2.95, "#4a4e54")
    leaf(o, "front", -5.2, -3.3, 3.2, 0, 2.15, "#5c3a2e", "#5c3a2e")
    for m in range(16):
        o.block(1.1 + .14 * m, 1.1 + .14 * m + .1, -5.24, -5.2, .1, 1.5, "#463029")
    o.j.blocks += thujas((9.6,), -3.0, 5.0) + thujas((4.6, 9.0), -5.9, 1.5)
    for m in range(5):
        bush(o, 10.4 + 1.0 * m, -5.9, .4, .8)
    add(o, 247156426, "Pensjonat, ul. Spacerowa 4", [22.971665, 53.8542794], [list(b["rect_m"]) for b in o.bodies if b["rect_m"][0] >= 0 and b["rect_m"][2] >= 0], dict(wall=pale, roof=sheet_, plinth="#b5b0a8"),
        "9.7 x 20.2 m, ridges 11.2 m", "a narrow pale house of three storeys with balconies in steel under glass on both sides of its gable, behind a rough-cast wall with tiles on top, an arched gate and a garage", "by its shape, see the date.", base=.0)
    E[-1]["_seen"] = SPA
    GUGIK = next(s for e in E for s in e["sources"] if "GUGiK" in s["name"])
    for e in E:
        e["sources"] = [GUGIK, e.pop("_seen")]
        e["params"] = mellow(e["params"])
    return E
