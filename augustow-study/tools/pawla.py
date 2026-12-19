"""Aleja Jana Pawla II: so far number 6, the timber house with a turret. Seen in Street View of August 2024 from four points of the avenue."""
from market import dates as _dates
from market import rail, writers

VIEW = {"name": "Google Street View, aleja Jana Pawła II, August 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
DATES = {"439609775": (1980, 2000, "timber storey with a turret and an eyebrow dormer over a stone-faced ground floor")}


def entries(h):
    out = []
    _, block = writers(out, DATES, VIEW, "Read off Street View")
    log, dark, stone, sheet, glass, frame = "#5c4538", "#43332a", "#a39c95", "#95a1aa", "#4a555b", "#2c211b"
    B = []

    def box(t0, t1, d0, d1, low, high, color, **more):
        B.append(dict(rect_m=[t0, t1, d0, d1], from_m=low, to_m=high, color=color, top=color, **more))

    def prism(plan, low, high, color, **more):
        ts, ds = zip(*plan)
        B.append(dict(rect_m=[min(ts), max(ts), min(ds), max(ds)], from_m=low, to_m=high, shape="prism", plan_m=[list(q) for q in plan], color=color, top=color, **more))

    def tent(plan, ridge, low, high, color=sheet):
        ts, ds = zip(*plan)
        B.append(dict(rect_m=[min(ts), max(ts), min(ds), max(ds)], from_m=low, to_m=high, shape="tent", plan_m=[list(q) for q in plan], ridge_m=[list(q) for q in ridge], color=dark, top=color))

    def window(a, b, low, high, columns, rows, out=.0):
        """A glazed window with bars on the straight wall from a to b (a to the left), seen from outside."""
        long = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5
        u = ((b[0] - a[0]) / long, (b[1] - a[1]) / long)
        n = (u[1], -u[0])

        def panel(s0, s1, y0, y1, near, far, color):
            prism([(a[0] + u[0] * s + n[0] * o, a[1] + u[1] * s + n[1] * o) for s, o in ((s0, near), (s1, near), (s1, far), (s0, far))], y0, y1, color)

        panel(-.08, long + .08, low - .08, high + .08, out - .02, out + .05, frame)
        panel(0, long, low, high, out, out + .07, glass)
        for k in range(1, columns):
            panel(long * k / columns - .025, long * k / columns + .025, low, high, out, out + .09, frame)
        for k in range(1, rows):
            y = low + (high - low) * k / rows
            panel(0, long, y - .025, y + .025, out, out + .09, frame)

    # ---- the turret, broken on plan, from the ground to its own roof
    bay = [(4.4, 3.2), (4.4, 1.3), (5.4, .05), (7.9, .05), (8.9, 1.3), (8.9, 3.2)]
    prism(bay, -.1, 2.25, stone)
    grown = [(4.28, 3.2), (4.28, 1.24), (5.34, -.08), (7.96, -.08), (9.02, 1.24), (9.02, 3.2)]
    prism(bay, 2.25, 8.05, log, pattern="timber")
    prism(grown, 2.25, 3.2, dark, pattern="timber_upright")
    prism([(3.95, 5.4), (3.95, 1.1), (5.2, -.45), (8.1, -.45), (9.35, 1.1), (9.35, 5.4)], 7.98, 8.08, dark)
    tent([(3.95, 6.2), (3.95, 1.1), (5.2, -.45), (8.1, -.45), (9.35, 1.1), (9.35, 6.2)], [(6.65, 1.5), (6.65, 6.2)], 8.06, 9.95)
    B.append(dict(rect_m=[5.75, 7.55, .75, 3.4], from_m=9.05, to_m=10.05, shape="gable", color=dark, top=sheet))
    for low, high, rows in ((6.3, 7.65, 2), (3.45, 4.9, 4)):
        window((5.75, .05), (7.55, .05), low, high, 2 if rows == 2 else 4, rows)
        for a, b in (((4.4, 1.3), (5.4, .05)), ((7.9, .05), (8.9, 1.3))):
            c = [(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k) for k in (.2, .8)]
            window(*c, low, high, 1 if rows == 2 else 2, rows)
    window((5.75, .05), (7.55, .05), .85, 1.7, 4, 2)

    # ---- the timber storey: a boarded belt below the windows, the same on three sides
    box(0, 4.4, 2.68, 2.8, 2.25, 3.2, dark, pattern="timber_upright")
    box(8.9, 13.1, 2.68, 2.8, 2.25, 3.2, dark, pattern="timber_upright")
    box(-.12, 0, 2.68, 12.3, 2.25, 3.2, dark, pattern="timber_upright")
    for a, b in ((2.0, 3.1), (10.2, 11.3)):
        window((a, 2.8), (b, 2.8), 3.4, 4.75, 2, 3)
    window((10.15, 2.8), (11.35, 2.8), .85, 1.7, 3, 2)
    for d in (6.2, 10.2):
        window((0, d + .55), (0, d - .55), 3.4, 4.75, 2, 3)
    window((0, 5.4), (0, 4.8), .9, 1.6, 1, 1)
    window((0, 3.9), (0, 3.4), .9, 1.6, 1, 1)
    # ---- the arched dormers on both ends, each with two leaning windows
    for t, way in ((-.5, 1), (13.6, -1)):
        for d, lean in ((6.75, 1), (8.65, -1)):
            for k in range(6):
                y, shift = 6.75 + .16 * k, lean * .05 * k
                a, b = d - .48 + shift, d + .48 + shift
                window(*(((t, b), (t, a)) if way == 1 else ((t, a), (t, b))), y + .02, y + .14, 2, 1)
    # ---- a gallery on posts along the right side, under its own lean-to roof
    box(13.1, 14.9, 3.2, 12.3, 2.15, 2.3, dark)
    for d in (3.25, 6.2, 9.2, 12.2):
        box(14.76, 14.9, d, d + .14, -.1, 4.8, dark)
    for k in range(46):
        d = 3.25 + k * .2
        box(14.86, 14.9, d, d + .13, 2.35, 3.2, log)
    for d in (3.2, 12.26):
        box(13.1, 14.9, d, d + .04, 2.35, 3.2, log, pattern="timber_upright")
    box(14.82, 14.92, 3.2, 12.3, 3.2, 3.28, dark)
    tent([(13.0, 2.2), (15.3, 2.2), (15.3, 12.8), (13.0, 12.8)], [(13.0, 2.2), (13.0, 12.8)], 4.75, 5.6)
    for a, b in ((4.6, 5.6), (10.0, 11.2)):
        window((13.1, a), (13.1, b), 3.3, 4.75, 2, 3)
    box(13.1, 13.16, 7.2, 8.2, 2.3, 4.5, frame)
    window((13.1, 4.2), (13.1, 4.9), .8, 1.8, 1, 1)
    # ---- the terrace behind
    B.extend(rail(.4, 12.5, 14.85, 2.3, color=dark))
    for t in (1.2, 4.6, 8.2, 11.0):
        window((t + 1.1, 12.3), (t, 12.3), 3.3, 4.75, 2, 3)
    for k in range(14):                                                     # the yellow flowers by the fence
        t, c = 2.6 + .62 * k, ("#d9b42c", "#c9a526", "#7d8a3a")[k % 3]
        B.append(dict(rect_m=[t, t + .95, -2.6 - .25 * (k % 2), -1.7], from_m=0, to_m=1.0 + .15 * (k % 3), shape="bush", color="#6f7f38", top=c))

    for k in range(15):                                                     # to the right a green hedge with white blossom
        t = 11.6 + .72 * k
        B.append(dict(rect_m=[t, t + 1.1, -2.9 + .2 * (k % 2), -1.7], from_m=0, to_m=1.35 + .2 * (k % 3), shape="bush", color="#4f6a34", top="#6d8548" if k % 3 else "#c9cfb4"))
    for k in range(12):                                                     # wooden posts of the wire fence
        box(1.6 + 1.9 * k, 1.68 + 1.9 * k, -3.1, -3.02, -.1, 1.25, "#8d8270")
    for y in (.45, .8, 1.15):
        box(1.6, 22.6, -3.07, -3.05, y, y + .02, "#7d7f7c")

    # ---- the ground floor is faced with broken stone: flat pieces of uneven size and tone in wavering courses
    tones = ("#8d8780", "#b3aca3", "#7f7972", "#a89a88", "#99948e", "#bcb4a8")

    def stones(a, b, holes=(), low=.12, high=2.2, seed=0):
        long = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5
        u = ((b[0] - a[0]) / long, (b[1] - a[1]) / long)
        n, rows = (u[1], -u[0]), 5
        for r in range(rows):
            y0, y1, s, k = low + (high - low) * r / rows, low + (high - low) * (r + 1) / rows, .05, 0
            while s < long - .25:
                mix = (seed * 31 + r * 17 + k * 29 + r * k * 7) % 23
                wide, trim, k = .42 + .03 * mix, .02 + .012 * (mix % 5), k + 1
                e = min(s + wide, long - .04)
                if not any(h0 < e and s < h1 and g0 < y1 and y0 < g1 for h0, h1, g0, g1 in holes):
                    prism([(a[0] + u[0] * q + n[0] * o, a[1] + u[1] * q + n[1] * o) for q, o in ((s, 0), (e - .05, 0), (e - .05, .045), (s, .045))], y0 + trim, y1 - .03 - trim / 2, tones[mix % 6])
                s = e
    stones((0, 2.78), (4.4, 2.78), seed=1)
    stones((8.9, 2.78), (13.1, 2.78), [(1.15, 2.55, .7, 1.8)], seed=2)
    stones((4.4, 1.3), (5.4, .05), seed=3)
    stones((5.4, .05), (7.9, .05), [(.25, 2.25, .75, 1.8)], seed=4)
    stones((7.9, .05), (8.9, 1.3), seed=5)
    stones((-.02, 12.3), (-.02, 2.8), [(6.8, 7.6, .8, 1.7), (8.3, 9.0, .8, 1.7)], seed=6)
    stones((13.12, 2.8), (13.12, 12.3), [(1.3, 2.2, .7, 1.9)], seed=7)

    block("439609775", "Dom z wieżyczką, al. Jana Pawła II 6",
          "a house of dark logs over a ground floor faced with stone, under a steep sheet-metal roof hipped on every side with small gables at the ridge. A turret broken on plan stands in the middle of the front, "
          "glazed all round at the top; the ends carry arched eyebrow dormers with two leaning windows, and a gallery on posts runs along the right side. Local knowledge, told to this project: people call it the Moomin house. "
          "Plan, eaves and ridges measured on the 0.5 m height model (ridge 11.5 m, turret 9.9 m). Seen: the front and the left side, the right side obliquely, with its eyebrow dormer and gallery.",
          anchors={"front": [22.9611602, 53.8507752]},
          colors=dict(wall=log, roof=sheet, gable=dark, trim=dark, frame=frame, glass=glass, plinth=stone, base=stone, sheet=sheet, accent=log),
          bodies=[dict(rect_m=[0, 13.1, 2.8, 12.3], height_m=6.3, plinth_m=.2, color=log, pattern="timber"), dict(rect_m=[.4, 12.5, 12.2, 14.9], height_m=2.25, plinth_m=.2, color=stone)],
          outline_m=[[0, 13.1, 2.8, 12.3], [.4, 12.5, 12.2, 14.9]], stacks=[],
          paint=[],
          roofs=[dict(kind="hip", ridge="parallel", rect_m=[0, 13.1, 2.8, 12.3], eave_m=6.4, ridge_m=11.5, overhang_m=1.15, color=sheet),
                 dict(kind="gable", ridge="parallel", rect_m=[2.7, 10.4, 5.05, 10.05], eave_m=8.86, ridge_m=11.55, overhang_m=0, verge_m=.2, color=sheet, gable=dark),
                 dict(kind="barrel", ridge="parallel", rect_m=[-.5, 13.6, 4.9, 10.5], eave_m=6.3, ridge_m=8.55, overhang_m=.35, verge_m=.45, color=sheet, gable=log)],
          blocks=[dict(rect_m=[-.02, 13.12, 2.78, 12.32], from_m=-.1, to_m=2.25, color=stone, top=stone), *B,
                  *(dict(rect_m=[t, t + w, d, d + .75], from_m=8.5, to_m=y, color="#b5ada3", top="#8f8880") for t, w, d, y in ((2.9, .8, 9.2, 12.5), (8.0, .8, 6.0, 12.3)))])
    return out


def dates():
    return _dates(DATES)
