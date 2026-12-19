"""Houses read off four views of the town from above, placed by the cameras recovered from them.

R: a postcard from the north tower of the basilica over the market, before 1915. A, B: two negatives from the same tower, over Mostowa and over 3 Maja and
Mlynska; C: a negative over the row of the market with the striped house. A-C are of 1915-1939 (Podlaska Digital Library, PBC-84630 and 84633). All were looked
at and not copied. `heritage/z-wiezy.json` holds what was measured: plan in metres from the basilica, eaves, ridge and what is seen of the walls.
"""
import json
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from shapely.geometry import Polygon

from rajgrodzka import Pen
from widok import GLASS, KX, KY, O, SHINGLE, TIN, WHITE, WOOD, colors, house

DATA = Path(__file__).parents[1] / "heritage/z-wiezy.json"
CAMERA = dict(R=(11.6, 32.6), A=(11.1, 33.4), B=(9.3, 31.7), C=(-285.7, 84.4))
WHERE = dict(R="a postcard from the north tower of the basilica, before 1915", A="a negative from the north tower of the basilica over Mostowa, between the wars",
             B="a negative from the north tower of the basilica over Mlynska, between the wars", C="a negative taken above the market, between the wars")
# Seen, and still standing: the old view keeps today's form of them.
STANDING = {"A01", "A04", "A08", "B17", "B20", "B26", "C03", "C06", "R01", "R02", "R11", "L", "F01"}
# Today's houses on the plots of houses the pictures show lower: 39, 38 and 25 on the market.
REPLACED = {"244830641", "244830639", "241440042"}
# No. 30 on the market is thought to be of 1890-1910 and stands where the low range was: left as it is until the frontages are compared.
OPEN = {"R10"}
# No trees on the pictures: the cobbled market before the row with the striped house, and the wide street along the other row.
CLEAR = [((-296, 78), (-318, 150), (-243, 243), (-222, 222), (-262, 78)), ((-60, 138), (-218, 244), (-235, 221), (-76, 114))]
NAMES = dict(R03="Jasna kamienica z balkonem, Rynek 40", R04="Niski dom z podestem, Rynek 39", R05="Niski dom ze schodami, Rynek 38", R06="Niski jasny dom, Rynek 36", R07="Dom z wysokim szczytem, Rynek 34",
             R08="Mały biały domek, Rynek 33", R09="Budka przy rynku", F02="Ciemny dom ze szczytem, Rynek przy Wierzbnej", M="Młyn parowy", C01="Narożny dom ze ściętym rogiem, Rynek 24",
             C02="Niski sklep pod drzewem, Rynek 25", C04="Dom ze szczytem, Rynek 27", C05="Dom z balkonem pod szczytem, Rynek 27", C07="Druga kamienica w paski, w podwórzu",
             B01="Ciemny dom pod jasną blachą, ul. Młyńska", B05="Narożny sklep, 3 Maja 23 (przed przebudową)", B08="Długi drewniany dom, ul. Skorupki", B19="Biały dom z siedmioma oknami, ul. Młyńska")


def spots(width, step=2.35, edge=1.35):
    n = max(1, int((width - 2 * edge) / step) + 1)
    return [width / 2] if n == 1 else [edge + k * (width - 2 * edge) / (n - 1) for k in range(n)]


def placed(name, b):
    """Front left corner, facing, width and depth; without a known front the long side towards the camera."""
    ring = b["corners_m"]
    cx, cy = (sum(p[i] for p in ring) / 4 for i in (0, 1))
    sides = [(ring[k], ring[(k + 1) % 4]) for k in range(4)]
    if b["front_corners_m"]:
        mid = [sum(p[i] for p in b["front_corners_m"]) / 2 for i in (0, 1)]
        a, c = min(sides, key=lambda s: math.hypot((s[0][0] + s[1][0]) / 2 - mid[0], (s[0][1] + s[1][1]) / 2 - mid[1]))
    else:
        eye = CAMERA[b["view"]]
        long = sorted(sides, key=lambda s: -math.dist(*s))[:2]
        a, c = min(long, key=lambda s: math.hypot((s[0][0] + s[1][0]) / 2 - eye[0], (s[0][1] + s[1][1]) / 2 - eye[1]))
    w = math.dist(a, c)
    u = ((c[0] - a[0]) / w, (c[1] - a[1]) / w)
    f = (u[1], -u[0])
    if f[0] * (a[0] - cx) + f[1] * (a[1] - cy) < 0:                                           # outwards
        a, u = c, (-u[0], -u[1])
        f = (-f[0], -f[1])
    if abs(-f[1] - u[0]) + abs(f[0] - u[1]) > .01:
        raise ValueError(f"{name}: the sides are out of order")
    d = Polygon(ring).area / w
    ridge = b.get("ridge_xy_m")
    along = None
    if ridge and math.dist(*ridge) > 1:
        r = ((ridge[1][0] - ridge[0][0]) * u[0] + (ridge[1][1] - ridge[0][1]) * u[1]) / math.dist(*ridge)
        along = "parallel" if abs(r) > .7 else "perpendicular"
    return a, f, w, d, along or "parallel"


def attic(w, eave, ridge, t, half, rise, wall, roof, lights, deep=3.2):
    """A gable over the front with its windows, its roof running back into the main one."""
    top = eave + rise
    P = Pen()
    for x in lights:
        P.box(x - .5, x + .5, -.1, -.04, eave + .35, eave + 1.75, "#efece2")
        P.box(x - .38, x + .38, -.13, -.09, eave + .45, eave + 1.65, GLASS)
    return [dict(rect_m=[t - half, t + half, -.05, deep], from_m=eave - .1, to_m=eave + 1.1, color=wall, top=wall),
            dict(rect_m=[t - half - .3, t + half + .3, -.35, deep + .6], from_m=eave + 1.1, to_m=top, shape="tent", plan_m=[[t - half - .3, -.35], [t + half + .3, -.35], [t + half + .3, deep + .6], [t - half - .3, deep + .6]],
                 ridge_m=[[t, -.35], [t, deep + .6]], color=wall, top=roof)] + P.blocks


def balcony(t, half, y, out=1.0):
    P = Pen()
    P.box(t - half, t + half, -out, 0, y - .12, y, "#57514a")
    for a, b, c, d in ((t - half, t + half, -out, -out + .05), (t - half, t - half + .05, -out, 0), (t + half - .05, t + half, -out, 0)):
        P.box(a, b, c, d, y + .9, y + .96, "#2f2d2b")
    for k in range(int(2 * half / .16)):
        P.box(t - half + .16 * k, t - half + .16 * k + .03, -out, -out + .03, y, y + .9, "#2f2d2b")
    return P.blocks


def loft_lights(side, w, d, points, y, high=1.4, wide=.95):
    """Windows in a gable end, drawn on the wall."""
    P = Pen()
    for x in points:
        for half, rise, out, color in ((wide / 2 + .12, .12, .05, "#efece2"), (wide / 2, 0, .09, GLASS)):
            r = {"front": (x - half, x + half, -out, 0), "left": (-out, 0, x - half, x + half), "right": (w, w + out, x - half, x + half)}[side]
            P.box(*r, y - rise, y + high + rise, color)
    return P.blocks


def shutters(points, sill, high, wide, color="#5a4a3c"):
    P = Pen()
    for t in points:
        for s in (-1, 1):
            c = t + s * (wide / 2 + .3)
            P.box(c - .24, c + .24, -.07, 0, sill, sill + high, color)
    return P.blocks


def steps(t, high, half=.9):
    P = Pen()
    n = max(1, round(high / .18))
    for k in range(n):
        P.box(t - half, t + half, -.3 * (n - k) - .5, 0, -.3, high * (k + 1) / n, "#a9a396")
    return P.blocks


def bands(w, d, low, high, sides=("front", "left", "right")):
    """Courses of light and dark brick."""
    P = Pen()
    for k in range(int((high - low) / .62)):
        y = low + .62 * k
        for s, r in (("front", (0, w, -.03, 0)), ("left", (-.03, 0, 0, d)), ("right", (w, w + .03, 0, d))):
            if s in sides:
                P.box(*r, y, y + .26, "#8d4a38")
    return P.blocks


def special(key, w, d, e, r):
    """What the picture shows beyond a plain house."""
    if key == "R03":
        t = spots(w, 2.6, 1.6)
        return dict(wall="#e6dfce", roof="#6b665e", pattern=None, front=t, door=w / 2, high=1.9, sill=1.2, more=[dict(side="front", kind="window", at_m=x, levels=[0], sill_m=5.0, height_m=1.9, width_m=1.05, surround=True) for x in t], blocks=balcony(w / 2, 1.8, 4.6), chimneys=((w * .8, d / 2),))
    if key in ("R04", "R05", "R06"):
        t = [x for x in spots(w, 2.5) if abs(x - w * .45) > 1.1]
        return dict(wall={"R04": "#d9cfb8", "R05": "#e3ddcd", "R06": "#ebe6d8"}[key], roof="#5f5b54", pattern=None, front=t, door=w * .45, sill=1.5, high=1.7, blocks=steps(w * .45, .9, 1.3) + shutters(t, 1.5, 1.7, .95), chimneys=((w * .9, d / 2),))
    if key == "R07":
        return dict(wall="#e8e2d3", roof="#6a6256", pattern=None, front=spots(w, 2.5), sides=(d * .3, d * .7), door=w / 2, sill=1.3, high=1.6, 
                    blocks=steps(w / 2, .6) + [b for s in ("left", "right") for b in loft_lights(s, w, d, (d / 2 - 1.3, d / 2 + 1.3), e + .6)])
    if key == "F02":
        return dict(wall="#5f4f3f", roof="#4f483f", along="perpendicular", front=(1.6, w - 1.6), door=w / 2, blocks=loft_lights("front", w, d, (w / 2,), e + 1.0))
    if key in ("C04", "C05"):
        mid = w * .6
        lights = (mid - .8, mid + .8) if key == "C04" else (mid - 1.4, mid, mid + 1.4)
        t = [x for x in spots(w, 2.3) if abs(x - 2.4) > 1]
        return dict(wall=WHITE, roof="#5a554e", pattern=None, front=t, door=2.4, sill=1.5, high=1.8, blocks=attic(w, e, r, mid, 2.2 if key == "C04" else 2.7, 2.7, WHITE, "#5a554e", lights) + steps(2.4, .8) + shutters(t, 1.5, 1.8, .95) + (
            balcony(mid, 1.4, e + .1) if key == "C05" else []), chimneys=((w * .15, d / 2),))
    if key == "C02":
        return dict(wall="#e9e4d6", roof="#4a4641", pattern=None, front=(3.6, 5.6, 7.6, 9.4), door=1.8, sill=1.2, high=1.6, blocks=steps(1.8, .7) + steps(w - 1.5, .7) + shutters((3.6, 5.6, 7.6, 9.4), 1.2, 1.6, .95))
    if key == "C07":
        return dict(wall="#cdbfa6", roof="#5d5850", pattern=None, front=spots(w, 2.6), high=1.7, sill=1.2, more=[dict(side="front", kind="window", at_m=x, levels=[0], sill_m=4.8, height_m=1.8, width_m=1.0) for x in spots(w, 2.6)], blocks=bands(w, d, .6, e - .3))
    if key == "B05":
        mid = w * .62
        return dict(wall=WHITE, roof="#8d8a83", pattern=None, kind="hip", front=[x for x in spots(w, 2.5) if x > 3.5], sides=(d * .3, d * .65), door=1.9, sill=1.4, high=1.9,
                    blocks=attic(w, e, r, mid, 3.1, 3.0, WHITE, "#8d8a83", (mid - 1.6, mid, mid + 1.6)) + steps(1.9, .7), chimneys=((w * .4, d / 2),))
    if key == "B19":
        t = spots(w, 2.2)
        P = Pen()
        for y in (1.7, 5.3):
            P.box(0, w, -.08, 0, y, y + .18, "#d9d3c4")
        for x in t:
            P.box(x - .45, x + .45, -.05, 0, .55, 1.15, GLASS)
        return dict(wall=WHITE, roof="#6d685f", pattern=None, front=t, sides=(d * .3, d * .7), sill=2.3, high=2.3, wide=1.05, blocks=P.blocks)
    if key == "B01":
        return dict(wall="#6a5848", roof=TIN, front=spots(w, 3.6, 2.2), sides=(d * .3, d * .7), sill=1.2, high=1.5, more=[dict(side="front", kind="window", at_m=w / 2 + x, levels=[0], sill_m=e - 1.0, height_m=.8, width_m=.8) for x in (-3, 0, 3)], chimneys=((w * .4, d / 2),))
    if key == "B08":
        return dict(wall="#66553f", roof=SHINGLE, front=[x for x in spots(w, 2.6) if abs(x - w / 2) > 1.2], door=w / 2, blocks=steps(w / 2, .5), chimneys=((w * .6, d / 2),))
    if key == "M":
        P = Pen()
        P.box(3, w - 3, d * .3, d * .7, 12.6, 15.0, "#8d8a83", "#8d8a83")
        t = [1.8 + k * (w - 3.6) / 7 for k in range(8)]
        for y in (4.0, 7.4):
            P.box(0, w, -.1, 0, y, y + .2, "#a5705a")
        return dict(wall="#a4654c", roof="#8d8a83", pattern=None, front=t, sides=(4, 8, 12, 16, 20), door=w * .6, sill=1.2, high=1.8, wide=1.2,
                    more=[dict(side=s, kind="window", at_m=x, levels=[0], sill_m=y, height_m=1.7, width_m=1.2) for s, row in (("front", t), ("left", (4, 8, 12, 16, 20)), ("right", (4, 8, 12, 16, 20))) for x in row for y in (4.6, 7.9)],
                    blocks=[*P.blocks, dict(rect_m=[w * .42, w * .42 + 1.5, d + 1.5, d + 3], from_m=-.3, to_m=30, color="#8f5844", top="#4a3a33")])
    return {}


BRICK, LIME = "#9a5340", "#ddd2bb"


def striped(P, a, b, length, low, high, holes, color=BRICK, step=.62, out=.04):
    """Courses of brick on a pale wall, left open at the windows: holes are (from, to, low, high) along the wall."""
    for k in range(int((high - low) / step)):
        y0, y1 = low + step * k, low + step * k + .29
        t = 0.0
        for s0, s1, h0, h1 in sorted(h for h in holes if h[2] < y1 and h[3] > y0):
            if s0 > t + .05:
                P.on(a, b, t, s0, y0, y1, color, out)
            t = max(t, s1)
        if length > t + .05:
            P.on(a, b, t, length, y0, y1, color, out)


def rows(P, a, b, mids, levels, wide, frame="#efece2"):
    """Windows in rows; returns the openings for the courses between them."""
    holes = []
    for m in mids:
        for low, high in levels:
            P.window(a, b, m, wide, low, high, 2, 2, frame, GLASS, "#e9e2d0")
            holes.append((m - wide / 2 - .2, m + wide / 2 + .2, low - .2, high + .2))
    return holes


def kopernika(ghost, number, corner, f, w, d):
    """Market and Kopernika: one storey on a cellar with a cut corner for the shop, and on each street a wing one storey higher under a white pediment."""
    white, dark, cut, e = "#f1ede2", "#48433e", 3.6, 4.73
    P = Pen()
    front, left, slant = ((0, 0), (w, 0)), ((0, d), (0, 0)), ((0, cut), (cut, 0))
    P.solid("prism", [(cut, 0), (cut, cut), (0, cut)], -.4, e, white)
    P.solid("tent", [(cut - .2, -.4), (w + .2, -.4), (w + .2, d + .3), (-.4, d + .3), (-.4, cut - .2)], e, 8.8, white, dark, ridge_m=[[w * .42, d * .5], [w * .7, d * .5]])
    t0, t1, s0, s1 = 7.0, 13.2, .6, 6.8                                                        # the two wings, along each wall
    top, peak, deep = 7.0, 8.75, 4.6
    P.box(t0, t1, -.04, deep, e - .2, top, white)
    P.solid("tent", [(t0 - .35, -.4), (t1 + .35, -.4), (t1 + .35, deep + 1.4), (t0 - .35, deep + 1.4)], top, peak, white, dark, ridge_m=[[(t0 + t1) / 2, -.4], [(t0 + t1) / 2, deep + 1.4]])
    P.box(-.04, deep, d - s1, d - s0, e - .2, top, white)
    P.solid("tent", [(-.4, d - s1 - .35), (deep + 1.4, d - s1 - .35), (deep + 1.4, d - s0 + .35), (-.4, d - s0 + .35)], top, peak, white, dark, ridge_m=[[-.4, d - (s0 + s1) / 2], [deep + 1.4, d - (s0 + s1) / 2]])
    for (a, b), m0, m1 in ((front, t0, t1), (left, s0, s1)):                                   # cornices, the round light of the pediment
        P.on(a, b, m0 - .3, m1 + .3, top - .12, top + .05, "#fbf8ef", .3)
        P.on(a, b, m0, m1, 4.55, 4.7, "#fbf8ef", .12)
        P.on(a, b, (m0 + m1) / 2 - .14, (m0 + m1) / 2 + .14, top + .55, top + .9, "#3b3733", .42, .3)
    board = "#4b4038"
    low, high, up, over = 1.65, 3.45, 5.0, 6.5
    for m in (8.35, 10.1, 11.85):
        P.window(*front, m, .9, up, over, 2, 2, "#efece2", GLASS, white)
    for m in (1.8, 3.7, 5.6):
        P.window(*left, m, .95, low, high, 2, 2, "#efece2", GLASS, white)
        P.window(*left, m, .95, up, over, 2, 2, "#efece2", GLASS, white)
        P.on(*left, m - .4, m + .4, .25, .75, "#3b3733", .04)
    for m in (4.7, 10.1, 14.3):
        P.window(*front, m, .95, low, high, 2, 2, "#efece2", GLASS, white)
        P.on(*front, m - .4, m + .4, .25, .75, "#3b3733", .04)
    P.window(*left, 8.0, .9, low, high, 2, 2, "#efece2", GLASS, white)
    for m in (8.3, 12.1):                                                                      # two doors up their steps, shutters folded back
        P.on(*front, m - .55, m + .55, .95, 3.4, "#5b4a3d", .06)
        for s in (-1, 1):
            P.on(*front, m + s * .85 - .25, m + s * .85 + .25, 1.0, 3.4, board, .08)
        P.blocks += steps(m, .95, .8)
    c = cut * math.sqrt(2) / 2
    P.on(*slant, c - .8, c + .8, .95, 3.5, board, .07)                                          # the shop door across the corner
    for s in (-1, 1):
        P.on(*slant, c + s * 1.15 - .33, c + s * 1.15 + .33, 1.0, 3.5, "#3d352f", .1)
    P.on(*slant, c - .6, c + .6, 3.65, 4.2, "#4f463e", .12)
    for k in range(5):
        P.on(*slant, c - 1.0, c + 1.0, -.3, .95 - .19 * k, "#a9a396", .5 + .28 * k)
    P.blocks += balcony(10.1, 2.1, e - .05)
    for x, y in ((6.2, 5.2), (11.0, 8.4)):
        P.box(x, x + .7, y, y + .6, 6.0, 9.7, "#8d5a48", "#5a4a42")
    seen = f"Seen on {WHERE['C']}: white, with a cellar, a shop door with folded shutters across the cut corner, two wings with pediments and an iron balcony. Place, size and heights worked out from the perspective."
    g = ghost(number, NAMES["C01"], (O[0] + (corner[0] - f[1] * w / 2 - f[0] * d / 2) / KX, O[1] + (corner[1] + f[0] * w / 2 - f[1] * d / 2) / KY), f, w, d, dict(
        colors=colors(white, dark, plinth="#b7b0a1"),
        bodies=[dict(rect_m=[cut, w, 0, d], height_m=e, plinth_m=.9, color=white), dict(rect_m=[0, cut + .05, cut, d], height_m=e, plinth_m=.9, color=white)], roofs=[], stacks=[], blocks=P.blocks), seen)
    g["entry"]["evidence"] = seen + " No measurements survive: the yard side, the roof behind the gables and the colours are estimated."
    return g


def striped26(m):
    """Market 26 in its courses of brick and plaster, with a bare plastered gable."""
    p = dict(m["params"])
    w, P = 12.3, Pen()
    holes = [(-.1 + t, t + 1.3, 4.3, 6.8) for t in (.6, 2.0, 4.5, 6.9, 9.4, 10.8)] + [(.8, 3.0, .4, 3.4), (9.6, 11.8, .4, 3.4), (4.2, 8.5, 0, 3.4), (4.0, 8.6, 3.7, 5.1)]
    striped(P, (0, 0), (w, 0), w, .55, 7.0, holes)
    p.update(colors=dict(p["colors"], wall=LIME, trim="#cbbfa6", gable="#c9c0ae", side="#c9c0ae", roof="#625d56", frame="#efece2", surround="#e9e2d0", chimney="#8d5a48"), blocks=[*p.get("blocks", []), *P.blocks])
    p["pilasters"] = dict(p["pilasters"], color=BRICK)
    m.update(params=p, evidence=f"Seen on {WHERE['C']}: the same house as today's, in alternating courses of brick and plaster with a plain plastered gable; the colours are estimated. " + m["evidence"])


def striped_corner(m):
    """The corner of Mostowa before 1915: the same courses on both streets, a pale hipped roof of sheet metal, a balcony over the doors."""
    w, d, back, e, P = 15.4, 12.4, 21.7, 8.6, Pen()
    front, right = ((0, 0), (w, 0)), ((w, 0), (w, back))
    levels = ((1.5, 3.5), (5.35, 7.35))
    for side, long, mids in ((front, w, (1.9, 4.4, 6.9, 9.4, 11.9, 14.0)), (right, back, (2.2, 5.4, 8.6, 11.8, 15.0, 18.6))):
        holes = rows(P, *side, mids if side is right else mids[:1] + mids[3:], levels, 1.05)
        if side is front:
            holes += rows(P, *side, mids[1:3], levels[1:], 1.05)
            P.on(*side, 3.6, 5.2, .3, 3.5, "#4f4036", .07)
            P.on(*side, 6.1, 7.7, .3, 3.5, "#4f4036", .07)
            holes += [(3.4, 7.9, 0, 3.7)]
        striped(P, *side, long, .7, e - .5, holes)
        P.on(*side, 0, long, 4.35, 4.55, LIME, .12)
        for k in range(int(long / .5)):
            P.on(*side, .12 + .5 * k, .36 + .5 * k, e - .45, e - .2, BRICK, .14)
        P.on(*side, 0, long, e - .2, e, LIME, .22)
    P.blocks += balcony(5.65, 2.3, 4.55)
    P.solid("tent", [(-.1, -.4), (w + .4, -.4), (w + .4, d + .3), (-.1, d + .3)], e, 11.5, LIME, "#c2beb3", ridge_m=[[0, d / 2], [w - 4.6, d / 2]])
    for x in (4.6, 7.6):
        P.box(x, x + .8, d * .55, d * .55 + .7, 10.0, 12.6, "#8d5a48", "#5a4a42")
    p = m["params"]
    m.update(recipe="estate_block", params=dict(front_at=p["front_at"], base_m=p.get("base_m", .1), colors=colors(LIME, "#c2beb3", plinth="#a09a8e"),
             bodies=[dict(rect_m=[0, w, 0, d], height_m=e, plinth_m=.6, color=LIME), dict(rect_m=[7.7, w, d - .1, back], height_m=e - .05, plinth_m=.6, color=LIME)], stacks=[],
             roofs=[dict(kind="gable", ridge="perpendicular", rect_m=[7.7, w, 6.0, back], eave_m=e, ridge_m=11.2, overhang_m=.3, color="#c2beb3", gable=LIME)], blocks=P.blocks),
             evidence=f"Seen on {WHERE['R']}: courses of brick and plaster on both streets, a pale sheet roof and an iron balcony. Plan and height are today's; the ground floor and the colours are estimated. " + m["evidence"])


def lodge(m):
    """The gate building white, with its four arched lights and the stepped pattern in the parapet towards the basilica."""
    p = dict(m["params"])
    long, P, hall = 7.2, Pen(), p["eave_m"]
    a, b = (0, long), (0, 0)
    P.on(a, b, 0, long, hall - .1, 5.0, "#eee9dc", .1)
    P.on(a, b, 0, long, hall - .16, hall - .02, "#d8d1c0", .16)
    for mid in (1.75, 2.75, 4.45, 5.45):
        P.on(a, b, mid - .33, mid + .33, 1.2, 2.75, "#4a4540", .05)
        P.on(a, b, mid - .22, mid + .22, 2.75, 3.0, "#4a4540", .05)
    for mid in (2.25, 4.95):
        for dx, y in ((-1.0, 4.0), (-.6, 4.28), (0, 4.56), (.6, 4.28), (1.0, 4.0)):
            P.on(a, b, mid + dx - .17, mid + dx + .17, y, y + .24, "#b9a78f", .14)
    tint = {"#a9604b": "#ddd6c6", "#753b34": "#c9c2b2"}
    p.update(colors=dict(p["colors"], trim="#ddd6c6", roof="#5d564e", plinth="#8d877b"), facades=dict(left=dict(bays_m=[])),
             blocks=[dict(x, color=tint.get(x["color"], x["color"]), top=tint.get(x.get("top"), x.get("top"))) for x in p["blocks"]] + P.blocks)
    m.update(params=p, evidence=f"Seen on {WHERE['R']}: all white, four arched windows and a double stepped pattern on the wall towards the basilica. " + m["evidence"])


BEFORE = {"241440046": striped26, "244830640": striped_corner, "244913031": lodge}

# What lay on the streets before asphalt: setts and cobbles where the pictures show them, the state road, and bare ground elsewhere (estimated).
PAVED = re.compile(r"Rynek Zygmunta|Mostowa|Maja|Długa|Kościelna|Kościuszki|Kopernika|Wojska Polskiego|29 Listopada|Wierzbna")
ROADS = {"trunk", "trunk_link", "primary", "primary_link", "secondary", "secondary_link"}


def old_street(way):
    tag = {t.get("k"): t for t in way.findall("tag")}
    kind = tag["highway"].get("v") if "highway" in tag else None
    if kind not in ROADS | {"tertiary", "residential", "unclassified", "service", "living_street"}:
        return
    def put(key, value):  # noqa: E306
        if key in tag:
            tag[key].set("v", value)
        else:
            tag[key] = ET.SubElement(way, "tag", k=key, v=value)
    name = tag["name"].get("v") if "name" in tag else ""
    put("surface", "cobblestone" if PAVED.search(name) or kind in ROADS else "ground")
    lanes = tag["lanes"].get("v") if "lanes" in tag else "2" if kind in ROADS | {"tertiary"} else "1"
    if lanes.isdigit() and int(lanes) > 1:                                                     # one carriageway of the same width, with no painted line
        if "width" not in tag:
            put("width", str(round(min(int(lanes), 2) * 3.3, 1)))
        put("lanes", "1")
    for key, t in tag.items():
        if key.startswith(("cycleway", "turn:", "lanes:", "bicycle:lanes", "lane_markings")):
            way.remove(t)


def houses(ghost, taken=(), kept=()):
    """`taken`: plans of the lost houses already built from other pictures; `kept`: (way, plan) of old houses that still stand. Those come first."""
    out = []
    for number, (key, b) in enumerate(json.loads(DATA.read_text()).items(), 200):
        if key in STANDING or key in OPEN:
            continue
        plan = Polygon([(O[0] + x / KX, O[1] + y / KY) for x, y in b["corners_m"]])
        metre = 1 / (KX * KY)
        clash = [n for n, p in (*taken, *kept) if p.intersection(plan).area > 4 * metre]
        if clash:
            print("from the tower:", key, "gives way to", clash[:3])
            continue
        corner, f, w, d, along = placed(key, b)
        e = b["eaves_m"]
        r = b["ridge_m"] or e + d * .3
        seen = b["walls"] or ""
        pale, dark = "Light" in seen, "Dark" in seen
        tint = sum(map(ord, key)) % 3
        wall = (["#e6dfce", "#ddd6c4", "#ece7da"] if pale else ["#7a6751", "#6c5b48", "#85735c"] if dark else ["#8f8069", "#85755f", "#97886f"])[tint]
        roof = TIN if any(x in (b["notes"] or "") for x in ("eflective", "right", "seams")) and "Dark" not in (b["notes"] or "")[:40] and tint else [SHINGLE, "#5f574c", "#75695a"][tint]
        k = dict(wall=wall, roof=roof, pattern=None if pale else "timber", along=along, gable=WOOD if pale and tint else None)
        shed = "Boarding" in seen
        if not shed:
            row = [x for x in spots(w) if abs(x - w * .5) > 1.15]
            k.update(front=row, left=(d * .3, d * .7), right=(d * .3, d * .7), door=w * .5, chimneys=((w * .55, d / 2),))
        else:
            k.update(door=w * .4)
        if key == "C01":
            out.append(kopernika(ghost, number, corner, f, w, d))
            continue
        extra = special(key, w, d, e, r)
        if extra:
            k.update(left=(), right=(), chimneys=(), gable=None)
        if "sides" in extra:
            extra["left"] = extra["right"] = extra.pop("sides")
        k.update(extra)
        name = NAMES.get(key) or ("Szopa" if shed else "Jasny dom" if pale else "Drewniany dom") + {"A": " przy Mostowej", "B": " między 3 Maja a Młyńską", "C": " za rynkiem", "R": " przy rynku"}[b["view"]]
        seen = f"Seen on {WHERE[b['view']]}: {(b['notes'] or '').rstrip('.')}. Place, size and heights worked out from the perspective ({b['confidence']} confidence)."
        g = house(ghost, number, name, corner, f, w, d, e, max(r, e + .8), seen, **k)
        g["entry"]["evidence"] = seen + " No measurements survive: the hidden sides and the colours are estimated."
        out.append(g)
    return out
