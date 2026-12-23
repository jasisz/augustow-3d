"""Buildings that took their look from the generic recipe, read off Street View (round twenty-eight).
Every building was looked at and carries its own colours, openings, roof, yard and fence, on each side that a street shows. The plans from the
map, the eaves, ridges and slopes from the GUGiK surface model; places along the walls were read off the panoramas, with the camera fitted to
the mapped corners. Walls that were not seen are guessed and say so."""
from math import cos, pi, sin

from market import dates as _dates
from schematy8 import WHITE, slab
from schematy11 import on
from schematy12 import colors, sheet, unlined, wedge
from schematy13 import face
from schematy15 import MONTHS, body, flight, pitch, rubble, streets
from schematy16 import dish, lane, pots, side, spruce
from schematy17 import clump, tree
from schematy18 import grid, left, saddle
from schematy19 import flank, gablet, steps
from schematy20 import basketrail, clipend, cypress, hipblocks, seams, settle, villa
from schematy21 import net
from schematy23 import clear, gabled, joints
from schematy24 import blockwork, grained, leaf, lit, ring, trellis, wall
from schematy25 import foot, houses
from schematy26 import bows, crossrail, gate_panel, prism, skylight, stack, tent
from schematy27 import arched, cap, finish, gate, logs, lying, planks, posts, quoins, rear, rounds

for _k, _v in (("2019-06", "June 2019"), ("2012-07", "July 2012"), ("2013-05", "May 2013"), ("2023-10", "October 2023")):
    MONTHS.setdefault(_k, _v)
DATES = {
}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def entries(h):
    out = []
    street = streets(out, DATES)
    rajgrodzka(street)
    skrajna(street)
    ziemianska(street)
    orla(street)
    milkowa(street)
    targowa(street)
    sasankowa(street)
    wypusty(street)
    lakowa(street)
    ludowa(street)
    podworza(street)
    sklepy(street)
    kalmusowa(street)
    lasanek(street)
    masztowa(street)
    zywiczna(street)
    weterynaryjna(street)
    for e in unlined(out):
        finish(e, BACKS, PROUD)
        e["params"]["blocks"] = settle(clear(e["params"]["blocks"], e["params"]["colors"]))
    return out


def panes(line, spec, frame, glass="#7f95a8", rows=2):
    """Works windows: small panes in several rows between thin bars, given as (along the wall, width, sill, head, lights across)."""
    return lit(line, spec, frame, glass=glass) + [on(line, s - w / 2, s + w / 2, y0 + (y1 - y0) * k / rows - .025, y0 + (y1 - y0) * k / rows + .025, frame, out=.085) for s, w, y0, y1, _n in spec for k in range(1, rows)]


def shutter(line, s, w, y1, color, groove, *, box=None, y0=.05, n=9):
    """A roller gate: a ribbed curtain and, with `box`, the case it winds into above the opening."""
    b = [on(line, s - w / 2, s + w / 2, y0, y1, color, out=.05)] + joints(line, s - w / 2 + .03, s + w / 2 - .03, [y0 + (y1 - y0) * k / (n + 1) for k in range(1, n + 1)], groove, out=.064)
    return b + ([on(line, s - w / 2 - .4, s + w / 2 + .4, y1, y1 + .55, box, out=.42)] if box else [])


def palisade(p0, p1):
    """The high fence of dark level boards along the boatyard."""
    return lane(p0, p1, "slats", "#33373a", None, ("#77736d", .12), 1.75, 3.0)


DATES.update({
    "978800731": (1994, 2006, "office of the boatyard, its gable to the road"),
    "466546111": (1975, 1995, "works hall with blue gates and paned windows"),
    "466546120": (1975, 1995, "twin works hall with a tall sheet-metal block over its left half"),
    "466546119": (1975, 1995, "works hall with its gable to the road"),
    "466546110": (1975, 1995, "works hall with its gable to the road"),
    "1223695465": (2010, 2020, "blue sheet-metal hall with a ribbon of windows"),
})


def rajgrodzka(street):
    """The works halls on the south side of Rajgrodzka beyond the town. The five farm buildings at the far end have no pictures."""
    sep = houses(street("ulica Rajgrodzka", "2024-08"))
    white, steel, blue, navy, dark = "#dfe1e1", "#868f96", "#2c52a6", "#234387", "#3f464b"
    # the office
    haze, grey, band, brown, tan = "#a7b8c9", "#a9aab1", "#4a78ad", "#6f5b4e", "#a08a6c"
    F, L, R = wall(14.8, 0, .6), left(34.2), side(15.43, 34.2)
    b = gabled(15.4, 34.2, (8.55, 8.55), (7.7, 11.7), haze, brown, base=8.2, t0=.6, over=.55, out=.5, back=.5, verge=band)
    b += [on(R, 0, 34.2, 3.95, 8.5, grey, out=.012), on(F, 0, 14.8, 3.6, 3.95, band, out=.05), on(R, 0, 34.2, 3.6, 3.95, band, out=.05), on(L, 0, 23.3, 3.6, 3.95, band, out=.05), on(R, 0, 34.2, 8.1, 8.4, band, out=.05)] + foot((F, R, L), .45, "#7d8794", .018)
    b += lit(F, [(3.1, 1.05, 1.25, 2.75, 1), (5.9, 1.05, 1.25, 2.75, 1), (8.55, .95, 1.25, 2.75, 1), (12.45, 3.2, 1.3, 2.75, 4), (5.4, 1.1, 8.7, 10.3, 2), (8.85, 1.1, 8.7, 10.3, 2)], WHITE)
    b += lit(R, [(2.1, 3.3, 1.3, 2.7, 4)] + [(s, 1.0, 1.25, 2.75, 1) for s in (7.35, 10.8, 12.5, 17.0, 19.4, 23.7, 27.7, 31.6)] + [(s, 1.05, 4.95, 6.55, 1) for s in (2.0, 8.0, 9.65, 13.2, 14.75, 18.2, 20.4, 23.7, 25.7, 27.7, 30.5, 32.9)], WHITE)
    b += leaf(R, 5.6, 1.15, .3, 2.6, band, WHITE, ((.15, .85, .45, .92),)) + [slab(15.4, 16.6, 4.7, 6.5, 0, .28, "#a5a29c"), wedge(15.42, 16.6, 4.7, 6.5, 2.8, 3.3, 2.95, "#5f7f86", axis="t")]
    b += [q for d, s in ((2.2, .9), (9.5, 1.2), (13.6, .9), (18.5, 1.3), (23.5, 1.2), (28.5, .8)) for q in stack(7.7, d, 11.0, 12.75, tan, s, .9, pattern="brick")] + [lying(11.3, 9.68, 12.3, 9.14, d, d + .75, "#4f565c", lift=.17) for d in (4.2, 7.6, 11.4, 15.8, 20.8, 25.6, 30.4)]
    b += [slab(15.42, 15.54, d, d + .12, .1, 8.5, dark) for d in (12.2, 23.0)] + spruce(-1.6, -3.4, 3.8, 7.6, "#3d5a48") + palisade((-6.5, -14.4), (37.3, -8.9))
    sep("978800731", "Biurowiec stoczni jachtowej, ul. Rajgrodzka 193", "a long two-storey office with its gable to the road: pale blue below and at the end, grey above, a blue band between the storeys, a brown roof with a row of tan chimneys; a dark spruce at the corner and the high fence of dark boards along the road. The lettering is left out.",
        [22.9157036, 53.8623798], 15.4, 34.2, colors(haze, brown, WHITE, "#7d8794", side=haze), 8.2, b, cap=[1.0, 15.0, .4, 33.8], seen="the gable and the long side towards the yard")
    # the hall with the paned windows
    F, R = wall(42.3), side(42.3, 27.3)
    b = saddle(0, 42.3, 0, 14.8, 27.3, 8.75, 10.25, 8.6, 8.3, white, steel, .2, (.1, .1)) + [slab(-.1, 42.4, -.24, -.06, 8.62, 8.9, dark)] + joints(F, .05, 34.6, (5.05,), "#c3c7c9") + [on(F, 34.75, 42.2, .02, 8.55, "#d5d2c9", out=.012)]
    b += panes(F, [(2.72, 3.5, 3.2, 4.85, 5), (12.98, 3.4, 3.2, 4.85, 5), (17.96, 3.35, 3.2, 4.85, 5), (22.94, 3.2, 3.2, 4.85, 5), (27.8, 3.1, 3.2, 4.85, 5), (32.5, 3.2, 3.2, 4.85, 5)], WHITE, "#8fa9c4", 2) + panes(F, [(37.2, 2.6, 4.75, 6.35, 4), (41.0, 1.7, 4.75, 6.35, 3)], WHITE, "#7d8a92", 2)
    b += shutter(F, 7.83, 4.3, 4.6, blue, navy) + shutter(F, 37.3, 3.5, 4.4, blue, navy) + [slab(t, t + .16, -.18, -.02, .1, 8.6, dark) for t in (15.2, 25.4, 34.6)] + foot((F, R), .35, "#a9acad")
    sep("466546111", "Hala stoczni z niebieskimi bramami, ul. Rajgrodzka 193", "a wide white hall with a nearly flat front: six wide windows of small panes in one row, two blue roller gates, a slightly yellower part on the right with windows higher up. The signs are left out.",
        [22.9150683, 53.8625489], 42.3, 27.3, colors(white, steel, WHITE, "#a9acad"), 8.3, b, cap=[.2, 42.1, .3, 27.0])
    # the twin hall
    F, L, R = wall(29.2), left(48.6), side(29.2, 48.6)
    b = gabled(14.4, 14, (5.5, 5.5), (7.0, 7.85), white, steel, base=5.1, over=.25, out=.25, back=.0, verge=dark) + gabled(29.2, 48.6, (5.5, 5.4), (21.7, 8.1), white, steel, base=5.1, t0=14.4, over=.25, out=.25, verge=dark) + gabled(14.4, 48.6, (5.5, 5.5), (7.0, 7.85), white, steel, base=5.1, front=31.2, over=.25, out=.0, verge=dark)
    b += [wedge(0, 14.4, 14, 31.2, 5.1, 12.7, 14.45, "#b9c0c4", axis="t", pattern="timber_upright"), sheet(0, 14.4, 14, 31.2, 12.7, 14.45, steel, axis="t", over=.3)]
    b += shutter(F, 6.94, 6.3, 4.75, blue, navy, box=navy) + shutter(F, 21.65, 6.4, 4.75, blue, navy, box=navy) + [on(F, 18.5, 24.8, .05, 1.1, "#39424c", out=.07)]
    b += lit(F, [(4.44, .72, 5.75, 6.45, 1), (9.43, .72, 5.75, 6.45, 1), (19.7, .72, 5.8, 6.5, 1), (23.6, .72, 5.8, 6.5, 1)], "#8a9096", glass="#3f464b") + lit(F, [(13.2, .72, 3.95, 4.6, 1), (15.35, .72, 3.95, 4.6, 1)], "#6a5a48", glass="#2f3436") + leaf(F, 1.7, .95, .05, 2.0, "#33383c", WHITE)
    b += [slab(14.5, 14.64, -.16, -.02, .1, 5.3, "#2f86bf"), slab(-.16, -.02, .3, .44, .1, 5.2, dark), slab(29.22, 29.36, .3, .44, .1, 5.2, "#2c52a6")] + foot((F, L, R), .3, "#a9acad")
    b += [slab(t, t + 1.0, -1.7, -.7, 0, 1.15, c) for t, c in ((14.9, "#c9ccc8"), (16.3, "#5f7fae"), (25.2, "#b9bcbc"), (26.4, "#d5d5d0"), (27.6, "#a9adb0"), (11.4, "#b5b9b9"))]
    sep("466546120", "Podwójna hala stoczni z wysokim blokiem, ul. Rajgrodzka 193", "two gables side by side, each with a broad blue roller gate under its case and two little dark windows; behind the left one a tall block of grey sheet rises under a slanting roof; sacks and bins by the wall.",
        [22.9145117, 53.8627950], 29.2, 48.6, colors(white, steel, WHITE, "#a9acad"), 5.1, b, cap=[.3, 28.9, .3, 48.3])
    # the paint shop
    F, L, R = wall(16.6), left(48.8), side(16.6, 48.8)
    b = gabled(16.6, 48.8, (5.8, 5.9), (8.3, 7.95), white, steel, base=5.4, over=.25, out=.25, verge=dark) + shutter(F, 8.38, 4.45, 4.6, blue, navy, n=12) + [on(F, 6.05, 6.14, .05, 4.7, dark, out=.07), on(F, 10.62, 10.71, .05, 4.7, dark, out=.07), on(F, 7.95, 8.95, .05, 2.2, "#8f959a", out=.08), on(F, 8.06, 8.84, .1, 2.1, "#2c3134", out=.095)]
    b += lit(F, [(5.69, .5, 6.4, 7.0, 1), (10.77, .5, 6.4, 7.0, 1)], "#8a9096", glass="#3f464b") + [on(F, 13.45, 14.2, .25, 1.4, "#b5332f", out=.24), on(F, 13.68, 14.0, 4.9, 5.35, "#b5332f", out=.03), on(F, 11.05, 11.4, 1.5, 1.75, "#2c5ab0", out=.03), slab(16.5, 16.62, -.16, -.03, .1, 5.7, "#2c52a6"), slab(8.2, 8.32, -.3, -.2, 7.0, 8.3, "#4a6a9a")] + foot((F, L, R), .3, "#a9acad")
    b += [q for d in (5, 10, 15, 21, 27, 34, 41) for q in (slab(12.0, 12.3, d, d + .3, 6.6, 7.65, "#b5babd"), slab(11.92, 12.38, d - .08, d + .38, 7.65, 7.8, "#8f959a"))] + [slab(17.0, 17.35, 6, 6.35, 0, 8.6, "#4a4d50")]
    sep("466546119", "Hala malarni stoczni, ul. Rajgrodzka 193", "a white hall with its gable to the road: a tall blue gate with a small dark wicket in it, two tiny windows under the peak, a red hydrant box, a row of vents on the right slope and a dark flue in the gap beside it.",
        [22.9142143, 53.8629341], 16.6, 48.8, colors(white, steel, WHITE, "#a9acad"), 5.4, b, cap=[.3, 16.3, .3, 48.5])
    # the last hall
    F, L, R = wall(17.3), left(50.5), side(17.3, 50.5)
    b = gabled(17.3, 50.5, (5.6, 5.9), (8.8, 8.25), white, steel, base=5.2, over=.25, out=.25, verge=dark) + [on(F, 6.35, 11.1, .02, 4.65, blue, out=.04), on(F, 6.5, 10.95, .05, 4.5, "#2a2e31", out=.055), on(F, 6.6, 8.0, 2.7, 4.1, "#4d5a63", out=.065), on(F, 9.3, 10.8, 2.9, 4.0, "#5a666c", out=.065)]
    b += lit(F, [(6.22, .5, 6.35, 6.95, 1), (11.28, .5, 6.35, 6.95, 1)], "#8a9096", glass="#3f464b") + [on(F, 1.2, 1.55, 1.5, 1.75, "#2c5ab0", out=.03), slab(.05, .17, -.16, -.03, .1, 5.5, "#2c52a6")] + foot((F, L, R), .3, "#a9acad")
    b += [slab(t, t + .1, d, d + .1, 0, 3.0, "#3f5f8f") for t in (20.2, 23.2) for d in (3, 7, 11)] + [slab(20.3, 23.2, 2.8, 11.2, y, y + .35, "#b59a72") for y in (.5, 1.4, 2.3)]
    sep("466546110", "Skrajna hala stoczni, ul. Rajgrodzka 193", "a white hall with its gable to the road: one open gate in a blue frame, two tiny windows under the peak; a blue rack of planks beside it. The sign is left out.",
        [22.9140181, 53.8630337], 17.3, 50.5, colors(white, steel, WHITE, "#a9acad"), 5.2, b, cap=[.3, 17.0, .3, 50.2])
    # the blue hall
    F, L, R = wall(50.6), left(20.4), side(50.6, 20.4)
    b = grained(saddle(0, 50.6, 0, 10.2, 20.4, 6.55, 10.15, 6.65, 6.2, "#2447a0", "#e4e7ea", .15, (.1, .1)), "#2447a0", "timber_upright") + seams(0, 50.6, 0, 10.2, 6.55, 10.15, "#cdd2d6", 4.6)
    b += lit(F, [(s, 2.0, 4.6, 5.5, 2) for s in (1.4, 3.7, 6.0, 8.3, 10.7, 13.2, 16.4, 19.6, 22.9, 26.3, 28.9, 31.3, 33.7, 36.1, 38.7)] + [(41.6, 1.9, 1.45, 2.55, 2), (44.0, 1.9, 1.45, 2.55, 2), (46.5, 1.9, 1.45, 2.55, 2), (48.9, 1.9, 1.45, 2.55, 2)], WHITE, glass="#6d7f8f") + leaf(F, 33.9, 1.6, .1, 2.6, "#e4e7ea", WHITE, ((.1, .9, .55, .92),)) + [slab(t, t + .16, -.18, -.02, .1, 6.4, "#e4e7ea") for t in (14.6, 35.0)] + foot((F, L, R), .25, "#8f9599", .02)
    b += [slab(1.8, 9.0, -6.2, -4.0, 0, 2.7, "#9a9ea0"), slab(1.7, 9.1, -6.3, -3.9, 2.7, 2.9, "#c9ccce"), slab(1.79, 3.9, -6.22, -4.0, .1, 2.7, "#3f6fae")] + lit(((1.8, -6.22), (9.0, -6.22)), [(5.0, 1.2, 1.2, 2.2, 1)], WHITE) + leaf(((1.8, -6.22), (9.0, -6.22)), 1.1, .9, .1, 2.2, "#d5d9dc", WHITE)
    b += [slab(t, z, -3.2, -2.0, 0, y, c) for t, z, y, c in ((12.4, 18.0, .9, "#3f4a48"), (22.0, 27.0, .6, "#a5503c"), (30.0, 32.4, .9, "#8a8274"), (37.5, 41.5, .8, "#e0e6e6"))] + net((-2.0, -17.4), (48.0, -17.8), "#33383a", high=1.5)
    sep("1223695465", "Granatowa hala na składzie, ul. Rajgrodzka", "a long hall of dark blue sheet under a white roof with standing seams: a ribbon of fifteen small windows under the eave, four more by the ground on the right, a white gate; an office cabin and stacks of building goods stand before it, a mesh fence along the road.",
        [22.9117112, 53.8641021], 50.6, 20.4, colors("#2447a0", "#e4e7ea", WHITE, "#8f9599"), 6.2, b, cap=[.2, 50.4, .3, 20.1], walls="timber_upright")


def deck(t0, t1, d0, d1, y, edge, rail_, *, high=1.0, kind="iron", thick=.2, ends=(True, True), top=None):
    """A balcony standing out from d1 to d0: its slab and the balustrade on the street side and at the ends."""
    b = [slab(t0, t1, d0, d1, y - thick, y, edge, top=top or edge)] + grid(((t0, d0 + .06), (t1, d0 + .06)), .02, t1 - t0 - .02, y, high, kind, rail_)
    return b + [q for on_, t in zip(ends, (t0 + .05, t1 - .05)) if on_ for q in grid(((t, d1), (t, d0 + .06)), 0, d1 - d0 - .06, y, high, kind, rail_)]


def crazy(line, s0, s1, y0, y1, joint, stones, size=.62):
    """A base clad in flat broken slabs with broad pale joints."""
    return rubble(line, s0, s1, y0, y1, joint, stones, size=size, out=.03)


DATES.update({
    "440236338": (1982, 1995, "three-storey cube house with a covered roof terrace"),
    "440236279": (1984, 1995, "tall white house in two halves under two unlike slopes"),
    "440236646": (1988, 2000, "tall house with loggias under a steep gable"),
    "440237150": (1975, 1990, "house of brick and render with long red balconies"),
    "440237327": (1975, 1988, "half of a twin cube house with a terrace over its front room"),
    "440237439": (1975, 1988, "three-storey olive house grown over with vines"),
    "1085184740": (2018, 2023, "new house still in bare render, its garage under a seamed sheet roof"),
    "1223695445": (2020, 2024, "new house still in bare render, with a long slope over the garage"),
})


def skrajna(street):
    """Both sides of Skrajna, a short street by the wood."""
    sep = houses(street("ulica Skrajna", "2013-05"))
    # 1
    cream, wine, rust, dark = "#e8dcb6", "#8a4a47", "#4a3830", "#3a2c28"
    F, G, L, R, S = wall(8.9, 0, 4.7), wall(3.1, 3.2, 1.6), ((1.6, 7.7), (1.6, 3.2)), ((13.6, 0), (13.6, 7.2)), ((4.7, 3.2), (4.7, 0))
    b = [slab(1.6, 10.1, 3.2, 14.0, 6.05, 10.35, cream), slab(1.45, 10.25, 3.05, 14.15, 10.35, 10.5, rust), slab(4.6, 13.72, -.12, 3.2, 6.0, 6.16, "#8f8676"), slab(10.1, 13.72, 3.2, 7.3, 6.0, 6.16, "#8f8676"), slab(0, 1.6, 7.7, 10.8, 6.0, 6.2, rust)]
    b += foot((F, G, L, R, S), 1.05, wine) + [on(F, 6.15, 8.88, 1.0, 2.75, wine, out=.032)] + lit(F, [(2.72, 2.7, 4.05, 5.5, 3), (7.1, 1.4, 4.05, 5.5, 2), (2.65, 1.25, 1.2, 2.35, 2)], WHITE, sill="#7a5a48") + lit(F, [(7.2, 2.3, .85, 2.3, 2)], "#5a3426", glass="#4a4540") + lit(G, [(.8, .98, 7.05, 8.3, 2), (.8, 1.05, 4.0, 5.3, 2), (2.05, 1.0, 1.2, 2.2, 2)], WHITE, sill="#7a5a48")
    b += grid(((4.7, .03), (13.6, .03)), 0, 8.9, 6.16, .9, "iron", dark) + grid(((13.55, 0), (13.55, 7.2)), 0, 7.2, 6.16, .9, "iron", dark) + grid(((4.75, 3.2), (4.75, 0)), 0, 3.2, 6.16, .9, "iron", dark) + [on(((4.7, -.1), (13.6, -.1)), 0, 8.9, 6.55, 6.72, "#6a5a50", out=.03)]
    b += [sheet(4.7, 13.6, 0, 3.2, 8.45, 9.2, rust, over=0, thick=.12), sheet(3.9, 14.2, -.9, 0, 8.24, 8.45, rust, over=0, thick=.12), sheet(10.1, 14.2, 3.2, 7.2, 9.2, 9.6, rust, over=0, thick=.12)] + posts((4.8, 7.7, 10.6, 13.5), .06, 6.1, 8.45, dark, .11) + posts((13.5,), 7.1, 6.1, 9.6, dark, .11)
    b += lit(R, [(2.0, 1.4, 4.05, 5.5, 2), (5.2, 1.4, 4.05, 5.5, 2), (3.4, 1.2, 1.2, 2.35, 2)], WHITE, sill="#7a5a48") + lit(((10.1, 7.2), (10.1, 14.0)), [(2.0, 1.2, 7.2, 8.4, 2), (2.0, 1.2, 4.0, 5.3, 2)], WHITE) + [slab(4.68, 4.8, -.16, -.03, .1, 8.3, rust), slab(13.5, 13.62, -.16, -.03, .1, 8.3, rust)] + dish(4.4, -.2, 7.6, .42) + stack(7.4, 8.2, 10.4, 11.4, "#e4e0d4", .9, .6)
    b += [sheet(.1, 1.5, 3.4, 7.4, 3.0, 5.9, "#5f9a94", over=0, thick=.05)] + steps(.15, 1.5, 3.2, 7.6, 3.0, 12, "#6a4a40", dark, base=.2)
    b += cypress(7.0, -1.3, 1.6, 3.0, ("#4f7a34", "#5d8a3c", "#456c2e")) + cypress(10.2, -1.5, 1.6, 2.4, ("#4f7a34", "#5d8a3c", "#456c2e")) + [q for k in range(9) for q in clump(5.6 + .75 * k, -2.0, .7, .35, ("#c4402c", "#5a4aa5", "#d8b03c")[k % 3], "#6d8c44")] + [slab(5.0, 12.4, -2.5, -2.35, 0, .22, "#a59a94"), slab(1.0, 4.4, -5.0, 3.1, 0, .05, "#b0938a")] + lane((.4, -4.5), (.9, 3.0), "iron", "#33302f", None, None, 1.2, 2.4)
    sep("440236338", "Kremowy dom z zadaszonym tarasem na dachu, ul. Skrajna 1", "a cream cube house on a wine-coloured base: the lower front part carries a roof terrace behind an iron balustrade under a broad dark canopy on posts; a narrower stair bay on the left, outside steps under green glazing, a flower bed edged with bricks.",
        [22.9629056, 53.8522996], 13.6, 14.0, colors(cream, rust, WHITE, wine, chimney="#e4e0d4"), 6.0, b, cap=[4.9, 13.4, .2, 7.0], low=[(-1, 1.58, -1, 7.68, 0), (1.55, 4.68, -1, 3.18, 0), (-1, 2.95, 10.82, 15, 0), (10.12, 15, 7.22, 15, 0)], seen="the front, the left side and the right one from the corner")
    # 3
    chalk, choc, night = "#e6e4df", "#6a3a2c", "#2b2728"
    F, G, L, R, S = wall(4.4), wall(5.7, 1.2, 4.4), left(9.9), ((10.1, 1.2), (10.1, 7.7)), ((4.4, 0), (4.4, 1.2))
    stones = ("#4f3530", "#5a3d36", "#46302c")
    b = [body([(0, 8.0), (4.4, 8.0), (4.4, 10.2), (0, 8.98)], 0, 9.9, chalk), body([(4.4, 8.0), (10.1, 8.0), (10.1, 9.05), (6.2, 10.45), (4.4, 10.2)], 1.2, 9.9, chalk), pitch(-1.0, 8.72, 6.3, 10.75, -1.0, 10.4, choc, .2), pitch(5.7, 10.62, 11.3, 8.66, .1, 10.4, choc, .2)]
    b += [q for ln, n in ((F, 4.4), (G, 5.7), (L, 9.9), (R, 6.5)) for q in crazy(ln, .01, n - .01, 0, 2.15, "#d9d4cc", stones)] + [on(S, 0, 1.2, 0, 2.15, "#5a3d36", out=.045)]
    b += lit(F, [(2.45, 2.4, 5.75, 7.5, 3), (2.4, 2.45, 2.35, 4.6, 3), (2.5, 1.15, 8.3, 8.95, 1)], night) + lit(G, [(.63, .82, 5.95, 7.45, 1), (.6, .82, 3.1, 4.6, 1), (3.6, 2.4, 5.6, 7.45, 3), (3.65, 2.4, 2.4, 4.6, 3), (3.7, 1.15, 8.2, 8.85, 1)], night) + lit(wall(5.7, 1.15, 4.4), [(3.8, 1.65, .35, 1.85, 2), (.95, .9, .15, .95, 1)], night, WHITE, .14)
    b += deck(.4, 4.0, -1.0, 0, 5.62, choc, night) + deck(.2, 4.05, -1.0, 0, 2.2, choc, night) + deck(5.7, 10.2, .2, 1.2, 5.45, choc, night) + deck(5.7, 10.2, .2, 1.2, 2.25, choc, night)
    b += [slab(t, t + .62, d - .14, d + .08, y, y + .2, "#e9e7e2") for d, y, ts in ((-1.0, 6.45, (.7, 1.9, 3.1)), (-1.0, 3.0, (.6, 1.9, 3.1)), (.2, 6.25, (6.2, 7.6, 9.2)), (.2, 3.05, (6.2, 7.6, 9.2))) for t in ts] + [q for d, y, ts, c in ((-1.0, 6.63, (.7, 1.9, 3.1), "#c9b84a"), (-1.0, 3.18, (.6, 1.9, 3.1), "#c4402c"), (.2, 6.43, (6.2, 7.6, 9.2), "#c9b84a")) for t in ts for q in clump(t + .3, d, .6, .28, c, "#6d8c44", base=y)]
    b += lit(((10.15, 1.2), (10.15, 7.7)), [(3.0, 2.6, .5, 1.8, 3), (5.2, 1.0, .5, 1.6, 1)], night, WHITE, .1) + dish(5.95, .8, 7.55, .42) + [slab(4.42, 4.5, 1.0, 1.18, 2.2, 10.0, chalk), slab(10.12, 10.24, 1.9, 2.02, .1, 8.7, choc)] + stack(4.0, 7.4, 10.0, 11.5, "#b5aea4", 1.2, .7)
    b += [sheet(-3.0, -.15, .2, 6.0, 2.35, 2.7, "#4a4340", over=.1)] + posts((-2.9, -.4), .3, 0, 2.4, "#4a4340", .1) + [prism([(5.7 + 1.15 * cos(pi * k / 8), -4.0 + 1.15 * sin(pi * k / 8)) for k in range(16)], 0, .62, "#9a8878", pattern="brick"), prism([(5.7 + .85 * cos(pi * k / 8), -4.0 + .85 * sin(pi * k / 8)) for k in range(16)], .6, .66, "#5a4a42")]
    b += [slab(t, t + .5, -2.6, -2.35, .05, .5, "#f0efec", shape="bush") for t in (2.6, 4.4)] + [slab(t + .42, t + .52, -2.52, -2.42, .3, .95, "#f0efec") for t in (2.6, 4.4)] + lane((-2.6, -5.4), (12.0, -5.3), "iron", "#33302f", None, None, 1.35, 3.2) + cypress(-3.4, -3.4, 2.0, 4.4, ("#5f8a34", "#6f9a40", "#557c30"))
    sep("440236279", "Biały dom z dwoma skosami dachu, ul. Skrajna 3", "a tall white house in two halves: the left one stands forward under a long slope that climbs over the right one, whose own slope falls the other way; four balconies with flower boxes, dark frames, a base of brown broken slabs with white joints; in the garden a round stone fountain and two white swans.",
        [22.9631951, 53.8522495], 10.7, 10.7, colors(chalk, choc, night, "#5a3d36", chimney="#b5aea4"), 8.0, b, cap=[.3, 9.9, 1.4, 9.7], low=[(4.42, 12, -1, 1.18, 0), (10.12, 12, 1, 12, 0), (-1, 6.38, 9.92, 12, 0)], seen="the front and the right wall behind the car")
    # 5
    lily, umber, tile, blush = "#e4e1d8", "#8f7468", "#6a4238", "#dcbdb2"
    F, L, R, N = wall(9.1), left(9.7), side(9.1, 9.7), wall(3.7, 1.3)
    b = saddle(3.7, 9.1, 0, 4.85, 9.7, 8.15, 11.2, 8.15, 7.6, lily, tile, .75, (0, .85)) + saddle(0, 3.75, 4.85, 5.0, 9.7, 11.1, 11.2, 8.15, 7.6, lily, tile, 0, (.5, 0))
    b += [body([(0, 8.25), (3.7, 8.25), (3.7, 8.75), (1.85, 11.15), (0, 8.75)], 0, 5.0, lily), pitch(-.75, 7.8, 1.85, 11.2, -.95, 5.0, tile, .16), pitch(1.85, 11.2, 4.4, 7.86, -.95, 5.0, tile, .16)]
    b += [slab(0, 3.7, 1.3, 4.9, 2.35, 8.3, blush), slab(0, .28, 0, 1.35, 2.35, 8.3, lily), slab(3.42, 3.72, 0, 1.35, 2.35, 8.3, lily), slab(0, 3.7, 0, 1.3, 2.2, 2.4, blush), slab(0, 3.7, 0, 1.3, 5.3, 5.5, blush), slab(3.7, 9.1, 0, 9.7, 2.25, 8.0, lily), slab(0, 3.75, 4.9, 9.7, 2.25, 8.0, lily)]
    b += grid(((.28, -.05), (3.42, -.05)), 0, 3.14, 2.4, 1.0, "iron", "#5a3a34") + grid(((.28, -.05), (3.42, -.05)), 0, 3.14, 5.5, 1.0, "iron", "#5a3a34") + lit(N, [(1.9, 2.0, 5.6, 7.6, 2), (1.9, 2.0, 2.5, 4.6, 2)], WHITE) + foot((F, L, R), 2.3, umber)
    b += lit(F, [(5.9, 1.65, 3.55, 4.95, 2)], WHITE, sill=tile) + lit(F, [(5.9, 1.65, .8, 1.95, 2), (2.1, 1.65, .8, 1.9, 2)], WHITE, "#d9d4ca", .15) + lit(F, [(1.75, 1.0, 9.4, 10.2, 2)], WHITE, "#e9e6dd", .1) + [on(F, 8.15, 8.2, 3.6, 4.0, night, out=.03), on(F, 8.15, 8.4, 3.95, 4.0, night, out=.03)]
    b += deck(9.1, 10.1, 1.2, 4.1, 5.9, "#d9cfc4", "#5a3a34", thick=.45) + grid(((10.05, 1.2), (10.05, 4.1)), 0, 2.9, 5.9, 1.0, "iron", "#5a3a34") + deck(9.1, 10.0, 6.8, 9.2, 5.8, "#d9cfc4", "#5a3a34", thick=.4) + grid(((9.95, 6.8), (9.95, 9.2)), 0, 2.4, 5.8, 1.0, "iron", "#5a3a34")
    b += lit(R, [(2.45, 1.7, 6.0, 8.0, 2), (5.05, .85, 6.7, 7.9, 1), (5.4, 1.2, 9.2, 10.4, 2), (7.95, 1.4, 5.9, 7.9, 2), (5.0, .85, 3.5, 5.0, 1), (8.2, 1.5, 3.5, 5.0, 2), (8.3, 1.2, .8, 1.9, 2)], WHITE) + leaf(side(9.13, 9.7), 5.3, 1.1, .1, 2.1, "#5a3426", WHITE) + lit(L, [(5.2, 1.2, 3.6, 5.0, 2), (2.6, 1.2, 3.6, 5.0, 2), (5.2, 1.2, 6.4, 7.7, 2)], WHITE)
    b += stack(7.5, 4.8, 10.9, 12.5, "#a5503c", .95, .6, pattern="brick") + [slab(3.66, 3.78, -.16, -.03, .1, 8.0, tile)] + dish(-.25, -.3, 7.5, .36)
    b += lane((-2.4, -5.2), (8.3, -5.2), "iron", "#4a4446", "#d9d6d0", ("#b5a59c", .3), 1.35, 2.15, "#6a3f34", wide=.42) + gate((8.55, -5.2), (9.85, -5.2), 1.35, "#4a4446") + lane((10.1, -5.2), (14.4, -5.3), "iron", "#4a4446", "#d9d6d0", ("#b5a59c", .3), 1.35, 2.15, "#6a3f34", wide=.42)
    b += spruce(3.3, -2.0, 1.5, 1.9, "#8aa3a5") + cypress(8.0, -2.2, .9, 2.9, ("#5f7a4c", "#6d8856", "#547044")) + cypress(1.0, -2.4, .9, 1.3) + [slab(5.0, 6.7, -1.0, -.6, .38, .46, "#8a4a34"), slab(5.0, 6.7, -.62, -.56, .46, .95, "#8a4a34")] + [q for t in (4.8, 7.0) for q in clump(t, -.7, .5, .5, "#c4323a", "#6d8c44")] + [slab(8.7, 10.6, -5.1, 9.0, 0, .05, "#a5948c")]
    sep("440236646", "Dom z loggiami pod ostrym szczytem, ul. Skrajna 5", "a tall white house on a brown base: on the left two pink loggias one over the other under a steep little gable, on the right a plain wall with single windows under the eave of brown tiles; two balconies on the side wall, a brick chimney, a fence of iron pales between white brick piers with brown caps.",
        [22.9634443, 53.8521839], 9.1, 9.7, colors(lily, tile, WHITE, umber, chimney="#a5503c"), 2.3, b, cap=[.2, 8.9, .2, 9.5], seen="the front and the right wall with its balconies")
    # 7
    ash, brick, red = "#cdcac6", "#74443c", "#b0453c"
    F, U, L, R = wall(11.4), wall(11.4, 1.3), left(10.2), side(11.4, 10.0)
    b = [slab(0, 11.4, 1.3, 10.0, 2.95, 4.9, ash)] + saddle(0, 4.1, 1.3, 7.0, 10.2, 5.85, 6.75, 6.2, 4.8, ash, "#7d868c", .5, (.3, 0)) + saddle(4.1, 11.4, 1.3, 3.6, 10.0, 9.15, 9.65, 6.7, 4.8, ash, "#6d7478", .0, (.15, .15)) + [slab(3.95, 11.6, -.3, 1.3, 9.1, 9.3, "#6d7478")]
    b += deck(0, 11.4, 0, 1.3, 3.0, "#d5d2cc", red) + deck(4.1, 11.4, .1, 1.3, 6.4, "#d5d2cc", red, ends=(True, True))
    b += lit(U, [(1.95, 1.9, 4.2, 5.45, 2), (7.3, 1.5, 4.25, 5.55, 2), (10.0, 1.7, 4.2, 5.55, 2), (7.3, 1.5, 7.6, 8.95, 2), (10.0, 1.7, 7.6, 8.95, 2)], WHITE) + [q for s, y in ((3.4, 3.1), (6.0, 3.1), (11.0, 3.1), (6.0, 6.5), (11.05, 6.5)) for q in leaf(U, s, .68, y, y + 2.4, "#3a3634", WHITE)]
    b += [on(q, 0, n, 0, 2.8, brick, out=.03, pattern="brick") for q, n in ((F, 11.4), (L, 10.2), (R, 10.0))] + lit(F, [(1.74, 1.45, 1.75, 2.45, 1), (6.57, 1.3, 1.7, 2.35, 1), (9.5, 1.95, 1.75, 2.45, 2)], WHITE, glass="#7f95a8") + [on(F, 3.9, 4.75, .1, 2.45, "#2c2422", out=.05)]
    b += lit(L, [(6.5, .8, 4.4, 5.3, 1), (6.5, .8, 3.3, 3.9, 1), (3.0, 1.2, 1.2, 2.0, 2)], WHITE) + lit(R, [(4.0, 1.4, 4.2, 5.5, 2), (4.0, 1.4, 7.0, 8.2, 2)], WHITE) + stack(.9, 3.6, 5.9, 8.9, "#d9d4c4", .62, .62, pattern="brick") + [slab(11.4, 11.5, -.2, -.1, 6.5, 9.1, "#6d7478")]
    b += lane((-6.2, -9.2), (4.4, -2.4), "iron", "#2f2c2c", None, ("#b0aca4", .35), 1.45, 2.6) + lane((5.2, -2.4), (14.2, -1.9), "iron", "#2f2c2c", None, ("#b0aca4", .3), 1.35, 2.6) + [slab(10.8, 12.2, -1.6, -.9, .68, .75, "#eeeeea"), slab(10.9, 11.0, -1.4, -1.1, 0, .7, "#eeeeea"), slab(12.0, 12.1, -1.4, -1.1, 0, .7, "#eeeeea")] + [slab(t, t + .45, -1.5, -1.05, .1, y, "#d8a83a") for t, y in ((10.0, .8), (12.6, .8))] + [slab(1.0, 1.9, -2.2, -1.5, 0, .75, "#b9b5ae")]
    sep("440237150", "Dom z długimi czerwonymi balkonami, ul. Skrajna 7", "a grey house over a ground floor of dark red brick: a balcony with red bars runs along the whole first floor, another along the second, which covers only the right part; a tall white brick chimney stands by the lower left wing under pale sheet.",
        [22.9637291, 53.8521689], 11.4, 10.4, colors(ash, "#7d868c", WHITE, brick, chimney="#d9d4c4"), 2.9, b, cap=[.2, 11.2, .2, 9.8], low=[(4.12, 12, 10.02, 12, 0)], seen="the front")
    # 4
    frost, stone, cocoa, brickred = "#dcdfe6", "#b3aca9", "#5a3a34", "#8a4038"
    F, M, S, R = wall(5.4, 0, 2.9), wall(8.3, 4.9), ((2.9, 4.9), (2.9, 0)), side(8.3, 14.5)
    Lm = ((0, 17.0), (0, 4.9))
    b = [slab(0, 8.3, 4.9, 14.5, 5.1, 9.0, frost), slab(.3, 6.2, 14.5, 17.0, 4.0, 8.2, frost)] + saddle(0, 8.3, 4.9, 9.8, 14.5, 9.4, 10.95, 9.75, 8.9, frost, "#8a8682", .15, (.12, 0)) + [slab(-.12, 8.3, 4.72, 4.9, 9.3, 9.5, "#7a5a50"), slab(.2, 6.3, 14.5, 17.15, 8.2, 8.35, "#8a8682"), slab(2.75, 8.4, -.15, 4.9, 5.12, 5.3, cocoa)]
    b += foot((F, M, S, Lm, R), 2.35, stone) + lit(F, [(2.85, 2.05, 3.3, 4.85, 3)], cocoa) + [on(F, 1.8, 3.9, 4.35, 4.42, cocoa, out=.09)] + lit(F, [(3.1, 1.05, .9, 1.9, 1)], WHITE) + lit(M, [(1.76, 1.35, 6.15, 7.5, 2), (1.85, 1.35, 3.1, 4.6, 2), (1.75, 1.0, 8.3, 8.8, 1), (5.6, 1.1, 8.3, 8.8, 1)], cocoa) + lit(M, [(5.0, 2.4, 6.5, 7.6, 3)], cocoa) + leaf(M, 7.2, .8, 5.4, 7.5, cocoa)
    b += leaf(S, 3.0, .95, 2.5, 4.6, cocoa, WHITE, ((.2, .8, .4, .9),)) + [slab(1.7, 2.9, .9, 2.7, 0, 2.4, stone, top="#c4beb8")] + flight(-.4, 1.7, 0, 2.4, 1.1, 2.4, "#c4beb8", 11, brickred) + grid(((1.7, .95), (2.9, .95)), 0, 1.2, 2.4, .95, "iron", brickred) + [slab(1.7, 2.9, .8, 2.8, 4.85, 5.05, frost)]
    b += grid(((2.8, -.05), (8.4, -.05)), 0, 5.6, 5.3, .95, "iron", brickred) + grid(((2.82, 4.8), (2.82, -.05)), 0, 4.8, 5.3, .95, "iron", brickred) + stack(5.9, 9.2, 10.8, 11.6, "#6a4a42", .7) + lit(Lm, [(9.6, 1.0, 6.3, 7.4, 2), (9.6, 1.0, 3.2, 4.5, 2)], cocoa) + dish(3.35, -.2, 4.4, .16)
    b += lane((-3.9, -6.6), (8.6, -6.4), "pales", "#6f3229", "#a5503f", ("#a5503f", .3), 1.25, 3.1, "#a5503f", wide=.42) + [q for t, h in ((3.4, 2.7), (5.9, 2.4), (7.2, 3.1), (7.9, 2.8)) for q in cypress(t, -2.2, 1.0, h, ("#4a6d2c", "#567a34", "#426226"))] + cypress(5.6, -3.2, .7, 1.0) + spruce(1.9, -1.4, .9, 2.6, "#6a8a6a") + [slab(-3.0, 1.0, -6.3, 1.0, 0, .05, "#a59490")]
    sep("440237327", "Połowa bliźniaka z tarasem, ul. Skrajna 4", "half of a pale twin cube house: a front room with a brown window carries a terrace behind red iron bars, the main wall behind it has small windows on three floors; steps climb to a door in the side of the front room; columns of clipped thuja and a fence of brown-red pales between brick piers.",
        [22.9625244, 53.8522531], 8.3, 17.2, colors(frost, "#8a8682", cocoa, stone, chimney="#6a4a42"), 5.0, b, cap=[3.1, 8.1, .3, 14.3], low=[(-1, 2.88, -1, 4.88, 0), (6.25, 9, 14.52, 18, 0), (-1, .28, 4.9, 4.92, 0)], seen="the front and the side with the steps")
    # 6
    olive, moss, copper = "#8d8a5c", "#a59a72", "#8a5648"
    F, L, R, A = wall(7.8), left(9.4), side(7.85, 9.4), wall(7.8, -1.35)
    b = saddle(0, 7.8, 0, 4.8, 9.4, 10.0, 12.2, 10.0, 9.4, olive, copper, .3, (.3, .3)) + [q for q in crazy(F, .02, 7.78, 0, 2.15, "#8a7f62", ("#b5a274", "#a5946a", "#c0ae80"), .5)] + foot((L, R), .5, "#7a7460")
    b += lit(F, [(5.75, 2.2, 5.45, 7.9, 3), (1.7, 1.6, 6.0, 7.7, 2), (5.75, 2.1, 2.6, 4.75, 3), (1.7, 1.6, 3.2, 4.7, 2)], WHITE) + lit(F, [(1.86, .85, 8.7, 9.3, 1), (5.8, 1.15, 8.75, 9.4, 2)], "#5a3a2c") + lit(F, [(6.0, 2.0, .8, 2.05, 2)], "#3a2f2a", "#5a4034", .1)
    b += deck(-.05, 7.85, -1.35, 0, 5.2, "#8a7a5c", "#4a4038") + deck(3.6, 7.85, -1.35, 0, 2.4, "#8a7a5c", "#4a4038") + posts((7.7,), -1.25, 0, 5.1, "#5a3a30", .16) + dish(-.3, -1.5, 6.1, .4, color="#4a4648")
    b += lit(L, [(4.7, 1.0, 9.8, 10.9, 1), (4.7, 1.0, 6.2, 7.6, 2)], "#5a3a2c") + lit(R, [(6.6, 1.0, 9.3, 10.0, 2), (6.7, .85, 6.8, 7.9, 2), (7.6, .7, 3.3, 4.8, 2), (8.8, .8, .8, 1.7, 1)], WHITE) + stack(2.0, 6.2, 11.6, 13.0, copper, .8, .6, pattern="brick")
    b += steps(7.9, 9.0, .2, 4.4, 2.3, 10, "#9a9282", "#33302e") + [slab(7.85, 9.2, 4.5, 7.3, 0, 2.3, "#9a9282"), slab(7.85, 9.2, -1.3, 7.3, 5.05, 5.2, "#8a7a5c")] + posts((9.1,), -1.2, 0, 5.05, "#33302e", .1) + posts((9.1,), 4.6, 2.3, 5.05, "#33302e", .1)
    vine = ("#6d8f38", "#7fa044", "#5d7d30")
    b += [q for t, d, w, y, h in ((6.6, -1.35, 1.6, 5.3, 1.3), (8.2, -1.2, 1.8, 4.9, 1.7), (8.9, .8, 1.7, 5.1, 1.0), (9.0, 2.8, 1.6, 4.6, 1.2), (5.0, -1.4, 1.2, 4.6, .8), (6.9, -1.4, 1.1, 3.0, .9), (7.95, 1.6, .9, 7.0, .9), (7.95, 6.4, 1.0, 6.4, 1.1)) for q in clump(t, d, w, h, vine[int(w * 10) % 3], vine[0], base=y)]
    b += [slab(9.6, 9.7, d, d + .1, 0, 2.7, brickred) for d in (-3.4, -.6, 2.2)] + [slab(12.4, 12.5, d, d + .1, 0, 2.7, brickred) for d in (-3.4, -.6, 2.2)] + [slab(9.5, 12.6, d, d + .08, 2.7, 2.8, brickred) for d in (-3.4, -2.0, -.6, .8, 2.2)] + [slab(t, t + .1, -3.5, 2.4, 2.8, 2.88, brickred) for t in (9.6, 11.0, 12.4)] + clump(11.0, .4, 2.6, .8, "#6d8f38", "#7fa044", base=2.7)
    b += spruce(3.2, -2.9, 3.3, 7.6, "#5f7f72") + logs(-3.6, .3, -1.2, 1.9, 12, y0=.05) + [q for q in lane((-5.6, -6.6), (-1.9, -6.6), "boards", "#7d3a30", None, None, 1.4, 2.4)] + lane((-1.7, -6.6), (6.6, -6.4), "iron", "#3a3432", None, None, 1.3, 2.7) + gate((6.9, -6.4), (8.7, -6.4), 1.3, "#5a4038") + gate((8.9, -6.4), (11.9, -6.4), 1.3, "#5a4038") + clump(5.4, -4.6, 2.4, 1.0, "#6d9440", "#7fa54c")
    sep("440237439", "Oliwkowy dom w winorośli, ul. Skrajna 6", "a three-storey olive house on a base of buff field stones: two decks of balconies over the whole width, grown over with vines that climb the outside stair and a red pergola beside it; a tall blue-green spruce before the front, stacked firewood, a red board fence.",
        [22.9627647, 53.8522018], 9.2, 9.4, colors(olive, copper, WHITE, "#7a7460", chimney=copper), 9.5, b, cap=[.2, 7.6, .2, 9.2], low=[(7.86, 10, -1, 4.48, 0), (7.86, 10, 7.32, 11, 0), (7.86, 10, 4.48, 7.32, 0)], seen="the front, the gable on the left from down the street and the right one from number 4")


def ziemianska(street):
    """The new end of Ziemiańska: houses, and the two shops whose back is the street's side."""
    sep = houses(street("ulica Ziemiańska", "2024-09"))
    # 6
    raw, soot, coal, split = "#a69e8d", "#2f3238", "#26282c", ("#8f9296", "#a5a8aa", "#7d8084")
    F, P, L, R = wall(3.6), wall(8.1, 2.4, 3.6), ((0, 10.1), (0, 0)), ((11.7, 2.4), (11.7, 14.2))
    b = saddle(0, 3.7, 0, 5.0, 10.1, 3.05, 6.05, 3.0, 2.7, raw, soot, .5, (.35, 0)) + [sheet(3.7, 7.35, -.5, 2.4, 2.75, 4.5, soot, over=0, thick=.14), wedge(6.75, 6.95, 0, 2.4, 0, 3.0, 4.4, raw), slab(3.6, 7.0, .1, 2.4, 0, .25, "#b5b0a6")]
    b += [body([(3.6, 2.7), (11.7, 2.7), (11.7, 3.95), (6.8, 7.75), (3.6, 5.3)], 2.4, 14.0, raw), pitch(3.0, 4.85, 6.8, 7.8, 1.5, 14.6, soot, .16), pitch(6.8, 7.8, 12.55, 3.35, 1.5, 14.6, soot, .16)]
    b += seams(-.3, 3.7, -.5, 5.0, 2.75, 6.05, "#3b3f46", .55) + seams(3.7, 7.3, -.5, 2.4, 2.75, 4.5, "#3b3f46", .55)
    b += gate_panel(F, .5, 2.7, 2.2, "#3c4047", "#2a2d32") + leaf(P, 2.35, .95, .3, 2.6, coal, coal, ((.35, .65, .15, .9),)) + lit(P, [(.95, .62, 1.75, 2.45, 1), (1.6, .8, 4.95, 5.85, 1), (4.95, 1.5, 4.5, 6.0, 1), (4.95, 1.5, 1.4, 3.0, 1)], coal, sill=coal, glass="#6d7a84")
    b += lit(L, [(6.0, 1.2, 3.2, 4.6, 2), (8.2, .75, 1.2, 2.0, 1), (6.05, .7, 1.2, 2.0, 1), (3.8, .8, 1.2, 2.0, 1)], coal, sill=coal, glass="#6d7a84") + lit(R, [(3.0, 2.2, .6, 2.6, 2), (8.0, 1.6, 1.2, 2.6, 2)], coal) + skylight(2.6, 2.2, (0, 3.2), (5.0, 6.2), "#a9bac4", .75)
    b += stack(8.4, 7.6, 6.8, 8.6, "#33363b", .9, .6) + stack(1.9, 5.4, 6.0, 6.7, "#33363b", .5, .4) + [slab(4.1, 5.8, 1.6, 2.1, .6, .68, "#6a4a38"), slab(4.1, 5.8, 2.05, 2.12, .68, 1.2, "#6a4a38"), slab(12.3, 12.42, 1.5, 1.62, 0, 3.4, coal)]
    b += [q for p, z in (((-5.4, -6.6), (-1.4, -6.6)), ((-1.1, -6.6), (1.6, -6.6)), ((1.9, -6.6), (2.6, -6.6)), ((2.9, -6.6), (6.6, -6.6)), ((6.9, -6.6), (10.3, -6.6)), ((10.6, -6.6), (16.6, -6.6))) for q in planks(p, z, "#5d6d7c", None, ("#8f9296", .3), n=3, high=1.35, gap=9)] + [q for t in (-5.6, -1.25, 1.75, 2.75, 6.75, 10.45, 16.8) for q in (slab(t - .25, t + .25, -6.85, -6.35, 0, 1.45, "#7d8084"), *rubble(((t - .25, -6.86), (t + .25, -6.86)), .02, .48, .03, 1.42, "#7d8084", split, size=.24)[1:], cap((t - .25, t + .25, -6.85, -6.35), 1.45, .08, "#a5a8aa", .05))]
    b += [q for t in (13.4, 14.6, 15.8) for q in cypress(-1.0, t - 8.5, .5, 1.0)] + [slab(-1.0, 1.7, -6.3, -.1, 0, .05, "#8f8d8a"), slab(12.6, 16.4, -6.3, 9.0, 0, .05, "#8f8d8a")]
    sep("1085184740", "Nowy dom w surowym tynku, ul. Ziemiańska 6", "a new house still in bare grey-brown render: a steep gable with three large dark windows, beside it a garage under black seamed sheet whose slope runs on over the porch; dark frames and door, a wooden bench, a fence of three broad blue-grey boards between piers of split grey stone.",
        [22.9645588, 53.8368435], 11.7, 14.2, colors(raw, soot, coal, "#8f8a7e", chimney="#33363b"), 2.8, b, cap=[3.9, 11.4, 2.7, 13.8], low=[(3.62, 13, -1, 2.38, 0), (-1, 2.58, 10.12, 16, 0)], seen="the front and the gable towards number 8")
    # 8
    F, L, R = wall(9.4), left(9.9), side(9.4, 9.9)
    drab = "#ada186"
    b = [body([(0, 3.0), (9.4, 3.0), (9.4, 3.35), (3.6, 8.1), (0, 5.0)], 0, 9.9, drab), pitch(-1.0, 4.18, 3.6, 8.15, -.75, 10.3, soot, .17), pitch(3.6, 8.15, 10.25, 2.72, -.75, 10.3, soot, .17), slab(5.95, 6.05, -.02, 0, 0, 5.9, "#9a8f76")]
    b += [q for q in flank(L, 2.1, 5.7, 3.4, 3.0, 5.3, 7.2, drab, soot, over=.45, out=1.0)] + [slab(-.85, 0, 4.25, 7.75, 0, 5.4, drab)] + lit(((-.85, 7.75), (-.85, 4.25)), [(1.0, .95, 3.4, 5.2, 1), (2.5, .95, 3.4, 5.2, 1), (1.75, 2.0, 1.0, 2.5, 2)], coal, glass="#6d7a84")
    b += lit(F, [(1.68, 1.15, 4.2, 5.35, 2), (1.68, 1.15, 1.45, 2.8, 2), (3.78, .75, 3.45, 5.3, 1)], coal, sill=coal, glass="#6d7a84") + leaf(F, 4.0, .95, .5, 2.65, coal, coal, ((.2, .75, .12, .24), (.2, .75, .36, .48), (.2, .75, .6, .72), (.2, .75, .82, .92))) + [on(F, 4.55, 4.85, .5, 2.65, "#6d7a84", out=.05)] + gate_panel(F, 6.65, 8.95, 2.65, "#3c4047", "#2a2d32")
    b += [slab(1.65, 6.0, -1.0, 0, 3.18, 3.36, "#9aa3a8"), slab(1.9, 6.2, -1.2, 0, 0, .46, "#b9b5ac"), slab(1.6, 6.5, -1.6, -1.2, 0, .3, "#b9b5ac"), slab(1.3, 6.8, -2.0, -1.6, 0, .15, "#b9b5ac")] + lit(L, [(6.4, 1.5, 1.1, 2.5, 1), (9.0, .9, 1.4, 2.5, 1)], coal, glass="#6d7a84") + lit(R, [(2.4, .8, 1.5, 2.4, 1), (6.0, 1.4, 1.1, 2.4, 2)], coal)
    b += stack(7.5, 4.2, 4.8, 6.9, "#33363b", .5, .5, cap="#26282c") + [slab(-.1, .0, -.14, -.03, .1, 4.4, coal), slab(9.3, 9.42, -.14, -.03, .1, 3.0, coal)] + posts((-3.4, -1.2, 1.0, 3.6, 6.4, 8.8), -6.8, 0, 1.15, "#8a7a64", .12) + [slab(1.2, 5.6, -8.0, -6.5, 0, .05, "#8f8d8a")]
    sep("1223695445", "Nowy dom z długim skosem nad garażem, ul. Ziemiańska 8", "a new house in bare sand-brown render under black tiles: a steep gable whose right slope runs far down over the garage, a balcony door without its balustrade yet over a thin grey canopy, broad steps, a bay with its own gable on the left side; only stakes stand where the fence will be.",
        [22.9642953, 53.8369550], 9.4, 9.9, colors(drab, soot, coal, "#8f8a7e", chimney="#33363b"), 3.0, b, cap=[.2, 9.2, .2, 9.7], seen="the front and the left side with its bay")


DATES.update({
    "440050109": (1985, 2000, "peach house with a bay under a sheet roof, done up anew"),
    "1106005656": (1990, 2010, "double garage with two triangular eyes in its roof"),
    "440049998": (1985, 2000, "cream house with a wide gable balcony and a porch on a side"),
    "440049759": (1990, 2005, "house of brick and bare render with a columned portico over three storeys"),
    "440049632": (1990, 2010, "white house with a gable carried over a columned porch, done up anew"),
    "440049979": (1970, 1990, "long blind building of white and split brick"),
    "440050013": (1965, 1985, "long low outbuilding of rough render, blocks and white brick"),
    "440050150": (1975, 1990, "house with its gable to the street and a corner loggia"),
    "440050187": (1980, 1995, "house in two halves under two unlike slopes"),
    "440049875": (1970, 1985, "small grey house on a high base, with a stair balcony"),
})


def orla(street):
    """Both sides of Orla, a short paved street."""
    sep = houses(street("ulica Orla", "2024-08"))
    # 1
    peach, clay, brown, moss = "#e9d3c1", "#bd8068", "#5d4138", ("#4f7a3a", "#5d8a44", "#466c33")
    F, L, B, R, W = wall(9.5, .4, 1.4), ((1.4, 3.5), (1.4, .5)), wall(3.0, -.8, 6.35), side(10.9, 10.0), ((0, 10.1), (0, 4.2))
    b = gabled(10.9, 10.0, (4.75, 4.65), (6.2, 7.7), peach, brown, base=4.2, front=.4, t0=1.4, over=.75, out=.75, back=.4, verge="#efece6")
    b += flank(W, 2.3, 5.9, 6.0, 4.2, 5.9, 7.75, peach, brown, over=.5, out=.55) + [slab(0, 1.5, 4.2, 10.1, 4.1, 4.75, peach)] + rear(4.3, 8.1, 6.0, 10.1, 4.2, 6.0, 7.7, peach, brown)
    b += [wedge(1.75, 1.95, 1.4, 3.6, 4.5, 6.6, 6.6, peach), slab(1.7, 1.9, 1.4, 3.6, 4.6, 6.6, peach), slab(1.7, 4.6, 1.4, 1.55, 4.8, 6.6, peach), sheet(1.3, 4.6, 1.2, 3.8, 6.6, 7.5, brown, axis="t", over=.15)] + lit(((1.7, 3.6), (1.7, 1.4)), [(1.1, .95, 5.35, 6.35, 1)], WHITE, glass="#5f6d76")
    b += foot((F, L, R, W), 1.3, clay) + lit(F, [(1.96, 1.57, 2.4, 4.05, 2), (2.8, .8, 5.55, 6.75, 1), (5.9, .95, 5.6, 6.9, 1)], WHITE, sill="#e4ded6") + [on(F, a, z, y, y + .035, "#c4a08c", out=.02) for a, z in ((.02, 1.0), (8.0, 9.45)) for y in (2.45, 2.95, 3.45, 3.95)]
    b += [slab(6.35, 9.35, -.8, .5, 1.2, 4.35, peach), tent([(6.1, -1.05), (9.6, -1.05), (9.6, .45), (6.1, .45)], [(7.0, .3), (8.7, .3)], 4.3, 5.2, brown)] + lit(B, [(1.9, 1.6, 2.35, 4.05, 2)], WHITE, sill="#e4ded6") + lit(((6.35, .4), (6.35, -.8)), [(.6, .6, 2.35, 4.05, 1)], WHITE) + lit(((9.35, -.8), (9.35, .4)), [(.6, .6, 2.35, 4.05, 1)], WHITE)
    b += lit(L, [(.75, .85, 2.3, 3.45, 1)], WHITE) + lit(W, [(4.1, 1.0, 5.4, 6.5, 1)], WHITE, glass="#5f6d76") + [slab(1.05, 1.38, 1.0, 1.9, 3.7, 4.3, "#e9e9e6"), slab(1.02, 1.05, 1.15, 1.6, 3.8, 4.2, "#8a8d8e")] + lit(R, [(2.6, 1.5, 2.4, 4.0, 2), (6.5, 1.5, 2.0, 4.0, 2)], WHITE)
    b += [lying(7.0 + 1.25 * i, 7.35 - .81 * i, 8.2 + 1.25 * i, 6.57 - .81 * i, round(1.2 + 1.75 * j, 3), round(2.85 + 1.75 * j, 3), "#262b33", lift=.17) for i in range(2) for j in range(3)] + [slab(1.32, 1.44, .28, .4, .1, 4.4, brown), slab(10.85, 10.97, .28, .4, .1, 4.4, brown)]
    b += [slab(10.95, 13.0, 1.5, 5.5, 1.1, 1.3, "#a5806a"), sheet(10.95, 13.3, 1.0, 6.0, 3.6, 3.3, "#c9c0b0", axis="t", over=0, thick=.06)] + posts((12.95,), 1.3, 0, 3.3, "#5a4038", .1) + grid(((11.0, 1.55), (13.0, 1.55)), 0, 2.0, 1.3, .9, "iron", "#4a3a34")
    b += [q for t, y, w in ((2.3, 1.5, .8), (2.3, 2.3, .95), (2.3, 3.0, .9)) for q in clump(t - .4, -1.6, w, .65, *moss[:2], base=y - 1.1)] + spruce(3.6, -1.0, 1.2, 2.2, "#7f9a98") + spruce(6.0, -1.4, 1.1, 2.6, "#7f9a98") + spruce(8.6, -1.6, .7, 1.5, "#4d7a44") + clump(4.8, -1.3, 1.4, 1.8, "#a5a53c", "#8a9a3c") + clump(7.6, -1.5, 1.0, 1.0, "#c9c03c", "#a5b03c") + clump(5.0, -2.6, .9, .7, "#c9b43c", "#a5a83c") + clump(10.2, -1.6, 1.2, .9, "#7a9a44") + clump(9.6, -.6, .9, 1.7, "#a5b04c", "#8fa044")
    b += [q for t, d in ((14.5, 1.0), (16.0, 3.5), (18.0, .5), (13.8, -1.6)) for q in (slab(t - .05, t + .05, d - .05, d + .05, 0, 1.0, "#6a5444"), *clump(t, d, 1.0, .7, moss[0], moss[1], base=.9), *clump(t + .2, d, .7, .5, moss[1], moss[2], base=1.6))] + [q for k in range(6) for q in clump(13.5 + 1.0 * k, -.6 + .5 * (k % 2), .8, .4, ("#c4402c", "#d8a04c", "#7a9a48")[k % 3], "#7a9a48")]
    b += lane((-1.2, -4.0), (19.0, -4.0), "pales", "#4a2c26", "#4a2c26", ("#a5968c", .22), 1.1, 2.6, "#4a2c26", wide=.12) + gate((-6.8, -4.0), (-3.0, -4.0), 1.35, "#5a4640") + gate((-2.8, -4.0), (-1.5, -4.0), 1.3, "#5a4640") + [slab(-6.9, -1.4, -3.9, 4.0, 0, .05, "#b5a08c")]
    sep("440050109", "Brzoskwiniowy dom z wykuszem, ul. Orla 1", "a peach house on a terracotta base under brown sheet: the gable to the street has a bay under its own little roof and grooved bands of plaster at the corners, a dormer and a cross gable look to the left; clipped shrubs, blue spruces and round-headed topiary behind dark brown pales.",
        [22.9601355, 53.8461940], 10.9, 10.1, colors(peach, brown, WHITE, clay), 4.2, b, cap=[1.6, 10.7, .7, 9.8], low=[(-1, 1.38, -1, 3.48, 0)], seen="the front and the left side")
    # the garage beside it
    F = wall(7.0)
    b = [wedge(0, 7.0, 0, 5.9, 2.4, 2.55, 3.95, "#d9cbbd"), sheet(0, 7.0, 0, 5.9, 2.6, 4.0, brown, over=.3)] + seams(-.3, 7.3, -.3, 5.9, 2.53, 4.0, "#4a332c", .5) + gate_panel(F, .35, 2.75, 2.15, "#eeeeec", "#c9c9c6") + gate_panel(F, 3.35, 5.6, 2.15, "#eeeeec", "#c9c9c6") + rubble(F, 2.8, 3.3, .05, 2.45, "#b59a86", ("#d9c4b0", "#c9b09a", "#e0d0c0"), size=.2) + rubble(F, .02, .32, .05, 2.45, "#b59a86", ("#d9c4b0", "#c9b09a", "#e0d0c0"), size=.2)
    for t in (2.0, 5.0):                                                         # two triangular eyes in the slope
        b += [face(wall(7.0, .9), [(t - .7, 2.75), (t + .7, 2.75), (t, 3.55)], "#4a5158", out=0, near=-.9), pitch(t - .85, 2.72, t, 3.68, .75, 2.9, brown, .08), pitch(t, 3.68, t + .85, 2.72, .75, 2.9, brown, .08)]
    b += [slab(5.75, 6.95, -.04, 0, 0, 2.45, "#4a5a3c"), slab(3.0, 3.35, -.75, -.4, 0, .45, "#8a5a40")] + pots(3.0, 3.4, -.57, .45, 1, "#d8a04c")
    sep("1106005656", "Podwójny garaż z oczkami w dachu, ul. Orla 1", "a double garage with white panelled gates between strips of small stone; a brown seamed roof with two triangular eyes rises towards the back.",
        [22.9600575, 53.8462698], 7.0, 5.9, colors("#d9cbbd", brown, WHITE, "#a5968c"), 2.4, b)
    # 3
    butter, coral, red = "#e9dcb0", "#c96f5c", "#a54440"
    F, L, W, R = wall(9.0, 0, 1.1), ((1.1, 4.0), (1.1, 0)), ((0, 9.5), (0, 4.0)), side(10.1, 9.5)
    b = gabled(10.1, 9.5, (4.95, 5.2), (5.75, 8.85), butter, red, base=4.3, t0=1.1, over=.5, out=.45, back=.3, verge="#5a3430") + [slab(0, 1.3, 6.2, 9.5, 0, 4.4, butter), slab(0, 1.4, 4.0, 9.5, 3.9, 4.4, butter)]
    b += [sheet(-.5, 4.3, 3.4, 9.7, 4.1, 7.8, red, axis="t", over=0), slab(1.0, 1.15, 4.2, 7.4, 4.8, 5.85, butter), sheet(.8, 3.2, 4.0, 7.6, 5.85, 6.9, red, axis="t", over=.12)] + lit(((1.0, 7.4), (1.0, 4.2)), [(1.6, 2.4, 5.2, 5.72, 4)], WHITE) + [wedge(7.3, 10.1, 5.0, 8.0, 4.6, 7.95, 7.55, butter, axis="t"), sheet(7.6, 10.4, 4.8, 8.2, 8.0, 7.6, red, axis="t", over=0)]
    b += stack(3.1, 3.3, 6.0, 9.3, "#dcd5c4", 1.0, 1.2, pattern="brick") + foot((F, L, W, R), .65, coral)
    b += lit(F, [(4.45, 2.3, 4.85, 6.3, 2), (6.2, 1.0, 1.85, 3.4, 1)], WHITE) + lit(F, [(3.1, .9, .15, .5, 1), (5.6, .9, .15, .5, 1)], WHITE) + lit(L, [(2.35, 1.6, 1.85, 3.25, 2)], WHITE) + lit(W, [(1.6, 1.2, 1.9, 3.2, 2)], WHITE) + lit(R, [(2.5, 1.5, 1.85, 3.3, 2), (6.2, 1.5, 1.85, 3.3, 2), (6.4, 1.6, 5.6, 7.1, 2)], WHITE)
    b += [slab(1.9, 9.4, -1.05, 0, 3.62, 3.92, butter)] + grid(((1.92, -1.0), (9.38, -1.0)), 0, 7.46, 3.92, 1.0, "iron", "#b5604c") + grid(((1.95, 0), (1.95, -1.0)), 0, 1.0, 3.92, 1.0, "iron", "#b5604c") + grid(((9.35, -1.0), (9.35, 0)), 0, 1.0, 3.92, 1.0, "iron", "#b5604c") + [slab(8.6, 9.0, -1.2, -1.0, 1.6, 2.1, "#c45a7a", shape="bush")]
    b += [slab(0, .32, 4.0, 4.32, 1.3, 4.0, butter), slab(0, 1.4, 4.0, 6.2, 0, 1.3, coral, top="#8a5a4c"), on(((1.12, 6.2), (1.12, 4.0)), 0, 2.2, 1.3, 3.9, "#d9cfb8", out=.03, pattern="brick"), slab(0, 1.3, 6.1, 6.22, 1.3, 3.9, "#d9cfb8", pattern="brick")] + leaf(((1.08, 6.2), (1.08, 4.0)), .8, .95, 1.3, 3.35, "#5a3026", "#8a5a44", ((.25, .75, .35, .9),))
    b += [slab(-.32 * (k + 1), -.32 * k, 4.2, 6.0, 0, 1.3 * (7 - k) / 8, "#8a5a4c") for k in range(7)] + grid(((-2.2, 4.15), (0, 4.15)), 0, 2.2, .9, .8, "iron", "#3a2c2a") + clump(.2, 3.8, .7, .6, "#c43a5a", "#6d8c44", base=1.5)
    b += [q for k in range(6) for q in clump(-3.4 + .02 * k, 4.6 + .95 * k, 1.2, 2.2, "#3f6a2e", "#4d7a36")] + cypress(.6, .9, 1.2, 2.3, ("#7aa03c", "#8ab044", "#6d9034")) + clump(-.8, 1.2, 1.3, .9, "#8a9a70", "#9aa87c") + clump(.9, -.9, 1.2, .8, "#7a9a40", "#8aa84c") + clump(2.6, -1.0, 1.2, .8, "#7a9a40", "#8aa84c") + [q for k in range(5) for q in clump(4.2 + 1.2 * k, -.7, .5, .35, "#7a9a40")]
    b += [q for p, z in (((-12.4, -3.3), (-6.7, -3.3)),) for q in lane(p, z, "pales", "#6f342c", "#6f342c", ("#c9c4bc", .2), 1.25, 2.8, "#6f342c", wide=.14)] + lane((-2.2, -3.4), (.8, -4.2), "pales", "#6f342c", "#6f342c", ("#c9c4bc", .2), 1.2, 3.0, "#6f342c", wide=.14) + lane((1.0, -4.2), (12.0, -4.2), "pales", "#5a463c", None, None, 1.2, 2.8) + [slab(-6.4, -1.4, -4.4, 3.8, 0, .05, "#b5988a")]
    sep("440049998", "Kremowy dom z szerokim balkonem, ul. Orla 3", "a cream house on a coral base under red corrugated sheet: a balcony almost as wide as the gable looks to the street, a white brick chimney as broad as a door rises beside the dormer on the left, under which steps climb to a porch faced with white brick; brown-red pales.",
        [22.9605752, 53.8459861], 10.1, 9.5, colors(butter, red, WHITE, coral, chimney="#dcd5c4"), 4.3, b, cap=[1.3, 9.9, .2, 9.3], low=[(-1, 1.08, -1, 3.98, 0), (-1, 1.38, 3.98, 6.18, 0)], seen="the front and the left side with the porch")
    # the house with the portico
    bare, brick, steel, tilec, wood = "#b3ab9c", "#b0533c", "#6d7f92", "#c9a87a", "#9a5f34"
    F, P, G, L, W, R = wall(4.7, 0, 2.5), wall(8.3, .5, 7.2), wall(8.3, -1.2, 7.2), ((2.5, 2.4), (2.5, 0)), ((0, 7.5), (0, 2.4)), ((15.45, 1.7), (15.45, 0))
    b = [slab(2.5, 7.2, 0, 8.2, 3.0, 6.7, bare), slab(7.2, 15.5, .5, 8.2, 3.0, 6.7, bare), slab(0, 2.5, 2.4, 7.5, 3.0, 6.7, bare)] + saddle(2.5, 15.5, 0, 4.1, 8.2, 6.75, 10.4, 6.75, 6.6, bare, steel, .6, (.0, .35)) + [sheet(-.5, 2.5, 2.0, 7.9, 6.4, 8.9, steel, axis="t", over=0), wedge(0, 2.5, 2.4, 7.5, 6.6, 6.75, 8.8, bare, axis="t"), slab(1.95, 7.2, -.68, -.5, 6.1, 6.3, "#7a4036")]
    b += [q for ln, n in ((F, 4.7), (P, 8.3), (L, 2.4), (W, 5.1)) for q in [on(ln, 0, n, .5, 3.4, brick, out=.02, pattern="brick")]] + foot((F, L, W), .5, "#8f9296")
    b += [q for s, y0, y1 in ((2.45, 4.3, 5.75), (2.45, 1.25, 2.7)) for q in arched(F, s, 1.45, y0, y1, WHITE, "#6d7a84", 2, .72)] + [on(F, 1.6, 3.3, 1.1, 1.22, "#8a4030", out=.1)]
    b += [body([(7.9, 6.5), (15.4, 6.5), (11.65, 10.55)], .5, 5.0, bare), pitch(7.1, 5.75, 11.65, 10.7, -2.1, 5.0, steel, .15), pitch(11.65, 10.7, 16.2, 5.75, -2.1, 5.0, steel, .15), pitch(7.2, 5.7, 11.65, 10.55, -2.1, .4, "#7a3a30", .1), pitch(11.65, 10.55, 16.1, 5.7, -2.1, .4, "#7a3a30", .1)]
    b += lit(P, [(2.5, 1.65, 4.15, 6.0, 2), (6.65, 1.8, 4.15, 5.95, 2)], WHITE, glass="#6d7a84") + lit(P, [(3.1, 1.15, 7.0, 8.5, 1), (6.2, .8, 7.0, 8.9, 1)], "#6a3a2c") + [on(P, 1.65, 3.45, .3, 2.3, wood, out=.04)] + arched(P, 2.55, 1.85, .3, 2.85, wood, "#8a7a64", 2, .55, out=.05) + [q for s in (2.1, 3.0) for q in [on(P, s - .28, s + .28, .45, 1.2, "#83502a", out=.09)]] + arched(P, 7.2, 1.5, 1.25, 2.75, WHITE, "#6d7a84", 2, .72)
    b += [slab(7.2, 15.6, -1.3, .5, 0, .42, tilec), slab(7.6, 15.9, -1.3, .5, 2.95, 3.45, tilec), prism([(10.3, -2.0), (14.0, -2.0), (14.5, -1.3), (9.8, -1.3)], 2.95, 3.45, tilec), slab(7.9, 15.7, -1.25, .5, 6.45, 6.85, bare), slab(7.8, 15.8, -1.32, -1.24, 6.5, 6.8, tilec)]
    b += [prism([(round(t + .2 * cos(pi * k / 5), 3), round(-.95 + .2 * sin(pi * k / 5), 3)) for k in range(10)], .42, 2.95, "#c4bdb0") for t in (8.7, 11.75, 12.35)] + [prism([(round(t + .17 * cos(pi * k / 5), 3), round(-.95 + .17 * sin(pi * k / 5), 3)) for k in range(10)], 3.45, 6.45, "#c4bdb0") for t in (10.5, 14.0)] + [slab(7.25, 7.85, -1.2, .5, .42, 6.5, bare), slab(15.0, 15.5, -1.2, .5, .42, 6.5, bare)]
    b += [q for a, z in ((7.85, 11.7), (12.4, 15.1)) for m, w in [((a + z) / 2, (z - a) / 2)] for q in [slab(a, z, -1.2, -1.0, 2.75, 2.95, bare)] + [face(G, ring([(e - 7.2, 2.95), (e - 7.2 + s * .75, 2.95), (e - 7.2 + s * .3, 2.55), (e - 7.2, 2.15)]), bare, out=0, near=-.2) for e, s in ((a, 1), (z, -1))]]
    b += grid(((7.9, -1.25), (9.8, -1.25)), 0, 1.9, 3.45, 1.0, "iron", "#8a3a30") + trellis(((7.9, -1.25), (9.8, -1.25)), 0, 1.9, 3.55, 4.4, .3, "#a5635a", .03) + [q for p, z in (((9.8, -1.27), (10.3, -1.95)), ((10.3, -1.95), (14.0, -1.95)), ((14.0, -1.95), (14.5, -1.27)), ((14.5, -1.25), (15.7, -1.25))) for q in [on((p, z), 0, ((z[0] - p[0]) ** 2 + (z[1] - p[1]) ** 2) ** .5, y, y + .06, "#8a3a30", out=.03, near=-.03) for y in (3.6, 4.0, 4.4)]] + [on(G, .7, 8.0, y, y + .06, "#8a3a30", out=.1, near=.04) for y in (7.2, 7.75)] + posts((8.0, 10.5, 13.0, 15.1), -1.27, 6.85, 7.8, "#8a3a30", .06)
    b += [q for t, w, h, c in ((10.9, .9, .6, "#c4323a"), (12.2, 1.2, .55, "#d04a5a"), (13.3, 1.0, .7, "#c4323a")) for q in clump(t, -1.75, w, h, c, "#5f8a3c", base=3.5)] + [q for t in (9.2, 11.4, 14.4) for q in (slab(t - .3, t + .3, -1.75, -1.35, 0, .55, "#8a4a34"), *clump(t, -1.5, 1.1, 1.1, "#6d9a44", "#7fa850", base=.5))] + clump(10.2, -1.6, 1.0, .5, "#c4324a", "#6d8c44", base=.1)
    b += [slab(15.5, 19.4, 1.7, 8.0, 0, 3.0, bare), slab(15.45, 19.55, 1.6, 8.05, 3.0, 3.15, "#8f8a80")] + grid(((15.5, 1.68), (19.4, 1.68)), 0, 3.9, 3.15, .95, "iron", "#2f3032") + gate_panel(wall(3.9, 1.7, 15.5), .5, 3.4, 2.4, "#5a4a40", "#3f342c") + [slab(7.12, 7.26, -.18, -.04, .1, 6.4, "#6d7f92")] + lit(W, [(2.6, 1.2, 4.3, 5.6, 2), (2.6, 1.2, 1.3, 2.6, 2)], WHITE)
    b += lane((-1.5, -4.1), (19.0, -3.6), "iron", "#2a2b2d", None, None, 1.4, 2.8) + bows((-1.5, -4.1), (19.0, -3.6), "#2a2b2d", gap=2.8, low=.9, high=1.15, rise=.25, two=False) + clump(4.2, -1.0, 2.2, .9, "#7a9a48", "#d8d0b0") + [slab(7.2, 18.8, -3.5, -1.4, 0, .05, "#a59a92")]
    sep("440049759", "Dom z portykiem na dwóch piętrach, ul. Orla", "a house of red brick below and bare render above, never finished on purpose or for want of time: a portico of short white columns with flat arches carries a balcony that bows out in the middle and an open attic above it under a steep gable lined with red boards; arched windows, a double oak door, geraniums and oleanders in tubs, black iron pales.",
        [22.9602690, 53.8459764], 19.5, 9.8, colors(bare, steel, WHITE, "#8f9296"), 3.0, b, cap=[2.8, 15.2, .8, 7.9], low=[(-1, 2.48, -1, 2.38, 0), (15.52, 21, -1, 1.68, 0), (7.22, 15.48, -1, .48, 0)], seen="the front and its left wing")
    # the white house on the corner
    snow, ink, silver = "#eeefee", "#33404e", "#a5afb6"
    F, G, R, C = wall(14.2, 0, 4.1), wall(4.1, 1.9), ((18.3, 0), (18.3, 2.8)), ((18.3, 2.8), (19.7, 4.3))
    b = [body([(4.1, 3.3), (13.0, 3.3), (8.55, 7.9)], 0, 8.4, snow), pitch(3.4, 2.7, 8.55, 8.05, -1.7, 8.8, silver, .14), pitch(8.55, 8.05, 13.7, 2.7, -1.7, 8.8, silver, .14), pitch(3.3, 2.5, 8.55, 7.95, -1.78, -1.68, ink, .3), pitch(8.55, 7.95, 13.8, 2.5, -1.78, -1.68, ink, .3), pitch(3.5, 2.68, 8.55, 7.93, -1.66, 0, "#d9dcdd", .1), pitch(8.55, 7.93, 13.6, 2.68, -1.66, 0, "#d9dcdd", .1)]
    b += [tent([(12.6, -.75), (18.9, -.75), (20.7, 4.3), (14.4, 10.4), (12.6, 9.0)], [(12.0, 4.0), (15.2, 4.1)], 2.95, 7.3, silver, "#d9dcdd"), slab(13.6, 18.9, -.85, -.75, 2.8, 3.05, ink), on(((18.95, -.78), (20.75, 4.3)), 0, 5.35, 2.8, 3.05, ink, out=.05, near=-.05)]
    b += lit(F, [(3.4, 1.55, 3.85, 5.3, 2), (5.65, .75, 3.2, 5.0, 1), (12.45, 1.35, .75, 2.2, 2), (2.25, .7, .9, 2.05, 1)], WHITE) + leaf(F, 5.95, 1.0, .1, 2.05, "#f4f4f2", "#d9dcdd") + lit(F, [(5.2, .32, .15, 2.05, 1), (6.7, .32, .15, 2.05, 1)], WHITE) + [on(F, 5.7, 6.2, 1.3, 1.8, "#c9b89a", out=.12)]
    b += [slab(4.9, 12.6, -1.75, 0, 2.4, 2.75, snow), slab(4.8, 12.7, -1.85, .0, 2.75, 2.85, "#d9dcdd"), slab(4.3, 12.8, -2.0, 0, 0, .18, "#3a3d40")] + [prism([(round(t + .2 * cos(pi * k / 6), 3), round(-1.55 + .2 * sin(pi * k / 6), 3)) for k in range(12)], .18, 2.4, snow) for t in (5.9, 8.7, 11.55)]
    b += [q for t in (6.7, 8.0, 9.6, 11.1) for q in clump(t, -1.35, .55, .35, "#d8b03c", "#7a5a30", base=1.75)] + [q for t, c in ((5.2, "#d8a0b0"), (6.6, "#c98aa0"), (7.6, "#d8a0b0")) for q in (slab(t - .35, t + .35, -2.4, -2.1, 0, .35, "#eeeeec"), *clump(t, -2.25, .8, .4, c, "#7a9a48", base=.3))] + clump(13.8, -1.0, 1.1, 1.0, "#3f6a34", "#4d7a3c") + clump(15.6, -1.0, 1.7, 1.0, "#c46a6a", "#7a9a48") + clump(18.6, -.8, 1.4, 1.1, "#d8c0a0", "#7a9a48")
    b += [slab(0, 4.1, 1.9, 7.9, 0, 3.35, snow), slab(-.08, 4.1, 1.8, 8.0, 3.35, 3.5, ink)] + gate_panel(G, .5, 3.5, 2.2, "#f2f2f0", "#d0d3d5") + [slab(18.34, 18.46, -.15, -.03, .1, 3.0, ink), slab(12.95, 13.07, -.18, -.06, .1, 2.9, ink)] + foot((F, R, C), .25, "#4a4d52") + lit(((19.7, 4.3), (14.0, 9.8)), [(2.2, 1.3, .75, 2.2, 2), (5.6, 1.3, .75, 2.2, 2)], WHITE)
    b += [face(wall(1, 0, t), [(0, 2.2), (.12, 2.2), (.12, 3.4), (0, 3.4)], ink, out=1.5, near=1.38) for t in (4.6, 12.7)]
    b += [q for p, z in (((3.6, -5.4), (12.4, -5.4)), ((12.5, -5.4), (23.0, -4.6))) for q in lane(p, z, "pales", "#a04634", "#3a3230", ("#8f8578", .3), 1.15, 2.2, "#3a3230", wide=.12)]
    sep("440049632", "Biały dom ze szczytem na kolumnach, ul. Orla", "a white house whose gable comes far forward over a porch on three round columns with hanging baskets of yellow flowers; a silver corrugated roof with dark edges, a hipped wing on the right with a slanting corner, a low garage on the left, scalloped red pales along the street.",
        [22.9600205, 53.8460723], 19.7, 9.8, colors(snow, silver, WHITE, "#4a4d52"), 3.2, b, cap=[4.4, 18.0, .3, 7.9], low=[(-1, 4.08, -1, 1.88, 0), (18.32, 21, -1, 2.78, 0)], seen="the front and the slanting corner")
    # the long blind building
    chalk, split = "#d6ccb6", ("#a58c6c", "#b59a78", "#947a5c", "#c0a684")
    F, R, L = wall(5.6), side(5.6, 14.9), left(14.9)
    b = grained([body([(0, 3.9), (5.6, 3.9), (5.6, 5.35), (4.9, 5.35), (0, 4.2)], 0, 14.9, chalk), pitch(-.1, 4.15, 5.6, 5.3, .12, 15.0, "#8a8274", .1)], chalk, "brick") + rubble(F, .4, 5.58, 2.5, 4.05, "#8a7356", split, size=.26, out=.05) + rubble(R, .02, 14.8, 2.55, 4.4, "#8a7356", split, size=.27, out=.05)
    b += [on(F, 2.45, 3.25, 2.7, 4.2, "#6a5a48", out=.07), on(F, 2.58, 3.12, 2.82, 4.08, "#4a4038", out=.085)] + stack(4.7, 6.5, 4.6, 5.95, "#d0c4a8", 1.1, .7, pattern="brick") + stack(4.7, 10.5, 4.6, 5.75, "#d0c4a8", .8, .7, pattern="brick") + foot((F, R, L), .2, "#8a8070")
    b += [on(R, 9.0 + .3 * k, 9.06 + .3 * k, .1, 2.3, "#6a5a4a", out=.3, near=.24) for k in (0, 3)] + [on(R, 9.0, 9.96, y, y + .06, "#6a5a4a", out=.3, near=.24) for y in (.5, 1.0, 1.5, 2.0)]
    b += [slab(6.6, 6.75, d, d + .15, 0, .8, "#6d5444") for d in (3.5, 5.0, 6.5, 8.0)] + [q for d in (3.5, 5.0, 6.5, 8.0) for y in (.7, 1.35, 2.0) for q in clump(6.7, d, 1.25, .8, "#6d9a34", "#7faa40", base=y)] + lane((-3.0, -3.2), (6.8, -3.2), "boards", "#5a4238", None, None, 1.15, 2.6) + lane((7.0, -3.2), (8.8, -3.2), "pales", "#6a3428", None, None, .95, 1.8)
    sep("440049979", "Długi ślepy budynek z łupanej cegły, ul. Orla", "a long building without windows, one end to the street: white brick with a broad belt of rough split brick the colour of honey, a single tall narrow opening under the slanting parapet, two brick chimneys; topiary cut in shelves stands beside it.",
        [22.9598618, 53.8462814], 5.6, 15.0, colors(chalk, "#8a8274", WHITE, "#8a8070", chimney="#d0c4a8"), 3.9, b, cap=[.15, 5.4, .15, 14.7], walls="brick", seen="the end to the street and the long right wall")
    # the outbuilding of rough render
    coarse, ash, whiteb = "#a59a84", "#8f8c84", "#d5cbb8"
    F, L, A, B = wall(5.0, 0, 2.2), ((2.2, 5.6), (2.2, 0)), ((0, 12.0), (0, 5.6)), ((0, 5.56), (2.2, 5.56))
    b = [wedge(2.2, 7.2, 0, 12.0, 3.0, 4.5, 3.35, coarse, axis="t"), sheet(2.2, 7.2, 0, 12.0, 4.5, 3.35, "#6d675c", axis="t", over=.18, thick=.1)] + [on(F, 0, 5.0, 0, 2.05, ash, out=.02)] + blockwork(F, 0, 5.0, 0, 2.05, "#6d6a64", .25, .5, .03) + [face(F, [(.01, 2.05), (4.99, 2.05), (4.99, 3.36), (.01, 4.5)], whiteb, out=.02, pattern="brick")]
    b += [wedge(0, 2.2, 5.56, 12.0, 1.9, 2.45, 3.05, "#c9c2b0", axis="t"), sheet(0, 2.2, 5.6, 12.0, 2.45, 3.05, "#7a7468", axis="t", over=.25, thick=.1)] + [on(B, .05, 1.5, .1, 2.35, "#efeeea", out=.04), on(B, .2, 1.35, .15, 2.2, "#8a4438", out=.055, near=.03)] + lit(A, [(1.4, .6, .9, 1.7, 1), (4.6, .8, .9, 1.7, 1)], "#8a5a44", glass="#3f3c38") + [on(L, .6, 1.0, .5, 1.6, "#5a4a3c", out=.03)]
    b += stack(3.0, 7.6, 4.2, 5.3, "#9a9488", .6, .6) + stack(3.4, 10.6, 4.1, 5.0, "#9a9488", .6, .6) + [q for t, d, w, h, c in ((1.4, -1.2, 1.8, 1.0, "#a5a050"), (4.4, -1.0, 2.2, .9, "#b0a56a"), (6.6, -1.4, 1.6, 1.0, "#8f9a50"), (-1.6, 3.0, 2.0, 1.3, "#c9b03c"), (-2.4, 5.5, 2.0, 1.4, "#a5a83c"), (.6, 3.6, 1.4, 1.1, "#c9b03c")) for q in clump(t, d, w, h, c, "#7a8c44")] + lane((-1.0, -4.0), (8.6, -4.0), "pales", "#a08a70", None, None, 1.05, 2.4)
    sep("440050013", "Szara oficyna w chwastach, ul. Orla", "a long outbuilding with one end to the street: grey concrete blocks below, white brick above them, the long wall in coarse render; a lower lean-to with a dark red door and golden rod growing before it, a leaning fence of weathered pales.",
        [22.9597402, 53.8461851], 7.2, 12.0, colors(coarse, "#6d675c", WHITE, "#8f8c84", chimney="#9a9488"), 3.0, b, cap=[2.4, 7.0, .2, 11.8], low=[(-1, 2.18, -1, 5.58, 0), (0, 2.18, 5.62, 12.0, 2.0)], seen="the end to the street and the left wall")


def milkowa(street):
    """Miłkowa, a cul-de-sac of houses of the seventies and eighties. Numbers 3, 4 and 9 stand behind hedges and trees."""
    sep = houses(street("ulica Miłkowa", "2024-08"))
    # 7
    frost, umber, slate, bark = "#eceae5", "#7d6555", "#9a9382", "#4a3428"
    F, N, L, R, E = wall(8.2), wall(3.35, 1.6), ((0, 10.0), (0, 1.6)), ((8.2, 0), (8.2, 5.9)), ((9.5, 6.0), (9.5, 10.0))
    b = [body([(0, 4.2), (8.2, 4.2), (8.2, 5.05), (4.6, 8.35), (0, 4.4)], 0, 10.0, frost), pitch(-.6, 3.95, 4.6, 8.42, -.12, 10.3, slate, .13), pitch(4.6, 8.42, 8.75, 4.62, -.12, 10.3, slate, .13), pitch(-.62, 3.83, 4.6, 8.3, -.2, -.1, "#a9bccb", .26), pitch(4.6, 8.3, 8.77, 4.5, -.2, -.1, "#a9bccb", .26), slab(-.6, 3.35, 0, 1.6, 3.72, 4.25, frost), slab(3.35, 3.9, 0, 1.6, 0, 4.25, frost), slab(0, .25, .02, .27, 1.3, 3.8, frost)]
    b += [slab(-.3, 3.35, 0, 1.6, 0, 1.32, umber, top="#c4bdb2"), wedge(-1.5, -.3, .2, 1.5, .0, .1, 1.32, "#5a463c", axis="t")] + foot((F, L, R), 1.32, umber) + lit(N, [(2.05, 1.9, 2.2, 3.55, 3)], bark) + leaf(N, 2.95, .65, 1.4, 3.55, bark, bark, ((.2, .8, .45, .92),)) + [on(N, .05, 2.4, 1.35, 2.1, frost, out=.02)]
    b += lit(F, [(5.52, 1.1, 2.2, 3.6, 1), (3.97, 1.75, 5.15, 6.25, 2)], bark, sill="#c9c4ba") + lit(F, [(4.28, .5, 7.15, 7.65, 1)], bark) + lit(F, [(5.9, 1.1, .25, 1.0, 1)], WHITE) + lit(L, [(1.45, 1.7, 2.1, 3.7, 1), (4.8, 1.5, 2.1, 3.7, 2)], bark) + lit(L, [(.95, 1.2, .3, .95, 1)], "#5a463c") + lit(R, [(3.0, 1.4, 2.2, 3.6, 2)], bark)
    b += [slab(.3, .45, 4.9, 10.1, 4.6, 6.0, frost), wedge(.3, 3.0, 4.9, 5.05, 4.5, 6.0, 7.0, frost, axis="t"), wedge(.3, 3.0, 9.95, 10.1, 4.5, 6.0, 7.0, frost, axis="t"), sheet(.3, 3.6, 4.9, 10.1, 6.0, 7.55, slate, axis="t", over=.2)] + lit(((.3, 10.1), (.3, 4.9)), [(3.4, 1.0, 4.95, 5.85, 1), (1.6, 1.0, 4.95, 5.85, 1)], bark) + [slab(8.2, 9.5, 5.95, 10.0, 0, 3.4, frost), sheet(8.2, 9.5, 5.95, 10.0, 4.0, 3.4, slate, axis="t", over=.15)] + lit(E, [(2.0, 1.2, 1.9, 3.1, 2)], bark)
    b += stack(4.9, 7.4, 8.0, 9.2, frost, .8, .6) + [slab(-.12, 0, -.14, -.02, .1, 4.1, "#c9d3da"), slab(8.2, 8.32, -.14, -.02, .1, 4.9, "#c9d3da"), slab(-.72, -.6, -.1, 10.2, 3.75, 3.95, "#c9d3da")] + [q for k in range(6) for q in clump(1.0 + 1.0 * k, -.8, .7, .7, "#5f9a34", "#6da83c")] + [slab(-.9, -.2, -1.2, -.7, .4, .8, "#2f2c2a"), slab(-.6, -.5, -1.0, -.9, 0, .4, "#2f2c2a")]
    b += lane((-6.4, -4.3), (-1.9, -4.6), "iron", "#3a2c28", None, ("#a59c92", .2), 1.25, 4.4) + lane((-1.7, -4.6), (11.4, -4.6), "pales", "#4a342c", None, ("#a59c92", .18), 1.15, 2.6) + [slab(-6.2, -1.9, -4.2, 9.5, 0, .05, "#b5b0a6")] + clump(11.8, -2.4, 3.6, 3.0, "#a5b85c", "#8fa84c")
    sep("440050150", "Biały dom z podcieniem w narożniku, ul. Miłkowa 7", "a white house on a brown base with its gable to the street: a corner is cut out for a deep loggia with a long brown window and a door, the slope of grey tiles is edged with pale blue sheet, a long flat dormer with two windows looks to the drive; dark brown pales and a drive of gravel.",
        [22.9726961, 53.8337534], 9.5, 10.0, colors(frost, slate, bark, umber, chimney=frost), 4.2, b, cap=[.3, 8.0, 1.8, 9.8], low=[(-1, 3.88, -1, 1.58, 0), (8.22, 11, -1, 5.93, 0)], seen="the front and the left side")
    # 5
    linen, mocha, coffee, pitchc, band = "#e9ddd0", "#b89a80", "#4f3730", "#4a4340", "#c9a57c"
    F, G, A, S, R, C = wall(7.1), wall(4.6, 1.95, 7.1), wall(4.4, -1.8, .35), ((7.1, 0), (7.1, 1.95)), ((11.7, 2.0), (11.7, 13.0)), ((4.75, -1.8), (4.75, 0))
    b = [slab(0, 7.1, 0, 9.3, 2.5, 5.2, linen), slab(2.6, 7.1, 9.3, 12.9, 2.5, 5.2, linen), slab(7.1, 11.7, 1.95, 13.0, 1.2, 6.45, linen), body([(0, 5.15), (7.1, 5.15), (7.1, 8.55), (0, 5.6)], 0, 9.3, linen), body([(2.6, 5.15), (7.1, 5.15), (7.1, 8.55), (2.6, 6.68)], 9.3, 12.9, linen), body([(7.1, 6.4), (11.7, 6.4), (11.7, 6.85), (7.1, 8.45)], 1.95, 13.0, linen)]
    b += [pitch(-.95, 5.15, 7.3, 8.72, -1.05, 13.2, pitchc, .18), pitch(6.9, 8.6, 12.4, 6.62, .85, 13.3, pitchc, .18)] + [on(F, 0, 7.1, .02, 2.5, mocha, out=.02), on(S, 0, 1.95, .02, 2.5, mocha, out=.02), on(G, 0, 4.6, .02, 1.25, mocha, out=.02), on(R, 0, 11, .02, 1.2, mocha, out=.02), on(G, .02, 4.58, 1.3, 4.0, coffee, out=.03, pattern="brick")]
    b += [slab(.35, 4.75, -1.8, 0, 0, 2.35, mocha), slab(.15, 4.95, -2.0, 0, 2.32, 2.5, pitchc)] + grid(((.25, -1.9), (4.85, -1.9)), 0, 4.6, 2.5, 1.05, "iron", "#c4c9cc") + grid(((.28, 0), (.28, -1.9)), 0, 1.9, 2.5, 1.05, "iron", "#c4c9cc") + grid(((4.82, -1.9), (4.82, 0)), 0, 1.9, 2.5, 1.05, "iron", "#c4c9cc")
    b += lit(A, [(2.15, 1.75, .75, 2.0, 3)], WHITE) + leaf(A, 3.4, .82, .12, 2.0, "#f2f2f0", WHITE, ((.12, .38, .3, .95),)) + lit(C, [(.8, .6, .75, 2.0, 1)], WHITE) + lit(F, [(2.05, 1.7, 3.4, 4.7, 2), (5.53, .65, 3.35, 4.7, 1), (5.53, 1.05, 5.8, 6.3, 2), (5.53, .68, .7, 2.05, 1)], WHITE, glass="#7a8288") + leaf(F, 3.25, .7, 2.55, 4.7, "#8a9298", WHITE)
    b += leaf(G, .8, .9, 1.35, 3.35, "#f2f2f0", WHITE, ((.6, .85, .3, .92),)) + lit(G, [(2.8, 1.85, 2.1, 3.45, 2)], WHITE, glass="#7a8288") + lit(G, [(1.55, 1.0, 6.85, 7.3, 2)], "#6a5a50") + lit(G, [(2.75, 1.75, 4.65, 6.1, 2)], WHITE, glass="#7a8288") + leaf(G, 1.4, .75, 4.3, 6.1, "#5a6268", WHITE) + lit(G, [(3.0, 1.0, .35, .85, 2)], WHITE)
    b += [slab(7.12, 11.9, .75, 1.95, 3.98, 4.18, pitchc)] + grid(((7.15, .82), (11.85, .82)), 0, 4.7, 4.18, 1.0, "iron", "#c4c9cc") + grid(((11.82, .82), (11.82, 1.95)), 0, 1.1, 4.18, 1.0, "iron", "#c4c9cc") + steps(7.2, 9.0, -1.1, 1.1, 1.3, 8, "#b5aea6", "#a59a8c") + [slab(7.2, 9.3, 1.1, 1.95, 0, 1.3, mocha, top="#b5aea6")]
    b += [on(R, .02, 10.98, 1.95, 3.85, band, out=.015)] + [on(R, .02, 10.98, y, y + .07, linen, out=.03) for y in (2.0, 2.3, 3.35, 3.65)] + [q for s in (3.4, 8.6) for q in (face(R, [(s - .75, 2.95), (s, 1.9), (s + .75, 2.95), (s, 4.05)], linen, out=.04), on(R, s - .14, s + .14, 2.8, 3.1, "#3a3a3c", out=.055))] + lit(R, [(1.5, 1.2, .25, .8, 1), (5.9, 1.2, .25, .8, 1), (9.4, 1.1, .25, .8, 1)], WHITE)
    b += [slab(11.62, 11.74, 1.8, 1.93, .1, 6.6, pitchc)] + stack(6.0, 7.2, 8.0, 9.5, mocha, .8, .6) + lit(left(9.3), [(3.0, 1.3, 3.3, 4.7, 2), (6.6, 1.3, 3.3, 4.7, 2)], WHITE) + clump(7.0, -1.2, 1.5, .8, "#c45a9a", "#7a9a48") + clump(9.6, -1.0, .7, .6, "#c4323a", "#5f8a3c") + [prism([(round(6.2 + .55 * cos(pi * k / 6), 3), round(-1.0 + .35 * sin(pi * k / 6), 3)) for k in range(12)], 0, .28, "#2f7a5c"), slab(4.9, 5.6, -1.2, -.4, .35, .45, "#3a2f2a")]
    b += lane((-6.0, -5.0), (7.2, -4.7), "iron", "#4a4038", "#d9d2c6", None, 1.15, 3.3, "#c9c2b6", wide=.45) + gate((7.7, -4.5), (11.2, -4.0), 1.1, "#3a332e") + [slab(7.4, 14.4, -4.0, 12.0, 0, .05, "#8f8780")]
    sep("440050187", "Dom w dwóch połowach z rombami na ścianie, ul. Miłkowa 5", "a house in two halves under two unlike dark slopes: the left one is cream over beige with a low porch carrying a balcony, the right one stands back and shows dark brown brick beside its door up a flight of steps; the wide right wall has a band of tan plaster with stripes and two white diamonds.",
        [22.9724757, 53.8336225], 11.7, 13.0, colors(linen, pitchc, WHITE, mocha), 2.4, b, cap=[.2, 11.5, 2.1, 9.0], low=[(7.12, 13, -1, 1.93, 0), (-1, 2.58, 9.32, 14, 0)], seen="the front and the right wall")
    # 6
    dun, claret, rail = "#a89e8e", "#7a2f36", "#7d4438"
    F, L, R = wall(9.1), left(9.4), side(9.1, 9.4)
    b = saddle(0, 9.1, 0, 4.7, 9.4, 5.3, 9.0, 5.3, 4.9, dun, claret, .6, (.35, .75)) + foot((F, L, R), 1.15, "#8a7a6c") + [slab(-.4, 9.9, -.72, -.62, 4.75, 4.95, "#3a2c2a"), slab(-.3, -.2, 0, 4.7, 5.2, 5.3, "#4a5460")]
    b += lit(F, [(2.55, 2.1, 2.3, 3.85, 2), (6.89, 1.85, 2.3, 3.85, 2)], WHITE, sill=rail) + leaf(F, 4.0, .9, 1.25, 3.85, "#f0f0ee", WHITE, ((.12, .88, .42, .95),)) + lit(F, [(2.19, .92, 4.35, 4.95, 1), (7.02, .9, 4.35, 4.95, 1)], "#d9d2c4") + lit(L, [(5.5, 1.35, 5.1, 6.75, 2), (2.6, 1.3, 2.3, 3.7, 2)], WHITE) + lit(R, [(4.7, 1.2, 5.2, 6.6, 2), (3.0, 1.3, 2.3, 3.7, 2)], WHITE)
    b += [slab(1.2, 4.9, -1.4, 0, .95, 1.2, "#c4bcb0"), slab(1.4, 4.7, -1.3, 0, 0, .95, "#7a6c60")] + grid(((1.22, -1.36), (4.9, -1.36)), 0, 3.68, 1.2, 1.1, "iron", rail) + grid(((1.25, 0), (1.25, -1.36)), 0, 1.36, 1.2, 1.1, "iron", rail) + flight(7.4, 4.9, 0, 1.2, -1.4, -.2, "#c4bcb0", 7, rail) + pots(1.9, 2.6, -1.3, 2.3, 1, "#8a9a50", "#c4a0a0") + pots(4.0, 4.5, -1.3, 2.3, 1, "#8a9a50", "#c4a0a0")
    b += [slab(-1.0, 0, 7.8, 9.6, 4.1, 4.3, "#4a4038")] + grid(((-.95, 9.6), (-.95, 7.8)), 0, 1.8, 4.3, 1.0, "iron", "#3a3230") + grid(((-.98, 7.85), (0, 7.85)), 0, .98, 4.3, 1.0, "iron", "#3a3230") + stack(4.8, 4.3, 8.4, 10.1, "#a0503c", .6, .6, pattern="brick") + [slab(-.1, .02, -.14, -.02, .1, 4.9, "#3a2c2a"), slab(9.08, 9.2, -.14, -.02, .1, 4.9, "#3a2c2a")]
    b += [q for t, w, h in ((2.6, 3.0, 1.5), (5.4, 3.2, 1.35), (8.0, 2.8, 1.2)) for q in clump(t, -2.7, w, h, "#6d9a3c", "#7fa84a")] + clump(.2, -2.2, 2.2, 2.0, "#7a8c4c", "#8a9a58") + cypress(-4.0, -3.2, 1.7, 2.6, ("#7aa83c", "#8ab84a", "#6d9834")) + lane((-1.6, -4.2), (10.6, -3.7), "iron", "#2f2c2c", None, ("#a09a92", .15), 1.35, 3.0) + gate((-5.4, -4.4), (-1.9, -4.2), 1.35, "#2f2c2c")
    b += [slab(-5.2, -5.1, 4.0, 4.1, 0, 2.2, "#e4e4e0"), tent([(-6.3, 2.9), (-4.0, 2.9), (-4.0, 5.2), (-6.3, 5.2)], [(-5.16, 4.05), (-5.14, 4.05)], 2.0, 2.7, "#d9dce4")]
    sep("440049875", "Szary dom ze schodkowym balkonem, ul. Miłkowa 6", "a small grey rendered house on a high base under a claret tile roof: the front door opens onto a balcony with a rust-coloured balustrade from which steps run down along the wall; two tiny attic windows under the eave, a balcony on the back corner, an umbrella in the orchard.",
        [22.9726266, 53.8335109], 9.1, 9.5, colors(dun, claret, WHITE, "#8a7a6c", chimney="#a0503c"), 4.9, b, cap=[.2, 8.9, .2, 9.2], seen="the front and the left gable")


DATES.update({
    "1085184696": (2015, 2019, "new house, its fence still being built in June 2019"),
    "440049914": (2005, 2011, "orange catalogue house with a dormer over its door"),
    "440049773": (2005, 2011, "cream catalogue house with a stone-faced entrance under a balcony"),
    "440049550": (2005, 2011, "cream house with a garage wing and a trussed gable"),
    "439564687": (1980, 1995, "long house over a veranda of arches"),
    "439564802": (1960, 1985, "small house under a steep roof, done up anew"),
    "629977970": (2010, 2017, "new house of white render and pale brick in two gabled wings"),
    "439564896": (1965, 1985, "mint house standing askew, its gable to the street"),
})


def pent(line, s0, y0, s1, y1, near, out, color, thick=.13):
    """One slope of a gabled roof over a wall of any bearing: it falls along `line` from (s0, y0) to (s1, y1) and runs from `near` inside the wall to `out` before it."""
    return face(line, ring([(s0, y0), (s1, y1), (s1, y1 + thick), (s0, y0 + thick)]), color, out=out, near=near)


def targowa(street):
    """The bend of Targowa by the river. Numbers 13 and 15 as in July 2012, numbers 11 and 17 as in June 2019; the newer houses opposite have no pictures."""
    sep = houses(street("ulica Targowa", "2019-06"))
    old = houses(street("ulica Targowa", "2012-07"))
    # 11
    snow, lead, ink = "#e9e8e3", "#6f6d6c", "#2c3036"
    F, A, W, S, P = wall(4.4, 0, 6.1), wall(6.1, 1.5), ((0, 8.3), (0, 1.5)), ((6.1, 1.5), (6.1, 0)), wall(5.9, 2.2, 10.5)
    b = saddle(0, 9.0, 1.5, 4.9, 8.3, 3.55, 7.2, 3.55, 3.3, lead, ink, .75, (.95, 0)) + [body([(6.1, 3.3), (16.4, 3.3), (16.4, 3.35), (9.6, 7.75), (6.1, 4.35)], 0, 14.6, lead), pitch(5.2, 3.45, 9.6, 7.85, -.85, 15.2, ink, .16), pitch(9.6, 7.85, 17.0, 3.0, -.85, 15.2, ink, .16)]
    b += [on(W, .02, 6.78, .02, 3.3, snow, out=.015), on(W, 0, 6.8, 3.28, 3.36, "#4a4b4e", out=.03)] + gate_panel(W, 2.05, 6.25, 2.45, "#3b4046", "#2a2d32") + lit(W, [(3.3, 2.35, 4.1, 5.35, 3)], ink, sill=ink, glass="#6d7a88") + [on(W, 3.22, 3.52, 6.2, 6.5, "#4a4b4e", out=.04), on(W, .4, 1.55, .1, 2.45, "#3a3d40", out=.03)]
    b += lit(A, [(1.85, 1.0, 1.65, 2.3, 1), (4.27, 1.0, 1.65, 2.3, 1)], ink, glass="#4d5a66") + lit(S, [(.75, .95, 1.1, 2.6, 1)], ink, glass="#4d5a66") + lit(F, [(1.4, 1.4, 1.1, 2.6, 2), (1.7, .7, 4.1, 5.25, 1), (3.2, .7, 4.1, 5.25, 1)], ink, glass="#6d7a88") + lit(P, [(2.0, 2.8, .15, 2.5, 3)], ink, glass="#6d7a88")
    b += posts((16.1,), .15, 0, 3.3, snow, .35) + [slab(10.5, 16.4, 0, 2.2, 0, .12, "#a5a29c"), slab(10.5, 16.4, 0, 2.2, 3.18, 3.32, snow)] + skylight(3.2, 2.9, (1.5, 3.7), (4.9, 7.35), "#9fb0ba", .75) + stack(5.4, 5.6, 6.6, 7.9, "#33363b", .6, .5) + [slab(t, t + .14, 4.0, 4.14, 6.4, 7.0, ink) for t in (6.0, 6.5, 7.0)] + [slab(-.14, 0, 1.3, 1.44, .1, 3.5, ink)]
    grey = "#a09c92"
    b += [q for p, z, y in (((-3.6, 5.2), (-3.6, 1.6), 1.6), ((-3.4, 1.2), (-2.6, -3.6), 1.5), ((-2.4, -3.8), (9.0, -6.6), .55)) for q in [on((p, z), 0, ((z[0] - p[0]) ** 2 + (z[1] - p[1]) ** 2) ** .5, -.1, y, grey, out=.12, near=-.12)]] + [slab(t - .3, t + .3, d - .25, d + .25, 0, 1.75, "#aba79c") for t, d in ((-2.4, -3.8), (1.4, -4.7), (5.2, -5.7), (9.0, -6.6))] + [slab(.6, 5.8, -3.0, -1.6, 0, .35, "#8a6a4c", shape="bush"), slab(-3.4, 0, 1.7, 6.8, 0, .04, "#c9b08a")]
    sep("1085184696", "Biało-grafitowy dom na zakręcie, ul. Targowa 11", "a new white house whose upper walls are painted dark grey, under graphite tiles: the garage gable looks to the road, a second gable to the bend, its long right slope reaching over a terrace on a post; the wall of grey concrete blocks around it is still being built and heaps of earth lie behind it.",
        [22.9763268, 53.8285186], 16.4, 15.8, colors(snow, ink, ink, "#8f8d88", chimney="#33363b"), 3.3, b, cap=[6.3, 13.9, .2, 14.4], low=[(-1, 6.08, -1, 1.48, 0), (10.52, 18, -1, 2.18, 0), (-1, 7.18, 8.32, 17, 0)], seen="the garage gable and the gable to the bend")
    # 13
    apricot, bordo, maple, dusk = "#dc9a68", "#6d2f38", "#b5713c", "#4a2a26"
    F, G, R = wall(9.0, 0, .9), wall(3.6, .5, 9.9), ((13.5, .6), (13.5, 8.5))
    b = saddle(.9, 9.9, 0, 4.5, 9.1, 3.55, 7.9, 3.55, 3.2, apricot, bordo, .6, (.7, .35)) + saddle(9.9, 13.5, .55, 4.5, 8.5, 3.45, 6.95, 3.45, 3.1, apricot, bordo, .55, (-.03, .6)) + gablet(4.45, 7.65, -.1, 4.0, 3.4, 5.6, 7.25, apricot, bordo, over=.6, out=1.1)
    b += [slab(4.3, 7.75, -.85, 0, 3.05, 3.3, apricot)] + basketrail(4.35, 7.7, -.8, 0, 3.3, "#2a2826", .95) + lit(wall(3.2, -.1, 4.45), [(1.35, 1.5, 3.45, 5.5, 2)], dusk) + [q for t in (4.5, 6.4) for q in (slab(t, t + .7, -.95, -.75, 3.95, 4.15, "#8a4a34"), *clump(t + .35, -.85, .8, .35, "#c4323a", "#6d8c44", base=4.1))]
    b += leaf(F, 4.55, 1.05, .3, 2.5, dusk, dusk, ((.4, .6, .3, .85),)) + lit(F, [(6.9, .98, 1.2, 2.65, 1), (2.1, 1.1, 1.2, 2.6, 2)], dusk, sill=dusk) + pots(7.35, 8.3, -.15, 1.0, 1, "#c4323a") + gate_panel(G, .85, 3.05, 2.1, "#4d302a", "#38211d", 6) + foot((F, G, R), .35, dusk) + [slab(4.6, 6.3, -1.3, 0, 0, .28, "#b5aea4"), slab(11.85, 12.05, .3, .5, 2.45, 2.7, "#3a3632")]
    b += lit(R, [(4.0, .8, 1.0, 2.35, 1), (4.0, .9, 4.0, 5.3, 1)], dusk) + stack(9.2, 3.6, 7.0, 9.2, "#6d5048", 1.0, .7, pattern="brick") + stack(5.6, 5.4, 7.2, 8.6, "#6d5048", .8, .6, pattern="brick") + skylight(8.6, 1.4, (0, 3.6), (4.5, 7.95)) + skylight(11.7, 1.9, (.55, 3.5), (4.5, 7.0)) + [slab(9.85, 9.97, .3, .42, .1, 3.3, bordo), slab(13.4, 13.52, .3, .42, .1, 3.3, bordo), slab(0, 1.0, 3.6, 6.4, 0, 2.7, apricot), sheet(-.1, 1.0, 3.3, 6.7, 2.7, 3.5, bordo, axis="t", over=.1)]
    b += lane((-1.6, -4.6), (14.6, -4.0), "iron", "#252424", None, None, 1.35, 2.6) + bows((-1.6, -4.6), (14.6, -4.0), "#252424", gap=2.6, low=.9, high=1.1, rise=.22, two=False)
    old("440049914", "Pomarańczowy dom z lukarną nad drzwiami, ul. Targowa 13", "an orange house under claret tiles: a gabled dormer lined with maple boards opens onto a small balcony with a bellied iron balustrade and geraniums over the front door, the garage has its own lower roof on the right; a wavy fence of black pales with spear heads.",
        [22.9764938, 53.8283151], 13.5, 9.1, colors(apricot, bordo, dusk, dusk, chimney="#6d5048"), 3.2, b, cap=[1.1, 9.7, .2, 8.9], low=[(-1, .88, -1, 3.18, 0), (-1, .88, 6.72, 10, 0), (-1, .1, 3, 7, 0)], seen="the front and the right gable; the left end is blurred there")
    # 15
    vanilla, cherry, brickred, stones = "#ede0b4", "#8c3a34", "#9a5240", ("#b58a68", "#9a7054", "#c9a07c", "#a57a5c")
    F, G, R = wall(11.4, 0, 3.5), wall(3.5, 1.2), ((14.9, 0), (14.9, 4.4))
    b = saddle(3.5, 14.9, 0, 4.3, 8.6, 3.5, 8.75, 3.5, 3.1, vanilla, cherry, .6, (.35, .35)) + saddle(0, 3.5, 1.2, 4.4, 7.7, 3.4, 6.95, 3.3, 3.0, vanilla, cherry, .6, (.55, 0)) + gablet(7.5, 11.1, -.15, 4.2, 3.4, 5.4, 7.15, vanilla, cherry, over=.75, out=1.35)
    b += [slab(7.3, 11.3, -1.45, 0, 3.1, 3.38, vanilla)] + basketrail(7.4, 11.2, -1.35, 0, 3.38, "#262424", .95) + lit(wall(3.6, -.15, 7.5), [(1.8, 1.7, 3.5, 5.5, 2)], "#6a3a30", WHITE, .16)
    b += [body([(t0, .1), (t1, .1), (t2, 3.1), (t3, 3.1)], -1.4, -1.0, vanilla) for t0, t1, t2, t3 in ((7.3, 8.05, 7.85, 7.45), (10.55, 11.3, 11.15, 10.75))] + [q for k in range(6) for q in [slab(7.8 + .5 * k, 8.3 + .5 * k, -1.4, -1.0, 2.62 + .42 * sin(pi * (k + .5) / 6), 3.1, vanilla)]]
    b += rubble(wall(3.4, 0, 7.6), .02, 3.38, .1, 3.1, "#8a6248", stones, size=.24) + leaf(wall(11.4, -.05, 3.5), 5.85, 1.0, .25, 2.35, "#4d2c24", WHITE, ((.25, .75, .45, .9),)) + lit(F, [(1.55, .85, .8, 2.45, 1), (2.95, .9, .8, 2.45, 1), (8.7, .88, .8, 2.4, 1), (10.15, .95, .8, 2.45, 1)], "#6a3a30", WHITE, .16) + gate_panel(G, .75, 2.95, 2.0, "#8a4038", "#6d2f2a", 6)
    b += foot((F, G, R), .42, brickred, pattern="brick") + [slab(7.2, 11.4, -1.6, 0, 0, .22, "#c4b5a5")] + [slab(14.9, 15.9, 5.0, 7.7, 0, 3.0, vanilla), tent([(14.5, 4.2), (16.3, 5.0), (16.3, 7.6), (14.5, 8.5)], [(14.6, 5.6), (14.6, 7.0)], 3.0, 3.9, cherry)] + lit(((15.9, 5.0), (15.9, 7.7)), [(1.35, 1.1, .8, 2.4, 1)], "#6a3a30", WHITE, .14) + lit(R, [(2.6, 1.0, 4.3, 5.7, 2)], "#6a3a30", WHITE, .14)
    b += skylight(6.1, 1.6, (0, 3.6), (4.3, 8.85)) + skylight(12.9, 1.6, (0, 3.6), (4.3, 8.85)) + skylight(2.3, 2.1, (1.2, 3.5), (4.4, 7.05)) + stack(9.0, 5.0, 8.2, 9.3, "#4a3f3c", .5, .5) + [slab(3.4, 3.52, -.16, -.04, .1, 3.3, cherry), slab(14.8, 14.92, -.16, -.04, .1, 3.3, cherry)]
    b += lane((-1.6, -5.6), (17.0, -5.6), "iron", "#232222", brickred, (brickred, .3), 1.25, 3.1, "#6d4a42", wide=.42) + bows((-1.6, -5.6), (17.0, -5.6), "#232222", gap=3.1, low=.55, high=.95, rise=.3, two=False) + [slab(-1.2, 16.5, -5.2, -1.6, 0, .04, "#c9bdb0")] + [q for t in (12.4, 13.6, 14.6) for q in cypress(t, -1.5, .6, 1.2)]
    old("440049773", "Kremowy dom z kamiennym wejściem, ul. Targowa 15", "a cream house under cherry tiles: a gabled dormer with a balcony stands on two battered pillars before an entrance faced with brown stone, white bands round the brown windows, a garage under a lower roof on the left, a small bay at the right end; wavy black fence between brick piers.",
        [22.9761822, 53.8283230], 15.9, 10.3, colors(vanilla, cherry, "#6a3a30", brickred), 3.1, b, cap=[3.7, 14.7, .2, 7.6], low=[(-1, 3.48, -1, 1.18, 0), (14.92, 18, -1, 4.98, 0), (14.92, 18, 7.72, 12, 0)], seen="the front and, in June 2019, the end with the bay")
    # 17
    lemon, rust, oak = "#ece3b8", "#a84c3a", "#7a4a2c"
    F, L, R, N = wall(5.5), left(14.8), ((5.5, 0), (5.5, 4.8)), ((5.5, 4.78), (11.9, 4.68))
    b = saddle(0, 11.9, 4.8, 9.8, 14.8, 3.95, 8.7, 3.95, 3.5, lemon, rust, .75, (1.15, .4)) + gabled(5.5, 7.4, (3.0, 3.0), (2.75, 5.15), lemon, rust, base=2.8, over=.9, out=.95, back=0, verge="#8a3a2e") + gablet(3.9, 8.1, 4.1, 9.0, 3.5, 5.3, 7.3, lemon, rust, over=.6, out=.75)
    b += gate_panel(F, 1.25, 4.2, 2.3, oak, "#5f3820", 7) + [on(F, 2.65, 2.9, 3.5, 3.7, "#3a3632", out=.1), on(F, 4.75, 4.95, 2.1, 2.35, "#3a3632", out=.1)] + lit(N, [(2.2, 1.1, 1.0, 2.4, 1)], "#5a3a26", sill=rust) + lit(L, [(2.8, .75, 4.3, 5.9, 1), (5.6, .65, 1.4, 2.7, 1), (9.3, .65, 1.3, 2.8, 1)], "#5a3a26", glass="#4a4a48") + leaf(L, 7.6, .95, .45, 2.75, "#a5682f", "#5a3a26")
    b += foot((F, L, R, N), .4, rust, .05, pattern="brick") + [slab(-1.3, 0, 6.2, 8.2, 0, .42, "#a5604c"), slab(-1.7, -1.3, 6.2, 8.2, 0, .22, "#a5604c")] + stack(4.1, 8.6, 7.6, 9.6, rust, .85, .6, pattern="brick") + [slab(4.85, 4.97, 4.2, 4.3, 0, .1, rust), slab(-.05, .07, -.16, -.04, .1, 2.8, "#8a3a2e"), slab(5.4, 5.52, -.16, -.04, .1, 2.8, "#8a3a2e")]
    b += [on(((-.95, 14.8), (-.95, 4.8)), 2.9, 7.1, 6.35, 6.5, "#b57a48", out=.05, near=-.05)] + [face(((-.95, 14.8), (-.95, 4.8)), ring([(5.0 - .07, 6.45), (5.0 + .07, 6.45), (5.0 + .07 + s * z, 8.4 - abs(s) * z * .9), (5.0 - .07 + s * z, 8.4 - abs(s) * z * .9)]), "#b57a48", out=.04, near=-.04) for s, z in ((0, 1), (1, 1.1), (-1, 1.1))]
    b += [q for k in range(7) for q in cypress(-3.6 + .15 * k, 1.0 + 1.5 * k, 1.2, 2.2 + .2 * (k % 3), ("#4d7a34", "#5a8a3c", "#456c2e"))] + clump(7.0, 3.4, 1.8, 1.0, "#5f8a3c", "#7a9a48") + lane((-6.4, -5.6), (-3.2, -5.6), "iron", "#262424", rust, (rust, .3), 1.25, 3.0, "#7a4236", wide=.42)
    b += [q for p, z in (((-2.7, -5.6), (1.4, -5.6)), ((1.8, -5.6), (5.2, -5.6)), ((5.6, -5.6), (9.2, -5.6)), ((9.6, -5.6), (13.0, -5.6))) for q in lane(p, z, "iron", "#8f9aa0", None, None, 1.3, 4) + [on((p, z), .1, 3.2, .75, 1.0, "#8a4a34", out=.03, near=-.03)]] + [slab(t - .22, t + .22, -5.82, -5.38, 0, 1.4, rust, pattern="brick") for t in (-2.95, 1.6, 5.4, 9.4, 13.2)] + [slab(1.8, 5.2, -5.75, -5.45, 0, .35, rust)]
    b += [slab(-2.6, 1.2, -5.2, 6.0, 0, .04, "#b5ada0"), slab(1.2, 5.2, -5.2, 0, 0, .04, "#b5ada0")]
    sep("440049550", "Kremowy dom z kratownicą w szczycie, ul. Targowa 17", "a pale cream house under brick-red tiles: a garage wing with its own gable stands before the main roof, on which a second small gable repeats it; in the wide overhang of the left gable hangs an open timber truss, below it narrow brown windows and an oak door; thujas, a grey steel gate between brick piers.",
        [22.9758511, 53.8283302], 11.9, 15.8, colors(lemon, rust, "#5a3a26", rust, chimney=rust), 3.4, b, cap=[.2, 11.7, 5.0, 14.6], low=[(5.52, 14, -1, 4.68, 0), (-1, 5.48, 0, 4.78, 2.85)], seen="the front and the left gable")


def sasankowa(street):
    """Sasankowa, a dirt road near the river. Numbers 3, 5, 7 and the house opposite number 7 are blurred."""
    sep = houses(street("ulica Sasankowa", "2019-06"))
    # 6
    sand, ochre, redtin, dark, block = "#cfc8b4", "#cfb07c", "#8f4740", "#3a2622", "#b9b7b1"
    V, F, L, R, B = wall(16.8), wall(17.1, 3.6), ((0, 25.2), (0, 3.6)), ((17.1, 3.6), (17.1, 9.9)), ((0, 3.6), (0, 0))
    b = [slab(0, 17.1, 3.6, 10.0, 2.4, 6.0, sand), slab(0, 9.7, 10.0, 25.2, 2.4, 7.4, sand)] + saddle(0, 17.1, 3.6, 6.4, 10.0, 6.05, 9.4, 6.2, 5.9, sand, redtin, .45, (.55, 1.7)) + gabled(9.7, 25.2, (7.35, 7.35), (4.85, 9.2), sand, redtin, base=7.2, front=9.5, over=.4, out=0, back=.5)
    b += [sheet(-.35, 17.1, -.45, 3.6, 2.05, 2.95, "#4a4240", over=0, thick=.1), slab(0, 16.8, .3, 3.6, 0, 2.2, ochre), wedge(0, 16.8, .3, 3.6, 2.1, 2.1, 2.8, ochre), slab(-.4, 17.15, -.52, -.44, 1.92, 2.1, dark)]
    for k in range(4):                                                           # the arches of the veranda, drawn before its wall
        a = .55 + 4.05 * k
        b += [on(V, a - .5, a, .0, 2.0, "#a5a29c", out=.02, near=-.35, pattern="brick"), slab(a, a + 3.55, 0, .3, 1.75, 2.1, ochre)] + [face(V, ring([(e, 1.8), (e + s * .75, 1.8), (e + s * .28, 1.5), (e, 1.05)]), ochre, out=0, near=-.3) for e, s in ((a, 1), (a + 3.55, -1))] + [slab(a, a + 3.55, .24, .3, .0, 1.75, "#d8c08f")]
        b += [slab(a + 1.72, a + 1.82, -.2, .26, 1.45, 1.52, dark), prism([(round(a + 1.77 + .2 * cos(pi * j / 4), 3), round(-.2 + .2 * sin(pi * j / 4), 3)) for j in range(8)], 1.15, 1.3, dark), slab(a + 1.3, a + 2.2, .2, .24, .85, .92, dark)]
    b += lit(F, [(2.8, 1.65, 3.75, 5.45, 3), (13.7, 1.45, 3.75, 5.35, 2)], dark, glass="#5a6468") + lit(F, [(7.1, 1.5, 3.75, 5.5, 2), (8.45, .95, 3.1, 5.5, 2), (11.7, 1.55, 3.05, 5.45, 3)], dark, glass="#5a6468") + [on(F, a, z, y, y + .05, dark, out=.09) for a, z in ((2.0, 3.6), (6.35, 8.9), (10.95, 12.45), (13.0, 14.4)) for y in (4.35, 4.95)]
    b += [q for t, w in ((7.5, 2.9), (11.6, 1.9)) for q in [slab(t - w / 2, t + w / 2, 4.6, 4.75, 6.9, 8.15, redtin), sheet(t - w / 2 - .1, t + w / 2 + .1, 4.35, 6.4, 8.15, 9.45, redtin, over=0, thick=.08)] + lit(wall(w, 4.6, t - w / 2), [(w / 2, w - .5, 7.3, 8.0, 4 if w > 2 else 3)], dark, glass="#5a6468")]
    b += [slab(9.75, 10.55, 3.0, 3.6, 2.8, 9.4, "#a5a39d", pattern="brick"), slab(9.68, 10.62, 2.93, 3.67, 9.4, 9.52, "#8a8884")] + dish(1.3, 3.2, 5.6, .5) + dish(16.2, 3.2, 5.4, .45) + [slab(1.9, 2.02, 3.4, 3.52, 3.0, 5.8, redtin)]
    b += lit(L, [(17.5, 1.2, 6.9, 7.7, 2), (12.0, 1.3, 3.8, 5.2, 2), (7.0, 1.3, 3.8, 5.2, 2), (12.0, 1.2, 1.0, 2.2, 2), (7.0, 1.2, 1.0, 2.2, 2)], dark, glass="#5a6468") + leaf(B, 1.9, .95, .1, 1.95, "#5a2f2a", dark) + rubble(B, .05, 1.35, .05, 2.0, "#a59a80", ("#c9bd9f", "#b5a888", "#d5cab0"), size=.3)
    b += [on(R, .1, 6.2, 2.5, 6.0, "#7a4a34", out=.03, pattern="timber_upright"), slab(17.1, 18.4, 3.7, 9.8, 2.6, 2.8, "#5a3a2c")] + crossrail(((18.35, 3.7), (18.35, 9.8)), 0, 6.1, 2.8, .95, "#4a2c24", 4) + lit(R, [(2.0, 1.4, 3.6, 5.2, 2), (4.6, 1.0, 3.0, 5.2, 1)], dark)
    b += [q for k in range(6) for p, z in [((1.4 + 2.75 * k, -5.45), (3.85 + 2.75 * k, -5.45))] for q in [*trellis((p, z), 0, 2.45, 1.0, 1.4, .3, "#a55a4a", .035), on((p, z), 0, 2.45, .35, 1.0, "#6d2c28", out=-.05, near=-.09, pattern="timber"), *grid((p, z), 0, 2.45, .3, .75, "iron", "#242222")]] + [slab(1.1, 18.0, -5.65, -5.3, -.1, .3, block)] + [q for k in range(7) for t in [1.25 + 2.75 * k] for q in (slab(t - .22, t + .22, -5.7, -5.25, 0, 1.25, block, pattern="brick"), cap((t - .22, t + .22, -5.7, -5.25), 1.25, .1, "#d5d4d0", .06))]
    b += lane((18.2, -5.6), (20.6, -5.6), "slats", "#7d302a", None, None, 1.45, 2.4) + gate((-2.9, -5.6), (.9, -5.6), 1.3, "#242222") + [on(((-2.9, -5.6), (.9, -5.6)), 0, 3.8, .1, .6, "#6d2c28", out=.03, near=-.03, pattern="timber_upright"), slab(1.6, 2.2, -6.1, -5.8, .1, .95, "#e4dca0")] + clump(16.6, -1.8, 3.2, 2.7, "#7a9a40", "#8aaa4c")
    sep("439564687", "Dom nad werandą z łukami, ul. Sasankowa 6", "a long pale rendered house on two floors over a veranda of four flat ochre arches with iron lamps: barred dark windows, a grey brick chimney climbing the front wall, two flat dormers in a red sheet roof that runs far out over the right gable of brown boards; a fence of black pales and red lattice between piers of grey blocks.",
        [22.9941184, 53.8348039], 17.1, 25.2, colors(sand, redtin, dark, "#a5a29c", chimney="#a5a39d"), 2.4, b, cap=[.2, 9.5, 3.8, 25.0], low=[(-1, 18, -1, .28, 0), (9.72, 19, 10.12, 27, 0)], seen="the front and the left gable")
    # 8
    peach, slate = "#dcb088", "#44535c"
    F, L, R = wall(9.6), left(6.0), side(9.6, 6.0)
    b = saddle(0, 9.6, 0, 3.0, 6.0, 3.55, 7.35, 3.4, 3.2, peach, slate, .5, (.35, .4)) + [sheet(5.2, 10.0, -1.5, 0, 2.15, 3.1, slate, over=0, thick=.1), sheet(-.6, 3.0, -2.6, -.0, 1.15, 2.15, slate, over=0, thick=.1), sheet(3.0, 4.3, -1.3, 0, 1.5, 2.0, slate, over=0, thick=.1)] + [slab(.0, 2.8, -2.4, 0, 0, 1.25, "#8a4436", pattern="timber_upright")]
    b += leaf(F, 7.9, 1.6, .1, 2.0, "#5a2b2b", "#4a2624") + lit(F, [(6.75, .7, .95, 1.95, 1), (5.05, .7, .85, 1.45, 1)], "#5a3a2c") + lit(R, [(2.7, .75, 3.5, 4.4, 1), (2.7, 1.1, 1.0, 2.2, 2)], "#7a5a40") + lit(L, [(3.0, 1.2, 1.0, 2.3, 2), (3.0, .8, 4.0, 5.1, 1)], "#5a3a2c") + stack(2.4, 3.3, 6.9, 8.0, "#a5a39d", .95, .6, cap="#3a4850", pattern="brick") + [slab(9.55, 9.67, -.14, -.02, .1, 3.2, "#2c363c")]
    b += logs(3.4, 9.0, -3.6, 1.05, 12, ("#d9b48a", "#c99f70", "#b58a5c"), deep=1.6, bark="#cfc6b8", y0=.05)
    b += lane((-1.6, -5.2), (9.6, -5.2), "pales", "#6d2f28", None, ("#a59f96", .12), 1.1, 2.8) + cypress(.6, -3.9, 2.8, 5.2, ("#7f9a3c", "#8fa848", "#6f8a34")) + cypress(5.0, -4.3, 1.5, 4.4, ("#4d7032", "#58803a", "#42642c")) + clump(3.0, -4.3, 1.8, 3.2, "#7a8c4c", "#b5603c") + clump(9.4, -3.3, 2.4, 1.9, "#8fb03c", "#7fa034") + [q for k in range(4) for q in clump(.4 + 1.6 * k, -6.3, 1.4, .6, "#8fb04c", "#7fa040")]
    sep("439564802", "Brzoskwiniowy domek pod stromym dachem, ul. Sasankowa 8", "a small peach house under a steep roof of steel-blue tiles, with a lean-to porch, a second little roof beside it and a dark red double door; birch logs are piled behind a fence of brown-red pales, a great yellow-green thuja hides the left half.",
        [22.9938535, 53.8348429], 9.6, 6.0, colors(peach, slate, "#5a3a2c", "#8a7a6c", chimney="#a5a39d"), 3.2, b, cap=[.2, 9.4, .2, 5.8], seen="the front and the right gable")
    # 4
    white, clinker, graph = "#e6e6e3", "#b5aa9c", "#33383e"
    F, G, L, S, R = wall(6.2), wall(5.8, 5.5, 6.2), left(15.0), ((6.2, 0), (6.2, 5.5)), ((12.0, 5.5), (12.0, 11.5))
    b = gabled(6.2, 15.0, (5.7, 5.7), (3.1, 8.05), white, graph, base=4.35, over=.35, out=.45, back=.3, thick=.18) + saddle(5.6, 12.0, 5.5, 8.0, 11.5, 5.2, 7.8, 5.0, 4.6, white, graph, .45, (0, .15)) + [slab(6.2, 12.0, 5.5, 11.5, 4.4, 5.05, white)]
    b += [on(F, .0, 6.2, .02, 3.95, clinker, out=.03, pattern="brick"), on(L, 9.0, 15.0, .02, 3.95, clinker, out=.03, pattern="brick"), on(S, 0, 1.2, .02, 3.95, clinker, out=.03, pattern="brick")] + lit(F, [(4.3, 2.5, 1.2, 2.6, 2), (4.3, 2.5, 4.0, 5.4, 2)], graph, glass="#5f707c") + lit(G, [(1.2, .9, 1.0, 2.6, 1), (3.4, .9, 1.0, 2.6, 1)], graph, glass="#4d5a64") + lit(S, [(3.4, 1.4, 1.0, 2.6, 2), (3.4, 1.2, 4.0, 5.2, 1)], graph, glass="#4d5a64") + lit(L, [(4.0, 1.6, 1.0, 2.6, 2), (8.0, 1.2, 4.0, 5.2, 2), (12.0, 1.4, 4.0, 5.2, 2)], graph) + lit(R, [(3.0, 1.8, .9, 2.6, 2), (3.0, 1.3, 4.0, 5.3, 2)], graph) + leaf(G, 5.0, 1.0, .1, 2.4, "#3a4048", graph)
    b += skylight(8.6, 6.3, (5.5, 5.35), (8.0, 7.95), "#8fa3b0", .75) + skylight(9.5, 6.3, (5.5, 5.35), (8.0, 7.95), "#8fa3b0", .75) + stack(10.6, 8.6, 7.4, 9.0, white, .6, .5) + [slab(11.9, 12.02, 5.34, 5.46, .1, 5.1, graph), slab(-.45, -.33, -.4, 15.2, 5.2, 5.36, graph), slab(4.8, 9.5, -3.4, -3.0, 0, .8, white)] + [q for k in range(5) for q in clump(5.2 + .9 * k, -3.0, .9, .5, "#a59ab5", "#8a9a70", base=.6)]
    birch = ("#7f9a4c", "#8fa85a", "#6f8a40")
    b += [q for t, d, h in ((-3.4, -6.4, 8.0), (.8, -7.0, 9.0), (5.6, -6.6, 7.6), (10.2, -6.4, 8.4)) for q in tree(t, d, 2.3, 1.6, h, birch, "#e4e1d8")] + clump(-1.4, -6.0, 2.4, 2.0, "#5f7a4a", "#4a2f34") + clump(8.2, -6.8, 1.4, 2.2, "#5a3438", "#6a4044")
    b += [q for k in range(6) for p, z in [((-8.2 + 4.05 * k, -10.6), (-4.6 + 4.05 * k, -10.6))] for q in [on((p, z), 0, 3.6, .3 + .42 * j, .62 + .42 * j, "#3f474e", out=.03, near=-.03) for j in range(3)]] + [slab(-8.4, 16.4, -10.8, -10.4, -.1, .25, "#d9d6cd")] + [q for k in range(7) for t in [-8.42 + 4.05 * k] for q in (slab(t - .22, t + .22, -10.85, -10.35, 0, 1.55, "#e2dfd6", pattern="brick"), cap((t - .22, t + .22, -10.85, -10.35), 1.55, .1, "#b5ae9f", .08))]
    sep("629977970", "Biały dom z jasną cegłą za brzozami, ul. Sasankowa 4", "a new house in two gabled wings under flat dark tiles: the wing to the street is faced with pale brick up to the first floor and white above it, with two broad graphite windows one over the other; four birches stand before it behind a fence of three broad dark boards between white brick piers. The name plate is left out.",
        [22.9946172, 53.8348698], 12.0, 15.0, colors(white, graph, graph, "#a5a29c", chimney=white), 4.4, b, cap=[.2, 6.0, .2, 14.8], low=[(6.22, 14, -1, 5.48, 0), (7.62, 14, 11.52, 17, 0)], seen="the front between the birches and the side of the wing")
    # 1
    mint, claret = "#b9d3c6", "#7a2f34"
    F, L, R, W, E = ((2.4, 0), (8.5, 2.4)), ((0, 5.2), (2.4, 0)), ((8.5, 2.4), (6.2, 7.7)), ((6.2, 7.7), (8.5, 15.2)), ((3.6, 16.7), (0, 5.2))
    b = [face(F, [(0, 3.9), (6.55, 3.9), (6.55, 5.0), (3.27, 8.5), (0, 4.6)], mint, out=0, near=-6.4), pent(F, -.35, 4.2, 3.27, 8.5, -6.6, .3, claret), pent(F, 3.27, 8.5, 6.95, 4.6, -6.6, .3, claret)]
    b += [prism([(.03, 5.2), (6.2, 7.7), (8.45, 15.15), (3.63, 16.63)], 0, 5.3, mint), tent([(-.4, 5.0), (6.6, 7.4), (9.0, 15.3), (3.4, 17.1)], [(3.6, 7.0), (6.0, 15.6)], 5.3, 8.3, claret)]
    b += lit(F, [(1.95, 1.65, 3.55, 4.75, 2), (4.65, 1.65, 3.55, 4.75, 2), (3.3, 1.2, 6.0, 7.2, 2)], WHITE, sill="#8a5a4c") + [face(((2.0, -.86), (8.1, 1.54)), [(.7, 2.35), (5.6, 2.35), (5.6, 2.45), (.7, 2.45)], claret, out=0, near=-.1), face(F, [(.9, 2.95), (5.6, 2.95), (5.6, 3.1), (.9, 3.1)], claret, out=.25)] + [face(F, ring([(.9, 3.0 - .13 * k), (5.6, 3.0 - .13 * k), (5.6, 3.14 - .13 * k), (.9, 3.14 - .13 * k)]), claret, out=.25 + .17 * k, near=.05 + .17 * k) for k in range(5)]
    b += lit(F, [(2.0, 1.5, .8, 2.1, 2), (4.6, 1.5, .8, 2.1, 2)], "#8a4a34") + [on(R, 3.2, 4.6, 2.9, 4.9, "#a5622f", out=.03, pattern="timber_upright")] + lit(R, [(5.2, .6, 4.1, 4.7, 1)], WHITE) + lit(W, [(3.8, 1.3, 1.6, 2.9, 2), (3.8, 1.2, 3.8, 5.0, 2)], WHITE) + lit(E, [(4.0, 1.3, 1.6, 2.9, 2), (8.5, 1.3, 1.6, 2.9, 2), (6.0, 1.2, 3.8, 5.0, 2)], WHITE) + lit(L, [(2.8, 1.2, 1.4, 2.6, 2)], WHITE) + stack(4.6, 9.6, 7.4, 9.2, "#5a3a36", .8, .6, pattern="brick") + foot((F, L, R), .4, "#8a9a94")
    b += [q for t, d, w, h in ((-1.6, .6, 3.2, 5.0), (.4, -2.2, 2.6, 2.6), (3.4, -1.6, 2.6, 1.9), (6.6, -.6, 2.6, 2.0), (9.6, .4, 2.8, 2.6), (11.6, 1.8, 2.8, 2.4)) for q in clump(t, d, w, h, "#6d8c40", "#7f9c4c")] + lane((-6.0, -3.6), (13.4, -3.0), "iron", "#242424", None, ("#8f8a82", .25), 1.35, 2.6)
    sep("439564896", "Miętowy dom ustawiony skosem, ul. Sasankowa 1", "a mint green house standing at an angle to the road, its gable towards it: two pairs of windows under a small one in the peak, a sloping canopy of claret sheet over the ground floor, a lower wing behind with brown boards beside its dormer; garden shrubs grown tall behind black pales.",
        [22.9942075, 53.8346525], 8.5, 16.7, colors(mint, claret, WHITE, "#8a9a94", chimney="#5a3a36"), 3.9, b, cap=[3.4, 6.0, 3.0, 6.0], seen="the gable and the right side")


DATES.update({
    "439564943": (1970, 1990, "low office of a works yard clad in white boards, with halls behind"),
    "1085184718": (2010, 2022, "car wash under an open roof on posts"),
    "440049972": (1982, 1995, "tall middle of a white and brown house, its roof falling one way"),
    "440050227": (1982, 1995, "lower wing of the white and brown house, with an arched porch"),
    "440049871": (1982, 1995, "pair of garages beside the white and brown house"),
    "252114476": (1975, 1992, "house clad in pale siding with a wide wall dormer"),
    "252114471": (1985, 2005, "unplastered house of white blocks over a workshop"),
    "440236844": (1930, 1965, "timber barn with a stable of concrete blocks"),
    "252115464": (1972, 1985, "cube house with a terrace over its front room"),
    "439594788": (1970, 1985, "twin house, one half clad in white siding and one in bare render"),
    "439594900": (1930, 1960, "low old house clad in white siding, with a lean-to"),
    "439595297": (1930, 1960, "near part of a low old house, done up anew"),
    "439594680": (1920, 1945, "timber house clad in white siding, its gable to the street"),
    "440237147": (1975, 1995, "garages under one slope, clad in grey siding"),
    "440236523": (1965, 1990, "long row of timber sheds"),
    "440236447": (1930, 1965, "open-boarded barn"),
    "1168894614": (2020, 2023, "row of shops with a triangular ridge over its middle"),
    "1085184728": (2020, 2023, "row of shops with a triangular ridge over its middle"),
})


def wypusty(street):
    """Wypusty between the works yards and the houses. Number 29 was a building site in August 2024; numbers 64 and 72 stand behind spruces and thujas."""
    sep = houses(street("ulica Wypusty", "2024-08"))
    # the works yard
    board, claret, brown = "#e6e4dc", "#7a4038", "#5a3228"
    F, L, R = ((8.9, 0), (21.4, 0)), ((8.95, 47.7), (8.9, 0)), ((21.4, 0), (21.6, 13.0))
    b = grained([slab(8.9, 21.4, 0, 13.0, 2.6, 2.95, board)], board, "timber") + [hipblocks(8.9, 21.4, 0, 13.0, 3.05, 5.7, claret, over=.9)[k] for k in range(4)] + [on(q, 0, n, .3, 2.95, board, out=.02, pattern="timber") for q, n in ((F, 12.5), (R, 13.0))] + [on(L, 34.7, 47.7, .3, 2.95, board, out=.02, pattern="timber")] + foot((F, R), .3, "#8a8680")
    b += lit(F, [(3.6, 1.3, .95, 2.35, 2), (8.4, 1.3, .95, 2.35, 2)], brown, brown, .08) + lit(R, [(s, 1.25, .95, 2.35, 2) for s in (1.7, 3.6, 5.6, 7.7, 9.9)], brown, brown, .08) + lit(L, [(s, 1.2, .95, 2.35, 2) for s in (37.5, 41.0, 44.5)], brown) + leaf(R, 11.8, 1.0, .1, 2.3, brown)
    b += [wedge(9.15, 22.12, 13.0, 47.7, 0, 4.75, 4.7, "#e2e0d8"), sheet(8.95, 22.12, 13.0, 47.7, 4.78, 4.72, "#8a8c8c", over=.2)] + [q for k in range(5) for q in shutter(((22.12, 13.0), (22.12, 47.7)), 4.0 + 7.0 * k, 3.2, 3.2, "#7d4438", "#63342b")] + lit(((22.12, 13.0), (22.12, 47.7)), [(7.6 + 7.0 * k, 1.8, 3.2, 3.9, 3) for k in range(4)], WHITE)
    b += [wedge(0, 48.0, 47.7, 59.7, 0, 5.3, 6.6, "#d9d8d2"), sheet(0, 48.0, 47.7, 59.7, 5.35, 6.65, "#8a8c8c", over=.25)] + [q for s in (27.5, 33.5, 39.5, 45.0) for q in shutter(wall(26, 47.7, 22), s - 22, 3.6, 3.6, "#6d3a34", "#582e29")] + [on(wall(26, 47.7, 22), .2, 25.8, 4.2, 4.5, "#9aa0a4", out=.03)]
    green = "#3f8f72"
    b += [q for p, z in (((-1.0, -11.8), (13.5, -13.3)), ((13.6, -13.3), (28.2, -14.5)), ((37.0, -16.5), (50.0, -17.6))) for q in (*net(p, z, green, high=1.75, gap=2.6, base=("#a05a44", .3), step=.35),)] + gate((28.4, -14.5), (30.4, -13.0), 1.7, green) + [q for t, d, w, h in ((12.0, -6.4, 4.2, 9.0), (17.4, -6.6, 3.0, 5.4), (24.6, -5.6, 2.8, 5.2), (39.0, -10.0, 4.6, 10.0), (45.0, -11.0, 5.2, 11.0)) for q in spruce(t, d, w, h, "#3f5c44")] + [q for k in range(5) for q in clump(16.0 + 2.6 * k, -9.6, 2.2, 1.7, "#4d8a3a", "#5d9a44")]
    b += [slab(37.5 + .3 * k, 43.0 + .3 * k, -7.0 + .5 * k, -6.6 + .5 * k, 0, .4 + .15 * (k % 3), "#c4502c") for k in range(4)] + [slab(24.0, 36.0, -13.0, 46.0, 0, .04, "#b5b0a6")]
    sep("439564943", "Biuro placu budowlanego w białym sidingu, ul. Wypusty", "a low office clad in white boards under a wide hipped claret roof, with brown windows along the side that faces the yard; behind it a row of workshops with brown gates and a cross hall, orange pipes in the yard, a green mesh fence on a low wall, spruces. The banners are left out.",
        [22.9842512, 53.8344802], 48.0, 59.7, colors(board, claret, brown, "#8a8680"), 2.6, b, cap=[9.1, 21.2, .2, 47.5], low=[(-1, 8.88, -1, 47.6, 0), (22.0, 50, -1, 47.68, 0)], seen="the office from the gate; the workshops behind it from afar")
    # the car wash: a roof on posts, open to both sides
    steel, lime, slate = "#4a4e52", "#c9c23c", "#7d8488"
    b = [sheet(0, 6.7, 0, 29.5, 3.35, 3.05, slate, over=.35, thick=.12), slab(-.4, 7.1, -.5, -.36, 3.05, 3.75, steel), slab(-.42, 7.12, -.52, -.38, 3.75, 3.82, lime)] + [slab(t, t + .1, -.36, 29.9, 2.9, 3.35, steel) for t in (-.42, 7.02)]
    b += [q for k in range(7) for d in [.3 + 4.8 * k] for q in posts((.1, 6.6), d, 0, 3.2, slate, .14)] + [q for k in range(6) for d in [.3 + 4.8 * k] for q in (slab(2.2, 6.6, d - .03, d + .03, .15, 2.3, "#d9dad4"), slab(2.2, 6.6, d - .05, d + .05, 2.3, 2.38, lime), slab(2.15, 2.25, d - .06, d + .06, 0, 2.4, slate))] + [slab(3.4, 6.4, 24.6, 28.8, 0, 2.7, "#a9adae"), slab(-1.0, 7.6, -1.0, 30.2, 0, .06, "#8f8f8c")]
    b += [on(((8.6, -3.0), (8.6, 30.0)), 0, 33.0, 0, 2.1, "#b0aca4", out=.05, near=-.05)] + [on(((8.6, -3.0), (8.6, 30.0)), 2.05 * k - .07, 2.05 * k + .07, 0, 2.2, "#c0bcb4", out=.08, near=-.08) for k in range(17)]
    sep("1085184718", "Myjnia pod dachem na słupach, ul. Wypusty 9B", "a self-service car wash: a long roof of sheet on thin posts with a dark band and a yellow-green line, open bays parted by low pale panels, a small plant room at the far end; a wall of concrete panels along the lane beside it. The signs are left out.",
        [22.9827858, 53.8326812], 6.7, 29.5, colors("#a9adae", slate, steel, "#8f8f8c"), .05, b, cap=[.2, 6.5, .2, 29.3], seen="the end to the street and the open side")
    # 19: a tall middle, a lower wing and garages
    snow, rust, tan, sheet_ = "#e6e4e0", "#8f5a4a", "#a88674", "#5f4438"
    F, G = wall(4.8, 0, .3), wall(5.5, 0, -.7)
    y = lambda t: 7.95 - .355 * (t + 1.0)  # noqa: E731
    b = [body([(.0, 2.05), (5.1, 2.05), (5.1, y(5.1)), (.0, y(0))], 0, 9.9, snow), pitch(-.0, y(0) + .02, 5.9, y(5.9) + .02, -.75, 10.3, sheet_, .16)] + [on(F, -.28, 4.78, .02, 2.05, rust, out=.02), face(F, [(-.28, 4.75), (4.78, 4.75), (4.78, y(5.05)), (-.28, y(0))], tan, out=.05), slab(.02, 5.1, -.06, 0, 4.72, 4.78, "#d9d4cc"), on(((5.1, 0), (5.1, 9.9)), 0, 9.9, .02, 2.05, rust, out=.04)]
    b += lit(F, [(.35, 1.15, 3.0, 4.5, 1)], sheet_, glass="#c9cfd4") + lit(F, [(2.8, 1.2, 2.3, 4.5, 1), (3.7, .6, 2.3, 4.5, 1)], sheet_, glass="#7a8288") + deck(1.4, 4.7, -.95, 0, 2.25, "#5a4a42", "#6d6256") + [slab(1.5, 2.9, -.93, -.9, 2.35, 3.15, "#a5a294"), slab(3.1, 4.6, -.93, -.9, 2.35, 3.15, "#a5a294")] + lit(F, [(.35, 1.1, .95, 1.85, 1), (2.9, 2.2, .1, 1.95, 3)], sheet_)
    b += lit(((5.1, 0), (5.1, 9.9)), [(5.0, 1.4, 3.2, 4.6, 2)], sheet_) + stack(3.0, 6.0, 6.0, 7.6, "#c9a868", 1.2, .7, pattern="brick") + [slab(4.98, 5.1, -.16, -.03, .1, 5.8, sheet_), slab(1.2, 6.2, -5.6, -.95, 0, .05, "#a5604c")] + gate((1.4, -6.0), (6.2, -5.8), 1.15, "#a5604c", fill="iron")
    sep("440049972", "Wysoka część domu z jednym skosem, ul. Wypusty 19", "the tall middle of a house of the eighties: white rendered walls over a red-brown ground floor, a broad tan board across the top under a single slope of brown sheet, a glazed balcony; the pattern of three unlike heights goes on in the wing and the garages beside it.",
        [22.9817977, 53.8316344], 5.1, 9.9, colors(snow, sheet_, sheet_, rust), 2.0, b, cap=[.1, 5.0, .1, 9.7])
    F, E, L = wall(6.5, 1.7), wall(1.6, 0, 6.5), ((0, 10.1), (0, 1.7))
    z = lambda t: 5.2 + .27 * t  # noqa: E731
    w = lambda t: 8.02 - .355 * (t - 6.8)  # noqa: E731
    b = [wedge(0, 6.5, 1.7, 10.1, 2.0, z(0), z(6.5), tan, axis="t"), sheet(-.6, 6.5, 1.0, 10.4, z(-.6), z(6.5), sheet_, axis="t", over=0), body([(6.5, 2.0), (8.0, 2.0), (8.0, w(8.0)), (6.5, w(6.5))], 0, 10.0, snow), pitch(5.7, w(5.7) + .02, 8.1, w(8.1) + .02, -.75, 10.3, sheet_, .16)]
    b += [on(E, .02, 1.58, .02, 2.05, rust, out=.02), face(E, [(.02, 4.75), (1.58, 4.75), (1.58, w(8.0)), (.02, w(6.5))], tan, out=.05), on(F, .02, 6.48, .02, 2.05, rust, out=.02), on(L, 0, 8.4, .02, 2.05, rust, out=.02)] + arched(F, 1.6, 1.2, .1, 3.6, "#e4dcd2", "#5a5450", 1) + arched(F, 3.6, 1.2, .1, 3.6, "#e4dcd2", "#5a5450", 1) + lit(F, [(5.5, .9, 4.6, 5.3, 1)], sheet_) + lit(L, [(3.0, 1.4, 2.8, 4.2, 2), (6.0, 1.4, 2.8, 4.2, 2)], sheet_) + stack(4.4, 5.6, 6.0, 7.9, "#c9a868", .8, .6, pattern="brick") + [wedge(1.2, 7.7, 10.1, 15.6, 0, 3.6, 3.4, snow), sheet(1.2, 7.7, 10.1, 15.6, 3.7, 3.5, sheet_, over=.2)]
    b += [q for t in (-4.6, -3.0, -1.4, .2, 1.8, 3.4, 4.8) for q in cypress(t, -2.6, 1.9, 4.1 + .2 * (int(t * 3) % 2), ("#8a8a3c", "#7a8a3c", "#96923f"))] + [slab(-5.4, 5.6, -3.0, -2.2, .1, 3.7, "#7a8a3c", shape="bush")] + cypress(6.4, -2.4, 1.2, 3.6, ("#4d7a34", "#588a3c", "#456c2e")) + lane((-5.6, -4.3), (8.6, -5.9), "pales", "#8f4a3c", "#a5553f", ("#a5553f", .25), 1.1, 2.6, "#8a4636", wide=.4)
    sep("440050227", "Niższe skrzydło za żywopłotem, ul. Wypusty 19", "the lower wing of the same house: a brown sheet roof climbs from it towards the tall middle, two narrow arches stand before the porch; a hedge of thujas turning bronze hides all but its top, brown-red pales between brick piers run before it.",
        [22.9818442, 53.8316843], 8.1, 15.6, colors(tan, sheet_, sheet_, rust), 2.0, b, cap=[.2, 6.3, 1.9, 9.9], low=[(-1, 6.48, -1, 1.68, 0), (-1, 1.18, 10.12, 17, 0), (7.7, 9, 10, 17, 0)], seen="the top over the hedge and the edge beside the tall part")
    F, R = wall(8.0), side(7.95, 9.4)
    b = [on(F, 0, 8.0, .02, 2.1, rust, out=.02), slab(-.05, 8.1, -.1, 9.5, 2.6, 2.9, snow), slab(-.1, 8.15, -.16, 9.55, 2.9, 3.0, "#8f8a84")] + [q for s, w_ in ((2.7, 2.35), (6.05, 2.4)) for q in (on(F, s - w_ / 2, s + w_ / 2, .05, 2.0, "#5a4238", out=.05, pattern="timber_upright"),)] + leaf(F, .75, .95, .05, 1.95, "#7a5a48", sheet_) + [slab(-.4, 1.6, -1.6, -1.0, 0, 1.5, "#6a4a48", shape="bush"), slab(1.0, 2.8, -5.0, -3.6, 0, 1.5, "#6a4a44", shape="bush"), slab(1.6, 2.9, -4.4, -3.4, 0, 1.25, "#5a4240", shape="bush")]
    b += gate((3.2, -4.9), (8.2, -4.9), 1.05, "#a5604c") + cypress(1.6, -3.0, 1.9, 6.2, ("#8a8a3c", "#7a8c3c", "#6d8234")) + [slab(3.2, 8.0, -4.8, -.1, 0, .05, "#a5604c")] + clump(9.6, -2.6, 2.4, 1.7, "#4d7a3c", "#5f8a44") + lane((8.4, -4.9), (13.0, -4.9), "pales", "#8f2f28", "#c9a56a", ("#a59a8c", .2), 1.2, 4.6, "#e4ddc8", wide=.4)
    sep("440049871", "Garaże przy domu z jednym skosem, ul. Wypusty 19", "a pair of garages with brown boarded gates and a side door, a white fascia above red-brown walls; a tall thuja turning bronze before them and a curved red gate.",
        [22.9817519, 53.8315822], 8.0, 9.5, colors(snow, "#8f8a84", sheet_, rust), 2.6, b, cap=[.1, 7.8, .1, 9.0])


def lakowa(street):
    """Łąkowa, a dirt road of houses and yards. Number 10 is blurred, the pavilion behind the stone wall of number 25 is an open shelter."""
    sep = houses(street("ulica Łąkowa", "2019-06"))
    # 8
    pale, tile, dark = "#d5d3c6", "#6a4a40", "#4a3430"
    F, E, G, L, R = ((.2, .6), (9.2, .9)), ((.2, .57), (9.2, .87)), wall(3.9, 0, 9.2), ((0, 9.5), (.2, .6)), ((9.1, 7.0), (9.0, 9.9))
    b = grained(saddle(.1, 9.15, .75, 5.2, 9.7, 5.2, 10.0, 5.2, 4.6, pale, tile, .6, (.4, .4)), pale, "timber") + grained([slab(2.2, 7.3, .8, 5.0, 5.0, 7.5, pale)], pale, "timber") + [sheet(2.0, 7.5, .3, 4.2, 7.3, 8.95, tile, over=0), slab(1.9, 7.6, .22, .3, 7.1, 7.4, dark)]
    D = wall(5.1, .8, 2.2)
    b += lit(D, [(1.55, .9, 6.0, 7.05, 1), (3.55, .85, 6.0, 7.05, 1)], dark, glass="#c4cdd2") + leaf(D, 2.6, .75, 5.1, 7.05, "#c4cdd2", dark) + deck(2.1, 7.4, .1, .8, 5.05, "#8a7a6c", "#4a3a34") + lit(E, [(2.55, .95, 2.75, 4.35, 1), (7.25, 1.35, 2.75, 4.35, 2)], dark, glass="#c4cdd2") + leaf(E, 3.65, .85, 2.3, 4.35, "#c4cdd2", dark) + deck(.9, 8.95, -.3, .75, 2.25, "#8a7a6c", "#4a3a34")
    b += lit(E, [(2.45, 1.3, .75, 1.75, 2), (5.2, .55, .95, 1.75, 1), (7.1, 1.05, .6, 1.75, 2)], dark, glass="#c4cdd2") + [q for t in (2.2, 3.4, 4.9, 5.8, 6.6) for q in clump(t, -.35, .5, .3, "#c4402c", "#6d8c44", base=3.0)] + [on(q, 0, n, .02, 4.6, pale, out=.04, pattern="timber") for q, n in ((F, 9.0), (L, 8.9))] + lit(L, [(3.0, 1.3, 2.75, 4.2, 2), (6.4, 1.3, 2.75, 4.2, 2), (4.4, 1.2, 6.0, 7.4, 2)], dark) + stack(6.3, 5.4, 9.4, 11.3, "#a5a29a", .6, .5)
    b += grained([slab(9.2, 13.1, 0, 7.0, 0, 2.4, pale)], pale, "timber") + [sheet(9.2, 13.1, 0, 7.0, 2.4, 3.4, tile, over=.35), on(G, .55, 3.0, .05, 1.95, "#3f302c", out=.03), slab(9.05, 9.17, .6, .72, .1, 5.0, dark)]
    b += lane((-7.0, -16.6), (12.4, -17.4), "pales", "#332a28", "#a55444", None, 1.35, 5.6, "#8f4438", wide=.6) + clump(2.4, -2.8, 2.4, 1.6, "#c9c43c", "#b5b83c") + clump(7.8, -2.8, 2.8, 1.7, "#7a9a3c", "#8aa844") + spruce(-.4, -3.0, 2.2, 2.6, "#6d9a5a") + cypress(-2.0, 1.0, 1.6, 4.0) + [slab(9.4, 12.8, -16.6, 0, 0, .05, "#b0a59c")]
    sep("252114476", "Dom w jasnym sidingu z dwoma balkonami, ul. Łąkowa 8", "a house clad in pale siding under brown tiles: a wide wall dormer with its own balcony over a second one that runs along the whole first floor, dark brown frames, geraniums; a low garage beside it, clipped shrubs on the lawn, dark pales between red brick piers far in front.",
        [22.9676806, 53.8486190], 13.1, 9.9, colors(pale, tile, dark, "#a5a29a", chimney="#a5a29a"), 4.5, b, cap=[.3, 9.0, 1.0, 9.3], low=[(-1, 9.18, -1, .58, 0), (9.18, 14, 0, 7.0, 2.3)], seen="the front")
    # 22
    block, zinc, rusty = "#d2cfc6", "#b9c4ca", "#7a4a3c"
    F, L, R = wall(9.5), left(10.5), side(9.5, 10.5)
    b = gapped(saddle(0, 9.5, 0, 5.2, 10.5, 6.75, 12.4, 6.75, 6.2, block, zinc, .7, (.35, .35)), 1.4, 7.9, 1.8) + [slab(1.5, 7.8, 0, 3.8, 6.2, 8.35, block), sheet(1.2, 8.1, -.75, 3.9, 8.1, 10.95, zinc, over=0, thick=.1)] + [q for ln, n, y_ in ((F, 9.5, 6.3), (L, 10.5, 6.3), (R, 10.5, 6.3)) for q in blockwork(ln, 0, n, .1, y_, "#a5a198", .3, .6)] + joints(R, 1.6, 8.9, [6.6 + .35 * k for k in range(5)], "#a5a198") + joints(R, 3.4, 7.1, [8.6 + .35 * k for k in range(5)], "#a5a198")
    b += lit(F, [(2.6, 1.25, 4.3, 5.6, 2), (6.96, 1.6, 4.3, 5.75, 2)], WHITE) + lit(F, [(2.6, 1.25, 1.85, 3.1, 1)], "#3f3a38", glass="#3a3f42") + [on(F, 5.2, 8.7, .1, 3.0, "#6a5048", out=.02), on(F, 7.0, 8.65, .12, 2.95, "#7d2f28", out=.05, pattern="timber_upright"), on(F, 5.2, 8.7, 3.0, 3.5, "#5a4a44", out=.04), on(F, 3.8, 4.7, 6.5, 8.1, "#4a3a34", out=.03), on(F, 6.6, 6.9, 7.2, 7.9, "#5a4a40", out=.03)]
    b += [slab(1.6, 7.9, -1.1, 0, 6.2, 6.3, "#8a6a50")] + [slab(1.7 + .85 * k, 1.8 + .85 * k, -1.2, 0, 6.05, 6.2, "#7a5a44") for k in range(8)] + stack(4.6, 4.6, 11.6, 13.5, "#c4c0b6", .95, .7, pattern="brick")
    b += [slab(11.5, 15.2, 1.0, 5.0, 0, 2.6, "#8a7560", pattern="brick"), sheet(11.5, 15.2, 1.0, 5.0, 3.1, 2.7, "#9a6a50", axis="t", over=.2, thick=.08)] + [slab(-4.2, -.4, -1.5, 1.0, .0, 2.9, "#6a5648", pattern="timber_upright"), slab(-4.4, -.2, -1.8, 1.2, 2.9, 3.05, "#5a463c")] + [slab(t, t + 1.0, -8.4, -8.35, 0, y_, c) for t, y_, c in ((1.4, 1.9, "#7a4030"), (3.6, 1.6, "#8a4a38"), (4.8, 1.4, "#6d382c"), (6.0, 1.7, "#8a5040"))] + clump(1.6, -11.0, 1.8, .9, "#c9b59a", "#b5a08a")
    b += lane((3.4, -12.6), (18.0, -12.4), "iron", "#4a2c26", None, ("#8a8680", .15), 1.3, 3.0)
    sep("252114471", "Nieotynkowany dom z białych bloczków, ul. Łąkowa 22", "a tall house of white blocks never rendered, under a zinc sheet roof: a long dormer with a boarded door that opens on a rough timber platform, white windows, below them a workshop gate half open with a claret wing; piles of iron and boards by the wall, a brick shed beside it.",
        [22.9689300, 53.8500122], 9.5, 10.5, colors(block, zinc, WHITE, "#a5a198", chimney="#c4c0b6"), 6.2, b, cap=[.2, 9.3, .2, 10.3], seen="the front and the right wall")
    # the barn
    plank, ash, rustred = "#6a5648", "#b0a898", "#8f5040"
    F, G, R, L = ((0, .3), (12.8, -.08)), wall(6.8, .05, 12.8), side(19.55, 8.4), left(8.4)
    b = grained(saddle(0, 12.8, .3, 4.2, 8.4, 3.75, 8.45, 3.75, 3.1, plank, rustred, .55, (.3, .25)), plank, "timber_upright") + saddle(12.8, 19.55, .05, 4.2, 8.4, 4.4, 7.25, 4.4, 3.9, ash, zinc, .4, (0, .35))
    b += [on(q, 0, n, .02, 3.15, plank, out=.03, pattern="timber_upright") for q, n in ((((0, .3), (12.8, -.08)), 12.8), (L, 8.2))] + blockwork(G, 0, 6.75, .1, 4.2, "#857e72", .3, .55, .02) + blockwork(R, 0, 8.4, .1, 4.2, "#857e72", .3, .55, .02) + [on(G, s - w_ / 2, s + w_ / 2, a, z_, c, out=.05) for s, w_, a, z_, c in ((1.19, .8, 3.25, 3.95, "#5a463a"), (5.58, .6, 3.25, 3.85, "#5a463a"), (1.73, .7, 1.9, 2.55, "#26241f"), (4.88, .62, 1.9, 2.5, "#26241f"))]
    b += [on(F, a, z_, .05, h_, "#a5aeb2", out=.07) for a, z_, h_ in ((.3, 4.4, .75), (6.7, 12.7, .95))] + [on(F, 5.0, 6.5, .1, 2.9, "#5a483c", out=.06, pattern="timber_upright")] + [on(R, 2.0, 2.6, 1.9, 2.5, "#26241f", out=.03)] + tree(21.2, 3.0, 4.4, .6, 5.2) + clump(20.6, -.6, 2.6, 2.4, "#5f8038", "#6d9044") + clump(-2.6, 2.0, 3.0, 4.0, "#4d7032", "#5a803a") + gate((20.2, -1.8), (22.6, -2.4), 1.5, "#6a4034")
    sep("440236844", "Drewniana stodoła z murowaną oborą, ul. Łąkowa", "an old barn of dark upright boards under a rusty sheet roof, its foot patched with corrugated zinc; joined to it a stable of bare concrete blocks under a lower grey roof, with four little openings.",
        [22.9683005, 53.8496399], 19.6, 8.4, colors(ash, rustred, "#5a463a", "#857e72"), 3.1, b, cap=[.3, 19.3, .5, 8.1], seen="the front and the right end")
    # 9
    sage, wine, maroon = "#cfc8b0", "#8a4648", "#4a302c"
    F, G, L, R, S = wall(4.4), wall(4.6, 1.4, 4.4), left(9.5), ((9.0, 1.4), (9.0, 9.5)), ((4.4, 0), (4.4, 1.4))
    b = [slab(0, 9.0, 1.4, 9.5, 3.3, 7.4, sage)] + saddle(0, 9.0, 1.4, 5.4, 9.5, 7.5, 9.1, 7.5, 7.3, sage, maroon, .35, (.3, .3)) + [slab(-.15, 4.6, -.15, 1.4, 3.3, 3.5, maroon), slab(4.4, 5.9, -.1, 1.4, 3.3, 3.45, maroon)] + foot((F, G, L, R, S), .75, wine)
    b += lit(F, [(2.35, 1.85, 1.45, 2.8, 3)], WHITE, sill=maroon) + lit(G, [(2.1, 1.85, 1.45, 2.9, 3), (2.05, 1.8, 4.4, 5.95, 3)], WHITE, sill=maroon) + [on(wall(4.4, 1.4), .35, 4.05, 3.6, 6.5, "#b9b29c", out=.02)] + lit(wall(4.4, 1.4), [(2.0, 1.05, 4.4, 5.8, 2)], WHITE) + leaf(wall(4.4, 1.4), 2.95, .75, 3.6, 5.8, "#e9e9e6", WHITE, ((.15, .85, .35, .93),)) + leaf(S, .8, .85, .8, 2.75, "#e4e2dc", WHITE)
    b += grid(((-.1, -.1), (4.5, -.1)), 0, 4.6, 3.5, 1.0, "iron", "#8a4a40") + grid(((-.08, 1.4), (-.08, -.1)), 0, 1.5, 3.5, 1.0, "iron", "#8a4a40") + dish(3.7, .7, 5.0, .48) + [slab(4.45, 5.7, .1, 1.4, 0, .8, wine, top="#a59a90")] + flight(7.6, 5.7, 0, .8, .1, 1.35, "#a59a90", 5, "#5a3a34")
    b += lit(L, [(6.35, 1.55, 4.4, 6.05, 1), (6.2, 1.4, 1.75, 3.15, 1)], "#6d5a4c") + [on(L, 6.1, 7.0, 6.35, 7.1, "#5a4a44", out=.03), on(L, 2.8, 3.6, 6.4, 6.95, "#5a4a44", out=.03), on(L, 1.2, 2.2, .1, .65, "#4a4240", out=.05), on(L, 5.9, 6.9, .1, .65, "#4a4240", out=.05), on(G, 3.7, 4.2, .9, 1.7, "#e9e9e6", out=.08)] + lit(R, [(4.0, 1.4, 1.5, 2.9, 2), (4.0, 1.4, 4.4, 5.9, 2)], WHITE) + [slab(.08, .2, -.14, -.02, .1, 3.3, "#6a4a40"), slab(-.1, .0, 1.25, 1.38, 3.5, 7.4, "#6a4a40")]
    b += lane((.6, -3.6), (13.6, -2.9), "pales", "#8a3a34", "#7a322d", ("#a59f94", .22), 1.15, 2.4, "#7a322d", wide=.1) + gate((-3.4, -3.8), (.3, -3.6), 1.2, "#8a3a34") + [q for d in (3.0, 5.4) for q in clump(-3.4, d, 2.6, 2.2, "#c4344a", "#5f8a3c")] + clump(11.0, .6, 3.4, 2.4, "#6d8f44", "#7a9a4c") + [slab(-2.8, -.1, -3.6, 9.4, 0, .05, "#a55a50")]
    sep("252115464", "Kostka z tarasem nad pokojem, ul. Łąkowa 9", "a cube house in greenish cream render on a wine-red base: the front room stands forward and carries a terrace with a rust-red balustrade before a shallow niche, a white dish beside it; wide white windows in three lights, steps with an iron rail, red pales, red roses along the drive.",
        [22.9673298, 53.8488384], 9.0, 9.5, colors(sage, maroon, WHITE, wine), 3.3, b, cap=[.2, 4.2, .2, 9.3], low=[(4.42, 10, -1, 1.38, 0)], seen="the front and the left wall")


def ludowa(street):
    """Ludowa and the corner of Limanowskiego. Number 4 stands behind a wall of thujas."""
    sep = houses(street("ulica Ludowa", "2024-09"))
    old = houses(street("ulica Ludowa", "2012-07"))
    # 8
    siding, bare, tin, soil = "#e9e8e4", "#8f8880", "#5a4a44", "#5f4a42"
    F, L, R = wall(12.1), left(8.1), side(12.1, 8.1)
    b = saddle(0, 12.1, 0, 4.1, 8.1, 6.85, 8.5, 6.85, 6.6, bare, tin, .45, (.4, .4)) + [on(F, 0, 5.4, .55, 6.75, siding, out=.03, pattern="timber"), on(L, 0, 8.1, .55, 6.75, siding, out=.03, pattern="timber"), face(L, [(0, 6.75), (8.1, 6.75), (4.0, 8.4)], siding, out=.03, pattern="timber")] + foot((F, L), .55, soil)
    b += lit(F, [(1.4, .8, 1.5, 2.95, 2), (3.6, 1.05, 1.5, 2.95, 2), (1.3, .85, 4.45, 5.65, 2), (3.5, 1.05, 4.45, 5.7, 2)], WHITE, "#6a4a40", .06, .055, sill="#6a4a40") + lit(F, [(7.73, 1.3, 1.5, 2.9, 2), (10.2, .8, 1.5, 2.75, 1), (7.73, 1.35, 4.0, 5.45, 2), (10.13, 1.3, 4.0, 5.4, 2)], WHITE) + lit(R, [(5.4, 1.1, 4.25, 5.6, 1)], WHITE) + leaf(R, 5.2, .95, .95, 2.75, "#6a3a30") + [on(F, 11.1, 11.35, 2.1, 2.45, "#2c4a9a", out=.03), on(F, .35, .6, 2.2, 2.55, "#2c3a6a", out=.045)]
    b += [slab(12.1, 14.6, 4.4, 7.4, 0, .9, "#8a857c", top="#a5a096"), sheet(12.1, 15.0, 4.2, 7.6, 3.3, 2.8, "#5a4a3c", axis="t", over=0, thick=.08), slab(12.2, 14.5, 7.25, 7.35, .9, 2.9, "#c08a4c", pattern="timber")] + posts((14.7,), 4.4, .9, 2.8, "#5a4638", .1) + steps(12.5, 13.8, 2.3, 4.4, .88, 5, "#9a958a", "#3a3634") + grid(((14.55, 4.45), (14.55, 7.3)), 0, 2.85, .9, .95, "iron", "#3a3634")
    b += [slab(-.02, .1, -.16, -.03, .1, 6.6, "#7a4a40"), slab(12.05, 12.17, -.16, -.03, .1, 6.6, "#8a9098")] + [q for t, d, w, h in ((13.4, -1.4, 3.2, 1.3), (12.0, -1.8, 2.2, .8)) for q in clump(t, d, w, h, "#9a8f82", "#7a6a5c")] + [q for t, w, h in ((6.6, 1.6, 2.9), (9.4, 2.4, 3.6)) for q in tree(t, -1.7, w, .9, h, ("#6d8a44", "#5a7a3c", "#7a9650"))] + clump(4.6, -1.8, 2.4, 2.5, "#7f98a0", "#6d8a90") + clump(2.0, -1.6, 2.0, 1.0, "#5f8a34", "#7a9a40") + clump(-.6, -1.4, 2.4, .9, "#c98a3c", "#7a8c44")
    b += net((-1.6, -2.6), (4.4, -2.7), "#4a4a5a", high=1.3) + net((4.6, -2.7), (15.4, -3.4), "#6a5a50", high=1.3)
    sep("439594788", "Bliźniak: połowa w sidingu, połowa w szarym tynku, ul. Ludowa 8", "a two-storey twin house whose halves went different ways: the left is clad in white siding with brown surrounds, the right stayed in dark grey render with a porch of boards on its side; a blue-green cypress and apple trees before it, a heap of old boards behind the mesh fence.",
        [22.9970262, 53.8396534], 12.1, 8.1, colors(bare, tin, WHITE, "#7a746c"), 6.6, b, cap=[.2, 11.9, .2, 7.9], seen="the front and the right wall in September 2024, the left one in July 2012")
    # the low white house on the corner
    milk, bordo, cocoa = "#e6e4de", "#7a2f34", "#5a2f2a"
    F, L, R = wall(6.7), left(9.2), ((4.5, 3.6), (4.5, 9.2))
    b = grained(gabled(4.5, 9.2, (2.35, 2.55), (2.15, 4.65), milk, bordo, base=2.0, over=.35, out=.35, back=.3), milk, "timber") + grained([wedge(4.5, 6.7, 0, 3.6, 0, 2.5, 1.95, milk, axis="t")], milk, "timber") + [sheet(4.4, 7.0, -.35, 3.8, 2.6, 1.95, bordo, axis="t", over=0, thick=.12)] + [face(((0, -.36), (6.7, -.36)), ring([(4.4, 2.42), (7.0, 1.78), (7.0, 2.05), (4.4, 2.72)]), bordo, out=.03, near=-.02)]
    b += [on(q, 0, n, .02, 2.05, milk, out=.012, pattern="timber") for q, n in ((F, 6.7), (L, 9.2))] + lit(F, [(5.53, .55, .75, 1.6, 1)], WHITE, "#5a2f3a", .09) + lit(F, [(2.0, .42, 2.95, 3.6, 1)], cocoa) + [on(F, 0, 4.5, 2.2, 2.27, "#9a8f88", out=.03), on(F, 4.42, 4.5, .1, 2.2, "#c9c4bc", out=.03)] + lit(L, [(2.4, .9, .8, 1.8, 2), (6.4, .9, .8, 1.8, 2)], WHITE, cocoa, .08) + lit(R, [(2.6, .9, .8, 1.8, 2)], WHITE, cocoa, .08) + stack(2.3, 4.6, 4.2, 5.4, "#8a7a6c", .5, .5, pattern="brick")
    b += net((-1.4, -1.2), (8.4, -1.6), "#4a5058", high=1.05, step=.25) + [q for k in range(7) for q in clump(.2 + 1.1 * k, -.7, .9, .5, ("#7a9a48", "#c4702c", "#8a5a7a")[k % 3], "#6d8c44")] + clump(7.7, .4, 1.4, 1.5, "#c45a9a", "#7a9a48")
    sep("439594900", "Niski biały dom na rogu, ul. Ludowa", "a low old house clad in white boards, its gable to the street under a claret sheet roof that runs on over a lean-to at the side in one long edge; a single small window with a brown surround there and a tiny one in the peak.",
        [22.9972386, 53.8397148], 6.7, 9.2, colors(milk, bordo, cocoa, "#a59f94", chimney="#8a7a6c"), 2.0, b, cap=[.2, 4.3, .2, 9.0], low=[(4.5, 6.7, 0, 3.6, 1.9), (4.52, 8, 3.62, 11, 0)], seen="the gable")
    # the near part of the house across the road
    white, choc, band = "#e6e4de", "#54403a", "#8f8883"
    F, W, S, E, R = ((3.0, .3), (7.8, 0)), ((3.3, 5.8), (3.05, .3)), wall(3.2, 5.85), ((0, 7.5), (0, 5.9)), ((7.85, 0), (7.9, 3.4))
    b = [body([(3.1, .05), (7.8, .05), (7.8, 2.4), (5.45, 5.0), (3.1, 2.4)], .28, 7.5, white), pitch(2.75, 2.03, 5.45, 5.02, 0, 7.6, choc, .12), pitch(5.45, 5.02, 8.15, 2.03, 0, 7.6, choc, .12)]
    b += [q for k in range(14) for d in [.25 + .54 * k] for q in (pitch(2.76, 2.16, 5.45, 5.14, d, d + .04, "#8a6a58", .05), pitch(5.45, 5.14, 8.14, 2.16, d, d + .04, "#8a6a58", .05))]
    b += lit(W, [(.5, .55, .95, 2.0, 1), (2.35, .95, .9, 2.0, 1)], WHITE, glass="#8a8783", sill=choc) + [on(W, 2.95, 5.45, .85, 2.1, band, out=.03)] + [on(W, 2.95, 5.45, y, y + .06, white, out=.045) for y in (1.25, 1.67)] + [on(W, 5.36, 5.48, .1, 2.1, "#3f302c", out=.12)] + foot((W, F), .2, "#8f8b84")
    b += lit(F, [(1.4, .8, .7, 2.0, 1)], WHITE, glass="#8a8783", sill=choc) + [wedge(0, 3.3, 5.85, 7.5, 0, 2.5, 4.1, white), sheet(0, 3.3, 5.85, 7.5, 2.55, 4.15, choc, over=.2), on(E, 0, 1.6, .05, 2.5, "#c9bca8", out=.03, pattern="timber")] + lit(S, [(1.75, .5, .8, 2.0, 1)], WHITE, glass="#8a8783", sill=choc)
    b += [wedge(7.85, 9.9, 3.4, 7.5, 0, 2.4, 2.9, white), sheet(7.85, 9.9, 3.4, 7.5, 2.5, 3.0, choc, over=.15)] + lit(wall(2.0, 3.4, 7.88), [(1.0, .8, .9, 2.0, 1)], choc) + stack(5.45, 5.6, 4.7, 5.8, "#7a7672", .45, .45)
    b += net((1.2, 5.4), (1.0, .2), "#4f7a50", high=1.0) + [q for k in range(5) for q in clump(1.9, .7 + 1.0 * k, 1.1, .75, ("#d8a83c", "#8a9a44")[k % 2], "#7a8c44")]
    sep("439595297", "Bliższa część domu z blaszanym dachem, ul. Limanowskiego 3", "the near part of a low old house, done up anew: white walls with a broad grey band drawn in three stripes, two small windows, a steep roof of dark brown sheet with standing seams; a mesh fence and yellow cone flowers before it. The gable away from the road is known only from July 2012, when it was cream.",
        [22.9975041, 53.8397922], 10.0, 7.5, colors(white, choc, WHITE, "#8f8b84"), .05, b, cap=[3.5, 7.5, .6, 7.3], low=[(-1, 2.98, -1, 5.78, 0), (7.92, 11, -1, 3.28, 0)], seen="the side to the road")
    # 10
    chalk, lichen = "#d6d5cf", "#6a6a60"
    F, L, R, W, G = wall(4.7, 0, 5.1), ((5.1, 6.3), (5.1, 0)), ((9.75, 0), (9.75, 9.4)), wall(5.1, 6.35), ((0, 9.4), (0, 6.4))
    b = grained(gabled(9.75, 9.4, (2.3, 2.3), (7.43, 5.35), chalk, lichen, base=1.8, t0=5.1, over=.35, out=.3, back=.3), chalk, "timber") + grained(saddle(0, 5.2, 6.35, 7.9, 9.4, 2.3, 3.7, 2.3, 1.8, chalk, lichen, .3, (.25, 0)), chalk, "timber") + seams(-.2, 5.0, 6.1, 7.9, 2.1, 3.7, "#58584f", .9)
    b += [on(q, 0, n, .25, 1.95, chalk, out=.015, pattern="timber") for q, n in ((F, 4.65), (L, 6.3), (R, 9.4), (W, 5.1), (G, 3.0))] + [slab(5.0, 9.85, -.28, .02, 1.95, 2.05, "#8a8c86"), body([(6.85, 4.55), (8.0, 4.55), (7.43, 5.2)], -.24, .0, "#a5a49a"), on(((5.1, -.3), (9.75, -.3)), 1.55, 3.1, 4.45, 4.62, "#7a7466", out=.04), on(((5.1, -.3), (9.75, -.3)), 2.29, 2.36, 2.0, 5.9, "#7a5a40", out=.08, near=.04)]
    b += lit(F, [(3.1, .85, .5, 1.75, 2)], "#e4e2dc", chalk, .12) + [on(F, 2.7, 3.5, 1.3, 1.36, "#e4e2dc", out=.09)] + lit(R, [(2.4, .85, .5, 1.7, 2), (6.4, .85, .5, 1.7, 2)], "#e4e2dc", chalk, .12) + lit(L, [(3.0, .85, .5, 1.7, 2)], "#e4e2dc") + stack(7.6, 5.6, 4.8, 5.95, "#8a8074", .55, .5, pattern="brick") + stack(2.6, 7.9, 3.5, 4.3, "#8a4a3c", .22, .22) + foot((F, L, R, W), .25, "#7a776c") + [slab(4.86, 4.98, -.28, -.16, .1, 2.1, "#7a7c78")]
    b += lane((-6.0, -1.4), (4.2, -1.5), "pales", "#8a7a64", None, None, 1.05, 2.4) + lane((9.9, -.9), (15.2, .4), "pales", "#a5946f", None, None, .95, 2.4) + tree(-3.2, 2.0, 3.6, 2.2, 7.6, ("#4a7034", "#557c3a", "#3f632c"))
    old("439594680", "Drewniany domek w białym sidingu, ul. Ludowa 10", "a little old timber house clad in white boards gone green at the foot of the gable: the peak is closed by a small board hood under a lightning rod, a single white window stands off centre, a long lower wing under tarred sheet runs back to the left; leaning pales.",
        [22.9975299, 53.8397177], 11.1, 9.4, colors(chalk, lichen, "#e4e2dc", "#7a776c", chimney="#8a8074"), 1.8, b, cap=[5.3, 9.6, .2, 9.2], low=[(-1, 5.08, -1, 6.33, 0), (9.78, 13, 2.8, 5.7, 0)], seen="the gable and the wing on the left")


def podworza(street):
    """Yard buildings that stand open to a street."""
    skr = houses(street("ulica Skrajna", "2013-05"))
    zie = houses(street("ulica Ziemiańska", "2013-05"))
    grey, slate, post = "#a9adb0", "#5a5e60", "#4a3a34"
    F = wall(9.8)
    b = grained([wedge(0, 9.8, 0, 4.4, 2.4, 2.95, 3.3, grey), wedge(7.3, 9.8, 4.4, 8.6, 0, 3.3, 3.1, grey)], grey, "timber") + [on(F, 0, 9.8, .02, 2.5, grey, out=.012, pattern="timber"), sheet(0, 9.8, 0, 4.4, 3.0, 3.35, slate, over=.35), sheet(7.3, 9.8, 4.4, 8.6, 3.35, 3.15, slate, over=.2)] + [slab(t, t + .16, -.4, -.05, 2.3, 2.9, "#7d8488") for t in (2.6, 5.6)] + [q for a, z in ((.1, 3.0), (3.1, 6.1), (6.2, 9.4)) for q in gate((a, -.5), (z, -.5), 1.6, post, n=4)]
    b += lit(left(4.4), [(2.0, .8, 1.4, 2.0, 1)], WHITE) + [q for t, d, w, h in ((11.6, -.6, 2.8, 3.8), (12.8, 1.6, 3.0, 4.4)) for q in clump(t, d, w, h, "#6d8f3c", "#7f9f48")] + posts((-2.6, -.4), .2, 0, 2.9, "#6a5a4c", .14) + [slab(-2.9, -.05, -.1, 3.6, 2.9, 3.0, "#5a5450")]
    skr("440237147", "Garaże w szarym sidingu, ul. Skrajna", "a long low building clad in grey boards under one slope of sheet, with a fence of three iron frames drawn up before it.",
        [22.9637639, 53.8520114], 9.8, 8.6, colors(grey, slate, WHITE, "#7d8488"), 2.4, b, cap=[.2, 9.6, .2, 4.2], low=[(-1, 7.28, 4.42, 10, 0), (7.3, 9.8, 4.42, 8.6, 2.4)])
    wood, zinc = "#6f6256", "#a9b0b0"
    F, L, R = wall(5.4), left(24.6), side(5.4, 24.6)
    b = grained([wedge(0, 5.4, 0, 24.6, 2.2, 3.95, 2.65, wood, axis="t")], wood, "timber_upright") + [on(q, 0, n, .02, 2.25, wood, out=.012, pattern="timber_upright") for q, n in ((F, 5.4), (L, 24.6), (R, 24.6))] + [sheet(0, 5.4, 0, 24.6, 4.0, 2.7, zinc, axis="t", over=.35, thick=.08)] + [on(R, 1.6 + 3.9 * k, 3.1 + 3.9 * k, .05, 2.05, ("#5a4a40", "#7a6a58", "#63564a")[k % 3], out=.05, pattern="timber_upright") for k in range(6)] + [on(R, 1.5 + 3.9 * k, 3.2 + 3.9 * k, 2.05, 2.15, "#4a3c34", out=.06) for k in range(6)]
    b += [on(R, .5, .9, 1.3, 1.9, "#d9d8d2", out=.04)] + net((5.8, -2.6), (8.4, -2.6), "#6a4a40", high=1.4) + gate((8.6, -2.6), (11.6, -3.6), 1.35, "#7a5040") + [q for k in range(3) for q in clump(-1.8, .6 + 2.6 * k, 2.8, 3.6, "#6d8c3c", "#7f9c48")] + posts((5.75,), .1, 0, 5.6, "#7a6a5c", .16)
    skr("440236523", "Rząd drewnianych komórek, ul. Skrajna", "a long row of sheds of weathered boards under one slope of zinc sheet, six doors in a line along the grass track.",
        [22.9636592, 53.8519748], 5.4, 24.6, colors(wood, zinc, WHITE, "#5a5048"), 2.2, b, cap=[.2, 5.2, .2, 24.4], seen="the long side with the doors")
    plank, rustz = "#7d7168", "#a59a94"
    F, L, R = wall(6.8), left(10.0), side(6.85, 10.0)
    b = grained([body([(0, 3.0), (6.8, 3.0), (6.8, 3.4), (3.4, 6.15), (0, 3.4)], 0, 10.0, plank)], plank, "timber_upright") + [pitch(-.8, 2.8, 3.4, 6.2, -.55, 10.4, rustz, .09), pitch(3.4, 6.2, 7.6, 2.8, -.55, 10.4, rustz, .09)]
    b += [on(F, .02 + .27 * k, .235 + .27 * k, .05 + .03 * (k * 5 % 4), 3.0, ("#7d7168", "#6d6058", "#857a70", "#73665c")[k * 3 % 4], out=.04, near=-.02) for k in range(25)] + [on(q, 0, n, .05, 3.0, "#3a332e", out=-.02, near=-.05) for q, n in ((F, 6.8),)] + [on(F, .4, 6.6, 2.92, 3.12, "#6a5c50", out=.1)]
    b += posts((6.78,), .05, 0, 3.4, "#6a5a4c", .18) + [slab(6.7, 6.86, d, d + .16, 0, 3.4, "#6a5a4c") for d in (2.0, 4.0, 6.0, 8.0, 9.8)] + [on(R, 0, 6.0, 1.5, 1.62, "#6a5a4c", out=.06), slab(3.2, 6.6, 4.6, 8.0, 0, 1.4, "#b59a62"), on(R, 6.2, 7.3, .05, 2.2, "#a9b0b0", out=.03)] + [on(L, .02 + .3 * k, .27 + .3 * k, .05, 3.0, ("#7d7168", "#6d6058", "#857a70")[k % 3], out=.03, near=-.03) for k in range(33)]
    b += tree(13.0, 2.4, 6.2, 1.6, 8.2, ("#7a9c3c", "#8aac48", "#6d8f34")) + gate((6.9, -1.6), (10.0, -.8), 1.2, "#7a4438") + [on(((10.2, -.6), (17.0, 1.6)), 0, 7.1, y_, y_ + .16, "#7a6a5c", out=.04, near=-.04) for y_ in (.7, 1.05)] + posts((10.2,), -.6, 0, 1.4, "#6a5a4c", .16)
    zie("440236447", "Stodoła z prześwitującymi deskami, ul. Ziemiańska", "a field barn of old grey boards standing so far apart that the light comes through, its long side open between posts over the straw; a dull zinc roof, an iron gate and a pear tree beside it.",
        [22.9588182, 53.8390936], 6.9, 10.0, colors("#7d7168", rustz, plank, "#5a5048"), .05, b, cap=[.2, 6.6, .2, 9.8], seen="the end and the open side")


def sklepy(street):
    """Two rows of shops between Ziemiańska and the main road: their backs are the front of Ziemiańska."""
    sep = houses(street("ulica Ziemiańska", "2024-09"))
    steel, dark, pale, wood = "#77797e", "#3c3f44", "#b9bcc2", "#5c3428"
    M = ("#5c3428", "#6b3e30", "#4f2c23")

    def row(w, d, panels, pipes, doors, lines, c, a, half, tall, shops):
        """The long back wall: plates with level joints, boards of dark timber, crossed pale lines, pipes, doors and the triangular ridge."""
        F, L, R = wall(w), left(d), side(w, d)
        b = [slab(-.05, w + .05, -.06, d + .05, 5.95, 6.15, dark)] + [q for ln, n in ((F, w), (L, d), (R, d)) for q in joints(ln, .05, n - .05, (1.15, 2.1, 3.05, 4.0, 4.95), "#686a6f", .035 if ln == F else .075, .03)] + foot((F, L, R), .22, pale)
        b += [q for s, wide in panels for q in [on(F, s - wide / 2, s + wide / 2, 2.5, 5.45, wood, out=.05)] + [on(F, s - wide / 2 + .02, s + wide / 2 - .02, 2.5 + .148 * k, 2.63 + .148 * k, M[k * 7 % 3], out=.056) for k in range(20)]]
        b += [slab(t - .07, t + .07, -.17, -.02, .1, 6.0, dark) for t in pipes] + [on(F, s - wide / 2, s + wide / 2, .22, 2.4, "#6a6c71", out=.04) for s, wide in doors]
        b += [face(F, ring([(p, .3), (p + .13, .3), (q + .13, 5.85), (q, 5.85)]), pale, out=.045 + .006 * (k % 2)) for k, (p, q) in enumerate(lines)]
        b += [body([(c - half, 6.0), (c + half, 6.0), (c, a)], .15, d - .15, "#8a9090", top="#c4c9c9")]
        b += [on(((0, .15), (w, .15)), c - half * (1 - (y_ - 6.0) / (a - 6.0)) + .1, c + half * (1 - (y_ - 6.0) / (a - 6.0)) - .1, y_, y_ + .1, "#737979", out=.04) for y_ in [6.2 + .36 * k for k in range(int((a - 6.8) / .36))]]
        b += [pitch(c - half - .1, 5.95, c, a + .02, .05, d - .05, "#c4c9c9", .1), pitch(c, a + .02, c + half + .1, 5.95, .05, d - .05, "#c4c9c9", .1), slab(tall[0], tall[1], tall[2], tall[3], 6.0, 7.3, "#6d6f74")]
        for B, long, n in shops:                                                  # the side of the car park: glazed fronts between plates, blank boards above
            for k in range(n):
                s0, z0 = long * k / n + 1.0, long * (k + 1) / n - 1.0
                b += lit(B, [((s0 + z0) / 2, z0 - s0 - 1.2, .15, 2.9, max(3, round((z0 - s0) / 1.6)))], dark, glass="#7f8f9a") + [on(B, s0, z0, 3.05, 3.3, "#8c3a34", out=.8), on(B, (s0 + z0) / 2 - 2.6, (s0 + z0) / 2 + 2.6, 3.9, 6.9, "#33363b", out=.25, near=-.2)] + [on(B, s0 - .9, s0 - .1, .2, 5.7, wood, out=.05)]
        return b

    cage = lambda t, z, d0, d1: [slab(t, z, d0, d1, .12, 1.3, "#6d7576"), *[slab(t + (z - t) * k / 4 - .04, t + (z - t) * k / 4 + .04, d0 - .03, d0, 0, 1.4, "#4a5052") for k in range(5)], slab(t, z, d0 - .03, d0, 1.32, 1.4, "#4a5052")]  # noqa: E731
    shelf = lambda s, z: [slab(s, z, -1.0, -.02, 2.55, 2.63, "#a5abb0"), *[slab(s + (z - s) * (k + .5) / 4 - .02, s + (z - s) * (k + .5) / 4 + .02, -.9, -.02, 2.75, 2.8, "#a5abb0") for k in range(4)]]  # noqa: E731
    crates = lambda t, z: [slab(t + (z - t) * k / 3, t + (z - t) * (k + .92) / 3, -.9, -.1, 0, y_, c) for k, (y_, c) in enumerate(((1.0, "#d9dfe2"), (1.35, "#c4d0d8"), (1.0, "#e4e8ea")))]  # noqa: E731
    b = row(54.6, 29.2, ((5.2, 2.7), (17.6, 4.5), (27.3, 4.6), (38.5, 4.7), (49.0, 4.8), (2.0, 2.4)), (.5, 13.4, 24.3, 35.4, 46.0, 54.1), ((21.0, 1.15), (22.9, 1.25), (26.1, 1.2), (30.6, 1.05), (32.0, 1.1), (43.0, 1.0)), ((9.4, 10.1), (10.7, 9.9), (21.8, 21.6), (22.2, 22.9), (33.3, 32.4), (32.6, 33.2), (43.9, 43.2), (44.6, 43.9), (52.0, 51.6), (52.7, 52.3)), 24.6, 12.1, 4.95, (.05, .3, .1, 29), ((((54.6, 29.2), (0, 29.2)), 54.6, 4),))
    b += [slab(9.6, 14.6, -3.0, -1.0, 0, 2.1, "#c4c7ca"), slab(9.5, 14.7, -3.1, -.9, 2.1, 2.25, "#6a6c70"), on(((9.6, -3.0), (14.6, -3.0)), .4, 1.3, .2, 1.9, "#6d757d", out=.03), on(((9.6, -3.0), (14.6, -3.0)), 2.4, 3.3, .2, 1.9, "#6d757d", out=.03)] + cage(15.2, 19.0, -2.0, -.6) + crates(18.9, 20.4) + shelf(27.4, 30.2) + shelf(31.4, 33.2) + cage(44.6, 48.2, -2.0, -.6) + cage(40.6, 44.2, -2.0, -.6) + crates(36.2, 37.6) + shelf(44.0, 47.2)
    b += [slab(t, t + .08, -.7, -.62, 0, 7.6, "#a5abb0") for t in (53.0, 53.6)] + [slab(53.0, 53.68, -.7, -.62, .4 + .5 * k, .46 + .5 * k, "#a5abb0") for k in range(14)] + [slab(52.7, 54.0, -1.1, -.2, y_, y_ + .06, "#a5abb0") for y_ in (4.2, 5.2, 6.4, 7.5)] + [slab(54.35, 54.55, .1, 29.0, 6.0, 7.6, steel)] + [slab(0, 54.6, -3.4, -.05, 0, .05, "#b5b0a8")]
    sep("1168894614", "Pawilon handlowy z trójkątnym dachem, ul. Ziemiańska 1", "the long back wall of a row of shops: grey plates with six boards of dark timber between crossed pale lines, a great triangle of ribbed sheet standing over the middle, service doors, cages for waste paper, a ladder at the end; the glazed fronts look to the car park on the other side. The signs and the greetings painted on the boards are left out.",
        [22.9671385, 53.8355585], 54.6, 29.2, colors(steel, "#8f9396", dark, pale), 6.0, b, cap=[.2, 54.4, .2, 29.0], seen="the wall to Ziemiańska and, from the main road, the glazed fronts")
    b = row(38.9, 29.2, ((5.2, 2.7), (17.0, 4.7), (29.3, 4.9), (36.4, 2.4)), (.4, 12.5, 25.0, 34.2, 38.4), (), ((8.6, 9.2), (13.2, 12.9), (14.1, 13.4), (21.7, 20.3), (25.0, 25.5), (32.5, 32.9), (33.9, 34.7), (34.3, 33.8)), 20.3, 11.85, 4.9, (.05, .3, .1, 29), ((((38.9, 36.1), (14.0, 36.1)), 24.9, 2), (((14.0, 29.2), (0, 29.2)), 14.0, 1)))
    b += cage(7.2, 13.1, -1.9, -.6) + crates(17.0, 18.8) + shelf(9.4, 12.6) + [wedge(14.0, 38.9, 29.2, 36.1, 0, 6.0, 6.0, steel), slab(13.95, 38.95, 29.2, 36.15, 5.95, 6.15, dark), slab(0, 38.9, -3.4, -.05, 0, .05, "#b5b0a8")]
    sep("1085184728", "Mniejszy pawilon z trójkątnym dachem, ul. Ziemiańska 1A", "the shorter of the two rows of shops, built to the same drawing: grey plates, three boards of dark timber, crossed pale lines and the triangle of ribbed sheet over the middle; the glazed fronts look to the car park. The signs and the greetings painted on the boards are left out.",
        [22.9665091, 53.8358090], 38.9, 36.1, colors(steel, "#8f9396", dark, pale), 6.0, b, cap=[.2, 38.7, .2, 29.0], low=[(-1, 13.98, 29.22, 38, 0)], seen="the wall to Ziemiańska; the other side from afar")


DATES.update({
    "978800654": (2000, 2010, "cream house with two dormers over a brick porch"),
    "978800647": (2000, 2010, "cream house with white corner stones and a wall dormer over the garage"),
    "978800645": (2006, 2012, "white house with a balcony gable over the door and a garage wing"),
    "978800704": (1998, 2010, "low house whose openings are edged with toothed brick"),
    "978800803": (2002, 2011, "white house with a tall brick gable at its entrance"),
    "978800821": (2006, 2012, "long house under graphite tiles with a hipped wing"),
    "978800723": (1995, 2008, "low beige house with its long back to the road"),
    "978800734": (2000, 2010, "house with a pointed window under a wall gable"),
    "978800714": (1998, 2008, "guest house of dark brick and timber boards"),
})


def gapped(blocks, t0, t1, dm):
    """The roof of `saddle` with its street slope open between t0 and t1 up to the depth dm, where a wall rises through the eave."""
    b, r = blocks[2], blocks[2]["rect_m"]
    (_, _, y0, _), (_, _, y1, _) = b["ends_m"]
    k = (y1 - y0) / (r[3] - r[2])
    return [q for i, q in enumerate(blocks) if i != 2] + [sheet(a, z, d, r[3], y0 + k * (d - r[2]), y1, b["color"], over=0, thick=.14) for a, z, d in ((r[0], t0, r[2]), (t0, t1, dm), (t1, r[1], r[2])) if z > a]


def toothed(line, s0, s1, y0, y1, color, step=.3):
    """An edge of brick teeth down both sides of an opening or a corner: every other course longer."""
    n = max(2, round((y1 - y0) / step))
    return [on(line, a, z, y0 + (y1 - y0) * k / n, y0 + (y1 - y0) * (k + 1) / n, color, out=.035) for k in range(n) for g in [.18 + .1 * (k % 2)] for a, z in ((s0 - g, s0), (s1, s1 + g))]


def kalmusowa(street):
    """Kalmusowa, a new street of villas by the wood."""
    sep = houses(street("ulica Kalmusowa", "2013-05"))
    # two dormers over a brick porch
    cream, coal, tawny, brick, orange = "#e4d9c2", "#46403d", "#7a4a2f", "#a88458", "#d9672f"
    F, N, G, H, R = wall(3.6, .7), wall(6.3, 3.2, 3.6), wall(8.3, .7, 12.4), wall(2.5, 4.8, 9.9), side(20.73, 9.4)
    b = saddle(0, 17.9, .7, 8.4, 14.1, 3.15, 10.4, 5.4, 2.8, cream, coal, .7, (.6, .35)) + [tent([(11.9, 0), (21.3, 0), (21.3, 10.0), (11.9, 10.0)], [(16.6, 4.7), (16.6, 7.2)], 2.9, 6.6, coal)]
    b += [q for c in (1.35, 5.7) for q in gablet(c - 1.15, c + 1.15, 1.6, 7.2, 3.7, 7.0, 8.5, cream, coal, over=.4, out=.45) + lit(wall(2.3, 1.6, c - 1.15), [(1.15, 1.45, 5.5, 7.0, 2)], tawny)]
    b += [slab(3.6, 9.9, 3.2, 4.8, 0, 3.0, cream), on(N, 0, 6.3, .02, 2.95, brick, out=.03, pattern="brick"), on(H, 0, 2.5, .02, 2.95, brick, out=.03, pattern="brick"), slab(3.6, 9.9, .7, 3.2, 2.95, 3.15, "#d9d0bc"), slab(3.6, 9.9, .3, 3.2, 0, .2, "#a59a8c")] + [prism([(round(4.0 + .24 * cos(pi * k / 6), 3), round(1.0 + .24 * sin(pi * k / 6), 3)) for k in range(12)], .2, 2.95, "#e9e4d8"), slab(3.72, 4.28, .72, 1.28, .2, .6, brick, pattern="brick"), slab(9.45, 9.85, .8, 1.2, .2, 2.95, cream)]
    b += lit(F, [(1.95, 1.7, .7, 2.3, 2)], tawny) + leaf(N, 2.25, 1.25, .2, 2.4, "#8a4426", tawny, ((.15, .4, .5, .92),)) + lit(H, [(1.25, 1.5, .95, 2.3, 2)], tawny) + gate_panel(G, 2.6, 6.0, 2.4, orange, "#b0501f") + foot((F, G, R), .45, brick, .04) + lit(R, [(5.0, 1.0, 1.4, 2.4, 1)], tawny) + lit(left(14), [(4.0, 1.5, .9, 2.4, 2), (9.0, 1.5, .9, 2.4, 2), (5.6, 1.4, 4.6, 6.2, 2)], tawny)
    b += stack(7.9, 6.2, 8.0, 11.9, brick, .75, .7, pattern="brick") + stack(10.6, 8.4, 9.8, 11.4, brick, .7, .6, pattern="brick") + skylight(10.4, 4.2, (.7, 3.2), (8.4, 10.45)) + skylight(11.5, 4.2, (.7, 3.2), (8.4, 10.45))
    b += [q for p, z, k_ in (((-7.4, -7.6), (3.3, -7.6), 3.4), ((7.0, -7.6), (12.4, -7.3), 6), ((21.0, -6.5), (23.6, -6.4), 2.6)) for q in lane(p, z, "iron", "#3a3a3c", "#e6e2da", ("#e6e2da", .55), 1.45, k_, "#b5aa9a", wide=.75)] + gate((3.8, -7.6), (6.4, -7.6), 1.45, "#3a3a3c") + gate((13.0, -7.2), (20.4, -6.6), 1.45, "#3a3a3c", fill="slats", n=9)
    b += [q for t, d, w, h, c in ((-1.4, -3.0, 2.4, 2.9, 0), (1.6, -4.6, 1.8, 2.6, 0), (6.6, -3.0, 1.3, 2.7, 0), (7.6, -3.6, 1.4, 3.0, 1), (12.0, -2.6, 1.5, 2.9, 1)) for q in cypress(t, d, w, h, ("#c9a03a", "#b5983c", "#d0ac44") if c else ("#4d7a3a", "#588644", "#456c34"))] + clump(9.6, -3.6, 3.0, 1.3, "#6d8c44", "#a55a4c") + [slab(12.8, 20.6, -6.4, .5, 0, .04, "#a59c94"), slab(4.0, 6.4, -7.4, .6, 0, .04, "#a59c94")]
    sep("978800654", "Kremowy dom z dwiema lukarnami, ul. Kalmusowa", "a cream villa under dark brown tiles: two gabled dormers side by side over a porch lined with yellow-brown brick and carried on a round white column, a hipped garage wing with a bright orange gate; white rendered piers with dark iron, golden thujas.",
        [22.9232985, 53.8649654], 20.7, 16.0, colors(cream, coal, tawny, brick, chimney=brick), 2.9, b, cap=[.2, 9.7, 5.0, 13.9], low=[(3.62, 9.88, -1, 3.18, 0), (9.92, 12.38, -1, 4.78, 0), (-1, .08, 6.9, 9.8, 0), (17.92, 22, 9.42, 17, 0)], seen="the front from both sides")
    # white corner stones
    vanilla, night, stone, wine = "#e2d8bd", "#37322f", "#efeeea", "#6d3a30"
    F, A, G, L, R = wall(4.3, 1.1), wall(2.8, 2.9, 4.3), wall(4.5, 0, 7.1), ((0, 11.0), (0, 1.1)), ((13.3, 2.4), (13.3, 11.0))
    b = saddle(0, 13.3, 1.1, 6.2, 11.3, 3.3, 8.5, 3.3, 3.0, vanilla, night, .6, (.55, .55)) + gablet(.35, 3.75, 1.09, 6.0, 3.0, 5.1, 7.1, vanilla, night, over=.55, out=.6) + gablet(7.1, 11.6, 0, 6.0, 3.0, 4.75, 7.15, vanilla, night, over=.6, out=.7)
    b += gate_panel(F, .85, 3.12, 2.45, "#3a3431", "#2a2523") + [on(F, .6, .85, .05, 2.7, stone, out=.04), on(F, 3.12, 3.37, .05, 2.7, stone, out=.04), on(F, .6, 3.37, 2.45, 2.7, stone, out=.045)] + quoins(F, .02, .5, .1, 3.0, stone) + quoins(F, 3.8, 4.28, .1, 3.0, stone) + quoins(G, .02, .5, .1, 6.0, stone, .36)[:15] + quoins(G, 4.0, 4.48, .1, 6.0, stone, .36)[:15] + [on(G, 0, 4.5, 2.95, 3.2, stone, out=.07)]
    b += lit(wall(3.4, 1.09, .35), [(1.66, 1.15, 4.1, 5.4, 1)], night, glass="#5a646c") + lit(G, [(1.55, 1.0, 3.75, 5.15, 1), (1.55, 1.0, 1.05, 2.45, 1)], wine, glass="#5a646c") + lit(A, [(1.05, 1.35, 1.0, 2.4, 2)], night) + leaf(A, 2.45, .5, .2, 2.4, "#8a4a28") + lit(R, [(1.6, .9, 1.0, 2.4, 1), (5.5, 1.5, 1.0, 2.4, 2)], wine) + lit(L, [(3.0, 1.2, 1.0, 2.3, 2), (5.0, 1.2, 4.4, 5.8, 2)], night) + [slab(4.3, 7.1, 1.1, 2.9, 0, .2, "#9a8f86", top="#a59c92"), slab(4.3, 7.1, 1.1, 2.9, 2.9, 3.05, stone)]
    b += skylight(4.9, 3.0, (1.1, 3.3), (6.2, 8.55)) + skylight(6.1, 3.0, (1.1, 3.3), (6.2, 8.55)) + stack(6.0, 5.0, 7.0, 9.6, "#b59a5a", .7, .7, pattern="brick") + stack(10.6, 6.6, 7.8, 9.2, "#b59a5a", .7, .6, pattern="brick") + [slab(-3.6, -.1, 1.0, 7.4, 2.35, 2.5, "#4a3228"), sheet(-3.9, .0, .7, 7.6, 2.45, 2.95, "#4a3a34", axis="t", over=0, thick=.1)] + posts((-3.5,), 1.2, 0, 2.4, "#4a3228", .18) + posts((-3.5,), 4.0, 0, 2.4, "#4a3228", .18) + posts((-3.5,), 7.0, 0, 2.4, "#4a3228", .18)
    rail_ = "#54362c"
    b += [q for p, z in (((-1.2, -4.6), (2.0, -5.0)), ((2.1, -5.0), (5.0, -5.3)), ((5.9, -5.4), (7.0, -5.5))) for q in lane(p, z, "pales", rail_, None, None, 1.15, 6)] + [slab(t - .32, t + .32, d - .32, d + .32, 0, 1.35, "#a55a42", pattern="brick") for t, d in ((-1.6, -4.6), (5.45, -5.35), (7.4, -5.5))] + [cap((t - .32, t + .32, d - .32, d + .32), 1.35, .12, "#b5aca0", .08) for t, d in ((-1.6, -4.6), (5.45, -5.35), (7.4, -5.5))]
    b += [q for k in range(5) for q in clump(8.6 + 1.7 * k, -5.1, 1.4, 1.1, "#6d9a3c", "#7faa48")] + lane((7.7, -4.3), (16.0, -4.3), "pales", rail_, None, ("#8a4a3a", .2), 1.2, 2.7) + clump(10.4, -2.6, 2.6, 3.0, "#7a9a4c", "#cfc0d8") + spruce(7.6, -2.6, 1.7, 4.2, "#4d6a44") + clump(14.6, -2.8, 2.6, 2.9, "#7a4a4c", "#8a5a54") + [slab(-1.4, 7.0, -4.6, 1.0, 0, .04, "#a5604c")]
    sep("978800647", "Kremowy dom z białymi narożnikami, ul. Kalmusowa", "a cream villa under black-brown tiles whose corners and garage gate are edged with white rusticated stones: a wall dormer rises over the garage, a taller gable over the right wing, between them a recessed door; brown slatted gates between brick piers, a carport of dark timber.",
        [22.9230847, 53.8647954], 15.3, 15.3, colors(vanilla, night, night, "#9a8f86", chimney="#b59a5a"), 3.0, b, cap=[.2, 13.1, 3.1, 11.0], low=[(-1, 4.28, -1, 1.08, 0), (4.32, 7.08, -1, 2.88, 0), (-1, 5.88, 11.02, 17, 0), (11.62, 17, -1, 2.38, 0)], seen="the front")
    # the white one with the balcony gable
    chalk, flame, oak, base = "#edeceb", "#c4552f", "#7d4a30", "#9a5a44"
    F, G, D, L, S = wall(7.7, 1.6), wall(6.5, 0, 7.7), wall(3.5, 1.55, 3.0), ((0, 10.2), (0, 1.6)), ((7.7, 1.6), (7.7, 0))
    b = [tent([(-.6, 1.0), (12.5, 1.0), (12.5, 13.9), (-.6, 13.9)], [(6.4, 7.0), (6.4, 8.4)], 3.0, 8.6, flame)] + gablet(3.0, 6.5, 1.55, 6.4, 3.2, 5.4, 7.45, chalk, flame, over=.6, out=.8) + gabled(14.2, 7.3, (3.55, 3.55), (10.95, 6.9), chalk, flame, base=3.2, t0=7.7, over=.65, out=.7, back=.3)
    b += [on(D, .2, 3.3, .2, 3.2, chalk, out=.02), slab(2.9, 6.6, .5, 1.6, 3.0, 3.22, chalk)] + [slab(t, t + .3, .6, 1.6, .3, 3.0, chalk) for t in (2.95, 6.25)] + basketrail(3.1, 6.4, .55, 1.55, 3.22, "#4a4642", 1.0) + lit(D, [(1.75, 1.35, 3.35, 5.5, 1)], "#8a8a86", glass="#c9c8c2") + leaf(D, 1.75, .9, .3, 2.25, "#4a3a34", "#6d5a4c", ((.55, .95, .1, .95),)) + [face(F, [(round(6.4 + .42 * cos(pi * k / 6), 3), round(2.0 + .45 * sin(pi * k / 6), 3)) for k in range(12)], oak, out=.04), face(F, [(round(6.4 + .32 * cos(pi * k / 6), 3), round(2.0 + .35 * sin(pi * k / 6), 3)) for k in range(12)], "#4d575c", out=.06)]
    b += lit(F, [(1.62, 1.37, 1.15, 2.5, 2)], oak, glass="#5a646a") + gate_panel(G, 1.05, 5.45, 2.45, "#7a4a2e", "#5c3620", 7) + lit(G, [(3.0, .85, 4.0, 5.15, 1)], "#a59c8c", glass="#c9c8c2") + [on(G, 2.9, 3.1, 2.9, 3.35, "#2f2c2a", out=.14), on(G, .3, .6, 2.05, 2.4, "#2f4a44", out=.03)] + foot((F, G, L, S), .35, base, pattern="brick") + rounds(4.8, 1.55, 1.9, .3, 3, "#c9c2b5") + [slab(1.2, 3.2, -.3, .1, .2, .7, "#e4e2dc")]
    b += flank(L, 4.2, 7.0, 4.5, 3.0, 5.3, 6.7, chalk, flame, over=.5, out=.5) + lit(L, [(5.6, 1.2, 3.6, 5.3, 2), (2.6, 1.4, .8, 2.4, 2), (6.6, 1.4, .8, 2.4, 2)], oak) + stack(7.6, 6.2, 7.2, 9.3, "#a55438", .55, .55, pattern="brick") + lit(((14.2, 0), (14.2, 7.3)), [(3.4, 1.0, 1.4, 2.4, 1)], oak) + [slab(7.62, 7.74, -.16, -.03, .1, 3.4, "#a5482c")]
    b += [on(((-14.0, -5.6), (6.6, -8.4)), 0, 20.8, -.1, .55, "#dcdad4", out=.14, near=-.14)] + [slab(-13.6 + 4.1 * k, -13.4 + 4.1 * k, -5.7 - .55 * k, -5.5 - .55 * k, .5, 1.4, "#a5683f") for k in range(5)] + logs(14.8, 18.6, 1.4, 1.5, 12, y0=0.0) + [slab(-3.4, 7.4, -1.4, .1, 0, .05, "#b9b5ae"), slab(7.7, 15.0, -7.4, -.1, 0, .05, "#b9b5ae"), slab(-1.2, 1.6, .2, 1.3, .05, .15, "#3a3a3c")] + clump(3.6, -4.8, 1.5, 1.0, "#8a9a3c", "#7a8c3a") + clump(9.6, -6.4, 1.2, .7, "#a5b04c", "#7a9a40")
    sep("978800645", "Biały dom z balkonem nad drzwiami, ul. Kalmusowa", "a white villa under flame-red tiles: a gable with an iron balcony stands over the door between two slim walls, beside it an oval window with an oak frame, a garage wing on the right with its own gable; half-round steps, and a garden wall as yet without its fence.",
        [22.9225055, 53.8647215], 14.2, 13.5, colors(chalk, flame, oak, base, chimney="#a55438"), 3.0, b, cap=[.2, 11.7, 1.8, 10.0], low=[(-1, 7.68, -1, 1.58, 0), (-1, 2.68, 10.22, 15, 0), (11.92, 16, 7.32, 15, 0)], seen="the front and the left wall")
    # toothed brick round the openings
    rose, brindle, tooth, door = "#dccbb2", "#8a6652", "#6a3f38", "#a0561f"
    F, V, G, R, L = wall(10.1, 2.15), wall(1.5, 0, 5.4), wall(4.0, 3.6, 10.1), ((10.1, 2.1), (10.1, 3.6)), ((0, 11.7), (0, 2.2))
    b = saddle(0, 10.1, 2.15, 6.9, 11.65, 3.45, 7.05, 3.45, 3.0, rose, brindle, .7, (.5, .3)) + [wedge(2.6, 6.2, 3.3, 6.4, 4.0, 5.75, 6.75, rose), sheet(2.4, 6.4, 2.85, 6.5, 5.65, 6.8, brindle, over=.05)] + lit(wall(3.6, 3.3, 2.6), [(1.45, 1.35, 4.45, 5.6, 2)], tooth, tooth, .1)
    b += [prism([(4.9, 2.15), (4.9, .7), (5.4, 0), (6.9, 0), (7.7, .8), (7.7, 2.15)], 0, 2.45, rose), tent([(4.5, 2.3), (4.5, .5), (5.2, -.35), (7.1, -.35), (8.1, .6), (8.1, 2.3)], [(6.0, 1.9), (6.6, 1.9)], 2.4, 3.25, brindle)] + leaf(V, .75, 1.0, .1, 2.15, door, "#7d4218", ((.3, .7, .55, .9),)) + toothed(V, .08, 1.42, .1, 2.3, tooth, .25)
    b += lit(F, [(2.0, 1.1, .95, 2.35, 2), (8.85, .65, .95, 2.4, 1)], tooth) + toothed(F, 1.42, 2.58, .85, 2.45, tooth) + toothed(F, 8.5, 9.2, .85, 2.45, tooth) + toothed(F, .2, 9.9, .2, 3.0, tooth) + foot((F, L), .2, tooth) + [slab(10.1, 14.1, 3.6, 10.15, 2.7, 2.9, "#c9b89e"), on(G, .55, 3.1, .05, 2.25, "#5a3a30", out=.03), slab(10.0, 14.2, 3.5, 10.2, 2.88, 2.98, "#5a4a40")] + toothed(G, .5, 3.15, .05, 2.4, tooth, .25) + toothed(G, .2, 3.8, .1, 2.7, tooth) + lit(L, [(3.0, 1.2, .95, 2.35, 2), (6.5, 1.2, .95, 2.35, 2), (4.75, 1.2, 4.2, 5.5, 2)], tooth)
    b += stack(4.0, 6.9, 6.6, 7.8, "#c9a55a", 1.4, .7, pattern="brick") + [slab(9.9, 10.02, 1.4, 1.52, .1, 3.0, "#4a3a34"), slab(-.45, -.33, 1.4, 1.52, .1, 3.0, "#4a3a34")] + clump(-6.0, -4.0, 2.6, 3.0, "#7a9a4c", "#6d8c40") + spruce(-8.4, -2.0, 2.4, 4.6, "#5a7a48") + tree(12.4, 14.0, 3.4, 1.0, 5.6)
    sep("978800704", "Dom z ceglanymi zębami przy oknach, ul. Kalmusowa", "a low pinkish cream house whose windows, doors and corners are edged with teeth of dark brick: a many-sided porch with an oak door stands before it under its own little roof, a flat-topped dormer above, a broad yellow brick chimney; it stands open on a meadow without a fence.",
        [22.9228551, 53.8652059], 14.1, 11.7, colors(rose, brindle, tooth, tooth, chimney="#c9a55a"), 2.7, b, cap=[.2, 9.9, 2.3, 11.5], low=[(-1, 4.88, -1, 2.12, 0), (7.72, 16, -1, 2.08, 0), (10.12, 16, 2.0, 3.58, 0), (10.12, 16, 10.2, 13, 0)], seen="the front")
    # the brick entrance
    white, ruby, burnt, qu = "#eceae6", "#a02f2e", "#7a3f34", "#fafaf8"
    F, G, H, S, L, R = wall(6.8), wall(4.9, 4.5, 6.8), wall(3.4, 4.35, 5.7), ((6.8, 0), (6.8, 4.5)), ((0, 8.8), (0, 0)), ((11.7, 4.5), (11.7, 8.8))
    b = [tent([(-.7, -.7), (7.5, -.7), (7.5, 9.4), (-.7, 9.4)], [(3.4, 3.8), (3.4, 9.0)], 3.0, 7.0, ruby), tent([(.6, 4.0), (12.4, 3.9), (12.4, 17.3), (.6, 17.3)], [(6.5, 11.5), (6.5, 12.0)], 3.0, 10.4, ruby)] + gablet(5.7, 9.1, 4.35, 10.0, 0, 6.7, 8.95, burnt, ruby, over=.6, out=.7)
    b += [slab(5.7, 6.82, 4.35, 4.5, 0, 3.0, burnt), on(H, 0, 3.4, .05, 6.6, burnt, out=.02, pattern="brick")] + lit(H, [(1.75, 1.35, 5.1, 6.45, 2)], WHITE, qu, .16) + leaf(H, 1.4, .95, .2, 2.4, "#6a3426", "#4a2a22") + gate_panel(F, 1.55, 5.5, 2.6, "#8a5530", "#683e22", 5) + [on(F, 1.25, 1.55, .05, 2.95, qu, out=.05), on(F, 5.5, 5.8, .05, 2.95, qu, out=.05), on(F, 1.25, 5.8, 2.6, 2.95, qu, out=.055)] + quoins(F, .02, .5, .1, 2.95, qu) + quoins(F, 6.3, 6.78, .1, 2.95, qu) + quoins(G, 4.4, 4.88, .1, 2.95, qu) + quoins(S, .02, .5, .1, 2.95, qu)
    b += lit(G, [(3.6, 1.2, 1.35, 2.85, 2)], "#6a3426", glass="#5a646a") + lit(S, [(2.5, .9, 1.0, 2.05, 1)], "#6a3426") + [body([(2.6, 4.45), (4.6, 4.45), (3.6, 5.75)], 1.2, 5.0, "#5a4038"), pitch(2.3, 4.35, 3.6, 6.0, .85, 5.0, ruby, .1), pitch(3.6, 6.0, 4.9, 4.35, .85, 5.0, ruby, .1), face(wall(2, 1.2, 2.6), [(.3, 4.55), (1.7, 4.55), (1.0, 5.5)], "#4d575c", out=.04)]
    b += flank(((11.7, 4.5), (11.7, 16.7)), 3.2, 7.4, 5.0, 3.0, 6.0, 8.2, burnt, ruby, over=.5, out=.55) + lit(R, [(2.2, 1.3, 1.0, 2.7, 2)], "#6a3426") + [slab(11.7, 12.5, 9.0, 12.0, 0, 3.0, white), slab(11.7, 12.9, 8.6, 12.4, 3.0, 3.2, qu)] + grid(((12.85, 8.6), (12.85, 12.4)), 0, 3.8, 3.2, 1.0, "iron", "#3a2f2c") + lit(((12.5, 9.0), (12.5, 12.0)), [(1.5, 2.0, .7, 2.6, 3)], "#6a3426") + lit(((11.7, 7.0), (11.7, 12.0)), [(2.7, 1.3, 3.9, 5.9, 2)], "#6a3426") + dish(4.6, .35, 5.6, .5, ((11.7, 4.5), (11.7, 9.0))) + lit(L, [(2.6, .7, 1.2, 2.3, 1), (4.6, .7, 1.2, 2.3, 1), (6.6, .7, 1.2, 2.3, 1)], "#6a3426")
    b += stack(3.4, 8.6, 6.4, 9.2, "#6a4036", .9, .7, pattern="brick") + stack(5.2, 11.2, 9.0, 10.9, "#6a4036", .7, .6, pattern="brick") + foot((F, S, G, L, R), .3, "#8a4a3c")
    b += [q for p, z, k_ in (((-8.4, -7.6), (-4.4, -7.6), 4), ((.2, -7.4), (10.4, -7.0), 3.4), ((10.4, -7.0), (16.0, -5.4), 2.9)) for q in lane(p, z, "iron", "#232224", "#a04c38", ("#a04c38", .32), 1.3, k_, "#7a4438", wide=.45) + bows(p, z, "#232224", gap=k_, low=.5, high=1.2, rise=.22, two=False)] + gate((-4.0, -7.6), (-.2, -7.4), 1.4, "#232224") + gate((16.4, -5.2), (24.0, -3.0), 1.4, "#232224")
    b += [q for t, d in ((8.0, -5.2), (10.2, -4.4), (12.6, -3.8), (14.4, -3.2)) for q in clump(t, d, 1.6, 1.3, "#a5a83c", "#8a9a3c")] + cypress(9.4, 1.6, 1.0, 3.6) + spruce(10.8, 1.4, 1.7, 3.4, "#8aa39a") + [q for k in range(5) for q in cypress(-1.8, 1.0 + 2.0 * k, .8, 1.9)] + [slab(-3.8, 16.0, -6.6, -.1, 0, .04, "#a5665a")]
    sep("978800803", "Biały dom z ceglanym szczytem wejścia, ul. Kalmusowa", "a white villa with white corner stones under glossy ruby tiles: a hipped garage wing with a triangular eye in its slope, and beside it the entrance in a tall gable of dark brick with one white-framed window; a balcony gable on the garden side, wavy black iron between brick piers, yellow-green shrubs.",
        [22.9226285, 53.8655897], 12.5, 16.7, colors(white, ruby, "#6a3426", "#8a4a3c", chimney="#6a4036"), 3.0, b, cap=[1.5, 11.5, 9.0, 16.5], low=[(6.82, 14, -1, 4.33, 0), (-1, 1.28, 8.82, 18, 0), (11.72, 14, 4.3, 8.98, 0), (11.72, 14, 12.02, 18, 0)], seen="the front from both sides")
    # graphite tiles
    ivory, graph, mocha = "#ddd3bd", "#3a3d40", "#6a4230"
    F, G, A, W, S, R = wall(7.2, 4.4, 4.2), wall(10.3, .0, 11.4), wall(4.2, 6.2), ((4.2, 6.3), (4.2, 4.4)), ((11.4, 4.4), (11.4, 0)), side(21.7, 14.6)
    b = saddle(4.2, 14.0, 4.4, 9.5, 14.6, 3.35, 7.8, 3.35, 3.0, ivory, graph, .7, (.6, 0)) + hipblocks(11.4, 21.7, 0, 14.6, 3.25, 8.4, graph, over=.7) + [slab(0, 4.2, 6.2, 12.8, 0, 2.5, ivory), sheet(-.3, 4.2, 5.8, 13.0, 2.6, 3.9, graph, axis="t", over=0)] + [on(A, .5, 3.6, .05, 2.1, mocha, out=.04, pattern="timber")]
    b += lit(F, [(1.95, 1.8, 1.25, 2.6, 1)], "#b5a88f", glass="#c9bea5") + lit(F, [(1.75, .75, .15, .55, 1), (4.1, .9, .15, .55, 1)], "#5a4a3c") + [on(G, .05, 3.0, .05, 2.8, "#4a3a34", out=.02)] + lit(G, [(1.75, 2.2, .25, 2.3, 4)], "#3a2f2c", glass="#4d5458") + lit(G, [(3.75, 1.05, .5, 2.3, 1)], "#5a4a3c") + gate_panel(G, 6.3, 9.0, 2.35, mocha, "#4d2e20", 6) + [on(G, 5.6, 5.8, 1.7, 2.1, "#2f2c2a", out=.1), on(G, 9.4, 9.6, 1.7, 2.1, "#2f2c2a", out=.1)] + lit(R, [(5.0, 1.5, 1.0, 2.4, 2), (10.0, 1.5, 1.0, 2.4, 2)], "#5a4a3c") + lit(S, [(2.2, 1.2, 1.0, 2.4, 1)], "#5a4a3c")
    b += stack(9.3, 8.6, 7.0, 8.9, "#34373a", .6, .6) + stack(14.2, 8.6, 7.0, 9.0, "#34373a", .7, .6) + stack(18.4, 8.6, 6.4, 8.4, "#34373a", .4, .4) + skylight(6.3, 6.6, (4.4, 3.4), (9.5, 7.85)) + skylight(7.3, 6.6, (4.4, 3.4), (9.5, 7.85)) + skylight(10.2, 5.8, (4.4, 3.4), (9.5, 7.85)) + skylight(16.0, 2.6, (0, 3.3), (5.15, 8.45)) + skylight(18.6, 2.0, (0, 3.3), (5.15, 8.45), w=.6)
    b += [slab(11.3, 11.42, -.65, -.53, .1, 3.1, graph), slab(21.7, 21.82, -.65, -.53, .1, 3.1, graph)] + [q for p, z, k_ in (((-6.6, -9.4), (-1.4, -9.4), 5.2), ((6.0, -9.2), (12.6, -9.0), 6.6), ((14.0, -9.0), (18.8, -9.0), 4.8), ((24.0, -9.0), (33.0, -8.8), 4.5)) for q in lane(p, z, "iron", "#2c2c2e", "#6a4a3e", ("#6a4a3e", .25), 1.3, k_, "#3a3432", wide=.45)] + gate((-1.0, -9.4), (5.6, -9.2), 1.3, "#2c2c2e") + gate((12.8, -9.0), (13.8, -9.0), 1.3, "#2c2c2e") + gate((19.0, -9.0), (23.6, -9.0), 1.3, "#2c2c2e") + [slab(13.0, 23.0, -8.8, -.1, 0, .04, "#b5aea4"), slab(-.6, 5.0, -9.0, 6.0, 0, .04, "#b5aea4")]
    sep("978800821", "Długi dom pod grafitową dachówką, ul. Kalmusowa", "a long cream house of one storey under graphite tiles: a hipped wing comes forward with a glazed entrance and a brown garage gate, a low second garage leans on the other end; three dark chimneys, five roof windows, dark brick piers with plain iron rails.",
        [22.9223789, 53.8653954], 21.7, 18.2, colors(ivory, graph, "#5a4a3c", "#a59a86", chimney="#34373a"), 3.0, b, cap=[4.5, 14.0, 4.7, 14.3], low=[(-1, 11.38, -1, 4.38, 0), (-1, 4.18, 4.3, 6.18, 0), (11.3, 14.38, -1, -.02, 0), (-1, 4.18, 12.9, 19, 0), (17.52, 23, 14.62, 19, 0)], seen="the front")
    # the long back to the road
    beige, umber, ledge = "#dcc498", "#8a5a42", "#4a302a"
    F, L, R = wall(14.5, 0, 2), ((2.0, 5.0), (2.0, 0)), ((16.5, 0), (16.5, 2.7))
    b = saddle(2.0, 7.4, -.1, 6.5, 13.0, 3.7, 8.2, 3.7, 3.0, beige, umber, .55, (.45, 0)) + [tent([(7.4, -.75), (17.2, -.75), (17.2, 13.7), (7.4, 13.7)], [(7.4, 6.5), (13.6, 6.5)], 3.0, 7.85, umber), slab(7.4, 17.2, -.82, -.75, 2.85, 3.1, ledge), slab(1.55, 7.4, -.72, -.65, 3.1, 3.35, ledge)]
    b += [wedge(8.8, 11.9, 1.0, 5.4, 3.8, 5.3, 6.75, beige), sheet(8.6, 12.2, .5, 5.6, 5.15, 6.9, umber, over=.05), slab(8.5, 12.3, .38, .46, 5.0, 5.25, ledge)] + lit(wall(3.1, 1.0, 8.8), [(1.95, 1.35, 4.5, 5.1, 1)], WHITE, "#7a4a3a", .06, glass="#9fb0ba")
    b += lit(F, [(5.05, 1.15, 1.6, 2.2, 1), (7.75, .9, .5, 2.2, 1), (12.5, 1.15, 1.6, 2.2, 1)], WHITE, "#7a4a3a", .06, glass="#8fa3b0") + [on(F, 12.2, 13.7, .05, 1.1, "#c9b288", out=.03), slab(0, 2.0, 6.0, 10.6, 0, 2.95, beige), slab(-.15, 2.0, 5.6, 10.8, 2.95, 3.08, ledge), slab(1.9, 2.02, -.5, -.38, .1, 3.2, ledge), slab(16.9, 17.02, -.5, -.38, .1, 3.0, ledge)] + lit(L, [(2.6, 1.0, 1.2, 2.3, 1)], WHITE) + lit(R, [(1.3, 1.0, 1.2, 2.3, 1)], WHITE) + stack(6.2, 6.7, 7.6, 8.7, "#7a3f30", 1.4, .7, pattern="brick") + stack(12.4, 5.8, 6.8, 8.2, "#7a3f30", .5, .5, pattern="brick") + dish(.4, -.1, 3.9, .42, ((2.0, 5.0), (2.0, 0)))
    b += logs(-6.0, 7.2, -5.6, 1.15, 34, ("#d0b088", "#b9946a", "#a5835c", "#dcc4a0"), deep=1.0, y0=0.0) + lane((7.4, -5.4), (15.6, -5.6), "pales", "#3f342e", None, None, 1.15, 2.7) + [slab(t - .3, t + .3, -5.9, -5.3, 0, 1.4, "#9a958c") for t in (16.0, 18.2)] + gate((16.4, -5.6), (17.8, -5.6), 1.3, "#2f2c2a") + lane((18.6, -5.6), (24.0, -5.6), "pales", "#3f342e", None, None, 1.15, 2.7) + [slab(16.4, 19.0, -3.8, -1.4, 0, 1.7, "#5f7f34", shape="bush"), slab(18.6, 21.4, -3.4, -.8, 0, 1.7, "#5a7a30", shape="bush")] + clump(-1.6, 2.4, 1.6, 2.4, "#a5a83c", "#8a9a3c") + spruce(-3.4, 4.0, 1.8, 3.4, "#4d6a3c")
    sep("978800723", "Beżowy dom tyłem do drogi, ul. Kalmusowa", "a low beige house with its long blind side to the road: three small white windows, a little flat dormer, brown tiles in two levels; before it a stack of firewood thirteen metres long serves as a fence, then dark pales.",
        [22.9208823, 53.8661159], 16.5, 13.1, colors(beige, umber, WHITE, "#a5937a", chimney="#7a3f30"), 3.0, b, cap=[2.2, 16.3, .2, 12.8], low=[(-1, 1.98, -1, 5.98, 0), (-1, 1.98, 10.7, 15, 0)], seen="the long side to the road")


def lasanek(street):
    """Lasanek, on the edge of the pine wood. The house opposite number 14 stands behind thujas; the one beside number 16 was forest in 2013."""
    sep = houses(street("ulica Lasanek", "2013-05"))
    old = houses(street("ulica Lasanek", "2012-07"))
    # 18
    lilac, walnut, dark = "#dcd4d2", "#7a5a48", "#3f2f2a"
    F, W, R, L = wall(8.2, 0, 2.1), wall(2.1, 2.1), ((10.3, 0), (10.3, 5.7)), ((0, 9.9), (0, 3.0))
    b = gapped(saddle(2.1, 10.3, 0, 4.7, 9.9, 3.45, 8.6, 3.6, 3.0, lilac, walnut, .75, (1.0, .9)), 1.6, 5.3, .5) + [slab(0, 2.1, 2.1, 9.9, 0, 3.0, lilac), sheet(-.6, 2.4, 1.5, 10.2, 2.9, 5.0, walnut, axis="t", over=0), slab(10.3, 11.7, 5.7, 9.9, 0, 3.0, lilac), sheet(10.3, 12.2, 5.4, 10.2, 5.0, 3.0, walnut, axis="t", over=0)]
    b += gablet(2.1, 5.35, -.05, 3.4, 2.9, 3.75, 5.6, lilac, walnut, over=.55, out=.55) + gablet(6.55, 8.8, 1.3, 5.6, 3.6, 5.9, 7.5, lilac, walnut, over=.4, out=.55)
    b += [face(wall(3.25, -.05, 2.1), [(.85, 1.4), (2.05, 1.4), (2.05, 3.65), (1.45, 4.4), (.85, 3.65)], "#c9c2b5", out=.04), face(wall(3.25, -.05, 2.1), [(.93, 1.48), (1.97, 1.48), (1.97, 3.62), (1.45, 4.27), (.93, 3.62)], "#a9b5ba", out=.06), on(wall(3.25, -.05, 2.1), .9, 2.0, 3.55, 3.63, "#c9c2b5", out=.075), on(wall(3.25, -.05, 2.1), .75, 2.15, 1.28, 1.38, dark, out=.1)] + lit(F, [(1.72, 1.1, .15, .75, 1), (4.45, .78, .2, 2.05, 1), (5.58, .78, .2, 2.05, 1), (6.72, .78, .2, 2.05, 1)], "#c9c2b5", glass="#6d7a80", sill=dark)
    b += [on(F, 3.0, 7.7, 2.12, 2.22, "#eae4e0", out=.05)] + [on(F, a, a + .08, .1, 3.0, "#eae4e0", out=.04) for a in (3.35, 3.95, 7.5)] + lit(wall(2.25, 1.3, 6.55), [(1.12, 1.3, 4.35, 5.6, 1)], "#c9c2b5", glass="#8a979c") + lit(R, [(1.8, 1.8, .2, 2.2, 3)], "#c9c2b5") + lit(((10.3, 0), (10.3, 9.9)), [(4.7, 1.4, 4.6, 6.0, 2)], "#c9c2b5")
    b += [on(W, .1, 1.9, .05, 2.1, "#2a2422", out=.02)] + [sheet(10.4, 13.6, .4, 4.8, 3.0, 1.9, "#d0b890", axis="t", over=0, thick=.05)] + [sheet(10.4, 13.6, .4 + .88 * k, .75 + .88 * k, 3.06, 1.96, "#efe6d4", axis="t", over=0, thick=.03) for k in range(5)] + stack(5.35, 3.4, 6.6, 9.4, "#8a5f3c", .55, .55, pattern="brick") + dish(6.4, 3.2, 8.7, .45) + [slab(2.02, 2.14, -.2, -.08, .1, 3.2, dark), slab(10.26, 10.38, -.2, -.08, .1, 3.2, dark)]
    b += [q for p, z, k_ in (((-2.0, -5.6), (2.8, -5.8), 4.8), ((2.8, -5.8), (12.4, -5.6), 4.7)) for q in lane(p, z, "iron", "#2c2a2e", "#e2dad8", ("#e2dad8", .25), 1.35, k_, "#f2eeec", wide=.55)] + lane((-6.4, -5.4), (-2.4, -5.6), "iron", "#2c2a2e", None, None, 1.35, 4) + cypress(7.0, -3.6, 1.4, 1.5, ("#7aa03c", "#8ab044", "#6d9034")) + spruce(3.0, -3.4, 1.7, 1.9, "#a5b8bc") + clump(9.0, -2.8, 2.2, .8, "#c9c44c", "#a5b03c") + clump(5.0, -3.0, 1.8, .7, "#6d8c44", "#7a9a4c") + cypress(-3.0, -3.6, 1.0, 2.6, ("#8a9a5c", "#7a8c50", "#94a468")) + [slab(10.3, 14.4, .2, 5.6, 0, .35, "#a59a90")]
    sep("978800734", "Dom z ostrołukowym oknem, ul. Lasanek 18", "a pale lilac house under brown tiles: a wall gable frames one tall window with a pointed top, three narrow windows stand in a row beside it under a gabled dormer; a striped awning over the terrace on the right, black iron between white piers with little pyramid caps.",
        [22.9227183, 53.8664280], 11.7, 9.9, colors(lilac, walnut, "#c9c2b5", "#8a7a76", chimney="#8a5f3c"), 3.0, b, cap=[2.3, 10.1, .2, 9.7], low=[(-1, 2.08, -1, 2.08, 0), (10.32, 13, -1, 5.68, 0)], seen="the front")
    # 12
    coffee, ebony, honey, moss, claret = "#5a4038", "#4d4643", "#a5642f", "#4a5236", "#4a2624"
    F, M, C, T, G, L, R = wall(4.3, .4), wall(3.1, 1.5, 4.3), wall(3.0, 0, 7.4), wall(4.9, .8, 12.2), ((7.4, 1.5), (7.4, 0)), ((0, 9.8), (0, .4)), ((17.3, 5.0), (17.3, 11.2))
    b = villa(0, 18.0, .9, 11.2, 3.75, 9.9, ebony, over=.6) + gablet(0, 4.3, .4, 5.5, 2.9, 3.6, 6.5, coffee, ebony, over=.6, out=.6) + gablet(8.0, 12.6, 1.0, 6.2, 2.9, 6.2, 8.9, coffee, ebony, over=.5, out=.5) + gablet(7.0, 10.9, 0, 6.2, 2.9, 6.3, 9.0, coffee, ebony, over=.55, out=.75)
    b += [q for a, z, d, e, p in ((0, 4.3, .4 - .62, 3.6, 6.5), (7.0, 10.9, -.77, 6.3, 9.0)) for m, k in [((a + z) / 2, (p - e) / ((z - a) / 2))] for q in (pitch(a - .6, e - .6 * k - .16, m, p - .16, d - .06, d, honey, .24), pitch(m, p - .16, z + .6, e - .6 * k - .16, d - .06, d, honey, .24))]
    b += [on(F, 0, 4.3, .02, 3.6, coffee, out=.015, pattern="brick"), on(C, 0, 3.0, .02, 6.2, coffee, out=.015, pattern="brick"), on(G, 0, 1.5, .02, 6.0, coffee, out=.015, pattern="brick"), on(M, 0, 3.1, .02, .9, coffee, out=.015, pattern="brick"), on(T, 0, 4.9, .02, .9, coffee, out=.015, pattern="brick")] + [on(q, a, n, .9 + .24 * k, 1.12 + .24 * k, ("#a5642f", "#98592a")[k % 2], out=.03) for q, a, n in ((M, 0, 3.1), (T, .1, 4.8)) for k in range(12)]
    b += gate_panel(F, .85, 3.6, 1.85, claret, "#331a18") + arched(F, 2.2, 1.6, 3.95, 4.85, "#6a4a34", "#4d575c", 3, .8) + lit(M, [(1.7, 1.0, 2.25, 3.2, 2)], "#6a4a34") + [on(M, a, a + .35, 2.2, 3.25, moss, out=.06) for a in (.72, 2.32)] + arched(C, 1.5, 1.3, 4.55, 6.0, "#6a4a34", "#4d575c", 2, .65) + lit(C, [(1.5, 1.2, 2.1, 2.9, 2)], "#6a4a34") + leaf(wall(1.8, 1.5, 10.4), .95, 1.1, .7, 2.9, "#3a2622", "#5a3a2c") + lit(T, [(3.1, 1.5, 1.85, 3.2, 2)], "#6a4a34") + [on(T, a, a + .5, 1.8, 3.25, moss, out=.06) for a in (1.75, 3.95)]
    b += [sheet(10.4, 13.2, -.4, 1.6, 3.3, 4.6, ebony, over=.1), slab(10.4, 13.0, -.2, 1.5, 0, .7, coffee, top="#b5502f")] + posts((12.9,), 0, .7, 3.3, "#5a3a2c", .2) + steps(10.8, 12.4, -1.9, -.2, .7, 4, "#b5502f") + [slab(17.1, 18.4, .8, 5.0, 0, 3.6, coffee)] + lit(((17.1, .8), (18.4, 2.1)), [(.9, 1.0, 1.8, 3.1, 1)], "#6a4a34") + lit(L, [(3.0, 1.2, 1.2, 2.4, 2), (6.4, 1.2, 1.2, 2.4, 2)], "#6a4a34") + lit(R, [(3.0, 1.6, 1.2, 2.8, 2)], "#6a4a34")
    b += stack(5.3, 5.4, 8.0, 10.6, coffee, .8, .7, pattern="brick") + stack(12.4, 6.0, 9.0, 11.0, coffee, 1.6, .8, pattern="brick") + skylight(6.4, 3.2, (.9, 3.85), (6.05, 10.0)) + skylight(6.9, 1.9, (.9, 3.85), (6.05, 10.0)) + skylight(15.6, 1.8, (.9, 3.85), (6.05, 10.0)) + skylight(14.4, 3.8, (.9, 3.85), (6.05, 10.0))
    pale = "#6a6a54"
    b += [q for p, z in (((-3.4, -7.6), (-.6, -7.8)), ((0, -7.8), (5.6, -8.0)), ((6.2, -8.0), (11.0, -7.8)), ((11.6, -7.8), (16.8, -7.6)), ((18.4, -7.6), (24.0, -7.4))) for q in lane(p, z, "pales", pale, None, ("#6a4a40", .2) if z[0] > 6 else None, 1.35, 6)] + [slab(t - .3, t + .3, d - .3, d + .3, 0, 1.55, "#7a4a3c", pattern="brick") for t, d in ((-3.6, -7.6), (-.3, -7.8), (5.9, -8.0), (11.3, -7.8), (17.1, -7.6))] + [slab(16.7, 17.5, -8.0, -7.2, 1.5, 2.7, "#6a4236", pattern="brick"), tent([(15.4, -8.7), (19.4, -8.7), (19.4, -6.5), (15.4, -6.5)], [(16.4, -7.6), (18.4, -7.6)], 2.65, 3.5, "#6d655c")]
    b += spruce(9.2, -4.2, 2.6, 4.2, "#5a7a68") + spruce(14.0, -4.4, 3.0, 2.6, "#6d8f8a") + cypress(-1.4, -4.8, 1.8, 3.2, ("#c9c43c", "#b5b83c", "#d0cc4c")) + cypress(5.4, -2.0, 1.0, 1.1) + [slab(.4, 5.4, -7.6, .2, 0, .04, "#8a8683")]
    old("978800714", "Pensjonat z ciemnej cegły i drewna, ul. Lasanek 12", "a guest house in the pine wood, built of dark brown brick with panels of honey-coloured boards: three gables edged with yellow barge boards, arched windows, green shutters, a red-tiled stair to a recessed door; weathered grey-green pales and a gate post under its own little tiled roof. The sign is left out.",
        [22.9240883, 53.8655250], 18.4, 12.9, colors(coffee, ebony, "#6a4a34", coffee, chimney=coffee), 2.9, b, cap=[.3, 17.0, 1.7, 9.7], low=[(-1, 4.28, -1, .38, 0), (4.32, 7.38, -1, 1.48, 0), (10.42, 20, -1, .78, 0), (10.42, 12.18, .7, 1.48, 0), (-1, 3.58, 9.82, 14, 0), (13.62, 20, 11.22, 14, 0)], seen="the front")


DATES.update({
    "247161233": (1925, 1955, "timber house clad anew in shaped boards, with carved shutters"),
    "247161238": (1972, 1988, "narrow three-storey house under one slope"),
    "440236495": (1930, 1960, "barn of upright boards"),
    "440236473": (1998, 2010, "yellow house with a clipped gable and a bowed balcony"),
    "247162234": (1930, 1960, "timber shed on the pavement"),
    "440050157": (2005, 2011, "house still in bare render in July 2012, with a dormer over a columned porch"),
    "440049678": (2003, 2011, "house under a many-hipped red roof with two arches"),
    "440050025": (2003, 2011, "green house on a base of yellow stone"),
    "440049591": (2004, 2011, "guest house of three storeys with a long banquet hall"),
    "440049634": (1998, 2009, "restaurant with two gables in cream and mint"),
})


def crowned(line, s, w, y0, y1, color, dark, *, leaves_=2, step=.085):
    """A closed pair of louvred shutters in a frame whose head is cut in a wave."""
    b = [on(line, s - w / 2 - .09, s + w / 2 + .09, y0 - .05, y1, dark, out=.05), face(line, ring([(s - w / 2 - .12, y1), (s + w / 2 + .12, y1), (s + w / 2 + .12, y1 + .06), (s + w * .3, y1 + .05), (s + w * .14, y1 + .13), (s - w * .14, y1 + .13), (s - w * .3, y1 + .05), (s - w / 2 - .12, y1 + .06)]), dark, out=.055)]
    n = max(4, round((y1 - y0) / step))
    for k in range(leaves_):
        a, z = s - w / 2 + w * k / leaves_ + .05, s - w / 2 + w * (k + 1) / leaves_ - .05
        b += [on(line, a, z, y0 + (y1 - y0) * j / n + .012, y0 + (y1 - y0) * (j + 1) / n - .012, color, out=.075) for j in range(n)] + [on(line, (a + z) / 2 - .03, (a + z) / 2 + .03, y0, y1, dark, out=.085)]
    return b


def masztowa(street):
    """Masztowa, on the bend of Kręta."""
    sep = houses(street("ulica Kręta", "2023-10"))
    # 2
    honey, tile, bark, conc = "#c98d50", "#44454a", "#5d3626", "#b9b9b4"
    F, L, R = wall(9.7, 2.4), ((0, 9.7), (0, 2.4)), ((9.7, 2.4), (9.7, 9.7))
    b = grained(saddle(0, 9.7, 2.4, 6.05, 9.7, 2.95, 6.1, 2.95, 2.5, honey, tile, .5, (.35, .35)), honey, "timber") + [on(q, 0, n, .05, 2.75, honey, out=.012, pattern="timber") for q, n in ((F, 9.7), (L, 7.3), (R, 7.3))] + [on(F, a, a + .14, .05, 2.8, bark, out=.03) for a in (0, 9.56)] + [on(R, a, a + .14, .05, 2.8, bark, out=.03) for a in (0, 7.16)]
    b += crowned(F, 1.65, 1.5, .55, 2.15, "#7a4634", bark) + crowned(F, 4.75, 1.0, 1.1, 1.95, "#7a4634", bark) + crowned(F, 7.65, 1.6, .55, 2.35, "#7a4634", bark) + [face(((-.4, 1.86), (10.1, 1.86)), [(0, 2.36), (10.5, 2.36), (10.5, 2.52), (0, 2.52)], bark, out=.03, near=-.03)] + [on(R, .7, 1.15, .7, 1.5, "#d9d9d4", out=.1), slab(9.5, 9.62, 2.24, 2.36, .1, 2.5, "#7a4f3a"), slab(.02, .14, 2.24, 2.36, .1, 2.5, "#7a4f3a")]
    b += stack(5.0, 6.1, 5.7, 7.0, "#8a8278", 1.0, .6, pattern="brick") + lit(L, [(3.6, 1.2, .8, 2.1, 2)], WHITE) + [on(R, 3.0, 4.1, .8, 2.1, "#7a4634", out=.05)] + [slab(3.66, 6.84, 9.7, 12.34, 0, 2.7, honey, pattern="timber"), sheet(3.8, 6.8, 9.7, 12.3, 4.2, 3.0, tile, over=.25)]
    b += [q for p, z in (((-4.6, -.6), (9.9, .5)), ((9.9, .5), (11.6, 2.4)), ((11.6, 2.4), (17.6, 3.6))) for q in lane(p, z, "pales", "#5a2a28", "#5a2a28", (conc, .22), 1.25, 2.4, "#5a2a28", wide=.1)] + [prism([(round(12.6 + .55 * cos(pi * k / 6), 3), round(6.6 + .55 * sin(pi * k / 6), 3)) for k in range(12)], 0, .3, "#c9c0a8")]
    sep("247161233", "Drewniany dom z rzeźbionymi okiennicami, ul. Masztowa 2", "a small timber house standing right on the bend, clad anew in honey-coloured shaped boards under black tiles: three closed pairs of dark louvred shutters under heads cut in a wave, brown corner boards and gutters; brown-red pales on a concrete kerb.",
        [22.9693313, 53.8513760], 9.7, 12.3, colors(honey, tile, bark, conc, chimney="#8a8278"), 2.5, b, cap=[.2, 9.5, 2.6, 9.5], low=[(-1, 11, -1, 2.38, 0), (-1, 3.78, 9.72, 13, 0), (6.82, 11, 9.72, 13, 0)], seen="the front and the right wall")
    # 9
    chalk, umber, stone, rail_ = "#eceeec", "#6a5248", "#b5a08c", "#9a5a4a"
    F, L, R = wall(6.2), left(14.0), side(6.2, 14.0)
    b = [wedge(0, 6.2, 0, 14.0, 5.8, 7.3, 8.1, chalk, axis="t"), sheet(-.35, 6.2, -.55, 14.3, 7.3, 8.15, umber, axis="t", over=0)] + foot((F, L, R), 1.0, stone)
    b += lit(F, [(3.36, 1.42, 1.95, 3.4, 2), (3.98, 1.85, 4.05, 6.1, 3)], WHITE, sill="#8a5a4a") + lit(F, [(4.5, .82, 6.8, 7.6, 2)], WHITE, sill="#6a5248") + [on(F, 2.9, 3.6, .05, .75, "#6a4a40", out=.03)] + deck(2.5, 5.05, -.8, 0, 3.85, "#a59a8c", rail_) + bows((2.55, -.76), (5.0, -.76), rail_, gap=1.25, low=4.0, high=4.4, rise=.3, two=False)
    b += dish(2.55, -.35, 5.75, .55) + dish(.9, -.35, 3.35, .65) + [on(F, .15, .4, 3.1, 3.5, "#6a645c", out=.03), slab(4.62, 4.67, -.12, -.07, 2.0, 9.4, "#6a5248")] + lit(L, [(3.0, 1.4, 1.95, 3.4, 2), (6.5, 1.4, 1.95, 3.4, 2), (3.0, 1.4, 4.5, 6.0, 2)], WHITE) + [slab(-1.4, 0, 4.4, 8.0, 3.7, 3.9, "#a59a8c"), sheet(-1.6, 0, 4.2, 8.2, 5.6, 6.3, umber, axis="t", over=0)] + grid(((-1.35, 8.0), (-1.35, 4.4)), 0, 3.6, 3.9, .95, "iron", rail_) + lit(R, [(5.0, 1.2, 4.5, 5.9, 2), (9.0, 1.2, 1.95, 3.3, 2)], WHITE)
    b += [q for p, z in (((-6.8, -2.2), (-1.2, -2.0)), ((-.9, -2.0), (7.0, -2.1))) for q in lane(p, z, "iron", rail_, None, None, 1.15, 2.7) + bows(p, z, rail_, gap=2.7, low=.7, high=1.0, rise=.28, two=False)] + clump(1.2, -1.2, 1.9, 2.1, "#8a7a44", "#6d8c44") + cypress(5.9, -1.0, .95, 2.4, ("#7aa03c", "#8ab044", "#6d9034")) + spruce(-6.4, .4, 3.4, 6.6, "#5a7a48") + cypress(-1.6, .6, .8, 2.0)
    sep("247161238", "Wąski dom pod jednym skosem, ul. Masztowa 9", "a narrow white house of three storeys under a single slope of brown sheet: one balcony with rust-red curls over the middle of the front, two large white dishes throwing round shadows, a low base; a rust-red fence whose rails run in waves, a big spruce at the corner.",
        [22.9692685, 53.8514833], 6.2, 14.0, colors(chalk, umber, WHITE, stone), 5.8, b, cap=[.2, 6.0, .2, 13.8], seen="the front and the left side past the spruce")
    # the barn
    ply, iron_, zinc, tar = "#a5745a", "#7a6058", "#b5bcbe", "#3a3432"
    F, L, R = wall(8.4, 4.1), ((0, 17.8), (0, 4.1)), ((8.4, 4.1), (8.4, 17.8))
    b = grained(gabled(8.4, 17.84, (3.55, 3.5), (4.2, 6.75), ply, iron_, base=.05, front=4.1, over=.6, out=.45, back=.3), ply, "timber_upright") + [on(q, 0, n, .05, 3.15, ply, out=.012, pattern="timber_upright") for q, n in ((F, 8.4), (L, 13.7), (R, 13.7))]
    b += [on(F, .1, 8.3, 3.08, 3.16, "#5a4438", out=.04), slab(-.1, .15, 3.75, 4.1, 3.1, 3.35, "#5a4438"), slab(8.25, 8.5, 3.75, 4.1, 3.1, 3.35, "#5a4438")]
    b += [slab(2.1, 9.2, 1.2, 4.0, 0, 1.95, zinc, pattern="timber_upright"), sheet(1.9, 9.5, 1.0, 4.05, 2.0, 2.3, "#9aa0a2", over=0, thick=.08)] + [on(((-13.0, -.35), (13.0, -.05)), 0, 26.0, -.1, 1.0, tar, out=.03, near=-.03, pattern="timber_upright"), on(((-13.0, -.35), (13.0, -.05)), 0, 26.0, 1.0, 1.05, "#c9ccd0", out=.07, near=-.07)] + [on(R, 5.0, 8.0, .1, 2.9, "#8a5f4a", out=.05, pattern="timber_upright")]
    b += tree(-2.6, 2.6, 4.2, .5, 3.8, ("#7a8c4c", "#8a9a50", "#6d7f40")) + [slab(-.32, -.2, 3.8, 3.92, 0, 3.2, "#7a5a4a")]
    sep("440236495", "Stodoła z pionowych desek, ul. Masztowa", "a barn of upright boards bleached unevenly to rust and grey, its gable to the street under a roof of brown corrugated sheet; a low lean-to of zinc before it, and the whole plot behind a tall fence of tarred boards.",
        [22.9695991, 53.8513864], 8.4, 17.8, colors(ply, iron_, "#5a4438", "#8a7a6c"), 3.0, b, cap=[.2, 8.2, 4.3, 17.6], low=[(-1, 10, -1, 4.08, 0)], seen="the gable and, from the corner, the right side")


def zywiczna(street):
    """Żywiczna near Nowomiejska."""
    sep = houses(street("ulica Żywiczna", "2024-08"))
    # the yellow house
    lemon, coal, wine, mahog = "#e6d68e", "#33363c", "#6a2a24", "#7a3222"
    F, L, R = wall(7.9), left(8.1), side(7.9, 8.1)
    b = clipend(0, 7.9, 0, 8.1, 4.2, 4.0, 9.3, lemon, coal, drop=2.0, over=1.0, out=1.1) + flank(R, 3.4, 7.2, 3.4, 3.4, 6.2, 8.3, lemon, coal, over=.5, out=.9)
    b += [q for t, s in ((0, -1), (7.9, 1)) for q in (slab(t - .06, t + .06, -.95, 0, 4.3, 4.42, coal),)] + [slab(t - .07, t + .07, -.95, .0, y, y + .14, coal) for t, y in ((1.6, 5.7), (6.8, 5.4))]
    b += gate_panel(F, .45, 2.0, 2.25, mahog, "#5a2418", 6) + lit(F, [(3.0, .6, 1.25, 1.95, 1), (5.75, .68, 1.0, 2.35, 1), (6.95, .68, 1.0, 2.35, 1), (1.75, .95, 3.65, 4.85, 2), (5.85, 1.1, 3.75, 4.95, 2)], wine, sill="#a59a8c", glass="#5f6a72") + leaf(F, 4.0, .85, .25, 2.2, "#7a2a28", None) + lit(F, [(3.75, 1.3, 3.15, 4.85, 2)], wine, glass="#5f6a72") + [on(F, 2.25, 2.55, 1.55, 1.9, "#d9d9d2", out=.1), on(F, 3.85, 4.15, 2.45, 2.55, "#4a4644", out=.08), on(F, 4.5, 7.8, 0, .16, "#4a4442", out=.03)]
    P = [(2.0, 0), (2.1, -.5), (2.6, -.85), (4.9, -.85), (5.4, -.5), (5.5, 0)]
    b += [prism(P, 2.85, 3.05, "#d9c98a", top="#8a4a3a")] + [q for p, z in zip(P, P[1:]) for q in grid((p, z), 0, ((z[0] - p[0]) ** 2 + (z[1] - p[1]) ** 2) ** .5, 3.05, .95, "iron", "#2f2c2a")] + clump(2.5, -.9, .45, .35, "#b5507a", "#6d8c44", base=3.9) + clump(4.5, -.9, .45, .35, "#c45a4a", "#6d8c44", base=3.9) + [slab(2.2, 6.0, -1.6, 0, 0, .2, "#c9a58c")]
    b += lit(R, [(2.0, .8, 1.0, 2.3, 1), (5.3, 1.4, 4.2, 6.0, 2), (5.3, 1.5, .9, 2.4, 2)], wine) + deck(7.9, 8.8, 3.3, 7.3, 3.75, "#a5503c", "#2f2c2a", kind="iron", ends=(False, False)) + grid(((8.75, 3.3), (8.75, 7.3)), 0, 4.0, 3.75, .95, "iron", "#2f2c2a") + lit(L, [(4.0, 1.2, 4.0, 4.8, 2)], wine) + stack(3.1, 4.6, 8.0, 10.3, "#b5503a", .6, .6, pattern="brick") + stack(5.6, 5.6, 8.0, 9.6, "#b5503a", .5, .5, pattern="brick")
    b += [slab(-3.6, -.1, 1.4, 1.5, 2.2, 2.6, "#5a2f2a"), slab(-3.7, 0, 1.3, 7.0, 2.6, 2.75, "#5a2f2a"), slab(-3.6, -3.5, 1.4, 7.0, 0, 2.6, "#5a2f2a"), slab(-3.5, -.1, 6.9, 7.0, 0, 2.6, "#7a7470")] + posts((-.15,), 1.45, 0, 2.6, "#5a2f2a", .12) + [slab(9.6, 12.6, -.6, 3.4, 0, 2.1, "#9a5a3c", pattern="timber_upright"), sheet(9.5, 12.7, -.8, 3.6, 2.15, 2.5, "#7a4230", over=.05, thick=.08)]
    for p, z in (((-6.6, -3.6), (-.2, -3.4)), ((.1, -3.4), (3.0, -3.3)), ((3.3, -3.3), (4.3, -3.2)), ((4.5, -3.2), (12.8, -2.4))):
        b += lane(p, z, "iron", "#2f3134", None, ("#b58a5c", .22) if p[0] > 4 or p[0] < -1 else None, 1.25, 2.6) + [on((p, z), 0, ((z[0] - p[0]) ** 2 + (z[1] - p[1]) ** 2) ** .5, .95, 1.0, "#2f3134", out=.02, near=-.02)]
    b += [q for k in range(4) for q in cypress(-4.6 - .1 * k, -1.8 + 1.7 * k, 1.1, 3.2 - .2 * (k % 2), ("#4d7a34", "#588a3c", "#456c2e"))] + [slab(-3.4, 8.8, -3.2, -.05, 0, .04, "#8f8884")] + logs(6.9, 7.8, -.6, .5, 3, y0=0.0)
    sep("440236473", "Żółty dom z wygiętym balkonem, ul. Żywiczna 2A", "a yellow house whose gable is cut back by a small hip of black tiles: the wide eave rests on brackets, a balcony with a bowed iron balustrade hangs over a dark red door, a mahogany garage gate and wine-red windows; black iron pales with spear heads and a carport beside it. The number on the wall is 2, as on the shed next door.",
        [22.9674135, 53.8525177], 7.9, 8.1, colors(lemon, coal, wine, "#4a4442", chimney="#b5503a"), 3.4, b, cap=[.2, 7.7, .2, 7.9], seen="the front and both sides")
    # the shed
    pitch_, rust, white = "#4f3c34", "#9a4a40", "#dcdad4"
    F, L, R = wall(9.6), left(4.8), side(9.6, 4.8)
    b = saddle(0, 9.6, 0, 2.4, 4.8, 2.55, 4.9, 2.55, 2.2, white, rust, .3, (.35, .25)) + seams(-.35, 9.85, -.3, 2.4, 2.26, 4.9, "#7a3a32", .72) + [sheet(-.35, 9.85, -.3 + .9 * k, -.26 + .9 * k, 2.3 + .9 * .98 * k + .1, 2.34 + .9 * .98 * k + .1, "#7a3a32", over=0, thick=.05) for k in (1, 2)]
    b += [on(F, .9, 9.6, .05, 2.45, pitch_, out=.03, pattern="timber_upright"), on(F, 0, .9, .05, 2.45, "#8a7a68", out=.02, pattern="timber_upright"), on(L, 0, 4.8, .05, 2.45, "#5a463c", out=.03, pattern="timber_upright"), face(L, [(.02, 2.45), (4.78, 2.45), (2.4, 4.75)], "#5a463c", out=.03, pattern="timber_upright")] + [on(F, 5.5, 5.62, .05, 2.45, "#3a2c26", out=.05)]
    b += lit(F, [(.5, .75, .75, 2.2, 1)], "#e4e2da", glass="#6a5648") + [on(F, .12, .88, 1.6, 1.66, "#e4e2da", out=.1)] + [face(R, ring([(2.0, 3.4), (2.45, 3.4), (2.45, 4.0), (2.0, 4.0)]), "#3a342e", out=.04)] + [slab(9.6, 10.9, .3, 1.7, 0, 2.2, white), sheet(9.5, 11.1, .1, 2.0, 2.2, 2.5, "#5f8a60", over=.05, thick=.07), on(((9.6, .3), (10.9, .3)), .15, 1.1, .05, 2.1, "#4a342a", out=.05), on(((9.6, .3), (10.9, .3)), .28, .97, 1.2, 1.9, "#3a2a22", out=.07), on(((9.6, .3), (10.9, .3)), .28, .97, .2, 1.0, "#a5774a", out=.07)]
    b += [q for t, y in ((9.35, 2.2),) for q in (slab(t, t + .12, -.4, -.28, .4, 1.9, "#d9c0b0"), slab(t - .02, t + .5, -.4, -.28, 1.9, 2.05, "#d9c0b0"))] + [q for k in range(9) for q in [*clump(.8 + 1.05 * k, -.75, .85, 1.0 + .2 * (k % 3), "#5a8a34", "#6d9a3c"), slab(.8 + 1.05 * k, .86 + 1.05 * k, -.78, -.72, 1.0, 1.45, "#6d9a3c"), slab(.74 + 1.05 * k, .92 + 1.05 * k, -.83, -.67, 1.4, 1.65, "#c4402c", shape="bush")]]
    b += lane((-.4, -1.3), (15.0, -1.0), "iron", "#7a3a30", None, None, 1.0, 2.2) + [slab(12.4, 14.2, 2.6, 2.7, 0, 1.0, "#5a3428")] + clump(11.8, 2.0, 1.2, .8, "#c43a4a", "#6d8c44")
    sep("247162234", "Czarna szopa z oknem przy ulicy, ul. Żywiczna 2", "a low old shed right on the pavement, boarded with nearly black upright boards under a roof of rusty red sheet; its end wall is whitewashed, a crooked porch with a green tin roof stands beside it and an old white window full of firewood looks to the street; red cannas grow behind the iron pales.",
        [22.9672446, 53.8524032], 9.6, 4.8, colors(white, rust, WHITE, "#8a8074"), 2.2, b, cap=[.2, 9.4, .2, 4.6], seen="the front and the right end")


def weterynaryjna(street):
    """Weterynaryjna as it was in July 2012, the only pictures there are: some of the houses had only just been built."""
    sep = houses(street("ulica Weterynaryjna", "2012-07"))
    # 4
    raw, choc, oak, brick = "#aaa594", "#4a3a34", "#9a5a2c", "#8a4638"
    F, G, L, R = wall(7.5), wall(3.4, 1.6, 10.7), ((0, 7.4), (0, 0)), ((14.1, 1.6), (14.1, 11.2))
    b = saddle(0, 5.2, 0, 3.7, 7.4, 3.2, 6.3, 3.2, 2.8, raw, choc, .7, (.6, 0)) + saddle(3.75, 14.1, .4, 5.8, 11.3, 3.2, 8.0, 3.2, 2.8, raw, choc, .6, (0, .6)) + [sheet(5.2, 12.2, -.7, 1.7, 2.65, 4.35, choc, over=0)] + gablet(9.2, 12.4, 1.7, 5.8, 3.6, 6.2, 8.0, raw, choc, over=.5, out=.5)
    b += [on(F, 2.0, 4.95, .05, 2.45, "#4a4440", out=.03)] + [on(F, 2.1, 4.85, y, y + .04, "#6a5f58", out=.045) for y in (.7, 1.35, 2.0)] + lit(F, [(6.7, 1.45, 1.05, 2.85, 2)], oak, sill="#6a4a34", glass="#5a646a") + leaf(wall(3.2, 1.6, 7.5), 2.0, 1.0, .3, 2.5, oak, "#7a451f", ((.4, .6, .3, .8),)) + lit(G, [(1.75, 1.35, 1.25, 2.85, 2)], oak, sill="#6a4a34", glass="#5a646a") + lit(wall(3.2, 1.7, 9.2), [(1.05, .6, 5.1, 6.1, 1), (2.15, .6, 5.1, 6.1, 1)], oak, glass="#5a646a")
    b += [slab(4.6, 7.9, 1.6, 7.4, 0, 2.9, raw), prism([(round(10.7 + .2 * cos(pi * k / 6), 3), round(-.2 + .2 * sin(pi * k / 6), 3)) for k in range(12)], .3, 3.0, raw), slab(7.6, 11.2, -.5, 1.6, 0, .3, "#8f8a84"), slab(7.4, 12.0, -.9, -.5, 0, .15, "#8f8a84")] + foot((F, G, L, R), .2, "#8f8a80")
    b += [q for t in (3.6, 5.05) for q in [sheet(t, t + 1.35, 1.7, 3.2, 4.72, 5.98, "#d5dade", over=0, thick=.06), sheet(t - .05, t + 1.4, 1.62, 3.28, 4.64, 6.04, "#3a3432", over=0, thick=.03)]] + skylight(2.6, 2.2, (0, 3.2), (3.7, 6.3)) + skylight(7.3, 2.2, (.4, 3.2), (5.8, 8.0)) + stack(7.6, 4.8, 6.6, 9.8, brick, .95, .6, pattern="brick") + dish(10.0, 4.6, 8.0, .36, color="#6a6664") + [slab(5.95, 6.07, -.85, -.73, .1, 2.6, choc), slab(14.0, 14.12, -.3, -.18, .1, 3.0, choc)]
    b += lit(L, [(3.5, 1.0, 1.2, 2.3, 1)], oak) + lit(R, [(4.8, 1.5, 1.0, 2.6, 2), (4.8, 1.3, 4.3, 5.8, 2)], oak) + posts((6.2, 9.0, 11.9, 13.8), -5.6, 0, 1.5, "#8a3a36", .12) + [on(((6.0, -5.7), (14.0, -5.5)), 0, 8.0, 0, .14, "#a5a198", out=.08, near=-.08), slab(.4, 6.0, -5.6, -.1, 0, .04, "#8f8c88")] + [q for t, c in ((7.2, "#d8b43c"), (8.0, "#d8b43c"), (10.0, "#d8a03c")) for q in (slab(t - .3, t + .3, -1.35, -1.1, 0, .22, "#8a4a34"), *clump(t, -1.2, .65, .3, c, "#8a9a3c", base=.18))] + net((-1.2, -5.4), (-1.4, 6.0), "#5a5e5c", high=1.4)
    sep("440050157", "Dom w surowym tynku z lukarną nad gankiem, ul. Weterynaryjna 4", "a house still in bare grey render: one long brown slope runs from the garage over the porch and rests on a round column, above it a gabled dormer with two narrow windows, two solar panels and a brick chimney; oak-coloured frames and door; of the fence only the red posts stand.",
        [22.9561817, 53.8445202], 14.1, 11.4, colors(raw, choc, oak, "#8f8a80", chimney=brick), 2.8, b, cap=[3.9, 13.9, 1.8, 11.0], low=[(7.52, 15, -1, 1.58, 0), (-1, 3.68, 7.42, 12, 0)], seen="the front")
    # the red hipped roof
    sand, poppy, bole, cement = "#d9d2c0", "#b54a38", "#5a3228", "#a8a49a"
    F, C, L, W = wall(7.5, 1.9), wall(12.5, 0, 7.5), ((0, 8.7), (0, 1.9)), ((7.5, 1.9), (7.5, 0))
    b = [tent([(-.7, 1.2), (8.6, 1.2), (8.6, 9.4), (-.7, 9.4)], [(3.4, 5.3), (6.4, 5.3)], 2.75, 6.75, poppy), tent([(6.8, -.7), (20.7, -.7), (20.7, 9.6), (6.8, 9.6)], [(11.4, 4.5), (15.4, 4.5)], 2.75, 8.4, poppy), tent([(10.6, 7.0), (17.1, 7.0), (17.1, 12.2), (10.6, 12.2)], [(13.8, 7.0), (13.8, 9.4)], 2.75, 6.4, poppy)]
    b += [wedge(3.0, 5.9, 2.3, 5.0, 3.6, 5.1, 6.0, "#7a3a30"), sheet(2.8, 6.1, 1.7, 5.2, 5.0, 6.3, poppy, over=.1)] + lit(wall(2.9, 2.3, 3.0), [(1.6, 1.3, 4.0, 5.0, 2)], bole, glass="#4d575c") + gablet(14.0, 16.4, -1.4, 3.0, 2.7, 3.2, 4.7, sand, poppy, over=.35, out=.35) + [slab(14.0, 16.4, -1.4, 0, 2.5, 2.9, sand)] + [prism([(round(t + .17 * cos(pi * k / 5), 3), round(-1.2 + .17 * sin(pi * k / 5), 3)) for k in range(10)], .1, 2.5, "#eeece6") for t in (14.2, 16.2)]
    b += [q for s, dark_ in ((1.85, "#7a4a34"), (5.5, "#5a5048")) for q in (face(F, ring([(s - 1.15, .05), (s + 1.15, .05), *((round(s + 1.15 * cos(pi * k / 8), 3), round(1.05 + 1.15 * sin(pi * k / 8), 3)) for k in range(9))]), "#c4bba6", out=.02), face(F, ring([(s - 1.0, .05), (s + 1.0, .05), *((round(s + 1.0 * cos(pi * k / 8), 3), round(1.05 + 1.0 * sin(pi * k / 8), 3)) for k in range(9))]), dark_, out=.035))]
    b += lit(L, [(5.6, 1.4, .8, 2.1, 1)], "#e4e0d8", glass="#a59c94") + lit(C, [(1.3, .8, 1.0, 2.2, 1), (2.75, .8, 1.0, 2.2, 1), (6.6, .9, .1, 2.2, 1), (10.0, .9, .9, 2.2, 1)], bole, glass="#5a5a58") + leaf(C, 7.7, 1.0, .1, 2.2, bole, sand) + stack(10.8, 4.6, 7.4, 9.4, "#a5503c", 1.2, .7, pattern="brick") + stack(13.6, 4.6, 7.8, 9.1, "#a5503c", 1.0, .6, pattern="brick") + dish(10.0, 3.9, 9.0, .42, color="#5a5a5a") + [q for t in (11.0, 12.2) for q in skylight(t, 1.6, (0, 3.13), (4.5, 8.4))]
    b += [slab(-.1, .02, 1.76, 1.88, .1, 2.7, bole), slab(-.1, .02, 8.7, 8.82, .1, 2.7, bole), slab(7.4, 7.52, -.14, -.02, .1, 2.7, bole)]
    for k in range(7):                                                           # cast panels: a lattice with a curved head between posts
        p, z = (-4.2 + 2.1 * k, -4.0 + .08 * k), (-2.2 + 2.1 * k, -3.92 + .08 * k)
        b += [slab(p[0] - .16, p[0] - .0, p[1] - .09, p[1] + .09, 0, 1.45, cement), slab(p[0] - .2, p[0] + .04, p[1] - .13, p[1] + .13, 1.45, 1.55, cement), *trellis((p, z), .02, 1.96, .25, 1.05, .32, cement, .09), on((p, z), 0, 2.0, 0, .28, cement, out=.03, near=-.03), on((p, z), 0, 2.0, 1.0, 1.1, cement, out=.03, near=-.03)]
        b += [face((p, z), ring([(1.0 + cos(pi * j / 6), 1.1 + .3 * sin(pi * j / 6)) for j in range(7)]), cement, out=.03, near=-.03)]
    b += [slab(t - .22, t + .22, d - .22, d + .22, 0, 1.45, "#9a4a3a", pattern="brick") for t, d in ((-4.8, -3.6), (-6.2, .4), (-6.4, 3.0))] + gate((-6.2, .7), (-6.4, 2.7), 1.3, "#a9b0b4") + gate((-6.1, .1), (-5.0, -3.3), 1.3, "#a9b0b4")
    sep("440049678", "Dom pod czerwonym dachem z dwoma łukami, ul. Weterynaryjna 2", "a low cream house under a red tiled roof of many hips: two wide arches with a brown garage gate in one of them, a dormer faced with brown boards, a little gable on white columns over the entrance; a fence of cast concrete lattice panels with curved heads.",
        [22.9566233, 53.8444683], 20.0, 11.5, colors(sand, poppy, bole, "#a59c8a", chimney="#a5503c"), 2.75, b, cap=[.2, 19.8, 2.1, 8.5], low=[(-1, 7.48, -1, 1.88, 0), (-1, 7.48, 8.72, 13, 0), (16.42, 21, 8.92, 13, 0), (7.4, 11.08, 10.52, 13, 0)], seen="the long front and the left end")
    # the green house
    mint, forest, rosew, ochre = "#a9c396", "#44583f", "#8a4a30", "#a58a4c"
    F, G, L, D = wall(5.4), wall(7.2, 1.2, 5.4), left(10.8), wall(3.4, .7, 1.1)
    b = saddle(0, 8.8, 0, 5.0, 10.8, 4.15, 9.0, 3.4, 3.2, mint, forest, .65, (.6, 0)) + saddle(8.8, 12.6, 1.2, 5.6, 10.8, 3.5, 7.4, 3.3, 3.0, mint, forest, .7, (0, .6)) + gablet(1.2, 4.4, .7, 5.0, 4.3, 6.6, 8.3, mint, forest, over=.55, out=.6)
    b += lit(F, [(2.3, 1.24, 1.75, 3.15, 2)], rosew, sill="#7a4028", glass="#5a646c") + lit(wall(3.2, .7, 1.2), [(1.65, 1.35, 4.85, 6.35, 2)], rosew, glass="#5a646c") + lit(L, [(5.45, .82, 1.75, 3.1, 1), (7.1, .8, 1.75, 3.1, 1), (5.45, .82, 4.5, 5.9, 1), (7.1, .8, 4.5, 5.9, 1)], rosew, glass="#5a646c") + [on(L, s - .3, s + .3, .1, .8, rosew, out=.05) for s in (4.3, 8.4)]
    b += [q for ln, n in ((F, 5.4), (L, 10.8)) for q in rubble(ln, .01, n - .01, 0, .95, "#7a6438", (ochre, "#b59a58", "#96793e", "#c0a868"), size=.24)] + [slab(5.4, 8.8, 0, 1.2, 3.0, 4.15, mint), prism([(round(8.5 + .17 * cos(pi * k / 6), 3), round(.2 + .17 * sin(pi * k / 6), 3)) for k in range(12)], .7, 3.0, "#8a5a4c")] + rubble(G, .6, 1.8, .7, 2.9, "#6a5a54", ("#8a7468", "#6d5a52", "#a58c7c", "#7a5f58"), size=.4) + leaf(((5.4, 0), (5.4, 1.2)), .6, .95, .7, 2.8, "#8a5230") + gate_panel(G, 3.2, 5.1, 2.5, "#9a6034", "#744522") + [on(G, 2.4, 2.6, 2.1, 2.5, "#3a3432", out=.1)]
    b += rounds(6.9, 1.2, 2.7, .7, 5, "#7a6662") + [slab(12.6, 15.8, 1.0, 6.6, 2.75, 2.9, forest)] + posts((15.6,), 1.2, 0, 2.75, "#4a3a30", .16) + posts((15.6,), 6.2, 0, 2.75, "#4a3a30", .16) + skylight(6.6, 2.0, (0, 4.15), (5.0, 9.0)) + stack(5.8, 5.2, 8.6, 9.8, "#6a4a40", .7, .6, pattern="brick") + dish(3.6, 3.2, 8.9, .34, color="#3a3a3c") + [slab(.02, .14, -.14, -.02, .1, 4.0, bole), on(F, .35, .6, 3.25, 3.55, "#a04a3c", out=.03), on(F, .85, 1.05, 3.2, 3.5, "#eeeeea", out=.08)]
    b += [q for k in range(7) for q in clump(1.0 + .8 * k, -.8, .9, .6, ("#c43a6a", "#d8a83c", "#7a9a44")[k % 3], "#6d8c44")] + cypress(.6, -.7, .5, 1.1) + clump(4.6, -.9, .9, .7, "#a5b5a5", "#8fa090") + [slab(-3.0, 14.0, -7.0, -1.2, 0, .04, "#a5a29c")] + net((-7.0, 2.0), (-3.4, 13.0), "#3f5a44", high=1.2, gap=2.0)
    sep("440050025", "Zielony dom na cokole z żółtego kamienia, ul. Weterynaryjna", "a leaf-green house under dark green tiles on a base of small ochre stones: a gabled dormer over the front, a rounded flight of steps to a recessed door beside a wall of broken stone, a round brown column, rosewood frames; a flower bed along the wall.",
        [22.9552915, 53.8448477], 12.6, 10.8, colors(mint, forest, rosew, ochre, chimney="#6a4a40"), 3.2, b, cap=[.2, 12.4, 1.4, 10.6], low=[(5.42, 14, -1, 1.18, 0)], seen="the front and the left gable")
    # the guest house
    pink, butter, cocoa, gold = "#dcb8a4", "#ddd0a4", "#5f4640", "#b58a3c"
    F, P, R, X, Q = wall(13.6, 0, 1.6), wall(1.6, 0, 15.2), ((16.8, 0), (16.8, 6.4)), ((16.8, 6.4), (16.8, 11.6)), ((15.3, 11.6), (15.3, 32.0))
    b = [slab(1.6, 15.2, 0, 11.6, 3.5, 8.0, butter), body([(1.6, 7.9), (15.2, 7.9), (15.2, 8.0), (8.4, 11.7), (1.6, 8.0)], 0, 11.6, butter), pitch(.7, 7.5, 8.4, 11.75, -.7, 12.0, cocoa, .14), pitch(8.4, 11.75, 16.1, 7.5, -.7, 12.0, cocoa, .14)]
    b += [slab(12.0, 16.8, 6.4, 11.6, 3.5, 9.6, butter)] + flank(X, 0, 5.2, 9.0, 9.5, 9.6, 11.5, butter, cocoa, over=.5, out=.55) + [slab(0, 1.7, 5.4, 11.5, 0, 9.6, butter)] + flank(((0, 11.5), (0, 5.4)), 0, 6.1, 9.0, 9.5, 9.6, 11.4, butter, cocoa, over=.5, out=.5)
    b += [tent([(14.9, -.4), (17.4, -.4), (17.4, 6.5), (14.9, 6.5)], [(15.25, 1.2), (15.25, 6.4)], 3.45, 4.9, cocoa), wedge(1.6, 8.45, 11.6, 32.0, 3.0, 3.6, 7.5, pink, axis="t"), wedge(8.45, 15.3, 11.6, 32.0, 3.0, 7.5, 3.6, pink, axis="t"), pitch(1.0, 3.25, 8.45, 7.55, 11.6, 32.5, cocoa, .13), pitch(8.45, 7.55, 15.9, 3.25, 11.6, 32.5, cocoa, .13)]
    b += lit(F, [(4.3, 1.1, 6.75, 8.6, 2), (9.7, 1.5, 6.75, 9.1, 2), (3.3, 1.6, 3.75, 6.0, 2), (10.9, 1.7, 3.75, 6.1, 2)], WHITE, glass="#7a868c") + lit(F, [(7.1, .7, 5.2, 6.1, 1), (7.1, .7, 3.75, 4.3, 1)], WHITE, glass="#7a868c") + [on(F, 6.4, 7.8, .05, 9.8, pink, out=.03)]
    b += [q for a, z, y in ((1.9, 6.6, 6.55), (8.2, 14.4, 6.6), (1.9, 6.4, 3.45), (8.0, 14.6, 3.5)) for q in (slab(a, z, -1.2, 0, y - .18, y, "#d5c8a8"), slab(a - .06, z + .06, -1.28, -1.18, y - .2, y + .03, cocoa))] + leaf(F, 11.6, 1.0, .1, 2.25, "#f0f0ee", WHITE) + leaf(F, 2.6, 1.0, .1, 2.25, "#f0f0ee", WHITE) + leaf(F, 4.4, 1.0, .1, 2.25, "#f0f0ee", WHITE) + lit(F, [(7.1, 1.6, .1, 2.4, 2)], WHITE)
    b += lit(((15.2, 0), (15.2, 6.4)), [(3.9, 1.0, 4.85, 6.4, 1)], WHITE) + lit(R, [(2.9, 1.1, .8, 2.7, 1), (5.4, 1.1, .8, 2.7, 1)], WHITE) + lit(X, [(s, 1.25, y0, y1, 2) for s in (1.7, 3.9) for y0, y1 in ((7.9, 9.5), (4.9, 6.5))] + [(1.9, 1.3, .8, 2.7, 1)], WHITE) + lit(Q, [(3.0, 1.0, 1.2, 2.6, 1), (6.4, 1.2, 1.2, 2.6, 2), (10.0, 1.2, 1.2, 2.6, 2), (13.6, 1.2, 1.2, 2.6, 2), (17.2, 1.2, 1.2, 2.6, 2)], WHITE) + lit(((1.45, 32.0), (1.45, 11.6)), [(s, 1.4, 1.0, 2.7, 2) for s in (3.0, 7.0, 11.0, 15.0)], WHITE)
    b += [slab(15.32, 15.9, 12.0, 12.9, 2.0, 2.7, "#e9e9e6")] + [q for t, d, y in ((9.2, -.35, 7.4), (10.4, -.35, 4.4), (15.6, 3.9, 4.95)) for q in clump(t, d, 1.0, .4, "#c4303a", "#6d8c44", base=y - .1)] + stack(10.6, 3.4, 9.4, 11.8, gold, 1.0, .6, pattern="brick") + stack(12.2, 6.6, 9.8, 11.9, gold, .8, .6, pattern="brick") + dish(5.9, -.4, 9.3, .4, color="#3a3a3c") + foot((F, P, R, X), .2, "#8f7a6c") + [slab(16.0, 16.12, -.16, -.04, .1, 3.5, cocoa), slab(15.1, 15.22, -.16, -.04, 4.4, 7.6, cocoa)]
    b += [on(((21.6, -5.6), (22.0, 2.6)), 2.75 * k + .05, 2.75 * k + 2.65, .05, 1.35, "#a5563a", out=.03, near=-.03, pattern="timber") for k in range(3)] + [q for k in range(3) for q in trellis(((21.6, -5.6), (22.0, 2.6)), 2.75 * k + .1, 2.75 * k + 2.6, 1.35, 1.7, .22, "#a5563a", .035)] + [slab(18.6, 22.0, 2.7, 6.6, 0, 2.3, "#a9b4bc", pattern="timber_upright"), slab(18.5, 22.1, 2.6, 6.7, 2.3, 2.4, "#5a4a44")] + net((22.2, 7.0), (21.0, 32.0), "#3f5a44", high=1.3, gap=3.0) + [slab(-6.0, 20.0, -12.0, -1.3, 0, .04, "#8f9096")]
    sep("440049591", "Pensjonat z salą weselną, ul. Słowicza 1", "a tall guest house, pink below and butter yellow above, under brown tiles: its gable carries four thin balcony slabs, cross gables look to both sides, red geraniums hang in the windows and yellow brick chimneys stand on the ridge; behind it runs a long low banquet hall. The signs are left out.",
        [22.9550990, 53.8446105], 16.9, 32.0, colors(pink, cocoa, WHITE, "#8f7a6c", chimney=gold), 3.5, b, cap=[1.8, 15.1, .2, 31.8], low=[(-1, 1.58, -1, 5.3, 0), (-1, 1.38, 11.6, 33, 0), (15.42, 18, 11.62, 33, 0)], seen="the gable and the right side")
    # the restaurant
    sage, straw, moss, russ = "#b5d0b8", "#d2c39c", "#3f5f48", "#9a4a38"
    F, G, L, W, C = wall(7.0, 2.3), wall(6.2, 0, 7.0), ((0, 16.0), (.2, 2.3)), wall(12.4, 2.3, 21.2), wall(8.0, 2.3, 13.2)
    b = [slab(.2, 21.2, 2.3, 14.8, 4.0, 5.2, sage), slab(.2, 7.1, 2.35, 14.8, 5.2, 7.2, straw), slab(13.8, 21.2, 2.35, 14.8, 5.2, 7.2, straw), slab(7.1, 13.8, 2.35, 14.8, 5.2, 5.9, straw)] + saddle(7.1, 13.8, 2.3, 7.9, 14.8, 6.0, 10.2, 6.0, 5.7, straw, moss, .5, (0, 0)) + gablet(.2, 7.1, 2.3, 14.8, 7.0, 7.3, 10.3, straw, moss, over=.65, out=.6) + gablet(13.8, 21.4, 2.3, 14.8, 7.0, 7.3, 11.1, straw, moss, over=.7, out=.6)
    b += [on(q, a, z, 5.1, 5.35, "#5f9a6c", out=.03) for q, a, z in ((F, 0, 6.9), (C, .6, 8.0))] + [on(q, a, z, 1.7, 1.95, "#5f9a6c", out=.03) for q, a, z in ((F, 0, 6.9), (C, 3.0, 8.0))] + [on(q, a, z, 8.05, 8.28, "#5f9a6c", out=.03) for q, a, z in ((F, .5, 6.4), (C, 1.2, 7.4))] + foot((F, L), .9, "#b9b5ae") + [on(G, 0, 6.2, 0, .85, russ, out=.03), on(C, 0, 8.0, 0, 1.0, russ, out=.03), on(((13.2, 0), (13.2, 2.3)), 0, 2.3, 0, .85, russ, out=.03)]
    b += lit(F, [(4.0, 1.25, 8.6, 10.0, 1), (5.0, 1.0, 5.75, 7.1, 1), (5.1, 1.4, 2.1, 4.2, 1)], WHITE, sill="#8a4a38", glass="#6d7880") + lit(C, [(3.6, 1.25, 8.9, 10.3, 1), (2.3, 1.0, 5.75, 7.3, 1), (2.4, 1.5, 2.0, 4.15, 1), (2.2, 1.1, .2, .8, 1)], WHITE, sill="#8a4a38", glass="#6d7880") + lit(G, [(3.8, 2.15, 1.75, 3.65, 1)], WHITE, sill="#8a4a38", glass="#8a8478") + lit(((13.2, 0), (13.2, 2.3)), [(1.2, 1.4, 1.75, 3.65, 1)], WHITE, sill="#8a4a38", glass="#8a8478")
    b += [slab(7.0, 13.2, 0, 2.3, 0, 4.0, sage), sheet(5.4, 14.6, -.6, 2.3, 3.85, 5.05, moss, over=0), rubble(((7.0, 2.3), (7.0, 0)), .1, 1.6, .9, 2.8, "#7a4a3c", ("#9a5a48", "#8a4e3e", "#a56a54"), size=.25)[0], slab(4.6, 7.0, 0, 2.3, 0, .9, "#b5b0a8", top="#a5604c"), slab(3.6, 4.6, .4, 2.3, 0, .45, "#b5b0a8", top="#a5604c")]
    b += [on(((21.24, 2.3), (21.24, 14.8)), .1, 3.6, 5.4, 7.15, "#6a6456", out=.03), slab(21.2, 22.3, 2.0, 6.2, 5.0, 5.2, "#3f4a44"), sheet(21.2, 22.7, 1.7, 9.0, 7.4, 6.6, moss, axis="t", over=0)] + crossrail(((21.25, 2.05), (22.25, 2.05)), 0, 1.0, 5.2, 1.0, "#4a6a50", 1) + crossrail(((22.25, 2.05), (22.25, 6.1)), 0, 4.0, 5.2, 1.0, "#4a6a50", 3) + posts((22.2,), 2.1, 0, 6.9, "#3a403c", .14)
    b += [slab(21.2, 33.6, 2.3, 14.8, 0, 3.4, "#dfe6e2")] + saddle(21.2, 33.6, 2.3, 8.5, 14.8, 3.5, 5.3, 3.5, 3.3, "#dfe6e2", moss, .5, (0, .4)) + lit(W, [(2.4, 1.4, 1.3, 2.7, 2), (5.6, 1.4, 1.3, 2.7, 2), (9.0, 1.4, 1.3, 2.7, 2)], WHITE) + lit(((33.6, 2.3), (33.6, 14.8)), [(4.0, 1.4, 1.3, 2.7, 2), (8.4, 1.4, 1.3, 2.7, 2)], WHITE) + lit(L, [(4.0, 1.5, 2.1, 4.0, 2), (9.0, 1.5, 2.1, 4.0, 2), (4.0, 1.2, 5.7, 7.1, 2), (9.0, 1.2, 5.7, 7.1, 2)], WHITE)
    b += stack(10.4, 8.8, 9.8, 11.0, "#8a4a3c", .8, .6, pattern="brick") + stack(17.0, 9.0, 10.4, 11.9, "#8a4a3c", .8, .6, pattern="brick") + [slab(13.3, 13.42, -.1, .02, .1, 3.9, "#2f3a34"), slab(21.1, 21.22, 2.1, 2.22, .1, 5.0, "#2f3a34")]
    b += lane((-1.2, -1.2), (30.0, -3.4), "pales", "#6d6a50", None, None, 1.15, 2.5) + tree(27.0, -1.2, 5.6, .4, 6.6, ("#5f8a3c", "#6d9844", "#527a34")) + tree(31.4, 0, 4.8, .4, 5.6, ("#5f8a3c", "#6d9844", "#527a34")) + clump(-1.0, -.6, 1.4, 1.5, "#4d7a34", "#5a8a3c") + [slab(21.6, 24.0, -5.0, -3.6, 0, .6, "#5a4638", shape="bush")]
    sep("440049634", "Restauracja o dwóch szczytach w zieleni i kremie, ul. Żurawia 46", "a large house with two gables under green tiles, mint below and cream above with green bands between: a dining room with big windows comes forward on a russet base under one long slope, the right gable is cut open for a balcony with slanting boards, a lower white wing runs on behind the trees; weathered pales. The signs are left out.",
        [22.9564305, 53.8442571], 33.6, 17.6, colors(sage, moss, WHITE, "#b9b5ae", chimney="#8a4a3c"), 4.0, b, cap=[.4, 21.0, 2.5, 14.6], low=[(-1, 6.98, -1, 2.28, 0), (13.22, 35, -1, 2.28, 0), (21.22, 33.6, 2.3, 14.8, 3.3), (10.32, 35, 14.82, 19, 0), (.2, 10.3, 14.82, 17.6, 4.0)], seen="the front and its left corner")


# Walls away from the front that a street still shows from afar and no picture does: guessed windows, at the heights of those that were seen,
# as (wall, places along it, sills and heads). Every entry says that what is not named as seen is a guess.
BACKS = {
    "440236338": [(((13.65, 7.24), (10.11, 7.2)), (1.8,), ((1.2, 2.4), (4.0, 5.4), (7.0, 8.3))), (((10.08, 13.97), (2.93, 13.97)), (1.6, 5.6), ((1.2, 2.4), (4.0, 5.4), (7.0, 8.3)))],
    "440236279": [(((10.65, 10.69), (6.35, 10.69)), (2.1,), ((0.5, 1.8), (3.0, 4.5), (6.0, 7.4))), (((6.35, 9.87), (0.0, 9.87)), (1.4, 5.0), ((0.5, 1.8), (3.0, 4.5), (6.0, 7.4)))],
    "440236646": [(((9.15, 9.7), (0.0, 9.74)), (2.1, 7.1), ((0.8, 1.9), (3.5, 5.0), (6.4, 7.7)))],
    "440237150": [(((4.1, 10.43), (-0.0, 10.43)), (2.0,), ((1.3, 2.3), (3.4, 4.6))), (((11.42, 9.99), (4.1, 10.03)), (1.7, 5.7), ((1.3, 2.3), (3.4, 4.6)))],
    "440237327": [(((6.27, 17.01), (0.3, 17.16)), (1.3, 4.7), ((0.9, 2.0), (3.1, 4.5), (6.1, 7.5)))],
    "440237439": [(((7.84, 9.44), (0.0, 9.44)), (1.8, 6.1), ((0.8, 2.0), (3.2, 4.7), (6.0, 7.6)))],
    "1085184740": [(((11.71, 14.19), (2.61, 14.19)), (2.1, 7.1), ((0.8, 2.6),))],
    "1223695445": [(((9.44, 9.9), (0.0, 9.91)), (2.2, 7.3), ((1.0, 2.6),))],
    "440050109": [(((10.6, 10.07), (-0.0, 10.07)), (1.6, 5.6, 8.7), ((2.4, 3.8),))],
    "440049998": [(((10.09, 9.48), (0.0, 9.49)), (1.5, 5.3, 8.3), ((1.9, 3.3),))],
    "440049759": [(((19.46, 7.99), (15.42, 8.0)), (2.0,), ((1.3, 2.7), (4.3, 5.8))), (((15.43, 8.19), (10.72, 8.2)), (2.4,), ((1.3, 2.7), (4.3, 5.8))), (((10.72, 9.79), (7.03, 9.79)), (1.8,), ((1.3, 2.7), (4.3, 5.8))), (((7.03, 8.19), (2.49, 8.2)), (2.3,), ((1.3, 2.7), (4.3, 5.8)))],
    "440049632": [(((12.48, 8.5), (4.1, 8.33)), (1.9, 6.5), ((0.8, 2.2),)), (((4.1, 8.13), (0.01, 7.78)), (2.1,), ((0.8, 2.2),))],
    "440050150": [(((9.53, 10.03), (0.12, 9.99)), (2.2, 7.3), ((2.2, 3.6),))],
    "440050187": [(((11.65, 13.01), (2.4, 12.86)), (2.2, 7.2), ((1.0, 2.0), (3.4, 4.8)))],
    "440049875": [(((9.07, 9.44), (-0.0, 9.46)), (2.1, 7.1), ((2.3, 3.7),))],
    "1085184696": [(((7.23, 8.26), (-0.0, 8.26)), (1.7, 5.7), ((1.1, 2.6),)), (((14.12, 15.79), (9.57, 15.79)), (2.3,), ((1.1, 2.6),))],
    "440049914": [(((13.47, 8.53), (9.89, 8.53)), (1.8,), ((1.2, 2.6),)), (((9.92, 9.09), (0.87, 9.08)), (2.1, 7.0), ((1.2, 2.6),))],
    "440049773": [(((14.88, 8.62), (11.21, 8.62)), (1.8,), ((0.8, 2.4),)), (((11.22, 10.27), (7.22, 10.27)), (2.0,), ((0.8, 2.4),)), (((7.23, 9.87), (3.46, 9.86)), (1.9,), ((0.8, 2.4),))],
    "440049550": [(((11.93, 14.72), (8.09, 14.76)), (1.9,), ((1.0, 2.4),)), (((3.69, 14.8), (-0.0, 14.8)), (1.8,), ((1.0, 2.4),))],
    "439564687": [(((17.07, 9.88), (9.7, 10.08)), (1.7, 5.8), ((1.0, 2.2), (3.8, 5.2))), (((11.19, 25.18), (0.05, 25.16)), (1.7, 5.8, 9.1), ((1.0, 2.2), (3.8, 5.2)))],
    "439564802": [(((9.58, 6.03), (0.0, 6.03)), (1.4, 5.0, 7.8), ((1.0, 2.2),))],
    "629977970": [(((11.99, 11.52), (7.62, 11.52)), (2.2,), ((1.0, 2.6),)), (((7.62, 15.05), (0.0, 15.04)), (1.8, 6.0), ((1.0, 2.6),))],
    "439564896": [(((8.52, 15.15), (3.55, 16.65)), (2.6,), ((1.6, 2.9), (3.8, 5.0)))],
    "440049972": [(((5.13, 9.91), (0.0, 9.91)), (2.6,), ((0.8, 1.8), (3.0, 4.5)))],
    "440050227": [(((7.62, 15.63), (1.18, 15.63)), (1.5, 5.1), ((0.9, 2.1),))],
    "252114476": [(((13.08, 6.96), (9.08, 6.96)), (2.0,), ((0.7, 1.7), (2.8, 4.2))), (((8.98, 9.86), (0.0, 9.54)), (2.1, 7.0), ((0.7, 1.7), (2.8, 4.2)))],
    "252114471": [(((9.49, 10.45), (0.01, 10.45)), (2.2, 7.4), ((1.8, 3.1), (4.3, 5.6)))],
    "252115464": [(((9.0, 9.48), (0.0, 9.46)), (2.1, 7.0), ((1.5, 2.9), (4.4, 5.9)))],
    "439594788": [(((12.08, 8.09), (0.0, 8.08)), (1.9, 6.3, 9.9), ((1.5, 2.9), (4.2, 5.5)))],
    "439594900": [(((4.5, 9.21), (0.0, 9.2)), (2.3,), ((0.8, 1.8),))],
    "439594680": [(((9.67, 9.41), (0.0, 9.42)), (1.5, 5.1, 7.9), ((0.5, 1.7),))],
    "978800654": [(((3.49, 15.97), (0.0, 15.92)), (1.7,), ((0.9, 2.4),)), (((9.8, 14.11), (3.51, 14.07)), (1.4, 5.0), ((0.9, 2.4),)), (((17.89, 14.2), (12.14, 14.15)), (1.3, 4.6), ((0.9, 2.4),))],
    "978800647": [(((5.94, 11.0), (0.0, 10.99)), (1.3, 4.7), ((1.0, 2.4),)), (((12.82, 15.3), (5.94, 15.31)), (1.6, 5.4), ((1.0, 2.4),))],
    "978800645": [(((11.96, 13.47), (2.68, 13.49)), (2.2, 7.2), ((0.9, 2.4),))],
    "978800704": [(((10.11, 11.64), (0.0, 11.68)), (1.5, 5.3, 8.3), ((1.0, 2.4),)), (((14.05, 10.19), (10.11, 10.13)), (2.0,), ((1.0, 2.4),))],
    "978800803": [(((11.68, 16.74), (1.36, 16.71)), (1.6, 5.4, 8.5), ((0.9, 2.6),))],
    "978800821": [(((4.16, 12.87), (0.0, 12.84)), (2.1,), ((1.0, 2.5),)), (((10.19, 14.6), (4.14, 14.61)), (1.4, 4.8), ((1.0, 2.5),)), (((17.5, 18.18), (10.21, 18.2)), (1.7, 5.7), ((1.0, 2.5),)), (((21.64, 14.56), (17.49, 14.57)), (2.1,), ((1.0, 2.5),))],
    "978800723": [(((16.49, 13.02), (4.41, 13.06)), (1.9, 6.3, 9.9), ((1.0, 2.4),))],
    "978800734": [(((11.68, 9.91), (-0.0, 9.94)), (1.8, 6.1, 9.6), ((0.8, 2.2),))],
    "978800714": [(((3.59, 9.83), (0.0, 9.84)), (1.8,), ((1.2, 2.6),)), (((7.48, 11.24), (3.59, 11.23)), (1.9,), ((1.2, 2.6),)), (((13.57, 12.93), (7.48, 12.93)), (1.4, 4.8), ((1.2, 2.6),)), (((17.27, 11.24), (13.57, 11.24)), (1.8,), ((1.2, 2.6),))],
    "247161238": [(((6.17, 14.04), (0.0, 14.04)), (1.4, 4.9), ((1.9, 3.4), (4.4, 5.9)))],
    "440236473": [(((7.91, 8.09), (0.0, 8.1)), (1.8, 6.2), ((1.0, 2.3),))],
    "440050157": [(((3.71, 7.35), (0.11, 7.41)), (1.8,), ((1.1, 2.6),)), (((14.05, 11.17), (3.78, 11.36)), (1.6, 5.4, 8.4), ((1.1, 2.6),))],
    "440049678": [(((16.39, 11.48), (11.16, 11.48)), (2.6,), ((0.9, 2.2),)), (((11.15, 10.49), (7.51, 10.49)), (1.8,), ((0.9, 2.2),)), (((7.5, 8.74), (0.0, 8.67)), (1.7, 5.9), ((0.9, 2.2),)), (((20.03, 8.88), (16.39, 8.88)), (1.8,), ((0.9, 2.2),))],
    "440050025": [(((12.53, 10.79), (-0.0, 10.84)), (1.9, 6.5, 10.3), ((1.7, 3.1),))],
    "440049634": [(((33.56, 14.77), (10.26, 14.78)), (1.8, 6.1, 9.6, 13.8, 17.3, 21.6), ((1.4, 3.0),)), (((10.26, 17.53), (1.88, 17.61)), (1.9, 6.5), ((1.4, 3.0),))],
    "978800731": [(((15.45, 34.22), (0.58, 34.17)), (1.7, 5.8, 9.1, 13.3), ((1.3, 2.7), (4.9, 6.5)))],
}


# Where the mapped wall is not quite straight, what lies flat on it stands a little further out: the axis and the place of the wall, the tones
# concerned (none: all of them), and by how much.
PROUD = {
}
