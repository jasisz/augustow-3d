"""Buildings that the map only now received, read off Street View (round thirty-four): houses, shops, halls and workshops, garages and sheds
whose outlines come from the land register or the GUGiK surface model (outlines.json). Eaves, ridges and slopes from the same surface model,
places along the walls read off the panoramas with the camera fitted to the outline. An outline traced from a roof takes in the eaves, so the
walls stand back inside it. What no picture shows is guessed and says so."""
from market import dates as _dates
from schematy8 import slab
from schematy11 import on
from schematy12 import colors, unlined
from schematy13 import face
from schematy15 import MONTHS, body, pitch, streets
from schematy16 import lane, side, spruce
from schematy17 import clump, tree
from schematy18 import grid, left
from schematy19 import steps
from schematy20 import cypress, settle
from schematy21 import net
from schematy23 import clear, joints
from schematy24 import blockwork, leaf, lit, wall
from schematy25 import foot
from schematy26 import stack, tent
from schematy27 import finish, gate, logs
from schematy29 import across, pipes, thujas
from schematy33 import LOW, gabled, levels, pent, plankdoor, planks, raised, roller, slope, writer

for _k, _v in (("2012-07", "July 2012"), ("2013-05", "May 2013"), ("2019-06", "June 2019"), ("2023-10", "October 2023")):
    MONTHS.setdefault(_k, _v)
DATES = {}
ATTACHED = {"gugik-760869-672552": ((-1, 9, -1, 6),)}                     # as in schematy33: parts out of the outline that keep to the floor of their building


def dates():
    built = {e["target"].removeprefix("building-").removeprefix("osm-way-") for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def entries(h):
    out = []
    street = streets(out, DATES)
    for part in PARTS:
        part(street)
    for e in unlined(out):
        way = e["target"].removeprefix("building-osm-way-")
        finish(e, {}, {})
        e["params"]["blocks"] = settle(clear(e["params"]["blocks"], e["params"]["colors"]))
        for box in ATTACHED.get(way, ()):
            for b in e["params"]["blocks"]:
                t0, t1, d0, d1 = b["rect_m"]
                if b.get("shape") not in ("bush", "cone") and box[0] <= (t0 + t1) / 2 <= box[1] and box[2] <= (d0 + d1) / 2 <= box[3]:
                    b["level"] = True
        if not way.isdigit():                                             # from the register or the survey, not from OpenStreetMap
            e["target"] = f"building-{way}"
    return out


def hall(t0, t1, d0, d1, eave, ridge, skin, roof, rib=None, *, axis="d", at=None, eave2=None, over=(.4, .5), step=.35, thick=.14, trim=None, **more):
    """A house or hall under two slopes with its fascia boards: `gabled` and, when `trim` is given, a board along each rake."""
    b = gabled(t0, t1, d0, d1, eave, ridge, skin, roof, rib, axis=axis, at=at, eave2=eave2, over=over, step=step, thick=thick, **more)
    if trim:
        e2 = eave if eave2 is None else eave2
        if axis == "t":
            m = (t0 + t1) / 2 if at is None else at
            kl, kr = (ridge - eave) / (m - t0), (ridge - e2) / (t1 - m)
            for d in (d0 - over[0], d1 + over[0] - .06):
                b += [pitch(t0 - over[1], eave - kl * over[1] - .1, m, ridge - .1, d - .03, d + .06, trim, .3), pitch(m, ridge - .1, t1 + over[1], e2 - kr * over[1] - .1, d - .03, d + .06, trim, .3)]
        else:
            m = (d0 + d1) / 2 if at is None else at
            kl, kr = (ridge - eave) / (m - d0), (ridge - e2) / (d1 - m)
            for t in (t0 - over[0], t1 + over[0] - .06):
                b += slope(t - .03, t + .06, d0 - over[1], m, eave - kl * over[1] - .11, ridge - .11, trim, over=(0, 0), thick=.3) + slope(t - .03, t + .06, m, d1 + over[1], ridge - .11, e2 - kr * over[1] - .11, trim, over=(0, 0), thick=.3)
    return b


def gable_bay(t0, t1, d0, d1, base, eave, ridge, skin, roof, rib=None, *, at=None, over=.3, trim=None, thick=.12, step=.35):
    """A cross gable over the front from the height `base`: its wall, two slopes that run back to d1, and the board along the rake."""
    m = (t0 + t1) / 2 if at is None else at
    kl, kr = (ridge - eave) / (m - t0), (ridge - eave) / (t1 - m)
    b = [body([(t0, base), (t1, base), (t1, eave), (m, ridge), (t0, eave)], d0, d1, skin)]
    lo, hi = eave - kl * over, eave - kr * over
    b += slope(t0 - over, m, d0 - over, d1, lo, ridge, roof, rib, axis="t", over=(0, 0), thick=thick, step=step) + slope(m, t1 + over, d0 - over, d1, ridge, hi, roof, rib, axis="t", over=(0, 0), thick=thick, step=step)
    if trim:
        b += [pitch(t0 - over, lo - .08, m, ridge - .08, d0 - over - .04, d0 - over + .02, trim, .26), pitch(m, ridge - .08, t1 + over, hi - .08, d0 - over - .04, d0 - over + .02, trim, .26)]
    return b


def extrude(p0, p1, section, color):
    """A solid that runs from p0 to p1 with a convex section given as (behind that line, height): a wall and a roof of any bearing."""
    long = ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    n = ((p0[1] - p1[1]) / long, (p1[0] - p0[0]) / long)
    return face((p1, (p1[0] + n[0], p1[1] + n[1])), section, color, out=0, near=-long)


def lattice(p0, p1, y0, y1, color, step=.3):
    """A trellis of crossed laths between two rails."""
    line, long, h = (p0, p1), ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5, y1 - y0
    b = [on(line, 0, long, y, y + .07, color, out=.03, near=-.03) for y in (y0, y1 - .07)] + [on(line, s, s + .07, y0, y1, color, out=.03, near=-.03) for s in (0, long - .07)]
    for k in range(int((long + h) / step)):
        a = -h + step * (k + .5)
        lo, hi = max(0, -a), min(h, long - a)                                       # one lath climbs to the right, its twin to the left
        if hi - lo > .1:
            b += [face(line, [(a + lo, y0 + lo), (a + lo + .06, y0 + lo), (a + hi + .06, y0 + hi), (a + hi, y0 + hi)], color, out=.015, near=0), face(line, [(long - a - lo - .06, y0 + lo), (long - a - lo, y0 + lo), (long - a - hi, y0 + hi), (long - a - hi - .06, y0 + hi)], color, out=0, near=-.015)]
    return b


def garage(line, s, w, y1, color, groove, frame=None, y0=.03, n=5):
    """A sectional door as wide as a car or two, with level joints."""
    return roller(line, s, w, y0, y1, color, groove, case=frame, step=(y1 - y0) / n)


def old_spruce(t, d, wide, high, clear_):
    """A tall spruce whose lower branches are gone: a bare trunk and six drooping tiers."""
    n, h = 6, high - clear_
    return [slab(t - .16, t + .16, d - .16, d + .16, 0, clear_ + .3 * h, "#7a6454")] + [dict(rect_m=[round(v, 3) for v in (t + x - w, t + x + w, d - x - w, d - x + w)], from_m=round(clear_ + h * k / (n + .8), 2), to_m=round(clear_ + h * min(1, (k + 2.1) / (n + .8)), 2), shape="cone", color=("#4b6646", "#54704d", "#425c3e")[k % 3])
                                                                                          for k in range(n) for w in [wide / 2 * (1 - .8 * k / n)] for x in [(.12, -.1, .07, -.08, .04, 0)[k]]]


# ------------------------------------------------------------------------------------------------------------------------------------ houses
DATES.update({
    "bdot-f4379a0d-b5ce-44c5-b38e-25340f8cdc4a": (2020, 2024, "bungalow under a graphite tiled hipped roof, just finished in September 2024"),
    "bdot-105f97cc-5606-4b6a-8633-bbbafb18ab2c": (2012, 2022, "timber house of two wings under green tiles"),
    "bdot-3099079c-b59c-4a97-8c0e-e3c31892be0a": (2012, 2020, "white house under dark tiles, built against an older one"),
    "bdot-51aabec9-e4ea-48c1-89ad-6b8732e64488": (2012, 2022, "modern house with a broad gable and a glazed corner box"),
    "bdot-1fdcc428-d3ce-24ad-e053-ca2ba8c0e5de": (1990, 2005, "house with a balcony let into one half of its gable"),
    "bdot-7bba6f2b-92db-4238-b7a9-56779678f87b": (1985, 2005, "house of two gables in green and lavender render"),
})


def homes(street):
    """Houses of Glinki, Studzieniczna, Jasna, Kwaśna, Kozi Rynek and Jabłoniowa."""
    put = writer(street, "ulica Glinki", "2024-09")
    grey, joint, band, tile, wave, black, stone, dark = "#b9bac0", "#a3a4ab", "#dcdde1", "#3d4148", "#33363d", "#26282b", "#8b8480", "#2e3136"
    G, W, R, E = wall(6.9), wall(5.1, 5.0, 10.4), ((15.5, 5.0), (15.5, 14.6)), wall(3.5, 6.2, 6.9)
    b = [slab(0, 6.9, 0, 6.2, LOW, 2.5, grey), slab(0, 15.5, 5.0, 14.6, LOW, 3.42, grey), slab(0, 9.6, 14.6, 18.9, LOW, 3.42, grey), slab(-.35, 9.4, -.35, 5.9, 2.36, 3.25, band), slab(-.2, 9.25, -.2, 5.9, 3.25, 3.3, "#8a8c90")]
    b += [tent([(-.55, 4.45), (16.05, 4.45), (16.05, 15.15), (-.55, 15.15)], [(4.7, 9.8), (10.8, 9.8)], 3.3, 7.15, tile, under=dark), tent([(-.55, 9.0), (10.15, 9.0), (10.15, 19.45), (-.55, 19.45)], [(4.8, 9.8), (4.8, 14.1)], 3.3, 7.13, tile, under=dark)]
    k = 3.85 / 5.35                                                                            # the waves of the tiles down the street slope
    b += [q for i in range(30) for t in [-.1 + .55 * i] for d in [min(9.7, 4.45 + min(t + .55, 16.05 - t) * 5.35 / 5.25)] if d > 4.9 for q in slope(t, t + .05, 4.45, d, 3.31, 3.31 + k * (d - 4.45), wave, over=(0, 0), thick=.05)]
    b += garage(G, 2.75, 5.0, 2.06, dark, "#212327") + joints(G, 0, 6.9, [1.2], joint, .012, .02) + [on(((6.9, 0), (6.9, 6.2)), .1, 6.1, 0, 2.36, stone, out=.03)] + joints(((6.9, 0), (6.9, 6.2)), .1, 6.1, [.4 * n for n in range(1, 6)], "#7a7470", .04, .02)
    b += leaf(E, 1.55, 1.05, .1, 2.35, black, black) + [on(E, .4, .9, .1, 2.35, "#39424a", out=.05), on(E, 2.25, 3.4, 0, 2.6, "#5b5552", out=.03), on(E, 0, .3, 0, 2.6, "#5b5552", out=.03)] + [slab(9.0, 9.36, d, d + .36, LOW, 2.36, band) for d in (-.3, 1.3, 2.9)]
    b += [on(W, .35, 3.6, .75, 2.55, "#77726f", out=.03)] + lit(W, [(1.95, 2.75, 1.0, 2.4, 2)], black, out=.05, glass="#6a727a") + joints(W, 0, 5.1, [1.2, 2.4], joint, .012, .02) + [on(W, s, s + .02, 0, 3.4, joint, out=.012) for s in (4.0,)]
    b += lit(R, [(2.6, 1.8, 1.0, 2.3, 2), (6.8, 1.8, 1.0, 2.3, 2)], black, out=.04) + stack(2.2, 8.4, 5.5, 7.85, dark, .95, .55, cap=black) + stack(8.8, 9.2, 6.3, 8.3, dark, .95, .55, cap=black) + pipes([(10.5, 4.8), (15.6, 4.8)], 3.3, dark, .09)
    put("bdot-f4379a0d-b5ce-44c5-b38e-25340f8cdc4a", "Parterowy dom pod grafitowym dachem, ul. Glinki", "a bungalow under a hipped roof of graphite tiles with two square black chimneys; in front of its left half a flat garage and the entrance share one broad white band that three white fins carry at the corner, a dark sectional door is under it, and to the right the main wall steps out of the roof's shade with a wide black-framed window. Light grey panels everywhere. The garden was not yet laid out and the building site's odds and ends are left out.",
        [22.9560466, 53.8478395], 15.6, 18.9, colors(grey, tile, black, "#7a7672", door=black, chimney=dark), b, cap=[2, 9, 7, 16], seen="the front and, from the right, the corner with the wide window")

    put = writer(street, "ulica Studzieniczna", "2024-08")
    pine, tones, tile, wave, rim, frame, base = "#a8683f", ("#ad6d42", "#a4643b", "#b07148", "#9f603a"), "#4b8a63", "#3f7855", "#2f6a47", "#5d3424", "#a9a49c"
    F, L, R, L2 = wall(10.2), left(6.5), side(10.2, 6.5), ((0, 14.8), (0, 6.5))
    b = [slab(.05, 10.15, .05, 6.45, LOW, 1.03, base), slab(.05, 6.55, 6.4, 14.75, LOW, 1.03, base)]
    b += [across(0, 10.2, [(0, 1.01), (6.5, 1.01), (6.5, 3.75), (3.25, 7.05), (0, 3.75)], pine), body([(0, 1.01), (6.6, 1.01), (6.6, 3.95), (3.3, 6.95), (0, 3.95)], 6.4, 14.8, pine)]
    b += slope(0, 10.2, -.5, 3.25, 3.25, 7.05, tile, wave, over=(.45, 0), thick=.13, step=.42) + slope(0, 10.2, 3.25, 7.0, 7.05, 3.25, tile, wave, over=(.45, 0), thick=.13, step=.42) + slope(-.45, 3.3, 5.6, 15.25, 3.54, 6.95, tile, wave, axis="t", over=(0, 0), thick=.13, step=.42) + slope(3.3, 7.05, 5.6, 15.25, 6.95, 3.54, tile, wave, axis="t", over=(0, 0), thick=.13, step=.42)
    b += levels(F, 0, 10.2, 1.0, 3.7, tones, .2) + levels(L, 0, 6.5, 1.0, 3.7, tones, .2) + levels(R, 0, 6.5, 1.0, 3.7, tones, .2) + levels(L2, 0, 8.3, 1.0, 3.9, tones, .2)
    for q, w in ((L, 6.5), (R, 6.5)):                                                           # the boards of the gables, shorter with every row
        b += [on(q, (y - 3.7) * .985, w - (y - 3.7) * .985 - .1, y, y + .185, tones[(n * 5 + n // 3) % 4], out=.03 + .006 * (n * 7 % 3)) for n in range(15) for y in [3.72 + .2 * n]]
        b += [face(q, [(-.5, 3.1), (0, 3.6), (w / 2, 6.95), (w / 2, 7.2), (-.5, 3.38)], rim, out=.5, near=.42), face(q, [(w / 2, 6.95), (w, 3.6), (w + .5, 3.1), (w + .5, 3.38), (w / 2, 7.2)], rim, out=.5, near=.42)]
    b += lit(F, [(3.65, 1.4, 2.15, 3.25, 2), (7.85, 1.4, 2.15, 3.25, 2)], frame, case="#8a4f30", wide=.1, out=.07) + lit(L, [(3.25, 1.0, 4.0, 5.95, 1), (4.2, .75, 2.5, 3.0, 1)], frame, case="#8a4f30", wide=.1, out=.07) + lit(L2, [(4.0, 1.35, 2.25, 3.3, 2)], frame, case="#8a4f30", wide=.1, out=.07)
    b += lit(R, [(1.45, .9, 2.4, 3.2, 1)], frame, case="#8a4f30", wide=.1, out=.07) + leaf(R, 4.2, 1.0, 1.1, 3.1, "#6d4a34", frame) + [slab(10.2, 12.2, 3.2, 5.6, .8, 1.0, "#8d8a84")] + grid(((12.15, 3.25), (12.15, 5.55)), 0, 2.3, 1.0, .9, "boards", "#7a5a44") + steps(10.3, 11.8, 1.7, 3.2, 1.0, 5, "#8d8a84")
    b += stack(8.3, 3.6, 6.4, 7.95, "#4a4642", .55, .5) + [slab(-.4, 10.6, -.62, -.5, 3.14, 3.27, rim)] + pipes([(-.12, -.12), (10.3, -.12)], 3.2, frame, .09)
    b += lane((-4.0, -5.6), (3.4, -3.9), "pales", "#5b6f4e", None, None, 1.35, 2.4) + lane((3.4, -3.9), (13.5, -1.6), "pales", "#5b6f4e", None, None, 1.35, 2.4) + [q for t, d, h in ((-1.6, -2.6, 2.2), (-.2, -2.4, 2.8), (1.4, -2.5, 2.1), (5.6, -2.0, 1.7)) for q in cypress(t, d, .9, h, ("#5a7a44", "#66884e", "#4e6c3a"))]
    put("bdot-105f97cc-5606-4b6a-8633-bbbafb18ab2c", "Drewniany dom pod zieloną dachówką, ul. Studzieniczna", "a timber house of honey-brown level boards on a grey foot, two wings under steep green tiles that meet at a right angle: the front wing lies along the street with two small brown windows, its left gable has a tall loft window over a little one, and steps and a deck lead to the door on the right. Green pales along the road. Oaks and a spruce hide the middle of the front.",
        [23.0995642, 53.8578334], 10.2, 14.8, colors(pine, tile, frame, base, chimney="#4a4642"), b, cap=[4, 9, 2.5, 4], seen="the front, the left gable and part of the right one")

    put = writer(street, "ulica Jasna", "2024-09")
    white, tile, wave, brown, dark = "#ece9e8", "#4a4648", "#3e3a3c", "#6b4632", "#3b3a3a"
    F, L, F2 = wall(5.9, 0, 4.5), ((0, 10.0), (0, .6)), wall(4.5, .6)
    b = [across(4.5, 10.4, [(0, LOW), (10.0, LOW), (10.0, 5.2), (5.7, 8.85), (0, 4.45)], white), across(0, 4.5, [(.6, LOW), (10.0, LOW), (10.0, 5.2), (5.7, 8.85), (.6, 4.9)], white)]
    b += slope(4.3, 10.4, -.5, 5.7, 4.05, 8.87, tile, wave, over=(0, 0), thick=.13, step=.45) + slope(-.45, 4.3, .1, 5.7, 4.5, 8.86, tile, wave, over=(0, 0), thick=.13, step=.45) + slope(-.45, 10.4, 5.7, 10.5, 8.87, 4.8, tile, wave, over=(0, 0), thick=.13, step=.45)
    b += [slab(4.3, 10.4, -.62, -.5, 3.96, 4.1, dark), slab(-.45, 4.3, -.02, .1, 4.42, 4.56, dark)] + pipes([(4.35, -.1), (10.25, -.12)], 4.0, dark, .09)
    b += lit(F2, [(1.35, 1.6, 1.05, 2.6, 1)], dark, out=.04, glass="#a9a59b") + [on(F2, 2.2, 3.0, 1.0, 2.65, brown, out=.05)] + lit(F, [(5.0, 1.45, .95, 2.65, 1)], dark, out=.04, glass="#5a666c") + [on(F, 1.45, 2.65, .05, 3.0, brown, out=.05), on(F, 1.9, 2.6, .1, 2.5, dark, out=.07)]
    b += lit(L, [(7.4, 1.3, 1.0, 2.3, 2), (3.5, 1.3, 1.0, 2.3, 2), (4.3, 1.2, 5.3, 6.6, 2)], dark) + stack(6.8, 4.4, 7.2, 9.75, "#3a3d42", .55, .55, cap=dark) + slope(8.3, 9.1, 1.6, 2.9, 5.72, 6.73, "#aebbc4", over=(0, 0), thick=.18)
    b += [slab(5.4, 7.6, -1.4, 0, LOW, .08, "#a7a29b")] + [q for t, d, w, h in ((-.3, -2.4, 1.1, 4.0), (5.0, -2.7, 1.3, 4.0)) for q in cypress(t, d, w, h)] + spruce(2.6, -2.4, 1.6, 2.2, "#7a9678") + clump(9.4, -.9, 1.6, .7, "#5c7a40", "#6d8c4c") + lane((-2.5, -6.0), (10.0, -6.0), "iron", "#2b2a2c", "#6e4a3c", ("#8d857c", .35), 1.35, 4.1)
    put("bdot-3099079c-b59c-4a97-8c0e-e3c31892be0a", "Biały dom przyrośnięty do starszego, ul. Jasna", "a neat white house under a steep roof of dark tiles, built on to the side of an older pinkish one: the left third of its front stands a little back, there a wide obscured window with a brown panel beside it; to the right a door in a tall brown surround and one more dark-framed window, a skylight and a black chimney on the roof. Tall thujas stand before it behind an iron fence with brick piers.",
        [22.9673925, 53.8511112], 10.4, 10.0, colors(white, tile, dark, "#bdb6ae", door=dark, chimney="#3a3d42"), b, cap=[2, 9, 4, 7], seen="the front and the left gable from afar")

    put = writer(street, "ulica Kwaśna", "2024-09")
    white, low, line_, slate, seam, brown, dark, wood = "#dedcd9", "#a5a7b0", "#93959e", "#484e58", "#3c424b", "#3b2b27", "#33363c", "#6f4531"
    F, R, L = wall(10.8, 0, 2.85), ((13.65, 0), (13.65, 7.2)), ((2.85, 7.2), (2.85, 0))
    b = hall(2.85, 13.65, 0, 7.2, 4.85, 9.15, white, slate, seam, axis="t", at=8.25, over=(.75, .65), step=.5, trim=dark)
    b += [on(q, 0, n, LOW, 3.22, low, out=.02) for q, n in ((F, 10.8), (R, 7.2), (L, 7.2))] + [on(F, 0, 10.8, y, y + .03, line_, out=.036) for y in (1.0, 1.75, 2.5, 3.2)]
    b += lit(F, [(2.4, .85, 4.42, 5.5, 1), (5.05, .75, 4.5, 5.68, 1), (7.55, 1.12, 4.6, 5.85, 1), (2.4, .65, 2.3, 2.98, 1), (4.9, 1.15, 1.9, 3.0, 1)], brown, out=.05, glass="#8c959b", sill=brown) + [on(F, 5.5, 8.15, 1.9, 3.02, wood, out=.05)] + lit(F, [(9.05, 1.95, .85, 3.0, 1)], brown, out=.06, glass="#9aa3a6")
    b += [on(F, s - .13, s + .13, 6.75, 7.0, "#4d4a48", out=.1) for s in (4.4, 6.4)] + [slab(-.1, 2.86, 3.0, 7.2, 3.05, 6.45, white), slab(-.3, 2.86, 2.75, 7.4, 6.42, 6.62, dark), slab(-.1, 2.86, 3.0, 7.2, LOW, 3.05, low), slab(-.1, 2.86, .5, 3.0, 3.05, 3.25, "#c7c6c3")]
    P = wall(2.95, 3.0, -.1)
    b += lit(P, [(.95, 1.55, 3.4, 6.0, 2)], brown, out=.04, glass="#7d8a92") + [on(P, .05, 1.8, 1.95, 2.9, wood, out=.04)] + leaf(P, 2.35, .85, .05, 2.15, "#4a4644", dark) + grid(((-.05, .55), (2.85, .55)), 0, 2.9, 3.25, 1.0, "boards", dark) + grid(((-.05, 3.0), (-.05, .55)), 0, 2.45, 3.25, 1.0, "boards", dark)
    b += lit(((-.1, 7.2), (-.1, 3.0)), [(2.6, 1.5, 3.4, 6.0, 1), (2.4, 1.6, 1.95, 2.8, 2)], brown, out=.04, glass="#7d8a92")
    b += [slab(10.9, 13.72, 1.5, 6.1, 4.6, 6.1, white), slab(10.7, 13.95, 1.3, 6.3, 6.1, 6.32, slate)] + lit(((13.72, 0), (13.72, 7.2)), [(2.7, 1.0, 3.3, 5.6, 1), (4.7, 1.0, 3.3, 5.6, 1)], dark, out=.04) + [q for s in (2.7, 4.7) for q in grid(((13.8, s - .6), (13.8, s + .6)), 0, 1.2, 3.3, .95, "iron", dark)]
    b += slope(9.0, 10.8, .5, 6.8, 8.7, 7.27, "#2f3a4c", axis="t", over=(0, 0), thick=.2) + stack(8.6, 5.6, 8.4, 9.95, "#e2e0dc", .55, .5) + [slab(13.7, 16.4, 1.0, 6.4, 2.45, 2.6, "#e9e8e5")] + [slab(16.15, 16.35, d, d + .2, 0, 2.45, "#e9e8e5") for d in (1.1, 3.6, 6.1)] + pipes([(13.8, -.12), (2.7, -.12)], 4.6, dark, .1)
    b += grid(((3.4, -.75), (7.4, -.75)), 0, 4.0, .1, 1.0, "boards", dark) + [q for t, w, h in ((8.75, .6, 2.1), (10.2, .95, 2.5)) for q in cypress(t, -1.0, w, h, ("#5f7a56", "#6b8762", "#54704c"))]
    b += [q for a, z in ((-2.2, 2.0), (2.5, 7.4), (7.9, 12.8), (13.3, 18.2)) for q in lane((a, -3.4), (z, -3.4), "slats", "#3a3d44", None, ("#b9b4ad", .25), 1.45, 6.0)] + [slab(t - .25, t + .25, -3.6, -3.2, LOW, 1.65, "#c9c4bd") for t in (-2.4, 2.25, 7.65, 13.05, 18.45)]
    put("bdot-51aabec9-e4ea-48c1-89ad-6b8732e64488", "Nowoczesny dom z przeszklonym narożnikiem, ul. Kwaśna 11", "a modern house on the corner of Kopernika that turns a broad gable to Kwaśna, white above and grooved lavender grey below, under deep dark eaves: three small windows upstairs, below them a brown panel between a window and a tall glazed door; at the left a flat-roofed glazed box over the entrance with a balcony, on the right slope a white box with two French windows, solar panels and a white pergola. Fence of dark slats between pale piers.",
        [22.9738900, 53.8452161], 14.6, 7.2, colors(white, slate, brown, low, door="#4a4644", chimney="#e2e0dc"), b, cap=[7, 9.5, 1, 6], seen="the front, the left corner and the right side")

    put = writer(street, "ulica Kozi Rynek", "2012-07")
    lilac, wine, wave, board, frame, sill = "#a7a2ad", "#6d3b38", "#5e312f", "#5d3a2e", "#3f2a28", "#8b8590"
    F, C, R, L = wall(4.4, 0, 4.6), wall(4.6, 1.2), side(9.0, 9.9), left(10.4)
    b = [body([(4.6, LOW), (9.0, LOW), (9.0, 4.75), (4.9, 8.55), (4.6, 8.3)], 0, 9.9, lilac), body([(0, LOW), (4.6, LOW), (4.6, 8.3), (0, 4.75)], 1.2, 10.4, lilac), slab(0, .22, 0, 1.2, LOW, 4.9, lilac)]
    b += slope(-.5, 4.9, -.45, 10.8, 4.4, 8.6, wine, wave, axis="t", over=(0, 0), thick=.13, step=.4) + slope(4.9, 9.55, -.45, 10.3, 8.6, 4.25, wine, wave, axis="t", over=(0, 0), thick=.13, step=.4) + [pitch(-.5, 4.3, 4.9, 8.5, -.5, -.44, wine, .28), pitch(4.9, 8.5, 9.55, 4.15, -.5, -.44, wine, .28)]
    b += [face(wall(4.6, .3), [(2.1, 6.05), (4.55, 6.05), (4.55, 8.1), (4.5, 8.1)], board, out=.05)] + [face(wall(4.6, .24), [(2.1 + 1.25 * (y - 6.05), y), (4.55, y), (4.55, y + .02), (2.12 + 1.25 * (y - 6.05), y + .02)], "#4c2f25", out=.02) for y in (6.3, 6.55, 6.8, 7.05, 7.3, 7.55)] + [slab(0, 4.6, 0, 1.2, 3.75, 3.95, sill)] + grid(((.25, .06), (4.58, .06)), 0, 4.33, 3.95, .95, "iron", "#54504f")
    b += lit(C, [(3.3, 1.5, 4.0, 5.9, 2), (3.3, 1.6, 1.0, 3.5, 2)], frame, out=.05) + lit(F, [(1.95, 1.6, 4.7, 5.88, 2)], frame, out=.05, sill=frame) + [on(F, 1.35, 2.95, 1.0, 3.6, frame, out=.05), on(F, 1.45, 2.15, 1.05, 3.5, "#6a3b30", out=.07), on(F, 2.3, 2.85, 1.05, 3.5, "#5a666c", out=.07)]
    b += lit(R, [(2.2, 1.4, 1.9, 3.3, 2), (6.4, 1.4, 1.9, 3.3, 2)], frame, sill=frame) + lit(L, [(5.0, 1.4, 1.9, 3.3, 2)], frame, sill=frame) + stack(3.4, 3.4, 6.6, 9.2, "#8d5240", .75, .55, pattern="brick") + stack(3.0, 7.4, 6.4, 9.1, "#8d5240", .75, .55, pattern="brick")
    b += [slab(.2, 6.9, -2.0, 1.2, LOW, 1.0, "#6b5a50", top="#8a7466"), slab(.1, 7.0, -2.1, 1.2, .92, 1.04, "#5b4a42")] + [slab(6.0, 7.4, -2.0 - .3 * (k + 1), -2.0 - .3 * k, LOW, 1.0 - .2 * (k + 1), "#a7a3a2") for k in range(4)] + [slab(1.6 + .7 * k, 2.0 + .7 * k, -1.95, -1.7, 1.04, 1.2, "#b06a48") for k in range(6)] + foot((R,), .9, "#6d5a5a")
    b += [q for k in range(10) for q in clump(-3.4 + 1.55 * k, -5.8, 1.7, 1.0, "#5d7f3c", "#6d8f48")] + lane((-4.0, -7.4), (11.6, -7.4), "pales", "#2f5d47", None, None, 1.15, 2.6)
    put("bdot-1fdcc428-d3ce-24ad-e053-ca2ba8c0e5de", "Liliowy dom z wciętym balkonem, ul. Kozi Rynek", "a house in lavender-grey render with its steep gable to the street: the right half stands forward with a window over a glazed door, the left half is let in behind a balcony with an iron rail, and the peak above it is closed with dark boards. A terrace of planks with flower pots runs along the front, thujas and dark green pales close the garden. The left side stands close to its neighbour and is guessed.",
        [22.9985114, 53.8399049], 9.0, 10.5, colors(lilac, wine, frame, "#6d5a5a", chimney="#8d5240"), b, cap=[3.5, 6, 3, 8], seen="the whole front and the right side at a slant")

    put = writer(street, "ulica Jabłoniowa", "2024-08")
    green, lav, roof, wave, dark, brick = "#98ab7c", "#a89fae", "#6f5549", "#604940", "#3a302e", "#7a4a3c"
    F, L, R = wall(9.5), left(9.1), side(9.5, 7.6)
    b = [across(0, 9.5, [(0, LOW), (9.1, LOW), (9.1, 4.6), (4.6, 7.2), (0, 3.75)], green)] + slope(-.35, 9.85, 4.6, 9.5, 7.2, 4.37, roof, wave, over=(0, 0), thick=.14, step=.3) + slope(-.35, 9.85, 1.6, 4.6, 4.95, 7.2, roof, wave, over=(0, 0), thick=.14, step=.3)
    b += [q for a, z, d in ((-.35, 1.0, -.35), (3.4, 4.2, -.08), (4.2, 5.2, .05), (9.1, 9.85, -.3)) for q in slope(a, z, d, 1.6, 3.75 + .75 * d, 4.95, roof, wave, over=(0, 0), thick=.14, step=.3)] + gable_bay(4.1, 9.5, -.02, 4.4, 2.9, 3.7, 7.25, green, roof, wave, at=6.75, over=.3, trim=dark) + gable_bay(.95, 3.45, -.02, 3.6, 2.9, 5.2, 6.35, green, roof, wave, at=2.2, over=.3, trim=dark)
    b += [on(q, 0, n, LOW, 2.88, lav, out=.03) for q, n in ((F, 9.5), (L, 9.1), (R, 7.6))] + lit(F, [(2.15, 1.35, 3.72, 5.0, 2), (6.9, 1.65, 3.75, 5.35, 2)], dark, out=.05, glass="#7f7a7c") + lit(F, [(6.45, 1.75, .45, 1.62, 3)], "#4a3f3c", out=.05, glass="#3a3a3c")
    b += [on(F, 6.45 - .8 + .2 * k, 6.45 - .78 + .2 * k, .45, 1.62, "#2f2c2c", out=.12) for k in range(9)] + [face(F, [(5.45, 1.75), (7.45, 1.75), (7.3, 1.95), (6.45, 2.03), (5.6, 1.95)], "#97909c", out=.05)] + lit(L, [(4.5, 1.2, 1.0, 2.3, 2)], dark) + lit(R, [(3.6, 1.2, 1.0, 2.3, 2)], dark) + stack(4.35, 4.9, 6.2, 8.2, brick, .6, .55, pattern="brick") + [slab(-.4, .7, -.48, -.35, 3.34, 3.46, dark)]
    b += lane((.3, -3.4), (9.8, -3.4), "pales", "#8d7a68", None, None, 1.25, 2.4) + lane((9.8, -.4), (14.5, -.4), "boards", "#4d3a33", None, None, 1.9, 2.4) + [q for t, d, w, h in ((8.0, -4.6, 1.6, 1.3), (1.5, -4.4, 1.2, .8), (4.2, -4.5, 1.2, .9)) for q in clump(t, d, w, h, "#7f9a48", "#8fa856")]
    put("bdot-7bba6f2b-92db-4238-b7a9-56779678f87b", "Zielono-liliowy dom z dwoma szczytami, ul. Jabłoniowa", "a small house painted in two halves, dull lavender below and moss green above, with two gables over one front: a big steep one with a dark window under a brown roof and a narrow one for a dormer beside it; under the big gable a barred cellar-like window beneath a flat plaster arch. Weathered pales before it, a dark board fence to the right. The left side is hidden by the wooden house next door.",
        [22.9626451, 53.8495211], 9.5, 9.1, colors(green, roof, dark, lav, chimney=brick), b, cap=[2, 8, 3.5, 6], seen="the front and the beginning of the right side")



DATES.update({
    "bdot-cf7cf4cc-c46e-43f5-8b3a-e96fd1b65559": (2010, 2022, "white house added to the end of an old one, all under one new sheet roof"),
    "bdot-04b1e37d-3342-4472-a220-e564d2d886a4": (2000, 2018, "wing of offices under a hipped roof with two dormers"),
    "bdot-78ab7298-61a6-439f-b64e-725849bc6c55": (2016, 2024, "tall narrow house of three storeys set askew to its plot"),
    "bdot-a1a63ed1-f430-454c-a81b-6a554f818832": (1980, 1998, "right half of a house over a basement garage, reroofed and rendered later"),
    "247013798": (1980, 1998, "left half of a house over a basement garage, reroofed and rendered later"),
})


def house_under_spruce(a, b, x, z):
    """The house at Nowomiejska 37, mapped in two pieces, between a and b metres from the seam; the piece starts at x and its front at z."""
    white, roof, seam, brown, base, dark = "#e7e5e4", "#6b5f5c", "#574d4b", "#54332a", "#8d8a88", "#3f3331"
    F = wall(b - a, z, x + a)
    out = [across(x + a, x + b, [(z, LOW), (z + 8.7, LOW), (z + 8.7, 5.0), (z + 4.25, 8.45), (z, 5.0)], white), on(F, 0, b - a, LOW, 1.45, base, out=.03)]
    p, q = x + a - (.45 if a < 0 else 0), x + b + (.45 if b > 0 else 0)
    out += slope(p, q, z - .5, z + 4.25, 4.6, 8.46, roof, seam, over=(0, 0), thick=.13, step=.42) + slope(p, q, z + 4.25, z + 9.2, 8.46, 4.6, roof, seam, over=(0, 0), thick=.13, step=.42) + [slab(p, q, z - .62, z - .5, 4.5, 4.66, dark)]
    out += [slab(p + .1, q - .1, z - .14, z - .1, y, y + .03, "#4a4240") for y in (5.2, 5.38)] + [slab(t, t + .03, z - .14, z - .1, 5.0, 5.4, "#4a4240") for k in range(int((q - p) / .3)) for t in [p + .15 + .3 * k]]
    return out, F


def homes_two(street):
    """Houses of Nowomiejska, Partyzantów and Nad Nettą."""
    put = writer(street, "ulica Nowomiejska", "2024-08")
    white, grey, tin, seam, brown, dark = "#e9e7e5", "#a3a09f", "#54575d", "#43464c", "#5d3a30", "#3b3a3c"
    F, R, L = wall(8.8), side(8.8, 6.7), left(9.1)
    b = [across(3.9, 8.8, [(0, LOW), (6.7, LOW), (6.7, 5.45), (3.7, 7.75), (0, 5.45)], white), across(0, 3.9, [(0, LOW), (9.1, LOW), (9.1, 6.35), (3.7, 7.75), (0, 5.45)], white)]
    b += slope(-.1, 9.0, -.3, 3.7, 5.26, 7.76, tin, seam, over=(0, 0), thick=.12, step=.5) + slope(3.9, 9.0, 3.7, 7.0, 7.76, 5.22, tin, seam, over=(0, 0), thick=.12, step=.5) + slope(-.1, 3.95, 3.7, 9.4, 7.76, 6.27, tin, seam, over=(0, 0), thick=.12, step=.5) + [slab(-.1, 9.0, -.42, -.3, 5.16, 5.3, dark)]
    b += [on(R, 0, 6.7, LOW, 5.45, grey, out=.02), face(R, [(0, 5.4), (6.7, 5.4), (3.7, 7.7)], grey, out=.02), face(R, [(-.3, 5.1), (0, 5.33), (3.7, 7.62), (3.7, 7.9), (-.3, 5.42)], "#d9d8d6", out=.2, near=.1), face(R, [(3.7, 7.62), (6.7, 5.3), (7.0, 5.08), (7.0, 5.38), (3.7, 7.9)], "#d9d8d6", out=.2, near=.1), on(F, 0, 8.8, LOW, .35, "#8f8d8b", out=.03)]
    b += lit(F, [(3.64, 1.3, 3.45, 4.75, 1), (3.64, 1.3, .55, 1.75, 1), (.42, .72, 1.85, 3.02, 1), (1.36, .7, 1.5, 3.0, 1), (5.98, .85, .5, 3.25, 1), (6.92, .6, 1.5, 3.25, 1)], brown, out=.05, glass="#7d888e")
    for s in (.62, 6.63):                                                                        # the slit windows that run up into the roof
        b += [on(F, s - .5, s + .5, 4.6, 5.9, dark, out=.06), on(F, s - .38, s + .38, 4.7, 5.85, "#8d9ba6", out=.08)] + slope(s - .5, s + .5, -.06, 1.35, 5.92, 6.62, "#aebcc6", over=(0, 0), thick=.12)
    b += [on(F, s - .07, s + .07, 1.95, 2.25, "#4a4a4c", out=.12) for s in (3.95, 8.1)] + pipes([(2.55, -.12), (8.7, -.12)], 5.2, dark, .1) + stack(8.3, 3.7, 7.2, 8.75, "#6d6e70", .95, .6, cap="#4a4b4d") + [slab(t - .08, t + .08, 3.1, 3.26, 7.2, 8.25, dark) for t in (3.6, 4.0)] + [slab(-.5, -.05, .5, 1.3, y, y + .7, "#d5d6d6") for y in (3.2, 4.1)]
    b += [tent([(-.9, -4.6), (2.7, -4.6), (2.7, -1.3), (-.9, -1.3)], [(.85, -2.95), (.95, -2.95)], 2.15, 3.0, "#6a6d74")] + [slab(t - .04, t + .04, d - .04, d + .04, 0, 2.2, "#3a3a3c") for t in (-.75, 2.55) for d in (-4.45, -1.45)]
    b += lane((-1.5, -5.9), (7.6, -5.9), "boards", "#55803f", None, None, 1.55, 2.5) + [slab(7.65, 8.95, -6.1, -5.7, LOW, 1.65, "#dedcd8"), slab(7.6, 9.0, -6.15, -5.65, 1.65, 1.8, "#6d4a3f")] + gate((9.0, -5.9), (10.5, -5.9), 1.7, "#2f2c2c") + gate((10.55, -5.9), (12.1, -5.9), 1.7, "#2f2c2c") + clump(8.6, -4.9, .9, .9, "#c9b040", "#7f9a48")
    put("bdot-cf7cf4cc-c46e-43f5-8b3a-e96fd1b65559", "Biały dom pod nową blachą, ul. Nowomiejska", "a white house grown on to the end of an old low one and roofed with it in dark standing seam, its bare right gable in grey render: brown-framed windows of four different sizes, a glazed garden door, and two slit windows that break through the eave and run on up the roof as skylights. A grey garden tent and a fence covered in artificial green before it, an iron gate on the right.",
        [22.9679336, 53.8513253], 8.8, 9.1, colors(white, tin, brown, "#8f8d8b", chimney="#6d6e70"), b, cap=[1, 3, 2, 6], seen="the front and the right gable")

    put = writer(street, "ulica Partyzantów", "2024-08")
    white, grey, tin, seam, dark, blind, pale = "#eceaea", "#a5a5a9", "#5b5e60", "#484b4d", "#3f4245", "#c3cbd0", "#b7b8b9"
    F, G, R = wall(8.0), wall(8.0, .35), side(8.0, 9.7)
    b = [slab(0, 7.9, .35, 5.8, LOW, 3.0, grey), slab(3.0, 8.0, 5.7, 9.7, LOW, 7.2, white), slab(0, 8.0, 0, 5.8, 2.95, 7.2, white), slab(7.9, 8.0, .35, 9.7, LOW, 3.0, white)]
    b += [tent([(0, -.9), (8.9, -.9), (8.9, 6.9), (0, 6.9)], [(0, 3.0), (5.0, 3.0)], 6.95, 9.75, tin, under=dark), tent([(2.1, 1.0), (8.9, 1.0), (8.9, 10.6), (2.1, 10.6)], [(5.5, 3.0), (5.5, 7.2)], 6.95, 9.77, tin, under=dark), slab(0, 8.95, -1.0, -.88, 6.85, 7.05, dark), slab(8.88, 9.0, -1.0, 10.7, 6.85, 7.05, dark)]
    b += [q for k in range(18) for t in [.25 + .48 * k] for d in [min(2.9, -1.1 + (8.9 - t))] if d > -.3 for q in slope(t, t + .05, -.9, d, 7.0, 7.0 + .718 * (d + .9), seam, over=(0, 0), thick=.05)]
    for s in (1.3, 5.1):                                                                         # the two dormers, each under its own hipped cap
        q = wall(8.0, .35)
        b += [slab(s - 1.0, s + 1.0, .35, 3.0, 7.0, 9.0, white), tent([(s - 1.6, -.3), (s + 1.6, -.3), (s + 1.6, 3.4), (s - 1.6, 3.4)], [(s, 1.1), (s, 3.2)], 8.95, 9.75, tin, under=dark), on(q, s - 1.02, s + 1.02, 7.0, 9.0, dark, out=.03)] + lit(q, [(s, 1.6, 8.0, 8.85, 1)], dark, out=.06, glass=blind)
    b += lit(F, [(s, 1.12, 4.15, 5.8, 1) for s in (.8, 2.4, 3.95, 5.5)], dark, out=.03, glass=blind) + lit(F, [(7.1, .92, 4.15, 5.85, 1)], dark, out=.03, glass="#6a6e70") + lit(G, [(1.0, 1.4, 1.0, 2.45, 1), (5.5, 1.1, .6, 2.45, 1)], dark, out=.03, glass="#8f9a9d")
    b += [on(G, s - .5, s + .5, .08, 2.45, dark, out=.03) for s in (2.5, 3.98)] + [on(G, s - .4, s + .4, .16, 2.35, c, out=.05) for s, c in ((2.5, "#6a7a80"), (3.98, "#d5d2c8"))] + leaf(G, 7.05, 1.05, .08, 2.3, "#6d6f72", dark) + lit(R, [(4.45, .8, 4.85, 5.75, 1), (7.1, .62, 4.75, 6.15, 1), (2.3, .75, 1.7, 2.85, 1), (4.35, .56, 1.75, 2.45, 1), (7.0, .55, 1.7, 2.85, 1)], dark, out=.03)
    b += [slab(8.0, 8.35, 3.75, 4.65, 5.6, 6.3, "#d5d6d5")] + pipes([(8.1, .12)], 6.8, dark, .1) + [slab(-.05, 8.6, -5.6, .35, LOW, .05, "#a8a59f"), slab(8.55, 8.8, -5.8, -.4, LOW, 1.25, pale), slab(8.5, 8.85, -5.85, -.35, 1.25, 1.33, "#77787a")] + clump(8.1, -.6, .5, .9, "#c24a5a", "#6f8a50")
    b += [q for a, z in ((9.4, 12.6), (13.1, 16.2)) for q in lane((a, -5.9), (z, -5.9), "slats", "#bdbfbf", None, ("#a9a9aa", .3), 1.5, 4)] + [slab(t - .25, t + .25, -6.1, -5.7, LOW, 1.7, pale) for t in (9.1, 12.85, 16.45)]
    put("bdot-04b1e37d-3342-4472-a220-e564d2d886a4", "Biała część z biurami i dwiema lukarnami, ul. Partyzantów 15B", "the newer half of a big white house: five tall narrow windows with drawn blinds in a white upper storey that juts out over a grey ground floor of shop windows and doors, and above it a graphite hipped roof with two dormers under hipped caps of their own. The boards with advertisements are left out.",
        [22.9923935, 53.8474296], 8.0, 9.7, colors(white, tin, dark, grey, door="#6d6f72"), b, cap=[3.5, 7, 1, 5], seen="the front and the right side")

    put = writer(street, "ulica Nad Nettą", "2024-08")
    white, cap, dark, wood, raw, door = "#eceaea", "#4a4240", "#33302f", "#9a9288", "#a8a196", "#a9b0b4"
    A, B = (3.8, .1), (10.8, 8.0)
    S, up, F = (A, B), ((4.13, -.19), (11.13, 7.71)), wall(2.1)                                  # the slanting street wall; its upper storeys stand out half a metre
    y = lambda d: 8.35 + .31 * d  # noqa: E731
    run = lambda t: max(.9, .1 + 1.129 * (t - 3.8))  # noqa: E731                                # one sheet whose lower edge follows the slanting wall

    def sheet(d0, d1, t0, t1, low, high, color):
        """A body from d0 to d1 whose right side runs from t0 to t1, under one even slope."""
        return dict(shape="loft", axis="d", rect_m=[2.1, max(t0, t1), d0, d1], from_m=min(low(d0), low(d1)), to_m=high(d1), ends_m=[[2.1, t0, round(low(d0), 3), round(high(d0), 3)], [2.1, t1, round(low(d1), 3), round(high(d1), 3)]], color=color, top=color)
    b = [sheet(*q, lambda d: LOW, y, white) for q in ((1.0, 6.87, 4.6, 9.8), (6.87, 8.7, 9.8, 9.8))] + [sheet(*q, y, lambda d: y(d) + .1, cap) for q in ((.9, 6.87, 4.5, 9.8), (6.87, 8.8, 9.8, 9.8))]
    b += [s for k in range(17) for t in [2.1 + .475 * k] for s in slope(t, t + .05, run(t), 8.8, y(run(t)) + .1, y(8.8) + .1, "#3b3534", over=(0, 0), thick=.03)]
    b += [on(S, 0, 10.55, LOW, 3.0, white, out=0, near=-1.45), on(up, 0, 10.55, 2.95, 6.8, white, out=0, near=-1.6), on(up, 2.5, 8.4, 6.7, 9.5, white, out=0, near=-1.6), on(up, 2.42, 8.48, 9.45, 9.62, dark, out=.06, near=-1.65)]
    b += [face(up, [(0, 6.75), (2.5, 6.75), (2.5, 8.35), (0, 7.85)], cap, out=-.12, near=-1.5), face(up, [(8.4, 6.75), (10.55, 6.75), (10.55, 7.75), (8.4, 8.35)], cap, out=-.12, near=-1.5)] + [on(up, s, s + .05, 6.8, 7.85, dark, out=-.08, near=-.12) for s in (.5, 1.0, 1.5, 2.0, 8.9, 9.4, 9.9)] + [on(up, *q, 6.68, 6.85, dark, out=.08) for q in ((-.05, 2.5), (8.4, 10.6))]
    b += lit(up, [(5.45, 2.55, 7.05, 9.15, 2), (5.42, 2.6, 3.65, 5.95, 2), (1.5, .75, 3.7, 5.75, 1), (9.4, .8, 3.75, 6.0, 1)], dark, out=.05, glass="#7f8d97") + [on(up, *q, dark, out=.1) for q in ((4.17, 6.72, 7.75, 7.82), (4.12, 6.72, 4.4, 4.47), (1.13, 1.87, 4.35, 4.41))]
    b += lit(S, [(4.8, 2.4, .4, 2.5, 2), (8.25, .8, .45, 2.55, 1)], dark, out=.05, glass="#5d6a72") + leaf(S, 1.2, 1.0, .1, 2.4, door, "#8f9699") + pipes([(4.05, -.35), (11.1, 7.4)], 6.7, dark, .1)
    b += [slab(2.0, 3.8, .0, 1.1, LOW, 9.1, white), slab(2.0, 2.5, 1.0, 8.6, LOW, 10.4, white), slab(1.9, 2.6, 1.6, 2.2, 10.4, 11.0, dark), slab(1.9, 2.6, 6.5, 7.1, 10.4, 11.5, dark)]
    b += [slab(0, 2.1, 0, 6.2, LOW, 5.3, white), slab(-.03, .02, 0, 6.2, LOW, 5.3, raw), slab(.3, 2.05, -.02, 5.0, 5.2, 6.05, white), slab(.15, 2.12, -.2, 5.2, 6.0, 6.3, cap), slab(-.12, .4, -.12, 6.3, 5.25, 5.45, cap)] + lit(F, [(1.1, .55, 3.5, 5.45, 1)], dark, out=.06, glass="#7f8d97") + [on(F, .15, 1.85, .05, 2.5, wood, out=.05)] + joints(F, .15, 1.85, [.25 * k for k in range(1, 10)], "#857d73", .06, .02)
    P = lambda s, o: (3.8 + .663 * s + .749 * o, .1 + .749 * s - .663 * o)  # noqa: E731
    for k in range(6):                                                                           # white gates of odd rectangles between black piers
        a, z = P(-2.6 + 2.7 * k, 3.4), P(-.6 + 2.7 * k, 3.4)
        b += [on((a, z), s0, s1, y0, y1, "#e6e5e3", out=.03, near=-.03) for s0, s1, y0, y1 in ((0, 2.0, .3, .37), (0, 2.0, 1.23, 1.3), (0, .06, .3, 1.3), (1.94, 2.0, .3, 1.3), (0, 1.2, .62, .68), (.6, 2.0, .92, .98), (.6, .66, .62, .98), (1.2, 1.26, .3, .98), (1.55, 1.61, .92, 1.3))]
        b += [on((z, P(.1 + 2.7 * k, 3.4)), .04, .66, LOW, 1.4, "#393738", out=.15, near=-.15)]
    b += [on((P(-2.6, 3.4), P(13.6, 3.4)), 0, 16.2, LOW, .25, "#393738", out=.1, near=-.1)]
    put("bdot-78ab7298-61a6-439f-b64e-725849bc6c55", "Biały dom ustawiony skosem, ul. Nad Nettą", "a tall narrow white house of three storeys built askew to its plot, so that its wide street wall turns towards the lake: the two upper storeys stand out over the lowest, big graphite windows of four and six panes, slopes of dark seamed sheet to both sides of the raised middle, a high blank chimney wall and, at the left, a low garage with a small upper window. White gates of odd rectangles hang between black piers. The far side is raw and guessed.",
        [22.9720964, 53.8565142], 11.3, 8.7, colors(white, cap, dark, "#cfccc9", door=door, chimney=dark), b, cap=[3, 4.4, 4, 8], seen="the street wall and the garage, the left side from afar")

    put = writer(street, "ulica Nowomiejska", "2024-08")
    white, roof, brown, base = "#e7e5e4", "#6b5f5c", "#54332a", "#8d8a88"
    b, F = house_under_spruce(0, 5.0, 0, 0)
    b += lit(F, [(2.27, 1.45, 2.35, 3.9, 2)], brown, out=.04, sill=brown, glass="#55504f") + garage(F, 2.25, 2.85, 1.2, "#4d322c", "#3f2824", y0=-.72, n=4) + [on(F, .7, 3.8, 1.2, 1.35, "#7a7674", out=.06)] + slope(2.9, 3.7, 1.3, 2.7, 6.12, 7.26, "#aebbc4", over=(0, 0), thick=.18) + pipes([(4.85, -.12)], 4.6, "#3f3331", .1)
    b += [q for a, z in ((8.4, 11.6), (12.2, 15.0)) for q in lane((a, -4.4), (z, -4.4), "iron", "#2b2928", None, ("#c39a4e", .4), 1.5, 4)] + [on(((5.6, -4.4), (7.8, -4.4)), 0, 2.2, LOW, 1.0, "#c39a4e", out=.12, near=-.12, pattern="brick")] + [q for t in (8.1, 11.9, 15.3) for q in (slab(t - .28, t + .28, -4.68, -4.12, LOW, 1.65, "#c39a4e", pattern="brick"), slab(t - .36, t + .36, -4.76, -4.04, 1.65, 1.8, "#77787a"))] + [q for t, w, h in ((5.9, 1.9, 1.4), (7.4, 1.6, 1.2)) for q in clump(t, -3.1, w, h, "#7f9a48", "#8fa856")]
    put("bdot-a1a63ed1-f430-454c-a81b-6a554f818832", "Biały dom z garażem w piwnicy, ul. Nowomiejska 37, prawa część", "the right part of a white house mapped in two pieces, with a brown window over a basement garage, a blank right gable, and a steep roof of brown standing seam with a snow rail and a skylight; piers of yellow brick and an iron fence to the right.",
        [22.9759947, 53.8479034], 5.0, 8.5, colors(white, roof, brown, base, chimney="#6d4a40"), b, cap=[1, 4, 2, 6], seen="the front and the right gable")
    b, F = house_under_spruce(-6.0, 0, 5.98, .85)
    b += lit(F, [(3.45, 2.1, 2.35, 3.9, 3)], brown, out=.04, sill=brown, glass="#55504f") + slope(3.4, 4.2, 2.15, 3.55, 6.12, 7.26, "#aebbc4", over=(0, 0), thick=.18) + stack(5.0, 5.0, 7.6, 9.1, "#6d4a40", 1.0, .55, pattern="brick") + pipes([(.1, .73)], 4.6, "#3f3331", .1) + [slab(-1.3, 0, 3.0, 6.0, LOW, 3.3, white), slab(-1.45, .02, 2.85, 6.15, 3.3, 3.45, roof)] + steps(-1.2, -.2, .9, 3.0, 1.4, 7, "#97938e")
    b += lit(((0, 9.55), (0, .85)), [(2.2, 1.1, 2.3, 3.6, 2), (4.4, 1.0, 5.4, 6.6, 2)], brown) + old_spruce(5.3, -1.9, 4.2, 13.0, 3.2) + clump(1.2, -1.4, 2.0, 1.5, "#6d8a48", "#7f9a56")
    put("247013798", "Biały dom z garażem w piwnicy, ul. Nowomiejska 37", "the left part of a white house mapped in two pieces: a wide brown window of three lights behind a tall spruce, under a steep roof of brown standing seam with a snow rail, a brick chimney and a skylight, and a small porch with steps at the left end.",
        [22.9760714, 53.8478820], 6.0, 10.0, colors(white, roof, brown, base, chimney="#6d4a40"), b, cap=[1.5, 4.5, 3, 7], seen="the front, half behind the spruce")



# ------------------------------------------------------------------------------------------------------------ shops, workshops and halls
DATES.update({
    "bdot-bbf95643-3559-4982-b905-d620d7d6b8c0": (2010, 2022, "production hall in panels of sheet"),
    "bdot-fddb8daa-8dbc-4020-b388-9ce2e201d592": (2018, 2023, "small steel hall of a workshop"),
    "bdot-bf857d2e-0fa6-4964-afe9-de82694fd979": (1985, 2010, "welding workshop under one slope, partly clad again lately"),
    "bdot-a7207409-7013-44fd-b82e-9addf80ba573": (1985, 2010, "car workshop under one low slope"),
    "gugik-761182-669998": (1990, 2015, "row of a wood shelter and stores behind a white wall"),
    "bdot-1fdcc428-c931-24ad-e053-ca2ba8c0e5de": (1985, 2010, "workshop of brown ribbed sheet"),
    "gugik-761911-671993": (2005, 2018, "summer hall of a fish fryer"),
    "bdot-1ef92218-25b4-49d7-a08a-e30120bf45fd": (2012, 2022, "shop pavilion with stone facing"),
    "bdot-e1c3c4ef-e4f8-4412-8b2f-bc51fc11ed51": (1995, 2010, "timber bar by a housing estate, its street part"),
    "237779575": (1995, 2010, "timber bar by a housing estate, its back part"),
    "gugik-762232-671172": (1998, 2015, "timber hut with two crossing gables"),
})


def works(street):
    """Składowa, Produkcyjna, Słowackiego and Żurawia: halls and workshops."""
    put = writer(street, "ulica Składowa", "2024-09")
    skin, line_, dark, glass, roof, frame = "#b4b3b5", "#a09fa2", "#55555a", "#5a6670", "#97999b", "#33363b"
    A, B = (1.8, 0), (57.8, 2.8)
    S = (A, B)
    b = [extrude(A, B, [(0, LOW), (20.8, LOW), (20.8, 5.5), (10.4, 6.75), (0, 5.3)], skin), extrude(A, B, [(-.1, 5.28), (10.4, 6.74), (10.4, 6.92), (-.1, 5.48)], roof), extrude(A, B, [(10.4, 6.74), (20.9, 5.48), (20.9, 5.68), (10.4, 6.92)], roof), extrude(A, B, [(-.14, 5.1), (0, 5.1), (0, 5.5), (-.14, 5.5)], dark)]
    b += [body([(.9, LOW), (20.4, LOW), (20.4, 5.6), (10.6, 6.7), (.9, 5.6)], 19.5, 37, skin), pitch(.7, 5.6, 10.6, 6.7, 19.5, 37.2, roof, .16), pitch(10.6, 6.7, 20.6, 5.6, 19.5, 37.2, roof, .16)] + [slab(57.7, 59.0, .6, 25.4, LOW, 7.6, "#83868b", top="#6f7276")]
    b += [on(S, 0, 56.05, y, y + .025, line_, out=.012) for y in (.8, 1.35, 1.9, 2.45, 3.0, 3.55, 4.1, 4.65)] + [on(S, s - .05, s + .05, 0, 5.15, dark, out=.03) for s in (2.4, 9.05, 15.3, 21.7, 27.6, 33.5, 39.1, 44.5, 48.8, 51.5)]
    for s, w, y0, y1 in ((18.5, 5.5, 2.2, 3.1), (24.65, 5.3, 2.2, 3.1), (30.55, 5.1, 2.2, 4.1), (36.3, 4.9, 2.2, 4.1), (41.8, 4.7, 2.2, 4.1), (46.6, 3.7, 2.2, 4.1)):
        b += lit(S, [(s, w, y0, y1, 6)], frame, out=.05, glass=glass) + ([on(S, s - w / 2, s + w / 2, 3.12, 3.18, frame, out=.09)] if y1 > 4 else [])
    b += [on(S, 50.1, 52.3, .02, 2.1, frame, out=.06), slab(51.9, 54.1, .9, 2.7, LOW, 2.2, "#4a4d52")] + lit(S, [(53.9, 1.5, 1.2, 2.0, 2)], frame) + [slab(t, t + .5, 1.6, 2.1, 0, y, "#c9cbcc") for t, y in ((57.1, 7.4),)] + [extrude((25 + 6 * k, 5.0), (27.2 + 6 * k, 5.1), [(0, 5.9), (1.5, 6.1), (1.5, 6.35), (0, 6.15)], "#c9ced0") for k in range(3)]
    put("bdot-bbf95643-3559-4982-b905-d620d7d6b8c0", "Hala w jasnej blasze, ul. Składowa", "a long low production hall in pale grey panels with thin level grooves, divided by dark rain pipes: two shallow bands of windows and four taller ones, a door and a dark porch by the taller neighbour at the right end. It stands a few degrees askew inside its mapped outline. The long wing at the back and its other walls are known from the height survey only.",
        [22.9529980, 53.8251351], 60.2, 37.3, colors(skin, roof, frame, "#8f8f92"), b, cap=[6, 50, 5, 18], seen="the long front")

    put = writer(street, "ulica Produkcyjna", "2024-09")
    ink, rib, side_, line_, roof, seam, frame = "#454b55", "#59626d", "#6d727b", "#61666f", "#3f454e", "#363b43", "#23262b"
    F, R, L = wall(12.0), side(12.0, 25.0), left(25.0)
    b = hall(0, 12.0, 0, 25.0, 4.5, 6.65, side_, roof, seam, axis="t", over=(.35, .35), step=.6, trim=frame) + [on(F, 0, 12.0, LOW, 4.45, ink, out=.02), face(F, [(0, 4.4), (12.0, 4.4), (12.0, 4.5), (6.0, 6.6), (0, 4.5)], rib, out=.03)]
    b += [on(F, .3 * k, .3 * k + .1, 4.45, min(4.5 + .36 * (.3 * k), 4.5 + .36 * (12 - .3 * k)) - .02, "#3d444d", out=.06) for k in range(2, 39)] + [on(F, 0, 12.0, 4.36, 4.45, frame, out=.07)] + lit(F, [(5.92, 2.1, 3.55, 5.2, 2)], frame, out=.08, glass="#6f7b84") + [on(F, s, s + .03, 0, 4.36, "#3b414a", out=.036) for s in (4.0, 7.85)]
    b += joints(R, 0, 25.0, [1.1, 2.2, 3.4], line_, .012, .025) + lit(R, [(1.9, .95, 1.2, 2.25, 1), (7.7, 4.7, 2.35, 3.35, 5), (19.5, 9.0, 2.35, 3.35, 9)], frame, glass="#6f7b84") + leaf(R, 4.1, 1.05, .05, 2.1, "#33373e", frame) + [on(R, 10.9, 14.2, .02, 3.4, "#2b2e33", out=.04), on(R, 11.1, 14.0, .02, 3.25, "#3f444b", out=.05)] + joints(R, 11.1, 14.0, [.65, 1.3, 1.95, 2.6], "#2b2e33", .068, .03)
    b += pipes([(-.1, -.1), (12.1, -.1), (12.15, 24.8)], 4.3, frame, .11) + lit(L, [(5, 2.4, 2.35, 3.35, 3), (12.5, 2.4, 2.35, 3.35, 3), (20, 2.4, 2.35, 3.35, 3)], frame)
    b += net((-5, -8.2), (17.5, -8.2), "#2f3336", high=1.55, gap=2.5)
    put("bdot-fddb8daa-8dbc-4020-b388-9ce2e201d592", "Grafitowa hala warsztatu, ul. Produkcyjna 5", "a small steel hall that turns a graphite gable to the street, its triangle clad in ribbed sheet with one dark window let into the lower edge; the long side facing the yard is lighter grey with bands of windows under the eave, a door and a wide gate. The sign on the wall is left out; the other side is guessed.",
        [22.9569450, 53.8263003], 12.0, 25.0, colors(side_, roof, frame, "#7d8085"), b, cap=[4, 8, 6, 18], seen="the gable and the right side")

    put = writer(street, "ulica Juliusza Słowackiego", "2024-08")
    ink, white, roof, rib, red, board, pane, oak, slate = "#454a57", "#e3e2e4", "#8f8f8f", "#7f7f80", "#83362f", "#a39c90", "#a9b8c4", "#c9a465", "#5a616b"
    F, R = wall(12.1), side(12.1, 22.0)
    b = [body([(0, LOW), (12.1, LOW), (12.1, 3.95), (0, 5.8)], 0, 22.0, slate)] + slope(0, 12.1, 0, 22.0, 5.8, 3.95, roof, rib, axis="t", over=(.35, .3), thick=.12, step=.5) + [face(F, [(0, LOW), (6.2, LOW), (6.2, 4.84), (0, 5.78)], ink, out=.02), face(F, [(6.2, LOW), (12.1, LOW), (12.1, 3.93), (6.2, 4.84)], white, out=.02), pitch(-.3, 5.72, 12.4, 3.78, -.42, -.34, "#4b433c", .22)]
    b += [on(F, .28, 5.0, .02, 3.85, red, out=.05), on(F, .45, 4.8, .02, 3.68, "#8d959b", out=.07)] + [on(F, .45 + .12, 4.68, .12 + .6 * k, .12 + .6 * k + .5, pane if k in (2, 3, 5) else "#c5ccd0", out=.09) for k in range(6)] + [on(F, .45 + 1.087 * k - .04, .45 + 1.087 * k + .04, .05, 3.65, "#6f767c", out=.11) for k in range(1, 4)] + [on(F, 0, .2, 0, 5.6, red, out=.04), on(F, 6.1, 6.25, 0, 4.7, "#6f5a50", out=.04)]
    b += lit(F, [(9.3, 2.9, .95, 2.75, 3)], "#ecebea", out=.05, glass="#8fa3b0", case="#6b6d72", wide=.08) + [on(F, 11.1, 11.9, .3, 1.7, "#7a2f2f", out=.03), slab(6.4, 7.3, -.7, 0, LOW, 1.6, "#e0e0de")] + joints(F, 6.3, 12.0, [2.0, 3.2], "#cfced0", .03, .025)
    b += lit(R, [(2.0, 1.35, 1.0, 2.7, 2), (6.0, 1.35, 1.0, 2.7, 2), (10.5, 1.45, 1.0, 2.7, 2), (14.3, 1.35, 1.0, 2.7, 2)], "#e6e4de", case=oak, wide=.16, out=.03, glass="#8fa3b0") + leaf(R, 19.0, 1.1, .05, 2.4, "#dfe0e0", oak) + stack(6.6, 8.0, 4.6, 6.0, "#33322f", .35, .35)
    b += lane((4.6, -7.4), (19.5, -7.4), "boards", board, None, None, 1.6, 2.0) + [on(((4.6, -7.4), (19.5, -7.4)), .3 * k, .3 * k + .02, .1, 1.6, "#857e74", out=.03) for k in range(1, 50)] + net((-4.0, -9.0), (4.4, -9.0), "#6d4a3d", high=1.4, gap=2.8)
    put("bdot-bf857d2e-0fa6-4964-afe9-de82694fd979", "Warsztat spawalniczy, ul. Słowackiego", "a workshop under one roof that falls from left to right: the tall left half dark slate blue with a glazed sectional gate in a wine-red frame, the low right half white with one triple window, and along the side a row of windows in yellow wooden frames set in grey boards. A fence of weathered planks before it. The lettering is left out; the back is guessed.",
        [22.9706593, 53.8290742], 12.1, 22.0, colors(slate, roof, red, "#6d6a68", chimney="#33322f"), b, cap=[2, 10, 4, 18], seen="the front and the right side")
    F = wall(13.0)
    b = pent(0, 13.0, 0, 7.6, 3.95, 4.4, ink, "#97989b", "#7f8083", over=(0, .35), thick=.12, step=.5) + [slab(0, 13.0, -.45, -.35, 3.66, 3.98, red)] + [on(F, s - .14, s + .14, 0, 3.8, red, out=.07) for s in (.15, 4.55, 12.85)] + [on(F, .3, 4.4, 0, 3.35, "#2b2a2c", out=.03), on(F, .3, 4.4, 3.35, 3.55, red, out=.07), on(F, 1.0, 2.2, 1.3, 2.4, "#7d8a92", out=.045), on(F, 2.5, 3.8, 1.3, 2.4, "#7d8a92", out=.045)]
    b += lit(F, [(6.5, 1.85, 1.35, 2.75, 2)], "#e6e5e3", case=red, wide=.1, out=.03, glass="#8fa3b0") + [on(F, 8.5, 12.4, .03, 3.35, "#dcdcdc", out=.04)] + joints(F, 8.5, 12.4, [.55 * k for k in range(1, 6)], "#c5c6c8", .055, .025)
    put("bdot-a7207409-7013-44fd-b82e-9addf80ba573", "Warsztat z czerwonymi słupami, ul. Słowackiego", "a low car workshop between a taller one and a long hall: a slate-blue wall divided by wine-red posts under a red beam, with an open repair bay, a white window in a red surround and a wide white gate; a roof of pale ribbed sheet rises gently to the back. Two old spruces stand before it and hide parts of the front.",
        [22.9705471, 53.8289811], 13.0, 7.6, colors(ink, "#97989b", red, "#6d6a68"), b, seen="most of the front between the spruces")
    white, dark, rust, pale, wood = "#e6e6e5", "#4d5054", "#8d5a4c", "#a9adb0", "#b59a72"
    L = ((0, 32.0), (0, 0))
    b = [slab(-.2, 0, -1.2, 32.0, LOW, 2.4, white)] + slope(0, 6.6, 0, 2.9, 2.15, 2.25, rust, over=(0, .1), thick=.1) + [slab(6.4, 6.6, .1, 2.8, LOW, 2.15, wood)]
    b += slope(-.3, 6.9, 2.9, 10.0, 3.9, 4.15, dark, "#43464a", over=(0, .1), thick=.12, step=.6) + [slab(-.32, 6.92, 2.72, 2.84, 3.65, 4.02, "#3b3d40"), slab(-.42, -.3, 2.8, 10.1, 3.72, 4.18, "#3b3d40")] + [slab(t - .08, t + .08, d - .08, d + .08, LOW, 3.9, "#6b5a4a") for t in (.1, 3.3, 6.4) for d in (3.1, 6.5, 9.8)]
    b += [slab(.3, 2.2, 3.4, 9.6, LOW, 3.15, "#6f5b47")] + [slab(.24, .3, 3.4, 9.6, 1.95 + .2 * k, 2.06 + .2 * k, (wood, "#c9b28a", "#a58a62")[k % 3]) for k in range(6)] + [slab(3.0, 6.0, 5.2, 9.6, LOW, 2.2, "#7d6a55")]
    b += pent(0, 6.6, 10.0, 19.6, 2.85, 3.35, white, pale, "#97999b", axis="t", over=(.05, .15), step=.6) + lit(L, [(32.0 - d, .5, 1.85, 2.65, 1) for d in (11.6, 13.7, 15.8, 17.9)], "#8a8c8f", out=.05, glass="#5a666c") + pent(0, 3.8, 19.6, 32.0, 3.4, 5.1, white, pale, "#97999b", axis="t", over=(.05, .15), step=.6) + [slab(-.12, -.02, 19.6, 32.0, 3.2, 3.4, red)]
    b += lane((-.2, -1.4), (6.9, -1.4), "pales", "#b39a5a", None, None, 1.5, 2.4)
    put("gugik-761182-669998", "Skład drewna za białym murem, ul. Słowackiego", "a narrow strip of sheds along a drive, behind a smooth white wall: nearest the street a low roof of rust-brown sheet and old pales, then an open shelter with stacked planks showing over the wall under a dark flat roof, then a white store with a row of slit windows. What the wall hides is guessed.",
        [22.9705799, 53.8287777], 6.6, 32.0, colors(white, pale, "#8a8c8f", "#c9c8c6"), b, cap=[2, 5, 12, 18], seen="the left side over the wall")

    put = writer(street, "ulica Żurawia", "2019-06")
    skin, groove, roof, seam, dark, pane, grey = "#4b3a39", "#3f302f", "#7b5853", "#6b4b47", "#352a2a", "#8a949b", "#8f8b88"
    F, U, E = wall(9.8), wall(5.1, .25), wall(7.2, 4.4, 9.8)
    k = .272
    b = [across(0, 9.8, [(0, LOW), (9.9, LOW), (9.9, 5.85), (0, 3.15)], skin), across(9.8, 17.1, [(4.4, LOW), (9.9, LOW), (9.9, 5.85), (4.4, 4.2)], skin), across(0, 5.1, [(.25, 3.1), (9.9, 3.1), (9.9, 6.15), (.25, 4.2)], skin)]
    b += slope(4.9, 10.1, -.5, 9.95, 3.0, 5.87, roof, seam, over=(0, 0), thick=.12, step=.4) + slope(10.1, 17.1, 4.0, 9.95, 4.1, 5.86, roof, seam, over=(0, 0), thick=.12, step=.4) + slope(-.5, 5.2, -.35, 9.95, 4.1, 6.17, roof, seam, over=(0, 0), thick=.12, step=.4) + slope(-.35, 5.0, -.5, .3, 3.0, 3.22, roof, seam, over=(0, 0), thick=.1, step=.4) + [slab(-.5, 5.2, -.47, -.36, 4.0, 4.16, dark), slab(-.35, 10.1, -.62, -.5, 2.9, 3.06, dark)]
    b += [on(F, .22 * n, .22 * n + .05, 0, 2.95, groove, out=.02) for n in range(1, 44)] + lit(U, [(1.33, 1.15, 3.45, 4.02, 1), (2.52, 1.12, 3.45, 4.02, 1), (3.72, 1.15, 3.45, 4.02, 1)], dark, out=.04, glass=pane) + lit(F, [(1.5, 1.85, 2.12, 2.88, 3), (3.55, 1.78, 2.12, 2.88, 3), (5.85, 1.45, 2.12, 2.88, 2), (7.4, 1.45, 2.12, 2.88, 2)], dark, out=.04, glass=pane)
    b += [on(F, 4.9, 9.4, .05, 2.05, "#453534", out=.035), on(F, 7.1, 7.16, .05, 2.05, dark, out=.05), on(F, 4.75, 4.9, 1.95, 2.35, "#8a7a4a", out=.05)] + slope(10.0, 15.2, 2.2, 4.4, 2.75, 3.7, "#5d6266", "#50555a", over=(0, 0), thick=.1, step=.3) + [slab(t - .07, t + .07, 2.4, 2.54, LOW, 2.8, "#5a4640") for t in (10.4, 14.9)] + lit(E, [(1.1, 2.3, 1.5, 2.6, 4)], "#d9d8d4", out=.05, glass=pane)
    b += stack(6.7, 9.3, 5.2, 7.6, "#9a5f45", .95, .6, pattern="brick") + [slab(1.0, 8.2, 9.85, 9.98, 5.6, 6.95, grey)] + pipes([(5.05, -.35)], 4.0, dark, .1)
    put("bdot-1fdcc428-c931-24ad-e053-ca2ba8c0e5de", "Brązowy warsztat z pasem okien, ul. Żurawia", "a workshop of dark brown ribbed sheet under broad brown roofs that rise away from the street in steps: over the left half a second row of windows looks out above a narrow lower roof, a band of nine panes runs under the eave, and to the right a lean-to of grey sheet shelters a set-back wing. A brick chimney. The trailers in the yard are left out.",
        [22.9608962, 53.8474232], 17.1, 9.9, colors(skin, roof, dark, grey, chimney="#9a5f45"), b, cap=[2, 9, 3, 8], seen="the whole front")


def shops(street):
    """Mostowa, Osiedlowa and Śródmieście."""
    put = writer(street, "ulica Mostowa", "2024-08")
    log, post, canvas, stripe, blue, dark, floor = "#a4593b", "#4f3429", "#dcdcd2", "#b9c4c8", "#5a8098", "#33291f", "#8f867c"
    F, R = wall(10.4), side(10.4, 5.7)
    b = [slab(0, 10.4, 0, 5.7, -.2, .06, floor), slab(0, 10.4, 5.55, 5.7, LOW, 2.6, "#5b3a2c"), slab(0, 7.2, 5.7, 14.2, LOW, 2.62, "#6b4534", top="#7d7a76"), slab(.6, 6.5, 14.2, 15.6, LOW, 1.5, "#6b4534")]
    b += [q for line, n in ((F, 10.4), (R, 5.7)) for q in levels(line, 0, n, .05, 1.05, (log, "#98502f", "#ad6242"), .17, out=.05)] + [slab(0, 10.4, 0, .1, 0, 1.05, "#8a4a30"), slab(10.3, 10.4, 0, 5.7, 0, 1.05, "#8a4a30"), slab(-.05, 10.5, -.12, .22, 1.05, 1.12, "#7d4630")]
    b += [slab(t - .08, t + .08, d - .08, d + .08, 0, 2.75, post) for t, d in ((.1, .1), (2.0, .1), (3.9, .1), (6.2, .1), (8.6, .1), (10.3, .1), (10.3, 2.8), (10.3, 5.6), (.1, 2.8))]
    b += [tent([(-.3, -.4), (10.75, -.4), (10.75, 6.0), (-.3, 6.0)], [(-.3, 3.3), (8.8, 3.3)], 2.68, 3.55, canvas, under="#a5a49c")] + [q for i in range(10) for t in [.4 + 1.02 * i] if t < 9 for q in slope(t, t + .4, -.4, 3.1, 2.69, 3.51, stripe, over=(0, 0), thick=.03)] + [on(((-.3, -.42), (10.77, -.42)), 0, 11.07, 2.2, 2.72, blue, out=.03), on(((10.77, -.42), (10.77, 6.0)), 0, 6.42, 2.2, 2.72, blue, out=.03)]
    b += [on(((-.3, -.42), (10.77, -.42)), .55 * k, .55 * k + .02, 2.2, 2.7, "#4d6f86", out=.045) for k in range(1, 20)] + [q for t in (1.5, 4.0, 6.6, 8.6) for q in (slab(t - .7, t + .7, 1.4, 2.1, .72, .8, "#8a5a3c"), slab(t - .7, t + .7, 1.0, 1.25, .4, .47, "#8a5a3c"), slab(t - .05, t + .05, 1.4, 2.1, 0, .72, post))]
    put("gugik-761911-671993", "Letnia sala smażalni ryb, ul. Mostowa", "a summer hall of a fish fryer on the pavement: a low wall of rust-brown half logs between dark posts, open above it to tables inside, under a sagging roof of white and pale blue canvas with a blue valance; the kitchen stands behind in brown boards. The signboard is left out; the back part is known from the height survey.",
        [22.9832347, 53.8463310], 10.4, 15.7, colors("#6b4534", "#7d7a76", post, floor), b, cap=[2, 5, 8, 13], seen="the front and part of the right side")

    put = writer(street, "ulica Osiedlowa", "2024-09")
    grey, light, band, stone, dark, pane, wood = "#9b9ba1", "#adadb3", "#55565c", "#ab8a70", "#3a3b40", "#8a969d", "#7d5f52"
    F, L, R = wall(12.2, 0, 0), left(8.2), side(12.2, 8.2)
    b = [slab(0, 12.2, .25, 8.2, LOW, 3.2, grey, top="#8a8c8e"), slab(.3, 11.9, .5, 7.9, 3.15, 3.6, light, top="#8a8c8e"), slab(-.05, 2.35, -.05, 2.5, LOW, 2.95, stone, pattern="brick"), slab(9.95, 12.25, -.05, 2.5, LOW, 2.95, stone, pattern="brick"), slab(-.08, 12.28, .12, 8.28, 2.95, 3.55, band), slab(2.36, 3.2, -.1, 1.0, LOW, 3.68, light), slab(8.95, 9.92, -.1, 1.0, LOW, 3.68, light)]
    G = wall(12.2, .25)
    b += [on(G, 3.2, 8.95, 2.02, 2.95, grey, out=.03), on(G, 5.0, 7.25, 2.05, 2.88, wood, out=.05), on(G, 3.65, 4.45, 2.1, 2.8, "#8a7a72", out=.05), on(G, 3.55, 8.45, .03, 2.0, dark, out=.05)] + [on(G, a, z, .12, 1.9, c, out=.07) for a, z, c in ((3.65, 5.0, "#c9ced0"), (5.08, 6.0, pane), (6.08, 7.15, "#6d7a82"), (7.23, 8.35, "#c9ced0"))]
    b += [on(L, 8.2 - d - .45, 8.2 - d + .45, LOW, 3.6, light, out=.1) for d in (3.1, 6.95)] + [on(L, 8.2 - 6.1, 8.2 - 4.9, 2.1, 2.9, "#8a7a72", out=.03)] + leaf(L, 8.2 - 5.5, 1.0, .05, 2.05, dark, "#6d6e74", ((.12, .88, .4, .9),)) + lit(L, [(8.2 - 7.8, .7, .9, 1.9, 1)], dark, glass=pane)
    b += [on(R, 2.6, 3.4, LOW, 3.6, light, out=.1), on(R, 7.2, 8.1, LOW, 3.6, light, out=.1)] + [slab(9.9, 11.4, -.8, -.4, .38, .46, "#4a3a34"), slab(10.05, 10.15, -.75, -.45, 0, .38, dark), slab(11.15, 11.25, -.75, -.45, 0, .38, dark), slab(9.25, 9.65, -.75, -.35, 0, .6, "#6d5a50"), slab(2.95, 3.35, -.7, -.3, 0, .7, "#8f9093"), slab(3.45, 3.8, -.6, -.25, 0, .5, "#8f9093")] + clump(3.15, -.5, .6, .6, "#7f8f7a", base=.65)
    b += [q for t, d in ((-1.4, .2), (-1.5, 2.6), (-1.6, 5.0), (-1.7, 7.4)) for q in cypress(t, d, .85, 2.1, ("#567a3a", "#628844", "#4a6c32"))]
    put("bdot-1ef92218-25b4-49d7-a08a-e30120bf45fd", "Sklep w kamiennej okładzinie, ul. Osiedlowa", "a neat flat-roofed shop: two corners faced in thin brown stone, pale piers that rise through a dark fascia, and between them a glazed entrance under brown panels; the side has a staff door between two more piers. A bench and planters stand by the door, small thujas along the car park. The posters and the sign are left out.",
        [22.9813558, 53.8386431], 12.2, 8.2, colors(grey, "#8a8c8e", dark, "#77777c", door=dark), b, seen="the front and the left side")
    red, tones, tile, wave, base, dark = "#8a4238", ("#8f463b", "#843d33", "#944c40"), "#6d8174", "#5d7164", "#b9b4aa", "#3f2a25"
    F, R, L = wall(13.0), side(11.7, 4.6), left(4.6)
    b = [slab(0, 11.7, 0, 4.6, LOW, .95, base), across(4.5, 11.7, [(0, 1.01), (4.6, 1.01), (4.6, 4.55), (0, 2.85)], red), body([(0, 1.01), (4.6, 1.01), (4.6, 2.85), (2.25, 4.45), (0, 2.85)], -.02, 4.6, red)] + levels(F, 0, 11.7, .95, 2.8, tones, .15) + levels(R, 0, 4.6, .95, 2.9, tones, .15) + levels(L, 0, 4.6, .95, 2.8, tones, .15)
    b += [on(F, max(0, 1.47 * (y - 2.85)), 4.6 - max(0, 1.47 * (y - 2.85)) - .05, y, y + .135, tones[n % 3], out=.03) for n in range(9) for y in [2.85 + .15 * n]]
    b += slope(4.4, 13.5, -.5, 4.62, 2.66, 4.62, tile, wave, over=(0, 0), thick=.12, step=.34) + slope(-.5, 2.25, -.6, 4.62, 2.52, 4.47, tile, wave, axis="t", over=(0, 0), thick=.12, step=.34) + slope(2.25, 5.0, -.6, 4.62, 4.47, 2.52, tile, wave, axis="t", over=(0, 0), thick=.12, step=.34) + [pitch(-.5, 2.42, 2.25, 4.38, -.68, -.6, "#4f6a5b", .24), pitch(2.25, 4.38, 5.0, 2.42, -.68, -.6, "#4f6a5b", .24), slab(4.9, 13.5, -.62, -.5, 2.55, 2.7, "#4f6a5b")]
    b += lit(F, [(3.4, 2.2, 1.0, 2.4, 3), (9.4, 2.3, 1.0, 2.4, 2)], dark, case="#5b332a", wide=.09, out=.07) + leaf(F, 6.05, .95, .1, 2.15, "#a9743f", dark) + [on(F, 5.6, 6.5, .1, 2.15, "#2f2220", out=.075)] + lit(R, [(1.5, 1.3, 1.0, 2.3, 2)], dark, case="#5b332a", wide=.09, out=.07) + [slab(12.75, 12.95, d, d + .2, 0, 2.8, "#5b332a") for d in (.05, 4.3)] + [slab(11.7, 13.0, 0, 4.6, LOW, .12, "#a39c94")] + leaf(R, 3.4, 1.0, .15, 2.2, "#5b3a30", dark)
    put("bdot-e1c3c4ef-e4f8-4412-8b2f-bc51fc11ed51", "Drewniany bar pod zieloną dachówką, ul. Osiedlowa", "the street part of a timber bar: rust-red level boards on a pale foot, a roof of green tiles that comes down low over the wall, a cross gable at the left with a triple window, a plain door, another window, and at the right end an open porch on posts. The signboards are left out.",
        [22.9808179, 53.8385986], 13.1, 4.6, colors(red, tile, dark, base, door="#5b3a30"), b, cap=[6, 11, 3, 4.4], seen="the front and the right end")
    B, R, L, E = ((7.8, 12.2), (0, 12.2)), side(12.5, 8.2), left(12.2), ((7.8, 8.2), (7.8, 12.2))
    b = [slab(0, 12.5, 0, 8.2, LOW, .95, base), slab(0, 7.8, 8.1, 12.2, LOW, .95, base), across(3.5, 12.5, [(0, 1.02), (8.2, 1.02), (8.2, 2.75), (.6, 4.75), (0, 4.6)], red), slab(0, 3.6, 0, 8.2, 1.0, 2.5, red), body([(0, 1.02), (7.8, 1.02), (7.8, 1.9), (3.6, 3.3), (0, 2.4)], 8.1, 12.2, red), body([(0, 2.3), (6.6, 2.3), (6.6, 3.0), (3.5, 4.55), (0, 2.85)], 0, 8.1, red)]
    b += slope(5.5, 13.0, 0, .6, 4.6, 4.77, tile, wave, over=(0, 0), thick=.12, step=.34) + slope(3.5, 13.0, .6, 8.7, 4.77, 2.62, tile, wave, over=(0, 0), thick=.12, step=.34) + slope(-.45, 3.5, 0, 8.2, 2.62, 4.6, tile, wave, axis="t", over=(0, 0), thick=.12, step=.34) + slope(3.5, 6.0, 0, 8.2, 4.6, 3.35, tile, wave, axis="t", over=(0, 0), thick=.12, step=.34) + slope(-.45, 3.6, 8.2, 12.6, 2.3, 3.32, tile, wave, axis="t", over=(0, 0), thick=.12, step=.34) + slope(3.6, 8.2, 8.2, 12.6, 3.32, 1.8, tile, wave, axis="t", over=(0, 0), thick=.12, step=.34)
    b += [q for line, n in ((R, 8.2), (L, 12.2), (B, 7.8), (E, 4.0)) for q in levels(line, 0, n, .95, 2.3 if n != 4.0 else 1.85, tones, .15)] + lit(R, [(2.5, 1.3, 1.0, 2.2, 2), (5.8, 1.3, 1.0, 2.2, 2)], dark, case="#5b332a", wide=.09, out=.07) + lit(L, [(3.0, 1.2, 1.0, 2.1, 2), (8.0, 1.2, 1.0, 2.1, 2)], dark, case="#5b332a", wide=.09, out=.07)
    put("237779575", "Tylna część drewnianego baru, ul. Osiedlowa", "the back part of the timber bar, under the other slopes of the same green tiled roof; its walls are drawn after the street part and its forms follow the height survey.",
        [22.9807516, 53.8386152], 12.5, 12.2, colors(red, tile, dark, base), b, cap=[2, 9, 2, 6], seen="the roof over the street part; the walls")

    put = writer(street, "ulica Śródmieście", "2024-09")
    brown, tones, roof, wave, trim = "#5f4038", ("#634339", "#5a3b33", "#68473d", "#553730"), "#9a5a54", "#8a4d48", "#6a4339"
    F, L, R, B = wall(6.8), left(7.1), side(6.8, 7.1), ((6.8, 7.1), (0, 7.1))
    corner = lambda da, db, c: dict(shape="loft", axis="t", rect_m=[-.55, 3.4, min(da, db), max(da, db)], from_m=1.92, to_m=4.1, ends_m=[[c, c + .01, 1.92, 2.02], [min(da, db), max(da, db), 4.0, 4.1]], color=roof, top=roof)  # noqa: E731
    b = [body([(0, LOW), (6.8, LOW), (6.8, 2.2), (3.4, 4.0), (0, 2.2)], 0, 7.1, brown), corner(-.45, 3.55, -.45), corner(7.55, 3.55, 7.54)] + slope(3.4, 6.8, -.45, 7.55, 4.0, 2.2, roof, wave, axis="t", over=(0, 0), thick=.1, step=.35) + slope(6.8, 7.35, -.45, 7.55, 2.2, 1.91, roof, axis="t", over=(0, 0), thick=.1) + [across(0, 3.4, [(0, 1.9), (7.1, 1.9), (7.1, 2.2), (3.55, 4.0), (0, 2.2)], brown)] + [dict(shape="loft", axis="d", rect_m=[-.5, 3.4, *q], from_m=1.95, to_m=4.12, ends_m=ends, color=roof, top=roof) for low, high in [([-.5, -.42, 1.95, 2.05], [-.5, 3.4, 4.02, 4.12])] for q, ends in (((-.5, 3.55), [low, high]), ((3.55, 7.6), [high, low]))]
    b += [q for line, n in ((F, 6.8), (L, 7.1), (R, 7.1), (B, 6.8)) for q in levels(line, 0, n, .05, 2.15, tones, .14)] + [on(line, c, n - c - .04, y, y + .128, tones[(5 * j + j // 3) % 4], out=.035) for line, n in ((F, 6.8), (B, 6.8), (L, 7.1)) for j in range(12) for y in [2.18 + .14 * j] for c in [(y - 2.1) * n / 2 / 1.9] if c < n / 2 - .1]
    b += [face(q, [(-.55, 1.75), (0, 2.02), (n / 2, 3.86), (n / 2, 4.14), (-.55, 2.03)], trim, out=.52, near=.44) for q, n in ((F, 6.8), (L, 7.1), (B, 6.8))] + [face(q, [(n / 2, 3.86), (n, 2.02), (n + .55, 1.75), (n + .55, 2.03), (n / 2, 4.14)], trim, out=.52, near=.44) for q, n in ((F, 6.8), (L, 7.1), (B, 6.8))]
    b += lit(L, [(7.1 - 4.45, 1.85, .95, 2.1, 2)], "#3a2a26", case="#4a322b", wide=.07, out=.06, glass="#d3d6d5") + leaf(L, 7.1 - 2.6, .92, .05, 2.12, "#6d6f72", "#4a322b") + [on(L, 1.7, 3.6, .8, .92, "#4a322b", out=.25)] + [q for s in (4.0, 4.4, 4.9) for q in clump(-.2, s, .4, .35, "#c94a6a", "#6f8a50", .92)] + clump(-.8, -.3, 1.4, 1.1, "#7f9a48", "#8fa856")
    b += [q for k in range(6) for q in clump(-.4 + 1.5 * k, -1.2, 1.7, 1.0, "#8a9a52", "#9aa85e")]
    put("gugik-762232-671172", "Drewniany pawilon o dwóch szczytach, ul. Śródmieście", "a small hut of brown half logs under two crossing gables of red-brown sheet with broad boards along the rakes: one gable, quite blank, faces the street over a low hedge, the other has the shop window with flowers and a grey door. The lettering on the window is left out.",
        [22.9873597, 53.8388128], 6.8, 7.1, colors(brown, roof, trim, "#6d625a", door="#6d6f72"), b, seen="the street gable and the left one with the door")



# ------------------------------------------------------------------------------------------------------------------ garages, stores and sheds
DATES.update({
    "gugik-759974-669762": (2005, 2020, "yard of freight containers"),
    "gugik-760009-669721": (2005, 2020, "yard of freight containers"),
    "gugik-760076-672471": (2005, 2018, "timber carport with a store of white blocks beside it"),
    "gugik-761903-670661": (1980, 2000, "row of seven sheet garages, each of another make"),
    "gugik-763855-672832": (1975, 1990, "row of garages by blocks of flats"),
    "bdot-1fdcc428-6447-24ad-e053-ca2ba8c0e5de": (1970, 1990, "low pavilion under a flat roof"),
    "gugik-762855-671456": (1985, 2010, "pair of garages under two slopes"),
    "gugik-760549-672193": (1980, 2005, "store clad in grey sheet"),
    "bdot-d9680bd3-5052-4af9-aefe-76691d0e36fc": (2005, 2018, "house in grey render under two falling roofs"),
    "gugik-764795-673139": (1935, 1965, "timber shed under a hipped roof of tar paper"),
    "gugik-762969-671029": (1970, 1990, "two-storey outbuilding under one slope"),
})


def box_(t0, t1, d0, d1, high, color, *, doors=False):
    """A freight container: ribbed walls between corner posts, or its end with two doors and their bars."""
    line, dark = ((t0, d0), (t1, d0)), "#" + "".join(f"{int(int(color[k:k + 2], 16) * .8):02x}" for k in (1, 3, 5))
    b, w = [slab(t0 + .02, t1 - .02, d0, d1, LOW, high, color)], t1 - t0
    if doors:
        b += [on(line, s - .02, s + .02, .2, high - .15, dark, out=.05) for s in (w * .2, w * .38, w * .5, w * .62, w * .8)]
    else:
        b += [on(line, w * (k + .5) / 12 - .035, w * (k + .5) / 12 + .035, .15, high - .12, dark, out=.02) for k in range(12)]
    return b + [on(line, s, s + .1, 0, high, dark, out=.03) for s in (.02, w - .12)] + [on(line, .02, w - .02, y, y + .12, dark, out=.03) for y in (.05, high - .12)]


def tin_garage(t0, t1, d0, d1, eave, peak, skin, roof, line_, leaves=2):
    """A garage of ribbed sheet with its gable to the front: two wings of a gate and a thin roof."""
    b, w = gabled(t0, t1, d0, d1, eave, peak, skin, roof, axis="t", over=(.12, .1), thick=.06), t1 - t0
    n = round(w / .24)
    F = ((t0, d0), (t1, d0))
    return b + [on(F, w * (k + .5) / n, w * (k + .5) / n + .03, .05, eave - .05, line_, out=.02) for k in range(n)] + [on(F, s - .02, s + .02, .05, eave, line_, out=.04) for s in ([.35, w - .35] + ([w / 2] if leaves == 2 else []))]


def yards(street):
    """Usługowa, Wiśniowa, Pełnikowa, Tytoniowa, Kolejowa, Waryńskiego, Wrzosowa, Robotnicza and Gajowa."""
    put = writer(street, "ulica Usługowa", "2024-09")
    blue, sand, pale, grey, wine, rust, terra = "#41689c", "#a8955a", "#b4bcc0", "#8f9896", "#74303f", "#a86a42", "#94523c"
    b = [q for a, z, c, h in ((.3, 2.6, blue, 2.6), (2.65, 4.85, "#48709f", 2.6), (4.9, 7.1, sand, 2.55), (7.15, 9.35, "#a08d50", 2.55), (9.4, 11.6, pale, 2.55), (11.7, 13.95, grey, 2.9), (14.0, 16.2, "#4a6fae", 2.75), (16.25, 18.6, "#4f74b0", 2.6)) for q in box_(a, z, 0, 5.2 if 4.8 < a < 11.6 else 10.4, h, c, doors=c in (blue, grey))]
    b += net((-1.0, -.9), (19.6, -.9), "#7d8580", high=1.7, gap=2.6)
    put("gugik-759974-669762", "Rząd kontenerów przy ul. Usługowej", "a yard walled in by freight containers set side by side, their ends to the road above a grassy bank: blue, sand yellow, pale grey, grey and blue again, the grey one a little taller, behind a wire fence.",
        [22.9518121, 53.8272959], 19.2, 10.9, colors(blue, blue, grey, "#8f8a80"), b, seen="the whole row")
    b = [q for a, z, c, h in ((0, 2.3, sand, 2.55), (2.35, 3.4, "#a08d50", 2.55), (3.45, 5.6, pale, 2.55), (5.65, 7.8, wine, 2.55), (7.85, 10.0, sand, 2.55), (10.05, 12.2, "#a3904f", 2.55), (12.25, 14.2, rust, 2.55), (14.4, 16.7, terra, 2.95)) for q in box_(a, z, 0, 5.4 if a < 14.3 else 10.9, h, c, doors=c == wine)] + [q for t, d, w, h in ((-1.8, -2.0, 3.0, 2.2), (2.2, -1.8, 2.6, 1.9), (6.5, -2.0, 3.0, 1.6), (10.5, -1.9, 3.2, 1.5), (14.5, -2.0, 3.0, 1.6), (18.3, -1.0, 2.8, 1.7)) for q in clump(t, d, w, h, "#7f9444", "#8fa352")]
    put("gugik-760009-669721", "Kontenery za skarpą, ul. Usługowa", "a second row of freight containers behind an overgrown bank: sand yellow, pale grey, wine red, yellow again, orange and a taller one in brick red; shrubs and tall grass hide their lower half.",
        [22.9523227, 53.8269258], 18.4, 10.9, colors(sand, sand, grey, "#8f8a80"), b, seen="the upper half of the row")

    put = writer(street, "ulica Wiśniowa", "2024-08")
    block, joint, tin, wood, dark, pale = "#dedbd3", "#aca79c", "#a6adb0", "#8d4f34", "#4a332c", "#c9cdce"
    F, L = wall(15.9), ((11.0, 9.6), (11.0, 0))
    b = [body([(11.0, LOW), (15.9, LOW), (15.9, 2.0), (11.0, 2.75)], 0, 9.6, block), pitch(10.95, 2.75, 16.1, 1.97, -.1, 9.7, "#8f8f8c", .1)] + blockwork(F, 11.0, 15.9, 0, 2.1, joint, .25, .52, .02) + blockwork(L, .1, 9.5, 0, 2.7, joint, .25, .52, .02) + [on(F, 11.0, 13.3, y, y + .022, joint, out=.02) for y in (2.1, 2.35)]
    b += slope(4.3, 11.2, -.35, 9.5, 3.0, 4.0, tin, "#969da0", axis="t", over=(0, 0), thick=.08, step=.4) + [pitch(4.25, 2.92, 11.25, 3.93, -.42, -.33, pale, .24), slab(4.18, 4.3, -.4, 9.5, 2.86, 3.02, pale)] + [pitch(4.3, 2.82, 11.1, 3.81, d, d + .1, wood, .14) for d in (.1, 1.9, 3.7, 5.5, 7.3, 9.1)]
    b += [slab(t - .1, t + .1, d - .1, d + .1, LOW, y, wood) for t, y in ((5.7, 3.05), (10.75, 3.75)) for d in (.2, 3.2, 6.2, 9.2)] + [body([(5.75, 2.35), (5.9, 2.35), (6.6, 3.1), (6.35, 3.1)], d - .06, d + .06, wood) for d in (.2, 3.2, 6.2, 9.2)] + [body([(10.6, 2.6), (10.75, 2.6), (10.0, 3.6), (9.8, 3.6)], d - .06, d + .06, wood) for d in (.2, 3.2, 6.2, 9.2)] + [on(L, 0, 9.4, 2.75, 3.8, tin, out=.08)] + [on(L, .3 * k, .3 * k + .04, 2.75, 3.8, "#949b9e", out=.1) for k in range(1, 31)]
    b += [on(L, .2, 5.4, .0, 1.5, "#8a6a50", out=1.0)] + logs(9.0, 10.9, 4.1, 1.5, 9, deep=5.2) + pent(0, 3.4, 3.2, 9.6, 3.75, 2.9, tin, "#98a0a4", "#868e92", axis="t", over=(.15, .1), step=.4) + [slab(.3, 4.0, .6, 3.1, LOW, 1.75, "#7a5a4a", top="#9a5f4c")]
    b += lane((-3.6, -.45), (5.6, -.45), "pales", dark, None, None, 1.3, 2.3) + gate((5.7, -.45), (9.7, -.45), 1.35, dark, fill="slats", n=2) + [on(((5.7, -.45), (9.7, -.45)), .2 * k + .03, .2 * k + .15, .1, 1.3, dark, out=.04) for k in range(20)] + lane((9.8, -.45), (11.0, -.45), "pales", dark, None, None, 1.3, 1.2) + [q for t in (1.2, 3.2) for q in clump(t, .2, 1.9, 1.7, "#6f8a42", "#7f9a50")]
    put("gugik-760076-672471", "Wiata i skład z białych pustaków, ul. Wiśniowa 103", "a carport over the whole drive, its slope of sheet rising from left to right on braced brown posts, with split wood stacked inside; to the right it leans on a store of bare white blocks with a falling roof, to the left stand a low red-roofed shed and one of grey sheet behind shrubs. A brown picket fence and gate.",
        [22.9557461, 53.8516086], 15.9, 9.6, colors(block, tin, wood, joint), b, seen="the whole front")
    tin, edge, plank, wire = "#a5adb2", "#8f979c", "#6a5548", "#4f7a5a"
    F, L = wall(6.3), left(12.5)
    b = [body([(0, LOW), (6.3, LOW), (6.3, 2.4), (0, 3.05)], 0, 12.5, tin)] + [pitch(-.25, 3.05, 6.55, 2.38, -.2, 12.7, "#8d9091", .07)] + slope(-.25, 6.55, -.2, 12.7, 3.07, 2.4, "#8d9091", "#7d8082", axis="t", over=(0, 0), thick=.09, step=.6) + [on(F, .42 * k, .42 * k + .035, 0, 3.02 - .07 * k * .62, edge, out=.025) for k in range(1, 15)]
    b += planks(L, 0, 9.3, 0, 2.95, (plank, "#75604f", "#604c40", "#7f6a58"), .2) + [on(L, 9.3, 12.4, 0, 2.9, "#3a322d", out=.04)] + plankdoor(L, 11.75, 1.25, .05, 2.6, ("#7a5a46", "#6d4f3e"), braces="#5b4234", out=.08) + logs(-.95, -.15, 1.6, 1.1, 5, deep=1.8) + [slab(-.3, -.2, .0, 12.5, 2.85, 2.98, "#6d6a66")]
    b += net((.1, -.55), (6.6, -.55), wire, high=1.5, gap=2.4) + gate((-1.5, -.6), (-.1, -.6), 1.5, wire, n=8) + gate((-4.0, -.6), (-1.6, -.6), 1.4, "#8f9496", n=12) + gate((-6.5, -.6), (-4.1, -.6), 1.4, "#8f9496", n=12)
    put("gugik-760549-672193", "Skład z szarej blachy, ul. Wiśniowa", "a long low store on the pavement, its street end clad in sheets of dull grey tin under one slope that falls to the right; the side towards the drive is of old boards with a dark opening, a plank door and split logs before it. Wire fence and gates.",
        [22.9627126, 53.8488824], 6.3, 12.5, colors(tin, "#8d9091", plank, "#8a8682"), b, seen="the front and the left side")

    put = writer(street, "ulica Pełnikowa", "2024-08")
    b = []
    for a, z, eave, peak, skin, roof, shade in ((.05, 2.8, 2.05, 2.32, "#a9b0b0", "#8f8a84", "#969d9d"), (3.0, 5.8, 2.28, 2.36, "#b9c0c4", "#9aa0a2", "#a6adb2"), (5.88, 9.75, 2.05, 2.7, "#6d3f38", "#9a6a5c", "#5d342e"), (9.87, 13.4, 2.0, 2.85, "#66392f", "#5a4640", "#562f27"), (13.52, 16.9, 1.95, 2.6, "#5b3d35", "#c0c3c2", "#4c322b"), (17.1, 20.7, 1.93, 2.64, "#5a3630", "#b2b5b4", "#4a2c27"), (20.8, 24.6, 1.93, 2.6, "#4f3f3b", "#c5c8c7", "#423431")):
        b += tin_garage(a, z, 0, 5.3, eave, peak, skin, roof, shade)
    put("gugik-761903-670661", "Siedem blaszanych garaży, ul. Pełnikowa", "seven sheet garages in a row at the end of a gravel yard, each of another make: two pale grey ones with nearly flat roofs, then five in browns and wine red with low gables, some of them edged in bright tin.",
        [22.9819298, 53.8344214], 24.7, 5.5, colors("#a9b0b0", "#9aa0a2", "#66392f", "#8f8a84"), b, seen="the whole row")

    put = writer(street, "ulica Tytoniowa", "2012-07")
    wall_, gold, shade, tar, dark, white, joint, red = "#a29a90", "#b98a3a", "#94692c", "#4f4b48", "#4a3a2c", "#cfcdc8", "#a9a6a0", "#6d3a30"
    F = wall(23.2)
    b = [slab(-.05, 18.2, .05, 5.1, -.6, 2.5, wall_)] + slope(-.1, 18.3, -.55, 5.3, 2.55, 3.25, tar, "#5a5552", over=(0, 0), thick=.14, step=1.0) + [slab(-.1, 18.3, -.68, -.55, 2.42, 2.66, "#6b6660"), slab(18.0, 18.35, -.2, 5.3, 2.4, 3.55, "#5d6f64")]
    for k, s in enumerate((.95, 3.1, 5.4, 7.75, 9.95, 12.35, 14.6, 16.85)):
        c, g = (red, "#54291f") if k < 2 else (gold, shade)
        b += [on(F, s - 1.03, s + 1.03, .02, 2.1, c, out=.04), on(F, s - .02, s + .02, .02, 2.1, dark, out=.06)] + joints(F, s - 1.0, s + 1.0, [.12 * n for n in range(1, 13)], g, .05, .02) + [on(F, s + q - .19, s + q + .19, 1.62, 1.98, "#4d575c", out=.06) for q in (-.75, -.27, .27, .75)] + [on(F, s + q, s + q + .3, y, y + .05, dark, out=.07) for q in (-1.0, .7) for y in (.35, 1.45)]
    b += [slab(11.05, 11.2, -.5, -.35, .3, 2.5, "#8f979a"), slab(18.35, 19.0, 0, .25, -.6, 1.65, white), slab(20.3, 23.2, 0, .25, -.6, 1.65, white), slab(22.95, 23.2, 0, 5.1, -.6, 1.65, white)] + blockwork(F, 18.35, 19.0, 0, 1.65, joint, .14, .3, .02) + blockwork(F, 20.3, 23.2, 0, 1.65, joint, .14, .3, .02) + gate((19.05, .1), (20.25, .1), 1.6, "#4d5350", n=9) + [slab(19.2, 19.9, 1.2, 2.0, 0, 1.1, "#c9b030")]
    b += slope(18.35, 23.6, -.2, 5.2, 2.35, 2.5, "#6a6f6b", "#5a5f5c", over=(0, 0), thick=.08, step=.5) + [slab(t, t + .1, d, d + .1, 1.6, 2.4, "#5a5f5c") for t in (19.1, 23.0) for d in (.1, 4.8)]
    put("gugik-763855-672832", "Rząd garaży z żółtymi wrotami, ul. Tytoniowa", "a row of garages by the blocks of flats, built into a slope: double gates of golden-brown boards with small panes at the top, two at the left painted dark red, under one low roof of tar paper, and at the right end a bin yard of white brick with a wire gate and a canopy. Seen here as they were in July 2012.",
        [23.0133129, 53.8529057], 23.2, 5.1, colors(wall_, tar, gold, "#8a857c"), raised(b, .95), seen="the whole front")

    put = writer(street, "ulica Kolejowa", "2024-09")
    cream, brown, white, dark = "#dcd8c9", "#5b4a42", "#efeee9", "#4d3a30"
    F, R, L = wall(14.4, .0, .1), side(14.5, 6.0), left(6.0)
    b = [slab(.05, 14.55, .02, 6.0, LOW, 3.0, cream), slab(-.15, 14.75, -.3, 6.15, 3.0, 3.22, brown, top="#7d7a78")] + lit(F, [(1.3, 1.15, .95, 2.0, 2), (3.35, 1.25, 1.05, 2.0, 2), (7.35, 1.0, .95, 2.0, 2), (10.55, 1.05, .97, 2.02, 2), (12.9, 1.1, .95, 2.0, 2)], white, out=.04, sill="#b9b5a8") + leaf(F, 5.35, .95, .1, 2.15, dark, "#3f302a") + [on(F, 8.0, 9.2, 1.98, 2.35, "#5d5f60", out=.28), slab(5.0, 6.0, -.75, .05, LOW, .1, "#a7a39a")]
    b += lit(R, [(3.0, 1.2, 1.0, 2.0, 2)], white) + lit(L, [(3.0, 1.2, 1.0, 2.0, 2)], white) + net((-4.0, -5.9), (17.5, -5.9), "#3f7a55", high=1.45, gap=2.5) + [q for t, w, h in ((-2.2, 3.0, 1.9), (1.8, 2.8, 2.0), (4.4, 2.6, 1.8), (7.7, 2.8, 2.1), (13.6, 2.6, 1.5)) for q in clump(t, -4.6, w, h, "#6d8f42", "#7d9f4e")]
    put("bdot-1fdcc428-6447-24ad-e053-ca2ba8c0e5de", "Kremowy pawilon pod lipą, ul. Kolejowa", "a low cream pavilion with a broad brown edge along its flat roof: four white windows of two lights and a brown door, all half hidden by shrubs, a great old lime and a green wire fence. The notice board is left out.",
        [23.0225548, 53.8536519], 14.6, 6.0, colors(cream, brown, white, "#a7a39a", door=dark), b, seen="the front between the shrubs")

    put = writer(street, "ulica Ludwika Waryńskiego", "2024-09")
    white, tin, seam, brown, dark, tan, siding = "#dedcd8", "#857a74", "#756a65", "#4d302a", "#3a2c28", "#bdb1a4", "#e9e8e2"
    F, L = wall(10.6), left(7.4)
    b = pent(0, 6.0, 0, 7.4, 2.7, 4.2, white, tin, seam, over=(.3, .4), thick=.09, step=.3) + pent(6.0, 10.6, 0, 7.4, 3.95, 2.95, tan, "#6d605a", "#5f534e", axis="t", over=(.12, .05), step=.5) + [slab(-.3, 6.3, -.53, -.4, 2.42, 2.6, dark), pitch(5.95, 3.88, 10.7, 2.88, -.2, -.1, dark, .24)]
    b += [on(F, 6.05, 10.55, LOW, .15, "#8f8a84", out=.03)] + leaf(F, .78, .95, .05, 2.2, brown, dark) + [on(F, .72, .84, .5, 1.9, "#8a7a70", out=.075)] + lit(F, [(1.72, .85, 1.2, 2.25, 1)], brown, out=.05, glass="#5b7088") + [on(F, 3.0, 5.98, .0, 2.45, dark, out=.03)] + [on(F, 3.05 + .245 * k, 3.27 + .245 * k, .03, 2.4, brown, out=.05) for k in range(12)] + lit(F, [(3.7, .5, 1.6, 2.2, 1), (5.3, .5, 1.6, 2.2, 1)], dark, out=.06)
    b += [on(F, 6.75, 9.65, .02, 2.4, dark, out=.03)] + [on(F, 6.8 + .235 * k, 7.0 + .235 * k, .04, 2.35, "#54332c", out=.05) for k in range(12)] + [on(F, 5.95, 6.05, 0, 3.9, "#8a5a44", out=.05), on(F, 9.75, 10.4, .1, 2.15, "#8a7a6e", out=.04)] + pipes([(5.9, -.25)], 2.5, dark, .09)
    b += lane((-2.6, -7.0), (6.4, -7.0), "pales", "#46302a", None, None, 1.15, 2.5) + [slab(6.5, 7.2, -7.3, -6.7, LOW, 1.45, "#8d6a54", pattern="brick"), slab(6.42, 7.28, -7.38, -6.62, 1.45, 1.58, "#7a5a4a")]
    put("gugik-762855-671456", "Dwa garaże pod różnymi dachami, ul. Waryńskiego", "two garages side by side in a yard: the left one white, with a brown door, a small window and boarded gates under a slope of ribbed sheet that comes down to the street, the right one in tan render with a dark gate under a roof that falls sideways. A fence of brown pales with a brick pier.",
        [22.9970486, 53.8410887], 10.6, 7.4, colors(white, tin, brown, "#8f8a84", door=brown), b, seen="the whole front")

    put = writer(street, "ulica Wrzosowa", "2024-09")
    grey, tin, seam, white, red = "#a7a9ae", "#66747b", "#59666d", "#efeeec", "#8d4030"
    F, L, U, R = wall(7.45), ((0, 10.7), (0, 0)), wall(7.2, 2.3), side(7.4, 10.8)
    b = [body([(0, LOW), (7.45, LOW), (7.45, 6.95), (0, 3.85)], 0, 2.4, grey), body([(0, LOW), (7.2, LOW), (7.2, 6.95), (0, 5.75)], 2.3, 10.7, grey)]
    b += slope(-.75, 8.0, -.45, 2.4, 3.55, 7.2, tin, seam, axis="t", over=(0, 0), thick=.13, step=.5) + [pitch(-.75, 3.4, 8.0, 7.05, -.52, -.42, "#56636a", .26)] + slope(-1.0, 7.9, 2.25, 11.2, 5.6, 7.08, tin, seam, axis="t", over=(0, 0), thick=.13, step=.5) + [pitch(-1.0, 5.45, 7.9, 6.93, 2.18, 2.28, "#56636a", .26), slab(-1.12, -1.0, 2.2, 11.2, 5.42, 5.62, "#56636a"), slab(-.88, -.75, -.5, 2.3, 3.3, 3.5, "#56636a")]
    b += lit(F, [(5.44, .95, 3.65, 4.98, 2), (5.3, 1.3, 1.25, 2.45, 2), (1.51, .86, 1.18, 2.4, 1)], white, out=.04, glass="#7d8f8d", sill="#c9cacb") + lit(L, [(4.8, 1.5, 3.5, 4.8, 2), (4.8, 1.6, 1.0, 2.4, 2)], white, out=.04) + leaf(L, 9.4, 1.0, .1, 2.15, "#5a5f64", white) + lit(R, [(5.0, 1.3, 1.2, 2.4, 2)], white) + [slab(.0, 7.45, -.02, .05, LOW, .3, "#8d8f93"), slab(6.2, 6.8, 5.0, 5.5, 6.6, 7.75, "#6d6f74")]
    b += slope(-3.4, .4, -.7, 1.6, 2.0, 2.85, tin, seam, axis="t", over=(0, 0), thick=.1, step=.5) + [slab(t, t + .1, -.55, -.45, LOW, y, red) for t, y in ((-3.2, 2.0), (-1.4, 2.4), (.1, 2.75))] + lattice((-3.2, -.5), (.1, -.5), .1, 1.95, red)
    b += [q for k in range(6) for q in cypress(.6 + 1.5 * k, -2.0, .55, 1.35, ("#5d8240", "#6b904c", "#517438"))] + net((-3.4, -2.8), (11.0, -2.8), "#8a9094", high=1.3, gap=2.4)
    put("bdot-d9680bd3-5052-4af9-aefe-76691d0e36fc", "Szary dom pod opadającymi dachami, ul. Wrzosowa", "a grey rendered house whose front hides under one long slope climbing from a low left eave to the full height on the right, with a second roof of the same grey-blue sheet stepping out above it; three white windows of different sizes, a porch behind a red lattice at the left corner, a row of young thujas along a wire fence. The far side is guessed.",
        [22.9673721, 53.8507793], 7.5, 10.8, colors(grey, tin, white, "#8d8f93", chimney="#6d6f74"), b, cap=[1, 6, 3, 9], seen="the front and the edge of the left side")

    put = writer(street, "ulica Robotnicza", "2024-08")
    board, tones, tar, patch, rib = "#4b3a33", ("#4d3b34", "#43332d", "#56443b", "#3d2e29"), "#57544f", "#63605a", "#7a4a40"
    F, R, L = wall(6.6, .6), side(6.6, 5.0), left(9.4)
    b = [slab(0, 6.6, .6, 9.3, LOW, 1.95, board), slab(6.5, 10.9, 4.8, 8.7, LOW, 1.9, board), tent([(-.4, .1), (7.1, .1), (7.1, 9.7), (-.4, 9.7)], [(4.0, 2.6), (4.0, 8.4)], 1.85, 3.85, tar, under="#3d3833")] + slope(6.4, 11.2, 4.4, 9.0, 2.35, 2.0, tar, patch, over=(0, 0), thick=.09, step=.9)
    b += planks(F, 0, 6.6, 0, 1.95, tones, .16) + planks(R, .6, 5.0, 0, 1.95, tones, .16) + planks(wall(4.3, 4.8, 6.6), 0, 4.3, 0, 1.2, tones, .16) + plankdoor(F, 1.35, .85, .05, 1.8, ("#6a5a4e", "#75655a"), braces="#4a3a32", out=.07) + plankdoor(F, 4.6, 1.7, .05, 1.8, ("#3f302a", "#4a3932"), leaves=2, out=.07)
    b += [slab(6.65, 10.9, 4.7, 4.8, 0, 1.2, board)] + lattice((6.7, 4.72), (10.9, 4.72), 1.2, 1.9, "#7a5648") + [q for t, d, w, h in ((3.2, -1.2, 1.2, 1.3), (7.6, 2.8, 2.0, 1.4), (9.6, 3.2, 1.4, 1.0)) for q in clump(t, d, w, h, "#7f9a4c", "#8fa85a")] + [slab(-2.2, -1.0, -1.6, -.6, 0, .65, "#8f8272")]
    b += net((-3.5, -5.6), (12.0, -5.6), "#4a6a58", high=1.2, gap=2.4)
    put("gugik-764795-673139", "Stara drewniana szopa pod papą, ul. Robotnicza", "an old shed of nearly black boards under a big sagging hipped roof of tar paper, a grey plank door at the left and a pair of low gates; to the right a lower wing whose upper wall is a lattice of laths. Bushes and lumber in front of it.",
        [23.0279553, 53.8551721], 10.9, 9.4, colors(board, tar, "#6a5a4e", "#5d5048"), b, cap=[2, 5, 3, 8], seen="the front")

    put = writer(street, "ulica Gajowa", "2012-07")
    mauve, brown, wood, light = "#b3a49a", "#5a4138", "#b99a6a", "#e6e2da"
    F, R = wall(4.5), side(4.5, 8.6)
    b = [body([(0, LOW), (4.5, LOW), (4.5, 4.55), (0, 4.0)], 0, 8.6, mauve), pitch(-.4, 3.98, 4.75, 4.6, -.35, 8.9, brown, .16)] + pent(4.5, 8.6, 0, 8.6, 3.0, 1.9, wood, "#7a7470", "#6a6460", axis="t", over=(.05, .1), step=.5) + [slab(-.5, -.4, -.35, 8.9, 3.85, 4.05, brown)]
    b += lit(F, [(2.28, 1.1, 2.45, 3.45, 2)], light, out=.04, sill=brown, glass="#6d7a80") + levels(R, .2, 8.4, 3.0, 4.45, (wood, "#c2a475", "#ae8f60"), .2) + planks(wall(4.1, 0, 4.5), 0, 4.1, 0, (2.95, 1.9), ("#9a8a74", "#8d7d68", "#a5957e"), .2) + stack(3.4, 5.6, 4.2, 5.3, "#8a6050", .5, .5, pattern="brick") + stack(3.6, 7.2, 4.2, 5.3, "#8a6050", .5, .5, pattern="brick")
    b += [q for t, d, w, h in ((.6, -2.0, 2.4, 1.5), (3.0, -2.2, 2.4, 2.0)) for q in clump(t, d, w, h, "#7f9f48", "#8faf56")] + [q for k in range(6) for q in cypress(4.6 + 1.25 * k, -2.2 - .1 * (k % 2), 1.2, 2.6 + .3 * (k % 3), ("#6f9040", "#7d9e4c", "#628238"))] + lane((-3.4, .5), (-.4, -1.0), "pales", "#8a7a6a", None, None, 1.5, 2.0)
    put("gugik-762969-671029", "Piętrowy budynek gospodarczy za żywopłotem, ul. Gajowa", "a narrow outbuilding of two low storeys in mauve-grey render under one brown slope, one white window high in its street end; the upper part of the right side is boarded in fresh yellow wood, and a lower shed of boards stands against it. Thujas and shrubs hide the ground floor. Seen here as it was in July 2012.",
        [22.9983179, 53.8371542], 8.6, 8.6, colors(mauve, brown, light, "#8f867c", chimney="#8a6050"), b, cap=[1, 3.5, 2, 7], seen="the upper half of the front and right side")



DATES.update({
    "gugik-757611-673871": (1995, 2015, "long shed of dark ribbed sheet"),
    "bdot-fff1eca5-1e17-4b4d-9762-21de4871066c": (2005, 2020, "carport under one steep slope"),
    "bdot-9ede6f2a-9639-4629-8efc-309899bd4032": (1985, 2010, "garage of brown ribbed sheet"),
    "gugik-765290-673046": (1990, 2015, "shed of grey sheet behind a wall of field stones"),
    "gugik-762952-671142": (1970, 2010, "garage and wood stores built on to one another"),
    "gugik-761910-670207": (1985, 2010, "boarded shed under a steep sheet roof"),
    "gugik-762956-670968": (1990, 2015, "garage under a graphite roof with a taller store behind"),
    "bdot-1fdcc428-d142-24ad-e053-ca2ba8c0e5de": (1975, 1995, "lodge of a car park with a portico of square piers"),
    "gugik-762879-671245": (1995, 2015, "store of white blocks, its other half closed with boards"),
    "gugik-760352-672319": (1960, 1990, "store of rough boards with an open bay for wood"),
    "gugik-761521-670260": (1965, 1990, "abandoned row of sheds under a rusty roof"),
    "gugik-760507-672216": (1980, 2005, "glazed lean-to behind a pair of houses"),
    "gugik-760369-671801": (2015, 2023, "steel carport with a white store"),
    "gugik-761087-672489": (2005, 2020, "garden shed of stained boards"),
    "bdot-1fdcc428-cb77-24ad-e053-ca2ba8c0e5de": (1950, 1975, "outbuilding with four doors in a row"),
    "gugik-760403-672287": (1985, 2010, "garage under one steep slope"),
    "gugik-762759-671112": (1985, 2010, "long low timber annexe"),
    "gugik-762983-671243": (1995, 2010, "double garage under a hipped sheet roof"),
    "gugik-760330-672425": (1995, 2010, "pair of low sheds of brown sheet"),
    "gugik-765131-672898": (2008, 2020, "garden shelter with an open timber gable"),
    "gugik-760322-672333": (1990, 2010, "carport of brown sheet and wicker panels"),
    "gugik-760869-672552": (1980, 2010, "two garages under low gables"),
    "1443945675": (1965, 1985, "low service annexe in pink render"),
    "1107489317": (1970, 1990, "store of white silicate blocks"),
    "1107489861": (1930, 1965, "open-jointed timber shed with a lean-to"),
    "1085382217": (1998, 2008, "canopies of a petrol station with glazed barrel vaults"),
})


def sheds(street):
    """Pensjonatowa, Wiśniowa, Westerplatte, Jesionowa, Proletariacka, Widłakowa, Kanałowa and Konopnickiej."""
    put = writer(street, "ulica Pensjonatowa", "2024-08")
    wine, groove, tile, wave = "#5a3a38", "#4a2e2d", "#8a6a62", "#775850"
    F, L, R = wall(12.5), left(5.9), side(12.5, 5.9)
    b = pent(0, 12.5, 0, 5.9, 2.2, 2.75, wine, tile, wave, over=(.3, .4), thick=.1, step=.28) + [q for line, n in ((F, 12.5), (L, 5.9), (R, 5.9)) for q in [on(line, .25 * k, .25 * k + .05, 0, 2.18, groove, out=.02) for k in range(1, int(n / .25))]] + [slab(-.3, 12.8, -.5, -.4, 2.02, 2.16, "#4a3632")]
    b += lane((-.8, -1.0), (13.2, -1.0), "iron", "#33302f", None, ("#9a948c", .2), 1.55, 2.8) + tree(4.0, -1.8, 1.1, .5, 2.4, ("#7f9a4c", "#8fa85a", "#6f8a42")) + [q for t, d, w, h in ((11.0, -2.0, 2.6, 2.8), (13.2, -1.2, 2.6, 3.4)) for q in clump(t, d, w, h, "#4f5f3a", "#5d6d44")]
    put("gugik-757611-673871", "Długa szopa z bordowej blachy, ul. Pensjonatowa", "a long low shed of wine-brown ribbed sheet with no opening towards the road, under a gentle slope of faded red-brown tiles, behind an iron fence; a young tree stands before it and bushes close its right end.",
        [22.9194650, 53.8653697], 12.5, 5.9, colors(wine, tile, "#4a3632", "#9a948c"), b, seen="the whole front and the left end at a slant")

    put = writer(street, "ulica Wiśniowa", "2024-08")
    tin, wood, pale, red, brown = "#b9bfc0", "#8d5a42", "#d5d8d8", "#a5484a", "#5a3a34"
    b = slope(-.45, 5.95, -.4, 12.4, 2.4, 3.98, tin, "#a5acad", axis="t", over=(0, 0), thick=.08, step=.4) + [pitch(-.5, 2.3, 6.0, 3.88, d - .05, d + .05, pale, .26) for d in (-.42, 12.42)] + [slab(5.92, 6.02, -.45, 12.45, 3.72, 4.05, pale)] + [pitch(-.4, 2.24, 5.9, 3.8, d, d + .1, wood, .14) for d in (.1, 2.5, 4.9, 7.3, 9.7, 12.0)]
    b += [slab(t - .1, t + .1, d - .1, d + .1, LOW, y, wood) for t, y in ((.15, 2.4), (5.5, 3.7)) for d in (.15, 4.0, 8.0, 12.0)] + [slab(.05, .25, 0, 12.1, 2.2, 2.4, wood)] + [body([(.15, 1.6), (.3, 1.6), (.95, 2.55), (.75, 2.5)], d - .05, d + .05, wood) for d in (.15, 4.0, 8.0, 12.0)]
    b += [on(((5.65, 12.1), (5.65, 0)), 9.9, 12.0, .4, 3.7, red, out=.03, near=-.02)] + lane((5.62, 12.0), (5.62, 2.2), "boards", brown, None, None, 1.7, 2.4) + lane((-1.8, -.7), (5.9, -.7), "boards", "#7a4f42", None, None, 1.55, 1.9) + [slab(2.4, 4.0, 6.5, 8.0, 0, .9, "#7d8a92")]
    put("bdot-fff1eca5-1e17-4b4d-9762-21de4871066c", "Wiata pod stromą połacią, ul. Wiśniowa", "an open carport on braced timber posts, its one steep slope of sheet edged with broad pale boards and climbing from a low eave on the left to nearly four metres on the right, with a red tarpaulin hung in its corner and a fence of brown boards before it. The print on the tarpaulin is left out.",
        [22.9552666, 53.8517551], 5.6, 12.1, colors(wood, tin, brown, "#9a948c"), b, seen="the street end")

    put = writer(street, "ulica Obrońców Westerplatte", "2024-08")
    brown, groove, red, tile, wave = "#54413e", "#453431", "#93383f", "#8f4f42", "#7d4338"
    F, R, L = wall(9.2), side(9.2, 7.3), left(7.2)
    b = gabled(0, 9.2, 0, 7.2, 2.65, 3.3, brown, tile, wave, axis="t", at=2.6, eave2=1.85, over=(.15, .2), thick=.08, step=.26)
    b += [on(F, .3 * k, .3 * k + .06, 0, (2.65 + .25 * min(.3 * k, 2.6) if .3 * k < 2.6 else 3.3 - .22 * (.3 * k - 2.6)) - .04, groove, out=.02) for k in range(1, 31)] + [on(R, 0, 4.0, 0, 1.82, red, out=.03), on(R, 4.0, 7.2, 0, 1.82, "#8a6a66", out=.03)] + [on(R, .25 * k, .25 * k + .07, 0, 1.8, "#7f2f36" if .25 * k < 3.9 else "#7a5c58", out=.045) for k in range(1, 29)] + [on(L, .3 * k, .3 * k + .06, 0, 2.6, groove, out=.02) for k in range(1, 24)]
    b += [on(F, 3.4, 6.2, .05, 2.05, "#4d3b38", out=.03), on(F, 4.78, 4.82, .05, 2.05, "#33282a", out=.05)]
    put("bdot-9ede6f2a-9639-4629-8efc-309899bd4032", "Garaż z brązowej i czerwonej blachy, ul. Obrońców Westerplatte", "a wide low garage patched together of ribbed sheet, dark brown along the drive and red, then greyish brown at the end facing the street, under a flat gable of red-brown sheet whose ridge lies far to one side.",
        [22.9874997, 53.8332267], 9.4, 7.3, colors(brown, tile, red, "#7a726a"), b, seen="the front along the drive and the right end")

    put = writer(street, "ulica Jesionowa", "2024-08")
    tin, groove, dark, roof, stone, grain, cap = "#a9b1b3", "#949c9f", "#5d6162", "#8b8f8d", "#a08c7c", ("#8f7a6c", "#b09c8a", "#7f7068", "#a5876f"), "#b5654a"
    F, R, L = wall(11.9), side(11.9, 5.9), left(4.9)
    b = pent(3.4, 11.7, .1, 5.6, 2.15, 2.6, tin, roof, "#7a7e7c", over=(.35, .4), thick=.08, step=.35) + pent(.1, 3.4, .1, 4.8, 2.1, 2.35, dark, roof, "#7a7e7c", over=(.2, .3), thick=.07, step=.35) + [slab(3.05, 12.05, -.44, -.34, 1.98, 2.14, "#4a4b4a")]
    b += [on(F, .3 * k, .3 * k + .06, 0, 2.1, groove if .3 * k > 3.4 else "#4c5051", out=-.07, near=-.12) for k in range(1, 39)] + [on(F, s - .06, s + .06, 0, 2.15, "#4a4b4a", out=-.03, near=-.12) for s in (3.4, 7.6)] + [on(side(11.7, 5.5), .3 * k, .3 * k + .06, 0, 2.2, groove, out=.02) for k in range(1, 18)]
    P = lambda s: (-4.0 + s * .995, -3.4 + s * .1)  # noqa: E731
    for k in range(7):                                                                           # field stones between piers with tiled caps, sagging in the middle
        a, z = P(2.9 * k), P(2.9 * k + 2.9)
        line = (a, z)
        b += [face(line, [(.2, -.3), (2.7, -.3), (2.7, .95), (2.1, .72), (1.45, .64), (.8, .72), (.2, .95)], stone, out=.16, near=-.16)] + [on(line, .25 + .41 * i + .1 * (j % 2), .55 + .41 * i + .1 * (j % 2), .05 + .2 * j, .22 + .2 * j, grain[(i * 3 + j * 5) % 4], out=.185) for i in range(6) for j in range(3)]
    b += [q for k in range(8) for t, d in [P(2.9 * k)] for q in (slab(t - .24, t + .24, d - .24, d + .24, LOW, 1.3, stone), slab(t - .34, t + .34, d - .34, d + .34, 1.3, 1.42, cap), slab(t - .26, t + .26, d - .26, d + .26, 1.42, 1.52, "#77787a"), *(slab(t - .255, t + .255, d - .255, d - .1, .1 + .28 * i, .3 + .28 * i, grain[(i + k) % 4]) for i in range(4)))]
    put("gugik-765290-673046", "Blaszana szopa za murem z polnych kamieni, ul. Jesionowa", "a low shed of pale grey ribbed sheet, darker at its left end, whose dark-edged roof rises to the back; before it a garden wall of field stones that sags between piers capped with red tiles.",
        [23.0353449, 53.8540984], 11.9, 5.9, colors(tin, roof, dark, stone), b, seen="the front and the wall before it")

    put = writer(street, "ulica Proletariacka", "2024-09")
    wine, groove, tar, tin, orange, dark, oak = "#5d302b", "#4c2622", "#6a5a54", "#93a5ad", "#96602f", "#2f2624", "#8a5a34"
    F, L, R = wall(12.6), left(5.1), side(12.6, 5.1)
    b = [body([(0, LOW), (4.6, LOW), (4.6, 2.55), (0, 2.05)], 0, 5.1, wine), body([(8.5, LOW), (12.6, LOW), (12.6, 1.95), (8.5, 2.5)], 0, 5.1, wine), body([(4.4, LOW), (8.6, LOW), (8.6, 2.55), (4.4, 3.1)], 0, 5.1, wine)]
    b += [pitch(-.25, 2.04, 4.7, 2.58, -.3, 5.3, tar, .1), pitch(8.4, 2.53, 12.9, 1.93, -.3, 5.3, tar, .1)] + slope(3.6, 9.0, -.35, 5.3, 3.3, 2.55, tin, "#82949c", axis="t", over=(0, 0), thick=.08, step=.45)
    b += [on(F, .25 * k, .25 * k + .05, 0, 2.05, groove, out=.02) for k in (*range(1, 13), *range(45, 50))] + [on(F, 3.25, 5.8, .02, 2.05, dark, out=.03), on(F, 8.6, 11.1, .02, 2.1, dark, out=.03)] + [on(F, 3.18, 3.28, 0, 2.15, "#a9a39c", out=.05), on(F, 3.18, 5.85, 2.05, 2.15, "#a9a39c", out=.05)] + [on(F, 4.9 + .1, 5.7, .02, 1.3, "#7d5f42", out=.05)]
    b += plankdoor(F, 7.13, 2.3, .03, 2.45, (orange, "#8c582b", "#a06834"), leaves=2, out=.05) + [face(F, pts, oak, out=.12) for pts in ([(6.05, .2), (6.2, .05), (7.05, 1.15), (6.95, 1.25)], [(6.05, 2.3), (6.95, 1.25), (7.05, 1.35), (6.2, 2.4)], [(8.2, 2.3), (8.05, 2.4), (7.2, 1.35), (7.3, 1.25)], [(8.2, .2), (7.3, 1.25), (7.2, 1.15), (8.05, .05)])]
    b += planks(F, 9.0, 9.35, .02, 1.7, ("#c2a878", "#b5986a"), .12, out=.06) + planks(F, 10.1, 10.75, .02, 1.5, ("#a5876a", "#c9b184"), .16, out=.06) + [q for t, w, h in ((2.4, .7, .9), (11.9, 1.2, .5)) for q in clump(t, -.7, w, h, "#6d8a48", "#7f9a56")]
    put("gugik-762952-671142", "Garaż i drewutnia z pomarańczowymi wrotami, ul. Proletariacka", "a row of stores built on to one another under three little roofs: wings of dark red ribbed sheet to the left and right, between them an open garage, a pair of orange-brown plank gates with crossed braces under a raised roof of pale blue sheet, and an open bay full of boards. The wall of grey blocks behind belongs to the next plot; the car is left out.",
        [22.9982405, 53.8382120], 12.6, 5.1, colors(wine, tar, dark, "#8a8078", door=orange), b, seen="the whole front")

    put = writer(street, "ulica Widłakowa", "2019-06")
    board, tones, tin, rib = "#4a3630", ("#4c3832", "#42302b", "#564039", "#3c2b26"), "#8a7f84", "#786d72"
    F, L, R = wall(5.9, 0, 3.5), ((3.5, 7.2), (3.5, 0)), side(9.4, 7.2)
    b = [across(3.5, 9.4, [(0, LOW), (7.2, LOW), (7.2, 2.65), (1.8, 3.6), (0, 2.45)], board)] + slope(3.2, 9.75, -.35, 1.8, 2.23, 3.62, tin, rib, over=(0, 0), thick=.07, step=.2) + slope(3.2, 9.75, 1.8, 7.5, 3.62, 2.6, tin, rib, over=(0, 0), thick=.07, step=.2)
    b += planks(F, 0, 5.9, 0, 2.4, tones, .17) + planks(L, 0, 5.4, 0, (2.65, 3.55), tones, .17) + planks(L, 5.4, 7.2, 0, (3.55, 2.45), tones, .17) + planks(R, 0, 7.2, 0, 2.4, tones, .17) + plankdoor(L, 3.4, 2.3, .03, 2.1, ("#43312c", "#3a2a26"), leaves=2, out=.07) + [face(L, [(4.75, 2.55), (5.05, 2.55), (5.05, 2.85), (4.75, 2.85)], "#b5aea6", out=.1)]
    b += logs(.6, 2.7, 5.4, 1.5, 9, deep=1.2) + [slab(.4, 2.9, 5.2, 6.8, 1.5, 1.6, "#8a8a86")] + lane((3.0, -1.1), (10.6, -1.1), "slats", "#8a5f4a", None, None, .55, 2.4)
    put("gugik-761910-670207", "Brązowa szopa z desek, ul. Widłakowa", "a shed of upright boards stained nearly black, with a wide double door and a round plate in its left gable, under a steep roof of purple-grey ribbed sheet whose long slope falls away from the street; split wood is stacked beside it. Seen here as it was in June 2019.",
        [22.9815645, 53.8303064], 9.4, 8.4, colors(board, tin, "#3a2a26", "#7a7068"), b, cap=[5, 8, 2, 5], seen="the front and the left gable")

    put = writer(street, "ulica Kanałowa", "2024-09")
    white, slate, rib, dark = "#e3e2de", "#53585d", "#474c51", "#33373b"
    F, R, L = wall(4.6), side(4.6, 11.8), left(11.8)
    b = pent(0, 4.6, 0, 4.1, 1.95, 2.85, white, slate, rib, over=(.12, .15), thick=.09, step=.3) + pent(0, 4.6, 4.1, 11.8, 3.35, 3.95, white, slate, rib, axis="t", over=(.05, .2), step=.4) + [slab(-.15, 4.75, -.28, -.15, 1.66, 1.98, dark), slab(4.7, 4.78, -.2, 4.1, 1.66, 1.95, dark)]
    b += [on(F, .3, 4.3, .03, 1.65, "#d3d2cc", out=.04)] + joints(F, .3, 4.3, [.42, .83, 1.24], "#b5b4ae", .055, .02) + lit(R, [(7.0, 1.2, 1.3, 2.4, 2)], "#e9e8e4") + leaf(R, 10.0, .95, .05, 2.1, "#8a8d90", "#e9e8e4") + [on(L, .1, 11.7, LOW, .25, "#a5a29c", out=.03)]
    b += lane((4.9, -1.0), (10.5, -1.0), "boards", "#6d4d3e", None, None, 1.25, 1.9) + clump(6.6, .8, 3.0, 3.8, "#6f8f42", "#7f9f50") + [dict(rect_m=[7.4, 9.6, 0, 2.6], from_m=0, to_m=1.45, shape="bush", color="#7f9a4e", top="#8aa458")]
    put("gugik-762956-670968", "Garaż pod grafitową blachą, ul. Kanałowa", "a low white garage with a sectional door right on the street, under a slope of graphite sheet with a dark fascia, and behind it a taller store under a roof that falls sideways. A big elder and a board fence stand to the right.",
        [22.9980312, 53.8366158], 4.6, 11.8, colors(white, slate, dark, "#a5a29c"), b, seen="the front and the roofs")

    put = writer(street, "ulica Marii Konopnickiej", "2024-08")
    white, slate, dark = "#e4e4e2", "#5a5552", "#4a4745"
    F, D, R = wall(4.9, 0, 2.0), ((2.0, 7.3), (2.0, 0)), side(6.9, 7.3)
    b = [slab(2.0, 6.9, 0, 7.3, LOW, 2.72, white), slab(-.35, 7.15, -.3, 7.6, 2.72, 2.98, slate, top="#6d6966"), slab(-.2, 7.0, -.15, 7.45, 2.6, 2.74, white), slab(0, 2.0, 0, 7.3, LOW, .06, "#a9a59f")] + [slab(.0, .38, d, d + .38, LOW, 2.62, white) for d in (0, 1.7, 3.4, 5.1, 6.9)]
    b += lit(F, [(1.1, .75, 1.05, 2.15, 1), (2.35, .75, 1.05, 2.15, 1)], "#f2f1ee", out=.04, glass="#6f8296", sill="#6d5f58") + lit(D, [(6.1, .75, 1.05, 2.15, 1), (2.5, .75, 1.05, 2.15, 1)], "#f2f1ee", out=.04, glass="#6f8296", sill="#6d5f58") + leaf(D, 4.6, 1.0, .1, 2.15, "#e9e8e4", "#c9c7c2", ((.15, .85, .45, .92),)) + lit(R, [(3.0, 1.0, 1.05, 2.15, 2)], "#f2f1ee", sill="#6d5f58") + stack(4.4, 2.4, 2.9, 3.5, "#8a8683", .3, .3)
    put("bdot-1fdcc428-d142-24ad-e053-ca2ba8c0e5de", "Biały domek przy parkingu, ul. Marii Konopnickiej", "a little white lodge by a car park under a flat dark-edged roof that runs out to the left over a portico of square white piers; behind them a door between two windows, and two more tall windows towards the street. The road signs before it are left out.",
        [22.9948127, 53.8516903], 6.9, 7.3, colors(white, slate, "#f2f1ee", "#a9a59f", door="#e9e8e4", chimney="#8a8683"), b, cap=[3, 6, 2, 5], seen="the front and the portico")


def sheds_two(street):
    """Limanowskiego, Wiśniowa, Torfowa, Wilcza, Złota, Legionów, Wybickiego, Proletariacka, Jagodowa, Świerkowa and Kręta."""
    put = writer(street, "ulica Bolesława Limanowskiego", "2024-09")
    block, joint, osb, brown = "#dcdad5", "#b9b6ae", "#b98a66", "#7a4a3a"
    F = wall(11.8)
    b = pent(0, 6.4, 0, 4.1, 3.05, 2.35, block, "#5d5a57", over=(.05, .05), thick=.08) + pent(6.4, 11.4, 0, 4.1, 3.1, 2.4, osb, "#5d5a57", over=(.02, .05), thick=.08) + blockwork(F, 0, 6.4, 0, 3.05, joint, .25, .52, .02) + [on(F, 6.4 + 1.25 * k, 6.42 + 1.25 * k, 0, 3.1, "#9a7050", out=.02) for k in range(1, 4)] + [on(F, 6.4, 11.4, 1.52, 1.545, "#9a7050", out=.02)]
    b += [on(F, 6.5 + .37 * k % 4.8, 6.7 + .37 * k % 4.8, .2 + (.53 * k) % 2.6, .28 + (.53 * k) % 2.6, ("#c99c78", "#a87b58")[k % 2], out=.018) for k in range(40)] + [slab(11.4, 11.8, 0, .15, LOW, 3.05, brown), slab(11.3, 11.95, -.05, 4.15, 3.0, 3.14, brown)]
    b += thujas((12.6, -.8), (18.6, -1.6), 7, 1.2, 4.0, ("#6f9434", "#7da242", "#618428"))
    put("gugik-762879-671245", "Skład z pustaków i płyt, ul. Limanowskiego", "a long low store with no openings to the street, laid in bare white blocks on the left and closed with panels of pressed chips on the right, between ivy and a row of tall thujas. The yard before it is full of a stonemason's gravestones, which are left out.",
        [22.9972052, 53.8391424], 11.8, 4.1, colors(block, "#5d5a57", brown, "#a5a29c"), b, seen="the whole front")

    put = writer(street, "ulica Wiśniowa", "2024-08")
    board, tones, tar, dark, post = "#87807a", ("#8a837d", "#7c756f", "#96908a", "#706a64"), "#6b655f", "#3b2f2a", "#5d453a"
    F, L = wall(3.5, .1, 4.1), ((4.1, 6.4), (4.1, .1))
    b = [body([(4.1, LOW), (7.6, LOW), (7.6, 2.3), (4.1, 2.95)], .1, 6.4, board), pitch(3.7, 3.0, 7.95, 2.25, -.2, 6.7, tar, .09), pitch(-.4, 2.0, 3.8, 3.0, -.2, 6.7, tar, .09), pitch(-.4, 1.86, 3.8, 2.86, -.24, -.18, "#7a5a4c", .22)] + planks(F, 0, 3.5, 0, (2.93, 2.28), tones, .15, out=.035) + planks(L, 0, 6.3, 0, 2.9, tones, .17, out=.035)
    b += [slab(t - .08, t + .08, d - .08, d + .08, LOW, y, post) for t, y in ((.1, 2.05), (2.1, 2.5)) for d in (.1, 3.2, 6.2)] + [slab(0, 4.1, 6.3, 6.4, LOW, 2.05, dark)] + logs(.2, 3.2, 5.0, 1.75, 11, deep=1.2) + [slab(3.2, 4.0, 1.2, 5.0, 0, 1.5, "#7d6248")] + [on(((3.18, 5.0), (3.18, 1.2)), .1 + .3 * k, .36 + .3 * k, .05 + .27 * j, .28 + .27 * j, ("#c9ae86", "#b5946a", "#d9c4a0")[(k + j) % 3], out=.03) for k in range(12) for j in range(5)]
    b += lane((-6.4, -1.0), (3.9, -1.0), "iron", "#3b3a3c", None, None, 1.35, 2.5) + thujas((-6.0, .2), (-.8, .2), 6, 1.0, 2.7, ("#4f7a3c", "#5b8846", "#446b32"))
    put("gugik-760352-672319", "Szopa z surowych desek i drewutnia, ul. Wiśniowa 55", "a store of weathered grey boards standing on the pavement and, under the other slope of the same low roof, an open bay stacked with split wood up to its beams; a row of thujas behind an iron fence to the left.",
        [22.9598051, 53.8500909], 7.6, 6.4, colors(board, tar, dark, "#8a8078"), b, cap=[4.5, 7, 1, 5], seen="the whole front")
    put = writer(street, "ulica Torfowa", "2024-08")
    rust, streak, wood, shade, blue, pale = "#a8765e", "#b9a59a", "#6a4a3c", "#332c28", "#6d97b0", "#c9cdca"
    F = wall(12.6)
    b = [across(0, 12.6, [(.25, LOW), (3.9, LOW), (3.9, 3.6), (.25, 2.75)], shade)] + slope(-.2, 12.85, -.4, 4.1, 2.62, 3.7, rust, "#8d5f4a", over=(0, 0), thick=.07, step=.45) + [q for k in range(9) for q in slope(.6 + 1.38 * k, .95 + 1.38 * k, -.38, .9 + .5 * (k % 3), 2.7, 2.7 + .24 * (1.28 + .5 * (k % 3)), streak, over=(0, 0), thick=.03)]
    b += [slab(t - .07, t + .07, .02, .16, LOW, 2.7, wood) for t in (.1, 1.4, 2.8, 4.3, 6.6, 9.0, 10.8, 12.5)] + [on(F, 0, 3.0, y, y + .09, wood, out=-.05, near=-.12) for y in (.9, 1.7)] + [on(wall(12.6, .2), a, z, y0, y1, c, out=.03) for a, z, y0, y1, c in ((3.1, 4.1, .4, 2.4, pale), (6.8, 8.9, .3, 2.4, blue), (9.1, 10.3, 1.0, 2.2, "#5d7f94"))]
    b += [q for t, d, w, h in ((-1.0, -1.0, 3.0, 2.0), (4.9, -.7, 3.0, 3.2), (6.8, -.8, 1.8, 1.7), (10.4, -.7, 2.8, 2.6), (12.2, -.7, 2.4, 2.5), (14.6, -1.0, 3.2, 1.6)) for q in clump(t, d, w, h, "#5d7f38", "#6d8f46")]
    put("gugik-761521-670260", "Opuszczone szopy pod rdzawą blachą, ul. Torfowa", "an abandoned row of open sheds under one roof of rusting sheet with paler streaks: bare posts at the left, a blue panel and dark openings behind a wall of ivy and shrubs.",
        [22.9757811, 53.8310018], 12.6, 3.9, colors(shade, rust, wood, "#7a7068"), b, seen="the front between the shrubs")
    put = writer(street, "ulica Wiśniowa", "2024-08")
    tin, rib, frame, pane, brown = "#b9c3c8", "#a5b0b6", "#b5b9b8", "#46525a", "#5b3a33"
    F, L, R = wall(7.4), left(6.2), side(7.4, 6.2)
    b = [slab(.02, 7.38, .02, 6.2, LOW, 1.2, brown), slab(.1, 7.3, .1, 6.2, 1.2, 2.25, "#59646a")] + slope(-.1, 7.5, -.3, 6.2, 2.2, 3.05, tin, rib, over=(0, 0), thick=.07, step=.3) + [q for line, n in ((F, 7.4), (L, 6.2), (R, 6.2)) for q in (*(on(line, n * k / 6 - .035, n * k / 6 + .035, 1.2, 2.2, frame, out=.03) for k in range(7)), *(on(line, 0, n, y, y + .06, frame, out=.035) for y in (1.2, 1.72, 2.15)))]
    b += [on(F, 7.4 * k / 6 + .06, 7.4 * (k + 1) / 6 - .06, 1.28, 1.7, pane, out=-.05, near=-.09) for k in range(6)] + logs(.4, 1.2, -.5, .9, 4, deep=.45) + clump(5.9, -.7, 1.4, 1.0, "#c0485a", "#6f8a50")
    b += [q for t, w, h in ((-2.0, 2.0, 7.2), (-.7, 1.9, 7.6)) for q in cypress(t, -1.9, w, h, ("#3f5c36", "#48663e", "#37522e"))]
    put("gugik-760507-672216", "Przeszklona dobudówka, ul. Wiśniowa", "a glazed lean-to across the ground floor of a pair of houses: brown boards below, a band of dark panes in pale frames, and a roof of light ribbed sheet rising to the wall behind. Two tall thujas stand before it; the fence belongs to the houses behind.",
        [22.9620662, 53.8490866], 7.4, 6.2, colors(brown, tin, frame, "#8a8078"), b, seen="the front over the fence")

    put = writer(street, "ulica Wilcza", "2024-08")
    white, joint, dark, slat, foot_ = "#e2e3e2", "#c3c6c6", "#3b4044", "#474d56", "#b5b1a8"
    F, L, R = wall(4.0), left(6.0), ((4.0, 0), (4.0, 6.0))
    b = [slab(0, 4.0, 0, 6.0, LOW, 2.78, white)] + [q for line, n in ((F, 4.0), (L, 6.0), (R, 6.0)) for q in joints(line, 0, n, [.23 * k for k in range(1, 12)], joint, .015, .02)] + [pitch(-.25, 2.78, 7.85, 3.12, -.35, 6.3, dark, .16), slab(0, .12, -.05, .07, 0, 2.8, dark), slab(3.9, 4.02, -.05, .07, 0, 2.9, dark)] + [slab(t, t + .12, d, d + .12, LOW, 3.1, dark) for t in (7.4,) for d in (0, 5.8)] + [slab(4.0, 7.5, d, d + .1, 2.86, 3.0, dark) for d in (0, 5.85)]
    b += [q for k in range(6) for q in lane((-3.4 + 2.5 * k, -4.6), (-1.0 + 2.5 * k, -4.6), "slats", slat, None, (foot_, .2), 1.0, 2.4)] + [on(((-3.5, -4.55), (11.6, -4.55)), 0, 15.1, .2, .95, "#565c66", out=0, near=-.02)]
    put("gugik-760369-671801", "Czarna wiata z białym schowkiem, ul. Wilcza", "a slim black steel carport over a drive, with a white store of grooved panels under its left half; before it a low wall with a fence of graphite bands.",
        [22.9595717, 53.8453858], 7.6, 6.0, colors(white, dark, slat, foot_), b, cap=[1, 3, 2, 4], seen="the front and the left side")

    put = writer(street, "ulica Złota", "2023-10")
    board, tones, tin, rib = "#6d3f34", ("#70423a", "#643930", "#7a4a3e"), "#77545c", "#67474e"
    F, R, L = wall(4.4, 0, 2.6), side(7.0, 6.2), ((2.6, 6.2), (2.6, 0))
    b = gabled(2.6, 7.0, 0, 6.2, 2.1, 2.75, board, tin, rib, axis="t", at=4.8, over=(.3, .35), thick=.07, step=.2) + [q for line, n in ((F, 4.4), (R, 6.2), (L, 6.2)) for q in levels(line, 0, n, .05, 2.0, tones, .14)] + [on(F, max(0, (y - 2.1) * 3.3), 4.4 - max(0, (y - 2.1) * 3.3), y, y + .13, tones[k % 3], out=.03) for k in range(4) for y in [2.02 + .14 * k]]
    b += pent(0, 2.6, .1, 6.2, 1.95, 1.9, board, tin, rib, over=(.1, .1), thick=.06, step=.2) + levels(wall(2.6, .1), 0, 2.6, .05, 1.88, tones, .14) + slope(6.8, 7.5, 6.0, 7.8, 2.03, 1.95, tin, rib, axis="t", over=(0, 0), thick=.07, step=.2) + [slab(7.2, 7.32, 7.5, 7.62, LOW, 1.95, "#4d2f28")] + plankdoor(L, 3.0, 1.0, .05, 1.85, tones, braces="#4d2f28", out=.07)
    b += net((8.6, -1.5), (8.6, 8.5), "#4a5052", high=1.4, gap=2.4) + net((1.5, -1.5), (8.6, -1.5), "#4a5052", high=1.4, gap=2.4) + cypress(3.6, -.8, .7, 1.7, ("#5d7f45", "#6b8d52", "#50703a"))
    put("gugik-761087-672489", "Ogrodowa szopa z bejcowanych desek, ul. Złota", "a garden shed of red-brown level boards under a low gable of purplish sheet, blank on the street side, with a lower store against its far side and a wire fence round it. The far side is guessed.",
        [22.9710500, 53.8511983], 7.1, 6.4, colors(board, tin, "#4d2f28", "#8a8078"), b, cap=[3.5, 6, 2, 5], seen="the gable and the right side")

    put = writer(street, "ulica Legionów", "2024-09")
    white, grey, tin, edge, red, brown = "#dbd9d3", "#a5a4a0", "#8f9799", "#6f7a80", "#a34c38", "#5a3f34"
    F, L = wall(5.1), left(9.0)
    b = [body([(0, LOW), (5.1, LOW), (5.1, 3.65), (0, 2.9)], 0, 9.0, white), on(F, 0, 5.1, LOW, 2.88, grey, out=.02), face(F, [(0, 2.85), (5.1, 2.85), (5.1, 3.62), (0, 2.88)], grey, out=.02)] + slope(-.45, 5.1, -.2, 9.2, 2.86, 3.68, tin, "#7d8587", axis="t", over=(0, 0), thick=.08, step=.5) + [pitch(-.45, 2.74, 5.1, 3.56, -.28, -.2, edge, .24)]
    b += [on(F, 4.0, 4.75, 1.95, 3.2, "#4a3a30", out=.03)] + planks(F, 4.05, 4.7, 2.0, 3.15, ("#7a5a42", "#6b4d38"), .16, out=.05) + pipes([(-.1, -.15)], 2.8, "#8f9698", .13)
    b += leaf(L, 2.8, 1.0, .05, 2.05, red, "#7d3a2c") + leaf(L, 6.3, .95, .05, 2.05, red, "#7d3a2c") + leaf(L, 7.8, .78, .05, 2.05, red, "#7d3a2c", ((.2, .8, .6, .9),)) + lit(L, [(4.6, 1.0, .85, 1.85, 2)], brown, out=.04) + stack(1.6, 5.2, 2.9, 3.85, "#c9c0ae", .5, .45)
    b += lane((-6.5, -2.0), (6.2, -1.6), "iron", "#3f6250", None, None, 1.1, 2.2)
    put("bdot-1fdcc428-cb77-24ad-e053-ca2ba8c0e5de", "Budynek gospodarczy z rzędem ceglastych drzwi, ul. Legionów", "a whitewashed outbuilding against the tall blank wall of its neighbour, with a row of three brick-red doors and a brown window to the yard; the street end is bare grey render with one wooden hatch high under the slope. A green iron fence.",
        [22.9955524, 53.8385677], 5.1, 9.0, colors(white, tin, brown, "#a5a29c", door=red, chimney="#c9c0ae"), b, cap=[1, 4, 2, 7], seen="the street end and the left side")

    put = writer(street, "ulica Wiśniowa", "2024-08")
    peach, grey, tin, edge, wood = "#c9a58c", "#bdb5ac", "#a9b1b5", "#a3adb3", "#9a5f42"
    F, R = wall(6.4), side(6.4, 7.1)
    b = [body([(0, LOW), (6.4, LOW), (6.4, 3.68), (0, 2.7)], 0, 7.1, peach), on(F, 0, 6.4, LOW, 1.5, grey, out=.02), pitch(-1.95, 2.42, 6.65, 3.74, -.35, 7.3, "#9aa2a6", .1), pitch(-1.95, 2.3, 6.65, 3.62, -.42, -.34, edge, .26)] + [slab(-1.75, -1.6, d, d + .15, LOW, 2.42, wood) for d in (.05, 6.8)] + [slab(-1.8, .05, d, d + .12, 2.2, 2.38, wood) for d in (.05, 6.8)]
    b += [on(R, 0, 7.1, .0, 3.6, tin, out=.03)] + [on(R, .3 * k, .3 * k + .06, .05, 3.58, "#949da1", out=.05) for k in range(1, 24)] + lane((-3.8, -1.9), (3.7, -1.9), "mesh", "#33473c", None, ("#8f8a84", .15), 1.35, 2.3) + [on(((-3.8, -1.9), (3.7, -1.9)), 0, 7.5, .2, 1.3, "#3f5f4c", out=.0, near=-.02)]
    b += [q for a, z in ((3.8, 5.5), (5.55, 7.3), (7.35, 9.1)) for q in gate((a, -1.95), (z, -1.95), 1.45, "#4d362e", fill="iron", n=9)] + [on(((3.8, -1.95), (9.1, -1.95)), .19 * k + .02, .19 * k + .14, .15, 1.4, "#54392f", out=.03) for k in range(28)]
    put("gugik-760403-672287", "Garaż pod skośnym dachem z podcieniem, ul. Wiśniowa 53", "a garage whose blank street wall, grey below and peach above, stands under one slope climbing to the right and carried on past the wall at the left on orange posts; its right side is clad in silver ribbed sheet. A fence hung with green netting and a brown gate.",
        [22.9605494, 53.8497805], 6.4, 7.1, colors(peach, "#9aa2a6", wood, grey), b, cap=[1, 5, 2, 5], seen="the front and, from the right, the ribbed side")

    put = writer(street, "ulica Józefa Wybickiego", "2024-09")
    board, tones, tin, cream = "#6a4636", ("#6d4938", "#61402f", "#775040"), "#7d6055", "#d9d0ba"
    F, L = wall(3.6), left(12.2)
    b = gabled(0, 3.6, 0, 12.2, 2.5, 3.05, board, tin, "#6d5248", axis="t", at=1.5, eave2=2.3, over=(.25, .3), thick=.08, step=.35) + levels(L, 0, 12.2, .15, 2.45, tones, .15) + levels(F, 0, 3.6, .15, 2.3, tones, .15) + [on(q, 0, n, LOW, .15, "#8a8078", out=.03) for q, n in ((L, 12.2), (F, 3.6))]
    b += lit(L, [(12.2 - 10.3, 1.35, 1.0, 2.0, 1), (12.2 - 4.95, .85, 1.2, 1.85, 1), (12.2 - 3.75, .85, 1.2, 1.85, 1), (12.2 - 1.6, 1.2, .95, 2.1, 1)], cream, out=.07, glass="#a59a78") + leaf(L, 12.2 - 7.6, .9, .1, 2.05, "#4d332a", cream) + lit(F, [(1.8, 1.2, 1.0, 2.0, 2)], cream, out=.07)
    b += thujas((.2, -1.6), (6.4, -1.8), 7, 1.1, 3.4, ("#5f8a3a", "#6d9846", "#517a2f")) + [q for d, h in ((8.6, 1.7), (6.6, .8), (5.4, .6), (3.0, .6)) for q in clump(-.8, d, 1.1, h, "#5d7a40", "#6d8a4c")] + gate((-2.2, -1.9), (-.4, -1.8), 1.5, "#4d362e")
    put("gugik-762759-671112", "Długa drewniana dobudówka, ul. Wybickiego", "a long low annexe clad in brown level boards, seen along its side: a wide window, two small square ones and a tall one near the street, all in cream frames, under a flat gable of brown sheet; tall clipped thujas hide its street end.",
        [22.9953117, 53.8380683], 3.6, 12.2, colors(board, tin, cream, "#8a8078", door="#4d332a"), b, cap=[1, 2.5, 3, 9], seen="the left side")

    put = writer(street, "ulica Proletariacka", "2012-07")
    log, tones, tin, rib, door = "#97573c", ("#9a5a3e", "#8c5036", "#a66446"), "#5b4041", "#523839", "#54332c"
    F, L = wall(5.9), left(4.9)
    b = [slab(0, 5.9, 0, 4.9, LOW, 2.12, log), tent([(-.35, -.35), (6.25, -.35), (6.25, 5.2), (-.35, 5.2)], [(2.6, 2.4), (3.4, 2.4)], 2.05, 3.3, tin, under="#4d2c2c")]
    b += levels(F, 0, 5.9, .05, 2.1, tones, .16) + levels(L, 0, 4.9, .05, 2.1, tones, .16) + [q for s in (1.72, 4.25) for q in (on(F, s - 1.2, s + 1.2, 0, 2.05, "#b0aba6", out=.055), on(F, s - 1.12, s + 1.12, .03, 1.98, door, out=.07), *(on(F, s - 1.12 + .17 * k, s - 1.1 + .17 * k, .05, 1.96, "#472a24", out=.085) for k in range(1, 13)))] + [on(F, .1, .35, .0, 2.05, "#8a4a38", out=.06, pattern="brick")]
    b += pent(5.9, 8.9, .3, 4.9, 2.1, 1.75, "#5a4338", tin, rib, axis="t", over=(.1, .15), thick=.06, step=.26) + [on(wall(3.0, .3, 5.9), .1, 2.9, 0, 1.75, "#33261f", out=.02)] + [q for t, w, h in ((4.0, 2.2, 2.0), (5.8, 1.8, 1.7), (7.8, 2.0, 1.8), (9.6, 1.5, 1.6)) for q in clump(t, -3.4, w, h, "#7f9a52", "#8faa60")] + lane((-3.2, -4.6), (1.0, -4.6), "iron", "#33333a", None, ("#8f8a86", .4), 1.15, 2.1) + net((1.2, -4.6), (11.0, -4.6), "#54565a", high=1.2, gap=2.6)
    put("gugik-762983-671243", "Podwójny garaż pod czterospadowym dachem, ul. Proletariacka 18", "a double garage with two brown up-and-over doors in a wall of red-brown logs, under a hipped roof of dark red sheet, with a lower open store for wood on the right; shrubs hide the right door. Seen here as it was in July 2012.",
        [22.9987962, 53.8390840], 9.0, 4.9, colors(log, tin, door, "#8a8078", door=door), b, cap=[1, 5, 1, 4], seen="the front")

    put = writer(street, "ulica Jagodowa", "2012-07")
    wine, groove, tin = "#4d2f2c", "#3f2523", "#a59ca0"
    F, L = wall(6.7), left(6.4)
    b = pent(0, 3.3, 0, 6.4, 2.35, 2.15, wine, tin, "#928a8e", over=(.08, .1), thick=.06, step=.3) + pent(3.4, 6.7, 0, 6.4, 2.25, 2.05, wine, tin, "#928a8e", over=(.08, .1), thick=.06, step=.3) + [on(F, .19 * k, .19 * k + .05, .05, 2.2, groove, out=.02) for k in range(1, 35)] + [on(L, .19 * k, .19 * k + .05, .05, 2.2, groove, out=.02) for k in range(1, 33)] + [on(F, 1.4, 1.44, .05, 2.2, "#2f1c1a", out=.035)]
    b += [q for t, w, h in ((-.2, 1.2, 2.9), (1.4, .6, 2.6), (3.6, 1.4, 2.9), (5.2, .7, 2.7), (6.8, 1.1, 2.9)) for q in cypress(t, -1.4, w, h, ("#4f8a34", "#5b9840", "#437a2a"))] + [q for t, w, h in ((8.6, 2.8, 2.9), (10.8, 2.8, 2.8)) for q in clump(t, -1.4, w, h, "#4f7f34", "#5d8f42")] + lane((-6.0, -3.6), (6.6, -3.6), "pales", "#6a3a36", None, None, 1.0, 2.2)
    put("gugik-760330-672425", "Dwie niskie szopy z bordowej blachy, ul. Jagodowa", "two low flat-roofed sheds of dark wine-red ribbed sheet, side by side behind a row of thujas and a low picket fence. Seen here as they were in July 2012.",
        [22.9595082, 53.8510076], 6.7, 6.4, colors(wine, tin, groove, "#8a8078"), b, seen="the front between the thujas")

    put = writer(street, "ulica Świerkowa", "2024-08")
    tile, wave, oak, brick, pale, fence_ = "#5b504b", "#4d433f", "#a5794a", "#7a4336", "#d5c9b0", "#3b302d"
    b = slope(-.35, 7.95, -.45, 3.0, 2.3, 3.7, tile, wave, over=(0, 0), thick=.11, step=.32) + slope(-.35, 7.95, 3.0, 6.0, 3.7, 2.35, tile, wave, over=(0, 0), thick=.11, step=.32) + [across(2.0, 7.6, [(1.6, LOW), (5.6, LOW), (5.6, 2.45), (3.0, 3.6), (1.6, 3.0)], pale), slab(1.95, 2.05, 1.6, 5.6, LOW, 2.45, brick, pattern="brick")]
    G, W = ((-.2, 5.7), (-.2, -.2)), ((1.95, 5.6), (1.95, 1.6))
    b += [face(G, [(-.3, 2.2), (0, 2.33), (2.7, 3.55), (2.7, 3.78), (-.3, 2.42)], oak, out=.06, near=-.06), face(G, [(2.7, 3.55), (5.9, 2.25), (6.2, 2.1), (6.2, 2.34), (2.7, 3.78)], oak, out=.06, near=-.06), on(G, .4, 5.4, 2.4, 2.58, oak, out=.05, near=-.05), on(G, 2.62, 2.78, 2.5, 3.6, oak, out=.05, near=-.05), face(G, [(1.4, 2.55), (1.55, 2.55), (2.68, 3.2), (2.68, 3.35)], oak, out=.04, near=-.04), face(G, [(4.0, 2.55), (4.15, 2.55), (2.72, 3.35), (2.72, 3.2)], oak, out=.04, near=-.04)]
    b += [slab(-.28, -.12, d, d + .16, LOW, 2.35, oak) for d in (-.1, 5.4)] + [slab(3.6, 3.76, -.2, -.04, LOW, 2.35, oak), slab(7.5, 7.66, -.2, -.04, LOW, 2.35, oak)] + leaf(W, 2.1, .95, .05, 2.05, "#6d4a38", oak, ((.2, .8, .5, .92),)) + stack(1.4, 2.4, 3.2, 4.35, brick, .6, .6, pattern="brick") + logs(2.2, 7.4, .3, 1.75, 17, deep=1.2)
    P = lambda s: (-5.6 + .78 * s, 2.0 - .625 * s)  # noqa: E731
    b += [q for k in range(4) for q in lane(P(3.4 * k + .3), P(3.4 * k + 3.1), "pales", fence_, None, ("#8f8a86", .1), 1.75, 4)] + [q for k in range(5) for t, d in [P(3.4 * k)] for q in (slab(t - .25, t + .25, d - .25, d + .25, LOW, 1.85, brick, pattern="brick"), slab(t - .33, t + .33, d - .33, d + .33, 1.85, 2.0, "#77787a"))]
    put("gugik-765131-672898", "Altana z otwartym drewnianym szczytem, ul. Świerkowa 13", "a garden shelter under a roof of brown tiles whose gable stands open on honey-coloured posts, with a tie beam and two braces; behind it a brick wall with a door, a brick chimney, and split wood stacked along the whole eave. A tall fence of dark pales between brick piers.",
        [23.0327158, 53.8528496], 7.6, 5.6, colors(pale, tile, oak, "#8f8a86", door="#6d4a38", chimney=brick), b, cap=[3, 7, 2.4, 4], seen="the open gable and the front")

    put = writer(street, "ulica Wiśniowa", "2024-08")
    brown, groove, tin, wick, shade = "#4b3330", "#3d2927", "#6a5a58", "#8a5344", "#744536"
    F, R = wall(4.5), side(4.5, 9.2)
    b = [body([(0, LOW), (4.4, LOW), (4.4, 3.0), (0, 3.85)], 0, .12, brown), slab(0, .12, 0, 9.2, LOW, 3.8, brown), slab(0, 4.4, 9.1, 9.2, LOW, 3.0, brown)] + slope(-.1, 4.75, -.2, 9.4, 3.9, 2.98, tin, "#5b4c4a", axis="t", over=(0, 0), thick=.09, step=.4) + [on(F, .28 * k, .28 * k + .06, 0, 3.82 - .19 * .28 * k, groove, out=.02) for k in range(1, 16)]
    b += [slab(4.3, 4.42, d, d + .12, LOW, 3.0, brown) for d in (0, 3.0, 6.0, 9.05)] + [on(R, a + .08, a + 2.95, .05, 1.7, wick, out=-.02, near=-.08) for a in (.05, 3.05, 6.05)] + [on(R, a + .08 + .48 * i, a + .53 + .48 * i, .05 + .165 * j, .19 + .165 * j, (wick, shade)[(i + j) % 2], out=.0 + .02 * ((i + j) % 2), near=-.02) for a in (.05, 3.05, 6.05) for i in range(6) for j in range(10)]
    b += [face(R, [(a, 3.0), (a + .1, 3.0), (a + .75, 2.35), (a, 2.3)], brown, out=.0, near=-.08) for a in (.1, 3.1, 6.1)] + [q for t, d, w, h in ((-1.2, -1.2, 2.8, 3.8), (.8, -1.6, 2.4, 1.9)) for q in clump(t, d, w, h, "#5d7f38", "#6d8f46")]
    put("gugik-760322-672333", "Wiata z brązowej blachy i wikliny, ul. Wiśniowa 54", "a carport walled in towards the street with dark brown ribbed sheet, its slope falling to the drive; the open side is closed up to breast height with woven brown panels between posts. A great shrub covers its left corner.",
        [22.9593691, 53.8502467], 4.5, 9.2, colors(brown, tin, wick, "#8a8078"), b, seen="the front and the right side")

    put = writer(street, "ulica Kręta", "2024-08")
    green, white, tin, rib, brown, tones = "#8fae86", "#e4e2da", "#59575a", "#4c4a4d", "#4f3430", ("#54382f", "#4a3029", "#5e4038")
    b = gabled(0, 4.0, 0, 5.3, 2.02, 2.65, green, tin, axis="t", at=2.0, over=(.3, .3), thick=.08) + [q for k in range(19) for d in [-.03 + .3 * k] for t0, t1, y0, y1 in ((-.3, 2.0, 1.945, 2.67), (2.0, 4.3, 2.67, 1.945)) for q in slope(t0, t1, d, d + .05, y0, y1, rib, axis="t", over=(0, 0), thick=.085)] + gabled(4.1, 7.8, 0, 5.3, 2.02, 2.58, white, "#9a9b9a", "#8a8b8a", axis="t", at=6.0, over=(.3, .3), thick=.08, step=.3)
    b += [pitch(4.0, 1.95, 6.0, 2.55, -.36, -.29, "#d9d8d2", .11), pitch(6.0, 2.55, 7.95, 1.95, -.36, -.29, "#d9d8d2", .11), pitch(-.15, 1.92, 2.0, 2.58, -.36, -.29, tin, .11), pitch(2.0, 2.58, 4.15, 1.92, -.36, -.29, tin, .11)] + joints(wall(3.7, 0, 4.1), .6, 3.1, [2.1, 2.22], "#c9c7bf", .02, .015)
    b += [on(wall(3.7, 0, 4.1), .2, 3.5, 0, 1.98, brown, out=.03)] + [on(wall(3.7, 0, 4.1), .25 + .16 * k, .38 + .16 * k, .03, 1.95, tones[k % 3], out=.05) for k in range(20)] + [on(wall(4.0), .3, 3.7, 0, 1.95, "#7f9e76", out=.03), on(wall(4.0), 1.98, 2.02, 0, 1.95, "#6d8a66", out=.045)]
    b += [q for a, z in ((-6.4, 4.0),) for line in [((a, .4), (z, -.75))] for q in (*planks(line, 0, 10.4, .05, 1.5, tones, .17, out=.03), on(line, 0, 10.4, .3, .4, brown, out=0, near=-.05))]
    put("gugik-760869-672552", "Dwa garaże pod niskimi szczytami, ul. Kręta", "two garages side by side under low gables, the left one in green render with a graphite roof, half behind a fence of brown boards, the right one with a brown plank gate below a white boarded gable and a roof of grey sheet.",
        [22.9678380, 53.8519210], 7.8, 5.3, colors(green, tin, brown, "#8a8078"), b, seen="the whole front")


def older(street):
    """Sucharskiego, Prądzyńskiego and the petrol station at the corner of Chreptowicza."""
    put = writer(street, "ulica Majora Henryka Sucharskiego", "2024-09")
    pink, brick, dark, door = "#d9b3a0", "#8a4d40", "#5b3a32", "#6d443a"
    F, L = wall(5.55), left(5.7)
    b = [body([(0, LOW), (5.55, LOW), (5.55, 3.3), (0, 3.05)], 0, 5.7, pink), pitch(-.1, 3.05, 5.7, 3.31, -.15, 5.7, dark, .14)] + [on(q, 0, n, LOW, .3, brick, out=.03) for q, n in ((F, 5.55), (L, 5.7))] + leaf(L, 4.34, 1.15, .1, 2.2, door, dark) + [on(L, 5.7 - d - w / 2, 5.7 - d + w / 2, 2.45, 2.65, dark, out=.04) for d, w in ((5.0, .6), (3.44, .85), (1.99, .85), (.77, .8))] + [on(F, s - .43, s + .43, 2.72, 2.92, dark, out=.04) for s in (2.98, 4.2)] + pipes([(-.1, .1)], 3.0, dark, .1)
    b += [slab(-.8, 0, .7, 2.0, LOW, .08, "#a7a39a"), slab(-1.5, -.4, 3.7, 4.8, 0, 1.55, "#dcdcd6"), slab(-1.5, -.4, 2.6, 3.65, 0, 1.55, "#4fae54")]
    put("1443945675", "Różowa przybudówka techniczna, ul. Sucharskiego", "a small service annexe in pale pink render on a brick-red foot, with one brown sheet door and a row of narrow ventilation slots close under its flat roof; two clothes bins stand before it, without their labels.",
        [22.9901885, 53.8379430], 5.6, 5.7, colors(pink, dark, door, brick, door=door), b, seen="the front and the left side with the door")
    block, joint, red, tar, iron, brown = "#d9d8d4", "#b0aea8", "#9a4a3c", "#5d5652", "#3f4144", "#7a5232"
    F, R, L = wall(11.9), side(11.9, 6.0), left(6.1)
    b = pent(0, 11.9, 0, 6.1, 4.6, 3.9, block, tar, over=(.05, .1), thick=.1) + [slab(-.05, 11.95, -.12, 0, 4.5, 4.75, red)] + [q for line, n in ((F, 11.9), (L, 6.1), (R, 6.0)) for q in blockwork(line, 0, n, 0, 4.5 if n > 10 else 3.9, joint, .25, .4, .02)] + lit(F, [(1.55, .8, .75, 1.75, 1)], brown, out=.05)
    b += [q for q in grid(((-1.6, -.5), (.1, -.5)), 0, 1.7, .5, 1.7, "iron", iron)] + stack(1.0, 2.4, 4.3, 5.5, "#c9c7c1", .5, .5) + [slab(4.6, 4.95, 2.0, 2.35, 4.2, 4.9, "#a9573f")]
    b += tree(5.6, -2.2, 3.4, .8, 5.6, ("#5f8038", "#6d9044", "#557534")) + tree(9.2, -2.0, 3.4, .6, 4.4, ("#6d8f42", "#7d9f4e", "#5d7f36")) + [q for t, w, h in ((3.6, 2.2, 1.9), (7.4, 2.6, 2.0), (11.6, 2.6, 3.0)) for q in clump(t, -2.4, w, h, "#7f9a4c", "#8faa58")]
    put("1107489317", "Magazyn z białej cegły za gruszami, ul. Sucharskiego", "a tall windowless store of white silicate blocks under a flat roof with a red edge, with one small brown window low at the left; pear trees grown against it hide its right half.",
        [22.9918241, 53.8384156], 11.9, 6.1, colors(block, tar, brown, "#a5a29c", chimney="#c9c7c1"), b, seen="the left half of the front")
    put = writer(street, "ulica Generała Ignacego Prądzyńskiego", "2012-07")
    board, tones, tin, rib, dark = "#6d625a", ("#7d7269", "#6b6058", "#8a7f75", "#5f554e"), "#a5aaa8", "#949997", "#2f2925"
    F, R, L, E = wall(5.5), side(9.2, 5.0), left(5.0), wall(3.9, -.75, 5.5)
    b = [across(0, 9.2, [(0, LOW), (5.0, LOW), (5.0, 2.6), (2.6, 4.45), (0, 2.6)], dark)] + slope(-.25, 9.4, -.35, 2.6, 2.37, 4.47, tin, rib, over=(0, 0), thick=.07, step=.45) + slope(-.25, 9.4, 2.6, 5.4, 4.47, 2.3, tin, rib, over=(0, 0), thick=.07, step=.45)
    b += planks(F, 0, 3.95, 0, 2.55, tones, .2, gap=.06, ragged=.06) + plankdoor(F, 4.7, 1.4, .05, 1.62, tones, out=.05) + planks(F, 4.0, 5.45, 1.66, 2.55, tones, .2, gap=.05) + planks(R, 0, 2.6, 0, (2.55, 4.4), tones, .2) + planks(R, 2.6, 5.0, 0, (4.4, 2.55), tones, .2) + planks(L, 0, 2.4, 0, (2.55, 4.4), tones, .2) + planks(L, 2.4, 5.0, 0, (4.4, 2.55), tones, .2)
    b += pent(5.5, 9.4, -.75, 0, 2.25, 2.5, dark, tin, rib, over=(.1, .15), thick=.07, step=.45) + planks(E, 0, 3.9, 0, 2.2, tones, .2) + slope(-4.2, 0, -.2, 3.6, 1.35, 2.4, "#5d534c", "#4f463f", axis="t", over=(0, 0), thick=.09, step=.6) + [slab(t - .07, t + .07, d - .07, d + .07, LOW, y, "#7a6a5c") for t, y in ((-3.9, 1.4), (-1.9, 1.9)) for d in (.1, 3.3)]
    b += logs(-1.8, -.2, 1.4, 1.2, 7, deep=1.4) + [slab(-3.6, -1.4, 1.0, 1.3, .15, .35, "#8a6a4e"), slab(-3.4, -1.0, .6, .9, .1, .28, "#6d5644")] + [q for t, w, h in ((1.4, 1.6, .7), (6.2, 1.5, 1.2), (3.4, 1.4, .6)) for q in clump(t, -1.3, w, h, "#7f9a4c", "#8faa58")]
    put("1107489861", "Szopa z ażurowych desek, ul. Prądzyńskiego", "an old timber shed on the roadside, its front of grey upright boards nailed with gaps between them, a low door with more boards over it, under a steep roof of dull sheet; a lower bay stands forward at the right and a sagging open lean-to with firewood hangs on the left. Seen here as it was in July 2012.",
        [22.9865656, 53.8298528], 9.2, 5.2, colors(board, tin, dark, "#7a7068"), b, cap=[2, 7, 2, 3], seen="the whole front")

    put = writer(street, "ulica Wojska Polskiego", "2026-05")
    red, pale, grey, orange, glass, rib, col, floor, white = "#b8393f", "#cfd2d3", "#a3a7aa", "#c4684e", "#c5ccc4", "#7f8785", "#a9abad", "#a5a39d", "#dcdedd"
    A = lambda u, v: (round(4.9 + .935 * u - .355 * v, 3), round(.355 * u + .935 * v, 3))  # noqa: E731
    B = lambda u, v: (round(25.7 + .728 * u + .686 * v, 3), round(7.9 - .686 * u + .728 * v, 3))  # noqa: E731
    arc = lambda a, z, y, h, lift=0.0: [(a - lift, y), (z + lift, y)] + [(round((a + z) / 2 + ((z - a) / 2 + lift) * c, 3), round(y + (h + lift) * s, 3)) for c, s in ((.92, .38), (.71, .71), (.38, .92), (0, 1), (-.38, .92), (-.71, .71), (-.92, .38))]  # noqa: E731
    b = []
    for Q, a, z, v0, v1 in ((A, 0, 22.2, 0, 13.4), (B, -4.6, 11.5, 2.4, 9.0), (B, 0, 11.5, 0, 9.0)):       # the flat slabs with their red fascia over a pale one
        b += [extrude(Q(a, 0), Q(z, 0), [(v0, 4.75), (v1, 4.75), (v1, 5.6), (v0, 5.6)], pale), extrude(Q(a + .3, 0), Q(z - .3, 0), [(v0 + .3, 5.58), (v1 - .3, 5.58), (v1 - .3, 5.64), (v0 + .3, 5.64)], orange)]
    for Q, a, z, d in ((A, 0, 22.2, 13.4), (B, 0, 11.5, 9.0)):
        for line, n in (((Q(a, 0), Q(z, 0)), z - a), ((Q(z, 0), Q(z, d)), d), ((Q(a, d), Q(a, 0)), d)):
            b += [on(line, 0, n, 5.0, 5.62, red, out=.09), on(line, 0, n, 4.98, 5.06, white, out=.11)]
    vaults = [(A, 6.9, 10.3, -.2, 9.6), (A, 14.6, 18.2, -.2, 9.6), (B, .3, 4.9, -.2, 9.2)]
    for Q, a, z, v0, v1 in vaults:                                                                # barrel vaults of ribbed glazing that break through the edge
        b += [extrude(Q(0, v1), Q(0, v0), arc(a, z, 5.6, 1.5), glass)] + [extrude(Q(0, v + .06), Q(0, v - .06), arc(a, z, 5.6, 1.5, .05), rib) for k in range(6) for v in [v0 + .1 + (v1 - v0 - .2) * k / 5]]
        m, r, line = (a + z) / 2, (z - a) / 2, (Q(a, v0 - .1), Q(z, v0 - .1))
        b += [face(line, [(r + c * r - .03, 5.62), (r + c * r + .03, 5.62), (r + c * r + .03, 5.62 + 1.5 * (1 - c * c) ** .5), (r + c * r - .03, 5.62 + 1.5 * (1 - c * c) ** .5)], rib, out=.04) for c in (-.66, -.33, 0, .33, .66)]
    b += [extrude(A(0, 0), A(19.6, 0), arc(9.7, 13.2, 5.6, 1.5), glass)] + [extrude(A(u, 0), A(u + .12, 0), arc(9.7, 13.2, 5.6, 1.5, .05), rib) for u in (0, 3.2, 6.4, 9.6, 12.8, 16.0, 19.4)]
    spots = [A(u, v) for u in (3.6, 12.4, 20.0) for v in (3.0, 9.0)] + [B(8.0, v) for v in (2.2, 6.8)]
    b += [q for k, (t, d) in enumerate(spots) for q in (slab(t - .55, t - .1, d - .28, d + .28, LOW, 4.8, col), slab(t + .1, t + .55, d - .28, d + .28, LOW, 4.8, col))]
    for t, d in [A(u, 6.0) for u in (3.6, 12.4, 20.0)] + [B(8.0, 4.5)]:                             # pumps on their islands
        b += [slab(t - 1.0, t + 1.0, d - 1.7, d + 1.7, 0, .14, "#b5b3ad"), slab(t - .5, t + .5, d - .3, d + .3, .14, 1.55, white), slab(t - .52, t + .52, d - .32, d + .32, 1.55, 2.1, red), slab(t - .4, t + .4, d - .34, d + .34, 1.0, 1.4, "#4a4f52")]
    put("1085382217", "Wiata stacji paliw z łukowymi daszkami, ul. Wojska Polskiego róg Chreptowicza", "the canopies of a petrol station: two flat slabs that meet at a blunt angle, with a red band over a pale edge, on pairs of grey columns, and breaking through them short barrel vaults of ribbed glazing, one long one along the back. The brand, the price tower and all lettering are left out; the places of the columns and pumps under the slabs are estimates.",
        [22.9721637, 53.8376281], 40.4, 20.8, colors(pale, orange, red, floor), b, cap=[10, 11, 7, 8], seen="the side towards the roundabout; the other sides also in June 2019")


PARTS = [homes, homes_two, works, shops, yards, sheds, sheds_two, older]
