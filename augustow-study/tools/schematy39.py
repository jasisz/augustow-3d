"""What was left of the houses that streets see over some twenty to thirty degrees, and of the well visible small buildings by the pavement, read off
Street View (round thirty-nine). Barns at Bazaltowa and Wojciech, garages, car shelters, transformer houses and sheds of
Wiśniowa, Kręta, Retmańska, Lelewela, Ludowa, Wiklinowa, Jeziorna and some thirty streets beside them, and a few houses in back gardens. Eaves, ridges and slopes from the GUGiK surface model, places along the walls read off the panoramas. What no picture shows is guessed and says so."""
from market import dates as _dates
from schematy8 import slab
from schematy11 import on
from schematy12 import colors, unlined
from schematy13 import face
from schematy15 import MONTHS, body, streets
from schematy16 import dish, lane, side, spruce
from schematy17 import clump, tree
from schematy18 import grid, left
from schematy20 import cypress, settle
from schematy21 import net
from schematy23 import clear, joints
from schematy24 import blockwork, leaf, lit, wall
from schematy25 import foot
from schematy26 import prism, stack, tent
from schematy27 import finish, gate
from schematy29 import across, pipes, thujas
from schematy33 import LOW, gabled, levels, pent, plankdoor, planks, slope, writer
from schematy34 import extrude, garage, gable_bay, lattice
from schematy35 import back
from schematy36 import along, gable
from schematy37 import panels, windows

for _k, _v in (("2012-07", "July 2012"), ("2013-05", "May 2013"), ("2017-09", "September 2017"), ("2019-06", "June 2019"), ("2023-10", "October 2023"), ("2026-05", "May 2026")):
    MONTHS.setdefault(_k, _v)
DATES = {
    "250081598": (1925, 1965, "long low house, a cross wing raised to two storeys, clad later"),
    "1106005810": (1945, 1975, "barn in the fields"),
    "1106005804": (1955, 1980, "small barn"),
    "1106005614": (1995, 2010, "garden hut"),
    "1106005602": (1965, 1985, "long low house, renovated"),
    "1107489478": (1965, 1985, "narrow house of silicate brick"),
    "1106006130": (1970, 1990, "store of cinder blocks"),
    "1106006215": (2008, 2022, "garage with a grill house"),
    "1106006170": (1965, 1985, "two-storey yard building, renovated"),
    "bdot-32630a73-fe01-48e0-99dd-0adfae71b2f4": (1975, 1995, "yard building"),
    "1106006194": (1970, 1990, "row of garages"),
    "1106006245": (1975, 1995, "workshop, renovated"),
    "gugik-763112-671607": (2005, 2020, "open shelter"),
    "978800747": (1965, 1985, "farm hall"),
    "440236853": (1985, 2005, "workshop in siding"),
    "gugik-763256-673419": (2012, 2022, "canopy with tables"),
    "gugik-762452-670435": (2000, 2015, "garden shed"),
    "gugik-763014-671018": (1970, 1995, "shed of level boards"),
    "gugik-761005-672685": (2005, 2018, "car shelter"),
    "gugik-762993-670958": (1990, 2008, "garage in siding"),
    "gugik-760252-672245": (1970, 1995, "roadside shed"),
    "gugik-762901-671152": (2008, 2020, "car shelter and shed"),
    "gugik-761359-672279": (1970, 1990, "small yard house"),
    "gugik-762992-671265": (1985, 2005, "transformer house"),
    "gugik-760883-672540": (1985, 2010, "flat-roofed shed"),
    "gugik-760930-672508": (1980, 2000, "garage"),
    "439594777": (1965, 1985, "garage in a garden"),
    "gugik-761151-671629": (2010, 2022, "sheet garage"),
    "gugik-763415-670909": (1995, 2012, "cabin in siding"),
    "gugik-763219-671068": (1985, 2005, "pumping station"),
    "gugik-761087-673076": (1970, 1990, "lean-to"),
    "gugik-761083-673060": (1985, 2005, "summer house of sheet"),
    "gugik-762874-670497": (2018, 2024, "car shelter"),
    "gugik-759749-672515": (2008, 2018, "car shelter"),
    "gugik-762995-671698": (1965, 1990, "shed"),
    "gugik-761252-671410": (1985, 2010, "cabin, reclad later"),
    "gugik-762851-671370": (1995, 2010, "shed of level boards"),
    "gugik-762810-671329": (1990, 2008, "garage"),
    "gugik-761315-670433": (1980, 2005, "row of stores"),
    "gugik-763124-670988": (1995, 2010, "shed of boards"),
    "gugik-760997-672973": (2010, 2022, "shed of sheet and garden panels"),
    "gugik-762716-671517": (1980, 2000, "transformer house"),
    "gugik-761866-670221": (2005, 2018, "garage"),
    "gugik-763291-671015": (2013, 2022, "garden pergola"),
    "gugik-763229-670938": (1970, 1995, "garden building"),
    "gugik-760228-672399": (1985, 2010, "small barn of boards"),
    "gugik-760093-672546": (1985, 2010, "lean-to"),
    "gugik-760146-672442": (1985, 2005, "garden shed"),
    "gugik-760412-672281": (1995, 2015, "workshop of sheet"),
    "gugik-760053-672483": (1975, 2000, "shed"),
    "gugik-760050-672509": (2012, 2022, "garage"),
    "gugik-762741-670725": (2000, 2018, "wood store"),
    "gugik-760951-672353": (1970, 1995, "shed"),
    "1191273906": (1985, 2005, "house in a garden"),
    "440237201": (1975, 1995, "unfinished hall"),
    "440050116": (1985, 2005, "unrendered block house"),
    "439610508": (1975, 1992, "house, renovated later"),
    "439564894": (1970, 1990, "hall"),
    "439594910": (1980, 2000, "workshop"),
    "377721070": (1960, 1980, "farm building"),
    "440049732": (2000, 2011, "villa under hipped roofs"),
    "439595271": (2008, 2020, "low house with a car shelter"),
    "gugik-764838-673285": (1965, 1990, "hut by the road"),
    "gugik-764863-673275": (1955, 1985, "shed"),
    "gugik-764985-673045": (1955, 1980, "forest shed"),
    "gugik-764406-672974": (1970, 1995, "cabin"),
    "gugik-762955-671287": (1975, 2000, "shed"),
    "gugik-757619-673920": (2015, 2023, "sheet garage"),
    "gugik-760046-669623": (2018, 2024, "sheet garage"),
    "gugik-767648-674336": (1965, 1995, "shed"),
    "gugik-767682-674343": (1965, 1995, "shed"),
}
WHITE, DARK, GREY = "#f0f0ec", "#34302e", "#8c8a86"


def dates():
    built = {e["target"].removeprefix("building-").removeprefix("osm-way-") for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def cut(points, v, k):
    """Where a convex outline (along the wall, height) is crossed at the value v of its coordinate k: the two values of the other one."""
    q = []
    for a, b in zip(points, points[1:] + points[:1]):
        low, high = sorted((a[k], b[k]))
        if low - 1e-9 <= v <= high + 1e-9:
            q += [a[1 - k], b[1 - k]] if high - low < 1e-9 else [a[1 - k] + (b[1 - k] - a[1 - k]) * (v - a[k]) / (b[k] - a[k])]
    return min(q), max(q)


def boards(line, points, tones, *, wide=.2, gap=.018, out=.03, level=False):
    """Boards nailed one by one onto a wall of any convex shape, each cut to its rake: upright, or level ones one above another."""
    k = 1 if level else 0
    low, high = min(p[k] for p in points), max(p[k] for p in points)
    n = max(1, round((high - low) / wide))
    b = []
    for i in range(n):
        a, z = low + (high - low) * i / n + .002, low + (high - low) * (i + 1) / n - gap
        p, q = cut(points, a, k), cut(points, z, k)
        ring = [(p[0], a), (p[1], a), (q[1], z), (q[0], z)] if level else [(a, p[0]), (z, q[0]), (z, q[1]), (a, p[1])]
        ring = [c for j, c in enumerate(ring) if abs(c[0] - ring[j - 1][0]) + abs(c[1] - ring[j - 1][1]) > .012]
        if len(ring) > 2:
            b.append(face(line, ring, tones[(i * 5 + i // 3) % len(tones)], out=out + .006 * (i * 7 % 3)))
    return b


def posts(places, y, color, w=.12):
    """Upright posts at the given places (along the street, into the plot)."""
    return [slab(t - w / 2, t + w / 2, d - w / 2, d + w / 2, 0, y, color) for t, d in places]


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


def fields(street):
    """Two barns in the fields at Bazaltowa, a sheet-clad hut on Czereśniowa, the green-tiled house on Glinki and a white brick house off Chreptowicza."""
    put = writer(street, "ulica Bazaltowa", "2012-07")
    grey, tones, old, green, rib = "#6d675f", ("#6d675f", "#625c55", "#79726a", "#575049"), "#6f6f63", "#8fa396", "#7f9386"
    F, L, R, B, K = wall(16.7), left(9.2), side(16.7, 9.2), back(16.7, 9.2), wall(20.7, .3, 16.7)
    b = [across(0, 16.7, [(0, LOW), (9.2, LOW), (9.2, 4.2), (4.6, 6.65), (0, 4.35)], grey)] + pent(16.7, 20.7, .3, 9.2, 2.65, 2.3, grey, "#a9b0b2", "#959c9e", over=(.15, .2))
    b += slope(-.25, 4.4, -.35, 4.6, 4.2, 6.7, old, "#626258", over=(0, 0), step=.9) + slope(4.4, 16.9, -.35, 4.6, 4.2, 6.7, green, rib, over=(0, 0), step=.45) + slope(-.25, 4.4, 4.6, 9.5, 6.7, 4.05, old, "#626258", over=(0, 0), step=.9) + slope(4.4, 16.9, 4.6, 9.5, 6.7, 4.05, green, rib, over=(0, 0), step=.45)
    b += boards(L, [(0, .05), (9.2, .05), (9.2, 4.3), (4.6, 6.55), (0, 4.15)], tones, wide=.28, level=True) + [on(L, 5.0, 5.12, .05, 6.2, "#4f4943", out=.06)] + levels(F, 0, 5.2, .05, 4.25, tones, wide=.28) + planks(F, 5.25, 16.7, .05, 4.25, tones, wide=.26, ragged=.03) + [on(F, 7.1, 7.22, .05, 4.1, "#a39c90", out=.07), on(F, 8.0, 10.6, .1, 3.6, "#5a534c", out=.06), on(F, 9.27, 9.33, .1, 3.6, "#3b3631", out=.075)]
    b += boards(R, [(0, 2.6), (9.2, 2.6), (9.2, 4.15), (4.6, 6.55), (0, 4.3)], tones, wide=.26) + planks(B, 0, 16.7, .05, 4.1, tones, wide=.28) + planks(K, 0, 4.0, .05, 2.6, tones, wide=.26) + planks(((20.7, .3), (20.7, 9.2)), 0, 8.9, .05, 2.25, tones, wide=.26) + planks(back(20.7, 9.2, 16.7), 0, 4.0, .05, 2.2, tones, wide=.26)
    put("1106005810", "Stodoła w polu pod jasnozieloną blachą, ul. Bazaltowa", "a big barn of weathered grey boards standing in the fields: level boards on the left gable and the first bays, upright ones further on, a roof whose left end is still the old dark covering and the rest pale green sheet, and a low lean-to at the right end; seen from the road in July 2012. The right end and the back are guessed.",
        [22.9500985, 53.8484052], 20.7, 11.1, colors(grey, green, WHITE, "#5f5a53"), b, cap=[1, 15.5, 1, 8], seen="the front and the left end, from afar")
    zinc = "#c3c8cc"
    F, L, R, B = wall(6.1, .1), left(11.2), side(6.1, 11.2), back(6.1, 11.2)
    b = gable(0, 6.1, .1, 11.2, 2.65, 4.3, 2.65, 3.05, grey, zinc, "#aeb4b8", f=.3, k=.25, l=.35, r=.35, step=.45) + boards(F, [(0, .05), (6.1, .05), (6.1, 2.6), (3.05, 4.2), (0, 2.6)], tones, wide=.24) + planks(L, 0, 11.1, .05, 2.6, tones, wide=.24, ragged=.04) + planks(R, 0, 11.1, .05, 2.6, tones, wide=.24) + boards(B, [(0, .05), (6.1, .05), (6.1, 2.6), (3.05, 4.2), (0, 2.6)], tones, wide=.24)
    b += [on(L, 3.6, 5.8, .1, 2.2, "#575049", out=.07), on(L, 4.67, 4.73, .1, 2.2, "#3b3631", out=.085)] + [slab(-1.6, -.2, -1.2, .4, 0, .35, "#8a8176")]
    put("1106005804", "Mała stodoła pod blachą, ul. Bazaltowa", "the small barn in front of the big one: upright grey boards on all the sides one sees, a low gable and bright new sheet on the roof; seen from the road in July 2012. The gate on the long side, the right side and the back are guessed.",
        [22.9501135, 53.8484555], 6.1, 11.2, colors(grey, zinc, WHITE, "#5f5a53"), b, cap=[1, 5, 1, 10], seen="the left side and a gable, from afar")

    put = writer(street, "ulica Czereśniowa", "2012-07")
    teal, white, sheet, brown = "#5a807e", "#dcd8cc", "#bcc0c2", "#5a342c"
    F, L, R, B = wall(5.5), left(11.0), side(5.5, 11.0), back(5.5, 11.0)
    b = [body([(0, LOW), (5.5, LOW), (5.5, 3.65), (0, 2.55)], 0, 11.0, white)] + slope(-.55, 5.7, -.3, 11.2, 2.5, 3.75, sheet, "#9fa4a7", axis="t", over=(0, 0), step=.3) + [face(F, [(0, 0), (5.5, 0), (5.5, 3.6), (0, 2.5)], teal, out=.02)] + [face(F, [(a, .05), (a + .04, .05), (a + .04, 2.47 + .2 * a), (a, 2.47 + .2 * a)], "#4a6c6a", out=.035) for a in [.3 * k for k in range(1, 18)]] + [on(F, 0, .3, 2.2, 2.5, teal, out=.05)]
    b += leaf(L, 9.1, 1.0, .05, 2.05, "#e4e0d6", brown, ((.12, .48, .52, .92), (.54, .9, .52, .92))) + joints(L, 8.65, 9.55, [1.3, 1.62], brown, .1, .045) + [on(L, 7.2, 8.4, .1, 2.0, "#ddd9ce", out=.05), on(L, 7.1, 7.2, .1, 2.05, brown, out=.06), on(L, 7.75, 7.83, .1, 2.05, brown, out=.06), on(L, 8.4, 8.5, .1, 2.05, brown, out=.06)] + lit(L, [(5.0, 1.1, 1.0, 2.0, 2), (2.2, 1.1, 1.0, 2.0, 2)], brown)
    b += lit(R, [(3.4, .9, 1.6, 2.4, 2), (7.6, .9, 1.6, 2.4, 2)], brown) + lit(B, [(2.7, 1.0, 1.2, 2.2, 2)], brown) + [slab(-1.5, -.5, -1.6, -.9, 0, .8, "#b9b8b4"), slab(-1.45, -.55, -1.5, -.95, .8, 1.35, "#c9c8c4"), slab(-1.15, -.85, -1.4, -1.05, 1.35, 2.1, "#c9c8c4"), slab(-1.65, -.35, -1.7, -.85, .72, .82, "#8a5a50")]
    b += tree(-3.6, 5.4, 3.6, .9, 4.0) + clump(7.4, -.6, 2.6, 3.4, "#4f7034", "#5d8040")
    put("1106005614", "Domek ogrodowy obity morską blachą, ul. Czereśniowa", "a garden hut under one slope of pale sheet: the end towards the street clad in ribbed sea-green sheet, the long side white with dark brown doors with little panes, and a white barbecue at its corner; seen in July 2012. An apple tree hides the rest of the long side, which is guessed with the right side and the back.",
        [22.9638994, 53.8503093], 5.5, 11.0, colors(white, sheet, brown, "#a39c94", door=brown), b, cap=[1, 4.5, 1, 10], seen="the front and the near end of the left side")

    put = writer(street, "ulica Glinki", "2024-09")
    pale, tile, rib, dark = "#b9bcc4", "#4f7a68", "#416859", "#3f4a4c"
    F, G, L, R, B = wall(15.3, 3.5), wall(18.7, 0, 15.3), ((0, 11.0), (0, 3.5)), side(18.7, 11.0), back(18.7, 11.0)
    b = [across(0, 18.7, [(3.5, LOW), (11.0, LOW), (11.0, 3.9), (7.0, 6.0), (3.5, 3.7)], pale), slab(15.3, 18.7, 0, 3.6, LOW, 2.6, pale)] + slope(-.4, 19.1, 2.9, 7.0, 3.45, 6.1, tile, rib, over=(0, 0), step=.4) + slope(-.4, 19.1, 7.0, 11.5, 6.1, 3.7, tile, rib, over=(0, 0), step=.4) + slope(15.0, 19.1, -.4, 3.5, 2.6, 3.25, tile, rib, over=(0, 0), step=.4)
    b += lit(F, [(11.1, 1.5, 1.0, 2.2, 2), (3.2, 1.4, 1.0, 2.3, 2), (6.8, 1.4, 1.0, 2.3, 2)], dark) + leaf(F, 14.3, .95, .15, 2.3, "#4a3a34") + slope(13.4, 15.3, 2.5, 3.5, 2.55, 2.8, tile, over=(0, 0)) + leaf(G, 1.7, 2.4, .1, 2.2, "#5a5450") + [slab(12.2, 12.9, 5.2, 6.0, 5.0, 5.2, "#c9d0d2")] + stack(13.4, 6.6, 5.9, 7.0, "#8a4a3c", .5, .5, pattern="brick")
    b += lit(L, [(3.6, 1.2, 1.0, 2.3, 2)], WHITE) + lit(R, [(5.6, 1.2, 1.0, 2.3, 2), (9.0, 1.2, 1.0, 2.3, 2)], WHITE) + windows(B, 5, 18.7, 1.2, 1.0, 2.3, WHITE)
    b += [slab(2.0, 3.6, -.9, .7, 0, .8, "#8a8c8e"), *posts([(2.1, -.1), (3.5, -.1)], 1.9, "#7a5a40"), *slope(1.5, 4.1, -1.1, -.1, 1.75, 2.35, tile, rib, over=(0, 0)), *slope(1.5, 4.1, -.1, .9, 2.35, 1.75, tile, rib, over=(0, 0))] + tree(6.6, .6, 4.2, .9, 5.0) + clump(9.6, 2.0, 1.4, 1.9, "#4a6a34", "#557840")
    put("1106005602", "Dom pod zieloną dachówką w głębi, ul. Glinki", "a long low house at the end of a drive: a long roof of bottle-green sheet tiles with a small brick chimney over a pale blue-grey wall, a little green canopy at the door, and in the garden a covered well under the same tiles. A tree and a parked van hide most of the wall, so the other windows, the sides and the back are guessed.",
        [22.9584292, 53.8492590], 18.7, 11.0, colors(pale, tile, WHITE, "#9a9ca2", door="#4a3a34", chimney="#8a4a3c"), b, cap=[1, 14, 4.5, 10], seen="the roof and the middle of the front")

    put = writer(street, "ulica Joachima Chreptowicza", "2023-10")
    white, joint, lid, rib = "#cfc9b9", "#b3ad9e", "#66645e", "#585650"
    F, L, R, B = wall(5.1), left(12.2), side(5.1, 12.2), back(5.1, 12.2)
    b = gable(0, 5.1, 0, 12.2, 3.25, 5.75, 3.35, 2.55, white, lid, rib, f=.2, k=.2, l=.5, r=.3, step=.5) + [q for y in range(1, 22) for q in joints(F, *([0, 5.1] if .25 * y < 3.3 else [(.25 * y - 3.3) * 1.03, 5.1 - (.25 * y - 3.35) * 1.05]), [.25 * y], joint, .012, .016)] + joints(L, 0, 12.2, [.25 * k for k in range(1, 13)], joint, .012, .016)
    b += [on(F, 2.45, 2.85, 3.75, 4.5, "#3a3a3c", out=.04)] + [on(F, 1.7, 2.3, .05, .7, "#8a8276", out=.06)] + [slab(.3, 1.9, 5.6, 7.2, 3.5, 4.35, "#5d5850")] + slope(.05, 1.75, 5.4, 7.4, 4.3, 5.0, lid, rib, axis="t", over=(0, 0)) + stack(2.7, 8.4, 5.2, 7.2, "#d9d4c6", .6, .6)
    b += lit(L, [(3.2, 1.0, 1.0, 2.1, 2), (9.4, 1.0, 1.0, 2.1, 2)], WHITE) + leaf(L, 6.4, .9, .1, 2.0, "#5a463a") + lit(R, [(3.4, 1.0, 1.0, 2.1, 2), (8.4, 1.0, 1.0, 2.1, 2)], WHITE) + lit(B, [(2.5, 1.0, 1.0, 2.1, 2)], WHITE) + clump(-1.4, 2.6, 2.4, 2.6, "#5d7a3c", "#6d8a48") + spruce(-4.4, 5.6, 3.6, 7.5, "#3f5a3a") + clump(5.6, -.9, 1.2, 1.3, "#6d8a48", "#7d9a55")
    put("1107489478", "Biały ceglany domek za ogrodem, ul. Chreptowicza", "a narrow little house of white silicate brick lost in the green behind the street: a gable with one tiny dark window and nothing else, as the picture shows, a roof of old grey corrugated sheets with patches of moss, a stubby white chimney and a low dormer on the left slope. Bushes hide the foot of the left side; its windows, the right side and the back are guessed.",
        [22.9835969, 53.8363709], 5.1, 12.2, colors(white, lid, WHITE, "#a8a294", door="#5a463a", chimney="#d9d4c6"), b, cap=[1, 4, 1, 11], seen="the gable and the left slope")

    put = writer(street, "ulica Księdza Piotra Ściegiennego", "2024-09")
    dark, light, joint, lid = "#6b6967", "#a5a29c", "#55524f", "#5a4a42"
    F, L, R, B = wall(7.6), left(8.8), side(7.6, 8.8), back(7.6, 8.8)
    b = [body([(0, LOW), (7.6, LOW), (7.6, 3.25), (0, 4.45)], 0, 8.8, dark)] + slope(-.12, 7.75, -.12, 8.9, 4.5, 3.3, lid, axis="t", over=(0, 0), thick=.12)
    tones = (dark, "#5d5b5a", "#78756f", "#6b6967", "#625f5c")
    b += [on(F, max(0, .5 * k - .25 * (j % 2)), min(7.6, .5 * k + .47 - .25 * (j % 2)), .15 + .25 * j, .37 + .25 * j, light if .25 * j > 3.2 - .155 * .5 * k else tones[(k * 7 + j * 11 + k * j % 3) % 5], out=.02) for j in range(17) for k in range(16) if .37 + .25 * j < 4.36 - .158 * (.5 * k + .47)]
    b += blockwork(L, 0, 8.8, .1, 4.3, joint, .25, .5) + blockwork(R, 0, 8.8, .1, 3.1, joint, .25, .5) + lit(R, [(2.6, 1.0, 1.9, 2.6, 2), (6.0, 1.0, 1.9, 2.6, 2)], "#7a5a44") + [on(B, .5, 7.1, .1, 2.6, "#7a5a44", out=.04), on(B, 3.77, 3.83, .1, 2.6, "#4a382c", out=.055)] + [slab(7.6, 10.4, 1.3, 1.5, 0, 2.15, "#c9c6be")] + blockwork(wall(10.4, 1.3, 7.6), 0, 2.8, 0, 2.1, "#aaa79f", .25, .5) + clump(4.2, -.5, 2.6, .7, "#5d8040", "#6d9048") + clump(1.6, -.4, 1.4, .5, "#5d8040", "#6d9048")
    put("1106006130", "Magazyn z ciemnych bloczków, ul. Ściegiennego", "a store of bare cinder blocks in several dark tones, patched with lighter ones along the top, under a roof that falls to the right: the whole front is one wall without an opening, as the picture shows, and so is the left side; a lower wall of white blocks closes the yard beside it. The windows on the right side and the gates at the back are guessed.",
        [22.9822548, 53.8423994], 7.6, 8.8, colors(dark, lid, "#7a5a44", joint, door="#7a5a44"), b, cap=[1, 6.6, 1, 7.8], seen="the front and the left side")


def yards(street):
    """The garage with a grill house at Piwna, the grey shop at Mostowa, a house on Orla, garages on Osiedlowa, the hall at Rajgrodzka and Przemysłowa."""
    put = writer(street, "ulica Piwna", "2024-09")
    cream, tile, rib, wood = "#efe6d2", "#c9573f", "#b04a35", "#a5673c"
    F, L, R, B = wall(11.0, 0, 4.4), ((4.4, 6.5), (4.4, 0)), side(11.0, 6.5), back(11.0, 6.5, 4.4)
    b = [across(4.4, 11.0, [(0, LOW), (6.5, LOW), (6.5, 3.4), (2.9, 5.25), (0, 3.55)], cream)] + slope(4.15, 11.35, -.5, 2.9, 3.25, 5.35, tile, rib, over=(0, 0), step=.32) + slope(4.15, 11.35, 2.9, 6.95, 5.35, 3.2, tile, rib, over=(0, 0), step=.32)
    b += garage(F, 4.2, 3.15, 2.35, wood, "#8a5230", n=9) + leaf(F, 1.85, .85, .1, 2.1, "#a05a30") + [on(F, .95, .99, .1, 3.0, "#d9cfba")] + pipes([(10.85, -.1)], 3.3, "#c0503a") + [on(F, 3.5, 3.8, 2.75, 2.88, "#3a3a3a", out=.12)]
    b += lit(R, [(3.2, 1.0, 1.4, 2.3, 2)], WHITE) + lit(B, [(1.8, 1.0, 1.4, 2.3, 2), (4.6, 1.0, 1.4, 2.3, 2)], WHITE) + posts([(.3, 1.2), (3.7, 1.2), (.3, 5.6), (3.7, 5.6)], 2.9, "#7a4a30", .16) + [slab(.3, 3.7, 5.5, 5.65, 0, 2.6, "#8a5a3c"), slab(1.3, 2.6, 4.4, 5.4, 0, 1.6, "#b5654a"), *stack(1.95, 4.9, 1.6, 4.9, "#a5503c", .6, .5, pattern="brick")]
    b += [tent([(-.2, .7), (4.2, .7), (4.2, 6.1), (-.2, 6.1)], [(2.0, 3.0), (2.0, 3.8)], 2.8, 4.8, tile, under="#8a5a3c")] + thujas((.6, -2.4), (5.4, -1.2), 4, 1.7, 3.3, ("#7a9a3c", "#88a848", "#6c8c34")) + clump(1.0, -1.0, 2.8, 3.6, "#5d8040", "#6d9048")
    put("1106006215", "Garaż pod pomarańczową dachówką, ul. Piwna", "a cream garage under a neat orange tiled roof with a wide sectional door in wood grain and a narrow door beside it, and to its left an open grill house under its own hipped roof. A bank of golden thujas hides the grill house up to its roof, so its posts and hearth are guessed like the right side and the back.",
        [22.9969542, 53.8417330], 11.0, 6.6, colors(cream, tile, WHITE, "#c9c0ae", door=wood, chimney="#a5503c"), b, cap=[5, 10.4, 1, 5.6], seen="the right half of the front")

    put = writer(street, "ulica Mostowa", "2024-09")
    grey, pale, lid, red = "#a5a5a5", "#d5d6d4", "#4a3a36", "#7a3a34"
    F, L, R, B = wall(13.6), left(5.2), side(13.6, 5.2), back(13.6, 5.2)
    b = [across(0, 13.6, [(0, LOW), (5.2, LOW), (5.2, 5.1), (0, 4.5)], grey), on(L, 0, 5.2, 0, 4.45, pale, out=.02)] + slope(-.35, 14.1, -1.0, 5.4, 4.45, 5.2, lid, "#3d302c", over=(0, 0), thick=.16, step=.5) + [slab(6.0, 6.7, 2.4, 3.0, 4.9, 5.6, "#c9c4bc"), slab(5.9, 6.8, 2.3, 3.1, 5.6, 5.7, "#6a3a30")]
    b += lit(F, [(1.8, 1.1, 2.95, 4.05, 2), (5.6, 1.2, 2.95, 4.05, 2), (10.6, 1.1, 2.95, 4.05, 2)], WHITE) + [on(F, 8.25, 8.6, 3.3, 3.5, "#6a6a6a", out=.06)]
    b += [slab(0, 7.9, -1.6, 0, LOW, 2.35, pale)] + slope(-.3, 8.6, -2.1, 0, 2.4, 2.75, lid, "#3d302c", over=(0, 0), step=.5) + [on(wall(7.9, -1.6), 2.5, 4.9, .7, 2.0, "#4a3a3a", out=.05), on(wall(7.9, -1.6), 5.4, 7.6, .7, 2.0, red, out=.05), on(wall(7.9, -1.6), 6.47, 6.53, .7, 2.0, WHITE, out=.07)] + leaf(wall(7.9, -1.6), 1.6, .95, .1, 2.05, "#4a3a34") + lit(F, [(9.8, 1.0, .8, 1.9, 2), (12.2, 1.0, .8, 1.9, 2)], WHITE)
    b += lit(R, [(2.6, 1.1, 2.95, 4.05, 2)], WHITE) + windows(B, 4, 13.6, 1.1, 2.95, 4.05, WHITE) + windows(B, 4, 13.6, 1.1, .9, 2.0, WHITE) + dish(12.9, .3, 4.0, .35)
    put("1106006170", "Szary budynek na podwórzu, ul. Mostowa", "a narrow two-storey building in a yard off Mostowa: grey front and pale side, a flat dark brown roof that runs far out over the wall, three white windows upstairs and a low glazed porch along the left half with red blinds. Signs are left out. A fence, a van and a road sign hide the ground floor in part; its right end, the right side and the back are guessed.",
        [22.9813950, 53.8452973], 13.6, 5.2, colors(grey, lid, WHITE, "#8a8a88", door="#4a3a34"), b, cap=[1, 12.6, .8, 4.4], seen="the upper floor of the front and the left side")

    put = writer(street, "ulica Orla", "2024-08")
    grey, slate, rib, blue = "#b3b5b8", "#4d565e", "#414a52", "#3a5a8a"
    F, L, R, B = wall(6.2), left(11.0), side(6.2, 11.0), back(6.2, 11.0)
    b = gable(0, 6.2, 0, 11.0, 5.0, 6.25, 4.3, 2.55, grey, slate, rib, f=.4, k=.35, l=.45, r=.5, step=.35, trim="#33393f") + [on(R, 0, 11.0, 0, 1.6, "#dcd9d0", out=.02)] + lit(R, [(1.4, .9, 1.05, 1.75, 2), (5.0, .9, 1.05, 1.75, 2), (8.4, .9, 1.05, 1.75, 2)], blue) + lit(R, [(3.2, 1.0, 2.6, 3.6, 2), (7.6, 1.0, 2.6, 3.6, 2)], WHITE)
    b += [q for q in slope(4.2, 5.0, 7.2, 8.1, 5.42, 5.08, "#c5d0d6", axis="t", over=(0, 0), thick=.07)] + lit(F, [(2.6, 1.1, 2.6, 3.7, 2)], WHITE) + leaf(F, 4.6, .95, .1, 2.1, "#4a4a4c") + lit(L, [(3.0, 1.1, 1.0, 2.2, 2), (8.0, 1.1, 1.0, 2.2, 2), (3.0, 1.1, 3.2, 4.3, 2), (8.0, 1.1, 3.2, 4.3, 2)], WHITE) + lit(B, [(3.1, 1.2, 1.0, 2.2, 2), (3.1, 1.2, 3.2, 4.4, 2)], WHITE)
    b += pipes([(6.27, .2)], 4.1, "#33393f") + cypress(8.6, 1.2, 1.7, 4.4, ("#5a6a34", "#66763c", "#4e5e2c")) + tree(8.4, 7.6, 2.8, .9, 4.4) + clump(8.4, 4.2, 1.5, 1.5, "#4a6a34", "#557840")
    put("bdot-32630a73-fe01-48e0-99dd-0adfae71b2f4", "Dom gospodarczy pod grafitową blachą, ul. Orla", "a narrow building behind a well-kept garden: bare grey plaster with a white band at the foot and little blue-framed cellar windows, a dark graphite tiled roof with a roof window. Shrubs clipped into balls hide most of the long side; the upper windows there, the gable's openings, the left side and the back are guessed.",
        [22.9605782, 53.8462221], 7.3, 11.1, colors(grey, slate, WHITE, "#dcd9d0", door="#4a4a4c"), b, cap=[1, 5.2, 1, 10], seen="part of the gable and of the right side")

    put = writer(street, "ulica Osiedlowa", "2024-09")
    drab, lid, brown = "#aaa49a", "#7a7672", "#6a4a3e"
    F, L, R, B = wall(5.2), left(19.2), side(5.2, 19.2), back(5.2, 19.2)
    b = [body([(0, LOW), (5.2, LOW), (5.2, 2.1), (0, 3.05)], 0, 19.2, drab)] + slope(-.1, 5.45, -.1, 19.3, 3.1, 2.1, lid, axis="t", over=(0, 0), thick=.12) + [on(F, 0, 5.2, 0, 2.05, "#c9c5bb", out=.02)]
    b += [q for k in range(6) for q in garage(R, 1.65 + 3.18 * k, 2.4, 1.95, (brown, "#5a6a5e", "#7a5a48")[k % 3], "#3f302a", n=4)] + lit(F, [(2.6, .8, 1.2, 1.8, 2)], "#6a5a4c") + [on(L, .02, 19.1, 0, .25, "#8f897f", out=.03)] + [on(L, s, s + w, y, y + .05, "#8a857c", out=.03) for s, w, y in ((9.2, 1.5, 1.2), (9.8, .9, 1.6), (6.4, .7, 1.4))]
    put("1106006194", "Garaże tyłem do parkingu, ul. Osiedlowa", "a row of garages that turns its back to the car park of the blocks: one long drab rendered wall without a single opening, as the picture shows, under a low roof that falls away behind it. The parcel lockers in front are left out; the gates on the far side and the end wall are guessed.",
        [22.9812099, 53.8388301], 5.3, 19.2, colors(drab, lid, WHITE, "#8f897f", door=brown), b, cap=[1, 4.2, 1, 18], seen="the long left wall")

    put = writer(street, "ulica Przemysłowa", "2024-09")
    grey, sheet, rib, dark = "#a3a5a9", "#a9aeb0", "#8d9294", "#3f4448"
    F, L, R, B = wall(11.2), left(6.2), side(11.2, 6.2), back(11.2, 6.2)
    b = [across(0, 11.2, [(0, LOW), (6.2, LOW), (6.2, 5.65), (0, 3.75)], grey)] + slope(-.2, 11.45, -.45, 6.3, 3.65, 5.8, sheet, rib, over=(0, 0), step=.25) + [slab(.6, 9.35, .1, 3.4, 3.7, 4.75, dark)] + slope(.3, 9.7, -.35, 4.6, 4.72, 5.6, sheet, rib, over=(0, 0), step=.25)
    b += lit(wall(9.35, .1, .6), [(7.6, 2.1, 4.0, 4.65, 2), (2.6, 2.1, 4.0, 4.65, 2)], WHITE) + lit(F, [(8.45, 1.45, .95, 2.05, 2), (2.4, 1.45, .95, 2.05, 2)], WHITE) + leaf(F, 5.4, 1.0, .1, 2.15, dark, "#8a8c90") + pipes([(11.1, -.12)], 3.6, dark) + [slab(-.2, 11.4, -.5, -.42, 3.45, 3.68, dark)]
    b += lit(L, [(3.1, 1.1, 1.0, 2.1, 2)], WHITE) + lit(R, [(3.4, 1.0, 3.5, 4.4, 2)], WHITE) + spruce(2.4, -6.0, 4.6, 9.0, "#2f4a34")
    put("1106006245", "Szary warsztat z długą lukarną, ul. Przemysłowa", "a smooth grey building under pale ribbed sheet with a long low dormer over the front, a white window and a dark door below. A big spruce hides the left half, which is guessed as its mirror; behind stands the neighbour's higher wall covered in ivy, so the back has no windows.",
        [23.0011839, 53.8422526], 11.2, 6.2, colors(grey, sheet, WHITE, "#8f9195", door=dark), b, cap=[1, 10.2, 1, 5.2], seen="the right half of the front")
    wood = "#8a5a3c"
    b = slope(-.05, 9.2, -.4, 5.2, 2.5, 3.4, sheet, rib, over=(0, 0), step=.25) + [slab(0, 9.0, 5.0, 5.2, LOW, 3.3, "#6a6a64"), slab(0, 9.0, .05, .2, 2.3, 2.52, wood)] + posts([(.1, .12), (4.5, .12), (8.9, .12)], 2.4, wood, .16) + [extrude((t, .06), (t + .1, .06), [(0, 0), (.14, 0), (.14, .1), (0, .1)], wood) for t in ()]
    b += [prism([(.18, .08), (.3, .08), (.85, .08), (.85, .18), (.18, .18)], 2.2, 2.3, wood), slab(8.86, 8.98, .2, 5.0, 0, 2.9, "#7a5a44")] + [slab(1.0 + 1.5 * k, 2.1 + 1.5 * k, 3.4, 4.6, 0, .7 + .3 * (k % 3), ("#6d665c", "#8a7a64", "#5d6a70")[k % 3]) for k in range(5)]
    put("gugik-763112-671607", "Wiata na drewnianych słupach, ul. Przemysłowa", "an open shelter between the grey building and its neighbour: the same pale ribbed sheet on brown timber posts, full of stored things, with the ivy-covered wall behind it. A red maple hides the right half, which is guessed.",
        [23.0010450, 53.8423056], 9.0, 5.2, colors("#6a6a64", sheet, WHITE, "#6a6a64", door=wood), b, cap=[1, 8, 4.4, 5], seen="the left half of the front")

    put = writer(street, "ulica Rajgrodzka", "2024-08")
    drab, lid, rib = "#bdb5a2", "#93897e", "#7f756b"
    F, L, R, B = wall(6.4), left(26.9), side(6.4, 26.9), back(6.4, 26.9)
    b = [slab(0, 6.4, 0, 26.9, LOW, 3.75, drab), tent([(-.35, -.35), (6.75, -.35), (6.75, 27.25), (-.35, 27.25)], [(3.2, 2.2), (3.2, 24.8)], 3.7, 5.85, lid, under="#6a625a")] + foot((F, L, R, B), .4, "#9a9384") + [on(L, 19.8, 20.3, 2.5, 3.0, "#d5d2c8", out=.03)]
    b += lit(F, [(3.2, 1.2, 1.4, 2.4, 2)], "#6a5a4c") + [q for s in (4.0, 9.0, 14.0, 19.0, 24.0) for q in lit(R, [(s, 1.2, 1.6, 2.5, 2)], "#6a5a4c")] + leaf(B, 3.2, 2.4, .1, 2.6, "#5a4a3e")
    b += spruce(-3.6, 12.0, 4.4, 11.0, "#5d6e4a") + spruce(-3.2, 2.6, 4.6, 12.0, "#3f5238")
    put("978800747", "Długa hala za świerkami, ul. Rajgrodzka", "a long low hall at the end of a field: a pale plastered wall without windows as far as the spruces let one see, under a hipped roof of old, rust-streaked sheet. The street end, the far side and the back are guessed.",
        [22.9199663, 53.8618183], 6.5, 26.9, colors(drab, lid, "#6a5a4c", "#9a9384", door="#5a4a3e"), b, cap=[1, 5.4, 1, 25.9], seen="part of the long left wall")

    put = writer(street, "ulica Wiklinowa", "2012-07")
    white, joint, sheet, dark, brown = "#dcdcd6", "#bdbdb6", "#b5babc", "#4a4644", "#5f3f34"
    F, L, R, B = wall(14.4), left(5.2), side(14.4, 5.2), back(14.4, 5.2)
    b = [across(0, 14.4, [(0, LOW), (5.2, LOW), (5.2, 4.4), (0, 3.5)], white)] + slope(-.25, 14.6, -.45, 5.4, 3.5, 4.5, sheet, "#9ca1a3", over=(0, 0), step=.4) + [slab(-.25, 14.6, -.52, -.44, 3.25, 3.52, dark)] + [q for r, n in ((F, 14.4), (L, 5.2), (R, 5.2)) for q in joints(r, 0, n, [.17 * k for k in range(1, 20)], joint, .012, .016)]
    b += leaf(F, 5.2, .95, .1, 2.1, brown, "#6d4a3c") + lit(F, [(7.35, .6, .9, 1.9, 1), (2.2, 1.2, 1.0, 2.1, 2), (10.4, 1.2, 1.0, 2.1, 2), (12.8, 1.0, 1.0, 2.1, 2)], dark) + [on(F, 3.3, 4.6, 2.85, 3.0, "#c9ccca", out=.1)] + pipes([(6.1, -.1)], 3.4, dark) + lit(L, [(2.6, 1.1, 1.0, 2.1, 2)], dark) + lit(R, [(2.6, 1.1, 1.0, 2.1, 2)], dark) + windows(B, 4, 14.4, 1.1, 2.4, 3.3, dark)
    ring = [(2.6 + 1.9 * c, -4.2 + 1.9 * s) for c, s in ((1, 0), (.5, .87), (-.5, .87), (-1, 0), (-.5, -.87), (.5, -.87))]
    b += [tent([(p[0] * 1.12 - 2.6 * .12, p[1] * 1.12 + 4.2 * .12) for p in ring], [(2.55, -4.2), (2.65, -4.2)], 2.1, 3.1, "#5f5048", under="#4a3a30")] + posts(ring, 2.15, "#5a4236", .1)
    put("440236853", "Biały budynek z altaną, ul. Wiklinowa", "a long low building in white level siding under a nearly flat sheet roof with a dark fascia, a brown door and a narrow dark window, and a six-sided garden shelter in front of it; seen in July 2012. A heap of firewood and a concrete post hide the right half, a tree the left end; the windows there, the ends and the back are guessed.",
        [23.0016248, 53.8360598], 14.4, 5.2, colors(white, sheet, dark, "#a9a9a4", door=brown), b, cap=[1, 13.4, .8, 4.4], seen="the middle of the front")

    put = writer(street, "aleja Kardynała Stefana Wyszyńskiego", "2024-09")
    wood, lid = "#4a352c", "#8a7568"
    b = slope(-.25, 13.05, -.2, 2.95, 2.42, 2.5, lid, "#766358", over=(0, 0), thick=.05, step=.3) + [slab(-.2, 13.0, d, d + .1, 2.28, 2.42, wood) for d in (.0, 2.6)] + [slab(2.1 * k + .02, 2.1 * k + .12, .1, 2.6, 2.28, 2.4, wood) for k in range(7)] + posts([(2.1 * k + .08, d) for k in range(7) for d in (.06, 2.64)], 2.3, wood, .1)
    b += [q for k in range(6) for q in (slab(.9 + 2.0 * k, 1.9 + 2.0 * k, 1.0, 1.7, .7, .76, "#3a302c"), slab(.9 + 2.0 * k, 1.9 + 2.0 * k, .5, .75, .42, .47, "#5a463a"), slab(.9 + 2.0 * k, 1.9 + 2.0 * k, 1.95, 2.2, .42, .47, "#5a463a"), slab(1.36 + 2.0 * k, 1.44 + 2.0 * k, .55, 2.15, 0, .7, "#2f2a28"))]
    b += [slab(-.4, 13.4, -1.9, -.3, 0, .06, "#c9c2b6")] + [q for k in range(11) for q in cypress(.2 + 1.27 * k, -1.0, .85, 2.0 + .15 * (k % 3), ("#4f7a34", "#5b863e", "#446c2c"))]
    put("gugik-763256-673419", "Drewniany daszek ze stolikami przed sklepem, al. Wyszyńskiego", "a long light canopy on dark timber posts over tables and benches in front of a shop, behind a bed of pebbles with a row of pointed thujas. Signs and the big plastic ice cream are left out; the number of the tables is read off roughly.",
        [23.0047498, 53.8584693], 12.8, 2.7, colors(wood, lid, WHITE, "#c9c2b6", door=wood), b, cap=[.5, 1.0, .5, 1.0], seen="all four sides")


def sheds(street):
    """Little buildings by the pavement on Bobrowa, Limanowskiego, Borki, Gajowa, Glinki, Lelewela, Dąbrowskiego, Ludowa and Kręta."""
    put = writer(street, "ulica Bobrowa", "2019-06")
    red, tones, tile, rib, dark, ivy = "#8a4a38", ("#8a4a38", "#7f4232", "#955240"), "#6a5148", "#5a443c", "#4a3a34", ("#5d8a34", "#6d9a40")
    F, L, R, B, W = wall(5.5), left(3.1), side(5.5, 3.1), back(5.5, 3.1), ((0, 6.1), (0, 3.1))
    b = [across(0, 5.5, [(0, LOW), (3.1, LOW), (3.1, 2.25), (0, 3.05)], red), slab(0, 2.4, 3.1, 5.0, LOW, 2.2, red)] + slope(-.25, 5.7, -.12, 3.45, 3.12, 2.2, tile, rib, over=(0, 0), step=.3) + [slab(-.25, 5.7, -.17, -.1, 2.9, 3.15, "#5a3a30")] + slope(-.35, 2.6, 3.0, 6.3, 2.3, 2.1, "#4a4240", over=(0, 0))
    b += levels(F, 0, 5.5, .05, 2.95, tones, wide=.13) + boards(L, [(0, .05), (3.1, .05), (3.1, 2.95), (0, 2.15)], tones, wide=.13, level=True) + plankdoor(L, 2.05, 1.45, .05, 2.0, ("#5f4a42", "#54413a", "#6a534a")) + levels(W, 1.1, 3.0, .05, 2.15, tones, wide=.13) + levels(R, 0, 3.1, .05, 2.15, tones, wide=.13) + levels(B, 0, 3.1, .05, 2.1, tones, wide=.13) + posts([(.1, 6.0), (2.3, 6.0)], 2.05, dark)
    b += [slab(-.12, .55, -.22, .1, .2, 2.7, ivy[0]), slab(.5, 4.6, -.3, -.04, 0, 1.55, ivy[0])] + [q for t, d, w, h in ((.2, -.2, .9, 3.0), (1.4, -.4, 1.5, 1.9), (2.9, -.4, 1.5, 1.7), (4.3, -.4, 1.4, 1.5), (-.4, 5.0, 1.0, 2.2), (-1.4, 2.6, 1.4, 1.5)) for q in clump(t, d, w, h, *ivy)]
    put("gugik-762452-670435", "Szopa z rudych desek w dzikim winie, ul. Bobrowa", "a shed of red-brown level boards at the corner of a drive: one tiled slope that falls to the back, a grey plank door in the end wall, a lower wing with an open porch behind, and Virginia creeper over the corner and the foot of the high front, which has no opening, as the picture shows. The right end and the back are guessed.",
        [22.9900495, 53.8320973], 5.5, 6.1, colors(red, tile, dark, "#6a5a50", door="#5f4a42"), b, cap=[.5, 5, .4, 2.7], seen="the front and the left side")

    put = writer(street, "ulica Bolesława Limanowskiego", "2012-07")
    dark, tones, zinc, rust = "#43342f", ("#43342f", "#3a2d29", "#4d3d37"), "#aeb8ba", "#96604a"
    F, L, R, B = wall(4.1, -1.0), ((0, 5.0), (0, -1.0)), ((4.1, -1.0), (4.1, 5.0)), back(4.1, 5.0)
    b = [across(0, 4.1, [(-1.0, LOW), (5.0, LOW), (5.0, 1.95), (.95, 3.5), (-1.0, 1.7)], dark)] + slope(-.2, 4.3, -1.25, .95, 1.55, 3.62, zinc, "#c5cccd", over=(0, 0), step=.42) + slope(-.2, 4.3, .95, 5.25, 3.62, 1.95, zinc, "#98a2a4", over=(0, 0), step=.42) + [slab(-.2, 4.3, -1.32, -1.24, 1.4, 1.6, "#6a332c")]
    b += [q for t in (.7, 1.5, 2.3, 3.0, 3.7) for d in (-.5, 0, .5) for q in slope(t - .07, t + .07, d - .08, d + .08, 1.55 + (d + 1.17) * .941 + .06, 1.55 + (d + 1.33) * .941 + .06, rust, over=(0, 0), thick=.03)]
    b += boards(L, [(0, .05), (6.0, .05), (6.0, 1.65), (4.05, 3.4), (0, 1.88)], tones, wide=.13, level=True) + boards(R, [(0, .05), (6.0, .05), (6.0, 1.88), (1.95, 3.4), (0, 1.65)], tones, wide=.13, level=True) + levels(F, 0, 4.1, .05, 1.6, tones, wide=.13) + plankdoor(F, 2.0, 2.2, .05, 1.5, ("#3a2d29", "#33302e", "#43342f"), leaves=2)
    b += [on(R, 5.05, 5.8, .05, 1.75, "#241f1e", out=.05), on(R, 2.6, 2.85, 2.5, 2.68, "#241f1e", out=.05), on(L, 3.0, 3.25, 2.5, 2.68, "#241f1e", out=.05)] + levels(B, 0, 4.1, .05, 1.85, tones, wide=.13) + lit(B, [(2.0, .8, 1.0, 1.6, 2)], "#5a4a42", out=.05)
    put("gugik-763014-671018", "Czarna szopa z krzywym dachem, ul. Limanowskiego", "a shed of nearly black level boards under rust-spotted sheet: the slope towards the street is short and steep, the one behind long and flat; a little square vent in either end wall, a door at the far end on the right; seen in July 2012 from three sides. The back is guessed.",
        [22.9989983, 53.8370480], 4.1, 5.0, colors(dark, zinc, "#5a4a42", "#3a2d29", door="#241f1e"), b, cap=[.6, 3.5, .5, 4.4], seen="the front and both ends")

    put = writer(street, "ulica Borki", "2024-08")
    wood, dark = "#6d554c", "#5a453d"
    b = slope(-.4, 5.0, -.5, 5.9, 2.72, 2.62, "#7a625a", dark, over=(0, 0), thick=.06, step=.28) + [slab(-.4, 5.0, -.56, -.48, 2.5, 2.78, wood), slab(4.92, 5.0, -.5, 5.9, 2.45, 2.72, wood), slab(-.4, -.32, -.5, 5.9, 2.45, 2.72, wood), slab(0, 4.6, 0, .14, 2.38, 2.6, wood), slab(0, 4.6, 5.3, 5.44, 2.3, 2.52, wood)] + posts([(.1, .1), (3.2, .1), (4.48, .12), (4.48, 2.8), (4.48, 5.3), (.1, 5.3)], 2.5, wood, .18)
    b += lattice((.2, .1), (1.6, .1), .3, 1.95, wood, step=.24) + lattice((1.7, .1), (3.1, .1), .3, 1.95, wood, step=.24) + [slab(1.6, 1.7, .05, .15, 0, 2.1, wood)] + lattice((4.48, .25), (4.48, 2.7), .25, 2.1, wood, step=.24) + lattice((4.48, 2.95), (4.48, 5.2), .25, 2.1, wood, step=.24)
    b += [slab(3.4 + .3 * k, 3.66 + .3 * k, .6, 1.4, .02 + .2 * j, .2 + .2 * j, ("#b0906a", "#9a7a58", "#c0a27c")[(k + j) % 3]) for k in range(3) for j in range(3 - k // 2)] + clump(6.4, 3.2, 2.8, 3.6, "#5d8a40", "#6d9a4c")
    put("gugik-761005-672685", "Wiata z kratami, ul. Borki", "a car shelter of brown planed timber: a flat boarded roof on stout posts, panels of diagonal lattice in the front and along the right side, a gap with split logs between them. A maple hides the far end; it and the back are guessed.",
        [22.9700299, 53.8530174], 4.6, 5.5, colors(wood, "#7a625a", wood, wood, door=wood), b, cap=[2.2, 2.4, 2.6, 2.8], seen="the front and the right side")

    put = writer(street, "ulica Gajowa", "2012-07")
    white, joint, red, brown = "#e6e2d6", "#c5c1b4", "#8f3038", "#5f2f2c"
    F, L, R, B = wall(5.8), left(5.4), side(5.8, 5.4), back(5.8, 5.4)
    b = [body([(0, LOW), (5.8, LOW), (5.8, 2.6), (0, 2.4)], 0, 5.4, white)] + slope(-.5, 6.0, -.35, 5.6, 2.42, 2.72, red, "#7d2830", axis="t", over=(0, 0), step=.25) + [q for r, n in ((F, 5.8), (L, 5.4), (R, 5.4), (B, 5.4)) for q in joints(r, 0, n, [.15 * k for k in range(1, 16)], joint, .012, .016)]
    door = lambda q, s, w, h: [on(q, s - w / 2, s + w / 2, .05, h, brown, out=.05)] + [on(q, s - w / 2 + w * i / 3 + .06, s - w / 2 + w * (i + 1) / 3 - .06, .18 + (h - .2) * j / 4, .1 + (h - .2) * (j + 1) / 4, "#6d3a34", out=.07) for i in range(3) for j in range(4)]
    b += [*door(F, 3.75, .95, 2.15), *door(F, 4.95, 1.25, 2.15)] + door(L, 2.5, 1.0, 2.0) + [on(L, .5, 1.4, .05, 2.0, "#2b2625", out=.04), slab(-.95, -.05, 4.9, 4.98, .05, 2.0, brown)] + pipes([(-.08, .1)], 2.35, brown) + lit(R, [(2.7, 1.0, 1.2, 1.9, 2)], WHITE) + lit(B, [(2.9, 1.0, 1.2, 1.9, 2)], WHITE)
    b += lane((-.4, -1.3), (3.0, -1.3), "pales", "#7a3034", None, None, 1.3, 1.7)
    put("gugik-762993-670958", "Garaż pod czerwoną blachą, ul. Gajowa", "a small garage in cream level siding under one red sheet slope with a broad red fascia, a coffered brown gate in the front, a coffered door and an open one on the left side; seen in July 2012. The right side and the back are guessed.",
        [22.9986352, 53.8365267], 5.8, 5.4, colors(white, red, WHITE, "#b5b0a4", door=brown), b, cap=[.6, 5.2, .5, 4.9], seen="the front and the left side")

    put = writer(street, "ulica Glinki", "2024-09")
    grey, tones, tan = "#7a736c", ("#7a736c", "#6e6761", "#857e76", "#645d57"), "#a58a68"
    F, L, R, B = wall(7.2), left(5.2), side(7.2, 5.2), back(7.2, 5.2)
    b = [across(0, 7.2, [(0, LOW), (5.2, LOW), (5.2, 1.75), (1.6, 2.72), (0, 2.25)], grey)] + slope(-.35, 7.5, -.3, 1.6, 2.2, 2.8, tan, "#927a5c", over=(0, 0), step=.6) + slope(-.35, 7.5, 1.6, 5.5, 2.8, 1.72, tan, "#927a5c", over=(0, 0), step=.6)
    b += planks(F, 0, 7.2, .03, 2.18, tones, wide=.17, ragged=.04) + boards(L, [(0, .05), (5.2, .05), (5.2, 2.2), (3.6, 2.66), (0, 1.7)], tones, wide=.17) + boards(R, [(0, .05), (5.2, .05), (5.2, 1.7), (1.6, 2.66), (0, 2.2)], tones, wide=.17) + planks(B, 0, 7.2, .05, 1.7, tones, wide=.17) + plankdoor(B, 3.2, 1.8, .05, 1.65, tones, leaves=2, out=.06)
    b += lane((-3.2, -.2), (-.2, -.2), "pales", "#6e6761", None, None, 1.6, 1.5) + clump(8.6, .8, 2.4, 2.6, "#5d8040", "#6d9048") + [q for k in range(6) for q in clump(.4 + 1.3 * k, -.8, 1.2, .6, "#7d9a55", "#8aa860")]
    put("gugik-760252-672245", "Szara szopa przy drodze, ul. Glinki", "a shed of silver-grey upright boards close to the road, its low double roof covered in tan roofing, the ridge near the street and the longer slope behind; the front and both ends have no opening, as the pictures from three places show. The back, where the door must be, is guessed.",
        [22.9581719, 53.8494684], 7.2, 5.2, colors(grey, tan, "#6a5a4c", "#645d57"), b, cap=[.7, 6.5, .5, 4.6], seen="the front and both ends")

    put = writer(street, "ulica Jana Lelewela", "2024-09")
    brown, pine, tones, tile, red = "#4a3029", "#a5683a", ("#a5683a", "#985d32", "#b27444"), "#5a4038", "#9a3a3c"
    F, R, B = wall(7.7), side(7.7, 4.4), back(7.7, 4.4)
    b = slope(-.5, 5.2, -.35, 4.6, 2.6, 3.0, tile, "#4a332c", over=(0, 0), step=.24) + slope(5.2, 8.0, -.3, 4.7, 2.85, 2.35, red, "#852f32", axis="t", over=(0, 0), step=.3) + [slab(0, 5.2, .02, .2, 2.3, 2.6, brown), slab(0, 5.2, 4.2, 4.38, 2.7, 2.98, brown), slab(5.15, 5.3, 0, 4.4, 2.5, 2.95, brown)] + posts([(.1, .12), (5.15, .12), (.1, 4.3), (5.15, 4.3), (7.62, .1), (7.62, 4.3)], 2.4, brown, .16)
    b += [prism([(a, .08), (a + .1, .08), (a + s * .7 + .1, .08), (a + s * .7, .08), (a + s * .7, .2), (a, .2)], 1.9, 2.32, brown) for a, s in ()] + [on(F, .02, 5.0, .05, 1.4, pine, out=.04, near=-.1)] + planks(F, .02, 5.05, .05, 1.4, tones, wide=.12, out=.05) + [slab(5.2, 7.7, 0, .12, .05, 2.5, pine)] + boards(F, [(5.25, .05), (7.7, .05), (7.7, 2.35), (5.25, 2.78)], tones, wide=.12)
    b += [slab(7.58, 7.7, 0, 4.4, .05, 2.32, pine)] + planks(R, 0, 4.4, .05, 2.3, tones, wide=.12) + [slab(5.3, 7.7, 4.28, 4.4, .05, 2.4, pine)] + planks(back(7.7, 4.4, 5.3), 0, 2.4, .05, 2.4, tones, wide=.12) + pipes([(7.82, .15)], 2.3, brown) + [slab(8.0, 8.1, -.3, 4.7, 2.2, 2.32, brown)]
    b += [extrude((t0, .14), (t0, .24), [(0, 0), (.1, 0), (.1, .1), (0, .1)], brown) for t0 in ()] + [slab(.1 + .16 * k, .28 + .16 * k, .06, .18, 1.55 + .16 * k, 1.75 + .16 * k, brown) for k in range(5)] + [slab(4.95 - .16 * k, 5.13 - .16 * k, .06, .18, 1.55 + .16 * k, 1.75 + .16 * k, brown) for k in range(5)]
    b += [q for t, d, h in ((9.0, .6, 2.5), (9.1, 2.0, 2.3), (9.2, 3.4, 1.8)) for q in cypress(t, d, 1.0, h, ("#6d9a34", "#7aa63e", "#5f8a2c"))] + cypress(-1.3, .8, 1.5, 3.2) + lane((-.2, -1.0), (5.0, -1.0), "iron", "#3f7a5c", None, None, 1.1, 2.4)
    put("gugik-762901-671152", "Wiata z szopą z jasnych desek, ul. Lelewela", "a car shelter with a shed at the corner of a lane: a dark brown tile-pattern sheet on posts with braces over a chest-high wall of honey-coloured boards, and beside it a shed in the same upright boards under a dark red roof that falls to the right; pointed thujas along it. The left end and the back are guessed.",
        [22.9974123, 53.8383067], 7.7, 4.4, colors(pine, tile, brown, "#8a5a38", door=brown), b, cap=[5.6, 7.3, .6, 3.8], seen="the front and the right side")

    put = writer(street, "ulica Jarosława Dąbrowskiego", "2024-08")
    cream, lid = "#d9c9a5", "#3f3a38"
    F, L, R, B = wall(4.4), left(7.2), side(4.4, 7.2), back(4.4, 7.2)
    b = [body([(0, LOW), (4.4, LOW), (4.4, 2.2), (0, 3.15)], 0, 7.2, cream)] + slope(-.25, 4.65, -.25, 7.4, 3.3, 2.25, lid, axis="t", over=(0, 0), thick=.14) + [slab(-.3, -.22, -.3, 7.45, 2.95, 3.38, lid), slab(-.3, 4.65, -.33, -.25, 2.1, 2.3, lid)] + foot((L,), .3, "#a5977a")
    b += leaf(F, 1.4, .95, .1, 2.05, "#4a4442") + lit(F, [(3.0, 1.1, 1.0, 1.95, 2)], "#4a4442") + lit(R, [(2.4, 1.0, .9, 1.7, 2), (5.2, 1.0, .9, 1.7, 2)], "#4a4442") + lit(B, [(2.2, 1.0, 1.1, 2.0, 2)], "#4a4442") + clump(2.4, -1.4, 2.4, 1.8, "#3f5a2c", "#4a6834") + clump(5.6, -.6, 2.4, 3.0, "#5a6a34", "#68783e") + lane((-2.4, -2.6), (5.4, -2.6), "pales", "#5a4a42", None, None, 1.3, 2.6)
    put("gugik-761359-672279", "Kremowy domek z czarnym okapem, ul. Dąbrowskiego", "a small cream building in an overgrown garden: one plain rendered long wall without a window, as the picture shows, under a roof with a broad black edge that falls away to the right. Bushes hide most of the front, whose door and window are guessed like the right side and the back.",
        [22.9749699, 53.8492243], 4.4, 7.2, colors(cream, lid, "#4a4442", "#a5977a", door="#4a4442"), b, cap=[.6, 3.8, .6, 6.6], seen="the left side and a part of the front")

    put = writer(street, "ulica Ludowa", "2012-07")
    cream, steel, shade, brown = "#dcc487", "#7f8f9c", "#66747f", "#5a3a34"
    F, L, R, B = wall(5.2), left(5.4), side(5.2, 5.4), back(5.2, 5.4)
    vent = lambda q, s, w, y: [on(q, s - w / 2, s + w / 2, y, y + .32, steel, out=.07)] + joints(q, s - w / 2, s + w / 2, [y + .04], shade, .085, .03)
    steel_door = lambda q, s, w, h, n: [on(q, s - w / 2, s + w / 2, .15, h, steel, out=.05)] + [on(q, s - w / 2 + w * k / n - .012, s - w / 2 + w * k / n + .012, .15, h, shade, out=.065) for k in range(1, n)] + joints(q, s - w / 2 + .08, s + w / 2 - .08, [.3 + .07 * k for k in range(8)], shade, .065, .025)
    b = [slab(0, 5.2, 0, 5.4, LOW, 2.95, cream), slab(0, 5.2, 0, .22, 2.9, 3.3, cream), slab(0, 5.2, 5.18, 5.4, 2.9, 3.2, cream), slab(5.0, 5.2, 0, 5.4, 2.9, 3.2, cream), slab(-.12, 5.0, .2, 5.2, 2.95, 3.03, "#4a4644"), slab(-.05, 5.25, -.06, .27, 3.3, 3.36, brown), slab(-.05, 5.25, 5.13, 5.46, 3.2, 3.26, brown), slab(4.95, 5.26, .27, 5.13, 3.2, 3.26, brown), slab(-.28, -.1, .2, 5.2, 2.85, 2.95, brown)] + foot((F, L, R, B), .25, "#5a5450")
    b += steel_door(L, 3.55, 1.0, 2.15, 1) + vent(L, 2.9, .95, 2.35) + vent(L, 4.0, .95, 2.35) + pipes([(-.1, .12)], 2.9, brown) + steel_door(F, 3.6, 1.4, 2.25, 2) + vent(F, 2.95, .85, 2.45) + vent(F, 3.95, .75, 2.45) + [slab(1.0, 2.5, -.5, -.03, 0, 1.45, "#8d9aa4"), slab(.95, 2.55, -.55, -.03, 1.45, 1.52, shade), on(wall(2.5, -.5, 1.0), .74, .76, .1, 1.4, shade, out=.015)]
    b += vent(R, 1.15, 1.05, 2.4) + vent(R, 2.35, 1.0, 2.4) + steel_door(B, 3.1, 1.05, 2.15, 1) + vent(B, 2.75, .8, 2.4) + vent(B, 3.65, .8, 2.4)
    put("gugik-762992-671265", "Kremowa stacja transformatorowa na rozstaju, ul. Ludowa", "a cream transformer house on an island between two gravel lanes, seen in July 2012 from all four sides: grey-blue steel doors in three walls, pairs of slanted louvres above them, a cable cabinet beside the double door and a brown-capped parapet round three sides, the fourth draining to a gutter. Warning signs and the scribbles on the wall are left out.",
        [22.9989406, 53.8392697], 5.2, 5.4, colors(cream, "#4a4644", steel, "#5a5450", door=steel), b, cap=[.6, 4.6, .6, 4.8], seen="all four sides")

    put = writer(street, "ulica Kręta", "2024-08")
    red, tones, lid = "#5a3430", ("#5a3430", "#4f2d2a", "#653c37"), "#8f9698"
    F, L, R, B = wall(5.7), left(5.1), side(5.7, 5.1), back(5.7, 5.1)
    b = [slab(0, 5.7, 0, 5.1, LOW, 2.4, red)] + slope(-.45, 5.95, -.35, 5.3, 2.52, 2.42, "#5a5654", over=(0, 0), thick=.07) + [slab(-.5, 6.0, -.42, -.34, 2.38, 2.6, lid), slab(5.93, 6.01, -.4, 5.3, 2.32, 2.55, lid)] + planks(F, 0, 5.7, .05, 2.35, tones, wide=.16) + planks(L, 0, 5.1, .05, 2.35, tones, wide=.16) + planks(R, 0, 5.1, .05, 2.35, tones, wide=.16) + planks(B, 0, 5.7, .05, 2.35, tones, wide=.16)
    b += plankdoor(F, 2.0, 2.6, .05, 2.05, ("#47292a", "#3f2425", "#4f2e2e"), leaves=2) + lit(R, [(2.6, 1.0, 1.1, 1.8, 2)], "#4f2d2a", out=.06) + lit(B, [(2.8, 1.0, 1.1, 1.8, 2)], "#4f2d2a", out=.06)
    b += lane((6.6, -2.2), (6.6, 4.4), "pales", "#8a7460", None, None, 1.6, 2.2) + clump(1.5, -1.8, 2.2, .7, "#3f62a8", "#4a70b8")
    put("gugik-760883-672540", "Płaska szopa z bordowych desek, ul. Kręta", "a flat-roofed shed of dark maroon upright boards with a pale metal edge round the roof and a wide pair of gates to the yard, seen over the fences from three lanes. A pile under a blue sheet lies before it; the lower half of the right side, the left side and the back are guessed.",
        [22.9680448, 53.8517992], 5.7, 5.1, colors(red, "#5a5654", "#4f2d2a", "#4a2c29", door="#47292a"), b, cap=[.6, 5.1, .5, 4.6], seen="the upper part of the front and the right side")

    put = writer(street, "ulica Kręta", "2024-08")
    grey, lid, brown = "#b9b3a8", "#6a4a44", "#3f2f2d"
    F, L, R, B = wall(4.7), left(7.8), side(4.7, 7.8), back(4.7, 7.8)
    b = [body([(0, LOW), (4.7, LOW), (4.7, 3.45), (0, 4.1)], 0, 7.8, grey)] + slope(-.12, 5.15, -.55, 8.1, 4.15, 3.42, lid, "#5a3f3a", axis="t", over=(0, 0), step=.4, thick=.1) + [slab(5.1, 5.18, -.55, 8.1, 3.2, 3.5, brown)] + slope(-.12, 5.15, -.62, -.54, 3.98, 3.25, brown, axis="t", over=(0, 0), thick=.22)
    b += garage(F, 2.3, 2.6, 2.35, brown, "#2f2322", n=8) + leaf(R, 6.3, .95, .1, 2.1, brown) + pipes([(4.8, 7.6)], 3.3, "#6a4038") + stack(3.4, 5.8, 3.5, 4.4, "#7a5a50", .25, .25) + lit(B, [(3.1, .75, 1.4, 2.7, 1)], WHITE) + [on(B, .02, .5, 2.6, 3.5, "#5a3a30", out=.05)]
    b += [on(L, .3, 7.5, 0, .3, "#8f897e", out=.02)] + cypress(6.4, 1.6, 1.8, 3.6) + cypress(6.5, 3.4, 1.8, 3.7) + clump(6.3, 7.4, 2.2, 3.0, "#6a8a3c", "#789848")
    put("gugik-760930-672508", "Szary garaż pod brązową blachą, ul. Kręta", "a tall narrow garage of rough grey render with a brown sectional door; the brown sheet roof falls to the right and runs far out over the wall, where a plain brown door opens near the back; a white window looks out of the rear wall (June 2019). The left wall stands against the neighbour's shed.",
        [22.9687296, 53.8515047], 4.7, 7.8, colors(grey, lid, WHITE, "#8f897e", door=brown), b, cap=[.6, 4.1, .6, 7.2], seen="the front, the right side and the back")

    put = writer(street, "ulica Bolesława Limanowskiego", "2012-07")
    drab, red, seam, white, brown, orange = "#a5977f", "#a8505a", "#8f424b", "#dcdcd6", "#4a3330", "#a5603a"
    F, L, R, B = wall(12.0), left(5.7), side(12.0, 5.7), back(12.0, 5.7)
    b = [across(0, 12.0, [(0, LOW), (5.7, LOW), (5.7, 4.3), (0, 3.25)], drab)] + slope(-.2, 12.2, -.45, 5.8, 3.2, 4.4, red, seam, over=(0, 0), step=1.1) + [slab(-.2, 12.2, -.52, -.44, 3.0, 3.22, brown), on(F, 0, 12.0, 2.45, 2.72, white, out=.04), on(R, 0, 5.7, 2.45, 2.72, white, out=.04)]
    b += leaf(F, .55, .85, .1, 2.1, orange, None, ((.18, .82, .7, .93),)) + leaf(F, 2.3, .85, .1, 2.1, brown, "#c9c0ac", ((.18, .82, .7, .93),)) + [on(F, 3.1, 5.2, .1, 2.15, brown, out=.05), on(F, 4.13, 4.17, .1, 2.15, "#2f201e", out=.065), on(F, 3.0, 5.3, 2.15, 2.25, "#c9c0ac", out=.05)] + [on(F, a + .22 * k, a + .18 + .22 * k, 1.7, 2.03, "#4d575c", out=.07) for a in (3.2, 4.25) for k in range(4)]
    b += lit(F, [(3.15, .95, 2.78, 3.1, 1), (6.3, .8, 2.78, 3.1, 1), (8.2, 1.1, 1.1, 2.0, 2), (10.4, 1.1, 1.1, 2.0, 2)], brown) + lit(R, [(2.8, 1.1, 1.1, 2.0, 2)], brown) + lit(L, [(2.8, 1.1, 1.1, 2.0, 2)], brown) + stack(6.9, 4.6, 4.0, 5.2, "#a5583f", .45, .45, pattern="brick") + [slab(.5, .62, .4, .52, 3.3, 4.3, "#8f8f8c")]
    b += clump(1.4, -.6, 2.2, .7, "#5d8a34", "#6d9a40") + [slab(5.6, 5.95, -.5, -.15, 0, .8, "#a5704a")] + [slab(0, 7.4, -.9, 0, 0, .1, "#b5b0a5")]
    put("439594777", "Garaż pod czerwoną blachą w ogrodzie, ul. Limanowskiego 31", "a low garage building at the end of a garden, seen over a fence in July 2012: drab render with a white band under the eave, an orange door, a brown one and a pair of brown gates with a row of little panes, red seamed sheet and a brick chimney. The right half, behind an apple tree, the sides and the back are guessed. An earlier model had put the neighbouring black shed here.",
        [22.9991965, 53.8371071], 12.0, 5.7, colors(drab, red, brown, "#8f8472", door=brown, chimney="#a5583f"), b, cap=[.6, 11.4, 1, 5], seen="the left half of the front")


def gardens(street):
    """A sheet garage on Kwaśna, the cabin on Waryńskiego, a pumping station on Myśliwska, buildings by the Netta, shelters on Pagórek and Piaskowa."""
    put = writer(street, "ulica Kwaśna", "2024-09")
    tin, shade, sheet, rib, tan = "#6d7672", "#58605d", "#aab6bd", "#93a0a8", "#a5835c"
    F, L, R, B = wall(5.2), left(3.9), side(5.2, 3.9), back(5.2, 3.9)
    b = [across(0, 5.2, [(0, LOW), (3.9, LOW), (3.9, 2.1), (1.95, 2.72), (0, 2.1)], tin)] + slope(-.12, 5.35, -.2, 1.95, 2.08, 2.78, sheet, rib, over=(0, 0), step=.2) + slope(-.12, 5.35, 1.95, 4.1, 2.78, 2.08, sheet, rib, over=(0, 0), step=.2)
    b += [on(q, .2 * k, .2 * k + .05, .05, 2.05, shade, out=.02) for q, n in ((F, 5.2), (B, 5.2), (L, 3.9)) for k in range(1, int(n / .2))] + [face(R, [(0, 0), (3.9, 0), (3.9, 2.08), (1.95, 2.7), (0, 2.08)], tan, out=.02)] + [on(R, .2 * k, .2 * k + .05, .05, 2.1, "#8f6f4c", out=.035) for k in range(1, 19)]
    b += [on(L, .15, .85, .05, 1.95, "#23272a", out=.05), on(L, 1.3, 1.34, .05, 2.0, "#3b4140", out=.05), on(L, 3.6, 3.64, .05, 2.0, "#3b4140", out=.05), on(L, 1.3, 3.64, 2.0, 2.04, "#3b4140", out=.05), on(L, 1.42, 1.5, 1.6, 1.8, "#c9cdcc", out=.06)] + [q for k in range(6) for q in clump(-1.2 + 1.5 * k, -2.6, 1.9, 1.25, *(("#6d8a34", "#8a9a3c") if k % 3 else ("#a59a3c", "#b5a848")))]
    put("gugik-761151-671629", "Blaszany garaż za żywopłotem, ul. Kwaśna", "a garage of ribbed galvanised sheet with a very low double roof, behind a golden hedge: a wide sliding gate and an open doorway in the left end, the right end in ochre sheet, a plain wall to the street, as the pictures from three places show. The back is guessed.",
        [22.9713352, 53.8434652], 5.2, 3.9, colors(tin, sheet, WHITE, shade, door=shade), b, cap=[.6, 4.6, .5, 3.4], seen="the front and both ends")

    put = writer(street, "ulica Ludwika Waryńskiego", "2024-09")
    pale, joint, sheet, rib, brown, red = "#c5c7c4", "#a3a5a2", "#d5d8d8", "#b9bdbd", "#4f3a34", "#6a3a30"
    F, L, R, B = wall(7.0, 0, 2.3), ((2.3, 5.4), (2.3, 0)), side(7.0, 5.4), back(7.0, 5.4, 2.3)
    b = [body([(2.3, LOW), (7.0, LOW), (7.0, 3.15), (4.65, 4.3), (2.3, 3.05)], 0, 5.4, pale)] + slope(-.1, 4.65, -.45, 5.65, 1.88, 4.4, sheet, rib, axis="t", over=(0, 0), step=.5) + slope(4.65, 7.45, -.45, 5.65, 4.4, 2.95, sheet, rib, axis="t", over=(0, 0), step=.5) + slope(-.1, 4.65, -.5, -.44, 1.72, 4.26, "#e4e6e4", axis="t", over=(0, 0), thick=.16) + slope(4.65, 7.45, -.5, -.44, 4.26, 2.8, "#e4e6e4", axis="t", over=(0, 0), thick=.16)
    b += [q for r, n, h in ((F, 4.7, 17), (R, 5.4, 19)) for q in joints(r, 0, n, [.16 * k for k in range(1, h)], joint, .012, .018)] + [on(F, 0, 4.7, 2.72, 2.82, "#dfe1de", out=.05)] + [on(F, .16 * k, .16 * k + .02, 2.85, 2.95 + 1.1 * (1 - abs(.16 * k - 2.35) / 2.35), joint, out=.015) for k in range(2, 28)] + [on(F, 0, .1, .05, 2.75, "#dfe1de", out=.05), on(F, 4.6, 4.7, .05, 2.75, "#dfe1de", out=.05)]
    b += lit(F, [(1.05, 1.4, .95, 2.4, 2), (3.9, 1.4, .95, 2.4, 2)], WHITE) + [on(F, .3, 1.8, .87, .95, red, out=.12), on(F, 3.15, 4.65, .87, .95, red, out=.12)] + leaf(F, 2.48, .98, .1, 2.25, brown, "#e4e4de") + [on(F, 2.1 + .42 * i, 2.42 + .42 * i, .25 + .5 * j, .62 + .5 * j, "#5f463e", out=.08) for i in range(2) for j in range(4)] + [on(F, 2.4, 2.58, 2.5, 2.68, "#c9b48a", out=.1), on(F, 1.52, 1.68, 3.05, 3.4, "#a5683a", out=.1)]
    b += posts([(.15, .1), (.15, 5.2), (2.2, .1)], 1.95, red, .12) + lattice((.15, .1), (2.2, .1), .9, 1.9, red, step=.22) + [slab(.15, 2.2, .05, .15, .05, .9, "#5a2f28")] + levels(L, 0, 5.4, .05, 2.8, (red, "#5f3329", "#74433a"), wide=.16) + [slab(1.2, 1.9, .6, 1.2, 0, 1.1, "#a5503c")]
    b += lit(R, [(2.7, 1.1, 1.0, 2.2, 2)], WHITE) + lit(B, [(2.3, 1.2, 1.0, 2.2, 2)], WHITE) + clump(1.0, -1.4, 1.8, 1.7, "#5d8040", "#6d9048") + tree(6.8, -2.0, 2.2, .7, 3.4, ("#8a9a48", "#98a856", "#7c8c3c")) + cypress(5.0, -4.0, .8, 2.6) + cypress(3.0, -4.0, .8, 2.8) + clump(7.6, -.8, 1.5, 1.2, "#5a9a3c", "#68a848")
    put("gugik-763415-670909", "Jasny domek z długim okapem, ul. Waryńskiego", "a tiny cabin in pale grey siding, level below and upright in the gable: a dark brown panelled door between two broad white windows, a little lamp over each, and a white sheet roof whose left slope runs on down over an open wood store with a red lattice. Seen from three places in September 2024; the right side and the back are guessed.",
        [23.0050613, 53.8358926], 7.0, 5.4, colors(pale, sheet, WHITE, "#a9aba8", door=brown), b, cap=[2.9, 6.4, .5, 4.9], seen="the front and the left slope")

    put = writer(street, "ulica Myśliwska", "2024-09")
    white, brown, steel, lid = "#ecebe6", "#5f3a34", "#7d8288", "#4a4644"
    F, L, R, B = wall(5.5), left(5.2), side(5.5, 5.2), back(5.5, 5.2)
    louvre = lambda q, s, w, y, h: [on(q, s - w / 2, s + w / 2, y, y + h, brown, out=.06)] + joints(q, s - w / 2 + .03, s + w / 2 - .03, [y + .08 + .1 * k for k in range(int((h - .05) / .1))], "#492b27", .075, .025)
    b = [slab(0, 5.5, 0, 5.2, LOW, 3.0, white), slab(-.06, 5.56, -.06, 5.26, 3.0, 3.07, lid)] + louvre(F, 4.0, 2.2, 2.35, .42) + louvre(L, .8, .75, 2.3, .4) + louvre(L, 1.7, .75, 2.3, .4) + louvre(R, 4.1, 1.5, 2.3, .4)
    b += [on(F, 3.2, 4.75, .1, 2.2, steel, out=.05), on(F, 3.96, 3.99, .1, 2.2, "#5d6268", out=.065), on(L, .75, 1.7, .1, 2.15, steel, out=.05), on(L, 1.0, 1.35, 1.5, 1.9, "#3a5a9a", out=.065)] + leaf(B, 2.6, .95, .1, 2.1, steel) + clump(2.85, -.7, 1.1, 1.9, "#5d8a34", "#6d9a40")
    put("gugik-763219-671068", "Biała przepompownia, ul. Myśliwska", "a white flat-roofed pumping station with brown louvres high on three walls, a grey steel double door in the front and another door on the left side, a bush of bindweed at the front. Signs and the clothes container before it are left out. The back is guessed.",
        [23.0022240, 53.8373908], 5.5, 5.2, colors(white, lid, steel, "#b5b3ac", door=steel), b, cap=[.6, 4.9, .6, 4.6], seen="the front and both sides")

    put = writer(street, "ulica Nad Nettą", "2024-08")
    pale, lid, plank = "#c9c4b8", "#8f897f", ("#6a5a4c", "#5f5044", "#756556")
    F, L, R = wall(9.3), left(3.5), side(9.3, 3.5)
    b = [across(0, 9.3, [(0, LOW), (3.5, LOW), (3.5, 2.85), (0, 2.1)], pale)] + slope(-.35, 9.5, -.5, 3.5, 2.05, 3.0, lid, "#78726a", over=(0, 0), step=1.0) + [slab(-.35, 9.5, 1.2, 1.28, 2.5, 2.58, "#a09a90")] + [on(F, 0, 9.3, 1.75, 2.1, "#5f574e", out=.04)]
    b += [on(F, a, a + w, .05, 1.75, c, out=.05) for a, w, c in ((.2, 1.9, "#d9d6cc"), (2.3, 1.6, "#bdb8aa"), (4.1, 1.5, "#d5d2c8"), (7.4, 1.6, "#bdb8aa"))] + [on(F, 5.8, 7.2, .05, 1.6, "#4a8a7a", out=.05)] + planks(L, 0, 3.5, .05, 2.1, plank, wide=.18) + planks(R, 0, 3.5, .05, 2.1, plank, wide=.18)
    b += net((-.6, -1.6), (10.0, -1.6), "#8a5a48", high=1.35, gap=2.5) + clump(1.4, -.8, 1.7, 1.4, "#7a8a40", "#889a4c") + clump(4.6, -.8, 1.2, 1.2, "#6d8a48", "#7d9a55") + tree(8.6, -.9, 2.8, .3, 3.6, ("#4a6a34", "#567840", "#40602c"))
    put("gugik-761087-673076", "Przybudówka pod starym eternitem, ul. Nad Nettą 24", "a low lean-to along the side of a tall unrendered house by the river: patched pale walls with a sheet of green, a roof of old grey asbestos-cement slabs, a rusty mesh fence before it. A bush hides the right third; that part and both ends are guessed.",
        [22.9715549, 53.8565011], 9.3, 3.5, colors(pale, lid, WHITE, "#a39d90", door="#4a8a7a"), b, cap=[.6, 8.7, .5, 3], seen="the left two thirds of the front")

    put = writer(street, "ulica Nadrzeczna", "2024-08")
    tin, shade, roof, rib, cloth = "#a3aaad", "#878f93", "#6d757c", "#596168", "#d9d2ae"
    F, L, R, B, W = wall(4.7, .2), ((.1, 5.2), (.1, .2)), ((4.6, .2), (4.6, 5.2)), back(4.6, 5.2, .1), back(4.7, 8.4)
    b = [slab(.1, 4.6, .2, 5.2, LOW, 2.55, tin), slab(.5, 4.3, 5.2, 8.3, LOW, 2.3, "#8a7360"), tent([(-.45, -.35), (5.15, -.35), (5.15, 5.75), (-.45, 5.75)], [(2.3, 2.6), (2.4, 2.9)], 2.5, 3.85, roof, under=shade)] + slope(.2, 4.6, 5.6, 8.6, 2.75, 2.35, "#8a8e90", "#74797c", over=(0, 0), step=.4)
    b += [on(q, .15 * k, .15 * k + .04, .05, 2.5, shade, out=.02) for q, n in ((F, 4.6), (R, 5.0), (B, 4.5), (L, 5.0)) for k in range(1, int(n / .15))]
    b += [on(F, .75, 3.55, .55, 2.35, "#8a9296", out=.05)] + lit(F, [(1.45, 1.2, .65, 2.3, 1), (2.85, 1.2, .65, 2.3, 1)], tin, out=.06, glass="#b9b79a") + [on(F, 1.0, 1.5, .7, 2.25, cloth, out=.12), on(F, 3.0, 3.3, .7, 2.25, cloth, out=.12)] + lit(R, [(1.6, 1.5, 1.2, 2.25, 1)], tin, glass=cloth) + leaf(R, 4.0, .85, .1, 2.05, "#6a4a3c")
    b += planks(((4.3, 5.2), (4.3, 8.3)), 0, 3.1, .05, 2.2, ("#8a6a50", "#7d5f48", "#977760"), wide=.2) + planks(((.5, 8.3), (.5, 5.2)), 0, 3.1, .05, 2.2, ("#8a6a50", "#7d5f48", "#977760"), wide=.2) + lit(L, [(2.6, 1.3, 1.0, 2.2, 2)], tin) + net((-3.0, -2.4), (6.6, -2.4), "#a5654a", high=1.4, gap=2.6) + clump(5.4, 2.8, 1.5, 2.3, "#6d9a48", "#7daa55") + clump(5.6, 5.4, 1.8, 2.4, "#6d9a48", "#7daa55") + clump(5.4, .2, 1.4, .9, "#5d8040", "#6d9048")
    put("gugik-761083-673060", "Letnia altana z szarej blachy, ul. Nadrzeczna 137", "a square summer house in a corner garden: walls of upright grey sheet, tall glazed panels with old yellow curtains in front, one wide window on the right side and a dark hipped sheet roof with a scalloped edge that comes to a point; a lower shed of boards behind it under climbing plants. The left side and the back are guessed.",
        [22.9714312, 53.8563482], 4.7, 8.4, colors(tin, roof, tin, shade, door="#6a4a3c"), b, cap=[.7, 4, .7, 4.8], seen="the front and the right side")

    put = writer(street, "ulica Pagórek", "2024-09")
    wood, dark, pine, tones, red = "#7a4a3a", "#3a3d42", "#c9a57a", ("#c9a57a", "#bd986c", "#d3b188"), ("#7a4438", "#6f3c31", "#854d40")
    F, L, R, B, E = wall(4.7), left(8.5), side(4.7, 8.5), back(4.7, 8.5), wall(4.7, 4.0)
    b = slope(-.45, 5.0, -.4, 8.8, 2.38, 3.12, dark, "#2d3035", axis="t", over=(0, 0), step=.35, thick=.1) + [slab(4.98, 5.06, -.4, 8.8, 2.92, 3.24, dark)] + slope(-.45, 5.0, -.46, -.4, 2.24, 2.98, dark, axis="t", over=(0, 0), thick=.24) + [body([(0, LOW), (4.7, LOW), (4.7, 3.0), (0, 2.35)], 4.0, 8.5, pine)]
    b += levels(R, 4.0, 8.5, .05, 2.95, tones, wide=.13) + boards(E, [(0, .05), (4.7, .05), (4.7, 2.95), (0, 2.3)], tones, wide=.13, level=True) + levels(L, 0, 4.5, .05, 2.3, tones, wide=.13) + boards(B, [(0, .05), (4.7, .05), (4.7, 2.3), (0, 2.95)], tones, wide=.13, level=True) + leaf(E, 1.6, .95, .1, 2.05, wood) + posts([(.1, .1), (4.58, .1), (.1, 2.2), (4.58, 3.9)], 2.4, wood, .16) + [slab(4.5, 4.66, .02, .18, 2.4, 2.95, wood), slab(4.5, 4.66, 0, 4.0, 2.72, 2.9, wood), slab(0, .16, 0, 4.0, 2.2, 2.38, wood), slab(4.5, 4.66, 3.82, 3.98, 2.4, 2.9, wood)]
    b += [slab(4.52, 4.64, .2 + .17 * k, .4 + .17 * k, 1.7 + .17 * k, 1.9 + .17 * k, wood) for k in range(6)] + [slab(4.72, 4.8, -1.2, 3.95, .05, 1.45, red[0])] + levels(((4.8, -1.2), (4.8, 3.95)), 0, 5.15, .05, 1.45, red, wide=.12) + net((5.0, -4.0), (4.9, -1.3), "#7a6a58", high=1.5, gap=1.4) + [slab(4.8, 4.86, -4.0, -1.3, .05, 1.5, "#8a7a66")]
    put("gugik-762874-670497", "Nowa wiata z jasnych desek, ul. Pagórek", "a new car shelter under one dark sheet slope: brown timber posts with a long brace, a closed store of fresh pine level boards in its rear half and a red-brown board screen along the drive. The left side and the back, behind trees, are guessed.",
        [22.9964344, 53.8324810], 4.7, 8.5, colors(pine, dark, wood, "#a58a68", door=wood), b, cap=[.6, 4.1, 4.5, 8], seen="the front and the right side")

    put = writer(street, "ulica Piaskowa", "2019-06")
    maroon, shade, wood, brick, iron = "#8a2f44", "#74253a", "#8a5a3c", "#a5553c", "#2f2f33"
    F, R, B, I = wall(3.5, .6), side(3.5, 11.4), back(3.5, 11.4), ((.02, 11.3), (.02, 7.0))
    b = slope(-.4, 3.65, -.25, 11.6, 2.28, 3.0, maroon, shade, axis="t", over=(0, 0), step=.3) + [slab(3.62, 3.72, -.25, 11.6, 2.78, 3.1, shade)] + slope(-.4, 3.65, -.31, -.25, 2.14, 2.86, shade, axis="t", over=(0, 0), thick=.24) + [slab(3.38, 3.5, .5, 11.4, LOW, 2.85, maroon), body([(1.7, LOW), (3.5, LOW), (3.5, 2.85), (1.7, 2.55)], .6, .75, maroon), body([(0, LOW), (3.5, LOW), (3.5, 2.85), (0, 2.25)], 11.25, 11.4, maroon), slab(3.3, 3.38, .75, 11.25, 0, 2.8, "#a5734a")]
    b += [on(R, .5 + .18 * k, .55 + .18 * k, .05, 2.8, shade, out=.02) for k in range(1, 61)] + [on(F, 1.75 + .18 * k, 1.8 + .18 * k, .05, 2.5 + .03 * k, shade, out=.02) for k in range(10)] + [on(B, .1 + .18 * k, .15 + .18 * k, .05, 2.2, shade, out=.02) for k in range(18)] + posts([(.05, .3), (.05, 3.8), (.05, 7.2), (.05, 11.2)], 2.25, wood, .16) + [slab(-.03, .13, .2, 11.3, 2.05, 2.25, wood)] + [slab(0, .06, 7.3, 11.1, .1, 2.0, "#6a4f48")]
    b += [slab(.05 + .16 * k, .23 + .16 * k, .22, .36, 1.4 + .16 * k, 1.6 + .16 * k, wood) for k in range(6)] + [q for t in (-.4, 3.9) for q in (slab(t - .2, t + .2, -1.4, -1.0, 0, 1.75, brick), slab(t - .26, t + .26, -1.46, -.94, 1.75, 1.85, "#b5654a"))] + [slab(-.2, 3.7, -1.3, -1.1, 0, .4, brick)] + grid(((-.2, -1.2), (3.7, -1.2)), 0, 3.9, .4, 1.1, "iron", iron)
    put("gugik-759749-672515", "Bordowa wiata z blachy, ul. Piaskowa 12", "a long narrow car shelter in maroon ribbed sheet: a closed wall with a row of thujas towards the neighbour, as the picture shows, an open side on timber posts towards the house, pine boards inside, brick piers with an iron fence before it. The rear end is guessed.",
        [22.9508641, 53.8521024], 3.5, 11.4, colors(maroon, maroon, wood, shade, door=wood), b, cap=[2.4, 2.6, 11.28, 11.36], seen="the front and both long sides")

    put = writer(street, "ulica Piwna", "2024-09")
    old, tones, lid = "#5f4a40", ("#5f4a40", "#53403a", "#6b554a", "#776256"), "#a9b0b2"
    F, L, R, B = wall(8.8), left(4.7), side(8.8, 4.7), back(8.8, 4.7)
    b = pent(0, 8.8, 0, 4.7, 2.65, 3.05, old, lid, "#949b9e", over=(.15, .25), step=.7) + planks(F, 0, 8.8, 1.1, 2.6, tones, wide=.17, ragged=.05) + [on(F, 0, 8.8, .02, 1.1, "#a39e94", out=.03), on(F, 4.9, 7.6, .9, 1.15, "#c5c0b4", out=.05)] + planks(L, 0, 4.7, .05, 2.6, tones, wide=.2) + planks(R, 0, 4.7, .05, 2.6, tones, wide=.2) + planks(B, 0, 8.8, .05, 2.95, tones, wide=.2) + plankdoor(B, 2.6, 2.0, .05, 2.1, tones, leaves=2, out=.06) + lit(B, [(6.4, .9, 1.2, 1.9, 2)], "#7a6a5c", out=.06)
    b += net((-.6, -1.2), (9.6, -1.2), "#c9cdce", high=1.6, gap=2.5) + [q for t, d, w, h in ((-.4, -.5, 1.3, 3.8), (1.4, -.5, 1.4, 2.6), (2.9, -.4, 1.5, 2.9), (4.6, -.5, 1.5, 1.8), (6.4, -.5, 1.6, 1.9)) for q in clump(t, d, w, h, "#4f7a34", "#5f8a40")] + tree(8.6, -.6, 3.4, .8, 4.6, ("#4a7a34", "#578840", "#3f6c2c"))
    put("gugik-762995-671698", "Szopa zarośnięta winem, ul. Piwna", "an old shed of dark upright boards on a pale block base under a sheet slope, half lost behind a mesh fence, vines and a maple. Only the upper half of the street wall can be seen, without an opening; the ends and the back are guessed.",
        [22.9993529, 53.8431511], 8.8, 4.7, colors(old, lid, "#7a6a5c", "#a39e94", door=old), b, cap=[.6, 8.2, .5, 4.2], seen="the upper half of the front")


def corners(street):
    """The purple cabin on Polna, timber sheds and garages of Retmańska, Rosiczkowa, Sarnia and Konarskiego, a transformer house on Stawy, Widłakowa and Wiklinowa."""
    put = writer(street, "ulica Polna", "2024-09")
    grey, tones, plum, ptones, violet, lid, dark = "#6f6259", ("#6f6259", "#645850", "#7b6d63"), "#4f4048", ("#4f4048", "#463941", "#584851"), "#7d5f96", "#4a4a4e", "#33292a"
    F, L, R, B, Y = wall(3.3), left(8.0), side(3.3, 8.0), back(3.3, 8.0), ((4.15, 3.9), (4.15, 5.6))
    b = [body([(0, LOW), (3.3, LOW), (3.3, 3.05), (0, 2.6)], 0, 8.0, grey), body([(3.3, LOW), (4.15, LOW), (4.15, 2.15), (3.3, 2.4)], 3.9, 5.6, plum), slab(3.3, 4.25, 5.7, 7.95, LOW, 2.15, violet)] + slope(-.3, 3.45, -.45, 8.2, 2.56, 3.13, lid, "#3b3b3f", axis="t", over=(0, 0), step=.3) + slope(-.3, 3.45, -.52, -.44, 2.38, 2.95, "#6a5a50", axis="t", over=(0, 0), thick=.24) + slope(3.3, 4.75, 2.9, 5.7, 2.62, 2.15, "#6a6460", "#5a5450", axis="t", over=(0, 0), step=.3) + [slab(3.3, 4.32, 5.65, 8.0, 2.15, 2.22, "#3b3040")]
    b += [slab(.15 + 1.62 * i, .15 + 1.62 * i + 1.52, .4 + 1.06 * j, .4 + 1.06 * j + 1.0, 2.72 + .246 * i, 2.78 + .246 * i, "#2c3140") for i in range(0) for j in range(7)] + panels(.05, 3.2, .3, 7.8, 2.7, 3.17, 7, axis="t", rows=2)
    b += boards(F, [(0, .05), (3.3, .05), (3.3, 2.98), (0, 2.55)], tones, wide=.19, level=True) + levels(L, 0, 8.0, .05, 2.55, tones, wide=.19) + planks(R, 0, 8.0, .05, 3.0, ptones, wide=.2) + planks(B, 0, 3.3, .05, 2.6, tones, wide=.2)
    b += [on(F, 1.35, 2.45, 1.35, 2.0, dark, out=.07), on(F, 1.45, 2.35, 1.42, 1.93, "#8d979b", out=.09)] + [q for s, w, y0, y1 in ((1.15, .75, 1.15, 1.95), (3.1, .95, .35, 2.0), (6.3, 1.1, .35, 2.05)) for q in lit(L, [(s, w, y0, y1, 1)], WHITE, out=.07) + [on(L, s - w / 2 - .2, s + w / 2 + .2, y1 + .06, y1 + .2, dark, out=.1)]]
    b += lit(R, [(1.45, .95, .3, 2.15, 1), (3.35, .75, 1.1, 2.0, 1)], WHITE, out=.07, glass="#a58aa8") + lit(Y, [(.85, 1.15, .3, 1.95, 1)], WHITE, glass="#a58aa8") + [slab(3.33, 3.65, 1.95, 2.95, 2.3, 2.95, "#e4e4e0"), on(((3.65, 1.95), (3.65, 2.95)), .08, .62, .06, .58, "#5a5d60", out=.02)] + [on(((4.25, 5.7), (4.25, 7.95)), 1.1, 1.13, .1, 2.05, "#5d4372", out=.02), on(((4.25, 5.7), (4.25, 7.95)), .98, 1.03, .9, 1.1, "#c9c4cc", out=.03)]
    b += pipes([(-.12, .15)], 2.5, "#5a3a30") + dish(-.35, .3, 2.75, .36, line=L) + lane((-.9, -1.0), (4.4, -1.0), "iron", "#2f2b2c", None, None, 1.25, 1.8) + [q for t, d in ((-1.0, 2.0), (-1.0, 3.4), (-1.0, 5.4)) for q in clump(t, d, 1.0, .9, "#7a9a48", "#c06a8a")]
    put("gugik-761252-671410", "Fioletowo-szary domek z paneli i desek, ul. Polna", "a tiny cabin with a character of its own: weathered level boards with tall white windows on the left, on the right a plum-coloured wall of upright boards with a glazed door, a little bay with a big window and a violet closet, an air conditioner under the eave and solar panels over the whole roof. All three sides are read off pictures of September 2024; the back stands against a wall.",
        [22.9727060, 53.8414406], 3.3, 8.0, colors(grey, lid, WHITE, "#5d524a", door=violet), b, cap=[.5, 2.8, .6, 7.4], seen="the front and both sides")

    put = writer(street, "ulica Retmańska", "2012-07")
    honey, tones, sheet, red = "#a9713a", ("#a9713a", "#9c6632", "#b57d46"), "#c5cbcd", "#7a3a30"
    F, C, L, R, B = wall(4.1, 0, 2.6), ((0, 3.7), (2.6, 0)), ((0, 10.5), (0, 3.7)), side(4.1, 10.5), back(4.1, 10.5)
    b = [prism([(2.6, 0), (4.1, 0), (4.1, 10.5), (0, 10.5), (0, 3.7)], LOW, 2.3, honey), prism([(2.45, -.35), (4.4, -.35), (4.4, 10.7), (-.35, 10.7), (-.35, 3.6)], 2.4, 2.5, sheet), prism([(2.55, -.12), (4.2, -.12), (4.2, 10.6), (-.12, 10.6), (-.12, 3.65)], 2.28, 2.4, "#8a5a30")]
    b += levels(F, 0, 1.5, .05, 2.28, tones, wide=.13) + levels(C, 0, 4.5, .05, 2.28, tones, wide=.13) + levels(L, 0, 6.8, .05, 2.28, tones, wide=.13) + levels(R, 0, 10.5, .05, 2.28, tones, wide=.13) + levels(B, 0, 4.1, .05, 2.28, tones, wide=.13)
    b += [on(L, 3.0, 4.1, .05, 2.05, "#2b2320", out=.055), on(L, 4.7, 5.5, .05, 2.05, "#33302a", out=.055), on(L, 4.15, 4.25, .05, 2.1, red, out=.07), on(L, 5.5, 5.6, .05, 2.1, red, out=.07), on(L, 4.6, 4.7, .05, 2.1, red, out=.07), slab(-.8, -.05, 6.35, 6.42, .05, 2.0, red), slab(-.35, .1, 5.1, 5.7, .05, 1.2, "#4f8a5a")] + lit(L, [(1.4, .9, 1.1, 1.8, 2)], red, out=.055) + lit(B, [(2.0, 1.0, 1.1, 1.9, 2)], red, out=.055)
    b += lane((-1.2, 2.4), (1.9, -1.0), "pales", "#5a5048", None, None, 1.4, 1.8) + lane((1.9, -1.0), (4.6, -1.0), "pales", "#5a5048", None, None, 1.4, 1.8) + [slab(-1.5, -1.42, 2.6, 6.6, .1, 1.35, "#5d5a4e")] + thujas((-1.8, 7.2), (-1.8, 11.0), 4, 1.5, 2.3, ("#5d7a3c", "#6a8846", "#526c34"))
    put("gugik-762851-671370", "Miodowy domek z desek na rogu, ul. Retmańska", "a flat-roofed shed of honey-coloured level boards that follows the bend of the lane with a slanting corner; two openings with red posts on the garden side, a pale corrugated roof and a dark picket fence; seen in July 2012. The hedge hides the rest of the garden side; the right side, against a wall of blocks, and the back are guessed.",
        [22.9968066, 53.8402656], 4.1, 10.5, colors(honey, sheet, red, "#8a5a30", door=red), b, cap=[1.4, 3.9, 3.8, 10], seen="the front, the slanting corner and a part of the left side")
    ochre, brown, roof = "#d59a55", "#4a2f2c", "#5f3f3a"
    F, L, R, B = wall(4.3), left(8.3), side(4.3, 8.3), back(4.3, 8.3)
    b = [body([(0, LOW), (4.3, LOW), (4.3, 2.65), (0, 4.1)], 0, 8.3, ochre)] + slope(-.12, 5.0, -.25, 8.5, 4.18, 2.46, roof, "#4f3430", axis="t", over=(0, 0), step=.4, thick=.1) + slope(-.12, 5.0, -.31, -.25, 4.02, 2.3, brown, axis="t", over=(0, 0), thick=.22) + garage(F, 2.05, 2.6, 2.3, brown, "#38221f", n=8)
    b += lit(R, [(2.6, 1.0, 1.1, 2.0, 2), (5.8, 1.0, 1.1, 2.0, 2)], "#5a3a30") + lit(B, [(2.1, 1.0, 1.3, 2.2, 2)], "#5a3a30") + pipes([(4.4, .1)], 2.5, brown) + [on(L, .2, 8.1, 0, .3, "#b07f45", out=.02)]
    put("gugik-762810-671329", "Pomarańczowy garaż ze skośnym dachem, ul. Retmańska", "an ochre garage with a steep single slope that falls to the right and a wide dark brown gate; seen in July 2012. A walnut tree hides the high left wall, which stands at the edge of the plot; the right side and the back are guessed.",
        [22.9962654, 53.8399646], 4.3, 8.3, colors(ochre, roof, "#5a3a30", "#b07f45", door=brown), b, cap=[.6, 3.7, .6, 7.7], seen="the front")

    put = writer(street, "ulica Rosiczkowa", "2024-08")
    rust, tones, red, tile, dark, tar = "#8a4f3a", ("#8a4f3a", "#7f4734", "#955843"), "#8f4236", "#a3473c", "#3a2f2b", "#4a4240"
    R = ((3.2, 0), (3.2, 11.0))
    b = [slab(3.05, 3.2, .1, 2.6, LOW, 1.95, rust), slab(0, 3.2, 2.5, 2.65, LOW, 2.0, rust), slab(0, .15, .1, 11.0, LOW, 2.2, rust)] + slope(-.3, 3.45, -.35, 2.8, 1.85, 2.15, tile, "#8d3c32", over=(0, 0), step=.25) + slope(-.2, 3.6, 2.6, 11.2, 2.55, 2.42, tar, over=(0, 0), thick=.1) + planks(R, .1, 2.6, .05, 1.9, tones, wide=.12) + posts([(.15, .15), (1.6, .15)], 1.9, "#6a3f30", .12)
    b += levels(wall(3.05, 2.48), 0, 3.05, .05, 1.9, tones, wide=.14) + [slab(0, 3.0, 5.9, 6.05, LOW, 2.4, rust), slab(.9, 3.25, 6.0, 8.4, LOW, 2.35, red)] + [on(R, 6.0 + .15 * k, 6.05 + .15 * k, .05, 2.3, "#7a362c", out=.07) for k in range(17)] + [on(R, 6.9, 6.93, .05, 2.1, dark, out=.085), on(R, 7.7, 7.73, .05, 2.1, dark, out=.085)] + [slab(0, 3.2, 10.85, 11.0, LOW, 2.35, rust)] + planks(((0, 11.0), (0, 0)), 0, 10.9, .05, 2.15, tones, wide=.2) + planks(back(3.2, 11.0), 0, 3.2, .05, 2.3, tones, wide=.2)
    b += posts([(3.1, 2.8), (3.1, 5.9), (3.1, 10.9)], 2.45, "#6a3f30", .1) + [slab(3.0, 3.1, 2.8, 5.9, 2.3, 2.42, "#6a3f30"), slab(3.2, 3.22, 3.3, 4.9, 1.05, 2.0, "#e4d9d2")] + [slab(3.19, 3.235, 3.4 + .33 * k, 3.6 + .33 * k, 1.2 + .3 * (k % 2), 1.45 + .3 * (k % 2), "#c0453c") for k in range(5)] + [slab(3.2, 3.22, 5.2, 5.5, 1.3, 2.0, "#4a9aa0"), slab(3.7, 4.0, 5.0, 5.3, 0, .35, "#6db04a"), slab(3.6, 3.9, 6.2, 6.5, 0, .35, "#e4e6e6"), slab(.6, 1.5, 9.0, 9.9, 0, 1.1, "#dfe3e4")]
    b += [slab(-1.0, -.4, -1.6, -1.0, 0, 1.15, "#5d8a48")] + lane((-.2, -1.6), (4.2, -1.6), "slats", "#4a4f52", None, None, 1.25, 2.2) + [slab(t, t + .35, -1.75, -1.4, 0, 1.4, "#d5d3cc") for t in (-.4, 1.9)]
    put("gugik-761315-670433", "Rząd komórek z praniem na sznurze, ul. Rosiczkowa", "a string of yard stores along a drive: a low board shed under red tile-pattern sheet, an open bay with washing on a line, a closet of red ribbed sheet, all under one tarred roof; a slatted grey fence with white brick posts in front. The washing is there because the picture of August 2024 shows it; the far end, the left side and the back are guessed.",
        [22.9727249, 53.8327002], 3.2, 11.0, colors(rust, tar, "#6a3f30", "#6a3f30", door=red), b, cap=[1.2, 1.6, 6.8, 7.8], seen="the front and the right side")

    put = writer(street, "ulica Sarnia", "2012-07")
    honey, tones, zinc, rail, sheet = "#c08a3e", ("#c08a3e", "#b38036", "#cb964a"), "#a5adb0", "#8a4a34", "#7a8a94"
    F, L, B = wall(5.3), left(6.1), back(5.3, 6.1)
    b = [body([(0, LOW), (5.3, LOW), (5.3, 3.0), (0, 2.55)], 1.6, 6.1, honey), body([(1.25, LOW), (5.3, LOW), (5.3, 3.0), (1.25, 2.65)], 0, 1.7, honey)] + slope(-.12, 5.4, -.15, 6.2, 2.66, 3.12, zinc, "#8f979a", axis="t", over=(0, 0), step=.5) + slope(-.12, 5.4, -.22, -.14, 2.5, 2.96, zinc, axis="t", over=(0, 0), thick=.24)
    b += boards(F, [(1.25, .05), (5.3, .05), (5.3, 2.95), (1.25, 2.6)], tones, wide=.15) + planks(L, 0, 4.5, .05, 2.5, tones, wide=.15) + planks(B, 0, 5.3, .05, 2.55, tones, wide=.15) + [slab(.02, .12, .02, .12, 0, 2.55, rail), slab(1.15, 1.25, .02, .12, 0, 2.62, rail), slab(.1, 1.2, .03, .11, .95, 1.03, rail), slab(.1, 1.2, .03, .11, 2.35, 2.43, rail), slab(.1, 1.2, .06, .1, .05, .95, sheet)] + [slab(.1 + .135 * k, .125 + .135 * k, .04, .08, 1.0, 2.38, rail) for k in range(1, 8)] + [slab(.1, 1.2, .04, .08, 1.0 + .17 * k, 1.025 + .17 * k, rail) for k in range(1, 8)]
    b += planks(wall(1.25, 1.58), 0, 1.25, .05, 2.5, (sheet, "#6f7f89", "#85949d"), wide=.2) + lit(L, [(2.2, .9, 1.1, 1.8, 2)], rail, out=.07) + lit(B, [(3.0, 1.0, 1.1, 1.9, 2)], rail, out=.07) + lane((-1.6, -.9), (5.2, -.9), "pales", "#4f3634", None, None, 1.15, 2.4)
    put("gugik-763124-670988", "Złota szopa z kratą, ul. Sarnia", "a shed of golden upright boards along a lane under a broad band of galvanised sheet that climbs to the right, its left corner cut open behind a red-brown lattice, a dark picket fence in front; seen in July 2012. Its right end stands against a neighbour's wall of blocks; the back is guessed.",
        [23.0006407, 53.8367459], 5.3, 6.1, colors(honey, zinc, rail, "#8a6430", door=rail), b, cap=[1.6, 5, 1.8, 5.8], seen="the front")

    put = writer(street, "ulica Stanisława Konarskiego", "2024-08")
    rust, shade, orange, tones, dark = "#9a4a38", "#823d2e", "#b5602f", ("#b5602f", "#a5552a", "#c26c38"), "#4a2c24"
    F, L, R, B = wall(4.9), left(4.6), side(4.9, 4.6), back(4.9, 4.6)
    b = [body([(0, LOW), (4.9, LOW), (4.9, 2.1), (0, 2.65)], 0, 4.6, rust)] + slope(-.2, 5.35, -.3, 4.9, 2.72, 2.12, "#a5523f", shade, axis="t", over=(0, 0), step=.2) + [face(F, [(a, .05), (a + .05, .05), (a + .05, 2.6 - .112 * a), (a, 2.6 - .112 * a)], shade, out=.02) for a in [.15 * k for k in range(1, 32)]] + [on(R, 0, 4.6, 1.8, 2.08, dark, out=.03)]
    b += levels(R, .06, 1.48, .05, 1.8, tones, wide=.1) + levels(R, 1.58, 3.0, .05, 1.8, tones, wide=.1) + levels(R, 3.1, 4.54, .05, 1.8, tones, wide=.1) + [on(R, a, a + .1, .05, 1.85, dark, out=.06) for a in (0, 1.48, 3.0, 4.5)] + [on(R, a, a + .05, .05, 1.8, "#8f4822", out=.075) for a in (.5, .95, 2.05, 2.5, 3.6, 4.05)] + planks(L, 0, 4.6, .05, 2.6, ("#9a4a38", "#8d4232"), wide=.2) + planks(B, 0, 4.9, .05, 2.05, ("#9a4a38", "#8d4232"), wide=.2) + plankdoor(B, 2.4, 1.0, .05, 1.95, ("#823d2e", "#74362a"))
    b += clump(-.8, -.6, 2.4, 2.6, "#5d7a3c", "#6d8a48") + lane((-1.4, -2.0), (6.0, -2.0), "iron", "#3b3634", None, None, 1.3, 2.4)
    put("gugik-760997-672973", "Szopa z rdzawej blachy i plecionki, ul. Konarskiego", "a shed of rust-red ribbed sheet by the pavement; its long side is made of orange garden panels woven of thin level boards, under a ribbed roof of the same red. The survey, older than the picture, shows the slope the other way; the picture is followed. The left side and the back are guessed.",
        [22.9700993, 53.8556283], 4.9, 4.6, colors(rust, "#a5523f", dark, shade, door=shade), b, cap=[.6, 4.3, .5, 4.1], seen="the front and the right side")

    put = writer(street, "ulica Stawy", "2012-07")
    white, steel, shade, zinc, dark = "#dedfda", "#7f837a", "#666a62", "#9aa3a6", "#4a4e4c"
    F, L, R, B = wall(4.2), left(4.8), side(4.2, 4.8), back(4.2, 4.8)
    b = [body([(0, LOW), (4.2, LOW), (4.2, 2.72), (2.1, 2.92), (0, 2.72)], 0, 4.8, white)] + slope(-.3, 2.1, -.35, 5.0, 2.74, 2.98, zinc, axis="t", over=(0, 0), thick=.12) + slope(2.1, 4.5, -.35, 5.0, 2.98, 2.74, zinc, axis="t", over=(0, 0), thick=.12) + [on(F, .3, 1.95, 2.52, 2.7, dark, out=.03), on(F, 2.3, 3.95, 2.52, 2.7, dark, out=.03)] + [on(F, a, a + .22, 0, 2.72, white, out=.12) for a in (0, 1.99, 3.98)] + [on(q, a, a + .22, 0, 2.7, white, out=.12) for q in (L, R) for a in (0, 2.3, 4.58)]
    b += [on(F, .3, 1.9, .1, 2.35, steel, out=.05), on(F, 1.09, 1.12, .1, 2.35, shade, out=.065)] + [q for a in (.36, 1.16) for q in joints(F, a, a + .68, [.2 + .08 * k for k in range(7)], shade, .065, .035)] + [slab(2.55, 3.85, -.55, -.12, 0, 1.25, steel), on(wall(3.85, -.55, 2.55), .64, .66, .1, 1.2, shade, out=.015)] + [on(R, .75, 1.8, .1, 2.15, steel, out=.05), on(R, 1.68, 1.76, .5, .65, dark, out=.07), on(R, 1.68, 1.76, 1.7, 1.85, dark, out=.07)] + [on(L, 1.0, 1.9, 2.2, 2.5, steel, out=.05), on(B, .5, 1.6, 2.2, 2.5, steel, out=.05), on(B, 2.6, 3.7, 2.2, 2.5, steel, out=.05)]
    b += [q for k in range(9) for q in clump(-.6 + .65 * k, -1.2 - .3 * (k % 2), .8, .5, "#6d9048", "#8aa05d")] + tree(-2.8, 1.4, 3.4, .8, 5.4, ("#4a6a40", "#56784a", "#406036"))
    put("gugik-762716-671517", "Biała stacja transformatorowa wśród sosen, ul. Stawy", "a white transformer house with pilasters and a very low double roof of sheet, seen in July 2012 from three places: a grey steel double door with louvres at its foot, a cable cabinet beside it, a single door on the right side. Warning signs and scribbles are left out. The left side and the back are guessed.",
        [22.9949724, 53.8416737], 4.2, 4.8, colors(white, zinc, steel, "#b5b6b0", door=steel), b, cap=[.6, 3.6, .6, 4.2], seen="the front and the right side")

    put = writer(street, "ulica Widłakowa", "2019-06")
    white, steel, rib, dark = "#e6e6e2", "#7d8fa0", "#5f7082", "#4a4c50"
    F, L, R, B = wall(4.6), left(5.8), side(4.6, 5.8), back(4.6, 5.8)
    b = gable(0, 4.6, 0, 5.8, 2.05, 3.05, 2.05, 2.3, white, steel, rib, f=.12, k=.15, l=.22, r=.22, step=.32, trim=dark) + [on(q, 0, n, 0, .55, dark, out=.03) for q, n in ((F, 4.6), (L, 5.8), (R, 5.8), (B, 4.6))] + [slab(-.24, -.16, -.1, 5.9, 1.88, 2.0, "#3b3d41"), slab(4.76, 4.84, -.1, 5.9, 1.88, 2.0, "#3b3d41")]
    b += [on(B, 1.0, 3.5, .05, 2.05, "#3f4248", out=.05), on(B, 2.24, 2.27, .05, 2.05, "#2b2d31", out=.065)] + [on(B, 1.08 + .2 * k, 1.1 + .2 * k, .1, 2.0, "#33363b", out=.06) for k in range(12)] + tree(6.6, 1.6, 3.0, .7, 4.6, ("#5a8a3c", "#689848", "#4e7c32")) + [slab(3.7, 4.3, 6.0, 6.6, 0, 1.0, "#33363b")]
    put("gugik-761866-670221", "Biały garażyk pod niebieskawą blachą, ul. Widłakowa", "a small tidy garage in white render on a graphite base under seamed blue-grey sheet, its dark double gate facing Wypusty; the gable towards Widłakowa and both long sides have no opening, as the pictures of June 2019 and August 2024 show.",
        [22.9809313, 53.8304673], 4.6, 5.8, colors(white, steel, dark, dark, door="#3f4248"), b, cap=[.6, 4, .6, 5.2], seen="all four sides")

    put = writer(street, "ulica Wiklinowa", "2024-09")
    pale, mesh, cream = "#dcd6cc", "#8f8a82", "#d9cfbd"
    b = [slab(-.4, 4.4, .02 + .62 * k, .12 + .62 * k, 2.62, 2.8, pale) for k in range(16)] + [slab(a, a + .12, 0, 9.4, 2.44, 2.62, pale) for a in (.0, 3.88)] + posts([(a, d) for a in (.06, 3.94) for d in (.1, 3.1, 6.2, 9.3)], 2.5, pale, .14) + [slab(-.5, 4.5, -.2, 9.6, 2.8, 2.84, "#c9d0d2")]
    b += [slab(0, 4.0, 9.28, 9.4, .05, 2.4, mesh), slab(.0, .06, 6.3, 9.2, .05, 2.4, mesh), slab(.3, 3.7, .2, 9.0, 0, .08, "#b5b0a5")] + [slab(1.0, 2.6, 2.4, 3.2, .7, .76, "#8a6a4c"), slab(1.7, 1.9, 2.7, 2.9, 0, .7, "#6a5038"), slab(1.0, 2.6, 1.7, 2.0, .42, .48, "#8a6a4c"), slab(1.0, 2.6, 3.6, 3.9, .42, .48, "#8a6a4c")] + thujas((-1.6, 11.2), (4.6, 11.2), 4, 1.6, 2.4, ("#3f5a30", "#4a6838", "#365028"))
    put("gugik-763291-671015", "Biała pergola w ogrodzie, ul. Wiklinowa", "a long garden pergola with white beams under clear sheets, seen from Waryńskiego in September 2024 over a hedge; in the older picture of July 2012 a dark red shed stood here, but the survey measured the pergola. Only its upper part can be seen: the screens, the posts and the table are guessed.",
        [23.0032837, 53.8368604], 4.0, 9.4, colors(pale, "#c9d0d2", pale, "#b5b0a5", door=cream), b, cap=[1.75, 1.85, 2.75, 2.85], seen="the upper part from the back")

    put = writer(street, "ulica Wiklinowa", "2012-07")
    block, joint, red, rib, white, brown, vine = "#a39e96", "#87827a", "#99474a", "#823a3e", "#dcd9d0", "#5a332c", ("#6d8f34", "#7da040")
    F, L, R, B = wall(4.0), left(8.1), side(4.0, 8.1), back(4.0, 8.1)
    b = [body([(0, LOW), (4.0, LOW), (4.0, 2.15), (2.0, 2.5), (0, 2.2)], 0, 8.1, block)] + slope(-.3, 2.0, -.3, 8.3, 2.12, 2.6, red, rib, axis="t", over=(0, 0), step=.4) + slope(2.0, 4.35, -.3, 8.3, 2.6, 2.08, red, rib, axis="t", over=(0, 0), step=.4) + [on(R, 0, 8.1, 0, 2.1, white, out=.02), on(F, 0, 4.0, 0, 2.12, white, out=.02)] + blockwork(L, 0, 8.1, .1, 2.1, joint, .25, .5)
    b += leaf(F, 1.3, .95, .05, 2.0, brown) + [prism([(1.3 + .16 * c, -.09 + .02 * k) for c in (-1, 1) for k in (0, 1)][:0] or [(1.14, -.1), (1.46, -.1), (1.46, -.07), (1.14, -.07)], 1.2, 1.65, "#8f979a")] + lit(R, [(2.0, .9, 1.0, 1.8, 2), (5.6, .9, 1.0, 1.8, 2)], brown) + lit(L, [(5.0, 1.0, 1.1, 1.8, 2)], brown) + leaf(B, 2.4, .9, .05, 1.95, brown) + lattice((2.2, -.5), (3.6, -.5), .1, 2.1, brown, step=.25) + posts([(2.2, -.5), (3.6, -.5), (.2, -.5)], 2.2, brown, .1)
    b += [q for t, d, w, h, y in ((.4, -.4, 1.4, .7, 1.75), (1.6, -.5, 1.6, .7, 1.8), (2.9, -.5, 1.7, .9, 1.6), (4.1, .2, 1.3, 1.0, 1.4), (3.4, -.6, .9, 1.2, .6)) for q in clump(t, d, w, h, *vine, base=y)] + cypress(-1.0, -1.4, 1.5, 3.2) + clump(-.3, -2.4, 1.2, 1.4, "#b5a548", "#c4b458")
    b += [prism([(5.2, -.6), (5.9, -.6), (5.8, .1), (5.3, .1)], 0, 1.3, "#7a4030"), tent([(5.1, -.7), (6.0, -.7), (6.0, .2), (5.1, .2)], [(5.55, -.3), (5.55, -.2)], 1.3, 1.7, "#5a332c")] + [face(((5.0, -.75), (6.1, -.75)), [(.55 + r0 * c - .06 * s_, 1.35 + r0 * s_ + .06 * c), (.55 + r0 * c + .06 * s_, 1.35 + r0 * s_ - .06 * c), (.55 + .75 * c + .06 * s_, 1.35 + .75 * s_ - .06 * c), (.55 + .75 * c - .06 * s_, 1.35 + .75 * s_ + .06 * c)], "#a5653c", out=.02) for r0 in (.05,) for c, s_ in ((.7, .7), (-.7, .7), (-.7, -.7), (.7, -.7))]
    put("gugik-763229-670938", "Budynek w winorośli z wiatraczkiem, ul. Wiklinowa", "a low garden building under a dark red sheet roof, all grown over with a vine: bare blocks on the left, white render in front, a brown door with an oval mirror behind a lattice, and a little garden windmill beside it; seen in July 2012. The windows under the leaves and the back are guessed.",
        [23.0022678, 53.8362044], 4.0, 8.1, colors(block, red, brown, joint, door=brown), b, cap=[.6, 3.4, .6, 7.5], seen="the front and parts of both sides")


def wisniowa(street):
    """Sheds and garages along Wiśniowa, the wood store on Zawilcowa and a tall black shed on Łąkowa."""
    put = writer(street, "ulica Wiśniowa", "2024-08")
    dark, tones, zinc, rib = "#4a3330", ("#4a3330", "#402b29", "#543b37"), "#a5abae", "#8d9396"
    F, L, R, B = wall(5.8), left(5.9), side(5.8, 5.9), back(5.8, 5.9)
    b = gable(0, 5.8, 0, 5.9, 2.2, 4.1, 2.45, 2.75, dark, zinc, rib, f=.2, k=.25, l=.35, r=.35, step=.3) + boards(F, [(0, .05), (5.8, .05), (5.8, 2.4), (2.75, 4.0), (0, 2.15)], tones, wide=.17) + boards(B, [(0, .05), (5.8, .05), (5.8, 2.15), (3.05, 4.0), (0, 2.4)], tones, wide=.17) + planks(L, 0, 5.9, .05, 2.15, tones, wide=.17) + planks(R, 0, 5.9, .3, 2.4, tones, wide=.17) + [on(R, 0, 5.9, 0, .3, "#a39c96", out=.05)]
    b += lit(B, [(2.7, .75, 2.75, 3.3, 1)], WHITE, out=.07) + [on(B, 2.1, 4.6, .1, 2.35, "#3b2826", out=.055), on(B, 3.33, 3.37, .1, 2.35, "#2b1d1c", out=.07), on(B, 2.1, 4.6, .6, .7, "#2f201f", out=.07), on(B, 2.1, 4.6, 1.8, 1.9, "#2f201f", out=.07)] + [on(R, 5.5, 5.75, 1.0, 1.45, "#3a3c40", out=.07)]
    b += lane((6.4, 9.5), (6.1, 6.0), "pales", "#4a3330", None, None, 1.7, 1.8) + net((-4.5, -1.2), (-.3, -.6), "#4f4a44", high=1.2, gap=2.1)
    put("gugik-760228-672399", "Ciemna stodółka z desek przy chodniku, ul. Wiśniowa", "a little barn of nearly black upright boards right at the pavement, its long wall blank on a concrete base, a tiny white window over the pair of gates in the gable to the yard and bright ribbed sheet on the roof. The left side is guessed.",
        [22.9580037, 53.8508305], 5.8, 5.9, colors(dark, zinc, WHITE, "#a39c96", door="#3b2826"), b, cap=[.6, 5.2, .6, 5.3], seen="the front, the right side and the back")

    dark, tones, red, rtones, pale, tan = "#5a3a32", ("#5a3a32", "#4f322b", "#66443b"), "#a04436", ("#a04436", "#923c30", "#ad4e3f"), "#b5c2bf", "#9a8a6c"
    F, L, R, B = wall(13.3), left(2.4), side(13.3, 2.4), back(13.3, 2.4)
    b = [across(4.6, 13.3, [(0, LOW), (2.4, LOW), (2.4, 2.85), (0, 2.2)], dark), slab(0, 13.3, 2.28, 2.4, LOW, 2.85, "#6a5a4c")] + slope(-.55, 6.4, -.45, 2.45, 2.12, 2.95, pale, "#9fadaa", over=(0, 0), step=.25) + slope(6.4, 13.5, -.45, 2.45, 2.12, 2.95, tan, "#85775c", over=(0, 0), step=.25) + [slab(-.55, 13.5, -.52, -.44, 1.95, 2.15, "#8a4a34")] + posts([(.1, .1), (2.3, .1), (4.5, .1), (.1, 2.2)], 2.15, "#8a3a30", .14)
    b += planks(F, 4.65, 13.3, .75, 2.15, tones, wide=.13, gap=.03, ragged=.03) + [on(F, a, a + w, .05, .95, c, out=.07) for a, w, c in ((4.9, 1.9, "#a58a6c"), (7.0, 1.9, "#8f9a86"), (9.4, 1.8, "#7f9486"), (11.3, 1.8, "#93a08c"))] + [slab(a, a + .4, -.25, .1, 0, 1.15, "#b5b6b4") for a in (4.4, 8.95)] + [slab(0, 4.5, .0, .08, .05, 1.0, "#b5a08c")]
    b += [extrude((.2 + .28 * k, .06), (.28 + .28 * k, .06), [(0, 1.0), (.05, 1.0), (.05, 2.1), (0, 2.1)], rtones[k % 3]) for k in range(15)] + levels(L, 0, 2.3, .05, 1.55, ("#6a4038", "#5d372f"), wide=.13) + boards(L, [(0, 1.58), (2.3, 1.58), (2.3, 2.05), (0, 2.7)], ("#a5937c", "#94836d", "#b5a38c"), wide=.15) + planks(R, 0, 2.4, .05, 2.1, tones, wide=.15)
    put("gugik-760093-672546", "Długa przybudówka z desek, ul. Wiśniowa", "a long lean-to along the blank side of a tall house: at the near end an open bay with red slats and a woven brown panel, then a wall of dark boards with ragged ends over patched sheets between concrete posts, the roof half pale and half tan. The wall behind belongs to the house.",
        [22.9560592, 53.8522312], 13.3, 2.4, colors(dark, tan, "#8a4a34", "#7f746a", door=red), b, cap=[5, 12.8, .6, 2], seen="the front and both ends")

    red, tones, sheet, rib = "#9a4038", ("#9a4038", "#8d3932", "#a74840"), "#a3524a", "#8a433d"
    F, L, R, B = wall(4.2), left(6.0), side(4.2, 6.0), back(4.2, 6.0)
    b = [body([(0, LOW), (4.2, LOW), (4.2, 3.05), (0, 2.25)], 0, 6.0, red)] + slope(-.5, 4.4, -.2, 6.25, 2.2, 3.14, sheet, rib, axis="t", over=(0, 0), step=.35) + boards(F, [(0, .05), (4.2, .05), (4.2, 3.0), (0, 2.2)], tones, wide=.18) + planks(L, 0, 6.0, .05, 2.2, tones, wide=.18) + planks(R, 0, 6.0, .05, 3.0, tones, wide=.18) + boards(B, [(0, .05), (4.2, .05), (4.2, 2.2), (0, 3.0)], tones, wide=.18)
    b += [on(L, 3.35, 5.0, 1.15, 1.95, "#6d2f2a", out=.06), on(L, 3.47, 4.88, 1.25, 1.87, "#3f4a48", out=.08)] + plankdoor(L, 2.4, 1.0, .05, 1.9, ("#a34a40", "#963f36"), out=.06) + slope(-1.0, 0, .6, 4.9, 1.75, 2.1, "#8f9698", "#7a8183", axis="t", over=(0, 0), step=.2) + [slab(-.6, -.05, 1.3, 2.3, .85, .95, "#4a3a34")] + pipes([(-.2, -.1)], 2.15, "#b04a3c", .14) + [slab(-.4, -.3, -.2, 6.2, 2.08, 2.2, "#b04a3c")]
    b += lane((-2.2, -1.2), (4.6, -1.2), "pales", "#5a4038", None, None, 1.4, 2.2)
    put("gugik-760146-672442", "Czerwona szopa z daszkiem nad oknem, ul. Wiśniowa 91", "a shed of brick-red upright boards under a red seamed roof that climbs to the right, with a wide dark window under a little awning of corrugated sheet on its low side and a plain front; a dark picket fence before it. The right side and the back are guessed.",
        [22.9567682, 53.8513019], 4.2, 6.0, colors(red, sheet, "#6d2f2a", "#7a352f", door=red), b, cap=[.6, 3.6, .6, 5.4], seen="the front and the left side")

    tin, shade, seam, rib, wood = "#6f7274", "#5d6062", "#a39288", "#8a7a71", "#5a3a34"
    F, L, R, B = wall(3.7), left(6.9), side(3.7, 6.9), back(3.7, 6.9)
    b = [body([(0, LOW), (3.7, LOW), (3.7, 2.2), (0, 3.05)], 0, 6.9, tin)] + slope(-.2, 4.0, -.2, 7.1, 3.15, 2.18, seam, rib, axis="t", over=(0, 0), step=.42) + [face(F, [(a, .05), (a + .04, .05), (a + .04, 3.0 - .23 * a), (a, 3.0 - .23 * a)], shade, out=.02) for a in [.15 * k for k in range(1, 25)]] + [on(q, .15 * k, .15 * k + .04, .05, h, shade, out=.02) for q, n, h in ((R, 6.9, 1.65), (L, 6.9, 3.0), (B, 3.7, 2.15)) for k in range(1, int(n / .15))]
    b += [on(R, .1, 6.8, 1.68, 2.12, wood, out=.04)] + [on(R, .18 + 1.1 * k, 1.18 + 1.1 * k, 1.76, 2.05, "#4a5558", out=.055) for k in range(6)] + leaf(B, 1.6, .9, .05, 2.0, wood) + [slab(-3.4, 4.6, -1.6, -1.55, .05, 1.35, "#2f5a48")] + [slab(a, a + .06, -1.62, -1.53, 0, 1.45, "#2b3a34") for a in (-3.4, -1.4, .6, 2.6, 4.55)] + [slab(4.55, 4.6, -1.6, 5.5, .05, 1.3, "#2f5a48")] + clump(-1.6, 3.6, 2.8, 3.4, "#5d6a3c", "#6d7a48")
    put("gugik-760412-672281", "Warsztacik z szarej blachy z pasem okien, ul. Wiśniowa", "a small workshop of grey ribbed sheet under a pale brown seamed roof that falls to the right, with one long band of low windows just under the eave of the right side; the front is blank, as the picture shows, behind a green screen on the fence. The left side and the back are guessed.",
        [22.9606852, 53.8497234], 3.7, 6.9, colors(tin, seam, wood, shade, door=wood), b, cap=[.5, 3.2, .6, 6.3], seen="the front and the right side")

    brown, tones, old, rust = "#5a3f38", ("#5a3f38", "#4f3732", "#654841"), ("#8f8a84", "#827d77", "#9c9791"), "#9a6a52"
    F, L, R, B = wall(5.6), left(3.8), side(5.6, 3.8), back(5.6, 3.8)
    b = [across(0, 5.6, [(0, LOW), (3.8, LOW), (3.8, 2.4), (0, 3.05)], brown)] + slope(-.3, 5.8, -.25, 4.1, 3.12, 2.4, rust, "#84594a", over=(0, 0), step=.45) + [slab(-.3, 5.8, 4.08, 4.16, 2.25, 2.42, "#c9c5bd")] + boards(L, [(0, .05), (3.8, .05), (3.8, 3.0), (0, 2.35)], tones, wide=.18) + planks(F, 0, 2.7, .05, 2.98, tones, wide=.18) + planks(F, 2.75, 5.6, .05, 2.98, old, wide=.2, ragged=.03) + planks(B, 0, 5.6, .05, 2.35, tones, wide=.18) + boards(R, [(0, .05), (3.8, .05), (3.8, 2.35), (0, 3.0)], old, wide=.2)
    b += lit(B, [(1.1, .65, 1.45, 2.0, 1)], "#c9c5bd", out=.06) + pipes([(.1, 3.95)], 2.3, "#d5d2ca", .13) + plankdoor(B, 3.4, .95, .05, 1.95, tones, out=.06) + [slab(.4, 2.6, -.28, -.02, .4, 3.0, "#4f7034")] + [q for t, h, y in ((.7, 1.6, .2), (1.7, 1.9, .3), (2.4, 1.3, 1.6), (1.2, 1.2, 2.1)) for q in clump(t, -.3, 1.4, h, "#4f7034", "#5d8040", base=y)] + [slab(-.2, 5.9, -1.7, -1.62, .05, 1.55, "#7a4038")]
    put("gugik-760053-672483", "Szopa w bluszczu przy ul. Wiśniowej 105", "a shed that shows two faces: dark brown boards with a small pale window towards Wiśniowa, silver-grey old boards under ivy towards the lane, and one slope of rusting sheet. A tall brown fence hides the foot of the front; the right end is guessed.",
        [22.9553539, 53.8516945], 5.6, 3.8, colors(brown, rust, "#c9c5bd", "#4f3732", door=brown), b, cap=[.6, 5, .5, 3.2], seen="the front, the left side and the back")

    slate, shade, red, brown = "#4a4e54", "#3d4046", "#a5492f", "#5a3f38"
    F, L, R, B = wall(4.8), left(9.6), side(4.8, 9.6), back(4.8, 9.6)
    b = [body([(0, LOW), (4.8, LOW), (4.8, 2.72), (0, 2.38)], 0, 9.6, slate)] + slope(-1.3, 5.0, -.35, 9.8, 2.36, 2.85, "#8f4a38", "#7a3d2e", axis="t", over=(0, 0), step=.4) + slope(-1.3, 5.0, -.42, -.34, 2.12, 2.61, red, axis="t", over=(0, 0), thick=.32) + [slab(-1.38, -1.3, -.4, 9.8, 2.12, 2.42, red)] + posts([(-1.15, .1), (-1.15, 4.8), (-1.15, 9.4)], 2.2, "#7a4a3a", .12)
    b += [on(F, .4 * k, .4 * k + .02, .05, 2.35, shade, out=.02) for k in range(1, 12)] + [on(F, 1.32, 4.05, .05, 2.02, shade, out=.05), on(F, 1.4, 3.97, .05, 1.95, brown, out=.065)] + [on(F, 1.4 + .16 * k, 1.42 + .16 * k, .05, 1.95, "#48312b", out=.08) for k in range(1, 16)] + leaf(F, 4.38, .6, .05, 2.0, "#8a7f7a", shade) + pipes([(-1.1, -.2)], 2.1, "#8a4a38", .1)
    b += lit(L, [(3.0, 1.1, 1.0, 1.9, 2), (7.0, 1.1, 1.0, 1.9, 2)], WHITE) + lit(R, [(2.4, 1.1, 1.4, 2.1, 2), (6.4, 1.1, 1.4, 2.1, 2)], WHITE) + leaf(B, 2.4, .95, .05, 2.0, brown) + lane((-3.4, -2.4), (6.6, -2.4), "pales", "#9a5042", None, None, 1.55, 2.5)
    put("gugik-760050-672509", "Grafitowy garaż z ceglastym okapem, ul. Wiśniowa 109", "a modern low garage in graphite boarding with a brown ribbed gate, a narrow door and a deep brick-red fascia round a slope that climbs towards the house; the roof runs on over an open strip on the left. A picket fence hides its foot; the long sides and the back are guessed.",
        [22.9553231, 53.8518824], 4.8, 9.6, colors(slate, "#8f4a38", WHITE, shade, door=brown), b, cap=[.6, 4.2, .6, 9], seen="the front")

    put = writer(street, "aleja Zawilcowa", "2024-09")
    log_, grey, red = ("#c9a27a", "#b58a62", "#d6b48e", "#a5794f", "#c2946a"), "#8a7a6a", "#8f3f34"
    b = slope(-.4, 8.7, -.45, 4.0, 2.75, 2.3, "#6f6a66", "#5d5854", over=(0, 0), step=.3, thick=.06) + [slab(-.4, 3.0, -.5, -.42, 2.52, 2.78, "#d5cec4"), slab(3.0, 8.4, -.5, -.42, 2.55, 2.78, red)] + posts([(.1, .05), (1.75, .05), (3.4, .05), (5.7, .05), (8.2, .05), (.1, 3.7), (4.1, 3.7), (8.2, 3.7)], 2.55, "#7a4a3a", .14)
    b += [slab(.25 + .5 * k + .12 * (j % 2), .7 + .5 * k + .12 * (j % 2), .18 + .06 * ((k + j) % 3), 3.5, .04 + .235 * j, .25 + .235 * j, log_[(k * 3 + j * 2) % 5]) for k in range(15) for j in range(10)] + [slab(8.25, 9.1, .1, .22, 0, 2.2, "#a59a8c")]
    b += [slab(t, t + .5, d, d + .28, y, y + .24, log_[(int(t * 7) + int(d * 5) + int(y * 9)) % 5]) for k in range(13) for u, v in [(-.7 + .74 * k, -1.0 - .62 * (k * 2 % 3))] for t, d, y in ((u, v, 0), (u + .07, v - .31, 0), (u + .03, v - .15, .24))] + [slab(6.0 + .22 * k, 6.14 + .22 * k, -.9 + .1 * k, -.76 + .1 * k, 0, 1.3 + .1 * k, "#b0805a") for k in range(5)] + [slab(.3 + .7 * k, .85 + .7 * k, 4.6 + .3 * (k % 2), 5.0 + .3 * (k % 2), .24 * j, .22 + .24 * j, ("#b5b3ad", "#c9c7c1", "#a59a90")[(k + j) % 3]) for k in range(11) for j in range(1 + k % 2)]
    put("gugik-762741-670725", "Drewutnia pełna szczap, al. Zawilcowa", "a long wood store on posts under one sheet slope, packed to the roof with split logs, its edge board half white and half dark red, more logs heaped before it and old blocks behind; seen from three sides in June 2019 and September 2024.",
        [22.9946743, 53.8345555], 8.3, 3.8, colors("#a5794f", "#6f6a66", red, "#8a7a6a", door=red), b, cap=[1, 7, .8, 3], seen="all sides")

    put = writer(street, "ulica Łąkowa", "2019-06")
    dark, tones, lid, rust = "#4f4742", ("#4f4742", "#443d39", "#5b524c", "#695f58"), "#4a403b", "#7a4a38"
    F, L, R, B = wall(6.0), left(5.1), side(6.0, 5.1), back(6.0, 5.1)
    b = [slab(0, 6.0, 0, 5.1, LOW, 3.6, dark)] + slope(-.3, 6.3, -.3, 5.4, 3.62, 3.75, lid, "#3b332f", over=(0, 0), thick=.12, step=1.0) + planks(F, 0, 6.0, .05, 3.55, tones, wide=.24, gap=.035, ragged=.05) + planks(R, 0, 5.1, .05, 3.55, ("#8a8580", "#79746f", "#6a5f58"), wide=.22, ragged=.05) + planks(L, 0, 5.1, .05, 3.55, tones, wide=.24, gap=.035) + planks(B, 0, 6.0, .05, 3.5, tones, wide=.24) + plankdoor(B, 3.0, 2.2, .05, 2.3, tones, leaves=2, out=.07)
    b += [extrude((6.2 + .3 * (k % 4), .6 + .45 * k), (6.26 + .3 * (k % 4), .6 + .45 * k), [(0, 0), (.06, 0), (.06, 2.2 + .25 * (k % 3)), (0, 2.2 + .25 * (k % 3))], (rust, "#5a3a2e", "#8a5a44")[k % 3]) for k in range(9)] + [slab(6.2, 7.6, 1.2, 3.8, 0, .7, "#6a5a50")]
    b += [q for s in (2.0, 3.8) for q in (slab(s, s + .07, -1.3, -1.23, 0, 1.9, "#d5d5d2"),)] + [slab(2.0, 3.87, -1.3, -1.23, 1.85, 1.92, "#d5d5d2")] + clump(.8, -1.0, 2.2, .7, "#7d9a48", "#8aa855")
    put("gugik-760951-672353", "Wysoka czarna szopa z bramką, ul. Łąkowa", "a tall dark shed of upright boards with gaps between them, flat-roofed, with old iron bars leaning on its right side and a small football goal in front; the blue lorry that stood before it in June 2019 is left out. The left side and the back are guessed.",
        [22.9688601, 53.8500788], 6.0, 5.1, colors(dark, lid, rust, "#443d39", door=dark), b, cap=[.6, 5.4, .6, 4.5], seen="the left part of the front and the right side")


def larger(street):
    """The timber-clad yard on Zarzecze, a hall on Kwaśna, the yellow house on Turystyczna and the block-built house on Orla."""
    put = writer(street, "ulica Turystyczna", "2023-10")
    cream, brown, rib, wood = "#ead9a8", "#6a4a44", "#5a3d38", "#5f3f30"
    F, G, H, L, R, B = wall(4.6), wall(8.3, -.6, 4.6), wall(11.4, 0, 8.3), left(7.4), side(11.4, 7.4), back(11.4, 7.4)
    b = [across(0, 11.4, [(0, LOW), (7.4, LOW), (7.4, 3.5), (4.0, 7.0), (0, 2.95)], cream), slab(4.6, 8.3, -.6, .2, LOW, 2.75, cream)] + slope(-.45, 11.9, -.55, 4.0, 2.55, 7.12, brown, rib, over=(0, 0), step=.38, thick=.12) + slope(-.45, 11.9, 4.0, 7.95, 7.12, 3.05, brown, rib, over=(0, 0), step=.38, thick=.12) + slope(4.2, 11.4, -1.15, .1, 2.5, 3.1, brown, rib, over=(0, 0), step=.38, thick=.1)
    b += gable_bay(4.6, 7.7, .25, 3.6, 3.0, 5.1, 6.75, cream, brown, rib, over=.35, trim=wood) + lit(wall(7.7, .25, 4.6), [(1.55, 1.25, 3.75, 4.95, 2)], WHITE)
    b += lit(F, [(2.2, 1.6, .95, 2.25, 2)], WHITE) + [on(F, 1.35, 3.05, .85, .95, "#8a5a44", out=.12)] + leaf(F, 4.05, .85, .1, 2.15, "#6a4330") + lit(G, [(1.7, 1.25, .95, 2.25, 2)], WHITE) + [on(G, 1.0, 2.4, .85, .95, "#8a5a44", out=.12)] + lit(H, [(.95, .6, .95, 2.25, 1)], WHITE) + pipes([(8.35, -.12), (-.08, -.1)], 2.5, wood) + [slab(.5, 4.4, -1.4, 0, 0, .15, "#b5aca0")]
    b += lit(L, [(3.6, .95, 3.75, 5.05, 2), (3.4, 1.2, 1.0, 2.2, 2)], WHITE) + lit(R, [(3.6, 1.0, 3.75, 5.05, 2), (3.4, 1.3, .95, 2.25, 2)], WHITE) + lit(B, [(2.6, 1.2, 1.0, 2.2, 2), (6.0, 1.2, 1.0, 2.2, 2), (9.0, 1.0, 1.2, 2.2, 2)], WHITE) + foot((L, R, B), .3, "#8a7a6a") + [slab(.6, 1.2, -2.2, -1.6, 0, .75, "#8a3f34"), slab(1.8, 3.2, -2.0, -1.6, .4, .48, "#7a4a34"), slab(1.9, 2.0, -1.95, -1.65, 0, .4, "#7a4a34"), slab(3.0, 3.1, -1.95, -1.65, 0, .4, "#7a4a34")]
    b += clump(6.2, -2.4, 2.2, 1.1, "#6d8a40", "#7d9a4c") + clump(9.2, -2.2, 2.6, 1.3, "#3f5a34", "#4a683c") + clump(11.4, -1.6, 2.6, 1.6, "#3f5a34", "#4a683c")
    put("1191273906", "Żółty dom pod brązowym dachem, ul. Turystyczna 77", "a cream-yellow house in a big garden: a steep brown tiled roof sweeps low over the front, a gabled dormer stands over a shallow bay, brown-silled white windows and a brown door in the shade of a maple; seen from the west in October 2023. The ground floor window of the left end, the right end and the back are guessed.",
        [23.0432223, 53.8540573], 11.4, 7.4, colors(cream, brown, WHITE, "#a59a86", door="#6a4330"), b, cap=[1, 10.4, 1, 6.4], seen="the front and the left end")

    put = writer(street, "ulica Kwaśna", "2024-08")
    grey, pale, lid, dark = "#a5a39e", "#c5c2b8", "#6a6664", "#3f4246"
    F, G, L, R, B, N = wall(15.3, 8.0), wall(22.3, 0, 15.3), ((0, 13.0), (0, 8.0)), side(22.3, 13.0), back(22.3, 13.0), ((15.3, 8.0), (15.3, 0))
    b = [body([(15.3, LOW), (22.3, LOW), (22.3, 6.2), (15.3, 5.3)], 0, 13.0, grey), across(0, 15.35, [(8.0, LOW), (13.0, LOW), (13.0, 5.15), (8.0, 4.85)], grey)] + slope(15.1, 22.55, -.25, 13.2, 5.35, 6.3, lid, axis="t", over=(0, 0), thick=.14) + slope(-.2, 15.2, 7.8, 13.2, 4.9, 5.2, lid, over=(0, 0), thick=.14)
    b += [on(G, 3.4, 6.9, 0, 3.6, pale, out=.02), on(G, 1.0, 1.9, 3.5, 5.0, dark, out=.05), on(R, .1, 3.0, 0, 3.6, pale, out=.02)] + lit(R, [(8.0, 1.4, 3.6, 5.0, 2), (11.4, 1.4, 3.6, 5.0, 2), (8.0, 1.4, 1.0, 2.3, 2)], WHITE) + lit(F, [(2.4, 1.4, 1.2, 2.6, 2), (6.0, 1.4, 1.2, 2.6, 2), (9.6, 1.4, 1.2, 2.6, 2), (13.0, 1.4, 1.2, 2.6, 2)], WHITE) + lit(N, [(3.0, 1.4, 1.2, 2.6, 2)], WHITE) + lit(L, [(2.5, 1.4, 1.2, 2.6, 2)], WHITE) + windows(B, 6, 22.3, 1.4, 1.2, 2.6, WHITE)
    b += [q for t, d, w, h in ((19.4, -2.6, 2.6, 1.8), (24.6, 2.0, 3.0, 3.6), (25.0, 6.0, 3.2, 4.0), (21.6, -3.0, 2.0, 1.4)) for q in clump(t, d, w, h, "#4f6a38", "#5d7a44")] + tree(24.8, 9.4, 4.0, .4, 5.4, ("#4f6a38", "#5d7a44", "#435c30"))
    put("440237201", "Szara hala w ogrodach, ul. Kwaśna", "a tall windowless-looking building of grey and pale render among overgrown gardens: one can see its corner with a dark opening high up and a sloping dark roof edge. Trees hide the rest, so the windows of the right side, the lower wing and the back are guessed.",
        [22.9764391, 53.8482022], 22.3, 13.0, colors(grey, lid, WHITE, "#8a8884", door=dark), b, cap=[16, 21.6, 1, 12], seen="the near corner")

    put = writer(street, "ulica Orla", "2024-08")
    white, joint, lid, brick, drab = "#e2e2de", "#b9b9b4", "#a5a9a8", "#8a7a6a", "#b5aa9a"
    F, L, R, B, K, N = wall(17.5, 0, 7.6), ((7.6, 18.4), (7.6, 0)), side(17.5, 21.8), back(17.5, 22.0, 7.6), back(7.6, 22.2), wall(7.6, 18.4)
    b = [body([(7.6, LOW), (17.5, LOW), (17.5, 7.25), (7.6, 5.3)], 0, 22.0, white), slab(0, 7.65, 18.4, 22.2, LOW, 5.0, drab)] + slope(7.35, 17.7, -.15, 22.15, 5.32, 7.38, lid, "#8f9493", axis="t", over=(0, 0), thick=.14, step=1.2) + slope(-.15, 7.6, 18.2, 22.4, 4.4, 5.3, lid, over=(0, 0), thick=.12)
    b += [on(F, .02, 9.88, .25 * j - .008, .25 * j + .008, joint, out=.015) for j in range(1, 21)] + [on(F, max(.05, (.25 * j - 5.3) / .197 + .1), 9.88, .25 * j - .008, .25 * j + .008, joint, out=.015) for j in range(21, 29)] + [on(F, .6 * k + .3 * (j % 2), .6 * k + .3 * (j % 2) + .014, .25 * j, .25 * j + .25, joint, out=.018) for j in range(27) for k in range(1, 17) if .25 * j + .27 < 5.3 + .197 * (.6 * k + .3 * (j % 2)) and .6 * k + .3 * (j % 2) < 9.8]
    b += lit(F, [(7.8, 1.4, 3.75, 5.1, 2), (3.4, 1.4, 1.0, 2.4, 2), (7.8, 1.4, 1.0, 2.4, 2)], WHITE) + [on(F, 5.7, 6.1, 5.35, 5.6, "#4a4644", out=.03)] + stack(12.2, 1.6, 6.0, 7.7, brick, 1.0, .7, pattern="brick") + blockwork(R, 0, 21.8, .25, 7.0, joint, .5, 1.2, .015)
    b += lit(R, [(s, 1.4, y, y + 1.35, 2) for s in (4.0, 9.0, 14.0, 19.0) for y in (1.0, 3.9)], WHITE) + lit(L, [(s, 1.4, y, y + 1.3, 2) for s in (3.0, 9.0, 14.0) for y in (1.0, 3.5)], WHITE) + windows(B, 3, 9.9, 1.4, 1.0, 2.35, WHITE) + windows(B, 3, 9.9, 1.4, 3.9, 5.2, WHITE) + lit(K, [(2.4, 1.3, 1.0, 2.2, 2), (5.4, 1.3, 1.0, 2.2, 2)], WHITE) + leaf(N, 3.6, 2.4, .1, 2.4, "#6a5a50") + lit(N, [(6.0, 1.2, 2.9, 3.9, 2)], WHITE)
    put("440050116", "Dom z białych bloczków za garażami, ul. Orla", "a long unrendered house of white blocks that rises behind brown garages and a clipped hedge: its roof climbs to the right in one slope, one white window and a little vent upstairs, a patched chimney at the low side. The garages hide the ground floor; it, the long sides and the back are guessed.",
        [22.9599775, 53.8463958], 17.5, 22.3, colors(white, lid, WHITE, "#a9a9a4", door="#6a5a50", chimney=brick), b, cap=[8.6, 16.5, 1, 21], seen="the upper floor of the front")


def halls(street):
    """A long flat house off Czereśniowa, a hall behind Żytnia, workshops on Kasztanowa and Młodości, a hipped house on Rosiczkowa and a house in the pines on Zarzecze."""
    put = writer(street, "ulica Czereśniowa", "2024-08")
    grey, brown, line_, sand, dark = "#8f8a88", "#6f574d", "#dcd8d0", "#cdbfa6", "#3f3a3a"
    F, G, L, R, B, K = wall(6.9), wall(17.7, 1.6, 6.9), left(8.2), side(17.7, 16.1), back(17.7, 16.1, 13.6), back(13.6, 8.2)
    b = [slab(0, 6.9, 0, 8.2, LOW, 5.95, brown), slab(6.9, 13.6, 1.6, 8.2, LOW, 5.95, brown), slab(13.6, 17.7, 1.6, 16.1, LOW, 2.55, brown)] + slope(-.35, 13.8, -.4, 8.4, 5.98, 6.65, "#7d7a76", over=(0, 0), thick=.14) + slope(13.6, 17.9, 1.4, 16.3, 2.6, 2.75, "#6a6763", over=(0, 0), thick=.12) + [slab(-.35, 13.8, -.46, -.38, 5.72, 6.1, "#5a4a44")]
    b += [on(q, a, z, 3.85, 5.35, grey if q is not L else sand, out=.03) for q, a, z in ((F, .02, 6.9), (G, 0, 6.7), (L, 0, 8.18))] + [on(q, a, z, y, y + .12, line_, out=.045) for q, a, z in ((F, .02, 6.9), (G, 0, 6.7), (L, 0, 8.18)) for y in (3.75, 5.33)] + [on(L, 0, 8.18, 5.5, 5.9, "#a5674e", out=.03), on(F, .3, .6, 4.95, 5.1, "#d5d5d2", out=.12)]
    b += lit(F, [(5.6, 1.4, 3.92, 5.2, 2), (1.6, 1.1, 3.92, 5.2, 2)], dark, out=.05) + lit(G, [(3.4, 1.4, 3.92, 5.2, 2)], dark, out=.05) + lit(F, [(1.8, 1.4, 1.0, 2.3, 2), (5.2, 1.4, 1.0, 2.3, 2)], dark) + lit(G, [(3.4, 1.4, 1.0, 2.3, 2), (8.8, 1.2, 1.0, 2.0, 2)], dark) + pipes([(-.08, -.1)], 5.8, dark)
    b += lit(L, [(2.4, 1.3, 3.92, 5.2, 2), (5.8, 1.3, 3.92, 5.2, 2), (4.0, 1.3, 1.0, 2.3, 2)], dark, out=.05) + [on(R, 5.0 + 4.6 * k, 7.6 + 4.6 * k, .1, 2.2, "#6a5a50", out=.05) for k in range(2)] + lit(R, [(2.4, 1.2, 1.0, 2.0, 2)], dark) + windows(K, 3, 13.6, 1.3, 3.9, 5.2, dark) + windows(K, 3, 13.6, 1.3, 1.0, 2.3, dark) + lit(B, [(2.0, 1.2, 1.0, 2.0, 2)], dark)
    b += tree(1.9, -7.2, 3.6, .3, 5.6, ("#8fa04a", "#9db058", "#7f903e")) + spruce(-3.6, -6.4, 3.4, 7.6, "#6a7a4c") + clump(5.0, -5.6, 1.4, 1.9, "#7a9a3c", "#88a848") + clump(7.4, -5.6, 1.6, 2.4, "#5d8a34", "#6d9a40")
    put("439610508", "Dom z szarym pasem okien, ul. Czereśniowa", "a two-storey flat-roofed house at the end of the gardens: brown walls with a grey band between two white lines along the upper floor and dark-framed windows in it, sand-coloured at the left end. A weeping birch, thujas and the neighbour's house hide the ground floor and the right half, which are guessed with the low wing and the back.",
        [22.9625677, 53.8506013], 17.7, 16.2, colors(brown, "#7d7a76", dark, "#634d44", door="#6a5a50"), b, cap=[1, 12.6, 2, 7], seen="the upper floor of the left half")

    put = writer(street, "ulica Żytnia", "2013-05")
    cream, pale, lid, dark = "#e0c98f", "#d8cfc4", "#b5b8b8", "#4a3a34"
    F, L, R, B = wall(14.9), left(31.2), side(14.9, 31.2), back(14.9, 31.2)
    b = [body([(0, LOW), (14.9, LOW), (14.9, 3.55), (4.5, 4.55), (0, 3.7)], 0, 20.0, cream), body([(0, LOW), (14.9, LOW), (14.9, 4.5), (4.5, 5.05), (0, 4.0)], 20.0, 31.2, cream)] + [q for d0, d1, u, v, w in ((-.4, 20.0, 3.7, 4.6, 3.45), (20.0, 31.3, 4.05, 5.1, 4.45)) for q in slope(-.2, 4.5, d0, d1, u, v, lid, axis="t", over=(0, 0), thick=.12) + slope(4.5, 15.5, d0, d1, v, w, lid, axis="t", over=(0, 0), thick=.12)]
    b += [on(R, 1.9, 11.5, .05, 3.3, pale, out=.03)] + [on(R, 1.9 + 1.2 * k, 1.94 + 1.2 * k, .05, 3.3, "#b5aca2", out=.045) for k in range(9)] + joints(R, 1.9, 11.5, [.55, 1.1, 1.65, 2.2, 2.75], "#b5aca2", .045, .03) + [on(F, 13.6, 14.2, 2.55, 2.85, "#8a7a5c", out=.04), slab(15.0, 15.1, 11.5, 11.6, 0, 3.0, "#5a5a58")] + [on(R, 3.4 + 1.9 * k, 3.5 + 1.9 * k, .05, 2.9, dark, out=.06) for k in range(4)]
    b += lit(R, [(s, 1.4, 1.2, 2.5, 2) for s in (13.4, 17.0)] + [(s, 1.6, 2.0, 3.4, 2) for s in (22.4, 26.0, 29.4)], WHITE) + windows(L, 6, 31.2, 1.4, 1.2, 2.5, WHITE) + lit(F, [(2.4, 1.4, 1.2, 2.5, 2), (4.9, 1.2, 1.2, 2.5, 2)], WHITE)
    put("439564894", "Niska hala za ogrodzeniem, ul. Żytnia", "a long low hall joined to the back of a smaller building: a cream end with one vent and a side clad in pale panels between dark uprights under a nearly flat pale roof; seen in May 2013 over a concrete fence. The far part of that side and the left wall are guessed; the rear joins another building.",
        [22.9745976, 53.8409522], 14.9, 31.2, colors(cream, lid, WHITE, "#b5a57c", door=dark), b, cap=[13, 14.4, 1, 30], seen="the right end of the front and the near half of the right side")

    put = writer(street, "ulica Kasztanowa", "2024-09")
    white, lid, brown, dark = "#e6e4de", "#8a7f7a", "#7a4f44", "#2f2c2c"
    F, L, R, B = wall(21.2), left(9.3), side(21.4, 9.3), back(21.4, 9.3)
    b = [across(0, 21.2, [(.8, LOW), (9.3, LOW), (9.3, 4.35), (.8, 3.45)], white), slab(10.2, 10.45, 0, .85, LOW, 3.3, white), slab(20.95, 21.2, 0, .85, LOW, 3.3, white)] + slope(-.2, 21.5, -.4, 9.5, 3.4, 4.45, lid, "#766c68", over=(0, 0), step=.6) + [slab(-.2, 21.5, -.47, -.39, 3.2, 3.46, "#d5d2cc")]
    W = wall(21.2, .8)
    b += [on(W, 10.5, 13.5, .05, 3.0, dark, out=.03), on(W, 10.4, 10.5, .05, 3.1, brown, out=.06), on(W, 13.5, 13.62, .05, 3.1, "#a5a29c", out=.06), on(W, 16.6, 20.0, .1, 2.9, brown, out=.07)] + [on(W, 16.6 + .28 * k, 16.63 + .28 * k, .1, 2.9, "#64403a", out=.085) for k in range(1, 12)] + [on(W, 20.15, 20.7, .1, 2.6, "#8a3a30", out=.05)] + [on(W, a, a + 2.9, .1, 2.9, brown, out=.07) for a in (1.0, 5.4)] + [slab(11.2, 12.6, .9, 2.0, .3, 1.2, "#7a3a34")][:0]
    b += lit(L, [(2.6, 1.2, 1.4, 2.4, 2), (6.4, 1.2, 1.4, 2.4, 2)], WHITE) + lit(R, [(6.0, 1.2, 1.4, 2.4, 2)], WHITE)
    put("439594910", "Biały warsztat w głębi podwórza, ul. Kasztanowa 17", "a long white workshop across the end of a yard under one low grey roof with a pale gutter: an open dark bay, a wide brown sliding gate and a plain stretch of wall between them. A house hides the left half, a chestnut the right end; both are guessed. The back joins other buildings.",
        [22.9915274, 53.8469076], 21.4, 9.3, colors(white, lid, WHITE, "#b5b2ab", door=brown), b, cap=[1, 20, 2, 8.4], seen="the middle of the front")

    put = writer(street, "ulica Młodości", "2012-07")
    pale, lid, rib, brown, dark = "#c5beb2", "#6d665f", "#5f5852", "#5f3a34", "#2f2a29"
    F, L, R, B, K = wall(14.2, 1.4), left(18.5), side(14.2, 13.9), back(14.2, 13.9, 6.5), back(6.5, 18.5)
    b = [across(0, 14.2, [(1.4, LOW), (13.9, LOW), (13.9, 4.1), (6.9, 5.55), (1.4, 4.45)], pale), across(0, 6.5, [(13.9, LOW), (18.5, LOW), (18.5, 3.5), (13.9, 4.1)], pale)] + slope(-.3, 14.5, .9, 6.9, 4.4, 5.65, lid, rib, over=(0, 0), step=.8) + slope(-.3, 14.5, 6.9, 14.2, 5.65, 4.1, lid, rib, over=(0, 0), step=.8) + slope(-.3, 6.7, 13.9, 18.8, 4.18, 3.5, lid, rib, over=(0, 0), step=.8)
    b += [on(F, 4.8, 6.3, .05, 2.75, brown, out=.05), on(F, 5.53, 5.57, .05, 2.75, "#432823", out=.065)] + lit(F, [(5.2, .5, 2.0, 2.55, 2), (5.9, .5, 2.0, 2.55, 2)], brown, out=.06) + [on(F, 6.35, 7.35, 3.2, 4.35, dark, out=.04)] + [on(F, a, a + .05, .05, 3.1, "#8a4a40", out=.1) for a in (6.6, 7.0)] + [on(F, 6.6, 7.05, .3 + .3 * k, .34 + .3 * k, "#8a4a40", out=.1) for k in range(10)]
    b += lit(F, [(2.2, 1.2, 1.2, 2.3, 2), (9.4, 1.3, 1.2, 2.4, 2), (12.2, 1.3, 1.2, 2.4, 2)], WHITE) + lit(L, [(5.0, 1.2, 1.2, 2.3, 2), (11.6, 1.0, 3.3, 4.1, 2)], WHITE) + lit(R, [(3.4, 1.2, 1.2, 2.3, 2), (8.8, 1.2, 1.2, 2.3, 2)], WHITE) + lit(B, [(3.8, 1.2, 1.2, 2.3, 2)], WHITE) + lit(K, [(3.2, 1.2, 1.2, 2.3, 2)], WHITE)
    b += cypress(1.9, -1.8, 2.4, 6.2, ("#2f4430", "#374e38", "#283a2a")) + clump(4.0, -3.4, 2.2, 2.0, "#5d7a3c", "#6d8a48") + clump(-.8, -.6, 2.4, 3.0, "#5d7a3c", "#6d8a48") + [slab(7.5, 7.9, .5, .9, 0, .8, "#3f7a6a")]
    put("377721070", "Budynek gospodarczy z drabiną, ul. Młodości", "a farm building behind a pair of houses: pale render under dark corrugated sheets, a brown double door with little panes and beside it a ladder up to a dark hatch in the loft; seen in July 2012. A dark juniper and shrubs hide the left part, a house the right one; those, the sides and the back are guessed.",
        [22.9653376, 53.8444742], 14.2, 18.5, colors(pale, lid, WHITE, "#a59e92", door=brown), b, cap=[1, 13, 3, 13], seen="the middle of the front and the top of the left gable")

    put = writer(street, "ulica Rosiczkowa", "2012-07")
    lemon, tile, rib, brown, stone = "#ece3b0", "#3f4248", "#33363b", "#4a3530", "#5a5c62"
    F, G, L, S, R, T, B = wall(8.4, 3.5, 1.0), wall(14.9, 0, 8.4), ((1.0, 18.0), (1.0, 11.5)), ((1.0, 7.7), (1.0, 3.5)), side(14.9, 9.5), ((13.4, 9.7), (13.4, 23.0)), back(13.4, 23.0, 6.3)
    b = [prism([(1.0, 3.5), (8.4, 3.5), (8.4, 18.0), (1.0, 18.0), (1.0, 11.5), (0, 10.5), (0, 8.8), (1.0, 7.7)], LOW, 3.55, lemon), slab(8.35, 14.9, 0, 9.6, LOW, 3.55, lemon), slab(6.3, 13.4, 9.5, 23.0, LOW, 3.55, lemon)]
    b += [tent([(.2, 2.8), (14.2, 2.8), (14.2, 18.8), (.2, 18.8)], [(7.3, 10.0), (7.3, 14.0)], 3.45, 8.3, tile, under=brown), tent([(5.5, 12.0), (14.21, 12.0), (14.21, 23.8), (5.5, 23.8)], [(9.85, 14.0), (9.85, 19.4)], 3.46, 6.2, tile, under=brown), tent([(7.7, -.7), (15.6, -.7), (15.6, 10.2), (7.7, 10.2)], [(11.65, 3.4), (11.65, 9.6)], 3.44, 6.1, tile, under=brown), tent([(-.6, 7.6), (3.4, 7.6), (3.4, 11.7), (-.6, 11.7)], [(1.2, 9.6), (3.4, 9.6)], 3.46, 4.8, tile, under=brown)]
    b += [slab(2.0, 2.55, 2.95, 3.45, 0, 3.45, stone), slab(1.85, 2.7, 2.8, 3.45, 0, 1.2, stone)] + lit(F, [(4.6, 1.75, 1.15, 2.55, 2)], brown, sill=brown) + [on(G, .75, 1.0, .05, 2.95, "#7a7c80", out=.05), on(G, 4.2, 4.45, .05, 2.95, "#7a7c80", out=.05), face(G, [(.75, 2.4), (1.0, 2.4), (1.6, 2.72), (2.6, 2.82), (3.6, 2.72), (4.2, 2.4), (4.45, 2.4), (4.45, 2.75), (3.7, 3.0), (2.6, 3.1), (1.5, 3.0), (.75, 2.75)][:0] or [(.75, 2.45), (4.45, 2.45), (4.2, 2.8), (3.4, 3.0), (2.6, 3.06), (1.8, 3.0), (1.0, 2.8)], "#7a7c80", out=.04), face(G, [(1.0, .05), (4.2, .05), (4.2, 2.35), (3.5, 2.65), (2.6, 2.78), (1.7, 2.65), (1.0, 2.35)], brown, out=.06)] + joints(G, 1.0, 4.2, [.55, 1.05, 1.55, 2.05], "#38282a", .075, .025)
    b += stack(9.6, 13.4, 6.6, 9.1, "#b5b8b8", 1.1, .7) + [slab(9.2 + .3 * k, 9.4 + .3 * k, 13.3, 13.5, 9.15, 9.45, "#8a8f92") for k in range(3)] + [extrude((4.9, 5.0), (5.7, 5.0), [(0, 5.0), (.75, 5.0 + .505), (.75, 5.55)], "#8a9298")] + [slab(3.4, 5.6, 2.9, 3.3, .35, .45, brown), slab(3.5, 3.6, 2.95, 3.25, 0, .35, brown), slab(5.4, 5.5, 2.95, 3.25, 0, .35, brown)]
    b += lit(R, [(3.2, 1.3, 1.1, 2.4, 2), (7.0, 1.3, 1.1, 2.4, 2)], brown) + lit(T, [(3.4, 1.4, 1.0, 2.4, 2), (8.6, 1.4, 1.0, 2.4, 2)], brown) + leaf(B, 3.4, 2.4, .1, 2.4, "#6a7478", brown, ((.04, .48, .05, .95), (.52, .96, .05, .95))) + lit(L, [(2.4, 1.4, 1.0, 2.4, 2)], brown) + lit(S, [(2.0, 1.2, 1.0, 2.4, 2)], brown) + foot((F, G), .3, stone) + thujas((16.4, -1.0), (16.6, 6.4), 5, 2.0, 4.6, ("#4a6f34", "#567c3e", "#3f622c"))
    put("440049732", "Kremowy dom pod grafitową dachówką, ul. Rosiczkowa 3", "a pale yellow house of one floor under great hipped roofs of graphite tiles: at the right a garage bay with a flat-arched brown door in a grey surround, at the left a recessed wall with a brown window behind a stout tapering pillar of dark stone; seen in July 2012. Tall thujas hide the right side, which is guessed with the left one and the back.",
        [22.9702809, 53.8350777], 14.9, 23.1, colors(lemon, tile, brown, stone, door=brown, chimney="#b5b8b8"), b, cap=[9, 14.2, 1.5, 9], seen="the front")

    put = writer(street, "ulica Zarzecze", "2024-08")
    pale, lid, brown, tones, pine = "#c9c5bc", "#4a4a4e", "#5f3a30", ("#6a4034", "#5d382d", "#77483a"), "#a5653c"
    F, L, R, S, B = ((0, 1.3), (7.4, 0)), ((0, 33.6), (0, 1.3)), side(7.4, 16.6), ((6.0, 16.8), (6.0, 33.5)), back(6.0, 33.6)
    b = [prism([(0, 1.3), (7.4, 0), (7.4, 16.6), (0, 16.6)], LOW, 3.75, pale), prism([(0, 16.6), (6.0, 16.6), (6.0, 33.6), (0, 33.6)], LOW, 3.4, pale), body([(0, 3.7), (7.4, 3.7), (7.4, 3.85), (0, 4.65)], 1.3, 16.6, pale), body([(0, 3.35), (6.0, 3.35), (6.0, 3.5), (0, 4.1)], 16.6, 33.6, pale), face(F, [(0, 3.7), (7.5, 3.7), (7.5, 3.86), (0, 4.65)], pale, out=.02)] + slope(-.4, 7.9, -.4, 16.9, 4.75, 3.82, lid, axis="t", over=(0, 0), thick=.18) + slope(-.3, 6.3, 16.9, 33.9, 4.18, 3.5, lid, axis="t", over=(0, 0), thick=.16) + [slab(7.86, 7.94, -.4, 16.9, 3.62, 3.86, "#7d8084")]
    b += slope(7.45, 14.0, -.4, 11.4, 2.95, 2.85, lid, axis="t", over=(0, 0), thick=.16) + [slab(7.45, 14.0, -.48, -.4, 2.78, 3.1, "#3a3a3d"), slab(13.95, 14.03, -.4, 11.4, 2.72, 3.0, "#3a3a3d")] + posts([(13.8, .1), (13.8, 3.8), (13.8, 7.5), (13.8, 11.2)], 2.8, brown, .16) + [on(R, 0, 16.5, 3.05, 3.6, pine, out=.04)] + levels(R, 0, 16.5, 3.05, 3.6, (pine, "#96592f", "#b47146"), wide=.18, out=.05) + [slab(3.4, 3.9, 9.0, 9.5, 4.2, 5.7, "#4f5256")]
    b += planks(R, .2, 11.2, .05, 2.0, tones, wide=.2, out=.05) + [face(R, [(a, 2.0), (a + 1.5, 2.0), (a + 1.1, 2.25), (a + .4, 2.25)], tones[k % 3], out=.055) for k, a in enumerate(.4 + 1.8 * j for j in range(6))] + [on(R, .2 + 1.83 * k, .32 + 1.83 * k, .05, 2.75, "#4a2c24", out=.09) for k in range(7)]
    b += lit(R, [(13.6, 1.6, .9, 2.4, 2)], "#4a4a4e") + windows(S, 4, 16.7, 1.4, 1.0, 2.4, "#4a4a4e") + windows(L, 6, 32.3, 1.3, 1.2, 2.4, "#4a4a4e") + lit(B, [(3.0, 1.6, .9, 2.4, 2)], "#4a4a4e") + lit(F, [(1.8, 1.4, 1.0, 2.4, 2)], "#4a4a4e") + thujas((13.6, 13.4), (17.0, 14.2), 2, 1.1, 3.2) + tree(-1.6, -4.2, 3.6, .5, 6.4, ("#8aa05a", "#98ae68", "#7a904c"))
    put("439595271", "Niski dom z wiatą między sosnami, ul. Zarzecze", "a low house under a flat graphite roof among pines: a smooth pale end wall whose top falls to the right, a strip of warm boards under the eave, a thin black chimney, and along its side a car shelter closed at the back with brown board panels with curved tops. Cars, a birch and a neighbour's house hide much of it; its windows, the rear half and the far side are guessed.",
        [22.9845505, 53.8513303], 7.4, 36.2, colors(pale, lid, "#4a4a4e", "#a9a59c", door=brown), b, cap=[1.6, 5.4, 3, 15], seen="the front and the near half of the right side")


def lakes(street):
    """Sheds of Jeziorna, Klubowa, Kolejowa and Ludowa, two sheet garages and the board sheds of Wojciech."""
    put = writer(street, "ulica Jeziorna", "2024-08")
    dark, tones, tar, teal, red, tarp = "#4a2f2b", ("#4a2f2b", "#402825", "#553733"), "#6a6764", "#3f9a8c", "#a5504a", "#5f7a78"
    F, L, R, B = wall(10.3, 0, 4.7), ((4.7, 3.3), (4.7, 0)), side(10.3, 3.3), back(10.3, 3.3, 4.7)
    b = [across(4.7, 10.3, [(0, LOW), (3.3, LOW), (3.3, 2.35), (0, 2.45)], dark)] + slope(4.3, 10.7, -.35, 3.6, 2.72, 2.42, tar, axis="t", over=(0, 0), thick=.09) + slope(4.3, 10.7, -.42, -.34, 2.55, 2.25, "#7a3a34", axis="t", over=(0, 0), thick=.24) + planks(F, 0, 5.6, .05, 2.42, tones, wide=.12) + planks(B, 0, 5.6, .05, 2.3, tones, wide=.14) + planks(L, 0, 3.3, .05, 2.3, tones, wide=.14) + [on(R, .1, 3.2, .05, 2.25, teal, out=.03), on(R, 0, .12, .05, 2.3, dark, out=.05), on(R, 3.18, 3.3, .05, 2.3, dark, out=.05)]
    b += lit(F, [(.95, 1.2, .75, 2.15, 2)], WHITE, out=.06, glass="#6fa0c0") + joints(F, .4, 1.5, [1.2, 1.67], WHITE, .1, .04) + [on(F, a, a + .03, .8, 2.1, WHITE, out=.1) for a in (.62, 1.22)] + lit(F, [(3.3, .8, .8, 1.6, 2)], red, out=.06) + lit(L, [(2.3, .8, .75, 2.1, 2)], WHITE, out=.06) + lit(B, [(2.6, .9, 1.0, 1.8, 2)], red, out=.06)
    b += [slab(.9, 3.6, .2, 3.0, .05, 1.85, tarp), slab(-.0, .75, .4, 3.0, 0, 1.35, "#6a5a50")] + slope(.8, 3.7, .1, 1.6, 1.85, 2.2, "#c9d2d2", over=(0, 0)) + slope(.8, 3.7, 1.6, 3.1, 2.2, 1.85, "#c9d2d2", over=(0, 0)) + slope(-.2, .85, .2, 3.1, 1.4, 1.7, "#8f8a84", axis="t", over=(0, 0)) + lane((-.6, -1.4), (10.6, -1.4), "pales", "#5a4a48", None, None, 1.3, 2.4) + lane((10.9, -1.4), (10.9, 3.4), "pales", "#5a3a34", None, None, 1.2, 1.7)
    put("gugik-764838-673285", "Brązowy domek przy zakręcie, ul. Jeziorna 41", "a tiny brown house of upright boards at the bend of the road under a tarred roof that sinks to the right: a big white window with many panes and a blue curtain, a smaller red one, a turquoise wall at the end towards the bend, and to its left a frame covered with tarpaulin; seen from three places. The back is guessed.",
        [23.0286687, 53.8564733], 10.3, 3.3, colors(dark, tar, WHITE, "#5a4a44", door=red), b, cap=[5, 10, .5, 2.8], seen="the front and both ends")

    black, tones, pink, old, tar = "#33292a", ("#33292a", "#3d3231", "#2b2324", "#473b38"), "#b5807a", ("#6a5f58", "#7a6e66", "#5d534d"), "#4a4544"
    F, L, R, B = wall(4.7), left(7.8), side(4.7, 6.2), back(4.7, 7.8)
    b = [body([(0, LOW), (4.7, LOW), (4.7, 2.7), (0, 2.1)], 0, 6.2, black), body([(0, LOW), (1.6, LOW), (1.6, 2.1), (0, 1.9)], 6.2, 7.8, "#5d534d"), slab(1.6, 4.6, 7.65, 7.8, LOW, 2.05, "#5d534d")] + slope(-.3, 5.15, -.4, 6.4, 2.12, 2.78, tar, axis="t", over=(0, 0), thick=.1) + slope(-.2, 5.0, 6.4, 8.0, 1.95, 2.4, "#6a635e", axis="t", over=(0, 0), thick=.07)
    b += boards(F, [(0, .05), (4.7, .05), (4.7, 2.62), (0, 2.05)], old + tones[:2], wide=.17) + planks(R, 0, 6.2, .05, 2.65, tones, wide=.17) + planks(L, 0, 7.8, .05, 1.85, tones, wide=.19) + planks(B, 0, 4.7, .05, 1.85, old, wide=.19) + [on(R, .1, 3.5, .82, 1.0, pink, out=.08), on(R, 4.65, 5.9, .82, 1.0, pink, out=.08)] + lit(R, [(2.3, .85, 1.1, 1.95, 2)], pink, out=.09, glass="#a59a8c") + leaf(R, 4.1, .85, .05, 2.1, pink, "#a06e68") + [on(R, 3.88, 4.32, .2, .95, "#a8746d", out=.09), on(R, 3.88, 4.32, 1.2, 1.9, "#a8746d", out=.09), slab(4.78, 4.86, 2.8, 3.4, 1.0, 2.25, "#d5cfca")]
    b += [on(((4.55, 6.2), (4.55, 7.8)), .05, .65, .05, 1.95, "#b5946a", out=.04), slab(4.5, 5.6, 7.5, 7.56, .05, 1.95, "#8a5a40")] + [slab(5.6 + .1 * k, 6.9 + .1 * k, 6.6 - .2 * k, 7.8 - .2 * k, .12 * k, .1 + .12 * k, ("#c9a87a", "#b8956a")[k % 2]) for k in range(5)] + lane((6.6, -.6), (6.6, 5.6), "pales", "#8a8078", None, None, 1.25, 2.1) + clump(-1.0, -1.0, 2.6, 2.9, "#4f6a34", "#5d7a40") + clump(5.6, -.4, 1.2, 1.2, "#5d7a3c", "#6d8a48")
    put("gugik-764863-673275", "Smołowana szopa z różowymi drzwiami, ul. Jeziorna 39", "a crooked shed of tarred black boards by the lake road with a dusty pink door, a pink-framed window and a pink rail along the wall, patched at the end with a sheet of plywood; a grey picket fence with gaps before it. The left side and the back are guessed from a picture of July 2012.",
        [23.0290510, 53.8563931], 4.7, 7.8, colors(black, tar, pink, "#3d3231", door=pink), b, cap=[.6, 4.1, .6, 5.6], seen="the front and the right side")

    put = writer(street, "ulica Klubowa", "2024-08")
    dark, tones, tar, seam, post = "#4f3a30", ("#4f3a30", "#5d4538", "#443128", "#6a5040"), "#4a4849", "#5a5859", "#b58a5c"
    F, L, R, B = wall(5.3), left(5.2), side(5.3, 5.2), back(5.3, 5.2)
    b = [slab(0, 5.3, 0, 5.2, LOW, 2.35, dark), prism([(1.2, .85), (4.1, .85), (4.1, .95), (1.2, .95)], 3.3, 3.35, dark), extrude((1.05, 0), (1.06, 0), [(0, 0), (.01, 0), (.01, .01)], dark)][:1]
    b += slope(-.55, 2.65, .8, 5.0, 2.2, 4.4, tar, seam, axis="t", over=(0, 0), step=.7) + slope(2.65, 5.85, .8, 5.0, 4.4, 2.2, tar, seam, axis="t", over=(0, 0), step=.7) + [tent([(-.55, -.55), (5.85, -.55), (5.85, 2.8), (-.55, 2.8)], [(1.45, 1.0), (3.85, 1.0)], 2.18, 3.52, "#525052", under="#3a302a"), body([(1.3, 3.3), (4.0, 3.3), (2.65, 4.3)], .95, 4.9, dark), slab(0, 5.3, 4.8, 5.2, 2.3, 2.4, dark)]
    b += [face(wall(5.3, .95), [(a, 3.42), (z, 3.42), (z, 4.28 - .7 * abs(z - 2.65)), (a, 4.28 - .7 * abs(a - 2.65))], ("#7a5038", "#6a4430", "#8a5c42", "#a59a90")[k % 4], out=.02) for k, (a, z) in enumerate((1.75 + .2 * j, 1.93 + .2 * j) for j in range(9))] + [slab(2.5, 2.8, .7, .95, 4.05, 4.3, "#2f2826")]
    b += planks(F, 0, 5.3, .05, 2.3, tones, wide=.2, ragged=.03) + planks(R, 0, 5.2, .05, 2.3, tones, wide=.2) + planks(L, 0, 5.2, .05, 2.3, tones, wide=.2) + planks(B, 0, 5.3, .05, 2.3, tones, wide=.2) + [on(F, a, a + .16, 0, 2.3, post, out=.08) for a in (.05, 2.72)] + [on(F, .75, 1.35, 1.7, 1.78, "#8a4a38", out=.08), on(F, 1.8, 4.1, 0, .72, "#a9a69e", out=.09), on(F, 5.1, 5.2, 0, 2.2, "#b5b2aa", out=.08)] + lit(F, [(2.2, .65, 1.6, 2.15, 1), (3.55, .5, 1.6, 2.1, 1)], "#5d4538", out=.07) + joints(F, 3.32, 3.78, [1.72, 1.84, 1.96], "#8a8f90", .12, .02)
    b += [on(R, 2.5, 3.4, .05, 2.05, "#2b2829", out=.07)] + joints(R, 2.55, 3.35, [.4, .75, 1.1, 1.45, 1.8], "#3d3839", .085, .03) + plankdoor(L, 1.6, 1.3, .05, 2.05, tones, out=.07) + plankdoor(L, .6, .8, .05, 2.05, ("#6a5a4c", "#5d4e42"), out=.07) + pent(.4, 4.2, 5.25, 7.6, 2.2, 2.45, "#5a4238", "#a58a5c", over=(.1, .2)) + [on(((.4, 7.6), (.4, 5.25)), .1, 1.0, .05, 2.0, "#3f7a72", out=.03)] + [slab(.2, .32, 6.3, 6.42, 0, 2.9, "#6a7074")]
    b += clump(-1.4, 2.6, 2.4, 2.2, "#6d8a3c", "#7d9a48") + clump(6.6, 4.2, 2.2, 1.8, "#4f7a34", "#5d8a40")
    put("gugik-764985-673045", "Leśna szopa z łamanym dachem, ul. Klubowa 20", "a squat dark shed of old upright boards at the edge of the forest under a big tarred roof: hipped in front with a small boarded gable riding above it, strips fastened with bright nails, two tiny barred windows, a patch of concrete at the foot and fresh pale posts; a lower shed with a turquoise corner behind it. Seen from three places; the back is guessed.",
        [23.0306741, 53.8542156], 5.3, 5.2, colors(dark, tar, "#5d4538", "#3f302a", door="#2b2829"), b, cap=[.6, 4.7, 1.2, 4.6], seen="the front and both sides")

    put = writer(street, "ulica Kolejowa", "2024-09")
    red, tones, tar = "#5f322c", ("#5f322c", "#552c27", "#6a3a33"), "#4a4542"
    F, L, R, B = wall(4.2), left(5.8), side(4.2, 5.8), back(4.2, 5.8)
    b = [body([(0, LOW), (4.2, LOW), (4.2, 3.0), (2.7, 3.25), (0, 2.8)], 0, 5.8, red)] + slope(-.35, 2.7, -.3, 6.0, 2.78, 3.32, tar, axis="t", over=(0, 0), thick=.1) + slope(2.7, 7.3, -.3, 6.0, 3.32, 2.75, tar, axis="t", over=(0, 0), thick=.1) + slope(-.35, 2.7, -.38, -.3, 2.62, 3.16, "#6a3a30", axis="t", over=(0, 0), thick=.26) + slope(2.7, 7.3, -.38, -.3, 3.16, 2.59, "#6a3a30", axis="t", over=(0, 0), thick=.26)
    b += boards(F, [(0, .05), (4.2, .05), (4.2, 2.95), (2.7, 3.2), (0, 2.75)], tones, wide=.15) + planks(L, 0, 5.8, .05, 2.75, tones, wide=.15) + planks(R, 0, 5.8, .05, 2.95, tones, wide=.15) + boards(B, [(0, .05), (4.2, .05), (4.2, 2.75), (1.5, 3.2), (0, 2.95)], tones, wide=.15) + lit(F, [(2.15, 1.15, 1.45, 2.3, 1)], WHITE, out=.07, glass="#8f9698") + leaf(R, 3.6, .9, .05, 2.05, "#4a2824") + lit(L, [(3.0, 1.0, 1.4, 2.2, 1)], WHITE, out=.07) + lit(B, [(2.0, 1.0, 1.4, 2.2, 1)], WHITE, out=.07)
    b += posts([(6.9, .1), (6.9, 5.7), (5.5, .1)], 2.75, red, .12) + [slab(4.8, 6.6, 1.2, 1.5, .42, .48, "#7a4a3a"), slab(4.8, 6.6, 2.0, 2.7, .72, .78, "#7a4a3a"), slab(4.8, 6.6, 3.2, 3.5, .42, .48, "#7a4a3a"), slab(5.6, 5.75, 1.3, 3.4, 0, .72, "#4a3028"), slab(4.3, 7.0, .05, .12, .85, .95, red)] + spruce(-1.0, -2.6, 3.4, 5.4, "#5a7040") + net((-2.0, -3.4), (8.0, -3.4), "#8a8f8a", high=1.2, gap=2.6)
    put("gugik-764406-672974", "Czerwonobrązowy domek z podcieniem, ul. Kolejowa 10", "a small red-brown cabin of upright boards by the railway under a low, tarred double roof whose right slope runs on over an open porch with a table and benches; one white window. A spruce hides its left end, which is guessed with the other sides.",
        [23.0218469, 53.8539154], 7.0, 5.8, colors(red, tar, WHITE, "#4f2a25", door="#4a2824"), b, cap=[.6, 3.6, .6, 5.2], seen="the front")

    put = writer(street, "ulica Ludowa", "2012-07")
    brown, tones, tar, rail = "#5f3d30", ("#5f3d30", "#54352a", "#6d483a", "#4a2f26"), "#3f3e3d", "#7a5040"
    F, L, R, B = wall(3.3), left(5.3), side(3.3, 5.3), back(3.3, 5.3)
    b = [body([(0, LOW), (3.3, LOW), (3.3, 3.2), (0, 2.35)], 0, 5.3, brown)] + slope(-.4, 3.5, -.25, 5.5, 2.32, 3.32, tar, axis="t", over=(0, 0), thick=.08) + boards(F, [(0, .05), (3.3, .05), (3.3, 3.14), (0, 2.3)], tones, wide=.14) + planks(L, 0, 5.3, .05, 2.3, tones, wide=.14) + planks(R, 0, 5.3, .05, 3.14, tones, wide=.14) + boards(B, [(0, .05), (3.3, .05), (3.3, 2.3), (0, 3.14)], tones, wide=.14)
    b += [on(L, 1.2, 4.7, y, y + .07, rail, out=.12) for y in (1.0, 1.45, 1.75, 2.1)] + [on(L, 1.4 + .4 * k, 1.45 + .4 * k, 1.03, 1.45, rail, out=.1) for k in range(9)] + [on(L, 1.4 + .4 * k, 1.45 + .4 * k, 1.78, 2.1, rail, out=.1) for k in range(9)]
    b += slope(3.3, 4.2, .3, 3.0, 1.75, 1.5, "#7a3a34", "#69302b", axis="t", over=(0, 0), step=.3) + [slab(3.36 + 0 * j, 3.95, .45 + .2 * k + .1 * (j % 2), .63 + .2 * k + .1 * (j % 2), .1 + .19 * j, .27 + .19 * j, ("#b58a5c", "#9a6f45", "#c9a274")[(k + j) % 3]) for k in range(11) for j in range(7)] + posts([(4.05, .35), (4.05, 2.95)], 1.55, "#7a3a34", .08) + plankdoor(R, 3.7, .85, .05, 1.9, ("#6a4438", "#5d3a2f"), frame="#4a2f26", out=.09)
    b += pent(.3, 3.0, 5.35, 6.7, 1.9, 1.75, "#6a4a3c", "#9a9a94", over=(.1, .15)) + [slab(.2, .3, 5.5, 6.4, .3, 1.5, "#4a86b5")]
    put("gugik-762955-671287", "Brązowa szopa z drabinami, ul. Ludowa 23", "a tall narrow shed of brown upright boards under one tarred slope beside a little house, seen in July 2012 from three sides: a blank front, wooden ladders hung on its low side and, on the high side, a wood store under a red awning and a plank door. The back is guessed.",
        [22.9983546, 53.8394787], 3.3, 5.3, colors(brown, tar, rail, "#4a2f26", door="#6a4438"), b, cap=[.5, 2.8, .5, 4.8], seen="the front and both sides")

    put = writer(street, "ulica Pensjonatowa", "2024-08")
    brown, shade, lid, rib = "#5f3a35", "#4f2f2b", "#6a4642", "#5a3a37"
    F, L, R, B = wall(6.5), left(6.4), side(6.5, 6.4), back(6.5, 6.4)
    b = gable(0, 6.5, 0, 6.4, 2.45, 3.05, 2.45, 3.25, brown, lid, rib, f=.12, k=.12, l=.15, r=.15, step=.2, trim="#6d4a45") + [on(q, .16 * k, .16 * k + .05, .05, 2.4, shade, out=.02) for q, n in ((L, 6.4), (R, 6.4), (B, 6.5)) for k in range(1, int(n / .16))]
    b += [q for a, z, c in ((.25, 3.1, "#5d3c37"), (3.35, 6.1, "#6d3f36")) for q in [on(F, a, z, .05, 2.3, c, out=.05)] + [on(F, a + .09 * k, a + .03 + .09 * k, .1, 2.25, shade, out=.062) for k in range(1, int((z - a) / .09))] + [on(F, (a + z) / 2 - .05, (a + z) / 2 + .05, .75, .95, "#2f2a29", out=.08)]] + [on(F, 3.15, 3.3, 0, 2.45, "#b5b0ac", out=.07)]
    b += [slab(-3.6 + .12 * j, -.6 + .1 * j, 1.0 + .22 * k, 1.18 + .22 * k, .1 * j, .09 + .1 * j, ("#9a7a5c", "#7d6048", "#b5946f")[(k + j) % 3]) for k in range(12) for j in range(6)] + [slab(-1.2, -1.12, .2, 1.3, .1, 1.9, "#d9d9d6"), slab(-2.6, -1.8, -.6, .1, 0, 1.05, "#2f3236")] + [slab(6.7, 6.8, 4.0, 4.9, 0, 1.8, "#7d8f94"), slab(8.6, 9.5, 1.6, 2.5, 0, 1.7, "#8f8576")] + [prism([(7.6 + .8 * c, -1.4 + .8 * s) for c, s in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))], 0, .55, "#c5c2ba")]
    put("gugik-757619-673920", "Brązowy garaż blaszany na placu budowy, ul. Pensjonatowa 17", "a double garage of brown ribbed sheet with a very low gable and two up-and-over gates of slightly different browns, a stack of old boards on its left and building site odds and ends on its right. The back is guessed.",
        [22.9196899, 53.8657728], 6.5, 6.4, colors(brown, lid, shade, shade, door="#5d3c37"), b, cap=[.6, 5.9, .6, 5.8], seen="the front and both sides")

    put = writer(street, "ulica Usługowa", "2024-09")
    tin, shade, lid = "#b0b3b0", "#969a97", "#c5c9c9"
    F, L, R, B = wall(5.9), left(5.1), side(5.9, 5.1), back(5.9, 5.1)
    b = [body([(0, LOW), (5.9, LOW), (5.9, 2.4), (0, 2.2)], 0, 5.1, tin)] + slope(-.08, 6.1, -.08, 5.2, 2.22, 2.46, lid, "#aeb3b3", axis="t", over=(0, 0), step=.2, thick=.05) + [on(q, .16 * k, .16 * k + .04, .05, 2.18, shade, out=.02) for q, n in ((F, 5.9), (L, 5.1), (B, 5.9), (R, 5.1)) for k in range(1, int(n / .16))]
    b += [q for a in (.12, 2.62) for q in (on(R, a, a + 2.36, 2.12, 2.18, "#7a7f7e", out=.05), on(R, a, a + .05, .05, 2.15, "#7a7f7e", out=.05), on(R, a + 2.31, a + 2.36, .05, 2.15, "#7a7f7e", out=.05), on(R, a + 1.12, a + 1.24, .85, 1.0, "#3a3d3c", out=.06))] + net((-1.4, -1.8), (7.4, -1.8), "#9aa0a0", high=1.7, gap=2.9) + net((7.4, -1.8), (7.4, 6.0), "#9aa0a0", high=1.7, gap=2.6)
    put("gugik-760046-669623", "Ocynkowany garaż na pustej parceli, ul. Usługowa", "a double garage of bright galvanised sheet on a bare building plot, two gates with thin frames in the right side, plain ribbed walls to the street and to the left, as the pictures show, behind a temporary mesh fence. The back is guessed.",
        [22.9528786, 53.8260530], 5.9, 5.1, colors(tin, lid, shade, shade, door=shade), b, cap=[.6, 5.3, .5, 4.6], seen="three sides")

    put = writer(street, "ulica Wojciech", "2013-05")
    old, tones, sheet, rib = "#5f5048", ("#5f5048", "#54463f", "#6d5d54", "#4a3e38"), "#a9cdc6", "#8fb5ae"
    F, L, R, B = wall(6.4), left(3.6), side(6.4, 3.6), back(6.4, 3.6)
    b = [across(0, 6.4, [(0, LOW), (3.6, LOW), (3.6, 3.05), (0, 2.2)], old)] + slope(-.3, 3.6, -.35, 3.85, 2.18, 3.17, sheet, rib, over=(0, 0), step=.16) + slope(3.6, 6.7, -.35, 3.85, 2.18, 3.17, "#dfe5e4", "#c5cfce", over=(0, 0), step=.16) + planks(F, 0, 6.4, .05, 2.15, tones, wide=.18, ragged=.03) + boards(L, [(0, .05), (3.6, .05), (3.6, 2.15), (0, 3.0)], tones, wide=.18) + boards(R, [(0, .05), (3.6, .05), (3.6, 3.0), (0, 2.15)], tones, wide=.18) + planks(B, 0, 6.4, .05, 3.0, tones, wide=.2)
    b += [slab(.2 + .3 * k, .46 + .3 * k, -.6 + .06 * j, -.1, .02 + .16 * j, .16 + .16 * j, ("#8f4a3c", "#7d4034", "#a05646")[(k + j) % 3]) for k in range(20) for j in range(3 if k % 5 else 2)] + plankdoor(B, 3.4, 1.2, .05, 2.0, tones, out=.07) + [face(R, [(1.9, 1.2), (2.05, 1.15), (2.4, 1.9), (2.75, 2.3), (2.65, 2.36), (2.3, 2.05)], "#a59a8c", out=.08), face(R, [(2.1, 1.5), (2.2, 1.4), (2.95, 1.5), (2.95, 1.6)], "#a59a8c", out=.09)] + net((-1.4, -1.8), (7.6, -1.8), "#9a9f9c", high=1.4, gap=2.7) + clump(-.8, -.8, 1.8, 1.7, "#6d9048", "#7da055") + clump(7.4, 1.2, 1.8, 1.7, "#6d9048", "#7da055")
    put("gugik-767648-674336", "Szopa pod turkusową blachą, Wojciech 3", "a low shed of weathered upright boards under one slope of corrugated sheet, half turquoise and half white, that climbs away from the lane; red roof tiles stacked along its blank front and a bleached root hung on its right end; seen in May 2013 from three places. The back is guessed.",
        [23.0721887, 53.8644650], 6.4, 3.6, colors(old, sheet, "#6d5d54", "#4a3e38", door=old), b, cap=[.6, 5.8, .5, 3.2], seen="the front and both ends")
    F, L, R, B = wall(10.2), left(4.1), side(10.2, 4.1), back(10.2, 4.1)
    b = [across(0, 10.2, [(0, LOW), (4.1, LOW), (4.1, 2.45), (0, 2.8)], old)] + slope(-.3, 10.5, -.4, 4.35, 2.88, 2.46, "#8fa5a0", "#7a908b", over=(0, 0), step=.2) + planks(F, 0, 10.2, .05, 2.75, tones, wide=.18, ragged=.03) + boards(L, [(0, .05), (4.1, .05), (4.1, 2.75), (0, 2.4)], tones, wide=.18) + boards(R, [(0, .05), (4.1, .05), (4.1, 2.4), (0, 2.75)], tones, wide=.18) + planks(B, 0, 10.2, .05, 2.4, tones, wide=.2)
    b += plankdoor(F, 4.3, 1.5, .1, 2.0, ("#6a6a6c", "#5d5d60", "#77777a"), leaves=2) + slope(3.3, 5.3, -.25, 0, 2.05, 2.15, "#7a6a60", over=(0, 0), thick=.05) + [on(F, 8.7, 9.05, 1.9, 2.2, "#c9cdca", out=.06)] + lit(B, [(3.0, .8, 1.2, 1.8, 2), (7.0, .8, 1.2, 1.8, 2)], "#6d5d54", out=.06) + net((-1.6, -2.2), (7.0, -2.2), "#9a9f9c", high=1.4, gap=2.8) + [slab(t, t + .16, -2.28, -2.12, 0, 1.5, "#b5b2aa") for t in (-1.6, 1.2, 4.0, 6.9)] + grid(((7.0, -2.2), (11.4, -2.2)), 0, 4.4, .1, 1.2, "iron", "#a5aaa8")
    b += tree(1.2, -1.2, 1.9, .8, 2.5, ("#6d9048", "#7da055", "#5f803c")) + tree(6.9, -1.2, 1.7, .8, 2.4, ("#6d9048", "#7da055", "#5f803c"))
    put("gugik-767682-674343", "Długa szopa z szarymi wrotami, Wojciech 5", "a long low shed of nearly black weathered boards in an orchard under a sheet roof that falls to the back: a grey double door under a little ledge, a pale enamel plate near the right end, a mesh fence on concrete posts before it; seen in May 2013 from three places. The back is guessed.",
        [23.0727167, 53.8645109], 10.2, 4.1, colors(old, "#8fa5a0", "#6d5d54", "#4a3e38", door="#6a6a6c"), b, cap=[.6, 9.6, .5, 3.6], seen="the front and both ends")


def herringbone(line, a, z, y0, tops, skin, shade, step=.3):
    """A field of slanting boards in two halves that rise to its middle, from y0 up to the heights `tops` at its two edges and its middle."""
    m, (ya, yz, ym) = (a + z) / 2, tops
    b = [face(line, [(a, y0), (z, y0), (z, yz), (m, ym), (a, ya)], skin, out=.045), on(line, m - .02, m + .02, y0, ym, shade, out=.06)]
    for p, q, top in ((a, m, min(ya, ym)), (z, m, min(yz, ym))):
        for k in range(int((top - y0 - abs(q - p)) / step) + 1):
            y = y0 + step * k
            pts = [(p, y), (p, y + .03), (q, y + abs(q - p) + .03), (q, y + abs(q - p))]
            b.append(face(line, pts[::-1] if p < q else pts, shade, out=.055))
    return b


def kwasna3(street):
    """The house at the crossing of Kwaśna, seen from three sides."""
    put = writer(street, "ulica Kwaśna", "2024-08")
    skin, joint, brown, white, mint, groove, tile, rib, pick, post = "#dedbd2", "#b9b5aa", "#43312c", "#eeece6", "#c3d1cb", "#9db0a8", "#5a4740", "#4a3a34", "#5a3a32", "#7a4438"
    F, R, L, B, K = wall(9.7), side(9.7, 7.2), left(11.0), back(5.5, 11.0), back(9.7, 7.2, 5.5)
    b = [across(0, 9.7, [(0, LOW), (7.2, LOW), (7.2, 4.4), (0, 4.4)], skin), face(R, [(0, 4.4), (7.2, 4.4), (3.6, 6.95)], skin, out=0, near=-7.0), body([(0, LOW), (5.5, LOW), (5.5, 5.5), (2.6, 6.95), (0, 5.6)], 3.6, 11.0, skin), slab(0, 5.5, 1.7, 3.6, LOW, 5.55, skin)]
    b += slope(2.6, 10.0, -.4, 3.6, 4.2, 7.05, tile, rib, over=(0, 0), step=.32) + slope(4.9, 10.0, 3.6, 7.6, 7.05, 4.2, tile, rib, over=(0, 0), step=.32)
    hip = lambda t: (5.52 + (t + .35) * 1.53 / 2.95 - 4.485) / .7125                                             # the edge where the front slope meets the roof of the wing, by its place along the street
    face_y = lambda d: 4.2 + (d + .4) * .7125

    def sheet(axis, a, z, ends, lift=.01, thick=.08, color=tile):
        """A piece of roof between two level lines: (its two sides, its height) at a and at z along the axis."""
        q = [r for e in ends for r in e[:2]]
        rect = [a, z, min(q), max(q)] if axis == "t" else [min(q), max(q), a, z]
        ys = [e[2] + lift for e in ends]
        return dict(shape="loft", axis=axis, rect_m=[round(v, 3) for v in rect], from_m=round(min(ys), 3), to_m=round(max(ys) + thick, 3),
                    ends_m=[[round(e[0], 3), round(e[1], 3), round(y, 3), round(y + thick, 3)] for e, y in zip(ends, ys)], color=color, top=color)
    h0 = hip(-.35)
    b += [sheet("d", -.4, h0, ((-.35, 2.6, 4.2), (-.35, 2.6, face_y(h0)))), sheet("d", h0, 3.6, ((-.35, 2.6, face_y(h0)), (2.59, 2.6, 7.05)))]
    b += [sheet("d", -.4, hip(t), ((t - .025, t + .025, 4.2), (t - .025, t + .025, face_y(hip(t)))), .09, .025, rib) for t in [2.6 - .3364 * k for k in range(9)]]
    b += [sheet("t", -.35, 2.6, ((h0, 3.61, 5.52), (3.6, 3.61, 7.05)))] + [sheet("t", -.35, (d * .7125 + 4.485 - 5.52) / 1.53 * 2.95 - .35, ((d - .025, d + .025, 5.52), (d - .025, d + .025, face_y(d))), .09, .025, rib) for d in (1.75, 2.07, 2.39, 2.71, 3.03, 3.35)]
    b += [sheet("t", -.35, 2.6, ((h0 - .06, h0 + .06, 5.52), (3.54, 3.66, 7.05)), .085, .05, rib)]                  # the cap over that edge
    b += slope(-.35, 2.6, 3.6, 11.35, 5.52, 7.05, tile, rib, axis="t", over=(0, 0), step=.32) + slope(2.6, 5.85, 3.5, 11.35, 7.05, 5.42, tile, rib, axis="t", over=(0, 0), step=.32)
    b += [on(F, -.3, 10.0, 4.02, 4.2, brown, out=.42, near=.3), slab(-.3, 10.0, -.52, -.4, 4.08, 4.2, brown)] + [face(R, [(-.4, 4.0), (3.6, 6.85), (3.6, 7.08), (-.4, 4.23)], brown, out=.34, near=.28), face(R, [(3.6, 6.85), (7.6, 4.0), (7.6, 4.23), (3.6, 7.08)], brown, out=.34, near=.28)]
    b += grid(((-.2, .15), (9.9, .15)), 0, 10.1, 4.55, .34, "iron", "#2f2b2a") + stack(5.1, 3.9, 6.0, 8.0, "#8f8a82", .9, .55)
    b += pipes([(.05, -.1), (9.65, -.1)], 4.05, brown, .09)
    b += joints(F, 0, 9.7, [.35 + .25 * k for k in range(16)], joint) + [face(L, [(9.25, 4.38), (11.0, 4.38), (9.25, 5.6)], skin, out=0, near=-.3)] + joints(B, 0, 5.5, [.35 + .3 * k for k in range(17)], joint)
    for k in range(26):                                                       # the siding of the two sides goes up under the roof
        y = .35 + .25 * k
        if y < 5.4:
            b.append(on(L, 0, 11.0 if y < 4.3 else 9.2, y, y + .03, joint, out=.02))
        e = max(0, (y - 4.3) / .708)
        if e < 3.3:
            b.append(on(R, e, 7.2 - e, y, y + .03, joint, out=.02))
    b += herringbone(F, 3.1, 4.15, .1, (4.0, 4.0, 4.0), mint, groove) + herringbone(R, 3.0, 3.95, .1, (6.4, 6.6, 6.8), mint, groove) + herringbone(L, 6.8, 7.85, .1, (5.4, 5.4, 5.4), mint, groove)
    b += lit(F, [(1.85, .95, 1.3, 2.55, 1), (5.2, .95, 1.3, 2.55, 2), (7.45, .95, 1.3, 2.55, 1)], white, brown, .08, sill=brown)
    b += lit(R, [(2.0, .9, 1.3, 2.55, 2), (2.3, .85, 3.75, 5.0, 1), (5.45, .5, 1.3, 2.4, 1)], white, brown, .08, sill=brown)
    b += lit(L, [(1.2, 1.1, 3.75, 5.0, 1), (4.0, .85, 1.2, 2.5, 1), (.9, .5, 1.2, 2.4, 1)], white, brown, .08, sill=brown) + lit(L, [(5.3, 1.3, 3.0, 5.1, 2)], white, brown, .08) + leaf(L, 1.8, .85, .15, 2.25, "#4a2f28", brown, glass=((.3, .7, .6, .85),))
    b += grid(((-.2, 6.45), (-.2, 4.95)), 0, 1.5, 3.0, .95, "boards", "#5a352b")
    b += lit(B, [(1.6, 1.0, 1.3, 2.55, 2), (3.9, 1.0, 1.3, 2.55, 2), (1.6, 1.0, 3.75, 5.0, 2), (3.9, 1.0, 3.75, 5.0, 2)], white, brown, .08) + lit(K, [(2.1, 1.0, 1.3, 2.55, 2)], white, brown, .08)
    b += [slab(-2.0, 0, 8.2, 11.1, -.3, .12, "#8f8a82")] + [slab(-1.95, -1.8, d, d + .14, .1, 2.4, brown) for d in (8.3, 9.6, 10.9)] + slope(-2.2, 0, 8.0, 11.3, 2.42, 3.05, tile, rib, axis="t", over=(0, 0), step=.3) + [slab(-1.95, -1.88, 8.4, 9.7, .3 + .2 * k, .42 + .2 * k, brown) for k in range(4)]
    b += lane((-1.2, -1.3), (10.9, -1.3), "pales", pick, post, ("#8f8b84", .3), 1.35, 2.7, post, wide=.2) + lane((10.9, -1.3), (10.9, 9.0), "pales", "#7d4f42", post, ("#8f8b84", .3), 1.35, 2.7, post, wide=.2)
    b += [slab(t, t + .3 + .05 * (k * 7 % 4), d - .34, d, -.5, .34 - .2 * j + .05 * (k * 5 % 4), c) for j in range(4) for k in range(29) for t, d in [(-1.2 + .4 * k + .2 * (j % 2), -1.42 - .3 * j - .03 * (k * 3 % 4))] for c in [("#8d867c", "#a5988d", "#9a7f72", "#b5aa9d", "#7f7a72")[(k * 3 + j) % 5]]]
    b += clump(-1.9, 1.6, 2.4, 3.9, "#6f8f45", "#83a052") + clump(-2.6, -.1, 2.0, 1.3, "#5d7f3c")
    put("250081598", "Dom z polami desek w jodełkę, ul. Kwaśna 3", "a house on a bank of field stones at a crossing, clad in pale level siding with a field of mint boards laid in a herringbone on each side that is seen; three single windows deep in brown reveals towards Kwaśna, a snow rail along the brown eave, a gable with one window above another and a narrow one beside them; the wing towards the garden has two storeys, a French window with a brown rail and a porch on timber posts. Brown pickets between dusty-red posts. The back is guessed.",
        [22.9761278, 53.8473129], 9.7, 11.0, colors(skin, tile, white, "#a5a097", door="#4a2f28", chimney="#8f8a82"), b, cap=[1, 5, 2.2, 6.5], seen="the front, the gable at the crossing and the side to the garden")


PARTS = (kwasna3, fields, yards, sheds, gardens, corners, wisniowa, larger, halls, lakes,)
