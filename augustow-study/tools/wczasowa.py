"""Hotels and apartment houses in the pines by lake Necko (Laguna, the BPIS holiday centre, the houses at Nadrzeczna 147) and the new blocks at ulica Wypoczynkowa.
Read off pictures on the map pages of the places, Street View of August 2024 and a satellite picture; sizes from the surface model."""
from baraki_most import LIC, URL, W, tools


def _seen(what, date):
    return {"name": f"{what} (looked at in a browser; visual reference only, not copied)", "url": URL, "license": LIC, "date": date}


LAG = _seen("Picture of the terrace on the map page of the hotel, October 2026, and a satellite picture", "2026")
BPI = _seen("Picture of the entrance at night on the map page of the holiday centre, November 2025, and a satellite picture", "2025")
MAR = _seen("Pictures on the map page of the marina, August 2020 and May 2022 (from the air), and a satellite picture", "2022")
ZEF = _seen("Picture from the car park on the map page of the apartments, April 2023, and a satellite picture", "2023")
VIL = _seen("Google Street View, ulica Wypoczynkowa and Tartaczna, August 2024 (one block ready, the next a shell), and a satellite picture", "2024-08")


def dates():
    from market import dates as _dates
    return _dates({"1135268626": (1975, 1990, "holiday house refaced about 2005"), "1135268664": (1975, 2006, "pool and dining wing of the hotel"), "1135268668": (1970, 1985, "holiday centre with balconies between slanted walls"),
                   "1135268669": (2012, 2018, "hotel of the marina"), "1135268673": (2016, 2021, "apartment house in the pines"), "1495404747": (2019, 2024, "apartment house in the pines"),
                   "1135268666": (2018, 2024, "apartment house in the pines"), "1135268676": (2018, 2024, "apartment house in the pines"), "1135268665": (1960, 1990, "house on the shore, refaced"), "1191273902": (2022, 2024, "new block, ready in August 2024"), "1492635369": (2024, 2025, "new block, a shell in August 2024"),
                   "1492635370": (2024, 2026, "new block, not begun in August 2024")})


def entries(h):
    import today
    import math

    from market import mellow
    from rajgrodzka import Pen
    k = tools(h, "Wczasowa, Augustów")
    E, add, pane, leaf, stack, sheet, bush, slab = k.E, k.add, k.pane, k.leaf, k.stack, k.sheet, k.bush, k.slab

    def out_of(side):
        return -1 if side in ("front", "left") else 1

    def rail(o, side, line, a, b, out, y, color, bars=3, high=1.0, glass=None, ends=True):
        """A rail along the edge of a slab: level bars or a sheet of glass, its posts, and both ends back to the wall."""
        if glass:
            o.box(side, line, a, b, out - .03, out + .01, y - .12, y + high, glass)
        else:
            for m in range(bars):
                v = y + high * (m + 1) / bars
                o.box(side, line, a, b, out - .04, out, v - .04, v, color)
        n = max(1, round((b - a) / 1.7))
        for m in range(n + 1):
            t = a + (b - a - .05) * m / n
            o.box(side, line, t, t + .05, out - .06, out - .01, y, y + high, color)
        if ends:
            for t in (a, b - .04):
                if glass:
                    o.box(side, line, t, t + .04, 0, out, y - .12, y + high, glass)
                else:
                    for m in range(bars):
                        v = y + high * (m + 1) / bars
                        o.box(side, line, t, t + .04, 0, out, v - .04, v, color)

    def row(o, side, line, a, b, n, y0, y1, wide, frame, panes=2):
        for m in range(n):
            c = a + (b - a) * (m + .5) / n
            pane(o, side, line, c - wide / 2, c + wide / 2, y0, y1, frame, panes=panes)

    # --- Laguna: an orange house with deep-brown windows under one broad gable, a low wing with the pool before it
    orange, taupe, brown, sand, tile = "#c98f5c", "#8f7562", "#4f342a", "#cdb48f", "#8a6a5c"
    o = today._School(h)
    o.body(0, 21.8, 0, 26, 14.6, color=orange, plinth_m=.3)
    o.roof("gable", "perpendicular", (0, 21.8, 0, 26), 14.6, 17.7, .9, color=tile, gable=orange)
    for side, line, a, b, n in (("left", 0, 0, 26, 8), ("right", 21.8, 0, 26, 8), ("front", 0, 0, 21.8, 6), ("back", 26, 0, 21.8, 6)):
        o.box(side, line, a, b, 0, .04, 0, 3.3, sand)
        for f in range(4):
            y = 3.5 * f + 1.2
            for m in range(n):
                c = a + (b - a) * (m + .5) / n
                o.box(side, line, c - 1.15, c - .62, 0, .05, y - .1, y + 1.6, brown if f else taupe)
                pane(o, side, line + out_of(side) * (.04 if f == 0 else 0), c - .6, c + .6, y, y + 1.5, brown, panes=2)
        for t in (a + .1, b - 1.0):
            o.box(side, line, t, t + .9, 0, .05, 7.0, 14.5, taupe)
    for t, d in ((7, 6), (7, 19), (14.6, 12)):
        stack(o, t, d, 15.4, 18.6, (1.4, .7), "#b9a68c")
    add(o, 1135268626, "Pomarańczowy hotel w sosnach, ul. Wczasowa 55", [22.9703836, 53.8571549], [list(b["rect_m"]) for b in o.bodies], dict(wall=orange, roof=tile, plinth=sand), "21.8 x 26 m, eaves 14.6 m, ridge 17.7 m",
        "four storeys in orange plaster over a sand ground floor, small square windows each with a brown field beside it, taupe strips at the corners, one broad low gable in brown tile.", "a house of the holiday centres of the 1970s or 80s, refaced about 2005 (a guess).")
    E[-1]["_seen"] = LAG
    o = today._School(h)
    o.body(0, 22.4, 0, 12.6, 4.5, color=orange, plinth_m=.3)
    o.body(5.7, 22.5, 12.5, 24.9, 9.1, color=orange, plinth_m=.3)
    o.block(-.2, 22.6, -.2, 12.6, 4.5, 4.75, brown, "#7b6f66")
    o.block(5.5, 22.7, 12.5, 24.9, 9.1, 9.35, brown, "#7b6f66")
    glass, green = "#5f8f82", "#dfe6e2"
    o.block(6.2, 22.0, 13.2, 24.2, 9.35, 9.55, green, glass)                             # the glazed roof over the pool, in a white grid
    for m in range(8):
        t = 6.2 + 15.7 * m / 7
        o.block(t, t + .12, 13.2, 24.2, 9.55, 9.66, green)
    for m in range(5):
        d = 13.2 + 10.9 * m / 4
        o.block(6.2, 22.0, d, d + .12, 9.55, 9.66, green)
    for side, line, a, b, n in (("right", 22.5, 13, 24.5, 4), ("left", 5.7, 13, 24.5, 4)):
        row(o, side, line, a, b, n, 1.0, 3.6, 1.8, brown, 2)
        row(o, side, line, a, b, n, 5.4, 8.0, 1.8, brown, 2)
    row(o, "left", 0, 1, 12, 4, 1.0, 3.2, 1.7, brown, 2)
    o.box("front", 0, 10, 22.4, 0, .06, 0, 4.5, brown)                                   # the brown porch with its slanting roof
    pane(o, "front", -.06, 11.0, 13.0, .9, 3.2, "#3a2a22", panes=1)
    leaf(o, "front", -.06, 15.0, 1.5, .1, 2.5, "#3a2a22", "#6d7a80")
    pane(o, "front", -.06, 17.6, 18.8, .9, 3.2, "#3a2a22", panes=1)
    sheet(o, "front", 0, 1.0, 22.4, (3.5, 3.85), (4.75, 5.15), brown, 4.6, 0)
    for t in (2.0, 7.0):
        o.box("front", 0, t, t + .5, 3.6, 4.1, -.2, 3.6, "#8a5f43")
    row(o, "front", 0, 1.0, 9.6, 3, .9, 3.0, 1.8, brown, 2)
    for m in range(4):                                                                    # tables on the paved terrace
        t = 2.6 + 4.9 * m
        o.block(t - .5, t + .5, -8.0, -7.0, .66, .7, "#b9c4c4")
        o.block(t - .04, t + .04, -7.54, -7.46, -.3, .68, "#3a3431")
        bush(o, t + 1.6, -5.4, .5, 1.0, "#4f6b3c")
    add(o, 1135268664, "Pomarańczowy hotel w sosnach, skrzydło z basenem, ul. Wczasowa 55", [22.9703836, 53.8571549], [list(b["rect_m"]) for b in o.bodies], dict(wall=orange, roof="#7b6f66", plinth=sand), "22.5 x 24.9 m, 4.5 and 9.1 m high",
        "a low flat wing with a brown porch under a slanting roof on posts, behind it the higher hall with a green glazed roof in a white grid (a pool by the satellite picture).", "with the hotel.")
    E[-1]["_seen"] = LAG

    # --- BPIS: balconies between slanted walls over a pale green ground floor
    cream, mint, rust, grey = "#e6cf8e", "#d8dcbf", "#c07a4c", "#4a4744"
    o = today._School(h)
    o.body(14.2, 39.3, 5.9, 18.4, 10.9, color=cream, plinth_m=.0)
    o.body(0, 5.6, .1, 18.4, 5.7, color=mint, plinth_m=.9)
    o.body(5.5, 14.3, 2.0, 18.4, 6.9, color=mint, plinth_m=.9)
    o.block(14.0, 39.5, 5.6, 18.7, 10.9, 11.25, "#8d8a84", "#75726d")
    o.block(-.2, 5.7, -.1, 18.6, 5.7, 6.0, "#8d8a84", "#a3523c")
    o.block(5.5, 14.2, 1.8, 18.6, 6.9, 7.2, "#8d8a84", "#a3523c")
    for side, line in (("front", 5.9), ("back", 18.4)):
        o.box(side, line, 14.3, 39.3, 0, .05, 1.3, 4.5, mint)
        o.box(side, line, 14.3, 39.3, 0, .07, 0, 1.3, rust)
        n, a, b = 7, 14.5, 39.2
        for m in range(n):
            p, q = a + (b - a) * m / n, a + (b - a) * (m + 1) / n
            c = (p + q) / 2
            if side == "back" or m > 1:
                pane(o, side, line + out_of(side) * .05, c - 1.2, c + 1.2, 1.9, 3.9, "#e9ece6", panes=3)
                pane(o, side, line + out_of(side) * .07, c - .5, c + .5, .45, .95, grey, panes=2)
            for y in (4.75, 7.9):
                pane(o, side, line, c - 1.25, c - .15, y + .05, y + 2.25, "#e9ece6", panes=1)
                pane(o, side, line, c - .1, c + 1.25, y + .8, y + 2.25, "#e9ece6", panes=2)
        for y in (4.55, 7.7):
            o.box(side, line, a - .1, b, 0, 1.25, y, y + .18, cream)
            o.box(side, line, a, b, 1.18, 1.22, y + 1.1, y + 1.15, grey)
            for m in range(int((b - a) / .32)):
                o.box(side, line, a + .32 * m, a + .32 * m + .03, 1.18, 1.21, y + .18, y + 1.12, grey)
            for m in range(n + 1):                                                         # walls between the balconies, cut on a slant
                t = min(b - .16, a + (b - a) * m / n)
                o.box(side, line, t, t + .16, 0, .75, y + .18, y + 3.1, cream)
                o.box(side, line, t, t + .16, .75, 1.2, y + .18, y + 1.2, cream)
                o.box(side, line, t, t + .16, .75, .98, y + 1.2, y + 2.2, cream)
    row(o, "front", 2.0, 6.0, 12.0, 3, 2.0, 5.6, 1.6, "#e9ece6", 2)
    row(o, "front", .1, .4, 5.4, 2, 2.0, 4.3, 1.9, "#e9ece6", 3)
    row(o, "left", 0, 1, 17.6, 6, 2.0, 4.3, 2.0, "#e9ece6", 3)
    row(o, "back", 18.4, .6, 13.8, 5, 2.0, 4.3, 2.0, "#e9ece6", 3)
    leaf(o, "front", 5.85, 15.0, 2.6, 1.3, 3.8, "#e9ece6", "#7f8c90")
    for m in range(7):                                                                    # the stairs up to the door
        o.box("front", 5.9, 14.5, 18.2, 0, 1.4 + .32 * (6 - m), -.2, .18 * (m + 1), "#b5b0a6")
    o.box("front", 5.9, 14.3, 18.6, 0, 3.6, 4.0, 4.2, "#dfe3da")
    for t in (14.4, 18.4):
        o.box("front", 5.9, t, t + .1, 3.4, 3.5, -.2, 4.0, grey)
    for t, d in ((20, 12), (28, 12), (35, 12)):
        stack(o, t, d, 11.0, 12.2, (1.3, .7), "#c9c3b4")
    for t, d, r in ((3, -2, .9), (7, -1.2, .7), (10.6, -1.5, .8)):
        bush(o, t, d, r, 1.5, "#456338")
    add(o, 1135268668, "Ośrodek wypoczynkowy z balkonami w sosnach, ul. Wczasowa 1", [22.9703836, 53.8571549], [list(b["rect_m"]) for b in o.bodies], dict(wall=cream, roof="#75726d", plinth=rust), "39.3 x 18.5 m, flat roof 10.9 m, low wing 5.7-6.9 m",
        "two storeys of rooms with a running balcony on thin bars, parted by walls cut on a slant, over a pale green ground floor and a rust-coloured foot; broad stairs to a glazed door and a low dining wing with large windows. Seen at night: the colours are judged by lamplight.", "a holiday centre of the 1970s or 80s (a guess).")
    E[-1]["_seen"] = BPI

    # --- the hotel of the marina: a white house of four storeys under a graphite gable, a tower of glass, a low wing
    white, dark, black = "#eceae5", "#45494d", "#2f3235"
    o = today._School(h)
    o.body(7.9, 22.2, 0, 30.7, 13.0, color=white, plinth_m=.0)
    o.roof("gable", "perpendicular", (7.9, 22.2, 0, 30.7), 13.0, 15.7, .35, color=dark, gable=white)
    o.body(0, 19.1, 36.5, 64.4, 8.0, color=white, plinth_m=.0)
    o.roof("gable", "perpendicular", (0, 17.0, 36.5, 64.4), 8.0, 12.3, .5, color=dark, gable=white)
    o.body(5.2, 23.9, 30.6, 36.6, 12.6, color="#5b6368", plinth_m=.0)                    # the stairs and lifts behind glass
    o.block(5.0, 24.1, 30.5, 36.7, 12.6, 12.85, dark, "#6d7174")
    for side, line in (("left", 5.2),):
        for f in range(4):
            pane(o, side, line, 30.9, 36.2, .3 + 3.1 * f, 2.95 + 3.1 * f, white, panes=4)
    for side, line in (("left", 7.9), ("right", 22.2)):
        o.box(side, line, 0, 30.6, 0, .05, 0, 2.9, dark)
        for f in range(4):
            y = .5 + 3.1 * f
            for m in range(8):
                c = 1.9 + 3.83 * m
                pane(o, side, line + out_of(side) * (.05 if f == 0 else 0), c - 1.0, c + 1.0, y, y + 2.2, black, panes=2)
                if f:
                    for s in (-1.5, 1.14):
                        o.box(side, line, c + s, c + s + .36, 0, .04, y, y + 2.2, "#b9b6b0")
            if f:
                o.box(side, line, .2, 30.4, 0, 1.1, y - .25, y - .07, white)
                rail(o, side, line, .2, 30.4, 1.1, y - .05, black, 4)
    # The gable end: a graphite top whose lower edge climbs to a graphite strip of windows in the middle.
    o.shape("front", 0, [(7.95, 12.95), (7.95, 10.4), (13.4, 11.9), (13.4, 2.9), (17.0, 2.9), (17.0, 11.9), (22.15, 10.4), (22.15, 12.95), (15.05, 15.6)], dark, out=.05, rows=22)
    for f in range(4):
        pane(o, "front", -.05, 14.0, 16.4, .9 + 3.1 * f, 2.5 + 3.1 * f, black, panes=3)
        for c in (10.4, 19.8):
            if f < 3:
                pane(o, "front", 0, c - .8, c + .8, .9 + 3.1 * f, 2.5 + 3.1 * f, black, panes=2)
    for m in range(9):                                                                     # a porch of slats
        o.box("front", 0, 13.0 + .5 * m, 13.08 + .5 * m, 1.9, 2.0, 0, 2.8, black)
    o.box("front", 0, 12.8, 17.6, 0, 2.1, 2.8, 2.95, dark)
    sheet(o, "front", 0, 7.5, 15.05, (12.75, 13.1), (15.6, 15.95), dark, .3, -.1)
    sheet(o, "front", 0, 15.05, 22.6, (15.6, 15.95), (12.75, 13.1), dark, .3, -.1)
    # To the lake: a round white tower with ring balconies, a pergola on the eaves, stairs to the water between graphite walls.
    def round_(t, d, r, low, high, color):
        o.block(t - r, t + r, d - r, d + r, low, high, color)
        o.j.blocks[-1].update(shape="column")
    round_(23.6, 33.6, 2.4, 0, 12.9, white)
    round_(23.6, 33.6, 2.7, 12.9, 13.15, dark)
    for y in (3.1, 6.2, 9.3):
        round_(23.6, 33.6, 3.5, y - .2, y, white)
        for v in (.35, .7, 1.05):
            round_(23.6, 33.6, 3.46, y + v - .03, y + v, black)
        for m in range(7):
            a = math.pi * (m - 3) / 6.4
            t, d = 23.6 + 3.4 * math.cos(a), 33.6 + 3.4 * math.sin(a)
            o.block(t - .04, t + .04, d - .04, d + .04, y, y + 1.05, black)
            t, d = 23.6 + 2.38 * math.cos(a), 33.6 + 2.38 * math.sin(a)
            if m % 2:
                o.block(t - .42, t + .42, d - .42, d + .42, y + .1, y + 2.2, "#5f6f78")
    for m in (-1, 1):
        o.block(26.7, 26.85, 33.6 + 2 * m, 33.75 + 2 * m, -.4, 9.2, white)
    for m in range(16):
        o.box("right", 22.2, .5 + 1.95 * m, .62 + 1.95 * m, 0, 1.2, 12.55, 12.75, white)
    o.box("right", 22.2, .3, 30.4, 1.1, 1.2, 12.5, 12.75, white)
    for m in range(9):
        o.block(24.5 + .5 * m, 25.1 + .5 * m, 12, 20, -1.2, -.05 - .16 * m, "#b9b4a9")
    for d in (11.6, 20.0):
        o.block(24.3, 29.2, d, d + .4, -1.2, .5, dark)
    for m in range(6):                                                                     # cream umbrellas on the terrace of the restaurant
        t, d = (22.0, 25.2)[m % 2], 41 + 3.6 * m
        o.block(t - .04, t + .04, d - .04, d + .04, -.2, 2.5, "#8a6f4e")
        P = Pen()
        P.solid("tent", [(t - 1.5, d - 1.5), (t + 1.5, d - 1.5), (t + 1.5, d + 1.5), (t - 1.5, d + 1.5)], 2.3, 3.0, "#e9dfc6", "#efe7d2", ridge_m=[[t, d]])
        o.j.blocks += P.blocks
    pane(o, "right", 19.15, 37.4, 52, .3, 3.1, black, panes=9)
    o.box("right", 19.1, 53, 58, 0, .06, .3, 3.1, "#5b86a3")
    o.box("right", 19.1, 54.6, 56.2, .06, .08, .8, 2.6, "#93b4c4")
    for side, line, a, b, n in (("left", 0, 37, 64, 6), ("right", 19.1, 37, 64, 6)):
        row(o, side, line, a, b, n, .8, 3.0, 2.2, black, 3)
        for m in range(3):                                                                 # three portholes
            c = 45 + 4.0 * m
            o.box(side, line, c - .55, c + .55, 0, .05, 5.0, 6.1, black)
            pane(o, side, line + out_of(side) * .05, c - .4, c + .4, 5.15, 5.95, black, panes=2)
    row(o, "back", 64.4, 1, 16, 4, .8, 3.0, 2.2, black, 3)
    row(o, "back", 64.4, 3.6, 13.4, 3, 5.0, 7.2, 1.8, black, 2)
    for d in (4, 11, 18, 25):
        stack(o, 15.05, d, 15.2, 16.5, (.8, 1.2), "#6d7174")
    add(o, 1135268669, "Biały hotel przystani z grafitowym szczytem, ul. Nadrzeczna 147", [22.9703836, 53.8571549], [list(b["rect_m"]) for b in o.bodies], dict(wall=white, roof=dark, plinth=dark), "64.5 x 24.6 m, ridges 15.7 and 12.3 m",
        "four storeys in white plaster under a graphite gable roof, running balconies with thin black rails, a graphite strip with windows up the gable end, a glazed tower of stairs and a low wing with round windows.", "new in the pictures of 2020 (estimate).")
    E[-1]["_seen"] = MAR

    # --- the twin apartment houses: white frames with loggias, brick-red fields, a graphite mansard with terraces
    def twin(way, name, number, cut):
        o = today._School(h)
        red, frame = "#8a4a34", "#dedbd4"
        o.body(0, 17.2, 0, 38.9, 8.9, color=red, plinth_m=.0)
        o.body(2.4, 14.8, .6, 38.3, 12.2, color=dark, plinth_m=.0)
        o.roof("gable", "perpendicular", (2.4, 14.8, .6, 38.3), 12.2, 14.5, .35, color=dark, gable=dark)
        o.block(-.1, 17.3, -.1, 39, 8.9, 9.1, frame, "#8f8c86")
        for side, line, a, b in (("left", 0, 0, 38.9), ("right", 17.2, 0, 38.9)):
            o.box(side, line, a, b, 0, .05, 0, 2.7, "#3a3c3e")
            spans = [(a, cut), (cut + 4.6, b)]
            o.box(side, line, cut, cut + 4.6, 0, .9, 0, 12.0, "#8b8f93")                  # the grey stairs with round windows
            for y in (5.0, 7.9, 10.6):
                for t in (cut + 1.2, cut + 3.2):
                    o.box(side, line, t - .55, t + .55, .9, .94, y - .55, y + .55, black)
                    pane(o, side, line + out_of(side) * .94, t - .38, t + .38, y - .38, y + .38, black, panes=2)
            leaf(o, side, line + out_of(side) * .9, cut + 1.4, 1.8, .1, 2.3, black, "#7f8c90")
            o.box(side, line, cut + .4, cut + 4.2, .9, 2.4, 2.6, 2.8, frame)
            for p, q in spans:
                n = max(2, round((q - p) / 4.6))
                for f, y in enumerate((2.85, 5.85, 8.85)):
                    o.box(side, line, p, q, 0, 1.7, y, y + .26, frame)
                    rail(o, side, line, p + .1, q - .1, 1.66, y + .26, black, 1, glass="#8fa3a8")
                for m in range(n + 1):
                    t = min(q - .3, p + (q - p) * m / n)
                    o.box(side, line, t, t + .3, 0, 1.7, 3.1, 8.9, frame)
                for m in range(n):
                    u, v = p + (q - p) * m / n + .3, p + (q - p) * (m + 1) / n
                    c = (u + v) / 2
                    for y in (3.15, 6.15):
                        pane(o, side, line, c - 1.3, c + 1.3, y, y + 2.25, black, panes=3)
                    pane(o, side, line + out_of(side) * .05, c - 1.1, c + 1.1, .5, 2.3, black, panes=3)
                    inner = 2.4 if side == "left" else 14.8
                    o.box(side, inner, c - 1.6, c + 1.6, 0, .5, 9.1, 11.9, dark)
                    pane(o, side, inner + out_of(side) * .5, c - 1.35, c + 1.35, 9.2, 11.5, black, panes=3)
        for side, line in (("front", 0), ("back", 38.9)):
            for y in (2.85, 5.85):
                o.box(side, line, 0, 17.2, 0, .25, y, y + .26, frame)
            for y in (3.6, 6.6):
                row(o, side, line, 1.5, 15.7, 3, y, y + 1.5, 1.2, black, 2)
            o.box(side, line, 0, 17.2, 0, .05, 0, 2.7, "#3a3c3e")
            pane(o, side, .6 if side == "front" else 38.3, 7.2, 10.0, 9.9, 11.6, black, panes=3)
        for m in range(6):
            stack(o, 8.6 + (1 if m % 2 else -1), 4 + 6.2 * m, 13.8, 15.1, (.9, 1.3), "#6d7174")
        for m in range(12):                                                                # young thujas along the lawn
            bush(o, -5.0, 1.5 + 3.2 * m, .45, 1.1, "#35502f")
        add(o, way, name, [22.9703836, 53.8571549], [list(b["rect_m"]) for b in o.bodies], dict(wall=red, roof=dark, plinth="#3a3c3e"), "38.9 x 17.2 m, ridge 14.5 m",
            "two storeys of loggias in white frames before brick-red walls over a dark ground floor, a graphite mansard with terraces, and a grey stair with round windows." + ("" if number == "A" else " Built after its neighbour and not in the survey: heights from the neighbour, the looks from afar."), "new in the pictures of 2023 (estimate).")
        E[-1]["_seen"] = ZEF
    twin(1135268673, "Dom z loggiami w sosnach, ul. Nadrzeczna 147A", "A", 15.0)
    twin(1495404747, "Dom z loggiami w sosnach, ul. Nadrzeczna 147B", "B", 18.0)

    # --- 147C: a newer house of two bodies stepping down the slope, glazed gable, white balconies, red-brown cladding
    clad, pale = "#7d4636", "#e2e0da"
    o = today._School(h)
    o.body(0, 9.9, 0, 24.7, 13.6, color=pale, plinth_m=.0)
    P = Pen()
    P.solid("tent", [(-.3, -.3), (10.2, -.3), (10.2, 25.0), (-.3, 25.0)], 13.6, 16.4, dark, dark, ridge_m=[[6.5, 1.5], [6.5, 23.5]])
    o.j.blocks += P.blocks
    for side, line, a, b, n in (("left", 0, 0, 24.7, 5), ("right", 9.9, 0, 24.7, 5), ("front", 0, 0, 9.9, 2), ("back", 24.7, 0, 9.9, 2)):
        o.box(side, line, a, b, 0, .05, 0, 2.8, "#3a3c3e")
        for f in range(4):
            y = .4 + 3.25 * f
            for m in range(n):
                c = a + (b - a) * (m + .5) / n
                if f and m % 2:
                    o.box(side, line, c - 2.3, c + 2.3, 0, .06, y - .4, y + 2.85, clad)
                pane(o, side, line + out_of(side) * .06, c - 1.1, c + 1.1, y, y + 2.2, black, panes=2 if m % 2 else 3)
                if f and not m % 2:
                    o.box(side, line, c - 2.2, c + 2.2, 0, 1.4, y - .3, y - .08, pale)
                    rail(o, side, line, c - 2.2, c + 2.2, 1.4, y - .08, black, glass="#8fa3a8")
    add(o, 1135268676, "Dom z rudą okładziną w sosnach, ul. Nadrzeczna 147C", [22.9703836, 53.8571549], [list(b["rect_m"]) for b in o.bodies], dict(wall=pale, roof=dark, plinth="#3a3c3e"), "24.7 x 9.9 m, eaves about 13.6 m, ridge 16.4 m",
        "four storeys: white balconies with glass rails between strips of red-brown cladding, dark windows, a graphite roof. Seen from one corner; the other sides follow it.", "new on the pictures of 2023 (estimate).")
    E[-1]["_seen"] = ZEF
    o = today._School(h)
    o.body(0, 9.7, 0, 26.6, 13.2, color=pale, plinth_m=.0)
    o.block(-.25, 9.95, -.25, 26.85, 13.2, 13.45, dark, "#a9a7a1")
    for m in range(4):
        o.block(1.2, 2.2, 2 + 6.4 * m, 5 + 6.4 * m, 13.45, 14.1, "#8a8882", "#4f6b3c")
    for side, line, a, b, n in (("left", 0, 0, 26.6, 6), ("right", 9.7, 0, 26.6, 6), ("front", 0, 0, 9.7, 2), ("back", 26.6, 0, 9.7, 2)):
        o.box(side, line, a, b, 0, .05, 0, 2.8, "#3a3c3e")
        o.box(side, line, a, b, 0, .05, 10.0, 13.2, dark)
        for f in range(4):
            y = .4 + 3.25 * f
            for m in range(n):
                c = a + (b - a) * (m + .5) / n
                if f in (1, 2) and m % 2:
                    o.box(side, line, c - 1.9, c + 1.9, 0, .06, y - .4, y + 2.85, clad)
                pane(o, side, line + out_of(side) * .06, c - 1.0, c + 1.0, y, y + 2.2, black, panes=2 if m % 2 else 3)
                if f in (1, 2) and not m % 2:
                    o.box(side, line, c - 1.9, c + 1.9, 0, 1.4, y - .3, y - .08, pale)
                    rail(o, side, line, c - 1.9, c + 1.9, 1.4, y - .08, black, glass="#8fa3a8")
    add(o, 1135268666, "Dom z tarasami na dachu w sosnach, ul. Nadrzeczna 147C", [22.9703836, 53.8571549], [list(b["rect_m"]) for b in o.bodies], dict(wall=pale, roof="#a9a7a1", plinth="#3a3c3e"), "26.6 x 9.7 m, flat roof 13.5 m",
        "four storeys: white balconies with glass rails, red-brown cladding, a dark top floor, terraces with planters on the flat roof. Seen from one corner; the other sides follow it.", "new on the pictures of 2023 (estimate).")
    E[-1]["_seen"] = ZEF

    # --- the long house over the beach: rooms behind a running balcony above an open bar, the roof climbing to the lake
    white, wood, foot = "#efede7", "#b99b72", "#56595b"
    o = today._School(h)
    o.body(3.2, 12.8, 0, 14, 5.2, color=white, plinth_m=.0)
    o.body(6.3, 12.8, 13.9, 39.8, 5.2, color=white, plinth_m=.0)
    o.body(0, 3.3, 0, 7, 3.0, color=white, plinth_m=.0)
    o.block(-.2, 3.4, -.2, 7.2, 3.0, 3.2, wood, dark)
    P = Pen()
    P.solid("tent", [(2.9, -.4), (13.6, -.4), (13.6, 14.1), (2.9, 14.1)], 5.2, 6.2, wood, dark, ridge_m=[[12.7, .2], [12.7, 13.5]])
    P.solid("tent", [(6.0, 14.1), (13.6, 14.1), (13.6, 40.2), (6.0, 40.2)], 5.2, 6.2, wood, dark, ridge_m=[[12.7, 14.7], [12.7, 39.6]])
    o.j.blocks += P.blocks
    o.box("right", 12.8, 0, 39.8, 0, .8, 4.95, 5.25, wood)
    o.box("right", 12.8, 0, 14, 0, .05, 0, 2.5, foot)
    for c in (2.6, 7.0, 11.4):                                                            # three glazed doors on the balcony
        pane(o, "right", 12.8, c - 1.7, c + 1.7, 2.75, 4.85, white, panes=4)
    o.box("right", 12.8, .1, 14, 0, 1.6, 2.45, 2.65, white)
    rail(o, "right", 12.8, .1, 14, 1.6, 2.65, foot, glass="#a9c0bb")
    leaf(o, "right", 12.85, 5.0, 2.2, .1, 2.3, white, "#7f8c90")
    pane(o, "right", 12.85, 9.5, 12.5, .7, 2.2, white, panes=3)
    o.box("right", 12.8, 14, 39.8, 0, 1.5, 2.45, 2.75, white)                               # the row of windows standing out over the bar
    o.box("right", 12.8, 14, 39.8, 0, 1.5, 2.75, 4.95, white)
    for m in range(9):
        c = 15.4 + 2.87 * m
        pane(o, "right", 14.3, c - 1.2, c + 1.2, 3.0, 4.75, white, panes=3, transom=.6)
    o.box("right", 12.8, 14.2, 39.6, 0, .05, 0, 2.45, "#3b3733")
    o.box("right", 12.8, 17, 31, .7, 1.2, 0, 1.1, wood)
    o.box("right", 12.8, 16.9, 31.1, .6, 1.4, 1.1, 1.17, "#8a6f4e")
    for m in range(7):
        o.box("right", 12.8, 14.2 + 4.2 * m, 14.35 + 4.2 * m, 1.3, 1.45, 0, 2.45, white)
    row(o, "left", 6.3, 15, 39, 8, 2.9, 4.6, 1.3, white, 2)
    row(o, "left", 6.3, 15, 39, 4, .7, 2.0, 1.2, white, 2)
    row(o, "front", 0, 3.8, 12.2, 3, 2.8, 4.6, 1.4, white, 2)
    row(o, "back", 39.8, 7, 12.4, 2, 2.8, 4.6, 1.4, white, 2)
    leaf(o, "left", 0, 3.5, 1.1, .1, 2.3, white, "#7f8c90")
    o.block(14.6, 21.4, -2, 40, -.5, -.02, "#b6b2aa", "#b6b2aa")                           # the paved quay and the timber arbour on it
    o.block(16.2, 20.6, 20, 27, -.05, .25, wood, "#a98a62")
    for t in (16.4, 20.2):
        for d in (20.2, 23.4, 26.6):
            o.block(t, t + .16, d, d + .16, .25, 2.7, "#4a3a2c")
    P = Pen()
    P.solid("tent", [(15.9, 19.7), (20.9, 19.7), (20.9, 27.3), (15.9, 27.3)], 2.7, 3.9, "#4a3a2c", dark, ridge_m=[[18.4, 22], [18.4, 25]])
    o.j.blocks += P.blocks
    for m in range(3):                                                                     # pedal boats drawn up on the quay
        d = 31 + 2.4 * m
        o.block(17.4, 20.2, d, d + 1.5, 0, .45, ("#d9c04a", "#b5473c", "#4f86a8")[m])
        o.block(18.2, 19.2, d + .2, d + 1.3, .45, .95, "#ecebe6")
    add(o, 1135268665, "Biały dom nad plażą z barem pod pokojami, ul. Wczasowa", [22.9639225, 53.8575506], [list(b["rect_m"]) for b in o.bodies], dict(wall=white, roof=dark, plinth=foot), "39.9 x 12.8 m, the roof climbing from 3.2 m on land to about 6 m over the lake",
        "a low white house on the shore: three glazed doors on a balcony behind glass, then a long row of windows standing out over an open beach bar with a boarded counter; pale timber eaves, a paved quay with an arbour and pedal boats. The land side was not seen.", "refaced lately (estimate).")
    E[-1]["_seen"] = _seen("Pictures from the water on the map pages of the shore, 2022 to 2024, and a satellite picture", "2024")

    # --- Villa Park: warm white walls, long balconies behind pale green glass, low graphite hips
    def villa(way, name, rects, sides, note, built):
        o = today._School(h)
        wall, glass, roof, frame = "#e6e1d6", "#a9c0bb", "#4b5156", "#3c3f42"
        for r, ridge, top in rects:
            o.body(*r, 12.3, color=wall, plinth_m=.5)
            o.roof("hip", ridge, r, 12.3, top, .9, color=roof)
        for side, line, a, b, cells in sides:
            total, t = sum(w for _, w in cells), a
            for kind, w in cells:
                p, q = t, t + (b - a) * w / total
                t, c = q, (p + q) / 2
                for f in range(4):
                    y = .7 + 2.95 * f
                    if kind == "b":
                        pane(o, side, line, p + .5, c - .2, y + .05, y + 2.25, frame, panes=3)
                        pane(o, side, line, c + .4, q - .6, y + .05, y + 2.25, frame, panes=2)
                        if f:
                            o.box(side, line, p + .1, q - .1, 0, 1.75, y - .22, y, "#d5d0c6")
                            rail(o, side, line, p + .1, q - .1, 1.75, y, frame, glass=glass)
                        else:
                            o.box(side, line, p + .1, q - .1, 0, 1.9, -.3, y - .05, "#b9b4a9")
                            rail(o, side, line, p + .1, q - .1, 1.85, y - .05, frame, glass=glass)
                    elif kind == "t":
                        pane(o, side, line, c - .55, c + .55, y + .05, y + 2.25, frame, panes=1)
                    elif kind == "s":
                        pane(o, side, line, c - .8, c + .8, y + (.2 if f else -.6) + (1.2 if f else 0), y + 2.2 + (.6 if f else 0), frame, panes=2)
                    else:
                        pane(o, side, line, c - .6, c + .6, y + .8, y + 2.25, frame, panes=2)
                if kind == "s":
                    o.box(side, line, c - 1.4, c + 1.4, 0, 1.4, 2.7, 2.88, frame)
        for r, ridge, top in rects:
            m = ((r[0] + r[1]) / 2, (r[2] + r[3]) / 2)
            for s in (-2.2, 2.2):
                t, d = (m[0] + s, m[1]) if ridge == "parallel" else (m[0], m[1] + s)
                stack(o, t, d, top - .7, top + .9, (.8, 1.2), "#b9b6ae")
        add(o, way, name, [23.0404294, 53.8549075], [list(b["rect_m"]) for b in o.bodies], dict(wall=wall, roof=roof, plinth="#b9b4a9"), "four storeys, eaves 12.3 m, ridges about 15.7 m",
            "warm white walls with tall dark windows, long balconies behind pale green glass, low graphite hips with many small flues." + note, built)
        E[-1]["_seen"] = VIL
    front, side_, end = (("b", 6.2), ("w", 2.4), ("t", 2.2), ("b", 7.4), ("w", 2.4), ("w", 2.4), ("b", 6.2)), (("w", 2.4), ("b", 6.4), ("t", 2.2)), (("b", 6.2), ("w", 2.4), ("s", 3), ("w", 2.4), ("b", 6.2))
    villa(1191273902, "Nowy blok ze szklanymi balkonami, ul. Wypoczynkowa 3", [((0, 34.6, 0, 12.3), "parallel", 15.6), ((0, 28.2, 11.2, 23.8), "parallel", 15.8)],
          [("front", 0, 0, 34.6, front), ("back", 23.8, 0, 28.2, end), ("left", 0, 0, 23.8, (("w", 2.4), ("b", 6.4), ("w", 2.4), ("b", 6.4), ("t", 2.2))), ("right", 34.6, 0, 12.3, side_), ("right", 28.2, 12.6, 23.8, side_)], " Its far sides were not seen.", "ready in August 2024.")
    villa(1492635369, "Nowy blok ze szklanymi balkonami, ul. Tartaczna", [((13.2, 36, 0, 10.8), "parallel", 14.9), ((0, 29.7, 5.0, 18.9), "parallel", 16.2), ((0, 24.4, 14.0, 27.6), "parallel", 16.0)],
          [("front", 0, 13.2, 36, end), ("front", 5.0, 0, 13.0, (("b", 6.2), ("w", 2.4), ("w", 2.4))), ("back", 27.6, 0, 24.4, end), ("left", 0, 5, 27.6, (("w", 2.4), ("b", 6.4), ("w", 2.4), ("b", 6.4), ("t", 2.2))), ("right", 36, 0, 10.8, side_), ("right", 24.4, 19.2, 27.6, (("w", 2.4), ("b", 5)))],
          " Seen from ulica Tartaczna as a shell; the windows follow its neighbour.", "a shell in August 2024, under its roof on the satellite picture.")
    villa(1492635370, "Nowy blok ze szklanymi balkonami, osiedle przy ul. Wypoczynkowej", [((8.7, 27.6, 0, 12.0), "parallel", 15.2), ((0, 27.6, 11.6, 23.0), "parallel", 15.8), ((0, 22.6, 22.0, 36.0), "parallel", 15.9)],
          [("front", 0, 16.8, 27.6, (("b", 6.2), ("w", 2.4))), ("front", 11.6, 0, 8.6, (("b", 5), ("w", 2.4))), ("back", 36.0, 0, 22.6, end), ("left", 0, 11.6, 36, (("w", 2.4), ("b", 6.4), ("w", 2.4), ("b", 6.4), ("t", 2.2))), ("right", 27.6, 0, 23, (("w", 2.4), ("b", 6.4), ("w", 2.4), ("b", 6.4))), ("right", 22.6, 23.3, 36, side_)],
          " Not begun when the street was photographed: plan from the map, the rest from its neighbours.", "under its roof on the satellite picture of about 2025.")
    GUGIK = next(s for e in E for s in e["sources"] if "GUGiK" in s["name"])
    for e in E:
        e["sources"] = [GUGIK, e.pop("_seen")]
        e["params"] = mellow(e["params"])
    return E
