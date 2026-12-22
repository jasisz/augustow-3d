"""Buildings that took their look from the generic recipe, read off Street View (round twenty-two): Goryczkowa, Rosiczkowa, Rysia, Jagodowa and
the nearest houses of Czereśniowa. Every house was looked at and carries its own colours, windows, balustrades, stairs, garden and fence; the pairs
of Goryczkowa come from a few repeated designs, but each half was finished in its own way and is written by itself. The plans from the map, the
eaves, ridges and slopes from the GUGiK surface model; places along the fronts were read off the panoramas from the camera's own position, scaled
by the mapped corners. Walls that were not seen are guessed and say so."""
from market import dates as _dates
from schematy8 import WHITE, arch, slab
from schematy11 import on, window_on
from schematy12 import colors, flat, sheet, unlined, wedge
from schematy13 import face, posts
from schematy15 import body, deck, fins, flight, flip, pitch, rubble, streets, windows
from schematy16 import dish, lane, pots, shrub, side, spruce, tent, thujas
from schematy17 import clump, tree
from schematy18 import grid, hedge, leaves, left, lift, saddle
from schematy19 import flank, gablet, push, solar, steps
from schematy20 import cypress, hipblocks, pointed, seams, settle, shrub_row, villa
from schematy21 import jerkin, loggia, net, tiled

DATES = {
}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def prow(apex, eaves, at, parts, depth, roof, soffit, *, low, over=.7, out=.9, back=.3, verge=None, thick=.14):
    """One gable to the street over walls that stand at different depths: `parts` are (t0, t1, d, wall), left to right between the two ends `at`,
    so that a part drawn back leaves a sheltered recess for balconies under the roof, which runs out by `out` before the foremost of them."""
    ax, ay = apex
    kl, kr = (ay - eaves[0]) / (ax - at[0]), (ay - eaves[1]) / (at[1] - ax)
    y = lambda t: ay - (kl * (ax - t) if t < ax else kr * (t - ax)) - .05  # noqa: E731
    d = min(p[2] for p in parts) - out
    a, z = at[0] - over, at[1] + over
    b = [body([(t0, low), (t1, low), (t1, y(t1)), *([(ax, ay - .05)] if t0 < ax < t1 else []), (t0, y(t0))], dm, depth, wall) for t0, t1, dm, wall in parts]
    ya, yz, v = ay - kl * (ax - a), ay - kr * (z - ax), verge or roof
    far = max(p[2] for p in parts)
    b += [pitch(a, ya, ax, ay, d, depth + back, roof, thick), pitch(ax, ay, z, yz, d, depth + back, roof, thick), slab(ax - .1, ax + .1, d, depth + back, ay, ay + thick + .025, roof)]
    b += [pitch(a + .04, ya - .05, ax, ay - .06, d + .03, far, soffit, .045), pitch(ax, ay - .06, z - .04, yz - .05, d + .03, far, soffit, .045)]
    return b + [pitch(a, ya - .12, ax, ay - .12, d - .05, d, v, .27), pitch(ax, ay - .12, z, yz - .12, d - .05, d, v, .27)]


def spike(w, tm, dm, depth, across, apex, wall, inner, roof, soffit, *, k=1.22, low=8.0, out=2.0, foot=.45):
    """A flat front with its roof along the street, `across` = (eave, depth of the ridge, ridge, back eave), and beside it, from tm to w and drawn
    back to dm, balconies under one steep gable that leans far out over them."""
    y0, dr, ridge, y1 = across
    (ax, top), a = apex, tm - foot
    return saddle(0, tm, 0, dr, depth, y0, ridge, y1, low - .05, wall, roof, .35, (0, .1)) + prow(apex, (top - k * (ax - a), top - k * (w - ax)), (a, w), [(tm, w, dm, inner)], depth, roof, soffit, low=low, over=.62, out=out, back=.35)


def aside(blocks, t):
    """The same blocks t metres further along the street."""
    return flip(flip(blocks, 0), t)


def rooted(blocks, deep=.05):
    """The blocks that end in the plane of the front are let into the wall: a mapped front that runs a hair askew would else share its plane with them."""
    return [dict(b, rect_m=[*b["rect_m"][:3], deep]) if b.get("shape", "box") == "box" and b["rect_m"][2] < 0 and abs(b["rect_m"][3]) < .001 else b for b in blocks]


def cased(spec, frame, case, d=0.0, w=.16):
    """Windows in a painted band: the band stands a little out of the wall, the frame in it."""
    return [slab(s[0] - s[1] / 2 - w, s[0] + s[1] / 2 + w, d - .03, d, s[2] - w, s[3] + w, case) for s in spec] + windows(spec, frame, d - .03)


def entries(h):
    out = []
    street = streets(out, DATES)
    goryczkowa_even(street)
    goryczkowa_odd(street)
    rosiczkowa_odd(street)
    rosiczkowa_even(street)
    rysia(street)
    jagodowa_east(street)
    jagodowa_west(street)
    czeresniowa_even(street)
    czeresniowa_odd(street)
    czeresniowa_far(street)

    for e in unlined(out):
        e["params"]["blocks"] = settle(e["params"]["blocks"])
    return out


DATES.update({
    "440050159": (1988, 1998, "half of a pair of family houses with an arched porch over the garage"),
    "440050066": (1988, 1998, "half of a pair of family houses with an arched porch"),
    "440049996": (1980, 1992, "half of a two-storey pair under one flat gable"),
    "440049957": (1980, 1992, "half of a two-storey pair under one flat gable"),
    "440050077": (1985, 1996, "half of a three-storey pair with steep gables over its balconies"),
    "440050082": (1985, 1996, "half of a three-storey pair with steep gables over its balconies"),
    "440050148": (1985, 1996, "half of a three-storey pair with twin gables"),
    "440050057": (1985, 1996, "half of a three-storey pair with twin gables"),
})
RUST = "#a5523c"


def goryczkowa_even(street):
    """The north-western side: four pairs, photographed in August 2024."""
    go = street("ulica Goryczkowa", "2024-08")
    # 2
    cream, wine, clinker, iron = "#e3dcb2", "#7d2c30", "#7a4236", "#2c2c2e"
    b = saddle(2.4, 8.4, 0, 7.8, 15.4, 4.85, 8.6, 5.3, 4.4, cream, wine, .45, (.0, .4)) + prow((1.05, 8.5), (7.3, 7.3), (-.2, 2.4), [(0, 2.4, 2.4, cream)], 13.3, wine, "#6d4a40", low=6.0, over=.1, out=.5, back=0)
    b += windows([(6.0, 1.45, 2.85, 4.3, 2)], WHITE) + windows([(1.25, 1.2, 5.6, 6.95, 2), (1.25, 1.2, 2.9, 4.4, 2)], WHITE, 2.4) + tiled(5.3, 5.3, 4.0, 6.78, 7.8, 8.6, 1)
    b += [slab(2.4, 8.42, -.03, 0, 0, 2.05, clinker, pattern="brick"), slab(4.4, 7.2, -.05, -.03, .05, 1.75, "#6d4438")] + [slab(4.4, 7.2, -.06, -.05, .3 + .28 * k, .32 + .28 * k, "#533229") for k in range(5)]
    b += [arch(2.75, 4.05, 1.75, 4.4, "#8f8468", 0, .03), slab(3.0, 3.8, -.05, -.03, 1.75, 3.75, "#5a3a2c"), slab(2.42, 2.72, -.12, 0, 1.75, 3.2, cream), slab(2.4, 4.4, -1.1, 0, 0, 1.75, clinker, pattern="brick")]
    b += steps(2.5, 3.9, -4.0, -1.1, 1.75, 8, "#b5533c", iron) + fins(2.45, 2.5, -1.05, 1.75, .9, "iron", iron) + pots(4.0, 4.35, -1.0, 1.75, 2, "#c84a3c") + pots(2.5, 3.8, -.95, 2.4, 3, "#c84a3c")
    b += [on(side(8.4, 15.4), 0, 15.4, 0, 2.05, clinker, out=.03, pattern="brick")] + [q for s, y in ((4.0, 2.9), (9.0, 2.9), (7.6, 5.6)) for q in window_on(side(8.4, 15.4), s, 1.0, y, y + 1.2, WHITE)]
    b += lane((-.2, -5.0), (1.4, -5.0), "pales", "#5a5250", RUST, ("#8a7a70", .3), 1.3, 2.0) + lane((1.9, -5.0), (4.7, -5.0), "pales", "#6d6866", None, ("#8a7a70", .3), 1.25, 2.8) + lane((5.0, -5.0), (8.3, -5.0), "iron", "#4d4a4a", RUST, None, 1.45, 3.4) + lane((8.7, -5.0), (10.6, -4.8), "iron", "#4d4a4a", None, None, 1.4, 2)
    b += clump(6.4, -2.4, 1.7, 1.3, "#5f8038", "#6d9040") + clump(1.1, -4.2, 1.6, 1.7, "#7a9a3c", "#8aa848") + tree(.4, -3.4, 3.0, 1.2, 4.6, ("#7a9a4c", "#6d8c40", "#88a656"))
    go("440050159", "Kremowa połowa bliźniaka z łukowym gankiem nad garażem, ul. Goryczkowa 2", "the right half of a pair, cream render over a base of red-brown clinker under burgundy tiles: a flight of stairs with iron rails and geraniums goes up to an arched porch, beside it a white window above the brown garage door, the narrow part by the party wall under a gable of its own.",
       [22.9720958, 53.8349677], 8.4, 15.4, colors(cream, wine, WHITE, clinker, chimney="#8a4a3c"), 4.4, [flat([2.6, 8.2, .3, 15.1], wine, 4.42)], b, party=False, low=[(-1, 2.38, 2.42, 13.4, 6.0)], outer=(), rear=[(5.0, 1.8, 1.0, 2.2), (7.2, 1.0, 1.4, 1.2)], seen="the front and the right side", over=.03)
    # 4
    moss, umber = "#8aa860", "#64483c"
    b = saddle(0, 4.6, 0, 7.4, 12.8, 4.85, 8.55, 6.0, 4.4, moss, umber, .45, (.35, 0)) + prow((6.1, 8.55), (7.35, 7.35), (4.6, 7.7), [(4.6, 7.6, 1.9, moss)], 12.8, umber, "#5a4238", low=6.0, over=.12, out=.5, back=.2)
    b += windows([(6.3, 1.9, 5.45, 6.85, 2), (6.3, 1.9, 2.95, 4.45, 2)], WHITE, 1.87) + [slab(5.25, 7.35, 1.84, 1.9, a, z, WHITE) for a, z in ((5.32, 6.98), (2.82, 4.58))] + [slab(0, 4.62, -.03, 0, 0, 1.7, "#5f4a40"), slab(4.6, 7.62, 1.8, 1.9, 0, 1.7, "#5f4a40")]
    b += [arch(.5, 1.75, 1.6, 4.1, "#4a5238", 0, .03), slab(2.3, 3.4, -.05, 0, 2.7, 4.1, WHITE), slab(2.38, 3.32, -.06, -.05, 2.78, 4.02, "#4d575c"), slab(.1, 2.0, -1.2, 0, 0, 1.6, "#6d4a3c", pattern="brick")]
    b += steps(.4, 1.8, -3.7, -1.2, 1.6, 7, "#a5503c", iron) + tiled(2.0, 2.0, 3.6, 6.65, 7.4, 8.55, 1) + dish(12.2, .5, 4.4, .5, left(12.8)) + leaves(1.9, 5.0, .6, 5.0, -.15, ("#5f8038", "#6d9040", "#527030")) + clump(3.3, -.75, 3.0, 4.7, "#6d9040", "#5a7a34") + clump(2.0, -2.9, 1.8, 1.1, "#7a9a4c", "#b06a90")
    b += [q for s, y, w, z in ((9.6, 3.0, 1.1, 1.1), (4.6, 2.7, .6, 1.2), (4.6, 4.9, .6, 1.2), (8.0, 5.0, .6, 1.2), (8.6, .6, .9, .7)) for q in window_on(left(12.8), s, w, y, y + z, WHITE, across=1)] + [on(left(12.8), 0, 12.8, 0, 1.7, "#5f4a40", out=.03)]
    b += lane((-3.9, -5.0), (.0, -5.0), "iron", iron, RUST, None, 1.45, 4) + lane((.4, -5.0), (3.8, -5.0), "iron", iron, None, ("#a5523c", .35), 1.35, 3.6) + lane((3.9, -5.0), (5.3, -5.0), "iron", iron, RUST, None, 1.35, 1.6) + lane((5.6, -5.0), (7.4, -5.0), "iron", iron, RUST, ("#a5523c", .35), 1.35, 4) + clump(6.6, -4.4, 2.2, 2.0, "#8aa83c", "#7a9a3a")
    go("440050066", "Zielona połowa bliźniaka zarośnięta winem, ul. Goryczkowa 4", "the left half of the pair, moss-green render under brown tiles: red steps to an arched porch in the corner, the low front half lost under a creeper, white windows in broad white bands in the narrow gabled part; black iron between red brick piers.",
       [22.9720012, 53.8349220], 7.6, 12.8, colors(moss, umber, WHITE, "#5f4a40", chimney="#5a4a44"), 4.4, [flat([.2, 4.4, .3, 12.5], umber, 4.42)], b, party=False, low=[(4.62, 8.5, 1.92, 14, 6.0)], chimneys=[(1.4, 6.6, 9.3)], outer=(), seen="the front and the left side", over=.03)
    # 6
    sand, bark, dove = "#dbd5bc", "#4d3a34", "#93a3b5"
    lattice = lambda t0, t1, y, d: [on(((t0, d), (t1, d)), (t1 - t0) * k / 9, (t1 - t0) * k / 9 + .035, y + .1 + .28 * (k % 2), y + .55 + .28 * (k % 2), iron, out=.03, near=.0) for k in range(1, 9)]  # noqa: E731
    def flatgable(w, wall, side_t):                                           # the pair 6 and 8: one flat gable whose top is on the party wall
        y0, y1 = 8.85, 7.1
        return [body([(0, 6.3), (w, 6.3), (w, y1), (0, y0)], 0, 11.3, wall), pitch(-.0, y0 + .02, w + .95, y1 - .24 - .02, -.7, 11.7, bark, .16), slab(-.03, .06, -.03, 0, .3, 6.35, wall), pitch(-.0, y0 - .1, w + .95, y1 - .36, -.76, -.7, bark, .28)]
    b = flatgable(7.1, sand, 7.1) + windows([(2.75, 2.5, 5.45, 7.1, 3), (5.55, 1.55, 5.9, 7.0, 2), (2.75, 2.5, 2.7, 4.35, 3), (5.55, 1.55, 3.1, 4.35, 2)], WHITE)
    b += deck(.7, 4.45, 5.35, -.95, 0, "iron", iron) + lattice(.8, 4.4, 5.3, -.93) + deck(.7, 4.45, 2.6, -.95, 0, "iron", iron) + lattice(.8, 4.4, 2.55, -.93) + [slab(0, 7.1, -.03, 0, 0, .8, bark), slab(7.0, 7.1, -.1, 0, 0, 6.9, bark)]
    R = side(7.1, 11.4)
    b += [on(R, 3.3, 4.2, 2.4, 4.4, "#5a4238", out=.05), slab(7.1, 8.3, 2.9, 5.0, 2.2, 2.4, "#6d5a50"), *(slab(7.15, 8.2, .3 + .32 * k, .3 + .32 * (k + 1), .25 * k, .28 + .27 * k, "#5f4840") for k in range(8)), *grid(((8.25, .2), (8.25, 5.0)), 2.6, 4.8, 2.4, .95, "iron", iron), *(on(((8.25, .2), (8.25, 5.0)), .3 * k, .3 * k + .04, .25 * k, .25 * k + 1.0, iron) for k in range(9))]
    b += window_on(side(8.0, 11.4), 7.4, .7, 3.4, 4.3, WHITE, across=1) + window_on(side(8.0, 11.4), 7.4, .7, 5.4, 6.2, WHITE, across=1)
    b += lane((-.1, -5.6), (3.5, -5.6), "pales", bark, RUST, ("#a5523c", .3), 1.35, 3.6) + lane((3.6, -5.6), (6.7, -5.6), "pales", bark, RUST, ("#a5523c", .3), 1.35, 3.1) + lane((7.1, -5.6), (8.1, -5.6), "pales", bark, None, None, 1.3, 1.2) + lane((8.4, -5.6), (8.4, -1.0), "pales", bark, None, None, 1.3, 2.2)
    b += clump(1.0, -4.0, 3.0, 2.6, "#6d8c4c", "#7f9c5c") + clump(3.9, -3.4, 2.4, 2.9, "#5f7f40", "#6d9048") + cypress(5.4, -1.4, 1.2, 2.3, ("#3f5c34", "#4a683c", "#36522c")) + cypress(6.4, -1.2, 1.1, 2.5, ("#3f5c34", "#4a683c", "#36522c")) + [slab(.2, .5, 2.0, 2.3, 8.7, 9.5, "#8f8f8c")]
    go("440049996", "Kremowa połowa bliźniaka z kutymi balkonami, ul. Goryczkowa 6", "the right half of a two-storey pair under one flat gable with deep brown eaves: cream render, two balconies of wrought iron one above the other, white windows in threes; a dark stair on the right side leads up to the door under the eave; brown pales between red brick piers behind two clipped thujas and bushes.",
       [22.9718177, 53.8348371], 8.0, 11.4, colors(sand, bark, WHITE, bark, chimney="#6d5a50"), 6.3, [flat([.2, 6.9, .2, 11.2], bark, 6.32)], b, party=False, low=[(7.12, 9, 5.4, 12, 6.8)], chimneys=[(1.4, 8.2, 9.5)], outer=(), seen="the front and the right side", over=.03)
    # 8, turned round
    b = flatgable(7.0, dove, 7.0) + windows([(1.95, 2.3, 5.45, 7.1, 3), (5.05, 1.5, 5.9, 7.0, 2), (1.95, 2.3, 2.7, 4.35, 3), (5.05, 1.5, 3.1, 4.35, 2)], WHITE)
    b += deck(.2, 3.65, 5.35, -.95, 0, "iron", "#6d4a3c") + deck(.2, 3.65, 2.6, -.95, 0, "iron", "#4a4040") + [slab(6.9, 7.0, -.1, 0, 0, 6.9, bark), slab(0, 7.0, -.03, 0, 0, .8, "#5f6a75")] + dish(.8, .75, 7.3, .5, None, "#d8dad9")
    R = side(7.0, 11.3)
    b += [on(R, 4.0, 4.95, 2.2, 4.3, "#4d3f3a", out=.05, near=-.05), slab(7.0, 8.2, 3.4, 5.4, 2.0, 2.2, "#7f8a94"), *(slab(7.05, 8.1, .5 + .36 * k, .5 + .36 * (k + 1), .22 * k, .26 + .24 * k, "#7f8a94") for k in range(8)), *grid(((8.15, .5), (8.15, 5.4)), 2.9, 4.9, 2.2, .95, "iron", iron), *(on(((8.15, .5), (8.15, 5.4)), .33 * k, .33 * k + .04, .23 * k, .23 * k + 1.0, iron) for k in range(9))]
    b += window_on(R, 1.8, 1.0, 5.7, 6.7, WHITE) + window_on(R, 1.8, 1.0, 3.0, 4.2, WHITE) + window_on(R, 6.6, .9, 4.0, 4.9, WHITE) + [on(R, 6.0, 11.3, 5.0, 5.35, "#e5e5e0", out=.9, near=-.05)] + [slab(3.4, 4.1, 3.3, 4.0, 7.8, 9.7, "#6d4a3c")]
    b += hedge(1.4, 7.4, -6.05, 1.5, 0, 3.1, ("#6d9a34", "#5a8a2c", "#7fa63f"))
    b += lane((.0, -5.6), (3.3, -5.6), "pales", bark, RUST, ("#a5523c", .3), 1.35, 3.4) + lane((3.4, -5.6), (7.2, -5.6), "pales", bark, RUST, ("#a5523c", .3), 1.35, 4) + lane((7.4, -5.6), (8.5, -5.6), "pales", bark, RUST, None, 1.3, 1.2) + lane((8.8, -5.6), (12.4, -5.6), "pales", bark, None, None, 1.35, 3.8)
    b += [face(((8.3, -1.4), (13.6, -1.0)), [(1.8 * k, 1.4), (1.8 * k + 1.7, 1.4), (1.8 * k + 1.5, 1.75), (1.8 * k + .85, 1.95), (1.8 * k + .2, 1.75)], "#a58a6c", out=.02) for k in range(3)] + [on(((8.3, -1.4), (13.6, -1.0)), 0, 5.3, .1 + .33 * k, .36 + .33 * k, "#8a6d54") for k in range(4)]
    go("440049957", "Niebieskoszara połowa bliźniaka za ścianą wina, ul. Goryczkowa 8", "the left half of the pair in blue-grey render, plainer iron on its two balconies, a white dish on the upper one; the garden fence of brown pales and brick piers has disappeared under a wall of creeper up to the first floor; the stair to the door on the left side under a white beam, towards the neighbour a woven timber screen with arched tops.",
       [22.9717344, 53.8347909], 7.0, 11.3, colors(dove, bark, WHITE, "#5f6a75", chimney="#6d4a3c"), 6.3, [flat([.2, 6.8, .2, 11.1], bark, 6.32)], rooted(b), mirror=True, party=False, outer=(), seen="the front and the left side", over=.03)
    # 10
    oat, salmon, choco = "#dcd3c6", "#cc8f78", "#4a3632"
    b = spike(7.8, 4.25, 1.35, 10.1, (9.05, 5.2, 11.35, 9.0), (6.0, 11.55), oat, oat, choco, "#5a4038") + windows([(2.45, 1.75, 7.0, 8.4, 2), (2.45, 1.75, 4.2, 5.6, 2), (2.45, 1.7, 1.45, 2.8, 2)], WHITE) + windows([(6.1, 1.4, 6.6, 8.5, 2), (6.1, 1.4, 4.1, 5.5, 2), (6.2, 1.2, 1.5, 2.8, 1)], WHITE, 1.35)
    b += [slab(3.55, 4.25, -.02, 0, .9, 8.95, salmon), slab(4.23, 4.27, 0, 1.35, .5, 9.6, salmon), slab(0, 4.27, -.03, 0, 0, .6, "#7a5a50"), slab(-.05, .05, -.1, 0, .3, 9.0, choco), face(((0, 1.33), (30, 1.33)), [(5.65, 9.75), (6.35, 9.75), (6.0, 10.35)], "#3a3230", out=.04)]
    b += deck(4.27, 8.35, 6.4, -.55, 1.35, "iron", iron) + deck(4.27, 8.35, 3.65, -.55, 1.35, "iron", "#8f9294") + [slab(5.0, 5.9, -.35, .15, 6.42, 7.2, "#3a3a3c")]
    R = side(7.8, 10.1)
    b += [on(R, 1.4, 2.5, .1, 8.6, salmon, out=.02), on(R, 8.9, 10.1, .1, 8.6, salmon, out=.02)] + window_on(R, 5.6, .6, 4.5, 5.6, WHITE, across=1) + window_on(R, 5.6, .6, 1.7, 2.8, WHITE, across=1)
    b += lane((.5, -5.6), (3.5, -5.6), "pales", choco, RUST, ("#a5523c", .3), 1.35, 3.2) + lane((3.6, -5.6), (6.8, -5.6), "pales", choco, RUST, ("#a5523c", .3), 1.35, 3.4) + lane((7.0, -5.6), (8.2, -5.6), "pales", choco, None, None, 1.3, 1.2) + lane((8.5, -5.6), (11.6, -5.6), "pales", choco, RUST, None, 1.35, 3.2)
    b += [q for t, w, y in ((1.2, 1.1, 1.5), (2.2, 1.1, 1.5), (3.7, 1.9, 2.9), (5.0, 1.0, 1.4), (6.4, 2.0, 2.7)) for q in cypress(t, -3.4, w, y, ("#4f7a34", "#5a863c", "#466d2e"))] + clump(.2, -3.6, 1.6, 2.2, "#8aa070", "#7a9460")
    go("440050077", "Połowa trzypiętrowego bliźniaka z łososiowym pasem i stromym szczytem, ul. Goryczkowa 10", "the right half of a tall pair: a flat front with three storeys of white windows, a salmon band at its edge, and drawn back beside it the balconies under a steep pointed gable of dark tiles that leans far out over them, a small triangular window in its top; thujas clipped to different heights behind brown pales and brick piers.",
       [22.9715756, 53.8346874], 7.8, 10.1, colors(oat, choco, WHITE, "#7a5a50", chimney="#a5553c"), 8.0, [flat([.2, 7.6, 1.6, 9.9], choco, 8.02)], b, party=False, chimneys=[(1.6, 5.0, 11.9)], outer=(), rear=[(2.0, 1.4, 1.5, 1.3), (2.0, 1.4, 4.3, 1.3), (6.0, 1.2, 4.3, 1.3), (6.0, 1.2, 1.5, 1.3)], seen="the front and the right side", over=.03)
    # 12
    pearl, slate, graph = "#cfd0d3", "#38434a", "#3b4248"
    b = spike(7.9, 4.3, 1.4, 10.1, (9.05, 5.2, 11.35, 9.0), (6.0, 11.55), pearl, "#c4c0ba", graph, "#4a4644") + windows([(1.8, 1.8, 7.05, 8.35, 2), (1.8, 1.8, 4.15, 5.5, 2), (1.8, 1.9, 1.35, 2.75, 2)], WHITE) + windows([(6.0, 1.9, 6.6, 8.5, 2), (5.7, 1.6, 4.1, 5.5, 2), (5.8, 1.7, 1.4, 2.8, 2)], WHITE, 1.4)
    b += [slab(.85, 2.75, -.035, 0, a, z, slate) for a, z in ((8.4, 9.0), (5.55, 7.0), (2.95, 4.1))] + [slab(-.05, .05, -.1, 0, .3, 9.0, "#4a3a36"), slab(0, 4.3, -.05, 0, 0, 3.0, "#a9adb3"), slab(4.3, 7.9, 1.36, 1.4, 0, 3.0, "#a9adb3"), face(((0, 1.38), (30, 1.38)), [(5.65, 9.75), (6.35, 9.75), (6.0, 10.35)], "#3a3230", out=.04)]
    b += [slab(4.32, 8.5, -.5, 1.4, y - .17, y, "#d5d5d6") for y in (3.65, 6.4)]
    for y in (3.65, 6.4):                                                     # glass between flat uprights
        b += [slab(4.35, 8.45, -.46, -.44, y + .08, y + .95, "#8fa3ad"), slab(4.32, 8.5, -.48, -.42, y + .95, y + 1.0, "#3a3e42"), slab(8.44, 8.46, -.44, 1.3, y + .08, y + .95, "#8fa3ad"), slab(8.42, 8.48, -.48, 1.35, y + .95, y + 1.0, "#3a3e42")] + [slab(t - .025, t + .025, -.49, -.43, y, y + 1.0, "#3a3e42") for t in (4.37, 5.7, 7.1, 8.45)]
    b += [q for t in (4.9, 7.9) for q in clump(t, -.55, .75, .9, "#7f9a4c", "#c8a040", 6.5)] + [slab(4.5, 5.2, 1.1, 1.36, 8.6, 9.1, "#c9cbcb"), slab(5.6, 6.2, -.55, -.4, 7.1, 7.4, "#6d4a3c")]
    R = side(7.9, 10.1)
    b += [on(R, 3.2, 4.3, .3, 8.4, slate, out=.02)] + window_on(R, 6.8, .7, 4.4, 5.5, WHITE, across=1) + tiled(4.9, 4.9, 4.0, 9.8, 6.0, 9.9, 0)
    b += lane((.0, -5.6), (3.6, -5.6), "pales", "#5f3230", RUST, ("#a5523c", .3), 1.35, 4) + lane((3.9, -5.6), (6.9, -5.6), "pales", "#5f3230", RUST, ("#a5523c", .3), 1.35, 3.4) + lane((7.2, -5.6), (8.3, -5.6), "iron", "#5f3230", RUST, None, 1.3, 1.2)
    b += clump(1.8, -3.0, 1.7, .9, "#8aa848", "#9ab858") + clump(6.4, -3.0, 1.2, .8, "#7f9a5c", "#b0a060") + clump(4.4, -3.4, .8, .8, "#a5b060", "#c0a858") + clump(9.4, -3.2, 2.8, 2.0, "#a5b48c", "#8aa070")
    go("440050082", "Połowa bliźniaka z grafitowymi polami i szklanymi balkonami, ul. Goryczkowa 12", "the left half of the pair after a renovation: pale grey render with graphite fields between the windows, balconies with panes of glass and hanging baskets drawn back under the steep pointed gable, now under graphite seamed sheet; on the white left side one more graphite strip; red-brown pales between brick piers.",
       [22.9714887, 53.8346397], 7.9, 10.1, colors(pearl, graph, WHITE, "#a9adb3", chimney="#3b4248"), 8.0, [flat([.2, 7.7, 1.6, 9.9], graph, 8.02)], b, mirror=True, party=False, chimneys=[(1.6, 5.4, 12.0)], outer=(), rear=[(2.0, 1.4, 1.5, 1.3), (2.0, 1.4, 4.3, 1.3), (6.0, 1.2, 4.3, 1.3), (6.0, 1.2, 1.5, 1.3)], seen="the front and the left side", over=.03)
    # 14
    peach, apricot, mocha, night, tile = "#dfb193", "#d99258", "#7d5c4e", "#2e2c2c", "#7a5f46"
    def twins(w, tm, dm, wall, inner, roof, soffit, verge, *, k=.94, ax=4.2, top=11.45):  # the pair 14 and 16: a tall gable over the whole of each half, the ridge of the house across behind it
        return saddle(0, 3.4, .4, 5.2, 10.1, 7.7, 11.05, 7.7, 7.2, wall, roof, .25, (0, 0)) + prow((ax, top), (top - k * ax, top - k * (w - ax)), (0, w), [(0, tm, 0, wall), (tm, w, dm, inner)], 10.1, roof, soffit, low=7.2, over=0, out=1.0, back=.4, verge=verge) + [pitch(w - .02, top - k * (w - ax), w + 1.05, top - k * (w + 1.05 - ax), -1.0, 10.5, roof), pitch(w - .02, top - k * (w - ax) - .12, w + 1.05, top - k * (w + 1.05 - ax) - .12, -1.05, -1.0, verge, .27), pitch(w - .02, top - k * (w - ax) - .05, w + 1.0, top - k * (w + 1.0 - ax) - .05, -.97, dm, soffit, .045)]
    b = twins(7.8, 4.2, 1.3, peach, apricot, tile, "#4d3c34", night) + cased([(2.75, 1.25, 7.35, 8.75, 1), (2.6, 1.75, 4.45, 5.95, 2), (2.6, 1.5, 1.65, 3.0, 2)], night, mocha, 0, .15) + cased([(5.7, 1.2, 6.55, 8.7, 1), (6.1, 1.7, 3.9, 5.95, 2), (6.1, 1.75, 1.7, 3.0, 2)], night, mocha, 1.3, .12)
    b += [slab(1.8, 3.4, -.075, -.07, 4.6 + .22 * k, 4.66 + .22 * k, "#d5d3cf") for k in range(6)] + [slab(0, 4.2, -.035, 0, 3.4, 3.52, mocha), slab(0, 4.2, -.045, 0, 0, .5, "#7a6a60"), slab(4.18, 4.22, 0, 1.3, .3, 11.2, "#e0a070")]
    for y in (3.75, 6.4):
        b += [slab(4.24, 8.2, -.45, 1.3, y - .17, y, "#c9b8a8")] + fins(4.3, 8.15, -.38, y, 1.0, "boards", night) + [slab(8.13, 8.17, -.38, 1.3, y + .12 + .25 * k, y + .27 + .25 * k, night) for k in range(4)]
    b += window_on(side(7.8, 12.7), 6.2, .8, 4.4, 5.6, night, across=1) + [slab(5.4, 7.0, -.9, -.2, 0, 1.0, "#d8d6d2")]
    b += lane((-1.0, -5.4), (3.6, -5.4), "iron", "#6d4438", "#8a625a", ("#8a7a72", .35), 1.35, 4.6, wide=.5) + lane((3.6, -5.4), (7.2, -5.4), "iron", "#6d4438", "#8a625a", ("#8a7a72", .35), 1.3, 3.6, wide=.5) + lane((7.5, -5.4), (9.0, -5.4), "iron", "#6d4438", "#8a625a", None, 1.4, 1.6, wide=.5)
    b += tree(2.0, -2.6, 3.2, .5, 4.2, ("#5f8038", "#6d9044", "#527230")) + clump(5.4, -3.2, 3.0, 1.7, "#7f9a50", "#93ab5c") + clump(.8, -3.8, 2.0, 1.2, "#6d8c40", "#c8a83c")
    go("440050148", "Brzoskwiniowa połowa bliźniaka z drewnianymi balkonami, ul. Goryczkowa 14", "the right half of a pair with a tall gable over each half: peach render with brown bands round black windows, the right part drawn back in a stronger orange behind balconies of dark level boards, all under one broad overhanging slope; rusty iron arches between brown piers.",
       [22.9713052, 53.8345565], 7.8, 12.7, colors(peach, tile, night, "#7a6a60", chimney="#6d4a3c"), 7.2, [flat([.2, 7.6, 1.5, 9.9], tile, 7.22)], b, party=False, low=[(-1, 2.38, 10.15, 14, .05), (2.4, 9, 10.15, 14, 4.8)], outer=(), seen="the front", over=.03)
    # 16
    ash, steel, wood = "#a7abb0", "#46535a", "#6d3d2c"
    b = twins(8.1, 4.4, 1.35, ash, "#b3b5b7", steel, "#5a4038", steel, ax=4.25, top=11.35) + windows([(2.0, 1.2, 7.2, 8.7, 3), (1.75, 1.55, 4.5, 6.0, 3), (1.75, 1.5, 1.6, 3.0, 3)], WHITE)
    b += windows([(6.4, 1.4, 6.9, 8.5, 2), (6.4, 1.6, 4.3, 5.9, 2), (6.2, 1.9, 1.5, 3.0, 2)], WHITE, 1.35) + [slab(4.65, 5.4, 1.3, 1.35, y, y + 2.05, wood) for y in (3.75, 6.35)] + [slab(4.38, 4.42, 0, 1.35, .3, 11.1, "#9a9ea3"), slab(0, 4.4, -.03, 0, 0, .5, "#7a4a3e"), slab(4.4, 8.1, 1.3, 1.35, 0, .5, "#7a4a3e"), slab(-.05, .05, -.1, 0, .3, 7.8, "#5a3a32")]
    b += deck(4.44, 8.5, 6.3, -.55, 1.35, "iron", "#5a4640", "#b5b3ae") + deck(4.44, 8.5, 3.65, -.55, 1.35, "iron", "#5a4640", "#b5b3ae") + [slab(6.2, 7.0, 6.6, 7.4, 9.0, 10.6, "#4a5054")]
    b += hedge(.6, 6.0, -5.0, 1.1, 0, 1.9, ("#6d9a34", "#7aa83c", "#5f8a2e")) + cypress(1.8, -2.8, 1.1, 2.6, ("#7f9a4c", "#8aa858", "#6d8a40")) + lane((-.4, -5.7), (6.6, -5.7), "pales", "#4a3a34", "#c9c2b4", ("#c9c2b4", .25), 1.35, 3.4) + lane((7.0, -5.7), (10.6, -5.7), "iron", "#4a3a34", "#c9c2b4", None, 1.4, 3.8) + spruce(9.7, -3.2, 3.6, 8.6, "#6d8c8a")
    go("440050057", "Szara połowa bliźniaka za srebrnym świerkiem, ul. Goryczkowa 16", "the left half of the pair, still in grey cement under graphite seamed sheet: white windows of three lights in the high gable wall, beside it two balconies of dark iron with brown doors under the wide slope; a silver spruce, a clipped hedge, dark pales between piers of pale brick.",
       [22.9712177, 53.8345073], 8.1, 10.1, colors(ash, steel, WHITE, "#7a4a3e", chimney="#4a5054"), 7.2, [flat([.2, 7.9, 1.6, 9.9], steel, 7.22)], b, mirror=True, party=False, outer=(), seen="the front and the left side", over=.03)


DATES.update({
    "440049567": (2010, 2018, "low house under seamed sheet"),
    "440050020": (1980, 1992, "half of a two-storey pair under one flat gable"),
    "440050014": (1980, 1992, "half of a two-storey pair under one flat gable"),
    "440049675": (1982, 1994, "half of a stepped pair with a band of windows under the roof"),
    "440050183": (1982, 1994, "half of a stepped pair with a band of windows under the roof"),
    "440049835": (1982, 1994, "half of a pair with a steep side slope"),
    "440050161": (1982, 1994, "half of a pair with a steep side slope"),
})


def goryczkowa_odd(street):
    """The south-eastern side: a house of its own and three pairs, photographed in August 2024."""
    go = street("ulica Goryczkowa", "2024-08")
    # 1
    chalk, coal, taupe = "#e6e2d8", "#3a3f45", "#857a72"
    b = saddle(0, 10, .1, 5.6, 11.5, 2.75, 7.25, 2.9, 2.3, chalk, coal, .45, (.35, .35)) + seams(-.35, 10.35, -.35, 5.6, 2.4, 7.25, "#2f343a", .48) + gablet(2.5, 6.3, 1.2, 4.6, 3.55, 5.7, 7.05, chalk, coal, over=.5, out=.5)
    b += windows([(4.6, 1.3, 3.9, 5.2, 2)], WHITE, 1.2) + windows([(8.0, 1.25, .95, 2.3, 2)], WHITE) + [slab(2.45, 6.35, 1.1, 1.22, 3.3, 3.62, coal), slab(.95, 2.95, -.03, 0, .02, 2.2, "#26282c"), *(slab(.95, 2.95, -.04, -.03, .4 + .45 * k, .42 + .45 * k, "#3a3d42") for k in range(4))]
    b += [slab(3.8, 6.4, .5, .62, .05, 2.4, taupe), slab(4.2, 5.2, .46, .5, .05, 2.15, "#2a2b2e"), slab(4.62, 4.78, .44, .46, .5, 1.9, "#9aa0a3"), *(slab(3.8, 6.4, .48, .5, y, y + .04, "#d5d0c8") for y in (.55, 1.15, 1.75)), slab(6.7, 6.75, -.02, 0, 1.75, 2.1, "#33353a")]
    b += [slab(8.75, 9.25, 4.9, 5.5, 5.6, 8.0, coal), *(slab(8.72, 9.28, 4.87, 4.9, 6.75 + .12 * k, 6.79 + .12 * k, "#565c63") for k in range(10)), slab(.0, .1, -.4, -.3, .1, 2.5, coal), slab(9.6, 9.7, -.4, -.3, .1, 2.5, coal)]
    b += [q for s, w, y, z in ((3.0, 1.0, 1.0, 1.3), (7.4, .9, 1.0, 1.3), (5.4, 1.0, 4.0, 1.2)) for q in window_on(side(10, 10.3), s, w, y, y + z, WHITE)]
    b += lift([q for a, z in ((-.4, .7), (3.3, 4.6), (7.0, 8.2), (10.1, 11.5)) for q in (slab(a, z, -5.65, -5.3, 0, 1.5, chalk), slab(a - .06, z + .06, -5.72, -5.24, 1.5, 1.58, "#a5a099"))] + [q for a, z in ((.8, 3.2), (4.7, 6.9), (8.3, 10.0)) for q in (*(slab(a, z, -5.5, -5.46, .12 + .13 * k, .2 + .13 * k, "#3d4045") for k in range(10)), slab((a + z) / 2 - .03, (a + z) / 2 + .03, -5.52, -5.44, .05, 1.42, "#33363a"), slab(a, z, -5.55, -5.4, 0, .1, "#b5b0a8"))], -.6)
    b += clump(4.0, -3.4, 2.6, 1.3, "#7f9a48", "#93ab5a") + clump(7.6, -3.3, 3.2, 1.5, "#7f9a48", "#93ab5a") + [q for k in range(5) for q in cypress(11.3 + .3 * k, 1.5 + 1.5 * k, 1.1, 2.5, ("#4a6a30", "#557838", "#405e2a"))]
    go("440049567", "Biały dom pod grafitową blachą, ul. Goryczkowa 1", "a low house in white render under a steep roof of graphite seamed sheet with a broad gabled dormer: a black garage door at the left, the entrance in a brown field drawn back under the eave, a chimney clad like the roof; graphite level bars between broad white walls, weeping willows behind them.",
       [22.9721479, 53.8347415], 10.0, 11.5, colors(chalk, coal, WHITE, "#c9c5bc", chimney=coal), 2.3, [flat([.2, 9.8, .8, 10.1], coal, 2.32)], b, party=False, low=[(3.82, 6.38, -1, .58, .05)], outer=(), seen="the front and the edge of the right side", over=.03)

    def shed(w, wall, roof, y0=8.65, y1=6.75):                                 # the pair 3 and 3a: one flat gable, its top on the party wall
        return [body([(0, 6.0), (w, 6.0), (w, y1), (0, y0)], 0, 11.5, wall), pitch(0, y0 + .02, w + .9, y1 - .27, -.6, 11.8, roof, .16), pitch(0, y0 - .1, w + .9, y1 - .39, -.66, -.6, roof, .28)]
    # 3a, turned round
    mint, fern, clay, iron = "#b3cda0", "#4f7a48", "#c9a564", "#26282a"
    b = shed(7.0, mint, "#4f5a5f") + cased([(5.95, 1.35, 5.75, 6.75, 2), (5.85, 1.4, 3.2, 4.6, 2)], WHITE, fern, 0, .22) + cased([(2.6, 2.4, 5.1, 7.1, 3), (2.6, 2.4, 2.35, 4.45, 3)], WHITE, fern, 0, .16)
    b += [slab(0, 7.0, -.02, .04, 0, 2.05, fern), slab(6.7, 7.02, -.03, 0, 0, 6.8, fern), slab(0, 7.0, -.015, 0, 4.98, 5.03, "#8aa57a"), slab(4.9, 6.9, -.05, 0, 0, 1.95, clay, pattern="brick"), slab(5.1, 5.8, -.07, -.05, .1, 1.9, "#8d9598"), slab(2.0, 3.1, -.05, -.02, .9, 1.7, "#4d575c"), slab(6.95, 7.05, -.1, 0, 0, 6.4, "#4a4f4e")]
    b += deck(.55, 4.6, 5.05, -1.0, 0, "iron", iron) + deck(.3, 4.3, 2.3, -1.2, 0, "iron", iron) + flight(6.9, 4.3, .1, 2.25, -1.2, -.2, "#8a9a80", 8, iron)
    b += [q for s, y in ((2.6, 5.2), (2.6, 2.4)) for q in (on(side(7.0, 11.5), s - .5, s + .5, y - .2, y + 1.15, fern, out=.03), *window_on(side(7.0, 11.5), s, .7, y, y + .95, WHITE, out=.06, across=1))] + [on(side(7.0, 11.5), 0, 6.2, 0, 2.05, fern, out=.03), on(side(7.0, 11.5), 3.4, 4.3, .1, 2.0, "#7a3a2c", out=.06), *window_on(side(7.0, 11.5), 1.6, .5, .6, 1.7, WHITE, across=1), slab(7.3, 7.36, -.4, -.34, 0, 6.3, "#4a4f4e")]
    b += lift(lane((-.4, -5.3), (3.6, -5.3), "iron", iron, clay, (clay, .5), 1.35, 4, wide=.55) + lane((3.6, -5.3), (7.2, -5.3), "iron", iron, clay, (clay, .5), 1.35, 3.6, wide=.55) + lane((7.6, -5.3), (9.2, -5.3), "iron", iron, clay, None, 1.3, 1.6, wide=.55), -.55)
    b += cypress(2.0, -2.0, 1.2, 3.5, ("#6d9a44", "#7aa84e", "#5f8a3a")) + clump(8.6, -4.0, 2.4, 1.6, "#b5a848", "#a59a3c") + clump(5.2, -3.6, 2.2, 1.5, "#5f8038", "#c06a78") + clump(3.6, -3.0, 1.6, 1.8, "#7f9a4c", "#d0708a")
    go("440050020", "Zielona połowa bliźniaka z obwiedzionymi oknami, ul. Goryczkowa 3a", "the left half of a pair under one flat gable: pale green render with every window and the corner banded in dark green, broad balcony doors on both floors behind black iron, an outer stair along the front to the lower one, yellow brick round the way into the basement; black iron between yellow brick piers.",
       [22.9719556, 53.8346320], 7.9, 11.5, colors(mint, "#4f5a5f", WHITE, fern, chimney="#8a8f8f"), 6.0, [flat([.2, 6.8, .2, 11.3], "#4f5a5f", 6.02)], b, mirror=True, party=False, low=[(7.02, 9, 6.15, 12, 5.9)], chimneys=[(1.5, 6.8, 9.6)], outer=(), seen="the front and the left side", over=.03)
    # 3
    straw, grey, brown = "#dfd296", "#55606a", "#5a4236"
    b = shed(7.05, straw, grey) + windows([(5.6, 1.45, 5.5, 6.5, 2), (5.65, 1.4, 3.0, 4.35, 2)], brown) + cased([(2.3, 1.9, 5.1, 7.0, 3), (2.3, 2.2, 2.4, 4.4, 3)], brown, "#e5e0c8", 0, .12)
    b += deck(.5, 4.1, 5.05, -1.0, 0, "iron", "#4a3a32") + deck(.4, 4.0, 2.3, -1.0, 0, "iron", "#4a3a32") + rubble(((0, 0), (7.05, 0)), 0, 7.05, 0, 2.0, "#8d8b84", ("#a9a79e", "#9a978d", "#b5b3aa"), .5, .02) + [slab(5.2, 6.95, -.055, -.03, .1, 1.95, "#4a4a48"), slab(6.95, 7.07, -.08, 0, 0, 6.6, "#4a4f55"), slab(1.6, 2.7, -.06, -.02, .8, 1.7, "#4d575c")]
    R = side(7.6, 11.5)
    b += [on(side(7.05, 5.8), 0, 5.7, 2.0, 6.7, "#f0efec", out=.02), on(R, 5.8, 11.5, 0, 6.5, "#f0efec", out=.02)] + [q for s, y in ((4.6, 3.0), (3.0, 5.0)) for q in window_on(side(7.05, 5.8), s, .45, y, y + .95, brown, across=1)] + window_on(R, 8.0, .8, 3.2, 4.3, brown, across=1) + rubble(side(7.05, 5.8), .1, 5.7, 0, 2.0, "#8d8b84", ("#a9a79e", "#9a978d", "#b5b3aa"), .55, .03)
    b += lift(lane((-.2, -5.2), (4.9, -5.2), "iron", iron, None, None, 1.5, 2.5) + lane((5.0, -5.2), (6.2, -5.2), "iron", iron, "#33363a", None, 1.55, 1.4, wide=.12) + lane((6.3, -5.2), (11.2, -5.2), "iron", iron, "#33363a", None, 1.6, 2.5, wide=.12), -.5)
    b += tree(3.0, -3.0, 3.4, .8, 6.9, ("#6d8c44", "#7f9c54", "#5a7a38")) + tree(5.0, -3.7, 3.0, .4, 3.4, ("#93a84c", "#a5b65c", "#7f9a44")) + clump(1.0, -3.8, 2.4, 2.0, "#5a7a38", "#6d8c44") + clump(4.4, -4.6, 1.5, 2.2, "#7f8a54", "#a5805a")
    go("440050014", "Słomkowa połowa bliźniaka na kamiennym cokole, ul. Goryczkowa 3", "the right half of the pair, straw-coloured with brown windows and a white side wall, its ground floor faced with broken grey stone; two balconies behind a pear tree and a maple, tall wrought-iron gates with an arched top.",
       [22.9718699, 53.8345842], 7.6, 11.5, colors(straw, grey, brown, "#8d8b84", chimney="#8a8f8f"), 6.0, [flat([.2, 6.85, .2, 11.3], grey, 6.02)], b, party=False, low=[(7.08, 9, 5.65, 12, 5.9)], chimneys=[(1.0, 6.6, 9.5)], outer=(), seen="the front between the trees and the right side", over=.03)

    def stepped(w, tm, wall, roof, inner, *, dm=1.8, dp=11.2):                # the pair 5 and 7: a wing under a long slope and, drawn back, a storey with a band of windows under the roof
        b = saddle(tm, w, 0, 6.8, dp, 5.85, 9.75, 6.7, 5.3, wall, roof, .4, (0, .55)) + saddle(0, tm, 3.7, 7.0, dp, 7.75, 9.6, 7.7, 5.3, inner, roof, .3, (0, 0))
        return b + [sheet(0, tm, dm - 1.75, 3.8, 5.8, 6.45, roof, over=.08), slab(0, tm, dm, 3.75, 5.2, 5.85, inner), slab(tm - .02, tm + .12, 0, 3.7, 5.3, 5.9, inner)]
    # 5
    cement, copper, stove = "#97938a", "#a5503a", "#5a4438"
    b = stepped(7.7, 3.6, cement, copper, "#a09c92") + seams(3.6, 8.25, -.4, 6.8, 5.62, 9.75, "#8d4230", .42) + seams(0, 3.6, 3.4, 7.0, 7.58, 9.6, "#8d4230", .42) + windows([(5.7, 1.4, 3.35, 4.7, 2), (5.6, 1.4, 1.0, 2.1, 2)], brown)
    b += windows([(1.85, 2.2, 3.35, 4.75, 3), (2.0, 1.6, .9, 2.0, 2)], WHITE, 1.8) + [slab(.6, 3.0, 3.68, 3.75, 6.75, 7.4, stove), *(slab(.7 + .75 * k, 1.35 + .75 * k, 3.66, 3.68, 6.82, 7.33, "#4d575c") for k in range(3))] + [slab(3.55, 3.68, -.1, 0, .1, 5.8, "#8d4230"), slab(3.52, 3.6, 0, 1.8, 0, 5.85, "#dcdad5"), slab(2.6, 3.3, 6.6, 7.2, 9.3, 10.0, "#5a5a58")]
    b += rubble(side(7.7, 11.3), .1, 11.2, 0, 1.8, "#a09c92", ("#b5b1a5", "#a59f92", "#c0bcb0"), .5, .03) + window_on(side(7.7, 11.3), 3.0, 1.0, 3.4, 4.6, brown)
    b += lane((-.3, -5.2), (3.2, -5.2), "pales", "#7a3a30", "#c9c3b5", ("#a5a096", .15), 1.35, 3.5) + lane((3.2, -5.2), (8.0, -5.2), "pales", "#7a3a30", "#c9c3b5", ("#a5a096", .15), 1.35, 4.8) + lane((8.4, -5.2), (11.6, -5.2), "pales", "#7a3a30", None, None, 1.4, 3.2)
    b += clump(8.0, -2.9, 3.6, 2.9, "#5a8a34", "#6d9c3c") + tree(5.4, -2.2, 3.4, .3, 4.0, ("#6d8c44", "#7f9c54", "#5f7f3a")) + tree(1.6, -2.6, 4.0, .4, 3.6, ("#7a9a48", "#8aaa58", "#6d8a40")) + clump(3.4, -3.8, 1.4, 1.2, "#d5d8c0", "#8aa060")
    go("440049675", "Szara połowa bliźniaka pod ceglastą blachą, ul. Goryczkowa 5", "the left half of a pair of stepped houses, never painted: grey cement with brown window frames under brick-red sheet; the wing at the left runs up to the ridge in one slope, the part beside it stands back and carries a band of small windows under the roof; lilac and thuja behind brown pales and piers of white brick.",
       [22.9717009, 53.8344876], 8.3, 13.7, colors(cement, copper, WHITE, "#8a867c", chimney="#5a5a58"), 5.3, [flat([.2, 7.5, 2.0, 11.0], copper, 5.32)], b, mirror=True, party=False, low=[(7.72, 9, -1, 14, 5.2), (-1, 7.7, 11.32, 14, 2.4)], outer=(), seen="the front above the bushes and the edge of the left side", over=.03)
    # 7
    snow, jet, base = "#eeeeec", "#3f3c39", "#7a5a48"
    b = stepped(8.05, 4.0, snow, jet, snow) + [sheet(4.0, 8.6, .55 * k - .3, .55 * k - .24, 5.72 + .315 * k, 5.76 + .315 * k, "#2f2d2b", over=0, thick=.16) for k in range(1, 13)]
    b += windows([(5.9, .95, 3.3, 4.75, 2), (6.0, .9, 1.0, 2.0, 1)], WHITE) + windows([(1.45, 1.6, 3.3, 4.7, 2), (2.7, .8, 2.65, 4.7, 1), (1.6, 1.5, 1.15, 2.1, 2)], WHITE, 1.8) + [slab(1.0, 3.2, 3.68, 3.75, 6.7, 7.4, WHITE), *(slab(1.06 + .72 * k, 1.7 + .72 * k, 3.66, 3.68, 6.77, 7.33, "#4d575c") for k in range(3))]
    b += [slab(0, 4.02, 0, 1.8, 2.3, 2.5, "#5a5654"), slab(.0, .35, -.05, .3, 2.5, 3.9, "#dcdcd8"), slab(3.9, 4.1, -.1, 0, .1, 5.8, "#3a3836"), slab(4.0, 8.05, -.03, 0, 0, .55, base), slab(0, 4.0, 1.77, 1.8, 0, .55, base), slab(3.98, 4.0, 0, 1.8, 0, 5.85, "#e0e0dc"), slab(2.9, 3.4, 1.2, 1.6, .05, .9, "#a5683c"), slab(.4, 1.0, 6.7, 7.3, 9.3, 10.1, "#3a3836")]
    R = side(8.05, 11.2)
    b += [on(R, 2.2, 3.1, 2.4, 4.4, "#8a5a3c", out=.05), slab(8.05, 9.5, 2.6, 5.6, 2.2, 2.35, "#8a5a3c")] + [slab(8.1, 9.45, -.6 + .4 * k, -.2 + .4 * k, .27 * k, .3 + .27 * k, "#8a5a3c") for k in range(8)] + [on(((9.45, 2.6), (9.45, 5.6)), 0, 3.0, 2.5 + .28 * k, 2.6 + .28 * k, "#4a3a34") for k in range(4)] + [slab(9.38, 9.48, d, d + .1, 0, 5.0, "#8a5a3c") for d in (-.5, 2.6, 5.5)]
    b += [face(((9.44, -.6), (9.44, 6.0)), [(0, 1.0), (3.2, 3.2), (3.2, 3.3), (0, 1.1)], "#4a3a34"), dict(shape="loft", axis="d", rect_m=[8.0, 9.8, -.9, 5.9], from_m=3.3, to_m=5.5, ends_m=[[8.0, 9.8, 3.3, 3.45], [8.0, 9.8, 5.35, 5.5]], color="#7a4632", top="#7a4632")]
    b += [q for s, y in ((4.4, 6.4), (5.6, 7.0), (4.4, 7.7), (6.8, 6.6), (7.8, 5.8)) for q in window_on(R, s, .45, y - 1.0, y - .35, WHITE, across=1)] + window_on(R, 8.6, 1.0, 5.0, 6.1, WHITE)
    b += lane((-.0, -5.2), (7.4, -5.2), "pales", "#3a3230", None, ("#8f8b84", .1), 1.4, 2.5) + lane((7.7, -5.2), (11.6, -5.2), "pales", "#6d9a48", None, None, 1.3, 2) + cypress(4.7, -.9, 1.0, 5.2, ("#3f6d34", "#4a7a3c", "#36602c")) + cypress(6.7, -.9, .9, 4.9, ("#3f6d34", "#4a7a3c", "#36602c")) + spruce(9.4, -3.2, 3.8, 8.8, "#4f6d58")
    go("440050183", "Biała połowa bliźniaka z drewnianymi schodami z boku, ul. Goryczkowa 7", "the right half of the stepped pair, white under dark tiles: a ledge over the sheltered ground floor, a band of small windows under the drawn-back roof, two slender thujas against the wing; on the right side a timber stair with its own brown roof; dark pales and a spruce.",
       [22.9716109, 53.8344363], 8.4, 11.2, colors(snow, jet, WHITE, base, chimney="#3a3836"), 5.3, [flat([.2, 7.8, 2.0, 11.0], jet, 5.32)], b, party=False, low=[(8.07, 9, 5.3, 12, 5.2)], outer=(), seen="the front and the right side", over=.03)

    def shoulder(w, tm, wall, roof):                                          # the pair 9 and 11: a high front by the party wall, a steep slope beside it that comes down to the ground floor
        return saddle(0, tm, 0, 6.3, 11.5, 8.1, 10.35, 8.35, 4.88, wall, roof, .3, (0, 0)) + saddle(tm, w, 0, 6.0, 11.5, 5.15, 10.25, 7.9, 4.88, wall, roof, .3, (0, .55)) + [on(((tm, 0), (tm, 6.0)), 0, 5.9, 5.2, 8.0, wall, out=.01), slab(-.02, w - 1.0, -.42, -.32, 7.85, 7.98, "#6d3a2c")]
    # 9
    rose, rib, block, teak = "#cfc6c3", "#7d4232", "#8a4c3c", "#7a4a2c"
    b = shoulder(6.3, 4.75, rose, rib) + seams(4.75, 6.85, -.3, 6.0, 4.9, 10.25, "#6d3628", .35) + windows([(2.2, 1.4, 5.75, 7.15, 2), (2.2, 1.45, 3.05, 4.45, 2), (5.35, 1.1, 3.05, 4.45, 1)], teak) + windows([(5.3, 1.3, 1.05, 1.85, 2)], teak, -.02) + [slab(4.75, 6.0, -.3, 0, .82, .95, "#b5a89c"), *pots(4.8, 5.8, -.18, .95, 4, "#e0c050", "#6d9a40")]
    b += [slab(0, 6.3, -.02, .08, 0, 2.05, block, pattern="brick"), slab(4.72, 4.82, -.1, 0, 2.0, 8.0, "#6d3a2c"), slab(6.2, 6.3, -.1, 0, 0, 5.1, "#6d3a2c"), slab(2.8, 3.5, 6.2, 7.0, 9.9, 11.7, "#b59a78", pattern="brick"), slab(5.8, 6.05, -.05, 0, 3.2, 3.55, "#26282a")] + [slab(5.0 + .3 * k, 5.12 + .3 * k, 2.6, 2.72, 7.0, 7.9, "#5a5654") for k in range(3)]
    b += [slab(6.35, 7.6, .2 + .4 * k, .5 + .4 * k, .2 + .28 * k, .28 + .28 * k, "#6d6a66") for k in range(10)] + [sheet(6.3, 7.9, .3, 6.5, 3.6, 4.9, "#6d8494", over=.05, thick=.08), *(slab(7.55, 7.65, d, d + .1, 0, 3.6 + .21 * d, "#5a5654") for d in (.4, 3.0, 6.0)), on(side(6.3, 11.5), 4.4, 5.3, 2.9, 4.9, teak, out=.05)]
    b += lane((-.4, -5.4), (3.9, -5.4), "slats", "#5a2c28", "#9d9184", ("#a59a8c", .3), 1.35, 4.3, wide=.55) + lane((3.9, -5.4), (6.9, -5.4), "slats", "#5a2c28", "#9d9184", ("#a59a8c", .3), 1.35, 3, wide=.55) + lane((7.2, -5.4), (8.6, -5.4), "slats", "#5a2c28", "#9d9184", None, 1.35, 1.5, wide=.55) + lane((8.6, -5.4), (12.8, -5.4), "slats", "#5a2c28", "#9d9184", None, 1.4, 4.2, wide=.7) + clump(2.6, -2.0, 2.6, 2.3, "#6d8c44", "#c8c0b8")
    go("440049835", "Liliowoszara połowa bliźniaka ze schodami pod blaszanym daszkiem, ul. Goryczkowa 9", "the left half of a pair with a high flat front whose roof falls steeply at the side down to the first floor: lilac-grey render, brown windows, a base of brown brick with flower boxes, a grey stair on the left side under a slope of blue-grey sheet; brown level slats between piers of rough block.",
       [22.9714080, 53.8343381], 6.3, 11.5, colors(rose, rib, teak, block, chimney="#b59a78"), 4.9, [flat([.2, 6.1, .2, 11.3], rose, 4.92)], rooted(b), mirror=True, party=False, outer=(), seen="the front and the edge of the left side", over=.03)
    # 11
    olive, stone = "#93a05a", ("#c5c6c4", "#b5b8b8", "#d2d2ce", "#a9adaf")
    b = shoulder(6.3, 4.6, olive, rib) + seams(4.6, 6.85, -.3, 6.0, 4.9, 10.25, "#6d3628", .35) + cased([(1.5, 1.35, 5.75, 7.1, 2), (1.5, 1.4, 3.0, 4.4, 2), (4.4, 1.4, 3.0, 4.4, 2)], WHITE, "#a0ac6c", 0, .14) + rubble(((0, 0), (6.3, 0)), 0, 6.3, 0, 2.0, "#9da0a0", stone, .5, .03)
    b += [slab(1.1, 1.8, -.075, -.045, 1.0, 1.8, "#9ab0b8"), *windows([(4.3, 1.3, .8, 1.75, 2)], WHITE, -.045), slab(4.55, 4.65, -.1, 0, 5.0, 8.0, "#6d3a2c"), slab(6.2, 6.3, -.12, -.03, 0, 5.1, "#6d3a2c"), slab(5.75, 5.95, -.03, 0, 2.6, 2.95, "#33353a"), *pots(4.0, 4.7, -.2, .8, 2, "#c83c3c", "#6d9a40"), slab(3.7, 4.95, -.28, -.04, .7, .8, "#d5d5d0")]
    b += [q for s, y in ((2.0, 2.9), (9.6, 3.0), (9.6, 5.6)) for q in window_on(side(6.3, 11.5), s, 1.0, y, y + 1.2, WHITE)] + [slab(6.3, 8.2, 4.7, 8.2, 4.3, 4.5, rib)] + [on(((8.2, 4.8), (8.2, 8.2)), 1.2, 2.1, 2.2, 4.1, teak, out=.04)]
    b += lane((-.4, -5.4), (3.6, -5.4), "slats", "#5a2c28", "#9d9184", ("#a59a8c", .3), 1.35, 4, wide=.55) + [on(((3.9, -5.4), (4.6, -5.4)), 0, .7, 0, 1.35, "#9d8f82", out=.2, near=-.2, pattern="brick")] + lane((4.8, -5.4), (12.0, -5.6), "pales", "#3f3230", None, None, 1.35, 2.4) + [face(((.4, -2.6), (3.8, -2.3)), [(0, .2), (3.4, .1), (3.4, .7), (1.8, 1.2), (.4, 1.3)], "#dcdcd8", out=.05)]
    b += clump(8.6, -1.4, 2.8, 1.7, "#6d9048", "#c8d0a0") + clump(11.4, -2.0, 2.8, 2.4, "#5f8038", "#6d9040") + cypress(10.0, 4.6, 1.6, 6.2, ("#3f5c34", "#4a683c", "#36522c"))
    go("440050161", "Oliwkowa połowa bliźniaka na cokole z łamanego kamienia, ul. Goryczkowa 11", "the right half of the pair, olive green with white windows in paler bands above a base of broken light stone; the same steep brown slope at the side, geraniums on the lower sill, dark pales along a green garden.",
       [22.9713279, 53.8342935], 8.2, 11.5, colors(olive, rib, WHITE, "#9da0a0", chimney="#8a5a4a"), 4.9, [flat([.2, 6.1, .2, 11.2], olive, 4.92)], b, party=False, low=[(6.32, 9, 4.7, 8.4, 4.3)], outer=(), seen="the front and part of the right side", over=.03)


DATES.update({
    "439567134": (1985, 1998, "two-storey house with balconies under a broad gable"),
    "439567131": (1985, 1996, "half of a pair with a steep gable over its balconies"),
    "439567039": (1985, 1996, "half of a pair with a loggia"),
    "440050211": (1980, 1992, "house with a hipped roof and a terrace over its porch"),
    "440050104": (1980, 1992, "two-storey house under a plain gabled roof"),
    "440049537": (1990, 2002, "house under one unequal gable"),
    "440049929": (1988, 2000, "house with a gabled bay and a stone porch"),
    "440049817": (1985, 1998, "house with a balcony between two unlike roofs"),
    "440049625": (1988, 2002, "house under one unequal gable"),
    "440050135": (1985, 1996, "house with a steep gable over its balconies"),
    "1107489513": (2018, 2022, "house with a gabled dormer over the entrance"),
    "440049620": (1985, 2000, "low house with a terrace over the entrance"),
})


def rosiczkowa_odd(street):
    """The north-eastern side: nos. 1 to 1b photographed only in July 2012, the rest in August 2024, no. 15 in October 2023."""
    ro, old, late = street("ulica Rosiczkowa", "2024-08"), street("ulica Rosiczkowa", "2012-07"), street("ulica Rosiczkowa", "2023-10")
    # 1
    milk, umber, cocoa, bark = "#ebe9e2", "#8a5648", "#6d3f34", "#3a302c"
    b = prow((4.45, 9.75), (7.85, 6.75), (0, 9.5), [(0, 8.2, 0, milk), (8.2, 9.5, 3.4, milk)], 9.4, umber, "#6d4a3c", low=5.8, over=.95, out=1.5, back=.4, verge="#a59a8c")
    b += windows([(4.5, 2.1, 6.45, 7.75, 2), (3.0, 2.4, 3.5, 4.9, 3), (6.35, 1.45, 3.6, 4.85, 2), (6.3, 1.5, 1.2, 2.4, 2)], WHITE) + [slab(3.55, 4.75, -.055, -.05, 6.5, 7.7, "#6d5a78"), slab(0, 8.2, -.03, 0, 0, 2.45, cocoa)]
    b += [face(((0, 0), (30, 0)), [(t - .32, y), (t + .32, y), (t, y + .5)], "#4a3228", out=.04) for t, y in ((4.8, 8.4),)] + [face(((0, 0), (30, 0)), [(7.45, 6.6), (8.0, 6.6), (7.72, 7.05)], "#4a3228", out=.04)] + dish(3.7, .5, 8.4, .5, None, "#4a4a4c")
    b += deck(.3, 5.9, 5.45, -1.1, 0, "pales", bark, "#c9c5ba") + deck(-.5, 4.6, 2.65, -1.1, 0, "pales", "#7a6250", "#c9c5ba") + [slab(6.6, 7.8, -.05, 0, 3.1, 3.3, "#3a3a38"), slab(.5, 2.3, -.05, -.03, .05, 2.1, "#6d4a34"), slab(2.5, 4.4, -.05, -.03, .05, 2.2, "#7a5a3c"), *(slab(2.55 + .46 * k, 2.95 + .46 * k, -.065, -.05, 1.1, 2.1, "#4d4a42") for k in range(4))]
    b += [slab(8.2, 9.5, 3.4, 9.4, 0, 2.45, cocoa), slab(8.2, 9.5, 2.2, 3.4, 2.25, 2.45, "#b5b0a6"), slab(8.45, 9.25, 3.34, 3.4, 2.45, 4.5, "#26262a"), *(slab(8.25, 9.45, -.6 + .35 * k, -.25 + .35 * k, .27 * k, .3 + .28 * k, "#dcd9d0") for k in range(8)), *grid(((9.5, 2.2), (9.5, 3.4)), 0, 1.2, 2.45, .95, "pales", bark), on(((9.45, -.6), (9.45, 2.2)), 0, .05, 0, 1.0, bark), face(((9.45, -.6), (9.45, 2.2)), [(0, .85), (2.8, 3.2), (2.8, 3.35), (0, 1.0)], bark, out=.05), slab(8.75, 8.95, 1.6, 1.8, 4.6, 5.2, bark)]
    b += flank(side(9.5, 9.4), 2.4, 5.6, 4.5, 6.8, 8.05, 8.5, milk, umber) + window_on(((9.52, 0), (9.52, 9.4)), 4.0, 1.7, 7.15, 7.95, "#6d4a3c", across=3) + [q for s, y in ((6.6, 3.6), (4.6, 3.6)) for q in window_on(side(9.5, 9.4), s, .9, y, y + 1.2, WHITE)] + [slab(5.6, 6.2, 5.2, 5.9, 8.6, 10.9, "#d5b06a", pattern="brick")]
    b += lane((3.9, -6.2), (6.4, -6.2), "iron", "#2f2a28", RUST, ("#a5523c", .3), 1.4, 2.5) + lane((6.4, -6.2), (8.9, -6.2), "iron", "#2f2a28", RUST, ("#a5523c", .3), 1.4, 2.5) + lane((9.0, -6.2), (10.2, -6.2), "iron", "#2f2a28", RUST, None, 1.4, 1.2) + lane((9.9, -5.4), (9.9, 6.0), "pales", bark, None, None, 1.3, 2.3)
    old("439567134", "Dom z dwoma drewnianymi balkonami pod szerokim szczytem, ul. Rosiczkowa 1", "a white house over a brown ground floor of glazed garage doors: two timber balconies one above the other lean out under one broad gable, three-cornered windows in its top, a dark dish; the outer stair on the right side leads to a door under the eave, a dormer and a yellow brick chimney on that slope.",
        [22.9696417, 53.8353412], 9.5, 9.4, colors(milk, umber, WHITE, cocoa, chimney="#d5b06a"), 5.8, [flat([.2, 8.0, .2, 9.2], milk, 5.82)], b, party=False, low=[(8.22, 11, 3.35, 11, 5.4)], outer=(), seen="the front and the right side", over=.03)
    # 1a and 1b
    jade, brick, teak, beam = "#4fae78", "#8d3a30", "#5a3226", "#4a342a"
    b = spike(8.2, 4.5, 1.45, 9.4, (7.1, 5.0, 9.2, 7.45), (6.35, 9.95), jade, jade, "#8a8f94", "#b06a4c", k=1.2, low=6.0, out=1.9, foot=.2) + [face(((0, 1.43), (30, 1.43)), [(5.95, 7.95), (6.75, 7.95), (6.35, 8.6)], "#7a4a34", out=.04)]
    b += [pitch(4.1, 9.95 - 1.2 * 2.25 - .06, 6.35, 9.89, -.52, -.45, brick, .3), pitch(6.35, 9.89, 8.85, 9.95 - 1.2 * 2.5 - .06, -.52, -.45, brick, .3)]
    b += windows([(3.0, 1.3, 4.75, 6.0, 2), (3.0, 1.4, 2.1, 3.4, 2)], teak) + windows([(6.9, 1.35, 4.8, 6.0, 2), (6.8, 1.4, 2.2, 3.45, 2)], teak, 1.45) + [slab(4.75, 5.4, 1.4, 1.45, y, y + 2.0, "#8a6a50") for y in (1.65, 4.25)] + [sheet(0, 4.5, -.4, 5.0, 6.95, 9.15, brick, over=.02)]
    b += deck(4.55, 8.3, 4.25, .1, 1.45, "iron", "#5a3a44", "#5fae80") + [slab(4.5, 8.2, .3, 1.45, 1.4, 1.65, "#8fa090"), *steps(4.7, 6.1, -1.3, .3, 1.6, 6, "#a5604a", "#7a5a4c"), *pots(6.2, 8.0, .35, 1.65, 4, "#d8407a", "#6d8a40"), slab(0, 4.5, -.03, 0, 0, .8, "#8a4a3c"), slab(4.45, 4.55, -.1, 1.4, .3, 7.0, brick)]
    R = side(8.2, 9.4)
    b += [on(R, 1.4, 9.4, 0, 6.0, jade, out=.02)] + window_on(R, 5.4, .9, 4.7, 5.9, teak) + window_on(R, 5.4, .9, 2.1, 3.3, teak)
    b += spruce(3.6, -4.2, 3.4, 5.8, "#5f7f78") + lane((.0, -8.6), (4.0, -8.6), "pales", beam, RUST, ("#a5523c", .3), 1.4, 4) + lane((4.0, -8.6), (7.9, -8.6), "pales", beam, RUST, ("#a5523c", .3), 1.4, 3.9) + lane((8.0, -8.6), (9.4, -8.6), "pales", beam, RUST, None, 1.4, 1.5)
    old("439567131", "Szmaragdowa połowa bliźniaka ze stromym szczytem, ul. Rosiczkowa 1a", "the left half of a pair, emerald green with brown windows: a steep pointed gable under grey sheet with a red verge leans out over two balconies, the lower one an entrance with brick steps and hanging pelargoniums; a silver spruce, brown pales between red piers.",
        [22.9698591, 53.8352299], 8.2, 9.4, colors(jade, brick, teak, "#8a4a3c", chimney="#8a4a3c"), 6.0, [flat([.2, 8.0, 1.7, 9.2], jade, 6.02)], b, mirror=True, party=False, chimneys=[(.5, 4.6, 9.9)], outer=(), seen="the front and the edge of the left side", over=.03)
    moss = "#9aa552"
    b = saddle(0, 8.9, 0, 5.2, 9.4, 7.1, 9.3, 7.45, 6.0, moss, brick, .35, (0, .3)) + loggia(.2, 4.2, 1.3, 3.65, 6.1, "#8a944a", 3.65)
    b += windows([(6.4, 1.5, 4.55, 5.9, 2), (6.4, 1.6, 2.0, 3.4, 2)], WHITE, 1.0) + windows([(1.9, 1.6, 2.0, 3.4, 2)], WHITE) + windows([(1.6, 1.5, 3.9, 5.9, 2)], WHITE, 1.27) + [slab(3.0, 3.8, 1.2, 1.27, 3.7, 5.8, teak)] + deck(.0, 4.5, 3.7, -.6, 0, "boards", beam, "#8a8a6a") + [face(((0, -.62), (4.5, -.62)), q, beam, out=.05) for k in range(3) for x in [.05 + 1.48 * k] for q in ([(x, 3.8), (x + .14, 3.8), (x + 1.42, 4.6), (x + 1.28, 4.6)], [(x + 1.28, 3.8), (x + 1.42, 3.8), (x + .14, 4.6), (x, 4.6)])]
    b += [sheet(-.0, 4.6, -.9, 0, 5.75, 6.1, "#6d4a3c", over=.05), *posts((.05, 4.35), -.75, 5.75, beam, .12, 3.7), slab(0, 8.9, -.02, 0, 0, .7, "#8a7a4a"), slab(8.8, 8.9, .9, 1.0, 0, 6.9, brick)]
    b += [q for s, y in ((3.0, 4.6), (7.0, 4.6), (4.6, 2.0)) for q in window_on(side(9.0, 13.0), s, 1.0, y, y + 1.3, WHITE)] + tree(3.4, -4.0, 3.0, .8, 4.6, ("#6d9044", "#7f9c50", "#5f803a")) + clump(7.0, -4.6, 2.6, 2.0, "#4f6d44", "#5f7f4c")
    b += lane((.2, -8.7), (5.2, -8.7), "pales", beam, RUST, ("#a5523c", .3), 1.4, 5) + lane((5.3, -8.7), (9.6, -8.7), "pales", beam, RUST, ("#a5523c", .3), 1.4, 4.3)
    old("439567039", "Oliwkowa połowa bliźniaka z loggią, ul. Rosiczkowa 1b", "the right half of the pair in olive green: a loggia whose dark timber balustrade is crossed in the shape of an X under its own little roof, white windows, a birch in the garden.",
        [22.9699326, 53.8351658], 9.0, 13.0, colors(moss, brick, WHITE, "#8a7a4a", chimney="#8a4a3c"), 6.0, [flat([.2, 8.7, 1.2, 9.2], moss, 6.02), flat([2.7, 8.1, 9.5, 12.8], brick, 5.9)], b, party=False, low=[(.02, 4.18, -1, 1.28, 3.65), (4.22, 10, -1, .98, .05), (-1, 2.58, 9.45, 14, .05), (2.6, 10, 9.45, 14, 5.8)], chimneys=[(5.4, 5.6, 9.9)], outer=(), seen="the front above the trees", over=.03)
    # 5
    butter, honey, coral, brown = "#e8dfae", "#d9a85a", "#b5524a", "#4a3630"
    b = villa(0, 9.3, 0, 6.3, 8.55, 10.4, coral, over=.45) + hipblocks(3.7, 10.3, 1.7, 11.2, 8.5, 10.6, coral, .45) + [slab(3.0, 5.0, 1.6, 3.6, 9.2, 10.2, "#f0ead0"), sheet(2.8, 5.2, 1.2, 4.0, 10.15, 10.4, coral, over=.05)] + windows([(4.0, 1.3, 9.45, 10.05, 2)], WHITE, 1.6)
    b += cased([(1.75, 1.2, 5.75, 6.95, 2), (1.75, 1.3, 3.05, 4.3, 2)], WHITE, honey, 0, .2) + cased([(7.2, 1.3, 3.05, 4.5, 2)], WHITE, honey, 1.7, .2) + windows([(7.4, 1.6, 5.5, 7.4, 2)], WHITE, 1.7) + [slab(t, t + (.5 if k % 2 else .36), d - .035, d, .5 + .4 * k, .86 + .4 * k, honey) for t, d in ((0, 0), (9.55, 1.7)) for k in range(20)] + [slab(5.05, 5.15, -.1, 0, .2, 8.4, "#7a3a30")]
    b += deck(5.2, 10.0, 5.2, -.2, 1.7, "iron", "#6d3a34", "#e5dcb0", 1.1) + leaves(5.6, 9.8, 1.2, 5.6, -.4, ("#7fae44", "#8fbc50", "#6d9a3a")) + clump(8.4, -1.0, 3.6, 4.6, "#8ab84c", "#7aa83e") + pots(6.0, 9.6, -.15, 6.2, 4, "#c84a4a", "#6d9a40")
    R = side(10.3, 11.2)
    b += [q for s, w, y, z in ((3.0, .9, 6.6, 7.1), (3.0, .9, 3.7, 4.2), (6.2, 1.0, 3.9, 5.2), (9.6, 1.2, 5.4, 6.6), (9.4, 1.2, 3.5, 4.9)) for q in window_on(R, s, w, y, z, WHITE if w > .95 else honey)] + [slab(8.0, 8.7, 7.4, 8.2, 10.0, 12.2, "#d5cfc4"), slab(3.6, 4.2, 4.2, 4.9, 10.0, 12.6, "#d5cfc4")]
    b += lift(lane((-6.0, -4.6), (-.6, -4.6), "pales", brown, None, ("#d5d2c8", .3), 1.4, 2.7) + lane((-.4, -4.6), (.6, -4.6), "iron", "#6d4a40", None, None, 1.4, 1.1) + lane((.8, -4.6), (4.2, -4.6), "pales", brown, None, ("#d5d2c8", .3), 1.4, 2.4) + lane((4.5, -4.6), (9.5, -4.6), "pales", brown, None, None, 1.2, 2.5) + [face(((4.5, -4.62), (9.5, -4.62)), q, "#6d4a40", out=.03) for c in (1.25, 3.75) for a, z in (((c - .45, 1.3), (c, .8)), ((c, .8), (c + .45, 1.3)), ((c, 1.8), (c + .45, 1.3)), ((c - .45, 1.3), (c, 1.8))) for q in ([(a[0], a[1] - .06), (z[0], z[1] - .06), (z[0], z[1] + .06), (a[0], a[1] + .06)],)], .7)
    ro("440050211", "Kremowy dom z obwiedzionymi narożnikami, ul. Rosiczkowa 5", "a cream house with ochre bands round its windows and toothed ochre corners under a coral-red hipped roof with a small dormer: at the right the front steps back behind a terrace almost lost in creeper; brown pales, a gate with two iron diamonds. The front seen face-on in July 2012, the new roof and the creeper in August 2024.",
       [22.9705433, 53.8345851], 10.3, 11.2, colors(butter, coral, WHITE, "#d5c890", chimney="#d5cfc4"), 8.5, [flat([.2, 8.9, 1.8, 6.1], butter, 8.52)], b, party=False, low=[(9.12, 12, -1, 1.68, .05), (-1, 3.68, 6.32, 14, .05)], outer=(), seen="the front and the right side", over=.03)
    # 7
    snow, rose = "#eeece8", "#c06a62"
    b = saddle(0, 9.9, 0, 4.55, 9.0, 8.1, 10.75, 8.1, 7.55, snow, rose, .45, (.35, 1.1)) + [wedge(9.9, 10.5, 4.55, 9.0, 7.55, 10.7, 8.06, snow)] + windows([(6.4, 1.5, 5.4, 6.8, 2), (6.4, 1.5, 2.8, 4.1, 2), (2.2, 1.5, 5.4, 6.8, 2)], "#7a4a34") + solar(3.6, 5.6, 2.6, 3.9, 9.68, 10.4, 2, 1) + [slab(-.35, 11.0, .55, .6, 8.6, 8.75, "#a5544c")]
    b += [slab(7.4, 8.5, 4.2, 4.8, 10.4, 12.0, "#dcd8d0"), slab(7.3, 8.6, 4.1, 4.9, 12.0, 12.12, "#8a8a88"), slab(4.0, 4.8, 4.3, 4.9, 10.4, 11.6, "#dcd8d0")] + window_on(side(10.5, 9.0), 6.4, 1.2, 5.3, 6.6, WHITE) + window_on(side(10.5, 9.0), 6.4, 1.2, 2.4, 3.7, WHITE) + dish(1.2, .4, 5.6, .4, side(9.9, 4.2))
    b += lift(hedge(-3.6, 11.8, -5.2, 1.3, 0, 2.5, ("#8aa83c", "#7a9a34", "#98b548")) + [q for a in (-4.0, .1, 4.2, 8.3) for q in lane((a, -5.7), (a + 4.0, -5.7), "pales", "#33302e", "#b5543c", ("#b5543c", .3), 1.35, 4.2)], .15) + spruce(2.4, -2.6, 4.0, 8.6, "#6d8c82")
    ro("440050104", "Biały dom pod różową dachówką za żywopłotem, ul. Rosiczkowa 7", "a white two-storey house under plain rose-red tiles with snow rails and solar panels, brown window frames; a silver spruce and a tall clipped hedge of golden thujas behind black pales and red piers hide the ground floor.",
       [22.9708392, 53.8344682], 10.5, 9.0, colors(snow, rose, WHITE, "#c5c0b6", chimney="#dcd8d0"), 7.6, [flat([.2, 9.7, .2, 8.8], snow, 7.62)], b, party=False, outer=(), seen="the front above the hedge", over=.03)
    # 9
    chalk, salmon, pine, dusk = "#f0eeea", "#c8604c", "#b56a3c", "#4a3a34"
    b = prow((8.9, 9.1), (3.85, 6.1), (0, 13.9), [(0, 3.1, .2, chalk), (3.1, 9.0, 0, chalk), (9.0, 13.9, .8, chalk)], 9.2, salmon, "#8a6a48", low=3.4, over=.55, out=.9, back=.2) + [body([(3.1, 3.4), (13.9, 3.4), (13.9, 6.05), (8.9, 8.9), (3.1, 5.6)], 9.2, 11.5, chalk), pitch(2.8, 5.35, 8.9, 9.0, 9.2, 11.8, salmon), pitch(8.9, 9.0, 14.4, 5.8, 9.2, 11.8, salmon)]
    b += windows([(5.7, 1.7, 4.1, 5.6, 2), (8.0, 1.1, 4.9, 5.55, 1), (5.8, 1.9, 1.1, 2.7, 2)], dusk) + windows([(2.4, 1.0, 3.1, 3.7, 1)], dusk, .2) + windows([(11.6, 1.5, .9, 1.5, 1), (11.0, .5, 5.2, 6.3, 1), (11.0, .5, 3.0, 4.2, 1)], dusk, .8)
    b += [slab(1.0, 3.0, .15, .2, .05, 2.1, "#8a7868"), *(slab(1.0, 3.0, .14, .15, .3 + .3 * k, .32 + .3 * k, "#6d5c50") for k in range(6)), slab(3.0, 3.1, -.03, .2, 0, 3.5, chalk), slab(6.9, 7.9, -.4, -.05, 5.75, 6.5, "#e5e5e0"), slab(7.0, 7.6, -.42, -.4, 5.8, 6.45, "#6d7072")] + deck(3.9, 8.4, 3.15, -1.3, 0, "pales", pine, "#c87a5c") + dish(4.2, .7, 4.7, .5, None, "#8a8f8f")
    b += [slab(7.6, 8.4, 6.2, 7.0, 8.6, 9.9, "#b5553c"), *pointed(7.3, 8.7, 5.9, 7.3, 9.85, 10.4, salmon), slab(.05, .15, -.45, -.35, .1, 3.4, salmon)]
    R = side(13.9, 11.5)
    b += [on(R, 1.0, 11.5, 0, .7, "#b5553c", out=.02)] + window_on(R, 5.6, 1.0, 3.4, 5.2, dusk) + window_on(R, 5.6, 1.6, 1.0, 1.6, dusk, across=1) + [q for t0 in (4.8,) for q in (slab(13.9, 14.9, t0, t0 + 2.0, 3.0, 3.18, "#c87a5c"), *grid(((14.88, t0), (14.88, t0 + 2.0)), 0, 2.0, 3.18, .95, "pales", pine))]
    for a, z, kind in ((-3.8, -1.2, 0), (-.8, .1, 1), (.5, 4.0, 2), (4.4, 7.8, 0), (8.2, 11.6, 0), (12.0, 15.0, 0)):
        b += ([slab(a, z, -5.5, -5.3, 0, .72, "#eceae6", pattern="brick")] if not kind else []) + [slab(a + .19 * k, a + .19 * k + .16, -5.42, -5.36, .78 if not kind else .1, 1.5 + .1 * abs(((a + .19 * k - (a + z) / 2) / ((z - a) / 2))) ** 2, "#c0744a") for k in range(int((z - a) / .19))]
    b += [q for t in (-1.0, .3, 4.2, 8.0, 11.8) for q in (slab(t - .2, t + .2, -5.6, -5.2, 0, 1.68, "#eceae6", pattern="brick"), slab(t - .26, t + .26, -5.66, -5.14, 1.68, 1.76, "#a5503c"))]
    b += [q for t, w, y in ((4.8, .5, 2.6), (5.4, .5, 2.7)) for q in cypress(t, -2.0, w, y, ("#3f6d34", "#4a7a3c", "#36602c"))] + clump(7.0, -2.2, 1.9, 2.6, "#a5b03c", "#b5bc4c") + clump(9.4, -2.6, 2.4, .9, "#7aa844", "#8ab850") + spruce(12.6, -2.6, 4.4, 9.4, "#5a7a68")
    ro("440049537", "Biały dom pod jednym nierównym szczytem, ul. Rosiczkowa 9", "a white house under a single gable whose left slope runs down almost to the ground over the garage, salmon-red tiles with a tiled chimney top: a balcony of warm timber pales, small dark windows set at different heights, a golden thuja; boards of the same warm wood between piers of white brick, tall spruces at both ends.",
       [22.9712729, 53.8339868], 13.9, 11.5, colors(chalk, salmon, dusk, "#c5c0b8", chimney="#b5553c"), 3.4, [flat([.2, 8.8, .4, 9.0], chalk, 3.42)], b, party=False, outer=(), seen="the front and part of the right side", over=.03)
    # 11
    rust, stone = "#a5564a", ("#c5a878", "#b59a6c", "#d0b688", "#a58c62")
    b = saddle(0, 9.6, 3.0, 5.4, 9.3, 7.3, 9.95, 5.85, 3.2, chalk, rust, 0, (.35, .35)) + [sheet(4.9, 9.95, -.3, 3.0, 4.35, 7.3, rust, over=0, thick=.14), sheet(4.0, 4.9, 1.6, 3.05, 6.05, 7.34, rust, over=0, thick=.14)] + prow((2.4, 8.7), (6.0, 6.0), (0, 4.9), [(0, 4.9, 1.0, chalk)], 5.2, rust, "#8a5a44", low=3.6, over=.5, out=1.5, back=0)
    b += windows([(2.5, 1.5, 5.6, 7.2, 2)], teak, 1.0) + windows([(2.7, 2.6, 3.8, 5.1, 2)], teak) + [slab(0, 4.9, 0, 1.0, 5.2, 5.4, "#d5c8b8"), *fins(.1, 4.8, .1, 5.4, .95, "pales", "#7a4a38"), slab(0, 4.9, -.03, 0, 0, 2.9, "#a5756a", pattern="brick"), slab(1.6, 3.4, -.06, -.03, .4, 2.0, "#6d6a68"), slab(4.0, 4.6, -.06, -.03, 1.4, 2.2, "#3a3a3c")] + dish(.4, .4, 4.6, .42)
    b += rubble(((4.9, 3.0), (9.6, 3.0)), 0, 4.7, 1.6, 4.4, "#b59a6c", stone, .45, .03) + [slab(5.6, 6.6, 2.9, 2.96, 1.7, 3.8, "#5a4a3c"), slab(7.3, 8.6, 2.9, 2.96, 2.4, 3.7, WHITE), slab(7.4, 8.5, 2.88, 2.9, 2.5, 3.6, "#4d575c"), slab(4.9, 9.6, 0, 3.0, 0, 1.55, chalk)] + fins(4.95, 9.55, .1, 1.55, .95, "iron", "#5a4a44") + posts((4.95, 7.2, 9.4), .1, 4.3, "#6d4a3c", .12, 1.55) + steps(5.1, 6.4, -2.2, 0, 1.55, 6, "#d5d0c5")
    b += [slab(8.2, 9.0, 3.6, 4.4, 7.6, 9.6, "#a5463a", pattern="brick"), slab(1.0, 1.5, 5.0, 5.6, 9.4, 11.0, "#c5c0b8"), slab(-.03, .05, -.1, 0, 0, 5.9, rust)] + window_on(side(9.6, 9.3), 6.0, 1.1, 2.6, 4.0, WHITE)
    black = "#26282c"
    b += lane((-2.5, -13.0), (6.4, -13.0), "iron", black, None, ("#a5463a", .3), 1.35, 3.0) + lane((6.6, -13.0), (8.0, -13.0), "iron", black, "#26282c", None, 1.55, 1.4, wide=.14) + lane((8.2, -13.0), (12.2, -13.0), "iron", black, None, None, 1.4, 4) + [q for t, d, y in ((-1.4, -8.6, 2.4), (.6, -9.4, 1.9), (2.6, -9.0, 2.2), (4.6, -8.4, 2.6), (6.4, -8.4, 3.4), (9.0, -9.0, 2.7)) for q in cypress(t, d, 1.1, y, ("#7a9a3a", "#88a844", "#6d8c34"))] + clump(-2.6, -5.0, 3.2, 3.2, "#4f8034", "#5f9040")
    ro("440049929", "Biały dom z balkonem w szczycie i kamiennym gankiem, ul. Rosiczkowa 11", "a white house deep in its plot under rust-red sheet: a gabled bay with a timber balcony drawn back under its roof stands on a ground floor of rosy brick, beside it a high porch whose back wall is faced with honey-coloured stone under the drawn-down slope; a row of small thujas behind black iron.",
       [22.9715612, 53.8338890], 9.6, 9.3, colors(chalk, rust, teak, "#a5756a", chimney="#a5463a"), 3.6, [flat([.2, 4.7, .3, 9.1], chalk, 3.62)], b, party=False, low=[(4.92, 12, -1, 2.98, .05)], outer=(), rear=[(2.4, 1.2, 1.2, 1.4), (6.6, 1.2, 1.2, 1.4)], seen="the front", over=.03)
    # 13
    vanilla, tan, copper, bronze = "#f0ebdc", "#dfc68e", "#a5685a", "#7a4a3a"
    b = saddle(0, 9.2, 0, 2.35, 4.7, 7.6, 10.65, 8.0, 6.7, vanilla, copper, .45, (.35, 1.0)) + seams(-.35, 10.2, -.45, 2.35, 7.05, 10.65, "#8f584c", .38) + [body([(0, 6.7), (9.2, 6.7), (9.2, 7.35), (4.6, 10.0), (0, 7.35)], 4.7, 10.0, vanilla), pitch(-.45, 7.05, 4.6, 10.05, 4.0, 10.4, copper), pitch(4.6, 10.05, 9.65, 7.05, 4.0, 10.4, copper)]
    b += [slab(2.55, 7.3, 0, 1.0, 5.0, 7.1, tan), slab(2.55, 7.3, .95, 1.0, 4.75, 7.1, tan)] + windows([(3.7, 1.55, 4.95, 6.8, 2), (6.2, 1.6, 4.95, 6.8, 2)], WHITE, -.0) + [slab(2.5, 2.6, -.12, 0, .3, 7.4, bronze)] + deck(2.5, 7.4, 4.75, -1.2, 0, "iron", bronze, "#e5dcc5")
    b += [slab(0, 9.2, -.03, 0, 0, 2.05, "#b5754c", pattern="brick"), *(slab(.0 + .5 * k + .25 * (j % 2), .0 + .5 * k + .25 * (j % 2) + .2, -.036, -.03, .1 + .22 * j, .26 + .22 * j, ("#e0b088", "#8f5a3c", "#d09a70")[(k + j) % 3]) for j in range(9) for k in range(18)), *windows([(3.4, 1.0, .75, 1.75, 2)], WHITE, -.04), slab(5.1, 9.2, -.03, 0, 2.05, 4.6, "#f3efe4")]
    b += loggia(.15, 1.75, 1.3, 2.2, 4.75, tan, 2.35) + [slab(.15, 1.75, 0, 1.3, 4.75, 6.72, vanilla), slab(.75, 1.4, 1.22, 1.27, 2.35, 4.4, "#e8e4da"), *posts((.45,), .1, 4.7, "#ece6d8", .22, 2.35), *fins(.15, 1.75, .02, 2.35, .95, "iron", bronze)] + [on(left(10.0), .3, 9.9, 0, 2.05, "#b5754c", out=.03, pattern="brick")]
    b += [slab(9.2, 10.4, 1.2, 4.6, 2.2, 2.38, "#d5c8a8"), *grid(((10.38, 1.2), (10.38, 4.6)), 0, 3.4, 2.38, .95, "iron", bronze), *fins(9.25, 10.38, 1.25, 2.38, .95, "iron", bronze), *posts((10.2,), 1.3, 2.3, "#d5c8a8", .2)] + [slab(4.3, 4.9, 6.5, 7.1, 9.6, 11.6, "#a5463a", pattern="brick")] + [q for s in (3.4, 7.0) for q in window_on(side(9.2, 10.0), s, 1.0, 5.0, 6.3, WHITE)]
    b += lift(lane((-5.2, -4.6), (-1.6, -4.6), "iron", "#6d4430", "#6d4430", None, 1.6, 3.6, wide=.14) + lane((-1.6, -4.6), (1.9, -4.6), "iron", "#6d4430", "#6d4430", None, 1.6, 3.5, wide=.14) + lane((2.2, -4.6), (5.0, -4.6), "iron", "#6d4430", "#6d4430", None, 1.5, 2.8, wide=.14) + lane((5.0, -4.6), (9.0, -4.6), "iron", "#6d4430", "#6d4430", None, 1.55, 4, wide=.14) + [slab(-6.4, -5.4, -4.8, -4.4, 0, 1.6, "#8f3a30", pattern="brick")], -.45)
    b += lift(cypress(6.6, -2.2, 3.2, 4.7, ("#7fa83c", "#8ab846", "#6d9834")), -.2) + clump(3.4, -3.4, 1.6, 1.0, "#6d9040", "#c06a8a") + clump(9.0, -3.2, 2.0, 1.2, "#6d9040", "#8aa850") + [q for k in range(6) for q in cypress(-3.6, -3.0 + 1.6 * k, 1.4, 2.6, ("#4a8a34", "#569a3c", "#407a2c"))]
    ro("440049817", "Waniliowy dom z kutym balkonem i loggią na rogu, ul. Rosiczkowa 13", "a vanilla-coloured house on a ground floor of mottled tiles: a bulging wrought balcony before two french windows in a sand-yellow recess, a small corner loggia with a round pillar, a front roof along the street in copper-red sheet and a second one across behind it; a big golden thuja and tall wrought gates.",
       [22.9716171, 53.8337044], 9.2, 10.0, colors(vanilla, copper, WHITE, "#b5754c", chimney="#a5463a"), 6.7, [flat([.2, 9.0, .2, 9.8], vanilla, 6.72)], b, party=False, low=[(.17, 1.73, -1, 1.28, 2.2)], outer=(), seen="the front and the edge of the left side", over=.03)
    # Milkowa 1, its end to Rosiczkowa
    sage = "#7f8f7c"
    b = prow((3.6, 8.75), (5.2, 5.55), (0, 9.35), [(0, 3.5, .6, "#f2f1ee"), (3.5, 9.35, 0, "#f2f1ee")], 9.0, sage, "#a5683c", low=4.4, over=.5, out=.8, back=.3) + windows([(6.0, 1.3, 4.85, 5.8, 3)], WHITE) + windows([(2.45, .6, 5.0, 5.75, 1)], WHITE, .6) + windows([(5.9, 1.6, 1.4, 2.8, 2)], WHITE) + windows([(1.8, 1.2, 1.4, 2.8, 2)], WHITE, .6)
    b += [slab(4.0, 4.6, 4.6, 5.3, 8.2, 9.9, "#b5a58c"), slab(-.45, -.35, -.2, -.1, .1, 4.7, "#5f6d5c"), slab(9.4, 10.85, 4.85, 8.45, 0, 4.3, "#f2f1ee"), sheet(9.3, 11.1, 4.6, 8.8, 5.5, 4.4, sage, axis="d", over=0)]
    old_wood = "#8a7a68"
    b += lift(lane((-6.0, -4.4), (12.0, -4.4), "pales", old_wood, None, ("#b5b0a5", .35), 1.55, 2.6) + hedge(.9, 11.6, -4.0, 1.5, 0, 4.4, ("#6d9a3c", "#7aa844", "#5f8a34")) + hedge(-7.6, -3.6, -4.0, 1.5, 0, 4.2, ("#6d9a3c", "#7aa844", "#5f8a34")) + clump(-2.0, -3.4, 3.4, 2.6, "#8aa850", "#7a9a44"), -.7)
    ro("440049625", "Biały dom za ścianą żywopłotu, ul. Miłkowa 1", "a white house at the corner whose end to Rosiczkowa is one unequal gable under grey-green sheet, its left third drawn back; two small windows with bars show above a clipped thuja hedge four metres high behind old grey pales. The ground floor behind the hedge is a guess.",
       [22.9719473, 53.8334212], 10.9, 9.0, colors("#f2f1ee", sage, WHITE, "#c5c0b8", chimney="#b5a58c"), 4.4, [flat([.2, 9.1, .8, 8.8], "#f2f1ee", 4.42)], b, party=False, low=[(9.42, 12, 4.7, 8.6, 4.2)], outer=(), seen="the gable end above the hedge", over=.03)
    # Milkowa 2
    pearl, roofing, choco, cream = "#eeece8", "#9aa0a0", "#5a3c30", "#d5b8a5"
    b = spike(7.8, 4.1, 1.1, 10.1, (7.95, 4.8, 11.2, 8.0), (5.75, 11.2), pearl, "#ece4da", roofing, "#7a5a48", k=1.25, low=7.0, out=1.9, foot=.35)
    b += windows([(2.2, 1.7, 5.95, 7.25, 2), (2.0, 1.6, 3.4, 4.7, 2)], choco) + windows([(2.2, 1.3, 1.1, 2.1, 2)], WHITE) + windows([(5.6, 1.3, 5.3, 7.1, 2), (5.7, 1.3, 2.9, 4.6, 2)], choco, 1.1) + windows([(6.0, 1.5, 1.0, 2.1, 2)], WHITE, 1.1)
    b += [slab(0, 7.8, -.03, 0, 0, 2.2, "#7a5648", pattern="brick"), slab(4.1, 7.8, 1.07, 1.1, 0, 2.2, "#7a5648", pattern="brick"), slab(4.1, 7.8, 1.06, 1.1, 2.4, 4.9, cream), slab(-.05, .05, -.1, 0, 0, 7.9, "#7a5a4c")]
    for y in (2.35, 5.05):
        b += [slab(4.12, 7.9, -.3, 1.1, y - .17, y, "#e5e2da")] + [slab(4.15, 7.85, -.3, -.25, y + .2 + .33 * k, y + .4 + .33 * k, "#e8e4da" if y > 4 else "#6d4a3c") for k in range(3)]
    b += dish(5.1, .35, 6.4, .42) + pots(4.4, 7.6, -.3, 3.35, 5, "#c84a4a", "#8ab050") + solar(.4, 3.6, 1.6, 4.4, 9.2, 10.95, 4, 2) + [slab(3.7, 4.0, 4.6, 5.0, 11.0, 12.2, "#a5463a", pattern="brick")]
    b += [slab(-3.7, 0, 1.25, 9.6, 0, 2.35, "#a5785c", pattern="brick"), slab(-3.9, .0, 1.0, 9.8, 2.35, 2.52, "#8a5a44"), slab(-3.1, -.4, 1.2, 1.25, .05, 2.0, "#7a6250", pattern="timber_upright"), slab(-1.78, -1.72, 1.18, 1.2, .05, 2.0, "#5a463a")]
    slat, blockw = "#4a3830", "#e5e3dc"
    b += [q for t in (4.0, 8.4, -.2, -5.0) for q in (slab(t - .22, t + .22, -4.7, -4.3, 0, 1.35, blockw, pattern="brick"), slab(t - .28, t + .28, -4.76, -4.24, 1.35, 1.43, "#8a7a70"))] + lane((.1, -4.5), (3.7, -4.5), "pales", "#7a6858", None, None, 1.2, 3.6) + lane((-4.7, -4.5), (-.5, -4.5), "pales", slat, None, None, 1.3, 4.2) + lane((4.3, -4.5), (8.1, -4.5), "pales", slat, None, ("#b5b0a5", .2), 1.3, 3.8)
    b += [q for t, d, w, y in ((3.4, -1.6, 1.7, 5.2), (6.6, -2.0, 1.9, 5.7), (8.0, -2.2, 1.9, 5.4), (9.6, -2.4, 2.0, 5.2)) for q in cypress(t, d, w, y, ("#7a9e36", "#88ac40", "#6a8e2e"))] + clump(.9, -2.2, 2.2, 1.9, "#7a9a48", "#c8b850")
    ro("440050135", "Biały dom z ostrym szczytem za tujami, ul. Miłkowa 2", "a white three-storey house whose side to Rosiczkowa has a steep pointed gable leaning out over two balconies of level boards, and beside it a flat front of brown windows under grey slates with solar panels; the ground floor and the low garage in brown brick; four tall thujas, white block piers and brown pales.",
       [22.9722223, 53.8332079], 11.6, 10.3, colors(pearl, roofing, choco, "#7a5648", chimney="#a5463a"), 7.0, [flat([4.0, 11.4, 1.4, 9.6], pearl, 7.02)], aside(b, 3.8), mirror=True, party=False, low=[(-1, 3.78, -1, 14, .05), (7.9, 13, -1, 1.08, .05)], outer=(), seen="the side to Rosiczkowa", over=.03)
    # 15a
    mist, ink, lead = "#f0efec", "#4a4744", "#4d5358"
    b = saddle(0, 11.3, 0, 4.7, 9.1, 3.35, 8.35, 3.4, 2.9, mist, ink, .55, (.55, .55)) + [sheet(-.55, 11.85, .42 * k - .4, .42 * k - .36, 2.95 + .447 * k, 2.99 + .447 * k, "#3a3836", over=0, thick=.16) for k in range(1, 12)]
    b += prow((5.55, 7.15), (5.3, 5.3), (3.75, 7.35), [(3.75, 7.35, -.25, mist)], 4.0, ink, lead, low=2.95, over=.6, out=.55, back=0, verge=lead)
    b += [slab(3.75, 4.3, -.25, .02, 0, 3.0, "#c5bfb2", pattern="brick"), slab(6.8, 7.35, -.25, .02, 0, 3.0, "#c5bfb2", pattern="brick"), slab(4.3, 6.8, -.02, .03, 0, 2.95, "#5f6266"), slab(4.95, 5.95, -.04, 0, .1, 2.4, "#7d8a92"), slab(5.05, 5.2, -.055, -.04, .3, 2.2, "#c5ccd0"), slab(6.25, 6.4, -.04, 0, 1.6, 1.85, "#e5e5e0"), slab(4.3, 6.8, -.25, .02, 2.7, 2.98, mist)]
    b += windows([(5.55, 1.6, 3.35, 5.5, 2)], lead, -.25) + fins(4.6, 6.5, -.38, 3.25, .95, "iron", "#3a3d40") + windows([(8.9, 1.85, 1.0, 2.5, 2)], lead) + [slab(.85, 3.05, -.03, 0, .05, 2.45, lead), *(slab(.85, 3.05, -.042, -.03, .5 + .45 * k, .52 + .45 * k, "#3a3f44") for k in range(4))] + [slab(4.0, 7.1, -1.0, 0, 0, .15, "#d5d2ca")]
    b += solar(.5, 3.2, 2.6, 4.4, 6.25, 8.17, 4, 2) + solar(.0, 1.4, 1.6, 2.5, 5.18, 6.14, 2, 1) + solar(7.9, 10.8, 3.0, 4.4, 6.68, 8.17, 5, 1) + tiled(9.1, 9.1, 2.0, 5.48, 4.7, 8.35, 1)
    b += [slab(11.3, 13.1, 1.6, 5.4, 2.4, 2.55, "#6d5a4c"), *posts((11.6, 12.95), 1.65, 2.4, "#6d5a4c"), *grid(((12.98, 1.6), (12.98, 5.4)), 0, 3.8, 0, .95, "boards", "#5a4438"), *fins(11.4, 13.0, 1.66, 0, .95, "boards", "#5a4438")]
    for t0, t1, d in ((-3.2, -2.5, 0), (3.0, 5.8, 0), (7.9, 9.3, 0), (13.0, 14.0, 0)):
        b.append(slab(t0, t1, -11.4, -11.0, 0, 1.55, "#d5d0c4", pattern="brick"))
    b += [q for a, z in ((-2.5, 3.0), (5.8, 7.9), (9.3, 13.0)) for q in (*(slab(a, z, -11.25, -11.2, .15 + .2 * k, .27 + .2 * k, "#5a6066") for k in range(7)), slab(a, a + .07, -11.28, -11.18, 0, 1.55, "#4a5056"), slab(z - .07, z, -11.28, -11.18, 0, 1.55, "#4a5056"))]
    b += [q for k in range(9) for q in cypress(13.4, -9.4 + 1.25 * k, 1.05, 3.6 + .3 * (k % 3), ("#5a8a30", "#669638", "#4f7c2a"))] + clump(-3.4, -4.0, 4.2, 4.4, "#7a9a3a", "#8aa844") + clump(-3.6, -8.0, 3.2, 3.2, "#7a9a3a", "#b0904a")
    ro("1107489513", "Nowy dom z wystawką nad wejściem, ul. Rosiczkowa 15a", "a new white house under dark tiles strewn with solar panels: a gabled dormer with a french window stands over the entrance between two strips of pale brick, a grey garage door at the left; a wide forecourt, a row of thujas, level grey slats between walls of pale split block.",
       [22.9726521, 53.8329587], 11.3, 9.7, colors(mist, ink, lead, "#8a8784", chimney="#5a5654"), 2.9, [flat([.2, 11.1, .2, 8.9], mist, 2.92)], b, party=False, outer=(), rear=[(3.0, 1.8, .4, 2.1, lead), (8.0, 1.8, .4, 2.1, lead)], seen="the front", over=.03)
    # 15
    ecru, steel, maroon = "#e0d9c0", "#5a6066", "#5a3430"
    b = saddle(0, 10.1, 1.2, 6.3, 10.9, 4.95, 9.6, 6.0, 4.4, ecru, steel, .45, (.45, .45)) + seams(-.4, 10.5, .8, 6.3, 4.6, 9.6, "#484e54", .45) + [slab(1.7, 5.4, 3.0, 6.0, 6.5, 8.2, ecru), sheet(1.4, 5.7, 2.5, 6.2, 8.2, 8.75, steel, over=0)]
    b += windows([(3.3, 1.5, 6.95, 7.95, 2)], WHITE, 3.0) + windows([(1.0, 1.35, 3.4, 4.65, 2), (6.9, 1.4, 3.5, 4.65, 2)], WHITE, 1.2) + [slab(4.0, 4.95, 1.14, 1.2, 2.35, 4.6, maroon), slab(4.3, 4.6, 1.12, 1.14, 3.3, 4.3, "#a5b0b0"), slab(6.2, 7.6, .95, 1.2, 3.3, 3.42, "#a5503a")]
    b += [slab(3.7, 9.0, -.6, 1.2, 2.15, 2.33, "#6d4a40"), slab(3.7, 5.5, -.55, 1.2, 0, 2.15, maroon), slab(8.6, 8.95, -.5, 1.2, 0, 2.15, maroon), slab(5.5, 8.6, 1.16, 1.2, 0, 2.15, "#e5dfcc"), *windows([(6.5, 1.25, .95, 2.0, 2)], WHITE, 1.16), slab(7.5, 8.45, 1.1, 1.16, .05, 2.05, "#4a302c"), slab(7.85, 8.1, 1.08, 1.1, .7, 1.8, "#b5c0c0")]
    b += [slab(3.75, 8.95, -.56, -.53, 2.45 + .19 * k, 2.48 + .19 * k, "#c5c9cc") for k in range(5)] + [slab(t - .02, t + .02, -.58, -.5, 2.33, 3.3, "#c5a86a" if k in (1, 3) else "#c5c9cc") for k, t in enumerate((3.78, 5.0, 6.3, 7.6, 8.92))] + pots(8.3, 8.7, -.2, 2.35, 1, "#a5564a", "#7a9a4c") + [slab(5.0, 5.7, 5.6, 6.2, 8.8, 10.7, "#4d5358"), slab(-.1, 0, 1.0, 1.1, 0, 4.8, "#4a5056")]
    b += [q for t, d, y in ((-1.8, .2, 3.0), (-.4, .0, 3.4), (1.0, -.4, 3.3), (2.2, -1.2, 2.6), (3.2, -1.4, 3.6)) for q in cypress(t, d, 1.6, y, ("#3f5f34", "#4a6d3c", "#36542c"))]
    b += [q for t, d in ((-3.4, -3.1), (.3, -2.5), (3.8, -2.0), (8.9, -1.4)) for q in (slab(t - .2, t + .2, d - .2, d + .2, 0, 1.5, "#d5d5d2", pattern="brick"), slab(t - .27, t + .27, d - .27, d + .27, 1.5, 1.6, "#4a4d52"))] + [on(line, .22, long - .22, .15 + .32 * k, .4 + .32 * k, "#3a3e44", out=.025, near=-.025) for line in (((-3.4, -3.1), (.3, -2.5)), ((.3, -2.5), (3.8, -2.0)), ((3.8, -2.0), (8.9, -1.4))) for long in [((line[1][0] - line[0][0]) ** 2 + (line[1][1] - line[0][1]) ** 2) ** .5] for k in range(4)]
    late("440049620", "Kremowy dom z tarasem nad wejściem, ul. Rosiczkowa 15", "a low cream house under graphite seamed sheet at the end of the street: a terrace with thin steel rails lies over the sheltered entrance, whose walls are dark maroon, a small dormer under a flat roof stands above it; dark thujas, broad graphite boards between white brick piers.",
         [22.9726018, 53.8325670], 10.1, 10.9, colors(ecru, steel, WHITE, maroon, chimney="#4d5358"), 4.4, [flat([.2, 9.9, 1.4, 9.2], ecru, 4.42)], b, party=False, low=[(4.3, 6.8, -1, 1.18, .05)], outer=(), seen="the front", over=.03)


DATES.update({
    "440050143": (1990, 2002, "house with a half-hipped roof and a porch over the garage"),
    "440049747": (1975, 1990, "long two-storey building in white siding"),
    "440050203": (1980, 1992, "two-storey house with a covered gallery"),
    "440049798": (1965, 1985, "workshop with three gates and four dormers"),
    "440049685": (1980, 1992, "three-storey house on a base of red stone"),
    "440050189": (1988, 2000, "house with a long balcony and bands of grey plaster"),
    "440049873": (1978, 1990, "unfinished house of pale blocks"),
    "440049546": (1980, 1992, "three-storey house with a terrace beside the gable"),
    "440050022": (1965, 1990, "long range of workshops"),
    "440050099": (1980, 1995, "house with a corner loggia, renovated about 2020"),
    "440050111": (1980, 1992, "house with long terraces of level boards"),
    "440050177": (1978, 1992, "low flat building with garages in the yard"),
})


def rosiczkowa_even(street):
    """The south-western side in August 2024, no. 26 and the house behind it in October 2023."""
    ro, late = street("ulica Rosiczkowa", "2024-08"), street("ulica Rosiczkowa", "2023-10")
    # 8
    latte, fudge, timber, umber = "#d5cbbd", "#6d4a40", "#5a3a30", "#3f302c"
    b = saddle(0, 10.3, 0, 5.0, 9.8, 6.2, 10.25, 8.0, 5.3, latte, fudge, .6, (.35, .35))
    b += [slab(0, 8.0, -.75, 1.2, 5.55, 5.7, "#8a5a48"), body([(7.4, 3.9), (7.7, 3.9), (7.7, 5.6), (6.9, 5.6)], -.3, 1.1, latte)] + [slab(3.9, 8.3, 3.4, 5.0, 8.6, 9.95, latte), sheet(3.5, 8.7, 2.9, 5.3, 9.95, 10.35, fudge, over=0)] + windows([(4.9, 1.1, 9.0, 9.55, 2), (6.6, 1.0, 9.0, 9.55, 2)], WHITE, 3.4) + solar(.5, 3.4, 1.0, 3.6, 7.18, 9.29, 3, 2, "#5a6d80")
    b += windows([(1.75, 1.55, 3.6, 5.05, 1), (1.7, 1.6, 1.0, 1.9, 2)], WHITE) + windows([(8.3, 1.4, 3.6, 5.0, 1), (5.3, .5, 4.4, 4.95, 1)], WHITE, 1.1) + [slab(1.05, 2.45, -.085, -.075, 3.7 + .2 * k, 3.79 + .2 * k, "#dad8d2") for k in range(7)] + [slab(7.65, 8.95, 1.015, 1.025, 3.7 + .2 * k, 3.79 + .2 * k, "#dad8d2") for k in range(7)]
    b += [arch(4.2, 5.05, 2.35, 4.4, "#8a4a34", 1.1, .05), slab(4.55, 4.7, 1.02, 1.05, 2.9, 4.0, "#c5b09a"), slab(4.0, 7.2, -.4, 1.1, 0, 2.3, "#7a4438", pattern="brick"), *fins(5.2, 7.2, -.35, 2.3, .95, "pales", umber), *(slab(7.2 + .3 * k, 7.5 + .3 * k, -.4, .8, 0, 2.1 - .27 * k, "#8a4a3c") for k in range(7)), face(((7.2, -.38), (9.3, -.38)), [(0, 3.1), (2.1, 1.1), (2.1, 1.25), (0, 3.25)], umber, out=.05), *(slab(7.4 + .4 * k, 7.47 + .4 * k, -.4, -.33, 1.9 - .36 * k, 3.05 - .36 * k, umber) for k in range(5))]
    b += [slab(7.4, 9.7, 1.05, 1.1, .05, 2.2, timber, pattern="timber_upright"), slab(0, 10.3, -.02, 0, 2.55, 2.6, "#c0b5a6"), slab(3.1, 3.7, -.12, 0, 1.1, 1.8, "#e5e5e2"), slab(-.0, .12, -.1, 0, 0, 6.1, fudge), slab(10.15, 10.27, .95, 1.1, 0, 6.6, fudge), slab(6.3, 7.4, 4.8, 5.6, 9.6, 12.4, "#9a4a38", pattern="brick"), slab(6.45, 7.0, 4.9, 5.5, 12.4, 13.2, "#9a4a38", pattern="brick")]
    L = left(9.8)
    b += [q for s, w, y, z in ((5.8, 1.0, 6.7, 8.3), (4.3, 1.1, 6.7, 7.9), (2.9, .5, 1.3, 1.9), (5.0, .6, 3.0, 3.6)) for q in window_on(L, s, w, y, z, WHITE, across=1)] + [on(L, 3.6, 7.6, 5.5, 5.68, "#c0b5a6", out=.95), *grid(((-.9, 6.2), (-.9, 2.2)), 0, 4.0, 5.68, 1.0, "pales", "#7a3a34")]
    b += [q for t in (-3.6, 1.6, 5.9, 10.2) for q in (slab(t - .24, t + .24, -4.9, -4.42, 0, 1.75, "#e5e3dd", pattern="brick"), slab(t - .32, t + .32, -4.98, -4.34, 1.75, 1.86, "#c0bab0"))] + [slab(a + .2 * k, a + .2 * k + .17, -4.7, -4.64, .1, 1.45 + .3 * (1 - ((a + .2 * k - (a + z) / 2) / ((z - a) / 2)) ** 2), "#5a3428") for a, z in ((-3.3, 1.3), (1.9, 5.6), (6.2, 9.9), (10.5, 13.6)) for k in range(int((z - a) / .2))]
    b += [on(((-1.3, -4.2), (-1.3, 7.0)), 1.9 * k, 1.9 * k + 1.8, .1, 1.35 + .1 * (k % 2), "#4a3c34", out=.02) for k in range(6)] + [on(((-1.35, -4.2), (-1.35, 7.0)), 1.9 * k, 1.9 * k + 1.8, 1.4, 1.75, "#a58a5a", out=.02) for k in range(6)] + clump(1.0, -1.6, 2.0, 1.9, "#8aa870", "#7a9a5c") + clump(-.2, -2.6, 1.6, 1.3, "#7a9a5c")
    ro("440050143", "Beżowy dom ze sklepioną sienią i wielkim kominem, ul. Rosiczkowa 8", "a beige house under brown tiles: the eave reaches far over the entrance, an arched brown door at the head of red steps with dark turned rails, the garage beneath the right window; a long low dormer, solar panels and an unusually big stepped brick chimney; on the left side a balcony below the gable. Rounded brown pales between white brick piers.",
       [22.9710443, 53.8338586], 10.3, 9.8, colors(latte, fudge, WHITE, "#8a5a4a", chimney="#9a4a38"), 5.3, [flat([.2, 8.4, 1.3, 9.6], latte, 5.32)], b, party=False, low=[(4.02, 12, -1, 1.08, .05)], outer=(), seen="the front and the left side", over=.03)
    # 10
    siding, zinc, umbra = "#e8eaea", "#c5c9ca", "#6d3f38"
    b = saddle(0, 19.2, 1.8, 9.2, 14.0, 6.75, 8.15, 7.1, 6.3, siding, zinc, .3, (.25, .25), .1) + [slab(0, 19.2, 1.76, 1.8, 3.1 + .2 * k, 3.12 + .2 * k, "#d0d4d5") for k in range(19)] + [slab(-.2, 19.4, 1.45, 1.55, 6.55, 6.72, "#a5674a")]
    b += windows([(1.7, 2.0, 4.5, 5.85, 2), (6.2, 1.5, 4.5, 5.85, 2), (12.3, 1.4, 4.5, 5.8, 1), (16.9, 1.9, 4.5, 5.8, 2)], WHITE, 1.74) + [slab(8.0, 8.9, 1.7, 1.76, 2.95, 4.95, "#8a4a3a"), *windows([(10.1, .85, 3.6, 4.9, 1)], WHITE, 1.74), slab(7.9, 9.3, 1.73, 1.77, .4, 1.4, "#a5503c"), slab(11.6, 14.1, 1.72, 1.77, 0, 2.3, umbra), slab(16.1, 17.4, 1.72, 1.77, 0, 2.2, "#4d575c"), slab(16.65, 16.85, 1.7, 1.72, 0, 2.2, WHITE), slab(18.3, 18.8, 1.66, 1.74, 3.1, 3.5, "#3a3d42")]
    b += deck(7.2, 11.4, 2.95, .1, 1.76, "iron", "#3a3a3c") + flight(4.4, 7.2, .1, 2.9, .2, 1.3, "#8a6a5a", 9, "#3a3a3c") + [slab(12.2, 13.4, 8.6, 9.4, 7.9, 9.0, "#8a4a3c", pattern="brick"), slab(9.6, 10.8, 9.0, 9.8, 7.9, 9.2, "#4d4a48"), slab(2.8, 6.6, 9.4, 10.0, 7.8, 8.4, "#6d4a3c")]
    b += [slab(-3.4, 2.0, -9.6, -5.0, 0, 2.3, "#a5a39c"), sheet(-3.7, 2.3, -10.0, -4.6, 2.2, 3.1, "#b5b3ab", over=0), slab(-3.1, -.6, -9.65, -9.6, .05, 2.0, "#8a887f")] + [slab(21.0, 21.6, 1.55, 1.6, 1.4, 2.4, WHITE)]
    b = push(b, -.16) + [slab(0, 19.2, 1.62, 2.0, 0, 3.0, "#d5d2cc"), slab(0, 19.2, 1.62, 2.0, 3.0, 6.65, siding)]
    ro("440049747", "Długi dom w białych deszczułkach w głębi działki, ul. Rosiczkowa 10", "a long low-pitched building across the back of an open plot, its upper floor in white level siding, the ground floor in pale render with a brown garage door: an iron landing with a stair before the brown door in the middle, a lower grey wing at the right and an old shed in the yard. Photographed over a building site.",
       [22.9708793, 53.8336226], 24.1, 18.4, colors(siding, zinc, WHITE, "#b5b2ab", chimney="#8a4a3c"), 6.3, [flat([.2, 19.0, 2.0, 13.8], siding, 6.32), flat([19.4, 23.9, 1.9, 18.0], "#a5a7a5", 4.2)], b, party=False, low=[(7.6, 11.7, -1, 1.7, .05), (19.25, 26, -1, 20, 4.1)], outer=(), seen="the front, from the street 35 metres away", over=.05)
    # 14
    biscuit, plum, iron = "#dccaa8", "#7a4a4c", "#2f2a28"
    b = saddle(0, 10.0, 0, 5.0, 9.4, 8.35, 11.0, 8.35, 7.9, biscuit, "#8f7a6a", .4, (1.3, .3)) + [sheet(6.1, 10.3, .32 * k - .4, .32 * k - .34, 8.18 + .17 * k, 8.21 + .17 * k, "#7a6658", over=0, thick=.15) for k in range(1, 16)]
    b += windows([(1.55, 1.5, 6.3, 7.45, 2), (3.8, .7, 6.5, 7.4, 1), (2.0, 1.6, 3.2, 4.6, 2)], plum, 1.3) + [slab(4.8, 5.6, 1.24, 1.3, 5.2, 7.3, "#5a3438")] + windows([(7.5, 1.5, 5.85, 7.35, 2), (7.5, 1.5, 3.0, 4.4, 2)], plum) + [slab(5.95, 6.05, -.1, 0, 0, 8.1, plum), slab(9.8, 9.95, -.08, 0, 0, 8.1, "#8a7a70"), slab(-1.05, -.92, 1.0, 1.13, 0, 8.2, "#6d5a8a"), slab(-1.1, 6.0, .2, 1.3, 4.95, 5.12, "#b5a890"), *fins(-1.0, 5.9, .25, 5.12, .95, "iron", iron)]
    b += [slab(2.8, 3.7, 3.4, 4.1, 10.0, 11.6, "#8a4a3c", pattern="brick"), slab(6.5, 7.1, 4.6, 5.2, 10.6, 11.9, "#a5503c", pattern="brick"), slab(3.0, 3.25, 3.6, 3.85, 11.6, 12.1, "#5a8a80")] + window_on(left(9.4), 4.5, 1.1, 5.6, 6.9, plum)
    b += hedge(-1.0, 8.9, -4.0, 1.9, 0, 4.7, ("#3f5f34", "#4a6d3c", "#36542c")) + hedge(9.3, 16.2, -4.0, 1.9, 0, 4.6, ("#3f5f34", "#4a6d3c", "#36542c")) + hedge(-8.6, -1.6, -3.6, 1.5, 0, 2.7, ("#5a8a34", "#66963c", "#4f7c2e"))
    b += [q for t in (-2.5, -.5, 3.5, 7.4, 11.3, 15.2) for q in (slab(t - .22, t + .22, -4.9, -4.46, 0, 1.55, "#c5b9a5", pattern="brick"), slab(t - .28, t + .28, -4.96, -4.4, 1.55, 1.66, "#6d5a50"))] + [q for a, z, w in ((-2.2, -.8, 0), (-.2, 3.2, 1), (3.8, 7.1, 1), (7.7, 11.0, 1), (11.6, 14.9, 1), (-8.4, -2.8, 0)) for q in lane((a, -4.68), (z, -4.68), "pales", "#4a3a34", None, ("#c5b9a5", .3) if w else None, 1.45, 3.4)]
    ro("440050203", "Beżowy dom za pięciometrowym żywopłotem, ul. Rosiczkowa 14", "a two-storey beige house of which only the upper floor shows over a dark thuja hedge almost five metres high: small windows in plum frames, an open gallery under the drawn-out eave with a violet post at the left; brown pales between piers of pale brick. The gallery's railing and the ground floor behind the hedge are guesses.",
       [22.9715276, 53.8334494], 10.0, 9.4, colors(biscuit, "#8f7a6a", plum, "#b5a890", chimney="#8a4a3c"), 7.9, [flat([1.3, 9.8, 1.5, 9.2], biscuit, 7.92)], b, party=False, low=[(-1, 6.0, -1, 1.28, .05), (-1, 1.15, 5.15, 11, .05)], outer=(), seen="the upper floor above the hedge", over=.03)
    # the workshop
    lime, eternit, gate, dorm = "#d5d3cb", "#8a96a0", "#8a9498", "#6d6a68"
    b = saddle(0, 23.8, 0, 6.0, 12.0, 5.05, 8.55, 5.05, 4.6, lime, eternit, .5, (.4, .4)) + [sheet(-.4, 24.2, .75 * k - .45, .75 * k - .42, 4.79 + .4375 * k, 4.81 + .4375 * k, "#78848e", over=0, thick=.17) for k in range(1, 9)]
    for t in (3.6, 9.3, 15.5, 21.0):
        b += gablet(t - .8, t + .8, 1.3, 4.0, 5.6, 6.7, 7.45, dorm, eternit, over=.2, out=.25) + windows([(t, .95, 5.95, 6.75, 2)], WHITE, 1.3)
    for t in (9.3, 15.3, 20.5):
        b += [slab(t - 1.9, t + 1.9, -.04, 0, 0, 4.1, gate), slab(t - .02, t + .02, -.06, -.04, 0, 4.1, "#5f686c")] + [slab(t + x - .2, t + x + .2, -.055, -.04, y, y + .5, "#4a555c") for x in (-1.55, -1.0, -.45, .45, 1.0, 1.55) for y in (3.0, 3.55)] + [slab(t - 1.9, t + 1.9, -.058, -.04, y, y + .05, "#75807f") for y in (1.2, 2.7)] + [slab(t + x - .02, t + x + .02, -.058, -.04, .13, 2.7, "#75807f") for x in (-1.25, -.65, .65, 1.25)]
    b += windows([(1.6, 1.3, 1.6, 3.0, 2), (4.9, 1.5, 1.6, 3.0, 2)], WHITE) + [slab(5.8, 6.6, -.05, 0, .1, 2.2, "#5a6468"), slab(5.6, 6.2, 5.0, 5.6, 8.3, 9.8, "#8a8a84")] + [slab(12.2, 12.5, -.03, 0, 0, 4.6, "#c5c2b8")]
    maroon = "#7a3a34"
    b += [on(((-9.0, -26.4), (33.0, -26.4)), .0, 42.0, 0, .12, "#a5a199", out=.12, near=-.12)] + [q for a, z in ((-9.0, 6.0), (6.4, 13.0), (13.0, 19.6), (20.0, 23.0), (23.4, 33.0)) for q in lane((a, -26.4), (z, -26.4), "iron", maroon, None, None, 1.4, 3.3)] + [slab(t - .1, t + .1, -26.5, -26.3, 0, 1.65, maroon) for t in (6.2, 19.8, 23.2)]
    b += [q for t, y in ((-2.0, 1.5), (-6.0, 1.2)) for q in [slab(t - 2.2, t + 2.2, -22.0 - .2 * k, -19.6 + .1 * k, .24 * k, .24 * k + .17, ("#a5835c", "#8f7050", "#b5946a")[k % 3]) for k in range(int(y / .24))]]
    ro("440049798", "Warsztat z trzema wrotami i czterema lukarnami, ul. Rosiczkowa", "a long workshop at the back of a yard full of building machines: three pairs of grey metal gates with rows of small panes, a steep roof of blue-grey corrugated sheets with four pointed dormers; stacks of boards behind a rust-red iron fence.",
       [22.9714757, 53.8331105], 23.8, 12.0, colors(lime, eternit, WHITE, "#a5a199", chimney="#8a8a84"), 4.6, [flat([.2, 23.6, .2, 11.8], lime, 4.62)], b, party=False, outer=(), seen="the front, from the street 37 metres away", over=.03)
    # 20
    snow, ruby, bark = "#e2e2e0", "#9a4a4c", "#5a3a34"
    b = saddle(1.6, 11.5, 0, 4.4, 8.8, 8.05, 10.95, 8.05, 7.5, snow, "#7a5a50", .4, (.35, .35)) + seams(1.3, 11.8, -.4, 4.4, 7.8, 10.95, "#694c44", .4) + windows([(3.7, 1.0, 7.0, 7.85, 1), (6.6, .7, 6.3, 7.7, 1), (9.7, 1.6, 6.3, 7.75, 3), (3.7, 1.05, 4.25, 5.2, 1), (6.6, .8, 3.35, 4.8, 1), (9.75, 1.6, 3.4, 4.85, 2)], bark)
    b += rubble(((1.6, 0), (11.5, 0)), 0, 9.9, 0, 2.35, "#8a4244", ("#a5525a", "#93444a", "#b0606a"), .55, .025) + windows([(3.75, 1.0, 1.75, 2.6, 1), (6.5, 1.1, .85, 1.75, 1), (9.7, 1.1, .85, 1.75, 1)], bark, -.045) + [slab(2.2, 2.6, -.03, 0, 5.05, 5.35, "#3a3a3c"), slab(11.35, 11.47, -.1, 0, 0, 7.9, bark)]
    b += [slab(7.2, 7.9, 3.6, 4.3, 10.2, 12.6, "#7a5a50"), slab(5.6, 6.2, 4.4, 5.0, 10.6, 11.7, "#7a5a50")] + rubble(((0, 2.1), (1.6, 2.1)), 0, 1.6, 0, 2.3, "#8a4244", ("#a5525a", "#93444a", "#b0606a"), .5, .02) + windows([(.8, .6, 1.2, 2.0, 1)], WHITE, 2.05)
    L = ((1.6, 7.8), (1.6, 0))
    b += [q for x, w, y, z in ((4.0, .7, 9.2, 9.9), (5.0, .75, 7.0, 7.9)) for q in window_on(L, x, w, y, z, bark, across=1)] + [on(L, 3.6, 4.6, 2.4, 4.6, "#5a2f2a", out=.05), slab(-.3, 1.6, 2.0, 4.3, 2.3, 2.42, "#b5b0a8"), slab(1.0, 1.4, 2.04, 2.06, .1, 2.0, "#8a5a38")]
    b += [q for line, long in ((((-.25, 2.05), (1.5, 2.05)), 1.75), (((-.25, 3.0), (-.25, 2.05)), .95)) for q in (*(on(line, .2 * k, .2 * k + .09, 2.42, 3.3, "#eceae6", out=.04, near=-.04) for k in range(int(long / .2) + 1)), on(line, 0, long, 3.3, 3.4, "#8a3f38", out=.07, near=-.07))]
    b += [slab(-.3 - .3 * (k + 1), -.3 - .3 * k, 3.0, 4.2, 0, 2.3 - .27 * (k + 1), "#9a4a4c") for k in range(8)] + [slab(-.45 - .3 * k, -.36 - .3 * k, 2.98, 3.06, 2.05 - .27 * k, 3.1 - .27 * k, "#eceae6") for k in range(8)] + [pitch(-2.75, .95, -.25, 3.2, 2.95, 3.09, "#8a3f38", .1)]
    b += window_on(side(11.5, 4.1), 2.0, 1.2, 6.2, 7.5, bark) + window_on(side(11.5, 4.1), 2.0, 1.2, 3.3, 4.6, bark)
    b += [slab(8.8 + .75 * k, 9.45 + .75 * k, -1.4, -.8, 0, .55, "#dfdfdc", shape="bush") for k in range(4)]
    blue, rosy = "#7a8494", "#a5505a"
    b += [q for t, d in ((3.0, -6.6), (9.8, -6.6), (16.2, -6.6), (.2, -4.2), (-1.8, -1.6)) for q in (slab(t - .24, t + .24, d - .24, d + .24, 0, 1.5, blue), slab(t - .32, t + .32, d - .32, d + .32, 1.5, 1.6, "#6a7484"))] + [q for p, n in ((((3.0, -6.6), (9.8, -6.6)), 0), (((9.8, -6.6), (16.2, -6.6)), 0), (((.2, -4.2), (3.0, -6.6)), 0), (((-1.8, -1.6), (.2, -4.2)), 0)) for q in lane(*p, "iron", rosy, None, (blue, .25), 1.25, 6)]
    ro("440049685", "Biały trzypiętrowy dom na czerwonym kamiennym cokole, ul. Rosiczkowa 20", "a plain tall white house at the corner of a side lane, its nine windows in brown frames all of different sizes, on a base of dark red cut stone; on the left side a flight of steps with fat white balusters climbs to a door on the first floor; two chimneys as brown as the roof; rosy iron bars between blue-grey piers run round the corner lawn.",
       [22.9720106, 53.8330242], 11.5, 8.9, colors(snow, "#7a5a50", bark, ruby, chimney="#7a5a50"), 7.5, [flat([1.8, 9.4, .2, 7.6], snow, 7.52)], b, party=False, low=[(-1, 1.58, -1, 10, 2.3)], outer=(), seen="the front and the left side", over=.03)
    # 22
    lily, navy = "#efece2", "#55545c"
    b = saddle(0, 9.6, 0, 4.7, 9.5, 5.95, 10.35, 6.2, 5.4, lily, navy, .5, (.35, .35)) + [sheet(-.35, 9.95, .5 * k - .45, .5 * k - .41, 5.57 + .468 * k, 5.61 + .468 * k, "#46454d", over=0, thick=.16) for k in range(1, 11)]
    b += windows([(2.0, 1.6, 3.8, 5.1, 2), (7.3, 1.65, 3.7, 5.1, 2), (1.3, 1.25, 1.15, 2.1, 2), (3.9, 1.2, 1.15, 2.1, 2)], WHITE) + [slab(4.2, 5.2, -.05, 0, 2.75, 5.15, WHITE), slab(4.3, 5.1, -.07, -.05, 2.85, 5.05, "#8d9599")] + [slab(-.9, 6.3, -1.1, 0, 2.53, 2.7, "#e0dcd0")]
    b += [slab(-.85, 6.25, -1.05, -1.02, 2.9 + .2 * k, 2.93 + .2 * k, "#b9bec2") for k in range(6)] + [slab(t - .02, t + .02, -1.07, -1.0, 2.7, 3.95, "#b9bec2") for t in (-.85, .9, 2.7, 4.5, 6.25)] + [q for a, z in ((.0, 1.1), (8.3, 9.6)) for q in (slab(a, z, -.02, 0, 3.75, 5.15, "#8f9094"), *(slab(a, z, -.03, -.02, y, y + .05, "#e5e2d8") for y in (4.2, 4.65)))] + [on(side(9.6, 9.5), 0, 1.5, 3.75, 5.15, "#8f9094", out=.03)]
    b += [slab(5.4, 6.2, 4.4, 5.1, 9.8, 11.6, "#a5503c", pattern="brick"), *tiled(1.6, 1.6, 1.6, 7.45, 4.7, 10.35, 1), slab(5.6, 5.8, -.04, 0, 3.8, 4.1, "#e5e5e0"), slab(9.5, 9.62, -.1, 0, 0, 5.8, "#4a3f3c")]
    b += [q for s, w, y, z in ((3.4, 1.0, 6.4, 7.8), (6.3, 1.0, 3.4, 4.7), (2.6, 1.0, 3.4, 4.7), (4.6, .8, 1.0, 2.0)) for q in window_on(side(9.6, 9.5), s, w, y, z, WHITE)] + lane((-1.4, -6.2), (6.0, -6.2), "iron", "#2a2c30", "#2a2c30", ("#b5b0a5", .3), 1.4, 2.5, wide=.12) + lane((6.2, -6.2), (8.4, -6.2), "iron", "#2a2c30", "#2a2c30", None, 1.5, 1.1, wide=.12) + tree(7.4, -2.2, 2.4, 1.3, 4.1, ("#4f6f34", "#5f8040", "#a5503c")) + clump(3.6, -3.8, 3.0, 1.9, "#5f7038", "#7a4a3c") + clump(.4, -4.4, 2.6, 1.2, "#4f7034", "#5f8040")
    ro("440050189", "Kremowy dom z szarymi pasami i długim balkonem, ul. Rosiczkowa 22", "a cream house under dark violet-grey tiles with bands of grey plaster between its upper windows, a long balcony with level steel rails over two low windows; a rowan and climbing shrubs behind black iron at the end of a side lane.",
       [22.9720975, 53.8328456], 9.6, 11.1, colors(lily, navy, WHITE, "#d0cabb", chimney="#8a4a3c"), 5.4, [flat([.2, 9.4, .2, 9.3], lily, 5.42)], b, party=False, low=[(-1, 12, 9.52, 13, 5.0)], outer=(), seen="the front and the right side", over=.03)
    # 24
    chalky, dark, grout = "#cfccc2", "#7a6a62", "#a9a69c"
    def blocks(line, long, y0, y1, points=None):                              # bare walls of pale blocks: courses and upright joints
        return [on(line, .02, long - .02, y0 + .25 * k, y0 + .25 * k + .025, grout, out=.012) for k in range(1, int((y1 - y0) / .25))] + [on(line, .25 + .5 * j + .25 * (k % 2), .27 + .5 * j + .25 * (k % 2), y0 + .25 * k, y0 + .25 * (k + 1), grout, out=.012) for k in range(int((y1 - y0) / .25)) for j in range(int((long - .6) / .5))]
    b = saddle(0, 9.2, 0, 4.25, 8.5, 8.85, 11.35, 8.85, 8.5, chalky, dark, .35, (.45, .45)) + blocks(((0, 0), (9.2, 0)), 9.2, .3, 8.7) + blocks(left(8.5), 8.5, .3, 8.8)
    L = left(8.5)
    b += window_on(L, 4.25, 1.1, 9.0, 10.5, WHITE, out=.06) + [q for s in (2.0, 6.3) for y in (6.3, 3.4) for q in window_on(L, s, 1.5, y, y + 1.45, WHITE, out=.06)] + windows([(2.0, 1.6, 6.2, 7.6, 2), (4.6, 1.0, 5.4, 7.6, 1), (2.0, 1.6, 3.3, 4.7, 2)], WHITE, -.015) + deck(3.6, 5.8, 5.4, -1.0, 0, "iron", "#5a5654")
    b += flight(5.6, 8.6, .1, 2.7, -1.3, -.1, "#8a8880", 9, "#4a4a48") + [slab(4.4, 5.6, -1.3, 0, 2.5, 2.7, "#8a8880"), slab(4.6, 5.5, -.06, 0, 2.7, 4.7, "#6d4a3c"), slab(7.0, 7.7, 3.6, 4.2, 10.6, 12.2, "#8a8a86"), slab(5.2, 5.8, 4.4, 5.0, 11.0, 12.1, "#8a8a86")]
    old_ = "#8a8074"
    b += [on(((-4.2, -5.0), (7.4, -5.0)), .24 * k, .24 * k + .1, .1, 1.05 + .12 * ((k * 5) % 3), old_, out=.02, near=-.02) for k in range(48)] + [on(((-4.2, -5.0), (7.4, -5.0)), 0, 11.6, y, y + .07, old_, out=-.02, near=-.06) for y in (.35, .85)]
    b += tree(8.6, -2.6, 4.4, .3, 6.6, ("#7a9a4c", "#8aa858", "#6d8c42")) + clump(4.6, -3.6, 3.6, 3.2, "#8aa040", "#6d8c3c") + spruce(.6, -2.8, 3.4, 8.0, "#6d7f48") + tree(-3.4, -.6, 4.2, .3, 5.6, ("#5f7f3a", "#6d8c44", "#527034")) + clump(12.4, -3.6, 4.0, 2.6, "#7a9a48", "#a5806a")
    ro("440049873", "Dom z gołych bloczków w zaroślach, ul. Rosiczkowa 24", "a tall house of bare pale blocks that never got its render, sunk in a wild garden: white windows, one of them high in the gable towards the bend of the street, an outer stair at the right end; what stands behind the thuja in the middle of the front is a guess; remains of an old grey fence.",
       [22.9723678, 53.8327587], 9.2, 8.5, colors(chalky, dark, WHITE, "#a9a69c", chimney="#8a8a86"), 8.5, [flat([.2, 9.0, .2, 8.3], chalky, 8.52)], b, party=False, outer=(), seen="the front between the trees and the upper part of the left side", over=.03)
    # 26
    cement, wood, rusty, tilework = "#a5a6a4", "#7a4a34", "#5a3a34", "#4d463f"
    b = prow((6.5, 11.55), (9.0, 8.75), (0, 10.7), [(0, 1.5, 2.9, cement), (1.5, 10.7, 0, cement)], 8.0, "#6d5a50", wood, low=8.4, over=.6, out=1.1, back=.4) + windows([(3.1, 1.3, 6.4, 7.7, 2), (3.1, 1.3, 3.6, 4.9, 2), (7.6, 1.6, 6.4, 7.8, 2), (7.6, 1.6, 3.6, 5.0, 2)], WHITE)
    b += [slab(-1.6, 1.5, 1.7, 5.2, 0, 5.75, "#ebe9e4"), slab(-1.75, 1.5, 1.5, 5.3, 5.75, 5.95, "#7a5a4c"), *fins(-1.65, 1.45, 1.55, 5.95, 1.0, "pales", "#6d564c"), *grid(((-1.68, 5.2), (-1.68, 1.55)), 0, 3.65, 5.95, 1.0, "pales", "#6d564c"), slab(0, 1.5, 2.84, 2.9, 6.0, 9.4, "#ebe9e4"), slab(.4, 1.2, 2.8, 2.84, 6.0, 8.0, "#5a463c")]
    b += rubble(((.1, 1.7), (1.5, 1.7)), 0, 1.4, 3.0, 5.6, "#a5805c", ("#b58f68", "#97734f", "#c09a72"), .32, .02) + [slab(.45, 1.35, 1.6, 1.67, 3.0, 5.0, "#5a3028"), slab(-.75, -.45, 1.65, 1.7, 4.6, 5.0, "#dcd8cf"), sheet(-.1, 1.9, .6, 1.8, 5.3, 5.75, "#6d4a3c", over=.05), slab(-.1, 0, 1.5, 1.68, 4.6, 5.0, "#3a3230")]
    b += [slab(.1, 2.2, .3, 1.7, 2.8, 3.0, "#7a5a4c"), *fins(.2, 2.2, .35, 3.0, .95, "iron", rusty), *flight(-2.6, .1, 1.2, 2.95, .5, 1.6, "#8a5a4c", 7, rusty), slab(-3.4, -2.6, .5, 1.6, 0, 1.25, "#7a5a4c"), *(slab(-3.0 + .3 * k, -2.96 + .3 * k, .42, .46, 0, 1.2 + .15 * max(0, k - 2), "#4a2c28") for k in range(17)), slab(-2.6, 2.1, .52, .6, 0, 1.3, "#3f2a26")]
    b += [slab(1.6, 4.9, -2.6, 0, 0, 2.4, "#6d5a44", pattern="timber"), sheet(1.4, 5.2, -3.0, .0, 2.4, 3.1, tilework, over=.1)] + [slab(8.0, 8.7, 3.6, 4.3, 10.4, 12.2, "#8a4a3c", pattern="brick")]
    b += [on(((-6.6, -4.4), (1.2, -5.0)), .2 * k, .2 * k + .16, .1, 1.35 + .12 * (1 - ((k - 19) / 19) ** 2), "#6d3a34", out=.03, near=-.01) for k in range(39)] + [on(((-6.6, -4.4), (1.2, -5.0)), 0, 7.8, y, y + .08, "#5a2e2a", out=-.01, near=-.06) for y in (.35, 1.0)] + [slab(t - .22, t + .22, d - .22, d + .22, 0, 1.55, "#6d3a34") for t, d in ((-6.9, -4.4), (1.5, -5.0))]
    b += [on(((1.9, -5.0), (10.6, -5.2)), .22 * k, .22 * k + .1, .1, 1.05 + .08 * ((k * 7) % 3), "#b5aca0", out=.02, near=-.02) for k in range(39)] + tree(5.6, -3.4, 4.8, .4, 7.4, ("#9ab058", "#8aa04c", "#b0a850")) + tree(9.6, -3.2, 4.4, .4, 6.8, ("#8aa04c", "#9ab058", "#7a9044")) + clump(-4.6, 4.6, 3.4, 3.6, "#4a6d34", "#5a7a3c")
    late("440049546", "Szary dom z tarasem i ceglanym gankiem, ul. Rosiczkowa 26", "a tall house in bare grey cement whose roof leans out on wooden struts; beside it a white part with a terrace on top, below that the brown door in a field of golden brick at the head of a stair with bulging iron rails, the space under it closed with a dark lattice; brown boards across the drive, wild trees before the rest of the front, whose windows are partly guessed.",
         [22.9723035, 53.8325712], 11.2, 9.1, colors(cement, "#6d5a50", WHITE, "#8a8a86", chimney="#8a4a3c"), 8.4, [flat([.2, 10.5, 3.1, 7.7], cement, 8.42)], b, party=False, low=[(-1, 7.28, 7.95, 11, .05), (10.72, 13, 6.2, 11, 8.0)], outer=(), seen="the left part of the front and the side with the stair", over=.03)
    # the range behind no. 20
    lamb, orange_, port = "#cfcdc6", "#a5744f", "#5f4440"
    b = saddle(19.3, 40.4, .3, 11.0, 11.95, 4.35, 5.95, 5.9, 3.9, lamb, orange_, .25, (.1, .3), .1) + [wedge(1.0, 19.3, 3.3, 11.9, 3.9, 5.2, 6.35, lamb), sheet(.6, 19.3, 3.3, 11.9, 5.25, 6.4, "#8a8a86", over=.15)] + [sheet(round(19.3 + .8 * k, 3), round(19.33 + .8 * k, 3), .4, 11.0, 4.45, 6.08, "#8f5f40", over=0, thick=.05) for k in range(1, 27)]
    W = ((19.3, 0), (40.5, .6))                                               # the mapped front runs askew
    b += [q for x, w, y, z, n in ((2.7, .9, 3.0, 3.6, 1), (10.7, 1.5, 2.0, 3.1, 2), (14.8, 2.2, 1.7, 3.1, 3)) for q in window_on(W, x, w, y, z, port, across=n)] + [on(W, 6.1, 8.9, .05, 2.9, port, out=.04), on(W, 17.0, 20.2, .05, 3.1, port, out=.04), on(W, 17.3, 19.9, 2.0, 2.8, "#4d575c", out=.07), *(on(W, 17.0 + .8 * k, 17.06 + .8 * k, .05, 3.1, "#4a3430", out=.09) for k in range(1, 4)), slab(23.6, 24.3, 6.0, 6.6, 5.0, 7.0, "#8a8a84"), on(((.9, 2.4), (18.8, 3.4)), 6.0, 9.0, .05, 2.9, "#5a5450", out=.04), on(W, 0, 21.2, 3.8, 4.4, lamb, out=.02, near=-.3)]
    ro("440050022", "Długi warsztat pod rdzawą blachą na tyłach, ul. Rosiczkowa", "a long low range across the backs of the plots, pale render under orange-brown sheet with brown doors and a big panelled gate at the end of a lane; its other half under grey sheet is hidden from the street and guessed.",
       [22.9717597, 53.8327774], 40.5, 11.9, colors(lamb, orange_, port, "#a5a199", chimney="#8a8a84"), 3.9, [flat([1.2, 19.0, 3.6, 11.6], lamb, 3.92), flat([19.6, 40.0, 1.0, 11.6], lamb, 3.92)], b, party=False, outer=(), seen="the right half, from the street 42 metres away", over=.03)
    # 17
    white, slate, cherry = "#eceae7", "#5f6064", "#7a4544"
    b = saddle(0, 10.6, 0, 5.2, 10.4, 7.05, 9.55, 6.75, 5.6, slate, cherry, .55, (.4, .4)) + windows([(2.4, 1.3, 3.8, 5.3, 1), (9.7, 1.25, 3.7, 5.2, 2), (3.0, 2.6, .8, 2.4, 1), (9.7, 1.4, 1.3, 2.2, 1)], "#4a4644") + [slab(0, 5.3, -.03, 0, 0, 5.6, white)]
    b += loggia(5.5, 8.7, 1.2, .1, 5.55, white, 2.9)[:3] + [slab(5.4, 10.7, -.9, 1.2, 2.7, 2.88, "#c5c2bb"), slab(5.8, 6.7, 1.12, 1.17, 2.9, 5.1, "#4a3f3a"), slab(7.0, 8.0, 1.12, 1.17, .1, 2.2, "#3f3c3a"), *(slab(5.45, 10.65, -.88, -.83, y, y + .13, "#8a7a6c") for y in (3.15, 3.65)), *posts((5.45, 8.0, 10.55), -.9, 3.85, "#8a7a6c", .1, 2.88), slab(6.7, 7.0, 1.13, 1.17, .3, 2.6, "#b5a08a"), slab(10.5, 10.62, -.12, 0, 0, 6.9, slate)]
    R = side(10.6, 10.4)
    b += [on(R, 0, 10.4, 0, 5.6, white, out=.02), on(R, 4.6, 5.3, 6.9, 8.3, "#33353a", out=.03), on(R, 6.6, 7.6, .1, 2.0, "#5a5654", out=.05), on(R, 8.6, 9.2, .9, 1.8, "#4d575c", out=.05), on(R, 6.4, 7.8, 2.0, 2.15, "#b5a89c", out=.08)] + [slab(4.6, 5.6, 4.6, 5.3, 9.3, 10.8, "#5a4a46")]
    b += [slab(-6.0, -3.2, -.2, 3.0, 0, 2.4, "#6d4a42"), sheet(-6.3, -2.9, -.6, 3.3, 2.7, 2.35, "#8a9094", over=0)] + cypress(14.2, .4, 2.6, 4.2, ("#4a6d34", "#567a3c", "#3f5f2c")) + clump(12.6, -1.4, 2.0, 1.6, "#7a9a48", "#8aa850")
    late("440050099", "Biały dom z grafitowym poddaszem i loggią, ul. Rosiczkowa 17", "a white house at the end of a dirt drive, its whole upper band and gable in graphite under dark cherry tiles: black windows of all shapes, at the right a balcony of two level boards before a recess and the door below it still without its render; a shed at the far left.",
         [22.9725172, 53.8324214], 10.7, 10.5, colors(white, cherry, "#4a4644", "#b5b2ab", chimney="#5a4a46"), 5.6, [flat([.2, 10.2, .2, 10.2], white, 5.62)], b, party=False, low=[(5.52, 8.68, -1, 1.18, .05)], outer=(), seen="the front and the right side", over=.03)
    # 6, to Goryczkowa
    go = street("ulica Goryczkowa", "2024-08")
    fog, clay, mud, copper = "#b9b8ae", "#8a4a40", "#6d5f56", "#a5584a"
    b = saddle(0, 7.4, 1.1, 6.7, 11.8, 8.85, 12.45, 9.7, 5.55, fog, copper, .4, (.35, 0)) + saddle(7.4, 10.7, 0, 6.7, 11.8, 6.9, 12.3, 8.3, 5.6, fog, "#8a4f42", .4, (0, .4)) + seams(-.3, 7.4, .7, 6.7, 8.6, 12.45, "#8f4a3e", .4) + seams(7.4, 11.1, -.4, 6.7, 6.58, 12.3, "#754338", .4) + [on(((7.4, 1.1), (7.4, 6.7)), 0, 5.6, 6.5, 8.7, fog, out=.01)]
    b += windows([(4.75, 1.1, 6.7, 8.0, 2), (1.8, 1.8, 3.85, 5.3, 2), (.35, .45, 4.3, 4.95, 1), (5.4, .75, 3.7, 5.2, 1)], bark, 1.1) + windows([(8.8, 1.2, 6.0, 6.5, 1)], WHITE) + windows([(8.5, 1.25, 3.7, 5.1, 2)], bark) + [slab(0, 7.4, 1.07, 1.1, 0, 2.55, mud), slab(7.4, 10.7, -.03, 0, 0, 2.55, mud), slab(4.6, 5.5, 1.02, 1.07, .05, 2.3, "#6d3428"), slab(6.2, 6.9, 1.02, 1.07, 1.3, 2.2, "#4d575c"), slab(9.6, 10.2, -.07, -.03, 1.2, 2.1, "#4d575c")]
    slatty = "#4a3434"
    b += [slab(-1.6, 4.6, -.4, 1.1, 5.55, 5.72, "#8a8578"), *(slab(-1.6, 4.5, -.38, -.32, 5.85 + .27 * k, 6.0 + .27 * k, slatty) for k in range(4)), *posts((-1.55, .4, 2.4, 4.4), -.36, 6.85, slatty, .1, 5.72), *(slab(-1.6, -1.54, -.35, 1.1, 5.85 + .27 * k, 6.0 + .27 * k, slatty) for k in range(4))]
    b += [sheet(4.5, 11.0, -1.4, 1.1, 5.15, 5.75, "#6d4238", over=.05), slab(4.4, 10.9, -1.2, 1.1, 2.9, 3.08, "#8a8578"), *(slab(4.5, 10.8, -1.18, -1.12, 3.2 + .26 * k, 3.34 + .26 * k, slatty) for k in range(4)), *posts((4.55, 6.6, 8.7, 10.7), -1.15, 5.2, slatty, .1, 3.08), *flight(1.4, 4.4, .3, 3.05, -1.1, .3, "#b5b0a5", 9), *(pitch(1.4, .85 + .27 * k, 4.4, 3.4 + .27 * k, -1.16, -1.1, slatty, .13) for k in range(4)), slab(.2, 1.6, -1.1, .3, 0, .3, "#a5a095"), *(slab(.0, 1.5, -1.16, -1.1, .4 + .27 * k, .54 + .27 * k, slatty) for k in range(3))]
    b += [slab(5.6, 6.3, 6.3, 7.0, 12.2, 14.4, "#c5bcae"), slab(5.5, 6.4, 6.2, 7.1, 13.9, 14.05, "#8a7a70"), slab(4.7, 4.85, 6.4, 6.55, 12.2, 13.9, "#b5b8ba"), slab(4.5, 5.6, 6.2, 7.0, 12.2, 12.9, clay)]
    b += lift([q for t in (-4.6, -.6, 2.4, 5.0, 6.7, 9.6, 12.6) for q in (slab(t - .22, t + .22, -6.2, -5.76, 0, 1.6, "#d5d2c8"), slab(t - .3, t + .3, -6.28, -5.68, 1.6, 1.7, "#efede6"))] + [slab(-6.6, -5.6, -6.3, -5.7, 0, 1.9, "#e5e3da")] + [q for a, z, w in ((-5.5, -.9, 0), (-.3, 2.1, 1), (2.7, 4.7, 1), (5.3, 6.4, 0), (7.0, 9.3, 1), (9.9, 12.3, 1)) for q in lane((a, -6.0), (z, -6.0), "pales", "#4a3a36", None, ("#d5d2c8", .15) if w else None, 1.45, 5)], .45)
    b += [q for t, w, y in ((3.9, 1.7, 2.6), (7.9, 1.8, 2.6), (-7.0, 1.5, 2.4)) for q in cypress(t, -3.6, w, y, ("#6d9a34", "#7aa83c", "#5f8a2e"))] + clump(1.2, -3.6, 1.5, 1.1, "#a5b04c", "#8aa044") + [*pointed(-4.8, -1.6, 3.4, 6.6, 2.1, 3.1, "#3f5f4c"), *posts((-4.5, -2.0), 3.7, 2.1, "#6d4a34"), *fins(-4.5, -1.9, 3.7, 0, .9, "boards", "#7a5238")]
    go("440050111", "Szary dom z deskowymi tarasami, ul. Rosiczkowa 6", "a grey house at the crossing seen from Goryczkowa: two long terraces with brown balustrades of level boards, the lower one under its own brown roof and reached by a slanting stair, the roof along the street in two steps and two shades of red, a white chimney; dark pales between white piers, clipped thujas, a green garden shelter.",
       [22.9705539, 53.8339540], 10.7, 11.9, colors(fog, copper, bark, mud, chimney="#c5bcae"), 5.6, [flat([.2, 10.5, 1.3, 11.6], fog, 5.62)], b, party=False, low=[(-1, 7.38, -1, 1.08, .05)], outer=(), seen="the front to Goryczkowa", over=.03)
    # the building in the yard behind it
    dove, choc = "#c0beb6", "#5f463e"
    b = [slab(-.2, 10.9, 6.0, 6.35, 5.15, 5.5, choc), sheet(0, 16.6, 6.3, 13.1, 5.4, 7.2, "#8a8a88", over=.05), wedge(0, 16.6, 6.3, 13.1, 5.0, 5.3, 7.1, dove), slab(10.8, 16.75, -.35, .1, 2.75, 3.05, choc), sheet(10.6, 16.9, -.4, 6.3, 3.05, 4.7, "#7a5a4c", over=0), wedge(10.8, 16.6, 0, 6.3, 2.6, 3.0, 4.6, dove)]
    b += windows([(5.5, 1.5, 3.4, 4.4, 2), (8.3, 1.4, 3.4, 4.4, 2), (3.1, 1.2, .8, 2.1, 1), (1.4, 1.3, 3.4, 4.4, 2)], WHITE, 6.27) + [slab(4.3, 6.6, 6.24, 6.3, .05, 2.1, "#3a3838"), slab(0, 10.8, 6.27, 6.3, 2.6, 2.75, "#a5a39b")] + [slab(12.0, 16.0, -.05, 0, .05, 2.3, "#33353a"), slab(11.0, 11.8, -.03, 0, 0, 2.7, "#dcd9d0")] + window_on(((10.8, 6.3), (10.8, 0)), 3.0, 1.2, .9, 2.1, WHITE)
    b += [slab(8.8, 9.9, 8.0, 9.0, 6.2, 7.4, "#a5a5a0")] + clump(8.4, -1.6, 4.0, 2.4, "#7a8a70", "#8a7a74") + lift([q for t in (12.6, 15.4, 18.4) for q in (slab(t - .22, t + .22, -8.1, -7.66, 0, 1.6, "#d5d2c8"), slab(t - .3, t + .3, -8.18, -7.58, 1.6, 1.7, "#efede6"))] + [q for a, z in ((12.9, 15.1), (15.7, 18.1)) for q in lane((a, -7.9), (z, -7.9), "pales", "#4a3a36", None, None, 1.45, 5)], .4)
    go("440050177", "Niski szary budynek z garażem, ul. Rosiczkowa 6 (podwórze)", "a low grey building in the yard, its flat roof behind a brown fascia, white windows, a garage wing running out towards the street under a lean roof.",
       [22.9704050, 53.8338629], 16.6, 13.1, colors(dove, "#8a8a88", WHITE, "#a5a39b", chimney="#a5a5a0"), 5.0, [flat([.1, 16.5, 6.5, 12.9], dove, 5.02), flat([10.9, 16.5, .1, 6.2], dove, 2.62)], b, party=False, low=[(-1, 10.78, -1, 6.28, .05), (10.8, 18, -1, 6.28, 2.6)], outer=(), seen="the front from Goryczkowa", over=.03)


DATES.update({
    "440236277": (2005, 2011, "house with one gable and a lower wing with the garage"),
    "440237443": (2003, 2011, "house with one gable to the street"),
    "440236664": (1990, 2002, "tall house under one broad gable"),
    "440237343": (2008, 2013, "half of a pair of yellow brick, still unfinished in 2012"),
    "440237608": (2006, 2012, "half of a pair of yellow brick"),
    "629977943": (2008, 2012, "small house under coral tiles"),
    "629977942": (1930, 1960, "timber barn"),
})
HONEY = "#c9a86a"


def courses(line, long, y0, y1, color="#b08f55", g=.24):
    """Level joints on a wall of light brick."""
    return [on(line, .02, long - .02, y0 + g * k, y0 + g * k + .02, color, out=.012) for k in range(1, int((y1 - y0) / g))]


def rysia(street):
    """The whole of Rysia was photographed only in July 2012."""
    ry = street("ulica Rysia", "2012-07")
    # 3
    sand, umber, oak, brick = "#dccfb6", "#5c443b", "#5a382c", "#a5603c"
    b = prow((3.8, 9.0), (5.25, 5.35), (0, 7.4), [(0, 7.4, 1.8, sand)], 12.1, umber, "#4d3a32", low=2.85, over=.75, out=.7, back=.4) + saddle(7.4, 11, 0, 4.2, 8.3, 3.35, 6.35, 3.6, 2.85, sand, umber, .55, (0, .5)) + [sheet(3.5, 7.4, -.5, 1.8, 3.0, 4.75, umber, over=0, thick=.14)]
    b += windows([(3.7, 1.5, 4.7, 5.85, 2), (6.2, .7, 5.3, 5.95, 1), (3.5, 1.4, 1.9, 3.0, 2)], oak, 1.8) + [slab(5.4, 6.3, 1.72, 1.8, .15, 2.4, "#3a2a26"), slab(5.55, 6.15, 1.7, 1.72, .3, 2.2, "#4d3a34"), slab(8.0, 10.2, -.03, 0, .05, 2.15, "#4a332c"), *(slab(8.0, 10.2, -.04, -.03, .4 + .42 * k, .42 + .42 * k, "#5f463c") for k in range(4)), slab(9.0, 9.3, -.12, 0, 2.6, 2.85, "#3a3230"), slab(4.6, 4.9, -.05, .25, 0, 3.2, "#7a5444"), slab(6.6, 7.0, -.05, .25, 0, 3.2, "#7a5444"), slab(3.6, 7.0, 0, 1.8, 0, .15, "#a5a099"), slab(10.9, 11.0, -.5, -.4, 0, 3.0, umber)]
    b += tiled(8.0, 9.4, 1.4, 4.35, 4.2, 6.35, 2, "#7f93a0") + [slab(4.2, 5.2, 4.6, 5.2, 8.6, 9.7, HONEY, pattern="brick"), slab(8.0, 8.8, 4.2, 4.8, 6.2, 7.2, HONEY, pattern="brick"), slab(6.95, 11, -.02, 1.8, 0, .55, "#5f5650"), on(side(11, 8.3), 0, 8.3, 0, .6, "#5f5650", out=.02)] + window_on(side(11, 8.3), 5.4, 1.1, 1.3, 2.6, oak)
    A, Z = (-9.0, .2), (14.4, -3.4)
    at = lambda s: (round(A[0] + (Z[0] - A[0]) * s, 3), round(A[1] + (Z[1] - A[1]) * s, 3))  # noqa: E731
    b += [q for u, v, k in ((0, .16, "panel"), (.17, .30, "iron"), (.31, .44, "iron"), (.45, .52, "iron"), (.54, .74, "iron"), (.76, 1.0, "iron")) for q in ([on((at(u), at(v)), 0, .16 * 23.67, .1, 1.35, "#7a8084", out=.02, near=-.02)] if k == "panel" else lane(at(u), at(v), "iron", "#7a8084", None, ("#a5603c", .3) if v not in (.52, .74) else None, 1.4, 4))]
    b += [q for s in (0, .165, .305, .445, .53, .75, 1.0) for t, d in [at(s)] for q in (slab(t - .24, t + .24, d - .24, d + .24, 0, 1.5, brick, pattern="brick"), slab(t - .3, t + .3, d - .3, d + .3, 1.5, 1.6, "#5f4038"))] + clump(-4.6, 6.0, 4.4, 3.4, "#5f7a3a", "#4f6a32") + clump(1.6, -2.6, 1.6, .8, "#6d8c40")
    ry("440236277", "Piaskowy dom z wysokim szczytem i niższym skrzydłem, ul. Rysia 3", "a sand-coloured house of about 2008 under dark brown tiles: a steep gable at the left, at the right a lower wing with a brown garage door and two roof windows whose slope is drawn on over the entrance; yellow chimneys, grey bars and plates between brick piers.",
       [22.9902523, 53.8331769], 11.0, 12.2, colors(sand, umber, oak, "#5f5650", chimney=HONEY), 2.9, [flat([.2, 7.2, 2.0, 10.6], sand, 2.92), flat([7.6, 10.8, .2, 8.1], sand, 2.92)], b, party=False, low=[], outer=(), seen="the front and the right side", over=.03)
    # 1
    clay, fir = "#b0a48c", "#2f5440"
    b = prow((4.4, 9.05), (4.65, 4.75), (0, 8.7), [(0, 8.7, 0, clay)], 9.5, fir, "#5a4a3c", low=3.9, over=.75, out=1.1, back=.4) + windows([(4.4, 1.4, 4.75, 6.1, 2), (1.25, .8, 3.7, 4.45, 1), (4.4, 1.4, 1.5, 2.9, 2), (7.3, .8, 1.8, 2.9, 1)], WHITE)
    b += [slab(4.32, 4.48, -1.05, -.95, 7.5, 9.0, "#5f4a38"), face(((0, -1.0), (30, -1.0)), [(2.75, 7.4), (6.05, 7.4), (6.2, 7.24), (2.6, 7.24)], "#5f4a38", out=.05), face(((0, -1.0), (30, -1.0)), [(3.0, 7.4), (5.8, 7.4), (4.9, 7.72), (3.9, 7.72)], "#5f4a38", out=.05), slab(0, 8.7, -.02, 0, 0, .3, "#c9c5ba")] + [slab(t, t + .1, -1.0, 0, y, y + .1, "#5f4a38") for t, y in ((1.7, 6.3), (7.0, 6.3))]
    b += [slab(8.7, 11.5, 2.08, 2.1, .25 * k, .25 * k + .02, "#a5a39b") for k in range(1, 13)] + [slab(8.6, 11.7, 1.9, 8.6, 3.2, 3.36, "#6d6a62")] + window_on(left(9.5), 3.4, 1.0, 1.5, 2.8, WHITE) + window_on(left(9.5), 7.0, 1.0, 1.5, 2.8, WHITE)
    b += tree(-.6, -3.4, 2.0, 1.2, 3.8, ("#7a9a48", "#8aa858", "#6d8c40")) + clump(.2, -1.6, 1.4, 1.4, "#4a6a30", "#5a7a3c") + [slab(t, t + .12, d, d + .12, 0, 1.4, "#cfc9bc") for t, d in ((-3.4, -4.6), (-4.6, -5.2))] + net((9.0, -1.2), (14.6, -1.0), "#6d6458", high=1.1, gap=1.4)
    ry("440237443", "Beżowy dom z łukową belką w szczycie, ul. Rysia 1", "a plain beige-grey house whose one steep gable faces the street, in its top a tie beam, a curved brace and a king post under dark green sheet; four white windows, a flat annex of white blocks at the right, no fence yet.",
       [22.9900625, 53.8329262], 11.5, 9.5, colors(clay, fir, WHITE, "#c9c5ba", chimney="#8a4a3c"), 3.9, [flat([.2, 8.5, .2, 9.3], clay, 3.92)], b, party=False, low=[(8.72, 13, 2.0, 9, 3.2)], chimneys=[(5.4, 5.6, 10.0)], outer=(), seen="the front", over=.03)
    # 4
    salmon, crimson, plinth, larch = "#d3a18a", "#9c3638", "#7a3f3e", "#9a5c34"
    b = prow((4.8, 10.75), (6.2, 6.2), (0, 9.6), [(0, 9.6, 0, salmon)], 10.1, crimson, "#4d3530", low=5.4, over=1.15, out=1.2, back=.6) + windows([(2.75, 1.4, 6.6, 8.0, 2), (6.5, 1.45, 6.6, 8.05, 2), (6.45, 1.5, 3.55, 5.05, 2)], WHITE)
    b += [slab(0, 9.6, -.03, 0, 0, 2.0, plinth, pattern="brick"), *windows([(1.8, .95, .6, 1.7, 2), (6.4, 2.6, .5, 1.75, 4)], WHITE, -.03), slab(6.35, 6.45, -.06, 0, 2.2, 2.35, "#3a3230")]
    L = left(10.1)
    b += [slab(-1.6, 0, 3.2, 7.6, 1.9, 5.0, larch, pattern="timber_upright"), slab(-1.7, 0, 3.0, 7.8, 1.72, 1.9, "#8a8278"), slab(-1.6, 0, 3.3, 7.6, 0, 1.72, plinth, pattern="brick"), *window_on(((-1.6, 7.6), (-1.6, 3.2)), 2.2, 1.6, 2.8, 4.2, WHITE), slab(-1.2, -.4, 3.14, 3.2, 1.95, 4.0, "#5a3428"), *(slab(-1.5, -.1, .4 + .4 * k, .8 + .4 * k, 0, .27 * (k + 1), "#7a4a40") for k in range(7)), face(((-1.55, .4), (-1.55, 3.2)), [(0, .95), (2.8, 2.85), (2.8, 2.97), (0, 1.07)], "#6d3a2c", out=.04), *(slab(-1.58, -1.5, d, d + .08, .27 * (d - .4) / .4, .95 + .27 * (d - .4) / .4, "#6d3a2c") for d in (.5, 1.4, 2.3, 3.1))]
    b += flank(L, 3.2, 6.2, 3.4, 6.6, 8.2, 8.75, "#dcd6cc", crimson) + window_on(((-.02, 10.1), (-.02, 0)), 4.7, 2.0, 7.05, 7.95, WHITE, across=3) + [slab(1.9, 2.6, 5.2, 5.9, 8.6, 9.7, "#6d3a34", pattern="brick")]
    b += [sheet(9.6, 12.0, .6, 5.6, 5.0, 4.95, "#b5bab5", over=0, thick=.05), *posts((11.8,), .7, 5.0, "#7a3a28", .12), *posts((11.8,), 5.4, 5.0, "#7a3a28", .12), slab(9.6, 11.9, .6, 5.6, 2.1, 2.25, "#7a3a28"), *(on(((11.88, .6), (11.88, 5.6)), 0, 5.0, 2.45 + .28 * k, 2.57 + .28 * k, "#8a4430") for k in range(3)), *(slab(9.6, 11.9, .6, .66, 2.45 + .28 * k, 2.57 + .28 * k, "#8a4430") for k in range(3)), slab(9.7, 11.7, .7, .75, 0, 2.0, "#6d3230", pattern="timber_upright")]
    pine, dark = "#8f6c38", "#6d3f38"
    b += lift([q for t in (-3.0, -.9, 2.0, 5.5, 9.9, 13.6, 15.2) for q in (slab(t - .2, t + .2, -5.5, -5.1, 0, 1.35, dark, pattern="brick"), slab(t - .26, t + .26, -5.56, -5.04, 1.35, 1.45, "#c5c2ba"))] + [q for a, z in ((-2.8, -1.1), (-.7, 1.8), (2.2, 5.3), (5.8, 9.6), (10.2, 13.3), (13.9, 15.0)) for q in lane((a, -5.3), (z, -5.3), "pales", pine, None, None, 1.35, 5)] + hedge(-1.4, 5.2, -7.0, 1.4, 0, 1.4, ("#5f8f34", "#6d9c40", "#527f2c")), -.45)
    b += spruce(-1.6, -3.0, 2.4, 4.4, "#5f7a78") + spruce(1.0, -2.6, 2.2, 4.2, "#5f7a78") + spruce(4.6, -2.6, 2.3, 4.2, "#5f7a78")
    ry("440236664", "Łososiowy dom pod szerokim czerwonym szczytem, ul. Rysia 4", "a tall salmon-pink house under one broad gable of crimson sheet on a dark brick base: three white windows and a wide one below, at the right a timber deck under a clear canopy; on the left side a porch clad in orange boards at the head of a stair and a dormer above it; three silver spruces, a hedge, yellow-brown pales between dark brick piers.",
       [22.9907317, 53.8323562], 9.6, 10.1, colors(salmon, crimson, WHITE, plinth, chimney="#6d3a34"), 5.4, [flat([.2, 9.4, .2, 9.9], salmon, 5.42)], b, party=False, outer=(), rear=[(2.6, 1.4, 1.2, 1.4), (6.8, 1.4, 1.2, 1.4), (2.6, 1.4, 4.0, 1.4)], seen="the front and the left side", over=.03)

    # 6A and 6, mirrored halves: a gable with a recessed balcony at the outer end, a low garage part towards the party wall
    violet, olive, hollow, choc = "#4d3d42", "#705a44", "#bd7450", "#4a2e26"
    def halfpair(w, ax, tm, roof, front, recess, low, tb):
        """t from the party wall: the garage part 0..tb, the recess tb..tm, the brick front tm..w; the gable's top at ax."""
        dm = 1.4
        q = saddle(0, tb + .8, dm, 5.3, 9.8, 3.55, 7.7, 4.4, 3.0, low, roof, .55, (0, 0))
        q += prow((ax, 8.9), (8.9 - 1.03 * (ax - tb), 8.9 - 1.03 * (w - ax)), (tb, w), [(tb, tm, dm, recess), (tm, w, 0, front)], 11.3, roof, "#5a4640", low=3.0, over=.7, out=1.0, back=.4, verge=choc)
        q += [slab(tb + .02, tm, .0, dm, 4.05, 4.25, "#b5aca0"), slab(tb, tb + .3, .0, .3, 0, 4.05, "#b5b0a5"), slab(tb, tm + .02, -1.6, dm, 0, .45, "#b0aca2"), *(slab(tb, tm - .2, -1.6 - .32 * (3 - k), -1.6 - .32 * (2 - k), 0, .15 * k, "#a5a197") for k in (1, 2))]
        q += [slab(ax - 2.5, ax + 2.5, -.95, -.8, 6.3, 6.5, "#3f2f2a"), slab(ax - .07, ax + .07, -.95, -.82, 6.5, 8.85, "#3f2f2a")] + tiled(.9, tb - 1.0, 2.6, 4.85, 5.3, 7.7, 2, "#5f7f88") + [slab(tb - 2.1, tb - 1.6, 4.9, 5.5, 7.3, 9.0, HONEY, pattern="brick"), slab(tb - 2.2, tb - 1.5, 4.8, 5.6, 9.0, 9.1, "#8a7a5a")]
        return q
    b = halfpair(13.2, 9.75, 9.5, violet, HONEY, hollow, hollow, 6.0) + courses(((9.5, 0), (13.2, 0)), 3.7, .6, 6.2) + courses(side(13.2, 11.3), 11.3, .6, 4.9)
    b += windows([(11.4, 1.4, 5.0, 6.5, 1), (11.5, 1.8, 1.75, 3.4, 2)], choc) + windows([(7.6, 1.1, 5.3, 6.1, 1), (8.95, .6, 2.2, 3.3, 1)], choc, 1.4) + [slab(6.9, 8.0, 1.33, 1.4, .47, 2.8, "#4a2c1e"), *(slab(7.15, 7.75, 1.31, 1.33, .9 + .5 * k, .95 + .5 * k, "#c5a05a") for k in range(4)), slab(9.5, 13.2, -.02, 0, 0, .6, "#c5c3bc"), slab(0, 6.0, 1.37, 1.4, 0, .7, "#c5c3bc"), slab(0, 6.0, 1.38, 1.42, .6, 3.05, hollow)]
    b += [slab(.6, 3.1, 1.33, 1.4, .05, 2.5, "#4d3328"), *(slab(.6, 3.1, 1.32, 1.33, .4 + .42 * k, .42 + .42 * k, "#5f4234") for k in range(5)), *windows([(4.6, 1.2, 1.4, 2.5, 1)], choc, 1.4), slab(0, 6.0, 1.36, 1.4, 2.55, 2.85, "#c5c3bc"), *(slab(6.1 + .75 * k, 6.5 + .75 * k, 1.38, 1.4, 4.4 + .3 * (k % 3), 4.5 + .3 * (k % 3), "#d5cfc4") for k in range(4))] + pots(10.9, 12.1, -.2, 1.6, 3, "#b8303c", "#5a7a3c") + clump(8.4, .4, .9, .9, "#4f7a34", "#d5d8c8", .45)
    b += [shrub(10.0, -5.4, 5.6, 1.9, "#a58f70", "#b5a084")]
    ry("440237343", "Niedokończona połowa bliźniaka z żółtej cegły, ul. Rysia 6A", "the right half of a pair, in July 2012 still being built: the front under the gable already faced in smooth yellow brick, the recess with the balcony and the garage part still in bare orange hollow blocks; violet-brown tiles, brown windows, a heap of earth in front. Its later look is not known.",
       [22.9909410, 53.8322230], 13.2, 11.3, colors(HONEY, violet, choc, "#c5c3bc", chimney=HONEY), 3.0, [flat([.2, 13.0, 1.5, 9.5], hollow, 3.02)], b, party=False, low=[(-1, 9.48, -1, 1.38, .05)], outer=(), facades=dict(left=dict(plain=True)), seen="the front and the edge of the right side", over=.03)
    cream = "#dccfa8"
    b = halfpair(13.6, 9.95, 9.6, olive, HONEY, cream, cream, 6.3) + courses(((9.6, 0), (13.6, 0)), 4.0, .3, 6.2) + courses(side(13.6, 11.5), 11.5, .3, 4.9)
    b += windows([(11.7, 1.6, 4.9, 6.4, 2), (11.9, 2.0, 1.7, 3.3, 3)], WHITE) + windows([(8.4, .9, 4.4, 6.3, 1), (9.2, .5, 2.2, 3.3, 1)], choc, 1.4) + [slab(7.0, 8.1, 1.33, 1.4, .47, 2.9, "#5a2f22"), *fins(6.4, 9.5, .08, 4.25, .95, "iron", "#3a2c28"), slab(.4, 3.0, 1.33, 1.4, .05, 2.4, "#4d3328"), *(slab(.4, 3.0, 1.32, 1.33, .4 + .42 * k, .42 + .42 * k, "#5f4234") for k in range(5)), *windows([(4.8, 1.2, 1.4, 2.4, 2)], WHITE, 1.4), slab(0, 6.3, 1.38, 1.4, 0, .5, "#7a3f3a")]
    b += pots(11.0, 12.8, -.2, 1.55, 3, "#b8303c", "#5a7a3c") + pots(4.3, 5.3, 1.1, 1.3, 2, "#c83c4c", "#5a7a3c") + [face(((10.2, -.02), (11.2, -.02)), [(0, .3), (1.0, .3), (1.0, .4), (0, .4)], HONEY, out=.01)]
    rail_ = "#4a332c"
    b += lane((-.6, -6.6), (5.4, -6.4), "iron", rail_, rail_, None, 1.45, 6, wide=.16) + lane((5.6, -6.4), (9.6, -6.2), "iron", rail_, rail_, (HONEY, .35), 1.45, 4, wide=.16) + lane((9.6, -6.2), (11.2, -6.1), "iron", rail_, rail_, None, 1.45, 1.6, wide=.16) + lane((11.2, -6.1), (19.6, -5.8), "iron", rail_, rail_, (HONEY, .35), 1.45, 4.2, wide=.16) + clump(8.8, -4.0, 1.5, 1.5, "#4f7a34", "#c85a4a") + clump(14.6, -3.0, 3.4, 2.4, "#8aa070", "#c5bba5") + net((-.2, -6.4), (-.2, 1.0), "#8a8a84", high=1.1)
    ry("440237608", "Połowa bliźniaka z żółtej cegły z kwiatami w oknach, ul. Rysia 6", "the left half of the pair, finished and lived in: yellow brick under the big overhanging gable of olive-brown tiles, white windows with geraniums, a balcony with wrought rails in a cream recess above a carved door, a cream garage part; brown bars on a low brick wall.",
       [22.9910830, 53.8321361], 13.6, 11.5, colors(HONEY, olive, WHITE, "#c5b48a", chimney=HONEY), 3.0, [flat([.2, 13.4, 1.6, 9.8], cream, 3.02)], b, mirror=True, party=False, low=[(-1, 9.58, -1, 1.38, .05)], outer=(), facades=dict(right=dict(plain=True)), seen="the front and the edge of the left side", over=.03)
    # the coral house opposite no. 4
    ivory, coral = "#e9e2cc", "#b5523f"
    b = saddle(0, 9.2, 0, 3.25, 6.5, 4.0, 6.95, 3.95, 3.3, ivory, coral, .5, (.45, .5)) + [sheet(-.4, 9.65, .42 * k - .45, .42 * k - .4, 3.66 + .381 * k, 3.7 + .381 * k, "#a0432f", over=0, thick=.16) for k in range(1, 9)] + windows([(2.8, .95, 2.5, 3.6, 1), (5.2, .95, 1.6, 2.9, 1)], "#7a3f28")
    b += [slab(3.6, 4.5, 2.8, 3.5, 6.4, 8.1, "#a5503a", pattern="brick"), slab(3.5, 4.6, 2.7, 3.6, 8.1, 8.2, "#7a3a2c"), slab(0, 9.2, -.02, 0, 0, .3, "#5f7a6d"), slab(-.02, .08, -.1, 0, 0, 3.8, "#3a2f2c"), slab(9.1, 9.2, -.1, 0, 0, 3.8, "#3a2f2c"), slab(-.45, 9.7, -.52, -.45, 3.45, 3.62, "#3a2f2c")]
    R = side(9.2, 6.5)
    b += window_on(R, 3.2, 1.5, 4.2, 5.8, "#7a3f28", across=3) + window_on(R, 1.8, 1.1, 2.0, 3.1, "#7a3f28", across=1) + window_on(R, 4.4, 1.0, .9, 3.0, "#7a3f28", across=1) + window_on(left(6.5), 2.2, .9, 1.6, 2.9, "#7a3f28", across=1) + window_on(left(6.5), 4.6, .9, 1.6, 2.9, "#7a3f28", across=1)
    line, long = ((-7.0, -4.6), (11.0, -4.9)), 18.0
    b += lift([on(line, 0, long, 0, .35, "#6d8a80", out=.12, near=-.12)] + [on(line, .16 * k, .16 * k + .025, .35, 1.35 + .1 * abs(((.16 * k) % 3.0) / 1.5 - 1) ** 2, "#33343a", out=.012, near=-.012) for k in range(112)] + [on(line, 3.0 * k - .06, 3.0 * k + .06, .3, 1.5, "#4a4c54", out=.06, near=-.06) for k in range(7)] + [on(line, 0, long, y, y + .05, "#33343a", out=.02, near=-.02) for y in (.55, 1.15)], -.3)
    b += [slab(-7.2, -2.2, -2.6, .6, 0, .1, "#8f9a94")] + [slab(t, t + .07, d, d + .07, 0, 1.7, "#dfe3e0") for t in (-7.2, -5.9, -4.6, -3.3, -2.27) for d in (-2.6, .53)] + [slab(-7.2, -2.2, d, d + .02, .1, 1.6, "#93aaa5") for d in (-2.57, .55)] + [slab(t, t + .02, -2.6, .6, .1, 1.65, "#93aaa5") for t in (-7.18, -2.22)] + [sheet(-7.3, -2.1, -2.7, -1.0, 1.65, 2.35, "#a5b8b5", over=0, thick=.05), sheet(-7.3, -2.1, -1.0, .7, 2.35, 1.65, "#a5b8b5", over=0, thick=.05)] + [shrub(t, -3.2, .9, .5, "#6d9a3c", "#7aa844") for t in (2.0, 3.2, 4.4, 5.6, 7.0)]
    ry("629977943", "Kremowy domek pod koralową dachówką z szklarnią, ul. Rysia", "a small cream house under coral-red tiles, its two brown windows to the street set at different heights, larger ones in the gable at the right, a brick chimney; a glasshouse and beds of vegetables behind a fence of black bars cut in waves on a sea-green base.",
       [22.9909991, 53.8324484], 9.2, 6.5, colors(ivory, coral, "#7a3f28", "#5f7a6d", chimney="#a5503a"), 3.3, [flat([.2, 9.0, .2, 6.3], ivory, 3.32)], b, party=False, outer=(), seen="the front and the right side", over=.03)
    # the barn
    tar, plank = "#4d463f", ("#57504a", "#4a433d", "#635b53")
    b = saddle(0, 12.1, 0, 3.8, 7.6, 3.35, 7.1, 3.4, 2.7, tar, "#8b8a84", .5, (.45, .45)) + [sheet(-.45, 12.55, .95 * k - .5, .95 * k - .46, 2.9 + .937 * k, 2.94 + .937 * k, "#77766f", over=0, thick=.15) for k in range(1, 5)]
    b += [slab(.24 * k, .24 * k + .21, -.03, 0, .1, 3.3, plank[(k * 5) % 3]) for k in range(50)] + [on(left(7.6), .24 * k, .24 * k + .21, .1, min(3.35 + .98 * min(.24 * k, 7.6 - .24 * k - .21), 6.9), plank[(k * 7) % 3], out=.03) for k in range(31)] + [slab(4.6, 7.8, -.06, -.03, .1, 3.0, "#3f3933", pattern="timber_upright"), slab(6.17, 6.23, -.08, -.06, .1, 3.0, "#2f2a26")]
    rusty = "#8a4a3a"
    b += lift(net((-9.0, -5.6), (-3.2, -5.2), "#8a7466", high=1.2, gap=2.0) + lane((-3.0, -5.2), (-1.8, -5.1), "iron", rusty, None, None, 1.35, 1.2) + net((-1.6, -5.1), (12.0, -4.6), "#8a7466", high=1.2, gap=2.4), -.35) + tree(-1.2, -2.4, 3.2, .7, 3.6, ("#7f9a54", "#8fa860", "#b06a58")) + tree(3.2, -2.6, 3.2, .7, 3.5, ("#7f9a54", "#8fa860", "#c5c2a0")) + tree(-5.4, -1.6, 3.4, .7, 3.7, ("#7f9a54", "#8fa860", "#c5b0a8")) + clump(9.4, -2.4, 3.2, 3.0, "#5f7f3a", "#6d8c44")
    ry("629977942", "Drewniana stodoła w sadzie, ul. Rysia", "an old barn of dark upright boards gone grey, under corrugated asbestos sheets, end-on to an orchard of apple trees behind rusty mesh with a little wrought gate. The gates in its long side are a guess.",
       [22.9914695, 53.8321744], 12.1, 7.6, colors(tar, "#8b8a84", "#4a433d", "#6d6860", chimney="#8a5a4a"), 2.7, [flat([.1, 12.0, .1, 7.5], tar, 2.72)], b, party=False, outer=(), walls="timber_upright", seen="the left gable and part of the long side", over=.03)


DATES.update({
    "198905423": (1988, 2002, "house under a very steep roof with a clad bay"),
    "198905428": (1995, 2008, "outbuilding of white blocks"),
    "439609865": (2007, 2013, "half of a pair of bare blocks under a wine-red roof"),
    "439610090": (2007, 2013, "half of a pair of bare blocks under a wine-red roof"),
    "439609809": (1985, 2000, "low house with two hipped bays"),
    "439609971": (1985, 2000, "garage wing of the same house"),
    "439610003": (1995, 2008, "half of a pair with a balcony along the front"),
    "439609918": (1995, 2008, "half of a pair with a balcony along the front"),
    "440236923": (1975, 1992, "low house of white brick with a wide dormer"),
    "439609889": (2009, 2014, "house of white blocks, unfinished in 2012"),
    "439610441": (1995, 2008, "house under one gable with balconies along its whole front"),
    "439610363": (2005, 2011, "half of a pair with gabled dormers"),
    "439609709": (2005, 2011, "back part of the same half"),
    "439610353": (2005, 2011, "half of a pair with gabled dormers"),
    "439610479": (2005, 2011, "back part of the same half"),
})


def jagodowa_east(street):
    """Jagodowa from Aleja Jana Pawla II to its bend: the only pictures are of July 2012, so what was unfinished then stands here unfinished."""
    ja = street("ulica Jagodowa", "2012-07")
    # Aleja Jana Pawla II 7 and its outbuilding, seen from Czeresniowa
    ce = street("ulica Czereśniowa", "2012-07")
    rust, coal, dove, ochre = "#b07a50", "#3d4040", "#a5a39c", "#c39a55"
    b = [body([(0, 5.2), (10.8, 5.2), (10.8, 8.2), (5.4, 11.0), (0, 8.3)], 2.3, 9.0, rust), pitch(-.5, 7.95, 5.4, 11.0, 2.3, 9.4, coal), pitch(5.4, 11.0, 11.3, 7.9, 2.3, 9.4, coal), wedge(0, 2.5, 0, 2.3, 5.2, 9.0, 11.7, rust), wedge(2.5, 9.5, 0, 2.3, 4.7, 8.0, 11.7, ochre)]
    b += [sheet(-.7, 2.6, -.9, 2.35, 8.25, 11.85, coal, over=0, thick=.14), sheet(2.6, 9.9, -1.75, 2.35, 5.35, 11.85, coal, over=0, thick=.14), sheet(-.7, 9.9, 2.35, 4.2, 11.85, 9.6, coal, over=0, thick=.14)] + [sheet(round(2.6 + .3 * k, 3), round(2.63 + .3 * k, 3), -1.75, 2.35, 5.46, 11.96, "#33383a", over=0, thick=.06) for k in range(1, 25)]
    b += [slab(1.4, 3.9, -1.35, 0, 1.3, 5.7, dove), *(slab(1.4, 3.9, -1.365, -1.35, 1.5 + .2 * k, 1.52 + .2 * k, "#8f8d86") for k in range(21)), *windows([(2.7, 1.2, 3.1, 4.5, 2)], "#5a3a2c", -1.36), slab(2.5, 9.5, -.02, 0, 1.2, 5.3, ochre), *windows([(5.9, 1.4, 3.0, 4.5, 2)], "#4a3a34", -.02), slab(8.4, 9.2, -.06, -.02, 1.35, 3.6, "#5a2f28")]
    b += [slab(3.9, 9.9, -1.5, 0, 1.1, 1.3, "#8a8076"), slab(6.8, 6.95, -1.6, -1.45, 0, 5.6, "#3a4a44"), *fins(7.2, 9.8, -1.45, 1.3, .95, "pales", "#7a2f2c"), slab(9.6, 9.75, -1.55, -1.4, 0, 5.5, "#5a2f28")] + [slab(5.8, 6.6, 4.4, 5.1, 10.2, 11.9, "#8a4a3c", pattern="brick")]
    b += [sheet(-4.6, 1.3, .4, 3.4, 4.0, 4.6, "#c9cdca", over=0, thick=.05), *(slab(t, t + .1, .4, .5, 0, 4.0, "#6d3a30") for t in (-4.5, -1.6, 1.2)), *(slab(-2.6 + .36 * k, -2.24 + .36 * k, 1.0, 2.4, .27 * k, .27 * k + .1, "#8a5a44") for k in range(8))]
    red, white = "#7a3430", "#d8d4c8"
    b += [q for a, z in ((-12.0, -6.6), (-6.1, -1.2), (-.7, 3.4), (3.9, 7.9), (8.4, 12.4), (12.9, 16.6)) for q in lane((a, -6.4), (z, -6.4), "pales", red, None, None, 1.35, 5.6)] + [q for t in (-6.35, -.95, 3.65, 8.15, 12.65, 16.9) for q in (slab(t - .22, t + .22, -6.6, -6.2, 0, 1.5, white, pattern="brick"), slab(t - .3, t + .3, -6.68, -6.12, 1.5, 1.6, "#a5a49f"))]
    b += [q for k in range(9) for q in cypress(-9.4 + 1.55 * k, -5.0, 1.9, 2.5 + .22 * (k % 3), ("#6d8f34", "#7a9c3e", "#5f802c"))] + tree(11.0, -2.0, 3.6, .8, 4.2, ("#5f8038", "#6d9040", "#527230")) + tree(7.4, -3.4, 3.0, .5, 3.4, ("#7a9058", "#6d8450", "#8a9f64")) + [shrub(9.8, -4.0, 2.2, 1.6, "#6d8a4c", "#7f9a5c")]
    ce("198905423", "Dom pod stromym grafitowym dachem z wykuszem w sidingu, al. Jana Pawła II 7", "a house seen from the back lane: its graphite ribbed roof comes down almost upright over the garden side and shelters an ochre recess and a bay clad in grey siding, the end by the avenue taller in rusty orange; a clear canopy over an outer stair, a hedge of golden thujas, red-brown pales between white brick piers.",
       [22.9609681, 53.8512659], 10.8, 9.0, colors(rust, coal, "#4a3a34", "#8a7f72", chimney="#8a4a3c"), 5.2, [flat([.2, 9.3, .2, 8.8], coal, 5.22)], b, party=False, low=[(9.52, 12, -1, 3.98, .05)], outer=(), seen="the garden front", over=.03)
    pale, red = "#cfccc4", "#a5403a"
    b = [wedge(0, 6.3, 2.3, 13.9, 3.2, 3.9, 4.5, pale, axis="t"), sheet(-.1, 6.5, 2.1, 14.1, 3.95, 4.55, "#7a7872", axis="t", over=0)] + [slab(0, 6.3, 2.285, 2.3, .3 + .25 * k, .32 + .25 * k, "#aaa79d") for k in range(16)] + [slab(.28 + .5 * j + .25 * (k % 2), .3 + .5 * j + .25 * (k % 2), 2.285, 2.3, .3 + .25 * k, .55 + .25 * k, "#aaa79d") for k in range(14) for j in range(12)]
    b += [slab(4.6, 5.4, 2.24, 2.29, 2.5, 3.9, "#d5a83c"), slab(4.7, 5.3, 2.22, 2.24, 2.6, 3.8, "#8a9599"), slab(6.35, 9.4, 3.2, 8.0, 0, 2.9, red, pattern="timber_upright"), sheet(6.3, 9.6, 3.0, 8.2, 3.2, 2.8, "#a5a39c", axis="t", over=0), slab(6.6, 7.3, 3.15, 3.2, 1.9, 2.5, "#dfe3e3")]
    ce("198905428", "Budynek gospodarczy z białych bloczków, al. Jana Pawła II 7", "an outbuilding of bare white blocks under a lean roof, one upright window in a yellow frame; a red-painted shed of boards leans against it.",
       [22.9608195, 53.8513346], 6.3, 13.9, colors(pale, "#7a7872", "#d5a83c", "#b5b2a8", chimney="#8a8a86"), 3.2, [flat([.1, 6.2, 2.5, 13.8], pale, 3.22)], b, party=False, low=[(-1, 8, -1, 2.28, .05)], outer=(), seen="the garden end", over=.03)
    # the pair of blocks, nos. 6 and 8: a gable at each outer end, two garages between them under one roof
    block, joint, wine, teak = "#b9b7b0", "#97958d", "#6d2c36", "#7a4a2c"
    def masonry(t0, t1, d, y0, top):                                          # courses and upright joints of blocks on a front under a slope
        out_ = []
        for k in range(36):
            y = y0 + .25 * k
            a, z = top(y + .12)
            a, z = max(a, t0), min(z, t1)
            if z - a > .6:
                out_.append(slab(a + .03, z - .03, d - .013, d, y, y + .022, joint))
                out_ += [slab(x, x + .022, d - .013, d, y, y + .25, joint) for j in range(int((t1 - t0) / .55) + 1) for x in [t0 + .25 * (k % 2) + .55 * j] if a + .15 < x < z - .15]
        return out_
    def half():                                                       # t from the party wall
        ax, e0, e1 = 6.75, 2.35, 11.2
        slope = lambda y: (e0, e1) if y < 4.5 else (ax - (8.85 - y) / .98, ax + (8.85 - y) / .98)  # noqa: E731
        q = prow((ax, 9.0), (9.0 - .98 * (ax - e0), 9.0 - .98 * (e1 - ax)), (e0, e1), [(e0, e1, 0, block)], 12.0, wine, "#5a4238", low=2.9, over=.75, out=1.0, back=.4) + masonry(e0, e1, 0, .5, slope)
        q += saddle(0, e0 + .6, -1.2, 4.0, 9.8, 4.3, 7.0, 3.4, 2.9, block, wine, .75, (0, 0)) + [sheet(e0, 8.8, -1.95, .1, 3.88, 4.95, wine, over=0, thick=.13)] + [sheet(round(.3 * k, 3), round(.03 + .3 * k, 3), -1.95, .0, 3.98, 5.02, "#5a2430", over=0, thick=.08) for k in range(1, 29)]
        q += gablet(1.35, 2.95, -.4, 3.4, 4.7, 6.15, 7.35, block, wine, over=.3, out=.4) + windows([(2.15, 1.05, 4.95, 6.0, 1)], teak, -.4)
        q += [slab(0, e0 + .1, -1.2, .0, 0, 3.6, block), slab(.25, 2.3, -1.26, -1.2, .05, 2.45, "#4a332f"), *(slab(.25 + .17 * k, .27 + .17 * k, -1.275, -1.26, .05, 2.45, "#3f2a27") for k in range(12)), slab(0, e0 + .1, -1.225, -1.2, 2.65, 3.0, "#a5a29a"), slab(2.42, 2.5, -1.3, -1.2, 0, 3.7, "#5a3a34")] + masonry(0, 2.4, -1.2, .3, lambda y: (0, 2.4) if y < 3.4 else (9, 0))
        q += windows([(3.35, .7, 2.6, 3.5, 1), (7.6, 1.35, 2.35, 3.6, 3), (4.75, .95, 5.3, 6.3, 1), (7.75, 1.4, 5.1, 6.4, 2)], teak, -.013) + windows([(6.6, .45, 7.55, 8.0, 1)], WHITE, -.013) + [slab(4.6, 5.4, -.07, -.013, 1.35, 3.5, "#5f3a28")]
        q += [slab(2.6, 7.4, -1.75, 0, 1.05, 1.3, "#a5a29a"), *(slab(6.0, 7.3, -1.75 - .32 * (k + 1), -1.75 - .32 * k, 0, 1.1 - .21 * k, "#aeaba3") for k in range(5))] + [q_ for t in (5.5, 7.35) for q_ in (slab(t, t + .32, -1.75, -1.43, 1.3, 2.4, "#6d5a5a", pattern="brick"), slab(t + .08, t + .24, -1.67, -1.51, 2.4, 4.0, "#5a3a2c"))]
        q += [slab(3.0, 3.5, 4.6, 5.2, 7.2, 8.9, "#5f2f30", pattern="brick"), slab(7.8, 8.6, 4.6, 5.2, 7.6, 9.6, "#5f2f30", pattern="brick")]
        return q
    b = half() + [on(side(11.3, 12), .02, 11.98, .4 + .25 * k, .422 + .25 * k, joint, out=.02) for k in range(16)] + [shrub(6.0, -5.6, 2.6, .6, "#6d9a40", "#7aa848")]
    ja("439609865", "Połowa bliźniaka z szarych bloczków pod bordową blachą, ul. Jagodowa 6", "the right half of a pair still without its render: pale grey blocks with every joint showing, a gable to the street, a wine-red roof drawn out over the entrance on brick pillars, a dormer over the brown garage gate that shares the middle of the pair with its twin; brown windows.",
       [22.9599201, 53.8509109], 11.3, 12.0, colors(block, wine, teak, "#a5a29a", chimney="#5f2f30"), 2.9, [flat([.2, 11.1, .2, 9.6], block, 2.92)], b, party=False, low=[(-1, 1.0, 9.82, 13, .05)], outer=(), facades=dict(left=dict(plain=True)), seen="the front", over=.03)
    b = half() + [slab(8.9, 11.2, .01, 12.0, 0, 2.95, block)] + hedge(13.4, 14.6, -3.0, 9.0, 0, 1.9, ("#4a7a34", "#56883c", "#406d2c"))
    ja("439610090", "Połowa bliźniaka z szarych bloczków z hałdą ziemi, ul. Jagodowa 8", "the left half of the pair, the same in a mirror: grey blocks, a gable, the wine-red canopy over the steps, a small window high in the gable; a long thuja hedge along its side.",
       [22.9597941, 53.8509643], 9.1, 12.0, colors(block, wine, teak, "#a5a29a", chimney="#5f2f30"), 2.9, [flat([.2, 8.9, .2, 9.6], block, 2.92)], b, mirror=True, party=False, low=[(-1, 1.0, 9.82, 13, .05)], outer=(), facades=dict(right=dict(plain=True)), seen="the front", over=.03)
    # 10 and its garage
    sky, brown, snow = "#a9cede", "#4d3c3c", "#eef0ef"
    lines = lambda line, a, z, y0, y1: [on(line, a, z, y0 + .17 * k, y0 + .17 * k + .02, "#8fb5c6", out=.012) for k in range(int((y1 - y0) / .17))]  # noqa: E731
    b = saddle(0, 17.4, 3.0, 8.0, 12.7, 4.35, 7.45, 4.45, 3.6, sky, brown, .5, (.45, .45)) + hipblocks(1.4, 6.2, .5, 12.0, 4.2, 6.6, brown, .55) + hipblocks(12.0, 16.9, .0, 12.0, 4.2, 6.9, brown, .6) + [slab(1.6, 6.0, 1.6, 6.0, 3.5, 4.4, sky), slab(12.4, 16.6, 1.2, 6.0, 3.5, 4.4, sky)]
    for t, d, y in ((3.8, 1.2, 5.55), (14.5, 1.0, 5.6), (9.0, 4.0, 5.2)):
        b += [slab(t - .75, t + .75, d, d + 2.2, y - .6, y + .85, sky), *pointed(t - 1.05, t + 1.05, d - .35, d + 2.2, y + .8, y + 1.35, brown)] + windows([(t, 1.05, y, y + .75, 2)], snow, d)
    b += windows([(3.8, 1.9, 2.0, 3.6, 2)], snow, .5) + windows([(14.5, 2.0, 1.95, 3.6, 2)], snow) + window_on(((12.4, 1.0), (13.2, 0)), .64, .55, 2.0, 3.6, snow, across=1) + window_on(((15.8, 0), (16.6, 1.0)), .64, .55, 2.0, 3.6, snow, across=1) + window_on(((1.4, 1.4), (2.5, .5)), .7, .5, 2.0, 3.6, snow, across=1)
    b += lines(((2.5, .5), (5.1, .6)), 0, 2.6, .9, 3.6) + lines(((13.2, 0), (15.8, 0)), 0, 2.6, .9, 3.6) + lines(((12.4, 1.0), (13.2, 0)), 0, 1.28, .9, 3.6) + lines(((15.8, 0), (16.6, 1.0)), 0, 1.28, .9, 3.6) + lines(((1.4, 1.4), (2.5, .5)), 0, 1.4, .9, 3.6) + lines(((5.1, .6), (6.1, 1.4)), 0, 1.27, .9, 3.6)
    b += [slab(6.2, 11.7, 2.94, 3.0, 1.0, 4.3, "#3f3230"), *windows([(7.7, .9, 2.0, 3.6, 2)], snow, 2.94), slab(9.7, 10.6, 2.88, 2.94, 1.05, 3.4, "#5a2f26"), slab(8.8, 9.05, .9, 1.15, .9, 4.1, "#8a3f2c"), slab(6.2, 11.8, .8, 3.0, 0, .95, "#5a3a34"), slab(6.2, 11.6, .5, 3.0, 4.05, 4.3, brown), sheet(6.0, 11.9, .3, 3.2, 4.2, 5.0, brown, over=0)] + steps(9.4, 10.8, -1.4, .8, .95, 5, "#6d4a44") + [slab(6.5, 7.1, 7.4, 8.0, 7.1, 8.5, "#a5804c", pattern="brick")]
    b += [face(((6.1, .75), (6.9, .75)), [(u, 1.0), (u + .06, 1.0), (.76 - u, 3.2), (.7 - u, 3.2)], "#2f2826", out=.03) for u in (0, .35, .7)]
    red, cap = "#8a4a3c", "#b5563e"
    b += [q for a, z in ((-2.6, 2.4), (2.9, 7.6), (11.8, 15.3), (15.9, 19.4)) for q in (slab(a, z, -7.0, -6.7, 0, .52, red, pattern="brick"), slab(a, z, -7.08, -6.62, .52, .66, cap))] + [q for t in (2.65, 8.3, 11.4, 15.6, 19.8) for q in (slab(t - .4, t + .4, -7.15, -6.5, 0, .85, red, pattern="brick"), slab(t - .48, t + .48, -7.2, -6.45, .85, 1.02, cap))]
    b += spruce(2.2, -2.6, 2.8, 5.0, "#6d8a86") + [q for t, d in ((6.9, -3.6), (8.3, -1.6), (10.8, -3.8), (11.7, -1.4)) for q in cypress(t, d, 1.2, 2.5, ("#4a6d30", "#567a38", "#405f2a"))] + hedge(12.4, 17.6, -2.6, 1.0, 0, .85, ("#4a6a34", "#56783c", "#406030")) + hedge(-1.6, 1.0, -2.0, .9, 0, .7, ("#4a6a34", "#56783c", "#406030")) + clump(14.6, -5.4, 2.8, .55, "#c5c04c", "#b0b040") + clump(.6, -5.4, 2.6, 1.0, "#7a8a3c", "#8a7a40") + [slab(8.9, 10.6, -6.6, -1.4, 0, .06, "#b5a8a0")]
    b += [slab(17.5, 19.6, .4, 2.6, 2.1, 2.2, "#3f3230"), *posts((17.6, 19.4), .5, 2.1, "#5a3a34", .1), *(on(((17.55, .45), (19.55, .45)), .25 * k, .25 * k + .05, .1, 1.0, "#5a3a34") for k in range(9))]
    ja("439609809", "Błękitny dom z dwoma ryzalitami i trzema lukarnami, ul. Jagodowa 10", "a low house clad in sky-blue boards under a brown sheet roof: two bays with cut corners, each under its own hipped roof with a tiny hipped dormer, between them a deep dark porch and a third dormer; white windows, trained thujas along a path, clipped hedges, a low wall of red brick with broad caps.",
       [22.9592729, 53.8511714], 17.4, 12.7, colors(sky, brown, snow, "#5a3a34", chimney="#a5804c"), 3.6, [flat([.2, 17.2, 3.2, 12.5], sky, 3.62)], b, party=False, low=[], outer=(), seen="the front", over=.03)
    b = [wedge(0, 3.6, 0, 9.1, 2.2, 4.2, 2.6, sky, axis="t"), sheet(-.1, 3.9, -.4, 9.5, 4.3, 2.55, brown, axis="t", over=0), slab(.5, 3.1, -.05, 0, .05, 2.2, "#5a3a34")] + dish(3.2, .5, 3.3, .45) + [slab(.5, 3.1, -.06, -.05, .3 + .4 * k, .32 + .4 * k, "#4a2e2a") for k in range(5)]
    ja("439609971", "Garaż przy błękitnym domu, ul. Jagodowa 10", "the garage wing of the sky-blue house under a brown lean roof that falls away from it.",
       [22.9594345, 53.8511425], 3.6, 9.1, colors(sky, brown, snow, "#5a3a34"), 2.2, [flat([.1, 3.5, .1, 9.0], sky, 2.22)], b, party=False, outer=(), seen="the front", over=.03)
    # 13: green and orange
    grass, tan, soot, mar = "#7ba56a", "#c98650", "#4a3b38", "#6d2f30"
    b = saddle(0, 5.9, 0, 6.0, 11.7, 5.85, 9.45, 7.75, 5.3, grass, soot, .75, (.55, 0)) + [sheet(-.55, 5.9, .4 * k - .7, .4 * k - .66, 5.45 + .24 * k, 5.48 + .24 * k, "#3c2f2d", over=0, thick=.16) for k in range(1, 16)] + tiled(4.1, 4.1, 2.8, 7.53, 6.0, 9.45, 1)
    b += windows([(1.45, .75, 3.7, 4.95, 1), (4.45, 1.45, 3.7, 4.95, 2)], WHITE) + [slab(2.35, 3.25, -.06, 0, 2.85, 4.85, "#4a2c26"), slab(2.6, 3.0, -.08, -.06, 3.4, 4.4, "#6d4438"), slab(0, 5.9, -1.35, 0, 2.55, 2.75, "#8a8a80"), *fins(.0, 5.9, -1.3, 2.75, .9, "iron", "#e5e8e4"), *posts((.05, 2.0, 3.9, 5.75), -1.3, 5.3, "#d5dad5", .05, 2.75), slab(0, 5.9, -1.32, -1.28, 4.95, 5.0, "#d5dad5")]
    b += [q for t in (1.7, 3.3, 4.95) for q in clump(t, -1.55, 1.05, .8, "#d8559a", "#c03f84", 2.75)] + [slab(0, 5.9, -.03, 0, 0, 2.55, "#8a4a3c", pattern="brick"), slab(3.2, 5.4, -.07, -.03, .05, 2.1, "#3a2c2c"), slab(1.4, 2.1, -.07, -.03, 1.3, 1.8, "#4d575c")]
    b += [sheet(-1.1, 5.8, -6.0, -1.35, 2.35, 2.75, mar, over=.05), slab(-1.1, 5.8, -6.05, -5.95, 2.15, 2.4, mar), slab(-1.15, 5.85, -6.02, -1.3, 2.3, 2.36, "#8a4a44"), *(slab(t, t + .1, d, d + .1, 0, 2.35, "#5a2c2c") for t in (-1.05, 5.65) for d in (-5.9, -3.6, -1.5)), *(on(((-1.05, -5.9), (-1.05, -1.4)), .0, 4.5, .2 + .5 * k, .24 + .5 * k, "#6d5a54") for k in range(5)), on(((5.72, -5.9), (5.72, -1.4)), 0, 4.5, 0, 2.3, "#7a3a38", out=.02)]
    b += [slab(-1.5, -.1, -.4 + .42 * k, .02 + .42 * k, .27 * k, .27 * k + .12, "#8a8a84") for k in range(10)] + [sheet(-1.9, -.1, .2, 4.4, 3.6, 5.2, "#cfd5cf", over=0, thick=.05), *(slab(-1.8, -1.72, d, d + .08, 0, 3.6 + .38 * d, "#d5dad5") for d in (.3, 2.2, 4.2))] + net((-3.4, -5.9), (-1.4, -5.85), "#7a3a34", high=1.2)
    ja("439610003", "Zielona połowa bliźniaka nad blaszaną wiatą, ul. Jagodowa 13", "the left half of a low pair, green, with a balcony whose white rails go up to the eave as a frame for creepers and carry baskets of pink pelargoniums; before the garage a carport under maroon sheet, at the left a stair under a clear canopy.",
       [22.9590433, 53.8510426], 5.9, 11.7, colors(grass, soot, WHITE, "#8a4a3c", chimney="#a5988a"), 5.3, [flat([.2, 5.7, .2, 11.5], grass, 5.32)], b, party=False, chimneys=[(5.5, 5.4, 10.6)], outer=(), seen="the front and the edge of the left side", over=.03)
    b = saddle(0, 5.8, 0, 6.0, 11.7, 5.85, 9.45, 7.75, 5.3, tan, soot, .75, (0, .55)) + [sheet(0, 6.35, .4 * k - .7, .4 * k - .66, 5.45 + .24 * k, 5.48 + .24 * k, "#3c2f2d", over=0, thick=.16) for k in range(1, 16)] + tiled(1.4, 3.4, 2.8, 7.53, 6.0, 9.45, 2)
    b += windows([(1.5, 1.4, 3.6, 4.85, 2), (4.65, .4, 3.7, 4.85, 1)], WHITE) + [slab(2.75, 3.75, -.06, 0, 2.75, 4.9, "#5a3228"), arch(2.95, 3.55, 3.9, 4.7, "#9ab0b5", -.05, .03), slab(5.1, 5.35, -.06, 0, 4.7, 4.95, "#c8a040"), slab(0, 5.8, -1.35, 0, 2.55, 2.75, "#8a8a80"), *fins(.0, 5.4, -1.3, 2.75, .95, "boards", "#8a2f2c"), slab(.2, 2.6, -1.38, -1.32, 2.8, 2.95, "#4a8a6d")]
    b += [slab(.0, 5.8, -.03, 0, 0, 2.55, "#7a4a40", pattern="brick"), slab(.5, 2.9, -.07, -.03, .05, 2.15, "#33302f"), *(slab(.5 + .2 * k, .52 + .2 * k, -.08, -.07, .05, 2.15, "#24211f") for k in range(12)), slab(-.05, .15, -1.35, 0, 0, 2.55, "#5a2c2c"), slab(.25, .45, -.1, -.03, 1.4, 1.9, "#d5d5d2")]
    b += [slab(5.5, 6.6, -5.0 + .4 * k, -4.6 + .4 * k, .28 * k, .28 * k + .1, "#8a7f76") for k in range(10)] + [face(((x, -5.0), (x, -1.2)), [(0, h), (3.8, 2.62 + h), (3.8, 2.72 + h), (0, .1 + h)], "#8a2f2c", out=.04) for x in (5.5, 6.62) for h in (.0, .45, .85)] + [slab(5.4, 6.7, -1.3, 0, 2.55, 2.75, "#8a8a80")]
    b += cypress(2.7, -4.2, .9, 2.4, ("#5a8a34", "#66983c", "#4f7a2c")) + spruce(3.6, -3.6, 1.3, 3.4, "#7f9a98") + cypress(4.5, -4.0, .9, 2.8, ("#5a8a34", "#66983c", "#4f7a2c")) + leaves(3.3, 3.8, 0, 5.2, -1.42, ("#7fa040", "#8fb04c", "#6d8c34"))
    b += [q for t in (-.1, 3.4, 5.4, 6.8) for q in (slab(t - .2, t + .2, -6.0, -5.6, 0, 1.4, "#e0ddd4", pattern="brick"), slab(t - .26, t + .26, -6.04, -5.54, 1.4, 1.48, "#a5a39c"))] + [q for a, z in ((.1, 3.2), (3.6, 5.2), (5.6, 6.6)) for q in lane((a, -5.8), (z, -5.8), "pales", "#8a2c2c", None, None, 1.3, 4)] + tree(9.4, -2.0, 3.4, .5, 3.0, ("#5f8038", "#6d9040", "#527230"))
    ja("439609918", "Pomarańczowa połowa bliźniaka z czerwonymi schodami, ul. Jagodowa 13", "the right half of the pair, orange: a brown door with an arched pane, a balcony of dark red boards that ends in a stair straight down to the street, a garage below; thujas and a silver spruce trained up the front, red pales between white brick piers.",
       [22.9589704, 53.8510728], 5.8, 11.7, colors(tan, soot, WHITE, "#7a4a40", chimney="#a5988a"), 5.3, [flat([.2, 5.6, .2, 11.5], tan, 5.32)], b, party=False, outer=(), seen="the front and the edge of the right side", over=.03)
    # 12
    brickw, tin, frame = "#d3d1ca", "#66747a", "#5a3a34"
    b = saddle(0, 10, 0, 5.0, 11.0, 4.75, 7.5, 3.95, 4.0, brickw, tin, .4, (.35, .35)) + seams(-.35, 10.35, -.4, 5.0, 4.53, 7.5, "#59666c", .5) + [slab(4.7, 9.9, 1.4, 4.6, 5.2, 6.75, "#a5a39a"), *(slab(4.7, 9.9, 1.385, 1.4, 5.4 + .16 * k, 5.42 + .16 * k, "#8a887f") for k in range(8)), sheet(4.3, 10.2, .95, 5.0, 6.7, 7.35, tin, over=0)]
    b += windows([(6.0, 1.5, 2.35, 3.75, 3), (8.4, 1.4, 2.35, 3.75, 3)], frame) + windows([(6.4, 1.15, 5.65, 6.45, 2), (8.8, 1.15, 5.65, 6.45, 2)], frame, 1.385) + [slab(0, 10, -.014, 0, .5 + .22 * k, .52 + .22 * k, "#aeaca4") for k in range(18)] + [slab(.3 + .45 * j + .22 * (k % 2), .32 + .45 * j + .22 * (k % 2), -.014, 0, .5 + .22 * k, .72 + .22 * k, "#aeaca4") for k in range(18) for j in range(21)]
    b += [slab(.15, .25, -.42, -.32, 0, 4.4, "#5a4038"), slab(3.0, 3.6, 4.0, 4.6, 6.8, 8.6, "#b5afa2", pattern="brick"), slab(2.9, 3.7, 3.9, 4.7, 8.6, 8.7, "#8a857a")] + [slab(0, 10, -.02, 0, 0, .3, "#a5a198")]
    L = left(11.0)
    b += [q for s, w, y, z in ((7.6, 1.2, 5.2, 6.2), (5.0, .9, 5.0, 5.8), (8.4, 1.3, 1.8, 3.0), (4.4, .9, 1.8, 2.7)) for q in window_on(L, s, w, y, z, frame)] + [slab(-1.6, -.5, -.6, .6, 0, 1.4, "#a5805a"), sheet(-1.7, -.4, -.8, .8, 1.45, 1.7, "#b5bab8", over=0)]
    pal = "#4a3230"
    b += lane((-12.0, -5.4), (-.2, -5.2), "pales", pal, None, None, 1.35, 4) + lane((.0, -5.2), (1.6, -5.2), "pales", pal, None, None, 1.45, 1.6) + lane((1.8, -5.2), (6.0, -5.1), "pales", pal, None, None, 1.4, 4.2) + lane((6.2, -5.1), (12.4, -5.0), "pales", pal, None, None, 1.4, 3.1) + clump(2.2, -2.0, 1.9, 1.5, "#6d9a40", "#7aa84a") + clump(4.0, -2.0, 2.0, 1.6, "#6d9a40", "#7aa84a") + spruce(9.6, -2.6, 4.2, 8.4, "#3f5a40") + clump(-5.0, -2.6, 5.0, 1.9, "#6d8c4c", "#8a5a40")
    ja("440236923", "Dom z białej cegły z szeroką lukarną, ul. Jagodowa 12", "a low house of white sand-lime brick with grey joints under seamed blue-grey sheet, a long dormer clad in grey siding across its right half, brown three-part windows; brown pales, currant bushes and an old spruce by the entrance.",
       [22.9589853, 53.8512852], 10.0, 11.0, colors(brickw, tin, frame, "#a5a198", chimney="#b5afa2"), 4.0, [flat([.2, 9.8, .2, 9.4], brickw, 4.02)], b, party=False, low=[(6.02, 12, 9.62, 13, .05)], outer=(), seen="the front and the left side", over=.03)
    # 15
    grey_, bottle, teakw = "#c9cac6", "#2f4d40", "#8a4f2c"
    b = saddle(.5, 7.1, 0, 5.3, 10.4, 4.75, 9.4, 4.9, 3.35, grey_, bottle, .55, (.55, .3)) + prow((3.85, 9.0), (6.05, 6.05), (.9, 6.8), [(.9, 6.8, 0, grey_)], 10.4, bottle, "#4d6a5a", low=3.35, over=.45, out=1.1, back=.4) + saddle(7.1, 10.3, .6, 5.3, 10.0, 4.0, 8.2, 4.2, 3.35, grey_, bottle, .5, (0, .5))
    b += masonry(.5, 7.1, 0, .45, lambda y: (.5, 7.1) if y < 4.6 else (.9, 6.8) if y < 6.1 else (3.85 - (8.95 - y), 3.85 + (8.95 - y))) + masonry(7.13, 10.3, .57, .45, lambda y: (7.1, 10.3) if y < 3.6 else (9, 0))
    b += windows([(1.85, 1.3, 2.05, 3.55, 2), (6.0, .7, 2.05, 3.55, 1), (2.5, .95, 5.0, 6.55, 1), (3.85, .95, 4.1, 6.55, 1), (5.2, .9, 5.0, 6.55, 1)], teakw, -.013) + [slab(3.3, 4.45, -.06, -.013, .55, 3.35, "#e5e5e2"), slab(1.9, 5.8, -.95, 0, 3.75, 3.92, "#aeaba3"), slab(1.6, 6.4, -1.0, 0, 0, .5, "#b5b2aa"), slab(7.6, 9.9, .54, .6, .05, 2.55, "#3a3836"), slab(8.6, 8.9, .52, .54, 1.0, 2.3, "#8a8f8c"), slab(7.1, 10.3, .575, .6, 2.6, 2.95, "#a5a29a"), slab(.45, .55, -.5, -.4, 0, 4.4, bottle), slab(7.0, 7.12, -.3, .5, 0, 4.3, "#5a3a30"), slab(10.2, 10.3, .1, .2, 0, 3.6, bottle)]
    b += [slab(6.2, 6.7, 4.0, 4.7, 8.2, 11.0, "#c9a04c", pattern="brick")]
    oldp = "#8a6a5e"
    b += [on(((-6.2, -5.0), (12.4, -5.0)), .23 * k, .23 * k + .14, .05, 1.2 + .1 * ((k * 5) % 3), oldp if k % 3 else "#7a4a44", out=.02, near=-.02) for k in range(80)] + [on(((-6.2, -5.0), (12.4, -5.0)), 0, 18.6, y, y + .08, oldp, out=-.02, near=-.07) for y in (.35, .95)] + tree(-2.6, -1.0, 3.6, .6, 3.4, ("#6d8c40", "#5f7f38", "#7f9c4c")) + tree(12.8, 1.0, 2.6, .6, 2.9, ("#6d8c40", "#5f7f38", "#7f9c4c"))
    ja("439609889", "Dom z białych bloczków pod butelkowozieloną dachówką, ul. Jagodowa 15", "a house of white blocks that in July 2012 was still waiting for its render: a gabled bay with three upright windows over a bare balcony slab, a lower garage wing with an open gate, bottle-green tiles, a yellow chimney; an old fence of uneven pales. Its later look is not known.",
       [22.9587916, 53.8511452], 10.3, 10.4, colors(grey_, bottle, teakw, "#a5a29a", chimney="#c9a04c"), 3.4, [flat([.7, 6.9, .2, 10.2], grey_, 3.42), flat([7.3, 10.1, .8, 9.8], grey_, 3.42)], b, party=False, low=[(-1, .48, 3.0, 7.0, .05)], outer=(), seen="the front", over=.03)
    # 14
    yolk, brickred, lat, ochre2 = "#e3b95e", "#a5432f", "#e8eae8", "#b5785a"
    b = prow((8.9, 9.05), (5.5, 5.65), (4.0, 13.6), [(4.0, 13.6, .0, yolk)], 12.6, brickred, "#dfe0db", low=4.4, over=.9, out=1.9, back=.5) + [face(((0, -1.88), (30, -1.88)), [(7.6, 8.05), (10.2, 8.05), (8.9, 9.0)], "#dfe2e0", out=.02), slab(8.8, 9.0, -1.95, -1.85, 9.1, 9.4, brickred)]
    b += [face(((0, 0), (30, 0)), [(4.0, 4.9), (4.0, 5.4), (6.4, 7.1), (7.4, 7.7), (10.4, 7.7), (11.4, 7.1), (13.6, 5.55), (13.6, 4.9)], "#e8c470", out=.02)] + windows([(8.6, 3.5, 6.35, 7.4, 3)], WHITE, -.02) + dish(5.8, .4, 6.6, .5, None, "#d5d8d8")
    def lattice(t0, t1, d, y, h):                                             # panels of slanting laths between posts
        n = round((t1 - t0) / 1.55)
        g = (t1 - t0) / n
        q = [slab(t0 + g * k - .05, t0 + g * k + .05, d - .06, d + .04, y, y + h + .05, lat) for k in range(n + 1)] + [slab(t0, t1, d - .05, d + .03, v, v + .07, lat) for v in (y + .08, y + h - .05)]
        return q + [face(((t0, d), (t1, d)), [(a, y + .15), (a + .07, y + .15), (a + .07 + .45, y + h - .05), (a + .45, y + h - .05)], lat, out=.03, near=-.01) for k in range(n) for j in range(6) for a in [g * k + .06 + (g - .6) * j / 5]]
    b += [slab(4.0, 13.4, -1.7, 0, 4.35, 4.58, "#d5d5d0")] + lattice(4.1, 13.3, -1.65, 4.58, .92) + [slab(3.4, 14.2, -2.0, 0, 1.6, 1.85, "#9a9a92"), slab(3.8, 13.9, -1.75, 0, 0, 1.6, ochre2)] + lattice(3.5, 14.1, -1.95, 1.85, .92)
    b += windows([(8.1, 1.5, 1.95, 4.1, 2)], WHITE) + [slab(7.5, 8.7, -.075, -.07, 2.7 + .6 * k, 2.73 + .6 * k, WHITE) for k in range(2)] + [body([(10.8, 1.9), (13.4, 1.9), (13.4, 4.3), (10.8, 4.3)], -.75, 0, yolk), *windows([(12.1, 1.5, 2.75, 4.0, 2)], WHITE, -.75), *window_on(((10.8, 0), (10.8, -.75)), .38, .45, 2.75, 4.0, WHITE, across=1), *window_on(((13.4, -.75), (13.4, 0)), .38, .45, 2.75, 4.0, WHITE, across=1)] + pots(11.4, 12.8, -.95, 2.4, 4, "#c83c4c", "#6d9a40") + [slab(4.4, 4.9, -.03, 0, 3.4, 3.65, "#4a4a48")]
    R = side(13.6, 12.6)
    b += [q for s in (3.0, 7.0, 10.4) for q in window_on(R, s, 1.3, 2.5, 3.9, WHITE)] + [on(R, 0, 12.6, 0, 1.6, ochre2, out=.02)] + [wedge(0, 4.3, 11.4, 16.8, 2.0, 4.0, 2.7, yolk), sheet(0, 4.3, 11.4, 16.8, 4.1, 2.75, brickred, over=.3), slab(.5, 3.4, 11.22, 11.4, .05, 2.2, "#7a4a3a")]
    b += [slab(-6.0 + .19 * k, -5.85 + .19 * k, -6.9, -6.86, .15, 1.35 + .12 * abs(((.19 * k) % 2.6) / 1.3 - 1) ** 2, "#7a3f34") for k in range(126)] + [slab(-6.0, 18.0, -6.86, -6.8, y, y + .08, "#6d362c") for y in (.4, 1.05)] + [slab(-6.0, 18.0, -6.95, -6.75, 0, .15, "#b5b2a8")] + clump(6.0, -3.8, 2.6, 2.4, "#6d8c50", "#5f7f44") + clump(12.8, -2.8, .9, .5, "#8aa040") + [slab(.6, 1.2, -6.98, -6.9, .5, 1.4, "#33302f")]
    ja("439610441", "Żółty dom z dwoma balkonami z ukośnych listew, ul. Jagodowa 14", "an egg-yellow house whose broad gable leans far out over two balconies as wide as the front, one above the other, both railed with white panels of slanting laths; a square bay with geraniums, white soffits, a brick-red roof edge, a low garage wing behind; brown pales cut in waves.",
       [22.9586666, 53.8514244], 13.6, 16.9, colors(yolk, brickred, WHITE, ochre2, chimney="#a5503a"), 4.4, [flat([4.2, 13.4, .2, 12.4], yolk, 4.42)], b, party=False, low=[(-1, 3.98, -1, 11.3, .05), (-1, 4.3, 11.3, 18, 2.0)], chimneys=[(7.4, 7.4, 10.1)], outer=(), seen="the front", over=.03)
    # 17 and 19: one pair, its front stands five metres behind the line of the map, its back part is mapped by itself
    cinder, vanil, tilered, chest = "#8f8f8a", "#dccf98", "#a8452f", "#6d3f2c"
    def dormered(wall, door, extra, reveal, wz=11.0, wd=7.4, g=7.6):                                  # t from the party wall, d from the line of the map
        q = saddle(0, 7.1, 4.9, 11.0, 16.4, 3.75, 8.15, 4.1, 2.55, wall, tilered, .55, (0, .3)) + saddle(7.1, wz, wd, 11.0, 16.4, 3.6, 6.0, 2.9, 2.55, wall, tilered, .5, (0, .4))
        q += gablet(.9, 3.5, 5.2, 9.0, 3.9, 6.05, 7.4, reveal, tilered, over=.45, out=.75) + windows([(2.2, 1.7, 4.55, 5.75, 3)], chest, 5.2) + windows([(2.05, 1.75, 1.6, 2.95, 3), (4.35, .75, 2.3, 2.95, 1)], chest, 4.9) + tiled(5.4, 5.4, 7.0, 5.27, 11.0, 8.15, 1)
        q += [slab(.6, 1.1, 10.4, 11.0, 7.9, 9.2, "#8a3f30", pattern="brick"), slab(5.3, 5.9, 10.6, 11.2, 7.9, 9.0, "#8a3f30", pattern="brick"), slab(-.0, .1, 4.3, 4.4, 3.4, 3.5, tilered)]
        q += [slab(5.2, 7.1, 4.84, 4.9, 0, 3.5, "#3f3b38"), slab(5.7, 6.5, 4.8, 4.84, .1, 2.4, door), slab(g, g + 2.8, wd - .06, wd, .05, 2.35, door), *(slab(g, g + 2.8, wd - .07, wd - .06, .4 + .42 * k, .42 + .42 * k, "#4a2c24") for k in range(4)), slab(5.25, 5.35, 4.4, 4.5, 0, 3.4, "#5a3a30")]
        return q + extra
    fence = [q for t in (.4, 4.2, 6.8, 9.4) for q in (slab(t - .24, t + .24, -1.6, -1.12, 0, 1.6, "#a5503c", pattern="brick"), slab(t - .3, t + .3, -1.66, -1.06, 1.6, 1.68, "#8a3f30"))] + lane((.7, -1.36), (3.9, -1.36), "pales", "#4a2c2a", None, ("#a5503c", .4), 1.45, 3.2) + lane((4.5, -1.36), (6.5, -1.36), "pales", "#4a2c2a", None, ("#a5503c", .4), 1.45, 2) + lane((7.1, -1.36), (9.1, -1.36), "pales", "#4a2c2a", None, None, 1.45, 2) + lane((9.7, -1.36), (15.2, -1.36), "pales", "#4a2c2a", None, None, 1.5, 2.7) + [slab(15.3, 15.8, -1.6, -1.1, 0, 1.6, "#a5503c", pattern="brick")]
    b = dormered(cinder, "#5a3430", push(fence, .72), "#6d6a60") + tree(2.6, 2.4, 1.6, .6, 2.6, ("#6d8c44", "#7f9c50", "#5f7f3a"))
    ja("439610363", "Szara połowa bliźniaka z lukarną pod szczytem, ul. Jagodowa 17", "the left half of a pair, still in grey undercoat: a red tiled roof with a gabled dormer, brown windows, the door in a dark recess and a lower garage wing at the left; brown pales between red brick piers.",
       [22.9585639, 53.8512962], 9.7, 9.1, colors(cinder, tilered, chest, "#7a7a76", chimney="#8a3f30"), 2.6, [flat([2.7, 9.5, 5.0, 9.0], cinder, 2.62)], b, mirror=True, party=False, low=[(-1, 12, -1, 4.88, .05), (7.12, 12, 4.88, 7.38, .05)], outer=(), seen="the front", over=.03)
    iron_ = "#33302f"
    fence = [q for t in (1.4, 5.0, 8.4, 9.9) for q in (slab(t - .24, t + .24, -1.6, -1.12, 0, 1.5, "#8a5a44", pattern="brick"), slab(t - .32, t + .32, -1.68, -1.04, 1.5, 1.58, "#8a9094"))] + lane((1.7, -1.36), (4.7, -1.36), "iron", iron_, None, ("#8a5a44", .35), 1.35, 3) + lane((5.3, -1.36), (8.1, -1.36), "iron", iron_, None, ("#8a5a44", .35), 1.35, 3) + lane((8.7, -1.36), (9.6, -1.36), "iron", iron_, None, None, 1.4, 1) + lane((10.2, -1.36), (14.8, -1.36), "iron", iron_, None, None, 1.4, 4.6)
    b = dormered(vanil, "#a55a34", push(fence, .5), "#d5c78e", 13.2, 6.75, 8.9) + [slab(7.1, 13.2, 6.75, 6.9, 0, 2.6, vanil)] + [slab(6.9, 7.12, 4.4, 4.9, 0, 3.4, "#8a4f34"), slab(0, .12, 4.3, 4.42, .1, 3.5, "#5a3a30")] + cypress(13.6, 1.6, 2.0, 4.2, ("#3f6d30", "#4a7a38", "#36602a"))
    ja("439610353", "Kremowa połowa bliźniaka z lukarną pod szczytem, ul. Jagodowa 19", "the right half of the pair, finished in cream: the same dormer and roof window, an orange-brown garage door and a brown pillar at the entrance; low iron rails with flat grey caps on the brick piers.",
       [22.9584527, 53.8513398], 7.8, 9.1, colors(vanil, tilered, chest, "#c0b48a", chimney="#8a3f30"), 2.6, [flat([.2, 6.9, 5.0, 9.0], vanil, 2.62)], b, party=False, low=[(-1, 12, -1, 4.88, .05), (7.12, 12, 4.88, 6.9, .05)], outer=(), seen="the front", over=.03)
    for way, no, wall, sill, anchor, w, depth, what in (("439609709", "17", cinder, "#7a7a76", [22.9585227, 53.8512563], 12.1, 11.4, "grey"), ("439610479", "19", vanil, "#c0b48a", [22.9583542, 53.8513037], 11.9, 9.2, "cream")):
        ja(way, f"Tylna część połowy bliźniaka, ul. Jagodowa {no}", f"the back part of the {what} half of the pair, mapped by itself: plain walls under the common roof, which is drawn with the front part.",
           anchor, w, depth, colors(wall, tilered, chest, sill, chimney="#8a3f30"), 2.0, [flat([.2, w - .2, 4.4 if no == "17" else 2.3, depth - .2], wall, 2.02)], [], party=False, outer=(), seen="nothing of it", over=.03)


DATES.update({
    "198905435": (2003, 2010, "house with a double garage under a hipped roof"),
    "440236381": (1998, 2008, "house under black tiles behind a row of thujas"),
    "198905413": (2009, 2013, "hipped house with a gabled porch, unfinished in 2012"),
    "198905419": (2004, 2011, "house with an arched porch and a wide garage"),
    "439610436": (1975, 1995, "blind building of white brick"),
    "439610198": (2004, 2011, "pink house with one gable and a lower wing"),
})


def jagodowa_west(street):
    """The bend of Jagodowa and its northern end at Czeresniowa, July 2012."""
    ja, ce = street("ulica Jagodowa", "2012-07"), street("ulica Czereśniowa", "2012-07")
    # Czeresniowa 21
    fawn, coal, teak, walnut = "#cfc0ae", "#3d3836", "#7a4a34", "#9a5530"
    b = villa(.6, 13.4, 4.6, 14.6, 3.55, 7.9, coal, over=.6) + hipblocks(7.2, 15.2, 0, 12.0, 3.3, 6.35, coal, .6) + [slab(.8, 13.2, 4.8, 14.4, 2.9, 3.6, fawn), body([(5.3, 2.9), (8.5, 2.9), (8.5, 6.0), (6.9, 7.45), (5.3, 6.0)], 3.0, 8.0, fawn), pitch(4.7, 5.45, 6.9, 7.5, 2.2, 9.0, coal), pitch(6.9, 7.5, 9.1, 5.45, 2.2, 9.0, coal)]
    b += [arch(6.1, 7.7, 4.1, 5.75, WHITE, 3.0, .04), arch(6.2, 7.6, 4.2, 5.65, "#4d575c", 2.96, .03), slab(6.87, 6.93, 2.9, 2.94, 4.2, 5.6, teak), slab(6.2, 7.6, 2.88, 2.92, 4.85, 4.92, teak)] + windows([(3.6, 1.6, 1.4, 2.9, 2)], teak, 4.6) + [slab(6.4, 7.15, 2.94, 3.0, .15, 2.4, "#5a3a2c"), slab(5.3, 7.2, 1.6, 3.0, 0, .15, "#a59a90"), slab(5.3, 5.5, 1.7, 1.9, .15, 3.2, "#8a7a6d"), sheet(5.0, 7.3, 1.3, 3.0, 3.1, 3.7, coal, over=0)]
    b += [slab(t - 1.0, t + 1.0, -.03, 0, .05, 2.5, walnut) for t in (9.75, 12.6)] + [slab(t - 1.0, t + 1.0, -.04, -.03, .35 + .3 * k, .37 + .3 * k, "#7f4426") for t in (9.75, 12.6) for k in range(7)] + [slab(8.5, 8.65, -.03, 0, 0, .3, "#5f4a40"), *(slab(t, t + .35, -.02, 0, 0, .3, "#5f4a40") for t in (7.2, 11.0, 13.7, 14.7))] + tiled(9.7, 12.7, 2.0, 5.05, 3.8, 6.35, 3, "#d5dde0", .85) + [slab(7.6, 8.4, 9.0, 9.6, 7.0, 8.9, "#6d5a4c", pattern="brick")]
    ink = "#2b2a2c"
    b += [q for a, z in ((-13.0, 4.9), (6.4, 8.3), (15.6, 24.0)) for q in lane((a, -5.6), (z, -5.6), "iron", ink, None, ("#8a625a", .35), 1.3, 3.0)] + [slab(t - .16, t + .16, -5.76, -5.44, 0, 1.6, ink) for t in (-13, -10, -7, -4, -1, 2, 4.9, 6.4, 8.3, 15.6, 19.0, 24.0)] + lane((5.0, -5.6), (6.3, -5.6), "iron", ink, None, None, 1.3, 1.4) + lane((8.45, -5.6), (8.7, -1.8), "iron", ink, None, None, 1.4, 4)
    b += [q for t, d, y in ((3.2, 1.8, 1.0), (4.6, 1.2, 1.2), (5.0, -.6, 1.5), (6.4, -2.4, .8)) for q in cypress(t, d, .8, y, ("#4a6d34", "#567a3c", "#3f5f2c"))] + clump(-3.6, -3.4, 3.4, 1.7, "#8a9a5c", "#a5a468") + clump(1.0, 2.4, 1.6, .8, "#c0b04c", "#7a8a48") + tree(-8.6, 7.6, 4.0, .8, 4.4, ("#4f6a34", "#5a7a3c", "#445f2c"))
    ce("198905435", "Beżowy dom z podwójnym garażem, ul. Czereśniowa 21", "a beige house under graphite tiles: a broad garage with two warm brown doors and three roof windows in its hipped front, beside it a gable with an arched window over the entrance; a flower-lined drive and black iron cut in waves.",
       [22.9586924, 53.8520314], 17.4, 14.7, colors(fawn, coal, teak, "#5f4a40", chimney="#6d5a4c"), 2.9, [flat([.4, 13.2, 4.8, 14.4], fawn, 2.92), flat([7.3, 15.1, .2, 11.8], fawn, 2.92)], b, party=False, low=[(-1, 5.28, -1, 4.58, .05), (5.28, 7.18, -1, 2.98, .05), (15.22, 19, -1, 16, .05), (13.42, 15.22, 12.0, 16, .05)], outer=(), seen="the front", over=.03)
    # the black-roofed house behind thujas
    linen, onyx, crate = "#dcd8c8", "#33343a", "#4d3a32"
    b = saddle(1.0, 7.0, .8, 8.3, 12.0, 3.4, 8.75, 5.6, 2.9, linen, onyx, .6, (.8, 0)) + prow((8.55, 9.0), (6.0, 4.0), (5.6, 13.8), [(5.6, 13.8, 2.4, linen)], 12.1, onyx, crate, low=2.9, over=.6, out=.8, back=.4) + [sheet(2.4, 14.4, -.6, 2.5, 3.0, 4.0, onyx, over=0, thick=.14)]
    b += windows([(8.6, 1.3, 6.3, 7.5, 2), (7.5, 1.1, 4.3, 5.4, 1), (10.0, 1.15, 4.3, 5.4, 1), (9.0, 2.4, .9, 2.6, 3), (12.2, 1.2, 1.0, 2.4, 2)], crate, 2.4) + [slab(5.0, 6.0, 3.6, 4.3, 6.0, 8.5, "#a5503c", pattern="brick"), *tiled(3.4, 3.4, 4.6, 6.1, 8.3, 8.75, 1), *posts((2.6, 5.2, 8.0, 11.0, 14.1), -.4, 3.1, "#d5d0c2", .24)]
    b += [slab(-1.0, 1.4, 1.6, 4.0, 2.7, 2.9, "#b5b0a2"), *grid(((-.98, 4.0), (-.98, 1.6)), 0, 2.4, 2.9, .95, "boards", crate), *(slab(-1.0, 1.0, 1.6, 1.66, 3.1 + .24 * k, 3.24 + .24 * k, crate) for k in range(4)), slab(-1.0, -.75, 1.6, 1.85, 0, 2.7, "#d5d0c2")] + window_on(((1.0, 12), (1.0, .8)), 8.6, 1.0, 3.0, 5.0, crate, across=1)
    line = ((-9.0, .4), (10.5, -7.6))
    b += [on(line, .2 * k, .2 * k + .16, .28, 1.45 + .12 * (1 - abs(((.2 * k) % 4.0) / 2 - 1)), "#4d3236", out=.02, near=-.012) for k in range(105)] + [on(line, 0, 21.0, y, y + .08, "#432a2e", out=-.02, near=-.07) for y in (.5, 1.15)] + [on(line, 0, 21.0, 0, .28, "#c5c5c0", out=.1, near=-.1)]
    b += [q for k in range(13) for q in cypress(-6.4 + 1.18 * k, .5 - .485 * 1.18 * k, 1.05, 2.9 + .25 * (k % 3), ("#4f7f30", "#5a8c38", "#447028"))] + clump(11.6, -5.0, 4.6, 3.0, "#6d8c44", "#a5a050") + clump(-9.6, 3.6, 3.6, 3.0, "#6d3a3c", "#5f7a40") + tree(-6.4, 7.0, 4.2, .8, 6.0, ("#4a6a34", "#56783c", "#405e2c"))
    ja("440236381", "Dom pod czarną dachówką za szpalerem tui, ul. Jagodowa 23", "a pale house under black tiles in the bend of the street: the long slope comes down over a garden arcade, a tall gable with three windows rises behind it, a timber balcony hangs under the left end; a row of pointed thujas follows a fence of plum-brown pales. The ground floor behind the thujas is a guess.",
       [22.9582087, 53.8516694], 13.8, 12.7, colors(linen, onyx, crate, "#b5b0a2", chimney="#a5503c"), 2.9, [flat([.4, 13.6, 2.6, 11.9], linen, 2.92)], b, party=False, low=[(-1, 6.42, -1, .78, .05), (-1, .98, -1, 14, .05)], outer=(), seen="the roof, the gable and the left end above the thujas", over=.03)
    # 20
    cement, paprika, oak = "#9c9b95", "#a5432f", "#5f3a2c"
    b = villa(0, 14.2, 0, 12.3, 3.45, 7.45, paprika, over=.75) + [body([(5.6, 2.9), (10.2, 2.9), (10.2, 3.6), (7.9, 5.6), (5.6, 3.6)], 0, 4.0, cement), pitch(4.9, 3.1, 7.9, 5.8, -1.9, 4.6, paprika), pitch(7.9, 5.8, 10.9, 3.1, -1.9, 4.6, paprika), pitch(4.9, 2.9, 7.9, 5.6, -1.95, -1.88, "#8a4030", .3), pitch(7.9, 5.6, 10.9, 2.9, -1.95, -1.88, "#8a4030", .3)]
    b += [q for t in (5.75, 9.75) for q in (slab(t, t + .3, -1.7, -1.4, 0, 2.95, "#c5c2ba"), slab(t, t + .3, -1.7, -1.4, 3.15, 4.0, "#b56a4c", pattern="brick"))] + [slab(5.6, 10.2, -1.75, 0, 2.95, 3.15, "#a5a49e"), slab(5.6, 10.2, -1.7, 0, 0, .12, "#a5a49e")]
    b += windows([(3.0, 1.15, 1.3, 2.75, 1), (12.4, 1.15, 1.3, 2.75, 1), (6.3, .55, 1.7, 2.6, 1), (9.5, .55, 1.7, 2.6, 1)], oak) + [face(((0, 0), (30, 0)), [(7.45, 3.2), (8.35, 3.2), (8.35, 4.75), (7.9, 5.1), (7.45, 4.75)], oak, out=.05), face(((0, -.05), (30, -.05)), [(7.55, 3.3), (8.25, 3.3), (8.25, 4.7), (7.9, 4.95), (7.55, 4.7)], "#4d575c", out=.02), slab(7.4, 8.4, -.06, 0, .15, 2.6, "#6d3a28"), slab(7.6, 8.2, -.08, -.06, 1.4, 2.4, "#7f4a34"), slab(4.9, 5.4, -.08, 0, 1.4, 1.9, "#d5d5d0")]
    b += tiled(4.2, 4.2, 2.6, 5.14, 4.6, 6.4, 1, "#c5d0d5") + tiled(10.9, 10.9, 2.6, 5.14, 4.6, 6.4, 1, "#c5d0d5") + [slab(6.6, 7.0, 6.4, 6.9, 7.2, 8.0, "#5a5a58")] + [q for s in (2.6, 6.6, 10.0) for q in window_on(left(12.3), s, 1.2, 1.3, 2.75, oak)] + [slab(14.25, 14.4, .1, .22, 0, 3.4, "#4a3a34"), slab(-.2, -.05, .1, .22, 0, 3.4, "#4a3a34")]
    b += [q for t, d, w in ((-1.6, -3.4, 3.0), (3.4, -3.8, 2.0)) for q in clump(t, d, w, .4, "#a58a72", "#b0977c")]
    ja("198905413", "Szary dom z daszkiem na słupach, ul. Jagodowa 20", "a square house in bare grey cement under a hipped roof of paprika-red sheet; before the entrance a gabled canopy on two concrete posts topped with hollow bricks shelters a five-cornered window over the brown door; heaps of earth on a plot without a fence. In July 2012 it was not finished, its later look is not known.",
       [22.9582904, 53.8520605], 14.2, 12.3, colors(cement, paprika, oak, "#8a8983", chimney="#5a5a58"), 2.9, [flat([.2, 14.0, .2, 12.1], cement, 2.92)], b, party=False, outer=(), seen="the front and the left side", over=.03)
    # 29
    creamy, cherry, wood = "#e3d3a8", "#8a3236", "#8a4f30"
    b = villa(.4, 11.0, 2.0, 12.0, 3.7, 7.75, cherry, over=.6) + villa(8.4, 20.4, 1.4, 12.0, 3.15, 7.1, cherry, over=.6) + [slab(.6, 10.8, 2.2, 11.8, 2.8, 3.7, creamy)] + prow((5.5, 7.65), (4.35, 4.35), (2.6, 8.4), [(2.6, 8.4, 0, creamy)], 8.0, cherry, "#8a4a40", low=2.8, over=.7, out=.8, back=0)
    b += [arch(4.75, 6.25, 4.0, 5.55, wood, 0, .04), arch(4.87, 6.13, 4.12, 5.43, "#4d575c", -.04, .03), slab(5.46, 5.54, -.1, -.06, 4.1, 5.4, wood), slab(4.9, 6.1, -.1, -.06, 4.72, 4.79, wood)] + windows([(5.5, 1.3, 1.3, 2.65, 2)], wood) + [slab(2.6, 8.4, -.02, 0, 0, .35, "#8a5a44"), slab(13.4, 20.6, -.02, 0, 0, .3, "#8a5a44")]
    b += rubble(((8.4, 2.4), (13.4, 2.4)), 0, 5.0, .3, 2.75, "#b5aea2", ("#c5beb2", "#a8a196", "#d0cac0"), .4, .03) + [slab(10.6, 11.6, 2.3, 2.37, .35, 2.6, "#7a3f24"), slab(8.4, 13.4, .0, 2.4, 0, .3, "#a5a29a"), slab(8.8, 13.0, -.5, .0, 0, .15, "#a5a29a"), slab(12.2, 12.8, .3, .9, .3, 2.6, "#7a3f2c"), slab(8.4, 13.4, 0, .25, 2.65, 3.2, creamy), sheet(8.0, 13.8, -.6, 2.6, 2.95, 4.2, cherry, over=0)]
    b += [face(((8.4, .0), (12.3, .0)), [(0, 2.35), (3.9, 2.35), (3.9, 2.7), (0, 2.7)], creamy, out=.03)]
    b += [slab(14.6, 18.9, 1.34, 1.4, .05, 2.45, wood), *(slab(14.6, 18.9, 1.33, 1.34, .4 + .4 * k, .42 + .4 * k, "#74401f") for k in range(5)), slab(18.0, 18.6, 1.33, 1.4, 2.62, 2.85, "#a5803c"), slab(19.9, 20.05, .9, 1.1, 0, 3.0, cherry)] + tiled(10.2, 10.2, 4.0, 4.85, 6.7, 7.1, 1) + tiled(16.4, 16.4, 4.0, 4.85, 6.7, 7.1, 1)
    R = side(20.6, 12)
    b += window_on(R, 4.6, .9, 1.2, 2.5, wood, across=1) + window_on(R, 8.4, 1.2, 1.2, 2.5, wood) + [slab(9.0, 9.7, 8.0, 8.6, 7.2, 8.6, "#6d3a34", pattern="brick"), *(slab(t, t + .3, 5.0, 5.3, 5.8, 6.4, "#7a3034") for t in (8.0, 14.0, 18.2)), slab(8.1, 8.35, -.12, 0, 1.0, 1.5, "#3a3230"), slab(18.6, 19.2, .3, .9, 0, 1.1, "#33343a")]
    ja("198905419", "Kremowy dom z łukowym podcieniem, ul. Jagodowa 29", "a long cream house under cherry-red tiles: a gable with an arched window at the left, in the middle a deep porch lined with pale stone behind one round brown pillar, at the right a wide panelled garage door under a low hipped roof with a roof window; open ground without a fence.",
       [22.9580611, 53.8521606], 20.6, 12.0, colors(creamy, cherry, wood, "#8a5a44", chimney="#6d3a34"), 2.8, [flat([.6, 20.4, 2.6, 11.8], creamy, 2.82)], b, party=False, low=[(-1, 2.58, -1, 1.98, .05), (8.42, 13.4, -1, 2.38, .05), (13.4, 22, -1, 1.38, .05)], outer=(), seen="the front and the right side", over=.03)
    # 27
    rose, bark, plum = "#d6a0a0", "#5a4640", "#6d3f44"
    b = prow((3.75, 9.0), (5.15, 5.45), (0, 7.4), [(0, 7.4, 1.8, rose)], 11.9, bark, "#4d3a34", low=2.75, over=.75, out=.7, back=.4) + saddle(7.4, 11, 0, 6.0, 11.9, 3.35, 7.45, 4.1, 2.75, rose, bark, .5, (0, .45)) + [sheet(3.0, 7.4, -.5, 1.8, 3.0, 4.57, bark, over=0, thick=.14)] + [sheet(3.0, 11.45, .42 * k - .45, .42 * k - .41, 3.04 + .287 * k, 3.08 + .287 * k, "#4a3a35", over=0, thick=.15) for k in range(1, 5)]
    b += windows([(1.75, 1.35, 4.95, 6.4, 2), (1.75, 1.4, 2.2, 3.6, 2)], WHITE, 1.8) + [slab(4.35, 5.15, 1.75, 1.8, 5.35, 6.35, WHITE), slab(4.43, 5.07, 1.73, 1.75, 5.43, 6.27, "#4d575c"), slab(3.1, 6.3, 1.77, 1.8, .4, 3.0, "#8f8d88"), slab(3.45, 4.45, 1.72, 1.78, .45, 2.85, "#4d2226"), slab(3.7, 4.0, 1.7, 1.72, 1.5, 2.6, "#6d8c78"), slab(5.2, 5.7, 1.73, 1.78, 2.4, 2.95, WHITE), slab(5.26, 5.64, 1.71, 1.73, 2.46, 2.89, "#4d575c"), slab(6.3, 7.4, 0, 1.8, 0, 3.2, rose), slab(3.0, 6.3, -.2, 1.8, 0, .42, "#a5a39d"), *(slab(3.0, 6.2, -.2 - .33 * (k + 1), -.2 - .33 * k, 0, .3 - .13 * k, "#aeaca5") for k in range(2))]
    b += [slab(7.2, 9.6, -.03, 0, .1, 2.5, plum), *(slab(7.2 + .2 * k, 7.22 + .2 * k, -.04, -.03, .1, 2.5, "#5a3338") for k in range(12)), slab(6.3, 11.0, -.02, 0, 0, .55, "#7a4f48"), slab(0, 3.0, 1.78, 1.8, 0, .75, "#7a4f48"), slab(10.85, 10.95, -.1, 0, 0, 3.2, bark), slab(-.6, -.5, 1.6, 1.7, .1, 4.5, bark)] + tiled(8.4, 9.9, 2.6, 5.13, 6.0, 7.45, 2, "#9ab0ba") + [slab(6.4, 7.0, 5.6, 6.2, 8.0, 9.4, "#a5503c", pattern="brick"), slab(3.4, 4.1, 1.2, 1.9, 9.0, 9.35, bark)] + pots(5.4, 6.0, .3, .42, 1, "#a53a3c", "#a53a3c")
    R = side(11, 11.9)
    b += [q for s in (3.0, 7.4) for q in window_on(R, s, 1.2, 1.4, 2.7, WHITE)] + [on(R, 0, 11.9, 0, .55, "#7a4f48", out=.02)]
    b += [on(((-2.4, -7.2), (-2.6, 6.0)), .2 * k, .2 * k + .17, .1, 1.45, "#4a4038", out=.02) for k in range(66)] + clump(-1.0, -.8, 2.2, 1.9, "#6d2f38", "#5a2830") + clump(-.6, .6, 1.4, 1.2, "#4f6a34") + clump(1.0, -3.4, 1.4, .9, "#a5a84c", "#8a9a40") + net((14.0, -8.0), (14.6, 8.0), "#8a5a4a", high=1.3, gap=2.6) + [slab(5.0, 6.6, -7.8, -7.2, 0, 1.6, "#b5b5b0"), slab(5.5, 6.2, -7.75, -7.25, 1.6, 2.6, "#c0c0bb")]
    ja("439610198", "Różowy dom z garażem pod długim dachem, ul. Jagodowa 27", "a pink house under dark brown tiles: a steep gable at the left, the slope of the lower wing drawn on over a deep grey porch with a wine-red door, a plum-coloured garage door and two roof windows at the right; a gravel yard, a barberry by the neighbour's fence.",
       [22.9577857, 53.8519048], 11.0, 11.9, colors(rose, bark, WHITE, "#7a4f48", chimney="#a5503c"), 2.8, [flat([.2, 10.8, 2.0, 11.7], rose, 2.82)], b, party=False, low=[(-1, 7.42, -1, 1.78, .05)], outer=(), seen="the front and the edge of the right side", over=.03)
    # the blind building behind the orchard
    lime, tin = "#c9c7be", "#7a828a"
    b = [wedge(0, 17, 0, 2.8, 4.4, 6.2, 5.5, lime), wedge(1.9, 17, 2.8, 4.6, 4.4, 5.5, 5.0, lime), wedge(12.2, 17, 4.6, 5.6, 4.4, 5.0, 4.7, lime), slab(-.1, 17.1, -.12, .12, 6.15, 6.4, tin), sheet(0, 17, 0, 4.6, 6.2, 5.0, "#8a8c8c", over=.05, thick=.08)] + windows([(8.9, 1.3, 4.6, 5.7, 2)], WHITE, -.012) + [slab(.02, 16.98, -.013, 0, .3 + .22 * k, .32 + .22 * k, "#a9a69c") for k in range(26)] + [slab(.2 + .45 * j + .22 * (k % 2), .22 + .45 * j + .22 * (k % 2), -.013, 0, .3 + .22 * k, .52 + .22 * k, "#a9a69c") for k in range(26) for j in range(37)]
    b += [slab(12.6, 15.4, -2.6, -.4, 0, 2.2, "#7f93a5"), sheet(12.4, 15.6, -2.8, -.2, 2.2, 2.7, "#93a5b5", over=0)] + [q for t, d, w in ((1.6, -9.0, 4.2), (5.0, -13.0, 4.0), (9.0, -10.0, 3.6), (13.4, -14.0, 4.8), (17.0, -9.0, 4.6), (-3.0, -13.0, 5.0)) for q in tree(t, d, w, .8, 3.7, ("#6d8c44", "#7f9c50", "#8a9a4c"))] + lane((-4.0, -24.6), (24.0, -25.4), "pales", "#4a3a38", None, ("#a5a29a", .12), 1.35, 2.6)
    ja("439610436", "Ślepy budynek z białej cegły za sadem, ul. Jagodowa", "a long almost blind building of white sand-lime brick with one window high in its wall, a grey sheet edge and a blue shed against it, seen across an orchard of old apple trees behind dark pales.",
       [22.9575147, 53.8515974], 17.0, 5.6, colors(lime, "#8a8c8c", WHITE, "#a9a69c", chimney="#8a8a84"), 4.4, [flat([.2, 16.8, .2, 2.6], lime, 4.42)], b, party=False, outer=(), seen="the front, from the street 28 metres away", over=.03)


DATES.update({
    "439609997": (1985, 1998, "house of bare white blocks with a wide dormer"),
    "439610270": (1985, 1998, "half of a pair with a steep gable, bare brick in 2012"),
    "439610220": (1985, 1998, "half of a pair with a steep gable"),
    "439610544": (1985, 1998, "half of a pair with a set-back upper storey"),
    "439609773": (1985, 1998, "half of a pair with a deep porch"),
    "439609895": (1985, 1998, "half of a pair with a steep gable over its balconies"),
    "439610227": (1985, 1998, "half of a pair with a steep gable over its balconies"),
    "439610136": (1980, 1992, "half of a three-storey pair under one hipped roof"),
    "439610149": (1980, 1992, "half of a three-storey pair under one hipped roof"),
    "439610201": (1980, 1992, "half of a three-storey pair under one hipped roof"),
    "439610316": (1980, 1992, "half of a three-storey pair under one hipped roof"),
    "439610432": (1985, 1998, "house in white siding under a flat gable"),
})


def endhip(w, d0, d1, eave, ridge, color, over=.6, thick=.14):
    """Half of the hipped roof of a pair: from the party wall at 0 the ridge runs along the street, at w it ends in a hip."""
    m, half = (d0 + d1) / 2, (d1 - d0) / 2
    lo, z, da, dz = eave - (ridge - eave) / half * over, w + over, d0 - over, d1 + over
    rz = z - half - over
    loft = lambda axis, rect, e0, e1, y0, y1: dict(shape="loft", axis=axis, rect_m=[round(v, 3) for v in rect], from_m=round(min(y0, y1), 3), to_m=round(max(y0, y1) + thick, 3), ends_m=[[round(e[0], 3), round(e[1], 3), round(y, 3), round(y + thick, 3)] for e, y in ((e0, y0), (e1, y1))], color=color, top=color)  # noqa: E731
    return [loft("d", (0, z, da, m), (0, z), (0, rz), lo, ridge), loft("d", (0, z, m, dz), (0, rz), (0, z), ridge, lo), loft("t", (rz, z, da, dz), (m - .02, m + .02), (da, dz), ridge, lo)]


def czeresniowa_even(street):
    """The north-eastern side from no. 6 to Aleja Jana Pawla II: nos. 6 to 10 photographed in July 2012, the rest in August 2024."""
    old, ce = street("ulica Czereśniowa", "2012-07"), street("ulica Czereśniowa", "2024-08")
    # 6
    lime, joint, cocoa, choc = "#d8d5cb", "#b0ada2", "#80503f", "#5a3a30"
    coursed = lambda line, a, z, y0, y1, c=joint: [on(line, a, z, y0 + .25 * k, y0 + .25 * k + .02, c, out=.013) for k in range(int((y1 - y0) / .25))] + [on(line, x, x + .02, y0 + .25 * k, y0 + .25 * (k + 1), c, out=.013) for k in range(int((y1 - y0) / .25)) for j in range(int((z - a) / .5)) for x in [a + .2 + .5 * j + .25 * (k % 2)] if x < z - .1]  # noqa: E731
    b = saddle(0, 7.5, 0, 4.75, 9.5, 5.55, 10.4, 5.75, 4.9, lime, cocoa, .6, (.35, .35)) + seams(-.35, 7.85, -.6, 4.75, 4.94, 10.4, "#6d4436", .4) + coursed(((0, 0), (7.5, 0)), 0, 7.5, .2, 5.4) + coursed(left(9.5), 0, 9.5, .2, 5.6)
    b += [slab(4.6, 7.0, 1.9, 4.2, 6.6, 8.3, lime), sheet(4.0, 7.6, 1.3, 4.6, 8.3, 8.75, cocoa, over=0), *windows([(5.75, 1.6, 7.0, 8.15, 2)], WHITE, 1.9)] + windows([(2.0, 1.3, 3.45, 4.7, 2), (6.2, .85, 3.5, 4.55, 1), (3.8, .75, 1.2, 2.1, 1)], WHITE, -.013) + [slab(4.5, 5.55, -.06, -.013, 2.6, 4.6, "#eceae4"), slab(3.95, 4.15, -.05, -.013, 3.6, 4.3, "#7a4a3c"), slab(.65, 2.95, -.05, -.013, .05, 2.35, choc), *(slab(.65, 2.95, -.06, -.05, .4 + .42 * k, .42 + .42 * k, "#4a2e26") for k in range(4)), slab(5.1, 5.35, -.12, -.013, 1.6, 2.3, "#a5a9a8")]
    b += dish(1.1, .5, 4.6, .42, None, "#4a4a4c") + pots(3.4, 4.2, -.15, 1.05, 2, "#c83c4c", "#5a7a3c") + [slab(6.2, 6.9, 4.2, 4.9, 9.4, 12.2, "#d5d2c8", pattern="brick"), slab(6.1, 7.0, 4.1, 5.0, 12.2, 12.3, "#6d5a50"), slab(-.03, .08, -.1, 0, 0, 5.2, choc)]
    b += [q for s, w, y, z in ((6.3, 1.0, 6.0, 7.1), (3.6, 1.1, 6.6, 7.6), (6.4, 1.2, 3.2, 4.3)) for q in window_on(left(9.5), s, w, y, z, WHITE)] + [face(((x, -.05), (x + 1.0, -.05)), [(0, .1), (1.0, .1), (1.0, 1.3), (.5, 1.55), (0, 1.3)], "#8a4a3a", out=.05) for x in (2.95, 5.9)] + leaves(-1.4, .2, 0, 3.6, -.3, ("#7a9a3c", "#8aa848", "#6d8a34"))
    ink = "#232326"
    def waves(a, z, d, n, base=None):                                         # black iron panels whose top rises to the middle
        g = (z - a) / n
        q = [slab(a + g * k - .06, a + g * k + .06, d - .06, d + .06, 0, 1.55, ink) for k in range(n + 1)] + [slab(a, z, d - .015, d + .015, y, y + .04, ink) for y in (.45, 1.05)]
        q += [slab(x, x + .025, d - .012, d + .012, base[1] if base else .1, 1.2 + .22 * (1 - (((x - a) % g) / (g / 2) - 1) ** 2), ink) for k in range(int((z - a) / .16)) for x in [a + .16 * k]]
        return q + ([slab(a, z, d - .13, d + .13, 0, base[1], base[0])] if base else [])
    b += lift(waves(-4.2, 1.2, -4.6, 3) + waves(1.2, 8.0, -4.6, 4, ("#c5c3bb", .45)), -.4) + [q for t in (4.4, 5.6, 6.6) for q in cypress(t, -2.6, .5, .8, ("#5f8a3a", "#6d9844", "#527c30"))]
    old("439609997", "Dom z białych bloczków z białymi drzwiami donikąd, ul. Czereśniowa 6", "a small house of bare white blocks under brown ribbed sheet: on the first floor a white door still opens onto nothing, below it a brown garage gate and a window with pelargoniums, a wide dormer and a tall block chimney at the right, a black dish; low black iron in waves.",
        [22.9638443, 53.8506241], 7.5, 9.5, colors(lime, cocoa, WHITE, joint, chimney="#d5d2c8"), 4.9, [flat([.2, 7.3, .2, 9.3], lime, 4.92)], b, party=False, outer=(), seen="the front and the left side", over=.03)
    # 8 and 10
    raw, pale, slab_, white = "#bf8c70", "#d9d6cd", "#b5b0a5", "#ecebe6"
    b = spike(7.7, 4.45, 1.3, 10.1, (8.35, 5.2, 11.1, 8.2), (5.75, 12.15), raw, raw, "#d3d3cd", "#8a7458", k=1.5, low=6.9, out=2.1, foot=.3)
    b += [on(((0, 0), (4.45, 0)), .02, 4.43, .3 + .22 * k, .315 + .22 * k, "#d9c5b0", out=.012) for k in range(37)] + [on(((4.45, 1.3), (7.7, 1.3)), .02, 3.23, .3 + .22 * k, .315 + .22 * k, "#d9c5b0", out=.012) for k in range(37)] + [slab(0, 4.45, -.02, 0, 0, 2.7, pale), slab(4.45, 7.7, 1.28, 1.3, 0, 2.7, pale), on(side(7.7, 10.1), 1.3, 10.1, 0, 2.7, pale, out=.02)]
    plank = ("#8f8b84", "#a5a19a", "#7a766f")
    b += [slab(1.35, 3.3, -.04, 0, 6.0, 7.2, "#2c2826"), slab(5.0, 6.5, 1.26, 1.3, 6.1, 7.2, "#2c2826"), slab(5.0, 6.6, 1.24, 1.28, 1.2, 2.3, "#2c2826"), slab(2.8, 3.3, -.05, -.02, 1.2, 2.4, "#2c2826"), slab(4.6, 4.95, 1.26, 1.3, 2.9, 5.0, "#3a3230")]
    b += [q for a, z, lo, hi, d in ((1.35, 3.3, 3.4, 4.9, -.04), (1.35, 2.75, 1.1, 2.45, -.06), (5.05, 6.8, 3.2, 5.1, 1.26)) for k in range(int((z - a) / .19)) for q in [slab(a + .19 * k, a + .19 * k + .17, d - .02, d, lo, hi, plank[(k * 5) % 3])]]
    b += [slab(4.4, 7.8, -.3, 1.3, 2.7, 2.9, slab_), slab(4.4, 8.6, -.7, 1.3, 5.3, 5.55, slab_), slab(4.3, 4.45, -.08, .1, 0, 8.2, "#8f9294"), *posts((4.55,), -.1, 5.3, slab_, .2, 2.9), slab(1.6, 2.2, 5.0, 5.6, 11.0, 12.6, "#d9d6cd")]
    b += clump(1.6, -2.4, 3.6, 1.5, "#8a9a5c", "#7a8a4c") + clump(5.0, -3.0, 4.0, 1.3, "#8f9f64", "#7f8f54") + clump(8.4, -2.6, 2.4, 1.9, "#8a9a5c", "#9aa86c") + clump(-1.0, -3.4, 2.4, 1.0, "#7a8a4c", "#8f9f64")
    old("439610270", "Połowa bliźniaka z gołej cegły z zabitymi oknami, ul. Czereśniowa 8", "the right half of a pair that in July 2012 stood as bare hollow brick on a ground floor of white blocks, its windows empty or boarded up, no rails on the balcony slabs under the steep gable of pale sheet; the garden gone wild. Its later look is not known.",
        [22.9636247, 53.8506929], 7.7, 10.1, colors(raw, "#d3d3cd", "#2c2826", pale, chimney="#d9d6cd"), 6.9, [flat([.2, 7.5, 1.5, 9.9], raw, 6.92)], b, party=False, outer=(), seen="the front and the right side", over=.03)
    wine = "#8a4a40"
    b = spike(7.8, 4.4, 1.3, 10.1, (8.35, 5.2, 11.0, 8.2), (5.7, 12.15), white, white, wine, "#7a5a50", k=1.5, low=6.9, out=2.1, foot=.3) + seams(0, 4.4, -.35, 5.2, 8.17, 11.0, "#743c34", .4)
    b += windows([(1.95, 1.8, 6.15, 7.35, 3), (1.95, 1.75, 3.5, 4.75, 3)], WHITE) + windows([(1.95, 1.7, 1.1, 2.2, 2)], WHITE, -.03) + windows([(6.4, 1.5, 6.0, 7.2, 2), (6.4, 1.5, 3.2, 4.6, 2), (6.2, 1.5, 1.1, 2.1, 2)], WHITE, 1.3) + [slab(4.75, 5.5, 1.24, 1.3, y, y + 2.0, "#e5e5e0") for y in (2.9, 5.6)] + [slab(0, 4.4, -.03, 0, 0, 2.3, "#8a4f3c", pattern="brick"), slab(4.4, 7.8, 1.27, 1.3, 0, 2.3, "#8a4f3c", pattern="brick"), slab(-.02, .1, -.1, 0, 0, 8.2, "#a5503c")]
    for y in (2.85, 5.55):
        b += [slab(4.42, 8.2, -.5, 1.3, y - .18, y, "#e0ddd5")] + [slab(4.45, 8.15, -.46, -.42, y + .2 + .3 * k, y + .32 + .3 * k, "#7a4a34") for k in range(3)] + [slab(8.1, 8.16, -.46, 1.2, y + .2 + .3 * k, y + .32 + .3 * k, "#7a4a34") for k in range(3)] + pots(4.6, 8.0, -.5, y + .85, 6, "#d8507a" if y > 4 else "#c8303c", "#7a9a44")
    b += dish(8.1, .75, 5.0, .42, None, "#dfe0df") + spruce(4.6, -2.4, 3.6, 5.8, "#4f6a50") + cypress(.6, -1.6, 1.6, 5.0, ("#4a7a34", "#56883c", "#406d2c")) + clump(2.4, -1.6, 1.3, 1.5, "#8aa84c", "#7a9a40") + [q for a, z in ((-.2, 2.0), (2.0, 5.2), (5.2, 9.4), (9.4, 13.4)) for q in lane((a, -5.0), (z, -5.0), "pales", "#5f3a34", None, None, 1.4, 5)]
    old("439610220", "Biała połowa bliźniaka z pelargoniami na balkonach, ul. Czereśniowa 10", "the left half of the pair, finished: white with a ground floor of brown clinker, two balconies full of pelargoniums drawn back under the steep pointed gable of wine-red sheet that reaches almost to the first floor; a spruce, a thuja, brown pales.",
        [22.9635209, 53.8507269], 7.8, 10.1, colors(white, wine, WHITE, "#8a4f3c", chimney="#a5503c"), 6.9, [flat([.2, 7.6, 1.5, 9.9], white, 6.92)], rooted(b), mirror=True, party=False, chimneys=[(1.0, 5.6, 11.9)], outer=(), seen="the front and the edge of the left side", over=.03)
    # 12
    chalk, tile, teak = "#eceae4", "#c4553a", "#6d4438"
    b = [wedge(5.4, 8.1, 0, 6.9, 4.4, 5.0, 10.6, chalk), wedge(0, 5.4, 2.6, 6.9, 4.4, 8.0, 10.6, chalk), wedge(0, 8.1, 6.9, 12.6, 4.4, 10.6, 6.2, chalk), sheet(5.4, 8.45, -.6, 6.9, 4.5, 10.65, tile, over=0, thick=.14), sheet(0, 5.4, -.6, 2.6, 4.5, 6.9, tile, over=0, thick=.14), sheet(0, 5.7, 2.0, 6.9, 7.75, 10.65, tile, over=0, thick=.14), sheet(0, 8.45, 6.9, 13.1, 10.65, 5.8, tile, over=0, thick=.14)]
    b += windows([(2.6, 2.3, 6.75, 7.75, 3)], teak, 2.6) + [slab(.7, 1.3, 2.52, 2.6, 6.5, 7.9, "#dfdcd3"), slab(3.95, 4.5, 2.52, 2.6, 6.5, 7.9, "#dfdcd3")] + solar(1.0, 5.2, 3.0, 5.6, 8.52, 10.06, 4, 1) + solar(.5, 4.6, .3, 1.7, 5.36, 6.41, 5, 1) + solar(5.8, 8.2, .6, 2.0, 5.66, 6.81, 2, 1) + solar(5.8, 8.2, 4.6, 6.4, 8.94, 10.42, 2, 1)
    b += [slab(0, 4.05, 0, 1.35, 0, 5.0, chalk)] + windows([(2.1, 1.5, 3.0, 4.6, 2)], teak) + [slab(3.2, 3.9, -.05, 0, 3.6, 4.4, "#e5e5e0"), slab(6.2, 7.6, -.05, 0, 2.8, 4.5, "#5a4a44"), slab(0, 8.1, -.95, 0, 2.55, 2.72, "#c5bfb5"), *fins(.0, 8.1, -.9, 2.72, .95, "iron", "#6d4a40"), slab(7.6, 8.1, -.35, 0, 0, 4.5, "#a5603c", pattern="brick"), slab(0, 8.1, -.02, 0, 0, .5, "#a5603c", pattern="brick"), slab(4.4, 5.4, -.05, 0, .1, 2.2, "#7a5a48"), *windows([(2.0, 1.4, .9, 2.0, 2)], WHITE)]
    b += [slab(t, t + .75, 5.6, 6.3, 9.6, 12.2, "#b5523c", pattern="brick") for t in (1.0, 4.6)] + [slab(t - .08, t + .83, 5.5, 6.4, 12.2, 12.3, "#7a3a2c") for t in (1.0, 4.6)]
    b += [pitch(8.0, 2.85, 13.2, 1.95, -2.4, 3.6, tile, .14), *(slab(t, t + .14, d, d + .14, 0, h, "#5a3a2c") for t, h in ((8.4, 2.7), (12.8, 1.95)) for d in (-2.2, 3.2)), slab(13.0, 13.1, -2.2, 3.4, .1, 1.7, "#6d4a3c", pattern="timber")]
    b += [q for s, w, y, z in ((3.4, 1.0, 5.6, 6.9), (5.6, 1.0, 5.6, 6.9), (3.4, 1.0, 3.0, 4.2)) for q in window_on(side(8.1, 13.1), s, w, y, z, teak)]
    rail_ = "#7a4a3c"
    b += lane((-1.4, -5.0), (.6, -5.0), "iron", rail_, rail_, None, 1.35, 2, wide=.14) + lane((.7, -5.0), (5.6, -5.0), "iron", rail_, None, ("#a5503c", .3), 1.3, 2.4) + lane((5.7, -5.0), (7.3, -5.0), "iron", rail_, rail_, None, 1.35, 1.6, wide=.14) + lane((7.5, -5.0), (12.6, -5.0), "iron", rail_, rail_, None, 1.4, 2.6, wide=.14)
    b += spruce(5.0, -3.2, 3.4, 9.6, "#5f7f7a") + clump(1.0, -2.8, 2.2, 2.4, "#4d2f30", "#5a383a") + clump(3.4, -3.6, 2.0, .7, "#c83c3c", "#7a9a40") + hedge(-3.4, -.4, -3.8, 1.8, 0, 2.3, ("#7aa840", "#6d9a38", "#88b44a"))
    ce("439610544", "Połowa bliźniaka z panelami na każdej połaci, ul. Czereśniowa 12", "the right half of a pair under orange-red tiles covered with solar panels wherever there is room: a white front with one long balcony, the upper storey set back like a dormer, two brick chimneys, a carport under its own tiled slope at the right; a tall silver spruce before the door.",
       [22.9632982, 53.8507856], 8.1, 13.1, colors(chalk, tile, teak, "#a5603c", chimney="#b5523c"), 4.4, [flat([.2, 7.9, 1.5, 12.4], chalk, 4.42)], b, party=False, outer=(), seen="the front between the branches and the right side", over=.03)
    # 14
    ginger, bark, sand, iron_ = "#b86a40", "#75504a", "#cdbba2", "#5f4038"
    b = [wedge(0, 5.0, 1.1, 8.3, 4.6, 5.2, 10.55, sand), wedge(5.0, 8.2, 2.6, 8.3, 4.6, 7.5, 10.55, sand), wedge(0, 8.2, 8.3, 14.2, 4.6, 10.55, 5.4, sand), sheet(-.45, 5.0, .2, 8.3, 4.75, 10.6, bark, over=0, thick=.14), sheet(5.0, 8.2, .0, 2.6, 5.05, 6.2, bark, over=0, thick=.14), sheet(4.8, 8.2, 2.1, 8.3, 7.45, 10.6, bark, over=0, thick=.14), sheet(-.45, 8.2, 8.3, 14.7, 10.6, 5.1, bark, over=0, thick=.14)] + [sheet(round(-.45 + .42 * k, 3), round(-.42 + .42 * k, 3), .2, 8.3, 4.87, 10.72, "#63423c", over=0, thick=.05) for k in range(1, 13)]
    b += windows([(6.7, 2.3, 6.3, 7.35, 4)], WHITE, 2.6) + [slab(3.9, 8.2, .3, 2.6, 2.6, 5.1, ginger, pattern="brick"), slab(0, 3.9, 2.0, 2.05, 2.6, 5.1, ginger, pattern="brick"), slab(2.3, 3.2, 1.94, 2.0, 2.65, 4.7, "#5a3430"), slab(.5, 1.4, 1.96, 2.0, 3.5, 4.6, "#4d575c")] + windows([(6.4, 1.4, 3.35, 4.65, 2)], WHITE, .3)
    b += [slab(0, 8.2, .3, 1.2, 0, 2.6, "#cfc8ba"), slab(0, 8.2, .1, 2.05, 2.42, 2.6, "#a5938a"), slab(5.8, 7.0, .24, .3, 1.2, 2.0, "#6d3f30"), *fins(.1, 3.9, .16, 2.6, .95, "iron", iron_), *fins(4.0, 8.1, .16, 2.6, .95, "iron", iron_), *posts((.05, 1.9, 3.8), .15, 4.9, iron_, .1, 2.6)] + [face(((0, .29), (30, .29)), q, "#8a7a6d", out=.02) for q in ([(4.4, .4), (4.5, .4), (5.5, 2.3), (5.4, 2.3)], [(7.4, .4), (7.5, .4), (7.1, 2.3), (7.0, 2.3)], [(1.0, .4), (1.1, .4), (.5, 2.3), (.4, 2.3)])]
    b += flight(1.0, 4.4, .1, 2.6, -1.1, .1, "#8a6a5c", 9, iron_) + [slab(4.4, 5.6, -1.1, .3, 2.42, 2.6, "#a5938a"), slab(3.9, 5.0, 5.4, 6.5, 8.4, 9.9, "#5f4038"), slab(3.9, 5.0, 5.4, 6.5, 9.9, 13.1, "#cfcac0", pattern="brick"), slab(3.8, 5.1, 5.3, 6.6, 13.1, 13.22, "#4d4a48")]
    L = left(14.2)
    b += [q for s, w, y, z in ((7.4, .6, 8.6, 9.4), (5.4, .6, 8.6, 9.4), (8.4, .9, 5.6, 7.0), (4.8, .9, 5.6, 7.0)) for q in window_on(L, s, w, y, z, WHITE)] + [on(L, 0, 13.1, 0, 2.6, "#c5b098", out=.02), on(L, 6.6, 8.0, .1, 2.3, "#5f4038", out=.05), pitch(-3.2, 2.35, 0, 3.0, 2.0, 9.0, "#8f9a98", .08), *(slab(-3.1, -3.0, d, d + .1, 0, 2.35, "#5a5450") for d in (2.2, 5.4, 8.6))]
    ivory = "#e2dfd8"
    b += [q for t in (-4.0, 1.4, 6.0) for q in (slab(t - .3, t + .3, -5.2, -4.65, 0, 1.55, ivory, pattern="brick"), slab(t - .36, t + .36, -5.26, -4.6, 1.55, 1.66, "#8a8a86"))] + lane((-3.7, -4.9), (1.1, -4.9), "pales", "#6d443a", None, None, 1.35, 2.5) + lane((1.7, -4.9), (5.7, -4.9), "pales", "#6d443a", None, ("#a5503c", .25), 1.35, 2) + lane((6.3, -4.9), (8.1, -4.9), "pales", "#6d443a", None, ("#a5503c", .25), 1.35, 1.8) + clump(2.6, -2.8, 2.4, 1.9, "#6d8c44", "#7f9c50")
    ce("439609773", "Połowa bliźniaka z cegły z głębokim gankiem, ul. Czereśniowa 14", "the left half of the pair, faced in ginger brick on a base of pebbles: a slanting stair leads up to a deep porch with thin posts under the brown sheet roof that comes far down over it, a row of attic windows at the right and an enormous block chimney with a brown skirt; brown iron everywhere, white brick piers.",
       [22.9631836, 53.8508106], 8.2, 14.3, colors(sand, bark, WHITE, "#cfc8ba", chimney="#cfcac0"), 4.6, [flat([.2, 8.0, 2.8, 14.0], sand, 4.62)], b, party=False, low=[(-1, 10, -1, 1.18, .05), (4.5, 10, 1.1, 2.4, 2.5), (-1, 3.88, 1.05, 2.0, 2.5)], outer=(), seen="the front and the left side", over=.03)
    # 16
    ash, red, oak = "#dedcd5", "#b04a48", "#7a4a34"
    b = spike(7.8, 4.7, 0, 10.6, (8.3, 5.0, 11.35, 7.9), (6.05, 11.7), ash, ash, red, "#d0cbc0", k=1.45, low=7.0, out=1.3, foot=.35) + coursed(((0, 0), (7.8, 0)), 0, 7.8, .3, 8.2, "#bab7ad") + coursed(((0, -.0), (7.8, -.0)), 5.0, 7.1, 8.2, 9.9, "#bab7ad")
    b += windows([(2.3, 1.9, 6.5, 7.9, 2), (2.4, 1.8, 3.6, 5.0, 2), (2.4, 1.4, 1.0, 2.2, 1), (6.0, 2.3, 3.55, 5.0, 3), (6.0, 1.4, 1.1, 2.15, 1)], oak, -.013) + windows([(6.05, .6, 9.2, 10.0, 1)], oak, -.013) + [slab(5.0, 7.1, -.04, -.013, 5.5, 7.5, "#6d5a4c")] + [slab(-.02, .1, -.1, .05, .13, 8.0, "#a5403c"), slab(7.7, 7.8, -.1, 0, 0, 7.6, "#a5403c")]
    b += [slab(4.4, 8.0, -1.1, 0, 5.2, 5.38, "#cfcbc2"), *(slab(4.4, 8.0, -1.08, -1.03, 5.5 + .24 * k, 5.71 + .24 * k, ("#5a3a2c", "#66442f")[k % 2]) for k in range(4)), slab(7.93, 8.0, -1.08, 0, 5.45, 6.45, "#5a3a2c"), slab(4.4, 4.47, -1.08, 0, 5.45, 6.45, "#5a3a2c"), face(((0, -.7), (30, -.7)), [(4.7, 6.9), (6.0, 6.5), (7.6, 6.95), (7.7, 7.6), (6.0, 7.25), (4.8, 7.7)], "#eeece6", out=.03)]
    b += [slab(4.5, 8.0, -1.1, 0, 2.55, 2.73, "#cfcbc2"), *(slab(4.5, 8.0, -1.08, -1.03, 2.95 + .27 * k, 3.09 + .27 * k, "#9a4f34") for k in range(4)), *posts((4.55, 6.2, 7.9), -1.02, 3.95, "#7a3f2c", .08, 2.73), *(slab(7.94, 8.0, -1.08, 0, 2.95 + .27 * k, 3.09 + .27 * k, "#9a4f34") for k in range(4))] + [slab(1.4, 2.0, 5.0, 5.6, 11.2, 12.4, "#a5503c", pattern="brick")]
    R = side(7.8, 15.6)
    b += [on(R, 4.8, 5.7, 2.6, 4.7, "#6d4a3c", out=.05), *window_on(R, 2.4, .9, 7.0, 8.0, oak, across=1), *(slab(7.85, 8.9, .2 + .4 * k, .6 + .4 * k, 0, .24 * (k + 1), "#b5a58c") for k in range(10)), slab(7.85, 8.9, 4.2, 6.0, 2.4, 2.6, "#b5a58c"), face(((8.9, .2), (8.9, 4.4)), [(0, 1.0), (4.2, 3.4), (4.2, 3.5), (0, 1.1)], "#7a4a34", out=.04), *(slab(8.86, 8.94, d, d + .06, .57 * (d - .2), .57 * (d - .2) + 1.05, "#7a4a34") for d in (.4, 1.8, 3.2, 4.3))]
    b += [pitch(7.8, 5.2, 12.6, 3.9, .6, 8.6, "#4d5256", .08), *(slab(12.4, 12.5, d, d + .1, 0, 3.9, "#4a4a4c") for d in (.8, 4.4, 8.3))]
    b += spruce(1.2, -2.4, 4.6, 11.6, "#6d8c86") + [q for t in (.2, 4.0, 7.8, 9.6, 12.4) for q in (slab(t - .25, t + .25, -5.25, -4.75, 0, 1.6, "#b0563c", pattern="brick"), slab(t - .32, t + .32, -5.32, -4.68, 1.6, 1.7, "#8a4030"))] + lane((.5, -5.0), (3.7, -5.0), "iron", "#33302f", None, ("#b0563c", .4), 1.4, 3.2) + lane((4.3, -5.0), (7.5, -5.0), "iron", "#33302f", None, ("#b0563c", .4), 1.4, 3.2) + lane((8.1, -5.0), (9.3, -5.0), "iron", "#33302f", None, None, 1.4, 1.2) + lane((9.9, -5.0), (12.1, -5.0), "iron", "#33302f", None, None, 1.4, 2.2) + clump(8.6, -3.0, 1.8, 1.2, "#d8a0c0", "#8aa060") + shrub_row(4.0, 7.0, -1.2, 4, .6, "#7a9a48")
    ce("439609895", "Połowa bliźniaka z białych bloczków z żaglem na balkonie, ul. Czereśniowa 16", "the right half of a pair in white blocks under red sheet: a steep pointed gable with one small window, below it a balcony closed with dark boards under a white sail and another with rust-red rails; an outer stair at the right beneath a dark lean-to, and a silver spruce taller than the house.",
       [22.9629856, 53.8509010], 7.8, 15.6, colors(ash, red, oak, "#b0ada2", chimney="#a5503c"), 5.4, [flat([.2, 7.6, .2, 15.4], ash, 5.42)], b + [slab(0, 7.8, .02, 10.6, 5.4, 7.1, ash)], party=False, outer=(), seen="the front and the right side", over=.03)
    # 18
    cement, tin, hood = "#c5c2bb", "#d9dad6", "#94504c"
    b = spike(7.9, 4.45, 1.4, 11.0, (6.55, 4.9, 11.3, 5.9), (4.95, 10.55), cement, cement, tin, hood, k=1.05, low=5.3, out=2.2, foot=.5) + [pitch(3.95, 9.45, 4.95, 10.45, -.86, -.8, hood, .35), pitch(4.95, 10.45, 8.5, 6.75, -.86, -.8, hood, .35)]
    b += windows([(2.1, 2.1, 3.7, 5.0, 3), (2.1, 1.8, 1.15, 2.2, 2)], WHITE) + windows([(6.2, 1.5, 3.7, 5.0, 2), (6.2, 1.7, 1.1, 2.2, 2), (4.95, 1.0, 6.9, 7.6, 2)], WHITE, 1.4) + [slab(2.9, 6.4, -.55, 1.4, 5.35, 5.5, "#a5a098"), slab(2.95, 6.35, -.52, -.46, 5.55, 6.45, "#d5c9a8")] + [face(((2.95, -.52), (6.35, -.52)), [(x, 5.6), (x + .06, 5.6), (x + .45, 6.4), (x + .39, 6.4)], "#6d4a3c", out=.02) for k in range(9) for x in [.02 + .36 * k]] + [slab(2.9, 6.4, -.55, -.43, 6.42, 6.5, "#5f3f34")]
    b += [slab(4.45, 8.4, -.2, 1.4, 2.55, 2.75, "#a55a4c"), slab(8.0, 8.4, -.3, .1, 0, 6.3, "#7a5248"), slab(4.38, 4.46, 0, 1.4, 0, 5.4, "#b5b2ab"), slab(-.05, .08, -.1, 0, 0, 6.4, "#7a2f2c"), slab(1.0, 1.7, 4.8, 5.4, 11.0, 12.2, "#cfcac0")]
    b += [rq for t in (5.4, 6.6, 7.4) for rq in clump(t, .4, .8, .5, "#b5b2a8", "#c5c0b5")] + [on(((.2, -5.0), (12.6, -5.2)), .2 * k, .2 * k + .16, .1, 1.35 + .05 * ((k * 3) % 4), ("#a5a096", "#b0aba0", "#98938a")[k % 3], out=.02, near=-.02) for k in range(62)] + [on(((.2, -5.0), (12.6, -5.2)), 0, 12.4, y, y + .08, "#8f8a80", out=-.02, near=-.07) for y in (.35, 1.0)]
    b += [q for t, d, w, y in ((10.8, -1.6, 3.4, 5.4), (13.4, -2.4, 3.6, 5.0), (12.0, 3.0, 4.0, 6.2)) for q in tree(t, d, w, .4, y, ("#8aa04c", "#7a9044", "#9ab058"))] + clump(9.4, -.6, 1.6, 1.3, "#7a9048", "#6d8440")
    ce("439610227", "Szara połowa bliźniaka z czerwoną podbitką, ul. Czereśniowa 18", "the left half of the pair, its old white paint gone grey: the gable is lower here, white sheet above and deep red boards below, over a rounded balcony closed with slanting laths; a brown pillar holds up the outer corner of the roof, a fence of silvery old pales, golden birches at the side.",
       [22.9628813, 53.8509349], 7.9, 15.6, colors(cement, tin, WHITE, "#a5a29a", chimney="#cfcac0"), 5.3, [flat([.2, 7.7, 1.6, 10.8], cement, 5.32)], b, mirror=True, party=False, low=[(-1, 9, 11.02, 17, 2.8)], outer=(), seen="the front beside the spruce", over=.03)

    # 22 and 24, 26 and 28: two pairs of three-storey cubes, each half finished in its own way
    def cube(w, d1, wall, spec, frame, balconies, kind, rail_color, base=None, attic=True):
        """t from the party wall: `spec` are the columns of windows, `balconies` (t0, t1), with their door windows in the second column."""
        (t1, w1), (t2, w2), ys = spec
        q = []
        for y0, y1, door in ys:
            q += windows([(t1, w1, y0, y1, 2), (t2, w2, door, y1, 3 if door < y0 else 2)], frame)
        for y in (ys[0][2] - .05, ys[1][2] - .05):
            q += [slab(balconies[0], balconies[1], -1.0, 0, y - .16, y, "#d5d2c9")] + fins(balconies[0] + .05, balconies[1] - .05, -.95, y, .95, kind, rail_color, ends=.9)
        if attic:
            q += [slab(t - .45, t + .45, -.03, 0, 9.15, 9.6, "#4a3a34") for t in (t1, t2)]
        return q + ([slab(0, w, -.02, 0, 0, base[1], base[0])] if base else [])
    snow, terra, oakb, grey_ = "#f0f0ec", "#b06048", "#7a4634", "#5a6066"
    b = endhip(8.0, 0, 9.8, 9.8, 11.95, "#4a4e52", .7) + cube(8.0, 9.8, snow, ((2.2, 1.6), (5.8, 2.4), [(7.0, 8.3, 6.25), (4.1, 5.5, 3.35)]), oakb, (4.4, 7.8), "iron", "#d5d8d8") + windows([(5.9, 1.4, 1.3, 2.7, 2), (2.2, 1.6, 1.3, 2.6, 2)], oakb, -.03) + [slab(0, 8.0, -.03, 0, 0, 2.95, terra), slab(-.03, .08, -.1, 0, 0, 9.7, "#3a3d40"), slab(7.9, 8.0, -.1, 0, 0, 9.7, "#3a3d40"), slab(6.9, 7.3, -.03, 0, 5.0, 5.3, "#3a3a3c")]
    b += [q for s in (3.4, 7.4) for y in (3.9, 6.8) for q in window_on(side(8.0, 13.1), s, 1.1, y, y + 1.3, oakb)]
    b += [slab(.1, 3.5, -5.0, -1.4, 0, 2.35, "#b9c0c3")] + [pitch(.0, 2.3, 3.6, 2.85, -5.1, -1.3, "#a5adb0", .08), slab(.3, 3.3, -5.04, -5.0, .05, 2.1, "#d5d9da"), *(slab(.3 + .2 * k, .32 + .2 * k, -5.055, -5.04, .05, 2.1, "#b5bcbf") for k in range(15)), slab(1.78, 1.82, -5.07, -5.04, .05, 2.1, "#8f989c"), slab(.1, 3.5, -5.02, -1.4, 2.3, 2.4, "#a5adb0")]
    b += lane((3.7, -4.8), (8.3, -4.8), "iron", grey_, None, ("#8a9094", .25), 1.35, 2.3) + lane((8.4, -4.8), (9.6, -4.8), "iron", grey_, None, None, 1.4, 1.2) + lane((9.7, -4.8), (15.0, -4.8), "iron", grey_, None, None, 1.45, 2.6) + clump(4.6, -2.6, 1.6, 1.7, "#c8a058", "#8aa050") + clump(6.4, -3.0, 2.8, 1.0, "#d06a9a", "#7a9a4c") + tree(14.4, -1.0, 5.4, .4, 7.4, ("#6d8c3c", "#7a9a44", "#5f7f34"))
    ce("439610136", "Biała połowa sześcianu z blaszanym garażem przed frontem, ul. Czereśniowa 22", "the right half of a three-storey pair, freshly white on a terracotta ground floor with brown windows and two balconies of thin white rails; a grey metal garage stands right in front of it at the pavement; grey iron fence, a big hornbeam at the side.",
       [22.9624310, 53.8510838], 8.0, 13.1, colors(snow, "#4a4e52", oakb, terra, chimney="#8a8a86"), 9.75, [flat([.1, 7.9, .2, 9.6], snow, 9.76)], b, party=False, low=[(-1, 10, 9.82, 14, 9.2)], outer=(), seen="the front", over=.03)
    mortar, patch, rustr = "#b9b3a4", ("#a9a394", "#c8c2b2", "#aea895"), "#7a5a50"
    b = endhip(8.8, 0, 9.8, 9.8, 11.95, "#54524f", .7) + [face(((0, 0), (30, 0)), [(t, y), (t + w, y + .2), (t + w - .3, y + h), (t + .3, y + h - .15)], patch[k % 3], out=.012) for k, (t, y, w, h) in enumerate(((.3, 7.0, 1.0, 2.0), (3.8, 8.2, 1.6, 1.2), (.4, 2.6, 1.2, 2.4), (3.7, 4.3, 1.4, 2.0), (7.6, 5.6, 1.0, 2.6), (3.6, .8, 1.6, 1.6), (6.6, .3, 1.8, .9), (1.6, 8.6, 1.4, .9)))]
    b += cube(8.8, 9.8, mortar, ((2.3, 2.3), (6.2, 2.2), [(6.9, 8.25, 6.45), (4.0, 5.4, 3.55)]), WHITE, (4.5, 8.1), "iron", rustr, attic=False) + windows([(2.3, 1.5, 1.45, 2.55, 2), (6.7, 1.3, 1.45, 2.55, 2)], "#6d3a30") + [slab(8.7, 8.8, -.1, 0, 0, 9.7, "#3a3d40")] + [q for s in (4.0, 8.0) for q in window_on(side(8.8, 8.5), s, .6, .9, 1.9, "#6d3a30", across=1)]
    b += lane((.2, -4.8), (6.4, -4.8), "iron", "#7a625a", None, ("#dcd9d0", .3), 1.35, 3.1) + lane((6.6, -4.8), (8.8, -4.8), "iron", "#7a625a", None, ("#dcd9d0", .3), 1.35, 2.2)
    ce("439610149", "Niewykończona połowa sześcianu, ul. Czereśniowa 24", "the left half of the pair, for decades in raw cement with paler and darker patches: white windows upstairs, red-brown ones below, balconies with a single rusty rail frame; a brownish iron fence on a white base.",
       [22.9623126, 53.8511124], 8.8, 10.8, colors(mortar, "#54524f", WHITE, "#a9a394", chimney="#8a8a86"), 9.75, [flat([.1, 8.6, .2, 8.4], mortar, 9.76)], b, mirror=True, party=False, low=[(-1, 5.3, 9.82, 12, 5.8)], outer=(), seen="the front and the left side", over=.03)
    coal, lead = "#3a3d40", "#74787c"
    b = endhip(8.8, 0, 9.4, 9.15, 11.3, coal, .7) + cube(8.8, 9.4, snow, ((2.4, 1.95), (6.5, 2.1), [(6.35, 7.65, 5.6), (3.5, 4.85, 2.75)]), "#4a4e52", (4.9, 8.2), "iron", coal, base=(lead, 2.6), attic=False) + windows([(2.3, 2.0, 1.0, 2.05, 2), (6.2, 1.45, 1.0, 2.2, 2)], "#4a4e52", -.02) + [slab(1.4, 3.3, -.115, -.11, 1.1 + .17 * k, 1.2 + .17 * k, "#c5c9cc") for k in range(6)] + [slab(0, 8.8, -.025, 0, y, y + .04, "#26282a") for y in (5.05, 5.45)]
    b += dish(4.6, 1.2, 6.9, .4, None, "#a5a8aa") + dish(4.5, 1.2, 6.1, .36, None, "#a5a8aa") + [slab(-.02, .1, -.1, 0, 0, 9.0, coal), slab(1.8, 2.5, 4.4, 5.0, 11.0, 12.6, "#4d4f52"), slab(6.4, 7.4, -3.2, -2.6, 0, 1.1, "#3f6a44"), slab(7.5, 8.5, -3.2, -2.6, 0, 1.1, "#3f6a44")]
    b += [q for s in (3.0, 6.6) for y in (3.4, 6.2) for q in window_on(side(8.8, 8.9), s, 1.1, y, y + 1.3, "#4a4e52")]
    b += lift(waves(-.4, 8.8, -4.9, 4, ("#a5503c", .4)) + waves(8.9, 10.2, -4.9, 1) + waves(10.4, 15.6, -4.9, 2), -.4) + tree(9.8, -1.6, 4.2, 1.2, 7.6, ("#5f7f34", "#6d8c3c", "#527030"))
    ce("439610201", "Biało-grafitowa połowa sześcianu z czarnymi liniami, ul. Czereśniowa 26", "the right half of another three-storey pair, renovated: white above a graphite ground floor, two thin black lines drawn across the front between the storeys, graphite windows and balconies; a lime tree at the corner, black iron in waves on a brick base.",
       [22.9621073, 53.8511813], 8.8, 10.9, colors(snow, coal, "#4a4e52", lead, chimney="#4d4f52"), 9.1, [flat([.1, 8.7, .2, 8.7], snow, 9.11)], b, party=False, low=[(-1, 10, 9.42, 12, 8.6)], outer=(), seen="the front", over=.03)
    wheat, cherry = "#cdc3a6", "#a0524a"
    b = endhip(8.8, 0, 9.4, 9.15, 11.3, cherry, .7) + windows([(2.5, 1.9, 6.35, 7.7, 3), (2.5, 1.9, 3.6, 4.9, 3), (2.5, 1.8, 1.1, 2.1, 2)], WHITE) + [slab(2.0, 2.9, -.03, 0, 8.45, 8.95, "#5a463c"), slab(6.6, 7.3, -.03, 0, 8.45, 8.95, "#5a463c")]
    b += loggia(5.0, 8.2, 1.2, 5.7, 8.1, "#dcd2b4", 5.75) + windows([(6.5, 2.4, 5.8, 7.8, 3)], WHITE, 1.17) + [slab(4.9, 8.6, -.9, 0, 5.55, 5.72, "#d5cba8"), slab(4.9, 8.6, -.9, -.85, 5.75, 6.65, "#d8ceae"), slab(8.55, 8.6, -.9, 0, 5.75, 6.65, "#d8ceae"), slab(4.9, 4.95, -.9, 0, 5.75, 6.65, "#d8ceae"), sheet(4.7, 9.1, -1.3, .0, 7.85, 8.2, "#4a3a34", over=.05, thick=.08)] + dish(6.4, 1.2, 6.6, .5, None, "#d5d8d8") + windows([(6.5, 2.2, 3.0, 4.9, 3), (6.4, 1.6, 1.0, 2.1, 2)], WHITE)
    b += [slab(5.0, 8.2, 0, 1.2, 8.1, 9.15, wheat), slab(8.2, 8.8, 0, 1.2, 5.7, 9.15, wheat), slab(4.9, 8.5, -.9, 0, 2.7, 2.87, "#d5cba8"), slab(4.9, 8.5, -.9, -.85, 2.9, 3.75, "#d8ceae")] + [slab(1.6, 2.3, 4.4, 5.0, 11.0, 12.0, "#a5503c", pattern="brick")] + [q for s in (3.0, 6.4) for q in window_on(side(8.8, 8.9), s, 1.1, 6.2, 7.5, WHITE)]
    b += lift(waves(.0, 9.0, -4.9, 3, ("#a5503c", .4)) + waves(9.1, 13.4, -4.9, 2, ("#a5503c", .4)), -.4) + clump(1.6, -2.4, 3.6, 3.0, "#b5a83c", "#a59a34") + tree(6.6, -2.4, 4.4, .4, 5.4, ("#6d8c3c", "#7a9a44", "#5f7f34")) + clump(9.4, -2.0, 3.4, 3.4, "#5f7f34", "#6d8c3c")
    ce("439610316", "Beżowa połowa sześcianu z loggią pod daszkiem, ul. Czereśniowa 28", "the left half of the pair in sand-coloured render under cherry-red sheet: a deep balcony with closed cream balustrades under a thin brown canopy, white three-part windows; golden bushes and a cherry tree hide the ground floor, partly guessed.",
       [22.9619832, 53.8512119], 8.8, 10.9, colors(wheat, cherry, WHITE, "#b5ab8e", chimney="#a5503c"), 9.1, [flat([.1, 4.9, .2, 9.3], wheat, 9.11), flat([5.0, 8.6, 1.4, 8.7], wheat, 9.11)], b, mirror=True, party=False, low=[(5.02, 8.78, -1, 1.18, 5.7), (-1, 5.0, 9.42, 12, 7.0)], outer=(), seen="the upper floors of the front", over=.03)
    # 30, at the corner
    siding, orange, choco = "#e8e4d8", "#b5683c", "#6d3f34"
    b = prow((3.95, 9.75), (7.65, 7.55), (0, 8.1), [(0, 3.45, .8, siding), (3.45, 8.1, 0, siding)], 13.0, "#7a4a40", "#5f3f36", low=6.6, over=.6, out=1.1, back=.3) + [on(((3.45, 0), (8.1, 0)), 0, 4.65, 2.8 + .2 * k, 2.82 + .2 * k, "#cbc6b8", out=.012) for k in range(25)] + [on(((0, .8), (3.45, .8)), 0, 3.45, 2.8 + .2 * k, 2.82 + .2 * k, "#cbc6b8", out=.012) for k in range(25)]
    b += windows([(1.55, 1.3, 5.6, 7.2, 2), (1.5, 2.4, 3.2, 4.7, 3)], choco, .79) + [face(((0, 0), (30, 0)), [(4.0, 6.1), (6.6, 6.1), (6.6, 7.0), (5.2, 7.7), (4.0, 7.7)], choco, out=.05), face(((0, -.05), (30, -.05)), [(4.1, 6.2), (6.5, 6.2), (6.5, 6.95), (5.15, 7.6), (4.1, 7.6)], "#4d575c", out=.02), slab(5.25, 5.32, -.09, -.05, 6.2, 7.5, choco)] + windows([(5.2, 2.0, 2.95, 4.7, 3)], choco)
    b += [slab(3.3, 3.62, -.05, .8, 2.6, 8.9, siding)] + deck(.0, 3.4, 5.55, -.3, .8, "iron", "#4d6a50", "#c5bfb0") + deck(3.5, 8.6, 2.75, -1.0, 0, "iron", "#5a4640", "#c5bfb0") + [q for t in (5.4, 6.4, 7.4, 8.3) for q in clump(t, -1.1, 1.0, .7, "#e070a8", "#c85890", 3.4)] + [slab(0, 3.45, .76, .8, 0, 2.6, "#9a4f3c", pattern="brick"), slab(3.45, 8.1, -.08, 0, 0, 2.6, "#9a4f3c", pattern="brick"), slab(-.02, .12, .7, .8, 0, 7.5, orange)]
    L = left(14.2)
    b += [on(L, 0, 13.4, 0, 6.6, "#d9d6d0", out=.02), on(L, 12.6, 13.4, 0, 7.5, orange, out=.03), on(L, 1.3, 13.4, 6.9, 7.55, orange, out=.03), slab(3.2, 3.9, 6.4, 7.0, 9.4, 10.6, "#a5503c", pattern="brick"), slab(2.4, 2.9, 10.0, 10.5, 8.6, 9.8, "#a5503c", pattern="brick")]
    b += hedge(-6.4, 7.4, -4.4, 1.4, 0, 2.2, ("#5f7a3a", "#6d8844", "#7a5f40")) + [q for k in range(9) for q in clump(-6.0, -2.6 + 1.9 * k, 2.2, 2.3, "#5f7a3a", "#6d8844")]
    b += [q for t in (8.6, 11.6, 14.2) for q in (slab(t - .2, t + .2, -5.0, -4.6, 0, 1.3, "#d8d3c5", pattern="brick"), slab(t - .26, t + .26, -5.06, -4.54, 1.3, 1.4, "#a5a095"))] + lane((8.8, -4.8), (11.4, -4.8), "iron", "#33302f", None, ("#d8d3c5", .35), 1.2, 2.6) + lane((11.8, -4.8), (14.0, -4.8), "iron", "#33302f", None, None, 1.3, 2.2)
    ce("439610432", "Dom w białym sidingu z różowymi petuniami na balkonie, ul. Czereśniowa 30", "the corner house by the avenue, white level siding with orange bands under one broad flat gable: a balcony with green rails drawn back at the left, a lower one overflowing with pink petunias at the right, a window cut to the slope of the roof; a clipped hedge two metres high turns the corner.",
       [22.9617808, 53.8512926], 8.1, 14.2, colors(siding, "#7a4a40", choco, "#9a4f3c", chimney="#a5503c"), 6.6, [flat([.2, 7.9, 1.0, 12.8], siding, 6.62)], b, party=False, low=[(-1, 3.72, 13.02, 15, 3.6)], outer=(), seen="the front and the left side above the hedge", over=.03)


DATES.update({
    "439609647": (1978, 1990, "three-storey cube with brick-red fields between its windows"),
    "439610394": (1985, 1998, "unfinished house of bare hollow brick"),
    "439609821": (2002, 2010, "long low house with a gabled dormer"),
    "439610215": (1985, 1998, "three-storey house with balconies to the avenue"),
})


def czeresniowa_odd(street):
    """The south-western side in August 2024: four houses before the avenue."""
    ce = street("ulica Czereśniowa", "2024-08")
    # 15
    gravel, rusty, amber, night = "#a9a9a5", "#80433c", "#a5633c", "#4a4644"
    b = villa(0, 9.5, 0, 9.9, 8.85, 10.8, night, over=.55) + villa(8.2, 12.8, 1.4, 7.8, 8.6, 10.0, night, over=.5) + windows([(2.35, 1.4, 6.1, 7.4, 2), (6.25, 1.4, 6.1, 7.4, 2), (2.35, 1.5, 3.4, 4.8, 2), (6.2, 1.4, 3.4, 4.8, 2), (2.0, 1.35, 1.1, 2.1, 2)], WHITE)
    b += [slab(t - .8, t + .8, -.03, 0, a, z, rusty) for t in (2.35, 6.25) for a, z in ((4.85, 6.05), (2.55, 3.35))] + [slab(t - .4, t + .4, -.03, 0, 7.6, 8.5, rusty) for t in (2.35, 6.25)] + [slab(t - .25, t + .25, -.05, -.03, 8.0, 8.4, "#4d575c") for t in (2.35, 6.25)] + [slab(a, a + (.42 if k % 2 else .25), -.03, 0, 2.6 + .39 * k, 2.99 + .39 * k, rusty) for a in (0,) for k in range(16)] + [slab(9.5 - (.42 if k % 2 else .25), 9.5, -.03, 0, 2.6 + .39 * k, 2.99 + .39 * k, rusty) for k in range(16)]
    b += [slab(0, 9.5, -.04, 0, 0, 2.55, amber, pattern="brick"), *windows([(2.0, 1.35, 1.1, 2.1, 2)], WHITE, -.04), slab(4.6, 5.6, -.07, -.04, .1, 2.2, "#4a3430"), slab(6.6, 7.6, -.03, 0, 5.3, 5.5, "#c5c5c0")] + [slab(1.4 + .2 * k, 1.42 + .2 * k, -.15, -.13, 1.0, 2.2, "#3a3a3c") for k in range(7)]
    b += [slab(9.5, 13.3, -.6, 1.4, 5.35, 5.55, "#b5b3ac"), *fins(9.6, 13.2, -.55, 5.55, 1.0, "iron", "#33302f"), *grid(((13.25, -.55), (13.25, 1.4)), 0, 1.95, 5.55, 1.0, "iron", "#33302f"), *posts((10.4, 13.0), -.5, 5.35, "#6d3a34", .3), *windows([(11.1, 1.5, 5.6, 7.7, 2), (11.1, 1.9, 3.1, 4.8, 2)], WHITE, 1.4), slab(9.5, 12.8, 1.36, 1.4, 2.6, 5.3, "#b58a5c", pattern="brick"), *(slab(9.5 + .9 * k, 9.95 + .9 * k, 1.34, 1.36, 2.6 + .7 * ((k * 2) % 3), 3.0 + .7 * ((k * 2) % 3), rusty) for k in range(4)), *(slab(12.5, 12.8, 1.33, 1.4, 5.6 + .39 * k, 5.9 + .39 * k, rusty) for k in range(8))]
    b += [slab(2.4, 3.3, 4.4, 5.2, 10.4, 11.3, "#7a4a40")] + [q for s in (2.4, 6.4) for y in (3.4, 6.1) for q in window_on(left(6.0) if s > 9 else ((0, 9.9), (0, 0)), s + 1.4, 1.2, y, y + 1.35, WHITE)]
    pier, black = "#8a4a38", "#2b2a2c"
    b += [q for t in (-6.4, -3.0, .2, 3.4, 6.6, 9.8, 13.4) for q in (slab(t - .24, t + .24, -5.3, -4.8, 0, 1.5, pier, pattern="brick"), slab(t - .32, t + .32, -5.38, -4.72, 1.5, 1.6, "#5a6068"))] + [q for a, z in ((-6.1, -3.3), (-2.7, -.1), (.5, 3.1), (3.7, 6.3), (6.9, 9.5), (10.1, 13.1)) for q in lane((a, -5.05), (z, -5.05), "iron", black, None, (pier, .4), 1.35, 3.4)]
    b += [q for t, w, y in ((3.2, 2.0, 2.0), (6.6, 2.6, 2.2), (9.0, 2.6, 1.9)) for q in clump(t, -2.6, w, y, "#5f7a5c", "#6d8a68")] + tree(-1.4, -3.0, 5.0, .6, 7.0, ("#7a9a4c", "#6d8c42", "#8aa858")) + hedge(-8.6, -4.0, -4.2, 1.6, 0, 1.7, ("#4f7034", "#5a7c3c", "#44622c"))
    ce("439609647", "Szary sześcian z ceglastymi polami między oknami, ul. Czereśniowa 15", "a three-storey cube in grey pebble-dash with brick-red fields that tie its windows into columns up to tiny attic lights, toothed brick-red corners and a ground floor of amber brick; at the right the entrance under a terrace on posts, its back wall set with rusty blocks; clipped junipers, brick piers with iron cut in waves.",
       [22.9627340, 53.8507518], 12.8, 9.9, colors(gravel, night, WHITE, amber, chimney="#7a4a40"), 8.6, [flat([.2, 9.3, .2, 5.8], gravel, 8.62)], b, party=False, low=[(-1, 1.88, 6.02, 11, 8.4)], outer=(), seen="the front", over=.03)
    # 13
    hollow, mortar_, lightb, tinr, umber = "#b98768", "#d3b9a0", "#cfccc3", "#6d7478", "#4d3a32"
    b = [body([(0, 5.8), (6.4, 5.8), (6.4, 8.75), (0, 6.95)], .7, 11.3, hollow), body([(6.4, 5.8), (14.0, 5.8), (14.0, 7.45), (6.4, 9.85)], 0, 9.3, hollow), pitch(-.9, 6.72, 6.5, 8.8, -.2, 11.7, tinr), pitch(6.1, 9.95, 14.5, 7.3, -.8, 9.7, tinr), pitch(-.9, 6.6, 6.5, 8.68, -.26, -.2, tinr, .26), pitch(6.1, 9.83, 14.5, 7.18, -.86, -.8, tinr, .26)]
    b += [on(((0, .7), (6.4, .7)), .02, 6.38, .4 + .24 * k, .415 + .24 * k, mortar_, out=.012) for k in range(27)] + [on(((6.4, 0), (14.0, 0)), .02, 7.58, 2.3 + .24 * k, 2.315 + .24 * k, mortar_, out=.012) for k in range(21)] + [on(((0, .7), (6.4, .7)), .2 + .4 * j + .2 * (k % 2), .215 + .4 * j + .2 * (k % 2), .4 + .24 * k, .64 + .24 * k, mortar_, out=.012) for k in range(26) for j in range(15)] + [on(((6.4, 0), (14.0, 0)), .2 + .4 * j + .2 * (k % 2), .215 + .4 * j + .2 * (k % 2), 2.3 + .24 * k, 2.54 + .24 * k, mortar_, out=.012) for k in range(20) for j in range(18)]
    b += windows([(1.9, 1.4, 4.4, 5.75, 2), (4.6, .95, 4.4, 5.75, 1), (4.7, .85, 6.4, 7.0, 1), (1.6, 1.6, 1.8, 3.2, 2), (4.3, .9, 1.8, 3.2, 1)], umber, .69) + windows([(8.0, 1.2, 6.0, 7.35, 1), (11.5, 2.6, 6.0, 7.2, 3), (7.8, 1.3, 3.3, 4.6, 1), (12.0, 1.9, 3.5, 4.7, 2), (7.6, .85, 1.3, 2.1, 1)], umber, -.012) + [slab(10.2, 10.95, -.07, -.012, 2.55, 4.7, umber), slab(10.35, 10.8, -.09, -.07, 3.6, 4.5, "#4d575c"), slab(5.5, 6.2, .6, .69, .8, 3.2, "#3a2f2a")]
    b += [slab(6.4, 14.0, -.03, 0, 0, 2.3, lightb), *(slab(6.4, 14.0, -.042, -.03, .25 * k, .25 * k + .02, "#a9a69d") for k in range(1, 9)), slab(0, 6.4, .66, .7, 0, .6, lightb), slab(7.9, 14.8, -1.1, 0, 2.3, 2.45, "#8a857c"), slab(3.8, 5.8, .1, .7, 3.55, 3.66, "#8a857c"), slab(9.9, 12.7, -.09, -.04, .05, 2.05, "#6d5040", pattern="timber_upright"), slab(11.28, 11.32, -.115, -.09, .05, 2.05, "#4a342a"), slab(4.8, 5.4, 5.0, 5.6, 8.3, 9.5, "#b5a07c")]
    b += [q for s in (3.0, 7.0) for q in window_on(side(14.0, 9.3), s, 1.1, 5.4, 6.7, umber)]
    oldp = "#8a7a6a"
    b += [q for t in (-3.4, .9, 4.4, 9.4, 12.6, 16.6) for q in (slab(t - .27, t + .27, -5.3, -4.76, 0, 1.55, "#d0cdc4", pattern="brick"), slab(t - .33, t + .33, -5.36, -4.7, 1.55, 1.64, "#a5a29a"))] + [slab(a + .19 * k, a + .19 * k + .13, -5.06, -5.02, .3 if g else .1, 1.3 + .06 * ((k * 5) % 3), oldp) for a, z, g in ((-3.1, .6, 1), (1.2, 4.1, 1), (4.7, 9.1, 0), (9.7, 12.3, 1), (12.9, 16.3, 1)) for k in range(int((z - a) / .19))] + [slab(a, z, -5.02, -4.95, y, y + .08, "#75675a") for a, z in ((-3.1, .6), (1.2, 4.1), (4.7, 9.1), (9.7, 12.3), (12.9, 16.3)) for y in (.45, 1.05)]
    b += clump(-1.0, -4.0, 4.4, 1.7, "#5f7f3c", "#6d8c44") + [q for t, c in ((14.6, "#a5443c"), (15.6, "#c5b8a0")) for q in clump(t, -1.6, 1.6, .9, c)]
    ce("439610394", "Dom z gołego pustaka o dwóch przeciwnych połaciach, ul. Czereśniowa 13", "a big house that has stood unfinished for years: walls of orange hollow brick with every joint showing on a ground floor of white blocks, dark brown windows, some still without glass, and two lean roofs that rise towards each other and miss, one a storey higher; boarded garage gates, grey old pales between block piers.",
       [22.9623736, 53.8508643], 14.0, 11.3, colors(hollow, tinr, umber, "#a9a69d", chimney="#b5a07c"), 5.8, [flat([.2, 6.2, 1.0, 11.1], hollow, 5.82), flat([6.6, 13.8, .2, 9.1], hollow, 5.82)], b, party=False, outer=(), seen="the front", over=.03)
    # 5
    almond, raven, mahog = "#d6c6ad", "#322f32", "#5a3a30"
    b = villa(0, 19.1, .7, 7.9, 4.0, 8.0, raven, over=.6) + hipblocks(.4, 7.0, -.0, 7.0, 3.75, 6.6, raven, .65) + hipblocks(13.8, 18.6, .0, 7.0, 3.75, 6.1, raven, .6) + [body([(8.2, 3.2), (12.1, 3.2), (12.1, 6.0), (10.15, 7.55), (8.2, 6.0)], .7, 5.0, almond), pitch(7.5, 5.35, 10.15, 7.6, -1.0, 5.6, raven), pitch(10.15, 7.6, 12.8, 5.35, -1.0, 5.6, raven), pitch(7.5, 5.23, 10.15, 7.48, -1.06, -1.0, mahog, .27), pitch(10.15, 7.48, 12.8, 5.23, -1.06, -1.0, mahog, .27), slab(8.6, 11.7, -1.0, -.88, 6.5, 6.66, mahog)]
    b += windows([(10.15, 1.7, 3.65, 5.6, 3)], mahog, .7) + deck(8.0, 12.3, 3.45, -.8, .7, "iron", "#2b2a2c", almond) + pots(8.2, 12.1, -.85, 4.3, 9, "#c83c3c", "#6d8c3c") + posts((8.3, 9.0, 11.3, 11.95), -.6, 3.28, almond, .28)
    b += [slab(9.3, 11.0, .63, .7, .1, 2.7, mahog), slab(9.45, 10.05, .61, .63, .5, 2.5, "#4d575c")] + windows([(12.6, .75, 1.2, 2.7, 1), (7.75, .6, 1.2, 2.7, 1)], mahog, .7) + windows([(16.9, .95, 1.4, 2.8, 1), (15.0, .75, 1.4, 2.8, 1), (5.7, 1.5, 1.3, 2.8, 2), (3.9, .9, 1.3, 2.8, 1)], mahog, .0) + [slab(.6, 3.0, -.05, .02, .05, 2.4, "#4d3834"), *(slab(.6, 3.0, -.06, -.05, .35 + .4 * k, .37 + .4 * k, "#3a2a28") for k in range(5)), slab(.2, 7.1, .0, .75, 0, 3.6, almond), slab(13.8, 18.6, .0, .75, 0, 3.6, almond)]
    b += tiled(8.0, 8.0, 2.2, 5.7, 4.3, 8.0, 0) + tiled(6.9, 6.9, 1.8, 5.22, 4.3, 8.0, 1) + tiled(13.0, 13.0, 1.8, 5.22, 4.3, 8.0, 1) + [slab(5.4, 6.6, 3.6, 4.4, 7.4, 8.8, "#8a4a3c", pattern="brick"), slab(12.0, 12.4, 4.0, 4.4, 7.8, 9.0, "#6d5a50")]
    b += [q for t in (-1.6, 2.6, 5.4, 7.6, 12.6, 17.6, 22.6) for q in (slab(t - .28, t + .28, -8.1, -7.55, 0, 1.65, "#7a4a3c", pattern="brick"), slab(t - .36, t + .36, -8.18, -7.47, 1.65, 1.76, "#4a4e60"))] + [q for a, z, g in ((-1.3, 2.3, 0), (2.9, 5.1, 0), (5.7, 7.3, 1), (7.9, 12.3, 0), (12.9, 17.3, 0), (17.9, 22.3, 0)) for q in ([slab(x, x + .025, -7.84, -7.81, .1 if g else .45, 1.25 + .25 * (1 - ((x - (a + z) / 2) / ((z - a) / 2)) ** 2), "#2b2a2c") for k in range(int((z - a) / .15)) for x in [a + .15 * k]] + [slab(a, z, -7.85, -7.8, y, y + .05, "#2b2a2c") for y in (.6, 1.15)] + ([] if g else [slab(a, z, -8.0, -7.65, 0, .45, "#7a4a3c", pattern="brick")]))]
    b += [q for t, w, y in ((3.4, 3.8, 2.9), (6.4, 2.4, 2.6)) for q in tree(t, -5.4, w, .9, y + .6, ("#8ab050", "#7aa044", "#98bc5c"))] + [q for k in range(5) for q in cypress(9.2 + 1.15 * k, -5.8, 1.2, 2.4 + .2 * (k % 2), ("#5f8a34", "#6d983c", "#527c2c"))] + spruce(19.4, -3.0, 3.6, 7.0, "#4f6a58") + hedge(15.2, 22.0, -5.8, 1.6, 0, 2.0, ("#6d8c3c", "#b5a83c", "#5f7f34")) + clump(-.2, -3.6, 2.0, 2.0, "#9ab84c", "#8aa840")
    ce("439609821", "Długi dom pod czarną dachówką z balkonem w szczycie, ul. Czereśniowa 5", "a long almond-coloured house under black tiles, all hips and corners: in the middle a gabled dormer leans out over a rounded balcony of black iron hung with geraniums above the columned entrance, a dark garage at the left; two trees clipped into globes, thujas, brick piers with slate-blue caps.",
       [22.9619884, 53.8509286], 19.1, 10.4, colors(almond, raven, mahog, "#a59680", chimney="#8a4a3c"), 3.6, [flat([.4, 18.8, 1.0, 7.7], almond, 3.62)], b, party=False, outer=(), seen="the front above the garden", over=.03)
    # at the corner of the avenue
    caramel, mocha, fence = "#c39a70", "#6d5650", "#dcd6c8"
    b = saddle(0, 9.6, 0, 3.9, 8.0, 8.75, 11.4, 8.5, 8.0, caramel, mocha, .75, (.5, .9)) + seams(-.5, 10.5, -.75, 3.9, 8.24, 11.4, "#5d4842", .45) + windows([(4.8, .95, 6.05, 7.55, 1), (4.7, .95, 3.4, 4.75, 1)], "#7a4a3c") + [slab(5.5, 6.3, 3.6, 4.4, 11.0, 13.2, "#a58a72", pattern="brick"), slab(5.4, 6.4, 3.5, 4.5, 13.2, 13.35, "#6d5a50"), slab(5.55, 5.65, -.1, 0, 0, 8.4, mocha), slab(-.03, .08, -.1, 0, 0, 8.4, mocha)]
    R = side(9.6, 4.5)
    b += window_on(R, 1.0, .9, 6.0, 7.5, "#7a4a3c", across=1) + window_on(R, 1.0, .9, 3.3, 4.7, "#7a4a3c", across=1) + window_on(R, 3.1, 1.3, 5.6, 7.6, "#7a4a3c") + window_on(R, 3.1, 1.3, 2.9, 4.8, "#7a4a3c") + [q for y in (2.7, 5.4) for q in (slab(9.6, 10.9, 1.9, 4.45, y - .17, y, "#d5cbb5"), *grid(((10.86, 1.9), (10.86, 4.45)), 0, 2.55, y, .95, "iron", "#4a3a34"), *fins(9.65, 10.86, 1.95, y, .95, "iron", "#4a3a34"))]
    b += [q for t in (-4.6, -1.8, 1.0, 3.8, 6.8, 9.8, 12.6) for q in (slab(t - .26, t + .26, -5.3, -4.78, 0, 1.45, fence, pattern="brick"), slab(t - .33, t + .33, -5.37, -4.71, 1.45, 1.56, "#a5a093"))] + [q for a, z in ((-4.3, -2.1), (-1.5, .7), (1.3, 3.5), (4.1, 6.5), (7.1, 9.5), (10.1, 12.3)) for q in lane((a, -5.04), (z, -5.04), "iron", "#2b2a2c", None, (fence, .35), 1.3, 3)]
    b += [q for k in range(9) for q in cypress(-4.4 + 1.9 * k, -3.4, 2.2, 2.7 + .35 * (k % 3), ("#4f6f30", "#5a7c38", "#44622a"))] + [q for k in range(6) for q in cypress(13.0, -1.6 + 1.9 * k, 2.2, 2.7 + .35 * (k % 3), ("#4f6f30", "#5a7c38", "#44622a"))] + clump(-6.6, -3.0, 3.4, 2.2, "#5f7f3a", "#6d8c44")
    ce("439610215", "Karmelowy dom na rogu alei za tujami, ul. Czereśniowa", "a tall caramel-coloured house at the corner of the avenue, almost blind to Czeresniowa: two narrow brown windows one above the other, a brown sheet roof and a stout chimney; balconies and more windows look to the avenue; thujas all round behind black iron and pale piers.",
       [22.9615170, 53.8510934], 10.9, 8.1, colors(caramel, mocha, "#7a4a3c", "#a5835f", chimney="#a58a72"), 8.0, [flat([.2, 9.4, .2, 7.9], caramel, 8.02)], b, party=False, low=[(9.62, 12, 4.4, 9, 7.6)], outer=(), seen="the front and part of the side to the avenue", over=.03)


DATES.update({
    "198905442": (2003, 2010, "house under hipped black roofs"),
    "198905415": (2005, 2012, "house with a gabled bay over its porch"),
    "198905437": (1975, 1995, "outbuilding with a lean roof"),
    "198905430": (2008, 2018, "small house of red logs"),
    "1034202756": (2016, 2021, "house with a gabled porch and a timber garage"),
})


def czeresniowa_far(street):
    """Beyond Jagodowa: no. 58 in July 2012, the rest in October 2023."""
    old, late = street("ulica Czereśniowa", "2012-07"), street("ulica Czereśniowa", "2023-10")
    # 58
    biscuit, slate, nut = "#cdc6b5", "#2f343a", "#7a4a34"
    b = villa(0, 13.9, 0, 12.4, 3.35, 7.6, slate, over=.7) + villa(9.0, 21.0, 2.0, 10.1, 3.3, 6.25, slate, over=.7) + hipblocks(3.0, 9.0, -.0, 9.0, 3.4, 5.5, slate, .7) + windows([(5.0, 1.6, 1.2, 2.7, 2), (10.8, 1.3, .3, 2.7, 2), (1.8, 1.2, 1.3, 2.6, 2)], nut) + windows([(14.7, .75, 1.5, 2.7, 1)], nut, 2.0)
    b += [slab(16.6, 19.2, 1.94, 2.0, .05, 2.6, "#33302e"), slab(16.4, 16.6, 1.92, 2.0, 0, 2.75, "#dcd8cc"), slab(19.2, 19.4, 1.92, 2.0, 0, 2.75, "#dcd8cc"), slab(16.4, 19.4, 1.92, 2.0, 2.6, 2.75, "#dcd8cc"), slab(19.9, 20.5, 1.94, 2.0, 1.7, 2.1, "#a5a06a"), slab(12.2, 12.32, -.15, -.02, 0, 3.0, slate), slab(20.9, 21.0, 1.8, 1.92, 0, 3.0, slate)]
    b += tiled(8.0, 8.0, 2.6, 5.16, 6.2, 7.6, 1, "#d5dde0") + tiled(14.0, 14.0, 3.4, 4.45, 6.05, 6.25, 1, "#d5dde0") + solar(15.6, 18.2, 3.4, 5.2, 4.5, 5.77, 2, 1, "#5a6068") + [slab(9.3, 9.9, 5.6, 6.2, 6.8, 8.5, "#c9a86a", pattern="brick"), slab(9.2, 10.0, 5.5, 6.3, 8.5, 9.4, "#3a4048"), slab(16.4, 17.1, 5.8, 6.4, 5.9, 7.2, "#c9a86a", pattern="brick"), slab(16.3, 17.2, 5.7, 6.5, 7.2, 8.0, "#3a4048")]
    ink = "#222427"
    b += [q for a, z, base in ((-6.0, 5.0, 1), (5.0, 12.6, 1), (13.0, 21.6, 0), (22.0, 34.0, 1)) for d in [-9.4 if a < 22 else -8.5] for q in lane((a, d), (z, d), "iron", ink, ink, ("#a5a299", .3) if base else None, 1.35, 3.4, wide=.16)]
    b += [q for t, d, w, y, c, e in ((-1.0, -3.0, 3.0, 2.3, "#b5a58a", "#a59a74"), (4.0, -2.4, 3.4, 2.6, "#b5a58a", "#c5b594"), (12.6, -2.6, 2.4, 1.9, "#4d2f3c", "#5f7a3c"), (15.0, -1.8, 2.2, 1.4, "#6d8c3c", "#c8783c"), (10.2, -5.4, 2.4, 1.1, "#d8883c", "#6d8c3c"), (7.6, -5.0, 2.2, 1.2, "#c8b04c", "#6d8c3c")) for q in clump(t, d, w, y, c, e)]
    b += [q for t in (25.0, 28.5) for q in (slab(t, t + .1, -4.0, -3.9, 0, 2.1, "#8a6a48"), slab(t + 2.0, t + 2.1, -4.0, -3.9, 0, 2.1, "#8a6a48"))] + [slab(25.0, 30.6, -4.0, -3.9, 2.05, 2.15, "#8a6a48"), slab(24.6, 27.6, -6.6, -5.2, 0, .25, "#c07a48"), pitch(25.0, .2, 27.4, 1.6, -5.0, -4.5, "#4a7ab5", .06)]
    old("198905442", "Niski dom pod czarnymi kopertowymi dachami, ul. Czereśniowa 58", "a low sprawling house under black hipped roofs of different heights, brown windows, a deep garage open in the picture, two solar collectors and yellow brick chimneys with dark cowls; ornamental grasses and dahlias, a slide and a sandpit behind black iron.",
        [22.9582677, 53.8524072], 21.0, 12.4, colors(biscuit, slate, nut, "#a59f90", chimney="#c9a86a"), 3.1, [flat([.2, 13.7, .2, 12.2], biscuit, 3.12), flat([13.8, 20.8, 2.2, 9.9], biscuit, 3.12)], b, party=False, outer=(), seen="the front and the right side", over=.03)
    # 64
    milk, lemon, brickred, honey, tawny = "#f0eee6", "#e8d9a0", "#c4553a", "#b5703c", "#7a4a34"
    b = saddle(0, 13.7, 0, 4.7, 9.7, 4.25, 8.35, 3.75, 3.6, lemon, brickred, .5, (1.1, .9)) + [sheet(-1.1, 14.6, .42 * k - .45, .42 * k - .41, 3.92 + .366 * k, 3.96 + .366 * k, "#ad4830", over=0, thick=.16) for k in range(1, 12)] + prow((7.2, 7.95), (6.1, 6.1), (5.35, 9.05), [(5.35, 9.05, -.9, milk)], 4.4, brickred, honey, low=3.75, over=.65, out=.7, back=0, verge=honey)
    b += [slab(5.35, 5.75, -.9, .3, 0, 3.9, milk), slab(8.65, 9.05, -.9, .3, 0, 3.9, milk), body([(5.75, 3.55), (8.65, 3.55), (8.65, 3.95), (5.75, 3.95)], -.9, .3, milk), face(((0, -.89), (30, -.89)), [(5.75, 3.2), (6.3, 3.55), (5.75, 3.55)], milk, out=.02), face(((0, -.89), (30, -.89)), [(8.65, 3.2), (8.65, 3.55), (8.1, 3.55)], milk, out=.02), slab(5.35, 9.05, -1.6, .3, 0, .4, "#a5503c"), slab(5.0, 9.4, -2.0, -1.6, 0, .2, "#a5503c")]
    b += rubble(((5.75, .28), (8.65, .28)), 0, 2.9, .4, 3.5, "#c5b594", ("#d0c2a4", "#b8a684", "#dccfb4"), .32, .02) + [slab(6.65, 7.75, .16, .24, .4, 2.95, honey), slab(6.85, 7.55, .13, .16, 1.0, 2.7, "#c88448")] + windows([(7.2, 1.5, 4.0, 6.1, 2)], honey, -.9)
    b += [on(((6.0, -1.55), (8.4, -1.55)), .2 * k, .2 * k + .025, 4.0, 4.95, "#8a5a44", out=.02, near=-.005) for k in range(13)] + [slab(6.0, 8.4, -1.58, -1.53, y, y + .05, "#8a5a44") for y in (4.1, 4.9)] + [slab(t, t + .03, -1.55, -.9, 4.88, 4.93, "#8a5a44") for t in (6.0, 8.37)] + [slab(5.9, 8.5, -1.6, -.9, 3.82, 4.0, milk)]
    b += windows([(3.5, 2.1, 1.75, 3.1, 3)], honey) + [slab(0, 4.9, -.012, 0, 0, 3.0, milk), slab(9.6, 11.9, -.05, 0, .05, 3.0, "#b5623c"), *(slab(9.6, 11.9, -.06, -.05, .3 + .3 * k, .32 + .3 * k, "#9a5030") for k in range(9)), slab(10.6, 10.9, -.15, 0, 3.25, 3.5, "#4a4038")] + [slab(t, t + .12, -.5, 0, 3.2, 3.5, honey) for t in (9.3, 12.2)]
    b += solar(-.6, 3.6, 1.7, 3.6, 5.95, 7.6, 5, 2) + solar(9.6, 13.4, .4, 1.6, 4.8, 5.85, 5, 1) + solar(11.0, 13.4, 1.65, 2.8, 5.9, 6.9, 3, 1) + solar(9.8, 12.2, 3.6, 4.5, 7.6, 8.38, 2, 1, "#4d6a85") + tiled(4.0, 4.0, 1.5, 5.56, 4.7, 8.35, 1, "#dfe5e8") + tiled(9.9, 9.9, 1.8, 5.82, 4.7, 8.35, 1, "#dfe5e8") + [slab(4.0, 4.5, 5.0, 5.5, 7.8, 9.0, "#a5503c", pattern="brick")]
    b += [pitch(13.7, 3.5, 17.2, 2.9, -1.4, 6.0, tawny, .1), *(slab(16.6, 16.75, d, d + .15, 0, 2.95, tawny) for d in (-1.2, 1.0, 3.2, 5.6)), *(slab(13.8, 17.0, d, d + .1, 2.75, 2.9, tawny) for d in (-1.2, 1.0, 3.2, 5.6))] + [slab(1.6, 3.4, -1.0, -.55, .4, .5, "#6d8a5c"), slab(1.6, 3.4, -.6, -.52, .5, 1.0, "#6d8a5c")]
    marble = "#b9bcc0"
    b += lift([q for a, z in ((2.2, 3.4), (4.8, 7.6), (13.0, 15.0), (-1.6, -.6)) for q in (slab(a, z, -5.6, -5.0, 0, 1.75, marble), slab(a, z, -5.62, -5.6, .43, .45, "#8a8d92"), slab(a, z, -5.62, -5.6, .87, .89, "#8a8d92"), slab(a, z, -5.62, -5.6, 1.31, 1.33, "#8a8d92"), slab(a - .06, z + .06, -5.66, -4.94, 1.75, 1.83, "#d5d6d8"))] + [slab(5.4, 6.8, -5.64, -5.62, 1.2, 1.5, "#5a5c60")], -.45)
    b += clump(8.4, -3.0, 1.8, 2.0, "#7a9a4c", "#c06a5a") + clump(3.0, -3.0, 2.6, .5, "#93a585", "#a5b594") + net((19.0, -5.0), (19.4, 7.0), "#7a6a58", high=1.2, gap=2.4) + clump(18.2, -.6, 3.0, 1.3, "#6d9040", "#7fa04a") + tree(-2.4, .6, 3.0, .8, 3.8, ("#7a8a44", "#9a6a44", "#6d8040"))
    late("198905415", "Dom z wystawką nad łukowym podcieniem i marmurowymi murkami, ul. Czereśniowa 64", "a cream and lemon house under orange-red tiles loaded with solar panels: a white bay under its own steep gable, with a bulging wrought balcony, stands over an arched porch lined with sandstone and red steps; an orange garage door, a pergola at the side, three walls of veined grey marble at the pavement.",
         [22.9571300, 53.8527210], 13.7, 9.7, colors(lemon, brickred, honey, "#c5b594", chimney="#a5503c"), 3.6, [flat([.2, 13.5, .4, 9.5], lemon, 3.62)], b, party=False, low=[(5.76, 8.64, -1, .3, .05)], outer=(), seen="the front", over=.03)
    # the outbuilding of the next plot
    chalky, rusty, redboard = "#e8e6e0", "#8f4a34", "#8a4a40"
    b = [wedge(0, 7, 6.0, 22.4, 2.0, 4.5, 3.75, chalky, axis="t"), sheet(-.1, 7.2, 5.8, 22.6, 4.52, 3.75, "#a5523c", axis="t", over=0), *windows([(2.9, .85, 3.0, 3.75, 2)], "#4a3a34", 6.0)] + [wedge(0, 7, 0, 6.0, 0, 1.85, 2.2, redboard), sheet(-.1, 7.2, -.35, 6.0, 1.9, 2.6, rusty, over=0, thick=.08), slab(.0, 7.0, -.03, 0, 0, 1.85, redboard, pattern="timber_upright"), slab(5.6, 5.72, 1.4, 1.52, 2.0, 3.7, "#b5b8ba")]
    b += [slab(2.6, 4.0, -1.0, -.5, .16 * k, .16 * k + .1, "#b59a74") for k in range(8)] + [face(((.3, -.6), (2.3, -.9)), [(0, 0), (2.0, 0), (1.9, 1.6), (.1, 1.75)], "#dcd9d0", out=.05)] + net((-.6, -5.6), (9.0, -5.8), "#2f6a4a", high=1.3, gap=2.6) + [slab(6.6, 6.7, -4.0, -3.9, 0, 2.2, "#8a4a38"), slab(9.6, 9.7, -4.0, -3.9, 0, 2.2, "#8a4a38"), slab(6.6, 9.7, -4.0, -3.9, 2.1, 2.2, "#8a4a38")] + [q for t, d in ((-3.4, 1.0), (-4.2, -2.4), (-3.0, 5.0)) for q in tree(t, d, 4.4, .3, 5.4, ("#8a9a5c", "#7a8c4c", "#9aa86c"))]
    late("198905437", "Białe zabudowania z blaszaną szopą, ul. Czereśniowa", "a white outbuilding under a lean roof with one window, before it a low shed of red-brown sheet and boards under rust, pallets and old doors leaning against it; green mesh along the pavement.",
         [22.9566306, 53.8528343], 7.0, 22.4, colors(chalky, "#a5523c", "#4a3a34", "#a5a199", chimney="#b5b8ba"), 2.0, [flat([.1, 6.9, 6.2, 22.2], chalky, 2.02)], b, party=False, low=[(-1, 8, -1, 5.98, .05)], outer=(), seen="the front", over=.03)
    # 70
    brickdust, bark, logs = "#b5523c", "#5f3a34", "#a5452f"
    b = saddle(0, 8.4, 0, 3.4, 6.6, 3.75, 7.35, 3.9, 3.2, brickdust, bark, .5, (.35, .35)) + [sheet(-.35, 8.75, .4 * k - .45, .4 * k - .41, 3.32 + .424 * k, 3.36 + .424 * k, "#52312c", over=0, thick=.15) for k in range(1, 9)] + [q for line, long in ((((0, 0), (8.4, 0)), 8.4), (left(6.6), 6.6), (side(8.4, 6.6), 6.6)) for k in range(17) for q in [on(line, 0, long, .3 + .2 * k, .32 + .2 * k, logs, out=.014)]]
    b += windows([(7.0, 1.25, 1.55, 2.95, 2)], WHITE, -.05) + [slab(6.25, 7.75, -.05, 0, 1.4, 3.1, bark), slab(0, .12, -.06, 0, 0, 3.7, bark), slab(8.28, 8.4, -.06, 0, 0, 3.7, bark), slab(-.4, 8.8, -.62, -.5, 3.1, 3.24, "#7a4038"), slab(.8, 1.0, 3.0, 3.2, 6.9, 7.8, "#33302e"), slab(7.4, 7.6, 3.0, 3.2, 6.9, 7.8, "#33302e")]
    b += [q for s in (1.8, 4.6) for q in window_on(side(8.4, 6.6), s, .95, 1.5, 2.8, WHITE)] + window_on(left(6.6), 3.3, 1.0, 1.5, 2.8, WHITE)
    line, long = ((-6.4, -3.9), (13.6, -4.6)), 20.0
    b += [face(line, [(.21 * k, .3), (.21 * k + .185, .3), (.21 * k + .185, 1.85), (.21 * k + .09, 1.97), (.21 * k, 1.85)], ("#b5603a", "#a85632", "#bd6a42")[(k * 5) % 3], out=.02, near=-.01) for k in range(95)] + [on(line, 0, long, 0, .3, "#cfcac0", out=.12, near=-.12), on(line, 0, long, .6, .7, "#8a4a30", out=-.02, near=-.07), on(line, 0, long, 1.5, 1.6, "#8a4a30", out=-.02, near=-.07)]
    b += [q for k, y in enumerate((3.2, 2.4, 3.0, 2.2, 2.7, 3.4, 3.3, 2.9, 2.8, 2.9, 2.0, 2.1, 2.5, 3.0, 3.2, 3.5)) for q in cypress(-5.0 + 1.15 * k, -2.6 - .035 * k, .85, y, ("#5f9034", "#6d9c40", "#527f2c"))]
    late("198905430", "Czerwony domek z bali za rudym płotem, ul. Czereśniowa 70", "a small house of level logs painted brick red under brown tiles, one white window in a broad brown case; a row of slim thujas looks over a tall solid fence of orange-brown boards on a concrete base.",
         [22.9562499, 53.8529272], 8.4, 6.6, colors(brickdust, bark, WHITE, "#8a8a86", chimney="#33302e"), 3.2, [flat([.2, 8.2, .2, 6.4], brickdust, 3.22)], b, party=False, outer=(), walls="timber", seen="the front above the fence", over=.03)
    # the house at the end of the pavement
    peachy, graphite, auburn = "#dcc6ac", "#4a565c", "#8a4f30"
    b = saddle(0, 14.1, 0, 5.3, 10.7, 3.75, 8.4, 3.65, 3.1, peachy, graphite, .5, (.5, .4)) + [sheet(-.5, 14.5, .4 * k - .42, .4 * k - .38, 3.42 + .351 * k, 3.46 + .351 * k, "#3f4a50", over=0, thick=.16) for k in range(1, 14)]
    b += windows([(1.7, 1.75, 1.45, 2.95, 2)], auburn) + [slab(5.4, 6.5, -.05, 0, .25, 2.75, auburn), slab(5.65, 6.25, -.07, -.05, 1.2, 2.5, "#5a3a28")] + windows([(9.4, 1.8, .25, 2.75, 2)], auburn) + [slab(7.2, 7.4, -.1, 0, 0, 3.4, graphite), slab(-.05, .08, -.1, 0, 0, 3.4, graphite), slab(13.95, 14.08, -.1, 0, 0, 3.4, graphite)]
    b += [pitch(4.1, 2.75, 5.95, 4.2, -1.75, .6, graphite, .12), pitch(5.95, 4.2, 7.8, 2.75, -1.75, .6, graphite, .12), pitch(4.2, 2.62, 5.95, 4.05, -1.8, -1.74, auburn, .16), pitch(5.95, 4.05, 7.7, 2.62, -1.8, -1.74, auburn, .16)] + [face(((t, 0), (t, -1.6)), [(0, 1.7), (.15, 1.7), (1.5, 2.65), (1.5, 2.85), (0, 2.0)], auburn, out=.12) for t in (4.6, 7.15)] + [slab(4.5, 7.4, -1.6, 0, 0, .22, "#a5503c"), slab(8.2, 10.6, -1.2, 0, 0, .2, "#a5503c"), *pots(7.7, 8.2, -.6, .2, 1, "#c8604c", "#6d8c44")]
    b += tiled(2.4, 2.4, 2.2, 5.68, 5.3, 8.4, 1, "#7f93a0") + tiled(10.4, 10.4, 1.6, 5.15, 5.3, 8.4, 1, "#cfd8dc") + solar(8.6, 14.0, 3.6, 4.9, 7.05, 8.2, 6, 1) + solar(11.6, 14.0, .8, 3.5, 4.6, 6.95, 3, 2) + [slab(.8, 1.0, 4.2, 4.4, 7.4, 8.4, "#33383c"), slab(5.6, 5.8, 4.8, 5.0, 8.0, 9.1, "#33383c")]
    b += [slab(14.3, 20.4, 2.4, 8.6, 0, 2.75, "#a5643c", pattern="timber"), sheet(14.1, 20.8, 2.0, 8.9, 2.85, 2.7, "#5a3a2c", over=0), *(slab(a, a + 2.5, 2.34, 2.4, .05, 2.3, "#8a4f2c") for a in (14.7, 17.5)), *(slab(a, a + 2.5, 2.33, 2.34, .3 + .28 * k, .32 + .28 * k, "#6d3f24") for a in (14.7, 17.5) for k in range(7))]
    b += spruce(6.8, -3.4, 2.0, 2.9, "#7a938c") + net((-.8, -5.6), (-1.0, 4.0), "#8a8f92", high=1.2, gap=2.4) + [slab(-6.6, -1.6, -.4, 5.0, 2.7, 2.8, "#4f7a54"), *(slab(t, t + .12, d, d + .12, 0, 2.7, "#a5703c") for t in (-6.5, -1.8) for d in (-.3, 2.2, 4.8)), *(slab(-6.4, -1.8, 4.7, 4.76, .2 + .3 * k, .4 + .3 * k, "#b5804c") for k in range(8)), slab(-5.4, -3.4, 1.0, 3.4, 0, 1.6, "#a5805a")]
    late("1034202756", "Brzoskwiniowy dom z daszkiem na zastrzałach, ul. Czereśniowa", "a new peach-coloured house under graphite tiles with solar panels, its entrance beneath a little gable on carved brown struts, brown windows; at the right a garage clad in orange boards under a flat roof, at the left a green-roofed open shed stacked with firewood; a young blue spruce on an open lawn.",
         [22.9559661, 53.8528680], 14.1, 10.7, colors(peachy, graphite, auburn, "#a5988a", chimney="#33383c"), 3.1, [flat([.2, 13.9, .2, 10.5], peachy, 3.12)], b, party=False, outer=(), seen="the front", over=.03)
