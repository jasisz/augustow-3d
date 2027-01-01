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

import dziury1944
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
CLEAR = [((-296, 78), (-318, 150), (-243, 243), (-222, 222), (-262, 78)), ((-60, 138), (-218, 244), (-235, 221), (-76, 114)),
         ((-342, 124), (-312, 160), (-284, 165), (-284, 108), (-312, 98)), ((-74, 130), (-158, 26), (-172, 38), (-92, 142)), ((-176, 12), (-325, 116), (-310, 141), (-163, 39)),
         ((1127, 408), (1200, 388), (1222, 486), (1142, 505)),                                                      # the bare slope before the seminary
         ((2812, 1192), (2862, 1166), (2888, 1215), (2868, 1256), (2838, 1248)),
         ((204, -70), (290, -126), (304, -105), (218, -48))]                                                          # Długa before the three lost houses                                     # the clearing before the villa with the turret
NAMES = dict(C11="Łaźnia żydowska (mykwa), ul. Łazienna 6 (nie istnieje)", R03="Jasna kamienica z balkonem, Rynek 40", R04="Niski dom z podestem, Rynek 39", R05="Niski dom ze schodami, Rynek 38", R06="Niski jasny dom, Rynek 36", R07="Dom z wysokim szczytem, Rynek 34",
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
            P.box(0, w, -.1, 0, y, y + .2, "#b9ad95")
        return dict(wall="#d8cfbb", roof="#8d8a83", pattern=None, front=t, sides=(4, 8, 12, 16, 20), door=w * .6, sill=1.2, high=1.8, wide=1.2,
                    more=[dict(side=s, kind="window", at_m=x, levels=[0], sill_m=y, height_m=1.7, width_m=1.2) for s, row in (("front", t), ("left", (4, 8, 12, 16, 20)), ("right", (4, 8, 12, 16, 20))) for x in row for y in (4.6, 7.9)],
                    blocks=[*P.blocks, dict(rect_m=[w * .42, w * .42 + 1.5, d + 1.5, d + 3], from_m=-.3, to_m=30, color="#8f5844", top="#4a3a33")])
    return {}


BRICK, LIME = "#a5654f", "#ddd2bb"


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
    # over the cut corner the main roof simply falls to the eaves (the owner of the site, from the view over the roofs): no cap
    t0, t1, s0, s1 = 7.0, 13.2, .6, 6.8                                                        # the two wings, along each wall
    top, peak, deep = 7.0, 8.75, 4.6
    P.box(t0, t1, -.04, deep, e - .2, top, white)
    P.solid("tent", [(t0 - .35, -.4), (t1 + .35, -.4), (t1 + .35, deep + 1.4), (t0 - .35, deep + 1.4)], top, peak, white, dark, ridge_m=[[(t0 + t1) / 2, -.4], [(t0 + t1) / 2, deep + 1.4]])
    P.box(-.04, deep, d - s1, d - s0, e - .2, top, white)
    P.solid("tent", [(-.4, d - s1 - .35), (deep + 1.4, d - s1 - .35), (deep + 1.4, d - s0 + .35), (-.4, d - s0 + .35)], top, peak, white, dark, ridge_m=[[-.4, d - (s0 + s1) / 2], [deep + 1.4, d - (s0 + s1) / 2]])
    for (a, b), m0, m1 in ((front, t0, t1), (left, s0, s1)):                                   # cornices, the round light of the pediment
        P.on(a, b, m0 - .3, m1 + .3, top - .12, top + .05, "#fbf8ef", .3)
        P.on(a, b, m0, m1, 4.55, 4.7, "#fbf8ef", .12)
    for (a, b), m0, m1 in ((front, t0, t1), (left, s0, s1)):                                   # the pediments themselves, white like the wall
        mid, base, tip = (m0 + m1) / 2, top + .05, peak - .12
        P.blocks.append(dict(rect_m=[-.5, w, -.5, d], from_m=0, to_m=peak, color=white, top=white, shape="panel", line_m=[a, b], outline_m=[[m0 - .2, base], [m1 + .2, base], [mid, tip]], reach_m=[.1, .46]))
        P.on(a, b, mid - .15, mid + .15, top + .5, top + .9, "#3b3733", .5, .4)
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
    holes = [(t - .6, t + .6, 4.5, 6.6) for t in (1.2, 2.6, 5.1, 7.5, 10.0, 11.4)] + [(.9, 2.9, .6, 3.15), (9.7, 11.7, .6, 3.15), (4.4, 5.8, 0, 2.6), (6.9, 8.3, 0, 2.6), (4.1, 8.5, 3.85, 4.15)]
    striped(P, (0, 0), (w, 0), w, .45, 7.1, holes, step=.55)
    p.update(colors=dict(p["colors"], wall=LIME, trim="#cbbfa6", gable="#c9c0ae", side="#c9c0ae", roof="#625d56", frame="#efece2", surround="#e9e2d0", chimney="#8d5a48"), blocks=[*p.get("blocks", []), *P.blocks])
    p.pop("pilasters", None)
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


def market22(m):
    """Market 22 as photographed before the war: white, with an arched gateway, two long balconies, shop doors behind shutters and a sheet roof."""
    p = dict(m["params"])
    wall, sheet, e, top, w = "#f1ece0", "#85776c", 7.7, 10.7, 28.5
    P, a, b = Pen(), (0, 0), (w, 0)
    for t in (2.1, 4.2, 6.4, 8.7, 10.8, 14.2, 17.2, 19.7, 22.0, 24.5, 27.0):
        door = t in (6.4, 22.0)
        P.window(a, b, t, 1.0, 4.65 if door else 5.0, 6.75, 2, 3, "#e9e3d4", GLASS, "#f7f3e9")
    for t in (2.1, 4.1, 6.3, 8.6):
        P.window(a, b, t, 1.05, 1.45, 3.1, 2, 3, "#e9e3d4", GLASS, "#f7f3e9")
    board = "#5f4a3c"
    for t in (17.2, 22.1):                                                                     # windows between open shutters
        P.window(a, b, t, 1.0, 1.35, 3.0, 2, 3, "#e9e3d4", GLASS, "#f7f3e9")
        for k in (-1, 1):
            P.on(a, b, t + k * .85 - .26, t + k * .85 + .26, 1.3, 3.05, board, .08)
    P.on(a, b, 24.0, 25.0, 1.35, 3.0, board, .07)
    for t, open_ in ((10.8, True), (19.6, True), (27.0, False)):                                # shop doors up their steps
        P.on(a, b, t - .55, t + .55, .75, 3.15, "#3b322c" if open_ else board, .06)
        for k in (-1, 1) if open_ else ():
            P.on(a, b, t + k * .85 - .28, t + k * .85 + .28, .8, 3.15, board, .09)
        P.blocks += steps(t, .75, .8)
    P.on(a, b, 12.95, 15.35, -.2, 2.75, "#3a342f", .05)                                        # the gateway: a flat arch
    P.on(a, b, 13.25, 15.05, 2.75, 3.0, "#3a342f", .05)
    P.on(a, b, 13.65, 14.65, 3.0, 3.12, "#3a342f", .05)
    for t in (4.1, 6.4, 8.7, 22.1, 24.5):
        P.on(a, b, t - .5, t + .5, .15, .5, "#4a433d", .07)
    P.on(a, b, 0, w, 4.3, 4.42, "#e2dbcb", .08)
    P.on(a, b, 0, w, e - .3, e - .05, "#f7f3e9", .2)
    P.blocks += balcony(6.4, 2.45, 4.55) + balcony(22.1, 2.1, 4.55)
    P.solid("tent", [(0, -.4), (28.9, -.4), (28.9, 13.6), (0, 13.6)], e, top, sheet, sheet, ridge_m=[[0, 6.6], [23.0, 6.6]])
    for t, long in ((5.6, 3.2), (18.6, 2.4)):
        P.box(t, t + long, 6.2, 7.0, top - .5, top + .8, "#d9cfbd", "#8d8274")
    P.box(18.0, 18.9, 1.9, 4.2, e + .6, e + 1.75, "#6a5a4e", sheet)                             # one small dormer
    p.update(eave_m=e, plinth_m=.5, cornice=dict(height_m=.2, dentils=False), string_courses_m=[], chimneys=[], storeys=[], front=dict(doors=[]),
             colors=dict(p["colors"], wall=wall, side=wall, gable=wall, trim="#f7f3e9", plinth="#c9c0ae", roof=sheet, frame="#e9e3d4", surround="#f7f3e9"),
             roof=dict(overhang_m=.2, parts=[dict(kind="flat")]), blocks=P.blocks)
    m.update(params=p, name="Dom, Rynek Zygmunta Augusta 22 (przed wojną)",
             evidence="Seen on a photograph taken before the war from the middle of the market (seen, not copied): a white house of two floors, eleven windows above, an arched gateway, two balconies, shop doors with shutters. The same openings, in plain "
             "pink-brown plaster under red sheet, show on Street View of July 2012 and May 2013; today's attic, dentils and higher roof come from the rebuilding of 2013-2017. Heights from the proportions of the picture; colours estimated.")


def market21(m):
    """Market 21: the low house still had its upper room under a white pediment."""
    p, P = dict(m["params"]), Pen()
    white, t0, t1, top, peak = "#eee8da", 3.6, 8.0, 6.1, 7.4
    P.box(t0, t1, -.05, 5.5, 4.4, top, white)
    P.solid("tent", [(t0 - .3, -.35), (t1 + .3, -.35), (t1 + .3, 6.0), (t0 - .3, 6.0)], top, peak, "#57504a", "#57504a", ridge_m=[[5.8, -.35], [5.8, 6.0]])
    P.blocks.append(dict(rect_m=[-.5, 12, -.5, 1], from_m=0, to_m=peak, color=white, top=white, shape="panel", line_m=[[0, 0], [11.9, 0]], outline_m=[[t0 - .1, top], [t1 + .1, top], [5.8, peak - .12]], reach_m=[.1, .41]))
    for t in (4.5, 5.8, 7.1):
        P.window((0, 0), (11.9, 0), t, .8, 4.75 if t != 5.8 else 4.5, 5.85, 2, 2, "#e9e3d4", GLASS, white)
    P.blocks += balcony(5.8, 1.6, 4.4)
    p.update(colors=dict(p["colors"], wall=white, side=white, gable=white, trim="#f7f3e9", roof="#57504a"), blocks=[*p.get("blocks", []), *P.blocks])
    m.update(params=p, evidence="Its right half is seen on the photograph of Market 22 of before the war: white, with three small windows and a balcony under a pediment. The left half and the colours are estimated. " + m["evidence"])


BESIDE = {"244869341", "244869345", "244870156", "245162694", "245162697"}


def market1(ghost):
    """The low corner house at Market and Długa (today 3 Maja), gone since: five shop doors to the market, a wing with a pediment to the street."""
    w, d, e, white, sheet = 10.8, 12.8, 4.3, "#efe8d8", "#8b847a"
    P, front, left = Pen(), ((0, 0), (w, 0)), ((0, d), (0, 0))
    P.solid("tent", [(-.35, -.35), (w, -.35), (w, 9.0), (-.35, 9.0)], e, 7.1, sheet, sheet, ridge_m=[[4.8, 4.4], [w, 4.4]])
    for t in (2.5, 4.3, 6.3, 8.4, 10.0):                                                       # shop doors, dark shutters closed or folded in
        P.on(*front, t - .72, t + .72, .25, 3.15, "#f8f3e8", .05)
        P.on(*front, t - .55, t + .55, .25, 3.0, "#4b423b", .08)
        P.on(*front, t - .03, t + .03, .3, 2.95, "#2f2925", .1)
    for a, b, long in ((*front, w), (*left, d)):
        P.on(a, b, 0, long, 3.55, 3.7, "#f8f3e8", .1)
        P.on(a, b, 0, long, e - .25, e, "#f8f3e8", .24)
    for k in (2.0, 3.6, 5.2):
        P.window(*left, d - k, .95, 1.15, 3.05, 2, 3, "#f4efe3", GLASS, "#f8f3e8")
    d0, d1, top, peak = 6.5, 12.7, 6.2, 7.7                                                    # the wing, its gable to the street
    P.box(-.05, 6.5, d0, d1, e - .1, top, white)
    P.solid("tent", [(-.4, d0 - .3), (6.8, d0 - .3), (6.8, d1 + .3), (-.4, d1 + .3)], top, peak, sheet, sheet, ridge_m=[[-.4, (d0 + d1) / 2], [6.8, (d0 + d1) / 2]])
    mid = d - (d0 + d1) / 2
    P.blocks.append(dict(rect_m=[-.5, w, -.5, d], from_m=0, to_m=peak, color=white, top=white, shape="panel", line_m=[[0, d], [0, 0]], outline_m=[[d - d1 - .15, top], [d - d0 + .15, top], [mid, peak - .12]], reach_m=[.1, .46]))
    P.on(*left, mid - .18, mid + .18, top + .45, top + .95, "#3b3733", .5, .4)
    P.on(*left, d - d1 - .2, d - d0 + .2, top - .12, top + .04, "#f8f3e8", .3)
    for s in (mid - 2.1, mid - .7, mid + .7, mid + 2.1):
        P.window(*left, s, .9, 1.15, 3.05, 2, 3, "#f4efe3", GLASS, "#f8f3e8")
    for s in (mid - 1.6, mid, mid + 1.6):
        P.window(*left, s, .9, 4.5 if s == mid else 4.75, 5.9, 2, 2, "#f4efe3", GLASS, "#f8f3e8")
    P.box(-1.0, 0, d - mid - 1.6, d - mid + 1.6, 4.25, 4.4, "#8a8377")
    for k in range(15):
        P.box(-.98, -.94, d - mid - 1.55 + .22 * k, d - mid - 1.52 + .22 * k, 4.4, 5.3, "#2f2b28")
    P.box(-1.0, -.92, d - mid - 1.6, d - mid + 1.6, 5.28, 5.34, "#2f2b28")
    P.box(5.4, 6.6, 8.6, 9.3, 5.0, 8.3, "#8d5a48", "#5a4a42")
    f = (-.8195, .5731)
    corner = (-82.7 + .5731 * (w + .12), 119.0 + .8195 * (w + .12))                                                # the party wall with no. 2 stands; the front runs on from it
    centre = (corner[0] - .5731 * w / 2 + .8195 * d / 2, corner[1] - .8195 * w / 2 - .5731 * d / 2)
    return ghost(284, "Dom narożny, Rynek Zygmunta Augusta 1 (nie istnieje)", (O[0] + centre[0] / KX, O[1] + centre[1] / KY), f, w, d, dict(
        colors=colors(white, sheet, plinth="#b7ad9b"), bodies=[dict(rect_m=[0, w, 0, d], height_m=e, plinth_m=.5, color=white)], roofs=[], stacks=[], blocks=P.blocks),
        "Seen, not copied, on an old photograph from the market, with the towers of the basilica behind it: one storey, a hipped sheet roof, five shop doors. The side to the street, three windows and a wing with a pediment and a balcony, follows an earlier "
        "photograph of a draper's shop that is most likely, not surely, the same house. It leans on the wall of no. 2, which still stands and gave the scale. Today a department store stands here.")


SHOTS = "photographs of the south-east side of the market of about 1915 and from between the wars"


SOUTH_WEST = "a postcard of 1914-1918 along the south-west side of the market, with the tower of the town hall at its end, and a photograph of about 1915 from the other end"


def old_look(m, told, shots=SHOTS, **new):
    p = dict(m["params"])
    p.update({k: v for k, v in new.items() if k != "colors"}, colors=dict(p["colors"], **new.get("colors", {})))
    m.update(params=p, evidence=f"Seen, not copied, on {shots}: {told} The colours are estimated. " + m["evidence"])


def market2(m):
    blocks = [b for b in m["params"]["blocks"] if b["from_m"] > 4]
    P = Pen()
    P.on((0, 0), (7, 0), 3.35, 4.45, .3, 3.0, "#4b423b", .06)
    for t in (1.5, 6.2):
        P.on((0, 0), (7, 0), t - 1.2, t - .75, .9, 3.1, "#5f4a3c", .08)
        P.on((0, 0), (7, 0), t + .75, t + 1.2, .9, 3.1, "#5f4a3c", .08)
    old_look(m, "white, three windows above, an iron balcony, shop windows behind shutters, a sheet roof with a small eyebrow light.",
             colors=dict(wall="#efe9dc", side="#e2dccf", gable="#e2dccf", trim="#f8f4ea", plinth="#b7ad9b", roof="#8b847a", stone="#b7ad9b", frame="#efece2", door="#4b423b"),
             blocks=[dict(b, color={"#4b8f8a": GLASS}.get(b["color"], b["color"])) for b in blocks] + P.blocks,
             roof=dict(m["params"]["roof"], dormers=[dict(t_m=3.9, width_m=1.1, height_m=.6, up=.3, color="#8b847a")]), chimneys=[dict(t_m=5.4, d_m=7.2, top_m=12.0, size_m=[2.0, .9])])


def market3(m):
    roof = dict(m["params"]["roof"])
    roof.pop("dormers", None)
    p = m["params"]
    front = dict(p["front"], doors=[dict(t_m=t, width_m=1.35, height_m=3.0, steps=0) for t in (1.9, 5.6, 8.8, 12.0, 15.7)])
    storeys = [dict(p["storeys"][0], bays_t_m=[7.2, 10.4, 13.4], sill_m=1.0, height_m=2.3), p["storeys"][1]]
    old_look(m, "pale brick from the ground up with dark brick patterns round seven windows, iron urns over both ends, five shop doors and no dormers.", ground_walls="brick", roof=roof, front=front, storeys=storeys,
             colors=dict(wall="#c4a77a", ground="#c4a77a", roof="#4c443f", door="#463a33", surround="#85503f", plinth="#85796a"), blocks=[b for b in p["blocks"] if b["from_m"] > 4.3])


def market4(m):
    p = m["params"]
    old_look(m, "two floors with four windows, and over them a room under a pediment with a balcony of its own.", eave_m=8.6,
             storeys=[dict(sill_m=.9, height_m=2.4, width_m=1.2, bays_t_m=[3.4, 5.9]), dict(sill_m=4.9, height_m=2.0, width_m=1.0, lintel=True, bays_t_m=[.9, 2.7, 4.5, 6.3])],
             front=dict(doors=[dict(t_m=1.4, width_m=1.2, height_m=2.7, steps=1), dict(t_m=4.7, width_m=1.0, height_m=2.7, steps=1)], balconies=[dict(t_m=3.6, width_m=3.4, level_m=4.6), dict(t_m=3.6, width_m=2.6, level_m=8.7, depth_m=.8)]),
             colors=dict(wall="#d9cfb8", trim="#f3eee0", roof="#7a746b", frame="#efece2", plinth="#a49a88"),
             roof=dict(overhang_m=.3, parts=[dict(rect_m=[0, 7.2, 0, 14.3], kind="gable", ridge_m=12.2)]), chimneys=[dict(t_m=6.2, d_m=7.4, top_m=13.2, size_m=[1.2, .8])],
             blocks=[*p.get("blocks", []), *_room()])


def _room():
    P, white, sheet = Pen(), "#ece5d3", "#7a746b"
    P.box(1.0, 6.2, -.04, 5.4, 8.5, 11.0, white)
    P.solid("tent", [(.7, -.35), (6.5, -.35), (6.5, 6.6), (.7, 6.6)], 11.0, 12.2, sheet, sheet, ridge_m=[[3.6, -.35], [3.6, 6.6]])
    P.blocks.append(dict(rect_m=[-.5, 8, -.5, 1], from_m=0, to_m=12.2, color=white, top=white, shape="panel", line_m=[[0, 0], [7.2, 0]], outline_m=[[.85, 11.0], [6.35, 11.0], [3.6, 12.1]], reach_m=[.1, .41]))
    P.on((0, 0), (7.2, 0), .8, 6.4, 10.9, 11.05, "#f8f4ea", .3)
    for t in (2.1, 3.6, 5.1):
        P.window((0, 0), (7.2, 0), t, .95, 8.85 if t == 3.6 else 9.2, 10.65, 2, 2, "#efece2", GLASS, "#f8f4ea")
    return P.blocks


def market5(m):
    p = m["params"]
    old_look(m, "two floors, three windows under small pediments, a long balcony, shop doors below; the narrow house of today was built anew on the same plot.", eave_m=8.6, string_courses_m=[4.2],
             storeys=[dict(sill_m=1.0, height_m=2.1, width_m=1.1, bays_t_m=[1.1, 4.7]), dict(sill_m=5.0, height_m=2.0, width_m=1.05, surround=True, pediment=True, bays_t_m=[1.0, 2.9, 4.8])],
             front=dict(doors=[dict(t_m=2.9, width_m=1.3, height_m=2.8, steps=1)], balconies=[dict(t_m=2.9, width_m=3.6, level_m=4.6)]),
             colors=dict(wall="#e3d6bb", trim="#f3ecdb", roof="#6f665d", frame="#efece2", door="#4b423b", plinth="#a49a88"), roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="parallel", ridge_m=12.0)]),
             chimneys=[dict(t_m=3.6, d_m=6.6, top_m=13.0, size_m=[1.8, .8])], blocks=[])


def market8(m):
    old_look(m, "the house with the chemist's shop, its brick not yet painted, corner stones and cornices pale, two small gables, steps up to the door in the left bay.", walls="brick",
             colors=dict(wall="#b0745a", trim="#e0d5bf", plinth="#8c8172", roof="#5d554d", frame="#efece2", side="#e6dfd0", gable="#b3aa9a", door="#463a33"),
             facades=dict(left=dict(bays_m=[], color="#e6dfd0")))


def shop_doors(points, low, high):
    """Doors of shops between folded shutters, on the front."""
    P = Pen()
    for t in points:
        P.on((0, 0), (40, 0), t - .6, t + .6, low, high, "#463a33", .06)
    return P.blocks + shutters(points, low + .05, high - low - .05, 1.2, "#4f4238")


ROW = "a postcard of about 1910 along the south-east side of the market and a photograph of the same row from between the wars"
PLASTER = dict(wall="#e8e1cf", side="#dcd4c1", gable="#cfc6b3", trim="#f6f1e4", surround="#f6f1e4", ground="#e8e1cf", roof="#665d55", frame="#efece2", door="#463a33", plinth="#b0a591", stone="#b0a591")


CORNICE = dict(cornice=dict(height_m=.4), string_courses_m=[4.35])   # Rynek 9 and 10 today draw their cornices as blocks; the old fronts have their own


def market9(m):
    old_look(m, "pale plaster, six windows above, a long iron balcony, shop doors behind shutters.", ROW, colors=PLASTER, front=dict(doors=[], bays_t_m=[1.6, 4.2, 6.9, 9.5, 12.2, 14.8], balconies=[dict(t_m=5.6, width_m=7.0, level_m=4.75)]),
             storeys=[dict(sill_m=1.0, height_m=2.0, width_m=1.05, bays_t_m=[4.2, 9.5, 14.8]), dict(sill_m=5.3, height_m=1.8, width_m=1.05)], blocks=shop_doors([1.6, 6.9, 12.2], .4, 3.1), **CORNICE)


def market9a(m):
    old_look(m, "grey plaster, four windows above, shop doors and shutters.", ROW, colors=dict(PLASTER, wall="#cfc7b6", ground="#cfc7b6"), front=dict(doors=[]),
             storeys=[dict(sill_m=1.0, height_m=1.9, width_m=1.05, bays_t_m=[5.2, 11.3]), dict(sill_m=5.4, height_m=1.75, width_m=1.05, surround=True, bays_t_m=[2.3, 5.2, 8.3, 11.3])], blocks=shop_doors([2.3, 8.3], .4, 3.1), **CORNICE)


def market10(m):
    old_look(m, "white plaster, six windows above, an iron balcony, shop doors up a step and a gateway at the right.", ROW, colors=PLASTER, front=dict(doors=[], gate=dict(t_m=12.0, width_m=2.2, height_m=2.9), balconies=[dict(t_m=6.6, width_m=3.6, level_m=4.9)]),
             storeys=[dict(sill_m=1.1, height_m=1.9, width_m=1.05, bays_t_m=[3.4, 9.6]), dict(sill_m=5.35, height_m=1.75, width_m=1.1, surround=True, bays_t_m=[1.25, 3.4, 5.55, 7.7, 9.85, 12.0])],
             blocks=shop_doors([1.2, 6.6], .4, 3.1), **CORNICE)


def market11(m):
    p = m["params"]
    old_look(m, "the end of the pale row at the corner, a balcony over the shop door.", ROW, colors=PLASTER, blocks=[b for b in p.get("blocks", []) if not (b["rect_m"][2] < -.4 and b["from_m"] < 2)],
             storeys=[dict(sill_m=1.1, height_m=1.9, width_m=1.05, bays_t_m=[2.0, 4.4, 9.3, 11.7]), p["storeys"][1]], front=dict(doors=[dict(t_m=6.8, width_m=1.3, height_m=2.8, steps=2)], balconies=p["front"]["balconies"]))


def market12(m):
    old_look(m, "pale plaster, five windows above, shop doors at both ends and a dark roof.", SOUTH_WEST, chimneys=[dict(t_m=6.0, d_m=6.0, top_m=10.4, size_m=[.6, .6])],
             storeys=[dict(sill_m=1.2, height_m=1.8, width_m=1.0, bays_t_m=[3.9, 6.1, 8.3]), dict(sill_m=4.6, height_m=1.6, width_m=.9, bays_t_m=[1.7, 3.9, 6.1, 8.3, 10.5])], front=dict(doors=[]), blocks=shop_doors([1.6, 10.8], .3, 2.9),
             colors=dict(wall="#e9e2d0", trim="#f3eee0", roof="#57504a", frame="#efece2", plinth="#b7ad9b"))


def market13(m):
    old_look(m, "pale plaster, five windows above, a balcony in the middle, shop doors behind shutters.", SOUTH_WEST, string_courses_m=[4.4, 5.2],
             storeys=[dict(sill_m=1.4, height_m=1.9, width_m=1.05, bays_t_m=[6.0, 8.2]), dict(sill_m=5.5, height_m=1.75, width_m=1.0, bays_t_m=[1.5, 3.7, 5.9, 8.1, 10.4])],
             front=dict(doors=[], balconies=[dict(t_m=5.9, width_m=2.9, level_m=4.9)]), blocks=shop_doors([3.4, 10.5], .5, 3.3),
             colors=dict(wall="#ebe4d2", side="#d9d1be", gable="#8d8375", trim="#f6f1e4", surround="#f6f1e4", roof="#4f4842", frame="#efece2", plinth="#b7ad9b"), facades={})


def market14(m):
    p = m["params"]
    old_look(m, "pale plaster with the same toothed cornice, panels and gateway as today, and an iron balcony under the fourth and fifth window.", SOUTH_WEST,
             front=dict(p["front"], balconies=[dict(t_m=9.5, width_m=3.8, level_m=4.6)]), blocks=[],
             colors=dict(wall="#d9ceb7", trim="#efe8d6", plinth="#a79c89", roof="#6a5a50", frame="#efece2", door="#463a33", stone="#a79c89"))


def market15(m):
    """The hotel of 1915 in one pale colour."""
    tint = {"#86cdb3": "#e6dec9", "#ddcdbd": "#ece5d3", "#8f8378": "#f6f1e4", "#b7a797": "#f6f1e4", "#855346": "#b0a591"}
    def wash(x):  # noqa: E306
        return {k: wash(v) for k, v in x.items()} if isinstance(x, dict) else [wash(v) for v in x] if isinstance(x, list) else tint.get(x, x) if isinstance(x, str) else x
    p = wash(m["params"])
    p["blocks"] = [b for b in p.get("blocks", []) if not (b["rect_m"][2] < -.4 and b["from_m"] < 2)]                   # today's terrace and its rails
    for key, value in p.items():                                                                                      # the ground floor is the one of the postcard
        if isinstance(value, list) and value and isinstance(value[0], dict) and "at_m" in value[0]:
            p[key] = [s for s in value if not (s["side"] == "front" and s["sill_m"] < 4)]
    P, a, b = Pen(), (0, 0), (27.6, 0)
    for t in (6.9, 9.2, 14.6, 16.6):
        P.window(a, b, t, 1.05, 1.4, 3.35, 2, 3, "#efece2", GLASS, "#f6f1e4")
    for t in (1.6, 4.3, 12.2, 19.2, 20.8, 22.4, 24.0, 25.6):
        P.on(a, b, t - .68, t + .68, .3, 3.5, "#f6f1e4", .09)
        P.on(a, b, t - .55, t + .55, .3, 3.4, "#463a33", .12)
        P.blocks += steps(t, .3, .7)
    p["blocks"] += P.blocks + shutters([4.3], .5, 2.8, 1.15) + shutters([6.9], 1.4, 1.95, 1.1)
    m.update(params=p, evidence=f"Seen, not copied, on {SOUTH_WEST}: a hotel behind two pale fronts under one sheet roof, each with its iron balcony; below, tall shop doors in a row at the right, doors and a shuttered window at the left. Windows above as today; the exact places of the doors and the colours are estimated. " + m["evidence"])


def market16(m):
    old_look(m, "pale plaster, two balconies, windows as today.", SOUTH_WEST, colors=dict(wall="#e4dcc7", trim="#f3eee0", roof="#6f665d", frame="#efece2", plinth="#b0a591", door="#463a33"))


def seminary(m):
    """The teachers' seminary, today the Second Secondary School, as on a photograph of the 1930s: two low dormers instead of five, dark windows, white walls under tiles."""
    tint = {"#7c2f2c": "#4f4037", "#6d2f27": "#e3ded2", "#f0ece0": "#f4f1e8", "#9c3f38": "#9a5a48", "#e6e1d4": "#d8d2c5", "#9e3a34": "#cfc8ba", "#8c4436": "#cfc8ba"}
    def wash(x):  # noqa: E306
        return {k: wash(v) for k, v in x.items()} if isinstance(x, dict) else [wash(v) for v in x] if isinstance(x, list) else tint.get(x, x) if isinstance(x, str) else x
    p = wash({k: v for k, v in m["params"].items() if k != "lettering"})
    p["colors"]["trim"] = "#e3ded2"
    p["roofs"] = [r for r in p["roofs"] if not (r["rect_m"][2] == 10.6 and r["eave_m"] > 12)]
    p["blocks"] = [b for b in p["blocks"] if not (b["from_m"] > 9 and 10.4 < b["rect_m"][2] < 10.65 and 12 < b["rect_m"][0] < 42.5)]
    for b in p["blocks"]:
        if b["from_m"] == .55 and b["to_m"] == .75:                                                                  # today's red line above the foot
            b.update(color="#d8d2c5", top="#d8d2c5")
    p["blocks"] = [b for b in p["blocks"] if b.get("top") != "#b1362f" and b["color"] != "#33302e"]                                             # today's ramp at the second door and a vent
    p["blocks"] = [dict(b, color="#4a3d35", top="#4a3d35") if b["color"] == "#e3ded2" and b["to_m"] - b["from_m"] > 1.8 and b["rect_m"][3] < 10 and .9 < b["rect_m"][1] - b["rect_m"][0] < 2.2 else b for b in p["blocks"]]
    P = Pen()
    for t in (16.4, 28.4):
        p["roofs"].append(dict(kind="hip", ridge="perpendicular", rect_m=[t - 2, t + 2, 10.6, 16.5], eave_m=12.2, ridge_m=13.7, overhang_m=.35))
        P.box(t - 2, t + 2, 10.6, 13.2, 10.2, 12.2, "#f4f1e8", "#9a5a48")
        for k in range(4):
            P.window((t - 2, 10.6), (t + 2, 10.6), .65 + .9 * k, .72, 11.0, 12.0, 2, 2, "#4f4037", "#47525a", "#f4f1e8")
    p["stacks"] = [s for s in p["stacks"] if s["side"] != "right"]
    for t, wide in ((4.3, 1.3), (5.7, .55), (7.6, 1.3), (9.5, .55), (10.8, 1.3), (13.0, 1.3), (15.8, 1.3), (18.9, 1.3), (21.8, 1.3)):
        p["stacks"].append(dict(side="right", at_m=t, sill_m=5.8, height_m=2.0, width_m=wide))
        if t in (4.3, 10.8):
            p["stacks"].append(dict(side="right", kind="door", at_m=t, sill_m=.9, height_m=2.8, width_m=1.2, color="#5a493d"))
        else:
            p["stacks"].append(dict(side="right", at_m=t, sill_m=2.0, height_m=2.0, width_m=wide))
    p["blocks"] += P.blocks
    m.update(params=p, evidence="Seen, not copied, on a photograph of the 1930s in the M. K. Ciurlionis National Museum of Art in Kaunas, captioned Seminarjum: the same building with two wide dormers, dark window frames, tiles and nine openings on the northern side. "
             "Their places along the wall were worked out from the photograph; the colours and the rear, which it does not show, are estimated. " + m["evidence"])


def stalls(ghost):
    """Two eight-sided timber stalls with shingled roofs on the market before the hotel."""
    made = []
    for number, (x, y), r in ((287, (-212.5, 60.5), 3.1), (288, (-221.5, 69.5), 2.9)):
        P, w = Pen(), 2 * r
        ring = lambda q: [(r + q * math.cos(math.pi * (k + .5) / 4), r + q * math.sin(math.pi * (k + .5) / 4)) for k in range(8)]  # noqa: E731
        P.solid("prism", ring(r), 0, 2.5, "#9c8d78", "#6f6252")
        wall = ring(r)
        for k in range(8):
            a, b = wall[(k + 1) % 8], wall[k]
            a, b = (a, b) if (b[0] - a[0]) * (r - a[1]) - (b[1] - a[1]) * (r - a[0]) > 0 else (b, a)                  # seen from outside, left to right
            long = math.dist(a, b)
            P.on(a, b, 0, .12, 0, 2.5, "#7d705e", .05)
            if k % 2:
                P.on(a, b, .35, long - .35, 1.05, 2.15, "#3f3731", .04)
                P.on(a, b, .25, long - .25, .93, 1.05, "#7d705e", .12)
        for k in range(6):                                                                                          # one smooth cap; the courses of shingles show as thin steps
            q = (r + 1) * (1 - k / 6)
            P.solid("tent", ring(q), 2.3 + (r + 1 - q) * .45 + .05 * k, 2.3 + (r + 1) * .45 + .05 * k, "#5e5347", "#85786a" if k % 2 else "#7b6f61", ridge_m=[[r, r]])
        made.append(ghost(number, "Drewniany kram pod gontem, Rynek (nie istnieje)", (O[0] + x / KX, O[1] + y / KY), (.56, .83), w, w,
                          dict(colors=colors("#9c8d78", "#857562", plinth="#7d705e"), bodies=[dict(rect_m=[r - 1.6, r + 1.6, r - 1.6, r + 1.6], height_m=2.3, color="#9c8d78")], roofs=[], stacks=[], blocks=P.blocks),
                          f"Seen, not copied, on {SOUTH_WEST}: eight-sided stalls of boards under shingled roofs on the market before the hotel. Place and size are estimated from the houses behind."))
    return made


def row6(ghost):
    """What stood between no. 5 and the chemist's at no. 8: a white house of two floors and a low house with shops, then a timber gate."""
    f, u = (-.788, .614), (-.614, -.788)                                                       # towards the square; along the front, left to right
    start = (-105.05, 89.35)
    def at(t, d):  # noqa: E306
        return (O[0] + (start[0] + u[0] * t - f[0] * d) / KX, O[1] + (start[1] + u[1] * t - f[1] * d) / KY)
    white, sheet = "#f0eadc", "#77706a"
    P, w, d, e = Pen(), 11.8, 11.5, 8.6
    a, b = (0, 0), (w, 0)
    for t in (1.2, 3.1, 5.6, 8.0, 10.3):
        P.window(a, b, t, 1.0, 4.75 if t == 8.0 else 5.1, 7.0, 2, 3, "#efece2", GLASS, "#f8f4ea")
    for t, shop in ((1.3, True), (3.4, False), (5.4, True), (7.6, False), (10.4, True)):
        if shop:
            P.on(a, b, t - .55, t + .55, .55, 3.2, "#463a33", .06)
            P.blocks += steps(t, .55, .8)
        else:
            P.window(a, b, t, 1.0, 1.2, 3.1, 2, 3, "#efece2", GLASS, "#f8f4ea")
        P.blocks += shutters([t], 1.2 if not shop else .6, 1.9 if not shop else 2.6, 1.1)
    P.on(a, b, 0, w, 4.2, 4.34, "#f8f4ea", .1)
    P.on(a, b, 0, w, e - .25, e, "#f8f4ea", .24)
    P.blocks += balcony(8.4, 2.6, 4.65)
    P.solid("tent", [(0, -.4), (w + .3, -.4), (w + .3, d + .3), (0, d + .3)], e, 11.9, sheet, sheet, ridge_m=[[0, 5.6], [w - 4.5, 5.6]])
    P.box(4.6, 6.4, 5.2, 6.0, 11.0, 12.9, "#8d5a48", "#5a4a42")
    told = f"Seen, not copied, on {SHOTS}, between no. 5 and the house with the chemist's shop, both of which still stand and gave the place and the scale: "
    one = ghost(285, "Biały dom z długim balkonem, Rynek 6 (nie istnieje)", at(w / 2, d / 2), f, w, d, dict(colors=colors(white, sheet, plinth="#b7ad9b"), bodies=[dict(rect_m=[0, w, 0, d], height_m=e, plinth_m=.55, color=white)],
                roofs=[], stacks=[], blocks=P.blocks), told + "two floors, a long iron balcony, shop doors behind shutters, the roof sloping down to its lower neighbour.")
    P, gap, w, d, e = Pen(), 11.9, 14.2, 10.5, 4.4
    a, b = (0, 0), (w, 0)
    for k, t in enumerate((1.2, 3.1, 5.0, 7.0, 8.9, 10.9, 12.8)):
        if k in (0, 3, 6):
            P.on(a, b, t - .55, t + .55, .45, 3.0, "#4b423b", .06)
            P.blocks += steps(t, .4, .8)
        else:
            P.window(a, b, t, 1.0, 1.1, 2.95, 2, 3, "#efece2", GLASS, "#f8f4ea")
        P.blocks += shutters([t], 1.1 if k not in (0, 3, 6) else .5, 1.85 if k not in (0, 3, 6) else 2.45, 1.05)
    P.on(a, b, 0, w, e - .22, e, "#f8f4ea", .22)
    P.solid("tent", [(0, -.4), (w + .3, -.4), (w + .3, d + .3), (0, d + .3)], e, 8.1, "#4f4842", "#4f4842", ridge_m=[[0, 5.1], [w - .2, 5.1]])
    P.box(9.5, 10.6, 4.8, 5.5, 7.4, 9.2, "#8d5a48", "#5a4a42")
    P.box(w + .1, w + 4.6, .3, .42, 0, 2.9, "#8b7866")                                          # the boarded gate to the yard
    for x in (w + 1.6, w + 3.1):
        P.box(x, x + .12, .2, .5, 0, 3.1, "#6e5d4e")
    two = ghost(286, "Niski dom ze sklepami, Rynek 7 (nie istnieje)", at(gap + w / 2, d / 2), f, w, d, dict(colors=colors(white, "#4f4842", plinth="#b7ad9b"), bodies=[dict(rect_m=[0, w, 0, d], height_m=e, plinth_m=.45, color=white)],
                roofs=[], stacks=[], blocks=P.blocks), told + "one storey under a steep dark roof, shop doors and shutters, beside it the boarded gate of the yard.")
    return [one, two]


BEFORE = {"198312071": seminary, "244869341": market2, "244869344": market3, "244869343": market4, "244869345": market5, "244870156": market8, "244870153": market9, "244870152": market9a, "244870155": market10, "244870154": market11, "244868317": market12, "244868318": market13, "244868320": market14, "244868322": market15, "244868319": market16, "241440037": market22, "241440043": market21, "241440046": striped26, "244830640": striped_corner, "244913031": lodge}

# What lay on the streets before asphalt: setts and cobbles where the pictures show them, the state road, and bare ground elsewhere (estimated).
PAVED = re.compile(r"Rynek Zygmunta|Mostowa|Maja|Długa|Kościelna|Kościuszki|Kopernika|Wojska Polskiego|29 Listopada|Wierzbna")
ROADS = {"trunk", "trunk_link", "primary", "primary_link", "secondary", "secondary_link"}


SQUARE = [(-66, 137), (-77, 146), (-154, 198), (-216, 240), (-240, 236), (-253, 219), (-262, 200), (-280, 187), (-304, 154), (-312, 147), (-329, 126), (-317, 115), (-247, 65), (-179, 13), (-157, 30), (-76, 128)]


def pave(root):
    """The whole market in cobbles, from wall to wall, round the park: the pictures show no lawns and no kerbed islands."""
    from shapely.geometry import LineString, Polygon
    from shapely.ops import unary_union
    at = {n.get("id"): ((float(n.get("lon")) - O[0]) * KX, (float(n.get("lat")) - O[1]) * KY) for n in root.iter("node")}
    cut = []
    for way in root.iter("way"):
        tag = {t.get("k"): t.get("v") for t in way.findall("tag")}
        ring = [at[n.get("ref")] for n in way.findall("nd") if n.get("ref") in at]
        if len(ring) > 3 and ring[0] == ring[-1] and ("building" in tag or way.get("id") == "41336937"):
            cut.append(Polygon(ring).buffer(.3 if "building" in tag else 0))
    park = Polygon([at[n.get("ref")] for n in next(w for w in root.iter("way") if w.get("id") == "41336937").findall("nd")])
    open_ = Polygon(SQUARE).difference(park)
    for way in list(root.iter("way")):                                                         # today's walks and crossings on the square; the pavement along the north-east row is old
        tag = {t.get("k"): t.get("v") for t in way.findall("tag")}
        line = [at[n.get("ref")] for n in way.findall("nd") if n.get("ref") in at]
        if tag.get("highway") in ("footway", "path", "cycleway", "pedestrian") and way.get("id") != "1174740744" and len(line) > 1:
            walk = LineString(line)
            if walk.intersection(open_).length > .6 * walk.length:
                root.remove(way)
    rest = Polygon(SQUARE).difference(unary_union(cut)).buffer(-.4).buffer(.4).simplify(.2)
    number = 9_700_000_000
    middle = (-215, 130)                                                                       # a ring with a hole is no way: cut into four quarters through the park
    far = [(-600, 130), (-215, 500), (200, 130), (-215, -300)]
    for k in range(4):
        part = rest.intersection(Polygon([middle, far[k], far[(k + 1) % 4]]))
        for piece in getattr(part, "geoms", [part]):
            if piece.geom_type != "Polygon" or piece.area < 12:
                continue
            refs = []
            for x, y in piece.exterior.coords[:-1]:
                number += 1
                refs.append(str(number))
                root.append(ET.Element("node", id=str(number), lon=f"{O[0] + x / KX:.7f}", lat=f"{O[1] + y / KY:.7f}", version="1"))
            number += 1
            way = ET.SubElement(root, "way", id=str(number), version="1")
            for ref in refs + refs[:1]:
                ET.SubElement(way, "nd", ref=ref)
            for key, value in (("highway", "pedestrian"), ("area", "yes"), ("surface", "cobblestone")):
                ET.SubElement(way, "tag", k=key, v=value)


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


def old_walk(way):
    """True for a cycle path of today, which goes; a walk shared with cycles stays as a plain trodden one."""
    tag = {t.get("k"): t for t in way.findall("tag")}
    value = lambda key: tag[key].get("v") if key in tag else None  # noqa: E731
    if value("highway") not in ("cycleway", "path", "footway") or not (value("highway") == "cycleway" or value("bicycle") == "designated"):
        return False
    if value("highway") == "cycleway" and value("foot") not in ("yes", "designated"):
        return True
    for key in list(tag):
        if key in ("bicycle", "segregated", "surface", "width") or key.startswith(("cycleway", "footway")):
            way.remove(tag[key])
    tag["highway"].set("v", "footway")
    ET.SubElement(way, "tag", k="surface", v="ground")
    return False


def houses(ghost, taken=(), kept=()):
    """`taken`: plans of the lost houses already built from other pictures; `kept`: (way, plan) of old houses that still stand. Those come first."""
    out = []
    for number, (key, b) in enumerate(json.loads(DATA.read_text()).items(), 200):
        if key in STANDING or key in OPEN or key in dziury1944.GONE:
            continue
        b = dziury1944.shifted(key, b)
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
        if key == "C11":
            b = dict(b, notes=(b["notes"] or "").rstrip(".") + ". A roof stands here on the aerial photograph of 1944 too; the ritual bath with a bathhouse stood at Lazienna 6 between the wars and was pulled down in 1968 or 1969 (Virtual Shtetl), so this long house is most likely it")
        seen = f"Seen on {WHERE[b['view']]}: {(b['notes'] or '').rstrip('.')}. Place, size and heights worked out from the perspective ({b['confidence']} confidence)."
        g = house(ghost, number, name, corner, f, w, d, e, max(r, e + .8), seen, **k)
        if key in dziury1944.TOWER:
            seen += f" Moved {math.hypot(*dziury1944.TOWER[key]):.0f} m onto the roof or the walls that the aerial photographs of October 1944 show there (round 54)."
        g["entry"]["evidence"] = seen + (" Its walls are as pale on the postcard as the plastered houses, so they are taken to be plastered." if key == "M" else "") + " No measurements survive: the hidden sides and the colours are estimated."
        out.append(g)
    return out
