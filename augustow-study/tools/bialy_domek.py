"""Bialy Domek, the landing stage of the non-commissioned officers of the 1st Krechowce Uhlans on lake Biale (1934-1935):
a white modernist box with a smaller one on top, terraces round it and an outside stair with a round window below.

The frame faces the lake: t runs from the south-east end to the north-west, d from the lake wall towards the hill.
"""
WAY = 439594691
NAME = "Biały Domek, ul. Turystyczna 1A"
ANCHOR = [23.0074580, 53.8603760]

MEASURED = ("25.6 x 9.4 m; the lower box 4.0 m high with a rim at 4.1-4.4 m, the upper one over t 2-16 m, d 2-6.5 m at 7.1 m with its rim at 7.4 m; the ground lies "
            "some 0.8 m above the lake and climbs 5 m up the hill behind; a cut in the slope at t = -3 m marks the long flight of steps.")
SEEN = ("white render, dark rims, two-rail terrace railings, a three-light window at the south-east end, door and windows to the lake, French windows upstairs, two pairs of small windows at the back, "
        "the outside stair with its solid parapet, ball-topped post and round window, an arched back door, stone posts with balls along the quay and the steps up the hill. "
        "Openings are placed from the perspective of two photographs; the lake wall beyond the second door was hidden and is an estimate. The wooden lattice screens on the terrace are left out. ")
OLD = ("The house as built: a photograph of 1939 from the lake (the cafe Bialy Domek) and one of 1965 from the hill show the same two boxes, stair, round window and chimney, so only the colours of the joinery "
       "and the rails are changed, to pale paint and iron; four openings to the lake in the lower wall follow the 1939 view. ")
SOURCES = [
    {"name": "Photographs of the house by its keepers on Google Maps, August 2017 (looked at in a browser; visual reference only, not copied)", "url": "https://www.google.com/maps",
     "license": "(c) the photographers / Google; consulted as reference", "date": "2017-08", "status": "Estimated"},
    {"name": "Fotopolska: Kawiarnia Biały Domek nad jeziorem Białym, 1939, Stanisław Wajnikonis (looked at, not copied)", "url": "https://fotopolska.eu/595659,foto.html",
     "license": "(c) the author's family; consulted as reference", "date": "1939", "status": "Estimated"},
    {"name": "Fotopolska: Biały Domek - WDW, 1965, Ludwik Jaworski (looked at, not copied)", "url": "https://fotopolska.eu/602174,foto.html",
     "license": "(c) the author; consulted as reference", "date": "1965", "status": "Estimated"},
    {"name": "Wikipedia: Biały Domek w Augustowie", "url": "https://pl.wikipedia.org/wiki/Bia%C5%82y_Domek_w_Augustowie", "license": "CC BY-SA 4.0", "date": "2026-12-19", "status": "Observed"},
]


def house(joinery, old=False):
    j = joinery()
    block, face = j.block, j.face
    wall, rim, stone, glass = "#f4f2ec", "#8b7f76" if old else "#6d5348", "#b9b5aa", "#4c5a62"
    frame, door, rail = ("#cfcabd", "#8b8478", "#4a4a48") if old else ("#b8813f", "#4b3527", "#7a4a3e")
    low, high, up = 4.0, 7.1, 4.02

    def light(side, line, at, width, y0, y1, panes=2, transom=.66):
        j.window(side, line, at, width, y0, y1, frame, glass, panes=panes, transom=transom, out=.06)

    def rails(t0, d0, t1, d1, level):
        along = abs(t1 - t0) > abs(d1 - d0)
        n = max(1, round(max(abs(t1 - t0), abs(d1 - d0)) / 1.7))
        for y in (.42, .8):
            block(*((t0, t1, d0 - .025, d0 + .025) if along else (t0 - .025, t0 + .025, d0, d1)), level + y, level + y + .05, rail)
        for k in range(n + 1):
            t, d = t0 + (t1 - t0) * k / n, d0 + (d1 - d0) * k / n
            block(t - .025, t + .025, d - .025, d + .025, level, level + .83, rail)

    # the rim of the lower roof, the upper box with its own rim, chimney and mast
    for t0, t1, d0, d1 in ((0, 8.1, -.1, .12), (8, 25.7, 1.8, 2.02), (-.1, .12, -.1, 8.8), (25.5, 25.72, 1.8, 8.5), (0, 7.9, 8.6, 8.82), (17.2, 25.7, 8.3, 8.52), (8.0, 8.2, 0, 1.95)):
        block(t0, t1, d0, d1, low - .02, low + .14, rim)
    block(2, 16, 2.02, 6.5, low - .1, high, wall, "#a9a9a5")
    block(1.9, 16.1, 1.92, 6.6, high, high + .16, rim, "#a9a9a5")
    block(7.6, 8.4, 3.7, 4.4, high, high + 1.0, wall)
    block(7.5, 8.5, 3.6, 4.5, high + 1.0, high + 1.12, "#8d8a84")
    if not old:
        block(9.97, 10.03, 4.97, 5.03, high, high + 3.6, "#9a9a98")

    # south-east end
    light("left", 0, 1.95, 2.3, 1.3, 2.85, panes=3)
    for d in (3.65, 5.85):
        light("left", 2, d, .9, low + .18, low + 2.1, transom=.75)
    # lake side: the projecting room, then the long low wall with French windows, the upper lights above
    light("front", 0, 1.75, 2.1, 1.3, 2.85, panes=3)
    light("front", 0, 6.4, 1.5, 1.3, 2.85)
    face("front", 0, 4.2, 1.16, .5, 2.86, frame if old else door, .05)
    face("front", 0, 4.2, .96, .55, 2.76, door, .08)
    for k in range(3):
        block(3.3 - .2 * k, 5.1 + .2 * k, -.35 - .3 * k, -.02, -.6, .46 - .16 * k, stone)
    for t in ((10.2, 14.0, 18.6, 22.8) if old else (12.3, 20.0)):
        light("front", 1.84, t, 1.35, .42, 2.7, transom=.75)
        block(t - .9, t + .9, 1.45, 1.95, -.6, .3, stone)
    if not old:
        light("front", 1.84, 16.2, 1.2, 1.3, 2.7)
        light("front", 1.84, 23.2, 1.2, 1.3, 2.7)
    light("front", 2.02, 4.5, 2.3, low + .95, low + 2.15, panes=3, transom=None)
    light("front", 2.02, 12.7, 1.7, low + .95, low + 2.15, transom=None)
    # hill side
    for t in (23.5, 22.5, 18.7, 17.9):
        light("back", 8.4, t, .72 if t > 20 else .55, 1.75, 2.75 if t > 20 else 2.6, panes=1, transom=None)
    light("back", 6.5, 12.4, 2.0, low + .85, low + 2.2, panes=3)
    face("back", 6.5, 9.4, .95, low + .05, low + 2.15, door, .06)
    light("back", 6.5, 4.5, 1.7, low + .85, low + 2.2, panes=3)
    face("back", 8.72, 5.9, 1.1, .05, 1.9, door, .07)
    for k, w in enumerate((.98, .76, .42)):                        # the arched head of the back door
        face("back", 8.72, 5.9, w, 1.9 + .13 * k, 2.03 + .13 * k, door, .07)
    for t in (7.3, 4.6):
        light("back", 8.72, t, .45, 2.5, 2.95, panes=1, transom=None)

    # the stair: up from the north-west along the back wall to the terrace, a solid parapet outside it
    n = 22
    for k in range(n):
        t1 = 17.1 - k * 8.0 / n
        block(t1 - 8.0 / n, t1, 8.4, 9.32, -.4, (k + 1) * low / n, "#bdbab2")
    block(7.8, 9.1, 8.4, 9.5, -.4, low, wall, "#bdbab2")
    j.blocks.append(dict(shape="loft", axis="t", rect_m=[9.1, 17.15, 9.3, 9.5], from_m=-.4, to_m=low + .95, ends_m=[[9.3, 9.5, -.4, low + .95], [9.3, 9.5, -.4, .95]], color=wall, top=wall))
    block(7.8, 9.1, 9.3, 9.5, low, low + .95, wall)
    block(7.8, 7.98, 8.5, 9.5, low, low + .95, wall)
    block(17.15, 17.5, 9.2, 9.55, -.4, 1.15, wall)
    block(17.15, 17.5, 9.2, 9.55, 1.15, 1.5, wall, shape="sphere")
    ring = [[.36 * c, 2.05 + .36 * s] for c, s in ((1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707))]
    for scale, color, out in ((1.25, frame if old else "#d9d6cd", .03), (1, glass, .06)):
        outline = [[.6 + x * scale, 2.05 + (y - 2.05) * scale] for x, y in ring]
        j.blocks.append(dict(shape="panel", rect_m=[8.8, 10.0, 9.4, 9.6], from_m=1.4, to_m=2.7, line_m=[[10.0, 9.5], [8.8, 9.5]], outline_m=outline, reach_m=[.02, out], color=color, top=color))

    # railings round the terraces
    top = low + .12
    for a in ((.05, .02, 8.05, .02), (.02, .05, .02, 8.7), (8.1, 1.92, 25.6, 1.92), (25.62, 1.95, 25.62, 8.4), (17.2, 8.42, 25.6, 8.42), (.05, 8.72, 7.8, 8.72), (9.3, 8.42, 17.2, 8.42)):
        rails(*a, top)

    # the quay: a corner block, posts with balls joined by a bar, the steps up the hill between low walls
    block(-7.1, -6.0, -.9, .1, -.9, .75, stone)
    for k in range(4):
        d = 1.6 + k * 2.1
        block(-6.75, -6.35, d - .2, d + .2, -.3, .5, stone)
        block(-6.78, -6.32, d - .23, d + .23, .42, .88, stone, shape="sphere")
        if k < 3:
            block(-6.58, -6.52, d + .2, d + 1.9, .36, .42, "#8a8378")
    for k in range(34):
        d = 12.4 + k * .36
        block(-4.3, -1.5, d, d + .36, -.5, .16, "#c7c3b9")
        for t in (-4.65, -1.5):
            block(t, t + .35, d, d + .36, -.5, .55, "#dedbd2")
    for t in (-4.75, -1.6):
        block(t, t + .55, 11.85, 12.4, -.4, .7, stone)
        block(t + .04, t + .51, 11.89, 12.36, .66, 1.13, stone, shape="sphere")

    return dict(
        eave_m=low, plinth_m=.12, bay_m=4.0,
        colors=dict(wall=wall, trim=wall, plinth="#c9c5bb", roof="#a9a9a5", glass=glass, door=door, frame=frame, rail=rail, stone=stone),
        cornice=dict(height_m=.12), storeys=[], front=dict(bays_t_m=[]), facades=dict(left=dict(bays_m=[]), right=dict(bays_m=[]), back=dict(bays_m=[])),
        roof=dict(overhang_m=.06, parts=[dict(kind="flat", ridge_m=low)]), blocks=j.blocks)
