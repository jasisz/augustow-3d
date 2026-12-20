"""The concrete footbridge over ul. 29 Listopada by the canal: a ramp along the water, the span over the road, a ramp coiling down where the mill stood, and two pairs of stairs.

Courses and lamps: OpenStreetMap (its own ways are in `gone_ways` of area.json; three "trees" that the height model found on the deck are out of trees.json). Looks: Street View of May 2026 and a satellite picture (looked at, not copied). Levels: the terrain model at the feet, the rest estimated from the photographs.
"""
from math import hypot

from studzieniczna import _Parts

NODE, ORIGIN = 846040438, (-42.7, -7.1)                              # the viewpoint on the corner of the bridge; metres east and north of 22.9955, 53.8437
GROUND = 122.78                                                      # the terrain under it; every level below is in metres above the sea
TOP = 130.1
GREY, PALE, RED, STEEL = "#a9aaa6", "#c9ccca", "#a3605a", "#4d5b66"
BLUE, STRIPE = "#7288b0", "#6d4a42"
NORTH = [(22.7, 66.4), (20.7, 66.5), (18.5, 66.3), (16.3, 65.9), (14.5, 65.4), (12.4, 64.4), (10.8, 63.2), (9.4, 61.8), (-42.7, -7.1)]
SPAN = [(-42.7, -7.1), (-13.2, -28.6)]
COIL = [(-13.2, -28.6), (.6, -38.3), (3.5, -39.8), (6.3, -40.7), (9.3, -41.2), (12.4, -41.1), (15.5, -40.5), (18.5, -39.1), (20.8, -37.4), (22.8, -35.1), (24.1, -32.8), (25.3, -29.4), (25.8, -26.4),
        (25.6, -23.4), (24.7, -20.1), (23.6, -17.3), (21.4, -14.5), (18.7, -12.2), (15.7, -10.5), (13.2, -9.6), (9.7, -9.2), (6.7, -9.4), (3.6, -10.3), (.9, -11.6), (-1.5, -13.0), (-3.4, -13.6)]
LAMPS = [(-39.2, -11.3), (-24.2, -22.5), (-14.3, -29.4), (-7.8, -34.7), (-.1, -40), (9.1, -43), (18.7, -41.2), (25.6, -33.4), (27.5, -23.3), (23, -13.8), (13.5, -7.9), (2.8, -8.6),
         (-40, -.5), (-28.2, 15), (-16.7, 30.2), (-5.1, 45.3), (6.5, 60.8)]
WAYS = ["71001897", "991346443", "991346444", "991346445", "991346446", "991346447", "991346448", "991346449", "991346450", "991346451"]


def footbridge():
    P = _Parts()
    at = lambda p, y: (round(p[0] - ORIGIN[0], 3), round(p[1] - ORIGIN[1], 3), round(y - GROUND, 3))  # noqa: E731
    beam = lambda a, ya, b, yb, w, h, c: P.beam(at(a, ya), at(b, yb), w, h, c)  # noqa: E731

    def spot(line, s):
        for a, b in zip(line, line[1:]):
            n = hypot(b[0] - a[0], b[1] - a[1])
            if s <= n or b is line[-1]:
                return (a[0] + (b[0] - a[0]) * s / n, a[1] + (b[1] - a[1]) * s / n), ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
            s -= n

    long_of = lambda line: sum(hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(line, line[1:]))  # noqa: E731

    def rail(points, gap=.3):
        """Two rails on upright bars through (place, level of the walk)."""
        for (a, ya), (b, yb) in zip(points, points[1:]):
            n = hypot(b[0] - a[0], b[1] - a[1])
            if n < .05:
                continue
            for h, w in ((.16, .05), (1.02, .05), (1.16, .07)):
                beam(a, ya + h, b, yb + h, w, .05, STEEL)
            for k in range(max(1, round(n / gap))):
                f = (k + .5) / max(1, round(n / gap))
                p, y = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f), ya + (yb - ya) * f
                thick = .06 if k % 6 == 0 else .025
                P.beam(at(p, y - (.15 if k % 6 == 0 else -.16)), at((p[0] + .004, p[1]), y + 1.14), thick, thick, STEEL)

    def deck(line, y0, y1, wide=3.1, deep=.55, open_left=(), open_right=()):
        total, edge = long_of(line), {-1: [], 1: []}
        level = lambda s: y0 + (y1 - y0) * s / total  # noqa: E731
        marks, run = [0.0], 0.0
        for a, b in zip(line, line[1:]):
            run += hypot(b[0] - a[0], b[1] - a[1])
            marks.append(run)
        for i, s in enumerate(marks):                                # mitred edges
            p = line[i]
            u = spot(line, max(0, s - .01))[1] if i else spot(line, 0)[1]
            v = spot(line, min(total, s + .01))[1] if i < len(line) - 1 else u
            m = (u[0] + v[0], u[1] + v[1])
            m = (m[0] / hypot(*m), m[1] / hypot(*m))
            for q in (-1, 1):
                edge[q].append(((p[0] + q * m[1] * wide / 2, p[1] - q * m[0] * wide / 2), level(s)))
        for (a, b), s0, s1 in zip(zip(line, line[1:]), marks, marks[1:]):
            n = s1 - s0
            e = min(.35, n * .12) if len(line) > 2 else 0
            a, b = (a[0] - (b[0] - a[0]) / n * e, a[1] - (b[1] - a[1]) / n * e), (b[0] + (b[0] - a[0]) / n * e, b[1] + (b[1] - a[1]) / n * e)
            ya, yb = level(s0 - e), level(s1 + e)
            beam(a, ya - .02, b, yb - .02, wide - .34, .06, RED)
            beam(a, ya - .16, b, yb - .16, wide + .1, .24, PALE)
            beam(a, ya - .28 - deep / 2, b, yb - .28 - deep / 2, wide * .56, deep, GREY)
        for q, gaps in ((-1, open_left), (1, open_right)):
            for (a, ya), (b, yb) in zip(edge[q], edge[q][1:]):       # the raised edge the railing stands on
                beam(a, ya + .03, b, yb + .03, .16, .14, PALE)
            pts, s = edge[q], marks
            if not gaps:
                rail(pts)
            for g0, g1 in gaps:
                a, b = pts[0], pts[-1]
                cut = lambda f: ((a[0][0] + (b[0][0] - a[0][0]) * f, a[0][1] + (b[0][1] - a[0][1]) * f), a[1] + (b[1] - a[1]) * f)  # noqa: E731
                if g0 > 0:
                    rail([a, cut(g0 / total)])
                if g1 < total:
                    rail([cut(g1 / total), b])
        return level, total

    def pillar(p, top, foot, r=.62):
        """A round leg with blue bands between thin brown stripes, opening like a cup under the deck."""
        x, n = p[0] - ORIGIN[0], p[1] - ORIGIN[1]
        low, high = foot - GROUND - 1.2, top - GROUND
        cup = min(1.1, (high - low) * .4)
        P.drum(r, r * 1.75, high - cup, high, PALE, (x, n), 14)
        P.drum(r, r, low, high - cup, PALE, (x, n), 14)
        y = foot - GROUND + .1
        while y + .8 < high - cup:
            P.drum(r + .012, r + .012, y, y + .62, BLUE, (x, n), 14)
            P.drum(r + .02, r + .02, y + .68, y + .76, STRIPE, (x, n), 14)
            y += .98

    def stair(a, ya, b, yb, wide=2.3):
        """A flight on a sloping slab, with a short landing at each end."""
        n = hypot(b[0] - a[0], b[1] - a[1])
        u = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
        go = lambda s: (a[0] + u[0] * s, a[1] + u[1] * s)  # noqa: E731
        count = max(2, round((ya - yb) / .155))
        turns = 2 if count > 16 else 1                               # a long flight rests half way
        rest = 1.2 if turns == 2 else 0
        run = min(.32, (n - 1.2 - rest) / count)
        lead = (n - run * count - rest) / 2
        marks, s, y = [(a, ya), (go(lead), ya)], lead, ya
        beam(a, ya - .12, go(lead), ya - .12, wide, .24, PALE)
        for t in range(turns):
            m = count // 2 if t == 0 and turns == 2 else count - (count // 2 if turns == 2 else 0)
            fall = (ya - yb) * m / count
            for k in range(m):
                beam(go(s + run * k), y - fall * (k + 1) / m + .05, go(s + run * (k + 1)), y - fall * (k + 1) / m + .05, wide - .3, .1, RED)
            beam(go(s), y - .28, go(s + run * m), y - fall - .28, wide, .34, GREY)
            s, y = s + run * m, y - fall
            marks.append((go(s), y))
            if t == 0 and turns == 2:
                beam(go(s), y - .12, go(s + rest), y - .12, wide, .24, PALE)
                s += rest
                marks.append((go(s), y))
        beam(go(s), yb - .12, b, yb - .12, wide, .24, PALE)
        marks.append((b, yb))
        for q in (-1, 1):
            rail([((p[0] + q * u[1] * (wide / 2 - .08), p[1] - q * u[0] * (wide / 2 - .08)), y) for p, y in marks], .34)

    level, total = deck(NORTH, 123.95, TOP)
    for s in (24, 37, 50, 63, 76, 89, 102):
        pillar(spot(NORTH, s)[0], level(s) - .8, 122.0, .55)
    deck(SPAN, TOP, TOP, 3.7, .75, open_right=((2.4, 5.8), (33.3, 36.5)))
    for s, foot in ((.2, 121.2), (8.5, 124.2), (25.6, 123.0), (33.8, 121.6)):
        pillar(spot(SPAN, s)[0], TOP - 1.0, foot, .72)
    level, total = deck(COIL, TOP, 124.1)
    for s in (12, 23, 34, 45, 56, 67, 78):
        if level(s) - 121 > 1.8:
            pillar(spot(COIL, s)[0], level(s) - .8, 120.6, .55)
    for p in (ORIGIN, SPAN[1]):                                      # the round look-outs on both corners
        x, n = p[0] - ORIGIN[0], p[1] - ORIGIN[1]
        P.drum(2.35, 2.35, TOP - GROUND - .3, TOP - GROUND - .04, PALE, (x, n), 20)
        P.drum(2.1, 2.1, TOP - GROUND - .05, TOP - GROUND + .012, RED, (x, n), 20)
    for a, b, c, d, foot in (((-39.5, -9.4), (-43.9, -15.2), (-41.9, -16.9), (-33.3, -5.5), 124.5), ((-14.6, -27.6), (-18.7, -33.2), (-16.4, -34.8), (-8.2, -23.2), 123.4)):
        half = foot + (TOP - foot) * .62
        stair(a, TOP, b, half)
        u = ((c[0] - b[0]), (c[1] - b[1]))
        m = hypot(*u)
        u = (u[0] / m, u[1] / m)
        beam((b[0] - u[0] * 1.2, b[1] - u[1] * 1.2), half - .13, (c[0] + u[0] * 1.2, c[1] + u[1] * 1.2), half - .13, 2.6, .26, PALE)
        v = ((b[0] - a[0]), (b[1] - a[1]))
        k = hypot(*v)
        v = (v[0] / k * 1.25, v[1] / k * 1.25)
        rail([((b[0] - u[0] * 1.2 + v[0], b[1] - u[1] * 1.2 + v[1]), half), ((c[0] + u[0] * 1.2 + v[0], c[1] + u[1] * 1.2 + v[1]), half)])
        pillar(((b[0] + c[0]) / 2, (b[1] + c[1]) / 2), half - .26, foot - 2.6, .5)
        stair(c, half, d, foot)
    for p in LAMPS:                                                  # each lamp on the edge of the deck, its head over the walk
        best = min((hypot(q[0] - p[0], q[1] - p[1]), y, q) for line, y0, y1 in ((NORTH, 123.95, TOP), (SPAN, TOP, TOP), (COIL, TOP, 124.1))
                   for s in [long_of(line) * k / 200 for k in range(201)] for q, y in [(spot(line, s)[0], y0 + (y1 - y0) * s / long_of(line))])
        away, y, q = best
        u = ((p[0] - q[0]) / away, (p[1] - q[1]) / away)
        side = 1.72 if y < TOP else 2.0
        foot, head = (q[0] + u[0] * side, q[1] + u[1] * side), (q[0] + u[0] * (side - .75), q[1] + u[1] * (side - .75))
        P.beam(at(foot, y - .3), at((foot[0] + .004, foot[1]), y + 3.9), .1, .1, "#8d949a")
        beam(foot, y + 3.9, head, y + 4.1, .07, .07, "#8d949a")
        beam((head[0] + u[0] * .25, head[1] + u[1] * .25), y + 4.1, (head[0] - u[0] * .3, head[1] - u[1] * .3), y + 4.15, .3, .12, "#5c6268")
    sources = [dict(name="OpenStreetMap contributors", url=f"https://www.openstreetmap.org/node/{NODE}", license="ODbL", date="2026-12-19", status="Observed"),
               dict(name="Google Street View, ulica 29 Listopada, May 2026 (looked at in a browser; visual reference only, not copied)", url="https://www.google.com/maps",
                    license="(c) Google; consulted as reference", date="2026-05", status="Observed")]
    return dict(target=f"osm-node-{NODE}-memorial-0", recipe="stacked_shapes", name="Kładka nad ulicą 29 Listopada", params=dict(parts=P),
                evidence="Courses of the ramps, stairs and lamps from OpenStreetMap; the grey beams, red walks, legs with blue bands and dark railings read off Street View of May 2026. "
                         "The height of the span (about 5.5 m over the road), the number and places of the legs and the number of steps are estimates.", sources=sources)
