"""Boards looked at once more (December 2026): the pattern of the boarding on timber houses drawn earlier, and two odd timber gables.
`entries(h)` adds Tytoniowa 2 and Rajgrodzka 21a; `apply(E)` goes over the finished list: skirts of upright boards, gables that had been left smooth, herringbone gables."""
from baraki_most import tools
from market import dates as _dates

URL, LIC = "https://www.google.com/maps", "(c) Google; consulted as reference"
SEEN = {"name": "Google Street View, ulica Tytoniowa, ulica Kwaśna and ulica Rajgrodzka, September 2024 (looked at in a browser; visual reference only, not copied)", "url": URL, "license": LIC, "date": "2024-09", "status": "Observed"}
OLD12 = {"name": "Google Street View, ulica Retmańska, ulica Flisaków and ulica Stawy, July 2012 (looked at in a browser; visual reference only, not copied)", "url": URL, "license": LIC, "date": "2012-07", "status": "Observed"}
DATES = {"245272652": (1950, 1985, "long house with timber gables on an arcade"), "439610465": (1975, 2000, "house with carved horse heads on its gable"),
         "430332414": (1992, 2010, "stadium house under a steep tile-sheet roof"), "439594699": (1960, 1990, "low house, altered later"), "1192582062": (1965, 1995, "outbuilding"), "439594853": (1950, 1985, "small house clad in pale boards")}


def dates():
    return _dates(DATES)


def entries(h):
    import today
    from market import mellow
    k = tools(h, "Augustów")
    pane, stack, leaf, add, sheet, bush, fence, upright, gable_boards, slab = k.pane, k.stack, k.leaf, k.add, k.sheet, k.bush, k.fence, k.upright, k.gable_boards, k.slab
    W = "#f1efe8"

    # --- Tytoniowa 2: weathered upright boards in two tiers with rounded ends, over an open arcade of braced posts
    old = ("#8a7264", "#957d6e", "#7d675a", "#9c8676")
    beam, cream, green, tiles = "#8a7467", "#d3c3a0", "#8fa87c", "#7a736b"
    L, R, RIDGE, EAVE, MID = .7, 8.9, 8.2, 3.55, 4.8
    o = today._School(h)
    o.body(L, R, 3.0, 12.4, EAVE, plinth_m=.35, color=cream)
    o.body(L, R, 12.4, 22.0, EAVE, plinth_m=.35, color=green)
    o.roof("gable", "perpendicular", (L, R, .35, 22.0), EAVE, RIDGE, .75, color=tiles, gable=old[0], pattern="timber_upright")
    gable_boards(o, "front", .35, L - .55, R + .55, 3.3, RIDGE + .02, old, .2, .05)
    for low, d, step in ((3.3, .30, .2), (5.95, .24, .2)):                                 # the rounded ends of both tiers hang below their line
        half = (MID - L + .55) * (RIDGE - low) / (RIDGE - 3.3) - .38
        n = round(2 * half / step)
        for i in range(n):
            t = MID - half + 2 * half * i / n
            o.block(t + .01, t + step * .95, d - .04, d, low - .16, low + .12, old[i % 4])
            o.block(t + .05, t + step * .75, d - .04, d, low - .23, low - .16, old[i % 4])
    gable_boards(o, "front", .3, MID - 1.95, MID + 1.95, 5.95, RIDGE - .1, old[::-1], .2, .05)
    for t in (3.95, 5.95):
        pane(o, "front", .3, t - .48, t + .48, 4.6, 5.85, "#d9dbe0", panes=1, out=.1, glass="#56606c", wide=.12)
    for s in (-1, 1):                                                                    # toothed verge boards
        far, foot, peak = MID + s * 4.85, 2.98, RIDGE + .06
        ends = [(far, foot), (MID, peak)] if s < 0 else [(MID, peak), (far, foot)]
        sheet(o, "front", -.4, ends[0][0], ends[1][0], (ends[0][1] - .12, ends[0][1] + .16), (ends[1][1] - .12, ends[1][1] + .16), old[3], .05)
        sheet(o, "front", .4, ends[0][0], ends[1][0], (ends[0][1] + .04, ends[0][1] + .17), (ends[1][1] + .04, ends[1][1] + .17), tiles, .8)
        for i in range(22):
            f = (i + .5) / 22
            t, y = far + (MID - far) * f, foot + (peak - foot) * f
            o.block(t - .075, t + .075, -.45, -.41, y - .26, y - .02, old[3])
    posts = (L - .25, 2.75, 4.8, 6.85, R + .25)
    o.block(L - .5, R + .5, .28, .52, 3.05, 3.32, beam)
    for t in posts:
        o.block(t - .13, t + .13, .27, .53, -.2, 3.1, beam)
        o.block(t - .2, t + .2, .2, .6, 1.95, 2.1, beam)
        for s in (-1, 1):
            if L - .4 < t + s * .7 < R + .4:
                a, b = sorted((t + s * .1, t + s * .8))
                ya, yb = ((2.25, 2.5), (2.85, 3.1)) if s > 0 else ((2.85, 3.1), (2.25, 2.5))
                sheet(o, "front", .5, a, b, ya, yb, beam, .2)
    for t in (L - .25, R + .25):                                                          # the arcade runs round the corners
        o.block(t - .1, t + .1, .4, 3.0, 2.8, 3.02, beam)
    for i in range(40):
        t = L + .05 + i * .2
        o.block(t, t + .11, .36, .42, .05, .95, old[i % 4])
    o.block(L - .2, R + .2, .33, .45, .85, .95, beam)
    for y in (1.0, 1.7, 2.4):                                                             # pale blocks of the back wall
        for i in range(6):
            o.box("front", 3.0, 1.3 + i * 1.2 + .3 * (y == 1.7), 2.4 + i * 1.2 + .3 * (y == 1.7), 0, .03, y, y + .62, ("#cfc9ba", "#c2bbab")[(i + int(y)) % 2])
    leaf(o, "front", 3.0, 4.6, .95, .1, 2.3, "#4d3a33")
    for side, line, s in (("left", L, -1), ("right", R, 1)):
        for d in (6.6, 8.9, 14.6, 17.4, 20.0):
            pane(o, side, line, d - .6, d + .6, 1.1, 2.4, W, panes=2)
        for d in (4.1, 4.9):
            o.box(side, line, d - .17, d + .17, 0, .04, 1.6, 2.9, "#7a6250")
        leaf(o, side, line, 11.0, .95, .1, 2.2, "#5a4034")
        for d in (3.6, 7.6, 11.6, 15.6, 19.4):                                            # five small dormers on each slope, their roofs lying back on the ridge side
            face = L + 1.35 if s < 0 else R - 1.35
            t0, t1 = sorted((face, MID + s * .9))
            o.block(t0, t1, d - .72, d + .72, 4.6, 6.15, old[1])
            o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[d - .72, d + .72, 4.6, y] for y in ((6.12, 7.0) if s < 0 else (7.0, 6.12))], caps=[True, True], top=tiles, pattern="timber_upright")
            a, b = sorted((face + s * .3, MID + s * .8))
            o.block(a, b, d - .95, d + .95, 6.05, 7.2, tiles)
            o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[d - .95, d + .95, y, y + .12] for y in ((6.02, 7.12) if s < 0 else (7.12, 6.02))], caps=[True, True])
            pane(o, side, face, d - .4, d + .4, 5.05, 5.95, W, panes=1, out=.05)
    pane(o, "back", 22.0, 3.6, 4.7, 1.2, 2.5, W, panes=2)
    pane(o, "back", 22.0, 5.2, 6.2, 4.7, 5.9, W, panes=2)
    stack(o, 5.3, 8.2, 7.4, 9.5, (.75, .75), "#7d7468")
    stack(o, 4.5, 15.6, 7.4, 9.2, (.7, .7), "#4f4844")
    o.block(5.2, 5.28, 1.0, 1.08, 8.0, 10.2, "#8d9092")
    for i in range(24):                                                                  # the concrete fence on the road
        t = 1.8 + i * .9
        o.block(t, t + .82, -5.3, -5.2, .5, .95, "#8d8880")
        o.block(t, t + .9, -5.32, -5.18, -.3, .5, "#9a958c")
        if i % 2 == 0:
            o.block(t - .08, t + .08, -5.36, -5.14, -.3, 1.15, "#8d8880")
    for i in range(9):
        o.block(-.4 + i * .22, -.27 + i * .22, -5.26, -5.2, 0, 1.2, "#5f4a40")
    for t in (-.7, -2.9):
        o.block(t - .2, t + .2, -5.5, -5.1, -.3, 1.4, "#8a7468")
    add(o, 245272652, "Dom z drewnianym szczytem na podcieniu, ul. Tytoniowa 2", [23.003828, 53.8559013], [[L, R, 3.0, 22.0]], dict(wall=cream, roof=tiles, plinth="#8f8a80"), "9.7 x 22.3 m, 3.6 m to the eaves and 8.2 m to the ridge.",
        "a long house whose whole gable of weathered upright boards stands out over an open arcade: two tiers of boards with rounded ends, toothed verges, five posts with carved braces and a picket rail between them. Cream in front and green behind, a roof of grey corrugated sheets with five small boarded dormers on each side. The back was not seen.", "1950s to 1980s by its walls, see the date.", base=0.0)
    k.E[-1]["_seen"] = SEEN

    # --- Rajgrodzka 21a: dark red behind its spruces, a green porch gable, and crossed horse heads on the end towards Kwaśna
    red, rose, verge, slate, sea = "#7d3238", "#c49a92", "#3f3433", "#4f4644", "#3f8a78"
    o = today._School(h)
    o.body(0, 11.4, .7, 9.9, 4.35, plinth_m=.6, color=red)
    o.roof("gable", "parallel", (0, 11.4, .7, 9.9), 4.35, 9.2, .65, color=slate, gable=rose)
    o.box("left", 0, .7, 9.9, 0, .03, .6, 4.45, rose)
    o.box("right", 11.4, .7, 9.9, 0, .03, .6, 4.45, rose)
    o.body(4.2, 8.6, 6.9, 10.1, 6.9, plinth_m=.6, color=red)                               # the raised part on the garden side
    o.block(4.0, 8.8, 6.2, 10.4, 6.9, 7.08, slate)
    for t in (5.4, 7.4):
        pane(o, "back", 10.1, t - .6, t + .6, 4.9, 6.3, "#5a4038", panes=2)
        pane(o, "back", 10.1, t - .6, t + .6, 1.5, 3.0, "#5a4038", panes=2)
    for side, line in (("left", 0), ("right", 11.4)):
        pane(o, side, line, 5.0, 6.15, 5.2, 6.5, "#4a342e", panes=3, transom=.5)
        pane(o, side, line, 5.9, 6.2, 7.3, 7.8, "#4a342e", panes=1)
        for d in (2.7, 7.6):
            pane(o, side, line, d - .6, d + .6, 1.6, 2.95, "#4a342e", panes=2)
        s = -1 if side == "left" else 1
        for m in (-1, 1):                                                                # carved verge boards
            far, foot, peak = 5.3 + m * 5.25, 3.78, 9.24
            ends = [(far, foot), (5.3, peak)] if m < 0 else [(5.3, peak), (far, foot)]
            sheet(o, side, line, ends[0][0], ends[1][0], (ends[0][1] - .1, ends[0][1] + .2), (ends[1][1] - .1, ends[1][1] + .2), verge, .70, .65)
            lie = [(.05, 3.665), (5.3, 9.2)] if m < 0 else [(5.3, 9.2), (10.55, 3.665)]       # the roof itself runs out over the gable to them
            sheet(o, side, line, lie[0][0], lie[1][0], (lie[0][1] - .12, lie[0][1] + .03), (lie[1][1] - .12, lie[1][1] + .03), slate, .67, -.1)
            for i in range(26):
                f = (i + .5) / 26
                d, y = far + (5.3 - far) * f, foot + (peak - foot) * f
                o.box(side, line, d - .06, d + .06, .66, .70, y - .24, y - .02, verge)
        neck = ((-.35, 8.75), (-.05, 9.1), (.22, 9.45), (.46, 9.74), (.72, 9.86), (.98, 9.76), (1.14, 9.52))     # two horse heads, crossed
        wide = (.1, .11, .13, .15, .15, .11, .07)
        for m in (-1, 1):
            for (p, w0), (q, w1) in zip(zip(neck, wide), list(zip(neck, wide))[1:]):
                a, b = 5.3 + m * p[0], 5.3 + m * q[0]
                ya, yb = (p[1] - w0 - .03, p[1] + w0), (q[1] - w1 - .03, q[1] + w1)
                if b < a:
                    a, b, ya, yb = b, a, yb, ya
                sheet(o, side, line, a, b, ya, yb, verge, .70 + .05 * (m > 0), .64)
            o.box(side, line, *sorted((5.3 + m * .62, 5.3 + m * .74)), .64, .72, 9.95, 10.12, verge)          # an ear
    o.roof("gable", "perpendicular", (4.4, 6.9, -.6, 3.4), 3.5, 4.75, .25, color=sea, gable=sea, pattern="timber_upright")
    for t in (4.5, 6.8):
        o.block(t - .07, t + .07, -.6, -.46, 0, 3.5, "#5a3a34")
    leaf(o, "front", .7, 5.65, 1.0, .6, 2.8, "#4a2c26", "#5a3a34", 3)
    for i in range(9):
        o.j.blocks.append(dict(rect_m=[4.6 + .24 * i, 4.82 + .24 * i, -.72, -.5], from_m=2.0, to_m=2.3, color=("#d9605a", "#e08a4a", "#c9484f")[i % 3], shape="bush"))
    for t in (2.3, 9.0):
        pane(o, "front", .7, t - .75, t + .75, 1.45, 2.95, "#8a5a3a", panes=2)
        upright(o, "front", .7, t + .85, t + 1.75, 1.4, 3.0, (sea, "#4a9684"), .18, .05)
        upright(o, "front", .7, t - 1.75, t - .85, 1.4, 3.0, (sea, "#4a9684"), .18, .05)
    for a, b in ((2.0, 2.9), (8.2, 9.1)):                                                  # roof lights
        o.block(a, b, 2.6, 3.5, 6.2, 7.2, "#d9dbe0")
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[a, b, 6.44, 6.5], [a, b, 7.38, 7.44]], caps=[True, True])
        o.block(a + .1, b - .1, 2.7, 3.4, 6.2, 7.2, "#6f7f8a")
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[a + .1, b - .1, 6.5, 6.63], [a + .1, b - .1, 7.23, 7.36]], caps=[True, True])
    stack(o, 2.7, 5.9, 8.5, 10.1, (.75, .6), "#a5694a")
    for t, d in ((0.6, -8.6), (3.9, -9.6), (9.6, -8.2)):
        from plain import spruce
        o.j.blocks += spruce(t, d, 14.5, 2.3)
    for t, d, r, y in ((-1.4, -5, 1.4, 3.2), (6.8, -11, .9, 1.5), (8.4, -11.4, .9, 1.6), (12, -9, 1.6, 3.8), (2.2, -11.2, .9, 1.4)):
        bush(o, t, d, r, y)
    for t in (-.6, 3.6, 7.8, 11.6):
        o.block(t - .3, t + .3, -13.3, -12.7, -.3, 1.45, "#8f8378", "#8a3f3f")
        o.block(t - .38, t + .38, -13.38, -12.62, 1.45, 1.6, "#8a3f3f")
    fence(o, -.3, 11.3, -13.0, "#a03c3a", "pales", 1.15, wall="#b5aa98")
    add(o, 439610465, "Dom z końskimi łbami na szczycie, ul. Rajgrodzka 21a", [22.9719875, 53.8444656], [[0, 11.4, .7, 9.9]], dict(wall=red, roof=slate, plinth="#8f8378"), "11.4 x 9.9 m, 4.4 m to the eaves and 9.2 m to the ridge.",
        "a dark red house behind tall spruces: a sea-green gable on posts over the door, sea-green shutters, rose plaster on the ends with a four-paned window, carved verge boards and on the peak two crossed horse heads (śparogi), seen from ulica Kwaśna. Told of by the people of the town; the far end is drawn like the near one, and the garden side after the height model.", "1970s to 1990s by its shape.", base=0.0)
    k.E[-1]["_seen"] = SEEN

    # --- Tytoniowa 1: the house of the stadium, a tall roof almost to the ground and stairs up the gable
    grey, lime, sheetg, green, white = "#c6c5cf", "#a9bd6e", "#c3d3b4", "#2f7a5c", "#eeeeec"
    o = today._School(h)
    MID, RIDGE, LOW = 4.8, 9.1, 2.9
    o.body(1.5, 8.5, 1.5, 12.5, 4.7, plinth_m=.15, color=grey, pattern="timber")
    o.body(0.4, 9.7, 3.6, 12.5, 2.9, plinth_m=.15, color=grey, pattern="timber")
    o.roof("gable", "perpendicular", (0, 9.6, 1.5, 12.6), LOW, RIDGE, .35, color=sheetg, gable=grey, pattern="timber")
    for s in (-1, 1):                                                                    # the roof runs on over the recessed gable
        far = MID + s * 5.15
        ends = [(far, 2.5), (MID, RIDGE)] if s < 0 else [(MID, RIDGE), (far, 2.5)]
        sheet(o, "front", 1.6, ends[0][0], ends[1][0], (ends[0][1], ends[0][1] + .16), (ends[1][1], ends[1][1] + .16), sheetg, 1.65)
        sheet(o, "front", -.05, ends[0][0], ends[1][0], (ends[0][1] - .12, ends[0][1] + .2), (ends[1][1] - .12, ends[1][1] + .2), lime, .06)
    o.j.blocks += _tri(.05, 2.62, 6.98, 6.2, 8.98, white, "timber_rise", "timber_fall", .06)
    o.block(2.5, 7.1, 0, 1.5, 6.08, 6.2, white)                                           # the soffit behind the boarded peak
    pane(o, "front", 1.5, 3.05, 3.75, 4.35, 5.6, W, panes=1)
    leaf(o, "front", 1.5, 6.6, .95, 3.3, 5.5, white)
    leaf(o, "front", 1.5, 6.1, 1.0, .1, 2.3, white)
    o.block(5.5, 8.8, .2, 1.5, 3.14, 3.28, green)                                          # landing, posts and the flight rising from the left
    for t in (6.75, 8.7):
        o.block(t - .05, t + .05, .22, .32, 0, 5.6 if t < 7 else 4.3, green)
    for i in range(17):
        t, y = .6 + i * .29, .18 * (i + 1)
        o.block(t, t + .3, .25, 1.2, y - .05, y, "#55645c")
    for d in (.2, 1.22):
        sheet(o, "front", d, .5, 5.5, (.0, .2), (3.08, 3.28), green, .06)
        for y in (.55, 1.0):
            sheet(o, "front", d, .5, 5.5, (y, y + .05), (3.2 + y, 3.25 + y), green, .04)
        for i in range(6):
            t = .6 + i * .98
            o.block(t, t + .05, d - .04, d, .64 * i, .64 * i + 1.1, green)
    for y in (3.75, 4.2):
        o.block(5.5, 8.8, .2, .25, y, y + .05, green)
        o.block(8.75, 8.8, .2, 1.5, y, y + .05, green)
    for side, line, face, s in (("left", .4, 1.15, -1), ("right", 9.7, 8.45, 1)):             # a gabled dormer on each slope
        a, b = sorted((face, MID + s * .5))
        o.body(a, b, 6.3, 8.9, 6.5, plinth_m=.1, color="#c9cbe0", pattern="timber")
        o.roof("gable", "parallel", (a, b, 6.3, 8.9), 6.5, 8.35, .35, color=sheetg, gable="#c9cbe0", pattern="timber")
        pane(o, side, face, 6.95, 8.25, 4.9, 6.1, W, panes=2)
        for d in (4.9, 7.6, 10.4):
            pane(o, side, line, d - .6, d + .6, 1.1, 2.3, W, panes=2)
    t0, t1 = 7.0, 7.7                                                                    # a roof light
    o.block(t0, t1, 4.1, 4.9, 5.6, 6.9, "#5d6068")
    o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[4.1, 4.9, 6.35, 6.48], [4.1, 4.9, 5.45, 5.58]], caps=[True, True])
    stack(o, MID, 7.4, 8.8, 9.75, (.7, 1.5), "#a8543c")
    pane(o, "back", 12.5, 2.6, 3.8, 1.0, 2.3, W, panes=2)
    pane(o, "back", 12.5, 5.8, 7.0, 1.0, 2.3, W, panes=2)
    pane(o, "back", 12.5, 4.2, 5.4, 4.4, 5.7, W, panes=2)
    fence(o, -8, 24, -9.6, green, "bars", 1.75, (-6.5, -2.6), wall="#dcdad2")
    for t in (-6.6, -2.5):
        o.block(t - .12, t + .12, -9.72, -9.48, -.1, 2.2, "#a5492f")
    add(o, 430332414, "Dom przy stadionie ze schodami w szczycie, ul. Tytoniowa 1", [23.00597, 53.8555374], [[.4, 9.7, 1.5, 12.5]], dict(wall=grey, roof=sheetg, plinth="#b9b6ae"), "10.2 x 12.8 m, eaves at 2.5 to 3 m and the ridge at 9.1 m.",
        "pale lilac-grey boards under a very steep roof of pale green tile sheets that comes down almost to the doors. Seen from the street: a recessed gable, its peak closed by white boards laid in a chevron, a green steel stair rising from the left to a white door upstairs, light green verges; on the stadium side a gabled dormer and a roof light, a long brick chimney on the ridge, a green bar fence on a white kerb. The slope away from the stadium is drawn like the other, after the height model; the back was not seen.", "1990s to 2000s by its roof, see the date.", base=0.0)
    k.E[-1]["_seen"] = SEEN

    # --- the last houses of western Baraki
    def retmanska(o):
        o.body(5.2, 9.7, 3.0, 11.1, 4.6, plinth_m=.4, color="#d9a640")
        o.block(5.0, 9.95, 2.8, 11.3, 4.6, 4.75, "#a9b0b3")
        for t in (6.4, 8.2):
            pane(o, "front", 3.0, t - .4, t + .4, 1.3, 2.7, W, panes=2, casing="#8a3f34")
        leaf(o, "front", 0, 2.5, 2.9, .05, 2.2, "#4b2a2c")
        fence(o, -1, 11, -3.4, "#6d2f33", "bars", 1.2, (0.4, 4.4), wall="#a39c92")
        for t, d, r, y in ((7, -2, .9, 1.6), (9, -2.2, .8, 1.5), (11, -.5, 1.0, 2.2)):
            bush(o, t, d, r, y)
    k.house("439594699", "Retmańska 4", "Pomarańczowy dom z garażem", [22.9963791, 53.8400001], (.3, 5.0, 0, 7.3), 2.6, ("gable", "parallel", 3.4, .25), "#dd9a4c", "#8b4a3c", "ochre and orange plaster: a garage with a dark slatted door towards the street and behind it the house under two leaning roofs of pale sheet, white windows with brick-red sills, a wine-red fence of bent bars.", F=(), L=(), R=(), B=((2.6, 1.1, 1.0, 2.2),), more=retmanska, seen=OLD12)
    k.house("1192582062", "Saperów 6A", "Budynek gospodarczy z jasnej cegły", [22.9958532, 53.8404469], (0, 5.6, 0, 8.8), 3.2, ("flat", "parallel", 3.3, .15), "#c9b483", "#8a3038", "a low outbuilding of pale bricks with a wine-red edge to its flat roof; only its corner shows between the houses, the openings are guessed.", pat="brick", L=((2.5, 1.0, 1.2, 2.1), (6, 1.0, 1.2, 2.1)), R=(), F=((1.5, .9, 1.2, 2.1),), B=(), more=lambda o: leaf(o, "front", 0, 3.9, 1.8, .05, 2.2, "#5a4438"), seen=OLD12)
    def stawy(o):
        o.body(3.9, 9.4, .1, 9.5, 4.7, plinth_m=.4, color="#e3dfc0", pattern="timber")
        o.roof("gable", "perpendicular", (3.9, 9.4, .1, 9.5), 4.7, 6.1, .3, color="#4b3c38", gable="#e3dfc0", pattern="timber")
        pane(o, "front", .1, 6.0, 7.3, 3.5, 4.7, W, panes=2)
        pane(o, "front", .1, 6.0, 7.3, 1.0, 2.2, W, panes=2)
        o.block(1.6, 2.4, 3.1, 4.0, 4.0, 4.9, "#4c5259")
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[1.6, 2.4, 3.98, 4.1], [1.6, 2.4, 4.52, 4.64]], caps=[True, True])
        stack(o, 3.5, 5.6, 5.0, 6.4, (.6, .6), "#d8d5cc")
    k.house("439594853", "Stawy 6A", "Domek w kremowych deskach za ogrodem", [22.9951102, 53.8418795], (0, 3.95, 2.2, 10.8), 3.3, ("gable", "parallel", 5.5, .3), "#e3dfc0", "#7c3a34", "a small house at the back of a garden: a part with a steep wine-red sheet roof and a roof light, and beside it a higher one of cream boards with its gable to the street.", pat="timber", F=((1.8, 1.0, 1.0, 2.2),), R=(), more=stawy, seen=OLD12)

    gugik = next(s for e in k.E for s in e["sources"] if "GUGiK" in s["name"])
    for e in k.E:
        e["sources"] = [gugik, e.pop("_seen")]
        e["params"] = mellow(e["params"])
    return k.E


def _tri(d, a, b, low, top, color, left, right, out=.04, mid=None):
    """Two halves of a gable on the front at depth d, each with boards of its own lie."""
    m = (a + b) / 2 if mid is None else mid
    halves = [([a, m], [(low, low + .01), (low, top)], left), ([m, b], [(low, top), (low, low + .01)], right)]
    return [dict(rect_m=[*t, round(d - out, 3), d], from_m=low, to_m=top, color=color, top=color, shape="loft", axis="t", ends_m=[[round(d - out, 3), d, *e] for e in ends], caps=[True, True], pattern=p) for t, ends, p in halves]


def _strip(d, a, b, low, high, color, pattern=None, out=.06):
    return dict(rect_m=[a, b, round(d - out, 3), d], from_m=low, to_m=high, color=color, top=color, **({"pattern": pattern} if pattern else {}))


GABLES = {  # looked at on 20 December 2026, boards as they lie. Nadrzeczna 21: both fields of the gable stand upright, grey-blue below and straw yellow in the peak
    "244854906": lambda: [*_tri(0, 3.35, 10.2, 3.18, 6.45, "#8494a3", "timber_upright", "timber_upright", .02), *_tri(0, 5.2, 8.35, 5.0, 6.45, "#bca56c", "timber_upright", "timber_upright", .05), _strip(0, 6.45, 7.1, 4.4, 5.05, "#f1efe8", out=.08), _strip(0, 6.55, 7.0, 4.5, 4.95, "#55626a", out=.1)],
    "247405253": lambda: [*_tri(-1.0, -.6, 8.8, 6.0, 8.45, "#9c8872", "timber_fall", "timber_rise"), _strip(-1.0, -.7, 8.9, 5.92, 6.06, "#b5aa86", out=.08), _strip(-.5, 3.4, 4.9, 3.95, 5.9, "#a5907a", "timber", .03), _strip(-1.0, 3.4, 4.8, 6.95, 7.6, "#e9e6dd", out=.09), _strip(-1.0, 3.52, 4.68, 7.06, 7.5, "#4a555b", out=.11)],
    "247403631": lambda: [*_tri(-.45, 1.6, 8.2, 3.52, 6.95, "#a3a5a8", "timber_fall", "timber_rise", .03), _strip(-.45, 3.6, 6.2, 5.62, 5.76, "#b5b7b9", out=.07)],
    "245481820": lambda: [*_tri(0, .1, 3.5, 2.95, 4.75, "#858078", "timber_upright", "timber_upright"), *_tri(2.51, .3, 7.4, 3.05, 6.2, "#7d8278", "timber_rise", "timber_fall", .03), _strip(2.51, 2.9, 4.9, 3.05, 5.1, "#83887e", "timber", .045)],
}
SKIRTS = {"250087447": (0.0, None, .35, 1.0), "244850496": (0.0, None, .4, 1.05)}          # upright boards under the windows that had been left out
UPRIGHT = {"244878099", "245475205", "250115303"}                                         # whole walls of standing boards: Skorupki 9, Mostowa 23, Zygmuntowska 44
LEVEL = {"250105376"}                                                                     # Zygmuntowska 47: level down to the ground, the skirt too
GREY = {"250105378", "440236990", "439594671"}                                            # unpainted timber: a grey skirt is wood here, not stone


def _rgb(c):
    return [int(c[i:i + 2], 16) for i in (1, 3, 5)]


def apply(E):
    done = dict(skirts=0, gables=0, seen=0)
    for e in E:
        p, way = e["params"], e["target"].rsplit("-", 1)[-1]
        blocks, wall = p.get("blocks"), (p.get("colors") or {}).get("wall")
        timber = str(p.get("walls", "")).startswith("timber") or any(str(b.get("pattern", "")).startswith("timber") for b in (p.get("bodies") or [])[:1])
        if way in UPRIGHT and blocks is None:
            blocks = p["blocks"] = []
        if blocks is None or not timber or not wall:
            continue
        if way in UPRIGHT:
            p["walls"] = "timber_upright"
            for b in blocks:
                if max(abs(x - y) for x, y in zip(_rgb(b["color"]), _rgb("#b48855"))) < 6:        # the honey half of Zygmuntowska 44
                    b["pattern"] = "timber_upright"
            done["seen"] += 1
        for b in blocks:
            if b.get("pattern") or not b.get("rect_m") or len(b["rect_m"]) != 4:
                continue
            t0, t1, d0, d1 = b["rect_m"]
            color = _rgb(b["color"])
            if b.get("shape") == "gable" and t1 - t0 > 2 and max(abs(x - y) for x, y in zip(color, _rgb(wall))) < 45:
                b["pattern"] = "timber"
                done["gables"] += 1
            elif "shape" not in b and min(t1 - t0, d1 - d0) <= .075 and max(t1 - t0, d1 - d0) >= .85 and .4 <= b["to_m"] - b["from_m"] <= 1.15 and .05 <= b["from_m"] <= .65 and b["to_m"] <= 1.3 \
                    and b["color"] != "#4a555b" and (max(color) - min(color) > 22 or way in GREY):
                b["pattern"] = "timber" if way in LEVEL else "timber_upright"
                done["skirts"] += 1
        if way in SKIRTS:
            a, b1, low, high = SKIRTS[way]
            parts = p.get("roof", {}).get("parts") or [{}]
            width = b1 or max((q.get("rect_m") or [0, 0])[1] for q in parts) or max(b["rect_m"][1] for b in blocks if b["rect_m"][2] > -.2)
            doors = sorted((q["t_m"] - q.get("width_m", 1) / 2 - .05, q["t_m"] + q.get("width_m", 1) / 2 + .05) for q in p.get("front", {}).get("doors", []))
            at = a
            for lo, hi in [*doors, (width, width)]:
                if lo - at > .3:
                    blocks.append(_strip(0, round(at, 2), round(lo, 2), low, high, "#%02x%02x%02x" % tuple(int(v * .9) for v in _rgb(wall)), "timber_upright", .04))
                at = hi
            done["seen"] += 1
        if way in GABLES:
            blocks += GABLES[way]()
            done["seen"] += 1
    return done
