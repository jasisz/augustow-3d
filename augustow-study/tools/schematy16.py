"""Buildings that took their look from the generic recipe, read off Street View (round sixteen): the end of the estate south of
Storczykowa (Bluszczowa from 29A up, Liliowa 29 and 31) and the streets west of it, Wrzosowa above all. The designs of the estate are
those of schematy15.py; new here are the house under one gable to the street with loggias cut into it and the twin houses of Wrzosowa.
Every house was looked at and carries its own colours, windows, balustrades, stairs, garages and fence. The plans from the map, the
eaves, ridges and slopes of the gables from the GUGiK surface model; places along the fronts were read off the panoramas from the
camera's own position, scaled by the mapped corners. Walls that were not seen are guessed and say so. Decoration stands at least a
centimetre off the wall behind it.

A half of a pair is written as if its party wall stood on the left (t = 0) and mirrored where it stands on the right."""
from market import dates as _dates
from market import bow, foliage, rail
from schematy8 import WHITE, arch, pane, slab
from schematy11 import on, window_on
from schematy12 import colors, flat, gate, sheet, unlined, wedge
from schematy13 import face, posts
from schematy14 import gable, holes
from schematy15 import (CREAMB, ENVELOPE, GRANITES, REDB, SLAB, body, deck, envelope, fins, flight, flip, pair_house, par, pitch, pitch_rails,
                        rubble, side_holes, steps, streets, windows)

HALF = "half of a pair of plain cubes of three storeys, a design repeated along Wrzosowa"
DATES = {
    "440049609": (1980, 1994, "house under one gable with two loggias cut into its corner"),
    "440050165": (1980, 1994, "house under one gable, insulated later"),
    "439564689": (1990, 2004, "villa with a steep front gable and brick-red panels"),
    "439564806": (1985, 2005, "cottage under a red roof with a porch on tree trunks"),
    "440050169": (1980, 1992, ENVELOPE),
    "440049719": (1982, 1998, "house under a wide front gable with a glazed veranda"),
    "440049907": (1980, 1992, ENVELOPE),
    "440049939": (1978, 1992, "half of a pair, lower than its neighbour"),
    "440049735": (1985, 2002, "house of one storey with a bay under a balcony"),
    "440050052": (1985, 2002, "house of one storey with a bay under a balcony"),
    "440050193": (1980, 1992, "half of a pair with a pointed gable over a loggia"),
    "440049849": (1980, 1992, "half of a pair with a pointed gable and an arched door in it"),
    "440049943": (1995, 2010, "bungalow under a hipped roof"),
    "440049687": (1998, 2012, "house under two long slopes that do not meet"),
    "439564761": (1980, 1992, ENVELOPE + ", its plain bay standing forward"),
    "439564952": (1980, 1992, ENVELOPE + ", insulated later"),
    "439564906": (1980, 1992, ENVELOPE + ", with a gallery on arches along the side"),
    "440237630": (1975, 1990, "cube of three storeys with an attic wall set back over a ledge"),
    "440237311": (1978, 1995, "plain cube of three storeys, insulated later"),
    "440236356": (1935, 1965, "house with its gable to the street, rebuilt later"),
    "440236925": (1985, 2000, "house with a front gable over a balcony"),
    "440236966": (1978, 1992, "house of three storeys with balconies across the front"),
    "440237515": (1972, 1988, "house of three storeys in grey roughcast"),
    "440236975": (1968, 1982, "small cube of two storeys with a lower part in front"),
    "440236377": (1940, 1965, "cottage with its gable to the street"),
    "440236202": (1930, 1960, "small timber house with a boarded porch"),
    "440237466": (1975, 1990, "cube with coloured bands, insulated later"),
    "440237584": (1975, 1990, "cube with two long balconies and a porch"),
    "440236959": (1990, 2008, "house of two storeys with a brick-faced entrance"),
    "440237451": (1965, 1982, "plain cube of two storeys"),
    "440236902": (1950, 1975, "low house in white siding"),
    "440236228": (1970, 1985, "cube with a side wing over the entrance"),
    "440236287": (1920, 1955, "timber house with a glazed veranda"),
    "440236281": (1970, 1988, "half of a pair with a roofed terrace over the whole front"),
    "440237452": (1970, 1988, "half of a pair with a roofed terrace over the whole front"),
    "440237385": (1975, 1995, "low brick house under a half-hipped roof"),
    "440236266": (1972, 1988, "cube with a loggia and a canopied entrance"),
    "440236222": (1920, 1955, "old timber house behind trees"),
    "440236435": (1970, 1988, "pair of dwellings in one block of three storeys"),
    "440237569": (1975, 1992, "house with a steep gable standing out over a balcony"),
    "440237210": (1980, 1998, "house with a roofed terrace over the front, renewed later"),
    "440236669": (1980, 1995, "half of a pair in bare white blocks, never rendered"),
    "440237415": (1978, 1994, "half of a pair with a roofed balcony"),
    "440237313": (1978, 1994, "half of a pair of three storeys, insulated later"),
    "440237555": (1975, 1990, "house of three storeys on a foot of white blocks"),
    "440236241": (2005, 2016, "house under two slopes that do not meet"),
    "440236300": (1978, 1992, "half of a pair in bare white blocks"),
    "440236253": (1978, 1992, "half of a pair with two balconies"),
    "440237069": (1935, 1965, "low old house under sheet"),
    "440236943": (1985, 2000, "half of a pair of low houses with a veranda under the roof"),
    "440236490": (1985, 2000, "half of a pair of low houses under a sheet roof"),
    "440237634": (1978, 1994, "half of a pair with framed loggias over a brick-faced garage"),
    "440237235": (1978, 1994, "half of a pair with framed loggias"),
    "198905444": (1985, 2005, "house under a steep hipped roof with a timber veranda"),
    "198422929": (1972, 1988, "cube of three storeys with roofed balconies"),
    "198422940": (1972, 1988, "cube of three storeys with two balconies"),
    "440236470": (1972, 1988, HALF),
    "198422945": (1972, 1988, HALF),
    "440236441": (1972, 1988, HALF),
    "198422932": (1972, 1988, HALF),
    "440237231": (1972, 1988, HALF),
    "198422936": (1972, 1988, HALF),
    "440237505": (1972, 1988, HALF),
    "198422939": (1972, 1988, HALF),
    "440236436": (1972, 1988, HALF),
    "198422928": (1972, 1988, HALF),
    "440237221": (1972, 1988, HALF),
    "198422942": (1972, 1988, HALF),
    "440237229": (1972, 1988, HALF),
    "198422931": (1972, 1988, HALF),
    "440237494": (1972, 1988, HALF),
    "198905426": (1972, 1988, HALF),
    "440237237": (1972, 1988, HALF),
    "198905438": (1972, 1988, HALF),
    "440237389": (1978, 1992, "half of a pair with a tall lopsided gable"),
    "198422934": (1978, 1992, "half of a pair with a tall lopsided gable over two balconies"),
    "1085184693": (2010, 2019, "new house with a front gable over a balcony"),
    "440237054": (1975, 2000, "half of a pair added to over the years"),
    "198905433": (1975, 2000, "half of a pair added to over the years"),
    "1034202798": (2018, 2023, "new long house of face brick"),
}
WHITEB = "#e2dfd6"                                                             # white brick of the fence piers


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def tent(w, depth, apex, eaves, wall, roof, soffit="#7a5a48", *, over=(.7, .7), out=.8, back=.4, front=0.0, at=0.0, low=None, verge=None):
    """A gable to the street over the walls between `at` and w: the wall above `low`, the two slopes, their undersides and verges.
    Returns the blocks and the height to which the mapped walls go."""
    ax, ay = apex
    yl, yr = eaves
    low = low if low is not None else round(min(yl, yr) - .4, 2)
    kl, kr = (ay - yl) / (ax - at), (ay - yr) / (w - ax)
    a, z, d = at - over[0], w + over[1], front - out
    ya, yz = yl - kl * over[0], yr - kr * over[1]
    b = [body([(at, low), (w, low), (w, yr - .05), (ax, ay - .05), (at, yl - .05)], front, depth, wall)]
    b += [pitch(a, ya, ax, ay, d, depth + back, roof), pitch(ax, ay, z, yz, d, depth + back, roof), slab(ax - .1, ax + .1, d, depth + back, ay, ay + .165, roof)]
    b += [pitch(a + .04, ya - .05, ax, ay - .06, d + .03, front, soffit, .045), pitch(ax, ay - .06, z - .04, yz - .05, d + .03, front, soffit, .045)]
    v = verge or roof
    return b + [pitch(a, ya - .12, ax, ay - .12, d - .05, d, v, .27), pitch(ax, ay - .12, z, yz - .12, d - .05, d, v, .27)], low


def lane(p0, p1, kind, color, pier=None, base=("#a09c94", .3), high=1.35, gap=2.7, cap="#8f8a84", stone=None, wide=.4):
    """The fence along a pavement that does not run with the front, from p0 to p1 (left to right): separate pales, bars, slats or lattice
    between piers on a low wall; `stone` lays the piers and the wall in broken stone."""
    line, long = (p0, p1), ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    out, low, n = [], base[1] if base else .06, max(1, round(long / gap))
    if base:
        out.append(on(line, 0, long, -.1, low, base[0], out=.1, near=-.1))
        if stone:
            out += rubble(line, .02, long - .02, .0, low - .02, base[0], stone, size=.4, out=.115)[1:]
    for k in range(n + 1):
        s, h = long * k / n, wide / 2
        if pier:
            out += [on(line, s - h, s + h, -.1, high + .12, pier, out=h, near=-h, pattern="brick")] if not stone else [on(line, s - h, s + h, -.1, high + .12, base[0], out=h, near=-h), *rubble(line, s - h + .02, s + h - .02, 0, high + .1, base[0], stone, size=.36, out=h + .015)[1:]]
            out.append(on(line, s - h - .05, s + h + .05, high + .12, high + .21, cap, out=h + .05, near=-h - .05))
        elif kind != "none":
            out.append(on(line, s - .04, s + .04, 0, high + .05, color, out=.04, near=-.04))
    if kind == "pales":
        m = round(long / .2)
        out += [on(line, long * k / m + .02, long * k / m + .15, low + .06, high, color, out=.02, near=-.012) for k in range(m)] + [on(line, 0, long, y, y + .07, color, out=-.013, near=-.05) for y in (low + .2, high - .25)]
    elif kind == "boards":
        out.append(on(line, 0, long, low + .06, high, color, out=.02, near=-.02, pattern="timber_upright"))
    elif kind == "slats":
        m = max(3, round((high - low) / .2))
        out += [on(line, 0, long, low + .06 + (high - low - .06) * k / m, low + .06 + (high - low - .06) * k / m + .14, color, out=.02, near=-.02) for k in range(m)]
    elif kind == "iron":
        m = round(long / .17)
        out += [on(line, long * k / m, long * k / m + .024, low, high, color, out=.012, near=-.012) for k in range(m + 1)] + [on(line, 0, long, y, y + .05, color, out=.02, near=-.02) for y in (low + .1, high - .1)]
    elif kind == "rays":
        g = long / n
        for k in range(n):
            c = g * (k + .5)
            out += [face(line, [(c + (g / 2 - .1) * x - .02, y0 if y0 < y1 else y1), (c + (g / 2 - .1) * x + .02, y0 if y0 < y1 else y1), (c + (g / 2 - .1) * x * z + .02, max(y0, y1)), (c + (g / 2 - .1) * x * z - .02, max(y0, y1))], color, out=.012, near=-.012)
                    for x, z, y0, y1 in ((-.05, 12, low + .1, high - .1), (.05, 12, low + .1, high - .1), (-.05, 6, low + .1, high - .1), (.05, 6, low + .1, high - .1), (0, 1, low + .1, high - .1), (-.05, 19, low + .1, (low + high) / 2), (.05, 19, low + .1, (low + high) / 2))]
        out += [on(line, 0, long, y, y + .06, color, out=.02, near=-.02) for y in (low + .04, high - .05)]
    elif kind == "mesh":
        out += [on(line, 0, long, y, y + .045, color, out=.02, near=-.02) for y in (low + .06, high - .05)]
    elif kind == "lattice":
        m, tall = max(1, round(long / (high - low))), high - low
        for k in range(m):
            for i in range(4):
                a, f = long * (k + i / 4) / m, min(1, (4 - i) / 4)
                out += [face(line, [(a, low), (a + .07, low), (min(long, a + tall * f), low + tall * f - .07), (min(long, a + tall * f), low + tall * f)], color, out=.02, near=0.0),
                        face(line, [(max(0, long - a - tall * f), low + tall * f - .07), (long - a - .07, low), (long - a, low), (max(0, long - a - tall * f), low + tall * f)], color, out=-.005, near=-.025)]
        out += [on(line, 0, long, y, y + .07, color, out=.03, near=-.03) for y in (low, high - .04)]
    return out


def thujas(t0, t1, d, high, n, colors_=("#4f6f34", "#5a7a3a"), wide=.9):
    """A row of pointed thujas."""
    return [dict(rect_m=[round(t - wide / 2, 3), round(t + wide / 2, 3), d, round(d + wide, 3)], from_m=0, to_m=round(high * (1 + .06 * (k % 3 - 1)), 2), shape="cone", color=colors_[k % len(colors_)])
            for k in range(n) for t in [t0 + (t1 - t0) * (k + .5) / n]]


def shrub(t, d, wide, high, color="#6d8a3c", top=None, base=0.0):
    return dict(rect_m=[t - wide / 2, t + wide / 2, d - wide / 2, d + wide / 2], from_m=base, to_m=base + high, shape="bush", color=color, top=top or color)


def dish(s, out, y, r=.38, line=None, color="#d9dada"):
    """A satellite dish: a round plate standing `out` of the front (or out of another wall, named by its line) on a short arm."""
    line = line or ((0, out), (30, out))
    ring = [(round(s + r * c, 3), round(y + r * z, 3)) for c, z in ((-.38, -.92), (.38, -.92), (.92, -.38), (.92, .38), (.38, .92), (-.38, .92), (-.92, .38), (-.92, -.38))]
    return [face(line, ring, color, out=.05, near=0.0), on(line, s - .04, s + .04, y - .05, y + .05, "#8a8a88", out=0, near=-.35)]


def spruce(t, d, wide, high, color="#4a6a4a"):
    """A tree in three tiers."""
    return [dict(rect_m=[t - wide * f / 2, t + wide * f / 2, d - wide * f / 2, d + wide * f / 2], from_m=round(high * a, 2), to_m=round(high * z, 2), shape="cone", color=color) for f, a, z in ((1, .06, .6), (.78, .3, .8), (.5, .58, 1))]


def pots(t0, t1, d, y, n, color="#b8403c", top="#6f8a50"):
    return [dict(rect_m=[t, t + (t1 - t0) / n * .85, d - .16, d + .16], from_m=y, to_m=y + .42, shape="bush", color=color, top=top) for k in range(n) for t in [t0 + (t1 - t0) * k / n]]


def spiral(t, d, wide, high, color="#3f5f34"):
    """A thuja clipped into a corkscrew: tufts climbing round a stem and growing smaller."""
    out, n = [slab(t - .06, t + .06, d - .06, d + .06, 0, high * .95, "#5a4a3a")], 13
    for k in range(n):
        f = k / (n - 1)
        x, z = ((1, 0), (.6, .8), (-.3, .95), (-.95, .3), (-.8, -.6), (0, -1), (.8, -.6))[k % 7]
        r = wide * (.36 - .2 * f)
        out.append(dict(rect_m=[round(v, 3) for v in (t + x * r * .7 - r, t + x * r * .7 + r, d + z * r * .7 - r, d + z * r * .7 + r)], from_m=round(.15 + (high - .7) * f, 3), to_m=round(.15 + (high - .7) * f + .62 - .12 * f, 3), shape="bush", color=color, top="#557a40"))
    return out


def hipped(rect, eave, ridge, color, wall):
    return dict(par(*rect, eave, ridge, color, wall), kind="hip")


def halfhip(w, depth, eave, ridge, roof, free, d0=0.0, over=.35, hip=3.2, t0=0.0):
    """The roof of half a pair: the ridge runs along the street to the party wall and the free end is hipped."""
    m = (d0 + depth) / 2
    x = lambda a, b: [t0 + a, t0 + b] if free == "right" else [t0 + w - b, t0 + w - a]  # noqa: E731
    e, th = eave - .1, .13
    lo, hi = x(0, w + over), x(0, w - hip)
    slope = lambda da, db, a, b: dict(shape="loft", axis="d", rect_m=[round(min(lo[0], hi[0]), 3), round(max(lo[1], hi[1]), 3), round(da, 3), round(db, 3)], from_m=round(e, 3), to_m=round(ridge + th, 3),  # noqa: E731
                                      ends_m=[[*q, y, y + th] for q, y in (a, b)], color=roof, top=roof)
    ends = [(m - .02, m + .02, ridge, ridge + th), (d0 - over, depth + over, e, e + th)]
    rect = x(w - hip, w + over)
    end = dict(shape="loft", axis="t", rect_m=[round(rect[0], 3), round(rect[1], 3), round(d0 - over, 3), round(depth + over, 3)], from_m=round(e, 3), to_m=round(ridge + th, 3), ends_m=[list(q) for q in (ends if free == "right" else ends[::-1])], color=roof, top=roof)
    return [slope(d0 - over, m, (lo, e), (hi, ridge)), slope(m, depth + over, (hi, ridge), (lo, e)), end]


def half(put, way, name, what, anchor, w, depth, main, eave, ridge, free, cols, roof, decor, *, d0=0.0, t0=0.0, wide=None, side_=(), low=(), over=.35, **more):
    """Half of a pair of cubes, written as it is seen from the street. `free` is the side without a neighbour, `main` the depth of the cube
    itself, `side_` the openings of the free wall by their distance from the front."""
    wide = wide or w
    party = "left" if free == "right" else "right"
    openings = holes(*(((depth - a[0]) if free == "left" else a[0], *a[1:]) for a in side_)) if side_ else dict(plain=True)
    wall = cols["wall"]
    s = t0 if party == "left" else t0 + wide
    line = ((s, main), (s, d0)) if party == "left" else ((s, d0), (s, main))
    gab = face(line, [(0, eave - .1), (main - d0, eave - .1), ((main - d0) / 2, ridge + .02)], wall, out=0, near=-.12)  # the party wall under the ridge
    put(way, name, what, anchor, w, depth, cols, eave, [flat([t0 + .1, t0 + wide - .1, d0 + .1, main - .1], roof, eave + .02)], halfhip(wide, main, eave, ridge, roof, free, d0, over, t0=t0) + [gab] + decor, party=False, low=list(low), outer=(),
        facades={free: openings}, over=.05, **more)


def side(w, depth):
    """The right wall of a house as a line."""
    return ((w, 0), (w, depth))


def entries(h):
    out = []
    street = streets(out, DATES)
    bluszczowa(street)
    wrzosowa_east(street)
    wrzosowa_west(street)
    return unlined(out)


def bluszczowa(street):
    bl, li = street("ulica Bluszczowa"), street("ulica Liliowa")
    # 29A: the gable to Liliowa
    grey, foot, umb, soot = "#b9b4a8", "#b4b9bc", "#5a3c32", "#4a3a34"
    b, low = tent(8.8, 10.6, (4.9, 11.7), (8.7, 9.1), grey, umb, "#7a4a38", over=(.7, .9))
    b += windows([(6.7, 1.3, 2.6 + 1.5, 5.4, 2), (6.7, 1.1, 1.6, 2.7, 1), (4.95, 2.3, 9.4, 10.6, 3)], WHITE) + windows([(1.7, 1.5, 3.9, 5.3, 2), (3.7, 2.4, 3.3, 5.3, 3), (1.7, 1.5, 6.7, 7.9, 2), (3.7, 2.4, 6.1, 7.9, 3)], WHITE, 1.4)
    b += [slab(4.7, 4.82, .012, 1.4, 3.1, 8.3, grey), slab(.012, .4, .012, .25, 3.1, 8.3, grey), slab(-.1, 4.7, -.25, 1.4, 5.55, 5.95, "#c5c0b4"), slab(-.1, 4.8, -.25, 1.4, 2.85, 3.15, "#c5c0b4")] + fins(.05, 4.6, -.18, 5.95, .95, "iron", soot) + fins(.05, 4.6, -.18, 3.15, .95, "iron", soot)
    b += pots(1.2, 4.5, -.05, 6.35, 4) + gate(2.5, 3.0, 2.4, "#4d3a33") + [slab(0, 8.83, -.03, 0, 0, 2.85, foot), slab(8.8, 10.0, 5.2, 10.6, 5.6, 5.75, SLAB)] + [slab(9.91, 10.02, d, d + .1, 0, 8.4, umb) for d in (5.18, 10.42)] + [slab(9.93, 9.97, 5.25, 10.5, y, y + .05, soot) for y in (5.9, 6.6)] + [slab(9.93, 9.97, 5.3 + .25 * k, 5.33 + .25 * k, 5.75, 6.6, soot) for k in range(21)]
    b += thujas(-3.6, 1.6, -4.4, 2.9, 5) + thujas(-1.6, .2, -1.2, 6.5, 2, wide=1.5) + lane((-3.1, -4.4), (3.3, -7.1), "pales", "#4d352c", CREAMB) + lane((3.3, -7.1), (11.2, -10.5), "pales", "#4d352c", CREAMB) + thujas(8.2, 12, -8.0, 2.4, 5)
    li("440049609", "Szary dom z loggiami wyciętymi w szczycie, ul. Bluszczowa 29A",
       "a house under one wide gable to Liliowa in weathered grey render on a pale blue-grey foot: at the left two loggias cut into the corner behind black "
       "iron bars, the upper one with pots of geraniums, a dark garage door under them, a window of three lights in the peak and a side balcony on thin posts; "
       "thujas behind brown pales and piers of cream brick.", [22.9820521, 53.8339971], 9.7, 12.9, colors(grey, umb, WHITE, "#a9aeb0", chimney="#a5604a"), low,
       [flat([.3, 8.6, 1.8, 10.3], umb, low + .1)], b, party=False, low=[(-.6, 4.7, -.8, 1.4, 2.85), (8.8, 10.2, -.8, 13, .05), (-.6, 8.81, 10.62, 13.2, 6.6)], chimneys=[(5.6, 3.6, 12.6)], outer=(),
       rear=[(2.0, 1.4, 3.6, 1.4), (6.0, 1.4, 3.6, 1.4)], facades=dict(left=holes((3.6, 1.2, 3.8, 1.3), (6.6, 1.2, 3.8, 1.3), (3.6, 1.2, 6.5, 1.2))), seen="the front and a slant of both sides", over=.1)
    # 31
    pale, salmon, redt = "#d3d2be", "#cfa98f", "#9a4a40"
    b, low = tent(9.9, 10.6, (5.4, 10.95), (8.1, 8.1), pale, redt, "#4a3834", at=.9, over=(.5, .8), out=.7, verge="#4a342e")
    b += windows([(3.2, 1.8, 7.2, 8.7, 2), (6.9, .9, 7.3, 8.5, 1), (6.8, 1.0, 4.4, 5.6, 1), (3.2, 1.7, 4.0, 5.5, 2), (3.7, .9, 9.0, 9.6, 1), (6.9, .8, 9.0, 9.6, 1)], WHITE) + [slab(.86, 9.93, -.03, 0, 0, 2.7, salmon), slab(.87, .9, 0, 10.6, .125, 2.7, salmon)]
    b += [slab(8.9, 9.87, -.04, 0, 6.6, 8.5, "#8f8c7c"), slab(9.9, 9.94, .02, 1.4, 6.6, 8.3, "#8f8c7c"), slab(8.9, 10.0, -.12, 0, 6.45, 6.6, "#c5c0b4")] + fins(8.9, 9.95, -.09, 6.6, .9, "pales", soot)
    b += [slab(1.0, 5.8, 10.6, 14.7, 2.5, 2.72, "#8a5a44"), sheet(.6, 6.0, 10.6, 14.9, 6.3, 5.3, "#5d3a30"), slab(.95, 5.8, 14.62, 14.68, 2.8, 3.7, "#9a4a34", pattern="timber"), slab(.97, 1.03, 10.7, 14.6, 2.8, 3.7, "#9a4a34", pattern="timber")] + [p for d in (10.8, 12.7, 14.5) for p in posts((1.0, 5.7), d, 5.6, "#7a4434", .14, 2.6)]
    b += [slab(1.2 - .29 * (k + 1), 1.2 - .29 * k, 9.4, 10.5, -.2, 2.6 * (9 - k) / 10, "#a8988a") for k in range(9)] + [slab(3.9, 6.2, 2.6, 3.3, 9.9, 12.0, "#a8483c", pattern="brick")]
    b += spruce(-1.8, -1.6, 4.0, 10.5, "#3f5f36") + [shrub(1.4 + 1.6 * k, -4.0 - .5 * k, 2.2, 2.6 + .3 * (k % 2), "#6d8a3c", "#7f9a48") for k in range(5)] + thujas(10.6, 11.8, -5.0, 7.5, 1, wide=1.5)
    b += lane((2.6, -4.6), (14.5, -9.4), "pales", "#43322c", WHITEB, high=1.45)
    li("440050165", "Kremowoszary dom z drewnianą werandą od ogrodu, ul. Bluszczowa 31",
       "a house under one gable in pale olive-grey render on a salmon foot, with small windows scattered over the front, a roof of wine-red tile-sheet with a wide "
       "brick chimney, and towards the crossing a veranda of red-brown timber on a rendered base with stairs beside it; a tall spruce stands at the corner, dark pales run between "
       "piers of white brick.", [22.9819165, 53.8337925], 9.9, 14.8, colors(pale, redt, WHITE, "#b8947c", chimney="#a8483c"), low, [flat([1.2, 9.6, .3, 10.3], redt, low + .1)], b, party=False,
       low=[(-.5, 6.0, 10.62, 15.2, 2.5), (-.5, .9, -.5, 10.62, .05)], outer=(), rear=[(7.6, 1.4, 3.6, 1.4), (4.0, 1.0, 2.8, 2.1), (3.4, 1.2, 6.8, 1.3), (7.4, 1.0, 6.8, 1.3)],
       facades=dict(left=holes((8.8, 1.5, 6.6, 1.3), (8.8, 1.5, 3.8, 1.3), (8.6, 1.2, .9, 1.0), (4.2, .9, 3.4, 2.0))), seen="the front from Liliowa and the back with the veranda from the crossing", over=.1)
    # 37: the villa
    cream, terra, tileb, wood, spr = "#e8dfb8", "#a5543c", "#6d4438", "#6d3a2c", "#5f7f7a"
    b = [body([(2.3, 5.0), (6.1, 5.0), (6.1, 8.35), (4.25, 10.15), (2.3, 8.15)], 0, 5.0, cream), pitch(1.8, 7.62, 4.25, 10.2, -.5, 6.0, tileb), pitch(4.25, 10.2, 6.65, 7.8, -.5, 6.0, tileb), pitch(1.8, 7.48, 4.25, 10.06, -.56, -.5, wood, .28), pitch(4.25, 10.06, 6.65, 7.66, -.56, -.5, wood, .28)]
    b += [slab(3.3, 5.6, -.03, 0, 1.2, 7.1, terra), arch(3.65, 5.25, 4.75, 6.55, "#4a2c24", out=.05)] + [arch(3.74, 4.42, 4.8, 6.3, "#6d7f8a", out=.07), arch(4.48, 5.16, 4.8, 6.3, "#6d7f8a", out=.07), slab(3.7, 5.2, -.1, -.05, 5.75, 5.81, "#4a2c24")] + windows([(3.95, .8, 2.7, 4.05, 2), (4.95, .8, 2.7, 4.05, 2)], "#4a2c24", -.03)
    b += bow(4.45, 1.2, 4.72, .85, "#7a4438", "#3a2a26") + [arch(3.85, 4.75, 8.35, 8.85, "#4a2c24", out=.03), arch(3.92, 4.68, 8.38, 8.78, "#6d7f8a", out=.05)]
    P = ((0, .7), (2.3, .7))
    b += [on(P, 0, 2.25, 1.0, 4.9, terra, out=.03), face(P, [(.45, 1.05), (1.75, 1.05), (1.75, 3.2), (1.6, 3.7), (1.1, 3.95), (.6, 3.7), (.45, 3.2)], "#4d2c24", out=.05), slab(.7, 1.5, .62, .64, 1.1, 3.0, "#6d3a2c"), slab(-.03, .0, .7, 5.0, 1.0, 4.9, terra)] + steps(.3, 1.9, 1.05, 5, .6, "#a5543c") + pitch_rails(.25, .6, -1.0, 1.1, .1, wood) + pitch_rails(1.95, .6, -1.0, 1.1, .1, wood)
    b += [sheet(-.4, 2.3, .4, 3.5, 5.0, 6.7, tileb)] + [slab(0, 14.12, .67, .7, 0, 1.0, "#8a6a58"), slab(2.28, 6.12, -.03, 0, 0, 1.0, "#8a6a58")] + windows([(12.0, 1.0, 2.6, 4.0, 2)], "#4a2c24", .7)
    R = side(14.1, 15.3)
    b += [on(R, 4.4, 7.0, 1.5, 8.2, terra, out=.03), face(R, [(4.9, 5.0), (6.5, 5.0), (6.5, 6.4), (6.2, 7.0), (5.7, 7.2), (5.2, 7.0), (4.9, 6.4)], "#4a2c24", out=.05), face(R, [(5.0, 5.05), (6.4, 5.05), (6.4, 6.35), (6.1, 6.9), (5.7, 7.08), (5.3, 6.9), (5.0, 6.35)], "#6d7f8a", out=.07), slab(14.1, 15.1, 4.3, 7.1, 4.7, 4.86, "#7a4438")]
    b += [slab(15.02, 15.06, 4.35 + .2 * k, 4.38 + .2 * k, 4.86, 5.8, "#3a2a26") for k in range(14)] + [slab(15.0, 15.08, 4.3, 7.1, 5.78, 5.84, "#3a2a26")]
    Lw = ((0, 15.3), (0, 0))
    b += window_on(Lw, 4.0, 1.3, 2.7, 4.0, "#4a2c24") + window_on(Lw, 7.5, 1.3, 2.7, 4.0, "#4a2c24") + [slab(-.5, 2.0, 5.6, 9.4, 5.6, 8.2, cream)]
    b += [on(((-.5, 9.4), (-.5, 5.6)), 1.0, 2.8, 5.8, 7.6, terra, out=.03), face(((-.5, 9.4), (-.5, 5.6)), [(1.2, 6.0), (2.6, 6.0), (2.6, 6.7), (2.3, 7.2), (1.9, 7.35), (1.5, 7.2), (1.2, 6.7)], "#6d7f8a", out=.05)]
    b += [dict(shape="loft", axis="d", rect_m=[-1.0, 4.3, 5.0, 7.5], from_m=7.6, to_m=9.75, ends_m=[[-1.0, 4.3, 7.6, 7.75], [-1.0, 4.3, 9.6, 9.75]], color=tileb, top=tileb), dict(shape="loft", axis="d", rect_m=[-1.0, 4.3, 7.5, 10.0], from_m=7.6, to_m=9.75, ends_m=[[-1.0, 4.3, 9.6, 9.75], [-1.0, 4.3, 7.6, 7.75]], color=tileb, top=tileb)]
    b += [face(((-.5, 9.4), (-.5, 5.6)), [(0, 8.0), (3.8, 8.0), (1.9, 9.55)], cream, out=0, near=-3.0)]
    b += spruce(7.9, -1.6, 4.4, 9.6, spr) + spruce(16.5, -2.8, 4.4, 7.4, "#3f5a3a") + [shrub(3.0, -1.2, 2.4, 2.0, "#3f5a30"), shrub(1.9, -2.4, 1.6, 1.0, "#7a3a34"), shrub(11.6, -.8, 2.2, 1.5, "#5f7a34")] + lane((-1.6, -2.9), (13.4, -8.4), "pales", "#5a4438", WHITEB, ("#c9c5bb", .45), 1.5, cap="#8a4a3a")
    li("439564689", "Willa z ceglastymi wnękami i półkolistym balkonem, ul. Bluszczowa 37",
       "a villa of several gables on the corner of Liliowa: cream walls with panels of brick red round its openings, in the steep front gable an arched door on a round iron "
       "balcony, a pair of brown windows under it and a half-round one in the peak, a brick-red porch with an arched entrance up terracotta steps; arched windows in the "
       "side gables too, a blue spruce before the front, white brick piers with little red roofs.", [22.9820078, 53.8334127], 14.1, 15.3, colors(cream, tileb, "#4a2c24", "#7a5c4c", chimney=WHITEB), 5.9,
       [gable([0, 8.6, .7, 15.3], 10.05, 5.9, tileb, cream), par(5.5, 14.1, .7, 10.5, 6.6, 9.7, tileb, cream, (0, .5))], b, party=False, low=[(8.6, 14.6, 10.52, 15.8, .05)], chimneys=[(6.4, 7.0, 11.0)], outer=(),
       rear=[(2.5, 1.4, 2.7, 1.4), (6.0, 1.4, 2.7, 1.4), (4.3, 1.4, 6.0, 1.3)], seen="the front, the left side from no. 31 and the right gable from no. 41", over=.5, plinth=.02)
    # 41: the cottage
    milk, redr, honey, trunk = "#e6dfcd", "#b8604a", "#a88048", "#b08058"
    b = windows([(2.0, 1.15, 2.1, 3.4, 2)], honey) + [slab(2.95, 3.65, -.05, 0, .55, 2.9, "#a5562c"), slab(3.1, 3.5, -.07, -.03, 1.3, 2.6, "#5a6a70"), slab(4.35, 5.05, -.06, 0, .55, 2.9, "#3a3a40"), slab(.95, 2.55, -.08, 0, 3.75, 4.0, "#8a5a3a")] + rubble(((0, 0), (8.9, 0)), 5.1, 6.6, .55, 2.9, "#b89a80", ("#c5a284", "#a8806a", "#d0b49a"), size=.3)
    b += [slab(2.7, 6.9, -1.7, 0, 0, .5, "#a8786a")] + [dict(slab(t - .16, t + .16, -1.6, -1.28, .5, 3.5, trunk), shape="column") for t in (3.95, 6.6)] + [pitch(2.7, 3.45, 5.0, 5.05, -2.0, .02, redr), pitch(5.0, 5.05, 7.3, 3.45, -2.0, .02, redr), body([(3.0, 3.5), (7.0, 3.5), (5.0, 4.9)], -1.75, -1.68, "#8a3f34", pattern="timber_upright")]
    b += steps(4.0, 5.4, .45, 2, -1.7) + [slab(-3.4, 0, .5, 6.0, 2.3, 2.45, "#5a5450")] + posts((-3.3,), .6, 2.3, "#6d5a4a") + posts((-3.3,), 5.8, 2.3, "#6d5a4a")
    k = 3.0 / 4.95
    b += [dict(shape="loft", axis="d", rect_m=[t - .45, t + .45, 2.0, 3.1], from_m=round(5.4 + k * 2.0, 2), to_m=round(5.4 + k * 3.1 + .2, 2), ends_m=[[t - .45, t + .45, 5.4 + k * d + .1, 5.4 + k * d + .19] for d in (2.0, 3.1)], color="#4a4440", top="#5a6a78") for t in (1.9, 5.9)] + [slab(t - .1, t + .1, 4.2, 4.4, 7.9, 8.6, redr) for t in (4.9, 5.7)]
    b += lane((1.0, -5.4), (2.6, -7.2), "none", "#5a5c60") + [on(((.2, -5.2), (3.2, -6.4)), 0, 3.2, .1 + .3 * k, .36 + .3 * k, "#5a5c60", out=.03) for k in range(5)] + lane((3.2, -6.9), (9.4, -6.8), "iron", "#b9bcbe", None, ("#6a6c70", .35), 1.5) + foliage([[2.6, 5.0, .3, 1.7]], d=-7.0, size=.5, colors=("#5a8030", "#4d7028", "#6a9038")) + lane((-3.7, -5.4), (-.2, -5.4), "pales", "#8a7058", WHITEB, None, 1.6)
    b += [shrub(7.6, -4.0, 3.0, 3.2, "#5a7434"), shrub(8.2, -1.0, 2.0, 3.6, "#4f6a34")] + spruce(12.6, -4.0, 4.6, 8.5, "#3f5a34")
    bl("439564806", "Domek pod czerwoną dachówką z gankiem na pniach, ul. Bluszczowa 41",
       "a cottage with the ridge along the street under orange-red tiles: cream walls, a window in honey-coloured wood, before the two doors a porch with a boarded gable that stands on "
       "peeled tree trunks, a patch of stone facing beside the dark door, two roof windows, a carport at the left; grey bars overgrown with a vine. The notices on the fence are left out.",
       [22.9819319, 53.8332262], 8.9, 9.9, colors(milk, redr, honey, "#b5aa98", chimney="#a5503c"), 5.35, [par(0, 8.9, 0, 9.9, 5.35, 8.4, redr, milk, (.35, .35))], b, party=False, chimneys=[(3.6, 4.7, 9.3)],
       outer=[(3.0, 1.0, 1.6, 1.3, honey), (7.0, 1.0, 1.6, 1.3, honey), (5.0, 1.2, 5.6, 1.2, honey)], rear=[(2.4, 1.4, 1.6, 1.4), (6.2, 1.8, .4, 2.3)], facades=dict(left=holes((5.0, 1.2, 5.6, 1.2, honey))), seen="the front", over=.45)
    # 44
    amber, plum, rust44, dark = "#e2b05e", "#6f4a48", "#7a4c3e", "#4a322a"
    b = windows([(2.0, 1.75, 6.4, 7.7, 2), (2.0, 1.8, 3.7, 5.0, 2)], dark) + windows([(5.0, 2.0, 6.3, 7.7, 2), (5.0, 2.0, 3.5, 4.9, 2), (5.4, 1.4, 1.1, 2.2, 2)], dark, 1.38) + [slab(4.12, 4.17, .3, 1.1, 5.7, 7.7, dark), slab(4.12, 4.17, .3, 1.1, 2.95, 4.95, dark), slab(4.1, 4.13, 0, 1.5, 0, 2.9, plum)]
    b += deck(4.1, 8.7, 5.65, -.1, 1.5, "iron", soot, "#d9a850", 1.0) + deck(4.1, 7.8, 2.9, -.1, 1.5, "iron", soot, plum, 1.0) + pots(5.6, 7.6, .1, 3.3, 4) + gate(1.7, 2.4, 2.15, "#4d302a") + [slab(.6 + .38 * k, .86 + .38 * k, -.11, -.08, 1.55, 1.95, "#6d7a80") for k in range(6)]
    b += [slab(7.85, 8.75, 1.6 + .3 * k, 1.9 + .3 * k, -.2, .22 * (k + 1), "#9a8a7a") for k in range(12)] + [slab(8.72, 8.76, 1.6 + 1.1 * k, 1.64 + 1.1 * k, .2 + .8 * k, 1.2 + .8 * k, soot) for k in range(4)]
    b += [shrub(3.6, -1.6, 1.8, 3.4, "#5a7a38", "#c86a80"), shrub(2.0, -.8, 1.6, 2.4, "#4f7030"), shrub(5.0, -1.4, 1.2, 1.6, "#6a8040", "#c84a6a")] + lane((-3.6, -4.55), (7.0, -4.55), "iron", "#2c2a2b", None, ("#9a8a80", .25), 1.7) + lane((7.0, -4.55), (11.5, -4.55), "iron", "#2c2a2b", None, None, 1.75)
    wing, low = envelope(7.8, 10.0, 4.1, (6.1, 11.2), 1.55, (4.0, 8.9), 1.38, 1.4, -.3, amber, rust44, "#8a5a34", ground=(2.9, plum))
    bl("440050169", "Bursztynowy dom z czarnymi balustradami, ul. Bluszczowa 44",
       "the left half of the pair with no. 42: warm amber over a plum-brown ground floor, dark brown windows, two loggias with black iron under the tall gable, the upper balcony running on past the "
       "corner, a garage door with a row of small panes, outside stairs along the side, roses and a black gate of patterned iron.", [22.9814008, 53.8336429], 7.8, 14.1, colors(amber, rust44, dark, "#5a3c3a", chimney="#6a4a40"), 8.5,
       [par(0, 4.4, 0, 10.0, 8.5, 10.9, rust44, amber)], wing + b, mirror=True, low=[(4.1, 9.4, -.8, 10.02, low), (-.5, 9.4, 10.02, 14.6, 2.4)], ground=(2.9, plum), chimneys=[(1.0, 5.2, 11.8)], outer=side_holes(),
       rear=[(2.0, 1.4, 3.6, 1.4), (2.0, 1.4, 6.5, 1.3), (6.0, 1.2, 3.6, 1.4)], seen="the front and the left side")
    # 46
    chalk, wine, pane46, claret = "#dedad2", "#7a4240", "#4d3a34", "#8a4038"
    b, low = tent(10.6, 13.1, (5.9, 8.95), (5.5, 5.6), chalk, claret, "#5a403a", at=1.05, over=(1.0, .9), out=.7)
    b += windows([(3.3, 1.2, 5.7, 6.9, 2), (5.85, 1.05, 5.75, 6.85, 2), (8.3, 1.0, 5.8, 6.9, 2), (2.55, .8, 2.9, 4.15, 1), (3.65, .75, 2.9, 4.15, 1)], pane46) + [slab(1.02, 10.63, -.03, 0, 0, 1.65, wine), slab(5.3, 6.2, -.04, 0, 8.0, 8.35, "#8a8076"), slab(7.9, 8.7, -.05, 0, .7, 1.35, "#8a8a8a")] + [slab(7.95 + .15 * k, 7.99 + .15 * k, -.09, -.05, .7, 1.35, "#2f2d2e") for k in range(6)]
    b += [slab(4.4, 6.9, -1.3, 0, 1.45, 1.68, "#8a5a4c"), slab(4.4, 6.9, -1.32, -1.26, 1.65, 2.6, "#5a332a", pattern="timber"), slab(6.86, 6.92, -1.3, 0, 1.65, 2.6, "#5a332a", pattern="timber"), slab(4.42, 6.88, -1.29, -1.27, 2.6, 4.1, "#6d7a80"), sheet(4.1, 7.2, -1.5, 0, 4.15, 4.75, claret, over=.1)] + posts((4.4, 5.2, 6.05, 6.8), -1.34, 4.15, "#5a332a", .1, 1.6)
    b += [slab(4.4 - .3 * (k + 1), 4.4 - .3 * k, -1.2, -.1, -.2, 1.6 * (7 - k) / 8, "#a89a90") for k in range(7)] + [pitch(2.2, .9, 4.4, 2.55, -1.28, -1.22, "#5a332a", .12)] + [slab(2.3 + .5 * k, 2.38 + .5 * k, -1.29, -1.23, .1 + .33 * k, 1.0 + .38 * k, "#5a332a") for k in range(5)]
    b += [dict(shape="prism", rect_m=[-.02, 1.05, 4.7, 7.9], plan_m=[[1.05, 4.7], [-.02, 5.5], [-.02, 7.2], [1.05, 7.9]], from_m=1.65, to_m=5.0, color="#7d3f36", top=claret, pattern="timber"), dict(shape="prism", rect_m=[10.6, 11.9, 4.5, 7.8], plan_m=[[10.6, 4.5], [11.9, 5.3], [11.9, 6.9], [10.6, 7.8]], from_m=1.65, to_m=5.0, color="#7d3f36", top=claret, pattern="timber")] + window_on(((-.02, 7.2), (-.02, 5.5)), .85, 1.1, 2.8, 4.2, pane46)
    b += [shrub(1.6 + 1.5 * k, -2.6, 1.7, 1.3 + .3 * (k % 2), "#8a9048", "#a8483c" if k % 3 == 1 else "#7a8a48") for k in range(5)] + thujas(-2.4, .4, -3.0, 2.0, 3, ("#6a8a34", "#7a9a3c")) + [shrub(10.4, -1.8, 3.0, 4.0, "#5f7f34", "#6f9040")]
    b += lane((-3.5, -4.6), (12.5, -4.4), "pales", "#4a322c", "#a5584a", ("#a5584a", .4), 1.35)
    bl("440049719", "Biały dom z przeszklonym gankiem z desek, ul. Bluszczowa 46",
       "a white house on a wine-red foot under one wide low gable, dark windows in two rows, at the entrance a glazed veranda with slanting brown boards under its own little roof and wooden stairs up to it, "
       "many-sided boarded bays on both sides, a slatted vent in the peak; dark pales on a wall of red brick. The banner on the fence is left out.", [22.9814457, 53.8334872], 11.9, 13.1, colors(chalk, claret, pane46, "#5f3634", chimney="#8a4438"), low,
       [flat([1.4, 10.3, .3, 12.8], claret, low + .1)], b, party=False, low=[(-.5, 1.05, -.5, 13.5, .05), (10.6, 12.4, -.5, 13.5, .05), (-.5, 4.6, 9.02, 13.5, 3.3)], chimneys=[(8.2, 7.6, 8.9)], outer=(), rear=[(6.6, 1.4, 2.8, 1.4), (6.0, 1.2, 5.8, 1.1)],
       facades=dict(left=holes((3.0, 1.0, .5, .8), (10.4, .9, .5, .8))), seen="the front and both sides", over=.1)
    # 48
    ash, ruby, oak = "#c9c2b4", "#7a3a46", "#8a5030"
    b = windows([(2.0, 1.4, 6.5, 7.9, 2), (2.0, 1.4, 3.6, 5.1, 2), (2.4, .9, 1.1, 2.1, 1)], oak) + windows([(6.2, 1.1, 5.9, 7.7, 2), (6.2, 1.1, 3.0, 4.9, 2), (5.1, .7, 1.2, 2.0, 1), (5.9, .6, 9.4, 10.0, 1)], oak, 1.1) + [slab(4.02, 4.08, .02, 1.1, 2.9, 8.6, "#8a4438")]
    b += deck(4.0, 7.75, 5.7, -.1, 1.1, "pales", "#3f3230", "#b5aea0") + deck(4.0, 7.75, 2.9, -.1, 1.1, "pales", "#3f3230", ruby) + [slab(4.0, 7.7, .0, 1.1, 0, 2.72, ruby), slab(7.6, 7.7, .0, 1.1, 2.72, 8.4, "#8a4a40")] + windows([(5.1, .7, 1.2, 2.0, 1)], oak)
    b += spruce(2.0, -2.2, 3.4, 7.0, "#3f5a38") + thujas(-1.5, 1.0, -3.2, 6.6, 2, ("#46602e", "#4f6a34"), 1.7) + thujas(3.6, 5.4, -3.2, 4.4, 2, ("#46602e", "#4f6a34"), 1.3) + lane((0, -4.6), (8.7, -5.3), "pales", "#5a3430", CREAMB, ("#a8a298", .15), 1.4) + thujas(10.6, 11.6, 6.0, 2.6, 1, wide=1.2)
    pair_house(bl, "440049907", "Szary dom na wiśniowym parterze za świerkami, ul. Bluszczowa 48",
               "the right half of a pair with the tall lopsided gable: old grey-beige render over a cherry ground floor, brown windows, two loggias with close dark pales, dark red verges, a tall chimney; spruces and "
               "thujas hide the plain bay from the street.", [22.9815012, 53.8332924], 7.7, 9.9, 4.0, (5.6, 11.5), 1.5, (3.9, 9.0), 1.1, .5, ash, ruby, "#4d3a36", 8.8, 11.0, b, ground=(2.8, ruby), cols=colors(ash, "#7a4a44", oak, "#5f2e38", chimney="#7a7068"),
               flush=True, chimneys=[(6.6, 6.4, 11.9)], outer=[(3.0, .9, 3.6, 1.2, oak), (6.6, .9, 3.6, 1.2, oak), (3.4, .8, .9, 1.0, oak), (4.6, .8, .9, 1.0, oak)], seen="the front and the right side", verge="#7a342e")
    # 52
    straw, brk52, tar = "#d0c88a", "#a8603f", "#5a4a42"
    b = windows([(5.7, 1.1, 3.9, 5.1, 2), (2.2, 1.6, 3.7, 5.1, 2), (2.2, 1.3, 1.1, 2.2, 2)], "#6d3a2c") + [slab(0, 7.72, -.03, 0, 0, 2.85, brk52, pattern="brick"), slab(4.8, 6.7, -.75, 0, 2.95, 3.1, "#8a8a80"), slab(4.8, 6.7, -.78, -.74, 3.1, 3.95, "#5f8a78"), sheet(4.8, 6.7, -.8, 0, 3.0, 3.1, "#5f8a78", over=.05)]
    b += [slab(7.7, 7.75, 0, 10.0, .125, 2.85, brk52, pattern="brick"), *dish(1.6, 8.05, 5.6, .42, line=((8.05, 0), (8.05, 10)))] + thujas(-.8, 4.2, -3.4, 7.0, 3, ("#46602e", "#5a7034"), 1.7) + thujas(5.4, 7.4, -2.6, 2.0, 2) + lane((-2.6, -5.2), (11.4, -5.3), "iron", "#6d332c", None, None, 1.35)
    bl("440049939", "Oliwkowy dom z ceglastym parterem, ul. Bluszczowa 52",
       "the left half of the pair with no. 48, built a storey lower: olive-yellow over a ground floor of orange-brown brick tiles, a brown window with a green awning on its small balcony, one long slope of brown "
       "corrugated sheet; thujas in front, wine-red iron along the pavement.", [22.9815236, 53.8332247], 7.7, 10.0, colors(straw, tar, "#6d3a2c", "#7a4a3a", chimney="#9a9084"), 5.5, [par(0, 7.7, 0, 10.0, 5.5, 9.0, tar, straw, (0, .5))], b, mirror=True,
       chimneys=[(4.0, 5.4, 9.8)], outer=[(4.4, 1.0, 6.2, 1.2, "#6d3a2c"), (2.0, .7, .9, 1.0), (3.2, .7, .9, 1.0)], rear=[(2.0, 1.4, 3.6, 1.4), (5.6, 1.4, 3.6, 1.4)], seen="the left half of the front and the left side", over=.5)
    # 56: one house drawn on the map as two outlines
    mist, bluef, graph = "#dfe0de", "#a9b0ba", "#4c4a50"
    fr, bay = "#e9e7e0", [[0, 1.6], [1.8, .0], [3.6, .0], [4.3, .8], [4.4, 1.6]]
    b = [dict(shape="prism", rect_m=[0, 4.4, 0, 2.6], plan_m=bay + [[4.4, 2.6], [0, 2.6]], from_m=0, to_m=4.6, color=mist, top=graph), dict(shape="prism", rect_m=[-.03, 4.43, -.03, 2.6], plan_m=[[-.03, 1.58], [1.79, -.03], [3.62, -.03], [4.33, .78], [4.43, 1.58], [4.43, 2.6], [-.03, 2.6]], from_m=0, to_m=1.7, color=bluef, top=bluef)]
    b += windows([(2.7, 1.7, 2.3, 4.0, 2), (2.7, .9, .5, 1.4, 1)], fr, -.03) + window_on(((0, 1.6), (1.8, 0)), 1.45, .7, 2.3, 4.0, fr, across=1) + window_on(((3.6, 0), (4.3, .8)), .53, .6, 2.3, 4.0, fr, across=1) + window_on(((0, 1.6), (1.8, 0)), 1.4, .6, .6, 1.3, fr, across=1)
    b += [slab(-.3, 4.7, -.35, 2.6, 4.5, 4.68, graph)] + [on(line, 0, s, 4.8 + .33 * k, 5.0 + .33 * k, "#4a3a3c", out=.03) for k in range(3) for line, s in ((((-.2, 1.4), (1.7, -.25)), 2.5), (((1.7, -.25), (3.7, -.25)), 2.0), (((3.7, -.25), (4.6, .8)), 1.4))] + [slab(4.6, 4.66, .85, 2.4, 4.8 + .33 * k, 5.0 + .33 * k, "#4a3a3c") for k in range(3)]
    b += [body([(.5, 5.0), (4.7, 5.0), (4.7, 7.2), (2.6, 9.1), (.5, 7.2)], 2.6, 7.0, mist), pitch(.0, 6.85, 2.6, 9.2, 2.1, 7.2, graph), pitch(2.6, 9.2, 5.2, 6.85, 2.1, 7.2, graph)] + windows([(2.6, 2.4, 5.6, 6.9, 3)], fr, 2.6)
    b += [arch(4.62, 5.95, .9, 4.0, mist, d=3.0, out=.02), slab(4.85, 5.8, 2.9, 2.97, 1.0, 3.3, "#3a3034"), slab(4.5, 5.0, 1.6, 3.0, 0, 1.6, bluef), slab(4.4, 7.0, 1.4, 3.0, 4.1, 4.3, graph)] + steps(4.7, 6.0, .95, 6, 2.7, "#8a6a60") + posts((6.75,), 1.6, 4.2, mist, .22)
    b += lane((-9.0, -4.0), (11.4, -4.6), "slats", "#5f3f38", None, ("#c9c7c0", .2), 1.35, 3.0) + thujas(8.2, 12.0, 1.0, 3.4, 7, ("#4f6f34", "#587838"))
    bl("440049735", "Biały dom z wykuszem pod balkonem, ul. Bluszczowa 56",
       "a house of one storey and an attic on a blue-grey foot, drawn on the map as two outlines: a broad bay of many sides with white windows, a balcony of dark level boards on top of it before a gabled wall dormer, the door "
       "under an arched porch up brown steps, a roof of graphite tile-sheet; brown slats along the pavement.", [22.9815720, 53.8330832], 7.0, 13.2, colors(mist, graph, fr, bluef, chimney="#a89a90"), 5.3,
       [par(0, 7.0, 2.6, 12.1, 5.6, 9.7, graph, mist, (0, .6))], b, party=True, low=[(-.5, 4.45, -.5, 2.6, .05), (4.4, 7.4, -.5, 3.02, .05), (-.5, 7.4, 12.12, 13.6, 3.0)], ground=(1.7, bluef), chimneys=[(4.6, 5.6, 10.4)], outer=[(5.0, 1.1, 2.4, 1.3, fr), (9.0, 1.1, 2.4, 1.3, fr), (7.0, 1.2, 6.2, 1.2, fr)],
       rear=[(2.0, 1.4, 2.4, 1.4), (5.0, 1.4, 2.4, 1.4)], over=.55)
    b = windows([(2.7, 1.7, 2.1, 3.8, 2), (2.7, 1.7, .35, 1.1, 2)], fr) + [shrub(.6, -2.4, 1.6, 1.0, "#5f7f3c")] + thujas(-3.4, -.6, -1.0, 2.2, 2)
    bl("440050052", "Lewa połowa białego domu z wykuszem, ul. Bluszczowa 56",
       "the left part of the house with the bay: the same white walls on a blue-grey foot, one broad white window over a cellar one, the graphite roof falling low over it.", [22.9815521, 53.8330234], 5.6, 9.6, colors(mist, graph, fr, bluef, chimney="#a89a90"), 4.6,
       [par(0, 5.6, 0, 9.6, 4.6, 9.7, graph, mist, (.7, 0))], b, party=True, mirror=False, low=[(-.5, 1.25, -.5, 4.75, .05)], ground=(1.55, bluef), rear=[(2.6, 1.4, 2.2, 1.4)], facades=dict(left=holes((3.0, 1.1, 2.2, 1.3))), outer=(), over=.55)
    # 58 and 60
    ivory, tand, slate58, sumac = "#dcd8cc", "#b0a894", "#6a6660", "#8a4034"
    b = [body([(5.0, 8.75), (8.3, 8.75), (6.65, 12.25)], 0, 9.8, ivory), pitch(4.8, 8.4, 6.65, 12.3, -.35, 10.2, tand), pitch(6.65, 12.3, 8.65, 8.05, -.35, 10.2, tand), pitch(4.8, 8.28, 6.65, 12.18, -.4, -.35, "#6d5a50", .24), pitch(6.65, 12.18, 8.65, 7.93, -.4, -.35, "#6d5a50", .24)]
    b += windows([(1.8, 1.65, 6.9, 8.3, 2), (1.8, 1.65, 3.9, 5.3, 2), (6.1, 1.15, 3.9, 5.3, 1), (3.6, 3.9, .7, 2.25, 4), (6.6, .8, 9.7, 10.7, 1)], WHITE) + windows([(6.0, 1.0, 6.2, 8.2, 1)], WHITE, 1.3) + [slab(5.02, 8.28, .02, 1.3, 8.45, 8.75, "#5a463e")]
    b += [slab(5.0, 8.3, -.05, 1.3, 5.98, 6.15, "#c9c4b8")] + fins(5.05, 8.25, .05, 6.15, .95, "pales", "#4a3834") + [slab(8.18, 8.3, .02, .14, 6.15, 8.5, "#5a463e"), slab(8.26, 8.3, .2, 1.3, 6.2, 7.1, "#4a3834")]
    b += [slab(8.3, 10.0, 3.6, 7.6, 2.85, 3.0, SLAB), sheet(8.3, 10.0, 3.4, 8.2, 5.9, 4.7, "#8a5a48", "t", over=.15), slab(8.3, 9.7, 4.9, 9.6, 3.0, 4.7, ivory)] + posts((9.85,), 3.7, 4.8, "#7a4434", .12, 0) + [slab(9.9, 9.95, 3.65, 4.9, 3.1 + .25 * k, 3.25 + .25 * k, "#6d3f34") for k in range(4)] + [slab(8.5, 9.9, 3.62, 3.66, 3.1 + .25 * k, 3.25 + .25 * k, "#6d3f34") for k in range(4)] + [slab(8.5, 9.8, 3.5 - .3 * (k + 1), 3.5 - .3 * k, -.2, 2.9 * (9 - k) / 10, "#a89a90") for k in range(9)]
    b += [shrub(.8 + 1.0 * k, -1.2, .95, .95, "#3f5a30") for k in range(4)] + lane((.2, -5.0), (13.2, -6.0), "boards", sumac, "#8a5444", ("#8a5444", .2), 1.4, 2.8) + lane((9.5, -2.0), (12.6, 11.0), "boards", sumac, None, None, 1.3)
    bl("440050193", "Kremowy dom ze strzelistym szczytem nad loggią, ul. Bluszczowa 58",
       "the right half of a pair: cream-grey render, white windows, a wide one of four lights on the ground floor, and in the outer bay a sharp narrow gable standing over a loggia with dark pales; a side entrance under a "
       "little brown roof, ball-shaped shrubs, a fence of wine-red pales between brown brick piers.", [22.9816665, 53.8328763], 9.7, 10.0, colors(ivory, "#7a746a", WHITE, "#b5b0a4", chimney="#8a8276"), 8.8, [par(.2, 5.6, 0, 10.0, 8.8, 11.9, "#7a746a", ivory), flat([5.4, 8.2, 1.5, 9.8], tand, 8.85)], b,
       low=[(8.31, 10.2, -.5, 10.5, .05), (5.0, 8.32, -.5, 1.3, 6.0)], chimneys=[(1.6, 7.2, 12.6)], outer=(), rear=[(2.0, 1.4, 3.8, 1.4), (6.0, 1.4, 3.8, 1.4), (2.0, 1.4, 6.8, 1.3)], seen="the front and the right side", over=.4)
    khaki, tooth, foot60 = "#a9ab88", "#a59c86", "#5a463e"
    b = [body([(5.3, 8.6), (8.3, 8.6), (8.3, 10.1), (7.1, 12.2), (5.3, 8.95)], 0, 10.0, khaki), pitch(5.15, 8.7, 7.1, 12.25, -.3, 10.4, tooth), pitch(7.1, 12.25, 9.5, 8.05, -.3, 10.4, tooth), pitch(5.15, 8.58, 7.1, 12.13, -.35, -.3, "#5a463e", .24), pitch(7.1, 12.13, 9.5, 7.93, -.35, -.3, "#5a463e", .24)]
    b += [arch(6.3, 7.9, 8.0, 10.1, "#6d5648", out=.03), slab(7.07, 7.13, -.05, -.03, 8.0, 10.0, "#4d3a32")] + bow(7.1, 1.15, 7.95, .6, "#c5c2b0", "#3a3436") + windows([(6.35, 1.4, 5.6, 6.9, 2), (6.35, 1.45, 3.3, 4.6, 2), (6.5, 1.2, 1.2, 2.2, 2), (2.2, 1.5, 5.9, 7.2, 2), (2.2, 1.5, 3.4, 4.8, 2), (2.2, 1.4, 1.1, 2.3, 2)], WHITE)
    b += [slab(8.3, 10.2, 3.6, 8.0, 2.75, 2.92, SLAB), sheet(8.3, 10.2, 3.4, 8.2, 5.4, 4.7, "#a0705a", "t", over=.15)] + [slab(10.1, 10.15, 3.65, 7.95, 2.95 + .24 * k, 3.13 + .24 * k, "#4d3830") for k in range(4)] + [slab(8.4, 10.1, 3.62, 3.66, 2.95 + .24 * k, 3.13 + .24 * k, "#4d3830") for k in range(4)] + posts((10.05,), 3.7, 4.8, "#5a463e", .12, 0) + posts((10.05,), 7.8, 4.8, "#5a463e", .12, 0)
    b += spruce(4.6, -2.0, 3.6, 10.6, "#3f5a34") + spruce(1.6, -2.2, 4.2, 10.4, "#55706a") + thujas(8.6, 11.4, -5.0, 3.4, 4) + lane((-.6, -4.6), (7.6, -6.2), "iron", "#2c2b2d", None, ("#8a6a5c", .3), 1.5) + lane((7.6, -6.2), (12.6, -7.6), "boards", "#4f3a34", None, None, 1.6)
    bl("440049849", "Oliwkowy dom z łukowymi drzwiami w szczycie, ul. Bluszczowa 60",
       "the left half of the pair with no. 58: dull olive on a dark brown foot, the outer bay flush with the front under a tall gable of worn grey corrugated sheet, high in it a pair of round-headed plank doors on a small curved iron balcony, "
       "white windows below; a covered side porch with dark boards; two old spruces hide the middle of the front.", [22.9817256, 53.8328049], 8.3, 10.1, colors(khaki, "#8a8272", WHITE, foot60, chimney="#8a8276"), 8.7, [par(0, 5.6, 0, 10.0, 8.7, 11.9, "#8a8272", khaki), flat([5.4, 8.2, .3, 9.8], tooth, 8.75)], b, mirror=True,
       ground=(2.4, foot60), chimneys=[(1.4, 7.2, 12.6)], outer=[(4.6, .8, 3.2, 1.9, "#4d3a32")], rear=[(2.0, 1.4, 3.8, 1.4), (6.0, 1.4, 3.8, 1.4), (2.0, 1.4, 6.8, 1.3)], seen="the outer bay and the left side", over=.4)
    # 62
    snow, moss62, cocoa = "#e2dfd6", "#6d6458", "#5a3f36"
    b = windows([(1.85, 1.05, 2.15, 3.5, 1)], WHITE) + [slab(1.4, 2.3, -.09, -.07, 2.4 + .2 * k, 2.44 + .2 * k, "#b0b0ac") for k in range(5)] + [body([(3.2, 3.9), (6.6, 3.9), (4.9, 5.0)], -.6, 1.8, snow), pitch(2.7, 3.75, 4.9, 5.2, -.9, 3.2, moss62), pitch(4.9, 5.2, 7.1, 3.75, -.9, 3.2, moss62), pitch(2.7, 3.62, 4.9, 5.07, -.95, -.9, cocoa, .24), pitch(4.9, 5.07, 7.1, 3.62, -.95, -.9, cocoa, .24)]
    b += [slab(3.4, 6.1, 1.3, 1.42, .9, 3.9, cocoa), slab(3.9, 5.1, 1.22, 1.3, .95, 3.3, "#3a2c26"), slab(3.4, 6.2, -.6, 1.4, 0, .9, "#8a6a5c")] + posts((3.4, 5.7), -.5, 3.9, WHITEB, .34, 0) + steps(4.0, 5.4, .9, 4, -.6, "#a89484") + [slab(6.4, 8.6, 1.0, 1.1, 0, 2.7, "#2f2826")]
    b += gate(7.5, 2.2, 2.55, "#6d4a3c") + [shrub(1.4, -.2, .4, .5, "#5f8038", base=1.5), shrub(2.4, -.2, .4, .5, "#5f8038", base=1.5), shrub(3.0, -1.4, 1.0, 1.0, "#d9d6d0", "#e6e4de")]
    b += lane((-3.6, -10.0), (2.6, -10.3), "boards", "#4d3730", None, None, 1.6) + lane((2.6, -10.3), (3.9, -5.6), "boards", "#4d3730", None, None, 1.5) + lane((7.6, -7.0), (13.0, -10.0), "boards", "#4d3730", None, None, 1.6) + thujas(8.6, 12.5, -8.0, 3.0, 4) + thujas(-4.4, -2.0, -3.0, 2.8, 3) + [slab(-4.0, -.5, 3.0, 3.06, 1.9 + .25 * k, 2.08 + .25 * k, "#4d3730") for k in range(4)]
    bl("440049943", "Biały parterowy dom z kopertowym dachem, ul. Bluszczowa 62",
       "a white bungalow under a hipped roof of moss-brown tiles: in the middle a recessed entrance with a dark brown door behind white brick posts under a small gable, one window with blinds at the left and a brown garage "
       "at the right; a paved yard behind a high fence of brown boards.", [22.9818254, 53.8326832], 9.0, 12.1, colors(snow, moss62, WHITE, cocoa, chimney="#a08c80"), 4.05, [dict(gable([0, 9.0, 0, 12.1], 7.0, 4.05, moss62, snow), kind="hip")], b, party=False, low=[(3.3, 6.2, -.5, 1.42, .05)],
       chimneys=[(3.6, 4.2, 7.9)], outer=[(4.0, 1.2, 1.2, 1.3), (8.0, 1.2, 1.2, 1.3)], rear=[(2.4, 1.4, 1.2, 1.3), (6.4, 1.8, .2, 2.2)], facades=dict(left=holes((4.0, 1.2, 1.2, 1.3), (8.0, 1.2, 1.2, 1.3))), seen="the front, partly from the slant", over=.6)
    # 64: the front to Wypusty
    white64, slate64, anth = "#e4e2dc", "#4a5058", "#3f4248"
    b = [body([(0, 3.2), (8.7, 3.2), (8.7, 7.15), (0, 4.75)], .1, 8.6, white64), body([(8.7, 2.0), (13.6, 2.0), (13.6, 3.75), (8.7, 5.9)], .7, 11.2, white64), body([(13.6, 1.8), (17.9, 1.8), (17.9, 2.35), (13.6, 3.75)], 3.7, 10.3, white64)]
    b += [pitch(-.6, 4.7, 9.1, 7.35, -.9, 9.0, slate64), pitch(8.6, 6.1, 18.4, 2.35, -.3, 11.7, slate64), pitch(-.6, 4.55, 9.1, 7.2, -.95, -.9, anth, .3), pitch(8.6, 5.95, 18.4, 2.2, -.35, -.3, anth, .3)]
    b += [slab(8.7, 12.0, .62, .7, 0, 5.6, anth)] + windows([(5.0, 2.6, 2.7, 4.6, 3), (8.0, .8, 2.3, 3.7, 1), (8.0, .8, .9, 1.4, 1), (6.6, .8, 5.2, 5.7, 1)], WHITE)
    b += windows([(10.0, 1.1, 4.0, 5.1, 2)], WHITE, .62) + windows([(12.9, 1.4, 1.8, 3.0, 2)], WHITE, .7) + [slab(9.4, 10.5, .54, .62, .7, 2.9, "#7a4a34"), slab(10.6, 11.1, .56, .62, .7, 2.7, "#5a6a70"), slab(8.6, 12.2, -.9, .7, 3.05, 3.2, slate64), slab(9.0, 11.6, -.4, .6, 0, .6, "#a8a49c")] + posts((8.8, 11.8), -.8, 3.1, anth, .12, 0)
    b += pots(12.2, 13.6, .5, 1.55, 3) + gate(15.8, 2.9, 2.0, "#6a4438", d=3.7) + deck(-1.6, 6.6, 1.95, -1.4, 0, "iron", "#2f2d30", "#8a6a5c", .95) + gate(4.4, 2.4, 1.7, "#6a4438")
    b += lane((-2.6, -5.6), (13.0, -6.6), "iron", "#2f2a2c", None, ("#a8a298", .15), 1.35, 2.2) + lane((13.0, -6.6), (22.4, -1.2), "iron", "#2f2a2c", None, ("#a8a298", .15), 1.35, 2.2) + [x for k in range(9) for x in thujas(14 + .85 * k, 14.6 + .85 * k, -4.9 + .5 * k, 2.6, 1)] + spruce(-6.5, 1.0, 5.0, 10.0, "#4a6468")
    street("ulica Wypusty")("440049687", "Biały dom pod dwiema mijającymi się połaciami, ul. Bluszczowa 64",
       "a white house on the corner of Wypusty under two long slopes of graphite tile-sheet that pass one another without meeting: between them a tall dark panel with the brown door under a canopy, a balcony of black iron along the "
       "taller half, a brown garage under the tip of the lower one; the side to Bluszczowa is a blank white wall under the falling roof, behind a hedge of young thujas.", [22.9820547, 53.8325177], 17.9, 11.2, colors(white64, slate64, WHITE, "#8a8a88", chimney=anth), 1.95,
       [flat([.3, 17.4, 3.9, 8.4], slate64, 2.0)], b, party=False, low=[(-.5, 7.2, 8.62, 11.8, .05), (13.62, 18.5, -.5, 3.72, .05), (7.6, 13.62, -.5, .72, .05), (13.62, 18.5, 10.32, 12, .05)], chimneys=[(11.0, 3.6, 7.2)], outer=(), rear=[(3.0, 1.4, .3, 1.4)], over=.05)
    # 45: to the bend of the street
    pure, gravel45, sheet45, rail45 = "#eae6dc", "#9a6a54", "#7a5a48", "#7a4434"
    b = windows([(2.1, 3.0, 3.0, 4.85, 3)], WHITE, 1.3) + [slab(0, 4.6, 0, 1.3, 5.4, 8.3, pure), slab(0, .15, 0, 1.3, 2.8, 5.4, pure), slab(4.45, 4.6, 0, 1.3, 2.8, 5.4, pure), slab(0, 4.6, -.35, 1.3, 2.6, 2.8, "#d9d4c8")] + fins(.1, 4.5, -.3, 2.8, .9, "iron", rail45)
    b += gate(1.95, 2.2, 2.0, "#7a4430") + [slab(1.35 + .4 * k, 1.6 + .4 * k, -.11, -.08, 1.4, 1.8, "#4a3028") for k in range(4)] + [slab(0, 4.63, -.03, 0, 0, 1.1, gravel45), slab(-.0, 4.6, -.03, 0, 1.1, 2.6, pure)]
    b += windows([(6.7, 1.0, 3.7, 5.0, 2), (7.1, .9, 1.5, 2.4, 1), (5.9, .9, 6.0, 7.5, 1), (6.2, .7, 8.4, 9.1, 1)], WHITE, 1.2) + deck(4.6, 9.0, 5.65, .2, 1.2, "iron", rail45, "#e2ddd0")
    b += [slab(9.1, 10.3, 3.0, 6.4, 2.25, 2.4, SLAB), slab(9.1, 9.16, 4.4, 5.4, 2.4, 4.5, "#6d2f24")] + [slab(10.24, 10.28, 3.0 + .22 * k, 3.03 + .22 * k, 2.4, 3.35, rail45) for k in range(16)] + [slab(10.22, 10.3, 3.0, 6.4, 3.33, 3.39, rail45)] + [slab(9.15, 10.3, 3.0 - .3 * (k + 1), 3.0 - .3 * k, -.2, 2.3 * (9 - k) / 10, "#d9d4ca") for k in range(9)] + pitch_rails(10.27, 3.0, .2, 2.4, .2, rail45)
    b += [shrub(7.0, -2.6, 4.0, 5.6, "#5a7434", "#66803a"), shrub(9.4, -2.0, 3.0, 4.8, "#5a7434")] + lane((2.8, -5.6), (9.6, -4.4), "lattice", "#e6e6e2", None, ("#c9c7c0", .2), 1.2, 2.4) + lane((9.6, -4.4), (12.6, 2.4), "lattice", "#e6e6e2", None, ("#c9c7c0", .2), 1.2, 2.4) + thujas(-3.0, .0, -3.6, 4.6, 3, ("#5a7030", "#8a8038"), 1.4)
    wing, low = envelope(9.1, 9.3, 4.6, (6.3, 11.3), 1.68, (4.5, 9.0), 1.2, 1.1, -.1, pure, sheet45, "#6d4636", ground=(1.1, gravel45))
    bl("439564761", "Biały dom z loggią nad garażem na zakręcie, ul. Bluszczowa 45",
       "a house of the estate's commonest design, meant for a pair but standing alone: white on a foot of brown pebble-dash, the plain bay forward of the wing with a deep loggia of brown wavy bars over a brown garage door and a blank "
       "wall above it, the wing under a tall gable with a balcony, a roof of brown ribbed sheet falling over the side entrance; white lattice panels along the bend, a clipped spruce before the wing.",
       [22.9820334, 53.8329066], 9.1, 9.3, colors(pure, sheet45, WHITE, gravel45, chimney="#7a4c40"), 8.2, [par(0, 4.9, 0, 9.3, 8.2, 10.4, sheet45, pure, (.15, 0))], wing + b, mirror=True, party=False, low=[(4.6, 11, -.8, 1.2, .05), (4.6, 11, 1.2, 10, low), (-.5, 4.6, -.5, 1.3, 2.6)],
       ground=(1.1, gravel45), chimneys=[(3.0, 4.2, 11.5)], outer=[(6.6, .9, 2.6, 1.3)], rear=[(2.0, 1.4, 3.4, 1.4), (6.0, 1.2, 3.4, 1.4)], facades=dict(right=holes((5.6, 1.2, 5.9, 1.3), (2.6, 1.0, 5.9, 1.3))), seen="the front and both sides", over=.25)
    # Liliowa 29 and 31
    dove, pewter, copper, brown31 = "#d2d5d5", "#4c5c62", "#9a4a28", "#5a3a34"
    b = windows([(2.3, 2.0, 6.95, 8.2, 2), (2.3, 2.0, 3.95, 5.3, 2), (2.3, 2.5, .9, 2.6, 3)], "#7a4a34") + windows([(6.95, 1.4, 6.8, 8.1, 2), (6.95, 1.4, 4.0, 5.35, 2), (6.95, .9, 9.3, 10.3, 1), (6.9, 1.2, 1.2, 2.3, 2)], "#7a4a34", 1.5)
    b += [slab(5.0, 8.4, .35, 1.5, 5.75, 5.95, "#b9bdbd"), slab(5.0, 8.3, .35, 1.5, 2.75, 2.95, "#b9bdbd"), slab(.6, 5.0, -.1, 0, 2.85, 2.95, "#eceae4"), slab(4.98, 5.02, -.0, 1.5, 0, 8.6, dove)] + [slab(8.0, 9.4, 1.5 + .3 * k, 1.8 + .3 * k, -.2, .23 * (k + 1), "#9aa0a2") for k in range(11)] + [slab(8.0, 9.7, 4.6, 9.9, 7.55, 7.7, pewter), slab(9.39, 9.43, 1.6, 4.9, 2.4, 3.0, "#6d7478")]
    b += thujas(-.2, 9.6, -2.2, 2.8, 9) + lane((-1.0, -4.6), (7.2, -3.2), "pales", "#7a5a48", "#a09488", ("#a09488", .6), 1.45, 2.8, "#8a8078", GRANITES, .75) + lane((7.2, -3.2), (10.6, -2.6), "pales", "#6d4a3c", None, None, 1.5)
    b += [slab(1.0, 1.7, 5.0, 5.8, 10.6, 12.2, pewter)]
    pair_house(li, "439564952", "Szarobłękitny dom z miedzianą podsufitką, ul. Liliowa 29",
               "the left half of a pair with the tall lopsided gable, insulated and painted a cool pale grey: windows framed in copper brown, bare balcony slabs still without rails, bright varnished boards under the "
               "deep eave, a roof of blue-grey standing-seam sheet; a wall and piers of split field stone with brown pales between them and a row of young thujas.", [22.9822073, 53.8336859], 9.4, 9.9, 5.0, (6.75, 11.95), 1.85, (4.95, 8.6), 1.5, 1.1, dove, pewter, copper, 8.5, 11.2, b, mirror=True,
               out=.35, cols=colors(dove, pewter, "#7a4a34", "#9aa0a4", chimney="#4c5c62"), outer=(), seen="the front and the left side")
    peach31, butter, band31, tile31 = "#ecccae", "#f0dfae", "#8a4c38", "#4d4244"
    b = [slab(0, 4.43, -.03, 0, 0, 5.95, butter), slab(4.43, 7.1, 2.07, 2.1, 0, 5.8, butter), slab(4.4, 4.43, 0, 2.1, 0, 5.8, butter), slab(-.02, 4.46, -.06, 0, 5.95, 6.1, band31)] + windows([(2.2, 1.65, 6.9, 8.1, 2), (2.2, 1.75, 4.2, 5.4, 3)], brown31, -.03) + windows([(5.4, 1.2, 6.2, 8.0, 2), (5.4, 1.3, 3.4, 5.1, 2), (5.7, 1.5, 1.2, 2.2, 2), (6.1, .5, 9.3, 9.9, 1)], brown31, 2.07)
    b += [slab(.2, 4.5, -.35, 0, 3.05, 3.2, "#7a4a38"), slab(-.02, 4.46, -.05, -.03, 0, .8, "#cfc4b4")] + gate(2.4, 2.4, 2.2, "#5f3a34", d=-.03) + deck(4.4, 7.4, 3.1, .5, 2.1, "iron", "#5a4640", "#e8d8b0") + [slab(4.4, 8.5, .4, 2.1, 5.8, 5.98, "#e8d8b0"), slab(7.1, 8.5, 2.1, 9.8, 5.8, 5.98, "#e8d8b0")] + fins(4.45, 8.45, .47, 5.98, .95, "iron", "#5a4640")
    b += [slab(8.42, 8.45, .5 + .2 * k, .53 + .2 * k, 5.98, 6.93, "#5a4640") for k in range(47)] + [slab(8.41, 8.46, .45, 9.8, 6.88, 6.95, "#5a4640"), slab(7.1, 8.45, 2.1, 9.8, 2.85, 3.0, "#e8d8b0")]
    A = ((8.45, 2.1), (8.45, 9.8))                                             # the gallery on arches
    b += [on(A, s0, s1, 0, 5.8, "#efe6cc", out=0, near=-.28) for s0, s1 in ((0, .35), (2.25, 2.7), (4.75, 5.15), (7.35, 7.7))] + [on(A, a, z, 5.2, 5.8, "#efe6cc", out=0, near=-.28) for a, z in ((.35, 2.25), (2.7, 4.75), (5.15, 7.35))]
    b += [on(A, a + (z - a) * k / 8, a + (z - a) * (k + 1) / 8, 5.2 - .9 * (1 - (1 - ((k - 3.5) / 4) ** 2) ** .5), 5.2, "#efe6cc", out=0, near=-.28) for a, z in ((.35, 2.25), (2.7, 4.75), (5.15, 7.35)) for k in range(8)] + [on(A, 0, 7.7, 3.0, 3.8, "#efe6cc", out=-.05, near=-.2)] + [slab(8.3, 8.42, .55, .67, 5.98, 7.3, brown31), slab(8.3, 8.42, 9.6, 9.72, 5.98, 7.3, brown31)]
    b += [slab(7.2, 8.4, 2.1 - .3 * (k + 1), 2.1 - .3 * k, -.2, 2.95 * (9 - k) / 10, "#c5a890") for k in range(9)]
    b += [sheet(.6, 1.4, 2.0, 3.0, 9.35, 9.9, "#5a6a78", over=0, thick=.16)] + [pitch(6.6, 11.38 + .16, 8.3, 9.2 + .16, 1.2, 9.4, "#26303f", .06)]
    b += lane((-3.4, -3.4), (3.7, -5.0), "pales", "#5f4438", None, ("#d0c8ba", .15), 1.5, 2.4) + lane((3.7, -5.0), (12.6, -7.6), "pales", "#5f4438", None, ("#d0c8ba", .4), 1.35, 2.4) + foliage([[3.2, 6.6, .2, 1.4]], d=-5.8, size=.5, colors=("#5a8034", "#6a8f3c", "#d9a0a8"))
    pair_house(li, "439564906", "Kremowobrzoskwiniowy dom z galerią na łukach, ul. Liliowa 31",
               "the right half of the pair with no. 29: peach above and cream below a thin brown band, brown windows, a wide garage door under a little tiled roof, balconies of iron bars, the upper one turning the corner over a gallery on round arches "
               "that runs along the whole side; dark solar panels on the outer slope of the gable, a gate of brown pales overgrown with mallow.", [22.9821529, 53.8336154], 7.1, 10.1, 4.4, (6.3, 11.9), 1.35, (4.3, 9.0), 2.1, 1.7, peach31, tile31, "#8a5a44", 8.5, 11.2, b,
               out=.2, cols=colors(peach31, tile31, brown31, "#c5b8a4", chimney="#4a4448"), chimneys=[(3.4, 3.6, 12.2)], outer=[(3.6, 1.0, 6.1, 1.9, brown31), (6.4, 1.2, 6.6, 1.2, brown31), (4.0, 1.0, 3.1, 2.0, brown31)], seen="the front and the right side")


def wrzosowa_east(street):
    """Wrzosowa from its eastern end: houses standing each on its own plot, no two alike."""
    au, se, ma = street("ulica Wrzosowa"), street("ulica Wrzosowa", "2024-09"), street("ulica Wrzosowa", "2013-05")
    # 7: the garden of corkscrews
    mint, slate7, bark7 = "#a9bfa2", "#7f8890", "#4d3a34"
    b = windows([(7.35, 1.6, 6.3, 7.6, 2), (10.7, 1.6, 6.3, 7.6, 2), (7.35, 1.7, 3.6, 4.9, 2), (10.7, 1.6, 3.6, 4.9, 2), (7.3, 1.5, 1.0, 2.1, 3), (10.6, 1.4, 1.0, 2.1, 2), (7.35, 1.6, 8.75, 9.15, 2), (10.7, 1.5, 8.75, 9.15, 2)], WHITE)
    b += [slab(4.0, 13.95, -.55, 0, 8.25, 8.42, "#7a8272"), slab(4.3, 13.7, -.03, 0, 9.35, 9.5, "#d9dcd0")] + deck(-.1, 4.3, 5.55, 2.7, 3.8, "pales", "#d8d6cc", bark7, 1.0) + deck(-.1, 4.3, 2.8, 2.7, 3.8, "boards", "#5a3a34", bark7, 1.0)
    b += [dict(shape="loft", axis="t", rect_m=[t0, t1, 2.4, 3.9], from_m=min(y0, y1), to_m=max(y0, y1) + .08, ends_m=[[2.4, 3.9, y0, y0 + .08], [2.4, 3.9, y1, y1 + .08]], color="#d5dade", top="#c5ccd2") for t0, t1, y0, y1 in ((-.6, .3, 7.4, 8.6), (.3, 1.6, 8.6, 9.3), (1.6, 3.2, 9.3, 9.5), (3.2, 4.3, 9.5, 9.2))]
    b += spiral(8.9, -2.6, 1.6, 4.2) + spiral(10.7, -2.8, 1.5, 4.1) + spiral(14.6, -3.4, 2.1, 4.6) + [dict(rect_m=[11.4, 13.4, -3.4, -1.4], from_m=0, to_m=3.9, shape="cone", color="#4f6a34"), shrub(7.6, -1.4, 2.4, 1.3, "#44602f"), shrub(5.4, -2.0, 3.0, 2.2, "#3f5a2c")]
    b += lane((-.8, -4.4), (15.4, -5.4), "rays", "#6d2f2c", "#cfcdc6", ("#a59f94", .25), 1.35, 3.6, "#6d3a34", wide=.6)
    b += [dict(on(((-.8, -4.4), (15.4, -5.4)), 16.23 * k / 4 - .4, 16.23 * k / 4 + .4, 1.55, 1.9, "#6d3a34", out=.4, near=-.4)) for k in range(5)]
    se("440237630", "Miętowy dom ze spiralnymi tujami, ul. Wrzosowa 7",
       "a tall mint-green cube over a slate-blue foot, white windows in pairs, a ledge under the attic windows, side balconies under a curved clear canopy; what everybody remembers is its garden of thujas clipped into tall "
       "corkscrews and a cone behind a wine-red iron fence of rays and discs with pointed caps on the piers.", [22.9672184, 53.8506442], 13.7, 12.6, colors(mint, bark7, WHITE, slate7, chimney="#8a5a4a"), 9.55, [hipped((4.3, 13.7, 0, 8.4), 9.55, 11.9, bark7, mint), flat([.2, 4.6, 4.0, 12.4], bark7, 9.9)], b, party=False,
       ground=(2.5, slate7), chimneys=[(8.0, 5.0, 12.4)], outer=[(4.0, 1.0, 6.4, 1.2), (4.0, 1.0, 3.7, 1.2)], rear=[(3.0, 1.4, 3.7, 1.3), (3.0, 1.4, 6.4, 1.3), (8.5, 1.6, 3.7, 1.3), (8.5, 1.6, 6.4, 1.3)], facades=dict(left=holes((4.0, 1.0, 3.7, 1.2), (4.0, 1.0, 6.4, 1.2))), seen="the front and a slant of the left side", over=.4, low=[(-.8, 4.28, -.5, 3.82, .05)])
    # 9
    snow9, blue9, coal = "#e2e1de", "#5f6f82", "#2c2f34"
    b = windows([(2.5, 1.8, 6.4, 7.8, 2), (7.1, 1.7, 6.4, 7.6, 2), (2.5, 1.8, 3.4, 4.8, 2), (7.1, 1.7, 3.4, 4.75, 2)], coal) + [slab(9.6, 11.0, 8.0, 13.2, .0, .05, blue9)]
    b += [shrub(2.0, -1.6, 3.6, 2.6, "#4d6a34"), shrub(9.2, -1.2, .8, .9), shrub(12.2, 1.0, 2.0, 4.6, "#4a7038")] + lane((-2.4, -2.4), (13.6, -5.6), "iron", "#2a2b2e", "#c5beae", ("#b5ada0", .35), 1.45, 3.1, "#d0cabc", wide=.5)
    se("440237311", "Biały dom na granatowoszarym cokole, ul. Wrzosowa 9",
       "a plain white cube, smoothly insulated, over a tall blue-slate foot, with only four graphite windows in the front and a shallow dark hipped roof; black iron with leaf ornaments between cream stone piers.",
       [22.9669749, 53.8507589], 11.0, 13.2, colors(snow9, coal, coal, blue9, chimney="#8a8a88"), 9.55, [hipped((0, 9.6, 0, 8.5), 9.55, 11.5, coal, snow9)], b, party=False, ground=(2.35, blue9), low=[(4.8, 11.5, 8.02, 13.7, 8.4), (-.5, 4.8, 8.52, 13.7, .05)], chimneys=[(5.0, 4.2, 12.2)],
       outer=[(3.4, .9, 3.6, 1.0, coal), (5.6, .9, 6.6, 1.0, coal)], rear=[(3.0, 1.4, 6.4, 1.3)], facades=dict(left=holes((10.4, .9, 3.6, 1.2, coal), (10.4, .9, 6.6, 1.2, coal))), seen="the front and a slant of the right side", over=.45)
    # 2
    dust, stone2, larch, spruceg, redw = "#c5beb6", "#8f877e", "#a5562c", "#5a7072", "#8a3a2c"
    b, low = tent(11.95, 10.0, (7.2, 9.1), (5.15, 5.2), dust, spruceg, larch, at=2.45, over=(1.7, 1.2), out=.9)
    b += windows([(7.15, 1.4, 5.35, 6.65, 2), (5.1, 1.35, 2.25, 3.6, 2), (9.4, 1.4, 2.25, 3.6, 2), (5.15, 1.4, .4, .95, 2)], larch) + [slab(2.42, 11.98, -.03, 0, 0, 1.2, stone2)] + [slab(t - .1, t + .1, -.85, 0, y, y + .22, larch) for t, y in ((3.0, 5.0), (4.6, 6.4), (9.8, 6.4), (11.4, 4.9))]
    b += [pitch(-2.0, 3.55, 2.6, 4.95, .6, 7.2, spruceg), pitch(-1.95, 3.49, 2.55, 4.89, .64, 7.16, larch, .045), pitch(11.8, 4.95, 16.0, 4.05, 1.2, 7.4, spruceg), pitch(11.85, 4.89, 15.95, 3.99, 1.24, 7.36, larch, .045)] + posts((-1.2,), .9, 3.7, redw, .2) + posts((-1.2,), 6.6, 3.7, redw, .2) + posts((.6,), 1.0, 4.2, redw, .2) + posts((15.2,), 1.5, 4.1, redw, .2) + posts((15.2,), 6.8, 4.1, redw, .2)
    b += [slab(11.95, 14.4, 2.0, 5.8, 0, 1.2, "#6d6d70")] + [slab(14.4 + .3 * k, 14.7 + .3 * k, 2.0, 3.6, -.2, 1.2 * (5 - k) / 6, "#6d6d70") for k in range(5)] + rail(12.1, 14.4, 2.1, 1.2, .95, "#6a7074", .5) + [slab(-.2, 2.45, 2.0, 5.0, 0, 1.2, "#6d6d70"), slab(-.2, 2.4, 1.98, 2.03, 1.2, 2.1, redw)]
    b += [x for k in range(9) for x in ([dict(rect_m=[2.2 + 1.25 * k, 2.7 + 1.25 * k, -1.0, -.5], from_m=0, to_m=1.2, shape="cone", color="#4f7038")] if k % 2 else [shrub(2.4 + 1.25 * k, -.75, .55, .6, "#7a2f38")])] + lane((-1.2, -1.2), (14.0, -2.1), "mesh", "#5a5f62", None, ("#a9a49c", .25), 1.5, 2.6) + lane((14.4, -2.1), (18.0, -2.4), "slats", "#7a8084", None, None, 1.6)
    se("440236356", "Szary dom z daszkami na czerwonych słupach, ul. Wrzosowa 2",
       "an older house with its gable to the street, renewed: warm grey render on a darker foot, windows of golden-brown wood, wide boarded eaves on visible brackets, and on both sides broad lean-to canopies of grey-green sheet "
       "carried by red braced timbers, over the entrance and over the steps; a new row of small shrubs behind the mesh.", [22.9670311, 53.8508923], 13.8, 10.0, colors(dust, spruceg, larch, stone2, chimney="#8a5a4a"), low, [flat([2.8, 11.6, .3, 9.7], spruceg, low + .1)], b, party=False,
       low=[(-.5, 2.45, -.5, 10.5, .05), (11.95, 14.3, -.5, 10.5, .05)], chimneys=[(6.4, 6.0, 9.9)], outer=(), rear=[(4.6, 1.3, 2.2, 1.4), (9.0, 1.3, 2.2, 1.4), (7.2, 1.3, 5.3, 1.3)], seen="the front and both canopies", over=.1)
    # 11
    straw, choc, plum = "#d9cc9c", "#5d4038", "#5f2f2c"
    b = [body([(0, 2.6), (4.5, 2.6), (4.5, 5.75), (2.3, 7.55), (0, 5.75)], 1.0, 4.0, straw), pitch(-1.2, 4.75, 2.3, 7.65, -1.0, 6.0, choc), pitch(2.3, 7.65, 5.6, 4.9, -1.0, 6.0, choc), pitch(-1.15, 4.69, 2.3, 7.59, -.97, 1.0, "#7a5a44", .045), pitch(2.3, 7.59, 5.55, 4.84, -.97, 1.0, "#7a5a44", .045), pitch(-1.2, 4.63, 2.3, 7.53, -1.05, -1.0, "#6a4438", .27), pitch(2.3, 7.53, 5.6, 4.78, -1.05, -1.0, "#6a4438", .27)]
    b += [slab(1.0, 3.7, .97, 1.0, 3.35, 5.7, plum)] + windows([(2.35, 1.5, 3.55, 5.3, 2)], WHITE, .97) + deck(-.1, 4.7, 3.3, -.5, 1.0, "iron", "#8a8a84", "#6d5648", .95) + [slab(-.1, 4.7, -.52, -.5, 3.1, 3.34, "#7a5a48")] + windows([(1.2, 1.35, 1.7, 2.7, 2)], WHITE) + [slab(2.9, 4.1, -.04, 0, .3, 2.85, plum)]
    b += [slab(6.9, 7.5, 2.6, 3.2, 6.45, 6.75, "#3f3a38")] + [slab(3.0, 4.4, -.35 * (k + 1), -.35 * k, -.2, .35 * (3 - k) / 3, "#8a7a70") for k in range(3)] + [slab(0, 4.53, -.03, 0, 0, .8, "#9a8f84")]
    b += [dict(rect_m=[5.0, 6.6, -1.6, 0], from_m=0, to_m=3.4, shape="cone", color="#7f98a0"), dict(rect_m=[6.4, 7.3, .3, 1.2], from_m=0, to_m=4.8, shape="cone", color="#4a6a34")] + [shrub(2.6 + 1.7 * k, -4.6 - .1 * k, 2.4, 2.0 + .3 * (k % 2), ("#5a7a34", "#6d8790")[(k // 2) % 2], "#6d8a3c") for k in range(6)] + [shrub(-2.2, -1.0, 2.0, 1.8, "#4f6a34")]
    b += lane((-3.0, -5.6), (13.4, -8.2), "iron", "#8a3a30", "#c9a45a", ("#c9a45a", .35), 1.35, 3.4, "#b0aaa0", wide=.5)
    se("440236925", "Słomkowy dom ze szczytem nad balkonem, ul. Wrzosowa 11",
       "a straw-coloured house under brown tiles: the front half under its own steep gable with a balcony of twisted iron before a panel of wine-red boards, the wine-red entrance under it, the main roof with its ridge along the street "
       "behind; shrubs grown over the red iron between piers of yellow brick.", [22.9667440, 53.8508200], 9.6, 11.1, colors(straw, choc, WHITE, "#9a8f84", chimney="#a08a5a"), 5.0, [par(0, 9.6, 1.8, 11.05, 5.0, 9.8, choc, straw, (.3, .35))], b, party=False,
       low=[(-.5, 4.52, -.5, 1.0, 3.1), (4.52, 10, -.5, 1.8, .05)], chimneys=[(8.0, 7.2, 10.7)], outer=[(4.0, 1.0, 2.2, 1.2), (7.4, 1.0, 2.2, 1.2), (6.0, 1.2, 5.6, 1.4), (4.2, .8, 5.6, .9)], rear=[(2.6, 1.4, 2.0, 1.3), (6.6, 1.4, 2.0, 1.3)], facades=dict(left=holes((4.6, 1.0, 2.2, 1.2), (6.2, 1.2, 5.6, 1.4))),
       seen="the front and the right side", over=.55)
    # 13
    olive, umber, rubb = "#b7b68c", "#4a3630", "#8a7468"
    b = windows([(2.6, 2.3, 5.4, 7.3, 3), (7.3, 1.7, 5.4, 7.3, 2), (2.6, 2.3, 2.6, 4.5, 3), (7.3, 1.7, 2.6, 4.5, 2)], WHITE) + deck(-.3, 9.6, 5.2, -1.3, 0, "boards", umber, "#a59f84", 1.0) + deck(-.3, 9.6, 2.4, -1.3, 0, "boards", umber, "#a59f84", 1.0) + rubble(((0, 0), (9.4, 0)), 0, 9.4, 0, 2.2, "#7a6a60", GRANITES + ("#7a5a4c",), size=.42) + rubble(side(9.4, 7.8), 0, 7.8, 0, 2.2, "#7a6a60", GRANITES + ("#7a5a4c",), size=.42)
    b += [slab(5.6 + .27 * k, 5.85 + .27 * k, -1.0, -.4, .1 + .24 * j, .32 + .24 * j, ("#a5744c", "#8a5a3c", "#b58a5c")[(k + j) % 3], shape="box") for k in range(11) for j in range(5)] + spruce(-.8, -2.4, 3.4, 5.6, "#3f5a34") + thujas(10.0, 11.6, -3.0, 7.0, 1, wide=1.7) + [shrub(2.8, -2.4, 3.0, 2.2, "#4f6f38")]
    b += [slab(9.4, 10.2, 3.0, 3.6, 0, .9, "#b0a08c"), *pots(9.8, 9.9, 3.2, .9, 1), shrub(10.0, 5.0, .8, .8, "#b03a40", "#6f8a50"), shrub(10.0, 6.4, .8, .8, "#b03a40", "#6f8a50")] + lane((-2.6, -4.3), (13.6, -5.6), "iron", "#232426", None, ("#8a8478", .2), 1.75, 2.6)
    se("440236966", "Oliwkowy dom z balkonami na całą szerokość i kamiennym parterem, ul. Wrzosowa 13",
       "an olive-green cube with two balconies of dark level boards running across the whole front, a ground floor faced with split field stone in brown and pink, firewood stacked under the balcony, a shallow brown hipped roof on wide eaves, "
       "tall black wrought iron along the pavement.", [22.9665516, 53.8509163], 9.4, 11.9, colors(olive, umber, WHITE, rubb, chimney="#6d5a50"), 8.9, [hipped((0, 9.4, 0, 7.8), 8.9, 10.9, umber, olive)], b, party=False, low=[(-.5, 7.1, 7.82, 12.4, 8.0), (7.1, 10, 7.82, 12.4, .05)], chimneys=[(5.6, 4.2, 11.6)],
       outer=[(2.4, .8, 7.4, .5), (4.6, .7, 5.8, 1.5), (5.6, .8, 3.9, 1.4), (4.8, .8, 2.7, 1.5)], rear=[(3.0, 1.4, 5.4, 1.4), (3.0, 1.4, 2.7, 1.4)], facades=dict(left=holes((9.0, 1.0, 5.6, 1.3), (7.0, 1.0, 5.6, 1.3))), seen="the front and the right side", over=.75)
    # 15
    lilac, foot15, oxide = "#a3a2a8", "#7f7d80", "#6d3a34"
    b = windows([(2.75, 2.1, 5.6, 6.95, 3), (2.75, 2.0, 2.6, 4.0, 3)], WHITE, 1.4) + windows([(6.8, 2.0, 5.6, 6.95, 3), (6.8, 2.0, 2.6, 4.0, 3)], WHITE) + flight(.6, 3.6, .1, 1.7, -.2, .9, "#8a8480", 8, oxide) + [slab(3.6, 4.7, -.2, 1.4, 0, 1.7, "#8a8480"), slab(3.75, 4.6, 1.33, 1.4, 1.75, 3.9, "#5a4038")] + rail(3.6, 4.7, -.15, 1.7, .95, oxide, .15)
    b += spruce(6.6, -1.9, 5.4, 9.2, "#7a929a") + [dict(slab(3.3, 3.9, -2.2, -1.6, 0, 1.15, "#4d7a48")), dict(slab(4.0, 4.6, -2.3, -1.7, 0, 1.15, "#4d7a48"))] + lane((-6.4, -2.4), (-.3, -2.8), "iron", "#232426", None, None, 1.75, 2.9) + lane((-.3, -2.8), (10.2, -3.6), "iron", "#232426", None, None, 1.6, 2.6)
    se("440237515", "Fioletowoszary dom za srebrnym świerkiem, ul. Wrzosowa 15",
       "a house of three storeys in rough violet-grey render on a smooth darker foot, white windows of three lights, outside stairs with a brown iron rail along the front, a tall silver spruce hiding the right half; black iron with a double gate.",
       [22.9663497, 53.8510159], 8.9, 12.8, colors(lilac, "#6a6468", WHITE, foot15, chimney="#5f5a5c"), 8.4, [hipped((0, 8.9, 1.4, 9.3), 8.4, 10.1, "#6a6468", lilac), flat([4.7, 8.9, .1, 3.0], "#6a6468", 8.45)], b, party=False, ground=(1.6, foot15), low=[(-.5, 4.68, -.5, 1.4, .05), (-.5, 2.7, 9.32, 13.3, .05), (2.7, 9.4, 9.32, 13.3, 7.8)],
       chimneys=[(5.4, 5.2, 10.9)], outer=[(4.0, 1.0, 5.7, 1.2)], rear=[(5.6, 1.4, 5.4, 1.3), (5.6, 1.4, 2.6, 1.3)], facades=dict(left=holes((8.6, .7, 6.8, .8), (6.6, .8, 2.8, .8))), seen="the left half of the front and the left side", over=.4)
    # 6
    ash6, tarn6, brown6 = "#b9b2a4", "#4d3a34", "#6a4438"
    b = windows([(2.45, 1.7, 1.95, 3.35, 2), (2.0, .55, .45, .75, 1)], WHITE) + windows([(2.4, 1.5, 4.3, 5.8, 2), (6.4, 1.2, 4.6, 5.8, 2), (6.4, 1.2, 2.1, 3.4, 2)], WHITE, 1.3) + [slab(-.2, 4.6, -.15, 1.3, 3.95, 4.08, "#5a4a42"), slab(4.5, 6.0, -.05, 1.3, 3.85, 3.98, "#5a4a42"), slab(4.7, 5.35, 1.22, 1.3, 2.0, 3.8, "#6d7478")]
    b += [slab(-.1, 4.55, -.08, -.03, 4.2 + .3 * k, 4.4 + .3 * k, brown6) for k in range(3)] + [slab(t - .03, t + .03, -.02, .04, 4.08, 5.15, brown6) for t in (0, 1.5, 3.0, 4.45)] + [slab(-.05, 8.95, 1.24, 1.3, 7.1, 7.3, "#e2ded2")] + [slab(4.5, 5.9, -.1, 1.3, 1.05, 1.2, "#a59f92"), slab(5.5, 5.7, 0, .2, 0, 1.1, "#a59f92")] + flight(8.4, 5.9, .1, 1.2, .1, 1.0, "#a59f92", 5, brown6)
    b += pots(4.7, 5.9, -.1, 1.25, 2, "#c85a78") + pots(1.7, 3.2, -.12, 1.85, 4, "#b8403c") + [shrub(8.6, .3, .9, .9, "#c84a6a", "#6a8a4a")] + [shrub(-2.6 + 1.1 * k, -1.2, 1.2, .8 + .3 * (k % 3), "#8a9a44", "#b0a43c") for k in range(8)] + lane((-5.0, -1.8), (8.8, -2.8), "mesh", "#3a3432", None, ("#a59f94", .15), 1.45, 2.4)
    se("440236975", "Szary dom z tarasem nad wykuszem, ul. Wrzosowa 6",
       "a small cube of bare grey render, streaked by rain, under a flat dark eave with a white line below it: in front a lower part with a big white window full of geraniums and a terrace behind brown boards on top, beside it a few steps up to the "
       "door; a kitchen garden behind mesh.", [22.9665742, 53.8510905], 8.9, 9.3, colors(ash6, tarn6, WHITE, "#a59f92", chimney="#8a5a4a"), 7.6, [hipped((0, 8.9, 1.3, 9.3), 7.6, 9.2, tarn6, ash6)], b, party=False, low=[(-.5, 4.5, -.5, 1.3, 3.95), (4.5, 9.4, -.5, 1.3, .05)], chimneys=[(5.0, 5.2, 9.9)],
       outer=[(4.0, 1.0, 2.1, 1.2), (4.0, 1.0, 4.6, 1.2)], rear=[(2.4, 1.3, 2.1, 1.3), (6.4, 1.3, 2.1, 1.3), (2.4, 1.3, 4.6, 1.2)], facades=dict(left=holes((4.0, 1.0, 2.1, 1.2), (4.0, 1.0, 4.6, 1.2))), over=.4)
    # 8
    peach, mocha, granite8 = "#e6d5bf", "#7a5a4c", "#b5a596"
    b, low = tent(10.2, 9.9, (6.1, 8.05), (4.05, 4.05), peach, mocha, "#8a6a58", at=2.0, over=(.2, .2), out=.15)
    b += windows([(4.3, 1.2, 2.45, 3.7, 2), (7.9, 1.2, 2.45, 3.7, 2), (6.05, 1.3, 5.1, 6.3, 2), (4.2, .4, 5.0, 5.45, 1), (8.05, .35, 5.0, 5.45, 1)], WHITE) + [slab(2.0, 10.2, -.02, 0, 4.2, 4.32, "#f2ece0"), slab(5.0, 5.9, -.06, 0, .1, 1.2, "#7a4438"), slab(3.6, 4.2, -.05, 0, .75, 1.15, "#4d4a48")]
    b += rubble(((2.0, 0), (10.2, 0)), 0, 8.2, 0, 1.4, "#a59484", ("#c5b0a0", "#b59a88", "#cfc0b0", "#a8988c"), size=.34) + [slab(0, 2.0, 2.75, 2.8, 1.4, 3.9, peach), slab(.55, 1.6, 2.7, 2.75, 1.4, 3.4, "#6d3428"), sheet(-.1, 2.1, 2.6, 5.2, 3.9, 4.1, mocha, over=.1)] + steps(.4, 1.8, 1.35, 6, 2.7, "#c5b4a4") + rail(.3, .35, 1.0, 1.0, .9, "#4d4a48", .1) + pots(.0, .5, 2.6, 3.2, 1, "#c8503c")
    b += [shrub(3.2 + 1.0 * k, -1.6 - .3 * (k % 2), 1.3, .8 + .35 * (k % 3), ("#6f9040", "#7a9444")[k % 2], ("#c85a88", "#d8a83c", "#e2dcd8")[k % 3]) for k in range(8)] + [shrub(-5.0, 1.0, 5.0, 4.4, "#5a7f38", "#6d9048"), shrub(13.0, 1.2, 3.4, 3.4, "#5a7f38")] + [slab(10.2, 12.7, 1.85, 1.9, .6, 3.8, "#dccbb4")]
    b += lane((-7.0, -2.6), (2.0, -3.0), "iron", "#2f2d2e", None, None, 1.35, 3.0) + lane((3.0, -3.1), (11.5, -3.4), "mesh", "#3f3a38", None, ("#b0a89c", .15), 1.2, 2.0)
    se("440236377", "Kremowy domek ze stromym szczytem wśród kwiatów, ul. Wrzosowa 8",
       "a cottage with a steep plain gable to the street: cream-peach render with one white line across it, a foot of pale split stone, white windows and two tiny dark ones by the slopes, a brown panelled door at the side up a flight of steps; "
       "the front garden overflows with asters, roses and yellow daisies.", [22.9663327, 53.8511830], 12.7, 9.9, colors(peach, mocha, WHITE, granite8, chimney="#5a4a48"), low, [flat([2.3, 9.9, .3, 9.6], mocha, low + .1)], b, party=False, low=[(-.5, 2.0, -.5, 2.8, .05), (-.5, 2.0, 2.8, 10.4, 3.7), (10.2, 13.2, -.5, 1.9, .05), (10.2, 13.2, 1.9, 6.8, 3.7), (10.2, 13.2, 6.8, 10.4, .05)],
       chimneys=[(4.8, 5.0, 8.3)], outer=(), rear=[(4.2, 1.2, 2.3, 1.3), (8.0, 1.2, 2.3, 1.3), (6.1, 1.2, 5.0, 1.2)], over=.05)
    # 10: the burgundy timber house
    burg, bark10, tin10 = "#6f332c", "#54281f", "#6a4a40"
    b = [slab(2.6, 6.3, -.02, 0, .3, 2.95, burg, pattern="timber")] + windows([(4.45, 1.6, 1.15, 2.6, 2)], WHITE) + windows([(7.1, .8, 1.25, 2.6, 1), (9.0, .85, 1.35, 2.6, 1)], WHITE, 2.4) + [sheet(2.3, 6.6, -.3, 2.6, 2.95, 3.75, tin10, over=.05), slab(6.3, 6.42, .0, 2.4, .3, 2.95, bark10)]
    b += [slab(6.6, 7.6, 2.33, 2.4, .3, 1.1, "#7a3a30"), *dish(8.05, 2.1, 2.15, .3)] + [shrub(8.4, .9, 2.3, 2.5, "#3f5a30", "#4d6a38"), shrub(1.4, -.2, 1.6, 1.6, "#8a9444", "#b0a848"), shrub(5.6, -1.2, 1.2, 1.2, "#5f8a44", "#b8403c"), shrub(7.0, -1.0, 1.0, 1.1, "#5f8a44", "#b8403c"), shrub(10.6, .2, 1.4, 1.3, "#5f8a44", "#b8403c")] + [shrub(1.6 + 1.3 * k, -1.4, 1.6, .9, "#6a8a3c", "#7f9a48") for k in range(3)]
    b += lane((-5.0, -1.6), (9.6, -2.6), "mesh", "#7a4438", None, None, 1.3, 3.4) + lane((10.6, -2.6), (12.2, -2.6), "mesh", "#a5563c", None, None, 1.3, 1.6)
    se("440236202", "Bordowy drewniany domek z oszalowanym gankiem, ul. Wrzosowa",
       "a small timber house of level boards stained dark burgundy, under brown ribbed sheet falling in one steep slope to the street: a closed boarded porch with a broad white window in front of its left half, the door in the corner, a clipped round "
       "thuja before the windows. In the pictures of 2013 the boards were still orange. The number could not be read.", [22.9657799, 53.8512762], 10.7, 12.3, colors(burg, tin10, WHITE, "#8a7a6e", chimney="#5f6a62"), 3.5, [par(2.6, 10.7, 2.4, 9.1, 3.5, 6.95, tin10, burg, (.3, .5))], b, party=False, walls="timber", plinth=.3,
       low=[(2.6, 6.3, -.5, 2.4, 2.9), (-.5, 2.6, -.5, 8.62, .05), (6.3, 11.2, -.5, 2.4, .05), (-.5, 5.5, 9.12, 12.8, 4.2), (5.5, 11.2, 9.12, 12.8, .05), (-.5, 2.62, 8.62, 9.12, 4.2)], chimneys=[(4.4, 5.6, 7.9)], outer=[(4.4, 1.0, 1.4, 1.3)], rear=[(8.0, 1.2, 1.4, 1.3)], facades=dict(left=holes((6.0, 1.0, 1.4, 1.3))), over=.4)
    # 17
    sand17, clay17, mus = "#d6c092", "#9a6a56", "#5a4a40"
    b = [slab(5.0, 8.93, -.03, 0, y0, y1, clay17) for y0, y1 in ((5.3, 7.0), (2.4, 3.9))] + windows([(6.1, 1.6, 5.35, 6.75, 2), (6.0, 1.6, 2.4, 3.8, 2), (2.0, 1.5, 2.4, 3.8, 2)], WHITE, -.03) + [slab(.4, 4.2, .0, 1.2, 5.0, 5.15, sand17)] + fins(.45, 4.15, .06, 5.15, .95, "iron", "#4a4038") + windows([(2.2, 1.5, 5.2, 7.2, 2)], WHITE, 1.2)
    R = side(8.9, 7.9)
    b += [on(R, 0, 7.9, y0, y1, clay17, out=.03) for y0, y1 in ((5.3, 7.0), (2.4, 3.9))] + window_on(R, 4.8, .9, 5.4, 6.7, WHITE, out=.06, across=1) + window_on(R, 1.8, 1.3, 7.3, 7.9, "#5a4a40") + window_on(R, 6.4, .8, 7.3, 7.8, "#5a4a40", across=1) + window_on(R, 4.8, 1.0, 2.7, 3.7, WHITE, out=.06) + window_on(R, 6.6, .8, .9, 2.4, "#4a3f3a", across=1)
    b += [slab(8.9, 10.0, 6.4, 8.6, 5.0, 5.15, SLAB), sheet(8.9, 10.2, 6.2, 8.8, 7.6, 7.5, "#6a4438", over=.05)] + [slab(9.94, 9.98, 6.4, 8.6, y, y + .05, "#4a4038") for y in (5.4, 6.0)] + spruce(-1.2, -2.0, 4.6, 9.4, "#3f5a44") + [shrub(9.8, -1.2, 2.6, 3.6, "#6a3a40", "#7d4a4c"), shrub(11.6, .5, 2.0, 2.2, "#6d8a3c")] + lane((-3.0, -4.6), (9.5, -3.4), "iron", "#1f2022", None, None, 1.6, 3.0)
    se("440237466", "Piaskowy dom w ceglaste pasy, ul. Wrzosowa",
       "a sand-coloured cube wrapped in broad bands of brick brown at the level of the windows, a loggia at its left corner, narrow attic windows under a shallow grey hipped roof, a small balcony behind; a dark spruce and a copper-leaved smoke tree "
       "stand before it, black iron with white ornaments at the gate.", [22.9658302, 53.8511101], 8.9, 9.3, colors(sand17, mus, WHITE, "#8a6456", chimney="#5a4a48"), 8.35, [hipped((0, 8.9, 0, 7.9), 8.35, 10.1, mus, sand17)], b, party=False, ground=(1.2, "#8a6456"), low=[(-.5, 9.4, 7.92, 9.8, 7.6), (.4, 4.2, -.5, 1.2, 4.98)],
       chimneys=[(6.0, 3.6, 11.0)], outer=(), rear=[(2.4, 1.4, 5.2, 1.3), (6.4, 1.4, 5.2, 1.3), (2.4, 1.4, 2.5, 1.3)], facades=dict(left=holes((4.6, 1.0, 5.4, 1.2), (4.6, 1.0, 2.5, 1.2))), seen="the front from a slant and the right side", over=.4)
    # 19: the pink house
    rose, iron19, cream19 = "#cf8a7a", "#6d4a44", "#dcd4c4"
    b = windows([(2.3, 1.7, 5.25, 6.6, 2), (6.4, 1.8, 5.1, 6.8, 2), (2.35, 1.8, 2.6, 3.9, 2), (6.2, 2.2, 2.2, 3.9, 3), (6.6, 1.0, .75, 1.15, 2), (1.75, .6, 7.3, 7.75, 1), (7.8, .7, 7.35, 7.95, 2)], WHITE)
    b += [slab(-.4, 9.5, -1.1, 0, 4.72, 4.92, cream19)] + fins(-.3, 9.4, -1.02, 4.92, .95, "iron", iron19) + [slab(-.4, 9.9, -1.1, 0, 1.7, 1.95, cream19)] + fins(-.3, 9.0, -1.02, 1.95, .9, "iron", iron19)
    porch = [[9.5, -1.0], [12.4, -.6], [13.3, .8], [13.3, 3.0], [9.5, 3.0]]
    b += [dict(shape="prism", rect_m=[9.5, 13.3, -1.0, 3.0], plan_m=porch, from_m=4.5, to_m=4.92, color=cream19, top="#a59f94"), slab(9.5, 11.8, .4, 3.0, 0, 1.9, "#b5a48c")] + [slab(t, t + .5, d, d + .5, 0, 4.5, "#c5ab84", pattern="brick") for t, d in ((11.5, -.2), (12.6, .8))] + [slab(10.0, 10.9, 2.94, 3.0, 1.95, 4.0, "#7a4a34"), slab(9.5, 11.8, 2.97, 3.0, 1.9, 4.5, "#c9b48e", pattern="brick")] + steps(9.9, 11.4, 1.9, 6, .4, "#c5b49c")
    b += [on((p, q), 0, L, y, y + .05, iron19, out=.02, near=-.02) for p, q, L in (((9.5, -.95), (12.4, -.55), 2.92), ((12.4, -.55), (13.25, .8), 1.6)) for y in (5.1, 5.8)] + [on((p, q), L * k / 9, L * k / 9 + .025, 4.92, 5.85, iron19, out=.012, near=-.012) for p, q, L in (((9.5, -.95), (12.4, -.55), 2.92), ((12.4, -.55), (13.25, .8), 1.6)) for k in range(10)]
    b += [shrub(-2.4, -1.6, 2.4, 2.4, "#4f7038"), shrub(1.6, -2.2, 1.6, 1.6, "#6d8a5c"), shrub(4.4, -2.4, 1.8, 1.7, "#6f8a44", "#e2ddd0"), shrub(3.0, -3.6, 1.6, .9, "#7a9a3c"), shrub(7.4, -2.4, 1.4, 1.4, "#5f7a68")] + [shrub(1.0 + 2.3 * k, -4.4, .9, .8, "#4f7a34") for k in range(5)] + spruce(17.0, 5.0, 5.0, 9.0, "#5f7a7a") + [slab(14.5, 20.5, -2.0, -.5, 0, 3.4, "#4d7034", shape="bush")]
    b += lane((-6.4, -7.4), (9.4, -4.5), "rays", "#5f3a38", None, ("#c5c0b4", .45), 1.45, 2.7) + lane((9.4, -4.5), (13.4, -3.8), "rays", "#5f3a38", None, None, 1.45, 2.0)
    se("440237584", "Różowy dom z żelaznymi rozetami, ul. Wrzosowa",
       "a brick-pink cube with two long balconies whose iron rails are drawn in fans of rays, the same pattern as in the fence below; at the right corner a rounded balcony on piers of yellow brick covers the steps to a brown door; a gravel garden of clipped "
       "balls and low conifers.", [22.9655529, 53.8511654], 11.7, 12.0, colors(rose, "#6a4a44", WHITE, cream19, chimney="#8a4a40"), 8.45, [hipped((0, 9.5, 0, 8.0), 8.45, 10.4, "#6a4a44", rose), flat([.2, 6.2, 7.6, 11.8], "#6a4a44", 7.7)], b, party=False, ground=(1.65, cream19), low=[(9.52, 12.2, -.5, 3.0, .05), (9.52, 12.2, 3.0, 8.0, 4.5), (6.32, 12.2, 8.02, 12.5, .05), (-.5, 6.32, 8.02, 12.5, 7.5)],
       chimneys=[(6.2, 4.8, 11.2)], outer=(), rear=[(2.4, 1.4, 5.2, 1.3), (2.4, 1.4, 2.5, 1.3)], facades=dict(left=holes((9.4, .8, 7.0, .6), (6.0, 1.0, 5.2, 1.2), (6.0, 1.0, 2.6, 1.2))), seen="the front", over=.3)
    # 14
    ivory, bark14, brk14 = "#e6e0d0", "#5d4438", "#a57a5c"
    b = windows([(2.5, 1.3, 5.1, 6.6, 2), (6.65, 1.4, 5.0, 6.6, 2), (2.5, 1.3, 2.3, 3.8, 2), (6.65, 1.4, 2.1, 3.8, 2), (4.5, .9, 4.5, 6.4, 1)], "#4d3428") + [slab(3.4, 5.6, -.04, 0, 1.3, 4.1, brk14, pattern="brick"), slab(4.05, 4.95, -.08, -.04, 1.35, 3.6, "#4d3428"), slab(4.2, 4.8, -.1, -.08, 1.6, 3.3, "#5a6a70")]
    b += deck(2.6, 5.9, 4.35, -1.1, 0, "iron", "#2a2628", "#e6e0d0", .95) + [slab(3.2, 5.8, -1.3, 0, 0, 1.3, "#8a6a58")] + flight(8.0, 5.8, .1, 1.3, -1.3, -.3, "#8a6a58", 6, "#2a2628") + rail(1.6, 5.8, -1.25, 1.3, .95, "#2a2628", .15) + [slab(1.4, 3.2, -1.3, 0, 1.1, 1.3, "#8a6a58"), slab(0, 8.63, -.03, 0, 0, .95, "#7a5040"), slab(.25, .32, -.1, 0, .9, 6.9, "#5d4438")]
    Rr = side(8.6, 8.0)
    b += window_on(Rr, 2.0, .8, 5.1, 6.4, "#4d3428", across=1) + window_on(Rr, 5.2, .8, 5.1, 6.4, "#4d3428", across=1) + window_on(Rr, 2.0, .8, 2.2, 3.6, "#4d3428", across=1) + window_on(Rr, 5.2, .8, 2.2, 3.6, "#4d3428", across=1) + window_on(Rr, 3.6, .7, 7.6, 8.4, "#4d3428", across=1) + [*dish(1.1, 8.85, 5.3, .36, line=((8.85, 0), (8.85, 10)), color="#7a7a78")]
    b += [slab(-3.5 + .35 * k, -3.2 + .35 * k, .5, 1.5, 0, .5 + .06 * (k % 4), ("#c9a878", "#b5906a")[k % 2]) for k in range(9)] + [shrub(1.0, -2.2, 2.2, 1.9, "#3f5f30")] + lane((-2.0, -6.2), (4.0, -3.4), "iron", "#4a4648", None, ("#9a5a44", .3), 1.6, 3.0) + lane((4.0, -3.4), (11.0, -1.9), "pales", "#6a3f34", "#5a3a34", None, 1.3, 3.5)
    ma("440236959", "Kremowy dom z balkonem nad ceglanym wejściem, ul. Wrzosowa 14",
       "a square cream house under a brown tiled roof with its gables to the sides: brown windows, in the middle a balcony of black iron over an entrance faced with brown brick, steps with an iron rail, a red-brown foot; iron and brown pales between "
       "piers of dark brick. The last picture taken from this side is from 2013, so what changed since is not known.", [22.9653956, 53.8513593], 8.7, 12.8, colors(ivory, bark14, "#4d3428", "#7a5040", chimney="#a5503c"), 7.0, [par(0, 8.65, 0, 8.0, 7.0, 9.5, bark14, ivory, (.35, .5))], b, party=False,
       low=[(-.5, 4.02, 8.02, 13.3, 6.6), (4.02, 9.2, 8.02, 13.3, .05)], chimneys=[(5.0, 3.0, 10.2)], outer=(), rear=[(6.4, 1.4, 2.2, 1.4), (6.4, 1.4, 5.0, 1.4)], facades=dict(left=holes((8.6, 1.0, 5.1, 1.3, "#4d3428"), (8.6, 1.0, 2.2, 1.3, "#4d3428"))), seen="the front and the right side", over=.55)
    # 18, and the white cottage in front of its corner
    milk, ochre18, umb18, pine18 = "#ebe7da", "#c9a24e", "#5f4c40", "#8a4a2c"
    b = windows([(2.35, 1.5, 4.35, 5.6, 2), (6.4, 1.6, 4.35, 5.7, 2), (2.45, 1.5, 1.85, 3.1, 2), (6.6, 1.9, 1.4, 3.2, 3)], pine18) + [slab(t - w_ / 2 - .16, t + w_ / 2 + .16, -.035, 0, y0 - .14, y1 + .14, ochre18) for t, w_, y0, y1 in ((2.35, 1.5, 4.35, 5.6), (6.4, 1.6, 4.35, 5.7), (2.45, 1.5, 1.85, 3.1), (6.6, 1.9, 1.4, 3.2))]
    b += [slab(4.6, 8.4, -.06, 0, 3.4, 3.6, ochre18), slab(-.03, 9.43, -.05, 0, 7.1, 7.5, ochre18)] + deck(4.3, 8.8, 1.3, -1.5, 0, "iron", "#dcd2ba", "#d5ccb8", .9) + [slab(4.5, 8.6, -.9, 0, 0, 1.1, "#5a4a44"), slab(9.4, 9.43, 0, 8.4, 0, 7.5, "#d9b96c")]
    b += [shrub(t, d, w_, y, "#5a8034", "#6d9040") for t, d, w_, y in ((-2.4, -5.0, 3.0, 2.0), (1.6, -5.4, 2.4, 2.4), (3.4, -5.0, 1.3, 2.6), (5.0, -4.6, 1.2, 2.4), (8.0, -7.0, 3.0, 3.0), (12.4, -7.4, 2.8, 2.6))] + [slab(-3 + 3.2 * k, .4 + 3.2 * k, -8.6, -7.4, 0, 1.5, "#4f7430", shape="bush") for k in range(7)]
    b += lane((-6.0, -12.6), (17.0, -9.6), "iron", "#5a4038", None, ("#a5563c", .15), 1.65, 3.2)
    au("440237451", "Biały dom z miodowymi obwódkami okien, ul. Wrzosowa",
       "a plain white cube of two storeys deep in its garden, windows of red-brown wood in honey-yellow surrounds, a yellow line under the brown hipped roof, a terrace with pale iron before the garden door; clipped balls and hedges behind an arched "
       "brown iron fence.", [22.9649556, 53.8513326], 9.4, 10.7, colors(milk, umb18, pine18, "#cfc8b8", chimney="#6a4438"), 7.5, [hipped((0, 9.4, 0, 8.45), 7.5, 9.3, umb18, milk)], b, party=False, low=[(-.5, 10, 8.47, 11.2, 4.0)], chimneys=[(4.0, 4.4, 10.2)], outer=[(4.0, 1.0, 4.4, 1.2, pine18)],
       rear=[(2.6, 1.4, 4.4, 1.2, pine18), (6.6, 1.4, 4.4, 1.2, pine18)], facades=dict(left=holes((4.0, 1.0, 4.4, 1.2, pine18), (4.0, 1.0, 1.8, 1.2, pine18))), seen="the front, over the hedges", over=.45)
    b = windows([(1.6, 1.4, 1.1, 2.55, 2), (5.0, 1.3, 1.1, 2.55, 2)], "#dfe6ec") + [slab(4.45, 5.0, -.11, -.075, 1.15, 2.5, "#b8584c"), slab(1.0, 1.55, -.11, -.075, 1.15, 2.5, "#8ab0c8")] + [slab(-.03, 0, 0, 6.0, .3, 3.9, "#c9a24e")]
    b += [slab(-1.6 + 2.6 * k, 1.2 + 2.6 * k, -4.6, -3.0, 0, 1.7 + .15 * (k % 2), "#55802f", shape="bush") for k in range(4)] + [shrub(1.4, -3.4, 2.6, 2.3, "#5a8034", "#6d9040")]
    au("440236902", "Biały niski dom w sidingu, ul. Wrzosowa",
       "a low cottage in white level siding under one steep slope of red-brown tile-sheet, two windows with coloured curtains, a strip of honey-yellow wall at its side, clipped hedges in front.", [22.9650911, 53.8512874], 7.2, 8.9, colors("#e6e6de", "#7a4438", "#dfe6ec", "#c5c0b4", chimney="#7a4a40"), 3.45,
       [par(0, 7.2, 0, 6.2, 3.45, 6.8, "#7a4438", "#e6e6de", (.15, .3))], b, party=False, walls="timber", plinth=.3, low=[(2.22, 7.7, 6.22, 9.4, .05), (-.5, 2.22, 6.22, 9.4, 4.3)], chimneys=[(2.6, 3.4, 7.7)], outer=[(3.0, 1.0, 1.1, 1.3)], rear=[(5.0, 1.0, 1.1, 1.3)], over=.35)
    # 21
    khaki, foot21, sepia21 = "#bdb491", "#8a7f6c", "#5a463e"
    b = windows([(6.8, 1.9, 5.6, 7.15, 2), (6.8, 1.9, 2.6, 4.1, 2), (6.8, 1.1, .35, 1.1, 2)], WHITE) + windows([(9.6, .8, 4.4, 6.2, 1), (12.1, .9, 5.2, 6.6, 1)], WHITE, 3.3) + [slab(9.55, 10.25, 3.22, 3.3, 1.5, 3.5, "#6d2f28"), slab(9.0, 11.6, 2.3, 3.3, 4.2, 4.36, "#a59f8c")] + rail(9.05, 11.55, 2.36, 4.36, .95, "#5a4a42", .15) + rail(9.4, 12.2, 2.5, 1.45, .9, "#5a4a42", .15)
    b += [slab(9.0, 12.3, 2.4, 3.3, 0, 1.45, "#7a6a60")] + [slab(9.05, 10.1, 2.4 - .3 * (k + 1), 2.4 - .3 * k, -.2, 1.45 * (6 - k) / 7, "#6a5a52") for k in range(6)] + [face(((8.98, 0), (8.98, 3.3)), [(0, 0), (3.2, 0), (3.2, 3.2), (.2, 1.2)], "#6d5a50", out=.02)]
    b += [slab(-1.0, .0, 4.6, 7.4, 4.4, 4.55, SLAB), sheet(-1.4, .0, 4.4, 7.6, 6.3, 7.2, "#e2b850", "t", over=.02), slab(-1.0, -.95, 4.6, 7.4, 4.55, 5.5, "#c9a44a")]
    b += [slab(3.0, 3.5, -3.2, -2.8, 0, .5, "#b5b0a4"), dict(slab(3.08, 3.42, -3.15, -2.85, .5, 1.75, "#eceae4"), shape="cone"), dict(slab(3.13, 3.37, -3.12, -2.88, 1.6, 1.9, "#eceae4"), shape="sphere")] + [shrub(1.2, -1.8, 2.4, 1.8, "#4f6f38"), shrub(-1.6, -1.0, 2.6, 3.0, "#5a7a3c")]
    b += lane((-3.0, -5.6), (9.4, -4.3), "iron", "#6d3f34", None, None, 1.4, 2.6) + lane((9.4, -4.3), (15.8, -3.2), "iron", "#6d3f34", None, None, 1.4, 3.2)
    au("440236228", "Oliwkowobeżowy dom z białą figurą w ogrodzie, ul. Wrzosowa",
       "an olive-beige cube with its windows gathered at the right of the front and a lower wing beside it over the entrance: a wine-red door up a flight of steps with a dark cheek, a balcony of iron bars above, a yellow awning at the far side; a small white "
       "figure stands on a pedestal in the garden.", [22.9648554, 53.8510952], 13.2, 9.8, colors(khaki, sepia21, WHITE, foot21, chimney="#6a5a50"), 7.7, [hipped((0, 8.95, 0, 8.65), 7.7, 9.8, sepia21, khaki)], b + [wedge(8.95, 13.0, 3.3, 9.7, 6.5, 7.75, 6.9, khaki, "t"), sheet(8.95, 13.0, 3.3, 9.7, 7.8, 6.95, sepia21, "t", over=.3)], party=False, ground=(1.15, foot21),
       low=[(8.97, 13.8, -.5, 3.3, .05), (8.97, 13.8, 3.3, 10.3, 6.5)], chimneys=[(6.4, 4.2, 10.6)], outer=(), rear=[(3.0, 1.4, 5.6, 1.3), (3.0, 1.4, 2.6, 1.3)], over=.35)
    # 23: the yellow timber house
    gold, goldd, eternit, zinc23 = "#c9882f", "#a86a24", "#6a6460", "#a5abb0"
    b = [slab(2.2, 5.5, .0, 2.1, .2, 1.35, gold, pattern="timber_upright"), slab(2.2, 5.5, .0, 2.1, 1.35, 3.0, goldd), slab(1.7, 5.8, -.35, 2.3, 3.05, 3.2, zinc23), sheet(1.75, 5.75, -.3, 2.2, 3.2, 3.75, eternit, over=.05), slab(1.7, 5.8, -.45, -.33, 3.0, 3.14, zinc23)]
    b += [p for c in (3.05, 4.65) for p in windows([(c, 1.4, 1.45, 2.9, 2)], "#ece8dc")] + [slab(c - .7, c + .7, -.1, -.06, 2.35, 2.4, "#ece8dc") for c in (3.05, 4.65)] + window_on(((5.5, 0), (5.5, 2.1)), 1.0, 1.1, 1.45, 2.9, "#ece8dc")
    b += windows([(6.75, 1.55, 1.35, 3.0, 2)], "#ece8dc", 2.1) + [slab(5.98, 7.52, 1.97, 2.03, 2.35, 2.42, "#ece8dc"), slab(5.5, 8.32, 2.07, 2.1, .2, 1.1, gold, pattern="timber_upright"), slab(5.7, 5.8, -.1, .0, .3, 3.05, zinc23)] + [slab(-.05, 8.35, 1.68, 1.8, 3.3, 3.44, zinc23)]
    b += [slab(5.52, 8.3, 2.055, 2.07, 1.1, 1.16, goldd)] + [shrub(-1.0, -.6, 3.4, 3.0, "#5f8038", "#6d9040"), shrub(1.4, -.4, 1.8, 2.4, "#5f8038"), shrub(5.9, .5, .8, 2.0, "#5a7f4a"), shrub(12.4, 1.6, 2.8, 3.4, "#66883c")]
    b += lane((-4.0, -1.0), (15.5, 2.8), "pales", "#a09a8c", None, None, 1.2, 2.4)
    au("440236287", "Miodowy drewniany dom z przeszkloną werandą, ul. Wrzosowa",
       "an old timber house boarded and painted honey yellow: level boards above the sill, upright ones below, white casements with a small upper pane, and in front a veranda glazed all round behind lace curtains, its zinc gutter sagging over the street; a steep "
       "roof of diamond-shaped asbestos slates gone dark, a brick chimney, a weathered picket fence of uneven boards.", [22.9646439, 53.8511687], 8.3, 10.7, colors(gold, eternit, "#ece8dc", "#a59f92", chimney="#8a8478"), 3.4, [par(0, 8.3, 2.1, 8.5, 3.4, 6.6, eternit, gold, (.35, .35))], b, party=False, walls="timber", plinth=.25,
       low=[(-.5, 8.8, -.5, 2.1, .05), (4.62, 8.8, 8.52, 11.2, 3.2), (-.5, 4.62, 8.52, 11.2, .05)], chimneys=[(4.2, 5.1, 7.5)], outer=[(4.4, 1.0, 1.35, 1.5, "#ece8dc")], rear=[(2.4, 1.0, 1.35, 1.4, "#ece8dc")], facades=dict(left=holes((7.0, 1.0, 1.35, 1.5, "#ece8dc"), (6.4, .8, 4.2, 1.0, "#ece8dc"))), over=.3)
    # 20: the pair with the long terrace under one roof
    chalk, brk20, tile20, amber20, larch20 = "#dedace", "#9a5a4a", "#a5443a", "#b98a3c", "#6a4630"

    def terrace_half(way, name, what, anchor, w, mirror, bal, foot, wall, decor):
        s0 = 5.85                                     # the length of the terrace from the party wall
        b = [slab(0, s0, -.02, 3.4, 3.45, 3.75, wall), slab(0, s0, .0, 3.4, 0, .02, wall)] + [slab(t, t + .32, 0, .32, 3.75, 6.15, wall) for t in (.02, 1.85, 3.7, 5.5)] + [slab(s0, s0 + .06, .32, 3.4, 3.75, 3.8, wall)]
        b += [x for t0, t1 in ((.36, 1.83), (2.2, 3.68), (4.05, 5.48)) for x in bal(t0, t1)] + windows([(1.55, 2.3, 1.75, 3.15, 3), (4.4, 2.2, 1.75, 3.15, 4)], WHITE) + [slab(0, s0, 3.36, 3.4, 3.75, 6.6, larch20, pattern="timber_upright")] + windows([(1.6, 1.2, 4.0, 5.9, 2), (4.4, 1.6, 4.6, 5.9, 2)], WHITE, 3.36)
        b += [dict(shape="loft", axis="d", rect_m=[0, s0 + .9, -.6, 3.45], from_m=5.9, to_m=7.75, ends_m=[[0, s0 + .9, 5.95, 6.07], [0, s0 + .9, 7.6, 7.72]], color=tile20, top=tile20), dict(shape="loft", axis="d", rect_m=[0, s0 + .85, -.57, 3.4], from_m=5.85, to_m=7.6, ends_m=[[0, s0 + .85, 5.88, 5.94], [0, s0 + .85, 7.53, 7.59]], color=larch20, top=larch20)]
        au(way, name, what, anchor, w, 14.0, colors(wall, tile20, WHITE, foot, chimney="#a5503c"), 7.55, [par(0, w, 3.4, 11.7, 7.55, 9.85, tile20, wall, (0, .35))], b + decor(s0), mirror=mirror, ground=(1.1, foot), low=[(-.5, s0, -.5, 3.4, 3.45), (s0, w + .5, -.5, 3.4, .05), (-.5, w + .5, 11.72, 14.6, 5.4)], chimneys=[(1.4, 5.6, 10.6), (4.6, 8.2, 10.4)],
           outer=[(6.4, 1.0, 1.9, 1.3), (6.4, 1.0, 4.9, 1.3), (9.6, 1.0, 1.9, 1.3), (9.6, 1.0, 4.9, 1.3)], rear=[(2.0, 1.4, 1.9, 1.3), (5.0, 1.4, 1.9, 1.3)], over=.4)

    glassy = lambda t0, t1: [slab(t0 + .02, t1 - .02, .1, .14, 3.9, 4.75, amber20)] + [slab(t, t + .05, .07, .17, 3.8, 4.85, "#8a4434") for t in (t0, (t0 + t1) / 2, t1 - .05)] + [slab(t0, t1, .07, .17, y, y + .05, "#8a4434") for y in (3.85, 4.8)]  # noqa: E731
    boards = lambda t0, t1: [slab(t0, t1, .1, .14, 3.9 + .32 * k, 4.12 + .32 * k, "#a5563c") for k in range(3)] + pots(t0 + .2, t1 - .2, .0, 4.6, 2, "#b8403c")  # noqa: E731
    end20 = lambda s: [slab(s, s + .04, .3, 3.4, 3.9, 4.75, amber20), slab(6.2, 7.0, 3.33, 3.4, 1.1, 3.1, "#6d4434"), slab(s, 7.3, 1.6, 3.4, 0, 1.1, "#d5d0c2")] + steps(6.0, 7.2, 1.1, 4, 1.6, "#a5705c") + [shrub(1.2, -2.6, 3.4, 3.6, "#4f8038", "#6a9a44")] + lane((-2.5, -4.6), (14.0, .3), "iron", "#a9d0b0", None, None, 1.3, 2.6)  # noqa: E731
    terrace_half("440236281", "Dom z zadaszonym tarasem na całe piętro, ul. Wrzosowa 20",
                 "the right half of a pair with a design of its own: over a low ground floor with bands of windows the whole front storey is an open terrace under the run of the red roof, carried by white pillars, with rails of amber glass in brown frames and a wall and "
                 "ceiling of brown boards behind; mint-green bars along the pavement.", [22.9645755, 53.8512865], 7.3, False, glassy, brk20, chalk, end20)
    end20b = lambda s: [slab(6.1, 6.9, 3.33, 3.4, 1.1, 3.1, "#5a4a44"), slab(s, 7.3, 1.6, 3.4, 0, 1.1, "#d5d0c2")] + [face(((0, .2), (6, .2)), [(2.3 + .3 * k, 4.85), (2.34 + .3 * k, 4.85), (2.6 + .3 * k, 5.7), (2.56 + .3 * k, 5.7)], "#b08a5a") for k in range(4)] + steps(6.0, 7.1, 1.1, 4, 1.6, "#a8a294") + rubble(((0, 0), (5.85, 0)), 0, 5.85, 0, .9, "#b5ada0", ("#cfc9bc", "#b8b0a4", "#d9d4c8"), size=.36) + lane((5.9, -1.0), (10.5, 2.0), "iron", "#6a4038", None, None, 1.1, 2.4)  # noqa: E731
    terrace_half("440237452", "Bliźniak z tarasem pod czerwonym dachem, ul. Wrzosowa",
                 "the left half of the pair with no. 20, with the same open terrace over the whole front under the red roof: rails of red-brown boards with geraniums, a trellis behind them, wide windows with yellow blinds on the ground floor, a foot of pale stone, a yard paved in "
                 "yellow and red before it.", [22.9644809, 53.8513208], 7.3, True, boards, "#b5ada0", "#d3d0c8", end20b)
    # 24: the low brick house
    brick24, tile24, pink24 = "#a5654e", "#6a3f38", "#cfa48e"
    b = windows([(5.3, 2.3, 1.45, 2.9, 3)], WHITE) + [slab(4.0, 6.6, -.03, 0, 0, 3.3, brick24, pattern="brick"), slab(6.6, 9.12, -.03, 0, 0, 3.3, brick24, pattern="brick"), slab(2.9, 4.0, -.03, 0, 0, 3.3, brick24, pattern="brick")] + [sheet(-1.2, 3.4, -1.9, .3, 2.75, 3.5, tile24, over=.1), slab(1.0, 1.9, .2, .3, .5, 2.7, "#4a2f2a")] + posts((-1.0, 3.1), -1.7, 2.8, "#5a3a32", .18)
    b += [slab(-1.4, 3.0, -2.0, 0, 0, .5, "#a5583f"), slab(-3.4, -1.4, -1.6, -.4, 0, .45, "#a5583f"), slab(-1.4, 3.0, -2.02, -1.95, .5, 1.3, "#9a4a38")] + rail(-3.4, -1.4, -1.5, .45, .9, "#5a3a32", .3) + [slab(-3.6, -.6, 2.0, 5.5, 2.3, 2.45, tile24)] + posts((-3.5,), 2.1, 2.3, "#4a322a", .16) + posts((-3.5,), 5.2, 2.3, "#4a322a", .16)
    b += [dict(rect_m=[7.6, 10.2, -3.2, -.6], from_m=.2, to_m=4.2, shape="bush", color="#b5a83c", top="#c9bc48"), dict(rect_m=[12.6, 14.0, -3.4, -2.0], from_m=0, to_m=2.6, shape="cone", color="#7a9a34"), dict(rect_m=[2.4, 4.6, -4.4, -2.2], from_m=.6, to_m=4.8, shape="bush", color="#6d8468", top="#7f967a")] + [*dish(2.7, 9.35, 2.75, .36, line=((9.35, 0), (9.35, 10)))]
    b += lane((-6.0, -4.9), (9.0, -5.9), "iron", "#a59f9a", "#9a5a44", ("#b5b0a4", .2), 1.3, 3.0, "#3f3a40", wide=.5) + lane((9.4, -5.9), (11.6, -5.8), "pales", "#4f8a50", None, None, 1.3, 2.2)
    au("440237385", "Niski ceglany dom za żółtym cisem, ul. Wrzosowa 24",
       "a low house faced with brown-red brick under a half-hipped roof of dark red tile-sheet, a broad white window in the front, a recessed door under a deep porch with a brick ramp, a dark arbour at the left, a golden yew and a blue conifer clipped into "
       "clouds; silver bars between piers of brown brick with black caps.", [22.9642396, 53.8513658], 9.1, 13.9, colors(pink24, tile24, WHITE, brick24, chimney="#a5503c"), 3.45, [dict(par(0, 9.1, 0, 11.6, 3.45, 7.1, tile24, pink24, (.3, .3)), kind="half_hip")], b, party=False, low=[(-.5, 9.6, 11.62, 14.4, 3.0)], chimneys=[(4.6, 7.4, 8.1)],
       outer=[(4.0, 1.0, 1.3, 1.3), (8.0, 1.0, 1.3, 1.3), (6.0, 1.0, 4.4, 1.1)], rear=[(3.0, 1.4, 1.3, 1.3), (6.4, 1.4, 1.3, 1.3)], facades=dict(left=holes((4.0, 1.0, 1.3, 1.3), (8.0, 1.0, 1.3, 1.3))), seen="the front and the right side", over=.55)
    # 25
    lemon, sagef, coffee = "#e2d8a8", "#bcc08c", "#4f3c34"
    b = windows([(3.45, 1.5, 5.0, 6.5, 2)], WHITE, 1.6) + [slab(2.55, 4.35, 1.57, 1.6, 4.8, 6.7, sagef), slab(2.1, 2.85, 1.54, 1.6, 7.1, 7.55, sagef), slab(6.0, 6.9, 1.54, 1.6, 7.1, 7.55, sagef)] + windows([(2.45, .55, 7.2, 7.45, 1), (6.45, .6, 7.2, 7.45, 1)], "#4a4a48", 1.54)
    b += windows([(6.4, 1.9, 4.55, 6.6, 3)], WHITE, 3.0) + [slab(4.8, 9.1, -.15, 1.6, 3.95, 4.12, coffee)] + rail(4.9, 9.0, -.05, 4.12, .95, "#4a4240", .16) + pots(6.4, 8.8, -.05, 4.7, 3, "#c85a68") + windows([(6.6, 1.6, 2.0, 3.4, 2)], WHITE) + [slab(5.6, 7.6, -.03, 0, 1.8, 3.6, sagef)]
    b += [sheet(2.4, 5.0, -.6, 1.6, 4.2, 4.75, coffee, over=.12), slab(3.9, 4.6, 1.52, 1.6, 1.1, 3.3, "#4a3a34"), slab(2.9, 3.7, 1.54, 1.6, 1.7, 3.2, "#e2e2e2"), slab(3.6, 4.7, -.7, 1.6, 0, 1.0, "#a5a094")] + posts((2.7, 4.7), -.5, 4.2, coffee, .12, 0) + rail(3.0, 5.8, -.65, 1.0, .9, "#3f3a38", .15) + flight(9.0, 5.8, .1, 1.0, -.75, .0, "#a5a094", 5, "#3f3a38")
    b += rubble(((0, 1.6), (4.7, 1.6)), 0, 4.7, 0, 1.05, "#8f8b84", ("#a09c94", "#7f7c78", "#b0aca4"), size=.5) + [shrub(2.4, .6, 1.4, 2.6, "#3f6030"), dict(rect_m=[6.4, 7.8, -2.4, -1.0], from_m=0, to_m=2.0, shape="cone", color="#4f7038")]
    b += lane((-.6, -4.6), (10.5, -4.2), "iron", "#6a4236", None, None, 1.2, 2.8) + lane((-9.0, -4.8), (-4.4, -4.8), "iron", "#6a4236", None, None, 1.2, 2.4)
    au("440236266", "Cytrynowy dom z loggią i kutymi schodami, ul. Wrzosowa",
       "a pale lemon cube with sage-green surrounds round its windows: a deep loggia at the right of the upper floor opening on a terrace with flower boxes over a lower front part, the door under a little brown roof on posts, steps with black iron, tiny attic windows, a "
       "foot of grey crazy paving.", [22.9641556, 53.8511935], 9.1, 13.3, colors(lemon, coffee, WHITE, "#8f8b84", chimney="#5a4a44"), 7.95, [hipped((0, 9.1, 1.6, 9.25), 7.95, 9.8, coffee, lemon)], b + [slab(4.6, 8.4, 1.6, 1.75, 6.75, 7.95, lemon), slab(8.35, 9.1, 1.6, 3.0, 4.0, 7.95, lemon)], party=False, ground=(1.05, "#8f8b84"),
       low=[(-.5, 4.72, -.5, 1.6, .05), (4.72, 9.6, -.5, 1.6, 3.95), (4.72, 8.35, 1.6, 3.0, 4.1), (-.5, 6.1, 9.27, 13.8, 7.0), (6.1, 9.6, 9.27, 13.8, .05)], chimneys=[(1.8, 4.6, 10.6)], outer=(), rear=[(3.0, 1.4, 5.0, 1.3)], facades=dict(left=holes((9.4, .9, 5.0, 1.2), (6.0, .9, 5.0, 1.2), (6.0, .9, 2.2, 1.2))), seen="the front and the left side", over=.35)
    # the old dark house behind the trees
    pitchy, asb = "#5a4a3e", "#7d7468"
    b, low = tent(5.3, 17.0, (3.5, 4.75), (2.2, 3.2), pitchy, asb, "#5a4a3e", at=.6, over=(.3, .3), out=.35, low=2.0)
    b = [dict(x, pattern="timber") if i == 0 else x for i, x in enumerate(b)] + windows([(3.4, 1.0, 1.0, 2.0, 2)], "#d9d4c8") + [shrub(-1.8, -1.6, 4.0, 4.6, "#5a7f38", "#6f944a"), shrub(5.8, -2.2, 3.6, 4.2, "#66883c", "#7a9a48"), shrub(1.8, -3.4, 2.6, 2.6, "#5a7f38")] + lane((-2.0, -7.4), (9.0, -7.0), "iron", "#6a4236", None, None, 1.2, 2.6)
    au("440236222", "Stary ciemny drewniany dom za drzewami, ul. Wrzosowa",
       "a long narrow timber house, nearly black with age, standing with its end to the street behind fruit trees and lilacs: only the slope of grey asbestos sheet, a chimney of pale brick and a strip of dark boards show between the leaves; the windows are guessed.", [22.9643885, 53.8511458], 5.3, 17.2,
       colors(pitchy, asb, "#d9d4c8", "#8a8276", chimney="#a59a88"), low, [flat([.9, 5.0, .5, 16.6], asb, low + .1)], b, party=False, walls="timber", plinth=.25, low=[(-.5, .1, -.5, 17.7, .05)], chimneys=[(3.0, 6.0, 5.6)], outer=[(4.0, .9, 1.0, 1.1, "#d9d4c8"), (8.0, .9, 1.0, 1.1, "#d9d4c8")], rear=(), seen="the roof and a part of the end wall", over=.05)
    # 27: two dwellings in one block
    dune, mustard, wine27, rust27 = "#c5b894", "#cfa95c", "#6d4a40", "#8a4a3a"
    xs = ((1.65, 1.5), (4.55, 1.5), (7.45, 1.6), (10.4, 1.4))
    b = [p for t, w_ in xs for p in windows([(t, w_, 5.5, 6.85, 2)], WHITE)] + [slab(t - w_ / 2 - .1, t + w_ / 2 + .1, -.03, 0, 4.15, 5.3, mustard) for t, w_ in xs] + [slab(t0, t1, -.03, 0, 7.35, 7.9, mustard) for t0, t1 in ((.0, 2.4), (3.7, 8.2), (9.4, 12.5))] + windows([(3.0, .9, 7.45, 7.85, 2), (8.8, .9, 7.45, 7.85, 2)], WHITE)
    b += windows([(1.7, 1.9, 1.9, 3.9, 3), (4.55, 1.5, 2.5, 3.9, 2), (7.45, 1.6, 2.5, 3.9, 2), (10.4, 2.0, 1.9, 3.8, 3), (4.6, 1.0, .6, 1.2, 2), (7.4, 1.1, .6, 1.4, 2)], WHITE) + [slab(0, 12.52, -.03, 0, 0, 1.6, wine27)] + deck(.1, 3.3, 1.75, -1.0, 0, "iron", "#8a5a3c", "#b5ab94", .95) + deck(8.6, 11.9, 1.75, -1.0, 0, "iron", "#8a5a3c", "#b5ab94", .95) + pots(8.8, 11.7, -1.0, 2.35, 5)
    b += gate(10.2, 2.3, 1.45, "#6d3a30") + gate(1.7, 2.3, 1.45, "#6d3a30") + [slab(11.3, 12.1, -.35, -.02, 4.0, 4.55, "#e2e2dc")] + [slab(12.53, 13.6, 4.2, 5.4, 1.4, 1.55, "#8a5a4a"), slab(12.5, 12.56, 4.3, 5.2, 1.6, 3.6, "#5a2f28")] + [slab(12.5, 13.6, 4.2 - .3 * (k + 1), 4.2 - .3 * k, -.2, 1.5 * (6 - k) / 7, "#9a7a6c") for k in range(6)] + [slab(12.42, 12.535, -.08, .0, 0, 8.5, "#7a3a30")]
    b += [shrub(9.6 + 1.0 * k, -3.6, 1.4, 1.5 + .5 * (k % 2), "#5f8a3c", "#e0607a") for k in range(6)] + [shrub(13.4, -2.0, 1.2, 1.2, "#6a8a44", "#c84a5a")] + lane((-1.5, -4.8), (15.8, -5.0), "iron", "#8a4236", None, None, 1.3, 2.5)
    au("440236435", "Beżowy dom na dwa mieszkania z musztardowymi polami, ul. Wrzosowa 27",
       "a long block of three storeys for two families, beige roughcast on a wine-brown foot: four windows in a row on every floor with mustard panels between them, two balconies with geraniums over the brown garage doors, slits of attic windows, a flat brown eave; climbing roses "
       "spill over the red iron fence.", [22.9635113, 53.8513075], 12.5, 11.4, colors(dune, "#7a4a3e", WHITE, wine27, chimney="#8a7a6c"), 8.55, [hipped((0, 12.5, 0, 11.4), 8.55, 10.4, "#7a4a3e", dune)], b, party=False, chimneys=[(6.2, 7.0, 11.8)], outer=[(4.7, .7, 5.0, 1.6), (4.7, .7, 7.3, .6), (8.6, .8, 2.6, 1.2)], rear=[(2.0, 1.4, 5.5, 1.3), (6.2, 1.4, 5.5, 1.3), (10.4, 1.4, 5.5, 1.3), (2.0, 1.4, 2.5, 1.3), (10.4, 1.4, 2.5, 1.3)],
       facades=dict(left=holes((4.0, 1.0, 5.5, 1.3), (7.4, 1.0, 5.5, 1.3), (7.4, 1.0, 2.5, 1.3))), seen="the front and the right side", over=.3)
    # 29
    apple, ash29, taupe29, vani, coco = "#7fc86a", "#a5a2a0", "#a8927e", "#dcd6b4", "#5a4434"
    b = [body([(0, 2.9), (9.1, 2.9), (9.1, 3.3), (5.2, 8.75), (0, 4.6)], .55, 1.2, apple), slab(6.2, 9.1, .5, .55, 0, 2.93, apple), slab(0, 6.2, .5, .55, 0, 2.77, ash29), slab(6.15, 6.4, -.45, .55, 0, 2.85, apple)] + [pitch(-.2, 4.55, 5.2, 8.95, -1.15, 4.0, vani), pitch(5.2, 8.95, 9.9, 3.0, -1.15, 4.0, vani)]
    b += [pitch(-.2, 4.62, 5.2, 9.02, -1.15, 4.2, "#6a625a"), pitch(5.2, 9.02, 9.9, 3.07, -1.15, 4.2, "#6a625a"), pitch(-.2, 4.42, 5.2, 8.82, -1.2, -1.15, vani, .3), pitch(5.2, 8.82, 9.9, 2.87, -1.2, -1.15, vani, .3), body([(4.2, 7.75), (6.0, 7.75), (5.2, 8.7)], -.9, -.86, "#8a7a6c", pattern="timber")]
    b += [slab(t - .05, t + .05, -.95, .5, y, y + .12, coco) for t, y in ((1.6, 5.7), (3.4, 7.2), (7.0, 6.5), (8.2, 4.7))] + windows([(2.05, 1.3, 3.5, 5.35, 2), (4.0, .8, 3.0, 5.3, 1), (1.6, 1.5, 1.2, 2.4, 3), (7.2, 1.3, 1.1, 2.4, 2)], WHITE, .5) + [slab(3.4, 4.4, .42, .5, .4, 2.5, "#5a3428"), slab(3.75, 4.05, .38, .42, .9, 2.2, "#c5cdd0")]
    b += deck(-.1, 6.3, 2.95, -.5, .55, "iron", "#1f2a26", "#d9d8c8", 1.0) + pots(5.0, 6.2, -.3, .5, 3) + [shrub(.3 + .9 * k, -1.2, .8, .6, "#6a8a44", "#c83a3c") for k in range(9)] + [shrub(11.4, -1.2, 3.6, 4.4, "#4f6f2c", "#5f8034"), shrub(14.2, -1.0, 3.6, 4.6, "#4f6f2c", "#5f8034")]
    b += lane((1.8, -4.4), (13.0, -5.6), "pales", "#3f322e", None, None, 1.25, 2.4)
    au("440237569", "Zielony dom pod wysuniętym szczytem, ul. Wrzosowa 29",
       "a brown-beige house wearing a second front: a steep gable with cream boarded undersides and brown brackets leans out over the street, and everything under it is painted apple green above and grey below, with a balcony of black iron, a brown door and a border of red "
       "begonias.", [22.9632631, 53.8513674], 9.1, 13.3, colors(taupe29, "#7d766a", WHITE, "#8a7a6c", chimney="#7a4438"), 6.95, [par(0, 9.1, .55, 9.4, 6.95, 9.9, "#7d766a", taupe29, (.25, .9)), gable([2.2, 7.6, 7.0, 13.3], 9.0, 6.6, "#7d766a", taupe29)], b, party=False, low=[(-.5, 9.6, -.5, .55, .05), (-.5, 2.2, 9.42, 13.8, .05), (7.62, 9.6, 9.42, 13.8, .05)],
       chimneys=[(2.0, 3.6, 10.8)], outer=[(4.0, 1.0, 1.4, 1.3), (6.6, 1.0, 4.4, 1.3)], rear=[(3.6, 1.2, 4.0, 1.3), (6.0, 1.2, 4.0, 1.3)], facades=dict(left=holes((9.4, .8, 4.0, 1.2), (9.2, .8, 1.4, 1.1), (5.6, .8, 1.4, 1.1))), seen="the front and the left side", over=.4)


def wrzosowa_west(street):
    """Wrzosowa from number 26 to its last houses: pairs of cubes built to one plan, and what stands between them."""
    au = street("ulica Wrzosowa")
    attic = lambda *at, frame=WHITE: windows([(t, w_, y0, y1, 1) for t, w_, y0, y1 in at], frame)  # noqa: E731
    # 26
    cream26, groove, rust26, smoke = "#e4dccc", "#c9c0ae", "#8a4a2c", "#3a3230"
    b = windows([(2.2, 2.0, 3.4, 4.8, 2), (6.2, 1.9, 3.4, 4.8, 2)], rust26) + [slab(-.0, 8.12, -.015, 0, y, y + .04, groove) for y in (1.2, 1.9, 2.6, 3.2, 4.95)] + [slab(-.25, 8.35, -.3, 3.0, 5.15, 5.35, cream26)] + [slab(0, 8.1, -.22, -.18, 5.6 + .22 * k, 5.65 + .22 * k, smoke) for k in range(4)] + [slab(t, t + .16, -.25, -.09, 5.35, 7.9, smoke) for t in (-.1, 2.6, 5.4, 8.0)]
    b += [slab(8.13, 8.17, -.2, 3.0, 5.6 + .22 * k, 5.65 + .22 * k, smoke) for k in range(4)] + [slab(-.07, -.03, -.2, 3.0, 5.6 + .22 * k, 5.65 + .22 * k, smoke) for k in range(4)] + windows([(2.4, 1.8, 5.9, 7.4, 2), (5.8, 2.2, 5.4, 7.5, 3)], rust26, 3.0) + [slab(-.4, 8.5, -.4, 3.2, 8.0, 8.1, "#7a5040")]
    b += [*dish(1.6, -.3, 6.3, .38, color="#d9dada"), dict(shape="loft", axis="d", rect_m=[-.6, 3.6, -3.0, -1.2], from_m=.5, to_m=2.0, ends_m=[[-.6, 3.6, .5, .6], [-.6, 3.6, 1.9, 2.0]], color="#24345a", top="#2c4478")]
    b += [slab(10.5, 14.4, 3.0, 6.4, 2.3, 2.45, "#7a4438"), slab(10.6, 14.3, 3.1, 6.3, .1, 1.1, "#4d3a32", pattern="timber")] + [slab(t, t + .16, d, d + .16, 0, 2.3, "#4d3a32") for t in (10.6, 14.1) for d in (3.1, 6.1)] + [slab(-3.2 + 1.55 * k, -1.6 + 1.55 * k, -7.2 + .1 * k, -6.0 + .1 * k, 0, 2.3 + .1 * (k % 2), "#6a8f2c", shape="bush", top="#7fa038") for k in range(11)]
    b += lane((-3.6, -8.6), (13.6, -7.2), "iron", "#7a4a40", "#9a5a44", None, 1.4, 6.0, "#3f3a48", wide=.5)
    au("440237210", "Kremowy dom z tarasem pod dachem, ul. Wrzosowa 26",
       "a cream house scored with level grooves: over the front storey an open terrace under the run of the brown hipped roof on dark posts, with thin level bars, brown windows, a pair of solar collectors leaning before the ground floor, a lattice arbour beside it; a hedge "
       "of clipped thujas rises over the fence.", [22.9639839, 53.8514239], 9.1, 12.6, colors(cream26, "#6a463c", rust26, "#bfb5a2", chimney="#7a4a40"), 5.2, [hipped((0, 8.15, 0, 12.6), 8.2, 10.7, "#6a463c", cream26), flat([.2, 8.0, 3.2, 12.4], "#6a463c", 5.25)], b + [slab(0, 8.1, 3.0, 12.5, 5.2, 8.2, cream26)], party=False, low=[(8.12, 9.7, -.5, 7.4, .05)],
       chimneys=[(3.6, 6.4, 11.4)], outer=(), rear=[(2.4, 1.4, 1.8, 1.3), (6.2, 1.4, 1.8, 1.3)], facades=dict(left=holes((9.0, 1.0, 3.4, 1.3, rust26))), seen="the front above the hedge and the right side", over=.55)
    # 30, 32, 34
    block, joint, bronze = "#cfcbc0", "#9d988c", "#4a3a34"
    b = windows([(2.45, 1.6, 6.5, 8.0, 2), (2.4, 1.5, 3.7, 5.2, 2), (2.2, 1.4, 1.1, 2.4, 2), (5.3, 1.0, 6.7, 8.0, 1), (5.7, 1.7, 3.9, 5.2, 2)], bronze) + [slab(6.0, 6.7, -.07, 0, 5.75, 8.0, "#6d4a3c")] + attic((4.2, 1.0, 8.7, 9.1), frame=bronze)
    b += [slab(1.4, 7.8, -.9, 0, 5.45, 5.63, "#6d5a50"), slab(1.4, 4.9, -.8, 0, 3.55, 3.72, "#a59f92"), slab(1.4, 4.9, -.8, 0, 2.75, 2.92, "#a59f92")] + [slab(-.12, .0, -.12, 0, 0, 9.0, "#4d8a7a")] + [slab(1.5, 1.6, -.8, -.7, 3.72, 5.45, "#7a6a58"), slab(4.7, 4.8, -.8, -.7, 3.72, 5.45, "#7a6a58")]
    b += [shrub(6.4, -3.2, 4.0, 4.6, "#6d8a3c", "#7f9a48")] + [shrub(t, d, w_, y, "#7f9a48", "#94aa58", z) for t, d, w_, y, z in ((8.4, -4.6, 5.0, 5.0, 3.4), (11.0, -3.8, 4.4, 4.6, 2.2), (6.6, -5.4, 3.4, 3.6, 1.6), (9.4, -6.0, 3.8, 4.0, .6), (10.2, -4.4, 3.4, 3.4, 5.6))] + posts((9.2,), -4.8, 4.4, "#6d5a48", .4)
    half(au, "440236669", "Nieotynkowany dom z białych bloczków, ul. Wrzosowa 30", "the left half of a pair left unfinished: bare white silicate blocks with their joints showing, brown windows, balcony slabs without rails, a door upstairs that opens on nothing safe, green gutters; tall "
         "grass runs up to the wall and a willow covers the other half. The number is taken from the map view.", [22.9634686, 53.8515264], 7.8, 9.0, 9.0, 9.2, 10.7, "left", colors(block, "#6d5a50", bronze, joint, chimney="#b5b0a4"), "#6d5a50", b, walls="brick",
         side_=[(3.0, .9, 6.9, 1.0, bronze), (3.4, .9, 3.4, 2.0, bronze), (3.4, .8, .8, 1.3, "#7a6a4a")], chimneys=[(2.4, 4.6, 11.4)], rear=[(2.4, 1.4, 6.5, 1.4), (5.6, 1.4, 6.5, 1.4), (2.4, 1.4, 3.7, 1.4)], seen="the front and the left side")
    white32, ocher32, oak32, wine32 = "#e6e2d8", "#d0ac52", "#8a5034", "#7a4038"
    b = windows([(6.55, 1.9, 6.6, 8.1, 2), (6.6, 1.4, 3.6, 5.0, 2), (6.6, 1.4, 1.0, 2.0, 2)], WHITE, 2.0) + attic((6.1, .9, 8.8, 9.3), (2.4, .9, 8.6, 9.1), frame="#4a4a48") + [slab(0, 4.1, 1.35, 1.4, 5.7, 7.8, ocher32)] + windows([(2.0, 2.4, 5.9, 7.6, 3)], oak32, 1.35) + windows([(2.0, 2.4, 2.8, 4.8, 3)], WHITE)
    b += [slab(0, 4.12, -.3, 1.4, 5.5, 5.7, white32), sheet(0, 4.3, -.7, 1.4, 7.7, 8.1, wine32, over=.05), slab(4.0, 4.115, .015, 1.4, 5.7, 7.82, white32)] + [slab(.05, 4.1, -.24, -.2, 5.85 + .26 * k, 6.05 + .26 * k, oak32) for k in range(4)] + [*dish(4.45, -.1, 3.95, .36)]
    b += [slab(4.2, 6.0, 1.0, 2.0, 0, 1.0, "#a55a44"), slab(4.7, 5.6, 1.94, 2.0, 1.0, 3.1, "#6d4a3a")] + steps(4.7, 5.8, 1.0, 4, 1.0, "#a59f94")
    b += [x for t, w_, y in ((-2.6, 3.6, 5.8), (.4, 4.2, 7.6), (2.8, 3.0, 6.0)) for x in [shrub(t, -2.6, w_, y - 1.2, "#8aa03c", "#9ab04c", 1.2), shrub(t - .6, -3.2, w_ * .7, y * .7, "#7f9638", "#94aa48", .3)]] + [shrub(6.8, -2.0, 3.2, 3.8, "#6a9a34", "#7aa83e")] + lane((-2.6, -5.7), (7.6, -4.2), "iron", "#3a3a3c", "#8a8a8c", ("#8a8a8c", .35), 1.5, 2.5, wide=.35) + lane((8.6, -4.0), (13.6, -3.2), "iron", "#3a3a3c", "#8a8a8c", None, 1.5, 5)
    half(au, "440237415", "Biały dom z ochrową loggią za płaczącą wierzbą, ul. Wrzosowa 32", "the right half of a pair: white, the outer bay standing back with plain windows, the inner one with a balcony of brown level boards before an ochre wall under a little roof; a weeping willow and a robinia hide most of it, "
         "iron panels between grey stone piers.", [22.9631940, 53.8516071], 8.8, 14.2, 11.3, 9.85, 12.2, "right", colors(white32, wine32, WHITE, "#a55a44", chimney="#a5503c"), wine32, b, d0=2.0, low=[(-.5, 4.1, -.5, 1.4, 5.5), (4.12, 9.4, -.5, 2.0, .05), (-.5, 7.0, 11.32, 14.8, 7.7), (7.02, 9.4, 11.32, 14.8, .05)],
         side_=[(4.6, 1.0, 6.4, 1.2), (8.6, 1.0, 6.4, 1.2), (8.6, 1.0, 3.6, 1.2)], chimneys=[(4.4, 6.6, 12.9), (1.2, 7.6, 12.8)], rear=[(2.0, 1.4, 4.4, 1.3)], seen="the outer half of the front")
    pearl, ink34, sageg = "#e4e4e2", "#3a4248", "#d5d9cc"
    b = windows([(2.2, 1.9, 6.6, 8.0, 2), (2.2, 1.9, 3.7, 5.1, 2), (2.3, 1.7, 1.1, 2.1, 2)], sageg, 2.0) + attic((3.0, .8, 8.9, 9.4), frame=ink34) + windows([(6.4, 2.4, 5.8, 7.8, 3), (6.4, 2.4, 3.0, 5.0, 3), (6.6, 1.8, 1.0, 2.1, 2)], WHITE)
    b += [slab(3.6, 8.6, -.9, 0, 5.5, 5.68, "#d5d5d2")] + [slab(3.7, 8.6, -.85, -.8, 5.85 + .24 * k, 5.97 + .24 * k, "#c5c9cc") for k in range(4)] + [slab(3.65, 3.7, -.85, 2.0, 5.85 + .24 * k, 5.97 + .24 * k, "#c5c9cc") for k in range(4)] + [slab(3.6, 4.4, 0, 2.0, 5.5, 5.68, "#d5d5d2")] + deck(4.0, 7.6, 2.8, -.9, 0, "iron", "#4a4246", "#d5d5d2", .95) + pots(5.0, 7.4, -.9, 3.4, 4, "#8a4a50")
    b += [slab(-1.9, 0, 3.6, 8.4, 0, 1.3, "#c9c9c6"), pitch(-2.3, 2.6, .05, 3.9, 3.2, 7.4, ink34), slab(-.05, 0, 6.6, 7.6, 1.3, 3.4, "#5a4a44")] + [slab(-1.8, -.2, 3.6 - .3 * (k + 1), 3.6 - .3 * k, -.2, 1.3 * (5 - k) / 6, "#b5b2ac") for k in range(5)] + [slab(-1.86, -1.8, 2.2, 7.2, y, y + .05, "#6d7276") for y in (1.8, 2.2)]
    b += [shrub(1.4, .4, 1.8, 1.6, "#8a9a4a", "#c8a0a8"), shrub(3.6, -1.6, 2.4, 1.2, "#6d9038", "#7fa044")] + [shrub(-3.8 + 1.2 * k, 3.0, 1.2, .8, "#7a9a4a", "#d8c850") for k in range(3)] + lane((-7.6, -7.6), (11.0, -7.0), "pales", "#9aa4ac", None, None, 1.55, 3.4)
    half(au, "440237313", "Biały dom z grafitowym daszkiem nad schodami, ul. Wrzosowa 34", "the left half of the pair with no. 32, insulated and painted white with grey reveals: two balconies with pale level bars and dark iron, sage-coloured frames, and along the side an entrance under a slanting graphite canopy; a long "
         "fence of grey-blue pales.", [22.9630809, 53.8516480], 8.6, 14.2, 11.3, 9.9, 12.2, "left", colors(pearl, ink34, WHITE, "#c9c9c6", chimney="#8a4a3c"), ink34, b, d0=2.0, low=[(-.5, 4.38, -.5, 2.0, .05), (4.4, 9.2, -.5, 2.0, 8.4), (-.5, 1.5, 11.32, 14.8, .05), (1.5, 9.2, 11.32, 14.8, 7.8)],
         side_=[(5.0, 1.0, 6.4, 1.3), (8.6, 1.0, 6.4, 1.3), (3.4, .9, 8.4, .6), (7.4, .9, 4.4, 1.2)], chimneys=[(2.0, 6.4, 12.9), (7.6, 5.4, 12.9)], rear=[(3.0, 1.4, 4.4, 1.3), (6.4, 1.4, 4.4, 1.3)], seen="the front and the left side")
    # 36
    biscuit, silic, bracket = "#d8c8b0", "#d9d5ca", "#7a5038"
    b = windows([(6.2, 2.3, 6.2, 7.75, 3), (6.2, 2.3, 3.6, 5.1, 3), (6.3, 1.4, .6, 2.5, 2)], WHITE) + attic((6.25, 1.1, 8.4, 9.0), frame="#6d5040") + windows([(1.9, 2.2, 5.9, 7.5, 3), (1.9, 2.2, 3.0, 4.9, 3)], WHITE, 1.4)
    b += [slab(4.1, 8.53, -.03, 0, 0, 2.65, silic, pattern="brick"), slab(.3, 4.1, 1.37, 1.4, 0, 2.85, silic, pattern="brick")] + deck(-1.4, 4.1, 5.6, -.2, 1.4, "boards", bracket, "#b5a48e", 1.0) + posts((-1.3,), -.1, 5.5, bracket, .12) + [*dish(4.05, -.42, 5.35, .38), *dish(2.75, 1.0, 8.2, .38)]
    b += [on(side(8.5, 10.5), 0, 10.5, 0, 9.5, silic, out=.02, pattern="brick")] + thujas(9.4, 11.4, -2.4, 6.4, 1, ("#5a8f2c",), 1.9) + thujas(10.4, 11.8, 2.4, 5.0, 1, ("#5a8f2c",), 1.4) + [shrub(-4.0, -4.0, 3.6, 2.4, "#5f8a34", "#6f9a3e")] + lane((-2.8, -5.1), (8.4, -5.1), "mesh", "#6d7072", None, ("#b5b0a4", .15), 1.4, 3.6) + lane((8.4, -5.1), (15.4, -4.7), "pales", "#8a98a4", None, None, 1.6, 2.6)
    b += [slab(-1.2 + .5 * k, -.75 + .5 * k, 6.0, 7.4, 0, 1.5, ("#b5713c", "#c5834c")[k % 2]) for k in range(3)]
    au("440237555", "Kremowy dom na białych bloczkach z drewnianym balkonem, ul. Wrzosowa 36",
       "a tall biscuit-coloured house whose render stops at the first floor and leaves a foot of bare white blocks, the side wall bare too: a forward bay with white windows of three lights, a slit of attic window, beside it a balcony of brown boards that runs on past the corner on a post; "
       "two satellite dishes, bright green thujas, mesh and grey-blue pales.", [22.9627395, 53.8517311], 8.5, 12.6, colors(biscuit, "#7a4a3a", WHITE, silic, chimney="#8a5a4a"), 9.6, [hipped((.3, 8.5, 1.4, 10.5), 9.6, 11.2, "#7a4a3a", biscuit), flat([4.2, 8.4, .1, 3.0], "#7a4a3a", 9.65)], b, party=False, low=[(-.8, 4.08, -.5, 1.42, .05), (4.52, 9, 10.52, 13.2, .05), (-.5, 4.5, 10.52, 13.2, 8.2)],
       chimneys=[(4.0, 7.0, 11.9)], outer=(), rear=[(6.4, 1.4, 6.2, 1.3), (6.4, 1.4, 3.6, 1.3)], facades=dict(left=holes((8.6, 1.0, 6.2, 1.2), (8.6, 1.0, 3.6, 1.2))), seen="the front and a slant of the right side", over=.15)
    # 33: the new house
    fogw, taupe33, carbon = "#d5d5d2", "#8d857c", "#2f3236"
    b = [body([(0, 6.3), (8.0, 6.3), (8.0, 10.95), (0, 8.85)], 2.25, 11.6, taupe33), body([(8.0, 6.3), (13.8, 6.3), (13.8, 7.5), (8.0, 9.55)], 2.8, 15.4, fogw), pitch(-1.6, 8.5, 8.35, 11.1, 1.4, 12.2, carbon, .2), pitch(7.95, 9.65, 15.0, 7.15, 2.1, 15.9, carbon, .2), slab(7.95, 8.3, 1.4, 12.2, 9.7, 11.2, taupe33)]
    b += [slab(0, 7.98, 2.22, 2.25, 0, 6.25, fogw), slab(-.03, 0, 2.25, 11.5, 0, 6.25, fogw)] + windows([(2.55, 2.1, 7.0, 8.4, 2), (6.5, 1.0, 7.4, 8.4, 1), (2.55, 2.1, 4.1, 5.5, 2), (6.5, .9, 4.4, 5.5, 1), (2.55, 2.1, 1.1, 2.6, 2), (6.5, .9, 1.4, 2.6, 1)], carbon, 2.22) + windows([(8.75, .9, 5.4, 6.8, 1), (11.3, 1.9, 5.4, 6.8, 2), (12.3, .7, 2.6, 4.0, 1)], carbon, 2.8)
    b += [slab(12.0, 13.83, 2.77, 2.8, 0, 4.0, taupe33), slab(8.02, 12.0, 2.77, 2.8, 0, 4.0, "#a59c90"), slab(7.6, 13.0, .4, 2.8, 4.0, 4.22, carbon), slab(8.9, 11.0, 2.68, 2.77, .75, 3.15, carbon), slab(9.9, 10.0, 2.64, 2.68, .75, 3.15, "#8a8d90"), slab(8.0, 12.6, .6, 2.8, 0, .72, "#8a857e")] + [slab(8.6, 11.0, .6 - .3 * (k + 1), .6 - .3 * k, -.2, .72 * (3 - k) / 4, "#8a857e") for k in range(3)] + rail(11.1, 12.6, .7, .72, .95, carbon, .15) + rail(8.0, 8.6, .7, .72, .95, carbon, .15)
    b += [shrub(.6, .8, 1.4, 1.3, "#6d8a4a")] + lane((-4.6, -3.8), (15.4, -3.3), "iron", "#26282a", "#7a5a4c", ("#7a5a4c", .3), 1.35, 3.4, "#5a4a44") + lane((-10.0, -3.9), (-4.6, -3.8), "iron", "#26282a", None, None, 1.4, 2.7)
    au("440236241", "Dom pod dwiema mijającymi się połaciami, ul. Wrzosowa 33",
       "a new house of two tall parts under two graphite slopes that rise towards each other and miss: pale grey below, a taupe band across the attic of the left part, white and taupe at the right, small dark windows set in strict columns, a wide dark door on a raised porch under a "
       "thin canopy; black iron between brown brick piers.", [22.9626321, 53.8515158], 13.8, 15.5, colors(fogw, carbon, carbon, "#a59c90", chimney="#8a857e"), 6.3, [flat([.3, 13.5, 3.2, 11.2], carbon, 6.35)], b, party=False, low=[(-.5, 8.0, -.5, 2.25, .05), (8.0, 14.4, -.5, 2.8, .05), (-.5, 7.2, 11.72, 16, .05)], chimneys=[(9.4, 8.6, 10.6)], outer=(),
       rear=[(9.6, 1.4, 2.0, 1.4), (12.0, 1.4, 2.0, 1.4)], facades=dict(left=holes((4.0, 1.4, 1.2, 1.4, carbon), (7.4, 1.4, 1.2, 1.4, carbon), (4.0, 1.4, 4.1, 1.4, carbon))), over=.05)
    # 38 and 40
    b = windows([(2.0, 1.9, 6.0, 7.6, 2), (5.8, 2.3, 5.7, 7.7, 3), (2.0, 1.9, 3.1, 4.6, 2), (5.8, 2.0, 3.0, 4.8, 2), (2.0, 1.6, 1.2, 2.2, 2)], WHITE) + attic((3.9, 1.0, 8.4, 8.9), frame="#5a4a40") + [slab(3.2, 9.3, -1.1, 0, 5.3, 5.5, "#8a6a50")] + [slab(3.25, 9.3, -1.05, -1.0, 5.6 + .27 * k, 5.78 + .27 * k, "#b08a60") for k in range(4)] + [slab(9.22, 9.27, -1.0, 1.6, 5.6 + .27 * k, 5.78 + .27 * k, "#b08a60") for k in range(4)] + posts((3.3, 9.1), -1.05, 5.4, "#7a5a44", .12)
    b += [slab(8.2, 9.3, 0, 1.6, 5.3, 5.5, "#8a6a50"), slab(9.0, 9.5, 1.9, 2.4, 5.5, 9.2, "#a86a50", pattern="brick"), *dish(3.8, -.25, 7.75, .42)] + [shrub(t, -2.2, w_, y, "#4f7a34", "#6a944a") for t, w_, y in ((1.6, 3.2, 4.0), (4.2, 4.0, 4.8), (7.2, 3.4, 4.4), (9.4, 2.0, 3.0))] + spruce(13.4, -1.6, 4.6, 9.6, "#5a7a4a") + lane((-1.0, -3.9), (8.0, -4.7), "iron", "#2a2c2e", None, ("#c5c0b4", .15), 1.4, 2.2) + lane((8.0, -4.7), (15.4, -5.2), "iron", "#2a2c2e", None, None, 1.5, 2.4)
    half(au, "440236300", "Dom z białych bloczków z balkonem z surowych desek, ul. Wrzosowa 38", "the right half of a pair, its white silicate blocks never rendered: white windows, a balcony of raw boards on timber posts that runs past the corner to an outside chimney, a satellite dish; a big lilac hides the ground floor behind black iron.",
         [22.9625039, 53.8517814], 9.7, 14.0, 10.0, 9.4, 11.6, "right", colors("#dcd8cd", "#5a4a40", WHITE, "#c5c0b4", chimney="#a8a294"), "#5a4a40", b, wide=8.2, walls="brick", low=[(8.22, 10.2, -.5, 5.4, .05), (8.22, 10.2, 5.4, 10.0, 5.0), (8.22, 10.2, 10.0, 14.6, .05), (-.5, 8.2, 10.02, 14.6, 9.0)], side_=[(3.0, 1.0, 6.2, 1.2), (3.0, 1.0, 3.2, 1.2)],
         chimneys=[(5.4, 5.2, 12.2)], rear=[(3.0, 1.4, 6.0, 1.4), (5.6, 1.4, 6.0, 1.4)], seen="the front over the lilac", over=.6)
    pist40, sand40 = "#c9d6a8", "#8a6050"
    b = windows([(4.1, 2.1, 6.2, 7.7, 3), (7.75, 1.8, 6.2, 7.7, 2), (3.9, 1.9, 3.6, 5.0, 2), (7.6, 2.1, 3.3, 5.1, 3), (7.75, 2.0, 1.2, 2.4, 3), (3.4, 1.0, 1.6, 2.4, 1)], WHITE) + attic((4.0, 1.1, 8.5, 8.9), (7.7, 1.1, 8.5, 8.9), frame="#5a4a40") + [slab(1.47, 9.6, -.03, 0, 0, 2.55, pist40)]
    b += deck(.4, 6.0, 5.5, -1.1, 0, "iron", "#a5705a", "#d9cdb8", 1.0) + deck(4.0, 9.0, 2.75, -1.0, 0, "iron", "#a5705a", "#d9cdb8", 1.0) + [slab(9.42, 9.56, -.14, 0, 0, 9.2, "#6d4a40")] + [slab(-1.4 + 1.7 * k, .6 + 1.7 * k, -2.6, -1.2, 0, 1.6 + .2 * (k % 2), "#7a4238", shape="bush", top="#8f5244") for k in range(4)] + [shrub(5.2, -1.6, 2.2, 1.7, "#6f9040"), shrub(8.0, -1.8, 2.0, 1.6, "#6f9040", "#b8a848")]
    b += [slab(.2, 1.5, 5.6, 7.6, 0, 1.3, "#a5583f", pattern="brick")] + [slab(.2, 1.45, 5.6 - .3 * (k + 1), 5.6 - .3 * k, -.2, 1.3 * (6 - k) / 7, "#a5583f") for k in range(6)] + lane((-2.0, -3.0), (9.6, -3.5), "iron", "#7a4438", None, None, 1.4, 2.6)
    half(au, "440236253", "Biały dom na pistacjowym parterze, ul. Wrzosowa 40", "the left half of the pair with no. 38: white over a pistachio ground floor, two balconies of brown-red iron set one to the left and one to the right, white windows, slits of attic windows; a hedge of barberry behind brown iron.", [22.9623803, 53.8518250], 9.6, 14.0, 10.0, 9.4, 11.6,
         "left", colors("#e6e3da", "#6a4a40", WHITE, "#b5c094", chimney="#a5604a"), "#6a4a40", b, wide=8.1, t0=1.5, ground=(2.5, pist40), low=[(-.5, 1.48, -.5, 5.4, .05), (-.5, 1.48, 5.4, 10.0, 3.2), (-.5, 1.48, 10.0, 14.6, .05), (1.4, 7.3, 10.02, 14.6, 8.6), (7.3, 10.2, 10.02, 14.6, .05)], side_=(), chimneys=[(6.4, 5.2, 12.2)], rear=[(3.0, 1.4, 6.0, 1.4), (6.4, 1.4, 6.0, 1.4)], over=.6)
    # 35, 37 and 39
    b = windows([(1.95, 1.7, 1.5, 2.8, 3)], "#6d4a3a", 3.5) + [shrub(5.4, 1.2, 4.2, 5.2, "#5a4038", "#6d8a3c"), shrub(3.4, .6, 2.6, 3.0, "#5f8038"), shrub(-1.4, .4, 2.6, 2.2, "#6a8a44"), shrub(8.8, .8, 2.4, 3.6, "#4a5f3a")] + [shrub(-.6 + 1.0 * k, -1.8, 1.1, .8, "#7a9a44", ("#e08a3c", "#e0b83c", "#d87a90")[k % 3]) for k in range(6)] + lane((-6.0, -2.4), (8.6, -3.0), "mesh", "#6a4036", None, None, 1.4, 2.4)
    au("440237069", "Mały szary dom pod jasną blachą, ul. Wrzosowa 35",
       "a low old house set back in its garden: grey render, one brown window of three lights, a steep roof of pale streaked sheet; plum trees and marigolds hide the rest behind a brown mesh fence.", [22.9622634, 53.8516320], 8.1, 12.1, colors("#bdb8ac", "#a8a49a", "#6d4a3a", "#9a948a", chimney="#8a6a58"), 3.9, [par(0, 8.1, 3.5, 12.0, 3.9, 6.6, "#a8a49a", "#bdb8ac", (.3, .3))], b, party=False,
       low=[(-.5, 6.1, -.5, 3.5, .05), (6.12, 8.6, -.5, 3.5, 2.8)], chimneys=[(4.6, 7.4, 7.5)], outer=[(6.0, 1.0, 1.5, 1.2)], rear=[(2.0, 1.2, 1.5, 1.2), (5.6, 1.2, 1.5, 1.2)], facades=dict(left=holes((5.0, 1.0, 1.5, 1.2))), seen="the left half of the front between the trees", over=.3)
    butter, tar37, brace = "#dfd3a8", "#6d453c", "#4a302a"
    b = [slab(0, 4.8, .0, 2.0, 0, 1.6, butter), slab(0, 4.8, -.05, 2.0, 1.6, 1.75, "#a59a88")] + posts((.05, 2.3, 4.5), 0, 4.3, brace, .18, 1.75) + [slab(t0, t1, .02, .1, 1.95 + .3 * k, 2.1 + .3 * k, brace) for t0, t1 in ((.2, 1.5), (3.3, 4.5)) for k in range(3)] + [slab(0, 4.8, .0, .16, 4.2, 4.4, brace)] + [face(((0, .05), (10, .05)), [(t, 3.5), (t + .1, 3.5), (t + s * .7 + .1, 4.2), (t + s * .7, 4.2)] if s > 0 else [(t, 3.5), (t + .1, 3.5), (t - .6, 4.2), (t - .7, 4.2)], brace, out=.05) for t, s in ((.2, 1), (2.2, -1), (2.45, 1), (4.4, -1))]
    b += windows([(1.5, .9, 3.0, 3.8, 1), (7.4, 1.6, 3.2, 4.6, 2)], WHITE, 2.0) + [slab(2.9, 3.8, 1.92, 2.0, 1.75, 3.9, "#5a3a30"), dict(shape="loft", axis="d", rect_m=[-.4, 5.0, -.5, 2.3], from_m=4.2, to_m=6.0, ends_m=[[-.4, 5.0, 4.2, 4.33], [-.4, 5.0, 5.78, 5.91]], color=tar37, top=tar37)] + gate(7.2, 2.3, 2.3, "#5a3a30", d=2.0) + pots(.4, 1.4, -.1, 2.5, 2) + pots(3.4, 4.4, -.1, 2.5, 2)
    glass_ = lambda t, d, c="#5d6d7a": dict(shape="loft", axis="d", rect_m=[t - .5, t + .5, d, d + 1.1], from_m=5.0, to_m=9.0, ends_m=[[t - .5, t + .5, 5.35 + .76 * (x - 1.9) + .16, 5.35 + .76 * (x - 1.9) + .25] for x in (d, d + 1.1)], color="#4a4240", top=c)  # noqa: E731
    b += [glass_(3.4, 4.0), glass_(5.6, 4.0), glass_(7.8, 4.0)] + [slab(2.4 - .3 * (k_ + 1), 2.4 - .3 * k_, -1.1, -.05, -.2, 1.65 * (6 - k_) / 7, "#a59a88") for k_ in range(6)] + [slab(5.2, 9.6, -3.0, -.4, -.05, .02, "#a56a58")] + [slab(9.62, 9.86, -3.4, 1.8, 0, .8, "#a5563c")] + [shrub(1.4, -1.8, 2.8, 1.8, "#4f7a34", "#6a9444"), shrub(4.6, -1.6, 1.8, 1.4, "#6a9444", "#d8a0a8")] + lane((-3.4, -2.6), (4.8, -2.9), "pales", "#7a4c3a", None, None, 1.15, 2.4)
    au("440236943", "Kremowy dom z werandą na drewnianych słupach, ul. Wrzosowa 37",
       "the left half of a low pair: pale butter render under one long slope of brown tile-sheet with three roof windows, which runs out at the left over a veranda on dark braced posts with boxes of pelargoniums; a white window over a garage at the right, a low brick wall along the drive.", [22.9620931, 53.8516733], 9.4, 11.0,
       colors(butter, tar37, WHITE, "#c5b58c", chimney="#a5563c"), 5.3, [par(0, 9.4, 1.95, 10.9, 5.3, 8.75, tar37, butter, (.35, 0))], b, party=True, mirror=False, low=[(-.5, 4.82, -.5, 2.0, .05), (4.82, 10, -.5, 1.95, .05)], chimneys=[(2.4, 6.0, 9.6), (8.0, 7.0, 9.5)], outer=(), rear=[(2.6, 1.4, 1.6, 1.4), (6.6, 1.4, 1.6, 1.4)],
       facades=dict(left=holes((7.4, 1.2, 2.0, 1.3), (5.0, 1.2, 5.6, 1.2), (3.6, .8, .6, .8))), seen="the front and the left side", over=.45)
    snow39, tin39, wine39 = "#e2dccc", "#8d9aa6", "#6d3a34"
    b = windows([(2.0, 1.4, 3.3, 4.5, 2)], WHITE) + gate(2.1, 2.5, 2.3, "#5a3a30") + [slab(.4, 3.8, -.6, 0, 2.6, 2.75, "#5a4440"), slab(5.4, 6.8, -.05, 0, 1.0, 4.2, wine39, pattern="timber_upright"), sheet(5.2, 7.0, -1.4, 0, 4.3, 4.9, wine39, over=.08)] + steps(5.6, 6.7, 1.0, 5, 0, "#a59a88") + windows([(8.0, 1.2, 3.3, 4.5, 2)], WHITE)
    b += [dict(shape="loft", axis="d", rect_m=[1.7, 2.7, 1.6, 2.7], from_m=6.0, to_m=8.0, ends_m=[[1.7, 2.7, y, y + .1] for y in (6.72, 7.6)], color="#4a4a4c", top="#5d6d7a")] + thujas(3.4, 5.4, -3.0, 6.6, 3, ("#4a6a30", "#55783a"), 1.2) + thujas(6.8, 8.6, -3.2, 4.8, 2, ("#4a6a30", "#55783a"), 1.2) + [slab(8.4 + 1.7 * i, 10.4 + 1.7 * i, -3.8, -2.0, 0, 2.6, "#5a7f38", shape="bush", top="#6d9044") for i in range(3)] + [slab(-.1, .15, -4.4, 0, 0, .8, "#a5563c")] + lane((5.4, -4.0), (6.8, -4.1), "iron", "#2f2d2e", None, None, 1.4, 1.4)
    au("440236490", "Kremowobiały dom pod srebrną blachą na rogu, ul. Wrzosowa 39",
       "the right half of the pair with no. 37, under the same slope laid in blue-silver ribbed sheet: a window over the garage at the left, a wine-red boarded porch squeezed between tall thujas at the right, a thick hedge turning the corner to aleja Jana Pawła II.", [22.9619500, 53.8516884], 9.3, 8.8, colors(snow39, tin39, WHITE, "#c5bca8", chimney="#8a8a88"), 5.5,
       [par(0, 9.3, 0, 8.8, 5.5, 8.8, tin39, snow39, (0, .5))], b, party=True, mirror=False, chimneys=[(1.0, 4.0, 9.7)], outer=[(3.0, 1.2, 3.0, 1.3), (6.0, 1.2, 3.0, 1.3), (4.4, 1.2, 6.0, 1.2)], rear=[(2.6, 1.4, 2.6, 1.4), (6.6, 1.4, 2.6, 1.4)], seen="the front, its right half behind thujas", over=.45)
    # 42 and 44
    straw44, frame44, graph44, celery, mahog, brk42 = "#e2d3a8", "#eeece4", "#46525a", "#bfd29a", "#8a3f2c", "#b5633f"

    def framed(d, wall, bar, frame):
        """The upper floor held in a white frame with a pier in the middle, over two loggias."""
        return [slab(.0, 8.05, d - .75, d, 8.25, 8.45, frame), slab(0, .3, d - .75, d, 5.4, 8.3, frame), slab(7.75, 8.05, d - .75, d, 5.4, 8.3, frame), slab(3.75, 4.3, d - .75, d, 5.4, 8.3, frame), slab(0, 8.05, d - .8, d, 5.25, 5.45, frame)] + rail(.3, 3.75, d - .7, 5.45, .95, bar, .16) + rail(4.3, 7.75, d - .7, 5.45, .95, bar, .16)

    b = framed(3.5, straw44, "#c9b894", frame44) + windows([(2.2, 1.6, 5.7, 7.5, 2), (5.8, 2.0, 5.6, 7.5, 3), (2.1, 1.7, 3.3, 4.7, 2), (5.8, 2.2, 2.9, 4.8, 3), (1.6, 1.2, 1.2, 2.2, 2)], WHITE, 3.5) + [slab(t - .6, t + .6, 3.44, 3.5, 8.75, 9.1, "#5a4a40") for t in (2.2, 5.8)]
    b += [slab(3.4, 8.0, 2.6, 3.5, 2.5, 2.7, frame44)] + rail(3.5, 8.0, 2.66, 2.7, .95, "#c9b894", .16) + [slab(0, 4.0, 3.46, 3.5, 2.6, 5.2, "#eae6da")] + thujas(3.2, 8.0, -1.6, 4.4, 3, ("#5a8f2c", "#669a34"), 1.7) + thujas(-3.6, -1.2, -3.6, 4.6, 1, ("#5a8f2c",), 2.0) + thujas(-9.0, -5.6, -3.0, 5.0, 2, ("#5a8f2c", "#669a34"), 2.0) + lane((-6.5, -6.6), (6.6, -5.6), "rays", "#8a4a3c", None, None, 1.45, 2.9)
    half(au, "440237235", "Kremowy dom z loggiami w białej ramie, ul. Wrzosowa 44", "the left half of a pair built to a design found nowhere else in the street: the upper floor is one wide white frame with a pier in the middle and two loggias behind curled cream iron; warm cream walls, a graphite roof, tall bright thujas and a fence of brown iron "
         "sunbursts; the pines of the forest park begin across the road.", [22.9620394, 53.8519109], 8.1, 12.5, 12.4, 9.45, 11.7, "left", colors(straw44, graph44, WHITE, "#d9d0b8", chimney="#5a5f64"), graph44, b, d0=3.5, low=[(-.5, 3.98, -.5, 3.5, .05), (4.0, 8.7, -.5, 3.5, 2.45)], side_=[(6.6, 1.0, 5.8, 1.2), (9.6, 1.0, 5.8, 1.2), (6.6, 1.0, 3.2, 1.2)],
         chimneys=[(6.8, 7.0, 12.4)], rear=[(2.4, 1.4, 5.8, 1.3), (5.8, 1.4, 5.8, 1.3), (2.4, 1.4, 3.0, 1.3)], over=.5)
    b = framed(4.1, celery, "#c5ccb4", frame44) + windows([(2.0, 1.9, 5.7, 7.6, 2), (5.8, 1.9, 5.7, 7.6, 2)], WHITE, 4.1) + windows([(2.0, 1.9, 2.75, 5.0, 3), (5.8, 1.9, 2.75, 5.0, 3)], mahog, 4.1) + [slab(t - .6, t + .6, 4.04, 4.1, 8.75, 9.1, "#5a4a40") for t in (2.0, 5.8)]
    b += [slab(0, 8.3, -.2, 4.1, 2.5, 2.7, "#d9d9d4"), slab(.1, 8.02, -.03, 0, 0, 2.5, brk42, pattern="brick"), slab(8.0, 8.04, 0, 4.1, 0, 2.5, brk42, pattern="brick")] + rail(.1, 8.2, -.1, 2.7, .95, "#d5dad5", .16) + [slab(8.18, 8.22, -.1, 4.0, y, y + .05, "#d5dad5") for y in (2.95, 3.6)] + [slab(8.19, 8.21, -.1 + .2 * i, -.08 + .2 * i, 2.7, 3.65, "#d5dad5") for i in range(20)]
    b += windows([(2.6, 1.6, 1.0, 2.2, 2), (5.6, 1.0, 1.0, 2.2, 1)], "#d5cfc2", -.03) + gate(7.0, 1.7, 2.1, "#7a4a3a", d=-.03) + [dict(rect_m=[.4, 1.8, -1.6, -.4], from_m=0, to_m=2.6, shape="cone", color="#b5b83c"), shrub(4.2, -.9, 2.0, 1.9, "#a5b03c", "#c5c44c"), shrub(5.7, -.5, 1.1, 3.0, "#4f8a30")] + lane((-1.4, -5.5), (9.6, -4.7), "pales", "#8a4f3e", None, ("#b5b0a4", .1), 1.55, 2.6) + lane((9.6, -4.7), (11.2, 2.0), "pales", "#8a4f3e", None, None, 1.4, 2.4)
    half(au, "440237634", "Seledynowy dom z tarasem na ceglastym garażu, ul. Wrzosowa 42", "the right half of the pair with no. 44: the same white frame with two loggias, the walls celery green, mahogany-brown garden doors on the first floor opening on a wide terrace with pale iron, which roofs a forward part faced with orange brick tiles and holding a brown garage; brown "
         "pales, golden conifers.", [22.9621430, 53.8518742], 8.0, 16.0, 12.5, 9.45, 11.7, "right", colors(celery, graph44, WHITE, brk42, chimney="#5a5f64"), graph44, b, d0=4.1, low=[(-.5, 8.5, -.5, 4.1, 2.45), (-.5, 5.6, 12.52, 16.6, 8.6), (5.6, 8.6, 12.52, 16.6, .05)], side_=[(6.4, 1.0, 5.8, 1.2), (9.6, 1.0, 5.8, 1.2), (6.4, 1.0, 3.2, 1.2)], chimneys=[(3.6, 7.0, 12.4)],
         rear=[(2.4, 1.4, 5.8, 1.3), (2.4, 1.4, 3.0, 1.3)], over=.5)
    # 43
    milk43, seam, chest = "#e0d9c4", "#4a525c", "#8a4a38"
    b = windows([(5.6, 1.0, 3.6, 4.7, 1), (7.4, 1.0, 3.4, 4.8, 1)], "#4d4038", 1.7) + [slab(0, 6.1, -.9, 1.7, 1.75, 1.95, "#a5583f"), slab(0, 6.05, -.88, -.82, 2.05, 2.95, chest, pattern="timber")] + posts((.05, 2.0, 4.0, 5.9), -.85, 4.3, chest, .16, 1.95) + [sheet(-.3, 6.3, -1.2, 1.7, 4.3, 5.0, seam, over=.05), slab(1.6, 2.6, 1.64, 1.7, 1.95, 4.1, "#4d4038"), slab(3.4, 4.4, 1.66, 1.7, 2.6, 4.0, "#5a6870")] + gate(2.2, 2.4, 1.7, "#5a4038") + [slab(0, 6.1, -.02, 1.7, 0, 1.75, "#cfc8b4")]
    b += [slab(2.4, 3.4, 4.6, 5.4, 7.2, 10.6, "#3a4048")] + spruce(6.6, -3.6, 3.4, 3.4, "#5a7a3a") + [shrub(5.0, -4.0, 4.4, 2.8, "#5a7a34", "#6a8a40")] + thujas(9.4, 11.2, -2.4, 8.6, 1, ("#5a7038",), 2.6) + thujas(13.4, 16.6, -2.6, 9.6, 2, ("#6a7a3a", "#5a7038"), 3.0) + spruce(-3.6, -2.6, 4.0, 6.4, "#4f6f3a") + spruce(-7.4, -3.0, 5.0, 9.0, "#4a6a44") + lane((-6.0, -8.5), (13.6, -8.4), "iron", "#2f2b2c", None, ("#8a8a8c", .2), 1.5, 2.8)
    au("198905444", "Dom z drewnianą werandą pod grafitowym dachem, ul. Wrzosowa 43",
       "a house set deep among conifers: a steep graphite roof of standing-seam sheet hipped on every side, cream walls, and across the front a raised veranda of red-brown timber under its own low roof; a silver birch behind, black iron along the street.", [22.9613985, 53.8518195], 8.4, 10.0, colors(milk43, seam, "#4d4038", "#cfc8b4", chimney="#3a4048"), 5.2,
       [hipped((0, 8.4, 1.7, 10.0), 5.2, 9.5, seam, milk43)], b, party=False, low=[(-.5, 9, -.5, 1.7, .05)], chimneys=[(5.4, 6.0, 10.4)], outer=[(5.0, 1.2, 3.0, 1.3)], rear=[(2.4, 1.4, 3.0, 1.3), (6.0, 1.4, 3.0, 1.3)], facades=dict(left=holes((5.0, 1.2, 3.0, 1.3))), seen="the front, between the trees", over=.6)
    # 45 and 47
    pebble, rosyf, ebony = "#bdb8b0", "#a5897c", "#2c2826"
    b = windows([(2.4, 2.0, 6.7, 8.0, 3), (2.3, 1.7, 3.8, 5.1, 2), (2.3, 1.5, 1.0, 2.1, 2), (7.4, 2.8, 5.6, 7.7, 4), (7.4, 2.8, 2.9, 5.0, 4)], WHITE, 1.2) + attic((2.2, 1.0, 8.7, 9.1), frame="#8a8a88") + [slab(4.7, 10.03, 1.17, 1.2, 0, 2.5, rosyf)] + gate(7.4, 2.6, 2.1, "#4a4038", d=1.17)
    b += [slab(5.3, 10.1, -.3, 1.2, 5.2, 5.38, "#8a7a70"), slab(5.8, 9.1, -.1, 1.2, 2.55, 2.73, "#8a7a70"), sheet(5.2, 10.3, -.6, 1.2, 7.9, 8.4, ebony, over=.05)] + [slab(5.35, 10.05, -.27, -.22, 5.45, 6.35, ebony, pattern="timber_upright"), slab(10.0, 10.05, -.22, 1.2, 5.45, 6.35, ebony)] + rail(5.85, 9.05, -.04, 2.73, .95, "#4a4446", .15) + posts((5.4, 9.95), -.25, 7.95, ebony, .1, 0)
    b += [slab(10.4, 13.2, 1.6, 7.0, 2.4, 2.52, "#c5c9cc")] + posts((10.5, 13.0), 1.7, 2.4, "#4a3a34", .14) + thujas(-.8, 3.8, -1.2, 5.6, 3, ("#4a5f34", "#526a3a"), 1.6) + lane((-1.0, -1.8), (9.6, -4.0), "iron", "#232326", REDB, (REDB, .2), 1.45, 3.4, "#a5604a", wide=.5) + lane((9.6, -4.0), (14.4, -5.0), "iron", "#232326", REDB, None, 1.5, 4.9, "#a5604a", wide=.5)
    au("198422929", "Szary dom z zadaszonymi balkonami, ul. Wrzosowa 45",
       "a cube of three storeys in grey pebble-dash, its right half carrying two broad balconies one above the other: the upper one closed with black boards under a black canopy on thin posts, the lower with iron bars over a garage in a rose-brown wall; dark junipers, black wrought iron between piers of new red brick, and a carport squeezed in beside the next house.",
       [22.9612017, 53.8519374], 10.0, 9.5, colors(pebble, "#3a3432", WHITE, "#9a9288", chimney="#5a4a44"), 9.35, [hipped((0, 10.0, 1.2, 9.5), 9.35, 11.0, "#3a3432", pebble)], b, party=False, low=[(-.5, 10.5, -.5, 1.2, .05)], chimneys=[(5.6, 5.0, 11.8)], outer=[(5.0, 1.0, 6.7, 1.2), (5.0, 1.0, 3.8, 1.2)], rear=[(3.0, 1.4, 6.7, 1.3), (7.0, 1.4, 6.7, 1.3), (3.0, 1.4, 3.8, 1.3)],
       facades=dict(left=holes((4.6, 1.0, 6.7, 1.2), (4.6, 1.0, 3.8, 1.2))), over=.4)
    b = windows([(2.2, 2.1, 5.5, 7.4, 3), (6.4, 1.4, 6.1, 7.4, 2), (2.1, 2.1, 2.9, 4.8, 3), (6.3, 1.3, 3.5, 4.8, 2), (2.3, 1.6, 1.2, 2.2, 2), (6.35, 1.3, 1.2, 2.2, 2)], WHITE) + attic((2.05, .8, 8.2, 8.6), (6.35, .8, 8.2, 8.6), frame="#5a4a40") + [slab(t - w_ / 2 - .12, t + w_ / 2 + .12, -.035, 0, 1.05, 2.35, "#b5a08a") for t, w_ in ((2.3, 1.6), (6.35, 1.3))]
    b += deck(.4, 6.0, 5.35, -1.2, 0, "iron", "#2c2a2a", "#a59f94", 1.0) + deck(.4, 4.7, 2.65, -1.2, 0, "iron", "#2c2a2a", "#a59f94", 1.0) + [slab(.5, 4.6, -1.08, -1.05, 2.75, 3.55, "#4a4240"), slab(.5, 5.9, -1.08, -1.05, 5.45, 6.2, "#6d6a68")] + pots(1.6, 5.8, -1.15, 6.3, 5, "#c85a6a") + pots(1.4, 3.0, -1.15, 3.6, 2, "#c85a6a")
    b += [slab(8.4, 8.52, -.12, 0, 0, 9.4, "#8a4438"), slab(-.12, .0, -.12, 0, 0, 9.4, "#8a4438")] + [shrub(2.0 + 1.3 * i, -2.6, 1.5, .9, "#5f8a3c", "#7a9a44") for i in range(5)] + lane((.6, -3.5), (9.6, -4.9), "iron", "#2c2a2a", None, ("#a59484", .25), 1.4, 3.0)
    au("198422940", "Szary dom z dwoma balkonami i geranium, ul. Wrzosowa 47",
       "a cube of three storeys, grey pebble-dash over a sand-brown foot, two balconies of black latticed iron at the left with pots of pink geraniums, white windows in one column at the right, slits of attic windows, the edge of a rust-red sheet roof; waved iron along the garden.", [22.9610224, 53.8519910], 8.7, 9.1, colors("#bfbab0", "#8a4438", WHITE, "#a08c7a", chimney="#8a8a84"), 9.55,
       [hipped((0, 8.7, 0, 9.1), 9.55, 11.7, "#8a4438", "#bfbab0")], b, party=False, ground=(2.55, "#a08c7a"), chimneys=[(5.4, 4.4, 12.4)], outer=[(4.4, 1.0, 6.2, 1.2), (4.4, 1.0, 3.5, 1.2)], rear=[(2.4, 1.4, 6.2, 1.3), (6.2, 1.4, 6.2, 1.3), (2.4, 1.4, 3.4, 1.3)], facades=dict(left=holes((4.2, 1.0, 6.2, 1.3), (4.2, 1.0, 3.4, 1.3))), seen="the front and a slant of the left side", over=.3)
    # 49 and 51
    dove49, amber49, steel49 = "#a5a3a3", "#c5a184", "#8a9298"
    b = [slab(t - w_ / 2 - .16, t + w_ / 2 + .16, -.035, 0, y0 - .14, y1 + .14, amber49) for t, w_, y0, y1 in ((2.3, 1.9, 5.7, 7.0), (2.2, 1.9, 3.1, 4.5), (4.6, 1.0, 5.2, 7.2), (2.1, .9, 7.9, 8.3), (6.9, .9, 7.9, 8.3))] + windows([(2.3, 1.9, 5.7, 7.0, 3), (2.2, 1.9, 3.1, 4.5, 3), (7.2, 1.5, 5.7, 7.0, 2), (7.2, 1.5, 3.1, 4.5, 2)], "#4a3a34") + windows([(4.6, 1.0, 5.2, 7.2, 1), (2.1, .9, 7.9, 8.3, 1), (6.9, .9, 7.9, 8.3, 1)], "#4a3a34")
    b += deck(3.7, 5.9, 5.05, -.9, 0, "iron", "#4a4446", "#8a8684", .95) + [slab(4.1, 5.1, -.06, 0, 2.5, 4.5, "#4a3a34"), slab(3.6, 5.8, -1.1, 0, 2.2, 2.4, "#8a8684")] + rail(3.7, 5.7, -1.05, 2.4, .95, "#4a4446", .15) + flight(1.6, 3.6, .1, 2.3, -1.1, -.2, "#7a7472", 10, "#4a4446")
    b += thujas(5.6, 8.4, -1.8, 6.6, 2, ("#3f5a30", "#486638"), 1.8) + [shrub(2.2, -1.8, 3.6, 1.8, "#5f7a38", "#7a8a44")] + lane((-1.0, -2.6), (8.5, -4.1), "iron", "#2f2e30", CREAMB, (REDB, .4), 1.4, 3.1)
    half(au, "440236470", "Szary dom z morelowymi obwódkami okien, ul. Wrzosowa 49", "the left half of a pair of cubes: ash grey on a brown foot, dark brown windows in apricot surrounds, a small iron balcony over the side stairs and the door, two dark thujas at the party wall; cream brick piers on a low red wall.", [22.9608276, 53.8520651], 8.5, 9.2, 9.2, 9.45, 11.3, "left",
         colors(dove49, steel49, "#4a3a34", "#6d5a52", chimney="#5a4a44"), steel49, b, ground=(2.2, "#6d5a52"), side_=[(4.0, 1.0, 6.0, 1.2, "#4a3a34")], chimneys=[(4.0, 5.4, 12.0)], rear=[(2.4, 1.4, 5.8, 1.3), (6.0, 1.4, 5.8, 1.3), (2.4, 1.4, 3.1, 1.3)], seen="the front, partly behind thujas")
    pine51 = "#93b8a6"
    b = windows([(2.2, 2.2, 5.5, 7.2, 3), (2.2, 2.3, 2.75, 4.7, 3), (2.3, 1.3, 1.0, 1.9, 2), (6.75, 1.4, 1.1, 2.0, 2)], WHITE) + attic((2.3, .9, 8.1, 8.6), (6.6, .9, 8.1, 8.6), frame="#e2d8c4") + windows([(6.4, 1.5, 5.8, 7.1, 2), (6.4, 1.5, 3.2, 4.5, 2)], WHITE) + [slab(.4, 4.0, -.9, 0, 5.2, 5.36, "#c5c9c4")]
    b += deck(.4, 3.9, 2.5, -.95, 0, "iron", "#8a9a94", "#c5c0b4", .95) + pots(1.0, 3.0, -.7, 3.1, 3, "#7a4a4c", "#4f6a3c") + flight(7.0, 3.9, .1, 2.5, -.95, -.05, "#a59f94", 11, "#4a5a54") + [face(((0, -.96), (10, -.96)), [(3.9, 0), (7.2, 0), (7.2, .2), (3.9, 2.5)], "#a89e90", out=.02)]
    b += spruce(5.8, -2.4, 4.2, 9.6, "#6f8f8c") + thujas(.0, 1.0, -2.6, 6.6, 1, ("#486638",), 1.4) + [shrub(8.6, -2.2, 2.0, 2.0, "#5f8038")] + lane((0, -4.1), (6.4, -4.6), "iron", "#2f2e30", CREAMB, ("#b0563c", .45), 1.45, 3.0) + lane((6.4, -4.6), (12.0, -5.2), "iron", "#2f2e30", CREAMB, None, 1.5, 2.8)
    half(au, "198422945", "Seledynowoniebieski dom za srebrnym świerkiem, ul. Wrzosowa 51", "the right half of the pair with no. 49: sea-green over a beige foot, a garden door and a window on each floor, a small iron balcony with flower boxes, stairs running down behind a solid slanting cheek, one great silver spruce; cream brick piers and a red brick wall.", [22.9607080, 53.8520951], 8.5, 9.2, 9.2, 9.45, 11.3, "right",
         colors(pine51, steel49, WHITE, "#a89e90", chimney="#6a5a54"), steel49, b, ground=(2.5, "#a89e90"), side_=[(3.4, 1.0, 5.8, 1.2), (6.4, 1.0, 5.8, 1.2), (6.4, 1.0, 3.2, 1.2), (4.2, .9, .9, 2.0)], chimneys=[(5.0, 5.4, 12.0)], rear=[(2.4, 1.4, 5.8, 1.3), (6.0, 1.4, 5.8, 1.3), (2.4, 1.4, 3.1, 1.3)], seen="the front")
    # 53 and 55
    side53, tile53, wenge, sandst = "#e6e6e0", "#8a4a3a", "#3f302c", "#c2ad94"
    b = windows([(2.05, .95, 7.4, 7.9, 1), (3.7, .65, 6.55, 7.8, 1), (6.6, 1.3, 6.4, 7.7, 2), (2.05, .95, 4.55, 5.1, 1), (3.7, .65, 3.7, 5.05, 1), (6.6, 1.35, 3.6, 5.0, 2), (3.7, .65, 1.45, 2.45, 1), (6.6, 1.4, 1.4, 2.45, 2), (2.05, .95, 8.45, 8.8, 1), (6.6, .9, 8.45, 8.8, 1)], wenge)
    b += [slab(-.02, 8.52, -.03, 0, 0, 2.65, tile53)] + [slab(1.6 + 1.7 * k, 1.63 + 1.7 * k, -.045, -.03, .1 + .7 * (k % 2), 1.3 + .7 * (k % 2), "#c5968a") for k in range(5)] + [slab(0, 8.5, -.045, -.03, y, y + .03, "#c5968a") for y in (.75, 1.45, 2.1)] + [slab(1.6, 2.6, -.07, 0, .3, 3.5, "#2f2826"), slab(1.8, 2.4, -.1, -.07, 2.2, 2.8, "#d8a83c"), slab(.8, 3.2, -.9, 0, 3.85, 4.0, "#5a4a42")]
    b += [slab(1.0, 4.4, -1.0, 0, 0, .3, "#9a8a7c")] + pots(1.0, 4.2, -.9, .3, 5, "#c85a6a") + lane((-4.0, -2.4), (8.6, -4.0), "slats", "#2f2c2e", sandst, (sandst, .5), 1.5, 3.2, "#d5c9b5", wide=.5) + [shrub(-2.4, -1.0, 3.6, 2.6, "#4f6f34", "#5f8038")]
    half(au, "440236441", "Dom w białym sidingu na ceglastych płytkach, ul. Wrzosowa 53", "the left half of a pair of cubes, clad in white level siding over a foot of big red-brown tiles laid in blocks: small dark windows of many sizes, no two columns alike, a sunflower wreath on the dark door under a thin canopy; graphite slats between piers of split sandstone.", [22.9604668, 53.8521817], 8.5, 9.0, 9.0, 9.6, 11.3, "left",
         colors(side53, "#7a4a40", wenge, "#7a4234", chimney="#6a5a54"), "#7a4a40", b, walls="timber", plinth=.1, side_=[(3.6, .8, 6.4, 1.3, wenge), (6.4, .8, 6.4, 1.3, wenge)], chimneys=[(5.0, 4.4, 12.0)], rear=[(2.4, 1.4, 6.2, 1.3), (6.0, 1.4, 6.2, 1.3), (2.4, 1.4, 3.6, 1.3)])
    ash55, dark55, teak = "#c2c4c8", "#878a92", "#6a4430"
    bands = ((8.15, 8.95), (6.6, 7.4), (4.25, 5.05))
    b = [slab(0, 8.52, -.03, 0, a, z, dark55) for a, z in bands] + [slab(8.5, 8.53, 0, 9.0, a, z, dark55) for a, z in bands] + windows([(1.95, 1.5, 6.6, 7.9, 2), (5.05, .55, 6.5, 7.9, 1), (6.9, .65, 7.5, 8.05, 1), (1.95, 1.5, 3.6, 5.2, 2), (5.0, .5, 3.6, 5.0, 1), (6.85, .55, 5.2, 6.4, 1)], teak, -.03) + [slab(-.0, 8.52, -.032, 0, 0, 2.5, "#6d6e75")]
    b += [slab(6.4, 7.4, -.08, 0, 1.0, 3.4, "#3a3028"), slab(7.6, 8.2, -.06, -.03, 2.5, 3.5, "#4a4a50"), slab(6.0, 9.6, -1.6, 0, 3.75, 3.95, "#55565c"), slab(5.98, 9.62, -1.63, -1.58, 3.72, 4.0, "#8a8c92"), slab(6.0, 8.5, -1.4, 0, 0, .95, "#77787e")] + [slab(8.5, 9.6, 6.6, 9.0, 5.2, 5.36, "#8a8c92")] + [slab(9.55, 9.6, 6.6, 9.0, 5.5 + .25 * k, 5.6 + .25 * k, "#4a4a50") for k in range(4)] + [slab(8.5, 9.6, 6.6, 6.65, 5.5 + .25 * k, 5.6 + .25 * k, "#4a4a50") for k in range(4)]
    b += [shrub(t, -2.0, 2.2, y, "#4a6a34", "#5a7a3c") for t, y in ((.8, 2.4), (2.8, 2.9), (4.8, 2.4))] + lane((0, -4.0), (2.4, -4.0), "slats", "#2f2c2e", sandst, (sandst, .5), 1.5, 2.4, "#d5c9b5", wide=.5) + lane((2.6, -4.0), (12.0, -4.6), "boards", "#7a4a3a", None, None, 1.45, 2.6)
    half(au, "198422932", "Szary dom w ciemne pasy, ul. Wrzosowa 55", "the right half of the pair with no. 53: smooth pale grey with three broad dark bands that run round the corner, red-brown windows of several sizes, the door at the right corner under a long flat canopy, a balcony at the back of the side wall; brown boards along the drive.", [22.9603472, 53.8522110], 8.5, 9.0, 9.0, 9.6, 11.3, "right",
         colors(ash55, "#6a6c74", teak, "#6d6e75", chimney="#6a5a54"), "#8a5a4c", b, ground=(2.5, "#6d6e75"), side_=[(7.4, 1.0, 5.4, 2.0, teak), (7.4, 1.0, 3.2, 1.2, teak)], chimneys=[(5.6, 3.8, 11.9)], rear=[(2.4, 1.4, 6.2, 1.3), (6.0, 1.4, 6.2, 1.3), (2.4, 1.4, 3.6, 1.3)], seen="the front and the right side")
    # 61 and 63
    clay61, ivy = "#a8937e", ("#7a9a34", "#6a8a2c", "#8aa83c", "#8a5a3c")
    b = windows([(1.2, .65, 8.2, 8.75, 1), (2.25, .55, 8.2, 8.75, 1), (5.1, 1.35, 7.9, 8.75, 2), (1.2, .6, 6.4, 7.6, 1), (2.25, .55, 6.4, 7.6, 1), (5.1, 1.4, 5.6, 7.1, 2), (1.15, .5, 3.9, 5.0, 1), (2.2, .6, 3.9, 5.0, 1), (5.1, 1.4, 3.0, 4.6, 2), (1.2, .7, 1.3, 1.95, 1), (2.2, .7, 1.3, 1.95, 1), (5.1, 1.4, .9, 1.9, 2)], "#4a2f2a")
    b += foliage([[.1, .85, 2.6, 9.2], [1.6, 1.9, 2.6, 9.2], [2.65, 4.2, 2.4, 9.0], [1.0, 4.0, 5.1, 6.2], [1.0, 2.6, 7.7, 8.1]], size=.55, colors=ivy) + [dict(x, rect_m=[-.35 - .1 * (i % 3), .12, x["rect_m"][0], x["rect_m"][1]], from_m=x["from_m"], to_m=x["to_m"]) for i, x in enumerate(foliage([[.2, 9.8, .3, 9.4]], size=.95, colors=ivy[:3]))]
    b += [slab(-.02, .1, -.12, 0, 0, 9.5, "#3f3a3a"), slab(.35, .9, -.05, 0, 3.0, 3.35, "#4a3a34")] + [shrub(6.8, -1.6, 2.6, 5.6, "#4f7030", "#5f8038"), shrub(2.6, -1.2, .9, 1.5, "#8ab03c"), shrub(4.0, -1.2, .9, 1.6, "#8ab03c")] + lane((-4.2, -1.8), (3.4, -2.7), "slats", "#3a3c40", REDB, None, 1.55, 3.7, "#c5c5c2", wide=.6) + lane((3.4, -2.7), (8.2, -3.3), "slats", "#6d7074", REDB, (REDB, .35), 1.45, 4.6, "#c5c5c2", wide=.6)
    half(au, "440237231", "Dom w dzikim winie, ul. Wrzosowa 61", "the left half of a pair of cubes, clay-grey and half swallowed by creeper: the side wall is one green sheet from the ground to the eave, on the front the stems spread between narrow brown windows of many sizes; graphite slats between heavy piers of red brick.", [22.9598255, 53.8523957], 8.2, 11.3, 10.0, 9.7, 11.5, "left",
         colors(clay61, "#8a4a40", "#4a2f2a", "#8f7c6a", chimney="#c5b8a8"), "#8a4a40", b, low=[(3.6, 8.8, 10.02, 11.8, 7.6), (-.5, 3.6, 10.02, 11.8, .05)], side_=(), chimneys=[(6.4, 4.2, 12.6)], rear=[(2.4, 1.4, 6.2, 1.3), (6.0, 1.4, 4.0, 1.3)], seen="the front and the left side")
    clay63, stonew = "#b0a596", "#4a3632"
    b = windows([(2.1, 1.8, 8.1, 8.8, 3), (5.5, .55, 8.3, 8.75, 1), (6.8, .55, 8.3, 8.75, 1), (5.5, .55, 6.5, 7.6, 1), (6.8, .55, 6.5, 7.6, 1)], "#4a332c") + windows([(2.1, 1.8, 5.7, 7.0, 2), (2.05, 1.9, 2.8, 4.2, 2), (5.9, 1.4, 3.6, 4.9, 2), (6.05, 1.2, 1.3, 2.3, 2)], WHITE)
    b += rubble(((0, 0), (8.1, 0)), 4.1, 8.1, 0, 2.6, "#c5b8a4", ("#4a3632", "#55403a", "#3f2e2c"), size=.55) + rubble(side(8.1, 10.0), 0, 10.0, 0, 2.6, "#c5b8a4", ("#4a3632", "#55403a", "#3f2e2c"), size=.7) + [slab(1.6, 2.6, -.05, 0, .2, 1.2, "#8a8a88"), slab(7.95, 8.1, -.1, 0, 0, 9.5, "#6a4038")] + thujas(.2, 1.2, -1.6, 6.4, 1, ("#5a7a34",), 1.8) + [shrub(3.2, -1.4, 1.8, 3.4, "#5f8038"), shrub(5.6, -1.6, 2.0, 1.4, "#4f7034")]
    ballp = [(0, -3.1), (4.2, -3.6), (8.4, -4.2), (10.4, -4.5), (15.4, -5.2)]
    b += [x for t, d in ballp for x in (slab(t - .28, t + .28, d - .28, d + .28, 0, 1.55, "#dcdad4"), slab(t - .34, t + .34, d - .34, d + .34, 1.55, 1.68, "#55606c"), slab(t - .13, t + .13, d - .31, d - .28, .4, 1.25, "#3a3a40"))] + [dict(slab(t - .24, t + .24, d - .24, d + .24, 1.68, 2.16, "#e6e4de"), shape="sphere") for t, d in ballp[2:]] + lane(ballp[0], ballp[2], "iron", "#232326", None, ("#a59f94", .15), 1.4, 4.2) + lane(ballp[2], ballp[3], "iron", "#232326", None, None, 1.45, 2) + lane(ballp[3], ballp[4], "rays", "#232326", None, None, 1.5, 2.5)
    half(au, "198422936", "Dom z białymi kulami na słupkach bramy, ul. Wrzosowa 63", "the right half of the pair with no. 61: beige-grey, with white windows and tiny brown ones, a corner faced with dark broken stone in pale joints; its gate is what one remembers, white piers with dark ovals, grey caps and big white balls on them, black iron spread between them like fans.", [22.9597117, 53.8524237], 8.1, 15.4, 10.1, 9.7, 11.5, "right",
         colors(clay63, "#7a4a40", WHITE, "#8f8474", chimney="#4a3a34"), "#7a4a40", b, low=[(-.5, 5.6, 10.12, 16, 6.8), (5.62, 8.6, 10.12, 16, .05)], side_=[(3.0, .9, 6.5, 1.2), (6.0, .9, 3.8, 1.2)], chimneys=[(4.4, 5.0, 12.2)], rear=[(2.4, 1.4, 6.2, 1.0)], seen="the front and the right side")
    # 65 and 67
    smoke65, zinc65, umb65 = "#cdc9c1", "#8a949a", "#3f342f"
    b = windows([(1.75, 1.4, 7.1, 7.85, 2), (5.1, 1.2, 7.1, 7.8, 2), (1.8, 2.1, 5.0, 6.4, 3), (5.05, 1.5, 5.0, 6.4, 2), (1.35, 1.5, 2.1, 3.6, 2), (5.0, 1.4, 2.3, 3.7, 2)], umb65, 1.0) + [slab(2.2, 3.1, .94, 1.0, 1.3, 3.6, umb65), slab(.3, 3.9, -.3, 1.0, 1.05, 1.25, "#a59f94"), slab(.6, 3.8, 0, 1.0, 0, 1.05, "#8a8478"), slab(-.12, 0, .88, 1.0, 0, 8.6, "#7a3f38")] + rail(.4, 3.8, -.25, 1.25, .85, umb65, .16)
    b += [shrub(1.6, -1.6, 2.6, 2.2, "#b5b04c", "#c5bc58"), shrub(4.4, -1.6, 1.8, 2.8, "#4f8a30", "#5f9a3a"), dict(rect_m=[4.4, 5.4, -.9, .1], from_m=.4, to_m=6.0, shape="cone", color="#3f6a34"), shrub(-.6, .2, 1.4, 2.4, "#6a9040")] + lane((-3.4, -2.3), (7.0, -3.7), "pales", "#4a3834", None, None, 1.5, 2.6)
    half(au, "440237505", "Jasnoszary dom z czarnymi oknami, ul. Wrzosowa 65", "the left half of a narrow pair: pale grey, windows framed in nearly black brown with an attic window over each, a garden door on a small raised terrace, a roof of blue-grey sheet, one tall chimney of each house by the party wall; dark brown pales, golden and green conifers.", [22.9594974, 53.8524987], 6.7, 12.4, 12.3, 8.7, 11.7, "left",
         colors(smoke65, zinc65, umb65, "#a8a298", chimney="#8a8a88"), zinc65, b, d0=1.0, low=[(-.5, 7.2, -.5, 1.0, .05)], side_=[(5.0, 1.0, 5.4, 1.2, umb65), (8.6, 1.0, 5.4, 1.2, umb65), (5.0, 1.0, 2.4, 1.2, umb65)], chimneys=[(4.8, 5.4, 12.5)], rear=[(2.0, 1.4, 5.2, 1.3), (5.0, 1.4, 5.2, 1.3)])
    linen67, honey67 = "#cfc4b2", "#c5a268"
    b = [slab(0, 6.7, .97, 1.0, 7.0, 8.6, honey67)] + windows([(1.6, 1.4, 7.2, 7.8, 2), (5.0, 1.4, 7.2, 7.8, 2)], umb65, .97) + windows([(1.7, 1.6, 5.0, 6.3, 2), (5.1, 1.6, 5.0, 6.3, 2), (1.7, 1.6, 2.3, 3.7, 2), (5.1, 1.6, 2.3, 3.7, 2), (1.5, 1.2, .6, 1.2, 2), (4.8, 1.2, .6, 1.2, 2)], "#5a4438", 1.0) + [slab(6.7, 6.82, .88, 1.0, 0, 8.6, "#8a4a40"), slab(3.0, 6.0, 0, 1.0, 0, 1.3, "#a59c8c")]
    b += [slab(2.0, 2.3, -1.8, -1.5, 0, 1.6, "#6a5a48"), dict(rect_m=[.1, 4.3, -3.4, .3], from_m=1.2, to_m=6.4, shape="bush", color="#55703a", top="#7a9044"), dict(slab(.5, 3.9, -3.1, -.1, 1.5, 6.0, "#5f7a3c", top="#7a9044"), shape="column")] + spruce(6.0, -1.6, 2.2, 3.0, "#4f7034") + spruce(8.0, -2.2, 2.6, 3.4, "#4f7038") + [shrub(10.0, -2.0, 2.4, 2.0, "#8a9a3c")]
    curl = [(0, -3.8), (3.0, -4.05), (6.0, -4.3), (9.0, -4.55)]
    b += [x for p, q in zip(curl, curl[1:]) for x in lane(p, q, "iron", "#6a4438", None, ("#8a5444", .25), 1.45, 3.0) + [face((p, q), [(.2 + .33 * k, .35 + .55 * (k / 8) ** 1.6), (.53 + .33 * k, .35 + .55 * ((k + 1) / 8) ** 1.6), (.53 + .33 * k, .42 + .55 * ((k + 1) / 8) ** 1.6), (.2 + .33 * k, .42 + .55 * (k / 8) ** 1.6)], "#8a5a48", out=.05, near=.02) for k in range(8)]]
    half(au, "198422939", "Dom za wielką strzyżoną tują, ul. Wrzosowa 67", "the right half of the pair with no. 65, almost out of sight behind one huge thuja clipped into a drum on a bare trunk: beige-grey with a honey-coloured band under the eave, brown windows; along the pavement panels of brown iron with sweeping curves on a brick base. The windows behind the tree are set as in the other half.",
         [22.9594037, 53.8525217], 6.7, 12.3, 12.3, 8.9, 11.7, "right", colors(linen67, zinc65, "#5a4438", "#a59c8c", chimney="#4a3a38"), zinc65, b, d0=1.05, low=[(-.5, 7.2, -.5, 1.05, .05)], side_=[(4.4, .8, 5.6, 1.2), (7.0, .8, 2.6, 1.8, "#5a4438")], chimneys=[(.6, 6.4, 13.0)], rear=[(2.0, 1.4, 5.2, 1.3), (5.0, 1.4, 5.2, 1.3)], seen="the edges of the front beside the tree and the right side")
    # 69 and 71
    tan69, foot69, yell, capw = "#b89e78", "#5a5654", "#d0ae68", "#e6e2d6"
    b = windows([(1.5, 1.0, 7.8, 8.35, 1)], "#3a3434") + windows([(3.8, .75, 6.6, 7.5, 1), (6.3, 1.35, 6.1, 7.4, 2), (3.85, .75, 3.8, 4.7, 1), (6.3, 1.4, 3.4, 4.7, 2), (3.8, .85, 1.3, 2.1, 1), (6.35, 1.5, 1.0, 2.1, 2)], WHITE) + windows([(1.5, 1.0, 4.85, 5.4, 1)], "#3a3434") + [slab(1.7, 2.65, -.07, 0, 1.05, 3.3, "#4a322c")]
    b += [slab(-.1, 3.3, -1.5, 0, 0, 1.05, "#c5baa4")] + [slab(.4, 3.0, -1.5 - .3 * (k + 1), -1.5 - .3 * k, -.2, 1.05 * (5 - k) / 6, "#d5cbb8") for k in range(5)] + [dict(slab(t - .1, t + .1, -1.45, -1.25, 1.05, 3.5, capw), shape="column") for t in (.1, 3.1)] + [dict(rect_m=[-.4, 3.6, -1.8, .02], from_m=3.5, to_m=4.4, shape="tent", plan_m=[[-.4, -1.8], [3.6, -1.8], [3.6, .02], [-.4, .02]], ridge_m=[[1.2, -.4], [2.0, -.4]], color="#3a3434", top="#3a3434")]
    b += [dict(slab(t - .05, t + .05, -1.55 - .3 * k, -1.45 - .3 * k, 1.0 - .17 * k, 1.85 - .17 * k, capw), shape="column") for t in (.35, 3.05) for k in range(6)] + [dict(shape="loft", axis="d", rect_m=[t - .09, t + .09, -3.1, -1.4], from_m=.9, to_m=2.0, ends_m=[[t - .09, t + .09, .95, 1.05], [t - .09, t + .09, 1.85, 1.95]], color=capw, top=capw) for t in (.35, 3.05)] + [shrub(5.4, -1.8, 1.5, 1.0, "#5a7038"), shrub(6.8, -2.0, 1.2, .9, "#5a7038"), slab(4.2, 5.2, -.4, -.1, .2, 1.0, "#3a3a3c")]
    b += lane((-3.6, -2.6), (8.2, -4.2), "iron", "#2f2c2e", yell, (yell, .3), 1.4, 3.0, capw, wide=.45)
    half(au, "440236436", "Beżowy dom z białą balustradą schodów, ul. Wrzosowa 69", "the left half of a pair of cubes: warm tan over a dark grey foot, the door reached by a broad straight flight of steps between white turned balusters, under a black hipped canopy on two white columns; windows of several sizes, yellow brick piers with white pointed caps and arched iron panels.", [22.9591856, 53.8525984], 8.2, 9.1, 9.1, 9.35, 10.95, "left",
         colors(tan69, "#4a3a36", WHITE, foot69, chimney="#5a4a48"), "#4a3a36", b, ground=(2.45, foot69), side_=[(4.4, .9, 6.4, 1.0), (4.4, .9, 3.6, 1.0)], chimneys=[(4.8, 4.8, 12.2)], rear=[(2.4, 1.4, 6.2, 1.3), (6.0, 1.4, 6.2, 1.3), (2.4, 1.4, 3.5, 1.3)])
    fir71 = "#7a9f74"
    b = windows([(1.9, 1.3, 6.1, 7.4, 1), (4.5, .75, 6.35, 7.35, 1), (6.5, .95, 7.6, 8.15, 1), (1.9, 1.3, 3.3, 4.65, 1), (4.5, .75, 3.6, 4.65, 1), (6.5, .95, 4.75, 5.4, 1), (1.6, .9, 1.0, 2.1, 1)], "#33383a") + [slab(6.0, 7.0, -.07, 0, 1.0, 3.1, "#4a322c"), slab(5.4, 8.1, -1.5, 0, 0, 1.0, "#77726c")] + [dict(rect_m=[5.0, 8.7, -1.8, .02], from_m=3.4, to_m=4.3, shape="tent", plan_m=[[5.0, -1.8], [8.7, -1.8], [8.7, .02], [5.0, .02]], ridge_m=[[6.4, -.4], [7.3, -.4]], color="#2f2c2e", top="#2f2c2e")]
    b += posts((5.2, 8.4), -1.6, 3.45, "#4a4442", .12) + spruce(4.6, -2.4, 3.0, 3.6, "#5a7a4a") + spruce(7.0, -2.4, 3.2, 3.8, "#5a7a4a") + lane((0, -4.2), (4.4, -4.6), "iron", "#2f2c2e", yell, (yell, .3), 1.4, 4.4, capw, wide=.45) + lane((4.8, -4.6), (12.6, -5.6), "pales", "#4a342e", None, None, 1.4, 2.6)
    half(au, "198422928", "Zielony dom z czarnym daszkiem, ul. Wrzosowa 71", "the right half of the pair with no. 69: leaf green over the same dark foot, graphite windows of several sizes without bars, the door at the outer corner under a black canopy, two spruces hiding the steps.", [22.9590712, 53.8526264], 8.1, 9.1, 9.1, 9.35, 10.95, "right", colors(fir71, "#4a3a36", "#33383a", foot69, chimney="#5a4a48"), "#4a3a36", b,
         ground=(2.45, foot69), side_=[(4.4, .9, 6.4, 1.0, "#33383a"), (6.4, .9, 3.6, 1.0, "#33383a")], chimneys=[(3.4, 5.4, 11.7)], rear=[(2.4, 1.4, 6.2, 1.3), (6.0, 1.4, 6.2, 1.3), (2.4, 1.4, 3.5, 1.3)])
    # 73 and 75
    dovew, lime75, plum75, cocoa73 = "#dcd8d4", "#84b25a", "#5a4c50", "#5a3a34"
    b = windows([(2.3, 1.8, 6.3, 7.6, 2), (5.6, 2.1, 6.2, 7.6, 3), (5.6, 2.1, 3.4, 4.8, 3), (2.3, 1.8, 3.5, 4.8, 2), (6.35, 1.0, 1.35, 2.3, 1), (2.4, 1.6, 1.3, 2.3, 2)], cocoa73) + [slab(t0, t1, -.04, 0, 8.5, 8.85, "#7a6e6a") for t0, t1 in ((1.4, 3.2), (4.5, 6.6))] + [slab(4.6, 5.25, -.05, 0, 5.35, 6.2, cocoa73), slab(4.6, 5.25, -.05, 0, 2.6, 3.4, cocoa73)] + rail(4.55, 5.3, -.18, 5.35, .95, "#3a3032", .12) + rail(4.55, 5.3, -.18, 2.6, .95, "#3a3032", .12)
    b += [slab(4.2, 8.6, -.7, 0, 2.4, 2.58, "#c5c0ba"), slab(8.45, 8.6, -1.6, 0, 0, 1.6, "#4a322e", pattern="timber_upright")] + [x for t, w_, y, z in ((1.8, 3.4, 2.0, 5.2), (3.0, 2.4, 1.4, 4.0)) for x in [shrub(t, -1.8, w_, z - 1.0, "#8a9a74", "#a0ae88", 1.0)]] + posts((1.9,), -1.9, 2.2, "#6a5a4a", .14) + lane((-4.0, -2.4), (8.6, -3.4), "iron", "#3a2c2c", None, None, 1.35, 3.0)
    half(au, "440237221", "Biały dom pod szerokim okapem, ul. Wrzosowa 73", "the left half of a pair of cubes: white render under an eave twice as deep as its neighbours', brown windows, two of them with little iron rails down to the floor, long slits of attic windows, a thin ledge over the ground floor; a silvery willow-leaved pear in front.", [22.9588735, 53.8527037], 8.6, 11.6, 9.1, 9.85, 11.6, "left",
         colors(dovew, "#4a4044", cocoa73, "#a8a4a0", chimney="#5a5054"), "#4a4044", b, over=.95, low=[(-.5, 3.8, 9.12, 12.2, .05), (3.8, 9.2, 9.12, 12.2, 8.2)], side_=[(4.4, 1.0, 6.3, 1.2, cocoa73), (4.4, 1.0, 3.4, 1.2, cocoa73)], chimneys=[(5.4, 5.6, 12.3)], rear=[(2.0, 1.2, 6.2, 1.3)])
    b = windows([(2.2, 1.9, 6.2, 7.5, 2), (6.15, 1.9, 6.2, 7.5, 2), (2.15, 1.9, 3.4, 4.75, 2), (6.1, 1.9, 3.4, 4.75, 2), (2.05, 1.4, 1.2, 2.3, 2)], WHITE) + [slab(1.8, 2.5, -.04, 0, 8.3, 8.7, "#7a5a4a"), slab(5.85, 6.5, -.04, 0, 8.3, 8.7, "#4a8a44"), slab(-.12, .0, -.1, 0, 0, 9.4, "#8a8a84")]
    b += [shrub(2.6, -1.4, 1.8, .7, "#6a9a44"), shrub(1.0, -1.8, 1.6, .6, "#6a9a44")] + lane((0, -3.4), (8.6, -4.2), "iron", "#7a3f38", None, None, 1.3, 4.3) + lane((8.6, -4.2), (13.0, -4.8), "iron", "#7a3f38", None, None, 1.35, 2.2)
    half(au, "198422942", "Limonkowy dom na śliwkowym cokole, ul. Wrzosowa 75", "the right half of the pair with no. 73, painted a loud lime green over a plum-brown foot: five white windows in strict order and two tiny vents, one brown and one green; nothing else on it at all.", [22.9587539, 53.8527336], 8.5, 9.1, 9.1, 9.5, 11.4, "right", colors(lime75, "#4a4044", WHITE, plum75, chimney="#5a5054"), "#4a4044", b,
         ground=(2.6, plum75), side_=[(4.4, 1.0, 6.3, 1.2), (4.4, 1.0, 3.5, 1.2), (7.0, .9, .8, 2.0, "#5a4038")], chimneys=[(5.2, 5.2, 12.0)], rear=[(2.4, 1.4, 6.2, 1.3), (6.0, 1.4, 6.2, 1.3), (2.4, 1.4, 3.5, 1.3)], over=.15)
    # 77 and 79
    fawn77, rust77, coffee77, maize = "#b59d8c", "#a5663c", "#5a3830", "#cfb478"
    b = windows([(1.65, 1.7, 6.3, 7.7, 2), (5.85, 1.9, 6.2, 7.7, 3), (1.7, 1.6, 3.5, 5.0, 2), (5.9, 2.0, 2.9, 5.0, 3), (5.3, .9, 1.1, 2.2, 1)], coffee77) + [slab(1.4, 2.3, -.04, 0, 8.4, 8.75, "#8a7466"), slab(5.7, 6.6, -.04, 0, 8.4, 8.75, "#5a4a44")] + deck(4.2, 8.1, 2.65, -1.1, 0, "boards", "#7a3f34", "#a5663c", .95) + flight(.9, 4.2, .1, 2.65, -1.1, -.15, "#9a7a6a", 12, "#7a3f34") + [slab(-.03, 8.12, -.03, 0, 0, 2.6, rust77)]
    b += [shrub(4.4, -1.9, 2.8, 2.2, "#4f7038", "#6a8a4c"), shrub(.2, -1.6, 2.0, 4.4, "#5f7f3c", "#7a9a4c"), shrub(2.8, -1.9, 1.8, .8, "#7a9a4a", "#d5d0e0"), shrub(-1.8, -1.8, 1.2, .9, "#6a8a44", "#c84a3c")] + lane((-3.4, -2.2), (8.1, -2.6), "iron", "#8a4038", None, None, 1.35, 2.7)
    half(au, "440237229", "Różowobrązowy dom z drewnianymi schodami tarasu, ul. Wrzosowa 77", "the left half of a pair of cubes: faded pinkish brown over a rust-orange foot, brown windows, a long outside stair with rails of red-brown boards climbing along the front to a terrace before the garden door; young trees and red iron.", [22.9585556, 53.8528175], 8.1, 13.2, 9.1, 9.1, 10.9, "left",
         colors(fawn77, "#5a4a44", coffee77, rust77, chimney="#5a4a44"), "#5a4a44", b, ground=(2.6, rust77), low=[(-.5, 2.9, 9.12, 13.8, .05), (2.9, 8.7, 9.12, 13.8, 3.0)], side_=[(4.4, 1.0, 6.2, 1.2, coffee77), (4.4, 1.0, 3.4, 1.2, coffee77)], chimneys=[(1.6, 4.4, 11.6)], rear=[(2.0, 1.2, 6.0, 1.3), (5.6, 1.2, 6.0, 1.3)])
    b = windows([(2.3, 2.1, 6.2, 7.6, 2), (6.2, 2.1, 6.2, 7.6, 2), (2.2, 2.7, 3.0, 4.9, 3), (6.1, 2.1, 3.4, 4.9, 2), (2.2, 1.6, 1.0, 2.0, 2)], WHITE) + attic((2.4, 1.0, 8.3, 8.75), (6.15, .9, 8.3, 8.75), frame="#d5cbb4") + [slab(0, 7.6, -1.5, 0, 5.3, 5.42, "#6a5048"), slab(0, 7.6, -1.4, 0, 2.5, 2.66, "#a59474")] + posts((.1, 2.6, 5.2, 7.4), -1.45, 5.3, "#6a4a40", .08, 0) + rail(.1, 7.5, -1.35, 2.66, .95, "#6a4a40", .15)
    b += thujas(.2, 7.8, -2.4, 5.0, 5, ("#3f6a30", "#4a7838"), 1.1) + thujas(8.4, 9.8, -2.2, 4.6, 2, ("#3f6a30",), 1.1) + lane((.4, -2.7), (12.6, -3.4), "rays", "#7a3f38", None, ("#8a8478", .3), 1.55, 3.0)
    half(au, "198422931", "Miodowożółty dom za szpalerem młodych tuj, ul. Wrzosowa 79", "the right half of the pair with no. 77: honey yellow, broad white windows in white reveals, a terrace across the front with iron bars under a thin flat roof on slender posts, seven young thujas in a row before it; wine-red iron with sunbursts along the pavement.", [22.9584393, 53.8528462], 8.5, 9.1, 9.1, 9.1, 10.9, "right",
         colors(maize, "#5a4a44", WHITE, "#a5663c", chimney="#a8a294"), "#5a4a44", b, ground=(1.4, "#a5663c"), side_=[(2.4, .9, 6.0, 1.2), (5.0, .7, 6.4, 1.0), (2.4, .9, 3.6, 1.2), (5.0, .7, 5.0, .8), (5.0, .7, 3.0, .9), (6.6, .8, 1.0, .8)], chimneys=[(5.4, 6.0, 11.7)], rear=[(2.4, 1.4, 6.0, 1.3), (6.0, 1.4, 6.0, 1.3), (2.4, 1.4, 3.4, 1.3)], seen="the front and the right side")
    # 81 and 83: the lopsided gable once more
    ash81, foot81, slab81 = "#b5b4ae", "#6a3a3c", "#4a403e"
    trio = lambda t, y0, y1: windows([(t, 1.8, y0, y1, 4)], "#8a7a5c")  # noqa: E731
    F81 = lambda t, w_, y0, y1: [slab(t - w_ / 2 - .14, t + w_ / 2 + .14, -.035, 0, y0 - .14, y1 + .14, "#dedcd6")]  # noqa: E731
    b = [x for t, w_, y0, y1 in ((6.2, 1.8, 8.3, 8.9), (6.2, 1.8, 5.9, 6.6), (6.2, 1.8, 3.2, 3.95), (4.3, .9, 5.2, 6.6), (4.3, .9, 2.55, 3.95), (1.55, 1.5, 5.2, 6.6), (1.55, 1.5, 2.55, 4.0)) for x in F81(t, w_, y0, y1)] + trio(6.2, 8.3, 8.9) + trio(6.2, 5.9, 6.6) + trio(6.2, 3.2, 3.95) + windows([(4.3, .9, 5.2, 6.6, 1), (4.3, .9, 2.55, 3.95, 1), (1.55, 1.5, 5.2, 6.6, 2), (1.55, 1.5, 2.55, 4.0, 2)], WHITE)
    b += windows([(1.3, .8, .85, 1.4, 1), (4.2, .6, .85, 1.4, 1), (5.9, .9, .85, 1.4, 1)], "#4a2c2c") + [slab(7.87, 9.0, 3.0, 5.0, 0, 1.2, "#a5583f")] + spruce(7.0, -1.2, 1.8, 3.6, "#4f6f3a") + lane((-.6, -2.4), (11.6, -1.9), "iron", "#2f2c2e", CREAMB, ("#b5b0a4", .15), 1.4, 2.4)
    wing, low = envelope(7.8, 9.0, 4.3, (6.0, 11.2), 2.1, (4.3, 8.4), 0.0, 1.0, -.3, ash81, slab81, "#7a6a60", ground=(1.55, foot81))
    au("440237389", "Szary dom z krzywym szczytem i wąskimi oknami, ul. Wrzosowa 81",
       "the left half of a pair with the tall lopsided gable known from the estate at Bluszczowa, here flush with the front and without loggias: weathered grey render on a wine-red foot, low windows of four lights one above another in the gable, every opening in a wide pale surround; cream brick piers.", [22.9582198, 53.8529067], 7.8, 12.8,
       colors(ash81, slab81, WHITE, foot81, chimney="#8a8a84"), 8.3, [par(0, 4.6, 0, 9.0, 8.3, 10.2, slab81, ash81, (0, 0))], wing + b, mirror=True, ground=(1.55, foot81), low=[(4.3, 9.0, -.8, 9.02, low), (-.5, 4.5, 9.02, 13.4, 6.9), (4.5, 9.0, 9.02, 13.4, .05)], chimneys=[(2.4, 4.2, 12.6)], outer=[(4.4, 1.0, 2.6, 1.3)], rear=[(2.0, 1.4, 5.2, 1.3)], over=.25)
    b = windows([(2.0, 1.1, 5.3, 6.8, 2), (2.1, 1.7, 2.6, 4.1, 3)], "#e2e0da") + windows([(5.4, 1.3, 5.6, 7.3, 2), (5.6, 1.4, 3.4, 4.9, 2)], "#4a3a34", 1.5) + [slab(4.2, 7.2, -.1, 1.5, 7.18, 7.33, "#5a4440"), slab(4.2, 8.0, -.2, 1.5, 4.3, 4.45, "#5a4440")] + [slab(4.25, 7.1, -.08, -.03, 7.35, 8.2, "#3f302e", pattern="timber_upright"), slab(4.25, 7.95, -.18, -.13, 4.45, 5.35, "#3f302e", pattern="timber_upright")]
    b += [slab(5.0, 6.0, 1.44, 1.5, .9, 3.2, "#5a4038"), slab(4.3, 7.8, .2, 1.5, 0, .9, "#8a8478")] + rail(4.4, 7.8, .25, .9, .9, "#2f2c2e", .15) + [dict(slab(6.6, 7.0, 1.38, 1.46, 2.2, 2.6, "#6a4a38"), shape="box")] + thujas(.4, 4.2, -1.6, 2.4, 5, ("#4f7f2c", "#5a8a34"), 1.0) + [shrub(6.6, -1.4, 3.2, 1.6, "#4a6a3a")] + spruce(11.2, -.6, 3.6, 6.4, "#4a6a50") + lane((0, -2.4), (1.4, -2.6), "iron", "#2f2c2e", CREAMB, ("#b5b0a4", .15), 1.45, 1.4) + lane((1.6, -2.7), (10.4, -2.9), "iron", "#2f2c2e", REDB, (REDB, .4), 1.45, 2.9, "#6a4038", wide=.45)
    pair_house(au, "198422934", "Szary dom z białą podbitką wielkiego szczytu, ul. Wrzosowa 83",
               "the right half of the pair with no. 81: beige-grey, the tall gable leaning far out over two balconies of close dark boards, its underside lined with pale siding, a porch under them at the corner; bright young thujas along the front, red brick piers.", [22.9581076, 53.8529316], 7.9, 9.9, 4.2, (5.5, 11.3), 1.95, (4.1, 8.9), 1.5, .6,
               "#bdb9ae", "#5f4a44", "#cfd0ce", 8.4, 10.3, b, out=-.4, flush=True, ground=(1.0, "#8a8478"), cols=colors("#bdb9ae", "#5f4a44", WHITE, "#8a8478", chimney="#8a4438"), chimneys=[(1.4, 5.4, 11.2)], outer=[(4.4, 1.0, 3.4, 1.3), (7.4, 1.0, 3.4, 1.3)], seen="the front")
    # 87 and 89
    mole, brick87, wine87 = "#b0a596", "#93563f", "#6a3230"
    b = windows([(5.0, .85, 6.2, 7.6, 1), (7.6, 2.0, 6.2, 7.6, 2), (5.0, .85, 3.3, 4.7, 1), (7.6, 2.1, 3.3, 4.7, 2), (5.0, .85, 1.0, 1.8, 1), (2.6, 1.4, 6.2, 7.6, 2), (2.6, 1.4, 3.3, 4.7, 2)], WHITE) + attic((2.65, .9, 8.6, 9.0), (7.55, .9, 8.6, 9.0)) + [slab(1.37, 9.5, -.03, 0, y0, y1, brick87) for y0, y1 in ((8.05, 8.45), (8.45, 9.6), (2.3, 2.75))] + gate(8.0, 1.9, 1.95, wine87)
    b += attic((2.65, .9, 8.6, 9.0), (7.55, .9, 8.6, 9.0)) + [dict(rect_m=[1.4, 4.6, -2.4, 0], from_m=0, to_m=8.2, shape="bush", color="#5a7038", top="#76883c"), shrub(4.6, -1.8, 2.4, 2.6, "#6a7f44", "#8a9a5a"), shrub(6.4, -1.6, 1.8, 2.2, "#6a7f44")] + spruce(-4.6, -1.4, 4.2, 7.4, "#5a7038") + thujas(-3.0, -1.0, 4.0, 7.0, 2, ("#46602e",), 1.3) + lane((-4.8, -2.0), (9.5, -3.4), "iron", "#5a4640", None, ("#a59f94", .3), 1.4, 2.6)
    half(au, "440237494", "Szarobeżowy dom z ceglastym pasem pod dachem, ul. Wrzosowa 87", "the left half of a pair of cubes: mole-grey with a broad brick-brown band under the eave and a thin one over the ground floor, white windows, a wine-red garage; a great yew stands against the left half of the front and hides it.", [22.9574616, 53.8530980], 9.5, 9.9, 9.8, 9.75, 12.1, "left",
         colors(mole, "#6a5a54", WHITE, "#8a7f72", chimney="#6a4a44"), "#6a5a54", b, wide=8.1, t0=1.4, low=[(-.5, 1.38, -.5, 2.9, .05), (-.5, 1.38, 2.9, 5.8, 5.2), (-.5, 1.38, 5.8, 10.4, .05)], side_=(), chimneys=[(5.4, 3.4, 13.4)], rear=[(3.4, 1.4, 6.2, 1.3), (7.0, 1.4, 6.2, 1.3), (3.4, 1.4, 3.4, 1.3)], seen="the right half of the front")
    pearl89, slate89 = "#dcdccb", "#6a605e"
    b = windows([(1.75, 1.6, 6.5, 8.0, 2), (5.0, .75, 6.5, 8.0, 1), (1.7, 1.6, 3.4, 4.9, 2), (4.9, .7, 3.4, 4.9, 1), (7.35, .75, 5.9, 6.4, 1), (7.35, .75, 2.75, 3.25, 1), (4.95, .75, 1.1, 1.7, 1)], WHITE) + attic((1.85, .9, 8.85, 9.25), (7.4, .8, 8.85, 9.25)) + gate(1.9, 2.3, 1.95, wine87) + [slab(8.0, 8.14, -.12, 0, 0, 9.6, "#8a8a84")]
    b += [shrub(1.4, -2.2, 2.2, 1.9, "#5f8038", "#7a9a48"), shrub(4.0, -2.4, 2.0, 1.2, "#5f8038")] + spruce(9.8, -1.2, 3.8, 6.0, "#55703c") + lane((0, -3.4), (8.0, -4.0), "iron", "#5a4640", None, ("#a59f94", .25), 1.4, 2.6) + lane((8.0, -4.0), (14.0, -4.5), "iron", "#c5c9c8", None, None, 1.5, 3.0)
    half(au, "198905426", "Kremowooliwkowy dom z kominem z żółtej cegły, ul. Wrzosowa 89", "the right half of the pair with no. 87: pale cream-green, smoothly insulated, on a slate-brown foot, white windows of three sizes, a garage at the party wall, a big chimney of yellow brick; a spruce at the corner.", [22.9573286, 53.8531313], 9.5, 9.7, 9.7, 9.8, 12.1, "right", colors(pearl89, "#4a4044", WHITE, slate89, chimney="#c5a868"), "#4a4044", b,
         wide=8.1, ground=(2.4, slate89), low=[(8.22, 10, -.5, 3.1, .05), (8.22, 10, 3.1, 5.6, 2.6), (8.22, 10, 5.6, 10.2, .05)], side_=[(4.4, .9, 6.4, 1.2), (7.4, .9, 6.4, 1.2)], chimneys=[(2.2, 4.0, 13.0)], rear=[(2.4, 1.4, 6.2, 1.3), (6.0, 1.4, 6.2, 1.3), (2.4, 1.4, 3.4, 1.3)])
    # 91 and 93
    wheat, brk91, putty, wine93, alab = "#d6c698", "#8a5a48", "#bbae98", "#6a3a3e", "#e6e3da"
    b = windows([(1.8, 2.0, 6.2, 7.5, 2), (5.8, 1.9, 6.2, 7.5, 2), (2.4, 2.8, 2.9, 4.8, 4), (5.8, 1.9, 3.4, 4.8, 2), (5.6, 1.4, 1.3, 2.1, 3)], WHITE) + [slab(1.4, 2.3, -.04, 0, 8.4, 8.75, "#8a8270"), slab(5.3, 6.2, -.04, 0, 8.4, 8.75, "#8a8270")] + deck(.3, 4.5, 2.6, -1.0, 0, "iron", "#5a3a34", "#9a7a6a", 1.0) + [slab(.3, 4.5, -.9, 0, 0, 2.43, brk91, pattern="brick")] + flight(-3.0, .3, .1, 2.6, -1.0, -.1, "#8a6a5c", 12, "#5a3a34") + [slab(0, 7.82, -.03, 0, 0, 2.4, "#6a4640")]
    b += [shrub(4.2, -1.7, 3.6, 2.4, "#5a7a3c", "#6a8a44")] + lane((-2.0, -2.4), (7.8, -2.5), "iron", "#4a3634", None, ("#c5c0b4", .15), 1.6, 3.2)
    half(au, "440237237", "Pszenicznożółty dom z ceglanym tarasem, ul. Wrzosowa 91", "the left half of a pair of cubes: wheat yellow, the garden door of four lights opening on a terrace with iron bars over a base of brown brick, stairs down to the left; white windows, vents under the eave.", [22.9571166, 53.8531883], 7.8, 15.0, 10.1, 9.55, 11.8, "left", colors(wheat, "#7a5a4c", WHITE, "#6a4640", chimney="#8a7a6c"), "#7a5a4c", b,
         ground=(2.4, "#6a4640"), low=[(-.5, 2.6, 10.12, 15.6, .05), (2.6, 8.4, 10.12, 15.6, 5.4)], side_=[(4.4, 1.0, 6.2, 1.2), (4.4, 1.0, 3.4, 1.2)], chimneys=[(5.4, 5.0, 12.6)], rear=[(1.6, 1.2, 6.2, 1.3), (5.4, 1.4, 6.6, 1.3)])
    balus = lambda t0, t1, d, y: [slab(t0, t1, d - .07, d + .07, y, y + .08, alab), slab(t0, t1, d - .08, d + .08, y + .82, y + .94, alab)] + [dict(slab(t0 + (t1 - t0) * (k + .5) / 13 - .07, t0 + (t1 - t0) * (k + .5) / 13 + .07, d - .07, d + .07, y + .06, y + .84, alab), shape="column") for k in range(13)]  # noqa: E731
    sideb = lambda t, d0, d1, y, n: [slab(t - .07, t + .07, d0, d1, y, y + .08, alab), slab(t - .08, t + .08, d0, d1, y + .82, y + .94, alab)] + [dict(slab(t - .07, t + .07, d0 + (d1 - d0) * (k + .5) / n - .07, d0 + (d1 - d0) * (k + .5) / n + .07, y + .06, y + .84, alab), shape="column") for k in range(n)]  # noqa: E731
    b = windows([(1.95, 1.9, 6.2, 7.5, 2), (1.95, 1.9, 3.4, 4.8, 2)], WHITE) + windows([(1.95, 1.6, .95, 2.0, 2), (5.6, 1.6, .95, 2.0, 2)], WHITE, -.03) + [slab(0, 7.78, -.03, 0, 0, 2.4, wine93)] + windows([(5.4, 1.6, 5.4, 7.2, 2), (5.4, 1.6, 2.7, 4.6, 2)], WHITE, 1.4) + [slab(1.6, 2.4, -.04, 0, 8.5, 8.9, "#8a8270"), slab(5.4, 6.2, -.04, 0, 8.5, 8.9, "#6a5a4a")]
    b += [slab(3.9, 7.77, -.015, 1.4, 5.0, 5.2, "#c5bcaa"), slab(3.9, 7.75, 0, 1.4, 8.0, 9.5, putty), slab(7.5, 7.7, 0, .2, 2.5, 8.1, putty)] + balus(4.0, 7.5, .06, 2.5) + balus(4.0, 7.5, .06, 5.2) + sideb(7.62, .2, 1.4, 2.5, 5) + sideb(7.62, .2, 1.4, 5.2, 5) + [slab(7.7, 8.8, 7.2, 9.8, 5.0, 5.2, "#c5bcaa")] + sideb(8.72, 7.2, 9.8, 5.2, 9)
    b += [slab(7.7, 9.0, 4.4, 7.0, 0, 2.5, wine93), pitch(7.7, 5.0, 10.2, 3.2, 3.6, 7.2, "#4a4a58")] + [slab(7.8, 8.9, 4.4 - .3 * (k + 1), 4.4 - .3 * k, -.2, 2.5 * (9 - k) / 10, "#c5a078") for k in range(9)] + [shrub(2.4, -1.4, 3.0, 1.6, "#4f7a5a"), shrub(4.8, -1.4, 1.6, 2.6, "#7a9a3c")] + lane((0, -2.5), (13.0, -2.4), "iron", "#4a3634", None, ("#c5c0b4", .15), 1.6, 3.2)
    half(au, "198905438", "Dom z białymi tralkami loggii, ul. Wrzosowa 93", "the right half of the pair with no. 91: putty-coloured on a wine-red foot, and at its outer corner two loggias one over the other, open to the front and to the side behind stout white turned balusters like a palace terrace; another such balcony hangs on the side wall, the side stairs climb under a lean-to.",
         [22.9569998, 53.8532184], 9.0, 10.1, 10.0, 9.55, 11.8, "right", colors(putty, "#7a5a4c", WHITE, wine93, chimney="#8a7a70"), "#7a5a4c", b, wide=7.75, ground=(2.4, wine93), low=[(3.9, 8.0, -.5, 1.4, 2.45), (7.78, 9.6, -.5, 4.4, .05), (7.78, 9.6, 4.4, 7.0, 4.6), (7.78, 9.6, 7.0, 10.6, .05)], side_=[(8.6, 1.0, 5.3, 1.9), (8.6, 1.0, 3.2, 1.2), (3.0, .9, 6.0, 1.2)],
         chimneys=[(3.4, 5.0, 12.8), (6.0, 6.6, 12.0)], rear=[(2.4, 1.4, 6.2, 1.3), (5.6, 1.4, 6.2, 1.3)], seen="the front and the right side")
    # 95
    cream95, onyx, travert, beam = "#eae4d0", "#33363c", "#c2a27e", "#4a302a"
    b = [body([(2.9, 4.0), (7.9, 4.0), (7.9, 6.4), (5.4, 8.75), (2.9, 6.4)], 1.6, 5.6, cream95), pitch(1.9, 5.35, 5.4, 8.85, .2, 6.0, onyx), pitch(5.4, 8.85, 8.9, 5.35, .2, 6.0, onyx), pitch(1.95, 5.29, 5.4, 8.79, .23, 1.6, beam, .045), pitch(5.4, 8.79, 8.85, 5.29, .23, 1.6, beam, .045), pitch(1.9, 5.2, 5.4, 8.7, .14, .2, beam, .3), pitch(5.4, 8.7, 8.9, 5.2, .14, .2, beam, .3)]
    b += windows([(4.6, .8, 4.6, 5.8, 1), (6.3, 1.4, 3.95, 5.85, 2)], beam, 1.6) + windows([(2.0, 1.0, 1.35, 3.1, 1), (7.6, 1.6, 1.35, 3.1, 2)], beam) + deck(2.8, 8.0, 3.85, -.1, 1.6, "iron", "#2a2b2e", cream95, 1.0)
    b += rubble(((0, 0), (9.7, 0)), 3.5, 6.1, .3, 3.6, "#b5b0a4", ("#d0cabc", "#a8a294", "#c5bca8", "#8f8a80"), size=.26) + [slab(4.35, 5.4, -.1, -.03, .35, 2.75, beam), slab(4.45, 4.6, -.13, -.1, .5, 2.6, "#c5cdd0"), slab(3.4, 6.4, -1.6, 0, 0, .32, "#7a4a3c"), slab(-.02, 9.72, -.03, 0, 0, .3, "#a59c8c")] + pots(3.2, 3.8, -.7, .3, 1, "#c8503c") + pots(6.4, 7.0, -.7, .3, 1, "#c8503c")
    b += [slab(.1, .2, -.1, 0, .2, 4.1, "#3a3230"), slab(9.5, 9.6, -.1, 0, .2, 4.1, "#3a3230"), slab(1.6, 2.2, 4.0, 4.6, 7.2, 9.6, "#3a3a3e")] + [shrub(1.6, -1.2, 1.2, .7, "#6a8a44", "#c8503c"), shrub(8.0, -1.2, 1.4, .8, "#6a8a44", "#c8503c")]
    b += [x for t0, t1 in ((-1.4, 2.4), (6.0, 11.0)) for x in lane((t0, -2.8), (t1, -2.8), "iron", "#2a2b2e", travert, (travert, .55), 1.45, 4.0, "#b08e6c", wide=.6)] + lane((3.4, -2.8), (5.0, -2.8), "iron", "#2a2b2e", travert, None, 1.45, 1.6, "#b08e6c", wide=.6) + lane((11.0, -2.8), (11.4, 6.0), "iron", "#2a2b2e", travert, (travert, .5), 1.4, 4.4, "#b08e6c", wide=.5)
    run = lambda t0, t1, d0, d1, y0, y1: dict(shape="loft", axis="d", rect_m=[t0, t1, d0, d1], from_m=min(y0, y1), to_m=max(y0, y1) + .15, ends_m=[[t0, t1, y0, y0 + .15], [t0, t1, y1, y1 + .15]], color=onyx, top=onyx)  # noqa: E731
    main = [run(-.7, 2.6, -.6, 5.6, 3.55, 9.0), run(8.2, 10.4, -.6, 5.6, 3.55, 9.0), run(2.6, 8.2, 4.0, 5.6, 7.6, 9.0), run(-.7, 10.4, 5.6, 11.8, 9.0, 3.55), slab(-.7, 10.4, 5.5, 5.7, 9.0, 9.17, onyx)]
    main += [face(((0, 11.2), (0, 0)), [(0, 4.05), (11.2, 4.05), (5.6, 8.95)], cream95, out=0, near=-.15), face(((9.7, 0), (9.7, 11.2)), [(0, 4.05), (11.2, 4.05), (5.6, 8.95)], cream95, out=0, near=-.15)]
    main += [slab(2.6, 2.9, 0, 4.4, 4.0, 5.3, cream95), slab(7.9, 8.2, 0, 4.4, 4.0, 5.3, cream95)]
    au("1085184693", "Kremowy nowy dom z balkonem pod szczytem, ul. Wrzosowa 95",
       "a new symmetrical house: cream walls under a steep graphite roof, in the middle a gable leaning out over a balcony of black iron, below it a door in a panel of thin split stone; brown windows, red flowers at the steps, a fence of heavy piers in striped travertine-coloured block.", [22.9567942, 53.8532710], 9.7, 11.2, colors(cream95, onyx, beam, "#a59c8c", chimney="#3a3a3e"), 4.1,
       [flat([.2, 9.5, 1.8, 11.0], onyx, 4.15), gable([1.6, 8.6, 5.6, 11.2], 8.7, 5.6, onyx, cream95, verge=[0, .3])], b + main, party=False, chimneys=[(8.2, 6.6, 9.6)], outer=[(3.4, 1.0, 1.3, 1.4, beam), (7.6, 1.4, .4, 2.2, beam), (5.6, 1.2, 5.2, 1.3, beam)], rear=[(3.0, 1.8, .3, 2.2), (6.6, 1.8, .3, 2.2), (5.0, 1.4, 5.0, 1.4)], facades=dict(left=holes((3.0, 1.2, 1.3, 1.4, beam), (7.0, 1.2, 1.3, 1.4, beam), (5.6, 1.2, 5.2, 1.3, beam))), over=.6)
    # 99 and 101
    corn, maroon, ironb, teal, zinc101, brick101 = "#dcbf78", "#7a3436", "#2f2a2c", "#5f8a7a", "#6d7a8a", "#6a3530"
    b = windows([(2.4, 1.3, 4.1, 5.3, 2), (4.3, 1.0, 1.5, 2.5, 1)], "#6a3a30") + [slab(4.6, 5.6, -.07, 0, 3.2, 5.2, "#7a3a30"), slab(1.4, 6.6, -1.4, 0, 3.0, 3.2, "#8a8a84")] + rail(1.5, 6.6, -1.34, 3.2, .95, ironb, .16) + flight(-5.4, 1.4, .1, 3.2, -1.4, -.4, "#7a7672", 15, ironb) + posts((1.5, 4.0, 6.3), -1.3, 3.0, maroon, .3, 0) + posts((-1.4,), -1.2, 1.6, maroon, .3, 0)
    b += [slab(-.3, 6.9, -.4, 2.0, 5.75, 5.95, "#5a3a34"), slab(6.6, 6.7, -.1, 0, 0, 5.8, "#4a3a38"), body([(6.3, 5.6), (8.9, 5.6), (8.9, 8.0), (6.3, 6.4)], 2.6, 8.4, teal)]
    b += [slab(7.0, 8.9, 2.4, 5.0, 0, 3.2, "#c9ad70"), slab(7.4, 8.5, 2.34, 2.4, .3, 2.6, brick101), slab(6.9, 8.9, 1.0, 2.4, 3.1, 3.3, "#5a3a34")] + rail(6.95, 8.85, 1.06, 3.3, .95, ironb, .16) + pots(7.0, 8.7, 1.0, 3.7, 3, "#c86a70", "#5f8a44") + [slab(6.9, 8.9, 1.0, 1.12, 5.4, 5.55, "#5a3a34")] + posts((6.95, 8.75), 1.02, 5.5, "#5a3a34", .12, 3.3) + windows([(7.9, 1.2, 3.5, 5.2, 2)], "#6a3a30", 2.4)
    b += [slab(4.2, 6.2, -2.5, -2.0, 0, 1.3, "#c5c5bc"), shrub(3.2, -1.8, 1.2, .9, "#5f8038", "#d8c850")] + lane((-5.0, -2.4), (4.0, -2.7), "pales", "#7a5a40", REDB, (REDB, .2), 1.35, 2.6, "#a5563c", wide=.45) + lane((6.4, -2.8), (8.9, -2.8), "pales", "#7a4038", sandst, (sandst, .5), 1.45, 2.5, "#b5a088", wide=.45)
    au("440237054", "Żółty dom z żelaznymi schodami na piętro, ul. Wrzosowa 99",
       "the left half of a pair that has grown piece by piece: a corn-yellow block with a flat roof, and up to its first floor a long outside stair of black iron, coming down to the left from a gallery on dark red posts; between it and the neighbour a balcony full of plants under a gable painted sea-green.", [22.9564553, 53.8533568], 8.9, 13.9,
       colors(corn, "#5a4a48", "#6a3a30", "#c5a868", chimney="#a5503c"), 5.8, [par(0, 8.9, 2.0, 13.8, 5.8, 8.2, zinc101, corn, (.3, 0)), flat([.1, 6.8, .1, 3.0], "#5a4a48", 5.85)], b, party=True, low=[(6.82, 9.4, -.5, 2.4, .05)], chimneys=[(5.0, 4.6, 8.9)], outer=(), rear=[(2.4, 1.4, 1.4, 1.3), (6.4, 1.4, 1.4, 1.3)], facades=dict(left=holes((9.0, 1.2, 1.4, 1.3), (5.0, 1.2, 1.4, 1.3), (9.0, 1.2, 3.8, 1.2))), seen="the front", over=.1)
    b = [slab(2.3, 8.33, -.03, 0, 0, 3.05, brick101, pattern="brick"), slab(0, 2.3, 2.77, 2.8, 0, 3.2, "#c9ad70"), slab(1.0, 1.9, 2.7, 2.77, .3, 2.6, "#4a322c")] + windows([(5.3, 1.3, 1.4, 2.4, 2)], "#4a322c") + [slab(3.1, 7.6, .3, 4.0, 3.3, 5.0, corn), slab(2.9, 7.9, -.1, 5.0, 5.0, 5.18, "#5a4a48")] + windows([(4.4, 1.2, 3.5, 4.7, 2), (6.3, 1.2, 3.5, 4.7, 2)], "#6a3a30", .3)
    b += [dict(shape="loft", axis="d", rect_m=[1.9, 8.9, -.5, 3.4], from_m=2.95, to_m=5.4, ends_m=[[1.9, 8.9, 2.95, 3.08], [1.9, 8.9, 5.25, 5.38]], color=zinc101, top=zinc101), slab(.02, 2.28, 1.2, 2.8, 3.1, 3.3, "#5a3a34"), slab(0, 2.3, 1.2, 1.32, 5.4, 5.55, "#5a3a34")] + rail(.05, 2.25, 1.26, 3.3, .95, ironb, .16) + pots(.2, 2.0, 1.2, 3.7, 3, "#c86a70", "#5f8a44") + windows([(1.1, 1.3, 3.5, 5.2, 2)], "#6a3a30", 2.8)
    b += [body([(0, 5.6), (2.6, 5.6), (2.6, 6.4), (0, 8.0)], 2.6, 8.4, teal), pitch(-2.8, 6.2, 0, 8.05, 2.0, 8.6, zinc101), pitch(0, 8.05, 2.8, 6.2, 2.0, 8.6, zinc101), pitch(-2.8, 6.05, 0, 7.9, 1.95, 2.0, "#6a3a34", .3), pitch(0, 7.9, 2.8, 6.05, 1.95, 2.0, "#6a3a34", .3)]
    b += [dict(shape="loft", axis="d", rect_m=[8.4, 13.6, -.8, 4.0], from_m=2.4, to_m=3.6, ends_m=[[8.4, 13.6, 2.4, 2.52], [8.4, 13.6, 3.4, 3.52]], color="#a5523c", top="#a5523c")] + posts((13.3,), -.6, 2.4, "#5a3a34", .16) + posts((8.6,), -.6, 2.4, "#5a3a34", .16) + [shrub(2.6 + 1.2 * k, -1.4, 1.3, 1.1 + .3 * (k % 2), "#6a8a44", ("#e2e0d8", "#d87a4c", "#c84a5a")[k % 3]) for k in range(7)]
    b += lane((0, -2.8), (9.6, -2.9), "pales", "#7a4038", sandst, (sandst, .6), 1.45, 3.2, "#b5a088", wide=.45) + lane((9.6, -2.9), (15.0, -3.2), "pales", "#7a4038", None, None, 1.5, 2.7)
    au("198905433", "Dom z żółtą lukarną i blaszanym dachem, ul. Wrzosowa 101",
       "the right half of the pair with no. 99: a low front of dark wine-red brick under a sloping roof of blue-grey ribbed sheet, out of which stands a broad corn-yellow dormer with two windows; the shared balcony of plants at the left, a carport under red tiles at the right, a wall of rough sandstone block with brown-red pales.",
       [22.9563354, 53.8533892], 8.3, 14.3, colors(corn, zinc101, "#6a3a30", brick101, chimney="#a5604a"), 5.2, [par(0, 8.3, 2.8, 14.2, 5.2, 8.2, zinc101, corn, (0, .3))], b, party=True, low=[(2.3, 8.8, -.5, 2.8, 3.0), (-.5, 2.28, -.5, 2.8, .05)], chimneys=[(4.6, 5.0, 9.0)], outer=[(6.0, 1.3, 1.4, 1.3, "#6a3a30"), (9.6, 1.2, 1.4, 1.3, "#6a3a30"), (5.6, 1.4, 4.0, 1.4, "#6a3a30"), (9.2, 1.2, 4.0, 1.2, "#6a3a30"), (8.4, .8, 6.3, .6, "#6a3a30")], rear=[(2.4, 1.4, 1.4, 1.3), (6.0, 1.4, 1.4, 1.3)], seen="the front and the right gable, from no. 103", over=.1)
    # 103
    clinker, joint103, slate103 = "#8f4f3c", "#7a4434", "#2c2e32"
    b = windows([(4.2, .95, .7, 2.7, 1), (5.95, .95, .7, 2.7, 1)], slate103) + [slab(7.8, 9.2, -.05, 0, .1, 2.85, "#7a4a30"), slab(8.0, 8.5, -.08, -.05, .3, 2.6, "#5a6a70"), slab(9.3, 16.2, -2.9, 0, 0, 3.6, clinker, pattern="brick"), slab(9.15, 16.35, -3.05, .3, 3.6, 3.85, slate103)] + gate(12.75, 4.4, 2.6, "#26272b", d=-2.9, pattern=None) + [slab(10.55, 14.95, -3.0, -2.98, y, y + .04, "#3a3c42") for y in (.65, 1.3, 1.95)]
    b += [slab(9.24, 9.3, -1.7, -1.1, 1.9, 2.6, slate103), slab(-.3, 9.3, -.45, -.3, 3.2, 3.36, slate103)] + [shrub(t, -1.2, .9, 1.0, "#5a7a4a") for t in (3.2, 5.2, 6.8)] + [x for t in (-1.2, 2.6, 6.4) for x in (slab(t - .05, t + .05, -6.45, -6.35, 0, .9, "#6a5a4a"), dict(slab(t - .4, t + .4, -6.8, -6.0, .8, 1.6, "#4f7a34"), shape="sphere"))] + [slab(7.6, 8.3, -6.9, -6.3, 0, .95, "#6a4a40")]
    b += lane((-5.6, -7.4), (8.6, -7.4), "iron", "#2a2a2d", None, None, 1.45, 3.6) + lane((8.6, -7.4), (11.0, -7.4), "iron", "#2a2a2d", "#94553f", None, 1.5, 2.4, "#4a4a4e", wide=.7) + [slab(11.0, 13.6, -7.7, -7.2, 0, 1.6, "#94553f", pattern="brick"), slab(10.95, 13.65, -7.75, -7.15, 1.6, 1.7, "#4a4a4e")] + lane((13.6, -7.4), (19.4, -7.4), "iron", "#2a2a2d", None, None, 1.4, 5.8) + [slab(19.4, 20.4, -7.7, -7.1, 0, 1.6, "#94553f", pattern="brick")]
    au("1034202798", "Długi ceglany dom na końcu ulicy, ul. Wrzosowa 103",
       "the last house before the wood, new, long and low, all of red-brown face brick without a pattern: a graphite roof of flat tiles with its ridge along the street, two narrow windows down to the knees, a boarded recess for the door and a flat-roofed garage standing forward with a wide dark door; black "
       "bars between brick piers.", [22.9560245, 53.8534177], 17.0, 11.9, colors(clinker, slate103, slate103, joint103, chimney="#4a4a4e"), 3.55, [par(0, 17.0, 0, 11.9, 3.55, 7.0, slate103, clinker, (.35, .35))], b, party=False, walls="brick", plinth=.1, chimneys=[(11.0, 6.4, 7.8)], outer=[(4.0, 1.6, .3, 2.2, slate103), (8.4, 1.2, .9, 1.4, slate103)],
       rear=[(4.0, 2.4, .2, 2.3, slate103), (9.0, 2.4, .2, 2.3, slate103), (14.0, 1.4, .9, 1.4, slate103)], facades=dict(left=holes((4.0, 1.4, .9, 1.4, slate103), (8.0, 1.4, .9, 1.4, slate103))), over=.45)
