"""Buildings that took their look from the generic recipe, read off Street View (round twenty-three): the works and depots of Tytoniowa, the
rest of Słowackiego with its boatyard, and the houses of Młodości and Jabłoniowa. Every building was looked at and carries its own colours, openings, roof,
yard and fence. The plans from the map, the eaves, ridges and slopes from the GUGiK surface model; places along the fronts were read off the
panoramas, scaled by the mapped corners. Walls that were not seen are guessed and say so."""
from market import dates as _dates
from schematy8 import WHITE, arch, slab
from schematy11 import on, window_on
from schematy12 import colors, flat, sheet, unlined
from schematy13 import face
from schematy15 import MONTHS, body, deck, fins, flight, flip, pitch, rubble, streets, windows
from schematy16 import dish, lane, pots, side, spruce, thujas
from schematy17 import clump, tree
from schematy18 import grid, hedge, leaves, left, saddle
from schematy19 import flank, gablet, solar, steps
from schematy20 import cypress, hipblocks, seams, settle, villa
from schematy21 import net, tiled
from schematy22 import spike

DATES = {
}
MONTHS.update({"2012-07": "July 2012", "2019-06": "June 2019", "2021-07": "July 2021"})


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def ribbed(line, s0, s1, y0, y1, shade, step=.5, out=.03):
    """Upright ribs of a corrugated or trapezoidal wall: narrow darker strips on the wall that stands behind them."""
    n = max(1, round((s1 - s0) / step))
    return [on(line, s0 + (s1 - s0) * (k + .3) / n, s0 + (s1 - s0) * (k + .55) / n, y0, y1, shade, out=out) for k in range(n)]


def joints(line, s0, s1, ys, shade, out=.02, high=.03):
    """Level joints of a wall of blocks, panels or boards at the heights `ys`."""
    return [on(line, s0, s1, y, y + high, shade, out=out) for y in ys]


def gabled(w, depth, eaves, apex, wall, roof, *, base, front=0.0, t0=0.0, over=.4, out=.5, back=.3, verge=None, thick=.14):
    """A long building with its gable to the street: the walls above `base` between t0 and w, two slopes running back from the street."""
    (ax, ay), (yl, yr) = apex, eaves
    kl, kr = (ay - yl) / (ax - t0), (ay - yr) / (w - ax)
    a, z, v = t0 - over, w + over, verge or roof
    ya, yz = yl - kl * over, yr - kr * over
    b = [body([(t0, base), (w, base), (w, yr), (ax, ay), (t0, yl)], front, depth, wall)]
    b += [pitch(a, ya + .02, ax, ay + .02, front - out, depth + back, roof, thick), pitch(ax, ay + .02, z, yz + .02, front - out, depth + back, roof, thick)]
    return b + [pitch(a, ya - .06, ax, ay - .06, front - out - .05, front - out, v, .22), pitch(ax, ay - .06, z, yz - .06, front - out - .05, front - out, v, .22)]


def bars(spec, frame, d=0.0, rows=2):
    """Industrial glazing: (t, width, sill, head, lights) with level bars as well as upright ones."""
    return windows(spec, frame, d) + [slab(s[0] - s[1] / 2, s[0] + s[1] / 2, d - .085, d - .04, s[2] + (s[3] - s[2]) * k / rows - .025, s[2] + (s[3] - s[2]) * k / rows + .025, frame) for s in spec for k in range(1, rows)]


def clear(blocks, cols):
    """Upright blocks whose street face lies in the plane of the mapped front step out of it, and those that share the plane of its plinth start above it."""
    out = []
    for b in blocks:
        t0, t1, d0, d1 = b["rect_m"]
        if b.get("shape", "box") == "box" and abs(d0) <= .0051 and d1 > d0 and b["color"] != cols["wall"]:
            b = dict(b, rect_m=[t0, t1, -.014, d1])
        elif b.get("shape", "box") == "box" and -.0751 <= d0 <= -.0449 and b["from_m"] < .13 < b["to_m"] and b["color"] != cols["plinth"]:
            b = dict(b, from_m=.13)
        out.append(b)
    return out


def entries(h):
    out = []
    street = streets(out, DATES)
    tytoniowa_west(street)
    tytoniowa_middle(street)
    tytoniowa_works(street)
    slowackiego_north(street)
    slowackiego_yards(street)
    slowackiego_end(street)
    mlodosci_even(street)
    mlodosci_odd(street)
    jabloniowa_east(street)
    jabloniowa_west(street)
    for e in unlined(out):
        e["params"]["blocks"] = settle(clear(e["params"]["blocks"], e["params"]["colors"]))
    return out


DATES.update({
    "245272744": (1978, 1992, "long low shop and workshop of a machine depot"),
    "430332405": (1975, 1995, "yard shed with glass-block windows"),
    "364436703": (1975, 1990, "two-storey office block under a flat roof"),
    "245272572": (1980, 1995, "long workshop, its street end clad in timber later"),
    "245272583": (1975, 1995, "long low building with its gable to the street"),
    "364436700": (1970, 1990, "store of corrugated sheet"),
})


def tytoniowa_west(street):
    """From the corner by the barracks: the machine depot and the builders' yards, photographed in August and September 2024."""
    ty, se = street("ulica Tytoniowa", "2024-08"), street("ulica Tytoniowa", "2024-09")
    # the depot shop on its terrace
    chalk, royal, sky, brick = "#e8e7e2", "#2f4f9a", "#7d9dcc", "#a5603f"
    b = windows([(3.8, 4.9, .95, 3.5, 3), (17.3, 5.4, .95, 3.55, 4)], WHITE) + bars([(3.8, 4.9, .95, 3.5, 3), (17.3, 5.4, .95, 3.55, 4)], WHITE, -.0)[-2:]
    b += [slab(8.2, 13.8, -.05, 0, .05, 3.6, WHITE), *(slab(8.32 + 1.1 * k, 9.3 + 1.1 * k, -.07, -.05, .15, 2.45, "#4d575c") for k in range(5)), *(slab(8.32 + 1.1 * k, 9.3 + 1.1 * k, -.07, -.05, 2.6, 3.5, "#5a4a4a") for k in range(5)), slab(10.45, 10.5, -.09, -.07, 1.0, 1.4, "#c9cbcc")]
    b += windows([(29.7, 5.2, 2.65, 3.75, 3), (35.8, 5.1, 2.65, 3.75, 3), (41.7, 5.0, 2.65, 3.75, 3)], WHITE) + [slab(t - w / 2, t + w / 2, -.03, 0, .8, 2.1, sky) for t, w in ((29.7, 5.2), (35.8, 5.1), (41.7, 5.0))] + [slab(25.4, 25.8, -.03, 0, 3.1, 3.5, "#2f4a80")]
    b += [slab(t - .05, t + .05, -.1, 0, .1, 4.3, "#4d4a4c") for t in (22.0, 33.0, 50.6)] + [slab(1.0, 9.2, 1.5, 1.7, 4.4, 5.2, "#b9becb"), slab(13.6, 34.5, 1.5, 1.7, 4.4, 5.2, "#b9becb")]
    b += [slab(t - .12, t + .12, -3.3, -3.06, -.9, 5.3, royal) for t in (8.4, 13.6)] + [slab(8.28, 13.72, -3.3, -3.06, 5.12, 5.34, royal), slab(9.0, 9.2, -3.1, 0, 3.55, 3.68, royal), slab(12.8, 13.0, -3.1, 0, 3.55, 3.68, royal)]
    b += [face(((0, -3.35), (30, -3.35)), [(5.9, 3.2), (16.1, 3.2), (16.1, 3.4), (13.5, 4.1), (11.0, 4.35), (8.5, 4.1), (5.9, 3.4)], "#c5cbd6", out=.08), slab(5.9, 16.1, -3.3, 0, 3.3, 3.38, "#a9b4c4")]
    b += [slab(-2.0, 7.0, -4.4, -4.1, -1.2, .25, brick, pattern="brick"), slab(15.0, 52.5, -4.4, -4.1, -1.2, .25, brick, pattern="brick"), slab(-2.0, 7.0, -4.1, -.02, -1.0, .04, "#b5b0a4"), slab(15.0, 52.5, -4.1, -.02, -1.0, .04, "#b5b0a4"), slab(7.0, 15.0, -3.6, -.02, -1.0, .05, "#a5553f")]
    b += [slab(7.0 - .35 * k, 15.0 + .35 * k, -3.6 - .38 * (k + 1), -3.6 - .38 * k, -1.2, .05 - .19 * (k + 1), "#a5553f") for k in range(5)] + [on(((t, -5.4), (t, -3.6)), 0, 1.8, y, y + .05, royal) for t in (7.6, 14.4) for y in (.5, .85)] + [slab(t - .03, t + .03, d, d + .06, -1.0, .9, royal) for t in (7.6, 14.4) for d in (-5.4, -4.5, -3.65)]
    b += [q for t, w in ((.6, 1.6), (3.4, 2.0), (5.6, 1.4), (17.0, 2.2), (20.2, 1.8), (24.0, 2.4), (27.6, 2.0), (32.0, 2.6), (35.6, 2.0), (38.0, 2.4), (42.6, 2.4), (46.0, 2.8), (49.6, 2.6)) for q in clump(t, -2.9, w, .85, "#3f5c3a", "#4d6d44")]
    b += [q for s in (3.0, 7.4, 11.4) for q in window_on(left(14.3), s, 2.6, 1.0, 3.3, WHITE, across=3)]
    se("245272744", "Pawilon bazy maszyn na ceglanym tarasie, ul. Tytoniowa", "a long low shop standing on a terrace held by a brick wall with a row of low junipers: white render, broad shop windows at the left, high strips of windows over pale blue fields at the right, round brick steps up to the glazed entrance under a bent canopy that hangs from a tall blue steel frame. The lettering is left out.",
       [23.0045763, 53.8556646], 50.8, 14.3, colors(chalk, "#6d6c6a", WHITE, "#b5b0a4"), 4.3, [flat([.2, 50.6, .2, 14.1], "#6d6c6a", 4.4)], b, party=False, outer=(), rear=[(6 + 8 * k, 3.0, 1.2, 2.0) for k in range(6)], seen="the front and the edge of the left side", over=.35)
    # a yard shed with glass blocks
    lime, moss, plank = "#e6e4da", "#2f7a4a", "#7a4a34"
    b = [body([(0, 3.7), (13.8, 3.7), (13.8, 4.0), (0, 4.0)], 0, 9.3, lime), sheet(.25, 13.55, .1, 9.3, 4.0, 4.6, "#5a5c5a", over=.0), slab(0, 13.8, -.22, .1, 3.72, 4.0, "#2f5a3e")]
    b += [face(((t, 9.4), (t, -.25)) if t < 1 else ((t, -.25), (t, 9.4)), p, lime, out=.25 if t > 1 else .0, near=0 if t > 1 else -.25) for t, p in ((0, [(0, 3.7), (9.65, 3.7), (9.65, 4.75), (0, 5.0)]), (13.8, [(0, 3.7), (9.65, 3.7), (9.65, 5.0), (0, 4.75)]))]
    b += [q for t in (1.9, 5.2, 8.5, 12.0) for q in (slab(t - 1.2, t + 1.2, -.04, 0, 2.7, 3.45, "#2f6d9a"), *(slab(t - 1.2 + .3 * k - .012, t - 1.2 + .3 * k + .012, -.05, -.04, 2.7, 3.45, "#8fb3cc") for k in range(1, 8)), slab(t - 1.2, t + 1.2, -.05, -.04, 3.06, 3.09, "#8fb3cc"))] + [slab(0, 13.8, -.02, 0, .1, 2.45, "#cfc9b8")]
    b += [pitch(13.9, 3.75, 25.2, 2.35, -.5, 9.3, "#4d3a30", .12), slab(14.0, 25.0, 9.1, 9.3, 0, 2.3, plank), *(slab(t, t + .14, -.2, -.06, 0, 3.7 - .124 * (t - 13.9), "#4d3a30") for t in (14.0, 17.6, 21.2, 24.7)), slab(14.0, 19.2, -.1, -.04, .3, 2.2, plank), *(slab(14.0, 19.2, -.12, -.1, .3 + .24 * k, .33 + .24 * k, "#5a3426") for k in range(8))]
    b += [slab(t, t + .8, .4, 1.2, 0, 1.15, c) for t, c in ((19.6, "#3f6da5"), (20.6, "#c9b43a"), (21.5, "#c9b43a"), (22.4, "#4d7a3c"), (23.4, "#4d7a3c"))] + lane((-5.4, -2.0), (21.4, -2.0), "iron", moss, None, ("#e2e0d8", .3), 1.75, 2.7) + [slab(21.6, 24.6, -2.6, -.9, 0, 2.0, "#eeede8"), slab(21.4, 24.8, -2.8, -.7, 2.0, 2.15, "#d5d3cc")] + lane((24.8, -2.0), (28.0, -2.0), "iron", moss, None, None, 1.8, 1.6)
    se("430332405", "Magazynek z niebieskimi luksferami, ul. Tytoniowa", "a low white store under a single slope between two raised side walls, four strips of blue glass blocks under its green eave; beside it an open shed of dark boards with coloured bins under a falling roof; green iron along a white kerb and a little white gate box.",
       [23.0054645, 53.8557978], 24.8, 19.0, colors(lime, "#5a5c5a", WHITE, "#cfc9b8"), 3.7, [flat([.2, 13.6, .2, 9.1], "#5a5c5a", 3.72)], b, party=False, low=[(13.8, 25, -1, 20, .05), (-1, 13.8, 9.42, 20, .05)], outer=(), seen="the front", over=.02)
    # the office block
    mauve, cocoa, night = "#c2a698", "#7d6459", "#3a3636"
    up, lo = [(5.4, 2.2, 6.6, 7.95, 2), (9.4, 2.2, 6.6, 7.95, 2), (13.1, 2.3, 6.6, 7.95, 2)], [(5.4, 2.2, 3.35, 4.7, 2), (9.4, 2.2, 3.35, 4.7, 2), (13.1, 2.3, 3.35, 4.7, 2)]
    b = windows([*up, *lo, (2.0, 1.5, 4.75, 6.1, 1)], WHITE) + [slab(t0, t1, -.025, 0, y0, y1, cocoa) for y0, y1 in ((6.6, 7.95), (3.35, 4.7)) for t0, t1 in ((6.5, 8.3), (10.5, 11.95))] + [slab(0, 16.3, -.03, 0, 0, 2.25, cocoa), slab(0, 16.3, -.12, 0, 8.75, 9.05, night)]
    b += [slab(1.1, 3.0, -.06, -.03, .9, 3.2, "#4a3a36"), slab(.8, 3.4, -1.4, 0, 3.5, 3.72, "#4a4240"), *steps(1.0, 3.1, -2.6, -1.1, .9, 5, "#9a958c", night), slab(1.0, 3.1, -1.1, 0, 0, .9, "#9a958c")] + windows([(7.0, 1.2, .9, 1.5, 2), (13.1, 1.3, .9, 1.5, 2)], WHITE, -.03) + [slab(.08, .18, -.1, 0, .1, 8.8, "#6d5a52")]
    b += [slab(8.4, 8.5, 5, 5.1, 9.0, 13.2, "#8d9092"), *(slab(8.2, 8.7, 4.95, 5.0, y, y + .5, "#c9cbcc") for y in (12.1, 12.7)), slab(11.0, 11.1, 7, 7.1, 9.0, 11.6, "#8d9092"), slab(10.7, 11.4, 6.9, 7.2, 11.0, 11.6, "#c9cbcc"), slab(15.2, 16.0, 1.0, 1.6, 9.0, 9.35, night)]
    b += [q for s, y in ((3.0, 6.6), (3.0, 3.35), (8.0, 6.6), (8.0, 3.35)) for q in window_on(side(16.3, 11.9), s, 2.0, y, y + 1.35, WHITE)] + cypress(9.0, -7.0, 4.0, 5.8, ("#4d6d3c", "#5a7a46", "#3f5c30")) + clump(6.4, -7.0, 2.6, 2.2, "#4d6d3c", "#5a7a46") + clump(12.0, -7.4, 2.4, 1.9, "#5a7a46", "#4d6d3c") + cypress(-1.4, -1.8, 1.8, 2.6)
    b += lane((-1.4, -18.6), (24.0, -18.6), "iron", "#26262a", "#a5452f", ("#a5452f", .35), 1.6, 3.6, wide=.65, cap="#c9bfae") + lane((-8.8, -18.0), (-2.6, -18.6), "iron", "#26262a", "#a5452f", None, 1.5, 6, wide=.65)
    ty("364436703", "Beżowy biurowiec z brązowymi pasami, ul. Tytoniowa 10", "a two-storey office block over a brown basement, set far back in a yard: dusty pink render with brown fields between the windows, the stair window half a floor lower beside them, a flat roof with two aerial masts; thujas before the door, black iron between stout red brick piers along the pavement.",
       [23.0109567, 53.8544536], 16.3, 11.9, colors(mauve, "#5a5a5a", WHITE, cocoa), 8.8, [flat([.2, 16.1, .2, 11.7], "#5a5a5a", 8.85)], b, party=False, outer=(), rear=[(3 + 3.5 * k, 2.0, y, 1.35) for k in range(4) for y in (3.35, 6.6)], seen="the front over the fence", over=.02)
    # the workshop with the boarded head
    tar, larch, zinc, snow = "#4a443f", "#7d5638", "#b9c1c7", "#e6e2da"
    b = hipblocks(0, 14.1, 0, 14, 3.75, 7.4, zinc, over=.75) + gabled(14.1, 40, (3.75, 3.75), (7.05, 7.4), snow, zinc, base=3.6, front=7.0, over=.75, out=0)
    b += [slab(0, 14.1, -.05, 0, 0, 3.6, tar), *(slab(.02 + .28 * k, .25 + .28 * k, -.075, -.05, .1, 3.55, ("#544b44", "#3f3a36", "#5f5349", "#48413c")[k * 7 % 4]) for k in range(6)), *(slab(9.9 + .28 * k, 10.13 + .28 * k, -.075, -.05, .1, 3.55, ("#6d5240", "#574437", "#7a5a44")[k * 5 % 3]) for k in range(1))]
    b += [slab(2.0, 14.0, -.085, -.05, 2.75, 3.55, larch), *(slab(2.0 + .3 * k, 2.02 + .3 * k, -.095, -.085, 2.75, 3.55, "#5f3f28") for k in range(1, 40)), slab(6.1, 8.0, -.085, -.05, .1, 2.75, larch), slab(6.7, 7.4, -.1, -.085, 1.4, 2.3, "#26262a")]
    b += [slab(t, t + 1.05, -.08, -.05, .3, 2.7, "#3d474c") for t in (2.1, 3.4, 4.7)] + [slab(t - .1, t + .1, -.18, -.05, .1, 2.75, "#6d4a30") for t in (2.0, 3.27, 4.57, 5.87)] + [slab(8.3, 11.6, -.08, -.05, .3, 2.7, "#3d474c"), *(slab(8.3 + 1.1 * k, 8.36 + 1.1 * k, -.1, -.08, .3, 2.7, "#c9cbcc") for k in range(4)), slab(8.0, 14.0, -1.9, 0, 0, .3, "#a5503c"), slab(8.2, 13.8, -2.2, -1.9, 0, .15, "#a5503c")]
    L = left(40)
    b += [on(L, 24.5, 40, 0, 3.6, "#3f3d3e", out=.03), *ribbed(L, 24.6, 39.9, 0, 3.6, "#4a4849", .6, .045)] + [q for s in (27.0, 31.5, 36.0) for q in window_on(L, s, 2.4, .9, 2.8, "#8d8f90", out=.085, across=3)] + [q for s in (4.0, 8.5, 13.0, 17.5, 22.0) for q in window_on(L, s, 1.8, 1.2, 2.7, WHITE)] + [on(L, 14.6, 16.0, .1, 2.9, "#c9705c", out=.04), slab(4.2, 5.0, 26, 26.8, 5.6, 7.6, "#c98a4a", pattern="brick")]
    b += lane((-14.0, -1.6), (-1.0, -1.6), "iron", "#2c2c2e", None, None, 1.6, 2.6)
    ty("245272572", "Warsztat z drewnianą głowicą pod srebrnym dachem, ul. Tytoniowa 7", "a long low workshop under pale sheet whose street end was made into a showroom: dark upright boards at the corners, a band of reddish larch over tall panes between timber posts, a red deck before the glazed entrance, the roof hipped to the street; the left side starts in graphite sheet and goes on in cream render.",
       [23.0102921, 53.8549215], 14.1, 40.0, colors(snow, zinc, WHITE, "#8d8a84"), 3.6, [flat([.2, 13.9, .2, 39.8], zinc, 3.62)], b, party=False, outer=(), rear=[(3, 2, 1, 1.6), (11, 2, 1, 1.6)], seen="the front and the left side from the west", over=.02)
    # the cream gable at the back of the yard
    cream, umber = "#e9dfc0", "#5a3f30"
    b = gabled(15.5, 48.5, (3.8, 4.4), (11.2, 6.3), cream, "#8a7a6c", base=3.4, t0=5.8, over=.6, out=.7, verge=umber) + [face(((0, 0), (30, 0)), [(6.4, 4.45), (9.8, 4.45), (9.8, 5.55)], "#6d4a36", out=.05), face(((0, 0), (30, 0)), [(12.6, 4.45), (15.0, 4.65), (12.6, 5.7)], "#6d4a36", out=.05)]
    b += windows([(7.6, 1.6, 2.0, 3.3, 2), (13.6, 1.6, 2.0, 3.3, 2)], umber) + [slab(10.1, 12.2, -.05, 0, .3, 3.2, "#5a4a3c"), slab(10.25, 11.1, -.07, -.05, .4, 3.1, "#3d474c"), slab(9.8, 12.5, -.9, 0, 0, .3, "#a59a8a"), slab(5.8, 15.5, -.03, 0, 0, .7, "#b5a58a"), slab(9.2, 9.75, 1.4, 1.95, 4.6, 8.6, "#3fae6d")]
    R = side(15.5, 48.7)
    b += [q for k in range(9) for q in window_on(R, 3 + 5.2 * k, 1.7, 1.2, 2.7, WHITE)] + [sheet(0, 5.9, 27.4, 47.5, 3.0, 3.4, "#8a8c8c", over=.05)] + spruce(17.6, -5.0, 4.0, 12.0, "#4f6d54") + lane((-6.0, -18.5), (14.0, -18.5), "iron", "#2c2c2e", None, None, 1.6, 2.6)
    ty("245272583", "Kremowy budynek z zielonym kominem na placu, ul. Tytoniowa 7", "a long low building at the back of a builders' yard, its cream gable to the street with brown boarded corners under dark verges, a door between two brown windows and a bright green flue beside the ridge; a tall spruce at its right corner, black pales along the yard.",
       [23.0100157, 53.8551322], 15.5, 48.7, colors(cream, "#8a7a6c", umber, "#b5a58a"), 3.4, [flat([6.0, 15.3, .2, 48.5], "#8a7a6c", 3.42)], b, party=False, low=[(-1, 5.82, 27.3, 49, 3.0)], outer=(), seen="the gable from the street, across the yard", over=.02)
    # the store of corrugated sheet
    grey, dim = "#9a9a94", "#83837d"
    b = saddle(0, 27.3, 0, 5.0, 9.8, 4.55, 5.55, 4.3, 4.0, grey, "#7d7a74", .5, (.7, .7)) + ribbed(((0, 0), (27.3, 0)), 0, 27.3, .3, 4.45, dim, .42) + joints(((0, 0), (27.3, 0)), 0, 27.3, (1.3, 2.35, 3.4), "#77766f", .05) + [slab(-.7, 28.0, -.62, -.5, 4.2, 4.6, "#a5a49c")]
    b += [slab(7.1, 12.5, -.12, -.05, 1.75, 4.05, "#5f7f9c"), slab(7.18, 12.42, -.14, -.12, 1.83, 3.97, "#c9d3d8")] + [slab(0, 27.3, -.06, 0, 0, .3, "#8d8a80"), slab(20.6, 24.4, -.2, -.05, .1, 2.0, "#6d6a62"), *(slab(20.7 + .3 * k, 20.75 + .3 * k, -.22, -.2, .1, 2.0, "#5a5750") for k in range(13)), face(((0, -.22), (30, -.22)), [(20.0, .2), (20.3, .2), (24.0, 1.9), (24.0, 2.05)], "#83806f", out=.06)]
    b += ribbed(left(9.8), 0, 9.8, .3, 4.3, dim, .42) + ribbed(side(27.3, 9.8), 0, 9.8, .3, 4.3, dim, .42) + net((-3.0, -1.6), (31.0, -1.6), "#4a6d50", high=2.3, gap=3.2) + clump(-.4, -.9, 3.2, 2.3, "#5f8040", "#6d9048")
    ty("364436700", "Magazyn z szarej blachy falistej, ul. Tytoniowa 10", "a store wholly clad in weathered corrugated sheet, blind to the street, under a low roof of the same: an old pale board in a blue frame on the wall, a stack of planks leaning at the right, wire mesh on green posts along the pavement.",
       [23.0115597, 53.8545295], 27.3, 9.8, colors(grey, "#7d7a74", WHITE, "#8d8a80"), 4.0, [flat([.2, 27.1, .2, 9.6], "#7d7a74", 4.02)], b, party=False, outer=(), seen="the front", over=.02)


DATES.update({
    "476321640": (1985, 2000, "workshop under two low slopes, rendered later"),
    "476321641": (2008, 2016, "low pavilion under a hipped roof of seamed sheet"),
    "439595236": (1975, 1990, "row of steel stores"),
    "439594789": (1975, 1990, "long low building of a depot, a garden shop later"),
    "439594818": (1970, 1990, "open-gabled store on steel trusses"),
})


def tytoniowa_middle(street):
    """The north side up to the bend and the lane beyond it, the lane photographed only in July 2012."""
    ty, old = street("ulica Tytoniowa", "2024-08"), street("ulica Tytoniowa", "2012-07")
    # the workshop under two slopes
    cream, stone, graph = "#e6e1d5", "#a8a19b", "#4a4c4e"
    b = gabled(17.8, 8.8, (5.75, 5.75), (8.3, 6.95), cream, graph, base=4.0, over=.45, out=.9) + [body([(17.8, 3.9), (29.2, 3.9), (29.2, 4.1), (17.8, 5.05)], 0, 12, cream), pitch(17.6, 5.08, 29.8, 4.05, -.9, 12.3, graph, .14), pitch(17.6, 5.0, 29.8, 3.97, -.95, -.9, graph, .2)]
    b += [slab(0, 29.2, -.03, 0, 0, 3.2, stone), slab(0, 17.8, -.031, 0, 3.2, 4.4, stone), slab(0, 29.2, -.04, 0, 0, .55, "#7a7672")] + windows([(3.6, 1.7, 1.5, 2.95, 2), (8.8, 1.7, 1.5, 2.95, 2), (12.6, 1.15, 1.45, 3.0, 1), (15.5, 1.2, 1.45, 3.0, 1)], "#5f5a56", -.03) + windows([(19.5, 1.25, 1.45, 2.75, 2), (22.8, 1.3, 1.45, 2.75, 2), (26.4, 1.4, 1.45, 2.75, 2)], WHITE, -.03)
    b += [slab(.6 + 1.2 * k, .72 + 1.2 * k, -.85, 0, 5.62 + min(k * 1.2, 15.4 - k * 1.2) * .15 - .1, 5.72 + min(k * 1.2, 15.4 - k * 1.2) * .15 - .1, "#3f4143") for k in range(15)] + [slab(.05, .2, -.12, -.03, .1, 5.7, "#3f4143"), slab(8.2, 9.4, 4.5, 5.7, 6.9, 7.7, "#5a5c5e"), slab(15.9, 17.0, 1.5, 2.4, 5.6, 6.3, "#3f4143")]
    R = side(29.2, 12.1)
    b += [on(R, 0, 12.1, 0, 2.9, stone, out=.03), on(R, 4.6, 8.6, .1, 3.2, "#8f8984", out=.05)] + ribbed(R, 4.6, 8.6, .15, 3.15, "#7d7772", .5, .06) + window_on(R, 2.3, 1.3, 1.45, 2.75, WHITE)
    b += net((-4.0, -4.4), (16.6, -4.4), "#8a5236", high=1.4, gap=2.6) + lane((19.0, -4.2), (30.8, -4.2), "iron", "#5a5f62", None, None, 1.3, 4) + [q for k in range(9) for y, r in ((.35, 0), (.75, .4), (1.12, .1)) for q in [slab(-2.6 + .85 * k + r, -1.95 + .85 * k + r, -3.9, -2.2, y - .3, y + .05, ("#a57a4a", "#8a6238", "#b58a5a")[(k + int(y * 10)) % 3])]]
    b += tree(5.2, -3.0, 4.6, 1.4, 6.6, ("#6d8a5c", "#5f7c50", "#7a9666")) + tree(9.6, -2.8, 2.6, 1.6, 5.6, ("#6d8a5c", "#5f7c50", "#7a9666")) + clump(9.4, -4.0, 5.2, 3.0, "#5a7a38", "#6d8c44") + [slab(16.9, 17.25, -5.0, -4.65, 0, 6.6, "#d8d4c8"), slab(17.3, 17.5, -5.0, -4.8, 3.2, 6.0, "#d8d4c8"), *(slab(16.88, 17.27, -5.02, -4.63, y, y + .12, "#4a4640") for y in (.8, 1.9, 2.7, 3.6, 4.7, 5.6))]
    ty("476321640", "Szarokremowy warsztat pod dwiema połaciami, ul. Tytoniowa 11", "a low workshop with its broad gable to the street and a wing that carries the slope on: warm grey below, cream above, dark brackets under the overhanging edge of the roof, brown windows in the gable and white ones in the wing; stacked logs, a pine and a lilac behind rusty mesh, the bare forked trunk of a cut birch.",
       [23.0112902, 53.8547562], 29.2, 12.1, colors(cream, graph, WHITE, "#7a7672"), 3.9, [flat([.2, 29.0, .2, 8.6], graph, 3.92)], b, party=False, outer=(), seen="the front and the edge of the right side", over=.02)
    # the pavilion with the trapeze dormers
    dove, slate, blue = "#a59f97", "#3f464a", "#6da0c4"
    b = hipblocks(0, 13.9, 0, 13.6, 3.65, 7.6, slate, over=.95) + [body([(3.0, 4.3), (10.9, 4.3), (8.4, 6.0), (5.4, 6.0)], .9, 4.8, dove), pitch(2.5, 4.05, 5.35, 6.05, .45, 4.8, slate, .13), pitch(8.45, 6.05, 11.4, 4.05, .45, 4.8, slate, .13), hipblocks(5.0, 8.9, .5, 5.5, 5.95, 6.7, slate, over=.35)[0], *hipblocks(5.0, 8.9, .5, 5.5, 5.95, 6.7, slate, over=.35)[1:]]
    F = ((0, .9), (13.9, .9))
    b += [face(F, [(3.5, 4.4), (6.7, 4.4), (6.7, 5.7), (5.3, 5.7)], WHITE, out=.04), face(F, [(3.85, 4.5), (5.2, 4.5), (5.2, 5.5)], "#6d8696", out=.06), face(F, [(5.35, 4.5), (6.55, 4.5), (6.55, 5.6), (5.4, 5.6)], "#6d8696", out=.06), face(F, [(7.2, 4.4), (10.4, 4.4), (8.6, 5.7), (7.2, 5.7)], WHITE, out=.04), face(F, [(7.35, 4.5), (8.5, 4.5), (8.45, 5.6), (7.35, 5.6)], "#6d8696", out=.06), face(F, [(8.65, 4.5), (10.05, 4.5), (8.65, 5.5)], "#6d8696", out=.06)]
    b += windows([(2.3, 2.3, .95, 2.65, 3), (8.4, 2.2, .95, 2.65, 2), (11.5, 2.4, .95, 2.65, 3)], "#d8d3c8") + [slab(3.7, 7.1, -.04, 0, .35, 3.35, "#e9e8e4"), slab(5.9, 7.0, -.055, -.04, 1.4, 3.3, blue), slab(4.35, 6.0, -.07, -.04, .4, 2.6, WHITE), *(slab(4.45 + .78 * k, 5.12 + .78 * k, -.085, -.07, .5, 2.5, "#3d474c") for k in range(2)), slab(0, 13.9, -.03, 0, 0, .4, "#7d7871"), *steps(3.4, 7.4, -2.3, -1.2, .38, 2, "#9a8a7a"), slab(3.4, 7.4, -1.2, 0, 0, .38, "#9a8a7a")]
    L = left(13.6)
    b += [on(L, 1.2, 2.3, .2, 2.6, WHITE, out=.05), on(L, 1.35, 2.15, .3, 2.5, "#4d575c", out=.07)] + [q for s, w in ((5.4, 2.0), (9.6, 2.0)) for q in window_on(L, s, w, .95, 2.65, WHITE)] + [slab(.9, 1.0, 3.4, 9.2, 4.3, 4.31, dove), body([(.6, 4.2), (2.6, 4.2), (2.6, 5.6), (1.7, 5.6)], 4.4, 9.2, dove), slab(.5, 3.6, 4.7, 8.9, 5.6, 5.75, slate)]
    b += [face(((0.95, 9.2), (0.95, 4.4)), [(.4, 4.35), (4.4, 4.35), (3.4, 5.3), (1.4, 5.3)], WHITE, out=.25), face(((0.95, 9.2), (0.95, 4.4)), [(.75, 4.45), (2.3, 4.45), (2.3, 5.2), (1.5, 5.2)], "#6d8696", out=.27), face(((0.95, 9.2), (0.95, 4.4)), [(2.5, 4.45), (4.05, 4.45), (3.35, 5.2), (2.5, 5.2)], "#6d8696", out=.27)]
    b += [q for t, w, y in ((-.6, 1.6, .7), (1.0, 1.4, .7), (2.8, 1.7, 1.0), (4.4, 1.6, 1.0), (6.0, 1.2, .8), (7.8, 1.4, .7), (9.6, 2.0, 1.3), (11.2, 2.6, 1.6), (13.0, 2.0, 1.2)) for q in clump(t, -5.2, w, y, "#4a6a34", "#5a7a3c")] + clump(10.6, -5.0, 2.0, 2.4, "#4d6d38", "#5f7f44") + clump(16.6, -1.6, 4.0, 2.8, "#5a8038", "#6d9044")
    ty("476321641", "Pawilon z trapezowymi oknami w dachu, ul. Tytoniowa 11", "a low grey pavilion under a broad hipped roof of graphite seamed sheet, out of which grow dormers cut at a slant with white three-cornered and square panes, one to the street and one to the drive; wide shop windows with pale blinds, a white field round the glazed door over two steps, dwarf pines along the pavement.",
       [23.0117354, 53.8546725], 13.9, 13.6, colors(dove, slate, WHITE, "#7d7871"), 3.6, [flat([.2, 13.7, .2, 13.4], slate, 3.62)], b, party=False, outer=(), seen="the front and the left side", over=.02)
    # the row of steel stores behind the pines
    pale, rib, rust = "#b5c3ca", "#9fb0b9", "#a58a58"
    b = saddle(0, 48.0, .5, 13.0, 18.3, 4.1, 6.0, 5.0, 3.6, pale, "#6d6f70", .4, (.2, 0)) + saddle(48.0, 72.9, 0, 9.0, 18.9, 5.0, 5.45, 4.8, 3.6, pale, "#7a7672", .4, (0, .3))
    b += joints(((0, .45), (48, .45)), 0, 48, [.5 + .3 * k for k in range(12)], rib, .03, .1) + joints(((48, 0), (72.9, 0)), 0, 24.9, [1.2 + .3 * k for k in range(13)], rib, .03, .1) + [slab(t - .06, t + .06, .36, .45, .1, 4.0, "#6d5a48") for t in (.1, 16.0, 30.0, 47.9)] + [slab(48, 72.9, -.05, 0, 0, 1.05, "#8f8c84"), slab(-.2, 48, .0, .12, 3.85, 4.1, "#6d5a48"), slab(47.9, 73.2, -.5, -.38, 4.72, 5.1, "#5a4a40")]
    b += [q for k in range(2) for q in windows([(5 + 5 * k, 1.6, 1.4, 2.6, 2)], WHITE, .4)] + net((-2, -3.4), (74, -3.4), rust, high=1.7, gap=2.8) + [q for t, w, h in ((26.5, 4.6, 3.4), (43.5, 1.8, 3.2), (46.0, 1.4, 2.6), (49.5, 3.0, 5.2)) for q in clump(t, -1.6, w, h, "#4d7a30", "#5f8c3c", 1.4)]
    b += [on(side(72.9, 18.9), 0, 18.9, 0, 1.05, "#8f8c84", out=.03)] + joints(side(72.9, 18.9), 0, 18.9, [1.2 + .3 * k for k in range(12)], rib, .03, .1)
    ty("439595236", "Rząd blaszanych magazynów za sosnami, ul. Tytoniowa", "a row of joined steel stores with their long blind side to the street: pale blue-grey sheet in level ribs under brown edges, the right one higher on a concrete foot; old mesh in yellowed frames and maple shoots under tall pines.",
       [23.0125414, 53.8545536], 72.9, 18.9, colors(pale, "#6d6f70", WHITE, "#8f8c84"), 3.6, [flat([.2, 47.8, .7, 18.1], "#6d6f70", 3.62), flat([48.2, 72.7, .2, 18.7], "#7a7672", 3.62)], b, party=False, outer=(), seen="the front between the pines", over=.02)
    # the garden shop
    pist, board = "#c9d3ae", "#6d5a48"
    b = [slab(0, 9.2, 0, 42, 3.3, 3.75, pist), slab(-.1, 9.3, -.1, 42.1, 3.75, 3.85, "#8a8c86"), body([(3.0, 3.75), (6.0, 3.75), (5.9, 4.1), (5.4, 4.5), (4.5, 4.65), (3.6, 4.5), (3.1, 4.1)], -.08, .02, "#4d8a3c")] + windows([(2.2, 1.8, 1.0, 2.5, 2), (7.2, 1.7, 1.0, 2.5, 2)], WHITE) + [slab(4.0, 5.2, -.05, 0, .1, 2.4, "#5a4636"), slab(1.0, 1.9, 6, 6.9, 3.8, 5.4, "#eeede8")]
    R = side(9.2, 42)
    b += [q for k in range(8) for q in window_on(R, 3.2 + 5 * k, 1.8, 1.1, 2.6, WHITE)] + [slab(10.0, 12.6, -2.0, -1.9, .1, 1.7, board), *(slab(10.0, 12.6, -2.03, -2.0, .15 + .32 * k, .19 + .32 * k, "#4d3e32") for k in range(5)), *leaves(10.2, 12.6, 1.0, 2.4, -2.1, ("#5a8a34", "#6d9c3c", "#4d7a2c"))]
    b += [q for a, z, d in ((-10.5, -3.6, -3.0),) for q in (*(slab(a, z, d, d + .05, .1 + .2 * k, .24 + .2 * k, "#b98a4a") for k in range(8)), *(slab(a + 1.72 * k, a + 1.72 * k + .1, d - .02, d + .1, 0, 1.9, "#a5783c") for k in range(5)))] + [slab(-2.6, 1.2, -3.1, -3.0, .1, 1.5, "#8a8c8c"), *(slab(-2.6, 1.2, -3.13, -3.1, .15 + .28 * k, .2 + .28 * k, "#6d6f70") for k in range(5))]
    b += [slab(6.4 + a, 6.54 + a, -4.4 + d, -4.26 + d, 0, 1.9, "#a5783c") for a in (0, 1.9) for d in (0, 1.9)] + hipblocks(6.2, 8.6, -4.6, -2.2, 1.9, 2.9, "#c9a58a", over=.2)
    old("439594789", "Ogrodniczy pawilon w głębi alejki, ul. Tytoniowa", "a long low building of pale green render under a flat roof with a round-topped green board over its end wall, a white chimney; before it a fence of honey-coloured lattice, a small timber arbour and a dark plank wall under vine.",
        [23.0146430, 53.8551849], 9.2, 42.0, colors(pist, "#8a8c86", WHITE, "#a5a898"), 3.3, [flat([.2, 9.0, .2, 41.8], "#8a8c86", 3.8)], b, party=False, outer=(), seen="the end and the right side from the lane", over=.02)
    # the store on green trusses
    ash, bottle, tarred = "#b9b8b2", "#1f8a62", "#4a3a30"
    ax, ay = 6.15, 7.0
    b = [slab(0, 12.3, 0, 32.5, 0, 3.05, ash), slab(0, .5, -.12, .3, 0, 4.6, "#8d8a84"), slab(11.8, 12.3, -.12, .3, 0, 4.6, "#8d8a84"), slab(0, 12.3, 32.3, 32.5, 3.05, 4.5, "#77777a"), slab(0, .14, .3, 32.5, 3.05, 4.5, "#8a8c88"), slab(12.16, 12.3, .3, 32.5, 3.05, 4.5, "#8a8c88")]
    b += [pitch(-.6, 4.35, ax, ay, -.9, 33, "#6d6a64", .12), pitch(ax, ay, 12.9, 4.35, -.9, 33, "#6d6a64", .12), pitch(-.6, 4.22, ax, ay - .13, -.95, -.9, tarred, .26), pitch(ax, ay - .13, 12.9, 4.22, -.95, -.9, tarred, .26), pitch(-.5, 4.3, ax, ay - .06, -.88, 32.4, "#3a322c", .05), pitch(ax, ay - .06, 12.8, 4.3, -.88, 32.4, "#3a322c", .05)]
    chord = lambda t: ay - .25 - .392 * abs(t - ax)  # noqa: E731
    def strut(t0, y0, t1, y1, d, w=.05):
        n = ((t1 - t0) ** 2 + (y1 - y0) ** 2) ** .5
        px, py = -(y1 - y0) / n * w, (t1 - t0) / n * w
        return face(((0, d), (30, d)), [(t0 - px, y0 - py), (t1 - px, y1 - py), (t1 + px, y1 + py), (t0 + px, y0 + py)] if t1 > t0 else [(t0 + px, y0 + py), (t0 - px, y0 - py), (t1 - px, y1 - py), (t1 + px, y1 + py)][::-1], bottle, out=.05)
    for d in (.1, 6.2, 12.3):
        b += [slab(.5, 11.8, d - .05, d, 4.55, 4.66, bottle), strut(.5, 4.6, ax, ay - .2, d), strut(ax, ay - .2, 11.8, 4.6, d), slab(ax - .04, ax + .04, d - .05, d, 4.6, ay - .2, bottle)]
        b += [strut(a, 4.6, z, chord(z), d, .035) for a, z in ((2.0, 1.5), (2.0, 2.9), (3.6, 2.9), (3.6, 4.6))] + [strut(a, 4.6, z, chord(z), d, .035) for a, z in ((10.3, 10.8), (10.3, 9.4), (8.7, 9.4), (8.7, 7.7))]
    b += [slab(.5 + 11.3 * k / 7, .5 + 11.3 * (k + 1) / 7, .02, .08, 3.05, 4.4, c) for k, c in enumerate((bottle, "#a9a89e", "#9a988e", "#a9a89e", "#b5b08a", "#9a988e", "#b5803a"))] + [slab(.5 + 11.3 * k / 40, .53 + 11.3 * k / 40, 0, .02, 3.05, 4.4, "#77756c") for k in range(7, 34)] + [slab(.48 + 11.3 * k / 7, .56 + 11.3 * k / 7, -.06, .02, 3.05, 4.5, "#4a3a34") for k in range(8)]
    b += [slab(t0, t1, 33, 58.6, 3.0, y, "#a9a89e") for t0, t1, y in ((0, 12.3, 3.2),)] + [slab(0, 12.3, 49, 58.8, 3.2, 4.4, "#b5b3aa"), slab(12.8, 18.0, -.3, -.2, 0, 2.1, "#8f9ba3"), *(slab(12.8 + .35 * k, 12.92 + .35 * k, -.33, -.3, 0, 2.1, "#7d8a93") for k in range(15)), slab(-6.0, -.2, -.3, -.2, .1, 1.7, "#5a4a3e"), *leaves(-5.8, .4, 1.0, 2.4, -.4, ("#5a8a34", "#6d9c3c", "#4d7a2c"))]
    b += ribbed(side(12.3, 32.5), .4, 32.4, 3.1, 4.4, "#77756c", .6)
    old("439594818", "Wiata na zielonych kratownicach, ul. Tytoniowa", "a long store open under its roof to the lane: a wall of bare concrete between concrete posts, above it sheets of grey, yellowed and rusty corrugated board behind mesh, and over them the bright green steel trusses in the open gable under a dark roof; grey sheet and vine on planks at its sides.",
        [23.0149185, 53.8553559], 12.3, 58.8, colors(ash, "#6d6a64", WHITE, "#8d8a84"), 3.0, [flat([.2, 12.1, 33, 58.6], "#7d7c78", 3.1)], b, party=False, outer=(), seen="the gable and the edge of the left side", over=.02)


DATES.update({
    "299640537": (1978, 1990, "block of flats in four storeys, rendered later"),
    "299640545": (1975, 1985, "three-storey office wing of the cigarette works, painted again in the 2020s"),
    "299640549": (1975, 1985, "low hall of the cigarette works beside its offices"),
    "299817576": (1978, 1992, "row of garages of a block of flats"),
    "299817580": (2005, 2015, "gatehouse of the cigarette works"),
    "299640548": (1978, 2000, "hall of the cigarette works"),
    "299640536": (1978, 2005, "great halls of the cigarette works"),
    "299640551": (1975, 1985, "link between the offices and a hall of the cigarette works"),
    "299640547": (1990, 2010, "tall production box of the cigarette works"),
    "299640554": (1978, 2000, "hall of the cigarette works"),
    "299640555": (2018, 2024, "new hall of the cigarette works"),
})


def tytoniowa_works(street):
    """The cigarette works and its houses beyond the bend: the offices seen in August 2024, the block 14b and the great hall only in July 2012."""
    ty, old, lodge = street("ulica Tytoniowa", "2024-08"), street("ulica Tytoniowa", "2012-07"), street("ulica Tytoniowa", "2021-07")
    # 14b
    lime, kiwi, wine, jade = "#c2cf5a", "#a9ba48", "#6d2f36", "#1f7a5a"
    lvl = (1.35, 4.15, 6.95, 9.75)
    b = [slab(7.6, 11.6, -.12, 0, 0, 13.0, lime), slab(9.0, 10.8, -.14, -.12, 3.0, 13.0, kiwi), slab(6.4, 7.6, 0, .02, 0, 13, lime)]
    b += [slab(0, 19.9, -.02, 0, 0, 1.1, "#7a3a34"), slab(5.8, 14.2, -.14, -.12, 0, .95, "#7a3a34")]
    for y in lvl:
        b += windows([(7.4, 1.3, y + .75, y + 2.1, 2), (12.6, 1.3, y + .75, y + 2.1, 2)], WHITE) + ([] if y > 9 else windows([(10.6, .75, y + 2.75, y + 3.5, 1)], WHITE, -.14))
        for a, z in ((0, 5.7), (14.3, 19.9)):
            k = lvl.index(y)
            b += [slab(a, z, 1.55, 1.6, y, y + 2.62, ("#d8d6d0", "#5a5050", "#8d8a86", "#77706a")[(k + (a > 0)) % 4]), slab(a - .05, z + .05, -.25, 1.55, y - .16, y, "#c9c8b8")] + windows([(a + 1.9, 2.4, y + .75, y + 2.1, 3), (a + 4.2, .8, y + .1, y + 2.1, 1)], WHITE, 1.55)
            c = (wine, "#8a3a24" if a else wine, jade, wine)[k]
            b += [slab(a + .05, z - 1.45, -.24, -.2, y + .08, y + 1.0, c), *fins(z - 1.4, z - .05, -.2, y, 1.0, "iron", "#8d8a84"), slab(a, z, -.26, -.18, y + 1.0, y + 1.06, "#4a4240")] + ([slab(a, z, -.7, 0, y + 2.55, y + 2.6, jade if a else "#a5803a")] if k in (1, 2) else [])
            if (k + (a > 0)) % 2:
                b += pots(a + .5, z - 1.6, -.4, y + .75, 6, "#c8344a", "#5a8a3c")
    b += [slab(a, z, 0, 1.55, 12.55, 12.75, "#5a5652") for a, z in ((0, 5.7), (14.3, 19.9))] + [slab(8.3, 11.8, -2.4, -.12, 2.75, 2.98, "#33302e"), slab(8.6, 11.4, -1.9, -.12, .35, 2.75, lime), slab(9.0, 10.2, -1.93, -1.9, .4, 2.6, "#4a3230"), slab(8.2, 11.7, -2.6, -1.9, 0, .35, "#a5a29a"), slab(10.7, 10.9, -1.94, -1.9, 1.5, 1.8, "#26262a")] + [slab(t, t + .25, -.14, -.12, 11.6, 11.85, "#4a4a40") for t in (7.9, 8.4, 9.5, 10.1)]
    b += [face(((0, .0), (19.9, .0)), [(5.7, 12.6), (14.3, 12.6), (14.3, 13.05), (5.7, 13.05)], "#5a5c5a", out=.2)]
    R, L = side(19.9, 15.3), left(15.3)
    b += [on(q, 5.2, 7.4, 0, 13, "#5fae3c", out=.02) for q in (R, L)] + [p for q in (R, L) for y in lvl for p in window_on(q, 9.6, .9, y + 1.1, y + 2.1, WHITE, across=1)]
    b += lane((-1.8, -2.5), (7.9, -2.5), "iron", "#7a5a30", None, None, .75, 2.4) + lane((11.9, -2.5), (21.4, -2.5), "iron", "#7a5a30", None, None, .75, 2.4) + [slab(6.0, 7.8, -2.9, -2.6, .4, .48, "#4a7a5a"), slab(6.0, 7.8, -2.6, -2.56, .5, .95, "#4a7a5a")]
    b += clump(2.0, -1.5, 1.4, .9, "#5a8a3c", "#6d9c48") + clump(5.4, -1.4, 1.3, 1.0, "#6d9c48", "#5a8a3c") + clump(15.0, -1.5, 1.8, .9, "#5a7a4a", "#6d8c54") + clump(19.4, -1.5, 1.5, 1.5, "#4d6d38", "#5f8044")
    old("299640537", "Limonkowy blok z kwiatami na loggiach, ul. Tytoniowa 14b", "a four-storey block with one stair: lime render with a darker strip over the small landing windows, deep loggias at both ends with wine-red and green balustrades, awnings and boxes of red geraniums; a flat-roofed entrance, a bench and low hoops of brown iron round the flower beds.",
        [23.0130343, 53.8525514], 19.9, 15.3, colors(lime, "#5a5c5a", WHITE, "#7a3a34"), 13.0, [flat([.2, 19.7, 1.7, 15.1], "#5a5c5a", 13.05)], b, party=False, low=[(-.02, 5.7, -.1, 1.6, .9), (14.3, 19.95, -.1, 1.6, .9)], outer=(), rear=[(2.4 + 3.0 * k, 1.5, y + .75, 1.35) for y in lvl for k in range(6)], seen="the front and both ends", over=.02)
    # the painted offices
    snow, lead, foot = "#eceded", "#8d9094", "#9a9da1"
    b = [slab(0, 37.6, -.02, 0, 0, 1.3, foot), slab(0, 37.6, -.03, 0, 1.3, 3.75, "#a5a7ab"), slab(0, 37.6, -.04, 0, 9.55, 10.2, "#c5c7ca")]
    ts = [2.6 + 3.62 * k for k in range(10)]
    for y in (1.75, 4.95, 7.75):
        b += [slab(t - 1.35, t + 1.35, -.05, 0, y - .3, y + 1.75, lead) for t in ts] + windows([(t, 2.0, y, y + 1.45, 2) for t in ts], WHITE, -.05)
    b += [q for t in ts[:8] for q in windows([(t, 1.6, .45, .95, 2)], "#4d7a4d", -.02)] + [slab(28.6, 31.0, -.08, -.05, 1.0, 3.5, WHITE), slab(28.8, 30.8, -.1, -.08, 1.1, 3.4, "#4d6066"), slab(26.8, 33.4, -2.6, -.02, .6, 1.05, "#8d9094"), slab(26.8, 33.4, -2.7, -.02, 3.75, 3.85, "#b9d3cf")] + [slab(t, t + .1, -2.65, -2.55, 1.05, 3.75, "#5fa58c") for t in (26.9, 30.0, 33.2)] + fins(26.9, 33.3, -2.55, 1.05, .9, "iron", "#8d9094")
    tones = ("#e0702a", "#2f6dc4", "#e8b92f", "#4da54a", "#d63f4a", "#7a4aa5", "#35a5b5", "#f0902f")
    runner = [(12.4, 9.3), (13.2, 9.1), (14.0, 8.9), (15.0, 8.9), (15.8, 8.7), (16.6, 8.9), (17.6, 8.4), (18.6, 8.3), (19.6, 8.4), (20.4, 8.1), (14.8, 8.1), (15.6, 7.9), (16.2, 7.7), (15.2, 7.2), (14.6, 6.9), (15.8, 7.0), (16.4, 6.8), (15.0, 6.3), (14.4, 6.0), (15.6, 6.1), (16.6, 6.0), (13.6, 5.4), (14.4, 5.2), (16.0, 5.2), (17.0, 5.2), (17.8, 4.6), (12.8, 4.5), (13.4, 4.6), (12.0, 3.9), (11.2, 3.5), (10.4, 3.1), (9.6, 2.7), (9.2, 2.1), (18.2, 3.9), (18.0, 3.2), (17.6, 2.6), (18.0, 2.0), (18.8, 1.7)]
    b += [q for i, (t, y) in enumerate([(9.4 + (t - 9.2) * 1.5, y) for t, y in runner]) for q in (face(((0, -.05), (37.6, -.05)), [(t - .85, y - .4), (t + .6, y - .5), (t + .8, y + .35), (t - .5, y + .5)], tones[i % 8], out=.03), face(((0, -.05), (37.6, -.05)), [(t - .2, y - .2), (t + .5, y - .4), (t + .7, y + .3)], tones[(i * 3 + 2) % 8], out=.045))]
    b += [slab(t, t + .5, -.09, -.05, y, y + .38, tones[k % 8]) for k, (t, y) in enumerate(((1.0, 4.1), (4.3, 7.0), (8.0, 4.2), (8.2, 7.1), (4.6, 1.2), (.8, 6.9), (22.6, 7.1), (23.0, 4.2), (26.2, 6.9)))]
    b += [slab(-.05, 37.65, .1, .16, 10.9, 10.94, "#b5b8bb"), *(slab(1.8 * k, 1.8 * k + .04, .1, .16, 10.3, 10.94, "#b5b8bb") for k in range(21)), slab(17, 19, 5, 7, 10.3, 11.9, "#a5806a"), slab(21, 21.6, 4, 4.6, 10.3, 11.2, "#d5d6d6")]
    L = left(13)
    b += [on(L, 0, 13, 1.3, 10.2, "#d8dadc", out=.02), on(L, 0, 13, 0, 1.3, foot, out=.03)] + [p for y in (2.0, 5.2, 8.0) for p in window_on(L, 6.5, 1.6, y, y + 1.4, WHITE)] + tree(-4.6, -1.0, 4.4, .6, 7.6, ("#4d7a34", "#5a863c", "#6d9448"))
    ty("299640545", "Biurowiec z kolorowym biegaczem, ul. Tytoniowa", "the three-storey office wing of the cigarette works: white with every window set in a grey field, small panes in the basement, a glazed canopy over the ramp to the door, and across the middle a running man put together of bright patches, from which small coloured squares scatter over the whole front. The lettering is left out.",
       [23.0148469, 53.8540652], 37.6, 13.0, colors(snow, "#77797b", WHITE, foot), 10.2, [flat([.2, 37.4, .2, 12.8], "#77797b", 10.25)], b, party=False, outer=(), rear=[(2.6 + 3.62 * k, 2.0, y, 1.45) for y in (1.75, 4.95, 7.75) for k in range(10)], seen="the front and the edge of the left side", over=.05)
    # the hall with the painted end
    steel, mint = "#a9aeb2", "#5f8d80"
    b = [slab(0, 24.5, -1.9, 11.4, 5.2, 5.45, "#d5d8da"), slab(0, 24.5, -1.95, -1.9, 5.05, 5.5, "#6d4a40"), slab(0, 24.5, -1.85, 0, 5.1, 5.2, "#4d5a56")] + bars([(2.2 + 2.9 * k, 2.3, 1.5, 4.2, 3) for k in range(8)], "#c9d0d0", 0, 3) + [slab(0, 24.5, -.03, 0, 0, 1.3, steel), *(slab(.55 + 2.9 * k, .85 + 2.9 * k, -.1, 0, .1, 5.1, mint) for k in range(9))]
    L = left(11.2)
    b += [on(L, 0, 11.2, 3.6, 5.5, "#4d94d0", out=.03), on(L, 0, 11.2, 2.9, 3.6, "#8fbfe0", out=.03), on(L, 0, 11.2, 0, 2.9, "#4d7a40", out=.03)] + [face(L, p, c, out=.05) for p, c in (([(.2, 4.6), (2.2, 4.5), (3.0, 4.8), (1.6, 5.1)], "#e6eef4"), ([(4.4, 4.2), (6.4, 4.1), (6.8, 4.4), (5.4, 4.7)], "#e6eef4"), ([(7.8, 4.7), (10.6, 4.4), (11.0, 5.1), (9.0, 5.4)], "#e6eef4"), ([(8.4, 4.0), (10.0, 3.9), (9.4, 4.2)], "#d5e3ee"),
            ([(.0, 2.7), (11.2, 2.7), (11.2, 2.95), (5.0, 3.1), (0, 2.9)], "#3f5c50"), ([(4.6, 2.75), (8.6, 2.75), (7.2, 2.95), (5.2, 2.95)], "#b5d3e4"))]
    b += [face(L, p, c, out=.065) for p, c in (([(1.0, .1), (4.4, .1), (4.0, 1.2), (2.4, 1.4)], "#6fa9d0"), ([(2.4, 1.3), (4.1, 1.1), (4.5, 2.1), (3.6, 2.2)], "#7fb5d8"), ([(3.6, 2.1), (4.5, 2.0), (5.4, 2.8), (4.9, 2.8)], "#8fc0e0"), ([(5.2, 1.9), (8.0, 2.0), (7.6, 2.5), (5.6, 2.5)], "#7a9c50"), ([(7.4, .2), (11.0, .2), (11.0, 1.3), (8.2, 1.4)], "#3a6a30"), ([(4.6, .2), (7.0, .2), (6.6, 1.2), (4.9, 1.2)], "#5a8a3c"))]
    b += [on(L, s, s + .22, y, y + .14, c, out=.085) for s, y, c in ((5.2, 1.5, "#c9543c"), (5.6, 1.7, "#e0d5c0"), (6.0, 1.45, "#c9543c"), (6.4, 1.75, "#c9543c"), (5.4, 2.1, "#e0d5c0"), (6.2, 2.15, "#c9543c"), (6.9, 1.9, "#e0d5c0"), (7.2, 2.2, "#c9543c"), (6.6, 1.3, "#e0d5c0"), (5.9, 1.95, "#c9543c"))] + [face(L, [(4.7, .1), (4.85, .1), (5.0, 1.4), (5.6, 2.4), (5.5, 2.4), (4.85, 1.5)], "#d8d4c4", out=.08)]
    b += lane((-1.0, -4.2), (24.5, -4.2), "iron", "#3f6d58", None, None, 2.0, 2.6) + [slab(6 + 2.4 * k, 6.1 + 2.4 * k, -4.0, -3.9, 0, 2.6, "#3f4648") for k in range(5)] + [slab(5.6, 16.2, -5.2, -3.4, 2.6, 2.7, "#4a5254")]
    ty("299640549", "Hala z malowidłem jeziora i lasów, ul. Tytoniowa 14", "a low hall of the cigarette works under a wide overhanging flat roof, tall panes of small lights between green posts along the street, and on its end towards the car park a painting: a river winding out of a lake through forests, red roofs on its bank under a blue sky with clouds. The lettering is left out; the painting is drawn only in outline.",
       [23.0144571, 53.8539153], 24.5, 11.2, colors(steel, "#d5d8da", WHITE, "#8d9094"), 5.2, [flat([.2, 24.3, .2, 11.0], "#d5d8da", 5.3)], b, party=False, outer=(), seen="the street side and the painted end; the painting in July 2022", over=.02)
    # the garages by block 16
    apricot, bark = "#dcb88c", "#4d3f38"
    b = [slab(-.3, 25.9, -.35, 7.0, 3.15, 3.32, "#6d6a66"), slab(-.3, 25.9, -.4, -.35, 2.98, 3.36, bark), slab(0, 25.6, -.02, 0, 0, .25, "#a58f74"), *(slab(8.5 * k - .02, 8.5 * k + .02, -.025, 0, .25, 3.0, "#c9a67c") for k in (1, 2))]
    b += [q for k in range(8) for q in (slab(.35 + 3.15 * k, 2.95 + 3.15 * k, 6.7, 6.76, .05, 2.3, ("#7a4a36", "#6d5a4a", "#5a6d5a", "#7a4a36")[k % 4]), slab(1.63 + 3.15 * k, 1.67 + 3.15 * k, 6.76, 6.78, .05, 2.3, "#3a3230"))] + [slab(26.4, 26.5, .3, .4, 0, 2.5, "#4d5a5a"), slab(31.6, 31.7, .3, .4, 0, 2.5, "#4d5a5a"), slab(26.0, 32.0, 0, 3.0, 2.5, 2.6, "#5a6a6d"), slab(26.2, 31.8, 2.8, 3.0, 0, 2.2, "#e2e0da", pattern="brick")]
    ty("299817576", "Morelowe garaże przy parkingu, ul. Tytoniowa 16", "a low row of garages with its blind back to the works' car park: apricot render under a dark roof edge, at the right end a shelter for bicycles with a white brick back; the doors on the far side towards the block of flats are guessed.",
       [23.0148486, 53.8544779], 25.6, 6.7, colors(apricot, "#6d6a66", WHITE, "#a58f74"), 3.1, [flat([.2, 25.4, .2, 6.5], "#6d6a66", 3.12)], b, party=False, outer=(), seen="the long side to the car park", over=.02)
    # the gatehouse
    taupe, alu = "#a5a197", "#c5c8ca"
    b = [slab(t0 - .35, t1 + .35, d0 - .35, d1 + .1, 2.95, 3.65, alu) for t0, t1, d0, d1 in ((0, 16.0, 2.7, 11.4),)] + [slab(3.4, 12.1, -.35, 3.0, 2.95, 3.65, alu)] + [slab(3.4 + 1.45 * k, 3.43 + 1.45 * k, -.37, -.35, 2.95, 3.65, "#9a9da0") for k in range(1, 6)] + [slab(t, t + .03, 2.33, 2.35, 2.95, 3.65, "#9a9da0") for t in (1.2, 13.4, 15.0)]
    b += [slab(t - .12, t + .12, .2, .44, 0, 2.95, "#c9cbcc", shape="column") for t in (4.2, 7.75, 11.3)] + [slab(3.5, 12.0, -.2, 2.7, 0, .06, "#8a8a86")] + windows([(1.8, 1.2, 1.0, 2.35, 1), (5.2, 1.3, 1.0, 2.35, 2), (13.8, 1.6, 1.0, 2.35, 2)], "#e2e0da", 2.7) + [slab(7.0, 10.6, 2.62, 2.7, .1, 2.6, "#c9cbcc"), *(slab(7.12 + .88 * k, 7.88 + .88 * k, 2.6, 2.62, .2, 2.5, "#5a6d76") for k in range(4))] + [slab(t, t + .04, 2.67, 2.7, .1, 2.95, "#e0ddd5") for t in (.9, 2.9, 4.2, 6.6, 11.6, 15.0)]
    H = ((0.4, -.2), (3.0, .3))                                               # the red heart for bottle caps
    heart = [(1.3, .1), (2.3, 1.0), (2.45, 1.45), (2.15, 1.8), (1.7, 1.8), (1.3, 1.45)], [(1.3, .1), (1.3, 1.45), (.9, 1.8), (.45, 1.8), (.15, 1.45), (.3, 1.0)]
    b += [face(H, p, "#d6392a", out=.25, near=-.25) for p in heart] + [face(H, [(1.3 + (s - 1.3) * .82, .95 + (y - .95) * .82) for s, y in p], c, out=.27) for p, c in zip(heart, ("#7a4a4a", "#7a4a4a"))] + [on(H, .75 + .13 * i, .86 + .13 * i, .72 + .11 * j, .81 + .11 * j, tones[(i * 3 + j * 5) % 8], out=.29) for j in range(4) for i in range(2 - min(j, 2), 7 + min(j, 2))] + [on(H, .8, 1.8, 0, .12, "#d6392a", out=.3, near=-.3)]
    b += [q for s in (3.0, 6.5) for q in window_on(side(16.0, 11.4), s, 1.4, 1.0, 2.3, "#e2e0da")] + [slab(12, 12.6, 9, 9.6, 3.6, 4.4, "#8a6a50")]
    lodge("299817580", "Portiernia z czerwonym sercem na nakrętki, ul. Tytoniowa", "the low gatehouse of the cigarette works: grey panels under a deep band of silver sheet that runs out over the entrance on round posts, and beside the door a big red heart of iron mesh filled with bottle caps of every colour. The sign on the roof is left out.",
          [23.0167423, 53.8548540], 16.0, 21.5, colors(taupe, "#77797b", "#e2e0da", "#8a8a86"), 2.95, [flat([.2, 15.8, 3.0, 11.3], "#77797b", 3.6), flat([.2, 13.9, 11.5, 19.4], "#77797b", 3.5)], b, party=False, low=[(3.6, 11.9, -.1, 2.68, .05)], outer=(), seen="the front, on a visitor's panorama", over=.02)
    # the hall behind the offices
    fog, seam = "#c9cccf", "#b0b4b8"
    b = ribbed(((0, 21.2), (118.7, 21.2)), 0, 9.2, 3.4, 8.2, seam, 1.2, .03) + ribbed(((0, 7.1), (118.7, 7.1)), 9.4, 59.4, 3.6, 8.2, seam, 1.2, .03) + ribbed(((0, 0), (118.7, 0)), 59.6, 98.4, 3.6, 8.2, seam, 1.2, .03)
    b += [slab(9.3, 59.5, 6.95, 7.1, 7.9, 8.5, "#8d9296"), slab(59.5, 98.4, -.15, 0, 7.6, 8.2, "#8d9296")] + bars([(13 + 5 * k, 4.4, 1.3, 3.2, 5) for k in range(9)], "#5a6266", 7.1, 2) + bars([(62.5 + 5 * k, 4.4, 1.3, 3.2, 5) for k in range(7)], "#5a6266", 0, 2) + [slab(9.3, 59.5, 7.05, 7.1, 0, .9, "#8d9094"), slab(59.5, 98.4, -.05, 0, 0, .9, "#8d9094"), slab(-.1, .0, 21, 45, 5.9, 6.3, "#8d9296")]
    b += [slab(30, 78, 27, 33, 8.5, 10.7, "#d8dadc"), slab(60, 74, 40, 49, 8.5, 14.5, "#d5d8da"), slab(66, 67.4, 44, 45.4, 14.5, 18.5, "#b9bcbf", shape="column"), slab(70, 71.2, 43, 44.2, 14.5, 17.5, "#b9bcbf", shape="column"), slab(15, 21, 33, 34, 8.5, 9.6, "#3a62b0")]
    ty("299640548", "Jasna hala za biurami, ul. Tytoniowa", "a great pale hall of the cigarette works behind the offices: ribbed sheet over a long strip of factory windows, a grey foot, a raised spine and a taller box with silver flues on the roof. Only its street side was seen, between the offices and the garages.",
       [23.0154265, 53.8542901], 118.7, 49.4, colors(fog, "#8a8d90", "#5a6266", "#8d9094"), 8.4, [flat([.3, 118.4, 21.5, 49.1], "#8a8d90", 8.5), flat([9.5, 98.2, 7.4, 21.6], "#8a8d90", 8.5), flat([59.7, 98.2, .3, 7.6], "#8a8d90", 8.3)], b, party=False, low=[(-1, 9.3, 20, 50, 6.2)], outer=(), seen="part of the front between other buildings", over=.02)
    # what stands between them
    b = [slab(0, 22.4, -.05, .05, 7.75, 8.25, "#4f8f68"), slab(0, 22.4, -.03, 0, 5.4, 7.75, "#e4e6e4")] + windows([(1.7 + 2.7 * k, 1.5, 6.0, 7.3, 2) for k in range(8)], WHITE, -.03) + [slab(6.0, 8.2, 4, 6, 8.2, 9.4, "#c9ced3")]
    b += [q for s in (2.6, 5.6, 8.6) for q in window_on(side(22.4, 11.1), s, 1.5, 6.0, 7.3, WHITE)]
    ty("299640551", "Biały łącznik biur z zielonym gzymsem, ul. Tytoniowa 14", "the upper floor of a link between the offices and the low hall: white render, a row of windows and a green line under the flat roof; only what shows above the hall before it was seen.",
       [23.0145868, 53.8538366], 22.4, 11.1, colors("#dfe2e0", "#77797b", WHITE, "#8d9094"), 8.2, [flat([.2, 22.2, .2, 10.9], "#77797b", 8.22)], b, party=False, outer=(), seen="the upper floor above the hall before it", over=.02)
    b = ribbed(((0, 0), (47.6, 0)), 0, 47.6, .8, 20.6, "#ccd0d3", 1.2, .03) + ribbed(left(21.2), .3, 20.9, .8, 20.6, "#ccd0d3", 1.2, .03) + ribbed(side(47.6, 21.2), .3, 20.9, .8, 20.6, "#ccd0d3", 1.2, .03) + [slab(-.1, 47.7, -.12, 21.3, 20.6, 21.0, "#c0c4c7"), slab(0, 47.6, -.05, 0, 0, .8, "#8d9094")]
    b += [slab(t, t + 1.6, d, d + 1.6, 20.9, y, "#b5babd", shape="column") for t, d, y in ((7.0, 6.0, 25.5), (12.5, 7.0, 23.4), (24.0, 5.0, 25.8))] + [slab(33, 36, 12, 15, 20.9, 22.6, "#c0c4c7"), slab(25.4, 27.2, 4.4, 6.2, 24.6, 25.0, "#9aa0a5", shape="column")]
    ty("299640547", "Biała wieża produkcyjna z kominami, ul. Tytoniowa", "the tallest box of the cigarette works, twenty-one metres of white ribbed sheet without a window, with three silver flues and a ladder of plant on its roof. The sign is left out; the parts below the roofs before it are guessed.",
       [23.0150516, 53.8537702], 47.6, 21.2, colors("#e2e4e5", "#8a8d90", WHITE, "#8d9094"), 20.9, [flat([.2, 47.4, .2, 21.0], "#8a8d90", 20.92)], b, party=False, outer=(), seen="the upper part over the offices", over=.02)
    b = ribbed(((0, 0), (46.7, 0)), 0, 46.7, 1.0, 9.9, seam, 1.2, .03) + [slab(0, 46.7, -.08, 0, 9.9, 10.3, "#8d9296"), slab(0, 46.7, -.05, 0, 0, 1.0, "#8d9094")] + [slab(8, 20, 9, 16, 10.2, 13.6, "#c9ced3"), slab(29, 35, 3, 13, 10.2, 14.0, "#9fb4c4"), slab(33, 34, -.6, 20, 11.4, 12.0, "#9fb4c4")]
    ty("299640554", "Hala z rurami na dachu, ul. Tytoniowa", "a pale hall of the cigarette works with plant and blue-grey ducts on its roof, closed in between the tall white box and the new hall; its walls are guessed after the hall beside it.",
       [23.0147704, 53.8533804], 46.7, 21.2, colors(fog, "#8a8d90", "#5a6266", "#8d9094"), 10.2, [flat([.2, 46.5, .2, 15.5], "#8a8d90", 10.22), flat([.2, 28.8, 15.4, 21.0], "#8a8d90", 10.22)], b, party=False, outer=(), seen="its roof line from the street", over=.02)
    # the new hall that has taken the place of the mapped one
    b = saddle(-25, 36.0, -3.0, 18.0, 46.0, 10.35, 11.75, 10.3, 0, fog, "#eceeee", .15, (.1, .1)) + ribbed(((-25, -3), (36, -3)), 0, 61, 1.0, 10.0, seam, 1.5, .03) + [slab(-25, 36, -3.06, -3, 0, 1.0, "#8d9094")]
    b += [body([(-25.04, 0), (-24.99, 0), (-24.99, 10.3), (-25.04, 10.3)], -3, 46, "#8a9096")] + ribbed(((-25.04, 46), (-25.04, -3)), .5, 48.5, .4, 10.0, "#7d8389", 1.5, .03) + [on(((-25.04, 46), (-25.04, -3)), s, s + 4, .1, 4.4, "#c9ced3", out=.06) for s in (8.0, 18.0, 28.0, 38.0)]
    ty("299640555", "Nowa hala z białym dachem, ul. Tytoniowa", "the newest hall of the cigarette works, far bigger than the low grey building that the map still draws there: pale ribbed walls under a white roof of two very flat slopes, the end towards the car park in darker grey. Its size is taken from the surface model and the orthophoto; the gates are guessed.",
       [23.0140387, 53.8531261], 36.0, 32.3, colors(fog, "#eceeee", WHITE, "#8d9094"), 9.8, [flat([.2, 35.8, .2, 16.3], "#eceeee", 9.82)], b, party=False, outer=(), seen="the roof and the end wall from a distance", over=.02)
    # the great hall behind 14b
    b = ribbed(((0, 0), (198.2, 0)), 113.5, 194.5, 1.2, 10.4, "#9ba6b1", 1.5, .03) + [slab(113.4, 194.6, -.04, 0, 0, 1.2, "#8a8f96"), slab(113.3, 194.7, -.12, 0, 10.2, 10.75, "#3f5f9a"), slab(113.4, 194.6, -.045, 0, 6.9, 7.1, "#8f9ba8"), *(slab(118 + 14 * k, 122 + 14 * k, -.07, 0, .1, 4.2, "#c9ced3") for k in range(6)), *(slab(118 + 14 * k, 122 + 14 * k, -.09, -.07, .6 + .6 * j, .64 + .6 * j, "#a5abb2") for k in range(6) for j in range(6))]
    b += ribbed(left(127.8), 41.5, 69.3, 1.2, 8.6, "#9ba6b1", 1.5, .03) + ribbed(side(194.6, 44.9), .3, 44.6, 1.2, 10.4, "#9ba6b1", 1.5, .03) + [slab(120, 190, 14, 16, 10.7, 11.5, "#c9ced3"), slab(130, 165, 88, 92, 10.7, 17.3, "#c9ced3"), slab(128, 142, 48, 60, 10.7, 14.0, "#b9bfc6")] + [slab(125 + 12 * k, 126.6 + 12 * k, 30, 31.6, 11.0, 11.6, "#e6e8ea") for k in range(6)]
    old("299640536", "Wielka hala papierosów, ul. Tytoniowa", "the biggest building of the cigarette works: a windowless box of grey-blue ribbed sheet with a blue line along its top, seen across a meadow behind the block 14b; the gates and what stands on the roof are guessed from the surface model.",
        [23.0139619, 53.8531094], 198.2, 127.8, colors("#a9b3bd", "#8a8d90", WHITE, "#8a8f96"), 10.7, [flat([113.6, 194.4, .3, 60], "#8a8d90", 10.8), flat([.3, 192.5, 58.6, 86.2], "#8a8d90", 9.3), flat([95, 192.4, 86, 127.5], "#8a8d90", 9.5)], b, party=False, low=[(-1, 113.2, 36, 87, 9.2), (90, 198.5, 87, 128, 9.4)], outer=(), seen="part of the street side", over=.02)


DATES.update({
    "439564865": (1985, 2005, "long shed of blocks in a farmyard"),
    "439564908": (1972, 1984, "cube house of the seventies with a porch across its front"),
    "439564779": (1975, 1988, "three-storey cube, clad again later"),
    "440050236": (1980, 2000, "low building at the back of a yard"),
    "440049602": (1980, 1992, "three-storey house under one flat gable"),
    "440049896": (1975, 1995, "workshop in bare cement"),
    "440050233": (2002, 2012, "house with a shop under a tall hipped roof"),
    "440050079": (1985, 2005, "two joined halls"),
    "440050149": (1970, 1985, "offices of the boatyard"),
    "440050021": (1970, 1985, "halls of the boatyard"),
    "440050133": (1970, 1985, "hall of the boatyard"),
    "440050027": (1970, 1985, "wing of the boatyard"),
    "440049703": (1970, 1990, "row of workshops and garages"),
    "440050237": (1975, 1990, "two-storey offices of a depot"),
    "440049850": (1985, 2010, "workshop in ribbed sheet"),
    "440049968": (1998, 2010, "offices of a haulage firm"),
    "1192609987": (1998, 2010, "vehicle inspection hall"),
})


def slowackiego_north(street):
    """The houses that were left between those of earlier rounds: August 2024, nos. 26 and 27 June 2019."""
    sl, june = street("ulica Juliusza Słowackiego", "2024-08"), street("ulica Juliusza Słowackiego", "2019-06")
    # the shed in the farmyard
    white, bare, blue, rust = "#eeefec", "#d9d8d0", "#2f62b5", "#7a4034"
    b = [body([(0, 3.9), (8.0, 3.9), (8.0, 5.5), (0, 4.5)], 0, 26.5, bare), pitch(-.45, 4.46, 8.3, 5.56, -.25, 27, "#4a5258", .12), pitch(-.45, 4.34, 8.3, 5.44, -.3, -.25, rust, .24), slab(0, 8.0, -.02, 0, .05, 3.9, white), face(((0, 0), (8, 0)), [(0, 3.9), (8.0, 3.9), (8.0, 5.45), (0, 4.45)], white, out=.02), slab(-.08, .1, -.1, .02, 0, 4.4, rust)]
    b += windows([(4.6, 1.0, .7, 1.4, 1)], "#5a5a50", -.02) + joints(((0, 0), (8, 0)), .1, 8, [.5 * k for k in range(1, 8)], "#dfe0dc", .03, .02)
    L = left(34.9)
    b += joints(L, 8.4, 34.8, [.45 + .5 * k for k in range(8)], "#b5b3a8", .02, .04) + [on(L, 8.4 + 1.1 * k + .5 * (j % 2), 8.44 + 1.1 * k + .5 * (j % 2), .48 + .5 * j, .95 + .5 * j, "#b5b3a8", out=.02) for j in range(7) for k in range(23)]
    b += [on(L, 23.2, 26.2, .05, 3.6, blue, out=.08), *ribbed(L, 23.2, 26.2, .05, 3.6, "#2a559c", .4, .1)] + [q for s, c in ((19.6, blue), (16.0, blue), (12.4, "#6d6358"), (9.6, "#6d6358")) for q in (on(L, s, s + 1.9, .1, 1.5, c, out=.05), on(L, s, s + 1.9, 1.5, 2.3, "#77706a", out=.05), on(L, s + .3, s + 1.0, 2.7, 3.5, blue if s > 12 else "#8a8a80", out=.05))]
    b += [on(((-2.4, 20), (-2.4, 8)), 1.0 + .5 * k, 1.5 + .5 * k, .5, 1.3, "#6d4034", out=.06) for k in range(14)] + [slab(-3.6, -2.3, 12.0, 19.0, .6, .8, "#6d4034"), slab(-3.9, -2.5, 9.0, 11.6, .5, 1.3, "#b5432e"), slab(-3.7, -2.7, 9.6, 10.8, 1.3, 2.3, "#4d575c"), *(slab(-3.95 + 1.35 * i, -3.75 + 1.35 * i, d, d + 1.2, 0, 1.2, "#26262a") for i in (0, 1) for d in (8.8, 10.8))]
    b += leaves(8.2, 12.0, .3, 3.4, .6, ("#5a7a38", "#6d8c44", "#4d6d30")) + clump(10.4, 1.0, 3.2, 3.6, "#5a7a38", "#6d8c44") + clump(10.6, 5.0, 3.0, 3.8, "#6d8c44", "#5a7a38")
    sl("439564865", "Obora z bloczków z niebieskimi wrotami, ul. Juliusza Słowackiego 2", "a long shed of pale building blocks behind a yard, its end whitewashed: one slope of dark sheet with brown edges, a tall blue gate of ribbed sheet, small blue and grey half-doors in a row, an old red tractor and a rusty trailer before them.",
       [22.9724323, 53.8365367], 8.0, 34.9, colors(bare, "#4a5258", WHITE, "#c9c7bd"), 3.9, [flat([.2, 7.8, .2, 26.3], "#4a5258", 3.92)], b, party=False, low=[(-1, 9, 26.5, 36, 3.1)], outer=(), seen="the end and the left side over the fence", over=.02)
    # 7
    sand, salmon, umber, plum = "#d3c6a8", "#d9a585", "#a56f50", "#6d3a34"
    b = hipblocks(0, 11.1, 3.0, 13.6, 7.75, 10.7, "#7a4438", over=.55) + [slab(0, 11.1, 2.97, 3.0, 4.0, 7.7, salmon)]
    for t in (2.9, 8.2):
        b += [face(((0, 2.97), (30, 2.97)), [(t - 2.1, 4.0), (t + 2.1, 4.0), (t + 2.1, 6.4), (t + 1.6, 6.95), (t - 1.6, 6.95), (t - 2.1, 6.4)], "#f0eee8", out=.03)] + windows([(t, 2.4, 4.4, 6.5, 3)], plum, 2.94)
    b += windows([(t, .75, 7.0, 7.5, 1) for t in (1.6, 4.1, 6.8, 9.3)], plum, 2.97) + [slab(-.2, 11.3, -.35, 3.0, 3.72, 3.95, umber)] + fins(-.1, 11.2, -.27, 3.95, 1.0, "iron", "#b5746a", ends=2.9) + [slab(-.1 + .56 * k, .18 + .56 * k, -.29, -.25, 4.3, 4.6, "#b5746a") for k in range(20)] + dish(5.0, -2.3, 5.1, .4, None, "#4a4a4c") + dish(10.4, -2.3, 5.1, .4, None, "#4a4a4c")
    b += [slab(0, 11.1, 2.96, 3.0, 1.1, 3.72, "#ead9a0"), slab(0, 11.1, .02, 3.0, 0, 1.1, "#9a8c78"), *(slab(t, t + .55, 0, .5, 1.1, 3.72, salmon) for t in (.0, 5.2, 10.55)), slab(-.02, .14, 0, 3.0, 0, 3.72, sand), slab(5.4, 5.55, .5, 2.96, 1.1, 3.72, "#ead9a0"), slab(10.96, 11.12, .3, 3.0, 1.1, 3.72, "#ead9a0")]
    b += [q for a, z in ((.6, 5.2), (5.8, 8.2)) for q in (*fins(a, z, .12, 1.1, .85, "pales", "#a5392c"), *pots(a + .3, z - .3, -.02, 1.95, 7, "#c8283c", "#5a8a3c"))] + windows([(3.0, 1.2, 1.9, 3.3, 2), (7.0, 1.2, 1.9, 3.3, 2)], plum, 2.96) + [slab(9.0, 9.9, 2.92, 2.96, 1.1, 3.2, "#5a3a30")] + steps(8.4, 10.4, -2.2, .1, 1.1, 5, "#8d8a82", "#b5746a") + windows([(3.0, .9, .3, .8, 1)], "#5a4a40", .02)
    L = left(14.9)
    b += [on(((-.02, 3.0), (-.02, 0)), .15, 2.85, .9, 3.6, umber, out=.02), face(((-.02, 3.0), (-.02, 0)), [(.5, 1.4), (2.5, 1.4), (2.5, 2.9), (2.1, 3.3), (.9, 3.3), (.5, 2.9)], "#d9cdb0", out=.04), on(L, 1.4, 11.9, .3, 1.0, umber, out=.02), on(L, 1.4, 11.9, 6.9, 7.6, umber, out=.02), on(L, 1.4, 2.0, 1.0, 6.9, umber, out=.02), on(L, 11.2, 11.9, 1.0, 6.9, umber, out=.02)] + window_on(L, 4.4, .7, 4.6, 6.0, WHITE, across=1) + window_on(L, 4.4, .7, 1.7, 3.1, WHITE, across=1)
    b += [q for s, y in ((4.0, 1.7), (8.0, 1.7), (4.0, 4.6), (8.0, 4.6)) for q in window_on(side(11.1, 14.9), s + 3, 1.1, y, y + 1.4, WHITE)] + [slab(5.0, 5.9, 7.5, 8.4, 10.2, 11.7, "#a56a50", pattern="brick")] + dish(1.0, .3, 6.9, .4, L, "#8a6a58")
    b += clump(-.2, -1.6, 1.8, 1.5, "#8a9a3c", "#c9b43a") + clump(4.8, -1.2, 1.8, 2.0, "#a5a03c", "#b5a848") + cypress(6.4, -5.4, 1.9, 6.4, ("#4d7a34", "#5a863c", "#466d2e")) + spruce(11.4, -7.6, 4.2, 7.6, "#6f8a80")
    b += lane((-7.0, -1.3), (-1.4, -5.0), "iron", "#b5604e", "#e0ddd2", None, 1.5, 3.4, wide=.3) + net((3.2, -8.1), (14.0, -15.3), "#a5452f", high=1.3) + lane((.8, -6.5), (3.0, -8.0), "pales", "#c9c7bd", "#e0ddd2", None, 1.2, 2.3, wide=.2) + [q for k in range(6) for q in clump(5.0 + 1.6 * k, -8.2 - 1.06 * k, 1.3, 1.0 + .2 * (k % 2), "#5a7a38", "#6d8c44")]
    sl("439564908", "Dom z łososiowymi obramieniami i czerwoną balustradą, ul. Juliusza Słowackiego 7", "a two-storey house of the seventies in sand and salmon render: white fields with cut corners round the balcony windows, four little attic windows, a balcony with rusty pink wrought iron across the whole front, and under it two sheltered bays with a red wooden balustrade full of geraniums; a brown frame painted round its side wall.",
       [22.9728476, 53.8356465], 11.1, 14.9, colors(sand, "#7a4438", plum, "#9a8c78"), 7.7, [flat([.2, 10.9, 3.2, 13.3], "#7a4438", 7.72)], b, party=False, low=[(-1, 12, -1, 3.0, .05), (2.6, 8.4, 13.42, 16, .05)], outer=(), seen="the front and the left side", over=.02)
    # Groszkowa 3b
    ash, band, dark = "#b9bcc2", "#989ca5", "#33353a"
    b = [slab(0, 9.0, -.03, 0, 0, 2.05, "#8d929b"), slab(0, 9.0, -.015, 0, 5.3, 7.7, band), slab(0, 9.0, -.015, 0, 2.6, 4.9, band)] + windows([(2.6, 1.0, 8.2, 8.9, 1), (6.9, 1.1, 8.2, 8.9, 1), (6.9, 1.2, 5.75, 7.4, 2), (6.9, 1.2, 2.95, 4.5, 2)], WHITE) + [q for y in (5.35, 2.55) for q in (slab(1.5, 3.4, -.05, 0, y, y + 2.2, WHITE), *(slab(1.6 + .87 * k, 2.4 + .87 * k, -.065, -.05, y + .1, y + 2.1, "#6d7a84") for k in range(2)))]
    b += deck(.6, 7.9, 5.3, -1.2, 0, "iron", dark, "#d5d6d8") + [slab(.4, 7.9, -1.4, 0, 2.3, 2.5, "#d5d6d8"), slab(.45, 7.85, -1.37, -1.32, 2.6, 3.45, "#33343a"), slab(.42, .48, -1.35, -.05, 2.6, 3.45, "#33343a")] + flight(9.4, 7.7, .1, 2.35, -1.3, -.3, "#8d8f94", 9, dark)
    b += hipped(0, 9.0, 0, 9.6, 9.42, 10.2, "#5a5254", over=.4) + [slab(-.35, 9.35, -.35, 9.95, 9.25, 9.36, "#4a4648"), slab(-.05, .07, -.12, .0, .1, 9.2, "#5a4038"), slab(2.0, 2.7, 6.0, 6.7, 9.5, 10.6, "#8a5040", pattern="brick")]
    L = left(9.6)
    b += [on(L, 0, 9.6, 0, 2.05, "#8d929b", out=.03), *(on(L, 2.6, 6.3, y, y + 1.55, band, out=.02) for y in (2.95, 5.8)), *joints(L, 2.6, 6.3, (3.3, 3.7, 4.1, 6.15, 6.55, 6.95), "#c9ccd2", .04, .03)] + [q for s, w, y, z in ((1.7, 1.5, 5.85, 7.3), (1.7, 1.5, 3.0, 4.4), (7.4, 1.8, 5.75, 7.4), (7.4, 1.8, 2.9, 4.5), (2.0, 1.0, .9, 1.7), (7.4, 1.3, .6, 1.7)) for q in window_on(L, s, w, y, y + z - y, WHITE)]
    b += lane((-9.0, -2.4), (-1.2, -5.8), "iron", "#b5453a", None, ("#a59a90", .15), 1.35, 2.9) + lane((-1.1, -5.8), (.0, -6.3), "iron", "#b5453a", "#b5453a", None, 1.4, 1.3, wide=.12) + lane((.2, -6.4), (14.0, -12.4), "iron", "#8a3a30", None, ("#a59a90", .15), 1.3, 3.0) + lane((-9.0, -2.4), (-9.4, 9.0), "iron", "#b5453a", None, None, 1.35, 3.0)
    b += [q for k in range(6) for q in cypress(-8.2 + .8 * k, -1.9 - .35 * k, .8, 1.7 + .2 * (k % 3), ("#4a6a34", "#557838", "#405e2c"))] + [q for k in range(6) for q in cypress(-1.6 - .1 * k, 1.0 + 1.0 * k, .8, 1.5, ("#4a6a34", "#557838", "#405e2c"))] + spruce(-8.0, 5.0, 5.6, 11.4, "#4d6a4e") + cypress(3.8, -5.4, 2.4, 4.4, ("#5a7a46", "#6d8c54", "#4d6d3c")) + spruce(9.8, -6.6, 5.0, 9.6, "#5f7a70") + [slab(-5.2, -3.0, 3.6, 5.0, .4, 1.5, "#a5a9a8")]
    sl("439564779", "Szary trzypiętrowy kostkowiec na rogu, ul. Groszkowa 3b", "a tall cube on the corner of the path, clad again in pale grey with darker fields drawn in fine level lines between its windows, white frames, two balconies one above the other, the lower closed with black boards and reached by an outer stair; red iron with looped tops, clipped thujas and big spruces.",
       [22.9725810, 53.8353814], 9.0, 9.6, colors(ash, "#5a5254", WHITE, "#8d929b", chimney="#8a5040"), 9.3, [flat([.2, 8.8, .2, 9.4], "#5a5254", 9.32)], b, party=False, outer=(), rear=[(2.4, 1.2, 5.8, 1.5), (6.4, 1.2, 5.8, 1.5), (2.4, 1.2, 3.0, 1.5), (6.4, 1.2, 3.0, 1.5)], seen="the front and the left side", over=.02)
    # the low building at the back of no. 26
    snow, cap = "#eceae2", "#6d4a3a"
    A, B = ((15.2, 12.3), (37.0, 0)), ((37.0, 0), (40.2, 5.2))
    b = [q for s, w in ((8.0, 1.2), (12.4, 1.2), (17.4, 1.2)) for q in window_on(A, s, w, 2.3, 3.7, "#5a4034")] + [on(A, 20.4, 21.5, .1, 2.6, "#6d4a3a", out=.05), on(A, 0, 25.0, 5.0, 5.35, cap, out=.25), on(B, 0, 6.1, 5.0, 5.35, cap, out=.25), on(B, .4, 1.6, .1, 2.4, "#6d4a3a", out=.05), *window_on(B, 3.6, 1.6, 2.0, 3.2, "#5a4034"), on(A, 0, 25, 0, .5, "#b5a995", out=.03), on(B, 0, 6.1, 0, .5, "#b5a995", out=.03)]
    b += [q for t, d, c in ((30.0, -3.6, "#6f8a82"), (32.6, -5.0, "#6f8a82"), (35.0, -6.2, "#6f8a82"), (27.4, -2.4, "#4d6a4a")) for q in spruce(t, d, 2.0, 3.4, c)]
    b += [dict(shape="tent", rect_m=[0, 15.4, 0, 17.6], from_m=3.2, to_m=6.4, plan_m=[[15.4, 12.8], [7.7, 17.6], [0, 4.6], [7.8, 0]], ridge_m=[[3.95, 2.3], [11.5, 15.2]], color=snow, top=cap),       # by the measured heights: a low barn under a gable along the plot
          dict(shape="tent", rect_m=[15.2, 40.2, 0, 17.6], from_m=5.35, to_m=6.4, plan_m=[[15.2, 12.3], [37.0, 0], [40.2, 5.2], [18.2, 17.6]], ridge_m=[[18.2, 17.6], [40.2, 5.2]], color=cap, top=cap)]   # and one slope rising away from the street
    june("440050236", "Biały budynek gospodarczy w głębi podwórza, ul. Juliusza Słowackiego 26", "a low white building far back between two houses, its walls at a slant to the street, under a flat roof with a deep brown edge: small brown windows, a plank door, young silver spruces before it. Only its corner towards the street was seen.",
         [22.9731366, 53.8332276], 40.2, 17.6, colors(snow, cap, "#5a4034", "#b5a995"), 5.3, [], b, party=False, low=[(-1, 15.3, -1, 18.6, 3.2)], outer=(), seen="the corner towards the street from no. 26", over=.05)
    # 27
    drab, clay, deepc, brickc = "#b5a997", "#8a5444", "#6d4a3a", "#b5534a"
    b = [body([(0, 7.0), (10.4, 7.0), (10.4, 8.4), (5.2, 9.8), (0, 8.2)], .05, 10.2, drab), pitch(-.35, 8.12, 5.2, 9.85, -.2, 10.5, "#6d4438", .12), pitch(5.2, 9.85, 10.4, 8.36, -.2, 10.5, "#6d4438", .12), pitch(-.35, 8.0, 5.2, 9.73, -.26, -.2, "#4a3a34", .24), pitch(5.2, 9.73, 10.4, 8.24, -.26, -.2, "#4a3a34", .24)]
    b += [slab(5.0, 5.55, -.1, 1.0, 1.2, 11.0, clay), slab(5.0, 10.0, -.03, 0.1, 6.65, 6.95, clay), slab(5.0, 10.0, -.03, .1, 3.85, 4.15, clay), slab(5.0, 10.0, -.03, .1, 1.3, 1.6, clay), slab(9.7, 10.0, -.04, .1, 1.3, 8.3, clay), slab(5.55, 9.7, -.02, .1, 0, 1.3, "#8a8378")] + windows([(7.0, 1.1, 7.6, 8.7, 2), (7.5, 2.0, 4.9, 6.35, 2), (7.6, 2.1, 2.1, 3.6, 2), (7.0, .9, .45, 1.05, 2), (8.3, .9, .45, 1.05, 2)], WHITE) + [slab(6.55, 7.45, -.08, -.07, 7.65 + .2 * k, 7.7 + .2 * k, "#8fa0b0") for k in range(5)]
    b += [slab(0, 5.0, 1.05, 1.1, 1.3, 4.1, "#a08c80"), slab(0, 5.0, 1.04, 1.1, 6.65, 6.95, clay), slab(0, .25, 1.03, 1.1, 1.3, 8.1, clay), slab(0, 5.0, 1.05, 1.1, 0, 1.2, "#8a8378"), slab(3.6, 4.6, 1.01, 1.05, 4.3, 6.4, WHITE), slab(3.75, 4.45, .99, 1.01, 4.4, 6.3, "#4d6a94"), slab(2.6, 5.0, .4, 1.1, 6.6, 6.75, deepc), slab(3.5, 4.7, 1.01, 1.05, 1.3, 3.5, "#26262a"), slab(3.95, 4.3, .99, 1.01, 2.5, 3.2, "#c9a04a")] + windows([(3.6, .8, .35, .9, 2)], WHITE, 1.05)
    b += deck(.0, 5.0, 4.2, -.1, 1.1, "iron", "#5a3a34", drab, 1.0) + [slab(0, 5.0, -.12, 1.1, 1.1, 1.3, "#8a7a70")] + fins(3.0, 5.0, -.05, 1.3, .95, "iron", "#5a3a34") + flight(.0, 3.0, .1, 1.25, -.1, 1.0, "#8a7a70", 6, "#5a3a34")
    L, R = left(12.0), side(10.4, 12.0)
    b += [on(L, 1.7, 11, y, y + .3, clay, out=.02) for y in (3.85, 6.65)] + [q for s, w, y in ((4.0, 1.3, 2.1), (7.6, .8, 2.1), (4.0, 1.3, 4.9), (7.6, .8, 4.9)) for q in window_on(L, s, w, y, y + 1.4, WHITE)] + [q for s, y in ((9.0, 2.1), (9.0, 4.9)) for q in window_on(R, s, 1.4, y, y + 1.4, WHITE)] + [on(R, 0, 7.3, y, y + .3, clay, out=.02) for y in (3.85, 6.65)]
    b += lane((-7.0, -5.0), (12.6, -5.0), "iron", brickc, None, ("#7a5a50", .2), 1.4, 2.9) + [q for k in range(15) for q in cypress(.2 + .85 * k, -4.2, .65, 1.05 + .15 * (k * 5 % 4), ("#4a7038", "#557a40", "#405f30"))] + [q for k in range(7) for q in cypress(-1.4 - 1.0 * k, -3.6 - .1 * k, 1.1, 4.2 + .4 * (k % 3), ("#3f5c30", "#4a6a38", "#35522a"))] + [q for k in range(5) for q in cypress(12.4 + .5 * k, 3.0 + 1.4 * k, 1.0, 2.8, ("#3f5c30", "#4a6a38", "#35522a"))]
    june("440049602", "Trzypiętrowy dom w brązowych listwach, ul. Juliusza Słowackiego 27", "a tall house under one flat gable, drab rough render divided by brick-brown bands at every floor and a brown pier that ends in the chimney: the left half drawn back behind an iron balcony and a stair up to a dark door with a round-headed pane, wide white windows in the right half; a red iron fence with a row of small thujas.",
         [22.9740374, 53.8324326], 10.4, 12.0, colors(drab, "#6d4438", WHITE, "#8a8378", chimney=clay), 7.0, [flat([.2, 9.8, 1.3, 10.1], "#6d4438", 7.02)], b, party=False, low=[(-1, 5.0, -1, 1.09, .05), (4.0, 11, 10.3, 13, 6.4), (10.02, 11, 7.4, 10.3, 6.4)], outer=(), seen="the front and the edges of both sides", over=.02)
    # 41
    cement, damp, zinc = "#a5a29a", "#7d7b72", "#8a4a34"
    b = [body([(0, 2.6), (9.5, 2.6), (9.5, 4.1), (0, 4.1)], .12, 11.8, cement), slab(0, 9.5, .1, .12, 2.75, 4.1, "#949188"), *(slab(t, t + w, .08, .1, 3.3 + .1 * (k % 3), 4.08, damp) for k, (t, w) in enumerate(((.3, 1.6), (2.4, 1.1), (4.2, 1.8), (6.4, .9), (7.6, 1.7)))), slab(-.05, 9.55, .05, .3, 4.1, 4.16, zinc), slab(-.2, 9.7, -.1, .12, 2.65, 2.78, "#b5b2a8"), slab(0, 9.5, -.02, 0, 0, .35, damp)]
    b += windows([(2.6, 1.5, 1.0, 2.35, 1)], WHITE) + [slab(1.95, 3.25, -.06, -.05, 1.05, 2.3, "#8d99a5")] + windows([(6.1, 1.0, 1.5, 2.3, 1), (8.7, .9, 1.5, 2.3, 1)], "#5a5a54") + [slab(5.7, 6.5, -.06, -.05, 1.55, 2.25, "#2f6d54"), slab(4.8, 5.2, -.25, 0, 1.0, 1.4, "#c9c9c4")]
    R = side(9.5, 11.8)
    b += [on(R, 1.0, 2.3, .1, 2.2, "#5a564e", out=.05), *window_on(R, 4.0, 1.2, 1.1, 2.2, "#77756c"), *window_on(R, 7.4, 1.2, 1.1, 2.2, "#77756c")] + net((-1.6, -4.4), (10.4, -4.4), "#6d4a38", high=1.4) + [slab(5.0, 9.0, -4.3, -4.25, .3, 1.3, "#3a3a3e")] + lane((11.6, -4.4), (17.6, -4.4), "iron", "#7a4a34", "#a5a29a", ("#8a4a34", .5), 1.5, 5.6, wide=.6)
    b += tree(10.6, -3.6, 2.6, .3, 4.6, ("#5a7a3c", "#6d8c48", "#4d6d34")) + clump(3.0, -5.2, 3.6, .9, "#7a8c4a", "#8a9a50") + clump(-2.6, -2.0, 4.0, 3.6, "#4d6d34", "#5f8040") + clump(6.4, -5.2, 2.2, 1.3, "#6d8c48", "#7a9a50")
    sl("440049896", "Warsztat z gołego cementu, ul. Juliusza Słowackiego 41", "a low workshop of bare cement, stained by the rain, its parapet drawn back above a thin ledge: one white window and two dark ones, a rusty fence and gate, young maples that have grown up at the corner. The banner on the fence is left blank.",
       [22.9724195, 53.8305093], 9.5, 11.8, colors(cement, "#77756c", WHITE, damp), 2.65, [flat([.2, 9.3, .3, 11.6], "#77756c", 4.0)], b, party=False, outer=(), seen="the front and the right side", over=.02)


def slowackiego_yards(street):
    """The works along the lower end, August 2024: the boatyard on one side, depots and garages on the other."""
    sl = street("ulica Juliusza Słowackiego", "2024-08")
    # the shop under the tall roof
    cream, tile, amber, bronze = "#e9d9a4", "#7a4a3c", "#c9702c", "#8a7a68"
    b = hipblocks(6.2, 24.9, 5.2, 34.0, 6.45, 13.2, tile, over=.9)
    FL, FR = ((10.4, 5.2), (15.7, 0)), ((15.7, 0), (20.6, 4.9))
    plan = [[10.4, 5.2], [15.7, .02], [20.6, 4.9], [20.6, 9.5], [10.4, 9.5]]
    b += [dict(shape="prism", rect_m=[10.4, 20.6, 0, 9.5], plan_m=plan, from_m=6.3, to_m=9.5, color=cream, top=cream)]
    top = [[9.7, 4.9], [15.7, -1.0], [21.3, 4.6], [21.3, 9.6], [9.7, 9.6]]
    b += [dict(shape="prism", rect_m=[9.7, 21.3, -1.0, 9.6], plan_m=top, from_m=9.45, to_m=9.65, color="#5a3a32", top=tile)]
    b += [dict(shape="prism", rect_m=[15.5 - 6 * f, 15.5 + 5.8 * f, 6.0 - 7 * f, 6.0 + 3.6 * f], plan_m=[[round(15.5 + (t - 15.5) * f, 3), round(6.0 + (d - 6.0) * f, 3)] for t, d in top], from_m=round(9.65 + .1 * k, 3), to_m=round(9.75 + .1 * k, 3), color=tile, top=tile) for k in range(30) for f in [1 - k / 31]]
    for F, long in ((FL, 7.4), (FR, 6.9)):
        for y, w in ((7.15, 3.4), (4.15, 3.6)):
            b += [on(F, 1.7, 1.7 + w, y, y + 2.15, amber, out=.05)] + [on(F, 1.8 + (w - .1) / 4 * k, 1.8 + (w - .1) / 4 * k + (w - .1) / 4 - .1, y + .1, y + 2.05, "#5a6d76", out=.07) for k in range(4)]
            b += [on(F, .6, long - .4, y - .2, y - .03, "#e0d5b5", out=1.15, near=.0), *(on(F, .6, long - .4, y + h, y + h + .06, bronze, out=1.12, near=1.06) for h in (.2, .42, .64, .92)), *(on(F, .6 + (long - 1.0) * k / 5 - .03, .6 + (long - 1.0) * k / 5 + .03, y, y + .95, bronze, out=1.14, near=1.06) for k in range(6)), *(on(F, .6, long - .4, y + .08, y + .8, "#6d5a4a", out=1.1, near=1.078) for _ in (0,) if y < 5)]
        b += [on(F, .3, long - .3, .4, 2.9, amber, out=.04)] + [on(F, .4 + (long - .8) / 6 * k, .4 + (long - .8) / 6 * (k + 1) - .1, .5 + 1.25 * j, 1.65 + 1.25 * j, "#4d6076", out=.06) for k in range(6) for j in range(2)]
    b += windows([(8.5, 1.7, 4.7, 6.0, 2)], amber, 5.2) + windows([(22.8, 1.6, 4.7, 6.0, 2)], amber, 4.99) + [slab(6.2, 10.4, 5.12, 5.2, 0, 3.0, "#8a6038"), slab(20.6, 24.9, 4.97, 5.1, 0, 3.0, "#8a6038"), *(slab(t, t + 1.15, 5.08 if t < 15 else 4.93, 5.12 if t < 15 else 4.97, .6, 2.8, "#4d6076") for t in (6.5, 7.8, 9.1, 21.0, 22.3, 23.6))]
    b += [on(((24.9, 5), (24.9, 42)), 0, 28.9, 3.0, 3.1, "#c9b98a", out=.05)] + [q for k in range(6) for y in (1.0, 4.2) for q in window_on(side(24.9, 42), 8 + 4.4 * k, 1.7, y + .5, y + 1.8, amber)] + tiled(9.3, 22.0, 6.2, 7.34, 7.4, 8.2, 2) + [slab(12.0, 12.8, 20, 21, 12.4, 14.6, "#6d5a50"), slab(18, 18.8, 27, 28, 11.6, 14.0, "#6d5a50")]
    L = ((6.2, 34.0), (6.2, 5.4))
    b += [q for k in range(5) for q in window_on(L, 4 + 5 * k, 1.7, 4.7, 6.0, amber)]
    b += tree(8.0, -4.0, 2.4, .5, 6.4, ("#6d8c3c", "#7f9c48", "#5f7f34")) + tree(11.0, -5.2, 1.6, .5, 5.4, ("#6d8c3c", "#7f9c48", "#5f7f34"))
    sl("440050233", "Kremowy dom z narożną wieżyczką i sklepem, ul. Juliusza Słowackiego 58", "a big cream house with a shop below, under a tall hipped roof of brown tiles: its middle comes forward as a corner set at a slant to the street and grows through the eave into a small tower with a tent roof of its own, balconies on every floor, orange frames everywhere; roof windows on both sides. The lettering is left out.",
       [22.9717498, 53.8303137], 24.9, 42.0, colors(cream, tile, amber, "#b5a078", chimney="#6d5a50"), 6.4, [flat([6.5, 24.6, 5.6, 33.6], tile, 6.42)], b, party=False, low=[(-1, 26, 34.0, 43, 6.0)], outer=(), seen="the front from both sides", over=.02)
    # the grey hall with the wavy top and the steel one beside it
    mist, gable, steel = "#8f939b", "#a5acb1", "#9aa3a8"
    wave = [(0, 4.75), (2.6, 4.85), (4.0, 5.6), (6.0, 6.2), (8.4, 6.4), (11.0, 6.25), (13.4, 5.6), (15.6, 5.05), (19.0, 5.0), (23.8, 5.1)]
    b = [body([(a, 4.2), (z, 4.2), (z, y1), (a, y0)], -.02, .3, mist) for (a, y0), (z, y1) in zip(wave, wave[1:])] + [pitch(a, y0, z, y1, -.06, .34, "#5a5c62", .06) for (a, y0), (z, y1) in zip(wave, wave[1:])]
    b += [pitch(0, 4.6, 7.5, 6.05, .3, 41.4, "#c9cdd2", .1), pitch(7.5, 6.05, 23.8, 4.25, .3, 41.4, "#c9cdd2", .1)] + windows([(3.0, 2.4, 1.6, 2.9, 3), (11.0, 2.0, 1.3, 2.1, 2), (14.8, 1.2, 1.1, 1.9, 1)], "#5a5c62") + [slab(16.6, 19.8, -.05, 0, .1, 2.6, "#77706a"), slab(20.4, 23.2, -.05, 0, .1, 2.8, "#5a4a48")]
    b += [body([(24.1, 0), (39.0, 0), (39.0, 4.9), (31.6, 6.3), (24.1, 4.9)], .9, 33.0, gable), pitch(23.9, 4.88, 31.6, 6.33, .3, 33.2, steel, .1), pitch(31.6, 6.33, 39.2, 4.88, .3, 33.2, steel, .1)] + [slab(24.9, 38.4, .82, .9, .05, 4.2, "#c5cacd"), *(slab(24.9 + 4.5 * k - .05, 24.9 + 4.5 * k + .05, .76, .82, .05, 4.2, "#6d5a50") for k in range(4)), *(slab(25.0 + .3 * k, 25.04 + .3 * k, .8, .82, .05, 4.15, "#a9b0b4") for k in range(45)), slab(24.1, 39.0, .8, .9, 4.2, 4.3, "#7d868b")] + ribbed(((0, .9), (40, .9)), 24.3, 38.8, 4.35, 4.85, "#8d969b", .3, .04)
    b += [slab(-1.0, 22.6, -4.2, -4.12, 0, 2.1, "#d5d8da"), *(slab(-1.0 + .3 * k, -.92 + .3 * k, -4.24, -4.2, 0, 2.1, "#b9bec2") for k in range(79))] + [slab(23.0 + .16 * k, 23.1 + .16 * k, -4.0, -3.95, .05, 1.35 + .12 * (k * 7 % 3), "#3f3a38") for k in range(98)] + [slab(23, 38.7, -3.95, -3.88, y, y + .08, "#33302e") for y in (.35, 1.05)]
    b += [q for t in (3.4, 5.6, 19.0, 22.6) for q in tree(t, -3.2, 2.2, .4, 5.0 + t % 1.3, ("#7a9a3c", "#8aa848", "#6d8a34"))] + clump(-2.6, -3.6, 4.0, 2.4, "#5a7a34", "#6d8c40") + [slab(27, 31, -2.0, -.6, .5, 1.5, "#e2e4e4"), slab(27, 31, -1.4, -1.3, 1.5, 1.7, "#b53a30")]
    sl("440050079", "Hala z falistą attyką i blaszany magazyn, ul. Juliusza Słowackiego 58", "two halls side by side: one of grey render whose parapet swells in a slow wave above the street, the other a low gable of ribbed steel with three broad sliding doors; pale sheet along the pavement, then a fence of weathered dark pales with young maples growing through.",
       [22.9715568, 53.8300841], 31.8, 41.5, colors(mist, "#c9cdd2", WHITE, "#77797f"), 4.25, [flat([.2, 23.6, .4, 33.3], "#b9bec4", 4.27)], b, party=False, low=[(23.85, 33, 33.4, 42, 4.6)], outer=(), seen="the front of both", over=.02)
    # the boatyard: offices
    shell, sky, cobalt, frost = "#b9babb", "#8fb5d5", "#3a6db0", "#c5c6c6"
    b = [slab(0, 13.6, 1.3, 1.45, 6.6, 6.75, "#6d6e70"), slab(13.6, 20.1, 0, 15.5, 6.6, 7.6, frost), slab(13.5, 20.2, -.06, 15.6, 7.6, 7.7, "#6d5a54")]
    ts = (5.5, 7.4, 9.1, 10.8, 12.6)
    b += windows([(t, .85, y, y + 1.35, 1) for t in ts for y in (4.55,)], cobalt, 1.5) + windows([(t, .85, 1.45, 2.8, 1) for t in ts[:4]], cobalt, 1.5) + windows([(2.8, .85, 4.55, 5.9, 1), (2.8, .85, 1.45, 2.8, 1)], cobalt, 1.5) + [slab(t - .95, t - .5, 1.45, 1.5, y, y + 1.35, sky) for t in ts for y in (4.55, 1.45)]
    b += [slab(11.7, 13.6, 1.44, 1.5, .1, 3.0, "#5f9ac9"), slab(12.1, 13.1, 1.4, 1.44, .1, 2.4, WHITE), slab(12.2, 13.0, 1.38, 1.4, .2, 2.3, "#3d5a6d"), slab(11.5, 13.6, .3, 1.5, 3.1, 3.3, sky), slab(11.7, 13.6, -.2, 1.5, 0, .1, "#a5a5a2")]
    R = side(20.1, 15.5)
    b += [q for y in (4.5, 1.4) for q in (*window_on(R, 4.6, 3.6, y, y + 1.4, WHITE, across=4), *window_on(R, 10.6, 3.6, y, y + 1.4, WHITE, across=4))] + [on(R, 0, 15.5, 0, 6.6, "#e2e3e3", out=.015)] + [on(left(15.5), 8.0, 8.08, 1.0, 7.0, "#5a5c5e", out=.25, near=.2), on(left(15.5), 8.4, 8.48, 1.0, 7.0, "#5a5c5e", out=.25, near=.2), *(on(left(15.5), 8.0, 8.48, 1.2 + .35 * k, 1.24 + .35 * k, "#5a5c5e", out=.25, near=.2) for k in range(17))]
    b += [slab(t - .05, t + .05, -3.0, -2.9, 0, 9.6 - .8 * k, "#b5c5d5") for k, t in enumerate((-2.0, -.2, 1.6))] + [slab(-1.95, -.75, -2.97, -2.95, 8.6, 9.2, "#f0f0ee"), slab(-1.95, -.75, -2.97, -2.95, 8.0, 8.6, "#c9283a"), slab(-.15, .75, -2.97, -2.95, 7.4, 8.4, "#33508a"), slab(1.65, 2.7, -2.97, -2.95, 6.8, 7.7, "#dfe3e4")]
    b += [q for t, w, y in ((-3.4, 2.0, 5.6), (-1.0, 1.8, 5.4), (1.4, 1.8, 5.0), (4.0, 1.5, 6.2)) for q in cypress(t, -.6, w, y, ("#4a6d34", "#5a7a3c", "#8a8c3c"))] + clump(-1.6, -1.8, 3.6, 3.0, "#6d8c44", "#8a9a48") + clump(1.8, -1.6, 2.6, 2.6, "#5f8040", "#7a9048") + net((-12, -3.4), (-3.0, -3.4), cobalt, high=1.6) + lane((20.6, 1.0), (25.6, 1.0), "iron", cobalt, None, None, 1.4, 2.5)
    sl("440050149", "Biuro stoczni jachtowej z niebieskimi oknami, ul. Juliusza Słowackiego 43", "the offices of the boatyard: a flat two-storey wing in pale grey rough render, small windows in blue frames with sky-blue fields between them, a blue porch in the corner of a taller blind block; three flagpoles before a thicket of thujas. The lettering on the block is left out.",
       [22.9717789, 53.8296702], 20.1, 15.5, colors(shell, "#6d6e70", WHITE, "#a5a5a2"), 6.6, [flat([.2, 13.5, 1.7, 10.4], "#6d6e70", 6.65)], b, party=False, outer=(), rear=[(2.4 + 2.4 * k, 1.0, y, 1.35) for k in range(5) for y in (1.45, 4.55)], seen="the front and both ends", over=.02)
    # the boatyard: the two halls
    def blue_glass(spec, d=0.0):
        """Factory windows of eight panes in blue reveals."""
        return [slab(s[0] - s[1] / 2 - .12, s[0] + s[1] / 2 + .12, d - .03, d, s[2] - .12, s[3] + .08, "#4f86c4") for s in spec] + bars(spec, "#e6e8e8", d - .03, 2)
    grit, rim = "#c0c0be", "#77787a"
    b = [body([(0, 5.3), (26.2, 5.3), (26.2, 5.6), (13.0, 6.3), (0, 5.6)], 0, 85, grit)] + [pitch(-.1, 5.58, 13.0, 6.32, -.15, 85.1, "#6d6e70", .1), pitch(13.0, 6.32, 26.3, 5.58, -.15, 85.1, "#6d6e70", .1)] + blue_glass([(9.6, 4.0, 1.7, 3.6, 4), (15.7, 4.0, 1.7, 3.6, 4), (21.8, 4.1, 1.7, 3.6, 4), (29.3, 3.2, 1.45, 2.95, 4), (35.3, 3.2, 1.45, 2.95, 4), (41.5, 3.2, 1.45, 2.95, 4), (47.6, 3.1, 1.45, 2.95, 4), (53.0, 3.0, 1.45, 2.95, 4)])
    b += [slab(1.1, 2.1, -.05, 0, .1, 3.3, cobalt), slab(1.3, 1.9, -.07, -.05, 1.0, 3.2, "#6d8aa5"), slab(26.2, 55.7, -.18, 0, 3.95, 4.15, rim), *(slab(t, t + .1, -.12, 0, .1, 5.4 if t < 26 else 4.0, "#d5d6d6") for t in (5.0, 26.0, 44.4)), slab(11.7, 11.9, -.1, .1, 5.2, 6.4, cobalt), slab(24.0, 24.2, -.1, .1, 4.8, 6.0, cobalt)]
    b += [slab(25.4, 26.1, 6.0, 6.7, 4.2, 9.6, "#7fb0d5", shape="column"), slab(25.2, 26.3, 5.8, 6.9, 5.4, 5.6, cobalt), slab(25.75, 25.8, 5.9, 5.95, 5, 9.8, "#5a7a94")] + [q for s in (6, 14, 22, 30, 38, 46) for q in window_on(left(85), 84 - s, 3.6, 1.7, 3.5, "#e6e8e8", across=4)] + [slab(2, 24, 36, 42, 6.1, 8.0, "#e6e8e8")]
    b += lane((-3.0, -7.6), (56.0, -7.6), "iron", cobalt, None, ("#77786f", .3), 1.75, 3.9) + [slab(-3.0 + .3 * k, -2.86 + .3 * k, -7.66, -7.63, y, y + .1, "#4f86c4") for k in range(196) for y in ((.55, 1.15) if k % 2 else (.85, 1.45))]
    sl("440050021", "Hala stoczni jachtowej z niebieskim kominem, ul. Juliusza Słowackiego 43", "the long halls of the boatyard in pale grey render: a broad low gable and a lower wing beside it, each with a row of great windows of eight panes in bright blue reveals, a sky-blue steel flue where they meet, a door in blue at the left; blue iron hung with small plates along the whole street.",
       [22.9714435, 53.8293170], 55.6, 85.0, colors(grit, "#6d6e70", "#e6e8e8", "#a5a5a2"), 5.35, [flat([.3, 25.4, .3, 84.7], "#6d6e70", 5.37), flat([26, 55.3, .3, 18], "#6d6e70", 4.2)], b, party=False, low=[(26.2, 57, -1, 86, 4.1)], outer=(), seen="the front over the fence and the edge of the left side", over=.02)
    # the next hall
    b = [body([(5.55, 3.6), (18.55, 3.6), (18.55, 3.75), (11.6, 4.35), (5.55, 3.95)], 0, 60, grit), pitch(5.45, 3.95, 11.6, 4.36, -.15, 60, rim, .1), pitch(11.6, 4.36, 18.65, 3.74, -.15, 60, rim, .1), slab(0, 18.7, 61.3, 77.8, 3.6, 5.1, grit)] + blue_glass([(9.2, 2.4, 1.4, 2.85, 4), (14.6, 2.5, 1.4, 2.85, 4)]) + [slab(11.6, 11.7, .1, .2, 4.3, 5.0, cobalt), slab(10.0, 10.5, .8, 1.3, 4.2, 5.0, "#7a4a3a"), slab(17.2, 17.35, .1, .2, 3.8, 4.6, cobalt), slab(18.3, 18.4, -.12, 0, .1, 3.7, "#d5d6d6")]
    b += lane((5.7, -7.6), (18.7, -7.6), "iron", cobalt, None, ("#77786f", .3), 1.75, 3.7) + [slab(5.9 + .6 * k, 6.04 + .6 * k, -7.66, -7.63, y, y + .1, "#4f86c4") for k in range(21) for y in (.55, 1.15)] + clump(16.0, -.6, 1.4, .7, "#6d8c44", "#7a9a50")
    sl("440050133", "Dalsza hala stoczni pod płaskim szczytem, ul. Juliusza Słowackiego 43", "the next hall of the boatyard, lower, in the same pale render under a very flat gable, two wide windows in blue reveals, behind the blue iron fence.",
       [22.9712188, 53.8290651], 18.7, 77.8, colors(grit, "#6d6e70", "#e6e8e8", "#a5a5a2"), 3.65, [flat([.3, 18.4, 62, 77.5], "#6d6e70", 5.15)], b, party=False, outer=(), seen="the front over the fence", over=.02)
    # the wing with the blue eave
    b = [slab(6.2, 24.8, -.02, 11.5, 3.5, 3.62, grit), slab(6.0, 25.2, -.3, 11.7, 3.75, 4.05, "#2f5da5"), slab(6.0, 25.2, -.34, 11.75, 4.05, 4.15, "#4a4c50"), face(((0, 5.0), (30, 5.0)), [(.0, 3.0), (6.2, 3.0), (6.2, 4.7), (0, 3.7)], "#a9aaa9", out=.05), slab(6.05, 6.35, -.1, 6, 3.6, 4.7, grit)]
    b += [slab(t - 1.32, t + 1.32, -.03, 0, 1.75, 2.75, "#4f86c4") for t in (10.9, 13.9, 16.9, 19.9)] + windows([(t, 2.4, 1.85, 2.65, 3) for t in (10.9, 13.9, 16.9, 19.9)], "#e6e8e8", -.03) + [slab(6.2, 24.8, -.02, 0, 0, .3, "#8a8b88")] + [slab(2.1, 3.9, -.05, 0, .9, 2.6, cobalt), slab(4.3, 6.1, -.05, 0, .9, 2.6, cobalt)] + bars([(3.0, 1.5, 1.0, 2.5, 3), (5.2, 1.5, 1.0, 2.5, 3)], "#6d9ac9", -.05, 3) + [slab(-.05, 6.2, -.25, 0, 3.0, 3.12, "#5a5c5e"), slab(24.6, 24.75, -.12, 0, .1, 3.8, "#d5d6d6")]
    b += lane((.2, -7.6), (25.0, -7.6), "iron", cobalt, None, ("#77786f", .3), 1.75, 3.8) + [slab(.4 + .6 * k, .54 + .6 * k, -7.66, -7.63, y, y + .1, "#4f86c4") for k in range(41) for y in (.55, 1.15)] + [q for s in (3.0, 8.0) for q in window_on(side(24.8, 11.4), s, 1.6, 1.4, 2.6, "#e6e8e8")]
    sl("440050027", "Skrzydło stoczni z niebieskim okapem, ul. Juliusza Słowackiego 43", "the last wing of the boatyard towards the river: a long blind wall of pale render under a deep blue eave with four low strips of windows, and at its left a lower link with two tall windows behind blue bars.",
       [22.9710659, 53.8288939], 24.8, 11.6, colors(grit, "#5a5c5e", "#e6e8e8", "#a5a5a2"), 3.55, [flat([6.4, 24.6, .2, 11.2], "#5a5c5e", 4.1), flat([.1, 6.0, .1, 4.8], "#5a5c5e", 3.1)], b, party=False, low=[(-1, 6.18, -1, 12, 3.0)], outer=(), seen="the front over the fence", over=.02)
    # 60
    rosy, oxide, tar = "#d5a98c", "#a5432f", "#5a4a42"
    b = [slab(9.0, 42.8, -.25, .1, 3.75, 4.0, tar), slab(9.0, 42.7, -.02, 0, 0, .4, "#a5917c")] + [q for t in (12.6, 18.0, 25.0, 29.3, 33.5, 39.2) for q in (slab(t - 1.3, t + 1.3, -.05, 0, .05, 3.0, oxide), slab(t - .02, t + .02, -.07, -.05, .05, 3.0, "#7a3024"))] + windows([(t, 1.5, 1.5, 2.9, 2) for t in (15.3, 21.8, 27.2, 31.4, 36.2, 41.6)], WHITE) + [slab(t, t + .7, 3.0, 3.7, 4.0, 5.0, oxide) for t in (22.0, 34.0)]
    b += [slab(0, 8.8, 2.4, 11.4, 4.0, 6.4, "#d9c08a"), slab(-.2, 9.0, 2.2, 11.6, 6.4, 6.65, "#6d3f34")] + windows([(2.0, 1.3, 4.7, 6.0, 2), (6.4, 1.3, 4.7, 6.0, 2)], WHITE, 2.4)
    b += net((2.0, -26.0), (41.0, -26.0), "#4d8a80", high=1.5, gap=2.4) + [q for t in (6.0, 12.0) for q in tree(t, -24.0, 6.4, 2.0, 11.0, ("#5f7f34", "#6d8c3c", "#8a8c3c"))]
    sl("440049703", "Ceglastoróżowe garaże z czerwonymi wrotami, ul. Juliusza Słowackiego 60", "a long low row of workshops across a paved yard: faded pink render under a dark roof edge, rust-red double doors taking turns with white windows; at its left end a taller part, mostly hidden by trees and partly guessed; blue-green mesh and two big maples along the pavement.",
       [22.9709215, 53.8297056], 42.7, 15.8, colors(rosy, tar, WHITE, "#a5917c"), 3.9, [flat([9.2, 42.4, .2, 10.0], tar, 4.02), flat([.1, 8.7, 2.5, 14.7], tar, 4.02)], b, party=False, outer=(), seen="the middle and the right end between the trees", over=.02)
    # the depot's offices beside it
    chalky = "#e9eaea"
    b = [slab(4.75, 15.0, -.12, 19.9, 6.75, 6.95, "#4a4c50"), slab(4.8, 14.9, -.02, 0, 0, .3, "#b5b5b0")] + windows([(6.8, 1.1, 4.65, 6.0, 2), (9.2, .95, 4.65, 6.0, 2), (6.8, 1.1, 1.1, 2.4, 2), (13.2, .6, .6, 1.6, 1)], "#6d5a50") + [slab(11.9, 13.7, -.06, 0, 3.6, 4.6, "#5a3f38"), slab(8.7, 9.8, -.05, 0, .1, 2.1, "#7a5a4a"), slab(8.3, 10.2, -.9, 0, 2.3, 2.42, "#8d9094"), *(slab(t, t + .7, -.35, 0, y, y + .6, "#d5d8d8") for t, y in ((5.0, 5.3), (7.7, 2.9))), slab(14.75, 14.85, -.1, 0, .1, 6.7, "#8d9094")]
    b += [q for k in range(4) for y in (1.1, 4.65) for q in window_on(side(14.9, 19.8), 2.6 + 4.6 * k, 1.4, y, y + 1.35, "#6d5a50")]
    sl("440050237", "Biały budynek biurowy na placu, ul. Juliusza Słowackiego 60", "a plain white block of two storeys at the back of a yard paved with hexagonal slabs, flat-roofed, with a few small brown windows, a dark blank board and a door under a small canopy.",
       [22.9710849, 53.8298981], 14.9, 19.8, colors(chalky, "#4a4c50", "#6d5a50", "#b5b5b0"), 6.75, [flat([5.0, 14.7, .2, 19.6], "#4a4c50", 6.77)], b, party=False, low=[(-1, 4.75, -1, 21, 3.9)], outer=(), seen="the front", over=.02)


def slowackiego_end(street):
    """The last plots before the river, August 2024."""
    sl = street("ulica Juliusza Słowackiego", "2024-08")
    # the workshop with the red portal
    ribs, red, lead = "#8a9097", "#a52a2c", "#4a5058"
    b = [body([(0, 4.3), (24.7, 4.3), (24.7, 4.8), (0, 4.8)], .0, 12.4, ribs), sheet(0, 24.7, 0, 6.2, 4.82, 5.4, "#7f9478", over=.15), sheet(0, 24.7, 6.2, 12.4, 5.4, 4.82, "#7f9478", over=.15), slab(-.2, 25.0, -.3, -.15, 4.68, 4.98, red)] + ribbed(((0, 0), (24.7, 0)), 0, 24.7, 0, 4.65, "#777d84", .45)
    b += windows([(5.8, .7, 2.6, 3.5, 1), (17.4, 2.2, 1.5, 2.9, 3)], WHITE, -.03) + [slab(2.9, 4.9, -.07, -.03, .05, 2.6, "#5a6066"), slab(7.0, 9.2, -.06, -.03, .05, 3.2, "#26282c"), *(slab(7.0, 9.2, -.4, -.06, 3.2 + .2 * k, 3.35 + .2 * k, "#8d9399") for k in range(3)), slab(6.85, 7.0, -.08, 0, 0, 3.3, WHITE), slab(9.2, 9.35, -.08, 0, 0, 3.3, WHITE)]
    b += [slab(9.8, 14.9, -.5, 0, 0, 4.35, lead), slab(9.8, 14.9, -.56, -.5, 3.9, 4.3, red), slab(9.8, 10.1, -.56, -.5, 0, 3.9, red), slab(14.6, 14.9, -.56, -.5, 0, 3.9, red), slab(10.3, 14.4, -.54, -.5, .05, 3.4, "#33363a"), slab(10.3, 14.4, -.58, -.54, 3.0, 3.4, "#c9ccd0"), slab(15.2, 24.6, -.05, -.03, 0, 4.4, "#5a626b"), slab(19.8, 23.8, -.08, -.05, .05, 3.7, "#dfe2e4"), *(slab(19.8, 23.8, -.1, -.08, .6 * k, .6 * k + .03, "#b5babf") for k in range(1, 6))]
    b += [q for k in range(6) for j in range(2) for q in (sheet(3.0 + 3.0 * k, 5.4 + 3.0 * k, 1.2 + 2.6 * j, 3.0 + 2.6 * j, 5.1 + .22 * j, 5.7 + .22 * j, "#26303f", over=0, thick=.05),)] + lane((-6.0, -20.0), (3.0, -20.0), "pales", "#8a6d50", None, None, 1.4, 2.6) + [q for t, w, h in ((-5.0, 5.6, 9.0), (17.0, 5.0, 10.5), (23.6, 5.0, 9.6)) for q in spruce(t, -21.0, w, h, "#4d6a48")]
    sl("440049850", "Warsztat z czerwonym portalem, ul. Juliusza Słowackiego 66", "a workshop at the back of a paved yard: grey ribbed sheet with red edges, a dark gate standing forward in a red frame, a white sectional gate and a small window, rows of solar panels on the roof; three big spruces between the parked vans. The boards of the garages are left out.",
       [22.9704033, 53.8289646], 24.7, 12.4, colors(ribs, "#7f9478", WHITE, "#6d7278"), 4.35, [flat([.2, 24.5, .2, 12.2], "#7f9478", 4.37)], b, party=False, outer=(), seen="the front between parked cars", over=.02)
    # 68A
    fog, slate, lead2, buff = "#a5adb0", "#5a6266", "#8d979b", "#c9a67a"
    b = saddle(0, 18.0, .1, 6.2, 11.7, 4.6, 7.8, 4.6, 4.0, fog, slate, .55, (.35, 0)) + seams(-.3, 18, -.4, 6.2, 4.35, 7.8, "#4f575b", .6) + saddle(18.0, 30.5, .3, 6.2, 11.4, 8.5, 11.2, 8.3, 4.0, fog, slate, .7, (.5, .7)) + seams(17.6, 31.1, -.3, 6.2, 8.2, 11.2, "#4f575b", .6)
    b += windows([(t, .85, .75, 2.7, 1) for t in (1.3, 3.0, 4.7, 6.4)] + [(t, .8, 1.7, 2.7, 1) for t in (8.2, 12.0)] + [(13.7, .95, .95, 2.7, 1), (15.3, 1.0, .95, 2.7, 1)], WHITE) + joints(((0, 0), (18, 0)), 0, 18, (3.0, 3.6), "#98a1a4", .02, .04)
    b += windows([(20.0, 2.3, 1.2, 2.9, 3), (23.0, 2.2, 1.2, 2.9, 3), (25.8, 2.1, 1.2, 2.9, 3)], WHITE) + [slab(18.4, 26.8, -.05, 0, 4.7, 6.7, WHITE), *(slab(18.5 + 1.38 * k, 19.75 + 1.38 * k, -.07, -.05, 4.8, 6.6, "#3f4d56" if k % 2 == 0 else "#5f727c") for k in range(6)), slab(18.0, 27.0, -.03, 0, 3.6, 4.1, lead2)]
    b += [slab(27.0, 30.5, -.06, .3, .3, 7.4, "#6d8088"), *(slab(27.0 + .87 * k, 27.05 + .87 * k, -.09, -.06, .3, 7.4, "#3f4a50") for k in range(5)), *(slab(27.0, 30.5, -.09, -.06, .3 + 1.18 * k, .36 + 1.18 * k, "#3f4a50") for k in range(7)), slab(30.4, 30.8, -.1, .3, 0, 8.3, "#8fa5ad"), slab(17.9, 18.05, -.12, 0, 0, 8.3, "#6d7a80")]
    b += tiled(1.6, 16.4, 1.2, 5.1, 3.2, 6.1, 8, "#8fa3b0", .8) + tiled(20.2, 28.0, 1.0, 8.8, 2.6, 9.6, 5, "#8fa3b0", .8) + [slab(t, t + .7, d, d + .8, y, y + 1.5, buff, pattern="brick") for t, d, y in ((7.2, 4.6, 7.0), (12.6, 4.6, 7.0), (20.6, 4.8, 10.4), (26.4, 4.8, 10.4))]
    R = side(30.5, 11.3)
    b += [on(R, 0, 2.6, .3, 7.4, "#6d8088", out=.06), *(on(R, .02 + .85 * k, .08 + .85 * k, .3, 7.4, "#3f4a50", out=.09) for k in range(4)), *(on(R, 0, 2.6, .3 + 1.18 * k, .36 + 1.18 * k, "#3f4a50", out=.09) for k in range(7))] + [q for s in (5.0, 8.6) for y in (1.2, 4.8) for q in window_on(R, s, 1.6, y, y + 1.6, WHITE)] + window_on(((18.0, 11.4), (18.0, .3)), 8.4, .8, 8.7, 9.8, WHITE, across=1)
    b += [q for t, d, w, y, c in ((8.6, -1.6, 2.6, 2.4, "#6d3a40"), (16.8, -1.8, 1.6, 2.6, "#c9b83c"), (19.4, -2.0, 2.8, 1.7, "#5f7f3c"), (21.4, -2.6, 2.4, 1.6, "#a5a84a"), (23.4, -2.6, 1.8, 1.7, "#7a9a9c"), (25.4, -2.4, 2.6, 2.4, "#c9b04a"), (27.6, -2.6, 2.2, 1.9, "#9aa84a"), (3.0, -1.8, 5.0, .9, "#4d6d38"), (12.0, -1.6, 5.0, 1.0, "#5a7a40"), (-2.0, -3.0, 2.8, 2.8, "#4d6d38"), (5.8, -4.0, 2.8, 1.3, "#4d6d38"), (-2.4, -7.6, 3.6, 1.1, "#4d6d38")) for q in clump(t, d, w, y, c)]
    sl("440049968", "Szaroniebieskie biuro ze szklanym narożem, ul. Juliusza Słowackiego 68A", "the offices of a haulage firm: a long low part under slate-coloured tiles with rows of roof windows, and at its right a taller one with a band of dark and pale panes across the upper floor and a corner wholly of glass; yellow brick chimneys, clipped junipers, golden and silver shrubs in a rock garden.",
       [22.9702168, 53.8284882], 30.5, 11.8, colors(fog, slate, WHITE, lead2, chimney=buff), 4.1, [flat([.2, 30.3, .5, 11.0], slate, 4.12)], b, party=False, outer=(), rear=[(2 + 3.2 * k, 1.4, 1.2, 1.4) for k in range(9)], seen="the front and the edge of the right side", over=.02)
    # 68
    azure, pewter = "#2f74c4", "#9aa0a5"
    b = [body([(0, 6.3), (22.6, 6.3), (22.6, 7.75), (0, 6.95)], 0, 31, azure), pitch(-.05, 6.93, 22.7, 7.75, -.08, 31.05, "#33465a", .08)] + [slab(k * 1.89 - .012, k * 1.89 + .012, -.03, 0, 4.1, 7.0 + .066 * k, "#2a68b0") for k in range(1, 12)] + [slab(0, 22.6, -.03, 0, 4.08, 4.12, "#2a68b0")]
    for t, w in ((4.0, 3.5), (11.9, 3.5), (17.8, 3.4)):
        b += [slab(t - w / 2 - .06, t + w / 2 + .06, -.05, 0, 0, 4.0, "#26405a"), slab(t - w / 2, t + w / 2, -.07, -.05, .05, 3.95, pewter), *(slab(t - w / 2, t + w / 2, -.085, -.07, .55 * k, .55 * k + .03, "#7d8389") for k in range(1, 8)), *(slab(t - 1.45 + 1.0 * i, t - .6 + 1.0 * i, -.09, -.07, y, y + .4, "#33404a") for i in range(3) for y in (1.55, 2.25))]
    b += windows([(1.05, 1.7, 2.75, 3.95, 2), (7.95, 3.4, 2.75, 3.95, 2), (14.9, 1.7, 2.75, 3.95, 2), (21.2, 1.8, 2.75, 3.95, 2)], WHITE) + [slab(1.8, 2.2, -.7, 0, 6.8, 7.1, "#4a4c50"), slab(20.0, 20.4, -.6, 0, 7.4, 7.7, "#4a4c50"), slab(-.02, .12, -.1, 0, 0, 1.2, "#e8c83a"), slab(22.4, 22.6, -.1, 0, 0, 1.2, "#e8c83a")]
    b += ribbed(left(31.0), .3, 30.7, 0, 6.2, "#2a68b0", 1.9, .02) + [q for s in (6, 14, 22) for q in window_on(left(31.0), s, 3.0, 3.0, 4.0, WHITE)] + [q for t, d, w, h in ((-9.0, -4.0, 6.0, 13.0), (-6.0, -1.0, 5.4, 11.6), (-10.5, 2.0, 6.0, 12.4)) for q in spruce(t, d, w, h, "#3f5a44")]
    sl("1192609987", "Niebieska stacja kontroli pojazdów, ul. Juliusza Słowackiego 68", "a vehicle inspection hall clad all over in plain bright blue panels under a roof that rises to the right: three grey sectional gates with small panes and strips of white-framed windows between them, tall spruces at its left. The lettering is left out.",
       [22.9700125, 53.8282842], 22.7, 31.1, colors(azure, "#8a99a5", WHITE, "#2a5a94"), 6.3, [flat([.2, 22.4, .2, 30.8], "#8a99a5", 6.32)], b, party=False, outer=(), seen="the front and the edge of the left side", over=.02)


DATES.update({
    "377719046": (2000, 2012, "low house under a steep tiled roof"),
    "440050166": (2000, 2012, "house with a gabled balcony over its porch"),
    "440050129": (1972, 1984, "cube house of the seventies in pebble render"),
    "440049863": (1988, 2000, "house of bare blocks, never finished"),
    "440050197": (1972, 1984, "cube house of the seventies"),
    "440049673": (1978, 1990, "pair of family houses with one long balcony"),
    "440050222": (1972, 1984, "cube house of the seventies"),
    "440049563": (1985, 1998, "tall gabled house with two balconies"),
    "440049995": (1985, 1998, "three-storey house with a broad gable"),
    "440050191": (1985, 1998, "two-storey house in two blocks, clad again later"),
    "440050132": (2005, 2016, "small house with a gabled balcony"),
    "440049887": (2000, 2012, "house with dormer windows cut through its eave"),
    "440050196": (1925, 1955, "timber house in two parts, boarded in two colours"),
})


def hipped(t0, t1, d0, d1, eave, ridge, color, over=.6, thick=.14):
    """The hipped roof of `villa` or `hipblocks`, whichever way the plan is longer."""
    return (villa if t1 - t0 >= d1 - d0 else hipblocks)(t0, t1, d0, d1, eave, ridge, color, over=over, thick=thick)


def mlodosci_even(street):
    """The north-eastern side beyond the stream, photographed in August 2024."""
    ml = street("ulica Młodości", "2024-08")
    # 58
    ivory, wine, oak, clinker, jet = "#efe8d4", "#6d3a34", "#a5683a", "#b07f58", "#1f2022"
    b = saddle(0, 12.1, 1.6, 6.9, 12.2, 4.6, 9.45, 4.6, 4.2, ivory, wine, .75, (.4, .75)) + gablet(.9, 6.6, 1.55, 6.4, 4.2, 6.1, 8.55, ivory, wine, over=.6, out=1.7, soffit="#8a5a44")
    b += [slab(.9, 6.7, -.05, 1.6, 3.35, 3.55, "#7a4a3a"), slab(.75, .95, -.05, .15, 3.55, 6.1, oak), slab(6.55, 6.75, -.05, .15, 3.55, 6.1, oak), *fins(.95, 6.6, .02, 3.55, .9, "iron", jet)] + windows([(4.0, 1.4, 3.65, 5.8, 2)], oak, 1.52)
    b += [sheet(-.6, 6.9, -1.7, .1, 2.65, 3.4, wine, over=.15), *(slab(t - .09, t + .09, -1.6, -1.42, .3, 2.7, oak) for t in (-.4, 2.6, 5.6)), slab(-.5, 6.7, -1.6, 0, 0, .3, "#c9b9a0"), slab(2.6, 6.7, -.02, .0, .3, 3.3, "#d9b06a", pattern="brick"), slab(3.2, 4.3, -.06, -.02, .3, 2.45, "#6d4028"), *pots(.3, 2.0, -1.5, 2.1, 2, "#c8285a")]
    b += windows([(7.6, .75, 1.5, 3.2, 1), (9.0, .95, 1.5, 3.2, 1), (10.7, .95, 1.5, 3.2, 1)], oak, 1.56) + [slab(6.7, 12.1, 1.56, 1.6, 0, .9, clinker), *(slab(t, t + .06, 1.5, 1.6, .9, 4.2, "#e0d8c0") for t in (8.25, 9.85))] + [pitch(7.6, 4.1, 9.6, 5.35, .7, 3.4, wine, .12), pitch(9.6, 5.35, 11.6, 4.1, .7, 3.4, wine, .12)]
    R = side(12.1, 12.2)
    b += [q for s, w, y, z in ((3.6, .9, 1.5, 3.1), (5.8, .8, 1.5, 3.1), (9.6, 1.2, 1.5, 3.0), (5.2, 1.1, 4.7, 6.2), (8.2, 1.1, 4.7, 6.2), (4.0, .8, .25, .75), (8.0, .8, .25, .75)) for q in window_on(R, s, w, y, z, oak)] + [on(R, 1.6, 12.2, 3.55, 3.7, "#8a5a44", out=.5, near=.0), on(R, 1.6, 12.2, 0, .9, clinker, out=.03)] + [slab(7.2, 8.0, 4.2, 5.0, 6.2, 10.4, "#b5553c", pattern="brick")] + dish(.5, .3, 9.9, .4, ((7.2, 4.2), (8.0, 4.2)), "#dcdcda")
    b += lane((-1.5, -6.6), (4.2, -6.6), "iron", jet, "#26262a", ("#d9bf9a", .3), 1.5, 3.0, wide=.16) + lane((4.4, -6.6), (14.4, -6.6), "iron", jet, "#26262a", ("#d9bf9a", .3), 1.55, 3.3, wide=.16) + lane((14.8, -6.4), (20.8, -6.2), "iron", jet, "#26262a", None, 1.7, 6, wide=.2) + [slab(-1.45 + .5 * k, -1.39 + .5 * k, -6.64, -6.56, 1.5, 1.64, "#d5b45a") for k in range(12)]
    b += [q for k in range(9) for q in cypress(-1.6 - .02 * k, -5.0 + 1.15 * k, 1.05, 2.9 + .4 * (k % 3), ("#4d7a30", "#5a8a38", "#446b2b"))] + clump(9.0, .6, 1.0, 2.3, "#6d8c48", "#8aa05c") + cypress(19.4, -5.4, 1.5, 3.4, ("#4d7a30", "#5a8a38", "#446b2b"))
    ml("440050166", "Dom z balkonem pod szczytem i czarnym płotem ze złoceniami, ul. Młodości 58", "a cream house under brown-red tiles: at the left a gable on wooden posts leans over a balcony, under it a small tiled porch with hanging fuchsias before a wall of yellow clinker, at the right a window bay under a hip of its own; brown frames, a red brick chimney, waved black iron with golden tips on a low wall, a row of thujas.",
       [22.9629344, 53.8458966], 12.1, 12.2, colors(ivory, wine, oak, clinker, chimney="#b5553c"), 4.2, [flat([.2, 11.9, 1.9, 12.0], wine, 4.22)], b, party=False, low=[(-1, 13, -1, 1.58, .05)], outer=(), seen="the front and the right side", over=.02)
    # 60
    pebble, grit, rose, maroon = "#8f6249", "#a59a8a", "#d5a5a0", "#5a2c2a"
    b = hipped(0, 9.1, 0, 8.1, 7.85, 9.5, maroon, over=.45) + [slab(-.1, 9.2, -.1, 8.2, 7.45, 7.8, "#ddd8c5")]
    b += [q for y0, y1 in ((4.7, 6.55), (1.25, 3.0)) for a, z in ((.15, 1.95), (4.45, 4.95)) for q in (slab(a, z, -.03, 0, y0, y1, "#e0d8c8"), slab(a + .05, z - .05, -.045, -.03, y0 + .05, y1 - .05, grit))] + windows([(3.2, 2.1, 4.75, 6.4, 2), (3.2, 2.2, 1.3, 2.9, 2)], WHITE)
    b += [slab(5.1, 9.1, -.06, 0, 6.7, 6.8, "#ddd0c0"), slab(5.1, 5.2, -.06, 0, 1.0, 6.8, "#ddd0c0"), slab(5.2, 8.9, -.03, 0, 3.9, 6.7, rose), slab(5.2, 8.9, -.03, 0, 1.0, 3.3, "#7a5a50"), slab(5.1, 9.0, -.5, 0, 3.5, 3.7, "#c9b9a5"), slab(5.1, 9.0, -.5, 0, .85, 1.0, "#c9b9a5")] + windows([(6.6, 2.3, 4.3, 6.4, 3), (6.7, 2.3, 1.2, 3.1, 3)], WHITE, -.03) + fins(5.2, 8.9, -.45, 3.7, .9, "iron", "#5a3a30") + fins(5.2, 8.9, -.45, 1.0, .9, "iron", "#5a3a30") + dish(7.6, .7, 5.6, .42, None, "#e0e0de")
    b += leaves(5.0, 9.6, 3.2, 5.2, -.62, ("#4f7a2c", "#5f8c36", "#6d9a40")) + leaves(7.6, 10.2, .8, 5.8, -.75, ("#4f7a2c", "#5f8c36", "#6d9a40")) + clump(10.0, -1.6, 3.4, 3.0, "#5f8c36", "#6d9a40") + clump(11.2, -3.4, 3.2, 2.0, "#5f8c36", "#6d9a40") + [slab(0, 5.1, -.05, 0, 0, .75, "#8a6a60"), slab(5.1, 8.9, -.04, 0, 0, .85, "#5a4a42")]
    R, L = side(9.1, 8.1), left(8.1)
    b += [q for Q in (L, R) for y0, y1 in ((4.7, 6.55), (1.25, 3.0)) for q in (on(Q, .3, 7.8, y0, y1, grit, out=.03),)] + [q for Q in (L, R) for s, w, y, z in ((5.6, 1.4, 4.8, 6.3), (5.6, 1.4, 1.4, 2.9), (2.4, 1.0, 4.8, 6.3), (2.4, 1.0, 1.4, 2.9), (6.2, 1.1, 6.75, 7.3)) for q in window_on(Q, s, w, y, z, WHITE, out=.07)] + [slab(2.2, 3.5, 3.4, 4.1, 8.8, 10.0, "#b56a50", pattern="brick")]
    b += lane((-5.4, -5.4), (-2.6, -5.4), "iron", "#5a2c26", "#5a2c26", None, 1.4, 2.8, wide=.2) + lane((-2.3, -5.4), (-.2, -5.4), "iron", "#5a2c26", "#5a2c26", None, 1.4, 2.0, wide=.2) + lane((.0, -5.4), (9.4, -5.4), "iron", "#5a2c26", None, ("#b5a99a", .15), 1.3, 3.1) + clump(1.8, -4.2, 3.4, 1.3, "#6d8c40", "#8aa04c") + clump(5.6, -3.8, 3.2, 1.2, "#7a9a44", "#d5d3b0") + clump(3.0, -1.4, 2.6, .9, "#c9c8a5", "#a5a878")
    ml("440050129", "Kostka w brązowych kamykach zarośnięta winem, ul. Młodości 60", "a two-storey cube faced with brown pebble render, coarser grey fields framed in white beside its windows, a pale moulding under the wine-red roof; the right half with two shallow balconies on pink walls has vanished under a creeper that spills over the red-brown fence.",
       [22.9626499, 53.8459741], 9.1, 10.3, colors(pebble, maroon, WHITE, "#8a6a60", chimney="#b56a50"), 7.8, [flat([.2, 8.9, .2, 7.9], maroon, 7.82)], b, party=False, low=[(-1, 10, 8.12, 11, 7.0)], outer=(), seen="the front and the edge of the right side", over=.02)
    # 62
    putty, brown = "#c9c0ab", "#5a3a30"
    b = hipped(0, 9.4, 0, 8.6, 7.85, 9.5, brown, over=.45) + windows([(2.4, 1.8, 4.75, 6.2, 2), (6.9, 1.8, 4.75, 6.2, 2), (2.4, 1.8, 1.75, 3.2, 2), (6.95, 2.2, 1.55, 3.1, 3)], WHITE) + [slab(2.35, 3.25, -.06, -.05, 1.85, 3.1, "#c97a48"), slab(.35, .45, -.1, 0, .1, 7.7, brown)]
    b += [sheet(3.9, 10.2, -1.6, 0, 3.35, 3.75, brown, over=.05, thick=.08), *(slab(t, t + .05, -1.55, -1.5, .5, 3.4, brown) for t in (4.0, 6.0, 7.8, 9.4)), slab(3.9, 9.4, -1.6, 0, 0, .5, "#b5a994"), *fins(4.0, 9.4, -1.5, .5, .9, "iron", brown), slab(9.3, 9.6, -1.7, -1.6, 2.7, 3.1, "#26262a")]
    b += [q for Q in (left(8.6), side(9.4, 8.6)) for s, w, y, z in ((2.4, 1.2, 4.75, 6.2), (6.0, 1.2, 4.75, 6.2), (2.4, 1.2, 1.75, 3.2)) for q in window_on(Q, s, w, y, z, WHITE)] + [slab(3.0, 4.4, 3.4, 4.2, 8.8, 9.9, "#d5cdb8")] + [slab(9.9, 9.95, -1.0, -.95, 3.5, 4.5, brown)] + dish(9.93, 1.05, 4.3, .5, None, "#dcdcda")
    b += [pitch(-5.6, 2.35, -.02, 3.15, -.6, 8.0, "#5f3c32", .14), slab(-5.5, -.1, 7.8, 8.0, 0, 2.4, "#4a3a34"), *(slab(-5.5, -5.35, d, d + .15, 0, 2.4, "#4a3a34") for d in (-.4, 3.6, 7.6))]
    b += hedge(-.2, 10.2, -5.7, .9, 0, 2.0, ("#7a9a34", "#8aa83e", "#6a8a2c")) + hedge(-10.6, -5.9, -2.6, .9, 0, 2.6, ("#7a9a34", "#8aa83e", "#6a8a2c")) + lane((-2.0, -6.0), (-.3, -6.0), "pales", "#6d3a30", "#6d3a30", None, 1.5, 1.6, wide=.2) + lane((-5.4, -5.6), (-7.2, -8.0), "pales", "#6d3a30", "#6d3a30", None, 1.4, 3, wide=.2) + lane((-11.0, -5.8), (-7.6, -5.8), "pales", "#6d3a30", "#6d3a30", None, 1.4, 3, wide=.2)
    ml("440050197", "Piaskowa kostka z daszkiem na słupkach za żywopłotem, ul. Młodości", "a two-storey cube in sandy rough render with four white windows in even rows, an orange blind behind one of them; a thin brown roof on slender posts along the right half of the ground floor, a deep carport at the left, a tall clipped hedge and brown pales.",
       [22.9624326, 53.8460583], 9.4, 10.9, colors(putty, brown, WHITE, "#b5a994", chimney="#d5cdb8"), 7.8, [flat([.2, 9.2, .2, 8.4], brown, 7.82)], b, party=False, low=[(-1, 10, 8.62, 12, 5.8)], outer=(), seen="the front", over=.02)
    # 64
    pistachio, red, bark = "#e0e2c8", "#a5463f", "#5a4236"
    b = gabled(10.0, 17.0, (8.05, 8.2), (5.85, 11.75), pistachio, red, base=7.0, t0=1.5, over=1.0, out=1.7, verge=bark) + [face(((0, -.0), (30, 0)), [(3.4, 9.0), (8.4, 9.0), (5.85, 11.2)], bark, out=.06)] + [slab(3.2 + .45 * k, 3.24 + .45 * k, -.08, -.06, 9.0, 9.05 + max(0, 2.1 - abs(3.2 + .45 * k - 5.85) * .86), "#46342a") for k in range(1, 12)]
    b += windows([(5.5, 1.35, 3.45, 4.85, 2), (5.7, 1.3, 6.1, 7.5, 2)], oak) + windows([(8.9, 1.3, 2.75, 4.85, 2), (9.0, 1.1, 5.6, 7.6, 1)], oak) + deck(2.2, 10.4, 5.5, -1.35, 0, "iron", "#8a5a48", "#c9b89a") + deck(7.4, 10.4, 2.65, -1.2, 0, "iron", "#8a5a48", "#c9b89a") + dish(2.7, 1.0, 7.0, .45, None, "#e0e0de")
    b += [q for s, w, y, z in ((4.0, 1.4, 3.3, 4.8), (9.0, 1.4, 3.3, 4.8), (4.0, 1.4, 5.8, 7.0), (9.0, 1.4, 5.8, 7.0)) for q in window_on(side(10.0, 17.0), s, w, y, z, oak)] + [q for s, w, y, z in ((8.0, 1.4, 3.3, 4.8), (13.0, 1.4, 3.3, 4.8), (13.0, 1.2, 5.8, 7.0)) for q in window_on(((1.5, 17), (1.5, 0)), s, w, y, z, oak)]
    b += hedge(1.0, 9.4, -5.4, .9, 0, 2.3, ("#6d8c30", "#7f9c3a", "#8aa040")) + lane((.8, -6.1), (6.6, -6.1), "pales", "#7a5a48", None, ("#d5d0c2", .15), 1.4, 2.6) + clump(11.0, -5.2, 3.8, 4.8, "#6d8c3c", "#7f9c48") + clump(14.4, -5.0, 4.0, 5.2, "#7a9644", "#8aa652") + lane((10.0, -6.1), (18.6, -6.1), "pales", "#a59a88", None, None, 1.6, 2.6)
    ml("440049563", "Wysoki dom z dwoma balkonami pod boazerią w szczycie, ul. Młodości", "a tall house in pale pistachio render with its gable to the street: brown boards fill the top under a red roof that leans far out, a balcony of curled iron runs the whole width under it and a shorter one below; a wall of creeper over old pales, tall shrubs at the right.",
       [22.9617411, 53.8463550], 12.9, 19.9, colors(pistachio, red, oak, "#c9c5b0", chimney=bark), 7.0, [flat([1.7, 9.8, .2, 13], red, 7.02)], b, party=False, low=[(-1, 1.48, -1, 17, .05), (-1, 14, 17.02, 21, 3.3)], outer=(), seen="the front over the hedge", over=.02)
    # 70
    snow, ash, coal, granite = "#f0f0ee", "#a9a59f", "#3f4549", ("#b5b8ba", "#8d9194", "#c9cbcc", "#a1a5a8")
    b = hipped(0, 9.1, 1.4, 12.1, 8.65, 10.5, coal, over=.75) + [pitch(3.7, 8.45, 6.85, 9.3, -.8, 5.0, coal, .14), pitch(6.85, 9.3, 9.95, 8.45, -.8, 5.0, coal, .14), slab(4.6, 9.1, 0, 1.6, 8.0, 8.55, snow)]
    b += [slab(0, 4.6, 1.35, 1.4, 7.55, 8.5, ash), slab(4.6, 9.1, -.02, 0, 7.45, 8.5, ash), slab(0, 4.6, 1.34, 1.4, 0, 1.0, "#6d6e70"), slab(4.6, 9.1, -.03, 0, 0, 1.0, "#6d6e70"), slab(4.55, 4.65, -.1, 0, .1, 8.5, coal)] + [slab(4.6, 9.1, -.015, 0, y, y + .03, "#c5c5c2") for y in (2.6, 4.6)]
    b += windows([(2.4, 1.9, 5.55, 7.1, 3), (2.4, 1.9, 2.5, 4.05, 3)], WHITE, 1.4) + windows([(6.85, 1.75, 5.6, 7.2, 3), (6.85, 1.75, 2.6, 4.15, 3), (6.8, 1.1, .3, 1.15, 2)], WHITE) + [slab(1.5, 3.3, 1.3, 1.34, y, y + .8, "#c5c2bb") for y in (6.3, 3.25)] + [slab(6.0, 7.7, -.1, -.06, y, y + .7, "#c5c2bb") for y in (6.5, 3.45)]
    b += [q for Q, k in ((((0, 12.1), (0, 1.4)), 0), (side(9.1, 9.5), 1)) for s in (2.6, 6.6) for y in (2.55, 5.6) for q in window_on(Q, s, 1.3, y, y + 1.5, WHITE)] + [slab(2.0, 2.9, 4.4, 5.0, 9.4, 11.0, "#c9603c", pattern="brick"), slab(5.0, 5.5, 5.5, 6.0, 9.6, 10.6, "#c9603c", pattern="brick")]
    pier = lambda t: [slab(t - .4, t + .4, -7.0, -6.6, 0, 1.75, granite[0]), *(slab(t - .41, t + .41, -7.01, -6.59, .35 * k, .35 * k + .02, granite[1]) for k in range(1, 5))]  # noqa: E731
    b += [q for t in (-3.4, .6, 8.8, 14.6) for q in pier(t)] + [q for a, z, lo in ((-9.4, -6.6, 0), (-6.4, -3.9, 0), (-2.9, .1, 0), (1.1, 4.7, .65), (4.8, 8.3, .65), (9.3, 11.7, .65), (11.8, 14.1, .65)) for q in (*(slab(a, z, -6.85, -6.8, lo + .1 + .165 * k, lo + .22 + .165 * k, coal) for k in range(9 if not lo else 6)),)]
    b += [slab(-6.57, -6.43, -6.88, -6.77, 0, 1.6, coal), slab(4.68, 4.82, -6.88, -6.77, .62, 2.1, coal), slab(11.68, 11.82, -6.88, -6.77, .62, 2.1, coal), slab(1.0, 14.8, -7.0, -6.65, 0, .62, granite[2]), *(slab(1.0 + .7 * k + .35 * j, 1.62 + .7 * k + .35 * j, -7.02, -7.0, .04 + .3 * j, .3 + .3 * j, granite[(k * 3 + j) % 4]) for j in (0, 1) for k in range(19))] + tree(9.4, -4.2, 2.0, 1.5, 3.4, ("#6d9a3c", "#7faa48", "#8ab050")) + clump(2.6, -.4, 2.4, 1.4, "#d5d6c0", "#8aa060")
    b += [q for k in range(9) for q in cypress(-3.0, -4.0 + 1.3 * k, .9, 1.9 + .2 * (k % 2), ("#4d7a2c", "#5a8a34", "#446b28"))]
    ml("440050191", "Biały dom w dwóch bryłach z grafitowym dachem, ul. Młodości 70", "a white two-storey house in two blocks, the right one forward, each under a low hipped roof of graphite seamed sheet with deep eaves: grey bands under the roof and at the foot, windows of three lights half behind pale blinds; level graphite boards between piers and walls of split grey stone.",
       [22.9611862, 53.8465934], 9.1, 12.1, colors(snow, coal, WHITE, "#6d6e70", chimney="#c9603c"), 8.5, [flat([.2, 8.9, 1.6, 9.3], coal, 8.52)], b, party=False, low=[(-1, 4.58, -1, 1.38, .05)], outer=(), seen="the front", over=.02)
    # the timber house at the crossing
    teal, sap, board, line, cocoa = "#7fc4ab", "#63a890", "#eef0f0", "#c9cdd0", "#5f3c33"
    b = saddle(4.9, 13.2, 0, 2.5, 5.0, 3.05, 5.55, 3.05, 2.9, board, "#74473b", .45, (0, .3)) + gabled(4.9, 9.1, (3.05, 3.05), (2.45, 6.45), teal, "#74473b", base=2.9, over=.6, out=.55, verge=cocoa)
    F = ((0, 0), (13.2, 0))
    b += [on(F, 0, 4.9, .5 + .15 * k, .52 + .15 * k, sap, out=.02) for k in range(17) if not 1 < k * .15 < 1.05] + [on(F, 1.0, 3.9, 3.25 + .15 * k, 3.27 + .15 * k, sap, out=.02) for k in range(9)] + [on(F, t, t + .025, 3.2, min(6.2, 3.05 + 1.39 * min(t, 4.9 - t)), sap, out=.02) for k in range(1, 28) for t in [.17 * k] if not 1.0 < t < 3.9 or 3.05 + 1.39 * min(t, 4.9 - t) > 4.7 and k % 1 == 0][:12]
    b += [on(F, 4.95, 13.2, .5 + .16 * k, .525 + .16 * k, line, out=.02) for k in range(16)] + [slab(0, 4.9, -.06, 0, 3.0, 3.12, cocoa), slab(0, 4.9, -.05, 0, 1.12, 1.2, cocoa), slab(0, .1, -.04, 0, .5, 3.0, cocoa), slab(13.05, 13.2, -.04, 0, .5, 3.0, "#e2e4e4"), slab(0, 13.2, -.04, 0, 0, .5, "#b5ab98"), slab(12.7, 12.8, -.14, -.04, .3, 3.0, cocoa)]
    b += [q for t, w, y, z in ((2.7, .75, 1.45, 2.8), (8.0, .85, 1.2, 2.8), (11.3, 1.05, 1.15, 2.8)) for q in (slab(t - w / 2 - .14, t + w / 2 + .14, -.06, 0, y - .14, z + .12, cocoa), *windows([(t, w, y, z, 2 if w > .8 else 1)], WHITE, -.06), slab(t - w / 2, t + w / 2, -.13, -.11, y + (z - y) * .4, y + (z - y) * .4 + .05, WHITE))] + [slab(2.15, 2.75, -.06, 0, 4.25, 4.95, WHITE), *windows([(2.45, .45, 4.33, 4.87, 2)], WHITE, -.06), slab(2.2, 2.7, -.165, -.12, 4.58, 4.62, WHITE)]
    L = left(9.1)
    b += [on(L, 0, 9.1, .5 + .15 * k, .52 + .15 * k, sap, out=.02) for k in range(16)] + [on(L, 0, 9.1, 0, .5, "#b5ab98", out=.03)] + [q for t, w, y, z in ((6.6, .85, 1.35, 2.75), (2.9, .8, 1.35, 2.75)) for q in (on(L, t - w / 2 - .16, t + w / 2 + .16, y - .14, z + .1, cocoa, out=.05), *window_on(L, t, w, y, z, WHITE, out=.07))] + hedge(-4.6, 2.6, -3.6, .9, 0, 1.3, ("#6d9a2c", "#7faa38", "#5f8a28"))
    b += [slab(9.3, 9.8, 2.2, 2.8, 5.3, 6.3, "#a5503c", pattern="brick"), slab(5.2, 5.8, 5.0, 5.6, 4.4, 5.9, "#a5503c", pattern="brick")]
    b += [q for k in range(7) for q in net((-5.4 + 2.9 * k, -4.7 + .2 * k), (-2.55 + 2.9 * k, -4.5 + .2 * k), "#a5483a", high=1.35, gap=1.45)] + [on(((-5.6, -4.72), (15.0, -3.3)), 0, 20.6, -.2, .12, "#c9c2b0", out=.15, near=-.15)] + [q for k in range(5) for q in net((-5.4, 8.0 - 2.55 * k), (-5.4, 5.5 - 2.55 * k), "#a5483a", high=1.35, gap=1.35)] + clump(-3.4, 2.0, 1.8, 1.4, "#5f8a34", "#6d9a40") + clump(-3.4, 4.4, 1.8, 1.3, "#5f8a34", "#6d9a40") + clump(-2.6, 7.0, 2.4, 1.6, "#6d9a40", "#5f8a34")
    ml("440050196", "Drewniany dom w połowie miętowy, w połowie biały, ul. Młodości", "a low timber house at the crossing, made of two parts: at the left a gable to the street in mint-green boards, level below, upright at the edges of the gable and level again in its middle, with a small attic window; at the right a wing in white level boards; white windows in brown frames, one roof of brown ribbed sheet, two brick chimneys, mesh in red frames on a low wall.",
       [22.9602587, 53.8468945], 13.2, 9.2, colors(board, "#74473b", WHITE, "#b5ab98", chimney="#a5503c"), 2.95, [flat([5.0, 13.0, .2, 4.8], "#74473b", 2.97), flat([.2, 4.8, .2, 8.9], "#74473b", 2.97)], b, party=False, outer=(), seen="the front and, from the crossing, the left side", over=.02)


def mlodosci_odd(street):
    """The south-western side: no. 51 in September, the rest in August 2024."""
    ml, se = street("ulica Młodości", "2024-08"), street("ulica Młodości", "2024-09")
    # 51
    lime, clay, umber = "#ece8dc", "#b5583a", "#4d342c"
    b = saddle(0, 14.3, 0, 4.95, 9.9, 3.9, 9.0, 3.9, 3.4, lime, clay, .7, (.75, .75))
    for t, y, z, w in ((7.5, 4.2, 6.0, 1.15), (1.9, 3.5, 5.0, 1.7)):
        b += [body([(t - w, y), (t + w, y), (t, z)], .1, 3.0, umber), pitch(t - w - .15, y - .15, t, z + .08, -.25, 3.2, clay, .12), pitch(t, z + .08, t + w + .15, y - .15, -.25, 3.2, clay, .12), pitch(t - w - .15, y - .25, t, z - .02, -.32, -.25, umber, .2), pitch(t, z - .02, t + w + .15, y - .25, -.32, -.25, umber, .2)]
    b += [face(((0, .1), (30, .1)), [(6.75, 4.32), (8.25, 4.32), (7.5, 5.5)], WHITE, out=.04), face(((0, .1), (30, .1)), [(6.92, 4.4), (8.08, 4.4), (7.5, 5.3)], "#8fa5b0", out=.06), slab(8.6, 8.75, 5.4, 5.55, 8.4, 9.7, "#4d4a4a")]
    b += windows([(4.4, 1.7, 1.2, 2.6, 2), (11.6, 1.7, 1.2, 2.6, 2)], "#7a5a44") + [slab(6.0, 7.2, .94, 1.0, .1, 2.4, "#6d4a34"), *windows([(8.2, 1.1, 1.0, 2.5, 1)], "#7a5a44", 1.0), slab(1.2, 2.5, -.05, 0, .1, 2.4, "#6d4a34")]
    b += [q for Q in (side(14.3, 9.9), left(9.0)) for s, w, y, z in ((3.0, 1.4, 1.2, 2.6), (6.6, 1.4, 1.2, 2.6), (4.9, 1.4, 4.3, 5.7)) for q in window_on(Q, s, w, y, z, "#7a5a44")]
    b += hedge(-5.0, 10.6, -4.6, 1.1, 0, 2.55, ("#4d7a34", "#5a8a3c", "#44702e")) + hedge(10.6, 17.0, -4.4, 1.1, 0, 2.2, ("#4d7a34", "#5a8a3c", "#44702e")) + lane((7.6, -5.6), (17.2, -5.6), "iron", "#33282a", None, None, 1.75, 3.2) + [slab(-5.9, -5.4, -5.6, -5.1, 0, 2.3, "#c9a97a"), slab(-5.95, -5.35, -5.65, -5.05, 2.3, 2.45, "#d9bc90")]
    b += [face(((7.6 + 3.2 * k, -5.62), (10.7 + 3.2 * k, -5.62)), q, "#33282a", out=.04) for k in range(3) for q in ([(.1, .15), (.2, .15), (3.0, 1.5), (2.9, 1.5)], [(.1, 1.5), (2.9, .15), (3.0, .15), (.2, 1.5)])] + [on(((-9.6, -5.4), (-5.9, -5.4)), .06 + .28 * k, .11 + .28 * k, .2, 1.6 + .55 * (k / 13), "#c9a95a", out=.05) for k in range(13)] + [on(((-9.6, -5.4), (-5.9, -5.4)), .05, 3.65, y, y + .06, "#c9a95a", out=.05) for y in (.2, .7, 1.2)]
    b += [slab(1.2, 1.24, -.5, -.46, 3.2, 4.9, "#c9c9c4"), slab(1.24, 1.75, -.49, -.47, 4.1, 4.8, "#f0f0ee"), slab(1.24, 1.75, -.49, -.47, 3.6, 4.1, "#c9283a"), slab(2.2, 2.24, -.5, -.46, 3.2, 4.9, "#c9c9c4"), slab(2.24, 2.7, -.49, -.47, 3.8, 4.8, "#8fb5d5")]
    se("377719046", "Pomarańczowy dach z trójkątnymi oknami za żywopłotem, ul. Młodości 51", "a low house of which the street sees only its great roof of orange tiles, a three-cornered dormer window under dark verges and the tip of a second such gable over the entrance, rising behind a clipped wall of thuja; gates of dark crossed bars and of gilded iron scrolls. The walls below are hidden and guessed.",
       [22.9648683, 53.8448642], 14.3, 11.7, colors(lime, clay, "#7a5a44", "#b5ab98", chimney="#4d4a4a"), 3.4, [flat([.2, 14.1, 1.2, 8.7], clay, 3.42)], b, party=False, low=[(-1, 4.78, 9.02, 13, .05), (4.8, 9.5, 9.95, 13, 5.6)], outer=(), seen="the roof over the hedge", over=.02)
    # the unfinished house of blocks
    block, mortar, sheet_, soot = "#b9b8b2", "#96958e", "#93463c", "#3a3432"
    b = saddle(0, 10.0, 0, 4.75, 9.45, 4.45, 8.6, 4.45, 4.0, block, sheet_, .3, (.12, .12)) + seams(-.1, 3.1, -.25, 4.6, 4.3, 8.45, "#7d3a32", .35) + [slab(3.1, 9.2, .0, 4.0, 4.4, 6.75, block), sheet(3.0, 9.3, 0, 4.2, 6.75, 8.0, sheet_, over=.15)]
    Q = ((0, 0), (10, 0))
    b += joints(Q, 0, 10, [.95 + .25 * k for k in range(12)], mortar, .015, .02) + [on(Q, .1 + .6 * k + .3 * (j % 2), .125 + .6 * k + .3 * (j % 2), .95 + .25 * j, 1.2 + .25 * j, mortar, out=.015) for j in range(12) for k in range(16)] + joints(Q, 3.1, 9.2, [4.7 + .25 * k for k in range(8)], mortar, .015, .02)
    b += [slab(1.1, 9.0, -.03, 0, 3.95, 4.2, "#b5704a", pattern="brick"), slab(0, 10, -.05, 0, 0, .75, "#a09f98"), slab(-.05, 10.05, -.06, 0, .72, .9, "#8a8984")] + windows([(2.05, 1.4, 2.55, 3.9, 2)], "#c9cbcc") + [slab(1.25, 2.85, -.08, 0, 2.42, 2.52, "#b5704a"), slab(3.6, 4.8, -.03, 0, 5.0, 6.3, soot), slab(6.4, 7.8, -.03, 0, 5.0, 6.3, soot), slab(5.2, 6.6, -.03, 0, 2.5, 3.9, soot), slab(7.6, 9.0, -.03, 0, 2.5, 3.9, soot), slab(2.9, 3.6, 3.6, 4.2, 7.4, 9.0, soot)]
    L = left(9.5)
    b += joints(L, 0, 9.5, [.95 + .25 * k for k in range(13)], mortar, .015, .02) + [on(L, s, s + 1.3, y, y + 1.3, soot, out=.03) for s in (2.2, 6.0) for y in (2.55, 5.0)] + [on(side(10, 9.4), s, s + 1.3, 2.55, 3.85, soot, out=.03) for s in (2.2, 6.0)] + leaves(-.2, .9, .3, 5.4, -.12, ("#5f8038", "#6d8c44", "#7a9a4c"))
    b += spruce(6.2, -3.4, 3.4, 11.4, "#3f5c34") + spruce(8.9, -3.0, 3.6, 12.2, "#36522e") + clump(-4.6, -5.0, 3.4, 2.2, "#6d8c44", "#7a9a4c") + clump(-1.4, -5.2, 3.0, 2.4, "#7a9a4c", "#8aa45c") + clump(11.8, -4.0, 4.4, 4.4, "#5f7f38", "#6d8c44") + hedge(-6.4, 4.4, -7.2, .9, 0, 1.6, ("#5f8a30", "#7a8c3a", "#a5603c")) + net((4.4, -7.2), (13.6, -7.2), "#9a9d9f", high=1.4, gap=2.5) + leaves(4.6, 12.0, .5, 1.5, -7.25, ("#5f8a30", "#7a8c3a", "#a5603c"))
    ml("440049863", "Niedokończony dom z bloczków za świerkami, ul. Młodości", "a house left for years as bare grey blocks with rows of orange brick over its openings: a steep roof of rust-red sheet, a broad flat dormer whose windows are empty holes, one glazed window at the left, ivy at the corner; two tall spruces before it and a mesh fence lost in wild vine.",
       [22.9624644, 53.8457735], 10.0, 9.5, colors(block, sheet_, "#c9cbcc", "#a09f98", chimney=soot), 4.0, [flat([.2, 9.8, .2, 9.2], soot, 4.02)], b, party=False, outer=(), seen="the left half of the front; the right half is behind the spruces", over=.02)
    # 61
    straw, peach, tawny, pewter = "#d9c9a5", "#d9a878", "#7a5a48", "#6d7a85"
    b = saddle(0, 7.4, 2.0, 6.7, 10.7, 6.95, 10.0, 7.5, 6.5, straw, pewter, .45, (.6, 0)) + saddle(7.4, 14.7, 2.0, 6.7, 10.7, 6.95, 10.0, 7.5, 6.5, peach, tawny, .45, (0, .6)) + solar(.6, 6.8, 2.6, 6.0, 7.4, 9.6, 7, 2)
    b += [slab(3.1, 7.4, 0, 2.0, 0, 3.3, straw), slab(7.4, 11.6, 0, 2.0, 0, 3.3, peach), slab(-.3, 15.0, -.55, 2.0, 3.3, 3.5, "#c9bfae"), slab(7.4, 14.7, 1.97, 2.0, 0, 6.5, peach), sheet(-.5, 15.2, -.7, 2.0, 5.65, 6.25, "#4a3f3c", over=.0, thick=.08), slab(7.36, 7.44, -.55, 2.0, 3.5, 5.7, "#c9b592")]
    b += fins(-.25, 7.3, -.5, 3.5, .95, "iron", "#33302e", ends=2.3) + fins(7.5, 14.95, -.5, 3.5, .95, "iron", "#4d3a34", ends=2.3) + [slab(t, t + .05, -.55, -.5, 3.5, 5.75, "#4a3f3c") for t in (-.25, 2.4, 5.0, 9.4, 12.0, 14.9)]
    b += windows([(1.5, 2.0, 3.7, 5.55, 2), (5.0, 2.0, 3.7, 5.55, 3), (9.0, 1.4, 3.7, 5.5, 2), (12.4, 1.5, 3.7, 5.5, 2), (9.1, .7, 6.05, 6.55, 1), (12.2, .7, 6.05, 6.55, 1), (1.3, 1.9, 1.5, 3.0, 2), (13.1, 1.4, 1.5, 3.0, 2)], WHITE, 1.97) + windows([(5.0, 2.8, 1.75, 3.05, 3), (9.6, 1.6, 1.75, 3.05, 2)], WHITE) + pots(8.0, 14.4, -.6, 4.1, 6, "#5a8a34", "#6d9a40") + [slab(-.75, -.2, -.5, -.45, 5.25, 5.3, "#4a3f3c")] + dish(-.75, .6, 5.3, .5, None, "#c9cbcc")
    R, L = ((14.7, 2.0), (14.7, 10.7)), ((0, 10.8), (0, 2.0))
    b += [q for Q in (R, L) for s, w, y, z in ((4.6, 1.0, 6.4, 7.6), (2.6, 1.2, 3.8, 5.2), (6.4, 1.2, 3.8, 5.2), (5.0, 1.2, 1.5, 2.8)) for q in window_on(Q, s, w, y, z, WHITE)] + [slab(6.9, 7.5, 6.0, 6.7, 9.6, 10.9, "#a56048", pattern="brick"), slab(10.4, 11.2, 7.0, 7.7, 9.4, 10.5, "#4a3a36")]
    b += [q for t, w, y in ((8.2, 2.5, 4.0), (10.8, 1.8, 3.4), (13.2, 2.4, 4.0), (-5.0, 1.8, 3.8), (-2.8, 2.0, 3.4)) for q in hedge(t - w / 2, t + w / 2, -3.2, w, 0, y, ("#4d7a34", "#5a863c", "#446b2c"))] + clump(5.0, -3.6, 2.2, 2.0, "#b5562c", "#8a9a34") + clump(5.6, -4.6, 1.8, 1.5, "#c9a83c", "#a5b03c") + clump(2.0, -4.4, 2.0, 1.4, "#c9b84a", "#8aa040") + clump(3.0, -2.4, 1.6, 1.8, "#3f5c34", "#4a6a3c")
    b += lane((-7.0, -5.6), (6.6, -5.6), "iron", "#2c2c2e", None, ("#a55a48", .3), 1.5, 3.4) + lane((6.7, -5.6), (15.0, -5.6), "iron", "#6d3a30", "#6d3a30", ("#a55a48", .3), 1.5, 2.8, wide=.14) + lane((15.2, -5.6), (19.6, -5.6), "iron", "#6d3a30", "#a5503c", None, 1.4, 4.4, wide=.5)
    ml("440049673", "Bliźniak z jednym długim balkonem i zielonymi słupami tui, ul. Młodości 61", "a pair of family houses joined by one balcony that runs across both under a thin roof on posts: the left half straw-coloured under dark panels, the right apricot under brown tiles with two small attic windows and baskets of ferns on its railing; thujas clipped to thick green blocks, waved iron on a red footing.",
       [22.9621868, 53.8459065], 14.7, 13.4, colors(straw, tawny, WHITE, "#b5a58c", chimney="#a56048"), 6.5, [flat([.2, 14.5, 2.2, 10.5], tawny, 6.52)], b, party=False, low=[(-1, 16, -1, 1.98, .05), (-1, 16, 10.75, 14, 6.2)], outer=(), seen="the front and the right side", over=.02)
    # 63
    dun, shade, blush = "#aaa190", "#8d8576", "#d5baa5"
    b = hipped(0, 8.9, 0, 8.1, 8.0, 8.8, "#6d6e6a", over=.4) + [slab(-.35, 9.25, -.35, 8.45, 7.85, 7.95, "#5a5a56")] + windows([(2.0, 1.6, 4.9, 6.55, 2), (5.55, 1.6, 4.9, 6.6, 2), (5.6, 1.6, 1.9, 3.5, 2)], WHITE) + [slab(.45, 3.85, 0, 1.25, 3.6, 7.85, dun), slab(.45, 3.85, 1.15, 1.2, .9, 3.6, blush), slab(.45, 3.85, -.1, 1.2, .7, .9, shade), *windows([(2.3, 1.8, 1.0, 3.05, 3)], WHITE, 1.15), *fins(.5, 3.8, .02, .9, .9, "iron", "#5a3a34"), slab(0, 8.9, -.03, 0, 0, .7, shade), slab(8.75, 8.85, -.1, 0, .1, 7.8, "#5a5a56"), slab(.05, .15, -.1, 0, .1, 7.8, "#5a5a56")]
    L = left(8.1)
    b += [on(L, 0, 8.1, .7, 7.85, blush, out=.02)] + [q for s, w, y, z in ((5.0, 1.6, 4.9, 6.5), (5.0, 1.3, 1.9, 3.3)) for q in window_on(L, s, w, y, z, WHITE)] + [q for s, w, y, z in ((2.6, 1.2, 4.9, 6.5), (6.0, 1.2, 4.9, 6.5), (4.4, 1.2, 1.9, 3.4)) for q in window_on(side(8.9, 8.1), s, w, y, z, WHITE)] + [slab(3.4, 4.8, 3.6, 4.4, 8.5, 9.4, "#a5563f", pattern="brick")]
    b += lane((-1.4, -5.2), (4.0, -5.2), "pales", "#4d302a", "#a5503c", ("#6d6a64", .2), 1.45, 5.4, wide=.5) + lane((4.0, -5.2), (9.2, -5.2), "pales", "#4d302a", "#a5503c", ("#6d6a64", .2), 1.45, 5.2, wide=.5) + lane((9.2, -5.2), (14.6, -5.2), "pales", "#4d302a", "#a5503c", ("#6d6a64", .2), 1.45, 5.2, wide=.5) + lane((-3.2, -5.2), (-1.6, -5.2), "pales", "#4d302a", "#a5503c", None, 1.45, 1.6, wide=.5)
    b += [q for k in range(7) for q in clump(-.2 + 1.4 * k, -4.2, 1.5, 1.05, "#4d7a30", "#5a8a38")] + clump(2.0, -2.4, 2.8, 1.9, "#5f7f50", "#6d8c5c") + hedge(4.4, 8.6, -1.8, 1.1, 0, 1.6, ("#4d6d34", "#5a7a3c", "#42602c")) + clump(-.6, -2.2, 1.8, 1.4, "#b5a83c", "#a59a34") + clump(9.8, -3.0, 2.6, 1.8, "#5a7a3c", "#6d8c48") + tree(12.4, -3.6, 4.2, .8, 4.2, ("#5f7f5c", "#6d8c68", "#527250"))
    ml("440050222", "Szara kostka z wnęką wejściową, ul. Młodości 63", "a two-storey cube in weathered grey-brown rough render under an almost flat roof: tall white windows, the entrance wall drawn back into a recess behind an iron railing, a pinkish left side; round clipped bushes behind brown pales and stout red brick piers.",
       [22.9619368, 53.8460142], 8.9, 10.6, colors(dun, "#6d6e6a", WHITE, shade, chimney="#a5563f"), 7.85, [flat([.2, 8.7, .2, 7.9], "#5a5a56", 7.87)], b, party=False, low=[(.45, 3.85, -.1, 1.2, .72), (-1, 10, 8.12, 11, 6.2)], outer=(), seen="the front and the left side", over=.02)
    # 65
    iron, ribbed_, frame, base = "#a5a8ab", "#7d3f36", "#d9d8c8", "#8d8d8c"
    b = saddle(0, 2.3, 0, 7.0, 12.4, 7.6, 13.05, 8.9, 7.0, iron, ribbed_, .5, (.3, 0)) + [sheet(2.3, 9.42, 1.0, 7.0, 8.38, 13.05, ribbed_, over=0, thick=.14), sheet(2.3, 9.42, 7.0, 12.8, 13.05, 8.6, ribbed_, over=0, thick=.14)] + saddle(9.3, 13.2, 1.3, 7.0, 12.4, 7.9, 13.0, 8.9, 7.0, iron, ribbed_, .6, (0, .5)) + gablet(2.0, 9.3, -.02, 6.6, 7.0, 8.1, 11.5, iron, ribbed_, over=.45, out=.35, soffit="#6d4a40")
    b += windows([(3.8, 1.15, 6.75, 8.2, 1), (7.1, 1.95, 6.75, 8.3, 3), (3.8, 1.15, 4.1, 5.5, 1), (7.1, 1.95, 4.05, 5.5, 3), (3.8, 1.15, 1.4, 2.8, 1), (7.1, 1.95, 1.4, 2.8, 3), (5.7, .95, 8.95, 9.85, 1)], frame, -.02) + [slab(3.25, 4.35, -.075, -.07, y, y + 1.4, "#5f7fb5") for y in (6.78, 4.12)] + [slab(6.2, 8.0, -.075, -.07, y, y + 1.4, "#5f7fb5") for y in (6.8, 4.08)] + [slab(0, 9.3, -.015, 0, y, y + .05, "#c9cacb") for y in (3.25, 6.0)]
    b += [arch(.5, 2.1, .9, 3.0, "#c9c4b4", 0, .03), arch(.7, 1.9, .9, 2.85, "#7a4a2c", -.03, .03), slab(.2, 2.4, -1.0, 0, 0, .9, "#a5a4a0"), *steps(.4, 2.2, -3.2, -1.0, .9, 6, "#b5b3ad", "#33353a"), *(slab(1.3 + 1.2 * c - .06, 1.3 + 1.2 * c + .06, -.9, -.05, 2.35 + 1.0 * s, 2.45 + 1.0 * s, "#3a3432") for c, s in ((-1, 0), (-.8, .55), (-.4, .85), (0, .95), (.4, .85), (.8, .55), (1, 0))), slab(-.02, .1, -.1, 0, .1, 7.5, "#4a3f3c")]
    b += windows([(11.2, 2.1, 3.6, 5.7, 3)], frame, 1.3) + deck(9.35, 13.1, 3.45, .1, 1.3, "iron", "#33353a", "#b5b3ad") + [slab(5.0, 5.7, 2.4, 3.2, 10.6, 13.2, "#8a4a3c", pattern="brick"), slab(0, 9.3, -.03, 0, 0, .9, base)] + windows([(11.2, 1.8, 6.1, 7.0, 2), (11.2, 1.6, 1.3, 2.7, 2)], frame, 1.3)
    b += [q for Q in (left(12.4), ((13.2, 1.3), (13.2, 12.4))) for s, w, y, z in ((4.0, 1.4, 4.1, 5.5), (8.4, 1.4, 4.1, 5.5), (4.0, 1.4, 6.8, 8.2), (8.4, 1.4, 6.8, 8.2)) for q in window_on(Q, s, w, y, z, frame)]
    b += [q for k in range(13) for q in cypress(3.4 + 1.1 * k, -4.4 - .02 * k, 1.4, 3.3 + .35 * (k * 3 % 4), ("#4a7530", "#568438", "#406829"))] + lane((-4.6, -5.6), (.0, -5.6), "pales", "#26262a", "#26262a", None, 1.5, 4.6, wide=.2) + lane((.2, -5.6), (2.2, -5.6), "pales", "#26262a", "#26262a", None, 1.5, 2.0, wide=.2) + lane((2.4, -5.6), (17.6, -5.6), "pales", "#26262a", None, ("#a5503c", .35), 1.5, 3.0) + clump(-1.6, -3.0, 1.6, 2.0, "#6d8c44", "#8a9a4c")
    ml("440049995", "Szary dom z wielkim szczytem i łukowym wejściem, ul. Młodości 65", "a tall house in grey rough render: a broad gable of three storeys with cream-framed windows behind blue curtains, lower down at the left an arched doorway over a flight of steps, at the right a part drawn back with a balcony of black iron under the brown-red roof; black pales on red brick behind a thick row of thujas.",
       [22.9615389, 53.8461053], 13.2, 12.4, colors(iron, ribbed_, frame, base, chimney="#8a4a3c"), 7.0, [flat([.2, 13.0, 1.5, 12.2], ribbed_, 7.02)], b, party=False, low=[(9.32, 14, -1, 1.28, .05)], outer=(), seen="the front and the edge of the left side", over=.02)
    # 67
    milk, slate, cedar = "#e9e8ec", "#33373b", "#8a5238"
    b = saddle(0, 10.1, 2.3, 6.5, 10.5, 3.2, 7.2, 3.2, 2.9, milk, slate, .55, (.35, .35)) + [body([(3.2, 5.45), (6.9, 5.45), (5.05, 7.1)], .0, 6.0, milk), pitch(2.45, 4.75, 5.05, 7.15, -.35, 6.4, slate, .15), pitch(5.05, 7.15, 7.65, 4.75, -.35, 6.4, slate, .15), pitch(2.45, 4.6, 5.05, 7.0, -.42, -.35, slate, .26), pitch(5.05, 7.0, 7.65, 4.6, -.42, -.35, slate, .26)]
    b += [slab(3.2, 6.9, 1.4, 3.6, 2.9, 5.5, "#d9d3cf"), *windows([(5.0, 1.9, 3.1, 5.05, 3)], WHITE, 1.4), slab(3.1, 7.0, -.12, 1.4, 2.85, 3.05, cedar), *(slab(t, t + .2, -.05, .15, 3.05, 5.5, cedar) for t in (3.2, 6.7)), *(slab(3.2, 6.9, -.1, -.06, 3.15 + .19 * k, 3.25 + .19 * k, "#3a3e44") for k in range(5)), *(slab(t, t + .05, -.12, -.06, 3.05, 4.1, "#3a3e44") for t in (3.2, 5.02, 6.85)), *(slab(3.2 if t < 5 else 6.85, 3.25 if t < 5 else 6.9, -.05, 1.35, 3.15 + .19 * k, 3.25 + .19 * k, "#3a3e44") for t in (3, 7) for k in range(5)), *pots(4.3, 5.9, -.18, 4.0, 2, "#d5382c", "#5a8a34")]
    b += [q for t, w, y, z, d in ((5.0, 1.1, 1.45, 2.75, 0.0), (1.65, 1.15, 1.4, 2.65, 2.3), (8.5, 1.1, 1.4, 2.65, 2.3)) for q in (slab(t - w / 2 - .17, t + w / 2 + .17, d - .04, d, y - .1, z + .17, WHITE), slab(t - .12, t + .12, d - .07, d - .04, z + .02, z + .22, WHITE), *windows([(t, w, y, z, 2 if d else 1)], WHITE, d - .04))] + [slab(3.2, 6.9, -.03, 0, 0, .5, "#77787a"), slab(0, 3.2, 2.27, 2.3, 0, .5, "#77787a"), slab(6.9, 10.1, 2.27, 2.3, 0, .5, "#77787a"), slab(.02, .12, 2.1, 2.2, .1, 2.9, "#3a3e44"), slab(9.98, 10.08, 2.1, 2.2, .1, 2.9, "#3a3e44")]
    b += [q for Q in (((0, 10.5), (0, 2.3)), ((10.1, 2.4), (10.1, 10.5))) for s, w, y, z in ((2.2, 1.2, 1.4, 2.65), (6.0, 1.2, 1.4, 2.65), (4.1, 1.3, 3.7, 5.1)) for q in window_on(Q, s, w, y, z, WHITE)] + [slab(3.2, 3.7, 7.4, 8.0, 6.4, 7.7, slate)]
    b += [q for k in range(15) for q in cypress(-6.6 + 1.05 * k, -4.4, .85, 1.75 + .15 * (k * 2 % 3), ("#3f7030", "#4a7d38", "#36632a"))] + [q for k in range(6) for q in cypress(8.8 + .5 * k, -3.6 + 1.3 * k, .8, 1.8, ("#3f7030", "#4a7d38", "#36632a"))] + lane((-9.0, -5.2), (8.6, -5.2), "pales", "#2c2a2c", None, ("#a5503c", .25), 1.35, 2.9) + lane((8.8, -5.2), (13.2, -5.0), "iron", "#2c2a2c", "#2c2a2c", None, 1.4, 2.2, wide=.14)
    ml("440050132", "Mały dom z balkonem pod szczytem i sznurem tui, ul. Młodości 67", "a small white house under shining graphite tiles: from its middle a bay comes forward and carries a sheltered balcony between two brown posts under a gable of its own, with black level rails and two baskets of red flowers; white shutters behind the panes, keystones over the windows, a string of small thujas along black iron.",
       [22.9610054, 53.8464101], 10.1, 10.5, colors(milk, slate, WHITE, "#77787a", chimney=slate), 2.9, [flat([.2, 9.9, 2.5, 10.3], slate, 2.92)], b, party=False, low=[(-1, 3.18, -1, 2.28, .05), (6.92, 11, -1, 2.28, .05)], outer=(), seen="the front", over=.02)
    # 69a
    chalk, night, teak = "#efeeea", "#2c2e30", "#4d2a28"
    b = saddle(0, 13.5, 0, 5.45, 11.0, 4.85, 10.95, 4.85, 4.4, chalk, night, .45, (.35, .35))
    slope = lambda d: 4.85 + d * 6.1 / 5.45                                    # noqa: E731
    for t, w in ((3.2, 2.3), (10.9, 2.7)):
        b += [slab(t - w / 2 - .1, t + w / 2 + .1, -.1, .9, 4.35, 5.75, night), *(slab(t - w / 2 + w / 3 * k + .05, t - w / 2 + w / 3 * (k + 1) - .05, -.13, -.1, 4.5, 5.6, "#4a6db0") for k in range(3)), *tiled(t - w / 3, t + w / 3, .8, slope(.8) + .16, 2.1, slope(2.1) + .16, 3, "#c5d0d8", w / 3 - .12)]
    b += tiled(6.4, 7.5, 1.5, slope(1.5) + .06, 2.5, slope(2.5) + .06, 2, "#c5d0d8", .85) + tiled(5.6, 7.4, 3.2, slope(3.2) + .06, 4.1, slope(4.1) + .06, 3, "#b5c2cc", .75) + tiled(2.6, 2.6, 3.0, slope(3.0) + .06, 3.6, slope(3.6) + .06, 1, "#b5c2cc", .8) + tiled(12.0, 12.0, 3.4, slope(3.4) + .06, 4.0, slope(4.0) + .06, 1, "#b5c2cc", .8)
    b += [slab(1.9, 3.9, -.04, 0, 1.35, 3.0, teak), slab(3.0, 3.8, -.06, -.04, 1.45, 2.4, "#5a6a72"), slab(3.36, 3.42, -.08, -.06, 1.45, 2.4, WHITE), slab(1.8, 4.0, -.12, 0, 1.25, 1.35, "#8d8f90"), slab(6.25, 6.95, -.04, 0, 1.25, 3.0, "#3a2c2c"), slab(7.7, 8.1, -.2, 0, 1.2, 1.75, "#26262a"), slab(8.4, 11.7, -.05, 0, .1, 2.7, teak), *(slab(8.45 + .22 * k, 8.47 + .22 * k, -.06, -.05, .15, 2.65, "#3a1f1e") for k in range(1, 15)), slab(4.3, 4.42, -.12, 0, .1, 4.6, night), slab(12.3, 12.42, -.12, 0, .1, 4.6, night), slab(.0, .12, -.12, 0, .1, 4.6, night)]
    b += [slab(5.4, 6.7, 4.6, 5.5, 10.2, 11.9, "#8a3f34", pattern="brick"), slab(1.9, 2.4, 5.0, 5.5, 10.2, 11.4, "#8a3f34", pattern="brick")] + [q for s, w, y, z in ((3.0, 1.2, 1.3, 2.8), (7.6, 1.2, 1.3, 2.8), (5.5, 1.6, 5.2, 6.8)) for q in window_on(side(13.5, 11), s, w, y, z, teak)]
    b += [slab(-4.4, -.02, .5, 9.0, 0, 4.05, "#bfbdb7"), pitch(-4.6, 4.0, -.02, 4.45, .35, 9.2, "#77756f", .12)] + [slab(-4.4, -.02, .48, .5, .25 * k, .25 * k + .02, "#96948d") for k in range(1, 16)] + windows([(-3.0, .95, 1.4, 2.9, 1), (-1.5, .95, 1.4, 2.9, 1)], WHITE, .5) + [slab(-3.7, -.8, .46, .48, 2.95, 3.2, "#8d8a83")]
    b += clump(4.4, -2.6, 1.6, 1.2, "#8a9a5c", "#d5d8c8") + clump(6.0, -1.8, 1.4, 1.0, "#6d8c3c", "#7a9a48") + clump(1.0, -2.0, 1.6, .8, "#7a9a48", "#6d8c3c") + [slab(-7.6, -6.4, -4.0, -2.4, .1, 1.1, "#26282a"), slab(-6.2, -4.8, -4.0, -2.4, .1, 1.1, "#26282a")]
    ml("440049887", "Biały dom z niebieskimi szybami w okapie, ul. Młodości 69a", "a white house under steep shining black tiles: two strips of blue panes stand in the eave and run on up the slope as roof windows, more of them higher up, a dark red garage door, rough weeds before it; at the left an annex of bare blocks with two white windows, still unfinished.",
       [22.9605612, 53.8465963], 13.5, 11.0, colors(chalk, night, teak, "#dddcd6", chimney="#8a3f34"), 4.4, [flat([.2, 13.3, .2, 10.8], night, 4.42)], b, party=False, outer=(), seen="the front and the edge of the right side", over=.02)


DATES.update({
    "1106005644": (2014, 2018, "low pair of houses under one tiled roof"),
    "439610013": (1980, 2000, "workshop of white blocks"),
    "439610025": (1985, 1998, "end house of a row with a blind wall"),
    "439609856": (1998, 2010, "house with a round bay under a double gable"),
    "439610418": (1985, 1998, "half of a pair with a steep gable over its balconies"),
    "439609974": (1985, 1998, "house with loggias, clad again in black sheet"),
    "439609578": (1985, 1998, "half of a pair under one unequal gable"),
    "439610143": (1985, 1998, "half of a pair under one unequal gable"),
    "439610235": (1985, 1998, "half of a pair with a steep gable over its balcony"),
    "439610302": (1985, 1998, "half of a pair with a steep gable over its balconies"),
    "439610196": (1985, 1998, "three-storey house with timber balconies"),
    "439610055": (1985, 1998, "half of a three-storey pair, never rendered"),
    "439610170": (1985, 1998, "half of a three-storey pair"),
    "439610159": (1985, 1998, "half of a pair under a hipped roof, clad again later"),
    "439610234": (1985, 1998, "half of a pair under a hipped roof"),
    "439610520": (1985, 1998, "half of a pair with a gable over its left side"),
    "439610091": (1985, 1998, "half of a three-storey pair with timber-roofed balconies"),
})


def half_hip(w, d0, d1, eave, ridge, color, *, over=.5, thick=.14):
    """The roof of the left half of a pair: a ridge along the street, hipped at the free end t = 0 and cut off at the party wall t = w."""
    m, run = (d0 + d1) / 2, (d1 - d0) / 2
    lo = eave - (ridge - eave) / run * over
    loft = lambda axis, rect, a, b, y0, y1: dict(shape="loft", axis=axis, rect_m=[round(v, 3) for v in rect], from_m=round(min(y0, y1), 3), to_m=round(max(y0, y1) + thick, 3), ends_m=[[round(a[0], 3), round(a[1], 3), round(y0, 3), round(y0 + thick, 3)], [round(b[0], 3), round(b[1], 3), round(y1, 3), round(y1 + thick, 3)]], color=color, top=color)  # noqa: E731
    f, k = (-over, w), (run, w)
    return [loft("d", (-over, w, d0 - over, m), f, k, lo, ridge), loft("d", (-over, w, m, d1 + over), k, f, ridge, lo), loft("t", (-over, run, d0 - over, d1 + over), (d0 - over, d1 + over), (m - .02, m + .02), lo, ridge)]


def cut_field(t0, t1, y0, y1, color, d=0.0, out=.03, cut=.35):
    """A painted field with its corners cut off."""
    return face(((0, d), (30, d)), [(t0 + cut, y0), (t1 - cut, y0), (t1, y0 + cut), (t1, y1 - cut), (t1 - cut, y1), (t0 + cut, y1), (t0, y1 - cut), (t0, y0 + cut)], color, out=out)


def jabloniowa_east(street):
    """The eastern side, August 2024."""
    ja = street("ulica Jabłoniowa", "2024-08")
    # 4a
    cream, brick, oak, jet, sandst = "#ecdfb8", "#a5483c", "#a5602f", "#232426", "#c9a27a"
    b = gabled(9.8, 6.8, (7.35, 7.35), (4.9, 10.7), cream, brick, base=6.5, over=1.0, out=1.0, back=1.0, verge="#7a4a3a") + [slab(0, .9, -.02, 0, 0, 7.6, "#efe6cc")]
    b += [pitch(1.2, 7.35, 4.05, 9.95, -1.9, 1.2, brick, .12), pitch(4.05, 9.95, 6.9, 7.35, -1.9, 1.2, brick, .12), pitch(1.2, 7.23, 4.05, 9.83, -1.95, -1.9, "#7a4a3a", .22), pitch(4.05, 9.83, 6.9, 7.23, -1.95, -1.9, "#7a4a3a", .22), pitch(2.4, 7.75, 4.05, 9.2, -1.85, -1.7, "#5f7fa5", .12), pitch(4.05, 9.2, 5.7, 7.75, -1.85, -1.7, "#5f7fa5", .12)]
    plan = [[1.9, .02], [2.7, -1.0], [5.1, -1.0], [5.9, .02]]
    b += [dict(shape="prism", rect_m=[1.9, 5.9, -1.0, .02], plan_m=plan, from_m=3.3, to_m=6.2, color=cream, top=cream), dict(shape="prism", rect_m=[1.7, 6.1, -1.25, .02], plan_m=[[1.7, .02], [2.6, -1.25], [5.2, -1.25], [6.1, .02]], from_m=6.2, to_m=6.4, color="#d9cba8", top="#d9cba8")]
    A, M, C = ((1.9, 0), (2.7, -1.0)), ((2.7, -1.0), (5.1, -1.0)), ((5.1, -1.0), (5.9, 0))
    b += window_on(A, .64, .7, 4.0, 5.55, oak, across=1) + window_on(M, 1.2, 1.3, 4.0, 5.65, oak, across=1) + window_on(C, .64, .7, 4.0, 5.55, oak, across=1)
    b += [on(((1.75, 0), (2.62, -1.2)), .3 * k, .3 * k + .035, 6.4, 7.35, jet, out=.02) for k in range(5)] + [on(((2.62, -1.2), (5.18, -1.2)), .22 * k, .22 * k + .035, 6.4, 7.35, jet, out=.02) for k in range(12)] + [on(((5.18, -1.2), (6.05, 0)), .3 * k, .3 * k + .035, 6.4, 7.35, jet, out=.02) for k in range(5)] + [on(Q, 0, z, 7.32, 7.4, jet, out=.04) for Q, z in ((((1.75, 0), (2.62, -1.2)), 1.48), (((2.62, -1.2), (5.18, -1.2)), 2.56), (((5.18, -1.2), (6.05, 0)), 1.48))]
    b += pots(2.0, 5.8, -1.25, 7.3, 7, "#c8302c", "#5a8a34") + windows([(3.9, 1.7, 6.4, 8.4, 2), (7.6, 1.1, 7.0, 8.2, 2), (7.6, 2.3, 4.15, 5.5, 3)], oak) + [slab(6.4, 8.8, -.05, 0, .05, 2.75, "#a5602f"), *(slab(6.4, 8.8, -.06, -.05, .53 * k, .53 * k + .03, "#7a4522") for k in range(1, 5))]
    b += [slab(1.9, 5.9, -.04, 0, .35, 3.3, sandst, pattern="brick"), slab(3.3, 4.6, -.08, -.04, .4, 2.8, "#8f4a24"), slab(3.5, 3.7, -.1, -.08, .8, 2.5, "#c9cbc4"), slab(4.2, 4.4, -.1, -.08, .8, 2.5, "#c9cbc4"), *(slab(t - .13, t + .13, -.95, -.69, .35, 3.3, "#f2f0e8", shape="column") for t in (2.4, 5.4))] + [slab(1.7 - .3 * k, 6.1 + .2 * k, -1.2 - .35 * k, 0, 0, .35 - .12 * k, "#b0604a") for k in range(3)] + [slab(5.92, 6.05, -.1, 0, .1, 7.6, "#5a3a34"), slab(1.72, 1.84, -.1, 0, .1, 7.6, "#5a3a34")]
    b += flank(side(9.8, 6.8), 3.9, 6.1, 1.7, 6.6, 8.6, 9.3, cream, brick) + flank(left(6.8), .7, 2.9, 1.7, 6.6, 8.6, 9.3, cream, brick) + [q for Q in (left(6.8), side(9.8, 6.8)) for s in (1.8, 5.0) for y in (1.4, 4.2) for q in window_on(Q, s, 1.2, y, y + 1.4, oak)]
    b += lane((-3.4, -3.4), (-1.0, -5.2), "iron", jet, jet, ("#a5503f", .5), 1.75, 3, wide=.2) + lane((-1.0, -5.2), (2.8, -5.2), "iron", jet, jet, ("#a5503f", .5), 1.75, 3.6, wide=.2) + lane((2.9, -5.2), (4.7, -5.2), "iron", jet, jet, None, 1.75, 1.8, wide=.2) + lane((4.8, -5.2), (6.6, -5.2), "iron", jet, jet, ("#a5503f", .5), 1.75, 1.8, wide=.2) + lane((6.7, -5.2), (10.8, -5.2), "iron", jet, jet, None, 1.75, 4, wide=.2) + lane((11.0, -5.2), (17, -5.2), "iron", jet, jet, ("#a5503f", .4), 1.75, 3.0, wide=.2)
    b += clump(-.8, -2.6, 2.4, 2.2, "#6d8c3c", "#8aa04a") + clump(.8, -3.8, 1.8, 1.6, "#7a9a3c", "#c9b04a") + clump(-1.6, -4.2, 1.8, 1.2, "#8aa04a", "#c84a5a") + hedge(10.6, 13.0, 1.5, 1.0, 0, 3.0, ("#4d7a2c", "#5a8a34", "#446b28"))
    ja("439609856", "Dom z wykuszem i balkonem pełnym pelargonii, ul. Jabłoniowa 4a", "a cream house on the corner under a red gable: a three-sided bay on two white columns stands over the entrance steps and carries a round balcony of black iron lined with red geraniums, over it a second smaller gable with a blue truss; orange-brown window frames and garage door, stone-coloured facing at the door, waved black iron on a red footing.",
       [22.9629342, 53.8497025], 9.8, 6.8, colors(cream, brick, oak, "#b5a588"), 6.5, [flat([.2, 9.6, .2, 6.6], brick, 6.52)], b, party=False, outer=(), seen="the front and the edges of both sides", over=.02)
    # 6
    latte, ink, umber = "#d5c3a5", "#33383b", "#3a2926"
    b = flip(spike(8.0, 4.3, 1.0, 9.8, (8.6, 4.9, 10.8, 8.6), (5.9, 11.3), latte, "#dbcbb0", ink, "#5a4038", k=1.25, out=1.5, foot=.3), 8.0)
    b += windows([(6.0, 1.7, 6.3, 7.9, 2), (6.0, 1.7, 3.5, 5.0, 2), (6.0, 1.4, .8, 1.8, 2)], umber) + [slab(5.2, 5.95, -.12, -.1, 6.38, 7.82, "#4d8f86")] + windows([(1.9, 2.3, 5.75, 7.7, 3), (1.9, 2.3, 3.05, 4.85, 3), (2.1, .95, 8.4, 9.1, 1)], umber, 1.0)
    b += deck(-.05, 3.72, 5.55, -.4, 1.0, "boards", umber, "#c9b99a") + deck(-.05, 3.72, 2.85, -.4, 1.0, "boards", umber, "#c9b99a") + [slab(0, 3.7, .9, 1.0, 0, 2.7, "#8a5240", pattern="brick"), slab(.8, 3.4, .86, .9, .05, 2.4, "#3a2a26"), *(slab(.85 + .32 * k, .87 + .32 * k, .85, .86, .1, 2.35, "#241a18") for k in range(1, 8)), slab(3.68, 3.8, -.1, 0, .1, 8.5, ink), slab(7.4, 7.85, 3.6, 4.4, 10.0, 11.7, "#3d4a5a"), slab(6.8, 7.3, 3.6, 4.4, 10.0, 11.6, "#a5503c", pattern="brick")]
    b += [q for s, y in ((4.0, 3.4), (7.0, 3.4), (4.0, 6.0), (7.0, 6.0)) for q in window_on(left(8.8), s, 1.1, y, y + 1.3, umber)]
    b += lane((-7.8, -6.2), (-2.2, -6.0), "iron", "#2a2624", "#5a3a30", None, 1.5, 5.6, wide=.25) + lane((-1.4, -5.6), (1.8, -6.2), "iron", "#2a2624", "#3a2a26", None, 1.45, 3.2, wide=.2) + lane((2.0, -6.2), (8.0, -6.2), "iron", "#2a2624", "#2a2624", ("#b5b0a8", .12), 1.4, 3.0, wide=.16)
    b += hedge(5.4, 7.9, -4.0, 1.4, 0, 2.9, ("#4d7a2c", "#5a8a34", "#446b28")) + clump(4.6, -3.6, 2.0, 2.6, "#5f7f3c", "#6d8c48") + clump(5.0, -5.4, 2.4, 1.3, "#7a9a44", "#d5dcc0") + clump(-1.6, -1.4, 2.4, 2.4, "#5a7a38", "#6d8c44")
    ja("439610418", "Beżowa połowa bliźniaka z ciemnymi balkonami i garażem w cegle, ul. Jabłoniowa 6", "the left half of a pair in light brown render: a flat front with wide windows, one behind a sea-green blind, and beside it two balconies of dark level boards under a tall pointed gable, below them a dark garage door set in brick; two chimneys, one clad in blue-grey sheet; curved black iron along the garden.",
       [22.9629589, 53.8498085], 8.0, 9.8, colors(latte, ink, umber, "#8a7a68", chimney="#a5503c"), 8.0, [flat([.2, 7.8, 1.2, 8.6], ink, 8.02)], b, party=False, low=[(-1, 3.68, -1, .98, .05)], outer=(), seen="the front", over=.02)
    # 8
    pitchy, seam, pale, stonec = "#33363b", "#24272b", "#c9cdd0", ("#8f6f60", "#a58878", "#7a5f58", "#b59a88", "#77716c")
    b = saddle(0, 8.8, 0, 3.9, 7.8, 8.15, 10.4, 8.15, 7.5, pitchy, "#4a4d50", .75, (.35, .35)) + seams(-.35, 9.15, -.75, 3.9, 7.72, 10.4, "#3a3d40", .5) + [slab(-.2 + .45 * k, .1 + .45 * k, .2, .25, 8.35, 8.6, "#3a3d40") for k in range(20)]
    b += [slab(1.6, 7.1, 2.0, 2.1, 5.3, 7.55, "#5a4844"), slab(1.6, 7.1, 2.0, 2.1, 2.3, 5.1, "#c9c2ba"), *(slab(t0, t1, -.02, 0, 0, 7.6, pitchy) for t0, t1 in ((0, 1.6), (7.1, 8.8))), slab(1.6, 7.1, 0, 2.1, 5.05, 5.35, pitchy), slab(1.6, 7.1, 0, 2.1, 7.5, 7.75, pitchy), slab(1.6, 7.1, -.2, 2.1, 2.1, 2.3, "#55585c"), *(slab(t, t + .14, -.04, .1, 5.35, 7.5, pitchy) for t in (2.2, 4.25, 6.5)), slab(3.5, 3.7, -.02, 2.0, 2.3, 5.05, pitchy)]
    b += [slab(.4 * k + .02, .4 * k + .05, -.05, -.02, .1, 7.6, seam) for k in (1, 2, 3)] + [slab(7.1 + .42 * k, 7.13 + .42 * k, -.05, -.02, .1, 7.6, seam) for k in (1, 2, 3)]
    b += [slab(1.62 + 1.1 * k, 2.66 + 1.1 * k, -.12, -.08, 5.4, 6.45, pale) for k in range(5)] + [slab(1.62 + 1.1 * k, 1.67 + 1.1 * k, -.14, -.06, 5.3, 6.5, "#8d9498") for k in range(6)] + [slab(3.75 + 1.1 * k, 4.8 + 1.1 * k, -.12, -.08, 2.4, 3.4, pale) for k in range(3)]
    b += windows([(3.0, 1.8, 5.45, 7.3, 3), (6.0, 1.2, 5.45, 7.3, 2), (5.5, 2.1, 2.5, 4.6, 3)], "#4d302a", 2.0) + [slab(2.2, 3.2, 1.95, 2.0, 2.3, 4.6, "#3a3e44"), slab(4.5, 5.3, 1.6, 2.0, 6.7, 7.3, "#c9cbc8"), slab(0, 8.8, -.03, 0, 0, .5, "#5a5c5e")] + steps(1.7, 3.3, -3.8, -.2, 2.25, 9, "#77797a", "#2f3236")
    b += [q for s in (2.2, 5.6) for y in (2.8, 5.6) for q in window_on(side(8.8, 7.8), s, 1.1, y, y + 1.4, "#4d302a")] + [q for s in (2.2, 5.6) for y in (2.8, 5.6) for q in window_on(left(7.8), s, 1.1, y, y + 1.4, "#4d302a")] + [on(Q, .5 * k, .5 * k + .03, .1, 7.6, seam, out=.045) for Q in (side(8.8, 7.8), left(7.8)) for k in range(1, 16)] + [slab(-1.0, -.1, 2.0, 2.9, 0, 9.6, "#9a5a48", pattern="brick")]
    b += [body([(8.85, 0), (14.0, 0), (14.0, 1.9), (8.85, 3.0)], 1.0, 7.0, pitchy), pitch(8.8, 3.0, 14.3, 1.83, .8, 7.2, "#4a4d50", .1)] + [slab(9.2 + .42 * k, 9.23 + .42 * k, .97, 1.0, .1, 2.8 - .09 * k, seam) for k in range(11)]
    b += rubble(((8.4, -5.6), (15.6, -5.6)), 0, 7.2, 0, 1.75, "#a59a90", stonec, .5, .12) + rubble(((-2.0, -5.6), (6.0, -5.6)), 0, 8.0, 0, .55, "#a59a90", stonec, .4, .12) + [q for t in (-2.2, 1.0, 3.6, 6.1, 8.2, 15.6, 21.4) for q in (*rubble(((t - .3, -5.75), (t + .3, -5.75)), 0, .6, 0, 1.9, "#a59a90", stonec, .4, .04), slab(t - .3, t + .3, -5.75, -5.2, 0, 1.9, "#8f7a6d"), slab(t - .38, t + .38, -5.83, -5.12, 1.9, 2.02, "#b5a598"))]
    b += [q for a, z in ((-1.8, .7), (1.35, 3.3), (3.95, 5.8)) for q in fins(a, z, -5.5, .55, 1.2, "iron", "#26282a")] + [slab(16.0, 21.0, -5.5, -5.44, .1, 1.7, "#4d2f33"), *(slab(16.0, 21.0, -5.52, -5.5, y, y + .05, "#c9c9c9") for y in (.6, 1.15)), slab(6.5, 7.8, -5.5, -5.44, .1, 1.7, "#4d2f33")]
    b += [q for t in (3.6, 11.0, -3.6) for q in tree(t, -7.6 if t > 0 else -7.2, 3.0, 1.2 if t > 0 else .6, 3.3 if t > 0 else 2.6, ("#7a9a34", "#8aa83c", "#6a8a2c"))] + tree(8.8, -3.0, 2.8, 2.3, 4.6, ("#5a8a2c", "#6d9a34", "#4d7a28")) + clump(-.6, -2.6, 2.6, 4.6, "#3f2e30", "#5a3a3a") + clump(5.2, -3.4, 1.6, 1.3, "#c84a4a", "#5a8a34")
    ja("439609974", "Czarny dom ze szklanymi loggiami i murem z polnych kamieni, ul. Jabłoniowa 8", "a house clad anew all over in black standing-seam sheet: a loggia across the whole upper floor and another below behind frosted glass, a dark stair up to the hidden door; along the street a wall of broken red-brown and grey fieldstone between capped stone piers, trees clipped to balls on the pavement.",
       [22.9631351, 53.8500013], 8.8, 7.8, colors(pitchy, "#4a4d50", "#4d302a", "#5a5c5e", chimney="#9a5a48"), 7.5, [flat([.2, 8.6, 2.2, 7.6], "#4a4d50", 7.52)], b, party=False, low=[(1.62, 7.08, -1, 1.98, 2.1)], outer=(), seen="the front and the edge of the left side", over=.02)
    # 10 and 12
    white, wine, chest = "#eeece6", "#6d2f2c", "#4a2624"
    b = [body([(0, 6.0), (8.1, 6.0), (8.1, 7.25), (0, 9.95)], 1.8, 10.7, white), pitch(-.02, 9.97, 8.9, 6.98, .9, 11.1, wine, .15), pitch(-.02, 9.83, 8.9, 6.84, .84, .9, "#4d2826", .28)]
    b += windows([(6.0, 2.1, 5.5, 7.0, 3), (6.0, 2.1, 2.8, 4.3, 3), (2.2, 2.0, 5.6, 7.7, 2), (2.2, 2.0, 3.1, 5.1, 2)], chest, 1.8) + deck(-.1, 3.9, 5.4, -.1, 1.8, "boards", "#5a3230", "#c9bfae") + deck(-.3, 4.2, 2.95, -.3, 1.8, "boards", "#5a3230", "#c9bfae") + [slab(.1, 3.8, 0, 1.8, 0, 2.78, "#8a4a3c", pattern="brick"), slab(.7, 3.1, -.05, 0, .7, 2.5, WHITE), *(slab(.8 + .75 * k, 1.47 + .75 * k, -.07, -.05, .8, 2.4, "#4d575c") for k in range(3)), slab(3.8, 8.1, 1.76, 1.8, 0, 1.4, "#a5604a", pattern="brick"), *windows([(6.6, 1.1, .5, 1.1, 2)], WHITE, 1.76), slab(4.3, 4.5, 1.6, 1.8, 6.9, 7.2, "#26262a")]
    R = ((8.1, 1.8), (8.1, 10.7))
    b += [q for y in (2.8, 5.0) for q in window_on(R, 5.0, 1.0, y, y + 1.4, chest)] + [on(R, 0, 8.9, 0, 1.4, "#a5604a", out=.03), slab(7.98, 8.12, 1.7, 1.8, .1, 7.1, wine), slab(8.1, 8.6, 2.6, 6.0, 0, 6.8, white), slab(6.6, 7.4, 5.6, 6.6, 7.3, 9.0, "#a5604a", pattern="brick")]
    b += lane((-1.8, -5.4), (8.4, -5.4), "pales", "#8a3430", "#8f5a4a", ("#a59a90", .15), 1.3, 2.7, wide=.5) + lane((8.8, -5.4), (13.4, -5.4), "iron", "#2c2a2a", "#8f5a4a", None, 1.5, 4.4, wide=.5) + clump(4.0, -1.4, 1.8, 2.6, "#5a8a34", "#6d9a40") + clump(1.0, -3.8, 1.8, 1.1, "#5a8a34", "#c84a5a")
    ja("439609578", "Biała połowa bliźniaka z bordowymi balkonami, ul. Jabłoniowa 10", "the right half of a pair whose one long roof slope falls away from the party wall: white render on a base of red-brown brick, two balconies of dark wine-red boards, the lower one resting on a brick porch with a wide window; wine-red pales between brick piers.",
       [22.9632219, 53.8501357], 8.1, 10.7, colors(white, wine, chest, "#a5604a", chimney="#a5604a"), 6.0, [flat([.2, 7.9, 2.0, 10.5], wine, 6.02)], b, party=False, low=[(-.1, 3.82, -.1, 1.78, .05)], outer=(), seen="the front and the right side", over=.02)
    terra, fir, base = "#b58a6c", "#3a4f3c", "#8a5a44"
    loft = lambda axis, rect, a, c, y0, y1: dict(shape="loft", axis=axis, rect_m=rect, from_m=min(y0, y1), to_m=max(y0, y1) + .14, ends_m=[[*a, y0, round(y0 + .14, 3)], [*c, y1, round(y1 + .14, 3)]], color=fir, top=fir)  # noqa: E731
    b = [body([(0, 7.0), (8.0, 7.0), (8.0, 8.4), (3.0, 8.4), (0, 7.75)], 0, 9.0, terra), pitch(-.5, 7.55, 3.0, 8.45, -.4, 9.3, fir, .14), loft("t", [3.0, 8.0, -.4, 9.3], (-.4, 9.3), (3.4, 9.3), 8.45, 10.0), loft("d", [2.9, 8.0, -.4, 3.4], (2.9, 8.0), (7.96, 8.0), 8.4, 10.0), slab(3.0, 8.0, -.46, -.4, 8.2, 8.5, "#2f4032"), slab(7.0, 7.9, 3.8, 4.6, 9.4, 11.0, "#8a3a30", pattern="brick")]
    b += windows([(1.4, .85, 5.5, 6.9, 1), (3.2, .85, 5.5, 6.9, 1), (5.9, 1.75, 5.5, 6.9, 2), (1.4, .85, 2.85, 4.25, 1), (3.2, .85, 2.85, 4.25, 1), (5.9, 1.75, 2.85, 4.25, 2), (1.4, .85, .6, 1.4, 1)], WHITE) + [slab(0, 8.0, -.04, 0, 0, 1.75, base), *(face(((0, -.04), (8, -.04)), [(.1 + .5 * k, .1 + .55 * j), (.5 + .5 * k, .1 + .55 * j), (.3 + .5 * k, .5 + .55 * j)], ("#c99a6c", "#6d4232", "#d5b08a")[(k + j) % 3], out=.02) for k in range(15) for j in range(3)), slab(4.7, 7.1, -.09, -.06, .1, 1.5, "#5a4238"), slab(.75, 1.15, -.2, 0, 2.1, 2.6, "#d5d8d6")]
    b += windows([(1.4, .85, .6, 1.4, 1)], WHITE, -.06) + [q for y in (2.85, 5.5) for s in (3.0, 6.4) for q in window_on(left(9.0), s, 1.1, y, y + 1.4, WHITE)] + [slab(-.1, .05, -.1, 0, .1, 7.7, fir)]
    b += [pitch(-5.8, 2.35, -.1, 4.0, 1.0, 7.0, "#2f4a3c", .1)] + [slab(t, t + .14, d, d + .14, 0, 2.6 + .28 * (t + 5.8), "#7a4a38") for t in (-5.4, -2.8, -.3) for d in (1.2, 6.6)] + lane((-7.0, -5.0), (7.0, -5.0), "iron", "#8f4438", "#8f4438", ("#a59a90", .1), 1.5, 4.6, wide=.14) + [q for k in range(5) for q in clump(1.2 + 1.2 * k, -3.6, 1.4, 1.1, "#5a8a34", ("#c8304a", "#c84a5a", "#6d9a40")[k % 3])] + lane((-7.2, -5.0), (-7.2, 2.0), "iron", "#7a5a4a", None, None, 1.2, 3.5)
    ja("439610143", "Ceglastobrązowa połowa bliźniaka z mozaikowym cokołem, ul. Jabłoniowa 12", "the left half of the pair in warm brown render under dark green tiles whose front corner is hipped: two rows of narrow white windows with one wide window beside them, a base set with a pattern of light and dark triangles; at the left a carport under a green slope, red roses behind red-brown iron.",
       [22.9633069, 53.8501899], 8.0, 9.0, colors(terra, fir, WHITE, base, chimney="#8a3a30"), 7.0, [flat([.2, 7.8, .2, 8.8], fir, 7.02)], b, party=False, outer=(), seen="the front", over=.02)
    # 14
    fogw, cocoa, mahog = "#dcd8cf", "#4a3530", "#4d2a24"
    b = spike(8.0, 4.05, 1.5, 10.1, (8.7, 5.0, 11.35, 8.9), (6.05, 11.7), fogw, "#e2ded6", cocoa, "#5a382e", k=1.3, out=1.9, foot=.35) + windows([(1.9, 1.9, 6.5, 8.0, 2), (1.9, 1.9, 3.9, 5.3, 2), (1.8, 2.0, 1.3, 2.0, 2)], mahog) + windows([(5.9, 1.9, 5.75, 7.7, 2), (5.7, 2.1, 3.7, 5.2, 2), (5.7, 2.1, 1.3, 2.1, 2), (5.9, .8, 8.9, 9.7, 1)], mahog, 1.47)
    b += [slab(4.1, 8.0, -.1, 1.5, 5.45, 5.6, "#8a6a58")] + [slab(4.12, 7.95, -.06, -.02, y, y + .04, "#b5babd") for y in (5.8, 6.0, 6.2, 6.5)] + [slab(t, t + .05, -.08, 0, 5.6, 6.55, "#b5babd") for t in (4.12, 5.4, 6.7, 7.93)] + [slab(7.93, 7.97, -.02, 1.45, 5.8, 5.84, "#b5babd"), slab(7.93, 7.97, -.02, 1.45, 6.48, 6.52, "#b5babd")]
    sl = lambda t: 11.7 - 1.3 * (t - 6.05)                                    # noqa: E731
    b += [pitch(6.5 + 1.0 * i, sl(6.5 + 1.0 * i) + .17, 7.42 + 1.0 * i, sl(7.42 + 1.0 * i) + .17, .2 + 1.15 * j, 1.27 + 1.15 * j, "#26303f", .04) for i in range(3) for j in range(8)] + [slab(0, 4.05, -.03, 0, 0, .6, "#8a7466", pattern="brick"), slab(4.05, 8.0, 1.44, 1.5, 0, .6, "#8a7466", pattern="brick")]
    R = ((8.0, 1.5), (8.0, 10.0))
    b += [q for s, w, y, z in ((3.4, .6, 1.6, 2.4), (6.4, 1.0, 2.6, 4.2)) for q in window_on(R, s, w, y, z, mahog)] + [slab(8.0, 9.6, 6.4, 10.0, 2.6, 2.75, "#c9c5bc"), *fins(8.05, 9.6, 6.45, 2.75, .9, "iron", "#b5babd"), slab(9.4, 9.55, 6.5, 6.65, 0, 2.6, "#8a4a3c")] + solar(1.2, 3.6, 2.0, 4.2, 9.8, 11.0, 2, 1)
    G = "#b59a80"
    b += lane((-1.6, -5.4), (7.4, -5.4), "iron", "#4d302a", G, (G, .45), 1.6, 3.2, wide=.6) + lane((7.8, -5.4), (9.4, -5.4), "iron", "#4d302a", G, None, 1.6, 1.6, wide=.6) + lane((9.8, -5.4), (13.8, -5.4), "iron", "#4d302a", G, None, 1.6, 4, wide=.6) + clump(6.4, -1.0, 2.2, 1.6, "#5a8a40", "#c84a5a") + clump(3.0, -3.4, 1.6, 1.0, "#6d9a40", "#c84a4a")
    ja("439610235", "Jasna połowa bliźniaka z panelami na stromej połaci, ul. Jabłoniowa 14", "the right half of a pair with a tall pointed gable over its drawn-back balcony, near-white render with dark mahogany frames and a rail of steel tubes; the steep right slope of brown tiles comes down to the first floor and is covered with solar panels; brown iron between thick piers of sand-coloured pebble render.",
       [22.9634182, 53.8503206], 8.0, 10.1, colors(fogw, cocoa, mahog, "#8a7466"), 8.0, [flat([.2, 5.8, 1.7, 9.9], cocoa, 8.02)], b, party=False, low=[(4.07, 9, -1, 1.48, .05)], outer=(), seen="the front and the right side", over=.02)
    # 16
    chalk, bluegr, ivoryc = "#f0eee9", "#56646b", "#e6d6b4"
    b = flip(spike(7.9, 4.2, 1.5, 10.1, (8.7, 5.0, 11.35, 8.9), (5.75, 11.75), ivoryc, chalk, bluegr, "#5a4038", k=1.35, out=1.7, foot=1.3), 7.9)
    b += windows([(2.2, 1.6, 5.6, 7.4, 2), (2.2, 1.6, 2.9, 4.8, 2), (2.3, .95, 8.4, 9.3, 1)], WHITE, 1.47) + windows([(5.7, 1.5, 6.6, 8.0, 2), (5.7, 1.5, 3.9, 5.3, 2), (5.2, .9, 1.0, 2.2, 1)], "#7a4a34") + deck(.0, 3.7, 5.4, -.1, 1.5, "pales", "#3f4a55", "#e0dcd2") + deck(-.1, 3.7, 2.7, -.3, 1.5, "pales", "#3f4a55", "#e0dcd2") + pots(2.4, 3.3, -.4, 3.55, 2, "#c84a7a")
    b += [sheet(-.6, 3.8, -.9, .4, 2.0, 2.55, "#6d4a40", over=.05, thick=.1), slab(-.4, 3.7, .4, 1.5, 0, 2.4, "#4d3a34"), slab(.8, 2.6, .36, .4, 1.2, 1.7, "#26262a"), slab(-.5, .05, 1.3, 1.5, 4.9, 5.1, "#8a4a3c")]
    L = ((0, 10.0), (0, 1.5))
    b += [q for s in (3.0, 6.0) for y in (2.9, 5.2) for q in window_on(L, s, 1.0, y, y + 1.3, WHITE)] + spruce(5.4, -2.6, 5.4, 13.0, "#4a5f3c") + lane((-6.4, -5.6), (8.2, -5.6), "pales", "#4d5560", "#5a5450", ("#a59a90", .2), 1.35, 3.9, wide=.4) + tree(-4.6, -2.0, 4.2, 1.6, 6.8, ("#7a9a3c", "#8aa848", "#6d8a34")) + cypress(-1.4, 1.0, 1.8, 5.2) + clump(-3.0, 3.6, 2.6, 3.0, "#6d8c3c", "#7f9c48")
    ja("439610302", "Biała połowa bliźniaka za wielkim świerkiem, ul. Jabłoniowa 16", "the left half of the pair: a white wall with two balconies of blue-grey pales under a pointed gable of blue-grey sheet, a dark boarded porch below, the flat cream part beside it mostly behind one great spruce; blue-grey pales with rounded tops.",
       [22.9634802, 53.8503820], 7.9, 10.1, colors(ivoryc, bluegr, WHITE, "#b5a588"), 8.0, [flat([2.0, 7.7, 1.7, 9.9], bluegr, 8.02)], b, party=False, low=[(-1, 3.68, -1, 1.48, .05)], outer=(), seen="the front, partly behind the spruce", over=.02)


def jabloniowa_west(street):
    """The western side and the first plots by Wiśniowa: June 2019 there, August 2024 beyond."""
    ja, june = street("ulica Jabłoniowa", "2024-08"), street("ulica Jabłoniowa", "2019-06")
    # 1a and 1b
    dove, slate, ash = "#d9d8da", "#4a4d52", "#77767c"
    b = saddle(0, 16.7, 0, 4.4, 8.8, 4.1, 8.0, 4.1, 3.6, dove, slate, .5, (.35, .35)) + windows([(2.6, 1.8, 1.55, 2.65, 2), (14.2, 1.9, 1.5, 2.7, 2)], "#3a3436")
    b += [slab(4.05, 11.55, .75, 1.55, 3.35, 3.65, dove), slab(4.05, 11.55, -.35, 0, 3.4, 3.75, dove), slab(4.05, 4.35, -.35, 0, 0, 3.4, dove), slab(11.25, 11.55, -.35, 0, 0, 3.4, dove), slab(4.35, 11.25, 1.5, 1.6, .5, 3.4, "#e6e5e6"), *(slab(4.4, 11.2, 1.47, 1.5, y, y + .3, ash) for y in (.95, 1.6, 2.25)), slab(4.35, 11.25, -.3, 1.6, 0, .5, "#b5b3b0"), slab(4.35, 11.25, -.65, -.3, 0, .34, "#b5b3b0"), slab(4.35, 11.25, -1.0, -.65, 0, .17, "#b5b3b0")]
    b += [slab(5.4, 6.4, 1.43, 1.47, .5, 2.75, "#2f2a2c"), slab(10.0, 11.0, 1.43, 1.47, .5, 2.75, "#2f2a2c"), *windows([(8.2, 1.7, 2.3, 2.85, 3)], "#3a3436", 1.47)] + tiled(5.6, 10.4, 1.3, 5.3, 2.3, 6.2, 3, "#9fb0bb", .75) + tiled(8.2, 8.2, 3.0, 6.8, 3.6, 7.35, 1, "#9fb0bb", .8) + [slab(t, t + .7, 3.6, 4.4, 7.2, 8.7, slate) for t in (7.2, 9.2)] + dish(.35, .3, 8.5, .35, ((7.2, 3.6), (7.9, 3.6)), "#33363a")
    b += [q for Q in (left(8.8), side(16.7, 8.8)) for s, w, y, z in ((3.0, 1.4, 1.4, 2.7), (6.4, 1.4, 1.4, 2.7), (4.4, 1.3, 4.6, 5.9)) for q in window_on(Q, s, w, y, z, "#3a3436")] + [slab(16.5, 16.62, -.12, 0, .1, 3.8, slate), slab(.08, .2, -.12, 0, .1, 3.8, slate), slab(-1.6, 8.6, -7.4, -7.1, 0, .4, "#a5a39c")] + [slab(t, t + .08, -7.3, -7.22, .4, 1.7, "#3a3a3c") for t in (-1.6, 2.0, 5.4)] + clump(6.6, -11.4, 1.0, .7, "#5a7a38", "#6d8c44") + clump(8.6, -11.6, 1.0, .7, "#5a7a38", "#6d8c44") + clump(11.6, -11.6, 1.0, .7, "#5a7a38", "#6d8c44")
    june("1106005644", "Nowy parterowy bliźniak z podcieniem w paski, ul. Jabłoniowa 1a i 1b", "a new low pair of houses under one roof of graphite tiles: between the two halves a wide sheltered porch over shallow steps, its back wall striped level in grey and white with a dark door at either end; dark windows, two chimneys clad like the roof.",
         [22.9650149, 53.8485241], 16.7, 8.8, colors(dove, slate, "#3a3436", "#b5b3b0"), 3.6, [flat([.2, 16.5, 1.7, 8.6], slate, 3.62)], b, party=False, low=[(4.36, 11.24, -.1, 1.55, .5)], outer=(), seen="the front", over=.02)
    # the workshop
    silic, joint, teal = "#e0ddd2", "#c5c1b4", "#3f8f7f"
    b = [body([(0, 4.4), (19.2, 4.4), (19.2, 4.75), (0, 4.75)], 0, 8.0, silic), sheet(0, 19.2, 0, 8.0, 4.78, 5.85, "#b5babd", over=.3), slab(-.3, 19.5, -.34, -.28, 4.6, 4.85, "#8d9296")] + joints(((0, 0), (19.2, 0)), 0, 19.2, [.24 * k for k in range(1, 19)], joint, .015, .02)
    b += [on(((0, 0), (19.2, 0)), .3 + .48 * k + .24 * (j % 2), .32 + .48 * k + .24 * (j % 2), .24 * j, .24 * j + .24, joint, out=.015) for j in range(18) for k in range(39)][::2]
    b += [slab(6.6, 10.6, -.05, 0, 2.5, 3.6, "#8a8d8a"), *(slab(6.7 + .55 * k, 7.18 + .55 * k, -.07, -.05, 2.6, 3.5, "#55625f") for k in range(7)), slab(6.6, 7.6, -.05, 0, .05, 2.5, "#3a3432"), slab(7.6, 8.5, -.02, 0, .05, 2.5, "#1f1d1c"), slab(8.5, 10.6, -.06, 0, .05, 2.5, teal), *windows([(12.4, .85, 1.0, 2.2, 1)], "#6d4a34"), slab(14.5, 17.7, -.05, 0, 1.0, 2.6, "#5a6a66"), slab(14.5, 16.0, -.07, -.05, 1.0, 2.5, teal), sheet(14.2, 18.0, -1.0, 0, 2.7, 3.4, "#6d8494", over=.05, thick=.06), slab(11.0, 11.12, -.14, 0, .2, 4.6, "#6d4a34"), sheet(6.4, 11.0, -.8, 0, 3.75, 4.1, "#8a7a6d", over=.05, thick=.06), slab(4.8, 5.7, 2.0, 2.8, 5.0, 6.2, "#8d8f8c"), slab(5.5, 5.65, 3.0, 3.15, 5.4, 7.0, "#5a5c5e")]
    b += [q for Q in (left(8.0), side(19.2, 8.0)) for q in joints(Q, 0, 8.0, [.24 * k for k in range(1, 19)], joint, .015, .02)] + lane((-10.0, -12.6), (2.4, -12.6), "iron", "#8a3f34", None, None, 1.5, 2.6) + lane((2.6, -12.6), (12.0, -12.6), "iron", "#8a3f34", "#8a3f34", None, 1.55, 4.6, wide=.2) + lane((12.2, -12.6), (25.0, -12.6), "iron", "#8a3f34", None, None, 1.4, 2.6) + [slab(16.0, 17.8, -6.0, -5.0, 0, .3, "#a58a68"), slab(17.0, 19.4, -5.6, -4.2, 0, .5, "#8a6a4a")]
    june("439610013", "Warsztat z białej cegły z turkusowymi wrotami, ul. Jabłoniowa", "a low workshop of white silicate brick under a single slope of pale sheet at the back of a gravel yard: a gate of dark and sea-green leaves under a strip of small panes, a green-shuttered hatch under a lean-to of sheet; red-brown mesh and gates by the road.",
         [22.9642218, 53.8487654], 19.2, 8.0, colors(silic, "#b5babd", "#6d4a34", "#b5b0a4"), 4.4, [flat([.2, 19.0, .2, 7.8], "#b5babd", 4.72)], b, party=False, outer=(), seen="the front across the yard", over=.02)
    # the blind end wall
    lily, rustr, walnut = "#f3f2ee", "#7a4a3e", "#5a3a2c"
    b = [body([(3.7, 3.2), (10.2, 3.2), (10.2, 9.1), (7.2, 10.75), (3.7, 8.85)], 0, 6.2, lily), body([(10.2, 3.2), (13.9, 3.2), (13.9, 8.3), (10.2, 9.1)], 0, 6.2, lily), body([(13.9, 3.2), (15.2, 3.2), (15.2, 5.4), (13.9, 6.5)], 0, 6.2, lily)]
    b += [pitch(3.4, 8.7, 7.2, 10.78, -.12, 6.3, rustr, .12), pitch(7.2, 10.78, 10.2, 9.13, -.12, 6.3, rustr, .12), pitch(10.2, 9.13, 14.1, 8.28, -.12, 6.3, rustr, .12), pitch(13.9, 6.52, 15.4, 5.25, -.12, 6.3, rustr, .12), slab(6.9, 8.0, 2.4, 3.2, 10.3, 11.9, "#8f7a70", pattern="brick")]
    b += [slab(0, 3.7, .0, 6.2, 3.2, 3.35, "#8a7a6d"), slab(0, 3.7, .02, .08, 3.35, 4.15, walnut), *(slab(0, 3.7, 0, .02, 3.45 + .24 * k, 3.6 + .24 * k, "#6d4836") for k in range(3)), slab(.05, 3.65, .06, .1, 4.2, 5.75, "#8d9ea5"), *(slab(.05 + .9 * k, .13 + .9 * k, .0, .12, 3.35, 5.8, walnut) for k in range(5)), slab(0, 3.7, 0, .12, 4.95, 5.02, walnut), slab(.02, .1, .1, 6.1, 4.2, 5.75, "#8d9ea5"), pitch(-.3, 5.6, 3.7, 6.35, -.2, 6.3, rustr, .1)] + dish(3.2, .4, 7.2, .4, None, "#dcdcda")
    b += [slab(1.0, 1.1, -3.5, -3.4, 0, 3.3, "#8a6a48"), slab(8.0, 14.6, -1.6, -.4, 0, .5, "#b59a78")] + [face(((-.4, -3.45), (3.2, -3.45)), p, "#8a6a48", out=.05) for p in ([(.0, 0), (.14, 0), (1.45, 3.2), (1.31, 3.2)], [(2.7, 0), (2.84, 0), (1.55, 3.2), (1.41, 3.2)], [(.55, 1.2), (2.35, 1.2), (2.35, 1.32), (.55, 1.32)], [(.8, 2.0), (2.05, 2.0), (2.05, 2.12), (.8, 2.12)])]
    P = "#c98a4a"
    b += lane((-6.8, -12.4), (15.8, -12.4), "pales", "#7a3a2e", None, (P, .35), 1.55, 4.4) + [slab(-4.6, 15.8, -12.65, -12.15, .35, .47, "#3f4a66")] + [q for t in (-8.4, -4.8) for q in (slab(t - .42, t + .42, -12.8, -12.0, 0, 1.75, P, pattern="brick"), slab(t - .52, t + .52, -12.9, -11.9, 1.75, 1.9, "#3f4a66"))] + clump(-5.0, -4.0, 1.6, 2.2, "#c9b83c", "#b5a83c") + clump(-8.0, -5.0, 3.4, 3.8, "#5a7a3c", "#6d8c48")
    june("439610025", "Ślepa biała ściana szeregu z oszkloną werandą, ul. Jabłoniowa", "the end of a row of houses, a great white wall without a single window under a stepped outline of roofs; at its left a glazed veranda over a band of brown boards on a white ground floor, a swing before it; brown pales on yellow brick with a coping of blue tiles.",
         [22.9642987, 53.8492326], 15.2, 6.2, colors(lily, rustr, walnut, "#dcdad2"), 3.2, [flat([.2, 15.0, .2, 6.0], rustr, 3.22)], b, party=False, outer=(), seen="this end wall over the garden", over=.02)
    # 3
    butter, choc, planks = "#e9e3cc", "#3a2c28", "#5f3a2c"
    b = flip(half_hip(8.0, 1.2, 10.3, 9.75, 12.2, choc, over=.55), 8.0) + [slab(0, 4.1, 0, 1.3, 9.2, 9.85, butter), sheet(-.1, 4.3, -.1, 2.6, 9.8, 10.55, choc, over=.4), body([(0, 9.0), (.02, 9.0), (.02, 9.8), (0, 9.8)], 1.2, 10.3, butter)]
    b += [slab(t0, t1, -.08, 0, 2.7 + .42 * k, 3.02 + .42 * k, WHITE) for k in range(17) for t0, t1 in (((0, .5), (3.6, 4.1)) if k % 2 else ((0, .38), (3.72, 4.1)))] + [slab(0, 4.1, -.06, 0, y, y + .14, WHITE) for y in (2.55, 5.75)]
    b += [q for y, z, w in ((6.7, 8.3, 1.75), (3.6, 5.3, 1.75), (9.05, 9.6, 1.2)) for q in (slab(2.1 - w / 2 - .22, 2.1 + w / 2 + .22, -.07, 0, y - .22, z + .22, WHITE), slab(2.1 - w / 2 - .06, 2.1 + w / 2 + .06, -.08, -.07, y - .06, z + .06, "#d9d2ba"), *windows([(2.1, w, y, z, 2)], WHITE, -.08))] + windows([(2.1, 1.7, 1.15, 2.3, 2)], WHITE) + [slab(0, 4.1, -.03, 0, 0, .9, "#8a8884"), slab(.42, .55, -.14, -.02, .1, 9.7, choc)] + dish(3.5, .9, 7.4, .5, None, "#dcdcda") + dish(3.5, .9, 4.5, .55, None, "#dcdcda")
    b += [slab(t0, 8.0, 1.12, 1.2, 2.7 + .42 * k, 3.02 + .42 * k, WHITE) for k in range(17) for t0 in ((7.55,) if k % 2 else (7.68,))] + windows([(5.4, 1.6, 6.3, 8.0, 2), (5.4, 1.4, 3.4, 5.2, 2), (5.4, 1.3, 9.0, 9.6, 2)], WHITE, 1.2)
    for y, f in ((5.55, 1.0), (2.75, 1.15)):
        z = 4.05 + 3.7 * f
        b += [slab(4.12, z, -.9, 1.2, y - .16, y, "#4d3a30"), *(slab(4.15 + .19 * k, 4.28 + .19 * k, -.9, -.86, y + .02, y + 1.0, planks) for k in range(int((z - 4.15) / .19))), slab(4.12, z, -.93, -.84, y + 1.0, y + 1.08, "#7a4a38"), *(slab(z - .05, z, -.85 + .19 * k, -.72 + .19 * k, y + .02, y + 1.0, planks) for k in range(11))]
    b += [slab(t, t + .16, -.9, -.74, 0 if t > 5 else 5.5, 7.8, planks) for t in (4.15, 6.0, 7.75)] + [sheet(4.1, 8.4, -1.3, 1.2, 7.75, 8.35, choc, over=.05, thick=.1), slab(5.0, 5.05, -1.1, -1.05, 3.4, 5.6, "#c9c5bc"), slab(5.05, 5.5, -1.1, -1.08, 4.2, 5.4, "#f0f0ee"), slab(5.05, 5.3, -1.1, -1.08, 3.9, 4.8, "#c9283a"), slab(6.6, 7.0, -.98, -.94, 3.8, 4.3, "#b58a4a")]
    L, R = left(10.3), ((8.0, 1.2), (8.0, 10.2))
    b += [q for Q in (L, R) for s in (2.8, 6.4) for y in (3.6, 6.7) for q in window_on(Q, s, 1.2, y, y + 1.4, WHITE)] + [slab(3.0, 3.9, 5.0, 5.8, 11.4, 12.9, "#8a6a5a", pattern="brick")]
    P2 = "#c9a06c"
    b += lane((-12.0, -4.45), (-1.6, -4.45), "iron", "#26262a", "#26262a", None, 1.6, 3.4, wide=.14) + lane((-1.2, -4.45), (4.2, -4.45), "pales", "#5f2e28", P2, ("#8d8f92", .5), 1.55, 5.4, wide=.45, cap="#8a4a3c") + lane((4.2, -4.45), (9.6, -4.45), "pales", "#5f2e28", P2, ("#8d8f92", .5), 1.55, 5.4, wide=.45, cap="#8a4a3c") + clump(-.6, -2.4, 2.4, 2.2, "#5a7a34", "#6d8c40") + clump(3.8, -3.2, 3.0, 2.8, "#7a9a48", "#8aa858") + clump(8.6, -3.0, 3.6, 3.6, "#6d9a34", "#7faa3c") + clump(6.4, -3.4, 1.8, 2.0, "#7a9a48", "#8aa858")
    ja("439610196", "Kremowy dom z białą boniowaną ramą i drewnianymi gankami, ul. Jabłoniowa 3", "a tall cream house with white stucco quoins at every corner and broad stepped white frames round its windows; the right part stands back behind two deep balconies of brown pales, the upper one under its own roof on timber posts; two white dishes, brown pales between piers of pale brick.",
       [22.9626282, 53.8498403], 8.0, 10.3, colors(butter, choc, WHITE, "#8a8884", chimney="#8a6a5a"), 9.2, [flat([.2, 7.8, 1.4, 10.1], choc, 9.7)], b, party=False, low=[(4.12, 9, -1, 1.18, .05)], outer=(), seen="the front", over=.02)
    # 5 and 7
    grey, mort, rusty, attic = "#c5c2ba", "#a09d94", "#b57a5a", "#5a4a42"
    Q = ((0, 0), (7.3, 0))
    b = half_hip(7.3, 0, 8.7, 9.4, 11.1, "#6d6a66", over=.35) + joints(Q, 0, 7.3, [.25 * k for k in range(1, 37)], mort, .015, .022) + [on(Q, .1 + .6 * k + .3 * (j % 2), .125 + .6 * k + .3 * (j % 2), .25 * j, .25 * j + .25, mort, out=.015) for j in range(37) for k in range(12)] + [on(Q, .05, 7.25, y, y + .2, rusty, out=.02) for y in (2.55, 5.5, 8.95)]
    b += windows([(2.0, 1.9, 6.4, 7.9, 3), (2.0, 2.0, 3.6, 5.0, 3), (2.4, 1.4, 1.3, 2.3, 2), (5.5, 1.3, 1.4, 2.3, 2), (1.9, .7, 8.35, 8.75, 1), (5.3, .6, 8.35, 8.75, 1)], WHITE) + [q for y in (5.75, 2.8) for q in windows([(4.3, .75, y, y + 2.05, 1), (5.45, 1.45, y + .7, y + 2.05, 2)], WHITE)] + [slab(3.6, 6.7, -1.1, 0, 5.5, 5.62, "#8a8378"), slab(3.6, 6.7, -.4, 0, 2.55, 2.66, "#8a8378"), slab(5.6, 7.2, 3.6, 4.4, 10.5, 11.9, "#b5a59a")]
    L = left(8.7)
    b += joints(L, 0, 8.7, [.25 * k for k in range(1, 37)], mort, .015, .022) + [q for s in (2.6, 6.2) for y in (3.6, 6.4) for q in window_on(L, s, 1.1, y, y + 1.4, WHITE)] + clump(6.4, -1.8, 2.4, 1.6, "#5a8a34", "#6d9a40") + hedge(-6.0, -4.6, .0, 6.0, 0, 2.6, ("#4d7a2c", "#5a8a34", "#446b28"))
    ja("439610055", "Połowa bliźniaka z gołych bloczków z białymi oknami, ul. Jabłoniowa 5", "the left half of a three-storey pair, left for decades in bare grey blocks with rows of red brick at the floors, though with new white windows: balcony doors that open onto two bare concrete slabs without railings; cars on the grass, no fence.",
       [22.9627452, 53.8499908], 7.3, 8.7, colors(grey, "#6d6a66", WHITE, mort, chimney="#b5a59a"), 9.35, [flat([.2, 7.1, .2, 8.5], "#6d6a66", 9.4)], b, party=False, outer=(), seen="the front", over=.02)
    tan, field, ruddy = "#9a6a54", "#c5b9a8", "#a5463a"
    b = flip(half_hip(8.3, 0, 8.7, 9.4, 11.1, "#5a4a44", over=.4), 8.3)
    b += [cut_field(.6, 7.9, 5.95, 8.15, "#ddd2c2", 0, .025), cut_field(.65, 7.85, 6.0, 8.1, field, 0, .04), cut_field(.6, 7.9, 3.0, 5.35, "#ddd2c2", 0, .025), cut_field(.65, 7.85, 3.05, 5.3, field, 0, .04)] + windows([(2.6, 2.9, 5.75, 7.9, 4), (6.2, 2.0, 6.4, 7.9, 2), (2.6, 2.8, 2.8, 4.9, 4), (6.2, 2.0, 3.6, 5.0, 2), (2.3, 1.3, 1.2, 2.2, 2), (6.1, 1.6, 1.2, 2.2, 2), (1.8, 1.0, 8.5, 8.95, 1), (6.5, .9, 8.5, 8.95, 1)], WHITE, -.03)
    b += deck(.0, 4.6, 5.6, -1.1, 0, "iron", ruddy, "#7d9a88") + deck(.0, 4.6, 2.6, -1.1, 0, "iron", "#4d3a34", "#7d9a88") + [slab(1.0 + .8 * k, 1.05 + .8 * k, -1.07, -1.03, 5.6, 6.6, ruddy) for k in range(5)] + pots(.3, 4.4, -1.1, 3.5, 8, "#c8543c", "#8a5a2c") + pots(.6, 4.0, -.6, 2.75, 5, "#d88a3c", "#7a8a34") + [slab(0, 8.3, -.03, 0, 0, 2.4, "#8a6656"), *(face(((0, -.03), (9, -.03)), p, "#b59a88", out=.015) for p in ([(.6, .2), (.68, .2), (2.4, 2.2), (2.32, 2.2)], [(3.6, 2.2), (3.68, 2.2), (4.9, .3), (4.82, .3)])), slab(8.15, 8.28, -.12, 0, .1, 9.3, "#7a3f34")] + dish(.3, .9, 7.4, .45, None, "#77797a")
    R = side(8.3, 8.7)
    b += [face(R, [(1.6, 6.0), (7.4, 6.0), (7.7, 6.3), (7.7, 7.8), (7.4, 8.1), (1.6, 8.1), (1.3, 7.8), (1.3, 6.3)], field, out=.03), face(R, [(1.6, 3.0), (7.4, 3.0), (7.7, 3.3), (7.7, 5.0), (7.4, 5.3), (1.6, 5.3), (1.3, 5.0), (1.3, 3.3)], field, out=.03)] + [q for s, y in ((4.4, 6.4), (4.4, 3.5)) for q in window_on(R, s, .9, y, y + 1.4, "#5a4a44", out=.07)] + [slab(3.4, 4.2, 4.6, 5.4, 10.4, 11.9, "#8a5a4a", pattern="brick")]
    b += lane((-1.0, -5.2), (8.6, -5.2), "pales", "#c5c9c9", None, ("#b5a998", .3), 1.55, 4.8) + [q for t in (-1.0, 3.8, 8.7, 10.2, 14.4) for q in (slab(t - .16, t + .16, -5.4, -5.0, 0, 1.65, "#6d3a30"), dict(slab(t - .24, t + .24, -5.46, -4.96, 1.65, 2.1, "#d5d8d8"), shape="cone"))] + lane((10.4, -5.2), (14.2, -5.2), "pales", "#b5a59c", None, None, 1.4, 4) + [q for k in range(6) for q in clump(-.2 + 1.5 * k, -4.4, 1.5, 1.5, "#4d7a34", ("#c83c4a", "#d8a03c", "#5a8a3c")[k % 3])] + tree(11.6, -.6, 3.8, .5, 4.4, ("#5a8a34", "#6d9a40", "#4d7a2c"))
    ja("439610170", "Brązowa połowa bliźniaka z ukwieconym balkonem, ul. Jabłoniowa 7", "the right half of the pair in brown render with grey-beige fields whose corners are cut off, running round to the side wall: two balconies with thin iron, the lower one crammed with flower pots and hanging baskets; silver pales between red-brown posts with pointed caps, a garden full of roses.",
       [22.9628011, 53.8500521], 8.3, 10.5, colors(tan, "#5a4a44", WHITE, "#8a6656", chimney="#8a5a4a"), 9.35, [flat([.2, 8.1, .2, 8.5], "#5a4a44", 9.4)], b, party=False, low=[(3.98, 9, 8.72, 11, 6.5)], outer=(), seen="the front and the right side", over=.02)
    # 9 and 11
    clean, stormy, nut, coal = "#efefef", "#8f9095", "#5f3a30", "#2f3236"
    b = half_hip(8.5, 0, 8.8, 9.2, 11.35, coal, over=.75)
    b += [slab(0, 8.5, -.025, 0, 5.55, 9.15, stormy), slab(0, 8.5, -.015, 0, 5.35, 5.4, coal), slab(0, 8.5, -.015, 0, 2.35, 2.4, coal)] + [slab(t, t + .03, -.015, 0, .3, 2.35, "#55585c") for t in (2.0, 3.8, 5.6)] + windows([(2.1, 2.0, 6.3, 7.8, 2), (6.25, 2.2, 5.6, 7.7, 3)], nut, -.025) + windows([(2.1, 2.05, 3.2, 4.8, 2), (6.25, 2.2, 2.6, 4.75, 3), (6.7, 1.5, 1.1, 2.0, 2)], nut)
    b += [q for y in (5.6, 2.6) for q in fins(5.15, 6.05, -.12, y, .95, "iron", "#8d9296")] + [slab(.15, .3, -.16, -.03, .6, 9.0, coal), slab(4.6, 5.5, 3.8, 4.8, 10.8, 12.4, "#55585c", pattern="brick")]
    L = left(8.8)
    b += [on(L, 0, 8.8, 5.55, 9.15, stormy, out=.02)] + [q for s, y in ((2.6, 6.3), (6.0, 6.3), (2.6, 3.3), (6.0, 3.3)) for q in window_on(L, s, 1.0, y, y + 1.4, nut)]
    P3, plank = "#c99a68", "#9a5a34"
    fence = lambda a, z: [q for k in range(6) for q in (slab(a, z, -5.1, -5.05, .45 + .2 * k, .6 + .2 * k, plank if k == 4 else "#3a3f45"),)]  # noqa: E731
    b += [q for a, z in ((.8, 4.0), (4.1, 7.0), (-1.6, -.1)) for q in fence(a, z)] + [slab(3.98, 4.12, -5.13, -5.03, .42, 1.62, "#2f3236")] + [slab(t - .28, t + .28, -5.35, -4.8, 0, 1.8, P3, pattern="brick") for t in (-1.9, .3, 7.4)] + [slab(.6, 8.5, -5.25, -4.9, 0, .42, P3, pattern="brick"), slab(.55, 7.2, -5.3, -4.85, .42, .5, "#c9c9c4")] + clump(5.0, -3.6, 2.0, 1.4, "#a5b03c", "#b5b84a") + clump(3.0, -3.4, 2.6, 1.1, "#a5b85a", "#c9c86a") + clump(1.0, -3.6, 1.8, 1.0, "#b5b84a", "#a5b03c") + cypress(7.6, -3.2, 1.8, 2.3, ("#5a8a34", "#66963c", "#4d7a2c"))
    ja("439610159", "Biało-grafitowa połowa bliźniaka z drewnianym pasem w płocie, ul. Jabłoniowa 9", "the left half of a pair after a renovation: white below, dark grey above, divided by thin black lines, chestnut-brown windows, two French windows with little steel railings, a low hipped roof with deep eaves; graphite level boards with one board of warm wood between piers of split yellow stone.",
       [22.9629285, 53.8501907], 8.5, 10.3, colors(clean, coal, nut, "#d8d8d8", chimney="#55585c"), 9.1, [flat([.2, 8.3, .2, 8.6], coal, 9.15)], b, party=False, low=[(4.42, 9, 8.82, 11, 6.5)], outer=(), seen="the front and the left side", over=.02)
    oat, stonepl = "#d3cabb", "#b58a64"
    b = flip(half_hip(8.5, 0, 8.8, 9.2, 11.35, coal, over=.75), 8.5) + windows([(2.05, 2.3, 5.7, 7.75, 3), (5.95, 1.9, 6.3, 7.7, 2), (2.0, 2.3, 3.0, 4.8, 3), (5.95, 1.9, 3.3, 4.85, 2), (2.0, 2.0, .7, 2.0, 2)], nut) + [slab(1.4, 2.5, -.04, 0, 8.25, 8.85, "#3a2c28"), slab(5.4, 6.4, -.04, 0, 8.25, 8.85, "#3a2c28")]
    b += [slab(.5, 4.6, -1.15, 0, y - .16, y, "#a9b0b8") for y in (5.6, 2.75)] + [q for y in (5.6, 2.75) for q in (*fins(.55, 4.55, -1.1, y, 1.0, "pales", "#4a2f28", ends=.0), *(slab(t, t + .04, -1.05 + .2 * k, -.93 + .2 * k, y + .06, y + 1.0, "#4a2f28") for t in (.52, 4.54) for k in range(5)))]
    b += [slab(0, 8.5, -.03, 0, 0, 2.35, stonepl), *(slab(t, t + w, -.045, -.03, y, y + h, ("#a57a54", "#c59a74", "#9a7050")[k % 3]) for k, (t, w, y, h) in enumerate([(.2 + 1.0 * i + .4 * (j % 2), .7, .15 + .45 * j, .32) for j in range(5) for i in range(8) if not (.9 < .2 + 1.0 * i + .4 * (j % 2) + .35 < 3.1 and .4 < .15 + .45 * j + .16 < 2.1)])), slab(8.35, 8.48, -.14, -.03, .1, 9.0, coal), slab(4.4, 5.3, 4.2, 5.0, 10.8, 12.3, "#a5604a", pattern="brick")]
    R = side(8.5, 8.8)
    b += [q for s, y in ((2.8, 6.3), (6.2, 6.3), (2.8, 3.3), (6.2, 3.3)) for q in window_on(R, s, 1.0, y, y + 1.4, nut)] + lane((.2, -5.1), (6.4, -5.1), "slats", "#6d4a34", P3, (P3, .25), 1.35, 3.2, wide=.5, cap="#e0ddd2") + lane((6.8, -5.1), (8.6, -5.1), "slats", "#6d4a34", P3, None, 1.35, 1.8, wide=.5, cap="#e0ddd2") + lane((9.0, -5.1), (13.0, -5.1), "slats", "#6d4a34", P3, None, 1.35, 4, wide=.5, cap="#e0ddd2") + clump(2.2, -3.8, 3.4, 1.1, "#6d9a40", "#c85a6a") + clump(5.6, -3.6, 2.6, 1.0, "#7a9a44", "#c9a83c") + [q for k in range(6) for q in cypress(10.0 + .75 * k, -1.6 + .2 * k, 1.3, 3.4 + .5 * (k % 3), ("#4d7a30", "#5a8a38", "#446b2b"))]
    ja("439610234", "Owsiana połowa bliźniaka z balkonami z ciemnych tralek, ul. Jabłoniowa 11", "the right half of the pair as it was built: oat-coloured render, two balconies with dense railings of dark turned pales, small attic openings under the deep eave, the ground floor faced with rough light-brown stone; brown lattice between yellow stone piers, a row of thujas along the drive.",
       [22.9629905, 53.8502583], 8.5, 10.3, colors(oat, coal, nut, stonepl, chimney="#a5604a"), 9.1, [flat([.2, 8.3, .2, 8.6], coal, 9.15)], b, party=False, low=[(-1, 4.08, 8.82, 11, 6.5)], outer=(), seen="the front and the edge of the right side", over=.02)
    # 13 and 15
    clay, cherry, auburn, ironb = "#cbb9a0", "#8a2f34", "#8f5230", "#26262a"
    b = saddle(4.5, 8.1, .9, 6.4, 12.5, 8.75, 10.9, 8.9, 7.55, clay, cherry, .45, (0, 0)) + gabled(4.5, 12.5, (7.95, 8.6), (2.25, 11.3), clay, cherry, base=7.6, over=.75, out=.9, back=.2, verge=cherry)
    b += [q for t, w, y, z, d in ((2.5, 1.8, 5.9, 7.3, 0.0), (2.5, 1.75, 2.65, 4.6, 0.0), (6.1, 2.0, 5.65, 7.65, .9), (6.1, 2.1, 3.2, 4.7, .9)) for q in (slab(t - w / 2 - .2, t + w / 2 + .2, d - .03, d, y - (.02 if z - y > 1.7 else .15), z + .2, WHITE), *windows([(t, w, y, z, 2)], auburn, d - .03))] + windows([(2.2, .75, 8.5, 9.4, 1)], auburn)
    b += deck(.1, 4.7, 2.45, -1.1, 0, "iron", ironb, "#c5b5a0") + deck(4.55, 8.1, 5.45, -.3, .9, "iron", ironb, "#7a3a34") + pots(3.0, 4.5, -1.15, 3.2, 4, "#c8344a", "#5a8a34") + [slab(0, 4.5, -.03, 0, 0, 2.3, "#b5764a", pattern="brick"), slab(1.0, 4.0, -.06, -.03, .05, 2.1, WHITE), slab(1.15, 3.85, -.08, -.06, .1, 1.95, "#8a5a38"), *(slab(1.15, 3.85, -.09, -.08, .45 * k, .45 * k + .03, "#6d4428") for k in range(1, 5)), slab(-.05, .1, -.12, 0, .1, 7.9, cherry), slab(7.98, 8.1, .78, .9, .1, 8.6, cherry), slab(4.9, 5.5, 5.8, 6.4, 10.4, 11.9, "#5a5c5e"), slab(4.5, 8.1, .87, .9, 0, .6, "#b5764a", pattern="brick")]
    L = left(12.5)
    b += [q for s, y in ((9.0, 5.9), (9.0, 3.0), (4.5, 5.9), (4.5, 3.0)) for q in window_on(L, s, 1.0, y, y + 1.4, auburn)] + dish(.3, 1.2, 4.3, .4, None, "#c5bfb0")
    P4 = "#8a3a34"
    b += lane((-5.2, -4.65), (-1.4, -4.65), "iron", ironb, P4, None, 1.75, 3.8, wide=.6, cap="#5a5c62") + lane((-1.0, -4.65), (.2, -4.65), "iron", ironb, P4, None, 1.6, 1.2, wide=.6, cap="#5a5c62") + lane((.6, -4.65), (4.4, -4.65), "iron", ironb, P4, None, 1.75, 3.8, wide=.6, cap="#5a5c62") + lane((4.6, -4.65), (8.2, -4.65), "iron", ironb, P4, (P4, .5), 1.7, 3.6, wide=.6, cap="#5a5c62") + [q for k in range(6) for q in cypress(-3.6 + .15 * k, -3.8 + 1.4 * k, 1.4, 4.2 - .2 * k, ("#4d7a30", "#5a8a38", "#446b2b"))]
    b += clump(6.2, -3.2, 2.2, 1.5, "#5a8a3c", "#f0f0ea") + clump(7.4, -2.6, 2.6, 3.2, "#6d8c44", "#7a9a50") + clump(1.0, -2.4, 1.4, .8, "#6d9a40", "#c84a5a")
    ja("439610520", "Połowa bliźniaka z wiśniowym szczytem i garażem w cegle, ul. Jabłoniowa 13", "the left half of a pair in light clay render under cherry-red sheet: a broad gable comes forward at the left over a balcony of black iron and a brown garage door framed in white, beside it French windows with a second small balcony; brown frames in white bands, forged black iron with arched tops between red clinker piers, white roses.",
       [22.9631305, 53.8503939], 8.1, 13.8, colors(clay, cherry, auburn, "#b5764a", chimney="#5a5c5e"), 7.6, [flat([.2, 7.9, 1.1, 12.3], cherry, 7.62)], b, party=False, low=[(4.52, 9, -1, .88, .05), (-1, 9, 12.52, 15, 6.5)], outer=(), seen="the front and the edge of the left side", over=.02)
    sandy, scarlet, timber = "#d3c8b4", "#b5382c", "#8a4a38"
    b = saddle(0, 9.7, 0, 4.4, 8.5, 9.25, 10.9, 9.25, 8.8, sandy, cherry, .3, (0, .3)) + windows([(2.4, 2.3, 5.7, 7.6, 3), (7.6, 1.45, 6.1, 7.6, 2), (2.4, 2.2, 2.55, 4.7, 3), (7.6, 1.45, 3.25, 4.75, 2), (7.6, 1.1, 8.25, 8.75, 2), (2.0, 1.2, 1.0, 2.0, 2)], WHITE) + windows([(5.5, .5, 3.9, 4.7, 1)], "#6d5a78") + [slab(5.35, 5.65, -.06, -.05, 3.95, 4.65, "#8f7aa5")]
    b += [slab(-.1, 4.75, -1.3, 0, y - .17, y, "#d5d0c4") for y in (5.55, 2.4)] + [q for y in (5.55, 2.4) for q in fins(-.05, 4.7, -1.24, y, 1.0, "iron", scarlet, ends=1.1)] + [slab(t, t + .14, -1.25, -1.11, 2.4, 8.3, timber) for t in (.7, 3.3)] + [face(((0, -1.2), (10, -1.2)), p, timber, out=.08) for t in (.77, 3.37) for y in (5.35, 8.2) for p in ([(t - .75, y), (t - .62, y), (t + .04, y - .7), (t - .06, y - .75)], [(t + .06, y - .75), (t - .04, y - .7), (t + .62, y), (t + .75, y)])]
    b += [sheet(-.5, 4.9, -1.7, 0, 8.25, 8.65, "#6d3f34", over=.05, thick=.09), slab(3.9, 3.94, -1.4, -1.36, 6.4, 8.6, "#c9c5bc"), slab(3.95, 4.35, -1.4, -1.38, 7.6, 8.4, "#f0f0ee"), slab(4.0, 4.4, -1.4, -1.38, 6.9, 7.6, "#c9283a"), slab(9.35, 9.5, -.14, 0, .1, 9.1, cherry), slab(0, 9.7, -.03, 0, 0, .45, "#a5503c", pattern="brick"), slab(4.6, 5.2, 3.0, 3.6, 10.2, 12.2, "#c5b9a5"), slab(9.0, 9.4, -.05, 0, 2.2, 2.6, "#4d4a44")]
    b += [q for s, y in ((2.6, 6.1), (6.0, 6.1), (2.6, 3.3), (6.0, 3.3)) for q in window_on(side(9.7, 8.5), s, 1.1, y, y + 1.4, WHITE)] + [pitch(9.8, 2.85, 16.4, 2.2, -.4, 6.0, scarlet, .1), *(slab(t, t + .12, -.3, -.18, 0, 2.7, "#5a2f28") for t in (10.4, 13.2, 16.0)), *leaves(9.9, 16.4, 1.6, 3.4, -.55, ("#5a8a34", "#6d9a40", "#4d7a2c"))]
    b += lane((-2.0, -5.0), (4.2, -5.0), "pales", scarlet, scarlet, None, 1.5, 3.1, wide=.16) + lane((4.3, -5.0), (12.4, -5.0), "pales", scarlet, scarlet, ("#8a8576", .3), 1.55, 2.7, wide=.16) + lane((12.8, -5.0), (17.4, -5.0), "pales", scarlet, scarlet, None, 1.5, 2.3, wide=.3) + clump(.0, -3.2, 3.2, 2.6, "#a5b088", "#8a9a68") + clump(4.6, -3.0, 2.4, 2.4, "#b5b03c", "#c9bc4a") + clump(6.4, -2.6, 2.0, 2.8, "#4a2f3a", "#5a3a44") + clump(7.6, -3.0, 1.8, 1.4, "#e0e6d0", "#8aa060") + clump(4.8, -4.0, 2.6, .9, "#5a4a48", "#6d9a40")
    ja("439610091", "Dom z czerwonymi balustradami i drewnianymi zastrzałami, ul. Jabłoniowa 15", "the right half of the pair, a high flat front in sand-coloured render: two balconies with brick-red bars stand on timber posts with curved braces under a small roof of their own, a flag at the upper one; one violet pane, cherry-red gutters, brick-red pales along a garden of many-coloured shrubs, a walnut over the red carport.",
       [22.9631833, 53.8504683], 9.7, 8.5, colors(sandy, cherry, WHITE, "#a5503c", chimney="#c5b9a5"), 8.8, [flat([.2, 9.5, .2, 8.3], cherry, 8.82)], b, party=False, outer=(), seen="the front", over=.02)
