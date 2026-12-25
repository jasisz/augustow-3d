"""Houses, shops and halls that a street sees over some twenty to thirty degrees, read off Street View (round thirty-six): Nadrzeczna,
Turystyczna, Storczykowa, Ziemiańska, Wypusty, Arnikowa, Wojciech, Młodości, Waryńskiego, Chreptowicza, Bystra, Tartaczna and Kościuszki.
Eaves, ridges and slopes from the GUGiK surface model, places along the walls read off the panoramas with the camera fitted to the outline.
What no picture shows is guessed and says so."""
from market import dates as _dates
from schematy8 import slab
from schematy11 import on
from schematy12 import colors, unlined
from schematy13 import face
from schematy15 import MONTHS, body, streets
from schematy16 import dish, lane, side, spruce
from schematy17 import clump, tree
from schematy18 import grid, left
from schematy19 import steps
from schematy20 import cypress, settle
from schematy21 import net
from schematy23 import clear, joints
from schematy24 import blockwork, leaf, lit, wall
from schematy25 import foot
from schematy26 import prism, stack, tent
from schematy27 import finish, gate
from schematy29 import across, pipes, thujas
from schematy33 import LOW, levels, pent, plankdoor, planks, slope, writer
from schematy34 import garage
from schematy35 import back, deck

for _k, _v in (("2012-07", "July 2012"), ("2013-05", "May 2013"), ("2019-06", "June 2019"), ("2023-10", "October 2023"), ("2013-08", "August 2013"), ("2025-08", "August 2025"), ("2026-05", "May 2026")):
    MONTHS.setdefault(_k, _v)
DATES = {
    "439610304": (1972, 1985, "half of a pair of tall two-storey houses"),
    "244850494": (1972, 1985, "half of a pair of tall two-storey houses"),
    "1126997533": (2017, 2023, "new single-storey house with larch gables"),
    "439609736": (1965, 1985, "flat-roofed workshop with lean-tos"),
    "439610310": (1980, 2000, "low workshop clad in boards"),
    "783033413": (1995, 2005, "grocery built on to a market hall"),
    "198310973": (1970, 1982, "small block of flats"),
    "gugik-761694-670796": (1990, 2010, "shed of boards"),
    "1085184720": (1980, 1998, "yard house with a garage"),
    "439564935": (1975, 1990, "yard building of a household"),
    "439564880": (1975, 1990, "garage of a yard"),
    "bdot-64a22e41-f232-4ebe-b31f-ed2f21aa8b7c": (1975, 1995, "tall rear building of a yard"),
    "440236532": (2000, 2009, "house with a garage standing forward"),
    "1223695386": (2018, 2022, "new gabled house"),
    "1107489304": (2006, 2012, "single-storey house with a gabled porch"),
    "439564695": (1988, 2000, "house under a steep gabled hood"),
    "440050016": (1982, 1995, "half of a broad gabled house"),
    "440049974": (1982, 1995, "half of a broad gabled house"),
    "1107489905": (2014, 2022, "small gabled house, unfinished render"),
    "440049664": (2002, 2015, "workshop hall of white sheet"),
    "1192609981": (1978, 1990, "depot office, renovated about 2020"),
    "440049754": (1978, 1990, "wing of a depot office, renovated about 2020"),
    "439564846": (1992, 2005, "half of a pair, never rendered"),
    "439564956": (1992, 2005, "half of a pair under a steep roof"),
    "440050209": (1978, 1992, "house under a low uneven gable"),
    "440050204": (2000, 2012, "gabled house with a glazed corner"),
    "440049882": (1995, 2008, "house over a workshop"),
    "440049837": (2000, 2012, "shop with a flat above"),
    "440042710": (1985, 2005, "tall house of sand-lime brick, unrendered"),
    "1104997312": (1930, 1960, "timber house, its painted part added later"),
    "440042715": (1990, 2005, "log-clad house under a steep roof"),
    "1104997315": (1935, 1960, "timber house with a glazed bay"),
    "1104997343": (1935, 1960, "half of a long timber house"),
    "1104997345": (1935, 1960, "half of a long timber house"),
    "1085184771": (1975, 1995, "low house under a flat gable"),
    "440050113": (1985, 2005, "garage of sheet with a shed"),
    "440050195": (1965, 1985, "narrow house clad in boards later"),
    "377721062": (1975, 1990, "yard building of two low floors"),
    "1106006224": (2005, 2022, "unfinished extension to an older house"),
    "439595279": (1970, 1985, "two-storey house under a gabled roof"),
    "gugik-763457-670925": (2000, 2012, "garage, its canopy added later"),
    "991711638": (1995, 2010, "presbytery, unrendered"),
    "440237476": (1985, 2000, "tall house of aerated blocks"),
    "1085184753": (1980, 2000, "house with two long dormers"),
    "439564675": (1955, 1975, "house with a glazed bay and a dormer"),
    "439564682": (1990, 2005, "tall house with a timber balcony"),
    "245272764": (1988, 2000, "half of a pair of gabled houses with shops"),
    "440237290": (1988, 2000, "half of a pair of gabled houses with shops"),
    "245782552": (1988, 2000, "half of a pair of gabled houses with a restaurant"),
    "245782551": (1988, 2000, "half of a pair of gabled houses with shops"),
    "1085184746": (1965, 1985, "store of bare blocks"),
    "440237195": (1935, 1960, "small timber house with a glazed porch"),
    "442855231": (1975, 1995, "garage with a terrace on top"),
    "1492635364": (2021, 2025, "new house with glazed gables"),
    "440039934": (1970, 1985, "cube-shaped house"),
    "439610069": (1975, 2000, "yard building with a blind wall"),
    "440236530": (1955, 1985, "low half-sunk store"),
    "gugik-761044-673074": (2008, 2020, "timber canopy"),
}
WHITE, DARK, GREY = "#f0f0ec", "#34302e", "#8c8a86"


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


def along(t0, t1, d0, d1, near, top, far, at, skin, roof, rib=None, *, l=.3, r=.3, o=.45, step=.4, thick=.12):
    """A house whose ridge runs along the street at the depth `at`: eaves `near` and `far`, verges `l` and `r`, the eaves run out by `o`."""
    kn, kf = (top - near) / (at - d0), (top - far) / (d1 - at)
    return [across(t0, t1, [(d0, LOW), (d1, LOW), (d1, far), (at, top - .02), (d0, near)], skin)] + slope(
        t0 - l, t1 + r, d0 - o, at, near - kn * o, top, roof, rib, over=(0, 0), step=step, thick=thick) + slope(
        t0 - l, t1 + r, at, d1 + o, top, far - kf * o, roof, rib, over=(0, 0), step=step, thick=thick)


def gable(t0, t1, d0, d1, one, top, two, at, skin, roof, rib=None, *, f=.5, k=.3, l=.45, r=.45, step=.4, thick=.12, trim=None):
    """A house with its gable to the street: eaves `one` at the left and `two` at the right, the peak at `at`; the verge stands `f` out in
    front and `k` behind, the eaves run out by `l` and `r`. `trim` lays a board along the front rake."""
    a, z = (top - one) / (at - t0), (top - two) / (t1 - at)
    b = [body([(t0, LOW), (t1, LOW), (t1, two), (at, top - .02), (t0, one)], d0, d1, skin)] + slope(
        t0 - l, at, d0 - f, d1 + k, one - a * l, top, roof, rib, axis="t", over=(0, 0), step=step, thick=thick) + slope(
        at, t1 + r, d0 - f, d1 + k, top, two - z * r, roof, rib, axis="t", over=(0, 0), step=step, thick=thick)
    if trim:
        b += slope(t0 - l, at, d0 - f - .05, d0 - f, one - a * l - .16, top - .16, trim, axis="t", over=(0, 0), thick=.32) + slope(
            at, t1 + r, d0 - f - .05, d0 - f, top - .16, two - z * r - .16, trim, axis="t", over=(0, 0), thick=.32)
    return b


def porch(t0, t1, out, eave, top, post, roof, *, rib=None, d=0.0, base=0.0, w=.16, deep=None, skin=None, over=.25):
    """A gabled roof on two posts before the door, its ridge running back into the house as far as `deep`."""
    m, z = (t0 + t1) / 2, d if deep is None else deep
    kn = (top - eave) / (m - t0)
    b = [slab(t, t + w, d - out, d - out + w, base, eave, post) for t in (t0, t1 - w)] + [slab(t0, t1, d - out, d - out + w, eave - .18, eave, post)]
    b += [body([(t0, eave), (t1, eave), (m, top - .04)], d - out, d - out + .1, skin or post)]
    return b + slope(t0 - over, m, d - out - over, z, eave - kn * over, top, roof, rib, axis="t", over=(0, 0)) + slope(m, t1 + over, d - out - over, z, top, eave - kn * over, roof, rib, axis="t", over=(0, 0))


def nadrzeczna(street):
    """Number 4 in its two mapped halves, the timber-gabled house, the workshop behind the meadow and the brown workshop."""
    put = writer(street, "ulica Nadrzeczna", "2024-08")
    white, tile, rust, tan, base = "#f1f0ec", "#8d5146", "#8a4a40", "#b59c8c", "#a8705c"
    F, R = wall(6.8), side(6.8, 9.0)
    b = along(0, 6.8, 0, 9.0, 8.25, 10.05, 8.2, 4.85, white, tile, "#7d463c", l=0, r=.3, o=.35) + [slab(0, 4.1, 9.0, 10.9, LOW, 6.2, white)] + slope(0, 4.1, 9.0, 10.9, 6.6, 6.15, tile, over=(.1, .2)) + foot((F, R), .75, base)
    b += lit(F, [(1.5, 2.2, 4.85, 6.35, 3), (4.6, 2.1, 5.2, 6.37, 3), (1.5, 2.2, 1.95, 3.3, 3), (4.62, 2.2, 1.95, 3.3, 3)], WHITE, sill="#d8d2c6") + leaf(F, 5.2, .7, 3.95, 6.35, WHITE, None, ((.15, .85, .1, .92),))
    b += deck(2.75, 6.7, 3.85, 1.0, "iron", tan, "#d9d2c4") + [on(((2.75, -.95), (6.7, -.95)), 0, 3.95, 4.05, 4.65, "#c9b5a6", out=-.03, near=-.05)] + [slab(t, t + .18, -.9, 0, 3.45, 3.69, "#e3ddd0") for t in (3.1, 4.7, 6.2)] + dish(6.3, -1.0, 5.55, .45)
    b += lit(R, [(3.1, .85, 7.65, 8.7, 1), (5.75, .95, 7.65, 8.7, 1)], WHITE, sill="#c9c4ba") + pipes([(6.72, -.1)], 8.1, rust) + stack(1.6, 4.8, 9.8, 10.9, "#c0705a", .7, .5)
    b += lane((-.4, -4.4), (7.2, -4.4), "iron", "#a8604e", None, ("#a89a8c", .2), 1.15, 2.6) + clump(5.6, -1.9, 3.2, 1.7, "#7d9a7c", "#8fae90") + clump(8.2, -.6, 2.6, 1.9, "#7d9a7c", "#8fae90")
    b += lit(back(6.8, 9.0), [(1.4, 1.4, 6.7, 7.7, 2)], WHITE) + lit(back(4.1, 10.9), [(2.0, 1.5, 4.2, 5.5, 2), (2.0, 1.5, 1.8, 3.1, 2)], WHITE)
    put("439610304", "Prawa połowa białego bliźniaka, ul. Nadrzeczna 4", "the right half of a long white pair of two tall floors over a foot of red brick: a window of three lights beside another behind a balcony of angular ironwork with a panel of pale sheet, a large dish on its corner, two small attic windows in the blind right wall, a red sheet roof with its ridge along the street. The back is guessed.",
        [22.9827999, 53.8469858], 6.8, 10.9, colors(white, tile, WHITE, base), b, cap=[1, 6, 2, 8], seen="the front and the right side")
    F, L = wall(7.9), left(9.0)
    b = along(0, 7.9, 0, 9.0, 8.25, 10.05, 8.2, 4.85, white, tile, "#7d463c", l=.3, r=0, o=.35) + [slab(3.3, 7.9, 9.0, 10.9, LOW, 6.2, white)] + slope(3.3, 7.9, 9.0, 10.9, 6.6, 6.15, tile, over=(.1, .2)) + foot((F, L), .75, base)
    b += lit(F, [(5.5, 2.2, 4.85, 6.35, 3), (2.4, 2.1, 5.2, 6.37, 3), (5.5, 2.2, 1.95, 3.3, 3), (2.55, 2.2, 1.95, 3.25, 3)], WHITE, sill="#d8d2c6") + leaf(F, 1.8, .7, 3.95, 6.35, WHITE, None, ((.15, .85, .1, .92),))
    b += deck(.25, 4.6, 3.85, 1.0, "iron", "#c9c2b6", "#d9d2c4") + [slab(t, t + .18, -.9, 0, 3.45, 3.69, "#e3ddd0") for t in (.6, 2.3, 4.0)] + dish(2.7, -1.0, 5.1, .36) + pipes([(.08, -.1)], 8.1, rust) + lit(L, [(3.2, .95, 7.65, 8.7, 1), (5.9, .85, 7.65, 8.7, 1)], WHITE, sill="#c9c4ba")
    b += cypress(5.65, -1.5, 2.1, 7.2, ("#4d6a34", "#58763c", "#42602e")) + lane((-1.6, -4.4), (7.5, -4.4), "iron", "#a8604e", None, ("#a89a8c", .2), 1.15, 2.6) + thujas((-1.4, .6), (-1.4, 8.4), 4, 1.7, 4.6) + stack(6.4, 4.8, 9.8, 10.9, "#c0705a", .7, .5)
    b += lit(back(7.9, 9.0), [(6.4, 1.4, 6.7, 7.7, 2)], WHITE) + lit(back(7.9, 10.9, 3.3), [(2.2, 1.5, 4.2, 5.5, 2), (2.2, 1.5, 1.8, 3.1, 2)], WHITE)
    put("244850494", "Lewa połowa białego bliźniaka za tują, ul. Nadrzeczna 4", "the left half of the pair, mirrored: a balcony of plain pale iron with a small dish, a tall narrow thuja that hides the inner windows, more thujas along its left side. Drawn anew in this round: the earlier model stood a metre and a half too low beside its other half. The left wall and the back are guessed after the right one.",
        [22.9826887, 53.8469519], 7.9, 11.0, colors(white, tile, WHITE, base), b, cap=[1, 7, 2, 8], seen="the front")

    put = writer(street, "ulica Nadrzeczna", "2024-08")
    white, wood, slate, rib, brown = "#e9e6df", "#c08a50", "#4a5058", "#3f454c", "#7a4a2c"
    F, R, B, L = wall(12.8), side(12.8, 8.7), back(12.8, 8.7), left(8.7)
    b = along(0, 12.8, 0, 8.7, 3.55, 6.6, 3.55, 4.35, white, slate, rib, l=.55, r=.55, o=.55, step=.55)
    for line, wide in ((R, 8.7), (L, 8.7)):                                      # larch boards from the eave up in both gables
        b += [face(line, [(0, 2.75), (wide, 2.75), (wide, 3.5), (wide / 2, 6.5), (0, 3.5)], wood, out=.03)] + [on(line, max(.05, (y - 3.5) * 1.42), min(wide - .05, wide - (y - 3.5) * 1.42), y, y + .03, "#a87440", out=.042) for y in (3.0, 3.3, 3.6, 3.95, 4.3, 4.65, 5.0, 5.35, 5.7)]
    b += porch(4.7, 8.3, 2.1, 2.75, 4.15, wood, slate, rib=rib, deep=1.9, over=.4) + [slab(4.7, 4.86, -2.1, 0, 2.55, 2.75, wood), slab(8.14, 8.3, -2.1, 0, 2.55, 2.75, wood), slab(4.5, 8.5, -2.2, 0, 0, .16, "#a8a298")] + leaf(F, 5.6, 1.05, .16, 2.3, "#8a5a34", "#6b4428") + lit(F, [(7.4, .9, 1.0, 2.35, 1), (10.6, 1.6, .95, 2.35, 2), (2.2, 1.6, .95, 2.35, 2)], brown)
    b += lit(R, [(2.0, 1.2, .95, 2.3, 2), (6.3, 1.2, .95, 2.3, 2)], WHITE) + lit(L, [(4.3, 1.2, .95, 2.3, 2)], WHITE) + lit(B, [(2.4, 1.5, .95, 2.3, 2), (6.4, 2.0, .1, 2.3, 2), (10.4, 1.5, .95, 2.3, 2)], brown)
    b += [on(((9.0, -.6), (12.9, -.6)), 0, 3.9, 3.4, 3.62, "#33383e", out=.05)] + pipes([(12.6, -.12)], 3.2, "#33383e") + stack(3.0, 5.6, 5.6, 6.9, "#5a5a5a", .6, .5)
    b += thujas((8.8, -2.6), (13.4, -2.6), 6, 1.1, 2.3) + clump(2.4, -2.4, 2.6, 2.6, "#8a9a48", "#a0ae5c")
    put("1126997533", "Dom z modrzewiowymi szczytami, ul. Nadrzeczna 84", "a new single-storey house, off-white below and boarded in golden larch in its gables, under one steep roof of anthracite standing seam; a gabled porch on bracketed timber posts shelters the door. A hedge hides the wall below the eave: the windows there, the left gable and the back are guessed.",
        [22.9747190, 53.8519442], 12.8, 8.7, colors(white, slate, brown, "#a8a298", chimney="#5a5a5a"), b, cap=[2, 11, 2, 6.5], seen="the porch, the roof and the right gable")

    put = writer(street, "ulica Kwaśna", "2024-08")
    brick, block, grey, straw, wood = "#d5cdbd", "#dcdad4", "#8f8d88", "#c2ab84", "#5f564e"
    L, F = ((7.6, 12.9), (7.6, 2.0)), wall(13.3, 2.0, 7.6)
    b = [across(7.6, 13.3, [(2.0, LOW), (12.9, LOW), (12.9, 4.5), (2.0, 4.45)], grey)] + slope(7.6, 13.3, 2.0, 12.9, 4.45, 4.5, "#6f5a50", over=(.12, .15), thick=.14)
    b += [on(L, 0, 10.9, 2.3, 4.42, brick, out=.03), on(L, 0, 10.9, 0, 2.3, block, out=.03)] + joints(L, 0, 10.9, [2.4 + .16 * k for k in range(12)], "#bdb4a4", .04, .02) + blockwork(L, 0, 10.9, .1, 2.3, "#c0beb6", .3, .55, .04) + blockwork(F, 0, 5.7, .1, 4.4, "#7d7b76", .25, .5, .02) + lit(L, [(3.6, .25, 1.6, 2.2, 1)], DARK)
    b += pent(7.6, 13.3, 0, 2.0, 1.85, 2.35, straw, "#9d988e", over=(.1, .15), step=.3) + blockwork(wall(13.3, 0, 7.6), 0, 5.7, .1, 1.8, "#a89270", .14, .3, .02) + [on(wall(13.3, 0, 7.6), 2.0, 5.4, .05, 1.7, "#4a443e", out=.03)]
    b += pent(0, 7.5, 12.9, 16.9, 2.35, 2.2, "#a39c92", "#8f8b84", axis="d", over=(.15, .2)) + planks(wall(7.5, 12.9), 0, 7.4, 0, 2.2, (wood, "#6d645a")) + pent(7.6, 12.9, 12.9, 16.4, 2.85, 2.45, grey, "#8f8b84", over=(.1, .15)) + pent(7.6, 11.3, 16.4, 19.2, 2.3, 2.0, wood, "#8f8b84", over=(.1, .15))
    b += clump(3.0, 11.2, 3.0, 2.0, "#7d8f4a", "#6b8038") + clump(11.6, -1.4, 2.4, 1.3, "#5d7a3c", "#6d8a48")
    put("439609736", "Warsztat za łąką, ul. Kwaśna", "a tall flat-roofed workshop that grew piece by piece: pale brick over a course of whitewashed blocks towards the meadow, bare grey blocks towards the lane, a lean-to of straw-coloured brick before it and low sheds with weathered planks behind. The far sides, turned to the yards, are guessed.",
        [22.9774328, 53.8490022], 13.6, 19.3, colors(grey, "#6f5a50", DARK, block), b, cap=[8, 12.5, 3, 12], seen="the two blind walls towards the meadow")

    put = writer(street, "ulica Nadrzeczna", "2024-08")
    red, plank, pitch_, dark, straw = "#8a4a34", "#6f3a2a", "#a39e92", "#46302a", "#b9744e"
    F, L = wall(9.7), left(15.0)
    b = gable(0, 9.7, 0, 15.4, 3.4, 4.35, 2.95, 4.8, red, pitch_, "#8f8a80", f=.35, k=.2, l=.5, r=.3, step=.3) + joints(F, 0, 9.7, [.3 + .3 * k for k in range(9)], plank, .02, .03) + joints(L, 0, 15.0, [.3 + .3 * k for k in range(10)], plank, .02, .03)
    b += lit(L, [(6.0, 1.3, .15, 1.55, 2), (8.1, .9, .2, 1.55, 1)], WHITE, case=dark, wide=.1) + leaf(L, 11.6, 1.0, .1, 2.0, "#3f2a24", dark) + lit(F, [(2.0, 1.8, 1.0, 1.95, 3), (6.9, 1.4, 1.0, 1.95, 2)], WHITE, case=dark, wide=.1) + [on(F, 0, .16, 0, 3.3, dark, out=.05), on(L, 14.84, 15.0, 0, 3.3, dark, out=.05)]
    b += stack(1.9, 6.6, 3.7, 5.0, straw, .8, .6, pattern="brick") + [slab(2.6, 6.2, -2.4, .0, 2.55, 2.68, "#8a5a44")] + [slab(t, t + .16, -2.3, -2.14, 0, 2.55, dark) for t in (2.7, 5.9)]
    b += [q for k in range(9) for q in ([slab(-5.2 + .5 * k, -4.75 + .5 * k, -5.4, -4.2, .02 + .42 * j, .42 + .42 * j, ("#c99a62", "#b8864f", "#d6ab74")[(j + k) % 3]) for j in range(3 if k < 7 else 2)])]
    put("439610310", "Brązowy warsztat z drewnem, ul. Nadrzeczna", "a low workshop behind the brown house, clad in the same red-brown boards, under a flat gable of corrugated sheet; two tall white windows and a dark door in the long wall, a chimney of orange brick, a stack of sawn logs in the yard. The right wall and the back are guessed.",
        [22.9825009, 53.8472735], 9.7, 15.9, colors(red, pitch_, WHITE, dark, chimney=straw), b, cap=[1.5, 8, 2, 13], seen="the front and the left side")


def turystyczna(street):
    """The grocery beside the market hall and the block of flats by the lake road."""
    put = writer(street, "ulica Turystyczna", "2013-08")
    sand, brown, cream, dark, taupe = "#d8b57c", "#a06a50", "#e6d3a8", "#4d3b36", "#9c8a78"
    F, R = wall(12.9), side(12.9, 25.2)
    b = [slab(0, 12.9, 0, 11.0, LOW, 4.6, sand)] + slope(3.8, 12.9, .3, 25.2, 4.55, 4.45, "#7a7672", over=(0, .1)) + [body([(3.8, LOW), (12.9, LOW), (12.9, 5.5), (3.8, 4.1)], 11.0, 25.2, "#d9d8d2"), body([(3.8, 4.4), (12.9, 4.4), (12.9, 5.45), (3.8, 4.5)], .4, 11.0, "#d9d8d2")] + slope(3.8, 12.9, .3, 25.3, 4.5, 5.5, "#8a8884", axis="t", over=(0, .15))
    b += [slab(-.05, 12.95, -.12, .3, 4.6, 4.75, dark), on(R, 0, 25.2, 0, 4.5, "#d9d8d2", out=.015), on(F, 0, 12.9, .75, 4.55, sand, out=.015, pattern="brick"), on(F, 0, 12.9, 0, .95, brown, out=.03, pattern="brick"), on(F, 1.2, 9.4, 2.1, 4.5, cream, out=.04)]
    arch = [(round(6.95 + 1.55 * x, 3), round(4.1 + .95 * y, 3)) for x, y in ((-1, 0), (1, 0), (.92, .38), (.7, .7), (.38, .92), (0, 1), (-.38, .92), (-.7, .7), (-.92, .38))]
    b += [face(F, arch, cream, out=.06, near=-.3), face(F, [(5.35, 4.1), (8.55, 4.1), (8.3, 4.75), (7.8, 5.05), (6.95, 5.2), (6.1, 5.05), (5.6, 4.75)], dark, out=.0, near=-.32)]
    b += [on(F, 5.5, 8.4, 0, 2.95, "#5a4a42", out=.05), face(F, [(5.5, 2.95), (8.4, 2.95), (8.1, 3.4), (7.55, 3.66), (6.95, 3.75), (6.35, 3.66), (5.8, 3.4)], "#cdb98c", out=.05)] + leaf(F, 7.0, 1.7, .05, 2.25, WHITE, None, ((.06, .46, .05, .95), (.54, .94, .05, .95))) + lit(F, [(7.0, 1.9, 2.35, 2.9, 1)], dark)
    for s, w, y0, y1 in ((2.42, 1.6, 2.3, 3.2), (5.1 - .05, 1.65, 2.3, 3.2), (10.55, 1.65, .95, 3.2)):
        b += [on(F, s - w / 2 - .28, s + w / 2 + .28, y0 + (.35 if y0 > 1 else .75), y1 + .15, taupe, out=.055), face(F, [(s - w / 2 - .28, y1 + .15), (s + w / 2 + .28, y1 + .15), (s + w / 4, y1 + .5), (s - w / 4, y1 + .5)], taupe, out=.055)] + lit(F, [(s, w, y0, y1, 1)], WHITE, out=.06)
    b += [on(back(12.9, 25.2, 3.8), 3.4, 5.6, .05, 2.6, "#7a7672", out=.04)] + grid(((2.6, -1.4), (5.6, -1.4)), 0, 3.0, 0, .55, "iron", "#5a5450")
    put("783033413", "Sklep z łukiem nad wejściem, ul. Turystyczna 35", "a flat grocery built on to the market hall: yellow brick over a brown brick foot, a cream field with three windows in taupe surrounds, and over the recessed entrance the parapet rises in a low arch. Names and advertisements are left out. Its long blind side wall is pale render; the back is guessed. Street View of August 2013 is the last that shows it clearly.",
        [23.0264669, 53.8533992], 12.9, 25.2, colors(sand, "#8a8884", WHITE, brown), b, cap=[4.5, 12, 2, 24], seen="the front and the right side")

    put = writer(street, "aleja Kardynała Wyszyńskiego", "2024-09")
    beige, pale, ochre, edge = "#d8cab2", "#ebe7dc", "#c9a878", "#5f5048"
    F, R, B, L = wall(10.6, 0, .5), side(11.1, 17.0), back(11.1, 17.0, .5), ((.5, 17.0), (.5, 0))
    b = [slab(.5, 11.1, 0, 17.0, LOW, 10.4, beige), slab(.38, 11.22, -.12, 17.12, 10.4, 10.62, edge), slab(3.0, 6.6, 6.6, 10.2, 10.6, 12.2, beige), slab(2.9, 6.7, 6.5, 10.3, 12.2, 12.32, edge), slab(4.0, 6.0, 6.0, 8.2, 12.2, 13.8, pale), slab(3.9, 6.1, 5.9, 8.3, 13.8, 13.92, edge), on(R, 0, 17.0, 1.6, 10.35, pale, out=.015)] + foot((F, R, B, L), 1.6, ochre)
    rows = ((7.6, 9.0), (4.85, 6.25), (2.1, 3.5))
    for y0, y1 in rows:
        b += lit(R, [(1.75, 1.5, y0, y1, 2), (4.5, 1.5, y0, y1, 2), (7.4, 1.4, y0, y1, 2), (10.5, 1.5, y0, y1, 2)], WHITE, sill="#bdb09a") + leaf(R, 14.6, 1.5, y0 - .75, y1, WHITE, None, ((.08, .46, .06, .94), (.54, .92, .06, .94)))
        b += lit(F, [(1.65, 1.4, y0, y1, 2)], WHITE, sill="#bdb09a") + leaf(F, 7.6, 1.5, y0 - .75, y1, WHITE, None, ((.08, .46, .06, .94), (.54, .92, .06, .94))) + lit(L, [(17.0 - s, 1.4, y0, y1, 2) for s in (2.2, 5.4, 11.6, 14.8)], WHITE, sill="#bdb09a") + lit(B, [(2.4, 1.4, y0, y1, 2), (8.2, 1.4, y0, y1, 2)], WHITE, sill="#bdb09a")
        b += deck(6.9, 9.3, y0 - .8, 1.05, "iron", "#8f8a82", "#cfc4b0") + [slab(11.1, 12.15, 13.4, 15.9, y0 - .96, y0 - .8, "#cfc4b0")] + grid(((12.1, 13.4), (12.1, 15.9)), 0, 2.5, y0 - .8, .95, "iron", "#8f8a82")
    b += [slab(6.7, 9.5, -1.1, 0, 9.55, 9.62, "#c98a50"), on(L, 7.2, 9.6, 0, 9.2, pale, out=.02)] + leaf(L, 8.4, 1.3, .1, 2.2, "#6d5a4c") + pipes([(11.0, -.1)], 10.3, "#4a443e") + dish(8.0, -1.1, 8.9, .34)
    b += clump(13.4, 8.6, 5.0, 4.6, "#4d6a34", "#5d7a3c") + clump(1.0, -2.2, 3.4, 2.4, "#5d7a3c", "#6d8a48")
    put("198310973", "Blok pod płaskim dachem, al. Wyszyńskiego 8", "a small block of three floors: beige and cream render over an ochre foot, a flat roof with a stepped stair tower and chimney block, one stack of balconies with bent iron rails on the end wall and one on the long wall, a dish on the upper one. The far long side with the entrance and the far end are guessed.",
        [23.0056584, 53.8596815], 11.1, 17.0, colors(beige, edge, WHITE, ochre), b, cap=[2, 10, 2, 15], seen="the west end and the long south wall")


def storczykowa(street):
    """The board shed by the wood, the yard house behind Storczykowa and the three low buildings of one yard at Wypusty 69."""
    put = writer(street, "ulica Storczykowa", "2024-08")
    board, green, pale, red = "#4e3f36", "#3f9a7c", "#d5e2da", "#8a3f34"
    F, R, L = wall(7.2), side(7.2, 5.1), left(5.1)
    b = along(0, 7.2, 0, 5.1, 1.75, 2.6, 1.8, 2.5, board, green, pale, l=.35, r=.35, o=.3, step=.36, thick=.06) + pent(0, 7.2, 5.1, 7.9, 1.8, 1.7, board, "#8f8b84", over=(.1, .15))
    b += planks(F, 0, 7.2, .3, 1.7, (board, "#3f322b")) + planks(R, 0, 5.1, .3, 1.75, ("#5a4940", "#463830")) + planks(L, 0, 5.1, .3, 1.75, ("#5a4940", "#463830")) + foot((F, R, L), .3, red) + [on(F, 0, 7.2, .95, 1.03, "#6a5648", out=.045)] + plankdoor(R, 2.5, 1.2, .05, 1.8, ("#5a4538", "#463830"))
    put("gugik-761694-670796", "Szopa pod zielonym dachem, ul. Storczykowa", "a long shed of dark upright boards on a red-painted foot, under a green roof of sheet with pale ribs; a lower lean-to stands behind it. The door in the right gable is a guess.",
        [22.9788552, 53.8357646], 7.2, 7.9, colors(board, green, DARK, red), b, seen="the front and the right gable")
    beige, roof, brown = "#cfc3ad", "#8a8782", "#4f3f38"
    F, R = wall(9.0), side(9.0, 15.6)
    b = pent(0, 9.0, 0, 15.6, 5.2, 4.25, beige, roof, "#7d7a75", axis="t", over=(.3, .45), step=.6, thick=.12) + [on(((9.45, -.3), (9.45, 15.9)), 0, 16.2, 3.98, 4.24, "#6f6a64", out=.03)]
    b += lit(F, [(7.4, 1.5, 1.2, 2.4, 2), (1.6, 1.2, 1.2, 2.4, 2)], brown) + leaf(F, 4.1, .95, .05, 2.3, brown, None, ((.2, .8, .5, .92),)) + garage(R, 8.8, 2.7, 2.6, brown, "#3d302a") + lit(R, [(11.8, .95, 1.2, 2.3, 1), (13.5, .9, 1.3, 2.65, 2), (3.4, 1.4, 1.2, 2.4, 2)], brown) + pipes([(9.1, .2)], 4.1, brown)
    b += [slab(10.6, 10.68, 9.0, 9.08, 0, 2.9, "#4a4a4a"), slab(10.62, 10.66, 8.55, 9.55, 2.6, 3.25, "#e6e6e2")] + thujas((11.6, 1.0), (11.6, 6.0), 4, 1.2, 2.2)
    b += lit(left(15.6), [(3.0, 1.3, 1.4, 2.7, 2), (11.5, 1.3, 1.4, 2.7, 2)], brown) + lit(back(9.0, 15.6), [(2.5, 1.3, 1.3, 2.6, 2), (6.5, 1.3, 1.3, 2.6, 2)], brown)
    put("1085184720", "Dom w podwórzu z boiskiem, ul. Storczykowa", "a beige yard building under one slope of grey sheet that falls to the drive, brown windows and a brown garage door, a basketball board before its long wall. Seen between the houses: the left half of the front, the left wall and the back are guessed.",
        [22.9739588, 53.8360083], 9.0, 15.7, colors(beige, roof, brown, "#a59a88"), b, cap=[1, 8, 2, 13], seen="the front and the right side")

    # Wypusty 69: three pieces of one yard
    put = writer(street, "ulica Wypusty and ulica Storczykowa", "2024-08")
    tan, chalk, sheet_, rust, wood, brick, umber = "#96705a", "#efede8", "#b9b8b3", "#a5523f", "#5a3b2e", "#b8745c", "#6a4a3c"
    F, B, L = wall(13.1), back(13.1, 5.4), left(5.4)
    b = [across(0, 13.1, [(0, LOW), (5.4, LOW), (5.4, 5.35), (0, 3.55)], tan), slab(0, 13.1, 5.38, 5.44, LOW, 5.4, chalk)] + slope(0, 13.1, 0, 5.4, 3.55, 5.35, sheet_, "#a89f94", over=(.05, .3), step=.5) + [on(L, 0, 5.4, 0, 3.5, brick, out=.02), face(L, [(0, 3.5), (5.4, 3.5), (0, 5.35)], brick, out=.02), slab(-.05, 13.15, 5.36, 5.5, 5.36, 5.5, umber)]
    b += lit(F, [(9.5, .65, 2.75, 3.25, 1), (4.4, .65, 2.75, 3.25, 1)], wood) + lit(F, [(9.5, 1.35, 1.0, 2.2, 3)], wood, sill="#7a5a48") + [on(F, 7.45, 8.7, .05, 2.3, "#d9cba8", out=.04)] + lit(F, [(8.1, .8, 1.1, 2.0, 1)], wood, out=.06) + planks(F, 4.9, 7.1, .05, 2.3, (wood, "#46302a")) + lit(F, [(2.4, 1.3, 1.0, 2.2, 2)], wood)
    b += [slab(10.4, 12.7, -1.0, 0, LOW, 2.05, "#cdb797")] + slope(10.0, 12.95, -1.25, 0, 2.05, 2.95, rust, "#8a4030", over=(0, 0), step=.4) + lit(wall(12.7, -1.0, 10.4), [(1.15, .8, .9, 1.7, 1)], rust)
    b += [slab(4.1, 7.8, 5.4, 8.0, LOW, 2.75, chalk)] + slope(2.8, 8.7, 5.44, 8.3, 3.55, 2.95, "#6f4f42", "#5d4136", over=(0, 0), step=.45, thick=.1) + [slab(2.95, 3.07, 8.05, 8.17, 0, 2.95, umber), slab(8.45, 8.57, 8.05, 8.17, 0, 2.95, umber)] + lit(B, [(3.0, .85, 1.0, 2.05, 1), (11.2, 1.2, 1.0, 2.2, 2)], WHITE) + leaf(back(7.8, 8.0, 4.1), 1.9, .95, .1, 2.2, "#8a5a40") + pipes([(4.6, 8.1)], 2.9, umber)
    b += lane((3.4, 11.6), (13.6, 10.6), "pales", "#a86a3a", None, None, 1.2, 2.4) + clump(2.0, 9.6, 2.2, 1.5, "#7d9a7c", "#8fae90") + clump(.6, 9.4, 1.8, 1.8, "#5d7a3c", "#7a9048") + stack(9.4, 5.0, 5.2, 6.2, "#b8a898", .6, .5) + clump(11.9, -2.3, 2.0, 1.9, "#8f9a48", "#7a8a3c")
    put("439564935", "Długi budynek z dachem na dwa podwórza, ul. Storczykowa", "the long half of a yard building: tan render with brown doors under a slope of old pale sheet towards Wypusty, a small porch under rust-red sheet; to Storczykowa a tall blank white wall with a brown lean-to on posts and a terracotta end wall. The openings hidden by the neighbour's house and by shrubs are guessed.",
        [22.9843388, 53.8355916], 13.1, 8.0, colors(tan, sheet_, WHITE, "#8a6f5c"), b, cap=[1, 12, 1.5, 4.8], seen="the right half of the front, the back and the left end")
    olive = "#7d7469"
    F = wall(12.4)
    b = pent(0, 10.3, 0, 5.4, 4.4, 6.0, olive, "#c4c3bd", "#a9a8a2", over=(.05, .3), step=.45) + pent(10.3, 12.4, 1.1, 5.4, 3.2, 2.4, olive, "#a9a8a2", over=(.05, .15))
    b += [on(F, 1.3, 3.95, .1, 2.35, "#d9d3c6", out=.03)] + [on(F, 1.4, 3.85, .1, 2.25, "#2f2421", out=.04)] + planks(F, 1.4, 3.85, .12, 2.25, ("#3f302c", "#2f2421")) + lit(F, [(4.85, 1.2, 1.15, 2.2, 1), (5.95, .95, 2.75, 3.6, 1)], WHITE, case="#e6e3da", wide=.08) + lit(F, [(2.9, 1.1, 3.35, 3.85, 2)], DARK) + lit(F, [(8.6, 1.3, 1.1, 2.3, 2)], WHITE) + pipes([(.1, -.1)], 4.2, "#9a9a96") + leaf(F, 7.0, .95, .05, 2.2, "#4a3a33")
    b += [on(F, 4.0, 4.4, 3.2, 3.5, "#4a3a33", out=.06)] + clump(.2, -1.9, 2.3, 2.6, "#93a048", "#7f8f40") + lit(side(12.4, 5.4), [(3.2, .8, 1.2, 2.0, 1)], WHITE)
    put("439564880", "Oliwkowy garaż w podwórzu, ul. Wypusty 69", "the right-hand piece of the yard: olive-grey render, brown garage doors in a pale frame, small white windows, a slope of light sheet running up to the taller piece behind it. Its right part hides behind the front house and is guessed.",
        [22.9843663, 53.8357051], 12.4, 5.4, colors(olive, "#c4c3bd", WHITE, "#6d655b"), b, cap=[1, 9, 1.5, 4.8], seen="the left half of the front")
    ochre = "#b99763"
    F, R, L, B = wall(10.0), side(10.0, 5.2), left(5.2), back(10.0, 5.2)
    b = [across(0, 10.0, [(0, LOW), (5.2, LOW), (5.2, 6.05), (0, 7.75)], ochre)] + slope(0, 10.0, 0, 5.2, 7.75, 6.05, "#6f5a50", over=(.2, .25), thick=.14) + lit(R, [(2.0, .8, 4.6, 5.9, 1), (3.8, .8, 4.4, 5.4, 1), (2.0, 1.2, 1.4, 2.7, 2)], WHITE) + lit(B, [(2.2, 1.3, 3.9, 5.2, 2), (5.0, 1.3, 3.9, 5.2, 2), (7.8, 1.3, 3.9, 5.2, 2), (2.2, 1.3, 1.2, 2.5, 2), (7.8, 1.3, 1.2, 2.5, 2)], WHITE) + lit(L, [(2.6, 1.0, 1.2, 2.4, 1), (2.6, 1.0, 4.3, 5.4, 1)], WHITE) + leaf(B, 5.0, 1.0, .1, 2.3, "#6d4a3a")
    b += [on(F, 0, 10.0, 7.45, 7.75, "#6a4f40", out=.12)] + stack(6.6, .8, 7.4, 8.7, "#9a5a44", .8, .5)
    put("bdot-64a22e41-f232-4ebe-b31f-ed2f21aa8b7c", "Ochrowy dom pod skośnym dachem, ul. Wypusty 69", "the tall narrow piece behind the garage: ochre render under one slope that falls away from Wypusty, its upper wall blank over the lower roof, one window in the end towards Chreptowicza. The lower floor and the garden side are guessed.",
        [22.9842819, 53.8356988], 10.0, 5.2, colors(ochre, "#6f5a50", WHITE, "#8a7a62"), b, cap=[1, 9, 1, 4], seen="the upper part of the front and the right end")


def ziemianska(street):
    """Three single-family houses on Ziemiańska and Żniwna."""
    put = writer(street, "ulica Ziemiańska", "2013-05")
    amber, umber, tile, rib, stone = "#c98a4a", "#7d4a30", "#c0533f", "#a8442f", "#6d5346"
    F, M, B, R = wall(4.9, 0, .5), wall(9.9, 6.0), back(9.9, 10.4), ((9.9, 6.0), (9.9, 10.4))
    b = [slab(.5, 4.9, 0, 6.2, LOW, 2.95, amber)] + gable(0, 9.9, 6.0, 10.4, 3.4, 6.05, 3.3, 5.1, amber, tile, rib, f=.7, k=.4, l=.4, r=.6, step=.33, trim="#a5452f") + [tent([(.0, -.5), (5.4, -.5), (5.4, 6.2), (.0, 6.2)], [(2.7, 2.6), (2.7, 6.2)], 2.75, 4.4, tile)]
    b += slope(4.9, 6.9, 4.1, 6.0, 2.85, 3.3, tile, rib, over=(.1, .1), step=.33) + [slab(6.6, 6.85, 4.3, 4.55, .3, 2.85, umber), slab(4.9, 7.2, 4.0, 6.0, 0, .3, "#a8917c")] + steps(5.0, 7.0, 3.2, 4.0, .3, 2, "#a8917c")
    b += [on(F, 0, 4.4, 0, 1.55, stone, out=.03), on(M, 4.9, 6.9, .3, 2.7, umber, out=.03)] + garage(F, 2.75, 2.2, 2.45, "#7a4a32", "#5f3a28") + leaf(M, 5.75, 1.0, .3, 2.45, "#5a3422", None, ((.35, .65, .4, .85),)) + lit(M, [(5.6, 1.05, 4.05, 5.0, 1), (8.6, 1.05, 1.5, 2.8, 1)], "#7a4a32") + lit(R, [(2.2, 1.3, 1.3, 2.6, 2)], "#7a4a32") + lit(B, [(2.0, 1.4, 1.2, 2.6, 2), (7.6, 1.4, 1.2, 2.6, 2), (4.9, 1.2, 4.1, 5.1, 2)], "#7a4a32") + leaf(B, 4.8, 1.8, .2, 2.5, "#6d4530", None, ((.06, .46, .1, .92), (.54, .94, .1, .92))) + lit(((.5, 6.0), (.5, 0)), [(3.0, 1.0, 1.3, 2.3, 1)], "#7a4a32")
    b += stack(3.4, 6.7, 4.6, 6.75, "#c99a52", .75, .6, pattern="brick") + dish(3.9, -.2, 5.6, .4, line=M) + pipes([(.55, -.1), (4.8, -.1)], 2.7, "#6d4030") + [slab(8.0, 9.4, 4.9, 5.3, .4, .5, "#a5452f"), slab(8.0, 9.4, 5.3, 5.36, .5, .95, "#a5452f")] + foot((M, R), .3, stone)
    b += lane((-1.0, -7.0), (10.4, -7.0), "iron", "#5a3c30", None, None, 1.25, 2.3) + cypress(-.6, -2.6, .8, 1.3) + cypress(10.8, 3.2, .9, 1.9)
    put("440236532", "Pomarańczowy dom z garażem, ul. Ziemiańska", "a warm orange house under red tiles: the garage steps out to the street beneath its own hipped roof, the door stands in the corner behind it on two steps, the gable rises beyond with an attic window, a dish and a chimney of yellow brick; a foot of brown stone, a drive of setts behind a curved iron fence. The sides and the back are guessed.",
        [22.9623114, 53.8377781], 9.9, 10.4, colors(amber, tile, "#7a4a32", stone, chimney="#c99a52"), b, cap=[1, 8.5, 7, 9.6], seen="the front")

    put = writer(street, "ulica Ziemiańska and ulica Żniwna", "2024-09")
    white, slate, rib, soffit, concrete = "#f0ede5", "#474c51", "#3b4044", "#3a3d40", "#a9a69f"
    F, L, R, B = wall(8.3), ((0, 7.4), (0, 0)), side(8.3, 7.4), back(9.3, 11.3, -1.0)
    b = gable(-1.0, 9.3, 0, 11.3, 4.2, 8.75, 4.2, 4.15, white, slate, rib, f=.9, k=.4, l=.8, r=.8, step=.34, trim=soffit)
    b[0] = body([(0, LOW), (8.3, LOW), (8.3, 5.05), (4.15, 8.7), (0, 5.05)], 0, 11.3, white)
    b += [slab(-1.0, 0, 7.4, 11.3, LOW, 4.1, white), slab(8.3, 9.3, 7.4, 11.3, LOW, 4.1, white), slab(-1.0, -.7, .3, .6, .4, 4.1, white), slab(9.0, 9.3, .9, 1.2, .3, 4.1, white), slab(-1.4, 0, 0, 7.4, 0, .4, concrete), slab(8.3, 9.7, .6, 7.4, 0, .3, concrete)]
    b += [on(F, 1.4, 6.95, 6.35, 6.5, soffit, out=.05)] + lit(F, [(2.65, 1.3, 3.9, 6.1, 2), (5.8, 1.3, 3.9, 6.1, 2)], soffit) + lit(F, [(4.35, 1.75, 1.3, 3.0, 1)], soffit) + [on(F, 6.75, 8.35, 1.65, 3.05, soffit, out=.06), on(R, -.05, 1.5, 1.65, 3.05, soffit, out=.06), on(F, 6.9, 8.25, 1.78, 2.92, "#5d676c", out=.075), on(R, .1, 1.4, 1.78, 2.92, "#5d676c", out=.075)]
    b += lit(L, [(3.4, 2.6, .5, 2.7, 3)], soffit) + leaf(((-1.0, 11.3), (-1.0, 7.4)), 2.6, 1.0, .4, 2.5, soffit) + lit(((-1.0, 11.3), (-1.0, 7.4)), [(1.2, .6, 1.3, 2.4, 1)], soffit) + lit(R, [(4.8, 1.8, .4, 2.6, 2)], soffit) + lit(((9.3, 7.4), (9.3, 11.3)), [(2.0, 1.2, 1.2, 2.5, 2)], soffit) + lit(B, [(3.0, 1.6, 1.2, 2.6, 2), (7.2, 1.6, 1.2, 2.6, 2), (3.8, 1.2, 4.2, 5.8, 2), (6.4, 1.2, 4.2, 5.8, 2)], soffit)
    b += [on(F, s, s + .12, 3.3, 3.55, DARK, out=.12) for s in (2.05, 5.7)] + stack(1.4, 8.4, 6.0, 8.1, "#3f4448", .6, .5) + slope(6.0, 7.1, 3.0, 3.8, 6.85, 5.75, "#8fa0ab", axis="t", over=(0, 0), thick=.18) + slope(1.4, 2.4, 4.2, 5.0, 5.95, 7.0, "#8fa0ab", axis="t", over=(0, 0), thick=.18) + foot((F, R, L), .45, concrete) + grid(((-1.4, 5.2), (-1.4, .1)), 0, 5.1, .35, .7, "boards", "#e6e2d8")
    b += pipes([(8.45, .3)], 3.9, soffit) + lane((-1.6, -4.6), (9.4, -4.6), "iron", "#4a4e52", None, None, 1.3, 2.5)
    put("1223695386", "Biały dom z oknem na rogu, ul. Żniwna 8", "a new house with its gable to the street: cream render, tall dark windows upstairs, one window that turns the front corner, and a steep anthracite roof drawn down on both sides over a terrace and a side porch on square posts; a dark board marks the collar of the gable. The back is guessed.",
        [22.9648873, 53.8367764], 9.3, 11.3, colors(white, slate, soffit, concrete, chimney="#3f4448"), b, cap=[1.5, 7, 2, 10], seen="the front, the left side and the corner of the right side")

    put = writer(street, "ulica Ziemiańska", "2013-05")
    lemon, tile, rib, umber, pale = "#d9c56a", "#b5503f", "#9a4030", "#7d5038", "#efe9c8"
    F, R, L, B = wall(12.2), side(12.2, 10.2), left(10.2), back(12.2, 10.2)
    b = along(0, 12.2, 0, 10.2, 3.3, 6.25, 3.3, 5.0, lemon, tile, rib, l=.55, r=.55, o=.55, step=.33) + [on(R, 0, 10.2, 0, 3.25, pale, out=.015), face(R, [(0, 3.25), (10.2, 3.25), (10.2, 3.3), (5.0, 6.2), (0, 3.3)], pale, out=.015)]
    b += [body([(3.6, 2.35), (8.4, 2.35), (8.4, 2.75), (6.0, 4.85), (3.6, 2.75)], -1.5, 1.4, lemon)] + slope(3.1, 6.0, -1.9, 2.6, 2.32, 4.9, tile, rib, axis="t", over=(0, 0), step=.33, thick=.12) + slope(6.0, 8.9, -1.9, 2.6, 4.9, 2.32, tile, rib, axis="t", over=(0, 0), step=.33, thick=.12) + [slab(t, t + .3, -1.45, -1.15, .3, 2.4, umber) for t in (3.65, 8.05)] + [slab(3.5, 8.5, -1.6, 0, 0, .3, "#a8917c")]
    b += [on(F, 1.35, 3.6, .05, 2.2, "#4f3a30", out=.05), on(F, 4.3, 8.3, .3, 2.35, "#9a6a44", out=.02)] + leaf(F, 6.2, 2.1, .3, 2.35, umber, None, ((.06, .2, .3, .85), (.8, .94, .3, .85))) + lit(F, [(4.9, .7, 1.1, 2.3, 1)], umber) + lit(F, [(10.1, 2.0, .95, 2.3, 4)], WHITE, sill="#a8917c") + lit(R, [(5.0, .95, 3.9, 5.2, 2), (5.6, .95, 1.2, 2.45, 2)], WHITE) + lit(L, [(5.2, .95, 3.9, 5.2, 2), (2.6, 1.2, 1.0, 2.4, 2)], WHITE) + lit(B, [(2.2, 1.5, 1.0, 2.4, 2), (5.8, 1.9, .2, 2.4, 2), (9.6, 1.5, 1.0, 2.4, 2)], WHITE)
    b += foot((F, R, L), .35, "#a08a72") + stack(6.1, 5.6, 5.7, 6.95, "#a5503f", .7, .5) + pipes([(.15, -.12), (12.05, -.12)], 3.1, umber) + [q for t in (8.9, 9.8, 10.7, 11.6) for q in clump(t, -.7, .8, .6, "#5d8a40", "#d9d3a0")]
    put("1107489304", "Żółty dom z gankiem w szczycie, ul. Ziemiańska 12", "a yellow single-storey house beneath a long red tiled roof; a wide gable on two brown posts steps out over the double door, a garage opens to its left, a window of four lights stands to its right; the right end is paler, with two small windows one above the other. The left end and the back are guessed.",
        [22.9629462, 53.8376800], 12.2, 10.2, colors(lemon, tile, WHITE, "#a08a72", chimney="#a5503f"), b, cap=[1.5, 10.5, 2, 8], seen="the front and the right end")


def wypusty(street):
    """Wypusty from the corner of Bluszczowa outwards."""
    put = writer(street, "ulica Wypusty and ulica Bluszczowa", "2024-08")
    white, red, rib, under, iron = "#eff0ef", "#c4483a", "#ab3a2e", "#5a2f2a", "#3f4048"
    F, G, L, R = wall(9.2, 0, 4.9), wall(4.9, 1.4, .2), ((.2, 10.0), (.2, 1.4)), side(9.2, 10.0)
    b = [slab(.2, 9.2, 1.4, 10.0, LOW, 6.3, white), slab(4.9, 9.2, 0, 1.45, LOW, 6.3, white)] + [across(4.9, 9.2, [(0, 6.25), (10.0, 6.25), (10.0, 7.85), (5.0, 9.8), (0, 7.75)], white)] + slope(4.4, 9.6, -.45, 5.0, 7.6, 9.9, red, rib, over=(0, 0), step=.4) + slope(4.4, 9.6, 5.0, 10.4, 9.9, 7.65, red, rib, over=(0, 0), step=.4)
    b += [body([(1.6, 6.2), (4.95, 6.2), (4.95, 8.3), (3.4, 10.75), (1.6, 7.3)], 1.4, 10.0, white), body([(.2, 6.2), (1.62, 6.2), (1.62, 7.3), (.2, 6.5)], 1.4, 10.0, white)]
    for lo, c, r in ((0, red, rib), (-.13, under, None)):                        # the steep hood, boarded dark below
        b += slope(-.9, 1.6, .7, 10.4, 5.95 + lo, 7.4 + lo, c, r, axis="t", over=(0, 0), step=.4, thick=.11) + slope(1.6, 3.4, -.5, 10.4, 7.4 + lo, 10.95 + lo, c, r, axis="t", over=(0, 0), step=.4, thick=.11) + slope(3.4, 5.25, -.5, 10.4, 10.95 + lo, 7.9 + lo, c, r, axis="t", over=(0, 0), step=.4, thick=.11)
    b += slope(1.75, 3.35, 5.8, 10.45, 7.95, 11.05, red, rib, axis="t", over=(0, 0), step=.4, thick=.1) + [on(G, 2.95, 3.45, 8.4, 9.1, "#4a5055", out=.04)]
    b += [slab(2.3, 4.9, 0, 1.4, y - .18, y, "#d9d6ce") for y in (5.3, 2.75)] + [q for y in (5.3, 2.75) for q in grid(((2.35, .06), (4.88, .06)), 0, 2.5, y, 1.0, "iron", iron) + grid(((2.35, 1.4), (2.35, .06)), 0, 1.34, y, 1.0, "iron", iron) + leaf(G, 3.15, 1.35, y + .05, y + 2.2, WHITE, None, ((.06, .46, .06, .94), (.54, .94, .06, .94)))] + lit(((4.9, 1.4), (4.9, 0)), [(.7, .6, 5.9, 7.4, 1), (.7, .6, 3.4, 4.9, 1)], WHITE)
    b += lit(F, [(2.0, 1.45, 5.95, 7.35, 2), (2.0, 1.45, 3.3, 4.7, 2), (2.0, 1.2, .7, 1.7, 2)], WHITE) + lit(L, [(1.6, 1.5, 4.25, 5.65, 2), (5.0, 1.4, 4.25, 5.65, 2), (7.9, .9, 4.25, 5.65, 1), (1.6, 1.4, 1.3, 2.6, 2), (4.8, 1.4, 1.3, 2.6, 2)], WHITE) + leaf(L, 3.25, .9, .4, 2.6, "#5a5450") + lit(R, [(3.0, 1.2, 5.9, 7.2, 2), (7.0, 1.2, 5.9, 7.2, 2), (3.0, 1.2, 3.2, 4.5, 2), (7.0, 1.2, 3.2, 4.5, 2)], WHITE) + lit(back(9.2, 10.0, .2), [(2.4, 1.5, 5.6, 7.0, 2), (6.4, 1.5, 4.6, 6.0, 2), (2.4, 1.5, 2.6, 4.0, 2), (6.4, 1.5, 1.6, 3.0, 2)], WHITE)
    b += [slab(-2.6, .2, 3.4, 9.8, 0, .3, "#9a7a68")] + thujas((-3.6, -2.4), (3.4, -2.4), 9, .75, 2.2) + clump(6.2, -2.0, 3.6, 4.1, "#a9ac3c", "#8f9a38") + clump(8.8, -2.0, 3.4, 3.9, "#a9ac3c", "#8f9a38") + lane((-4.6, -3.6), (6.2, -3.6), "pales", "#5a3a30", None, ("#8f8a84", .2), 1.45, 2.4)
    put("439564695", "Biały dom pod spiczastym czerwonym dachem, ul. Wypusty", "a white house on the corner of Bluszczowa with the sharpest roof in the street: a steep red hood with dark boarded undersides shoots up over two recessed balconies with iron rails, beside a block under a low roof; to Bluszczowa the red sheet runs down in two folds almost to the ground-floor terrace. Thujas and a golden hedge hide the foot of the front. The right side and the back are guessed.",
        [22.9824347, 53.8329340], 9.2, 10.0, colors(white, red, WHITE, "#b9b4aa"), b, cap=[1, 8.5, 2, 9], seen="the front and the left side")

    # number 21, a wide gabled house mapped in two halves
    put = writer(street, "ulica Wypusty", "2024-08")
    cream, white, brick, sheet_, rib, iron, wood, awn, soffit = "#dfcf9f", "#efede5", "#9a5b45", "#a9aba6", "#989a95", "#b58a72", "#7a4630", "#cfc3a8", "#4f3a33"

    def flowers(t0, t1, d, y):
        return [q for k in range(round((t1 - t0) / .55)) for q in clump(t0 + .3 + .55 * k, d, .6, .45, ("#c9303a", "#d8465a")[k % 2], "#5d8a40", y)]
    F, G, L = wall(4.5, 1.2), wall(6.8, 0, 4.5), ((0, 10.9), (0, 1.2))
    b = [body([(0, LOW), (6.8, LOW), (6.8, 9.2), (0, 6.15)], 1.2, 10.9, cream), slab(4.5, 6.8, 0, 1.2, LOW, 4.3, cream)]
    b += slope(-.6, 6.8, -.3, 11.3, 5.88, 9.25, sheet_, rib, axis="t", over=(0, 0), step=.45, thick=.12) + slope(-.6, 6.8, -.36, -.3, 5.66, 9.03, "#d5d8d8", axis="t", over=(0, 0), thick=.36) + slope(-.6, 6.8, -.3, 11.3, 5.78, 9.15, soffit, axis="t", over=(0, 0), thick=.08)
    b += [on(F, 0, 4.5, 0, 2.2, brick, out=.03, pattern="brick"), on(L, 0, 9.7, 0, 2.2, brick, out=.03, pattern="brick"), on(G, 0, 2.3, 0, 4.2, brick, out=.03, pattern="brick"), on(((4.5, 1.2), (4.5, 0)), 0, 1.2, 0, 4.25, brick, out=.02, pattern="brick")]
    b += lit(F, [(2.3, 2.5, 2.35, 4.75, 3), (2.35, 2.4, .75, 1.7, 3)], wood) + lit(F, [(3.2, .95, 6.1, 7.05, 1)], wood) + lit(wall(6.8, 1.2, 4.5), [(1.4, .8, 4.9, 5.55, 1)], wood) + leaf(G, .95, .95, 1.2, 3.25, "#4f342a", None, ((.3, .7, .55, .85),))
    b += [slab(.1, 4.4, .0, 1.2, 2.12, 2.28, "#cfc8ba")] + grid(((.1, .06), (4.4, .06)), 0, 4.3, 2.28, .95, "iron", iron) + grid(((.12, 1.2), (.12, .06)), 0, 1.14, 2.28, .95, "iron", iron) + flowers(2.0, 4.2, .0, 3.0) + slope(4.2, 7.0, -1.25, 1.2, 3.55, 4.6, "#c4c9cc", "#dfe3e4", over=(0, 0), step=.32, thick=.08) + steps(4.9, 6.4, -2.6, -.3, 1.15, 6, "#8d7468", "#9a5b45") + [slab(4.6, 6.7, -.35, 0, 0, 1.15, "#8d7468")]
    b += lit(L, [(3.2, 1.3, 3.4, 4.8, 2), (7.0, 1.3, 3.4, 4.8, 2), (3.2, 1.3, .8, 1.7, 2)], wood) + pipes([(-.06, 1.3)], 6.0, wood) + stack(1.6, 7.6, 6.5, 8.6, "#6a4638", .8, .6) + lit(back(6.8, 10.9), [(3.6, 1.4, 3.4, 4.8, 2), (3.6, 1.1, 6.0, 7.1, 2), (3.6, 1.4, .8, 1.7, 2)], wood)
    b += [q for t in (-.2, 3.3) for q in (slab(t - .25, t + .25, -5.2, -4.7, 0, 1.35, "#c0a27a", pattern="brick"), slab(t - .3, t + .3, -5.25, -4.65, 1.35, 1.5, "#d9d4c8"))] + lane((3.7, -4.95), (7.4, -4.95), "pales", "#8a3f38", None, ("#c9b79a", .4), 1.2, 3.4) + cypress(-1.6, 2.2, 1.9, 6.4, ("#5d6d3a", "#7a6a3a", "#4f5f34")) + [q for t in (.5, 1.3) for q in (slab(t, t + .5, .35, .85, 0, .5, "#b58a6a"), *clump(t + .25, .6, .7, .6, "#6d8a48", "#c9506a", .45))]
    put("440050016", "Lewa połowa domu z pelargoniami, ul. Wypusty 21", "the left half of a broad gabled house, mapped in two: cream render over a storey faced with rust-red brick slips, a long balcony with bowed iron rails full of red geraniums, the front door high on steps under a slope of pale sheet, a dark boarded underside to the wide verge. The back is guessed.",
        [22.9816818, 53.8314779], 6.8, 10.9, colors(cream, sheet_, wood, brick, chimney="#6a4638"), b, cap=[1.5, 6.6, 2, 10], seen="the front and the left side")
    F, R = wall(6.35), side(6.35, 12.3)
    b = [body([(0, LOW), (6.35, LOW), (6.35, 6.0), (0, 9.2)], 0, 12.3, cream)] + slope(0, 6.95, -1.5, 12.7, 9.25, 5.7, sheet_, rib, axis="t", over=(0, 0), step=.45, thick=.12) + slope(0, 6.95, -1.56, -1.5, 9.03, 5.48, "#d5d8d8", axis="t", over=(0, 0), thick=.36) + slope(0, 6.95, -1.5, 12.7, 9.15, 5.6, soffit, axis="t", over=(0, 0), thick=.08)
    b += [on(R, 0, 12.3, 2.45, 5.95, white, out=.02), on(R, 0, 12.3, 0, 2.45, brick, out=.03, pattern="brick"), on(F, 0, 6.35, 0, 2.2, brick, out=.03, pattern="brick")] + lit(F, [(2.55, 1.05, 6.15, 7.5, 1), (2.55, 1.2, .75, 1.75, 2)], wood) + lit(F, [(3.6, 1.0, 3.2, 4.65, 1)], wood) + leaf(F, 2.7, .85, 2.3, 4.65, wood, None, ((.15, .85, .1, .92),))
    b += deck(.9, 5.7, 2.28, 1.0, "iron", iron, "#cfc8ba") + flowers(1.8, 5.4, -1.05, 3.0) + slope(1.4, 6.2, -1.5, -.02, 4.75, 5.75, awn, over=(0, 0), thick=.04) + [slab(t, t + .06, -1.0, -.05, 4.2, 4.95, "#a5443a") for t in (1.5, 6.0)] + [on(((a, -1.02), (a + .7, -1.02)), 0, .7, y, y + .05, "#a5443a", out=.03) for a in (1.5, 5.4) for y in (4.1, 4.35, 4.6)]
    b += lit(R, [(5.7, 1.5, 3.4, 4.85, 2), (8.65, 1.4, 3.4, 4.8, 2), (5.9, 2.0, 1.05, 2.05, 2)], wood)
    dr = ((6.0, 3.1), (6.0, 8.9))                                                # the long dormer with sloping brown cheeks
    b += [face(dr, [(0, 5.9), (5.8, 5.9), (5.0, 8.05), (.8, 8.05)], white, out=0, near=-4.0)] + lit(dr, [(3.0, 2.6, 6.75, 7.85, 2)], wood) + slope(1.2, 6.3, 3.4, 8.6, 8.85, 8.0, soffit, axis="t", over=(0, 0), thick=.13) + [face(dr, [(-.35, 6.15), (.05, 6.15), (.95, 8.0), (.55, 8.0)], "#8a5a44", out=.05), face(dr, [(5.75, 6.15), (6.15, 6.15), (5.25, 8.0), (4.85, 8.0)], "#8a5a44", out=.05)]
    b += stack(.6, 6.0, 8.6, 10.0, "#6a4638", .8, .6) + pipes([(6.4, -.1), (6.4, 12.2)], 5.7, wood) + clump(7.4, 1.6, 2.6, 2.8, "#6d8a3c", "#82a04c") + lit(back(6.35, 12.3), [(3.2, 1.4, 3.4, 4.8, 2), (3.4, 1.1, 6.0, 7.1, 2), (3.2, 1.4, .8, 1.7, 2)], wood) + lane((-.2, -4.95), (6.3, -4.95), "pales", "#8a3f38", None, ("#c9b79a", .4), 1.2, 3.0)
    put("440049974", "Prawa połowa domu z pelargoniami, ul. Wypusty 21", "the right half: it stands a step forward, with its own balcony of geraniums under a cloth awning on red lattice brackets; the white side wall over red brick slips carries a long dormer with sloping brown cheeks. The back is guessed.",
        [22.9816383, 53.8314251], 6.4, 12.3, colors(cream, sheet_, wood, brick, chimney="#6a4638"), b, cap=[.3, 5, 2, 11], seen="the front and the right side")

    taupe, pale, brown, rib, wood, column = "#9d9488", "#b9b0a2", "#5a4a42", "#4d3f38", "#5d3a2c", "#d9d6cf"
    F, L, R, B = wall(7.6), left(8.6), side(7.6, 8.6), back(7.6, 8.6)
    b = gable(0, 7.6, 0, 8.6, 4.3, 8.5, 4.3, 3.8, taupe, brown, rib, f=.7, k=.4, l=.75, r=.75, step=.33, trim="#6a5a50") + [on(R, 0, 8.6, 0, 4.2, pale, out=.015)]
    b += lit(F, [(2.95, 1.0, 4.35, 5.7, 1), (4.35, 1.0, 4.35, 5.7, 1), (1.4, .95, 1.5, 2.85, 1), (5.9, 1.4, 1.5, 2.85, 2)], wood) + leaf(F, 3.75, .95, .75, 2.75, wood, "#6d4a3a", ((.55, .8, .15, .9),)) + lit(F, [(5.9, .9, .3, .7, 1)], wood)
    b += [tent([(2.0, -1.75), (6.1, -1.75), (6.1, .0), (2.0, .0)], [(4.05, -.55), (4.05, .0)], 2.95, 3.95, brown, under=wood), slab(2.55, 5.6, -1.5, 0, 0, .75, "#a8a29a"), slab(2.7, 2.92, -1.4, -1.18, .75, 2.95, column), slab(5.15, 5.37, -1.4, -1.18, .75, 2.95, column), slab(5.45, 5.7, -2.6, 0, 0, 1.15, taupe)] + steps(2.4, 5.4, -2.9, -1.5, .75, 5, "#8f9196")
    b += [q for t, d, y in ((2.2, -2.4, .3), (2.35, -1.75, .6), (4.7, -1.6, .75), (5.55, -2.2, 1.15), (5.55, -1.2, 1.15)) for q in clump(t, d, .6, .5, "#c95a86", "#5d8a40", y)] + stack(.75, 4.6, 5.0, 8.3, "#6a4238", .8, .6, pattern="brick") + stack(.75, 5.6, 5.0, 7.2, "#6a4238", .6, .5, pattern="brick") + pipes([(-.1, -.08), (7.7, -.08)], 3.9, wood) + foot((F, L, R), .35, "#87807a")
    b += lit(B, [(2.0, 1.4, 1.5, 2.85, 2), (5.6, 1.0, 1.5, 2.85, 1), (2.6, 1.0, 4.35, 5.7, 1), (4.8, 1.0, 4.35, 5.7, 1)], wood) + [slab(-1.3, -.6, .6, 1.3, 0, 1.0, "#4a6a58"), slab(-.4, .2, -1.2, -.5, 0, 1.1, "#5f8a50")] + net((7.9, -2.4), (7.9, 8.6), "#4d7a4a", high=1.1)
    put("1107489905", "Surowy dom z daszkiem na słupach, ul. Wypusty 31", "a house still in its bare grey undercoat, a steep brown roof with the rafters showing, brown windows with blinds, and before the door a little hipped roof of brown sheet on two pale columns over a wide flight of steps set with pots of flowers. Neither side wall has a window; the back is guessed.",
        [22.9811642, 53.8307969], 7.6, 8.6, colors(taupe, brown, wood, "#87807a", chimney="#6a4238"), b, cap=[1.5, 6, 2, 7.5], seen="the front and both sides")


def wypusty_yards(street):
    """The tyre workshop, the depot office and its older half, and the pair of houses behind the car wash."""
    put = writer(street, "ulica Wypusty", "2024-08")
    white, rib, blue, green, edge, orange, dark = "#e9ebea", "#dcdfde", "#3f4f8a", "#3d7f52", "#c9ccca", "#b5673a", "#4a5055"
    H, A, S = wall(18.5, 8.1), wall(6.3, 2.4), side(18.5, 18.4)
    b = [across(0, 18.5, [(8.1, LOW), (18.4, LOW), (18.4, 6.15), (13.2, 6.55), (8.1, 6.2)], white)] + slope(0, 18.5, 8.2, 13.2, 6.3, 6.6, "#9a9c9b", over=(.1, 0), thick=.1) + slope(0, 18.5, 13.2, 18.4, 6.6, 6.25, "#9a9c9b", over=(.1, .1), thick=.1)
    b += [on(H, .55 * k, .55 * k + .03, 3.9, 6.15, rib, out=.02) for k in range(1, 34)] + [slab(-.4, 18.9, 7.75, 8.08, 6.25, 6.62, blue), slab(-.4, 18.9, 7.75, 8.08, 5.9, 6.25, green), slab(-.4, 3.4, 7.7, 7.76, 5.88, 6.64, white)] + [on(H, 13.2, 18.2, 3.0, 5.45, "#d9d5c8", out=.06)] + lit(H, [(15.3, .7, 1.6, 2.5, 1), (9.3, .85, 2.15, 2.65, 1)], dark)
    b += [slab(0, 6.3, 2.4, 8.1, LOW, 4.05, white), slab(-.1, 6.4, 2.3, 8.1, 3.55, 4.15, "#dfe1df"), slab(2.3, 6.2, -.1, 2.4, 3.05, 3.2, edge), slab(6.02, 6.14, -.02, .1, 0, 3.05, "#6a4a3c"), slab(2.36, 2.48, -.02, .1, 0, 3.05, "#6a4a3c")] + lit(A, [(1.05, .8, 1.15, 2.5, 1)], dark) + [on(A, 2.1, 3.6, 2.0, 2.9, blue, out=.05), on(A, 4.0, 6.0, .05, 2.7, "#c9cccb", out=.04)] + leaf(A, 2.9, .95, .05, 2.0, dark, WHITE, ((.12, .88, .1, .92),)) + joints(A, 4.0, 6.0, [.5, 1.0, 1.5, 2.0], "#b5b8b7", .065, .03)
    b += [slab(8.2, 13.9, 0, 2.6, LOW, 2.55, dark), slab(8.1, 14.0, -.1, 2.7, 2.35, 2.75, orange), slab(8.1, 8.75, -.1, .02, 0, 2.35, orange), slab(13.35, 14.0, -.1, .02, 0, 2.35, orange)] + lit(wall(13.9, 0, 8.2), [(1.1, .85, .1, 2.2, 1), (2.2, 1.0, .1, 2.2, 1), (3.3, 1.0, .1, 2.2, 1)], "#2f3437", glass="#8a9a9e") + leaf(side(13.9, 2.6), 1.3, .9, .05, 2.05, "#3f4448")
    b += garage(back(18.5, 18.4), 4.5, 3.6, 3.8, "#c9cccb", "#b0b3b2") + garage(back(18.5, 18.4), 10.5, 3.6, 3.8, "#c9cccb", "#b0b3b2") + lit(S, [(12.0, 1.5, 1.6, 2.6, 2), (16.0, 1.5, 1.6, 2.6, 2)], dark) + lit(left(18.4), [(4.0, 1.5, 1.6, 2.6, 2), (8.5, 1.5, 1.6, 2.6, 2)], dark)
    b += [q for t in (1.0, 6.5, 12.0, 17.5) for q in (slab(t, t + .08, -8.6, -8.52, 0, 1.9, "#3a3d3f"),)] + net((1.0, -8.56), (17.5, -8.56), "#3a3d3f", high=1.75)
    put("440049664", "Hala warsztatu z niebiesko-zielonym pasem, ul. Wypusty 70", "a tyre and service hall in white ribbed sheet with one blue and one green band along the top of the front, a lower white block with an open canopy at its left end, and before it a small glazed office box framed in orange. Names, pictures and the figure on the roof are left out. The sides and the back with its gates are guessed.",
        [22.9761754, 53.8300986], 18.5, 18.4, colors(white, "#9a9c9b", dark, "#d5d8d7"), b, cap=[2, 17, 9.5, 17], seen="the front")

    # the depot: a drum of glass and two storeys of ribbon windows, mapped in two pieces
    put = writer(street, "ulica Wypusty", "2025-08")
    white, grey, coral, steel, mint, glass = "#edeeec", "#c9cbc9", "#c2525a", "#77797c", "#c9d3c4", "#5d6a70"
    L, F = ((0, 24.3), (0, 0)), wall(13.3)
    b = [body([(0, LOW), (13.3, LOW), (13.3, 6.75), (0, 7.95)], 0, 24.3, white), slab(-.06, .22, 0, 24.3, 7.7, 8.25, white)] + slope(.2, 13.4, 0, 24.3, 7.95, 6.75, "#8a8c8c", axis="t", over=(.05, 0), thick=.1)
    ring = [(round(-1.55 * y, 3), round(6.95 + 2.45 * x, 3)) for x, y in ((-1, 0), (-.95, .31), (-.81, .59), (-.59, .81), (-.31, .95), (0, 1), (.31, .95), (.59, .81), (.81, .59), (.95, .31), (1, 0))] + [(1.2, 9.4), (1.2, 4.5)]
    b += [prism(ring, LOW, 8.75, steel)]
    for p, q in list(zip(ring, ring[1:]))[:10]:                                  # tall panes in a white grid, framed in coral
        line, n = ((q, p) if q[1] > p[1] else (p, q)), ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** .5
        if q[1] > 8.9 or p[1] < 4.8:
            continue
        b += [on(line, 0, n, .15, 6.55, glass, out=.03), on(line, 0, n, 6.55, 6.85, coral, out=.06), on(line, 0, .06, .15, 6.55, WHITE, out=.06)] + [on(line, 0, n, y, y + .07, WHITE, out=.06) for y in (1.2, 2.4, 3.6, 4.8, 5.8)]
    b += [on(L, .4, 14.6, 4.6, 6.75, coral, out=.04), on(L, .6, 14.4, 4.82, 6.53, grey, out=.055), on(F, .7, 5.7, 5.3, 7.4, coral, out=.04), on(F, .9, 5.5, 5.5, 7.2, grey, out=.055)]
    b += lit(L, [(s, 1.7, 4.95, 6.4, 2) for s in (2.0, 4.6, 7.2, 9.8, 12.6)], "#3f4448", out=.06) + lit(L, [(s, 2.3, .7, 2.05, 3) for s in (3.0, 6.0, 9.0, 12.2)], "#3f4448") + lit(F, [(2.1, 1.9, 5.6, 7.1, 1), (4.35, 1.9, 5.6, 7.1, 1)], "#3f4448", out=.06) + lit(F, [(2.0, 1.4, 1.2, 2.6, 2), (4.4, 1.4, 1.2, 2.6, 2)], "#3f4448")
    b += [on(F, 6.3, 13.3, 0, 6.7, mint, out=.02)] + lit(F, [(7.9, 1.25, 4.7, 5.95, 2), (10.2, 1.3, 4.7, 5.95, 2), (12.2, 1.2, 4.7, 5.95, 2), (7.9, 1.25, 1.75, 3.0, 2), (10.2, 1.3, 1.75, 3.0, 2), (12.2, 1.2, 1.75, 3.0, 2)], WHITE) + stack(3.4, 17.0, 7.4, 10.2, white, 1.7, .9) + [slab(2.5, 4.3, 16.5, 17.5, 9.0, 9.3, coral)]
    b += lit(((13.3, 0), (13.3, 8.8)), [(2.2, 1.3, 4.4, 5.7, 2), (6.2, 1.3, 4.4, 5.7, 2), (2.2, 1.3, 1.4, 2.7, 2), (6.2, 1.3, 1.4, 2.7, 2)], WHITE)
    put("1192609981", "Biuro bazy z przeszkloną rotundą, ul. Wypusty 66", "the office of a transport depot, renovated: white walls, ribbons of windows framed in coral, and at the corner a dark round drum with a tall glazed bay behind a white grid; towards the yard the older part keeps its pale green render. Signs and the free-standing board are left out; pines hide the middle of the long front, whose windows follow the visible ones.",
        [22.9780275, 53.8300762], 13.3, 24.3, colors(white, "#8a8c8c", "#3f4448", "#d5d6d4"), b, cap=[2, 12, 11, 23], seen="the long front and the end towards the road")
    F, B = wall(16.1, 0, 3.6), back(16.1, 12.4)
    b = [across(3.6, 16.1, [(0, LOW), (10.2, LOW), (10.2, 7.3), (0, 8.05)], white), slab(3.55, 16.15, -.06, .22, 7.8, 8.25, white)] + slope(3.6, 16.1, .2, 10.2, 8.05, 7.3, "#8a8c8c", over=(.05, .1), thick=.1) + [slab(0, 3.6, .6, 12.0, LOW, 2.45, grey), slab(-.05, 3.65, .55, 12.05, 2.45, 2.6, "#8a8c8c")]
    b += [on(F, .5, 12.0, 4.6, 6.75, coral, out=.04), on(F, .7, 11.8, 4.82, 6.53, grey, out=.055)] + lit(F, [(s, 1.7, 4.95, 6.4, 2) for s in (1.9, 4.6, 7.3, 10.6)], "#3f4448", out=.06) + lit(F, [(1.7, 1.3, 2.2, 2.9, 2), (6.3, 1.25, 2.4, 3.0, 2), (8.5, 1.3, 2.4, 3.0, 2), (11.4, 1.5, 2.0, 3.3, 2)], "#3f4448") + leaf(F, 3.9, 1.0, .05, 2.6, "#5a5f62")
    b += lit(back(16.1, 10.2, 3.6), [(2.0, 1.3, 4.6, 5.9, 2), (5.0, 1.3, 4.6, 5.9, 2), (8.0, 1.3, 4.6, 5.9, 2), (11.0, 1.3, 4.6, 5.9, 2), (2.0, 1.3, 1.5, 2.8, 2), (8.0, 1.3, 1.5, 2.8, 2)], WHITE) + lit(((3.6, 10.2), (3.6, 0)), [(3.0, 1.2, 4.7, 6.0, 2), (7.2, 1.2, 4.7, 6.0, 2)], WHITE) + garage(wall(3.6, .6), 1.8, 2.6, 2.1, "#8f9496", "#7d8284")
    put("440049754", "Długie skrzydło bazy, ul. Wypusty 66", "the plain end of the same office: white, with the ribbon of windows in its coral frame running on, small high windows and a door below, and a low flat garage at the far end. The back and the low garage are guessed; the hall joined on behind it has not been drawn.",
        [22.9775510, 53.8301662], 16.1, 17.9, colors(white, "#8a8c8c", "#3f4448", "#d5d6d4"), b, cap=[5, 15, 1.5, 9], seen="the front")

    # the pair behind the car wash
    put = writer(street, "ulica Wypusty", "2024-08")
    tile, rib, block, pale, wood = "#7a4f42", "#6b4338", "#9a958c", "#cfc9bd", "#5a3a30"
    F, L, E = wall(11.5, 0, 3.5), ((3.5, 8.2), (3.5, 0)), 4.35
    b = [across(3.5, 11.5, [(0, LOW), (8.2, LOW), (8.2, E), (4.2, 7.95), (0, E)], block)] + slope(3.0, 11.5, -.55, 4.2, 3.85, 8.05, tile, rib, over=(0, 0), step=.34, thick=.12) + slope(3.0, 11.5, 4.2, 8.75, 8.05, 3.9, tile, rib, over=(0, 0), step=.34, thick=.12) + slope(2.75, 4.6, 2.75, 5.65, 6.3, 8.1, tile, axis="t", over=(0, 0), thick=.12)
    b += [face(L, [(0, 2.9), (8.2, 2.9), (8.2, E), (4.0, 7.9), (0, E)], pale, out=.02)] + blockwork(L, .1, 8.1, .1, 4.2, "#7d7a74", .25, .5, .03) + blockwork(F, 0, 8.0, .1, E - .1, "#7d7a74", .25, .5, .02)
    b += [slab(4.3, 7.9, .35, 3.0, 4.2, 5.75, wood)] + gable_(4.0, 6.9, .0, 3.2, 5.85, 6.95, tile) + lit(wall(6.7, .35, 4.3), [(1.2, 1.6, 4.45, 5.75, 2)], WHITE) + [slab(6.7, 7.92, .3, 3.0, 4.15, 5.8, tile)]
    b += lit(L, [(2.9, 1.05, 4.0, 5.45, 1), (4.9, 1.05, 4.0, 5.45, 1), (1.2, 1.0, 4.2, 5.4, 2)], WHITE, glass="#8a97a0") + [on(L, 8.2 - 6.2, 8.2 - 2.4, 5.5, 5.66, "#a5503e", out=.05)]
    b += [on(F, 2.0, 4.6, .05, 2.4, "#6a3a3a", out=.04)] + joints(F, 2.0, 4.6, [.5, .95, 1.4, 1.85], "#5a2f2f", .065, .03) + lit(F, [(.95, 1.1, 1.5, 2.4, 2), (6.2, 1.1, 1.9, 2.4, 2)], DARK) + [slab(5.0, 6.6, -.45, -.38, 2.9, 4.0, "#e3e5e3"), slab(5.7, 5.9, -.4, 0, 3.4, 3.5, "#8a8a88")]
    b += [slab(0, 3.5, 0, 5.1, LOW, 2.3, "#d5d6d3"), slab(-.05, 3.55, -.05, 5.15, 2.3, 2.75, "#e3e5e3")] + lit(back(11.5, 8.2, 3.5), [(2.0, 1.3, 1.2, 2.5, 2), (5.6, 1.3, 1.2, 2.5, 2)], WHITE) + stack(5.6, 4.6, 7.4, 8.6, "#9a4f40", .8, .5, pattern="brick") + stack(9.9, 4.8, 7.4, 8.8, "#9a4f40", .8, .5, pattern="brick") + [slope(8.9, 9.6, 1.9, 2.8, 6.15, 6.95, "#aab4ba", over=(0, 0), thick=.18)[0]]
    put("439564846", "Dom z pustaków pod brązową dachówką, ul. Wypusty", "the left half of a pair behind a car wash: bare grey blocks and pale breeze blocks never rendered, a steep roof of brown metal tiles with the peak clipped, a wide dormer in brown boards, a wine-red garage door and a basketball board. The white flat box of the car wash stands before its gable. The rear is guessed.",
        [22.9827268, 53.8324663], 11.5, 8.2, colors(block, tile, WHITE, "#87837b", chimney="#9a4f40"), b, cap=[4.5, 10.5, 1.5, 7], seen="the front and the left gable")
    F, R = wall(8.3), ((8.3, 0), (8.3, 8.2))
    b = [across(0, 8.3, [(0, LOW), (8.2, LOW), (8.2, E), (4.2, 7.95), (0, E)], pale)] + slope(0, 8.8, -.55, 4.2, 3.85, 8.05, tile, rib, over=(0, 0), step=.34, thick=.12) + slope(0, 8.8, 4.2, 8.75, 8.05, 3.9, tile, rib, over=(0, 0), step=.34, thick=.12) + slope(7.2, 9.05, 2.75, 5.65, 8.1, 6.3, tile, axis="t", over=(0, 0), thick=.12)
    b += [slab(.9, 4.5, .35, 3.0, 4.2, 5.75, wood)] + gable_(1.2, 4.1, .0, 3.2, 5.85, 6.95, tile) + lit(wall(4.3, .35, 1.0), [(1.6, 1.6, 4.45, 5.75, 2)], WHITE) + lit(R, [(2.6, 1.0, 4.4, 5.7, 1), (5.4, 1.0, 4.4, 5.7, 1), (2.4, 1.3, 1.3, 2.6, 2), (5.8, 1.3, 1.3, 2.6, 2)], WHITE) + lit(F, [(5.9, 1.5, 1.2, 2.5, 2), (1.5, 1.2, 1.2, 2.5, 2)], WHITE) + leaf(F, 3.7, 1.0, .1, 2.3, wood)
    b += [prism([(.8, 8.2), (3.5, 8.2), (3.5, 9.0), (2.6, 9.8), (.8, 9.8), (.05, 9.0), (.05, 8.2)], LOW, 4.0, pale), prism([(.6, 8.1), (3.8, 8.1), (3.8, 9.1), (2.7, 10.05), (.7, 10.05), (-.2, 9.1), (-.2, 8.1)], 4.0, 4.2, tile)] + lit(back(2.6, 9.8, .8), [(.9, 1.2, 1.2, 2.5, 2)], WHITE) + lit(back(8.3, 8.2, 3.6), [(1.2, 1.2, 1.2, 2.5, 2), (3.4, 1.0, 1.2, 2.5, 2)], WHITE) + stack(1.7, 4.6, 7.4, 8.7, "#9a4f40", .8, .5, pattern="brick")
    b += [spruce_ for t, d, w, h in ((2.3, -3.6, 3.0, 8.4), (5.2, -3.2, 2.6, 6.2)) for spruce_ in cypress(t, d, w, h, ("#5f7340", "#8a7a40", "#526636"))]
    put("439564956", "Dom pod brązową dachówką za świerkiem, ul. Wypusty 13", "the right half of the pair under the same roof, its gable rendered in pale grey, with a dormer like its neighbour's. A spruce and a brown thuja hide the front, so the ground floor and the back are guessed.",
        [22.9826635, 53.8323869], 8.3, 9.8, colors(pale, tile, WHITE, "#a59f94", chimney="#9a4f40"), b, cap=[1, 7.5, 1.5, 7], seen="the roof and the right gable")


def gable_(t0, t1, d0, d1, eave, ridge, color):
    """The little gabled roof of a dormer over the slope that faces the street."""
    m, k = (t0 + t1) / 2, .3
    return [body([(t0 + k, eave - .05), (t1 - k, eave - .05), (m, ridge - .1)], d0 + .35, d1, color)] + slope(t0, m, d0, d1, eave - .1, ridge, color, axis="t", over=(0, 0), thick=.1) + slope(m, t1, d0, d1, ridge, eave - .1, color, axis="t", over=(0, 0), thick=.1)


def arnikowa(street):
    """Arnikowa: the drab house behind thujas, the pink one with the glazed corner, the car-parts shop and the boat shop."""
    put = writer(street, "ulica Arnikowa", "2023-10")
    drab, tan, brick, roof, white = "#b0a48c", "#a8906f", "#a06a58", "#6a5a52", "#eceae4"
    F, G, L, R = wall(7.6), wall(13.5, .5, 7.6), left(8.5), ((13.5, .5), (13.5, 10.7))
    b = [body([(0, LOW), (7.6, LOW), (7.6, 7.3), (0, 5.75)], 0, 8.5, drab), body([(7.6, LOW), (13.5, LOW), (13.5, 5.35), (7.6, 7.3)], .5, 10.7, tan)] + slope(-.6, 7.6, -.5, 8.9, 5.65, 7.4, roof, axis="t", over=(0, 0), thick=.16) + slope(7.6, 14.0, -.3, 11.1, 7.4, 5.25, roof, axis="t", over=(0, 0), thick=.16)
    b += [on(F, 0, 7.6, 0, 1.95, brick, out=.03), on(L, 0, 8.5, 0, 1.95, brick, out=.03), on(G, 0, 5.9, 0, 1.75, brick, out=.03), slab(7.5, 7.72, -.02, .5, 0, 7.2, white)] + lit(G, [(1.15, 1.25, 5.0, 6.0, 2), (3.8, .9, 2.35, 3.8, 1)], white) + leaf(G, .85, .95, 1.5, 4.0, white, None, ((.15, .85, .4, .92),)) + lit(F, [(5.2, 1.5, .75, 1.75, 2), (5.1, 1.1, 3.1, 4.4, 2), (2.2, 2.2, 3.0, 4.4, 3)], white)
    b += [slab(7.3, 9.6, -.7, .5, 4.2, 4.32, "#dfe3e4"), slab(7.7, 9.5, -.7, .5, 0, 1.5, "#a59a8c")] + deck(.2, 4.0, 2.7, 1.0, "iron", "#a5604c", "#cfc8ba") + lit(R, [(2.4, 1.3, 2.6, 3.9, 2), (7.2, 1.3, 2.6, 3.9, 2)], white) + lit(L, [(2.5, 1.3, 3.0, 4.3, 2), (6.0, 1.3, 3.0, 4.3, 2)], white) + lit(back(13.5, 10.7, 7.8), [(1.6, 1.4, 2.6, 4.0, 2), (4.3, 1.4, 2.6, 4.0, 2)], white) + lit(back(7.6, 8.5), [(2.0, 1.4, 3.0, 4.4, 2), (5.6, 1.4, 3.0, 4.4, 2)], white)
    b += stack(8.9, 4.2, 6.6, 7.9, "#d5d2c8", .6, .5) + cypress(10.1, -1.4, 1.3, 5.2) + cypress(9.0, -1.6, .8, 3.7) + pipes([(13.45, .4)], 5.1, "#a5604c") + lane((-2.0, -8.0), (12.6, -8.0), "pales", "#6a3f36", None, None, 1.5, 2.6)
    put("440050209", "Dom o dwóch nierównych połaciach, ul. Arnikowa 15", "a drab roughcast house of two bodies pushed together under one low gable, a white strip where they meet; a white door under a thin canopy, thujas in front, a balcony at the left, a foot of brick-red render behind a brown board fence. The back and the right side are guessed.",
        [22.9714471, 53.8324147], 13.5, 10.8, colors(drab, roof, white, brick, chimney="#d5d2c8"), b, cap=[1, 12, 1.5, 8], seen="the front")

    put = writer(street, "ulica Arnikowa", "2023-10")
    rose, pale, base, tile, rib, soffit, iron, frame = "#ead9d6", "#f1e8e6", "#b0606a", "#7d5a50", "#6d4b42", "#6b4638", "#8a5a50", "#f2f0ee"
    F, R, L, B = wall(9.1), side(9.1, 11.0), left(11.0), back(9.1, 11.0)
    b = gable(0, 9.1, 0, 11.0, 5.5, 8.75, 5.65, 4.75, rose, tile, rib, f=.9, k=.4, l=1.0, r=1.0, step=.33, trim=soffit) + foot((F, R, L), 1.0, base) + [on(R, 0, 11.0, 1.0, 5.3, pale, out=.015)]
    bay = [(2.9, 0), (3.35, -.75), (5.55, -.75), (6.1, 0)]
    b += [prism(bay, LOW, 4.15, rose), slab(1.6, 7.7, -1.3, 0, 4.15, 4.35, "#d9cdc8")] + grid(((1.6, -1.25), (7.7, -1.25)), 0, 6.1, 4.35, 1.0, "panel", "#c9b0aa") + grid(((1.6, -1.27), (7.7, -1.27)), 0, 6.1, 5.3, .06, "boards", iron) + grid(((1.65, 0), (1.65, -1.25)), 0, 1.25, 4.35, 1.0, "iron", iron) + grid(((7.65, -1.25), (7.65, 0)), 0, 1.25, 4.35, 1.0, "iron", iron)
    b += leaf(F, 3.4, 1.55, 4.4, 6.7, frame, None, ((.06, .46, .05, .95), (.54, .94, .05, .95))) + leaf(F, 5.8, 1.5, 4.4, 6.65, frame, None, ((.06, .46, .05, .95), (.54, .94, .05, .95))) + lit(((3.35, -.75), (5.55, -.75)), [(.6, .55, 2.4, 3.85, 1), (1.6, .55, 2.4, 3.85, 1)], frame) + lit(((2.9, 0), (3.35, -.75)), [(.44, .5, 2.4, 3.85, 1)], frame)
    b += [on(F, 0, 2.3, 1.3, 5.0, frame, out=.05), on(((0, 2.6), (0, 0)), 0, 2.6, 1.3, 5.0, frame, out=.05)] + [on(F, a, a + .5, y, y + 1.0, "#6a7478", out=.065) for a in (.1, .66, 1.22, 1.74) for y in (1.45, 2.62, 3.82)] + [on(((0, 2.6), (0, 0)), a, a + .55, y, y + 1.0, "#6a7478", out=.065) for a in (.12, .74, 1.36, 1.96) for y in (1.45, 2.62, 3.82)]
    b += [slab(-1.9, 3.0, -2.2, 0, LOW, 1.15, base), slab(-1.95, 3.05, -2.25, 0, 1.15, 1.3, "#d9cdc8")] + grid(((-1.9, -2.2), (3.0, -2.2)), 0, 4.9, 1.3, .95, "panel", "#c9b0aa") + grid(((-1.9, -2.22), (3.0, -2.22)), 0, 4.9, 2.2, .06, "boards", iron)
    b += lit(R, [(2.35, 1.0, 2.45, 3.9, 1), (8.6, 1.2, 2.5, 3.9, 2)], frame) + [slab(9.1, 10.6, 4.2, 6.7, LOW, 1.2, base)] + slope(9.1, 11.2, 3.6, 7.2, 5.35, 4.1, tile, axis="t", over=(0, 0), thick=.12) + [slab(10.4, 10.6, 6.5, 6.7, 1.2, 4.3, rose)] + leaf(R, 5.2, 1.05, 1.2, 3.6, "#5a3428", "#6b4638") + steps(9.5, 10.6, 2.6, 4.2, 1.2, 6, "#a5503f", iron) + [slope(6.2, 7.0, 3.5, 4.4, 7.95, 7.25, "#8a979d", axis="t", over=(0, 0), thick=.16)[0], slope(6.8, 7.6, 6.5, 7.4, 7.45, 6.75, "#8a979d", axis="t", over=(0, 0), thick=.16)[0]]
    b += lit(F, [(7.5, .9, .3, .75, 1)], frame) + lit(L, [(3.0, 1.4, 2.4, 3.8, 2), (6.6, 1.0, 2.4, 3.8, 1)], frame) + lit(B, [(2.2, 1.5, 2.4, 3.8, 2), (6.4, 1.8, 1.3, 3.8, 2), (3.4, 1.2, 5.3, 6.6, 2), (5.8, 1.2, 5.3, 6.6, 2)], frame) + stack(5.6, 5.6, 8.2, 9.6, "#ddd0cb", .8, .6) + pipes([(9.2, .1)], 5.4, tile)
    b += lane((-3.6, -6.4), (4.9, -6.4), "iron", "#4a403c", "#a88a80", ("#a89a92", .25), 1.4, 3.6, wide=.45) + gate((5.3, -6.4), (9.3, -6.4), 1.35, "#4a403c") + clump(6.2, -5.0, 1.7, 1.5, "#6d8a3c", "#82a04c")
    put("440050204", "Różowy dom z przeszklonym narożnikiem, ul. Arnikowa 25", "a pale rose house on a raspberry foot under a steep gable of brown tiles: a long balcony with panels of tinted glass over a faceted bay, a corner room glazed from floor to ceiling behind a terrace on the left, the door in the side under its own roof up a flight of brick steps. The left side beyond the glazing and the back are guessed.",
        [22.9723013, 53.8317775], 10.6, 11.0, colors(rose, tile, frame, base, chimney="#ddd0cb"), b, cap=[1.5, 7.5, 2, 9.5], seen="the front and the right side")

    put = writer(street, "ulica Arnikowa", "2023-10")
    white, slate, rib, dark = "#ebebea", "#474c52", "#3b4046", "#3a3d40"
    F, U, L = wall(13.1), wall(13.1, 5.6), ((0, 22.8), (0, 0))
    b = [across(0, 13.1, [(5.6, LOW), (13.2, LOW), (13.2, 7.6), (9.4, 10.2), (5.6, 7.6)], white)] + slope(-.3, 13.4, 5.1, 9.4, 7.3, 10.3, slate, rib, over=(0, 0), step=.45, thick=.12) + slope(-.3, 13.4, 9.4, 13.6, 10.3, 7.35, slate, rib, over=(0, 0), step=.45, thick=.12)
    b += [body([(0, LOW), (13.1, LOW), (13.1, 7.7), (6.55, 10.0), (0, 7.7)], 12.0, 22.8, white)] + slope(-.5, 6.55, 12.6, 23.1, 7.5, 10.1, slate, rib, axis="t", over=(0, 0), step=.45, thick=.12) + slope(6.55, 13.6, 12.6, 23.1, 10.1, 7.5, slate, rib, axis="t", over=(0, 0), step=.45, thick=.12)
    b += [slab(0, 13.1, 0, 5.6, LOW, 4.2, "#d9d9d6")] + slope(-.3, 13.4, -.5, 5.6, 4.45, 5.75, slate, rib, over=(0, 0), step=.45, thick=.12) + [on(U, .4, 12.9, 6.0, 7.4, "#e3e6ea", out=.04)]
    for s, w in ((3.6, 3.0), (8.6, 3.0)):                                        # the two bays of the workshop
        b += [on(F, s - w / 2 - .15, s + w / 2 + .15, 0, 4.0, "#c3c4c2", out=.032)] + garage(F, s, w, 2.7, "#e9ebec", "#cdd0d1") + lit(F, [(s, w, 3.0, 3.75, 4)], dark)
    b += lit(L, [(9.6, 1.3, 5.9, 7.4, 1), (12.6, 1.5, 5.9, 7.4, 1), (15.7, 1.4, 5.9, 7.4, 1), (19.0, 1.7, 5.9, 7.4, 2), (4.0, 1.4, 5.9, 7.4, 2), (9.6, 1.3, 2.4, 3.8, 1), (13.5, 1.4, 2.4, 3.8, 2)], "#6a6d70") + lit(((0, 13.2), (0, 5.6)), [(3.8, 1.3, 8.4, 9.4, 1)], "#6a6d70") + [on(F, 11.2, 12.3, .05, 2.2, dark, out=.05)] + lit(((13.1, 5.6), (13.1, 22.8)), [(2.0, 1.3, 5.9, 7.3, 2), (9.0, 1.3, 5.9, 7.3, 2), (14.0, 1.3, 5.9, 7.3, 2), (9.0, 1.3, 2.4, 3.8, 2)], "#6a6d70") + lit(back(13.1, 22.8), [(3.4, 1.4, 5.9, 7.3, 2), (9.8, 1.4, 5.9, 7.3, 2), (6.5, 1.3, 8.0, 9.1, 2), (3.4, 1.4, 2.4, 3.8, 2)], "#6a6d70") + stack(12.4, 7.4, 8.0, 9.6, "#a5604c", .8, .6)
    put("440049882", "Biały dom z warsztatem w parterze, ul. Arnikowa 14", "a tall white house over a workshop with two sectional gates, whose long ribbed roof of dark sheet meets a second one running back from the street; a row of narrow windows along the left side. The painted advertisements on the front are left out. The right side and the back are guessed.",
        [22.9719886, 53.8312080], 13.1, 22.8, colors(white, slate, "#6a6d70", "#c9cac8", chimney="#a5604c"), b, cap=[1.5, 11.5, 14, 21.5], seen="the front and the left side")

    put = writer(street, "ulica Arnikowa", "2023-10")
    chalk, red, rib, band, stone, panel = "#e9e6df", "#b5533c", "#9a4330", "#46362f", "#b3ada2", "#2f3b50"
    F, G = wall(8.2), wall(8.2, 0)
    b = [slab(0, 8.2, 0, 17.7, LOW, 6.9, chalk), across(0, 8.2, [(.3, 6.8), (9.2, 6.8), (4.6, 9.95)], chalk), body([(0, 6.8), (8.2, 6.8), (8.2, 7.0), (4.1, 9.75), (0, 7.0)], 6.0, 17.7, chalk)]
    b += slope(-.75, 8.95, -.6, 4.6, 6.5, 10.05, red, rib, over=(0, 0), step=.5, thick=.12) + slope(-.75, 8.95, 4.6, 9.4, 10.05, 6.7, red, rib, over=(0, 0), step=.5, thick=.12) + slope(-.7, 4.1, 7.0, 18.2, 6.6, 9.85, red, rib, axis="t", over=(0, 0), step=.5, thick=.12) + slope(4.1, 8.9, 7.0, 18.2, 9.85, 6.6, red, rib, axis="t", over=(0, 0), step=.5, thick=.12)
    b += [body([(1.6, 6.6), (6.6, 6.6), (4.1, 8.1)], -.05, 2.2, chalk)] + slope(1.0, 4.1, -.65, 2.6, 6.45, 8.3, red, axis="t", over=(0, 0), thick=.12) + slope(4.1, 7.2, -.65, 2.6, 8.3, 6.45, red, axis="t", over=(0, 0), thick=.12)
    k = (10.05 - 6.5) / 5.2
    b += [q for t in range(8) for d in (1.55, 3.0) for q in slope(-.2 + 1.06 * t, .8 + 1.06 * t, d, d + 1.38, 6.65 + k * (d + .6), 6.65 + k * (d + 1.98), panel, over=(0, 0), thick=.07)]
    b += slope(-.3, 8.5, -1.75, 0, 3.75, 4.85, red, rib, over=(0, 0), step=.5, thick=.1) + [body([(2.6, 3.7), (5.7, 3.7), (4.15, 4.75)], -1.8, -.4, band)] + slope(2.1, 4.15, -1.95, -.1, 3.65, 5.0, red, axis="t", over=(0, 0), thick=.1) + slope(4.15, 6.2, -1.95, -.1, 5.0, 3.65, red, axis="t", over=(0, 0), thick=.1)
    b += [slab(0, 8.2, -1.35, -1.2, 2.85, 3.7, "#d5d7da"), slab(0, 8.2, -1.35, 0, 3.6, 3.72, band)] + [slab(t, t + .14, -1.3, -1.16, 0, 2.9, "#5a5d5f") for t in (0, 4.0, 8.06)] + lit(F, [(1.85, 1.55, 5.0, 6.3, 2), (5.7, 1.55, 5.0, 6.3, 2)], WHITE) + lit(F, [(1.7, 2.6, .35, 2.7, 3), (6.0, 2.5, .35, 2.75, 3)], "#6a6f72", glass="#6d7a80") + [on(F, 0, .4, 0, 1.0, stone, out=.03), on(F, 3.0, 4.75, 0, 1.0, stone, out=.03), on(F, 7.3, 8.2, 0, 1.0, stone, out=.03)]
    b += [slab(4.8, 7.1, -1.95, -1.6, .4, .5, "#a5603a"), slab(4.8, 7.1, -1.66, -1.6, .5, .95, "#a5603a"), slab(4.95, 5.05, -1.9, -1.65, 0, .4, band), slab(6.85, 6.95, -1.9, -1.65, 0, .4, band)] + lit(side(8.2, 17.7), [(3.4, 1.3, 5.0, 6.3, 2), (12.0, 1.3, 5.0, 6.3, 2), (7.0, 1.3, 1.5, 2.8, 2), (13.5, 1.3, 1.5, 2.8, 2)], WHITE) + lit(left(17.7), [(4.2, 1.3, 5.0, 6.3, 2), (14.0, 1.3, 5.0, 6.3, 2), (6.0, 1.3, 1.5, 2.8, 2), (14.0, 1.3, 1.5, 2.8, 2)], WHITE) + lit(back(8.2, 17.7), [(2.3, 1.4, 5.0, 6.3, 2), (5.9, 1.4, 5.0, 6.3, 2), (4.1, 1.2, 7.4, 8.5, 2)], WHITE) + garage(back(8.2, 17.7), 4.1, 3.0, 2.6, "#d5d6d4", "#bcbdbb")
    b += pipes([(-.06, -.08), (8.26, -.08)], 6.4, rib) + spruce(-3.4, -1.0, 4.6, 8.2, "#4f7040") + lane((-6.4, -7.6), (-.4, -7.6), "pales", "#6a3f36", None, None, 1.5, 2.6) + thujas((8.8, -9.4), (15.0, -9.4), 6, .8, 2.2)
    put("440049837", "Sklep z łodziami pod czerwonym dachem, ul. Arnikowa 17", "a shop with a flat above it, white under steep red roofs of standing-seam sheet: a low gable breaks the front, solar panels fill the slope above it, and a second red roof with its own little gable shelters the two shop windows and a bench. Names are left out. The sides are half seen, the back is guessed.",
        [22.9717028, 53.8323050], 8.2, 17.7, colors(chalk, red, WHITE, stone), b, cap=[1.5, 6.7, 2, 16], seen="the front")


def wojciech(street):
    """The settlement of Wojciech across the lake, seen from its sand roads in 2012 and 2013."""
    put = writer(street, "ulica Wojciech", "2013-05")
    brick, sand, plum, rib, wood, oak, grey = "#d6cfc6", "#b9aea0", "#5d4a50", "#4f3e44", "#6d5544", "#8a5a34", "#8f8a84"
    F, L, R, B = wall(11.7), left(9.4), side(11.7, 9.4), back(11.7, 9.4)
    b = along(0, 11.7, 0, 9.4, 4.75, 9.7, 4.75, 4.7, brick, plum, rib, l=.55, r=.55, o=.75, step=.34) + foot((F, L, R, B), 1.75, sand)
    b += [on(line, 0, n, 1.75, 4.7, brick, out=.02, pattern="brick") for line, n in ((F, 11.7), (L, 9.4), (R, 9.4), (B, 11.7))] + [face(line, [(0, 4.7), (9.4, 4.7), (4.7, 9.6)], brick, out=.02, pattern="brick") for line in (L, R)]
    b += [body([(3.2, 4.5), (7.1, 4.5), (7.1, 6.95), (5.15, 9.2), (3.2, 6.95)], -.15, 4.0, brick)] + [face(wall(7.1, -.15, 3.2), [(.05, 7.0), (3.85, 7.0), (1.95, 9.15)], wood, out=.03)] + [on(wall(7.1, -.15, 3.2), .25 * k, .25 * k + .03, 7.0, 7.0 + max(.1, 2.1 - abs(1.95 - .25 * k) * 1.15), "#574435", out=.045) for k in range(1, 15)]
    b += slope(2.3, 5.15, -1.3, 4.6, 5.95, 9.3, plum, rib, axis="t", over=(0, 0), step=.34, thick=.12) + slope(5.15, 8.0, -1.3, 4.6, 9.3, 5.95, plum, rib, axis="t", over=(0, 0), step=.34, thick=.12)
    b += [slab(2.7, 7.6, -1.25, 0, 4.4, 4.58, grey)] + grid(((2.75, -1.2), (7.55, -1.2)), 0, 4.8, 4.58, 1.05, "iron", "#6a5a50") + leaf(wall(7.1, -.15, 3.2), .75, .9, 4.6, 6.8, oak, None, ((.15, .85, .12, .92),)) + lit(wall(7.1, -.15, 3.2), [(2.55, 1.55, 5.45, 6.85, 2)], oak)
    b += lit(F, [(2.05, 2.75, 2.5, 4.15, 3), (5.55, 1.35, 2.5, 4.15, 2)], WHITE, sill="#a59b8e") + leaf(F, 8.45, 1.0, 1.95, 4.2, WHITE, None, ((.15, .85, .1, .92),)) + lit(F, [(3.4, 1.1, .35, 1.05, 1), (10.3, 1.0, .35, 1.05, 1)], oak)
    b += lit(L, [(7.3, 1.35, 2.45, 4.1, 2), (2.6, 1.35, 2.45, 4.1, 2)], WHITE) + lit(L, [(5.35, 1.05, 5.7, 7.05, 2), (3.35, 1.05, 5.7, 7.05, 2), (3.2, 1.3, .3, 1.0, 2), (7.6, 1.2, .3, 1.0, 2)], oak, out=.05)
    b += [slab(5.6, 12.6, -3.3, -.02, 1.3, 1.46, "#9a9288")] + [slab(t, t + .16, -3.2, -3.04, 0, 1.3, "#7d756c") for t in (5.8, 8.0, 10.2, 12.3)]
    b += lit(R, [(2.6, 1.35, 2.45, 4.1, 2), (6.6, 1.35, 2.45, 4.1, 2), (4.0, 1.05, 5.7, 7.05, 2), (6.0, 1.05, 5.7, 7.05, 2)], WHITE) + lit(B, [(2.4, 1.6, 2.5, 4.1, 2), (6.0, 1.2, 2.5, 4.1, 2), (9.3, 1.6, 2.5, 4.1, 2)], WHITE) + pipes([(-.08, -.08)], 4.6, "#4a3d3a") + stack(8.8, 5.4, 9.0, 10.6, "#a5604c", .7, .6)
    put("440042710", "Dom z białej cegły z wielką facjatą, Wojciech 4", "a tall house of pale sand-lime brick left bare over a cement foot, under a steep plum-brown roof; one great gable of weathered upright boards leans out over a balcony in the middle of the long side, a terrace of planks on posts runs along the ground floor. The far side and the right gable are guessed. No fence is drawn: a few posts of wire stood there.",
        [23.0752420, 53.8648745], 11.7, 9.4, colors(brick, plum, WHITE, sand, chimney="#a5604c"), b, cap=[1.5, 10, 2, 7.5], seen="the front and the left gable")

    put = writer(street, "ulica Wojciech", "2013-05")
    pitch_, wine, red, white, trim = "#41302c", "#7a3344", "#9a3f42", "#eceae6", "#33262a"
    F, L, B, R = wall(10.1), left(8.2), back(10.1, 8.2), side(10.1, 8.2)
    b = [body([(0, LOW), (6.0, LOW), (6.0, 4.55), (3.5, 6.35), (0, 3.7)], 0, 8.2, pitch_), body([(5.98, LOW), (10.1, LOW), (10.1, 3.0), (5.98, 4.5)], .02, 8.2, red)] + slope(-.6, 3.5, -.45, 8.6, 3.25, 6.45, wine, "#6a2b3a", axis="t", over=(0, 0), step=.5, thick=.1) + slope(3.5, 6.0, -.45, 8.6, 6.45, 4.6, wine, "#6a2b3a", axis="t", over=(0, 0), step=.5, thick=.1) + slope(6.0, 10.6, -.45, 8.6, 4.6, 2.85, wine, "#6a2b3a", axis="t", over=(0, 0), step=.5, thick=.1)
    b += joints(F, 0, 6.0, [.3 + .2 * k for k in range(17)], trim, .012, .025) + joints(L, 0, 8.2, [.3 + .2 * k for k in range(17)], trim, .012, .025) + [face(F, [(6.0, 3.1), (10.1, 3.1), (10.1, 3.12), (6.0, 4.5)], pitch_, out=.02)] + [slope(-.62, 3.5, -.5, -.45, 3.05, 6.25, "#5a2632", axis="t", over=(0, 0), thick=.3)[0], slope(3.5, 6.0, -.5, -.45, 6.25, 4.4, "#5a2632", axis="t", over=(0, 0), thick=.3)[0], slope(6.0, 10.62, -.5, -.45, 4.4, 2.65, "#5a2632", axis="t", over=(0, 0), thick=.3)[0]]
    b += lit(F, [(4.75, .85, 1.15, 2.7, 2), (7.85, 1.3, 1.25, 2.65, 2), (3.55, 1.05, 4.2, 5.1, 2)], white, case=white, wide=.07) + lit(L, [(8.2 - 2.0, 1.0, 1.2, 2.75, 2)], white, case=white, wide=.07) + lit(L, [(8.2 - 5.9, 1.0, 1.2, 2.75, 2)], white, case=white, wide=.07) + [slab(-1.6, 0, 6.2, 8.2, LOW, 2.2, pitch_)] + slope(-1.9, 0, 6.0, 8.4, 2.2, 2.7, wine, axis="t", over=(0, 0), thick=.1)
    b += lit(R, [(2.0, .6, 1.3, 2.5, 1), (5.6, 1.0, 1.3, 2.5, 2)], white) + lit(B, [(2.2, 1.2, 1.25, 2.6, 2), (7.4, .9, 1.2, 2.6, 2)], white, case=white, wide=.07) + leaf(B, 5.0, .95, .2, 2.4, "#5a3f36") + [slab(6.4, 7.5, 1.0, 1.8, 3.7, 7.0, "#7d2f45"), slab(6.3, 7.6, .9, 1.9, 7.0, 7.1, "#5a2632")] + stack(3.5, 5.0, 5.9, 7.3, "#8a4f40", .6, .6) + clump(-2.0, 2.0, 3.4, 2.4, "#5d8a3c", "#7aa04c") + clump(8.6, -2.2, 3.4, 1.5, "#5d7a3c", "#7a9048")
    put("1104997312", "Ciemny drewniany dom pod wiśniowym dachem, Wojciech 18", "a timber house almost black, with white windows, its gable to the sand road under a wine-red sheet roof that runs down to the right, first steep and then flat, over a part painted brick red; a tall flue boxed in the same red sheet stands beside. The back and the right side are guessed.",
        [23.0712306, 53.8645059], 10.1, 8.2, colors(pitch_, wine, white, "#4a3f3a", chimney="#8a4f40"), b, cap=[1, 5.5, 2, 7], seen="the front and the left side")

    put = writer(street, "ulica Wojciech", "2013-05")
    red, rib, log, seam, dark, pale = "#a83e3a", "#8f322f", "#b5824e", "#8f6438", "#3d3a38", "#d9c9a8"
    a, z = 1.9, 16.3
    F, B = wall(z, 1.3, a), back(z, 12.0, a)
    end = [(1.3, LOW), (12.0, LOW), (12.0, 6.2), (7.0, 10.15), (1.3, 5.35)]
    b = [across(a, z, end, log)] + slope(a - .5, z + .5, .85, 7.0, 5.0, 10.25, red, rib, over=(0, 0), step=.34, thick=.14) + slope(a - .5, z + .5, 7.0, 12.5, 10.25, 5.75, red, rib, over=(0, 0), step=.34, thick=.14) + slope(a - .5, z + .5, -.1, 1.3, 2.95, 4.0, red, rib, over=(0, 0), step=.34, thick=.12)
    b += [face(line, [(0, 2.9), (1.5, 2.9), (3.6, 5.0), (3.3, 5.3)], red, out=.08) for line in (((z, .2), (z, 12.0)),)] + joints(F, 0, z - a, [.3 + .22 * k for k in range(23)], seam, .015, .03) + [q for line in (((a, 12.0), (a, 1.3)), ((z, 1.3), (z, 12.0))) for q in joints(line, 0, 10.7, [.3 + .22 * k for k in range(22)], seam, .015, .03)]
    b += lit(F, [(s, w, 3.95, 5.1, 1) for s, w in ((3.4, 1.0), (4.45, .75), (5.65, .75), (7.5, .9), (9.9, .8), (11.05, .85))], dark, case=pale, wide=.05) + lit(F, [(4.2, 1.6, .9, 2.3, 2), (10.7, 1.8, .9, 2.3, 3)], dark) + leaf(F, 7.6, 1.8, .1, 2.35, dark, None, ((.06, .46, .1, .92), (.54, .94, .1, .92)))
    b += [slab(5.6, 10.0, -.3, 1.3, 2.7, 2.85, "#a59a88")] + grid(((5.6, -.25), (10.0, -.25)), 0, 4.4, 2.85, 1.0, "iron", "#8a857c")
    k = 5.25 / 6.15
    b += [q for t in (4.2, 7.4, 11.2, 14.0) for q in slope(t - .42, t + .42, 3.9, 4.8, 5.15 + k * 3.05, 5.15 + k * 3.95, "#dfe9ee", over=(0, 0), thick=.06)] + stack(5.2, 7.2, 9.7, 11.0, "#c9a08a", .7, .5) + stack(9.6, 7.2, 9.7, 11.0, "#c9a08a", .8, .5)
    b += lit(((a, 12.0), (a, 1.3)), [(5.0, 1.2, 6.4, 7.7, 2), (3.0, 1.2, 1.0, 2.3, 2), (7.6, 1.2, 1.0, 2.3, 2)], dark) + lit(((z, 1.3), (z, 12.0)), [(5.6, 1.2, 6.4, 7.7, 2), (3.0, 1.2, 1.0, 2.3, 2), (7.6, 1.2, 1.0, 2.3, 2)], dark) + lit(B, [(2.0, 1.2, 1.0, 2.3, 2), (5.2, 1.2, 1.0, 2.3, 2), (9.0, 1.2, 1.0, 2.3, 2), (12.4, 1.2, 1.0, 2.3, 2), (3.4, 1.2, 4.0, 5.2, 2), (7.2, 1.2, 4.0, 5.2, 2), (11.0, 1.2, 4.0, 5.2, 2)], dark)
    b += [q for s in (0, 1, 2) for q in (on(((-2.0, -13.0), (17.0, -13.0)), 0, 19.0, .25 + .42 * s, .5 + .42 * s, "#8a4438", out=.03),)] + [slab(t, t + .12, -12.95, -12.8, 0, 1.45, "#6a352c") for t in (-2.0, 1.8, 5.6, 9.4, 13.2, 16.9)]
    put("440042715", "Czerwony dach nad domem z bali, Wojciech 12", "a long log-coloured house almost all roof: red metal tiles sweep down from the ridge, stop for a band of dark upper windows and go on in a skirt below them; four skylights, two chimneys, a fence of level brown boards by the road. It stands lower than the road, and pines hide part of it; the ground floor, the gables and the back are guessed.",
        [23.0736048, 53.8650704], 17.2, 11.8, colors(log, red, dark, "#8a8074", chimney="#c9a08a"), b, cap=[3, 15, 2.5, 11], seen="the upper half of the front")

    put = writer(street, "ulica Wojciech", "2012-07")
    dark, plank, board, tin, rib, white, ochre = "#4f3c33", "#5f493d", "#6d5648", "#a3aba9", "#8f9795", "#dedcd6", "#a8783c"
    F, L, V, B, R = wall(9.5, 0, 2.0), ((2.0, 9.7), (2.0, 0)), ((0, 7.6), (0, 2.1)), back(9.5, 9.7, 2.0), ((9.5, 0), (9.5, 4.7))
    b = [body([(2.0, LOW), (9.5, LOW), (9.5, 3.4), (5.5, 7.0), (2.0, 4.0)], 0, 9.7, dark), slab(0, 2.1, 2.1, 7.6, LOW, 2.95, dark), body([(9.4, LOW), (12.6, LOW), (12.6, 2.4), (9.4, 3.3)], 4.7, 9.7, plank)]
    b += slope(-.35, 5.5, -.55, 10.1, 2.75, 7.1, tin, rib, axis="t", over=(0, 0), step=.5, thick=.08) + slope(5.5, 9.9, -.55, 10.1, 7.1, 3.05, tin, rib, axis="t", over=(0, 0), step=.5, thick=.08) + slope(9.4, 12.9, 4.4, 9.9, 3.6, 2.45, tin, rib, axis="t", over=(0, 0), step=.5, thick=.08)
    b += [slab(1.9, 4.6, 2.9, 6.6, 3.4, 5.65, "#43332b")] + slope(1.6, 5.2, 2.6, 6.9, 5.6, 6.6, tin, axis="t", over=(0, 0), thick=.1) + lit(((1.9, 6.6), (1.9, 2.9)), [(1.85, 1.35, 4.05, 5.3, 2)], white, case=white, wide=.06)
    b += [on(line, s0, s1, 0, 1.05, board, out=.04) for line, s0, s1 in ((F, 0, 7.5), (L, 0, 2.1), (L, 7.6, 9.7), (V, 0, 5.5), (wall(2.0, 2.1), 0, 2.0))] + [q for line, s0, s1 in ((F, 0, 7.5), (V, 0, 5.5), (L, 7.6, 9.7)) for q in joints(line, s0, s1, [1.25 + .17 * k for k in range(11)], "#40302a", .015, .02)] + [on(F, .25 * k, .25 * k + .02, .05, 1.0, "#5a463b", out=.055) for k in range(1, 30)]
    b += lit(F, [(1.65, .85, 1.2, 2.75, 2), (4.95, .85, 1.2, 2.75, 2), (3.4, .9, 4.3, 5.4, 2)], white, case=white, wide=.06) + lit(L, [(9.7 - 1.35, 1.1, 1.15, 2.35, 2), (.75, 1.0, 1.2, 2.4, 2)], white, case=white, wide=.06) + lit(V, [(7.6 - 3.8, 1.5, 1.1, 2.1, 2), (.75, .9, 1.1, 2.1, 2)], white, case=white, wide=.05) + [on(V, .1, .1 + .5, 1.1, 2.6, ochre, out=.05), on(V, 4.7, 5.35, 1.2, 2.7, ochre, out=.05)] + lit(wall(2.0, 2.1), [(1.0, 1.1, 1.15, 2.15, 2)], white, case=white, wide=.05)
    b += lit(R, [(2.4, .9, 1.2, 2.5, 2)], white, case=white, wide=.06) + leaf(wall(12.6, 4.7, 9.5), 1.5, .95, .1, 2.1, "#6d5040") + lit(B, [(2.0, .9, 1.2, 2.6, 2), (5.4, .9, 1.2, 2.6, 2)], white, case=white, wide=.06) + lit(((12.6, 4.7), (12.6, 9.7)), [(2.5, .9, 1.1, 2.1, 1)], white) + stack(5.7, 4.4, 6.4, 8.0, "#8f5f40", .7, .6, pattern="brick") + pipes([(1.9, -.1)], 3.8, "#b5bab9")
    b += net((-6.0, -9.0), (9.0, -11.0), "#4a4d4f", high=1.4) + tree(-3.2, 1.8, 3.6, 1.6, 5.8) + tree(4.2, -6.4, 3.0, 1.8, 6.0)
    put("1104997315", "Drewniany dom na skarpie, Wojciech 11", "an old timber house high above the road: dark level boards over a tall skirting of upright ones, white windows in pairs, a long grey sheet roof that runs down over a glazed bay at the side, and in that slope a wide boarded dormer; a chimney of red brick and an apple orchard below. The right wing and the back are guessed.",
        [23.0711894, 53.8623819], 12.6, 9.7, colors(dark, tin, white, board, chimney="#8f5f40"), b, cap=[3, 9, 1, 8.5], seen="the left side and the front gable")

    # two halves of one long low house
    put = writer(street, "ulica Wojciech", "2013-05")
    dark, silver, plank, white, bare, felt = "#4a3730", "#c5cbcd", "#6a5a4e", "#d8dcda", "#a39a90", "#7f7768"
    V, K, L, B = wall(4.6, 0, .5), wall(7.1, 1.4, 4.6), ((.0, 10.8), (0, 2.6)), back(7.3, 10.8)
    b = [slab(.5, 4.6, 0, 2.7, LOW, 2.6, plank), slab(4.6, 7.1, 1.4, 2.7, LOW, 2.8, bare), across(.0, 7.2, [(2.6, LOW), (10.8, LOW), (10.8, 3.0), (6.6, 5.85), (2.6, 3.8)], dark)] + slope(-.15, 7.55, -.4, 6.6, 2.5, 5.95, silver, "#aab1b3", over=(0, 0), step=.6, thick=.07) + slope(-.15, 7.55, 6.6, 11.3, 5.95, 2.75, silver, "#aab1b3", over=(0, 0), step=.6, thick=.07)
    b += [body([(1.4, LOW), (7.3, LOW), (7.3, 3.0), (4.35, 5.25), (1.4, 3.0)], 10.8, 14.8, dark), slab(4.0, 5.8, 14.8, 16.1, LOW, 2.3, plank)] + slope(1.0, 4.35, 9.0, 15.2, 2.7, 5.35, silver, axis="t", over=(0, 0), thick=.08) + slope(4.35, 7.7, 9.0, 15.2, 5.35, 2.7, silver, axis="t", over=(0, 0), thick=.08) + slope(3.8, 6.0, 14.8, 16.4, 2.6, 2.3, silver, over=(0, 0), thick=.08)
    b += planks(V, 0, 4.1, .1, 1.25, (plank, "#5c4d43", "#756457")) + [on(V, 0, 4.1, 1.28, 1.4, "#54463c", out=.06)] + lit(V, [(.95, 1.55, 1.42, 2.42, 3), (3.15, 1.6, 1.42, 2.42, 3)], "#c9cdc9", glass="#8a999e") + levels(K, .85, 2.45, .25, 2.7, (bare, "#958c82", "#aea59a"), wide=.28) + leaf(K, .45, .75, .3, 2.45, "#7a6e60", None, ((.15, .85, .5, .92),)) + lit(((.5, 2.6), (.5, 0)), [(1.3, 1.5, 1.42, 2.42, 2)], "#c9cdc9", glass="#8a999e")
    b += lit(((7.2, 2.6), (7.2, 10.8)), [(2.4, .9, 1.1, 2.5, 2), (5.6, .9, 1.1, 2.5, 2), (4.0, .8, 3.8, 4.7, 2)], white, case=white, wide=.07) + lit(((1.4, 14.8), (1.4, 10.8)), [(2.0, .9, 1.1, 2.4, 2)], white, case=white, wide=.07) + lit(((7.3, 10.8), (7.3, 14.8)), [(2.0, .9, 1.1, 2.4, 2)], white, case=white, wide=.07) + pipes([(7.3, 1.3)], 2.5, "#b9bec0") + stack(2.4, 6.6, 5.4, 6.7, "#8a5a48", .6, .5)
    b += lane((-2.2, -9.6), (9.0, -11.2), "none", "#6a5f54", None, None, .1, 3.0) + [on(((-2.0, -9.6), (9.0, -11.2)), 0, 11.1, .62, .74, "#7d7166", out=.04)] + [slab(t, t + .14, d, d + .14, 0, .85, "#6a5f54") for t, d in ((-2.0, -9.65), (1.7, -10.2), (5.4, -10.7), (8.9, -11.25))]
    put("1104997343", "Dom z oszkloną werandą, Wojciech 22", "the right half of a long low timber house: a glazed porch over upright boards and a corner of bare logs with a plank door, all under one slope of silver sheet; a wing goes back behind it. A flag hung by the door is left out. The right gable, the wing and the back are guessed; a fence of single rails stands by the road.",
        [23.0695199, 53.8638829], 7.3, 16.1, colors(dark, silver, white, "#7d7468", chimney="#8a5a48"), b, cap=[1, 6.5, 3.5, 9.5], seen="the front")
    F, L, B = wall(5.6), ((0, 0), (0, 0)), back(5.1, 8.2, .5)
    b = [across(.25, 5.6, [(0, LOW), (8.2, LOW), (8.2, 2.7), (4.0, 5.65), (0, 2.95)], dark)] + slope(-.2, 5.55, -.5, 4.0, 2.6, 5.75, felt, "#6f685a", over=(0, 0), step=1.0, thick=.07) + slope(-.2, 5.55, 4.0, 8.6, 5.75, 2.4, felt, "#6f685a", over=(0, 0), step=1.0, thick=.07) + pent(.6, 5.0, 8.2, 10.6, 2.45, 2.0, plank, felt, over=(.15, .2))
    b += joints(F, .25, 5.6, [.3 + .2 * k for k in range(13)], "#3b2b26", .012, .025) + lit(F, [(1.35, .95, 1.1, 2.65, 2), (4.2, .95, 1.1, 2.65, 2)], white, case=white, wide=.1, glass="#7f9a94") + lit(((.25, 8.2), (.25, 0)), [(2.6, .9, 1.1, 2.5, 2), (5.6, .9, 1.1, 2.5, 2), (4.2, .7, 3.7, 4.5, 2)], white, case=white, wide=.08) + leaf(back(5.0, 10.6, .6), 2.2, .9, .05, 1.85, "#5a4a40") + lit(back(5.0, 10.6, .6), [(3.6, .7, 1.0, 1.6, 1)], white) + clump(2.8, -2.0, 2.6, 1.7, "#6d9a3c", "#86b04c") + clump(-1.6, -1.2, 3.6, 3.4, "#5d8038", "#6d9044")
    put("1104997345", "Lewa połowa długiego drewnianego domu, Wojciech 24", "the left half of the same house: level boards almost black, two windows in broad white frames, a slope of old brown-grey sheet; a low lean-to behind. The left gable stands behind bushes and is guessed, like the back.",
        [23.0694386, 53.8638489], 5.6, 10.8, colors(dark, felt, white, "#6d645a"), b, cap=[1, 5, 1.5, 6.5], seen="the front")


def mlodosci(street):
    """Two low houses, a cabin in white boards and a garage of green sheet between Młodości and Żurawia."""
    put = writer(street, "ulica Młodości", "2024-09")
    white, edge, cream, brown = "#efeeea", "#9a6a5a", "#d6cbb8", "#7a5a4c"
    F, L, B, R = wall(11.7), left(12.2), back(11.7, 12.2), side(11.7, 12.2)
    b = [body([(0, LOW), (11.7, LOW), (11.7, 3.05), (5.9, 3.9), (0, 3.05)], 0, 12.2, white)] + slope(-.4, 5.9, -.3, 12.4, 3.05, 3.98, edge, axis="t", over=(0, 0), thick=.18) + slope(5.9, 12.1, -.3, 12.4, 3.98, 3.05, edge, axis="t", over=(0, 0), thick=.18)
    b += lit(F, [(3.5, 1.0, 1.3, 2.7, 1), (8.4, 1.4, 1.3, 2.7, 2)], WHITE) + [on(F, 3.0, 4.0, 2.5, 2.8, "#d9d6ce", out=.08), slab(-1.9, 0, .3, 4.6, 2.55, 2.7, brown), slab(-1.8, -1.7, .4, .5, 0, 2.55, brown), slab(-1.8, -1.7, 4.4, 4.5, 0, 2.55, brown), on(L, 7.4, 11.8, 0, 2.5, cream, out=.03)] + [on(L, 7.4 + .55 * k, 7.43 + .55 * k, 0, 2.5, "#b5a994", out=.045) for k in range(1, 8)] + leaf(L, 10.6, 1.0, .05, 2.2, brown)
    b += lit(L, [(3.0, 1.3, 1.2, 2.5, 2)], WHITE) + lit(R, [(3.0, 1.4, 1.2, 2.5, 2), (8.0, 1.4, 1.2, 2.5, 2)], WHITE) + lit(B, [(2.6, 1.4, 1.2, 2.5, 2), (6.0, 1.4, 1.2, 2.5, 2), (9.2, 1.4, 1.2, 2.5, 2)], WHITE) + stack(2.5, 2.4, 3.3, 4.7, "#a8705a", .7, .5)
    b += thujas((6.4, -1.4), (10.6, -1.4), 5, 1.4, 3.0) + thujas((-6.4, 1.0), (-3.4, 1.0), 4, 1.2, 2.6) + spruce(-1.6, -1.8, 2.0, 2.8, "#8aa09a")
    put("1085184771", "Biały parterowy dom za polaną, ul. Młodości", "a low white house at the end of a grass track, under a wide flat gable with a brick-pink edge, a stout chimney, a carport along the left side; clipped thujas hide the right half of the front. That half, the right side and the back are guessed.",
        [22.9715941, 53.8427465], 11.7, 12.2, colors(white, edge, WHITE, "#d6d2c8", chimney="#a8705a"), b, cap=[2, 9.5, 2, 10], seen="the left half of the front")

    put = writer(street, "ulica Żurawia", "2024-08")
    tin, door, bark, roof = "#7f9486", "#33302f", "#5a3b30", "#5d4a42"
    F, U, L, R = wall(4.2, 0, .5), wall(4.4, 5.6), ((0, 15.5), (0, 5.7)), side(4.4, 15.5)
    b = [slab(.5, 4.2, .1, 5.7, LOW, 2.05, tin)] + slope(.3, 4.5, -.1, 5.7, 2.05, 2.45, "#b8b3a4", over=(0, 0), thick=.07) + [on(F, .1 * k, .1 * k + .03, 0, 2.0, "#6b8072", out=.02) for k in range(1, 37)] + [on(F, 1.2, 3.35, .02, 1.88, door, out=.05), slab(4.15, 4.25, 0, .1, 0, 2.05, "#5f7466")]
    b += [body([(0, LOW), (4.4, LOW), (4.4, 3.8), (0, 2.7)], 5.7, 15.5, bark)] + slope(-.35, 4.7, 5.3, 15.8, 2.62, 3.9, roof, axis="t", over=(0, 0), thick=.1) + planks(U, 0, 4.4, 2.3, (2.72, 3.75), (bark, "#4f332a", "#66463a"), wide=.2) + planks(L, 0, 9.8, .05, 2.65, (bark, "#4f332a", "#66463a"), wide=.22) + planks(R, 5.7, 15.5, .05, 3.7, (bark, "#4f332a", "#66463a"), wide=.22) + leaf(L, 5.6, .95, .05, 2.0, "#46302a") + plankdoor(back(4.4, 15.5), 2.2, 1.8, .05, 2.1, ("#46302a", "#3d2a25"))
    b += [slab(-1.4, -.3, 1.0, 2.0, .15 + .42 * j, .5 + .42 * j, ("#8a7f70", "#776d60")[j % 2]) for j in range(4)] + cypress(5.4, -1.4, 2.6, 5.4) + cypress(7.0, -.8, 2.6, 5.0)
    put("440050113", "Garaż z zielonej blachy, ul. Żurawia", "a garage of pale green corrugated sheet with a black gate, and behind it a taller shed of dark brown boards under one slope; pallets stacked beside, tall thujas to the right. The far end is guessed.",
        [22.9600501, 53.8466306], 4.4, 15.5, colors(tin, roof, DARK, "#7d776c"), b, cap=[.8, 3.8, 6.5, 14], seen="the front")

    put = writer(street, "ulica Młodości", "2024-08")
    board, seam, rust, black, brick = "#eceae4", "#cfccc4", "#8a5f4c", "#3c3634", "#8f4f40"
    F, L, R, B = wall(7.2, 6.2), ((0, 16.4), (0, 6.2)), ((7.2, 6.2), (7.2, 16.4)), back(6.8, 16.4)
    b = gable(0, 7.2, 6.2, 16.4, 5.0, 7.95, 5.15, 4.2, board, rust, "#7a5243", f=.25, k=.2, l=.3, r=.25, step=.5, thick=.08) + [q for line, n in ((L, 10.2), (R, 10.2)) for q in joints(line, 0, n, [.4 + .24 * k for k in range(19)], seam, .015, .025)] + joints(F, 0, 7.2, [.4 + .24 * k for k in range(19)], seam, .015, .025) + joints(F, 1.2, 6.2, [5.1 + .24 * k for k in range(4)], seam, .015, .025) + joints(F, 2.8, 5.4, [6.1 + .24 * k for k in range(4)], seam, .015, .025)
    b += lit(F, [(4.65, 1.05, 5.4, 6.7, 1), (2.45, 1.75, 3.3, 4.35, 2)], black, case=black, wide=.07) + [on(F, 0, 3.4, 2.7, 3.2, black, out=.04), slab(-.04, .0, 6.1, 6.25, 0, 5.0, black), on(L, 8.5, 10.2, 2.4, 2.9, black, out=.04)] + [slab(.5, 5.4, 0, 6.2, LOW, 2.75, board)] + slope(.3, 5.6, -.2, 6.2, 2.75, 3.1, "#6a625c", over=(0, 0), thick=.1) + joints(wall(5.4, 0, .5), 0, 4.9, [.4 + .24 * k for k in range(9)], seam, .015, .025) + lit(wall(5.4, 0, .5), [(1.6, 1.2, 1.0, 2.2, 2)], black) + leaf(wall(5.4, 0, .5), 3.6, .95, .05, 2.1, black)
    b += lit(L, [(3.0, 1.0, 1.4, 2.6, 2), (3.0, .9, 3.6, 4.5, 1)], black) + lit(R, [(3.0, 1.2, 1.3, 2.6, 2), (7.2, 1.2, 1.3, 2.6, 2)], black) + lit(B, [(2.0, 1.2, 1.3, 2.6, 2), (5.0, 1.2, 1.3, 2.6, 2), (3.0, 1.1, 5.2, 6.4, 2)], black) + stack(1.7, 11.6, 5.8, 8.3, brick, .9, .7, pattern="brick") + stack(.7, 8.4, 5.2, 6.3, brick, .5, .5, pattern="brick")
    b += [q for k in range(5) for q in clump(1.4 + .75 * k, -2.0, 1.3, 2.3, "#4f6a34", "#5d7a3c")] + clump(-1.6, 9.0, 2.6, 2.6, "#5d7a3c", "#6d8a48")
    put("440050195", "Dom w białych deskach z ceglanym kominem, ul. Młodości", "a narrow house clad in white boards with black windows and black bands, a rust-brown roof with its gable to the street and a big chimney of dark brick; a low flat part before it hides behind a hedge. That part, the right side and the back are guessed.",
        [22.9624686, 53.8461769], 6.9, 16.4, colors(board, rust, black, "#bdb8ae", chimney=brick), b, cap=[1, 6, 7.5, 15.5], seen="the front gable and the left side")

    put = writer(street, "ulica Młodości", "2012-07")
    grey, band, wood, roof = "#a59d92", "#b07a5c", "#5d3a30", "#5a4c46"
    F, L, R, B = wall(12.3), left(6.9), side(12.3, 6.9), back(12.3, 6.9)
    b = [across(0, 12.3, [(0, LOW), (6.9, LOW), (6.9, 4.7), (0, 5.5)], grey)] + slope(0, 12.3, 0, 6.9, 5.6, 4.75, roof, over=(.2, .3), thick=.12) + [on(F, 0, 12.3, 3.25, 3.42, band, out=.03)]
    b += leaf(F, 4.75, .95, .2, 2.4, wood) + leaf(F, 7.65, .85, 3.55, 5.1, wood) + lit(F, [(3.5, .55, 1.6, 2.5, 1), (7.85, .9, 1.2, 2.5, 2), (2.0, 1.2, 3.8, 4.9, 2)], "#e4e2da") + garage(F, 10.4, 2.5, 2.4, "#5a3a32", "#46302a") + lit(L, [(3.4, 1.0, 3.6, 4.6, 2)], "#e4e2da") + lit(R, [(3.4, 1.0, 1.4, 2.6, 2), (3.4, 1.0, 3.7, 4.5, 2)], "#e4e2da") + lit(B, [(2.4, 1.2, 1.3, 2.5, 2), (6.2, 1.2, 1.3, 2.5, 2), (9.8, 1.2, 1.3, 2.5, 2), (4.2, 1.1, 3.5, 4.4, 2), (8.0, 1.1, 3.5, 4.4, 2)], "#e4e2da") + stack(2.0, 4.0, 5.0, 6.3, "#a88a78", .6, .5)
    b += [q for t in (1.0, 5.9, 8.9, 10.8) for q in cypress(t, -2.4, 1.2, 4.4, ("#4a5f34", "#5d6d3a", "#6a5a38"))]
    put("377721062", "Szary budynek w głębi podwórza, ul. Młodości", "a grey building across the end of a yard, two low floors under a slope that falls away from the street, a thin ochre band between them, two brown doors, one of them high in the wall; tall junipers before it. The garage door, the sides and the back are guessed.",
        [22.9667665, 53.8439194], 12.3, 6.9, colors(grey, roof, "#e4e2da", "#8a8278", chimney="#a88a78"), b, cap=[1, 11, 1.5, 5.5], seen="the front between the trees")


def warynskiego(street):
    """Waryńskiego between the church and Perstuńska, with the houses that Śluzowa and Krótka show."""
    put = writer(street, "ulica Ludwika Waryńskiego and ulica Śluzowa", "2024-09")
    red, blocks, slab_, tin, wood, chalk = "#b5654a", "#c9c6bf", "#a9a49c", "#7d8a84", "#5d3f33", "#d9d8d4"
    F, S, T, B = wall(6.6), side(6.6, 4.3), ((5.65, 4.3), (5.65, 14.1)), back(5.7, 14.1, .3)
    b = [body([(0, LOW), (6.6, LOW), (6.6, 7.55), (0, 8.4)], 0, 4.3, red), body([(.2, LOW), (5.65, LOW), (5.65, 7.1), (.2, 7.8)], 4.3, 14.1, chalk)] + slope(-.2, 7.2, -.25, 4.5, 8.4, 7.45, tin, "#6d7a74", axis="t", over=(0, 0), step=.5, thick=.1) + slope(0, 6.0, 4.4, 14.3, 7.85, 7.1, "#6a5a52", axis="t", over=(0, 0), thick=.12)
    b += [on(F, 0, 6.6, 5.2, 8.0, blocks, out=.02), on(F, 0, 6.6, 5.0, 5.22, slab_, out=.04), on(S, 0, 4.3, 5.0, 5.22, slab_, out=.04), on(F, 0, 6.6, 1.9, 2.1, slab_, out=.04), on(S, 0, 4.3, 2.0, 2.3, slab_, out=.04)] + blockwork(F, 0, 6.6, 5.3, 7.9, "#a9a69f", .25, .6, .035) + blockwork(F, 0, 6.6, .1, 4.95, "#9a5340", .22, .32, .015) + blockwork(S, 0, 4.3, .1, 7.4, "#9a5340", .22, .32, .015)
    b += slope(4.2, 7.3, .4, 2.35, 7.5, 9.0, tin, "#6d7a74", over=(0, 0), step=.5, thick=.1) + slope(4.2, 7.3, 2.35, 4.4, 9.0, 7.5, tin, "#6d7a74", over=(0, 0), step=.5, thick=.1) + [face(S, [(.6, 7.4), (4.1, 7.4), (2.35, 8.9)], "#6d4a3a", out=.02)]
    b += lit(S, [(2.1, 1.55, 6.05, 7.35, 2), (2.1, 1.8, 3.2, 4.65, 2)], wood) + garage(S, 2.2, 2.5, 1.95, "#c49a62", "#a87f4c") + lit(T, [(3.0, .55, 4.2, 5.6, 1), (5.2, 1.1, 4.25, 5.65, 2), (5.2, 1.0, 6.2, 6.7, 1), (5.2, 1.1, 1.5, 2.8, 2)], wood) + joints(T, 0, 9.8, [.4 + .22 * k for k in range(29)], "#bdbcb8", .015, .02)
    b += [slab(5.65, 7.1, 4.4, 7.4, 3.3, 3.46, "#8a8680"), slab(6.95, 7.05, 4.5, 4.6, 0, 3.3, "#6a6660"), slab(6.95, 7.05, 7.2, 7.3, 0, 3.3, "#6a6660")] + grid(((7.05, 4.4), (7.05, 7.4)), 0, 3.0, 3.46, .9, "iron", "#5a5650") + lit(B, [(2.0, 1.2, 4.2, 5.5, 2), (2.0, 1.2, 1.4, 2.7, 2)], WHITE) + lit(((.2, 14.1), (.2, 4.3)), [(3.0, 1.2, 4.2, 5.5, 2), (7.0, 1.2, 4.2, 5.5, 2)], WHITE)
    b += [slab(7.8 + 1.15 * k, 8.98 + 1.15 * k, -2.4 + .02 * (k % 2), -1.4 + .02 * (k % 2), 0, 1.5 + .04 * (k % 3), ("#56732f", "#4d6a2b", "#5d7a34")[k % 3]) for k in range(8)]
    put("1106006224", "Dobudówka z czerwonych pustaków, ul. Śluzowa", "a tall extension still unplastered: red hollow blocks below, pale breeze blocks above the concrete ring, a small gable of new sheet over two brown windows; the older narrow house behind it is clad in white boards and carries a balcony. The street end has no window. The back and the garden side of the older part are guessed.",
        [22.9967008, 53.8412610], 6.6, 14.1, colors(red, tin, wood, slab_), b, cap=[1, 5.5, 1, 3.5], seen="the street end and the right side")

    put = writer(street, "ulica Krótka and ulica Ludwika Waryńskiego", "2024-09")
    olive, drab, red, white, brown = "#bdb16a", "#a8a072", "#8f463e", "#f0f0ec", "#5d4a3a"
    F, L, R, B = wall(8.9), left(11.0), side(8.9, 11.0), back(8.9, 11.0)
    b = [across(0, 8.9, [(0, LOW), (11.0, LOW), (11.0, 5.9), (5.6, 8.35), (0, 5.9)], olive)] + slope(-.35, 9.25, -.4, 5.6, 5.75, 8.45, red, "#7d3b34", over=(0, 0), step=.5, thick=.12) + slope(-.35, 9.25, 5.6, 11.4, 8.45, 5.75, red, "#7d3b34", over=(0, 0), step=.5, thick=.12) + [on(R, 0, 11.0, 0, 5.85, drab, out=.012), face(R, [(0, 5.85), (11.0, 5.85), (11.0, 5.9), (5.6, 8.3), (0, 5.9)], drab, out=.012)]
    b += lit(F, [(2.0, 1.6, 4.0, 5.35, 2), (5.05, 1.7, 4.0, 5.3, 2), (1.95, 1.45, 1.3, 2.6, 2)], white, case=white, wide=.1) + porch(5.5, 7.4, 1.4, 2.75, 3.75, brown, brown) + leaf(F, 6.4, .95, .3, 2.4, brown) + lit(L, [(5.6, 1.2, 4.0, 5.3, 2)], white, case=white, wide=.1) + lit(R, [(3.0, .8, 4.2, 5.4, 1)], white)
    b += [slab(2.8, 6.1, 11.0, 13.5, LOW, 6.0, olive)] + slope(2.5, 6.4, 10.9, 13.9, 6.15, 5.55, red, over=(0, 0), thick=.1) + lit(B, [(1.4, 1.5, 4.0, 5.4, 2), (7.6, .9, 4.0, 5.4, 1), (1.4, 1.5, 1.3, 2.7, 2)], white) + lit(back(6.1, 13.5, 2.8), [(1.6, 1.5, 4.0, 5.4, 2), (1.6, 1.5, 1.3, 2.7, 2)], white)
    b += stack(4.6, 5.0, 7.9, 9.2, "#8a463a", .8, .6) + pipes([(.08, -.1), (8.8, -.1)], 5.6, "#5d4038")
    put("439595279", "Oliwkowy dom za starymi tujami, ul. Śluzowa", "a two-storey house of olive-yellow render with white window frames under a red sheet roof, one end wall blank but for a slit of glass; an entrance porch under a small gable faces Krótka. The ground floor stands behind a low house and is partly guessed, as are the windows of the garden side seen only over hedges.",
        [22.9962521, 53.8414200], 8.9, 13.5, colors(olive, red, white, "#9a9068", chimney="#8a463a"), b, cap=[1.5, 7.5, 2, 9.5], seen="the upper floor from Krótka and the end towards Waryńskiego")

    put = writer(street, "ulica Ludwika Waryńskiego and ulica Perstuńska", "2024-09")
    pale, dun, tile, column, green = "#dfdcd4", "#8f867c", "#6b5248", "#e9e5dc", "#3f8a78"
    U, L = wall(8.0, 5.2), left(10.4)
    b = [across(0, 8.0, [(5.2, LOW), (10.4, LOW), (10.4, 4.15), (5.2, 5.05)], pale)] + slope(0, 8.0, 5.2, 10.4, 5.05, 4.15, "#7d5a50", over=(.12, .15), thick=.12)
    b += slope(-1.0, 8.3, -.7, 5.2, 2.45, 3.3, tile, "#5c463d", over=(0, 0), step=.33, thick=.1) + [slab(-1.0, 8.3, -.72, -.6, 2.3, 2.5, "#5a463e")] + [slab(t - .28, t + .28, -.25, .3, 0, 2.4, column) for t in (.4, 4.45, 7.7)] + [slab(-.6, 8.2, -.6, 5.2, 0, .1, "#b5b1a9")]
    b += [on(L, 0, 5.2, 0, 4.1, dun, out=.02), face(L, [(0, 4.1), (5.2, 4.1), (5.2, 5.0), (0, 4.15)], dun, out=.02), on(L, .9, 4.1, .05, 2.35, "#e4e2dc", out=.04)] + garage(L, 2.5, 2.9, 2.2, green, "#33705f") + leaf(U, 2.2, 1.0, .1, 2.2, "#5a463e") + lit(U, [(5.6, 1.5, 1.0, 2.2, 2)], "#5a463e") + lit(back(8.0, 10.4), [(2.4, 1.2, 1.4, 2.4, 2), (5.6, 1.2, 1.4, 2.4, 2)], WHITE) + lit(side(8.0, 10.4), [(7.8, 1.2, 1.4, 2.4, 2)], WHITE)
    b += [q for t in (.2, 4.2) for q in (slab(t - .2, t + .2, -1.1, -.7, 0, .55, "#d9d6cf"), *clump(t, -.9, .9, .6, "#c97a9a", "#d9a0b8", .5))] + cypress(6.7, -2.2, 1.9, 3.6, ("#4a6d38", "#557c40", "#406230"))
    put("gugik-763457-670925", "Garaż z zadaszonym tarasem, ul. Perstuńska", "a tall flat garage whose garden side opens under a wide canopy of brown tiles on thick pale posts, with tubs of pink flowers; its green gate faces Perstuńska in a drab grey wall (July 2012). The back and the openings under the canopy are guessed.",
        [23.0056225, 53.8359628], 8.0, 10.4, colors(pale, tile, WHITE, "#bdb8ae"), b, cap=[1, 7, 6, 9.8], seen="the garden front and the end with the gate")

    put = writer(street, "ulica Ludwika Waryńskiego", "2024-09")
    brick, course, ring, tile, rib, white, door = "#d09a82", "#b87a62", "#cfc8bd", "#6a4a40", "#5b3f37", "#eceae6", "#8a5a42"
    a, z, D, E, P = .5, 10.4, 15.1, 8.35, 12.55
    F, R, L, B = wall(z, 0, a), ((z, 0), (z, D)), ((a, D), (a, 0)), back(z, D, a)
    b = [body([(a, LOW), (z, LOW), (z, E), (5.45, P), (a, E)], 0, D, brick), slab(0, 10.9, 6.2, 9.6, LOW, 8.3, brick)]
    b += slope(-.4, 5.45, -.7, D + .7, 7.7, 12.65, tile, rib, axis="t", over=(0, 0), step=.34, thick=.14) + slope(5.45, 11.3, -.7, D + .7, 12.65, 7.7, tile, rib, axis="t", over=(0, 0), step=.34, thick=.14)
    for s0, s1, m in ((-.55, 3.4, -1), (7.5, 11.45, 1)):                        # the cross gables over the shallow side bays
        lo, hi = (s0, s1) if m < 0 else (s1, s0)
        b += slope(min(lo, hi), max(lo, hi), 5.6, 7.9, 8.05, 10.2, tile, over=(0, 0), thick=.12) + slope(min(lo, hi), max(lo, hi), 7.9, 10.2, 10.2, 8.05, tile, over=(0, 0), thick=.12)
    b += [face(line, [(6.25 if line is R else D - 9.55, 8.2), (9.55 if line is R else D - 6.25, 8.2), (7.9 if line is R else D - 7.9, 9.9)], brick, out=.52) for line in (R, L)]
    for line, n in ((F, z - a), (B, z - a), (R, D), (L, D)):
        b += [on(line, 0, n, y, y + .42, ring, out=.03) for y in (1.95, 4.85, 7.9)] + blockwork(line, 0, n, .1, 7.85, course, .24, .5, .015)
    b += blockwork(F, 1.6, 8.3, 8.4, 10.6, course, .24, .5, .015)
    for y0, y1 in ((3.4, 4.75), (6.4, 7.75)):
        b += lit(F, [(s, .75, y0, y1, 1) for s in (1.55, 3.0, 6.4, 7.7)], white, case=white, wide=.05) + lit(B, [(s, .8, y0, y1, 1) for s in (1.6, 3.2, 6.6, 8.2)], white, case=white, wide=.05) + lit(R, [(s, .75, y0, y1, 1) for s in (1.4, 4.2, 11.0, 13.4)], white, case=white, wide=.05) + lit(L, [(s, .75, y0, y1, 1) for s in (1.6, 4.0, 11.2, 13.6)], white, case=white, wide=.05)
        b += lit(((10.9, 6.2), (10.9, 9.6)), [(1.1, .75, y0, y1, 1), (2.3, .75, y0, y1, 1)], white, case=white, wide=.05) + lit(((0, 9.6), (0, 6.2)), [(1.1, .75, y0, y1, 1), (2.3, .75, y0, y1, 1)], white, case=white, wide=.05)
    for line, m in ((F, 4.95), (B, 4.95)):                                      # three windows in the gable, the outer two cut to the slope
        b += [face(line, [(m - 1.9, 8.75), (m - 1.05, 8.75), (m - 1.05, 10.0), (m - 1.9, 9.35)], white, out=.04), face(line, [(m - 1.78, 8.87), (m - 1.17, 8.87), (m - 1.17, 9.78), (m - 1.78, 9.3)], "#4d575c", out=.055), face(line, [(m + 1.05, 8.75), (m + 1.9, 8.75), (m + 1.9, 9.35), (m + 1.05, 10.0)], white, out=.04), face(line, [(m + 1.17, 8.87), (m + 1.78, 8.87), (m + 1.78, 9.3), (m + 1.17, 9.78)], "#4d575c", out=.055)] + lit(line, [(m, .75, 8.75, 10.2, 1)], white, case=white, wide=.05)
    b += [q for s in (1.65, 4.75, 7.75) for q in garage(F, s, 2.35, 1.9, door, "#6d4532")] + stack(3.9, 9.2, 10.2, 13.0, "#d9b978", 1.0, 3.4, pattern="brick") + lit(L, [(13.6, .9, .4, 1.6, 1)], white) + [q for k in range(5) for q in slope(3.0 - .02 * k, 5.2, 1.2 + 1.7 * k, 2.75 + 1.7 * k, 10.75, 12.62, "#3a4656", axis="t", over=(0, 0), thick=.06)]
    b += thujas((-2.9, 10.6), (-2.9, 14.6), 3, 2.1, 6.4)
    put("991711638", "Plebania z surowej cegły, pl. ks. Szkiłądzia 1", "the tall presbytery beside the modern church, never rendered: salmon hollow brick with pale mortar between concrete rings, narrow white windows in pairs, a gable with three windows of which the outer two follow the slope, brown tiles, solar panels, a long chimney of yellow brick, three brown garage doors in the end towards the street. The far side and the rear gable repeat what is seen.",
        [22.9957344, 53.8424852], 10.9, 15.1, colors(brick, tile, white, ring, chimney="#d9b978"), b, cap=[2, 9, 2, 13], seen="the street end and the side by the church")

    put = writer(street, "ulica Ludwika Waryńskiego", "2013-05")
    block, joint, felt, brown, white = "#a9aaa4", "#8b8c86", "#5d6a62", "#4f3a32", "#e4e2dc"
    F, L, R, B = wall(8.9), left(10.4), side(8.9, 10.4), back(8.9, 10.4)
    b = gable(0, 8.9, 0, 10.2, 8.8, 11.55, 8.75, 4.55, block, felt, "#4f5a53", f=.55, k=.4, l=.7, r=.7, step=.8, thick=.12)
    for line, n in ((F, 8.9), (L, 10.2), (R, 10.2), (B, 8.9)):
        b += blockwork(line, 0, n, .1, 8.7, joint, .3, .6, .015)
    b += [on(F, 0, 8.9, y, y + .2, "#bdbcb6", out=.03) for y in (5.2, 8.35)] + blockwork(F, 1.6, 7.4, 8.8, 10.0, joint, .3, .6, .015)
    b += lit(F, [(3.45, .75, 9.35, 9.9, 1), (5.4, .8, 9.2, 9.7, 1), (2.93, .55, 6.3, 7.75, 1), (2.95, .55, 3.55, 5.0, 1), (6.35, 1.4, 6.1, 7.25, 2), (6.0, 2.2, 3.5, 4.85, 2), (1.2, .7, .6, 1.4, 1)], brown) + leaf(F, .95, .95, 2.75, 4.85, brown) + lit(L, [(10.4 - 1.9, .9, 6.4, 7.5, 1), (10.4 - 5.1, .75, 5.4, 6.05, 1), (10.4 - 3.05, .8, 3.9, 4.5, 1), (10.4 - .95, .7, 3.95, 4.5, 1)], brown)
    b += [slab(.2, 1.9, -1.2, 0, 2.55, 2.73, "#8d8a82"), slab(4.7, 9.3, -1.3, 0, 2.6, 2.78, "#8d8a82")] + grid(((4.7, -1.25), (9.3, -1.25)), 0, 4.6, 2.78, .95, "boards", brown) + grid(((9.25, -1.25), (9.25, 0)), 0, 1.25, 2.78, .95, "boards", brown) + [slab(1.9 + .32 * k, 2.25 + .32 * k, -1.2, -.1, 0, 2.55 - .28 * k, "#8d8a82") for k in range(9)] + [face(((1.9, -1.22), (4.9, -1.22)), [(0, 3.35), (0, 3.55), (2.9, .95), (2.9, .75)], brown, out=.03), face(((1.9, -1.22), (4.9, -1.22)), [(0, 2.95), (0, 3.1), (2.9, .5), (2.9, .35)], brown, out=.03)]
    b += stack(4.0, 3.4, 11.0, 12.6, "#8f8c84", .8, .6) + stack(2.6, 6.4, 9.8, 11.8, "#8f8c84", .7, .6) + lit(B, [(2.4, 1.4, 6.1, 7.4, 2), (6.4, 1.4, 6.1, 7.4, 2), (2.4, 1.4, 3.4, 4.8, 2), (6.4, 1.4, 3.4, 4.8, 2)], brown) + lit(R, [(3.0, 1.2, 6.1, 7.4, 2), (7.4, 1.2, 3.4, 4.8, 2)], brown)
    b += clump(6.4, -2.6, 2.4, 2.4, "#6d9a48", "#82ac5a") + clump(-1.4, .6, 2.6, 2.2, "#5d8038", "#6d9044") + lane((-2.0, -8.0), (7.0, -8.0), "iron", "#8a3f38", "#d5d2c8", ("#a89a8c", .25), 1.25, 3.4, wide=.45)
    put("440237476", "Szary dom z gazobetonu, ul. Waryńskiego", "a very tall house left in bare grey blocks between concrete bands, its gable to the street under a dark felt roof: small slit windows for the stairs, a brown door high in the wall on an outside flight of steps, a balcony of brown boards on the right. Seen in May 2013; whether it has been rendered since is not known. The right wall and the back are guessed.",
        [23.0037435, 53.8365892], 8.9, 10.4, colors(block, felt, brown, "#9a9a94", chimney="#8f8c84"), b, cap=[1.5, 7.5, 2, 9], seen="the front and the left side")

    put = writer(street, "ulica Ludwika Waryńskiego", "2024-09")
    chalk, zinc, seam, wood = "#eeebe3", "#6a7478", "#5a6468", "#7a4a34"
    F, L, R, B = wall(11.3), left(7.9), side(11.3, 7.9), back(11.3, 7.9)
    b = along(0, 11.3, 0, 7.9, 3.7, 8.2, 3.7, 3.95, chalk, zinc, seam, l=.3, r=.3, o=.5, step=.6, thick=.08)
    for s0, s1 in ((3.6, 8.0), (8.6, 11.4)):                                     # two long dormers whose sheet lifts out of the slope
        b += [slab(s0 + .5, min(s1 - .4, 11.0), .15, 3.0, 3.5, 5.6, chalk)] + slope(s0, min(s1, 11.6), -.35, 3.8, 5.55, 8.05, zinc, seam, over=(0, 0), step=.6, thick=.08)
    b += lit(wall(11.3, .15), [(5.75, 1.35, 4.0, 5.3, 1), (9.9, 1.0, 4.0, 5.3, 1)], wood, sill=wood) + lit(F, [(2.0, 1.4, 1.2, 2.6, 2), (5.6, 1.6, 1.2, 2.6, 2), (9.4, 1.6, 1.2, 2.6, 2)], wood) + lit(R, [(4.0, 1.1, 4.6, 5.9, 2), (2.2, 1.3, 1.2, 2.6, 2), (5.8, 1.3, 1.2, 2.6, 2)], wood) + lit(L, [(4.0, 1.1, 4.6, 5.9, 2), (3.0, 1.3, 1.2, 2.6, 2)], wood) + lit(B, [(2.2, 1.4, 1.2, 2.6, 2), (8.8, 1.4, 1.2, 2.6, 2)], wood) + leaf(B, 5.6, 1.0, .1, 2.3, wood)
    b += stack(7.4, 3.4, 7.2, 9.5, "#c98a5a", .9, .6, pattern="brick") + thujas((1.0, -1.8), (9.6, -1.8), 10, 1.15, 4.1, ("#6d8a3c", "#8a9a44", "#5d7a38"))
    put("1085184753", "Biały dom pod cynkową blachą, ul. Waryńskiego", "a white house set back between two others, almost all roof: grey standing-seam sheet falls steeply to the ground floor and lifts out over two long dormers with brown windows; a stout chimney of honey-coloured brick, a dense row of thujas that hides the ground floor. That floor, the ends and the back are guessed.",
        [22.9965889, 53.8419563], 11.3, 7.9, colors(chalk, zinc, wood, "#cfcac0", chimney="#c98a5a"), b, cap=[1.5, 10, 1.5, 6.5], seen="the roof and the dormers")


def chreptowicza(street):
    """Chreptowicza: numbers 4 and 6 and the two double houses with shops, 17, 17a, 19a and 19B."""
    put = writer(street, "ulica Joachima Chreptowicza", "2025-08")
    grey, sheet_, seam, white, oxide, dark = "#77716d", "#7d7a76", "#66635f", "#d9d6d0", "#8a3a3a", "#4a4543"
    G, F, R, L, B = wall(5.4, 0, 2.5), wall(8.0, 1.8), ((8.0, 1.8), (8.0, 10.4)), ((0, 13.4), (0, 1.8)), back(8.0, 10.4, 2.7)
    b = [across(0, 8.0, [(1.8, LOW), (10.4, LOW), (10.4, 2.9), (6.0, 7.65), (1.8, 3.6)], grey), slab(2.5, 5.4, 0, 1.85, LOW, 2.75, grey), slab(2.3, 5.6, -.2, 1.9, 2.75, 2.95, "#8d8883"), across(0, 2.7, [(10.3, LOW), (13.4, LOW), (13.4, 3.4), (10.3, 5.4)], grey)]
    b += slope(-.3, 8.3, 1.3, 6.0, 3.15, 7.75, sheet_, seam, over=(0, 0), step=.6, thick=.1) + slope(-.3, 8.3, 6.0, 10.8, 7.75, 2.5, sheet_, seam, over=(0, 0), step=.6, thick=.1) + slope(-.2, 2.9, 9.0, 13.7, 5.7, 3.25, sheet_, seam, over=(0, 0), step=.6, thick=.1)
    b += [slab(2.35, 5.75, 1.75, 5.2, 3.2, 5.6, grey), slab(2.3, 2.42, 1.7, 1.78, 3.0, 5.7, white), slab(5.68, 5.8, 1.7, 1.78, 3.0, 5.7, white)] + slope(2.1, 6.0, 1.45, 5.7, 5.55, 7.35, sheet_, seam, over=(0, 0), step=.6, thick=.1) + [face(((5.75, 1.8), (5.75, 5.8)), [(0, 3.4), (.2, 5.55), (3.9, 7.1)], dark, out=.05)]
    b += lit(wall(5.75, 1.75, 2.35), [(1.65, 2.15, 3.9, 5.45, 3)], white, case=white, wide=.12) + grid(((2.3, -.15), (5.6, -.15)), 0, 3.3, 2.95, .95, "iron", "#5a5552") + grid(((2.35, 1.8), (2.35, -.15)), 0, 1.95, 2.95, .95, "iron", "#5a5552") + grid(((5.55, -.15), (5.55, 1.8)), 0, 1.95, 2.95, .95, "iron", "#5a5552")
    b += lit(G, [(1.45, 2.6, 1.0, 2.55, 4)], white, case=white, wide=.1) + leaf(G, 1.45, 1.2, .35, 2.5, white, None, ((.08, .46, .35, .95), (.54, .92, .35, .95))) + lit(F, [(6.35, 1.5, .95, 2.6, 3), (1.3, 1.4, .95, 2.6, 3)], white, case=white, wide=.12) + lit(((5.4, 0), (5.4, 1.8)), [(.9, 1.2, .95, 2.6, 2)], white, case=white, wide=.1) + [slab(7.85, 8.12, 1.7, 1.95, 0, 3.4, white)]
    b += lit(R, [(2.55, .6, 4.2, 4.85, 1), (4.85, .55, 6.2, 6.8, 1), (6.4, 1.2, 1.2, 2.5, 2)], white) + leaf(R, 4.0, .95, .15, 2.2, dark) + lit(B, [(2.6, 1.3, 1.1, 2.4, 2)], white) + lit(back(2.7, 13.4), [(1.3, 1.2, 1.1, 2.4, 2)], white) + lit(L, [(3.0, 1.2, 1.1, 2.4, 2), (7.6, 1.2, 1.1, 2.4, 2), (7.4, 1.0, 4.4, 5.6, 2)], white) + stack(3.2, 5.6, 7.0, 8.5, "#6a4a44", 1.1, .6)
    b += steps(3.0, 4.9, -1.4, -.1, .35, 2, "#8f8a84") + cypress(9.6, 1.6, 1.8, 5.6) + lane((2.4, -4.4), (9.2, -4.4), "lattice", oxide, None, ("#7d6a64", .2), 1.3, 2.6)
    put("439564675", "Szary dom z lukarną nad gankiem, ul. Chreptowicza 6", "a dark grey house with pale painted corners and window frames: a glazed bay with a door of many panes, a balcony of thin iron on top of it and, set back above, a wide dormer whose roof climbs almost to the ridge; a steep roof of old grey sheet, a wire-mesh fence painted oxide red. The left end and the back are guessed.",
        [22.9736804, 53.8366737], 8.0, 13.4, colors(grey, sheet_, white, "#6a6460", chimney="#6a4a44"), b, cap=[1, 7, 3, 9], seen="the front and the right gable")

    put = writer(street, "ulica Joachima Chreptowicza and ulica Storczykowa", "2024-09")
    ochre, plum, tile, rib, beam = "#d0a559", "#5f3a3c", "#8a7f78", "#766c66", "#4a322c"
    F, G, R, L, B = wall(9.4, 1.8), wall(5.1, 0, 1.8), ((9.4, 1.8), (9.4, 13.1)), ((0, 13.1), (0, 1.8)), back(8.7, 13.1)
    b = [across(0, 9.4, [(1.8, LOW), (13.1, LOW), (13.1, 7.3), (6.1, 11.1), (1.8, 8.75)], ochre), slab(1.8, 5.1, 0, 1.85, LOW, 3.95, ochre)] + slope(-.5, 9.9, -.55, 6.1, 7.55, 11.25, tile, rib, over=(0, 0), step=.32, thick=.14) + slope(-.5, 9.9, 6.1, 13.9, 11.25, 7.0, tile, rib, over=(0, 0), step=.32, thick=.14) + slope(-.5, 9.9, -.55, 6.1, 7.42, 11.1, beam, over=(0, 0), thick=.1)
    b += [on(F, 0, 9.4, 0, 1.2, plum, out=.03), on(R, 0, 11.3, 0, 1.2, plum, out=.03), on(L, 0, 11.3, 0, 1.2, plum, out=.03), on(G, 0, 3.3, 0, 1.35, plum, out=.03), face(F, [(5.1, 1.2), (9.4, 1.2), (5.1, 3.55)], plum, out=.02)]
    b += [slab(1.6, 7.3, -.1, 1.8, 3.95, 4.15, beam)] + grid(((1.6, -.05), (7.3, -.05)), 0, 5.7, 4.15, .95, "pales", beam) + grid(((1.65, 1.8), (1.65, -.05)), 0, 1.85, 4.15, .95, "pales", beam) + grid(((7.25, -.05), (7.25, 1.8)), 0, 1.85, 4.15, .95, "pales", beam) + [slab(t, t + .2, -.1, .1, 4.15, 7.65, beam) for t in (1.7, 5.0)] + [face(((0, .0), (9.4, .0)), [(s, 6.6), (s + q * .75, 7.45), (s + q * .75, 7.6), (s, 6.8)] if q > 0 else [(s, 6.6), (s, 6.8), (s - .75, 7.6), (s - .75, 7.45)], beam, out=.05) for s, q in ((1.9, 1), (5.0, -1), (5.2, 1))]
    b += lit(G, [(1.4, 2.4, 2.25, 3.6, 3)], beam) + lit(G, [(1.0, .8, .45, 1.0, 1)], beam) + lit(F, [(7.6, 1.7, 2.3, 3.6, 3), (3.1, 2.4, 4.25, 6.3, 4)], beam) + leaf(F, 5.65, .95, 1.3, 3.55, beam, None, ((.2, .8, .2, .9),)) + steps(5.3, 6.6, -1.2, 1.6, 1.3, 7, plum, beam)
    b += lit(R, [(3.4, 1.0, 8.05, 9.35, 1), (6.4, .7, 8.05, 9.3, 1), (3.3, 1.0, 5.1, 6.6, 1), (6.5, 1.0, 5.5, 6.5, 1), (3.3, .95, 2.25, 3.7, 1), (6.3, .4, 2.3, 3.7, 1), (7.0, .4, 2.3, 3.7, 1)], beam, sill="#d9d2c0") + leaf(R, 9.6, 1.1, 1.2, 3.6, beam) + lit(L, [(5.2, 1.3, 8.1, 9.4, 2), (3.4, 1.2, 5.2, 6.5, 2), (7.6, 1.2, 5.2, 6.5, 2), (3.4, 1.2, 2.3, 3.6, 2)], beam) + lit(B, [(2.0, 1.4, 5.0, 6.4, 2), (6.4, 1.4, 5.0, 6.4, 2), (2.0, 1.4, 2.1, 3.5, 2), (6.4, 1.4, 2.1, 3.5, 2)], beam)
    k = (11.25 - 7.0) / 7.8
    b += [q for t in (.2, 1.4, 6.0, 7.2, 8.4) for d in (7.4, 9.4, 11.4) for q in slope(t, t + 1.1, d, d + 1.85, 11.4 - k * (d - 6.1), 11.4 - k * (d + 1.85 - 6.1), "#33405a", over=(0, 0), thick=.06)] + gable_back(3.0, 5.8, 8.2, 11.6, 9.0, 10.3, tile, ochre) + lit(back(5.4, 11.3, 3.4), [(.6, .7, 9.05, 9.6, 1), (1.4, .7, 9.05, 9.6, 1)], beam)
    b += stack(5.0, 5.2, 10.6, 12.0, "#7a4a44", .7, .6) + stack(6.8, 6.8, 10.6, 12.0, "#7a4a44", .7, .6) + [slope(5.4, 6.3, 2.6, 3.5, 9.45, 9.95, "#c9d2d6", over=(0, 0), thick=.06)[0], slope(7.4, 8.3, 4.2, 5.1, 10.35, 10.85, "#c9d2d6", over=(0, 0), thick=.06)[0]] + lane((9.7, .9), (13.6, 2.6), "pales", beam, None, None, 1.3, 2.4)
    put("439564682", "Ochrowy dom z drewnianym balkonem, ul. Chreptowicza 4", "a tall ochre house on a plum-coloured foot, its roof of grey-brown tiles carried far forward on two braced timber posts over a balcony with dark pales; brown windows, steps with a rail up to a brown door. The painted panel with an advertisement is left out. To Storczykowa the slope is covered with solar panels round a small dormer (August 2024); the lower floors there are guessed.",
        [22.9733267, 53.8366788], 9.4, 13.1, colors(ochre, tile, beam, plum, chimney="#7a4a44"), b, cap=[1.5, 8, 3, 12], seen="the front, the right side and the roof from behind")

    # number 19a and 19B: two gables with a loggia between them
    put = writer(street, "ulica Joachima Chreptowicza", "2026-05")
    pale, slate, blue, rib, dark, concrete = "#e2e1dd", "#8d8c8f", "#5d6c84", "#4f5c72", "#3a3c40", "#a5a49f"
    F, G, L = wall(9.9), wall(14.2, 1.9, 9.9), left(10.1)
    b = [body([(0, LOW), (9.9, LOW), (9.9, 7.9), (5.7, 11.75), (0, 5.6)], 0, 10.1, pale), across(9.9, 14.2, [(1.9, LOW), (13.8, LOW), (13.8, 7.5), (5.6, 10.3), (1.9, 8.2)], pale), body([(4.1, LOW), (9.9, LOW), (9.9, 7.6), (6.0, 10.4), (4.1, 7.2)], 10.1, 13.8, pale)]
    b += slope(-.35, 5.7, -.35, 10.4, 5.3, 11.85, blue, rib, axis="t", over=(0, 0), step=.55, thick=.12) + slope(5.7, 10.1, -.35, 10.4, 11.85, 7.75, blue, rib, axis="t", over=(0, 0), step=.55, thick=.12) + slope(3.8, 6.0, 10.4, 14.1, 6.95, 10.5, blue, axis="t", over=(0, 0), thick=.12) + slope(6.0, 10.1, 10.4, 14.1, 10.5, 7.6, blue, axis="t", over=(0, 0), thick=.12) + slope(9.7, 14.2, -.1, 5.6, 7.85, 10.4, blue, rib, over=(0, 0), step=.55, thick=.12) + slope(7.3, 14.2, 5.6, 14.1, 10.4, 7.4, blue, rib, over=(0, 0), step=.55, thick=.12) + slope(7.3, 9.75, .15, 5.6, 7.96, 10.4, blue, over=(0, 0), thick=.12)
    b += [on(F, 0, 9.9, 0, 1.9, slate, out=.03), on(L, 0, 10.1, 0, 1.9, slate, out=.03), on(F, 1.4, 2.35, 5.6, 7.1, slate, out=.02), on(F, 4.26, 5.85, 5.6, 7.1, slate, out=.02), on(F, 8.55, 9.9, 5.6, 7.1, slate, out=.02)] + lit(F, [(3.3, 1.9, 5.7, 7.0, 2), (7.2, 2.7, 5.7, 7.0, 3), (2.85, 2.7, 2.4, 4.1, 3), (7.2, 2.7, 2.4, 4.1, 3), (4.6, .8, 8.85, 9.7, 1), (5.7, .8, 8.85, 9.7, 1), (6.8, .8, 8.85, 9.7, 1), (7.25, 2.1, .7, 1.25, 1)], dark)
    ring = [(5.7 + .27 * x, 10.4 + .27 * y) for x, y in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))]
    b += [face(F, [(round(x, 3), round(y, 3)) for x, y in ring], dark, out=.05)]
    b += [slab(9.9, 14.2, 0, 1.9, 4.7, 4.9, concrete), slab(9.9, 14.2, -.6, 1.9, 1.7, 1.9, concrete), slab(14.05, 14.2, 0, .15, 0, 7.9, dark)] + grid(((9.9, .05), (14.1, .05)), 0, 4.2, 4.9, .95, "panel", "#d5dcdb") + grid(((9.9, -.55), (14.1, -.55)), 0, 4.2, 1.9, .95, "boards", dark) + lit(G, [(2.1, 2.7, 5.2, 7.0, 3)], dark) + leaf(G, 2.4, 1.4, 1.95, 4.4, dark, None, ((.08, .46, .1, .95), (.54, .92, .1, .95))) + [slab(9.5 - .33 * k, 9.9 - .33 * k, -1.7, -.6, 0, 1.75 - .25 * k, concrete) for k in range(7)] + grid(((7.4, -1.72), (9.9, -1.72)), 0, 2.5, 1.2, .8, "boards", dark)
    b += [face(wall(14.2, .9, 9.9), [(1.4, 8.2), (3.2, 8.2), (2.3, 9.7)], dark, out=.0, near=-1.8), face(wall(14.2, .9, 9.9), [(1.65, 8.35), (2.95, 8.35), (2.3, 9.4)], "#a9bac4", out=.02)] + slope(10.95, 12.2, .6, 4.2, 7.9, 10.0, blue, axis="t", over=(0, 0), thick=.1) + slope(12.2, 13.45, .6, 4.2, 10.0, 7.9, blue, axis="t", over=(0, 0), thick=.1)
    b += stack(3.4, 5.2, 9.0, 11.6, "#a59f94", .8, .6) + stack(12.4, 5.2, 9.8, 11.5, "#a59f94", .8, .6) + pipes([(-.06, -.06)], 5.4, dark) + lit(L, [(3.0, 1.2, 2.4, 3.8, 2), (6.8, 1.2, 2.4, 3.8, 2)], dark) + lit(back(14.2, 13.8, 4.1), [(2.0, 1.6, 5.6, 7.0, 2), (5.6, 1.6, 5.6, 7.0, 2), (2.0, 1.6, 2.4, 3.9, 2), (5.6, 1.6, 2.4, 3.9, 2), (8.4, 1.6, 2.4, 3.9, 2)], dark) + lit(back(4.0, 10.1), [(2.0, 1.4, 2.4, 3.8, 2)], dark)
    put("245272764", "Jasny dom ze szczytem i loggią, ul. Chreptowicza 19a", "the left half of a pair of big gabled houses with offices: a pale lopsided gable with a round window over three square ones, dark frames, a foot and window bands in slate grey, a blue roof of standing-seam sheet, and between the two houses a loggia on two floors with a triangular dormer above. Names and banners are left out. The back and the left side are guessed.",
        [22.9799322, 53.8366788], 14.2, 13.8, colors(pale, blue, dark, slate, chimney="#a59f94"), b, cap=[2, 13, 2, 9.5], seen="the front")
    cream, plumb, zinc, seam, wood = "#d9d3c3", "#6a4a40", "#8d9294", "#7d8284", "#5a4038"
    F, G, R = wall(13.9, 0, 3.8), wall(3.8, 1.9), side(13.9, 10.0)
    b = [across(3.8, 13.9, [(0, LOW), (10.0, LOW), (10.0, 7.7), (5.0, 9.9), (0, 7.5)], cream), body([(7.2, 7.3), (13.9, 7.3), (10.6, 11.1)], 0, 10.0, cream), across(0, 3.8, [(1.9, LOW), (13.6, LOW), (13.6, 7.5), (5.6, 10.3), (1.9, 8.2)], cream), slab(3.7, 9.7, 9.9, 13.6, LOW, 7.4, cream)]
    b += slope(0, 7.3, -.1, 5.4, 7.75, 10.3, zinc, seam, over=(0, 0), step=.55, thick=.12) + slope(7.25, 9.7, .15, 5.4, 7.87, 10.3, zinc, over=(0, 0), thick=.12) + slope(0, 9.9, 5.4, 13.9, 10.3, 7.4, zinc, seam, over=(0, 0), step=.55, thick=.12) + slope(6.9, 10.6, -.3, 10.3, 7.5, 11.2, zinc, seam, axis="t", over=(0, 0), step=.55, thick=.12) + slope(10.6, 14.3, -.3, 10.3, 11.2, 7.0, zinc, seam, axis="t", over=(0, 0), step=.55, thick=.12)
    b += slope(6.9, 10.6, -.36, -.3, 7.25, 10.95, plumb, axis="t", over=(0, 0), thick=.35) + slope(10.6, 14.3, -.36, -.3, 10.95, 6.75, plumb, axis="t", over=(0, 0), thick=.35) + lit(F, [(s - 3.8, .8, 5.1, 7.0, 1) for s in (5.5, 7.7, 9.9, 12.1)], wood, case="#efeade", wide=.06) + [on(F, 1.4, 9.4, 1.35, 3.0, "#8f8a82", out=.05)] + lit(F, [(2.4, 1.9, 1.45, 2.9, 1), (4.4, 1.9, 1.45, 2.9, 1), (6.4, 1.9, 1.45, 2.9, 1), (8.4, 1.9, 1.45, 2.9, 1)], "#d9d3c3", out=.06, glass="#7d8a90")
    b += [face(F, [(6.8, 8.25), (7.5, 8.95), (6.8, 9.65), (6.1, 8.95)], wood, out=.04), face(F, [(6.8, 8.42), (7.33, 8.95), (6.8, 9.48), (6.27, 8.95)], "#9ab0bc", out=.055), slab(8.4, 12.4, -1.3, 0, .95, 1.05, "#8a4a40")] + slope(8.2, 12.6, -1.4, 0, 1.0, 1.5, "#8a4a40", over=(0, 0), thick=.08)
    b += [slab(0, 3.8, 0, 1.9, 4.75, 4.95, concrete), slab(0, 3.8, -.6, 1.9, 1.7, 1.9, concrete)] + slope(0, 3.8, -.9, .1, 4.1, 4.75, plumb, over=(0, 0), thick=.1) + grid(((0, .05), (3.8, .05)), 0, 3.8, 4.95, .95, "boards", wood) + [q for t in (.6, 1.5, 2.4, 3.2) for q in clump(t, -.05, .7, .4, "#e8e2d8", "#5d8a40", 5.85)] + lit(G, [(2.0, 2.0, 5.3, 6.9, 3)], wood) + leaf(G, 1.7, 1.6, 1.95, 4.3, wood, None, ((.08, .46, .1, .95), (.54, .92, .1, .95))) + [slab(3.8 + .33 * k, 4.2 + .33 * k, -1.7, -.6, 0, 1.75 - .25 * k, concrete) for k in range(7)] + grid(((3.8, -1.72), (6.3, -1.72)), 0, 2.5, 1.1, .8, "boards", wood) + [slab(0, 3.8, -.62, -.55, 1.9, 2.8, "#5a4038")]
    b += [face(wall(3.8, .9), [(.9, 8.2), (2.9, 8.2), (1.9, 9.8)], wood, out=.0, near=-1.8), face(wall(3.8, .9), [(1.2, 8.35), (2.6, 8.35), (1.9, 9.5)], "#a9bac4", out=.02)] + slope(.7, 1.9, .6, 4.2, 7.9, 10.05, zinc, axis="t", over=(0, 0), thick=.1) + slope(1.9, 3.1, .6, 4.2, 10.05, 7.9, zinc, axis="t", over=(0, 0), thick=.1) + stack(7.8, 5.2, 9.8, 11.7, "#7a5a4e", .8, .6) + dish(7.3, 4.6, 11.4, .5, line=((0, 4.6), (13.9, 4.6)))
    b += pipes([(3.9, -.08), (13.8, -.08)], 7.0, plumb) + lit(R, [(3.0, 1.2, 5.2, 6.6, 2), (7.0, 1.2, 5.2, 6.6, 2), (7.0, 1.2, 1.6, 3.0, 2)], wood) + lit(back(9.7, 13.6), [(2.0, 1.6, 5.4, 6.8, 2), (5.4, 1.6, 5.4, 6.8, 2), (8.2, 1.6, 5.4, 6.8, 2), (2.0, 1.6, 2.0, 3.5, 2), (5.4, 1.6, 2.0, 3.5, 2), (8.2, 1.6, 2.0, 3.5, 2)], wood) + lit(back(13.9, 10.0, 9.7), [(2.0, 1.5, 5.4, 6.8, 2), (2.0, 1.5, 2.0, 3.5, 2)], wood)
    put("440237290", "Kremowy dom z oknem w romb, ul. Chreptowicza 19B", "the right half of the pair, older in dress: cream render, a zinc-grey roof edged in brown, four tall narrow windows in a row under a diamond-shaped one, shop windows below, geraniums on the boarded balcony of its loggia. Banners, ladders and goods in front are left out. The right side and the back are guessed.",
        [22.9801430, 53.8366639], 13.9, 13.6, colors(cream, zinc, wood, "#b5ada0", chimney="#7a5a4e"), b, cap=[1, 13, 2, 9.5], seen="the front")

    # number 17 and 17a, the same pair before any renovation
    chalk, slate, seam, tan, wood, brick = "#dcdad3", "#7a7878", "#6a6868", "#e3c79f", "#6a4a3c", "#a5603f"
    F, G = wall(8.6, 2.8, 0), wall(14.2, 3.8, 8.6)
    b = [body([(.3, LOW), (8.6, LOW), (8.6, 7.3), (5.2, 9.75), (.3, 4.7)], 2.8, 16.8, chalk), across(8.6, 14.2, [(3.8, LOW), (16.8, LOW), (16.8, 7.1), (6.0, 9.1), (3.8, 7.9)], chalk), slab(0, 14.2, -.4, 2.85, LOW, .3, "#a59f94")]
    b += slope(-.2, 5.2, 2.4, 17.1, 4.3, 9.85, slate, seam, axis="t", over=(0, 0), step=.55, thick=.12) + slope(5.2, 8.8, 2.4, 17.1, 9.85, 7.2, slate, seam, axis="t", over=(0, 0), step=.55, thick=.12) + slope(8.5, 14.2, 2.2, 6.0, 7.2, 9.2, slate, seam, over=(0, 0), step=.55, thick=.12) + slope(6.1, 14.2, 6.0, 17.1, 9.2, 7.0, slate, seam, over=(0, 0), step=.55, thick=.12) + slope(6.1, 8.55, 2.95, 6.0, 7.6, 9.2, slate, over=(0, 0), thick=.12)
    b += lit(F, [(4.45, .75, 8.0, 8.75, 1), (5.65, .7, 8.0, 8.75, 1), (6.85, .75, 8.0, 8.75, 1), (3.7, 2.7, 5.5, 6.55, 4), (7.7, 1.5, 5.5, 6.5, 2)], WHITE) + lit(G, [(2.0, 1.9, 6.2, 8.0 - .4, 2)], wood) + [slab(8.6, 14.2, 2.6, 3.8, 4.75, 4.95, "#a5a49f")] + grid(((8.6, 2.65), (14.2, 2.65)), 0, 5.6, 4.95, .95, "iron", wood) + dish(1.3, 2.6, 5.5, .5, line=((0, 0), (14.2, 0)))
    b += slope(-.5, 14.4, -.6, 2.9, 3.2, 4.05, "#6d6260", "#5d5452", over=(0, 0), step=.4, thick=.12) + [slab(t - .22, t + .22, -.45, 0, .2, 3.2, brick, pattern="brick") for t in (0, 3.4, 7.0, 10.6, 13.9)] + [slab(0, 14.0, -.3, -.2, .3, 1.15, "#7a4a38"), slab(0, 14.2, 2.72, 2.8, .3, 3.3, "#c9a45a")] + lit(wall(14.2, 2.72), [(1.7, 1.8, 1.0, 2.7, 2), (5.2, 1.8, 1.0, 2.7, 2), (12.2, 1.8, 1.0, 2.7, 2)], wood) + leaf(wall(14.2, 2.72), 8.7, 1.8, .3, 2.6, wood, None, ((.06, .46, .3, .95), (.54, .94, .3, .95)))
    b += [tent([(t - 1.7, -4.3), (t + 1.7, -4.3), (t + 1.7, -1.3), (t - 1.7, -1.3)], [(t - .02, -2.8), (t + .02, -2.8)], 2.2, 2.95, "#e6e3da") for t in (4.0, 8.0)] + [slab(t - .04, t + .04, -2.84, -2.76, 0, 2.9, "#8a8378") for t in (4.0, 8.0)] + lit(((.3, 16.8), (.3, 2.8)), [(4.0, 1.2, 1.4, 2.8, 2), (9.0, 1.2, 1.4, 2.8, 2)], WHITE) + lit(back(14.2, 16.8, .3), [(2.4, 1.5, 5.0, 6.4, 2), (6.6, 1.5, 5.0, 6.4, 2), (10.6, 1.5, 5.0, 6.4, 2), (2.4, 1.5, 1.8, 3.2, 2), (6.6, 1.5, 1.8, 3.2, 2), (10.6, 1.5, 1.8, 3.2, 2)], WHITE) + stack(10.4, 6.0, 8.8, 10.2, "#a59f94", .8, .6)
    b += spruce(-2.6, .6, 3.4, 8.6, "#4a6a48") + spruce(12.4, -4.6, 4.2, 10.5, "#4f6d44") + spruce(16.0, -4.0, 3.6, 9.4, "#46643e")
    put("245782552", "Lokal pod szarym szczytem, ul. Chreptowicza 17", "the left half of the older pair: a pale gable with three small windows in the peak and a wide band of white ones below, a restaurant in a low front part under a brown sheet slope on brick piers, two cream parasols before it, a balcony on the right behind spruces. Names are left out. The ground floor in the shade, the sides and the back are guessed.",
        [22.9791832, 53.8367352], 14.2, 16.8, colors(chalk, slate, WHITE, "#a59f94"), b, cap=[2, 13, 4, 15.5], seen="the front between the trees")
    F, G, R = wall(14.1, 0, 4.6), wall(4.6, .9), side(14.1, 10.3)
    b = [body([(4.6, LOW), (14.1, LOW), (14.1, 5.0), (11.75, 7.35), (4.6, 7.35)], 0, 10.2, tan), body([(7.0, 7.3), (11.8, 7.3), (9.4, 9.7)], 0, 10.2, tan), across(0, 4.6, [(.9, LOW), (13.9, LOW), (13.9, 7.0), (3.0, 9.0), (.9, 7.9)], tan), slab(4.6, 10.0, 10.2, 13.9, LOW, 6.6, tan)]
    b += slope(6.6, 9.4, -.35, 10.4, 7.0, 9.8, slate, seam, axis="t", over=(0, 0), step=.55, thick=.12) + slope(9.4, 14.5, -.35, 10.4, 9.8, 4.6, slate, seam, axis="t", over=(0, 0), step=.55, thick=.12) + slope(0, 6.9, -.3, 3.0, 7.35, 9.1, slate, seam, over=(0, 0), step=.55, thick=.12) + slope(6.85, 8.75, .15, 3.0, 7.59, 9.1, slate, over=(0, 0), thick=.12) + slope(0, 9.3, 3.0, 14.2, 9.1, 6.6, slate, seam, over=(0, 0), step=.55, thick=.12)
    b += lit(F, [(s - 4.6, .75, 6.65, 7.5, 1) for s in (7.9, 9.0, 10.1)], WHITE, case="#c9a884", wide=.06) + lit(F, [(1.7, 2.7, 3.8, 5.2, 4), (6.25, 2.7, 3.8, 5.2, 4)], WHITE) + [on(F, 0, 9.5, .1, 2.35, "#ecdcae", out=.02)] + lit(F, [(s - 4.6, 1.3, .25, 2.15, 1) for s in (5.4, 7.25, 9.1, 10.9)], WHITE) + dish(13.0, -.6, 4.6, .55)
    b += [slab(0, 4.6, -.4, .9, 3.0, 3.2, "#8a7a6a")] + grid(((0, -.35), (4.6, -.35)), 0, 4.6, 3.2, .95, "pales", wood) + [slab(t, t + .14, -.38, -.24, 0, 7.4, wood) for t in (.1, 4.4)] + lit(G, [(2.1, 2.4, 3.9, 5.6, 3)], wood) + leaf(G, 2.2, 2.0, .15, 2.4, wood, None, ((.06, .46, .1, .95), (.54, .94, .1, .95))) + [face(wall(4.6, .3), [(1.2, 7.8), (3.0, 7.8), (2.1, 8.9)], wood, out=.0, near=-1.6), face(wall(4.6, .3), [(1.5, 7.9), (2.7, 7.9), (2.1, 8.65)], "#a9bac4", out=.02)]
    b += lit(R, [(2.2, 1.0, 1.4, 2.4, 1), (4.0, 1.0, 1.4, 2.4, 1), (7.6, 1.2, 1.4, 2.6, 2)], WHITE) + stack(9.4, 1.2, 9.3, 10.1, "#8a5a48", .5, .5) + lit(back(10.0, 13.9), [(2.2, 1.5, 4.4, 5.8, 2), (6.4, 1.5, 4.4, 5.8, 2), (2.2, 1.5, 1.4, 2.8, 2), (6.4, 1.5, 1.4, 2.8, 2)], WHITE) + lit(back(14.1, 10.2, 10.0), [(2.0, 1.2, 1.4, 2.7, 2)], WHITE)
    b += lane((3.8, -4.4), (10.4, -4.4), "pales", "#4a3d36", None, None, 1.1, 2.6) + [slab(t - .22, t + .22, -4.6, -4.2, 0, 1.4, brick, pattern="brick") for t in (10.8, 14.6)] + gate((11.1, -4.4), (14.3, -4.4), 1.2, "#5a463c", fill="slats") + tree(12.0, -2.6, 2.6, 1.6, 4.4)
    put("245782551", "Brzoskwiniowy dom ze szczytem, ul. Chreptowicza 17a", "the right half: a peach gable that runs down low on the right, three small windows under the peak, two broad white ones, four shop windows in a yellow field, a brown balcony on posts at the left. The banner is left out. The back and part of the right side are guessed.",
        [22.9794024, 53.8367453], 14.1, 13.9, colors(tan, slate, WHITE, "#c9b088"), b, cap=[1, 13, 2, 9.5], seen="the front and the right side")


def gable_back(t0, t1, d0, d1, eave, ridge, roof, skin):
    """A small gabled dormer on the slope away from the street."""
    m = (t0 + t1) / 2
    return [body([(t0 + .3, eave - 1.0), (t1 - .3, eave - 1.0), (t1 - .3, eave), (m, ridge - .1), (t0 + .3, eave)], d0, d1 - .3, skin)] + slope(t0, m, d0 - 1.6, d1, eave - .1, ridge, roof, axis="t", over=(0, 0), thick=.1) + slope(m, t1, d0 - 1.6, d1, ridge, eave - .1, roof, axis="t", over=(0, 0), thick=.1)


def yards(street):
    """Bystra, Tartaczna, the walls behind Kościuszki, a low block on Młyńska and the canopy on Nadrzeczna."""
    put = writer(street, "ulica Bystra", "2012-07")
    block, joint, tin, rust = "#b5ada1", "#9a9287", "#a5504c", "#8a5240"
    F, L, R, B = wall(12.2), left(5.9), side(12.2, 5.9), back(12.2, 5.9)
    b = pent(0, 12.2, 0, 5.9, 3.3, 3.95, block, tin, "#92443f", over=(.35, .3), step=.6) + [q for line, n in ((F, 12.2), (L, 5.9), (R, 5.9), (B, 12.2)) for q in blockwork(line, 0, n, .1, 3.2, joint, .24, .5, .012)] + [on(F, .9 + 1.0 * k, 1.05 + 1.0 * k, 2.35, 2.5, "#5d574f", out=.02) for k in range(11)]
    b += plankdoor(F, 2.1, .95, .05, 2.05, (rust, "#7d4a3a")) + plankdoor(F, 5.7, 2.5, .05, 2.0, (rust, "#7d4a3a"), leaves=2) + plankdoor(F, 9.8, .95, .05, 1.95, (rust, "#7d4a3a")) + plankdoor(F, 5.7, .95, 2.15, 2.95, (rust, "#7d4a3a")) + plankdoor(L, 5.9 - 2.7, 1.0, 1.0, 2.0, (rust, "#7d4a3a")) + lit(B, [(3.4, .8, 1.8, 2.3, 1), (8.6, .8, 1.8, 2.3, 1)], DARK)
    b += [slab(1.0 + .1 * k, 5.6 + .1 * k, -5.2 + .22 * k, -5.0 + .22 * k, .02, .3 + .12 * (k % 3), ("#8a7a66", "#7a6b59")[k % 2]) for k in range(5)]
    put("1085184746", "Budynek gospodarczy z rdzawymi drzwiami, ul. Bystra", "a long store of bare grey blocks across a lawn, under one slope of red sheet: a pair of gates in the middle with a hatch above, a door on either side, all in rust-brown boards, a row of small vents, a hatch in the left end. The right end and the back are guessed.",
        [22.9998156, 53.8406378], 12.2, 5.9, colors(block, tin, rust, joint), b, seen="the front and the left end")
    red, board, tin, seam, white, brick = "#7d3a30", "#6b3129", "#8a4a42", "#7a3f38", "#eceae6", "#6a4038"
    F, V, L, R, B = wall(4.2, 2.5), wall(9.2, 0, 4.2), ((0, 7.6), (0, 2.5)), side(9.2, 7.6), back(9.2, 7.6)
    b = [across(0, 9.2, [(2.5, LOW), (7.6, LOW), (7.6, 3.2), (5.0, 5.7), (2.5, 3.3)], red), slab(4.2, 9.2, 0, 2.55, LOW, 2.45, red)] + slope(-.25, 9.45, 2.2, 5.0, 3.05, 5.8, tin, seam, over=(0, 0), step=.65, thick=.08) + slope(-.25, 9.45, 5.0, 8.0, 5.8, 2.9, tin, seam, over=(0, 0), step=.65, thick=.08) + slope(4.0, 9.45, -.3, 2.4, 2.45, 3.25, tin, seam, over=(0, 0), step=.65, thick=.08)
    b += [q for line, n in ((F, 4.2), (L, 5.1), (R, 7.6), (B, 9.2)) for q in joints(line, 0, n, [.75 + .17 * k for k in range(15 if line is not R else 9)], "#5d2a23", .012, .02)] + [on(V, .2 * k, .2 * k + .02, .1, 1.0, "#5d2a23", out=.03) for k in range(1, 25)] + [on(((4.2, 2.5), (4.2, 0)), .2 * k, .2 * k + .02, .1, 1.0, "#5d2a23", out=.03) for k in range(1, 12)]
    b += lit(F, [(1.65, 1.05, 1.15, 2.5, 2)], white, case=white, wide=.09) + lit(V, [(1.25, 2.45, 1.2, 2.35, 3), (4.35, 1.1, 1.2, 2.35, 2)], white, glass="#a89a78") + leaf(V, 3.1, 1.1, .15, 2.3, white, None, ((.12, .44, .5, .92), (.56, .88, .5, .92))) + lit(((4.2, 2.5), (4.2, 0)), [(1.3, 1.3, 1.2, 2.35, 2)], white, glass="#a89a78") + [slab(5.0, 6.9, -.75, -.3, .4, .48, "#9a5a40"), slab(5.0, 6.9, -.32, -.26, .55, .95, "#9a5a40"), slab(5.1, 5.18, -.7, -.35, 0, .4, "#7a4632"), slab(6.72, 6.8, -.7, -.35, 0, .4, "#7a4632")]
    b += lit(L, [(2.6, 1.0, 1.15, 2.5, 2), (2.6, .7, 3.6, 4.4, 2)], white, case=white, wide=.09) + lit(R, [(5.0, 1.0, 1.15, 2.5, 2), (5.0, .7, 3.6, 4.4, 2)], white, case=white, wide=.09) + lit(B, [(2.4, 1.0, 1.15, 2.5, 2), (6.4, 1.0, 1.15, 2.5, 2)], white, case=white, wide=.09) + stack(4.9, 5.0, 5.4, 6.5, brick, .7, .6, pattern="brick") + [q for k in range(6) for q in clump(.4 + .7 * k, 1.9, .8, .7, "#5d8a40", "#e4e2dc")] + net((9.9, -7.0), (9.9, 7.6), "#6a4a3c", high=1.3)
    put("440237195", "Czerwony drewniany domek z werandą, ul. Bystra 1", "a small timber house painted oxblood red, level boards above and upright ones on the skirting, white windows; the ribbed roof runs down over a glazed porch with a white double door and a wooden bench under its windows. The right gable and the back are guessed.",
        [22.9997457, 53.8404465], 9.2, 7.6, colors(red, tin, white, board, chimney=brick), b, cap=[1, 8, 3.5, 6.5], seen="the front and the left corner")
    white, joint, wood, umber = "#dedbd4", "#c2beb5", "#54302c", "#4a2c28"
    F, R, L, B = wall(4.7), side(4.7, 12.3), left(12.3), back(4.7, 12.3)
    b = [slab(0, 4.7, 0, 12.3, LOW, 2.75, white), slab(-.12, 5.0, -.15, 12.4, 2.75, 2.98, umber)] + [q for line, n in ((F, 4.7), (R, 12.3), (L, 12.3), (B, 4.7)) for q in blockwork(line, 0, n, .1, 2.7, joint, .28, .5, .015)] + plankdoor(F, 2.3, 2.9, .05, 2.5, (wood, "#472724"), leaves=2)
    b += [on(R, 5.0, 6.7, .05, 1.9, "#3d2522", out=.05), face(R, [(5.0, 1.9), (6.7, 1.9), (6.4, 2.35), (5.85, 2.5), (5.3, 2.35)], "#3d2522", out=.05)] + grid(((0, -.08), (4.9, -.08)), 0, 4.9, 2.98, .95, "boards", "#6d3a34") + grid(((4.95, -.1), (4.95, 12.3)), 0, 6.0, 2.98, .95, "boards", "#6d3a34") + pipes([(4.75, .1)], 2.7, umber) + lit(R, [(9.6, 1.2, 1.2, 2.2, 2)], WHITE) + lit(L, [(6.0, 1.0, 1.4, 2.2, 2)], WHITE) + cypress(3.4, -1.0, 1.2, 1.9, ("#b5ae3c", "#c4bc4a", "#9a9a38"))
    put("442855231", "Garaż z tarasem na dachu, ul. Bystra", "a long garage of white blocks built on to a big house, with a brown gate and an arched opening in the side; its flat roof serves as a terrace behind brown boards. The far end is guessed.",
        [23.0001327, 53.8400720], 4.7, 12.3, colors(white, umber, WHITE, joint), b, seen="the front and the right side")

    put = writer(street, "ulica Tartaczna and ulica Modrzewiowa", "2024-08")
    white, navy, rib, oak, dark, stone = "#efeeea", "#46505e", "#3a4350", "#b57a3c", "#3a3d42", "#8a857e"
    F, S, M, W, E, B = wall(7.7), ((7.7, 0), (7.7, 9.1)), wall(13.4, 9.1, 7.7), wall(5.2, 6.1, 13.4), ((18.6, 6.1), (18.6, 22.3)), back(7.7, 22.5)
    b = gable(0, 7.7, 0, 22.5, 4.35, 6.7, 4.35, 4.0, white, navy, rib, f=.9, k=.9, l=.8, r=.7, step=.33, trim=dark) + [across(7.6, 13.6, [(9.1, LOW), (16.1, LOW), (16.1, 3.2), (11.8, 5.4), (9.1, 3.9)], white)] + slope(5.4, 15.4, 8.2, 11.8, 3.35, 5.5, navy, rib, over=(0, 0), step=.33, thick=.12) + slope(5.4, 15.4, 11.8, 16.7, 5.5, 3.0, navy, rib, over=(0, 0), step=.33, thick=.12)
    b += [body([(13.4, LOW), (18.6, LOW), (18.6, 3.15), (15.8, 4.85), (13.4, 3.4)], 9.1, 17.2, white), slab(12.0, 13.45, 9.1, 17.2, LOW, 3.0, white), body([(13.4, LOW), (18.6, LOW), (18.6, 3.15), (15.8, 4.85), (13.4, 3.4)], 6.1, 9.2, white), body([(12.0, 2.9), (18.6, 2.9), (18.6, 3.15), (15.8, 4.85), (12.0, 2.95)], 17.1, 22.3, white)] + [slab(t, t + .4, 21.9, 22.3, 0, 2.95, white) for t in (12.0, 15.2, 18.2)] + [slab(12.0, 18.6, 17.0, 22.4, 0, .12, "#a5a19a")]
    b += slope(12.6, 15.8, 5.3, 23.1, 3.05, 4.95, navy, rib, axis="t", over=(0, 0), step=.33, thick=.12) + slope(15.8, 19.3, 5.3, 23.1, 4.95, 2.75, navy, rib, axis="t", over=(0, 0), step=.33, thick=.12) + slope(12.6, 15.8, 5.24, 5.3, 2.85, 4.75, dark, axis="t", over=(0, 0), thick=.3) + slope(15.8, 19.3, 5.24, 5.3, 4.75, 2.55, dark, axis="t", over=(0, 0), thick=.3)
    for line in (F, B):                                                          # the glazed peak of both gables, framed in light timber
        flip = (lambda pts: pts) if line is F else (lambda pts: [(7.7 - s, y) for s, y in reversed(pts)])
        b += [face(line, flip([(1.7, 3.55), (6.8, 3.55), (6.8, 4.05), (4.0, 5.95), (1.7, 4.45)]), oak, out=.04), face(line, flip([(1.85, 3.7), (6.65, 3.7), (6.65, 3.98), (4.0, 5.78), (1.85, 4.38)]), "#53616b", out=.055)] + [on(line, (s if line is F else 7.7 - s) - .05, (s if line is F else 7.7 - s) + .05, 3.6, y, oak, out=.07) for s, y in ((2.9, 5.0), (4.0, 5.75), (5.1, 4.95))]
    b += [on(F, 1.0, 6.9, .05, 2.45, "#54585c", out=.03)] + lit(S, [(2.0, 1.0, 1.35, 1.9, 1), (4.9, 1.0, 1.35, 1.9, 1)], oak, case=oak, wide=.04) + leaf(M, 2.6, 1.4, .2, 2.4, dark, "#5d6166") + joints(M, 1.95, 3.25, [.6, 1.0, 1.4, 1.8, 2.1], "#8a9096", .075, .04) + lit(M, [(4.4, .75, 1.95, 2.5, 1)], oak, case=oak, wide=.04) + lit(W, [(2.2, 1.75, 1.35, 2.4, 2)], oak, case=oak, wide=.05) + leaf(E, 7.5, 1.6, .1, 2.3, oak, None, ((.08, .46, .06, .95), (.54, .92, .06, .95)))
    b += lit(((18.6, 17.2), (12.0, 17.2)), [(3.2, 2.6, .15, 2.4, 3)], oak) + lit(((0, 22.5), (0, 0)), [(4.0, 1.4, 1.0, 2.4, 2), (9.0, 1.4, 1.0, 2.4, 2), (15.0, 1.0, 1.5, 2.4, 1)], oak) + lit(B, [(3.9, 3.0, .15, 2.4, 3)], oak) + lit(((13.4, 16.1), (7.7, 16.1)), [(2.8, 2.6, .15, 2.4, 3)], oak) + foot((F, S, W, E), .3, stone)
    b += stack(16.8, 16.4, 4.0, 5.7, "#4a525c", .8, .6) + pipes([(7.85, .1), (13.3, 6.0), (18.75, 6.2)], 3.9, dark) + spruce(26.0, 14.0, 3.6, 5.4, "#5d7a4a")
    put("1492635364", "Nowy dom z przeszklonymi szczytami, ul. Modrzewiowa 10", "a long new house between Tartaczna and Modrzewiowa, not quite finished in the picture: white walls and navy tiles, two gables glazed right up under the slope in frames of light timber, a cross wing with the door in the corner, a lower wing with a covered terrace at its end. Later aerial pictures show it lived in, with a pool; the garage opening, bare in 2024, is drawn closed in grey, and the north side is guessed.",
        [23.0357372, 53.8548737], 18.6, 22.5, colors(white, navy, oak, stone, chimney="#4a525c"), b, cap=[2, 6, 3, 20], seen="both gables towards the streets and the south side")

    put = writer(street, "ulica Tartaczna and ulica Jeziorna", "2024-08")
    shell, frame, tin, white, iron = "#cfcabd", "#8a5046", "#8f9596", "#d9d6cc", "#7a4a40"
    F, S, L, R, B = wall(6.8, 0, 2.7), wall(9.9, 2.9, 6.8), ((0, 7.9), (0, 2.9)), ((9.9, 2.9), (9.9, 7.9)), back(9.9, 7.9)
    b = [across(2.7, 6.8, [(0, LOW), (7.9, LOW), (7.9, 7.4), (0, 6.4)], shell), across(0, 9.9, [(2.9, LOW), (7.9, LOW), (7.9, 7.4), (2.9, 6.8)], shell)] + slope(2.4, 7.1, -.35, 3.4, 6.45, 6.95, tin, "#7d8384", over=(0, 0), step=.3, thick=.1) + slope(-.2, 10.1, 2.5, 8.1, 6.85, 7.45, tin, "#7d8384", over=(0, 0), step=.3, thick=.1)
    b += lit(F, [(2.25, 1.35, 4.3, 5.85, 2), (2.25, 1.35, 1.95, 3.45, 2), (2.25, 1.2, .3, 1.2, 2)], white, case=frame, wide=.2) + [on(F, 0, .16, 1.4, 6.35, frame, out=.05), on(F, 3.95, 4.1, 1.4, 6.35, frame, out=.05)] + lit(S, [(1.7, 1.5, 4.4, 6.1, 2), (1.7, 1.5, 1.9, 3.3, 2)], white, case=frame, wide=.2) + leaf(((6.8, 0), (6.8, 2.9)), 1.5, .85, 3.9, 6.0, iron, frame, ((.15, .85, .1, .92),))
    b += [slab(6.8, 9.6, .7, 2.9, 3.6, 3.78, "#a59f94")] + grid(((6.8, .75), (9.6, .75)), 0, 2.8, 3.78, .95, "iron", iron) + grid(((9.55, .75), (9.55, 2.9)), 0, 2.15, 3.78, .95, "iron", iron) + [on(line, 0, n, 0, 1.4, "#9a7a70", out=.03) for line, n in ((F, 4.1), (S, 3.1), (L, 5.0), (((2.7, 2.9), (2.7, 0)), 2.9))] + lit(((2.7, 2.9), (2.7, 0)), [(1.4, .7, 4.5, 5.9, 1)], iron)
    b += [slab(3.0, 3.5, 3.4, 3.8, 6.8, 8.1, "#9a5a48", pattern="brick"), slab(5.6, 6.1, 3.4, 3.8, 6.8, 8.1, "#9a5a48", pattern="brick")] + lit(L, [(2.4, 1.2, 4.4, 5.8, 2)], white, case=frame, wide=.15) + leaf(L, 3.6, .95, 1.4, 3.4, iron) + lit(R, [(2.6, 1.2, 4.4, 5.8, 2), (2.6, 1.2, 1.9, 3.3, 2)], white, case=frame, wide=.15) + lit(B, [(2.2, 1.4, 4.4, 5.8, 2), (5.0, 1.0, 4.4, 5.8, 1), (7.8, 1.4, 4.4, 5.8, 2), (2.2, 1.4, 1.9, 3.3, 2), (7.8, 1.4, 1.9, 3.3, 2)], white, case=frame, wide=.15)
    b += [q for t, d, h in ((.2, -.6, 4.6), (-1.4, .4, 4.2), (4.6, -2.2, 3.3), (2.0, -2.0, 2.6)) for q in cypress(t, d, 1.2, h, ("#4a6d38", "#557c40", "#406230"))] + clump(8.4, -1.0, 3.6, 3.2, "#6d8a3c", "#7f9a48") + lane((-2.2, -5.0), (11.2, -5.0), "iron", "#9a6a4c", None, ("#a59f94", .15), 1.2, 2.7)
    put("440039934", "Dom z rdzawymi obwódkami okien, ul. Jeziorna 1A", "a cube of grey-cream render in two steps, every window and corner outlined with a broad rust-brown band, a corrugated roof tilted gently to the back, a corner balcony swallowed by vines; thujas and a fence of rusty iron. The back and the right side are guessed.",
        [23.0328425, 53.8540212], 9.9, 7.9, colors(shell, tin, white, "#9a7a70", chimney="#9a5a48"), b, cap=[1, 9, 3.5, 7.4], seen="the front and the left corner")

    put = writer(street, "ulica Tadeusza Kościuszki", "2024-08")
    peach, line_, brown = "#d5b195", "#c4a088", "#8a4f42"
    b = pent(0, 13.6, 0, 6.1, 5.0, 5.7, peach, "#7d6058", over=(.1, .12), thick=.12) + [slab(-.1, 13.7, -.14, .1, 4.86, 5.14, brown)] + joints(wall(13.6), 0, 13.6, [2.6], line_, .012, .03) + lit(back(13.6, 6.1), [(2.2, 1.5, 3.2, 4.5, 2), (6.8, 1.5, 3.2, 4.5, 2), (11.4, 1.5, 3.2, 4.5, 2)], WHITE) + garage(back(13.6, 6.1), 3.2, 2.6, 2.3, "#8f8a82", "#7a756d") + garage(back(13.6, 6.1), 9.8, 2.6, 2.3, "#8f8a82", "#7a756d")
    b += [q for k in range(12) for q in clump(.4 + 1.15 * k, -1.0, 1.7, 1.7 + .35 * (k % 3), "#5d8038", "#6d9044")]
    put("439610069", "Ślepa ściana w brzoskwiniowym tynku, ul. Kościuszki", "the back of a yard building towards an empty plot: one long wall of peach render without a single window, capped with brown sheet, creepers along its foot. The side that opens on its own yard is guessed.",
        [22.9731272, 53.8469352], 13.6, 6.1, colors(peach, "#7d6058", WHITE, line_), b, seen="the blind wall")
    put = writer(street, "ulica Młyńska", "2024-09")
    cement, lid = "#b3aba0", "#8f877d"
    F, L, R, B = wall(5.3), left(17.7), side(5.3, 17.7), back(5.3, 17.7)
    b = [slab(0, 5.3, 0, 17.7, LOW, 1.95, cement), slab(-.35, 5.45, -.35, 17.9, 1.95, 2.12, lid)] + lit(L, [(17.7 - s, 1.15, .85, 1.75, 1) for s in (3.5, 8.4, 13.4)], "#4a4541", case="#c9c2b6", wide=.06) + lit(R, [(13.5, 1.15, .85, 1.75, 1)], "#4a4541") + leaf(B, 2.6, 1.0, .05, 1.8, "#5a4a40") + [slab(.6 + .55 * k, 1.1 + .55 * k, -.75, -.2, .02 + .22 * j, .22 + .22 * j, ("#b09a80", "#a08a70")[(k + j) % 2]) for k in range(4) for j in range(3)] + clump(4.6, -1.0, 1.6, 1.1, "#5d7a3c", "#6d8a48")
    put("440236530", "Niski schron przy urzędzie, ul. Młyńska", "a long low block of cement render half sunk in the yard of an office building, with a flat felt roof and three small dark windows in frames along its side; stacked bricks at the end. Its purpose is not known; the other side and the far end are guessed.",
        [22.9887720, 53.8416218], 5.3, 17.7, colors(cement, lid, "#4a4541", "#a39b90"), b, seen="the street end and the left side")

    put = writer(street, "ulica Nadrzeczna", "2024-08")
    beam, felt, deck_ = "#5a4a42", "#4f4a48", "#a59c90"
    b = [slab(t, t + .2, d, d + .2, 0, 2.35, beam) for t in (.75, 3.1, 6.0) for d in (.2, 3.2, 6.2, 9.2)] + [slab(t, t + .16, .1, 9.5, 2.3, 2.5, beam) for t in (.77, 6.02)] + [slab(.7, 6.4, d, d + .16, 2.3, 2.48, beam) for d in (.2, 3.2, 6.2, 9.2)] + [slab(3.12, 3.28, d, d + .14, 2.48, 3.15, beam) for d in (.2, 9.2)] + [face(((0, .2), (6.4, .2)), [(.75, 2.45), (6.1, 2.45), (6.1, 2.6), (3.2, 3.3), (.75, 2.65)], "#6a584e", out=0, near=-.1)]
    b += slope(.55, 3.2, -.6, 9.9, 2.63, 3.4, felt, "#403c3a", axis="t", over=(0, 0), step=.5, thick=.1) + slope(3.2, 7.0, -.6, 9.9, 3.4, 2.3, felt, "#403c3a", axis="t", over=(0, 0), step=.5, thick=.1) + [slab(.7, 6.4, 0, 9.4, 0, .08, deck_), slab(1.4, 4.4, 4.0, 5.2, .7, .78, "#8a6a4c"), slab(1.4, 4.4, 3.3, 3.7, .42, .5, "#8a6a4c"), slab(1.4, 4.4, 5.5, 5.9, .42, .5, "#8a6a4c"), slab(1.7, 1.85, 3.4, 5.8, 0, .7, beam), slab(3.95, 4.1, 3.4, 5.8, 0, .7, beam), slab(.75, 5.9, 9.1, 9.25, .1, 1.9, "#7a6354")]
    b += thujas((7.6, .4), (7.6, 8.6), 6, .9, 2.2)
    put("gugik-761044-673074", "Wiata z ciemnego drewna, ul. Nadrzeczna 139B", "an open carport and garden canopy of dark-stained posts and beams under a low gable of felt, with a table and benches, beside the red brick house. The far part under the roof is guessed.",
        [22.9709813, 53.8565089], 6.4, 9.6, colors("#6a584e", felt, DARK, deck_), b, seen="the open front")


PARTS = (nadrzeczna, turystyczna, storczykowa, ziemianska, wypusty, wypusty_yards, arnikowa, wojciech, mlodosci, warynskiego, chreptowicza, yards,)
