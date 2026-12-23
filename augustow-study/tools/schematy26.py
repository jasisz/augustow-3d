"""Buildings that took their look from the generic recipe, read off Street View (round twenty-six): the new houses of Glinki and Zakole, Myśliwska,
Wspólna, Derak and Pensjonatowa. Every building was looked at and carries its own colours, openings, roof, yard and fence, on each side that a
street shows. The plans from the map, the eaves, ridges and slopes from the GUGiK surface model; places along the walls were read off the
panoramas, with the camera fitted to the mapped corners. Walls that were not seen are guessed and say so."""
from math import cos, pi, sin

from market import dates as _dates
from schematy8 import WHITE, slab
from schematy11 import on
from schematy12 import colors, sheet, unlined, wedge
from schematy13 import face
from schematy15 import MONTHS, body, fins, flight, flip, pitch, rubble, streets
from schematy16 import dish, lane, pots, side, spruce, thujas
from schematy17 import clump, tree
from schematy18 import grid, hedge, leaves, left, saddle
from schematy19 import flank, gablet, solar, steps
from schematy20 import basketrail, clipend, cypress, hipblocks, seams, settle, villa
from schematy21 import jerkin, net, tiled
from schematy23 import clear, gabled, joints
from schematy24 import blockwork, grained, hedge_in, leaf, lid, lit, ring, trellis, wall
from schematy25 import foot, houses

DATES = {
}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def stack(t, d, y0, y1, color, w=.6, deep=.5, cap="#4a4c4e", **more):
    """A chimney with a flat cover."""
    return [slab(t - w / 2, t + w / 2, d - deep / 2, d + deep / 2, y0, y1, color, **more), slab(t - w / 2 - .07, t + w / 2 + .07, d - deep / 2 - .07, d + deep / 2 + .07, y1, y1 + .1, cap)]


def skylight(t, d, foot_, top_, color="#9fb0ba", w=.78):
    """A roof window at (t, d) on the slope that rises away from the street from `foot_` to `top_`, both given as (d, height)."""
    k = (top_[1] - foot_[1]) / (top_[0] - foot_[0])
    return tiled(t, t, d, foot_[1] + k * (d - foot_[0]), d + 1.0, foot_[1] + k * (d + 1.0 - foot_[0]), 1, color, w)


def bows(p0, p1, color, *, gap=2.4, low=.3, high=1.35, rise=.35, two=True):
    """The curved rails of a wrought fence: over every field one bow, or with it two that cross, from post to post."""
    line, long = (p0, p1), ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    n, out = max(1, round(long / gap)), []
    for k in range(n):
        a, w = long * k / n, long / n
        curves = [lambda x: high + rise * sin(pi * x)] + ([lambda x: low + (high - low) * sin(pi * x / 2), lambda x: low + (high - low) * sin(pi * (1 - x) / 2)] if two else [])
        for j, f in enumerate(curves):
            pts = [(x / 7, f(x / 7)) for x in range(8)]
            out += [face(line, ring([(a + w * u, v), (a + w * p, q), (a + w * p, q + .05), (a + w * u, v + .05)]), color, out=.03 + .012 * j, near=-.01) for (u, v), (p, q) in zip(pts, pts[1:])]
    return out


def crossrail(line, s0, s1, y, high, color, n):
    """A timber balustrade of `n` fields, each crossed by two boards."""
    g = (s1 - s0) / n
    out = [on(line, s0, s1, v, v + .09, color, out=.045, near=-.045) for v in (y + .06, y + high - .09)] + [on(line, s0 + g * k - .05, s0 + g * k + .05, y, y + high, color, out=.05, near=-.05) for k in range(n + 1)]
    for k in range(n):
        a, z, lo, hi = s0 + g * k + .05, s0 + g * (k + 1) - .05, y + .15, y + high - .09
        out += [face(line, [(a, lo), (a + .1, lo), (z, hi), (z - .1, hi)], color, out=.03, near=0), face(line, [(z - .1, lo), (z, lo), (a + .1, hi), (a, hi)], color, out=.015, near=-.015)]
    return out


def gate_panel(line, s0, s1, high, color, groove, n=4):
    """A sectional garage door with its level joints."""
    return [on(line, s0, s1, .05, high, color, out=.05)] + joints(line, s0 + .05, s1 - .05, [.05 + (high - .05) * k / (n + 1) for k in range(1, n + 1)], groove, out=.066)


def entries(h):
    out = []
    street = streets(out, DATES)
    glinki_south(street)
    glinki_north(street)
    mysliwska(street)
    wspolna(street)
    derak(street)
    bobrowa(street)
    groszkowa(street)
    zakole(street)
    pensjonatowa(street)
    kamienna(street)
    for e in unlined(out):
        finish(e)
        if e["target"].rsplit("-", 1)[1] in OWN:
            own_photographs(e)
        e["params"]["blocks"] = settle(clear(e["params"]["blocks"], e["params"]["colors"]))
    return out


DATES.update({
    "440050088": (1930, 1955, "low timber house by the road with a glazed bay added to it"),
    "440050085": (1990, 2002, "house with a tall gable over a garage in the base"),
    "819215144": (2012, 2018, "new house under a seamed sheet roof"),
    "819215143": (2013, 2019, "catalogue house with a garage under a hipped roof"),
    "440049559": (2005, 2014, "bungalow clad in brown boards with a porch on two posts"),
    "439610168": (1975, 1988, "two-storey house with two decks of balconies"),
    "1223695310": (2018, 2022, "bungalow with a flat-roofed garage in front"),
})


def glinki_south(street):
    """The side of the forest, from the town outwards."""
    sep = houses(street("ulica Glinki", "2024-09"))
    # 5
    ochre, lead, brick, dark = "#b99a6c", "#7d8488", "#8a4238", "#4a3a36"
    F, L = wall(9.6), left(9.1)
    b = villa(0, 9.6, 0, 11.0, 7.95, 10.35, lead, over=.75) + [slab(.02, 9.58, .02, 9.1, 7.6, 7.93, ochre), slab(-.72, 10.32, -.76, -.7, 7.42, 7.6, dark)]
    b += lit(F, [(3.0, 2.1, 5.95, 7.35, 3), (3.03, 2.1, 3.2, 4.6, 3)], WHITE, sill=dark) + lit(F, [(4.65, .65, 7.35, 7.7, 1)], "#5a4a44") + lit(F, [(7.35, 1.0, 5.75, 7.2, 1)], WHITE) + leaf(F, 6.45, .75, 5.3, 7.2, WHITE, None, ((.15, .85, .3, .95),)) + lit(F, [(7.6, 3.4, 2.6, 4.3, 4)], "#8a6a5a", glass="#a59a90")
    b += [slab(5.5, 10.2, -1.5, 0, 5.1, 5.27, "#8f877a"), slab(5.6, 10.2, -1.5, 0, 2.2, 2.4, "#8f877a")] + grid(((5.55, -1.45), (10.15, -1.45)), 0, 4.6, 5.27, .95, "iron", brick) + grid(((5.65, -1.45), (10.15, -1.45)), 0, 4.5, 2.4, .95, "iron", brick) + [q for y in (5.27, 2.4) for q in grid(((5.55, -.1), (5.55, -1.45)), 0, 1.3, y, .95, "iron", brick) + grid(((10.15, -1.45), (10.15, -.1)), 0, 1.3, y, .95, "iron", brick)]
    b += [slab(t - .04, t + .04, -1.48, -1.4, 0, 7.35, dark) for t in (5.6, 7.6, 10.1)] + [sheet(5.2, 10.4, -1.7, 0, 7.3, 7.62, "#5a5c5e", over=.05, thick=.08)] + foot((F, L), 1.5, "#8f8b84") + [slab(-.12, .02, -.14, -.02, .1, 7.5, dark)]
    b += [face(F, [(.1, 1.5), (.95, 1.5), (.8, 2.5), (.45, 3.3), (.1, 3.9)], "#a9a69e", out=.02), face(L, [(7.0, 1.5), (9.0, 1.5), (9.0, 3.4), (8.3, 3.0), (7.6, 2.2)], "#a9a69e", out=.02)]
    b += lit(L, [(1.75, .85, 6.0, 7.35, 1), (4.0, .85, 5.9, 7.3, 1), (3.45, .85, 3.2, 4.6, 1), (1.95, .6, 3.2, 4.6, 1)], WHITE, sill=dark) + lit(L, [(7.45, .8, .75, 1.4, 1), (4.2, .9, .6, 1.35, 1), (2.45, .9, .6, 1.35, 1)], "#5a5550") + [on(L, 3.0, 3.6, 7.35, 7.65, "#4d575c", out=.03)]
    b += stack(3.3, 5.0, 9.4, 11.3, brick, 1.3, .6, pattern="brick") + lane((1.9, -3.9), (18.0, -7.0), "slats", "#5b646b", "#8a8c8e", ("#8a8c8e", .45), 1.55, 2.9, wide=.45) + lane((.1, -3.8), (1.7, -3.9), "slats", "#4a5258", "#8a8c8e", None, 1.6, 1.6, wide=.45)
    b += [on(((-7.4, -2.0), (-4.8, -2.8)), 0, 2.7, -.1, 1.55, "#94979a", out=.15, near=-.15), sheet(-7.6, -5.3, -1.2, 1.0, 2.05, 2.45, "#8fa59a", over=.1, thick=.06)] + [slab(t, t + .12, d, d + .12, 0, 2.2, "#8a7a5a") for t in (-7.5, -5.5) for d in (-1.0, .7)] + clump(1.9, -1.7, 2.2, 2.5, "#4d6e34", "#5a7a3c") + clump(11.8, -2.6, 4.2, 3.0, "#7a8f50", "#6d8444")
    sep("439610168", "Ochrowy dom z dwoma balkonami, ul. Glinki 5", "a two-storey house in ochre render that has fallen off at the corner: three-part windows, two railed decks of balconies one above the other under a small sheet roof, thin posts joining them; grey split-stone piers with level slats, a walled bin yard with its own little roof by the drive.",
        [22.9580338, 53.8493081], 9.6, 11.1, colors(ochre, lead, WHITE, "#8f8b84", chimney=brick), 7.6, b, cap=[.2, 9.4, .2, 9.0], seen="the front and the side of the drive")
    # 13
    moss, tar, wine, frame = "#a8b0a8", "#5c5552", "#8a4540", "#4a3c38"
    F, R, L = wall(9.2), side(9.2, 11.5), left(10.4)
    b = gabled(9.2, 11.5, (4.9, 4.9), (4.6, 9.1), moss, tar, base=4.3, over=.5, out=.4) + foot((F, L, R), 1.15, wine)
    b += lit(F, [(3.64, .65, 5.05, 6.1, 1), (6.1, 1.25, 5.05, 6.1, 2), (3.64, .65, 2.45, 3.5, 1), (6.25, 1.15, 2.45, 3.5, 2)], frame, sill=frame, glass="#aab2b0") + [on(F, 5.55, 8.15, -.05, 1.05, "#2f2c2b", out=.05), on(F, 5.6, 8.1, .1, .22, "#6a6a68", out=.07), on(F, 5.2, 5.4, 1.7, 1.85, "#3a3a3a", out=.12)]
    b += [wedge(.3, 3.6, 3.9, 6.9, 5.0, 7.5, 8.45, moss, axis="t"), sheet(-.05, 3.9, 3.7, 7.1, 7.42, 8.55, tar, axis="t", over=.1)] + lit(((.3, 6.9), (.3, 3.9)), [(1.5, 1.6, 5.9, 7.1, 2)], frame, glass="#aab2b0")
    b += leaf(L, 1.2, .95, .5, 2.6, "#4a4240") + lit(L, [(4.6, 1.2, 2.3, 3.6, 2), (7.8, 1.2, 2.3, 3.6, 2)], frame, sill=frame) + stack(4.2, 5.8, 8.4, 9.95, "#b59a70", pattern="brick") + [slab(4.7, 4.74, 2.6, 2.64, 8.9, 10.6, "#6a6a6a")]
    b += lane((-6.0, -2.6), (.6, -3.9), "pales", "#6a4a34", "#a5563f", ("#a5563f", .35), 1.35, 2.6, wide=.42) + lane((.8, -3.9), (1.9, -4.0), "pales", "#5a4030", "#a5563f", None, 1.4, 1.1, wide=.42) + lane((2.1, -4.0), (5.4, -4.4), "pales", "#5a4030", "#a5563f", ("#a5563f", .35), 1.35, 3.3, wide=.42) + lane((5.6, -4.4), (9.0, -4.85), "pales", "#9a7038", "#a5563f", None, 1.4, 3.4, wide=.42) + lane((13.0, -5.4), (17.0, -5.9), "pales", "#9a7038", "#a5563f", None, 1.4, 4.0, wide=.42)
    b += lane((-6.1, 8.0), (-6.0, -2.5), "pales", "#6a4a34", "#a5563f", ("#a5563f", .35), 1.35, 2.7, wide=.42) + [q for t, d, y in ((-1.2, -1.6, 4.3), (.1, -1.3, 4.6), (1.3, -1.5, 4.9), (2.6, -1.2, 4.8)) for q in cypress(t, d, 1.35, y)] + clump(4.7, -1.4, 1.5, 1.7, "#4d6e34", "#5f8040")
    sep("440050085", "Szarozielony dom z wysokim szczytem, ul. Glinki", "a grey-green house with its tall gable to the road, brown-red base with the way down to a garage, dark windows with pale blinds, a wide dormer under a single slope on the side; brick piers with brown pales, a row of tall thujas.",
        [22.9570139, 53.8485720], 9.2, 11.5, colors(moss, tar, frame, wine, chimney="#b59a70"), 4.8, b, cap=[.2, 9.0, .2, 10.2], seen="the front and the left side")
    # 19
    haze, zinc, stone = "#b3bac6", "#565b5d", "#5d5e60"
    F, R, L = wall(10.2), side(10.2, 8.1), left(8.1)
    b = saddle(0, 10.2, 0, 4.05, 8.1, 4.3, 8.2, 4.3, 4.0, haze, zinc, .5, (.45, .55)) + seams(-.4, 10.7, -.45, 4.05, 3.87, 8.2, "#484c4e", .45) + foot((F, L, R), .4, stone)
    b += lit(F, [(2.0, 1.3, 1.75, 3.15, 2), (4.52, .85, .75, 2.05, 1)], "#4a2a30", case="#f0efec", wide=.12) + lit(F, [(4.51, .75, 3.4, 3.95, 1)], "#5a2a30") + [on(F, 5.8, 9.95, .1, 3.0, stone, out=.03, pattern="brick")] + leaf(F, 6.5, 1.0, .35, 2.95, "#2f3236", None, ((.7, .85, .1, .9),)) + lit(F, [(9.0, 1.3, .9, 2.7, 2)], "#2f3236")
    b += pots(1.4, 2.7, -.12, 1.62, 5, "#c44a78") + pots(4.1, 5.0, -.12, .62, 3, "#c44a78") + [on(F, 5.45, 5.65, 2.5, 2.7, "#e4e4e0", out=.05), slab(.05, .15, -.14, -.04, .1, 4.1, zinc)] + lit(R, [(2.5, 1.0, 5.0, 6.2, 1), (5.2, 1.0, 5.0, 6.2, 1), (3.0, .7, 1.7, 2.3, 1)], "#3a3a40", case="#f0efec", wide=.1) + lit(L, [(5.6, 1.0, 5.0, 6.2, 1), (3.0, 1.2, 1.6, 2.9, 2)], "#3a3a40", case="#f0efec", wide=.1) + stack(.5, 4.05, 7.6, 9.0, "#4a4c50", .55, .55)
    b += lane((-.9, -3.8), (12.6, -1.85), "iron", "#8495a2", None, ("#a09c94", .15), 1.35, 2.8) + lane((-6.2, -4.9), (-5.1, -2.2), "iron", "#8495a2", "#8495a2", None, 1.35, 1.5, wide=.12) + [q for k in range(9) for q in thujas(-5.8, -4.8, 1.0 * k, 2.3, 1, wide=1.0)] + thujas(1.0, 10.5, -2.2, 1.7, 9, wide=.75) + clump(8.6, -1.4, 1.2, 1.5, "#c4688a", "#6d8c44")
    b += [face(((-.9, -3.8), (12.6, -1.85)), [(c, .55), (c + .2, .8), (c, 1.05), (c - .2, .8)], "#8495a2", out=.03) for c in (1.35, 4.1, 6.8, 9.5, 12.2)]
    sep("819215144", "Szaroniebieski dom pod dachem z blachy na rąbek, ul. Glinki 19", "a plain new house in pale grey-blue render under a steep seamed roof: windows and a tiny pane under the eave in white bands, the dark door set in a panel of dark stone, magenta flowers on the sills; a low blue-grey iron fence with a lozenge in each field, young thujas behind it.",
        [22.9564449, 53.8481252], 10.2, 8.1, colors(haze, zinc, "#4a2a30", stone, chimney="#4a4c50"), 4.2, b, seen="the front and the right end")
    # 21
    chalk, coal, plum = "#dcdad5", "#4b5158", "#40363d"
    F, M, T, R = wall(7.0), ((7.0, 5.4), (12.1, 5.4)), ((6.0, 5.3), (9.0, 5.3)), ((12.1, 5.4), (12.1, 17.6))
    b = hipblocks(0, 7.0, 0, 10.4, 3.4, 6.4, coal, over=.55) + [slab(1.45, 12.0, 5.42, 17.55, 3.3, 4.3, chalk)] + hipblocks(1.4, 12.1, 5.4, 17.6, 4.3, 8.65, coal, over=.6) + gablet(6.0, 9.0, 5.3, 10.5, 3.4, 6.7, 8.35, chalk, coal, over=.5, out=.75) + flank(R, 4.0, 8.2, 4.5, 3.9, 5.7, 7.5, chalk, coal, over=.5, out=.7)
    b += lit(T, [(1.4, 1.35, 4.3, 6.0, 2)], "#2f3236") + [on(M, .02, 1.6, .05, 3.3, "#4a3f40", out=.04), on(M, .5, 1.5, .1, 2.6, "#33292c", out=.07)] + lit(M, [(3.9, 1.5, 1.4, 2.9, 2)], "#2f3236") + gate_panel(F, .9, 5.9, 2.6, plum, "#2f272c") + lit(((7.0, 0), (7.0, 5.4)), [(1.2, 1.1, 2.1, 2.8, 1)], "#2f3236")
    b += lit(R, [(2.2, 1.4, 1.2, 2.8, 2), (6.1, 1.5, 4.6, 6.1, 2), (9.4, 1.4, 1.2, 2.8, 2)], "#2f3236") + stack(4.4, 8.2, 6.9, 8.6, "#3f4246", .9, .6) + [slab(6.85, 6.95, -.12, -.02, .1, 3.2, coal), slab(-.5, 7.5, -.62, -.55, 3.0, 3.16, coal), slab(-2.7, -.05, 3.0, 7.5, 0, 2.6, "#4a4c50"), sheet(-2.8, .0, 2.9, 7.6, 2.62, 2.95, "#3f4246", over=.05, thick=.08)]
    b += lane((-2.3, -7.5), (4.9, -6.4), "slats", "#474a50", None, None, 1.65, 3.6) + lane((5.0, -6.4), (18.6, -3.4), "slats", "#474a50", None, ("#a09c94", .2), 1.65, 2.7) + [q for k, t in enumerate((7.6, 8.5, 9.4, 12.6, 13.6, 14.8, 16.0)) for q in thujas(t, t + .8, -3.4 + .45 * (k > 2), 1.7, 1, wide=.8)]
    sep("819215143", "Nowy dom z garażem pod czterospadowym dachem, ul. Glinki 21", "a new house in several volumes under graphite tiles: the garage comes forward under its own hipped roof, over the entrance stands a small gable with one tall window, another gable looks to the garden; dark frames on off-white render and a fence of level anthracite boards.",
        [22.9562733, 53.8479957], 13.1, 17.6, colors(chalk, coal, "#2f3236", "#c9c6c0", chimney="#3f4246"), 3.3, b, cap=[.2, 6.8, .2, 10.2], low=[(12.12, 14, 5, 14, 3.0)], seen="the front and, from the west, part of the right side")
    # the brown bungalow
    oak, tile, cream, bark = "#9b6440", "#5a4b46", "#dccfa8", "#4a3530"
    F, G, L, R = wall(14.5), ((14.5, .6), (19.2, .6)), left(11.4), ((19.25, .6), (19.25, 8.5))
    b = grained(saddle(0, 14.5, 0, 4.55, 9.1, 3.85, 7.75, 3.85, 3.0, oak, tile, .5, (.35, .3)) + saddle(14.5, 19.2, .6, 4.55, 8.5, 3.0, 6.5, 3.0, 2.6, oak, tile, .45, (0, .35)) + [body([(0, 3.0), (7.2, 3.0), (7.2, 3.8), (3.6, 6.7), (0, 3.8)], 5.0, 11.45, oak), pitch(-.4, 3.5, 3.6, 6.72, 4.6, 11.9, tile), pitch(3.6, 6.72, 7.6, 3.5, 4.6, 11.9, tile)], oak, "timber")
    b += grained(gablet(4.3, 9.4, -1.5, 3.6, 3.35, 3.75, 6.0, oak, tile, over=.45, out=.35), oak, "timber") + [face(wall(14.5, -1.88), [(3.85, 3.35), (4.15, 3.35), (6.85, 5.72), (6.85, 5.98)], cream, out=.03), face(wall(14.5, -1.88), [(9.85, 3.35), (6.85, 5.98), (6.85, 5.72), (9.55, 3.35)], cream, out=.03)]
    b += [slab(t - .13, t + .13, -1.45, -1.2, .1, 3.4, cream) for t in (5.0, 8.9)] + [slab(3.8, 9.9, -1.9, 0, 0, .22, "#a59c90")] + lit(F, [(2.43, 1.5, 1.4, 2.8, 2), (7.83, .62, 1.95, 2.85, 1), (10.9, 2.1, 1.45, 2.8, 3), (13.54, .62, 1.95, 2.85, 1)], bark, case=cream, wide=.13, glass="#8a949a") + leaf(F, 5.93, .95, .22, 2.6, bark, cream, ((.15, .85, .55, .92),))
    b += [on(G, 1.55, 4.05, .05, 2.4, bark, out=.06), on(G, 1.4, 4.2, .05, 2.52, cream, out=.03)] + [on(q, s, s + .16, .1, y, cream, out=.045) for q, s, y in ((F, 0, 3.5), (F, 14.3, 3.5), (G, 4.5, 2.75), (L, 11.2, 3.5))] + foot((F, G, L, R), .3, "#6a5a50") + lit(L, [(8.5, 1.4, 1.3, 2.7, 2), (3.4, 1.4, 1.3, 2.7, 2), (4.6, 1.2, 4.0, 5.2, 2)], bark, case=cream) + lit(R, [(4.0, 1.2, 1.3, 2.4, 2)], bark, case=cream)
    b += skylight(2.45, 1.5, (0, 3.85), (4.55, 7.75)) + skylight(2.45, 2.65, (0, 3.85), (4.55, 7.75)) + skylight(12.0, 1.8, (0, 3.85), (4.55, 7.75)) + stack(6.2, 4.4, 7.3, 8.5, "#8a7262", .7, pattern="brick") + stack(7.5, 3.6, 6.6, 8.6, "#8a7262", .6, pattern="brick") + stack(10.8, 5.2, 7.0, 8.3, "#5a4c46") + dish(6.9, 3.4, 8.3, .3, color="#4a4a4c")
    b += [q for p0, p1 in (((-7.7, 2.3), (-1.2, -2.3)), ((-1.0, -2.4), (6.6, -7.7)), ((7.6, -8.4), (14.0, -12.77))) for q in lane(p0, p1, "iron", "#2f3032", None, ("#8f8b84", .25), 1.2, 2.5) + bows(p0, p1, "#2f3032", gap=5.0, low=.4, high=1.05, rise=.0)] + clump(12.6, -1.0, 1.2, 1.2, "#8a9450", "#6d8040") + pots(5.2, 6.0, -1.7, .22, 2) + pots(8.4, 9.2, -1.7, .22, 2)
    b += [q for k in range(6) for q in cypress(-9.4 + .9 * k, 7.4 - .4 * k, 1.9, 4.6, ("#5f7a34", "#7a8c3c", "#6d8238"))]
    sep("440049559", "Brązowy dom z desek z gankiem na dwóch słupach, ul. Glinki", "a long low house clad in warm brown level boards under brown tiles: a wide gabled porch on two cream posts, every opening framed in cream, a lower garage at the end, roof windows in pairs; a black iron fence whose bars rise and fall in big bows.",
        [22.9550641, 53.8473618], 19.3, 11.5, colors(oak, tile, bark, "#6a5a50", chimney="#8a7262"), 3.2, b, cap=[.2, 14.3, .2, 8.9], low=[(14.52, 20, -1, 12, 2.7)], walls="timber", seen="the front")
    # 35
    snow, slate, ash = "#dfdedb", "#44474b", "#85888c"
    F, L, B, R = wall(7.1), ((.1, 19.9), (.1, 0)), ((10.5, 6.0), (15.6, 6.0)), ((15.7, 6.0), (15.7, 15.6))
    b = [slab(.0, 7.2, -.05, 7.25, 3.05, 3.5, snow, top="#6a6c70"), slab(-.05, 7.25, -.1, 7.2, 3.5, 3.56, ash)] + hipblocks(.1, 9.8, 7.2, 19.9, 4.0, 7.35, slate, over=.55) + villa(4.0, 15.7, 6.0, 15.6, 4.0, 7.1, slate, over=.55) + [slab(.12, 9.78, 7.22, 19.88, 3.0, 4.0, snow), slab(9.7, 15.55, 6.05, 15.5, 3.0, 4.0, snow)]
    b += lit(L, [(19.9 - d, w, .15, 2.7, 1) for d, w in ((15.8, .95), (13.8, .8), (11.95, .8), (6.95, .5), (5.7, .45), (4.63, .5))], "#2f3236") + lit(L, [(9.1, .53, 2.9, 3.35, 1), (11.55, .48, 2.9, 3.35, 1)], "#2f3236") + [on(L, 18.0, 19.3, .1, 2.5, ash, out=.04), on(L, 9.4, 11.0, .1, 1.7, "#2f3236", out=.12), on(L, 2.0, 2.9, .35, .95, "#e6e6e4", out=.3)]
    b += [on(F, 5.2, 7.0, .05, 3.0, "#5a5c60", out=.02), on(F, 5.15, 5.45, .05, 3.0, snow, out=.05), on(F, 6.75, 7.08, .05, 3.0, snow, out=.05)] + gate_panel(F, .55, 4.1, 2.5, "#33363a", "#26282c") + leaf(((7.12, 7.2), (10.5, 7.2)), 1.4, 1.1, .1, 2.5, "#33363a") + lit(B, [(2.4, 3.2, .95, 2.35, 3)], "#2f3236") + lit(R, [(2.6, 2.4, .15, 2.4, 3), (6.6, 1.4, .9, 2.4, 2)], "#2f3236")
    b += skylight(4.0, 9.6, (7.2, 4.0), (12.1, 7.35)) + stack(6.6, 9.0, 5.8, 8.0, "#33363a", .7, .7) + stack(9.4, 8.6, 5.8, 7.3, "#33363a") + foot((F, L, B, R), .22, "#a9a9a8")
    b += [on(((-1.3, 3.0), (-1.2, -4.6)), 0, 7.6, -.1, 1.5, ash, out=.12, near=-.12)] + net((-1.4, 20.5), (-1.3, 3.1), "#33363a", high=1.5, gap=2.4, base=("#9a9c9e", .4)) + lane((-1.2, -4.7), (6.2, -4.8), "slats", "#33363a", "#85888c", ("#85888c", .5), 1.5, 2.6, wide=.6) + lane((6.4, -4.8), (10.0, -4.9), "slats", "#33363a", "#85888c", None, 1.5, 3.6, wide=.6) + lane((10.2, -4.9), (17.8, -5.0), "slats", "#33363a", "#85888c", ("#85888c", .5), 1.5, 2.6, wide=.6) + net((18.0, -5.0), (18.2, 14.0), "#33363a", high=1.4, gap=2.4, base=("#9a9c9e", .4))
    b += [q for t, d, w in ((-.75, 17.4, 1.3), (-.75, 13.0, 1.3), (-.75, 8.2, 1.4), (-.75, 4.0, 1.3), (-.4, -1.6, 2.2), (9.6, -2.6, 2.6), (16.9, 4.0, 1.6)) for q in tree(t, d, w, 1.6, 1.6 + w * .75, ("#6d9048", "#7d9e54", "#5f8040"))]
    sep("1223695310", "Parterowy dom z białą kostką garażu, ul. Glinki 35", "a new single-storey house under a low hipped roof of graphite tiles: a flat white box with the garage and a covered entrance stands before it, tall narrow windows run down to the ground along the side; a wall of big grey blocks, level slats and a row of trees clipped into balls.",
        [22.9536442, 53.8469306], 15.8, 20.0, colors(snow, slate, "#2f3236", "#a9a9a8", chimney="#33363a"), 3.05, b, cap=[.3, 9.6, 7.4, 19.7], seen="the long side towards the meadow, the front and part of the garden side")


DATES.update({
    "440050155": (2003, 2012, "house with two dormers and a garage under red metal tiles"),
    "440236361": (2004, 2013, "bungalow with a wide trapezium dormer over a garage"),
    "1106005792": (2016, 2021, "catalogue house with a balcony gable and a lower garage"),
    "1106005783": (2012, 2018, "catalogue house, its garage under the long side of the roof"),
    "1106005784": (2012, 2018, "catalogue house with a balcony gable on two columns"),
    "1106005777": (2010, 2017, "house with a round balcony over the entrance"),
})


def glinki_north(street):
    """The side of Zakole, from the town outwards."""
    sep = houses(street("ulica Glinki", "2024-09"))
    # Prosta 2
    maroon, tin, sage = "#6c3b31", "#aab3b8", "#5f9474"
    V, M, L, R = ((0, 0), (5.05, 0)), ((5.1, 2.5), (13.2, 2.5)), left(7.6), ((13.2, 2.5), (13.2, 7.6))
    b = grained(saddle(0, 13.2, 2.5, 5.05, 7.6, 3.3, 4.75, 3.25, 2.9, maroon, tin, .3, (.25, .3)), maroon, "timber") + seams(-.2, 13.4, 2.2, 5.05, 3.16, 4.75, "#98a2a8", .28) + grained([wedge(0, 5.05, 0, 2.5, 2.85, 3.0, 3.35, maroon)], maroon, "timber") + [sheet(0, 5.05, 0, 2.6, 3.02, 3.42, tin, over=.22, thick=.08), slab(-.25, 5.3, -.3, -.22, 2.88, 3.08, "#6a5048")]
    b += lit(V, [(1.35, 1.6, 1.42, 2.78, 2), (3.58, 1.46, 1.42, 2.85, 2)], WHITE, case="#5a4038", wide=.06, sill=sage, glass="#b5b6b2") + lit(M, [(.85, .95, 1.55, 2.85, 1), (4.6, 1.1, 1.55, 2.9, 2)], WHITE, case="#4a2f28", wide=.12, sill=sage, glass="#8f979a") + foot((V, M, L, R), .62, "#b0a48e") + [on(q, 0, z, .62, .7, "#4a3a38", out=.05) for q, z in ((V, 5.05), (M, 8.1), (L, 7.6), (R, 5.1))]
    b += lit(L, [(2.6, .8, 1.5, 2.6, 2)], WHITE, case="#4a2f28", wide=.1) + lit(R, [(2.5, .9, 1.5, 2.6, 2)], WHITE, case="#4a2f28", wide=.1) + [on(((5.05, 0), (5.05, 2.5)), .02, .12, .6, 3.0, "#4a2f28", out=.03), slab(13.1, 13.2, 2.35, 2.45, .1, 3.1, "#5a4038"), slab(5.6, 6.2, 4.8, 5.4, 4.5, 5.45, "#8a4a38", pattern="brick")]
    b += net((5.3, -.2), (17.5, 1.0), "#3f7a5a", high=1.35, gap=2.6) + clump(-1.4, 2.0, 3.4, 2.9, "#4a6a34", "#5a7a3e") + clump(-.6, -.6, 1.7, 1.1, "#8aa04a", "#6d8c3c") + clump(2.6, -.8, 1.6, .9, "#6d8c44", "#5f7e3a") + clump(8.4, 1.4, 1.8, 1.2, "#7a9a48", "#6d8c3e") + lane((-3.0, 10.5), (-3.2, 3.5), "pales", "#4d9468", None, None, 1.2, 2.4) + tree(16.4, 6.5, 8.6, 2.6, 13.0, ("#5f7e3a", "#6d8c44", "#547232"))
    sep("440050088", "Bordowy drewniany domek z ganeczkiem, ul. Prosta 2", "a low timber house in dark red level boards under corrugated sheet, standing right at the corner: a boarded bay with two pairs of windows comes forward to the pavement under its own shallow slope, green sills under white frames, a sand-coloured base; green mesh and an old maple behind.",
        [22.9566752, 53.8486428], 13.2, 7.6, colors(maroon, tin, WHITE, "#b0a48e", chimney="#8a4a38"), 2.95, b, cap=[.2, 13.0, 2.7, 7.4], walls="timber", seen="the front and, in July 2012, the end towards Prosta and the back")
    # 10
    cream, ruby, nut = "#e8e3c8", "#8c3038", "#7a4a2c"
    A, G, L = ((0, 1.5), (9.0, 1.5)), ((9.0, 0), (13.3, 0)), ((0, 10.5), (0, 1.5))
    b = saddle(0, 9.6, 1.5, 6.0, 10.5, 4.4, 7.5, 4.2, 3.8, cream, ruby, .5, (.55, .1)) + [sheet(4.2, 9.4, -.45, 1.4, 2.98, 4.32, ruby, over=0)] + saddle(9.0, 13.3, 0, 4.1, 8.3, 3.3, 6.75, 3.2, 2.9, cream, ruby, .45, (0, .5))
    b += gablet(.9, 2.55, 2.35, 5.6, 4.4, 5.8, 6.95, cream, ruby, over=.5, out=.6) + gablet(6.9, 8.55, 2.35, 5.6, 4.4, 5.8, 6.95, cream, ruby, over=.5, out=.6) + lit(((.9, 2.35), (2.55, 2.35)), [(.82, 1.15, 4.7, 5.8, 1)], nut, glass="#b0b5b5") + lit(((6.9, 2.35), (8.55, 2.35)), [(.82, 1.15, 4.7, 5.8, 1)], nut, glass="#b0b5b5")
    b += lit(A, [(1.7, 1.35, 1.3, 2.75, 2)], nut, case=nut, wide=.06) + leaf(A, 6.1, 1.0, .3, 2.6, nut, "#5a3420", ((.2, .8, .55, .9),)) + rubble(A, 7.4, 8.98, .1, 3.0, "#7a6a58", ("#a08c74", "#8a7660", "#b59e84"), out=.04) + rubble(G, .02, .75, .1, 2.85, "#7a6a58", ("#a08c74", "#8a7660", "#b59e84"), out=.04) + gate_panel(G, .9, 3.05, 2.05, "#8a5230", "#6a3c20")
    b += skylight(4.7, 3.0, (1.5, 4.4), (6, 7.5)) + skylight(4.1, 4.7, (1.5, 4.4), (6, 7.5), w=.6) + skylight(11.3, 1.9, (0, 3.3), (4.1, 6.75)) + stack(3.4, 6.2, 7.0, 8.35, "#c9ab72", .7, pattern="brick") + stack(8.0, 6.0, 7.0, 8.3, "#c9ab72", .7, pattern="brick") + foot((A, G, L), .3, "#6a4038")
    b += [slab(-1.2, 0, 4.3, 8.3, 3.45, 3.62, "#c9c0a8")] + grid(((-1.15, 8.3), (-1.15, 4.3)), 0, 4.0, 3.62, .95, "iron", "#3a3c40") + leaf(L, 4.2, 1.6, 3.65, 5.75, nut, None, ((.08, .46, .1, .92), (.54, .92, .1, .92))) + lit(L, [(2.6, 1.3, 1.3, 2.7, 2), (6.4, 1.3, 1.3, 2.7, 2)], nut) + lit(((13.3, 0), (13.3, 8.3)), [(4.0, 1.0, 4.0, 5.1, 2)], nut) + clump(8.6, -1.0, 1.1, 1.0, "#c43a34", "#5f7e3c")
    b += [q for t, d, y in ((-3.2, -3.4, 5.2), (-.9, -3.8, 4.4), (1.0, -4.2, 4.6), (3.4, -4.2, 4.9), (4.7, -4.6, 4.2), (5.8, -5.2, 5.6), (8.4, -5.8, 4.2), (9.3, -5.6, 4.6), (13.8, -6.0, 5.2), (15.2, -6.2, 5.0)) for q in cypress(t, d, 1.5, y, ("#4d7034", "#5a7e3c", "#43642c"))]
    b += [q for a, z, g in ((-6.0, 5.6, 2.9), (5.8, 7.2, 1.4), (7.4, 9.6, 2.2), (9.8, 14.8, 2.5)) for p in [((a, -5.3 - .19 * (a + 1)), (z, -5.3 - .19 * (z + 1)))] for q in lane(*p, "iron", "#26282b", None, ("#a09c94", .12), 1.3, g) + bows(*p, "#26282b", gap=g, high=1.22, rise=.18, two=False)]
    sep("440050155", "Kremowy dom pod czerwoną blachodachówką, ul. Glinki 10", "a cream house under wine-red metal tiles: two gabled dormers, roof windows, brown frames, the garage under the lower end of the same roof with piers of broken stone beside it; a black iron fence with pointed bars in shallow bows and a file of tall thujas on the lawn.",
        [22.9559066, 53.8482135], 13.3, 10.5, colors(cream, ruby, nut, "#6a4038", chimney="#c9ab72"), 2.95, b, cap=[.2, 9.4, 1.7, 10.3], seen="the front between the thujas and the balcony on the left end")
    # the green bungalow at the corner of Zakole
    olive, soot, rust, sand = "#cfd0a4", "#403f41", "#5c4038", "#bba384"
    F, L, R = wall(12.0), left(9.2), ((12.05, 4.0), (12.05, 9.2))
    b = villa(0, 12.0, 0, 9.2, 3.55, 7.0, soot, over=.75) + [slab(.02, 11.98, .02, 9.18, 3.2, 3.5, olive), slab(-.75, 12.75, -.8, -.74, 2.86, 3.08, soot)]
    D = wall(12.0, 1.5)
    b += [body([(3.3, 4.2), (8.9, 4.2), (7.7, 6.1), (4.5, 6.1)], 1.5, 4.0, olive), face(D, [(3.1, 4.25), (3.5, 4.25), (4.75, 6.1), (4.4, 6.1)], soot, out=.35), face(D, [(8.7, 4.25), (9.1, 4.25), (7.8, 6.1), (7.45, 6.1)], soot, out=.35), sheet(4.0, 8.2, 1.0, 4.6, 6.0, 7.0, soot, over=.15)] + lit(D, [(6.1, 2.6, 4.55, 5.75, 3)], "#4a4648", glass="#9fa8ac") + [face(D, [(3.95, 4.55), (4.7, 4.55), (4.7, 5.65)], "#9fa8ac", out=.05), face(D, [(7.5, 4.55), (8.25, 4.55), (7.5, 5.65)], "#9fa8ac", out=.05)]
    b += gate_panel(F, .95, 3.35, 2.5, rust, "#48302a") + rubble(F, 4.2, 7.6, .1, 2.35, "#8a7460", ("#b5977a", "#9c8068", "#c4a88c"), out=.012) + [face(F, [(4.2, 2.35), (7.6, 2.35), (7.0, 2.62), (5.9, 2.72), (4.8, 2.62)], "#8a7460", out=.03)] + leaf(F, 6.2, 1.05, .15, 2.3, "#3f2f2c", "#2f2826", ((.2, .8, .5, .92),)) + lit(F, [(9.8, 1.5, 1.05, 2.45, 2)], rust, sill=soot) + foot((((0, 0), (4.2, 0)), ((7.6, 0), (12.0, 0)), L, R), .32, "#77787a")
    b += [on(F, 2.15, 2.4, 2.78, 2.9, "#2f3032", out=.16), slab(4.2, 7.6, -1.3, 0, 0, .15, "#a0988c")] + pots(4.5, 5.3, -.7, .15, 2, "#d07a9a") + lit(L, [(3.0, 1.4, 1.05, 2.45, 2), (6.6, .8, 1.5, 2.4, 1)], rust, sill=soot) + lit(R, [(2.4, 1.6, 1.05, 2.45, 2)], rust, sill=soot) + stack(2.7, 4.6, 5.4, 7.4, "#7a5a4a", .7, pattern="brick") + dish(3.4, 4.1, 7.1, .4)
    b += lane((-7.0, -7.0), (-.2, -7.9), "iron", "#36404a", sand, ("#b5a48c", .3), 1.5, 3.4, wide=.6) + lane((4.4, -8.0), (13.4, -8.2), "iron", "#36404a", sand, ("#b5a48c", .3), 1.5, 3.0, wide=.6) + lane((13.6, -8.2), (15.0, -8.3), "iron", "#36404a", sand, None, 1.5, 1.4, wide=.6)
    b += [q for t, d, y in ((-7.4, -5.4, 4.6), (-5.8, -5.6, 5.0), (-4.4, -5.8, 4.7), (-3.0, -5.9, 5.6), (-1.9, -6.1, 5.2), (5.3, -6.3, 6.2), (6.4, -6.2, 5.9), (7.8, -6.0, 5.6), (9.0, -5.9, 5.0), (10.2, -5.9, 5.3), (11.6, -5.8, 5.6), (13.0, -5.8, 5.2), (14.6, -5.8, 5.8)) for q in cypress(t, d, 1.45, y, ("#4d7034", "#5a7e3c", "#43642c"))]
    sep("440236361", "Oliwkowy dom z trapezową lukarną, ul. Glinki", "a single-storey house in pale olive render under a broad black hipped roof: a wide dormer whose sides lean like the roof itself, with a band of windows and slanting end panes, a brown garage gate and an arched porch lined with broken stone; piers of sand-coloured brick with iron bars and a wall of tall thujas.",
        [22.9548260, 53.8476586], 13.1, 9.2, colors(olive, soot, rust, "#77787a", chimney="#7a5a4a"), 3.1, b, cap=[.2, 11.8, .8, 9.0], seen="the front between the thujas")
    # 22
    milk, iron_, lava = "#e6e4df", "#41464c", "#5c5755"
    F, G, L, R = wall(9.8), ((9.8, 1.1), (13.7, 1.1)), left(9.3), ((13.7, 1.1), (13.7, 8.2))
    b = saddle(0, 9.8, 0, 4.65, 9.3, 4.4, 8.5, 4.4, 4.0, milk, iron_, .55, (.75, .1)) + seams(-.7, 9.9, -.5, 4.65, 3.95, 8.5, "#33383e", .5) + saddle(9.8, 13.7, 1.1, 4.65, 8.2, 4.15, 7.3, 4.15, 3.6, milk, iron_, .55, (0, .6)) + seams(9.85, 14.2, .6, 4.65, 3.73, 7.3, "#33383e", .5)
    P = ((3.35, -.6), (6.45, -.6))
    b += gablet(3.35, 6.45, -.6, 4.4, 3.75, 6.05, 7.65, milk, iron_, over=.6, out=.75) + lit(P, [(1.55, 1.45, 3.95, 5.9, 2)], "#2f3236") + [slab(3.2, 6.6, -1.65, -.6, 3.55, 3.78, "#d5d3ce")] + grid(((3.25, -1.6), (6.55, -1.6)), 0, 3.3, 3.78, 1.0, "boards", "#3a3e42") + [q for t in (3.25, 6.55) for q in grid(((t, -.65), (t, -1.6)) if t < 5 else ((t, -1.6), (t, -.65)), 0, .95, 3.78, 1.0, "boards", "#3a3e42")] + pots(3.3, 6.5, -1.72, 4.55, 8, "#c4506a", "#8a9a50") + [slab(t - .16, t + .16, -1.5, -1.2, .1, 3.55, milk) for t in (3.55, 6.3)]
    b += [on(F, 3.4, 6.4, .1, 3.55, lava, out=.03, pattern="brick")] + leaf(F, 5.0, 1.1, .3, 2.75, "#4a4d52", None, ((.62, .78, .1, .9),)) + [slab(3.2, 6.6, -1.6, 0, 0, .28, "#8f8d8a")] + lit(F, [(1.9, 1.4, 1.35, 2.95, 2), (7.87, 1.35, 1.65, 3.0, 2)], "#2f3236", sill="#4a4c50") + pots(7.3, 8.5, -.1, 1.5, 4, "#b8506a") + gate_panel(G, .4, 2.75, 2.5, "#3f4246", "#2f3236") + [on(G, 1.4, 1.6, 2.95, 3.12, "#33363a", out=.12)]
    b += skylight(2.0, 1.9, (0, 4.4), (4.65, 8.5)) + skylight(12.1, 2.6, (1.1, 4.15), (4.65, 7.3)) + stack(7.0, 5.0, 8.0, 9.0, "#8f9294", .45, .45) + foot((F, G, L, R), .3, "#4a4648") + lit(L, [(2.8, 1.2, 1.3, 2.8, 2), (6.4, 1.2, 1.3, 2.8, 2), (3.6, 1.1, 4.9, 6.2, 1), (5.7, 1.1, 4.9, 6.2, 1)], "#2f3236") + lit(R, [(3.5, 1.0, 4.5, 5.7, 1)], "#2f3236") + [slab(9.6, 9.75, -.15, -.02, .1, 4.0, iron_), slab(7.6, 9.0, -.75, -.3, .1, .55, "#a8794c")]
    b += lane((-6.5, -9.3), (3.2, -9.1), "slats", "#383b40", "#7d7f80", ("#7d7f80", .35), 1.55, 3.2, wide=.75) + lane((3.4, -9.1), (4.7, -9.2), "slats", "#383b40", "#7d7f80", None, 1.6, 1.4, wide=.75) + lane((4.9, -9.2), (8.0, -9.2), "slats", "#383b40", "#7d7f80", ("#7d7f80", .35), 1.55, 3.2, wide=.8) + lane((14.4, -8.4), (14.8, 6.0), "slats", "#383b40", "#7d7f80", ("#7d7f80", .35), 1.4, 2.4, wide=.4)
    b += clump(6.2, -9.9, 2.0, 1.3, "#a8a068", "#8a9450") + thujas(-3.6, 0, -1.4, 2.2, 5, wide=.75) + spruce(-3.2, -4.0, 2.4, 2.6, "#8a9c94") + clump(3.1, -2.6, .9, .7, "#7aa040") + clump(6.9, -2.8, 1.0, .8, "#7aa040") + clump(13.6, -3.2, 2.2, 2.4, "#6a4a48", "#7a5a50")
    sep("1106005792", "Biały dom z ciemnym dachem na rąbek, ul. Glinki 22", "a white house under a graphite roof of standing seams: a gable on two pillars with a balcony of level boards hung with flowers over an entrance of dark stone, the garage under a lower ridge; big grey block piers and dark slats.",
        [22.9533748, 53.8472418], 13.7, 9.3, colors(milk, iron_, "#2f3236", "#4a4648", chimney="#8f9294"), 4.0, b, cap=[.2, 9.6, .2, 9.1], low=[(9.82, 14, -1, 10, 3.7)], seen="the front")
    # 24
    pearl, storm = "#d9d5d3", "#48515a"
    F, M, S, L = wall(4.2), ((4.2, .95), (8.1, .95)), ((8.1, 1.2), (11.7, 1.2)), left(8.1)
    b = hipblocks(0, 8.4, 0, 11.4, 3.5, 7.24, storm, over=.5) + hipblocks(0, 11.7, 1.2, 11.6, 3.5, 8.7, storm, over=.5) + gablet(4.4, 8.1, .9, 7.0, 3.4, 5.8, 7.75, pearl, storm, over=.6, out=.75) + flank(((11.7, 1.2), (11.7, 11.6)), 3.6, 7.0, 4.4, 3.3, 5.7, 7.5, pearl, storm, over=.5, out=.7)
    b += lit(((4.4, .9), (8.1, .9)), [(1.95, 1.55, 3.75, 5.8, 2)], "#2f3236") + [slab(4.0, 8.25, .0, .95, 3.4, 3.62, "#c9c6c2"), on(((4.4, .9), (8.1, .9)), .1, .95, 3.75, 4.35, "#e4e2de", out=.4), dish(4.95, .48, 4.05, .22, color="#4a4c4e")[0]] + leaf(M, 2.05, 1.15, .6, 2.8, "#5a5f66", "#4a4d52", ((.55, .75, .15, .9),)) + lit(S, [(1.45, 1.3, 1.6, 3.0, 2)], "#2f3236", sill="#4a4c50") + pots(9.2, 10.0, 1.1, 1.45, 3, "#c4503c")
    b += gate_panel(F, 1.2, 3.25, 2.7, "#5a5f64", "#44484c") + [on(M, .9, 1.05, 2.4, 2.75, "#33363a", out=.12), on(M, 3.05, 3.2, 2.4, 2.75, "#33363a", out=.12)] + [slab(4.25, 8.05, -.35 - .35 * k, .95, 0, .55 - .18 * k, "#b0a99a") for k in range(3)] + lit(L, [(3.0, 1.2, 1.5, 2.8, 2)], "#2f3236") + lit(((11.7, 1.2), (11.7, 8.2)), [(4.1, 1.2, 4.1, 5.5, 2), (2.0, 1.2, 1.3, 2.8, 2)], "#2f3236") + stack(9.0, 5.4, 6.0, 9.2, "#5c5a58", .85, .6, pattern="brick") + foot((F, S, L, M), .22, "#8a8886")
    b += lane((-2.4, -7.7), (.2, -7.6), "slats", "#3f454c", None, None, 1.6, 2.6) + lane((4.8, -7.5), (6.2, -7.5), "slats", "#3f454c", "#3f454c", None, 1.65, 1.4, wide=.14) + lane((6.4, -7.5), (16.2, -5.9), "slats", "#3f454c", None, ("#a39c90", .35), 1.65, 2.5) + lane((14.6, -5.6), (14.9, 10.5), "slats", "#3f454c", None, None, 1.5, 2.7) + thujas(-2.6, 0, -1.0, 2.0, 4, wide=.8) + [slab(12.4, 15.0, 12.5, 16.5, 0, .1, "#8f8d8a"), sheet(12.2, 15.2, 12.3, 16.7, 2.6, 3.4, storm, over=.1)] + [slab(t, t + .14, d, d + .14, .1, 2.7, "#6a5a4a") for t in (12.4, 14.8) for d in (12.5, 16.3)]
    sep("1106005783", "Jasny dom z oknem w ganku, ul. Glinki 24", "a pale new house whose graphite roof slides down on the left over the garage: a tall gable with one high window stands over the entrance, a ledge under it, beige steps to a grey door between two lamps, a dark brick chimney; a long fence of level anthracite boards.",
        [22.9530618, 53.8471247], 11.8, 11.8, colors(pearl, storm, "#2f3236", "#8a8886", chimney="#5c5a58"), 3.35, b, cap=[1.4, 11.4, 1.4, 11.4], seen="the front and part of the right side")
    # 26
    peach, storm, amber, bark = "#e2d2b5", "#465058", "#b56f3e", "#4a342c"
    F, G, R, L = ((.9, 0), (9.8, 0)), ((9.8, .6), (13.1, .6)), ((13.1, .6), (13.1, 8.5)), ((.9, 9.0), (.9, 0))
    b = saddle(.9, 9.8, 0, 4.5, 9.0, 4.45, 8.4, 4.45, 4.0, peach, storm, .55, (.75, .1)) + saddle(9.8, 13.1, .6, 4.5, 8.5, 4.0, 7.2, 4.0, 3.6, peach, storm, .55, (0, .6)) + gablet(4.1, 7.0, -.5, 4.2, 3.75, 6.05, 7.55, peach, storm, over=.6, out=.75)
    P = ((4.1, -.5), (7.0, -.5))
    b += lit(P, [(1.45, 1.5, 4.0, 5.8, 3)], "#6a4232", glass="#a9b0b0") + [slab(3.9, 7.2, -1.6, -.5, 3.5, 3.75, "#d9cdb8")] + grid(((3.95, -1.55), (7.15, -1.55)), 0, 3.2, 3.75, .95, "boards", "#c5c8ca") + [q for ln in (((3.95, -.55), (3.95, -1.55)), ((7.15, -1.55), (7.15, -.55))) for q in grid(ln, 0, 1.0, 3.75, .95, "boards", "#c5c8ca")] + [q for t in (4.15, 6.9) for q in (slab(t - .17, t + .17, -1.45, -1.11, .4, 3.5, "#e8dfcb"), slab(t - .24, t + .24, -1.52, -1.04, 3.3, 3.5, "#d5c9b2"), slab(t - .24, t + .24, -1.52, -1.04, .3, .55, "#d5c9b2"))]
    b += rubble(F, 3.1, 6.2, .3, 3.5, "#b5a48c", ("#c9bba5", "#bfae96", "#d5c8b4"), out=.012) + leaf(F, 4.55, 1.0, .55, 2.75, "#6a4230", "#5a3626", ((.25, .75, .55, .92),)) + [slab(3.8, 7.3, -1.7, 0, 0, .3, "#6a6866"), slab(4.4, 6.6, -1.4, 0, .3, .52, "#6a6866")]
    b += [q for a, z in ((.02, 1.45), (2.65, 3.1), (7.3, 8.85)) for q in [on(F, a, z, 1.45, 3.05, amber, out=.025)] + joints(F, a, z, [1.95, 2.5], peach, out=.035, high=.05)] + lit(F, [(2.05, 1.05, 1.75, 3.05, 2), (6.75, 1.05, 1.75, 3.05, 2)], "#6a4232", case=bark, wide=.05) + [on(G, .35, 2.75, .05, 2.5, "#6a4a3a", out=.05), on(G, .45, 2.65, .05, 1.75, "#3a302c", out=.06), on(G, 1.4, 1.65, 2.85, 3.0, "#33363a", out=.14)]
    b += [on(R, 2.3, 5.6, .7, 5.6, amber, out=.025)] + joints(R, 2.3, 5.6, [1.4, 2.1, 2.8, 3.5, 4.2, 4.9], peach, out=.035, high=.05) + lit(L, [(6.6, 1.2, 1.5, 2.9, 2), (4.5, 1.2, 4.6, 5.9, 2)], "#6a4232", case=bark, wide=.05) + skylight(8.1, 2.3, (0, 4.45), (4.5, 8.4)) + skylight(11.5, 2.4, (.6, 4.0), (4.5, 7.2)) + stack(8.6, 3.5, 7.0, 9.1, "#4a4c50", .85, .6, pattern="brick") + stack(4.7, 4.8, 7.9, 8.9, "#4a4c50", .7, .6, pattern="brick") + foot((F, G, L, R), .3, "#5a4c44") + [slab(9.6, 9.75, -.15, -.02, .1, 4.0, storm), slab(.95, 1.08, -.15, -.02, .1, 4.0, storm)] + dish(8.6, 3.2, 9.4, .3)
    b += [q for a, z in ((-6.0, 2.6), (4.2, 8.8), (13.6, 18.0)) for p in [((a, -5.75 - .03 * a), (z, -5.75 - .03 * z))] for q in lane(*p, "iron", "#4a4f55", "#bab6ad", ("#bab6ad", .7), 1.45, 3.1, wide=.55, cap="#7a7672") + bows(*p, "#4a4f55", gap=3.1, high=1.36, rise=-.2, two=False)] + lane((2.8, -5.9), (4.0, -5.9), "iron", "#4a4f55", None, None, 1.45, 1.2) + [q for k in range(7) for q in cypress(14.6, -3.6 + 1.5 * k, 1.1, 2.7, ("#5f8038", "#6d8c42", "#527030"))] + clump(6.6, -3.0, 2.4, 1.3, "#7a9440", "#a5b050") + thujas(-1.8, .2, -.6, 2.1, 3, wide=.8)
    sep("1106005784", "Kremowy dom z pomarańczowymi pasami, ul. Glinki 26", "a cream house under graphite tiles, its gable with a steel-railed balcony standing on two round columns before an entrance faced in pale stone: bands of orange-brown panels run between the windows and rise up the garage end; pale split-stone piers with iron fields that dip in the middle.",
        [22.9528165, 53.8470440], 13.1, 9.0, colors(peach, storm, "#6a4232", "#5a4c44", chimney="#4a4c50"), 4.0, b, cap=[1.1, 9.6, .2, 8.8], low=[(9.82, 14, -1, 10, 3.65), (-1, .88, 0, 9, 3.6)], seen="the front and the garage end")
    # 28
    butter, slate, bark, chili = "#ebe2ba", "#3f464d", "#5a3426", "#a5483c"
    F, L, R = wall(10.6), left(9.4), side(10.6, 9.4)
    b = saddle(0, 10.6, 0, 4.7, 9.4, 4.45, 8.35, 4.45, 4.0, butter, slate, .55, (.8, .75)) + gablet(3.6, 6.6, -.15, 4.2, 3.7, 6.0, 7.5, butter, slate, over=.75, out=.9)
    P = ((3.6, -.15), (6.6, -.15))
    b += [on(P, .85, 2.15, 4.0, 5.6, bark, out=.03), face(P, [(.85, 5.6), (2.15, 5.6), (1.95, 5.95), (1.5, 6.1), (1.05, 5.95)], bark, out=.03)] + lit(P, [(1.5, 1.1, 4.05, 5.55, 2)], bark, out=.03, glass="#8a949a") + [face(P, [(1.0, 5.65), (2.0, 5.65), (1.85, 5.88), (1.5, 6.0), (1.15, 5.88)], "#8a949a", out=.06)]
    b += [slab(a, z, d, -.1, 3.45, 3.75, "#e6e0cc") for a, z, d in ((3.5, 6.7, -.75), (3.75, 6.45, -1.15), (4.2, 6.0, -1.45))] + [q for p0, p1 in (((3.5, -.2), (3.55, -.75)), ((3.55, -.75), (4.15, -1.35)), ((4.15, -1.35), (6.05, -1.35)), ((6.05, -1.35), (6.65, -.75)), ((6.65, -.75), (6.7, -.2))) for q in grid((p0, p1), 0, ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5, 3.75, 1.0, "iron", "#4a3a30")] + [on(((4.2, -1.36), (6.0, -1.36)), .2, 1.6, 3.95, 4.65, "#3f5a9a", out=.03)]
    b += [slab(t - .15, t + .15, -1.05, -.75, .1, 3.45, "#e2dcc6") for t in (4.0, 6.2)] + leaf(F, 5.1, 1.0, .5, 2.65, "#7a4630", bark, ((.25, .75, .5, .85),)) + [face(F, [(4.5, 2.74), (5.7, 2.74), (5.5, 3.05), (5.1, 3.18), (4.7, 3.05)], bark, out=.04), slab(3.9, 6.3, -1.3, 0, 0, .25, "#a59c8c"), slab(4.2, 6.0, -.9, 0, .25, .48, "#a59c8c")] + lit(F, [(1.36, .7, 1.95, 3.3, 1), (2.49, .7, 1.95, 3.3, 1), (7.59, .7, 1.95, 3.3, 1), (8.77, .7, 1.95, 3.3, 1)], bark, case=bark, wide=.05, sill=bark, glass="#8f9a9e")
    b += [slab(7.9, 8.65, 2.75, 3.3, 6.0, 8.85, chili, pattern="brick"), slab(7.8, 8.75, 2.65, 3.4, 8.85, 9.0, "#6a4a40"), slab(3.0, 3.6, 5.0, 5.6, 7.6, 9.1, chili, pattern="brick"), slab(2.95, 3.65, 4.95, 5.65, 9.1, 9.2, "#6a4a40")] + dish(3.35, -.35, 4.95, .42, color="#e4e4e2") + foot((F, L, R), .3, "#8a7a66") + [slab(.05, .17, -.14, -.02, .1, 4.0, bark), slab(10.42, 10.54, -.14, -.02, .1, 4.0, bark)] + lit(L, [(2.8, 1.1, 1.8, 3.2, 2), (6.4, 1.1, 1.8, 3.2, 2), (3.7, 1.1, 4.9, 6.2, 2), (5.8, 1.1, 4.9, 6.2, 2)], bark, sill=bark) + lit(R, [(3.7, 1.1, 4.9, 6.2, 2), (5.8, 1.1, 4.9, 6.2, 2)], bark, sill=bark)
    plank = "#7a3a2a"
    b += [body([(10.65, 2.5), (14.3, 2.3), (14.3, 2.75), (10.65, 3.75)], .4, .55, plank, pattern="timber"), slab(10.65, 11.0, .4, .55, .1, 2.5, plank, pattern="timber"), slab(13.95, 14.3, .4, .55, .1, 2.4, plank, pattern="timber"), sheet(10.6, 14.7, .0, 7.2, 3.78, 2.72, slate, axis="t", over=.08), slab(14.2, 14.3, .5, 7.0, .1, 2.7, plank), slab(10.9, 14.0, 4.6, 5.4, .1, 1.9, "#b08a58"), slab(10.7, 14.25, 6.9, 7.0, .1, 2.8, "#4a3a30"), face(((10.6, .38), (14.4, .38)), [(.35, 2.1), (.5, 2.5), (.35, 2.7)], plank, out=.02)] + [on(((10.9, 4.58), (14.0, 4.58)), .1 + .31 * k, .32 + .31 * k, .2 + .32 * j, .42 + .32 * j, ("#c9a06a", "#a87c4a")[(k + j) % 2], out=.03) for k in range(9) for j in range(5)]
    b += [q for p0, p1, g in (((.1, -3.8), (2.4, -6.1), 3.2), ((2.5, -6.1), (4.9, -6.4), 2.4), ((6.2, -6.3), (10.0, -5.95), 1.9)) for q in lane(p0, p1, "iron", "#5a3a30", "#c2b08e", ("#c2b08e", .75), 1.5, g, wide=.5, cap="#6a625a") + bows(p0, p1, "#5a3a30", gap=g, low=.85, high=1.4, rise=.22)] + lane((5.0, -6.4), (6.1, -6.3), "iron", "#5a3a30", None, None, 1.7, 1.1)
    b += lane((-.6, 8.0), (0, -3.7), "iron", "#5a3a30", "#c2b08e", ("#c2b08e", .5), 1.4, 2.9, wide=.45, cap="#6a625a") + clump(-.9, -3.0, 2.2, 2.3, "#5f7e3a", "#6d8c44") + [q for t, d in ((1.6, -4.0), (3.6, -4.8), (9.6, -4.2)) for q in clump(t, d, 1.1, .8, "#7a98a0", "#6a8890")] + clump(8.0, -4.2, .9, .9, "#4d6e34") + [q for t in (1.2, 3.2, 7.6, 9.2) for q in clump(t, -7.4, .9, .45, "#a5a848", "#8a8a3c")]
    sep("1106005777", "Kremowy dom z półokrągłym balkonem, ul. Glinki 28", "a cream house under graphite tiles: over the entrance a rounded balcony with bellied iron bars on two columns, behind it an arched window under a wide gable, slim paired windows in brown frames, two tall red chimneys, and at the end a boarded wood store whose arch is stacked with split logs; a fence of sand-coloured stone with brown iron curves.",
        [22.9524934, 53.8469505], 10.6, 9.4, colors(butter, slate, bark, "#8a7a66", chimney=chili), 4.0, b, seen="the front, the wood store and part of the left end")


DATES.update({
    "440236499": (2018, 2024, "new house on the place of an old outbuilding"),
    "440236466": (1965, 1980, "two-storey cube house in bare render"),
    "440236376": (2014, 2021, "new house on the plot of an older cottage, larger than the mapped outline"),
    "440237191": (1930, 1960, "timber house by the road, clad and roofed anew, with a wide dormer"),
    "440236275": (1975, 1990, "two-storey house with a timber balcony added over a bay"),
    "440236240": (1955, 1975, "house with a long lean-to, its blind back to the road"),
    "440236296": (1965, 1980, "two-storey cube house"),
    "440522077": (1970, 1990, "house with a timber veranda and a roofed balcony added later"),
    "440522114": (1985, 2000, "tall house with its gable to the road and a high base"),
})


def mysliwska(street):
    """Myśliwska on both sides of the crossing with Waryńskiego."""
    sep, jul = houses(street("ulica Myśliwska", "2024-09")), houses(street("ulica Myśliwska", "2012-07"))
    # 1a: a new house where the map has the old outbuilding
    snow, petrol, gun = "#eeeeec", "#4e6470", "#4a4f55"
    F, L, R = ((4.0, .5), (14.0, .5)), ((4.0, 9.0), (4.0, .5)), ((14.0, .5), (14.0, 9.0))
    b = [slab(4.0, 14.0, .5, 9.0, 0, 3.7, snow)] + saddle(4.0, 14.0, .5, 4.75, 9.0, 3.9, 7.5, 3.9, 3.5, snow, petrol, .55, (.5, .5)) + gablet(5.5, 7.3, 1.75, 4.8, 4.4, 5.75, 6.6, snow, petrol, over=.45, out=.55) + gablet(10.6, 12.4, 1.75, 4.8, 4.4, 5.75, 6.6, snow, petrol, over=.45, out=.55)
    b += lit(((5.5, 1.75), (7.3, 1.75)), [(.9, .85, 4.7, 5.7, 1)], gun) + lit(((10.6, 1.75), (12.4, 1.75)), [(.9, .85, 4.7, 5.7, 1)], gun) + lit(F, [(2.1, .95, 1.2, 2.7, 1), (8.1, .95, 1.2, 2.7, 1)], gun, sill=gun) + leaf(F, 5.0, 1.0, .4, 2.6, gun, None, ((.4, .6, .1, .9),)) + lit(L, [(6.6, .75, 1.2, 2.65, 1), (2.05, .75, 1.2, 2.7, 1), (3.9, .75, 3.9, 5.3, 1)], gun, sill=gun) + lit(R, [(2.4, 1.2, 1.2, 2.6, 2), (5.8, 1.2, 1.2, 2.6, 2), (4.2, .75, 3.9, 5.3, 1)], gun, sill=gun)
    b += [body([(7.9, 2.95), (10.3, 2.95), (9.1, 4.2)], -1.2, 1.4, snow), pitch(7.4, 2.6, 9.1, 4.35, -1.65, 2.0, petrol), pitch(9.1, 4.35, 10.8, 2.6, -1.65, 2.0, petrol), slab(7.8, 10.5, -1.4, .5, 0, .38, "#a5a298")] + [slab(t - .13, t + .13, -1.2, -.94, .38, 3.0, "#dcdcd8") for t in (8.0, 10.2)] + pots(8.3, 8.8, -.9, .38, 1, "#c45a7a") + pots(9.5, 10.0, -1.0, .38, 1, "#d58a3a")
    b += foot((F, L, R), .38, "#6a6d70") + [slab(t - .05, t + .05, .36, .48, .1, 3.5, petrol) for t in (4.1, 7.4, 10.9, 13.9)] + [slab(2.6, 3.9, -.9, -.2, 0, 1.0, "#4a6a48")]
    ROCK, STONES = "#a5a8ab", ("#b9bbbd", "#8f9397", "#cfd0d1", "#7f8488")
    at = lambda s: (3.0 + s, -4.4 - .02 * s)  # noqa: E731
    b += [q for a, z, g, base in ((0, .6, .6, .3), (3.4, 6.4, 3.0, .5), (7.0, 13.0, 3.0, .5)) for q in lane(at(a), at(z), "none", ROCK, ROCK, (ROCK, base), 1.55, g, wide=.6, stone=STONES, cap="#c5c7c8")] + net((3.0, 10.0), (2.9, -4.2), "#7a7d80", high=1.3, gap=2.8)
    sep("440236499", "Nowy biały dom z dwiema lukarnami, ul. Myśliwska", "a small new white house under blue-grey metal tiles: two gabled dormers and between them a gabled porch on two round columns, single upright windows in graphite frames, a gable wall with one window above two; piers and a low wall of marbled grey block, still without its rails. The map still has the long outbuilding that stood beside it; the walls follow the GUGiK surface model and the photograph.",
        [23.0005810, 53.8363204], 4.1, 12.1, colors(snow, petrol, gun, "#6a6d70"), .3, b, cap=[.1, .3, .1, .3], low=[(-1, 5, -1, 13, .05)], seen="the left end and the front")
    # 13
    drab, red, lead = "#8f8877", "#8a4238", "#a5a8a8"
    F, L, R = wall(9.2), left(8.5), side(9.2, 8.5)
    b = villa(0, 9.2, 0, 8.5, 8.1, 9.7, "#8f9698", over=.55) + [slab(.02, 9.18, .02, 8.48, 7.8, 8.05, drab), slab(-.5, 9.7, -.62, -.55, 7.85, 8.05, red), slab(-.45, 9.65, -.5, -.02, 7.72, 7.84, "#c5c8c6")] + stack(6.2, 3.6, 9.0, 10.6, "#b5a894", 1.1, .6)
    b += lit(F, [(2.65, 1.9, 5.17, 6.48, 2), (7.1, 1.4, 5.19, 6.49, 2), (2.26, 1.07, 2.45, 3.72, 2), (7.1, 1.4, 2.45, 3.74, 2)], WHITE, sill="#5a4a44") + leaf(F, 3.22, .76, 1.5, 3.72, WHITE, None, ((.15, .85, .45, .95),)) + lit(F, [(5.03, .6, 7.15, 7.55, 1)], "#a5785a")
    b += [slab(-1.3, 5.0, -1.5, 0, 0, 1.4, "#9a9486")] + grid(((-1.25, -1.45), (4.9, -1.45)), 0, 6.1, 1.4, .8, "iron", "#a5483c") + grid(((-1.25, 0), (-1.25, -1.45)), 0, 1.4, 1.4, .8, "iron", "#a5483c") + flight(6.9, 5.0, 0, 1.38, -1.45, -.4, "#9a9486", 6, "#a5483c")
    b += [slab(t - .05, t + .05, -.14, -.03, .1, 7.8, red) for t in (.12, 8.6)] + [on(F, .75, 1.05, 3.4, 3.75, "#4a5a78", out=.03), slab(8.0, 8.05, -.5, -.45, 6.8, 8.3, "#8a8a8a"), slab(7.6, 8.5, -.5, -.46, 7.4, 7.45, "#8a8a8a")] + dish(.35, -.05, 4.8, .4) + foot((F, L, R), .7, "#a5a096")
    b += lit(L, [(2.6, 1.3, 5.17, 6.48, 2), (6.0, 1.3, 5.17, 6.48, 2), (2.6, 1.3, 2.45, 3.74, 2)], WHITE) + lit(R, [(2.6, 1.3, 5.17, 6.48, 2), (6.0, 1.3, 5.17, 6.48, 2), (4.4, 1.0, 2.45, 3.74, 2)], WHITE)
    b += net((-.2, -4.0), (14.6, -3.4), "#8a4238", high=1.35, gap=2.7, base=("#a5a096", .12)) + lane((-3.8, -1.0), (-.3, -4.0), "iron", "#8a4238", None, None, 1.4, 1.7) + clump(1.8, -2.6, 2.0, 1.4, "#c49a34", "#7a8c3c") + clump(4.2, -2.4, 2.4, 1.3, "#5f7e3a", "#6d8c44") + clump(6.0, -2.9, 1.5, 1.5, "#6d8c3c") + clump(8.6, -2.0, 2.6, 3.6, "#5a7a3a", "#6a8440") + clump(10.9, -2.2, 2.6, 3.2, "#8a7a3c", "#6d8040") + clump(13.2, -2.0, 2.6, 2.0, "#8a9c3c", "#7a9040")
    sep("440236466", "Szary dom-kostka z ceglastą balustradą, ul. Myśliwska 13", "a two-storey cube house in bare grey-brown render, cables hung across the front: white windows, a landing along the wall with a brick-red railing and side steps, red gutters under a flat hipped roof; a wire fence overgrown with shrubs.",
        [23.0017374, 53.8370781], 9.2, 8.5, colors(drab, "#8f9698", WHITE, "#a5a096", chimney="#b5a894"), 7.75, b, seen="the front")
    # 14
    dove, coal, pine = "#b0b0b0", "#4a4e55", "#a5642e"
    F, R, L = ((-.95, 2.0), (6.05, 2.0)), ((6.05, 2.0), (6.05, 11.3)), ((-.95, 11.3), (-.95, 2.0))
    b = [slab(-.95, 6.05, 2.0, 11.3, .4, 4.0, dove)] + gabled(6.05, 11.3, (5.35, 5.05), (2.15, 8.35), dove, coal, base=3.9, front=2.0, t0=-.95, over=.85, out=.75, back=.3) + [slab(-.97, 6.07, 1.98, 11.32, -.1, .55, "#4f5358")]
    b += lit(F, [(2.42, .85, 4.65, 5.85, 2), (4.52, .85, 4.65, 5.85, 2)], pine, sill="#4a4e55") + leaf(F, 3.2, .85, .95, 2.95, pine, "#4a4e55") + [on(F, 3.42, 3.55, 1.1, 2.9, "#26282c", out=.075), on(F, 5.9, 6.2, 4.3, 4.65, "#3a3a3a", out=.03)] + lit(F, [(6.25, 1.35, 1.95, 3.35, 2)], pine) + lit(R, [(.45, .8, 1.95, 3.35, 1), (4.0, 1.2, 1.9, 3.2, 2), (7.0, 1.2, 1.9, 3.2, 2)], pine) + [on(F, 5.4, 7.05, 1.8, 1.9, "#4a4e55", out=.12)]
    b += [on(F, 2.45, 2.62, 2.6, 2.85, "#2f3032", out=.12), on(F, 3.98, 4.15, 2.6, 2.85, "#2f3032", out=.12)] + [slab(1.1 - .3 * k, 4.3 + .3 * k, .9 - .3 * k, 2.0, -.1, .9 - .28 * k, "#a5a298") for k in range(3)] + [slab(-.6, 1.0, 1.3, 1.95, 0, 1.05, "#a5a5a0", pattern="brick")] + pots(-.5, .9, 1.6, 1.05, 5, "#a53a4a")
    b += lit(L, [(6.6, 1.1, 1.6, 3.0, 2)], pine) + [on(L, 1.2, 2.0, 2.0, 2.6, "#8f9294", out=.25), on(L, 4.8, 5.5, 1.5, 2.1, "#c5c5c2", out=.04)] + stack(1.0, 4.6, 6.6, 8.5, coal, .9, .8) + stack(.6, 8.6, 6.4, 7.8, coal, .5, .5)
    b += net((-3.6, -1.1), (7.6, -.6), "#4d7a58", high=1.25, gap=2.6, base=("#a09c94", .3)) + lane((7.7, -.6), (8.2, 1.0), "iron", "#4d6a50", None, None, 1.5, 1.5) + clump(9.0, 9.6, 3.0, 3.0, "#7a9a4c", "#6d8c44")
    sep("440236376", "Szary dom z narożnym oknem, ul. Myśliwska 14", "a new house in smooth grey render under a steep graphite roof with deep eaves: its gable to the road has two windows and a door in orange-brown timber, a window turns the corner; broad steps of grey stone, green mesh before a lawn. The map still has the older cottage; the walls follow the GUGiK surface model and the photograph.",
        [23.0018639, 53.8369549], 8.3, 10.3, colors(dove, coal, pine, "#4f5358", chimney=coal), .4, b, cap=[2.7, 5.3, .2, 10.1], low=[(-1, 9, -1, 11, .05)], seen="the front and the left side")
    # 16
    slate, tin, bone = "#6f757c", "#5f666c", "#d9d5c8"
    F, D, R, L = wall(13.2), ((2.6, 1.3), (8.2, 1.3)), side(13.2, 9.5), left(11.0)
    b = grained(saddle(0, 13.2, 0, 3.5, 11.0, 2.6, 6.5, 2.4, 2.2, slate, tin, .35, (.2, .3)), slate, "timber") + seams(-.1, 13.4, -.3, 3.5, 2.25, 6.5, "#4e555b", .33) + grained(lid(2.6, 8.2, 1.3, 4.2, 5.75, 6.45, slate, "#4e555b", base=3.4), slate, "timber")
    b += lit(D, [(2.0, 1.6, 4.0, 5.3, 2), (3.95, 1.6, 4.0, 5.3, 2)], WHITE, case=bone, wide=.07) + lit(F, [(4.5, .95, 1.0, 2.3, 2), (7.1, .95, 1.0, 2.3, 2), (9.82, .95, 1.0, 2.3, 2)], WHITE, case=bone, wide=.1, sill="#33363a") + [on(F, 0, 13.2, 2.38, 2.5, "#3a3e42", out=.36)] + foot((F, R, L), .22, "#2f3032")
    b += [slab(12.95, 13.05, -.14, -.03, .1, 2.4, "#33363a"), slab(2.45, 2.55, 1.1, 1.2, 3.3, 5.6, "#33363a"), on(F, 12.5, 12.8, 1.35, 1.7, "#5a3a34", out=.1)] + stack(7.4, 3.8, 6.2, 7.5, "#4e5258", .55, .5) + lit(R, [(2.6, .9, 1.0, 2.2, 2), (3.6, .9, 3.8, 4.9, 2)], WHITE, case=bone, wide=.08) + lit(L, [(6.0, .9, 1.0, 2.2, 2)], WHITE, case=bone, wide=.08)
    b += lane((-3.0, -2.3), (12.3, -2.6), "pales", "#7a4030", None, ("#a09c94", .1), 1.05, 2.6) + lane((12.5, -2.6), (17.4, -1.7), "pales", "#7a4030", None, None, 1.15, 2.4) + lane((13.9, 6.5), (13.6, -2.2), "pales", "#7a4030", None, None, 1.05, 2.4)
    sep("440237191", "Szary drewniany dom z długą lukarną, ul. Myśliwska 16", "a low timber house close to the road, its level boards painted slate grey under a steep sheet roof: a long dormer under a single slope with two pairs of windows, white windows in pale surrounds with black sills; brown pales.",
        [23.0020792, 53.8370786], 13.2, 11.0, colors(slate, tin, WHITE, "#2f3032", chimney="#4e5258"), 2.35, b, walls="timber", seen="the front")
    # 18
    straw, wine, tar, white = "#e0cf96", "#6e3c34", "#3a2c28", "#dddcd6"
    F, M, S, L, R = wall(4.3), ((4.3, 1.4), (8.9, 1.4)), ((4.3, 0), (4.3, 1.4)), left(9.4), ((8.9, 1.4), (8.9, 9.4))
    b = saddle(0, 8.9, 1.4, 5.4, 9.4, 7.0, 9.0, 7.0, 6.6, straw, wine, .55, (.5, .7)) + [slab(.02, 4.28, .02, 1.6, 3.4, 3.62, straw)] + gablet(4.0, 7.0, 2.3, 5.4, 6.9, 8.2, 9.15, straw, wine, over=.35, out=.45) + lit(((4.0, 2.3), (7.0, 2.3)), [(1.5, 1.7, 7.65, 8.45, 2)], WHITE, case=white)
    G = ((0, -.15), (4.3, -.15))
    b += [slab(-.15, 4.45, -.3, 1.4, 3.55, 3.75, wine)] + crossrail(G, .05, 4.25, 3.75, 1.0, tar, 3) + crossrail(((.05, 1.3), (.05, -.15)), 0, 1.4, 3.75, 1.0, tar, 1) + crossrail(((4.25, -.15), (4.25, 1.3)), 0, 1.4, 3.75, 1.0, tar, 1) + [slab(t - .08, t + .08, -.22, -.06, 3.75, 6.25, tar) for t in (.08, 1.45, 2.85, 4.22)]
    b += [face(G, [(t, 5.75), (t + s * .45, 6.2), (t + s * .45, 6.3), (t, 5.95)][::s], tar, out=.04) for t, s in ((.16, 1), (1.37, -1), (1.53, 1), (2.77, -1), (2.93, 1), (4.14, -1))] + [face(((0, -.3), (4.3, -.3)), [(-.2, 6.25), (4.5, 6.25), (2.15, 7.75)], tar, out=.03, pattern="timber"), pitch(-.75, 5.9, 2.15, 7.85, -.75, 3.6, wine), pitch(2.15, 7.85, 5.05, 5.9, -.75, 3.6, wine)]
    b += lit(F, [(2.22, 2.0, 1.92, 3.35, 3)], WHITE, case=white, wide=.16) + lit(M, [(1.99, 1.35, 4.62, 6.0, 2), (2.05, 1.3, 1.95, 3.3, 2)], WHITE, case=white, wide=.14) + leaf(((0, 1.4), (4.3, 1.4)), 2.25, 1.4, 3.75, 5.85, WHITE, white, ((.06, .47, .08, .94), (.53, .94, .08, .94)))
    b += [on(F, 0, .32, 0, 3.55, wine, out=.03), on(F, 3.98, 4.3, 0, 3.55, wine, out=.03), on(M, 4.3, 4.6, 0, 6.95, wine, out=.03), on(L, 7.7, 8.0, 0, 6.95, wine, out=.03)] + foot((F, S, M, L, R), 1.05, wine) + leaf(S, .75, .9, 1.05, 3.1, "#4a3028", tar) + [on(M, 4.15 - .5, 4.15 - .15, 3.3, 3.6, "#2f2a28", out=.03), on(((4.3, 1.4), (8.9, 1.4)), .25, 1.0, 3.0, 3.55, "#e4e4e0", out=.3)]
    b += [slab(4.3, 5.9, .2, 1.4, .8, 1.05, "#5a4038"), slab(4.35, 5.85, .25, 1.38, 0, .8, "#4a3a36")] + flight(7.5, 5.9, 0, 1.03, .25, 1.4, "#8a6a5a", 5, tar) + crossrail(((4.35, .22), (5.9, .22)), 0, 1.5, 1.05, .95, tar, 2) + pots(4.6, 5.8, .15, 1.95, 2, "#c4323a")
    b += lit(L, [(3.0, 1.3, 4.6, 6.0, 2), (6.0, 1.3, 4.6, 6.0, 2), (3.0, 1.3, 1.95, 3.3, 2)], WHITE, case=white) + lit(R, [(2.4, 1.3, 4.6, 6.0, 2), (5.6, 1.3, 4.6, 6.0, 2)], WHITE, case=white) + [sheet(9.0, 13.2, 3.0, 8.5, 2.95, 2.75, "#a5aaac", axis="t", over=.1)] + [slab(t, t + .14, d, d + .14, 0, 2.85, wine) for t in (10.4, 13.0) for d in (3.1, 8.2)]
    b += lane((-5.6, -3.6), (-1.6, -3.7), "iron", "#2f3032", "#3f3432", None, 1.25, 4.0, wide=.3) + lane((-1.4, -3.7), (12.6, -3.9), "iron", "#2f3032", None, ("#a09c94", .1), 1.25, 3.4) + clump(-.4, -2.2, 1.0, 1.1, "#7a9a40", "#8aa84c") + clump(8.8, -.6, 2.4, 1.2, "#7a9048", "#c43a34") + clump(10.8, -1.6, 1.3, 1.1, "#7a9a40")
    b += [slab(.02, 8.88, 1.42, 9.38, 3.3, 6.75, straw)]
    sep("440236275", "Słomkowy dom z drewnianym balkonem pod własnym dachem, ul. Myśliwska 18", "a straw-yellow house with red-brown corners and base: a bay carries a balcony of dark timber with crossed boards, braced posts and a boarded gable of its own, windows in broad white frames, a gabled dormer above, a side flight of steps with the same crossed railing.",
        [23.0023508, 53.8372544], 8.9, 10.9, colors(straw, wine, WHITE, wine, chimney=wine), 3.4, b, low=[(3.6, 7.5, 9.42, 11, 2.6)], seen="the front")
    # the grey back of the workshop yard
    ash, blue = "#a8a294", "#5f6a74"
    F, L = ((0, 0), (11.5, 0)), ((1.5, 8.0), (1.5, 0))
    b = [body([(1.5, 2.2), (11.5, 2.2), (11.5, 3.4), (4.75, 5.85), (1.5, 3.1)], 0, 2.5, ash), body([(1.5, 2.2), (7.6, 2.2), (7.6, 3.2), (4.75, 5.85), (1.5, 3.1)], 2.5, 8.0, ash), pitch(1.1, 2.78, 4.75, 5.87, -.15, 8.2, blue, .08), pitch(4.75, 5.87, 11.7, 3.35, -.15, 2.6, blue, .08), pitch(4.75, 5.87, 7.9, 2.95, 2.6, 8.2, blue, .08)]
    b += [on(F, 1.5, 11.5, 2.2, 2.35, "#a09a8c", out=.012), on(F, 3.4, 6.6, .1, 2.35, "#968f80", out=.015), face(F, [(4.2, 5.2), (5.3, 5.2), (4.75, 5.8)], "#8a8f92", out=.02, pattern="timber_upright")] + lit(F, [(4.95, .65, 3.55, 4.5, 1)], "#c9c5b8") + [on(F, 8.0, 8.2, 2.0, 2.2, "#3f3d3a", out=.02), on(F, 11.0, 11.3, 2.65, 2.85, "#7a5a44", out=.02), on(F, 8.9, 9.1, 1.0, 1.12, "#5a5650", out=.06)] + lit(L, [(3.0, 1.0, 1.0, 2.2, 2), (6.0, 1.0, 1.0, 2.2, 2)], WHITE)
    b += stack(6.1, 1.6, 5.1, 6.4, "#6a5a50", .55, .5, pattern="brick") + [slab(.0, 1.5, 2.7, 5.4, 0, 2.3, "#968f80"), sheet(-.1, 1.5, 2.6, 5.5, 2.35, 2.7, blue, axis="t", over=.05, thick=.07)]
    b += lane((-3.6, -4.3), (13.0, -3.9), "iron", "#2f3032", None, ("#a09c94", .1), 1.3, 3.4) + bows((-3.6, -4.3), (13.0, -3.9), "#2f3032", gap=3.4, high=1.2, rise=.18, two=False) + [q for t, d, y in ((3.0, -.9, 3.0), (10.2, -.9, 2.8), (11.6, -.8, 2.6)) for q in cypress(t, d, 1.0, y, ("#4d6e34", "#5a7a3c", "#43602c"))] + [q for t, w, c in ((.2, 2.4, "#c4502c"), (3.6, 1.8, "#c4502c"), (7.8, 2.6, "#c4442c"), (12.0, 1.8, "#c4502c"), (10.6, 1.8, "#d5c5a5")) for q in clump(t, -2.9, w, 1.5, c, "#6d8040")] + clump(-1.6, -2.6, 2.6, 2.0, "#6d8040", "#7a9048")
    sep("440236240", "Szary dom odwrócony tyłem do ulicy, ul. Myśliwska", "the rendered back of a low house and its long lean-to under one lop-sided gable, with a single small window high up; the wall is patched in several greys, thujas and rows of flowering quince stand before it behind a bowed iron fence. The advertising boards on the wall are left out.",
        [23.0026313, 53.8374060], 11.5, 8.0, colors(ash, blue, WHITE, "#8f897c", chimney="#6a5a50"), 2.3, b, cap=[1.7, 11.3, .2, 2.3], low=[(-1, 1.48, -1, 9, .05)], seen="the side of the road")
    # 17
    stone, plum, brick, chalk = "#85837a", "#8a5a5e", "#a5563c", "#d5d2ca"
    F, B, L, R = ((4.5, 0), (9.5, 0)), ((0, 1.15), (4.5, 1.15)), ((0, 9.5), (0, 1.15)), side(9.5, 9.5)
    b = villa(0, 9.5, 0, 9.5, 7.55, 9.8, "#6a5a54", over=.7) + [slab(.02, 9.48, 1.17, 9.48, 7.1, 7.5, stone), slab(4.52, 9.48, .02, 1.3, 7.1, 7.5, stone), slab(-.65, 10.15, -.72, -.65, 7.05, 7.25, "#3f3a38")] + stack(3.2, 4.4, 8.6, 10.6, brick, 1.3, .7, pattern="brick") + stack(6.6, 5.6, 8.8, 10.0, brick, .6, .6, pattern="brick")
    b += lit(L, [(2.97, 1.1, 4.75, 6.4, 2), (5.83, 1.1, 4.75, 6.4, 2), (2.1, .75, 1.85, 3.4, 1), (3.4, .75, 1.85, 3.4, 1)], WHITE, case=chalk, wide=.16) + [on(L, 3.6, 4.2, 6.75, 7.05, "#4d575c", out=.03), on(L, 7.85, 8.35, 1.2, 7.1, plum, out=.03), on(L, 0, 8.35, .85, 1.3, plum, out=.025)] + dish(5.4, .3, 4.2, .42, line=L, color="#4a4d50") + foot((F, B, L, R), .85, "#a5a096") + [on(L, a, a + .6, .35, .65, "#3a3a38", out=.045) for a in (1.6, 4.4, 6.4)]
    b += lit(B, [(2.6, 1.5, 4.75, 6.3, 2), (2.6, 1.5, 1.85, 3.4, 2)], WHITE, case=chalk, wide=.16) + leaf(((4.5, 1.15), (4.5, 0)), .6, .85, .9, 2.9, "#e4e2dc", chalk) + [on(B, 0, .4, 0, 7.1, plum, out=.03), slab(.5, 4.5, -.2, 1.15, .6, .85, "#a59a94")] + flight(-1.2, .5, 0, .85, -.2, 1.0, "#a59a94", 5, "#a5383c") + lit(F, [(2.6, 1.6, 1.85, 3.4, 2)], WHITE, case=chalk, wide=.16) + leaf(F, 2.0, .9, 4.0, 6.2, WHITE, chalk, ((.1, .9, .1, .95),)) + lit(F, [(3.2, 1.2, 4.75, 6.2, 2)], WHITE, case=chalk) + [slab(5.0, 9.4, -1.1, 0, 3.75, 3.95, "#8f8a80")] + grid(((5.05, -1.05), (9.35, -1.05)), 0, 4.3, 3.95, .95, "iron", "#2f3032")
    b += lit(R, [(2.6, 1.3, 4.75, 6.3, 2), (6.4, 1.3, 4.75, 6.3, 2), (4.4, 1.3, 1.85, 3.4, 2)], WHITE, case=chalk) + [slab(4.6, 4.72, -.12, -.02, .1, 7.2, "#4a3f3c")]
    b += lane((-5.6, -3.2), (-.2, -3.3), "iron", "#b53a40", "#b53a40", None, 1.4, 2.7, wide=.12) + hedge(.4, 11.5, -4.0, 1.4, 0, 1.6, ("#4d6a34", "#5a783c", "#43602c")) + spruce(4.0, -2.2, 5.2, 12.5, "#4a6440") + net((-5.7, 9.0), (-5.7, -3.2), "#7a4a40", high=1.3, gap=2.8)
    jul("440236296", "Szarozielony dom z fioletowym pasem, ul. Myśliwska 17", "a two-storey cube house in dull olive render, bands of old rose round the base and up the corners, windows in broad pale frames, a black dish; steps with a red railing at the recessed corner, a red gate, a clipped hedge and one great spruce that covers most of the front.",
        [23.0029024, 53.8378459], 9.5, 11.7, colors(stone, "#6a5a54", WHITE, "#a5a096", chimney=brick), 7.2, b, cap=[.2, 9.3, 1.4, 9.3], low=[(2.7, 5.8, 9.52, 12, 2.8)], seen="the left side; the front only in parts, behind the spruce")
    # 20
    honey, choco, umber = "#d9b23c", "#5a3a32", "#4a3430"
    F, L, R, U = wall(10.0), left(8.3), side(10.0, 8.3), ((2.9, 1.0), (10.0, 1.0))
    P, Q = ((2.9, -2.2), (10.6, -2.2)), ((2.95, 0), (2.95, -2.2))
    b = saddle(0, 10.0, 0, 4.4, 8.3, 4.95, 7.9, 4.95, 4.6, honey, choco, .5, (.35, .35)) + [slab(2.95, 7.6, 1.0, 4.2, 4.0, 6.7, honey), sheet(2.6, 8.0, -2.4, 4.2, 6.35, 7.15, umber, over=.05)]
    b += lit(F, [(2.2, 1.3, 1.95, 3.4, 2), (5.13, .85, 1.95, 3.4, 1), (7.72, 1.3, 1.95, 3.4, 2)], umber) + leaf(U, 1.6, 1.0, 4.1, 6.1, "#4a3430", None, ((.12, .88, .1, .93),)) + lit(U, [(3.2, 1.4, 4.9, 6.1, 2)], umber) + skylight(2.0, 1.9, (0, 4.95), (4.4, 7.9)) + stack(3.0, 4.5, 7.5, 8.4, "#a5563c", .7, pattern="brick")
    b += [slab(2.8, 10.7, -2.3, .98, 3.8, 4.0, umber), sheet(2.6, 11.0, -2.75, -2.1, 3.68, 3.9, "#8f8a88", over=.05, thick=.06), slab(2.9, 10.6, -2.2, 0, .85, 1.05, umber), slab(3.0, 10.5, -2.1, 0, 0, .85, "#7a5a40", pattern="timber")]
    b += crossrail(P, 0, 7.7, 1.05, 1.0, umber, 5) + crossrail(P, 0, 7.7, 4.0, 1.0, umber, 6) + crossrail(((10.55, -2.2), (10.55, 0)), 0, 2.2, 1.05, 1.0, umber, 2) + crossrail(((10.55, -2.2), (10.55, .9)), 0, 3.0, 4.0, 1.0, umber, 2) + crossrail(((2.95, .9), (2.95, -2.2)), 0, 3.0, 4.0, 1.0, umber, 2) + [slab(t - .08, t + .08, -2.28, -2.12, 0, 3.8, umber) for t in (3.0, 5.6, 8.1, 10.5)] + [slab(t - .08, t + .08, -2.28, -2.12, 4.0, 6.3, umber) for t in (3.0, 7.5)]
    b += flight(1.3, 2.9, 0, 1.03, -1.6, -.3, "#7a5040", 5, umber) + [dict(rect_m=[t - .25, t + .25, -2.3, -1.8], from_m=2.9, to_m=3.3, shape="bush", color="#c4323a", top="#5f7e3a") for t in (3.3, 4.5, 7.2, 9.6)] + foot((F, L, R), .9, "#5a4238") + lit(L, [(2.8, 1.2, 5.3, 6.4, 2), (5.4, 1.2, 1.95, 3.3, 2)], umber) + lit(R, [(2.8, 1.2, 1.95, 3.3, 2), (4.6, 1.2, 5.3, 6.4, 2)], umber) + [slab(.02, .12, -.14, -.03, .1, 4.6, umber)]
    b += lane((-5.2, -4.0), (-1.3, -4.0), "iron", "#3a302e", None, None, 1.4, 2.0) + lane((-1.1, -4.0), (.2, -4.0), "iron", "#3a302e", None, None, 1.4, 1.3) + lane((.4, -4.0), (12.4, -2.7), "iron", "#3a302e", None, ("#a5a298", .3), 1.35, 3.0) + cypress(.7, -1.6, 1.4, 3.6, ("#5f7e3a", "#6d8c44", "#527030")) + cypress(11.4, -1.6, .9, 1.8) + [slab(-5.0, -.6, -3.9, 9.0, 0, .05, "#a5706a")]
    jul("440522077", "Żółty dom z krzyżową balustradą w dwóch poziomach, ul. Myśliwska 20", "a warm yellow house under a brown tiled roof, almost hidden by its own woodwork: a veranda along the front and a balcony over it, both railed with crossed dark boards, hung with flower baskets, and a slanting roof on posts above.",
        [23.0031406, 53.8377742], 10.0, 8.3, colors(honey, choco, umber, "#5a4238", chimney="#a5563c"), 4.8, b, seen="the front and, from Bystra, the left end")
    # 22
    rust, damson, tile, bone = "#b5663c", "#5f3832", "#5a4640", "#d9d2c2"
    F, G, L, R = ((0, 0), (4.9, 0)), ((4.9, .56), (9.1, .66)), ((0, 10.6), (0, 1.2)), ((9.1, .7), (9.1, 10.6))
    y = lambda t: 6.0 + 1.02 * t if t < 5.0 else 11.1 - 1.18 * (t - 5.0)  # noqa: E731
    b = [body([(1.6, 5.1), (4.95, 5.1), (4.95, y(4.95)), (1.6, y(1.6))], 0, 3.0, rust), body([(0, 5.1), (1.6, 5.1), (1.6, y(1.6)), (0, y(0))], 0, 10.6, rust), body([(1.6, 5.1), (9.1, 5.1), (9.1, y(9.1)), (5.0, 11.1), (1.6, y(1.6))], .7, 10.6, rust), pitch(-.8, y(-.8) + .03, 5.0, 11.13, -.7, 10.9, tile), pitch(5.0, 11.13, 9.95, y(9.95) + .03, -.7, 10.9, tile)]
    b += [slab(1.9, 4.95, -.014, .8, 2.9, 5.15, rust), slab(0, .2, 0, .25, 2.95, 5.2, rust), face(((0, 0), (4.9, 0)), [(.2, 5.12), (.2, 4.6), (.5, 4.95), (1.05, 5.1), (1.6, 4.95), (1.9, 4.6), (1.9, 5.12)], rust, out=0, near=-.25), slab(0, 4.95, -.014, 1.2, 0, 2.93, damson), slab(-1.2, 1.9, -.02, 1.2, 2.75, 2.95, "#a59a90")]
    b += lit(F, [(3.51, .75, 6.3, 7.65, 1), (3.7, .5, 4.2, 5.2, 1)], WHITE, case=bone, wide=.07) + lit(G, [(1.51, 1.35, 6.32, 7.72, 2), (2.37, 1.35, 3.88, 5.17, 2), (2.27, 1.6, 1.24, 2.37, 2)], WHITE, case=bone, wide=.07) + leaf(((0, 1.2), (1.9, 1.2)), 1.45, .85, 2.95, 5.0, "#5a3028", "#3a2c28") + foot((G, L, R), 2.95, damson) + [on(G, .15, .45, 1.6, 2.2, "#c9c9c4", out=.1)]
    b += flight(4.6, .2, 0, 2.93, -1.2, 0, "#a5a098", 14, "#3a2c2a") + [slab(-1.2, .2, -1.2, .0, 2.75, 2.95, "#a5a098"), slab(-1.15, .15, -1.1, 1.1, 0, 2.75, damson)] + grid(((-1.15, 1.2), (-1.15, -1.15)), 0, 2.3, 2.95, .9, "boards", "#3a2c2a") + grid(((-1.15, -1.15), (.2, -1.15)), 0, 1.3, 2.95, .9, "boards", "#3a2c2a") + pots(-1.1, .1, -1.25, 3.4, 3, "#c4323a")
    b += lit(L, [(4.0, 1.2, 3.9, 5.2, 2), (7.6, 1.2, 1.2, 2.3, 2)], WHITE, case=bone) + lit(R, [(3.0, 1.2, 3.9, 5.1, 2), (7.0, 1.2, 3.9, 5.1, 2), (4.6, 1.4, 1.2, 2.3, 2)], WHITE, case=bone) + stack(2.6, 5.5, 8.6, 11.6, "#a5563c", .7, pattern="brick") + stack(5.4, 8.2, 10.4, 11.9, "#a5563c", .7, pattern="brick") + [slab(9.12, 9.22, .55, .65, .1, 6.2, "#3a2c2a")]
    b += [slab(t, t + .06, d, d + .06, 0, 2.3, "#5a4a44") for t in (5.8, 7.4) for d in (-1.8, -.8)] + [slab(5.8, 7.46, -1.32, -1.26, 2.28, 2.36, "#5a4a44"), slab(6.4, 6.9, -1.45, -1.1, .55, .6, "#5a3a30")] + clump(7.4, -.5, 1.7, 1.3, "#6d8c3c", "#7a9a44") + [q for t in (.6, 1.8, 3.0, 4.2) for q in clump(t, -1.6, 1.0, .5, "#7a9a48")]
    jul("440522114", "Pomarańczowy dom na śliwkowym cokole, ul. Myśliwska", "a tall narrow house in burnt orange over a ground floor painted dark plum, its steep gable to the road split by a step in the wall: a long side flight climbs to a porch cut into the corner under an arch, the windows are all of different sizes; a garden swing on the grass.",
        [23.0030229, 53.8376441], 9.1, 10.6, colors(rust, tile, WHITE, damson, chimney="#a5563c"), 5.2, b, cap=[2.0, 8.9, .9, 10.4], low=[(-1, 1.95, -1, 1.18, .05)], seen="the front")


def tent(plan, ridge, low, high, color, under=None):
    """A hipped or gabled roof over a plan of any bearing: its eave line, anticlockwise or not, and the two ends of the ridge."""
    ts, ds = zip(*plan)
    return dict(rect_m=[min(ts), max(ts), min(ds), max(ds)], from_m=low, to_m=high, shape="tent", plan_m=[list(q) for q in plan], ridge_m=[list(q) for q in ridge], color=under or color, top=color)


def prism(plan, low, high, color, **more):
    """An upright solid over a plan of any bearing."""
    ts, ds = zip(*plan)
    return dict(dict(rect_m=[min(ts), max(ts), min(ds), max(ds)], from_m=low, to_m=high, shape="prism", plan_m=[list(q) for q in plan], color=color, top=color), **more)


DATES.update({
    "440050198": (2002, 2011, "house with a clipped gable, a balcony and a garage"),
    "1085184701": (2016, 2021, "bungalow of two wings under a seamed sheet roof"),
    "440049761": (2002, 2010, "bungalow of dark brick under red metal tiles"),
    "440049770": (2003, 2011, "house of many small hipped roofs with a garage"),
    "440049839": (1992, 2003, "house with a plain gable behind a row of thujas"),
    "440049541": (1993, 2003, "house whose long side faces the street, with a veranda"),
    "440049597": (1997, 2006, "house on a high base with two unlike gables"),
    "1389278416": (2015, 2021, "bungalow under a graphite hipped roof"),
    "440049879": (2005, 2012, "house with an arched window over the entrance and a garage wing"),
    "440050212": (1996, 2006, "white house with a loggia in the gable and a garage wing"),
    "440049636": (2000, 2010, "house of yellow brick with a timber loggia"),
})


def wspolna(street):
    """Wspólna from its beginning to the turning place."""
    aug = houses(street("ulica Wspólna", "2024-08"))
    # 4
    cream, choco, umber = "#e4dfc9", "#4a3c3a", "#4a3430"
    F, G, L, R = ((4.0, 0), (13.2, 0)), ((0, 1.3), (4.0, 1.3)), ((0, 10.8), (0, 1.3)), side(13.2, 12.2)
    b = clipend(4.0, 13.2, 0, 12.2, 8.9, 5.2, 9.2, cream, choco, drop=1.25, over=.75, out=.75) + hipblocks(0, 5.2, 1.3, 10.8, 3.75, 6.8, choco, over=.5) + [slab(4.02, 13.18, .02, 12.18, 2.8, 5.1, cream), slab(.02, 4.1, 1.32, 10.7, 3.0, 3.7, cream)]
    b += [pitch(3.3, 4.75, 6.6, 6.1, -.75, .3, choco), pitch(11.1, 6.1, 13.95, 4.75, -.75, .3, choco)] + [slab(6.9, 10.9, -1.1, 0, 3.98, 4.18, umber)] + basketrail(6.95, 10.85, -1.02, 0, 4.18, "#2f2a2a", .95)
    b += lit(F, [(4.55, 1.5, 4.25, 6.35, 2)], WHITE) + lit(F, [(4.5, .85, 2.35, 3.7, 1), (6.95, 1.6, 2.35, 3.7, 2)], WHITE, sill=umber) + leaf(F, 1.32, 1.1, 1.45, 3.55, "#6e2c28", "#5a2622", ((.38, .62, .25, .8),)) + lit(F, [(6.8, .95, .5, .95, 1)], WHITE) + [on(F, .1, 9.2, -.1, 1.1, "#7a4a3a", out=.02), on(F, 1.85, 2.05, 3.85, 4.05, "#3a3432", out=.1)]
    b += gate_panel(G, 1.0, 3.5, 2.7, "#5a3c34", "#46302a") + [on(G, 2.1, 2.3, 2.9, 3.05, "#3a3432", out=.1)] + skylight(3.4, 3.2, (1.3, 3.75), (3.9, 6.8)) + steps(4.6, 7.1, -2.9, 0, 1.42, 7, "#8a5a44", "#3a3432") + foot((G, L, R), .5, "#7a4a3a") + stack(7.6, 4.6, 7.6, 10.3, "#c9a870", .7, pattern="brick") + dish(12.4, -.05, 4.6, .16)
    b += lit(R, [(3.0, 1.3, 2.35, 3.7, 2), (7.6, 1.3, 2.35, 3.7, 2)], WHITE, sill=umber) + lit(L, [(5.0, 1.2, 1.6, 2.8, 2)], WHITE) + clump(5.0 - .7, -1.0, 1.1, 1.5, "#b53a34", "#5f7e3a") + clump(8.3, -1.2, 1.9, 1.7, "#d5a5a0", "#7a9a48") + spruce(16.5, -1.6, 3.4, 5.4, "#3f5f34")
    b += [q for a, z, g in ((-6.0, -.9, 2.5), (-.7, 5.2, 2.95), (5.4, 6.7, 1.3), (6.9, 18.5, 2.3)) for q in lane((a, -4.1), (z, -4.1), "iron", "#33282a", "#3a2c2c", ("#a09690", .3) if a > 6 else None, 1.35, g, wide=.16) + bows((a, -4.1), (z, -4.1), "#33282a", gap=g, high=1.32, rise=.24, two=False)] + hedge_in(-3.4, -2.2, -3.6, 15.0, 0, 2.2) + [slab(.6, 4.6, -4.0, 1.25, 0, .05, "#a58a78")]
    aug("440050198", "Kremowy dom ze ściętym szczytem, ul. Wspólna 4", "a cream house under dark brown tiles: a tall gable with its peak cut off, small skirts of roof either side of a bellied iron balcony, a dark red door up a flight of brown steps, the garage at the left under its own hipped roof; dark iron fields whose tops rise in bows.",
        [22.9781006, 53.8293943], 13.2, 12.2, colors(cream, choco, WHITE, "#7a4a3a", door="#6e2c28", chimney="#c9a870"), 3.0, b, cap=[4.2, 13.0, .2, 12.0], seen="the front")
    # 1
    snow, sea, rust, grit = "#e9e7e2", "#4a5a62", "#a5502e", "#c4bfb2"
    W_, G, M, R = ((0, 2.1), (8.2, 0)), ((8.2, 0), (10.6, 9.6)), ((10.6, 9.6), (22.0, 12.1)), ((22.0, 12.1), (19.8, 22.4))
    B1, B2 = ((10.9, 25.6), (0, 23.2)), ((0, 23.2), (2.5, 12.0))
    b = [prism([(8.2, .02), (10.6, 9.6), (11.9, 20.6), (10.9, 25.5), (.05, 23.2), (2.55, 12.0), (.05, 2.12)], 3.0, 3.3, snow), prism([(10.6, 9.65), (21.95, 12.15), (19.8, 22.35), (12.0, 20.6)], 3.0, 3.3, snow)]
    b += [tent([(-.75, 1.45), (8.75, -.95), (11.55, 10.3), (10.6, 21.9), (.6, 21.9), (1.8, 12.0)], [(5.0, 5.4), (6.6, 17.0)], 3.25, 5.9, sea), tent([(9.6, 8.7), (22.75, 11.55), (20.35, 23.15), (7.0, 20.2)], [(9.0, 15.4), (17.6, 17.2)], 3.25, 6.0, sea), tent([(-.8, 14.0), (9.5, 14.0), (11.6, 26.4), (-.75, 23.7)], [(5.6, 17.0), (5.8, 20.4)], 3.25, 5.7, sea)]
    b += gate_panel(G, .85, 3.75, 2.65, rust, "#7e3a20", 5) + gate_panel(G, 4.4, 7.6, 2.65, rust, "#7e3a20", 5) + [on(G, 9.0, 9.9, .1, 3.0, "#b5a48c", out=.03, pattern="brick"), on(M, 0, 3.0, .1, 3.0, "#b5a48c", out=.03, pattern="brick")] + lit(M, [(.97, .6, 1.5, 2.55, 1)], "#7a4028") + leaf(M, 2.5, 1.0, .2, 2.6, rust, "#7a4028", ((.6, .85, .1, .9),)) + lit(M, [(6.1, 1.4, 1.35, 2.6, 2), (9.3, 2.2, .95, 2.6, 2)], rust, glass="#3f4a4c")
    b += lit(W_, [(1.5, .5, 2.1, 2.6, 1), (3.6, .5, 2.1, 2.6, 1), (5.6, .5, 2.1, 2.6, 1)], "#7a4028") + [on(W_, 8.0, 8.4, .1, 3.1, "#6a747a", out=.12), on(W_, 6.9, 7.3, 1.9, 2.7, "#8f9294", out=.1)] + lit(R, [(3.0, 1.5, 1.0, 2.5, 2), (7.0, 2.4, .2, 2.5, 3)], rust) + lit(B2, [(5.0, 1.2, 1.3, 2.5, 2)], rust) + stack(9.6, 15.2, 5.4, 6.6, sea, .6, .5) + dish(10.2, 14.6, 6.7, .3) + [slab(9.55, 9.6, 15.2, 15.25, 6.6, 8.2, "#c5c8ca")]
    b += [q for s in (3.4, 5.0, 7.4, 8.0, 10.9) for t, d in [(10.6 + .977 * s + .2, 9.6 + .214 * s - 1.0)] for q in clump(t, d, .75, .8, "#7a9a40", "#8aa84c")]
    P0, P1 = (4.0, -2.4), (25.8, 3.2)
    at = lambda s: (P0[0] + (P1[0] - P0[0]) * s, P0[1] + (P1[1] - P0[1]) * s)  # noqa: E731
    b += lane((-7.0, -4.6), (3.8, -2.5), "slats", sea, None, (grit, .4), 1.5, 5.4) + [q for a, z, base in ((0, .08, None), (.1, .42, None), (.45, 1.0, (grit, .45))) for q in lane(at(a), at(z), "slats", sea, grit, base, 1.55, 6.0, wide=.75, cap="#8f8c84")] + net((25.8, 3.4), (21.5, 26.0), "#4a5a62", high=1.5, gap=2.6)
    aug("1085184701", "Biały parterowy dom z dachem na rąbek, ul. Wspólna 1", "a long white bungalow of two wings that meet at an open corner lined with pale stone: orange-brown garage gates, door and window frames, seamed sheet hipped roofs of blue-grey, clipped balls along the wall; piers of grey split stone with a high fence of level slats.",
        [22.9783892, 53.8293019], 22.0, 25.6, colors(snow, sea, rust, "#c9c6be", chimney=sea), 3.1, b, cap=[3.0, 10.4, 3.0, 20.0], seen="the front with both wings and the end towards the street")
    # 6
    clinker, ruby, pier = "#6e4a42", "#7e2c30", "#a5563e"
    F1, F2, M, L, R = ((0, .3), (4.9, .3)), ((11.0, 0), (15.7, 0)), ((4.9, 1.9), (11.0, 1.3)), left(9.7), side(15.7, 9.4)
    b = villa(0, 15.7, 1.6, 9.7, 4.75, 8.7, ruby, over=.7) + hipblocks(0, 4.9, .3, 7.5, 4.4, 6.6, ruby, over=.75) + hipblocks(11.0, 15.7, 0, 7.5, 4.4, 6.6, ruby, over=.75) + hipblocks(3.2, 10.4, 6.5, 13.5, 4.4, 7.9, ruby, over=.6) + [slab(.02, 4.88, .32, 3, 3.6, 4.3, clinker), slab(11.02, 15.68, .02, 3, 3.6, 4.3, clinker), slab(.02, 15.6, 1.92, 9.38, 3.6, 4.6, clinker), slab(3.3, 10.3, 9.0, 13.4, 3.6, 4.3, clinker)]
    b = grained(b, clinker, "brick") + [on(q, 0, z, 3.75, 4.05, "#9a5238", out=.03) for q, z in ((F1, 4.9), (F2, 4.7), (M, 6.1), (R, 9.4), (L, 9.4))]
    b += lit(F1, [(2.7, 1.55, 1.85, 3.4, 2)], WHITE, sill=pier) + lit(F2, [(2.3, 1.4, 2.05, 3.3, 2)], WHITE, sill=pier) + lit(M, [(4.55, 1.35, 1.8, 3.2, 2)], WHITE, sill=pier) + [on(M, .55, 2.6, .6, 3.55, "#5a3c36", out=.02)] + leaf(M, 1.35, .95, .75, 3.2, "#4a3026", "#2f2220", ((.1, .9, .9, .98),)) + [slab(4.95, 7.4, -.2, 1.8, 0, .55, pier, pattern="brick")] + steps(4.95, 7.4, -.9, -.2, .55, 3, pier)
    b += gablet(5.0, 7.4, 2.9, 6.5, 5.2, 6.5, 7.3, "#8a3a38", ruby, over=.45, out=.45) + lit(((5.0, 2.9), (7.4, 2.9)), [(1.15, 1.45, 5.65, 6.35, 2)], WHITE) + skylight(8.6, 3.4, (1.6, 4.75), (5.65, 8.7), w=.6) + skylight(9.4, 3.4, (1.6, 4.75), (5.65, 8.7), w=.6) + stack(11.9, 5.4, 8.0, 10.3, "#a5462e", .7, pattern="brick") + dish(9.6, 5.4, 9.3, .3, color="#4a4648")
    b += [on(q, 0, z, .1, .75, "#9a948a", out=.03) for q, z in ((F1, 4.9), (F2, 4.7), (R, 9.4), (L, 9.4))] + lit(R, [(3.0, 1.4, 2.0, 3.3, 2), (6.6, 1.4, 2.0, 3.3, 2)], WHITE, sill=pier) + lit(L, [(3.0, 1.4, 2.0, 3.3, 2), (6.6, 1.4, 2.0, 3.3, 2)], WHITE, sill=pier) + [slab(t - .06, t + .06, d - .12, d, .1, 4.3, "#33282a") for t, d in ((4.8, .3), (11.1, 0), (.1, .3), (15.6, 0))]
    b += [q for a, z, g, base in ((-8.0, 4.6, 6.3, None), (4.8, 6.9, 2.1, None), (6.9, 18.4, 3.85, (pier, .4))) for q in lane((a, -4.3), (z, -4.2), "iron", "#2f2a2c", pier, base, 1.35, g, wide=.65, cap="#b5563e")] + [slab(5.0, 6.7, -4.2, -.9, 0, .05, "#a58a80"), slab(13.5, 21.0, -4.0, -1.0, 0, .05, "#a58a80")]
    b += clump(1.2, -1.6, 2.2, 1.8, "#5a7a48", "#6d8c50") + clump(7.6, .6, .9, 1.1, "#c45a7a", "#5f7e3a") + clump(9.4, -.4, 2.6, .6, "#c4502c", "#d59a4a") + [q for t in (11.6, 15.4) for q in tree(t, -.8, .8, .5, 1.6, ("#4d6e34", "#5a7a3c", "#43602c"))] + hedge_in(17.4 + 5, 18.6 + 5, -3.6, 13.0, 0, 2.0)
    aug("440049761", "Dom z ciemnego klinkieru pod czerwonym dachem, ul. Wspólna 6", "a broad bungalow faced in dark clinker with an orange course under the eaves: two wings with hipped roofs either side of a recessed door, white windows, a small hipped dormer and wine-red metal tiles; big piers of the red brick with pointed iron bars.",
        [22.9781816, 53.8291863], 15.7, 13.5, colors(clinker, ruby, WHITE, "#9a948a", door="#4a3026", chimney="#a5462e"), 3.65, b, cap=[.3, 15.2, 2.1, 9.2], walls="brick", seen="the front")
    # 9
    sand, night, chalk = "#cfc8b4", "#45484e", "#e4e2dc"
    G, S, F, C, L2 = ((0, 10.2), (7.0, 10.2)), ((6.9, 6.0), (7.0, .8)), ((7.0, .8), (11.3, .7)), ((14.3, .8), (16.1, .8)), ((7.0, 10.2), (7.6, 6.0))
    b = [slab(.02, 7.6, 10.22, 16.95, 3.0, 3.7, sand), slab(7.02, 16.08, .85, 15.8, 3.0, 5.0, sand), slab(16.0, 18.45, 5.45, 15.8, 3.0, 3.6, sand)] + villa(0, 9.0, 10.2, 17.0, 3.75, 6.1, night, over=.6) + villa(7.0, 18.4, .8, 15.9, 4.6, 9.3, night, over=.8, thick=.12) + hipblocks(7.2, 11.2, 5.5, 11.0, 6.4, 7.9, night, over=.5) + [slab(7.35, 11.05, 5.6, 10.8, 5.0, 6.4, sand)] + hipblocks(10.9, 14.9, -.1, 7.0, 6.5, 8.0, night, over=.5) + [slab(11.05, 14.75, .02, 6.5, 3.0, 6.5, sand)]
    b += gate_panel(G, 1.4, 3.8, 2.85, "#5a4238", "#43302a") + gate_panel(G, 4.4, 6.6, 2.75, "#b5b0a2", "#8f8a7e") + skylight(3.3, 11.3, (10.2, 3.75), (13.6, 6.1)) + skylight(5.2, 11.3, (10.2, 3.75), (13.6, 6.1)) + lit(((7.35, 10.8), (7.35, 5.6)), [(1.8, 1.4, 5.1, 6.2, 2), (3.9, .9, 5.1, 6.2, 1)], "#3f3a3a") + lit(((7.35, 5.6), (11.05, 5.6)), [(1.8, 1.2, 5.2, 6.2, 2)], "#3f3a3a")
    b += lit(((11.05, .02), (14.75, .02)), [(1.0, .8, 4.9, 6.0, 1), (2.1, .8, 4.9, 6.0, 1), (3.1, .5, 4.9, 6.0, 1)], "#3f3a3a") + lit(S, [(2.6, 1.2, 1.4, 3.0, 2)], "#3f3a3a") + lit(F, [(1.0, .7, 1.4, 3.0, 1), (3.0, 1.4, 1.4, 3.0, 2)], "#3f3a3a") + lit(((11.05, .02), (14.75, .02)), [(1.85, 2.4, .9, 2.9, 3)], "#3f3a3a") + stack(10.4, 9.6, 8.6, 10.4, "#b0aaa0", .8, .7, cap="#33363a") + stack(12.8, 8.4, 9.0, 10.6, "#b0aaa0", .8, .7, cap="#33363a") + stack(6.6, 13.8, 5.6, 7.0, "#b0aaa0", .8, .6, cap="#33363a")
    b += foot((G, S, F, ((11.05, .02), (14.75, .02))), .35, "#77736a") + [slab(3.0, 6.6, 7.6, 9.6, 0, .06, "#a5a29a")]
    white = "#e4e2da"
    b += [on(((-3.8, -6.6), (.8, -2.6)), 0, 6.1, -.1, 1.85, white, out=.12, near=-.12, pattern="brick"), on(((-3.8, -6.6), (.8, -2.6)), -.05, 6.15, 1.85, 1.95, "#4a4542", out=.16, near=-.16), prism([(-6.0, -9.2), (-3.6, -10.2), (-2.8, -7.6), (-5.2, -6.6)], 0, 1.95, white, pattern="brick"), prism([(-6.0, -9.2), (-3.6, -10.2), (-2.8, -7.6), (-5.2, -6.6)], 2.15, 2.35, white), prism([(-6.0, -9.2), (-3.6, -10.2), (-2.8, -7.6), (-5.2, -6.6)], 2.55, 2.75, white), tent([(-6.7, -9.4), (-3.4, -10.8), (-2.1, -7.4), (-5.4, -6.0)], [(-4.4, -8.5), (-4.3, -8.3)], 2.95, 4.3, night)]
    b += [on(((.9, -2.5), (2.2, -2.5)), 0, 1.3, .05, 1.75, "#efeeea", out=.03, near=-.03), on(((2.3, -2.5), (3.1, -2.6)), 0, .8, -.1, 1.8, "#4a4440", out=.15, near=-.15, pattern="brick"), on(((3.2, -2.6), (8.0, -2.2)), 0, 4.8, .1, 1.75, "#efeeea", out=.03, near=-.03, pattern="timber"), on(((8.1, -2.2), (8.8, -2.4)), 0, .7, -.1, 1.75, "#4a4440", out=.25, near=-.25)] + lane((9.0, -2.6), (10.6, -10.7), "pales", "#efeeea", None, None, 1.7, 2.6)
    b += [q for k in range(10) for q in cypress(9.8 + .13 * k, -3.2 - .72 * k, 1.35, 4.9 + .25 * (k % 3), ("#4d7034", "#5a7e3c", "#43642c"))] + [on(((-2.6, -10.8), (3.6, -7.4)), 0, 6.5, .0, .45, white, out=.18, near=-.18, pattern="brick"), on(((-2.6, -10.8), (3.6, -7.4)), 0, 6.5, .45, .55, "#4a4542", out=.24, near=-.24)] + clump(-3.8, -12.4, 1.4, .9, "#a5b040", "#8aa03c") + clump(1.0, -11.0, 1.8, .9, "#a5b040", "#8aa03c") + cypress(-1.2, -11.6, .5, 1.7) + cypress(4.6, -8.6, .5, 1.7)
    aug("440049770", "Dom o wielu daszkach z murowaną altaną przy bramie, ul. Wspólna 9", "a big sand-coloured house broken into small graphite hipped roofs, a double garage at its side; before it a white gate and a wall of white brick that ends in a corner arbour with a hipped roof of its own, over a bed of white gravel, and a row of tall thujas with bare feet.",
        [22.9787818, 53.8289377], 18.5, 17.0, colors(sand, night, "#3f3a3a", "#77736a", chimney="#b0aaa0"), 3.05, b, cap=[7.3, 15.8, 1.2, 15.6], low=[(16.12, 20, -1, 5.3, .05)], seen="the side of the yard over the wall; most of the front is behind the thujas")
    # 8
    chalk, tar, lime = "#e2e2de", "#4a3634", "#c9ccae"
    F, L, R = wall(9.9), left(10.1), side(9.9, 10.1)
    b = gabled(9.9, 10.1, (4.4, 4.4), (5.0, 8.45), chalk, tar, base=2.9, over=1.0, out=.75) + lit(F, [(2.6, .75, 5.0, 6.15, 1), (4.95, 1.75, 5.0, 6.15, 2), (4.9, .6, 7.2, 7.6, 1)], WHITE, case=lime, wide=.1) + lit(F, [(3.0, 1.6, 1.4, 2.8, 2), (7.0, 1.6, 1.4, 2.8, 2)], WHITE, case=lime, wide=.1) + stack(1.7, 4.2, 5.4, 7.7, "#6a4a42", .8, .6, pattern="brick")
    b += lit(R, [(2.8, 1.3, 1.4, 2.8, 2), (7.0, 1.3, 1.4, 2.8, 2)], WHITE, case=lime) + lit(L, [(3.0, 1.3, 1.4, 2.8, 2)], WHITE, case=lime) + foot((F, L, R), .5, "#8a8680")
    b += lane((-4.0, -2.7), (0, -4.6), "pales", "#6a3432", None, ("#a09c94", .3), 1.5, 2.7) + lane((0, -4.6), (17.5, -5.4), "pales", "#6a3432", None, ("#a09c94", .3), 1.5, 2.7) + [q for k, (t, y) in enumerate(((-.2, 3.4), (1.2, 2.7), (2.4, 3.0), (3.6, 3.2), (4.8, 3.8), (6.0, 3.1), (7.4, 3.2), (8.6, 3.5), (9.8, 2.9), (11.2, 2.4), (13.0, 2.6), (15.0, 2.4), (16.6, 2.6))) for q in cypress(t, -3.6 - .04 * t, 1.25, y, ("#4d7034", "#5a7e3c", "#43642c"))]
    b += tree(-3.6, .6, 5.2, 1.2, 5.6, ("#7a8f50", "#8a9a50", "#6d8444")) + tree(13.6, -1.8, 6.0, 2.0, 7.4, ("#5f7e3a", "#6d8c44", "#547232")) + clump(6.0, -2.4, 3.2, 3.6, "#6d8c3c", "#5f7e3a")
    aug("440049839", "Biały dom z ciemnym szczytem za żywotnikami, ul. Wspólna 8", "a white house with a plain gable to the road under a dark roof with wide eaves: two windows and a tiny one at the peak in pale green frames, the ground floor hidden behind a file of thujas and fruit trees; a high fence of plum-red pales.",
        [22.9783085, 53.8288844], 9.9, 10.1, colors(chalk, tar, WHITE, "#8a8680", chimney="#6a4a42"), 3.0, b, seen="the gable above the thujas; the ground floor is a guess")
    # 10
    white, cocoa, brick = "#e9e9e6", "#7e6058", "#7a4030"
    F, S, L, R = ((0, 1.2), (8.4, 1.2)), ((4.3, 0), (8.4, 0)), ((0, 12.6), (0, 1.2)), side(9.0, 12.6)
    b = saddle(0, 9.0, 1.2, 6.9, 12.6, 4.4, 7.7, 4.4, 3.7, white, cocoa, .9, (.6, .6)) + [slab(-.55, 9.55, .2, .3, 3.55, 3.75, "#4a3632"), on(((0, 1.2), (4.3, 1.2)), 0, .75, .1, 3.7, brick, out=.12, pattern="brick")]
    b += lit(((0, 1.2), (4.3, 1.2)), [(2.4, 1.9, .9, 2.7, 2)], "#4a3632", glass="#5a4a46") + lit(S, [(2.1, 1.5, 1.4, 2.7, 2)], "#4a3632", glass="#5a4a46") + lit(L, [(6.2, 1.35, 4.35, 5.7, 1), (6.3, 1.35, 1.45, 2.8, 1), (2.6, 1.2, 1.45, 2.8, 1)], "#4a3632", glass="#5a4a46") + lit(R, [(4.4, 1.35, 4.35, 5.7, 1), (6.4, 1.35, 1.45, 2.8, 2)], "#4a3632")
    b += skylight(6.4, 4.2, (1.2, 4.4), (6.9, 7.7)) + foot((F, S, L, R), .3, brick) + stack(5.4, 7.6, 7.2, 8.4, "#8f8a88", .3, .3) + steps(.3, 1.9, -.6, 1.0, .5, 3, brick)
    b += lane((-3.6, -2.9), (12.4, -3.4), "iron", "#6a3c30", None, ("#a5685a", .3), 1.4, 3.2) + lane((-3.8, 8.0), (-3.7, -2.9), "iron", "#6a3c30", None, None, 1.4, 2.7) + spruce(2.2, -1.2, 2.4, 4.6, "#8a7a4c") + [q for t, d, y in ((-2.4, -1.4, 2.2), (-2.0, -1.6, 3.2), (-1.8, -1.2, 1.3)) for q in clump(t, d, 1.7, 1.1, "#6a8450", "#7a945c", base=y - 1.0)] + [slab(-2.1, -1.9, -1.5, -1.3, 0, 2.2, "#7a5a44")]
    b += tree(7.6, -1.6, 3.6, 1.0, 5.0, ("#6d8c3c", "#7a9a48", "#5f7e34")) + [q for t in (4.0, 6.0) for q in clump(t, -2.3, 1.1, 1.9, "#7a9a3c", "#d5a53a")] + clump(9.8, -2.0, 2.4, 2.4, "#6d8c44", "#5f7e3a")
    aug("440049541", "Biały dom z brązowymi roletami, ul. Wspólna 10", "a white house whose long roof of brown sheet faces the road, a pier of dark brick at the corner, all its windows closed with brown shutters; a rusty-brown iron fence on a brick base, a pine cut into cushions, sunflowers and fruit trees.",
        [22.9779945, 53.8287851], 9.0, 12.6, colors(white, cocoa, "#4a3632", brick), 3.6, b, cap=[.8, 8.8, 1.4, 12.4], low=[(-1, 4.28, -1, 1.18, .05)], seen="the front between the shrubs and the left end")
    # 12
    blush, coral, brick, teak = "#e0c0a8", "#b55a38", "#a0523c", "#8a5630"
    F, W2, L, R = ((1.6, 0), (10.5, 0)), ((0, 3.3), (1.6, 3.3)), ((0, 13), (0, 3.3)), side(10.5, 12.4)
    b = saddle(0, 10.5, 1.2, 6.8, 12.4, 5.2, 9.0, 4.9, 4.5, blush, coral, .5, (.5, .6)) + [slab(1.62, 10.48, .02, 6, 4.2, 4.6, blush), sheet(1.4, 10.9, -.6, 1.6, 4.35, 5.1, coral, over=.1), slab(-.02, .5, 7.8, 12.9, 4.3, 5.4, blush)]
    b += gablet(2.0, 6.6, 1.0, 6.0, 4.7, 4.9, 7.6, blush, coral, over=.6, out=.5) + [face(((2.0, 1.0), (6.6, 1.0)), [(.9, 5.05), (3.7, 5.05), (2.3, 6.55)], teak, out=.03), face(((2.0, 1.0), (6.6, 1.0)), [(1.15, 5.15), (3.45, 5.15), (2.3, 6.4)], "#4d575c", out=.05)] + [on(((2.0, 1.0), (6.6, 1.0)), t, t + .1, 5.1, 6.0, teak, out=.07) for t in (1.75, 2.75)]
    b += gablet(7.0, 10.0, .5, 6.5, 4.7, 6.6, 8.35, blush, coral, over=.6, out=.55) + lit(((7.0, .5), (10.0, .5)), [(1.4, 1.5, 5.35, 6.4, 2)], teak) + [slab(9.4, 9.7, .3, .5, 7.0, 7.2, "#e4ddd0")]
    b += [on(F, 0, 8.9, .1, 1.7, brick, out=.03, pattern="brick"), on(F, .6, 1.95, 1.75, 4.0, "#6a4a40", out=.03), face(F, [(.6, 3.5), (1.95, 3.5), (1.95, 3.55), (1.65, 4.05), (.9, 4.05), (.6, 3.55)], "#6a4a40", out=.035)] + lit(F, [(3.4, 1.2, 2.45, 3.75, 2), (6.85, 1.5, 1.8, 3.75, 2)], teak) + [on(F, a, a + .3, 1.75, 4.3, "#ecdccb", out=.04) for a in (.2, 2.1, 5.1, 8.5)] + leaf(W2, .9, .95, 1.5, 3.5, "#5a2c28", teak)
    b += [slab(2.9, 11.3, -2.4, 0, 1.45, 1.7, brick), slab(3.0, 11.2, -2.3, 0, 0, 1.45, "#8a4634", pattern="brick"), on(((3.0, -2.3), (11.2, -2.3)), 3.0, 6.4, .1, 1.3, "#4a332e", out=.02)] + basketrail(2.95, 11.25, -2.32, 0, 1.7, "#7a4030", .95) + flight(.6, 2.9, 0, 1.68, -2.3, -.9, brick, 8, "#7a4030")
    b += lit(R, [(3.4, 1.3, 2.4, 3.8, 2), (8.0, 1.3, 2.4, 3.8, 2), (6.0, 1.3, 5.6, 6.9, 2)], teak) + lit(L, [(2.6, .8, 2.0, 4.0, 1), (5.4, 1.1, 5.3, 6.6, 2)], teak) + stack(3.8, 6.4, 8.4, 10.0, "#a0523c", .8, .6, pattern="brick") + dish(4.4, 6.2, 10.6, .4) + foot((L, R), .9, brick)
    y = lambda t: -3.6 + .02 * t  # noqa: E731
    b += [q for a, z, base in ((-1.4, 3.3, None), (3.3, 7.4, (brick, .35)), (7.4, 8.8, None)) for q in lane((a, y(a)), (z, y(z)), "iron", "#2f2a2c", brick, base, 1.45, 4.7 if a < 0 else 2.05, wide=.55, cap="#a5583e")]
    b += [slab(9.3, 11.2, -4.0, -2.9, 0, 1.75, "#7e4a3a", pattern="brick"), slab(12.6, 13.0, -4.0, -2.9, 0, 1.75, "#7e4a3a", pattern="brick"), slab(11.2, 12.6, -3.5, -3.4, .1, 1.7, "#2f2a2c")]
    b += villa(9.2, 13.1, -4.05, -2.8, 1.9, 2.6, coral, over=.4, thick=.12) + clump(10.2, -1.2 - 1.6, 2.4, 2.9, "#5f7e2c", "#6d8c34") + clump(4.6, -2.9, 1.0, .9, "#6d8c3c") + clump(7.8, -2.9, 1.6, 1.3, "#c4a870", "#7a9a48") + [slab(-1.0, 1.4, -3.5, 3.0, 0, .05, "#a5695c")]
    aug("440049597", "Różowy dom na ceglanym cokole z daszkiem nad furtką, ul. Wspólna 12", "a blush-pink house on a high base of red brick under orange tiles: a low wide gable with a triangular window beside a narrower dormer, a terrace along the whole front with a bellied rail and steps, an arched niche; the bin store and the wicket share a little hipped roof of the same tiles.",
        [22.9777410, 53.8287657], 10.5, 13.0, colors(blush, coral, teak, brick, chimney="#a0523c"), 4.3, b, cap=[.7, 10.2, 3.6, 12.2], low=[(-1, 1.58, -1, 3.28, .05)], seen="the front in August 2024 and July 2012")
    # 14
    snow, ink = "#e4e3df", "#3f464e"
    F, G, L, R = ((0, 0), (3.8, 0)), ((3.8, 1.5), (11.1, 1.5)), left(22.8), ((11.1, 1.5), (11.2, 15.6))
    b = [slab(.02, 6.6, .02, 22.7, 2.9, 3.6, snow), slab(6.0, 11.1, 1.52, 15.55, 2.9, 3.6, snow)] + hipblocks(0, 11.2, 1.5, 15.7, 3.7, 7.3, ink, over=.7) + hipblocks(0, 6.7, -1.0, 9.0, 3.7, 5.9, ink, over=.7) + hipblocks(0, 6.7, 12.0, 22.8, 3.7, 5.9, ink, over=.7)
    b += [slab(t - .15, t + .15, -1.4, -1.1, 0, 3.4, snow) for t in (.2, 3.4, 6.3)] + [slab(0, 6.6, -1.5, 1.4, 0, .15, "#8f8d8a"), on(F, .3, 3.5, .15, 2.5, "#4a4a4c", out=.04)] + leaf(G, 1.4, 1.1, .15, 2.5, "#3f3a3a") + lit(G, [(4.8, 1.4, .9, 2.5, 2)], "#2f3236") + lit(R, [(6.6, 1.4, 1.2, 2.5, 2), (10.5, 1.6, .2, 2.5, 2)], "#2f3236") + lit(L, [(8.0, 1.4, 1.2, 2.5, 2), (16.0, 1.4, 1.2, 2.5, 2)], "#2f3236")
    b += [slab(10.95, 11.15, 1.35, 1.48, .1, 3.4, ink), on(R, 1.6, 2.4, 1.8, 2.6, "#5a5c60", out=.25)] + stack(6.6, 8.4, 6.6, 8.4, "#4a5258", .55, .55) + [slab(9.0, 9.2, 7.0, 7.2, 5.0, 5.9, ink)] + foot((F, G, L, R), .25, "#8a8a88") + clump(9.6, .2, 1.8, 1.7, "#7a9048", "#6d8440")
    b += lane((-6.0, -3.2), (3.4, -3.0), "pales", "#5f6468", "#a5a3a0", None, 1.75, 4.7, wide=.75) + [on(((3.8, -3.0), (5.0, -3.0)), 0, 1.2, -.1, 1.7, "#a5a3a0", out=.2, near=-.2, pattern="brick")] + net((11.9, -2.0), (12.4, 16.0), "#6a6e70", high=1.3, gap=2.6)
    aug("1389278416", "Biały parterowy dom pod grafitowym dachem, ul. Wspólna 14", "a new white bungalow under graphite tiles: the hipped roof runs forward over a porch on square pillars with a dark wall behind it, a slim chimney; a gate of upright graphite boards between grey stone piers.",
        [22.9774651, 53.8287077], 11.2, 22.8, colors(snow, ink, "#2f3236", "#8a8a88", chimney="#4a5258"), 3.0, b, cap=[.2, 6.4, .3, 22.5], seen="the front and the right side from down the street")
    # 11
    chalk, mocha, port, stone = "#e9e7e2", "#4e4440", "#4a2c28", "#b09078"
    F, M, S, L, R = wall(5.4), ((5.4, 4.5), (16.6, 4.5)), ((5.4, 0), (5.4, 4.5)), left(17.1), ((16.6, 4.5), (16.6, 17.1))
    ST = ("#c4a48a", "#a8866c", "#9a7a62")
    b = gabled(5.4, 11.0, (3.9, 3.9), (2.7, 6.3), chalk, mocha, base=2.9, over=.65, out=.9) + [slab(-.6, 6.0, -.9, .2, 3.35, 3.55, mocha)] + saddle(0, 16.6, 4.5, 10.8, 17.1, 4.6, 9.3, 4.6, 4.0, chalk, mocha, .7, (.2, .1))
    b += gablet(6.6, 10.4, 4.0, 9.0, 3.5, 6.1, 7.6, chalk, mocha, over=.55, out=.8)
    D = ((6.6, 4.0), (10.4, 4.0))
    b += [on(D, 1.05, 2.65, 3.85, 5.3, port, out=.03), face(D, [(1.05, 5.3), (2.65, 5.3), (2.5, 5.75), (2.2, 6.02), (1.5, 6.02), (1.2, 5.75)], port, out=.03), on(D, 1.15, 2.55, 3.95, 5.3, "#4d575c", out=.05), face(D, [(1.17, 5.32), (2.53, 5.32), (2.42, 5.68), (2.15, 5.92), (1.55, 5.92), (1.28, 5.68)], "#4d575c", out=.05), on(D, 1.8, 1.9, 3.95, 5.9, port, out=.07), on(D, .15, 3.65, 3.75, 4.75, "#b5c5c8", out=.75, near=.7), slab(6.7, 10.3, 3.2, 4.0, 3.4, 3.62, "#cdc8c0")]
    b += rubble(F, .02, 1.0, .1, 2.9, "#8f745e", ST, out=.03) + rubble(F, 4.3, 5.38, .1, 2.9, "#8f745e", ST, out=.03) + rubble(F, 1.0, 4.3, 2.75, 2.95, "#8f745e", ST, out=.03) + gate_panel(F, 1.1, 4.2, 2.7, port, "#38201e") + rubble(M, 1.3, 2.4, .1, 3.4, "#8f745e", ST, out=.03) + rubble(M, 3.7, 4.6, .1, 3.4, "#8f745e", ST, out=.03) + leaf(M, 3.05, 1.15, .4, 2.9, port, "#38201e", ((.1, .28, .1, .9), (.72, .9, .1, .9)))
    b += lit(M, [(.45, .6, 1.4, 2.8, 1), (5.1, .7, 1.4, 2.8, 1), (9.2, 1.7, 1.4, 2.8, 2)], port, sill="#4a4440") + lit(S, [(1.6, .55, 1.4, 2.7, 1), (3.2, .55, 1.4, 2.7, 1)], port) + [q for t in (12.4, 13.35) for q in skylight(t, 6.4, (4.5, 4.6), (10.8, 9.3))] + stack(4.9, 6.4, 6.0, 8.4, "#7a4a40", .9, .8, pattern="brick") + dish(9.2, 8.6, 9.3, .35, color="#4a4648")
    b += flank(R, 4.0, 8.6, 4.0, 3.0, 5.9, 7.9, chalk, mocha, over=.5, out=1.2) + [slab(16.6, 17.8, 8.6, 13.0, 3.1, 3.3, "#cdc8c0")] + grid(((17.75, 8.6), (17.75, 13.0)), 0, 4.4, 3.3, .95, "iron", "#8f9294") + lit(R, [(2.2, 1.0, 1.4, 2.8, 1), (6.3, 1.6, 3.4, 5.5, 2), (6.3, 2.4, .3, 2.8, 3)], port) + lit(L, [(5.0, 1.2, 1.4, 2.8, 2), (12.0, 1.2, 1.4, 2.8, 2)], port) + foot((F, M, S, L, R), .3, "#6a5a52") + [slab(6.6, 10.2, 3.0, 4.5, 0, .35, "#a59a90")]
    SPLIT = "#7a5c54"
    b += [q for a, z, g, base in ((-1.6, 1.6, 3.2, (SPLIT, .75)), (1.6, 5.6, 4.0, None), (5.6, 10.0, 4.4, (SPLIT, .6)), (10.0, 11.4, 1.4, None), (11.4, 18.4, 3.5, (SPLIT, .75)), (18.4, 22.8, 4.4, None)) for q in lane((a, -5.3), (z, -5.3), "slats", "#2f2526", SPLIT, base, 1.6, g, wide=.65, cap="#6a4e48")] + [slab(1.8, 5.4, -5.2, -.1, 0, .05, "#a59a94")]
    aug("440049879", "Dom z łukowym oknem i kamiennym wejściem, ul. Wspólna 11", "a white house under glossy dark brown tiles: over an entrance lined with broken stone a gable with a tall arched window behind a glass rail, the garage in a gabled wing coming forward, faced in the same stone, small upright windows between; piers of brown split block and level dark slats.",
        [22.9783940, 53.8286455], 16.6, 17.1, colors(chalk, mocha, port, "#6a5a52", door=port, chimney="#7a4a40"), 3.0, b, cap=[.2, 16.4, 4.8, 16.9], seen="the front, the garage wing and part of the right end")
    # 15
    white, wine, teak, brick = "#ecebe7", "#7a2830", "#5a3a30", "#9a6a3c"
    F, G, L, R = ((0, 0), (4.0, 0)), ((4.1, 1.5), (13.9, 1.6)), left(11.4), side(13.9, 10)
    b = [body([(0, 4.0), (4.0, 4.0), (4.0, 6.62), (3.05, 8.0), (0, 5.05)], 0, 11.4, white), body([(4.0, 5.4), (6.0, 5.4), (6.0, 5.5), (4.0, 7.1)], 1.5, 11.4, white), body([(4.0, 2.9), (7.0, 2.9), (7.0, 4.65), (4.0, 5.6)], 2.6, 11.4, white), pitch(-1.0, 4.05, 3.05, 8.02, -1.0, 11.8, wine), pitch(3.05, 8.02, 7.6, 4.3, -1.0, 11.8, wine), pitch(-1.05, 3.9, 3.05, 7.95, -1.05, -1.0, "#8a3a34", .3), pitch(3.05, 7.95, 7.65, 4.2, -1.05, -1.0, "#8a3a34", .3)]
    b += saddle(7.0, 13.9, 1.6, 5.8, 10.0, 3.9, 7.0, 3.7, 3.0, white, wine, .5, (0, .5))
    b += lit(F, [(1.12, 1.55, 4.5, 5.75, 2), (1.1, 2.0, 2.2, 3.65, 3)], teak) + [on(F, a, a + .5, 2.15, 3.7, "#5a3228", out=.05, pattern="timber") for a in (-.0, 2.25)] + [face(F, [(2.4, 6.5), (3.1, 6.5), (2.75, 7.15)], teak, out=.04)] + foot((F, L, R), 1.1, "#a5705c") + lit(F, [(1.6, .9, .45, .9, 1)], teak)
    C = ((4.1, 2.6), (7.0, 2.6))
    b += [slab(4.0, 7.0, .5, 2.6, 4.05, 4.2, "#8f8580"), slab(4.0, 7.0, .5, 2.6, 1.4, 1.6, "#8f8580")] + [q for y in (4.2, 1.6) for q in fins(4.05, 6.95, .55, y, .95, "pales", "#5a3228")] + leaf(C, .9, .85, 4.2, 6.1, teak, None, ((.12, .88, .1, .93),)) + leaf(C, 1.0, .9, 1.6, 3.6, teak) + lit(C, [(2.2, .9, 2.4, 3.6, 1)], teak) + [slab(6.85, 7.0, .5, .65, 1.4, 5.4, white)] + flight(8.8, 7.0, 0, 1.58, .5, 1.5, "#8f8580", 7, "#5a3228")
    b += lit(G, [(4.3, 1.4, 1.75, 2.75, 2)], "#4a3430") + [on(G, 6.6, 9.3, .1, 2.6, "#4a2a24", out=.05)] + [on(G, 6.7 + .65 * i, 7.2 + .65 * i, .3 + .55 * j, .75 + .55 * j, "#5f3a30", out=.065) for i in range(4) for j in range(4)] + skylight(7.9, 3.0, (1.6, 3.9), (5.8, 7.0)) + stack(9.6, 4.2, 5.8, 8.3, brick, .6, .6, pattern="brick") + stack(4.0, 5.0, 7.0, 8.7, brick, .8, .6, pattern="brick")
    wheel = ((5.95, 1.48), (6.0, 1.48))
    b += [face(wheel, [(.55 * cos(pi * k / 8) + .55, 3.2 + .55 * sin(pi * k / 8)) for k in range(16)], "#4a2f28", out=.03), face(wheel, [(.4 * cos(pi * k / 8) + .55, 3.2 + .4 * sin(pi * k / 8)) for k in range(16)], white, out=.045)] + [face(wheel, ring([(.55 + .42 * cos(a) - .03 * sin(a), 3.2 + .42 * sin(a) + .03 * cos(a)), (.55 - .42 * cos(a) - .03 * sin(a), 3.2 - .42 * sin(a) + .03 * cos(a)), (.55 - .42 * cos(a) + .03 * sin(a), 3.2 - .42 * sin(a) - .03 * cos(a)), (.55 + .42 * cos(a) + .03 * sin(a), 3.2 + .42 * sin(a) - .03 * cos(a))]), "#4a2f28", out=.06) for a in (0, pi / 4, pi / 2, 3 * pi / 4)]
    b += lit(L, [(8.0, 1.4, 2.2, 3.6, 2), (4.4, 1.4, 2.2, 3.6, 2)], teak) + lit(R, [(4.0, 1.2, 1.7, 2.8, 2)], teak) + lit(L, [(8.0, .9, .45, .9, 1), (4.4, .9, .45, .9, 1)], teak)
    PALE, PIER, STONES = "#5a3a30", "#a59a90", ("#b5a898", "#8f867c", "#a08a7a")
    b += [q for a, z, g, base in ((-3.4, 2.6, 3.0, ("#b0786c", .35)), (2.6, 5.4, 2.8, ("#b0786c", .04)), (5.4, 9.2, 3.8, ("#b0786c", .04)), (9.2, 15.4, 3.1, ("#b0786c", .2))) for q in lane((a, -4.6 - .1 * a), (z, -4.6 - .1 * z), "pales", PALE, PIER, base, 1.35, g, wide=.5, cap="#7a3a38", stone=STONES)] + lane((-3.5, 10.0), (-3.4, -4.2), "pales", PALE, None, None, 1.3, 2.7) + spruce(5.0, -1.8, 2.2, 5.2, "#4a6440") + clump(-1.0, -2.6, 2.4, 2.6, "#7a9040", "#8a9c48")
    b += [slab(8.4, 13.4, -5.4, 1.4, 0, .05, "#9a948c")]
    aug("440050212", "Biały dom z kołem od wozu nad garażem, ul. Wspólna 15", "a white house under wine-red metal tiles, one long and one short slope to its gable: beneath the short one lie a loggia and a porch with brown pales, the window is flanked by brown shutters, and on the lower garage wing hangs an old cart wheel over the panelled gate; brown pales between piers of field stone.",
        [22.9777595, 53.8285125], 13.9, 11.4, colors(white, wine, teak, "#a5705c", chimney=brick), 3.0, b, cap=[.2, 13.7, 2.7, 9.8], low=[(4.02, 7.0, -1, 2.58, .05)], seen="the front, in August 2024 also the left end")
    # 17
    straw, taupe, umber = "#c4a468", "#6e5e4e", "#4a342c"
    F, M, N, L, R = ((1.9, 0), (6.8, 0)), ((8.3, 1.5), (10.3, 1.6)), ((11.1, .6), (16.3, .6)), left(11.8), side(16.3, 10.8)
    b = grained([slab(.02, 16.28, 1.62, 10.78, 2.9, 4.0, straw), slab(1.92, 6.78, .02, 4.0, 2.9, 5.3, straw)] + jerkin(0, 16.3, .6, 5.4, 10.8, 4.6, 8.2, 4.6, 3.4, straw, taupe, over=.6, ends=(.5, .5), cut=(1.6, 1.6), run=1.2) + gablet(2.2, 6.4, -.0, 5.4, 4.6, 5.9, 7.7, straw, taupe, over=.5, out=.6), straw, "brick")
    b += grained(lid(6.9, 11.0, .3, 4.6, 6.5, 7.6, straw, taupe, base=6.35, over=.3, out=.5), straw, "timber") + [slab(6.9, 11.0, .2, 1.6, 3.55, 3.8, umber), slab(6.95, 10.95, 1.62, 2.0, 3.8, 6.4, straw, pattern="brick")] + fins(6.95, 10.95, .28, 3.8, .95, "iron", umber) + [slab(t - .09, t + .09, .2, .38, 3.8, 6.4, "#7a4a30") for t in (7.0, 8.95, 10.9)] + leaf(((7, 1.62), (11, 1.62)), 1.4, .9, 3.8, 5.95, umber, None, ((.12, .88, .1, .93),)) + lit(((7, 1.62), (11, 1.62)), [(3.0, 1.2, 4.7, 5.95, 2)], umber)
    b += lit(F, [(1.65, 1.1, 4.95, 6.0, 2), (1.65, 1.2, 1.7, 3.1, 2)], umber, sill=umber) + lit(((6.8, 0), (8.3, 1.5)), [(1.0, .75, 1.6, 3.1, 1)], umber) + leaf(M, .7, 1.05, .35, 2.95, umber, None, ((.7, .9, .2, .9),)) + [on(N, .9, 3.9, .05, 2.6, umber, out=.05), slab(5.8, 11.4, -.6, 1.55, 0, .3, "#a58a78"), slab(6.6, 11.2, .1, 1.55, 3.3, 3.55, umber)] + joints(N, .95, 3.85, [.55, 1.05, 1.55, 2.05], "#38261f", out=.06)
    b += skylight(12.7, 2.2, (.6, 4.6), (5.4, 8.2)) + stack(12.6, 5.6, 7.6, 9.0, "#b5925c", .9, .6, pattern="brick") + lit(R, [(3.0, 1.3, 1.4, 2.8, 2), (7.6, 1.3, 1.4, 2.8, 2), (5.0, 1.2, 4.6, 5.9, 2)], umber) + lit(L, [(3.0, 1.3, 1.4, 2.8, 2), (7.6, 1.3, 1.4, 2.8, 2), (6.8, 1.2, 4.6, 5.9, 2)], umber) + foot((F, N, L, R), .3, "#7a6250") + [slab(t - .05, t + .05, d - .13, d - .02, .1, 4.5, umber) for t, d in ((6.7, 0), (11.2, .6), (16.2, .6))]
    P = "#b5853c"
    b += [q for a, z, g, base in ((4.6, 7.0, 2.4, (P, .3)), (7.0, 8.4, 1.4, None), (8.4, 14.0, 5.6, None), (14.0, 19.4, 5.4, (P, .4))) for q in lane((a, -5.0), (z, -5.2), "iron", "#2c2a2e", P, base, 1.35, g, wide=.55, cap="#6e4c40")] + cypress(4.2, -4.0, 1.5, 7.2, ("#3f6030", "#4a6c38", "#365428")) + cypress(9.0, -2.4, 1.3, 2.4, ("#5f8038", "#6d8c42", "#527030")) + tree(16.4, -3.6, 5.8, 1.0, 5.2, ("#6d9040", "#7d9e48", "#5f8036"), "#7a5a48") + [q for t, y in ((14.6, 3.8), (16.0, 4.6), (17.6, 4.2)) for q in clump(t, -4.6, .6, .5, "#a53a30", base=y)] + [slab(8.6, 15.8, -5.0, .5, 0, .05, "#9a908a")]
    aug("440049636", "Dom z żółtej cegły z drewnianą loggią, ul. Wspólna 17", "a house of yellow sand-lime brick under a grey-brown tiled roof with cut-off ends: a gable at the left, a timber loggia with thin iron rails in the middle, the brown garage gate at the right; a sumac with red candles leans over the fence of yellow brick piers.",
        [22.9775024, 53.8285120], 16.3, 11.8, colors(straw, taupe, umber, "#7a6250", door=umber, chimney="#b5925c"), 3.0, b, cap=[.3, 16.0, 1.9, 10.5], walls="brick", seen="the front in July 2012, from farther off in August 2024")


MONTHS.setdefault("2012-07-own", "one late spring, the year not recorded")
OWN = {"1106005698", "1106005686", "1314900518"}
OWN_PHOTO = {"name": "Owner's own photographs of the house from the street, one late spring, the year not recorded (visual reference only, not copied)",
             "url": "https://www.openstreetmap.org/", "license": "Private photographs; consulted as reference", "date": "unknown", "status": "Observed"}


def own_photographs(e):
    """An entry drawn from the owner's photographs instead of Street View."""
    e["sources"][-1] = dict(OWN_PHOTO, url=f"https://www.openstreetmap.org/way/{e['target'].rsplit('-', 1)[1]}")
    e["evidence"] = e["evidence"].replace("Street front read off Street View", "Read off the owner's photographs")
    return e


def octagon(s, y, r, n=24):
    return [(s + r * cos(2 * pi * k / n), y + r * sin(2 * pi * k / n)) for k in range(n)]


def roundel(line, s, y, r, low, high, wall_, tones, frame, bar, *, thick=.36, bars=13):
    """A garden wall pierced by a large round opening: the wall itself in wedges round the hole, stepped mouldings, a deep dark frame and upright bars."""
    n, R = 24, r + .62
    hole, edge = octagon(s, y, r, n), []
    for k in range(n):                                                        # the square the wedges fill
        c, z = cos(2 * pi * k / n), sin(2 * pi * k / n)
        f = min(R / abs(c) if abs(c) > 1e-6 else 99, (high - y if z > 0 else y - low) / abs(z) if abs(z) > 1e-6 else 99)
        edge.append((s + f * c, y + f * z))
    corner = {k: (s + a * R, high if b > 0 else low) for k, a, b in ((0, 1, 1), (1, -1, 1), (2, -1, -1), (3, 1, -1))}
    out = []
    for k in range(n):
        a, b, p, q = hole[k], hole[(k + 1) % n], edge[k], edge[(k + 1) % n]
        out.append(face(line, ring([a, p, q, b]), wall_, out=thick / 2, near=-thick / 2))
        for c in corner.values():                                             # a wedge that crosses a corner of the square takes the corner in
            if abs(p[0] - q[0]) > .01 and abs(p[1] - q[1]) > .01 and min(abs(p[0] - c[0]), abs(q[0] - c[0])) < .01 and min(abs(p[1] - c[1]), abs(q[1] - c[1])) < .01:
                out.append(face(line, ring([p, c, q]), wall_, out=thick / 2, near=-thick / 2))
    for i, tone in enumerate(tones):                                          # the mouldings, each ring a little further out and wider
        ra, rb = r + .12 + .13 * i, r + .25 + .13 * i
        A, B = octagon(s, y, ra, n), octagon(s, y, rb, n)
        out += [face(line, ring([A[k], B[k], B[(k + 1) % n], A[(k + 1) % n]]), tone, out=thick / 2 + .09 - .025 * i, near=thick / 2 - .01) for k in range(n)]
    A, B = octagon(s, y, r - .07, n), octagon(s, y, r + .13, n)
    out += [face(line, ring([A[k], B[k], B[(k + 1) % n], A[(k + 1) % n]]), frame, out=thick / 2 + .13, near=-thick / 2 - .06) for k in range(n)]
    for k in range(1, bars):
        x = -r + 2 * r * k / bars
        h = (r * r - x * x) ** .5
        out.append(on(line, s + x - .022, s + x + .022, y - h, y + h, bar, out=.03, near=-.03))
    return out


def eaves(t0, t1, d0, d1, over, y, color, *, drop=.2, step=.3):
    """A deep boxed eave in two steps under a hipped roof: the upper fascia right at the edge, the lower one drawn in."""
    a, z, n, f = t0 - over, t1 + over, d0 - over, d1 + over
    return [slab(a, z, n, f, y - drop, y, color), slab(a + step, z - step, n + step, f - step, y - drop * 2, y - drop + .01, color)]


DATES.update({
    "439609947": (1998, 2009, "house with a porch gable on two columns"),
    "440236733": (1996, 2008, "house with an arched garage gate and an arched porch"),
    "440237529": (2008, 2012, "new house with a tall gable over the porch, still without a garden in July 2012"),
    "1106005670": (2008, 2012, "bungalow of two wings, still in bare render in July 2012"),
    "1106005698": (2013, 2020, "villa with a raised middle, a garage wing and a walled court"),
    "1106005686": (2014, 2021, "villa with deep eaves and corner windows"),
    "1314900518": (2016, 2021, "garage of the villa beside it"),
})


def derak(street):
    """Derak: the four houses that already stood in 2012, and the two villas photographed by the owner."""
    jul, own = houses(street("ulica Derak", "2012-07")), houses(street("ulica Derak", "2012-07-own"))
    # 2
    ivory, slate, wine, moss = "#dcd8c0", "#50564f", "#5a3436", "#2f4238"
    F, L, R = wall(12.1), left(12.5), side(12.1, 12.6)
    P = ((4.9, -1.2), (9.0, -1.2))
    b = jerkin(0, 12.1, 0, 5.2, 10.6, 4.3, 8.4, 4.2, 2.9, ivory, slate, over=.6, ends=(.6, .6), cut=(2.8, 2.8), run=2.6) + gablet(4.9, 9.0, -1.2, 5.0, 3.15, 4.9, 6.35, ivory, wine, over=1.0, out=.35) + [body([(3.8, 4.55), (6.95, 6.52), (6.95, 6.6), (3.7, 4.6)], -1.4, 3.2, slate), body([(6.95, 6.52), (10.1, 4.55), (10.2, 4.6), (6.95, 6.6)], -1.4, 3.2, slate)]
    arch_ = [(1.05 + 2.0 * k / 8, 4.0 + .9 * sin(pi * k / 8)) for k in range(9)]
    b += [face(P, [(.95, 3.62), (3.15, 3.62), (3.15, 4.02), *[(x * 1.0, y + .1) for x, y in arch_[::-1]], (.95, 4.02)], "#c4a857", out=.02), face(P, [(1.05, 3.72), (3.05, 3.72), *arch_[::-1]], moss, out=.04)] + [face(P, ring([(1.15 + .64 * k, 3.82), (1.7 + .64 * k, 3.82), (1.7 + .64 * k, 4.0 + .62 * (.75, 1.1, .75)[k]), (1.15 + .64 * k, 4.0 + .62 * (.3, 1.1, .75)[k])]), "#6a7672", out=.06) for k in range(3)]
    b += [slab(t - .16, t + .16, -1.1, -.78, .5, 3.2, "#cfcab6") for t in (5.15, 8.75)] + lit(F, [(3.42, 1.05, 1.48, 2.82, 2), (6.69, 1.05, 1.42, 2.8, 2)], moss, case="#c4a857", wide=.09, sill="#8a4a38") + leaf(F, 8.95, .98, .5, 2.6, "#2f4a3c", "#c4a857") + [slab(4.6, 10.6, -1.5, 0, 0, .48, "#a5563f"), slab(8.2, 10.6, -2.0, -1.5, 0, .3, "#a5563f")]
    b += foot((F, L, R), .35, "#8f8a80") + skylight(4.4, 1.7, (0, 4.3), (5.2, 8.4)) + stack(8.6, 3.0, 6.6, 9.0, "#a5482f", .85, .75, pattern="brick") + stack(3.8, 8.0, 6.2, 8.8, "#a5482f", .7, pattern="brick") + [on(F, 9.75, 9.95, 2.8, 3.1, "#2f3032", out=.16)]
    b += lit(R, [(3.2, 1.3, 1.45, 2.8, 2), (7.4, 1.3, 1.45, 2.8, 2)], moss, case="#c4a857", wide=.09) + lit(L, [(3.4, 1.3, 1.45, 2.8, 2), (8.0, 1.3, 1.45, 2.8, 2)], moss, case="#c4a857", wide=.09)
    b += [slab(-2.6, 0, 2.2, 7.0, 3.2, 3.4, "#cfcab6")] + crossrail(((-2.55, 6.9), (-2.55, 2.25)), 0, 4.65, 3.4, .95, "#5a4034", 3) + crossrail(((-2.55, 2.25), (0, 2.25)), 0, 2.5, 3.4, .95, "#5a4034", 2) + [slab(t, t + .14, d, d + .14, 0 if t < -1 else 3.4, 5.9, "#5a4034") for t in (-2.6, -.2) for d in (2.2, 6.8)] + [sheet(-3.0, .4, 1.8, 7.3, 5.85, 6.7, slate, axis="t", over=0)]
    b += lane((-5.6, -5.4), (17.0, -3.6), "iron", "#33363c", None, ("#8a8680", .15), 1.35, 3.3) + [on(((-5.6, -5.4), (17.0, -3.6)), 3.3 * k - .12, 3.3 * k + .12, -.1, 1.5, "#33363c", out=.12, near=-.12) for k in range(7)]
    b += clump(-3.8, -3.2, 2.8, 3.0, "#6a4644", "#7a5450") + clump(-.6, -2.8, 2.6, 2.8, "#8aa040", "#a5a848") + clump(2.6, -2.9, 2.8, 1.9, "#a5b08a", "#8a9c6c") + clump(6.4, -2.4, 1.6, .9, "#7a3440", "#8a4048") + clump(8.6, -2.4, 1.9, 1.1, "#7a2c40", "#8a3a4a") + clump(11.4, -2.0, 2.6, 3.4, "#a5b092", "#8a9c78") + clump(14.0, -2.2, 3.0, 2.9, "#4a343c", "#5a4048")
    jul("439609947", "Dom z półokrągłym oknem nad gankiem, ul. Derak 2", "an ivory house under dark shingles with its ends cut off: a wide gable on two columns over the porch, an arched window in it, every opening edged in ochre with dark green frames, a green door and terracotta steps; on the left side a roofed timber balcony on posts. The garden is a border of variegated and dark red shrubs behind a dark iron fence.",
        [22.9531989, 53.8537098], 12.1, 12.6, colors(ivory, slate, moss, "#8f8a80", door="#2f4a3c", chimney="#a5482f"), 3.1, b, cap=[.2, 11.9, .2, 10.4], low=[(-1, 3.6, 10.6, 13, 2.8), (7.8, 13, 10.6, 13, 2.8)], seen="the front")
    # 4
    lime, cherry, rose, brick = "#c4c288", "#7a2838", "#a02c38", "#a5503a"
    F, L, R = wall(11.4), left(12.2), side(11.4, 12.2)
    b = jerkin(0, 11.4, 0, 6.6, 12.2, 3.75, 8.4, 3.75, 2.9, lime, cherry, over=.7, ends=(.6, .6), cut=(2.4, 2.4), run=2.2) + gablet(4.0, 6.9, 1.0, 6.0, 3.8, 5.9, 7.2, lime, cherry, over=.55, out=.6) + lit(((4.0, 1.0), (6.9, 1.0)), [(1.4, 2.0, 4.75, 5.75, 2)], WHITE)
    b += [on(F, .5, 3.6, .75, 2.6, "#8a8458", out=.02), face(F, [(.5, 2.6), (3.6, 2.6), (3.45, 3.0), (2.95, 3.3), (2.05, 3.45), (1.15, 3.3), (.65, 3.0)], "#8a8458", out=.02)] + lit(F, [(2.3, 1.2, 1.7, 2.95, 2)], WHITE, out=.03) + grid(wall(11.4, -.06), .5, 2.6, .75, .8, "boards", "#a5502e")
    b += [on(F, 5.7, 8.2, .05, 2.4, rose, out=.05), face(F, [(5.7, 2.4), (8.2, 2.4), (8.0, 2.85), (7.5, 3.15), (6.95, 3.25), (6.4, 3.15), (5.9, 2.85)], rose, out=.05), on(F, 5.6, 8.3, 2.42, 2.5, "#8a2430", out=.07)] + [on(F, 5.7 + .31 * k, 5.72 + .31 * k, .05, 2.4, "#7e222c", out=.065) for k in range(1, 8)] + lit(F, [(10.0, 1.2, 1.5, 2.8, 2)], WHITE)
    b += lit(R, [(2.8, 1.3, 1.5, 2.8, 2), (7.0, 1.3, 1.5, 2.8, 2), (6.4, 1.3, 4.5, 5.7, 2)], WHITE) + lit(L, [(4.0, 1.3, 1.5, 2.8, 2), (8.6, 1.3, 1.5, 2.8, 2), (5.6, 1.3, 4.5, 5.7, 2)], WHITE) + foot((F, L, R), .55, "#8a8458") + stack(6.4, 7.0, 7.8, 9.4, brick, .9, .6, pattern="brick") + stack(9.4, 5.0, 6.8, 9.6, brick, .7, pattern="brick") + [slab(11.4, 13.4, 6.0, 9.4, .4, .6, "#a5563f")]
    b += lane((8.6, -5.0), (17.6, -4.4), "slats", "#3f5a3c", brick, (brick, .45), 1.4, 4.5, wide=.5, cap="#b55a3c") + lane((4.6, -5.3), (8.4, -5.0), "slats", "#3f5a3c", brick, None, 1.4, 3.8, wide=.5, cap="#b55a3c") + lane((3.2, -5.5), (4.5, -5.3), "iron", "#3a2f2c", brick, None, 1.4, 1.3, wide=.5, cap="#b55a3c") + lane((-9.0, -6.4), (3.0, -5.5), "slats", "#3f5a3c", None, None, 1.3, 2.6)
    b += tree(14.4, -2.6, 4.4, 1.0, 5.4, ("#5f7e3a", "#6d8c44", "#547232")) + clump(12.4, -1.0, 2.4, 2.4, "#6d8c3c", "#5f7e3a") + spruce(-6.0, 1.5, 2.6, 3.4, "#6f8f8a") + clump(-3.6, 1.0, 2.4, 1.6, "#d5cfae", "#8a9c5c")
    jul("440236733", "Oliwkowy dom z łukową bramą garażu, ul. Derak 4", "a pale olive house under wine-red metal tiles: a red garage gate with a round head beside an arched porch railed in orange boards, a wide gabled dormer above; green slats of half-round timber between brick piers with pointed caps.",
        [22.9533609, 53.8539225], 11.4, 12.2, colors(lime, cherry, WHITE, "#8a8458", chimney=brick), 3.0, b, seen="the front and, in part behind a tree, the right end")
    # 13
    butter, ruby, maple, oxblood = "#dcc98c", "#963a2c", "#5a3828", "#6e2a34"
    F, Q, L, R = wall(6.3), ((6.3, 2.0), (10.0, 2.0)), left(9.8), ((10.0, 2.0), (10.0, 11.8))
    b = villa(0, 10.0, 0, 11.8, 4.3, 8.5, ruby, over=.75, gap=(2.5, 5.9), dm=2.5) + [slab(.02, 6.28, .02, 9.78, 3.2, 4.25, butter), slab(3.25, 9.98, 2.02, 11.78, 3.2, 4.25, butter), slab(6.2, 9.98, .02, 2.1, 3.3, 4.2, butter)]
    b += [body([(2.55, 3.4), (5.85, 3.4), (5.85, 6.15), (4.2, 7.9), (2.55, 6.15)], -.05, 5.5, butter), pitch(1.3, 4.95, 4.2, 8.05, -1.0, 6.0, ruby), pitch(4.2, 8.05, 7.1, 4.95, -1.0, 6.0, ruby), pitch(1.35, 4.8, 4.2, 7.9, -1.05, -1.0, maple, .25), pitch(4.2, 7.9, 7.05, 4.8, -1.05, -1.0, maple, .25), pitch(1.4, 4.86, 4.2, 7.95, -.95, -.05, maple, .06), pitch(4.2, 7.95, 7.0, 4.86, -.95, -.05, maple, .06)]
    U = wall(6.3, -.05)
    b += [on(U, 3.45, 4.85, 4.0, 5.6, maple, out=.03), face(U, [(3.45, 5.6), (4.85, 5.6), (4.7, 5.95), (4.4, 6.15), (3.9, 6.15), (3.6, 5.95)], maple, out=.03), on(U, 3.55, 4.1, 4.1, 5.6, "#4d575c", out=.05), on(U, 4.2, 4.75, 4.1, 5.6, "#4d575c", out=.05), face(U, [(3.55, 5.62), (4.1, 5.62), (4.1, 6.05), (3.92, 6.03), (3.68, 5.88)], "#4d575c", out=.05), face(U, [(4.2, 5.62), (4.75, 5.62), (4.62, 5.88), (4.38, 6.03), (4.2, 6.05)], "#4d575c", out=.05)]
    b += [slab(2.0, 6.3, -.75, 0, 3.4, 3.8, butter), slab(1.95, 6.35, -.8, 0, 3.72, 3.84, maple)] + lit(F, [(.95, 1.25, 1.6, 3.0, 2), (3.4, .5, 1.85, 3.05, 1), (4.4, .5, 1.85, 3.05, 1)], maple, sill=maple) + foot((F, L, R), .5, oxblood) + leaf(Q, .85, .95, .72, 2.9, "#6a3a22", maple, ((.42, .6, .3, .8),)) + lit(Q, [(2.45, .5, 1.95, 3.1, 1)], maple) + [on(Q, 1.75, 1.95, 3.1, 3.35, "#2f3032", out=.14)]
    b += [slab(9.55, 9.95, .05, .45, .7, 3.35, butter), slab(6.3, 10.1, -.1, 2.0, 0, .7, "#a5a5a2"), slab(6.2, 10.4, -.45, 0, 0, .47, "#a5a5a2"), slab(6.1, 10.7, -.8, -.4, 0, .24, "#a5a5a2")] + stack(6.6, 6.2, 7.8, 9.1, "#6a2c28", .7, pattern="brick")
    b += lit(R, [(3.0, 1.2, 1.6, 3.0, 2), (6.6, 1.2, 1.6, 3.0, 2)], maple, sill=maple) + lit(L, [(3.0, 1.2, 1.6, 3.0, 2), (7.0, 1.2, 1.6, 3.0, 2)], maple, sill=maple) + [slab(-.7, 0, -.8, -.74, 3.75, 3.92, maple), slab(6.9, 10.7, -.82, -.76, 3.75, 3.92, maple)]
    jul("440237529", "Kremowy dom z wysokim szczytem, ul. Derak 13", "a buttery-yellow house under red-brown metal tiles: a narrow gable with deep dark soffits stands over the front with one tall arched window on a ledge, the entrance is cut into the right corner behind a square pillar up three broad steps. In the picture the ground round it was still bare; the round veranda seen behind it on the newer aerial photograph is not drawn.",
        [22.9509136, 53.8546421], 10.0, 11.8, colors(butter, ruby, maple, oxblood, door="#6a3a22", chimney="#6a2c28"), 3.15, b, cap=[.2, 6.1, .2, 9.6], low=[(6.32, 11, -1, 1.98, .05)], seen="the front")
    # 15
    ash, clay, umber = "#b0b0ac", "#b0603f", "#54342c"
    G, S, M, L, R = wall(6.6), ((6.6, 0), (6.6, 5.8)), ((6.6, 5.8), (13.8, 4.8)), left(17.7), side(13.8, 17.8)
    b = hipblocks(0, 6.6, 0, 12.0, 3.9, 6.1, clay, over=.8) + villa(0, 13.8, 4.8, 17.7, 3.9, 7.7, clay, over=.8) + [slab(.02, 6.58, .02, 8, 2.9, 3.8, ash), slab(.02, 13.78, 5.82, 17.68, 2.9, 3.8, ash), slab(9.9, 13.78, 4.82, 6, 2.9, 3.8, ash)] + flank(R, 8.4, 12.0, 4.0, 3.6, 4.9, 6.5, ash, clay, over=.4, out=.3)
    b += gate_panel(G, 1.0, 4.6, 2.6, "#5f6264", "#4a4d50") + lit(S, [(1.9, 1.3, 1.6, 2.95, 2)], umber, sill=umber) + leaf(M, 1.3, 1.0, .5, 2.75, "#6a3428", umber) + lit(M, [(5.7, 1.45, 1.65, 3.0, 2), (4.0, .6, 1.65, 3.0, 1)], umber, sill=umber) + lit(R, [(9.0, 1.2, 1.95, 3.0, 2), (12.1, 1.0, .5, 2.95, 1), (14.7, 1.2, 1.7, 3.0, 2), (6.2, .8, 1.75, 3.0, 1)], umber, sill=umber)
    b += [face(R, [(9.0, 4.95), (11.4, 4.95), (11.1, 5.5), (10.2, 5.95), (9.3, 5.5)], umber, out=.04), face(R, [(9.2, 5.05), (11.2, 5.05), (10.95, 5.45), (10.2, 5.8), (9.45, 5.45)], "#4d575c", out=.06)] + lit(L, [(4.0, 1.3, 1.6, 2.9, 2), (10.0, 1.3, 1.6, 2.9, 2), (14.0, 1.3, 1.6, 2.9, 2)], umber) + foot((G, S, M, L, ((13.8, 4.8), (13.8, 17.8))), .3, "#4a4c4e")
    b += [slab(6.6, 10.4, 3.6, 5.4, 0, .4, "#a5a19a"), slab(9.7, 9.9, 4.6, 4.8, .4, 3.5, ash)] + skylight(7.4, 8.0, (4.8, 3.9), (11.2, 7.7)) + stack(7.0, 12.0, 6.6, 9.2, "#8a4030", 1.0, .6, pattern="brick") + stack(10.4, 9.0, 6.2, 8.0, "#8a4030", .8, .6, pattern="brick") + [slab(13.75, 13.87, 4.6, 4.72, .1, 3.7, "#a03c2c"), slab(6.55, 6.67, -.14, -.02, .1, 3.7, "#a03c2c")]
    b += [q for t, d in ((9.2, 2.6), (11.0, 2.8), (12.8, 2.4), (14.6, 1.6)) for q in clump(t, d, 1.6, .9, "#5f8038", "#6d8c42")] + [slab(1.2, 4.4, -2.6, -1.2, 0, 1.8, "#a5754c"), slab(1.1, 4.5, -2.7, -1.1, 1.8, 1.92, "#8a6440")]
    jul("1106005670", "Parterowy dom o dwóch skrzydłach, ul. Derak 15", "a long low house in bare grey render under an orange tiled roof of many hips: the garage wing comes forward, the brown door stands in the inner corner, a small arched window looks out of a gable on the side; red-brown gutters and tall brick chimneys. It is shown as in July 2012, before it was painted.",
        [22.9506245, 53.8547152], 13.8, 17.8, colors(ash, clay, umber, "#4a4c4e", door="#6a3428", chimney="#8a4030"), 2.95, b, seen="the front and the right side")
    # the villa with the round opening in its wall
    cream, night, tar, pale = "#ddd4c2", "#3f4349", "#2c3038", "#e8dfc9"
    G, S, W1, REC, W2, E1, E2, L = wall(10.1), ((10.1, 0), (10.1, 5.5)), ((10.1, 5.5), (14.3, 5.5)), ((14.3, 7.6), (20.2, 7.6)), ((20.2, 5.5), (24.9, 5.5)), ((24.9, 5.5), (25.0, 10.5)), ((26.7, 10.6), (26.7, 15.4)), left(12.9)
    b = hipblocks(0, 10.1, 0, 18.3, 3.85, 7.05, night, over=1.0) + eaves(0, 10.1, 0, 18.3, 1.0, 3.42, tar) + villa(8.0, 26.7, 5.5, 20.2, 3.85, 8.4, night, over=1.0) + eaves(10.4, 25.0, 5.5, 20.2, 1.0, 3.42, tar) + [slab(24.0, 27.6, 9.6, 21.0, 3.1, 3.42, tar)]
    b += [slab(13.5, 20.7, 5.0, 11.0, 3.4, 6.35, cream)] + hipblocks(13.5, 20.7, 5.0, 13.4, 6.75, 8.95, night, over=1.05) + eaves(13.5, 20.7, 5.0, 13.4, 1.05, 6.42, tar)
    # the canopy over the porch
    b += [sheet(12.4, 21.6, 2.7, 5.1, 3.5, 4.75, night, over=0, thick=.13), slab(11.6, 22.0, 2.62, 2.7, 3.2, 3.62, tar), slab(11.9, 21.7, 2.7, 5.5, 3.1, 3.42, tar), sheet(11.6, 12.4, 2.7, 5.5, 3.5, 4.6, night, over=0, thick=.13), sheet(21.6, 22.0, 2.7, 5.5, 3.5, 4.6, night, over=0, thick=.13)]
    U = ((13.5, 5.0), (20.7, 5.0))
    b += [q for a in (0, 6.2) for q in (on(U, a + .0, a + 1.0, 4.6, 6.05, cream, out=.22), on(U, a - .06, a + 1.06, 6.05, 6.2, pale, out=.28), on(U, a - .06, a + 1.06, 4.6, 4.75, pale, out=.28))]
    head = lambda x: 5.55 + .38 * (1 - ((x - 3.6) / 1.95) ** 2)  # noqa: E731
    b += [face(U, [(1.55, 4.85), (5.65, 4.85), (5.65, 5.62), (4.9, 5.92), (3.6, 6.08), (2.3, 5.92), (1.55, 5.62)], pale, out=.05), face(U, [(1.68, 4.95), (5.52, 4.95), *[(5.52 - .48 * k, head(5.52 - .48 * k)) for k in range(9)]], "#f0e8d4", out=.07)] + [face(U, [(a, 5.03), (z, 5.03), (z, head(z) - .08), (a, head(a) - .08)], "#8f9aa0", out=.09) for a, z in ((1.78, 2.62), (2.72, 3.55), (3.65, 4.48), (4.58, 5.42))]
    for t in (13.8, 15.35, 18.75, 20.3):                                      # the square pillars, each with a panel and a stepped head
        b += [slab(t - .22, t + .22, 3.1, 3.54, .1, 3.15, cream), slab(t - .3, t + .3, 3.02, 3.62, 2.72, 2.82, pale), slab(t - .34, t + .34, 2.98, 3.66, 2.98, 3.15, pale), slab(t - .3, t + .3, 3.02, 3.62, .05, .3, tar), slab(t - .13, t + .13, 3.07, 3.1, .6, 2.6, pale)]
    arch_ = [(k * 3.0 / 10, 2.78 + .3 * sin(pi * k / 10)) for k in range(11)]
    b += [face(((15.55, 3.3), (18.55, 3.3)), ring([(a[0], a[1]), (c[0], c[1]), (c[0], 3.15), (a[0], 3.15)]), cream, out=.15, near=-.15) for a, c in zip(arch_, arch_[1:])] + [slab(14.0, 15.1, 3.18, 3.46, 2.75, 3.15, cream), slab(19.0, 20.1, 3.18, 3.46, 2.75, 3.15, cream)]
    b += [prism([(17.05 + r * 1.25 * cos(pi + pi * k / 12), 3.5 + r * .62 * sin(pi + pi * k / 12)) for k in range(13)], 0, y, "#d5c7a8") for r, y in ((2.75, .12), (2.35, .26))] + [slab(13.5, 20.6, 3.4, 7.8, 0, .27, "#cfc4ac"), slab(12.9, 21.0, 3.0, 5.5, 0, .1, "#4a4d52")]
    b += leaf(REC, 2.75, 1.0, .3, 2.65, "#e2d9c4", pale, ((.3, .7, .35, .85),)) + lit(REC, [(1.95, .42, .5, 2.6, 1), (3.55, .42, .5, 2.6, 1)], pale, glass="#6a767a") + [on(REC, 1.5, 4.0, 2.7, 2.95, pale, out=.06), on(REC, 1.55, 1.68, .3, 2.7, pale, out=.06), on(REC, 3.82, 3.95, .3, 2.7, pale, out=.06), slab(18.9, 20.0, 5.6, 6.3, .27, .7, "#8a6a5c"), slab(18.9, 20.0, 6.15, 6.35, .7, 1.15, "#8a6a5c")]
    barred = lambda ln, spec: lit(ln, [(s, w, .62, 2.5, 2) for s, w in spec], "#f0e8d4", case=pale, wide=.17, glass="#7f8c90") + [on(ln, s - w / 2, s + w / 2, y, y + .035, "#f0e8d4", out=.09) for s, w in spec for y in (1.22, 1.85)] + [on(ln, s - w / 2 - .25, s + w / 2 + .25, .34, .45, pale, out=.12) for s, w in spec]  # noqa: E731
    b += barred(W1, [(2.2, 1.35)]) + barred(W2, [(2.35, 1.45)]) + barred(E1, [(2.4, 1.3)]) + barred(((25.0, 10.5), (26.7, 10.5)), [(.85, .7)]) + barred(E2, [(2.4, 1.4)]) + barred(L, [(4.0, 1.2), (9.0, 1.2)])
    b += [on(G, 1.0, 7.7, .05, 2.5, "#eadfbd", out=.05)] + joints(G, 1.05, 7.65, [.54, 1.03, 1.52, 2.01], "#cfc4a2", out=.066) + [face(G, [(.8, 2.5), (7.9, 2.5), (7.9, 2.62), (6.4, 2.86), (4.35, 2.94), (2.3, 2.86), (.8, 2.62)], pale, out=.04), on(G, 4.25, 4.45, 2.98, 3.08, "#b59a5c", out=.12)] + [q for ln, s in ((G, 9.35), (G, .1), (S, .1), (W2, 4.0)) for q in (on(ln, s, s + .65, .1, 3.0, cream, out=.12), on(ln, s - .04, s + .69, 2.28, 2.42, pale, out=.16), on(ln, s - .04, s + .69, 2.86, 3.02, pale, out=.16), on(ln, s + .16, s + .49, 2.5, 2.8, pale, out=.14))]
    b += joints(W1, .1, 4.1, [.9, 1.5, 2.1, 2.7], "#cbc2b0", out=.015) + joints(W2, .1, 4.6, [.9, 1.5, 2.1, 2.7], "#cbc2b0", out=.015) + [slab(10.12, 10.24, 5.25, 5.37, .1, 3.2, tar), slab(24.9, 25.02, 5.36, 5.48, .1, 3.2, tar)] + stack(9.2, 9.8, 5.6, 8.1, "#33363c", 1.0, .7, pattern="brick", cap="#26282c") + [slab(8.6, 9.8, 9.35, 10.25, 7.75, 7.9, "#33363c")] + foot((G, S, W1, W2, E1, E2, L), .12, "#4a4d52")
    # the court: a cobbled drive round a small island, clipped balls and the hedge
    COBBLE = "#9c9a96"
    b += [prism([(17.2 + 8.6 * cos(2 * pi * k / 28), -5.6 + 7.4 * sin(2 * pi * k / 28)) for k in range(28)], .0, .05, COBBLE), slab(.4, 12.0, -13.2, -.02, 0, .045, COBBLE), slab(6.4, 12.0, -17.7, -13.2, 0, .045, COBBLE), slab(10.2, 24.0, .4, 5.4, 0, .04, COBBLE), prism([(16.9 + 2.6 * cos(2 * pi * k / 20), -5.0 + 2.2 * sin(2 * pi * k / 20)) for k in range(20)], .0, .1, "#8aa84c")]
    b += tree(16.9, -5.0, 2.7, 1.9, 4.2, ("#5a2434", "#6a2c3c", "#4a1e2c"), "#8a7468") + [q for t, d in ((13.0, 2.2), (21.2, 2.2)) for q in (slab(t - .33, t + .33, d - .33, d + .33, 0, .55, "#eceae4"), slab(t - .03, t + .03, d - .03, d + .03, .55, .9, "#6a5a48"), dict(rect_m=[t - .42, t + .42, d - .42, d + .42], from_m=.8, to_m=1.6, shape="bush", color="#4d7034", top="#5f8240"))]
    b += [dict(rect_m=[round(t - .36, 2), round(t + .36, 2), round(d - .36, 2), round(d + .36, 2)], from_m=-.05, to_m=.62, shape="bush", color=("#3f5f2c", "#4a6c34")[k % 2], top="#567a3c") for k, (t, d) in enumerate([(10.8, 1.2), (10.9, 2.5), (11.3, 4.3), (12.3, 4.6), (22.4, 4.7), (23.2, 4.7), (24.0, 4.7), (24.7, 4.7), (25.5, 9.8)])]
    b += [q for t, d, y in ((13.2, -14.6, 2.0), (15.0, -13.4, 1.9), (16.2, -14.2, 2.1)) for q in (slab(t - .04, t + .04, d - .04, d + .04, 0, .9, "#7a6a54"), dict(rect_m=[t - .5, t + .5, d - .5, d + .5], from_m=.8, to_m=y, shape="bush", color="#6d9034", top="#83a640"))] + hedge_in(29.6, 31.0, -16.6, 38.0, 0, 2.6, ("#5f7c34", "#6d8a3c", "#547030")) + hedge_in(-3.6, -2.5, -12.6, 32.0, 0, 2.2, ("#4d6c30", "#5a7a38", "#436028"))
    # the gatehouse, the gate and the wall with the round opening
    WL = ((12.9, -17.95), (30.6, -18.35))
    b += [slab(-3.4, 5.6, -17.9, -13.9, 0, 2.55, cream)] + villa(-3.4, 5.6, -17.9, -13.9, 3.0, 4.35, night, over=.55) + [slab(-3.85, 6.05, -18.35, -13.45, 2.72, 2.9, tar)] + [slab(-3.4 - .07 * k, 5.6 + .07 * k, -17.9 - .07 * k, -13.9 + .07 * k, 2.0 + .17 * k, 2.16 + .17 * k, (pale, cream)[k % 2]) for k in range(1, 4)] + [on(((-3.4, -17.9), (5.6, -17.9)), 1.2, 2.3, .1, 2.0, "#5a4a40", out=.04)] + lit(((5.6, -17.9), (5.6, -13.9)), [(2.0, .8, 1.0, 1.9, 1)], tar)
    gate = ((6.0, -17.8), (11.9, -17.9))
    top_ = lambda s: 1.45 + .45 * sin(pi * s / 5.9)  # noqa: E731
    b += [on(gate, 5.9 * k / 34 - .02, 5.9 * k / 34 + .02, .12, top_(5.9 * k / 34), "#1f2124", out=.02, near=-.02) for k in range(35)] + [face(gate, ring([(s, top_(s) - e), (s + .59, top_(s + .59) - e), (s + .59, top_(s + .59) - e + .06), (s, top_(s) - e + .06)]), "#1f2124", out=.035, near=-.035) for s in [.59 * k for k in range(10)] for e in (.0, .28)] + [on(gate, 0, 5.9, .1, .16, "#1f2124", out=.035, near=-.035)]
    b += [slab(12.0, 12.9, -18.4, -17.5, 0, 2.6, cream), slab(11.85, 13.05, -18.55, -17.35, 2.6, 2.75, tar), slab(11.95, 12.95, -18.45, -17.45, 2.3, 2.42, pale)]
    long = 17.7
    b += roundel(WL, 3.9, 1.38, 1.02, -.1, 2.95, cream, (pale, cream, pale), "#26282c", "#17181a") + [on(WL, 0, 2.26, -.1, 2.95, cream, out=.18, near=-.18), on(WL, 5.54, 7.4, -.1, 2.95, cream, out=.18, near=-.18), on(WL, 0, 7.4, 2.95, 3.09, tar, out=.26, near=-.26), on(WL, 7.4, long, -.1, 1.7, cream, out=.16, near=-.16), on(WL, 7.4, long, 1.7, 1.82, tar, out=.23, near=-.23)]
    b += [on(WL, s, s + .5, -.1, 2.0, cream, out=.24, near=-.24) for s in (7.3, 10.7, 14.1, 17.3)] + [on(WL, s - .06, s + .56, 2.0, 2.12, tar, out=.3, near=-.3) for s in (7.3, 10.7, 14.1, 17.3)]
    own("1106005698", "Kremowa willa z okrągłym oknem w murze, ul. Derak", "a cream villa under graphite tiled hipped roofs with deep eaves in dark steps: the raised middle has a hipped roof of its own and a low arched window of four panes between two square piers, below it a tiled canopy shelters a porch with four panelled pillars, a shallow arch and a rounded step; a glazed front door, barred windows in broad frames, a cream garage gate in the west wing. A cobbled drive runs round an island with a red-leaved maple, past clipped balls and white planters; towards the street stands a wall with stepped mouldings, pierced by a large round opening with a dark frame and black bars, a gatehouse with a tiled hipped roof and a black gate with an arched top.",
        [22.9521970, 53.8546030], 26.7, 21.0, colors(cream, night, "#f0e8d4", "#4a4d52", door="#e2d9c4", chimney="#33363c"), 3.1, b, cap=[.3, 9.8, .3, 12.6], seen="the front, the court and the wall by the street, part of them from the gate and part through the round opening; the drive, the hedges and the gatehouse are placed from the aerial photograph")
    # the villa at the bend
    white, flint, ink, smoke = "#e9e8e4", "#4b4c50", "#2a2f3a", "#6a6c70"
    N, NT, NE_, NW, WL_, EL = ((5.6, 0), (14.1, 0)), ((5.6, -.02), (14.1, -.02)), ((0, 3.1), (5.6, 3.1)), ((14.1, 3.0), (17.7, 3.0)), ((17.7, 3.0), (17.7, 12.9)), ((0, 11.4), (0, 3.1))
    EU, NSIDE, WSIDE = ((4.9, 11.4), (4.9, 3.1)), ((5.6, 3.1), (5.6, 0)), ((14.1, 0), (14.1, 3.0))
    b = [slab(5.62, 14.08, .02, 13.0, 3.0, 6.55, white), slab(4.9, 17.68, 3.05, 12.88, 3.0, 6.55, white)] + villa(4.9, 17.7, 3.0, 12.9, 6.95, 9.45, flint, over=1.15) + hipblocks(5.6, 14.1, 0, 9.0, 6.95, 9.0, flint, over=1.1) + eaves(4.9, 17.7, 3.0, 12.9, 1.15, 6.55, ink, step=.4) + eaves(5.6, 14.1, 0, 9.0, 1.1, 6.57, ink, step=.4)
    b += [slab(.02, 5.6, 3.12, 11.38, 3.0, 3.35, white)] + villa(0, 6.6, 3.1, 11.4, 3.85, 5.7, flint, over=1.0) + eaves(0, 5.0, 3.1, 11.4, 1.0, 3.48, ink, step=.35) + [slab(7.82, 18.58, 12.9, 21.08, 3.0, 3.35, white)] + hipblocks(7.8, 18.6, 12.4, 21.1, 3.85, 5.8, flint, over=1.0) + eaves(7.8, 18.6, 13.6, 21.1, 1.0, 3.48, ink, step=.35)
    b += [slab(10.0, 10.75, 2.2, 2.95, 7.4, 10.9, "#2f3136", pattern="brick"), slab(9.92, 10.83, 2.12, 3.03, 10.9, 11.05, "#26282c")]
    dk = "#24282f"
    corner = lambda t, d, way, wide_, deep_, y0, y1: [slab(min(t, t + way * wide_), max(t, t + way * wide_), d - .05, d + .02, y0, y1, dk), slab(min(t - way * .05, t + way * .02), max(t - way * .05, t + way * .02), d, d + deep_, y0, y1, dk)] + [slab(min(t + way * a, t + way * z), max(t + way * a, t + way * z), d - .07, d, y0 + .08, y1 - .08, "#6f7d84") for a, z in ((.1, wide_ / 2 - .05), (wide_ / 2 + .05, wide_ - .08))] + [slab(min(t - way * .07, t), max(t - way * .07, t), d + a, d + z, y0 + .08, y1 - .08, "#6f7d84") for a, z in ((.1, deep_ / 2 - .05), (deep_ / 2 + .05, deep_ - .08))]  # noqa: E731
    b += corner(5.6, 0, 1, 2.6, 2.4, 4.15, 6.05) + corner(5.6, 0, 1, 2.1, 2.2, .25, 2.5) + corner(0, 3.1, 1, 2.8, 3.0, .15, 2.5) + corner(17.7, 3.0, -1, 1.9, 1.5, 4.55, 5.7) + corner(17.7, 3.0, -1, 1.9, 1.5, 1.05, 2.45) + corner(4.9, 3.05, 1, .7, 1.8, 4.6, 5.9)
    b += lit(NT, [(5.8, 2.5, 5.05, 5.95, 3)], dk, glass="#5a666c") + lit(NT, [(6.0, 3.2, .3, 2.55, 3)], dk, glass="#5a666c") + lit(EL, [(2.1, 1.5, 1.05, 2.45, 2)], dk, glass="#6f7d84") + joints(EL, 0, 5.2, [.75, 1.45, 2.15, 2.75], "#c9c8c4", out=.012, high=.025) + lit(EU, [(3.0, .7, 4.9, 5.9, 1)], dk, glass="#5a666c") + lit(WL_, [(3.6, 1.6, 4.9, 5.9, 2), (7.0, 1.2, 4.6, 5.9, 2), (4.4, 1.4, 1.05, 2.45, 2)], dk, glass="#6f7d84") + [on(NW, 0, 3.6, 3.05, 3.1, "#cfcec9", out=.012), on(N, 0, 8.5, 3.12, 3.17, "#cfcec9", out=.012), on(N, 2.45, 2.52, 3.1, 6.3, "#bfc0c0", out=.012)]
    b += lit(((18.6, 12.9), (18.6, 21.1)), [(3.0, 1.4, 1.0, 2.4, 2)], dk) + lit(((7.8, 21.1), (7.8, 12.9)), [(4.0, 1.4, 1.0, 2.4, 2)], dk) + foot((N, NE_, NW, WL_, EL, NSIDE, WSIDE), .12, "#4a4c50") + [slab(t - .05, t + .05, d - .12, d - .02, .1, y, dk) for t, d, y in ((8.35, 0, 6.3), (14.05, 0, 6.3), (.12, 3.1, 3.2), (17.6, 3.0, 6.3))]
    b += hipblocks(8.3, 14.3, -3.5, 1.4, 3.5, 4.55, flint, over=.5) + [slab(7.8, 14.8, -4.0, -.02, 3.02, 3.28, ink), slab(8.1, 14.5, -3.7, -.02, 2.85, 3.04, ink)] + [slab(t - .19, t + .19, d - .19, d + .19, .12, 2.9, "#4f5054") for t, d in ((8.7, -3.2), (13.9, -3.2), (13.9, -1.0))] + [slab(8.45, 8.75, -2.6, -.05, .12, 2.9, "#4f5054"), slab(5.0, 15.6, -4.6, 0, 0, .12, "#b5b3ae"), slab(-3.6, 5.6, -1.4, 3.1, 0, .1, "#b5b3ae"), slab(-3.6, -.02, 3.1, 12.0, 0, .1, "#b5b3ae")]
    b += [slab(10.0, 11.0, -2.6, -1.8, .12, .95, "#6a6c74"), slab(11.6, 12.6, -2.6, -1.8, .12, .95, "#6a6c74"), slab(3.0, 5.0, -.6, .5, 1.85, 1.95, "#3a3c40"), slab(3.1, 4.9, -.2, .3, .45, .55, "#8f8a84"), *(slab(t, t + .06, -.1, 0, .1, 1.9, "#3a3c40") for t in (3.0, 4.94))] + [q for t, d in ((1.0, 1.6), (6.6, -2.4), (-1.0, 1.4)) for q in (slab(t - .25, t + .25, d - .25, d + .25, .1, .65, "#3a3c40"), dict(rect_m=[t - .35, t + .35, d - .35, d + .35], from_m=.6, to_m=1.15, shape="bush", color="#c43a4a", top="#e4dfd8"))]
    BASE, STONES = "#9b9da0", ("#b9babb", "#6f757b", "#a5a7a9", "#8a8f94")
    panel = lambda p0, p1, gap: lane(p0, p1, "slats", "#2b3038", BASE, (BASE, .5), 1.65, gap, wide=.62, stone=STONES, cap="#b5b5b2")  # noqa: E731
    b += [q for p0, p1, g in (((8.6, -33.0), (1.3, -32.2), 3.65), ((1.3, -32.2), (-3.6, -31.2), 2.5), ((-3.6, -31.2), (-7.9, -28.2), 2.6), ((-7.9, -28.2), (-10.4, -23.4), 2.7), ((-10.4, -23.4), (-10.4, 2.7), 2.9), ((-10.4, 2.7), (-10.4, 23.5), 2.95)) for q in panel(p1, p0, g)]
    b += [q for k in range(13) for q in thujas(-9.6, -8.8, -8.0 + 1.9 * k, 1.9, 1, ("#4d6e34", "#5a7a3c"), wide=.75)] + [q for t, d in ((-5.0, 1.0), (-3.0, -3.2), (3.4, -3.4)) for q in clump(t, d, 1.3, 1.0, "#6d8c3c", "#5f7e34")] + tree(-7.4, -14.0, 3.0, 1.6, 4.2, ("#8a8c4c", "#7a7c44", "#94945a"), "#8a7a68") + [q for t, d in ((-6.4, -24.6), (-4.4, -26.4)) for q in tree(t, d, 1.5, .8, 3.0, ("#6a2430", "#7a2c38", "#5a1e2a"))] + hedge_in(20.4, 21.3, -30.0, 22.0, 0, 1.9, ("#4d6c30", "#5a7a38", "#436028"))
    own("1106005686", "Biała willa z narożnymi oknami, ul. Śliwkowa 36", "a white villa under flat dark tiles on low hipped roofs, their very deep eaves boxed in two dark steps: corner windows in dark frames on both floors, a tall dark chimney, a single-storey wing with a roof of its own whose glazed corner looks to the garden, a tiled canopy on dark pillars over the terrace, thin grooves across the render. The fence follows the bend of the street: a base and piers of grey-white split stone and level graphite panels.",
        [22.9526013, 53.8537714], 18.6, 21.1, colors(white, flint, dk, "#4a4c50", chimney="#2f3136"), 3.05, b, cap=[5.8, 13.9, .2, 12.8], seen="the side of Derak and the side of the bend; the wing towards Śliwkowa was not photographed")
    # its garage
    F, S, B, L = wall(6.5), side(6.5, 9.1), ((6.5, 9.1), (0, 9.1)), left(9.1)
    b = hipblocks(0, 6.5, 0, 9.1, 3.2, 4.55, flint, over=.85) + eaves(0, 6.5, 0, 9.1, .85, 2.88, ink, drop=.17) + lit(F, [(2.5, 1.7, 1.0, 2.3, 1)], dk, glass="#3a4046") + [on(F, 1.65, 3.35, 1.0, 1.35, "#a5784c", out=.1)] + [on(F, 1.7 + .21 * k, 1.88 + .21 * k, 1.02 + .12 * (k % 2), 1.18 + .12 * (k % 2), ("#c9a070", "#8a6038", "#b5885a")[k % 3], out=.13) for k in range(8)]
    b += gate_panel(L, 1.6, 6.6, 2.3, "#33383f", "#23272d") + [q for s in (1.1, 7.1) for q in (on(L, s - .07, s + .07, 1.6, 2.05, "#1f2124", out=.16),)] + leaf(L, 7.9, .95, .1, 2.2, "#33383f") + lit(((6.53, 0), (6.53, 9.1)), [(3.0, 1.0, 1.4, 2.2, 1), (6.4, 1.0, 1.4, 2.2, 1)], dk) + lit(B, [(3.2, 1.2, 1.2, 2.2, 2)], dk) + foot((F, S, B, L), .12, "#4a4c50")
    b += [slab(-7.6, -.02, -2.6, 9.4, 0, .05, "#b5b3ae"), slab(-5.6, -.4, -6.0, -2.7, 0, .05, "#a5584c")]
    b += [q for p0, p1, g in (((8.4, -3.8), (-.4, -2.75), 2.95),) for q in panel((-.4 * 1, -2.75), (8.4, -3.8), g)] + [q for a, z in ((-5.4, -3.0), (-2.9, -.7)) for q in lane((a, -2.25 - .06 * (a + 5.4)), (z, -2.25 - .06 * (z + 5.4)), "slats", "#2b3038", None, None, 1.7, 2.4)] + hedge_in(8.0, 8.9, -3.0, 13.0, 0, 1.9, ("#4d6c30", "#5a7a38", "#436028"))
    own("1314900518", "Garaż białej willi, ul. Derak", "the garage of the white villa: white render under the same flat dark tiles and deep dark eaves, a graphite gate and black lamps to the paved yard, split firewood stacked in the window towards the street; a double gate of level graphite panels between piers of split stone, red paving before it.",
        [22.9527067, 53.8540504], 6.5, 9.1, colors(white, flint, dk, "#4a4c50"), 2.75, b, seen="the side of Derak and the side of the yard")


DATES.update({
    "440236310": (1990, 2002, "timber-clad house with a dormer over the entrance"),
    "440236355": (1995, 2006, "yellow house with an uneven gable and two dormers"),
    "440236426": (1998, 2008, "house of many small roofs with an arched window"),
    "440236410": (2000, 2009, "pink house with a polygonal bay"),
    "440236774": (1996, 2006, "house with a clipped gable and a corner porch"),
    "440237482": (1994, 2004, "terracotta house with a clipped gable"),
    "440236216": (1994, 2004, "white house with a garage wing and a recessed entrance"),
    "440237547": (1980, 1992, "house on a high basement with a steep outside flight"),
    "440236388": (2002, 2011, "timber house with a boarded porch"),
    "440237492": (1998, 2008, "yellow house with slanting attic windows"),
})


def laths(p0, p1, color, *, low=.25, high=1.3, step=.3, base=None):
    """A fence of laths nailed crosswise, with its frame and posts."""
    line, long = (p0, p1), ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    n = max(1, round(long / 2.7))
    return trellis(line, 0, long, low, high, step, color, .05) + [on(line, 0, long, y, y + .06, color, out=.055, near=-.02) for y in (low, high - .05)] + [on(line, long * k / n - .05, long * k / n + .05, 0, high + .06, color, out=.05, near=-.05) for k in range(n + 1)] + ([on(line, 0, long, -.1, low - .03, base, out=.1, near=-.1)] if base else [])


def bobrowa(street):
    """Bobrowa, both sides."""
    jun = houses(street("ulica Bobrowa", "2019-06"))
    BRICK = "#a24a34"
    # 1a
    bark, tile = "#4e322c", "#8a4a3a"
    F, L, R = ((0, .5), (12.5, .5)), ((0, 7.0), (0, .5)), ((12.5, .5), (12.5, 10))
    b = grained(saddle(0, 12.5, .5, 3.6, 7.0, 4.6, 7.4, 4.6, 3.3, bark, tile, .6, (.6, .5)) + [wedge(5.0, 12.5, 5.0, 10.0, 2.6, 6.2, 4.6, bark)] + gablet(4.7, 8.2, -.0, 5.4, 3.5, 6.1, 8.2, bark, tile, over=.45, out=.6), bark, "timber") + [sheet(4.8, 12.6, 5.0, 10.2, 6.25, 4.7, tile, over=.3)]
    D = wall(3.5, 0, 4.7)
    b += lit(D, [(1.8, .9, 4.75, 6.2, 1)], WHITE, case="#8a7a68", wide=.07) + lit(F, [(1.4, .95, 1.55, 3.1, 1), (3.4, 1.1, 1.55, 2.95, 2), (10.4, 1.4, 1.55, 2.95, 2)], WHITE, case="#8a7a68", wide=.07) + [sheet(4.6, 8.3, -1.2, .4, 3.05, 3.45, "#d5d1c6", over=.05, thick=.06)] + leaf(F, 6.4, .95, .45, 2.6, "#6a4030", "#3a2824") + [slab(5.4, 7.6, -.9, .5, 0, .42, "#a59a8c")]
    b += foot((F, L, R), .5, "#8a8078") + stack(3.2, 4.4, 6.6, 8.2, BRICK, .6, pattern="brick") + dish(-.85, 2.6, 6.0, .42) + dish(-.95, 1.9, 5.1, .36) + [slab(-.9, .0, 2.9, 2.96, y, y + .06, "#8a8a88") for y in (5.0, 5.9)] + lit(L, [(3.2, 1.1, 1.55, 2.95, 2)], WHITE, case="#8a7a68", wide=.07) + lit(R, [(3.0, 1.2, 1.55, 2.95, 2), (6.4, 1.2, 1.55, 2.95, 2)], WHITE, case="#8a7a68", wide=.07)
    b += lane((-1.6, -4.6), (21.0, -2.9), "pales", "#7a3a2c", None, ("#a5a096", .15), 1.45, 2.8) + [dict(rect_m=[t - w / 2, t + w / 2, d - w / 2, d + w / 2], from_m=a, to_m=z, shape="bush", color="#5f8038", top="#6d9044") for t, d, w, a, z in ((3.6, -1.6, 2.2, 0, 2.9), (6.9, -1.9, 2.3, 0, 3.2), (3.6, -1.6, 1.8, .8, 3.1), (6.9, -1.9, 1.9, .8, 3.35), (2.2, -2.0, 1.1, 0, 1.4))] + spruce(10.6, -1.7, 3.0, 6.9, "#3f5f38") + clump(-1.4, -2.2, 2.4, 2.6, "#8aa03c", "#6d8c3c")
    b += [slab(t, t + .14, d, d + .14, 0, 2.6, "#5a4034") for t in (13.4, 16.6) for d in (1.6, 5.0)] + [slab(13.2, 16.9, 1.5 + .6 * k, 1.62 + .6 * k, 2.6, 2.75, "#5a4034") for k in range(7)] + clump(15.4, -.6, 2.8, 2.6, "#7a9a44", "#6d8c3c")
    jun("440236310", "Brązowy dom z desek z lukarną nad wejściem, ul. Bobrowa 1a", "a low house clad in dark brown level boards under a terracotta tiled roof: a tall gabled dormer rises over the entrance, before it stand big bushes clipped into balls and a wild spruce; a high fence of red-brown pales, two dishes at the corner.",
        [22.9898881, 53.8322359], 12.5, 10.0, colors(bark, tile, WHITE, "#8a8078", door="#6a4030", chimney=BRICK), 2.9, b, cap=[1.4, 12.3, .7, 9.8], walls="timber", seen="the front between the bushes")
    # 1
    honey, umber, choco = "#d9b765", "#6e5a4c", "#4e3a34"
    F, M, S, G, L, R = ((7.5, 0), (11.1, 0)), ((11.1, .7), (17.3, .7)), ((7.5, 4.4), (7.5, 0)), ((.1, 2.8), (4.4, 2.8)), left(13.6), ((17.3, .7), (17.3, 11.6))
    b = saddle(4.4, 17.3, .7, 6.4, 11.6, 3.75, 8.2, 3.75, 3.4, honey, umber, .5, (0, .6)) + saddle(.1, 4.6, 2.8, 7.6, 13.6, 3.4, 7.2, 2.8, 2.5, honey, umber, .7, (.7, 0))
    # the uneven gable: a short slope at the right, a long one coming down over the entrance
    b += [body([(7.5, 2.9), (11.1, 2.9), (11.1, 4.35), (9.4, 5.95), (7.5, 4.45)], 0, 4.6, honey), pitch(4.6, 2.15, 9.4, 6.0, -.55, 5.4, umber), pitch(9.4, 6.0, 11.7, 3.85, -.55, 5.4, umber), pitch(4.55, 1.98, 9.4, 5.86, -.62, -.55, choco, .3), pitch(9.4, 5.86, 11.75, 3.7, -.62, -.55, choco, .3)]
    b += lit(F, [(2.1, .92, 3.55, 4.4, 2), (2.1, .98, 1.95, 3.1, 2)], WHITE, case="#e4e2da", wide=.08, sill=choco) + [face(F, [(1.62, 4.45), (2.58, 4.45), (2.1, 5.0)], "#4d575c", out=.05), on(F, 2.07, 2.13, 4.45, 4.95, WHITE, out=.07)] + pots(9.2, 10.1, -.12, 3.5, 3, "#c43a34") + pots(9.2, 10.1, -.12, 1.9, 3, "#c43a34")
    b += gablet(11.6, 13.8, 1.6, 6.0, 4.4, 5.6, 6.85, honey, umber, over=.4, out=.5) + gablet(14.4, 16.6, 1.6, 6.0, 4.4, 5.6, 6.85, honey, umber, over=.4, out=.5) + lit(((11.6, 1.6), (13.8, 1.6)), [(1.1, 1.0, 4.5, 5.5, 2)], WHITE, case="#e4e2da", wide=.07) + lit(((14.4, 1.6), (16.6, 1.6)), [(1.1, 1.0, 4.5, 5.5, 2)], WHITE, case="#e4e2da", wide=.07) + lit(M, [(2.0, 1.75, .95, 2.75, 3), (4.4, 1.75, .95, 2.75, 3)], WHITE, case="#e4e2da", wide=.08)
    b += [slab(3.6, 7.0, 3.6, 7.0, 3.4, 5.7, honey), sheet(3.2, 7.4, 2.9, 7.2, 5.75, 6.7, umber, over=0)] + lit(((3.6, 3.6), (7.0, 3.6)), [(2.4, 1.1, 4.5, 5.5, 2)], "#5a4038") + gate_panel(G, 1.2, 3.6, 2.4, "#5a3a30", "#46302a") + leaf(((4.4, 4.4), (7.5, 4.4)), 1.0, 1.0, .3, 2.4, "#5a3a30", choco) + [slab(4.6, 4.8, .4, .6, 0, 2.1, honey)]
    b += lit(R, [(3.0, 1.3, 1.3, 2.7, 2), (6.6, 1.2, 4.6, 5.7, 2)], WHITE) + lit(L, [(5.0, 1.2, 1.3, 2.5, 2)], WHITE) + stack(15.6, 6.2, 7.4, 9.0, "#8a7a6c", 1.0, .7, pattern="brick") + stack(6.6, 6.8, 7.4, 8.6, "#8a7a6c", .5, .4) + foot((F, M, G, L, R), .3, "#8a7a68")
    b += [slab(17.6, 23.0, 2.0, 7.4, 0, .04, "#a5a096"), *villa(17.6, 23.2, 2.0, 7.6, 2.6, 4.0, umber, over=.5)] + [slab(t, t + .15, d, d + .15, 0, 2.55, choco) for t in (18.0, 22.8) for d in (2.2, 7.2)]
    PANEL, POST = "#c5bcb2", "#4e3632"
    for p0, p1, n in (((-2.4, -3.2), (4.4, -3.2), 2), ((6.2, -3.2), (26.0, -4.2), 5)):   # rendered fields between dark timbers
        long = ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
        b += [on((p0, p1), 0, long, .05, 1.6, PANEL, out=.03, near=-.03)] + [on((p0, p1), 0, long, y, y + .09, POST, out=.06, near=-.06) for y in (.0, .52, .98, 1.55)] + [on((p0, p1), long * k / n - .08, long * k / n + .08, 0, 1.68, POST, out=.09, near=-.09) for k in range(n + 1)]
    b += lane((4.6, -3.2), (6.0, -3.2), "pales", "#3f302c", None, None, 1.55, 1.4) + clump(2.0, -4.0, 3.0, 1.1, "#7a9a48", "#8aa450") + clump(9.0, -4.2, 3.4, 1.1, "#7a9a48", "#8aa450") + clump(15.0, -4.5, 3.0, .9, "#8aa450", "#7a9a48")
    jun("440236355", "Żółty dom z niesymetrycznym szczytem, ul. Bobrowa 1", "a honey-yellow house under brown corrugated roofing: one gable whose left slope runs down low over the entrance and shelters an arched pair of windows, two gabled dormers beside it, a wide low dormer on the left; a closed fence of pale fields between dark timbers.",
        [22.9902121, 53.8320214], 17.3, 13.6, colors(honey, umber, WHITE, "#8a7a68", door="#5a3a30", chimney="#8a7a6c"), 2.45, b, cap=[.3, 17.0, 4.6, 11.4], low=[(4.42, 7.45, -1, 4.38, .05)], seen="the front over the fence")
    # 3
    mint, tomato = "#dfe3c8", "#b5432c"
    F, M, L, R = ((1.5, 0), (6.0, 0)), ((6.0, 2.3), (12.4, 2.3)), ((1.6, 13), (1.6, 0)), ((14.6, 5.4), (14.6, 12.9))
    b = [slab(1.52, 5.98, .02, 6, 2.6, 2.95, mint), slab(1.62, 12.38, 2.32, 12.9, 2.6, 4.0, mint), slab(12.3, 14.55, 5.42, 12.85, 2.6, 4.3, mint)] + villa(.0, 14.7, 3.0, 13.1, 4.1, 7.6, tomato, over=.7) + hipblocks(1.5, 6.1, 0, 7.0, 3.0, 5.2, tomato, over=.6) + hipblocks(8.7, 12.4, 1.3, 8.0, 5.2, 6.9, tomato, over=.5) + [slab(8.75, 12.35, 1.4, 6, 2.6, 5.15, mint)]
    b += flank(((14.6, 2.0), (14.6, 12.9)), 4.6, 9.0, 4.0, 3.0, 4.9, 6.9, mint, tomato, over=.5, out=.5)
    P = ((14.62, 6.6), (14.62, 11.0))
    b += [on(P, 1.35, 3.05, 4.2, 4.9, "#4a3028", out=.03), face(P, [(1.35, 4.9), (3.05, 4.9), (2.9, 5.35), (2.2, 5.65), (1.5, 5.35)], "#4a3028", out=.03), on(P, 1.45, 2.95, 4.3, 4.9, "#4d575c", out=.05), face(P, [(1.45, 4.92), (2.95, 4.92), (2.8, 5.3), (2.2, 5.55), (1.6, 5.3)], "#4d575c", out=.05), on(P, 2.17, 2.23, 4.3, 5.5, "#4a3028", out=.07)]
    b += lit(R, [(2.4, 2.0, .4, 2.6, 3), (5.6, 1.2, 1.2, 2.5, 2)], "#4a3028") + lit(((8.75, 1.4), (12.35, 1.4)), [(1.8, 1.7, 1.1, 2.5, 2), (1.8, 1.4, 3.4, 4.6, 2)], "#4a3028") + leaf(M, 1.4, 1.0, .3, 2.5, "#5a3428", "#4a3028") + lit(F, [(2.2, 1.6, 1.0, 2.4, 2)], "#4a3028") + lit(L, [(4.0, 1.3, 1.1, 2.4, 2), (9.0, 1.3, 1.1, 2.4, 2)], "#4a3028") + skylight(5.4, 5.0, (3.0, 4.1), (8.05, 7.6)) + stack(4.4, 8.4, 6.6, 8.2, "#a5432c", .8, .6, pattern="brick") + stack(10.4, 8.8, 6.6, 8.4, "#a5432c", .9, .6, pattern="brick") + dish(2.9, .5, 4.6, .5, line=((14.62, 6.6), (14.62, 11.0)))
    b += [slab(12.6, 14.8, 1.2, 4.4, 0, .1, "#a5968a"), *villa(12.4, 15.0, 1.0, 4.6, 2.4, 3.4, tomato, over=.3), *(slab(t, t + .14, d, d + .14, .1, 2.4, "#5a4034") for t in (12.6, 14.7) for d in (1.2, 4.3))] + foot((F, M, L, R), .35, "#8a8276")
    ROCK, STONES = "#a59a86", ("#b5a892", "#9a8f7c", "#c5b8a0", "#8f8574")
    b += [q for a, z, base in ((-6.5, 3.0, .5), (4.6, 7.4, .5), (7.4, 21.0, .6)) for q in lane((a, -2.7), (z, -2.5), "iron", "#2f2e30", ROCK, (ROCK, base), 1.25, 2.6, wide=.65, stone=STONES)] + lane((3.2, -2.7), (4.4, -2.7), "iron", "#2f2e30", None, None, 1.4, 1.2)
    b += spruce(14.0, -.6, 3.0, 7.2, "#3f5f3a") + tree(1.0, -1.0, 3.6, 1.4, 5.4, ("#4d7030", "#5a7e38", "#436428")) + cypress(5.8, -1.2, 1.9, 5.2, ("#a5a83c", "#8a9c3c", "#b5b04a")) + cypress(16.4, -.8, 1.6, 3.2, ("#c4b03a", "#b5a838", "#d0bc4a")) + clump(17.6, -.8, 1.9, 2.2, "#4d7034", "#5a7e3c") + clump(11.0, -1.4, 1.8, 1.4, "#6d8c3c", "#5f7e34") + hedge_in(20.6, 22.4, -1.8, 14.0, 0, 3.0, ("#6d8c34", "#8a9c3c", "#5f7e30"))
    jun("440236426", "Jasnozielony dom pod czerwoną dachówką za murkiem z kamienia, ul. Bobrowa 3", "a pale green house under orange-red tiles broken into many hips, seen between spruces and golden thujas: a gable on the side with an arched window, a big dish, a small tiled shelter; a low wall and piers of pale quarry stone with iron bars.",
        [22.9904891, 53.8318534], 14.7, 14.1, colors(mint, tomato, "#4a3028", "#8a8276", door="#5a3428", chimney="#a5432c"), 2.65, b, cap=[1.8, 12.2, 2.5, 12.8], seen="the right side and the roofs; the front is behind trees and is partly a guess")
    # 5
    rose, coffee, coal = "#b5907c", "#7a5444", "#3a3434"
    F, W2, L, R = ((8.2, 0), (10.3, .1)), ((3.6, .7), (7.3, .7)), left(13), ((15.8, 1.0), (15.8, 6.2))
    b = saddle(3.6, 15.8, .8, 7.0, 12.4, 4.0, 8.6, 3.9, 3.4, rose, coffee, .7, (.6, .6)) + saddle(0, 3.9, 7.0, 10.0, 13.0, 4.0, 6.0, 4.0, 3.5, rose, coffee, .5, (.6, 0)) + [prism([(15.6, 6.2), (17.8, 7.2), (17.7, 9.5), (15.6, 11.5)], 2.8, 5.2, rose), tent([(15.2, 5.6), (18.4, 6.9), (18.3, 9.8), (15.2, 12.1)], [(15.0, 8.6), (15.4, 8.7)], 5.2, 7.0, coffee)]
    bay = [(7.3, .7), (8.2, 0), (10.3, .1), (11.1, .9)]
    b += [prism([*bay, (11.1, 5.0), (7.3, 5.0)], 2.8, 6.3, rose), body([(7.3, 6.2), (11.1, 6.2), (9.2, 8.35)], .4, 6.0, rose), pitch(6.35, 5.35, 9.2, 8.6, -.75, 6.4, coal, .16), pitch(9.2, 8.6, 12.05, 5.35, -.75, 6.4, coal, .16)]
    b += lit(F, [(1.05, 1.4, 4.75, 6.05, 1), (1.05, 1.4, 1.5, 2.9, 2)], coal, glass="#6a5a58") + lit(((7.3, .7), (8.2, 0)), [(.57, .5, 4.75, 6.05, 1), (.57, .5, 1.5, 2.9, 1)], coal, glass="#6a5a58") + lit(((10.3, .1), (11.1, .9)), [(.57, .5, 4.75, 6.05, 1), (.57, .5, 1.5, 2.9, 1)], coal, glass="#6a5a58")
    b += lit(W2, [(1.9, 1.5, 1.4, 2.9, 2)], coal) + [on(W2, 2.9, 3.1, 3.0, 3.2, "#2f2e30", out=.14)] + lit(((11.1, .95), (15.9, 1.0)), [(2.4, 1.6, 1.4, 2.9, 2)], coal) + skylight(5.4, 2.6, (.8, 4.0), (7.0, 8.6)) + skylight(12.8, 2.4, (.8, 4.0), (7.0, 8.6)) + stack(6.8, 5.6, 7.4, 9.1, coal, .8, .6) + lit(L, [(3.0, 1.3, 1.4, 2.8, 2)], coal) + lit(R, [(2.6, 1.3, 1.4, 2.8, 2)], coal) + foot((F, W2, L, R), .4, "#8a6a5c")
    b += [q for p0, p1, g, base in (((-7.4, -11.4), (-3.2, -11.5), 2.1, .4), ((-1.6, -11.5), (7.2, -11.5), 2.9, .4), ((7.2, -11.5), (14.4, -.6), 2.6, .4), ((14.4, -.6), (24.6, -.6), 2.6, .3)) for q in lane(p0, p1, "iron", "#2f2e30", BRICK, (BRICK, base), 1.35, g, wide=.5, cap="#5a4540") + bows(p0, p1, "#2f2e30", gap=g, high=1.34, rise=.15, two=False)] + lane((-3.0, -11.5), (-1.8, -11.5), "iron", "#2f2e30", None, None, 1.4, 1.2)
    b += [q for t, d, y in ((-4.0, -9.0, 2.8), (-1.6, -9.4, 3.0), (.6, -9.2, 2.9), (2.2, -9.4, 3.1), (4.4, -8.8, 2.4), (7.4, -6.2, 2.6), (8.6, -5.4, 2.4), (9.8, -4.0, 1.9), (11.4, -2.0, 1.8)) for q in cypress(t, d, 1.7, y, ("#4d7034", "#5f7e34", "#43642c"))] + clump(3.8, -12.8, 3.8, 1.7, "#4d7a30", "#c45a90") + hedge(14.6, 25.0, 1.0, 1.4, 0, 1.8, ("#6d8c44", "#7a9a50", "#5f7e3a")) + spruce(5.6, -2.0, 1.2, 1.8, "#8aa0a5")
    jun("440236410", "Różowy dom z wieloboczną wieżyczką okien, ul. Bobrowa 5", "a dusty pink house under chestnut tiles: through both floors runs a three-sided bay with dark windows, under a steep gable with a black edge; roof windows either side; the fence turns away from the street along a meadow, brick piers with bowed iron fields, a wild rose at its corner.",
        [22.9909087, 53.8316958], 17.8, 13.0, colors(rose, coffee, coal, "#8a6a5c", chimney=coal), 2.85, b, cap=[4.0, 15.4, 1.2, 11.8], seen="the front over the hedges")
    # 4
    custard, mud, slate = "#d9c998", "#7a5a4c", "#5a564f"
    F, L, R = wall(8.9), left(13.1), side(8.9, 13.1)
    b = clipend(0, 8.9, 0, 13.1, 4.45, 5.6, 8.9, custard, slate, drop=1.35, over=.75, out=.7) + [slab(1.75, 8.88, .02, .1, 2.8, 2.95, custard)] + foot((((1.8, 0), (8.9, 0)), L, R), 1.0, mud)
    b += lit(F, [(5.29, 1.29, 5.2, 6.55, 2), (5.29, 1.3, 2.4, 3.8, 2)], WHITE, sill=mud) + [on(F, 1.95, 2.15, 3.3, 3.65, "#3a3432", out=.1), on(F, 3.0, 3.8, 5.6, 5.75, "#d0c08e", out=.02)] + [slab(.1, .4, .1, .4, 0, 2.9, "#7a4a3a"), slab(0, 1.8, .05, 2.6, 0, .95, mud)] + leaf(((1.8, 2.6), (1.8, .1)), 1.2, .95, .95, 2.9, "#5a3a2c", mud) + flight(-1.8, 0, 0, .93, .3, 1.5, "#a5988a", 5, "#8a4a34")
    b += lit(R, [(2.4, 1.2, 2.4, 3.8, 1), (6.4, 1.2, 2.4, 3.8, 2), (10.4, 1.2, 2.4, 3.8, 2)], WHITE, sill=mud) + lit(L, [(3.0, 1.2, 2.4, 3.8, 2), (7.0, 1.2, 2.4, 3.8, 2)], WHITE, sill=mud) + stack(6.6, 4.4, 7.0, 8.7, "#8f897e", .7, .5, pattern="brick") + [slab(8.86, 8.98, -.14, -.02, .1, 5.2, "#4a3f3a")]
    b += [q for a, z, g in ((-6.6, 14.6, 3.0),) for q in lane((a, -6.8), (z, -7.0), "iron", "#3f4a5a", BRICK, (BRICK, .4), 1.35, g, wide=.5, cap="#8a7a72") + bows((a, -6.8), (z, -7.0), "#3f4a5a", gap=g, high=1.3, rise=.26, two=False)] + clump(4.0, -3.4, 2.0, 2.2, "#7a9a4c", "#6d8c40") + [q for t, d, y in ((2.2, -4.4, 2.2), (.4, -4.8, 2.3), (6.2, -3.6, 2.6), (-2.0, -4.4, 2.6), (-3.6, -4.6, 3.0), (8.4, -5.0, 1.6)) for q in cypress(t, d, 1.3, y, ("#5a7a38", "#6d8c44", "#4d6c30"))] + clump(1.4, -2.6, 1.6, 1.6, "#7a7a5a", "#8a8a64") + [q for t, d, y in ((12.6, -2.0, 5.2), (13.4, 1.4, 4.2)) for q in cypress(t, d, 1.8, y, ("#a5a848", "#8a9c40", "#b5b454"))] + clump(14.4, -5.0, 3.8, 3.8, "#5f8034", "#6d9040")
    jun("440236774", "Kremowy dom ze ściętym szczytem i podcieniem, ul. Bobrowa 4", "a custard-coloured house whose clipped gable faces the road on a brown base: one window above the other to the right, the left corner cut away for a porch with a brown pillar and side steps; blue-grey iron fields with bowed tops between brick piers, a garden of golden conifers.",
        [22.9897266, 53.8320273], 8.9, 13.1, colors(custard, slate, WHITE, mud, door="#5a3a2c", chimney="#8f897e"), 2.9, b, low=[(-1, 1.78, -1, 2.58, .05)], seen="the front and part of the right side")
    # 6
    terra, slate, chalk = "#a5583a", "#4f5054", "#e2ddd0"
    F, L, R = ((.8, 0), (9.7, 0)), ((.8, 10.4), (.8, 0)), ((9.75, 0), (9.75, 10.4))
    b = clipend(.8, 9.7, 0, 10.4, 5.25, 4.1, 8.4, terra, slate, drop=1.3, over=.95, out=.7) + lit(F, [(2.89, 1.27, 4.1, 5.45, 2), (5.67, .75, 4.1, 5.4, 1), (2.93, 1.25, 1.75, 3.1, 2), (5.65, .75, 2.4, 3.1, 1)], WHITE, case=chalk, wide=.1) + [face(F, [(7.5, 1.0), (8.2, 1.0), (8.2, 2.6), (7.85, 2.95), (7.5, 2.6)], chalk, out=.03), face(F, [(7.58, 1.1), (8.12, 1.1), (8.12, 2.55), (7.85, 2.82), (7.58, 2.55)], "#4d575c", out=.05), on(F, 6.7, 7.0, 3.45, 3.6, "#3a3432", out=.03)]
    b += [on(F, 0, 8.9, .1, .75, "#7a4432", out=.02), prism([(.8, 3.6), (0, 4.1), (0, 6.4), (.8, 6.8)], 0, 3.2, terra), slab(-.25, .8, 3.5, 6.9, 3.2, 3.4, slate)] + stack(5.4, 2.6, 7.6, 9.6, "#c5c0b4", .9, .7, pattern="brick") + stack(3.4, 6.4, 6.4, 8.4, "#c5c0b4", .8, .6, pattern="brick") + lit(R, [(3.0, 1.2, 1.75, 3.1, 2), (7.0, 1.2, 1.75, 3.1, 2)], WHITE, case=chalk) + lit(L, [(2.6, 1.0, 1.75, 3.1, 2), (8.4, 1.0, 1.75, 3.1, 2)], WHITE, case=chalk)
    GREY = "#8a9096"
    b += lane((-2.6, -4.9), (12.0, -4.9), "iron", GREY, BRICK, (BRICK, .3), 1.35, 2.9, wide=.45, cap="#4a5058") + [on(((-2.6, -4.9), (12.0, -4.9)), 0, 14.6, .3, .42, "#5f666c", out=.2, near=-.2)] + lane((-4.4, -4.9), (-2.9, -4.9), "iron", GREY, BRICK, None, 1.35, 1.5, wide=.45, cap="#4a5058") + [slab(t, t + .16, -4.9, -4.7, 1.4, 2.2, "#3a302e") for t in (-4.9, -2.6)] + [sheet(-5.2, -2.2, -5.4, -3.8, 2.2, 2.4, "#6a6058", over=.1, thick=.08)]
    b += [q for t, y in ((-1.8, 3.3), (-.6, 3.5), (.4, 3.2), (1.6, 3.1), (2.8, 2.9), (4.4, 3.0), (5.4, 3.1), (6.8, 2.9), (8.0, 2.8), (9.4, 2.9), (10.6, 2.7)) for q in cypress(t, -3.7 - .1 * (t > 5), 1.6, y, ("#6d8c34", "#7a9a3c", "#5f7e30"))]
    jun("440237482", "Ceglastoczerwony dom ze ściętym szczytem, ul. Bobrowa 6", "a terracotta-red house whose gable to the road is cut off at the top, under graphite tiles with a dark edge: white barred windows in cream frames, all of different sizes; before it a wall of light thujas between piers of red brick, a wicket with a little roof of corrugated sheet.",
        [22.9899526, 53.8319269], 9.8, 10.4, colors(terra, slate, WHITE, "#7a4432", chimney="#c5c0b4"), 2.95, b, cap=[1.0, 9.5, .2, 10.2], low=[(-1, .78, -1, 12, .05)], seen="the front")
    # 8
    milk, bronze, maroon = "#dfdcd2", "#7e5a4a", "#5a3028"
    F, G, S, L, R = ((0, 1.7), (7.0, 1.7)), ((7.0, 0), (11.0, 0)), ((7.0, 1.7), (7.0, 0)), left(11.4), side(11, 8)
    b = gabled(7.3, 11.3, (4.7, 4.75), (3.75, 7.55), milk, bronze, base=2.9, front=1.7, over=.75, out=.6) + saddle(7.0, 11.0, 0, 4.1, 8.0, 3.5, 5.9, 3.5, 3.0, milk, bronze, .6, (.1, .5)) + [sheet(3.6, 7.05, .6, 2.3, 4.05, 4.8, bronze, over=.05), slab(3.5, 7.1, .5, .58, 3.85, 4.1, maroon)]
    b += lit(F, [(2.83, 1.35, 4.3, 5.6, 2), (5.39, .8, 4.75, 5.55, 1), (2.77, 1.35, 1.75, 3.1, 2)], WHITE, sill=bronze) + [on(F, 3.6, 3.85, 6.3, 6.6, "#d9d2c0", out=.12)] + leaf(F, 4.95, .95, .75, 2.9, maroon, "#4a2822", ((.3, .7, .4, .85),)) + lit(F, [(6.25, .5, 2.2, 3.0, 1)], maroon) + [slab(3.8, 7.0, .5, 1.7, 0, .72, "#a5705c")] + steps(3.9, 5.4, -.5, .5, .72, 4, "#a5705c", maroon) + laths((5.5, .5), (7.0, .5), "#8a3a2c", low=.8, high=1.65, step=.26)
    b += gate_panel(G, .85, 3.0, 2.15, "#5a3c30", "#46302a") + stack(7.4, 4.0, 5.4, 8.0, "#b59a74", .9, .7, pattern="brick") + [slab(6.0, 6.03, 5.0, 5.03, 6.5, 9.4, "#8a8a8a"), slab(6.95, 7.08, -.5, .1, 3.0, 3.6, maroon), slab(-.02, .5, 5.0, 11.3, 2.6, 2.75, "#9a948a")] + pots(4.2, 6.6, .4, 2.35, 3, "#c4323a") + pots(2.2, 3.3, 1.58, 1.6, 3, "#d56a7a") + foot((F, G, L, R), .55, "#8a6a58")
    b += lit(R, [(3.4, 1.0, 1.4, 2.5, 2)], WHITE) + lit(L, [(3.0, 1.3, 1.75, 3.1, 2), (7.6, 1.3, 1.75, 3.1, 2)], WHITE) + laths((-3.6, -3.4), (6.9, -3.6), "#8a3a2c", base="#a5523c") + laths((6.9, -3.6), (11.6, -3.6), "#8a3a2c") + laths((11.6, -3.6), (13.0, -3.6), "#8a3a2c", base="#a5523c")
    b += [slab(.6, .74, -1.5, -1.36, 0, 1.6, "#6a4a3a")] + [dict(rect_m=[.67 + a - w, .67 + a + w, -1.4 - w, -1.4 + w], from_m=y, to_m=y + .75, shape="bush", color="#4d6c34", top="#5a7a3c") for a, y, w in ((-.5, 1.1, .7), (.5, 1.2, .75), (.0, 1.5, .8))] + cypress(7.3, -.9, 1.0, 2.9, ("#5f8038", "#6d8c42", "#527030")) + hedge(11.8, 15.2, -3.2, 1.3, 0, 1.9, ("#6d8c34", "#7a9a3c", "#5f7e30")) + hedge_in(-3.6, -2.4, -3.0, 14.0, 0, 1.9, ("#6d8c34", "#7a9a3c", "#5f7e30")) + clump(3.0, -.4, 2.2, 1.1, "#8a9a50", "#c45a50")
    jun("440236216", "Biały dom z kratownicowym płotem, ul. Bobrowa 8", "a white house under brown shingles: a plain gable, a skirt of roof running over a recessed entrance with hanging baskets, the garage under a lower ridge at the right; the gate, the railing and the whole fence are red laths nailed crosswise, a pine is cut into a flat cloud on the lawn.",
        [22.9901455, 53.8318147], 11.0, 11.4, colors(milk, bronze, WHITE, "#8a6a58", door=maroon, chimney="#b59a74"), 3.0, b, cap=[.2, 7.0, 1.9, 9.9], seen="the front")
    # 10
    salmon, chestnut, brown = "#c9a78c", "#8a4e40", "#5a322a"
    F, M, L, R = ((0, 0), (4.1, 0)), ((4.1, 1.2), (10.1, 1.2)), left(9.9), ((10.1, 1.2), (10.1, 8.3))
    b = saddle(0, 10.1, 1.2, 5.0, 8.4, 6.0, 9.1, 6.0, 5.4, salmon, chestnut, .5, (.4, .45)) + [slab(.02, 4.08, .02, 2, 4.0, 5.3, salmon), slab(.02, 10.08, 1.22, 8.28, 4.0, 5.95, salmon), slab(.02, 6.58, 8.2, 9.88, 4.0, 4.6, salmon), sheet(-.2, 7.6, -.5, 2.3, 4.85, 6.85, chestnut, over=.05)] + [slab(-.25, 7.65, -.6, -.52, 4.68, 4.9, brown)]
    b += seams(-.3, 10.4, 1.4, 5.0, 6.2, 9.1, "#7a4438", .45) + [slab(3.6, 6.6, 2.2, 5.0, 6.8, 8.05, salmon), sheet(3.4, 6.8, 1.8, 5.0, 8.05, 8.9, chestnut, over=.1)] + lit(((3.6, 2.2), (6.6, 2.2)), [(1.5, 2.4, 7.45, 7.95, 3)], brown)
    b += lit(F, [(2.45, 1.35, 2.95, 4.3, 2), (2.5, 1.0, .6, 1.15, 2)], brown, sill=brown) + lit(M, [(4.4, 1.6, 2.9, 4.2, 2)], brown, sill=brown) + leaf(M, 1.0, .95, 1.95, 4.05, "#4a2a22", brown, ((.2, .8, .82, .95),)) + [on(M, 1.65, 2.3, 1.9, 4.3, "#6a3a30", out=.03), slab(4.1, 6.2, .1, 1.2, 1.75, 1.95, "#8a7a72")] + steps(4.15, 5.75, -2.6, .1, 1.93, 9, "#6a5a54", brown)
    b += [on(M, 2.4, 6.0, -.1, 1.45, "#7a4a3a", out=.02)] + gate_panel(M, 3.2, 5.7, 1.4, "#4a2a24", "#38201c", 3) + [slab(6.4, 11.4, -.2, 1.2, 1.55, 1.68, brown), slab(9.95, 10.3, .9, 1.15, 0, 1.55, "#8a6a5c")] + pots(7.7, 9.3, 1.05, 2.95, 5, "#c43a44") + skylight(2.8, 2.6, (1.2, 6.0), (5.0, 9.1)) + skylight(5.4, 4.0, (1.2, 6.0), (5.0, 9.1), w=.5) + stack(6.6, 1.9, 6.6, 10.6, "#b5502f", .65, .6, pattern="brick") + dish(6.1, 1.6, 9.5, .35, color="#4a4a4c")
    b += lit(R, [(3.4, 1.3, 2.9, 4.2, 2), (3.6, 1.1, 6.2, 7.4, 2)], brown) + lit(L, [(3.4, 1.3, 2.9, 4.2, 2), (5.2, 1.1, 6.2, 7.4, 2)], brown) + foot((F, L, R), 1.1, "#b59484") + leaves(9.1, 10.2, .5, 5.6, 1.0) + [slab(.02, .12, -.14, -.02, .1, 4.8, brown)]
    ROCK, STONES = "#a59a86", ("#b5a892", "#9a8f7c", "#c5b8a0", "#8f8574")
    b += lane((-3.0, -5.0), (8.6, -5.0), "iron", "#2f2e30", None, (ROCK, .55), 1.5, 2.9, stone=None) + rubble(((-3.0, -5.1), (8.6, -5.1)), 0, 11.6, .0, .54, ROCK, STONES, out=.05) + [q for t, d, y, w in ((2.9, -1.8, 5.0, 1.1), (3.7, -1.6, 5.3, 1.2), (4.3 - .2, -1.9, 4.8, 1.0), (6.5, -1.4, 5.6, 1.5)) for q in cypress(t, d, w, y, ("#4d7034", "#5a7e3c", "#43642c"))] + clump(3.0, -3.4, 2.6, 1.8, "#b5c048", "#a5b040") + [q for t, y in ((.6, 2.2), (1.3, 2.4)) for q in cypress(t, -2.8, 1.3, y, ("#4d6e34", "#5a7a3c", "#43602c"))] + spruce(-3.4, -1.6, 6.0, 11.0, "#5a7a68") + clump(10.4, -2.8, 2.4, 2.0, "#6d8c3c", "#a5503c") + leaves(-.5, 8.4, .2, .75, -5.2)
    jun("440237547", "Łososiowy dom na wysokiej piwnicy, ul. Bobrowa 10", "a salmon-coloured house on a full basement under a rust-brown metal roof whose front slope runs far down: a straight flight of open steps climbs to a brown door between two pairs of thujas grown to the eaves, a wide low dormer above, a tall chimney of red brick rising from the slope; a wall of quarry stone under ivy, a blue spruce.",
        [22.9903343, 53.8316919], 10.1, 9.9, colors(salmon, chestnut, brown, "#b59484", door="#4a2a22", chimney="#b5502f"), 4.1, b, cap=[.2, 9.9, 1.4, 8.1], low=[(6.62, 11, 8.32, 11, 2.7)], seen="the front between the thujas")
    # 12
    redwood, tar, pitch_ = "#8a4a34", "#3a2c2a", "#5a4038"
    F, G, L, R = ((3.2, 0), (10.5, 0)), ((0, 1.2), (3.2, 1.2)), ((0, 11.5), (0, 1.2)), ((10.5, 0), (10.5, 12.6))
    b = grained(gabled(10.5, 12.6, (4.5, 4.5), (6.85, 8.15), redwood, pitch_, base=2.8, t0=3.2, over=.8, out=.7, verge=tar) + saddle(0, 3.6, 1.2, 5.0, 8.8, 3.7, 6.6, 3.7, 3.3, redwood, pitch_, .5, (.5, 0)) + flank(R, 4.0, 8.4, 4.2, 2.8, 5.6, 6.9, redwood, pitch_, over=.4, out=.5), redwood, "timber")
    b += [on(F, 1.5, 5.8, 6.1, 6.25, tar, out=.09), face(F, [(1.75, 6.25), (5.55, 6.25), (3.65, 8.05)], "#7a3f2c", out=.03, pattern="timber_upright")] + [face(F, q, tar, out=.1) for q in (ring([(3.3, 6.25), (3.55, 6.25), (2.6, 6.98), (2.48, 6.84)]), ring([(3.75, 6.25), (4.0, 6.25), (4.82, 6.84), (4.7, 6.98)]))] + lit(F, [(3.65, .4, 6.9, 7.35, 1)], tar)
    b += lit(F, [(2.54, .8, 4.45, 5.55, 1), (4.92, .75, 4.35, 5.5, 1), (5.75, .6, 1.75, 3.0, 1), (3.0, .9, 1.7, 2.9, 1)], WHITE, case="#7a4a34", wide=.09) + leaf(F, 1.35, .95, .45, 2.55, "#4a2c24", tar) + gate_panel(G, .75, 2.4, 2.35, "#4a3028", "#38241e") + skylight(1.6, 2.6, (1.2, 3.7), (5.0, 6.6))
    # the porch on posts
    P = ((3.4, -1.9), (9.0, -1.9))
    b += [pitch(3.0, 3.15, 6.2, 4.4, -2.3, .1, pitch_, .12), pitch(6.2, 4.4, 9.4, 3.15, -2.3, .1, pitch_, .12), slab(3.4, 9.0, -1.95, -1.8, 3.0, 3.18, tar), face(P, [(.4, 3.2), (5.2, 3.2), (2.8, 4.22)], "#6a5448", out=.0), *(face(P, q, tar, out=.06) for q in (ring([(2.72, 3.2), (2.88, 3.2), (2.88, 4.2), (2.72, 4.2)]), ring([(1.0, 3.2), (1.2, 3.2), (2.0, 3.85), (1.9, 3.95)]), ring([(4.4, 3.2), (4.6, 3.2), (3.7, 3.95), (3.6, 3.85)])))]
    b += [slab(t - .09, t + .09, -1.95, -1.77, .3, 3.05, tar) for t in (3.55, 5.1, 6.9, 8.85)] + [on(P, a, z, .35, 1.3, tar, out=.02, near=-.02, pattern="timber_upright") for a, z in ((.2, 1.6), (3.6, 5.4))] + grid(((9.0, -1.9), (9.0, 0)), 0, 1.9, .35, .95, "pales", tar) + [slab(3.3, 9.1, -2.0, 0, 0, .35, "#8f8a84"), slab(5.2, 6.8, -2.6, -2.0, 0, .18, "#8f8a84")] + pots(3.8, 5.0, -1.9, 1.3, 3, "#c4242c") + pots(7.2, 8.6, -1.9, 1.3, 3, "#c4242c")
    b += lit(R, [(2.2, .8, 1.6, 2.9, 1), (5.4, .8, 1.6, 2.9, 1), (6.2, 1.2, 3.9, 5.1, 2)], WHITE, case="#7a4a34", wide=.09) + lit(L, [(4.0, 1.0, 1.4, 2.5, 2)], WHITE, case="#7a4a34", wide=.09) + foot((F, L, R), .3, "#6a5a50") + stack(6.0, 7.6, 7.6, 9.0, "#b59a5c", .7, pattern="brick") + [slab(10.45, 10.57, -.13, -.02, .1, 4.0, tar)]
    OCHRE = "#b5744c"
    b += [q for a, z, g, base in ((2.4, 4.6, 2.2, (OCHRE, .3)), (4.6, 6.0, 1.4, None), (6.0, 9.6, 3.6, (OCHRE, .3)), (9.6, 15.2, 5.6, None)) for q in lane((a, -4.0), (z, -4.0), "iron", "#26262a", OCHRE, base, 1.3, g, wide=.5, cap="#8a4a34") + (bows((a, -4.0), (z, -4.0), "#26262a", gap=g, high=1.25, rise=.32, two=False) if base is None else [])] + clump(.4, -2.6, 3.0, 2.2, "#7a9a3c", "#8aa84a") + clump(9.4, -3.0, 2.0, 1.4, "#a5b048", "#8aa040") + clump(6.6, -3.2, 1.8, .7, "#c4303a", "#5f7e3a")
    b += [dict(rect_m=[14.0 - .5, 14.0 + .5, d - .5, d + .5], from_m=0, to_m=1.05, shape="bush", color="#4d7034", top="#5f8240") for d in (-1.6, .2, 2.0, 3.8, 5.6, 7.4)] + hedge_in(14.8, 16.2, -3.0, 14.0, 0, 2.4, ("#5f7e30", "#6d8c38", "#527028"))
    jun("440236388", "Drewniany dom z gankiem na słupach, ul. Bobrowa 12", "a house of red-brown level boards under dark sheet: its tall gable is crossed by a dark beam with two struts, before the door stands a wide porch on posts with an open truss in its gable and boarded parapets hung with red flowers; the garage in a lower wing, black iron fields between piers of ochre brick.",
        [22.9905291, 53.8315719], 11.0, 12.6, colors(redwood, pitch_, WHITE, "#6a5a50", door="#4a2c24", chimney="#b59a5c"), 2.85, b, cap=[3.4, 10.3, .2, 12.4], low=[(10.52, 12, 0, 13, 2.8)], walls="timber", seen="the front and part of the right side")
    # 14
    mustard, tin, walnut = "#b59a2c", "#9aa8b0", "#33262a"
    F, M, L, R = wall(7.4), ((7.4, 1.2), (10.5, 1.2)), left(9.2), ((10.55, 1.2), (10.55, 7.8))
    b = gabled(7.4, 9.1, (5.2, 5.2), (3.7, 8.7), mustard, tin, base=2.9, over=.85, out=.75, verge="#c5beb0") + saddle(7.4, 10.55, 1.2, 4.8, 7.8, 4.9, 7.2, 4.9, 4.4, mustard, tin, .5, (0, .5)) + seams(7.5, 11.0, 1.0, 4.8, 4.75, 7.2, "#84929a", .4)
    b += lit(F, [(3.68, 1.39, 5.2, 6.25, 2)], walnut, out=.03, glass="#5a5a6c") + [face(F, q, walnut, out=.03) for q in ([(1.5, 5.15), (2.4, 5.15), (2.4, 6.2)], [(5.05, 5.15), (5.95, 5.15), (5.05, 6.2)])] + [face(F, q, "#5a5a6c", out=.05) for q in ([(1.68, 5.23), (2.32, 5.23), (2.32, 6.0)], [(5.13, 5.23), (5.77, 5.23), (5.13, 6.0)])] + [face(F, [(3.35, 8.2), (3.7, 7.85), (4.05, 8.2), (3.7, 8.55)], walnut, out=.03)]
    b += lit(F, [(2.7, .8, 2.45, 3.35, 1)], walnut) + leaf(F, 4.15, 1.0, 1.0, 3.15, "#4a2a26", walnut, ((.4, .6, .4, .8),)) + lit(M, [(1.6, 1.6, 2.05, 3.3, 2)], walnut, glass="#7a8a90") + [on(F, .75, .95, 3.2, 3.45, "#2f2a2a", out=.03)] + skylight(9.0, 2.2, (1.2, 4.9), (4.8, 7.2)) + foot((F, M, L, R), .95, "#a5563c")
    b += [slab(1.4, 6.0, -1.8, 0, 0, 1.0, "#a5563c", pattern="brick"), sheet(1.4, 6.1, -2.1, 0, 3.35, 4.1, tin, over=.08, thick=.07)] + [slab(t - .07, t + .07, -1.75, -1.61, 1.0, 3.4, "#4a3028") for t in (1.6, 3.35, 4.8, 5.85)] + grid(wall(7.4, -1.7), 1.6, 3.35, 1.0, .95, "pales", "#4a3028") + grid(wall(7.4, -1.7), 4.8, 5.85, 1.0, .95, "pales", "#4a3028") + steps(3.45, 4.7, -3.7, -1.8, 1.0, 6, "#8a3f34") + pots(1.8, 3.2, -1.8, 1.75, 3, "#a5a8a0", "#c45a7a") + pots(4.9, 5.8, -1.8, 1.75, 2, "#c44a7a")
    b += [q for t in (2.1, 5.3) for q in (dict(rect_m=[t - .3, t + .3, -1.7, -1.1], from_m=2.55, to_m=3.05, shape="bush", color="#6d9040", top="#c45a7a"),)] + lit(L, [(3.0, 1.3, 2.2, 3.5, 2), (6.4, 1.3, 2.2, 3.5, 2)], walnut) + lit(R, [(3.2, 1.3, 2.2, 3.5, 2)], walnut) + stack(5.0, 6.0, 6.9, 8.8, "#b59a5c", .7, pattern="brick") + [slab(-.02, .1, -.13, -.02, .1, 5.0, "#4a3a2c")]
    RED = "#a5402c"
    b += [q for a, z, g, base in ((-.2, 1.3, 1.5, (RED, .2)), (1.3, 4.2, 2.9, (RED, .3)), (4.2, 5.6, 1.4, None), (5.6, 8.8, 3.2, (RED, .3)), (8.8, 11.9, 3.1, (RED, .3))) for q in lane((a, -4.4), (z, -4.3), "iron", "#2b262c", RED, base, 1.3, g, wide=.55, cap="#a5584a") + bows((a, -4.4), (z, -4.3), "#2b262c", gap=g, high=1.3, rise=.22, two=False)] + hedge(9.0, 13.0, -2.8, 1.5, 0, 2.0, ("#6d8c34", "#7a9a3c", "#5f7e30")) + clump(.6, -3.3, 1.4, 1.5, "#a5a83c", "#8a9c38") + clump(2.4, -3.2, 2.0, 1.0, "#7a9a44", "#6d8c3c") + clump(6.6, -2.6, 1.8, 1.1, "#5f8038", "#6d9044") + clump(.4, -1.4, 1.4, 1.2, "#8aa84c", "#c5c0a0")
    jun("440237492", "Musztardowy dom z trójkątnymi oknami na poddaszu, ul. Bobrowa 14", "a mustard-yellow house under grey corrugated metal: the attic window has a slanting pane on either side that follows the roof, a dark lozenge under the peak, before the door a timber porch on posts under its own strip of the same metal, hung with flower baskets, and brick-red steps; bowed iron fields between red brick piers.",
        [22.9906405, 53.8315008], 10.6, 9.2, colors(mustard, tin, walnut, "#a5563c", door="#4a2a26", chimney="#b59a5c"), 3.0, b, cap=[.2, 7.2, .2, 9.0], low=[(7.42, 11, 7.82, 10, 2.6)], seen="the front")


DATES.update({
    "1085382102": (2004, 2013, "house of patterned brick with a bay"),
    "439564923": (1996, 2006, "white house with a steep gable and a recessed entrance"),
    "439564770": (2012, 2021, "boarded garage at the end of a plot where a house is being prepared"),
    "439564815": (2006, 2014, "white house with a tall gable and a garage wing"),
    "440049668": (2002, 2011, "cream house with a glass balcony and a garage"),
    "439567035": (2000, 2010, "unpainted house with a timber porch"),
    "440049653": (2001, 2010, "house with a garage in the base and a recessed entrance"),
    "440050210": (2002, 2011, "pale green house with a gable carried forward"),
    "440050228": (1985, 2010, "low outbuilding with a garage"),
})


def side_window(t, d, t0, y0, t1, y1, n=1, color="#9fb0ba", w=.7):
    """Roof windows on a slope that falls sideways, from (t0, y0) at the eave to (t1, y1) at the ridge; n of them, .9 m apart along the house."""
    k = (y1 - y0) / (t1 - t0)
    way = 1 if t1 > t0 else -1
    a, z = sorted((t, t + way * .95))
    y = lambda q: y0 + k * (q - t0)  # noqa: E731
    return [q for i in range(n) for e in [d + .95 * i] for q in (pitch(a, y(a) + .1, z, y(z) + .1, e - w / 2 - .06, e + w / 2 + .06, "#4a4e52", .08), pitch(a + .07, y(a + .07) + .13, z - .07, y(z - .07) + .13, e - w / 2, e + w / 2, color, .07))]


def groszkowa(street):
    """Groszkowa, both sides."""
    aug = houses(street("ulica Groszkowa", "2024-08"))
    # 6
    fired, plumtile, oak, umber = "#a5694e", "#6a2c34", "#b5653a", "#5a3a30"
    F, R, L = wall(10.5), side(10.5, 13.6), left(13.6)
    TONES = ("#8a4c3c", "#b57a58", "#7a4a40", "#c08a68")
    b = grained(gabled(10.5, 13.6, (4.35, 4.35), (4.95, 8.25), fired, plumtile, base=2.9, over=.85, out=.75, verge=umber) + [slab(.02, 10.4, 13.5, 18.55, 2.7, 3.6, fired)] + flank(R, 2.2, 7.6, 4.8, 2.9, 6.5, 8.0, fired, plumtile, over=.5, out=.7) + flank(L, 6.4, 11.4, 4.6, 2.9, 6.5, 8.0, fired, plumtile, over=.5, out=.5) + saddle(0, 10.5, 13.4, 16.0, 18.6, 3.9, 6.4, 3.9, 2.9, fired, plumtile, .4, (.4, .4)), fired, "brick")
    dice = lambda i, j: (i * 73 + j * 151) % 97 / 97  # noqa: E731
    top_ = lambda s: 4.35 + (8.25 - 4.35) * (s / 4.95 if s < 4.95 else (10.5 - s) / 5.55) - .2  # noqa: E731
    b += [on(F, s, s + .24, y, y + .075, TONES[(i * 3 + j) % 4], out=.012) for i in range(24) for j in range(26) for s, y in [(.1 + i * .43 + .2 * (j % 2), .35 + j * .29)] if dice(i, j) < .42 and y < top_(s) - .1 and s < 10.2]
    bay = [(3.3, 0), (4.1, -1.1), (6.2, -1.1), (7.0, 0)]
    b += [prism(bay, 0, 3.0, fired, pattern="brick"), tent([(2.9, .1), (3.9, -1.5), (6.4, -1.5), (7.4, .1)], [(5.0, .05), (5.3, .05)], 3.0, 4.6, plumtile, umber)] + [q for ln, s, w in ((((4.1, -1.1), (6.2, -1.1)), .52, .85), (((4.1, -1.1), (6.2, -1.1)), 1.58, .85), (((3.3, 0), (4.1, -1.1)), .68, .8), (((6.2, -1.1), (7.0, 0)), .68, .8)) for q in lit(ln, [(s, w, 1.05, 2.5, 1)], umber) + [on(ln, s - w / 2 - .02, s + w / 2 + .02, 1.75, 2.53, oak, out=.095)]]
    b += lit(F, [(3.26, 1.35, 4.45, 5.8, 2), (7.28, 1.35, 4.45, 5.8, 2)], umber, sill=umber) + [on(F, a, z, 4.85, 5.83, oak, out=.095) for a, z in ((2.56, 3.96), (6.58, 7.98))] + leaf(R, 3.0, 1.0, .2, 2.6, "#5a3428", umber) + lit(R, [(1.3, .9, 1.0, 2.4, 1), (6.6, 1.3, 1.1, 2.5, 2), (4.0, 1.2, 4.6, 6.0, 2), (6.0, 1.2, 4.6, 6.0, 2), (11.0, 1.3, 1.1, 2.5, 2)], umber) + [slab(10.5, 12.0, 2.0, 5.0, 2.75, 2.95, "#c5bca8"), slab(11.8, 11.95, 2.1, 2.25, 0, 2.75, "#c5bca8")]
    b += lit(L, [(4.0, 1.3, 1.1, 2.5, 2), (9.0, 1.3, 1.1, 2.5, 2)], umber) + [slab(t, t + .1, -.13, -.02, .1, y, umber) for t, y in ((10.36, 4.2), (3.12, 3.0), (7.1, 3.0))] + [slab(-3.6, -.05, 2.0, 7.4, 0, .1, "#a59a90"), sheet(-3.8, 0, 1.7, 7.6, 2.75, 3.1, "#9fb0b8", axis="t", over=0, thick=.05), on(((-3.6, 2.0), (-.1, 2.0)), 0, 3.5, .1, .95, umber, out=.03, near=-.03)] + [slab(t, t + .12, 2.0, 2.12, .1, 2.75, umber) for t in (-3.6, -.2)] + crossrail(((-3.6, 1.95), (-.1, 1.95)), 0, 3.5, .95, .5, "#c9a070", 4) + pots(-3.4, -.3, 1.85, 1.35, 5, "#c43a5a")
    b += foot((F, R, L), .3, "#8f8a80") + [q for p0, p1, g in (((-9.0, -5.8), (2.2, -5.8), 3.7),) for q in lane(p0, p1, "iron", "#4a332c", "#8a4a3c", None, 1.35, g, wide=.6, cap="#6a2c34") + bows(p0, p1, "#4a332c", gap=g, high=1.32, rise=.3)] + [on(((5.6, -5.8), (6.3, -5.8)), 0, .7, -.1, 1.6, "#8a4a3c", out=.35, near=-.35, pattern="brick"), on(((5.6, -5.8), (6.3, -5.8)), -.08, .78, 1.6, 1.75, "#6a2c34", out=.42, near=-.42)] + [slab(6.4, 14.4, -5.4, -.1, 0, .05, "#c0a48a"), slab(10.6, 14.4, -.1, 18.0, 0, .05, "#c0a48a")] + clump(9.9, -.6, 1.3, 1.6, "#6d8c3c", "#8a9c48") + pots(-1.4, -.4, -.5, .0, 1, "#d56a7a")
    aug("1085382102", "Ceglany dom z wykuszem pod własnym daszkiem, ul. Groszkowa 6", "a house of patterned red brick, each stretcher burnt a different shade, under plum-red metal tiles with a wide brown verge: a three-sided bay with a tiled hipped roof stands before the gable, orange blinds are drawn half down in every window; a glazed summer room on the left, a wrought gate of crossing bows between brick piers.",
        [22.9714433, 53.8357682], 10.5, 18.6, colors(fired, plumtile, umber, "#8f8a80", chimney="#8a4a3c"), 3.0, b, cap=[.2, 10.3, .2, 13.4], walls="brick", seen="the front and part of the right side")
    # 4
    chalk, bark, larch, stone = "#ebe9e2", "#6e6258", "#a5714a", "#b09a80"
    F, G, L, R = ((0, 0), (9.5, 0)), ((9.5, 2.4), (11.6, 2.4)), left(10.5), ((9.55, 5.5), (9.55, 10.5))
    b = gabled(9.55, 10.5, (5.7, 5.75), (4.9, 10.6), chalk, bark, base=2.9, over=1.0, out=.85, verge=larch) + [pitch(9.4, 5.6, 12.4, 2.75, -.85, 8.0, bark), pitch(9.45, 5.45, 12.4, 2.62, -.85, 2.3, larch, .1), wedge(9.5, 11.6, 2.4, 7.8, 2.2, 2.6, 2.6, chalk), body([(9.5, 2.4), (11.6, 2.4), (11.6, 3.3), (9.5, 5.3)], 2.4, 7.8, chalk)]
    b += lit(F, [(3.24, 1.25, 5.4, 6.75, 2), (6.58, 1.25, 5.4, 6.8, 2), (6.55, 1.2, 2.6, 4.0, 2)], WHITE, glass="#8a979c") + [on(F, 4.75, 5.1, 8.85, 9.4, "#3a3634", out=.03), on(F, 1.4, 5.0, 1.75, 4.05, "#c9c4b8", out=.015), on(F, 1.2, 5.2, 4.05, 4.15, "#d9d5ca", out=.04)] + leaf(F, 3.9, .9, 1.85, 3.9, WHITE, None, ((.12, .88, .08, .94),)) + lit(F, [(2.6, 1.3, 2.7, 3.9, 2)], WHITE)
    b += [slab(1.2, 5.3, -1.1, 0, 1.6, 1.78, "#c9c2b4")] + grid(((1.25, -1.05), (5.25, -1.05)), 0, 4.0, 1.78, .95, "iron", "#5a4038") + grid(((1.25, -.05), (1.25, -1.05)), 0, 1.0, 1.78, .95, "iron", "#5a4038") + pots(1.6, 2.3, -1.15, 2.3, 2, "#c4303a") + pots(3.8, 4.6, -1.15, 2.5, 2, "#c4303a") + dish(1.1, -.05, 4.2, .42)
    b += [on(F, 7.55, 9.42, 1.35 + .235 * k, 1.5 + .235 * k, ("#3f3a8a", "#4a449a", "#352f78")[k % 3], out=.12, near=.06) for k in range(18)] + [on(F, a, a + .07, 1.0, 5.7, "#7a7a78", out=.16) for a in (7.45, 8.45, 9.4)] + rubble(F, .05, 9.45, .1, 1.25, stone, ("#c5ae92", "#a08a70", "#d0bc9e", "#9a8468"), out=.03, size=.3) + rubble(L, .1, 10.4, .1, 1.25, stone, ("#c5ae92", "#a08a70", "#d0bc9e", "#9a8468"), out=.03, size=.3)
    b += leaf(G, 1.0, .95, .75, 2.75, "#6a3428", "#4a2a22", ((.35, .65, .25, .85),)) + [slab(9.5, 11.6, .6, 2.4, 0, .72, "#a59a8c"), *steps(9.8, 11.2, -.5, .6, .72, 4, "#a59a8c"), slab(11.35, 11.6, .5, .75, .7, 3.4, chalk), on(G, .1, .3, 2.6, 2.9, "#2f3032", out=.14)] + lit(L, [(4.4, 1.25, 2.6, 3.95, 1)], "#8a5a34") + lit(L, [(5.4, .9, .5, 1.0, 1)], WHITE, out=.06) + lit(R, [(2.6, 1.2, 2.6, 3.9, 2)], WHITE) + stack(3.4, 6.4, 8.2, 10.6, "#c9a870", .8, .6, pattern="brick")
    b += [q for p0, p1, g, base in (((-3.4, -5.9), (2.2, -5.9), 2.8, None), ((2.3, -5.9), (9.4, -5.9), 2.35, ("#a56450", .3)), ((9.7, -5.9), (11.2, -5.8), 1.5, None), ((11.6, -5.8), (18.6, -5.6), 2.35, ("#a09c94", .1))) for q in lane(p0, p1, "iron", "#26282c", None, base, 1.35, g) + bows(p0, p1, "#26282c", gap=g, high=1.25, rise=.2 if base else -.2, two=False)] + [on(((9.35, -5.9), (9.75, -5.9)), 0, .45, -.1, 1.5, "#c5b8a4", out=.22, near=-.22, pattern="brick"), on(((11.2, -5.8), (11.6, -5.8)), 0, .45, -.1, 1.5, "#c5b8a4", out=.22, near=-.22, pattern="brick")]
    b += clump(6.6, -2.6, 2.4, 3.0, "#4d7030", "#5a7e38") + clump(8.3, -3.0, 2.0, 1.7, "#7a9a48", "#e0b5b5") + clump(12.8, -3.2, 3.0, 2.0, "#e4dcc8", "#7a9a48") + clump(1.2, -4.2, 2.2, 1.6, "#d58a9a", "#6d8c44") + spruce(3.2, -3.0, 1.5, 2.8, "#7a9c98") + spruce(-1.0, -1.6, 1.9, 3.0, "#8aa5a0") + clump(5.0, -4.4, 1.6, .9, "#c43a44", "#6d8c3c") + tree(15.0, .5, 3.6, 1.2, 8.6, ("#7d9e54", "#8aac5e", "#6d8e46"), "#e0ddd4") + clump(17.0, -3.4, 2.8, 2.6, "#a5b07a", "#7a9a48")
    aug("439564923", "Biały dom z fioletową zasłoną z listewek, ul. Groszkowa 4", "a white house under a steep brown roof with orange-boarded soffits, its right slope running far down over a recessed entrance: beside the windows hangs a tall screen of violet laths, a shallow balcony lies in a sunken field with red flowers, the base is laid in sandstone; roses, conifers and a birch behind a black iron fence.",
        [22.9716061, 53.8356187], 11.6, 10.5, colors(chalk, bark, WHITE, stone, door="#6a3428", chimney="#c9a870"), 3.0, b, cap=[.2, 9.3, .2, 10.3], low=[(9.58, 13, -1, 2.38, .05), (9.58, 13, 2.4, 6, 2.5)], seen="the front and the left side")
    # 1a: the garage
    tarwood, sand = "#4a3630", "#c5b8a0"
    F, L, R = ((14.0, 2.4), (19.6, 2.4)), ((14.0, 9.8), (14.0, 2.4)), ((19.65, 2.4), (19.65, 9.8))
    b = grained([body([(14.0, .6), (19.6, .6), (19.6, 3.65), (14.0, 2.75)], 2.4, 9.8, tarwood)], tarwood, "timber") + [pitch(13.2, 2.66, 20.2, 3.8, 1.7, 10.2, "#3a2c2a", .12), slab(14.02, 19.58, 2.42, 9.78, 0, .62, "#d5d2ca"), slab(13.2, 14.0, 2.6, 2.75, 0, 2.6, tarwood)] + gate_panel(F, 1.7, 5.0, 2.5, "#5a4238", "#43302a", 7) + [slab(15.0, 19.6, .4, 2.38, 0, .06, "#d9d6ce"), on(F, 2.9, 3.1, 2.75, 2.95, "#e4e0d8", out=.12)] + [slab(12.4, 13.6, 4.0, 7.0, 0, .9, "#8a6a4c", pattern="timber"), sheet(12.2, 13.9, 3.6, 7.4, 1.0, 1.2, "#4a8a6a", axis="t", over=0, thick=.05)]
    b += [q for t, d, w, h_ in ((2.0, -1.0, 4.4, .9), (6.0, -2.6, 3.4, .8), (12.4, -1.6, 2.6, .8)) for q in clump(t, d, w, h_, sand, "#b5a68c")] + clump(8.6, -3.0, 5.4, 3.6, "#8aa84c", "#7a9a40") + clump(14.6, -3.2, 2.0, 1.0, "#7a9a44", "#8aa84c") + spruce(21.6, 1.6, 2.6, 4.2, "#4d6e3c") + [slab(t, t + .07, d, d + .07, 0, 1.5, "#2f3032") for t, d in ((14.4, -3.6), (14.6, -1.6), (14.8, .4))] + [slab(16.0, 17.8, -4.4, -3.4, 0, 1.1, "#e4e2de")]
    aug("439564770", "Garaż z ciemnych desek na placu budowy, ul. Groszkowa 1a", "a low garage of dark level boards on a pale base under one slope, with a brown roller gate, at the end of a plot where the ground is dug up for a house: heaps of sand, one big bush. The map draws an outline three times as wide; the GUGiK surface model and the picture show nothing on the rest of it.",
        [22.9720124, 53.8353037], 19.7, 9.8, colors(tarwood, "#3a2c2a", WHITE, "#d5d2ca"), .5, b, cap=[14.2, 19.4, 2.6, 9.6], low=[(-1, 13.98, -1, 11, .05), (13.9, 21, -1, 2.38, .05)], walls="timber", seen="the front from the street")
    # 2
    milk, garnet, copper = "#eceae4", "#4e2c2c", "#9a5a34"
    F, G, L, R = ((4.7, 0), (15.1, 0)), ((0, 1.1), (4.7, 1.1)), ((0, 9.7), (0, 1.1)), side(15.1, 10.9)
    b = saddle(4.7, 15.1, 0, 5.4, 10.9, 5.4, 9.6, 5.3, 4.2, milk, garnet, .7, (.3, .8)) + saddle(0, 4.8, 1.1, 5.6, 9.7, 4.35, 7.7, 4.3, 3.0, milk, garnet, .6, (.7, 0)) + gablet(7.9, 11.6, -.15, 6.0, 2.9, 8.0, 9.75, milk, garnet, over=.55, out=.9)
    U = ((7.9, -.15), (11.6, -.15))
    b += [pitch(7.4, 7.55, 9.75, 9.68, -1.0, -.2, copper, .05), pitch(9.75, 9.68, 12.1, 7.55, -1.0, -.2, copper, .05), slab(7.9, 8.6, -.35, -.15, .1, 5.2, milk), slab(10.95, 11.6, -.35, -.15, .1, 5.2, milk), slab(7.9, 11.6, -.35, -.15, 4.1, 4.75, milk)] + lit(U, [(1.87, 1.6, 4.85, 6.9, 2), (1.87, 1.5, 1.2, 3.9, 2)], copper) + [on(U, 1.05, 2.7, 4.85 + .2 * k, 4.9 + .2 * k, "#5a3428", out=.15) for k in range(5)] + [on(U, 1.05, 2.7, 4.75, 4.85, "#c5bcb0", out=.12)]
    b += lit(F, [(2.0, 1.75, 2.0, 3.6, 2), (8.1, 1.75, 2.0, 3.6, 2)], copper, sill=copper) + gate_panel(G, 1.2, 3.75, 2.9, "#b5703c", "#96582c") + [on(G, 2.35, 2.55, 3.15, 3.3, "#4a4a48", out=.12), slab(12.8, 15.0, -.6, 0, 3.7, 3.85, "#d9d5ca")] + [on(F, a, a + .14, 3.95, 4.05, "#c5c5c0", out=.2) for a in (3.4, 4.6, 6.8, 9.6)] + stack(6.0, 5.6, 8.2, 10.2, "#d5d0c6", .8, .6, pattern="brick") + [slab(12.4, 12.7, 5.2, 5.5, 9.3, 10.0, garnet)]
    b += [slab(t - .05, t + .05, d - .13, d - .02, .1, y, "#5a3230") for t, d, y in ((4.75, 0, 5.1), (15.0, 0, 5.1), (.1, 1.1, 4.1), (7.75, 0, 5.1), (11.75, 0, 5.1))] + lit(L, [(4.0, 1.2, 1.6, 2.9, 2), (4.3, 1.1, 4.6, 5.8, 2)], copper, sill=copper) + lit(L, [(6.6, 1.2, 1.6, 2.6, 2)], copper) + lit(R, [(3.0, 1.4, 2.0, 3.5, 2), (7.4, 1.4, 2.0, 3.5, 2), (5.4, 1.2, 5.6, 6.9, 2)], copper) + foot((F, G, L, ((15.13, 0), (15.13, 10.9))), .5, "#6a4a40", pattern="brick") + pots(12.0, 13.6, -.2, 2.0, 3, "#c43a44")
    M_, P_ = "#8a4038", "#5a3028"
    b += [q for p0, p1, g, base in (((-5.0, -4.6), (3.9, -4.4), 4.4, None), ((4.1, -4.4), (19.4, -4.7), 2.55, ("#b5b2aa", .4))) for q in lane(p0, p1, "none", M_, None, base, 1.75, g) + [on((p0, p1), 0, ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5, .45 + .105 * k, .53 + .105 * k, M_, out=.03, near=-.015) for k in range(12)] + [on((p0, p1), 0, ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5, .44, 1.7, "#6a302a", out=-.045, near=-.07)]]
    b += [on(((4.1, -4.4), (19.4, -4.7)), 2.55 * k - .07, 2.55 * k + .07, .3, 1.82, P_, out=.07, near=-.07) for k in range(7)] + lane((19.4, -4.7), (19.6, 14.0), "slats", M_, None, None, 1.6, 2.6) + [on(((4.1, -4.4), (19.4, -4.7)), 12.5, 13.3, .85, 1.35, "#7a8088", out=.22)] + clump(-1.6, 2.0, 2.6, 4.2, "#5f7e34", "#6d8c3c")
    aug("439564815", "Biały dom z wysokim szczytem i bordowym płotem, ul. Groszkowa 2", "a white house under garnet tiles: a tall narrow gable runs up through both floors, framed by wide pilasters, with a glazed door above and below and a balcony of three bars; copper-brown frames and garage gate, a lower wing at the left; a closed fence of brick-red level louvres on a concrete base.",
        [22.9722321, 53.8351406], 15.1, 10.9, colors(milk, garnet, copper, "#6a4a40", chimney="#d5d0c6"), 3.0, b, cap=[.3, 14.8, 1.3, 9.5], seen="the front and, across the empty plot, the left side")
    # 5
    vanilla, russet, ochre, teak = "#e4d9bf", "#8a4a3e", "#c4a050", "#6a3a28"
    F, G, L, R = ((1.3, 0), (9.1, .1)), ((9.1, 1.65), (12.3, 1.65)), ((1.3, 10.7), (1.3, 6.3)), ((12.3, 1.7), (12.3, 8.2))
    b = [slab(1.32, 9.08, .13, 10.68, 3.0, 4.4, vanilla)] + gabled(9.1, 10.7, (4.5, 4.55), (5.05, 8.0), vanilla, russet, base=3.05, front=.08, t0=1.3, over=1.0, out=.8, verge=teak) + saddle(9.1, 12.3, 1.65, 5.0, 8.2, 3.75, 6.6, 3.75, 2.6, vanilla, russet, .6, (0, .75)) + [wedge(.05, 1.4, 2.8, 6.3, 0, 3.2, 3.2, vanilla), pitch(-.5, 3.2, 1.4, 4.4, 2.4, 6.7, russet)]
    b += lit(F, [(3.95, 2.6, 4.75, 5.85, 4)], teak, case=ochre, wide=.12) + lit(F, [(1.62, .98, 2.05, 3.45, 2), (5.68, .65, 2.4, 3.5, 1)], teak, case=ochre, wide=.1, out=.055) + leaf(F, 3.88, .93, 1.1, 3.2, "#5a3424", teak, ((.3, .7, .3, .85),)) + [on(F, 2.45, 3.2, y, y + .06, ochre, out=.02) for y in (1.6, 2.1, 2.6, 3.1)] + [on(F, a, a + .15, 4.0, 5.95, ochre, out=.02) for a in (.9, 6.9)]
    b += [slab(1.9, 8.1, -1.25, .1, 3.62, 3.82, "#cfc4a8"), slab(1.85, 8.15, -1.32, -1.25, 3.68, 3.82, teak)] + [on(((1.95, -1.2), (8.05, -1.2)), 1.52 * k + .04, 1.52 * k + 1.48, 3.95, 4.75, "#d0d9dc", out=.02, near=-.02) for k in range(4)] + [on(((1.95, -1.2), (8.05, -1.2)), 1.52 * k - .025, 1.52 * k + .025, 3.82, 4.85, "#c5c8ca", out=.03, near=-.03) for k in range(5)] + [on(((1.95, -1.2), (8.05, -1.2)), 0, 6.1, 4.8, 4.86, "#c5c8ca", out=.03, near=-.03)] + pots(3.6, 6.6, -1.3, 4.3, 2, "#c43a44")
    b += gate_panel(G, .3, 2.75, 2.45, "#8a3f38", "#6e302a") + [on(G, .15, 2.9, 2.5, 2.62, ochre, out=.03), on(G, .15, .28, .1, 2.6, ochre, out=.03), on(G, 2.77, 2.9, .1, 2.6, ochre, out=.03)] + [slab(3.0, 6.6, -1.6, .1, 0, 1.08, "#9a8f88")] + steps(3.2, 6.4, -2.9, -1.6, 1.08, 5, "#9a8f88") + [q for t in (3.05, 6.5) for q in (wedge(t, t + .05, -2.8, -1.5, .3, 1.0, 1.95, "#c5c8ca") | dict(ends_m=[[t, t + .05, .95, 1.0], [t, t + .05, 1.9, 1.95]]), slab(t, t + .05, -2.8, -2.75, 0, 1.0, "#c5c8ca"), slab(t, t + .05, -1.6, -1.55, 1.0, 1.95, "#c5c8ca"))]
    b += foot((F, G, L, R), .9, "#8a8078") + stack(7.6, 5.0, 6.4, 8.6, "#a5482f", .7, pattern="brick") + lit(R, [(2.0, .9, 1.3, 2.5, 1), (4.4, .9, 1.3, 2.5, 1)], teak, case=ochre) + [on(R, 1.2, 5.4, .95, 2.75, "#d0b878", out=.015)] + lit(((12.32, 1.7), (12.32, 8.2)), [(3.3, 1.0, 4.1, 5.2, 1)], teak) + lit(L, [(2.2, 1.2, 2.1, 3.4, 2)], teak, case=ochre) + [slab(-.0, .1, 4.0, 5.0, 1.8, 2.9, "#4d575c")]
    CL = "#8a4438"
    b += [q for a, z, g, base in ((-5.4, 2.8, 4.1, None), (2.8, 4.7, 1.9, None), (4.7, 9.2, 4.5, (CL, .45)), (9.2, 16.2, 7.0, None)) for q in lane((a, -6.35 + .04 * a), (z, -6.35 + .04 * z), "iron", "#2f2c30", CL, base, 1.4, g, wide=.7, cap="#5a5a66") + bows((a, -6.35 + .04 * a), (z, -6.35 + .04 * z), "#2f2c30", gap=g / 2 if g > 5 else g, high=1.35, rise=.2, two=False)] + lane((16.2, -5.7), (15.4, -.6), "iron", "#2f2c30", CL, (CL, .35), 1.35, 3.1, wide=.55, cap="#5a5a66")
    b += [q for k in range(9) for q in cypress(-1.8 - .15 * k, -4.4 + 1.5 * k, 1.25, 3.2, ("#4d6e34", "#5a7a3c", "#43602c"))] + clump(6.4, -4.4, 2.8, 1.9, "#7a9a5c", "#8a5a64") + clump(2.6, -2.2, 1.3, .7, "#a5506a", "#7a9048") + clump(14.0, -5.0, 1.3, 1.6, "#d5902c", "#c4a03a") + clump(13.0, -4.6, 2.2, .9, "#8aa84c", "#7a9a40") + [slab(9.4, 12.2, -6.6, 1.5, 0, .05, "#b5aca0")]
    aug("440049668", "Kremowy dom ze szklanym balkonem, ul. Groszkowa 5", "a cream house under russet tiles: a plain gable with a balcony of milky glass across its whole width, every opening edged in ochre with ochre stripes beside the door, broad steps with steel rails, a red-brown garage gate in a lower wing; piers of dark red brick with grey caps and bowed iron.",
        [22.9713259, 53.8355128], 12.3, 10.7, colors(vanilla, russet, teak, "#8a8078", door="#5a3424", chimney="#a5482f"), 3.1, b, cap=[1.5, 8.9, .3, 10.5], low=[(9.12, 13, -1, 1.62, .05), (-1, 1.28, -1, 11, .05)], seen="the front, the right side of the garage and part of the left side")
    # 7
    plaster, ink, rust = "#b5b4ae", "#4e4444", "#7a4a34"
    F, L, R = wall(9.6), left(9.2), ((9.6, 1.1), (9.6, 12.7))
    b = gabled(9.6, 12.7, (4.4, 4.4), (4.9, 8.35), plaster, ink, base=2.9, over=.95, out=.8, verge="#3a3434") + flank(L, 2.6, 7.4, 4.6, 3.0, 6.9, 7.9, plaster, ink, over=.5, out=.6) + [slab(9.6, 13.5, 1.15, 7.0, 2.6, 2.9, plaster), pitch(9.5, 3.5, 13.45, 3.02, .6, 7.5, ink)]
    b += lit(F, [(1.87, 1.05, 1.75, 3.1, 2), (6.75, .9, 1.75, 3.15, 2), (3.19, 1.0, 4.55, 5.75, 2), (5.3, 1.0, 4.55, 5.75, 2)], rust, sill=rust) + leaf(F, 4.54, .98, .75, 2.9, "#5a2c24", "#3a2420") + [on(F, 4.4, 4.7, 7.0, 7.3, "#3a3634", out=.03), slab(2.6, 6.8, -1.9, 0, 0, .715, "#a5a29c")] + steps(3.4, 6.0, -2.9, -1.9, .7, 4, "#a5a29c")
    W4 = ((2.4, -1.8), (7.2, -1.8))
    b += [pitch(1.7, 2.75, 4.8, 4.6, -2.2, .1, ink, .12), pitch(4.8, 4.6, 7.9, 2.75, -2.2, .1, ink, .12)] + [slab(t - .08, t + .08, -1.88, -1.72, .0, 3.1, rust) for t in (2.6, 3.5, 6.1, 7.0)] + [slab(2.4, 7.2, -1.86, -1.74, 3.0, 3.16, rust), face(W4, ring([(.2, 3.05), (.4, 3.05), (2.45, 4.35), (2.3, 4.35)]), rust, out=.04), face(W4, ring([(4.6, 3.05), (4.4, 3.05), (2.35, 4.35), (2.5, 4.35)]), rust, out=.04), slab(4.72, 4.88, -1.86, -1.74, 3.16, 4.3, rust)] + grid(W4, .2, 1.1, .7, .8, "pales", rust)
    b += [slab(13.4, 13.5, 1.15, 7.0, 0, 2.7, plaster), on(((9.6, 1.12), (13.5, 1.12)), .3, 3.6, .1, 2.5, "#4a4648", out=.04)] + foot((F, L, R), .6, "#8f8c86") + lit(L, [(4.0, 1.0, 1.75, 3.1, 2), (7.0, .9, 1.75, 3.1, 1), (4.2, 1.0, 4.8, 6.0, 2), (6.0, 1.0, 4.8, 6.0, 2)], rust) + leaves(6.6, 7.6, .2, 3.0, -1.6) + stack(6.0, 7.0, 7.4, 8.9, "#a55a3c", .7, pattern="brick") + lit(R, [(8.8, 1.2, 1.75, 3.1, 2)], rust)
    b += clump(3.0, -5.6, 2.6, 1.2, "#7a9a48", "#8aa450") + clump(8.4, -4.2, 2.2, 1.4, "#5f7e3a", "#6d8c44") + clump(-1.8, -4.6, 3.0, 2.0, "#a5b048", "#8aa040") + [slab(9.8, 16.0, -8.0, .8, 0, .05, "#c0b09c")] + [on(((13.8, -8.0), (13.9, 1.0)), 0, 9.0, -.1, 2.1, "#b5b2aa", out=.1, near=-.1), *blockwork(((13.8, -8.0), (13.9, 1.0)), 0, 9.0, 0, 2.1, "#96938c", .25, .6, .115)]
    aug("439567035", "Dom w surowym tynku z drewnianym gankiem, ul. Groszkowa 7", "a house still in weathered grey render under dark tiles: a gabled porch on slender timber posts with a crossed truss over the door, brown window frames, a wide dormer on the side; next to it an open garage and a bare wall of concrete blocks.",
        [22.9710327, 53.8356220], 13.5, 12.7, colors(plaster, ink, rust, "#8f8c86", door="#5a2c24", chimney="#a55a3c"), 3.0, b, cap=[.2, 9.4, .3, 12.5], low=[(9.62, 15, -1, 1.08, .05), (9.62, 15, 1.1, 8, 2.65)], seen="the front and part of the left side")
    # 3
    sage, wine, walnut = "#c0bb9e", "#74382e", "#7a3f28"
    F, G, S, L, R = ((0, 0), (6.0, 0)), ((6.0, 3.0), (8.1, 3.0)), ((6.0, 0), (6.0, 3.0)), left(9.3), ((8.1, 3.0), (8.1, 13.6))
    b = [body([(0, 3.6), (8.1, 3.6), (8.1, 4.85), (4.0, 7.75), (0, 4.65)], -.0, 13.5, sage), pitch(-1.05, 3.88, 4.0, 7.78, -.95, 13.9, wine), pitch(4.0, 7.78, 9.2, 4.1, -.95, 13.9, wine), pitch(-1.1, 3.68, 4.0, 7.62, -1.0, -.95, "#5a2c26", .3), pitch(4.0, 7.62, 9.25, 3.9, -1.0, -.95, "#5a2c26", .3), slab(6.0, 8.1, .02, 3.0, 3.45, 3.62, sage), slab(7.7, 8.08, .05, .43, .7, 3.5, "#d0ccb8")]
    b += lit(F, [(4.76, 1.4, 4.45, 5.55, 2), (3.49, .5, 6.45, 6.95, 1), (4.26, .52, 1.85, 2.8, 1)], walnut, sill=walnut) + leaf(F, 2.2, 1.5, 3.85, 5.65, walnut, None, ((.07, .47, .08, .94), (.53, .93, .08, .94))) + [slab(-.05, 3.7, -1.0, 0, 3.4, 3.6, "#6e4238")] + basketrail(0, 3.65, -.92, 0, 3.6, "#5a2c28", .95, .1) + gate_panel(F, .45, 2.65, 2.4, "#8a4a2c", "#6e381f") + [on(F, 3.7, 3.95, 5.55, 5.85, "#e4e2dc", out=.1), on(F, 1.0, 1.25, 2.95, 3.1, "#e4e2dc", out=.12), on(F, 3.3, 3.5, 2.6, 2.75, "#e4e2dc", out=.06)] + grid(((.1, -.96), (3.6, -.96)), 0, 3.5, 3.9, .3, "iron", "#5a2c28")
    b += leaf(G, 1.0, 1.0, .75, 2.95, walnut, "#5a2c20", ((.3, .7, .25, .85),)) + [slab(6.0, 8.6, -.1, 3.0, 0, .72, "#6a4038")] + steps(6.2, 8.8, -1.4, -.1, .72, 4, "#7a5248") + foot((F, L, R), .45, "#74483c", pattern="brick") + lit(R, [(5.0, 1.2, 1.7, 3.0, 2), (8.4, 1.2, 1.7, 3.0, 2)], walnut) + lit(L, [(3.0, 1.2, 1.7, 3.0, 2), (6.8, 1.2, 1.7, 3.0, 2)], walnut) + stack(5.6, 7.0, 6.6, 8.3, "#a5583c", .7, pattern="brick") + [slab(t - .05, t + .05, -.13, -.02, .1, 4.4, "#5a2c26") for t in (-.0,)]
    CK, IR = "#6e4438", "#4a2a24"
    b += [q for a, z, g, base in ((-4.6, .2, 4.8, None), (.2, 3.6, 3.4, (CK, .3)), (3.6, 5.6, 2.0, None), (5.6, 12.6, 3.5, (CK, .35))) for q in lane((a, -6.4), (z, -6.1), "iron", IR, CK, base, 1.35, g, wide=.6, cap="#8a5a48") + [face(((a, -6.4), (z, -6.1)), ring(p), IR, out=.03) for c in [(z - a) / 2] for w in [.75 if z - a > 2.2 else .4] for p in ([(c - w, .8), (c - w + .06, .8), (c + .03, 1.22), (c - .03, 1.22)], [(c + w, .8), (c + w - .06, .8), (c - .03, 1.22), (c + .03, 1.22)], [(c - w, .8), (c - w + .06, .8), (c + .03, .38), (c - .03, .38)], [(c + w, .8), (c + w - .06, .8), (c - .03, .38), (c + .03, .38)])]]
    b += cypress(.2 - .3, -2.6, 1.3, 3.0, ("#5f7a5c", "#6d8a68", "#527050")) + clump(6.2, -2.4, 1.7, 1.4, "#6d8c68", "#7a9a70") + tree(11.4, -2.6, 3.6, .7, 3.6, ("#4d6e34", "#5a7a3c", "#43602c")) + [slab(-4.4, 2.8, -6.0, -.1, 0, .05, "#a58a80")] + [q for k in range(7) for q in cypress(10.6, 1.0 + 1.6 * k, 1.2, 3.4, ("#4d6e34", "#5a7a3c", "#43602c"))]
    aug("440049653", "Szarozielony dom z garażem pod balkonem, ul. Groszkowa 3", "a sage-grey house under wine-brown tiles: a garage gate in the base with a bellied iron balcony above it, a barred window, a small square one at the peak, the entrance cut into the right corner behind a pillar up a few brown steps; brown iron fields with a diamond in each between piers of dark brick.",
        [22.9715125, 53.8353652], 8.7, 13.6, colors(sage, wine, walnut, "#74483c", door=walnut, chimney="#a5583c"), 3.55, b, cap=[.2, 5.8, .2, 13.3], low=[(6.02, 9.5, -1, 2.98, .05), (8.12, 10, 5.5, 10, 2.8)], seen="the front")
    # 1
    pistachio, brickred, dusk = "#d5dcae", "#9a4a34", "#7a4038"
    F, G, L, R = ((3.5, .05), (6.3, .05)), ((0, .8), (9.7, .8)), left(10.7), ((9.7, .9), (9.7, 10.7))
    b = gabled(9.7, 10.7, (4.65, 4.7), (4.85, 8.3), pistachio, brickred, base=2.9, front=.82, over=.95, out=1.5, verge=dusk) + [body([(3.5, 2.9), (6.3, 2.9), (6.3, 7.15), (4.85, 8.2), (3.5, 7.1)], .05, .9, pistachio), slab(3.52, 6.28, .06, .9, 0, 3.0, pistachio), slab(-.8, .4, -.7, .8, 4.2, 4.35, dusk)]
    b += [sheet(-2.0, 3.4, -.9, .9, 3.0, 3.95, brickred, over=.1), slab(-2.1, 3.5, -1.0, -.92, 2.78, 3.02, dusk)] + [slab(t - .08, t + .08, -.85, -.69, 0, 2.95, "#7a4a34") for t in (-1.8, .6)] + lit(F, [(.92, .8, 4.6, 5.9, 1)], dusk) + lit(G, [(2.5, .7, 4.35, 5.75, 1), (6.95, .85, 3.95, 5.7, 1), (7.4, .5, 1.6, 2.8, 1)], dusk) + leaf(G, 1.4, .95, .5, 2.6, "#6a3428", dusk) + lit(G, [(2.8, .6, 1.5, 2.6, 1)], dusk)
    b += [q for d in (4.0, 9.0) for q in side_window(8.4, d, 9.7, 4.7, 4.85, 8.3)] + side_window(8.4, 6.0, 9.7, 4.7, 4.85, 8.3, 2) + stack(3.6, 3.6, 7.0, 8.9, "#a5866a", .8, .6, pattern="brick") + stack(6.2, 6.0, 7.4, 8.8, "#a5866a", .8, .6, pattern="brick") + foot((F, G, L, R), .45, "#8a5a4c") + [slab(9.6, 9.72, .66, .78, .1, 4.5, dusk)] + lit(L, [(3.0, 1.2, 1.5, 2.8, 2), (7.0, 1.2, 1.5, 2.8, 2)], dusk) + [slab(-2.0, 3.4, -.8, .8, 0, .3, "#a59a8c")]
    b += [q for a, z, g, base in ((-4.8, -1.4, 3.4, None), (-1.0, 11.6, 2.52, ("#a5583f", .15)), (11.6, 14.0, 2.4, ("#a5583f", .2))) for q in lane((a, -5.6), (z, -5.5), "iron", "#26282c", "#8a4a3c" if base is None else None, base, 1.3, g, wide=.5) + bows((a, -5.6), (z, -5.5), "#26282c", gap=g, high=1.22, rise=.2, two=False)]
    PLUM = ("#5a2634", "#6a2e3e", "#7a3440")
    b += tree(4.8, -2.4, 3.8, .3, 5.0, PLUM, "#4a2a2c") + tree(-1.6, -2.8, 3.6, .3, 4.6, PLUM, "#4a2a2c") + tree(12.6, -2.6, 3.8, .3, 5.6, PLUM, "#4a2a2c") + clump(1.6, -1.8, 1.8, 1.7, "#8a9c8a", "#7a907c") + [slab(8.4, 9.6, -.6, .4, 0, .7, "#8f9294")] + [q for k in range(9) for q in cypress(11.4, 1.0 + 1.35 * k, 1.1, 3.2, ("#4d6e34", "#5a7a3c", "#43602c"))]
    aug("440050210", "Pistacjowy dom za czerwonolistnymi śliwami, ul. Groszkowa 1", "a pale pistachio house under brick-red tiles: the middle of its gable stands forward under the peak, a tiled canopy on posts covers the side entrance, four roof windows in the long slope; three red-leaved plum trees behind a black iron fence with waving rails hide half of the front.",
        [22.9716847, 53.8352276], 9.7, 10.7, colors(pistachio, brickred, dusk, "#8a5a4c", door="#6a3428", chimney="#a5866a"), 3.0, b, cap=[.2, 9.5, 1.0, 10.5], seen="the front between the trees and the right side from up the street")
    # the outbuilding across the lawn
    pale, steel, dark = "#dedcd6", "#8f979c", "#3f464d"
    F, E1, L = ((.2, 7.0), (11.3, 7.05)), ((11.5, 7.0), (11.5, .1)), ((0, 12.5), (.1, 7.0))
    b = [wedge(.1, 15.35, 7.02, 12.5, 2.2, 3.35, 3.95, pale), sheet(0, 15.4, 6.9, 12.7, 3.42, 4.05, steel, over=.2)] + seams(.1, 15.4, 6.8, 12.7, 3.42, 4.05, "#757d82", .5) + [slab(-.2, .15, 6.9, 12.6, 3.3, 4.2, pale), slab(7.6, 15.3, 12.4, 16.6, 2.2, 2.9, pale)]
    b += lit(F, [(3.03, 1.75, 1.35, 2.35, 3), (2.95, .9, 2.85, 3.25, 1), (6.4, .8, 2.85, 3.25, 1), (9.55, .95, 2.6, 3.2, 1), (7.55, .7, 1.1, 2.4, 1)], dark, glass="#4a5358") + leaf(F, 6.4, .85, .1, 2.35, dark) + [on(F, 8.6, 10.7, .1, 2.35, dark, out=.05), on(F, 9.63, 9.67, .1, 2.35, "#2a2f34", out=.07)] + stack(6.8, 10.0, 3.8, 4.7, "#a5583c", .5, .5, pattern="brick") + blockwork(F, 0, 11.0, .1, 3.2, "#cfccc4", .35, .8, .008) + [slab(1.0, 5.6, 5.9, 6.7, 0, .45, "#8f8c86")] + clump(2.4, 6.2, 2.0, .9, "#8aa84c", "#c5c0b0")
    b += [q for t in (11.8, 12.7, 13.6) for q in cypress(t, 5.0, 1.0, 2.9, ("#4d7034", "#5a7e3c", "#43642c"))] + net((2.0, -10.6), (9.6, -10.6), "#8f979c", high=1.5, gap=2.5) + net((9.8, -10.6), (15.4, -10.6), "#8f979c", high=1.55, gap=2.8) + net((15.6, -10.6), (24.0, -10.4), "#8f979c", high=1.5, gap=2.6) + [q for t, y in ((1.6, 1.6), (4.6, 1.5), (7.4, 2.4), (8.6, 2.2), (16.6, 2.4), (18.0, 2.6), (19.6, 2.5), (21.4, 2.6)) for q in cypress(t, -9.6, 1.2, y, ("#4d7034", "#5a7e3c", "#43642c"))]
    aug("440050228", "Biały budynek gospodarczy na trawniku, ul. Groszkowa", "a long low outbuilding of white-painted blocks under one gentle slope of seamed sheet: a graphite door, a double garage gate, a horizontal window and small lights in a row under the eave; it stands far back across a lawn behind a wire fence with young thujas.",
        [22.9724718, 53.8348242], 15.4, 16.8, colors(pale, steel, dark, "#a5a29a", chimney="#a5583c"), 2.3, b, cap=[.3, 15.2, 7.2, 12.4], low=[(-1, 16.5, -1, 6.9, .05)], seen="the long side towards the street")


DATES.update({
    "440236462": (2010, 2012, "new house with a columned porch, still in grey cement render in July 2012"),
    "440050073": (2005, 2012, "house of bare concrete blocks with a balcony over the garage, as in July 2012"),
    "440049618": (2003, 2010, "house of yellow brick with two arched dormers"),
    "440049544": (2004, 2011, "orange house with a tall chimney on its front"),
    "440050097": (1990, 2002, "tall house with a very steep gable and a loggia"),
})


def fieldstone(p0, p1, n, color, *, pier=1.75, dip=.5):
    """A fence of field stones whose wall sinks in a curve between wide-footed piers, each hollow filled with iron bars that follow it."""
    line, long = (p0, p1), ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    STONES, g, out = ("#8f7a70", "#a59a92", "#7a6a68", "#b0a294", "#6d625e"), long / n, []
    low = lambda x: pier - (pier - dip) * min(1, sin(pi * x) * 1.18) ** .8 if 0 < x < 1 else pier  # noqa: E731
    for k in range(n):
        for j in range(10):
            a, b = j / 10, (j + 1) / 10
            out.append(face(line, [(g * (k + a), -.1), (g * (k + b), -.1), (g * (k + b), low(b)), (g * (k + a), low(a))], "#8a7c74", out=.16, near=-.16))
            for i in range(5):                                                # single stones, a little proud of the wall
                s, y = g * (k + a) + g / 10 * (.15 + .7 * ((i * 37 + j * 53 + k * 29) % 10) / 10), .12 + .33 * i + .1 * (j % 2)
                if y + .15 < min(low(a), low(b)):
                    out.append(face(line, octagon(s, y, .124 + .029 * ((i + j) % 3), 7), STONES[(i * 3 + j + k) % 5], out=.185, near=.12))
        for j in range(1, 14):
            x = j / 14
            top_ = 1.42 + .24 * sin(pi * x)
            if low(x) < top_ - .1:
                out.append(on(line, g * (k + x) - .014, g * (k + x) + .014, low(x) - .05, top_, color, out=.03, near=-.03))
        pts = [(.1 + .8 * i / 6, 1.32 + .24 * sin(pi * (.1 + .8 * i / 6))) for i in range(7)]
        out += [face(line, ring([(g * (k + u), v), (g * (k + p), q), (g * (k + p), q + .05), (g * (k + u), v + .05)]), color, out=.05, near=-.02) for (u, v), (p, q) in zip(pts, pts[1:])]
        c = .75
        out += [face(line, ring([(g * (k + .5) + a, c + b), (g * (k + .5) + a + .06, c + b), (g * (k + .5) + p + .06, c + q), (g * (k + .5) + p, c + q)]), color, out=.05) for a, b, p, q in ((-.2, 0, .0, .22), (.0, .22, .2, 0), (-.1, -.2, .12, .12))]
    for k in range(n + 1):
        out.append(on(line, max(0, g * k - .24), min(long, g * k + .24), pier - .02, pier + .1, "#c5beb2", out=.24, near=-.24))
    return out


def zakole(street):
    """Zakole, photographed only in July 2012, when half of it was still fields."""
    jul = houses(street("ulica Zakole", "2012-07"))
    # the grey house with columns
    cement, night, umber = "#8f8c86", "#3a4044", "#3f2a26"
    F, L, R = wall(11.7), left(10), side(11.7, 10)
    b = villa(0, 11.7, 0, 10.0, 4.75, 8.4, night, over=.7) + [slab(.02, 11.68, .02, 9.98, 4.0, 4.7, cement), body([(3.0, 4.7), (8.4, 4.7), (8.4, 6.2), (5.7, 8.35), (3.0, 6.2)], -1.6, 4.4, cement), pitch(2.3, 5.75, 5.7, 8.5, -2.1, 4.6, night), pitch(5.7, 8.5, 9.1, 5.75, -2.1, 4.6, night), pitch(2.25, 5.55, 5.7, 8.35, -2.16, -2.1, "#2f3336", .3), pitch(5.7, 8.35, 9.15, 5.55, -2.16, -2.1, "#2f3336", .3)]
    P = ((3.0, -1.62), (8.4, -1.62))
    b += [face(P, ring([(2.7 + 1.35 * cos(pi * k / 8), 4.72 + 1.2 * sin(pi * k / 8)), (2.7 + 1.35 * cos(pi * (k + 1) / 8), 4.72 + 1.2 * sin(pi * (k + 1) / 8)), (2.7, 4.72)]), "#5f5c58", out=.012) for k in range(8)] + [slab(3.0, 8.4, -1.6, .0, 4.6, 4.72, "#7d7a74")]
    b += [slab(t - .16, t + .16, -1.5, -1.18, .95, 4.65, "#a09d96") for t in (3.35, 8.05)] + lit(F, [(1.5, .9, 2.75, 4.25, 2), (2.65, .9, 2.75, 4.25, 2), (5.17, .8, 3.25, 4.25, 1), (9.08, .9, 2.9, 4.35, 2), (10.2, .9, 2.9, 4.35, 2)], umber) + leaf(F, 6.58, .95, 1.95, 4.05, "#5a3424", umber, ((.35, .65, .45, .85),)) + [on(F, a, a + .7, 3.45, 3.49, "#e4e2dc", out=.09) for a in (1.15, 2.3, 8.73, 9.85)]
    b += [slab(2.6 - .32 * k, 8.9 + .32 * k, -2.0 - .32 * k, 0, 0, 1.9 - .3 * k, "#a5a29a" if k % 2 else "#9a978f") for k in range(6)] + [on(F, 5.95, 6.1, 4.3, 4.45, "#2f2f30", out=.12)] + foot((F, L, R), 1.05, "#7f7c76") + skylight(3.2, 1.7, (0, 4.75), (5.0, 8.4)) + skylight(9.0, 1.7, (0, 4.75), (5.0, 8.4)) + stack(4.0, 3.8, 7.2, 9.3, "#5a4240", .65, pattern="brick") + stack(8.2, 3.6, 7.0, 9.5, "#5a4240", .65, pattern="brick")
    b += lit(R, [(3.0, 1.2, 2.75, 4.2, 2), (6.8, 1.2, 2.75, 4.2, 2)], umber) + lit(L, [(3.0, 1.2, 2.75, 4.2, 2), (6.8, 1.2, 2.75, 4.2, 2)], umber) + [slab(t - .05, t + .05, -.13, -.02, .1, 4.4, night) for t in (.08, 11.62)] + net((14.6, -9.0), (14.4, 12.0), "#3f6a4c", high=1.3, gap=2.6, base=("#a09c94", .25)) + net((-3.6, -9.0), (-3.4, 12.0), "#3f6a4c", high=1.3, gap=2.6, base=("#a09c94", .25))
    jul("440236462", "Szary dom z ganeczkiem na kolumnach, ul. Zakole", "a new house in raw grey cement render under graphite tiles: a heavy gable with an arched niche rests on two thin columns over the entrance, fan-like steps spread out below it, paired windows in dark brown either side. It is shown as in July 2012; the colour it was given later is not known.",
        [22.9544165, 53.8479430], 11.7, 10.0, colors(cement, night, umber, "#7f7c76", door="#5a3424", chimney="#5a4240"), 4.1, b, seen="the front")
    # the house of bare blocks
    block, rust, oxide = "#a5a49e", "#a54a30", "#8a2c28"
    F, G, L, R = ((6.1, 0), (10.5, 0)), ((0, 1.2), (6.1, 1.2)), ((0, 10.6), (0, 1.2)), side(10.5, 10.6)
    y = lambda t: 5.55 + .69 * t if t < 5.3 else 9.2 - .69 * (t - 5.3)  # noqa: E731
    b = [body([(0, 4.0), (10.5, 4.0), (10.5, y(10.5)), (5.3, 9.2), (0, y(0))], 0, 10.6, block), pitch(-1.0, y(-1.0), 5.3, 9.22, -.7, 10.9, rust), pitch(5.3, 9.22, 11.5, y(11.5), -.7, 10.9, rust), slab(0, 6.1, 0, 1.2, 3.72, 4.02, block), slab(0, 6.1, 0, 1.2, .95, 1.18, "#b5b2aa")] + flank(L, 2.6, 6.4, 4.6, 4.2, 6.3, 8.1, block, rust, over=.5, out=1.0)
    b += [slab(t, t + .25, .03, .28, a, z, block) for t in (.02, 5.8) for a, z in ((0, .95), (1.18, 3.75))] + lit(wall(10.5), [(3.6, .92, 5.1, 6.25, 1), (6.66, .95, 5.1, 6.25, 1), (7.95, 1.2, 2.3, 3.55, 2), (8.1, .85, .1, .75, 1)], WHITE) + leaf(G, 1.1, .85, 1.25, 3.5, WHITE, None, ((.15, .85, .45, .95),)) + lit(G, [(2.6, 1.7, 2.1, 3.5, 2)], WHITE) + [on(G, 1.0, 3.7, -.1, .9, oxide, out=.05), on(G, 2.33, 2.38, -.1, .9, "#6a1e1c", out=.07)]
    b += lit(L, [(5.3, .95, 2.05, 3.55, 1), (7.4, .95, 2.05, 3.55, 1), (4.0, 1.1, .0, .8, 2), (7.6, 1.1, .0, .8, 2), (4.0, .8, 4.6, 5.7, 1), (5.2, .8, 4.6, 5.7, 1)], WHITE) + lit(R, [(3.0, 1.2, 2.2, 3.55, 2), (7.0, 1.2, 2.2, 3.55, 2)], WHITE) + stack(3.6, 6.4, 7.8, 9.9, "#8a3c2c", .7, pattern="brick") + [q for ln, s, a, z in ((wall(10.5), 10.5, 4.05, 5.5), (F, 4.4, .1, 3.7), (G, 6.1, 1.2, 3.7), (L, 9.4, .1, 5.4), (R, 10.6, .1, 5.4)) for q in blockwork(ln, 0, s, a, z, "#82817b", .25, .55, .012)]
    for j in range(14):                                                       # the same courses in the gable, cut by its slopes
        h_ = 5.6 + .25 * j
        a, z = max(.1, (h_ + .25 - 5.55) / .69 + .1), min(10.4, 5.3 + (9.2 - h_ - .25) / .69 - .1)
        if z - a > .5:
            m = max(1, round((z - a) / .55))
            b += [on(wall(10.5), a, z, h_, h_ + .022, "#82817b", out=.012)] + [on(wall(10.5), a + (z - a) * (k + .5 * (j % 2)) / m, a + (z - a) * (k + .5 * (j % 2)) / m + .022, h_, h_ + .25, "#82817b", out=.008) for k in range(1 - j % 2, m)]
    b += [on(ln, 0, s, h_, h_ + .22, "#8a877f", out=.02) for ln, s, h_ in ((wall(10.5), 10.5, 4.15), (F, 4.4, 1.0), (R, 10.6, 1.0), (L, 9.4, 1.0))] + [slab(-.05, .07, .9, 1.02, .1, 5.0, "#5a2c26")]
    RED = "#a5302a"
    b += net((-4.9, -7.9), (-1.4, -7.8), RED, high=1.35, gap=1.75) + net((-1.2, -7.8), (4.0, -7.5), RED, high=1.4, gap=2.6) + net((4.2, -7.4), (12.6, -6.6), "#6a4a44", high=1.3, gap=2.8) + net((12.8, -6.6), (15.4, -6.4), RED, high=1.35, gap=2.6) + net((-5.0, 12.0), (-4.9, -7.8), "#8a7a74", high=1.2, gap=2.8) + [q for t, d, w, h_ in ((4.6, -4.4, 2.0, 2.9), (6.4, -4.2, 1.8, 2.3), (8.2, -4.0, 1.9, 2.5), (10.2, -4.0, 1.7, 2.1), (12.0, -3.6, 2.2, 3.6)) for q in spruce(t, d, w, h_, "#4d6e40")]
    jul("440050073", "Dom z gołych bloczków z czerwoną bramą, ul. Zakole", "a house left in bare pale concrete blocks under a rust-red tiled roof: a balcony without a railing lies in the front above an oxide-red garage gate, white windows of several sizes, a gabled dormer on the side; red posts with wire mesh, young spruces. It is shown as in July 2012.",
        [22.9529890, 53.8484917], 10.5, 10.6, colors(block, rust, WHITE, "#8a877f", chimney="#8a3c2c"), 4.05, b, cap=[.2, 10.3, 1.4, 10.4], low=[(-1, 6.08, -1, 1.18, .05)], seen="the front and the left side")
    # 13
    straw, choc, brick, teak = "#d5bd80", "#4a3a36", "#a5604a", "#6a3a26"
    F, G, L, R = ((0, 0), (5.0, 0)), ((5.0, 1.0), (10.9, 1.0)), ((0, 13.5), (0, 0)), ((10.9, 1.0), (10.9, 12.1))
    b = [slab(5.02, 10.88, 1.02, 12.08, 3.5, 4.7, straw), slab(.02, 4.98, .02, 13.48, 3.5, 4.3, straw)] + hipblocks(5.0, 10.9, 1.0, 12.1, 4.75, 8.8, choc, over=.8) + saddle(0, 5.0, 0, 6.2, 13.5, 4.5, 8.0, 4.5, 3.4, straw, choc, .7, (.6, .2)) + [slab(5.3, 10.6, 1.8, 11.4, 4.6, 5.2, straw), face(((5.0, 0), (5.0, 13.5)), [(2.2, 5.6), (12.0, 5.0), (6.2, 7.98)], choc)]
    D = ((5.0, .5), (8.2, .5))
    b += gablet(5.0, 8.2, .5, 6.0, 4.5, 6.9, 8.3, straw, choc, over=.75, out=.9) + flank(R, 3.2, 7.2, 4.4, 4.5, 6.6, 8.2, straw, choc, over=.6, out=.7)
    def arched_window(ln, s, w, y0, y1, *, out=.03):
        """An arched window in a surround of bare red brick."""
        r, q = w / 2, []
        for u, c, o in ((.24, brick, out), (.0, teak, out + .03)):
            q.append(face(ln, [(s - r - u, y0), (s + r + u, y0), *[(s + (r + u) * cos(pi * k / 8), y1 - r + (r + u) * sin(pi * k / 8)) for k in range(9)]], c, out=o))
        for a, z in ((s - r + .07, s - .04), (s + .04, s + r - .07)):
            near_ = min(abs(a - s), abs(z - s))
            far_ = max(abs(a - s), abs(z - s))
            hi, lo_ = y1 - r + (r * r - near_ ** 2) ** .5 - .08, y1 - r + max(0, r * r - far_ ** 2) ** .5 - .04
            pts = [(a, y0 + .08), (z, y0 + .08), (z, hi if z < s else lo_), (a, lo_ if z < s else hi)]
            q.append(face(ln, pts, "#4d575c", out=out + .05))
        return q
    framed = lambda ln, spec: [q for s, w, a, z in spec for q in (on(ln, s - w / 2 - .24, s + w / 2 + .24, a - .2, z + .22, brick, out=.02), *(on(ln, s + sg * (w / 2 + .24) - .06, s + sg * (w / 2 + .24) + .06, a + .3 * k, a + .3 * k + .14, brick, out=.02) for sg in (-1, 1) for k in range(int((z - a) / .3))), *lit(ln, [(s, w, a, z, 2)], teak, out=.03, sill=teak))]  # noqa: E731
    b += arched_window(D, 1.6, 1.4, 4.6, 6.85) + arched_window(((11.35, 1.0), (11.35, 12.1)), 5.2, 1.35, 5.2, 6.85) + [slab(10.88, 11.33, 4.25, 8.15, 4.6, 6.6, straw)]
    b += framed(G, [(3.95, 1.3, 2.7, 4.15)]) + framed(R, [(3.3, 1.35, 2.7, 4.2), (7.8, 1.3, 2.7, 4.2)]) + framed(F, [(2.2, 1.4, 2.6, 4.0)]) + [on(G, .75, 2.45, 1.35, 4.35, brick, out=.02)] + leaf(G, 1.6, 1.15, 1.35, 4.1, "#7a4426", teak, ((.4, .6, .45, .8),)) + lit(L, [(4.0, 1.3, 2.6, 4.0, 2), (9.0, 1.3, 2.6, 4.0, 2)], teak) + [slab(4.6, 8.4, -1.0, 1.0, 4.2, 4.5, straw), slab(4.5, 8.5, -1.1, 1.0, 4.42, 4.56, "#5a4038")]
    b += [q for p0, p1, z in (((4.55, -1.02), (8.45, -1.02), 3.9), ((4.55, .9), (4.55, -1.0), 1.9), ((8.45, -1.0), (8.45, .9), 1.9)) for q in grid((p0, p1), 0, z, 4.56, .95, "iron", "#26262a")] + pots(5.2, 6.4, -.95, 4.6, 2, "#8a9a40") + [slab(4.8, 8.2, -1.0, 1.0, 0, 1.35, "#a5604a", pattern="brick")] + steps(5.6, 7.4, -2.6, -1.0, 1.35, 6, "#a5604a", "#26262a")
    b += foot((F, G, L, R), 1.3, "#8a4a3a", pattern="brick") + skylight(10.0, 2.4, (1.0, 4.75), (4.0, 7.4), w=.6) + [slab(5.6, 5.64, 3.0, 3.04, 8.2, 8.75, "#26262a"), slab(5.45, 5.8, 2.95, 3.09, 8.7, 8.95, "#2f2a26")] + stack(3.0, 6.4, 7.6, 8.9, straw, .7, pattern="brick") + [slab(10.82, 10.95, .86, .98, .1, 4.5, choc), slab(8.95, 9.05, .86, .98, .1, 4.5, "#e4e2da"), slab(9.6, 10.3, .8, .98, 1.4, 2.3, "#e4e2da")]
    b += fieldstone((-6.4, -4.2), (14.6, -5.0), 8, "#1f1f22") + fieldstone((14.6, -5.0), (23.6, 9.0), 6, "#1f1f22") + lane((23.7, 9.2), (25.4, 12.4), "iron", "#1f1f22", "#9a8c84", None, 1.5, 3.6, wide=.5) + [on(((23.8, 8.2), (12.0, 15.5)), 0, 13.8, .1, 1.5, "#7a3428", out=.04, near=-.04, pattern="timber")] + clump(2.4, -2.4, 2.0, 1.3, "#6d8c3c", "#8a9c48") + clump(9.6, -2.0, 2.2, 1.2, "#d5d058", "#7a9a40") + clump(13.0, 1.6, 1.8, .9, "#7a9a48", "#8a6a50") + clump(16.4, 4.2, 1.8, 1.0, "#5f7e3a", "#a5a848")
    jul("440049618", "Dom z żółtej cegły za płotem z polnych kamieni, ul. Zakole 13", "a house of yellow brick under chocolate tiles: two dormers, one to each street, with arched windows edged in red brick, a balcony of black iron over the entrance, every window set in toothed brick; round the corner plot runs a wall of field stones that dips between wide-footed piers like a string of bowls, each bowl filled with iron bars and a scroll of leaves.",
        [22.9523621, 53.8493737], 10.9, 13.5, colors(straw, choc, teak, "#8a4a3a", door="#7a4426", chimney=straw), 3.6, b, cap=[.3, 10.6, 1.2, 11.2], walls="brick", seen="the front and the right side")
    # the orange house beyond it
    orange, umber, wine = "#d59a62", "#5f4640", "#7a2c26"
    F, L, R = wall(12.4), ((0, 14.7), (0, .1)), side(12.4, 10.7)
    b = [slab(.02, 12.38, .12, 10.68, 3.0, 4.8, orange)] + saddle(0, 12.4, .1, 5.4, 10.7, 4.85, 8.2, 4.85, 3.9, orange, umber, .8, (.6, .6)) + gablet(4.6, 8.6, -.4, 5.6, 4.6, 7.4, 8.6, orange, umber, over=.8, out=.6) + [slab(.02, 7.9, 10.6, 14.68, 2.9, 4.4, orange), *hipblocks(0, 8.0, 7.4, 14.7, 4.5, 7.3, umber, over=.6)]
    U = ((4.6, -.4), (8.6, -.4))
    b += [on(U, 1.15, 2.85, 5.0, 6.4, "#4a2e26", out=.03), face(U, [(1.15, 6.4), (2.85, 6.4), (2.7, 6.85), (2.35, 7.1), (1.65, 7.1), (1.3, 6.85)], "#4a2e26", out=.03), on(U, 1.27, 1.95, 5.1, 6.4, "#4d575c", out=.05), on(U, 2.05, 2.73, 5.1, 6.4, "#4d575c", out=.05), slab(4.8, 8.4, -1.4, -.4, 4.4, 4.6, "#8a5a44")] + grid(((4.85, -1.35), (8.35, -1.35)), 0, 3.5, 4.6, .95, "iron", "#3a2a26") + stack(9.4, -.35, 0, 9.6, wine, .9, .6, pattern="brick")
    b += lit(F, [(6.6, 2.1, 1.9, 3.5, 3), (2.6, 1.4, 1.9, 3.4, 2), (11.2, 1.0, 1.9, 3.4, 1)], "#4a2e26") + lit(L, [(6.0, 1.3, 1.9, 3.3, 2), (11.0, 1.3, 1.9, 3.3, 2)], "#4a2e26") + lit(R, [(2.6, 1.3, 1.9, 3.3, 2), (6.4, 1.3, 1.9, 3.3, 2)], "#4a2e26") + skylight(11.0, 2.4, (.1, 4.85), (5.4, 8.2)) + foot((F, L, R), .7, "#8a5a44") + laths((1.6, -8.65), (16.0, -8.8), "#7a3428", high=1.5) + clump(1.4, -3.0, 3.0, 2.6, "#5f7e3a", "#6d8c44") + clump(-2.0, -4.0, 2.6, 2.4, "#6d8c3c", "#5f7e34")
    jul("440049544", "Pomarańczowy dom z kominem na froncie, ul. Zakole", "a warm orange house under dark brown tiles: a gable with a balcony and an arched window stands in the middle, next to it a tall wine-red chimney climbs the outside of the front; it was seen from across the neighbour's garden behind a fence of crossed laths.",
        [22.9525004, 53.8495069], 12.5, 14.7, colors(orange, umber, "#4a2e26", "#8a5a44", chimney=wine), 3.2, b, cap=[1.4, 12.2, .4, 10.4], seen="the front, from farther off")
    # 28
    drab, pitch_, plinth = "#a5947c", "#4a4648", "#7a5a50"
    F, L, R = wall(9.1), left(10.5), side(9.1, 10.0)
    y = lambda t: 5.35 + 1.42 * t if t < 4.75 else 12.1 - 1.42 * (t - 4.75)  # noqa: E731
    b = [body([(4.3, 5.0), (9.1, 5.0), (9.1, y(9.1)), (4.75, 12.05), (4.3, y(4.3))], 0, 10.2, drab), body([(0, 5.0), (4.3, 5.0), (4.3, y(4.3)), (0, y(0))], 1.3, 10.2, drab), slab(0, 4.3, -.02, 1.3, 4.78, 4.99, "#8a7c6c"), slab(1.95, 4.3, 0, 1.3, 7.9, 8.05, "#3f3a3a"), pitch(-.85, y(-.85), 4.75, 12.1, -.75, 10.6, pitch_), pitch(4.75, 12.1, 9.95, y(9.95), -.75, 10.6, pitch_), pitch(-.85, y(-.85) - .2, 4.75, 11.9, -.8, -.75, "#33302f", .32), pitch(4.75, 11.9, 9.95, y(9.95) - .2, -.8, -.75, "#33302f", .32)]
    b += flank(L, 3.0, 6.4, 3.6, 4.6, 8.0, 9.6, drab, pitch_, over=.45, out=.9)
    U = ((0, 1.3), (4.3, 1.3))
    b += lit(F, [(6.4, 1.4, 6.2, 7.7, 2), (6.0, 1.0, 3.4, 4.75, 1), (.4, .5, 1.0, 1.95, 1)], WHITE, case="#5a4038", wide=.07, sill=plinth) + leaf(F, 5.35, .8, 2.45, 4.75, WHITE, None, ((.15, .85, .45, .95),)) + [face(F, [(5.3, 8.75), (6.15, 8.75), (5.3, 9.75)], "#5a4038", out=.03), face(F, [(5.38, 8.83), (6.0, 8.83), (5.38, 9.55)], "#4d575c", out=.05), on(F, 5.6, 5.95, 4.95, 5.15, "#8a7c6c", out=.05), on(F, 6.2, 6.6, 7.9, 8.1, "#8a7c6c", out=.05), on(F, 4.5, 4.6, 1.2, 9.6, "#c5b8a0", out=.05), on(F, 4.55, 4.85, 5.0, 5.4, "#26262a", out=.12), on(F, 4.0, 4.3, 4.3, 4.65, "#d5d0c4", out=.05)]
    b += lit(U, [(1.45, 1.3, 5.9, 7.3, 2)], WHITE, case="#5a4038", wide=.07) + leaf(U, 2.7, .85, 5.05, 7.3, WHITE, None, ((.12, .88, .4, .95),)) + lit(F, [(1.75, 1.3, 3.3, 4.65, 2)], WHITE, case="#5a4038", wide=.07) + lit(L, [(5.6, 1.0, 6.1, 7.6, 2), (4.4, 1.1, 3.3, 4.6, 2), (8.0, 1.1, 3.3, 4.6, 2), (4.4, .8, 1.1, 1.8, 1)], WHITE, case="#5a4038", wide=.07) + lit(R, [(3.0, 1.0, 3.2, 4.6, 1), (3.0, .8, 1.1, 1.9, 1), (6.8, .9, 1.1, 1.9, 1)], WHITE, case="#5a4038", wide=.07) + side_window(8.6, 3.6, 9.1, 5.93, 4.75, 12.1) + side_window(8.6, 6.6, 9.1, 5.93, 4.75, 12.1)
    b += foot((F, L, R), 2.35, plinth) + [slab(5.0, 9.0, -1.5, 0, 2.2, 2.4, "#c5bcb0"), slab(5.1, 9.0, -1.4, 0, 0, 2.2, "#b5a898")] + flight(12.0, 9.0, 0, 2.38, -1.5, -.3, "#8a6a60", 9) + stack(5.4, 4.0, 10.6, 13.2, "#c9a24e", .9, .7, pattern="brick") + stack(4.0, 7.6, 10.4, 12.5, "#c9a24e", .7, .6, pattern="brick") + [slab(7.9, 7.96, -3.0, -2.94, 0, 2.6, "#26262a"), slab(7.8, 8.06, -3.1, -2.84, 2.6, 3.0, "#26262a")]
    PR = "#a5442c"
    b += lane((-3.4, -6.0), (2.0, -8.4), "iron", "#26282c", PR, None, 1.55, 5.9, wide=.5, cap="#8a4a3c") + lane((2.0, -8.4), (3.7, -9.1), "iron", "#26282c", PR, None, 1.55, 1.9, wide=.5, cap="#8a4a3c") + lane((3.7, -9.1), (9.6, -11.0), "iron", "#26282c", PR, (PR, .15), 1.5, 5.9, wide=.5, cap="#8a4a3c") + lane((9.6, -11.0), (17.0, 2.0), "iron", "#26282c", PR, None, 1.45, 3.6, wide=.45, cap="#8a4a3c") + lane((-6.5, 10.0), (-3.5, -5.8), "iron", "#26282c", PR, None, 1.45, 3.4, wide=.45, cap="#8a4a3c")
    b += clump(-3.4, 1.0, 4.4, 4.2, "#7a9a48", "#6d8c3c") + clump(10.4, -7.4, 3.4, 3.2, "#7a9040", "#6d8438") + clump(4.6, -4.6, 3.4, 1.3, "#4d6e34", "#5a7a3c") + cypress(12.8, -1.6, 2.0, 3.4, ("#5f7e3a", "#6d8c44", "#527032"))
    jul("440050097", "Wysoki dom ze stromym szczytem, ul. Zakole 28", "a tall narrow house in brownish render, its gable to the road as steep as a tent and split by a step: the left half draws back into two loggias one above the other under a dark lintel, the right half has a door high above the ground, white windows in thin brown frames and a small triangular one; brick chimneys of yellow brick, red brick piers with plain black iron.",
        [22.9522138, 53.8488082], 9.1, 10.5, colors(drab, pitch_, WHITE, plinth, chimney="#c9a24e"), 5.0, b, seen="the front, the left side in part and part of the right side")


DATES.update({
    "978800649": (1950, 1970, "cottage clad in grey boards by the lake"),
    "978800760": (2018, 2023, "small new house with a gabled entrance, still in bare render"),
    "978800677": (2016, 2021, "bungalow with its gable to the road and a double garage"),
    "1223695610": (2018, 2022, "new house with solar panels over the whole front slope"),
    "1304092873": (2020, 2023, "street end of a row of new houses"),
    "1304092872": (2020, 2023, "second half of a row of new houses"),
    "1308601141": (2020, 2023, "street end of a row of new houses"),
    "1308601142": (2020, 2023, "second half of a row of new houses"),
})


def row(end):
    """Two homes of a row whose gable looks to the road, on an outline 14.6 m wide and 13.5 m deep: the yard with the garages at the left,
    the gardens at the right. `end` says which gable is free: "front" or "back"."""
    white, grey, ink, dark, brick = "#e6e5e1", "#9fa3a8", "#33363a", "#2b2e33", "#a56a4e"
    A, C = 2.1, 8.7
    Y, G, F, B = ((A, 13.5), (A, 0)), ((14.6, 0), (14.6, 13.5)), ((A, 0), (14.6, 0)), ((14.6, 13.5), (A, 13.5))
    b = [slab(A, 14.6, -.015, 13.515, .1, 5.75, white), body([(A, 5.7), (14.6, 5.7), (14.6, 5.9), (C, 9.25), (A, 5.85)], -.014, 13.514, white), pitch(A - .12, 5.88, C, 9.27, -.02, 13.52, ink, .1), pitch(C, 9.27, 14.72, 5.93, -.02, 13.52, ink, .1), slab(C - .08, C + .08, -.02, 13.52, 9.3, 9.42, ink)]
    b += [q for k in range(1, 26) for d in [13.5 * k / 26] for q in (pitch(A, 6.03, C, 9.36, d - .015, d + .015, "#26292d", .05), pitch(C, 9.36, 14.6, 6.08, d - .015, d + .015, "#26292d", .05))]
    for d0 in (.35, 7.0):                                                     # each home: 6.2 m of the row
        d1 = d0 + 6.2
        s = 13.5 - d1                                                         # its beginning along the yard wall, which runs towards the road
        b += [on(Y, s + .1, s + 6.1, .1, 3.0, brick, out=.022, pattern="brick"), on(Y, s + .5, s + 3.3, .1, 2.5, dark, out=.065), *joints(Y, s + .55, s + 3.25, [.6, 1.1, 1.6, 2.05], "#1f2226", out=.082), *leaf(Y, s + 4.7, 1.05, .1, 2.45, "#3a3d42", dark)]
        b += [slab(.3, A, d0 + .1, d1 - .1, 3.0, 3.3, ink), slab(.35, .6, d0 + .15, d0 + .35, 0, 3.0, ink), slab(.35, A, d1 - .3, d1 - .12, 0, 3.0, ink)] + lit(Y, [(s + 1.7, 1.2, 4.0, 5.4, 2), (s + 4.6, 1.2, 4.0, 5.4, 2)], dark, glass="#5a666e")
        b += [slab(14.6, 14.9, d0 + .25, d1 - .25, 3.0, 7.0, grey), slab(12.2, 14.95, d0 + .2, d1 - .2, 7.0, 7.16, ink), slab(12.6, 14.62, d0 + .25, d1 - .25, 5.7, 7.0, grey), on(G, d0 + .25, d1 - .25, .1, 3.0, grey, out=.02)]
        W2 = ((14.9, 0), (14.9, 13.5))
        b += lit(W2, [(d0 + 1.7, 1.15, 4.0, 6.1, 1), (d0 + 4.5, 1.15, 4.0, 6.1, 1)], dark, glass="#4a5358") + lit(G, [(d0 + 2.1, 2.9, .15, 2.6, 2), (d0 + 4.8, 1.0, .15, 2.6, 1)], dark, glass="#4a5358", out=.05) + [slab(14.62, 14.74, d, d + .1, .1, 5.8, ink) for d in (d0 + .02, d1 - .02)] + [slab(14.7, 17.4, d0 + .5, d1 - .8, 0, .12, "#b5a894")]
        b += stack(C - 1.4, d0 + 3.2, 8.0, 9.9, ink, .8, .6, cap="#1f2226") + [slab(A - .05, 4.6, d0 + 3.2, d1 - .3, 7.0, 7.14, ink), slab(A + .1, 4.4, d0 + 3.3, d1 - .4, 5.7, 7.0, white)] + lit(((A + .1, 13.5), (A + .1, 0)), [(s + 1.5, 1.3, 5.95, 6.85, 2)], dark, glass="#5a666e")
    E, w = (F, 12.5) if end == "front" else (B, 12.5)
    if end == "front":
        b += [on(F, 9.9, 11.8, .15, 2.95, dark, out=.03)] + lit(F, [(10.85, 1.6, .25, 2.85, 2)], dark, glass="#6a6462", out=.04) + [on(F, 10.05, 11.65, 1.2, 1.28, dark, out=.09), slab(8.0 - .6, 8.0 + .6, -.42, -.03, .5, 1.35, "#d5d5d2")] + [face(((8.0, -.43), (9.0, -.43)), octagon(-.12, .92, .32, 12), "#3a3d42", out=.02), on(F, 2.05 * 2, 2.05 * 2 + .15, 1.9, 2.05, "#c5c5c2", out=.05), on(F, 5.0, 5.15, 7.2, 7.35, "#8a8a88", out=.08)]
        b += [on(((.3, 3.1), (2.1, 3.1)), 0, 1.0, 0, 3.0, ink, out=.05), on(((.3, 3.1), (2.1, 3.1)), 1.0, 1.75, .1, 2.6, "#6a3a30", out=.05)]
    else:
        b += lit(E, [(3.4, 1.4, 1.0, 2.5, 2), (8.6, 1.4, 1.0, 2.5, 2), (6.2, 1.3, 6.2, 7.4, 2)], dark)
    return b, colors(white, ink, dark, "#c5c4c0", chimney=ink)


def pensjonatowa(street):
    """Pensjonatowa, where the car of Street View went."""
    aug, may = houses(street("ulica Pensjonatowa", "2024-08")), houses(street("ulica Pensjonatowa", "2013-05"))
    # the rows
    seen_, what = "the gable to the road, the side of the yard and the side of the gardens", "a row of new white houses with its bare gable to the road under a graphite roof of standing seams without eaves: to the yard a ground floor of brick-brown boards with garage gates and black box porches, to the gardens grey fields with tall dark windows under flat dormers, parted by strips of white."
    slim = net((-1.4, -7.0), (22.0, -6.6), "#33363a", high=1.35, gap=2.7, base=("#6a6c70", .28)) + [q for t in (3.4, 5.6, 8.2, 10.4, 12.8, 15.4, 18.0) for q in clump(t, -5.9, 1.2, .8, "#6d9040", "#7d9e48")]
    b, c = row("front")
    aug("1304092873", "Biały szereg domów z pustym szczytem, ul. Pensjonatowa 4C", what, [22.9184198, 53.8645028], 14.6, 13.5, c, .4, b + slim + lane((-3.6, -7.1), (-1.6, -7.0), "iron", "#33363a", "#5a5c60", None, 1.75, 2.0, wide=.4), cap=[2.3, 14.4, .2, 13.3], low=[(-1, 2.08, -1, 14, .05)], seen=seen_)
    b, c = row("back")
    aug("1304092872", "Biały szereg domów, dalsza część, ul. Pensjonatowa 4D", what, [22.9186113, 53.8644105], 14.6, 13.5, c, .4, b, cap=[2.3, 14.4, .2, 13.3], low=[(-1, 2.08, -1, 14, .05)], seen=seen_ + "; the back gable is a guess")
    wood, black = "#b58a54", "#33302e"
    b, c = row("front")
    shed = [pitch(13.2, 2.85, 16.8, 4.15, -5.6, -.6, wood, .12), pitch(16.8, 4.15, 20.4, 2.85, -5.6, -.6, wood, .12)] + [slab(t, t + .18, d, d + .18, 0, 2.95, black) for t in (14.0, 16.7, 19.5) for d in (-5.2, -1.2)] + [slab(13.8, 19.9, d, d + .16, 2.85, 3.0, black) for d in (-5.2, -1.2)] + [slab(14.2, 19.2, -4.9, -1.4, 0, .5, "#8a7560", pattern="timber")]
    front = net((-6.0, -9.2), (18.6, -9.1), "#33363a", high=1.4, gap=2.7, base=("#5f6266", .28)) + [on(((18.7, -9.1), (20.8, -9.0)), 0, 2.1, 0, 1.6, "#5f6266", out=.08, near=-.08)] + [q for k in range(9) for q in clump(-3.6 + 2.3 * k, -8.0, 1.2, .9, ("#6d9040", "#6a4a48")[k % 2], "#7d9e48")] + [q for t in (2.6, 9.6) for q in (slab(t - .03, t + .03, -5.6, -5.54, 0, 1.3, "#8a7a5a"), *clump(t, -5.6, 1.5, .8, "#b5b848", "#a0a840", base=1.0))] + [slab(8.0, 8.6, -9.9, -9.5, 0, 1.0, "#c9c4b4")]
    aug("1308601141", "Biały szereg domów z drewnianą wiatą, ul. Pensjonatowa 4G", what + " Before this one stands an open timber shed with firewood.", [22.9187271, 53.8647045], 14.6, 13.5, c, .4, flip(b, 14.6) + shed + front, cap=[.2, 12.3, .2, 13.3], low=[(-1, 15.5, -1, 14, .05)], seen=seen_)
    b, c = row("back")
    aug("1308601142", "Biały szereg domów, dalsza część, ul. Pensjonatowa 4F", what, [22.9189256, 53.8646159], 14.6, 13.5, c, .4, flip(b, 14.6), cap=[.2, 12.3, .2, 13.3], low=[(-1, 15.5, -1, 14, .05)], seen=seen_ + "; the back gable is a guess")
    # the grey cottage by the lake
    ash, moss = "#8f8a82", "#8a7468"
    F, L, R = ((0, .85), (14.7, .85)), ((0, 9.0), (0, .7)), ((14.7, .9), (14.7, 9.0))
    b = grained(saddle(0, 14.7, .8, 4.9, 9.0, 3.9, 7.3, 3.9, 3.3, ash, moss, .45, (.35, .35)), ash, "timber") + lit(F, [(1.1, .7, 2.2, 3.1, 1), (6.9, 1.3, 2.05, 3.35, 2), (11.3, 1.0, 2.05, 3.3, 2)], WHITE, case="#c9c5bc", wide=.09) + lit(L, [(3.6, 1.1, 1.95, 3.35, 2), (4.3, .7, 4.9, 5.7, 1)], WHITE, case="#c9c5bc", wide=.09) + lit(R, [(4.0, 1.1, 1.95, 3.3, 2)], WHITE, case="#c9c5bc", wide=.09) + foot((F, L, R), .5, "#8a857c") + stack(7.6, 5.0, 7.0, 8.3, "#8a4a3a", .7, pattern="brick")
    b += lane((-9.0, -5.0), (-3.4, -8.0), "pales", "#4a4642", None, None, 1.25, 2.5) + lane((-3.4, -8.0), (17.0, -7.8), "pales", "#4a4642", None, None, 1.25, 2.6) + spruce(3.2, -1.8, 5.2, 13.5, "#5a7648") + clump(1.6, -1.2, 2.4, 1.6, "#6d8c3c", "#5f7e34") + clump(8.8, -4.6, 1.8, 1.2, "#5f8038", "#6d9044") + clump(11.0, -5.0, 1.8, 1.1, "#5f8038", "#6d9044") + tree(-7.5, 9.5, 4.8, 1.2, 5.2, ("#9ab04a", "#8aa444", "#a8bc58"))
    may("978800649", "Szary domek z desek nad jeziorem, ul. Pensjonatowa", "a small cottage clad in pale grey level boards under a mossy brown roof, white windows in broad frames; an old spruce stands before it, and a fence of weathered pales runs along the sandy road.",
        [22.9239994, 53.8673270], 14.7, 9.0, colors(ash, moss, WHITE, "#8a857c", chimney="#8a4a3a"), 3.4, b, low=[(3.4, 7.3, -1, .84, .05)], walls="timber", seen="the side of the road and the left end")
    # 6C
    raw, coal, umber = "#a8a49c", "#4a4c50", "#5a3428"
    F, L, R = ((6.3, .2), (15.5, 0)), ((6.35, 6.9), (6.35, .2)), side(15.5, 6.9)
    M = wall(9.2, 0, 6.3)
    b = [slab(6.32, 15.48, .1, 6.9, .3, 4.2, raw)] + saddle(6.3, 15.5, .1, 3.0, 6.9, 4.3, 6.9, 4.1, 3.2, raw, coal, .5, (.35, .35)) + gablet(10.2, 14.1, -1.5, 3.0, 2.9, 4.05, 5.75, raw, coal, over=.5, out=.4) + [slab(10.2, 14.1, -1.5, .2, 0, 3.0, raw)]
    P = ((10.2, -1.5), (14.1, -1.5))
    b += lit(M, [(2.6, 1.35, 2.0, 3.4, 2)], umber) + leaf(P, 1.95, 1.05, .75, 3.2, "#6a3826", umber) + lit(P, [(.75, .6, 1.9, 3.1, 1), (3.15, .6, 1.9, 3.1, 1)], umber) + lit(L, [(2.2, 1.0, 1.9, 3.1, 2), (4.8, 1.0, 1.9, 3.1, 2), (3.4, .9, 4.6, 5.6, 1)], umber) + lit(R, [(3.4, 1.2, 1.9, 3.2, 2)], umber) + stack(9.6, 3.4, 6.5, 7.6, "#3f4246", .8, .6) + [slab(11.0, 13.4, -3.0, -1.5, 0, .45, "#8f8c86"), slab(11.2, 13.2, -2.4, -1.5, .45, .72, "#8f8c86")] + foot((F, L, ((15.54, 0), (15.54, 6.9)), P), .5, "#8a8780")
    b += net((1.8, -11.0), (9.8, -11.4), "#5a4a40", high=1.35, gap=2.7) + net((1.7, 6.0), (1.8, -11.0), "#5a4a40", high=1.35, gap=2.8) + net((-4.4, 8.0), (-4.2, -11.0), "#4d6e50", high=1.35, gap=2.7) + hedge_in(-6.4, -4.8, -9.0, 22.0, 0, 2.5, ("#5f7e34", "#6d8c38", "#547230")) + [slab(3.6 + .5 * k, 8.2 + .3 * k, -12.4 - .22 * k, -11.7 - .2 * k, .1 * k, .1 + .1 * k, ("#c5beb2", "#8a7560", "#6a5a4c")[k]) for k in range(3)] + clump(11.6, -8.0, 1.8, 1.6, "#8a9c48", "#a5a058")
    aug("978800760", "Domek w surowym tynku z gankiem, ul. Pensjonatowa 6C", "a small new house still in bare grey render under graphite tiles: a gabled entrance with a brown door between two narrow windows steps out of the front, two roof ends without eaves; a wire fence on timber posts, a stack of old doors and boards by the gate. The outline on the map is larger than the house.",
        [22.9198482, 53.8654568], 15.5, 12.4, colors(raw, coal, umber, "#8a8780", chimney="#3f4246"), .4, b, cap=[6.6, 15.2, .4, 6.6], low=[(-1, 6.28, 6.8, 13, .05), (6.2, 16, 6.95, 13, .05)], seen="the front and the left end")
    # the bungalow with two garages
    shell, coal, choc = "#dcd9d2", "#3f3f42", "#5a3a30"
    F, L, R = wall(12.5), left(14.9), side(12.5, 14.9)
    b = gabled(12.5, 14.9, (3.65, 3.55), (5.6, 7.1), shell, coal, base=2.7, over=.8, out=.75, verge="#2f2f32") + [q for t0, y0, t1, y1 in ((-.75, 3.21, 5.6, 7.13), (13.2, 3.22, 5.6, 7.13)) for k in range(1, 24) for d in [-.7 + 15.8 * k / 24] for q in (pitch(min(t0, t1), (y0 if t0 < t1 else y1) + .12, max(t0, t1), (y1 if t0 < t1 else y0) + .12, d - .015, d + .015, "#33333a", .055),)]
    b += gate_panel(F, 1.0, 3.9, 2.55, "#6a4436", "#523328") + gate_panel(F, 5.0, 8.7, 2.55, "#6a4436", "#523328") + leaf(F, 9.7, .9, .1, 2.5, choc) + [on(F, 1.2, 1.55, 3.3, 3.55, "#d5c890", out=.08), on(F, 2.4, 2.55, 2.75, 2.95, "#33363a", out=.12), on(F, 9.2, 9.35, 2.75, 2.95, "#33363a", out=.12), on(((12.52, 0), (12.52, 14.9)), .3, 6.4, .1, 3.3, choc, out=.03, pattern="timber")]
    b += lit(R, [(3.4, 2.6, .2, 2.5, 3), (9.4, 1.6, 1.0, 2.4, 2)], "#2f2f32", out=.06) + lit(L, [(5.0, .7, 1.2, 2.5, 1), (6.4, .7, 1.2, 2.5, 1), (11.4, 1.2, 1.2, 2.5, 2)], "#2f2f32") + stack(3.0, 5.0, 5.0, 7.3, "#33363a", 1.0, .7) + dish(3.3, 4.6, 7.8, .28, color="#4a4a4c") + foot((F, L, R), .15, "#6a6a68") + [slab(-.9, 0, 5.0, 14.0, 3.0, 3.1, coal)]
    WALL_, BAR = "#b5b3ae", "#33302f"
    b += [on(((a, -12.6), (z, -12.6)), 0, z - a, -.1, 1.45, WALL_, out=.13, near=-.13) for a, z in ((-5.2, -2.0), (-.6, 1.0), (6.0, 9.2), (17.4, 18.6))] + [on(((a, -12.6), (z, -12.6)), -.04, z - a + .04, 1.45, 1.52, "#d5d3ce", out=.17, near=-.17) for a, z in ((-5.2, -2.0), (-.6, 1.0), (6.0, 9.2), (17.4, 18.6))]
    b += lane((-1.9, -12.6), (-.7, -12.6), "slats", BAR, None, None, 1.4, 1.2) + lane((1.1, -12.6), (5.9, -12.6), "slats", BAR, None, None, 1.4, 2.4) + lane((9.3, -12.6), (10.2, -12.6), "slats", BAR, None, None, 1.4, .9) + lane((10.3, -12.6), (17.3, -12.6), "slats", BAR, None, (WALL_, .35), 1.4, 3.5) + lane((18.7, -12.6), (26.0, -12.6), "slats", BAR, None, (WALL_, .35), 1.4, 3.6) + [q for k in range(8) for q in clump(8.6 + 1.1 * k, -13.6, .9, .7, "#8a9c48", "#a5a860")]
    b += [slab(-.4, 7.4, -16.0, -.1, 0, .05, "#c5bca8")] + tree(-1.4, -15.6, 5.0, 4.2, 11.0, ("#7a9a48", "#8aa854", "#6d8c40"), "#e0ddd4") + tree(16.8, -2.4, 4.0, 2.4, 9.0, ("#7a9a48", "#8aa854", "#6d8c40"), "#e0ddd4")
    aug("978800677", "Jasny dom z dwoma garażami w szczycie, ul. Pensjonatowa", "a pale single-storey house, its wide gable to the road under a dark sheet roof holding two brown garage gates and a door; round the corner the wall is clad in brown boards beside a tall window; a grey rendered wall with level dark slats, birches before it.",
        [22.9182608, 53.8642773], 12.5, 14.9, colors(shell, coal, "#2f2f32", "#6a6a68", door=choc, chimney="#33363a"), 2.8, b, seen="the front between the birches and part of the right side")
    # 7
    snow, gun, stone = "#eeeeec", "#3d444a", "#8f9296"
    F, L, R = ((0, 0), (12.1, 0)), left(7.2), side(12.1, 9.5)
    b = saddle(0, 12.1, 0, 4.8, 9.5, 4.2, 8.3, 4.2, 4.1, snow, gun, .55, (.5, .3)) + solar(1.2, 11.6, 2.55, 4.55, 6.54, 8.25, 10, 2) + solar(1.2, 6.4, 1.65, 2.5, 5.77, 6.5, 5, 1) + [q for t in (7.6, 10.0) for q in skylight(t, 1.35, (0, 4.2), (4.8, 8.3))] + [slab(-.4, 12.3, .32, .36, 4.6, 4.85, "#26292d")]
    b += [on(((5.4, .9), (7.9, .9)), 0, 2.5, .1, 2.8, stone, out=.02, pattern="brick"), on(((5.4, 0), (5.4, .9)), 0, .9, .1, 2.8, stone, out=.02, pattern="brick"), slab(7.9, 8.68, .0, .5, .1, 2.8, stone, pattern="brick"), slab(5.38, 8.7, .0, .9, 2.8, 4.1, snow)] + leaf(((5.4, .9), (7.9, .9)), 1.5, 1.3, .15, 2.6, "#33383e", None, ((.62, .8, .1, .9),)) + gate_panel(F, 8.75, 11.25, 2.75, "#7f8488", "#666b70") + lit(F, [(1.37, 2.2, 1.15, 2.6, 2)], "#d0d2d2", case="#f6f6f4", wide=.25, glass="#8f959a") + [on(F, .3, 2.45, 1.2 + .14 * k, 1.23 + .14 * k, "#6d7378", out=.1) for k in range(10)]
    b += [on(F, 4.3, 5.1, 3.05, 3.55, "#d5d6d4", out=.3), on(F, 3.9, 4.05, 2.1, 2.35, "#33363a", out=.1), on(F, 8.3, 8.45, 2.1, 2.35, "#33363a", out=.1), on(F, 9.9, 10.05, 3.0, 3.2, "#33363a", out=.12)] + [slab(t - .05, t + .05, -.13, -.02, .1, 4.0, "#26292d") for t in (3.2, 12.0)] + lit(R, [(3.0, 1.2, 1.1, 2.5, 2), (4.8, 1.2, 4.9, 6.2, 2)], gun) + lit(L, [(3.0, 1.4, 1.1, 2.5, 2)], gun) + foot((F, L, R), .2, "#8a8c8e") + stack(9.6, 5.6, 7.6, 8.8, gun, .5, .5)
    ROCK, STONES = "#a5a8ab", ("#b9bbbd", "#8f9397", "#cfd0d1", "#7f8488")
    b += [q for p0, p1, g, base in (((-3.6, -7.7), (2.4, -7.6), 3.0, .45), ((2.4, -7.6), (4.0, -7.6), 1.6, .04), ((4.0, -7.6), (11.4, -7.4), 7.4, .04), ((11.4, -7.4), (22.6, -7.0), 3.7, .5)) for q in lane(p0, p1, "slats", "#3a4046", ROCK, (ROCK, base), 1.6, g, wide=.85, stone=STONES, cap="#c5c7c8")] + [slab(14.6, 17.6, 2.0, 4.4, 0, 2.0, "#c9ccce"), sheet(14.4, 17.8, 1.8, 4.6, 2.0, 2.35, "#8f9498", over=.05, thick=.06)]
    aug("1223695610", "Biały dom z panelami na całym dachu, ul. Pensjonatowa 7", "a new white house under graphite tiles, solar panels in stepped rows over nearly the whole front slope: a window with its shutter down in a raised white frame, a recessed entrance of grey stone, a grey garage gate; heavy piers of marbled grey block and level dark slats.",
        [22.9181487, 53.8647292], 12.1, 9.5, colors(snow, gun, gun, "#8a8c8e", chimney=gun), 4.0, b, seen="the front")


DATES.update({
    "440050199": (2006, 2012, "house with an arched window in a gable, unpainted in July 2012"),
    "440049842": (2005, 2011, "cream house with a balcony gable and a garage"),
    "440049751": (2005, 2011, "house of many gables on the corner of Kwarcowa"),
    "440049695": (2004, 2011, "yellow-green house on the corner of Kwarcowa"),
})


def kamienna(street):
    """Kamienna, photographed in July 2012."""
    jul = houses(street("ulica Kamienna", "2012-07"))
    # the house with the arched window
    cement, choc, teak = "#8f8f88", "#55403c", "#6a3a28"
    F, L, R = ((0, .4), (10.6, .4)), ((0, 8.4), (0, .4)), ((10.6, .4), (10.6, 8.4))
    M = ((3.9, 0), (7.65, 0))
    b = saddle(0, 10.6, .4, 4.3, 8.4, 4.4, 7.7, 4.4, 3.6, cement, choc, .6, (.45, .5)) + [slab(3.9, 7.65, -.012, .5, 3.0, 5.0, cement)] + gablet(3.9, 7.65, -.0, 4.3, 3.6, 5.6, 7.15, cement, choc, over=.55, out=.6)
    b += [on(M, .75, 1.95, 2.95, 4.75, teak, out=.03), face(M, [(.75, 4.75), (1.95, 4.75), (1.85, 5.05), (1.35, 5.3), (.85, 5.05)], teak, out=.03), on(M, .85, 1.3, 3.05, 4.75, "#4d575c", out=.05), on(M, 1.4, 1.85, 3.05, 4.75, "#4d575c", out=.05), face(M, [(.85, 4.78), (1.85, 4.78), (1.76, 4.98), (1.35, 5.18), (.94, 4.98)], "#4d575c", out=.05), slab(4.6, 5.9, -.2, 0, 2.8, 2.92, teak)] + pots(4.75, 5.75, -.12, 2.92, 3, "#c4303a")
    b += lit(F, [(1.44, .7, 2.2, 3.2, 1), (8.26, 2.25, 1.4, 3.05, 3)], teak, sill=teak) + pots(1.2, 1.7, .28, 2.2, 2, "#c4303a") + leaf(F, 2.75, .98, .8, 2.9, "#7a4028", teak, ((.4, .6, .4, .85),)) + [slab(2.0, 3.8, -.6, .4, 0, .75, "#9a978f"), slab(1.8, 3.9, -1.0, -.6, 0, .5, "#9a978f"), slab(1.6, 4.0, -1.4, -1.0, 0, .25, "#9a978f")] + solar(7.8, 10.0, 2.2, 3.9, 6.05, 7.45, 2, 1) + stack(2.6, 4.6, 7.0, 8.2, "#5a4a44", .35, .35) + [slab(.02, .12, .27, .38, .1, 4.2, choc), slab(10.5, 10.6, .27, .38, .1, 4.2, choc)]
    b += foot((F, L, R), .6, "#7a7a74") + lit(L, [(2.4, 1.1, 1.6, 2.9, 2), (5.4, 1.1, 1.6, 2.9, 2), (4.1, 1.1, 5.0, 6.1, 2)], teak) + lit(R, [(2.6, 1.2, 1.6, 2.9, 2), (4.0, 1.1, 5.0, 6.1, 2)], teak)
    SAND = "#c9a868"
    at = lambda s: (-.8 + .87 * s, -4.4 - .5 * s)  # noqa: E731
    b += [q for a, z, g in ((0, 3.6, 3.6), (5.0, 24.0, 3.17)) for q in lane(at(a), at(z), "none", SAND, SAND, (SAND, .55), 1.5, g, wide=.5, cap="#d5b87c")] + net((-.9, -4.2), (-3.6, 8.5), "#5a4a40", high=1.4, gap=2.6, base=("#a09c94", .2))
    jul("440050199", "Szary dom z łukowym oknem, ul. Kamienna 23", "a house in unpainted grey render under chocolate metal tiles: over the middle of the front a gable with a tall arched window and a flower box, a wide window with geraniums on one side, a brown door and three steps on the other; a wall and piers of sand-yellow split brick, still without its iron fields. It is shown as in July 2012.",
        [22.9516958, 53.8481812], 10.6, 8.4, colors(cement, choc, teak, "#7a7a74", door="#7a4028", chimney="#5a4a44"), 3.5, b, cap=[.2, 10.4, .6, 8.2], seen="the front")
    # 21
    butter, terra, brown, brick = "#dfd098", "#a5442e", "#5a2c22", "#7a2c26"
    F, L, R = wall(9.6), left(9.7), side(9.6, 9.7)
    b = saddle(0, 9.6, 0, 4.9, 9.7, 5.0, 8.9, 5.0, 4.0, butter, terra, .6, (.65, .6)) + [slab(6.95, 9.6, -.02, .02, 3.8, 4.95, butter)] + gablet(.0, 6.95, -.25, 5.0, 4.4, 5.7, 9.0, butter, terra, over=.75, out=.75) + [pitch(-.75, 4.95, 3.48, 8.88, -1.05, -.98, brown, .28), pitch(3.48, 8.88, 7.7, 4.95, -1.05, -.98, brown, .28), slab(.0, 6.95, -.25, .05, .1, 4.5, butter)]
    U = ((0, -.25), (6.95, -.25))
    b += lit(U, [(3.2, 1.5, 4.85, 7.0, 2)], brown) + [on(U, 3.05, 3.3, 7.45, 7.8, "#2f2c2a", out=.12), slab(1.5, 5.1, -1.2, -.25, 4.4, 4.6, "#cfc4a0")] + basketrail(1.55, 5.05, -1.12, -.25, 4.6, "#5a3028", .95) + lit(U, [(1.68, 1.0, 2.5, 3.95, 2)], brown, sill=brown) + [on(U, 1.2, 2.16, 2.55, 3.9, "#7a6a58", out=.075), on(U, 1.2, 2.16, 3.15, 3.2, brown, out=.09)]
    b += [on(U, 3.3, 6.4, 1.3, 4.1, "#c59a6c", out=.015, pattern="brick"), face(U, [(3.3, 4.1), (6.4, 4.1), (5.9, 4.32), (4.85, 4.42), (3.8, 4.32)], "#c59a6c", out=.015), slab(6.35, 6.85, -.75, -.25, 1.3, 4.2, "#c59a6c", pattern="brick")] + leaf(U, 4.35, 1.7, 1.35, 3.6, "#6a3422", brown, ((.12, .4, .35, .9), (.6, .88, .35, .9))) + [slab(3.0, 6.95, -1.5, -.2, 0, 1.3, "#c98a54")] + [slab(3.0 - .02 * k, 6.95 + .3 * k, -1.5 - .3 * k, -1.2 - .3 * k, 0, 1.3 - .26 * k, "#c98a54") for k in range(1, 5)] + [slab(2.6, 3.0, -1.6, -.3, 0, 1.5, brick)] + pots(2.6, 3.0, -1.2, 1.5, 1, "#a53a5a")
    b += gate_panel(F, 7.0, 9.2, 3.0, "#8a4a2e", "#6e3820") + [on(F, 6.9, 7.0, .2, 3.1, brown, out=.05), on(F, 9.2, 9.3, .2, 3.1, brown, out=.05), on(F, 8.0, 8.2, 3.55, 3.7, "#2f2c2a", out=.12)] + skylight(8.2, 2.2, (0, 5.0), (4.9, 8.9)) + stack(6.4, 5.4, 8.2, 9.6, "#5a3a34", .9, .6) + foot((((0, -.27), (3.0, -.27)), L, R), 1.3, brick) + [slab(t - .05, t + .05, d - .13, d - .02, .1, 5.2, brown) for t, d in ((.05, -.25), (9.5, 0))]
    b += lit(L, [(3.0, 1.2, 2.5, 3.9, 2), (7.0, 1.2, 2.5, 3.9, 2), (4.9, 1.2, 5.8, 7.0, 2)], brown) + lit(R, [(4.0, 1.2, 1.6, 2.9, 2), (4.9, 1.2, 5.8, 7.0, 2)], brown)
    # the open wood store, the drive and the garden
    POST = "#9a3a26"
    b += [pitch(13.0, 2.7, 18.6, 2.95, -8.6, -3.6, "#8a4a3a", .12), slab(13.6, 18.2, -7.8, -4.6, 0, .15, "#a5a298"), slab(13.9, 14.5, -7.6, -4.8, .15, 2.3, "#b08a5c"), slab(14.5, 18.0, -5.6, -4.8, .15, 2.4, "#b08a5c")] + [slab(t, t + .14, d, d + .14, .15, 2.75, POST) for t in (13.6, 15.8, 18.0) for d in (-7.9, -4.7)] + [on(((13.88, -4.8), (13.88, -7.6)), .1 + .3 * k, .3 + .3 * k, .22 + .3 * j, .42 + .3 * j, ("#d5b078", "#b58a54", "#c49a64")[(k + 2 * j) % 3], out=.03) for k in range(9) for j in range(7)] + [on(((14.5, -5.62), (18.0, -5.62)), .08 + .31 * k, .28 + .31 * k, .22 + .3 * j, .42 + .3 * j, ("#d5b078", "#b58a54", "#c49a64")[(k + 2 * j) % 3], out=.03) for k in range(11) for j in range(7)] + [on(((13.6, -7.86), (18.2, -7.86)), 2.4, 4.6, v, v + .12, POST, out=.03) for v in (.9, 1.7)]
    b += [slab(3.4, 12.0, -12.5, -1.9, 0, .05, "#8f8c88"), slab(3.1, 3.4, -12.5, -2.0, 0, .06, "#d5b56a"), slab(12.0, 12.3, -12.5, -2.0, 0, .06, "#d5b56a")] + [q for k in range(9) for q in cypress(-3.6, -12.0 + 1.7 * k, .9, 1.4 + .1 * (k % 3), ("#5f8038", "#6d8c42", "#527030"))] + lane((-4.6, 6.0), (-4.5, -13.0), "pales", "#7a3a2c", None, None, 1.4, 2.7) + cypress(-1.0, -6.6, .8, 2.2, ("#8a9c3c", "#a0ac48", "#7a9038")) + clump(.4, -5.6, 2.0, 1.4, "#6d8c68", "#5f7e5a") + clump(-.6, -9.6, 1.9, 1.5, "#8aa03c", "#7a9438") + clump(13.4, -10.2, 2.2, 1.7, "#9aac40", "#8aa03c") + clump(15.8, -11.4, 1.5, 1.8, "#7a9a48", "#6d8c3c") + net((14.8, -13.0), (22.0, -12.0), "#3f7a5a", high=1.3, gap=2.6)
    jul("440049842", "Kremowy dom z szopą pełną drewna, ul. Kamienna 21", "a butter-coloured house under red tiles: a wide gable with a bellied balcony over a double door set in ochre brick, amber steps, a brown garage gate under the rest of the roof; by the drive stands an open store on red posts, stacked to the top with split wood, and a double yellow line runs through the paving.",
        [22.9494491, 53.8518602], 9.6, 9.7, colors(butter, terra, brown, brick, door="#6a3422", chimney="#5a3a34"), 4.0, b, cap=[.2, 9.4, .2, 9.5], seen="the front")
    # 19, on the corner of Kwarcowa
    ivory, chili, umber, ochre = "#dfd8c4", "#a54634", "#6a342a", "#c9ae74"
    F, L, R = ((3.4, 0), (14.6, 0)), ((0, 7.7), (0, .7)), ((14.6, 0), (14.6, 8.2))
    b = [slab(3.42, 14.58, .02, 8.1, 3.0, 4.1, ivory), slab(.12, 3.42, .72, 7.6, 2.4, 3.2, ivory)] + villa(3.4, 14.6, 0, 8.2, 4.15, 8.0, chili, over=.75) + saddle(.1, 4.6, .7, 4.0, 7.7, 3.4, 5.9, 3.3, 2.4, ivory, chili, .55, (.5, 0)) + gablet(6.6, 10.4, -.3, 4.4, 3.9, 6.6, 8.3, ivory, chili, over=.7, out=.8) + flank(R, 2.2, 6.2, 4.4, 4.0, 6.2, 7.6, ivory, chili, over=.7, out=.9)
    U = ((6.6, -.3), (10.4, -.3))
    b += lit(U, [(1.7, 1.35, 4.25, 6.2, 2)], WHITE, case=ochre, wide=.1) + [on(U, 1.5, 1.9, 7.1, 7.45, "#c9c5b8", out=.1), slab(6.0, 10.6, -1.7, -.1, 3.75, 4.0, "#c9b48c")] + basketrail(6.05, 10.55, -1.6, -.1, 4.0, "#6a3428", .95) + [slab(t - .17, t + .17, -1.55, -1.2, .3, 3.75, "#d9c08c") for t in (6.6, 9.9)]
    arch_ = [(.35 + 2.6 * k / 8, 3.15 + .42 * sin(pi * k / 8)) for k in range(9)]
    b += [face(((6.6, -1.35), (9.9, -1.35)), ring([p, q, (q[0], 3.8), (p[0], 3.8)]), "#d9c9a4", out=.12, near=-.12) for p, q in zip(arch_, arch_[1:])] + leaf(F, 4.6, 1.0, .35, 2.75, "#5a2c24", umber) + [on(F, 5.2, 6.4, .3, 3.7, "#8a4a3a", out=.02, pattern="brick")] + lit(F, [(.9, 1.0, 1.3, 2.8, 2), (2.0, .75, 1.3, 2.8, 1), (7.85, .85, 1.35, 2.8, 1), (9.45, .9, 1.35, 2.8, 1)], WHITE, case=ochre, wide=.12)
    b += [q for ln, z, n in ((((14.6, 3.0), (15.6, 4.1)), .85, 2), (((15.6, 4.1), (15.6, 5.6)), 1.0, 2), (((15.6, 5.6), (14.6, 6.7)), .85, 2)) for q in lit(ln, [(.75, z, .95, 2.65, n)], WHITE, case=ochre, wide=.1)] + lit(((14.62, 0), (14.62, 8.2)), [(3.9, 1.1, 4.2, 5.75, 2)], WHITE, case=ochre, wide=.1) + [slab(14.6, 16.0, 2.0, 6.6, 3.75, 3.95, "#c9b48c")] + grid(((15.95, 2.05), (15.95, 6.55)), 0, 4.5, 3.95, .95, "iron", "#6a3428") + [q for d in (2.05, 6.5) for q in grid(((14.7, d), (15.95, d)) if d < 3 else ((15.95, d), (14.7, d)), 0, 1.25, 3.95, .95, "iron", "#6a3428")]
    b += [on(F, 11.05, 11.95, 2.9, 3.5, "#e4e2da", out=.35), on(F, 8.6, 9.4, 3.05, 3.25, "#6a4a34", out=.05)] + skylight(11.8, 1.8, (0, 4.15), (4.1, 8.0)) + stack(9.8, 3.2, 7.2, 9.7, chili, .7, pattern="brick") + dish(10.6, 2.8, 9.4, .4) + gate_panel(((0, .7), (3.4, .7)), .3, 2.6, 2.3, "#6a3428", "#523020") + foot((F, L, R), .35, "#8a5a4a") + [slab(5.6, 11.0, -1.9, 0, 0, .3, "#a59a94")] + pots(6.0, 6.4, -1.7, .3, 1, "#c4502c") + [slab(14.6, 18.6, 1.2, 7.2, 0, .55, "#b57a5a"), slab(14.6, 19.0, .8, 7.6, 0, .38, "#a56a4c"), slab(14.6, 19.4, .4, 8.0, 0, .2, "#b57a5a")]
    b += lane((5.6, -4.65), (18.6, -3.95), "pales", "#7a4430", None, ("#b5b2aa", .3), 1.4, 2.8) + lane((18.6, -3.95), (27.0, 12.0), "pales", "#7a4430", None, ("#b5b2aa", .3), 1.4, 2.8) + [slab(-3.0, 5.4, -7.0, .6, 0, .05, "#a57a70")] + [slab(t, t + .16, d, d + .16, 0, 2.3, "#8a6a4a") for t, d in ((21.0, 1.0), (22.4, 4.2))] + clump(19.6, 8.6, 1.8, 1.0, "#6d8c3c", "#8a9c50")
    jul("440049751", "Dom o wielu szczytach na rogu Kwarcowej, ul. Kamienna 19", "an ivory house under red tiles standing on the corner: one gabled dormer with a bellied balcony over an arched porch towards the lane, another with a balcony towards the garden, all windows edged in ochre, terrace steps the colour of terracotta, a big dish on the chimney; brown pales on a low wall.",
        [22.9491849, 53.8520089], 15.6, 9.7, colors(ivory, chili, WHITE, "#8a5a4a", door="#5a2c24", chimney=chili), 3.1, b, cap=[3.6, 14.4, .2, 7.9], low=[(-1, 3.38, -1, 8, 2.5), (14.62, 16, 2, 8, 3.0)], seen="the front towards Kwarcowa and the side towards Kamienna")
    # 17 Kwarcowa
    lemon, forest, teak = "#dcd28a", "#3f6a50", "#7a3a2a"
    F, L, G = ((1.0, 0), (10.2, 0)), ((1.0, 9.2), (1.0, 0)), ((10.2, 1.2), (13.8, 1.2))
    b = [slab(1.02, 10.18, .02, 9.18, 3.3, 4.2, lemon), slab(10.1, 13.78, 1.22, 8.0, 2.6, 3.0, lemon), prism([(1.05, 5.1), (0, 5.8), (0, 7.5), (1.05, 8.3)], 0, 4.1, lemon)] + jerkin(1.0, 10.2, 0, 4.6, 9.2, 4.7, 8.2, 4.7, 3.5, lemon, forest, over=.7, ends=(-.9, .7), cut=(0, 1.6), run=1.2) + saddle(10.2, 13.8, 1.2, 4.6, 8.0, 3.2, 4.4, 3.2, 2.6, lemon, forest, .5, (0, .5))
    # the open end under the roof: the wall stands back behind a balcony
    V = ((2.2, 9.2), (2.2, 0))
    b += [pitch(.1, 7.3, 2.2, 8.25, 2.6, 6.6, forest, .13), sheet(.0, 2.0, -.7, 4.6, 4.2, 8.2, forest, over=0), sheet(.0, 2.0, 4.6, 9.9, 8.2, 4.1, forest, over=0), slab(-.35, 2.2, -.05, 9.2, 4.15, 4.35, "#6a5a4c")] + leaf(V, 3.6, .95, 4.4, 6.3, WHITE, None, ((.12, .88, .1, .93),)) + lit(V, [(5.4, 1.0, 4.9, 6.2, 1), (6.4, .7, 4.9, 6.2, 1)], WHITE) + dish(4.6, .25, 5.9, .42, line=V) + grid(((-.3, 9.0), (-.3, .1)), 0, 8.9, 4.35, .95, "iron", "#3f5a48") + grid(((-.3, .05), (1.4, .05)), 0, 1.7, 4.35, .95, "iron", "#3f5a48")
    b += gablet(4.7, 7.5, 1.2, 5.0, 4.6, 6.0, 7.5, lemon, forest, over=.5, out=.6) + [face(((4.7, 1.2), (7.5, 1.2)), [(.6, 5.3), (2.2, 5.3), (1.4, 6.55)], WHITE, out=.03), face(((4.7, 1.2), (7.5, 1.2)), [(.78, 5.38), (2.02, 5.38), (1.4, 6.35)], "#4d575c", out=.05), on(((4.7, 1.2), (7.5, 1.2)), 1.36, 1.44, 5.38, 6.4, WHITE, out=.07)]
    b += lit(F, [(1.83, 1.3, 1.75, 3.35, 2), (4.35, .5, 2.55, 3.35, 1)], WHITE, sill="#8a857a") + leaf(F, 5.66, .95, .95, 3.2, "#e9e8e2", None, ((.3, .7, .35, .85),)) + [sheet(4.6, 8.4, -1.5, .1, 3.45, 4.3, forest, over=.05), *(face(((t, -1.4), (t, 0)), ring([(0, 3.3), (.12, 3.3), (1.4, 2.35), (1.4, 2.2)]), teak, out=.06, near=-.06) for t in (4.8, 8.2)), slab(4.7, 8.3, -1.5, 0, 0, .92, "#9a8f86")] + grid(((4.75, -1.45), (7.0, -1.45)), 0, 2.2, .92, .95, "iron", "#5a4a40") + flight(10.6, 8.3, 0, .9, -1.5, -.3, "#a5786a", 5, "#5a4a40")
    b += lit(L, [(7.4, 1.0, 1.85, 3.3, 1), (6.4, .7, 1.85, 3.3, 1)], WHITE) + lit(((0, 7.5), (0, 5.8)), [(.85, 1.1, 1.5, 3.3, 2)], WHITE) + gate_panel(G, .5, 3.0, 2.3, "#e4e1d4", "#c5c2b5") + stack(6.4, 5.4, 7.4, 10.0, "#c9a24e", 1.1, .8, pattern="brick") + stack(3.6, 5.0, 7.8, 9.0, "#c9a24e", .7, .6, pattern="brick") + foot((F, L, G), .5, "#8a857a") + [slab(.95, 1.07, -.14, -.02, .1, 4.3, "#4a3a34"), slab(-4.6, 1.0, -.6, 8.0, 0, .12, "#b5a698"), on(F, 7.6, 8.1, 2.5, 2.7, "#6a4a34", out=.04)]
    b += lane((-8.0, -5.6), (-.6, -5.4), "pales", "#7a4030", None, ("#b5b2aa", .25), 1.45, 2.7) + lane((-14.0, 9.0), (-8.0, -5.6), "pales", "#7a4030", None, ("#b5b2aa", .25), 1.45, 2.7) + cypress(3.9, -1.2, .9, 2.4, ("#5f8038", "#6d8c42", "#527030")) + clump(4.6, -2.4, 1.9, 1.3, "#c5c8b0", "#8a9c68") + clump(2.6, -1.8, 1.5, 1.0, "#6d8c60", "#8a9c50") + clump(-2.6, -1.8, 2.2, .9, "#7a9a48", "#8aa84c") + [slab(t, t + .16, d, d + .16, 0, 2.5, "#7a5a3c") for t, d in ((-9.6, 1.0), (-6.0, -1.6), (-9.0, 1.4), (-5.4, -1.2))] + [on(((-9.4, 1.2), (-5.8, -1.4)), 0, 4.4, 2.4, 2.58, "#7a5a3c", out=.1, near=-.1)] + [slab(10.4, 13.6, -6.0, 1.0, 0, .05, "#b5aca0")]
    jul("440049695", "Żółty dom pod zieloną dachówką, ul. Kwarcowa 17", "a lemon-yellow house under dark green tiles on the corner of the lane: towards the garden the whole end is open beneath the roof, with a balcony of dark iron from slope to slope, a small gable with a triangular window over the front, a white door under a green canopy on slanting brown struts, two tall chimneys of yellow brick; brown pales on a low wall.",
        [22.9489353, 53.8520753], 13.8, 9.2, colors(lemon, forest, WHITE, "#8a857a", door="#e9e8e2", chimney="#c9a24e"), 3.3, b, cap=[1.2, 10.0, .2, 9.0], low=[(10.22, 15, -1, 10, 2.7), (-1, .98, 5, 9, 3.2)], seen="the front towards Kwarcowa and the end towards Kamienna")


# Walls away from the front that a street still shows from afar and no picture does: guessed windows, at the heights of those that were seen,
# as (wall, places along it, sills and heads). Every entry says that what is not named as seen is a guess.
BACKS = {
    "439610168": [(((9.6, 0), (9.5, 11.1)), (3.0, 7.0), ((3.2, 4.6), (5.95, 7.35))), (((9.5, 11.1), (3.2, 10.9)), (1.6, 4.6), ((3.2, 4.6), (5.95, 7.35)))],
    "440050085": [(((9.15, 0), (9.2, 11.5)), (3.0, 7.5), ((2.3, 3.6),)), (((9.2, 11.5), (4.3, 11.5)), (2.4,), ((2.3, 3.6), (5.05, 6.1)))],
    "819215144": [(((10.2, 8.1), (0, 8.1)), (2.6, 7.2), ((1.7, 3.1),))],
    "819215143": [(((11.9, 17.6), (1.4, 17.6)), (3.0, 7.5), ((1.2, 2.7),)), (((1.4, 17.6), (1.4, 10.4)), (3.5,), ((1.2, 2.7),))],
    "440049559": [(((14.5, 9.1), (7.2, 9.1)), (2.0, 5.2), ((1.4, 2.8),)), (((7.2, 11.5), (0, 11.4)), (2.0, 5.2), ((1.3, 2.6),))],
    "440050155": [(((9.6, 10.5), (0, 10.5)), (2.4, 6.8), ((1.3, 2.7),))],
    "440236361": [(((12.0, 9.2), (0, 9.2)), (2.5, 6.0, 9.6), ((1.05, 2.45),))],
    "1106005784": [(((9.8, 9.0), (.9, 9.0)), (2.2, 6.5), ((1.75, 3.05),))],
    "1106005777": [(((10.6, 9.4), (1.5, 9.4)), (2.2, 6.6), ((1.95, 3.3),))],
    "440236499": [(((14.0, 9.0), (4.0, 9.0)), (2.5, 7.0), ((1.2, 2.65),))],
    "440236466": [(((9.2, 8.5), (0, 8.5)), (2.5, 6.6), ((2.45, 3.74), (5.17, 6.48)))],
    "440236376": [(((6.05, 11.32), (-.95, 11.32)), (2.0, 5.0), ((1.9, 3.2), (4.65, 5.85)))],
    "440236275": [(((8.9, 9.4), (0, 9.4)), (2.0, 6.6), ((4.6, 6.0),))],
    "440236240": [(((7.6, 8.0), (1.5, 8.0)), (2.0, 4.4), ((1.0, 2.15),)), (((7.55, 2.5), (7.6, 8.0)), (1.6, 3.9), ((1.0, 2.15),))],
    "440522114": [(((9.1, 10.6), (.1, 10.6)), (2.4, 6.4), ((1.2, 2.3), (3.9, 5.2), (6.35, 7.6)))],
    "440050198": [(((13.2, 12.2), (6.8, 12.2)), (1.8, 4.6), ((2.35, 3.7),))],
    "1085184701": [(((19.8, 22.4), (12.0, 20.6)), (2.2, 5.6), ((.95, 2.6),)), (((10.9, 25.6), (0, 23.2)), (3.0, 7.5), ((1.2, 2.5),))],
    "440049770": [(((18.4, 15.9), (7.6, 15.9)), (3.0, 7.5), ((1.4, 2.9),)), (((18.5, 5.4), (18.4, 15.9)), (3.0, 7.0), ((1.4, 2.9),))],
    "440049839": [(((9.9, 10.1), (0, 10.1)), (2.6, 7.0), ((1.4, 2.8),))],
    "440049541": [(((9.0, 12.6), (.6, 12.6)), (2.2, 6.0), ((1.45, 2.8),))],
    "440049879": [(((16.6, 17.1), (0, 17.1)), (3.0, 8.0, 13.0), ((1.4, 2.8),))],
    "1106005670": [(((13.8, 17.8), (0, 17.7)), (3.4, 7.0, 11.0), ((1.6, 2.9),))],
    "1106005686": [(((18.6, 21.1), (7.8, 21.1)), (3.0, 7.5), ((1.0, 2.4),)), (((7.8, 11.4), (0, 11.4)), (3.5,), ((1.0, 2.4),))],
    "440236310": [(((12.5, 10.0), (5.0, 10.0)), (2.0, 5.4), ((1.55, 2.85),))],
    "440236355": [(((17.3, 11.6), (6.6, 11.6)), (2.6, 7.4), ((1.3, 2.7),))],
    "440236426": [(((1.7, 13.0), (1.7, 9.2)), (1.9,), ((1.1, 2.4),)), (((6.0, 13.1), (1.7, 13.0)), (2.1,), ((1.1, 2.4),))],
    "440236410": [(((3.6, 7.0), (3.6, .7)), (3.2,), ((1.4, 2.8),)), (((0, 7.0), (3.6, 7.0)), (1.8,), ((1.4, 2.8),)), (((15.6, 12.3), (6.7, 12.0)), (2.4, 6.4), ((1.4, 2.8),))],
    "440237547": [(((6.6, 9.9), (0, 9.9)), (1.8, 4.8), ((2.95, 4.2),))],
    "440236388": [(((10.5, 12.6), (3.2, 12.6)), (2.0, 5.3), ((1.6, 2.85), (4.4, 5.55)))],
    "440237492": [(((7.4, 9.0), (0, 9.2)), (1.9, 5.3), ((2.2, 3.5),))],
    "1085382102": [(((10.5, 18.6), (0, 18.6)), (3.0, 7.5), ((1.1, 2.4),))],
    "439564923": [(((9.6, 10.5), (0, 10.5)), (2.8, 6.8), ((2.6, 3.9), (5.4, 6.7)))],
    "439564815": [(((15.1, 10.9), (5.0, 10.9)), (2.6, 7.2), ((2.0, 3.5),))],
    "440236462": [(((11.7, 10.0), (0, 10.0)), (2.5, 6.0, 9.4), ((2.75, 4.05),))],
    "440049618": [(((10.9, 12.1), (7.1, 12.1)), (1.9,), ((2.7, 4.1),)), (((5.0, 13.5), (0, 13.5)), (2.5,), ((2.6, 3.9),))],
    "978800760": [(((15.48, 6.9), (6.32, 6.9)), (2.4, 6.6), ((1.9, 3.2),))],
    "440049842": [(((9.6, 9.7), (0, 9.7)), (2.6, 7.0), ((2.5, 3.85),))],
    "440049751": [(((10.9, 9.7), (7.0, 9.6)), (1.9,), ((1.3, 2.7),)), (((14.6, 8.2), (10.9, 8.1)), (1.9,), ((1.3, 2.7),)), (((7.0, 9.3), (3.3, 9.3)), (1.9,), ((1.3, 2.7),)), (((0, 7.7), (.1, .7)), (3.5,), ((1.1, 2.2),))],
    "440049695": [(((10.2, 9.2), (1.0, 9.2)), (2.4, 6.6), ((1.85, 3.2),))],
}
LAWN = "#8f9a68"                                                              # where a mapped outline covers open ground


def finish(e):
    """The guessed openings of the walls no picture shows, and grass on the parts of an outline where nothing stands."""
    way, p = e["target"].rsplit("-", 1)[1], e["params"]
    for line, places, heights in BACKS.get(way, ()):
        p["blocks"] = p["blocks"] + [q for lo, hi in heights for q in lit(line, [(s, 1.2, lo, hi, 2) for s in places], p["colors"]["frame"])]
    if way in ("440050228", "978800760", "439564770", "440236499"):
        for a in p["annexes"]:
            if a["height_m"] < .2:
                a.update(color=LAWN, top=LAWN)
                if way == "440050228":                                        # on a slope: a slab of grass would stand out of it as a platform
                    a["height_m"] = 0
