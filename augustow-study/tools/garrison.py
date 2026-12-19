"""The garrison church of Saint Nicholas in the barracks as it stood before its domes came down.

Plan: the mapped outline (the walls are the same today). Everything above the eaves: measured on two photographs, a German glass
negative of 1916 (side, dome and bell tower whole), a German postcard (entrance front) and a field mass of 1922 (apse end, close),
scaled by the eaves of 8.2 m known from the surface model. All were looked at, not copied.
"""
import math

from rajgrodzka import Pen

WAY = "245272553"
BRICK, LIGHT, SHADE, TIN, GLASS, IRON = "#c7b283", "#d6c397", "#a68f60", "#97a09c", "#46525a", "#4c4a45"
B = dict(pattern="brick")
CROSS = dict(height_m=2.7, color="#b9a15a", radius_m=.06, cross=True)
MID = 9.8                                                        # the axis


def plate(P, a, b, outline, color, out, back=0.0, top=None, **more):
    """An upright plate on the wall from a to b; its outline is given in metres along the wall and heights."""
    long = math.dist(a, b)
    u = ((b[0] - a[0]) / long, (b[1] - a[1]) / long)
    spots = [(a[0] + u[0] * s + u[1] * o, a[1] + u[1] * s - u[0] * o) for s, _ in outline for o in (back, out)]
    ts, ds, ys = [t for t, _ in spots], [d for _, d in spots], [y for _, y in outline]
    P.box(min(ts), max(ts), min(ds), max(ds), min(ys), max(ys), color, top, shape="panel", line_m=[list(a), list(b)],
          outline_m=[[round(s, 3), round(y, 3)] for s, y in outline], reach_m=[back, out], **more)


def arch(P, a, b, mid, half, low, color, out, back=0.0, keel=.28, rows=7, **more):
    """A round gable, drawn up to the small point of a kokoshnik when `keel` is given."""
    steps = 10 if half < .7 else 14
    curve = []
    for k in range(steps + 1):
        x, y = half * math.cos(math.pi * k / steps), half * math.sin(math.pi * k / steps)
        curve.append((mid + x, low + y + half * keel * max(0.0, 1 - abs(x) / (half * .45))))
    plate(P, a, b, curve, color, out, back, **more)


def window(P, a, b, mid, wide, low, high, out=0.0, glass=GLASS, bars=True):
    """A round-headed window: a brick frame, the pane and its bars; `high` is where the arch springs."""
    P.on(a, b, mid - wide / 2 - .2, mid + wide / 2 + .2, low - .12, high, LIGHT, out + .07)
    arch(P, a, b, mid, wide / 2 + .2, high, LIGHT, out + .07, rows=5, keel=.2)
    P.on(a, b, mid - wide / 2, mid + wide / 2, low, high, glass, out + .1)
    arch(P, a, b, mid, wide / 2, high, glass, out + .1, rows=5, keel=0.02)
    if bars:
        P.on(a, b, mid - .03, mid + .03, low, high + wide * .4, "#e6dfcc", out + .12)
        for k in range(3):
            y = low + (high - low) * (k + 1) / 3
            P.on(a, b, mid - wide / 2, mid + wide / 2, y - .03, y + .03, "#e6dfcc", out + .12)


def octagon(t, d, across):
    h, a = across / 2, across / 2 * math.tan(math.pi / 8)
    ring = [(-a, -h), (a, -h), (h, -a), (h, a), (a, h), (-a, h), (-h, a), (-h, -a)]
    ring = [(t + x, d + y) for x, y in ring]
    return [(ring[k], ring[(k + 1) % 8]) for k in range(8)], 2 * a


def church():
    P = Pen()
    left, right = ((1.1, 31.7), (1.1, 1.0)), ((18.3, 1.0), (18.3, 31.7))
    sides = ((left, lambda d: 31.7 - d), (right, lambda d: d - 1.0))
    for wall, at in sides:
        P.on(*wall, 0, 30.7, 7.35, 7.6, LIGHT, .1, **B)
        P.on(*wall, 0, 30.7, 7.75, 8.2, LIGHT, .3, **B)
        P.on(*wall, 0, 30.7, 2.0, 2.15, SHADE, .07, **B)
        for k in range(38):                                      # the toothed brick course under the eaves
            P.on(*wall, .3 + k * .8, .62 + k * .8, 7.55, 7.78, SHADE, .2)
        for d in (1.5, 6.9, 11.8, 16.6, 22.0, 26.7, 31.2):
            P.on(*wall, at(d) - .35, at(d) + .35, 0, 7.75, LIGHT, .16, **B)
        for d in (4.2, 9.35, 14.2, 24.4, 29.0):
            s = at(d)
            P.on(*wall, s - .95, s + .95, 1.95, 5.6, LIGHT, .1, **B)
            arch(P, *wall, s, .95, 5.6, LIGHT, .1, rows=6, keel=.35)
            arch(P, *wall, s, .6, 5.6, SHADE, .13, rows=5, keel=.25)
            P.on(*wall, s - .55, s + .55, 2.3, 5.0, GLASS, .14)
            P.on(*wall, s - .03, s + .03, 2.3, 5.0, "#e6dfcc", .16)
            for y in (3.2, 4.1):
                P.on(*wall, s - .55, s + .55, y, y + .06, "#e6dfcc", .16)
        for d in (11.8, 26.7):                                   # small round gables on the eaves
            arch(P, *wall, at(d), .95, 8.2, LIGHT, .25, -1.2, top=TIN)
            arch(P, *wall, at(d), .6, 8.2, SHADE, .28, rows=5, keel=0)
        s = at(19.25)                                            # the great round gable above the side door, with a cross
        P.on(*wall, s - 3.0, s + 3.0, 7.75, 8.5, BRICK, .35, -3.0, top=TIN, **B)
        arch(P, *wall, s, 3.0, 8.5, TIN, .3, -3.6, rows=12, keel=.12)
        for r, tint, out in ((2.8, LIGHT, .36), (2.35, BRICK, .4), (1.75, LIGHT, .44), (1.35, SHADE, .47)):
            arch(P, *wall, s, r, 8.5, tint, out, .25, rows=10, keel=.12)
        for x, w in ((-.75, .5), (0, .6), (.75, .5)):
            arch(P, *wall, s + x, w / 2, 9.3, LIGHT, .5, .3, rows=4)
        P.on(*wall, s - .04, s + .04, 11.8, 13.5, IRON, .04, -.04)
        P.on(*wall, s - .45, s + .45, 12.8, 12.88, IRON, .04, -.04)
    # Side porches: a pointed gable with the arched door.
    for a, b in (((0, 21.6), (0, 16.9)), ((19.4, 16.9), (19.4, 21.6))):
        P.on(a, b, 1.15, 3.55, 0, 2.9, LIGHT, .12, **B)
        arch(P, a, b, 2.35, 1.2, 2.9, LIGHT, .12, keel=.2)
        P.on(a, b, 1.5, 3.2, 0, 2.9, "#5e3a2a", .16)
        arch(P, a, b, 2.35, .85, 2.9, "#5e3a2a", .16, keel=0)
        P.on(a, b, 2.33, 2.37, 0, 3.6, "#3d251a", .18)
        for x in (.35, 4.35):
            P.on(a, b, x - .35, x + .35, 0, 5.0, LIGHT, .1, **B)
        x0, x1 = sorted((a[0], a[0] + (-1.2 if a[0] == 0 else 1.2)))
        for k in range(3):
            P.box(x0 + (.35 * k if a[0] == 0 else 0), x1 - (0 if a[0] == 0 else .35 * k), 17.6, 20.9, -.3, .15 + .15 * k, "#9d9a90")
    # The square body under the dome: a heavy brick cornice and blind arches above it.
    t0, t1, d0, d1 = 5.7, 13.9, 30.8, 39.0
    for a, b, span in (((t1, d1), (t0, d1), 8.2), ((t0, d1), (t0, d0), 8.2), ((t1, d0), (t1, d1), 8.2)):
        P.on(a, b, -.3, span + .3, 8.0, 8.35, LIGHT, .42, **B)
        P.on(a, b, -.1, span + .1, 7.3, 7.5, LIGHT, .12, **B)
        for k in range(12):
            P.on(a, b, .1 + k * .68, .45 + k * .68, 7.6, 8.0, LIGHT, .26)
        P.on(a, b, -.3, span + .3, 10.35, 10.65, LIGHT, .38, top=TIN)
        for mid, r in ((1.55, 1.1), (4.1, 1.4), (6.65, 1.1)):
            arch(P, a, b, mid, r, 8.4, LIGHT, .14, keel=.1 if r < 1.3 else .2)
            arch(P, a, b, mid, r * .68, 8.4, BRICK, .17, keel=0)
    # The drum: eight windows between half-columns, each under a pointed arch, then a row of round gables.
    walls, span = octagon(MID, 35.0, 7.7)
    for a, b in walls:
        m = span / 2
        window(P, a, b, m, 1.15, 12.3, 14.3, .06)
        arch(P, a, b, m, 1.1, 14.35, LIGHT, .16, rows=6, keel=.2)
        window(P, a, b, m, 1.15, 12.3, 14.3, .12)
        for x in (m - 1.0, m + 1.0):
            P.on(a, b, x - .16, x + .16, 11.9, 14.4, LIGHT, .24)
            P.on(a, b, x - .24, x + .24, 14.15, 14.45, LIGHT, .3)
            P.on(a, b, x - .24, x + .24, 11.6, 11.95, LIGHT, .3)
        P.on(a, b, -.1, span + .1, 16.05, 16.3, SHADE, .16)
        P.on(a, b, -.2, span + .2, 16.3, 16.65, LIGHT, .42, top=TIN)
        arch(P, a, b, m, 1.45, 16.65, LIGHT, .12, -.5, rows=7, keel=.12, top=TIN)
        arch(P, a, b, m, 1.0, 16.65, SHADE, .16, rows=6, keel=.1)
    # The bell tower: an open octagon under a steep tent with four small windows.
    walls, span = octagon(MID, 4.4, 5.3)
    for k, (a, b) in enumerate(walls):
        m = span / 2
        P.on(a, b, -.05, span + .05, 11.6, 11.8, LIGHT, .12, **B)
        P.on(a, b, -.08, span + .08, 13.1, 13.45, LIGHT, .2, top=TIN)
        P.on(a, b, m - .5, m + .5, 13.6, 15.7, "#3b3a37", .05)
        arch(P, a, b, m, .5, 15.7, "#3b3a37", .05, rows=5, keel=0)
        for x in (0, span):
            P.on(a, b, x - .42, x + .42, 13.45, 15.6, LIGHT, .12, **B)
            P.on(a, b, x - .5, x + .5, 15.4, 15.65, LIGHT, .2)
        for r, r2 in ((1.12, .8),):                               # the pointed arch above each opening
            for q in range(10):
                (c0, s0), (c1, s1) = ((math.cos(v), math.sin(v)) for v in (math.pi * q / 10, math.pi * (q + 1) / 10))
                tip = [.48 * max(0, 1 - abs(c) / .45) for c in (c0, c1)]
                plate(P, a, b, [(m + r2 * c0, 15.65 + r2 * s0), (m + r * c0, 15.65 + r * s0 + tip[0]), (m + r * c1, 15.65 + r * s1 + tip[1]), (m + r2 * c1, 15.65 + r2 * s1)],
                      LIGHT, .16, -.35)
        if k % 2 == 0:
            P.on(a, b, m - .48, m + .48, 18.6, 20.1, TIN, -.35, -1.5)
            arch(P, a, b, m, .48, 20.1, TIN, -.35, -1.8, rows=5, keel=.2)
            P.on(a, b, m - .25, m + .25, 18.9, 20.0, "#2f2f2d", -.31, -.4)
    for a, b in (((7.0, 1.4), (12.6, 1.4)), ((7.0, 7.0), (7.0, 1.4)), ((12.6, 1.4), (12.6, 7.0))):      # three lights in the square tier
        P.on(a, b, -.1, 5.7, 10.3, 10.7, LIGHT, .28, **B)
        for m in (1.5, 2.8, 4.1):
            window(P, a, b, m, .75, 8.5 if a != (12.6, 1.4) or b != (12.6, 7.0) else 8.6, 9.5, bars=False)
    # A row of small round gables on the parapet of the front and round its corners.
    for a, b, n, start in (((1.1, 1.0), (18.3, 1.0), 12, .75), ((18.3, 1.0), (18.3, 31.7), 4, .75), ((1.1, 31.7), (1.1, 1.0), 4, 25.7)):
        for k in range(n):
            m = start + k * 1.43
            arch(P, a, b, m, .68, 8.2, LIGHT, .25, -.4, rows=5, keel=.05, top=TIN)
            arch(P, a, b, m, .42, 8.2, SHADE, .28, rows=4, keel=0)
    # Piers with little gabled heads; the one at the right-hand front corner carries an onion and a cross.
    for t, d in ((2.0, 30.8), (17.4, 30.8), (1.9, 1.8), (17.5, 7.4)):
        P.box(t - .6, t + .6, d - .6, d + .6, 8.0, 9.9, BRICK, **B)
        P.box(t - .75, t + .75, d - .75, d + .75, 9.9, 10.15, LIGHT, TIN)
        for a, b in (((t - .6, d + .6), (t - .6, d - .6)), ((t + .6, d - .6), (t + .6, d + .6)), ((t + .6, d + .6), (t - .6, d + .6)), ((t - .6, d - .6), (t + .6, d - .6))):
            arch(P, a, b, .6, .55, 10.15, LIGHT, .08, -.25, rows=4, keel=.25)
        P.box(t - .33, t + .33, d - .33, d + .33, 10.1, 11.2, TIN)
    P.box(16.5, 18.2, 1.1, 2.8, 8.0, 10.0, BRICK, **B)
    P.box(16.35, 18.35, .95, 2.95, 10.0, 10.25, LIGHT, TIN)
    # The front: the mapped porch with the door, two windows.
    front = ((1.1, 1.0), (18.3, 1.0))
    P.on(*front, -.2, 17.4, 7.75, 8.2, LIGHT, .3, **B)
    for t in (4.1, 15.3):
        s = t - 1.1
        P.on(*front, s - .95, s + .95, 1.95, 5.6, LIGHT, .1, **B)
        arch(P, *front, s, .95, 5.6, LIGHT, .1, rows=6, keel=.35)
        arch(P, *front, s, .6, 5.6, SHADE, .13, rows=5, keel=.25)
        P.on(*front, s - .55, s + .55, 2.3, 5.0, GLASS, .14)
        P.on(*front, s - .03, s + .03, 2.3, 5.0, "#e6dfcc", .16)
    for t in (1.45, 17.95):
        P.on(*front, t - 1.45, t - .75, 0, 7.75, LIGHT, .16, **B)
    door = ((7.2, 0), (12.1, 0))
    P.on(*door, 1.2, 3.7, .1, 3.1, LIGHT, .12, **B)
    arch(P, *door, 2.45, 1.25, 3.1, LIGHT, .12, keel=.2)
    P.on(*door, 1.55, 3.35, .1, 3.1, "#5e3a2a", .16)
    arch(P, *door, 2.45, .9, 3.1, "#5e3a2a", .16, keel=0)
    for k in range(3):
        P.box(7.6, 11.7, -1.3 + .35 * k, .1, -.3, .15 + .15 * k, "#9d9a90")
    # The apse: five sides, two windows and a blind arch between them.
    plan = [(7.2, 38.9), (12.4, 38.9), (12.4, 40.1), (10.9, 41.6), (8.8, 41.6), (7.2, 40.1)]
    P.solid("prism", plan, -1.0, 5.0, BRICK, **B)
    P.solid("prism", [(6.9, 38.9), (12.7, 38.9), (12.7, 40.25), (11.05, 41.9), (8.65, 41.9), (6.9, 40.25)], 5.0, 5.3, LIGHT, TIN)
    P.solid("tent", [(6.9, 38.9), (12.7, 38.9), (12.7, 40.25), (11.05, 41.9), (8.65, 41.9), (6.9, 40.25)], 5.3, 6.9, TIN, ridge_m=[[MID, 39.05]])
    for a, b, blind in (((12.4, 40.1), (10.9, 41.6), False), ((10.9, 41.6), (8.8, 41.6), True), ((8.8, 41.6), (7.2, 40.1), False)):
        s = math.dist(a, b) / 2
        window(P, a, b, s, .9, 1.4, 3.1, glass=BRICK if blind else GLASS, bars=not blind)
    for a, b in (((13.9, 37.4), (17.5, 37.4)), ((2.1, 37.4), (5.7, 37.4))):   # the two low side rooms
        window(P, b, a, 1.8, 1.1, 1.4, 3.2)
        P.on(b, a, -.2, 3.8, 4.5, 4.8, LIGHT, .25)
    for a, b in (((2.1, 37.4), (2.1, 31.8)), ((17.5, 31.8), (17.5, 37.4))):
        window(P, a, b, 3.0, .9, 1.4, 3.2)
        P.on(a, b, -.2, 5.7, 4.5, 4.8, LIGHT, .25)
    body = lambda rect, high, **m: dict(rect_m=rect, height_m=high, color=BRICK, plinth_m=.8, **B, **m)  # noqa: E731
    nave, side = [1.1, 18.3, 1.0, 31.7], dict(color=TIN, gable=BRICK, pattern="brick")
    return dict(
        front_at="front", base_m=.3,
        colors=dict(wall=BRICK, roof=TIN, trim=LIGHT, glass=GLASS, sheet=TIN, plinth="#857f76", base=BRICK, door="#5e3a2a", frame="#e6dfcc", accent=LIGHT, rail=IRON),
        outline_m=[nave, [5.7, 13.9, 30.8, 39.0], [2.1, 5.8, 31.6, 37.4], [13.8, 17.5, 31.6, 37.4], [0, 1.2, 16.9, 21.6], [18.2, 19.4, 16.9, 21.6], [7.2, 12.1, 0, 1.1]],
        bodies=[body(nave, 8.2), body([5.7, 13.9, 30.8, 39.0], 10.6), body([MID - 3.85, MID + 3.85, 31.15, 38.85], 16.6, octagon=True),
                body([7.0, 12.6, 1.4, 7.0], 10.7), body([MID - 2.65, MID + 2.65, 1.75, 7.05], 13.4, octagon=True), body([2.1, 5.8, 31.6, 37.4], 4.7), body([13.8, 17.5, 31.6, 37.4], 4.7),
                body([0, 1.2, 16.9, 21.6], 4.9), body([18.2, 19.4, 16.9, 21.6], 4.9), body([7.2, 12.1, 0, 1.1], 5.2)],
        roofs=[dict(rect_m=nave, kind="hip", ridge="perpendicular", eave_m=8.2, ridge_m=11.6, overhang_m=.35, **side),
               dict(rect_m=[1.1, 18.3, 14, 31.7], kind="gable", ridge="perpendicular", eave_m=8.2, ridge_m=11.6, overhang_m=.35, verge_m=.1, **side),
               dict(rect_m=[5.7, 13.9, 30.8, 39.0], kind="hip", eave_m=10.6, ridge_m=12.2, overhang_m=.4, **side),
               dict(rect_m=[7.0, 12.6, 1.4, 7.0], kind="hip", eave_m=10.75, ridge_m=12.6, overhang_m=.4, **side),
               dict(rect_m=[2.1, 5.8, 31.6, 37.4], kind="hip", ridge="perpendicular", eave_m=4.8, ridge_m=6.2, overhang_m=.3, **side),
               dict(rect_m=[13.8, 17.5, 31.6, 37.4], kind="hip", ridge="perpendicular", eave_m=4.8, ridge_m=6.2, overhang_m=.3, **side),
               dict(rect_m=[0, 2.4, 16.9, 21.6], kind="gable", eave_m=4.9, ridge_m=7.5, overhang_m=.25, verge_m=.2, **dict(side, ridge="parallel")),
               dict(rect_m=[17.0, 19.4, 16.9, 21.6], kind="gable", eave_m=4.9, ridge_m=7.5, overhang_m=.25, verge_m=.2, **dict(side, ridge="parallel")),
               dict(rect_m=[7.2, 12.1, 0, 2.4], kind="gable", ridge="perpendicular", eave_m=5.2, ridge_m=8.0, overhang_m=.25, verge_m=.2, **side)],
        stacks=[], blocks=P.blocks,
        caps=[dict(t_m=MID, d_m=35.0, base_m=17.0, width_m=7.4, height_m=9.2, kind="onion", color=TIN),
              dict(t_m=MID, d_m=35.0, base_m=22.4, width_m=1.9, height_m=1.1, kind="spire", octagon=True, top_m=1.7, overhang_m=0, color=TIN),
              dict(t_m=MID, d_m=35.0, base_m=23.5, width_m=1.35, height_m=1.8, kind="spire", octagon=True, top_m=1.2, overhang_m=0, color=TIN),
              dict(t_m=MID, d_m=35.0, base_m=25.0, width_m=2.2, height_m=3.1, kind="onion", color=TIN, finial=CROSS),
              dict(t_m=MID, d_m=4.4, base_m=13.4, width_m=4.4, height_m=.01, drum_m=3.9, drum_color="#3b3a37", octagon=True, kind="spire", color=TIN),
              dict(t_m=MID, d_m=4.4, base_m=16.6, width_m=5.1, height_m=8.1, octagon=True, kind="spire", top_m=.95, overhang_m=.1, color=TIN),
              dict(t_m=MID, d_m=4.4, base_m=24.7, width_m=.95, height_m=1.8, octagon=True, kind="spire", top_m=.8, overhang_m=.1, color=TIN),
              dict(t_m=MID, d_m=4.4, base_m=26.3, width_m=1.65, height_m=2.8, kind="onion", color=TIN, finial=CROSS),
              dict(t_m=17.35, d_m=1.95, base_m=10.25, width_m=1.75, height_m=3.4, kind="onion", color=TIN, finial=dict(CROSS, height_m=1.9))])


NAME = "Cerkiew garnizonowa św. Mikołaja (dziś kościół Matki Bożej Częstochowskiej)"
EVIDENCE = ("Plan from the mapped outline of today's church, whose walls are the same. Dome, bell tower, gables and cornices measured on three photographs: a German glass "
            "negative of 1916, seen from the side, a German postcard captioned Garnisonkirche Augustow, seen from the entrance, and a field mass of the 1st Krechowce Uhlans in 1922, seen from the apse; scale from the eaves of 8.2 m. "
            "Colours are estimated from the brick of today.")
SOURCES = [dict(name="Glass negative BS N 17 17/2-0962 (visual reference only)", url="https://www.gda.bayern.de/", license="Looked at, not copied", date="2026-12-19", status="Observed"),
           dict(name="Field mass by the garrison church, 1922, Polona F.95828/III (visual reference only)", url="https://polona.pl/", license="Looked at, not copied", date="2026-12-19", status="Observed")]
