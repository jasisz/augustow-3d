"""Ulica Tartaczna between the wars, after a photograph by Judel Rotsztejn (Museum of the Augustow Land; seen, not copied into the repository).

The photograph looks east-north-east along the street from about 13 m east of Robotnicza: a sandy road some 8 m wide between picket fences,
tall pines on both sides and in the yards, and the sawmill workers' cottages one plan after another, short side to the street, under steep
hipped roofs of shingles, walls of grey weathered boards. The houses that keep that plan today (1, 5, 8, 9, 12, 13, 17) get it back here,
on the rectangle of their main body; later side rooms, verandas and gables to the street go. Window places follow the cottages that kept
them (12, 13, 17); the rest are estimates."""
import math
import random

from rozebrane_ulice import Timber

COTTAGES = {"440042655": "12", "440039647": "13", "440039827": "17", "440042796": "8", "440039884": "5", "440039864": "9", "440039665": "1", "440042802": "4"}
BOARDS, SHINGLE, CASING = "#8a7a66", "#6c655b", "#d9d2c2"

# Camera of the photograph (Astra's fit, puzzle 13): lon, lat, height above ground, heading, tilt, vertical field, roll.
CAMERA = [23.027477, 53.853184, 2.8, 69.9, 3.2, 25.5, -0.8]
AXIS = (2970.7, 1132.2, 78.15)                  # metres east and north of the basilica point; heading of the street's first straight


def cottage(params):
    """The cottage as built: 5.8-6.1 x 10 m, eaves 3.7 m, ridge 7.45 m under a steep hip of shingles; one window to the street."""
    main = next(p for p in params["roof"]["parts"] if p["kind"] in ("hip", "gable"))
    t0, t1, d0, d1 = main["rect_m"]
    t0, t1 = (t1 - 6.0, t1) if t1 - t0 > 7 else (t0, t1)      # no. 1: the old body is the right-hand part
    h = Timber((t0, t1, d0, d0 + 10.0), 3.7, 7.45, BOARDS, SHINGLE, kind="hip", along="perpendicular", trim=CASING, plinth=.35, stone="#857d70")
    h.roofs[0]["overhang_m"] = .5
    w = t1 - t0
    h.window("front", t0 + w / 2, 1.15, 2.45, 1.0, casing=CASING, frame=CASING, rows=(.62,))
    for side, line in (("left", t0), ("right", t1)):
        for d in (d0 + 2.6, d0 + 7.0):
            h.window(side, d, 1.15, 2.45, 1.0, casing=CASING, frame=CASING, rows=(.62,))
    h.on("right", d0 + 4.6, d0 + 5.5, .3, 2.35, "#5b4636", .07)
    h.window("back", t0 + w / 2, 1.15, 2.45, 1.0, casing=CASING, frame=CASING, rows=(.62,))
    h.chimney(t0 + w / 2, d0 + 5.0, "#8d6a52", .5)
    return h.params("front", door="#5b4636")


KNOWN = ("Between the wars a sawmill worker's cottage of the common plan: grey boards, a steep hipped roof of shingles with a short ridge, "
         "the short side to the street behind a picket fence; so on a photograph of the street by Judel Rotsztejn (Museum of the Augustow Land). "
         "Windows and the door are estimates after the cottages that kept them. Today: ")
BEFORE = {way: (cottage, f"Domek robotników tartaku, ul. Tartaczna {number}", KNOWN) for way, number in COTTAGES.items()}


O, KX, KY = (22.981364, 53.842906), 65660, 111132


def lonlat(x, y):
    return O[0] + x / KX, O[1] + y / KY


REACH = (-40.0, 520.0, 60.0)                  # along the street from the camera's start, and out to each side, metres


def corridor():
    """The wood about the street, as a ring of [lon, lat]: today's garden trees in it give way to the pines."""
    x0, y0, heading = AXIS
    ux, uy = math.sin(math.radians(heading)), math.cos(math.radians(heading))
    a, b, w = REACH
    return [list(lonlat(x0 + ux * s + uy * t, y0 + uy * s - ux * t)) for s, t in ((a, -w), (b, -w), (b, w), (a, w))]


def pines(taken):
    """Tall pines in the yards and along the fences, as on the photograph: no rows, one tree to about 55 m2, trunks bare to two thirds.
    `taken(lon, lat)` tells whether a point is inside or beside a house, on a road or kept free; returns [lon, lat, height, crown, form]."""
    x0, y0, heading = AXIS
    ux, uy = math.sin(math.radians(heading)), math.cos(math.radians(heading))
    pick, out = random.Random(1937), []
    a, b, w = REACH
    step = 7.4
    s = a
    while s < b:
        t = -w
        while t < w:
            ss, tt = s + pick.uniform(-3.2, 3.2), t + pick.uniform(-3.2, 3.2)
            t += step
            if abs(tt) < 4.6 or pick.random() < .12:                  # the road and its verges; a few gaps
                continue
            lon, lat = lonlat(x0 + ux * ss + uy * tt, y0 + uy * ss - ux * tt)
            if taken(lon, lat):
                continue
            out.append([round(lon, 6), round(lat, 6), round(pick.uniform(20, 28), 1), round(pick.uniform(4.0, 6.5), 1), "pine"])
        s += step
    return out


# The pine wood beside the street on the aerial photograph of 1944 (frame 150): close crowns from the street to the lake and over the second row
# of houses; only the sidings on the other side were open. Traced by eye, good to some 20 m; metres east and north of the basilica point.
WOOD44 = [[3469.7, 1293.7], [3285.6, 1262.7], [2923.4, 1183.2], [2868.6, 1174.2], [2581.4, 1359.4], [2560.9, 1432.0], [3290.4, 1648.0], [3347.7, 1502.2], [3432.6, 1412.9]]


def wood(taken, inside):
    """Pines over the whole wood of 1944 outside the street's own strip: one to about 70 m2, trunks 18-27 m.
    `taken(lon, lat)` as for pines(); `inside(x, y)` tells whether a point in metres is already in the street's strip."""
    from shapely.geometry import Point, Polygon
    area, pick, out = Polygon(WOOD44), random.Random(1944), []
    x0, y0, x1, y1 = area.bounds
    y = y0
    while y < y1:
        x = x0
        while x < x1:
            px, py = x + pick.uniform(-3.5, 3.5), y + pick.uniform(-3.5, 3.5)
            x += 8.4
            if not area.contains(Point(px, py)) or inside(px, py) or pick.random() < .08:
                continue
            lon, lat = lonlat(px, py)
            if not taken(lon, lat):
                out.append([round(lon, 6), round(lat, 6), round(pick.uniform(18, 27), 1), round(pick.uniform(4.0, 6.5), 1), "pine"])
        y += 8.4
    return out
