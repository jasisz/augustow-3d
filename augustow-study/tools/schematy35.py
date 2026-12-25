"""The larger buildings that a street sees only in part, read off Street View (round thirty-five): the cube pairs of Rajgrodzka, houses of
Obrońców Westerplatte, Słowackiego, Wojska Polskiego and Głowackiego. Eaves, ridges and slopes from the GUGiK surface model, places along
the walls read off the panoramas with the camera fitted to the outline. What no picture shows is guessed and says so."""
from market import dates as _dates
from schematy8 import slab
from schematy11 import on
from schematy12 import colors, unlined
from schematy13 import face
from schematy15 import MONTHS, body, pitch, streets
from schematy16 import dish, lane, side, spruce
from schematy17 import clump, tree
from schematy18 import grid, hedge, left
from schematy19 import steps
from schematy20 import cypress, settle
from schematy21 import net
from schematy23 import clear, joints
from schematy24 import blockwork, leaf, lit, wall
from schematy25 import foot
from schematy26 import prism, stack, tent
from schematy27 import finish, gate
from schematy29 import across, pipes, thujas
from schematy33 import LOW, levels, slope, writer
from schematy34 import extrude, garage, hall

for _k, _v in (("2017-09", "September 2017"), ("2019-06", "June 2019")):
    MONTHS.setdefault(_k, _v)
DATES = {}
WHITE, BLACKISH = "#f0f0ec", "#2b2c2e"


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
        if not way.isdigit():                                             # from the register or the survey, not from OpenStreetMap
            e["target"] = f"building-{way}"
    return out


def back(w, d, t0=0.0):
    """The rear wall at depth d as a line: seen from behind, its first metre is at the right end of the house."""
    return ((w, d), (t0, d))


def hip(t0, t1, d0, d1, eave, ridge, color, rib=None, *, party="", cut=3.6, over=.45, under=None):
    """A hipped roof whose ridge runs along the street; at a party wall (`party` holds "l", "r" or both) it ends upright and joins the
    neighbour's, elsewhere a hip `cut` metres deep closes it. `rib` draws the seams of the sheet down the street slope."""
    a, z = t0 - (0 if "l" in party else over), t1 + (0 if "r" in party else over)
    m, lo = (d0 + d1) / 2, eave - over * (ridge - eave) / ((d1 - d0) / 2) * .5
    r0, r1 = t0 + (0 if "l" in party else cut), t1 - (0 if "r" in party else cut)
    b = [tent([(a, d0 - over), (z, d0 - over), (z, d1 + over), (a, d1 + over)], [(r0, m), (r1, m)], lo, ridge, color, under=under)]
    if rib:
        k, n = (ridge - lo) / (m - d0 + over), round((z - a) / .55)
        for i in range(1, n):
            t = a + (z - a) * i / n
            far = min(1, (t - a) / (r0 - a) if r0 > a else 1, (z - t) / (z - r1) if z > r1 else 1) * (m - d0 + over)
            if far > .5:
                b += slope(t - .02, t + .02, d0 - over, d0 - over + far, lo, lo + k * far, rib, over=(0, 0), thick=.05)
    return b


def deck(t0, t1, y, out, kind, rail, edge, d=0.0, *, high=.95, thick=.16, ends=True):
    """A balcony on the street front: its slab, the balustrade and the returns to the wall."""
    b = [slab(t0, t1, d - out, d, y - thick, y, edge)] + grid(((t0, d - out + .05), (t1, d - out + .05)), 0, t1 - t0, y, high, kind, rail)
    if ends:
        b += grid(((t0 + .05, d), (t0 + .05, d - out)), 0, out, y, high, kind, rail) + grid(((t1 - .05, d - out), (t1 - .05, d)), 0, out, y, high, kind, rail)
    return b


def turned(line, s0, s1, y, high, color, step=.2):
    """A balustrade of turned stone balusters between a foot and a hand rail."""
    n = max(2, round((s1 - s0) / step))
    b = [on(line, s0, s1, y, y + .09, color, out=.08, near=-.08), on(line, s0, s1, y + high - .1, y + high, color, out=.09, near=-.09)]
    for k in range(n):
        s = s0 + (s1 - s0) * (k + .5) / n
        b += [on(line, s - .035, s + .035, y + .09, y + high - .1, color, out=.03, near=-.03), on(line, s - .07, s + .07, y + .2, y + high * .55, color, out=.055, near=-.055)]
    return b


def tiles(line, s0, s1, y0, y1, shade, high=.3, long=.6):
    """The joints of a wall faced with square slabs."""
    return blockwork(line, s0, s1, y0, y1, shade, high=high, long=long, out=.012)


# ------------------------------------------------------------------------------------------------------------ the cube pairs of Rajgrodzka
DATES.update({w: (1975, 1990, "half of a pair of three-storey cubes") for w in (
    "439609690", "439610521", "439610480", "439610545", "439610001", "439609683", "439610110", "439609842", "439610237", "439610331",
    "439610230", "439610153", "439609912", "439609871", "439610075", "439609866", "439609937", "439610148")})
DATES.update({
    "gugik-759980-672480": (2008, 2022, "party tent of a bar"),
    "gugik-762690-670761": (1980, 2010, "garden glasshouse"),
    "439610271": (1985, 2000, "left half of a large house with a shop behind a columned porch, mapped in two pieces"),
    "439610195": (1985, 2000, "right half of a large house with a shop behind a columned porch, mapped in two pieces"),
    "439610498": (1975, 1990, "two-storey house with broken stone on its corners"),
    "439609574": (1978, 1992, "half of a pair with a steep gable over its balconies"),
    "439609845": (1978, 1992, "half of a pair with a steep gable over its balconies"),
})


def cubes_west(street):
    """The pairs from number 91 outwards that were looked at in August 2024."""
    put = writer(street, "ulica Rajgrodzka and ulica Wiśniowa", "2024-08")
    # the cream pair with taupe bands
    cream, pale, band, dark, brown, rail, slabs = "#e9e2d0", "#efeeea", "#a88b7f", "#34393b", "#6b4632", "#6d5f56", "#cfc6b6"
    wide = [(5.22, 1.46, 5.84, 7.18, 2), (1.95, 2.1, 4.95, 7.12, 3), (5.16, 1.35, 3.23, 4.37, 2), (1.89, 2.06, 2.41, 4.4, 3)]
    low = [(5.35, 1.3, .75, 1.8, 2), (1.87, 1.25, .78, 1.8, 2)]

    def striped(w, party, a, frame, skin):
        """One half of the front: `party` is where the seam lies, `a` = 1 when the house runs to the right of it."""
        F, at = wall(w), lambda x: party + a * x                                       # noqa: E731
        z0, z1 = sorted((at(0), at(7.5)))
        m0, m1 = sorted((at(0), at(.86)))
        b = [slab(z0, z1, 0, 11.5, LOW, 8.6, skin)] + hip(z0, z1, 0, 11.5, 8.6, 11.6, dark, party="l" if a > 0 else "r", under="#3b3f41")
        b += [on(F, z0, z1, 8.05, 8.6, band, out=.02), on(F, m0, m1, 2.2, 8.05, band, out=.03)] + joints(F, m0, m1, [2.75 + .55 * k for k in range(10)], "#8d7166", .045, .03)
        b += [on(F, at(5.22) - .75, at(5.22) + .75, 4.37, 5.84, band, out=.02)] + joints(F, at(5.22) - .75, at(5.22) + .75, [4.75, 5.1, 5.45], "#8d7166", .032, .03)
        b += lit(F, [(at(s), ww, y0, y1, n) for s, ww, y0, y1, n in wide + low], frame, sill="#8f7466")
        u0, u1 = sorted((at(.62), at(4.35)))
        b += deck(u0, u1, 4.9, 1.0, "boards", rail, slabs) + deck(z0, z1, 2.2, 1.0, "boards", rail, slabs, ends=False)
        return b
    b = striped(9.1, 9.1, -1, brown, cream)
    L, B = ((1.6, 11.5), (1.6, 0)), back(9.1, 11.5, 1.6)
    b += [on(L, 11.5 - 7.3, 11.5 - 5.6, 3.7, 8.1, band, out=.02), on(L, 0, 11.5, 8.05, 8.6, band, out=.02)] + joints(L, 4.2, 5.9, [4.6 + .55 * k for k in range(6)], "#8d7166", .032, .03) + lit(L, [(11.5 - 6.45, .8, 6.6, 7.9, 1), (11.5 - 6.3, .8, 4.1, 5.3, 1)], brown)
    b += [slab(0, 1.6, 4.1, 7.0, LOW, 2.75, "#b9a196"), slab(0, 1.6, 4.1, 7.0, 2.75, 3.0, "#4a4543")] + slope(-.25, 1.6, 3.7, 7.4, 2.95, 3.75, "#2f3336", axis="t", over=(0, 0), thick=.14) + lit(wall(1.6, 4.1), [(.8, .6, 1.0, 2.1, 1)], brown) + leaf(((0, 7.0), (0, 4.1)), 1.4, .95, .3, 2.3, "#5a3a2c")
    b += [on(B, 1.0 - .95, .95, 0, 8.05, band, out=.03), on(B, 0, 7.5, 8.05, 8.6, band, out=.02)] + joints(B, .05, .95, [.6 * k for k in range(1, 14)], "#6d564e", .045, .03) + lit(B, [(1.75, 1.5, 5.5, 6.85, 2), (4.85, 1.85, 5.45, 6.9, 2), (1.75, 1.5, 3.0, 4.4, 2), (4.85, 1.85, 3.0, 4.4, 2)], brown) + [on(B, 3.95, 5.75, 4.45, 5.4, band, out=.02)]
    b += [slab(2.9, 9.0, 11.5, 15.8, LOW, 2.35, cream), slab(2.8, 9.1, 11.5, 15.9, 2.35, 2.5, "#4a4543")] + grid(back(9.0, 15.8, 2.9), 0, 6.1, 2.5, .9, "boards", "#3a3a3c") + garage(back(9.0, 15.8, 2.9), 3.0, 2.6, 2.1, "#6a4a3c", "#54392e")
    b += [slab(8.45, 8.95, 5.1, 5.75, 11.0, 12.35, "#8a3f33"), slab(8.4, 9.0, 5.05, 5.8, 12.35, 12.45, "#5a5a58")] + pipes([(1.72, -.1)], 8.5, "#2f3336") + lane((1.8, -4.2), (9.1, -4.2), "iron", "#6a4034", None, ("#b5684a", .28), 1.05, 2.6) + tree(4.1, -3.0, 3.2, 1.3, 4.6, ("#5f7a3c", "#6d8846", "#557034")) + [q for t in (5.6, 6.9, 8.2) for q in clump(t, -3.3, 1.2, .7, "#c98a3a", "#6d8a40")]
    put("439609690", "Kremowa połowa bliźniaka z brązowymi pasami, ul. Rajgrodzka", "the left half of a renovated pair of three-storey cubes: cream render with taupe panels between the windows, up the seam and under the eave, brown windows, balconies behind level rails of brown iron along the whole first floor, a flat dark roof with a snow guard, a low taupe porch under a slope of black sheet at the left; to Wiśniowa brown windows over a terrace on top of a low rear part. Its garage door is a guess.",
        [22.9547816, 53.8515898], 9.1, 15.8, colors(cream, dark, brown, cream, chimney="#8a3f33"), b, cap=[3, 8, 2, 9], seen="the front, the left side and the upper part of the back")
    b = striped(9.0, 0, 1, brown, cream)
    R, B = side(7.5, 11.5), back(7.5, 11.5)
    b += [on(R, 0, 11.5, 0, 8.05, pale, out=.012), on(R, 0, 11.5, 8.05, 8.6, band, out=.02), on(R, 5.6, 7.3, 3.7, 8.05, band, out=.03)] + joints(R, 5.6, 7.3, [4.3 + .55 * k for k in range(7)], "#8d7166", .045, .03) + lit(R, [(6.4, .8, 6.6, 7.9, 1), (6.4, .8, 4.2, 5.4, 1)], brown)
    b += [slab(7.5, 9.0, 4.1, 6.9, LOW, 2.75, "#b9a196")] + slope(7.5, 9.3, 3.7, 7.3, 3.8, 2.95, dark, axis="t", over=(0, 0), thick=.14) + lit(wall(9.0, 4.1, 7.5), [(.75, .6, .95, 2.35, 1)], WHITE) + leaf(side(9.0, 6.9), 5.5, .95, .3, 2.3, "#5a3a2c")
    b += [on(B, 6.55, 7.45, 0, 8.05, band, out=.03), on(B, 0, 7.5, 8.05, 8.6, band, out=.02)] + lit(B, [(2.4, 1.6, 5.55, 6.9, 2), (5.5, 1.6, 5.55, 6.9, 2), (2.4, 1.6, 3.0, 4.4, 2), (5.5, 1.6, 3.0, 4.4, 2)], WHITE)
    b += [slab(.05, .6, 5.1, 5.75, 11.0, 12.35, "#8a3f33"), slab(0, .65, 5.05, 5.8, 12.35, 12.45, "#5a5a58")] + dish(4.2, -1.0, 6.35, .42) + pipes([(7.4, -.1)], 8.5, dark) + lane((0, -4.2), (7.2, -4.2), "iron", "#6a4034", None, ("#b5684a", .28), 1.05, 2.6) + gate((9.6, -4.2), (12.2, -4.2), 1.5, "#6d3a30") + cypress(7.1, -3.4, 1.5, 6.0) + clump(5.6, -3.2, 2.6, 2.3, "#5d7a3c", "#6d8a48") + [q for t in (.8, 2.1, 3.4) for q in clump(t, -3.3, 1.2, .7, "#c98a3a", "#6d8a40")]
    put("439610521", "Kremowa połowa bliźniaka z białym bokiem, ul. Rajgrodzka", "the right half of the pair, dressed alike: its right wall white with a taupe strip round the two stair windows, a taupe porch under a black slope, a satellite dish on the upper balcony, a tall thuja before the front.",
        [22.9549055, 53.8515541], 9.0, 11.5, colors(cream, dark, brown, cream, chimney="#8a3f33"), b, cap=[2, 6, 2, 9], seen="the front, the right side and the upper part of the back")

    # the white half behind blue spruces and the one with the round balcony
    white, red, pink, choc, base = "#f1efeb", "#96423c", "#a8685c", "#6d4a3e", "#b58d7a"
    F, R = wall(7.5), side(7.5, 11.5)
    b = [slab(0, 7.5, 0, 11.4, LOW, 7.9, white)] + hip(0, 7.5, 0, 11.4, 7.9, 10.9, red, "#83362f", party="l", under="#7a4238") + [on(F, 0, .16, 0, 7.8, choc, out=.05), on(F, 7.3, 7.48, 0, 7.8, base, out=.05), on(R, .02, .25, 0, 7.8, base, out=.03)]
    b += lit(F, [(2.2, .9, 6.88, 7.4, 1), (5.2, .9, 6.88, 7.4, 1), (2.15, 1.5, 4.1, 6.1, 2), (5.1, 2.2, 4.1, 6.1, 3), (2.15, 1.5, 1.5, 2.9, 2), (5.1, 2.2, 1.5, 2.9, 3)], WHITE, case="#c99a8a", wide=.1) + deck(.3, 6.7, 4.05, 1.0, "iron", pink, "#c9bfb4") + deck(.3, 6.7, 1.35, 1.0, "iron", pink, "#c9bfb4")
    b += lit(R, [(5.4, .75, 5.6, 6.1, 1), (5.4, .75, 2.9, 4.3, 1)], WHITE, case="#c99a8a", wide=.08) + foot((F, R), 1.2, base) + [slab(7.5, 8.7, 4.0, 6.5, LOW, 2.2, "#c9ab98"), tent([(7.5, 3.6), (9.1, 3.6), (9.1, 6.9), (7.5, 6.9)], [(7.5, 5.2), (7.6, 5.2)], 2.15, 3.0, "#5d4a40")] + lit(wall(8.7, 4.0, 7.5), [(.6, .55, .6, 1.9, 1)], WHITE)
    b += stack(1.3, 5.2, 9.6, 11.4, "#e2dfd8", .7, .6) + pipes([(7.62, -.08)], 7.8, "#a08070") + [q for t, w, h in ((1.0, 4.4, 3.8), (4.2, 5.0, 4.3)) for q in spruce(t, -4.6, w, h, "#7d98a0")] + lane((-.2, -7.0), (6.4, -7.0), "pales", "#a85a3c", None, None, 1.2, 2.4) + gate((6.9, -6.6), (10.2, -6.6), 1.6, "#a8403a") + steps(5.4, 6.6, -3.0, -1.0, 1.3, 7, "#b5a9a0", "#a8403a")
    B = back(7.5, 11.4)                                                          # read off Wiśniowa over the roofs of the yards; the two lower floors are guessed
    b += [on(B, 0, 7.5, 0, 7.85, "#a3a29d", out=.015), on(B, 0, .22, 0, 7.8, choc, out=.05)] + lit(B, [(2.2, 1.05, 7.15, 7.6, 1), (5.4, 1.05, 7.15, 7.6, 1), (2.2, 1.4, 5.0, 6.35, 2), (5.1, 1.3, 5.0, 6.35, 2), (2.2, 1.4, 2.3, 3.65, 2), (5.1, 1.3, 2.3, 3.65, 2)], WHITE, case="#a8705f", wide=.1)
    put("439610480", "Biała połowa bliźniaka za srebrnymi świerkami, ul. Rajgrodzka", "the right half of a pair of three-storey cubes: white walls with brick-pink frames round the windows and up the corner, a red sheet roof, two long balconies with bent iron rails, a low porch at the right side. Two wide blue spruces hide the ground floor, whose windows repeat the upper ones by guess. The back, bare grey render with four windows and two attic vents, was read off Wiśniowa; its lower floor is guessed.",
        [22.9545755, 53.8516494], 8.7, 11.4, colors(white, red, WHITE, base), b, cap=[2, 6, 2, 9], seen="the upper floors of the front, the right side and the upper back")
    b = [slab(1.5, 9.3, 0, 11.4, LOW, 7.9, white), slab(0, 1.5, 4.6, 10.1, LOW, 6.7, white)] + hip(1.5, 9.3, 0, 11.4, 7.9, 11.0, "#8f4a42", party="r", under="#2f7a55") + slope(-.3, 1.6, 4.4, 10.3, 6.65, 7.9, "#8f4a42", axis="t", over=(0, 0), thick=.12) + [slab(1.1, 9.3, -.5, -.42, 7.62, 7.85, "#2f7a55")]
    F, L, green = wall(9.3), ((1.5, 4.6), (1.5, 0)), "#2f7a55"
    b += lit(F, [(7.52, .85, 6.88, 7.35, 1), (4.0, .85, 6.88, 7.35, 1), (7.66, 1.3, 4.85, 6.1, 2), (4.5, 2.2, 4.1, 6.05, 3), (7.66, 1.3, 2.2, 3.5, 2), (4.5, 2.2, 1.4, 3.4, 3)], "#e4e2da", case="#d8d4c6", wide=.1) + [on(F, 1.5, 9.3, 6.45, 6.6, "#ddd9cc", out=.06)]
    c, arc = 3.85, [(.995 * x, y) for x, y in ((-1, 0), (-.95, .32), (-.81, .59), (-.59, .81), (-.31, .95), (0, 1), (.31, .95), (.59, .81), (.81, .59), (.95, .32), (1, 0))]
    half = lambda r, reach=1.0: [(round(c + r * x, 3), round(-r * y * reach, 3)) for x, y in arc]              # noqa: E731
    for y in (4.05, 1.35):                                                              # the round balconies with their woven balustrade
        b += [prism(half(2.85, .62), y - .22, y, green)]
        ring = half(2.75, .62)
        for p, q in zip(ring, ring[1:]):
            line, n = (p, q), ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** .5
            b += [on(line, n * k / 4, n * (k + .82) / 4, y, y + .85, ("#d8c9b0", "#c4ab8e")[k % 2], out=.04 + .06 * (k % 2), near=0.0) for k in range(4)] + [on(line, 0, n, y + .85, y + .95, "#b59a7c", out=.1, near=-.02)]
    for k, (r, y) in enumerate(((2.9, 6.55), (2.7, 6.85), (2.3, 7.12), (1.7, 7.36), (.9, 7.54))):                 # the glazed half dome over the upper one
        b += [prism(half(r, .66), y, y + .3 - .03 * k, "#76817c" if k % 2 else "#6b7671")]
    b += [prism(half(2.95, .66), 6.5, 6.56, "#e2e4de"), slab(1.35, 1.6, -1.2, -.95, 0, 6.5, green), slab(3.75, 3.95, -1.8, -1.6, 0, 4.0, "#d9d5ca")]
    b += dish(6.3, -1.7, 5.2, .45) + stack(8.4, 5.2, 9.6, 11.6, "#a8a49c", .8, .6) + stack(5.6, 5.2, 9.6, 11.5, "#8a4a3c", .7, .6) + lit(((1.5, 4.6), (1.5, 0)), [(2.6, .9, 4.8, 6.0, 1)], "#e4e2da") + lit(((0, 10.1), (0, 4.6)), [(2.7, 1.2, 4.0, 5.3, 2)], "#e4e2da") + tree(2.0, -8.2, 4.4, 1.8, 8.6, ("#4f6a3c", "#5a7644", "#455e34")) + lane((-1.0, -7.0), (8.9, -7.0), "pales", "#a85a3c", None, None, 1.2, 2.4)
    B = back(9.3, 11.4, 1.5)                                                     # the upper floor read off Wiśniowa, the lower one guessed
    b += [on(B, 0, 7.8, 4.3, 7.85, "#b3b8a8", out=.015)] + lit(B, [(1.85, 1.05, 7.0, 7.45, 1), (5.4, 1.1, 7.0, 7.45, 1), (1.9, 1.6, 4.8, 6.2, 2), (5.4, 1.4, 4.8, 6.2, 2), (1.9, 1.6, 2.0, 3.4, 2), (5.4, 1.4, 2.0, 3.4, 2)], WHITE)
    put("439610545", "Dom z półokrągłym balkonem pod szklaną kopułą, ul. Rajgrodzka 117", "the left half of the pair and a most unusual front: two half-round balconies with balustrades like woven baskets, the upper one under a half dome of smoked glass on green ribs, green edges to the roof and the slabs, a satellite dish beside. Behind a larch and blue spruces; the lower balcony and everything under it are partly guessed, the reach of the balconies is an estimate. The back, pale green above and white below, was read off Wiśniowa; its lower windows are guessed.",
        [22.9544523, 53.8516851], 9.3, 11.4, colors(white, "#8f4a42", "#e4e2da", "#b58d7a"), b, cap=[3, 8, 2, 9], seen="the front between the trees and the upper back")


def cubes_white(street):
    """The next pairs towards the town: faced with white slabs, plastered white, pink and yellow."""
    put = writer(street, "ulica Rajgrodzka and ulica Wiśniowa", "2024-08")
    slabs, joint, tin, rust, dark, iron, edge = "#ddd8ca", "#bdb7a8", "#7a655a", "#96584a", "#4f3f38", "#a0604e", "#8d7468"
    F, R, B = wall(6.3), side(6.3, 11.3), back(6.3, 11.3)
    b = [slab(0, 6.3, 0, 11.3, LOW, 7.8, slabs)] + hip(0, 6.3, 0, 11.3, 7.8, 10.5, rust, party="l", under=tin) + tiles(F, 0, 6.3, 1.2, 7.7, joint, .32, .64) + tiles(R, 0, 11.3, 1.2, 7.7, joint, .32, .64) + [on(R, 0, 11.3, 0, .9, "#9a7a68", out=.03), slab(6.28, 6.4, -.12, 0, 0, 7.7, dark)]
    b += lit(F, [(1.6, .9, 6.92, 7.32, 1), (4.4, .85, 6.92, 7.32, 1), (1.8, 1.6, 4.95, 6.28, 2), (4.5, 2.2, 4.0, 6.36, 3), (1.8, 1.65, 2.2, 3.55, 2), (4.5, 2.15, 2.15, 3.55, 3)], WHITE, sill="#6d5a50") + deck(2.7, 6.45, 3.95, 1.0, "iron", iron, edge)
    b += lit(R, [(5.35, .8, 6.95, 7.55, 1), (5.2, .7, 4.2, 5.15, 1), (9.4, .7, .15, .8, 1), (10.5, .7, .15, .8, 1)], WHITE, sill="#6d5a50") + leaf(R, 6.4, .95, 0, 2.05, "#7a5a48") + [slab(6.3, 7.3, 5.0, 8.4, 2.4, 2.52, "#7d6658"), slab(6.3, 7.6, 1.5, 4.2, LOW, .9, "#b0a294")]
    b += steps(6.4, 7.5, -.6, 1.5, .9, 5, "#a89a8c", iron) + grid(side(7.55, 4.2), 1.5, 4.2, .9, .95, "iron", iron) + tiles(B, 0, 6.3, 1.2, 7.7, joint, .32, .64) + lit(B, [(2.55, 1.45, 4.76, 6.1, 2), (5.35, 1.0, 4.78, 6.1, 2), (2.55, 1.45, 2.17, 3.5, 2), (5.35, 1.0, 2.17, 3.5, 2)], WHITE)
    b += stack(.55, 5.4, 9.8, 11.5, "#8f3f34", .8, .6) + dish(2.75, -.9, 6.0, .42) + [q for t, d, w, h in ((-.2, -3.4, 3.6, 3.0), (2.4, -3.6, 3.8, 3.1), (4.6, -3.2, 2.6, 2.7)) for q in clump(t, d, w, h, "#4d6a34", "#5a7a3c")] + gate((5.4, -3.6), (6.3, -3.2), 1.7, iron)
    put("439610001", "Połowa bliźniaka w białych płytkach, ul. Rajgrodzka 91", "the right half of a pair of three-storey cubes faced all over with square off-white slabs, under a hipped sheet roof; a balcony with red iron rails, small stair windows and the side door under a flat canopy, steps with iron rails; a dark round-clipped mass of yews before the front, which hides the ground-floor windows.",
        [22.9565787, 53.8510661], 6.3, 11.3, colors(slabs, rust, WHITE, "#9a7a68"), b, cap=[2, 5, 2, 9], seen="the front, the right side and the upper back")
    F, B = wall(7.9), back(7.9, 11.3, 1.6)
    b = [slab(1.6, 7.9, 0, 11.3, LOW, 7.8, slabs), slab(0, 1.6, 4.1, 6.8, LOW, 4.6, slabs), slab(-.15, 1.6, 3.9, 7.0, 4.6, 4.75, dark), slab(2.6, 7.9, 11.3, 14.7, LOW, 1.7, slabs), slab(2.5, 8.0, 11.3, 14.8, 1.7, 1.85, dark)] + hip(1.6, 7.9, 0, 11.3, 7.8, 10.5, tin, party="r", under=tin) + tiles(F, 1.6, 7.9, 1.2, 7.7, joint, .32, .64) + tiles(((1.6, 11.3), (1.6, 0)), 0, 11.3, 1.2, 7.7, joint, .32, .64) + tiles(B, 0, 6.3, 1.9, 7.7, joint, .32, .64)
    b += lit(F, [(3.5, .85, 7.02, 7.45, 1), (6.5, .8, 7.0, 7.42, 1), (3.75, 2.0, 4.0, 6.32, 3), (6.65, 1.6, 4.85, 6.32, 2), (3.75, 2.0, 1.9, 3.55, 3), (6.65, 1.6, 2.2, 3.55, 2)], WHITE, sill="#6d5a50") + deck(2.2, 5.5, 3.95, 1.0, "iron", "#d8d2c4", edge) + [q for t in (2.6, 3.2, 4.0, 4.7, 5.2) for q in clump(t, -1.05, .5, .4, "#c0463c", "#5d8a40", 4.75)]
    b += lit(B, [(1.8, 1.5, 4.7, 6.15, 2), (4.55, 1.45, 4.75, 6.1, 2), (1.8, 1.6, 2.2, 3.5, 2), (4.55, 1.5, 2.2, 3.5, 2)], WHITE) + lit(((1.6, 11.3), (1.6, 0)), [(11.3 - 5.3, .8, 6.0, 7.2, 1)], WHITE) + stack(7.35, 5.4, 9.8, 11.3, "#5a3f36", .8, .6) + cypress(.6, -2.6, 2.4, 8.6, ("#3f5d34", "#4a6a3a", "#36522d")) + lane((.0, -5.6), (6.4, -5.6), "iron", "#7a4638", None, ("#a09488", .2), 1.2, 2.6)
    put("439609683", "Połowa bliźniaka w białych płytkach z kwiatami na balkonie, ul. Rajgrodzka 91", "the left half of the pair in the same white slabs, its balcony with a pale iron rail hung with red geraniums; a tall narrow spruce stands at the left corner. The low side and rear parts are known from the height survey, their openings are guessed.",
        [22.9564824, 53.8510944], 7.9, 14.7, colors(slabs, tin, WHITE, "#9a7a68"), b, cap=[3, 7, 2, 9], seen="the front and the upper back")

    # white over a brown plinth, with solar panels
    white, plum, blue, wood = "#f0eeea", "#6d554d", "#33475a", "#7d6a58"
    F, R = wall(7.0), side(7.0, 11.7)
    b = [slab(0, 7.0, 0, 11.7, LOW, 8.6, white)] + hip(0, 7.0, 0, 11.7, 8.6, 11.8, "#7d675c", party="l", under=plum) + [slab(6.94, 7.08, -.12, 0, 0, 8.5, plum)]
    k = (11.8 - 8.48) / (5.85 + .45)
    b += [q for t in (.35, 1.45, 2.55) for d in (.7, 2.5) for q in slope(t, t + 1.0, d, d + 1.7, 8.62 + k * (d + .45), 8.62 + k * (d + 2.15), blue, over=(0, 0), thick=.07)]
    b += lit(F, [(2.26, .75, 7.62, 8.13, 1), (5.33, .8, 7.55, 8.07, 1)], "#8d6a5a", sill=plum) + lit(F, [(2.4, 1.6, 5.7, 6.88, 2), (5.25, 2.0, 4.8, 6.85, 3), (2.5, 1.8, 3.1, 4.25, 2), (5.25, 2.0, 2.25, 4.2, 3)], WHITE, sill=plum) + deck(3.15, 7.1, 4.73, 1.0, "pales", wood, "#8f8478") + deck(3.15, 7.1, 2.2, 1.0, "pales", wood, "#8f8478")
    b += lit(R, [(6.45, .42, 7.5, 7.88, 1), (6.42, .42, 6.35, 6.6, 1), (6.4, .42, 4.95, 5.38, 1)], plum) + foot((F, R), .8, "#a08a7c") + stack(1.25, 5.3, 10.6, 12.6, "#b0503a", .8, .6) + pipes([(7.1, 11.6)], 8.5, plum) + lane((-.2, -4.6), (8.8, -4.6), "iron", "#5a5450", "#8f8a80", ("#a39c92", .25), 1.2, 2.9, wide=.35) + [q for t, w, h in ((1.0, 2.4, 2.6), (6.3, 2.2, 2.2), (8.3, 2.6, 2.4)) for q in clump(t, -3.2, w, h, "#6d8a48", "#7f9a56")]
    b += lit(back(7.0, 11.7), [(2.0, 1.5, 5.6, 6.9, 2), (5.2, 1.5, 5.6, 6.9, 2), (2.0, 1.5, 3.0, 4.3, 2), (5.2, 1.5, 3.0, 4.3, 2)], WHITE)
    put("439610110", "Biała połowa bliźniaka z panelami na dachu, ul. Rajgrodzka 81", "the right half of a pair of three-storey cubes: plain white render, brown sills and gutters, two balconies railed with weathered upright boards, three narrow slits in the right wall, solar panels over the street slope, an orange brick chimney. The back is guessed.",
        [22.9615997, 53.8490727], 7.0, 11.7, colors(white, "#7d675c", WHITE, "#a08a7c"), b, cap=[2, 5, 2, 9], seen="the front and the right side")
    F = wall(6.5)
    b = [slab(0, 6.5, 0, 11.7, LOW, 8.6, white)] + hip(0, 6.5, 0, 11.7, 8.6, 11.9, "#a05a4a", "#8f4e40", party="r", under=plum)
    b += lit(F, [(2.2, .9, 7.6, 8.13, 1), (5.2, 1.0, 7.56, 8.12, 1), (5.2, 1.1, 5.72, 6.9, 2), (5.25, 1.15, 3.1, 4.25, 2)], "#6d4a3e", sill=plum) + lit(F, [(2.7, 2.0, 4.8, 6.85, 3), (2.7, 2.0, 2.25, 4.2, 3)], "#6d4a3e", sill=plum) + deck(-.05, 4.1, 4.73, 1.0, "iron", "#6d5a50", "#8f8478") + deck(-.05, 4.1, 2.2, 1.0, "iron", "#6d5a50", "#8f8478")
    b += foot((F, left(11.7)), .8, "#a08a7c") + stack(6.1, 5.3, 10.6, 12.5, "#d2ccc0", .75, .6) + lit(left(11.7), [(5.3, .7, 6.5, 7.4, 1), (5.3, .7, 4.0, 4.9, 1)], "#6d4a3e") + lit(back(6.5, 11.7), [(1.6, 1.5, 5.6, 6.9, 2), (4.8, 1.5, 5.6, 6.9, 2), (1.6, 1.5, 3.0, 4.3, 2), (4.8, 1.5, 3.0, 4.3, 2)], "#6d4a3e")
    b += lane((-1.6, -4.6), (6.2, -4.6), "iron", "#5a5450", "#8f8a80", ("#a39c92", .25), 1.2, 2.9, wide=.35)
    put("439609842", "Biała połowa bliźniaka pod czerwoną blachą, ul. Rajgrodzka 81", "the left half of the pair, white with dark brown windows under a red sheet roof, half hidden by a tree at its left end; the balconies, the left side and the back are guessed from the other half.",
        [22.9615173, 53.8491078], 6.5, 11.7, colors(white, "#a05a4a", "#6d4a3e", "#a08a7c"), b, cap=[2, 5, 2, 9], seen="the right part of the front")

    # the pale pink and the yellow half
    pink, ochre, chalk, plank, terra, seam = "#dcd2c8", "#e3bd6a", "#f2efe8", "#7a5a4a", "#b07a5c", "#6b5a50"
    F, L, B = wall(8.6), left(8.7), back(8.6, 8.7)
    b = [slab(0, 8.6, 0, 8.7, LOW, 7.9, pink)] + hip(0, 8.6, 0, 8.7, 7.9, 10.3, "#6f6660", party="r", under=seam) + [slab(-.1, .06, -.12, 0, 0, 7.8, "#3f3a3c"), on(F, 8.1, 8.6, 0, 7.8, "#cbb4a8", out=.02), on(F, 0, 8.6, 0, 1.0, terra, out=.03)]
    b += lit(F, [(2.72, 1.05, 6.94, 7.44, 1), (6.3, 1.1, 6.93, 7.43, 1), (2.6, 2.1, 4.05, 6.26, 3), (6.25, 1.85, 4.85, 6.26, 2), (2.6, 2.1, 1.5, 3.55, 3), (6.2, 1.85, 2.3, 3.52, 2)], plank, case="#e6dcd0", wide=.1) + deck(.35, 4.9, 3.95, 1.0, "iron", "#a08070", "#a89a8c") + deck(.35, 4.9, 1.4, 1.0, "iron", "#a08070", "#a89a8c") + steps(1.4, 2.6, -3.0, -1.0, 1.4, 8, "#9a7a68", "#a0604e")
    b += [slab(.55, 1.15, -.32, 0, 6.6, 7.15, "#e2e2de"), slab(.7, 1.3, -.32, 0, 3.55, 4.1 - .02, "#e2e2de")] + lit(L, [(8.7 - 5.5, .85, 4.95, 6.3, 1)], plank, case="#c9b8aa", wide=.1) + lit(B, [(2.6, 1.2, 7.0, 7.5, 1), (7.3, 1.2, 7.0, 7.5, 1), (2.7, 1.7, 5.0, 6.4, 2), (5.0, .95, 5.0, 6.4, 1), (2.7, 1.7, 2.4, 3.7, 2), (5.0, .95, 2.4, 3.7, 1)], plank, case="#cbb4a8", wide=.1)
    k = (10.3 - 7.8) / 4.8
    b += [q for t in (3.4, 4.5, 5.6, 6.7) for q in slope(t, t + 1.0, 1.4, 3.2, 7.82 + k * 1.85, 7.82 + k * 3.65, "#2f3f52", over=(0, 0), thick=.07)] + stack(4.9, 4.7, 9.6, 11.2, "#cfc8ba", .6, .5) + pipes([(8.55, -.06)], 7.8, "#8a6a5a") + lane((-1.4, -4.2), (.9, -4.2), "rays", "#a0463a", None, None, 1.35, 2.3) + lane((3.0, -4.4), (8.6, -4.4), "pales", "#a0503e", None, None, 1.3, 2.4)
    put("439610331", "Jasnoróżowa połowa bliźniaka z balkonami, ul. Rajgrodzka 89", "the left half of a pair of three-storey cubes: pale pink roughcast, brown windows in light frames, two balconies with iron rails and steps up to the lower one, air conditioners beside them, solar panels on the street slope, and a red gate with rays.",
        [22.9568023, 53.8510006], 8.6, 8.7, colors(pink, "#6f6660", plank, terra), b, cap=[2, 6, 2, 7], seen="the front, the left side and the upper back")
    F, R, B = wall(8.7), side(8.6, 8.7), back(8.6, 8.7)
    b = [slab(0, 8.6, 0, 8.7, LOW, 7.9, ochre), slab(6.8, 8.6, 8.7, 10.5, LOW, 2.3, ochre), slab(6.7, 8.75, 8.7, 10.7, 2.3, 2.45, "#8a7a6a")] + hip(0, 8.6, 0, 8.7, 7.9, 10.5, "#7d6a5e", "#6b5a50", party="l", under=seam) + [on(F, 3.5, 8.6, 4.05, 7.8, chalk, out=.02), on(R, 0, 8.7, 1.4, 7.8, chalk, out=.012), on(F, 0, 8.6, 0, 1.4, terra, out=.03), on(R, 0, 8.7, 0, 1.4, terra, out=.03), slab(8.58, 8.7, -.12, 0, 0, 7.8, seam)]
    b += lit(F, [(2.15, .95, 6.98, 7.45, 1), (5.85, 1.0, 7.0, 7.4, 1), (2.2, 1.65, 5.06, 6.24, 2), (5.84, 2.1, 4.1, 6.23, 3), (2.22, 1.66, 2.34, 3.56, 2), (5.8, 2.1, 1.6, 3.52, 3)], WHITE, sill="#a0704e") + deck(3.95, 7.95, 4.03, 1.0, "iron", "#c9b9a4", "#d8b468") + deck(3.95, 7.95, 1.52, 1.0, "iron", "#c9b9a4", "#d8b468") + lit(F, [(6.0, 1.6, .5, 1.15, 2)], WHITE)
    b += lit(R, [(3.4, .45, 4.55, 4.9, 1), (3.0, .45, 2.0, 2.35, 1)], seam) + lit(B, [(2.1, 1.1, 7.0, 7.5, 1), (6.2, 1.1, 7.0, 7.5, 1), (4.3, .7, 5.0, 6.4, 1), (6.2, 1.4, 5.0, 6.4, 2), (4.3, .7, 2.4, 3.7, 1), (1.1, 1.1, 1.6, 2.6, 1)], WHITE, sill="#a0704e") + leaf(B, .95, .85, 3.2, 5.0, "#6d4a3e", "#a0704e") + [slab(6.7, 8.6, 8.7, 9.8, 3.0, 3.18, "#c9a458")] + grid(back(8.6, 9.75, 6.7), 0, 1.9, 3.18, .95, "iron", "#8a7a6a")
    b += stack(3.9, 4.7, 9.6, 11.3, "#c98a62", .6, .5) + lane((.1, -4.4), (3.6, -4.4), "pales", "#7a4a3a", None, None, 1.25, 2.4) + [q for t in (4.4, 6.6, 9.9) for q in (slab(t - .2, t + .2, -4.6, -4.2, 0, 1.6, "#e2e0da", pattern="brick"), slab(t - .26, t + .26, -4.66, -4.14, 1.6, 1.72, "#a0503e"))] + gate((4.65, -4.4), (6.35, -4.4), 1.45, "#5a463c", fill="iron") + gate((6.85, -4.4), (9.65, -4.4), 1.45, "#5a463c", fill="iron") + [q for t, w, h, c in ((2.9, 2.8, 2.0, "#b09a3c"), (5.6, 1.9, 2.2, "#5d7a3c"), (8.0, 1.9, 2.1, "#5d7a3c")) for q in clump(t, -3.0, w, h, c, "#8a9a48")]
    put("439610237", "Żółto-biała połowa bliźniaka, ul. Rajgrodzka 89", "the right half of the pair: warm yellow render with a white field round the upper balcony and a white side wall over a brick-red foot, white windows, two balconies with pale iron rails; to Wiśniowa all yellow, with a little balcony before the upper back door; white brick piers and dark gates.",
        [22.9569209, 53.8509666], 8.7, 10.5, colors(ochre, "#7d6a5e", WHITE, terra), b, cap=[2, 6, 2, 7], seen="the front, the right side and the upper back")


def cubes_mixed(street):
    """The pair with balusters and a pergola, the peach pair, the cream pair with one long balcony and the one of bare blocks."""
    put = writer(street, "ulica Rajgrodzka and ulica Wiśniowa", "2024-08")
    chalk, plaster, taupe, ochre, brick, dark, choc, tin, red = "#ecebe7", "#cdc9c2", "#d9c9b4", "#b87a4a", "#b98a72", "#4a3a33", "#54382d", "#a9adad", "#94503f"
    F, L, B, W = wall(7.7), left(9.4), back(7.7, 14.4, 2.5), back(7.7, 9.4)
    b = [slab(0, 7.7, 0, 9.4, LOW, 8.7, chalk)] + hip(0, 7.7, 0, 9.4, 8.7, 11.2, red, party="r", under=dark) + [slab(2.5, 7.7, 9.3, 14.4, LOW, 8.0, "#b9bfc4")] + slope(-.2, 7.7, 9.3, 14.7, 9.0, 8.15, "#8a6a5a", over=(0, 0), thick=.12) + [slab(0, 7.7, 9.35, 14.3, 8.0, 8.12, "#b9bfc4")]
    b += [on(L, 0, 9.4, 0, 8.6, plaster, out=.015)] + [on(L, 9.4 - a - w, 9.4 - a, y, y + hh, "#a5a29d", out=.022) for a, w, y, hh in ((4.6, 1.2, 4.5, 1.1), (3.6, 2.6, 3.9, .7), (6.4, 1.0, 3.7, .5), (2.4, 1.1, 5.3, .8))]
    b += lit(F, [(2.03, 1.1, 7.63, 8.16, 1), (5.79, 1.08, 7.6, 8.13, 1)], WHITE, sill="#7a6a60") + lit(F, [(2.4, 1.7, 4.5, 6.83, 2), (5.45, 1.75, 4.5, 6.82, 2), (2.4, 1.7, 1.7, 4.16, 2), (5.45, 1.75, 1.7, 4.16, 2)], WHITE) + deck(1.0, 7.2, 4.42, 1.05, "boards", "#5d5048", "#a39c92") + deck(1.0, 7.2, 1.6, 1.05, "boards", "#5d5048", "#a39c92")
    b += [slab(t, t + .07, -1.55, -1.48, 1.0, 7.25, "#5d4a40") for t in (1.0, 3.4, 5.8, 7.4)] + [slab(-.2, 7.6, d, d + .06, y, y + .07, "#5d4a40") for y, ds in ((7.18, (-1.9, -1.5, -1.0, -.5)), (6.75, (-1.55,)), (4.3, (-1.55,))) for d in ds] + [q for k in range(9) for q in clump(1.1 + .75 * k, -1.6, .85, .55, "#6d8a3c", "#82a04c", 5.2 + .12 * (k % 3))] + [q for k in range(6) for q in clump(7.1, -1.6, .7, .9, "#6d8a3c", "#82a04c", .7 + .78 * k)]
    b += lit(B, [(2.23, 1.75, 6.14, 7.48, 2), (2.25, 1.77, 3.53, 4.97, 2)], WHITE, case="#e6e6e2", wide=.1) + [on(B, 0, 5.2, 0, 2.7, brick, out=.03)] + blockwork(B, 0, 5.2, .05, 2.7, "#8f6654", .2, .25, .045) + garage(B, 2.8, 2.6, 2.35, "#4a342c", "#3a2822") + pipes([(7.6, 14.5)], 8.0, "#8f9496")
    b += [slab(0, 2.5, 9.4, 13.4, y - .16, y, "#a8a29a") for y in (5.5, 2.75)] + [slab(.05, .14, 13.22, 13.32, 0, 8.1, dark)] + [q for y in (5.5, 2.75) for q in grid(back(2.5, 13.35), 0, 2.5, y, .95, "boards", "#5a3a30") + grid(((0, 13.35), (0, 9.4)), 0, 3.95, y, .95, "boards", "#5a3a30")] + lit(W, [(6.3, 1.1, 5.55, 7.6, 1), (6.3, 1.1, 2.8, 4.8, 1)], WHITE)
    b += stack(1.6, 5.4, 10.0, 11.8, "#8a7a6a", .8, .6) + stack(6.6, 8.4, 9.0, 10.7, "#6a5a50", .7, .6) + cypress(-1.0, 1.0, 2.2, 6.2) + lane((.6, -4.4), (7.4, -4.4), "pales", "#7a5038", None, None, 1.1, 2.4) + [q for t, w, h in ((1.4, 2.6, 2.6), (4.2, 3.0, 3.1), (-1.4, 3.0, 2.6)) for q in clump(t, -3.0, w, h, "#6d8a48", "#8a9a50")]
    put("439610230", "Połowa bliźniaka z pergolą pełną winorośli, ul. Rajgrodzka 109", "the left half of a pair of three-storey cubes: white render with a grey patched side wall, a brown steel pergola two storeys high before its balconies with a vine along it and down its right post; to Wiśniowa a pale blue rear wing over a garage in small tiles, beside it two roofed balconies behind brown boards.",
        [22.9551182, 53.8514923], 7.7, 14.4, colors(chalk, red, WHITE, brick), b, cap=[2, 6, 2, 8], seen="the front, the left side and the back")
    F, R, B, W = wall(8.2), side(8.2, 9.3), back(5.2, 14.4), back(8.2, 9.3)
    b = [slab(0, 8.2, 0, 9.3, LOW, 8.7, taupe)] + hip(0, 8.2, 0, 9.3, 8.7, 11.2, tin, "#9aa0a2", party="l", under=dark) + [on(F, 0, 8.2, 8.2, 8.62, WHITE, out=.02), on(F, .35, .8, 1.8, 8.2, ochre, out=.025), on(F, 7.6, 8.2, 1.8, 8.2, ochre, out=.025), on(F, .8, 7.6, 7.75 + .45, 8.2 + .03, ochre, out=.025), on(R, 0, .5, 1.8, 8.6, ochre, out=.02), on(R, 0, 9.3, 8.15, 8.6, ochre, out=.022), on(F, 0, 8.2, 0, 1.8, brick, out=.03), on(R, 0, 9.3, 0, 1.8, brick, out=.03)]
    b += lit(F, [(2.28, 1.1, 7.6, 8.1, 1), (5.86, 1.09, 7.6, 8.1, 1)], "#6d4a3a", sill="#8a5a42") + lit(F, [(2.29, 1.96, 4.5, 6.96, 3), (5.87, 1.73, 4.5, 6.94, 2), (2.28, 1.89, 1.7, 4.1, 3), (5.87, 1.66, 1.7, 4.17, 2)], WHITE) + lit(F, [(2.24, 1.47, .3, 1.49, 2), (5.92, 1.49, .3, 1.49, 2)], WHITE, case="#f4f2ec", wide=.12)
    for y in (4.42, 1.6):
        b += [slab(1.15, 7.15, -1.1, 0, y - .16, y, "#8a5a48")] + turned(((1.15, -1.02), (7.15, -1.02)), 0, 6.0, y, .95, WHITE) + turned(((1.23, 0), (1.23, -1.0)), 0, 1.0, y, .95, WHITE) + turned(((7.07, -1.0), (7.07, 0)), 0, 1.0, y, .95, WHITE)
    b += dish(4.35, -.9, 7.35, .62) + stack(4.9, 6.4, 9.6, 11.8, "#a8a294", .8, .6)
    b += [slab(0, 5.2, 9.2, 14.4, LOW, 5.2, taupe)] + slope(-.0, 5.4, 9.2, 14.7, 8.35, 7.6, tin, over=(0, 0), thick=.1) + [on(B, 0, 5.2, 4.95, 5.25, "#7a5a48", out=.05), slab(5.05, 5.17, 14.25, 14.37, 5.2, 7.65, "#4a302a"), slab(2.5, 2.6, 14.25, 14.35, 5.2, 7.65, "#4a302a")] + [on(q, n * k / m, n * k / m + .14, 5.2, 6.2, "#4a302a", out=.03) for q, n, m in ((B, 5.2, 26), (((5.2, 9.3), (5.2, 14.4)), 5.0, 25)) for k in range(m)] + [on(B, 5.2 * k / 26, 5.2 * k / 26 + .16, 7.15 - .1 * (k % 3), 7.65, "#5a3a32", out=.02) for k in range(26)]
    b += lit(W, [(5.4, 1.1, 5.25, 7.3, 1), (6.9, 1.2, 5.9, 7.1, 2)], WHITE) + lit(W, [(1.6, 1.6, 6.0, 7.3, 2), (1.6, .9, 7.65, 8.1, 1)], WHITE) + lit(B, [(2.8, 1.55, 3.56, 4.91, 3)], "#8a4a36") + lit(B, [(2.75, 1.57, 1.4, 2.43, 1)], WHITE, case="#f4f2ec", wide=.12) + lit(R, [(5.0, .9, 5.9, 7.1, 1)], WHITE)
    b += lane((.2, -4.4), (8.0, -4.4), "iron", "#2e2826", "#a8705a", ("#8a5a48", .3), 1.3, 2.6, wide=.35) + gate((8.5, -4.4), (12.2, -4.4), 1.55, "#2e2826") + [q for k in range(11) for q in clump(.4 + .72 * k, -5.0, .85, .5, ("#d8742c", "#c9582c", "#e09a3a")[k % 3], "#5d8a40")] + thujas((9.4, 3.0), (9.4, 8.4), 5, 1.3, 2.8)
    put("439610153", "Połowa bliźniaka z balustradami z białych tralek, ul. Rajgrodzka 109", "the right half of the pair: a sand-coloured field framed in ochre, two balconies the width of the front with white turned balusters, a very large satellite dish that throws its shadow over the wall, orange flowers along a fence of curved iron between brick piers; to Wiśniowa a rear wing with a roofed balcony of dark brown pales. The stair window of the right wall is placed by eye.",
        [22.9552271, 53.8514604], 8.2, 14.4, colors(taupe, tin, WHITE, brick), b, cap=[2, 6, 2, 8], seen="the front, the right side and the back")

    # the peach pair
    put = writer(street, "ulica Rajgrodzka and ulica Wiśniowa", "2019-06")
    peach, tan, umber, black, foot_, rust = "#e6cbb5", "#d2b698", "#7d5a4c", "#2f2a2a", "#8a6458", "#94604c"
    F, R, B = wall(6.2), side(6.2, 11.3), back(6.2, 11.3)
    b = [slab(0, 6.2, 0, 11.3, LOW, 8.4, peach)] + hip(0, 6.2, 0, 11.3, 8.4, 11.0, "#7a584c", party="l", under="#4a3630") + [on(F, 0, 6.2, 0, 1.2, foot_, out=.03), on(R, 0, 11.3, 0, 1.2, foot_, out=.03), slab(6.14, 6.28, -.12, 0, 0, 8.3, "#6a4438")]
    b += lit(F, [(1.62, .7, 7.43, 8.02, 1), (4.5, .72, 7.46, 8.02, 1), (1.59, 1.43, 5.47, 6.84, 2), (4.25, 2.1, 4.5, 6.88, 3), (1.55, 1.35, 2.75, 4.08, 2), (4.3, 2.05, 1.9, 4.1, 3)], WHITE, case="#ead8c8", wide=.09) + deck(2.5, 6.2, 4.45, 1.15, "boards", black, "#d8d0c4") + deck(2.5, 6.2, 1.83, 1.15, "boards", black, "#d8d0c4")
    b += slope(1.8, 6.5, -1.45, 0, 6.8, 7.3, "#b9b2a6", over=(0, 0), thick=.06) + [slab(2.55, 2.63, -1.15, -1.07, 4.45, 6.9, black), slab(6.1, 6.18, -1.15, -1.07, 4.45, 6.9, black)] + [on(R, 6.4, 7.5, 2.0, 7.95, umber, out=.03)] + lit(R, [(6.9, .85, 6.47, 7.94, 1), (6.9, .85, 3.9, 5.2, 1)], "#8a5a42") + leaf(R, 7.0, .95, .9, 2.9, umber) + steps(6.3, 7.6, 4.4, 6.4, .9, 5, "#a39a90") + [slab(6.2, 7.6, 6.4, 7.8, LOW, .9, "#a39a90")]
    b += lit(B, [(2.0, 1.15, 5.5, 6.8, 2), (4.7, 1.15, 5.5, 6.8, 2), (2.0, 1.15, 2.7, 4.0, 2), (4.7, 1.15, 2.7, 4.0, 2), (2.0, .6, 7.5, 8.0, 1), (4.7, .6, 7.5, 8.0, 1)], WHITE) + [on(B, s - .55, s + .55, 4.0, 5.4, umber, out=.025) for s in (2.0, 4.7)] + stack(.1, 5.6, 10.3, 11.7, "#c4573c", .7, .6)
    b += lane((-1.2, -4.2), (4.6, -4.2), "boards", "#6a3430", None, None, 1.7, 1.9) + gate((4.7, -4.2), (6.2, -4.2), 1.6, "#6a3430") + [q for t, h in ((.2, 2.0), (2.4, 2.4)) for q in clump(t, -5.2, 1.5, h, "#6d9444", "#82a850")]
    put("439609871", "Brzoskwiniowa połowa bliźniaka z czarnymi balkonami, ul. Rajgrodzka 99", "the right half of a pair of three-storey cubes: peach render, white windows, two balconies behind black upright boards, the upper under a pale awning, brown strip with the stair windows and a side door up a few steps; red-brown board fence with arched tops, drawn straight. To Wiśniowa brown panels between the windows.",
        [22.9555399, 53.8513683], 6.2, 11.3, colors(peach, "#7a584c", WHITE, foot_), b, cap=[2, 5, 2, 9], seen="the front, the right side and the back")
    F, L, B = wall(6.2), left(11.3), back(6.2, 11.3)
    b = [slab(0, 6.2, 0, 11.3, LOW, 8.4, tan)] + hip(0, 6.2, 0, 11.3, 8.4, 11.0, "#a34f42", party="r", under="#4a3630") + [on(F, 0, 6.2, 0, 1.2, foot_, out=.03), on(L, 0, 11.3, 0, 1.2, foot_, out=.03), slab(-.08, .06, -.12, 0, 0, 8.3, "#5a3a30")]
    b += lit(F, [(1.57, .84, 7.48, 8.04, 1), (5.0, .7, 7.51, 8.08, 1)], "#6d4a3a", sill="#7a5a48") + lit(F, [(1.91, 1.95, 4.55, 6.74, 3), (4.94, 1.2, 5.45, 6.8, 2), (1.91, 1.95, 1.9, 4.0, 3), (4.94, 1.2, 2.7, 4.0, 2)], WHITE, sill="#7a5a48") + deck(.6, 3.7, 4.5, 1.0, "iron", "#8a7a6c", "#b8a894") + deck(.6, 3.7, 1.83, 1.0, "iron", "#8a7a6c", "#b8a894")
    b += lit(L, [(11.3 - 6.52, .8, 7.35, 8.05, 1), (11.3 - 6.6, .7, 4.52, 5.64, 1), (11.3 - 5.7, .95, 1.8, 2.92, 1)], WHITE, sill="#7a5a48") + [slab(-1.5, 0, 7.0, 9.6, LOW, 2.9, tan), slab(-1.65, .0, 6.8, 9.8, 2.9, 3.05, "#5a3a30")] + leaf(((-1.5, 7.0), (0, 7.0)), .75, .9, .2, 2.2, umber)
    b += lit(B, [(1.6, 1.4, 5.45, 6.85, 2), (4.4, 1.4, 5.45, 6.85, 2), (1.6, 1.4, 2.65, 4.05, 2), (4.4, 1.4, 2.65, 4.05, 2), (1.6, .75, 7.5, 8.0, 1), (4.4, .75, 7.5, 8.0, 1)], WHITE) + stack(5.6, 5.6, 10.3, 11.6, "#8a4a3c", 1.1, .6)
    b += [q for t, y in ((3.2, 3.8), (3.6, 4.6), (3.9, 5.4), (3.5, 3.0), (3.7, 2.2), (3.6, 1.4)) for q in clump(t, -1.0, 1.3, 1.0, "#6d8a3c", "#82a04c", y)] + [q for t, w, h in ((1.2, 3.0, 3.0), (4.4, 3.2, 2.4), (7.2, 3.0, 2.6)) for q in clump(t, -3.2, w, h, "#5d7a3c", "#6d8a48")] + lane((-1.6, -4.4), (2.8, -4.4), "pales", "#6a463a", None, None, 1.2, 2.2)
    put("439609912", "Beżowa połowa bliźniaka z winoroślą na balkonie, ul. Rajgrodzka 97", "the left half of the pair, older and unrenovated, in tan render with thin brown sills; an iron balcony overgrown by a vine that climbs from below, a low porch at the left side; shrubs hide the ground floor of the front, whose windows are guessed.",
        [22.9554550, 53.8513929], 6.2, 11.3, colors(tan, "#a34f42", WHITE, foot_), b, cap=[2, 5, 2, 9], seen="the front, the left side and the back")


def cubes_east(street):
    """The cream pair with one long balcony, and the pair of which one half never got its render."""
    put = writer(street, "ulica Rajgrodzka and ulica Wiśniowa", "2024-08")
    cream, deep, slate, red, brown, buff, board, foot_ = "#e4ddc6", "#c9bd98", "#7b7669", "#a2574a", "#7a4a30", "#cfc09a", "#a8987c", "#c9b48e"
    F, L, B = wall(8.5), left(8.9), back(8.5, 8.9)
    b = [slab(0, 8.5, 0, 8.9, LOW, 8.7, cream)] + hip(0, 8.5, 0, 8.9, 8.7, 11.6, slate, party="r", under="#6a4a3c") + [on(B, 0, 8.5, 0, 8.6, deep, out=.015), on(F, 0, 8.5, 1.75, 1.85, foot_, out=.03), slab(-.08, .05, -.12, 0, 0, 8.6, "#5f4a40")]
    b += lit(F, [(1.91, .8, 7.88, 8.36, 1), (6.25, .77, 7.88, 8.35, 1), (1.91, 1.71, 6.15, 7.33, 2), (6.32, 2.15, 5.3, 7.29, 3), (1.91, 1.73, 3.46, 4.64, 2), (6.25, 2.1, 2.65, 4.68, 3), (1.97, 1.1, 1.2, 2.11, 2)], brown, sill="#a08a6c") + deck(3.0, 8.5, 5.18, 1.0, "boards", board, "#c4b89c", ends=False) + grid(((3.05, 0), (3.05, -1.0)), 0, 1.0, 5.18, .95, "boards", board) + deck(3.0, 6.2, 2.52, 1.0, "boards", board, "#c4b89c")
    b += lit(L, [(8.9 - 5.24, .75, 6.33, 7.42, 1), (8.9 - 5.0, .75, 2.7, 3.65, 1)], WHITE) + stack(3.75, 4.6, 10.7, 13.0, "#c4beae", .6, .5) + lit(B, [(2.0, 1.4, 6.0, 7.2, 2), (5.8, 1.4, 6.0, 7.2, 2), (2.0, 1.4, 3.2, 4.4, 2), (5.8, 1.4, 3.2, 4.4, 2), (5.8, .8, 7.8, 8.3, 1)], WHITE)
    b += lane((-2.0, -6.2), (8.5, -6.2), "pales", "#5d4a3e", None, None, 1.5, 2.2) + thujas((4.4, -4.8), (8.4, -4.8), 5, 1.1, 2.2) + [q for t, w, h in ((5.2, 3.4, 3.4), (7.8, 3.2, 3.6)) for q in clump(t, -2.8, w, h, "#4f6a34", "#5d7a40")] + tree(-3.2, -2.2, 3.6, 1.2, 5.2, ("#6d9040", "#7a9c4a", "#5f8036"))
    put("439610075", "Kremowa połowa bliźniaka pod szarym dachem, ul. Rajgrodzka 85", "the left half of a pair of three-storey cubes: smooth cream render, brown windows, one balcony of level boards that runs on across the neighbour's half and a shorter one below, a grey roof with a tall white chimney; a fence of dark pales and thujas.",
        [22.9609035, 53.8493659], 8.5, 8.9, colors(cream, slate, brown, foot_), b, cap=[2, 6, 2, 7], seen="the front and the left side; a corner of the back")
    F, R, B = wall(9.2), side(9.2, 8.9), back(9.2, 8.9)
    b = [slab(0, 9.2, 0, 8.9, LOW, 8.7, "#e9e6da")] + hip(0, 9.2, 0, 8.9, 8.7, 11.6, red, party="l", under="#6a4a3c") + [on(B, 0, 9.2, 0, 8.6, deep, out=.015), on(B, 0, 9.2, 2.25, 2.33, buff, out=.03), slab(9.16, 9.3, -.12, 0, 0, 8.6, "#7a4a40")]
    b += lit(F, [(2.04, .67, 7.8, 8.36, 1), (6.74, .63, 7.8, 8.36, 1)], "#8a5a42") + lit(F, [(2.15, 2.24, 5.3, 7.29, 3), (6.45, 1.78, 5.94, 7.29, 2), (2.06, 2.24, 2.97, 4.36, 3), (6.45, 1.78, 3.0, 4.36, 2)], WHITE, sill="#a08a6c") + deck(0, 4.2, 5.18, 1.0, "boards", "#c9bfa8", "#c4b89c", ends=False) + grid(((4.15, -1.0), (4.15, 0)), 0, 1.0, 5.18, .95, "boards", "#c9bfa8")
    b += lit(R, [(4.4, .8, 7.6, 8.1, 1), (6.6, .7, 6.2, 6.7, 1), (6.6, .7, 3.3, 3.9, 1)], WHITE, sill="#7a4a40") + stack(3.9, 6.0, 10.4, 12.4, "#b9b2a2", .6, .5)
    b += lit(B, [(2.53, .45, 6.02, 7.22, 1), (3.89, .47, 6.04, 7.21, 1), (6.3, 1.05, 6.05, 7.2, 2), (3.89, .42, 3.32, 4.38, 1), (6.1, .9, 3.35, 4.43, 2)], WHITE) + leaf(B, 2.58, .8, 2.34, 4.24, "#4a3a34", "#8a7a68", ((.3, .7, .5, .92),)) + leaf(B, 2.63, .8, .05, 1.95, "#5a3f34") + [slab(3.3, 8.2, 8.9, 10.1, 4.55, 4.7, "#6a5048"), slab(4.8, 7.9, 8.9, 10.1, 2.1, 2.26, "#a89c80")] + grid(back(7.9, 10.05, 4.8), 0, 3.1, 2.26, .95, "boards", "#6a5a4c")
    b += [q for t, w, h, c in ((-.2, 2.6, 2.6, "#5d7a3c"), (3.0, 2.0, 2.4, "#8a8a3c"), (6.8, 3.0, 3.6, "#6d8a40"), (9.6, 2.6, 3.0, "#9a7a3c")) for q in clump(t, -3.4, w, h, c, "#7a8c44")] + thujas((3.6, -4.8), (10.6, -4.8), 8, 1.1, 2.4) + [q for q in hedge(2.8, 9.4, -7.2, .9, 0, .75)] + lane((-1.0, -6.2), (2.2, -6.2), "boards", "#8a4a34", None, None, 1.5, 1.6)
    put("439609866", "Kremowa połowa bliźniaka z domem od Wiśniowej, ul. Rajgrodzka 85", "the right half of the pair, paler, under a red sheet roof and sharing the long balcony; to Wiśniowa two narrow windows side by side, a back door on a balcony under a brown canopy and another door below it. Gardens of thujas and a clipped hedge before the front.",
        [22.9610159, 53.8493215], 9.2, 8.9, colors("#e9e6da", red, WHITE, foot_), b, cap=[2, 7, 2, 7], seen="the front, the right side and the back")

    put = writer(street, "ulica Rajgrodzka", "2017-09")
    block, joint, brick, yellow, frame = "#d3cfc7", "#a39e96", "#9a5a4c", "#e2d3a8", "#6a4034"
    F, R, B = wall(6.5), side(6.5, 11.3), back(6.5, 11.3)
    b = [slab(0, 6.5, 0, 11.3, LOW, 8.5, block)] + hip(0, 6.5, 0, 11.3, 8.5, 11.3, "#94564a", party="l", under="#7a5a4a") + tiles(F, 0, 6.5, .1, 8.4, joint, .26, .52) + tiles(R, 0, 11.3, .1, 8.4, joint, .26, .52) + tiles(B, 0, 6.5, .1, 8.4, joint, .26, .52) + [on(q, 0, n, y, y + .13, brick, out=.03) for q, n in ((F, 6.5), (R, 11.3)) for y in (7.42, 4.3, 2.1)] + [slab(6.44, 6.58, -.12, 0, 0, 8.4, "#8a4a3c")]
    b += lit(F, [(1.82, .81, 7.63, 8.18, 1), (2.15, 1.45, 5.65, 6.95, 2), (4.9, 2.1, 4.85, 6.97, 3), (2.1, 1.3, 3.0, 4.34, 2), (4.65, 2.1, 2.2, 4.43, 3), (4.6, 1.2, .79, 1.93, 2)], WHITE) + [on(F, 4.0, 4.9, 7.53, 8.1, "#a8705a", out=.03), on(F, .9, 6.3, 7.2, 7.35, "#e4e0d8", out=.12)] + deck(1.6, 6.5, 4.77, 1.05, "iron", brick, "#8a7a6c") + deck(1.6, 6.5, 2.09, 1.05, "boards", "#6a5a4c", "#8a7a6c")
    b += [face(((1.6, -1.08), (6.5, -1.08)), [(.35 * k, 4.95), (.35 * k + .16, 4.95), (.35 * k + .5, 5.65), (.35 * k + .34, 5.65)], ("#d8d2c8", "#9a4a44")[k % 2], out=.03, near=-.01) for k in range(13)] + dish(5.1, -1.2, 3.4, .42) + lit(R, [(5.25, .98, 7.56, 8.19, 1), (5.08, 1.13, 3.53, 4.44, 2)], WHITE) + [on(R, 6.45, 7.25, 3.42, 4.53, "#8a4a3c", out=.03)] + stack(1.2, 5.6, 10.3, 12.2, "#c9c4ba", 1.0, .6) + dish(.5, 5.0, 11.9, .45)
    b += lit(B, [(1.25, 1.4, 5.58, 6.94, 2), (4.03, 1.3, 5.6, 6.92, 2), (1.3, 1.34, 2.94, 4.3, 2), (4.0, 1.34, 2.94, 4.31, 2), (1.25, 1.2, 7.5, 8.1, 1), (4.05, 1.2, 7.5, 8.1, 1)], WHITE) + lane((-2.6, -4.4), (6.4, -4.4), "pales", "#8a5a44", None, None, 1.5, 2.2) + gate((8.2, -4.2), (9.6, -3.8), 1.6, "#7a4a38")
    put("439609937", "Połowa bliźniaka z gołych pustaków z balkonem w skośne pasy, ul. Rajgrodzka 77", "the right half of a pair of three-storey cubes whose white blocks were never rendered, with courses of red brick at each floor; the upper balcony is hung with red and white slanting boards, a satellite dish stands on the lower one. Seen from the street in September 2017 and from Wiśniowa in August 2024, still bare.",
        [22.9624924, 53.8487032], 6.5, 11.3, colors(block, "#94564a", WHITE, "#b9b4aa"), b, cap=[2, 5, 2, 9], seen="the front, the right side and the back")
    F, L, B = wall(9.4), ((0, 8.1), (0, 0)), back(9.4, 11.4, 3.0)
    b = [slab(2.9, 9.4, 0, 11.4, LOW, 8.5, yellow), slab(0, 3.0, 0, 8.1, LOW, 7.3, yellow)] + hip(2.9, 9.4, 0, 11.4, 8.5, 11.3, "#7d6a5e", party="r", under="#7a5a4a") + slope(-.4, 3.0, -.45, 8.5, 7.05, 8.6, "#7d6a5e", axis="t", over=(0, 0), thick=.14) + [body([(0, 7.2), (3.0, 7.2), (3.0, 8.5)], .02, 8.08, yellow)]
    b += lit(F, [(5.36, 1.0, 7.53, 8.15, 1), (2.0, 1.15, 5.7, 6.81, 1), (5.4, 1.9, 5.0, 6.9, 3), (2.0, 1.15, 2.9, 4.1, 1), (5.4, 1.9, 2.3, 4.2, 3), (2.0, 1.1, .8, 1.8, 1)], frame, sill="#b08a5c") + [on(F, 4.0, 8.0, 7.05, 7.3, "#c99a5c", out=.08), on(F, 4.0, 4.25, 4.8, 7.05, "#c99a5c", out=.06)] + deck(4.1, 8.2, 4.8, 1.0, "iron", "#6a4a40", "#c4a878")
    b += lit(B, [(1.52, 1.06, 7.62, 8.15, 1), (4.35, 1.05, 7.6, 8.15, 1), (1.52, 1.38, 5.63, 7.06, 1), (4.33, 1.34, 5.62, 7.07, 1), (1.45, 1.41, 2.94, 4.32, 1), (4.25, 1.41, 2.9, 4.33, 1)], frame) + leaf(back(3.0, 8.1), 1.3, .9, 2.6, 4.7, frame) + [slab(.6, 2.9, 8.1, 9.4, 2.4, 2.58, "#b9b0a0")] + steps(1.0, 2.0, 11.9, 9.4, 2.55, 9, "#a8a298", "#5a4038") + lit(L, [(3.0, .7, 5.4, 6.4, 1), (3.0, .7, 2.8, 3.8, 1)], frame)
    b += stack(8.6, 5.6, 10.3, 12.4, "#3f3a3a", .7, .6) + stack(7.5, 5.6, 10.5, 12.4, "#b0785a", .8, .6) + lane((.0, -4.4), (6.8, -4.4), "pales", "#8a5a44", None, None, 1.5, 2.2) + [q for q in clump(1.0, -2.6, 3.2, 3.6, "#5d7a3c", "#6d8a48")]
    put("439610148", "Żółta połowa bliźniaka z niższym skrzydłem, ul. Rajgrodzka 77", "the left half of the pair, rendered in pale yellow with brown windows, and a lower wing at its left end under a falling roof; a spruce taller than the balconies hides half of the front, whose lower windows are guessed; to Wiśniowa six brown windows and a back door up steps in the corner of the wing. Front seen in September 2017.",
        [22.9623933, 53.8487443], 9.4, 11.4, colors(yellow, "#7d6a5e", frame, "#b9a884"), b, cap=[4, 8, 2, 9], seen="parts of the front and the whole back")


def big_shop(street):
    """The large house with the columned porch, in its two mapped pieces, and the stone-cornered house beside Wiśniowa."""
    put = writer(street, "ulica Rajgrodzka and ulica Wiśniowa", "2024-08")
    stucco, side_, white, red, ochre, brown, base = "#d9ccb6", "#c3bbb0", "#f3f1ea", "#8d3f42", "#c9a25c", "#6d4a3a", "#b5a894"

    def quoins(t0, t1, y1, d=0.0):
        return [slab(t0 - .06 * (k % 2), t1 + .06 * (k % 2), d - .07, d, .45 * k, .45 * k + .38, white) for k in range(int(y1 / .45))]
    F, L, B, Bw = wall(9.0), left(10.2), back(4.1, 15.3), back(9.0, 10.2, 4.1)
    b = [slab(0, 9.0, 0, 10.2, LOW, 8.7, stucco)] + hip(0, 9.0, 0, 10.2, 8.7, 11.5, red, "#7a3438", party="r", under="#7d4a48") + [on(L, 0, 10.2, 0, 8.6, side_, out=.012), on(L, 4.0, 5.0, 3.0, 8.4, ochre, out=.03)] + [slab(0, 4.1, 10.1, 15.3, LOW, 8.4, side_)] + [tent([(-.5, 9.4), (4.6, 9.4), (4.6, 15.9), (-.5, 15.9)], [(2.05, 9.4), (2.05, 13.2)], 8.35, 9.9, red, under="#7d4a48")]
    b += quoins(0, .7, 8.4) + quoins(3.0, 3.5, 8.4) + lit(F, [(1.95, 1.55, 6.25, 7.65, 2), (1.95, 1.7, 3.65, 4.95, 2), (1.95, 1.5, 1.2, 2.3, 2)], WHITE, case="#b98a6a", wide=.1) + lit(F, [(1.95, 1.0, 7.95, 8.3, 1)], "#8a6a58") + lit(F, [(5.6, 2.6, 5.45, 7.55, 4), (4.7, 1.3, 2.85, 5.0, 2), (6.4, 1.3, 2.85, 5.0, 2)], WHITE, case="#8a5a44", wide=.08) + leaf(F, 8.1, 1.5, 2.6, 4.95, "#5a4a42", "#8a5a44", ((.08, .46, .2, .92), (.54, .92, .2, .92)))
    b += [q for k, (t, y) in enumerate(((.95, 1.0), (1.05, 1.9), (.95, 2.8), (3.0, 3.2), (1.05, 3.8), (3.05, 4.4), (.95, 5.0), (1.1, 5.9), (1.0, 6.8))) for q in (on(F, t - .1, t + .1, y, y + .95, "#a89880", out=.12), on(F, t - .22 + .1 * (k % 2), t + .16 + .1 * (k % 2), y + .3, y + .7, "#8f6a50", out=.2))]
    # the porch: a terrace on a basement, four columns, a balcony with balusters, a cornice and the pediment above it
    b += [slab(3.6, 13.6, -2.2, 0, LOW, 2.45, stucco), slab(3.5, 13.7, -2.3, 0, 2.45, 2.6, base)] + [q for t in (4.2, 7.0, 10.2, 13.0) for q in (dict(shape="column", rect_m=[t - .19, t + .19, -2.02, -1.64], from_m=2.6, to_m=4.9, color=white, top=white), slab(t - .27, t + .27, -2.1, -1.56, 4.72, 4.95, white), slab(t - .27, t + .27, -2.1, -1.56, 2.6, 2.8, white))]
    b += [slab(3.4, 13.8, -2.3, 0, 4.95, 5.25, white)] + turned(((3.5, -2.2), (13.7, -2.2)), 0, 10.2, 5.25, .95, "#ece7da") + turned(((3.5, 0), (3.5, -2.2)), 0, 2.2, 5.25, .95, "#ece7da") + turned(((13.7, -2.2), (13.7, 0)), 0, 2.2, 5.25, .95, "#ece7da")
    b += [slab(3.3, 13.9, -2.3, 0, 7.95, 8.2, white), slab(3.2, 14.0, -2.45, 0, 8.2, 8.36, red)] + [body([(t - .1, 7.95), (t + .1, 7.95), (t + .1, 7.96), (t - .1, 7.96)], -2.2, -.02, white) for t in (4.0, 13.2)] + [extrude((t, 0), (t + .16, 0), [(0, 7.2), (0, 7.95), (-1.5, 7.95), (-1.5, 7.75)], white) for t in (3.7, 6.5, 9.6, 13.3)]
    b += [body([(4.4, 8.3), (12.8, 8.3), (12.8, 8.75), (8.55, 11.2), (4.4, 8.75)], -1.5, 4.8, white)] + slope(4.0, 8.55, -1.95, 5.0, 8.55, 11.3, red, axis="t", over=(0, 0), thick=.16) + slope(8.55, 13.1, -1.95, 5.0, 11.3, 8.55, red, axis="t", over=(0, 0), thick=.16) + [on(((4.4, -1.5), (12.8, -1.5)), 4.15 - .0 - 3.4 + .55 * k, 4.15 + 3.4 - .55 * k, 8.75 + .3 * k, 8.79 + .3 * k, "#d2cdbf", out=.03) for k in range(6)]
    b += [face(((4.4, -1.5), (12.8, -1.5)), [(4.15 + 1.15 * x, 8.95 + 1.15 * y) for x, y in ((1, 0), (.87, .5), (.5, .87), (0, 1), (-.5, .87), (-.87, .5), (-1, 0))], "#8f9a9c", out=.05), *[face(((4.4, -1.5), (12.8, -1.5)), [(4.15 - .03, 8.95), (4.15 + .03, 8.95), (4.15 + 1.12 * x + .03, 8.95 + 1.12 * y), (4.15 + 1.12 * x - .03, 8.95 + 1.12 * y)], white, out=.08) for x, y in ((-.8, .55), (-.4, .88), (0, .98), (.4, .88), (.8, .55))]]
    b += steps(5.0, 8.6, -5.6, -2.2, 2.6, 14, "#a8735c", None) + [q for t in (4.9, 8.7) for q in ([slab(t - .13, t + .13, -5.9, -5.6, 0, 1.2, "#8a4a40")] + [extrude((t - .1, 0), (t + .1, 0), [(-5.6, .75), (-5.6, .95), (-2.2, 3.55), (-2.2, 3.35)], "#8a4a40")] + [slab(t - .06, t + .06, -5.5 + .3 * k, -5.38 + .3 * k, .1 + .236 * k, .85 + .236 * k, white) for k in range(12)])]
    b += lit(L, [(10.2 - 5.7, .75, 6.85, 7.9, 1), (10.2 - 5.7, .75, 4.25, 6.0, 1), (.5, 1.1, 6.7, 7.6, 2)], brown, case=ochre, wide=.08) + lit(B, [(2.05, 1.9, 6.3, 7.6, 3), (2.05, 1.9, 3.6, 5.0, 3), (2.05, 1.9, 1.1, 2.3, 3)], WHITE, case="#7a5a4c", wide=.1) + [on(B, 1.3, 2.9, 5.5, 5.72, "#8a5a48", out=.03)] + lit(Bw, [(2.4, 1.5, 6.0, 7.3, 3), (2.4, .8, 7.8, 8.2, 1), (2.4, 1.5, 3.4, 4.7, 3)], WHITE, case="#7a5a4c", wide=.09)
    b += [q for t, d, w in ((1.7, 5.0, .75), (5.2, 4.6, .75)) for q in stack(t, d, 10.6, 12.6, "#7a4a40", 1.0, w, cap="#5a3a34")] + dish(2.4, -.8, 8.4, .5) + dish(4.6, -.9, 8.4, .4) + [q for s in (4.3,) for q in (slab(-.7, 0, s, s + .06, 5.2, 5.28, BLACKISH), slab(-.85, -.55, s - .1, s + .16, 4.75, 5.2, "#4a4a48"))]
    b += lane((-7.5, -4.4), (3.0, -4.4), "slats", "#c8763a", None, None, 1.75, 1.9) + [q for k in range(11) for q in (on(((-7.5, -4.4), (3.0, -4.4)), .95 * k, .95 * k + .5, 1.66, 1.88 + .07 * (k % 2), "#b5642c", out=.03, near=-.03),)] + [q for q in cypress(-3.6, -2.4, 1.1, 2.6)]
    b += [q for t, d in ((-2.8, .4),) for q in (slab(t - .05, t + .05, d - .05, d + .05, 0, 2.5, "#8a6a4c"), tent([(t - 2.0, d - 2.0), (t + 2.0, d - 2.0), (t + 2.0, d + 2.0), (t - 2.0, d + 2.0)], [(t - .02, d), (t + .02, d)], 2.25, 3.3, "#3f7a5a"))]
    put("439610271", "Dom z kolumnowym gankiem i tympanonem, ul. Rajgrodzka 121, lewa część", "the left piece of a large house that the map cuts in two: cream stucco with white quoins, a terrace up a broad flight of steps between balustrades, four white columns under a balcony of turned balusters, and above it a pediment with a half-round window; two brick chimneys, a wall lamp, ornaments of rope and driftwood on the front, an orange board fence and a garden umbrella. The whole porch belongs to this piece. The signs of the shop, the advertising and the tent of the bar are left out; the steps are wider or narrower by guess.",
        [22.9541302, 53.8517785], 9.0, 15.3, colors(stucco, red, WHITE, base), b, cap=[2, 7, 2, 8], seen="the front, the left side and the upper back")
    F, R, B, Bw = wall(8.5), side(8.5, 15.2), back(8.5, 15.2, 4.5), back(4.5, 10.1)
    b = [slab(0, 8.5, 0, 10.1, LOW, 8.7, stucco)] + hip(0, 8.5, 0, 10.1, 8.7, 11.5, red, "#7a3438", party="l", under="#7d4a48") + [slab(4.5, 8.5, 10.0, 15.2, LOW, 8.4, side_), tent([(4.0, 9.3), (9.0, 9.3), (9.0, 15.8), (4.0, 15.8)], [(6.5, 9.3), (6.5, 13.1)], 8.35, 9.9, red, under="#7d4a48"), on(R, 0, 15.2, 0, 8.3, side_, out=.012)] + quoins(7.8, 8.5, 8.4) + quoins(5.0, 5.5, 8.4)
    b += lit(F, [(2.4, 2.6, 5.45, 7.55, 4), (1.6, 1.4, 2.85, 5.0, 2), (3.5, 1.4, 2.85, 5.0, 2)], WHITE, case="#8a5a44", wide=.08) + lit(F, [(6.65, 1.55, 6.25, 7.65, 2), (6.65, 1.7, 3.65, 4.95, 2), (6.65, 1.5, 1.2, 2.3, 2)], WHITE, case="#b98a6a", wide=.1) + lit(F, [(6.65, 1.0, 7.95, 8.3, 1)], "#8a6a58")
    b += lit(R, [(5.7, .75, 6.85, 7.9, 1), (5.7, .75, 4.25, 6.0, 1), (12.6, 1.4, 6.3, 7.6, 2)], brown, case=ochre, wide=.08) + lit(B, [(2.0, 1.7, 6.3, 7.6, 3), (2.0, 1.7, 3.6, 5.0, 3)], WHITE, case="#7a5a4c", wide=.1) + lit(Bw, [(2.2, 1.5, 6.0, 7.3, 3), (2.2, 1.5, 3.4, 4.7, 3)], WHITE, case="#7a5a4c", wide=.09) + stack(3.4, 5.4, 10.6, 12.3, "#7a4a40", 1.0, .6, cap="#5a3a34") + dish(7.9, -.8, 7.3, .42) + spruce(2.4, 14.6, 3.4, 9.6, "#6d8a86")
    put("439610195", "Dom z kolumnowym gankiem i tympanonem, ul. Rajgrodzka 121, prawa część", "the right piece of the same house, whose porch and pediment are drawn with the left one: the same stucco, quoins, balcony door and red roof. Its right wall can hardly be seen and mirrors the left by guess.",
        [22.9542503, 53.8517442], 8.5, 15.2, colors(stucco, red, WHITE, base), b, cap=[2, 6, 2, 8], seen="the front and the upper back")
    canvas, plum, snow = "#dcd8d0", "#5d3532", "#efeeea"                        # the party tent of the bar beside the steps
    F, L = wall(8.8), left(4.2)
    b = [slab(0, 8.8, 0, 4.2, LOW, 2.6, canvas), tent([(-.15, -.15), (8.95, -.15), (8.95, 4.35), (-.15, 4.35)], [(1.9, 2.1), (6.4, 2.1)], 2.6, 3.95, snow)] + [on(q, 0, n, y, y + .16, plum, out=.03) for q, n in ((F, 8.8), (L, 4.2)) for y in (.02, 2.44)] + [on(L, s_, s_ + .12, .1, 2.5, plum, out=.03) for s_ in (.0, 2.05, 4.08)] + [on(F, 0, .1, .1, 2.5, plum, out=.03), on(F, 2.2, 6.9, 1.75, 2.35, "#a8806a", out=.03)]
    b += clump(1.6, -.8, 1.1, 1.1, "#6d9a3c", "#7aa648") + cypress(2.7, -.8, .8, 1.9) + cypress(7.6, -.8, .8, 1.9)
    put("gugik-759980-672480", "Namiot baru obok schodów, ul. Rajgrodzka 121", "a white party tent on the forecourt of the big house: canvas walls with plum-coloured edges under a low hipped top, small conifers in tubs before it. Its lettering and coats of arms are left out; the back is guessed.",
        [22.9542487, 53.8516790], 8.8, 5.1, colors(canvas, snow, plum, plum), b, cap=[3, 6, 1, 3], seen="the front and the left side")
    # broken stone on the corners
    render, stone, dark, tin, pale, gravel = "#cbbfa9", "#8d755c", "#6d5a48", "#a6a9a8", "#e6e2da", ("#a58a6c", "#75604c", "#bba284")
    F, L, W, R, B = wall(9.7), ((0, 11.8), (0, 1.4)), wall(4.4, 1.4), side(9.7, 11.3), back(9.7, 11.8)

    def broken(line, s0, s1, y0, y1):
        return [on(line, s0, s1, y0, y1, stone, out=.03)] + [on(line, s0 + (s1 - s0) * ((k * 37) % 71) / 90, s0 + (s1 - s0) * ((k * 37) % 71) / 90 + (s1 - s0) * .2, y0 + (y1 - y0) * k / n, y0 + (y1 - y0) * (k + .8) / n, gravel[k % 3], out=.045) for n in [max(4, int((y1 - y0) * (s1 - s0) * 5))] for k in range(n)]
    b = [slab(0, 9.7, 1.4, 11.8, LOW, 8.2, render), slab(4.4, 9.7, 0, 1.5, LOW, 8.2, render), tent([(-.5, .9), (10.2, .9), (10.2, 12.3), (-.5, 12.3)], [(3.6, 6.6), (6.2, 6.6)], 8.0, 11.2, tin, under="#8f8a84"), tent([(3.9, -.5), (10.2, -.5), (10.2, 6.6), (3.9, 6.6)], [(7.05, 2.9), (7.05, 6.6)], 8.02, 10.3, tin, under="#8f8a84")]
    b += broken(W, 0, .45, 0, 8.0) + broken(F, 9.2, 9.7, 0, 8.0) + broken(F, 4.4, 4.75, 0, 8.0) + broken(W, .45, 4.3, 0, 4.2) + [slab(-.4, 4.4, -.3, 1.4, 4.35, 4.55, pale), slab(-.4, 4.4, -.3, 1.4, 1.55, 1.75, pale)] + [q for y in (4.55, 1.75) for q in grid(((-.35, -.25), (4.4, -.25)), 0, 4.75, y, .9, "iron", "#e2ddd2") + grid(((-.35, 1.4), (-.35, -.25)), 0, 1.65, y, .9, "iron", "#e2ddd2")]
    b += lit(W, [(2.05, 2.1, 5.0, 6.7, 3), (2.05, 2.1, 2.1, 3.8, 3)], WHITE, case="#ddd5c6", wide=.1, out=.07) + leaf(((4.4, 1.4), (4.4, 0)), .7, .85, 4.55, 6.6, "#8a5a3c", WHITE) + leaf(((4.4, 1.4), (4.4, 0)), .7, .85, 1.75, 3.8, "#8a5a3c", WHITE) + lit(F, [(7.2, 1.3, 5.25, 6.6, 2), (7.2, 1.3, 2.3, 3.7, 2)], WHITE, case="#ddd5c6", wide=.1, out=.07)
    b += lit(L, [(11.8 - 8.5, .72, 4.95, 6.75, 1), (11.8 - 7.4, .72, 4.95, 6.75, 1), (11.8 - 8.5, .72, 2.1, 3.9, 1), (11.8 - 7.4, .72, 2.1, 3.9, 1), (11.8 - 8.4, .9, 7.43, 7.9, 1), (11.8 - 4.5, .9, 7.45, 7.95, 1)], WHITE, case="#ddd5c6", wide=.08) + lit(R, [(4.0, 1.2, 5.2, 6.6, 2), (8.0, 1.2, 5.2, 6.6, 2), (4.0, 1.2, 2.3, 3.7, 2)], WHITE) + lit(B, [(2.4, 1.4, 5.2, 6.6, 2), (6.8, 1.4, 5.2, 6.6, 2), (8.2, 1.2, 2.3, 3.7, 2)], WHITE)
    b += [q for t, y in ((.4, 5.35), (1.5, 5.4), (3.0, 5.35), (.3, 2.5), (1.6, 2.5)) for q in clump(t, -.4, .75, .5, "#d8462c", "#7a9a48", y)] + [slab(3.6, 10.7, 11.8, 15.9, LOW, 5.0, render), slab(3.5, 10.8, 11.7, 16.0, 5.0, 5.2, tin)] + stack(1.3, 6.4, 9.6, 12.0, "#e2e0da", .9, .7) + stack(6.0, 5.6, 9.9, 11.8, "#e2e0da", .7, .6) + pipes([(-.1, 1.3)], 8.1, "#a9adad")
    b += lane((1.6, -8.4), (13.0, -8.4), "pales", "#8a4636", stone, (stone, .55), 1.55, 2.85, pale, stone=gravel, wide=.5) + gate((-4.4, -8.4), (-.6, -8.4), 1.6, "#8a4636", fill="slats") + gate((-.1, -8.4), (1.2, -8.4), 1.6, "#8a4636", fill="slats") + [q for t, d, w, h in ((4.6, -5.2, 1.9, 6.4), (6.2, -5.0, 2.0, 6.0), (7.7, -5.2, 1.8, 5.0), (9.1, -5.4, 1.6, 4.6), (10.4, -5.4, 1.6, 4.8), (11.8, -5.4, 1.6, 4.5)) for q in cypress(t, d, w, h, ("#5a6a34", "#6d7a3c", "#4f5f30"))] + clump(2.4, -3.4, 2.8, 2.6, "#7a9a5c", "#8aa868")
    put("439610498", "Dom z narożnikami z łamanego kamienia, ul. Rajgrodzka 137", "a two-storey house over a high ground floor, beige roughcast with broken stone up every corner and across the lower part of the recess, where two balconies with white iron rails are hung with red geraniums; a hipped roof of grey sheet with two white chimneys; a fence of red-brown pales in waves, drawn straight, on a wall and piers of the same stone, and a wall of tall thujas. The rear part, its flat roof and the walls on the garden side are guessed from the height survey.",
        [22.9521453, 53.8523579], 10.7, 15.9, colors(render, tin, WHITE, stone), b, cap=[3, 8, 3, 10], seen="the front and the left side")


def sails(street):
    """The pair with tall gables like sails over their balconies."""
    put = writer(street, "ulica Rajgrodzka", "2024-08")
    white, wood, brown, red, stone = "#efeeea", "#8a5a40", "#5d3a30", "#b03a3a", "#c4ab8c"

    def wing(m, w, d0, dark, tone, near, gap):
        """The gabled end, written to the right of the plain part with its apex at 6.1; `m` mirrors it into place for a house w wide."""
        at = lambda a, z: sorted((round(m(a), 3), round(m(z), 3)))                                   # noqa: E731
        poly = lambda pts: [(round(m(t), 3), y) for t, y in (pts if m(1) > m(0) else pts[::-1])]      # noqa: E731
        k = (11.75 - 5.3) / 3.0
        b = [body(poly([(4.4, LOW), (8.0, LOW), (8.0, 7.6), (6.1, 11.6), (4.4, 7.7)]), 4.5 + d0 * 0, 10.0, tone), body(poly([(4.4, LOW), (7.6, LOW), (7.6, 8.4), (6.1, 11.6), (4.4, 7.7)]), d0, 4.6, tone)]
        for a, y0, z, y1, da, dz in ((4.55, 7.9, 6.1, 11.75, -.85, 10.4), (6.1, 11.75, 9.1, 5.3, -.85, 4.6), (6.1, 11.75, 8.55, 7.2, 4.6, 10.4)):
            if m(1) < m(0):
                a, y0, z, y1 = z, y1, a, y0
            b += slope(*sorted((m(a), m(z))), da, dz, y0, y1, dark, axis="t", over=(0, 0), thick=.13)
        b += [pitch(*(q for v in poly([(4.5, 7.78), (6.1, 11.64)]) for q in v), -.92, d0, wood, .06), pitch(*(q for v in poly([(6.1, 11.64), (9.05, 5.28)]) for q in v), -.92, 4.55, wood, .06)]
        b += [pitch(*(q for v in poly([(4.5, 7.74), (6.1, 11.6)]) for q in v), -1.0, -.86, brown, .28), pitch(*(q for v in poly([(6.1, 11.6), (9.1, 5.18)]) for q in v), -1.0, -.86, brown, .28)]
        return b, at, poly
    # the right half: red sheet, stone foot, bent iron rails
    m = lambda t: t                                                                                # noqa: E731
    b, at, poly = wing(m, 8.0, 0, red, white, 0, 0)
    F, R = wall(8.0), side(8.0, 10.1)
    b += [slab(0, 4.5, 0, 10.1, LOW, 8.2, white)] + [across(0, 4.5, [(0, 8.1), (10.1, 8.1), (5.05, 10.55)], white)] + slope(0, 5.2, -.45, 5.05, 8.05, 10.75, red, "#983032", over=(0, 0), thick=.13) + slope(0, 5.2, 5.05, 10.55, 10.75, 8.05, red, over=(0, 0), thick=.13)
    b += [on(F, 0, 7.6, 0, 2.35, stone, out=.03), on(R, 4.6, 10.0, 0, 2.35, stone, out=.03), on(((7.6, 0), (7.6, 4.6)), 0, 4.6, 0, 2.35, stone, out=.03)] + blockwork(F, .05, 7.55, .1, 2.3, "#a8907a", .22, .3, .045) + blockwork(R, 4.7, 9.9, .1, 2.3, "#a8907a", .22, .3, .045)
    b += lit(F, [(2.25, 1.46, 6.4, 7.75, 2), (2.24, 1.43, 3.8, 5.13, 2), (2.18, 1.31, .95, 2.1, 2), (6.2, 1.7, 5.25, 7.4, 3), (6.2, 1.7, 2.95, 4.95, 3), (6.1, 1.2, .8, 1.9, 2)], WHITE, sill="#7a4a3c") + [face(F, [(5.85, 9.55), (6.35, 9.55), (6.1, 10.15)], "#5a666c", out=.05), slab(6.05, 6.15, -.14, -.04, 8.4, 8.8, BLACKISH)]
    for y in (5.2, 2.88):
        b += deck(4.5, 8.1, y, 1.0, "iron", "#5a4a44", "#6a463a") + [on(((4.5, -.99), (8.1, -.99)), .3 + .55 * k, .62 + .55 * k, y + .3, y + .62, "#6a5a52", out=.03, near=0) for k in range(6)]
    b += [slab(7.85, 8.0, -.95, -.8, 0, 5.05, "#d9d0c2"), slab(4.44, 4.56, -.1, 0, 0, 8.0, "#7a4a3c"), slab(7.98, 8.08, 4.4, 4.5, 0, 5.6, "#7a4a3c")] + leaf(R, 5.9, .95, 0, 2.0, "#a8602c", "#7a4a3c") + dish(4.0, -.7, 4.8, .42) + lit(back(8.0, 10.1), [(1.9, .7, 6.4, 7.4, 1), (5.4, 1.5, 6.4, 7.6, 2), (5.4, 1.5, 3.6, 4.9, 2), (1.9, 1.3, 3.6, 4.9, 2)], WHITE) + [face(back(8.0, 10.0), [(1.6, 9.6), (2.2, 9.6), (1.9, 10.3)], "#5a666c", out=.05)]
    b += stack(4.0, 5.2, 10.3, 11.8, "#8a3f33", .8, .6) + slope(1.4, 2.3, 1.5, 2.9, 9.1, 9.79, "#3a4048", over=(0, 0), thick=.1) + lane((-.4, -4.6), (7.6, -4.6), "iron", "#3f3230", "#a8583c", ("#a8583c", .3), 1.35, 2.7, wide=.35) + gate((8.1, -4.6), (11.4, -4.6), 1.6, "#3f3230") + [slab(1.0, 1.12, -3.0, -2.88, 0, 1.9, "#a8703c"), slab(3.4, 3.52, -3.0, -2.88, 0, 1.9, "#a8703c"), slab(1.0, 3.52, -3.02, -2.86, 1.9, 2.02, "#a8703c")]
    put("439609845", "Dom z wysokim żaglowym szczytem pod czerwoną blachą, ul. Rajgrodzka 95", "the right half of a pair whose outer bays end in steep pointed gables like sails: the roof falls from its sharp peak past the wall on boarded undersides, over two balconies with curly iron rails; a stone-faced ground floor, a triangular pane in the peak, red sheet everywhere and at the side a second, higher edge of the roof where the wall behind shows.",
        [22.9562657, 53.8511597], 8.0, 10.1, colors(white, red, WHITE, stone), b, cap=[1, 4, 2, 8], seen="the front, the right side and the upper back")
    # the left half: a worn roof, shutters, a stair at the side
    m = lambda t: 9.2 - t                                                                          # noqa: E731
    old, rusty = "#a8a4a2", "#9c4a44"
    b, at, poly = wing(m, 9.2, 1.4, old, white, 0, 0)
    F, W, L, B = wall(9.2), ((1.6, 1.4), (4.8, 1.4)), ((1.2, 10.0), (1.2, 4.6)), back(9.2, 10.1, 1.2)
    b += [slab(4.7, 9.2, 0, 10.1, LOW, 8.2, white)] + [across(4.7, 9.2, [(0, 8.1), (10.1, 8.1), (5.05, 10.55)], white)] + slope(4.72, 9.2, -.45, 5.05, 8.05, 10.75, "#a83c3a", "#8f3230", over=(0, 0), thick=.13) + slope(4.0, 9.2, 5.05, 10.55, 10.75, 8.05, "#a83c3a", over=(0, 0), thick=.13)
    k = (11.75 - 5.3) / 3.0
    b += [q for d0, d1, z0, z1 in ((-.8, .4, 0, 3.0), (.4, 1.6, 0, 1.3), (1.9, 2.6, 1.6, 3.0), (3.4, 4.5, .1, 1.1)) for q in slope(.1 + z0, .1 + z1, d0, d1, 5.45 + k * z0, 5.45 + k * z1, rusty, axis="t", over=(0, 0), thick=.09)]
    b += [q for d0, d1, z0, z1 in ((5.0, 6.2, 0, 2.4), (7.4, 8.0, .4, 2.4), (9.2, 10.3, 0, 1.4)) for q in slope(.65 + z0, .65 + z1, d0, d1, 7.35 + 1.857 * z0, 7.35 + 1.857 * z1, rusty, axis="t", over=(0, 0), thick=.09)]
    b += lit(F, [(6.97, 1.61, 6.5, 8.0, 2), (6.9, 1.59, 3.71, 5.26, 2), (6.74, 1.34, 1.2, 2.3, 2)], WHITE, sill="#8a5a48") + [on(F, s - .76, s + .76, y0, y1, "#cfc6b4", out=.15) for s, y0, y1 in ((6.97, 7.25, 8.0), (6.9, 4.5, 5.26))] + lit(W, [(1.35, 1.75, 5.7, 8.0, 3), (1.35, 1.7, 2.9, 5.0, 3), (1.35, 1.4, .7, 1.7, 2)], WHITE) + [on(W, .45, 2.25, 4.1, 5.0, "#cfc6b4", out=.15), face(W, [(1.25, 9.7), (1.75, 9.7), (1.5, 10.3)], "#4a3a34", out=.05)]
    for y in (5.55, 2.75):
        b += [slab(.9, 4.75, -.9, 1.4, y - .18, y, "#a89a8a")] + grid(((.95, -.85), (4.75, -.85)), 0, 3.8, y, .95, "iron", "#3f3634") + grid(((.95, 1.4), (.95, -.85)), 0, 2.25, y, .95, "iron", "#3f3634")
    b += [slab(1.2, 1.4, -.8, -.6, 0, 5.4, "#7a5a4a")] + [body([(.0, LOW), (1.65, LOW), (1.65, 7.9), (.45, 5.3), (.0, 5.2)], 1.6, 4.6, white), slab(.05, 1.3, 4.6, 7.8, LOW, 5.6, white)] + leaf(((.0, 1.6), (1.6, 1.6)), .75, .9, 1.7, 3.8, "#2f2a2c") + steps(.2, 1.4, -2.2, 1.6, 1.7, 9, "#8a4a3c", None) + [slab(-4.2, .0, 5.6, 9.0, 2.2, 2.32, "#d9dcd9")] + [slab(t, t + .08, 5.7, 5.78, 0, 2.2, "#8a8a84") for t in (-4.1, -2.1)]
    b += lit(B, [(6.1, .7, 6.4, 7.4, 1), (2.4, 1.5, 6.4, 7.6, 2), (2.4, 1.5, 3.6, 4.9, 2), (6.1, 1.3, 3.6, 4.9, 2)], WHITE) + pipes([(9.12, -.08)], 8.0, "#7a6a60") + [q for t in (6.1, 7.15) for q in slope(t, t + 1.0, .6, 3.0, 8.75 + .3, 8.75 + .3 + 2.4 * .491, "#2f3f55", over=(0, 0), thick=.09)] + stack(8.75, 5.2, 10.3, 11.6, "#b0563c", .8, .6)
    b += clump(8.6, -3.4, 3.4, 3.8, "#3f5f30", "#4d6f3a") + clump(7.6, -3.6, 2.2, 2.6, "#3f5f30", "#4d6f3a") + lane((2.6, -5.6), (8.7, -5.6), "pales", "#5d4a40", "#a8583c", ("#a8583c", .3), 1.35, 2.6, wide=.4) + lane((-9.0, -5.6), (-1.4, -5.6), "pales", "#5d4a40", "#a8583c", ("#a8583c", .3), 1.35, 2.6, wide=.4)
    put("439609574", "Dom z żaglowym szczytem pod wytartą blachą, ul. Rajgrodzka 95", "the left half of the pair, whose steep outer slope shows bare grey sheet between patches of old red paint; roller shutters, balconies with black iron rails set back between the gable and the plain part, and beside them outside stairs to a dark front door under the end of the roof. The places of the patches follow the picture of June 2019.",
        [22.9561483, 53.8511941], 9.2, 10.1, colors(white, old, WHITE, "#cfc8bc"), b, cap=[5.5, 8.5, 2, 8], seen="the front, the left side and the upper back")


DATES.update({
    "gugik-757070-673725": (2015, 2023, "low hall of sandwich panels"),
})


def fringe(street):
    """The hall of a yard at the far end of Rajgrodzka."""
    put = writer(street, "ulica Rajgrodzka", "2024-08")
    panel, line_, lid = "#e4e6e4", "#c3c7c6", "#b9bec0"
    F, B = wall(15.4), back(15.4, 5.5)
    b = [across(0, 15.4, [(0, LOW), (5.5, LOW), (5.5, 5.75), (0, 5.05)], panel)] + slope(0, 15.4, 0, 5.5, 5.1, 5.8, lid, "#d2d6d6", over=(.12, .25), thick=.1, step=.5) + [on(F, 1.02 * k, 1.02 * k + .03, 0, 5.0, line_, out=.012) for k in range(1, 15)] + [on(F, 14.62, 15.38, .1, 2.2, "#2c2e30", out=.03), on(F, 15.3, 15.38, .1, 2.2, "#c9cccb", out=.6), slab(15.22, 15.32, -.12, 0, 0, 4.9, "#a9adad"), slab(-.12, 15.5, -.3, -.2, 4.95, 5.08, lid)]
    b += [q for k in range(5) for q in (slab(.6 + .9 * k, 1.4 + .9 * k, -.9, -.4, 0, .25, "#4a4a48"),)] + [slab(9.6, 10.6, -1.1, -.2, .12, 1.1, "#c9ccca"), slab(9.55, 10.65, -1.15, -.15, 0, .12, "#8a7a5c")]
    b += lit(B, [(3.0, 1.6, 2.6, 3.6, 2), (12.4, 1.6, 2.6, 3.6, 2)], "#8f9496") + leaf(B, 7.7, 1.0, .1, 2.2, "#8f9496")
    put("gugik-757070-673725", "Biała hala z płyt przy ul. Rajgrodzkiej", "a low hall of upright white panels under one slope of pale ribbed sheet, its open steel door at the right end where it meets a taller block; a tank on a pallet and beams lie along the wall. The far side is guessed; the taller block has no outline of its own.",
        [22.9111893, 53.8643361], 15.4, 5.5, colors(panel, lid, "#8f9496", "#c9cccb"), b, cap=[3, 12, 1, 4], seen="the long front")


DATES.update({
    "439564683": (1998, 2010, "house with a balcony under a boarded gable"),
    "247416807": (1945, 1960, "half-hipped villa among pines, tiled, in dark red render"),
    "439564701": (1945, 1958, "east half of a low timber house"),
    "439564913": (1945, 1958, "west half of a low timber house"),
    "439564921": (1998, 2010, "house with a pointed prow roof over a loggia"),
    "440236442": (1982, 1996, "gabled house over a basement garage, renovated lately"),
    "440236869": (1985, 2000, "house of two crossing gables with an arched porch"),
    "237779726": (1995, 2008, "house of yellow brick under clipped gables"),
    "237779510": (1980, 1995, "gabled house with loggias to the garden and an arcade to the street"),
    "237779524": (1978, 1992, "green house with a balcony the length of its street side"),
    "439564729": (1980, 1996, "gabled house in two tones of ochre"),
    "440236243": (1945, 1965, "small white cottage with a glazed veranda"),
    "237779774": (1965, 1980, "two-storey grey cube, never painted"),
})


def two_slopes(m, y0, top, y1, t0, t1, d0, d1, roof, rib, *, over=.6, thick=.14, step=.4, soffit=None, wide=0.0):
    """The two slopes of a gable to the street: its walls run from t0 (height y0) over the peak (m, top) to t1 (height y1); boarded undersides
    `soffit` line the overhang in front of the wall."""
    kl, kr = (top - y0) / (m - t0), (top - y1) / (t1 - m)
    a, z = t0 - over, t1 + over
    b = slope(a, m, d0, d1, y0 - kl * over, top, roof, rib, axis="t", over=(0, 0), thick=thick, step=step) + slope(m, z, d0, d1, top, y1 - kr * over, roof, rib, axis="t", over=(0, 0), thick=thick, step=step)
    if soffit:
        b += [pitch(a, y0 - kl * over - .2, m, top - .2, d0 - .05, d0 + .05, soffit, .3), pitch(m, top - .2, z, y1 - kr * over - .2, d0 - .05, d0 + .05, soffit, .3)]
        if wide:
            b += [pitch(a + .05, y0 - kl * (over - .05) - .05, m, top - .05, d0, d0 + wide, soffit, .05), pitch(m, top - .05, z - .05, y1 - kr * (over - .05) - .05, d0, d0 + wide, soffit, .05)]
    return b


def westerplatte(street):
    """The outer end of Obrońców Westerplatte, with the backs that Zawilcowa and Arnikowa show."""
    put = writer(street, "ulica Obrońców Westerplatte", "2024-09")
    cream, wine, seam, rust, brown, brick, iron = "#ddd0b4", "#7d4440", "#6b3936", "#8f5540", "#6a4030", "#a85a42", "#2f2d2e"
    F, G, L = wall(15.2, 1.5), wall(6.2, 0, 7.1), ((0, 8.1), (0, 1.6))
    b = [across(0, 15.2, [(1.5, LOW), (9.0, LOW), (9.0, 4.2), (5.2, 8.0), (1.5, 4.3)], cream), slab(3.4, 15.2, 8.9, 9.6, LOW, 4.0, cream)] + slope(-.6, 15.8, .8, 5.2, 3.6, 8.1, wine, seam, over=(0, 0), thick=.14, step=.32) + slope(-.6, 15.8, 5.2, 10.1, 8.1, 3.4, wine, seam, over=(0, 0), thick=.14, step=.32)
    b += [slab(7.1, 13.3, 0, 1.6, LOW, 3.3, cream), body([(6.6, 3.2), (13.3, 3.2), (13.3, 4.6), (10.0, 7.7), (6.6, 4.5)], 1.2, 5.0, cream)] + two_slopes(10.0, 4.5, 7.8, 4.5, 6.7, 13.3, -.8, 5.0, wine, seam, over=.75, step=.32, soffit=rust, wide=2.0)
    b += [slab(7.0, 13.3, -.9, 1.3, 3.2, 3.42, cream)] + grid(((7.0, -.85), (13.2, -.85)), 0, 6.2, 3.42, 1.0, "iron", iron) + grid(((7.05, 1.2), (7.05, -.85)), 0, 2.05, 3.42, 1.0, "iron", iron) + grid(((13.15, -.85), (13.15, 1.2)), 0, 2.05, 3.42, 1.0, "iron", iron) + [slab(8.0, 12.0, -.75, -.6, 6.0, 6.16, "#5a3a30"), slab(9.93, 10.07, -.75, -.6, 6.1, 7.6, "#5a3a30")] + [pitch(8.4 if k else 10.0, 6.1 if k else 7.0, 10.0 if k else 11.6, 7.0 if k else 6.1, -.75, -.6, "#5a3a30", .12) for k in (0, 1)]
    b += lit(((7.1, 1.2), (13.3, 1.2)), [(1.4, 1.9, 3.5, 5.8, 3), (4.2, 1.9, 3.5, 5.8, 3)], brown) + lit(G, [(4.0, 2.18, 1.43, 2.81, 3)], brown) + leaf(G, 1.15, 1.5, .4, 2.65, "#4a3028", brown) + lit(F, [(14.2, 1.45, 1.4, 2.82, 2), (3.0, 1.6, 1.4, 2.8, 2)], brown)
    b += lit(L, [(8.1 - 4.8, 1.75, 4.41, 5.81, 2), (8.1 - 6.5, .85, 1.94, 2.83, 1), (8.1 - 4.8, .85, 1.95, 2.83, 1), (8.1 - 3.2, .85, 1.92, 2.83, 1)], brown) + [slab(-.55, -.4, 2.6, 7.7, 5.9, 6.05, "#5a3a30"), slab(-.55, -.4, 5.1, 5.25, 5.9, 7.8, "#5a3a30")] + lit(back(15.2, 9.6), [(2.5, 1.5, 1.4, 2.8, 2), (6.0, 2.2, .3, 2.7, 3), (9.6, 1.5, 1.4, 2.8, 2)], brown) + lit(side(15.2, 9.0), [(5.2, 1.6, 4.4, 5.8, 2)], brown)
    b += stack(12.4, 4.2, 6.9, 8.9, "#a0503c", .8, .7) + slope(13.6, 14.4, 2.2, 3.3, 5.05, 6.18, "#8a98a2", over=(0, 0), thick=.19) + slope(12.9, 13.6, 4.1, 4.9, 6.98, 7.8, "#8a98a2", over=(0, 0), thick=.19)
    b += [q for t in (6.6, 13.9, 16.6) for q in (slab(t - .25, t + .25, -10.8, -10.3, 0, 1.75, brick, pattern="brick"), slab(t - .32, t + .32, -10.87, -10.23, 1.75, 1.88, "#7a4a3c"))] + gate((6.9, -10.5), (13.6, -10.5), 1.55, iron) + gate((14.2, -10.5), (16.3, -10.5), 1.45, iron) + [q for t in (5.2, 4.2, 3.2, 2.2, 1.2, .2) for q in cypress(t, -8.6 + .25 * t, 1.2, 5.6, ("#3f5a34", "#4a673c", "#36502d"))] + cypress(18.6, -8.8, 1.7, 5.2)
    b += lane((-6.6, 10.6), (-6.6, 1.4), "iron", iron, brick, (brick, .4), 1.35, 3.0, "#8a4a3a", wide=.45) + thujas((-5.6, 1.8), (-5.6, 10.0), 9, .9, 1.6)
    put("439564683", "Dom z balkonem pod szczytem obitym deskami, ul. Obrońców Westerplatte 20B", "a cream house under wine-red metal tiles: to the street a deep gable with boarded undersides and a small timber truss over a balcony and two glazed doors, an open yard behind a wide iron gate between brick piers and a wall of thujas; to Arnikowa a gable with three little square windows in a row and one above, with a similar truss. Arnikowa side seen in June 2019; the garden side is guessed.",
        [22.9920869, 53.8351818], 15.2, 9.6, colors(cream, wine, brown, cream, chimney="#a0503c"), b, cap=[5, 11, 3, 8], seen="the front and, from ulica Arnikowa, the left gable")

    maroon, tile, wave, trim, frame, dark = "#74322f", "#8f6a50", "#7a5842", "#4a2a26", WHITE, "#3a2c28"
    F, L, B, R = wall(11.2, 2.3), ((0, 18.3), (0, 2.3)), back(11.2, 18.3), ((11.2, 2.3), (11.2, 18.3))
    b = [slab(0, 11.2, 2.3, 18.3, LOW, 4.4, maroon), body([(0, 4.3), (11.2, 4.3), (11.2, 4.5), (8.6, 7.0), (2.6, 7.0), (0, 5.0)], 2.35, 18.25, maroon)]
    b += [tent([(1.95, 1.75), (9.15, 1.75), (9.15, 18.85), (1.95, 18.85)], [(5.3, 5.0), (5.3, 15.6)], 6.75, 10.05, tile, under=trim)] + slope(-.7, 2.0, 1.75, 18.85, 4.5, 6.8, tile, wave, axis="t", over=(0, 0), thick=.14, step=.5) + slope(9.1, 11.9, 1.75, 18.85, 6.8, 3.95, tile, wave, axis="t", over=(0, 0), thick=.14, step=.5)
    b += [slab(.1, 4.6, 7.6, 13.8, 4.6, 7.3, maroon), tent([(-.5, 7.0), (5.3, 7.0), (5.3, 14.4), (-.5, 14.4)], [(2.3, 10.7), (5.2, 10.7)], 7.2, 9.6, tile, under=trim), slab(8.4, 11.1, 7.4, 14.2, 4.4, 6.3, maroon)] + slope(8.0, 11.7, 7.0, 14.6, 7.6, 6.2, tile, wave, axis="t", over=(0, 0), thick=.14, step=.5)
    b += lit(F, [(3.62, 1.9, 5.45, 6.7, 2), (7.13, 1.95, 5.45, 6.68, 2), (7.16, 1.9, 2.64, 4.1, 2), (3.62, 1.9, 2.64, 4.1, 2)], frame) + lit(((.1, 13.8), (.1, 7.6)), [(4.6, 2.0, 5.5, 6.85, 2), (1.6, 1.5, 5.5, 6.85, 2)], frame) + lit(L, [(18.3 - 3.7, 1.9, 2.3, 3.7, 2), (18.3 - 6.0, 1.2, 2.3, 3.7, 1), (18.3 - 15.4, 1.8, 2.3, 3.7, 2)], frame) + [slab(-1.1, .1, 8.0, 13.4, 4.55, 4.72, dark)] + grid(((-1.05, 13.4), (-1.05, 8.0)), 0, 5.4, 4.72, .9, "boards", dark)
    b += slope(-2.6, .0, 7.6, 11.8, 3.35, 3.8, "#e2ddd2", axis="t", over=(0, 0), thick=.06) + [slab(-2.5, -2.4, d, d + .1, 0, 3.35, "#d9d2c6") for d in (7.8, 11.5)] + leaf(L, 18.3 - 9.6, 1.0, .5, 2.7, "#5a3a2c", frame) + lit(R, [(3.0, 1.6, 2.4, 3.8, 2), (12.0, 1.6, 2.4, 3.8, 2), (7.0, 1.4, 4.9, 6.0, 2)], frame) + lit(B, [(3.4, 1.8, 2.6, 4.0, 2), (7.8, 1.8, 2.6, 4.0, 2), (5.6, 1.8, 5.4, 6.6, 2)], frame) + stack(6.2, 11.0, 9.0, 11.2, "#8a7a6a", .9, .7) + slope(-.0, .9, 9.0, 9.9, 7.75, 8.35, "#aebbc4", axis="t", over=(0, 0), thick=.2)
    b += [q for t, w, h in ((-3.0, 3.2, 2.2), (.4, 3.6, 2.4), (3.8, 3.4, 2.0), (7.2, 3.6, 2.3), (10.6, 3.0, 1.9)) for q in clump(t, -2.8, w, h, "#4a6438", "#587544")]
    put("247416807", "Ciemnoczerwona willa pod łamanym dachem z dachówki, ul. Obrońców Westerplatte 40", "a long house among tall pines above the road: dark red walls, a high roof of weathered brown tiles clipped at both gables, a broad hipped dormer with its own balcony over the garden door and a white awning. Its garden shrubs hide the ground. The far gable and the side towards the woods are guessed from the height survey.",
        [23.0106401, 53.8354644], 11.6, 18.3, colors(maroon, tile, frame, "#5a3a34", chimney="#8a7a6a"), b, cap=[3, 8, 5, 15], seen="the street gable and the long left side")

    put = writer(street, "ulica Obrońców Westerplatte", "2024-08")
    old, boards, tones, tones2, tar, sheet_, cream_ = "#5a4840", "#74594a", ("#5d4a41", "#544239", "#665249"), ("#7a5d4d", "#6f5446", "#846656"), "#4a474a", "#b9bbb8", "#e9e4d8"
    F, L, B = wall(7.3, 2.2), ((0, 9.4), (0, 2.2)), back(7.3, 9.4)
    b = [across(0, 7.3, [(2.2, LOW), (9.4, LOW), (9.4, 3.0), (5.8, 6.35), (2.2, 3.0)], old)] + slope(-.35, 7.3, 1.75, 5.8, 2.6, 6.4, tar, "#3d3a3d", over=(0, 0), thick=.1, step=.6) + slope(-.35, 7.3, 5.8, 9.8, 6.4, 2.6, tar, "#3d3a3d", over=(0, 0), thick=.1, step=.6)
    b += levels(F, 0, 7.3, .1, 2.95, tones, .19) + levels(L, 0, 7.2, .1, 2.95, tones, .19) + lit(F, [(6.35, .9, 1.12, 2.4, 2), (2.2, .9, 1.12, 2.4, 2)], cream_, case=cream_, wide=.1, out=.08) + [slab(.9, 4.4, .05, 2.2, LOW, 2.35, old)] + slope(.3, 5.2, -.3, 2.3, 2.5, 3.15, sheet_, "#a3a5a2", over=(0, 0), thick=.07, step=.3) + levels(((.9, .05), (4.4, .05)), 0, 3.5, .1, 2.35, tones, .19) + leaf(((4.4, .05), (4.4, 2.2)), 1.1, .9, .1, 2.1, "#4a3a34", cream_)
    b += [slab(1.8, 7.3, 9.3, 11.4, LOW, 2.6, old)] + slope(1.6, 7.3, 9.3, 11.7, 4.9, 3.4, tar, over=(0, 0), thick=.1) + [slab(1.8, 7.3, 9.4, 11.3, 2.5, 3.5, old)] + lit(L, [(3.4, .9, 1.1, 2.4, 2), (3.6, .8, 3.5, 4.5, 2)], cream_, case=cream_, wide=.1, out=.08) + stack(6.9, 5.8, 6.0, 7.2, "#7a4a3c", .7, .6) + [q for t, w, h in ((4.6, 1.8, 1.1), (6.4, 1.5, 1.2)) for q in clump(t, -1.0, w, h, "#7a9a48", "#8fa856")] + lane((-6.2, 1.8), (-.4, 1.8), "pales", "#5a4a40", None, None, 1.6, 2.0)
    b += lit(back(7.3, 11.4, 1.8), [(1.6, .9, 1.1, 2.3, 2), (4.0, .9, 1.1, 2.3, 2)], cream_, case=cream_, wide=.1)
    put("439564701", "Ciemna połowa drewnianego domu, ul. Obrońców Westerplatte róg Chreptowicza", "the older-looking half of a long low timber house: almost black level boards, a steep roof of tar sheet, one cream window and a shed porch under pale sheet at the left. The advertising hoarding before the porch and on the roof is left out, so the boards of the porch are guessed.",
        [22.9863182, 53.8356910], 7.3, 11.4, colors(old, tar, cream_, "#6d675f", chimney="#7a4a3c"), b, cap=[2, 5, 4, 8], seen="the front")
    F, R, B = wall(7.3, 2.2), ((7.3, 2.2), (7.3, 9.4)), back(7.3, 9.4)
    b = [across(0, 7.3, [(2.2, LOW), (9.4, LOW), (9.4, 3.0), (5.8, 6.35), (2.2, 3.0)], boards)] + slope(0, 7.75, 1.75, 5.8, 2.6, 6.4, tar, "#3d3a3d", over=(0, 0), thick=.1, step=.6) + slope(0, 7.75, 5.8, 9.8, 6.4, 2.6, tar, "#3d3a3d", over=(0, 0), thick=.1, step=.6)
    b += levels(F, 0, 7.3, .1, 2.95, tones2, .19) + levels(R, 0, 7.2, .1, 2.95, tones2, .19) + [q for k in range(17) for q in [on(R, .12 + .42 * k, .5 + .42 * k, 3.0, 3.0 + min(.12 + .42 * k, 7.2 - .5 - .42 * k) * .93, ("#a89a88", "#b5a796", "#9c8e7d")[k % 3], out=.03)] if min(.12 + .42 * k, 7.2 - .5 - .42 * k) > .15]
    b += lit(F, [(1.55, .85, 1.12, 2.5, 2), (3.5, .85, 1.12, 2.5, 2)], WHITE, case="#8a6a58", wide=.1, out=.08) + lit(R, [(1.3, .85, 1.2, 2.5, 2), (4.1, .95, 1.2, 2.6, 2)], WHITE, case="#8a6a58", wide=.1, out=.08) + lit(R, [(3.0, .95, 3.55, 4.6, 2)], WHITE, case="#6d5a4c", wide=.08, out=.05) + lit(B, [(2.2, .9, 1.1, 2.4, 2), (5.2, .9, 1.1, 2.4, 2)], WHITE, case="#8a6a58", wide=.1, out=.08) + foot((F, R), .35, "#6d675f", .05)
    b += gate((7.6, .6), (12.2, .6), 1.5, "#4a4644") + [q for t, w, h in ((-.6, 1.5, 1.0), (1.4, 1.3, .8)) for q in clump(t, .4, w, h, "#7a9a48", "#8fa856")] + [slab(7.4, 7.5, 3.0, 3.1, 2.4, 4.0, "#8a8a88")]
    put("439564913", "Drewniana połowa domu z oszalowanym szczytem, ul. Obrońców Westerplatte", "the other half of the long timber house, warmer brown: level boards on the walls, greyed upright boards in the gable with a small attic window, white windows of two lights, tar sheet on the roof. The banner over the roof is left out; the garden side is guessed.",
        [22.9862117, 53.8357089], 7.3, 9.3, colors(boards, tar, WHITE, "#6d675f"), b, cap=[2, 5, 4, 8], seen="the front and the right gable")

    put = writer(street, "ulica Obrońców Westerplatte", "2024-09")
    chalk, tile, wave, brown, base, iron = "#e9e7e1", "#7a4644", "#693a39", "#7a4a34", "#6a4a40", "#33302f"
    F, R, L, B, P = wall(10.7, 1.0), ((10.7, 1.0), (10.7, 11.0)), ((0, 11.0), (0, 1.0)), back(10.7, 11.0), ((3.7, 1.0), (4.1, 0))
    b = [across(0, 10.7, [(1.0, LOW), (11.0, LOW), (11.0, 5.2), (6.1, 9.6), (1.0, 4.9)], chalk)] + slope(-.6, 11.3, .3, 6.1, 4.3, 9.75, tile, wave, over=(0, 0), thick=.14, step=.35) + slope(-.6, 11.3, 6.1, 11.7, 9.75, 4.7, tile, wave, over=(0, 0), thick=.14, step=.35)
    b += [prism([(3.7, 1.1), (4.1, 0), (6.6, 0), (7.1, 1.1)], LOW, 3.45, chalk), slab(3.6, 7.2, -.05, 1.1, 3.35, 3.5, chalk)] + grid(((4.1, .02), (6.6, .02)), 0, 2.5, 3.5, .95, "iron", iron) + [body([(3.2, 4.4), (7.5, 4.4), (7.5, 5.2), (5.35, 7.6), (3.2, 5.2)], 1.1, 3.8, chalk)] + two_slopes(5.35, 5.0, 7.75, 5.0, 3.0, 7.7, -.35, 3.9, tile, wave, over=.55, step=.35, soffit="#7a4a3c", wide=1.4) + leaf(((3.7, 1.02), (7.1, 1.02)), 1.7, 1.7, 3.5, 5.5, "#8a98a0", brown, ((.05, .47, .05, .95), (.53, .95, .05, .95)))
    b += lit(F, [(1.65, 1.35, 1.77, 3.21, 2), (8.75, 1.65, 1.72, 3.25, 3)], brown) + lit(((4.1, 0), (6.6, 0)), [(.6, 1.0, 1.66, 3.13, 1), (1.85, 1.0, 1.66, 3.13, 1)], brown) + lit(((6.6, 0), (7.1, 1.0)), [(.55, .65, 1.7, 3.12, 1)], brown) + lit(P, [(.55, .65, 1.7, 3.12, 1)], brown)
    b += lit(R, [(3.16, 1.35, 4.66, 6.16, 2), (3.2, 1.4, 1.91, 3.17, 2), (5.5, .8, 7.7, 8.5, 1), (8.0, .6, 4.75, 6.0, 1)], brown) + leaf(R, 8.0, 1.0, .75, 2.9, "#5a3a2c", brown) + [slab(10.7, 12.0, 8.2, 9.8, LOW, .75, "#b5aca0")] + slope(10.7, 12.3, 7.8, 9.0, 3.2, 3.95, tile, over=(0, 0), thick=.1) + slope(10.7, 12.3, 9.0, 10.2, 3.95, 3.2, tile, over=(0, 0), thick=.1) + [slab(12.0, 12.12, d, d + .12, .75, 3.2, brown) for d in (8.1, 9.8)]
    b += foot((F, R, L), .75, base) + stack(5.0, 6.1, 9.3, 10.9, "#7a4038", .8, .6) + stack(9.4, 6.1, 9.3, 10.9, "#7a4038", .8, .6) + lit(L, [(6.8, 1.35, 4.66, 6.1, 2), (6.8, 1.35, 1.9, 3.2, 2)], brown) + lit(B, [(2.0, 1.4, 1.75, 3.2, 2), (5.3, 2.2, .75, 3.1, 3), (8.8, 1.4, 1.75, 3.2, 2)], brown)
    b += lane((10.4, -13.2), (15.6, -10.3), "iron", iron, "#bdb5a8", ("#bdb5a8", .2), 1.45, 3.0, "#8a8279", wide=.45) + gate((15.9, -10.15), (17.4, -9.3), 1.5, iron) + gate((17.45, -9.27), (18.95, -8.42), 1.5, iron) + lane((19.2, -8.3), (24.6, -5.2), "pales", "#5a463c", "#bdb5a8", None, 1.55, 6.4, "#8a8279", wide=.45)
    put("439564921", "Biały dom z daszkiem jak dziób nad loggią, ul. Obrońców Westerplatte 18", "a white house under brown-red metal tiles whose front carries a pointed roof thrust out like a prow over a loggia, which stands on a bay with slanted sides; brown windows, a dark foot, two brick chimneys, a small gabled porch on posts at the right end; an iron gate in a flat arch, drawn level, and a board fence. The left end and the back are guessed.",
        [22.9907526, 53.8352827], 10.7, 11.0, colors(chalk, tile, brown, base, chimney="#7a4038"), b, cap=[2, 9, 4, 8], seen="the front and the right gable")

    white, red, seam, brick, wood, slate = "#e9eae8", "#b0504a", "#9c4540", "#a5684e", "#8a5a3a", "#5d5a58"
    F, L, R, B = wall(9.2), left(9.4), side(9.2, 9.4), back(9.2, 9.4)
    b = [body([(0, LOW), (9.2, LOW), (9.2, 5.35), (4.6, 8.75), (0, 5.35)], 0, 9.4, white)] + two_slopes(4.6, 5.35, 8.9, 5.35, 0, 9.2, -.5, 9.9, red, seam, over=.65, soffit=wood, step=.33, wide=.5) + foot((F, L, R, B), 1.6, brick, .03)
    b += lit(F, [(3.2, 1.45, 5.35, 6.65, 2), (3.13, 1.75, 2.68, 4.1, 3), (6.05, 1.5, 4.6, 6.6, 2)], WHITE) + garage(F, 2.5, 2.45, 1.45, "#c07a42", "#a5683a") + leaf(F, 6.0, .95, 1.95, 4.0, "#2f4a9a", "#e9e6de") + deck(4.95, 6.95, 4.45, 1.2, "boards", slate, "#b9b2a8") + deck(4.9, 7.4, 1.8, 1.2, "boards", slate, "#b9b2a8") + slope(4.9, 7.0, -1.3, 0, 6.75, 7.0, "#d2cdc2", over=(0, 0), thick=.05) + steps(7.4, 8.5, -3.0, -.6, 1.8, 9, "#a5583c", slate) + [slab(7.4, 8.5, -.6, 0, LOW, 1.8, brick)] + dish(4.5, -.45, 5.9, .42)
    b += lit(L, [(9.4 - 2.3, .9, .55, 1.2, 1), (9.4 - 7.6, .9, .55, 1.2, 1)], WHITE) + [on(L, 9.4 - 8.4, 9.4 - 3.6, 1.7, 4.3, "#6a6460", out=.02)] + [slab(-1.0, 0, 3.5, 8.5, 1.55, 1.72, "#a89f94")] + grid(((-.95, 8.5), (-.95, 3.5)), 0, 5.0, 1.72, .95, "boards", slate) + slope(-1.3, .0, 3.3, 8.7, 4.15, 4.6, red, axis="t", over=(0, 0), thick=.07) + lit(L, [(3.2, 1.9, 1.8, 4.0, 2)], WHITE) + lit(R, [(4.5, .85, 4.15, 4.7, 1), (4.5, .85, 2.15, 2.85, 1)], WHITE)
    b += lit(B, [(2.6, 1.4, 5.35, 6.6, 2), (6.4, 1.4, 5.35, 6.6, 2), (2.6, 1.6, 2.7, 4.1, 2), (6.4, 1.6, 2.7, 4.1, 2)], WHITE) + stack(4.8, 4.0, 8.4, 9.8, "#a04c3c", .9, .6) + stack(8.0, 7.6, 5.8, 7.2, "#a04c3c", .5, .4) + lane((-2.4, -5.8), (9.8, -5.8), "slats", slate, None, None, 1.35, 2.7) + [slab(t - .22, t + .22, -6.0, -5.6, 0, 1.5, "#bdb5a5") for t in (-2.4,)]
    b += cypress(-1.4, -4.2, 3.2, 4.8, ("#7a8f6a", "#879b74", "#6d8260")) + cypress(7.0, -4.2, 1.8, 3.6) + clump(4.4, -2.8, 1.7, 1.5, "#a8b06a", "#b8c078") + cypress(9.3, -4.0, 1.4, 4.4, ("#5d7a3c", "#6d8a48", "#52703a"))
    put("440236442", "Biały dom z niebieskimi drzwiami nad garażem, ul. Obrońców Westerplatte 39", "a gabled house freshly rendered white on a brick-red foot, under red sheet: a basement garage with an orange door, a royal-blue front door on a landing of grey level boards, a balcony of the same boards above it and a satellite dish; at the left side a long low balcony under a red awning; a grey slatted fence. The back is guessed.",
        [23.0032974, 53.8357764], 9.2, 9.4, colors(white, red, WHITE, brick, door="#2f4a9a", chimney="#a04c3c"), b, cap=[2, 7, 2, 8], seen="the front and both sides")

    sand, tile, wave, brown, foot_, shade = "#dccfb0", "#8a5a54", "#784c47", "#7a5040", "#a8735c", "#7a9a48"
    F, G, L, R, B = wall(6.6), wall(2.4, 2.5, 6.6), left(10.8), ((9.0, 2.5), (9.0, 10.8)), back(9.0, 10.8)
    b = [slab(0, 6.6, 0, 6.0, LOW, 4.9, sand), body([(0, 4.8), (6.6, 4.8), (6.6, 5.1), (3.3, 8.2), (0, 5.1)], 0, 6.2, sand), across(0, 9.0, [(2.5, LOW), (10.8, LOW), (10.8, 5.2), (6.4, 8.95), (2.5, 5.3)], sand)]
    b += slope(-.6, 9.6, 1.8, 6.4, 4.75, 9.1, tile, wave, over=(0, 0), thick=.14, step=.35) + slope(-.6, 9.6, 6.4, 11.5, 9.1, 4.75, tile, wave, over=(0, 0), thick=.14, step=.35) + two_slopes(3.3, 5.1, 8.35, 5.1, 0, 6.6, -.6, 6.2, tile, wave, over=.65, step=.35, soffit=brown, wide=.6)
    b += lit(F, [(3.3, 1.6, 5.3, 6.4, 2), (2.18, 1.7, 2.9, 4.0, 2)], WHITE) + [on(F, 2.55, 4.05, 5.35, 6.35, shade, out=.1)] + garage(F, 2.6, 2.4, 1.75, "#8a6050", "#74503f") + [face(F, [(4.6, 1.75), (5.55, 1.75), (5.55, 3.4), (5.45, 3.7), (5.08, 3.92), (4.7, 3.7), (4.6, 3.4)], "#4a4038", out=.03), on(F, 4.65, 5.5, 1.75, 3.6, "#5d4438", out=.05), on(F, 5.95, 6.45, 1.75, 3.6, "#4a4038", out=.03)] + steps(4.5, 5.7, -2.6, 0, 1.75, 9, "#9a7a6a", None)
    b += lit(G, [(1.2, .6, 2.95, 4.0, 1)], WHITE) + lit(L, [(10.8 - 6.8, 1.4, 4.8, 5.9, 2), (10.8 - 3.1, 1.1, 4.8, 5.9, 1), (10.8 - 6.75, 1.4, 2.0, 3.4, 2), (10.8 - 2.8, 1.4, 2.0, 3.35, 2), (10.8 - 6.8, 1.1, .1, .6, 1), (10.8 - 2.8, 1.1, .1, .6, 1)], WHITE) + lit(R, [(4.0, 1.4, 5.4, 6.7, 2), (3.0, 1.4, 2.9, 4.1, 2)], WHITE) + lit(B, [(2.2, 1.4, 2.8, 4.1, 2), (6.2, 1.4, 2.8, 4.1, 2)], WHITE) + foot((G, F, L, R), .75, foot_, .02)
    b += stack(3.6, 5.4, 8.4, 10.1, "#a85a44", .8, .6) + stack(8.6, 6.4, 8.8, 9.9, "#a85a44", .6, .5) + [q for t in (5.9, 7.4) for q in slope(t, t + .9, 3.4, 4.5, 4.75 + .945 * 1.6 + .04, 4.75 + .945 * 2.7 + .04, "#9aa8b0", over=(0, 0), thick=.18)] + dish(-.6, -1.4, 1.6, .55, color="#efefec")
    b += lane((-2.8, -5.4), (9.2, -5.4), "pales", "#5a4038", None, None, 1.4, 2.4) + cypress(10.6, -.8, 2.9, 5.0, ("#6d8a3c", "#7a9646", "#5f7a34")) + clump(9.0, -2.8, 2.4, 1.9, "#4f6a38", "#5d7a42") + clump(1.0, -2.2, 1.7, 1.4, "#7a4a40", "#8a5a4a") + clump(4.0, -3.2, 2.4, 2.6, "#c9b88a", "#8a9a5a") + [q for k in range(4) for q in clump(5.6 + 1.0 * k, -3.6, 1.2, .8, "#d8b84a", "#8a9a48")]
    put("440236869", "Kremowy dom z wejściem w łuku, ul. Obrońców Westerplatte 41", "a cream house under old-rose metal tiles, one gable to the street and a wing across it: the front door lies in the shade of a round arch up a flight of steps, a green blind closes the attic window, two skylights, two brick chimneys; a brown pale fence, a rounded golden cypress and flowering shrubs. The right end and the back are guessed.",
        [23.0035563, 53.8357768], 9.0, 10.8, colors(sand, tile, WHITE, foot_, chimney="#a85a44"), b, cap=[2, 6, 3, 9], seen="the front and the left side")

    straw, joint, tile, wave, brown, base = "#c9a870", "#ad8c58", "#4a4a4e", "#3b3b3f", "#5a3a2c", "#8a7558"
    F, W, L, B = ((2.6, .4), (8.4, .4)), ((0, 3.0), (2.4, 3.0)), ((0, 10.0), (0, 3.0)), back(8.5, 14.5, 3.6)
    b = [slab(2.5, 8.5, .4, 14.5, LOW, 3.0, straw), body([(2.5, 2.9), (8.5, 2.9), (8.5, 4.4), (7.0, 5.9), (4.1, 5.9), (2.5, 4.3)], .4, 9.5, straw), slab(0, 4.0, 3.0, 10.4, LOW, 3.0, straw), across(0, 4.0, [(3.0, 2.9), (10.4, 2.9), (10.4, 3.4), (8.6, 5.6), (5.0, 5.6), (3.0, 3.4)], straw)]
    b += [tent([(-.6, 4.6), (5.6, 4.6), (5.6, 8.9), (-.6, 8.9)], [(1.2, 6.8), (5.5, 6.8)], 5.35, 7.6, tile, under=brown)] + slope(-.6, 5.6, 2.3, 4.65, 2.75, 5.45, tile, wave, over=(0, 0), thick=.14, step=.35) + slope(-.6, 4.0, 8.85, 11.1, 5.45, 2.75, tile, wave, over=(0, 0), thick=.14, step=.35)
    b += [tent([(3.55, -.35), (7.65, -.35), (7.65, 12.0), (3.55, 12.0)], [(5.6, 1.5), (5.6, 11.8)], 5.75, 7.75, tile, under=brown)] + slope(1.9, 3.6, -.35, 9.5, 3.7, 5.85, tile, wave, axis="t", over=(0, 0), thick=.14, step=.35) + slope(7.6, 9.2, -.35, 15.0, 5.85, 3.75, tile, wave, axis="t", over=(0, 0), thick=.14, step=.35) + slope(3.4, 6.2, 9.4, 15.0, 4.2, 6.35, tile, wave, axis="t", over=(0, 0), thick=.14, step=.35) + slope(6.2, 7.7, 11.9, 15.0, 6.35, 5.75, tile, wave, axis="t", over=(0, 0), thick=.14, step=.35) + [body([(3.7, 2.9), (8.5, 2.9), (8.5, 4.3), (6.2, 6.2), (3.7, 4.3)], 9.5, 14.5, straw)]
    b += blockwork(F, .05, 5.75, .3, 4.2, joint, .15, .3, .012) + blockwork(W, .05, 2.5, .3, 2.9, joint, .15, .3, .012) + blockwork(L, .05, 6.95, .3, 3.0, joint, .15, .3, .012) + lit(F, [(1.6, 1.65, 2.62, 4.15, 2), (4.0, 1.65, 2.66, 4.15, 2), (2.8, 2.2, .3, 1.6, 3)], brown, case="#b08a54", wide=.07) + lit(W, [(1.3, 1.2, 1.0, 2.5, 2)], brown)
    b += [on(L, 1.8, 5.4, 3.0, 5.4, "#6a5040", out=.02)] + leaf(L, 3.6, 1.8, 3.2, 5.2, "#6d7a80", brown) + [slab(-1.2, 0, 4.4, 8.6, 2.95, 3.12, "#b9a888")] + grid(((-1.15, 8.6), (-1.15, 4.4)), 0, 4.2, 3.12, .95, "iron", "#2f2c2c") + stack(4.1, 6.9, 7.0, 9.1, "#c9a45c", 1.0, .7, pattern="brick") + slope(2.4, 3.3, 3.1, 4.3, 3.7, 5.08, "#b5c2ca", over=(0, 0), thick=.19) + lit(B, [(2.4, 1.6, 1.2, 2.6, 2), (2.4, 1.2, 3.6, 4.8, 2)], brown) + lit(side(8.5, 14.5), [(3.4, 1.4, 1.2, 2.6, 2), (7.6, 1.4, 1.2, 2.6, 2), (11.6, 1.4, 1.2, 2.6, 2)], brown)
    b += [q for k in range(9) for q in clump(-3.6 + 1.6 * k, -3.6 - .3 * (k % 2), 1.9, 1.9 + .3 * (k % 3), "#5d7f3c", "#6d8f48")] + lane((-4.0, -5.4), (10.6, -5.4), "pales", "#5a463c", None, None, 1.1, 2.4)
    put("237779726", "Dom z żółtej cegły pod ciętymi szczytami, ul. Obrońców Westerplatte 24", "a house of straw-yellow brick under black glossy tiles that hug it on all sides: every gable has its peak cut to a small hip, and the street one shows two brown windows side by side; a broad brick chimney; a balcony at the left end under the roof. A wild hedge hides the ground floor. The roof is put together from the height survey, the rear parts and the ground floor are guessed.",
        [22.9963364, 53.8350631], 8.5, 14.6, colors(straw, tile, brown, base, chimney="#c9a45c"), b, cap=[4, 8, 4, 9], seen="the upper part of the front and the left end")

    put = writer(street, "ulica Zawilcowa and ulica Obrońców Westerplatte", "2024-09")
    snow, grey, tile, wave, brown, brick = "#eeeeea", "#c9c6bf", "#8a4a42", "#763d37", "#6a4236", "#9a5646"
    F, W, B, R, L = wall(10.6), wall(5.0, 1.7), back(10.6, 10.0), side(10.6, 10.0), ((0, 10.0), (0, 1.7))
    b = [body([(0, LOW), (10.6, LOW), (10.6, 6.5), (5.5, 10.15), (0, 6.0)], 1.7, 10.0, snow), body([(5.0, LOW), (10.6, LOW), (10.6, 6.5), (5.5, 10.15), (5.0, 9.8)], 0, 1.8, snow)] + two_slopes(5.5, 6.0, 10.3, 6.5, 0, 10.6, -.6, 10.6, tile, wave, over=.75, soffit=brown, step=.36, wide=.6) + [on(B, 0, 10.6, 0, 6.0, grey, out=.012), pitch(-.7, 5.4, 5.5, 10.2, 0, 1.7, "#8a6a58", .05)]
    b += lit(F, [(6.5, 1.1, 6.28, 7.48, 2), (6.6, 1.15, 3.63, 4.98, 2), (8.8, 1.4, 3.64, 5.0, 2)], WHITE) + lit(F, [(6.75, 1.1, 1.2, 1.89, 2), (8.8, 1.3, 1.2, 1.89, 2)], WHITE, case=brick, wide=.12) + lit(W, [(2.5, 2.4, 2.75, 4.9, 3), (2.9, 1.25, 5.5, 7.5, 1)], "#8a4a3a")
    b += [slab(0, 5.0, -.4, 1.75, y - .18, y, "#b9b2a8") for y in (5.3, 2.55)] + [q for y in (5.3, 2.55) for q in grid(((0, -.35), (5.0, -.35)), 0, 5.0, y, 1.0, "boards", "#7a5a4c") + grid(((.05, 1.7), (.05, -.35)), 0, 2.05, y, 1.0, "boards", "#7a5a4c")] + dish(5.25, -.5, 4.3, .42) + [q for t, w, y in ((1.2, 2.0, 1.4), (2.6, 2.2, 1.6), (4.0, 1.8, 1.4)) for q in clump(t, -.7, w, 1.5, "#6d9444", "#82a850", y)] + clump(2.2, -1.8, 4.2, 1.6, "#5d7f3c", "#6d8f48")
    b += [slab(1.0, 10.4, -3.6, -2.5, 0, 1.0, "#b08a62")] + [on(((.8, -3.62), (10.5, -3.62)), .32 * k, .32 * k + .26, .05 + .24 * j, .24 + .24 * j, ("#c9a274", "#b88c5e", "#d6b488", "#a87c52")[(k * 3 + j * 5) % 4], out=.04) for k in range(30) for j in range(4)]
    b += lit(B, [(2.06, .75, 5.9, 7.1, 1), (2.02, .9, 3.15, 4.45, 1), (5.6, 1.5, 3.1, 4.5, 2), (8.4, 1.2, 3.1, 4.5, 2)], WHITE) + [slab(6.7, 10.6, 10.0, 11.5, 1.95, 2.12, "#a89c90")] + grid(back(10.6, 11.45, 6.7), 0, 3.9, 2.12, .95, "boards", "#7a3f36") + grid(((10.55, 10.0), (10.55, 11.45)), 0, 1.45, 2.12, .95, "boards", "#7a3f36") + [q for s in (.0, 1.3, 2.6, 3.7) for q in (on(back(10.6, 11.45, 6.7), s, s + .22, 0, 1.95, brick, out=.03, near=-.2, pattern="brick"),)] + [on(back(10.6, 11.45, 6.7), .22, 3.7, 1.5, 1.95, grey, out=.02, near=-.15)] + [q for s in (.76, 2.06, 3.25) for q in (face(back(10.6, 11.4, 6.7), [(s - .54, 0), (s + .54, 0), (s + .54, 1.15), (s + .4, 1.42), (s, 1.6), (s - .4, 1.42), (s - .54, 1.15)], "#4a423e", out=.03),)] + [on(B, 0, 10.6, 0, .9, brick, out=.03)]
    b += lit(R, [(5.0, 1.4, 3.6, 5.0, 2)], WHITE) + lit(L, [(4.0, 1.4, 3.4, 4.8, 2)], WHITE) + stack(6.6, 4.2, 9.2, 11.2, "#9a7a6a", .8, .6) + spruce(5.6, 14.6, 5.4, 10.6, "#6d8a92") + lane((11.6, 17.8), (-1.6, 17.8), "pales", "#5a463c", "#b9b0a4", ("#b9b0a4", .2), 1.45, 3.0, wide=.35) + lane((-2.4, -9.6), (8.8, -9.6), "pales", "#a84a34", "#b05a42", ("#b05a42", .25), 1.4, 3.0, wide=.45)
    put("237779510", "Dom z loggiami od ogrodu i arkadą od ulicy, ul. Zawilcowa 2", "a tall gabled house with two fronts: to Zawilcowa white, one half set back for two loggias with brown boards and a vine, the other flush with small windows in brick frames, a long stack of split logs before it; to Obrońców Westerplatte grey roughcast behind a great blue spruce, with a brown balcony on three round arches. Both sides are guessed.",
        [22.9957663, 53.8348966], 10.6, 10.1, colors(snow, tile, WHITE, "#a89c90"), b, cap=[3, 8, 3, 9], seen="both gables")

    put = writer(street, "ulica Zawilcowa, ulica Sasankowa and ulica Obrońców Westerplatte", "2024-09")
    green, deep, red, seam, patch, iron = "#9aa585", "#838c6d", "#a85f50", "#955245", "#e4e6e2", "#5d5248"
    F, W, L, L2, R, B = wall(6.7, 0, 1.1), wall(2.6, 1.8, 7.8), ((0, 10.9), (0, 5.1)), ((1.1, 5.1), (1.1, 0)), ((10.4, 1.8), (10.4, 10.9)), back(10.4, 10.9)
    b = [across(1.1, 10.4, [(1.8, LOW), (10.9, LOW), (10.9, 8.2), (5.5, 10.5), (1.8, 7.7)], green), slab(1.1, 7.8, 0, 2.0, LOW, 6.3, green), across(1.1, 7.8, [(0, 6.2), (2.0, 6.2), (2.0, 7.7), (0, 6.3)], green), across(0, 1.2, [(5.1, LOW), (10.9, LOW), (10.9, 8.2), (5.5, 10.5), (5.1, 10.2)], green), across(1.1, 10.4, [(1.8, 7.6), (5.5, 7.6), (5.5, 10.5), (1.8, 7.7)], green)]
    b += slope(-.5, 7.9, -.8, 5.5, 5.8, 10.65, red, seam, over=(0, 0), thick=.12, step=.33) + slope(7.9, 11.0, 1.1, 5.5, 7.25, 10.65, red, seam, over=(0, 0), thick=.12, step=.33) + slope(-.5, 11.0, 5.5, 11.7, 10.65, 7.85, red, seam, over=(0, 0), thick=.12, step=.33) + slope(9.7, 11.0, 2.3, 5.5, 8.2, 10.68, "#cfcac2", over=(0, 0), thick=.14)
    b += [slab(1.0, 10.6, -1.0, 0, 2.05, 2.22, patch), slab(7.8, 10.6, -1.0, 1.8, 2.05, 2.22, patch)] + grid(((1.0, -.95), (10.55, -.95)), 0, 9.55, 2.22, .95, "iron", iron) + grid(((10.55, -.95), (10.55, 1.8)), 0, 2.75, 2.22, .95, "iron", iron) + lit(F, [(2.3, 1.5, .5, 1.6, 2), (5.1, 1.5, .5, 1.6, 2), (5.1, 1.6, 2.9, 4.3, 2)], WHITE) + leaf(F, .6, .85, 2.25, 4.2, "#6d5a48", WHITE) + lit(W, [(1.3, .85, 5.2, 6.6, 1)], "#5a3a30") + leaf(W, 1.4, .95, 2.25, 4.2, "#6d5a48", WHITE) + [on(W, .1, 2.5, 0, 2.0, patch, out=.03)]
    b += lit(L, [(10.9 - 9.0, 1.45, 3.05, 4.55, 2), (10.9 - 7.2, .85, 8.45, 9.25, 1)], WHITE) + lit(L2, [(5.1 - 3.9, .7, 5.6, 6.95, 1)], WHITE) + lit(R, [(3.3, 1.2, 5.3, 6.5, 2), (3.3, 1.2, 2.6, 4.0, 2), (4.1, .8, 8.4, 9.2, 1)], WHITE) + lit(B, [(s, .75 if s != 7.25 else .85, 4.85 if s == 7.25 else 5.72, 7.06, 1) for s in (1.1, 2.25, 4.02, 7.25, 8.27, 9.31)], WHITE) + lit(B, [(2.4, 1.5, 2.6, 4.0, 2), (7.8, 1.5, 2.6, 4.0, 2)], WHITE) + [slab(0, 10.6, 10.9, 12.1, 4.65, 4.83, "#b9b2a4")] + grid(back(10.6, 12.05), 0, 10.6, 4.83, .95, "iron", "#3f3a34")
    b += stack(1.5, 3.4, 8.8, 11.9, "#b5a594", 1.0, .7) + stack(7.1, 9.8, 8.0, 11.2, "#8a7a6a", .9, .6) + pipes([(-.45, 11.4), (10.9, 11.4)], 7.6, iron) + thujas((10.4, 15.2), (-1.6, 15.2), 10, 1.5, 4.4, ("#4a5a34", "#55683c", "#40502e")) + lane((11.6, 17.4), (-2.4, 17.4), "iron", iron, "#c9c4ba", ("#a89f94", .25), 1.35, 4.0, wide=.45) + lane((-6.0, -14.4), (11.0, -14.4), "pales", "#9a8a78", None, None, 1.3, 2.4)
    put("237779524", "Zielony dom z długim balkonem, ul. Zawilcowa 4", "a tall green house whose red sheet roof falls low over a projecting front with an iron-railed balcony all along it; the lower right part still bare white insulation, a pale strip of sheet at the verge; to Obrońców Westerplatte the whole upper floor opens with six tall windows onto another balcony as long as the house, above a hedge of old thujas. Sasankowa side seen in June 2019.",
        [22.9953518, 53.8348717], 10.5, 10.9, colors(green, red, WHITE, deep, chimney="#b5a594"), b, cap=[3, 8, 3, 9], seen="all four sides")

    put = writer(street, "ulica Obrońców Westerplatte and ulica Sasankowa", "2024-09")
    ochre, burnt, slate, wave, brown, iron = "#d3a377", "#b57c54", "#46535c", "#38434b", "#6a4636", "#3a3634"
    F, L, R, B = wall(9.5), left(10.2), side(9.5, 10.2), back(9.5, 10.2)
    b = [body([(0, LOW), (9.5, LOW), (9.5, 6.4), (4.8, 10.2), (0, 6.4)], 0, 10.2, ochre)] + two_slopes(4.8, 6.4, 10.35, 6.4, 0, 9.5, -1.0, 11.2, slate, wave, over=.75, soffit="#4a3a34", step=.35, wide=1.0) + foot((F, L, R, B), 2.7, burnt, .02) + [pitch(-.7, 5.75, 4.8, 10.25, 10.2, 11.15, "#5a4a42", .05), pitch(4.8, 10.25, 10.2, 5.75, 10.2, 11.15, "#5a4a42", .05)]
    b += lit(F, [(5.7, 2.5, 3.0, 5.5, 4), (3.2, 1.3, 4.0, 5.4, 2), (4.8, 1.4, 7.0, 8.3, 2), (5.6, 1.6, 1.0, 2.2, 2)], brown) + deck(3.8, 8.5, 2.85, 1.1, "iron", iron, "#a89a8a") + slope(3.7, 8.5, -1.3, 0, 5.75, 6.3, "#4a4a4c", over=(0, 0), thick=.06) + [slab(9.35, 9.45, -.1, 0, 0, 6.2, iron)]
    b += lit(R, [(3.7, .75, 3.73, 5.2, 1), (2.56, .55, 1.1, 2.45, 1), (5.0, .55, 1.1, 2.45, 1)], brown) + lit(B, [(4.86, .75, 7.0, 7.7, 1), (1.95, .7, 3.7, 5.1, 1), (6.2, 2.0, 3.0, 5.2, 3), (3.0, 1.0, .3, 2.3, 1)], brown) + lit(L, [(5.0, 1.3, 3.7, 5.1, 2)], brown) + stack(6.6, 5.2, 8.9, 10.9, "#a05a48", .8, .6) + [q for d in (3.1, 5.6) for q in slope(7.0, 8.1, d, d + .8, 8.57 + .02, 7.68 + .02, "#a8b4bc", axis="t", over=(0, 0), thick=.18)]
    b += tree(3.4, -8.4, 7.0, 1.8, 8.6, ("#5a7a3a", "#688844", "#4d6a32")) + [q for t in (6.4, 8.6) for q in cypress(t, -5.4, 1.7, 2.6, ("#5d7a3c", "#6d8a48", "#52703a"))] + thujas((9.4, -3.0), (14.0, -3.0), 5, 1.0, 2.3) + net((9.2, -7.2), (15.4, -7.2), "#3a3a38", high=1.4) + lane((-2.0, -7.2), (6.0, -7.2), "iron", iron, None, None, 1.3, 2.7)
    put("439564729", "Dom w dwóch odcieniach ochry pod granatowym dachem, ul. Obrońców Westerplatte", "a gabled house, burnt ochre below and light above, under slate-blue metal tiles that run far out over both gables; from the street an apple tree leaves only the balcony with its awning and four-light window in view, from Sasankowa a blank corner with a few brown windows and a glasshouse in the garden (June 2019). Openings behind the trees are guessed.",
        [22.9938543, 53.8350530], 9.5, 10.2, colors(ochre, slate, brown, burnt, chimney="#a05a48"), b, cap=[2, 7, 2, 8], seen="the right half of the front, the right side and part of the back")

    put = writer(street, "ulica Sasankowa", "2019-06")
    pane, bar = "#b5c4bc", "#5d7a68"
    F, L, R, B = wall(4.3), left(4.8), side(4.3, 4.8), back(4.3, 4.8)
    b = [slab(0, 4.3, 0, 4.8, LOW, 1.9, "#a9b8ae"), body([(0, 1.85), (4.3, 1.85), (2.15, 3.4)], .02, 4.78, "#a9b8ae")] + slope(-.1, 2.15, -.1, 4.9, 1.9, 3.45, pane, bar, axis="t", over=(0, 0), thick=.05, step=.6) + slope(2.15, 4.4, -.1, 4.9, 3.45, 1.9, pane, bar, axis="t", over=(0, 0), thick=.05, step=.6) + [on(q, n * k / 6, n * k / 6 + .05, .1, 1.9, bar, out=.02) for q, n in ((F, 4.25), (L, 4.75), (R, 4.75), (B, 4.25)) for k in range(7)] + [on(q, 0, n, .0, .3, "#8a8a80", out=.03) for q, n in ((F, 4.3), (L, 4.8), (R, 4.8), (B, 4.3))]
    put("gugik-762690-670761", "Szklarnia w ogrodzie przy ul. Sasankowej", "a small gabled glasshouse of panes in green iron bars behind a brown pale fence, among fruit trees.",
        [22.9939187, 53.8349397], 4.3, 4.8, colors("#a9b8ae", pane, bar, "#8a8a80"), b, cap=[1, 3, 1, 4], seen="the end and the long side towards the street")
    put = writer(street, "ulica Obrońców Westerplatte", "2024-09")
    white, eternit, wave, brown, dark = "#eceae5", "#8f8b86", "#7d7974", "#6d4a3a", "#4a423e"
    F, V, R, L, B = wall(7.2, 2.5), wall(5.9, .1, .7), ((7.2, 2.5), (7.2, 11.0)), ((0, 8.8), (0, 2.5)), back(7.2, 11.0, 1.8)
    b = [across(1.8, 7.2, [(2.5, LOW), (11.0, LOW), (11.0, 3.6), (5.6, 6.4), (2.5, 3.0)], white), across(0, 1.9, [(2.5, LOW), (8.8, LOW), (8.8, 4.7), (5.6, 6.4), (2.5, 3.0)], white)] + slope(-.35, 7.55, 2.05, 5.6, 2.6, 6.5, eternit, wave, over=(0, 0), thick=.09, step=.3) + slope(1.6, 7.55, 5.6, 11.4, 6.5, 3.5, eternit, wave, over=(0, 0), thick=.09, step=.3) + slope(-.35, 1.6, 5.6, 9.2, 6.5, 4.64, eternit, wave, over=(0, 0), thick=.09, step=.3)
    b += [slab(.7, 6.6, .1, 2.6, LOW, .9, white), slab(.75, 6.55, .15, 2.5, .9, 2.45, "#5d666a")] + slope(.4, 6.9, -.2, 2.6, 2.5, 2.98, dark, over=(0, 0), thick=.08) + [on(V, s, s + .09, .9, 2.45, WHITE, out=.05) for s in [.0 + .725 * k for k in range(9)]] + [on(V, 0, 5.9, y, y + .08, WHITE, out=.05) for y in (.9, 1.85, 2.38)] + [on(q, s, s + .08, .9, 2.45, WHITE, out=.05) for q in (((.7, 2.5), (.7, .1)), ((6.6, .1), (6.6, 2.5))) for s in (0, .8, 1.6, 2.32)]
    b += lit(R, [(1.2, .95, 1.9, 3.1, 1), (3.85, 1.0, 1.9, 3.2, 1), (2.9, .75, 4.2, 4.9, 1)], brown) + leaf(R, 6.6, .9, .1, 2.1, brown) + lit(L, [(3.6, 1.0, 1.4, 2.7, 2)], brown) + lit(B, [(2.7, 1.1, 1.3, 2.5, 2)], brown) + stack(4.0, 5.6, 6.0, 7.3, "#5a4a44", .6, .5) + [slab(7.2, 9.6, 8.6, 10.8, LOW, 1.9, "#d9d4ca"), slab(7.1, 9.7, 8.5, 10.9, 1.9, 2.02, "#8a8a86")]
    b += [q for t, w, h, c in ((1.8, 2.6, 2.6, "#5d7a3c"), (4.0, 2.6, 2.4, "#6d8a40"), (6.2, 2.8, 2.7, "#d2c04a"), (8.4, 2.0, 2.8, "#6d8a40")) for q in clump(t, -2.6, w, h, c, "#8a9a48")] + net((-1.4, -4.8), (8.6, -4.8), "#8a4a3c", high=1.2) + gate((8.9, -4.8), (12.4, -4.8), 1.2, "#8a4a3c")
    put("440236243", "Biały domek z oszkloną werandą, ul. Obrońców Westerplatte 47", "a small cottage with a steep front slope and a long rear one, roofed in grey corrugated sheets: white gables with brown windows, a glazed veranda the width of the front under a dark lean-to roof, half hidden by shrubs, one of them golden. The panes of the veranda and the garden side are guessed.",
        [23.0045716, 53.8357428], 7.2, 11.0, colors(white, eternit, brown, "#a59f96", chimney="#5a4a44"), b, cap=[2, 5, 4, 8], seen="the front over the shrubs and the right gable")

    grey, streak, tin, white, iron, base = "#a5a49f", "#8f8e8a", "#c4bcae", WHITE, "#4a4644", "#7a4a40"
    F, W, R, L, B = wall(4.1, 0, 5.0), wall(5.0, 1.4), side(9.1, 9.4), ((0, 9.4), (0, 1.4)), back(9.1, 9.4)
    b = [slab(0, 9.1, 1.4, 9.4, LOW, 6.7, grey), slab(5.0, 9.1, 0, 1.5, LOW, 3.2, grey), tent([(-.6, .8), (9.7, .8), (9.7, 10.0), (-.6, 10.0)], [(4.2, 5.4), (4.9, 5.4)], 6.6, 9.0, tin, under="#8a8076"), on(((5.0, 1.4), (9.1, 1.4)), 0, .25, 3.2, 6.6, streak, out=.02)] + foot((F, W, R, L), .75, base)
    b += lit(F, [(2.3, 1.76, 1.2, 2.55, 2)], white, case="#c9c4b8", wide=.1) + leaf(((5.0, 1.4), (9.1, 1.4)), 2.2, .8, 3.3, 5.55, "#6d7a80", white) + lit(((5.0, 1.4), (9.1, 1.4)), [(1.1, 1.3, 4.1, 5.55, 2)], white) + lit(W, [(2.4, 1.7, 4.1, 5.55, 2), (2.4, 1.7, 1.2, 2.55, 2)], white)
    b += [slab(4.9, 9.3, -.15, 1.4, 3.15, 3.3, streak)] + grid(((4.95, -.1), (9.25, -.1)), 0, 4.3, 3.3, .95, "iron", iron) + grid(((4.98, 1.4), (4.98, -.1)), 0, 1.5, 3.3, .95, "iron", iron) + grid(((9.22, -.1), (9.22, 1.4)), 0, 1.5, 3.3, .95, "iron", iron) + slope(9.1, 11.6, 3.0, 5.0, 2.9, 2.0, "#c9ccc8", axis="t", over=(0, 0), thick=.06) + leaf(R, 4.0, .95, 1.0, 2.9, "#5a4a40") + steps(9.2, 10.6, 1.4, 3.4, 1.0, 6, "#8f8a84", iron) + [slab(9.1, 10.6, 3.4, 4.8, LOW, 1.0, "#8f8a84")]
    b += lit(R, [(6.6, 1.2, 4.1, 5.5, 2)], white) + lit(L, [(4.0, 1.3, 4.1, 5.5, 2)], white) + lit(B, [(2.4, 1.6, 4.1, 5.5, 2), (6.6, 1.6, 4.1, 5.5, 2), (2.4, 1.6, 1.2, 2.6, 2), (6.6, 1.6, 1.2, 2.6, 2)], white) + stack(3.2, 5.3, 8.6, 10.2, "#8a5a48", .8, .6)
    b += [slab(12.0, 16.0, 6.0, 8.0, LOW, 1.5, "#6a5648")] + slope(11.7, 16.3, 5.6, 8.3, 1.55, 2.0, "#7a9a80", over=(0, 0), thick=.07) + [on(((12.0, 6.0), (16.0, 6.0)), .22 * k, .22 * k + .18, .1 + .2 * j, .28 + .2 * j, ("#a8845c", "#8f6c48", "#bd9a70")[(k + 2 * j) % 3], out=.03) for k in range(18) for j in range(7)]
    b += cypress(-.6, -3.6, 2.6, 7.4, ("#5a6a40", "#6a6a44", "#4f5f38")) + net((4.8, -4.6), (14.0, -4.6), "#6d7a68", high=1.2)
    put("237779774", "Szary dom z balkonem na narożniku, ul. Obrońców Westerplatte 26", "a cube of two storeys in bare grey render, weathered into streaks, under a pale hipped roof: its right part stands forward on the ground floor and carries a balcony with bent iron rails; an awning over the side door, a long low store of firewood in the garden. A pine and a thuja hide the left half, which is guessed.",
        [22.9961302, 53.8350321], 9.1, 9.4, colors(grey, tin, white, base), b, cap=[2, 7, 3, 8], seen="the right half of the front")


DATES.update({
    "440050032": (1965, 1985, "low flat-roofed workshop beside a house"),
    "440050141": (1995, 2012, "commercial wing added to a house"),
    "440050124": (1978, 1995, "large hall of a works, clad in white sheet"),
    "440049935": (1970, 1990, "tall narrow garage"),
    "440522079": (2005, 2018, "canopy of a petrol station"),
    "1223695368": (2012, 2022, "bungalow under a green sheet roof"),
    "bdot-1fdcc428-ab4d-24ad-e053-ca2ba8c0e5de": (1945, 1960, "low house with timber gables under new metal tiles"),
    "694993485": (2016, 2020, "roadside restaurant with an open timber roof frame"),
    "1107489863": (1965, 1985, "low house with a broad dormer and a front extension"),
    "268867031": (1998, 2012, "small office pavilion under a pyramid roof"),
})


def works(street):
    """Halls, workshops and houses of Słowackiego and the outer end of Wojska Polskiego."""
    put = writer(street, "ulica Juliusza Słowackiego", "2024-08")
    tan, umber, frame, tar = "#a88468", "#6a4a3c", WHITE, "#5d5754"
    F, R, B, L = wall(8.5), ((6.2, 4.0), (6.2, 17.7)), back(6.2, 17.7), left(17.7)
    b = [slab(0, 6.2, 0, 17.7, LOW, 4.5, tan), slab(6.1, 8.5, 0, 4.0, LOW, 3.0, tan), slab(6.0, 8.7, -.3, 4.2, 3.0, 3.18, umber)] + slope(-.25, 6.45, -.3, 18.0, 4.95, 4.55, tar, axis="t", over=(0, 0), thick=.14) + [on(q, 0, n, 3.85, 4.5, umber, out=.03) for q, n in ((F, 6.2), (R, 13.7), (L, 17.7))] + [on(q, 0, n, 0, .5, umber, out=.03) for q, n in ((F, 8.5), (R, 13.7), (L, 17.7))]
    b += lit(F, [(4.2, 2.0, 1.4, 2.8, 3), (1.6, 1.4, 1.4, 2.8, 2), (7.4, 1.2, 1.2, 2.5, 2)], frame, case=umber, wide=.09) + lit(((8.5, 0), (8.5, 4.0)), [(1.2, 1.1, 1.2, 2.5, 2)], frame, case=umber, wide=.09) + leaf(((8.5, 0), (8.5, 4.0)), 3.0, .9, .1, 2.2, "#4a3a34") + lit(R, [(2.2, 1.6, 1.2, 2.7, 3), (4.8, 1.6, 1.2, 2.7, 3), (7.4, 1.6, 1.2, 2.7, 3), (10.0, 1.6, 1.2, 2.7, 3), (12.4, 1.6, 1.2, 2.7, 3)], frame, case=umber, wide=.09)
    b += lit(L, [(5.0, 1.6, 1.2, 2.7, 3), (11.0, 1.6, 1.2, 2.7, 3)], frame) + leaf(B, 3.0, 1.0, .1, 2.2, "#4a3a34") + stack(2.6, 4.0, 4.6, 6.4, "#8a5a44", .6, .6) + lane((-3.0, -8.2), (10.0, -8.2), "iron", "#7a3a30", None, ("#9a5a44", .3), 1.2, 2.6) + clump(1.6, -5.6, 2.6, 2.4, "#5d7a3c", "#6d8a48")
    put("440050032", "Niski warsztat w głębi podwórza, ul. Juliusza Słowackiego 27", "a low flat building behind the garden of number 27: tan render between two brown bands, white windows of three lights in brown frames, an entrance wing lower still at the right. The left side and the back are guessed.",
        [22.9742105, 53.8325626], 8.5, 17.7, colors(tan, tar, frame, umber, chimney="#8a5a44"), b, cap=[2, 5, 4, 13], seen="the front, past the neighbour's corner")

    beige, zinc, seam, rust, dark = "#b3a898", "#9aa3a8", "#868f94", "#7a4a3c", "#4a3f3a"
    F, G, R, B = wall(8.1), ((8.1, 0), (9.7, 1.8)), ((9.7, 1.8), (9.7, 8.0)), back(9.7, 8.0)
    b = [prism([(0, .1), (8.1, 0), (9.7, 1.8), (9.7, 8.0), (0, 8.0)], LOW, 4.1, beige), across(0, 9.7, [(1.8, 4.0), (8.0, 4.0), (8.0, 5.4), (4.2, 8.1), (1.8, 5.9)], beige)] + slope(-.2, 10.1, 1.3, 4.2, 5.9, 8.25, zinc, seam, over=(0, 0), thick=.13, step=.35) + slope(-.2, 10.1, 4.2, 8.5, 8.25, 5.15, zinc, seam, over=(0, 0), thick=.13, step=.35) + slope(-.1, 9.9, -.7, 1.6, 4.3, 5.75, zinc, seam, over=(0, 0), thick=.13, step=.35)
    b += [face(R, [(-.3, 5.55), (2.4, 8.0), (2.4, 8.3), (-.3, 5.85)], rust, out=.42, near=.3), face(R, [(2.4, 8.0), (6.6, 5.0), (6.6, 5.3), (2.4, 8.3)], rust, out=.42, near=.3), slab(-.1, 9.9, -.78, -.68, 4.22, 4.42, rust)] + lit(R, [(1.5, 1.7, 3.9, 5.4, 2), (3.4, 2.4, .4, 2.6, 3)], WHITE, case=rust, wide=.08) + lit(F, [(6.0, 1.9, 1.3, 2.9, 3), (2.6, 2.2, .3, 2.9, 3)], WHITE, case=rust, wide=.08) + leaf(G, 1.2, 1.1, .1, 2.4, dark, WHITE, ((.15, .85, .3, .92),))
    b += stack(1.4, 3.0, 6.7, 8.9, "#8a6a50", .9, .8, pattern="brick") + lit(B, [(2.4, 1.5, 1.2, 2.6, 2), (6.8, 1.5, 1.2, 2.6, 2)], WHITE) + hedge(-3.2, 9.4, -7.6, 1.0, 0, 1.25, ("#4f7a34", "#5a8a3c", "#456c2e")) + gate((10.0, -6.4), (12.4, -3.6), 1.6, "#3a3a3a") + cypress(-2.2, -4.0, 1.3, 2.8)
    put("440050141", "Skrzydło usługowe domu przy ul. Juliusza Słowackiego", "a wing added to an older house, its steep roof of zinc-grey ribbed sheet running out low over the street front on a second, flatter slope; a brick chimney, rust-red boards along the gable, the corner of the ground floor cut off for the door. The windows under the eave stand in deep shade and are placed by eye; signs left out.",
        [22.9722740, 53.8310469], 9.7, 8.0, colors(beige, zinc, WHITE, "#8a7a68", chimney="#8a6a50"), b, cap=[2, 8, 3, 7], seen="the front and the right gable")

    white, line_, blue, grey = "#e6e9ea", "#c6cccf", "#3f74b8", "#cfd4d6"
    F, R, L, B = wall(20.4), side(20.4, 55.8), left(55.8), ((20.4, 55.7), (0, 55.7))
    b = [body([(0, LOW), (20.4, LOW), (20.4, 8.9), (10.2, 9.8), (0, 8.9)], 0, 51.5, white), slab(0, 8.2, 51.4, 55.7, LOW, 8.9, white), slab(16.7, 20.4, 51.4, 55.8, LOW, 8.9, white)] + slope(-.2, 10.2, -.2, 51.7, 9.0, 9.95, grey, axis="t", over=(0, 0), thick=.1) + slope(10.2, 20.6, -.2, 51.7, 9.95, 9.0, grey, axis="t", over=(0, 0), thick=.1) + [slab(-.1, 8.3, 51.4, 55.8, 8.9, 9.0, grey), slab(16.6, 20.5, 51.4, 55.9, 8.9, 9.0, grey)]
    b += [on(F, 1.02 * k, 1.02 * k + .04, 4.4, 8.8, line_, out=.015) for k in range(1, 20)] + [on(R, 2.0 * k, 2.0 * k + .05, 4.8, 8.8, line_, out=.015) for k in range(1, 28)] + [on(q, 0, n, 8.75, 9.0, "#b9c0c4", out=.05) for q, n in ((F, 20.4), (R, 55.8), (L, 55.7))]
    b += garage(F, 17.0, 4.2, 4.1, blue, "#2f5d9a", "#d9dde0") + leaf(F, 14.0, 1.0, .1, 2.2, blue, WHITE) + lit(F, [(13.4, 2.6, 2.6, 4.1, 3), (7.6, 2.6, 2.6, 4.1, 3), (3.4, 2.6, 2.6, 4.1, 3)], blue, glass="#6d7f8c")
    b += [q for k in range(9) for q in lit(R, [(4.0 + 5.9 * k, 3.6, 2.0, 4.2, 4)], blue, glass="#7a8c98")] + [q for k in range(9) for q in lit(L, [(4.0 + 5.9 * k, 3.6, 2.0, 4.2, 4)], blue, glass="#7a8c98")] + garage(B, 2.0, 3.0, 3.6, blue, "#2f5d9a") + pipes([(20.5, .3), (20.5, 28.0), (20.5, 55.4)], 8.8, "#aab2b6", .12)
    b += lane((9.0, -9.0), (20.6, -9.0), "iron", blue, None, ("#b9b4ac", .2), 1.7, 3.0) + net((24.8, -9.0), (24.8, 40.0), "#4f7a5a", high=1.7) + gate((21.0, -9.0), (24.6, -9.0), 1.8, blue)
    b += garage(B, 16.0, 3.6, 3.8, blue, "#2f5d9a") + lit(((16.7, 51.5), (8.2, 51.5)), [(2.2, 2.8, 2.4, 4.2, 3), (6.2, 2.8, 2.4, 4.2, 3)], blue, glass="#7a8c98") + lit(B, [(2.0, 2.4, 5.6, 7.0, 3), (16.0, 2.8, 5.6, 7.0, 3)], blue, glass="#7a8c98")
    put("440050124", "Biała hala z niebieską bramą, ul. Juliusza Słowackiego 66", "the long hall of a works: walls and shallow roof in white ribbed sheet, a cobalt sectional gate and door in the street end, a band of blue-framed windows down the right side, behind a blue iron fence. The windows of the street end left of the gate stand behind a lower block; the left side, the back and its notch follow the map and are guessed.",
        [22.9713195, 53.8287467], 20.4, 55.8, colors(white, grey, blue, "#b9bfc2", door=blue), b, cap=[4, 16, 5, 48], seen="the right half of the street end and the right side")

    chalk, red, trim = "#efece4", "#8a4438", "#c9b8a8"
    F, L, R, B = wall(5.5), left(15.0), side(5.5, 15.0), back(5.5, 15.0)
    b = [body([(0, LOW), (5.5, LOW), (5.5, 4.05), (0, 4.6)], 0, 15.0, chalk)] + slope(-.2, 5.7, -.25, 15.2, 4.65, 4.05, "#8f8a86", axis="t", over=(0, 0), thick=.13) + [face(F, [(0, 4.35), (5.5, 3.82), (5.5, 4.05), (0, 4.6)], trim, out=.05)]
    b += [on(F, 1.4, 4.2, 0, 2.3, "#7a3a30", out=.03)] + levels(F, 1.5, 4.1, .1, 2.2, (red, "#94503f", "#7f3d33"), .24, out=.05) + [on(F, 2.77, 2.83, .05, 2.2, "#5a2a24", out=.1)] + lit(F, [(2.77, 1.35, 2.9, 3.65, 2)], "#7a4a3a", case=trim, wide=.1) + lit(L, [(4.0, 1.0, 1.4, 2.4, 2), (9.0, 1.0, 1.4, 2.4, 2)], WHITE) + leaf(R, 9.0, .95, .1, 2.1, red) + lit(B, [(2.7, 1.2, 1.4, 2.4, 2)], WHITE)
    b += lane((-3.2, -13.6), (9.6, -13.6), "iron", "#dcdcd6", None, None, 1.35, 2.7) + cypress(6.8, -1.6, 1.6, 2.2) + spruce(8.2, 9.0, 4.6, 12.0, "#4a6a3c")
    b += lit(R, [(3.6, 1.0, 1.4, 2.4, 2), (12.4, 1.0, 1.4, 2.4, 2)], WHITE)
    put("440049935", "Biały garaż z czerwonymi wrotami, ul. Juliusza Słowackiego 11A", "a tall narrow garage at the end of a drive: white render, a pair of brick-red board gates with a small window over them, a roof falling gently to the right; a silver iron fence along the street. Only the front shows, the long sides are guessed.",
        [22.9733241, 53.8349607], 5.5, 15.0, colors(chalk, "#8f8a86", WHITE, trim), b, cap=[1.5, 4, 3, 12], seen="the front")

    put = writer(street, "ulica Wojska Polskiego", "2024-09")
    white, yellow, grey, dark = "#e9e9e4", "#d9b04a", "#b9bdbe", "#4a4e50"
    F = wall(16.4)
    b = [slab(0, 16.4, 0, 20.5, 4.75, 5.5, white), slab(-.05, 16.45, -.05, 20.55, 5.1, 5.24, yellow), slab(.3, 16.1, .3, 20.2, 4.68, 4.75, "#d5d8d8")] + [slab(t - .2, t + .2, d - .2, d + .2, 0, 4.7, grey) for t in (4.0, 12.4) for d in (3.0, 10.2, 17.4)]
    b += [q for t in (4.0, 12.4) for d in (5.4, 7.8, 12.6, 15.0) for q in (slab(t - .35, t + .35, d - .6, d + .6, .15, 2.1, white), slab(t - .3, t + .3, d - .62, d - .6 + 1.22, 1.1, 1.75, dark), slab(t - .36, t + .36, d - .61, d + .61, 2.1, 2.2, yellow))] + [slab(t - .7, t + .7, 2.2, 18.2, 0, .15, "#a9a8a2") for t in (4.0, 12.4)] + [slab(t - .4, t + .4, d - .06, d + .06, .4, 1.0, "#8a8f90") for t in (4.0, 12.4) for d in (1.9, 18.5)]
    put("440522079", "Zadaszenie stacji paliw, ul. Wojska Polskiego", "the canopy of a petrol station: one flat white slab with a yellow line round its edge, on two rows of three square posts, with two islands of pumps under it. The colours of the chain, its sign and price board are left out; the places of posts and pumps are estimates.",
        [22.9499693, 53.8277275], 16.4, 20.5, colors(white, grey, WHITE, grey), b, cap=[.1, .3, .1, .3], seen="the street side, from a distance")

    pale, green, seam, brown = "#e4e4de", "#4a6460", "#3f5753", "#6a4a3a"
    F, L, R, B = wall(14.2), left(11.8), side(14.2, 11.8), back(14.2, 11.8)
    b = hall(0, 14.2, 0, 11.8, 5.0, 8.4, pale, green, seam, at=5.0, eave2=4.3, over=(.5, .7), step=.4, trim=seam) + lit(F, [(.9, .95, 2.3, 3.9, 1), (2.9, 1.3, 2.5, 3.9, 2), (8.2, 1.5, 2.3, 3.9, 2), (11.6, 1.5, 2.3, 3.9, 2)], "#4a4644") + leaf(F, 5.7, 1.05, 1.2, 3.6, "#4a4644", brown) + [slab(4.6, 7.0, -1.4, 0, LOW, 1.2, "#b9b2a6")] + steps(5.0, 6.4, -3.0, -1.4, 1.2, 6, "#b9b2a6")
    b += lit(L, [(6.8, 1.2, 5.3, 6.6, 2), (6.0, 1.3, 2.4, 3.8, 2)], "#4a4644") + lit(R, [(5.0, 1.2, 5.3, 6.6, 2), (4.0, 1.3, 2.4, 3.8, 2)], "#4a4644") + lit(B, [(3.0, 1.4, 1.8, 3.2, 2), (7.0, 2.4, .9, 3.2, 3), (11.2, 1.4, 1.8, 3.2, 2)], "#4a4644") + foot((F, L, R, B), 1.0, "#a9a49a", .03) + stack(9.0, 6.0, 7.6, 9.2, "#4a4a48", .8, .6)
    b += lane((2.6, -9.0), (10.8, -9.0), "slats", "#8a4a40", None, None, 1.5, 2.4) + tree(5.6, -5.0, 3.0, 1.2, 6.2, ("#7a9048", "#8aa052", "#6d8240")) + tree(15.2, -5.8, 5.0, 1.0, 6.0, ("#5d7f3c", "#6d8f48", "#527234")) + spruce(-3.2, -6.2, 5.6, 13.0, "#4a6040")
    put("1223695368", "Biały dom pod zieloną blachą, ul. Wojska Polskiego", "a new white house under a long gabled roof of dark green metal tiles, set back behind spruces, young trees and a stretch of red-brown level boards; narrow graphite windows at the left end. The middle of the front hides behind the trees; it, the right end and the back are guessed.",
        [22.9692075, 53.8357983], 14.2, 11.8, colors(pale, green, "#4a4644", "#a9a49a", chimney="#4a4a48"), b, cap=[3, 11, 3, 9], seen="the left part of the front and the roof")

    put = writer(street, "ulica Wojska Polskiego and ulica Wilcza", "2024-09")
    board, tile, wave, cream = "#4f3634", "#6d4644", "#5d3b3a", "#d9d2c4"
    F, R, L, B = wall(8.7, 2.0), ((8.7, 2.0), (8.7, 8.3)), ((0, 8.2), (0, 2.0)), back(7.3, 10.9, 4.4)
    b = [across(0, 8.7, [(2.0, LOW), (8.3, LOW), (8.3, 3.0), (5.0, 5.75), (2.0, 3.0)], cream), slab(3.0, 6.2, 0, 2.1, LOW, 2.4, cream), slab(0, 4.4, 8.2, 13.1, LOW, 2.6, cream), slab(4.3, 7.2, 8.2, 10.9, LOW, 2.6, cream)] + slope(-.5, 9.2, 1.4, 5.0, 2.45, 5.85, tile, wave, over=(0, 0), thick=.13, step=.33) + slope(-.5, 9.2, 5.0, 8.8, 5.85, 2.55, tile, wave, over=(0, 0), thick=.13, step=.33)
    b += slope(2.6, 6.6, -.4, 2.0, 2.5, 3.1, tile, wave, over=(0, 0), thick=.12, step=.33) + slope(-.3, 4.4, 8.0, 13.4, 3.15, 2.75, tile, wave, over=(0, 0), thick=.12, step=.33) + [body([(3.2, 2.5), (7.2, 2.5), (5.4, 4.7)], 5.0, 10.9, board)] + slope(2.9, 5.4, 5.0, 11.2, 2.4, 4.8, tile, wave, axis="t", over=(0, 0), thick=.13, step=.33) + slope(5.4, 7.6, 5.0, 11.2, 4.8, 2.4, tile, wave, axis="t", over=(0, 0), thick=.13, step=.33)
    for q, n in ((R, 6.3), (L, 6.2)):
        b += [on(q, .15 + .2 * k, .33 + .2 * k, 2.95, 2.98 + min(.15 + .2 * k, n - .33 - .2 * k) * .9, ("#4f3634", "#5a3e3b", "#472f2e")[k % 3], out=.04) for k in range(int((n - .3) / .2)) if min(.15 + .2 * k, n - .33 - .2 * k) > .1] + lit(q, [(n / 2, .85, 3.7, 4.7, 1)], WHITE, case="#6d4a46", wide=.07, out=.06) + lit(q, [(n / 2 - 1.3, 1.0, 1.0, 2.2, 2), (n / 2 + 1.3, 1.0, 1.0, 2.2, 2)], WHITE)
    b += lit(F, [(1.4, 1.1, 1.0, 2.2, 2), (7.4, 1.1, 1.0, 2.2, 2)], WHITE) + leaf(wall(3.2, 0, 3.0), 1.6, .95, .1, 2.1, "#6d4a3a", WHITE) + lit(B, [(1.4, 1.1, 1.0, 2.2, 2)], WHITE) + stack(4.4, 5.0, 5.4, 6.9, "#8a5a44", .9, .6, pattern="brick") + dish(3.2, 1.8, 3.9, .36)
    b += lane((.2, -8.8), (9.6, -8.8), "iron", "#2f2d2c", None, ("#9a4a3c", .45), 1.3, 2.6) + hedge(-1.6, 10.6, 15.2, 1.1, 0, 2.1, ("#3f5f30", "#4a6c38", "#36532a")) + [slab(11.7, 12.8, 1.0, 16.2, 0, 2.05, "#3f5f30")] + [q for k in range(13) for q in clump(12.25, 1.6 + 1.2 * k, 1.5, 2.2, "#4a6c38", "#36532a")] + spruce(5.6, -2.8, 3.0, 6.4, "#6d8a88") + tree(9.4, -3.4, 4.6, 1.0, 5.0, ("#5d8a3c", "#6d9a48", "#527a34"))
    put("bdot-1fdcc428-ab4d-24ad-e053-ca2ba8c0e5de", "Niski dom z ciemnymi drewnianymi szczytami, ul. Wojska Polskiego", "a small old-fashioned house left between new blocks: a steep roof of plum-coloured metal tiles, gables of nearly black boards each with one white attic window, a brick chimney. A tall clipped hedge to Wilcza and spruces to Wojska Polskiego hide everything below the eaves, which is guessed.",
        [22.9740255, 53.8391895], 8.7, 13.2, colors(cream, tile, WHITE, "#8a8279", chimney="#8a5a44"), b, cap=[2, 6, 3, 7], seen="the roof and the right gable, from two streets")

    moss, black, wood, glassy, slat, pale = "#3f4d44", "#3a3d3c", "#7d4438", "#6d7a78", "#5d3f38", "#d9d7d0"
    F, R, L, B = wall(15.3), side(15.3, 27.9), left(27.9), back(15.3, 27.9)
    b = [slab(0, 15.3, 0, 27.9, LOW, 4.9, pale), body([(1.0, 4.8), (13.8, 4.8), (10.3, 7.1), (4.7, 7.1)], .02, 27.8, moss), slab(1.0, 13.8, -.35, 0, 2.95, 4.9, moss), slab(.95, 13.85, -.45, 0, 2.8, 2.95, "#e4e4e0")] + [face(((1.0, -.35), (13.8, -.35)), [(0, 1.95 + 2.95), (12.8, 1.95 + 2.95), (9.3, 7.1), (3.7, 7.1)], moss, out=.0, near=-.35)]
    b += [on(F, 1.1, 13.7, .5, 2.8, glassy, out=.02)] + [on(F, 1.1 + 1.575 * k, 1.18 + 1.575 * k, .1, 2.8, black, out=.06) for k in range(9)] + [on(F, 0, 1.1, 0, 4.9, slat, out=.05)] + [on(F, .1 + .2 * k, .16 + .2 * k, 0, 4.9, "#4a302a", out=.08) for k in range(5)] + levels(F, 13.7, 15.3, .1, 4.85, ("#b9ada0", "#c4b8aa", "#ada193"), .28)
    for d in [.1 + 2.3 * k for k in range(12)]:                                       # the open rafters over the flat middle of the roof
        b += [pitch(4.55, 7.0, 7.45, 9.0, d, d + .16, wood, .2), pitch(7.45, 9.0, 10.45, 7.0, d, d + .16, wood, .2)]
    b += [extrude((t, .1), (t + .12, .1), [(0, y), (25.5, y), (25.5, y + .14), (0, y + .14)], wood) for t, y in ((5.6, 7.75), (6.6, 8.45), (7.4, 8.95), (8.3, 8.4), (9.4, 7.7))]
    for q, n in ((R, 27.9), (L, 27.9)):
        b += [on(q, 0, n, 3.4, 4.9, moss, out=.03), on(q, 1.0, 9.5, .5, 3.2, glassy, out=.02)] + [on(q, 1.0 + 1.7 * k, 1.09 + 1.7 * k, .1, 3.2, black, out=.05) for k in range(6)] + levels(q, 10.2, n - .2, .1, 3.35, ("#c9b089", "#bfa57c", "#d2ba94"), .28)
    b += leaf(R, 6.9, 1.9, .1, 2.5, black, None, ((.05, .47, .06, .95), (.53, .95, .06, .95))) + leaf(B, 4.0, 1.1, .1, 2.2, "#8a8f90") + leaf(B, 9.0, 2.0, .1, 2.4, "#8a8f90")
    b += [q for t, d in ((2.4, -4.0), (7.6, -4.4), (12.8, -4.0)) for q in (slab(t - .04, t + .04, d - .04, d + .04, 0, 2.6, "#c9c9c4"), dict(rect_m=[t - .3, t + .3, d - .3, d + .3], from_m=1.0, to_m=2.7, shape="cone", color="#2f4a3a"))] + lane((-1.4, -7.0), (17.0, -7.0), "slats", "#8a5a4c", None, None, 1.15, 2.6) + hedge(-1.4, 18.0, -12.5, 1.2, 0, 1.25, ("#5a3a34", "#6d4a40", "#4f332e"))
    put("694993485", "Restauracja z ażurową więźbą na dachu, ul. Wojska Polskiego 69B", "a fast-food restaurant by the ring road with a jest on its roof: above a dark green body with slanted sides the red-brown rafters of a steep gable stand open to the sky all along its length; a glazed front, slatted corners, a terrace with closed green umbrellas behind a hedge of dark red leaves. All lettering, signs and the play carriage in the yard are left out; rafters are counted roughly, the far side and the back are guessed.",
        [22.9635088, 53.8326332], 15.3, 27.9, colors(pale, moss, black, "#8a8f8c"), b, cap=[3, 12, 3, 24], seen="the front and the right side")

    straw, brown, slate, seam, tin = "#cdbd9c", "#5d3f34", "#5d5860", "#524d55", "#b9bcbe"
    F, W, R, L, B = wall(10.4), ((3.0, 3.3), (7.2, 3.3)), ((10.4, 0), (10.4, 11.0)), left(11.0), back(10.2, 11.0)
    b = [slab(0, 10.4, 0, 3.4, LOW, 3.4, straw), slab(-.15, 10.6, -.35, 3.4, 3.4, 3.62, brown), across(0, 10.3, [(3.3, LOW), (11.0, LOW), (11.0, 4.1), (7.3, 7.3), (3.3, 3.9)], straw)] + slope(-.35, 10.65, 3.0, 7.3, 3.75, 7.45, slate, seam, over=(0, 0), thick=.13, step=.4) + slope(-.35, 10.65, 7.3, 11.5, 7.45, 3.75, slate, seam, over=(0, 0), thick=.13, step=.4)
    b += [slab(2.9, 7.2, 3.3, 7.3, 3.7, 6.05, straw)] + slope(2.6, 7.5, 2.85, 7.3, 6.1, 7.55, tin, "#a5a9ab", over=(0, 0), thick=.13, step=.45) + lit(W, [(2.2, 2.2, 4.35, 5.75, 3)], brown, sill=brown) + [on(W, .3, 1.0, 4.35, 5.75, "#6a4a3c", out=.04), on(W, 3.4, 4.0, 4.35, 5.75, "#6a4a3c", out=.04)]
    b += lit(F, [(2.67, 1.5, 1.95, 3.1, 2), (8.74, 1.5, 1.95, 3.1, 2)], brown) + leaf(F, 5.6, 1.1, .7, 2.9, brown, "#8a7a68") + slope(4.3, 7.2, -1.3, 0, 2.95, 3.2, "#d2d4d2", over=(0, 0), thick=.06) + steps(5.0, 6.3, -1.8, -.4, .7, 4, "#a8a298") + lit(L, [(4.0, 1.2, 4.6, 5.8, 2), (4.0, 1.4, 1.6, 2.9, 2)], brown) + lit(R, [(7.2, 1.2, 4.6, 5.8, 2), (7.0, 1.4, 1.6, 2.9, 2)], brown) + lit(B, [(2.6, 1.4, 1.5, 2.8, 2), (7.4, 1.4, 1.5, 2.8, 2)], brown) + stack(5.8, 7.6, 7.0, 8.4, "#5a4038", .8, .6)
    b += [on(((-3.0, -2.95), (15.0, -2.95)), 2.0 * k + .02, 2.0 * k + 1.98, .05 + .46 * j, .49 + .46 * j, ("#b9b0a0", "#b1a898", "#c0b7a8")[(k + j) % 3], out=.04, near=-.02) for k in range(9) for j in range(3)] + [q for t in (1.4, 3.4, 5.4, 7.4, 9.4) for q in clump(t, -2.95, 1.1, .55, "#c8382c", "#7a9a48", 1.4)] + gate((-7.0, -2.95), (-3.2, -2.95), 1.5, "#5a3a30", fill="slats")
    b += [slab(-8.0, -7.8, -2.7, -2.5, 0, 8.6, "#b5aea2")] + [dict(rect_m=[-8.8, -7.0, -3.5, -1.7], from_m=8.5, to_m=9.1, shape="column", color="#6d5a44", top="#7a664e")]
    put("1107489863", "Dom z szeroką lukarną i bocianim gniazdem obok, ul. Wojska Polskiego 73", "a low house to which a flat front extension was added: straw-coloured render, brown windows, a slate-coloured sheet roof with a wide dormer under paler sheet; a wall of concrete panels hung with red pelargoniums and, on a pole by the gate, a stork's nest. The far sides are guessed.",
        [22.9529049, 53.8283463], 10.4, 11.0, colors(straw, slate, brown, "#a8a298", chimney="#5a4038"), b, cap=[2, 8, 4, 9], seen="the front")

    sand, dark, seam, red, brown = "#c9a676", "#4a4a48", "#3f3f3e", "#7a4a40", "#5a3c30"
    F, L, R, B = wall(8.1), left(10.8), side(8.1, 10.8), back(8.1, 10.8)
    b = [slab(0, 8.1, 0, 8.3, LOW, 4.3, sand), slab(1.0, 7.1, 8.2, 10.8, LOW, 3.7, sand), tent([(-.8, -.8), (8.9, -.8), (8.9, 9.1), (-.8, 9.1)], [(4.0, 3.9), (4.1, 4.3)], 4.05, 8.9, dark, under=brown), tent([(.5, 6.0), (7.6, 6.0), (7.6, 11.4), (.5, 11.4)], [(4.0, 7.0), (4.1, 8.6)], 3.55, 5.9, dark, under=brown)]
    b += two_slopes(4.05, 4.5, 6.9, 4.5, 1.7, 6.4, -.85, 2.6, red, "#6a3f37", over=.5, step=.4, soffit=brown) + [body([(1.7, 4.2), (6.4, 4.2), (6.4, 4.45), (4.05, 6.75), (1.7, 4.45)], -.4, 2.4, sand)] + blockwork(F, .05, 8.05, .1, 4.1, "#b08d5e", .3, .6, .012)
    b += lit(F, [(1.88, 1.2, 1.8, 3.3, 2), (6.4, 1.2, 1.8, 3.3, 2)], brown) + leaf(F, 4.4, 1.7, .3, 2.9, brown, None, ((.06, .47, .1, .94), (.53, .94, .1, .94))) + lit(L, [(6.0, 1.3, 1.8, 3.3, 2), (8.8, 1.3, 1.8, 3.3, 2)], brown) + lit(R, [(2.2, 1.3, 1.8, 3.3, 2), (5.6, 1.3, 1.8, 3.3, 2)], brown) + leaf(B, 4.0, 1.0, .2, 2.3, brown) + stack(4.1, 4.2, 8.2, 10.3, "#b59250", 1.2, .9, pattern="brick")
    b += [q for t in (-6.0, -2.6, .8, 4.2, 7.6, 11.0) for q in (slab(t - .2, t + .2, -9.6, -9.2, 0, 1.5, "#a5684c", pattern="brick"), slab(t - .26, t + .26, -9.66, -9.14, 1.5, 1.62, "#6d6a66"))] + [q for t in (-5.7, -2.3, 1.1, 4.5, 7.9) for q in grid(((t, -9.4), (t + 2.8, -9.4)), 0, 2.8, .1, 1.2, "iron", "#4a4644")]
    put("268867031", "Biuro pod dachem jak namiot, ul. Wojska Polskiego 70", "a little office pavilion of a transport yard: sand-coloured walls under a tall pyramid of dark sheet with a yellow brick chimney at its very peak and a red-brown gablet over the door; a brick and iron fence. The boards hung on the fence are left out; larches cover the right part, the sides and the back are guessed.",
        [22.9561798, 53.8296974], 8.1, 10.8, colors(sand, dark, brown, "#8a7a68", chimney="#b59250"), b, cap=[3, 5, 3, 5], seen="the front")


DATES.update({
    "1106005583": (2015, 2022, "house under a hipped roof of standing seam"),
    "440050072": (1985, 2000, "house with two gabled dormers, renovated"),
    "440050002": (1980, 1995, "tall house under a hipped roof, renovated lately"),
    "440050041": (1980, 1995, "tall house under a hipped roof with a rear wing, renovated lately"),
    "377721043": (1965, 1982, "two-storey house under a hipped roof"),
    "377720985": (1972, 1988, "two-storey house whose roof stands up behind a parapet"),
    "440049950": (1985, 2000, "house with two dormers and a porch roof"),
    "377721099": (2000, 2012, "house under crossing roofs of brown tiles"),
    "377720987": (1998, 2012, "low white house by the street"),
    "bdot-75721d25-8367-4fa7-a278-be5825213e12": (2000, 2015, "pair of garages under one slope"),
    "377719036": (1960, 1985, "bare outbuilding with a lean-to"),
})


def glowackiego(street):
    """Ulica Głowackiego, both sides."""
    put = writer(street, "ulica Bartosza Głowackiego", "2024-08")
    pale, slate, seam, brown = "#c0c5ca", "#50575e", "#434a50", "#5a3f34"
    F, L, R, B = wall(12.0), left(9.6), side(12.0, 9.6), back(12.0, 9.6)
    b = [slab(0, 12.0, 0, 9.6, LOW, 4.1, pale), tent([(-.6, -.6), (12.6, -.6), (12.6, 10.2), (-.6, 10.2)], [(2.0, 4.8), (10.4, 4.8)], 3.85, 7.4, slate, under="#8a8f92")]
    k = 3.55 / 5.4
    b += [q for i in range(1, 24) for t in [-.6 + .55 * i] for far in [min(5.35, (t + .6) / 2.6 * 5.4, (12.6 - t) / 2.2 * 5.4)] if far > .5 for q in slope(t - .02, t + .02, -.6, -.6 + far, 3.86, 3.86 + k * far, seam, over=(0, 0), thick=.05)]
    b += [slab(4.3, 7.2, -.2, 3.6, 3.7, 6.1, pale), body([(4.3, 6.0), (7.2, 6.0), (7.2, 6.2), (5.75, 6.85), (4.3, 6.2)], -.2, 4.2, pale)] + two_slopes(5.75, 6.2, 7.0, 6.2, 4.3, 7.2, -.8, 4.4, slate, seam, over=.5, step=.45, soffit=seam) + leaf(wall(2.9, -.2, 4.3), .8, .9, 3.75, 5.6, "#6d7a80", brown) + leaf(wall(2.9, -.2, 4.3), 2.05, .9, 3.75, 5.6, "#6d7a80", brown) + deck(4.4, 7.1, 3.72, .9, "iron", "#a5a9ab", "#b9bcbd", -.2)
    b += lit(F, [(2.07, 1.5, 1.4, 2.95, 2), (9.32, 1.4, 1.4, 2.9, 3)], brown) + leaf(F, 5.9, 1.15, .1, 2.9, "#5d6a70", brown) + lit(F, [(4.2, .75, .3, 2.9, 1), (7.4, .45, .9, 2.9, 1)], brown) + lit(L, [(5.0, 1.4, 1.3, 2.8, 2)], brown) + lit(R, [(4.8, 1.4, 1.3, 2.8, 2)], brown) + lit(B, [(2.6, 1.4, 1.3, 2.8, 2), (6.0, 2.2, .2, 2.8, 3), (9.6, 1.4, 1.3, 2.8, 2)], brown)
    b += [slab(t - .1, t + .1, 1.6, 1.8, 5.2, 5.9, "#33383c") for t in (3.2, 8.6)] + lane((-.6, -3.4), (16.4, -3.4), "slats", "#b9c0c2", None, None, 1.0, 2.2) + [slab(12.4, 12.7, -1.5, -1.2, .3, 2.6, "#33538a"), slab(12.5, 12.6, -1.4, -1.3, 0, .3, "#8a8a86")]
    put("1106005583", "Szary dom pod grafitowym dachem na rąbek, ul. Bartosza Głowackiego 5", "a low new house in pale grey with brown windows under a hipped roof of graphite standing seam; in the middle a gabled dormer with two glazed doors and a steel balcony over the entrance, a fence of silver level boards. The sides and the garden front are guessed.",
        [22.9649890, 53.8455150], 12.0, 9.6, colors(pale, slate, brown, "#a9adae"), b, cap=[3, 9, 3, 7], seen="the front")

    put = writer(street, "ulica Bartosza Głowackiego", "2024-09")
    lime, honey, tile, wave, brown = "#dde0a8", "#d3b48c", "#5d4038", "#4f352f", "#6a4030"
    F, R, L, B = wall(9.2), side(9.2, 9.2), left(11.0), back(7.3, 11.0)
    b = [across(0, 9.2, [(0, LOW), (8.2, LOW), (8.2, 6.0), (4.2, 9.0), (0, 5.1)], lime), slab(0, 9.2, 8.0, 9.2, LOW, 4.6, lime), slab(0, 7.3, 9.1, 11.0, LOW, 4.6, lime)] + slope(-.5, 9.7, -.6, 4.2, 4.65, 9.1, tile, wave, over=(0, 0), thick=.14, step=.35) + slope(-.5, 9.7, 4.2, 11.4, 9.1, 4.5, tile, wave, over=(0, 0), thick=.14, step=.35)
    for m, lo, hi in ((1.95, .55, 3.35), (6.0, 4.3, 7.7)):
        b += [slab(lo + .1, hi - .1, .35, 3.6, 5.0, 7.3, lime), body([(lo + .1, 7.2), (hi - .1, 7.2), (m, 8.7)], .35, 4.0, lime)] + two_slopes(m, 7.45, 8.95, 7.45, lo + .1, hi - .1, -.25, 4.06, tile, None, over=.4, step=.35, soffit=tile)
    b += lit(wall(9.2, .35), [(1.95, 1.4, 6.0, 7.45, 2), (6.0, 1.75, 5.9, 7.45, 2)], brown) + lit(F, [(1.63, 2.22, 2.82, 4.23, 3), (5.12, .76, 2.76, 4.24, 1), (6.84, .75, 2.71, 4.21, 1)], brown) + lit(F, [(1.8, 1.35, .72, 1.4, 2), (5.96, 1.44, .67, 1.36, 2)], WHITE) + foot((F, L, R, B), 1.75, honey, .03) + [on(F, 7.55, 8.1, 4.35, 4.65, "#4a4a44", out=.04)]
    b += lit(R, [(4.14, .7, 6.87, 7.5, 1), (4.07, .64, 2.95, 4.2, 1), (8.6, .9, 2.7, 4.2, 2)], brown) + leaf(R, 6.75, 1.1, 1.75, 3.95, brown, WHITE) + [slab(9.2, 10.7, 5.8, 8.0, LOW, 1.7, honey), slab(9.25, 11.0, 2.7, 9.0, 4.2, 4.3, "#c9b8a0")] + [tent([(9.2, 2.2), (11.5, 2.2), (11.5, 9.6), (9.2, 9.6)], [(9.2, 4.2), (9.21, 7.8)], 4.3, 6.0, tile, under=tile)] + [slab(11.0, 11.12, d, d + .12, 0, 4.3, brown) for d in (2.8, 5.6)] + steps(9.4, 10.6, 3.4, 5.8, 1.7, 9, "#8a7a6a", "#3a3634") + [slab(10.9, 11.05, 8.4, 8.6, 1.2, 4.3, brown)]
    b += stack(5.6, 4.6, 8.2, 9.9, "#5a3c34", 1.0, .6) + dish(-.6, 2.4, 5.9, .5, line=((-.45, 6.0), (-.45, 0))) + lit(L, [(6.4, 1.2, 2.8, 4.2, 2)], brown) + lit(B, [(1.8, 1.4, 2.8, 4.2, 2), (5.2, 1.4, 2.8, 4.2, 2)], brown) + lane((-2.0, -9.6), (9.6, -9.6), "pales", "#6a4a3e", "#8a6a5a", None, 1.25, 2.8, "#4a3f3a", wide=.45) + clump(.8, -3.4, 2.0, 2.0, "#4f7a34", "#5d8a3e") + clump(4.6, -3.4, 1.9, 2.0, "#5d8a3c", "#7a9a4c") + cypress(-3.0, 1.4, 2.4, 5.2)
    b = [dict(q, from_m=round(q["from_m"] - .04, 3), ends_m=[[u, v, round(y - .04, 3), z] for u, v, y, z in q["ends_m"]]) if q.get("shape") == "loft" and q["color"] == wave else q for q in b]      # the seams are sunk into the sheet
    put("440050072", "Limonkowy dom z dwiema lukarnami, ul. Bartosza Głowackiego 14", "a lime-coloured house on a honey-coloured basement under chocolate metal tiles: two gabled dormers in the street slope, brown windows, and at the right side outside steps to the front door under a hipped porch roof on posts. The left side and the back are guessed.",
        [22.9629344, 53.8444792], 9.2, 11.0, colors(lime, tile, brown, honey, door=brown, chimney="#5a3c34"), b, cap=[2, 7, 3, 8], seen="the front and the right side")

    snow, ash, steel, seam, brown, deck_ = "#eeefed", "#7d8184", "#4a5054", "#3f4548", "#7a4a36", "#9a4a34"
    F, L, R, B = wall(9.1), left(8.0), side(9.1, 8.0), back(9.1, 8.1)
    b = [slab(0, 9.1, 0, 8.1, LOW, 8.95, snow), prism([(3.8, 8.0), (9.1, 8.0), (6.4, 11.3)], LOW, 7.4, snow), prism([(3.4, 8.0), (9.5, 8.0), (6.4, 11.9)], 7.4, 7.6, steel)] + hip(0, 9.1, 0, 8.1, 8.95, 11.0, steel, seam, cut=3.4, over=.65, under="#e2e3e0") + foot((F, L, R, B), 1.3, ash, .03)
    b += lit(F, [(2.5, 1.7, 5.65, 7.35, 2), (7.35, 1.55, 5.65, 7.3, 2), (2.46, 1.7, 2.4, 4.05, 2), (7.4, 1.6, 2.4, 4.05, 2)], brown, out=.0) + lit(F, [(4.98, .85, 4.55, 7.25, 1), (4.95, .88, 1.4, 4.05, 1)], brown, glass="#8a9496") + lit(L, [(8.0 - 6.1, 1.2, 5.75, 7.3, 2), (8.0 - 2.74, .95, 5.75, 7.2, 1), (8.0 - 6.1, 1.2, 2.6, 4.2, 2), (8.0 - 2.73, .9, 2.65, 4.2, 1)], brown) + lit(F, [(2.25, .75, .45, .95, 1)], WHITE)
    b += [slab(3.6, 10.4, -3.0, 0, 1.12, 1.32, deck_)] + [slab(t - .07, t + .07, d - .07, d + .07, 0, 4.0 if t > 4 else 1.2, deck_) for t in (3.8, 6.2, 10.2) for d in (-2.85,)] + [slab(6.0, 10.4, d, d + .12, 3.85, 4.02, deck_) for d in (-2.9, -1.6, -.3)] + [slab(t, t + .12, -2.95, -.1, 3.98, 4.12, deck_) for t in (6.1, 8.1, 10.2)] + grid(((6.2, -2.85), (10.2, -2.85)), 0, 4.0, 1.32, .95, "pales", "#7a4030") + grid(((10.2, -2.85), (10.2, 0)), 0, 2.85, 1.32, .95, "pales", "#7a4030")
    b += lit(R, [(3.0, 1.2, 5.7, 7.2, 2), (3.0, 1.2, 2.5, 4.1, 2)], brown) + lit(B, [(6.8, 1.4, 5.7, 7.2, 2), (6.8, 1.4, 2.5, 4.1, 2)], brown) + stack(3.1, 4.0, 10.0, 12.2, "#4a5054", 1.0, .7) + stack(6.0, 4.0, 10.2, 11.7, "#4a5054", .9, .6) + pipes([(-.08, -.1)], 8.7, "#33383a") + lane((.0, -8.6), (9.4, -8.6), "pales", "#6d4a3c", "#7a5a4c", None, 1.3, 2.8, "#4a3f3a", wide=.45)
    b += [q for line, s in ((((9.1, 8.0), (6.4, 11.3)), 2.1), (((6.4, 11.3), (3.8, 8.0)), 2.1)) for q in lit(line, [(s, 1.3, 5.2, 6.6, 2), (s, 1.3, 2.3, 3.8, 2)], brown)]
    put("440050002", "Biały dom pod grafitowym dachem z drewnianym tarasem, ul. Bartosza Głowackiego 12", "a tall two-storey house made new in white over a dark grey base, under a low hipped roof of graphite seams with two sheet-clad chimneys; between the brown windows one narrow pane per floor, and before the right half a deck on posts with an open pergola, all stained red. The right side and the wedge-shaped rear part are guessed.",
        [22.9630906, 53.8446112], 9.1, 11.3, colors(snow, steel, brown, ash, chimney="#4a5054"), b, cap=[2, 7, 2, 6], seen="the front and the left side")

    white, grey, dark, steel, seam = "#dfe1df", "#a5a8a8", "#6d7072", "#4a5458", "#3e474b"
    F, L, R, B, W = wall(9.0), left(9.0), side(9.0, 11.7), back(9.0, 11.7, 2.8), back(2.8, 9.0)
    b = [slab(0, 9.0, 0, 9.0, LOW, 8.5, grey), slab(2.8, 9.0, 8.9, 11.7, LOW, 7.8, white)] + hip(0, 9.0, 0, 9.0, 8.5, 11.1, steel, seam, cut=3.4, over=.6, under="#7a7f80") + slope(2.2, 5.9, 7.5, 12.2, 7.75, 10.05, steel, seam, axis="t", over=(0, 0), thick=.13, step=.5) + slope(5.9, 9.6, 7.5, 12.2, 10.05, 7.75, steel, seam, axis="t", over=(0, 0), thick=.13, step=.5) + [body([(2.8, 7.7), (9.0, 7.7), (5.9, 9.85)], 8.0, 11.7, white)]
    b += [on(L, 0, 9.0, 0, 8.4, white, out=.015), on(R, 0, 11.7, 0, 8.0, "#c9ccca", out=.015)] + [on(F, a, z, y0, y1, white, out=.03) for a, z in ((.35, 4.0), (5.55, 8.85)) for y0, y1 in ((4.7, 7.25),)] + [on(F, 5.55, 8.85, 2.0, 2.7, white, out=.03)] + [slab(.3, 9.0, -.75, 0, 4.42, 4.62, "#8f9394"), slab(4.0, 9.0, -.75, 0, 1.15, 1.35, "#8f9394")] + foot((F, L, R, B), 1.15, dark, .035)
    b += lit(F, [(2.2, 1.9, 7.5, 8.0, 2), (6.7, 1.35, 7.53, 8.01, 1), (2.2, 2.6, 5.4, 6.9, 3), (6.72, 2.0, 5.4, 6.88, 3), (2.2, 2.6, 2.7, 4.1, 3), (6.73, 2.0, 2.7, 4.08, 3)], WHITE, out=.05) + leaf(F, 4.7, .8, 4.65, 6.85, "#e9ebe9", None, ((.12, .88, .42, .95),)) + leaf(F, 4.7, .8, 1.4, 3.95, "#e9ebe9", None, ((.12, .88, .42, .95),))
    b += lit(R, [(4.1, .75, 4.6, 6.1, 1), (6.0, .75, 4.55, 6.05, 1), (4.1, .78, 2.05, 3.45, 1), (6.0, .8, 1.95, 3.4, 1), (10.4, 1.0, 4.6, 6.0, 2)], WHITE, sill=dark) + lit(W, [(1.5, 1.4, 5.3, 6.8, 2), (1.5, 1.4, 2.5, 3.9, 2)], WHITE) + lit(B, [(3.1, 1.3, 5.0, 6.5, 2), (3.1, 1.0, 2.3, 3.6, 1)], WHITE) + lit(((2.8, 11.7), (2.8, 9.0)), [(1.5, .9, 5.0, 6.5, 1), (1.5, .9, 2.3, 3.6, 1)], WHITE) + leaf(((2.8, 11.7), (2.8, 9.0)), .5, .8, .1, 2.2, "#3a3c3e")
    b += stack(3.4, 4.4, 9.8, 12.1, "#5d686c", 1.1, .7) + stack(6.6, 4.6, 10.0, 11.6, "#5d686c", .9, .6) + spruce(1.4, -5.0, 4.4, 6.0, "#4a6a3c") + clump(5.2, -4.6, 2.8, 1.7, "#6d8a40", "#7a9a48") + lane((-1.6, -7.4), (9.2, -7.4), "iron", "#4a4c52", "#5d6066", ("#8a8a88", .25), 1.2, 2.8, "#4a4c52", wide=.28)
    b += lit(L, [(2.6, .9, 5.0, 6.4, 1), (6.0, 1.3, 5.0, 6.4, 2), (2.6, .9, 2.3, 3.7, 1), (6.0, 1.3, 2.3, 3.7, 2)], WHITE, sill=dark)
    put("440050041", "Szary dom z białymi polami wokół okien, ul. Bartosza Głowackiego 16", "a tall house in two greys: long white fields frame the wide windows of the front, a thin slab runs the length of each floor, dark base, graphite seamed roof with sheet-clad chimneys; the rear wing has its own gable. Spruces hide the left part of the ground floor, which repeats the upper floor by guess; the back is read off ulica Wilcza; the windows of the left wall are guessed.",
        [22.9627892, 53.8443497], 9.0, 11.7, colors(grey, steel, WHITE, dark, chimney="#5d686c"), b, cap=[2, 7, 2, 7], seen="the front, the right side and the back")

    drab, umber, red, seam, cement = "#a89c86", "#6d5a4a", "#9a4a48", "#883f3e", "#a5a5a0"
    F, V, L, R, B = wall(9.4, 2.0), wall(4.1, 0, 1.5), ((0, 10.6), (0, 2.0)), ((9.4, 2.0), (9.4, 13.7)), back(9.4, 13.7, 4.8)
    b = [slab(0, 9.4, 2.0, 10.6, LOW, 7.2, drab), slab(4.7, 9.4, 10.5, 13.7, LOW, 5.4, drab), slab(4.6, 9.5, 10.5, 13.9, 5.4, 5.55, umber), slab(1.5, 5.6, 0, 2.1, LOW, 3.45, cement), slab(1.3, 5.8, -.3, 2.0, 3.45, 3.6, "#8a8f92")] + [tent([(-.5, 1.5), (9.4, 1.5), (9.4, 11.1), (-.5, 11.1)], [(3.6, 6.3), (9.4, 6.3)], 7.05, 9.1, red, under=umber)]
    b += lit(F, [(3.8, 1.3, 4.6, 6.0, 2), (6.75, 2.0, 4.6, 6.05, 3), (7.4, 2.0, 1.9, 3.4, 3)], WHITE, case="#dcd6ca", wide=.13) + lit(F, [(3.8, .6, 6.7, 6.95, 1)], umber) + lit(V, [(2.0, 2.6, 1.6, 2.9, 4)], "#c9c9c4") + leaf(V, 3.6, .8, .5, 2.7, "#8a8f92") + lit(L, [(10.6 - 4.6, 1.95, 4.6, 6.0, 3), (10.6 - 8.3, 1.3, 4.65, 6.0, 2), (10.6 - 4.6, 1.95, 2.05, 3.5, 3), (10.6 - 8.2, 1.3, 2.15, 3.45, 2)], WHITE, case="#dcd6ca", wide=.13) + lit(L, [(10.6 - 4.25, .6, 6.65, 6.95, 1), (10.6 - 7.6, .55, 6.7, 7.0, 1)], umber)
    b += lit(B, [(2.4, 1.6, 2.4, 3.8, 2)], WHITE) + lit(back(9.4, 10.6), [(6.8, 1.4, 4.6, 6.0, 2), (6.8, 1.4, 2.0, 3.4, 2)], WHITE) + stack(1.4, 6.6, 8.0, 9.7, "#b5ab96", 1.0, .7) + stack(8.3, 6.3, 8.6, 9.9, "#a86a54", .8, .6) + net((-3.2, -4.4), (9.2, -4.4), "#8a959a", high=1.35, base=("#b9b4aa", .15)) + net((-3.2, 14.0), (-3.2, -4.4), "#8a959a", high=1.35, base=("#b9b4aa", .15)) + thujas((-2.2, 10.0), (-2.2, -1.0), 10, .9, 2.4) + thujas((2.6, -3.4), (9.6, -3.4), 8, .9, 2.3) + cypress(-2.4, -3.2, 1.9, 4.6)
    b += lit(R, [(2.4, 1.3, 4.6, 6.0, 2), (6.0, 1.3, 4.6, 6.0, 2), (2.4, 1.3, 2.05, 3.45, 2), (6.0, 1.3, 2.05, 3.45, 2), (10.2, 1.3, 2.3, 3.7, 2)], WHITE, case="#dcd6ca", wide=.13)
    put("377721043", "Beżowy dom na rogu Słonimskiej, ul. Bartosza Głowackiego 11", "a two-storey house in drab roughcast at a side street: white windows in light painted frames, tiny brown attic vents, a red hipped roof on two chimneys, and before the front a glazed cement porch with a flat roof; wire fence and rows of young thujas. The rear part and the windows of the right wall are guessed.",
        [22.9634561, 53.8443746], 9.4, 13.7, colors(drab, red, WHITE, "#8f8574", chimney="#b5ab96"), b, cap=[2, 7, 4, 9], seen="the front and the left side")

    upper, lower, lilac, brown, tin = "#b9ad98", "#8f8776", "#b9b0b2", "#54403a", "#5a3a38"
    F, R, L, B = wall(6.2), side(9.0, 8.2), left(8.2), back(9.0, 8.2, 2.4)
    b = [slab(2.6, 9.0, 0, 8.2, LOW, 6.6, upper), slab(0, 2.7, 0, 8.2, LOW, 6.6, upper)] + [across(0, 9.0, [(0, 6.5), (2.9, 6.5), (2.9, 7.1)], upper), across(0, 9.0, [(2.7, 6.5), (8.2, 6.5), (3.5, 8.9), (2.7, 7.4)], upper), slab(1.8, 9.5, 2.6, 2.72, 7.0, 7.75, "#4a302e")] + slope(-.4, 9.5, -.8, 3.4, 6.35, 7.3, tin, "#4a302e", over=(0, 0), thick=.13, step=.4) + slope(1.8, 9.5, 2.5, 3.5, 7.1, 9.05, tin, "#4a302e", over=(0, 0), thick=.13, step=.4) + slope(-.4, 9.5, 3.5, 8.9, 9.05, 6.3, tin, "#4a302e", over=(0, 0), thick=.13, step=.4)
    F = wall(9.0)
    b += [on(F, 0, 7.6, 3.15, 4.55, lower, out=.02), on(F, 0, 9.0, 0, 1.4, lower, out=.02), on(F, 7.6, 9.0, 0, 6.5, lilac, out=.03), on(R, 0, 8.2, 0, 6.5, lilac, out=.02), slab(7.5, 7.62, -.12, 0, 0, 6.5, brown)] + lit(F, [(1.5, .95, 4.7, 5.95, 1), (5.7, 1.7, 4.55, 6.0, 2), (1.5, .95, 1.75, 3.1, 1), (5.7, 1.75, 1.75, 3.15, 2), (1.5, .95, .3, .85, 2), (5.7, .95, .3, .85, 2)], WHITE, case="#d2c9b8", wide=.08) + lit(R, [(3.4, .7, 7.0, 7.7, 1)], WHITE)
    b += stack(3.6, 2.0, 7.0, 9.7, "#b5a688", 1.1, .7) + stack(5.6, 2.4, 7.4, 9.0, "#a89a80", .8, .6) + steps(-1.6, -.4, 1.0, 3.4, 1.6, 8, "#a8a296", "#5a5a54") + [slab(-1.7, 0, 3.4, 5.4, LOW, 1.6, "#a8a296")] + leaf(L, 4.0, .95, 1.6, 3.7, "#5a4038", WHITE) + slope(-1.8, 0, 3.0, 5.6, 4.1, 4.5, "#54403a", axis="t", over=(0, 0), thick=.07) + lit(B, [(1.8, 1.4, 4.5, 5.9, 2), (4.8, 1.4, 4.5, 5.9, 2), (1.8, 1.4, 1.7, 3.1, 2), (4.8, 1.4, 1.7, 3.1, 2)], WHITE) + lit(L, [(6.8, 1.0, 4.5, 5.9, 1)], WHITE)
    b += lane((-1.0, -4.8), (5.8, -4.8), "iron", "#5d7a68", None, None, 1.2, 2.4) + lane((6.0, -4.8), (10.0, -4.8), "rays", "#7a4a38", None, None, 1.3, 2.0) + clump(8.2, -2.6, 2.4, 2.0, "#8a9a5c", "#7a8c50") + [slab(2.8, 3.4, -4.4, -3.9, 0, 1.1, "#4a7a52")]
    put("377720985", "Dwubarwny dom z podniesioną połacią dachu, ul. Bartosza Głowackiego 15", "a two-storey house in bands of light and dark drab with one lilac end wall; a low slope of brown sheet along the front, behind which the main roof stands up steeply in the same sheet round two stout chimneys. Outside steps at the left; the plate of the firm is left out. Back and left side guessed.",
        [22.9632873, 53.8441613], 9.0, 10.0, colors(upper, tin, WHITE, lower, chimney="#b5a688"), b, cap=[3, 8, 2, 7], seen="the front and the right side")

    pink, tile, wave, brown, base = "#ddb9ac", "#5d5049", "#50443e", "#6d4a3e", "#a08a80"
    F, R, L, B = wall(7.6), side(7.6, 11.7), left(11.7), back(7.6, 11.7)
    b = [across(0, 7.6, [(0, LOW), (9.4, LOW), (9.4, 4.4), (5.0, 8.05), (0, 3.7)], pink), slab(0, 7.0, 9.3, 11.7, LOW, 2.5, pink), slab(-.1, 7.1, 9.3, 11.9, 2.5, 2.62, brown)] + slope(0, 8.0, -.6, 5.0, 3.2, 8.2, tile, wave, over=(0, 0), thick=.14, step=.33) + slope(0, 8.0, 5.0, 9.9, 8.2, 4.05, tile, wave, over=(0, 0), thick=.14, step=.33)
    for m in (2.05, 5.75):
        b += [slab(m - .85, m + .85, .5, 3.4, 3.9, 5.5, pink), body([(m - .85, 5.4), (m + .85, 5.4), (m, 6.3)], .5, 3.6, pink)] + two_slopes(m, 5.5, 6.45, 5.5, m - .85, m + .85, -.1, 3.8, tile, wave, over=.45, step=.33, soffit=wave) + lit(wall(7.6, .5), [(m, 1.05, 4.4, 5.45, 2)], brown)
        b += [slab(m - .8, m + .8, 6.6, 9.5, 4.2, 6.2, pink)] + slope(m - 1.1, m + 1.1, 6.4, 9.9, 6.9, 6.2, tile, wave, over=(0, 0), thick=.12, step=.33) + lit(back(7.6, 9.5), [(7.6 - m, 1.1, 4.6, 5.8, 2)], brown)
    b += lit(F, [(5.6, 1.9, 1.35, 2.75, 3), (3.3, .55, 2.0, 2.45, 1)], brown) + leaf(F, 1.65, .95, .4, 2.55, brown) + [slab(-.4, 3.0, -1.5, 0, LOW, .4, "#a89c90")] + [tent([(-.8, -1.9), (3.4, -1.9), (3.4, .3), (-.8, .3)], [(.6, .1), (2.0, .1)], 2.55, 3.5, tile, under=wave)] + [slab(t, t + .1, -1.5, -1.4, .4, 2.55, brown) for t in (-.3, 2.8)]
    b += lit(R, [(4.4, 1.0, 4.45, 5.75, 2), (6.4, 2.1, 1.4, 2.85, 3), (2.6, 1.2, 1.4, 2.8, 2)], brown) + lit(B, [(3.8, 1.5, 1.0, 2.1, 2)], brown) + stack(.95, 4.4, 7.2, 9.0, "#a0503e", .8, .7, pattern="brick") + [slab(t, t + .12, 4.3, 4.42, 7.6, 8.5, "#33302f") for t in (4.6, 4.85)]
    b += lane((.2, -5.2), (8.4, -5.2), "iron", "#3f4a44", None, ("#a8a296", .15), 1.25, 2.6) + hedge(3.8, 8.2, -4.4, .9, 0, 1.2) + [q for t, w, h in ((-.6, 2.4, 2.4), (1.6, 2.2, 2.0)) for q in clump(t, -3.4, w, h, "#5d7f3c", "#7a9448")] + [slab(4.9, 5.05, -7.6, -7.45, 0, 1.6, "#8a7a68")] + clump(4.98, -7.5, 2.8, 1.8, "#4a6a34", "#55783c", 1.5)
    put("440049950", "Różowy dom z dwiema lukarnami, ul. Bartosza Głowackiego 13", "a pale pink house built against its neighbour, almost all roof: brown-grey tiles sweep down from the ridge to the ground floor, broken by two gabled dormers; a small hipped porch roof on posts over the door, a red brick chimney, a ball-shaped maple on the pavement. The garden side follows the height survey, its openings are guessed.",
        [22.9634121, 53.8443003], 7.6, 11.7, colors(pink, tile, brown, base, door=brown, chimney="#a0503e"), b, cap=[2, 5, 3, 7], seen="the front and the right gable")

    put = writer(street, "ulica Bartosza Głowackiego and ulica Pszenna", "2024-09")
    butter, tile, wave, brown, base = "#e0d49e", "#6a443c", "#5a3933", "#7a4a3a", "#a08a6c"
    F, F2, R, B = wall(9.0, .9), wall(6.2, 0, 9.0), side(15.2, 4.2), back(11.6, 10.4, 1.7)
    b = [across(0, 13.0, [(.9, LOW), (7.0, LOW), (7.0, 5.6), (4.2, 8.2), (.9, 5.2)], butter), slab(9.0, 15.2, 0, 4.2, LOW, 4.6, butter), body([(1.8, LOW), (11.5, LOW), (11.5, 5.0), (6.7, 9.2), (1.8, 5.0)], 4.0, 10.3, butter), slab(5.0, 7.8, 10.2, 11.4, LOW, 4.6, butter)]
    b += slope(-.6, 9.1, .2, 4.2, 4.75, 8.4, tile, wave, over=(0, 0), thick=.14, step=.36) + slope(9.1, 13.9, -.6, 4.2, 4.15, 8.4, tile, wave, over=(0, 0), thick=.14, step=.36) + slope(-.6, 13.4, 4.2, 7.7, 8.4, 5.2, tile, wave, over=(0, 0), thick=.14, step=.36) + slope(12.9, 15.8, -.6, 4.8, 6.3, 4.15, tile, wave, axis="t", over=(0, 0), thick=.14, step=.36)
    b += slope(1.2, 6.7, 3.6, 10.9, 4.6, 9.4, tile, wave, axis="t", over=(0, 0), thick=.14, step=.36) + slope(6.7, 12.2, 3.6, 10.9, 9.4, 4.6, tile, wave, axis="t", over=(0, 0), thick=.14, step=.36) + [body([(4.7, 5.4), (8.9, 5.4), (6.75, 7.4)], .75, 3.0, butter)] + two_slopes(6.75, 5.7, 7.65, 5.7, 4.8, 8.8, .1, 3.6, tile, wave, over=.55, step=.36, soffit=wave)
    b += lit(((4.7, .75), (8.9, .75)), [(1.55, .55, 5.95, 6.7, 1), (2.5, .55, 5.95, 6.7, 1)], WHITE) + lit(F, [(6.2, .55, 3.45, 4.3, 1), (7.25, .65, 3.7, 4.35, 1), (2.4, 1.4, 1.4, 2.8, 2)], WHITE) + lit(F2, [(3.0, 1.6, 1.4, 2.8, 2)], WHITE) + lit(R, [(2.1, 1.4, 1.4, 2.8, 2)], WHITE) + lit(B, [(3.0, 1.4, 1.4, 2.8, 2), (7.0, 1.4, 1.4, 2.8, 2), (5.0, 1.4, 5.4, 6.8, 2)], WHITE) + foot((F, F2, R), .7, base, .03)
    b += stack(4.2, 4.0, 7.4, 10.0, "#c09a50", .8, .7, pattern="brick") + [slab(-3.0, 1.6, -5.2, -5.05, 2.3, 2.45, brown), slab(-3.0, 1.6, -2.6, -2.45, 2.3, 2.45, brown)] + [slab(-3.0 + .9 * k, -2.88 + .9 * k, -5.4, -2.3, 2.45, 2.6, brown) for k in range(6)] + [slab(t, t + .14, d, d + .14, 0, 2.3, brown) for t in (-2.9, 1.4) for d in (-5.2, -2.6)]
    b += [slab(8.0, 11.4, -6.4, -4.2, 0, 2.0, "#e4e4de")] + slope(7.6, 11.8, -6.9, -5.3, 2.1, 3.1, "#7d5a58", "#6d4e4c", over=(0, 0), thick=.12, step=.3) + slope(7.6, 11.8, -5.3, -3.7, 3.1, 2.1, "#7d5a58", "#6d4e4c", over=(0, 0), thick=.12, step=.3) + [q for t in (3.0, 4.2, 5.4, 6.6) for q in cypress(t, -1.6, .9, 1.7)] + tree(17.4, -3.6, 4.6, 1.0, 5.2, ("#4f7a34", "#5d8a3e", "#456c2e")) + lane((-8.0, -17.0), (18.0, -17.0), "slats", "#6d7276", None, None, 1.5, 2.8)
    b += lit(((0, 7.0), (0, .9)), [(2.0, 1.3, 1.4, 2.8, 2), (4.4, 1.0, 1.4, 2.8, 2), (2.9, 1.1, 5.0, 6.3, 2)], WHITE) + lit(((1.8, 10.3), (1.8, 7.0)), [(1.6, 1.2, 1.4, 2.8, 2)], WHITE) + lit(((11.5, 4.2), (11.5, 10.3)), [(3.0, 1.4, 1.4, 2.8, 2)], WHITE)
    put("377721099", "Maślany dom pod krzyżującymi się dachami, ul. Pszenna 28", "a butter-yellow house seen from Głowackiego across a neat garden: big crossing roofs of brown metal tiles, a small gable with two little windows like eyes in the middle of the long slope, a yellow brick chimney, a pergola and a tiled well-house on the lawn. The roofs follow the height survey, the sides away from the street are guessed.",
        [22.9623177, 53.8431041], 15.2, 11.4, colors(butter, tile, WHITE, base, chimney="#c09a50"), b, cap=[3, 10, 5, 7], seen="the long side, from a distance")

    white, tile, wave, oak, brick = "#ebeae5", "#5f4a40", "#514037", "#a8602f", "#9a6a50"
    F, R, L, B = wall(10.3), side(10.3, 5.9), left(5.9), back(10.3, 5.9)
    b = [slab(0, 10.3, 0, 5.9, LOW, 2.7, white), tent([(-.4, -.65), (10.95, -.65), (10.95, 6.5), (-.4, 6.5)], [(1.8, 3.2), (8.4, 3.2)], 2.55, 4.0, tile, under="#4a3a32")] + foot((F, R), .28, brick, .02) + leaf(F, 6.11, 1.2, .1, 2.17, oak, "#8a5030") + lit(F, [(4.81, .8, .36, 2.17, 1), (7.48, .75, .36, 2.17, 1), (2.2, 1.4, .9, 2.1, 2)], oak) + slope(4.9, 7.3, -.75, 0, 2.3, 2.5, "#8a8a86", over=(0, 0), thick=.05)
    b += lit(R, [(2.0, .6, 1.4, 2.15, 1)], oak) + lit(B, [(3.0, 1.4, .9, 2.1, 2), (7.0, 1.4, .9, 2.1, 2)], oak) + stack(8.9, 3.4, 3.4, 4.9, "#cfc8ba", .7, .7) + dish(9.9, 2.6, 4.6, .4) + [slab(9.85, 9.95, 2.6, 2.7, 3.2, 4.6, "#4a4a48")] + [q for y in (1.5, .7) for q in clump(9.8, -.35, .55, .5, "#7a9a5c", "#c98aa0", y)]
    b += [q for t in (2.6, 4.2) for q in cypress(t, -5.6, 2.3, 8.2, ("#4a6a30", "#55783a", "#3f5c2a"))] + hedge(5.6, 11.0, -5.2, 1.3, 0, 2.0, ("#3f5a2c", "#4a6834", "#365026")) + lane((-1.0, -9.0), (12.6, -9.0), "slats", "#6d7276", None, None, 1.5, 2.8) + [slab(-1.7, -1.1, -9.25, -8.75, 0, 1.7, "#8f8a82")]
    put("377720987", "Parterowy biały domek z dębowymi drzwiami, ul. Bartosza Głowackiego 29", "a low white house by the street under a hipped roof of dark brown tiles: an oak-coloured door between two narrow windows as tall as itself, under a small awning, a pale chimney and a dish; two great thujas and a hedge screen it, behind a grey slatted fence. The left part is joined by the garage; the back is guessed.",
        [22.9623245, 53.8432635], 10.3, 5.9, colors(white, tile, oak, brick, door=oak, chimney="#cfc8ba"), b, cap=[2, 8, 2, 4], seen="the front, from two places along the street")
    F, B = wall(6.4), back(7.0, 6.9)
    b = [prism([(0, 0), (6.4, 0), (6.6, 2.4), (7.0, 2.4), (7.0, 6.9), (0, 6.9)], LOW, 2.55, "#d2c5a4"), across(0, 6.6, [(0, 2.5), (6.9, 2.5), (6.9, 3.95), (0, 2.65)], "#d2c5a4")] + slope(-1.6, 6.9, -.5, 7.1, 2.62, 4.05, "#6d5f5c", "#5d504e", over=(0, 0), thick=.12, step=.35) + garage(F, 1.75, 2.5, 2.2, "#4a3830", "#3a2c26", "#b9a884") + garage(F, 4.75, 2.5, 2.2, "#4a3830", "#3a2c26", "#b9a884") + [slab(-1.5, -1.35, d, d + .15, 0, 2.6, "#5a4038") for d in (-.3, 3.2, 6.6)]
    b += [on(((6.6, 0), (7.0, 6.9)), 0, 6.6, 0, .3, "#a89c80", out=.03)] + [q for t in (.6, 3.4) for q in (slab(t - .25, t + .25, -9.4, -8.9, 0, 1.6, "#b59a70", pattern="brick"), slab(t - .4, t + .4, -9.55, -8.75, 1.6, 1.85, "#6a4a40"))] + lane((.8, -9.15), (3.2, -9.15), "pales", "#5a463c", None, None, 1.2, 2.2)
    b += lit(B, [(2.0, .9, 1.7, 2.3, 1), (5.0, .9, 1.7, 2.3, 1)], "#e4e0d6")
    put("bdot-75721d25-8367-4fa7-a278-be5825213e12", "Dwa garaże obok białego domku, ul. Bartosza Głowackiego 29", "two garages with dark sectional doors in sand-coloured render under one slope of brown sheet that runs on to the left as a carport; brick piers with tiled caps by the street. The back is guessed.",
        [22.9624395, 53.8433042], 7.0, 6.9, colors("#d2c5a4", "#6d5f5c", "#4a3830", "#a89c80"), b, cap=[2, 5, 2, 5], seen="the front")

    put = writer(street, "ulica Bartosza Głowackiego", "2024-08")
    cement, ochre, brown, dark, sheet_ = "#8f7f72", "#c9b070", "#6d4038", "#4a4644", "#a8a49c"
    F, L, R, B = wall(5.9), left(10.5), side(5.9, 10.5), back(5.9, 10.5)
    b = [body([(0, LOW), (5.9, LOW), (5.9, 3.45), (0, 4.35)], 0, 10.5, ochre)] + slope(-.15, 6.2, -.3, 10.7, 4.4, 3.4, "#6d5a50", axis="t", over=(0, 0), thick=.12) + [on(L, 0, 10.5, 0, 4.25, cement, out=.03)] + [on(L, .4 + 1.3 * k, 1.1 + 1.3 * k, .2 + .5 * (k % 3), 1.9 + .6 * (k % 4), ("#80716a", "#9c8c7e", "#857468")[k % 3], out=.04) for k in range(8)]
    b += leaf(F, 1.04, .87, 2.2, 3.72, brown) + [slab(-.9, 6.6, -3.0, .0, 1.86, 1.96, "#8a8680")] + slope(-1.0, 7.0, -3.2, .05, 1.75, 2.15, sheet_, "#97938b", over=(0, 0), thick=.06, step=.4) + [slab(t, t + .1, -2.95, -2.85, 0, 1.8, "#6d5a4a") for t in (-.7, 2.4, 6.4)] + [on(F, 0, 5.9, 0, 1.9, dark, out=.02)] + garage(F, 3.8, 2.6, 1.85, "#5a4a40", "#4a3c34") + lit(B, [(2.8, 1.0, 1.2, 2.2, 2)], WHITE) + lit(R, [(4.0, 1.0, 1.2, 2.2, 2)], WHITE)
    b += [q for t, w, h in ((.6, 2.0, 1.8), (7.4, 2.4, 1.6)) for q in clump(t, -4.4, w, h, "#6d8a40", "#7a9a48")] + lane((-2.0, -6.2), (9.0, -6.2), "pales", "#3f3a36", None, None, 1.4, 2.2)
    put("377719036", "Budynek gospodarczy z surową ścianą, ul. Bartosza Głowackiego", "an outbuilding whose long left wall is bare weathered cement, the front ochre with a loft door high up and a shed roof of old corrugated sheet before it. What stands under that roof, the right wall and the back are guessed.",
        [22.9648189, 53.8454256], 5.9, 10.5, colors(ochre, "#6d5a50", WHITE, cement), b, cap=[2, 4, 3, 8], seen="the left side and the upper part of the front")


PARTS = [cubes_west, cubes_white, cubes_mixed, cubes_east, big_shop, sails, fringe, westerplatte, works, glowackiego]
