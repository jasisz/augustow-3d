"""Buildings that took their look from the generic recipe, read off Street View (round seventeen): the western arm of Wrzosowa, both
sides of Porzeczkowa and Słoneczna and what follows. Porzeczkowa was photographed only once, in July 2012, so its houses carry that
date and may have been finished or repainted since; their shapes were checked against the GUGiK survey of 2025. Every house was looked
at and carries its own colours, windows, balustrades, stairs, garages and fence. The plans from the map, the eaves, ridges and slopes of
the gables from the GUGiK surface model; places along the fronts were read off the panoramas from the camera's own position, scaled by
the mapped corners. Walls that were not seen are guessed and say so. Decoration stands at least a centimetre off the wall behind it.

A half of a pair is written as if its party wall stood on the left (t = 0) and mirrored where it stands on the right."""
from math import cos, sin

from market import dates as _dates
from market import foliage, rail
from schematy8 import WHITE, arch, pane, slab
from schematy11 import on, window_on
from schematy12 import colors, flat, gate, sheet, unlined, wedge
from schematy13 import face, posts
from schematy14 import gable, holes
from schematy15 import (MONTHS, SLAB, body, deck, envelope, fins, flight, front_gable, par, pitch, rubble, steps, streets, windows)
from schematy16 import dish, halfhip, hipped, lane, pots, shrub, side, spruce, tent, thujas

MONTHS.update({"2012-07": "July 2012", "2023-10": "October 2023"})
KOPERTA = "half of a pair, the \"envelope\" design with a tall lopsided gable over the loggias"
KOSTKA = "half of a pair of plain cubes of three storeys"
DATES = {
    "1298851861": (2020, 2025, "new house still being finished in 2024"),
    "439609753": (1985, 1996, "end house of a terrace"),
    "439609692": (1995, 2008, "low house under a half-hipped gable"),
    "439609729": (1985, 1998, "narrow house with a steep central gable"),
    "439609586": (1985, 1998, "narrow house with a steep central gable"),
    "439610379": (1980, 1995, "house with a tall gable to the street"),
    "439610018": (1978, 1994, KOSTKA),
    "439610505": (1978, 1994, KOSTKA),
    "439609967": (1985, 1998, "half of a pair never finished"),
    "439610287": (1978, 1994, KOPERTA),
    "439610105": (1978, 1994, KOSTKA),
    "439610093": (1978, 1994, KOSTKA),
    "439610347": (1978, 1994, KOSTKA),
    "439610541": (1980, 1994, "half of a pair under a gable of its own"),
    "439610261": (1988, 2002, "tall house under one gable with three loggias"),
    "439610162": (1978, 1994, KOSTKA),
    "439609657": (1985, 1998, "half of a pair never finished"),
    "439610371": (1978, 1994, KOPERTA),
    "439610190": (1982, 1998, "half of a pair left in bare blocks"),
    "439610241": (1978, 1994, KOSTKA),
    "439609665": (1978, 1994, KOSTKA),
    "439610222": (1978, 1994, KOSTKA),
    "439610445": (1978, 1994, KOSTKA),
    "439610104": (1978, 1994, KOSTKA),
    "439610528": (1985, 1998, "half of a pair with a broken gable, left in bare blocks"),
    "439610365": (1978, 1994, KOPERTA),
    "439610029": (1990, 2004, "half of a pair clad in boards under a crossed roof"),
    "439610088": (1990, 2004, "half of a pair clad in boards under a crossed roof"),
    "439610377": (1982, 1998, "half of a pair left in bare blocks"),
    "439610167": (1978, 1994, KOPERTA),
    "439609642": (1980, 1995, "half of a pair under one low gable"),
    "439609668": (1980, 1995, "half of a pair under one low gable"),
    "439609588": (1978, 1994, KOSTKA),
    "439609634": (1978, 1994, KOSTKA),
    "439609829": (1978, 1994, KOSTKA),
    "439610526": (1978, 1994, KOSTKA),
    "439610232": (1978, 1994, KOPERTA),
    "439610293": (1978, 1994, KOPERTA),
    "439609859": (1993, 2003, "villa under a tiled roof with a bay window"),
    "439610231": (1982, 1996, "tall house under one gable, clad in siding"),
    "439609699": (1950, 1968, "single-storey house with a glazed veranda"),
    "440236363": (1945, 1965, "single-storey house with a glazed veranda, clad later"),
    "1106005652": (1978, 1994, KOPERTA),
    "1106005629": (1978, 1994, KOPERTA),
    "439610322": (1978, 1994, KOPERTA),
    "439610531": (1978, 1994, KOPERTA),
    "439610217": (1978, 1994, KOPERTA),
    "439610268": (1978, 1994, KOPERTA),
    "439609687": (1975, 1990, "detached house under a hipped roof"),
    "439610492": (1955, 1985, "timber house with a gabled wing, repainted"),
    "439610327": (1980, 1994, "half of a pair under a stepped low gable"),
    "439610359": (1980, 1994, "half of a pair under a stepped low gable"),
    "246273161": (1970, 1985, "two-storey villa under a low hip"),
    "246273163": (1970, 1985, "two-storey cube with a timbered balcony added later"),
    "246273165": (1970, 1985, "two-storey villa under a low hip"),
    "246273182": (1970, 1985, "two-storey cube, made over recently"),
    "246273164": (1990, 2005, "villa of yellow face brick"),
    "246273170": (1988, 2005, "house with a steep gable under tiles"),
    "246273172": (1970, 1988, "two-storey house with a glazed upper veranda"),
    "246273176": (1970, 1985, "two-storey cube with a terrace"),
    "440236533": (1960, 1985, "low building under one slanting roof"),
    "439609706": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609785": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609771": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609787": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609761": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609658": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609626": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609562": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609720": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
}

SIDES = {"246273161": ("left",), "246273165": ("left",), "246273176": ("right",)}   # the others: both


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def clump(t, d, wide, high, color="#6d8a3c", top=None, base=0.0):
    """A bush close to the street: several lumps of different sizes instead of one big one."""
    top = top or color
    spots = ((-.27, .02, .52, .78), (.24, -.08, .56, .9), (-.02, .16, .6, 1.0), (-.08, -.2, .46, .55), (.36, .14, .36, .6), (-.4, -.14, .32, .46), (.12, -.26, .34, .4))
    if wide > 2.9:                                                            # the wide ones in more and smaller lumps
        spots = tuple((.36 * f * cos(k * 2.39996), .3 * f * sin(k * 2.39996), .3 + .04 * (k * 3 % 4), 1.0 - .5 * f * f - .06 * (k % 3)) for k in range(16) for f in [((k + .5) / 16) ** .5])
    return [shrub(round(t + a * wide, 3), round(d + b * wide, 3), round(wide * w, 3), round(high * h, 3), (color, top)[k % 2], (top, color)[k % 2], base) for k, (a, b, w, h) in enumerate(spots)]


def tree(t, d, wide, y0, y1, colors_=("#5f8038", "#6d9044", "#557534"), trunk="#6d5a48"):
    """A round-headed tree: a trunk and a crown of lumps between y0 and y1, the more of them the wider it is."""
    h, n, w = y1 - y0, *((9, .56) if wide < 3.4 else (15, .46) if wide < 5.6 else (26, .36))
    out = [slab(t - .1, t + .1, d - .1, d + .1, 0, y0 + h * .4, trunk)]
    for k in range(n):                                                        # spread evenly over an egg, turning by the golden angle
        up = 1 - 2 * (k + .5) / n
        r, a, s = (1 - up * up) ** .5 * wide * (1 - w) / 2, k * 2.39996, wide * w * (.9 + .2 * (k * 7 % 5) / 4)
        x, z, y, hh = t + r * cos(a), d + r * sin(a), y0 + h * w / 2 + (up + 1) / 2 * h * (1 - w), h * w * .62
        out.append(dict(rect_m=[round(v, 3) for v in (x - s / 2, x + s / 2, z - s / 2, z + s / 2)], from_m=round(max(y0, y - hh), 3), to_m=round(min(y1, y + hh), 3), shape="bush", color=colors_[k % 3], top=colors_[(k + 1) % 3]))
    return out


def tri_dormer(t, d, y, wide, high, deep, trim, glass="#5d6d7a"):
    """A little pointed dormer: a glazed triangle under two steep slopes."""
    a, z = t - wide / 2, t + wide / 2
    return [body([(a, y), (z, y), (t, y + high)], d, d + deep, trim), face(((0, d), (30, d)), [(a + .16, y + .08), (z - .16, y + .08), (t, y + high - .22)], glass, out=.03),
            pitch(a - .12, y - .12, t, y + high, d - .12, d + deep, trim, .08), pitch(t, y + high, z + .12, y - .12, d - .12, d + deep, trim, .08)]


def kop(put, way, name, what, anchor, w, D, tm, df, eave, ridge, wall, roof, frame, b, *, main=None, d0=0.0, ww=None, peak=None, foot=None, annex=(), bump=.05, over=.35, pattern=None, front=None, plinth_color=None,
        chimney="#8a5a4a", side_color=None, hip=False, **more):
    """Half of a pair written from its party wall: a plain bay up to tm and beside it a wing whose front stands back to df over loggias.
    `peak` = (apex, slope, foot, toe, out, soffit, verge) puts the steep lopsided gable over the wing, without it the bay's roof runs on.
    `main` is the depth of the house itself, `annex` what the map adds behind it (t0, t1, height), `ww` the width without a side landing."""
    main, ww = main or D, ww or w
    low, parts, blocks = [], [], []
    if peak:
        apex, slope, inner, toe, out, soffit, verge = peak
        blocks, lw = envelope(ww, main, tm, apex, slope, inner, df, toe, out, wall, roof, soffit, verge=verge, ground=foot)
        if pattern:
            blocks = [dict(q, pattern=pattern) if q["color"] == wall else q for q in blocks]
        low += [(tm, w + 2, -1, df, .05)] if df > .02 else []
        low += [(tm, ww if ww < w else w + 2, max(df, -1 if df <= .02 else df), main + .02, lw)]
        parts = [par(0, tm + .3, d0, main, eave, ridge, roof, wall)]
    else:
        low += [(tm, w + 2, -1, df, .05)] if df > .02 else []
        parts = [flat([.1, ww - .1, d0 + .1, main - .1], roof, eave + .02)] if hip else [par(0, ww, d0, main, eave, ridge, roof, side_color or wall, (0, over))]
        blocks = halfhip(ww, main, eave, ridge, roof, "right", d0) + [face(((0, main), (0, d0)), [(0, eave - .1), (main - d0, eave - .1), ((main - d0) / 2, ridge + .02)], wall, out=0, near=-.12)] if hip else []
    if ww < w:
        low.append((ww, w + 2, df, main + .02, bump))
    if front is not None:                                                     # a garage standing before the main wall
        low.append((-1, front[0], -1, d0, front[1]))
        if front[0] < tm:
            low.append((front[0], tm, -1, d0, .05))
    elif d0 > .02:
        low.append((-1, tm, -1, d0, .05))
    if main < D - .05:
        at = -1
        for t0, t1, h in annex:
            if t0 > at + .05:
                low.append((at, t0, main + .02, D + 1, .05))
            low.append((t0, t1, main + .02, D + 1, h))
            at = t1
        if at < w:
            low.append((at, w + 2, main + .02, D + 1, .05))
    if (ww < w or side_color) and more.get("outer"):
        blocks += free_side(ww, main, more.pop("outer"), frame)
        more["outer"] = ()
    cols = colors(wall, roof, frame, plinth_color or (foot[1] if foot else "#8f8a82"), chimney=chimney, **(dict(side=side_color) if side_color else {}))
    put(way, name, what, anchor, w, D, cols, eave, parts, blocks + b, low=low, ground=foot, **dict(dict(over=over, **(dict(walls=pattern) if pattern else {})), **more))


def free_side(ww, depth, spec, frame):
    """The windows of the free wall where the outline reaches further than the house: drawn on the wall itself."""
    return [p for a in spec for p in window_on(((ww, 0), (ww, depth)), a[0], a[1], a[2], a[2] + a[3], a[4] if len(a) > 4 else frame, across=1 if a[1] < 1.05 else 2)]


def loggias(t0, t1, df, levels, kind, color, edge=SLAB, high=.95, pier=None, out=-.08, wall=None):
    """The floors of the loggias at `levels` with their balustrades, and the corner pier (width, colour, top)."""
    b = [p for y in levels for p in deck(t0 + .015, t1 - .015, y, out, df - .002, kind, color, edge, high)]
    if pier:
        b += [slab(t1 - pier[0], t1 - .003, .034, pier[0] + .034, pier[3] if len(pier) > 3 else 0, pier[2], pier[1])]
    return b


def entries(h):
    out = []
    street = streets(out, DATES)
    wrzosowa(street)
    porzeczkowa_east(street)
    porzeczkowa_west(street)
    sloneczna_east(street)
    sloneczna_west(street)
    legionow(street)
    wisniowa(street)


    for e in unlined(out):                                                    # the side walls seen in another colour than the front
        c, facades = e["params"]["colors"], e["params"]["facades"]
        if c.get("side", c["wall"]) != c["wall"]:
            for k in SIDES.get(e["target"].rsplit("-", 1)[1], ("left", "right")):
                facades[k] = dict(facades.get(k) or {}, plain=True, color=c["side"])
    return out


def wrzosowa(street):
    au = street("ulica Wrzosowa")
    # the house still being built on the corner of Śliwkowa
    coat, block, graph, oak = "#5d6064", "#d9d4c6", "#43484e", "#b07848"
    b = [slab(0, 4.6, 1.08, 1.1, .3, 3.62, block)] + gate(2.05, 3.6, 2.75, oak, d=1.05) + gate(4.85, .75, 2.7, "#8a5a38", d=1.04) + windows([(6.7, .8, 2.3, 3.25, 1), (8.45, .8, 2.3, 3.25, 1), (15.4, 1.6, 1.9, 3.2, 2)], oak, 0) + [slab(9.35, 13.2, -.03, 0, .1, 3.9, block), slab(9.95, 12.55, -.05, -.025, .1, 3.3, "#6d6a64"), slab(10.6, 11.6, -.07, -.045, .1, 2.6, "#8a5a38"), slab(9.35, 13.2, -.9, 0, 3.6, 3.85, block)]
    b += [slab(9.35, 9.75, -.9, -.5, .0, 3.6, block), slab(12.8, 13.2, -.9, -.5, .0, 3.6, block), body([(9.4, 3.85), (13.15, 3.85), (13.15, 6.3), (11.28, 7.65), (9.4, 6.3)], -.5, 5.0, block), pitch(8.8, 5.85, 11.28, 7.75, -1.3, 5.2, graph), pitch(11.28, 7.75, 13.75, 5.85, -1.3, 5.2, graph), pitch(8.8, 5.72, 11.28, 7.62, -1.36, -1.3, graph, .27), pitch(11.28, 7.62, 13.75, 5.72, -1.36, -1.3, graph, .27)] + windows([(11.0, 1.7, 4.0, 6.1, 2)], graph, -.5)
    b += [sheet(t, t + .8, 2.0, 3.2, 5.25, 6.2, "#5f7484", over=0, thick=.1) for t in (3.2, 5.6)] + [slab(-2.6 + 1.25 * k, -1.5 + 1.25 * k, -4.4, -3.3, .0, 1.15, "#a5a49e", pattern="brick") for k in range(4)] + [slab(13.2, 14.4, -3.6, -2.7, 0, 1.3, "#b5b2a8", pattern="brick"), slab(14.8, 17.4, -3.2, -2.4, 0, .5, "#9a9a94", pattern="timber")] + clump(18.6, 3.6, 3.4, 4.6, "#7d9440", "#93a650")
    au("1298851861", "Niedokończony dom z drewnianą bramą garażu, róg ul. Wrzosowej i Śliwkowej",
       "a new low house still being finished in 2024: walls in a dark grey base coat, the garage wing and the middle in bare pale blocks, a graphite tile-sheet roof of hipped slopes, over the entrance a gable with a tall window, timber-coloured garage door and frames; "
       "pallets of blocks and paving stand in the yard. The colours of the finished walls are not known.", [22.9540158, 53.8531726], 17.3, 9.2, colors(coat, graph, oak, "#8a8780", chimney="#5a5a5c"), 3.75, [hipped((0, 17.3, 0, 9.2), 3.75, 7.45, graph, coat)], b, party=False,
       outer=[(3.0, 1.4, 1.0, 1.4, oak)], rear=[(3.0, 1.4, 1.0, 1.4, oak), (8.0, 2.2, .3, 2.2, oak), (13.0, 1.6, 1.0, 1.4, oak)], facades=dict(left=holes((4.6, 1.2, 1.0, 1.3, oak))), over=.6)
    # the end of the terrace on Śliwkowa, its long blind side to Wrzosowa
    tan, olive, brick53, dark = "#a8937c", "#8f9468", "#7d4a40", "#4a3630"
    b = [body([(2.75, 3.0), (6.33, 3.0), (6.33, 8.2), (4.55, 10.4), (2.75, 8.6)], 0.02, 5.6, tan), slab(2.75, 3.2, .03, .5, 0, 3.0, tan), slab(5.9, 6.33, .03, .5, 0, 3.0, tan), pitch(2.35, 8.15, 4.55, 10.5, -.45, 6.4, brick53), pitch(4.55, 10.5, 6.8, 7.75, -.45, 6.4, brick53), pitch(2.35, 8.02, 4.55, 10.37, -.5, -.45, dark, .27), pitch(4.55, 10.37, 6.8, 7.62, -.5, -.45, dark, .27)] + windows([(1.4, 1.3, 6.2, 7.5, 2), (1.4, 1.3, 3.8, 5.1, 2)], WHITE, .7) + gate(1.5, 2.2, 2.3, dark, d=.7) + windows([(4.6, .9, 5.9, 7.1, 1), (4.6, .9, 3.6, 4.8, 1)], WHITE)
    F = side(6.35, 13.8)
    b += [on(F, 0, .55, .0, 8.1, olive, out=.02), on(F, 12.35, 13.75, 0, 8.1, olive, out=-.98, near=-1.0), on(F, 12.2, 12.38, 0, 8.4, tan, out=.0, near=-1.6)]
    for s, w_, y0, y1, fr in ((5.65, 1.05, 6.6, 7.9, WHITE), (5.65, 1.05, 3.95, 5.25, WHITE), (5.65, 1.05, 1.4, 2.7, dark)):
        b += window_on(F, s, w_, y0, y1, fr)
    b += [on(F, .2, 1.0, 2.2, 2.7, "#6d675c", out=.03), on(F, 12.9, 13.6, 2.6, 4.7, "#5d5248", out=-.96, near=-1.0)]
    G = side(9.7, 13.8)
    b += [on(G, -4 + .16 * k, -4 + .16 * k + .125, .3, 1.75, "#33343a", out=.02, near=-.015) for k in range(160)] + [on(G, -4, 21.7, y, y + .07, "#33343a", out=-.02, near=-.05) for y in (.5, 1.45)] + [on(G, -4.1 + 1.85 * k, -3.75 + 1.85 * k, .3, 1.78, "#c9c8c2", out=.04, near=-.02) for k in range(15)] + [on(G, -4.2, 21.9, -.1, .3, "#a5a098", out=.1, near=-.1)]
    b += spruce(4.6, -3.4, 4.4, 7.4, "#4a6238") + [q for k in range(5) for q in rubble(((1.6 + 1.1 * k, -5.2 - .15 * (k % 2)), (2.7 + 1.1 * k, -5.2 - .15 * (k % 2))), 0, 1.1, 0, .55 + .2 * (k % 2), "#8a8478", ("#9a9488", "#a89a90", "#7f7a74"), size=.5, out=.3)[1:]] + tree(8.3, 21.6, 4.4, 1.6, 5.6, ("#6d3a40", "#7a4448", "#5a3238"))
    street("ulica Śliwkowa", "2023-10")("439609753", "Brązowy koniec szeregu z ostrym szczytem, róg ul. Śliwkowej i Wrzosowej",
       "the last house of a terrace: brown render, a steep little gable beside the plain bay with its garage below, and towards Wrzosowa a long almost blind wall with olive strips at both corners and one column of windows; a fence of charcoal boards "
       "between white concrete posts, purple plum trees along the pavement, boulders in the front garden. The side was photographed in August 2024.", [22.9541927, 53.8528563], 6.4, 13.8, colors(tan, brick53, WHITE, "#857a6a", chimney="#6d4a40"), 8.15,
       [par(0, 6.35, .6, 12.6, 8.15, 11.15, brick53, tan, (0, .0), kind="gable")], b, low=[(-1, 2.78, -1, .7, .05), (5.3, 7, 12.42, 14.6, .05)], chimneys=[(.9, 6.8, 12.2)], outer=(), rear=[(1.4, 1.4, 1.2, 1.4), (1.4, 1.4, 3.9, 1.4)], seen="the front past a spruce and the whole side", over=.25)
    # 692: under one half-hipped gable
    clay, choc, roller = "#cdbfa8", "#6a463a", "#e2ded6"
    b = [body([(.7, 3.9), (9.7, 3.9), (9.7, 4.35), (7.0, 6.75), (3.7, 6.75), (.7, 4.35)], 0, 10.4, clay), pitch(-.15, 3.75, 3.7, 6.85, -.9, 10.9, choc), pitch(7.0, 6.85, 10.75, 3.55, -.9, 10.9, choc)]
    b += [dict(shape="loft", axis="d", rect_m=[3.1, 7.6, -1.0, 1.0], from_m=6.7, to_m=7.75, ends_m=[[3.3, 7.4, 6.72, 6.86], [5.1, 5.6, 7.55, 7.7]], color=choc, top=choc), pitch(3.7, 6.85, 5.35, 7.6, .9, 10.9, choc), pitch(5.35, 7.6, 7.0, 6.85, .9, 10.9, choc), body([(3.7, 6.7), (7.0, 6.7), (5.35, 7.5)], .95, 10.4, clay)]
    b += [pitch(-.15, 3.62, 3.7, 6.72, -.95, -.9, choc, .27), pitch(7.0, 6.72, 10.75, 3.42, -.95, -.9, choc, .27)] + windows([(3.3, 1.5, 1.35, 2.95, 2), (7.45, 1.5, 1.35, 2.95, 2)], WHITE) + [slab(2.6, 4.0, -.11, -.085, 2.1, 2.95, roller), slab(6.75, 8.15, -.11, -.085, 1.9, 2.95, roller), slab(5.2, 5.42, -.1, 0, 5.45, 5.75, "#c98a4a")]
    for t0, t1, x0, x1 in ((-.5, 2.6, "left", 0), (8.0, 10.3, "right", 0)):    # the dormers over both long sides
        b += [slab(t0 + .3, t1 - .3, 2.6, 5.6, 4.2, 6.3, clay), slab(t0 - .1, t1 + .1, 2.2, 6.0, 6.3, 6.45, choc), dict(slab(t0 + .1, t1 - .1, 2.4, 5.8, 6.45, 6.95, choc), shape="tent", plan_m=[[t0 + .1, 2.4], [t1 - .1, 2.4], [t1 - .1, 5.8], [t0 + .1, 5.8]], ridge_m=[[(t0 + t1) / 2, 3.6], [(t0 + t1) / 2, 4.6]])]
    R = side(9.7, 10.8)
    b += window_on(((10.0, 2.6), (10.0, 5.6)), 1.5, 1.3, 4.7, 6.0, WHITE) + window_on(R, 1.9, 1.5, 1.3, 2.9, WHITE) + window_on(R, 4.6, 1.0, 1.4, 2.8, WHITE) + [on(R, 6.2, 7.3, .1, 2.6, "#7a4a34", out=.05)] + [slab(9.75, 11.2, 5.9, 7.9, 2.85, 3.0, choc)] + posts((11.0,), 6.0, 2.85, "#7a4a34", .14) + posts((11.0,), 7.7, 2.85, "#7a4a34", .14)
    b += thujas(5.3, 5.9, -1.6, 3.9, 1, ("#5a7a34",), 1.9) + [dict(rect_m=[7.2, 8.5, -2.0, -.7], from_m=0, to_m=1.9, shape="bush", color="#4a6a34", top="#557a3a")] + clump(1.2, -1.4, 3.6, 4.4, "#7a8a40", "#8f9c50") + clump(10.4, -1.2, 1.8, 1.5, "#8a9a78", "#a5b08a")
    b += [slab(-7 + .95 * k, -5.9 + .95 * k, -4.6, -3.5, 0, 1.75 + .06 * (k % 3), ("#6d9040", "#7a9c48", "#648838")[k % 3], shape="bush", top=("#7fa04c", "#88a850")[k % 2]) for k in range(17)]
    b += lane((9.9, -4.1), (12.2, -3.6), "iron", "#55606a", "#a5786a", ("#a5786a", .35), 1.4, 2.3) + [slab(12.2, 12.3, -3.6 + 3.0 * k, -.9 + 3.0 * k, .35, 1.3, "#55606a") for k in range(5)] + [slab(12.0, 12.5, -3.8 + 3.0 * k, -3.3 + 3.0 * k, 0, 1.55, "#a5786a", pattern="brick") for k in range(6)]
    au("439609692", "Beżowy dom pod półszczytem z tujami, róg ul. Wrzosowej i Śliwkowej",
       "a low house under one wide roof of brown tile-sheet whose gable to Wrzosowa has its peak cut by a little hip: beige render, two windows with half-drawn white shutters, a pointed thuja between them, a dormer on each long side, a porch on posts towards Śliwkowa; "
       "a broad clipped hedge, and on the corner iron panels between rosy brick piers.", [22.9538085, 53.8528738], 9.7, 10.8, colors(clay, choc, WHITE, "#b5a890", chimney="#7a4a3c"), 3.95, [flat([.9, 9.5, .2, 10.2], choc, 4.0)], b, party=False, low=[(-1, .68, -1, 12, .05)],
       chimneys=[(6.4, 6.2, 8.6)], outer=(), rear=[(3.0, 1.4, 1.3, 1.4), (7.0, 1.4, 1.3, 1.4)], seen="the gable and, from the crossing, the side to Śliwkowa", over=.05)
    # 729
    silver, slate, wine29 = "#aeada8", "#4a4c50", "#4a3a34"
    b = [body([(4.1, 2.9), (7.35, 2.9), (7.35, 7.9), (5.75, 10.0), (4.1, 7.9)], -.02, 9.6, silver), slab(4.1, 4.5, .0, .45, 0, 2.9, silver), slab(6.95, 7.34, .0, .45, 0, 2.9, silver), pitch(3.75, 7.5, 5.75, 10.1, -.4, 10.0, slate), pitch(5.75, 10.1, 7.75, 7.4, -.4, 10.0, slate), pitch(3.75, 7.38, 5.75, 9.98, -.45, -.4, slate, .27), pitch(5.75, 9.98, 7.75, 7.28, -.45, -.4, slate, .27), face(((0, -.02), (30, -.02)), [(5.35, 8.55), (6.15, 8.55), (5.75, 9.2)], "#3d4a54")]
    b += windows([(5.75, 1.2, 6.45, 7.75, 2), (5.75, 1.2, 4.0, 5.3, 2)], WHITE, -.02) + windows([(2.2, .9, 6.3, 7.5, 1), (2.2, .9, 3.9, 5.1, 1), (2.2, 1.0, 1.1, 2.1, 2)], WHITE, .65) + [slab(5.35, 6.4, 1.34, 1.42, .1, 2.35, "#5a3a30")] + windows([(8.9, 2.4, 3.6, 5.1, 3)], wine29, 1.45) + gate(8.8, 2.6, 2.3, wine29, d=1.45)
    b += deck(7.35, 10.55, 3.05, 0, 1.45, "iron", "#3a3634", silver, .9) + [slab(10.3, 10.6, -.02, .25, 0, 5.3, silver), sheet(7.35, 10.7, .0, 9.4, 5.45, 6.0, slate, over=.05), wedge(7.4, 10.55, 1.5, 5.4, 5.3, 5.5, 7.6, silver), sheet(7.4, 10.7, 1.4, 5.4, 5.7, 7.9, slate, over=.1), sheet(7.4, 10.7, 5.4, 9.6, 7.9, 6.0, slate, over=.1)]
    b += foliage([[4.2, 7.6, 2.3, 3.4], [7.3, 10.4, 2.5, 3.7], [6.9, 7.6, .2, 2.5]], d=-.12, size=.5, colors=("#4a6a30", "#5a7a38", "#3f5f2a")) + thujas(1.2, 4.2, -2.6, 3.2, 3, ("#3f6a34", "#4a783a"), 1.1) + tree(.2, -5.2, 6.0, 1.4, 6.6, ("#5f3238", "#6d3a40", "#7a4448")) + spruce(13.0, -3.0, 5.6, 9.6, "#6d8a8a")
    b += lane((-4.2, -5.3), (4.6, -5.1), "iron", "#3a2f2c", "#a55a40", ("#a55a40", .3), 1.35, 2.9, "#7a4038") + [slab(10.9, 11.0, -5.0 + .24 * k, -4.85 + .24 * k, .2, 1.4, "#5a3a30") for k in range(20)] + lane((11.6, -5.0), (17.5, -4.9), "iron", "#5a4038", None, ("#8a857c", .3), 1.45, 2.9)
    au("439609729", "Szary dom z trójkątnym okienkiem i bluszczem nad garażem, ul. Wrzosowa",
       "a tall narrow house of silver-grey render: in the middle a bay under a steep gable with a triangular window in its peak, at the left a plain part set back, at the right a loggia over the garage under a low graphite roof; ivy runs across above the ground floor; a purple plum before the "
       "house and a big blue spruce beside the drive, red brick piers with iron bars.", [22.9539044, 53.8525656], 10.6, 12.0, colors(silver, slate, WHITE, "#8f8d88", chimney="#8a8580"), 7.75, [par(.35, 7.3, .65, 11.0, 7.75, 10.4, slate, silver, (.3, 0))], b, party=False,
       low=[(-1, 4.08, -1, .65, .05), (7.36, 12, -1, 1.45, .05), (7.36, 12, 1.45, 9.7, 5.3), (-1, 7.35, 11.05, 13, .05)], chimneys=[(1.4, 5.8, 11.3), (2.4, 5.8, 11.2)], outer=(), rear=[(2.4, 1.4, 3.8, 1.3), (5.6, 1.2, 3.8, 1.3)], seen="the front between the trees and the blank left side", over=.3)
    # 586
    mint, vanilla, copper, umber = "#8fa588", "#c9b98a", "#8a6a50", "#5a4238"
    b = [body([(3.45, 2.95), (6.75, 2.95), (6.75, 7.9), (5.1, 9.75), (3.45, 7.9)], -.02, 9.6, mint), slab(3.45, 3.94, .0, .5, 0, 2.95, vanilla), slab(6.26, 6.74, .0, .5, 0, 2.95, vanilla), pitch(2.9, 7.35, 5.1, 9.9, -.7, 10.2, copper), pitch(5.1, 9.9, 7.3, 7.3, -.7, 10.2, copper), pitch(2.9, 7.23, 5.1, 9.78, -.75, -.7, umber, .27), pitch(5.1, 9.78, 7.3, 7.18, -.75, -.7, umber, .27), arch(4.55, 5.65, 8.3, 8.95, WHITE, d=-.02), arch(4.62, 5.58, 8.35, 8.88, "#5d6d7a", d=-.02, out=.05)]
    b += [slab(3.45, 3.95, -.05, -.02, 2.95, 7.5, vanilla), slab(6.25, 6.76, -.05, -.02, 2.95, 7.6, vanilla), slab(0, .5, .57, .6, 0, 7.5, vanilla)] + windows([(5.1, 1.5, 6.3, 7.5, 2), (5.1, 1.5, 3.9, 5.1, 2)], WHITE, -.02) + windows([(1.9, 1.3, 6.3, 7.5, 2), (1.9, 1.4, 3.9, 5.1, 2), (2.0, 1.0, 1.3, 2.2, 2)], WHITE, .6)
    b += [slab(4.2, 6.1, 1.34, 1.42, .1, 2.6, umber)] + windows([(8.6, 2.0, 3.5, 5.0, 3)], umber, 1.5) + gate(8.5, 2.5, 2.4, umber, d=1.47) + deck(6.75, 10.25, 3.0, 0, 1.5, "iron", umber, vanilla, .9) + [slab(10.0, 10.27, 0, .27, 0, 5.3, vanilla), sheet(6.75, 10.4, -.3, 1.6, 5.2, 5.5, copper, over=.1), wedge(6.8, 10.25, 1.5, 6.0, 5.2, 5.3, 6.9, mint), sheet(6.8, 10.4, 1.4, 6.0, 5.5, 7.2, copper, over=.1), sheet(6.8, 10.4, 6.0, 11.2, 7.2, 5.4, copper, over=.1)]
    L = ((0, 12.2), (0, .6))
    b += [on(L, s, s + 1.9, 0, 7.6, vanilla, out=.02) for s in (3.2, 9.0)] + window_on(L, 6.6, .6, 6.5, 7.3, umber, across=1) + window_on(L, 7.8, .6, 5.2, 6.0, umber, across=1) + [on(L, 0, 11.6, 0, 1.2, "#b08a78", out=.03)]
    b += lane((-8.0, -4.7), (-.6, -4.8), "iron", "#5a4038", None, ("#8a857c", .3), 1.45, 2.9) + lane((-.6, -4.8), (10.6, -5.0), "iron", "#5a4038", None, ("#8a857c", .3), 1.45, 2.9) + tree(-1.8, -5.6, 3.4, 1.8, 4.8, ("#6d3a40", "#7a4448", "#5a3238"))
    au("439609586", "Zielony dom w waniliowe pasy, ul. Wrzosowa",
       "the sister of the grey house next door, painted green with broad upright bands of pale vanilla: a bay under a steep gable with a half-round window, a loggia over the garage, a roof of brown sheet with a tall chimney at the edge; plain iron pales along the grass.", [22.9537777, 53.8523980], 10.3, 12.2,
       colors(mint, copper, WHITE, "#b08a78", chimney="#6a4a42"), 7.6, [par(0, 6.7, .6, 11.0, 7.6, 10.7, copper, mint, (.35, 0))], b, party=False, low=[(-1, 3.42, -1, .6, .05), (6.76, 12, -1, 1.5, .05), (6.76, 12, 1.5, 12, 5.2), (-1, 6.75, 11.05, 13, 4.6)], chimneys=[(.5, 6.2, 12.2)], outer=(),
       rear=[(2.4, 1.4, 6.3, 1.2), (5.6, 1.2, 6.3, 1.2)], seen="the front past a spruce and the left side", over=.3)
    # 379: the white house behind the hedge
    limew, rustr, tar = "#e6e6e2", "#a5483e", "#6d5a4c"
    b, low = tent(8.4, 9.5, (5.0, 9.2), (5.4, 6.3), limew, rustr, "#a59a8c", over=(.8, .9), out=.8, verge="#9a9488")
    b += windows([(5.6, 1.5, 3.5, 4.8, 2), (2.4, 1.6, 3.5, 4.8, 2), (4.6, 1.3, 6.2, 7.4, 2)], tar) + [slab(.5, 6.6, -2.6, 0, 2.35, 2.5, "#5a4438"), slab(1.2, 4.0, -.9, 0, 3.0, 3.15, "#b5b0a5")] + fins(1.25, 3.95, -.85, 3.15, .9, "iron", tar, ends=.8) + posts((.6, 3.5, 6.4), -2.5, 2.35, "#5a4438", .14)
    b += [slab(-1.0, 2.0, 2.6, 6.4, 5.0, 7.1, limew), sheet(-1.2, 3.6, 2.3, 6.7, 7.1, 8.4, rustr, axis="t", over=.05)] + window_on(((-1.0, 6.4), (-1.0, 2.6)), 1.9, 1.4, 5.5, 6.7, WHITE) + [slab(8.4, 9.6, 5.5, 9.5, 5.1, 5.2, "#b5b0a5")]
    b += tree(4.4, -3.4, 5.6, 2.0, 7.8) + tree(.6, -3.2, 3.8, 1.4, 4.8) + tree(8.8, -3.0, 3.6, 1.4, 5.4) + thujas(10.6, 12.8, -2.2, 6.6, 2, ("#7a9038", "#8a9a40"), 1.8) + [slab(-9 + .95 * k, -7.9 + .95 * k, -4.7, -3.6, 0, 1.9 + .06 * (k % 3), ("#6d9040", "#7a9c48", "#8a9c4c")[k % 3], shape="bush", top=("#7fa04c", "#94a854")[k % 2]) for k in range(20)]
    b += [slab(10.2 + .22 * k, 10.36 + .22 * k, -4.3, -4.25, .15, 1.6, "#7a3a34") for k in range(8)] + [slab(10.1, 12.0, -4.24, -4.2, y, y + .08, "#7a3a34") for y in (.4, 1.3)] + [slab(12.0 + .9 * k, 13.0 + .9 * k, -4.7, -3.6, 0, 1.9, "#7a9c48", shape="bush", top="#88a850") for k in range(4)]
    au("439610379", "Biały dom pod czerwoną blachą za żywopłotem, ul. Wrzosowa",
       "a white house with a tall gable to the street under brick-red sheet, brown windows, a balcony, a dark lean-to before the ground floor and a wide dormer on the left slope; cherry trees and a high clipped hedge with one little red wicket hide most of it.", [22.9531902, 53.8521542], 9.6, 9.6,
       colors(limew, rustr, tar, "#c5c2b8", chimney="#a5604a"), low, [flat([.3, 8.1, .3, 9.2], rustr, low + .1)], b, party=False, low=[(8.42, 10.4, -1, 10.4, 2.4)], chimneys=[(6.6, 4.6, 9.8)], outer=(), rear=[(2.6, 1.4, 3.4, 1.3), (6.0, 1.4, 3.4, 1.3)],
       facades=dict(left=holes((2.4, 1.2, 3.4, 1.3), (6.6, 1.2, 3.4, 1.3))), seen="parts of the gable between the trees and the left slope from Rajgrodzka", over=.1)
    # 018 and 505: the pair on the corner of Rajgrodzka, seen from both streets
    ecru, plaster2, rhubarb, bark = "#dcd6c4", "#8d8a72", "#7a3c3a", "#5a3a30"
    ra = street("ulica Rajgrodzka")
    b = windows([(2.7, 2.0, 5.9, 8.0, 3), (5.8, 1.3, 6.6, 7.9, 2), (2.7, 2.0, 3.0, 5.2, 3), (5.8, 1.3, 3.8, 5.1, 2), (2.6, .7, 8.35, 8.75, 1), (5.9, .7, 8.35, 8.75, 1), (2.6, 1.5, .8, 2.0, 2), (5.8, 1.4, .8, 2.0, 2)], bark)
    b += [slab(.3, 4.5, -1.2, 0, y - .17, y, "#8a4a40") for y in (3.0, 5.8)] + [p for y in (3.0, 5.8) for p in fins(.35, 4.45, -1.14, y, .95, "iron", "#3a2f2c", ends=1.1)] + [sheet(.2, 4.7, -1.35, 0, 8.05, 8.35, "#5a4440", over=.03)] + [slab(t, t + .06, -1.14, -1.08, 6.75, 8.1, "#3a2f2c") for t in (.35, 4.4)] + [slab(7.4, 7.58, -.12, 0, 0, 8.95, "#6d3a34"), slab(-.05, .12, -.1, 0, 0, 8.95, "#6d3a34")]
    F = ((0, 11.5), (0, 0))
    for s, w_, y0, y1 in ((5.75, .95, 7.35, 8.3), (5.75, 1.05, 4.6, 5.6), (2.3, 1.0, .8, 1.75)):
        b += [on(F, s - w_ / 2 - .16, s + w_ / 2 + .16, y0 - .16, y1 + .16, "#8a7a5a", out=.02)] + window_on(F, s, w_, y0, y1, bark, across=1, out=.06)
    b += [on(F, 5.5, 6.6, 1.35, 3.5, "#6d4034", out=.05), on(F, 5.75, 6.3, 1.9, 3.1, "#c9b05a", out=.07), slab(-2.0, 0, 4.4, 7.2, 1.15, 1.35, "#9a948a"), sheet(-2.3, .05, 3.0, 8.3, 3.7, 4.3, rhubarb, axis="t", over=.05)] + posts((-2.2,), 3.1, 3.7, rhubarb, .12) + posts((-2.2,), 8.1, 3.7, rhubarb, .12) + [slab(-2.0, 0, 7.2 + .3 * k, 7.5 + .3 * k, -.2, 1.35 * (7 - k) / 8, "#9a948a") for k in range(7)]
    b += [on(((-2.0, 9.4), (-2.0, 7.2)), 0, 2.2, .3 * k, .3 * k + .05, "#2f2d2e") for k in (3, 6)] + [slab(-1.98, -1.94, 4.5 + .2 * k, 4.53 + .2 * k, 1.35, 2.3, "#2f2d2e") for k in range(14)] + rubble(F, 0, 11.4, 0, .6, "#c9c0ac", ("#d5ccb8", "#bdb29a", "#c5b8a0"), size=.32, out=.03)
    b += [slab(-3.9, -3.8, -3.0 + .19 * k, -2.97 + .19 * k, .1, 1.48, "#7a8a88") for k in range(80)] + [slab(-3.95, -3.75, -3.22 + 2.6 * k, -3.0 + 2.6 * k, 0, 1.55, "#a5a8a4") for k in range(7)] + [slab(-3.9, -3.8, -3.2, 12.4, y, y + .05, "#8a9a98") for y in (.15, 1.4)] + [dict(rect_m=[-3.2, -2.2, 1.0 + 1.5 * k, 2.0 + 1.5 * k], from_m=0, to_m=1.5, shape="bush", color="#4a7034", top="#5a8040") for k in range(5)]
    b += [dict(rect_m=[.4 + 1.3 * k, 1.3 + 1.3 * k, -2.6, -1.7], from_m=0, to_m=1.2 + .1 * (k % 2), shape="cone", color=("#4a7034", "#5a8040")[k % 2]) for k in range(6)] + lane((-3.8, -3.2), (7.4, -3.2), "mesh", "#8a9a98", None, ("#a5604a", .15), 1.4, 2.7) + tree(-6.0, 3.4, 3.8, 1.8, 5.2, ("#6d3a40", "#7a4448", "#5a3238")) + tree(-6.0, 9.0, 3.2, 1.8, 4.6, ("#6d3a40", "#7a4448", "#5a3238"))
    half = dict(eave=8.95, ridge=11.1)
    ra("439610018", "Szary dom z balkonami z żelaza na rogu, róg ul. Rajgrodzkiej i Wrzosowej",
       "the left half of a pair of three-storey cubes: ecru render over an olive-grey foot edged with stone, brown windows, two balconies of wrought iron towards Rajgrodzka, the upper under a dark canopy; on Wrzosowa a wall with three small windows in brown surrounds and the entrance, up stairs with black "
       "bars under a rhubarb-red roof on posts; little clipped thujas and wire mesh.", [22.9534831, 53.8519677], 7.5, 11.5, colors(ecru, rhubarb, bark, plaster2, chimney="#7a4440"), half["eave"], [flat([.1, 7.4, .1, 11.4], rhubarb, half["eave"] + .02)],
       halfhip(7.5, 11.5, half["eave"], half["ridge"], rhubarb, "left", over=.3) + [face(((7.5, 0), (7.5, 11.5)), [(0, 8.85), (11.5, 8.85), (5.75, 11.1)], ecru, out=0, near=-.12)] + b, party=False, ground=(2.3, plaster2), chimneys=[(6.4, 5.4, 12.0), (5.4, 6.4, 11.9)], outer=(),
       rear=[(2.0, 1.5, 6.3, 1.4, bark), (5.4, 1.4, 6.3, 1.4, bark), (2.0, 1.5, 3.3, 1.4, bark), (5.4, 1.5, 3.3, 1.4, bark), (2.0, .8, 8.2, .4, bark), (5.4, .7, 8.2, .4, bark)], seen="the front, the side to Wrzosowa and the back", over=.05)
    apricot, mush = "#d5b078", "#8a7a64"
    b = windows([(5.9, 1.5, 6.4, 8.0, 2), (3.0, 1.2, 6.6, 7.9, 2), (5.8, 1.7, 3.2, 5.1, 2), (3.0, 1.2, 3.8, 5.0, 2), (5.8, 1.5, .8, 2.0, 2), (3.0, 1.2, .8, 2.0, 2), (3.0, .7, 8.35, 8.75, 1), (5.9, .7, 8.35, 8.75, 1)], bark)
    b = [dict(q) for q in b] + [slab(.15, 7.6, -1.2, 0, y - .17, y, "#8a5a44") for y in (3.0, 5.8)] + [slab(.2, 7.55, -1.15, -1.1, y + .15, y + .95, mush, pattern="timber") for y in (3.0,)] + [slab(.2, 7.55, -1.15, -1.1, 5.95 + .24 * k, 6.1 + .24 * k, "#6d4438") for k in range(4)] + [sheet(.1, 7.8, -1.5, 0, 8.05, 8.4, "#5a4440", over=.03)] + posts((.2, 3.8, 7.45), -1.15, 8.05, "#6d4438", .1, 5.8)
    b += [slab(7.6, 9.4, 4.2, 7.4, 2.45, 2.6, "#9a948a")] + [slab(7.7, 9.3, 4.2 - .3 * (k + 1), 4.2 - .3 * k, -.2, 2.6 * (9 - k) / 10, "#9a948a") for k in range(9)] + lane((.0, -3.2), (9.0, -3.2), "mesh", "#8a9a98", None, ("#a5604a", .15), 1.4, 2.7) + clump(2.0, -2.0, 1.6, 1.0, "#6d8a44", "#c86a80") + clump(5.0, -2.1, 1.8, 1.1, "#6d8a44", "#d8a0a8") + clump(10.4, -1.8, 3.2, 3.0, "#6d8a40", "#7f9a48")
    ra("439610505", "Morelowy dom z długimi balkonami, ul. Rajgrodzka",
       "the right half of the pair on the corner of Wrzosowa: apricot render on a grey-green foot, two balconies as wide as the front, the upper with brown boards under a canopy on thin posts, brown windows; roses and wire mesh before it.", [22.9535985, 53.8519342], 9.4, 11.6, colors(apricot, rhubarb, bark, plaster2, chimney="#7a4440"), 8.95,
       [flat([.1, 7.5, .1, 11.5], rhubarb, 8.97)], halfhip(7.6, 11.6, 8.95, 11.1, rhubarb, "right", over=.3) + b, party=True, ground=(2.3, plaster2), low=[(7.62, 10.2, -1, 12.4, .05)], outer=[(2.6, 1.0, 6.6, 1.2, bark), (8.6, 1.0, 6.6, 1.2, bark), (5.6, 1.1, 2.7, 2.1, bark)],
       rear=[(2.0, 1.4, 6.3, 1.4, bark), (5.4, 1.2, 6.3, 1.4, bark), (2.0, 1.4, 3.3, 1.4, bark), (5.4, 1.2, 3.3, 1.4, bark)], seen="the front from the corner and the back", over=.05)


def porzeczkowa_east(street):
    """The side of the even numbers, from the south; the only photographs are of July 2012."""
    po = street("ulica Porzeczkowa", "2012-07")
    # the southern pair: 2 finished, its neighbour bare
    silic, lintel, grit, white = "#cfccc2", "#b8764e", "#8f8c84", "#e6e4de"
    b = windows([(2.2, 2.3, 6.8, 8.4, 3), (2.2, 2.3, 3.8, 5.4, 3)], white) + [slab(1.0, 1.95, -.03, 0, .1, 2.4, "#2f2c2a"), slab(2.3, 3.2, -.03, 0, .9, 2.3, "#3a3632")] + [slab(0, 4.4, -.02, 0, y, y + .22, lintel) for y in (5.5, 8.5, 2.6)] + windows([(6.1, 1.6, 6.8, 8.3, 2), (5.9, 1.4, 4.0, 5.3, 2)], white, 1.4)
    b += [slab(4.4, 7.915, -.05, 1.4, y - .18, y, "#a5a298") for y in (3.0, 5.75)] + [slab(7.62, 7.9, .012, .3, 0, 8.7, grit), slab(4.4, 7.9, -.1, 1.4, 8.7, 8.78, "#9a7850", pattern="timber")] + clump(6.0, -1.8, 4.2, 4.0, "#5f7f3a", "#7a9a4c") + clump(3.4, -2.8, 3.4, 2.6, "#6d8a44", "#85a058") + clump(8.6, -2.4, 3.0, 3.2, "#58783a", "#6d8f48")
    b += lane((-.1, -5.0), (12.8, -5.0), "iron", "#2f2a28", silic, ("#a5a298", .2), 1.45, 3.2)
    kop(po, "439609967", "Dom z gołych bloczków z pustą loggią, ul. Porzeczkowa", KOSTKA + ", left unfinished: bare pale silicate blocks with strips of orange brick over the openings, white windows, loggias with bare slabs and no balustrade, an open ground floor; bushes have grown up to it behind black iron and block piers.",
        [22.9647281, 53.8491248], 7.9, 9.9, 4.4, 1.4, 8.85, 11.0, silic, "#8d8a84", white, b, mirror=True, pattern="brick", chimney="#a5a49c", chimneys=[(1.6, 5.0, 11.9)], outer=[(4.6, .5, 9.1, .9), (6.2, .5, 9.1, .9), (4.4, .6, 5.6, 1.1), (4.6, .8, 1.5, 2.3)],
        rear=[(2.2, 1.6, 6.8, 1.4), (2.2, 1.6, 3.8, 1.4), (6.0, 1.4, 6.8, 1.4)], seen="the front and the left gable")
    mud, flag, choc, blood = "#85796a", "#8a6a60", "#4a302a", "#7a2f2c"
    b = windows([(2.0, 1.8, 6.8, 8.3, 2), (2.0, 1.8, 3.8, 5.4, 2), (1.9, 1.8, 1.0, 2.3, 2), (5.7, 1.8, 1.0, 2.3, 2)], choc) + windows([(5.0, .75, 9.5, 10.4, 1)], choc, -.02) + windows([(5.9, 2.0, 6.0, 8.2, 2)], choc, 1.3)
    b += rubble(((0, 0), (7.9, 0)), 0, 7.9, .0, 2.8, "#6d544c", (flag, "#94756a", "#7d6058", "#9a7f74"), size=.42, out=.03)[:1] + [q for a, z, y0, y1 in ((0, .95, 0, 2.75), (2.9, 4.75, 0, 2.75), (6.7, 7.9, 0, 2.75), (.95, 2.9, 0, .9), (4.75, 6.7, 0, .9), (.95, 2.9, 2.4, 2.75), (4.75, 6.7, 2.4, 2.75)) for q in rubble(((0, 0), (7.9, 0)), a, z, y0, y1, "#6d544c", (flag, "#94756a", "#7d6058", "#9a7f74"), size=.42, out=.03)[1:]]
    b += [slab(3.75, 7.9, -.05, 1.3, 5.55, 5.75, "#a59a88"), slab(3.75, 7.9, .0, 1.3, 2.8, 5.55, "#a3a199", pattern="brick"), slab(3.75, 7.9, 0, 1.3, 0, 2.8, flag), body([(3.75, 8.45), (7.9, 8.45), (7.9, 8.8), (5.05, 11.4), (3.75, 10.3)], 0, 1.3, mud), slab(7.65, 7.9, .06, .3, 5.75, 8.4, mud)] + fins(3.85, 7.85, .05, 5.75, 1.0, "pales", blood) + [slab(-.0, 3.0, .6, 3.6, 9.2, 10.35, mud), sheet(-.1, 3.1, .5, 3.7, 10.35, 10.8, choc, over=.15)] + windows([(1.55, 1.7, 9.35, 10.25, 2)], choc, .6) + [slab(-.05, .1, -.1, 0, 0, 9.0, "#6d3a34")]
    b += [*dish(1.6, 8.2, 7.3, .5, ((7.95, 0), (7.95, 20)))] + clump(1.2, -1.7, 2.6, 1.9, "#7a9a4a", "#94b060") + lane((.2, -5.0), (9.6, -5.0), "pales", blood, "#cfc4ac", ("#a5584a", .2), 1.35, 3.1, "#a53a34") + clump(8.6, -3.2, 2.6, 1.8, "#6d8a50", "#c8ccb8") + lane((9.6, -5.0), (13.4, -5.0), "boards", "#5a4438", None, None, 1.2, 1.9) + spruce(11.2, 1.0, 3.6, 5.4, "#4a6a58")
    kop(po, "439610287", "Szarobrązowy dom na kamiennym parterze, ul. Porzeczkowa 2", KOPERTA + ": mole-grey render over a ground floor faced with brown flagstones, dark frames, a wine-red balustrade in the upper loggia while the lower one is walled up with grey blocks left bare, a dormer on the plain roof beside the gable, a big satellite dish; wine-red pales between cream piers with red caps.",
        [22.9646513, 53.8490638], 9.0, 9.9, 3.75, 1.3, 8.95, 11.2, mud, choc, choc, b, ww=7.9, peak=((5.05, 11.5), .92, (2.2, 9.1), .5, -.45, "#6d4a3c", blood), foot=(2.75, flag), chimneys=[(.9, 6.4, 12.0)], outer=[(3.6, 1.1, 6.4, 1.3, choc), (7.0, 1.1, 6.4, 1.3, choc), (3.6, 1.1, 3.6, 1.3, choc)],
        rear=[(2.0, 1.6, 6.6, 1.4, choc), (2.0, 1.6, 3.7, 1.4, choc), (5.6, 1.6, 6.6, 1.4, choc)])
    # the yellow and the pale grey half
    straw, ice, white2, rust, plum, gravel = "#dccf86", "#bccbd2", "#e8e6e0", "#7a3230", "#b03f78", "#c5ccd0"
    b = windows([(2.3, 2.1, 5.75, 8.25, 2), (6.7, 1.4, 6.8, 8.25, 2), (2.2, 2.1, 3.0, 5.25, 2), (6.65, 1.4, 3.75, 5.2, 2), (1.7, 1.5, 1.1, 2.3, 2), (6.5, 1.5, 1.1, 2.3, 2)], WHITE) + [slab(.0, 4.55, -1.15, 0, y - .18, y, "#a5764e") for y in (2.95, 5.65)]
    b += [slab(.05, 4.5, -1.1, -1.05, y + .16 + .24 * k, y + .3 + .24 * k, "#ded8cc" if k % 3 != 1 else "#5a463c") for y in (2.95, 5.65) for k in range(4)] + [slab(t, t + .04, -1.08, -.02, y + .3 * k, y + .3 * k + .05, "#5a463c") for y in (2.95, 5.65) for t in (.06, 4.45) for k in (1, 2, 3)] + [slab(8.78, 8.92, -.12, 0, 0, 9.5, "#6d2f2c")]
    S = side(8.9, 8.4)
    b += [on(S, 0, 8.4, 0, 2.7, ice, out=.045), on(S, 2.6, 5.0, 2.95, 5.4, plum, out=.05), on(S, 3.1, 4.05, 3.0, 5.0, "#6d3428", out=.08), pitch(8.9, 5.75, 10.2, 5.35, 2.4, 5.2, rust, .08), slab(8.95, 10.1, 2.6, 5.0, 2.8, 2.98, "#a59a90")] + [slab(8.95, 10.05, 2.6 - .3 * (k + 1), 2.6 - .3 * k, -.2, 2.9 * (9 - k) / 10, "#a59a90") for k in range(9)]
    b += [on(((10.05, -.1), (10.05, 2.6)), 0, 2.7, .1, .15, rust)] + [slab(10.02, 10.07, -.07 + .3 * k, -.03 + .3 * k, .3 * k, .3 * k + 1.0, rust) for k in range(10)] + [slab(10.02, 10.07, 2.6, 5.0, y, y + .05, rust) for y in (3.4, 3.9)]
    b += spruce(3.9, -2.6, 3.4, 4.0, "#7d9aa0") + clump(8.2, -3.0, 1.6, .9, "#5a7a3a", "#c03a44") + lane((-.2, -5.0), (13.2, -5.0), "iron", "#7a2f34", "#a5a49e", ("#8f8c86", .3), 1.35, 4.4) + clump(.6, -2.8, 2.6, 1.3, "#7a9a40", "#90ac50")
    kop(po, "439610105", "Żółty dom z różową wnęką wejścia, ul. Porzeczkowa", KOSTKA + ": lemon yellow over a pale blue foot, two balconies with level boards of cream and brown, the gable wall white with the entrance in a raspberry-pink recess up outside stairs with red rails; a blue spruce and dark red bars. The sign of a workshop is left out.",
        [22.9648782, 53.8492529], 8.9, 8.4, 5, 0, 9.4, 11.2, straw, "#6d4a44", WHITE, b, foot=(2.7, ice), chimneys=[], outer=[(6.6, .8, 1.0, .9)], rear=[(2.4, 1.6, 6.8, 1.4), (6.4, 1.4, 6.8, 1.4), (2.4, 1.6, 3.8, 1.4), (6.4, 1.4, 3.8, 1.4)], seen="the front and the right gable", side_color=white2)
    fog, sagew, ginger = "#b9bdbd", "#c5cdb4", "#a0522f"
    b = windows([(6.0, 2.0, 5.7, 8.1, 2), (3.1, 1.0, 6.7, 8.1, 1), (5.9, 2.1, 2.9, 5.1, 2), (3.1, 1.2, 3.7, 5.1, 2), (5.9, 1.6, 1.0, 2.2, 2), (3.0, 1.2, 1.0, 2.2, 2), (6.0, .9, 8.65, 9.15, 1), (3.0, .9, 8.65, 9.15, 1)], WHITE)
    b += [slab(3.6, 8.2, -1.1, 0, y - .18, y, "#9a7a5c") for y in (2.9, 5.6)] + [p for y in (2.9, 5.6) for p in fins(3.65, 8.15, -1.04, y, .95, "boards", ginger, ends=1.0)] + [slab(8.66, 8.82, -.12, 0, 0, 9.4, "#6d3a34")]
    b += [slab(8.8, 10.02, 5.97, 8.33, y - .15, y, "#7a5040") for y in (2.9, 5.6)] + [slab(9.95, 10.0, 6.0, 8.3, y + .2 + .26 * k, y + .34 + .26 * k, "#7a4a3a") for y in (2.9, 5.6) for k in range(3)] + posts((9.9,), 6.0, 7.9, "#7a4a3a", .1) + posts((9.9,), 8.2, 7.9, "#7a4a3a", .1)
    b += spruce(7.4, -2.6, 4.4, 4.2, "#8aa5ac") + clump(4.0, -3.0, 2.6, 2.0, "#6d8f44", "#a8b860") + lane((0, -5.0), (9.6, -5.0), "iron", "#6d3034", "#a5a49e", ("#8f8c86", .3), 1.35, 4.6)
    kop(po, "439610093", "Jasnoszary dom z pomarańczowymi deskami balkonów, ul. Porzeczkowa", KOSTKA + ": pale blue-grey in front and washed-out green on the gable, two balconies with ginger level boards, slits of attic windows, a timber gallery on the far corner; a silver spruce behind dark red bars.", [22.9649568, 53.8493180], 8.8, 8.4, 5, 0, 9.2, 11.0, fog, "#6d4a44", WHITE, b, mirror=True, side_color=sagew,
        chimneys=[(5.4, 5.0, 11.9), (3.8, 5.0, 11.7)], outer=[(4.4, .8, 6.6, 1.2), (4.4, .9, 3.8, 1.2), (4.2, .8, 1.0, 1.1), (6.9, .7, 7.2, .7)], rear=[(2.4, 1.6, 6.8, 1.4), (6.4, 1.4, 6.8, 1.4), (2.4, 1.6, 3.8, 1.4), (6.4, 1.4, 3.8, 1.4)], seen="the front and the left gable")
    # the green cube and the cream house under a full gable
    grass, dun, iron, bronze = "#86a955", "#8f7258", "#2f2c2a", "#5a332c"
    b = windows([(2.0, 1.6, 6.15, 7.65, 2), (2.0, 1.6, 3.35, 4.9, 2), (5.6, 2.4, 5.1, 7.65, 3), (5.6, 2.4, 2.4, 4.85, 3), (2.0, .9, 8.2, 8.65, 1), (5.7, .9, 8.2, 8.65, 1), (2.1, 1.4, .9, 2.0, 2), (5.6, 1.6, .9, 2.0, 2)], bronze)
    b += [p for y in (2.35, 5.05) for p in deck(3.75, 7.3, y, -1.05, 0, "iron", iron, "#c5c0ae", .95)] + [*dish(7.3, -.7, 7.7, .62, color="#c9c4b8"), slab(7.62, 7.78, -.12, 0, 0, 9.2, "#6d3a30"), slab(-.08, .1, -.12, 0, 0, 9.2, "#a0483c")]
    G = side(7.8, 10)
    b += [on(G, 3.6, 4.6, 2.5, 4.6, "#4a2f28", out=.05), slab(7.8, 9.0, 3.2, 5.0, 2.3, 2.45, "#a59a88")] + [slab(7.85, 8.95, 3.2 - .3 * (k + 1), 3.2 - .3 * k, -.2, 2.4 * (8 - k) / 9, "#a59a88") for k in range(8)]
    b += tree(1.4, -2.6, 2.6, .9, 3.2, ("#6d9a40", "#7fa84c", "#5f8a38")) + clump(5.0, -2.6, 2.4, 2.5, "#8aa860", "#b8c890") + thujas(1.0, 7.4, -3.6, 1.7, 5, ("#6d9a44", "#7aa84c"), .7) + lane((0, -5.0), (9.8, -5.0), "mesh", "#7a4438", None, ("#a5a298", .1), 1.35, 1.7) + lane((9.8, -5.0), (12.6, -5.0), "iron", "#7a4438", None, None, 1.4, 1.4)
    kop(po, "439610347", "Trawiastozielony dom z czarnym żelazem balkonów, ul. Porzeczkowa", KOSTKA + ": grass-green render on a brown foot, dark brown windows, two balconies of black iron, attic slits, a big grey satellite dish at the corner, outside stairs along the gable; a young tree, little thujas and a brown mesh fence.", [22.9650961, 53.8494532], 8.9, 10.0, 5, 0, 9.05, 11.6, grass, "#6d4a40", bronze, b, ww=7.8,
        foot=(2.15, dun), chimneys=[(3.4, 5.2, 12.4)], outer=[(1.4, .9, 6.0, 1.1, bronze), (7.0, .9, 6.0, 1.1, bronze), (7.0, .9, 3.4, 1.1, bronze), (4.0, .7, 8.6, .8, bronze)], rear=[(2.0, 1.6, 6.2, 1.4, bronze), (5.6, 1.6, 6.2, 1.4, bronze), (2.0, 1.6, 3.4, 1.4, bronze)], seen="the front and the right gable")
    custard, maroon, brown = "#e6d9ae", "#5f2a28", "#6d3a30"
    b, low = tent(7.8, 10.0, (4.45, 11.65), (8.25, 8.35), custard, "#5a4038", "#7a5a48", over=(.0, .8), out=1.75, front=1.2, verge=maroon)
    b += [body([(0, 7.75), (7.8, 7.75), (7.8, 8.3), (4.45, 11.55), (0, 8.2)], 0, 1.2, custard)] + windows([(4.4, 1.2, 8.95, 10.0, 2)], bronze) + windows([(5.55, 2.3, 6.1, 7.6, 2), (2.3, 1.9, 5.3, 7.6, 2), (5.6, 2.3, 3.2, 4.8, 2), (2.35, 1.9, 2.5, 4.75, 2), (5.6, 2.4, .8, 1.95, 2), (1.9, 1.3, .8, 1.95, 1)], bronze, 1.2)
    b += [slab(0, 7.8, 1.17, 1.2, 0, 2.2, maroon, pattern="brick"), slab(.012, .7, .012, .5, 0, 7.75, custard), slab(7.3, 7.788, .012, .5, 0, 7.75, custard)] + [p for y in (2.4, 5.2) for p in deck(.0, 7.8, y, -.25, 1.2, "iron", iron, custard, .95)] + [q for t0, t1 in ((1.0, 2.0), (2.6, 3.7), (4.4, 5.4), (6.0, 7.0)) for q in pots(t0, t1, -.3, 2.95, 3, "#c84038")] + pots(3.8, 5.8, -.3, 5.75, 5, "#c8483c")
    Q = side(7.8, 10)
    b += [slab(7.8, 9.1, 4.6, 7.5, 2.5, 2.68, "#c9bd98"), slab(7.8, 9.1, 3.4, 7.6, 5.2, 5.38, custard), on(Q, 5.4, 6.4, 2.7, 4.7, "#5f3a2c", out=.05), on(Q, 3.0, 3.9, 3.0, 4.6, bronze, out=.05), on(Q, 3.05, 3.85, 3.05, 4.55, "#4d5a62", out=.07), on(Q, 4.4, 5.3, 5.4, 7.4, bronze, out=.05), on(Q, 0, 10, 0, 2.2, maroon, out=.02)]
    b += [slab(7.85, 9.05, 4.6 - .3 * (k + 1), 4.6 - .3 * k, 2.6 * (9 - k) / 10 - .12, 2.6 * (9 - k) / 10, "#2f2a28") for k in range(9)] + [slab(9.02, 9.06, 3.45 + .2 * k, 3.48 + .2 * k, 5.38, 6.3, iron) for k in range(21)] + [slab(9.0, 9.08, 3.4, 7.6, 6.28, 6.34, iron)]
    b += [slab(4.3, 4.6, -3.3, -3.0, 0, .5, "#d9d6cc"), slab(4.35, 4.55, -3.25, -3.05, .5, 1.3, "#e6e4dc")] + clump(1.2, -1.6, 2.0, 1.5, "#5f7f3a", "#78964a") + clump(7.4, -1.2, 1.6, 1.4, "#7a9040") + lane((-.2, -5.0), (13.6, -5.0), "iron", iron, "#e2d8b8", ("#e2d8b8", .25), 1.4, 3.4, "#3a3634") + thujas(10.0, 10.8, 1.0, 4.6, 1, ("#4a7034",), 1.1)
    po("439610541", "Kremowy dom z geranium w dwóch loggiach, ul. Porzeczkowa 12", "the left half of a pair, wholly under one gable: two loggias as wide as the front between cream corner piers, black iron hung with red geraniums, brown windows, a maroon brick ground floor; along the side black stairs up to the door and a balcony over it; cream piers with black iron and a white garden figure.",
       [22.9651610, 53.8495244], 9.1, 14.2, colors(custard, "#5a4038", bronze, maroon, chimney="#d5d0c4"), low, [flat([.2, 7.6, 1.4, 9.8], "#5a4038", low + .1)], b, mirror=True, low=[(-1, 7.8, -1, 1.2, .05), (7.82, 10, -1, 15, .05), (-1, 7.8, 10.02, 15, 7.3)], chimneys=[(.6, 5.4, 11.8)], outer=(), rear=[(2.4, 1.6, 4.6, 1.4), (5.6, 1.6, 4.6, 1.4)], seen="the front and the left side", over=.05)
    # the green villa
    lime, brickb, tile, caramel = "#c0cc84", "#6a3a30", "#5a3a34", "#9a4f2c"
    rowan = "#3a4038"
    b = windows([(6.3, 1.0, 8.7, 9.9, 1), (7.1, 2.2, 6.2, 7.75, 3), (7.1, 2.2, 3.6, 5.1, 3), (7.1, 2.2, .9, 2.2, 3)], caramel) + windows([(2.4, 2.2, 6.1, 7.7, 3), (2.4, 2.2, 3.4, 4.9, 3), (3.3, .8, 8.6, 10.2, 1)], caramel, 2.4) + [slab(3.6, 4.4, 2.35, 2.4, .1, 2.3, caramel), slab(0, 4.8, 2.37, 2.4, 0, 2.6, brickb, pattern="brick"), arch(1.4, 2.1, 1.1, 2.3, "#d9d6cc", d=2.37), arch(1.55, 1.95, 1.2, 2.1, "#8aa0b0", d=2.37, out=.05), arch(1.65, 1.86, 1.2, 1.95, "#e6e4e0", d=2.37, out=.07)]
    b += [p for y, hh in ((2.75, 1.0), (5.6, 1.0), (8.35, 1.0)) for p in [slab(.35, 4.8, 1.0, 2.4, y - .2, y, lime)] + fins(.55 if y < 8 else 1.0, 4.8, 1.08, y, hh if y < 8 else .85, "iron", rowan)] + [slab(.0, .55, 1.02, 1.6, 0, 8.45, brickb, pattern="brick"), slab(4.8, 9.52, -.03, 0, 0, .55, "#a05a48")] + [slab(t - .06, t + .06, 1.7, 1.82, y, y + .3, "#5a4438") for t, y in ((2.6, 7.75), (2.6, 5.05))]
    b += [slab(-6.2, 0, 4.0, 9.6, 2.7, 2.9, "#5a3a30")] + [slab(t, t + .2, d, d + .2, 0, 2.7, "#5a3a30") for t in (-6.0, -3.2) for d in (4.2, 9.2)]
    V = side(9.5, 9.7)
    for s, y0 in ((2.6, 6.2), (6.8, 6.2), (2.6, 3.6), (6.8, 3.6), (2.6, 1.0), (6.8, 1.0)):
        b += window_on(V, s, 1.1, y0, y0 + 1.35, caramel)
    b += [pitch(8.0, 9.75, 9.0, 9.05, d, d + .8, "#5d7080", .1) for d in (2.8, 6.0)] + spruce(6.0, -2.2, 1.9, 2.6, "#6d8f8a") + spruce(9.6, -2.6, 1.9, 2.5, "#7a9a94") + spruce(-3.4, -.6, 4.6, 11.0, "#4a6a44") + spruce(-7.0, .6, 4.4, 9.4, "#4a6a44")
    b += lane((-6.4, -4.8), (12.4, -4.8), "iron", "#5a3634", "#7a4840", ("#7a4840", .55), 1.75, 3.15, "#5a3430") + [slab(11.0, 12.2, 1.0, 2.2, .9, 1.3, "#8a4a38", shape="gable", top="#a5583f"), slab(11.2, 12.0, 1.2, 2.0, 0, .9, "#a5583f")]
    front_gable(po, "439610261", "Seledynowy dom z trzema loggiami i kapliczką, ul. Porzeczkowa 14", "a tall single house under one wide gable: bright celadon render, brown windows in threes, the left half set back behind three loggias with curved dark iron that rest on a pillar of brown brick, and beside the entrance a niche with a little figure of the Virgin; a timber carport, spruces, and an ornate iron fence between brown brick piers. "
                "The house number is guessed from its neighbours.", [22.9652667, 53.8496651], 9.5, 9.7, (4.8, "left"), 2.4, (4.95, 11.65), (8.55, 8.35), lime, tile, b, soffit="#6d4a3c", cols=colors(lime, tile, caramel, "#a05a48", chimney="#8a4a3a"), chimneys=[(6.6, 4.4, 12.3), (3.4, 5.2, 12.6)], outer=(),
                rear=[(2.4, 1.8, 6.2, 1.4), (7.0, 1.8, 6.2, 1.4), (2.4, 1.8, 3.6, 1.4), (7.0, 1.8, 3.6, 1.4)], seen="the front and the right side", over=.05)
    # grey half and raw brick half
    ash, sand, rustgate, raw = "#8f8b7c", "#a09a84", "#5f2f26", "#a5684a"
    b = windows([(1.95, 1.7, 6.65, 8.05, 2), (1.95, 1.75, 3.65, 5.05, 2)], WHITE) + windows([(2.0, .5, 8.75, 9.25, 1)], "#5a4a3a") + gate(1.95, 2.7, 2.3, rustgate) + [slab(.75 + .42 * k, 1.05 + .42 * k, -.1, -.08, 1.6, 2.1, "#a5a89a") for k in (0, 1, 3, 4)] + [slab(1.93, 1.97, -.1, -.08, 0, 2.3, "#3a201c")]
    b += windows([(6.0, .5, 8.75, 9.2, 1)], "#5a4a3a", 1.4) + windows([(5.9, 1.7, 6.7, 8.1, 2), (6.0, 1.7, 3.7, 5.1, 2)], WHITE, 1.4) + [slab(4.0, 8.3, -.3, 1.4, 5.35, 5.52, "#7a5a48")] + fins(4.05, 8.25, -.24, 5.52, 1.0, "boards", "#7a4638", ends=1.0) + [slab(4.0, 5.2, .3, 1.4, 2.5, 2.7, "#a59f90"), slab(8.0, 8.25, .012, .26, 0, 9.4, ash)] + pots(4.2, 5.1, .4, 2.7, 2)
    b += [slab(-.0, 8.2, -.02, -.012, 2.55, 2.62, "#7a7668")] + [slab(5.2 + .29 * k, 5.49 + .29 * k, .3, 1.3, -.2, 2.6 * (9 - k) / 10, "#c5c0b2") for k in range(9)] + spruce(7.6, -2.0, 4.8, 9.0, "#4f7058") + spruce(11.4, -1.6, 3.8, 8.0, "#4a6a50") + dict_cone(4.0, -1.2)
    b += lane((-.1, -4.9), (14.0, -4.9), "pales", "#5a332c", "#b5a89a", ("#a59f92", .15), 1.45, 3.4, "#8a4a40")
    kop(po, "439610162", "Szary dom z rdzawą bramą garażu, ul. Porzeczkowa 18", KOSTKA + ": concrete-grey render, white windows, a wide garage door of rusty boards with a row of small panes, balconies of brown level boards on the wing set back, all but hidden by two spruces; brown pales between crumbling piers.", [22.9654821, 53.8498747], 8.4, 11.1, 4.05, 1.4, 9.55, 11.5, ash, "#7a4a44", WHITE, b,
        chimneys=[(5.6, 5.0, 12.4)], outer=[(3.6, 1.0, 6.6, 1.2), (8.0, 1.0, 6.6, 1.2), (4.2, 1.0, 2.8, 2.1, "#5a3a30")], rear=[(2.0, 1.6, 6.6, 1.4), (6.0, 1.6, 6.6, 1.4), (2.0, 1.6, 3.7, 1.4), (6.0, 1.6, 3.7, 1.4)], seen="the front past the spruces")
    grout, board, plank, foam = "#b98a68", "#c5c4bc", "#5f5a54", "#c9c7bd"
    bricks = [q for t0, t1, y0, y1 in ((0, .75, 2.7, 9.4), (3.45, 4.1, 2.7, 9.4), (.75, 3.45, 5.45, 6.2), (.75, 3.45, 8.3, 8.6)) for q in rubble(((0, 0), (4.1, 0)), t0, t1, y0, y1, raw, ("#b0714f", "#9a5a40", "#bd8a66", "#a56248"), size=.24, out=.012)[1:]]
    b = bricks + [slab(.8, 3.4, -.04, 0, 6.35, 8.2, board), slab(1.5, 2.7, -.04, 0, 8.65, 9.35, "#8f9290"), slab(.85, 3.3, -.04, 0, 3.4, 5.25, plank, pattern="timber_upright"), slab(0, 4.12, -.03, 0, 0, 2.6, foam, pattern="brick"), slab(.7, 3.5, -.06, -.03, .1, 2.45, "#2a2624"), slab(.4, 3.8, -.6, 0, 2.55, 2.65, "#8f8b84"), slab(-.02, 4.15, -.04, 0, 2.68, 2.8, "#c88a5c")]
    b += [slab(5.3, 7.4, 1.26, 1.3, 6.35, 8.15, board), slab(6.0, 7.5, 1.26, 1.3, 3.6, 5.3, plank, pattern="timber_upright"), slab(4.9, 5.8, 1.26, 1.3, .1, 2.2, "#2f2a28"), slab(4.6, 5.8, 1.2, 1.3, 2.3, 5.6, foam, pattern="brick"), slab(4.1, 8.4, -.3, 1.3, 5.6, 5.8, "#a5a298"), slab(4.12, 8.42, 1.27, 1.3, 0, 2.6, foam, pattern="brick")]
    b += flight(8.2, 4.9, .1, 2.5, .15, 1.15, "#b0ada4", 9) + [on(side(8.4, 11.1), 0, 11.1, 0, 2.6, foam, out=.02, pattern="brick")] + clump(6.4, -2.8, 3.0, 1.2, "#7a9a48", "#94b05c") + lane((-.1, -4.9), (4.4, -4.9), "iron", "#3a302c", "#b5b2a8", None, 1.35, 4.4) + lane((4.4, -4.9), (12.0, -4.9), "iron", "#3a302c", "#b5b2a8", None, 1.3, 3.7)
    kop(po, "439609657", "Dom z gołej cegły z zabitymi oknami, ul. Porzeczkowa 20", KOSTKA + ", never finished: mixed red and yellow brick on a foot of white blocks, the windows still closed with boards and sheets of plaster in 2012, a black opening where the garage should be, a bare slab for a balcony and rough outside steps.", [22.9655439, 53.8499405], 8.4, 13.8, 4.1, 1.3, 9.5, 11.5, raw, "#5a4a44", "#6d6a64", b, mirror=True, main=11.1,
        annex=((2.8, 5.5, 5.2),), pattern="brick", plinth_color=foam, chimney="#c5c2b6", chimneys=[(5.6, 5.4, 12.4)], outer=[(3.8, .6, 6.8, 1.1, "#3a3430"), (5.4, .6, 6.8, 1.1, "#3a3430"), (3.8, .9, 3.6, 1.3, "#3a3430")], rear=[(2.0, 1.6, 6.6, 1.4, "#3a3430"), (6.4, 1.4, 6.6, 1.4, "#3a3430")], seen="the front and the left gable")
    # 22, whose other half is blurred at its owner's wish
    latte, zinc, nut = "#b3a084", "#7d8a94", "#4a3430"
    b = windows([(5.85, 2.0, 6.55, 7.95, 2), (5.85, 2.1, 3.6, 5.1, 2), (2.0, 2.0, 6.55, 7.95, 2), (2.0, 2.0, 3.6, 5.1, 2)], WHITE) + windows([(5.9, .7, 9.2, 9.95, 1)], "#6d6458") + windows([(5.85, 1.4, .9, 2.2, 1)], nut, 1.0) + windows([(2.0, 1.5, .9, 2.2, 2)], nut)
    b += [slab(4.1, 7.8, 0, 1.4, 2.5, 8.0, latte), slab(-.0, 7.82, -.04, 0, 2.5, 2.62, "#a8967c"), slab(4.15, 7.82, .97, 1.0, 0, 2.5, "#c5bda8"), slab(4.12, 7.8, 1.0, 1.35, 0, 2.5, "#c5bda8"), slab(7.74, 7.92, -.1, .02, 0, 8.3, "#6d3a34")] + [slab(1.05, 1.24, -.09, -.05, .9, 2.2, nut), slab(2.76, 2.95, -.09, -.05, .9, 2.2, nut)]
    b += [slab(7.8, 9.0, 4.0, 6.6, 1.5, 1.68, "#a59a88")] + [slab(7.85, 8.95, 4.0 - .3 * (k + 1), 4.0 - .3 * k, -.2, 1.6 * (6 - k) / 7, "#a59a88") for k in range(6)] + rail(7.9, 8.95, 6.5, 1.68, .9, "#3a3634", .16) + [on(side(7.8, 10), 4.6, 5.6, 1.7, 3.8, nut, out=.05)]
    b += spruce(4.4, -2.0, 2.0, 2.7, "#7d9a90") + clump(6.8, -2.6, 1.4, 1.2, "#7a9048", "#d87aa0") + clump(1.6, -2.8, 2.2, .9, "#6d9040", "#b83a48") + clump(7.8, -3.2, 2.4, .7, "#5f8038", "#e0d8c0") + lane((-.2, -4.9), (13.8, -4.9), "iron", "#26262a", None, ("#a5a298", .12), 1.45, 2.6)
    kop(po, "439610371", "Kawowy dom z ostrym szczytem nad podwórzem, ul. Porzeczkowa 22", KOPERTA + ", here without loggias, the upper storeys flush and the ground floor a little behind them: milky-coffee render, white windows, a roof of blue-grey sheet running far down on the outer side, flowers and a small blue spruce behind black iron. The other half is blurred on Street View and was left as it is.", [22.9657161, 53.8501281], 7.8, 14.0, 4.1, 0, 8.55, 10.9, latte, zinc, WHITE, b,
        mirror=True, main=10.0, annex=((-1, 9, 2.4),), peak=((5.75, 11.35), 1.25, (4.1, 8.75), .6, -.5, "#6d5a4c", "#6d5348"), chimneys=[(3.2, 6.0, 11.7)], outer=[(4.4, 1.0, 4.4, 1.2), (7.6, 1.0, 4.4, 1.2)], rear=[(2.0, 1.6, 6.4, 1.4), (2.0, 1.6, 3.6, 1.4), (5.8, 1.4, 6.4, 1.4)], seen="the front and the left side")
    # 24 and 26 at the bend
    chalkb, reddish, olddorm, steel = "#cbc8bc", "#b0623f", "#8a8074", "#9aa2a4"
    wide = lambda t, w_, y0, y1, n, d=0.0: windows([(t, w_, y0, y1, n)], "#4a4038", d)  # noqa: E731
    b = wide(1.95, 3.0, 6.5, 8.05, 5) + wide(1.95, 3.0, 3.7, 5.2, 6) + wide(6.1, 2.8, 6.6, 8.1, 4, 1.4) + wide(6.1, 2.8, 3.8, 5.3, 5, 1.4) + [slab(0, 4.2, -.02, 0, y, y + .24, reddish) for y in (2.6, 5.4, 8.15)] + [slab(4.2, 7.9, 1.38, 1.4, y, y + .24, reddish) for y in (2.6, 5.4, 8.2)] + [slab(1.2, 3.8, -.03, 0, .1, 2.3, "#2f2a28"), slab(.0, 1.0, -.04, 0, 0, 2.5, "#a59f92")]
    b += [slab(2.6, 5.6, .3, 3.6, 8.7, 10.2, olddorm, pattern="timber_upright"), sheet(2.4, 5.8, .1, 3.8, 10.2, 10.6, "#7a746c", over=.15)] + windows([(4.1, 1.7, 9.0, 10.05, 1)], "#5d5449", .3)
    W = side(7.9, 10.1)
    b += [slab(7.4, 9.2, .1, 6.8, 5.35, 5.52, "#a59f92")] + [slab(9.12, 9.17, .1 + .16 * k, .14 + .16 * k, 5.52, 6.4, "#a0382f") for k in range(42)] + [slab(9.1, 9.19, .1, 6.8, y, y + .06, "#a0382f") for y in (5.7, 6.4)] + rail(4.2, 9.15, .12, 5.52, .9, "#a0382f", .16) + [on(W, 6.6, 7.6, 5.55, 7.5, "#7a3f34", out=.05)]
    b += window_on(W, 2.8, 2.6, 3.7, 5.2, "#4a4038", across=4) + window_on(W, 4.6, 1.2, 6.2, 7.6, "#4a4038") + [on(W, 5.6, 6.6, 2.6, 4.7, "#7a3f34", out=.05), slab(7.9, 9.1, 5.2, 7.2, 2.4, 2.6, "#b0ada2")] + [slab(7.95, 9.05, 5.2 - .3 * (k + 1), 5.2 - .3 * k, 2.5 * (10 - k) / 11 - .25, 2.5 * (10 - k) / 11, "#b0ada2") for k in range(10)] + [slab(9.05, 9.1, 2.2 + .5 * k, 2.24 + .5 * k, .25 + .42 * k, 1.2 + .42 * k, "#a0382f") for k in range(7)]
    b += [slab(7.9, 10.2, 8.0, 10.0, 0, 2.6, chalkb, pattern="brick"), slab(7.95, 10.15, 7.98, 10.0, 2.6, 5.0, "#8a9aa0"), slab(7.8, 10.3, 7.9, 10.1, 5.0, 5.12, "#7a746c")] + tree(5.0, -2.4, 5.4, 1.2, 6.4, ("#7fa040", "#8fae4c", "#6d9038")) + clump(-.8, -4.4, 3.4, 3.2, "#7a8a4c", "#8f9c60") + lane((1.0, -5.6), (9.0, -5.0), "mesh", "#5a3a34", None, None, 1.4, 1.9)
    kop(po, "439610190", "Dom z białych bloczków pod faliście blaszanym dachem, ul. Porzeczkowa 24", KOSTKA + ", left bare: pale blocks with bands of orange brick over long factory-like windows, weathered board dormers on a corrugated roof, and round the side a long balcony with red bars over stairs up to the door and a glazed veranda; a walnut tree before it.", [22.9658278, 53.8502585], 7.9, 10.1, 4.2, 1.4, 8.6, 11.0, chalkb, steel, "#4a4038", b,
        hip=True, pattern="brick", chimney="#b5b0a4", chimneys=[(1.0, 5.4, 11.9), (5.0, 6.0, 11.2)], outer=(), rear=[(2.0, 2.0, 6.4, 1.4, "#4a4038"), (6.0, 1.8, 6.4, 1.4, "#4a4038"), (2.0, 2.0, 3.6, 1.4, "#4a4038")], seen="the front and the right side", over=.05)
    cement, lime2 = "#7f7d76", "#dcdad2"
    b = windows([(2.0, 1.5, 6.45, 7.9, 2), (2.0, 1.5, 3.7, 5.1, 2), (2.0, 1.4, .9, 2.1, 2)], WHITE) + windows([(5.7, 1.6, 5.8, 7.9, 2), (5.6, 2.0, 3.0, 5.0, 2), (5.6, 1.4, .9, 2.0, 2)], WHITE, 1.4) + [slab(3.9, 7.7, 1.355, 1.4, 0, 8.3, lime2), slab(-.02, 3.9, -.03, 0, 0, 2.5, lime2), slab(3.9, 3.93, .0, 1.4, 2.5, 8.3, lime2)]
    b += [slab(3.945, 7.715, -.05, 1.4, y - .18, y, "#c5c0b2") for y in (2.8, 5.6)] + [slab(3.95, 7.65, -.03, .03, 5.65, 6.6, "#d9d6d0"), slab(4.0, 5.4, -.06, -.03, 5.7, 6.7, "#d8a0b4"), slab(3.95, 7.65, -.03, .03, 2.85, 3.8, "#6d3a34"), slab(7.35, 7.7, .012, .35, 0, 8.45, cement)] + [slab(3.9, 7.7, -.1, 1.4, 8.45, 8.52, "#a5744a", pattern="timber")]
    N = side(7.7, 10.1)
    b += [on(N, 1.4, 10.1, 0, 2.6, lime2, out=.02), on(N, 5.6, 6.6, .1, 2.0, "#7a2f2c", out=.05), face(N, [(0, 8.45), (10.1, 8.45), (5.05, 10.85)], "#cfc4a4", out=.02, pattern="brick")] + window_on(N, 5.05, .9, 9.3, 10.0, "#6d5a4a", across=1, out=.07)
    b += clump(5.4, -3.4, 5.0, 3.6, "#6d8044", "#8a9c5c") + clump(2.4, -3.8, 4.0, 3.0, "#76884c", "#8a9c5c") + clump(7.6, -3.0, 3.0, 2.8, "#5f7a3c", "#7a9050") + spruce(9.0, .8, 2.2, 3.0, "#4a6a3a") + thujas(10.2, 12.0, -1.4, 3.2, 3, ("#4a7038", "#557a40"), 1.0)
    b += [slab(12.4, 12.46, -2.6 + .17 * k, -2.48 + .17 * k, .1, 1.3, "#6d4438") for k in range(96)] + [slab(12.46, 12.5, -2.6, 13.8, y, y + .07, "#6d4438") for y in (.3, 1.0)]
    kop(po, "439610241", "Szary dom z białymi loggiami na zakręcie, ul. Porzeczkowa 26", KOSTKA + ": raw grey cement in front, whitewashed loggias and ground floor, blankets airing over the balustrade; the gable, turned to Agrestowa, is blank dark grey with a single brown door and a triangle of yellowish blocks under the roof. A brown picket fence runs round the corner.", [22.9658855, 53.8503180], 7.7, 10.1, 3.9, 1.4, 8.5, 10.85, cement, "#9a9a96", WHITE, b, mirror=True,
        chimney="#8f8a80", chimneys=[(1.0, 5.4, 11.9)], outer=(), rear=[(2.0, 1.6, 6.4, 1.4), (5.8, 1.4, 6.4, 1.4), (2.0, 1.6, 3.6, 1.4)], plinth=.02, seen="the front over the bushes and the whole left gable")


def dict_cone(t, d):
    return [dict(rect_m=[t - .5, t + .5, d - .5, d + .5], from_m=0, to_m=1.7, shape="cone", color="#5a8040")]


def porzeczkowa_west(street):
    """The side of the odd numbers, from the south; July 2012 again."""
    po = street("ulica Porzeczkowa", "2012-07")
    # 5 and its neighbour in siding
    brickw, honey, gum, tin = "#cbc6b4", "#8a6244", "#6a7a80", "#8f8a84"
    b = windows([(2.05, 1.75, 6.45, 7.9, 2), (2.05, 1.8, 3.35, 4.95, 2), (2.1, 2.5, .75, 1.95, 3)], WHITE) + windows([(2.2, .85, 8.7, 9.25, 1)], "#4a3a34") + windows([(6.0, 1.3, 5.6, 7.9, 2), (6.0, 1.5, 2.6, 4.9, 2), (6.0, 1.4, .6, 1.8, 2)], WHITE, 1.4) + windows([(5.9, .8, 8.7, 9.2, 1)], "#4a3a34", 1.4)
    b += loggias(4.1, 8.0, 1.4, (2.5, 5.5), "pales", honey, "#b5aa94", 1.05, (.2, brickw, 9.3)) + [q for y in (3.35, 6.35) for t in (4.7, 5.9, 7.0) for q in pots(t, t + .7, -.12, y, 2, "#c83c44")] + [slab(7.94, 8.1, -.12, 0, 0, 9.3, gum), slab(-.06, .06, -.05, 0, 0, 9.3, gum)]
    b += [slab(8.0, 9.3, 4.7, 7.9, 2.4, 2.6, "#b5b0a4")] + [slab(8.05, 9.25, 4.7 - .3 * (k + 1), 4.7 - .3 * k, -.2, 2.5 * (9 - k) / 10, "#b5b0a4") for k in range(9)] + [slab(8.0, 9.0, 5.4, 7.4, 5.35, 5.5, "#b5b0a4"), slab(8.95, 9.0, 5.4, 7.4, 5.5, 6.4, "#8a4a3c")] + [on(side(8.0, 10.1), 5.6, 6.5, 2.6, 4.7, "#5f3a2c", out=.05), on(side(8.0, 10.1), 5.7, 6.5, 5.5, 7.4, "#6d4434", out=.05)]
    b += clump(7.4, -1.6, 1.8, 1.9, "#6d9a3c", "#85ae4e") + tree(-.3, -2.0, 3.0, 1.0, 3.2, ("#6d9a3c", "#85ae4e", "#5f8a34")) + lane((0, -4.6), (14.0, -4.6), "iron", "#6d3f34", None, ("#a59a8c", .12), 1.35, 3.4) + thujas(9.6, 13.4, 3.0, 2.4, 5, ("#5a8a3a", "#6a9a48"), .8)
    kop(po, "439609665", "Dom z białej cegły z geranium na drewnianych balkonach, ul. Porzeczkowa 5", KOSTKA + ", its walls of pale silicate brick left bare: two loggias with honey-brown timber pales hung with geraniums, white windows, attic slits, and along the free side concrete stairs up to the door with a little balcony over it; brown iron bars in front.",
        [22.9645979, 53.8493574], 9.3, 10.1, 4.1, 1.4, 9.4, 11.5, brickw, "#7a5a50", WHITE, b, mirror=True, ww=8.0, pattern="brick", chimney="#cfcabc", chimneys=[(3.4, 5.4, 12.3)], outer=[(4.8, .9, 8.5, 1.2), (2.6, .9, .9, 1.0)], rear=[(2.0, 1.6, 6.5, 1.4), (2.0, 1.6, 3.4, 1.4), (5.8, 1.6, 6.5, 1.4)], seen="the front and the left gable")
    siding, base222, shutter, snowy = "#b9c4ca", "#a5a89c", "#6d4a40", "#e0e2e0"
    b = windows([(2.2, 1.35, 6.05, 7.5, 2)], "#5a3a34") + windows([(2.2, 1.3, 3.25, 4.6, 2), (2.2, 1.45, .8, 1.95, 2)], WHITE) + windows([(2.3, .75, 8.4, 8.8, 1)], "#5a4440") + windows([(6.6, .9, 8.5, 8.95, 1)], "#5a4440", 1.4) + windows([(6.0, 1.7, 5.7, 7.6, 2), (6.0, 1.7, 2.9, 4.8, 2)], WHITE, 1.4)
    b += [slab(0, 4.4, -.025, 0, 2.3 + .24 * k, 2.32 + .24 * k, "#9aa8b0") for k in range(29)] + loggias(4.4, 7.7, 1.4, (2.35, 5.1), "boards", shutter, "#cfd2d0", 1.0, (.25, "#8f8a80", 9.2)) + [*dish(4.3, -.5, 5.2, .42), slab(7.62, 7.8, -.12, 0, 0, 9.2, "#6d3a30")]
    b += lane((-.2, -4.6), (4.2, -4.6), "pales", "#7a4a40", None, None, 1.3, 2.2) + lane((4.2, -4.6), (12.4, -4.6), "mesh", "#6d4036", None, None, 1.35, 1.4) + clump(10.0, -1.0, 2.8, 2.0, "#7a8f48", "#94a85c")
    kop(po, "439610222", "Dom w błękitnoszarym sidingu z balkonami z desek, ul. Porzeczkowa 7", KOSTKA + ", clad in pale blue-grey siding, the gable in white: windows of mixed colours, two loggias at the outer corner with dark level boards behind a concrete pillar. The number is guessed from its neighbours.", [22.9646646, 53.8494218], 7.7, 10.1, 4.4, 1.4, 9.3, 11.4, siding, "#6d4a44", WHITE, b, foot=(2.3, base222), side_color=snowy,
        chimneys=[(2.6, 5.4, 12.2)], outer=[(5.4, .9, 8.5, 1.1), (6.4, .9, 3.4, 1.2)], rear=[(2.0, 1.6, 6.0, 1.4), (2.0, 1.6, 3.3, 1.4), (5.8, 1.6, 6.0, 1.4)], seen="the front and a slant of the right gable")
    # green siding and terracotta
    pistach, snow, mast = "#c0ccb0", "#e2e3de", "#7a8a94"
    b = windows([(1.4, 1.4, 6.3, 7.7, 2), (1.4, 1.4, 3.5, 4.9, 2), (4.95, 2.2, 5.3, 7.6, 3), (4.95, 2.2, 2.6, 4.7, 3), (2.0, 1.5, .8, 1.9, 2), (5.0, 1.6, .8, 1.9, 2)], WHITE) + windows([(5.3, .9, 8.3, 8.85, 1), (1.6, .8, 8.3, 8.85, 1)], "#6d6a5a")
    b += [slab(0, 6.9, -.02, -.0, 2.3 + .25 * k, 2.32 + .25 * k, "#a8b498") for k in range(28)] + [p for y in (2.35, 5.15) for p in deck(3.2, 7.0, y, -1.1, 0, "iron", mast, "#c9c8c0", .95)] + [*dish(7.2, -.3, 5.9, .42, color="#33485a")]
    T = side(6.9, 10.3)
    b += [on(T, 4.7, 5.6, 2.6, 4.6, "#5a8090", out=.05), slab(6.9, 8.1, 4.6, 6.9, 2.4, 2.58, "#a5a298")] + [slab(6.95, 8.05, 4.6 - .3 * (k + 1), 4.6 - .3 * k, -.2, 2.5 * (9 - k) / 10, "#a5a298") for k in range(9)] + window_on(T, 6.0, .7, 6.4, 7.3, "#6d5a4a", across=1) + window_on(T, 6.0, .7, 3.4, 4.3, "#6d5a4a", across=1)
    b += [q for t, d, w_, y in ((.6, -2.4, 2.4, 8.6),) for q in thujas(t - .1, t + .1, d - 1.2, y, 1, ("#5f7f34",), w_)] + clump(.7, -2.4, 3.4, 4.2, "#6d8f3c", "#5a7a30") + spruce(9.6, -2.0, 4.6, 9.4, "#35503a") + lane((0, -5.0), (13.4, -5.0), "iron", "#8f949a", None, ("#a5a298", .12), 1.35, 2.7)
    kop(po, "439610445", "Seledynowy dom w sidingu za wielką tują, ul. Porzeczkowa 9", KOSTKA + ", clad in pale green siding in front and white on the gable: white windows, two balconies of thin grey iron, attic slits, a blue door at the side; half of it stands behind a huge thuja. The number is guessed from its neighbours.", [22.9648031, 53.8495511], 8.1, 10.3, 5, 0, 9.25, 11.2, pistach, "#6d4a44", WHITE, b, mirror=True, ww=6.9, foot=(2.25, "#b5b0a0"), side_color=snow,
        chimneys=[(2.6, 5.4, 12.0)], outer=(), rear=[(2.0, 1.6, 6.3, 1.4), (5.0, 1.6, 6.3, 1.4), (2.0, 1.6, 3.5, 1.4)], seen="the front past the thuja and the left gable")
    terra, garnet, cocoa = "#c08a62", "#5f2a30", "#6d4030"
    b = windows([(1.2, 1.3, 6.4, 7.8, 2), (1.2, 1.3, 3.55, 4.95, 2), (4.4, 2.2, 5.35, 7.85, 3), (4.4, 2.2, 2.55, 4.85, 2), (4.6, 1.5, .8, 1.9, 2), (1.2, 1.3, .8, 1.9, 2)], cocoa) + windows([(1.4, .7, 8.4, 9.0, 1), (4.7, .65, 8.4, 9.0, 1)], cocoa)
    b += [p for y in (2.3, 5.1) for p in deck(2.6, 6.3, y, -1.1, 0, "iron", "#5a3a30", "#d5c5ae", .95)] + pots(2.8, 3.5, -1.0, 5.95, 2, "#d04a40") + pots(5.2, 6.0, -1.0, 5.95, 2, "#d04a40") + pots(3.0, 3.8, -1.0, 3.15, 2, "#c84a50") + [*dish(2.3, -.5, 6.7, .6), slab(6.7, 6.88, -.12, 0, 0, 9.4, "#5a3028")]
    b += thujas(7.5, 7.6, -1.6, 3.4, 1, ("#5f8a50",), 1.8) + thujas(8.6, 9.6, -3.2, 2.7, 2, ("#6d8a40", "#7a9448"), 1.1) + clump(3.0, -2.4, 1.7, 1.2, "#7aa044", "#94b45c") + [dict(rect_m=[2.6, 5.0, -3.9, -2.8], from_m=0, to_m=.45, shape="bush", color="#8a7a5a", top="#7a9a4c")] + lane((0, -5.0), (9.6, -5.0), "iron", "#5a332c", None, ("#8f8c84", .12), 1.35, 2.5) + lane((9.6, -5.0), (12.6, -5.0), "boards", "#5a3a30", None, None, 1.7, 1.5)
    kop(po, "439610104", "Dom w kolorze terakoty z geranium, ul. Porzeczkowa 11", KOSTKA + ": terracotta render on a garnet foot, brown windows, two balconies of dark iron with boxes of geraniums, a big satellite dish, a clipped lawn with a round bed; behind it a lower extension.", [22.9648615, 53.8496080], 6.8, 13.8, 5, 0, 9.2, 11.2, terra, "#6d4038", cocoa, b, main=10.2, annex=((-1, 9, 7.8),), foot=(2.2, garnet),
        chimneys=[(2.2, 5.4, 12.1)], outer=[(5.0, .9, 6.4, 1.2, cocoa), (5.0, .9, 3.6, 1.2, cocoa), (8.6, .9, 6.4, 1.2, cocoa)], rear=[(3.4, 1.6, 4.6, 1.4, cocoa)], seen="the front and a slant of the right gable")
    # 13 and 15
    gross, putty, tarred, glassb = "#bfbab0", "#a39f90", "#4a3a34", "#5d6d7a"
    b, low = tent(8.1, 11.0, (3.9, 10.25), (8.35, 7.35), gross, "#9aa0a2", "#6d4a38", front=.9, out=1.55, over=(.0, .55), verge="#5a4038")
    b = [dict(q, pattern="brick") if q["color"] == gross else q for q in b] + [dict(body([(5.0, 2.6), (8.1, 2.6), (8.1, 7.25), (5.0, 9.4)], 0, .9, gross), pattern="brick"), slab(5.0, 8.1, 0, .9, 0, 2.6, putty), face(((0, .9), (30, .9)), [(3.35, 7.9), (4.75, 7.9), (4.75, 8.35), (4.1, 8.9), (3.35, 8.6)], WHITE, out=.05), face(((0, .9), (30, .9)), [(3.42, 7.97), (4.68, 7.97), (4.68, 8.3), (4.1, 8.8), (3.42, 8.53)], glassb, out=.07)]
    b += windows([(6.7, 1.4, 6.1, 7.2, 2), (6.4, .9, 3.6, 4.9, 1), (6.9, 1.2, 1.0, 2.2, 2)], WHITE) + windows([(2.4, 2.2, 5.7, 7.4, 3), (2.4, 2.2, 2.9, 4.9, 3), (2.4, 1.5, .9, 2.0, 2)], WHITE, .9) + [p for y in (2.7, 5.4) for p in deck(.0, 5.0, y, -.5, .9, "boards", tarred, "#c9c5b8", 1.0)] + [slab(0, 5.0, .85, .9, 0, 2.55, putty)]
    b += [body([(-.0, 8.0), (2.6, 8.0), (2.6, 9.0), (.0, 9.0)], .95, 10.9, gross), sheet(-.02, 3.0, .7, 5.6, 8.75, 11.0, "#9aa0a2", over=0), sheet(-.02, 3.0, 5.6, 11.1, 11.0, 8.6, "#9aa0a2", over=0)]
    b += [on(side(8.1, 11), 0, 11, 2.6, 7.2, "#d5d3ca", out=.02, pattern="brick"), pitch(5.7, 9.3, 7.3, 8.4, 4.6, 5.9, "#5a4a40", .3), slab(7.2, 7.26, 4.75, 5.75, 8.05, 8.45, WHITE)] + spruce(2.6, -2.4, 3.8, 8.4, "#5a7f74") + thujas(4.3, 4.5, -2.4, 6.4, 1, ("#6d7f3a",), 2.2) + spruce(8.6, -2.6, 6.0, 10.4, "#4a6a48")
    b += lane((-.1, -5.0), (13.6, -5.0), "pales", "#3f302a", "#d9d6cc", ("#a59f94", .12), 1.45, 3.4, "#2c3a4a") + [slab(13.7, 17.4, -5.05, -5.0, .2 + .32 * k, .46 + .32 * k, "#4a342c") for k in range(4)]
    po("439610528", "Dom z białych bloczków z łamanym szczytem, ul. Porzeczkowa 13", "the left half of a pair, unlike the other: bare pale blocks above grey render, a gable to the street with its peak cut flat and slanted, a many-sided window in it over balconies with black level boards, pale sheet roof with a little eyebrow dormer; a pine and a spruce hide much of it behind dark pales and white posts. "
       "The number is guessed from its neighbour.", [22.9649790, 53.8497389], 8.1, 12.5, colors(gross, "#9aa0a2", WHITE, putty, chimney="#d5d2c8"), low, [flat([.2, 7.9, 1.2, 10.7], "#9aa0a2", low + .1)], b, mirror=True, low=[(-1, 5.0, -1, .9, .05), (5.0, 9, -1, .9, 2.55), (-1, 4.2, 11.05, 13.5, 6.9), (4.2, 9, 11.05, 13.5, .05)], chimneys=[(1.4, 6.4, 12.0)], outer=(), rear=[(2.4, 1.6, 4.6, 1.4)],
       seen="the front between the trees and the left side", over=.05)
    amber, crimson, mahog, brickroof = "#d09848", "#a02c38", "#5a332a", "#8a4a48"
    b = windows([(2.2, 2.1, 6.6, 8.0, 3), (2.2, 2.1, 3.7, 5.1, 3), (2.0, 1.6, 1.0, 2.1, 2)], "#4a4a4c") + windows([(5.9, .9, 9.3, 9.85, 1)], mahog, 0) + windows([(5.7, 1.6, 5.6, 7.7, 2), (5.8, 1.7, 2.9, 4.8, 2), (5.8, 1.4, .8, 2.0, 2)], "#5a4a40", 1.4)
    b += [body([(4.4, 8.4), (7.9, 8.4), (7.9, 9.2), (6.0, 11.45), (4.4, 9.4)], 0, 1.4, amber)] + loggias(4.4, 7.9, 1.4, (2.65,), "pales", mahog, "#a53a3c", 1.0) + [slab(4.4, 9.4, -.6, 1.4, 5.4, 5.6, amber)] + fins(4.45, 9.35, -.55, 5.6, 1.0, "pales", mahog) + posts((9.28,), -.55, 7.4, mahog, .12, 5.6) + posts((6.2,), -.55, 8.4, mahog, .1, 5.6)
    U = side(7.9, 10)
    b += [slab(7.9, 9.4, -.6, 10.0, 5.4, 5.6, amber)] + [slab(9.33, 9.38, -.5 + .2 * k, -.38 + .2 * k, 5.66, 6.6, mahog) for k in range(52)] + [slab(9.28, 9.34, -.55, 9.95, y, y + .08, mahog) for y in (5.75, 6.4)] + posts((9.28,), 3.0, 7.4, mahog, .12, 5.6) + posts((9.28,), 6.5, 7.4, mahog, .12, 5.6) + posts((9.28,), 9.8, 7.4, mahog, .12, 5.6)
    b += window_on(U, 5.6, .7, 3.6, 4.6, mahog, across=1) + window_on(U, 7.8, .9, 3.6, 4.6, mahog, across=1) + [face(U, [(3.2 + .28 * c, 4.2 + .28 * z) for c, z in ((-.38, -.92), (.38, -.92), (.92, -.38), (.92, .38), (.38, .92), (-.38, .92), (-.92, .38), (-.92, -.38))], mahog, out=.05), on(U, 0, 10, 0, 2.6, crimson, out=.02), on(U, 4.4, 5.3, 2.7, 4.7, mahog, out=.05)]
    b += [slab(7.95, 9.0, 1.2 + .3 * k, 1.5 + .3 * k, -.2, 2.65 * (k + 1) / 11, mahog) for k in range(11)] + [slab(8.98, 9.03, 1.3 + .6 * k, 1.35 + .6 * k, .3 + .5 * k, 1.3 + .5 * k, mahog) for k in range(6)] + window_on(U, 7.4, 1.0, 1.0, 1.7, mahog)
    b += spruce(.4, -1.2, 1.8, 2.2, "#7a9a94") + clump(5.6, -1.0, 2.2, 2.2, "#5a7a3a", "#74944a") + spruce(3.4, -2.2, 2.0, 2.6, "#7d9a98") + thujas(9.9, 13.4, .6, 1.8, 7, ("#4a7034", "#5a7f3e"), .7) + clump(11.6, -2.6, 1.8, 1.1, "#8aa05a", "#c5cda8") + lane((0, -5.0), (13.8, -5.0), "pales", "#a53c2c", "#a5522f", ("#a5522f", .3), 1.35, 3.0, "#8a3a30")
    kop(po, "439610365", "Pomarańczowy dom z długą galerią pod dachem, ul. Porzeczkowa 15", KOPERTA + ": amber-orange over a crimson ground floor, dark grey and brown frames; the upper balcony with upright mahogany pales turns the corner and runs the whole length of the side under the brown-red roof on timber posts, over dark stairs, small windows and a porthole.", [22.9650423, 53.8498004], 7.9, 10.0, 4.4, 1.4, 8.75, 11.2, amber, brickroof, "#4a4a4c", b,
        peak=((6.0, 11.55), 1.25, (4.3, 9.2), 1.9, -.75, "#c58a50", "#b04a48"), foot=(2.6, crimson), chimneys=[(1.6, 6.0, 12.2)], outer=(), rear=[(2.0, 1.6, 6.5, 1.4), (2.0, 1.6, 3.7, 1.4), (5.8, 1.4, 6.5, 1.4)], seen="the front and the right side")
    # 15a and 17a: the timber-clad pair
    def cross(way, name, what, anchor, mirror, wall, frame, w0, peak, wins, gate_, decor, **more):
        """Half of the pair clad in boards: a low sheet roof with the ridge along the street and across it a broad gable for the attic."""
        apex, hi = peak
        b = [body([(w0, 6.1), (7.35, 6.1), (7.35, 7.75), (apex, hi - .1), (w0, 7.75)], .5, 11.4, wall), pitch(w0 - .55, 7.55, apex, hi, .0, 11.9, "#8f979a"), pitch(apex, hi, 7.9, 7.55, .0, 11.9, "#8f979a"), pitch(w0 - .55, 7.43, apex, hi - .12, -.05, .0, "#8f9a94", .24), pitch(apex, hi - .12, 7.9, 7.43, -.05, .0, "#8f9a94", .24)]
        line = lambda y, a, z, d: slab(a, z, d - .015, d, y, y + .02, more["seam"])  # noqa: E731
        b += [line(2.9 + .24 * k, 0, 8.5, .0) for k in range(13)] + [line(6.5 + .24 * k, w0, 7.35, .5) for k in range(6)] + windows(wins[0], frame, .5) + windows(wins[1], frame) + [slab(0, 8.5, -.03, 0, 2.55, 2.68, more["strip"]), slab(-.4, 8.9, -.52, -.4, 6.0, 6.18, "#5a4a42"), slab(8.42, 8.54, -.1, .02, .1, 6.1, "#4a3a34")] + gate_
        fl = [face(((0, 12), (0, 0)), [(0, 6.1), (12, 6.1), (6, 9.7)], wall, out=0, near=-.12)]
        po(way, name, what, anchor, 8.5, 12.0, colors(wall, "#8f979a", frame, "#6d4a40", chimney="#8a4438"), 6.15, [flat([.1, 8.4, .1, 11.9], "#8f979a", 6.17)], halfhip(8.5, 12.0, 6.15, 9.75, "#8f979a", "right", over=.6, hip=3.4) + fl + b + decor, mirror=mirror, ground=(2.6, more["base"]), chimneys=[(.5, 6.0, 11.0)],
           outer=more["outer"], rear=[(2.4, 1.8, 3.5, 1.4, frame), (6.0, 1.8, 3.5, 1.4, frame), (4.0, 1.6, .3, 2.2, frame)], seen=more["seen"], over=.05)
    cherry, amberf, clinker = "#8a4a34", "#c08a3c", "#6a3d34"
    b = lane((-.1, -4.7), (4.4, -4.7), "pales", "#a5383c", "#b05a42", ("#b05a42", .35), 1.35, 2.2, "#8a4034") + lane((4.4, -4.7), (12.4, -4.7), "pales", "#a5383c", "#b05a42", None, 1.4, 4.0, "#8a4034") + spruce(3.3, -1.6, 2.6, 5.0, "#6d8a84") + clump(7.6, -1.0, 1.6, 1.5, "#7a9a4a", "#d0d8c0") + clump(8.2, -1.8, .7, .8, "#c83c3c", "#d85048")
    Z = side(8.5, 12)
    b += [slab(8.5, 10.1, 3.38, 9.62, 2.6, 2.78, "#6d4a38"), sheet(8.4, 10.4, 3.0, 9.9, 5.0, 5.1, "#8f979a", over=0)] + [slab(10.0, 10.12, d, d + .12, 0, 5.0, "#a05a3c") for d in (3.4, 5.4, 7.4, 9.4)] + [slab(10.02, 10.08, 3.4, 9.5, 2.95 + .25 * k, 3.07 + .25 * k, "#a05a3c") for k in range(4)] + [slab(8.6, 10.0, 3.4 - .3 * (k + 1), 3.4 - .3 * k, 2.6 * (9 - k) / 10 - .1, 2.6 * (9 - k) / 10, "#7a4a36") for k in range(9)]
    b += window_on(Z, 2.0, 1.2, 3.5, 4.9, amberf) + [on(Z, 5.6, 6.6, 2.8, 4.8, "#a0602f", out=.05), slab(6.6, 8.4, 4.6, 7.2, 6.6, 8.0, cherry), sheet(6.4, 8.8, 4.4, 5.9, 8.0, 8.7, "#8f979a", over=.05), sheet(6.4, 8.8, 5.9, 7.4, 8.7, 8.0, "#8f979a", over=.05)] + window_on(((8.4, 4.6), (8.4, 7.2)), 1.3, 1.1, 6.8, 7.8, amberf)
    cross("439610029", "Wiśniowobrązowy dom z desek z bursztynowymi oknami, ul. Porzeczkowa 15a", "the left half of a pair clad in level boards stained cherry-brown over a clinker ground floor: amber window frames, a low roof of grey corrugated sheet crossed by a broad gable, a crimson garage door under a tiled canopy, a timber porch with stairs along the side; red pales between orange brick piers.", [22.9651860, 53.8499685], True, cherry, amberf, .55, (4.05, 9.85),
          ([(5.45, 1.15, 6.55, 7.75, 2), (2.9, 1.15, 6.55, 7.7, 2)], [(5.8, 2.0, 3.45, 4.95, 3), (2.25, 1.9, 3.45, 4.95, 2), (2.2, 1.4, 1.0, 2.0, 2)]), gate(6.0, 2.3, 2.15, "#8a2a30") + [sheet(4.6, 8.0, -1.0, 0, 2.35, 2.85, "#6d3a34", over=.05), slab(4.8, 4.9, -.9, -.8, 0, 2.35, clinker), slab(7.75, 7.85, -.9, -.8, 0, 2.35, clinker)], b, seam="#74402e", strip="#5a332a", base=clinker, outer=(), seen="the front and the left side")
    linen, coffee = "#cfc6ac", "#4a322a"
    b = tree(.8, -2.4, 4.6, .5, 4.0, ("#c5c8a0", "#a8b47c", "#d5d8b8"), "#8a7a64") + lane((0, -4.7), (9.4, -4.7), "iron", "#2c2c2e", None, ("#a5a298", .12), 1.45, 3.1) + lane((9.4, -4.7), (15.0, -4.7), "iron", "#2c2c2e", None, None, 1.4, 1.9) + [*dish(7.8, -.5, 5.3, .45), sheet(8.5, 10.0, 3.2, 6.4, 4.9, 5.0, "#8f979a", over=0), slab(8.5, 9.92, 3.37, 6.22, 2.5, 2.7, "#8a8076")]
    b += [slab(8.6, 9.8, 3.4 - .3 * (k + 1), 3.4 - .3 * k, 2.6 * (9 - k) / 10 - .1, 2.6 * (9 - k) / 10, "#3a3432") for k in range(9)] + [slab(9.8, 9.9, d, d + .1, 0, 4.9, coffee) for d in (3.4, 6.1)] + [on(side(8.5, 12), 4.2, 5.1, 2.7, 4.7, coffee, out=.05)]
    cross("439610088", "Kremowy dom w sidingu z szeroką lukarną, ul. Porzeczkowa 17a", "the right half of the pair, clad in cream boards over the same clinker ground floor: dark brown windows, the broad attic gable, a dark garage door, a satellite dish, black stairs under a little roof at the side; a variegated maple and black iron panels.", [22.9652518, 53.8500344], False, linen, coffee, .55, (4.0, 9.85),
          ([(2.6, 1.2, 6.5, 7.7, 2), (5.5, 1.15, 6.5, 7.7, 2)], [(2.4, 2.0, 3.45, 4.95, 3), (5.85, 2.0, 3.5, 4.95, 3), (2.2, 1.4, 1.0, 2.0, 2)]), gate(5.95, 2.3, 2.2, "#3f2f2a"), b, seam="#b5ab90", strip="#4a3a34", base="#6a4238", outer=[(8.4, 1.1, 3.5, 1.3, coffee), (1.6, 1.1, 3.5, 1.3, coffee)], seen="the front")
    # 19 and 21
    raw19, wine19, claret, clinkr = "#c5c1b4", "#6d2f30", "#9a3c34", "#8a4438"
    b = windows([(2.3, 2.3, 6.9, 8.4, 3), (2.4, 2.4, 3.7, 5.2, 3)], wine19) + windows([(5.0, 1.0, 9.0, 9.35, 1)], "#6d5a50") + windows([(6.1, 2.0, 6.0, 8.2, 2), (6.1, 1.8, 3.2, 5.2, 2)], wine19, 1.4) + [slab(0, 4.0, -.04, 0, 0, 2.7, clinkr, pattern="brick"), sheet(.3, 5.6, -1.2, .0, 2.4, 3.2, "#b8553c", over=.05), slab(.45, 1.7, -1.1, -.02, 0, .9, clinkr, pattern="brick"), slab(2.2, 5.4, -1.1, -1.0, .05, 1.1, clinkr, pattern="brick")] + posts((.5, 2.2, 5.3), -1.1, 2.45, clinkr, .3)
    b += [slab(.9, 1.9, -.06, -.04, .1, 2.2, "#4a2a26"), slab(2.6, 4.0, -.06, -.04, .9, 2.0, "#3a4448")] + [slab(4.0, 8.115, -.2, 1.4, y - .18, y, "#a5a194") for y in (2.95, 5.8)] + [slab(4.0, 8.1, -.2, 1.4, 9.3, 9.42, "#a5764e", pattern="timber"), slab(7.8, 8.1, .012, .3, 0, 9.3, raw19), slab(0, 8.1, 1.37, 1.4, 0, 2.7, clinkr)] + [slab(0, 4.0, -.02, 0, y, y + .22, "#b56a4a") for y in (5.55, 8.5)]
    b += foliage([[4.1, 8.0, .6, 8.2], [3.4, 5.0, 4.4, 7.2]], d=-.35, size=.62, colors=("#4a6a30", "#5a7a38", "#3f5f2a")) + tree(8.2, -2.2, 5.0, 1.0, 7.4, ("#8aa05c", "#94a868", "#7a9050"), "#c5c2b6") + clump(2.6, -2.2, 1.8, 2.2, "#6d9044", "#c83c78") + clump(5.2, -2.0, 1.4, 1.2, "#6d9044", "#d04a88") + lane((0, -4.8), (13.2, -4.8), "pales", "#4a322c", "#a85238", ("#a85238", .3), 1.4, 3.3, "#b56a50")
    kop(po, "439610377", "Dom z bloczków w winorośli z ceglanym gankiem, ul. Porzeczkowa 19", KOSTKA + ": big pale blocks left bare over a clinker ground floor, wine-red windows, open loggias with timber ceilings lost in creeper and birch, before the entrance a brick porch under red tiles with mallows and roses; dark pales between orange brick piers.", [22.9653610, 53.8501553], 9.3, 9.9, 4.0, 1.4, 9.65, 11.9, raw19, "#6d4440", wine19, b, mirror=True, ww=8.1, pattern="brick",
        chimneys=[(5.4, 5.4, 12.6)], outer=[(4.4, 1.0, 6.6, 1.2, wine19), (4.4, 1.0, 3.8, 1.2, wine19)], rear=[(2.2, 1.8, 6.8, 1.4, wine19), (2.2, 1.8, 3.8, 1.4, wine19)], seen="the front past the birch")
    corn, mauve, slate21, cream21 = "#d8b660", "#8a5a54", "#3f3532", "#d9d2bc"
    b = windows([(2.4, 2.05, 6.95, 8.35, 3), (2.4, 2.1, 3.7, 5.2, 3), (6.7, 1.7, 1.0, 2.2, 2)], WHITE) + windows([(2.3, 1.5, 9.35, 9.7, 1)], "#8a7a50") + [slab(1.05, 3.6, -.07, 0, .05, 2.25, "#3f2a24")] + [slab(1.05, 3.6, -.09, -.07, .45 * k, .45 * k + .03, "#2f201c") for k in range(1, 5)] + windows([(6.35, .75, 9.9, 10.75, 1)], "#5a3a34", 1.3) + windows([(6.5, 1.8, 5.8, 8.2, 2), (6.5, 1.7, 2.9, 5.1, 2)], WHITE, 1.3)
    b += loggias(4.5, 7.9, 1.3, (2.7, 5.6), "iron", "#5a3a34", cream21, .95) + [slab(7.9, 9.5, -.1, 1.3, 5.42, 5.6, cream21)] + pots(4.7, 7.7, -.14, 2.95, 9, "#c83c44", "#e6d8d8") + [*dish(6.0, -.35, 7.0, .55), slab(4.42, 4.6, -.1, 0, 0, 9.5, "#7a3a34")]
    K = side(7.9, 9.9)
    b += [on(K, 5.2, 6.1, 2.8, 4.8, "#4a5a50", out=.05), slab(7.9, 9.2, 4.6, 7.0, 2.68, 2.8, "#a59488"), on(K, 0, 9.9, 0, 2.65, mauve, out=.02), on(K, 6.4, 7.4, .1, 2.0, "#4a2f28", out=.05)] + [slab(7.95, 9.15, 4.6 - .3 * (k + 1), 4.6 - .3 * k, -.2 if k > 4 else 2.6 * (10 - k) / 11 - .3, 2.6 * (10 - k) / 11, "#a59488") for k in range(10)] + rail(8.0, 9.15, 6.95, 2.75, .9, "#4a3630", .16) + [slab(9.12, 9.17, 1.7 + .5 * k, 1.74 + .5 * k, .25 + .42 * k, 1.2 + .42 * k, "#4a3630") for k in range(6)]
    b += [q for k in range(6) for q in clump(3.4 + 1.1 * k, -2.6 + .2 * (k % 2), 1.5, .7 + .12 * (k % 3), "#6d8f44", ("#c84a50", "#d8a050", "#c878a0")[k % 3])] + [slab(12.0 + .7 * k, 12.75 + .7 * k, .6, 1.5, 0, 1.0 + .5 * (1 - abs(k - 2) / 3), ("#a58a68", "#b59a78")[k % 2], shape="bush", top="#c5ab88") for k in range(5)] + lane((0, -4.8), (16.2, -4.8), "iron", "#4a332c", None, ("#a59f94", .1), 1.35, 3.0)
    kop(po, "439610167", "Żółty dom pod ciemnym łamanym dachem, ul. Porzeczkowa 21", KOPERTA + ": corn-yellow over a mauve-brown foot, white windows in threes, thin brown iron with rows of geraniums in the loggias, a satellite dish, a huge dark roof falling down the free side over outside stairs and a wall dormer near the back; a flower garden and brown bars.", [22.9654241, 53.8502232], 7.9, 9.9, 4.5, 1.3, 9.45, 11.9, corn, slate21, WHITE, b,
        peak=((6.2, 12.1), 1.95, (4.5, 9.3), 1.4, -.6, "#6d5244", "#4a332c"), foot=(2.6, mauve), chimneys=[(3.9, 5.6, 12.9)], outer=[(8.4, 1.0, 3.6, 1.2)], rear=[(2.2, 1.6, 6.8, 1.4), (2.2, 1.6, 3.7, 1.4), (5.8, 1.4, 6.8, 1.4)], seen="the front and the right side")


def sloneczna_east(street):
    """The side of the odd numbers, from the south."""
    sl = street("ulica Słoneczna")
    # the pair under one low gable at the corner
    chalk, flagst, wood, asph, grey = "#dcd8cf", "#7d4c38", "#4a2f28", "#3a3836", "#a9adb3"
    b = [body([(0, 7.5), (8.55, 7.5), (8.55, 8.2), (0, 9.95)], 1.3, 10.5, chalk), pitch(0, 9.98, 10.0, 7.95, .3, 11.0, asph), pitch(0, 9.86, 10.0, 7.83, .24, .3, "#2f2c2a", .24)] + windows([(1.7, 1.8, 7.0, 8.2, 2), (6.2, 1.7, 5.7, 7.0, 2), (1.75, 1.75, 4.4, 5.7, 2), (6.2, 1.7, 3.1, 4.6, 2)], wood, 1.3) + windows([(3.05, .75, 3.6, 5.7, 1)], wood, 1.3)
    b += [slab(2.65, 3.55, 1.27, 1.3, 6.2, 8.3, "#a5a6a0"), slab(.1, 4.6, 1.28, 1.3, 6.0, 6.12, "#b5aa94")] + gate(1.65, 2.6, 2.8, "#6a4a3c") + rubble(((0, 0), (4.72, 0)), 0, .3, 0, 3.05, "#5f3a2c", (flagst, "#8a5844", "#74442f"), size=.42, out=.02) + rubble(((0, 0), (4.72, 0)), 3.05, 4.7, 0, 3.05, "#5f3a2c", (flagst, "#8a5844", "#74442f"), size=.42, out=.02) + rubble(((4.72, 1.3), (8.6, 1.3)), .05, 3.8, 0, 1.95, "#5f3a2c", (flagst, "#8a5844", "#74442f"), size=.42, out=.03)
    b += [slab(-.0, 4.95, -.2, 1.3, 3.2, 3.32, "#4a4644"), slab(4.8, 4.9, -.1, 0, 0, 3.2, "#c5c2ba"), slab(4.2, 5.2, -.9, -.4, .0, .9, CREAM17, pattern="brick")]
    b += lane((4.0, -2.7), (13.4, -2.7), "pales", "#6d4a38", CREAM17, ("#b5b0a4", .25), 1.3, 4.6, "#8a7a66") + [slab(11.0 + .7 * (k % 3), 11.6 + .7 * (k % 3), .6, 2.0, .3 * (k // 3), .3 * (k // 3) + .28, ("#a5714c", "#b5835c", "#94603f")[k % 3], pattern="timber") for k in range(9)] + spruce(11.0, 3.4, 4.6, 8.6, "#3f5a4a")
    sl("439609642", "Biały dom na kamiennym parterze pod wspólnym szczytem, ul. Słoneczna", "the right half of a pair that stands under one wide low gable: weathered white render with a grey patch where a balcony door was closed, dark brown windows, a garage of brown flagstone standing before it under a flat roof; pales between piers of cream brick, a stack of roof battens, a spruce behind.",
       [22.9637633, 53.8494057], 9.0, 10.5, colors(chalk, asph, wood, flagst, chimney="#5a4a44"), 7.55, [flat([.1, 8.4, 1.5, 10.3], asph, 7.6)], b, party=True, low=[(-1, 4.74, -1, 1.3, 3.2), (4.74, 10, -1, 1.3, .05), (8.62, 10, 1.3, 12, .05)], chimneys=[(2.6, 6.4, 11.0)], outer=(), rear=[(2.0, 1.6, 6.4, 1.3, wood), (2.0, 1.6, 3.4, 1.3, wood), (6.0, 1.6, 3.4, 1.3, wood)], over=.05)
    b = [body([(0, 7.0), (7.65, 7.0), (7.65, 7.75), (0, 9.95)], 1.2, 10.4, grey), pitch(0, 9.98, 9.3, 7.3, .3, 10.8, asph), pitch(0, 9.86, 9.3, 7.18, .24, .3, "#2f2c2a", .24)] + windows([(2.2, 2.4, 6.9, 8.1, 3), (5.85, 1.5, 5.6, 6.8, 2), (2.2, 2.3, 4.3, 5.7, 3), (5.9, 1.5, 3.0, 4.3, 2)], WHITE, 1.2)
    b += [slab(5.0, 6.75, 1.165, 1.2, 6.85, 7.05, "#6d7278"), slab(-.0, 4.3, -.1, 1.2, 5.95, 6.12, "#5a5c60"), slab(-.0, 4.4, -.2, 1.2, 3.3, 3.45, "#4a4c50"), slab(.7, 2.7, -.03, 0, .1, 2.8, "#33302f"), slab(5.4, 7.0, 1.15, 1.2, .8, 2.0, "#4a4c50")] + [slab(t, t + .06, -.05, .01, 3.45, 5.95, "#5a5c60") for t in (.2, 2.6)] + [slab(-.0, 4.4, -.03, -.012, 3.12, 3.24, "#c89a4a")]
    b += free_side(7.65, 10.4, [(4.0, .8, 6.0, .9), (5.6, .8, 6.0, .9)], WHITE) + [sheet(8.4, 11.2, 3.0, 9.0, 3.1, 2.2, "#8a9aa8", axis="t", over=.1), slab(8.45, 11.1, 3.1, 8.9, 0, 2.1, grey)] + lane((-.0, -2.7), (4.8, -2.7), "pales", "#4a3630", CREAM17, None, 1.4, 4.8, "#8a7a66") + lane((4.8, -2.7), (12.4, -2.7), "pales", "#4a3630", None, None, 1.4, 3.8)
    sl("439609668", "Szary dom świeżo ocieplony pod wspólnym szczytem, ul. Słoneczna", "the left half of the pair under the low gable, just insulated and rendered blue-grey in August 2024 when the scaffolding still stood; white windows in threes, a graphite canopy where a balcony was, the garage opening without its door, a lean-to of blue-grey sheet at the side. The scaffolding is left out.",
       [22.9638399, 53.8494690], 8.5, 10.4, colors(grey, asph, WHITE, "#9a9ea4", chimney="#4a4644"), 7.05, [flat([.1, 7.5, 1.4, 10.2], asph, 7.1)], b, mirror=True, low=[(-1, 4.32, -1, 1.2, 3.3), (4.32, 10, -1, 1.2, .05), (7.66, 10, 1.2, 12, 2.4)], chimneys=[(5.6, 6.6, 10.4)], outer=(),
       rear=[(2.0, 1.6, 6.0, 1.3), (2.0, 1.6, 3.4, 1.3), (5.4, 1.4, 3.4, 1.3)], seen="the front and the left side", over=.05)
    # 19 and 21: loggias under roofs of their own
    def skirt(way, name, what, anchor, w, D, tm, ww, mirror, bay_wall, wing_wall, frame, foot, roof, rail_, pier_wall, wins, decor, **more):
        """Half of a pair whose wing carries its own low hipped roof of sheet over the loggias, below the roof of the plain bay."""
        z, y0, y1 = ww + .55, 8.35, 9.95
        b = [dict(shape="loft", axis="d", rect_m=[tm, z, -.55, 2.0], from_m=y0, to_m=y1 + .13, ends_m=[[tm, z, y0, y0 + .13], [tm, z - 2.4, y1, y1 + .13]], color=roof, top=roof),
             dict(shape="loft", axis="t", rect_m=[z - 2.4, z, -.55, 10.5], from_m=y0, to_m=y1 + .13, ends_m=[[2.0, 10.5, y1, y1 + .13], [-.55, 10.5, y0, y0 + .13]], color=roof, top=roof), slab(tm, z - 2.38, 1.98, 10.4, y1, y1 + .13, roof),
             slab(tm, ww, 1.3, 9.9, 8.2, 8.45, wing_wall), dict(shape="loft", axis="d", rect_m=[tm, ww, 1.3, 2.2], from_m=8.4, to_m=9.9, ends_m=[[tm, ww, 8.4, 8.62], [tm, ww - 1.6, 8.4, 9.5]], color=wing_wall, top=wing_wall)]
        b += [slab(tm, ww, 1.23, 1.3, 2.7, 8.2, wing_wall), slab(tm, ww, 1.23, 1.3, 0, 2.7, foot)] + loggias(tm, ww + .1, 1.3, (2.8, 5.55), "pales", rail_, "#cfc8bc", 1.0) + [slab(ww - .2, ww, .012, .25, 2.8 * k, 2.8 * k + 2.6, pier_wall) for k in range(3)] + [slab(tm - .1, tm + .08, -.12, 0, 0, 9.2, "#5f2f2a"), slab(tm + .1, ww, -.1, 1.3, 8.2, 8.3, "#6d463a", pattern="timber")]
        b += windows(wins[0], frame) + windows(wins[1], frame, 1.23) + free_side(ww, 10.0, more.pop("outer"), frame)
        sl(way, name, what, anchor, w, D, colors(bay_wall, roof, frame, foot, chimney="#6d4038", **({"side": more.pop("side_color")} if "side_color" in more else {})), 9.2, [par(0, tm + .02, 0, 10.0, 9.2, 12.0, "#8a4a3e", bay_wall, (0, .3))], b + decor, mirror=mirror, ground=(2.65, foot),
           low=[(tm, w + 2, -1, 1.3, .05), (tm, ww, 1.3, 10.02, 8.2), (ww, w + 2, 1.3, 10.02, more.pop("bump", .05)), (-1, w + 2, 10.03, D + 1, 5.2)], outer=(), **more)
    lemon, pinky, ochreb, darkw, wallw = "#dccb96", "#d5b8b4", "#8a5a34", "#4a2f28", "#d5cab8"
    b = [slab(0, .75, -.02, 0, 2.7, 9.1, pinky)] + clump(2.4, -2.0, 2.8, 2.3, "#7a9a4c", "#d8dcc8") + clump(6.0, -2.4, 3.6, 2.9, "#6d8a3c", "#84a04c") + clump(9.6, -2.6, 3.0, 2.4, "#6d8a3c", "#84a04c") + clump(-.0, -1.4, 1.6, 1.2, "#5a7a34") + [*dish(7.8, -.7, 8.0, .48), *dish(.6, -.2, 6.0, .3)] + lane((.3, -4.6), (14.4, -4.6), "pales", "#5f4638", None, ("#a59f94", .15), 1.4, 3.6)
    skirt("439609588", "Cytrynowy dom pod dwoma dachami, ul. Słoneczna 21", "the right half of a pair: a bay of lemon-yellow render with a rosy strip by the party wall and a slit of attic window, and beside it loggias with dark upright pales under a hipped sheet roof of their own that stops lower than the main one; bushes and a weathered picket fence.", [22.9639808, 53.8495918], 9.0, 14.2, 4.0, 7.7, False, lemon, "#c9aa6c", darkw, "#a5807a", "#9a5444", "#5f3228", "#cfc4b4",
          ([(2.1, 1.95, 6.55, 7.95, 2), (2.1, 2.0, 3.65, 5.1, 2), (2.1, .85, 8.55, 9.05, 1), (2.0, 1.6, .9, 2.1, 2)], [(5.8, 1.7, 5.7, 7.8, 2), (5.8, 1.7, 2.9, 5.0, 2), (5.8, 1.6, .9, 2.2, 2)]), b, chimneys=[(2.6, 5.4, 12.8)], side_color="#dcd6c8", outer=[(4.4, .7, 7.0, .9), (4.4, .7, 4.4, .9), (7.0, .8, .9, .9)], rear=[(2.0, 1.6, 6.4, 1.3), (6.0, 1.4, 6.0, 1.3)], seen="the front and a slant of the right side")
    pewter, eggs, tan34, brick34 = "#b5b7b9", "#d8cdba", "#8a5438", "#a8482f"
    G = side(8.9, 14.3)
    b = thujas(2.6, 2.7, -2.6, 6.4, 1, ("#4a7a30",), 2.2) + thujas(3.7, 3.8, -2.2, 5.6, 1, ("#55863a",), 1.7) + thujas(10.0, 13.4, -2.4, 6.2, 2, ("#4a7a30", "#55863a"), 2.6) + clump(.5, -2.2, 1.3, 1.2, "#7a9a34") + [slab(4.15, 7.65, .05, .1, .2, 1.1, "#5a3028", pattern="timber_upright")] + pots(5.2, 6.4, .0, 1.1, 2, "#c84038")
    b += [slab(8.9, 11.4, 5.6, 10.4, 0, 3.3, "#d5b8a4"), sheet(8.8, 11.8, 5.0, 10.8, 5.0, 3.3, "#7a4a3e", axis="t", over=.05), slab(8.9, 10.2, 3.6, 5.6, 2.5, 2.68, "#a59488")] + [slab(8.95, 10.15, 3.6 - .3 * (k + 1), 3.6 - .3 * k, 2.6 * (9 - k) / 10 - .3, 2.6 * (9 - k) / 10, "#a59488") for k in range(9)] + [pitch(8.8, 5.0, 10.6, 4.0, 1.0, 5.2, "#7a4a3e", .1)] + [slab(10.12, 10.18, 1.0 + .22 * k, 1.12 + .22 * k, .25 + .2 * k, 1.25 + .2 * k, "#7a3428") for k in range(12)] + window_on(((11.4, 5.6), (11.4, 10.4)), 2.0, 1.0, 1.5, 2.6, WHITE)
    b += lane((0, -4.6), (13.8, -4.6), "pales", "#8a4438", brick34, (brick34, .4), 1.45, 3.4, "#b05a44")
    skirt("439609634", "Błękitnoszary dom za tujami, ul. Słoneczna 19", "the left half of the pair with no. 21: grey-blue render on a tan foot, white windows, loggias with brown-red pales over a terrace, and at the side a covered flight of stairs down along a low entrance wing under a sheet roof; tall thujas and red pales between orange brick piers.", [22.9640545, 53.8496596], 8.9, 14.3, 4.1, 7.7, True, pewter, eggs, WHITE, tan34, "#9a5444", "#6d3a30", "#e2e0d8",
          ([(2.0, 1.9, 6.5, 7.85, 2), (2.0, 1.9, 3.65, 5.05, 2), (2.0, .65, 8.4, 8.85, 1)], [(5.5, 1.9, 5.7, 7.75, 2), (5.6, 1.9, 2.9, 4.9, 2), (5.7, 1.5, 1.2, 2.3, 2)]), b, bump=.05, side_color="#c9b8a4", chimneys=[(2.4, 5.4, 12.8)], outer=[(3.4, .7, 7.0, .8), (6.4, .7, 7.0, .8)], rear=[(2.0, 1.6, 6.4, 1.3), (6.0, 1.4, 6.0, 1.3)], seen="the front and the left side")
    # 15 and 17
    vanil, plum17, oak17, black = "#ddd2bc", "#5a3034", "#a5703c", "#3a2a28"
    b = windows([(6.2, 1.7, 5.7, 7.9, 2), (6.0, 1.8, 3.4, 5.0, 2), (2.0, 1.7, 6.5, 7.9, 2), (2.0, 1.7, 3.6, 5.0, 2), (2.1, 1.2, .7, 1.7, 2)], "#7a5a3a") + gate(4.45, 1.2, 2.1, oak17) + [slab(3.9, 7.3, -1.25, 0, 5.4, 5.6, "#c9b8a0")] + [slab(4.0, 7.2, -1.2, -1.14, 5.85 + .33 * k, 5.95 + .33 * k, black) for k in range(3)]
    b += [slab(t, t + .1, -1.2, -1.1, 5.6, 8.35, black) for t in (4.0, 5.55, 7.12)] + [slab(3.8, 7.5, -1.3 + .3 * k, -1.2 + .3 * k, 8.45, 8.55, black) for k in range(5)] + [slab(3.8, 7.5, -1.2, -1.1, 8.33, 8.45, black)] + [slab(7.14, 7.2, -1.2, 0, 5.85 + .33 * k, 5.95 + .33 * k, black) for k in range(3)] + [face(((0, -1.2), (30, -1.2)), [(4.1, 5.85), (4.2, 5.75), (5.55, 6.5), (5.45, 6.6)], black, out=.02), face(((0, -1.2), (30, -1.2)), [(5.6, 6.5), (5.7, 6.6), (7.1, 5.85), (7.0, 5.75)], black, out=.02)]
    b += [slab(7.72, 7.95, -.05, 0, 2.6, 3.5, "#b5b8b8"), slab(-.02, 8.12, -.03, 0, 0, .75, plum17), slab(7.55, 7.7, -.12, 0, 0, 9.1, "#5a3a34")] + spruce(2.4, -1.4, 5.6, 9.8, "#7d9a98") + clump(5.2, -.8, 1.0, .8, "#6d8f3c", "#d85a50") + clump(7.4, -.8, 1.0, .7, "#6d8f3c", "#d85a50") + lane((-.1, -4.2), (14.0, -4.2), "pales", "#b56038", "#a8502f", ("#a8502f", .35), 1.35, 3.1, "#b05a44")
    kop(sl, "439609829", "Kremowy dom z pergolą na balkonie, ul. Słoneczna 17", KOSTKA + ": cream render on a plum foot, on the balcony a pergola of dark braced timber, an oak-coloured door by the street, the gable wall white with a few tiny windows; a great blue spruce hides the inner bay, ginger pales between orange brick piers.", [22.9641643, 53.8497805], 8.1, 9.6, 5, 0, 9.15, 11.1, vanil, "#8a4a40", "#7a5a3a", b, side_color="#e6e4de",
        chimneys=[(3.0, 5.4, 12.0)], outer=[(5.4, .7, 7.0, 1.0, "#5a4a40"), (3.0, .5, 4.6, .7, "#5a4a40"), (2.4, .5, 1.6, .6, "#5a4a40")], rear=[(2.0, 1.6, 6.4, 1.4), (6.0, 1.6, 6.4, 1.4), (2.0, 1.6, 3.6, 1.4)], plinth=.02, seen="the front past the spruce and the right gable")
    lead, wine15, tilefoot = "#b9bbba", "#7a2a34", "#9a6a5c"
    b = windows([(5.9, 1.5, 5.4, 7.3, 2), (2.5, 2.1, 5.35, 7.4, 3), (2.5, 2.2, 2.7, 4.7, 3), (6.1, .75, 7.95, 8.5, 1), (2.1, .85, 7.95, 8.45, 1), (6.0, 1.5, 3.3, 4.7, 2)], WHITE, 1.4) + [slab(5.7, 6.5, 1.36, 1.4, 7.88, 8.6, "#3a3634"), slab(1.0, 7.4, -.1, 1.4, 4.95, 5.15, wine15), slab(-.0, 3.75, -.3, 1.4, 2.45, 2.62, "#c5c0b8")] + rail(1.05, 7.35, -.05, 5.15, 1.0, "#4a4a4c", .2, ends=1.3) + rail(.1, 3.7, -.25, 2.62, .95, "#5a5c60", .2)
    b += [face(((0, -.06), (30, -.06)), [(a, 5.2), (a + .06, 5.2), (a + 1.0, 6.1), (a + .94, 6.1)], "#4a4a4c", out=.02) for a in (1.2, 3.3, 5.4)] + [face(((0, -.06), (30, -.06)), [(a + .94, 5.2), (a + 1.0, 5.2), (a + .06, 6.1), (a, 6.1)], "#4a4a4c", out=.02) for a in (1.2, 3.3, 5.4)] + gate(2.0, 2.4, 2.25, "#5a2c30")
    b += [slab(3.76, 8.1, 1.35, 1.4, 0, 2.45, tilefoot, pattern="brick"), slab(-.06, .08, 1.28, 1.4, 0, 8.7, "#4a3a36")] + thujas(5.5, 5.6, -1.6, 6.0, 1, ("#6d8a34",), 1.7) + clump(7.8, -2.0, 3.2, 3.2, "#6d9034", "#85a848") + clump(9.6, -2.6, 2.6, 2.4, "#6d9034", "#85a848") + lane((-.0, -3.9), (4.6, -3.9), "mesh", "#3a5a94", None, None, 1.5, 2.3) + [slab(4.6, 13.0, -4.0, -3.8, 0, .35, "#a59f94")]
    b += lane((9.4, -1.0), (13.0, -1.0), "boards", "#8a3a2c", None, None, 1.7, 3.6)
    kop(sl, "439610526", "Szary dom z niebieską bramą, ul. Słoneczna 15", KOSTKA + ": thin weathered whitewash over grey cement, a long balcony with crossed iron bars on a wine-red slab, a lower one over the garage, white windows, slits in the attic, a foot of brick-pink tiles; thujas and a gate of blue tubes and mesh.", [22.9642098, 53.8498489], 8.1, 13.6, 5, 1.4, 8.8, 10.9, lead, "#7a4a40", WHITE, b, mirror=True, d0=1.4, main=11.0, annex=((3.6, 9, 5.0),),
        front=(3.74, 2.42), chimney="#6d4038", chimneys=[(3.0, 6.4, 11.7)], outer=[(6.4, .7, 4.0, 1.1)], rear=[(2.0, 1.6, 6.0, 1.4), (2.0, 1.6, 3.4, 1.4)], seen="the front and the left gable")
    # 11 and 13: steep gables
    sageg, grapht, carved, wineg = "#a9b5a0", "#3f4044", "#b5743c", "#7a3634"
    b = windows([(1.8, 1.7, 6.35, 7.75, 2)], WHITE, 1.6) + windows([(6.0, 1.9, 5.5, 7.4, 2)], WHITE, 2.6) + windows([(6.1, 1.6, 3.0, 4.7, 2), (1.8, 1.7, 3.3, 4.7, 2)], WHITE, 1.6) + gate(1.95, 2.6, 2.45, "#4a302a") + tri_dormer(2.45, 1.9, 8.5, 1.3, 1.25, 2.2, wineg)
    b += [slab(-.1, 8.6, -.1, 1.6, 2.66, 2.84, "#8a8f8a"), sheet(-.1, 8.7, -.2, 1.6, 5.05, 5.3, grapht, over=.1), slab(-.05, 8.6, -.075, .09, 4.88, 5.05, carved)] + [slab(-.04, 8.52, -.09, -.065, 2.95 + .24 * k, 3.14 + .24 * k, "#33343a") for k in range(4)] + [slab(t - .08, t + .08, -.06, .08, 2.84, 4.9, carved) for t in (.08, 2.0, 4.2, 6.4, 8.4)] + [face(((0, .0), (30, .0)), [(t, 4.35), (t + .1, 4.25), (t + s * .6 + .1, 4.88), (t + s * .6, 4.88)] if s > 0 else [(t - .1, 4.25), (t, 4.35), (t - .6, 4.88), (t - .7, 4.88)], carved, out=.03) for t in (.1, 2.0, 4.2, 6.4, 8.4) for s in (1, -1) if .4 < t + s < 8.3]
    b += [slab(t, t + .5, .1, .16, 2.9, 4.8, "#cfc0b0") for t in (.25, 1.45, 2.2, 3.7, 6.5)] + [slab(4.7, 8.4, 1.55, 1.62, 5.55 + .22 * k, 5.72 + .22 * k, "#33343a") for k in range(4)] + [*dish(7.4, 1.3, 7.7, .42, color="#5a5c60"), slab(8.45, 8.6, -.05, .1, 0, 2.7, "#8a8f8a"), slab(4.6, 8.0, 1.57, 1.6, 0, 2.66, "#9aa894")]
    b += tree(5.2, -1.9, 7.0, .9, 4.8, ("#6da03c", "#84b44c", "#5a8a30")) + [slab(3.4 + 1.1 * k, 4.6 + 1.1 * k, -3.6, -2.4, 0, 1.6, "#4a6a2c", shape="bush", top="#5a7a34") for k in range(5)] + lane((-.0, -3.9), (2.9, -3.9), "iron", "#2c2c2e", "#c5a068", None, 1.45, 2.9, "#b56a4c") + lane((2.9, -3.9), (11.4, -3.9), "iron", "#2c2c2e", "#c5a068", ("#c5a068", .45), 1.5, 4.2, "#b56a4c")
    kop(sl, "439610232", "Szałwiowy dom z drewnianą werandą z zasłonami, ul. Słoneczna 13", KOPERTA + ": sage-green render, white windows, before the first floor a new veranda across the whole front with honey-coloured braced posts, linen curtains and graphite boards, a brown garage door under it, a triangular dormer and a steep gable edged in wine red; a catalpa and piers of yellow brick.", [22.9643313, 53.8499764], 8.0, 11.1, 4.6, 2.6, 8.15, 10.5, sageg, "#6d4540", WHITE, b, d0=1.6, front=(4.62, 2.66),
        peak=((6.0, 11.35), 1.9, (4.55, 9.0), 1.15, .85, "#d9d5cc", wineg), chimney="#4a3632", chimneys=[(4.2, 5.6, 11.6)], outer=[(4.0, 1.0, 3.4, 1.2), (8.0, 1.0, 3.4, 1.2)], rear=[(2.0, 1.6, 6.0, 1.4), (2.0, 1.6, 3.4, 1.4)], seen="the front past the catalpa")
    ochr, umbr, sienna, tiles = "#b8a062", "#4a322c", "#a0623c", "#5a3f3a"
    b = windows([(1.85, 2.05, 6.35, 7.7, 3), (1.85, 2.05, 3.8, 5.15, 3)], umbr, 1.6) + windows([(5.95, 1.6, 5.7, 7.7, 2), (6.0, 1.7, 2.95, 4.9, 2), (6.0, 1.4, 1.2, 2.3, 2)], umbr, 2.6) + [face(((0, 2.6), (30, 2.6)), [(5.5, 9.3), (6.4, 9.3), (5.95, 10.2)], umbr, out=.05), face(((0, 2.6), (30, 2.6)), [(5.63, 9.38), (6.27, 9.38), (5.95, 10.05)], "#4d5a62", out=.07)]
    b += [sheet(-.0, 4.6, -.6, 1.6, 2.8, 3.75, tiles, over=.05), slab(0, 4.5, 1.57, 1.6, 0, 3.0, sienna)] + gate(1.9, 2.8, 2.35, umbr) + loggias(4.5, 7.95, 2.6, (2.8, 5.5), "iron", "#2f2a2a", "#6d4a3c", .95, out=1.5) + [q for k in range(4) for q in [*pots(4.6 + .85 * k, 5.4 + .85 * k, 1.42, 3.3, 3, ("#d0402c", "#d85a3a")[k % 2], "#5a7a3a")]] + tri_dormer(2.7, 1.9, 8.45, 1.3, 1.25, 2.2, umbr)
    b += [slab(4.5, 7.96, 2.56, 2.6, 0, 2.6, sienna)] + thujas(6.0, 6.2, -.6, 3.4, 1, ("#7a9a2c",), 2.0) + clump(8.6, -.4, 2.0, 1.5, "#8a9a44", "#a5b058") + [q for k in range(4) for q in clump(3.8 + .9 * k, -2.0, 1.1, .6, "#6d8a3c", ("#e0702c", "#e8a03c")[k % 2])]
    b += [slab(1.4, 1.75, -3.8, -3.45, 0, 8.2, "#8a8a84")] + foliage([[.8, 2.4, .2, 7.8]], d=-3.85, size=.6, colors=("#6d4a30", "#5a6a2c", "#7a3a2c")) + foliage([[.9, 2.3, .6, 7.4]], d=-3.4, size=.55, colors=("#6d7a34", "#7a4a30")) + lane((-.0, -3.9), (4.0, -3.9), "iron", "#2c2c2e", "#a8502f", None, 1.4, 4.0, "#b05a44") + lane((4.0, -3.9), (13.0, -3.9), "iron", "#2c2c2e", "#a8502f", ("#a8502f", .5), 1.45, 3.0, "#b05a44")
    b += [slab(10.3, 11.5, -2.6 + 1.1 * k, -1.3 + 1.1 * k, 0, 2.4, ("#4a7a34", "#558640")[k % 2], shape="bush", top="#6d9a48") for k in range(9)]
    kop(sl, "439610293", "Ochrowy dom z pelargoniami w loggiach, ul. Słoneczna 11", KOPERTA + ": mustard ochre over a sienna ground floor, dark brown windows in threes, black iron hung with a hedge of red pelargoniums, a triangle of glass in the steep gable, a tiled lean-to over the wide garage door; a street pole wrapped in creeper stands before it, black iron between orange brick piers.", [22.9643951, 53.8500376], 8.0, 11.1, 4.5, 2.6, 8.1, 10.4, ochr, "#5f463e", umbr, b, mirror=True, d0=1.6, front=(4.52, 2.7),
        peak=((5.95, 11.75), 1.95, (4.4, 8.95), 1.4, .9, "#5a4238", umbr), chimney="#3f2f2c", chimneys=[(4.1, 5.8, 11.6)], outer=[(4.4, 1.0, 3.4, 1.2, umbr), (8.4, 1.0, 3.4, 1.2, umbr)], rear=[(2.0, 1.6, 6.0, 1.4, umbr), (2.0, 1.6, 3.4, 1.4, umbr)], seen="the front from two places")
    # 9a: the map draws this house five metres too far from the street
    peach, dtile, stonef, milkw, timb = "#d2ac84", "#4a3c38", "#a59684", "#e2ddd0", "#4a2e28"
    A = ((3.9, -4.4), (17.4, -4.4))
    b = [slab(3.9, 17.4, -4.4, 4.5, 0, 6.2, peach), body([(3.9, 6.1), (17.4, 6.1), (17.4, 6.3), (3.9, 6.3)], -4.4, 4.5, peach), slab(3.86, 17.44, -4.44, 4.54, 0, 2.7, stonef)]
    b += [sheet(3.6, 17.7, -4.4, .05, 6.2, 10.55, dtile, over=0, thick=.16), sheet(3.6, 17.7, .05, 4.5, 10.55, 6.2, dtile, over=0, thick=.16), sheet(3.6, 17.7, -5.3, -4.4, 5.3, 6.2, dtile, over=0, thick=.16), sheet(3.6, 17.7, 4.5, 5.4, 6.2, 5.3, dtile, over=0, thick=.16)]
    b += [face(((17.4, -4.4), (17.4, 4.5)), [(0, 6.1), (8.9, 6.1), (4.45, 10.5)], milkw, out=0, near=-.15), face(((3.9, 4.5), (3.9, -4.4)), [(0, 6.1), (8.9, 6.1), (4.45, 10.5)], peach, out=0, near=-.15), slab(17.4, 17.43, -4.4, 4.5, 2.7, 6.1, milkw)]
    b += [body([(8.3, 6.0), (12.9, 6.0), (12.9, 7.95), (10.6, 9.75), (8.3, 7.95)], -4.75, 2.0, peach), pitch(7.5, 7.35, 10.6, 9.85, -5.9, 2.2, dtile, .16), pitch(10.6, 9.85, 13.7, 7.35, -5.9, 2.2, dtile, .16), pitch(7.5, 7.22, 10.6, 9.72, -5.96, -5.9, timb, .28), pitch(10.6, 9.72, 13.7, 7.22, -5.96, -5.9, timb, .28), arch(9.1, 12.1, 6.0, 9.0, milkw, d=-4.75)] + windows([(10.6, 1.5, 6.1, 7.9, 2)], WHITE, -4.78)
    b += [slab(8.5, 12.7, -5.8, -4.4, 5.7, 5.9, timb)] + fins(8.55, 12.65, -5.74, 5.9, 1.0, "pales", timb, ends=1.0) + [dict(shape="prism", rect_m=[8.8, 12.4, -5.5, -4.4], plan_m=[[8.8, -4.4], [9.5, -5.5], [11.7, -5.5], [12.4, -4.4]], from_m=2.7, to_m=5.7, color=peach, top=timb)] + windows([(10.6, 2.0, 4.0, 5.5, 3)], WHITE, -5.5) + window_on(((8.8, -4.4), (9.5, -5.5)), .65, .8, 4.0, 5.5, WHITE, across=1) + window_on(((11.7, -5.5), (12.4, -4.4)), .65, .8, 4.0, 5.5, WHITE, across=1)
    b += [arch(4.65, 6.35, 2.7, 5.6, "#8a5a40", d=-4.4, out=.02), slab(5.0, 6.0, -4.45, -4.42, 2.7, 4.75, WHITE), slab(5.35, 5.65, -4.47, -4.45, 2.9, 4.6, "#8a9aa0"), slab(4.3, 4.6, -5.1, -4.8, 2.7, 5.5, milkw), slab(4.3, 6.6, -5.2, -4.4, 5.5, 5.7, peach)] + [slab(4.7, 6.4, -4.4 - .3 * (k + 1), -4.4 - .3 * k, -.2, 2.7 * (9 - k) / 10, "#a5968c") for k in range(9)] + windows([(15.0, 1.6, 3.6, 5.1, 2), (10.7, 1.0, 1.0, 1.9, 1), (7.6, .5, 4.6, 5.2, 1)], WHITE, -4.44)
    b += [slab(.9, 3.7, -2.4, 4.6, 2.35, 2.6, milkw), sheet(.7, 3.85, -2.9, 1.0, 2.5, 5.2, dtile, over=0, thick=.16), sheet(.7, 3.85, 1.0, 5.0, 5.2, 2.5, dtile, over=0, thick=.16), slab(.9, 1.1, -2.4, -.8, 0, 2.4, milkw), slab(.9, 1.1, 2.6, 4.6, 0, 2.4, milkw), face(((.9, 4.6), (.9, -2.4)), [(0, 2.5), (7.0, 2.5), (3.5, 5.0)], milkw, out=0, near=-.1)]
    b += [slab(7.4, 8.0, -2.6, -2.0, 8.0, 11.4, "#a5a095", pattern="brick"), slab(7.3, 8.1, -2.7, -1.9, 11.4, 11.55, "#5a5450")] + [sheet(14.0, 17.0, -3.6, -.9, 7.05, 9.7, "#2c3a50", over=0, thick=.16), sheet(6.0, 6.8, -2.4, -1.4, 8.2, 9.2, "#5d6d7a", over=0, thick=.2)]
    R9 = ((17.4, -4.4), (17.4, 4.5))
    b += [slab(17.4, 18.9, -1.8, 2.0, 5.7, 5.88, timb)] + [slab(18.82, 18.87, -1.75 + .2 * k, -1.63 + .2 * k, 5.95, 6.8, timb) for k in range(19)] + [q for s, w_, y0, y1 in ((3.2, 1.2, 6.2, 8.0), (5.6, 1.2, 6.2, 8.0), (4.4, 1.2, 8.4, 9.6), (2.4, 1.3, 3.4, 4.9), (6.4, 1.3, 3.4, 4.9)) for q in window_on(R9, s, w_, y0, y1, WHITE, out=.09)]
    b += tree(9.4, -7.2, 4.6, .8, 3.8, ("#4a6a34", "#5a7a3c", "#6d7a40")) + tree(12.6, -7.4, 4.8, .7, 3.6, ("#4a6a34", "#5a7a3c", "#6d7a40")) + [slab(7.0, 8.4, -6.4, -5.2, 0, 1.9, "#5a8034", shape="bush", top="#6d9440")] + spruce(17.0, -6.8, 1.8, 2.4, "#4a7a44") + [slab(-4.4 + 1.0 * k, -3.2 + 1.0 * k, -6.6, -5.6, 0, 1.6, "#4a7034", shape="bush", top="#5a8040") for k in range(5)]
    b += [slab(18.8, 19.9, -8.0 + 1.1 * k, -6.8 + 1.1 * k, 0, 2.3, ("#4a7a34", "#558640")[k % 2], shape="bush", top="#6d9a48") for k in range(10)]
    for k in range(7):                                                       # the fence: fields of brown boards bowed upwards between posts with balls
        t0 = -1.6 + 3.1 * k
        b += [slab(t0 + .1 + .2 * j, t0 + .26 + .2 * j, -9.0, -8.96, .15, 1.15 + .35 * (1 - ((j - 7) / 7.5) ** 2), "#5a3a30") for j in range(15)] + [slab(t0 + .08, t0 + 3.05, -8.96, -8.92, .9, 1.0, "#5a3a30"), slab(t0 - .08, t0 + .08, -9.05, -8.89, 0, 1.45, "#d5c5a4"), dict(slab(t0 - .13, t0 + .13, -9.1, -8.84, 1.45, 1.71, "#8a4a3c"), shape="sphere")]
    sl("439609859", "Brzoskwiniowa willa pod ciemną dachówką, ul. Słoneczna 9a", "a villa of the nineteen-nineties under dark brown tiles, the ridge along the street: peach render on a rough grey-brown foot, a recessed door under an arch up tiled steps, in the middle a bay window with a balcony of dark boards above it before a white arch in a gable of its own, solar panels, a carport under the same tiles at the left and a white gable with a balcony at the right; "
       "a fence of bowed brown boards between posts with balls. The map has the house about five metres too far back; it stands here where the GUGiK survey of 2025 and the photographs put it.", [22.9646694, 53.8502376], 16.8, 9.2, colors(peach, dtile, WHITE, stonef, chimney="#a5a095"), .06, [flat([.2, 16.6, .2, 9.0], "#8a8a74", .07)], b,
       party=False, low=[], outer=(), rear=(), seen="the front and the right gable", over=.0, plinth=.02)
    # 9
    pearl, clink, walnut, brownr = "#d5d2c4", "#7a3c30", "#4a2f28", "#5a3a36"
    b = windows([(3.0, 2.0, 8.75, 9.65, 3), (3.0, 2.0, 5.95, 7.4, 3), (3.0, 2.0, 3.25, 4.75, 3)], walnut) + windows([(7.5, 1.6, 6.3, 8.4, 2), (7.6, 1.8, 3.6, 5.6, 2), (7.6, 2.0, 1.3, 2.7, 3)], walnut, 1.4) + [slab(-.02, 5.5, -.022, 0, 2.2 + .3 * k, 2.23 + .3 * k, "#b5b2a4") for k in range(24)] + [slab(-.02, 5.5, -.04, 0, 0, 1.95, clink, pattern="brick"), slab(3.7, 4.9, -.09, -.04, .4, 1.5, "#2f2a28")]
    b += [slab(5.5, 10.0, -.1, 1.4, 5.9, 6.1, "#6d4638"), slab(5.0, 10.3, -.7, 1.4, 3.2, 3.4, "#6d4638")] + fins(5.55, 9.95, -.04, 6.1, .95, "iron", "#2f2c2c", ends=1.3) + fins(5.05, 10.25, -.64, 3.4, 1.0, "iron", "#2f2c2c", ends=1.3) + [*dish(8.4, .3, 8.6, .36, color="#8a8c8c")]
    for S, long_, L2 in ((side(9.9, 10.2), 10.2, "r"), (((0, 10.2), (0, 0)), 10.2, "l")):
        b += [on(S, 1.4 if L2 == "r" else 0, long_ - .05, 2.1 + .3 * k, 2.13 + .3 * k, "#b5b2a4", out=.02) for k in range(22)]
    N9 = ((0, 10.2), (0, 0))
    b += [q for s, w_, y0, y1 in ((4.4, .7, 5.7, 6.9), (2.2, .6, 5.5, 6.4), (4.2, .8, 3.2, 4.0), (2.0, .7, 3.0, 4.0)) for q in window_on(N9, s, w_, y0, y1, walnut, across=1, out=.06)]
    b += spruce(12.0, -1.4, 3.2, 5.6, "#3f5f38") + clump(4.4, -.9, 1.8, 1.0, "#4a7034", "#5a8040") + clump(7.8, -.9, 1.8, 1.0, "#4a7034", "#5a8040") + clump(1.0, -1.0, 2.0, 1.4, "#4a7034", "#5a8040") + [slab(-5.0 + 1.0 * k, -3.8 + 1.0 * k, 2.6, 3.8, 0, 2.4, "#4a7a34", shape="bush", top="#5a8a40") for k in range(5)] + lane((-3.4, -4.0), (13.8, -4.0), "pales", "#5a3a34", "#7a4038", ("#7a4038", .4), 1.4, 4.3, "#8a4a40") + [slab(13.2 + .9 * k, 14.3 + .9 * k, -3.6, -2.6, 0, 2.3, "#5a7a2c", shape="bush", top="#6d8c38") for k in range(4)]
    front_gable(sl, "439610231", "Dom w kremowym sidingu z ceglanym cokołem, ul. Słoneczna 9", "a tall single house under one wide gable, clad all round in cream siding on a foot of dark clinker: walnut-brown windows in threes, the right half set back with two balconies of thin black iron, a tall chimney; dark pales between brown brick piers. The rubble chute and the trailer of August 2024 are left out.",
                [22.9647170, 53.8503993], 9.9, 10.2, (5.5, "right"), 1.4, (5.4, 11.85), (9.05, 8.85), pearl, brownr, b, soffit="#5a4038", cols=colors(pearl, brownr, walnut, clink, chimney="#6d3f38"), chimneys=[(6.8, 5.6, 13.0)], outer=(), rear=[(3.0, 2.0, 6.0, 1.4, walnut), (7.0, 2.0, 6.0, 1.4, walnut), (3.0, 2.0, 3.2, 1.4, walnut)], seen="the front and both sides", over=.05, plinth=.02)
    # 5: the cottage with a glazed veranda
    putty5, redtin, oldwood, footg = "#a5977f", "#9a4a42", "#4f2f28", "#7a7468"
    b = windows([(2.45, 1.2, 2.55, 3.85, 2), (7.55, 1.1, 2.55, 3.85, 2)], WHITE, 2.2) + windows([(2.35, .55, .5, 1.25, 1)], "#2f2a28", 2.2) + [slab(3.6, 6.5, 0, 2.3, 0, 4.25, putty5), slab(3.35, 6.75, -.25, 2.3, 4.25, 4.42, "#6d3a34"), slab(3.58, 6.52, -.03, 0, 0, 1.45, footg), slab(3.55, 3.62, -.06, .0, 0, 4.25, "#7a4038")]
    b += windows([(5.05, 2.4, 2.5, 4.0, 4)], oldwood) + [slab(3.85, 6.25, -.1, -.05, 3.55, 3.62, oldwood), slab(4.3, 4.36, -.1, -.05, 2.5, 4.0, oldwood), slab(3.75, 6.35, -.16, 0, 2.36, 2.45, "#7a4038")] + rail(3.4, 6.7, -.2, 4.42, 1.05, "#6d3a34", .3, ends=2.0) + [slab(3.4, 6.7, -.22, -.18, 4.95, 5.0, "#6d3a34")]
    b += [slab(3.3, 6.8, 3.3, 6.2, 5.0, 7.5, putty5), slab(3.1, 7.0, 2.9, 6.4, 7.5, 7.66, "#5a302c")] + windows([(3.85, .6, 5.75, 6.9, 1), (5.0, .75, 5.75, 6.95, 1), (6.2, .65, 5.75, 6.95, 1)], WHITE, 3.3) + [slab(1.0, 1.25, 2.1, 2.2, 3.4, 3.75, "#3a3634"), slab(-.03, 10.0, 2.17, 2.2, 0, 1.4, footg)]
    V5 = ((6.5, 0), (6.5, 2.2))
    b += [slab(6.5, 7.6, .8, 2.2, 1.3, 1.5, "#8a8478")] + [slab(7.6 + .29 * k, 7.9 + .29 * k, .9, 2.1, -.2, 1.5 * (6 - k) / 7, "#8a8478") for k in range(6)] + rail(6.55, 7.6, .85, 1.5, .95, "#7a4038", .2) + [pitch(7.6, 2.4, 9.4, 1.1, .82, .87, "#7a4038", .05), pitch(7.6, 1.9, 9.4, .6, .82, .87, "#7a4038", .05), on(V5, 1.0, 1.9, 1.5, 3.6, "#6d4a3c", out=.05), slab(6.6, 7.3, .78, .82, .1, 1.1, "#a5502f", pattern="brick")]
    b += tree(.2, .4, 4.6, .8, 5.2, ("#4a7034", "#5a8040", "#416030")) + tree(11.6, 1.6, 3.2, .7, 3.6) + [q for t in (4.4, 6.6, 7.0) for q in clump(t, -.6, .9, .9, "#6d8f3c", "#e0b030")] + clump(9.0, -.4, 1.0, .9, "#6d8f3c", "#d8c050")
    b += lane((-3.0, -1.1), (13.6, -1.1), "mesh", "#5f7a62", None, ("#a59f94", .12), 1.4, 2.8) + [slab(-3.05 + 2.77 * k, -2.93 + 2.77 * k, -1.16, -1.04, 0, 1.55, "#8a4a40") for k in range(7)]
    sl("439609699", "Stary dom z oszkloną werandą pod czerwoną blachą, ul. Słoneczna 5", "an old single-storey house of grey-beige render on a rough foot under a steep red sheet roof: in the middle a square veranda glazed with old brown casements of four lights, a terrace with an iron rail on top of it and a flat dormer with three narrow windows behind; steps with a red rail at the side, sunflowers and a mesh fence in green frames.",
       [22.9649442, 53.8507870], 10.0, 15.0, colors(putty5, redtin, WHITE, footg, chimney="#7a4a40"), 4.75, [par(0, 10, 2.2, 10.3, 4.75, 8.35, redtin, putty5, (.35, .35))], b, party=False, low=[(-1, 3.6, -1, 2.2, .05), (6.5, 11, -1, 2.2, .05), (3.6, 6.5, -1, 2.2, .06), (-1, 4.25, 10.35, 16, 4.0), (4.25, 11, 10.35, 16, .05)],
       chimneys=[(7.4, 6.6, 9.2)], outer=[(4.4, 1.1, 2.4, 1.3), (4.0, 1.0, 5.4, 1.2)], rear=[(6.6, 1.2, 2.4, 1.3)], facades=dict(left=holes((4.0, 1.1, 2.4, 1.3), (4.4, 1.0, 5.4, 1.2))), seen="the front and a slant of both sides", over=.3)
    # 3
    dove, shing, soot3 = "#b0b5b9", "#7a7068", "#6d5a4c"
    b = [slab(0, 10.3, 2.26, 2.3, 1.1 + .2 * k, 1.12 + .2 * k, "#8f959a") for k in range(16)] + [slab(0, 10.32, 2.25, 2.3, 0, .95, soot3), slab(3.5, 6.9, 0, 2.4, 0, 4.05, dove), slab(3.3, 7.2, -.35, 2.6, 4.05, 4.22, "#5a5048"), slab(3.48, 6.92, -.03, 0, 0, .9, soot3)] + [slab(3.5, 6.9, -.02, 0, 1.0 + .2 * k, 1.02 + .2 * k, "#8f959a") for k in range(15)]
    b += windows([(7.75, .85, 1.7, 3.5, 1), (1.9, 1.1, 1.8, 3.3, 2)], WHITE, 2.26) + windows([(5.1, 2.9, 1.8, 3.8, 4)], WHITE) + [slab(3.68, 6.52, -.075, -.06, 1.85, 2.4, "#c5cacc"), slab(3.6, 6.6, -.14, 0, 1.6, 1.72, "#8a9094"), slab(2.8, 6.5, 2.9, 6.2, 4.7, 7.0, dove), slab(2.6, 6.7, 2.5, 6.4, 7.0, 7.16, "#5a5048")] + windows([(4.6, 2.2, 5.0, 6.4, 3)], WHITE, 2.9) + [slab(2.8, 6.5, 2.88, 2.9, 4.8 + .22 * k, 4.82 + .22 * k, "#8f959a") for k in range(10)]
    b += [slab(5.4, 5.9, 5.6, 6.1, 7.1, 8.3, "#4a4644"), slab(6.9, 7.9, .6, 2.3, 0, .5, "#8a857c")] + [q for t, d, w_, y in ((1.0, .2, 5.4, 6.4), (3.0, -.2, 3.6, 5.2)) for q in tree(t, d, w_, .3, y, ("#7a9a3c", "#8fae4c", "#6d8c34"))] + spruce(13.6, 1.6, 2.6, 7.4, "#3f5f38") + [slab(-2.4 + .155 * k, -2.31 + .155 * k, -1.1, -1.05, .1, 1.35, "#8a8e92") for k in range(108)] + [slab(-2.4, 14.3, -1.05, -1.0, y, y + .06, "#6d7276") for y in (.4, 1.05)]
    sl("440236363", "Stary dom w szarym sidingu z oszkloną werandą, ul. Słoneczna 3", "an old low house clad in dove-grey boards under worn fibre shingles: a square glazed veranda with lace curtains in the middle, a boarded flat dormer behind it, white windows, a willow before the left half and a fence of grey bars.", [22.9651400, 53.8509795], 10.3, 14.1, colors(dove, shing, WHITE, soot3, chimney="#5a504a"), 4.3,
       [par(0, 10.3, 2.3, 10.7, 4.3, 7.85, shing, dove, (.3, .3))], b, party=False, low=[(-1, 3.5, -1, 2.3, .05), (6.9, 11, -1, 2.3, .05), (3.5, 6.9, -1, 2.3, .06), (-1, 11, 10.75, 15, 3.8)], chimneys=[(7.6, 6.6, 8.7)], outer=[(3.6, 1.1, 1.7, 1.4), (4.2, 1.0, 5.0, 1.2)], rear=[(3.0, 1.2, 1.7, 1.3), (7.4, 1.2, 1.7, 1.3)],
       facades=dict(left=holes((4.4, 1.0, 5.0, 1.2), (4.0, 1.1, 1.7, 1.4))), seen="the front past the willow", over=.4)


CREAM17 = "#c9b898"


def sloneczna_west(street):
    """The side of the even numbers, from the south."""
    sl = street("ulica Słoneczna")

    def stepped(way, name, what, anchor, w, D, ww, mirror, wall, roof, edge, frame, foot, decor, **more):
        """Half of a pair under one wide low gable that steps down towards the outer walls."""
        b = [body([(0, 6.6), (4.2, 6.6), (4.2, 8.25), (0, 9.3)], 0, D, wall), body([(4.2, 6.0), (ww, 6.0), (ww, 7.0), (4.2, 7.85)], 0, D, wall), pitch(0, 9.32, 4.5, 8.2, -1.0, D + .5, roof), pitch(4.2, 7.9, 9.0, 6.65, -1.0, D + .5, roof)]
        b += [pitch(0, 9.2, 4.5, 8.08, -1.06, -1.0, edge, .27), pitch(4.2, 7.78, 9.0, 6.53, -1.06, -1.0, edge, .27), pitch(0, 9.27, 4.5, 8.15, -.98, -.0, more["soffit"], .04), pitch(4.2, 7.85, 8.9, 6.62, -.98, -.0, more["soffit"], .04)]
        b += windows([(1.95, 2.1, 5.85, 8.0, 2), (2.05, 1.7, 2.95, 5.0, 2), (5.05, 1.5, 3.8, 5.2, 2)], frame) + [face(((0, 0), (30, 0)), [(4.45, 6.15), (6.3, 6.15), (6.3, 6.95), (4.45, 7.4)], frame, out=.03), face(((0, 0), (30, 0)), [(4.55, 6.25), (5.35, 6.25), (5.35, 7.05), (4.55, 7.25)], "#4d5a62", out=.05), face(((0, 0), (30, 0)), [(5.42, 6.25), (6.2, 6.25), (6.2, 6.87), (5.42, 7.03)], "#4d5a62", out=.05)]
        b += [slab(.1, 4.0, -1.1, 0, 5.5, 5.7, more["slab"]), slab(.1, 4.0, -1.1, 0, 2.65, 2.85, more["slab"])] + [p for y in (2.85, 5.7) for p in fins(.15, 3.95, -1.04, y, .95, "boards", "#6d4434", ends=1.0)]
        sl(way, name, what, anchor, w, D, colors(wall, roof, frame, foot[1], chimney="#a59c8c"), 6.1, [flat([.1, ww - .1, .2, D - .2], roof, 6.12)], b + decor, mirror=mirror, ground=foot, low=[(ww, w + 1, -1, 5.55, .05)] + more.get("low", []), chimneys=[(2.4, 7.0, 10.2)], outer=(),
           rear=[(2.0, 1.6, 3.4, 1.4), (5.6, 1.4, 3.4, 1.4)], seen=more["seen"], over=.05)
    oat, rusty, stone20 = "#cfc2a0", "#7a4a34", "#6d4438"
    F = ((0, 0), (7.2, 0))
    b = rubble(F, 0, 7.2, 0, 2.55, "#b5a898", (stone20, "#7a5044", "#5f3a30"), size=.55, out=.045) + windows([(5.3, 1.3, .9, 2.0, 2)], "#4a322a", -.06) + [*dish(3.9, -.3, 6.9, .5, color="#d9d8d2"), slab(5.6, 5.9, -.05, 0, 5.4, 5.6, "#8a7a5c")] + free_side(7.2, 11.5, [(3.0, 1.3, 3.8, 1.3), (7.6, 1.3, 3.8, 1.3), (5.2, 1.2, .9, 1.1)], "#4a322a")
    b += clump(4.8, -1.8, 4.2, 4.4, "#6d8a40", "#8a9a50") + clump(8.6, -2.6, 4.6, 3.6, "#6d8a40", "#7a9a48") + clump(12.0, -3.0, 4.0, 3.2, "#5f7f3a", "#7a9a48") + thujas(-.0, .1, -2.4, 6.6, 1, ("#8a9a3c",), 2.4) + thujas(1.6, 1.7, -2.6, 6.2, 1, ("#7a8f38",), 2.0) + lane((-.2, -4.7), (13.6, -4.7), "pales", "#7a4a38", "#cfcabd", ("#a59f94", .12), 1.4, 4.6)
    stepped("439610327", "Beżowy dom pod schodkowym dachem, ul. Słoneczna 20", "the left half of a pair under one wide low gable that drops by a step towards each side: oat-coloured roughcast on a foot of big brown stones, chocolate windows, one of them cut slantwise under the roof, a balcony of brown boards, a satellite dish; thujas and an overgrown garden.", [22.9635161, 53.8495147], 8.0, 11.5, 7.2, True, oat, "#6d4a3c", rusty, "#4a322a", (2.55, stone20), b,
            soffit="#7a5038", slab="#d5ccb4", seen="the front between the bushes")
    whitew, bluegrey = "#e6e6e2", "#8a9aa2"
    b = [*dish(4.05, -.3, 6.7, .4, color="#c9c9c5"), slab(7.12, 7.25, -.1, 0, 0, 7.0, "#5a4038")] + free_side(7.3, 11.4, [(3.4, 1.0, 5.6, .8), (6.4, .9, 5.6, 1.3), (3.4, 1.0, 3.2, 1.2)], "#4a322a") + thujas(1.0, 1.1, -2.6, 6.4, 1, ("#8a9a3c",), 2.6) + thujas(2.9, 3.0, -2.4, 6.0, 1, ("#7a8f38",), 2.2) + clump(5.2, -1.8, 3.0, 4.2, "#7a9a48", "#94a858") + clump(7.8, -1.4, 2.6, 2.0, "#6d8a40", "#c86a50")
    b += lane((-.0, -4.7), (4.2, -4.7), "pales", "#7a4a38", None, ("#a59f94", .12), 1.4, 4.2) + lane((4.2, -4.7), (12.8, -4.7), "pales", "#7a4a38", None, None, 1.4, 4.3) + [slab(8.8 + 1.0 * k, 10.0 + 1.0 * k, -3.0, -2.0, 0, 1.5, "#4a7a34", shape="bush", top="#5a8a40") for k in range(5)]
    stepped("439610359", "Biały dom pod schodkowym dachem, ul. Słoneczna 18", "the right half of the pair with no. 20: white render, the same stepped low gable edged in blue-grey sheet, chocolate windows with one cut slantwise, a balcony of brown boards; two thick thujas stand before it.", [22.9635815, 53.8495747], 8.1, 11.4, 7.3, False, whitew, bluegrey, bluegrey, "#4a322a", (2.4, "#d5d3cc"), b, soffit="#6d4a3c", slab="#d9d7d0", seen="the front between the thujas and a slant of the right side")
    # 16 and 14
    sandst, maroon16, cherryw = "#bfb098", "#6d3530", "#6a2f2a"
    peak16 = ((6.1, 11.9), 1.68, (4.5, 9.2), 1.6, -.75)
    b = windows([(2.0, 1.55, 6.5, 8.0, 2), (1.95, 1.6, 3.7, 5.1, 2)], WHITE) + windows([(6.1, 1.4, 5.65, 7.8, 2), (6.1, 1.35, 2.95, 5.0, 2), (6.3, 1.6, 1.0, 2.1, 2)], WHITE, 1.3) + [face(((0, 1.3), (30, 1.3)), [(5.45, 9.2), (6.75, 9.2), (6.1, 10.35)], WHITE, out=.03), face(((0, 1.3), (30, 1.3)), [(5.6, 9.3), (6.6, 9.3), (6.1, 10.15)], "#4d5a62", out=.05)]
    b += loggias(4.5, 7.8, 1.3, (2.85, 5.6), "pales", maroon16, "#cfc4b0", 1.0, (.32, "#8a4438", 5.4)) + tri_dormer(2.2, .9, 8.95, 1.5, 1.45, 2.4, "#8a9aa0") + [slab(7.8, 9.1, 4.4, 7.4, 2.6, 2.8, "#b5aa98"), slab(4.3, 4.4, -.1, 0, 5.8, 6.4, "#6a6c70")] + [slab(7.85, 9.05, 4.4 - .3 * (k + 1), 4.4 - .3 * k, 2.7 * (9 - k) / 10 - .3, 2.7 * (9 - k) / 10, "#b5aa98") for k in range(9)] + [slab(9.05, 9.1, 1.6 + .22 * k, 1.72 + .22 * k, .2 + .21 * k, 1.2 + .21 * k, cherryw) for k in range(13)]
    b += [on(side(7.8, 10), 5.2, 6.1, 2.85, 4.9, "#7a4434", out=.05)] + clump(3.6, -2.2, 2.6, 2.4, "#7a9a48", "#c89a88") + clump(6.0, -2.4, 2.6, 2.0, "#7a9a48", "#94a860") + [slab(2.0, 2.3, -3.9, -3.6, 0, 9.0, "#8f8c84")] + foliage([[1.3, 3.0, .2, 6.8]], d=-3.95, size=.6, colors=("#4a7a30", "#5a8a38", "#6d9a44")) + foliage([[-.3, 1.2, .2, 4.6]], d=-3.4, size=.6, colors=("#4a7a30", "#5a8a38", "#6d9a44"))
    b += lane((-.0, -4.9), (4.0, -4.9), "pales", "#6d4034", None, None, 1.4, 4.0) + foliage([[-.0, 4.6, .1, 1.9]], d=-4.95, size=.62, colors=("#4a7a30", "#5a8a38", "#6d9a44")) + lane((4.0, -4.9), (13.4, -4.9), "pales", "#6d4034", None, ("#a59f94", .1), 1.45, 3.1) + clump(10.6, -2.6, 3.2, 2.4, "#6d8a44", "#8aa058")
    kop(sl, "1106005652", "Beżowy dom ze stromym szczytem i czereśniowymi balustradami, ul. Słoneczna 16", KOPERTA + ": sand-beige roughcast, white windows, upright maroon pales in the loggias on a brick corner pier, a triangle of glass in the peak and a glazed triangular dormer beside it; wild vine climbs over the street pole and the fence.", [22.9637054, 53.8497015], 9.1, 10.0, 4.5, 1.3, 8.85, 11.6, sandst, "#6d4038", WHITE, b, mirror=True, ww=7.8,
        peak=(*peak16, "#6d3f34", maroon16), chimney="#a59c8c", chimneys=[(3.6, 5.6, 12.4)], outer=[(8.4, 1.0, 3.6, 1.2)], rear=[(2.0, 1.6, 6.4, 1.4), (2.0, 1.6, 3.6, 1.4)], seen="the front")
    calc, tarw, ivy = "#e8e8e6", "#26262a", ("#4a7a30", "#5a8a38", "#6d9a44")
    b = windows([(2.4, 2.0, 6.65, 8.1, 3), (2.4, 2.0, 3.75, 5.3, 3), (3.2, 1.5, 1.2, 2.2, 2)], tarw) + windows([(6.1, 1.7, 5.7, 7.9, 2), (6.1, 1.7, 2.95, 5.0, 2), (6.0, 1.5, .9, 2.2, 2)], tarw, 1.3) + loggias(4.2, 8.1, 1.3, (2.85, 5.6), "pales", "#33292a", "#d9d8d2", 1.0) + tri_dormer(2.3, .9, 8.95, 1.5, 1.45, 2.4, "#7a3a30")
    M = side(8.1, 10)
    b += [slab(8.1, 9.3, 3.6, 9.8, 5.45, 5.62, "#d9d8d2")] + [slab(9.22, 9.27, 3.65 + .2 * k, 3.77 + .2 * k, 5.65, 6.6, "#33292a") for k in range(31)] + [slab(8.15, 9.25, d, d + .05, y, y + .8, "#33292a", pattern="timber_upright") for d in (3.62, 9.72) for y in (5.7,)] + [on(M, 5.2, 6.1, 2.85, 4.9, "#5a2f2a", out=.05), on(M, 5.0, 5.9, 5.65, 7.4, "#33292a", out=.05)] + window_on(M, 7.4, .8, 3.7, 4.5, "#33292a", across=1) + window_on(M, 9.0, .6, 3.5, 4.3, "#33292a", across=1) + window_on(M, 3.6, .3, 3.4, 4.4, "#8a8a88", across=1)
    b += [slab(8.1, 9.3, 4.6, 6.8, 2.65, 2.85, "#a59488")] + [slab(8.15, 9.25, 4.6 - .3 * (k + 1), 4.6 - .3 * k, 2.75 * (10 - k) / 11 - .3, 2.75 * (10 - k) / 11, "#a59488") for k in range(10)] + [slab(9.24, 9.29, 1.5 + .22 * k, 1.62 + .22 * k, .2 + .2 * k, 1.2 + .2 * k, "#33292a") for k in range(15)]
    b += spruce(5.4, -2.4, 4.8, 9.6, "#7d9a90") + clump(6.6, -3.4, 2.4, 2.6, "#7ab04c", "#94c060") + foliage([[-.1, 1.0, .2, 4.4]], d=-.15, size=.55, colors=ivy) + [slab(-.0 + .9 * k, 1.1 + .9 * k, -5.4, -4.5, 0, 1.8 + .1 * (k % 3), ivy[k % 3], shape="bush", top=ivy[(k + 1) % 3]) for k in range(11)] + lane((10.0, -4.9), (11.4, -4.9), "pales", "#5f3a34", None, None, 1.5, 1.4) + [slab(11.5 + .9 * k, 12.6 + .9 * k, -5.4, -4.5, 0, 1.5, ivy[k % 3], shape="bush", top=ivy[(k + 1) % 3]) for k in range(4)]
    kop(sl, "1106005629", "Biały dom z czarnymi oknami za bluszczowym płotem, ul. Słoneczna 14", KOPERTA + ": white render with black frames, black pales in the loggias and on a long balcony along the free side under the big maroon roof, dark stairs up to the side door, a triangular dormer; a tall spruce hides the gable and the fence has vanished under wild vine.", [22.9637791, 53.8497721], 9.3, 10.0, 4.2, 1.3, 9.0, 11.6, calc, "#6d3330", tarw, b, ww=8.1,
        peak=((6.2, 11.9), 1.75, (4.2, 9.2), 1.5, -.75, "#5f2f2a", "#5f2f2a"), chimney="#a59c8c", chimneys=[(3.7, 5.6, 12.4)], outer=(), rear=[(2.0, 1.6, 6.4, 1.4), (2.0, 1.6, 3.6, 1.4)], seen="the front past the spruce and the right side")
    # 12 and 10
    coal, ochf, tealk = "#4a5552", "#c08a3c", "#9a6238"
    b = windows([(2.2, 1.7, 6.5, 8.0, 2), (2.2, 1.8, 3.7, 5.1, 2), (1.9, 1.4, 1.2, 2.1, 2)], tealk) + windows([(6.1, 1.6, 5.6, 7.6, 2), (6.1, 1.6, 2.9, 4.9, 2), (6.1, 1.4, 1.0, 2.1, 2)], tealk, 1.3) + loggias(4.6, 7.7, 1.3, (2.75, 5.5), "iron", "#3a3634", "#d5d3cc", .95) + tri_dormer(2.4, .9, 8.6, 1.7, 1.5, 2.4, "#6d7a7c") + [slab(-.0, .1, -.1, .05, 0, 8.6, "#6d3a34")]
    b += tree(5.0, -2.2, 6.4, 1.4, 7.6, ("#6d9040", "#7fa04a", "#5f8238")) + clump(9.0, -2.6, 4.4, 2.6, "#6d8a34", "#84a044") + clump(12.0, -2.8, 3.6, 2.2, "#5f8038", "#7a9a48") + thujas(-.4, -.3, -2.0, 7.4, 1, ("#5a8a30",), 1.6) + clump(.4, -2.2, 2.4, 4.0, "#8a8a3c", "#a58a48") + lane((-.0, -4.6), (14.4, -4.6), "pales", "#7a4034", None, ("#a59f94", .1), 1.45, 3.0)
    b += [slab(7.7, 9.0, 5.0, 7.4, 2.55, 2.75, "#a59488")] + [slab(7.75, 8.95, 5.0 - .3 * (k + 1), 5.0 - .3 * k, 2.65 * (9 - k) / 10 - .3, 2.65 * (9 - k) / 10, "#7a4438") for k in range(9)] + [on(side(7.7, 8.8), 5.6, 6.5, 2.8, 4.8, "#7a4434", out=.05)]
    kop(sl, "439610322", "Biały dom na ochrowym parterze pod szpiczastym daszkiem, ul. Słoneczna 12", KOPERTA + ": white over a warm ochre ground floor, amber-brown window frames, a steep gable edged in dark teal, a glazed triangular dormer on a patched roof; an apple tree covers half the front, red-brown pales with pointed heads.", [22.9638816, 53.8498916], 9.0, 8.8, 4.6, 1.3, 8.5, 11.0, calc, "#8a5a48", tealk, b, mirror=True, ww=7.7,
        peak=((6.25, 11.6), 1.95, (4.6, 8.9), 1.3, -.75, "#4a4a44", coal), foot=(2.6, ochf), chimney="#c5c2b8", chimneys=[(4.0, 5.4, 11.9)], outer=(), rear=[(2.0, 1.6, 6.3, 1.4), (2.0, 1.6, 3.5, 1.4)], seen="parts of the front past the apple tree")
    calcium, brickr, vine = "#d2cdbf", "#8a3f3a", ("#6d9a3c", "#84ac4c", "#5a8a34")
    b = windows([(2.5, 1.85, 6.35, 7.7, 3), (2.5, 1.95, 3.7, 5.0, 3)], WHITE) + windows([(6.3, 1.7, 5.6, 7.7, 3), (6.3, 1.6, 2.9, 4.8, 2), (6.2, 1.6, .9, 2.1, 2)], WHITE, 1.1) + gate(2.9, 2.2, 2.35, "#4a322c") + loggias(4.8, 8.0, 1.1, (2.75, 5.5), "iron", "#7a5a4c", "#cfc8b8", .95) + tri_dormer(2.5, .9, 8.4, 1.8, 1.55, 2.4, brickr) + [slab(.4, 4.8, -1.4, 0, 2.7, 2.85, "#8f8a80")] + rail(.4, 8.0, -1.35, 2.85, .95, "#7a5a4c", .22) + posts((.5, 4.7), -1.35, 2.7, "#8f8a80", .14)
    J = side(8.0, 9.9)
    b += foliage([[3.8, 8.6, 2.6, 5.0], [6.4, 8.6, .4, 3.0], [.8, 4.4, 3.0, 3.8]], d=-1.5, size=.66, colors=vine) + thujas(-.2, -.1, -2.2, 7.2, 1, ("#5a8a30",), 1.5) + [sheet(5.2, 5.75, 1.2, 3.8, 9.7, 10.8, "#2f3a4a", over=0, thick=.1)] + [on(J, 5.2, 6.1, 2.8, 4.8, "#7a4434", out=.05), slab(8.0, 9.2, 4.8, 7.0, 2.55, 2.75, "#b5ae9f")] + [slab(8.05, 9.15, 4.8 - .3 * (k + 1), 4.8 - .3 * k, 2.65 * (10 - k) / 11 - .3, 2.65 * (10 - k) / 11, "#b5ae9f") for k in range(10)] + rail(8.05, 9.15, 6.95, 2.75, .9, "#7a5a4c", .16)
    b += lane((-.0, -4.6), (6.4, -4.6), "iron", "#7a4a3c", "#d5d0c2", None, 1.55, 6.4, "#b55a48") + lane((6.4, -4.6), (13.0, -4.6), "pales", "#6d4034", "#d5d0c2", None, 1.45, 6.6, "#b55a48")
    kop(sl, "439610531", "Dom z białych bloczków w winorośli, ul. Słoneczna 10", KOPERTA + ", its split-faced pale blocks never rendered: white windows in threes, a dark brown garage door under a terrace grown over with a grape vine, a triangular dormer, a steep gable edged in brick red with white soffits and solar panels leaning by it; stairs along the side, white brick piers.", [22.9639528, 53.8499550], 8.0, 9.9, 4.8, 1.1, 8.3, 11.1, calcium, "#8a4a44", WHITE, b, pattern="brick",
        peak=((6.4, 11.4), 2.05, (4.7, 8.6), 1.3, -.75, "#d9d6cc", brickr), chimney="#cfcabc", chimneys=[(4.2, 5.4, 11.9)], outer=[(7.6, .9, 3.6, 1.1)], rear=[(2.0, 1.6, 6.2, 1.4), (2.0, 1.6, 3.5, 1.4)], seen="the front past the vine and the right side")
    # 8 and 6
    creamy, chest, hazel = "#d2cba6", "#6d3f34", "#7a4a34"
    b = windows([(2.1, 1.95, 6.35, 7.7, 2), (2.2, 1.95, 3.55, 5.0, 2)], WHITE) + windows([(6.0, 1.5, 5.6, 7.6, 2), (6.0, 1.5, 2.8, 4.8, 2), (6.0, 1.3, .9, 2.0, 2)], WHITE, 1.4) + windows([(6.0, .9, 9.0, 9.5, 1)], WHITE, 1.4) + gate(2.4, 2.5, 2.3, hazel) + loggias(4.5, 7.8, 1.4, (2.7, 5.45), "iron", "#5a4a40", "#cfc8a8", .95) + [*dish(5.2, .4, 8.7, .4), slab(-.0, .1, -.1, .05, 0, 8.2, "#7a4a34")]
    b += foliage([[-.2, 4.2, 2.2, 3.0], [-.3, .9, .3, 2.6]], d=-1.6, size=.6, colors=vine) + clump(7.4, -2.2, 5.6, 5.2, "#6d9a40", "#84ac50") + clump(3.8, -2.4, 3.4, 3.4, "#6d9a40", "#84ac50") + lane((-.0, -4.3), (4.8, -4.3), "pales", "#5f3f34", "#d5d0c2", None, 1.55, 4.8, "#b55a40") + lane((4.8, -4.3), (13.2, -4.3), "pales", "#5f3f34", "#d5d0c2", ("#d5d0c2", .35), 1.45, 4.2, "#b55a40")
    kop(sl, "439610217", "Kremowy dom ze stromym szczytem w winorośli, ul. Słoneczna 8", KOPERTA + ": cream-yellow roughcast, white windows, thin iron in the loggias, a brown garage door framed by a grape vine, the big gable edged in chestnut; bushes, brown pales and white brick piers with orange caps.", [22.9640608, 53.8500854], 7.8, 10.1, 4.5, 1.4, 8.1, 10.4, creamy, "#6d4038", WHITE, b, mirror=True, d0=0,
        peak=((6.0, 11.3), 1.9, (4.5, 8.5), 1.4, -.75, "#6d4434", chest), chimney="#b5b0a4", chimneys=[(1.6, 5.4, 11.3)], outer=[(7.6, .9, 3.4, 1.1)], rear=[(2.0, 1.6, 6.0, 1.4), (2.0, 1.6, 3.4, 1.4)], seen="the front past the bushes")
    taupe6, gneiss, chestn, ice6 = "#b5a591", "#a58a78", "#7a4438", "#d9dad8"
    b = windows([(2.3, 1.65, 6.15, 7.55, 2), (2.3, 1.65, 3.65, 5.05, 2)], WHITE) + windows([(6.1, 1.45, 5.45, 7.45, 2), (6.1, 1.5, 2.8, 4.9, 2), (6.1, 1.7, 1.1, 2.4, 2)], WHITE, 1.4) + windows([(6.05, .55, 8.95, 9.5, 1)], "#4a322a", 1.4) + gate(2.35, 2.4, 2.35, "#5a332c") + [slab(1.0, 3.7, -.35, 0, 2.42, 2.58, "#8a5a4c"), body([(4.6, 2.7), (7.8, 2.7), (7.8, 7.5), (7.25, 8.6), (4.6, 8.6)], 1.37, 1.4, ice6)]
    b += [q for a, z, y0, y1 in ((0, 1.1, 0, 2.6), (3.65, 4.55, 0, 2.6)) for q in rubble(((0, 0), (7.8, 0)), a, z, y0, y1, "#8a7464", (gneiss, "#b59a88", "#94796a"), size=.36, out=.03)] + rubble(((4.6, 1.4), (7.8, 1.4)), 0, .56, 0, 2.6, "#8a7464", (gneiss, "#b59a88", "#94796a"), size=.36, out=.03) + rubble(((4.6, 1.4), (7.8, 1.4)), 2.4, 3.2, 0, 2.6, "#8a7464", (gneiss, "#b59a88", "#94796a"), size=.36, out=.03)
    b += loggias(4.6, 7.8, 1.4, (2.75, 5.45), "pales", chestn, "#d9d6cc", 1.0) + [slab(7.8, 8.5, -.08, 1.4, 5.27, 5.45, "#d9d6cc")] + fins(7.8, 8.45, -.02, 5.45, .9, "pales", chestn) + [*dish(3.7, -.6, 3.7, .7), slab(-.0, .1, -.1, .05, 0, 8.2, "#8a5a44"), slab(8.0, 8.06, .4, .46, 0, 5.27, "#2f2d2e"), slab(8.42, 8.48, .4, .46, 0, 5.27, "#2f2d2e")]
    X = side(7.8, 10.1)
    b += [on(X, 5.0, 5.9, 2.8, 4.8, "#5a332c", out=.05), slab(7.8, 9.1, 4.6, 6.8, 2.55, 2.75, "#4a4442")] + [slab(7.85, 9.05, 4.6 - .3 * (k + 1), 4.6 - .3 * k, 2.65 * (10 - k) / 11 - .08, 2.65 * (10 - k) / 11, "#2f2d2e") for k in range(10)] + [slab(9.02, 9.07, 1.6 + .5 * k, 1.64 + .5 * k, .2 + .44 * k, 1.2 + .44 * k, "#2f2d2e") for k in range(6)]
    b += [q for k in range(5) for q in clump(4.6 + .85 * k, -2.6, 1.2, 1.0 + .1 * (k % 2), "#5f8a3c", ("#d8789a", "#c84a5a")[k % 2])] + clump(1.0, -2.8, 1.8, 1.1, "#6d9044") + tree(13.4, -.6, 5.2, 1.0, 5.8, ("#6d9a40", "#7fac4c", "#5f8a38")) + lane((-.1, -4.3), (6.2, -4.3), "pales", "#4a332c", None, ("#a59f94", .1), 1.4, 3.1) + lane((6.2, -4.3), (16.0, -4.3), "pales", "#4a332c", None, ("#a59f94", .1), 1.4, 3.2)
    kop(sl, "439610268", "Kawowy dom z białą wnęką loggii i piwoniami, ul. Słoneczna 6", KOPERTA + ": taupe render, the recess of the loggias painted white, chestnut-brown pales, white windows, a ground floor framed in rosy flat stones with a brown garage door, a satellite dish as big as a table; the upper balcony runs on past the corner on two thin posts. Peonies behind a brown fence.", [22.9641225, 53.8501455], 7.8, 10.1, 4.6, 1.4, 8.1, 10.4, taupe6, "#6d463c", WHITE, b,
        peak=((6.0, 11.4), 2.0, (4.6, 8.4), 1.5, -.75, "#8a5030", "#4a322c"), chimney="#7a8a94", chimneys=[(4.1, 5.4, 11.8)], outer=[(8.0, .9, 3.6, 1.1)], rear=[(2.0, 1.6, 6.0, 1.4), (2.0, 1.6, 3.4, 1.4)], seen="the front")
    # the cream house in its garden and the red timber house
    eggy, graph, ironb, brickc = "#dcd4b8", "#44464a", "#6d5a4c", "#a5503c"
    b = windows([(4.6, 1.2, 4.7, 6.0, 2), (4.4, 1.2, 2.05, 3.4, 2), (8.4, 1.2, 4.7, 6.0, 2), (8.4, 1.2, 2.05, 3.4, 2)], WHITE) + windows([(11.4, 1.2, 2.2, 3.5, 2)], WHITE, 2.6) + [slab(-1.0, 2.6, -1.0, 4.2, 3.75, 3.95, "#d5ccb0"), slab(-1.3, 2.9, -1.4, 4.6, 6.75, 6.9, graph), sheet(-1.3, 2.9, -1.4, 1.6, 6.9, 7.5, graph, over=0)]
    b += rail(-.95, 2.55, -.94, 3.95, .95, ironb, .17, ends=.9) + [slab(-.97, -.93, -.9 + .17 * k, -.87 + .17 * k, 3.95, 4.9, ironb) for k in range(30)] + [slab(-.98, -.92, -.94, 4.2, y, y + .05, ironb) for y in (4.05, 4.88)] + posts((-.95, 2.5), -.95, 6.75, ironb, .1, 3.95) + [slab(-.0, 2.0, 0, 4.3, 0, 3.75, eggy), slab(1.95, 2.0, .3, 4.2, 3.95, 6.75, eggy)]
    b += [slab(13.2, 15.6, 3.4, 9.0, 0, 2.7, "#6d4438", pattern="timber_upright"), slab(13.0, 15.9, 3.1, 9.2, 2.7, 2.86, "#8a9aa8"), slab(12.6, 13.0, 2.54, 2.6, 1.0, 2.0, "#e6e4dc"), slab(-.0, 13.2, -.02, -.0, 0, .5, "#7a7468")]
    b += thujas(7.0, 7.1, -3.6, 7.8, 1, ("#8a9a3c",), 3.0) + clump(7.0, -4.2, 4.4, 3.6, "#8a9a3c", "#a5a848") + clump(4.6, -4.4, 2.2, 2.6, "#a5a83c", "#b8b84c") + [dict(rect_m=[1.6, 4.0, -4.6, -2.2], from_m=0, to_m=2.4, shape="bush", color="#4a7a30", top="#5a8a38"), dict(rect_m=[-3.0, -.4, -4.4, -1.8], from_m=0, to_m=2.6, shape="cone", color="#5a7a34")] + [q for t, d, w_, y, c in ((-1.6, -5.4, 1.8, 1.0, "#94a040"), (.4, -5.8, 2.0, 1.1, "#4a7a34"), (2.4, -5.8, 1.8, 1.0, "#5a8038"), (.8, -3.2, 2.0, 1.4, "#6d8f44")) for q in clump(t, d, w_, y, c, "#c87a90" if y > 1.3 else None)]
    b += lane((-5.0, -7.3), (9.4, -7.3), "mesh", "#7a4a3c", None, ("#a59f94", .1), 1.4, 2.8) + lane((9.4, -7.3), (15.8, -7.3), "iron", "#9a4a3c", None, None, 1.5, 3.2) + [q for k in range(3) for q in clump(16.6 + 1.7 * k, -5.8, 2.6, 4.2, "#7a9a38", "#94a848")]
    sl("439609687", "Kremowy dom z balkonem na narożniku w ogrodzie, ul. Słoneczna", "a two-storey house of cream render under a low graphite hipped roof with a broad brick chimney: at the left corner a balcony with curved iron under a little roof of its own, white windows, a dark timber shed at the right; the garden is full of clipped bushes, a tall yellowing cypress stands in the middle.", [22.9645692, 53.8506874], 13.2, 9.7,
       colors(eggy, graph, WHITE, "#7a7468", chimney=brickc), 6.75, [hipped((1.6, 13.2, 0, 8.05), 6.75, 9.15, graph, eggy)], b, party=False, low=[(-1, 2.0, -1, 4.35, 3.75), (9.92, 14, -1, 2.6, .05), (9.4, 14, 8.05, 11, .05)], chimneys=[(4.6, 3.6, 9.9)], outer=[(4.6, 1.2, 4.6, 1.3)], rear=[(3.0, 1.2, 2.0, 1.3), (7.0, 1.2, 4.6, 1.3)], seen="the front and the left corner", over=.5)
    beet, zincw, ink = "#8a3a34", "#c5cad0", "#5a5c60"
    L = ((0, 6.3), (0, 0))
    b = [body([(0, 5.6), (3.2, 5.6), (3.2, 5.75), (1.6, 6.85), (0, 5.75)], 0, 4.0, beet), pitch(-.45, 5.45, 1.6, 6.95, -.4, 4.4, zincw), pitch(1.6, 6.95, 3.65, 5.45, -.4, 4.4, zincw), slab(-.03, .1, -.1, 0, 0, 5.6, "#2c3044")] + [slab(-.0, 3.2, -.015, .0, .5 + .2 * k, .52 + .2 * k, "#6d2c28") for k in range(26)] + [slab(3.2, 8.8, 1.585, 1.6, .5 + .2 * k, .52 + .2 * k, "#6d2c28") for k in range(26)]
    b += windows([(7.3, 1.1, 3.9, 5.1, 2), (7.3, 1.1, 1.4, 2.5, 2), (4.8, 1.1, 3.9, 5.1, 2)], WHITE, 1.6) + windows([(1.6, 1.0, 3.8, 5.0, 2), (1.6, 1.0, 1.4, 2.6, 2)], WHITE) + window_on(L, 3.2, 1.0, 3.8, 5.0, WHITE) + tree(4.2, -2.4, 5.0, 1.0, 5.6, ("#cfcaa4", "#a5b080", "#dcd8bc"), "#8a7a64") + tree(12.0, -1.8, 5.8, 1.0, 5.0, ("#5f8a34", "#6d9a3e", "#547a30")) + tree(16.4, -2.2, 5.6, 1.0, 5.2, ("#5f8a34", "#6d9a3e", "#547a30"))
    b += [slab(-3.4 + 2.0 * i, -2.6 + 2.0 * i, -6.4 + 1.4 * (i % 2), -5.6 + 1.4 * (i % 2), 0, 2.6, "#5f8a30", shape="bush", top="#7a9a3c") for i in range(2)]
    for t0, t1 in ((-6.2, -3.2), (-2.6, .2), (1.4, 5.2)):
        b += [slab(t0, t1, -7.33, -7.28, .15 + .2 * k, .31 + .2 * k, "#5a443c") for k in range(8)] + [slab(t0 - .06, t0, -7.36, -7.25, 0, 1.75, "#33363c"), slab(t1, t1 + .06, -7.36, -7.25, 0, 1.75, "#33363c")]
    b += [slab(t0, t1, -7.5, -7.1, .42 * j, .42 * j + .4, "#44464a") for t0, t1 in ((-3.1, -2.7), (.3, 1.3), (5.3, 7.4)) for j in range(4)] + lane((7.6, -7.3), (19.6, -7.3), "pales", "#7a4434", None, ("#a59f94", .3), 1.5, 3.0)
    sl("439610492", "Buraczkowy drewniany dom pod białą blachą, ul. Słoneczna", "a timber house of level boards painted beetroot red under pale zinc sheet: a gabled wing stands towards the street beside a longer part with the ridge along it, white windows; a variegated maple and cherry trees before it, and a new fence of brown slats between piers of graphite blocks.", [22.9646902, 53.8508343], 8.8, 12.5,
       colors(beet, zincw, WHITE, "#6d5a50", chimney="#8a4438"), 5.6, [par(0, 8.8, 1.55, 6.3, 5.6, 7.35, zincw, beet, (.35, .35))], b, party=False, low=[(3.22, 10, -1, 1.6, .05), (-1, 2.88, 6.35, 13, .05), (2.88, 10, 6.35, 13, 5.4)], chimneys=[], outer=[(8.0, 1.0, 3.4, 1.2), (3.6, 1.0, 1.4, 1.2)], rear=[(4.0, 1.0, 3.2, 1.2)], seen="the front past the trees and the left side", over=.4)


def legionow(street):
    """The row of villas above the Netta, photographed in October 2023 and September 2024."""
    l3, l4 = street("ulica Legionów", "2023-10"), street("ulica Legionów", "2024-09")
    # 1
    sand1, cocoa, ivory, tile = "#b7a388", "#5f3f34", "#e2d8c0", "#5a4640"

    def outline(d, a, z, y0, y1, color=ivory, wide=.07):
        """A thin painted frame on the wall."""
        return [slab(a, z, d - .025, d, y, y + wide, color) for y in (y0, y1 - wide)] + [slab(t, t + wide, d - .025, d, y0 + wide, y1 - wide, color) for t in (a, z - wide)]
    b = windows([(1.95, 1.7, 4.55, 6.2, 3), (6.35, 2.0, 4.8, 6.3, 2), (2.1, 2.0, 2.15, 3.7, 2), (6.3, 1.9, 2.4, 3.6, 2)], "#3f2a24") + [slab(-.02, .35, -.03, 0, 1.3, 7.5, cocoa), slab(9.95, 10.42, -.03, 0, 1.3, 7.5, cocoa), slab(.35, 9.95, -.03, 0, 6.9, 7.5, cocoa), slab(4.25, 4.75, -.03, 0, 1.3, 6.9, cocoa)] + outline(-.0, 5.0, 9.6, 4.35, 6.7) + outline(-.0, .6, 4.1, 1.55, 4.0) + outline(-.0, 5.0, 9.6, 1.9, 4.0) + outline(-.0, .6, 4.1, 4.3, 6.7)
    b += [slab(-.15, 4.4, -1.15, 0, 3.95, 4.15, cocoa)] + fins(-.1, 4.35, -1.08, 4.15, 1.0, "iron", "#26262a", ends=1.0) + [slab(-.1, 4.35, -1.11, -1.07, y, y + .05, "#26262a") for y in (4.6, 4.9)] + [slab(4.4, 5.9, -.9, 0, 3.85, 4.0, "#3a2c28"), *dish(-.5, -.3, 5.4, .36, color="#3a3a3c")] + rubble(((0, 0), (10.4, 0)), 0, 10.4, 0, 1.3, "#8a6a58", ("#a58470", "#9a7864", "#b59482"), size=.45, out=.04)
    b += [dict(shape="column", rect_m=[t - .85, t + .85, d - .85, d + .85], from_m=0, to_m=y, color=c, top=c) for t, d, y, c in ((.9, -2.4, 2.9, "#4a5f2c"), (5.6, -2.8, 2.9, "#4a5f2c"), (10.6, -3.4, 3.2, "#6d7a38"))] + spruce(-5.2, .8, 5.6, 9.4, "#6d8480") + thujas(-2.4, -2.3, -3.6, 9.0, 1, ("#3f5a34",), 2.2) + [*clump(-2.4, -3.4, 3.2, 5.4, "#45603a", "#55703f")] + [slab(7.4 + 1.1 * k, 8.7 + 1.1 * k, -2.6 + .3 * k, -1.5 + .3 * k, 0, 1.4, "#4a6a2c", shape="bush", top="#5a7a34") for k in range(2)]
    b += [q for t, d, w_, y, c in ((-2.6, -6.0, 1.9, 1.3, "#6d8a30"), (4.0, -7.0, 1.9, 1.5, "#5f7f30"), (10.0, -7.2, 1.7, 1.5, "#5a7a34"), (13.0, -7.0, 1.6, 1.2, "#6d8a30"), (.4, -5.4, 1.8, 1.0, "#6d9a40")) for q in clump(t, d, w_, y, c, "#8aa040")] + [slab(t, t + .8, -7.8, -7.0, 0, .85, "#3f5a2c", shape="bush", top="#4a6a30") for t in (-.4, 2.2, 5.6, 8.4, 11.8)] + spruce(14.6, 2.0, 3.6, 6.4, "#6d8a8a") + [slab(14.0 + 1.2 * k, 15.4 + 1.2 * k, -2.0 - .5 * k, -.8 - .5 * k, 0, 1.9, "#4a6a2c", shape="bush", top="#5a7a38") for k in range(6)]
    for k in range(7):                                                       # fields of wrought iron with a hanging top line between posts with balls
        t0, dd = -8.6 + 3.4 * k, -10.2
        b += [slab(t0 + .17 * j, t0 + .17 * j + .025, dd, dd + .025, .45, 1.55 - .28 * (1 - ((j - 10) / 10) ** 2) + (.12 if j % 2 else 0), "#24262a") for j in range(1, 20)] + [slab(t0 + .1, t0 + 3.35, dd + .025, dd + .06, y, y + .05, "#24262a") for y in (.5, 1.15)] + [slab(t0 - .1, t0 + .1, dd - .08, dd + .1, .4, 1.6, "#24262a"), slab(t0, t0 + 3.4, dd - .2, dd + .2, -.1, .4, "#9a5040", pattern="brick")]
    l4("246273161", "Brązowy dom w kremowych ramkach nad rzeką, ul. Legionów 1", "a two-storey villa of the nineteen-seventies: sand-brown walls divided by dark brown bands and thin cream frames, a foot of flat rosy stones, dark windows, a balcony of patterned black iron, a low hipped roof of brown tiles; clipped cylinders of yew and a weeping cypress in the garden, wrought iron on a red brick wall. The signboard is left out.",
       [22.9934414, 53.8400756], 10.4, 9.8, colors(sand1, tile, "#3f2a24", "#8a6a58", chimney="#b58a58", side="#d9d2c4"), 7.5, [hipped((0, 10.4, 0, 9.8), 7.5, 9.7, tile, sand1)], b, party=False, chimneys=[(6.6, 5.6, 10.3)], outer=[(4.0, 1.0, 4.8, 1.3, "#3f2a24"), (4.0, 1.0, 2.3, 1.2, "#3f2a24")], rear=[(3.0, 1.6, 4.8, 1.4, "#3f2a24"), (7.4, 1.6, 4.8, 1.4, "#3f2a24"), (3.0, 1.6, 2.2, 1.4, "#3f2a24")],
       seen="the front and the blank white left side", over=.75)
    # 2
    white2, coal = "#dfe1e2", "#2c3036"
    b = windows([(7.3, 1.25, 5.0, 6.45, 2), (7.3, 1.35, 2.4, 3.75, 2), (2.8, 2.2, 2.3, 3.8, 3), (6.9, .75, 7.0, 7.45, 1)], WHITE) + windows([(2.7, 1.9, 4.5, 6.3, 3)], WHITE) + [slab(-.1, 5.2, -1.5, 0, 4.05, 4.25, coal), slab(-.1, 5.2, -.04, 0, 2.05, 2.12, "#c5c8ca"), slab(5.0, 7.4, -1.0, 0, 3.95, 4.08, coal)]
    F2 = ((0, -1.45), (30, -1.45))
    b += [slab(t, t + .16, -1.5, -1.34, 4.25, 7.35, coal) for t in (-.05, 2.5, 5.0)] + [slab(-.05, 5.15, -1.5, -1.36, 7.2, 7.38, coal), slab(-.05, 5.15, -1.47, -1.4, 5.05, 5.2, coal), slab(-.05, 5.15, -1.47, -1.4, 4.4, 4.5, coal)] + [face(F2, [(a, 4.5), (a + .13, 4.5), (z + .13, 5.05), (z, 5.05)], coal, out=.03) for a, z in ((.2, 2.2), (2.2, .2), (2.8, 4.7), (4.7, 2.8))]
    b += [face(F2, [(a, 6.55), (a + .14, 6.45), (a + s * .75 + .14, 7.2), (a + s * .75, 7.2)] if s > 0 else [(a - .14, 6.45), (a, 6.55), (a - .75, 7.2), (a - .89, 7.2)], coal, out=.03) for a, s in ((.1, 1), (2.5, -1), (2.68, 1), (5.0, -1))] + [slab(t, t + .1, -1.4, 0, y, y + .14, coal) for t in (-.05, 5.05) for y in (5.05, 7.2)]
    b += [pitch(-.75, 7.2, 2.55, 9.0, -2.1, 5.0, coal, .16), pitch(2.55, 9.0, 5.85, 7.2, -2.1, 5.0, coal, .16), body([(.15, 7.4), (4.95, 7.4), (2.55, 8.75)], -.5, 4.8, "#d5d8da"), pitch(-.75, 7.06, 2.55, 8.86, -2.16, -2.1, coal, .3), pitch(2.55, 8.86, 5.85, 7.06, -2.16, -2.1, coal, .3), slab(1.6, 3.5, -2.08, -2.0, 7.95, 8.12, coal), slab(.05, .2, -.1, 0, 0, 4.0, coal), slab(4.9, 5.05, -.1, 0, 0, 4.0, coal), *dish(-.6, -.6, 6.7, .55, color="#4a4c50")]
    b += [slab(4.2, 9.0, -1.6, -1.5, .1, 1.0, "#5a4a40"), slab(4.2, 9.0, -1.6, 0, -.1, .1, "#a5a098")] + [q for k in range(6) for q in clump(-.6 + 1.7 * k, -3.0, 1.3, 1.5 + .2 * (k % 2), "#7a7a3c", "#8a8f48")]
    b += [slab(-5.6 + 1.0 * k, -4.4 + 1.0 * k, -12.4, -11.2, 0, 1.75, ("#4a6f28", "#54782e")[k % 2], shape="bush", top="#6d8f38") for k in range(17)] + [slab(-5.0, 11.4, -12.3, -11.3, .1, 1.6, "#4a6f28")] + lane((-5.6, -12.6), (11.6, -12.6), "iron", "#23262b", None, None, 1.3, 4.3) + [slab(11.7 + .15 * k, 11.8 + .15 * k, -12.62, -12.58, .1, 1.7, "#23262b") for k in range(26)]
    l3("246273163", "Biały dom z czarnym ryglowym balkonem nad rzeką, ul. Legionów 2", "a white two-storey cube under a low graphite hip, before it a balcony framed like a half-timbered porch: crossed and braced beams stained black under a gable of its own; white windows, a satellite dish; a dense clipped hedge behind black iron pales and a dark gate. The big number painted on the side wall is left out.",
       [22.9936881, 53.8399431], 10.5, 11.7, colors(white2, "#3f4348", WHITE, "#c5c8ca", chimney="#a5824c"), 7.8, [hipped((0, 10.5, 0, 11.7), 7.8, 9.7, "#3f4348", white2)], b, party=False, chimneys=[(6.8, 4.4, 10.3)], outer=[(3.0, 1.2, 5.0, 1.3), (7.0, 1.2, 5.0, 1.3)], rear=[(3.0, 1.6, 5.0, 1.4), (7.4, 1.6, 5.0, 1.4), (3.0, 1.6, 2.3, 1.4)],
       facades=dict(left=holes((8.6, 1.3, 5.0, 1.4), (8.6, 1.4, 2.4, 1.3), (4.6, .6, 4.5, 1.3), (4.6, .6, 2.4, 1.3), (2.6, .6, 2.4, 1.3))), seen="the front and the left side", over=.75)
    # 3
    ash3, quoin, choc3, tile3 = "#bdb3a0", "#6d6058", "#3a2a26", "#6d4a40"
    teeth = lambda line, s, y0, y1, n, w0=.5, w1=.75: [on(line, s, s + (w1 if k % 2 else w0), y0 + (y1 - y0) * k / n, y0 + (y1 - y0) * (k + 1) / n, quoin, out=.025, pattern="brick") for k in range(n)]  # noqa: E731
    teeth_r = lambda line, s, y0, y1, n, w0=.5, w1=.75: [on(line, s - (w1 if k % 2 else w0), s, y0 + (y1 - y0) * k / n, y0 + (y1 - y0) * (k + 1) / n, quoin, out=.025, pattern="brick") for k in range(n)]  # noqa: E731
    P0, P1 = ((0, 0), (30, 0)), ((4.6, -1.0), (34.6, -1.0))
    b = windows([(2.6, 2.3, 2.3, 3.7, 3), (2.6, 2.1, 5.0, 6.35, 3)], choc3) + windows([(6.6, 2.4, 2.3, 3.8, 3), (6.9, 1.4, .25, 1.0, 2)], choc3, -1.0) + windows([(6.9, 1.6, 4.45, 6.4, 2)], choc3) + [slab(4.6, 9.3, -1.0, 0, 0, 4.15, ash3), slab(4.3, 9.7, -1.4, 0, 4.15, 4.35, "#6d4c40")] + teeth(P0, 0, 1.3, 7.5, 16) + teeth_r(P1, 4.7, 1.3, 4.1, 7) + teeth(P1, 0, 1.3, 4.1, 7) + teeth_r(P0, 10.08, 4.4, 7.5, 8)
    b += fins(4.4, 9.6, -1.32, 4.35, .95, "iron", "#4a4a50", ends=1.2) + [slab(9.3, 12.7, .9, 6.0, 0, 3.75, ash3), slab(9.2, 12.95, .6, 6.2, 3.75, 3.95, "#6d4c40")] + rail(9.4, 12.85, .7, 3.95, .95, "#4a4a50", .16) + [slab(12.8, 12.84, .75 + .2 * k, .78 + .2 * k, 3.95, 4.9, "#4a4a50") for k in range(26)] + [slab(12.78, 12.86, .7, 6.1, 4.86, 4.92, "#4a4a50")] + windows([(11.0, 1.7, 2.2, 3.6, 2)], choc3, .9) + gate(11.0, 2.3, 1.2, "#3a2f2c", d=.9) + teeth_r(((9.3, .9), (40, .9)), 3.4, 1.3, 3.7, 6)
    b += [slab(-.02, 4.62, -.05, 0, 0, 1.3, quoin, pattern="brick"), slab(4.58, 6.1, -1.05, -1.0, 0, 1.25, quoin, pattern="brick"), slab(7.7, 9.32, -1.05, -1.0, 0, 1.25, quoin, pattern="brick")]
    b += [dict(rect_m=[13.6, 14.6, -8.0 + 1.3 * k, -7.0 + 1.3 * k], from_m=0, to_m=2.4, shape="cone", color=("#4a7034", "#557a3a")[k % 2]) for k in range(9)] + tree(-6.4, -6.4, 11.0, 2.2, 12.6, ("#6d7a34", "#8a6a34", "#5f7030"), "#4a3f38") + [slab(-6.9, -5.9, -6.9, -5.9, 0, 4.4, "#4a3f38")] + clump(3.8, -1.2, 1.4, .8, "#6d8a40") + clump(9.0, -2.2, 1.6, .9, "#7a7a8a", "#8a9a60")
    b += lane((-2.4, -12.8), (13.6, -12.8), "iron", "#24262a", "#a8482f", ("#a8482f", .45), 1.45, 3.2, "#b05a48", wide=.5)
    l3("246273165", "Szarobeżowy dom z ceglanymi narożnikami nad rzeką, ul. Legionów 3", "a two-storey villa: grey-beige render with toothed corners and a foot of dark brown-grey brick, chocolate windows, a projecting ground-floor bay that carries a balcony with patterned iron, and at the right a garage wing with a terrace on it; a horse chestnut on the lawn, red brick piers with level-topped iron.",
       [22.9938802, 53.8398301], 10.1, 11.9, colors(ash3, tile3, choc3, quoin, chimney="#8a4a3c", side="#d5cebf"), 7.5, [hipped((0, 10.1, 0, 9.3), 7.5, 9.9, tile3, ash3)], b, party=False, low=[(-1, 7.02, 9.32, 13, 6.4)], chimneys=[(3.0, 4.6, 10.4)], outer=[(5.0, 1.1, 5.0, 1.3, choc3)], rear=[(3.0, 1.6, 4.6, 1.4, choc3), (8.6, 1.4, 4.8, 1.4, choc3)],
       facades=dict(left=holes((7.4, .9, 5.0, 1.3), (3.4, .9, 2.0, 1.2), (6.0, .6, 5.2, .9), (3.4, .9, .5, .6), (7.4, .9, .5, .6))), seen="the front and the left side", over=.6)
    # 4
    pure4, slate4, iron4 = "#e6e8ea", "#4a4e55", "#26292e"
    b = windows([(4.35, .85, 4.35, 6.4, 1), (7.3, 1.9, 4.95, 6.4, 2), (4.8, 2.1, 1.6, 3.85, 3), (7.6, 1.5, 2.2, 3.7, 2)], iron4) + [slab(4.85, 5.75, -.1, -.07, 1.6, 3.85, "#d5ccaa"), slab(3.85, 4.4, -.1, -.07, 1.6, 3.85, "#d5ccaa"), slab(0, 10.42, -.04, 0, 4.05, 4.22, iron4)] + rubble(((0, 0), (10.4, 0)), .15, 2.7, 1.2, 3.75, "#3a3e45", (slate4, "#545962", "#41454d"), size=.2, out=.03) + rubble(((0, 0), (10.4, 0)), 3.2, 10.4, 0, 1.15, "#3a3e45", (slate4, "#545962", "#41454d"), size=.2, out=.03)
    b += [slab(1.3, 6.2, -1.2, 0, 3.98, 4.16, iron4)] + fins(1.35, 6.15, -1.14, 4.16, 1.05, "iron", iron4, ends=1.05) + [slab(2.75, 3.55, -.05, 0, 1.4, 3.7, iron4), slab(.6, 3.7, -1.5, 0, 0, 1.25, "#6d6a66")] + [slab(.6 - .3 * (k + 1), .6 - .3 * k, -1.5, -.2, -.2, 1.25 * (6 - k) / 7, "#6d6a66") for k in range(6)] + rail(.6, 3.65, -1.45, 1.25, .95, iron4, .16) + [slab(2.5, 2.62, -1.15, -1.03, 1.25, 3.98, iron4)]
    b += [slab(6.4 + .8 * k, 7.1 + .8 * k, -.6, -.1, 1.0, 1.35, "#4a6a38", shape="bush", top="#5f8044") for k in range(4)] + [slab(-6.0, 6.8, -11.0, -.2, -.05, .03, "#a59a8c")] + thujas(-5.6, -4.4, -5.6, 3.6, 2, ("#4a7034", "#5a7a34"), 1.1) + spruce(-4.6, 1.0, 2.4, 6.0, "#7a7a40") + [slab(3.4, 4.0, -1.7, -1.2, 0, .8, "#26282c"), slab(5.0, 5.6, -1.7, -1.2, 0, .8, "#26282c")]
    b += rubble(((-6.8, -11.6), (-5.4, -11.6)), 0, 1.4, 0, 1.5, "#7a7a78", ("#8a8a88", "#94938f", "#6d6e70"), size=.5, out=.2) + [slab(t0 + .3 * j, t0 + .3 * j + .2, -11.62, -11.58, .25, 1.35, "#7d8186") for t0 in (3.6, 7.6) for j in range(10)] + [slab(t0, t0 + 3.0, -11.6, -11.56, y, y + .06, "#7d8186") for t0 in (3.6, 7.6) for y in (.3, 1.3)] + [q for t in (2.9, 6.9, 11.0) for q in rubble(((t, -11.6), (t + .7, -11.6)), 0, .65, 0, 1.6, "#7a7a78", ("#8a8a88", "#94938f", "#6d6e70"), size=.42, out=.25)] + rubble(((7.6, -11.6), (11.0, -11.6)), 0, 3.3, 0, .28, "#7a7a78", ("#8a8a88", "#94938f", "#6d6e70"), size=.4, out=.18)
    l3("246273182", "Biały dom z łupkowymi okładzinami nad rzeką, ul. Legionów 4", "an old two-storey cube made over: white render under a graphite standing-seam hip, black frames, a black band between the floors, panels of dark split slate round the entrance and the foot, a long black balcony, stairs with black iron; a paved drive and slate-grey piers with grey panels.", [22.9940822, 53.8397296], 10.4, 12.6,
       colors(pure4, "#5a5f66", iron4, slate4, chimney="#33363c"), 7.45, [hipped((0, 10.4, 0, 9.3), 7.45, 9.8, "#5a5f66", pure4)], b, party=False, low=[(-1, 6.12, 9.32, 13.4, 6.8)], chimneys=[(1.6, 4.0, 10.2)], outer=[(4.0, 1.1, 4.8, 1.4, iron4)], rear=[(3.0, 1.6, 4.4, 1.4, iron4), (8.4, 1.4, 4.4, 1.4, iron4)],
       facades=dict(left=holes((8.0, .6, 4.6, 1.6, iron4), (7.6, .7, 2.0, 1.5, iron4))), seen="the front and a slant of the left side", over=.8)
    # 5
    honeyb, dark5, brown5, foot5 = "#c08a4c", "#33342f", "#3a2f2c", "#4f3630"
    b = [body([(1.4, 7.6), (10.6, 7.6), (10.6, 8.1), (6.2, 11.9), (1.4, 8.1)], .9, 12.4, honeyb, pattern="brick"), pitch(.4, 7.75, 6.2, 12.0, .1, 13.0, dark5), pitch(6.2, 12.0, 11.6, 7.75, .1, 13.0, dark5), pitch(.4, 7.62, 6.2, 11.87, .04, .1, brown5, .28), pitch(6.2, 11.87, 11.6, 7.62, .04, .1, brown5, .28), sheet(-.3, 11.4, -1.5, .9, 7.6, 8.7, dark5, over=0, thick=.16), slab(-.2, 11.3, -1.45, 0, 7.45, 7.58, "#a57a48", pattern="timber")]
    b += windows([(6.6, 1.7, 8.95, 9.7, 3)], brown5, .9) + windows([(6.7, .85, 5.15, 7.2, 1), (8.2, 1.3, 5.9, 7.2, 2), (8.2, 1.8, 3.2, 4.6, 3), (3.0, 1.8, 5.6, 7.2, 2), (3.4, 1.6, 3.2, 4.6, 2)], brown5) + [slab(9.6, 10.3, -.05, 0, 6.6, 7.3, "#4a5360"), slab(0, 10.82, -.03, 0, 0, 2.1, foot5, pattern="brick")]
    b += [slab(1.0, 10.7, -1.3, 0, 4.9, 5.08, "#d5ccb8")] + fins(1.05, 10.65, -1.24, 5.08, .95, "iron", "#5a3a34", ends=1.1) + [slab(.8, 2.6, -2.4, 0, 0, 2.1, foot5, pattern="brick"), slab(1.4, 2.4, -.06, 0, 2.15, 4.3, "#5a3426")] + [slab(2.6 + .3 * k, 2.9 + .3 * k, -2.3, -1.0, -.2, 2.1 * (8 - k) / 9, "#8a7a6c") for k in range(8)] + [pitch(2.6, 3.0, 5.0, 1.0, -2.34, -2.29, "#5a3a34", .05)] + rail(.9, 2.6, -2.35, 2.1, .95, "#5a3a34", .16)
    E5 = side(10.8, 13.4)
    b += [slab(10.8, 11.9, 3.2, 6.4, 3.0, 7.0, honeyb, pattern="brick"), sheet(10.6, 12.3, 2.9, 6.7, 7.9, 7.0, dark5, axis="t", over=.05)] + window_on(((11.9, 3.2), (11.9, 6.4)), 1.6, 1.2, 4.6, 6.4, brown5) + window_on(((10.8, 3.2), (11.9, 3.2)), .55, .6, 4.6, 6.4, brown5, across=1) + window_on(E5, 1.6, .8, .5, 1.4, brown5, across=1) + window_on(E5, 5.0, 1.0, .5, 1.4, brown5) + [on(E5, 0, 13.4, 0, 2.1, foot5, out=.03, pattern="brick")]
    b += spruce(3.4, -6.4, 5.4, 11.5, "#4a6444") + tree(-1.4, -7.4, 6.4, 1.0, 7.0, ("#4a6a34", "#5a7a3a", "#6d8840")) + tree(8.0, -9.0, 5.0, .8, 5.4, ("#5a7a38", "#6d8a44", "#4a6a30")) + thujas(-3.0, -1.6, -9.4, 5.0, 2, ("#5a7a2c", "#6d8a34"), 1.7) + clump(4.0, -10.6, 3.0, 2.6, "#6d9034", "#84a444") + thujas(13.2, 13.4, -6.0, 4.2, 1, ("#6d6a34",), 1.6)
    b += lane((-5.0, -10.6), (9.6, -11.6), "iron", "#4a3230", "#c08a4c", ("#8a8880", .35), 1.55, 3.0, "#5a4a44", wide=.5) + lane((9.6, -11.6), (14.8, -11.9), "iron", "#4a3230", "#c08a4c", None, 1.6, 5.2, "#5a4a44", wide=.6)
    l3("246273164", "Dom z miodowego klinkieru pod grafitowym dachem nad rzeką, ul. Legionów 5", "a tall villa faced all over with honey-yellow clinker on a dark brown foot: a big gable set back over a skirt of graphite tiles, a long balcony of brown iron, dark windows, a bay hung on the right wall, a huge chimney of the same brick; it stands behind a spruce and plum trees, with a wrought iron gate between brick piers.",
       [22.9943355, 53.8396487], 10.8, 13.4, colors(honeyb, dark5, brown5, foot5, chimney="#b07a40"), 7.65, [flat([.2, 10.6, 1.0, 13.2], dark5, 7.66)], b, party=False, walls="brick", chimneys=[(9.4, 5.6, 12.0), (10.0, 5.6, 12.0)], outer=(), rear=[(3.0, 1.8, 5.2, 1.4, brown5), (7.8, 1.8, 5.2, 1.4, brown5), (3.0, 1.8, 2.6, 1.4, brown5)], seen="the right half of the front and the right side", over=.05)
    # 6
    cream6, orange6, plum6 = "#d9d3bd", "#a8543a", "#5a4038"
    b, low = tent(10.6, 12.9, (5.9, 9.55), (4.9, 4.9), cream6, orange6, "#8a5a48", over=(.8, .9), out=1.0, verge=plum6)
    b += windows([(4.1, 1.8, 2.6, 3.7, 2), (4.4, 1.6, 4.4, 6.1, 2), (5.9, .8, 7.0, 7.9, 1)], WHITE) + [slab(2.6, 6.0, -1.1, 0, 4.0, 4.2, "#d9d6cc")] + fins(2.65, 5.95, -1.04, 4.2, .95, "iron", "#3a3a3c", ends=.95) + [slab(8.4, 9.3, -.05, 0, 1.0, 3.2, "#4a3a34"), slab(2.0, 4.6, -.08, 0, .0, 1.9, "#6d5a4c")] + foliage([[9.0, 10.8, .3, 3.6], [8.8, 10.2, 3.0, 4.2]], d=-.2, size=.6, colors=("#6d4a2c", "#5a6a2c", "#7a5a30"))
    b += tree(-1.6, -3.8, 9.4, 2.4, 9.6, ("#7a7a34", "#8a5a30", "#6d6a30"), "#4a3f38") + foliage([[-3.2, -1.4, .6, 5.4]], d=-6.2, size=.62, colors=("#a83a40", "#b84a50", "#8a3034")) + clump(1.2, -2.6, 3.8, 2.8, "#8a9a34", "#a5b044") + tree(6.4, -3.0, 3.6, 1.0, 6.2, ("#7a8a44", "#8a944c", "#a85a3c")) + spruce(12.6, -2.6, 4.0, 7.6, "#6d8484") + thujas(14.4, 14.6, -4.6, 6.8, 1, ("#4a6034",), 2.4)
    b += lane((-1.2, -7.2), (10.4, -8.2), "iron", "#26262a", "#a5503c", None, 1.65, 3.9, "#b05a48", wide=.5) + lane((11.0, -8.2), (13.2, -8.4), "iron", "#26262a", "#a5503c", None, 1.65, 2.2, "#b05a48", wide=.55) + [slab(12.6, 14.6, -7.6, -5.8, 0, 2.2, "#a5503c", pattern="brick"), sheet(12.4, 14.8, -8.0, -5.6, 2.3, 3.1, orange6, over=.05)]
    l3("246273170", "Kremowy dom pod pomarańczową dachówką za kasztanowcem, ul. Legionów 6", "a cream house with one steep gable to the river under orange tiles, a balcony of black iron in it, the ground floor half hidden by shrubs; a horse chestnut hung with crimson creeper, a silver spruce and a rowan before it, black gates between red brick piers and a little tiled shelter over the wicket.", [22.9945049, 53.8395710], 10.6, 12.9,
       colors(cream6, orange6, WHITE, "#a59a86", chimney="#a5503c"), low, [flat([.3, 10.3, .3, 12.6], orange6, low + .1)], b, party=False, chimneys=[(4.4, 7.0, 10.2)], outer=[(4.0, 1.2, 2.2, 1.3), (8.0, 1.2, 2.2, 1.3)], rear=[(3.4, 1.6, 2.2, 1.4), (7.4, 1.6, 2.2, 1.4), (5.6, 1.6, 5.0, 1.5)], seen="the middle of the front between the trees", over=.05)
    # 7
    frost7, band7, bark7 = "#d5dade", "#4a2f2c", "#5a4038"
    b = [slab(0, 9.5, 0, 1.2, 3.75, 4.75, frost7), slab(0, 9.5, -.03, 0, 3.6, 3.78, band7), slab(3.45, 3.62, -.04, 0, .5, 4.75, band7), slab(-.02, .14, -.04, 0, .5, 6.25, band7), slab(9.36, 9.52, -.04, 0, .5, 6.25, band7), slab(3.6, 9.5, 0, 1.2, 0, 3.75, frost7), slab(0, 9.5, .02, .12, 4.75, 4.85, "#c5cacd"), slab(0, 9.5, .02, .14, 6.12, 6.25, band7)]
    b += [slab(t0, t1, .06, .1, 4.85, 6.12, "#7a8d98") for t0, t1 in ((.15, 3.4), (3.6, 6.5), (6.65, 9.35))] + [slab(t - .04, t + .04, .03, .13, 4.85, 6.12, c) for t, c in ((.9, WHITE), (1.7, WHITE), (2.5, WHITE), (3.5, "#7a5a40"), (4.3, WHITE), (5.0, WHITE), (5.75, WHITE), (6.58, "#7a5a40"), (7.3, WHITE), (8.0, WHITE), (8.7, "#6d6a66"))] + windows([(6.0, 1.7, 2.2, 3.45, 2)], WHITE) + windows([(2.0, 2.1, 2.3, 3.4, 2)], WHITE, 1.2)
    b += [slab(0, 3.5, 0, 1.2, .95, 1.15, "#c5cacd")] + [slab(.1 + .14 * k, .2 + .14 * k, .02, .06, 1.15, 2.05, "#a5abb0") for k in range(24)] + [slab(.05, 3.45, .0, .08, 2.02, 2.1, "#a5abb0")] + [sheet(3.2, 4.3, 1.6, 2.8, 7.4, 8.1, "#5d6d7a", over=0, thick=.1), sheet(6.0, 7.0, 1.6, 2.8, 7.4, 8.1, "#5d6d7a", over=0, thick=.1)]
    b += tree(-1.6, -2.6, 5.0, 1.0, 6.4, ("#7a8a44", "#8a944c", "#6d7a3c")) + tree(11.6, -2.2, 4.2, 1.0, 4.8, ("#7a9444", "#8aa44c", "#6d863c")) + spruce(12.6, 4.0, 3.4, 6.0, "#3f5a44") + clump(4.4, -2.6, 1.6, 2.2, "#8a8a44", "#a87a50") + [slab(-9.6 + 1.1 * k, -8.2 + 1.1 * k, -5.6 + .2 * k, -4.4 + .2 * k, 0, 2.1, ("#4a6a2c", "#557832")[k % 2], shape="bush", top="#6d8a3a") for k in range(7)]
    b += [dict(shape="loft", axis="t", rect_m=[9.8 + .05 * (j % 2), 13.6 - .1 * (j % 3), -4.4 + .28 * i + .14 * j, -4.14 + .28 * i + .14 * j], from_m=.24 * j, to_m=.24 * j + .25, ends_m=[[-4.4 + .28 * i + .14 * j, -4.14 + .28 * i + .14 * j, .24 * j, .24 * j + .25]] * 2, color=("#a5784c", "#94683f", "#b58a5c")[(i + 2 * j) % 3]) for j in range(5) for i in range(6 - j)]
    N0, N1 = (-3.6, -5.9), (15.2, -7.4)
    b += lane(N0, N1, "iron", "#b9c0c8", None, ("#5a4440", .4), 1.6, 3.2) + [slab(N0[0] + (N1[0] - N0[0]) * k / 6 - .1, N0[0] + (N1[0] - N0[0]) * k / 6 + .1, N0[1] + (N1[1] - N0[1]) * k / 6 - .12, N0[1] + (N1[1] - N0[1]) * k / 6 + .08, 0, 1.75, "#2f5068") for k in range(7)]
    l3("246273172", "Biały dom z przeszklonym piętrem nad rzeką, ul. Legionów 7", "a two-storey house whose whole upper front is a glazed veranda towards the river, over white walls marked out with dark brown strips; a loggia with a pale balustrade at the left, a low hipped roof of brown tiles; logs stacked for winter, and a fence of silver bars between petrol-blue posts.", [22.9946702, 53.8394337], 9.5, 12.5,
       colors(frost7, bark7, WHITE, "#5a4a46", chimney="#5a332e"), 6.25, [hipped((0, 9.5, 0, 12.5), 6.35, 9.4, bark7, frost7)], b, party=False, low=[(3.52, 10, -1, 1.2, .06), (-1, 3.52, -1, 1.2, .05)], chimneys=[(5.2, 6.2, 10.4)], outer=[(4.4, 1.1, 2.2, 1.3), (8.4, 1.1, 4.7, 1.2)], rear=[(3.0, 1.6, 2.2, 1.4), (6.6, 1.6, 2.2, 1.4)],
       facades=dict(left=holes((3.0, 1.4, 4.8, 1.2), (7.0, 1.2, 2.2, 1.3))), seen="the front and slants of both sides", over=.6)
    # 10
    chalk10, tile10 = "#e6e6e0", "#6d5048"
    b = windows([(6.0, 1.35, 5.2, 6.6, 2), (10.2, 1.45, 5.2, 6.6, 2), (6.0, 1.2, 2.9, 4.2, 2), (11.0, 1.6, 1.9, 4.0, 2)], WHITE) + windows([(5.9, .6, 7.2, 7.75, 1), (10.3, .55, 7.2, 7.75, 1)], "#6d6a64") + [slab(0, 3.4, 0, .1, 4.4, 5.3, "#8a5a44", pattern="timber"), slab(-.2, 3.4, -.3, 6.9, 6.95, 7.1, tile10)] + posts((.05, 3.2), -.03, 7.0, "#6d4a3c", .14, 4.4)
    b += [slab(8.2, 15.0, -2.4, 0, 1.4, 1.6, "#c5bfb2"), slab(12.9, 15.0, 0, 5.2, 1.4, 1.6, "#c5bfb2"), slab(8.3, 14.9, -2.3, -.1, 0, 1.4, "#8a5a48", pattern="brick"), slab(13.0, 14.9, 0, 5.1, 0, 1.4, "#8a5a48", pattern="brick")] + rail(8.3, 14.9, -2.32, 1.6, .9, "#7a8088", .17) + [slab(14.88, 14.93, -2.3 + .2 * k, -2.27 + .2 * k, 1.6, 2.5, "#7a8088") for k in range(37)] + [slab(t, t + .16, d, d + .16, 1.6, 4.3, "#d9d6cc") for t, d in ((8.3, -2.35), (11.6, -2.35), (14.7, -2.35), (14.7, 1.4), (14.7, 4.9))]
    b += foliage([[8.0, 15.2, 4.0, 5.2], [14.2, 15.2, 2.6, 4.6], [8.0, 9.0, 2.0, 4.6]], d=-2.4, size=.62, colors=("#5a7a34", "#6d8a3c", "#7a7a34")) + foliage([[8.4, 14.8, 4.4, 5.1]], d=-1.4, size=.62, colors=("#5a7a34", "#6d8a3c", "#7a7a34")) + [slab(14.4, 15.2, -1.8 + .7 * k, -1.0 + .7 * k, 4.0, 4.9, ("#5a7a34", "#7a8a3c")[k % 2], shape="bush") for k in range(10)]
    b += tree(10.6, -4.6, 3.8, .6, 4.4, ("#6d7a44", "#7a8a50", "#5f6d3c")) + clump(3.4, -4.4, 2.6, 2.6, "#6d8a34", "#7a9a3c") + [q for k in range(4) for q in clump(-2.0 - 1.6 * k, -9.0 - .8 * k, 2.4, 1.2, "#8a9a40", "#6d8a3c")]
    b += [slab(20.6, 21.8, -10.0 + 1.15 * k, -8.7 + 1.15 * k, 0, 2.75, ("#5a7f2c", "#668a34")[k % 2], shape="bush", top="#7a9a3c") for k in range(17)] + [slab(20.8, 21.6, -9.9, 9.8, 0, 2.3, "#55782c")]
    l3("246273176", "Biały dom z tarasem w winorośli, ul. Legionów 10", "a white two-storey cube seen from its garden: a raised terrace on a brick base turns the corner under a roof of vines on pale posts, a covered balcony of brown boards at the far end, tiny attic windows, a flat hip of brown tiles; towards the river it hides behind a hedge of thujas taller than a man.", [22.9950829, 53.8389024], 12.9, 9.8,
       colors(chalk10, tile10, WHITE, "#b5aa9c", chimney="#b58a54", side="#a9acae"), 8.05, [hipped((3.4, 12.9, 0, 9.8), 8.05, 10.0, tile10, chalk10)], b, party=False, low=[(-1, 3.4, -1, 7.0, 4.4)], chimneys=[(11.6, 4.2, 10.4)], outer=[(2.0, 1.4, 5.2, 1.4), (5.6, 1.4, 5.2, 1.4), (4.0, 1.6, 1.9, 2.1)], rear=[(6.0, 1.4, 5.0, 1.4), (10.0, 1.4, 5.0, 1.4)], seen="the garden side and the attic towards the river", over=.55)
    # the white brick building at the bend
    limeb, lead33, rough = "#d0d3d4", "#7a868e", "#d9d0bc"
    K0, K1 = ((0, 15.1), (0, 0)), side(8.1, 15.1)
    b = [body([(0, 4.6), (8.1, 4.6), (8.1, 5.1), (0, 6.5)], 0, 15.1, limeb, pattern="brick"), pitch(-.4, 6.6, 9.0, 5.0, -.35, 15.4, lead33, .16), pitch(-.4, 6.45, 9.0, 4.85, -.42, -.35, "#6d7a84", .34), slab(2.3, 3.3, -.04, 0, 2.05, 3.1, "#2a2c2e")] + [on(K0, 0, 15.1, 0, 6.5, rough, out=.02), slab(4.0, 4.6, 4.4, 5.0, 5.6, 7.0, "#a59a8a", pattern="brick"), slab(4.4, 5.0, 9.6, 10.2, 5.6, 7.0, "#a59a8a", pattern="brick"), slab(8.95, 9.08, -.3, -.18, 0, 5.0, "#8a9298")]
    b += window_on(K1, 3.0, 1.6, 2.2, 3.6, "#6d4a3c") + window_on(K1, 9.0, 1.6, 2.2, 3.6, "#6d4a3c") + [on(K1, 5.4, 6.4, .1, 2.2, "#5a3a30", out=.05), slab(8.1, 10.6, 2.0, 8.0, 2.7, 2.85, "#4a3a34")] + posts((10.4,), 2.1, 2.7, "#5a4438", .14) + posts((10.4,), 7.8, 2.7, "#5a4438", .14) + clump(1.4, -1.4, 2.6, 2.3, "#33452c", "#45582f") + clump(3.0, -1.2, 2.4, 2.0, "#33452c", "#45582f") + clump(6.6, -1.3, 2.6, 2.1, "#3f5a2c", "#4f6a34") + clump(4.0, -1.9, 2.2, 2.7, "#94a05c", "#d5d3a5") + clump(10.4, -1.8, 4.2, 2.2, "#5a7a34", "#6d8a3c") + clump(13.4, -1.6, 4.0, 2.1, "#5a7a34", "#6d8a3c")
    b += [slab(-2.2 + .165 * k, -2.14 + .165 * k, -3.32 + .12 * ((k * 7) % 5 - 2) / 6, -3.27 + .12 * ((k * 7) % 5 - 2) / 6, .05, 1.4 + .05 * ((k * 5) % 3), "#8a857e") for k in range(105)] + [slab(-2.2, 15.2, -3.24, -3.2, y, y + .06, "#6d6862") for y in (.35, 1.1)]
    l4("440236533", "Budynek z białej cegły pod skośnym dachem, ul. Legionów", "a low deep building on the bend of the street under one slanting roof edged in grey-blue sheet: the end wall of whitewashed brick with a single black shutter, the long side in patched pale render, a porch towards the garden; dark yews and a fence of crooked grey poles.", [22.9955149, 53.8386242], 8.1, 15.1, colors(limeb, lead33, "#6d4a3c", "#a5a49e", chimney="#a59a8a"), 4.65,
       [flat([.1, 8.0, .1, 15.0], lead33, 4.7)], b, party=False, walls="brick", outer=(), rear=(), seen="the end wall and the long left side", over=.02)


def wisniowa(street):
    """The terraces by Śliwkowa, one design in many coats: a plain bay, a bay under its own gable that overhangs the porch, and a lower wing
    with the garage. The canonical house has the wing at the right; its neighbour is its mirror image."""
    wi = street("ulica Wiśniowa")

    def row(way, name, what, anchor, w, D, mirror, wall, roof, frame, decor, *, foot=None, edge=None, pier=None, plain_foot=None, loggia=True, dy=0.0, bal=None, wing=None, iron="#2a2627", glass=(8.9, 9.75), top="tri", gwin=None, tall=True, party=True, seen="the front", trim=None, chimney="#8a5a48", pf=.65, **more):
        z, a, apex, eave = 7.1, 3.5, 5.3, 8.65 + dy
        foot, pier, edge, wing, trim = foot or wall, pier or wall, edge, wing or wall, trim or roof
        b = [body([(a, 3.1), (z, 3.1), (z, eave), (apex, 10.35 + dy), (a, eave)], 0, D - .1, wall)] + [slab(t, t + .42, .012, .5, 0, 3.1, pier) for t in (a, z - .42)] + [slab(a - .015, z + .015, -.015, 1.585, 2.95, 3.115, trim if bal else wall)]
        b += [pitch(a - .45, eave - .42, apex, 10.45 + dy, -.45, D + .2, roof), pitch(apex, 10.45 + dy, z + .45, eave - .42, -.45, D + .2, roof), pitch(a - .45, eave - .54, apex, 10.33 + dy, -.5, -.45, trim, .27), pitch(apex, 10.33 + dy, z + .45, eave - .54, -.5, -.45, trim, .27)]
        if edge:
            b += [slab(t, t + .5, -.025, 0, 3.12, eave - .1, edge) for t in (a, z - .5)]
        b += windows([(1.55, 1.65, 6.7, 8.05, 2), (1.55, 1.65, 4.0, 5.4, 2)], frame, pf) + windows([(5.3, 1.6, 6.7, 8.05, 2), (5.3, 1.6, 3.2 if tall else 4.1, 5.35, 2)], frame, -.0) + (gwin or [])
        g0, g1 = glass[0] + dy, glass[1] + dy
        if top == "tri":
            b += [face(((0, 0), (30, 0)), [(4.45, g0), (6.15, g0), (5.3, g1 + .1)], frame, out=.04), face(((0, 0), (30, 0)), [(4.68, g0 + .09), (5.92, g0 + .09), (5.3, g1 - .08)], "#4d5a62", out=.06), slab(5.27, 5.33, -.08, 0, g0 + .09, g1 - .1, frame)]
        elif top == "round":
            b += [arch(4.45, 6.15, g0 - .15, g1 - .1, frame), arch(4.55, 6.05, g0 - .07, g1 - .18, "#4d5a62", out=.05), slab(5.27, 5.33, -.07, 0, g0 - .07, g1 - .2, frame)]
        if bal:
            b += [slab(a + .3, z - .1, -.75, 0, 3.0, 3.14, trim)] + fins(a + .4, z - .2, -.69, 3.14, 1.0, bal, iron, ends=.7)
        k = (8.05 - 5.3) / (6.0 - 1.6)
        if loggia:
            b += [slab(z, w, 1.45, 2.9, 2.95, 3.12, wing), slab(w - .28, w + .012, 1.42, 1.9, 0, 5.2, more.get("post", pier)), wedge(z, w, 2.9, 6.0, 5.2, 5.3 + k * 1.3 - .12, 7.9, wing), wedge(z, w, 6.0, 10.0, 5.2, 7.9, 6.0, wing)] + fins(z + .02, w - .3, 1.52, 3.12, 1.0, bal or "boards", iron) + windows([((z + w) / 2, 1.7, 3.15, 4.95, 2)], frame, 2.9)
            b += [sheet(z, w + .25, 1.1, 6.0, 5.0, 8.05, more.get("wing_roof", roof), over=0, thick=.14), sheet(z, w + .25, 6.0, 10.3, 8.05, 5.75, more.get("wing_roof", roof), over=0, thick=.14)] + gate((z + w) / 2 - .1, 2.4, 2.45, more.get("door", "#3a2a26"), d=1.46)
            low = [(z, w + 1, -1, 1.6, .05), (z, w + 1, 1.6, 2.9, 2.95), (z, w + 1, 2.9, D + 1, 5.2)]
        else:
            r = more.get("wing_roof", roof)
            b += [sheet(z, w + .3, 1.0, 6.2, 3.35, 7.0, r, over=0, thick=.14), sheet(z, w + .3, 6.2, 10.2, 7.0, 5.2, r, over=0, thick=.14), wedge(z, w, 1.6, 6.2, 3.3, 3.62, 6.88, wing), wedge(z, w, 6.2, 9.8, 3.3, 6.88, 5.3, wing)] + (gate((z + w) / 2 - .1, 2.3, 2.5, more.get("door", "#3a2a26"), d=1.46))
            low = [(z, w + 1, -1, 1.6, .05), (z, w + 1, 1.6, D + 1, 3.3)]
        low = [(a, z, -1, 1.6, .05), *low]
        wi(way, name, what, anchor, w, D, colors(wall, roof, frame, plain_foot or foot, chimney=chimney), eave - .05, [par(0, z, pf, D - .2, eave - .05, 11.35 + dy * 1.5, roof, wall, (0, .0))], b + [slab(a - .1, a - .012, pf - .15, pf, 0, eave - .3, trim)] + decor, mirror=mirror, party=party, low=low, ground=(3.0, plain_foot or foot),
           chimneys=[(1.4, 5.0, 12.1 + dy * 1.5)], outer=(), rear=[(1.7, 1.6, 4.0, 1.4), (1.7, 1.6, 6.7, 1.3), (5.3, 1.5, 4.0, 1.4)], seen=seen, over=.3, plinth=.02)
    porch = lambda color, t=5.3, w_=1.1, d=1.44: [slab(t - w_ / 2 - .08, t + w_ / 2 + .08, d - .04, d, .25, 2.75, WHITE if color == "#e6e4e0" else "#2f2624"), slab(t - w_ / 2, t + w_ / 2, d - .06, d - .03, .25, 2.68, color), slab(3.95, 6.65, .5, d, 0, .25, "#a59a90")]  # noqa: E731
    sandy, clnk, brownw, silver = "#c5bbaa", "#4d322b", "#3f2a26", "#a5abb0"
    b = porch("#33211d") + windows([(1.9, 1.8, 1.45, 3.0, 3)], brownw, 0.7) + [slab(3.95, 6.65, 1.44, 1.7, .3, 2.95, clnk, pattern="brick"), slab(7.12, 7.4, 1.44, 1.7, 0, 2.95, clnk, pattern="brick"), slab(9.9, 10.1, 1.44, 1.7, 0, 2.95, clnk, pattern="brick")] + [slab(5.1, 5.5, 1.35, 1.39, .8, 2.4, "#c5ccd0")] + pots(4.7, 5.9, -.85, 3.6, 3, "#c8303a") + pots(8.4, 9.4, 1.55, 3.7, 3, "#c8303a")
    b += [slab(3.7, 6.9, -.35, .5, 0, .16, "#a5a09a"), *clump(1.5, -.6, 1.3, 1.5, "#4a7a34", "#5a8a40"), slab(4.3, 4.7, .8, 1.2, .25, 1.0, "#8a7a9a", shape="bush", top="#a58ac0"), slab(.0, 3.4, -4.0, .2, -.04, .03, "#5a8a38")] + spruce(15.2, -2.6, 7.4, 12.0, "#54706a") + [slab(10.6, 13.6, .6, 8.6, 2.6, 2.75, "#4a342c")] + posts((13.4,), .7, 2.6, "#4a342c", .16) + posts((13.4,), 4.4, 2.6, "#4a342c", .16) + posts((13.4,), 8.3, 2.6, "#4a342c", .16)
    b += thujas(14.4, 14.5, 3.2, 1.9, 1, ("#4a7034",), .9) + thujas(14.4, 14.5, 5.6, 1.9, 1, ("#4a7034",), .9) + lane((-.0, -4.4), (3.6, -4.4), "iron", "#26262a", "#d2c6a8", ("#a59f94", .3), 1.35, 3.6, "#33343a", wide=.7) + lane((3.6, -4.4), (5.6, -4.4), "iron", "#26262a", None, None, 1.35, 2.0) + [slab(5.6, 7.4, -4.65, -4.15, 0, 1.45, "#d2c6a8", pattern="brick"), slab(5.5, 7.5, -4.75, -4.05, 1.45, 1.62, "#33343a")] + lane((7.4, -4.4), (15.0, -4.4), "iron", "#26262a", None, None, 1.3, 3.8)
    row("439609706", "Piaskowy dom z pelargoniami na końcu szeregu, ul. Wiśniowa 68", "the end house of a terrace on the corner of Śliwkowa: sand render, dark brown windows, the porch, the garage and the piers in dark brown clinker, two balconies with upright brown rods and red pelargoniums, a triangular window in the gable, silver sheet on the roof; a towering spruce on the corner, black iron between piers of cream brick.",
        [22.9562552, 53.8522010], 10.4, 12.5, True, sandy, silver, brownw, b, foot=clnk, pier=clnk, plain_foot=sandy, edge="#b5b5ae", bal="iron", trim="#4a342e", party=True, chimney="#4a3a36", pf=0.7, seen="the front and, past the spruce, the corner")
    taupe, rosy, umberf = "#b9aaa0", "#96685c", "#6d4c44"
    b = porch("#4a2f28") + windows([(1.3, 1.8, 1.8, 2.85, 2)], "#6d463a", 0.7) + [slab(.75, 2.35, 0.57, 0.61, y, y + .03, "#d5cdc4") for y in (4.3, 4.55, 4.8, 5.05, 7.0, 7.25, 7.5, 7.75)] + [shrub(1.7, -1.8, 4.0, 2.9, "#5a7a4a", "#6d8f58"), shrub(1.7, -1.8, 3.0, 3.4, "#54744a", "#6d8f58"), shrub(1.1, -2.4, 2.4, 2.0, "#5a7a4a", "#6d8f58")]
    b += lane((-.0, -4.4), (3.4, -4.4), "iron", "#26262a", None, ("#a59f94", .3), 1.35, 3.4) + lane((3.4, -4.4), (10.2, -4.4), "iron", "#26262a", "#8a857c", None, 1.35, 6.8, "#33343a")
    row("439609785", "Szaroróżowy dom z szerokimi listwami szczytu, ul. Wiśniowa 66", "a house in the terrace: taupe render on an umber ground floor, the gabled bay framed by broad strips of dusty rose that come down as the piers of the porch, brown windows with half-drawn blinds; a clipped spruce like a bell before the plain bay, black iron. The number follows from its neighbours.",
        [22.9561842, 53.8521179], 10.3, 12.5, False, taupe, silver, "#6d463a", b, foot=umberf, pier=rosy, edge=rosy, pf=0.7, trim="#5a3f38", bal=None, iron="#5a4a44")
    steel, night = "#b5bbc0", "#2c2c30"
    b = porch("#2a2624", 4.4, .9) + windows([(2.35, .55, 1.4, 2.55, 1)], WHITE, 0.7) + [slab(.55, 1.5, 0.65, 0.68, .15, 2.55, night), slab(4.9, 5.2, 1.3, 1.58, 1.7, 2.1, "#b03a34")] + [slab(7.15, 9.8, 1.66, 1.72, 3.2 + .22 * k, 3.34 + .22 * k, "#3f3a3a") for k in range(8)] + [slab(1.9, 4.6, -1.8, -.8, 0, .9, "#2c4a9a", shape="bush", top="#3a5ab0")] + thujas(7.4, 9.0, -3.0, 6.0, 2, ("#4a7a30", "#55863a"), 2.0)
    b += lane((-.0, -4.4), (3.0, -4.4), "none", "#8a9298", None, None, 1.2, 3.0) + [slab(.1 + .3 * k, .16 + .3 * k, -3.0, -2.96, .1, 1.1, "#a5acb2") for k in range(20)] + [slab(.1, 5.9, -3.0, -2.96, y, y + .05, "#a5acb2") for y in (.1, 1.1)] + [slab(5.6, 7.0, -4.7, -4.2, 0, 1.3, "#d2c6a8", pattern="brick"), slab(5.5, 7.1, -4.8, -4.1, 1.3, 1.5, "#6d7276")]
    row("439609771", "Błękitnoszary dom za tujami, ul. Wiśniowa 64", "a house in the terrace, all in pale blue-grey, windows white and dark, a dark triangle of glass in the gable, a loggia closed with dark slats over the garage, a plain grey roof edge; three tall thujas hide the wing, a galvanised railing closes the forecourt.", [22.9561132, 53.8520360], 10.1, 12.5, True, steel, silver, WHITE, b, pier=steel, pf=0.7, trim="#8a9298", bal=None, iron="#3f3a3a", dy=-.1, tall=False)
    olive, brickp, rosef, cream62 = "#8f9348", "#b8604a", "#a87664", "#e0d8c4"
    b = porch("#6d3f2a") + [slab(.75, 1.75, 0.55, 0.58, .15, 2.55, "#6d3a26"), slab(3.95, 6.65, 1.44, 1.7, .3, 2.95, "#8a4434")] + windows([(2.25, .65, 1.2, 2.55, 1)], "#2f2624", 0.6) + [shrub(5.0, -1.8, 1.7, 1.8, "#9aa838", "#b0bc48"), dict(shape="column", rect_m=[7.7, 8.9, -2.4, -1.2], from_m=0, to_m=2.9, color="#4a7a2c", top="#5a8a38")]
    b += lane((-.0, -4.4), (3.6, -4.4), "iron", "#6d3f34", None, None, 1.35, 3.6) + lane((5.9, -4.4), (7.9, -4.4), "iron", "#6d3f34", None, None, 1.35, 2.0) + [q for t0, t1 in ((3.6, 5.9), (7.9, 10.4)) for q in [slab(t0, t1, -4.7, -4.2, 0, 1.25, "#d2cbbb", pattern="brick"), sheet(t0, t1, -4.8, -4.45, 1.3, 1.65, brickp, over=.08), sheet(t0, t1, -4.45, -4.1, 1.65, 1.3, brickp, over=.08)]] + [slab(9.0, 9.4, -4.85, -4.7, .7, 1.3, "#4a2a24")]
    row("439609787", "Oliwkowy dom z falistymi balustradami, ul. Wiśniowa 62", "a house in the terrace in olive green over a dusty-rose ground floor, the edges of the gabled bay in terracotta brown, cream windows, bulging black iron on the balcony and the loggia, brown wooden doors, a red sheet roof; walls of pale brick under little orange tile roofs, a golden ball of thuja and a green cylinder.", [22.9560435, 53.8519529], 10.5, 12.4, False, olive, "#a8443e", cream62, b,
        foot=rosef, pier="#96604e", edge="#96604e", bal="iron", pf=0.6, trim="#5a3a34", wing=olive, dy=-.1, wing_roof="#a8443e")
    chalk60, tileb, chestn = "#dcd9d2", "#8a4f38", "#4a2f28"
    b = porch("#3f2a26") + [slab(.75, 1.75, 0.55, 0.58, .15, 2.45, "#4a2f28"), slab(3.95, 6.65, 1.44, 1.7, .3, 2.95, tileb, pattern="brick"), slab(0, 3.5, 0.57, 0.6, 0, .12, "#6d675f")] + [shrub(2.8, -1.8, 2.4, 2.6, "#8a9a38", "#a0ac48"), *clump(5.2, -1.0, 1.8, .8, "#4a6a34", "#d8c8b8"), slab(4.0, 4.1, -.9, -.8, 0, 1.8, "#4a3a34"), slab(3.9, 4.2, -1.0, -.7, 1.8, 2.3, "#d5c8a5")]
    b += lane((2.6, -4.4), (9.8, -4.4), "iron", "#26262a", None, None, 1.35, 3.6) + lane((-.0, -4.4), (2.6, -4.4), "pales", "#5a3830", "#6d4438", None, 1.35, 2.6, "#3a3230")
    row("439609761", "Biały dom z ceglastymi listwami szczytu, ul. Wiśniowa 60", "a house in the terrace: white render over a ground floor of brick-brown tiles, the gabled bay edged with the same tiles, brown windows in pale surrounds, bulging black iron on the balcony and the loggia, a dark brown tile-sheet roof; a clipped golden ball on a stem, black iron and brown pales.", [22.9559728, 53.8518697], 10.2, 12.4, True, chalk60, "#5a3f38", chestn, b,
        foot=tileb, pier=tileb, edge=tileb, bal="iron", pf=0.6, trim="#4a332e", dy=-.15)
    caramel, soldier, honeyst, claret = "#b87a44", "#8a6a54", "#b08e5c", "#9a4038"
    b = porch("#5a3426") + [slab(3.95, 6.65, 1.44, 1.7, .3, 2.95, honeyst, pattern="brick"), slab(0, 3.5, 0.47, 0.5, 0, 3.0, honeyst, pattern="brick"), slab(.4, 1.3, 0.42, 0.47, .1, 2.4, "#5a3426")] + windows([(2.5, .9, 1.2, 2.4, 1)], "#4f3026", 0.47) + [slab(t - w_ / 2 + .17 * k, t - w_ / 2 + .13 + .17 * k, d - .025, d, y, y + .24, soldier) for t, w_, d, ys in ((1.55, 1.9, 0.5, (5.5, 8.15)), (5.3, 1.9, 0, (5.45, 8.15))) for y in ys for k in range(11)]
    b += [slab(7.12, 10.3, 2.86, 2.9, 3.12, 5.2, "#8a6248", pattern="brick"), slab(10.6, 13.4, 3.0, 9.4, 2.2, 2.3, claret), sheet(10.6, 13.6, 2.8, 9.6, 3.1, 2.2, claret, axis="t", over=.05)] + [slab(13.2, 13.35, d, d + .15, 0, 2.2, "#5a3a30") for d in (3.0, 6.2, 9.2)] + [slab(8.0, 10.2, 5.4, 7.6, 7.2, 8.8, caramel), sheet(7.6, 10.7, 5.1, 6.5, 8.8, 9.7, claret, over=.05), sheet(7.6, 10.7, 6.5, 7.9, 9.7, 8.8, claret, over=.05)] + window_on(((10.2, 5.4), (10.2, 7.6)), 1.1, 1.2, 7.6, 8.7, "#4f3026")
    b += [slab(t0, t1, d0, d1, 0, y, c, shape="bush", top=t) if s else dict(shape="column", rect_m=[t0, t1, d0, d1], from_m=0, to_m=y, color=c, top=t) for t0, t1, d0, d1, y, c, t, s in ((-.3, .9, -2.6, -1.4, 2.7, "#4a7a34", "#5a8a40", 0), (5.3, 6.6, -2.8, -1.5, 3.0, "#4a7a34", "#5a8a40", 0), (8.0, 10.2, -2.6, -.8, 1.5, "#5a8a34", "#6d9a40", 1))] + [shrub(2.6, -2.4, 3.0, 2.7, "#6d8a78", "#7f9a88", .9), slab(2.5, 2.7, -2.5, -2.3, 0, 1.4, "#5a4a40"), shrub(12.4, -2.4, 3.4, 2.6, "#5f7f6a", "#749480", .6)]
    b += [q for y, w_ in ((.7, 2.0), (1.5, 1.6), (2.3, 1.2)) for q in [dict(rect_m=[15.4 - w_ / 2, 15.4 + w_ / 2, 1.4 - w_ / 2, 1.4 + w_ / 2], from_m=y, to_m=y + .6, shape="bush", color="#3f6a30", top="#4f7a38")]] + [slab(15.32, 15.48, 1.32, 1.48, 0, 2.6, "#5a4a40")] + lane((-.3, -4.4), (4.4, -4.4), "pales", "#5f3a30", None, None, 1.3, 2.4) + lane((9.4, -4.4), (17.6, -4.4), "pales", "#5f3a30", "#d5cdbc", None, 1.3, 4.1, "#b55a48")
    b += [slab(4.6, 6.1, -4.65, -4.2, 0, 1.4, "#d5cdbc", pattern="brick"), slab(7.7, 9.3, -4.65, -4.2, 0, 1.4, "#d5cdbc", pattern="brick"), body([(4.6, 1.4), (6.1, 1.4), (6.95, 2.8), (6.95, 3.1)], -4.65, -4.2, "#d5cdbc", pattern="brick"), body([(7.7, 1.4), (9.3, 1.4), (6.95, 3.1), (6.95, 2.8)], -4.65, -4.2, "#d5cdbc", pattern="brick"), pitch(4.2, 1.15, 6.95, 3.1, -4.8, -4.05, "#a8503c", .1), pitch(6.95, 3.1, 9.7, 1.15, -4.8, -4.05, "#a8503c", .1), slab(6.1, 7.7, -4.45, -4.4, .1, 2.0, "#5f3a30", pattern="timber_upright")]
    row("439609658", "Karmelowy dom z ceglaną furtką pod daszkiem, ul. Wiśniowa 58", "the end house of the terrace on the corner of Wiśniowa: caramel render on honey-coloured stone, bands of upright bricks over the windows, a half-round window in the gable, twisted black iron, a wine-red sheet roof with a dormer over the side; the wicket stands in a little gabled gateway of pale brick under orange tiles, round it clipped columns, balls and cloud-pruned pines.",
        [22.9559024, 53.8517858], 10.6, 12.3, False, caramel, claret, "#4f3026", b, foot=honeyst, pier=honeyst, bal="iron", top="round", trim="#5a302a", dy=-.15, party=False, chimney="#7a4a3a", post=honeyst, pf=0.5, seen="the front and the right side")
    ashg, redcl, brown84 = "#a9a9aa", "#7d4337", "#5a3a30"
    b = porch("#33241f", 5.3, 1.6) + [slab(3.95, 6.65, 1.44, 1.7, .3, 2.95, redcl, pattern="brick"), slab(0, 3.5, 0.59, 0.66, 0, 3.0, redcl, pattern="brick"), slab(1.85, 2.65, 0.54, 0.6, .1, 2.85, "#5a2f28")] + windows([(1.5, .6, 1.2, 2.8, 1)], brown84, 0.59) + thujas(-5.6, -1.0, 1.0, 5.0, 4, ("#4a7a34", "#558640"), 1.8) + thujas(-9.0, -6.0, -2.4, 5.2, 3, ("#4a7a34", "#558640"), 1.8) + thujas(11.2, 13.4, .4, 5.0, 3, ("#4a7a34", "#558640"), 1.4) + [slab(10.2, 10.5, 1.0, 1.3, 0, 3.3, redcl, pattern="brick")]
    b += lane((-3.8, -4.2), (-.2, -4.2), "iron", "#33272a", "#94493c", ("#94493c", .3), 1.3, 3.6, "#94493c", wide=.7) + lane((-.2, -4.2), (5.4, -4.2), "iron", "#33272a", None, None, 1.3, 2.8) + [slab(5.4, 7.0, -4.45, -3.95, 0, 1.5, "#94493c")] + lane((7.0, -4.2), (13.4, -4.2), "iron", "#33272a", "#94493c", None, 1.3, 3.2, "#94493c", wide=.7)
    row("439609626", "Szary dom na ceglastym parterze, ul. Wiśniowa 84", "the free end of a row of three: ash-grey render over a ground floor of red-brown clinker, brown windows, a triangle of glass in the gable, a low garage under a long slope of tan shingles; thujas on both sides and plum-dark iron between brick-red rendered piers.", [22.9549655, 53.8522465], 10.5, 12.4, False, ashg, "#4f4744", brown84, b,
        foot=redcl, pier=redcl, loggia=False, wing_roof="#8a6e58", bal=None, tall=False, dy=.05, trim="#3a3436", chimney="#5a5552", wing=redcl, pf=0.65, seen="the front")
    clay82 = "#7f5540"
    b = porch("#3a2a24") + windows([(1.6, 1.6, 1.4, 2.8, 2)], WHITE, 0.7) + spruce(3.4, -2.0, 6.4, 9.4, "#3f5f3c") + clump(8.2, -1.8, 2.6, 1.6, "#5a7a30", "#6d8a38") + tree(8.6, -1.0, 2.6, .8, 3.4, ("#6d7a3c", "#8a5a3c", "#5f7a34")) + thujas(11.0, 13.4, -.6, 4.6, 3, ("#4a7034", "#558040"), 1.4) + [slab(t, t + .9, -4.8, -4.1, 0, 1.5, "#4a302c", pattern="brick") for t in (7.4, 9.8)] + [slab(t - .06, t + .96, -4.86, -4.04, 1.5, 1.6, "#33282a") for t in (7.4, 9.8)] + [slab(1.0, 1.7, -4.6, -4.1, 0, 1.5, "#c08a48", pattern="brick")]
    row("439609562", "Brązowy dom za świerkiem, ul. Wiśniowa 82", "the middle one of three: earth-brown render with white windows, a dark tile-sheet roof, a carport under a low dark slope at the side; a wide spruce hides most of the front, piers of dark brick stand without a fence. The number follows from its neighbours.", [22.9548947, 53.8521638], 10.1, 12.4, True, clay82, "#4a3c38", WHITE, b,
        loggia=False, bal=None, tall=False, dy=.35, trim="#33282a", wing="#5a4238", chimney="#c5a468", pf=0.7, seen="the gable and the edges of the front past the spruce")
    milk80, slate80, ochrep = "#e0ded8", "#7a8a94", "#c08c4c"
    b = porch("#a59a88") + windows([(1.55, 1.7, 1.55, 2.85, 2)], WHITE, .52) + [slab(.0, .75, 0.3, 0.55, .55, 1.8, "#d9d9d5"), slab(.1, .65, 0.27, 0.3, .75, 1.6, "#5a5c60"), shrub(5.4, -1.9, 4.0, 4.6, "#4a6a34", "#5a7a3c"), shrub(5.4, -1.9, 3.4, 5.2, "#4f7038", "#5a7a3c"), shrub(5.0, -2.2, 3.0, 2.8, "#4a6a34", "#55753a")] + [slab(10.2, 10.45, 1.0, 1.3, 0, 3.3, "#d5c5a0")] + [q for k in range(4) for q in clump(12.4 + 1.3 * k, -1.6 - .3 * (k % 2), 1.7, 1.1, "#7a9a48", "#d5dcb8")] + tree(14.4, 3.4, 5.0, 1.4, 4.4, ("#5a7a34", "#6d8a3c", "#4f6f30"))
    b += lane((4.0, -4.5), (6.0, -4.5), "slats", "#5a3a30", ochrep, ("#a59f94", .3), 1.4, 2.0, "#8a6a50", wide=.6) + lane((6.0, -4.5), (9.4, -4.5), "slats", "#5a3a30", ochrep, None, 1.4, 1.7, "#8a6a50", wide=.6) + lane((12.6, -3.4), (20.0, -3.0), "slats", "#5a3a30", ochrep, None, 1.3, 3.7, "#8a6a50", wide=.6)
    row("439609720", "Biały dom z wielką kulistą tują, ul. Wiśniowa 80", "the end of the row of three on the corner: white render under a roof edged in blue-grey, white windows, a small triangle in the gable, a low garage under pale standing-seam sheet, a yellow brick chimney; a thuja clipped into a great egg, hydrangeas, brown slats between piers of ochre brick. The number follows from its neighbours.", [22.9548272, 53.8520804], 10.5, 12.3, False, milk80, slate80, WHITE, b,
        loggia=False, bal=None, tall=False, dy=-.05, trim=slate80, wing="#d5c5a0", glass=(9.3, 9.75), top=None, gwin=[face(((0, 0), (30, 0)), [(4.8, 9.25), (5.8, 9.25), (5.3, 9.85)], "#5a5c60", out=.04)], wing_roof="#9aa5ac", chimney="#c5a468", party=False, pf=.55, seen="the front")
