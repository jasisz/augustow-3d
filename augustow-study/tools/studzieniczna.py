"""Studzieniczna: the field altar, the well and the statue on the island, the presbytery and the houses by the road.

Plans come from OpenStreetMap, heights from the public height model (GUGiK), looks from Street View of August 2024 and visitors' photographs
of 2017-2023, which were looked at and not copied. Signs, banners and boards with names are left out on purpose.
"""
import importlib.util
from math import cos, pi, radians, sin

OSM = lambda kind, ref: dict(name="OpenStreetMap contributors", url=f"https://www.openstreetmap.org/{kind}/{ref}", license="ODbL 1.0", date="2026-12-19", status="Observed")  # noqa: E731
LOOKED = dict(name="Visitors' photographs on Google Maps, 2017-2023", url="https://www.google.com/maps/", license="Consulted as reference", date="2026-12-19", status="Observed")
HEIGHTS = dict(name="GUGiK, surface and ground height models", url="https://www.geoportal.gov.pl/", license="Open data", date="2026-12-19", status="Derived")
POST, BOARD, SHINGLE, STONE = "#b5602f", "#8a4a33", "#7d7767", "#9c948a"


class _Parts(list):
    """Solids in metres east and north of one point, heights above the ground there."""

    def drum(self, r0, r1, low, high, color, at=(0, 0), sides=8, turn=0):
        self.append(dict(shape="cylinder", radius_m=r0, top_radius_m=r1, from_m=low, to_m=high, color=color, sides=sides, turn_deg=turn, at_m=[round(v, 3) for v in at]))

    def box(self, at, size, low, high, color, turn=0):
        self.append(dict(shape="box", at_m=[round(v, 3) for v in at], size_m=list(size), from_m=round(low, 3), to_m=round(high, 3), color=color, turn_deg=turn))

    def ball(self, at, size, low, high, color):
        self.append(dict(shape="sphere", at_m=[round(v, 3) for v in at], size_m=list(size), from_m=low, to_m=high, color=color))

    def beam(self, a, b, w, h, color):
        self.append(dict(shape="beam", start=[round(v, 3) for v in a], end=[round(v, 3) for v in b], size_m=[w, h], color=color))


def _way(heading):
    """Unit vectors forward and to the right for a compass heading, as (east, north)."""
    a = radians(heading)
    return (sin(a), cos(a)), (cos(a), -sin(a))


import sys as _sys
_sys.path.insert(0, "tools")
import wskazane  # noqa: E402


def altar():
    P, corner = _Parts(), [radians(k) for k in (12, 56.5, 100.5, 146, 191, 235, 280, 325)]
    ring = lambda r, k: (r * cos(corner[k % 8]), r * sin(corner[k % 8]))  # noqa: E731
    turn = -10.5                                                     # an octagon with a corner 12 degrees north of east
    P.drum(5.35, 5.25, -.6, .92, STONE, turn=turn)
    tints = ("#b08a7c", "#8a8681", "#a9a294", "#97705f", "#bcb3a2", "#7d7a78")
    for k in range(8):                                                # field stones in the base
        (x0, y0), (x1, y1) = ring(5.33, k), ring(5.33, k + 1)
        for row in range(3):
            for s in range(7):
                a, b = (s + .12 + .4 * (row % 2)) / 7.6, (s + .88 + .4 * (row % 2)) / 7.6
                P.beam((x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, .16 + .28 * row), (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b, .16 + .28 * row + .03 * ((s + k) % 3 - 1)),
                       .12, .2 + .03 * ((s * 3 + k) % 3), tints[(s * 5 + row * 3 + k) % 6])
    P.drum(5.5, 5.5, .92, 1.1, "#7a3f2c", turn=turn)
    for k in range(8):                                                # posts with braces, and the wall plate
        x, y = ring(4.75, k)
        P.drum(.23, .22, 1.1, 3.95, POST, (x, y), 10)
        P.drum(.25, .25, 1.1, 1.3, "#3b302a", (x, y), 10)
        P.drum(.245, .245, 2.9, 3.0, "#3b302a", (x, y), 10)
        u, v = ring(4.75, k + 1)
        P.beam((x, y, 3.82), (u, v, 3.82), .24, .28, POST)
        for (a, b), (c, d) in (((x, y), (u, v)), ((u, v), (x, y))):
            P.beam((a, b, 3.0), (a + (c - a) * .24, b + (d - b) * .24, 3.75), .14, .16, POST)
        P.beam((x, y, 3.8), (0, 0, 4.7), .14, .2, "#c98a55")
    for r0, r1, y0, y1 in ((6.25, 6.2, 3.72, 3.86), (6.2, 5.95, 3.86, 4.35), (5.95, 5.45, 4.35, 5.0), (5.45, 4.7, 5.0, 5.7), (4.7, 3.75, 5.7, 6.35)):
        P.drum(r0, r1, y0, y1, SHINGLE, turn=turn)
    P.drum(3.7, 3.7, 6.3, 6.95, "#a8482f", turn=turn)
    for y in (6.5, 6.72):
        P.drum(3.74, 3.74, y, y + .03, "#6f2f22", turn=turn)
    for r0, r1, y0, y1 in ((4.15, 4.1, 6.82, 6.94), (4.1, 3.75, 6.94, 7.45), (3.75, 3.1, 7.45, 8.05), (3.1, 2.1, 8.05, 8.6), (2.1, .85, 8.6, 9.0)):
        P.drum(r0, r1, y0, y1, SHINGLE, turn=turn)
    P.drum(.82, .82, 8.95, 9.4, "#a8482f", turn=turn)
    P.drum(1.1, .5, 9.36, 9.8, SHINGLE, turn=turn)
    P.drum(.5, .06, 9.8, 10.3, SHINGLE, turn=turn)
    P.box((0, 0), (.06, .06), 10.25, 11.3, "#57524c")
    P.beam((-.28, .1, 10.95), (.28, -.1, 10.95), .05, .05, "#57524c")
    ahead, right = _way(213)                                          # two flights of open steps, the main one towards the meadow
    for s in (1, -1):
        for n in range(5):
            m = s * (5.15 + .32 * n)
            P.box((ahead[0] * m, ahead[1] * m), (2.6, .34), .86 - .2 * n, .94 - .2 * n, "#6a4433", -33)
        for q in (-1.2, 1.2):
            x, y = ahead[0] * s * 4.9 + right[0] * q, ahead[1] * s * 4.9 + right[1] * q
            P.beam((x, y, .85), (x + ahead[0] * s * 1.75, y + ahead[1] * s * 1.75, -.1), .1, .2, "#6a4433")
    P.box((-ahead[0] * .6, -ahead[1] * .6), (2.3, .9), 1.95, 2.07, "#5d4032", -33)                 # the altar table and its seats
    for q in (-.8, .8):
        P.box((-ahead[0] * .6 + right[0] * q, -ahead[1] * .6 + right[1] * q), (.3, .6), 1.1, 1.95, "#6f4a36", -33)
    for q in (-1.6, 0, 1.6):
        P.box((-ahead[0] * 2.7 + right[0] * q, -ahead[1] * 2.7 + right[1] * q), (.9, .5), 1.1, 1.55, "#5d4032", -33)
        P.box((-ahead[0] * 2.95 + right[0] * q, -ahead[1] * 2.95 + right[1] * q), (.9, .08), 1.55, 2.2, "#5d4032", -33)
    for row in range(5):                                              # plain benches on the meadow before it
        for q in (-5.6, 5.6):
            m = 14 + 2.6 * row
            x, y = ahead[0] * m + right[0] * q, ahead[1] * m + right[1] * q
            P.box((x, y), (5.2, .34), .4, .48, "#8a7a66", -33)
            for e in (-2.1, 2.1):
                P.box((x + right[0] * e, y + right[1] * e), (.16, .3), -.3, .4, "#75675a", -33)
    cx, cy = -13.0, 1.5                                               # the tall cross standing in a heap of field stones
    for k in range(26):
        r, a, s = 1.7 * ((k * 7) % 13) / 13, 2.4 * k, .55 + .12 * (k % 4)
        low = .75 - .4 * r
        P.ball((cx + r * cos(a), cy + r * sin(a)), (s, s), round(low - .55, 2), round(low, 2), tints[k % 6])
    P.box((cx, cy), (.26, .26), 0, 9.0, "#b97a3d", -33)
    P.beam((cx - right[0] * 1.4, cy - right[1] * 1.4, 7.5), (cx + right[0] * 1.4, cy + right[1] * 1.4, 7.5), .22, .24, "#b97a3d")
    return dict(target="building-osm-way-1354930485", recipe="stacked_shapes", name="Ołtarz polowy w Studzienicznej", params=dict(parts=P),
                evidence="An open timber rotunda for masses on the meadow: eight orange-brown posts on a base of field stones, a bell-shaped shingled roof in two tiers with a red boarded "
                         "strip between them, a small lantern and a cross. Plan from the OpenStreetMap footprint, an octagon 10.6 m across; the top follows the height model (9.4 m under "
                         "the lantern) and the rest is read off a photograph of 2017. The benches, the tall cross in its heap of stones, their number and exact spots are estimated.",
                sources=[OSM("way", 1354930485), HEIGHTS, LOOKED])


def well():
    P = _Parts()
    wood, dark, shingle = "#7a5038", "#5f3d2c", "#7b7060"
    spot = lambda r, k: (r * cos(pi / 3 * k + .2), r * sin(pi / 3 * k + .2))  # noqa: E731
    for k in range(6):
        (x, y), (u, v) = spot(1.95, k), spot(1.95, k + 1)
        P.box((x, y), (.17, .17), -.3, 2.45, dark, 11)
        P.beam((x, y, 2.35), (u, v, 2.35), .14, .2, wood)
        (a, b), (c, d) = spot(2.5, k), spot(2.5, k + 1)
        for s in range(7):                                             # the scalloped board under the eaves
            m, n = (s + .04) / 7, (s + .96) / 7
            P.beam((a + (c - a) * m, b + (d - b) * m, 2.3), (a + (c - a) * n, b + (d - b) * n, 2.3), .04, .16 + .05 * (s % 2), wood)
        if k != 4:                                                     # the side towards the path is open
            for s in range(11):
                q = (s + .5) / 11
                x0, y0 = x + (u - x) * q, y + (v - y) * q
                P.beam((x0, y0, -.2), (x0, y0, 1.02), .16, .035, ("#80553c", "#74492f", "#7a5038")[s % 3])
            P.beam((x, y, 1.05), (u, v, 1.05), .16, .07, dark)
    P.drum(2.65, 1.75, 2.36, 2.95, shingle, sides=6, turn=-11.5)
    P.drum(1.75, .75, 2.95, 3.7, shingle, sides=6, turn=-11.5)
    P.drum(.75, .05, 3.7, 4.35, shingle, sides=6, turn=-11.5)
    P.drum(.62, .6, -.2, .85, "#a39d92", sides=20)                     # the well ring with its wooden lid
    P.drum(.68, .68, .85, .93, wood, sides=20)
    bx, by = -5.2, 1.6                                                 # the notice board beside it, with no text
    ahead, right = _way(190)
    for q in (-1.25, 1.25):
        P.box((bx + right[0] * q, by + right[1] * q), (.15, .15), -.3, 2.15, dark, -10)
    P.box((bx, by), (2.35, .06), .75, 2.0, "#cfd6d8", -10)
    for s in (-1, 1):
        a, b = (bx + ahead[0] * .02, by + ahead[1] * .02), (bx + ahead[0] * s * .55, by + ahead[1] * s * .55)
        P.beam((a[0] - right[0] * 1.65, a[1] - right[1] * 1.65, 2.5), (a[0] + right[0] * 1.65, a[1] + right[1] * 1.65, 2.5), .16, .1, shingle)
        for n in range(4):
            q = (n + .5) / 4
            x, y, z = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q, 2.5 - .42 * q
            P.beam((x - right[0] * 1.65, y - right[1] * 1.65, z), (x + right[0] * 1.65, y + right[1] * 1.65, z), .2, .09, shingle)
    return dict(target="osm-node-5369171543-memorial-0", recipe="stacked_shapes", name="Studnia z cudowną wodą", params=dict(parts=P),
                evidence="The shelter over the well on the island: a six-sided brown timber arbour with a boarded parapet, a shingled tent roof and a scalloped board under the eaves; beside it a "
                         "roofed notice board, left blank. Place from OpenStreetMap, looks from a panorama of August 2021; the sizes are estimates.", sources=[OSM("node", 5369171543), LOOKED])


def statue():
    P = _Parts()
    bronze, light, granite = "#4b4a45", "#5f5d55", "#a3786c"
    ahead, right = _way(155)                                           # the figure looks from the lake to the chapel path
    at = lambda f, r, h: (ahead[0] * f + right[0] * r, ahead[1] * f + right[1] * r, h)  # noqa: E731
    turn = 180 - 155
    P.box(at(.7, 0, 0)[:2], (1.3, 2.7), -.6, .42, granite, turn)
    P.box((0, 0), (1.15, 1.1), .42, .52, granite, turn)
    P.drum(.47, .4, .5, 1.1, bronze, sides=14)
    P.drum(.4, .37, 1.1, 1.85, bronze, sides=14)
    P.drum(.58, .42, 1.35, 1.8, light, sides=14)                       # the short cape over the shoulders
    P.drum(.42, .16, 1.8, 2.12, light, sides=14)
    P.drum(.1, .1, 2.08, 2.2, bronze, sides=10)
    P.ball(at(.04, 0, 0)[:2], (.3, .3), 2.14, 2.52, bronze)
    P.drum(.135, .1, 2.44, 2.53, light, at(-.03, 0, 0)[:2], 12)
    P.beam(at(.1, -.46, 1.5), at(.42, -.38, 1.28), .15, .15, bronze)   # the right hand on the stick, the left holding the beads
    P.beam(at(.46, -.38, .5), at(.46, -.38, 1.34), .04, .04, "#8a6f3c")
    P.beam(at(.1, .44, 1.5), at(.42, .16, 1.42), .15, .15, bronze)
    P.beam(at(.45, .14, .85), at(.45, .14, 1.4), .02, .02, light)
    for k in range(5):
        P.beam(at(.43 - .03 * (k % 2), -.28 + .14 * k, .52), at(.38, -.2 + .1 * k, 1.3), .035, .03, light)
    for r in (-2.2, 2.2):                                              # flower baskets on two thin posts
        P.beam(at(0, r, -.2), at(0, r, 2.6), .06, .06, "#2c2d2c")
        P.beam(at(0, r, 2.55), at(0, r * .8, 2.65), .03, .03, "#2c2d2c")
        P.beam(at(0, r * .8, 2.0), at(0, r * .8, 2.62), .012, .012, "#2c2d2c")
        P.drum(.13, .18, 1.75, 1.95, "#b5643f", at(0, r * .8, 0)[:2], 10)
        P.ball(at(0, r * .8, 0)[:2], (.5, .5), 1.88, 2.2, "#c2478a")
    for k in range(7):
        P.ball(at(1.3 + .25 * (k % 3), -.75 + .25 * k, 0)[:2], (.3, .3), .35, .62, ("#d8483f", "#f0ece2", "#d66a9a")[k % 3])
    for n in range(3):                                                 # the bench beside the pad
        P.beam(at(1.2 - .05, 3.1 + .13 * n, .46), at(3.2, 3.1 + .13 * n, .46), .11, .04, "#6f5a48")
    for n in range(2):
        P.beam(at(1.2, 3.5, .66 + .2 * n), at(3.2, 3.5, .66 + .2 * n), .04, .12, "#6f5a48")
    for f in (1.4, 3.0):
        P.beam(at(f, 3.5, 0), at(f, 3.5, .95), .05, .05, "#2c2d2c")
        P.beam(at(f, 3.1, 0), at(f, 3.1, .46), .05, .05, "#2c2d2c")
    return dict(target="osm-node-3867385463-memorial-0", recipe="stacked_shapes", name="Pomnik św. Jana Pawła II w Studzienicznej", params=dict(parts=P),
                evidence="The bronze figure in a cape, leaning on a stick, on a granite slab at the edge of the reeds, between two posts with flower baskets and beside a bench. Place from "
                         "OpenStreetMap, looks from visitors' photographs of 2020 and 2021; a simplified silhouette, the sizes and the exact direction are estimates and the inscription is left out.",
                sources=[OSM("node", 3867385463), LOOKED])


WELL = (23.097082, 53.8600617)


def old_well(ghost):
    """The well as it stood between the wars: four posts under an open frame of rafters, and a statue of stone beside it."""
    P = _Parts()
    beam, post, ring, stone = "#b08d62", "#a5835a", "#8d8980", "#a39d92"
    for x in (-1.3, 1.3):
        for y in (-1.3, 1.3):
            P.box((x, y), (.2, .2), -.3, 2.75, post, 0)
            P.beam((x * 1.12, y * 1.12, 2.8), (0, 0, 4.3), .16, .16, beam)
    for s in (-1.3, 1.3):
        P.beam((-1.55, s, 2.8), (1.55, s, 2.8), .18, .2, beam)
        P.beam((s, -1.55, 2.8), (s, 1.55, 2.8), .18, .2, beam)
    P.box((0, 0), (.12, .12), 4.15, 5.0, post, 0)
    P.beam((-.25, 0, 4.8), (.25, 0, 4.8), .06, .06, post)
    P.drum(.52, .5, -.2, .95, ring, sides=20)
    P.drum(.42, .42, .9, .96, "#2e3234", sides=20)
    at = (2.9, 1.1)                                                    # the statue on its tapering pedestal
    P.box(at, (1.2, 1.2), -.3, .18, stone, 0)
    P.drum(.52, .42, .18, 1.35, stone, at, 4)
    P.drum(.42, .34, 1.35, 2.2, stone, at, 4)
    P.drum(.26, .2, 2.2, 3.1, "#8a857b", at, 12)
    P.drum(.24, .1, 3.1, 3.5, "#8a857b", at, 12)
    P.ball(at, (.24, .24), 3.45, 3.75, "#8a857b")
    g = ghost(708, "Studzienka w Studzienicznej", WELL, (0, -1), 4, 4, {}, "")
    g["entry"].update(recipe="stacked_shapes", params=dict(parts=P),
                      evidence="From one photograph of the years between the wars (National Digital Archive; looked at, not copied): four squared posts, an open frame of rafters without any roofing, a concrete ring, "
                               "and beside it a statue on a tapering stone pedestal. The place is that of today's well; the sizes and the colours are estimates.")
    g["entry"].pop("anchors")
    return [g]


def monuments():
    return [altar(), well(), statue()]


def houses(h, today):
    spots = {
        "9": (440044861, 23.09290, 53.85975), "10": (384184542, 23.0929564, 53.8598456), "WC": (1104997368, 23.0935, 53.85919), "8a": (440044865, 23.09225, 53.8600),
        "12": (243388931, 23.09605, 53.8580), "14": (538998441, 23.0964, 53.8582), "16": (243388938, 23.0969, 53.8583), "4D": (243388926, 23.0961, 53.8582),
    }
    kit = today._row_kit(h, "ul. Studzieniczna", spots, {})
    (_School, E, add, pane, leaf, stack, lean, slope, skylight, flight, many, balcony, stairs, tilt, white, brown, red_brick, steel, black, door_wood, cube, log, low_age, late, new, shell, wing, wins, rest,
     attic, creeper, panels, slots, terrace, put, unseen, dom) = kit
    gablet, brace, slab = today._gablet, today._brace, today._slab

    def pickets(o, a, b, d, high, color, step=.19, foot=-.35):
        for k in range(int((b - a) / step)):
            o.block(a + step * k, a + step * k + step * .62, d, d + .03, foot, high - .05 * (k % 2), color)
        for y in (.35, high - .35):
            o.block(a, b, d + .03, d + .07, y, y + .08, color)

    def piers(o, a, b, d, high, color, n, size=.4, top=None):
        for k in range(n + 1):
            t = a + (b - a) * k / n
            o.block(t - size / 2, t + size / 2, d - size / 2, d + size / 2, -.5, high, color, top or color)
            o.block(t - size / 2 - .05, t + size / 2 + .05, d - size / 2 - .05, d + size / 2 + .05, high, high + .08, top or color, top or color)

    def bars(o, a, b, d, low, high, color="#2c2f2e", step=.17):
        for k in range(int((b - a) / step)):
            o.block(a + step * k, a + step * k + .025, d, d + .025, low, high, color)
        for y in (low + .12, high - .12):
            o.block(a, b, d - .01, d + .035, y, y + .04, color)

    def shuttered(o, side, line, at, width, low, high, leafy, frame, panes=2):
        pane(o, side, line, at - width / 2, at + width / 2, low, high, frame, panes=panes)
        for s in (-1, 1):
            a, b = sorted((at + s * (width / 2 + .08), at + s * (width / 2 + .48)))
            o.box(side, line, a, b, 0, .07, low - .05, high + .05, leafy)
            for k in range(6):
                y = low + (high - low) * (k + .5) / 6
                o.box(side, line, a + .06, b - .06, .07, .085, y, y + .05, "#24483a")

    # --- 9: the old organist's house, rebuilt from 2024 as the parish house
    o, wood, sheet = wskazane.organist_today(h, kit, dict(gablet=gablet))
    put(o, "9", "Dom parafialny (dawna organistówka) w Studzienicznej", wood, sheet, "#a29a8e", "the old organist's house rebuilt as the parish house: timber walls, a high roof with clipped gables, a wide dormer over the middle and two gabled porches.",
        "the road side and both ends in August 2024, still under scaffolding: the finish and the colour of the roof are estimates.", "rebuilt from 2024 on an older timber house.")

    # --- 16: the timber villa under shingles, with eyebrow windows
    o = _School(h)
    wall, shingle, green, pale = "#96594c", "#7f7467", "#2f5f4a", "#f0eee6"
    shell(o, 3.2, 16.9, 0, 12.5, 4.3, 11.0, wall, shingle, "gable", plinth=1.0, over=.7, skin="timber", verge_m=.7)
    main = o.size
    o.body(16.9, 26.1, .4, 12.5, 3.7, plinth_m=1.0, color=wall, pattern="timber")
    o.roof("gable", "parallel", (16.9, 26.1, .4, 12.5), 3.8, 9.3, .6, color=shingle, gable=wall, pattern="timber", verge_m=[0, .6])
    for t0, t1, y in ((3.15, 16.95, 1.0), (16.9, 26.15, .95)):          # field stone at the foot of the walls
        o.box("front", 0 if t0 < 10 else .4, t0, t1, 0, .06, -.4, y, "#9b8f84", pattern=None)
    for k in range(34):
        t = 3.3 + .4 * k
        o.box("front", 0, t, t + .33, .06, .09, .1 + .42 * (k % 2), .45 + .42 * (k % 2), ("#b0998a", "#87807a", "#a38170", "#b8ad9f")[k % 4])
    gablet(o, 8.0, 12.2, .1, 5.5, 4.3, 7.0, 9.35, wall, shingle, .55, pattern="timber")               # the middle dormer with its balcony
    leaf(o, "front", .1, 9.3, 1.6, 4.75, 6.75, "#4a555b", pale)
    o.box("front", .1, 10.07, 10.13, .05, .14, 4.8, 6.7, pale)
    balcony(o, "front", 0, 8.1, 12.1, 1.05, 4.5, "#5f2f24", "#6a3a2c", .95, .2)
    for t in (8.4, 11.8):
        brace(o, "front", -.5, t - .06, t + .06, 3.7, 3.7, "#6a3a2c", .7, .1)
    s = 6.7 / 6.25
    for t in (5.7, 14.5):                                              # eyebrow windows in the main slope
        for n in range(9):
            q = -1 + 2 * (n + .5) / 9
            y = 5.75 + .95 * cos(q * pi / 2) ** .8
            o.block(t + 1.35 * (q - .13), t + 1.35 * (q + .13), .95, 3.0, 5.1, y, shingle, shingle)
        today._arched(o, "front", .95, t - .72, t + .72, 5.5, 6.45, pale, "#4a555b", .6, bars=3)
    for t, w in ((5.4, 1.1), (10.1, 1.9)):
        shuttered(o, "front", 0, t, w, 1.55, 2.95, green, pale, 4 if w > 1.5 else 2)
    many(o, "front", 0, [14.6], 1.0, [1.6], 1.3, pale)
    many(o, "left", 3.2, [3.2, 9.2], 1.2, [1.6], 1.3, pale)
    many(o, "left", 3.2, [4.8, 7.6], 1.0, [5.2], 1.3, green)
    many(o, "left", 3.2, [6.2], .9, [8.0], 1.0, green)
    gablet(o, 18.0, 21.6, -2.4, 4.5, 2.95, 3.2, 5.3, wall, shingle, .5, pattern="timber")               # the porch on posts
    for t in (18.2, 21.4):
        o.block(t - .14, t + .14, -2.25, -1.97, -.4, 3.0, "#6a3a2c")
    o.block(18.0, 21.6, -2.4, .4, -.5, .35, "#9b8f84", "#a89f94")
    leaf(o, "front", .4, 19.3, 1.1, .35, 2.6, "#5a3526", pale)
    for a in (22.4, 24.35):                                            # garage gates
        o.box("front", .4, a, a + 1.6, .02, .1, -.1, 2.2, "#a8673a")
        for k in range(4):
            o.box("front", .4, a, a + 1.6, .1, .115, .3 + .5 * k, .33 + .5 * k, "#7a4527")
    gablet(o, 22.4, 25.4, .8, 5.5, 3.8, 5.9, 7.6, wall, shingle, .45, pattern="timber")
    pane(o, "front", .8, 23.2, 24.6, 4.6, 5.8, green)
    many(o, "right", 26.1, [5.0, 8.4], 1.1, [4.3], 1.5, green)
    many(o, "right", 26.1, [3.4, 9.4], 1.2, [1.4], 1.1, green)
    o.box("right", 26.1, .4, 12.5, 0, .07, -.4, 2.6, "#9b8f84")
    for k in range(60):
        d = .5 + .4 * (k % 30)
        o.box("right", 26.1, d, d + .32, .07, .1, .2 + 1.1 * (k // 30) + .3 * (k % 3), .48 + 1.1 * (k // 30) + .3 * (k % 3), ("#b0998a", "#87807a", "#a38170", "#b8ad9f")[k % 4])
    many(o, "back", 12.5, [6, 10, 14, 19.5, 23.5], 1.3, [1.4], 1.4, pale)
    stack(o, 5.6, 5.6, 9.6, 12.0, (.9, .7), "#8a4a38")
    edge, granite = -8.6, "#a58f80"                                    # the stone fence with iron panels and a hedge behind it
    o.block(-1.5, 27.0, edge - .2, edge + .2, -.5, .62, "#a08d80", "#b5a698")
    piers(o, -1.5, 27.0, edge, 1.75, granite, 9, .52, "#c2b3a4")
    bars(o, -1.2, 26.8, edge, .65, 1.55, "#33423a", .2)
    for k in range(22):
        o.block(-1.0 + 1.25 * k, .4 + 1.25 * k, edge + .5, edge + 1.6, -.3, 1.75 + .2 * (k % 3), ("#6f8a48", "#7f9a52", "#64803f")[k % 3])
        o.j.blocks[-1]["shape"] = "bush"
    o.size = main
    put(o, "16", "Drewniana willa pod gontem", wall, shingle, "#9b8f84", "a brown-red timber villa on a stone foot under steep shingled roofs, with two eyebrow windows, a gabled dormer with a balcony, green shutters, "
        "a porch on posts and a garage wing with stone side walls.", "the front and both ends slantwise.", new, " The right wing is 9.2 m wide and 9.3 m high.")

    # --- 14: clinker brick with two dormers and a deep porch
    o = _School(h)
    brick, tile, amber = "#bd957a", "#5f6064", "#bd8c58"
    shell(o, 0, 13.6, 0, 9.3, 4.3, 9.4, brick, tile, "gable", plinth=.6, over=.6, skin="brick", verge_m=.6)
    for a in (1.7, 10.2):
        gablet(o, a, a + 2.4, .9, 4.5, 4.6, 6.1, 7.3, amber, tile, .4)
        pane(o, "front", .9, a + .45, a + 1.95, 5.1, 6.15, brown)
    o.roof("gable", "perpendicular", (6.1, 10.9, -2.3, 4.4), 3.3, 6.0, .55, color=tile, gable=brick, pattern="brick", verge_m=[.5, 0])
    for t in (6.5, 10.5):
        o.block(t - .3, t + .3, -2.2, -1.6, -.4, 3.35, brick, brick)
        o.j.blocks[-1]["pattern"] = "brick"
    o.block(6.1, 10.9, -2.2, 0, 3.05, 3.4, brown, brown)
    o.block(6.1, 10.9, -2.4, 0, -.5, .45, "#8a5f48", "#9a6f55")
    for n in range(3):
        o.block(7.0, 10.0, -2.7 - .3 * n, -2.4, -.5, .34 - .12 * n, "#8a5f48", "#9a6f55")
    leaf(o, "front", 0, 7.6, 1.7, .45, 2.75, "#3d3230", brown)
    pane(o, "front", 0, 3.1, 4.9, 1.25, 2.75, brown)
    pane(o, "front", 0, 11.4, 12.5, 1.25, 2.75, brown)
    many(o, "left", 0, [4.65], .8, [6.4], .9, brown)
    many(o, "right", 13.6, [3.2, 6.1], .8, [5.0], .5, brown)
    many(o, "right", 13.6, [2.6, 6.8], 1.2, [1.3], 1.4, brown)
    many(o, "back", 9.3, [2.6, 6.8, 11], 1.4, [1.3], 1.5, brown)
    stack(o, 10.6, 5.2, 8.2, 10.4, (.8, .6), "#4f4b49")
    o.block(-1.2, 15.0, -8.15, -7.85, -.5, .55, "#7a4a40", "#8a5a4c")
    piers(o, -1.2, 15.0, -8.0, 1.6, "#50555a", 8, .14)
    bars(o, -1.1, 14.9, -8.0, .6, 1.5, "#50555a", .16)
    for k in range(7):                                                # the row of small clipped spruces before the fence
        t = .2 + 2.1 * k
        o.block(t - .6, t + .6, -9.4, -8.3, -.3, 1.7 + .15 * (k % 2), "#6b7c3f")
        o.j.blocks[-1]["shape"] = "cone"
    put(o, "14", "Dom z klinkieru", brick, tile, "#8a5f48", "a house of orange clinker brick under a dark grey tiled gable roof, with two small dormers cased in golden timber and a deep porch on brick piers.",
        "the front and the right gable.", new)

    # --- 12: the white boarded house with a glazed porch and a terrace over it
    o = _School(h)
    cover, boards = "#a96c60", "#f0efe9"
    shell(o, 0, 12.1, 0, 7.2, 3.3, 7.1, boards, cover, "half_hip", plinth=.5, over=.4, skin="timber")
    o.body(1.9, 6.5, -2.2, .1, 3.1, plinth_m=.5, color=boards, pattern="timber")
    o.block(1.7, 6.7, -2.4, 0, 3.05, 3.25, "#8a4a3c", "#a39d92")
    gablet(o, 2.3, 6.1, -.05, 4.2, 3.2, 5.6, 6.95, boards, cover, .35, pattern="timber")
    pane(o, "front", -.05, 3.0, 5.4, 3.5, 5.5, "#5a3328", panes=3)
    o.rail("front", -2.2, 1.9, 6.5, .02, 3.25, "#5a3d30", 1.0, 2.0)
    for y in (3.55, 3.85, 4.15):
        o.block(1.85, 6.55, -2.28, -2.2, y, y + .12, "#5a3d30")
        for t in (1.85, 6.47):
            o.block(t, t + .08, -2.25, -.1, y, y + .12, "#5a3d30")
    pane(o, "front", -2.2, 2.15, 3.55, 1.0, 2.6, "#5a3328")
    leaf(o, "front", -2.2, 3.85, 1.25, .3, 2.65, "#6f4534", "#5a3328")
    for a in (3.95, 4.55):
        pane(o, "front", -2.25, a, a + .45, 1.2, 2.45, "#6f4534", panes=1)
    pane(o, "front", -2.2, 5.3, 6.3, 1.0, 2.6, "#5a3328")
    many(o, "front", 0, [1.0], .9, [1.2], 1.4, "#5a3328")
    many(o, "front", 0, [8.1, 10.6], 1.3, [1.2], 1.4, "#5a3328")
    many(o, "left", 0, [2.0, 5.2], 1.1, [1.2], 1.4, "#5a3328")
    many(o, "right", 12.1, [2.0, 5.2], 1.1, [1.2], 1.4, "#5a3328")
    many(o, "back", 7.2, [2.5, 6, 9.6], 1.2, [1.2], 1.4, "#5a3328")
    stack(o, 6.8, 3.6, 6.2, 8.0, (.7, .6), "#8a4a3c")
    pickets(o, -4.0, 13.5, -5.2, 1.35, "#6f4434")
    put(o, "12", "Biały dom z werandą", boards, cover, "#b5b0a6", "a white boarded house under a red sheet roof with clipped gables, with a boxed glazed porch, a terrace with a plank rail on top of it and a gabled room behind.",
        "the front.", low_age)

    # --- 4D: the brown boarded house
    o = _School(h)
    bark, dull = "#856254", "#6f625a"
    shell(o, 0, 12, 0, 9.6, 4.2, 9.5, bark, dull, "gable", plinth=.6, over=.55, skin="timber", verge_m=.55)
    gablet(o, 4.0, 8.2, -2.1, 4.0, 3.0, 3.3, 5.7, bark, dull, .5, pattern="timber")
    for t in (4.2, 8.0):
        o.block(t - .12, t + .12, -2.0, -1.76, -.4, 3.1, "#8a5a44")
    o.block(4.0, 8.2, -2.1, 0, -.5, .55, "#9a8f86", "#a89d92")
    for n in range(3):
        o.block(6.2, 8.0, -2.4 - .3 * n, -2.1, -.5, .42 - .14 * n, "#9a8f86", "#a89d92")
    o.rail("front", -2.1, 4.2, 6.1, .02, .55, "#3a3230", .9, .16)
    leaf(o, "front", 0, 6.5, 1.0, .55, 2.75, "#5a3526", brown)
    pane(o, "front", 0, 4.7, 5.7, 1.4, 2.7, brown)
    pane(o, "front", 0, 1.5, 3.1, 1.3, 2.75, brown)
    pane(o, "front", 0, 9.5, 10.8, 1.3, 2.75, brown)
    many(o, "left", 0, [2.4, 4.6], .9, [1.3], 1.5, brown)
    many(o, "left", 0, [4.8], 1.0, [5.2], 1.2, brown)
    many(o, "right", 12, [3.0, 6.6], 1.0, [1.3, 5.0], 1.2, brown)
    many(o, "back", 9.6, [2.5, 6, 9.5], 1.3, [1.3], 1.5, brown)
    stack(o, 4.6, 5.0, 8.4, 10.5, (1.4, .6), "#5f4a42")
    piers(o, -2.6, 15.0, -6.9, 1.5, "#2c2f2e", 8, .1)
    o.block(-2.6, 15.0, -7.05, -6.75, -.5, .35, "#9a5646", "#a86a58")
    bars(o, -2.6, 15.0, -6.9, .4, 1.4)
    put(o, "4D", "Brązowy dom z ganeczkiem", bark, dull, "#9a8f86", "a brown boarded house under a steep tiled gable roof with a gabled porch on posts and a broad chimney.", "the front and the left gable slantwise.", new)

    # --- 8a: the ochre house by the bend
    o = _School(h)
    ochre, umber = "#c99f69", "#75594f"
    shell(o, 0, 12.2, 2.1, 9.4, 3.5, 6.4, ochre, umber, "half_hip", plinth=.45, over=.5, skin="timber")
    o.body(4.7, 9.0, .1, 2.2, 2.6, plinth_m=.45, color=ochre, pattern="timber")
    slope(o, 4.5, 9.2, -.15, 2.2, 2.75, 3.65, ochre, umber, floor=2.6)
    for k in range(4):
        pane(o, "front", .1, 4.85 + .72 * k, 5.5 + .72 * k, 1.0, 2.4, white, panes=1)
    leaf(o, "front", .1, 7.85, .95, .35, 2.45, "#8a5a38", white)
    for a in (1.0, 2.9, 10.0):
        pane(o, "front", 2.1, a, a + 1.15, 1.1, 2.5, white)
    many(o, "left", 0, [4.2, 7.3], 1.05, [1.1], 1.4, white)
    many(o, "left", 0, [5.75], 1.0, [3.9], 1.0, white)
    many(o, "right", 12.2, [4.2, 7.3], 1.05, [1.1], 1.4, white)
    many(o, "back", 9.4, [2.6, 6.1, 9.6], 1.1, [1.1], 1.4, white)
    today_sky = (3.4, 8.9)
    for t in today_sky:                                               # roof windows
        for grow, lift, color in ((0, .14, "#3f4448"), (.07, .18, "#6a7c86")):
            o.block(t - .4 + grow, t + .4 - grow, 3.3 + grow, 4.4 - grow, 4.3, 5.5, color)
            p = 2.9 / 3.65
            lo, hi = 3.5 + p * 1.2, 3.5 + p * 2.3
            o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[t - .4 + grow, t + .4 - grow, lo - .1, lo + lift], [t - .4 + grow, t + .4 - grow, hi - .1, hi + lift]], caps=[True, True])
    stack(o, 6.4, 5.9, 5.8, 7.2, (.8, .6), "#7a4a3c")
    pickets(o, -3.5, 14.5, -4.0, 1.25, "#7a4a36")
    piers(o, -3.5, 14.5, -4.0, 1.4, "#d1b37c", 7, .4, "#b5956a")
    put(o, "8a", "Dom w kolorze ochry", ochre, umber, "#a89d92", "a single-storey house boarded in ochre under a brown tiled roof with clipped gables and two roof windows, a glazed porch in the middle, a picket fence between yellow brick piers.",
        "the front and the left end.", low_age)

    # --- the presbytery
    o = _School(h)
    cream, clinker, tiles = "#eee6cc", "#70503f", "#756a62"
    shell(o, 0, 21.3, 1.8, 11.9, 4.7, 9.8, cream, tiles, "half_hip", plinth=.75, over=.6)
    size = o.size
    o.body(4.0, 9.4, -.1, 1.9, .9, plinth_m=.75, color=cream)
    for t in (4.3, 9.1):
        o.block(t - .35, t + .35, -.1, .6, .6, 3.5, cream, cream)
    o.block(4.0, 9.4, -.1, 3.2, 3.5, 6.2, clinker, clinker)            # the boxed room over the entrance, its gable and the slanting group of windows
    o.roof("gable", "perpendicular", (4.0, 9.4, -.1, 7.0), 6.1, 8.5, .35, color=tiles, gable=clinker, verge_m=[.35, 0])
    for k in range(5):
        a = 5.0 + .7 * k
        top = 6.0 + (.28 * min(k, 4 - k) * 2)
        pane(o, "front", -.1, a, a + .6, 4.5, top, "#4a332b", panes=1)
    o.box("front", 1.8, 4.6, 8.8, 0, .05, .9, 3.4, "#c9bfa6")
    leaf(o, "front", 1.8, 5.7, 2.0, .9, 3.1, "#4f3a30", "#3a2c26")
    for n in range(4):
        o.block(5.2, 8.2, -.5 - .32 * n, -.1, -.5, .72 - .2 * n, "#8f8a83", "#a5a098")
    o.rail("front", -.4, 5.1, 5.2, .02, .75, "#4a4e52", .9, .1)
    o.rail("front", -.4, 8.2, 8.3, .02, .75, "#4a4e52", .9, .1)
    o.box("front", 1.8, 12.0, 18.2, 0, .06, .2, 4.1, clinker, pattern="brick")
    for a in (10.2, 12.8, 14.9, 16.8):
        pane(o, "front", 1.86 - .06, a, a + 1.0, 1.6, 3.1, "#4a332b", out=.1)
    for a in (1.0, 2.5):
        pane(o, "front", 1.8, a, a + 1.0, 1.6, 3.1, "#4a332b")
    for a in (13.0, 16.2):
        o.box("front", 1.8, a, a + .9, .05, .09, .15, .5, "#4a555b")
    for side, line in (("right", 21.3), ("left", 0)):
        o.box(side, line, 5.0, 8.7, 0, .06, 4.2, 7.2, clinker)
        many(o, side, line, [5.9, 7.8], .95, [5.2], 1.5, "#4a332b", out=.1)
        many(o, side, line, [3.6, 10.0], 1.0, [1.6], 1.5, "#4a332b")
    o.roof("gable", "parallel", (21.3, 23.3, 6.2, 9.4), 3.5, 4.5, .3, color=tiles, gable="#6a4232", verge_m=[0, .3])   # the small roof over the side door
    for d in (6.4, 9.2):
        o.block(23.0, 23.15, d - .07, d + .07, -.4, 3.5, "#6a4232")
    leaf(o, "right", 21.3, 7.3, 1.0, .7, 2.8, "#6a4232", "#4a332b")
    many(o, "back", 11.9, [2, 5, 8, 11, 14, 17, 19.6], 1.1, [1.6], 1.5, "#4a332b")
    stack(o, 6.6, 7.2, 8.4, 10.6, (.8, .7), "#4f3a32")
    stack(o, 14.6, 6.9, 9.0, 10.9, (1.3, .7), "#4f3a32")
    o.size = size
    put(o, "10", "Plebania w Studzienicznej", cream, tiles, "#8f8a83", "the presbytery: cream plaster with panels of dark brown clinker under a large tiled roof with clipped gables, a boxed gabled room with a raking group of windows over "
        "the recessed entrance, a small timber roof over the side door.", "the street side and the north-west end, partly behind spruces.", "1995 to 2015 by its shape and finish; the 19th-century presbytery of the register burned down (local knowledge, told to this project).")

    # --- the toilets at the car park
    o = _School(h)
    red, sheet = "#a87565", "#66534b"
    o.body(0, 10.3, 2.0, 6.2, 3.1, plinth_m=.3, color=red, pattern="brick")
    o.body(6.3, 10.3, .1, 2.1, 3.1, plinth_m=.3, color=red, pattern="brick")
    o.main, o.size = (0, 10.3, 0, 6.2), "10.3 x 6.2 m, eaves 3.3 m, hipped roof to 5.9 m."
    o.roof("hip", "parallel", (0, 10.3, 0, 6.2), 3.3, 5.9, .5, color=sheet)
    o.block(0, 6.4, 0, 2.1, -.4, .15, "#a39d92", "#b0aaa0")
    o.block(0, 6.4, 0, .2, 3.0, 3.35, "#5a3a2c")
    for t in (.2, 2.2, 4.2, 6.1):
        o.block(t - .09, t + .09, .05, .23, .1, 3.1, "#5a3a2c")
    for a in (.9, 4.2):
        leaf(o, "front", 2.0, a, .95, .15, 2.3, "#5a3a2c", "#e5e2da")
    pane(o, "front", 2.0, 2.5, 3.5, 1.7, 2.4, white)
    pane(o, "front", .1, 7.6, 9.0, 1.7, 2.4, white)
    many(o, "right", 10.3, [3.2], 1.0, [1.8], .6, white)
    put(o, "WC", "Toalety przy parkingu", red, sheet, "#a39d92", "a low red building under a brown hipped roof with an open passage on timber posts.", "the side towards the road.", new)
    for e in E:
        e["name"] = e["name"].replace("ul. Studzieniczna WC, Augustów", "ul. Studzieniczna").replace("Studzieniczna WC", "Studzieniczna")
    return E


def entries(h):
    spec = importlib.util.spec_from_file_location("today_kit", "tools/today.py")
    today = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(today)
    return houses(h, today)
