"""Two corner houses on ulica Wojska Polskiego by the market square, drawn anew side by side with the photographs: 2A on the
corner of Żabia and 8 on the corner of Jonkajtysa. Both were read off Street View of September 2024 (no. 8 also of September
2017): the pixels of every opening were measured from cameras fitted to the mapped corners, so the places are good to about
0.2 m. Eaves, ridges and slopes come from the GUGiK surface model.

The walls above the ground floor do not follow the mapped outline (one hangs over a recessed entrance, the other over a
porch), so the outline carries the ground floor only (an annexe over the whole of it) and the rest is composed of blocks.
Walls are named by two points of the street frame, the left one first as seen from outside."""
from math import cos, hypot, pi, sin

from market import dates as _dates
from market import writers
from schematy8 import slab, view
from schematy11 import on
from schematy12 import bare, unlined, wedge
from schematy13 import face
from schematy15 import body, pitch

DATES = {"244868315": (1840, 1900, "low classicising house beside a pavilion with a gable, one half of a symmetrical row"), "245869499": (1985, 2002, "corner house with plastered gables and a cut corner"),
         "245870195": (2012, 2017, "new corner house of smooth plaster, its corner cut under a gable of its own"),
         "245869498": (1998, 2008, "corner house of three storeys with arched gables and porches on piers")}


def dates():
    return _dates(DATES)


def prism(plan, y0, y1, color, **more):
    """An upright solid on a convex plan of (t, d) points."""
    t, d = [p[0] for p in plan], [p[1] for p in plan]
    return slab(min(t), max(t), min(d), max(d), y0, y1, color, shape="prism", plan_m=[[round(a, 3), round(b, 3)] for a, b in plan], **more)


def spire(plan, ridge, y0, y1, color, **more):
    """A roof rising from a convex plan to a point or a ridge of two."""
    t, d = [p[0] for p in plan], [p[1] for p in plan]
    return slab(min(t), max(t), min(d), max(d), y0, y1, color, shape="tent", plan_m=[[round(a, 3), round(b, 3)] for a, b in plan], ridge_m=[list(p) for p in ridge], **more)


def ceiling(t0, t1, d0, d1, y, color):
    """The underside of something that hangs over the street: a thin plate with both faces."""
    return slab(t0, t1, d0, d1, y - .03, y, color, shape="loft", axis="y", ends_m=[[t0, t1, d0, d1]] * 2)


def along(line, *, inward=0.0):
    """A point `s` metres along a wall and `i` metres behind it."""
    (ax, ad), (bx, bd) = line
    n = hypot(bx - ax, bd - ad)
    ux, ud = (bx - ax) / n, (bd - ad) / n
    return lambda s, i=0.0: (ax + ux * s - ud * (i + inward), ad + ud * s + ux * (i + inward))


def glazed(line, s0, s1, y0, y1, frame, glass, cols=1, bars=(), out=.05, rim=.07):
    """A window filling s0..s1: a frame, the pane before it, uprights between `cols` lights and level bars at the given heights."""
    parts = [on(line, s0, s1, y0, y1, frame, out=out, near=out - .05), on(line, s0 + rim, s1 - rim, y0 + rim, y1 - rim, glass, out=out + .015, near=out - .03)]
    parts += [on(line, s0 + (s1 - s0) * k / cols - .035, s0 + (s1 - s0) * k / cols + .035, y0 + rim, y1 - rim, frame, out=out + .035, near=out) for k in range(1, cols)]
    return parts + [on(line, s0 + rim, s1 - rim, y - .035, y + .035, frame, out=out + .03, near=out) for y in bars]


def railing(line, s0, s1, y, color, high=.9, out=.16, step=.13):
    """A steel railing hung before a tall window: two level tubes between ends turned to the wall, and thin uprights."""
    parts = [on(line, s0, s1, y + v, y + v + .04, color, out=out, near=out - .04) for v in (.1, high - .04)]
    n = max(2, round((s1 - s0) / step))
    parts += [on(line, s0 + (s1 - s0) * k / n - .009, s0 + (s1 - s0) * k / n + .009, y + .14, y + high - .04, color, out=out - .01, near=out - .028) for k in range(n + 1)]
    return parts + [on(line, s - .02, s + .02, y + v, y + v + .04, color, out=out, near=0) for s in (s0 + .02, s1 - .02) for v in (.1, high - .04)]


def pipe(line, s, y0, y1, color, out=.12, w=.1):
    return on(line, s - w / 2, s + w / 2, y0, y1, color, out=out, near=out - w)


def pharmacy(town):
    """Wojska Polskiego 2A. Frame: t along Wojska Polskiego from the crossing, d away from it."""
    wall, band, frame, glass, sheet, foot = "#e6e4de", "#a39d95", "#42474c", "#56646d", "#454c52", "#8d8a84"
    W, D, m, eave, ridge = 15.35, 11.9, 5.95, 8.55, 13.7
    cut, left, front, right, back = ((0, 4.9), (5.6, 0)), ((0, D), (0, 4.9)), ((5.6, 0), (W, 0)), ((W, 0), (W, D)), ((W, D), (0, D))
    C = along(cut)
    long = hypot(5.6, 4.9)
    upper = [(0, 4.9), (5.6, 0), (W, 0), (W, D), (0, D)]
    b = [prism(upper, 3.2, eave, wall)]
    b += [spire([(.24, 5.0), (5.9, .05), (5.62, 2.95), (3.14, 4.95)], [(3.6, 3.0)], 3.17, 3.24, wall)]                # the soffit over the entrance
    b += [slab(12.7, W, 9.4, D, 2.6, 3.21, wall), ceiling(12.7, W, 9.4, D, 2.6, wall)]                               # the porch in the yard corner
    # The tall strips: two windows one above the other in one taupe frame, a plain panel between them.
    for line, cols, up, low in ((front, (2.08, 4.82, 7.57), (5.12, 7.05), (.84, 3.2)), (left, (2.35, 5.0), (4.98, 6.8), (.98, 3.18))):
        for s in cols:
            b += [on(line, s - .63, s + .63, low[0] - .07, up[1] + .12, band, out=.05, near=0), on(line, s - .52, s + .52, low[0], up[1] + .01, "#dddad3", out=.062, near=.02)]
            for y0, y1 in (up, low):
                b += glazed(line, s - .52, s + .52, y0, y1, frame, glass, out=.075)
    # The cut corner: a gable of its own over the whole width, a tall window of three lights under it.
    peak = 3.78
    b += [prism([C(0), C(long), C(long, 1.5), C(0, 1.5)], eave - .2, 9.36, wall)]
    b += [face(cut, [(0, 9.1), (long, 9.1), (long, 9.42), (peak, 12.0), (0, 9.32)], wall, out=.004, near=-.25)]
    b += [spire([C(-.06, .02), C(long + .06, .02), C(long + .06, 3.3), C(-.06, 3.3)], [C(peak, .02), C(peak, 3.3)], 9.36, 12.08, sheet)]
    for q in ([(-.1, 9.27), (peak, 11.95), (peak, 12.14), (-.1, 9.46)], [(peak, 11.95), (long + .1, 9.3), (long + .1, 9.49), (peak, 12.14)]):
        b += [face(cut, q, sheet, out=.12, near=-.3), face(cut, [(s, y - .13) for s, y in q[:2]] + [(s, y - .13) for s, y in q[2:]], band, out=.07, near=-.05)]
    b += [on(cut, 2.57, 5.34, 4.8, 9.53, band, out=.05, near=0)]
    b += glazed(cut, 2.7, 5.2, 4.93, 9.4, frame, glass, 3, (6.98, 7.28), out=.07) + [on(cut, 2.77, 5.13, 7.03, 7.23, "#4c5a70", out=.092, near=.05)]
    b += [on(cut, 3.53 + .07, 4.37 - .07, y0, y1, "#5f6e78", out=.09, near=.05) for y0, y1 in ((5.1, 6.85), (7.4, 9.2))]        # the opening leaves of the middle light
    # The recess under it: a blind wall beside the pavement, the glazed doors at the back, a round post, a bent wall of glass.
    b += [prism([(.45, 4.87), (5.95, .06), (5.6, 2.9), (3.2, 4.87)], -.2, .13, "#b9b4aa")]
    doors = ((3.14, 4.86), (5.56, 2.95))
    b += glazed(doors, .02, 3.06, .13, 3.17, frame, glass, 1, (), out=.03)
    b += [on(doors, .02, 3.06, 2.4, 2.55, frame, out=.06, near=0)] + [on(doors, s - .04, s + .04, .13, 3.17, frame, out=.065, near=0) for s in (.75, 2.3)]
    b += [on(doors, .8, 2.25, .15, 2.4, "#2e3336", out=.05, near=0), on(doors, 1.85, 2.25, .15, 2.4, glass, out=.07, near=.04), on(doors, 1.5, 1.54, .15, 2.4, frame, out=.07, near=.04)]
    for p, q in (((5.56, 2.95), (5.07, 1.91)), ((5.07, 1.91), (5.14, .81)), ((5.14, .81), (6.02, .11))):
        n = hypot(q[0] - p[0], q[1] - p[1])
        b += glazed((p, q), 0, n, .13, 3.17, frame, glass, out=.03, rim=.05) + [on((p, q), .05, n - .05, y, y + .16, "#7d8789", out=.05, near=.02) for y in (1.0, 1.35, 1.7)]
    t, d = C(2.45, .28)
    b += [slab(t - .16, t + .16, d - .16, d + .16, 0, 3.2, "#85898d", shape="column")]
    b += [on(front, 0, W - 5.6, -.2, .32, foot, out=.03, near=0), on(left, 0, 7.0, -.2, .3, foot, out=.03, near=0), on(right, 0, 9.4, -.2, .34, foot, out=.03, near=0),
          on(back, 2.65, W, -.2, .3, foot, out=.03, near=0)]
    # The roof: hipped to the crossing, gabled to the square, of dark sheet with standing seams.
    k, h = (ridge - eave) / m, 5.7
    lip = lambda v: eave - k * v  # noqa: E731
    b += [spire([(-.15, 5.25), (h, .07), (h, D + .12), (-.15, D + .12)], [(h, m)], lip(.12), ridge, sheet)]
    seam = "#383f45"
    for i in range(1, 17):
        t = h + (W + .1 - h) * i / 16 - .3
        b += [wedge(t - .015, t + .015, 0, m, eave - .1, eave + .04, ridge + .03, seam), wedge(t - .015, t + .015, m, D, eave - .1, ridge + .03, eave + .04, seam)]
    for i in range(1, 9):
        t = h * i / 9
        end = D - t * m / h
        b += [wedge(t - .015, t + .015, end, D, eave - .1, eave + k * (D - end) + .03, eave + .03, seam)]
        q = 5.3 + (D - 5.3) * i / 9
        reach = h * min(q, D - q) / m - .06
        b += [wedge(0, reach, q - .015, q + .015, eave - .1, eave + .035, eave + (ridge - eave) * reach / h + .035, seam, "t")]
    gutter = "#2f3438"
    b += [slab(5.65, W, -.2, -.02, eave - .22, eave - .02, gutter), slab(-.2, -.02, 5.0, D, eave - .22, eave - .02, gutter), slab(0, W, D + .02, D + .2, eave - .22, eave - .02, gutter)]
    b += [slab(5.8, W - .1, -.02, .02, eave + .22, eave + .26, gutter), slab(.1, W - .1, D - .02, D + .02, eave + .22, eave + .26, gutter), slab(-.02, .02, 5.6, D - .1, eave + .22, eave + .26, gutter)]   # snow guards
    wood, light = "#a3764f", "#8fa3ae"
    for t in (7.9, 10.45, 13.05):                                                                                                   # open roof windows
        b += [wedge(t - .48, t + .48, .55, 1.5, eave, eave + k * .55 + .12, eave + k * 1.5 + .12, wood), wedge(t - .38, t + .38, .65, 1.4, eave, eave + k * .65 + .15, eave + k * 1.4 + .15, light)]
    for t in (9.3, 7.6, 4.7):
        b += [wedge(t - .48, t + .48, D - 1.5, D - .55, eave, eave + k * 1.5 + .12, eave + k * .55 + .12, wood), wedge(t - .38, t + .38, D - 1.4, D - .65, eave, eave + k * 1.4 + .15, eave + k * .65 + .15, light)]
    b += [wedge(.55, 1.5, 6.0, 6.96, eave, eave + .9 * .55 + .12, eave + .9 * 1.5 + .12, wood, "t"), wedge(.65, 1.4, 6.1, 6.86, eave, eave + .9 * .65 + .15, eave + .9 * 1.4 + .15, light, "t")]
    b += [slab(7.35, 8.65, m - .35, m + .35, 13.2, 14.95, "#33393e"), slab(14.35, 14.8, m - .25, m + .25, 13.2, 14.5, "#33393e")]
    b += [pipe(front, W - 5.6 - .08, .1, eave - .2, gutter), pipe(left, .1, .1, eave - .2, gutter), pipe(back, .12, 2.7, eave - .2, gutter)]
    # The gable towards the square is blind; on it hang the outdoor units of the air conditioning and three vents.
    for s0, n, y in ((3.65, 3, 6.75), (4.6, 4, 3.35)):
        for i in range(n):
            s = s0 + i * 1.05
            b += [on(right, s, s + .9, y, y + .66, "#d9dadb", out=.42, near=.1), on(right, s + .1, s + .62, y + .08, y + .58, "#8f9497", out=.435, near=.3), on(right, s, s + .9, y - .06, y - .01, "#a7aaac", out=.4, near=0)]
    b += [on(right, s - .22, s + .22, y - .2, y + .2, "#5a5f63", out=.03, near=0) for s, y in ((3.55, 3.42), (2.2, 2.68), (7.35, 2.64))] + [on(right, 6.35, 6.43, .4, 6.7, "#cfcdc7", out=.05, near=0)]
    # The yard: narrow windows of glass bricks and the open corner with the back door.
    for s0, s1, y0, y1, n in ((1.27, 2.45, 7.28, 7.96, 5), (3.97, 5.2, 5.95, 7.02, 5), (6.75, 10.94, 6.26, 7.08, 17), (1.25, 2.45, 4.64, 5.1, 5), (3.98, 5.14, 2.72, 3.22, 5), (6.71, 7.49, 2.6, 3.24, 3),
                              (7.77, 9.54, 2.6, 3.24, 7), (9.81, 11.53, 2.58, 3.22, 7)):
        b += [on(back, s0 - .04, s1 + .04, y0 - .04, y1 + .04, "#b7b5af", out=.02, near=0), on(back, s0, s1, y0, y1, "#6f7a7c", out=.035, near=0)]
        b += [on(back, s0 + (s1 - s0) * i / n - .012, s0 + (s1 - s0) * i / n + .012, y0, y1, "#9aa3a3", out=.045, near=.01) for i in range(1, n)] + [on(back, s0, s1, (y0 + y1) / 2 - .012, (y0 + y1) / 2 + .012, "#9aa3a3", out=.05, near=.01)]
    b += [slab(13.4, 14.4, 9.4, 9.46, .1, 2.15, "#6d7276"), slab(12.7, W, 9.4, D, -.2, .1, "#b9b4aa")]
    town("245870195", "Dom narożny z apteką, ul. Wojska Polskiego 2A",
         "a new corner house of two storeys and an attic in smooth white plaster over a low grey foot; towards the street three and towards the "
         "side street two tall strips, each of a lower and an upper window in one taupe frame; the corner itself is cut and carries a gable of its "
         "own with a tall window of three lights, and under it the ground floor stands back: glazed doors, a round post and a bent wall of glass; "
         "the roof of dark sheet with standing seams, hipped to the crossing and gabled to the square, with seven roof windows; the blind gable "
         "hung with outdoor units of the air conditioning; the yard side with eight narrow windows of glass bricks and an open corner with "
         "the back door. Every side was seen in September 2024, from Wojska Polskiego, the crossing and Żabia; the fascia lettering, the cross and the boards are left "
         "out. Guessed: the exact places of the units and roof windows (about 0.3 m) and the door inside the yard corner.",
         dict(wall=wall, side=wall, gable=wall, trim=band, plinth=foot, roof=sheet, frame=frame, door=frame, glass=glass, chimney="#33393e", panes=[glass]),
         eave_m=eave, plinth_m=.3, square=False, quiet_sides={}, anchors=dict(front=[22.978134, 53.842689]),
         annexes=[dict(rect_m=[-1, 12.7, -1, 13], height_m=3.2, color=wall), dict(rect_m=[12.7, 16, -1, 9.4], height_m=3.2, color=wall), dict(rect_m=[12.7, 16, 9.4, 13], height_m=.08, color=foot, top="#b9b4aa")],
         roof=dict(overhang_m=.12, dormers=[], parts=[dict(kind="gable", ridge="parallel", ridge_m=ridge, rect_m=[h, W, 0, D], color=sheet, verge_m=[0, .12])]), blocks=b, **bare())


def risalit(line, s0, s1, *, deep, wall, stone, pale, roof, frame, glass, glow):
    """The top storey of an arched bay: pilasters with joints, two windows, a lunette and a moulded arch under a line of dark sheet."""
    c, half, foot, shoulder, rise = (s0 + s1) / 2, (s1 - s0) / 2, 7.9, 11.62, .7
    n = 10
    arc = [(c - half + 2 * half * k / n, shoulder + rise * (1 - (2 * k / n - 1) ** 2)) for k in range(n + 1)]
    b = [face(line, [(s0, foot), (s1, foot), *arc[::-1]], wall, out=.06, near=-deep, top=roof)]
    for low, high, out, color in ((-.5, -.36, .12, pale), (-.34, -.18, .17, pale), (-.16, 0.0, .24, pale), (.01, .08, .28, roof)):       # the mouldings follow the arch
        for (a, ya), (z, yz) in zip(arc, arc[1:]):
            a_, z_ = (a - (.1 if a == arc[0][0] else 0)), (z + (.1 if z == arc[-1][0] else 0))
            b.append(face(line, [(a_, ya + low), (z_, yz + low), (z_, yz + high), (a_, ya + high)], color, out=out, near=0))
    for a in (s0, s1 - .92):
        b += [on(line, a, a + .92, 8.35, 10.3, stone, out=.13, near=0), on(line, a - .05, a + .97, 10.3, 10.42, roof, out=.2, near=0)]
        b += [on(line, a, a + .92, y, y + .035, "#8d877e", out=.15, near=0) for y in (8.95, 9.45, 9.95)]
    ring = [(cos(pi * k / 8), sin(pi * k / 8)) for k in range(9)]
    b += [face(line, [(c + 1.0 * x, 10.62 + .68 * y) for x, y in ring], pale, out=.12, near=0), face(line, [(c + .8 * x, 10.68 + .5 * y) for x, y in ring], "#cbbd9e", out=.135, near=0),
          on(line, c - 1.08, c + 1.08, 10.54, 10.63, roof, out=.17, near=0)]
    for s in (c - .98, c + .98):
        b += glazed(line, s - .5, s + .5, 8.53, 9.92, frame, glass, 1, (), out=.09) + [on(line, s - .58, s + .58, 8.44, 8.52, frame, out=.2, near=0)]
    return b


def arcade(line, s0, s1, dark, joint):
    """A porch of two banded piers of dark granite and a flat arch between them."""
    b = []
    for a, z in ((s0, s0 + .92), (s1 - .92, s1)):
        b += [on(line, a, z, .1, 3.42, dark, out=.02, near=-.8)] + [on(line, a - .012, z + .012, y, y + .05, joint, out=.035, near=-.815) for y in (.82, 1.42, 2.04, 2.66)]
    n, p, q = 8, s0 + .92, s1 - .92
    for k in range(n):
        a, z = p + (q - p) * k / n, p + (q - p) * (k + 1) / n
        ya, yz = (3.08 + .24 * (1 - (2 * j / n - 1) ** 2) for j in (k, k + 1))
        b.append(face(line, [(a, ya), (z, yz), (z, 3.45), (a, 3.45)], dark, out=.0, near=-.5))
    return b


def bank(town):
    """Wojska Polskiego 8. Frame: t along Wojska Polskiego from the crossing, d along Jonkajtysa; the upper floors hang 1.6 m over the
    mapped wall towards Jonkajtysa."""
    wall, band, granite, dark, joint = "#d9cfbc", "#b4ab9e", "#a3a4a3", "#3f3e3e", "#c4c2bc"
    pale, sheet, frame, glass, steel, deck = "#ece5d6", "#3f484b", "#41464b", "#56646d", "#a9b0b4", "#c2bcaf"
    W, D, u, lift = 11.8, 20.7, -1.6, 3.42
    side = ((u, 20), (u, 0))                                                                 # the upper wall on Jonkajtysa, s = 20 - d
    under, street, end = ((0, 20), (0, 0)), ((0, 0), (W, 0)), ((W, D + .06), (.1, D + .06))
    near, far = ((u, .65), (-.85, 0)), ((.1, D), (u, 19.5))                                  # the two cut corners
    S = lambda d: 20 - d  # noqa: E731
    L = lambda t: 14.45 - .955 * (4.5 - t)                                                   # the slope to Jonkajtysa  # noqa: E731
    F = lambda d: 14.45 - .955 * (6 - d)                                                     # the slope to Wojska Polskiego  # noqa: E731
    A, B, C_, E = (13.85, 18.9), (1.8, 6.5), (.12, 4.65), (6.9, 11.68)
    b = [prism([(u, .65), (-.85, 0), (.1, 0), (.1, 6.5), (u, 6.5)], lift, 8.0, wall), prism([(u, 6.5), (.1, 6.5), (.1, A[0]), (u, A[0])], lift, 7.36, wall),
         prism([(u, A[0]), (.1, A[0]), (.1, D), (u, 19.5)], lift, 8.0, wall), slab(.1, W, 0, 9, lift, 8.0, wall), slab(8.2, W, 9, D, lift, 10.32, wall, top="#6a6d6c")]
    b += [ceiling(u, 0, .65, 19.5, lift, "#cfc7b8"), spire([(u, .7), (-.85, 0), (0, 0), (0, .7)], [(-.2, .6)], lift - .03, lift + .05, "#cfc7b8"),
          spire([(u, 19.4), (0, 19.4), (.1, D), (.05, D)], [(-.2, 19.6)], lift - .03, lift + .05, "#cfc7b8")]
    b += [dict(body([(.1, lift), (8.6, lift), (8.6, 10.5), (4.5, 14.3), (.1, 10.12)], 8.6, D, wall), top=sheet)]
    # The roof: two slopes meeting in a hip over the crossing, brought down low at both corners and between the arched bays.
    low = L(-2.24)
    b += [spire([(-2.24, 1.78), (-2.24, .35), (-.87, -.84), (.1, -.84), (.3, 1.78)], [(.3, 1.78)], low, L(.3) - .35, sheet)]
    b += [spire([(-1.45, 6), (-1.45, .55), (-.55, .05), (4.5, .05), (4.5, 6)], [(4.5, 6)], L(-1.45), 14.45, sheet)]
    b += [wedge(4.5, W, .05, 6, 7.9, F(.05), 14.45, sheet), wedge(4.5, W, 6, 10.0, 7.9, 14.45, 10.4, sheet)]
    b += [wedge(4.7, 6.88, -.84, .3, low - .12, low, F(.3), sheet), slab(4.66, 6.9, -.95, -.82, low - .16, low + .02, "#2c3133"), slab(4.75, 6.85, -.5, -.46, low + .55, low + .6, "#2c3133")]
    b += [pitch(-2.24, low - .1, .8, L(.8) - .1, 18.95, D + .22, sheet), slab(-2.36, -2.22, 18.93, D + .22, low - .14, low + .04, "#2c3133"), slab(-1.9, -1.86, 19.0, D, L(-1.9) + .25, L(-1.9) + .3, "#2c3133")]
    b += [slab(-2.36, -2.22, .35, 1.78, low - .12, low + .04, "#2c3133"), slab(-.87, .1, -.96, -.82, low - .12, low + .04, "#2c3133"), on(((-2.24, .35), (-.87, -.84)), 0, 1.81, low - .12, low + .04, "#2c3133", out=.12, near=-.02)]
    b += [pitch(-2.25, 9.86, .75, 10.76, B[1] + .02, A[0] - .02, sheet), slab(-2.38, -2.23, B[1] + .02, A[0] - .02, 9.8, 9.99, "#2c3133"), slab(-1.9, -1.86, B[1] + .2, A[0] - .2, 10.2, 10.26, "#2c3133")]
    # The four arched bays.
    dress = dict(wall=wall, stone=band, pale=pale, roof=sheet, frame=frame, glass=glass, glow=None)
    for q0, q1 in (A, B):
        b += risalit(side, S(q1), S(q0), deep=4.3, **dress)
    for q0, q1 in (C_, E):
        b += risalit(street, q0, q1, deep=3.6, **dress)
    # String courses: a grey band under the first-floor sills and another under the attic.
    for y0, y1 in ((4.18, 4.5), (7.88, 8.26)):
        b += [on(side, S(18.95 if y0 > 5 else 19.5), S(1.75 if y0 > 5 else .65), y0, y1, band, out=.03, near=0)] if y0 < 5 else [on(side, S(q1), S(q0), y0, y1, band, out=.075, near=0) for q0, q1 in (A, B)]
        b += [on(street, -.85 if y0 < 5 else .1, W, y0, y1, band, out=.03 if y0 < 5 else .075, near=0)]
    b += [on(near, 0, .99, 4.18, 4.5, band, out=.03, near=0), on(far, 0, 2.08, 4.18, 4.5, band, out=.03, near=0)]
    # The tall windows of the first floor behind steel railings.
    tall = lambda line, s, w=1.05: glazed(line, s - w / 2, s + w / 2, 4.66, 6.84, frame, glass, 1, (6.15,)) + [on(line, s - w / 2 - .06, s + w / 2 + .06, 4.55, 4.64, frame, out=.2, near=0)] + railing(line, s - w / 2 - .12, s + w / 2 + .12, 4.62, steel)  # noqa: E731
    for d in (17.2, 15.3, 12.95, 11.13, 9.28, 7.42, 5.12, 3.23):
        b += tall(side, S(d))
    for t in (1.5, 3.42, 8.5, 10.4):
        b += tall(street, t)
    # The cut corners are glazed all round.
    for line, s0, s1, cols in ((side, S(1.72), S(.68), 1), (near, .03, .96, 1), (street, -.83, .15, 1), (side, S(19.46), S(18.62), 1), (far, .55, 2.05, 2)):
        b += glazed(line, s0, s1, 4.66, 6.88, frame, glass, cols, (6.15,)) + [on(line, s0 - .04, s1 + .04, 4.55, 4.64, frame, out=.2, near=0)] + railing(line, s0 - .02, s1 + .02, 4.62, steel)
    # The loggia of the top floor: a bowed balcony with a solid parapet, the wall behind it set back under the deep eave.
    d0, d1, n = B[1] + .05, A[0] - .05, 14
    bow = [(u - 1.1 * (1 - (2 * k / n - 1) ** 2), d1 + (d0 - d1) * k / n) for k in range(n + 1)]
    b += [spire([(u + .05, d1), *((u + .96 * (a - u), c) for a, c in bow[1:-1]), (u + .05, d0)], [(u + .02, (d0 + d1) / 2)], 7.14, 7.4, pale)]
    for p, q in zip(bow, bow[1:]):
        b += [on((p, q), -.01, hypot(q[0] - p[0], q[1] - p[1]) + .01, 7.12, 8.3, wall, out=.0, near=-.14), on((p, q), -.01, hypot(q[0] - p[0], q[1] - p[1]) + .01, 8.3, 8.36, "#4b5054", out=.04, near=-.17),
              on((p, q), 0, hypot(q[0] - p[0], q[1] - p[1]), 8.56, 8.6, steel, out=-.05, near=-.09)]
    b += [slab(x - .02, x + .02, y - .02, y + .02, 8.36, 8.57, steel) for x, y in [(a + .07, c) for a, c in bow[1:-1:2]]]
    inner = ((.1, 20), (.1, 0))
    b += glazed(inner, S(13.5), S(12.0), 7.42, 9.8, frame, glass, 2) + glazed(inner, S(9.95), S(7.8), 7.42, 9.8, frame, glass, 3)
    # The arched dormer above it.
    s0, s1 = S(11.9), S(7.62)
    arc = [(s0 + (s1 - s0) * k / 8, 13.1 + .42 * (1 - (k / 4 - 1) ** 2)) for k in range(9)]
    b += [face(inner, [(s0, 10.3), (s1, 10.3), *arc[::-1]], wall, out=.0, near=-3.6, top=sheet)]
    for (a, ya), (z, yz) in zip(arc, arc[1:]):
        b += [face(inner, [(a, ya - .34), (z, yz - .34), (z, yz - .02), (a, ya - .02)], pale, out=.12, near=0), face(inner, [(a, ya - .01), (z, yz - .01), (z, yz + .07), (a, ya + .07)], sheet, out=.2, near=-.2)]
    for d in (10.75, 8.45):
        b += glazed(inner, S(d) - .48, S(d) + .48, 11.12, 12.08, frame, glass, 1) + [on(inner, S(d) - .54, S(d) + .54, 11.03, 11.11, frame, out=.12, near=0)]
    # The ground floor on Jonkajtysa: two porches on piers at the ends of a raised terrace, shop windows between them.
    b += arcade(side, S(A[1]), S(A[0]), dark, joint) + arcade(side, S(B[1]), S(B[0]), dark, joint)
    b += [slab(u - .12, .1, 1.5, 19.9, -.3, .5, deck), slab(u - .47, .1, 1.2, 20.2, -.3, .33, "#bab4a7"), slab(u - .82, .1, .95, 20.45, -.3, .17, "#b3ada0")]
    b += glazed(under, S(13.75), S(10.4), 1.1, 3.27, frame, glass, 3, (2.55,)) + glazed(under, S(10.0), S(6.75), 1.1, 3.25, frame, glass, 3, (2.55,))
    for q1, q0, n in ((17.2, 15.24, 2), (4.95, 3.06, 2), (19.05, 17.6, 2)):
        b += glazed(under, S(q1), S(q0), .52, 3.28, frame, glass, n, (2.6,)) + [on(under, S(q1) + .1, S(q0) - .1, 1.12, 1.2, frame, out=.08, near=0), on(under, S((q0 + q1) / 2) - .16, S((q0 + q1) / 2) - .12, 1.3, 1.9, steel, out=.13, near=.05)]
    # The ground floor on Wojska Polskiego: two shop windows, the stairs up behind a tall opening, a dark foot with cellar lights.
    b += [on(street, 0, W, 3.3, 3.56, granite, out=.02, near=-.05), on(street, 0, W, -.2, .4, "#7a736a", out=.04, near=0)]
    b += glazed(street, 1.3, 3.5, .55, 3.38, frame, glass, 1, (2.72,)) + glazed(street, 5.0, 7.2, .55, 3.38, frame, glass, 1, (2.72,)) + glazed(street, 9.2, 10.9, .06, 3.22, frame, glass, 1, ())
    b += [on(street, 9.2, 10.9, 2.08, 2.18, frame, out=.09, near=0), on(street, 9.27, 10.35, .1, 2.08, "#2c2b2a", out=.075, near=0), on(street, 10.33, 10.4, .1, 2.08, frame, out=.09, near=0)]
    b += [on(street, 9.3, 10.32, .1 + .17 * k, .24 + .17 * k, "#8f8a81", out=.08, near=.03) for k in range(4)]
    b += [on(street, t - .42, t + .42, -.02, .24, "#2d2b2a", out=.055, near=0) for t in (3.1, 5.6)]
    b += [on(street, 4.5, 5.35, 4.85, 5.45, "#d3d4d4", out=.4, near=.1), on(street, 4.6, 5.05, 4.9, 5.4, "#7c8184", out=.415, near=.3), on(street, 4.45, 5.4, 4.76, 4.83, "#6f7376", out=.38, near=0)]
    iron = "#34383b"
    b += [pipe(street, 4.68, .05, low, iron, out=.2), pipe(street, 11.7, .05, 8.0, iron, out=.2), pipe(side, S(13.8), .5, 9.8, iron, out=.2), pipe(side, S(6.56), .5, 9.8, iron, out=.2), pipe(side, S(1.75), .5, low, iron, out=.2), pipe(side, S(18.95), .5, low, iron, out=.2)]
    # The gable to the yard, seen from Jonkajtysa: windows of three sizes set as the rooms want them.
    for t, w, y0, y1 in ((5.72, 1.2, 10.95, 12.22), (3.75, 1.2, 10.98, 12.22), (9.45, 1.45, 8.02, 9.38), (6.85, .84, 7.95, 8.9), (3.27, .85, 7.45, 8.33), (9.73, 1.08, 4.3, 6.48), (3.27, .88, 4.04, 4.9), (6.95, .56, 2.22, 3.14)):
        b += glazed(end, W - t - w / 2, W - t + w / 2, y0, y1, frame, glass, 1) + [on(end, W - t - w / 2 - .05, W - t + w / 2 + .05, y0 - .09, y0 - .01, frame, out=.12, near=0)]
    b += [on(end, 0, W - .1, -.2, .6, "#77716a", out=.035, near=0), on(end, 0, W - 1.6, .6, lift + .02, wall, out=.02, near=-.1), on(end, 1.3, 2.2, .1, 2.2, "#6d7174", out=.05, near=0), on(end, 2.35, 3.15, 3.05, 3.65, "#d3d4d4", out=.4, near=.08)]
    b += [on(end, 0, W - .1, 7.9, 8.22, "#c9bfae", out=.03, near=0)]
    # The party wall rises above the lower neighbour; the side to the yard behind it was not seen.
    party = ((W, 0), (W, 12.4))
    b += [face(party, [(0, 7.9), (12.4, 7.9), (12.4, 10.35), (10.2, 10.75), (.05, 8.95)], wall, out=.12, near=-.1), face(party, [(.05, 8.95), (10.2, 10.75), (6.1, 14.85), (5.9, 14.85)], "#b98c74", out=.12, near=-.1)]
    yard = ((W, 12.4), (W, D))
    b += [w for y in (1.3, 4.7, 8.1) for s in (2.2, 5.8) for w in glazed(yard, s - .55, s + .55, y, y + 1.4, frame, glass, 2)] + [on(yard, 0, 8.3, .3, lift, wall, out=.02, near=0)]
    for t, d, top, a, c in ((3.0, 3.3, 13.7, .5, .9), (4.5, 5.6, 15.3, .9, .5), (3.1, 19.2, 14.0, .45, .8), (8.3, 19.3, 11.7, .8, .45), (9.6, 6.0, 15.3, .9, .5)):
        b += [slab(t - a / 2, t + a / 2, d - c / 2, d + c / 2, 10.3, top, "#8d8479"), slab(t - a / 2 - .06, t + a / 2 + .06, d - c / 2 - .06, d + c / 2 + .06, top, top + .1, "#5a5650")]
    town("245869498", "Narożna kamienica z łukowymi szczytami i podcieniami, ul. Wojska Polskiego 8",
         "a corner house of three storeys on the corner with Jonkajtysa in beige plaster over a ground floor of grey granite slabs. Towards Jonkajtysa "
         "the upper floors hang 1.6 m over a raised terrace with steps and rest on two porches of banded dark granite piers; between them two shop windows of three "
         "lights, above them eight tall windows behind steel railings; two bays end in moulded arched gables with a lunette, two windows and jointed "
         "pilasters; between them a bowed balcony with a solid parapet, the top floor set back behind it under a deep eave, and an arched dormer. Both "
         "corners are cut and glazed all round on the first floor under low hips of dark sheet. Towards Wojska Polskiego two shop windows, the stairs "
         "up behind a tall opening, four tall windows and two more arched gables. Seen: every street side and the gable to the yard, in "
         "September 2024 and September 2017; the boards of the shops are left out. The side of the yard behind no. 6 was not seen and its six windows are a guess; the chimneys and "
         "the plan of the roof behind the gables follow the GUGiK model to about half a metre.",
         dict(wall=wall, side=wall, gable=wall, trim=pale, plinth="#8a857c", roof=sheet, frame=frame, door=frame, glass=glass, chimney="#8d8479", panes=[glass]),
         eave_m=8.0, plinth_m=.3, square=True, quiet_sides={}, anchors=dict(front=[22.9775881, 53.8422521]),
         annexes=[dict(rect_m=[-1, 13, -1, 22], height_m=lift, color=granite)],
         roof=dict(overhang_m=0.0, dormers=[], parts=[dict(kind="gable", ridge="perpendicular", ridge_m=14.45, eave_m=10.87, rect_m=[.75, 8.25, 6, D], color=sheet, verge_m=[0, .25])]), blocks=b, **bare())


def arched(line, c, half, y0, spring, frame, glass, *, hood=None):
    """A round-headed window of two leaves, with a hood moulding of short straight pieces above it."""
    ring = [(cos(pi * k / 8), sin(pi * k / 8)) for k in range(9)]
    b = [face(line, [(c - half - .07, y0 - .07), (c + half + .07, y0 - .07), *((c + (half + .07) * x, spring + (half + .07) * y) for x, y in ring)], frame, out=.05),
         face(line, [(c - half, y0), (c + half, y0), *((c + half * x, spring + half * y) for x, y in ring)], glass, out=.07, near=.02),
         on(line, c - .035, c + .035, y0, spring + half - .02, frame, out=.09, near=.03), on(line, c - half, c + half, spring - .03, spring + .04, frame, out=.088, near=.03)]
    if hood:
        for (x0, y0_), (x1, y1_) in zip(ring, ring[1:]):
            b.append(face(line, [(c + (half + .33) * x0, spring + (half + .33) * y0_), (c + (half + .45) * x0, spring + (half + .45) * y0_), (c + (half + .45) * x1, spring + (half + .45) * y1_), (c + (half + .33) * x1, spring + (half + .33) * y1_)], hood, out=.12))
    return b


def surround(line, a, z, y0, y1, trim, *, sill=True):
    """A flat moulded frame with a keystone and a sill."""
    b = [on(line, a - .2, z + .2, y0 - (.05 if sill else 0), y1 + .22, trim, out=.045), on(line, (a + z) / 2 - .13, (a + z) / 2 + .13, y1 + .18, y1 + .36, trim, out=.09)]
    return b + ([on(line, a - .26, z + .26, y0 - .2, y0 - .06, "#b9b6ae", out=.12)] if sill else [])


def steps(line, a, z, top, n, color, rail, run=.32):
    """Outside steps down to the pavement from a door at the level `top`, with a sloping rail on each side."""
    b = [on(line, a, z, -.3, top - .02 - top * k / n, color, out=.45 + run * k, near=0) for k in range(n)]
    far = .45 + run * (n - .6)
    for s in (a + .03, z - .05):                                      # a hand rail falling with the flight (on the front line)
        for low in (.4, .82):
            b.append(slab(s, s + .03, -far, -.05, .02 + low, top + low + .04, rail, shape="loft", axis="d", ends_m=[[s, s + .03, .04 + low, .08 + low], [s, s + .03, top + low, top + low + .04]]))
        b += [slab(s, s + .03, -far, -far + .04, -.2, .9, rail), slab(s, s + .03, -.42, -.38, 0, top + .74, rail)]
    return b


PALE, TRIM, MOSS, ROOF, FRAME, GLASS_, IRON, FOOT, STONE = "#dfddd6", "#f0eee8", "#dcd2ad", "#454b51", "#f1efea", "#4f5c63", "#33353a", "#a5a7a5", "#a8a6a0"


def pavilion_front(P, *, flowers=True):
    """The dressed gable front of one of the twin pavilions, `P` metres wide, on the line d = 0."""
    pale, trim, moss, roof, frame, glass, iron, foot, stone = PALE, TRIM, MOSS, ROOF, FRAME, GLASS_, IRON, FOOT, STONE
    front, high = ((0, 0), (P, 0)), 7.65
    b = [on(front, 0, P, .55, high, pale, out=.04)] + [on(front, .02, P - .02, y, y + .025, "#c4c1b8", out=.05, near=.02) for y in (1.05, 1.5, 1.95, 2.4, 2.85, 3.3, 3.75)]
    b += [on(front, -.05, P + .05, 4.26, 4.42, trim, out=.12), on(front, -.03, P + .02, -.2, .56, foot, out=.07)]
    # The gable to the street: a raking cornice on small teeth over plastered pilasters with blocks of cream.
    mid, peak = P / 2, 9.5
    rise = (peak - high) / mid
    b += [face(front, [(0, high - .02), (P, high - .02), (mid, peak)], pale, out=.04, near=-.3)]
    for q in (-1, 1):
        for low, top, out, color in ((-.2, .02, .3, roof), (-.36, -.18, .2, trim)):
            ends = [(mid + q * (mid + .28), high - .28 * rise), (mid, peak)]
            pts = [(ends[0][0], ends[0][1] + low), (ends[1][0], ends[1][1] + low), (ends[1][0], ends[1][1] + top), (ends[0][0], ends[0][1] + top)]
            b.append(face(front, pts if q < 0 else [pts[1], pts[0], pts[3], pts[2]], color, out=out, near=-.07))
        for k in range(1, 13):
            s = mid + q * mid * k / 13
            y = peak - rise * abs(s - mid) - .47
            b.append(on(front, s - .06, s + .06, y, y + .12, trim, out=.13, near=0))
        a = .12 if q < 0 else P - .54
        b += [on(front, a, a + .42, 4.42, 7.05, trim, out=.1), on(front, a - .06, a + .48, 7.05, 7.25, trim, out=.17)]
        b += [on(front, a + .05, a + .37, 5.0 + .42 * k, 5.28 + .42 * k, moss, out=.14, near=.05) for k in range(5)]
    for c in (1.93, mid, 6.62):
        b += arched(front, c, .42, 5.18, 6.22, frame, glass, hood="#8f918f")
    for c in (1.93, 6.62):
        b += [on(front, c - .62, c + .62, 5.0, 5.1, stone, out=.14), face(front, [(c - .45, 4.68), (c, 4.5), (c + .45, 4.68), (c, 4.86)], moss, out=.08)]
    b += [on(front, 3.42, 3.62, 4.42, 7.2, moss, out=.1), on(front, 5.03, 5.23, 4.42, 7.2, moss, out=.1), on(front, 3.25, 5.4, 7.14, 7.38, trim, out=.18), face(front, [(3.2, 7.38), (5.45, 7.38), (mid, 8.3)], trim, out=.2), face(front, [(3.55, 7.45), (5.1, 7.45), (mid, 8.1)], pale, out=.21, near=.1)]
    b += [on(front, mid - .42, mid + .42, 4.3, 5.18, frame, out=.06)]                                  # the balcony door goes down to the slab
    t0, t1 = 2.95, 5.75
    b += [slab(t0, t1, -1.0, 0, 4.1, 4.26, "#cfccc4"), slab(t0 - .05, t1 + .05, -1.05, 0, 4.26, 4.32, "#8d8a83")]
    for t in (3.2, 5.4):
        b += [slab(t, t + .1, -.75, 0, 3.92, 4.1, iron), slab(t, t + .1, -.4, 0, 3.7, 3.92, iron)]
    b += [slab(t0, t1, -1.0, -.96, y, y + .04, iron) for y in (4.4, 5.2)] + [slab(t, t + .04, -1.0, 0, y, y + .04, iron) for t in (t0, t1 - .04) for y in (4.4, 5.2)]
    b += [slab(t0 + .14 * k, t0 + .14 * k + .02, -1.0 - (.05 if k % 2 else 0), -.97, 4.32, 5.2, iron) for k in range(21)] + [slab(t, t + .02, -.95 + .16 * k, -.93 + .16 * k, 4.32, 5.2, iron) for t in (t0, t1 - .02) for k in range(6)]
    if flowers:
        b += [slab(t0 + .1 + .3 * k, t0 + .4 + .3 * k, -1.16, -.96, 5.02, 5.42, c, shape="bush") for k, c in enumerate(("#b8487f", "#c25a8c", "#6a8a4c", "#e8e4e0", "#e4e2dc", "#6a8a4c", "#b8487f", "#c25a8c", "#a83c72"))]
    for a, z in ((1.6, 2.6), (6.2, 7.15)):
        b += surround(front, a, z, 1.68, 3.05, trim) + glazed(front, a, z, 1.68, 3.05, frame, glass, 2, (2.6,), out=.075)
    b += surround(front, 3.98, 4.98, .8, 3.2, trim, sill=False) + [on(front, 3.98, 4.98, .8, 3.2, "#c9c7c0", out=.065), on(front, 4.1, 4.86, .85, 2.6, "#d8d6cf", out=.085), on(front, 4.06, 4.9, 2.7, 3.12, "#5a5b59", out=.085)]
    b += steps(front, 3.45, 5.6, .8, 4, stone, "#8a8d90")
    b += [on(front, a, a + 1.0, .05, .42, "#4a4b49", out=.09) for a in (1.6, 6.2)]
    return b


def turned(blocks, D):
    """Blocks drawn for a front (t along it, d behind it), laid on the left wall of another frame, D metres long: t becomes D - d."""
    out = []
    for q in blocks:
        q = dict(q)
        t0, t1, d0, d1 = q["rect_m"]
        q["rect_m"] = [d0, d1, round(D - t1, 3), round(D - t0, 3)]
        for key in ("line_m", "plan_m", "ridge_m"):
            if key in q:
                q[key] = [[d, round(D - t, 3)] for t, d in q[key]]
        if q.get("shape") == "loft":
            q["ends_m"] = [[e[2], e[3], D - e[1], D - e[0]] if q["axis"] == "y" else [D - e[1], D - e[0], e[2], e[3]] for e in q["ends_m"]]
            q["axis"] = dict(d="t", y="y")[q["axis"]]
        out.append(q)
    return out


def pavilions(town):
    """Wojska Polskiego 2: the left one of two pavilions and the low range between them; the right pavilion is Rynek Zygmunta
    Augusta 12. Frame: t along the street from the passage by no. 2A."""
    pale, cream, trim, moss, roof, frame, glass, iron = "#dfddd6", "#e3d9b0", "#f0eee8", "#dcd2ad", "#454b51", "#f1efea", "#4f5c63", "#33353a"
    foot, stone = "#a5a7a5", "#a8a6a0"
    peak = 9.5
    W, D, P, eave, high = 27.9, 10.9, 8.65, 5.05, 7.65
    front, side, inner = ((0, 0), (W, 0)), ((0, D), (0, 0)), ((P, 0), (P, D))
    b = [slab(0, P, -.04, D, eave - .3, high, pale), on(side, 0, D, 4.4, high, "#e6e4de", out=.02), on(side, 0, D, .5, 4.4, "#ddd8c8", out=.02)]
    b += [on(side, 0, D + .05, 4.3, 4.44, trim, out=.1), on(side, 0, D, -.2, .5, foot, out=.05), on(front, P + .02, W, -.2, .56, foot, out=.07)]
    b += pavilion_front(P)
    # The low range: two doors on steps, three windows and a blind doorway under a deep moulded cornice.
    b += [on(front, P, W, .56, 3.95, cream, out=.02), on(front, P, W, 3.95, 4.12, trim, out=.1), on(front, P, W, 4.12, 4.6, moss, out=.04), on(front, P, W, 4.6, eave, "#d2c89f", out=.16)]
    b += surround(front, 11.15, 12.4, .75, 3.15, trim, sill=False) + [on(front, 11.15, 12.4, .75, 3.15, "#6f6c70", out=.065), on(front, 11.74, 11.8, .8, 3.12, "#4e4c50", out=.085)]
    b += surround(front, 16.25, 17.4, .75, 3.22, trim, sill=False) + glazed(front, 16.25, 17.4, .75, 3.22, frame, glass, 2, (2.55,), out=.07)
    b += surround(front, 24.25, 25.4, .62, 3.15, trim, sill=False) + [on(front, 24.25, 25.4, .62, 3.15, cream, out=.06)]
    for a in (13.92, 18.58, 21.22):
        b += surround(front, a, a + 1.05, 1.7, 3.25, trim) + glazed(front, a, a + 1.05, 1.7, 3.25, frame, glass, 2, (2.6,), out=.075)
    b += steps(front, 10.75, 12.85, .75, 3, stone, "#8a8d90") + steps(front, 15.95, 17.75, .75, 4, stone, "#8a8d90")
    # Two gabled dormers standing on the front wall, the sheet roof with seams, chimneys clad in dark sheet.
    k = (9.05 - eave) / (D / 2)
    for c in (15.0, 21.25):
        b += [slab(c - 1.3, c + 1.3, .15, 3.4, eave - .1, 6.75, cream), face(((0, .15), (W, .15)), [(c - 1.3, 6.7), (c + 1.3, 6.7), (c, 8.05)], cream, out=.0, near=-.2),
              spire([(c - 1.6, -.12), (c + 1.6, -.12), (c + 1.6, 5.0), (c - 1.6, 5.0)], [(c, -.12), (c, 5.0)], 6.45, 8.2, roof), face(((0, .15), (W, .15)), [(c - 1.45, 6.6), (c + 1.45, 6.6), (c, 8.05)], cream, out=.29, near=.0)]
        b += glazed(((0, .15), (W, .15)), c - .42, c + .42, 5.3, 6.35, frame, glass, 1, out=.05) + [on(((0, .15), (W, .15)), c - .7, c + .7, 6.55, 6.63, "#c9c0a0", out=.12)]
    b += [wedge(P + .25 + .62 * i, P + .28 + .62 * i, 0, D / 2, eave - .1, eave + .03, 9.08, "#3a4046") for i in range(31) if not any(abs(P + .27 + .62 * i - c) < 1.65 for c in (15.0, 21.25))]
    b += [slab(P, W, -.38, -.2, eave - .1, eave + .06, "#2f3337"), slab(P + .1, W, -.02, .02, eave + .22, eave + .27, "#2f3337"), pipe(front, P + .12, .1, eave, "#3a3e42", out=.2), pipe(front, W - .1, .1, eave, "#3a3e42", out=.2)]
    b += [slab(t, t + a, d, d + .7, 7.5, top, "#33383c") for t, a, d, top in ((8.9, 1.0, 5.2, 10.2), (18.0, .9, 5.1, 9.9), (11.5, .5, 6.2, 9.7))]
    # The wall to the passage.
    for s0, s1, y0, y1, n in ((1.95, 3.1, 5.55, 6.95, 2), (8.95, 9.85, 5.5, 6.95, 2), (5.4, 6.6, 2.02, 3.55, 2)):
        b += surround(side, s0, s1, y0, y1, trim) + glazed(side, s0, s1, y0, y1, frame, glass, n, out=.075)
    b += [slab(-.32, -.14, -.2, D, high - .22, high - .05, "#2f3337"), pipe(side, D - .15, .1, high - .2, "#3a3e42")]
    town("244868315", "Dom z pawilonem, ul. Wojska Polskiego 2",
         "a pavilion of two storeys and a low range beside it, one half of a symmetrical row whose right pavilion is Rynek Zygmunta Augusta 12. The pavilion shows its gable to the street "
         "over its full width: a raking cornice on teeth, pilasters with cream blocks, three round-headed windows under hoods, a small pediment on cream strips over the balcony door, flowers on "
         "an iron railing, below a grooved wall with a panelled door on steps between two windows. The low range is cream, with a grey steel door, a glazed door and a blind doorway, three windows in white frames, a deep "
         "cornice, two gabled dormers and a roof of dark seamed sheet. The wall to the passage has two windows above and one below. Seen: the front and the wall to the passage, September 2024. "
         "The rear was not seen and is furnished by guess.",
         dict(wall=cream, side=pale, gable="#e6e4de", trim=trim, plinth=foot, roof=roof, frame=frame, door="#6f6c70", glass=glass, chimney="#33383c", panes=[glass]),
         eave_m=eave, plinth_m=.5, anchors=dict(front=[22.978321, 53.842867]), quiet_sides=dict(levels=[dict(sill_m=1.6, height_m=1.5, width_m=1.05)], seed=8315, door=True, stairs=False), blank=["left", "right"],
         roof=dict(overhang_m=.25, dormers=[], parts=[dict(kind="gable", ridge="parallel", ridge_m=9.05, eave_m=eave, rect_m=[P - .3, W, 0, D], color=roof, verge_m=[0, 0]),
                                                      dict(kind="gable", ridge="perpendicular", ridge_m=peak + .04, eave_m=high + .04, rect_m=[0, P, 0, D], color=roof, verge_m=[.3, .2])]), blocks=b, **bare())


def corner_four(town):
    """Wojska Polskiego 4: the house on the corner of Żabia with its cut corner. Frame: t from the party wall with no. 6, d into the plot."""
    wall, line_, trim, brick, tile, frame, glass, iron = "#b3b5ba", "#d3dfe6", "#d6d6d4", "#8c4a3c", "#7b3f35", "#efeeea", "#56646c", "#1f2022"
    front, cut, side = ((0, 0), (8.54, .07)), ((8.54, .07), (9.98, 1.57)), ((9.98, 1.57), (10.01, 9.1))
    eave, ridge, long = 8.2, 10.9, 2.08
    b = [on(q, 0, n, 3.62, 3.76, trim, out=.07) for q, n in ((front, 8.54), (cut, long), (side, 7.53))] + [on(q, 0, n, 7.2, 7.34, "#c4c5c7", out=.06) for q, n in ((front, 8.54), (cut, long), (side, 7.53))]
    b += [on(front, 0, 8.54, y, y + .05, line_, out=.02, near=-.03) for y in (.98, 1.4, 1.82, 2.24, 2.66, 3.08, 3.45)]
    b += [on(q, 0, n, -.3, .82, brick, out=.05, near=0, pattern="brick") for q, n in ((front, 8.54), (cut, long), (side, 7.53))]
    for c in (2.55, 6.5):
        b += [on(front, c - .8, c + .8, 1.55, 3.1, "#8f9196", out=.022)] + glazed(front, c - .72, c + .72, 1.6, 3.05, frame, glass, 2, out=.045) + [on(front, c - .92, c + .92, 1.44, 1.53, brick, out=.12)]
        b += [on(front, c - 1.0, c + 1.0, 4.78, 6.6, trim, out=.07), on(front, c - .72, c + .72, 4.85, 6.35, "#8f9196", out=.085, near=.05)] + glazed(front, c - .62, c + .62, 4.88, 6.3, frame, glass, 2, out=.1) + [on(front, c - 1.06, c + 1.06, 4.66, 4.78, trim, out=.18)]
        b += [on(front, c - .45, c + .45, .1, .45, "#3a3532", out=.07)]                                 # cellar lights in the brick foot
        # The attic storey rises in two plastered gables between pieces of tiled eave.
        g = c + .1
        b += [face(front, [(g - 1.65, 7.3), (g + 1.65, 7.3), (g + 1.65, 8.45), (g, 10.1), (g - 1.65, 8.45)], wall, out=.08, near=-.35)]
        b += [spire([(g - 1.78, -.04), (g + 1.78, -.04), (g + 1.78, 4.6), (g - 1.78, 4.6)], [(g, -.04), (g, 4.6)], 8.4, 10.2, tile)]
        b += glazed(front, g - .47, g + .47, 7.85, 8.95, frame, glass, 1, out=.13) + [on(front, g - .65, g + .65, 7.73, 7.83, brick, out=.16)]
    for a, z in ((0, .92), (4.4, 4.85), (8.35, 8.75)):                                                  # the pieces of eave
        b += [wedge(a, z, -.62, .3, 7.75, 7.95, 8.5, tile), slab(a, z, -.6, 0, 7.8, 7.9, "#5a2f28")]
    # The cut corner: a shuttered shop door, a balcony on scrolled consoles before a tall window, its own small gable.
    b += [on(cut, .45, 1.72, .5, 3.12, "#d9d6cd", out=.03), on(cut, .52, 1.65, .5, 2.95, "#b9ab97", out=.05), on(cut, .45, 1.72, 2.95, 3.15, "#cfc9bc", out=.12)] + [on(cut, .52, 1.65, .6 + .12 * i, .62 + .12 * i, "#9f927f", out=.056, near=.03) for i in range(20)]
    b += [on(cut, .5, 1.6, 3.95, 6.55, trim, out=.06)] + glazed(cut, .68, 1.42, 4.05, 6.3, frame, glass, 1, (5.5,), out=.09)
    b += [on(cut, .02, 2.06, 3.72, 3.9, "#cfccc4", out=.95), on(cut, -.02, 2.1, 3.9, 3.96, brick, out=1.0)] + [on(cut, a, a + .16, y0, y1, "#cfccc4", out=o) for a in (.2, 1.72) for y0, y1, o in ((3.5, 3.72, .8), (3.3, 3.5, .5), (3.12, 3.3, .25))]
    b += [on(cut, .02, 2.06, y, y + .04, iron, out=.95, near=.91) for y in (4.06, 4.86)] + [on(cut, a, a + .04, y, y + .04, iron, out=.95) for a in (.02, 2.02) for y in (4.06, 4.86)]
    b += [on(cut, .04 + .125 * i, .06 + .125 * i, 3.96, 4.5, iron, out=1.0, near=.98) for i in range(17)] + [on(cut, .04 + .125 * i, .06 + .125 * i, 4.5, 4.88, iron, out=.945, near=.925) for i in range(17)]
    b += [on(cut, a, a + .02, 3.96, 4.88, iron, out=.2 + .15 * i, near=.18 + .15 * i) for a in (.03, 2.03) for i in range(5)]
    q = along(cut)
    b += [face(cut, [(0, 7.3), (long, 7.3), (long, 8.6), (long / 2, 9.75), (0, 8.6)], wall, out=.03, near=-.3), spire([q(-.08, .06), q(long + .08, .06), q(long + .08, 3.0), q(-.08, 3.0)], [q(long / 2, .06), q(long / 2, 3.0)], 8.55, 9.85, tile)]
    b += [pipe(front, s, .1, 7.9, "#6b3a33", out=.16) for s in (.12, 4.5, 8.42)]
    # The roof: a ridge along the street, hipped to Żabia; a lower wing behind.
    b += [spire([(6.6, .1), (8.5, .1), (10.0, 1.62), (10.35, 1.95), (10.4, 11.25), (6.6, 11.25)], [(6.6, 5.65)], 8.1, ridge, tile), slab(10.3, 10.45, 1.9, 9.2, 7.95, 8.12, "#5a2f28")]
    b += [w for a in (.95, 4.75) for y in (1.55, 4.85) for w in glazed(side, a - .55, a + .55, y, y + 1.45, frame, glass, 2) + [on(side, a - .65, a + .65, y - .1, y - .02, trim, out=.12)]]
    windows = [dict(at_m=11.4, width_m=1.1, sill_m=1.55, height_m=1.4, frame=frame), dict(at_m=10.0, width_m=.95, sill_m=.3, height_m=2.2, color="#4a3a34", frame="#4a3a34", steps=2)]
    town("245869499", "Dom na rogu z balkonem, ul. Wojska Polskiego 4",
         "a corner house of two storeys and an attic in grey plaster on a foot of red brick, the ground floor drawn with thin pale lines; two windows on each floor, those upstairs in moulded frames; the attic rises in two "
         "plastered gables between pieces of tiled eave; the corner to Żabia is cut: a door behind a beige roller shutter, above it a balcony with a bowed black railing on scrolled consoles before a tall window, and a small gable of its own; "
         "roof of dark red tiles. Seen: the front, the cut corner and the side to Żabia, September 2024. The wing behind and the rear are estimates.",
         dict(wall=wall, side=wall, gable=wall, trim=trim, plinth=brick, roof=tile, frame=frame, door="#4a3a34", glass=glass, chimney="#a08a6c", panes=[glass]),
         eave_m=eave, plinth_m=.8, quiet_sides=dict(levels=[dict(sill_m=1.5, height_m=1.4, width_m=1.1), dict(sill_m=4.8, height_m=1.4, width_m=1.1)], seed=9499, door=False), blank=["left"],
         annexes=[dict(rect_m=[-1, 11, 11.2, 15], height_m=7.1, color=wall)], facades=dict(right=dict(plain=True, openings=windows)),
         roof=dict(overhang_m=0, dormers=[], parts=[dict(kind="gable", ridge="parallel", ridge_m=ridge, eave_m=eave, rect_m=[0, 6.6, .1, 11.2], color=tile, verge_m=[0, 0]),
                                                     dict(kind="gable", ridge="perpendicular", ridge_m=9.7, eave_m=7.1, rect_m=[3.0, 7.4, 8.0, 14.15], color=tile, verge_m=[0, .3])]),
         blocks=b, **dict(bare(), chimneys=[dict(t_m=3.0, d_m=5.8, top_m=11.9), dict(t_m=6.4, d_m=6.6, top_m=11.7)]))


def entries(h):
    out = []
    town = writers(out, DATES, view("ulice Wojska Polskiego, Żabia i Jonkajtysa", "2024-09"), "Every street side read off Street View")[0]
    pharmacy(town)
    bank(town)
    pavilions(town)
    corner_four(town)
    for e in out:                                    # the sides were measured, not estimated; the automatic survey of no. 2A had called its roof flat
        e["evidence"] = "Heights from the GUGiK surface model. Every street" + e["evidence"].replace(" Opening sizes, the sides and the back are estimates.", "").split("Every street", 1)[1]
    return unlined(out)
