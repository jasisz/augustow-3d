"""Christmas on the Rynek: writes decorations.json, the festive decorations of today's view (Tyaicoon/harness/decorations.py).

    ../Tyaicoon/.venv/bin/python tools/swieta.py

Drawn after press photographs of the evening of 5 December 2026 and of earlier years (looked at, none copied): the cone-shaped
tree with four red bands and bows and a star, the winged ornaments on the lamp posts, the sleigh with reindeer, the fountain of
lights in the park, the wreath with the greeting, the strings of bulbs from post to post around the park and the young trees in
lights. Sizes are estimated from people in the pictures. The posts and the fountain are the surveyed ones; the tree
stands behind the stone half-circle, as a resident says; the sleigh and the wreath stand where the pictures show them against the row of spruces and the houses, to a few metres."""

import json
import math
import random
import re
from pathlib import Path
from xml.etree import ElementTree

import napis
from shapely import STRtree
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

STUDY = Path(__file__).resolve().parent.parent
WARM, GOLD, COOL, RED, GREEN = "#ffc46b", "#ffb347", "#d6e8ff", "#ff3b2e", "#1c4022"
ROD = "#c98a2c"
R = random.Random(1557)                                    # the year of the town charter
TAU = 2 * math.pi
r3 = lambda p: [round(v, 3) for v in p]                    # noqa: E731


class Model:
    def __init__(self):
        self.solids, self.tubes, self.bulbs, self.pools = [], [], [], []

    def solid(self, color, vertices, faces, glow=0):
        self.solids.append(dict(color=color, glow=glow, vertices=[r3(v) for v in vertices], faces=[list(f) for f in faces]))

    def tube(self, color, path, radius=.02, glow=2.5, every=None, size=.16, bulb=None):
        """A line of light; with `every`, bulbs along it too, which carry its shine."""
        self.tubes.append(dict(color=color, radius_m=radius, glow=glow, path=[r3(p) for p in path]))
        if every:
            self.bulb(bulb or color, along(path, every), size)

    def bulb(self, color, at, size=.2):
        self.bulbs.append(dict(color=color, size_m=size, at=[r3(p) for p in at]))

    def pool(self, color, at, radius, strength):
        self.pools.append(dict(color=color, at=r3(at), radius_m=radius, strength=strength))

    def lathe(self, color, profile, sides=20, glow=0):
        V = [(r * math.cos(TAU * k / sides), r * math.sin(TAU * k / sides), h) for r, h in profile for k in range(sides)]
        F = []
        for i in range(len(profile) - 1):
            for k in range(sides):
                a, b, c, d = i * sides + k, i * sides + (k + 1) % sides, (i + 1) * sides + k, (i + 1) * sides + (k + 1) % sides
                F += [(a, b, d), (a, d, c)]
        self.solid(color, V, F, glow)

    def box(self, color, lo, hi, glow=0):
        V = [(x, y, z) for z in (lo[2], hi[2]) for y in (lo[1], hi[1]) for x in (lo[0], hi[0])]
        F = [(0, 2, 1), (1, 2, 3), (4, 5, 6), (5, 7, 6), (0, 1, 4), (1, 5, 4), (2, 6, 3), (3, 6, 7), (0, 4, 2), (2, 4, 6), (1, 3, 5), (3, 7, 5)]
        self.solid(color, V, F, glow)

    def json(self):
        return {k: v for k, v in vars(self).items() if v}


def along(path, every):
    out, left = [], every / 2
    for a, b in zip(path, path[1:]):
        d = math.dist(a, b)
        while left < d:
            out.append([a[k] + (b[k] - a[k]) * left / d for k in range(3)])
            left += every
        left -= d
    return out


def smooth(points, n=6):
    """A Catmull-Rom curve through the points."""
    P = [points[0], *points, points[-1]]
    out = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for i in range(n):
            t = i / n
            out.append([.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t
                              + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in range(len(b))])
    return [*out, list(points[-1])]


ring = lambda r, h, n=32: [(r * math.cos(TAU * k / n), r * math.sin(TAU * k / n), h) for k in range(n + 1)]  # noqa: E731


def tree(height=7.7, foot=1.6, top=.2):
    m = Model()
    radius = lambda h: foot + (top - foot) * (h - .5) / (height - .5)  # noqa: E731
    m.lathe("#2c2a28", [(1.35, 0), (1.35, .5)])
    tiers = 13                                             # shallow tiers, so that the cone is not a smooth one by day
    profile = []
    for i in range(tiers):
        h0, h1 = .45 + (height - .45) * i / tiers, .45 + (height - .45) * (i + 1) / tiers
        profile += [(radius(h0) + .05, h0), (radius(h1) - .02, h1)]
    m.lathe(GREEN, [(.05, .45), *profile, (0, height)], 28, .6)
    white, colored = [], {"#ff5a48": [], "#6fa0ff": []}
    n = 1150
    for i in range(n):                                     # even over the surface: the share grows with the square from the top
        h = height - (height - .5) * math.sqrt((i + .5) / n)
        a = i * 2.39996 + R.uniform(-.2, .2)
        p = ((radius(h) + .09) * math.cos(a), (radius(h) + .09) * math.sin(a), h)
        (white if i % 16 else colored["#ff5a48" if i % 32 else "#6fa0ff"]).append(p)
    m.bulb(WARM, white[::2], .27)
    m.bulb("#ffe0ae", white[1::2], .22)
    for color, at in colored.items():
        m.bulb(color, at, .24)
    for k, share in enumerate((.13, .36, .6, .83)):
        h, half = .5 + (height - .5) * share, .17 - .03 * k
        m.lathe("#a3130f", [(radius(h - half) + .12, h - half), (radius(h + half) + .12, h + half)], 28, .35)
        for q in (h - half, h + half):
            m.tube(RED, ring(radius(q) + .14, q), .018, 3, .16, .2, "#ff6a52")
        for bow in range(3):
            a = TAU * bow / 3 + .5 * k + .4
            size = 1.0 - .17 * k
            out = radius(h) + .2
            at = lambda u, v, a=a, h=h, out=out, size=size: (out * math.cos(a) - u * size * math.sin(a),  # noqa: E731
                                                             out * math.sin(a) + u * size * math.cos(a), h + v * size)
            for s in (-1, 1):
                loop = [(0, 0), (.2 * s, .2), (.42 * s, .24), (.45 * s, 0), (.3 * s, -.1), (0, 0)]
                tail = [(0, 0), (.13 * s, -.2), (.2 * s, -.5), (.34 * s, -.47), (.2 * s, -.1), (0, 0)]
                for shape in (loop, tail):
                    m.solid("#c01a14", [at(u, v) for u, v in shape[:-1]], [(0, i, i + 1) for i in range(1, len(shape) - 2)], .4)
                    m.tube(RED, [at(*p) for p in shape], .016, 3, .13, .17, "#ff7a62")
    for turn in (0, math.pi / 2):                          # a star that shows from every side
        c, s = math.cos(turn), math.sin(turn)
        for k in range(8):
            a = TAU * k / 8
            length = (.62, .34)[k % 2]
            tip = (length * math.cos(a) * c, length * math.cos(a) * s, height + .62 + length * math.sin(a))
            m.tube("#ffe9b8", [(0, 0, height + .62), tip], .022, 5, .09, .26, "#ffdf9a")
    m.bulb("#ffe7b5", [(0, 0, height + .62)], 1.5)
    m.pool(WARM, (0, 0, .04), 9, .55)
    return m


def wings(column=0):
    """The ornament of a lamp post: pointed petals, bright at the edge, with warm lights inside; both faces alike. With `column`,
    the height of its middle over the ground, it grows out of a waisted lattice of lights that stands around the post."""
    m = Model()
    petals = [[(0, -.55), (.22, -.2), (.3, .15), (.16, .5), (0, .8)], [(0, -.55), (.45, -.35), (.8, .1), (.86, .85), (.5, .45), (.3, .15)]]
    for shape in petals:
        for s in (-1, 1):
            path = [(.14 + 0 * u, s * u, v) for u, v in smooth(shape, 4)]
            m.tube(COOL, path, .02, 4, .085, .2, COOL)
    inside = []
    while len(inside) < 46:
        u, v = R.uniform(-.75, .75), R.uniform(-.4, .7)
        if abs(u) < .28 or abs(v - (abs(u) * .9 - .1)) < .3:
            inside.append((.14, u, v))
    m.bulb(WARM, inside, .15)
    m.bulb("#cfe0ff", [(.14, 0, .1)], 1.5)
    if column:
        waist = lambda t: .24 + (.95 * (.66 - t) ** 1.4 if t < .66 else 1.5 * (t - .66) ** 1.4)  # noqa: E731   radius from the ground (0) to the petals (1)
        for way in (-1, 1):
            for k in range(6):
                path = [(waist(t) * math.cos(TAU * k / 6 + way * 1.35 * t), waist(t) * math.sin(TAU * k / 6 + way * 1.35 * t), -column + .04 + (column - .4) * t) for t in [j / 12 for j in range(13)]]
                m.tube(COOL, path, .013, 3.5, .17, .17)
        m.tube(COOL, ring(waist(0), -column + .04, 14), .016, 3.5, .16, .17)
        m.pool("#c4d8ff", (0, 0, -column + .05), 2.4, .3)
    return m


def light_fountain():
    m = Model()
    for h, r in ((.62, 3.0), (1.0, 3.0)):
        m.tube(COOL, ring(r, h, 48), .025, 4, .13, .18)
    scrolls = 14
    for k in range(scrolls):                               # hanging loops along the rim
        a0, a1 = TAU * k / scrolls, TAU * (k + 1) / scrolls
        arc = [(3.03 * math.cos(a0 + (a1 - a0) * t / 6), 3.03 * math.sin(a0 + (a1 - a0) * t / 6), .98 - .3 * math.sin(math.pi * t / 6)) for t in range(7)]
        m.tube("#9cc4ff", arc, .018, 4, .12, .16)
    column = [(1.25, 1.0), (1.25, 1.55), (.62, 1.6), (.55, 3.6), (1.2, 4.05), (1.25, 4.2), (.4, 4.3), (.34, 5.3), (.62, 5.6), (.66, 5.72)]
    for k in range(14):
        a = TAU * k / 14
        m.tube(GOLD, [(r * math.cos(a), r * math.sin(a), h) for r, h in column], .012, 1.6, .1, .15, WARM)
    for r, h in ((1.25, 1.0), (1.25, 1.55), (.56, 2.6), (1.25, 4.2), (.66, 5.72)):
        m.tube(GOLD, ring(r, h, 24), .02, 3, .1, .16, WARM)
    for k in range(10):                                    # the water: arcs that fall from the bowl
        a = TAU * k / 10
        arc = smooth([(1.25, 4.2), (1.7, 4.15), (1.95, 3.6), (2.05, 2.5), (2.1, 1.3)], 4)
        m.tube(COOL, [(r * math.cos(a), r * math.sin(a), h) for r, h in arc], .014, 3, .16, .17)
    for s in (-1, 1):                                      # the plume on top
        m.tube("#9cc4ff", [(s * u, 0, h) for u, h in smooth([(0, 5.7), (.12, 6.3), (.42, 6.55), (.5, 6.2), (.3, 6.1)], 5)], .016, 4, .08, .17)
    m.tube("#9cc4ff", [(0, 0, 5.7), (0, 0, 6.9)], .016, 4, .1, .18)
    m.pool("#8fb4ff", (0, 0, .06), 6, .3)
    m.pool(WARM, (0, 0, .07), 4, .3)
    return m


def sleigh():
    """The sleigh of golden rods with its red bench, and two reindeer in front of it (toward the east)."""
    m = Model()
    side = smooth([(-1.7, 1.75), (-1.55, .85), (-.9, .5), (.1, .5), (.6, .75), (.85, 1.25), (1.25, 1.35)], 6)
    for y in (-.75, .75):
        m.tube(ROD, [(x, y, h) for x, h in side], .024, 1.3, .06, .2, WARM)
        m.tube(ROD, [(-1.7, y, 1.75), (-.7, y, 1.25), (.6, y, .8)], 0.020, 1.2, 0.064, 0.20, WARM)
        m.tube(ROD, [(x, y, h) for x, h in smooth([(-1.9, .12), (.9, .12), (1.5, .3), (1.6, .7), (1.35, .8)], 5)], 0.020, 1.2, 0.080, 0.19, WARM)
        for x in (-1.2, .3):
            m.tube(ROD, [(x, y, .12), (x, y, .55)], .02, 1.2)
    rows = []
    for k in range(10):                                    # net of small lights over the back and the front
        for x, h in (side[2], side[5], side[9], side[-6], side[-3]):
            rows.append((x + R.uniform(-.06, .06), -.7 + 1.4 * k / 9, h + R.uniform(-.05, .05)))
    m.bulb(WARM, rows, .17)
    net = []                                               # and over both sides, between the rail and the seat
    for y in (-.76, .76):
        for x, h in side[3:-8]:
            top = 1.75 - (x + 1.7) * .42
            net += [(x + R.uniform(-.05, .05), y, h + (top - h) * t) for t in (.2, .4, .6, .8) if top > h]
    m.bulb("#ffd58f", net, .16)
    m.box("#a51512", (-1.25, -.65, .6), (-.4, .65, .95), .25)
    m.solid("#a51512", [(-1.45, -.65, .9), (-1.45, .65, .9), (-1.62, .65, 1.65), (-1.62, -.65, 1.65)], [(0, 1, 2), (0, 2, 3)], .25)
    for x0, y in ((3.0, -.6), (3.0, .6)):
        for r in (-.24, 0, .24):                           # the body: a barrel of rods
            for h in (-.24, .24):
                m.tube(ROD, [(x0 - .65, y + r, 1.15 + h), (x0 + .65, y + r, 1.15 + h)], 0.018, 1.2, 0.088, 0.17, WARM)
        m.bulb(WARM, [(x0 - .62 + 1.24 * k / 69, y + .3 * math.cos(2.4 * k), 1.15 + .3 * math.sin(2.4 * k)) for k in range(70)], .17)
        for x in (-.65, 0, .65):
            m.tube(ROD, [(x0 + x, y + .3 * math.cos(TAU * k / 10), 1.15 + .3 * math.sin(TAU * k / 10)) for k in range(11)], 0.018, 1.2, 0.080, 0.17, WARM)
        for x in (-.55, .55):
            for s in (-.18, .18):
                m.tube(ROD, [(x0 + x, y + s, .95), (x0 + x + .04, y + s, 0)], 0.020, 1.2, 0.104, 0.17, WARM)
        m.tube(ROD, smooth([(x0 + .6, y, 1.35), (x0 + .85, y, 1.8), (x0 + 1.0, y, 2.0), (x0 + 1.35, y, 1.85)], 4), 0.020, 1.2, 0.056, 0.19, WARM)
        for s in (-1, 1):
            m.tube(ROD, smooth([(x0 + .98, y, 2.05), (x0 + .85, y + .22 * s, 2.35), (x0 + .95, y + .38 * s, 2.75)], 4), 0.016, 1.2, 0.064, 0.18, WARM)
            m.tube(ROD, [(x0 + .87, y + .27 * s, 2.45), (x0 + 1.1, y + .3 * s, 2.62)], 0.014, 1.2, 0.064, 0.17, WARM)
        m.bulb("#ff3a2a", [(x0 + 1.38, y, 1.85)], .4)
    m.pool(GOLD, (0, 0, .05), 4, .5)
    m.pool(GOLD, (3.1, 0, .05), 3, .4)
    return m


def greeting():
    """The wreath with "Wesołych" in cool script and "ŚWIĄT" in warm outlined letters; it faces south."""
    m = Model()
    middle, big = 1.75, 1.15
    for k in range(3):
        r = big + (-.09, 0, .09)[k]
        m.tube(("#1d4a26", "#173d20", "#235a2d")[k], [(x, (.05, -.04, .05)[k], h + middle) for x, h, _ in ring(r, 0, 36)], .1, 0)
    dots = [(big + R.uniform(-.17, .17), TAU * k / 150) for k in range(150)]
    P = [(r * math.cos(a), -.12, middle + r * math.sin(a)) for r, a in dots]
    m.bulb(WARM, [p for i, p in enumerate(P) if i % 4], .15)
    m.bulb("#ff5040", P[::8], .19)
    m.bulb("#8fc0ff", P[4::8], .16)
    for s in (-1, 1):
        for shape in ([(0, 0), (.18 * s, .2), (.42 * s, .22), (.4 * s, -.08), (0, 0)], [(0, 0), (.1 * s, -.42), (.27 * s, -.4), (.12 * s, 0)]):
            m.solid("#d01f1a", [(u, -.2, middle + big + .02 + v) for u, v in shape], [(0, i, i + 1) for i in range(1, len(shape) - 1)], .3)
    write = lambda strokes, x0, y0, k: [[(x0 + x * k, -.26, y0 + y * k) for x, y in smooth(s, 5)] for s in strokes]  # noqa: E731
    script = [
        [(-.1, 1.5), (.15, 1.7), (.3, 1.5), (.3, .4), (.5, 0), (.75, .5), (.95, 1.5), (.95, .5), (1.15, 0), (1.45, .6), (1.6, 1.7), (1.85, 1.75)],       # W
        [(1.7, .35), (2.0, .5), (2.15, .8), (1.95, 1.0), (1.75, .6), (1.85, .1), (2.15, 0), (2.45, .3), (2.65, .95), (2.8, .5), (2.7, .05), (2.45, .1)],  # es
        [(2.75, .1), (3.0, .3), (3.35, .95), (3.1, .75), (3.05, .25), (3.3, 0), (3.6, .35), (3.5, .85), (3.35, .95), (3.7, .75)],                        # o
        [(3.7, .75), (4.1, 1.4), (4.1, 1.8), (3.95, 1.6), (3.9, .3), (4.1, 0), (4.35, .3)], [(3.65, .75), (4.35, 1.15)],                                 # l with its stroke
        [(4.35, .3), (4.45, .95), (4.5, .3), (4.7, .05), (4.95, .5), (5.0, .95), (4.95, 0), (4.75, -.65), (4.5, -.6), (4.75, -.15), (5.3, .3)],          # y
        [(5.75, .85), (5.5, .95), (5.3, .6), (5.4, .1), (5.65, 0), (6.0, .35), (6.3, 1.4), (6.25, 1.8), (6.1, 1.5), (6.05, 0), (6.25, .7), (6.5, .9), (6.6, .5), (6.6, .1), (6.8, 0), (7.1, .3)],  # ch
        [(.9, -.42), (2.5, -.32), (5.4, -.86), (7.2, -.42)]]
    for path in write(script, -1.33, 1.38, .38):
        m.tube("#bfe4ff", path, .022, 6, .055, .17, "#7cc4ff")
    letters = {
        "S": [[(.62, .82), (.45, 1), (.2, .95), (.12, .73), (.35, .55), (.6, .38), (.55, .1), (.3, 0), (.05, .15)], [(.3, 1.22), (.48, 1.42)]],
        "W": [[(0, 1), (.22, 0), (.45, .75), (.68, 0), (.9, 1)]], "I": [[(.1, 0), (.1, 1)]],
        "A": [[(0, 0), (.38, 1), (.76, 0)], [(.16, .34), (.6, .34)], [(.76, 0), (.66, -.2), (.82, -.28)]], "T": [[(0, 1), (.8, 1)], [(.4, 1), (.4, 0)]]}
    x = -1.35
    for letter, advance in (("S", .84), ("W", 1.12), ("I", .42), ("A", .98), ("T", .8)):
        k = .66
        strokes = [LineString([(x + u * k, .13 + v * k) for u, v in (smooth(s, 5) if letter == "S" and len(s) > 2 else s)]) for s in letters[letter]]
        shape = unary_union([s.buffer(.075, quad_segs=3) for s in strokes])
        for piece in getattr(shape, "geoms", [shape]):
            for line in (piece.exterior, *piece.interiors):
                m.tube("#ffd9a0", [(u, -.3, v) for u, v in line.simplify(.008).coords], .02, 6, .06, .19, GOLD)
        x += advance * k
    m.pool("#ffcf90", (0, -.9, .05), 2.8, .7)
    return m


def crown(height=5.6, width=3.4, count=240, seed=0):
    """The lights wound around a young tree: along limbs that rise from the trunk."""
    m, q = Model(), random.Random(seed)
    at = [(.13 * math.cos(24 * h), .13 * math.sin(24 * h), h) for h in [.4 + .045 * k for k in range(40)]]
    limbs = 15
    for k in range(limbs):
        a, up = TAU * k * .381966, k / (limbs - 1)
        reach = width / 2 * (1 - .55 * up) * q.uniform(.8, 1.1)
        end = (reach * math.cos(a), reach * math.sin(a), 2.7 + (height - 2.7) * up + .4)
        foot = (0, 0, 1.7 + (height - 3) * up * .8)
        n = (count - len(at)) // limbs
        for i in range(n):
            t = (i + 1) / n
            at.append([foot[j] + (end[j] - foot[j]) * t ** (.8 if j < 2 else 1.15) + q.uniform(-.13, .13) for j in range(3)])
    m.bulb("#ffd68c", at, .24)
    m.pool(WARM, (0, 0, .05), 3.2, .25)
    return m


def twigs(m, places, count, reach, seed=5):
    """Spruce twigs: thin green blades that stand out from the given places."""
    q = random.Random(seed)
    V, F = [], []
    for x, y, h, dx, dy, dh in places:
        for _ in range(count):
            d = [dx + q.uniform(-.7, .7), dy + q.uniform(-.7, .7), dh + q.uniform(-.5, .5)]
            size = math.sqrt(sum(v * v for v in d)) or 1
            d = [v / size * reach * q.uniform(.6, 1) for v in d]
            side = (-d[1] * .28, d[0] * .28, .05)
            k = len(V)
            V += [(x - side[0], y - side[1], h - side[2]), (x + side[0], y + side[1], h + side[2]), (x + d[0], y + d[1], h + d[2])]
            F.append((k, k + 1, k + 2))
    m.solid("#2b5a2f", V, F, .12)


def bauble(r=1.95):
    """The glass ball to walk through: a round frame of white lights, two broad rims of silver tinsel edged in gold and red, a red
    ribbon over the top with its tails on the ground and a bow. The way through runs north to south."""
    m = Model()
    mid, cut = 1.36, 1.2                                   # the ball is cut flat at the ground and at both doors
    door = math.sqrt(r * r - cut * cut)
    low = math.asin(min(1, mid / r))
    for k in range(-9, 10):                                # the frame between the doors: hoops of white lights
        y = cut * k / 9
        q = math.sqrt(r * r - y * y)
        a0 = -math.asin(min(1, mid / q))
        path = [(q * math.cos(a), y, mid + q * math.sin(a)) for a in [a0 + (math.pi - 2 * a0) * t / 30 for t in range(31)]]
        m.tube("#dfe6ee", path, .014, 1.2, .17 if k % 3 else .1, .16, "#e6f0ff")
    for a in [low * -.6 + (math.pi + low * 1.2) * t / 12 for t in range(13)]:
        m.tube("#dfe6ee", [(math.sqrt(r * r - y * y) * math.cos(a), y, max(.03, mid + math.sqrt(r * r - y * y) * math.sin(a))) for y in [cut * k / 6 for k in range(-6, 7)]], .014, .9)
    for s in (-1, 1):                                      # the rims of the doors
        y, inner, outer = s * cut, door - .28, door + .12
        a0 = -math.asin(min(1, mid / outer)) + .03
        arc = [a0 + (math.pi - 2 * a0) * t / 40 for t in range(41)]
        at = lambda q, a, d=0, y=y: (q * math.cos(a), y + d, max(.02, mid + q * math.sin(a)))  # noqa: E731
        for color, q0, q1, d, glow in (("#8f949c", inner, outer, .06 * s, .5), ("#a3130f", outer, outer + .09, .02 * s, .7), ("#a3130f", inner - .07, inner, 0, .7)):
            V = [at(q, a, d) for a in arc for q in (q0, q1)]
            m.solid(color, V, [f for k in range(40) for f in ((2 * k, 2 * k + 1, 2 * k + 3), (2 * k, 2 * k + 3, 2 * k + 2))], glow)
        for q in (inner, outer):
            m.tube(GOLD, [at(q, a, .08 * s) for a in arc], .024, 4, .08, .2, "#ffc650")
        m.bulb("#e6f2ff", [at(R.uniform(inner + .05, outer - .05), R.choice(arc), .1 * s) for _ in range(46)], .22)
    over = [(q * math.cos(a), q * math.sin(a) + mid) for q, a in [(r + .05, math.pi * t / 24) for t in range(25)]]
    tail = [(2.05, 1.0), (2.3, .5), (2.9, .2), (3.8, .08)]  # the ribbon from the one side over the top and down to the ground
    line = [*reversed([(-x, h) for x, h in tail]), *reversed(over), *tail]
    for w0, w1 in ((-.2, .2),):
        V = [(x, y, h) for x, h in line for y in (w0, w1)]
        n = len(line)
        m.solid("#b0120e", V, [f for k in range(n - 1) for f in ((2 * k, 2 * k + 1, 2 * k + 3), (2 * k, 2 * k + 3, 2 * k + 2))], .8)
        for y in (w0, w1):
            m.tube(GOLD, [(x, y, h + .02) for x, h in line], .02, 4, .09, .19, "#ffc650")
        m.bulb("#fff0e0", [(x, R.uniform(-.15, .15), h + .03) for x, h in smooth(line, 3)], .2)
    top = mid + r + .05
    for s in (-1, 1):                                      # the bow
        loop = smooth([(0, .05), (.35, .5), (.85, .62), (1.0, .3), (.6, .08), (0, .05)], 4)
        for y in (-.14, .14):
            m.solid("#b0120e", [(s * x, y, top + h) for x, h in loop], [(0, k, k + 1) for k in range(1, len(loop) - 1)], .8)
            m.tube(GOLD, [(s * x, y * 1.15, top + h) for x, h in loop], .02, 4, .09, .19, "#ffc650")
        m.bulb("#fff0e0", [(s * R.uniform(.2, .85), R.choice((-.17, .17)), top + R.uniform(.12, .45)) for _ in range(16)], .2)
    m.pool("#ffd9a0", (0, 0, .05), 5.5, .55)
    return m


def flower():
    """The ornament of a lamp post on the boulevard: a snow flower with a tail that narrows down along the post."""
    m = Model()
    x, c = .16, (.62, 1.0)
    for k in range(8):
        a = TAU * k / 8
        tip = lambda q, d, a=a: (x, c[0] + q * math.cos(a + d), c[1] + q * math.sin(a + d))  # noqa: E731
        m.tube("#fff3dc", smooth([tip(.1, 0), tip(.34, .3), tip(.55, 0), tip(.34, -.3), tip(.1, 0)], 4), .014, 4, .08, .17, "#fff0d2")
    m.tube(COOL, [(x, c[0] + p, c[1] + q) for p, q, _ in ring(.18, 0, 12)], .014, 4, .08, .17)
    for s, reach in ((-1, .3), (1, .62)):                  # the two edges of the tail
        m.tube(COOL, [(x, u, v) for u, v in smooth([(c[0] + (.1 if s < 0 else .5) * 1, .55), (reach + .12, .1), (.2 + .06 * s, -.6), (.1, -1.35)], 5)], .016, 4, .09, .18)
    for v, u, q in ((.25, .55, .17), (-.12, .42, .13), (-.45, .3, .1), (-.75, .22, .07)):
        m.tube("#fff3dc", [(x, u + a, v + b) for a, b, _ in ring(q, 0, 10)], .012, 4, .08, .16, "#fff0d2")
    m.bulb("#e9f1ff", [(x, *c), (x, .45, .1)], 1.4)
    return m


def drape(edge, top, step=.105, gap=.13):
    """Bulbs on strings that hang from the height `top` down to edge(u), for u across the street from the post."""
    out, u = [], edge.first
    while u <= edge.last:
        v, k = top - .05, 0
        while v > edge(u):
            out.append((0, u, v + .03 * (k % 2)))
            v, k = v - gap, k + 1
        u += step
    return out


def star_with_drape():
    """Ulica Wojska Polskiego: a flower of six pointed petals, warm at the edge and blue inside, over a drape of cool lights that narrows to a
    point. The post is at 0, the street toward the north of the model; the middle of the flower is at the height 0."""
    m, c, r = Model(), .78, .66
    at = lambda q, a: (0, c + q * math.cos(a), q * math.sin(a))  # noqa: E731
    for k in range(6):
        a = TAU * k / 6 + math.pi / 2
        for size, color, bulb in ((1, "#ffb46a", "#ffc98a"), (.62, "#8fb0ff", "#a9c2ff")):
            m.tube(color, smooth([at(.12, a), at(.36 * size, a + .42), at(r * size, a), at(.36 * size, a - .42), at(.12, a)], 4), .015, 4, .08, .18, bulb)
        b = a + TAU / 12                                   # the small frosty twigs between the petals
        m.tube(COOL, [at(.2, b), at(.58, b)], .011, 3, .1, .16)
        for q in (.36, .47):
            for s in (-1, 1):
                m.tube(COOL, [at(q, b), at(q + .12, b + s * .2)], .009, 3, .08, .14)
    m.bulb("#dfe8ff", [(0, c, 0)], 1.6)
    top, low, half = -.45, -2.75, .55
    m.tube(COOL, [(0, c - half, top), (0, c - half, -1.75), (0, c, low), (0, c + half, -1.75), (0, c + half, top)], .014, 3.5, .1, .17)

    def edge(u):
        return -1.75 - (1 - abs(u - c) / half) * (-1.75 - low)
    edge.first, edge.last = c - half + .1, c + half - .09
    m.bulb("#b9ccff", drape(edge, top), .17)
    for h in (.12, -.62):                                  # the arms that hold it
        m.tube("#3a3d42", [(0, 0, h), (0, c - half + .02, h)], .02, 0)
    return m


def snowflake_with_sail():
    """Ulica 3 Maja: a golden snowflake on a sail of cool lights: straight along the post, its outer edge bent down to the post."""
    m, c, r = Model(), .72, .52
    at = lambda q, a: (0, c + q * math.cos(a), q * math.sin(a))  # noqa: E731
    for k in range(8):
        a = TAU * k / 8
        long = r if k % 2 == 0 else r * .8
        m.tube("#ffc56a", [at(.05, a), at(long, a)], .014, 4, .07, .18, "#ffd08a")
        for q in (.5, .74):
            for s in (-1, 1):
                m.tube("#ffc56a", [at(long * q, a), at(long * (q + .24), a + s * .3)], .011, 4, .06, .16, "#ffd08a")
    m.bulb("#ffe2b0", [(0, c, 0)], 1.5)
    top, low, wide = -.18, -3.05, 1.55
    curve = smooth([(wide, top + .1), (1.12, -.75), (.62, -1.75), (.2, -2.6), (.12, low)], 6)
    m.tube("#fff0cf", [(0, u, v) for u, v in curve], .017, 4, .08, .19, "#fff0d2")
    m.tube(COOL, [(0, .12, top), (0, .12, low)], .013, 3.5, .1, .17)
    m.tube(COOL, [(0, .12, top), (0, wide, top + .1)], .013, 3.5, .1, .17)

    def edge(u):
        a, b = next((p, q) for p, q in zip(curve, curve[1:]) if q[0] <= u <= p[0])
        return b[1] + (a[1] - b[1]) * (u - b[0]) / ((a[0] - b[0]) or 1)
    edge.first, edge.last = .22, wide - .12
    m.bulb("#b9ccff", drape(edge, top), .17)
    for h in (top, -1.5):
        m.tube("#3a3d42", [(0, 0, h), (0, .14, h)], .02, 0)
    return m


def crown_on_post():
    """A crown on a lamp post: a drum of warm strings, spruce twigs with red baubles above it and icicles of light below."""
    m, r = Model(), .62
    for h in (0, .34):
        m.tube(GOLD, ring(r, h, 24), .026, 4, .07, .2, "#ffc650")
    m.bulb(WARM, [(r * math.cos(TAU * k / 30), r * math.sin(TAU * k / 30), h) for k in range(30) for h in (.09, .17, .25)], .15)
    for k in range(18):
        a, long = TAU * k / 18, R.uniform(.45, 1.25)
        drop = [(r * math.cos(a), r * math.sin(a), 0), (r * math.cos(a) + .02, r * math.sin(a) - .02, -long / 2), (r * math.cos(a), r * math.sin(a), -long)]
        m.tube("#b9853a", drop, .006, .6, .13, .17, WARM)
    spots = [(.45 * math.cos(TAU * k / 14), .45 * math.sin(TAU * k / 14), .36 + .18 * (k % 3), .6 * math.cos(TAU * k / 14), .6 * math.sin(TAU * k / 14), .9) for k in range(14)]
    twigs(m, spots, 13, .55)
    m.bulb(WARM, [(R.uniform(-.75, .75), R.uniform(-.75, .75), R.uniform(.45, 1.0)) for _ in range(34)], .15)
    m.bulb("#ff4030", [(.6 * math.cos(TAU * k / 7), .6 * math.sin(TAU * k / 7), .62) for k in range(7)], .24)
    return m


def golden_tree():
    """A tree of golden rods with garlands on three hoops and a bench of light before it, to the south."""
    m = Model()
    m.lathe("#8d8a84", [(.55, 0), (.55, .5), (0, .5)], 14)
    trunk = [(.3, .5), (.13, 1.7), (.1, 6.1)]
    for k in range(8):
        a = TAU * k / 8
        m.tube(ROD, [(q * math.cos(a), q * math.sin(a), h) for q, h in trunk], .016, 1.2, .16, .17, WARM)
    q = random.Random(9)
    for r0, h0, r1, h1 in ((1.15, 3.0, .28, 4.5), (.9, 4.2, .22, 5.4), (.6, 5.2, .06, 6.3)):
        m.tube(ROD, ring(r0, h0, 24), .02, 1.4, .1, .2, WARM)
        for k in range(28):
            a = TAU * k / 28
            m.bulb(WARM, along([(r0 * math.cos(a), r0 * math.sin(a), h0), (r1 * math.cos(a), r1 * math.sin(a), h1)], .16), .14)
        n = round(26 * r0) + 6
        twigs(m, [(r0 * math.cos(TAU * k / n), r0 * math.sin(TAU * k / n), h0, math.cos(TAU * k / n) * .5, math.sin(TAU * k / n) * .5, .15) for k in range(n)], 10, .26)
        m.bulb("#ffb648", [((r0 + .12) * math.cos(TAU * k / 9), (r0 + .12) * math.sin(TAU * k / 9), h0 + q.uniform(-.1, .1)) for k in range(9)], .26)
    m.bulb("#ffe7b5", [(0, 0, 6.5)], 1.0)
    back, y = [(-1.05, 1.32), (-.75, 1.36), (-.35, 1.58), (0, 1.66), (.35, 1.58), (.75, 1.36), (1.05, 1.32)], -1.5
    for d in (0, .2):
        m.tube(ROD, [(u, y, v - d) for u, v in smooth(back, 5)], .026, 1.6, .055, .19, WARM)
    for s in (-1, 1):
        m.tube(ROD, [(1.05 * s, y, 1.32), (1.05 * s, y, .52)], .026, 1.6, .06, .19, WARM)
        for yy in (y, y - .55):
            m.tube(ROD, [(1.12 * s, yy, .5), (1.12 * s, yy, .02)], .03, 1.4, .07, .18, WARM)
        m.tube(ROD, [(s * (.06 + u), y - .57, v) for u, v in smooth([(0, .4), (.3, .2), (.6, .16), (.95, .38)], 5)], .02, 1.6, .06, .18, WARM)
    for k in range(5):
        m.box("#b98a3c", (-1.15, y - .56 + .115 * k, .47), (1.15, y - .47 + .115 * k, .51), .5)
    m.bulb(WARM, [(u, y, R.uniform(.6, 1.35 if abs(u) > .5 else 1.5)) for u in [-.98 + 1.96 * k / 79 for k in range(80)]], .15)
    m.bulb("#7fb0ff", [(R.uniform(-.9, .9), y, R.uniform(.6, 1.3)) for _ in range(6)], .18)
    m.pool(GOLD, (0, -1.6, .05), 3.6, .6)
    m.pool(GOLD, (0, 0, .05), 3, .3)
    return m


def bent_tree(height=7.6, foot=1.5):
    """The tree behind the town's name, its tip bent over to the west of north: a cone on a bow, in warm and blue lights."""
    m = Model()
    axis = lambda t: (-2.6 * max(0, t - .35) ** 1.7, 0, .3 + (height - .3) * (t - .1 * max(0, t - .6) ** 1.5))  # noqa: E731
    wide = lambda t: foot * (1 - t) ** .85 + .05  # noqa: E731
    rings, sides = 15, 14
    V = [(axis(k / rings)[0] + wide(k / rings) * math.cos(TAU * i / sides), wide(k / rings) * math.sin(TAU * i / sides), axis(k / rings)[2]) for k in range(rings + 1) for i in range(sides)]
    F = [f for k in range(rings) for i in range(sides) for a, b in ((k * sides + i, k * sides + (i + 1) % sides),) for f in ((a, b, b + sides), (a, b + sides, a + sides))]
    m.solid(GREEN, V, F, .35)
    warm, blue = [], []
    for k in range(560):
        t = 1 - math.sqrt((k + .5) / 560)
        a, (x, _, h) = k * 2.39996, axis(t)
        (blue if k % 5 == 2 else warm).append((x + (wide(t) + .08) * math.cos(a), (wide(t) + .08) * math.sin(a), h))
    m.bulb(WARM, warm, .26)
    m.bulb("#6fa0ff", blue, .26)
    m.pool(WARM, (0, 0, .05), 4, .35)
    return m


lamps = json.loads((STUDY / "street-lamps.json").read_text())["lamps"]
posts = [tuple(row[:2]) if isinstance(row, list) else (row["lon"], row["lat"]) for row in lamps]
KX, KY = 65690, 111290


def post(lon, lat):
    """The surveyed lamp at this place."""
    best = min(posts, key=lambda p: math.hypot((p[0] - lon) * KX, (p[1] - lat) * KY))
    if math.hypot((best[0] - lon) * KX, (best[1] - lat) * KY) > 1:
        raise SystemExit(f"No lamp at {lon}, {lat}: the lamps have changed")
    return best


def bearing(a, b):
    return round(math.degrees(math.atan2((b[0] - a[0]) * KX, (b[1] - a[1]) * KY)) % 360, 1)


PARK = [post(*p) for p in (
    (22.978577, 53.843354), (22.978323, 53.843363), (22.978015, 53.843491), (22.9777, 53.84362), (22.977389, 53.843748), (22.977077, 53.843878),
    (22.976762, 53.844009), (22.976814, 53.844127), (22.977019, 53.84428), (22.977228, 53.844433), (22.977399, 53.844558), (22.977647, 53.844739),
    (22.977863, 53.844898), (22.978045, 53.844891), (22.97836, 53.844766), (22.978683, 53.84464), (22.979015, 53.844512), (22.979314, 53.844394),
    (22.979641, 53.844261), (22.979401, 53.844146), (22.979268, 53.843856), (22.978983, 53.843649), (22.978767, 53.843494), (22.978577, 53.843354))]
SQUARE = [post(*p) for p in ((22.978741, 53.843274), (22.978944, 53.84342), (22.9791511, 53.8435558), (22.979438, 53.843774), (22.979676, 53.843944), (22.979946, 53.844138))]
TREE, SLEIGH, WREATH, FOUNTAIN = (22.978797, 53.843366), (22.979037, 53.843672), (22.978746, 53.843319), (22.977993, 53.844219)
# One garland around the whole market: the park side by side with the streets, and back along the maples of the square.
# The posts on the side of the houses carry petals too, without the lattice, and a second garland from post to post (seen from the south corner).
HOUSES = [post(*p) for p in ((22.978751, 53.843033), (22.978969, 53.843229), (22.979199, 53.843396), (22.979378, 53.843521), (22.97963, 53.843704), (22.979762, 53.843797), (22.980005, 53.843965))]
# Three streets with an ornament on every other post of each side. Wojska Polskiego carries them from the Rynek to Rondo Solidarności, as a resident
# says; how far the other two reach is read from the pictures only as "to the end of the view".
STREETS = {
    "gwiazda": (5.9, [(22.97250, 53.83753), (22.9787, 53.8431)], ("beton-9", "nowa", "rynek"), "Wojska Polskiego"),
    "sniezynka": (5.7, [(22.9804, 53.8440), (22.9903, 53.8404)], ("maja",), "3 Maja"),
    "korona": (4.5, [(22.9807, 53.8443), (22.9837, 53.8465)], ("rynek",), "Mostowa"),
}
# Lit on 5 December (city events page, 2026). The last day is an assumption: Candlemas, when Christmas trees traditionally go in Poland.
SEASON = {"from": "12-05", "to": "02-02"}
PAVED_M = .34                                              # how high above the measured ground our streets are drawn (Tyaicoon/game/src/street-space.js)
LOOP = [*PARK[:19], *reversed(SQUARE), PARK[0]]
WINGED = [PARK[k] for k in (0, 22, 21, 20, 19, 18)] + SQUARE
# The young maples along the flower beds of the square.
# Beyond the Rynek. The ball stands past the harbour basin of the boulevard, the flowers hang on the posts along the water with their heads
# over it (the bearing of the water beside each post), the golden tree on the lawn by the library in ulica Hoża.
BAUBLE, GOLDEN = (22.988579, 53.84493), (22.981788, 53.839191)
FLOWERS = [((22.987642, 53.845185), 30), ((22.98789, 53.84507), 30), ((22.988225, 53.844961), 30), ((22.988464, 53.844885), 25), ((22.988795, 53.844896), 25),
           ((22.989018, 53.844774), 45), ((22.989215, 53.844603), 62), ((22.989322, 53.844421), 78), ((22.989349, 53.844184), 90), ((22.989268, 53.843987), 100)]
# Crowns of spruce on the posts of the court and the car park behind the town hall, ulica Młyńska 35.
CROWNED = [(22.98678, 53.842923), (22.986937, 53.842797), (22.987015, 53.842979), (22.987194, 53.843002), (22.9872, 53.8427), (22.987262, 53.842823), (22.987386, 53.84292)]
NAME = (22.9879384, 53.8463134)                            # the letters of the town, tools/napis.py
YOUNG = [(22.979186, 53.843519), (22.97912, 53.843479), (22.97909, 53.843443), (22.979033, 53.843408), (22.978994, 53.843377), (22.978918, 53.84333),
         (22.978888, 53.843302), (22.978831, 53.843261), (22.979563, 53.843815), (22.979709, 53.843909), (22.979808, 53.843987), (22.979873, 53.84403)]


def streets():
    """{model: [(post, bearing of the street from it)]}: every other post on each side, along the line of the street in the lamp list's OSM extract."""
    lines = json.loads((STUDY / "festive-streets.json").read_text())
    out = {}
    for name, (_, (first, last), kinds, street) in STREETS.items():
        axis = [(x * KX, y * KY) for x, y in lines[street]]
        line = LineString(axis)
        lo, hi = sorted(line.project(Point(x * KX, y * KY)) for x, y in (first, last))
        sides = {-1: [], 1: []}
        for row in lamps:
            x, y, kind = row[:3] if isinstance(row, list) else (row["lon"], row["lat"], row["type"])
            p = Point(x * KX, y * KY)
            s = line.project(p)
            if kind not in kinds or not lo <= s <= hi or p.distance(line) > 9.5:
                continue
            q, ahead = line.interpolate(max(0, s - 30)), line.interpolate(s + 30)
            side = 1 if (ahead.x - q.x) * (p.y - q.y) - (ahead.y - q.y) * (p.x - q.x) > 0 else -1
            along = math.degrees(math.atan2(ahead.x - q.x, ahead.y - q.y))
            sides[side].append((s, (x, y), round((along + 90 * side) % 360, 1)))
        out[name] = []
        for rows in sides.values():
            last_s = -99
            for s, p, turn in sorted(rows):
                if s - last_s >= 42:                       # posts stand 25 to 35 m apart on a side
                    out[name].append((p, turn))
                    last_s = s
    return out


# The homes with lights are invented. Everything in the town that is not a home is named in `without`, for the build itself knows
# only what OpenStreetMap calls a building, and here that is mostly "yes".
OTHER = re.compile(
    r"sklep|market|salon|aptek|\bbiur|urz[ąę]d|hotel|hostel|motel|pensjonat|zajazd|karczm|restaurac|bistro|\bbar\b|kawiarn|cukiern|piekarn|pizz|szkoł|szkol|"
    r"przedszkol|żłob|internat|bursa|liceum|kości[oó]ł|kościel|kaplic|plebani|dzwonnic|bazylik|klasztor|modlitw|cmentar|pomnik|garaże?\b|garaży|^garaż|warsztat|szop[ayę]|"
    r"stodoł|\bobor|\bhal[aei]\b|hangar|magazyn|wiat[ay]\b|altan|drewutni|komórki|komin|toalet|\bport\b|portow|dworzec|stacj|kolejow|straż|komend|\bsąd|\bbank|"
    r"poczt|bibliotek|\bkino|galeri|amfiteatr|sanator|ośrod|uzdrowisk|hospicj|szpital|przychodni|pływaln|muze|opuszczon|ruin|niedokończ|niewykończ|"
    r"w budowie|\bpust|kiosk|pawilon|zakład|\bbaza|siedzib|nadleśnictw|koszar|remiz|letnisk|\bletni|łącznik|przybud|dobud|wozown|portierni|mostek|tunel|"
    r"szklarn|dom kultury|dom pomocy|dom dziecka|klub|wypoczynk|wczas|noclegi|pokoje|gości|usług|handl|gospodarcz|kasyn|młyn|tartak|pałac|dworek|schronisk|"
    r"apartament|yacht|atol|gmach|budynek|browar|spichlerz|kotłown|trafo|wieża|śluz", re.I)
HOME_TAGS = {"yes", "house", "detached", "residential", "apartments", "semidetached_house", "terrace"}
HOME_TYPES = {"dom", "drewniany", "kostka", "cegla", "kamienica", "blok"}    # tools/typology.py and what the streets were read to be
NO_HOME_KEYS = {"amenity", "office", "tourism", "leisure", "shop", "craft", "healthcare", "man_made", "ruins", "abandoned", "disused", "military", "religion", "historic"}
NO_HOMES_ON = {"tourism": None, "landuse": {"industrial", "military", "cemetery", "railway", "garages", "allotments", "religious", "education"},
               "leisure": {"resort", "summer_camp", "marina", "sports_centre", "stadium"},
               "amenity": {"school", "kindergarten", "hospital", "college", "clinic", "social_facility", "place_of_worship", "fire_station", "police", "grave_yard"}}


def title(name):
    """The name of a model without its address: a home in ulica Szkolna is no school."""
    return re.split(r",? (?:przy )?(?:ul\.|Rynek|aleja|al\.)", name or "")[0]


def not_homes():
    """Ids of the buildings that a build would take for a home and that are none, or of which nobody has said yet what they are."""
    nodes, ways = {}, []
    for _, e in ElementTree.iterparse(STUDY / "district.osm"):
        if e.tag == "node":
            nodes[e.get("id")] = float(e.get("lon")) * KX, float(e.get("lat")) * KY
        elif e.tag == "way":
            ways.append((e.get("id"), [n.get("ref") for n in e.iter("nd")], {t.get("k"): t.get("v") for t in e.iter("tag")}))
        if e.tag in ("node", "way"):
            e.clear()
    shape = lambda refs: Polygon([nodes[r] for r in refs]).buffer(0)  # noqa: E731
    closed = [(way, refs, tags) for way, refs, tags in ways if len(refs) > 3 and refs[0] == refs[-1] and all(r in nodes for r in refs)]
    grounds = [shape(refs) for _, refs, tags in closed if "building" not in tags and any(k in tags and (v is None or tags[k] in v) for k, v in NO_HOMES_ON.items())]
    index = STRtree(grounds)
    area = json.loads((STUDY / "area.json").read_text())
    names = {m["target"]: m["name"] for m in json.loads((STUDY / "architecture.json").read_text())}
    out = []
    for way, refs, tags in closed:
        if tags.get("building") not in HOME_TAGS | {"bungalow", "presbytery", "convent", "monastery"}:      # the build leaves the other kinds out itself
            continue
        target, plan = f"building-osm-way-{way}", shape(refs)
        seen = area["building_overrides"].get(target, {})
        kind, high = (seen.get("finish") or {}).get("type"), seen.get("height_m") or 0
        name = names.get(target)
        home = (tags["building"] in HOME_TAGS and not NO_HOME_KEYS & set(tags) and not OTHER.search(title(name)) and not OTHER.search(tags.get("name", ""))
                and (kind in HOME_TYPES or kind is None and (name or tags["building"] != "yes"))
                and plan.area >= 45 and high >= 3.6 and not len(index.query(plan.representative_point(), predicate="intersects")))
        if not home:
            out.append(target)
    for target, seen in area["building_overrides"].items():          # buildings with a yard of their own are relations
        if "-relation-" in target and not (target in names and (seen.get("finish") or {}).get("type") in HOME_TYPES and not OTHER.search(title(names[target]))):
            out.append(target)
    return sorted(out)


def homes():
    """The rules of the lights on homes. Around the Rynek, where the town's own decorations are drawn after pictures, people have something in a
    window or on a balcony at most, so that nobody takes an invented garland on a town house for one of them."""
    return {
        "note": "Invented: which home has lights follows from the seed and the id of the building.",
        "seed": "augustow", "share": .4, "lavish": .06, "flats_share": .05, "uses": ["residential", "unknown"], "recipes": ["town_house", "estate_block"],
        "neighbourhoods": [{"polygon": [[22.9752, 53.8446], [22.9783, 53.8426], [22.9790, 53.8424], [22.9812, 53.8440], [22.9812, 53.8447], [22.9783, 53.8458], [22.9772, 53.8456]],
                            "share": .3, "lavish": 0, "things": {"window-tree": 3, "window-star": 5, "window-candles": 4, "balcony": 5}}],
        "without": not_homes()}


def main():
    models = {"choinka": tree(), "skrzydla": wings(4.3), "fontanna": light_fountain(), "sanie": sleigh(), "wianek": greeting()}
    sites = [dict(model="choinka", at=TREE), dict(model="fontanna", at=FOUNTAIN), dict(model="sanie", at=SLEIGH, turn_deg=-52), dict(model="wianek", at=WREATH, turn_deg=32)]
    axis = bearing(SQUARE[0], SQUARE[-1])
    for k, p in enumerate(WINGED):                         # across the square, so that they show along it
        sites.append(dict(model="skrzydla", on_post=True, at=p, standing_m=4.3, turn_deg=round(axis + (90 if k % 2 else -90) - 90 + 90, 1)))
    models["skrzydla-bez-kolumny"] = wings()
    sites += [dict(model="skrzydla-bez-kolumny", on_post=True, at=p, standing_m=4.6, turn_deg=round(axis + 90, 1)) for p in HOUSES[1:]]
    trees = json.loads((STUDY / "trees.json").read_text())["trees"]
    for k, p in enumerate(YOUNG):
        near = min(trees, key=lambda t: math.hypot((t[0] - p[0]) * KX, (t[1] - p[1]) * KY))
        if math.hypot((near[0] - p[0]) * KX, (near[1] - p[1]) * KY) > 1.5:
            raise SystemExit(f"No tree at {p}")
        name = f"drzewko-{k}"
        models[name] = crown(near[2] * .8, near[3] * .85, 420, k)
        sites.append(dict(model=name, at=near[:2]))
    models.update(bombka=bauble(), kwiat=flower(), zlota=golden_tree(), pochylona=bent_tree())
    sites += [dict(model="bombka", at=BAUBLE, turn_deg=-55), dict(model="zlota", at=GOLDEN, turn_deg=-42)]
    sites += [dict(model="kwiat", on_post=True, at=post(*p), standing_m=2.55, turn_deg=water) for p, water in FLOWERS]
    models["korona"] = crown_on_post()
    sites += [dict(model="korona", on_post=True, at=post(*p), standing_m=3.0) for p in CROWNED]
    models.update(gwiazda=star_with_drape(), sniezynka=snowflake_with_sail())
    for name, places in streets().items():
        sites += [dict(model=name, on_post=True, at=p, standing_m=STREETS[name][0], turn_deg=turn) for p, turn in places]
    u, d = 6.6, -2.3                                       # metres along the letters toward the south-east, and behind them
    a = math.radians(napis.TURN)
    east, north = u * math.cos(a) - d * math.sin(a), -u * math.sin(a) - d * math.cos(a)
    sites.append(dict(model="pochylona", at=(round(NAME[0] + east / KX, 6), round(NAME[1] + north / KY, 6)), turn_deg=napis.TURN))
    string = dict(on_posts=True, height_m=4.7, sag_m=.7, every_m=.7, color="#ffe2b0", size_m=.95)
    town = {
        "id": "miasto", **SEASON, "paving_m": PAVED_M,
        "source": {"name": "Augustów Online: relacja z rozświetlenia Rynku Zygmunta Augusta, 5 grudnia 2026 (tylko obejrzana)", "url": "https://www.facebook.com/augustowonline", "date": "2026-12-05", "license": "Bez wykorzystania zdjęć", "status": "Observed"},
        "models": {k: m.json() for k, m in models.items()}, "sites": sites,
        "strings": [dict(string, path=LOOP), dict(string, path=HOUSES)]}
    invented = {"id": "domy", **SEASON, "homes": homes()}
    text = json.dumps({"version": 1, "groups": [town, invented]}, ensure_ascii=False, separators=(",", ":")) + "\n"
    (STUDY / "decorations.json").write_text(text)
    print(len(sites), "places,", sum(len(b["at"]) for s in sites for b in models[s["model"]].json().get("bulbs", ())), "bulbs,", len(text) // 1000, "kB,",
          len(invented["homes"]["without"]), "buildings kept out of the homes")


if __name__ == "__main__":
    main()
