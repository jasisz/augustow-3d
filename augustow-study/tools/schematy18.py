"""Buildings that took their look from the generic recipe, read off Street View (round eighteen): Wiśniowa on both sides, the rest of the
terraces by Śliwkowa and the houses of Rajgrodzka that were still generic. Every house was looked at and carries its own colours, windows,
balustrades, stairs, garden and fence. The plans from the map, the eaves, ridges and slopes from the GUGiK surface model; places along the
fronts were read off the panoramas from the camera's own position, scaled by the mapped corners. Walls that were not seen are guessed and
say so. The south-eastern end of Wiśniowa was photographed only in July 2012, so its houses carry that date.

As in the round before, a half of a pair is written as if its party wall stood on the left and mirrored where it stands on the right."""
from market import dates as _dates
from market import foliage
from schematy8 import WHITE, arch, slab
from schematy11 import on, window_on
from schematy12 import colors, flat, gate, sheet, unlined, wedge
from schematy13 import face, posts
from schematy14 import holes
from schematy15 import MONTHS, body, deck, flip, fins, flight, par, pitch, rubble, streets, windows
from schematy16 import dish, halfhip, hipped, lane, pots, shrub, side, spruce, tent, thujas
from schematy17 import KOPERTA, KOSTKA, clump, free_side, kop, loggias, tree

MONTHS.update({"2019-06": "June 2019"})
DATES = {
    "439609877": (1975, 1990, "house under a wide low gable with a bay before it"),
    "439610438": (1970, 1985, "house with a two-storey bay beside a steep roof"),
    "439610444": (1978, 1992, "house in the alpine manner under a wide gable"),
    "439610442": (1965, 1982, "small house under a steep roof"),
    "439609568": (1980, 1995, "house with a steep gable over half of the front"),
    "439610453": (1978, 1992, "house under a broad low gable"),
    "439609711": (1978, 1992, "three-storey house under one gable"),
    "439610164": (1985, 2000, "house with a steep crossed roof, its gables left in bare blocks"),
    "439610489": (1995, 2010, "half of a pair under one wide gable"),
    "439610503": (1995, 2010, "half of a pair under one wide gable"),
    "439609738": (1988, 2002, "house with a gable on a skirt of roof"),
    "439610258": (1972, 1988, "three-storey cube house"),
    "439609777": (1998, 2010, "villa under a tiled roof with clipped gables"),
    "439609617": (1985, 1998, "house under a steep gable with a lower wing"),
    "439610264": (2005, 2018, "house with a steep front gable, faced with boards"),
    "439610424": (1978, 1992, "house of two halves half a storey apart under a lopsided gable"),
    "439610414": (1972, 1988, "three-storey cube house"),
    "439610410": (1972, 1988, "three-storey cube house"),
    "439609696": (1978, 1994, KOPERTA),
    "439610385": (1978, 1994, KOPERTA),
    "439610062": (1978, 1994, KOSTKA),
    "439610173": (1978, 1994, KOSTKA),
    "439610451": (1978, 1994, KOSTKA),
    "439609915": (1978, 1994, KOSTKA),
    "439610314": (1978, 1994, KOSTKA),
    "439610176": (1978, 1994, KOSTKA),
    "439610192": (1978, 1994, KOSTKA),
    "439609659": (1946, 1965, "single-storey brick cottage with a porch added later"),
    "439610428": (1978, 1994, KOSTKA),
    "439610406": (1978, 1994, KOSTKA),
    "439610080": (1978, 1994, KOSTKA),
    "439610351": (1978, 1994, KOSTKA),
    "439610126": (1978, 1994, KOSTKA),
    "439610142": (1978, 1994, KOSTKA),
    "439610296": (1985, 2005, "garage, half of a pair"),
    "439610096": (1985, 2005, "garage, half of a pair"),
    "439609879": (1975, 1995, "workshop of sand-lime blocks"),
    "439610171": (1978, 1994, KOSTKA),
    "439610364": (1978, 1994, KOSTKA),
    "439609573": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609769": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609561": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609674": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609770": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609748": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609766": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609694": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609768": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609746": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609795": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609813": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439610221": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609565": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609707": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609779": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609803": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609801": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609636": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609594": (1988, 2003, "house of a terrace, a bay under a straight eave"),
    "439609797": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609811": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609776": (1988, 2003, "house of a terrace, a bay under a straight eave"),
    "439609567": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609676": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609805": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609750": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609584": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609663": (1988, 2003, "house of a terrace, a gabled bay beside a plain one"),
    "439609678": (1965, 1985, "two-storey house with a terrace on its bay, insulated in 2024"),
    "439609980": (1970, 2000, "garage"),
    "439610179": (1978, 1994, KOSTKA),
    "439610282": (1978, 1994, KOSTKA),
}

SIDES = {}   # the walls seen in another colour than the front; the others: both


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def left(depth):
    """The left wall of a house as a line: its first metre is at the back."""
    return ((0, depth), (0, 0))


def saddle(t0, t1, d0, dr, d1, y0, ridge, y1, base, wall, roof, over=.4, ends=(.2, .2), thick=.14):
    """A roof along the street whose ridge stands off the middle: the walls above `base` and the two unlike slopes."""
    k0, k1 = (ridge - y0) / (dr - d0), (ridge - y1) / (d1 - dr)
    a, z = t0 - ends[0], t1 + ends[1]
    slope = lambda da, ya, db, yb: dict(shape="loft", axis="d", rect_m=[round(v, 3) for v in (a, z, da, db)], from_m=round(min(ya, yb), 3), to_m=round(max(ya, yb) + thick, 3),  # noqa: E731
                                        ends_m=[[a, z, round(y, 3), round(y + thick, 3)] for y in (ya, yb)], color=roof, top=roof)
    return [wedge(t0, t1, d0, dr, base, y0 - .04, ridge - .04, wall), wedge(t0, t1, dr, d1, base, ridge - .04, y1 - .04, wall), slope(d0 - over, y0 - k0 * over, dr, ridge), slope(dr, ridge, d1 + over, y1 - k1 * over)]


def forked(at, w, depth, s, df, apex, eaves, wall, roof, soffit, *, back=False, over=(.8, .8), out=.9, behind=.4, verge=None, low=None):
    """A house under one wide gable to the street, between `at` and w: the part left of s stands forward and the other `df` behind it, or the
    other way round with `back`. Returns the blocks and the height to which the mapped walls go."""
    ax, ay = apex
    yl, yr = eaves
    low = low if low is not None else round(min(yl, yr) - .5, 2)
    h = lambda t: ay - (ay - yl) * (ax - t) / (ax - at) if t < ax else ay - (ay - yr) * (t - ax) / (w - ax)  # noqa: E731
    cut = lambda a, z: [(a, low), (z, low), (z, h(z) - .05), *([(ax, ay - .05)] if a < ax < z else []), (a, h(a) - .05)]  # noqa: E731
    b = [body(cut(at, w), df, depth, wall), body(cut(s, w) if back else cut(at, s), 0, df, wall)]
    a, z, k0, k1, v = at - over[0], w + over[1], (ay - yl) / (ax - at), (ay - yr) / (w - ax), verge or roof
    ya, yz = yl - k0 * over[0], yr - k1 * over[1]
    b += [pitch(a, ya, ax, ay, -out, depth + behind, roof), pitch(ax, ay, z, yz, -out, depth + behind, roof), slab(ax - .1, ax + .1, -out, depth + behind, ay, ay + .165, roof)]
    b += [pitch(a + .04, ya - .05, ax, ay - .06, -out + .03, df, soffit, .045), pitch(ax, ay - .06, z - .04, yz - .05, -out + .03, df, soffit, .045)]
    return b + [pitch(a, ya - .12, ax, ay - .12, -out - .05, -out, v, .27), pitch(ax, ay - .12, z, yz - .12, -out - .05, -out, v, .27)], low


def crossed(t0, t1, d, y0, y1, n, color, wide=.09):
    """A timber balustrade of n fields, each with a diagonal cross, between two rails."""
    line, g = ((0, d), (30, d)), (t1 - t0) / n
    out = [slab(t0, t1, d - .05, d + .05, y, y + .1, color) for y in (y0, y1 - .1)] + [slab(t0 + g * k - .05, t0 + g * k + .05, d - .045, d + .045, y0 + .1, y1 - .1, color) for k in range(n + 1)]
    for k in range(n):
        a, z, lo, hi = t0 + g * k + .05, t0 + g * (k + 1) - .05, y0 + .1, y1 - .1
        out += [face(line, [(a, lo), (a + wide, lo), (z, hi), (z - wide, hi)], color, out=.03, near=.005), face(line, [(z - wide, lo), (z, lo), (a + wide, hi), (a, hi)], color, out=-.005, near=-.03)]
    return out


def clipped(t0, t1, d0, dr, d1, y0, ridge, y1, base, wall, roof, cut=(1.3, 1.3), drop=1.3, over=.5, ends=(.4, .4), thick=.14):
    """The roof of `saddle` with a small hip cut off the peak of its gables: `cut` metres of the ridge at either end (0 leaves the gable whole)."""
    k0, k1, a, z = (ridge - y0) / (dr - d0), (ridge - y1) / (d1 - dr), t0 - ends[0], t1 + ends[1]
    ra, rz, low = a + (cut[0] and cut[0] + ends[0]), z - (cut[1] and cut[1] + ends[1]), ridge - drop
    c0, c1 = dr - drop / k0, dr + drop / k1
    loft = lambda axis, rect, y, ends_: dict(shape="loft", axis=axis, rect_m=[round(v, 3) for v in rect], from_m=round(min(y), 3), to_m=round(max(y) + thick, 3),  # noqa: E731
                                             ends_m=[[round(p, 3), round(q, 3), round(v, 3), round(v + thick, 3)] for (p, q), v in zip(ends_, y)], color=roof, top=roof)
    out = [wedge(t0, t1, d0, c0, base, y0 - .04, low - .04, wall), wedge(t0, t1, c1, d1, base, low - .04, y1 - .04, wall), slab(t0, t1, c0, c1, base, low - .05, wall)]
    out += [loft("d", (a, z, d0 - over, c0), (y0 - k0 * over, low), ((a, z), (a, z))), loft("d", (a, z, c1, d1 + over), (low, y1 - k1 * over), ((a, z), (a, z)))]
    out += [loft("d", (a, z, c0, dr), (low, ridge), ((a, z), (ra, rz))), loft("d", (a, z, dr, c1), (ridge, low), ((ra, rz), (a, z)))]
    if cut[0]:
        out.append(loft("t", (a, ra, c0, c1), (low, ridge), ((c0, c1), (dr - .02, dr + .02))))
    if cut[1]:
        out.append(loft("t", (rz, z, c0, c1), (ridge, low), ((dr - .02, dr + .02), (c0, c1))))
    return out


def hedge(a, z, d, wide, y, high, colors_=("#5f7f34", "#6d8c38", "#547434")):
    """A clipped hedge between a and z: a solid core and leafy lumps of uneven size along its street side, its garden side and its top."""
    out, n = [slab(a, z, d + .18, d + wide - .18, y - .3, y + high * .93, colors_[0], top=colors_[1])], max(2, round((z - a) / .85))
    for k in range(n):
        t = a + (z - a) * (k + .5) / n
        for j in range(max(2, round(high / 1.1))):
            q, h = (k * 7 + j * 5) % 4, high / max(2, round(high / 1.1))
            out += [dict(rect_m=[round(t - .62, 3), round(t + .62, 3), round(e - .4 - .05 * q, 3), round(e + .4 + .05 * q, 3)], from_m=round(y + h * j - .15, 3), to_m=round(y + h * (j + 1) + .12 + .07 * q, 3), shape="bush", color=colors_[(k + j) % len(colors_)], top=colors_[(k + j + 1) % len(colors_)]) for e in (d + .35, d + wide - .35)]
    return out


def leaves(t0, t1, y0, y1, d=-.1, colors_=("#4a6a30", "#5a7a38", "#3f5f2a")):
    return foliage([[t0, t1, y0, y1]], d=d, size=.5, colors=colors_)


def lift(blocks, y):
    """The same blocks y metres higher: a fence on the bank of a street that lies above the floor of the house."""
    up = lambda b, k: {k: [[*q[:-2], round(q[-2] + y, 3), round(q[-1] + y, 3)] for q in b[k]]} if k in b else {}  # noqa: E731
    return [dict(b, from_m=round(b["from_m"] + y, 3), to_m=round(b["to_m"] + y, 3), **up(b, "ends_m"), **({"outline_m": [[s, round(v + y, 3)] for s, v in b["outline_m"]]} if "outline_m" in b else {})) for b in blocks]


def grid(line, s0, s1, y, high, kind, color):
    """A balustrade on a line of any bearing: iron bars, level boards, upright pales or a closed panel."""
    if kind == "panel":
        return [on(line, s0, s1, y + .05, y + high, color, out=.03, near=-.03)]
    if kind == "boards":
        return [on(line, s0, s1, y + high * (k + .45) / 4 - .08, y + high * (k + .45) / 4 + .08, color, out=.03, near=-.02) for k in range(4)] + [on(line, s - .04, s + .04, y, y + high, color, out=-.03, near=-.09) for s in (s0 + .05, (s0 + s1) / 2, s1 - .05)]
    n, g = (round((s1 - s0) / .16), .028) if kind == "iron" else (round((s1 - s0) / .19), .13)
    return [on(line, s0 + (s1 - s0) * k / n, s0 + (s1 - s0) * k / n + g, y + .04, y + high, color, out=.02, near=-.005) for k in range(n)] + [on(line, s0, s1, v, v + .05, color, out=-.01, near=-.05) for v in (y + .08, y + high - .06)]


def cube(put, way, name, what, anchor, w, D, main, eave, ridge, wall, roof, frame, front, decor, *, back=(), backs=None, decks=(), bdecks=(), free=(), low=(), foot=None, hip=3.2, ww=None, tails=(), chimneys=(), pattern=None, back_wall=None, tail_wall=None, **more):
    """Half of a pair of three-storey cubes under one hipped roof, written from its party wall: `front` and `back` are the windows of the two
    fronts (t, width, sill, head, lights[, frame]), `decks` and `bdecks` their balconies (t0, t1, level, reach, kind, colour, edge), `free`
    the openings of the outer side wall (metres from the front, width, sill, head), `tails` rear wings under the same roof run on
    (t0, t1, depth, height at the end)."""
    ww = ww or w
    line = ((ww, main), (0, main))
    b = halfhip(ww, main, eave, ridge, roof, "right") + [face(((0, main), (0, 0)), [(0, eave - .1), (main, eave - .1), (main / 2, ridge + .02)], wall, out=0, near=-.12)] + windows(front, frame, -.012)
    for t, wide, y0, y1, n, *f in back:
        b += window_on(line, ww - t, wide, y0, y1, f[0] if f else backs or frame, across=n)
    for t0, t1, y, out, kind, color, edge in decks:
        b += deck(t0, t1, y, -out, 0, kind, color, edge, 1.0)
    for t0, t1, y, out, kind, color, edge in bdecks:
        b += [slab(t0, t1, main, main + out, y - .17, y, edge)] + grid(((t1 - .05, main + out - .06), (t0 + .05, main + out - .06)), 0, t1 - t0 - .1, y, .95, kind, color)
        b += [slab(t, t + .05, main, main + out - .1, y + v, y + v + .06, color) for t in (t0 + .03, t1 - .08) for v in (.4, .85)]
    if back_wall:
        b.append(on(line, 0, ww, foot[0] if foot else 0, eave - .02, back_wall, out=.034))
    cut = [(-1, w + 2, main + .02, D + 2, .05)] if not tails else []
    for t0, t1, d1, h in tails:
        b += [wedge(t0, t1, main - .1, d1, h - .3 if not tail_wall else 0, eave, h, tail_wall or wall), sheet(t0, t1, main - .2, d1, eave + .18, h + .04, roof, over=.0, thick=.13), slab(t0 - .15, t1 + .2, d1, d1 + .25, h + .0, h + .16, roof)]
        cut += [q for q in ((-1, t0, main + .02, D + 2, .05) if t0 > .3 else None, (t0 if t0 > .3 else -1, t1, main + .02, d1 + .02, h - .25), (t1, w + 2, main + .02, D + 2, .05), (-1, t1, d1 + .02, D + 2, .05) if d1 < D - .1 else None) if q]
        if tail_wall:
            b += [on(((t1, d1), (t0, d1)), 0, t1 - t0, 0, h - .3, tail_wall, out=.03), on(((t1, main), (t1, d1)), 0, d1 - main, 0, h - .3, tail_wall, out=.03)]
        for t, wide, sill, high in more.pop("rear", ()):
            b += window_on(((t1, d1 + .02), (t0, d1 + .02)), t1 - t, wide, sill, sill + high, backs or frame)
    if ww < w:
        cut.append((ww, w + 2, -1, main + .02, .05))
    b += free_side(ww + .03, main, [(s, wide, y0, y1 - y0) for s, wide, y0, y1 in free], frame)
    if low:
        cut = list(low)
    put(way, name, what, anchor, w, D, colors(wall, roof, frame, foot[1] if foot else "#a59a8c", chimney=more.pop("chimney", "#a8583c"), **({"side": more.pop("side_color")} if "side_color" in more else {})), eave - .04, [flat([.1, ww - .1, .1, main - .1], roof, eave)], b + decor, low=cut,
        ground=foot, chimneys=chimneys, outer=(), over=.05, **(dict(walls=pattern) if pattern else {}), **more)


def entries(h):
    out = []
    street = streets(out, DATES)
    wisniowa_east(street)
    wisniowa_far(street)
    between_streets(street)
    terraces(street)
    rajgrodzka(street)

    for e in unlined(out):                                                    # the side walls seen in another colour than the front
        c, facades = e["params"]["colors"], e["params"]["facades"]
        if c.get("side", c["wall"]) != c["wall"]:
            for k in SIDES.get(e["target"].rsplit("-", 1)[1], ("left", "right")):
                facades[k] = dict(facades.get(k) or {}, plain=True, color=c["side"])
    return out


def wisniowa_east(street):
    """The even numbers, from the south-eastern end."""
    old, wi = street("ulica Wiśniowa", "2012-07"), street("ulica Wiśniowa")
    red, oak, choc = "#a85240", "#8a5a34", "#4f3228"
    # 2
    white, tile, rosy = "#e8e4dc", "#7a4a3a", "#8a6054"
    t2, low = tent(9.1, 10.3, (5.2, 9.6), (7.05, 7.2), "#ddd0b4", tile, "#5a3a2c", front=1.2, out=2.2, over=(.85, .85), verge="#8a4a3a")
    b = t2 + [slab(0, 5.0, 0, 1.25, 0, 5.85, white), slab(-.05, 5.05, -.04, 1.2, 5.8, 5.95, "#7a4a3a")] + rubble(((0, 0), (5, 0)), 0, 5.0, 0, 2.05, "#d8cdbd", (rosy, "#7f564a", "#96695b"), size=.5, out=.02) + rubble(((5, 1.2), (9.1, 1.2)), .02, 4.1, 0, 2.05, "#d8cdbd", (rosy, "#7f564a", "#96695b"), size=.5, out=.02)
    b += windows([(2.4, 3.6, 3.3, 4.7, 3)], oak) + windows([(2.35, 3.2, .75, 1.85, 3)], "#4a3428") + windows([(2.3, 3.0, 6.45, 7.35, 3), (7.0, 1.9, 5.95, 7.3, 2), (7.0, 2.2, 3.1, 4.7, 2)], oak, 1.2) + deck(5.05, 9.9, 5.6, -.4, 1.2, "iron", "#8a4a3a", white, .95) + dish(5.0, -.35, 7.4, .5)
    b += [slab(4.95, 5.25, -.85, 1.2, 8.75, 9.35, "#4a3024"), *(slab(t, t + .16, -.9, 1.2, 6.55, 6.75, "#4a3024") for t in (-.5, 9.4))]
    b += [sheet(-1.3, 2.6, 3.4, 5.2, 7.45, 8.85, tile, over=0), sheet(-1.3, 2.6, 5.2, 7.0, 8.85, 7.45, tile, over=0), face(left(10.3), [(3.4, 7.0), (6.8, 7.0), (6.8, 7.5), (5.1, 8.8), (3.4, 7.5)], "#ddd0b4", out=.06)] + window_on(left(10.3), 5.1, 1.0, 5.6, 7.4, oak, out=.1)
    b += [slab(-1.2, 0, 3.4, 6.8, 5.05, 5.2, "#5a3a2c"), slab(-2.6, 0, 3.0, 7.4, 2.5, 2.65, "#6d4438")] + [on(((-1.15, 6.8), (-1.15, 3.4)), 3.4 * k / 16, 3.4 * k / 16 + .03, 5.2, 6.15, "#4a3024") for k in range(17)] + [on(((-1.15, 6.8), (-1.15, 3.4)), 0, 3.4, y, y + .06, "#4a3024", out=.04, near=.02) for y in (5.3, 6.12)] + posts((-2.5,), 3.1, 2.5, "#4a3024", .15) + posts((-2.5,), 7.0, 2.5, "#4a3024", .15)
    b += [slab(-2.6 + .3 * k, -2.3 + .3 * k, 2.2, 3.0, 0, 2.6 * (k + 1) / 9, "#a5988a") for k in range(8)] + pots(-2.3, -.6, 3.2, 2.65, 3, "#c84038") + tree(7.0, -2.2, 3.2, 1.3, 5.2, ("#6d9440", "#7aa04a", "#5f8636"))
    b += thujas(10.4, 12.6, -1.6, 6.6, 2, ("#4f8030", "#5a8a38"), 1.5) + pots(.2, 4.6, -.5, .0, 5, "#c03a3a") + [shrub(1.4 * k + .8, -1.8, .9, .8, ("#7a4a5a", "#5a7a34")[k % 2]) for k in range(4)] + lane((-2.4, -3.6), (13.0, -3.6), "pales", "#6d3f36", None, ("#b0a89c", .12), 1.3, 2.6)
    old("439609877", "Biały dom z występem i drewnianym poddaszem, ul. Wiśniowa 2", "a house under one wide gable with a deep soffit of dark brown boards: before it stands a white two-storey bay on a foot of rosy flagstones, with a window in three over the whole width, its flat top a terrace; at the right a balcony with brown iron; on the left side a second little gable over a balcony; a low range behind, dusty-red pales along the pavement.",
        [22.9646334, 53.8482690], 9.1, 14.0, colors("#ddd0b4", tile, oak, rosy, chimney="#8a4a3a", side="#d5cfc4"), low, [flat([.5, 8.6, 1.7, 9.9], tile, low + .05)], b, party=False, low=[(-1, 5.02, -1, 1.2, .05), (5.02, 12, -1, 1.2, .05), (-1, 12, 10.32, 15, 5.2)], chimneys=[(6.4, 6.2, 10.4)],
        outer=[(3.0, 1.2, 3.4, 1.3, oak), (6.4, 1.2, 3.4, 1.3, oak)], rear=[(2.4, 1.6, 3.0, 1.3, oak), (6.4, 1.6, 3.0, 1.3, oak)], facades=dict(left=holes((2.0, 1.2, 3.3, 1.3, oak), (7.6, 1.6, 2.7, 1.9, oak))), seen="the front and the left side", over=.05)
    # 4
    pink, rust, foot = "#dfb0a6", "#a5583c", "#a03c34"
    b = saddle(0, 3.7, 1.4, 5.1, 8.3, 7.1, 10.35, 8.2, 6.6, pink, rust, .5, (.9, 0)) + windows([(5.7, 1.2, 5.75, 7.2, 2), (7.75, 1.25, 5.75, 7.2, 2), (6.7, 1.75, 3.2, 4.65, 3), (7.7, 1.2, .95, 1.95, 2), (6.2, .7, .95, 1.95, 1)], choc) + windows([(1.9, 1.6, 2.7, 4.6, 2)], choc, 1.4)
    b += [slab(6.75, 7.05, -.06, 0, .7 + .22 * k, .82 + .22 * k, foot) for k in range(6)] + [slab(-1.6, 3.7, -.1, 1.4, 2.3, 2.5, foot), slab(-1.6, 3.7, -.1, .1, 4.75, 5.1, WHITE), *(slab(t, t + .3, -.1, .15, 2.5, 4.8, WHITE) for t in (-1.6, .9, 3.35)), slab(-1.6, 3.7, .1, 1.4, 4.95, 5.1, WHITE)] + pots(-1.5, .8, -.15, 2.5, 4, "#d03a2c", "#d8483a") + pots(1.2, 3.3, -.15, 2.5, 3, "#d03a2c", "#d8483a") + [sheet(-1.8, 3.72, -.5, 1.4, 5.1, 6.55, rust, over=0)]
    G = left(9.4)
    b += [slab(-1.4, 0, 3.6, 6.6, 5.18, 5.35, foot)] + [on(((-1.35, 6.6), (-1.35, 3.6)), 3.0 * k / 14, 3.0 * k / 14 + .03, 5.35, 6.3, "#7a3a30") for k in range(15)] + [on(((-1.35, 6.6), (-1.35, 3.6)), 0, 3.0, 6.25, 6.32, "#7a3a30", out=.03, near=.01)] + window_on(G, 4.2, 2.0, 5.4, 7.4, choc) + window_on(G, 2.0, .8, 6.6, 7.4, choc, across=1) + window_on(G, 4.6, .7, 8.1, 9.2, choc, across=1)
    b += spruce(2.0, -2.4, 3.6, 6.2, "#7f9aa0") + spruce(9.9, -2.4, 3.8, 5.6, "#6d8c98") + tree(4.0, -3.4, 2.8, 1.2, 4.0, ("#6d9440", "#7aa04a", "#5f8636")) + pots(4.6, 8.4, -1.6, 0, 6, "#c84038", "#c0b8b0") + [slab(4.4, 8.6, -2.0, -1.2, 0, .5, "#8a9a5a", shape="bush", top="#c8584a")] + clump(11.2, -1.4, 1.7, 2.2, "#7a9a3c", "#8aaa44")
    b += lane((-5.0, -4.4), (12.6, -4.4), "iron", "#8a4a40", None, (foot, .5), 1.55, 2.95) + [slab(-5 + .5 * k + .1, -5 + .5 * k + .4, -4.44, -4.36, 1.15, 1.2, "#8a4a40") for k in range(35)]
    old("439610438", "Różowy dom z czerwonym cokołem i srebrnymi świerkami, ul. Wiśniowa 4", "a rose-pink house on a brick-red foot: at the right a plain two-storey bay under a low roof, at the left a wing set back under a steep roof of rusty red sheet, its white loggia on square pillars full of red pelargoniums; a balcony in the left gable; two blue spruces, a bed of red and white flowers, plum-red iron with rings on a red wall.",
        [22.9644209, 53.8483575], 9.7, 9.4, colors(pink, rust, choc, foot, chimney="#8a4a3a", side="#c98a82"), 8.1, [par(3.7, 9.7, 0, 9.4, 8.15, 10.55, rust, pink, (0, .35))], b, party=False, low=[(-1, 3.68, -1, 1.4, .05), (-1, 3.68, 1.4, 8.32, 6.6)], ground=(2.45, foot), chimneys=[(4.9, 3.4, 11.0)], outer=[(4.0, 1.0, 5.6, 1.3, choc), (4.0, 1.0, 3.0, 1.3, choc)],
        rear=[(5.6, 1.5, 5.6, 1.4, choc), (5.6, 1.5, 3.0, 1.4, choc), (2.0, 1.5, 3.0, 1.4, choc)], seen="the front and the left side", over=.4)
    # 6
    cream, bark, timb, brick6 = "#e8e2cc", "#2f2623", "#5a4030", "#c8ae88"
    t6, low = tent(8.7, 10.6, (3.95, 9.6), (6.85, 6.75), cream, "#8a5a48", bark, out=1.85, over=(1.0, .95), verge="#8a6a54", low=6.3)
    b = t6 + [face(((0, 0), (30, 0)), [(.3, 6.6), (8.4, 6.6), (8.4, 6.95), (3.95, 9.45), (.3, 7.05)], bark, out=.02, pattern="timber_upright")] + windows([(3.85, .9, 7.1, 7.85, 1)], choc, -.02) + windows([(1.95, 1.45, 4.1, 5.35, 2), (5.1, 2.2, 3.3, 5.35, 3), (5.35, 1.75, 1.15, 2.5, 2)], choc)
    b += [slab(0, 8.7, 0, 1.2, 0, 6.6, cream), slab(0, 8.7, -.02, 0, 0, 2.85, brick6, pattern="brick")] + [slab(a, a + .47, -.05, 0, 2.95, 6.55, "#d5cdb8", pattern="brick") for a in (0, 8.23)] + [slab(.4, 8.4, -1.6, 0, 2.85, 3.0, "#e0d8c4"), slab(.35, 8.45, -1.66, -1.6, 2.78, 3.05, timb)] + crossed(.45, 8.35, -1.58, 3.05, 4.05, 6, timb) + [slab(t, t + .08, -1.5, 0, y, y + .1, timb) for t in (.42, 8.3) for y in (3.4, 3.95)] + [slab(t, t + .1, -1.6, -1.5, 4.05, 4.2, timb) for t in (.4, 3.0, 5.7, 8.3)]
    b += pots(3.2, 7.6, -1.75, 3.1, 4, "#e0d0c4", "#c86a5a") + [dict(slab(t, t + .16, -1.5, 0, 6.0, 7.4, timb), shape="loft", axis="d", ends_m=[[t, t + .16, 6.9, 7.1], [t, t + .16, 5.3, 5.5]]) for t in (.3, 8.25)] + [slab(3.85, 4.05, -1.8, 0, 9.05, 9.3, timb), face(((0, -1.86), (30, -1.86)), [(2.7, 8.75), (5.2, 8.75), (3.95, 9.55)], "#c0a888", out=.08, pattern="timber_upright")]
    b += [slab(-3.9, -.2, -1.2, 3.4, 2.75, 2.95, "#3f302a"), *posts((-3.8, -.45), -1.1, 2.75, "#3f302a", .18), *posts((-3.8, -.45), 3.1, 2.75, "#3f302a", .18)] + thujas(1.9, 7.2, -1.3, 2.6, 3, ("#5a9038", "#64983e"), 1.1) + thujas(9.2, 15.4, -1.5, 2.5, 5, ("#5a9038", "#6d9a3c"), 1.6) + leaves(-.9, .6, 1.6, 3.0, -1.3)
    b += lane((-5.0, -3.5), (13.8, -3.5), "pales", "#4a3a34", red, (red, .4), 1.6, 3.1, "#a8604c") + tree(3.7, -4.6, 2.2, .6, 2.6, ("#7aa050", "#c85a3c", "#6d9444"))
    old("439610444", "Dom jak alpejska chata, z balkonem w krzyże, ul. Wiśniowa 6", "a house in the alpine manner: a wide gable of black-stained boards under a very deep roof on carved brackets, its peak closed with pale boards, below it cream walls and a balcony over the whole front with a balustrade of crossed timbers; the ground floor and the corners in pale brick, at the left a dark pergola; a low range behind; clipped thujas, brown pales between brick piers.",
        [22.9641746, 53.8484559], 8.7, 14.9, colors(cream, "#8a5a48", choc, brick6, chimney="#b5a58c"), low, [flat([.5, 8.2, .5, 10.2], "#8a5a48", low + .05)], b, party=False, low=[(-1, 10, 10.62, 16, 5.6)], chimneys=[(5.4, 5.6, 10.2)], outer=[(3.0, 1.2, 3.6, 1.3, choc), (7.0, 1.2, 3.6, 1.3, choc)], rear=[(2.4, 1.6, 3.4, 1.4, choc), (6.2, 1.6, 3.4, 1.4, choc)], over=.05)
    # 8
    butter, peach, worn = "#e4d5b2", "#d8a48c", "#8a5a42"
    k = (11.3 - 5.6) / 4.8
    b = windows([(6.2, 1.35, 3.0, 4.35, 2), (6.2, 1.45, 1.25, 1.85, 2)], choc) + windows([(2.8, 2.1, 2.7, 4.5, 3)], choc, 1.5) + [slab(-.02, 4.3, 0, 1.5, 2.25, 2.45, "#a59a8c"), slab(0, .22, .02, .22, 0, 5.4, butter)] + fins(.25, 4.2, .08, 2.45, .95, "iron", "#5a4038") + pots(.3, 4.2, -.02, 3.1, 7, "#d03a2c", "#e04a3a") + dish(1.4, -.1, 4.05, .42)
    b += [sheet(a, a + g, d0, min(4.7, d0 + g1), 5.6 + k * d0 + .06, 5.6 + k * min(4.7, d0 + g1) + .06, ("#a88a68", "#b08e6a", "#b5703f", "#9a7a5c")[j % 4], over=0, thick=.13)
          for j in range(30) for a, g, d0, g1 in [(-.3 + .31 * j, .2 + .05 * (j % 3), -.2 + (j * 1.7) % 3.7, .7 + (j * 1.3) % 2.1)]]
    b += tree(1.6, -3.2, 3.2, 1.0, 4.2, ("#6d9440", "#7aa04a", "#5f8636")) + thujas(-2.8, -2.7, -1.4, 5.4, 1, ("#6d9a3a",), 1.7) + hedge(-2.6, 10.6, -4.35, 1.1, 0, 1.75, ("#5f8a3c", "#547c34", "#6a9444"))
    b += lane((-6.6, -4.6), (10.8, -4.6), "pales", "#8a4a3a", "#e0d4c0", ("#b5a898", .2), 1.45, 3.45, "#8a4a3c")
    b += free_side(8.95, 9.6, [(3.4, 1.1, 3.0, 1.3), (4.3, 1.1, 6.2, 1.3)], choc)
    old("439610442", "Kremowy dom pod stromym łatanym dachem, ul. Wiśniowa 8", "a small cream house under a steep roof along the street whose red paint has come off the sheet in long patches; at the left a yellow loggia with red pelargoniums over the whole rail and a satellite dish, at the right a plain bay on a peach foot; a hedge overgrows the rusty-red pales between white piers.",
        [22.9639570, 53.8485522], 10.1, 9.6, colors(butter, worn, choc, peach, chimney="#8a4a3a"), 5.5, [par(0, 8.95, 0, 9.6, 5.6, 11.25, worn, butter, (.35, .35))], b, party=False, low=[(-1, 4.28, -1, 1.5, .05), (8.92, 12, 7.7, 10, 4.6)], ground=(2.2, peach), chimneys=[(5.6, 5.4, 12.0)], outer=(), rear=[(2.4, 1.4, 3.0, 1.3, choc), (6.4, 1.4, 3.0, 1.3, choc)], over=.4)
    wisniowa_middle(wi, red, oak, choc)


def wisniowa_middle(wi, red, oak, choc):
    """From no. 18 to the crossing with Jana Pawła II."""
    snow, dusk, umber, mortar = "#ebe9e4", "#8a7068", "#7d5a4c", "#e0d8cc"
    # 18
    b = [slab(0, 4.75, .0, 1.2, 0, 6.0, snow), body([(0, 6.0), (4.75, 6.0), (4.75, 7.0), (2.3, 9.75), (0, 7.2)], 0, 10.2, snow)] + [pitch(-.85, 6.2, 2.3, 9.85, -.95, 10.7, dusk), pitch(2.3, 9.85, 5.5, 6.2, -.95, 10.7, dusk), pitch(-.8, 6.18, 2.3, 9.78, -.9, .02, "#5a3a2c", .045), pitch(2.3, 9.78, 5.45, 6.18, -.9, .02, "#5a3a2c", .045), pitch(-.85, 6.07, 2.3, 9.72, -1.0, -.95, "#a58a7c", .27), pitch(2.3, 9.72, 5.5, 6.07, -1.0, -.95, "#a58a7c", .27)]
    b += saddle(4.75, 9.5, .02, 5.6, 10.3, 7.0, 9.25, 7.4, 6.0, snow, dusk, .5, (0, .3)) + windows([(2.55, 1.6, 5.85, 7.35, 2), (2.6, 2.2, 3.4, 4.85, 2), (2.6, 2.2, 1.15, 2.3, 2), (6.6, 1.9, 3.0, 4.95, 2), (6.4, 1.3, 1.1, 2.1, 2)], oak)
    b += deck(.1, 4.6, 5.75, -.8, 0, "boards", "#6d4436", snow, .95) + deck(4.75, 9.3, 2.85, -1.1, 0, "boards", "#6d4436", snow, .95) + rubble(((0, 0), (4.4, 0)), 0, 4.4, 0, 2.6, mortar, (umber, "#6d4c40", "#8a6858"), size=.6, out=.02) + rubble(((4.4, 0), (9.5, 0)), 0, 5.1, 0, 2.6, mortar, (umber, "#6d4c40", "#8a6858"), size=.6, out=.02) + [slab(4.35, 4.5, -.12, -.01, 0, 6.0, "#5a3a2c")]
    b += windows([(2.6, 2.2, 1.15, 2.3, 2), (6.4, 1.3, 1.1, 2.1, 2)], oak, -.03) + tree(.9, -2.0, 2.7, .2, 5.7, ("#8a9438", "#a08a3c", "#7a8c38")) + clump(-3.6, -1.6, 3.6, 3.6, "#7a9c34", "#8aac40") + tree(8.4, -4.6, 6.0, 1.7, 6.4, ("#5f8038", "#6d8c3c", "#547434")) + thujas(4.6, 7.4, -2.0, 1.7, 2, ("#5a8a3c",), .8)
    b += lane((-5.6, -4.9), (11.0, -4.9), "iron", "#2f3034", "#c8a88c", ("#a8a298", .2), 1.45, 3.3, "#8a8078")
    wi("439609568", "Biały dom z ostrym szczytem na brązowych kamieniach, ul. Wiśniowa 18", "a white house whose left part stands under a steep gable of its own: in the peak a balcony of dark planks, below a window and a foot of brown stones laid in white mortar; the plain part beside it has a second balcony of planks and is mostly behind a big street tree, so its upper openings are a guess; a golden column of thuja, black iron between piers of sandy brick.",
       [22.9623215, 53.8492378], 9.5, 10.7, colors(snow, dusk, oak, umber, chimney="#b5644c", side="#dedbd4"), 6.0, [flat([.4, 9.1, .6, 9.9], dusk, 6.05)], b, party=False, low=[(-1, 12, 10.32, 12, 3.0)], chimneys=[(7.0, 6.6, 10.4)], outer=[(3.0, 1.2, 3.4, 1.3, oak), (6.6, 1.2, 3.4, 1.3, oak)], rear=[(2.4, 1.6, 3.4, 1.4, oak), (6.6, 1.6, 3.4, 1.4, oak)],
       facades=dict(left=holes((3.0, 1.0, 3.4, 1.3, oak), (6.6, 1.0, 3.4, 1.3, oak))), seen="the left half of the front and a slant of the left side", over=.05)
    # 20
    pale, taupe, plum = "#eae7df", "#8f8574", "#6d5560"
    b, low = forked(0, 10.6, 8.8, 5.0, 1.0, (4.25, 9.3), (7.25, 6.35), pale, taupe, "#4f3a34", out=.95, behind=1.3, over=(.75, 1.2), verge="#8f8068")
    b += [face(((0, -1.0), (30, -1.0)), [(2.6, 8.5), (5.9, 8.5), (4.25, 9.3)], plum, out=.06, pattern="timber_upright")] + windows([(3.4, 1.4, 6.0, 7.35, 2), (3.5, 1.4, 3.35, 4.75, 2)], choc) + windows([(6.6, 1.9, 5.4, 7.0, 2), (6.8, 1.6, 2.65, 4.7, 2), (7.1, 1.25, .85, 1.95, 2)], choc, 1.0) + gate(2.95, 2.6, 2.1, "#7a4a34", pattern="timber")
    b += [slab(1.0, 1.65, -.03, 0, 0, 2.2, red, pattern="brick"), slab(4.25, 5.0, -.03, 0, 0, 2.2, red, pattern="brick")] + deck(5.05, 11.2, 5.35, -.3, 1.0, "iron", "#4a3a34", "#b0a89c", 1.0) + deck(5.05, 11.2, 2.6, -.3, 1.0, "iron", "#4a3a34", "#b0a89c", 1.0) + dish(5.2, -.2, 6.9, .42) + [slab(-.02, .1, -.1, 0, 0, 7.0, "#6d5040")]
    b += leaves(.7, 5.0, 2.15, 2.95, -.15, ("#6d9a34", "#7aa83c", "#5f8a30")) + leaves(4.7, 6.0, .2, 6.6, -.35, ("#6d9a34", "#7aa83c", "#5f8a30")) + leaves(6.0, 7.0, 5.0, 6.3, -.35, ("#6d9a34", "#7aa83c")) + leaves(8.2, 10.0, .3, 6.7, -.45, ("#4a7a34", "#5a8a3c", "#d86a48", "#4f8038")) + pots(.4, 1.3, -.9, 0, 2, "#d0483a", "#d0483a")
    b += [shrub(-4.2, -1.6, 2.4, 2.5, "#7aa838", "#8ab844"), shrub(-3.4, .8, 2.2, 2.3, "#7aa838", "#8ab844")] + clump(-6.0, -2.6, 2.6, 2.2, "#5a8038", "#6d9440") + clump(13.2, -1.6, 2.8, 2.2, "#5a7a38", "#6d8c44") + lane((-6.2, -5.0), (14.4, -5.0), "iron", "#2f3034", "#a8583c", ("#a8583c", .15), 1.5, 2.95, "#8a4a38", wide=.55)
    wi("439610453", "Biały dom w dzikim winie i milinie, ul. Wiśniowa 20", "a white house under one broad low gable with a tip of plum-coloured boards: the left bay stands forward over a garage framed in red brick, the right one holds two balconies with patterned iron; a vine climbs the corner between them and a trumpet creeper with orange flowers the outer one; black iron between big brick piers. The estate agent's board on the fence is left out.",
       [22.9620982, 53.8493321], 10.6, 12.7, colors(pale, taupe, choc, "#c0b8ac", chimney="#a8583c"), low, [flat([.4, 10.2, 1.4, 8.4], taupe, low + .05)], b, party=False, low=[(5.0, 13, -1, 1.0, .05), (4.9, 13, 8.82, 10.2, 5.8), (4.9, 13, 10.2, 14, 4.9)], outer=[(4.0, 1.2, 3.4, 1.3, choc), (7.0, 1.2, 3.4, 1.3, choc)], rear=[(2.4, 1.6, 3.4, 1.4, choc)],
       facades=dict(left=holes((3.0, .9, 3.4, 1.2, choc), (6.0, .9, 3.4, 1.2, choc))), over=.05)
    # 22
    ash, wine, bars = "#b8b2a8", "#6d3a34", "#c5bdb0"
    b, low = tent(11.0, 10.0, (6.55, 11.0), (8.55, 8.5), ash, wine, "#5f3a34", out=1.05, at=2.0, over=(.95, .9))
    b += windows([(5.45, .6, 9.2, 9.95, 1), (7.25, .7, 9.2, 9.95, 1), (4.6, 1.6, 5.9, 7.25, 2), (8.45, 2.7, 5.35, 7.25, 3), (4.4, 1.4, 3.1, 4.5, 2), (8.9, 1.9, 2.4, 4.4, 2)], "#6d4038") + gate(8.6, 2.5, 2.0, "#7a2f2c")
    for y in (5.25, 2.3):
        b += [slab(1.7, 10.9, -1.0, 0, y - .2, y, "#8a7468")] + fins(1.8, 10.8, -.95, y, 1.0, "iron", bars, ends=.9) + [slab(1.8 + .5 * j, 1.8 + .5 * j + .18, -1.0, -.98, y + .45, y + .5, bars) for j in range(18)]
    b += [slab(t, t + .16, -.95, 0, 9.0 - .0 * t, 9.2, "#5f3a34") for t in (3.4, 9.4)] + dish(6.4, -.05, 8.7, .4) + [slab(6.35, 6.4, -.04, 0, 5.3, 8.3, "#5a5650")] + [slab(.0, 2.0, 3.85, 6.7, 0, 4.7, ash), sheet(-.1, 2.0, 3.6, 6.9, 4.75, 6.25, wine, axis="t", over=.15), slab(.5, 1.5, 3.78, 3.85, 1.35, 3.5, "#5a2f2a")] + [slab(.4, 1.6, 3.8 - .3 * (j + 1), 3.8 - .3 * j, 0, 1.3 * (5 - j) / 5, "#a5583f") for j in range(5)]
    b += tree(5.6, -2.0, 3.0, .8, 4.8, ("#7a9a3c", "#6d8c38", "#5f7f34")) + tree(12.4, -2.2, 3.6, .8, 5.6, ("#6d9440", "#5f8438", "#7aa048")) + clump(1.8, -2.4, 3.0, 2.0, "#8a9a38", "#6d8a34") + clump(9.4, -2.0, 2.2, 2.6, "#6d9440") + [slab(-3.4 + .75 * j, -2.7 + .75 * j, 5.0, 5.8, 0, 2.8 + .2 * (j % 2), "#4f8034", shape="bush", top="#5a8c3c") for j in range(4)]
    b += lane((-5.2, -4.9), (4.0, -4.9), "iron", "#8a4a3a", red, (red, .3), 1.45, 2.95, "#9a5040", wide=.55) + lane((7.2, -4.9), (13.4, -4.9), "iron", "#8a4a3a", red, (red, .3), 1.45, 3.1, "#9a5040", wide=.55) + [on(((4.2, -4.7), (4.2, -2.4)), .16 * j, .16 * j + .03, .1, 1.5, "#8a4a3a") for j in range(14)]
    wi("439609711", "Szary dom z dwoma długimi balkonami, ul. Wiśniowa 22", "a tall grey-beige house of three storeys under one gable of wine-red sheet with a boarded soffit: two balconies with pale bent bars run over the whole front, two little windows sit in the peak, a wine-red garage door stands below; a porch with its own sloping roof and brick steps at the left; fruit trees in the garden, rust-red iron between brick piers.",
       [22.9618612, 53.8494315], 11.0, 11.6, colors(ash, wine, "#6d4038", "#9a948a", chimney="#a8583c"), low, [flat([2.4, 10.6, .5, 9.6], wine, low + .05)], b, party=False, low=[(-1, 1.98, -1, 13, .05), (1.98, 13, 10.02, 13, 2.3)], outer=[(3.4, 1.2, 3.2, 1.3), (6.8, 1.2, 3.2, 1.3), (3.4, 1.2, 5.9, 1.3)], rear=[(4.6, 1.6, 3.2, 1.4), (8.4, 1.6, 3.2, 1.4), (4.6, 1.6, 5.9, 1.4), (8.4, 1.6, 5.9, 1.4)], over=.05)
    # 24
    vanilla, block, greyt = "#e9e0ca", "#e0ddd6", "#8a8580"
    b = [body([(2.7, 5.6), (7.5, 5.6), (7.5, 7.5), (5.1, 10.0), (2.7, 7.5)], 0, 4.8, vanilla), pitch(2.0, 6.9, 5.1, 10.1, -1.0, 4.9, greyt), pitch(5.1, 10.1, 8.0, 7.1, -1.0, 4.9, greyt), pitch(2.0, 6.78, 5.1, 9.98, -1.05, -1.0, "#a59a8c", .27), pitch(5.1, 9.98, 8.0, 6.98, -1.05, -1.0, "#a59a8c", .27)]
    b += windows([(5.1, .85, 8.45, 9.2, 1), (3.9, 2.5, 5.7, 7.3, 3), (6.7, 1.0, 5.9, 7.2, 1), (2.1, 2.0, 3.0, 5.0, 2), (6.1, 1.4, 3.6, 4.95, 2), (2.0, 1.5, 1.1, 2.3, 2), (6.1, 1.4, 1.1, 2.3, 2)], choc) + deck(1.4, 6.0, 5.55, -1.0, 0, "iron", "#3a3a3c", vanilla, .95) + deck(1.0, 5.4, 2.85, -1.0, 0, "iron", "#3a3a3c", vanilla, .95)
    for line, s in ((side(9.2, 9.5), 4.7), (left(9.5), 4.8)):                 # the gable walls above the ceiling were left in white blocks
        b += [face(line, [(.05, 5.75), (9.45, 5.75), (s, 10.75)], block, out=.03, pattern="brick"), on(line, -.1, 9.6, 5.62, 5.75, greyt, out=.12)] + window_on(line, s, .8, 8.2, 9.1, choc, across=1, out=.08) + window_on(line, s + .5, 1.0, 6.1, 7.4, choc, out=.08) + window_on(line, s + .6, .9, 3.2, 4.5, choc, across=1, out=.05)
    b += thujas(-3.4, -.6, -1.4, 4.6, 3, ("#6d9a38", "#5a8a34"), 1.3) + thujas(12.2, 13.4, 1.0, 4.2, 2, ("#5a8a3c",), 1.3) + thujas(12.6, 13.8, 4.4, 4.4, 2, ("#5a8a3c",), 1.3) + clump(9.4, -1.8, 2.4, 3.0, "#7a9a4c", "#8aa858") + tree(6.4, -5.4, 5.4, 1.7, 6.0, ("#5f8038", "#6d8c3c", "#547434")) + clump(1.2, -2.4, 1.2, .8, "#6d9a4c", "#e0d8dc")
    b += lane((-1.6, -4.7), (9.0, -4.7), "iron", "#26272b", "#8a4a40", ("#8a4a40", .35), 1.5, 3.5, "#5a4440", wide=.5) + lane((11.6, -4.7), (14.8, -4.7), "iron", "#26272b", "#8a4a40", ("#8a4a40", .35), 1.5, 3.2, "#5a4440", wide=.5)
    wi("439610164", "Waniliowy dom z nieotynkowanymi szczytami, ul. Wiśniowa 24", "a vanilla house under a steep roof of grey-brown tile-sheet with a pointed gable of its own over the front; both side gables above the last ceiling were left in bare white blocks; dark brown windows, two balconies with black iron, the panelled front half hidden by a street tree; black iron between dark brick piers, a row of thujas along the drive.",
       [22.9615959, 53.8495417], 9.2, 12.5, colors(vanilla, greyt, choc, "#d8cfb8", chimney="#b5563c"), 5.75, [par(0, 9.2, 0, 9.5, 5.85, 10.85, greyt, block, (.35, .35))], b, party=False, low=[(-1, 12, 9.52, 14, 4.8)], chimneys=[(5.0, 5.2, 11.5)], outer=(), rear=[(2.4, 1.6, 3.2, 1.3, choc), (6.6, 1.6, 3.2, 1.3, choc)], seen="the front and both sides", over=.4)
    # 24A and its other half
    def twin(way, name, what, anchor, mirror, front, wing, roof, frame, iron, side_, decor, *, foot="#a59a8c", bay=None, cover=True, **more):
        """Half of a pair under one wide gable that runs back from the street, with a lower wing beside it under a crossed roof and a dormer."""
        t = 4.3
        b = [body([(0, 6.4), (t, 6.4), (t, 8.1), (0, 10.8)], 0, 14.4, front), pitch(0, 10.9, 4.85, 7.75, -1.3, 14.8, roof), pitch(0, 10.83, 4.8, 7.72, -1.27, 0, "#4a3228", .045), pitch(0, 10.78, 4.85, 7.63, -1.36, -1.3, roof, .27)]
        b += [slab(-.02, .12, -1.3, 14.8, 10.9, 11.05, roof)] + saddle(t, 8.0, .7, 6.0, 12.0, 7.0, 10.5, 6.4, 5.8, wing, roof, .7, (0, .35)) + [body([(5.2, 5.8), (7.4, 5.8), (7.4, 8.1), (6.3, 9.0), (5.2, 8.1)], .0, 3.6, wing), pitch(4.8, 7.85, 6.3, 9.1, -.5, 3.9, roof), pitch(6.3, 9.1, 7.8, 7.85, -.5, 3.9, roof), pitch(4.8, 7.73, 6.3, 8.98, -.55, -.5, roof, .27), pitch(6.3, 8.98, 7.8, 7.73, -.55, -.5, roof, .27)]
        b += [slab(t, 8.0, 0, .72, 0, 5.85, wing)] + windows([(1.75, 1.8, 6.05, 7.9, 3), (1.15, .75, 3.95, 5.3, 1), (2.45, .75, 3.95, 5.3, 1), (.95, .6, 1.2, 2.3, 1), (2.4, .8, 1.2, 2.3, 1), (6.3, 1.6, 3.0, 5.2, 2), (4.75, .7, 3.95, 5.2, 1), (6.3, 1.05, 6.55, 7.85, 2)], frame)
        b += [slab(.0, 4.6, -1.4, 0, 5.65, 5.85, "#8a6a58")] + fins(.05, 4.5, -1.32, 5.85, 1.0, "iron", iron, ends=1.2) + [slab(4.25, 4.35, -.1, 0, 0, 7.6, "#5a4038")]
        if cover:
            b += [slab(2.4, 8.3, -1.6, 0, 2.75, 2.95, "#b5a088")] + fins(2.5, 8.2, -1.52, 2.95, 1.0, "iron", iron, ends=1.4) + posts((7.5, 2.5), -1.55, 2.75, front, .36)
        b += free_side(8.12, 12.0, [(2.6, .8, 3.8, 1.2), (4.6, .8, 3.8, 1.2), (2.6, .8, 1.2, 1.1), (4.6, .8, 1.2, 1.1), (5.0, .9, 6.4, 1.3)], frame)
        wi(way, name, what, anchor, 8.1, 17.8, colors(front, roof, frame, foot, chimney="#a8583c", side=side_), 6.4, [flat([.3, 4.0, .4, 14.0], roof, 6.45)], b + decor, mirror=mirror, low=[(t, 10, -1, .7, .05), (t, 10, .7, 12.02, 5.8), (6.05, 10, 12.02, 14.4, .05), (t, 6.05, 12.02, 14.4, 5.4), (-1, 10, 14.42, 19, 4.6)], outer=(), over=.05, **more)
    honey, redt, milk, winet = "#e2cb98", "#b8483c", "#ece6da", "#7a4640"
    b = [slab(4.35, 8.0, -.03, 0, 0, 2.75, "#d8bc84")] + dish(.8, -1.1, 8.9, .5) + dish(2.9, -1.1, 8.7, .32) + pots(1.0, 4.2, -1.45, 6.2, 5, "#c04a5a", "#5a8a40") + [slab(1.0, 4.3, -1.42, -1.36, 5.9, 6.75, "#3a3a3a")] + clump(-.4, -3.4, 3.4, 2.0, "#8aa838", "#9ab844") + clump(4.2, -2.4, 2.4, .8, "#c8c04a", "#5a8a40") + clump(7.0, -2.6, 1.7, 1.2, "#7a6a3c", "#8aa040")
    b += lane((.4, -6.6), (7.8, -6.6), "boards", "#6d4034", red, None, 1.55, 3.2, "#9a5040", wide=.6) + [slab(7.9, 10.0, -6.9, -6.4, 0, 1.6, red, pattern="brick"), slab(7.85, 10.05, -6.95, -6.35, 1.6, 1.7, "#9a5040")] + [slab(-.95, -.1, -6.9, -6.4, 0, 1.75, "#d5d2ca")] + thujas(9.8, 11.4, -.6, 4.2, 2, ("#6d9a38", "#5a8a34"), 1.2)
    twin("439610489", "Miodowa połowa bliźniaka pod czerwonym dachem, ul. Wiśniowa 24A", "the right half of a pair under one wide gable: honey-yellow render, a red tile-sheet roof, a balcony hung with flower boxes under a deep dark soffit with two satellite dishes, at the right a lower wing with a pointed dormer and a terrace on a square pillar; white side wall; brown boards and brick piers along the pavement.",
         [22.9614381, 53.8496622], False, honey, honey, redt, "#5a3228", "#33302e", milk, b, chimneys=[(2.0, 7.0, 11.4)], rear=[(2.0, 1.6, 3.4, 1.4)], seen="the front and the right side")
    b = [slab(.1 + .3 * j, .1 + .3 * j + .3, -2.2, -1.4, 0, 2.7 * (8 - j) / 8, "#c8c0b0") for j in range(8)] + tree(-.4, -4.4, 5.2, 1.6, 5.4, ("#5f8038", "#6d8c3c", "#547434")) + clump(3.4, -2.6, 2.4, 1.8, "#4a7a3c", "#5a8a48") + clump(-.8, -2.6, 1.6, 1.6, "#8a3a3c", "#9a4a48") + clump(6.6, -3.0, 2.2, 1.4, "#5a8a40", "#6d9a4c")
    stones, bed = ("#a8928a", "#8f8580", "#b59f94", "#7f7a78"), "#d5cfc4"
    b += lane((1.6, -6.7), (12.4, -6.7), "iron", "#2a2a2c", "#a59a94", (bed, .3), 1.6, 3.6, "#b0a8a0", stone=stones, wide=.7) + [slab(9.6 + .95 * j, 10.6 + .95 * j, -3.4, -2.4, 0, 1.6, "#8aa038", shape="bush", top="#a5b444") for j in range(3)]
    twin("439610503", "Kremowa połowa bliźniaka za płotem z polnych kamieni, ul. Wiśniowa", "the left half of the pair with no. 24A: cream render, a wine-brown tile-sheet roof, the same balcony, wing and dormer in mirror image, white steps to the terrace; a street tree hides the middle; black iron between piers of rosy field stones laid in pale mortar.",
         [22.9613352, 53.8497028], True, milk, milk, winet, "#6d4438", "#33302e", "#ddd3c0", b, chimneys=[(2.0, 7.0, 11.4)], rear=[(2.0, 1.6, 3.4, 1.4)], seen="the edges of the front and the left side")
    # 26
    silver, chalk, smoke = "#b5b8b8", "#ebe7dc", "#7a5a50"
    b, low = tent(9.0, 10.5, (4.6, 10.75), (7.35, 7.4), chalk, silver, "#7a6a5c", front=.35, out=.35, over=(.5, .5), verge="#dcdcd8", low=7.0)
    b += [slab(4.45, 9.0, 0, .36, 0, 7.45, chalk), wedge(4.45, 7.6, -.02, .36, 7.4, 7.4, 7.4, chalk), body([(4.5, 7.4), (8.2, 7.4), (4.6, 10.5)], .0, .36, chalk), sheet(-.5, 9.6, -1.0, .5, 7.35, 8.05, silver, over=0), slab(-.5, 9.6, -1.05, -1.0, 7.15, 7.42, "#8a7a68"), slab(-.45, 9.55, -.98, 0, 7.22, 7.3, "#8a6a50"), slab(4.4, 4.5, -.04, .3, 8.0, 10.6, "#8a8a86")]
    b += [slab(t, t + .04, -.95 + .0 * t, -.6, 8.0, 8.35, "#8a8a86") for t in (1.9, 2.4, 2.9, 3.4)] + [slab(1.8, 3.6, -.65, -.6, 8.3, 8.36, "#8a8a86")] + windows([(5.85, 1.0, 8.55, 9.15, 1), (7.6, 1.6, 6.0, 6.75, 1), (6.1, 1.7, 3.1, 4.05, 1), (8.2, 1.0, 1.15, 1.7, 1)], choc) + windows([(2.9, 2.6, 5.15, 6.95, 3), (2.9, 2.6, 2.6, 4.5, 3), (2.8, 1.6, .9, 1.9, 2)], choc, 1.0)
    for y in (5.05, 2.5):
        b += [slab(-.1, 4.75, -.8, 1.0, y - .2, y, "#d8d2c4"), slab(.0, 4.6, -.74, -.7, y + .15, y + .85, "#9a9490")] + [slab(t, t + .05, -.78, -.74, y, y + 1.0, smoke) for t in (.0, .9, 1.8, 2.7, 3.6, 4.6)] + [slab(0, 4.65, -.78, -.72, y + .95, y + 1.02, smoke)]
    b += [arch(7.15, 8.75, 2.5, 4.85, "#3a3430", out=.02), arch(7.3, 8.6, 2.5, 4.72, "#c89a58", out=.035), slab(7.55, 8.35, -.07, 0, 2.5, 4.4, "#5a3a2a"), slab(6.6, 10.0, -1.3, 0, 2.3, 2.5, "#d8d2c4"), slab(9.55, 9.85, -1.2, -.9, 2.5, 3.9, "#b0a294"), slab(9.5, 9.9, -1.25, -.85, 3.9, 4.05, "#8a7a6c"), slab(8.9, 9.05, -1.1, 0, 0, 2.3, chalk)] + fins(6.7, 9.9, -1.24, 2.5, .95, "iron", smoke, ends=1.1) + flight(4.9, 6.7, 0, 2.5, -1.27, -.3, "#d0c8b8", 9, smoke)
    b += window_on(side(9.0, 10.5), 1.4, 1.4, 2.6, 4.7, "#8a6a4a") + [on(side(9.0, 10.5), .5, 2.3, 4.75, 4.95, "#c89a58", out=.06)] + clump(1.0, -2.6, 2.6, 2.4, "#8aa038", "#a5b444") + clump(3.4, -3.0, 2.8, 2.6, "#8aa038", "#a5b444") + clump(5.8, -3.2, 2.0, 1.9, "#8aa038", "#a5b444") + [shrub(11.2, -3.0, 2.8, 2.0, "#5f9034", "#6da03c"), shrub(12.6, -2.6, 2.6, 2.0, "#5f9034", "#6da03c")] + tree(-1.4, -4.6, 6.0, 1.6, 6.4, ("#5f8038", "#6d8c3c", "#547434"))
    b += [on(((-.4, -5.6), (13.0, -5.6)), 0, 13.4, -.1, .28, "#8a5a48", out=.1, near=-.1)] + [q for j in range(5) for t in [-.4 + 3.2 * j] for q in ([slab(t - .25, t + .25, -5.85, -5.35, 0, 1.55, "#dcd6ca", pattern="brick"), slab(t - .3, t + .3, -5.9, -5.3, 1.55, 1.68, "#7a4038")] + ([slab(t + .25, t + 2.95, -5.62, -5.58, .35 + .19 * m, .39 + .19 * m, "#7a4f44") for m in range(6)] + [slab(t + .25 + .67 * m, t + .29 + .67 * m, -5.64, -5.56, .28, 1.45, "#7a4f44") for m in range(5)] if j < 4 else []))]
    b += lane((-8.4, -5.6), (-.8, -5.6), "slats", "#4a4f55", "#a59a94", ("#8f8a84", .35), 1.5, 3.6, "#b0a8a0", stone=stones, wide=.6)
    wi("439609738", "Biały dom ze srebrnym daszkiem i łukowym gankiem, ul. Wiśniowa 26", "a white house whose silver sheet gable stands on a skirt of roof running across the front: the right half is plain with small lying windows, the left one holds two balconies with smoked panels in brown frames; at the corner a porch behind round arches lined with yellow brick, reached by a long flight of steps; golden conifers, fields of bent brown iron between white brick piers and, further left, graphite slats between stones.",
       [22.9610743, 53.8497691], 9.0, 10.5, colors(chalk, silver, choc, "#c8a898", chimney="#a8a49c", side="#e0dace"), 7.1, [flat([.3, 8.7, .8, 10.0], silver, 7.15)], b, party=False, low=[(-1, 4.42, -1, 1.0, .05), (4.42, 11, -1, .35, .05)], chimneys=[(6.4, 7.0, 11.3)], outer=[(4.4, 1.0, 3.2, 1.0, choc), (6.6, 1.0, 3.2, 1.0, choc), (6.6, 1.0, 1.0, .8, choc), (5.4, 1.0, 5.9, .8, choc)], rear=[(2.4, 1.6, 3.2, 1.4, choc), (6.6, 1.6, 3.2, 1.4, choc), (2.4, 1.6, 5.6, 1.4, choc)], seen="the front and the right side", over=.05)
    # 28
    blush, maroon = "#dcc6b6", "#5a332e"
    b = windows([(3.0, 1.45, .95, 2.1, 2), (7.25, 1.45, .95, 2.1, 2), (3.0, 1.5, 3.3, 4.85, 2), (7.25, 1.4, 3.3, 4.85, 2), (2.9, 1.3, 5.45, 7.3, 2), (6.9, 1.9, 5.45, 7.3, 2), (3.0, .85, 8.25, 8.8, 1), (7.25, .85, 8.25, 8.8, 1)], WHITE) + [slab(.0, 9.0, -1.2, 0, 5.2, 5.4, "#c5a890")] + fins(.1, 8.9, -1.12, 5.4, 1.0, "iron", "#4a3a38", ends=1.0) + [slab(.1 + .45 * j, .35 + .45 * j, -1.16, -1.13, 5.75, 5.8, "#4a3a38") for j in range(19)]
    b += [sheet(-.1, 9.1, -1.4, .0, 7.55, 7.95, maroon, over=0)] + [slab(t, t + .07, -1.2, -1.13, 5.4, 7.55, "#4a3a38") for t in (.05, 4.4, 8.8)] + [slab(-.03, .14, -.08, 0, 0, 9.2, maroon), slab(8.76, 8.93, -.08, 0, 0, 9.2, maroon)] + thujas(1.0, 8.6, -1.6, 1.8, 8, ("#5a9038", "#6d9a34"), .6)
    b += [slab(-1.7, 0, 5.6, 9.4, .5, 2.7, "#4a3030"), sheet(-1.9, 0, 5.4, 9.6, 2.7, 3.15, maroon, axis="t", over=0), slab(-1.7, 0, 5.6, 9.4, 0, .5, "#b5a090"), *(slab(-1.75, -1.68, 5.7 + .95 * j, 6.5 + .95 * j, 1.1, 2.5, "#8a98a0") for j in range(4)), *(slab(-1.6 + .8 * j, -.9 + .8 * j, 5.53, 5.6, 1.1, 2.5, "#8a98a0") for j in range(2))]
    b += spruce(12.6, -.4, 4.6, 8.4, "#5f7f88") + [slab(13.6, 14.6, .6 + 1.0 * j, 1.7 + 1.0 * j, 0, 1.9, "#8a6a4a", shape="bush", top="#7a7a44") for j in range(7)] + lane((-4.4, -4.6), (14.6, -4.6), "iron", "#26262a", None, (maroon, .3), 1.45, 2.4) + lane((14.6, -4.6), (15.2, 11.0), "iron", "#26262a", None, (maroon, .3), 1.45, 2.4)
    wi("439610258", "Różowobeżowy dom z balkonem pod daszkiem, róg ul. Wiśniowej i al. Jana Pawła II", "a three-storey cube on the corner: rosy beige render with wine-brown strips at the corners, white windows, across the whole third floor a balcony of black iron under a narrow wine-brown roof on thin posts, little windows under the eave; a glazed dark porch at the left side; a row of small thujas, a big blue spruce on the corner. The side to Jana Pawła II was photographed in June 2019.",
       [22.9600081, 53.8502005], 8.9, 14.1, colors(blush, maroon, WHITE, "#8a5a4c", chimney="#8a4038", side="#cdbcae"), 9.3, [hipped((0, 8.9, 0, 13.9), 9.35, 11.0, maroon, blush)], b, party=False, low=[(7.05, 11, 10.05, 15, .05)], ground=(.6, "#8a5a4c"), chimneys=[(5.4, 5.6, 11.8)], outer=[(4.4, .8, 6.4, 1.1), (4.4, .8, 3.6, 1.1), (4.4, .9, 1.0, .9), (7.4, 1.5, 6.2, 1.4), (7.4, 1.5, 3.4, 1.3), (7.4, 1.4, 1.0, 1.0)],
       rear=[(2.4, 1.6, 3.4, 1.4), (2.4, 1.6, 6.0, 1.4)], facades=dict(left=holes((8.6, .7, 6.8, .8), (7.0, .7, 5.4, 1.1), (5.6, .7, 6.8, .8), (5.6, .8, 3.7, .9), (8.6, .7, 3.7, .8))), seen="the front and both sides", over=.35)


def wisniowa_far(street):
    """From the crossing with Jana Pawła II to Śliwkowa."""
    wi = street("ulica Wiśniowa")
    oak, choc, clinker = "#8a5a34", "#4f3228", "#a5684c"
    # 32
    straw, tiles, deep = "#e0d4ae", "#8a6658", "#4a342c"
    b = clipped(6.1, 16.8, .1, 5.1, 10.0, 4.75, 8.9, 4.75, 3.0, straw, tiles, cut=(0, 1.3), over=.75, ends=(0, .7)) + clipped(0, 6.12, 1.25, 6.4, 11.2, 3.55, 7.6, 3.7, 2.6, straw, tiles, cut=(1.2, 0), over=.6, ends=(.6, 0))
    b += [slab(9.9, 12.7, .06, 4.6, 3.4, 6.35, straw), dict(slab(9.2, 13.4, -1.0, 6.2, 6.3, 7.8, tiles), shape="tent", plan_m=[[9.2, -1.0], [13.4, -1.0], [13.4, 6.2], [9.2, 6.2]], ridge_m=[[11.3, .9], [11.3, 5.4]]), slab(9.2, 13.4, -1.0, 6.2, 6.18, 6.3, deep)]
    b += windows([(14.4, 2.0, 1.45, 2.9, 2), (8.0, 1.5, 1.45, 2.9, 2)], oak, .1) + windows([(11.3, 1.7, 3.75, 5.8, 2)], choc, .06) + [slab(9.6, 13.0, -1.5, .1, 3.35, 3.55, "#cfc4a4")] + fins(9.7, 12.9, -1.42, 3.55, .95, "iron", "#3a3230", ends=1.4) + [slab(9.7 + .4 * j, 9.95 + .4 * j, -1.46, -1.43, 3.9, 3.95, "#3a3230") for j in range(8)]
    b += [dict(shape="column", rect_m=[t - .19, t + .19, -1.45, -1.07], from_m=.5, to_m=3.35, color="#b5766a", top="#b5766a") for t in (9.8, 12.8)] + [slab(9.4, 13.2, -1.6, .1, 0, .5, "#a5786a"), slab(10.0, 12.6, -2.3, -1.6, 0, .25, "#a5786a"), slab(10.7, 11.8, .0, .07, .5, 2.75, "#6d3a2c"), slab(9.95, 10.6, .02, .1, .5, 3.35, "#cdb98a", pattern="brick"), slab(11.95, 12.6, .02, .1, .5, 3.35, "#cdb98a", pattern="brick")]
    b += gate(1.7, 2.5, 2.35, "#5a3630", d=1.24) + gate(4.5, 2.5, 2.35, "#5a3630", d=1.24) + [slab(1.6, 5.0, 1.7, 5.4, 3.6, 5.35, straw), sheet(1.4, 5.2, .9, 5.6, 5.2, 6.95, tiles, over=0)] + windows([(3.3, 1.4, 4.35, 5.05, 2)], oak, 1.7)
    b += [slab(-3.4, -.1, 1.2, 9.0, 2.6, 2.72, deep), sheet(-3.6, .0, 1.0, 9.4, 2.75, 3.5, tiles, axis="t", over=0), *posts((-3.3,), 1.4, 2.6, "#7a4034", .2), *posts((-3.3,), 5.0, 2.6, "#7a4034", .2), *posts((-3.3,), 8.6, 2.6, "#7a4034", .2)] + window_on(((0, 11.2), (0, 1.25)), 3.8, .8, 4.3, 5.3, oak, across=1) + window_on(((0, 11.2), (0, 1.25)), 5.8, .8, 4.3, 5.3, oak, across=1)
    kk = (8.9 - 4.75) / 5.0
    b += [sheet(13.4 + .02, 16.6, .5, 3.7, 4.75 + kk * .4 + .2, 4.75 + kk * 3.6 + .2, "#26303f", over=0, thick=.04)] + [sheet(t, t + .04, .5, 3.7, 4.75 + kk * .4 + .245, 4.75 + kk * 3.6 + .245, "#8a96a5", over=0, thick=.012) for t in (14.2, 15.0, 15.8)] + [sheet(13.42, 16.6, d, d + .04, 4.75 + kk * (d - .1) + .245, 4.75 + kk * (d - .06) + .245, "#8a96a5", over=0, thick=.012) for d in (1.55, 2.6)]
    F = side(16.8, 10.0)
    b += window_on(F, 3.9, 1.0, 4.4, 6.3, oak, across=1) + window_on(F, 6.0, 1.0, 4.4, 6.3, oak, across=1) + window_on(F, 3.0, 1.4, 1.4, 2.8, oak) + [slab(16.8, 17.9, 2.8, 7.4, 3.75, 3.95, "#cfc4a4")] + [on(((17.85, 2.9), (17.85, 7.3)), 4.4 * j / 22, 4.4 * j / 22 + .025, 3.95, 4.9, "#3a3230") for j in range(23)] + [on(((17.85, 2.9), (17.85, 7.3)), 0, 4.4, y, y + .05, "#3a3230", out=.03, near=.01) for y in (4.05, 4.85)] + [slab(16.8, 17.9, 3.0, 7.2, 0, 3.0, straw), slab(16.75, 18.0, 2.9, 7.3, 3.0, 3.12, "#b5a98a")]
    b += [slab(5.4 + 1.5 * j, 6.6 + 1.5 * j, -2.9, -1.9, 0, 1.6, "#6d9a34", shape="bush", top="#7aa83c") for j in range(2)] + [slab(13.2 + 1.25 * j, 14.4 + 1.25 * j, -4.4, -3.4, 0, 1.55, "#5f9034", shape="bush", top="#6da03c") for j in range(9)] + [q for f, y in ((3.0, .9), (2.2, 1.5), (1.2, 2.1)) for q in [dict(rect_m=[17.4 - f / 2, 17.4 + f / 2, -2.6 - f / 2, -2.6 + f / 2], from_m=y, to_m=y + .7, shape="bush", color="#7a9a98", top="#8aaaa8")]] + [slab(17.3, 17.5, -2.7, -2.5, 0, 1.4, "#6d5a48")] + spruce(23.5, -1.6, 4.6, 5.6, "#4f7038")
    b += lane((-6.2, -6.2), (-.6, -6.2), "iron", "#4a4038", clinker, (clinker, .5), 1.55, 5.6, "#5a5450", wide=.55) + lane((-.6, -6.2), (22.6, -6.2), "iron", "#c5cacc", clinker, (clinker, .55), 1.55, 2.9, "#5a5450", wide=.55) + [q for j in range(8) for c in [-.6 + 2.9 * (j + .5)] for q in (face(((0, -6.2), (30, -6.2)), [(c, .85), (c + .16, 1.05), (c, 1.25), (c - .16, 1.05)], "#c5cacc", out=.04, near=-.04),)] + spruce(-4.4, -3.6, 3.8, 4.8, "#5a7a3c") + tree(9.2, -7.4, 5.6, 1.5, 6.0, ("#5f8038", "#6d8c3c", "#547434"))
    wi("439609777", "Słomkowa willa pod łamanym dachem z dachówki, ul. Wiśniowa 32", "a wide low villa of straw-yellow render under brown tiles with the peaks of the gables cut: over the entrance a dormer with a hipped roof of its own and a balcony of bent iron on two rosy columns, solar panels beside it, at the left a garage wing with a carport, on the right side a balcony over a bay; silver iron with lozenges between red clinker piers, clipped thujas, a small blue spruce trained flat.",
       [22.9596164, 53.8503824], 18.1, 11.2, colors(straw, tiles, oak, "#b5a07a", chimney="#a5684c", side="#d8cba4"), 3.0, [flat([.4, 16.4, 1.6, 9.6], tiles, 3.05)], b, party=False, low=[(-1, 6.12, -1, 1.25, .05), (16.8, 20, -1, 12, .05), (6.5, 20, 10.0, 12, .05), (-1, 6.5, 9.6, 12, 2.9)], chimneys=[(8.2, 6.0, 9.7)], outer=(), rear=[(8.4, 1.6, 1.2, 1.4, oak), (13.0, 1.6, 1.2, 1.4, oak)], seen="the front and both sides, the middle past a street tree", over=.05)
    # 34
    paprika, steel, white = "#a5443a", "#a9adb1", WHITE
    b, low = forked(3.95, 11.1, 10.1, 7.75, 1.3, (7.3, 8.5), (5.25, 4.75), paprika, steel, "#4a2a24", out=.85, over=(.85, .8), low=2.8, verge="#c0c4c8")
    b += saddle(0, 3.97, 1.8, 7.1, 11.8, 3.6, 6.55, 3.6, 2.8, paprika, steel, .5, (.4, 0)) + windows([(6.0, 1.75, 4.35, 5.8, 2), (6.0, 1.75, 1.45, 2.8, 2)], white) + windows([(8.75, 1.7, 4.35, 5.7, 2), (8.75, 1.7, 1.45, 2.8, 2)], white, 1.3) + windows([(1.6, 1.05, .95, 1.75, 1)], white, 1.8)
    b += [slab(7.75, 11.1, .1, 1.3, 3.2, 3.45, "#8a3a32"), slab(7.7, 11.3, .0, .1, 3.15, 3.5, "#7a3430")] + window_on(left(11.8), 5.2, .9, 3.6, 4.6, white, across=1) + [slab(2.6, 3.2, 6.8, 7.4, 6.4, 8.2, "#d8d4ca", pattern="brick")]
    b += clump(6.8, -2.4, 4.4, 2.4, "#5a8a3c", "#6d9a48") + clump(9.0, -2.0, 2.0, 1.4, "#5f8a48", "#7a9a5a") + thujas(10.6, 11.6, -1.7, 5.0, 1, ("#6d8a3c",), 1.4) + clump(2.2, -2.6, 4.2, 1.5, "#6d8c3c", "#7a9a48") + tree(-2.6, -5.0, 5.8, 1.5, 6.2, ("#5f8038", "#6d8c3c", "#547434"))
    b += lane((-6.0, -4.9), (16.4, -4.9), "pales", "#4f4a48", None, None, 1.45, 3.2) + [slab(-6 + .56 * j, -5.47 + .56 * j, -5.05, -4.75, 0, .18 + .03 * (j % 3), ("#a5583f", "#b5684c", "#94503c")[j % 3]) for j in range(40)]
    wi("439609617", "Paprykowy dom pod srebrną blachą, ul. Wiśniowa 34", "a paprika-red house under one steep gable edged in silver sheet: the left half of the front stands forward, the right one is set back under the deep roof with a ledge between the floors; white windows in pairs, a lower wing under a ridge of its own at the left with a tall chimney of white brick; junipers, grey pales on a foot of broken red tile.",
       [22.9593208, 53.8504868], 11.1, 11.9, colors(paprika, steel, white, "#7a3a30", chimney="#d8d4ca"), 2.8, [flat([.3, 10.8, 2.0, 9.8], steel, 2.85)], b, party=False, low=[(-1, 3.95, -1, 1.8, .05), (3.9, 7.75, -1, 0, .05), (7.75, 13, -1, 1.3, .05), (4.0, 13, 10.12, 13, .05)], outer=(), rear=[(1.8, 1.4, 1.0, 1.2)], seen="the front and the left end", over=.05)
    # 36
    alab, coral, wood36 = "#ece8df", "#b0563f", "#9a6a4c"
    b = saddle(0, 3.1, 1.2, 5.9, 10.4, 4.2, 8.9, 4.5, 3.6, alab, coral, .5, (.45, 0)) + saddle(3.1, 4.8, .06, 5.2, 10.4, 4.35, 10.0, 4.4, 3.6, alab, coral, .55, (.3, 0)) + saddle(4.8, 9.4, .06, 5.2, 10.4, 4.35, 10.0, 4.4, 3.6, alab, coral, 0, (0, 0)) + saddle(9.4, 10.5, .06, 5.2, 10.4, 4.35, 10.0, 4.4, 3.6, alab, coral, .55, (0, .45))
    b += [body([(4.8, 3.0), (9.4, 3.0), (9.4, 6.2), (7.1, 8.45), (4.8, 6.2)], 0, 4.4, alab), pitch(4.05, 5.6, 7.1, 8.6, -.75, 4.6, coral), pitch(7.1, 8.6, 10.15, 5.6, -.75, 4.6, coral), pitch(4.05, 5.45, 7.1, 8.45, -.8, -.75, "#8a4434", .28), pitch(7.1, 8.45, 10.15, 5.45, -.8, -.75, "#8a4434", .28), pitch(4.1, 5.56, 7.1, 8.54, -.72, 0, wood36, .04), pitch(7.1, 8.54, 10.1, 5.56, -.72, 0, wood36, .04)]
    b += windows([(6.05, 1.5, 4.3, 5.75, 2), (8.2, 1.5, 4.3, 5.75, 2), (8.1, 1.75, .85, 2.85, 2)], "#5a3228") + [slab(5.9, 7.15, -.03, 0, .85, 2.9, wood36, pattern="timber"), slab(9.05, 10.4, -.03, 0, .85, 2.9, wood36, pattern="timber"), slab(9.6, 9.8, -.12, 0, 1.9, 2.3, "#33302e")] + [slab(3.2, 4.7, 1.13, 1.2, .1, 2.75, "#4a2a24"), slab(3.5, 4.0, 1.1, 1.13, .5, 2.5, "#8a98a0"), slab(.0, 2.9, 1.17, 1.2, 0, 2.6, "#5a3a30", pattern="timber")]
    b += [sheet(3.2, 5.6, 3.5, 4.7, 4.35 + 1.1 * 3.44 + .19, 4.35 + 1.1 * 4.64 + .19, "#26303f", over=0, thick=.05)] + [q for t, d, y in ((.6, -2.4, 3.2), (.2, -2.9, 4.0), (1.0, -2.8, 4.6), (.4, -2.2, 5.0), (1.2, -2.3, 5.5), (.7, -2.6, 6.0)) for q in [shrub(t, d, 1.9, 1.0, "#6d8c44", "#7a9a50", y - .7), shrub(t + .5, d - .5, .55, .4, "#d85a34", "#d85a34", y - .3), shrub(t - .6, d - .2, .5, .4, "#d85a34", "#d85a34", y - .1)]] + [slab(.55, .7, -2.7, -2.55, 0, 3.4, "#7a6a5c")]
    b += clump(-1.4, -1.6, 2.6, 2.4, "#5a7a4c", "#6d8c58") + [slab(11.4 + 1.0 * j, 12.3 + 1.0 * j, 1.0, 1.9, 0, 1.9, "#5a8a44", shape="bush", top="#6d9a50") for j in range(4)] + lane((-4.6, -5.2), (3.6, -5.2), "boards", "#b04a30", "#8a5444", None, 1.75, 4.1, "#6d4a40", wide=.6) + [slab(3.8, 6.2, -5.4, -5.0, 0, 1.75, "#8a5444", pattern="brick"), slab(3.75, 6.25, -5.45, -4.95, 1.75, 1.85, "#6d4a40")]
    b += lane((6.2, -5.2), (12.2, -5.2), "pales", "#b04a30", "#8a5444", ("#8a5444", .45), 1.75, 3.0, "#6d4a40", wide=.6) + lane((12.2, -5.2), (16.6, -5.2), "boards", "#b04a30", None, None, 1.75, 4.4)
    wi("439610264", "Biały dom pod ceglastą dachówką z deskami przy oknie, ul. Wiśniowa 36", "a white house under a steep roof of coral-red tiles with one pointed gable over the front, whose soffit is of brown boards: two square windows in the gable, below a tall window between fields of brown boarding, the entrance set back at the left under the falling roof; a solar panel, a rowan heavy with berries before the house, a fence of orange-red boards between clinker piers.",
       [22.9591011, 53.8505827], 10.5, 10.4, colors(alab, coral, "#5a3228", "#d8d0c4", chimney="#b0563f"), 3.6, [flat([.4, 10.1, 1.6, 10.0], coral, 3.65)], b, party=False, low=[(-1, 4.8, -1, 1.2, .05)], outer=[(4.0, 1.2, 1.2, 1.3, "#5a3228")], rear=[(3.0, 1.8, .6, 2.0, "#5a3228"), (7.4, 1.6, 1.0, 1.4, "#5a3228")], seen="the front and slants of both sides", over=.05)
    # 38
    ice, brique, flag = "#eceae6", "#96584a", "#a5725c"
    b, low = forked(0, 9.6, 8.8, 3.6, 1.0, (5.5, 10.95), (7.75, 8.85), ice, brique, "#6d4a3c", out=.8, over=(.7, .5), verge="#7a4638")
    b += [sheet(-.6, 3.5, .7, 3.5, 7.95, 10.4, brique, over=0), sheet(-.6, 5.0, 3.5, 6.3, 10.4, 7.95, brique, over=0), body([(0, 7.2), (.3, 7.2), (.3, 7.9), (0, 7.9)], .9, 6.1, ice), face(left(8.8), [(2.8, 7.2), (7.9, 7.2), (7.9, 8.0), (5.3, 10.25), (2.8, 8.0)], ice, out=.02)]
    b += windows([(2.0, 1.7, 2.75, 4.05, 2), (2.0, 1.6, 5.0, 6.8, 2)], "#4a3a34") + windows([(6.4, 2.2, 6.45, 8.4, 3), (6.4, 2.2, 3.75, 5.6, 3), (6.5, 1.8, 1.0, 2.7, 2), (5.4, 1.2, 9.2, 9.8, 1)], WHITE, 1.0)
    b += deck(-.35, 3.6, 4.85, -1.0, 0, "boards", "#e4e2dc", ice, 1.0) + deck(3.65, 10.0, 6.3, -.45, 1.0, "boards", "#e4e2dc", ice, 1.0) + deck(3.65, 10.0, 3.6, -.45, 1.0, "boards", "#e4e2dc", ice, 1.0) + [slab(3.7, 9.6, -.3, 1.0, .0, .9, "#c8c0b4")] + rubble(((0, 0), (3.6, 0)), 0, 3.6, 0, 1.75, "#d8c8b8", (flag, "#96644f", "#b58069"), size=.5, out=.025) + dish(5.6, -.6, 8.9, .45)
    b += windows([(2.3, 2.2, .5, 1.4, 2)], WHITE, -.035) + tree(8.0, -5.6, 6.0, 1.5, 6.6, ("#5f8038", "#6d8c3c", "#7a7440")) + thujas(10.8, 12.0, -1.0, 2.8, 1, ("#4a7a40",), 1.5) + clump(3.0, -2.8, 2.0, 1.4, "#5a8a40") + clump(13.0, -1.8, 2.6, 1.8, "#d0a838", "#5a8a40")
    b += lane((-5.6, -5.4), (12.6, -5.4), "iron", "#2b2c30", "#b0583f", ("#b5aca0", .3), 1.5, 3.03, "#a0988a", wide=.5)
    wi("439610424", "Biały dom z balkonami z białych desek, ul. Wiśniowa 38", "a tall white house under a lopsided gable, its two halves half a storey apart: at the left a bay on a foot of rosy flagstones with a balcony, at the right three floors of balconies with level white boards, a satellite dish and white windows; the right wall is one tall white blank; black iron between piers of orange brick with pointed caps. A street tree stands before the middle, which was read from the side.",
       [22.9588846, 53.8506739], 9.6, 9.1, colors(ice, brique, "#4a3a34", flag, chimney="#a8583c"), low, [flat([.6, 9.1, 1.6, 8.3], brique, low + .05)], b, party=False, low=[(3.62, 12, -1, 1.0, .05)], chimneys=[(7.4, 5.0, 10.9)], outer=(), rear=[(2.6, 1.6, 3.0, 1.4), (6.6, 1.6, 3.0, 1.4)], facades=dict(left=holes((2.4, 1.0, 3.0, 1.3), (5.2, 1.0, 5.4, 1.2))), seen="the front and both sides", over=.05)
    # 40
    linen, dusty = "#e6e3dc", "#8a6a5c"
    b = windows([(2.8, .9, 8.7, 9.2, 1), (2.75, 2.3, 6.4, 7.95, 2), (2.7, 2.25, 3.55, 5.1, 2), (7.2, 1.0, 8.7, 9.2, 1)], oak) + windows([(6.6, 1.7, 5.75, 7.8, 2), (6.6, 1.7, 2.9, 4.9, 2)], oak) + rubble(((0, 0), (9.2, 0)), 0, 9.2, 0, 2.7, "#8a8478", ("#d8cdb0", "#cfc2a0", "#e0d6bc"), size=.55, out=.025) + [slab(.02, .12, -.08, 0, .2, 9.4, "#b0685c")]
    b += deck(4.9, 9.8, 5.65, -1.2, 0, "iron", "#4a3a34", "#c8c0b0", 1.0) + [slab(4.9, 9.6, -1.3, 0, 2.6, 2.8, "#c8c0b0")] + fins(5.8, 9.5, -1.22, 2.8, .95, "iron", "#4a3a34", ends=1.1) + flight(3.2, 5.7, 0, 2.8, -1.27, -.2, "#a59a88", 10, "#4a3a34")
    b += spruce(7.4, -2.6, 5.4, 10.4, "#6d8a8c") + tree(2.2, -2.8, 3.0, .9, 4.6, ("#7a9a48", "#6d8c3c", "#8aa854")) + clump(-1.0, -2.0, 3.0, 3.0, "#8a9a6a", "#a5a87a") + clump(9.8, -3.2, 2.6, 1.6, "#7a9a4c", "#a5b06a") + clump(-3.4, -3.4, 1.6, 1.2, "#8aa04c", "#c86a4a") + pots(-4.4, -2.4, -2.2, 0, 3, "#d08a8a", "#5a8a40")
    b += lane((-5.2, -5.5), (15.4, -5.5), "iron", "#a5583f", None, ("#8a857c", .18), 1.5, 2.95) + [slab(-5.0 + .85 * j, -4.35 + .85 * j, -5.53, -5.47, 1.0, 1.1, "#a5583f") for j in range(24)] + [slab(-5.0, 1.0, -5.52, -5.48, .1, .45, "#a5583f")]
    wi("439610414", "Biały sześcian na kremowych kamieniach za srebrnym świerkiem, ul. Wiśniowa 40", "a white cube of three storeys under a low roof: a foot of cream-coloured broken stone in dark mortar, windows in honey-brown frames, little lying ones under the eave, at the right an outer staircase and two balconies behind a big blue spruce; a lilac by the corner, rust-red bars with a zigzag top.",
       [22.9586715, 53.8507651], 9.2, 9.7, colors(linen, dusty, oak, "#cfc2a0", chimney="#a5583f", side="#dcd8d0"), 9.55, [hipped((0, 9.2, 0, 8.0), 9.6, 11.6, dusty, linen)], b, party=False, low=[(-1, 12, 8.03, 11, 5.0)], chimneys=[(2.0, 4.0, 11.9), (7.4, 4.0, 11.9)], outer=[(2.2, .8, 6.4, 1.2, oak), (5.4, .8, 6.4, 1.2, oak), (3.6, .8, 3.6, 1.2, oak)], rear=[(2.4, 1.6, 6.2, 1.4, oak), (6.6, 1.6, 6.2, 1.4, oak)], over=.4)
    # 42
    sage, moss, brickr = "#b9c2a6", "#6d6456", "#a5443a"
    b = windows([(3.3, .95, 8.35, 8.9, 1), (7.8, .95, 8.35, 8.9, 1), (3.4, 1.3, 5.5, 7.6, 2), (7.6, 1.6, 6.2, 7.6, 2), (7.6, 1.7, 3.4, 4.9, 2), (3.4, 1.3, 2.9, 4.9, 2)], WHITE, .0) + [slab(1.65, 10.1, -.02, .1, 0, 2.6, "#d8c8a8")] + deck(1.2, 4.9, 5.35, -.95, .1, "iron", brickr, "#c8c2b0", 1.0) + windows([(7.7, 1.5, 1.0, 2.0, 2)], "#6d5a4c", -.02)
    b += [slab(1.2, 4.9, -1.4, .1, 2.55, 2.7, "#d8d2c4")] + fins(1.3, 4.8, -1.35, 2.7, .95, "iron", brickr, ends=1.3) + flight(8.4, 4.9, 0, 2.7, -1.4, -.4, "#dcd6ca", 11, brickr) + [slab(0, 1.7, 3.75, 7.0, 0, 5.1, sage), slab(-.05, 1.7, 3.7, 7.05, 5.1, 5.25, "#6d2f34")] + window_on(((0, 7.0), (0, 3.75)), 1.6, 1.0, 2.9, 4.1, WHITE)
    b += tree(5.8, -5.8, 6.4, 1.5, 6.4, ("#5f8038", "#6d8c3c", "#547434")) + clump(12.4, -2.8, 3.8, 3.8, "#6d8c3c", "#8aa04c") + clump(-1.4, -2.8, 3.0, 1.8, "#6d8c48", "#c8a04a") + pots(-.8, 1.0, -2.6, .5, 3, "#d0382c", "#d0382c") + [slab(-.9, 1.1, -2.9, -2.3, 0, .5, "#a5988a")] + lane((-4.0, -5.6), (12.0, -5.6), "iron", "#a5443a", None, ("#a59c90", .18), 1.45, 2.65)
    wi("439610410", "Szałwiowy sześcian za kulistym drzewem, ul. Wiśniowa 42", "a sage-green cube of three storeys under a low hipped roof, seen from both sides because a round street tree hides the middle of the front: little lying windows under the eave, white frames, a balcony at the upper left and a white outer staircase with brick-red iron below it, a low porch at the left with a wine-red edge; the same red bars along the pavement. The windows behind the tree are a guess.",
       [22.9584352, 53.8508637], 10.1, 9.0, colors(sage, moss, WHITE, "#d8c8a8", chimney="#a5443a", side="#c5ccb8"), 9.05, [hipped((1.7, 10.1, .1, 9.0), 9.1, 11.0, moss, sage)], b, party=False, low=[(-1, 1.68, -1, 10, .05)], chimneys=[(5.0, 3.6, 11.6)], outer=(), rear=[(4.4, 1.5, 6.2, 1.4), (8.0, 1.5, 6.2, 1.4), (4.4, 1.5, 3.4, 1.4)], facades=dict(left=holes((1.4, .9, 6.2, 1.2), (6.8, .9, 6.2, 1.2))), seen="slants of both sides and the edges of the front", over=.4)
    # 48 and 50, the envelope
    milky, rustr, clad, brownr = "#eae6df", "#9a6450", "#e6e2d6", "#6d5348"
    stone, pegs = "#a87460", ("#a06c58", "#94604c", "#b07e6a")
    peak = lambda soffit, verge: ((6.55, 11.75), 1.55, (4.75, 8.7), .45, -.5, soffit, verge)  # noqa: E731
    b = loggias(4.85, 8.6, 1.4, (2.75, 5.75), "pales", "#a5684c", "#d8d0c4", 1.0, pier=(.26, milky, 5.6)) + windows([(2.0, 1.75, 6.25, 7.65, 2), (2.0, 1.85, 3.45, 4.95, 2)], WHITE) + windows([(6.3, 1.9, 5.8, 7.6, 3), (6.4, 1.9, 2.8, 4.7, 3), (5.05, .55, 3.4, 4.7, 1), (5.05, .55, 6.4, 7.6, 1)], WHITE, 1.4) + [face(((0, 1.4), (30, 1.4)), [(6.1, 9.4), (7.0, 9.4), (6.55, 10.2)], "#5a4a48", out=.04)]
    b += rubble(((0, 0), (4.8, 0)), 0, 4.8, 0, 2.55, "#d8cdc0", pegs, size=.42, out=.025) + rubble(((4.8, 1.4), (8.0, 1.4)), 0, 3.2, 0, 2.55, "#d8cdc0", pegs, size=.42, out=.045) + windows([(2.0, 1.65, 1.0, 2.1, 2)], WHITE, -.035) + windows([(6.2, 1.6, .95, 2.0, 2)], WHITE, 1.34) + dish(4.2, -.25, 5.0, .55) + [slab(2.2, 2.6, -.14, -.09, .3 + .25 * j, .36 + .25 * j, "#5a4a3c") for j in range(8)]
    b += [slab(8.0, 9.2, 4.9, 9.0, 0, 2.7, stone, pattern="brick"), slab(8.0, 9.2, 1.3, 4.9, 2.6, 2.75, "#d8d0c4")] + [slab(8.05, 9.2, 1.3 - .3 * (j + 1), 1.3 - .3 * j, 2.6 * (8 - j) / 9 - .3, 2.6 * (8 - j) / 9, "#e0dad0") for j in range(8)] + [slab(9.14, 9.22, -.9 + .25 * j, -.76 + .25 * j, .4 + .27 * j, 1.35 + .27 * j, "#a5684c") for j in range(9)] + clump(-.6, -2.8, 3.2, 3.2, "#4f8038", "#5f9040") + clump(6.2, -2.2, 4.4, .8, "#c8b04a", "#6d9a40") + pots(3.6, 5.6, -1.6, 0, 4, "#d0483a", "#5a8a40")
    b += [sheet(1.0, 3.6, .8, 3.2, 10.0, 10.5, "#4a3630", over=.2), slab(1.0, 3.6, .9, 3.0, 8.6, 10.05, "#4a3630")] + windows([(2.3, 2.0, 9.4, 9.9, 3)], WHITE, .9) + lane((-1.0, -6.3), (15.6, -6.3), "pales", "#4a342c", None, None, 1.5, 3.3) + [slab(-1.05 + 3.32 * j, -.9 + 3.32 * j, -6.36, -6.22, 0, 1.7, "#4a342c") for j in range(6)]
    kop(wi, "439609696", "Biała połowa „koperty” na cegiełkach z kamienia, ul. Wiśniowa 48", "the right half of a pair of the \"envelope\" design: white render on a foot of rosy split stone, a plain bay with a dish, beside it loggias with rust-brown pales on a white pier under a tall lopsided gable of rusted sheet with a wine-red soffit and a triangular window, white steps up the side, a boarded dormer between the halves; dark pales along the pavement.",
        [22.9577210, 53.8511725], 9.3, 22.4, 4.8, 1.4, 8.1, 11.25, milky, rustr, WHITE, b, main=10.2, ww=8.0, peak=peak("#6d2f30", "#c5b5a8"), annex=((-1, 4.1, 2.8), (4.1, 11, 2.4)), chimneys=[(3.9, 6.0, 12.0)], outer=[(4.2, 1.0, 6.2, 1.3), (6.6, 1.0, 6.2, 1.3), (6.6, 1.0, 3.4, 1.3)], rear=[(2.0, 1.5, 6.2, 1.3), (6.0, 1.5, 6.2, 1.3), (6.0, 1.5, 3.4, 1.3)], seen="the front and the right side", foot=(2.5, stone))
    b = loggias(4.85, 8.3, 1.5, (2.75, 5.7), "pales", "#8a5a40", "#5a3a30", 1.0, pier=(.2, "#6d3f30", 5.55)) + windows([(1.35, .75, 6.2, 7.6, 1), (2.45, .75, 6.2, 7.6, 1), (2.0, 1.8, 3.3, 4.8, 2), (2.1, 1.6, .8, 1.8, 2)], WHITE) + windows([(6.1, 1.9, 5.75, 7.5, 3), (6.2, 1.9, 2.8, 4.7, 3), (6.2, 1.7, .75, 1.75, 2), (5.05, .55, 3.3, 4.6, 1)], WHITE, 1.5) + [face(((0, 1.5), (30, 1.5)), [(6.1, 9.3), (7.0, 9.3), (6.55, 10.1)], "#5a4a48", out=.04)]
    b += [sheet(1.2, 4.4, .8, 3.2, 9.9, 10.5, "#4a3630", over=.2), slab(1.2, 4.4, .9, 3.0, 8.6, 9.95, "#4a3630")] + windows([(2.8, 2.6, 9.3, 9.8, 3)], WHITE, .9) + dish(1.6, .5, 11.0, .5) + [slab(-.02, 1.0, -.03, 0, .0, 0.35, "#6d3f30"), slab(4.7, 4.82, -.1, 0, 0, 8.4, "#5a3a30")]
    b += [slab(7.9, 9.0, 1.4, 5.0, 2.6, 2.75, "#5a3a30"), slab(7.98, 8.05, 4.0, 4.9, 2.75, 4.8, "#6d3a2c")] + [slab(8.12, 9.1, 1.4 - .3 * (j + 1), 1.4 - .3 * j, 2.6 * (8 - j) / 9 - .3, 2.6 * (8 - j) / 9, "#5a4038") for j in range(8)] + [slab(9.05, 9.12, -.8 + .25 * j, -.66 + .25 * j, .4 + .27 * j, 1.35 + .27 * j, "#7a5a40") for j in range(9)] + [slab(4.5, 9.0, 1.45, 1.5, 0, .4, "#6d3f30")] + clump(.8, -2.6, 4.4, 3.4, "#3f7034", "#4f8040") + clump(13.0, -2.4, 4.2, 3.8, "#6d9440", "#8aa04c") + pots(6.0, 7.4, .4, 0, 2, "#c84a4a", "#4a7ac0")
    b += lane((-2.4, -6.3), (7.2, -6.3), "pales", "#7a4a34", None, ("#b5aea4", .2), 1.55, 3.2) + [slab(t, t + .35, -6.5, -6.1, 0, 1.75, "#d8d5cc") for t in (-2.6, 7.2, 12.2)] + lane((12.6, -6.3), (17.4, -6.3), "pales", "#7a4a34", None, None, 1.55, 2.4)
    kop(wi, "439610385", "Biała połowa „koperty” w sidingu, ul. Wiśniowa 50", "the left half of the pair with no. 48, clad in white siding: a plain bay with narrow paired windows, loggias with brown pales on a dark post under the tall gable of dark brown sheet with a white boarded soffit and a triangular window, a dark flight of steps along the side, a glazed dormer; brown pales between white posts, a patterned drive of grey setts.",
        [22.9576058, 53.8512205], 9.2, 13.8, 4.8, 1.5, 8.1, 11.1, clad, brownr, WHITE, b, mirror=True, main=10.2, ww=8.0, peak=peak("#dcd8cc", "#6d5348"), annex=((-1, 11, 4.6),), pattern="timber", outer=[(5.6, 1.0, 3.3, 1.3), (5.6, .8, .9, .9), (5.4, 1.0, 6.2, 1.3), (7.6, .8, .9, .9)], rear=[(2.0, 1.5, 6.2, 1.3), (6.0, 1.5, 6.2, 1.3)], seen="the front and the left side", foot=(.4, "#6d3f30"))


def between_streets(street):
    """The pairs of cubes that front Rajgrodzka and turn their backs, with garages and gardens, to Wiśniowa; both sides were looked at."""
    ra, old = street("ulica Rajgrodzka and ulica Wiśniowa"), street("ulica Rajgrodzka", "2019-06")
    oak, choc, red = "#8a5a34", "#4f3228", "#a85240"
    where = " The back was looked at from Wiśniowa."
    # the pair with the blue roof
    bare, blue, rust, snow = "#e4e1d8", "#40659c", "#8a5644", "#eceae4"
    b = [sheet(3.4 + 1.45 * k, 4.7 + 1.45 * k, -1.9, -.5, 7.2, 8.7, "#26303f", over=0, thick=.06) for k in range(2)] + [slab(t, t + .05, -.55, .0, 8.55, 8.6, "#9aa0a5") for t in (3.5, 5.9)] + [slab(3.0, 8.6, -1.5, 0, 8.05, 8.12, "#d8dade"), slab(3.0, 3.05, -1.4, -1.35, 5.4, 8.05, "#a5aaae"), slab(8.5, 8.55, -1.4, -1.35, 5.4, 8.05, "#a5aaae")]
    b += hedge(-1.4, 9.4, -9.6, 1.6, .7, 3.9, ("#5f7f34", "#6d8c38", "#547434", "#8a7a3c")) + spruce(-.2, -7.2, 2.6, 9.2, "#8a7a4c")
    cube(ra, "439610062", "Biała połowa bliźniaka pod niebieskim dachem, ul. Rajgrodzka", "the left half of a pair of three-storey cubes: white render, a blue sheet roof, over the upper balcony two solar panels tilted on a frame; a hedge as tall as the first floor stands before it, so what lies below the balcony follows the other half.",
         [22.9586440, 53.8503084], 9.0, 14.3, 10.0, 9.4, 11.3, snow, blue, WHITE, [(2.7, 1.2, 8.4, 8.95, 1), (6.3, 1.2, 8.4, 8.95, 1), (2.1, 2.3, 6.4, 7.8, 2), (6.1, 1.9, 5.6, 7.7, 2), (2.1, 2.3, 3.7, 5.1, 2), (6.1, 1.9, 2.9, 5.0, 2)], b, mirror=True, back=(), decks=((3.6, 8.4, 5.5, 1.2, "iron", "#8a9298", "#c8c8c4"), (3.6, 8.4, 2.8, 1.2, "iron", "#8a9298", "#c8c8c4")),
         tails=((0, 9.0, 14.25, 9.2),), chimneys=[(.8, 6.4, 12.0)], free=[(3.6, .8, 6.4, 7.4), (6.4, .8, 6.4, 7.4)], rear=[(2.4, 1.6, 5.8, 1.4), (6.4, 1.6, 5.8, 1.4), (2.4, 1.6, 2.8, 1.4), (6.4, 1.6, 2.8, 1.4)], seen="the front above a hedge")
    b = foliage([[1.0, 3.6, 1.0, 3.4]], d=-4.0, size=.8, colors=("#6d8c3c", "#7a9a48")) + clump(10.2, -5.4, 3.0, 3.2, "#5a8a3c", "#6d9a44", .5) + lift(lane((-.4, -7.4), (12.6, -7.4), "pales", "#8a9298", None, ("#a5a098", .1), 1.4, 2.6), .6) + dish(8.4, -1.25, 6.4, .36)
    b += lane((9.6, 24.0), (-4.4, 24.0), "slats", "#33363e", None, ("#a5a098", .35), 1.75, 2.8) + [slab(.6, 5.6, 14.36, 14.42, 0, 2.7, "#3a3230")] + tree(.4, 18.6, 3.4, 1.0, 5.4, ("#6d8c3c", "#7a9a48", "#5f7f34")) + tree(-3.0, 19.8, 4.2, .8, 5.6, ("#8a8a3c", "#7a8c3c", "#a08a44"))
    b += window_on(((6.0, 14.42), (0, 14.42)), 2.8, 1.2, 8.3, 8.8, oak, across=1) + window_on(((6.0, 14.42), (0, 14.42)), 2.8, 1.9, 6.0, 7.5, WHITE)
    cube(ra, "439610173", "Połowa bliźniaka z gołych białych pustaków, ul. Rajgrodzka", "the right half of the pair with the blue roof, never rendered: white blocks with grey joints, honey-brown frames under the eave and white ones below, a rusty red roof, a balcony hung with green netting, a dish; grey pales to Rajgrodzka, graphite slats to Wiśniowa." + where,
         [22.9587566, 53.8502624], 9.0, 14.4, 10.0, 9.4, 11.3, bare, rust, WHITE, [(2.7, 1.2, 8.4, 8.95, 1, oak), (6.9, 1.2, 8.4, 8.95, 1, oak), (3.2, 2.4, 6.4, 7.8, 2), (6.9, 1.5, 5.6, 7.8, 2), (7.0, 1.6, 2.9, 5.0, 2), (3.0, 2.2, 3.7, 5.0, 2), (6.4, 1.7, 1.1, 2.1, 2)], b, pattern="brick",
         decks=((4.0, 8.6, 5.5, 1.1, "panel", "#2f5a48", "#c8c4b8"), (4.0, 8.6, 2.8, 1.1, "iron", "#8a8a84", "#c8c4b8")), tails=((0, 6.0, 14.35, 9.2),), chimneys=[(1.0, 6.2, 12.1), (6.4, 5.0, 11.6)], chimney="#dcd8d0", free=[(3.0, .8, 6.4, 7.4), (6.0, .8, 6.4, 7.4), (6.0, .8, 3.6, 4.6)], seen="the front and, past trees, the back")
    # the pair with the yellow seam
    almond, cherry, seam = "#ebe6d6", "#9a4f44", "#c89a48"
    b = [slab(.0, .32, -.045, 0, 0, 9.35, seam), on(((9.5, 12.2), (0, 12.2)), 9.2, 9.5, 0, 9.35, seam, out=.05)] + hedge(-1.0, 11.6, -10.4, 1.5, .7, 2.6, ("#5f7a34", "#6d8438", "#547030")) + tree(4.4, -7.4, 4.6, 1.0, 6.0, ("#6d8c38", "#5f7f34", "#7a9640"))
    b += [slab(.2, 5.0, 12.4, 17.4, 0, 2.75, "#c5b8a8", pattern="brick"), sheet(-.2, 5.4, 12.2, 15.0, 2.95, 3.9, "#b08a68", over=0), sheet(-.2, 5.4, 15.0, 18.0, 3.9, 2.95, "#b08a68", over=0), on(((5.0, 17.4), (.2, 17.4)), .9, 3.7, .05, 2.4, "#4a3a36", out=.05, pattern="timber_upright")]
    b += lane((13.2, 22.9), (6.0, 22.9), "slats", "#3f4248", "#a59a90", ("#8f8a84", .3), 1.7, 3.4, "#8a857c", wide=.8) + spruce(9.8, 18.2, 3.2, 6.6, "#5a7a44") + spruce(12.6, 19.4, 3.4, 6.0, "#7f9aa0")
    cube(ra, "439610451", "Kremowa połowa bliźniaka z żółtym szwem, ul. Rajgrodzka", "the left half of a pair of three-storey cubes: smooth cream render, dark brown frames, a cherry-red sheet roof, a strip of yellow down the seam between the halves; to Rajgrodzka a tall hedge and no balconies, to Wiśniowa two black ones and a garage of split stone under pantiles, which the map does not have." + where,
         [22.9580554, 53.8505587], 9.5, 12.2, 12.2, 9.5, 12.2, almond, cherry, choc, [(6.0, 1.3, 8.45, 9.05, 1), (2.2, 1.3, 8.45, 9.05, 1), (5.6, 2.2, 6.4, 7.8, 3), (2.2, 2.0, 6.4, 7.8, 2), (2.2, 2.0, 3.7, 5.1, 2), (5.6, 2.2, 3.7, 5.1, 3)], b, mirror=True, ww=8.35,
         back=[(2.3, 1.2, 8.4, 9.0, 1), (5.7, 1.2, 8.4, 9.0, 1), (2.3, 1.35, 6.4, 7.8, 1), (5.4, 2.1, 5.7, 7.8, 2), (2.3, 1.2, 3.8, 5.0, 1), (5.4, 2.1, 3.0, 5.0, 2)], bdecks=((3.7, 7.4, 5.5, 1.0, "boards", "#33302e", "#4a4644"), (3.7, 7.4, 2.8, 1.0, "boards", "#33302e", "#4a4644")), chimneys=[(.6, 6.4, 13.0)], chimney="#cfc8bc",
         free=[(3.4, .8, 6.4, 7.4), (8.6, .8, 6.4, 7.4)], low=[(8.35, 12, -1, 14, .05)], hip=3.2, seen="both fronts")
    b = clump(5.0, -5.2, 3.6, 3.4, "#6d8c3c", "#7a9a48", .5) + clump(1.8, -6.0, 2.8, 2.6, "#5f8038", "#6d8c3c", .5) + clump(10.4, -7.0, 5.0, 4.8, "#6d9440", "#7aa04a", .4) + dish(7.2, -.35, 8.6, .6)
    b += lane((11.6, 22.9), (-.6, 22.9), "pales", "#8a4438", None, ("#a59c90", .2), 1.45, 2.9) + [slab(.2 + .8 * k, 1.2 + .8 * k, 20.6, 21.6, 0, 2.6 + .2 * (k % 2), "#6d8c34", shape="bush", top="#d0a830") for k in range(8)] + clump(12.0, 15.0, 3.6, 3.0, "#6d8c3c", "#7a9a48")
    cube(ra, "439609915", "Połowa bliźniaka z pustaków z balkonami z desek, ul. Rajgrodzka", "the right half of the pair with the yellow seam, left in white blocks: white and brown frames, two balconies with planks stained red-brown and a big dish to Rajgrodzka, two with dark planks to Wiśniowa; yellow topinambur behind rusty-red pales." + where,
         [22.9581625, 53.8505156], 7.6, 12.2, 12.2, 9.8, 12.2, bare, cherry, WHITE, [(1.8, 1.3, 8.5, 9.1, 1, choc), (5.9, 1.3, 8.5, 9.1, 1, choc), (1.9, 2.0, 6.4, 7.8, 2), (5.5, 2.9, 5.6, 7.7, 3), (1.9, 2.1, 3.6, 5.0, 2, choc), (5.5, 2.9, 2.9, 5.0, 3, choc), (5.7, 2.2, 1.2, 2.2, 2, choc)], b, pattern="brick",
         decks=((3.3, 7.9, 5.5, 1.1, "boards", "#7a4034", "#8a6a5c"), (3.3, 7.9, 2.8, 1.1, "boards", "#7a4034", "#8a6a5c")), back=[(5.4, 1.2, 8.45, 9.0, 1, choc), (1.7, 1.2, 8.45, 9.0, 1, choc), (5.1, 2.8, 5.7, 7.8, 3), (1.6, 1.9, 6.3, 7.8, 2), (5.1, 2.8, 3.0, 5.1, 3, choc), (1.6, 2.0, 3.7, 5.1, 2, choc)],
         bdecks=((3.1, 7.5, 5.5, 1.1, "boards", "#3f302c", "#5a4a44"), (3.1, 7.5, 2.8, 1.1, "boards", "#3f302c", "#5a4a44")), chimneys=[(.7, 6.2, 13.2)], chimney="#d8d4c8", low=[(9, 12, -1, 0, .05)], free=[(4.0, .8, 6.4, 7.4), (8.4, .8, 6.4, 7.4)], seen="both fronts")
    # cream and chestnut
    shell, plum, chest = "#e6d5c2", "#6d4a44", "#a0593c"
    b = [slab(t - .95, t + .95, -.03, 0, y - .1, y + 1.55, "#f0ece4") for t in (6.9, 1.9) for y in (3.35, 6.05)] + windows([(6.9, 1.35, 6.1, 7.4, 2), (1.9, 1.3, 6.1, 7.4, 2), (6.9, 1.35, 3.4, 4.8, 2), (1.9, 1.3, 3.4, 4.8, 2)], choc, -.04) + [slab(-.05, .06, -.08, 0, 0, 8.4, plum)] + [sheet(4.6 + 1.2 * k, 5.5 + 1.2 * k, 1.3, 2.4, 9.2, 9.65, "#3f4850", over=0, thick=.06) for k in range(3)]
    b += lift(thujas(2.0, 8.8, -5.6, 3.0, 6, ("#4f8034", "#5a8a3c"), .9) + thujas(9.0, 10.6, -5.8, 4.6, 2, ("#4f8034",), 1.1), .4) + tree(12.0, -6.8, 5.0, 1.3, 6.2, ("#6d8c3c", "#7a9a48", "#5f7f34")) + lift(lane((2.6, -6.6), (8.6, -6.6), "boards", "#a5844c", None, None, 1.6, 3.0), .5)
    b += [slab(.3, 6.0, 9.15, 13.6, 0, 2.7, "#dcdad4"), slab(.3, 6.0, 13.55, 13.62, 2.8, 3.75, "#7a4838", pattern="timber"), slab(.2, 6.1, 9.2, 13.7, 5.15, 5.3, "#5a3a34"), *(slab(t, t + .14, 13.4, 13.54, 2.7, 5.15, "#5a3a34") for t in (.4, 3.1, 5.8)), slab(.2, 6.1, 13.6, 13.75, 5.05, 5.3, "#5a3a34")]
    b += [slab(6.0, 6.9, 13.2 - .36 * k, 13.56 - .36 * k, 0, 2.7 * (k + 1) / 11, "#7a4838") for k in range(10)] + lane((12.4, 24.2), (6.4, 24.2), "iron", "#2f3034", "#d5cbb8", None, 1.7, 3.0, "#b5a894", wide=.6) + [thujas(8.0 + 1.3 * k, 8.1 + 1.3 * k, 21.6, 6.0 + .4 * (k % 2), 1, ("#4a7a34", "#558640"), 1.5)[0] for k in range(5)]
    cube(ra, "439610314", "Kremowa połowa bliźniaka z białymi ramami, ul. Rajgrodzka", "the left half of a pair: smooth shell-cream render, brown windows in broad white surrounds, no attic openings but skylights in the plum-brown roof; to Wiśniowa a terrace on a white ground floor with a brown boarded balustrade under a pergola and stairs beside it; a row of small thujas and golden boards along Rajgrodzka. The two advertising banners on the fence are left out." + where,
         [22.9583429, 53.8504315], 9.3, 13.7, 9.1, 8.7, 10.5, shell, plum, choc, [], b, mirror=True, back=[(1.7, .7, 6.9, 8.0, 1), (3.6, .7, 6.2, 7.3, 1), (6.4, 1.4, 5.9, 7.3, 2), (6.4, 1.5, 3.4, 4.8, 2), (3.4, 1.4, 2.9, 4.8, 2)], chimneys=[(2.4, 5.4, 11.3)], chimney="#b5a58c", low=[(-1, 12, 9.12, 15, .05)], free=[(3.0, .8, 6.1, 7.2), (6.0, .8, 3.4, 4.6)], seen="both fronts")
    b = [slab(.55 + .87 * k, .61 + .87 * k, -.025, 0, .3, 8.6, "#e4ddd0") for k in range(11)] + [slab(0, .12, -.03, 0, 0, 8.6, "#d8c8b0")] + clump(1.6, -6.2, 3.0, 2.4, "#5a8038", "#6d9040", .5) + clump(4.6, -6.6, 3.4, 1.9, "#8a8a4c", "#6d8c3c", .5) + clump(8.4, -6.8, 3.4, 1.8, "#8a7a4c", "#7a8c44", .5)
    b += flight(8.6, 6.4, .2, 2.2, -1.2, -.3, "#c0b8ac", 8, "#c8c4bc") + spruce(-2.0, 21.6, 3.8, 5.6, "#5a7a3c") + tree(8.2, 20.4, 5.0, 1.0, 6.8, ("#6d8c3c", "#7a9a48", "#5f7f34")) + lane((9.4, 24.2), (-.8, 24.2), "lattice", "#7a3a34", None, None, 1.7, 2.6) + [slab(1.0 + 1.5 * k, 2.9 + 1.5 * k, 22.8, 23.8, 0, 1.9 + .2 * (k % 2), "#5a7a34", shape="bush", top="#6d8c44") for k in range(5)]
    cube(ra, "439610176", "Kasztanowa połowa bliźniaka w białe prążki, ul. Rajgrodzka", "the right half of a pair, clad in chestnut-brown sheets with thin white upright strips, a red roof, two long balconies with pale iron, the lower one with stairs to the garden, a white side wall and a tall rear wing; bushes before it, a red lattice in ivy along Wiśniowa." + where,
         [22.9584569, 53.8503830], 9.3, 13.8, 9.2, 8.7, 10.5, chest, "#a84a3c", WHITE, [(3.2, 1.0, 7.7, 8.2, 1), (7.5, 1.0, 7.7, 8.2, 1), (3.5, 2.3, 5.9, 7.3, 3), (7.5, 1.6, 6.0, 7.3, 2), (3.9, 1.6, 2.9, 4.7, 2, choc), (7.4, 1.6, 3.3, 4.7, 2, choc)], b, decks=((.4, 9.6, 5.0, 1.1, "iron", "#d0ccc4", "#d8d2c8"), (.4, 6.6, 2.3, 1.1, "iron", "#d0ccc4", "#d8d2c8")),
         tails=((0, 5.8, 13.82, 8.2),), chimneys=[(.5, 5.0, 11.4), (2.8, 5.0, 11.3)], chimney="#c8b8a0", side_color="#e6e2da", tail_wall="#dcd8ce", back_wall="#dcd8ce", free=[(3.0, .8, 6.0, 7.0), (6.0, .8, 3.4, 4.4)], rear=[(3.0, 1.6, 5.6, 1.4)], seen="the front and a corner of the back")
    # sage
    sage, brickr = "#a9bfae", "#8a4438"
    b = [slab(t, t + .16, -1.07, -.94, 0, 4.7, "#8a5a48") for t in (2.86, 8.03)] + [slab(-.0, .6, -.02, 0, 0, .8, "#9a6a5c"), slab(8.1, 9.8, 5.6, 7.9, 0, .25, "#a59a90"), sheet(8.05, 10.0, 5.4, 8.1, 3.1, 2.6, brickr, axis="t", over=0), *posts((9.7,), 5.66, 2.6, brickr), *posts((9.7,), 7.7, 2.6, brickr), slab(8.1, 8.16, 6.2, 7.2, .25, 2.4, "#7a3a30")]
    b += lift([dict(shape="column", rect_m=[t, t + 1.7, -5.0, -3.3], from_m=0, to_m=y, color="#4f7a34", top="#5a8a3c") for t, y in ((4.6, 2.6), (10.8, 2.4), (12.8, 2.7))] + clump(7.4, -4.6, 2.2, 1.2, "#d09a3c", "#c86a4a") + spruce(1.0, -6.6, 5.0, 10.4, "#3f5a40") + lane((-1.0, -8.0), (9.6, -8.0), "iron", "#2c2d30", None, ("#b5786a", .25), 1.4, 2.7) + lane((9.6, -8.0), (15.0, -8.0), "iron", "#2c2d30", None, None, 1.4, 2.7), .8)
    b += [slab(-.0, 5.4, 13.42, 14.8, 4.5, 4.7, "#4a3630"), slab(-.2, 5.6, 13.0, 15.0, 7.2, 7.36, "#3f302c"), *(slab(t, t + .14, 14.6, 14.74, 4.7, 7.2, "#3f302c") for t in (.05, 2.6, 5.2))] + grid(((5.4, 14.75), (0, 14.75)), 0, 5.4, 4.7, .95, "iron", "#3f302c") + window_on(((5.5, 13.42), (0, 13.42)), 2.6, 1.8, 2.9, 4.2, WHITE) + window_on(((5.5, 13.42), (0, 13.42)), 1.6, 1.0, 4.9, 6.7, WHITE, across=1) + window_on(((5.5, 13.42), (0, 13.42)), 3.7, 1.2, 4.9, 6.7, WHITE)
    b += pots(.6, 4.6, 14.0, 6.6, 3, "#c84a5a", "#5a8a40") + lane((11.4, 23.3), (.6, 23.3), "iron", "#2c2d30", "#c8b0a0", ("#a59a90", .15), 1.35, 3.2, "#a5583f", wide=.7) + [slab(1.0, 3.6, 20.2, 22.4, 0, 2.6, "#5f8a34", shape="bush", top="#7a9a3c")]
    cube(ra, "439610192", "Szałwiowa połowa bliźniaka, ul. Rajgrodzka", "the right half of a pair: sage-green render with white windows, two long balconies with dark brown pales, a red porch on the side; to Wiśniowa a wing nearly as tall, with a balcony under a dark timber roof hung with flowers; clipped columns of thuja and a tall spruce. The other half is hidden behind spruces on both streets." + where,
         [22.9590504, 53.8501442], 8.1, 13.4, 9.1, 8.5, 10.1, sage, "#8a4a40", WHITE, [(2.6, 1.1, 7.45, 8.0, 1, "#8a8a84"), (6.0, 1.1, 7.45, 8.0, 1, "#8a8a84"), (3.0, 2.3, 4.9, 6.9, 3), (6.3, 1.8, 5.6, 6.95, 2), (3.2, 2.0, 2.3, 4.2, 2), (6.4, 1.6, 2.9, 4.2, 2)], b, decks=((.1, 8.3, 4.75, 1.1, "pales", "#5a3a34", "#6d4a44"), (.1, 8.3, 2.15, 1.1, "pales", "#5a3a34", "#6d4a44")),
         tails=((0, 5.5, 13.4, 7.7),), chimneys=[(.6, 5.0, 11.0)], chimney="#8f8a84", free=[(6.0, 1.0, 6.4, 7.2), (8.2, 1.3, 5.7, 7.0), (6.0, 1.0, 3.6, 4.4), (8.2, 1.3, 3.2, 4.4)], seen="both fronts and the right side")
    # the old brick cottage
    bricky, eternit, cement = "#b5684a", "#8f8c86", "#b0a898"
    b = saddle(0, 10.1, 2.25, 6.5, 10.4, 3.35, 7.4, 3.5, 2.6, bricky, eternit, .4, (.25, .25)) + [slab(3.6, 6.65, .02, 2.3, 0, 3.05, cement), slab(3.45, 6.8, -.12, 2.3, 3.05, 3.2, "#8a5a4c"), slab(3.9, 6.4, -.0, .02, 1.0, 2.75, "#d0ccc0")]
    n = 6
    b += [slab(4.4, 6.35, -.04, -.0, 1.05, 2.7, WHITE), slab(4.48, 6.27, -.06, -.03, 1.13, 2.62, "#59636a")] + [slab(4.48 + 1.79 * k / n - .02, 4.48 + 1.79 * k / n + .02, -.08, -.04, 1.13, 2.62, WHITE) for k in range(1, n)] + [slab(4.48, 6.27, -.08, -.04, 1.13 + 1.49 * k / 4 - .018, 1.13 + 1.49 * k / 4 + .018, WHITE) for k in range(1, 4)] + [slab(4.3, 6.45, -.14, 0, .9, 1.02, "#d8d4c8")]
    b += windows([(2.35, 1.35, 1.15, 2.55, 2), (8.15, 1.25, 1.15, 2.6, 2)], WHITE, 2.25) + [slab(t - .85, t + .85, 2.12, 2.25, 1.0, 1.12, WHITE) for t in (2.35, 8.15)] + [slab(-.0, .1, 2.15, 2.25, 0, 3.3, "#5a4038"), slab(10.0, 10.1, 2.15, 2.25, 0, 3.3, "#5a4038")]
    b += [sheet(-.25 + .5 * j, -.25 + .5 * j + .02, 1.95, 6.4, 3.35 - .3 * .953 + .155, 7.4 - .1 * .953 + .155, "#7a7670", over=0, thick=.012) for j in range(1, 21)] + [sheet(-.25, 10.35, d, d + .03, 3.35 + (d - 2.25) * .953 + .155, 3.35 + (d + .03 - 2.25) * .953 + .155, "#7a7670", over=0, thick=.012) for d in (2.6, 3.3, 4.0, 4.7, 5.4, 6.1)]
    b += clump(1.0, -.8, 3.0, .9, "#7a9a48", "#8aa858", .3) + clump(8.6, -.6, 4.0, 1.0, "#7a9a48", "#8aa858", .3) + clump(12.8, -1.2, 4.6, 3.6, "#5f8038", "#6d9040", .3) + clump(15.6, -2.4, 4.0, 3.0, "#6d8c3c", "#7a9a48", .3) + lift(lane((-6.0, -.8), (-.6, -.8), "iron", "#4a4a4c", None, None, 1.35, 2.7), .4)
    b += window_on(left(10.4), 3.0, 1.0, 1.2, 2.5, WHITE) + window_on(left(10.4), 4.6, .9, 4.6, 5.7, WHITE) + window_on(side(10.1, 10.4), 4.4, .9, 4.6, 5.7, WHITE) + [on(((3.6, 13.4), (0, 13.4)), 1.2, 2.2, .4, 2.4, "#8a5038", out=.05), slab(1.0, 2.8, 13.4, 14.6, 0, .4, "#a5583f")]
    old("439609659", "Stary domek z cegły z betonową werandą, ul. Rajgrodzka", "a single-storey cottage of plain orange brick without any bands under a steep roof of old grey asbestos lozenges; before its middle stands a flat-roofed porch of bare cement with one wide window of small panes, white windows on thick sills at both sides; grass grows to the wall. The back was seen past trees from Wiśniowa in August 2024.",
        [22.9592808, 53.8499646], 10.2, 13.4, colors(bricky, eternit, WHITE, "#8f8a80", chimney="#b5b0a4"), 2.6, [flat([.3, 9.9, 2.6, 10.1], eternit, 2.65)], b, party=False, low=[(-1, 12, -1, 2.25, .05), (-1, 3.62, 10.42, 15, 4.0), (3.62, 12, 10.42, 15, .05)], chimneys=[(5.4, 6.5, 8.3)], outer=(), rear=(), seen="the front", over=.05, walls="brick", facades=dict(left=dict(plain=True)))
    # olive and white
    olive, tar, lead, brick41 = "#a3a06a", "#2e2624", "#c4c2c4", "#b8807a"
    b = hedge(-1.2, 8.2, -9.4, 1.5, .8, 2.6, ("#6d8438", "#8a8a3c", "#5f7a34"))
    b += [slab(.0, 3.9, 9.0, 14.9, 3.3, 5.9, olive), slab(.0, 3.9, 9.0, 14.88, 0, 3.3, "#c8c6c0"), slab(3.9, 6.4, 9.0, 12.0, 0, 5.9, olive), slab(-.02, 4.05, 14.86, 14.95, 6.0, 6.95, tar, pattern="timber"), slab(3.95, 4.1, 12.1, 14.9, 6.0, 6.95, tar, pattern="timber"), slab(4.1, 6.5, 12.0, 12.08, 6.0, 6.95, tar, pattern="timber"), slab(6.4, 6.5, 9.0, 12.0, 6.0, 6.95, tar, pattern="timber")]
    b += window_on(((3.9, 14.9), (0, 14.9)), 2.2, 1.9, 3.9, 5.5, choc) + window_on(((6.4, 12.0), (3.9, 12.0)), 1.2, .95, 4.1, 5.5, WHITE, across=1) + [slab(.6, 3.2, 14.88, 14.95, .1, 2.6, "#a59a90", pattern="timber_upright")]
    b += hedge(-.4, 3.8, 17.0, 1.5, 0, 2.3, ("#7a9a34", "#6d8c30")) + [slab(7.6, 10.4, 15.6, 16.6, .1, 1.6, "#a5784c", pattern="timber")] + clump(6.0, 18.4, 2.2, 2.0, "#c8a83c", "#8a9a3c") + lane((12.6, 23.9), (5.0, 23.9), "boards", "#6a4238", red, (red, .3), 1.6, 3.8, "#8a4438", wide=.55) + lane((3.8, 23.9), (.4, 23.9), "iron", "#2a2a2c", "#a05a4c", None, 1.7, 3.4, "#8a4438", wide=.6)
    cube(ra, "439610428", "Oliwkowa połowa bliźniaka z czarnym tarasem, ul. Rajgrodzka", "the left half of a pair of three-storey cubes, olive green, with a black boarded balcony and white windows to Rajgrodzka behind a tall hedge; to Wiśniowa an olive wing on a pale ground floor carrying a terrace behind black boards, brown pales between brick piers." + where,
         [22.9612048, 53.8492358], 8.0, 14.9, 9.0, 10.3, 12.7, olive, "#a8584a", WHITE, [(6.1, .95, 9.2, 9.8, 1), (1.6, .95, 9.2, 9.8, 1), (6.1, 1.7, 7.1, 8.6, 2), (1.6, 2.1, 6.4, 8.6, 2), (6.1, 1.7, 4.3, 5.8, 2), (1.6, 2.2, 3.7, 5.8, 3)], b, mirror=True, back=[(1.9, .85, 9.2, 9.8, 1), (5.6, .85, 9.2, 9.8, 1), (3.0, 1.0, 6.1, 8.2, 1, choc), (5.6, 1.4, 6.9, 8.2, 2)], decks=((-.0, 4.0, 6.3, 1.0, "boards", "#4a302a", "#5a3a32"), (-.0, 4.0, 3.5, 1.0, "boards", "#4a302a", "#5a3a32")),
         low=[(-1, 9.5, 9.02, 16, .05)], chimneys=[(6.4, 4.4, 12.6)], chimney="#d8d2c6", hip=3.0, seen="both fronts", free=[(3.0, .8, 7.0, 8.0), (6.4, .8, 7.0, 8.0)])
    b = hedge(-.2, 12.8, -9.4, 1.5, .8, 2.5) + [slab(0, 3.6, 9.0, 14.9, 0, 3.15, brick41), slab(0, 3.6, 9.0, 14.9, 3.15, 6.3, lead), wedge(0, 3.6, 9.0, 14.9, 6.3, 7.1, 6.6, lead)] + [sheet(-.0, 3.8, 9.02, 15.2, 7.15, 6.62, "#8a5a50", over=0, thick=.16), slab(3.6, 7.9, 9.02, 11.0, 0, 3.1, brick41), slab(3.6, 7.9, 9.02, 11.0, 3.1, 6.0, lead), slab(3.6, 8.0, 9.02, 11.1, 6.0, 6.12, "#8a8488")]
    K = ((7.9, 11.0), (3.6, 11.0))
    b += grid(K, 0, 4.2, 6.12, .95, "iron", "#2e2e32") + window_on(((3.6, 14.92), (0, 14.92)), 1.8, 2.2, 4.0, 5.6, WHITE) + [slab(.4, 3.4, 14.92, 14.97, .05, 2.75, WHITE), slab(.55, 3.25, 14.96, 15.0, .05, 2.6, "#4a322c", pattern="timber_upright")] + window_on(K, 2.2, 2.0, 3.7, 5.3, WHITE) + window_on(K, 2.2, 2.0, .8, 2.4, WHITE) + thujas(6.6, 6.7, 12.0, 1.6, 1, ("#5a8a3c",), .7) + dish(5.2, .4, 11.9, .4)
    b += lane((13.2, 23.9), (6.0, 23.9), "iron", "#2a2a2c", "#a05a4c", (red, .15), 1.7, 3.5, "#8a4438", wide=.75) + thujas(9.4, 12.6, 20.6, 6.4, 3, ("#4a7034", "#5a7a38"), 2.0) + clump(8.2, 20.4, 2.6, 3.2, "#8a9a34", "#9aa83c") + [slab(7.7, 9.6, 14.6, 16.6, 0, 2.2, "#3f5a4a")]
    cube(ra, "439610406", "Biała połowa bliźniaka z różowym parterem od ogrodu, ul. Rajgrodzka", "the right half of the pair with the olive house: white to Rajgrodzka with a silver sheet roof and one black iron balcony above the hedge; to Wiśniowa it is grey over a dusty-pink ground floor, with a wing under a slanting roof over the garage and a terrace beside it; black iron between brick-pink piers." + where,
         [22.9613062, 53.8491955], 8.0, 14.9, 9.0, 10.3, 12.7, "#eceae6", "#b5b5b2", WHITE, [(2.5, 1.0, 9.2, 9.8, 1), (6.2, .9, 9.2, 9.8, 1), (2.4, 2.1, 6.5, 8.6, 2), (6.2, 1.7, 7.0, 8.6, 2), (2.5, 2.2, 4.2, 5.8, 3), (6.2, 1.7, 4.2, 5.8, 2)], b, back=[(5.9, .95, 9.1, 9.75, 1), (2.0, .95, 9.1, 9.75, 1), (4.5, 1.1, 6.2, 8.3, 1)], back_wall=lead, decks=((1.0, 4.4, 6.3, 1.0, "iron", "#2e2e32", "#c5c2bc"),),
         low=[(-1, 9.5, 9.02, 16, .05)], chimneys=[(5.8, 4.4, 12.8)], chimney="#cfc8bc", hip=3.0, side_color="#e4e2de", seen="both fronts", free=[(6.6, .8, 7.0, 8.0)])
    # blocks and lilac grey
    tuff, lilac, brownr = "#d9ccb4", "#b0a6a4", "#8a5a4c"
    b = tree(1.4, -10.0, 6.6, 2.4, 11.5, ("#8aa05a", "#a5b070", "#7a9450")) + lift(spruce(6.4, -9.6, 5.4, 11.0, "#4f6a40"), .4) + [slab(.2, 7.0, 11.66, 13.8, 2.5, 2.7, "#8a9298"), slab(.2, 7.0, 13.7, 13.8, 2.7, 3.5, "#a5acb0")] + [slab(t, t + .1, 13.6, 13.7, 0, 2.5, "#6d7276") for t in (.4, 3.4, 6.7)] + lane((7.2, 24.3), (.2, 24.3), "pales", "#33302e", "#cfc6b4", None, 1.6, 6.0, "#a59a88", wide=.7) + lane((11.0, 24.3), (7.4, 24.3), "boards", "#5a3230", None, ("#b0a89c", .2), 1.8, 3.4) + clump(3.6, 15.0, 3.4, 1.9, "#a5b040", "#8a9a3c")
    cube(ra, "439610080", "Połowa bliźniaka z piaskowych pustaków, ul. Wiśniowa od podwórza", "the right half of a pair of three-storey cubes, left in sandy blocks with smooth white surrounds round the windows, under a brown sheet roof; a tin veranda at the back, dark pales between piers of cream blocks along Wiśniowa. The front to Rajgrodzka is hidden by a willow and spruces and follows the usual design of the row." + where,
         [22.9619008, 53.8489476], 7.5, 11.6, 11.6, 10.3, 12.9, tuff, brownr, WHITE, [(2.0, 1.1, 9.2, 9.8, 1), (5.4, 1.1, 9.2, 9.8, 1), (2.0, 1.9, 7.1, 8.6, 2), (5.4, 1.9, 6.4, 8.6, 2), (2.0, 1.9, 4.3, 5.8, 2), (5.4, 1.9, 3.7, 5.8, 2)], b, pattern="brick", decks=((3.4, 7.4, 6.3, 1.0, "iron", "#5a4a44", "#c5bcae"), (3.4, 7.4, 3.5, 1.0, "iron", "#5a4a44", "#c5bcae")),
         back=[(5.5, 2.1, 8.6, 9.2, 3), (1.9, 2.1, 8.6, 9.2, 3), (5.5, 1.9, 6.4, 7.95, 2), (1.9, 2.0, 6.4, 7.95, 2), (5.5, 1.9, 3.7, 5.3, 2), (1.9, 2.0, 3.7, 5.3, 2)], chimneys=[(.7, 5.4, 14.0)], free=[(5.8, .9, 7.0, 7.8), (5.8, .9, 4.2, 5.2)], seen="the back and the right side", chimney="#8a5a4c", hip=3.0)
    b = lift(spruce(4.6, -9.4, 5.6, 12.4, "#466239"), .4) + hedge(-.2, 9.6, 22.4, 1.6, 0, 4.0, ("#5a8a34", "#4f7a30", "#648f3a")) + lane((9.4, 24.3), (.2, 24.3), "pales", "#33302e", "#cfc6b4", None, 1.6, 3.0, "#a59a88", wide=.7) + [slab(.1, 3.6, 11.6, 17.4, 0, 2.55, lilac), sheet(.0, 3.7, 11.6, 17.5, 2.75, 2.6, "#8a8a88", over=0)]
    cube(ra, "439610351", "Liliowoszara połowa bliźniaka za wysokim żywopłotem, ul. Wiśniowa od podwórza", "the left half of the pair with the sandy blocks: smooth lilac-grey render with chocolate windows, a long low range behind; a hedge as high as the first floor along Wiśniowa. The front to Rajgrodzka is hidden by a willow and spruces and follows the usual design of the row." + where,
         [22.9618081, 53.8489867], 7.4, 17.5, 11.6, 10.3, 12.9, lilac, brownr, choc, [(2.0, 1.1, 9.2, 9.8, 1), (5.4, 1.1, 9.2, 9.8, 1), (2.0, 1.9, 7.1, 8.6, 2), (5.4, 1.9, 6.4, 8.6, 2), (2.0, 1.9, 4.3, 5.8, 2), (5.4, 1.9, 3.7, 5.8, 2)], b, decks=((3.4, 7.4, 6.3, 1.0, "iron", "#5a4a44", "#c5bcae"), (3.4, 7.4, 3.5, 1.0, "iron", "#5a4a44", "#c5bcae")),
         back=[(1.8, 1.25, 8.6, 9.25, 1), (5.2, 1.15, 8.6, 9.25, 1), (1.8, 1.9, 6.4, 7.9, 2), (5.3, 2.0, 6.4, 7.9, 2), (1.8, 1.9, 3.7, 5.1, 2), (5.3, 2.0, 3.7, 5.1, 2)], chimneys=[(1.2, 6.6, 14.0)], free=[(5.8, .9, 7.0, 7.8)], seen="the back and the edges of the front", mirror=True, chimney="#8a5a4c", hip=3.0)
    # white ribs and butter with canopies
    ribs, butterc = "#ecebe8", "#e6d9b8"
    b = [slab(.0, 7.5, -.012, 0, .915 + .62 * k, .94 + .62 * k, "#c5c4c0") for k in range(14)] + [slab(0, .5, -.03, 0, 0, 9.5, "#d0b0a0")] + dish(3.0, -.4, 7.6, .5) + leaves(2.8, 4.0, .4, 5.8, -.5, ("#6d8c3c", "#7a9a48", "#c86a4a", "#5f7f34"))
    b += lift(hedge(-.2, 9.6, -7.6, 1.5, 0, 2.2, ("#8aa838", "#7a9a34")) + [dict(rect_m=[.6, 3.4, -9.2, -6.6], from_m=0, to_m=2.5, shape="bush", color="#5f8a34", top="#6d9a40")], .3) + hedge(-.4, 10.4, 22.2, 1.4, 0, 2.7, ("#5a8a34", "#648f3a")) + lane((10.8, 23.9), (-.4, 23.9), "pales", "#6d4a3c", None, ("#b0a89c", .2), 1.6, 2.8)
    cube(ra, "439610126", "Biała połowa bliźniaka z szarymi balkonami, ul. Rajgrodzka", "the left half of a pair: white, ruled with thin level lines, white windows, two balconies with weathered grey pales, a dish and a creeper between them, a golden-green hedge; plain white to Wiśniowa." + where,
         [22.9621060, 53.8488636], 7.5, 11.4, 11.4, 9.6, 11.9, ribs, brownr, WHITE, [(5.3, .95, 8.4, 8.95, 1), (1.8, .95, 8.4, 8.95, 1), (5.2, 2.4, 6.1, 7.7, 3), (1.7, 1.9, 6.2, 7.7, 3), (5.3, 1.9, 2.9, 4.9, 3), (1.7, 1.9, 3.5, 4.9, 3)], b, mirror=True, decks=((3.1, 7.8, 5.35, 1.1, "pales", "#a59e96", "#b5aea4"), (3.1, 7.8, 2.5, 1.1, "pales", "#a59e96", "#b5aea4")),
         back=[(1.7, 1.0, 8.3, 8.9, 1), (5.1, .95, 8.3, 8.9, 1), (1.7, 1.45, 6.2, 7.6, 2), (5.0, 1.35, 6.2, 7.6, 2), (1.7, 1.45, 3.5, 4.9, 2), (5.0, 1.35, 3.5, 4.9, 2)], chimneys=[(.5, 5.2, 12.8)], chimney="#8a5a4c", hip=2.6, free=[(5.4, .9, 6.4, 7.4)], seen="both fronts")
    b = [slab(3.3, 7.75, -1.4, 0, 7.75, 7.88, "#4f3a34"), *(slab(3.3 + .32 * k, 3.46 + .32 * k, -1.42, -1.38, 7.45, 7.8, ("#4f3a34", "#e0d4bc")[k % 2]) for k in range(14)), *(slab(3.3 + .32 * k, 3.46 + .32 * k, -1.2, -1.16, 4.75, 5.15, ("#4f3a34", "#e0d4bc")[k % 2]) for k in range(14)), slab(7.18, 7.4, -.03, 0, 0, 9.5, "#8a4a3c"), slab(0, .16, -.03, 0, 0, 9.5, "#c8a898")] + pots(3.7, 7.4, -1.3, 6.2, 4, "#d86a7a", "#5a8a40") + pots(3.7, 7.4, -1.3, 3.3, 4, "#d8c05a", "#5a8a40")
    b += lift([q for t, d, w_, h, c in ((.4, -4.6, 1.8, 1.4, "#c04a3c"), (2.2, -5.0, 1.8, 1.0, "#d0b03c"), (4.0, -4.8, 1.7, 1.0, "#8a3a3a"), (5.6, -5.2, 1.8, 1.1, "#7a8a3c")) for q in clump(t, d, w_, h, c, "#6d8c3c")] + [slab(6.7, 6.85, -5.5, -5.35, 0, 1.2, "#6d5a48"), dict(rect_m=[5.7, 7.9, -6.5, -4.3], from_m=1.0, to_m=2.3, shape="bush", color="#5a7a58", top="#6d8c68")] + lane((.6, -3.6), (13.4, -3.6), "iron", "#3a3432", None, None, 1.4, 2.4), .3)
    b += lane((11.0, 23.9), (2.6, 23.9), "iron", "#2e2b2c", "#e4dcc8", None, 1.65, 4.0, "#7a5a4c", wide=.6) + tree(2.6, 22.2, 5.0, 1.6, 6.6, ("#5f7f38", "#6d8c3c", "#7a8c40")) + hedge(7.6, 10.6, 14.6, 1.4, 0, 2.2, ("#4f7a34", "#5a8a38"))
    cube(ra, "439610142", "Maślana połowa bliźniaka z balkonami pod markizami, ul. Rajgrodzka", "the right half of the pair: butter-coloured render with honey-orange frames and a brick-red strip at the corner, two balconies of black iron full of flowers, each under a canopy with a striped edge; a garden of clipped barberries behind black iron, to Wiśniowa white piers and wrought iron." + where,
         [22.9621980, 53.8488246], 7.4, 11.4, 11.4, 9.6, 11.9, butterc, brownr, "#a05a34", [(2.0, 1.05, 8.4, 8.95, 1), (5.4, 1.05, 8.4, 8.95, 1), (2.1, 2.0, 6.2, 7.7, 2), (5.4, 2.2, 5.6, 7.6, 3), (2.2, 1.9, 3.5, 4.9, 2), (5.4, 2.2, 2.7, 4.7, 3), (2.3, 1.7, .9, 2.0, 2), (5.5, 2.0, .9, 2.0, 2)], b, decks=((3.4, 7.7, 5.35, 1.15, "iron", "#2e2b2c", "#a58a78"), (3.4, 7.7, 2.5, 1.15, "iron", "#2e2b2c", "#a58a78")),
         back=[(2.2, .95, 8.3, 8.9, 1), (5.4, .95, 8.3, 8.9, 1), (2.1, 1.45, 6.3, 7.7, 2), (5.3, 1.45, 6.3, 7.7, 2), (2.1, 1.45, 3.5, 4.9, 2), (5.3, 1.45, 3.5, 4.9, 2)], chimneys=[(1.4, 5.2, 12.8)], chimney="#c08a5c", hip=2.6, free=[(4.0, .9, 6.4, 7.4), (7.4, .9, 3.6, 4.6)], seen="both fronts")
    # the garages behind that pair
    wi, cocoa = street("ulica Wiśniowa"), "#5a3a36"
    for way, name, what, anchor, w, D, wall, mirror, decor in (
            ("439610296", "Garaż pod brązowym okapem, ul. Wiśniowa", "a white garage at the end of the garden, half of a pair under one low roof with a deep dark brown fascia, seen over a hedge; the gate is a guess", [22.9622910, 53.8490096], 6.3, 8.9, "#e6e2da", False, gate(3.0, 2.6, 2.3, "#6d4a3c")),
            ("439610096", "Garaż w kremowym sidingu, ul. Wiśniowa", "the other half of the pair of garages, clad in cream siding, half hidden by a cherry tree; the gate is a guess", [22.9623666, 53.8489793], 5.9, 9.2, "#e4dcc8", True, gate(3.0, 2.6, 2.3, "#5a3a30"))):
        b = [sheet(.0, w, .3, D - .1, 3.42, 2.95, cocoa, axis="t", over=.0, thick=.14), sheet(-.0, w + .3, -.75, .3, 3.4, 2.93, cocoa, axis="t", over=0, thick=.2), wedge(0, w, .05, D - .1, 2.7, 3.38, 2.9, wall, axis="t")]
        wi(way, name, what + ".", anchor, w, D, colors(wall, cocoa, WHITE, "#a59a8c"), 2.75, [flat([.2, w - .2, .3, D - .3], cocoa, 2.8)], b + decor, mirror=mirror, outer=(), over=.05, seen="the top of the front", **(dict(walls="timber") if mirror else {}))
    # the white workshop
    chalk, tin, slateg = "#e2dfd6", "#4a5058", "#6d7a80"
    b = [wedge(0, 6.1, 0, 10.1, 3.6, 4.0, 5.0, chalk, axis="t", pattern="brick"), sheet(.0, 6.1, .0, 10.1, 4.08, 5.08, tin, axis="t", over=.35, thick=.14), slab(-.38, -.3, -.3, 10.4, 3.75, 3.9, tin), slab(-.05, .03, .15, .25, .0, 3.9, "#8a9094"), slab(-.38, -.03, .15, .25, 3.55, 3.75, "#8a9094")]
    L = left(10.1)
    b += window_on(L, 2.2, 1.5, 1.35, 2.75, choc) + window_on(L, 7.4, 1.6, 1.25, 2.75, choc) + [q for s, h in ((5.6, 2.55), (9.0, 2.6)) for q in (on(L, s - .55, s + .55, .1, h + .06, "#8a969a", out=.03), on(L, s - .48, s + .48, .12, h, slateg, out=.055))] + [on(L, 3.6, 4.4, 3.2, 3.9, "#8a7a68", out=.02)]
    b += [slab(1.9, 2.2, -.02, 0, 2.9, 3.2, "#b56a50"), slab(4.2, 4.5, -.02, 0, 3.2, 3.6, "#9a7a5a"), slab(2.2, 2.9, -.03, 0, .5, 1.1, "#3f3f40"), slab(1.6, 2.2, 6.9, 7.5, 4.6, 6.0, "#c5bfb2", pattern="brick"), slab(4.4, 5.0, 7.4, 8.0, 4.9, 6.3, "#c5bfb2", pattern="brick")]
    b += lane((-3.4, -1.2), (6.0, -1.2), "iron", "#4a4038", None, None, 1.65, 4.7) + [slab(3.2, 4.0, -2.2, -1.5, 0, 1.2, "#5f7a34"), slab(3.15, 4.05, -2.25, -1.45, 1.2, 1.3, "#6d8a3c")] + lane((-10.8, -1.2), (-3.4, -1.2), "mesh", "#3a3a38", None, ("#a59a8c", .15), 1.7, 3.7) + tree(-7.4, .6, 6.4, 1.2, 7.0, ("#5f7a38", "#6d8840", "#7a8c44"))
    wi("439609879", "Biały warsztat z pustaków pod jedną połacią, ul. Wiśniowa", "a low workshop of white sand-lime blocks with its narrow end to the street, under one slanting graphite roof; the long side to the yard has grey-blue plank doors and two barred brown windows, behind stand two block chimneys; brown bars, a wire fence and an old apple tree beside it. The number plate is left out.",
       [22.9594454, 53.8502214], 6.1, 10.1, colors(chalk, tin, choc, "#a59a8c"), 3.62, [flat([.2, 5.9, .2, 9.9], tin, 3.65)], b, party=False, outer=(), rear=(), seen="the end and the long left side", over=.05, walls="brick")
    # the pair with the steep dormer on the garden side
    milk, coral, straw, moss = "#efece5", "#b04a40", "#e0d9b8", "#b0b59c"
    b = hedge(-.4, 11.0, -9.2, 1.6, .6, 4.0, ("#6d8c34", "#7a963c", "#5f7f30", "#8a8a40")) + dish(.3, -.5, 7.3, .6) + [slab(.2, 6.0, 9.95, 15.3, 0, 4.9, straw), slab(.1, 6.1, 9.95, 15.4, 4.9, 5.05, "#8a8480")] + window_on(((6.0, 15.3), (.2, 15.3)), 4.9, 1.7, 3.1, 4.5, WHITE) + [slab(1.0 + .7 * k, 1.7 + .7 * k, 17.0, 17.5, 0, 1.6 - .2 * (k % 3), "#dcd8cc", pattern="brick") for k in range(5)]
    b += lane((9.4, 23.6), (.4, 23.6), "none", "#8a8a84", None, ("#a5a098", .3), .6, 3.0) + [slab(3.0, 9.0, 16.2, 21.6, 0, 3.0, "#5a3a34", pattern="timber_upright"), sheet(2.7, 6.0, 15.9, 21.9, 3.0, 4.6, "#b5b8b8", axis="t", over=0), sheet(6.0, 9.3, 15.9, 21.9, 4.6, 3.0, "#b5b8b8", axis="t", over=0), body([(3.0, 2.9), (9.0, 2.9), (6.0, 4.5)], 16.2, 21.6, "#5a3a34", pattern="timber_upright"), slab(2.94, 9.06, 16.1, 21.7, 0, .35, "#a59a90")]
    cube(ra, "439610171", "Biała połowa bliźniaka z drewnianą szopą od Wiśniowej, ul. Rajgrodzka", "the left half of a pair of three-storey cubes: white with white windows and a coral-red roof, a long balcony of thin iron and a big dish to Rajgrodzka above a hedge five metres tall; to Wiśniowa it is straw-yellow, with a low rear wing, a broken wall of blocks and a dark timber barn under silver sheet, which the map does not have." + where,
         [22.9577528, 53.8506849], 9.1, 15.3, 9.9, 9.4, 11.7, milk, coral, WHITE, [(6.8, 1.15, 8.4, 8.95, 1), (1.8, 1.15, 8.4, 8.95, 1), (6.3, 1.5, 5.6, 7.7, 2), (2.0, 2.6, 6.3, 7.7, 3), (6.3, 1.5, 2.9, 4.9, 2), (2.0, 2.6, 3.5, 4.9, 3)], b, mirror=True, back=[(1.7, .7, 8.3, 8.8, 1), (4.6, .9, 8.3, 8.8, 1), (6.4, .9, 8.3, 8.8, 1), (2.1, 1.6, 6.4, 7.7, 2), (4.5, .9, 6.4, 7.7, 1), (6.0, .9, 6.4, 7.7, 1)], back_wall=straw,
         decks=((.05, 8.6, 5.5, 1.1, "iron", "#5a5a5c", "#c8c4bc"),), low=[(-1, 11, 9.92, 17, .05)], chimneys=[(2.2, 5.4, 12.4), (3.8, 5.4, 12.3)], free=[(3.4, .8, 6.4, 7.4), (6.4, .8, 6.4, 7.4)], seen="both fronts")
    b = thujas(1.0, 7.0, -7.4, 6.6, 6, ("#5a7a34", "#6d8a3c"), 1.5) + thujas(7.2, 11.6, -7.0, 5.0, 4, ("#8a8a3c", "#7a7a38"), 1.5)
    b += [slab(0, 6.2, 9.85, 17.2, 0, 4.55, moss), slab(-.02, 6.22, 9.85, 17.24, 4.55, 5.1, "#a5b5c4"), slab(-.05, 6.28, 9.85, 17.3, 5.1, 5.2, "#5a4a48"), slab(3.2, 3.95, 17.2, 17.36, 0, 4.9, "#a8ac94"), slab(3.2, 3.95, 16.7, 17.36, 5.2, 5.85, "#b05a44", pattern="brick")] + leaves(4.6, 5.7, .2, 2.4, 17.55, ("#5a8a3c", "#6d9a48")) + leaves(2.9, 3.9, .2, 1.6, 17.55, ("#5a8a3c", "#6d9a48"))
    b += [body([(2.0, 5.2), (5.1, 5.2), (5.1, 8.0), (3.55, 10.1), (2.0, 8.0)], 9.8, 12.9, straw), pitch(1.5, 7.45, 3.55, 10.2, 7.0, 13.6, "#6d3a38"), pitch(3.55, 10.2, 5.6, 7.45, 7.0, 13.6, "#6d3a38")] + window_on(((5.1, 12.9), (2.0, 12.9)), 1.55, 1.1, 8.0, 8.6, choc) + window_on(((5.1, 12.9), (2.0, 12.9)), .85, .95, 5.25, 7.4, choc) + window_on(((5.1, 12.9), (2.0, 12.9)), 2.3, .8, 6.0, 7.3, WHITE, across=1)
    b += [q for t0, t1, d in ((0, 6.1, 17.1),) for q in grid(((t1, d), (t0, d)), 0, 1.9, 5.2, 1.0, "iron", "#33302e") + grid(((t1, d), (t0, d)), 4.2, 6.1, 5.2, 1.0, "iron", "#33302e")] + [slab(6.3, 9.2, 9.9, 11.0, 5.2, 5.35, "#b5b0a4")] + grid(((9.15, 10.95), (6.3, 10.95)), 0, 2.85, 5.35, .95, "iron", "#5a5a5c") + lane((12.4, 23.6), (9.0, 23.6), "pales", "#4a3034", "#8a4a44", None, 1.5, 3.4, "#6d3a3a", wide=.6)
    b += lane((7.4, 23.6), (.2, 23.6), "iron", "#2f2f32", None, ("#a59a90", .15), 1.5, 3.4) + [q for k in range(5) for q in clump(6.6 - 1.3 * k, 22.4, 1.7, 1.5 + .3 * (k % 2), "#6d8c34", "#e0b030")] + [slab(6.6, 7.6, 18.0, 20.0, 0, 1.2, "#c8c0ae", pattern="brick")] + thujas(10.4, 13.6, 15.0, 6.6, 3, ("#4f7034", "#5a7a3c"), 1.9)
    cube(ra, "439610364", "Połowa bliźniaka z ostrym szczytem nad tarasem, ul. Rajgrodzka", "the right half of that pair, white to Rajgrodzka behind a wall of tall thujas; the garden side is the odd one: a big blank garage block two storeys high in mossy render with a pale blue band and a chimney down its middle, a terrace on top and over it a little gable as steep as a tent; yellow flowers behind black iron." + where,
         [22.9578656, 53.8506370], 9.1, 17.2, 9.9, 9.4, 11.6, milk, coral, WHITE, [(2.6, 1.15, 8.4, 8.95, 1), (7.6, 1.0, 8.4, 8.95, 1), (2.6, 2.2, 6.3, 7.7, 2), (7.2, 1.5, 5.6, 7.7, 2), (2.6, 2.2, 3.5, 4.9, 2), (7.2, 1.5, 2.9, 4.9, 2)], b, back=[(8.0, .85, 3.5, 5.0, 1), (8.0, .85, 5.4, 7.4, 1), (6.6, .9, 8.3, 8.8, 1)], back_wall=straw, decks=((.05, 8.8, 5.5, 1.1, "iron", "#5a5a5c", "#c8c4bc"),),
         low=[(-1, 11, 9.92, 19, .05)], chimneys=[(2.6, 5.0, 12.6)], chimney="#d8d4c8", free=[(3.4, .8, 6.4, 7.4), (6.4, .8, 6.4, 7.4)], seen="both fronts")


ATTIC = "#4d5a62"                                                             # the glass of the little windows in the gables


def terrace(put, way, name, what, anchor, w, D, kind, mirror, coat, roof, frame, decor=(), *, plain=None, foot="#8f8a84", foot_plain=None, seam=None, door="#5a3a2c", garage="#4a3630", glass="tri", attic=None, surround=None, pent=None, balcony=None, verge=None, soffit="#6d5a4c", chimney="#8a857c",
            upper=None, lower=None, plain_upper=None, plain_lower=None, piers=None, roof_plain=None, edge=None, frames=None, door_at=None, arched=None, dy=0.0, **more):
    """One house of the terraces by Śliwkowa: a bay under a gable that overhangs the porch and beside it a plain bay with the garage.
    kind "half": the gable is shared with the next house and its ridge stands on the party wall at the left; "full": a gable of its own at the
    free end; "flat": the same bay at the free end without a gable. `decor` is written as seen from the street. Windows are (width, sill, head, lights); `pent` = (t0, t1, reach, colour)
    is a little roof over the ground floor, `balcony` = (kind, colour, reach) the one before the plain bay."""
    g, back, e = 3.1, D - .2, 8.5 + dy
    a, z = (0, g) if kind == "half" else (w - g, w)
    p0, p1 = (g, w) if kind == "half" else (0, w - g)
    plain, verge, foot_plain, piers = plain or coat, verge or roof, foot_plain or foot, piers or foot
    mid, pm, c = (a + z) / 2, (p0 + p1) / 2 + (.05 if kind == "half" else -.05), frames or {}
    b = [slab(p0, p1, .62, .65, 3.0, e - .05, plain)] if plain != coat else []
    if kind == "half":
        top = e + 2.4
        b += [body([(0, 3.0), (g, 3.0), (g, e), (0, top)], 0, 6.4, coat), pitch(0, top + .06, g + .4, e - .24, -.38, 6.6, roof), pitch(0, top - .08, g + .4, e - .38, -.44, -.38, verge, .28)]
    elif kind == "full":
        top = e + 1.6
        b += [body([(a, 3.0), (z - .02, 3.0), (z - .02, e - .1), (mid, top), (a, e - .1)], 0, 6.4, coat), pitch(a - .3, e - .42, mid, top + .06, -.38, 6.6, roof), pitch(mid, top + .06, z + .35, e - .48, -.38, 6.6, roof), pitch(a - .3, e - .56, mid, top - .08, -.44, -.38, verge, .28), pitch(mid, top - .08, z + .35, e - .62, -.44, -.38, verge, .28)]
    else:
        b += [slab(a, z - .02, 0, 1.0, 3.0, e - .1, coat), slab(a - .1, z + .3, -.35, 1.0, e - .1, e + .06, verge)]
    U, M, PU, PM = upper or (1.65, 6.6, 7.95, 2), lower or (1.65, 3.95, 5.25, 2), plain_upper or (1.6, 6.6, 7.9, 2), plain_lower or (1.6, 3.95, 5.25, 2)
    bay, rec = mid + (.12 if kind == "half" else 0), .65
    for t, d, (wide, y0, y1, n), f in ((bay, 0, U, c.get("upper")), (bay, 0, M, c.get("lower")), (pm, rec if plain == coat else .62, PU, c.get("plain_upper")), (pm, rec if plain == coat else .62, PM, c.get("plain_lower"))):
        if surround:
            b.append(slab(t - wide / 2 - .16, t + wide / 2 + .16, d - .03, d, y0 - .14, y1 + .16, surround))
        b += windows([(t, wide, y0, y1, n)], f or frame, d - (.03 if surround else 0)) + [slab(t - wide / 2 - .1, t + wide / 2 + .1, d - .13, d, y0 - .15, y0 - .06, surround or f or frame)]
    L = ((0, 0), (30, 0))
    if glass == "tri" and kind == "half":
        b += [face(L, [(.35, e + .5), (1.45, e + .5), (.35, e + 1.4)], attic or frame, out=.04), face(L, [(.45, e + .58), (1.2, e + .58), (.45, e + 1.2)], ATTIC, out=.06)]
    elif glass == "tri" and kind == "full":
        b += [face(L, [(mid - .5, e + .25), (mid + .5, e + .25), (mid, e + 1.05)], attic or frame, out=.04), face(L, [(mid - .34, e + .33), (mid + .34, e + .33), (mid, e + .88)], ATTIC, out=.06)]
    elif glass == "round":
        b += [arch(mid - .75, mid + .75, e + .1, e + 1.1, attic or frame), arch(mid - .65, mid + .65, e + .18, e + 1.0, ATTIC, out=.05), *(slab(mid + v - .03, mid + v + .03, -.07, 0, e + .18, e + .8, attic or frame) for v in (-.25, .25))]
    elif glass == "square":
        x = mid if kind == "full" else .75
        b += windows([(x, .7, e + .15, e + .7, 1)], attic or frame)
    if seam and kind == "half":
        b.append(slab(0, .3, -.03, 0, 3.0, e + 2.1, seam))
    if edge:
        b += [slab(t, t + .3, -.03, 0, 3.0, e - .35, edge) for t in (a, z - .3)]
    pier = [slab(z - .4 if kind == "half" else a, z if kind == "half" else a + .4, .02, .5, 0, 3.0, piers)] + ([slab(z - .4, z - .01, .02, .5, 0, 3.0, piers)] if kind != "half" else [])
    x = z if kind == "half" else a                                             # where the porch cuts back beside the garage
    b += pier + [slab(x - .014, x + .014, .5, 1.1, 0, 3.0, foot), slab(a, z, 1.06, 1.1, 0, 3.0, foot)] + [slab(p0, p1, .61, .65, 0, 3.0, foot_plain)]
    dt = door_at or (mid - (.35 if kind == "half" else 0))
    b += [slab(dt - .5, dt + .5, 1.0, 1.06, .12, 2.3, door), slab(dt - .12, dt + .12, .97, 1.0, .9, 2.0, "#8a98a0"), slab(a + .03, z - .03, .2, 1.07, 0, .12, "#a59c90")]
    if arched:                                                                # the porch closed by a wall with round openings
        b += [slab(a, z, .1, .2, 0, 3.0, arched[0])] + [arch(t - wide / 2, t + wide / 2, .0 if wide < 1.3 else .05, 2.3, arched[2] if len(arched) > 2 else "#3a302c", d=.1, out=.03) for t, wide in arched[1]]
    if garage:
        b += gate(pm, 2.45, 2.3, garage, d=.58)
    if pent:
        t0, t1, out_, color = pent
        b.append(sheet(t0, t1, .64 - out_, .64, 2.95, 2.95 + .55, color, over=0, thick=.1))
        b.append(slab(t0, t1, .6 - out_, .66 - out_, 2.86, 2.98, color))
    if balcony:
        style, color, reach = balcony
        b += [slab(p0 + .05, p1 - .05, .6 - reach, .62, 3.02, 3.2, "#c5beb0")] + ([slab(p0 + .1, p1 - .1, .64 - reach, .69 - reach, 3.3, 4.2, color)] if style == "glass" else fins(p0 + .1, p1 - .1, .68 - reach, 3.2, 1.0, style, color, ends=reach - .1))
    cover = roof_plain or roof
    if kind == "half":
        parts = [par(0, w, .65, back, e - .05, 11.55 + dy, cover, coat)]
    else:                                                                     # the roof is hipped down to the free side
        parts = [flat([.1, w - .1, .8, back - .1], cover, e)]
        b += halfhip(w, back, e, 11.55 + dy, cover, "right", .65, .3, 2.9) + [face(((0, back), (0, .65)), [(0, e - .1), (back - .65, e - .1), ((back - .65) / 2, 11.5 + dy)], coat, out=0, near=-.12)]
        if more.get("side_color"):
            b.append(on(side(w, D), .02, 1.12, 3.0, e - .12, more["side_color"], out=.012))
    put(way, name, what, anchor, w, D, colors(coat, cover, frame, foot, chimney=chimney, **({"side": more.pop("side_color")} if "side_color" in more else {})), e - .05,
        parts, b + (flip(list(decor), w) if mirror else list(decor)), mirror=mirror, party=True, ground=(3.0, foot), low=[(a - (1 if kind == "half" else 0), z + (0 if kind == "half" else 2), -1, 1.1, .05), (p0 - (0 if kind == "half" else 1), p1 + (2 if kind == "half" else 0), -1, .65, .05)],
        chimneys=more.pop("chimneys", [(p0 + .5 if kind == "half" else .6, 5.2, 12.3 + dy)]), outer=more.pop("outer", ()), rear=[(1.6, 1.5, 6.5, 1.3), (4.6, 1.5, 6.5, 1.3), (1.6, 1.5, 3.8, 1.4), (4.6, 1.5, 3.8, 1.4), (3.0, 2.0, .3, 2.1)], over=.3, plinth=.05, **more)


def terraces(street):
    """The rest of the terraces between Śliwkowa and the crossing of Wiśniowa: twenty-nine houses of one design, no two finished alike."""
    wi, sl = street("ulica Wiśniowa"), street("ulica Śliwkowa")
    russet, walnut, slate, snow = "#8a4f30", "#4f3228", "#4a4c50", WHITE
    # Wiśniowa 70 to 78, from the south
    b = lane((-3.4, -5.6), (2.2, -5.6), "pales", "#7a3f34", None, None, 1.5, 2.8) + [on(((3.3, -5.0), (3.3, -.4)), .19 * k, .19 * k + .13, .1, 1.5, "#7a3f34") for k in range(24)] + [slab(2.4, 3.1, -5.8, -5.2, 0, 1.3, "#d8d6d0")]
    terrace(wi, "439609573", "Beżowy dom na rogu szeregu z trójdzielnym okienkiem, ul. Wiśniowa 70", "the end house of a terrace: warm grey-beige render, chestnut frames, in the gable a round-headed window of three lights, a black iron balcony and under it a blue-framed window in place of the garage, a plank door; red-brown pales along the street and between the gardens.",
            [22.9555743, 53.8518396], 6.3, 13.7, "full", True, "#d6cbb8", "#8fa09c", russet, b, glass="round", attic=snow, door="#8a5430", garage=None, foot="#cfc6b6", verge="#6d3f34", balcony=("iron", "#26262a", 1.1), seen="the front and the edge of the left side", outer=[(5.0, .9, 6.4, 1.2, russet), (8.6, .9, 3.8, 1.2, russet)])
    rose = "#a06a6a"
    terrace(wi, "439609769", "Ochrowy dom z różową listwą na szczycie, ul. Wiśniowa 72", "a house in the terrace: ochre render, a dusty-rose strip up the party wall under the shared gable, chestnut frames, a balcony of dark upright timbers over an orange-brown garage door, a glazed door beside it; no fence.",
            [22.9556157, 53.8518894], 6.0, 13.7, "half", True, "#d2b274", slate, russet, [slab(4.3, 4.6, .3, .7, 0, 1.0, "#5a5a58")], seam=rose, foot="#d8c8a8", piers="#d6cbb8", garage="#a5683c", door="#8a5430", balcony=("pales", "#3a302c", 1.1), chimney="#8f938f", seen="the front")
    brickw = "#8a4438"
    b = pots(.5, 1.8, -.6, .1, 2, "#d86a8a", "#c0c0b8") + [slab(-.3, .3, -1.6, -1.0, 0, 1.1, "#33343a")] + lane((.4, -3.6), (6.0, -3.6), "iron", "#26262a", None, None, 1.3, 2.8) + [slab(1.5, 2.3, -4.9, -4.3, 0, 1.2, "#d8d6d0")]
    terrace(wi, "439609561", "Bladożółty dom na ceglanych filarach, ul. Wiśniowa 74", "a house in the terrace: pale yellow render with white windows and a brown one in the gable, the dusty-rose strip shared with no. 72, brick-red piers, a plank door in warm wood, a little roof of brown tiles over an orange-brown garage.",
            [22.9556581, 53.8519372], 6.0, 13.8, "half", False, "#e8deb4", "#6a4a40", snow, b, attic=russet, foot=brickw, door="#a5683c", garage="#a5583c", pent=(2.9, 6.1, 1.0, "#6d4438"), chimney="#6d3f34", seen="the front")
    b = dish(1.2, -.35, 3.95, .42) + pots(4.6, 5.6, -.5, .1, 2, "#c83a3a", "#5a8a40") + lane((.0, -3.8), (6.0, -3.8), "iron", "#26262a", None, ("#a5583f", .2), 1.35, 3.0) + spruce(6.0, -2.4, 3.2, 4.6, "#5a7a44")
    terrace(wi, "439609674", "Biały dom pod brązowym daszkiem, ul. Wiśniowa 76", "a house in the terrace: white render, dark brown frames, a skirt of brown tiles over the whole ground floor on brick piers, a wine-red garage door, a satellite dish; a small spruce and black iron before it.",
            [22.9556971, 53.8519861], 6.0, 13.6, "half", True, "#efeeea", "#5a3f3a", walnut, b, foot=brickw, door="#7a3a34", garage="#7a2f30", pent=(-.0, 6.0, 1.3, "#6d4038"), chimney="#5a3a34", seen="the front")
    b = [face(((0, 0), (30, 0)), [(1.9, 3.4), (3.05, 3.0), (3.05, 6.2), (2.2, 6.4), (2.0, 5.0)], "#b5705a", out=.012, pattern="brick"), slab(0, 3.1, -.012, 0, 3.0, 3.5, "#b5705a", pattern="brick"), slab(.0, .9, -.012, 0, 6.0, 6.5, "#b5705a", pattern="brick"), slab(3.1, 6.2, -.4, .62, 2.95, 3.2, "#bdb8ac"), slab(3.1, 3.5, .35, .62, 0, 2.95, "#c5c0b4"), slab(5.7, 6.1, .35, .62, 0, 2.95, "#c5c0b4")]
    b += clump(-.4, -1.4, 2.0, 1.7, "#5a8a40", "#6d9a4c") + [slab(.6, 2.4, .95, 1.0, .1, 2.7, "#6d4a3c", pattern="timber_upright")] + [q for k in range(6) for q in clump(.4 + 1.2 * k, -3.4 - .4 * (k % 2), 1.4, .45, "#7a9a4c", "#8aaa58")]
    terrace(wi, "439609770", "Dom w stanie surowym na końcu szeregu, ul. Wiśniowa 78", "the end house of the terrace, never finished: bare white blocks patched with red brick, windows set but not rendered round, boards for garage doors, a concrete slab where the balcony should be, high grass to the door; the free side was seen to be of the same blocks.",
            [22.9557385, 53.8520355], 6.2, 13.6, "half", False, "#dcd6ca", "#a5aaac", "#d8d2c6", b, frames=dict(plain_lower="#8a6a54"), foot="#d4cdc0", piers="#cfc8ba", door="#6d4a3c", garage="#6d5040", walls="brick", plain_lower=(1.6, 3.3, 5.3, 2), chimney="#a5a49e", verge="#7a5a4c", seen="the front and the edge of the right side")
    # Wiśniowa 86 to 94
    stones, bed = ("#a8928a", "#8f8580", "#b59f94", "#7f7a78"), "#b5aca4"
    b = [slab(1.0, 2.6, -.1, -.06, 7.05, 7.94, "#e4e2dc"), slab(1.0, 2.6, -.1, -.06, 4.7, 5.24, "#e4e2dc"), slab(3.85, 5.5, .51, .56, 4.2, 5.24, "#e4e2dc")] + leaves(-.4, .5, .3, 3.2, -.25) + leaves(.4, 3.4, 2.4, 3.6, -.25) + leaves(2.8, 3.6, .3, 2.6, -.25) + lane((-4.4, -4.6), (-.2, -4.6), "pales", "#7a3f38", bed, (bed, .12), 1.6, 2.1, "#a59c94", stone=stones, wide=.7) + lane((-.2, -4.6), (3.6, -4.6), "pales", "#7a3f38", None, None, 1.5, 3.8) + spruce(-5.4, -2.4, 4.4, 9.6, "#4a6a40")
    terrace(wi, "439609748", "Szary dom z brązowymi listwami w bluszczu, ul. Wiśniowa 86", "the end house of the next terrace: pale grey with brown strips up both corners of the gabled bay, white roller blinds half down, a creeper that has closed over the porch, a wine-red skirt over the garage; wine-red pales between piers of field stones, a tall spruce on the corner.",
            [22.9545133, 53.8521537], 6.3, 13.1, "full", True, "#d5d5d2", "#8a9a90", walnut, b, plain="#e2e4e6", edge="#8a5a4c", glass="round", verge="#d8dad8", foot="#c8c8c4", door="#4a3a34", garage="#5a4038", pent=(-.2, 3.2, 1.0, "#6d3a38"), plain_upper=(1.7, 6.75, 7.6, 2), chimney="#c5bcaa", seen="the front, the ground floor past creeper")
    seam, buff, tile88 = "#dcdad4", "#e2cf98", "#7a4a3c"

    def long_balcony(t0, t1):
        """The balcony that runs on over nos. 88 and 90."""
        return [slab(t0, t1, -1.5, 0, 2.9, 3.05, "#6d5a50")] + fins(t0 + .02, t1 - .02, -1.42, 3.05, 1.0, "iron", "#3a302c") + [slab(t0, t1, -1.5, -1.38, 4.0, 4.06, "#3a302c")]
    flowers = lambda a, z: [q for k in range(round((z - a) / .55)) for t in [a + .3 + .55 * k] for q in (dict(rect_m=[t - .32, t + .32, -1.75, -1.3], from_m=3.85, to_m=4.35, shape="bush", color="#f0efe8", top="#dfe6cc"), *([slab(t - .12, t + .12, -1.66, -1.56, 2.9 + .3 * (k % 3), 3.95, "#a5b56a")] if k % 2 else []))]  # noqa: E731
    b = long_balcony(-.1, 6.0) + flowers(3.0, 6.0) + [slab(2.9, 3.1, -.06, 0, 5.4, 6.8, "#cfcac0")] + dish(2.6, -.1, 6.1, .45) + lane((-.0, -4.8), (3.2, -4.8), "none", "#33302e", None, None, 1.4, 3.2) + [on(((-.1, -5.2), (-.1, -1.0)), .17 * k, .17 * k + .03, .1, 1.35, "#6d3f34") for k in range(25)] + lane((3.4, -4.8), (6.0, -4.8), "lattice", "#4a322c", "#dccba8", ("#dccba8", .3), 1.55, 2.6, "#8a4a3c", wide=.6)
    terrace(wi, "439609766", "Kremowy dom z balkonem w białych kwiatach, ul. Wiśniowa 88", "a house in the terrace: buff-yellow render, a pale grey pilaster under the peak of the shared gable, brown frames with blinds, and one balcony of dark iron that runs on over this house and the next, hung with white petunias; piers of cream brick, an iron wicket with lozenges.",
            [22.9545618, 53.8522012], 6.0, 17.3, "half", True, buff, tile88, walnut, b, seam=seam, foot="#d8d4c8", door="#6d3f2c", garage="#33302e", lower=(1.7, 3.3, 5.2, 2), chimney="#c5b890", plain_upper=(1.7, 6.75, 7.6, 2), seen="the front")
    b = long_balcony(.0, 6.1) + flowers(.0, 3.6) + thujas(.3, .4, -.9, 1.9, 1, ("#4f8a3c",), .6) + lane((.0, -4.8), (3.6, -4.8), "iron", "#4a322c", "#dccba8", ("#dccba8", .3), 1.55, 1.8, "#8a4a3c", wide=.6) + [slab(3.0, 3.1, -4.9, -4.8, 1.6, 2.1, "#33302e"), slab(2.9, 3.2, -5.0, -4.7, 2.1, 2.45, "#33302e")]
    terrace(wi, "439609694", "Żółty dom ze wspólnym balkonem, ul. Wiśniowa 90", "a house in the terrace, the mirror image of no. 88 in a warmer yellow, sharing its long balcony and the white flowers; a garage in dark timber, a street lantern on the gate pier.",
            [22.9546039, 53.8522497], 6.1, 17.3, "half", False, "#e2c47c", tile88, walnut, b, seam=seam, foot="#d8d4c8", door="#6d3f2c", garage="#5a3c30", lower=(1.7, 3.3, 5.2, 2), plain_upper=(1.7, 6.75, 7.6, 2), chimney="#d8d0bc", seen="the front")
    amber = "#b8683a"
    b = [slab(-.1, 5.87, -1.1, 0, 2.9, 3.08, "#7a4a34")] + crossed(-.05, 5.85, -1.05, 3.1, 4.1, 5, amber) + [slab(t, t + .1, -1.1, -1.0, 3.08, 4.25, amber) for t in (-.05, 2.9, 5.75)] + leaves(5.3, 5.9, 3.6, 6.4, -.2) + [slab(2.55, 2.85, -.05, 0, 4.9, 5.2, "#6d5a4c")] + lane((.0, -4.8), (5.9, -4.8), "iron", "#4a322c", "#dccba8", ("#c8a878", .2), 1.4, 3.0, "#8a4a3c", wide=.55)
    terrace(wi, "439609768", "Biały dom z balkonem w pomarańczowe krzyże, ul. Wiśniowa 92", "a house in the terrace: white render, a red-brown strip up the party wall, chestnut frames, a brick-red roof and across the whole front a balcony with crossed timbers stained orange.",
            [22.9546456, 53.8522982], 5.9, 13.6, "half", True, "#f0efec", "#8a4440", russet, b, seam="#8a4a40", foot="#d8d0c4", door="#5a3a30", garage="#6d4a3c", lower=(1.7, 3.3, 5.2, 2), plain_upper=(1.5, 6.75, 7.5, 2), chimney="#5a4a44", seen="the front")
    b = leaves(-.0, 1.0, 3.0, 6.0, -.12) + leaves(2.6, 5.9, 2.5, 3.8, -.4) + leaves(5.0, 6.2, .3, 3.4, -.5) + leaves(-.1, .9, .2, 2.6, -.3) + thujas(7.6, 7.7, -.4, 5.4, 1, ("#3f6d34",), 1.8) + spruce(.4, -3.2, 5.8, 11.6, "#5a7440") + lane((.3, -5.0), (8.4, -5.0), "pales", "#7a4034", "#a5553f", ("#a5553f", .15), 1.5, 3.2, "#8a4438", wide=.6)
    terrace(wi, "439609746", "Biały dom w bluszczu za dużym świerkiem, ul. Wiśniowa 94", "the end house of the terrace: white, orange-brown frames, the porch and the corner grown over with ivy, a big spruce that hides half of the front; red-brown pales between brick piers. What the tree hides follows the other houses of the row.",
            [22.9546828, 53.8523477], 6.4, 13.3, "half", False, "#eeeeea", "#8a5a50", russet, b, seam="#8a4a40", foot="#c8bcae", piers="#a5553f", door="#4a3a34", garage="#4a3630", chimney="#d8d4c8", seen="the upper right half of the front and the edge of the side")
    # Śliwkowa 47 to 39, from the west (the house at the corner, no. 49, came a round earlier)
    dusk, coal, frost = "#a9a5b4", "#3f4147", "#b8c4c4"
    terrace(sl, "439609795", "Liliowoszary dom ze szklanym balkonem, ul. Śliwkowa 47", "a house in the terrace: lilac-grey render, white frames in white surrounds, an anthracite roof, before the plain bay a balcony of frosted glass, a dark ribbed garage door; the forecourt is open, paved with setts.",
            [22.9542762, 53.8528310], 5.9, 13.7, "half", False, dusk, coal, snow, [], plain="#a09cac", surround="#e6e4e4", foot="#c5c3c6", piers="#5a5a5e", door="#33343a", garage="#2c2c30", balcony=("glass", frost, 1.0), chimney="#4a4a4e", glass="tri", attic=walnut, seen="the front")
    b = [slab(5.65, 6.08, -.1, .51, 0, 2.98, "#8f8478", pattern="brick")]
    terrace(sl, "439609813", "Kremowoszary dom z kamiennym filarem, ul. Śliwkowa 45", "a house in the terrace: greyish cream with white windows, a brown one in the gable, a pier of split stone at the party wall and a dark brown canopy over the garage; open paved forecourt.",
            [22.9543579, 53.8528071], 6.1, 13.7, "half", True, "#cdc6b0", "#6d5a54", snow, b, attic=walnut, foot="#bdb5a2", door="#6d4a3c", garage="#4a4644", pent=(2.8, 6.2, 1.0, "#5a4440"), chimney="#5a5650", seen="the front")
    peachy, umber, ivory = "#cfa283", "#7a5040", "#e6dcc8"
    b = [slab(.0, 3.1, -.045, 0, 5.8, 5.95, ivory), slab(3.1, 6.0, .6, .65, 5.8, 5.95, ivory)] + rubble(((0, .1), (3.1, .1)), 0, 3.1, 2.35, 3.0, "#5a3a30", (umber, "#8a6050", "#6d4438"), size=.35, out=.02) + pots(3.4, 5.8, -.65, 3.9, 5, "#c83a30", "#5a8a40") + leaves(2.6, 3.4, 1.0, 2.9, -.3) + clump(1.9, -.7, 1.0, 1.0, "#4a7a34")
    b += lane((-.1, -5.0), (2.7, -5.0), "iron", "#33302e", "#5a3a34", ("#5a3a34", .3), 1.3, 2.8, "#d5cdbc", wide=.6) + pots(1.6, 2.4, -4.4, .3, 2, "#d8382c", "#5a8a40")
    terrace(sl, "439610221", "Brzoskwiniowy dom z łukami z kamienia, ul. Śliwkowa 43", "a house in the terrace: peach render with an ivory band between the floors, on a foot of brown broken stone with two round openings into the porch, pelargoniums on a balcony of bent black iron, white windows.",
            [22.9544399, 53.8527825], 6.0, 13.7, "half", False, peachy, "#6d4a40", snow, b, seam="#e4dfd4", attic=walnut, foot=umber, door="#5a3a30", garage="#4a3430", balcony=("iron", "#26262a", 1.2), arched=(umber, ((.85, 1.1), (2.2, 1.1))), chimney="#5a5450", seen="the front")
    leaf, bottle = "#5a8a5c", "#4c7852"
    b = [slab(t, t + .2, -1.25, -1.05, 0, 2.7, "#6d9a6c") for t in (3.6, 5.2)] + [body([(3.15, 2.75), (5.85, 2.75), (4.5, 3.75)], -1.2, 0, leaf), pitch(2.95, 2.65, 4.5, 3.85, -1.45, .05, "#5a3a38", .1), pitch(4.5, 3.85, 6.05, 2.65, -1.45, .05, "#5a3a38", .1)] + [slab(3.2, 5.8, -1.3, .2, 0, .15, "#8a7a6c")]
    b += clump(3.3, -1.7, .8, 1.4, "#4a7a3c") + clump(5.6, -1.7, .8, 1.4, "#4a7a3c") + lane((3.2, -5.0), (5.9, -5.0), "iron", "#2e2b2c", None, None, 1.5, 2.6) + [slab(2.0, 3.4, -5.2, -4.7, 0, 1.4, "#5a3a34", pattern="brick"), slab(1.9, 3.5, -5.3, -4.6, 1.4, 1.52, "#d5cdbc"), slab(5.6, 6.3, -5.3, -4.7, 0, 1.5, "#5a3a34", pattern="brick"), slab(5.55, 6.35, -5.35, -4.65, 1.5, 1.62, "#d5cdbc")] + [slab(1.95, 2.3, -4.7, -4.4, 0, 1.0, "#8a8a80")]
    terrace(sl, "439609565", "Zielony dom z gankiem pod daszkiem, ul. Śliwkowa 41", "a house in the terrace: leaf-green render, darker on the plain bay, white windows, a porch of its own on two green columns under a pointed little roof, a skirt of dark tiles over the garage, a foot of dark brick; an iron wicket between brown piers with cream caps. The number painted on the porch is left out.",
            [22.9545201, 53.8527589], 5.9, 13.7, "half", True, leaf, "#4f4442", snow, b, plain=bottle, foot="#6d4a44", door="#3f2c28", garage="#33302e", pent=(2.9, 6.0, 1.0, "#5a3a38"), chimney="#8a8a86", seen="the front")
    mustard = "#d6b434"
    b = [slab(3.4, 3.6, -1.0, .6, 2.85, 3.0, "#5a4640")] + clump(-1.0, -2.6, 2.4, .7, "#6d8c44") + clump(1.4, -3.4, 2.2, .6, "#6d8c44") + lane((-3.6, -5.2), (3.0, -5.2), "iron", "#33262a", "#5a4038", None, 1.45, 3.3, "#d5cdbc", wide=.45) + [on(((3.3, -5.0), (3.3, -.4)), .17 * k, .17 * k + .03, .1, 1.3, "#33262a") for k in range(27)] + [slab(1.4, 2.9, -5.9, -5.4, 0, 1.3, "#d5d2ca")]
    terrace(sl, "439609707", "Musztardowy dom z kwadratowym okienkiem, ul. Śliwkowa 39", "the end house of that terrace: mustard yellow under a narrow gable of its own with a small square window, white frames, a balcony of dark timber and iron, a mauve-grey foot, chocolate garage and porch; bent black iron along the street.",
            [22.9546048, 53.8527336], 6.4, 13.7, "full", True, mustard, "#5a4644", snow, b, glass="square", foot="#8a7a7e", door="#4a3a44", garage="#4a2f2c", balcony=("pales", "#4a2f28", 1.2), chimney="#8a8a86", side_color="#c9aa3c", seen="the front")
    # Śliwkowa 37 to 31
    sandy = "#c9aa98"
    b = clump(5.0, -2.2, 2.8, .8, "#6d3a3c", "#6d8c44") + clump(2.8, -3.0, 2.0, .7, "#7a8c44") + lane((.0, -5.2), (7.4, -5.2), "iron", "#33262a", None, ("#8a5a4c", .2), 1.35, 3.6)
    terrace(sl, "439609779", "Różowobeżowy dom z nieotynkowaną ścianą szczytową, ul. Śliwkowa 37", "the end house of the next terrace: rosy sand render with white frames and a round-headed window in its own gable, a silver sheet roof; the free side wall was left in yellowish blocks; dark iron before a bed of barberries.",
            [22.9547350, 53.8526952], 6.3, 13.6, "full", False, sandy, "#b0b5b8", snow, b, glass="round", attic=snow, foot="#8f7068", door="#6d6a70", garage="#5a4640", side_color="#d6c496", chimney="#b5a48c", facades=dict(right=dict(plain=True, color="#d6c496", pattern="brick")), seen="the front and the edge of the right side")
    lime, wine35 = "#dfdcc0", "#5a3634"
    b = [on(((3.0, 1.0), (6.0, 1.0)), .1, .2, 0, .1, "#5a4a44")] + [sheet(-.05, 6.0, -1.0, .64, 2.75, 3.45, wine35, over=0, thick=.1), slab(-.05, 6.0, -1.05, -.98, 2.62, 2.85, wine35)] + [dict(rect_m=[2.6, 3.8, -3.6, -2.4], from_m=.5, to_m=1.5, shape="bush", color="#7a9a3c", top="#8aaa48"), slab(3.15, 3.25, -3.05, -2.95, 0, .7, "#6d5a48"), slab(3.0, 3.3, .3, .6, 0, 2.7, "#dcd6c4")]
    terrace(sl, "439609803", "Bladozielony dom pod winną markizą, ul. Śliwkowa 35", "a house in the terrace: pale greenish cream, white windows, a wine-red canopy across the whole ground floor over a glazed black door and a black garage; a clipped ball on a stem in the open forecourt.",
            [22.9548181, 53.8526706], 5.9, 13.7, "half", False, lime, "#b5b8b4", snow, b, attic=walnut, foot="#dcd6c4", door="#26262a", garage="#33302e", verge="#5a5048", chimney="#8a8a84", seen="the front")
    hay, pistachio = "#a89a58", "#dbd7ba"
    b = [slab(2.8, 5.95, -.03, .0, 3.0, 5.6, hay), slab(0, 2.8, .59, .62, 3.0, 5.6, hay), slab(2.75, 6.0, -.12, 0, 5.6, 5.75, "#c5bf9c"), slab(0, 2.75, .5, .62, 5.6, 5.75, "#c5bf9c")] + windows([(4.53, 1.7, 3.95, 5.25, 2)], walnut, -.035) + windows([(1.5, 1.65, 3.95, 5.25, 2)], walnut, .585) + clump(2.7, -.4, .5, 1.0, "#6d8a7a")
    b += [slab(.25 + .42 * k, .55 + .42 * k, .49, .53, .35 + .75 * j, .95 + .75 * j, "#8a5a34") for k in range(6) for j in range(3) if .2 + .42 * k < 2.6]
    terrace(sl, "439609801", "Dwubarwny dom z rzeźbioną bramą garażu, ul. Śliwkowa 33", "a house in the terrace painted in two halves: pistachio cream above a cornice, hay-brown below it, chestnut frames, a panelled garage door of warm wood under a skirt of blue tiles, a plank door; open forecourt.",
            [22.9548989, 53.8526467], 6.2, 13.8, "half", True, pistachio, "#7a6a60", walnut, b, foot="#cfc5a8", piers=hay, door="#7a4a30", garage="#a06a3c", pent=(3.1, 6.2, .8, "#6d7f94"), roof_plain="#a08a78", chimney="#8a847c", seen="the front")
    blush, bandc = "#dccbb8", "#b98a72"
    F = ((0, 13.5), (0, 0))
    b = [slab(0, 3.15, -.02, 0, y, y + .32, bandc) for y in (5.85, 3.2)] + [slab(3.15, 6.7, .63, .65, y, y + .32, bandc) for y in (5.85, 3.2)] + [on(F, 0, 13.4, y, y + .32, bandc, out=.03) for y in (5.85, 3.2)] + window_on(F, 6.0, .7, 6.9, 7.9, walnut, across=1) + [on(F, 9.2, 9.9, 3.9, 4.4, "#d5d8d8", out=.35), on(F, 1.0, 3.6, 0, 2.2, "#cfc0ac", out=.8)]
    b += [sheet(-.6, 6.7, -1.9, .64, 2.55, 3.15, "#5a3a38", over=0, thick=.1), *posts((-.4, 3.0), -1.8, 2.5, "#c5bba8", .16)] + [sheet(t, t + .8, 2.6, 4.2, 9.35, 10.35, "#5a6a78", over=0, thick=.05) for t in (4.0, 5.2)] + clump(-1.4, -1.4, 2.4, 3.8, "#5a8038", "#6d9040") + thujas(1.4, 3.0, -3.2, 3.2, 2, ("#4f7a34",), 1.1) + [shrub(-.8, -4.0, 2.8, 1.5, "#6d9440", "#7aa04a", 1.6), shrub(6.0, -4.6, 2.6, 1.4, "#6d9440", "#7aa04a", 1.7)]
    b += lane((-2.2, -5.2), (-1.0, -5.2), "pales", "#4a342e", "#dccfb4", None, 1.7, 2.0, "#a59a88", wide=.5) + lane((-1.0, -5.2), (5.8, -5.2), "boards", "#4a342e", "#dccfb4", None, 1.7, 6.8, "#a59a88", wide=.55) + lane((-2.2, 12.6), (-2.2, -5.2), "pales", "#4a342e", "#dccfb4", None, 1.6, 3.0, "#a59a88", wide=.45)
    terrace(sl, "439609636", "Beżowy dom w różowe pasy na rogu uliczki, ul. Śliwkowa 31", "the end house on the corner of the lane: rosy cream with two level bands of dusty rose that run round the corner along the whole side, chestnut frames, a wine-brown canopy on posts across the ground floor, skylights; dark boards between piers of cream brick, two trees clipped into umbrellas at the gate.",
            [22.9549846, 53.8526180], 6.7, 13.5, "full", True, blush, "#7a5a50", walnut, b, foot="#cfc0ac", door="#4a3630", garage="#4a3630", side_color="#e2d8c6", chimney="#a59a88", seen="the front and the whole side")
    # Śliwkowa 29 to 23
    mauve, spinach = "#b8848a", "#6d9a80"
    R = side(6.3, 13.4)
    b = spruce(5.2, -2.6, 5.8, 7.4, "#7f9c98") + lane((.4, -5.6), (8.6, -5.6), "iron", "#26262a", None, ("#a5583f", .15), 1.5, 2.7) + lane((8.6, -5.6), (8.9, -1.0), "iron", "#26262a", None, ("#a5583f", .15), 1.5, 2.3) + thujas(7.6, 8.4, -.6, 2.0, 1, ("#4a7034",), 1.0)
    b += window_on(R, 5.4, .9, 6.9, 8.0, snow) + window_on(R, 5.4, .9, 4.0, 5.1, snow) + [on(R, 10.2, 11.0, 7.0, 7.5, "#5a4038", out=.04)] + [on(((8.9, -.6), (8.9, 13.0)), .3 * k, .3 * k + .03, .1, 1.3, "#33262a") for k in range(45)]
    terrace(sl, "439609594", "Różowy dom bez szczytu na rogu uliczki, ul. Śliwkowa 29", "the end house of the last terrace: dusty pink, its front bay under a straight eave instead of a gable, broad white surrounds round the windows, a silver sheet roof, two windows in the free side; a big blue spruce before the door, bent black iron round the corner.",
            [22.9552248, 53.8525497], 6.3, 13.8, "flat", False, mauve, "#aeb4b8", walnut, b, surround="#e8e2de", frames=dict(lower=snow, plain_lower=snow), foot="#a5767c", door="#4a3034", garage="#3f3034", verge="#4a3a3a", glass=None, side_color="#c0727a", chimney="#8a847c", seen="the front past a spruce and the right side")
    b = thujas(.0, .1, -2.2, 2.4, 1, ("#3f6a3c",), 1.0) + lane((3.2, -5.4), (5.9, -5.4), "iron", "#26262a", None, None, 1.4, 2.7) + [on(((3.0, -5.2), (3.0, -.6)), .02, 4.6, .1, 1.5, "#4a3430", out=.03, pattern="timber_upright")]
    terrace(sl, "439609797", "Szmaragdowy dom z łukowymi drzwiami, ul. Śliwkowa 27", "a house in the terrace: sea-green render down to the ground, white windows, a round-headed plank door in a closed porch wall, a white garage door; planks between the forecourts.",
            [22.9553077, 53.8525251], 5.9, 13.8, "half", False, spinach, "#4a4c50", snow, b, attic=snow, foot="#5f8a72", door="#6d3f2c", garage="#e4e4e2", arched=("#5f8a72", ((1.25, 1.1),), "#7a452c"), chimney="#6d6a68", seen="the front")
    apricot, tawny = "#d0967a", "#b8987c"
    b = pots(3.6, 5.6, -.18, 3.75, 3, "#e0a0b0", "#5a8a40") + pots(3.4, 5.6, -.6, .1, 3, "#b05a9a", "#5a8a40") + thujas(6.6, 9.4, -3.8, 3.0, 3, ("#3f5f34",), 1.2) + lane((.1, -5.4), (.1, -.8), "iron", "#26262a", None, None, 1.4, 2.4) + [slab(3.6, 4.4, -.6, -.2, .1, .9, "#7a9a3c", shape="bush", top="#8aaa48")]
    terrace(sl, "439609811", "Morelowobrązowy dom, ul. Śliwkowa 25", "a house in the terrace in two coats: tawny brown on the gabled bay and apricot on the plain one, brown frames in white surrounds, a brick-red foot, flowers in the porch; dark thujas along the forecourt.",
            [22.9553887, 53.8525013], 6.1, 13.8, "half", True, tawny, "#4a3f3c", walnut, b, plain=apricot, foot="#8a5a4c", piers="#8a4438", foot_plain="#8a4a3c", door="#5a3a30", garage="#5a2f2a", attic=snow, chimney="#6d5a50", seen="the front")
    olivine, honeyw = "#c0c096", "#8a4f2c"
    b = [slab(-.1, 3.2, -1.15, 0, 3.0, 3.18, honeyw), *posts((-.05, 3.0), -1.12, 5.55, honeyw, .15), slab(-.1, 3.2, -1.12, -1.0, 3.18, 3.3, honeyw), slab(-.1, 3.2, -1.12, -1.0, 4.1, 4.22, honeyw), slab(-.1, 3.2, -1.12, -1.0, 5.4, 5.55, honeyw), sheet(-.3, 3.4, -1.4, .0, 5.55, 5.95, "#5a3a34", over=0, thick=.1)]
    b += [slab(.12 + .19 * k, .26 + .19 * k, -1.09, -1.05, 3.3, 4.1, honeyw) for k in range(15)] + [slab(-.07, 0, -1.0, 0, 3.3 + .28 * j, 3.44 + .28 * j, honeyw) for j in range(3)] + [q for k in range(6) for q in (shrub(.35 + .48 * k, -1.2, .62, .55, "#5a8a48", ("#e6dce0", "#c84a5a", "#6d9a58")[k % 3], 3.95),)] + clump(.4, -.5, .8, 1.2, "#5a8a40", "#c8506a") + clump(3.0, -.7, .7, 1.4, "#4a7a3c") + [slab(-1.0, -.4, -.4, .2, 0, 1.0, "#33343a")]
    b += [slab(3.55, 5.85, .56, .6, .02, 1.9, "#26242a")]
    terrace(sl, "439609776", "Oliwkowy dom z rzeźbioną drewnianą loggią, ul. Śliwkowa 23", "the free end of the row: pale olive green under a straight eave, over the entrance a loggia of honey-brown carved timber on posts with its own tiled roof, spilling flowers; brown frames, a plank door between posts, a dark garage; an open forecourt of setts.",
            [22.9554732, 53.8524757], 6.3, 13.7, "flat", True, olivine, "#4a4440", walnut, b, foot="#5a4a44", door="#3a2c28", garage="#33302e", verge="#4a3a34", glass=None, chimney="#a5988a", side_color="#c8c8a4", seen="the front and the edge of the left side")
    # Śliwkowa 21 to 11
    lav, smokef = "#9c98a4", "#5a5860"
    b = [on(side(6.2, 13.4), 0, 13.4, 0, 2.3, smokef, out=.02)] + clump(7.0, -1.8, 1.6, 2.2, "#3f6a34", "#4f7a3c") + clump(7.2, -3.6, 1.6, 1.6, "#3f6a34", "#4f7a3c") + clump(3.4, -4.4, 2.4, .8, "#7a9a3c", "#e0c04a") + lane((-.2, -5.6), (6.0, -5.6), "iron", "#26262a", None, ("#8a4438", .4), 1.5, 3.1) + lane((6.0, -5.6), (8.2, -.4), "iron", "#26262a", None, ("#a59c90", .2), 1.4, 2.8)
    terrace(sl, "439609567", "Lawendowoszary dom na ciemnym cokole, ul. Śliwkowa 21", "the end house of the last terrace: lavender grey on a charcoal foot, chocolate frames, a small triangular window under its own gable, a brown sheet garage door; the free side is cream above the dark foot, with two windows; black iron on a brick wall.",
            [22.9556044, 53.8524370], 6.2, 13.7, "full", False, lav, "#4f4a4c", walnut, b, foot=smokef, door="#6d6a68", garage="#4a3230", attic=walnut, side_color="#e0d2b4", chimney="#a5583f", outer=[(7.6, .8, 6.4, 1.3, walnut), (7.6, .8, 3.9, 1.3, walnut)], seen="the front and the right side")
    fog = "#ceccd2"
    b = [q for t, d in ((1.62, 0), (4.6, .65)) for y in (6.3, 3.6) for q in [slab(t - .95, t + .95, d - .16, d - .12, y + .1 + .19 * j, y + .15 + .19 * j, "#2e2c30") for j in range(6)] + [slab(v, v + .04, d - .17, d - .02, y + .05, y + 1.15, "#2e2c30") for v in (t - .95, t + .91)]] + lane((.0, -5.0), (6.0, -5.0), "iron", "#26262a", None, None, 1.5, 3.0) + [on(((6.0, -4.8), (6.0, -.6)), .17 * k, .17 * k + .03, .1, 1.3, "#26262a") for k in range(25)]
    terrace(sl, "439609676", "Jasnoszary dom z francuskimi balkonami, ul. Śliwkowa 19", "a house in the terrace: pale grey, all four windows doors to the floor behind level black bars, a silver sheet roof, a plain light foot with a grey door and a brown garage.",
            [22.9556864, 53.8524125], 6.0, 13.7, "half", False, fog, "#b0b6ba", walnut, b, upper=(1.5, 6.1, 7.95, 2), lower=(1.5, 3.45, 5.3, 2), plain_upper=(1.4, 6.1, 7.9, 2), plain_lower=(1.4, 3.45, 5.3, 2), foot="#c5c3c6", door="#8f9296", garage="#4a3430", glass=None, chimney="#8a8a86", seen="the front")
    canary, cork = "#e0cc84", "#6d5a54"
    b = [slab(5.8, 6.1, -5.4, -5.0, 0, 1.4, cork)] + lane((.2, -5.2), (5.8, -5.2), "iron", "#33302e", None, ("#8a7a70", .3), 1.4, 2.8) + clump(4.6, -4.4, 2.0, .7, "#6d8c44")
    terrace(sl, "439609805", "Żółty dom na brązowym cokole, ul. Śliwkowa 17", "a house in the terrace: canary yellow on a cork-brown foot, white windows, a chocolate-framed triangle in the gable, a rust-red sheet roof edged in white, a narrow dark canopy over the garage.",
            [22.9557686, 53.8523880], 6.1, 13.7, "half", True, canary, "#9a5a4c", snow, b, attic=walnut, foot=cork, door="#4a3a34", garage="#3f302c", pent=(2.9, 6.1, .7, "#4a3a36"), verge="#d8d4cc", chimney="#5a4a48", seen="the front")
    amberw, plumf = "#d09c44", "#a58a88"
    b = [slab(.2, 1.3, -5.6, -5.0, 0, 1.25, "#a5583f", pattern="brick"), slab(.0, 1.5, -5.7, -4.9, 1.25, 1.55, "#5a4a44"), slab(.4, 1.0, -5.64, -5.6, .6, 1.1, "#3a3430")] + clump(-.0, -1.4, 1.0, 1.0, "#6d8c44")
    terrace(sl, "439609750", "Bursztynowy dom z łukowym wejściem, ul. Śliwkowa 15", "a house in the terrace: amber-yellow render on a foot of dull plum, chestnut frames with half-drawn brown blinds, the porch closed by a wall with one tall round-headed opening, a brown roof; an open forecourt, a low brick gate wall with a broad cap.",
            [22.9558492, 53.8523638], 6.0, 13.7, "half", False, amberw, "#6d463c", "#6d3a2c", b, foot=plumf, door="#4a342e", garage="#6d5a54", pent=(3.0, 6.0, .5, "#4a342e"), arched=(plumf, ((1.55, 1.25),)), attic="#6d3a2c", chimney="#4a3f40", seen="the front")
    planks, zinc = "#e8e8e4", "#8a98a4"
    b = [sheet(-.3, 6.1, -1.5, .64, 2.55, 3.15, zinc, over=0, thick=.08)] + [slab(-.2 + .32 * k, -.17 + .32 * k, -1.52, -1.46, 2.5, 2.66, "#6d7a86") for k in range(20)] + posts((-.2, 2.9, 5.9), -1.4, 2.5, "#8a8a88", .12) + clump(-.5, -1.6, 1.6, 1.8, "#6d8c44", "#7a9a50") + [slab(-2.0, -1.6, -3.2, -2.9, 0, 1.5, "#8f8f8c")]
    terrace(sl, "439609584", "Dom w białym sidingu pod blaszanym daszkiem, ul. Śliwkowa 13", "a house in the terrace clad in level white siding: dark chocolate frames, a brown triangle in the gable, a canopy of blue-grey corrugated sheet on posts across the whole ground floor, two dark doors under it; a weathered grey roof.",
            [22.9559294, 53.8523395], 6.1, 13.7, "half", True, planks, "#8a7a70", "#4a3430", b, walls="timber", foot="#c5c0b8", door="#5a3a34", garage="#4a3a3a", upper=(1.8, 6.5, 8.0, 2), lower=(1.8, 3.85, 5.35, 2), plain_upper=(1.7, 6.5, 7.95, 2), plain_lower=(1.7, 3.85, 5.35, 2), chimney="#c5c8c8", seen="the front")
    mole = "#a5988e"
    b = clump(4.6, -1.2, 2.6, 1.1, "#5a8a48", "#6d9a50") + lane((-2.6, -5.4), (3.0, -5.4), "iron", "#2a2628", None, None, 1.7, 2.8) + [slab(3.0, 3.8, -5.7, -5.2, 0, 1.6, "#d8d5cc"), slab(3.9, 4.4, -5.6, -5.2, 0, 1.3, "#8a4038", pattern="brick")] + [on(((-2.9, 13.0), (-2.9, -5.0)), 0, 7.0, .1, 1.9, "#4a302c", pattern="timber_upright")]
    terrace(sl, "439609663", "Szarobrązowy dom z dwoma łukami, ul. Śliwkowa 11", "the end house on the corner of the lane: mole-grey render with white windows in pale surrounds, a small triangle in its own gable, the porch behind two round arches in a concrete-grey foot, a dark verge; wrought iron before a paved forecourt.",
            [22.9560138, 53.8523142], 6.4, 13.7, "full", True, mole, "#5a4c4a", snow, b, attic="#6d6460", surround="#d8d0c6", foot="#8f8c88", door="#5a4a44", garage="#4a4440", arched=("#8f8c88", ((4.05, 1.1), (5.55, 1.2))), chimney="#a5988c", outer=[(5.4, .8, 6.6, 1.2), (5.4, .8, 3.9, 1.2)], seen="the front and the edge of the left side")


def rajgrodzka(street):
    """What was left along Rajgrodzka and could be seen."""
    ra, was = street("ulica Rajgrodzka"), street("ulica Rajgrodzka", "2019-06")
    wine = "#6d3a3a"
    # the house being insulated, with its garage
    base, slip, tar = "#dcd7ce", "#94503c", "#3f3a3a"
    b = windows([(6.0, 1.7, 1.3, 2.75, 3)], WHITE) + windows([(2.7, 1.5, 4.4, 5.75, 2), (6.5, 2.1, 3.85, 5.75, 3), (9.3, 1.3, 4.45, 5.75, 2), (2.6, 1.35, 1.35, 2.75, 2), (9.6, .8, 1.35, 2.75, 1)], WHITE, 2.3) + [slab(3.6, 7.6, -.12, 2.3, 3.55, 3.72, "#a59c92")] + fins(3.65, 7.55, -.05, 3.72, 1.0, "iron", "#4a3a34", ends=2.2) + [slab(3.7 + .55 * k, 3.95 + .55 * k, -.09, -.06, 4.15, 4.2, "#4a3a34") for k in range(7)]
    patch = lambda d, spots: [q for t, y, w_, h, s in spots for j in range(round(h / .2)) for q in (slab(t + s * .1 * j, t + s * .1 * j + w_ + (.12 if j % 2 else 0), d - .022, d, y + .2 * j, y + .2 * j + .17, (slip, "#a8604a", "#7d4433")[j % 3], pattern="brick"),)]  # noqa: E731
    b += patch(2.3, ((.1, 3.0, 1.0, .6, 1), (1.2, 2.9, .8, .4, 1), (.05, 4.0, .5, .6, 0), (9.6, 3.0, 1.1, .8, 1), (3.0, 2.95, .5, .4, 0))) + patch(0, ((3.75, 1.4, .5, .4, 0), (6.9, .8, .6, .8, -1), (4.6, 2.9, .7, .4, 1)))
    b += tree(-.9, -4.4, 3.2, 1.9, 5.6, ("#6d8c44", "#7a9a50", "#c8683a", "#648440")) + [dict(shape="column", rect_m=[t, t + 1.3, -3.4, -2.1], from_m=0, to_m=2.6, color="#5a8a34", top="#648f3c") for t in (4.0, 9.4)] + [dict(rect_m=[-5.4, -1.6, -3.0, .4], from_m=-.3, to_m=1.3, shape="bush", color="#c5a57a", top="#cfb088")] + clump(.6, -.2, 1.2, 1.2, "#5a8a4c", "#7a9a60")
    ra("439609678", "Biały dom w trakcie ocieplania, z łatami z cegły, ul. Rajgrodzka", "a two-storey house of the older kind caught in August 2024 while it was being insulated: walls in a pale base coat with ragged patches of brown brick slips, white windows, in the middle a low bay whose roof is a terrace behind bent iron, two wine-brown sheet chimneys on an almost flat roof; clipped thujas, a rowan, a heap of sand in the drive. The scaffolding is left out and the finished colour is not known.",
       [22.9571761, 53.8508330], 11.1, 14.2, colors(base, tar, WHITE, "#a59c92", chimney=wine), 6.45, [par(0, 11.1, 2.3, 11.2, 6.5, 8.05, tar, base, (.3, .3))], b, party=False, low=[(-1, 3.7, -1, 2.3, .05), (7.45, 13, -1, 2.3, .05), (3.7, 7.45, -1, 2.3, 3.55), (-1, 4.3, 11.22, 16, 5.4), (4.3, 13, 11.22, 16, .05)], chimneys=[(2.8, 6.0, 8.9), (5.8, 6.0, 8.8)],
       outer=[(4.6, 1.0, 1.3, 1.4), (7.4, 1.0, 4.4, 1.3)], rear=[(2.2, 1.4, 3.4, 1.3), (7.4, 1.6, 4.2, 1.3), (7.4, 1.6, 1.3, 1.4)], over=.45)
    b = [slab(.35, 3.6, -.03, 0, 0, 2.05, "#3a3634"), slab(1.0, 1.7, -.1, -.03, 0, 1.3, "#8a6a4c"), slab(2.2, 3.2, -.1, -.03, 0, .9, "#6d6a66"), slab(-.15, 4.65, -.3, .1, 2.45, 2.62, "#5a5654")]
    ra("439609980", "Szary garaż za ocieplanym domem, ul. Rajgrodzka", "a low grey garage at the end of the drive, its gate standing open on a dark inside.", [22.9571167, 53.8509189], 4.5, 7.5, colors("#a59e98", "#5a5654", "#8a8680"), 2.6, [flat([-.15, 4.65, -.3, 7.6], "#5a5654", 2.65)], b, party=False, outer=(), over=.1)
    # the pair at the crossing with Jana Pawła II
    clean, brickr, apric, tan = "#efede8", "#b04438", "#e2b094", "#8a5f50"
    K = lambda a, z, y0, y1, c, d=0: slab(a, z, d - .015, d, y0, y1, c)  # noqa: E731
    b = [K(0, 8.8, 8.1, 9.3, brickr), K(0, .3, 0, 8.1, brickr), K(.3, 3.6, 5.4, 8.1, "#ecd4cc")] + windows([(6.1, 1.35, 8.35, 8.95, 2), (1.7, 1.35, 8.35, 8.95, 2)], WHITE, -.015) + windows([(2.1, 2.6, 6.2, 7.65, 4)], WHITE, -.015) + [sheet(1.3 + .8 * k, 2.05 + .8 * k, 1.6, 2.7, 10.35, 10.95, "#26303f", over=0, thick=.06) for k in range(3)] + dish(4.2, -.9, 7.0, .42)
    b += [q for t, d, h in ((1.0, -5.6, 4.6), (4.0, -5.8, 4.4), (7.0, -5.4, 4.6), (10.6, -5.8, 4.8)) for q in tree(t, d, 3.6, 1.1, h + .6, ("#6d9440", "#7aa04a", "#5f8636"))] + lift(lane((.2, -6.6), (9.4, -6.6), "pales", "#5f5a58", None, None, 1.4, 3.0), .5)
    cube(was, "439610179", "Biała połowa bliźniaka z czerwonym pasem, ul. Rajgrodzka przy al. Jana Pawła II", "the left half of a pair of three-storey cubes: white with a broad brick-red band under the eave and a strip down the seam, a brick-red panelled balcony, a red roof with solar collectors; an orchard hides the ground floor.",
         [22.9595459, 53.8499445], 8.8, 13.8, 9.1, 9.5, 12.0, clean, "#b8483c", WHITE, [(6.1, 1.9, 6.2, 7.65, 3), (2.1, 2.6, 2.9, 5.0, 4), (6.1, 1.9, 3.7, 5.0, 3)], b, mirror=True, decks=((.05, 4.3, 5.4, 1.15, "panel", brickr, "#d8c8c0"), (.05, 4.3, 2.75, 1.15, "panel", brickr, "#d8c8c0")), tails=((3.5, 8.8, 13.75, 7.2),), chimneys=[(.8, 5.2, 13.0)], chimney="#a8483c",
         free=[(3.4, .8, 6.3, 7.3), (6.4, .8, 6.3, 7.3), (6.4, .8, 3.6, 4.6)], rear=[(6.2, 1.8, 4.6, 1.4), (6.2, 1.8, 1.6, 1.4)], seen="the front above an orchard")
    b = [K(0, 8.6, 8.1, 9.3, apric), K(0, 8.6, 5.55, 5.7, apric), K(0, 8.6, .9, 2.5, apric), K(0, 8.6, 1.55, 1.68, clean, -.015), K(0, 8.6, 2.05, 2.18, clean, -.015), slab(8.4, 8.5, -.09, -.02, 0, 9.3, "#6d4a40")] + windows([(2.2, 1.35, 8.35, 8.95, 1), (6.7, 1.25, 8.35, 8.95, 1), (6.8, 1.25, 1.35, 2.1, 1)], WHITE, -.03) + dish(.5, -.9, 7.1, .42)
    b += pots(.4, 4.6, -1.2, 6.25, 6, "#c86a3a", "#5a8a40") + pots(2.6, 4.6, -1.2, 3.6, 2, "#c84a4a", "#5a8a40") + lift(lane((4.2, -5.4), (16.0, -5.4), "iron", "#2c2c2e", None, ("#a59c90", .1), 1.4, 3.0) + clump(5.0, -6.4, 5.0, .8, "#8aa898", "#9ab8a8") + spruce(12.6, -2.6, 2.6, 3.2, "#7f9c98") + clump(10.4, -2.2, 2.4, 1.4, "#6d9a44", "#8aaa50") + clump(16.4, -3.4, 5.4, 1.9, "#5a8a44", "#6d9a50") + clump(3.0, -4.4, 3.0, 2.6, "#5f8a3c", "#7a9a4c"), .35)
    cube(was, "439610282", "Biała połowa bliźniaka w morelowe pasy, róg ul. Rajgrodzkiej i al. Jana Pawła II", "the right half of the pair on the corner: white with apricot bands under the eave, between the floors and round the foot, two balconies of cream iron with flower boxes, white windows, a brown roof; a garden of junipers and a small blue spruce behind black iron.",
         [22.9596534, 53.8498991], 8.6, 13.8, 9.1, 9.5, 12.0, clean, tan, WHITE, [(2.8, 2.7, 5.55, 7.65, 4), (6.7, 1.9, 6.2, 7.65, 2), (2.7, 2.6, 2.9, 5.0, 4), (6.7, 1.9, 3.65, 5.0, 2)], b, decks=((.1, 4.9, 5.4, 1.2, "iron", "#d8c8a8", "#e2d8c8"), (.7, 4.8, 2.75, 1.2, "iron", "#d8c8a8", "#e2d8c8")), tails=((3.5, 8.6, 13.75, 7.5),), chimneys=[(.7, 5.0, 13.0)], chimney="#b0564a",
         free=[(3.4, .8, 6.3, 7.3), (6.4, .8, 6.3, 7.3), (6.4, .8, 3.6, 4.6)], rear=[(6.0, 1.8, 4.8, 1.4), (6.0, 1.8, 1.8, 1.4)], seen="the front")
