"""Houses of the open list that were called hidden, blurred or newer than Street View, read off another public street panorama (Look Around of Apple Maps, undated,
taken on days of late spring) and off the orthophoto of 2025 (round fifty-two). Plans, eaves, ridges and slopes from the GUGiK surface model, places along the
walls read off the panoramas. What no picture shows is guessed and says so."""
from market import dates as _dates
from schematy8 import slab
from schematy11 import on
from schematy12 import colors, unlined
from schematy13 import face
from schematy15 import MONTHS, streets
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
from schematy34 import extrude, garage, gable_bay
from schematy35 import back
from schematy36 import along, gable
from schematy37 import panels, windows

MONTHS.setdefault("look", "an undated picture of late spring")
DATES = {
    "244877265": (1985, 2010, "small church building in the style of the basilica"),
    "1085184708": (2019, 2025, "parsonage, being finished"),
    "440236417": (1980, 1998, "terrace of three houses"),
    "247162221": (1975, 1990, "cube of two storeys"),
    "268867042": (1995, 2008, "house behind the noise wall"),
    "245272618": (1970, 1985, "workshop hall with a glazed long wall"),
    "440237462": (1980, 1995, "low house of white silicate blocks"),
    "1085122141": (1985, 1998, "office building, renewed"),
    "439564710": (1998, 2010, "wholesale hall with a raised front"),
    "247156443": (1970, 1985, "cube of two storeys"),
    "439564725": (2008, 2020, "hall of steel panels"),
    "247156432": (1965, 1985, "house with a steep roof, renewed"),
    "440236335": (2012, 2022, "unrendered house of cellular concrete"),
    "440236374": (1978, 1995, "house of white silicate blocks, partly unrendered"),
    "440236451": (1930, 1965, "long store of silicate and red brick"),
    "246279412": (1975, 1992, "house with a steep roof and a dormer"),
    "440049595": (1975, 1995, "workshop behind a house"),
    "440042807": (1985, 2000, "half of a twin house"),
    "440049905": (1998, 2011, "house under a tiled roof with cross gables"),
    "439575962": (1980, 2000, "yard house over garages"),
    "440049904": (1980, 1998, "tall narrow house"),
    "440049534": (1985, 2005, "house with a garage in the basement"),
    "440236285": (1970, 1990, "two-storey yard building"),
    "440237601": (1970, 1990, "house in siding with a low garage"),
    "439564758": (1925, 1960, "long house of silicate brick, on its plan in 1944"),
    "540504595": (1950, 1980, "house of the foresters under a steep roof"),
    "247162202": (1925, 1955, "small timber house with a lean-to"),
    "247407880": (1950, 1975, "house with a steep roof and a dormer"),
    "1085382103": (1988, 2003, "house with its gable to the street"),
    "440236398": (1975, 1995, "row of workshops at the end of a yard"),
    "440049723": (1990, 2005, "narrow house with an uneven gable"),
    "247016051": (1965, 1985, "low house under a flat roof"),
    "440236424": (1985, 2005, "angular low building"),
    "439594692": (1960, 1985, "house under a tiled gable, clad in half logs later"),
    "439594814": (1960, 1985, "rear wing of the same house"),
    "252113632": (2018, 2025, "new house of hollow brick, not rendered"),
    "245272549": (2005, 2018, "villa with bands of stone"),
    "gugik-765194-672962": (2016, 2023, "timber frame with solar panels"),
    "439594916": (1995, 2012, "garage with rooms over it, renewed"),
    "440236408": (1960, 1985, "yard buildings"),
    "1135268102": (1955, 1980, "shed of upright boards"),
    "440236352": (1970, 1990, "workshop and sheds of blocks"),
    "440050128": (1975, 1995, "eight-sided pavilion"),
    "245866532": (1985, 2003, "long shop wing with a rounded entrance"),
    "440039755": (1920, 1935, "terrace of the sawmill workers' estate, twin of number 1, which the register puts in the 1920s; the two look alike on the aerial photographs of October 1944"),
    "440042757": (1975, 1995, "long works hall, renewed"),
}
WHITE, DARK, GREY, IRON = "#f0f0ec", "#34302e", "#8c8a86", "#2f3234"


def dates():
    built = {e["target"].removeprefix("building-").removeprefix("osm-way-") for e in entries({})}
    built -= {"247162202"}                                              # Borki 13 looks older than the lists have it; the open list asks about it
    return _dates({k: v for k, v in DATES.items() if k in built})


def entries(h):
    out = []
    street = streets(out, DATES)
    for part in PARTS:
        part(street)
    for e in unlined(out):
        e["params"]["blocks"] = [b for b in e["params"]["blocks"] if b.get("outline_m") != []]
        way = e["target"].removeprefix("building-osm-way-")
        finish(e, {}, {})
        e["params"]["blocks"] = settle(clear(e["params"]["blocks"], e["params"]["colors"]))
        e["evidence"] = e["evidence"].replace("read off Street View", "read off Look Around")
        for s in e["sources"]:
            if s.get("date") == "look":
                s.update(name=s["name"].replace("Google Street View", "Apple Maps, Look Around").replace(", look (", ", undated (") , url="https://maps.apple.com/look-around", license="(c) Apple; consulted as reference", date="2026-12-27")
        if e["target"].endswith(tuple(TURN)):
            e["params"]["frame_turn_deg"] = TURN[way]
        if not way.isdigit():                                             # from the register or the survey, not from OpenStreetMap
            e["target"] = f"building-{way}"
    return out


TURN = {"440236417": 15.9}


def hip(t0, t1, d0, d1, eave, ridge, color, r0, r1, o=.45, under=None, axis="d"):
    """A hipped roof over a rectangle: its ridge from r0 to r1, along the street ("d") or into the plot ("t"), in the middle of the other side."""
    m = (d0 + d1) / 2 if axis == "d" else (t0 + t1) / 2
    ends = [(r0, m), (r1, m)] if axis == "d" else [(m, r0), (m, r1)]
    return [tent([(t0 - o, d0 - o), (t1 + o, d0 - o), (t1 + o, d1 + o), (t0 - o, d1 + o)], ends, eave, ridge, color, under=under or color)]


def box(t0, t1, d0, d1, y, color):
    return slab(t0, t1, d0, d1, LOW, y, color)


def arch(line, s, w, y0, y1, color, out=.03, n=8):
    """A field with a round head: y1 is its crown."""
    from math import cos, pi, sin
    r = w / 2
    ring = [(s - r, y0), (s + r, y0)] + [(round(s + r * cos(pi * k / n), 3), round(y1 - r + r * sin(pi * k / n), 3)) for k in range(n + 1)]
    return face(line, ring, color, out=out)


def centre(street):
    """Beside the basilica and on Zygmuntowska."""
    put = writer(street, "ulica Kościelna", "look")
    pale, band, tile, brown = "#d9ccc9", "#cbbab6", "#7d6860", "#5a3a2c"
    F, L, R, B = wall(10.4, 0, 4.6), left(8.2), side(15.0, 8.2), back(15.0, 8.2, 4.6)
    b = [box(4.6, 15.0, 0, 8.2, 3.0, pale), box(6.4, 10.4, 8.2, 10.8, 2.9, pale)] + hip(4.6, 15.0, 0, 8.2, 2.95, 5.4, tile, 8.4, 11.2) + hip(6.4, 10.4, 7.4, 10.8, 2.85, 4.4, tile, 8.4, 8.4, axis="d")
    b += [arch(F, 2.0, 1.25, .7, 2.78, band, .03), arch(F, 2.0, .85, .7, 2.6, "#e6dedb", .045), arch(F, 4.05, 2.4, .1, 2.92, band, .03), arch(F, 4.05, 1.8, .1, 2.65, pale, .045), arch(F, 6.05, 1.35, .1, 2.8, band, .03), arch(F, 6.05, 1.0, .1, 2.65, pale, .045)]
    for s in (4.05, 6.0):
        b += [arch(F, s, .86, 1.3, 2.72, brown, .06), arch(F, s, .7, 1.38, 2.62, "#59656a", .075)] + [on(F, s - .02, s + .02, 1.38, 2.6, brown, out=.09)] + [on(F, s - .35, s + .35, y, y + .035, brown, out=.09) for y in (1.68, 1.98, 2.26)]
    b += pipes([(4.52, -.08), (15.05, -.08)], 2.9, brown) + leaf(R, 4.0, .95, .1, 2.1, brown) + lit(B, [(8.2, .9, 1.5, 2.3, 2)], brown) + clump(12.2, -.9, 2.2, .9, "#5d8040", "#6d9048") + clump(10.0, -.7, 1.2, .5, "#c9705a", "#6d9048")
    put("244877265", "Budyneczek z łukowymi oknami przy bazylice, ul. Kościelna", "a low building in the garden of the basilica, pale pink render under a hipped roof of brown tiles: three round-headed fields, the left one blind, the middle one wide with a brown barred window set to its right, the right one with its window, all under pale bands. The map draws it five metres too long at the end under the trees. The end walls, the porch behind, seen only on the orthophoto, and the back are guessed.",
        [22.9803852, 53.8428636], 15.0, 8.2, colors(pale, tile, brown, "#b8aaa6", door=brown), b, cap=[6, 14, 1, 7])

    put = writer(street, "ulica Księdza Ignacego Skorupki", "look")
    raw, light, slate = "#c2bcb2", "#d3cec4", "#3d4247"
    F, L, R, B = wall(22.6), left(12.9), side(22.6, 12.9), back(22.6, 12.9)
    b = [box(0, 22.6, 0, 12.9, 6.5, raw)] + hip(0, 22.6, 0, 12.9, 6.45, 11.2, slate, 8.8, 13.8, .8) + [slab(-.25, 22.85, -.25, 13.15, 6.1, 6.45, light)] + foot([F, L, R, B], .5, "#9d978d")
    for s, w in ((5.2, 1.7), (12.4, 1.9), (17.4, 1.9)):
        b += lit(F, [(s, w, 1.3, 2.75, 2), (s, w - .5, 4.45, 5.75, 2)], slate, light, .16, sill=light)
    b += leaf(F, 8.9, 1.0, .55, 2.75, "#4a5054", light, ((.2, .8, .45, .92),)) + lit(F, [(8.9, 1.0, 4.45, 5.75, 2), (2.0, 1.0, 4.45, 5.75, 2), (20.6, 1.0, 4.45, 5.75, 2)], slate, light, .16, sill=light) + leaf(F, 15.0, 1.0, .5, 2.5, "#4a5054", light)
    b += [slab(7.9, 9.9, -1.2, 0, 0, .5, "#a8a297"), slab(7.9, 9.9, -1.6, -1.2, 0, .25, "#a8a297")] + [on(F, 0, 22.6, 3.45, 3.62, light, out=.08)]
    b += [q for y0, y1 in ((1.3, 2.75), (4.45, 5.75)) for w, n in ((L, 3), (R, 3)) for q in windows(w, n, 12.9, 1.2, y0, y1, slate, case=light, wide=.14)] + [q for y0, y1 in ((1.3, 2.75), (4.45, 5.75)) for q in windows(B, 6, 22.6, 1.2, y0, y1, slate, case=light, wide=.14)]
    b += stack(8.0, 6.0, 9.6, 12.0, slate, .8, .6) + stack(14.6, 6.9, 9.4, 12.0, slate, .8, .6) + thujas((3.2, -3.4), (21.4, -3.4), 5, 3.0, 5.6, ("#7a8f3c", "#87993f", "#6d8236"))
    put("1085184708", "Plebania w remoncie, ul. Skorupki 4", "a big parsonage of two storeys under a low hipped roof of graphite sheet, still in bare grey undercoat: broad windows below and narrower ones above in light raised frames, a cornice and a band between the floors. The scaffolding and the blue foil in the windows of that day are left out, so the panes are guessed; so are the axes behind the row of old thujas, the sides and the back.",
        [22.9802876, 53.8424864], 22.6, 12.9, colors(raw, slate, slate, "#9d978d", door="#4a5054", chimney=slate), b, cap=[2, 20, 2, 11])

    put = writer(street, "ulica Zygmuntowska", "look")
    cream, brown, door, sheet = "#efe9da", "#4a3a36", "#6d4032", "#9aa0a3"
    b, fl = [], []
    for t0, t1, d0, y, yb in ((0, 4.4, 0, 7.3, 7.9), (4.4, 10.0, 3.3, 7.3, 7.9), (10.0, 15.7, 3.6, 7.3, 7.9)):
        b += [across(t0, t1, [(d0, LOW), (16.4, LOW), (16.4, yb), (d0, y)], cream)] + slope(t0 - .1, t1 + .1, d0 - .45, 16.6, y, yb + .05, brown, over=(0, 0), thick=.16)
    b += [box(15.7, 21.6, 10.6, 17.6, 6.0, "#c9c5bd")] + slope(15.6, 21.8, 10.2, 17.8, 6.0, 7.6, brown, over=(0, 0)) + [box(15.7, 21.3, 5.8, 10.6, 6.6, "#b9b4ac")] + slope(15.6, 21.8, 5.4, 10.8, 6.6, 8.2, brown, over=(0, 0))
    A, C, D, E_ = wall(4.4), wall(5.6, 3.3, 4.4), wall(5.7, 3.6, 10.0), wall(5.6, 5.8, 15.7)
    b += lit(A, [(2.15, 1.3, 1.8, 3.2, 2), (2.15, 1.3, 4.65, 6.05, 2)], WHITE, sill=brown) + lit(C, [(3.4, 1.4, 1.65, 3.1, 2), (3.4, 2.5, 4.4, 6.0, 2)], WHITE, sill=brown) + lit(D, [(2.6, 2.2, 4.4, 5.8, 3)], WHITE, sill=brown) + lit(E_, [(1.6, 2.2, 4.1, 6.1, 2)], "#5a4a42")
    for q, s in ((A, 2.2), (C, 3.0), (D, 2.4)):
        b += [arch(q, s, 1.0, 6.4, 6.95, "#e2dccb", .04), arch(q, s, .8, 6.45, 6.88, "#4d575c", .055)]
    b += leaf(C, 2.05, .95, .55, 2.75, door, None, ((.35, .65, .62, .85),)) + leaf(D, 2.6, .95, .55, 2.6, door) + foot([A, C, D], .5, "#a5573f")
    b += [slab(4.4, 16.2, 1.6, 3.6, 3.75, 3.95, cream), slab(4.3, 16.3, 1.45, 3.6, 3.93, 4.02, brown)] + grid(wall(11.9, 1.65, 4.4), 0, 11.9, 4.02, .95, "iron", IRON) + [dict(slab(t - .16, t + .16, 1.7, 2.02, 0, 3.75, "#f4f1e8"), shape="column") for t in (5.0, 10.0, 15.9)]
    b += pipes([(4.42, -.06), (10.0, 3.5), (15.6, 3.5)], 7.2, brown) + [slab(5.4, 7.6, 1.6, 3.3, 0, .5, "#a5573f"), slab(5.4, 7.6, 1.2, 1.6, 0, .25, "#a5573f")]
    b += [q for y0, y1 in ((1.4, 2.8), (4.4, 5.8)) for q in windows(back(15.7, 16.4, 1.7), 5, 14.0, 1.2, y0, y1, WHITE)] + lit(((0, 0), (1.7, 16.4))[::-1], [(5.0, 1.0, 4.4, 5.7, 2), (11.5, 1.0, 4.4, 5.7, 2)], WHITE)
    b += thujas((8.2, -2.6), (13.4, -1.6), 6, 1.0, 2.0) + [q for t, c in ((1.0, "#c95f7d"), (2.4, "#e0b03c"), (3.6, "#5d8040")) for q in clump(t, -1.0, 1.1, .5, c, "#6d9048")] + cypress(17.6, 4.2, 2.2, 5.2)
    put("440236417", "Kremowy szereg z balkonem na kolumnach, ul. Zygmuntowska 51", "a row of three narrow houses in cream render that step back one behind the other: small half-round windows under the flat brown eaves, broad white windows, brown doors, and over them one long balcony with a rail of curled iron on white columns; at its end a higher part faced with pale shingles. The end part, the back and the left wall, which only the neighbour sees, are guessed.",
        [22.9686686, 53.8464149], 23.0, 20.7, colors(cream, brown, WHITE, "#a5573f", door=door), b, cap=[2, 14, 5, 15])

    put = writer(street, "ulica Borki", "look")
    sand, base, brown, green = "#cfc4b3", "#8f4a3c", "#4a3631", "#4a6f38"
    b = [box(4.7, 10.5, 1.4, 13.9, 3.9, sand), box(0, 10.5, 1.4, 11.6, 7.0, sand), box(4.7, 10.4, 0, 1.4, 4.95, sand)] + hip(0, 10.5, 1.4, 11.6, 6.95, 9.4, brown, 4.9, 5.6, .6)
    F, G, L, R, B = wall(5.7, 0, 4.7), wall(10.5, 1.4), ((0, 11.6), (0, 1.4)), side(10.5, 11.6), back(10.5, 11.6)
    b += [slab(3.0, 10.7, -.45, 1.4, 4.95, 5.12, brown), on(F, 0, 5.7, 0, 1.85, base, out=.03, pattern="brick"), on(G, 0, 4.7, 0, 1.85, base, out=.03, pattern="brick"), on(R, 0, 10.2, 0, 1.85, base, out=.03, pattern="brick")] + grid(wall(6.4, -.3, 4.2), 0, 6.4, 5.12, .85, "iron", "#a9aeb0") + [on(side(10.6, 1.4), 0, 1.5, 5.88, 5.94, "#a9aeb0", out=.02)]
    b += lit(F, [(2.6, 2.0, 2.8, 4.25, 3)], WHITE, sill=brown) + lit(G, [(3.55, 1.65, 3.4, 4.7, 3), (3.4, 1.6, 5.6, 6.75, 3)], WHITE, sill=brown) + lit(G, [(7.6, 1.3, 5.15, 6.7, 2)], WHITE) + [slab(3.0, 4.7, .4, 1.4, 4.62, 4.8, brown)] + pipes([(4.62, -.06), (10.46, -.06)], 4.9, brown)
    b += lit(L, [(3.0, 1.2, 2.8, 4.1, 2), (7.2, 1.2, 2.8, 4.1, 2), (3.0, 1.2, 5.4, 6.6, 2), (7.2, 1.2, 5.4, 6.6, 2)], WHITE) + lit(R, [(5.0, 1.2, 2.8, 4.1, 2), (5.0, 1.2, 5.4, 6.6, 2)], WHITE) + lit(B, [(2.6, 1.2, 5.4, 6.6, 2), (7.6, 1.2, 5.4, 6.6, 2)], WHITE)
    b += stack(4.2, 7.2, 8.4, 10.3, "#8a4a3c", .7, .5, pattern="brick") + thujas((-2.4, -5.2), (4.6, -4.3), 8, 1.25, 2.9, ("#55702f", "#637f36", "#4a6429")) + clump(6.6, -2.2, 1.9, 1.5, green) + cypress(5.6, -3.4, 1.3, 1.9, ("#7a8f3c", "#87993f", "#6d8236"))
    b += [slab(t - r, t + r, d - r, d + r, 0, r * 1.2, c) for t, d, r, c in ((7.4, -4.6, .3, "#c5bfb4"), (8.2, -4.1, .24, "#aaa59b"), (8.9, -4.8, .28, "#bdb6aa"), (9.5, -4.0, .22, "#c5bfb4"))] + clump(8.7, -4.4, 1.3, .55, "#d9b83c", "#8a5a9a") + lane((-2.6, -6.3), (10.6, -6.0), "iron", "#7a4038", None, ("#8f8a82", .16), 1.25, 2.6)
    put("247162221", "Piaskowy dom z wykuszem i skalniakiem, ul. Borki 11", "a cube of two storeys under a low hipped roof, sand render over a high base of red-brown brick; on the right a ground-floor room steps out and carries a terrace with a light iron rail, white windows in threes, a dark brown edge round the roofs. A row of thujas, a rock garden and a low brown iron fence stand before it. The door is not in the picture; the left side, the back and the chimney are guessed.",
        [22.9701305, 53.8516637], 10.5, 13.9, colors(sand, brown, WHITE, base, door="#4a3a34", chimney="#8a4a3c"), b, cap=[1, 9.5, 3, 10])


def edge(street):
    """Behind the noise wall and at the works on Turystyczna."""
    put = writer(street, "ulica Wojska Polskiego", "look")
    pale, lid, rib, brick = "#ddd6c6", "#6d5a55", "#5e4c48", "#c9a24a"
    b = along(0, 16.3, 0, 9.1, 3.4, 6.8, 3.4, 4.55, pale, lid, rib, l=.35, r=0, o=.45, step=.3) + [box(16.3, 23.1, 0, 14.6, 3.25, pale), tent([(15.9, -.45), (23.55, -.45), (23.55, 14.9), (15.9, 14.9)], [(19.3, 4.6), (19.3, 14.9)], 3.1, 6.85, lid), across(16.3, 23.1, [(14.5, 3.2), (14.6, 3.2), (14.6, 3.3), (14.5, 3.3)], pale), face(back(23.1, 14.6, 16.3), [(0, 3.2), (6.8, 3.2), (3.8, 6.75)], pale, out=0, near=-.2)]
    F, L, R, B = wall(23.1), left(9.1), side(23.1, 14.6), back(23.1, 14.6, 16.3)
    b += stack(3.1, 4.0, 5.8, 7.4, brick, .7, .55, pattern="brick") + slope(17.9, 18.6, 1.2, 2.3, 4.42, 5.22, "#4d575c", over=(0, 0), thick=.06)
    b += lit(F, [(3.0, 1.4, .9, 2.3, 2), (6.6, 1.4, .9, 2.3, 2), (13.2, 1.4, .9, 2.3, 2), (19.6, 1.8, .9, 2.3, 3)], WHITE) + leaf(F, 10.0, 1.0, .1, 2.2, "#5a4038") + lit(L, [(4.5, 1.2, .9, 2.3, 2), (4.5, 1.1, 3.8, 4.9, 2)], WHITE) + windows(R, 3, 14.6, 1.2, .9, 2.2, WHITE) + lit(B, [(3.4, 1.4, .9, 2.3, 2)], WHITE)
    put("268867042", "Dom za ekranem pod brązową blachą, ul. Wojska Polskiego", "a house of which the road sees only the roof over the green noise wall: a long ridge that ends in a hip, with a little roof window, in brown ribbed sheet, a chimney of yellow brick near its left end. All the walls and openings are guessed.",
        [22.9577462, 53.8316575], 23.1, 14.6, colors(pale, lid, WHITE, "#a39c90", door="#5a4038", chimney=brick), b, cap=[1, 15, 1, 8], seen="the roof")

    put = writer(street, "ulica Turystyczna", "look")
    steel, pale, sheet, rib, wood = "#9aa1ad", "#b3b9c2", "#a9b4bd", "#97a2ab", "#4a3a32"
    b = along(0, 72.6, 0, 12.8, 5.1, 6.5, 4.8, 7.4, steel, sheet, rib, l=.2, r=.2, o=.35, step=1.0)
    F, L, R, B = wall(72.6), left(12.8), side(72.6, 12.8), back(72.6, 12.8)
    b += [on(F, 0, 72.6, 4.75, 5.05, "#6d747c", out=.06), on(F, 0, 72.6, 0, .4, "#7f858d", out=.03)] + lit(F, [(s, 2.6, 2.5, 3.6, 3) for s in (68.8, 62.0, 52.5, 46.0, 39.5, 33.0, 20.0, 13.5)] + [(70.9, .9, .9, 2.0, 1)], WHITE)
    b += [slab(55.6, 58.4, -1.3, 0, 3.0, 3.15, "#3a3d42"), *gable_bay(55.6, 58.4, -1.3, .2, 3.1, 3.12, 3.7, "#3a3d42", "#4a4e55", over=.15), *leaf(F, 57.0, 1.6, .1, 2.6, "#4a4442"), slab(55.8, 56.0, -1.2, -1.0, 0, 3.0, "#3a3d42"), slab(58.0, 58.2, -1.2, -1.0, 0, 3.0, "#3a3d42")]
    b += garage(F, 27.0, 3.6, 3.8, pale, "#8d949e", n=6) + garage(F, 6.0, 3.6, 3.8, pale, "#8d949e", n=6) + lit(R, [(4.0, 1.6, 2.4, 3.5, 2), (9.0, 1.6, 2.4, 3.5, 2)], WHITE) + joints(R, 0, 12.8, [1.2, 2.4, 3.6], "#8d949e")
    put("440042757", "Długa szara hala pod jasną blachą, ul. Turystyczna", "a long low hall of blue-grey panels under pale ribbed sheet at the end of a paved drive: broad white windows high in the wall and a dark porch under its own little gable near the street end. Only the street end is seen; the windows farther on, the gates and the ends are guessed, and the newer half behind it is a building of its own.",
        [23.0321648, 53.8521163], 72.6, 12.8, colors(steel, sheet, WHITE, "#7f858d", door="#4a4442"), b, cap=[2, 70, 2, 11], seen="the street end of the long side")


def works(street):
    """The workshop on Tytoniowa, the office on Filtrowa and two halls on Wypusty."""
    put = writer(street, "ulica Tytoniowa", "look")
    plaster, cement, steel, sheet, rust = "#cbbdad", "#a3a09b", "#8b959a", "#86756c", "#6a4334"
    F, L, R, B = wall(16.7), left(32.2), side(16.7, 32.2), back(16.7, 32.2)
    b = gable(0, 16.7, 0, 32.2, 4.4, 7.1, 4.4, 8.0, plaster, sheet, "#7a6a62", f=.12, k=.12, l=.3, r=.4, step=1.1, thick=.14)
    b += [on(F, 1.7, 13.9, .2, 1.75, cement, out=.02), on(F, 4.6, 8.0, 1.75, 2.9, "#bfae9e", out=.018), on(F, .1, 2.0, 2.0, 3.3, "#c2b3a4", out=.018), on(F, 7.92, 8.0, 5.2, 6.6, "#7a5a4c", out=.05), on(F, 15.1, 15.17, 3.3, 4.6, "#6a4a3e", out=.05)]
    b += [on(F, 14.0, 16.1, .1, 2.15, rust, out=.04)] + [on(F, 14.0 + .3 * k, 14.05 + .3 * k, .1, 2.15, "#8a5a46", out=.06) for k in range(8)] + [on(F, 14.0, 16.1, y, y + .05, "#8a5a46", out=.065) for y in (.1, .5, .9, 1.3, 1.7, 2.1)]
    b += [on(R, .25, 32.0, .1, 4.35, steel, out=.04), on(R, .25, 32.0, 3.3, 3.36, "#6d767a", out=.07), on(R, .25, 32.0, 1.0, 1.06, "#6d767a", out=.07)] + [on(R, .3 + .8 * k, .34 + .8 * k, .1, 4.35, "#6d767a", out=.085) for k in range(40) if not 5.6 < .3 + .8 * k < 10.0]
    b += [on(R, s0, s1, y0, y1, "#46535a", out=.055) for s0, s1 in ((.4, 5.2), (10.9, 31.8)) for y0, y1 in ((1.1, 2.1), (2.2, 3.25))] + [on(R, 6.0, 9.9, .1, 3.3, "#a3adb1", out=.075), on(R, 6.2, 9.7, 2.55, 3.2, "#c9d3d6", out=.09), on(R, 7.92, 7.97, .1, 3.3, "#6d767a", out=.09)]
    b += [q for d, h, r in ((3.2, .7, .22), (7.5, 1.9, .28), (8.6, .6, .2), (10.4, .6, .2), (15.0, .9, .3), (24.0, .9, .3)) for q in [dict(slab(11.8 - r, 11.8 + r, d - r, d + r, 5.8, 6.0 + h, rust), shape="column"), slab(11.8 - r - .08, 11.8 + r + .08, d - r - .08, d + r + .08, 6.0 + h, 6.1 + h, "#7a5648")]]
    b += lane((16.9, .1), (30.0, 5.5), "iron", "#4a4f55", None, ("#8a5548", .18), 1.3, 2.7) + [on(L, 3.0 + 4.2 * k, 5.8 + 4.2 * k, 1.1, 3.2, "#46535a", out=.04) for k in range(7)]
    put("245272618", "Warsztaty z przeszkloną ścianą, ul. Tytoniowa 8", "a long low workshop hall with its blank gable to the street, cream render patched with grey cement and a rusty barred door in the corner; the long wall on the yard is one skin of grey steel panels and strips of small panes with a wide pair of doors, and a row of rusty ventilators stands on the roof. The other long wall and the back are guessed.",
        [23.0080304, 53.8549726], 16.7, 32.2, colors(plaster, sheet, "#6d767a", cement, door=rust), b, cap=[2, 14, 2, 30], seen="the front gable and the right long side")

    put = writer(street, "ulica Filtrowa", "look")
    white, blue, seam, grey, sill = "#eceef0", "#8f9fd0", "#7f8fc2", "#6a6e74", "#4a4d52"
    F, L, R, B = wall(39.2), left(11.3), side(39.2, 11.3), back(39.2, 11.3)
    b = [box(0, 11.2, 0, 11.3, 5.6, white), box(11.2, 39.2, 0, 11.3, 8.9, white)] + slope(-.5, 11.2, -.5, 11.7, 5.55, 7.2, "#8d9296", "#7d8286", over=(0, 0), step=1.2, thick=.3) + slope(11.0, 39.6, -.5, 11.7, 8.75, 10.4, "#8d9296", "#7d8286", over=(0, 0), step=1.2, thick=.3)
    b += [on(L, 0, 11.2, 5.5, 7.0, white, out=0, near=-.2)][:0] + [slab(-.55, 11.2, -.58, -.48, 5.3, 5.62, sill), slab(10.95, 39.65, -.58, -.48, 8.5, 8.82, sill)]
    b += [on(F, .9, 8.0, 1.3, 2.1, blue, out=.03), on(F, 6.2, 8.0, 2.1, 3.65, blue, out=.03), on(F, 8.05, 9.1, 3.65, 4.95, blue, out=.03), on(F, 19.2, 26.0, 6.4, 8.0, blue, out=.03)] + [on(F, .9, 8.0, y, y + .025, seam, out=.045) for y in (1.55, 1.82)] + [on(F, 6.2, 8.0, y, y + .025, seam, out=.045) for y in (2.1, 2.4, 2.7, 3.0, 3.3)] + [arch(F, 20.4, 3.6, 1.0, 3.6, blue, .03, 12)]
    b += lit(F, [(2.9, 1.7, 3.7, 4.95, 2), (7.1, 1.7, 3.7, 4.95, 2), (10.0, 1.7, 3.7, 4.95, 2)] + [(s, w, y0, y1, 2) for y0, y1 in ((1.0, 2.25), (3.7, 4.95), (6.6, 7.85)) for s, w in ((13.7, 1.7), (17.9, 1.8), (27.4, 1.8), (32.2, 1.8), (36.8, 1.8))] + [(23.0, 2.2, 6.6, 7.85, 2)], grey, sill=grey) + leaf(F, 23.4, 1.7, .1, 2.35, "#4a4d52", grey, ((.08, .46, .3, .95), (.54, .92, .3, .95)))
    b += [slab(22.0, 24.8, -1.3, 0, 2.6, 2.78, sill)] + foot([F, L, R, B], .35, "#6d6660", pattern="brick") + pipes([(11.1, -.1), (38.9, -.1)], 8.6, grey) + stack(3.6, 4.5, 6.2, 7.6, "#b98f5a", .6, .6, pattern="brick") + stack(7.6, 5.0, 6.2, 7.3, "#b98f5a", 2.2, .6, pattern="brick") + stack(20.0, 6.5, 9.6, 11.2, "#a5573f", .7, .6, pattern="brick") + stack(30.0, 6.5, 9.6, 11.2, "#a5573f", .7, .6, pattern="brick")
    b += [q for y0, y1 in ((1.0, 2.25), (3.7, 4.95), (6.6, 7.85)) for q in windows(((39.2, 11.3), (11.2, 11.3)), 7, 28.0, 1.7, y0, y1, grey)] + lit(R, [(5.6, 1.2, y, y + 1.25, 2) for y in (3.7, 6.6)], grey) + leaf(R, 5.6, 1.1, .1, 2.2, sill) + lit(L, [(5.6, 1.7, 3.7, 4.95, 2)], grey) + lit(((11.2, 11.3), (0, 11.3)), [(3.0, 1.7, 3.7, 4.95, 2), (7.6, 1.7, 3.7, 4.95, 2)], grey)
    b += spruce(15.4, -4.0, 3.4, 8.4, "#4a6a42") + spruce(21.2, -6.0, 5.2, 9.0, "#3f5f3a")
    put("1085122141", "Biały biurowiec z niebieskimi polami, ul. Filtrowa", "an office building of white render in two steps, two storeys and three, under flat shed roofs with dark edges: grey-framed windows in pairs, fields of pale blue panels cut in an L and in a round shape, low brick chimneys, two spruces in front. A lorry hid the right half of the front, whose door and windows are guessed after the left one, as are the sides and the back.",
        [23.0159654, 53.8506165], 39.2, 11.3, colors(white, "#8d9296", grey, "#6d6660", door=sill, chimney="#b98f5a"), b, cap=[2, 37, 2, 10], seen="the left half of the front")

    put = writer(street, "ulica Wypusty", "look")
    ochre, cream, pipe, lid = "#d3a964", "#efdcae", "#5a4a44", "#cfd3d5"
    u = lambda t: (t + .2) * 1.07  # noqa: E731
    F, L, R, B = wall(28.9), left(29.2), side(28.9, 29.2), back(28.9, 29.2)
    b = gable(0, 28.9, 0, 29.2, 4.9, 8.0, 4.9, 14.45, cream, lid, "#bcc0c2", f=.1, k=.2, l=.1, r=.1, step=1.2)
    crest = [(u(4.8), 0), (u(21.8), 0), (u(21.8), 6.9), (u(16.3), 8.15), (u(16.0), 8.2)] + [(u(13.3 + 2.55 * x), 8.35 + .95 * y) for x, y in ((.92, .38), (.7, .7), (.38, .92), (0, 1), (-.38, .92), (-.7, .7), (-.92, .38))] + [(u(10.6), 8.2), (u(10.3), 8.15), (u(4.8), 6.9)]
    b += [face(F, crest, ochre, out=.22, near=-.05), face(F, [(0, 0), (u(4.8), 0), (u(4.8), 6.1), (0, 5.05)], ochre, out=.1), face(F, [(u(21.8), 0), (28.9, 0), (28.9, 5.05), (u(21.8), 6.1)], ochre, out=.1)]
    b += [on(F, u(1.1), u(4.7), .5, 3.95, cream, out=.12), on(F, u(22.3), u(25.7), .1, 3.95, cream, out=.12), on(F, u(5.7), u(9.2), 4.6, 5.8, cream, out=.245), on(F, u(16.3), u(20.3), 4.95, 5.8, cream, out=.245), face(F, [(u(11.2), 5.0), (u(15.4), 5.0), (u(15.4), 6.0), (u(14.6), 6.28), (u(13.3), 6.4), (u(12.0), 6.28), (u(11.2), 6.0)], cream, out=.245), arch(F, u(13.3), .85, 7.35, 8.2, cream, .245, 12)]
    b += [q for i, (p_, q_) in enumerate(zip(crest[2:], crest[3:])) for q in [face(F, [(p_[0], p_[1] - .02), (q_[0], q_[1] - .02), (q_[0], q_[1] + .1), (p_[0], p_[1] + .1)][::-1] if q_[0] < p_[0] else [], pipe, out=.27)] if abs(p_[0] - q_[0]) > .02]
    b += lit(F, [(u(s), 1.25, 2.9, 3.85, 1) for s in (1.85, 3.95, 22.85, 25.0)], WHITE, out=.13) + lit(F, [(u(s), 1.25, 4.7, 5.5, 1) for s in (7.25, 9.55, 17.0, 19.4)] + [(u(s), 1.25, 2.9, 3.8, 1) for s in (12.4, 14.0)], WHITE, out=.25) + [on(F, u(7.0), u(9.8), .1, 3.5, "#5a4238", out=.27), on(F, u(7.0), u(8.35), .1, 3.4, "#9aa0a0", out=.285), on(F, u(23.2), u(24.5), .1, 2.7, "#4a3a34", out=.13)]
    b += slope(u(5.3), u(14.3), -1.0, -.2, 4.15, 4.5, pipe, "#4c3e39", over=(0, 0), step=.6)
    t0, t1, z0, z1 = u(14.4), u(22.1), u(16.6), u(19.7)
    P = wall(t1 - t0, -3.0, t0)
    b += [slab(t0, t1, -3.0, -.2, LOW, 3.95, cream), face(P, [(0, 3.9), (t1 - t0, 3.9), (t1 - t0, 4.0), (z1 - t0 + .9, 4.55), ((t1 - t0) / 2, 4.95), (z0 - t0 - .9, 4.55), (0, 4.0)], cream, out=.04, near=-2.7), on(P, .55, 2.0, .3, 3.5, "#ead9b4", out=.05), on(P, z1 - t0 + .65, t1 - t0 - .55, .3, 3.5, "#dfa676", out=.05), on(P, z0 - t0, z1 - t0, .1, 3.5, "#3a4046", out=.05), on(P, z0 - t0 + 1.0, z1 - t0 - .95, .1, 2.6, "#6d7a80", out=.07), on(P, z0 - t0, z1 - t0, 2.6, 2.7, WHITE, out=.08), face(P, [(z0 - t0 - .4, 3.7), (z1 - t0 + .4, 3.7), (z1 - t0 + .2, 4.35), ((z0 + z1) / 2 - t0, 4.6), (z0 - t0 - .2, 4.35)], "#dfa676", out=.06)]
    b += [q for w in (L, R) for q in lit(w, [(s, 1.25, 2.9, 3.8, 1) for s in (4, 10, 16, 22)], WHITE)] + lit(B, [(s, 1.25, 2.9, 3.8, 1) for s in (6, 14, 22)], WHITE) + panels(9.0, 13.6, 10.5, 24.0, 7.05, 7.98, 2, axis="t", rows=9)
    put("439564710", "Hurtownia z falistym szczytem, ul. Wypusty", "a wide low hall behind a raised front in ochre and cream: its top climbs in slopes and shoulders to a round crest with a round field, blind frames and small white windows below, a brown canopy over a pair of steel gates, and on the right a porch with an arched head and glass doors. Signs and posters are left out. The sides and the back are guessed; the solar panels are on the orthophoto.",
        [22.9851752, 53.8351096], 28.9, 29.2, colors(cream, lid, WHITE, "#c9a66a", door="#5a4238"), b, cap=[3, 26, 3, 27])

    put = writer(street, "ulica Ziołowa", "look")
    panel, seam, grey = "#b9b7c0", "#9a98a2", "#7d8086"
    F, L, R, B = wall(21.9), left(50.1), side(21.9, 50.1), back(21.9, 50.1)
    b = gable(0, 21.9, 0, 50.1, 5.0, 7.2, 5.0, 11.0, panel, "#9ba1a6", "#8c9297", f=.2, k=.2, l=.35, r=.35, step=1.0, trim=grey) + [q for q in slope(11.0, 22.3, -.2, 50.3, 7.21, 4.95, "#d9dcdd", "#c9cccd", axis="t", over=(0, 0), step=1.0, thick=.14)]
    b += [on(F, .95 * k, .95 * k + .03, .1, 5.0 + 2.1 * min(.95 * k / 11.0, (21.9 - .95 * k) / 10.9), seam, out=.02) for k in range(1, 23)] + [on(w, 1.0 * k, 1.0 * k + .03, .1, 4.9, seam, out=.02) for w in (L, R) for k in range(1, 50) if w is L or not 7.8 < k < 12.2] + pipes([(21.98, -.05), (-.08, -.05)], 5.0, "#4a4c50")
    b += [slab(21.9, 27.8, 8.3, 11.6, LOW, 3.9, "#9b9aa0"), slab(21.9, 27.9, 8.2, 11.7, 3.9, 4.0, grey)] + [slab(23.4, 24.3, 7.3, 8.2, 2.2, 6.2, "#a9afb2"), slab(23.3, 24.4, 7.2, 8.3, 6.2, 6.6, "#8d9396")]
    b += [q for s in (8.0, 24.0, 40.0) for q in garage(R, s if s > 12.5 else 4.5, 3.6, 3.9, "#8d9096", "#7a7d83", n=6)] + garage(L, 14.0, 3.6, 3.9, "#8d9096", "#7a7d83", n=6) + garage(L, 34.0, 3.6, 3.9, "#8d9096", "#7a7d83", n=6) + leaf(L, 25.0, 1.0, .1, 2.1, "#5a5d62")
    put("439564725", "Hala z jasnych płyt za niebieskim płotem, ul. Wypusty 7", "a big hall of upright pale lilac-grey panels with a broad low gable towards Ziołowa and not one opening in it, as the picture shows, over a high fence of blue sheet; one slope of the roof is grey, the other white, and a steel air duct stands in the gap to the showroom. The gates in the long sides are guessed.",
        [22.9848290, 53.8336676], 27.8, 50.1, colors(panel, "#9ba1a6", grey, seam, door="#5a5d62"), b, cap=[2, 20, 2, 48], seen="the upper part of the gable")


def lake(street):
    """Żeglarska and Nadrzeczna by the lake, and the block house on Staszica."""
    put = writer(street, "ulica Stanisława Staszica", "look")
    block, joint, lid, old = "#c3bfc6", "#a29ea6", "#57433c", "#d2c9ba"
    F, L, R, B = wall(9.1), left(6.0), side(9.1, 6.0), back(11.0, 18.7, 3.9)
    b = [across(0, 9.1, [(0, LOW), (6.0, LOW), (6.0, 4.75), (0, 4.1)], block), face(((0, 6.0), (10, 6.0)), [(0, LOW), (10.9, LOW), (10.9, 5.25), (0, 4.0)], old, out=0, near=-6.4), face(((0, 12.4), (10, 12.4)), [(3.9, LOW), (10.9, LOW), (10.9, 5.25), (3.9, 4.3)], old, out=0, near=-6.3)] + slope(-.7, 9.4, -.55, 6.1, 4.1, 4.8, lid, "#4a3833", over=(0, 0), thick=.2, step=.6) + slope(0, 11.1, 6.0, 12.5, 4.0, 5.3, "#a9aeb0", "#969b9d", axis="t", over=(0, 0), step=.4) + slope(3.9, 11.1, 12.5, 18.8, 4.3, 5.3, "#a9aeb0", "#969b9d", axis="t", over=(0, 0), step=.4)
    b += blockwork(F, 0, 9.1, .1, 4.1, joint, .25, .4) + blockwork(R, 0, 6.0, .1, 4.2, joint, .25, .4) + blockwork(L, 0, 6.0, .1, 4.2, joint, .25, .4) + [on(F, 3.0, 4.7, 2.42, 2.68, "#77726f", out=.05), on(F, 1.6, 2.7, 3.15, 3.95, "#cdc9cf", out=.022)]
    b += lit(F, [(3.8, 1.35, .95, 2.35, 2)], "#e4e2dc", sill="#8c8a86") + leaf(F, 6.3, .95, .1, 2.2, "#4a4c50", "#77726f", ((.2, .8, .55, .9),)) + [on(F, 1.35, 2.0, .9, 1.7, "#b9b4bb", out=.025), on(F, .5, .8, 1.3, 1.75, "#3f3a38", out=.05), on(F, 1.0, 1.3, 1.3, 1.75, "#3f3a38", out=.05)] + stack(6.9, 2.4, 4.2, 5.1, "#9a5642", .8, .5, pattern="brick")
    b += lit(side(10.9, 18.7), [(9.0, 1.1, 1.3, 2.4, 2), (15.0, 1.1, 1.3, 2.4, 2)], WHITE) + lit(B, [(3.4, 1.1, 1.3, 2.4, 2)], WHITE) + lit(L, [(3.0, 1.1, 1.1, 2.3, 2)], WHITE)
    b += [q for k in range(6) for q in cypress(12.2 + .25 * k, -3.4 + 1.5 * k, 1.35, 6.2 + .5 * (k * 5 % 3), ("#35502c", "#3d5a32", "#2f4826"))] + clump(5.6, -2.2, 1.5, 1.0, "#c9b832", "#b5a82c") + [slab(1.4, 2.9, -1.3, -.8, .38, .46, "#7a5a40"), slab(1.4, 2.9, -.82, -.76, .5, .9, "#7a5a40"), slab(1.5, 1.6, -1.25, -.8, 0, .4, "#5a4232"), slab(2.7, 2.8, -1.25, -.8, 0, .4, "#5a4232")]
    put("440237462", "Niski dom z białych bloczków za tujami, ul. Staszica", "a low house of bare white silicate blocks under a flat brown shed roof that runs out over the front: one white window under a rough concrete lintel, a grey door, a bench and wooden owls on the wall, tall slim thujas in a row at its corner. The older rendered part behind, the left side and the back are guessed.",
        [22.9696863, 53.8536844], 11.0, 18.7, colors(block, lid, WHITE, "#a29ea6", door="#4a4c50", chimney="#9a5642"), b, cap=[1, 8, 1, 11], seen="the front, half of it behind thujas")

    put = writer(street, "ulica Żeglarska", "look")
    lilac, brick, pipe, white = "#a9a8b0", "#7a463c", "#4a3631", "#f2f2f0"
    b = [box(0, 11.0, 1.3, 10.3, 7.0, lilac), box(1.6, 6.6, 0, 1.3, 4.3, lilac)] + [tent([(-.5, .8), (11.5, .8), (11.5, 10.8), (-.5, 10.8)], [(5.5, 4.6), (5.5, 7.2)], 6.95, 8.8, "#b3b9bd")]
    F, G, L, R, B = wall(5.0, 0, 1.6), wall(11.0, 1.3), left(10.3), side(11.0, 10.3), back(11.0, 10.3)
    b += [slab(-.2, 6.9, -.35, 1.3, 4.3, 4.48, pipe), on(F, 0, 5.0, 0, .65, brick, out=.03, pattern="brick"), on(G, 0, 11.0, 0, .8, brick, out=.03, pattern="brick"), on(R, 0, 9.0, 0, .8, brick, out=.03, pattern="brick")]
    b += lit(F, [(.65 + 1.0, 1.75, 2.0, 3.85, 2), (3.75, 1.75, 2.0, 3.85, 2)], white, sill=pipe) + lit(G, [(8.75, 1.45, 2.1, 3.7, 2)], white, sill=pipe) + [on(F, .5, 1.3, .08, .55, white, out=.05), on(F, .58, 1.22, .14, .48, "#46525a", out=.07)] + leaf(G, 1.0, .95, .95, 3.15, white, "#5a504e", ((.62, .75, .4, .85),))
    b += [slab(.1, 1.6, 0, 1.3, 0, .95, "#8a817c"), slab(.1, 1.6, -.3, 0, 0, .65, "#8a817c"), slab(.1, 1.6, -.6, -.3, 0, .35, "#8a817c")] + [dict(slab(-.25 + .06 * k, .45 + .05 * (k % 3), -.35, .35, .1 + .62 * k, 1.0 + .62 * k, ("#4a6a34", "#557840", "#426030")[k % 3]), shape="bush", pattern="needle") for k in range(6)]
    rail = wall(6.4, -.25, 0)
    b += [on(rail, .1, 6.6, y, y + .05, "#26282a", out=.02, near=-.02) for y in (4.55, 5.4)] + [on(rail, .1 + 1.3 * k, .15 + 1.3 * k, 4.48, 5.45, "#26282a", out=.03, near=-.03) for k in range(6)] + [q for k in range(5) for q in [face(rail, [(.15 + 1.3 * k, 4.6), (.19 + 1.3 * k, 4.6), (1.4 + 1.3 * k, 5.4), (1.36 + 1.3 * k, 5.4)], "#26282a", out=.012, near=-.012), face(rail, [(1.36 + 1.3 * k, 4.6), (1.4 + 1.3 * k, 4.6), (.19 + 1.3 * k, 5.4), (.15 + 1.3 * k, 5.4)], "#26282a", out=.012, near=-.012), arch(rail, .775 + 1.3 * k, .42, 4.79, 5.21, "#26282a", .02)]]
    b += lit(G, [(2.4, 1.5, 5.2, 6.5, 2), (8.75, 1.45, 5.2, 6.5, 2)], white, sill=pipe) + leaf(G, 5.0, .95, 4.5, 6.55, white, None, ((.15, .85, .1, .92),)) + pipes([(6.75, -.05), (10.92, 1.2)], 4.3, pipe) + [slab(3.3, 4.0, -.15, .1, 4.5, 4.85, "#c2456a")]
    b += lit(R, [(4.0, 1.2, 2.1, 3.6, 2), (7.4, 1.2, 2.1, 3.6, 2), (4.0, 1.2, 5.2, 6.5, 2), (7.4, 1.2, 5.2, 6.5, 2)], white) + lit(L, [(3.0, 1.2, 2.1, 3.6, 2), (3.0, 1.2, 5.2, 6.5, 2)], white) + windows(B, 3, 11.0, 1.2, 2.1, 3.6, white) + windows(B, 3, 11.0, 1.2, 5.2, 6.5, white) + stack(4.2, 5.4, 7.8, 9.6, "#c9c0b4", .6, .5) + stack(5.8, 7.4, 7.8, 9.4, "#a5573f", .6, .5)
    b += [q for t, c in ((2.4, "#9a5a9a"), (4.0, "#5d8040"), (5.6, "#6d9048"), (8.2, "#5d8040"), (10.0, "#4a6a34")) for q in clump(t, -1.6, 1.5, .75, c, "#6d9048")] + lane((-1.0, -3.6), (11.8, -3.6), "iron", "#26282a", None, ("#8f8a82", .12), 1.25, 3.2) + [slab(t - .22, t + .22, -3.85, -3.4, 0, 1.35, "#d3cec6", pattern="brick") for t in (1.0, 6.5)] + [tent([(t - .3, -3.93), (t + .3, -3.93), (t + .3, -3.32), (t - .3, -3.32)], [(t, -3.63), (t, -3.62)], 1.35, 1.55, "#5a4a46") for t in (1.0, 6.5)]
    put("247156443", "Liliowy dom z tarasem i bluszczem, ul. Żeglarska 7", "a cube of two storeys in rough lilac-grey render over a foot of brown clinker, with a hipped roof of pale sheet: a ground-floor room steps out with two broad white windows, beside it the white door in a niche behind a column of ivy, and over both a terrace with a black iron rail of stars. Flowers and an iron fence with white brick piers in front. The upper floor, the sides and the back are guessed.",
        [22.9726532, 53.8530279], 11.0, 10.3, colors(lilac, "#b3b9bd", white, brick, door=white, chimney="#a5573f"), b, cap=[1, 10, 2.5, 9], seen="the ground floor of the front")

    cream, base, tile, wood = "#e9e3d6", "#8a675a", "#4f4745", "#5a3c32"
    F, L, R, B = wall(9.9), left(8.2), side(9.9, 8.2), back(9.9, 8.2)
    b = along(0, 9.9, 0, 8.2, 3.45, 7.5, 3.45, 4.1, cream, tile, "#433c3a", l=.4, r=.4, o=.4, step=.32) + [box(0, 3.5, 8.2, 11.2, 2.9, cream)] + slope(-.2, 3.7, 8.2, 11.5, 3.4, 2.8, tile, "#433c3a", over=(0, 0)) + foot([F, L, R], .75, base) + [slab(-.45, 10.35, -.52, -.4, 2.98, 3.14, "#4a3631")]
    b += lit(F, [(1.95, 1.35, 1.65, 2.8, 2), (6.3, 1.45, 1.65, 2.8, 2)], WHITE, sill="#4a4442") + [slab(2.7, 5.75, -1.05, .3, 3.35, 3.62, cream), slab(2.6, 5.85, -1.12, .3, 3.6, 3.68, "#a5938a")] + gable_bay(2.7, 5.75, .4, 4.0, 3.4, 5.7, 6.7, cream, tile, "#433c3a", over=.25)
    N = wall(3.05, .4, 2.7)
    b += leaf(N, 1.05, .9, 3.72, 5.65, WHITE, None, ((.15, .85, .1, .93),)) + lit(N, [(2.05, .9, 4.5, 5.65, 1)], WHITE) + [on(q, 0, n, y, y + .15, wood, out=.03, near=-.03) for q, n in ((((2.7, -1.02), (5.75, -1.02)), 3.05), (((2.72, .3), (2.72, -1.0)), 1.3), (((5.73, -1.0), (5.73, .3)), 1.3)) for y in (3.86, 4.16, 4.46)] + [slab(t - .06, t + .06, -1.1, -.98, 3.6, 4.66, wood) for t in (2.78, 4.2, 5.67)]
    b += slope(1.0, 1.75, .9, 2.1, 4.42, 5.61, "#4d575c", over=(0, 0), thick=.07) + slope(7.2, 8.0, 1.6, 2.8, 5.12, 6.3, "#3f5a7a", over=(0, 0), thick=.07) + pipes([(.2, -.08)], 3.2, "#4a3631") + stack(4.4, 5.2, 6.8, 8.4, "#8a4a3c", .6, .5, pattern="brick")
    b += [tent([(-4.0, 2.4), (.1, 2.4), (.1, 7.6), (-4.0, 7.6)], [(-1.6, 5.0), (-1.0, 5.0)], 2.3, 3.4, "#4a5054", under=wood)] + posts([(-3.7, 2.7), (-3.7, 7.3), (-.2, 7.3)], 2.35, "#33302e", .14)
    b += lit(R, [(2.4, 1.2, 1.65, 2.8, 2), (5.8, 1.2, 1.65, 2.8, 2), (4.1, 1.2, 4.3, 5.5, 2)], WHITE) + lit(L, [(4.1, 1.2, 4.3, 5.5, 2)], WHITE) + lit(B, [(1.8, 1.2, 1.65, 2.8, 2), (4.6, 1.2, 1.65, 2.8, 2)], WHITE)
    b += net((-.2, -2.6), (9.9, -2.6), "#7a5a50", high=1.15, base=("#a8a49c", .18)) + gate((-3.6, -2.7), (-.35, -2.7), 1.15, "#4a2f2a", fill="slats") + [slab(-4.1, -3.65, -2.9, -2.5, 0, 1.35, "#cfcac0", pattern="brick")] + [q for t, w, h, c in ((1.6, .9, .7, "#7d9a3c"), (2.8, 1.2, .4, "#6a8a6a"), (3.9, .8, .75, "#8aa040"), (5.2, .9, .45, "#6a8a6a"), (6.6, .9, .9, "#5d7a34"), (7.6, .9, .8, "#c9b83a"), (8.7, 1.2, .9, "#5d8040")) for q in clump(t, -1.3, w, h, c)]
    put("247156432", "Kremowy dom z drewnianym balkonem, ul. Żeglarska 8", "a cream house on a brown foot under a steep roof of dark brown tiles: two white windows, and in the middle of the slope a dormer with a balcony railed in dark boards; to the left a car shelter under a pointed roof, in front a garden of low conifers and white gravel behind wire mesh. The gable of the dormer, the right end, the sides and the back are guessed.",
        [22.9724417, 53.8533098], 9.9, 11.2, colors(cream, tile, WHITE, base, chimney="#8a4a3c"), b, cap=[1, 9, 1, 7.4], seen="the front up to the balcony")

    put = writer(street, "ulica Nadrzeczna", "look")
    block, joint, beam, sheet, pipe = "#dedcd9", "#c2bfbb", "#a3a09c", "#6a5a54", "#5a4844"
    A, C, L, R, B = wall(5.4, 4.1), wall(12.4, 2.1, 5.4), ((0, 14.2), (0, 4.1)), side(17.8, 14.2), back(17.8, 14.2)
    b = [across(0, 5.4, [(4.1, LOW), (14.2, LOW), (14.2, 5.2), (11.2, 6.75), (4.1, 3.9)], block), across(5.4, 17.8, [(2.1, LOW), (14.2, LOW), (14.2, 5.2), (11.2, 6.75), (2.1, 3.9)], block)]
    b += slope(-.35, 5.4, 3.7, 11.2, 3.75, 6.85, sheet, "#5a4b46", over=(0, 0), step=.3) + slope(5.4, 18.1, 1.7, 11.2, 3.75, 6.85, sheet, "#5a4b46", over=(0, 0), step=.3) + slope(-.35, 18.1, 11.2, 14.6, 6.85, 5.0, sheet, "#5a4b46", over=(0, 0), step=.3)
    b += [across(.8, 5.4, [(4.1, 3.8), (9.6, 3.8), (9.6, 6.2), (4.1, 5.55)], block), across(5.9, 17.8, [(2.1, 3.8), (9.6, 3.8), (9.6, 6.2), (2.1, 5.55)], block)] + slope(.5, 5.6, 3.7, 10.2, 5.5, 6.45, sheet, "#5a4b46", over=(0, 0), step=.3, thick=.14) + slope(5.6, 18.1, 1.7, 10.2, 5.5, 6.45, sheet, "#5a4b46", over=(0, 0), step=.3, thick=.14)
    for q, n, lo in ((A, 5.4, 0), (C, 12.4, 0), (L, 10.1, 0), (R, 12.1, 0)):
        b += blockwork(q, 0, n, .1, 2.55, joint, .25, .6) + [on(q, 0, n, 2.6, 2.85, beam, out=.03)] + blockwork(q, 0, n, 2.9, 3.7, joint, .25, .6)
    b += lit(A, [(1.65, .85, 3.95, 5.2, 1), (3.55, 1.05, 3.95, 5.2, 1)], WHITE, "#b5b2ae", .08) + lit(C, [(.75, .8, 3.95, 5.2, 1), (3.0, .85, 3.95, 5.2, 1), (5.0, .85, 3.95, 5.2, 1), (7.0, .85, 3.95, 5.2, 1), (9.6, .85, 3.95, 5.2, 1)], WHITE, "#b5b2ae", .08) + lit(C, [(4.4, 1.5, 1.0, 2.3, 2), (8.4, 1.5, 1.0, 2.3, 2)], WHITE) + leaf(C, 1.6, 1.0, .1, 2.2, "#5a4e4a") + pipes([(.75, 3.95), (5.75, 1.95), (17.6, 1.95)], 5.4, pipe)
    b += [box(1.6, 4.6, 1.6, 4.1, 2.1, "#dcdcdc"), tent([(1.0, 1.0), (5.2, 1.0), (5.2, 4.1), (1.0, 4.1)], [(3.0, 3.0), (3.2, 3.0)], 2.05, 2.85, "#6a6d70", under="#5a4a40")] + [slab(-1.8 + .5 * k, -1.35 + .5 * k, .6, 1.7, 0, 1.15 + .12 * (k * 3 % 2), ("#8a6a4c", "#9a7a58", "#7a5c42")[k % 3]) for k in range(7)] + cypress(7.2, .4, 1.2, 2.9) + cypress(9.4, .2, 1.4, 3.4)
    b += lit(R, [(4.0, 1.2, 1.0, 2.3, 2), (8.5, 1.2, 1.0, 2.3, 2)], WHITE) + windows(B, 5, 17.8, 1.2, 1.0, 2.3, WHITE) + stack(2.6, 10.4, 6.0, 7.4, pipe, .3, .3) + stack(3.4, 10.4, 6.0, 7.4, pipe, .3, .3)
    put("440236335", "Dom z białych bloczków w głębi, ul. Żeglarska 10A", "a long house of bare white blocks with grey concrete bands, not yet rendered: a brown sheet roof falls low towards the front and is broken by long flat dormers with a row of single white windows; a round-roofed little shed and stacks of firewood stand before it. The windows below, behind the shed and the thujas, the right half and the back are guessed.",
        [22.9725613, 53.8540318], 17.8, 14.2, colors(block, sheet, WHITE, beam, door="#5a4e4a"), b, cap=[2, 16, 5, 13], seen="the left end and half of the front from Nadrzeczna")


def posts(places, y, color, w=.12):
    return [slab(t - w / 2, t + w / 2, d - w / 2, d + w / 2, 0, y, color) for t, d in places]


def houses(street):
    """Houses of the second row and of the small streets: Sarnia, Wybickiego, Westerplatte, Słowackiego, Tartaczna, Partyzantów, Miłkowa, Żurawia, Nadrzeczna."""
    put = writer(street, "ulica Sarnia", "look")
    grey, block, joint, rust, tile = "#a3a3a4", "#d3cdc8", "#aaa49f", "#7a4a3c", "#b9573f"
    F, L, R, S, B = wall(8.0, 1.2, 2.2), ((2.2, 10.5), (2.2, 1.2)), ((10.2, 0), (10.2, 5.0)), ((11.7, 5.0), (11.7, 10.3)), back(11.7, 10.4, 2.2)
    b = [box(2.2, 10.2, 1.2, 10.4, 7.2, grey), box(0, 2.2, 1.2, 5.6, 3.4, grey), box(10.2, 11.7, 5.0, 10.3, 6.2, block)] + hip(2.2, 10.2, 1.2, 10.4, 7.15, 8.9, tile, 5.4, 6.4, .45, axis="t") + slope(10.1, 11.95, 4.8, 10.5, 6.6, 6.2, rust, axis="t", over=(0, 0), thick=.12)
    b += [on(((10.2, 1.2), (10.2, 5.0)), 0, 3.8, .1, 7.1, block, out=.03)] + blockwork(((10.2, 1.2), (10.2, 5.0)), 0, 3.8, .1, 7.1, joint, .25, .4, .045) + blockwork(S, 0, 5.3, .1, 6.1, joint, .16, .32)
    P, Q = wall(3.8, 0, 6.4), ((10.2, 0), (10.2, 1.2))
    b += [box(6.4, 10.2, 0, 1.2, 1.75, block), slab(6.4, 6.75, 0, 1.2, 1.75, 4.1, block), slab(9.85, 10.2, 0, .3, 1.75, 4.1, block), slab(6.75, 9.85, .12, 1.2, 1.75, 4.1, "#6d7274"), slab(9.9, 10.08, .3, 1.2, 1.75, 4.1, "#6d7274"), slab(6.3, 10.3, -.1, 1.2, 4.1, 5.05, block), slab(6.25, 10.35, -.15, 1.2, 4.1, 4.2, rust)] + blockwork(P, 0, 3.8, .1, 1.75, joint, .16, .32) + blockwork(wall(4.0, -.1, 6.3), 0, 4.0, 4.25, 5.0, joint, .16, .32)
    b += [on(P, s, s + .05, 1.75, 4.1, rust, out=-.05, near=-.12) for s in (.35, .95, 1.55, 2.15, 2.75, 3.4)] + [on(P, .35, 3.45, y, y + .05, rust, out=-.05, near=-.12) for y in (1.75, 2.3, 2.9, 3.5, 4.05)] + [on(Q, s, s + .05, 1.75, 4.1, rust, out=.02, near=-.1) for s in (.3, .75, 1.15)] + [on(Q, .3, 1.2, y, y + .05, rust, out=.02, near=-.1) for y in (2.3, 2.9, 3.5)]
    b += [on(wall(4.0, -.1, 6.3), 0, 4.0, 5.5, 5.55, "#5a4a44", out=.02, near=-.02)] + leaf(F, 6.1, .95, 5.05, 7.0, WHITE, None, ((.12, .88, .1, .94),)) + lit(F, [(3.2, 1.0, 5.5, 6.8, 2), (2.6, 1.0, 1.7, 3.1, 2)], WHITE)
    b += [q for y0, y1 in ((4.3, 5.7),) for q in lit(S, [(1.4, 2.0, y0, y1, 4), (3.9, 2.0, y0, y1, 4)], WHITE)] + [on(S, s, s + 2.0, 4.98, 5.02, WHITE, out=.09) for s in (.4, 2.9)] + lit(((10.2, 5.0), (11.7, 5.0)), [(.75, 1.2, 4.3, 5.7, 3), (.75, 1.0, 1.9, 2.8, 2)], WHITE) + lit(S, [(4.2, 1.2, 1.9, 2.6, 2)], "#6a4a3c") + pipes([(11.75, 4.95)], 6.2, rust)
    b += lit(L, [(3.0, 1.1, 5.4, 6.7, 2), (6.4, 1.1, 5.4, 6.7, 2), (1.8, 1.1, 1.7, 3.0, 2)], WHITE) + lit(B, [(2.4, 1.1, y, y + 1.4, 2) for y in (1.7, 5.3)] + [(6.4, 1.1, y, y + 1.4, 2) for y in (1.7, 5.3)], WHITE) + stack(5.0, 6.0, 7.8, 9.7, "#a5573f", .7, .5, pattern="brick") + stack(7.6, 8.6, 7.4, 9.4, "#a5573f", .5, .5, pattern="brick") + panels(6.6, 9.8, 3.2, 8.0, 8.45, 7.4, 3, axis="t", rows=2)
    b += [box(10.4, 12.2, 1.6, 4.4, 1.2, "#b5b2ad")] + slope(10.2, 12.6, 1.4, 4.6, 1.75, 1.3, "#5a5a5c", axis="t", over=(0, 0))
    put("440236374", "Dom z przeszklonym wykuszem z białych bloczków, ul. Sarnia 1", "a tall house with a grey rendered front and a side of bare white silicate blocks: a glazed room with rusty iron bars steps out under a walled balcony, and a stair tower with broad strips of white-framed panes stands at the side; red tiles with solar panels above. The left part of the front, the left side, the back and the lower left wing are guessed.",
        [23.0004077, 53.8367245], 11.7, 10.5, colors(grey, tile, WHITE, joint, chimney="#a5573f"), b, cap=[3, 9, 2, 9], seen="the balcony and the right side")

    put = writer(street, "ulica Józefa Wybickiego", "look")
    plaster, brick, silic, felt, tile = "#d8d3cd", "#a5563f", "#b9b1a5", "#55524f", "#7a4a38"
    F, R, L, B = wall(6.3, 5.6), ((6.3, 5.6), (6.3, 23.9)), ((0, 23.9), (0, 5.6)), back(6.3, 23.9)
    b = [across(0, 6.3, [(5.6, LOW), (23.9, LOW), (23.9, 3.6), (5.6, 3.7)], plaster), slab(-.12, 6.45, 5.45, 24.05, 3.65, 3.82, felt)]
    b += [face(F, q, c, out=.02 + .008 * k, pattern="brick") for k, (q, c) in enumerate((([(.1, 2.75), (2.9, 2.75), (2.75, 3.6), (.05, 3.6)], brick), ([(.05, 1.7), (2.3, 1.7), (2.7, 2.7), (.05, 2.75)], silic), ([(4.0, 2.95), (6.25, 2.9), (6.25, 3.6), (3.8, 3.6)], brick)))] + [face(R, q, c, out=.02 + .008 * k, pattern="brick") for k, (q, c) in enumerate((([(.8, 2.9), (1.6, 2.7), (1.7, 3.4), (.9, 3.5)], brick), ([(3.6, 2.5), (5.6, 2.3), (6.2, 3.45), (4.0, 3.5)], "#8a5a48"), ([(9.0, 2.6), (10.4, 2.5), (10.2, 3.3), (9.3, 3.4)], brick)))]
    for line, n in ((((-14.0, 0), (6.3, 0)), 20.3), (((6.3, 0), (6.3, 17.0)), 17.0)):
        b += [on(line, 0, n, LOW, 2.05, "#e9e8e6", out=0, near=-.35), on(line, 0, n, LOW, .75, "#d9d0c8", out=.05)] + [on(line, .25 * k, .25 * k + .21, 2.05, 2.25 + .03 * (k * 5 % 3), ("#8a5a48", "#7a4a38", "#a06a50", "#6d443a")[k * 7 % 4], out=.16, near=-.5) for k in range(int(n / .25))]
    b += plankdoor(L, 7.0, 2.4, .1, 2.4, ("#6d5a48", "#7a6652", "#5f4e3f"), leaves=2) + plankdoor(L, 13.0, 1.1, .1, 2.1, ("#6d5a48", "#7a6652", "#5f4e3f")) + lit(L, [(10.0, .9, 1.5, 2.2, 2), (3.0, .9, 1.5, 2.2, 2)], "#d9d4c8")
    put("440236451", "Stary skład z łuszczącym się tynkiem, ul. Wybickiego", "a long low store whose end looks over the white parish wall: flat felt roof, plaster fallen off in big patches over red brick and grey silicate; before it runs the wall itself with a coping of old red pantiles. The street end and the right side have no openings above the wall, as the picture shows. The yard side and the back are guessed.",
        [22.9925667, 53.8395159], 6.3, 23.9, colors(plaster, felt, "#d9d4c8", "#b5b0a8", door="#6d5a48"), b, cap=[1, 5, 7, 23], seen="the end and the right side above the wall")

    put = writer(street, "ulica Obrońców Westerplatte", "look")
    pink, green, rib, brown = "#c9ada0", "#4f7058", "#436049", "#4a3a34"
    b = along(0, 9.3, 2.4, 11.3, 2.7, 7.6, 2.7, 6.9, pink, green, rib, l=.35, r=.35, o=.3, step=.35) + [box(3.3, 6.6, 0, 2.4, 3.0, pink), box(0, 3.4, 11.3, 13.3, 2.3, pink), slab(3.0, 6.9, -.25, 2.4, 3.0, 3.16, brown)] + slope(-.2, 3.6, 11.2, 13.6, 2.9, 2.3, green, rib, over=(0, 0))
    b += [across(3.4, 7.0, [(2.4, 2.6), (6.9, 2.6), (6.9, 5.6), (2.4, 5.15)], pink)] + slope(3.0, 7.4, 1.9, 7.4, 5.2, 6.0, green, rib, over=(0, 0), step=.35, thick=.14)
    F, G, L, R, B = wall(3.3, 0, 3.3), wall(3.6, 2.4, 3.4), ((0, 11.3), (0, 2.4)), side(9.3, 11.3), back(9.3, 11.3)
    b += lit(F, [(1.7, 2.1, .6, 2.55, 3)], WHITE) + [on(F, .65 + .3 * k, .68 + .3 * k, .6, 2.55, "#8a5a4a", out=.1) for k in range(8)] + lit(G, [(.7, .8, 3.7, 4.95, 1), (2.75, .8, 3.9, 4.95, 1)], WHITE, brown, .08) + leaf(G, 1.72, .8, 3.16, 4.95, "#7a5a4c", None, ((.15, .85, .4, .92),)) + grid(wall(3.8, -.18, 3.05), 0, 3.8, 3.16, .9, "iron", "#b9a9a0") + grid(((3.05, 2.3), (3.05, -.18)), 0, 2.45, 3.16, .9, "iron", "#b9a9a0")
    b += lit(wall(3.3, 2.4), [(1.6, 1.3, 1.1, 2.4, 2)], WHITE) + lit(wall(2.7, 2.4, 6.6), [(1.3, 1.3, 1.1, 2.4, 2)], WHITE) + lit(L, [(2.4, 1.2, 1.1, 2.4, 2), (6.4, 1.2, 1.1, 2.4, 2), (3.4, 1.1, 3.8, 5.0, 2), (5.4, 1.1, 3.8, 5.0, 2)], WHITE) + lit(R, [(5.6, 1.2, 1.1, 2.4, 2), (4.9, 1.1, 3.8, 5.0, 2)], WHITE) + leaf(B, 4.6, 1.0, .1, 2.2, brown) + lit(B, [(1.8, 1.2, 1.1, 2.4, 2)], WHITE) + stack(4.4, 7.4, 7.0, 8.3, "#9a948c", .9, .5) + pipes([(3.25, -.1), (.1, 2.2)], 2.9, brown)
    b += [q for t, d, h in ((8.6, -4.6, 3.3), (9.9, -5.0, 3.0), (11.2, -5.3, 3.4), (12.6, -5.6, 3.1), (14.0, -5.9, 3.5)) for q in cypress(t, d, 1.6, h, ("#6a7a34", "#77883c", "#5d6c2e"))]
    put("246279412", "Różowy dom pod zieloną blachą, ul. Obrońców Westerplatte 21A", "a house of pale pink render under a steep roof of dark green sheet: a flat dormer with a balcony door between two narrow windows, below it a terrace with a pale iron rail on a ground-floor room with a broad barred window; a line of tall old thujas along the pavement hides its right part. That part, the sides and the back are guessed.",
        [22.9934508, 53.8354773], 9.3, 13.3, colors(pink, green, WHITE, "#a5968c", door=brown, chimney="#9a948c"), b, cap=[1, 8, 3, 11], seen="the left half of the front")

    put = writer(street, "ulica Juliusza Słowackiego", "look")
    drab, cream, sheet, rib = "#a39a94", "#dcd0a6", "#b5c0c6", "#a2adb3"
    F, L, R, B = wall(5.5, 0, 5.3), ((0, 14.7), (0, 7.4)), ((10.8, 0), (10.8, 18.8)), back(10.8, 18.8, 1.9)
    b = [body_([(5.3, LOW), (10.8, LOW), (10.8, 4.0), (5.3, 3.6)], 0, 7.4, drab), box(1.9, 10.8, 14.7, 18.8, 4.2, drab), body_([(0, LOW), (10.8, LOW), (10.8, 5.0), (4.7, 6.35), (0, 5.0)], 7.4, 14.7, cream)] + slope(5.0, 11.0, -.3, 7.4, 3.6, 4.05, sheet, rib, axis="t", over=(0, 0), step=.4) + slope(-.25, 4.7, 7.15, 14.9, 4.93, 6.4, "#d5d8d8", "#c2c6c6", axis="t", over=(0, 0), step=.5) + slope(4.7, 11.05, 7.15, 14.9, 6.4, 4.95, "#d5d8d8", "#c2c6c6", axis="t", over=(0, 0), step=.5) + slope(1.6, 11.0, 14.7, 19.0, 4.7, 4.2, "#d5d8d8", over=(0, 0))
    b += lit(R, [(5.6, 1.3, 1.6, 2.6, 2), (2.2, 1.3, 1.6, 2.6, 2), (11.0, 1.4, 1.6, 2.8, 2)], WHITE) + garage(F, 2.7, 2.8, 2.6, "#7a7f84", "#666b70") + lit(L, [(3.6, 1.4, 1.6, 2.8, 2)], WHITE) + lit(B, [(4.4, 1.2, 1.2, 2.2, 2)], WHITE) + stack(5.6, 11.0, 5.8, 7.3, "#6d6a66", .9, .6) + [slab(5.05, 5.08, 11.4, 11.43, 6.0, 9.4, "#7a7f84")] + tree(13.6, 5.4, 3.6, .8, 4.6)
    put("440049595", "Warsztat na tyłach domów, ul. Słowackiego", "a workshop seen between two houses over a garden: a low grey plastered front part under pale sheet and behind it a taller cream gable with a dark chimney and an aerial. The windows, the gate and the far sides are guessed; an apple tree hides the right part.",
        [22.9735384, 53.8347846], 10.8, 18.9, colors(cream, sheet, WHITE, drab, door="#7a7f84", chimney="#6d6a66"), b, cap=[1, 10, 8, 14], seen="the upper part of the front")

    put = writer(street, "ulica Tartaczna", "look")
    cream, tile, dark, trim = "#e2d5b4", "#6f6d6c", "#3a3634", "#4a3a34"
    b = gable(0, 10.2, 3.6, 10.8, 3.2, 8.0, 3.6, 4.7, cream, tile, "#605e5d", f=.35, k=0, l=.35, r=.35, step=.32, trim=trim) + [box(0, 10.2, 0, 3.6, 3.1, cream), slab(-.25, 10.45, -.35, 3.6, 3.1, 3.32, trim)]
    F, G, L, R = wall(10.2), wall(10.2, 3.6), left(10.8), side(10.2, 10.8)
    b += lit(G, [(4.7, .95, 4.1, 5.6, 1)], WHITE) + [on(G, 1.0, 9.2, 3.62, 3.75, trim, out=.05)] + lit(F, [(1.6, 1.2, 1.2, 2.3, 2), (8.0, 1.6, 1.0, 2.4, 2)], WHITE) + leaf(F, 4.8, 1.0, .1, 2.2, trim) + gable_side(10.2, 5.6, 9.0, tile, cream, trim)
    b += lit(L, [(3.0, 1.2, 1.1, 2.4, 2), (6.0, 1.2, 1.1, 2.4, 2)], WHITE) + lit(R, [(4.4, 1.2, 1.1, 2.4, 2)], WHITE) + stack(5.1, 6.4, 7.3, 9.3, "#7a6a5e", .9, .6, pattern="brick") + stack(5.6, 9.2, 7.0, 8.9, "#7a6a5e", 1.0, .6, pattern="brick")
    b += [tent([(12.2, -4.4), (19.0, -4.4), (19.0, 1.6), (12.2, 1.6)], [(15.5, -1.4), (15.7, -1.4)], 2.4, 4.4, "#4a4a4e", under="#3a3a3c"), slab(12.7, 18.5, -3.9, 1.1, 0, 2.4, "#3f5450")] + [q for k in range(5) for q in clump(13.0 + 1.3 * k, -4.5, 1.5, 2.1 + .2 * (k * 2 % 3), "#4a6a34", "#557840")]
    b += [q for k in range(7) for q in spruce(4.0 + 2.6 * k, -9.4 + .3 * (k % 2), 1.7, 1.9 + .3 * (k * 3 % 4) / 3, ("#8aa3a0", "#7f9a94", "#93aaa6")[k % 3])] + net((2.0, -11.2), (21.0, -11.6), "#4a6a58", high=1.2, base=("#a8a49c", .22))
    put("440042807", "Kremowa połowa bliźniaka z altaną, ul. Tartaczna 2", "the street half of a twin house: a cream gable with one narrow window over a flat-roofed ground floor, a steep roof of grey tiles with a small cross gable on the right side and heavy chimneys; before it an arbour under a dark hipped roof overgrown with green, and a row of young blue spruces behind a wire fence. The openings of the ground floor and the sides are guessed; the other half of the house stands behind it.",
        [23.0279152, 53.8530763], 10.2, 10.8, colors(cream, tile, WHITE, "#b5a98c", door=trim, chimney="#7a6a5e"), b, cap=[1, 9, 1, 10], seen="the gable")

    put = writer(street, "ulica Bagienna", "look")
    pale, tile, rib, dark = "#d9d0c6", "#6a625d", "#5b534f", "#4a4340"
    b = along(0, 16.1, 0, 7.6, 3.5, 7.4, 3.9, 4.4, pale, tile, rib, l=.4, r=.4, o=.45, step=.33)
    b += [body_([(4.0, LOW), (11.0, LOW), (11.0, 3.8), (7.5, 6.6), (4.0, 3.8)], 7.0, 13.4, pale)] + slope(3.6, 7.5, 5.0, 13.8, 3.5, 6.65, tile, rib, axis="t", over=(0, 0), step=.33) + slope(7.5, 11.4, 5.0, 13.8, 6.65, 3.5, tile, rib, axis="t", over=(0, 0), step=.33)
    F, L, R, B = wall(16.1), left(7.6), side(16.1, 7.6), back(16.1, 7.6)
    b += [q for t in (9.0, 10.6, 12.2) for q in slope(t, t + .75, .9, 2.0, 4.36, 5.34, "#5a7088", over=(0, 0), thick=.07)] + stack(10.6, 4.9, 6.6, 8.0, "#a0573f", .6, .5, pattern="brick")
    b += lit(F, [(2.6, 1.6, 1.0, 2.4, 2), (6.4, 1.6, 1.0, 2.4, 2)], dark) + lit(L, [(3.6, 1.4, 1.0, 2.4, 2), (3.4, 1.2, 4.2, 5.6, 2)], dark) + lit(R, [(4.4, 1.4, 1.0, 2.4, 2), (4.4, 1.2, 4.2, 5.6, 2)], dark) + leaf(back(11.0, 13.4, 4.0), 3.5, 1.1, .1, 2.3, dark) + lit(back(11.0, 13.4, 4.0), [(3.5, 1.4, 3.9, 5.2, 2)], dark) + lit(B, [(2.4, 1.4, 1.0, 2.4, 2), (14.0, 1.4, 1.0, 2.4, 2)], dark)
    b += [q for t, w, h in ((-2.6, 3.6, 7.0), (9.4, 2.6, 4.2)) for q in spruce(t, -3.6, w, h, "#7f9a9a")] + cypress(.6, -3.6, 1.7, 5.4) + [q for k in range(5) for q in [slab(3.4 * k - 4.22, 3.4 * k - 3.78, -7.6, -7.16, 0, 1.4, "#a5563c", pattern="brick")]] + lane((-4.0, -7.3), (9.6, -7.3), "pales", "#2f2d2c", None, ("#9a8f86", .25), 1.25, 3.4)
    put("440049905", "Dom pod brązową dachówką w ogrodzie, ul. Bagienna 24", "a big house seen from its garden side: one long slope of grey-brown tiles with three small roof windows and a brick chimney, a pale wall without openings at its right end, a tall blue spruce and a slim thuja before it, and a fence of dark pales between brick piers. The openings on the left, behind the trees, both ends and the entrance side are guessed.",
        [22.9741200, 53.8336569], 16.1, 13.5, colors(pale, tile, dark, "#b5aca2", door=dark, chimney="#a0573f"), b, cap=[1, 15, 1, 7], seen="the garden side from Słowackiego")

    put = writer(street, "ulica Partyzantów", "look")
    olive, salmon, brown, tile = "#a9a57f", "#c08a72", "#4a2f2a", "#8a5a50"
    b = [box(0, 6.1, 0, 6.0, 2.75, olive)] + slope(-.2, 6.2, -.5, 6.2, 2.7, 3.8, "#9aa09c", "#848a86", over=(0, 0), step=.32) + [across(6.1, 13.1, [(0, LOW), (7.8, LOW), (7.8, 7.4), (0, 5.9)], salmon), across(13.1, 16.2, [(.3, LOW), (7.8, LOW), (7.8, 7.0), (.3, 7.0)], "#b5b0a6")] + slope(5.8, 13.2, -.9, 8.0, 5.75, 7.5, tile, "#784c43", over=(0, 0), step=.35, thick=.16) + slope(13.1, 16.4, 0, 8.0, 7.0, 7.7, "#4a4a4c", over=(0, 0))
    F, G, L, R, B = wall(6.1), wall(7.0, 0, 6.1), left(6.0), side(16.2, 7.8), back(16.2, 7.8, 6.1)
    b += garage(G, 1.75, 2.5, 2.7, brown, "#33201d", n=5) + [on(G, .55 + .42 * k, .8 + .42 * k, 1.75, 2.0, "#6a4a42", out=.075) for k in range(6)] + garage(G, 5.2, 2.5, 2.7, brown, "#33201d", n=5) + garage(F, 2.9, 2.6, 2.25, "#d9d8d2", "#c2c1bb", n=5)
    b += lit(G, [(1.5, 2.4, 4.3, 5.6, 4), (5.2, 1.6, 4.3, 5.6, 2)], brown) + leaf(G, 3.4, .9, 3.1, 5.4, brown, None, ((.15, .85, .35, .92),)) + [slab(6.1, 13.1, -1.2, 0, 2.95, 3.1, brown)] + grid(wall(7.0, -1.15, 6.1), 0, 7.0, 3.1, .95, "boards", brown) + [slab(7.0, 8.4, -1.35, -1.17, 3.75, 3.92, "#6a4a3c"), *clump(7.7, -1.26, .9, .35, "#d9a0a8", "#6d9048", base=3.9)]
    b += lit(wall(3.1, .3, 13.1), [(1.5, 1.4, 4.3, 5.5, 2), (1.5, 1.4, 1.2, 2.4, 2)], WHITE) + windows(B, 4, 10.1, 1.2, 4.3, 5.6, WHITE) + windows(B, 4, 10.1, 1.2, 1.2, 2.4, WHITE) + lit(R, [(4.0, 1.2, 4.3, 5.6, 2)], WHITE)
    put("439575962", "Dom nad garażami w głębi podwórza, ul. Partyzantów", "a yard building at the end of a drive: over a wide panelled dark brown garage door runs a balcony of dark brown boards with flowers, behind it a strip of brown windows under a low red-brown roof; to its left a low olive garage under grey tiles. The right part, which the neighbour's house hides, and the back are guessed.",
        [22.9970463, 53.8463424], 16.2, 7.8, colors(salmon, tile, brown, "#9a8f86", door=brown), b, cap=[7, 15, 1, 7], seen="the garage and the balcony over it")


def small(street):
    """Miłkowa, Żurawia and a yard on Nadrzeczna."""
    put = writer(street, "ulica Miłkowa", "look")
    pale, white, joint, brown, pink = "#cfc9c3", "#e2dedb", "#77716c", "#5a3a34", "#b08478"
    F, L, R, B = wall(8.1), left(9.1), side(8.1, 9.1), back(8.1, 9.1)
    b = along(0, 8.1, 0, 9.1, 5.6, 9.5, 7.0, 4.8, pale, "#5d5854", "#4f4a47", l=.3, r=.3, o=.45, step=.35) + [on(q, 0, n, .7, 2.15, white, out=.03) for q, n in ((F, 8.1), (R, 9.1), (L, 9.1))] + [z for q, n in ((F, 8.1), (R, 9.1), (L, 9.1)) for z in blockwork(q, 0, n, .7, 2.15, joint, .24, .42, .045)] + foot([F, R, L], .7, "#8a6a60", out=.05)
    b += [slab(8.1, 8.75, 4.4, 9.1, 2.35, 7.0, pale), slab(8.05, 8.8, 4.35, 9.15, 2.1, 2.36, pink), slab(8.1, 9.2, 1.9, 5.3, 4.35, 4.6, pale)] + slope(8.0, 9.0, 4.2, 9.4, 7.2, 6.9, "#5d5854", axis="t", over=(0, 0))
    Q = side(8.75, 9.1)
    b += lit(R, [(2.9, 1.15, 2.95, 4.05, 2), (3.4, 1.1, .95, 1.95, 2), (5.6, 1.1, 1.0, 1.95, 2)], brown, brown, .05) + leaf(R, 3.4, .9, 4.65, 6.5, brown, None, ((.15, .85, .3, .92),)) + lit(Q, [(7.4, 1.2, 2.95, 4.15, 2), (7.4, 1.2, 5.2, 6.4, 2)], brown, brown, .05)
    b += [on(q, 0, n, y, y + .13, brown, out=.03, near=-.03) for q, n in ((((9.15, 1.95), (9.15, 5.25)), 3.3), (((8.1, 1.95), (9.15, 1.95)), 1.05)) for y in (4.75, 5.0, 5.25, 5.5)] + [slab(9.08, 9.22, d - .06, d + .06, 4.6, 5.68, brown) for d in (1.95, 3.6, 5.2)]
    b += leaf(F, 3.0, 1.0, 2.2, 4.1, "#4a3431", brown) + lit(F, [(1.35, 1.3, 2.5, 3.95, 2)], WHITE, brown, .06) + slope(.2, 4.3, -1.5, 0, 4.2, 4.55, "#4a7a62", "#3f6a55", over=(0, 0), step=.25) + [on(((.3, -1.35), (4.2, -1.35)), .12 * k, .12 * k + .09, 3.95, 4.2, brown, out=.02) for k in range(32)] + posts([(.35, -1.3), (4.1, -1.3)], 4.0, brown, .08) + [slab(.3, 4.2, -1.4, 0, 0, 2.1, "#b5aea8")] + [slab(4.2 + .3 * k, 4.5 + .3 * k, -1.3, -.1, 0, 1.8 - .3 * k, "#a5a09a") for k in range(6)]
    b += pipes([(8.17, -.02)], 5.5, "#7a4a3c") + lit(F, [(6.2, 1.2, 4.6, 5.3, 2)], brown) + lit(L, [(4.5, 1.2, 2.9, 4.1, 2), (4.5, 1.2, 5.3, 6.5, 2)], brown) + lit(B, [(2.4, 1.2, 2.9, 4.1, 2), (5.6, 1.2, 2.9, 4.1, 2), (4.0, 1.2, 5.3, 6.5, 2)], brown) + stack(4.0, 4.6, 8.8, 10.4, "#8a5a48", .6, .5, pattern="brick")
    b += [q for k in range(5) for q in cypress(.4 + 1.45 * k, -3.9, 1.7, 2.6 + .25 * (k * 2 % 3), ("#6a7a34", "#77883c", "#5d6c2e"))] + tree(13.8, 4.8, 3.4, .7, 4.2)
    put("440049904", "Wysoki wąski dom z balkonem, ul. Miłkowa 4", "a tall narrow house: a high ground floor faced with white blocks in dark joints on a reddish foot, pale smooth render above; the side has brown windows, a corner balcony with a brown boarded rail and a shallow bay on a pink ledge, the front a brown door and window under a small green canopy; a thick hedge of thujas hides the steps, which are guessed with the top of the front, the left side and the back.",
        [22.9724398, 53.8334042], 8.1, 9.1, colors(pale, "#5d5854", brown, "#8a6a60", door="#4a3431", chimney="#8a5a48"), b, cap=[1, 7, 1, 8], seen="the front and the right side")

    put = writer(street, "ulica Żurawia", "look")
    green, sea, iron, slate = "#a9b06c", "#a9c2b4", "#4a3431", "#5a5f69"
    F, L, R, S, B = wall(4.0, 0, 3.9), ((0, 11.4), (0, 2.2)), ((11.6, 2.2), (11.6, 13.9)), wall(3.7, 2.2, 7.9), back(11.6, 13.9)
    b = along(0, 11.6, 2.2, 11.4, 3.9, 6.4, 3.9, 6.8, green, slate, "#4c515a", l=.4, r=.4, o=.4, step=.33) + [box(7.6, 11.6, 11.4, 13.9, 3.8, green), body_([(3.9, LOW), (7.9, LOW), (7.9, 4.35), (5.9, 5.6), (3.9, 4.35)], 0, 2.4, green)] + slope(3.5, 5.9, -.4, 5.4, 4.05, 5.7, slate, "#4c515a", axis="t", over=(0, 0), step=.33) + slope(5.9, 8.3, -.4, 5.4, 5.7, 4.05, slate, "#4c515a", axis="t", over=(0, 0), step=.33) + slope(7.4, 11.9, 11.3, 14.3, 4.6, 3.6, slate, over=(0, 0))
    b += lit(F, [(1.8, 1.3, 2.55, 3.85, 2)], WHITE, sill=iron) + [on(F, .75, 3.25, .05, 1.65, "#6d5a52", out=.04)] + [on(F, .78 + .125 * k, .8 + .125 * k, .05, 1.65, "#574640", out=.055) for k in range(20)] + pipes([(3.95, -.06), (7.85, -.06)], 4.1, iron) + [on(F, -.1, 4.1, 1.72, 1.82, "#8a5a48", out=.12)]
    b += [on(S, 0, 2.75, 0, 3.85, sea, out=.02), on(S, 2.75, 3.7, 0, 3.85, "#c9c0ba", out=.03)] + [face(S, [(2.78, y), (3.68, y + .8), (3.68, y + .83), (2.78, y + .03)], "#a59c96", out=.045) for y in [.2 + .3 * k for k in range(9)]] + leaf(S, 1.6, .75, 1.85, 3.8, WHITE, None, ((.15, .85, .1, .92),)) + lit(S, [(.85, .7, 2.4, 3.8, 1)], WHITE)
    b += [slab(7.9, 10.0, .3, 2.2, 0, 1.75, "#8f8a88"), slab(7.85, 10.05, .25, 2.2, 1.75, 1.85, "#a5a09c")] + [slab(10.0 + .3 * k, 10.3 + .3 * k, .9, 2.1, 0, 1.5 - .3 * k, "#a5a09c") for k in range(5)] + grid(wall(2.1, .32, 7.9), 0, 2.1, 1.85, 1.0, "iron", iron) + [on(wall(2.1, .32, 7.9), .17 * k, .17 * k + .03, 2.95, 4.3, iron, out=.02) for k in range(13)] + [slab(9.94, 10.02, .28, .36, 1.8, 4.3, iron)]
    b += [on(((10.0, .9), (11.6, .9)), 0, 1.6, y, y + .05, iron, out=.02) for y in ()] + [face(((10.0, .9), (11.6, .9)), [(0, 2.8), (1.6, 1.0), (1.6, 1.06), (0, 2.86)], iron, out=.02)]
    b += slope(1.6, 2.4, 3.4, 4.5, 4.72, 5.35, "#4d575c", over=(0, 0), thick=.06) + lit(((0, 11.4), (0, 2.2)), [(3.0, 1.3, 1.8, 3.1, 2), (6.4, 1.3, 1.8, 3.1, 2)], WHITE) + lit(R, [(4.4, 1.3, 1.8, 3.1, 2), (9.6, 1.3, 1.8, 3.1, 2)], WHITE) + windows(B, 3, 11.6, 1.3, 1.8, 3.1, WHITE) + lit(wall(3.9, 2.2), [(1.8, 1.4, 1.8, 3.1, 2)], WHITE) + stack(8.4, 7.0, 5.8, 7.2, "#a0573f", .6, .5, pattern="brick")
    b += [slab(t - .25, t + .25, -1.2, -.7, 0, 1.95, green) for t in (8.1, 11.5)] + [tent([(t - .34, -1.29), (t + .34, -1.29), (t + .34, -.61), (t - .34, -.61)], [(t, -.95), (t, -.94)], 1.95, 2.15, "#c0624a") for t in (8.1, 11.5)] + lane((8.35, -.95), (11.25, -.95), "iron", iron, None, ("#b0573f", .55), 1.6, 2.9)
    put("440049534", "Zielony dom z garażem w piwnicy, ul. Żurawia 10", "a house in mossy green render whose gabled bay stands over a brown garage door sunk below the street; beside it a wall in sea green with a landing behind curled brown ironwork and a strip of slanting pale boards. Roof forms from the survey; the gable above the street, the garden sides and the back are guessed.",
        [22.9604277, 53.8473775], 11.6, 13.9, colors(green, slate, WHITE, "#8a8f5a", door="#6d5a52", chimney="#a0573f"), b, cap=[1, 11, 3, 11], seen="the ground floor and the landing")

    put = writer(street, "ulica Nadrzeczna", "look")
    green, lid, brown = "#b3b58a", "#b9b9b5", "#7a4a38"
    F, L, R, B = wall(5.4), ((0, 12.9), (0, 0)), side(10.6, 16.9), back(10.6, 16.9)
    b = [face(((0, 0), (10, 0)), [(0, LOW), (10.6, LOW), (10.6, 4.8), (5.3, 5.6), (0, 4.8)], green, out=0, near=-12.9)] + [box(5.0, 10.6, 12.9, 16.8, 4.8, green)] + slope(-.5, 5.3, -.5, 13.2, 4.75, 5.65, lid, "#a5a5a1", axis="t", over=(0, 0), step=1.0, thick=.14) + slope(5.3, 11.1, -.5, 17.1, 5.65, 4.75, lid, "#a5a5a1", axis="t", over=(0, 0), step=1.0, thick=.14)
    G = wall(10.6)
    b += lit(G, [(7.5, 2.2, 3.55, 4.35, 4), (2.6, 2.2, 3.55, 4.35, 4)], "#4a3a34") + [on(G, 6.0, 8.4, .1, 2.2, brown, out=.04), on(G, 7.18, 7.22, .1, 2.2, "#5a3428", out=.055), on(G, 9.0, 9.9, .1, 2.2, "#8a93a0", out=.05), on(G, 1.4, 3.8, .1, 2.2, brown, out=.04), on(G, 2.58, 2.62, .1, 2.2, "#5a3428", out=.055), slab(0, 10.6, -.55, 0, 4.72, 4.8, "#8a5a48")]
    b += lit(R, [(s, 1.6, 3.4, 4.4, 2) for s in (3, 7, 11, 15)], "#4a3a34") + lit(L, [(s, 1.6, 3.4, 4.4, 2) for s in (3, 7, 10.5)], "#4a3a34") + lit(R, [(s, 1.2, 1.2, 2.2, 2) for s in (4, 9, 14)], "#4a3a34") + leaf(R, 6.5, 1.0, .1, 2.1, brown) + lit(B, [(3.0, 1.6, 3.4, 4.4, 2)], "#4a3a34") + clump(11.3, -1.4, 1.5, 1.9, "#4a6a34", "#557840")
    put("440236285", "Zielonkawy budynek w głębi podjazdu, ul. Nadrzeczna 71", "a two-storey yard building at the end of a drive between a spruce and a pine: pale green render, a flat roof that runs out over the front, a strip of dark-framed panes high up, a brown gate and a grey door below. Only that strip of the front shows; its left part, the long sides and the back are guessed.",
        [22.9762810, 53.8508183], 10.6, 16.9, colors(green, lid, "#4a3a34", "#9a9c78", door=brown), b, cap=[1, 9, 1, 12], seen="the right part of the front")


def body_(points, d0, d1, color):
    return face(((0, d0), (10, d0)), points, color, out=0, near=d0 - d1)


def gable_side(w, at, top, tile, skin, trim):
    """A small cross gable on the right-hand slope of the twin house."""
    return [face(((w, at), (w, at + 3.4)), [(0, 3.2), (3.4, 3.2), (3.4, 4.6), (1.7, 6.6), (0, 4.6)], skin, out=-.3, near=-4.0)] + slope(w - 4.2, w + .1, at - .3, at + 1.7, 4.25, 6.7, tile, "#605e5d", over=(0, 0), step=.32) + slope(w - 4.2, w + .1, at + 1.7, at + 3.7, 6.7, 4.25, tile, "#605e5d", over=(0, 0), step=.32) + lit(((w - .3, at), (w - .3, at + 3.4)), [(1.7, 1.0, 4.0, 5.4, 2)], WHITE)


def timber(street):
    """The timber house on Borki and houses with steep roofs on Konopnickiej, Letniskowa, Groszkowa and Arnikowa."""
    put = writer(street, "ulica Borki", "look")
    dark, mid, rust, zinc, white = ("#5f4334", "#6d4d3b", "#553c30", "#7a5843"), ("#8a6248", "#7d5841", "#946a4e", "#72503c"), "#b0654a", "#a9b0b5", "#c9ccc8"
    F, G, R, L, B = wall(5.4), wall(2.45, 0, 5.4), side(7.85, 7.2), left(7.2), back(7.85, 7.2)
    b = [body_([(0, LOW), (5.4, LOW), (5.4, 2.6), (2.7, 5.55), (0, 2.6)], 0, 7.2, "#5f4636"), body_([(5.4, LOW), (7.85, LOW), (7.85, 2.12), (5.4, 2.55)], .02, 7.2, "#6d4d3b")]
    b += slope(-.35, 2.7, -.3, 7.4, 2.25, 5.65, zinc, "#8f979c", axis="t", over=(0, 0), step=.5) + slope(2.7, 5.55, -.3, 7.4, 5.65, 2.55, zinc, "#8f979c", axis="t", over=(0, 0), step=.5) + slope(5.5, 8.05, -.2, 7.4, 2.6, 2.1, zinc, "#8f979c", axis="t", over=(0, 0), step=.5)
    b += [q for k in range(6) for q in slope(4.1 + .1 * (k % 2), 5.6, 1.2 + .62 * k, 1.78 + .62 * k, 4.17 - .1 * (k % 2) + .06, 2.55 + .06, ("#8a4a32", "#9a5a3c", "#7a4430")[k % 3], axis="t", over=(0, 0), thick=.07)]
    b += [face(F, [(0, 2.62), (5.4, 2.62), (2.7, 5.5)], rust, out=.05), on(F, 0, 5.4, 2.52, 2.62, "#4a352b", out=.09)]
    b += levels(F, 0, 5.4, 1.0, 2.52, dark, wide=.14) + planks(F, 0, 5.4, .12, .94, mid, wide=.11) + [on(F, 0, 5.4, .94, 1.0, "#4a352b", out=.06), on(F, 0, 5.4, -.1, .12, "#a59c92", out=.03)]
    b += levels(G, 0, 2.45, 1.0, 2.1, mid, wide=.12, out=.05) + planks(G, 0, 2.45, .05, .94, mid, wide=.11, out=.05) + [on(G, 0, 2.45, .94, 1.0, "#4a352b", out=.075), on(F, 5.33, 5.45, 0, 2.55, "#4a352b", out=.09)]
    b += levels(R, 0, 7.2, 1.0, 2.05, dark, wide=.14) + planks(R, 0, 7.2, .05, .94, mid, wide=.12) + [on(R, 0, 7.2, .94, 1.0, "#4a352b", out=.06)] + levels(L, 0, 7.2, 1.0, 2.5, dark, wide=.14) + planks(L, 0, 7.2, .05, .94, mid, wide=.12) + levels(B, 0, 7.8, .1, 2.05, dark, wide=.16)
    b += lit(F, [(2.75, .82, .98, 2.28, 2)], white, white, .11, .07) + [on(F, 2.34, 3.16, 1.78, 1.84, white, out=.15)] + lit(F, [(2.72, .32, 4.0, 4.5, 1)], "#4a352b", out=.08) + lit(G, [(1.3, 1.45, 1.0, 1.98, 3)], white, white, .09, .08) + lit(R, [(1.0, .8, 1.05, 1.9, 2)], white, white, .1, .06) + leaf(R, 3.4, .85, .05, 1.95, "#5a4234", "#4a352b") + lit(R, [(5.6, .8, 1.05, 1.9, 2)], white, white, .1, .06) + lit(L, [(2.2, .82, .98, 2.2, 2), (5.2, .82, .98, 2.2, 2)], white, white, .11, .06)
    b += stack(2.75, 3.6, 5.0, 6.5, "#5a4a42", .62, .55, pattern="brick", cap="#5a4a42") + dish(3.55, .22, 3.35, .5, line=((0, -.05), (5.4, -.05)), color="#8a8d90") + pipes([(7.92, -.08)], 2.1, "#8f979c", .08) + [slab(2.66, 2.72, -.28, -.22, 5.6, 7.2, "#7a7f84")]
    b += tree(11.2, 1.8, 3.0, .7, 3.7) + tree(13.6, -2.2, 4.2, .6, 4.6) + [slab(-4.6 + .19 * k, -4.6 + .19 * k + .09, -4.7, -4.62, 0, 1.15 + .14 * (k * 5 % 4) / 3, ("#5f564c", "#6d6358", "#544b42")[k % 3]) for k in range(38)] + [on(((-4.7, -4.6), (2.7, -4.6)), 0, 7.4, y, y + .07, "#5a5046", out=0, near=-.06) for y in (.3, .9)]
    put("247162202", "Drewniany domek z rudym szczytem, ul. Borki 13", "a small old timber house with its gable to the street: level boards weathered almost black above the sills and a dado of upright brown boards below, a gable of smooth rust-red sheet with one tiny window and a dish, an old white window with a transom, and along the right side a lower lean-to in lighter narrow boards with a window of three lights; seamed sheet on the roof, silver above and rusty towards the eave, a rough brick chimney, apple trees and a fence of split pales. The far half of the lean-to, the left side and the back are guessed.",
        [22.9700404, 53.8518328], 7.8, 7.2, colors("#5f4636", zinc, white, "#a59c92", door="#5a4234", chimney="#5a4a42"), b, cap=[1, 7, 1, 6.5], seen="the gable and the lean-to")

    put = writer(street, "ulica Marii Konopnickiej", "look")
    wood, red, rib, white = "#6a4a3e", "#b0504a", "#c98a80", "#e4e2dc"
    F, P, L, R, B = wall(18.2, 1.9), wall(5.4, 0, 6.4), left(13.5), side(18.2, 13.5), back(18.2, 12.0)
    b = along(0, 18.2, 1.9, 12.0, 2.75, 8.8, 2.5, 6.5, wood, red, rib, l=.35, r=.35, o=.4, step=.55) + gable(6.4, 11.8, 0, 6.5, 2.9, 7.6, 2.9, 9.1, wood, "#b8625a", rib, f=.35, k=0, l=.35, r=.35, step=.55) + [box(0, 4.8, 12.0, 13.6, 2.7, wood), box(14.1, 18.2, 12.0, 14.2, 2.2, wood)] + slope(-.2, 5.0, 11.8, 13.9, 3.2, 2.7, red, over=(0, 0)) + slope(13.9, 18.4, 11.8, 14.5, 2.6, 2.1, red, over=(0, 0))
    b += [q for t0, t1 in ((1.6, 3.6), (14.4, 16.6)) for q in [across(t0, t1, [(2.8, 3.5), (5.2, 3.5), (5.2, 5.6), (2.8, 5.1)], "#4a3a34"), *slope(t0 - .2, t1 + .2, 2.4, 5.8, 5.1, 6.0, red, over=(0, 0)), *lit(((t0, 2.8), (t1, 2.8)), [((t1 - t0) / 2, 1.2, 3.8, 4.9, 2)], white)]] + slope(4.5, 5.2, 3.0, 4.0, 4.25, 5.55, "#5a6a72", over=(0, 0), thick=.07)
    b += lit(F, [(3.0, 1.0, 1.0, 2.35, 2), (5.3, .9, 1.0, 2.35, 2), (13.6, 1.0, 1.0, 2.35, 2), (16.4, 1.0, 1.0, 2.35, 2)], white, white, .1) + lit(P, [(1.4, 1.1, 1.0, 2.35, 2), (4.0, 1.1, 1.0, 2.35, 2), (2.7, 1.2, 4.0, 5.4, 2)], white, white, .1) + foot([F, P, L, R], .4, "#8a8076")
    b += lit(L, [(5.0, 1.0, 1.0, 2.3, 2), (9.6, 1.0, 1.0, 2.3, 2), (7.0, 1.0, 4.2, 5.5, 2)], white, white, .1) + leaf(R, 4.0, 1.0, .1, 2.2, "#5a3a30", white) + lit(R, [(7.6, 1.0, 1.0, 2.3, 2), (5.2, 1.0, 4.2, 5.5, 2)], white, white, .1) + lit(B, [(6.6, 1.0, 1.0, 2.2, 2), (9.6, 1.0, 1.0, 2.2, 2)], white) + stack(6.0, 7.0, 8.2, 10.1, "#9a5642", .7, .6, pattern="brick") + stack(12.6, 7.0, 8.2, 10.0, "#9a5642", .7, .6, pattern="brick")
    b += [q for t, d, w, h, c in ((-1.4, -7.0, 4.6, 11.0, "#4a6a5c"), (8.4, -6.0, 5.0, 12.4, "#57766a"), (17.6, -7.4, 5.4, 11.6, "#4f6a3c")) for q in spruce(t, d, w, h, c)] + clump(11.4, -8.2, 3.0, 2.4, "#7a3f4a", "#8a4a55") + clump(5.0, -8.0, 3.4, 2.2, "#5d7a34", "#6d8a40") + net((-2.0, -11.2), (20.0, -11.2), "#6a665f", high=1.2)
    put("540504595", "Dom pod wyblakłą czerwoną blachą w świerkach, ul. Konopnickiej", "a long brown house at the edge of the wood under a big steep roof of faded red sheet patched with paler stripes: two dark dormers near its ends, small white windows below, tall spruces and a red barberry before it. The spruces hide the middle, so the cross gable known from the survey, half of the windows, the sides and the back are guessed.",
        [22.9952065, 53.8518554], 18.2, 14.3, colors(wood, red, white, "#8a8076", door="#5a3a30", chimney="#9a5642"), b, cap=[2, 16, 3, 11], seen="the roof and pieces of the front")

    put = writer(street, "ulica Letniskowa", "look")
    white, rust, zinc, orange, brown = "#eceae8", "#a5684c", "#b9b5b0", "#b5673c", "#5a3a2c"
    F, G, L, R, B = wall(4.9, 0, 3.1), wall(11.1, 2.3), left(11.6), side(11.1, 11.6), back(11.1, 11.6)
    b = along(0, 11.1, 2.3, 11.6, 3.3, 7.0, 3.3, 7.0, white, rust, "#8a5440", l=.3, r=.3, o=.35, step=.5) + [box(3.1, 8.0, 0, 2.4, 3.05, white), slab(2.9, 8.2, -.2, 2.4, 3.05, 3.2, "#d9d6d2")]
    b += [q for t0, t1, c in ((-.3, .9, zinc), (9.6, 11.4, zinc), (2.4, 2.9, "#c08a70")) for q in slope(t0, t1, 1.95, 3.2 if c != zinc else 6.9, 3.03 + .06, 3.62 if c != zinc else 6.92, c, over=(0, 0), thick=.09)]
    b += [box_(3.0, 7.7, 3.4, 7.0, 3.2, 5.45, orange), tent([(2.7, 3.0), (8.0, 3.0), (8.0, 7.6), (2.7, 7.6)], [(4.4, 6.4), (6.3, 6.4)], 5.4, 6.75, rust)]
    D = wall(4.7, 3.4, 3.0)
    b += lit(D, [(1.25, .75, 3.9, 5.1, 1), (3.5, .75, 3.9, 5.1, 1)], WHITE) + leaf(D, 2.4, .95, 3.2, 5.1, WHITE, None, ((.08, .92, .06, .96),)) + [on(D, 0, 4.7, y, y + .02, "#96532f", out=.02) for y in (3.6, 4.0, 4.4, 4.8, 5.2)]
    b += lit(G, [(1.9, 1.3, 1.15, 2.5, 2), (9.6, 1.3, 1.15, 2.5, 2)], WHITE) + lit(F, [(1.4, 1.5, 1.15, 2.5, 2), (3.7, 1.3, 1.15, 2.5, 2)], WHITE) + [dict(slab(t - .07, t + .07, -.14, 0, 3.2, 4.2, WHITE)) for t in (3.2, 4.8, 6.4, 7.9)] + [on(wall(4.9, -.05, 3.1), 0, 4.9, y, y + .09, brown, out=.03, near=-.03) for y in (3.5, 3.8, 4.08)] + clump(6.6, .4, .7, .5, "#3f8a5a", "#3f8a5a", base=3.2)
    b += lit(L, [(4.0, 1.1, 1.15, 2.4, 2), (4.6, 1.1, 4.1, 5.3, 2)], WHITE) + leaf(R, 5.0, 1.0, .3, 2.4, brown) + lit(R, [(4.6, 1.1, 4.1, 5.3, 2)], WHITE) + windows(B, 3, 11.1, 1.2, 1.15, 2.4, WHITE) + stack(4.9, 7.0, 6.6, 7.9, "#6d6a66", 1.2, .6) + pipes([(3.0, 2.2), (.4, 2.2)], 3.2, "#4a4a4c", .09)
    b += lane((-1.6, -8.6), (10.6, -8.6), "slats", "#4f3c33", None, None, 2.1, 3.0) + cypress(8.6, -5.4, 2.4, 6.0, ("#5d8a34", "#6a963c", "#527c2e")) + tree(-1.4, -5.6, 3.6, .3, 4.6, ("#8a9a4a", "#96a656", "#7d8c40"), "#7a6a55")
    put("247407880", "Biały dom pod rdzawą blachą, ul. Letniskowa 7", "a white house under a steep roof of silver and rust-red sheet laid in patches: a hipped dormer clad in orange boards opens onto a terrace over the ground-floor bay, with white posts and brown rails; white windows, a tall fence of dark boards in front. The right end, behind a thuja, the sides and the back are guessed.",
        [22.9930088, 53.8497516], 11.1, 11.6, colors(white, rust, WHITE, "#c9c5c0", door=brown, chimney="#6d6a66"), b, cap=[1, 10, 3.4, 11], seen="the front")

    put = writer(street, "ulica Groszkowa", "look")
    cream, brown, tile, wood = "#dcd8c9", "#4a3630", "#6a4a42", "#5a3d33"
    b = gable(0, 10.2, 0, 11.9, 3.9, 8.8, 3.9, 5.1, cream, tile, "#5c3f38", f=1.1, k=.4, l=.6, r=.6, step=.43, thick=.14, trim=brown)
    F, L, R, B = wall(10.2), left(11.9), side(10.2, 11.9), back(10.2, 11.9)
    b += foot([F, L, R, B], .8, "#5a4640") + lit(F, [(2.95, .75, 1.65, 2.6, 1), (6.45, 1.1, 1.65, 2.7, 2), (4.55, 1.05, 4.25, 5.15, 2), (5.7, .65, 6.2, 7.0, 1)], WHITE) + leaf(F, 6.35, .8, 3.25, 5.05, WHITE, None, ((.12, .88, .08, .94),)) + leaf(F, 4.9, .95, .8, 2.65, brown, None, ((.35, .65, .6, .85),)) + [on(F, s - .3, s + .3, .25, .62, WHITE, out=.05) for s in (2.85, 7.9)] + [on(F, s - .24, s + .24, .3, .56, "#4d575c", out=.07) for s in (2.85, 7.9)]
    b += [slab(.6, 9.6, -1.1, 0, 3.05, 3.2, wood)] + [on(q, 0, n, y, y + .12, wood, out=.03, near=-.03) for q, n in ((wall(9.0, -1.05, .6), 9.0), (((.63, 0), (.63, -1.05)), 1.05), (((9.57, -1.05), (9.57, 0)), 1.05)) for y in (3.4, 3.65, 3.92)] + [slab(t - .06, t + .06, -1.12, -1.0, 3.05, 4.05, wood) for t in (.65, 3.6, 6.6, 9.55)] + [slab(t - .08, t + .08, -1.05, 0, 2.88, 3.05, wood) for t in (1.0, 3.0, 5.0, 7.0, 9.2)]
    b += [slab(3.7, 6.2, -1.1, 0, 0, .78, "#a59c94"), slab(3.7, 6.2, -1.45, -1.1, 0, .52, "#a59c94"), slab(3.7, 6.2, -1.8, -1.45, 0, .26, "#a59c94")] + grid(((3.75, 0), (3.75, -1.7)), 0, 1.7, .55, .85, "iron", "#2f3234") + grid(((6.15, -1.7), (6.15, 0)), 0, 1.7, .55, .85, "iron", "#2f3234") + stack(4.4, 4.4, 7.6, 9.6, "#a5573f", .6, .5, pattern="brick") + stack(6.4, 8.0, 6.9, 9.0, "#a5573f", .6, .5, pattern="brick") + dish(3.5, .5, 7.9, .3)
    b += [q for d in (3.2, 8.4) for q in slope(7.2, 7.95, d, d + .8, 6.87, 6.15, "#4d575c", axis="t", over=(0, 0), thick=.07)] + windows(R, 3, 11.9, 1.1, 1.65, 2.8, WHITE) + windows(L, 3, 11.9, 1.1, 1.65, 2.8, WHITE) + lit(B, [(3.0, 1.2, 1.65, 2.8, 2), (7.2, 1.2, 1.65, 2.8, 2), (5.1, 1.4, 4.2, 5.4, 2)], WHITE)
    b += clump(9.6, -1.6, 1.9, 2.0, "#c9c23a", "#b5b434") + clump(2.7, -1.2, 1.0, .8, "#5d8040", "#6d9048") + clump(7.4, -1.4, 1.1, .9, "#5d8040", "#6d9048")
    F0 = -14.4
    b += [slab(t - .28, t + .28, F0 - .28, F0 + .28, 0, 1.9, "#a5523c", pattern="brick") for t in (.6, 7.2, 9.2)] + [tent([(t - .36, F0 - .36), (t + .36, F0 - .36), (t + .36, F0 + .36), (t - .36, F0 + .36)], [(t, F0), (t, F0 + .01)], 1.9, 2.05, "#55504c") for t in (.6, 7.2, 9.2)] + gate((.9, F0), (3.95, F0), 1.75, "#22262a") + gate((3.98, F0), (6.9, F0), 1.75, "#22262a") + gate((7.5, F0), (8.9, F0), 1.6, "#22262a")
    put("1085382103", "Kremowy dom z drewnianym balkonem przez cały szczyt, ul. Groszkowa", "a cream house with its tall gable to the street under a brown sheet roof that runs far out: a balcony of brown boards across the whole gable, a brown door over steps with little iron rails, small white windows, brick chimneys; brick piers and black iron gates at the pavement. The sides and the back are guessed.",
        [22.9711347, 53.8358949], 10.2, 11.9, colors(cream, tile, WHITE, "#5a4640", door=brown, chimney="#a5573f"), b, cap=[1, 9, 1, 11])

    put = writer(street, "ulica Arnikowa", "look")
    lime, moss, roof, rib, dark = "#c9cea5", "#a9ae78", "#4c5a55", "#414e49", "#4a4038"
    F, P, L, R, B = wall(7.7, 1.7), wall(1.8, 0, 4.1), left(12.5), side(7.7, 12.8), back(7.7, 12.8)
    b = gable(0, 7.7, 1.7, 12.8, 3.7, 7.3, 4.3, 4.0, lime, roof, rib, f=.35, k=.35, l=.4, r=.4, step=.35, trim=roof) + [on(F, 0, 3.7, 0, 3.6, moss, out=.02), face(F, [(0, 3.6), (3.7, 3.6), (3.7, 6.9), (0, 3.7)], moss, out=.02), box(4.1, 5.9, 0, 1.7, 2.6, lime), box(3.5, 7.1, 12.8, 14.7, 2.9, lime)] + slope(3.7, 5.0, -.3, 1.8, 2.55, 3.35, roof, rib, axis="t", over=(0, 0)) + slope(5.0, 6.3, -.3, 1.8, 3.35, 2.55, roof, rib, axis="t", over=(0, 0)) + slope(3.3, 7.3, 12.7, 15.0, 3.3, 2.8, roof, rib, over=(0, 0))
    b += [face(P, [(0, 2.6), (1.8, 2.6), (.9, 3.2)], lime, out=0, near=-1.7)] + leaf(P, .9, .95, .3, 2.35, dark, None, ((.2, .8, .5, .9),)) + lit(F, [(5.5, 1.1, 4.2, 4.95, 2), (2.0, 1.1, 1.2, 2.5, 2), (2.6, 1.0, 4.2, 5.2, 2)], WHITE, dark, .06) + dish(7.1, .3, 3.3, .38, line=((0, 1.4), (30, 1.4)), color="#55585a") + stack(2.9, 4.2, 6.2, 8.6, "#c9a870", .6, .6, pattern="brick") + foot([F, L, R], .4, "#b9b5ab")
    b += [face(R, [(4.2, 3.9), (8.2, 3.9), (8.2, 5.6), (4.2, 5.6)], "#d3c6a8", out=-.4, near=-3.2)] + slope(4.4, 7.6, 5.7, 10.1, 6.5, 5.55, roof, rib, axis="t", over=(0, 0)) + lit(((7.3, 5.9), (7.3, 9.9)), [(2.0, 1.4, 4.3, 5.3, 2)], WHITE) + joints(((7.3, 5.9), (7.3, 9.9)), .02, 3.98, [4.2 + .22 * k for k in range(6)], "#b9ab8c", .015, .02)
    b += lit(R, [(3.0, 1.2, 1.2, 2.5, 2), (7.4, 1.2, 1.2, 2.5, 2)], WHITE) + lit(L, [(3.0, 1.2, 1.2, 2.5, 2), (7.4, 1.2, 1.2, 2.5, 2)], WHITE) + lit(B, [(5.4, 1.2, 1.2, 2.5, 2), (3.8, 1.2, 4.3, 5.4, 2)], WHITE) + cypress(1.9, -2.6, 3.4, 5.2, ("#7a8a34", "#87983c", "#6c7a2c")) + planks(((-7.0, -8.0), (8.6, -8.0)), 0, 15.6, .1, 1.3, ("#5f443a", "#6d4f43", "#543c33"), wide=.16, gap=.05)
    put("440049723", "Limonkowy dom z ostrym szczytem, ul. Arnikowa 23", "a narrow house in pale lime green whose gable climbs to a point left of the middle and is moss green beyond it: a gabled porch at the foot, one small white window high up, a dark dish, dark green tiles and a dormer in beige boards on the right slope; a golden conifer and a fence of brown boards in front. The left half of the gable behind the conifer, the sides and the back are guessed.",
        [22.9720893, 53.8318830], 7.7, 14.7, colors(lime, roof, WHITE, "#b9b5ab", door=dark, chimney="#c9a870"), b, cap=[1, 7, 2.6, 12], seen="the right half of the gable")


def yards(street):
    """What the gates and gaps show: Staszica, Ramotowskiego, Sarnia, Dąbrowskiego and Waryńskiego."""
    put = writer(street, "ulica Stanisława Staszica", "look")
    siding, seam, lid, dark, base = "#dedce0", "#c2c0c5", "#5a4640", "#463c3a", "#6a4a44"
    F, G, P, L, R, B = wall(11.9, 1.7, 2.9), wall(2.9, 1.7), wall(3.2, 0, 9.1), ((0, 6.9), (0, 1.7)), ((14.8, 1.7), (14.8, 6.9)), back(14.8, 6.9)
    b = [across(2.9, 14.8, [(1.7, LOW), (6.9, LOW), (6.9, 6.3), (1.7, 5.2)], siding), box(0, 2.9, 1.7, 6.9, 3.4, siding)] + slope(2.7, 15.0, 1.3, 7.1, 5.15, 6.4, lid, over=(0, 0), thick=.16) + [slab(-.2, 3.0, 1.4, 7.0, 3.4, 3.56, lid)]
    b += joints(F, 0, 11.9, [.55 + .2 * k for k in range(23)], seam, .012, .02) + joints(G, 0, 2.9, [.55 + .2 * k for k in range(14)], seam, .012, .02) + joints(L, 0, 5.2, [.55 + .2 * k for k in range(14)], seam, .012, .02) + foot([F, G, L, R], .5, base) + [slab(2.7, 2.9, 1.7, 6.9, 3.4, 5.7, siding)]
    b += garage(G, 1.35, 2.2, 1.95, dark, "#332b2a", n=5) + lit(G, [(1.0, .65, 2.05, 2.95, 1)], WHITE, dark, .07) + lit(F, [(1.1, 1.0, 3.5, 4.6, 2), (1.1, 1.0, 1.1, 2.1, 2), (4.1, 1.0, 3.5, 4.6, 2), (4.1, 1.0, 1.1, 2.1, 2)], WHITE, dark, .08) + leaf(F, 5.6, .9, .4, 2.35, WHITE, dark)
    b += [slab(8.9, 14.6, -.1, 1.7, 2.5, 2.65, "#c9c4bd"), slab(5.2 + 2.9, 6.8 + 2.9, .7, 1.7, 0, .38, "#a59c94")] + grid(wall(5.6, -.05, 8.95), 0, 5.6, 2.65, .9, "iron", "#c5c0b9") + leaf(F, 7.6, .85, 2.7, 4.6, WHITE, dark, ((.12, .88, .08, .94),)) + lit(F, [(9.6, 1.4, 3.4, 4.6, 2), (8.0, 1.8, 1.1, 2.1, 3)], WHITE, dark, .08) + slope(7.6, 14.9, -.5, 1.8, 4.6, 5.0, "#d9d6d2", over=(0, 0)) + [slab(t - .07, t + .07, -.2, -.06, 2.65, 4.62, dark) for t in (8.95, 14.5)] + [slab(t - .07, t + .07, -.1, .04, 0, 2.5, dark) for t in (9.1, 14.5)] + [slab(3.0, 3.5, 5.6, 6.2, 5.8, 6.7, "#e4e2dc")]
    b += [q for k in range(5) for q in clump(3.6 + 1.2 * k, .4, 1.2, .7, ("#c9b23a", "#5d8040", "#b5607a")[k % 3], "#6d9048")] + spruce(-12.0, -10.4, 5.0, 9.0, "#6a8a80") + tree(13.0, -4.6, 4.2, .8, 4.0) + windows(B, 5, 14.8, 1.1, 1.1, 2.1, WHITE) + lit(R, [(2.6, 1.1, 3.6, 4.6, 2)], WHITE)
    put("440237601", "Dom w białym sidingu z balkonem pod daszkiem, ul. Staszica", "a two-storey house in the depth of a garden, clad in white siding under a flat brown shed roof: dark-edged windows two above two, a low garage at its left end, a white door, and on the right a balcony with a pale rail under a canopy on dark posts. A big blue spruce stands at the pavement. The right end, behind an apple tree, and the back are guessed.",
        [22.9689220, 53.8534592], 14.8, 6.9, colors(siding, lid, WHITE, base, door=WHITE, chimney="#e4e2dc"), b, cap=[4, 14, 2.4, 6.3])

    put = writer(street, "ulica Konstantego Ramotowskiego", "look")
    white, joint, zinc, ivy = "#d3cec4", "#a9a398", "#b5babd", ("#3f4f2c", "#4a5c34", "#354426")
    F, L, R, B = wall(8.7), left(20.0), side(8.7, 20.0), back(8.7, 20.0)
    b = gable(0, 8.7, 0, 18.0, 2.9, 5.9, 2.9, 4.35, white, zinc, "#a5623f", f=.3, k=0, l=.4, r=.4, step=.8, trim="#4a5f58") + [box(0, 8.7, 17.8, 20.0, 2.9, white), tent([(-.4, 17.6), (9.1, 17.6), (9.1, 20.4), (-.4, 20.4)], [(4.35, 17.6), (4.35, 17.7)], 2.7, 5.9, zinc)]
    b += blockwork(F, 0, 8.7, .3, 2.9, joint, .13, .27, .012) + [on(F, max(.05, (y - 2.9) / .69), min(8.65, 8.7 - (y - 2.9) / .69), y, y + .02, joint, out=.012) for y in [3.0 + .14 * k for k in range(19)]] + foot([F, L, R], .3, "#a59c92")
    b += [dict(slab(t - w / 2, t + w / 2, -.35, .2, y, y + h, ivy[k % 3]), shape="bush", top=ivy[(k + 1) % 3]) for k, (t, y, w, h) in enumerate(((.5, 0, 1.5, 1.5), (.4, 1.0, 1.5, 1.5), (1.2, 1.9, 1.7, 1.6), (.7, .5, 1.2, 1.2), (2.3, 2.8, 1.8, 1.6), (3.3, 3.8, 1.8, 1.6), (4.4, 4.5, 1.7, 1.3), (5.5, 4.0, 1.6, 1.2), (5.1, 3.0, 1.0, 1.6), (6.4, 3.5, 1.4, .9), (4.0, 3.0, 1.4, 1.3)))]
    b += leaf(R, 2.2, .95, .1, 2.1, "#5a4a40", "#4a3f38") + lit(R, [(5.4, 1.1, 1.1, 2.2, 2), (9.4, 1.1, 1.1, 2.2, 2), (13.4, 1.1, 1.1, 2.2, 2)], WHITE) + lit(L, [(5.0, 1.1, 1.1, 2.2, 2), (9.0, 1.1, 1.1, 2.2, 2), (14.0, 1.1, 1.1, 2.2, 2)], WHITE) + lit(B, [(4.3, 1.1, 1.1, 2.2, 2)], WHITE) + [slab(2.0, 2.12, 5.0, 5.12, 4.4, 6.6, "#4a4642")]
    b += [slab(-6.0, 8.3, -7.4, -6.2, 0, 3.1, "#4f6a34", pattern="needle"), slab(11.0, 19.0, -7.4, -6.2, 0, 3.1, "#4f6a34", pattern="needle")]
    put("439564758", "Dom z białej cegły w winorośli, ul. Ramotowskiego", "a long low house of white silicate brick behind a tall clipped hedge with a gap for the drive: its street gable has no window, as the picture shows, and creeper covers the left half and climbs over the verge; pale sheet streaked with rust, a green board along the rake. The openings of the long sides and the back are guessed.",
        [22.9913868, 53.8389609], 8.7, 20.1, colors(white, zinc, WHITE, "#a59c92", door="#5a4a40"), b, cap=[1, 8, 1, 17.5], seen="the gable, in the gap of the hedge")

    put = writer(street, "ulica Sarnia", "look")
    grey, sheet, rib, wood, dark = "#b9b6b0", "#c9d0d4", "#b3babf", "#b98a48", "#3f4448"
    F, G, L, R, B = wall(12.8, .7), wall(13.7, 1.2, 12.8), ((0, 7.9), (0, 1.9)), side(26.6, 7.9), back(26.6, 7.9)
    b = [across(0, 12.8, [(1.0, LOW), (7.9, LOW), (7.9, 3.5), (1.0, 2.75)], grey), across(12.8, 26.6, [(1.2, LOW), (7.9, LOW), (7.9, 4.9), (1.2, 3.9)], "#a9aaa5")] + slope(-.2, 12.7, .3, 8.0, 2.72, 3.55, sheet, rib, over=(0, 0), step=.3) + slope(12.7, 26.8, .5, 8.0, 3.85, 4.95, sheet, rib, over=(0, 0), step=.3)
    W = wall(12.8, 1.0)
    b += garage(W, 10.4, 3.4, 2.2, dark, "#2c3033", n=5) + garage(W, 5.4, 2.8, 2.2, dark, "#2c3033", n=5) + leaf(W, 2.6, .95, .1, 2.1, dark)
    b += plankdoor(G, 2.9, 2.5, .1, 2.6, (wood, "#c39650", "#ad8040"), leaves=2) + lit(G, [(1.7, .95, 3.05, 3.65, 2), (4.9, .95, 3.05, 3.65, 2)], "#7a5a3c") + leaf(G, 5.2, 1.05, .1, 2.3, WHITE, None, ((.12, .88, .08, .94),)) + lit(G, [(8.6, 1.4, 1.2, 2.4, 2), (11.6, 1.4, 1.2, 2.4, 2)], WHITE) + lit(R, [(3.6, 1.2, 1.2, 2.4, 2)], WHITE) + windows(B, 6, 26.6, 1.2, 1.2, 2.4, WHITE) + panels(2.0, 11.0, 1.4, 7.4, 2.98, 3.62, 8, rows=3)
    b += [q for k in range(4) for q in cypress(9.6 + .5 * k, -4.6 + 1.1 * k, .9, 1.7, ("#b9b23a", "#a9a634", "#c4bc48"))]
    put("440236398", "Szare warsztaty z drewnianymi wrotami, ul. Sarnia", "a row of yard buildings at the end of a paved drive: on the right a taller grey workshop with a pair of wooden gates, small wooden windows above and a white glazed door under pale ribbed sheet, on the left a lower part with a dark garage door. The far ends and the back are guessed; the solar panels are on the orthophoto.",
        [23.0005612, 53.8374815], 26.6, 7.9, colors(grey, sheet, WHITE, "#a59f96", door=dark), b, cap=[14, 25, 2, 7], seen="the middle of the front, between two houses")

    put = writer(street, "ulica Jarosława Dąbrowskiego", "look")
    pale, brown, sheet, rib = "#dcd9d2", "#6a4a40", "#a5b0b8", "#8f9ba3"
    F, L, R, B = wall(12.0), left(6.5), side(12.0, 6.5), back(12.0, 6.5)
    b = [across(0, 12.0, [(0, LOW), (6.5, LOW), (6.5, 5.0), (0, 4.25)], pale)] + slope(-.35, 12.35, -.5, 6.8, 4.2, 5.05, sheet, rib, over=(0, 0), step=.5) + [slab(-.35, 12.35, -.56, -.48, 4.02, 4.24, "#55606a")]
    b += [on(F, a, z, 2.9, 4.15, brown, out=.03) for a, z in ((3.7, 4.25), (5.15, 5.6), (6.3, 6.75), (7.75, 8.2))] + [on(F, a + .05, z - .05, y, y + .02, "#543a32", out=.045) for a, z in ((3.7, 4.25), (5.15, 5.6), (6.3, 6.75), (7.75, 8.2)) for y in (3.1, 3.35, 3.6, 3.85)] + lit(F, [(s, 1.0, 2.9, 3.95, 2) for s in (1.1, 4.7, 7.25, 10.4)], WHITE) + lit(F, [(4.7, 1.0, .9, 1.9, 2), (8.6, 1.0, .9, 1.9, 2)], WHITE) + leaf(F, 2.0, .95, .1, 2.1, brown)
    b += stack(3.7, 4.6, 4.4, 6.2, "#6a6460", .6, .5) + [slab(3.68, 3.72, 4.58, 4.62, 6.2, 8.0, "#7a7f84")] + lit(L, [(3.2, 1.1, 2.9, 3.95, 2)], WHITE) + lit(R, [(3.2, 1.1, 2.9, 3.95, 2)], WHITE) + windows(B, 4, 12.0, 1.0, 2.9, 3.95, WHITE)
    b += [q for t, w, h, c in ((1.8, 3.0, 2.4, "#5d8040"), (4.6, 3.2, 2.7, "#8a9a4a"), (7.6, 3.4, 2.8, "#5d7a34"), (10.6, 3.0, 2.6, "#4f7034")) for q in clump(t, -4.2, w, h, c)]
    put("247016051", "Niski biały dom z brązowymi polami między oknami, ul. Dąbrowskiego", "a plain house under a flat sheet roof that looks out over an overgrown garden: a pale wall with small white windows set in fields of brown boards under a dark eave, a chimney with a tall aerial. Everything below the sills is hidden by the green and guessed, as are the sides and the back.",
        [22.9747529, 53.8488643], 12.0, 6.5, colors(pale, sheet, WHITE, "#a59f96", door=brown, chimney="#6a6460"), b, cap=[1, 11, 1, 5.5], seen="the upper part of the front")

    put = writer(street, "ulica Ludwika Waryńskiego", "look")
    grey, patch, green, dark, buff = "#a9a7a5", "#bab8b6", "#5f7264", "#3f4a44", "#c4a262"
    left_, right_ = [(0, 12.7), (5.5, 2.3), (6.4, 2.7), (7.2, .4), (13.0, .1), (14.2, 8.4), (9.6, 16.0)], [(13.0, .3), (22.8, 0), (25.6, 8.1), (22.5, 16.0), (16.7, 12.3), (16.3, 8.3), (14.0, 8.6)]
    grow = lambda ring, o: [(round(cx + (t - cx) * (1 + o), 2), round(cd + (d - cd) * (1 + o), 2)) for cx, cd in [(sum(q[0] for q in ring) / len(ring), sum(q[1] for q in ring) / len(ring))] for t, d in ring]  # noqa: E731
    b = [prism(left_, LOW, 3.9, grey), prism(grow(left_, .05), 3.9, 4.15, dark), prism(grow(left_, .046), 4.15, 4.2, green), prism(right_, LOW, 4.4, grey), tent(grow(right_, .06), [(18.6, 5.0), (20.6, 10.6)], 4.35, 6.4, green, under=dark)]
    A, C = ((7.2, .4), (13.0, .1)), ((13.0, .3), (22.8, 0))
    b += [on(A, .1, 5.7, 1.7, 3.85, patch, out=.02), on(A, 2.9, 3.2, 2.6, 2.9, "#4a4644", out=.05)] + lit(C, [(3.0, 1.4, 1.3, 2.3, 2), (7.2, 1.4, 1.3, 2.3, 2)], WHITE) + lit(((5.5, 2.3), (0, 12.7))[::-1], [(4.0, 1.2, 1.2, 2.3, 2), (8.0, 1.2, 1.2, 2.3, 2)], WHITE) + lit(((22.8, 0), (25.6, 8.1)), [(2.6, 1.2, 1.3, 2.4, 2), (6.0, 1.2, 1.3, 2.4, 2)], WHITE) + leaf(((14.2, 8.4), (9.6, 16.0)), 4.4, 1.0, .1, 2.2, "#4a4440") + lit(((22.5, 16.0), (16.7, 12.3)), [(3.4, 1.4, 1.3, 2.4, 2)], WHITE)
    b += stack(4.6, 8.0, 4.1, 5.2, buff, .8, .6, pattern="brick") + stack(12.0, 4.0, 4.1, 5.0, buff, .6, .5, pattern="brick") + stack(20.0, 8.0, 5.8, 7.2, buff, .7, .5, pattern="brick")
    b += [on(((-4.0, -13.0), (20.0, -13.4)), 0, 24.0, .05, 1.95, "#2f3a40", out=.03, near=-.03)] + [on(((-4.0, -13.0), (20.0, -13.4)), 0, 24.0, y, y + .03, "#222b30", out=.05, near=-.05) for y in [.25 + .24 * k for k in range(8)]]
    put("440236424", "Szary niski budynek z załamaną ścianą, ul. Waryńskiego", "a low angular building behind a tall fence of dark sheet: patched grey render without a window in the part that faces the street, a thin dark edge of the roof, low chimneys of yellow brick, one white window farther right. Roof and plan are from the survey; the wing on the right, the yard side and all other openings are guessed.",
        [23.0007332, 53.8381590], 25.6, 16.0, colors(grey, green, WHITE, "#9a9896", door="#4a4440", chimney=buff), b, cap=[8, 12, 4, 10], seen="the upper half of the street side")


def box_(t0, t1, d0, d1, y0, y1, color):
    return slab(t0, t1, d0, d1, y0, y1, color)


def last(street):
    """Ludowa 4, Wiejska 17, the white villa on Osiedle Polanica and the solar frame on Świerkowa."""
    put = writer(street, "ulica Ludowa", "2024-09")
    log, grey, tile, rib, dark = ("#7a3a36", "#6f3431", "#84423d", "#743734"), "#a3a19f", "#4a4c52", "#3e4046", "#3a3634"
    b = [box(0, 7.3, .3, 8.4, 2.7, "#743734"), body_([(0, LOW), (7.3, LOW), (7.3, 3.5), (3.65, 6.2), (0, 3.5)], 2.2, 8.4, grey)] + slope(-.5, 3.65, 1.7, 9.6, 3.2, 6.4, tile, rib, axis="t", over=(0, 0), step=.33) + slope(3.65, 7.8, 1.7, 9.6, 6.4, 3.2, tile, rib, axis="t", over=(0, 0), step=.33) + slope(-1.0, 8.0, -.5, 2.3, 2.65, 3.6, tile, rib, over=(0, 0), step=.33)
    F, G, L, R = wall(7.3, .3), wall(7.3, 2.2), ((0, 8.4), (0, .3)), ((7.3, .3), (7.3, 10.7))
    b += levels(F, 0, 7.3, .4, 2.6, log, wide=.16) + levels(L, 0, 8.1, .4, 2.6, log, wide=.16) + levels(R, 0, 10.4, .4, 2.6, log, wide=.16) + foot([F, L, R], .4, "#8a857c")
    b += lit(G, [(4.3, .95, 3.7, 4.6, 1)], WHITE, dark, .06) + lit(F, [(1.7, 1.2, 1.0, 2.2, 2), (5.6, 1.2, 1.0, 2.2, 2)], WHITE, dark, .06) + lit(R, [(3.0, 1.2, 1.0, 2.2, 2), (7.0, 1.2, 1.0, 2.2, 2)], WHITE, dark, .06) + lit(L, [(5.0, 1.2, 1.0, 2.2, 2)], WHITE, dark, .06) + [slab(-.95, 7.95, -.56, -.46, 2.5, 2.66, dark), slab(1.7, 3.7, 8.4, 10.7, LOW, 3.0, "#743734")]
    b += [q for t, d, h, c in ((.2, -1.6, 3.9, 0), (1.3, -1.7, 4.4, 1), (2.4, -1.6, 4.7, 1), (3.5, -1.5, 4.2, 0), (4.6, -1.7, 4.6, 0), (6.5, -1.6, 3.3, 0)) for q in cypress(t, d, 1.05, h, ("#5a4a3a", "#4f5a36", "#63503f") if c else ("#4a6f38", "#557c40", "#406230"))]
    b += [slab(t - .28, t + .28, -2.5, -1.95, 0, 1.55, "#a8a29a", pattern="brick") for t in (-1.4, .1, 3.6)] + lane((-1.1, -2.2), (7.4, -2.2), "iron", "#26282c", None, ("#a8a29a", .15), 1.35, 2.8)
    put("439594692", "Dom w czerwonych półbalach pod grafitową dachówką, ul. Ludowa 4", "a house with its gable to the lane: grey undercoat and one white window in the gable, a skirt of graphite tiles across the whole front, walls clad in dark red half logs beneath it; six slim thujas, two of them dying brown, and an iron fence between piers of grey stone. The thujas hide the windows of the ground floor, which are guessed with the sides and the back.",
        [22.9965757, 53.8395916], 7.3, 10.7, colors("#743734", tile, WHITE, "#8a857c", door=dark), b, cap=[1.4, 6, 3, 8], seen="the gable and the skirt of the roof")
    b = along(0, 10.0, 0, 5.0, 4.3, 5.5, 3.4, 1.4, grey, tile, rib, l=.4, r=.4, o=.4, step=.33) + levels(wall(10.0), 0, 10.0, .4, 2.6, log, wide=.16) + levels(left(5.0), 0, 5.0, .4, 2.6, log, wide=.16) + lit(left(5.0), [(2.5, 1.2, 1.0, 2.2, 2)], WHITE, dark, .06) + lit(back(10.0, 5.0), [(3.0, 1.2, 1.0, 2.2, 2), (7.0, 1.2, 1.0, 2.2, 2)], WHITE, dark, .06) + lit(wall(10.0), [(1.8, 1.2, 1.0, 2.2, 2)], WHITE, dark, .06) + panels(1.0, 8.6, 1.9, 4.8, 5.4, 3.75, 6, rows=2)
    put("439594814", "Tylne skrzydło domu w półbalach, ul. Ludowa 4", "the rear wing of the same house under the same graphite tiles with solar panels, known from the survey and the orthophoto; only a corner of its roof shows over the gate, so its walls and windows are guessed after the front.",
        [22.9965025, 53.8394701], 10.0, 5.0, colors(grey, tile, WHITE, "#8a857c", door=dark), b, cap=[1, 9, 1, 4], seen="a corner of the roof")

    put = writer(street, "ulica Wiejska", "look")
    clay, mortar, ring, tile, rib, brown = "#c97a5c", "#b0664b", "#9a968f", "#45474b", "#393b3f", "#5a3a2e"
    F, L, R, B = wall(9.1), left(9.8), side(9.1, 11.9), back(9.1, 11.9, 1.5)
    b = [box(0, 9.1, 0, 9.8, 3.9, clay), box(1.5, 9.1, 9.8, 11.9, 3.9, clay), tent([(-.7, -.7), (9.8, -.7), (9.8, 12.6), (-.7, 12.6)], [(4.5, 3.8), (4.5, 9.0)], 3.65, 7.4, tile, under="#5a3f34")]
    b += [body_([(3.1, 3.4), (7.0, 3.4), (7.0, 5.9), (5.05, 7.0), (3.1, 5.9)], -.02, 4.0, clay)] + slope(2.5, 5.05, -.8, 4.2, 5.45, 7.1, tile, rib, axis="t", over=(0, 0), step=.33) + slope(5.05, 7.6, -.8, 4.2, 7.1, 5.45, tile, rib, axis="t", over=(0, 0), step=.33)
    D = wall(3.9, -.02, 3.1)
    b += [q for w_, n in ((F, 9.1), (R, 11.9), (L, 9.8)) for q in blockwork(w_, 0, n, .3, 3.3, mortar, .24, .38)] + [on(w_, 0, n, 3.3, 3.62, ring, out=.03) for w_, n in ((F, 9.1), (R, 11.9), (L, 9.8), (B, 7.6))] + [on(D, 0, 3.9, 3.62, 4.0, ring, out=.035), on(D, 0, 3.9, 5.5, 5.72, ring, out=.035), on(D, 0, .3, 4.0, 5.5, "#dcd8cf", out=.03), on(D, 3.6, 3.9, 4.0, 5.5, "#dcd8cf", out=.03)]
    b += lit(F, [(3.1, 1.65, .9, 2.35, 2), (7.35, 1.75, .9, 2.35, 2)], brown) + lit(D, [(1.2, 1.15, 4.05, 5.35, 1), (2.85, 1.15, 4.05, 5.35, 1)], brown) + lit(R, [(8.0, 1.0, 1.0, 2.35, 2), (10.0, .9, 1.0, 2.35, 2)], brown) + lit(L, [(3.0, 1.4, .9, 2.35, 2), (7.0, 1.4, .9, 2.35, 2)], brown) + lit(B, [(4.0, 2.0, .2, 2.35, 3)], brown) + foot([F, L, R], .3, "#a5a19a") + pipes([(9.3, -.1)], 3.6, "#2f3234") + stack(4.0, 6.0, 6.8, 8.6, "#4a4c50", .7, .5)
    b += [on(((-2.4, -6.6), (13.6, -6.6)), 2.2 * k + .02, 2.2 * k + 2.17, .15, 1.85, ("#a9afb2", "#9ea4a7", "#b3b8ba")[k % 3], out=.03 + .02 * (k % 2), near=-.03) for k in range(7)] + [on(((-2.4, -6.6), (13.6, -6.6)), 0, 15.6, .1, .16, "#8a857c", out=.09, near=-.09)] + [on(((-2.4, -6.6), (13.6, -6.6)), .3 * k, .3 * k + .03, .15, 1.82, "#8b9194", out=.065) for k in range(52)]
    put("252113632", "Dom w budowie z czerwonych pustaków, ul. Wiejska 17", "a new house still in bare red hollow brick with grey concrete rings under a hipped roof of black tiles: brown windows, in the middle of the front a gabled dormer with two of them side by side, and before it a rough fence of old corrugated sheets on end. The left and back walls and the chimney are guessed. Its long low garage wing at the left has a model of its own.",
        [22.9683476, 53.8486147], 9.1, 12.1, colors(clay, tile, brown, "#a5a19a", chimney="#4a4c50"), b, cap=[1, 8, 1, 9], seen="the front and the right side")

    put = writer(street, "Osiedle Polanica", "look")
    white, shade, tile, rib, stone, dark = "#e6e6e8", "#c9cbd0", "#5a5f66", "#4c5158", ("#b08a68", "#a57d5c", "#bd9a78", "#997352"), "#33363b"
    b = [box(2.7, 13.5, 6.4, 17.8, 5.9, white), box(6.5, 13.5, 2.9, 6.6, 5.2, white), box(13.5, 17.0, .2, 13.6, 3.2, white), box(0, 2.8, 8.4, 13.0, 3.6, white), box(2.7, 6.6, 3.3, 6.5, 3.4, white)]
    b += [tent([(2.1, 5.8), (14.1, 5.8), (14.1, 18.4), (2.1, 18.4)], [(6.4, 11.6), (9.8, 11.6)], 5.75, 8.6, tile), tent([(6.0, 2.3), (14.0, 2.3), (14.0, 9.0), (6.0, 9.0)], [(10.0, 5.6), (10.0, 9.0)], 5.05, 8.2, tile)] + slope(13.4, 17.4, -.2, 14.0, 4.4, 3.1, tile, rib, axis="t", over=(0, 0)) + slope(-.4, 2.9, 7.9, 13.4, 3.5, 4.6, tile, rib, axis="t", over=(0, 0)) + slope(2.4, 6.7, 2.8, 6.6, 3.3, 4.6, tile, rib, over=(0, 0))
    F, E_, G, Q = wall(7.0, 2.9, 6.5), ((2.7, 17.8), (2.7, 6.4)), wall(3.5, .2, 13.5), ((0, 13.0), (0, 8.4))
    b += [z for w_, n in ((F, 7.0), (G, 3.5), (Q, 4.6), (E_, 4.8), (wall(3.8, 3.3, 2.7), 3.8)) for z in levels(w_, .05, n - .05, 1.5, 2.9, stone, wide=.14, out=.03, gap=.012)] + [on(w_, 0, n, 2.9, 3.0, dark, out=.06) for w_, n in ((F, 7.0), (G, 3.5), (Q, 4.6))]
    b += lit(F, [(1.5, 1.3, 1.0, 2.7, 2), (5.0, 1.3, 1.0, 2.7, 2)], dark) + [on(F, 3.6, 6.9, 3.9, 5.0, "#3f4a52", out=.05)] + [on(F, 3.6 + .82 * k, 3.65 + .82 * k, 3.9, 5.0, dark, out=.07) for k in range(5)] + lit(E_, [(3.0, 1.3, 4.1, 5.3, 2), (8.0, 1.3, 4.1, 5.3, 2), (2.4, 1.2, 1.0, 2.7, 2)], dark) + lit(Q, [(1.2, .8, .9, 2.7, 1), (2.4, .8, .9, 2.7, 1), (3.6, .8, .9, 2.7, 1)], dark) + lit(G, [(1.75, 1.6, .9, 2.7, 2)], dark) + leaf(wall(3.8, 3.3, 2.7), 2.0, 1.1, .1, 2.4, dark)
    b += [face(wall(3.8, 3.3, 2.7), [(.1, 3.3), (3.7, 3.3), (1.9, 4.7)], white, out=.05, near=-1.5)] + lit(((17.0, .2), (17.0, 13.6)), [(3.0, 1.3, .9, 2.5, 2), (8.5, 1.3, .9, 2.5, 2)], dark) + lit(back(13.5, 17.8, 2.7), [(s, 1.4, y, y + 1.5, 2) for s in (2.4, 5.4, 8.4) for y in (.9, 4.0)], dark) + stack(8.0, 12.0, 7.8, 9.4, "#d9d9da", .8, .6)
    b += [on(((-9.0, -4.0), (8.0, -8.6)), .24 * k, .24 * k + .17, .02, 1.75 + .2 * (k * 7 % 5) / 4, ("#a59a8a", "#968b7c", "#b3a897", "#8a8072")[k * 5 % 4], out=.03 + .02 * (k % 2), near=-.02) for k in range(73)] + [on(((-9.0, -4.0), (8.0, -8.6)), 0, 17.6, y, y + .1, "#8a7f70", out=-.02, near=-.1) for y in (.5, 1.4)]
    put("245272549", "Biała willa z pasami piaskowca, Osiedle Polanica 2", "a spreading white villa under hipped roofs of grey tiles: bands of sandstone slabs run round the ground floor between dark windows, a strip of dark glass turns the corner upstairs, a little pointed gable marks the entrance; before it a fence of rough split boards of uneven height. A tree hides the middle; the right end, the far sides and the back are guessed, the roofs follow the survey.",
        [23.0063710, 53.8596665], 17.0, 17.9, colors(white, tile, dark, "#a9a59d", door=dark, chimney="#d9d9da"), b, cap=[4, 12, 8, 16], seen="two sides through the trees")

    put = writer(street, "ulica Świerkowa", "2024-08")
    timber, navy, grid_ = "#8d5f48", "#3a4356", "#8f9aa8"
    b = [slab(t - .09, t + .09, d - .09, d + .09, 0, y, timber) for d, y in ((.3, 2.25), (5.7, 4.0)) for t in (.3, 2.95, 5.6, 8.2)] + [slab(0, 8.5, d - .07, d + .07, y, y + .2, timber) for d, y in ((.3, 2.2), (5.7, 3.95))] + slope(-.1, 8.6, -.1, 6.1, 2.42, 4.3, navy, over=(0, 0), thick=.1)
    b += slope(-.12, 8.62, -.14, -.04, 2.3, 2.34, timber, over=(0, 0), thick=.2) + [q for k in range(1, 8) for q in slope(1.075 * k - .02, 1.075 * k + .02, -.1, 6.1, 2.54, 4.42, grid_, over=(0, 0), thick=.015)] + [q for y in (.33, .66) for q in slope(-.08, 8.58, 6.1 * y - .02, 6.1 * y + .02, 2.54 + 1.88 * y, 2.555 + 1.88 * y, grid_, over=(0, 0), thick=.015)]
    put("gugik-765194-672962", "Drewniana wiata z panelami słonecznymi, ul. Świerkowa 17", "an open frame of brown timber whose whole slanting roof is one field of dark solar panels, seen over the hedge; the posts are guessed.",
        [23.0337918, 53.8533634], 8.5, 6.0, colors(timber, navy, WHITE, "#a59f96"), b, cap=[3.5, 5, 2.5, 3.5], seen="the roof")


def backyards(street):
    """Yard buildings seen past a gate: Zacisze, Kościuszki, Kwaśna, Żeglarska, and the eight-sided pavilion on Wypusty."""
    put = writer(street, "ulica Zacisze", "look")
    white, tile, rib, brown = "#ecebe9", "#55575b", "#484a4e", "#4a322a"
    F, L, R, B = wall(12.3), left(6.3), side(12.3, 6.3), back(12.3, 6.3)
    b = [across(0, 12.3, [(0, LOW), (6.3, LOW), (6.3, 5.3), (1.3, 6.3), (0, 3.75)], white)] + slope(-.3, 12.6, -.35, 1.3, 3.55, 6.4, tile, rib, over=(0, 0), step=.32) + slope(-.3, 12.6, 1.3, 6.6, 6.4, 5.3, tile, rib, over=(0, 0), step=.32)
    b += [slab(a, z, -.4, 1.4, 3.5, 5.95, white) for a, z in ((2.35, 5.35), (6.05, 9.45))] + [slab(a - .15, z + .15, -.6, 1.6, 5.95, 6.08, tile) for a, z in ((2.35, 5.35), (6.05, 9.45))] + lit(wall(12.3, -.4), [(3.9, 2.4, 3.95, 5.4, 3), (7.5, 2.4, 3.95, 5.4, 3)], brown)
    b += garage(F, 3.85, 2.3, 2.2, brown, "#3a2721", n=8) + garage(F, 7.5, 2.4, 2.2, brown, "#3a2721", n=8) + leaf(F, 10.45, .9, .05, 2.2, brown) + pipes([(5.7, -.1), (12.2, -.1)], 3.6, "#4a4c50") + [slab(-.3, 12.6, -.42, -.34, 3.45, 3.6, "#4a4c50")]
    b += [on(F, .5 + .28 * k, .53 + .28 * k, .1, 2.3, brown, out=.08) for k in range(5)] + [dict(slab(t - .45, t + .45, -.35, .15, y, y + 1.1, c), shape="bush", top="#5d8040") for t, y, c in ((.8, 0, "#4a6a34"), (1.2, .8, "#557840"), (.7, 1.6, "#4a6a34"), (1.3, 2.3, "#557840"), (.8, 2.8, "#4a6a34"))]
    b += lit(L, [(3.0, 1.1, 1.2, 2.3, 2)], brown) + lit(B, [(3.0, 1.2, 3.6, 4.7, 2), (6.2, 1.2, 3.6, 4.7, 2), (9.4, 1.2, 3.6, 4.7, 2)], brown)
    put("439594916", "Garaże z pokojami w mansardzie, ul. Zacisze", "a white double garage at the end of a gravelled drive: two brown sectional doors and a narrow one, over them a steep band of grey tiles broken by two flat-topped dormers with broad brown windows, a climber on a trellis at the left end. The end wall and the back are guessed.",
        [22.9923721, 53.8489074], 12.3, 6.4, colors(white, tile, brown, "#a59f96", door=brown), b, cap=[1, 11, 1.5, 5.5])

    put = writer(street, "ulica Tadeusza Kościuszki", "look")
    grey, stain, red, pink = "#8f8c8a", "#827f7d", "#a5483f", "#e0cfc8"
    b = [face(((9.9, 7.0), (19.9, 7.5)), [(0, LOW), (8.6, LOW), (8.6, 4.9), (0, 4.9)], grey, out=0, near=-7.2), box(6.0, 9.9, 6.5, 14.8, 3.0, "#a59a90"), box(.2, 8.6, 1.6, 6.2, 2.9, pink), box(4.3, 8.5, .1, 1.7, 2.6, pink)]
    W = ((9.9, 7.0), (19.9, 7.5))
    b += [on(W, 0, 8.6, 4.75, 4.95, "#5a5856", out=.08), on(W, 0, 8.6, 0, .5, stain, out=.02), on(W, 3.6, 5.2, .5, 3.0, "#959290", out=.02), on(W, 6.4, 8.6, 2.2, 4.4, stain, out=.018)]
    b += [prism([(9.7, 6.8), (18.7, 7.2), (18.7, 14.8), (9.7, 14.8)], 4.9, 5.02, "#a9b4ba")] + slope(5.8, 9.9, 6.4, 15.0, 3.2, 3.0, "#8a5a4a", over=(0, 0)) + slope(-.1, 8.9, 1.3, 6.6, 2.8, 4.3, red, "#8f3d35", over=(0, 0), step=.35) + slope(4.1, 8.8, -.2, 1.4, 2.4, 2.85, red, "#8f3d35", over=(0, 0), step=.35)
    b += stack(8.2, 4.8, 3.6, 5.4, "#8a4a3c", .45, .45) + lit(wall(4.2, .1, 4.3), [(2.1, 1.3, 1.0, 2.0, 2)], WHITE) + leaf(wall(4.0, 1.6, .2), 2.4, .95, .1, 2.0, "#6a4a3c") + lit(back(9.9, 14.8, 6.0), [(2.0, 1.0, 1.2, 2.1, 2)], WHITE) + garage(back(18.5, 14.7, 9.9), 4.2, 2.8, 2.6, "#6d6f72", "#5a5c5f")
    put("440236408", "Szara ślepa ściana na końcu placu, ul. Kościuszki", "yard buildings behind the car yard: one tall grey rendered wall without an opening, patched and stained, as the picture shows, and to its left a low pale pink part under red sheet with a thin chimney. The cars and the signs are left out; the openings of the low part, the far side and the back are guessed.",
        [22.9750713, 53.8454536], 18.5, 14.8, colors(grey, "#a9b4ba", WHITE, stain, door="#6d6f72", chimney="#8a4a3c"), b, cap=[11, 18, 8.5, 14], seen="the grey wall and the red roof")

    put = writer(street, "ulica Kwaśna", "look")
    tones, zinc = ("#6d6660", "#7a736c", "#5f5953", "#857d75"), "#b5babd"
    F, L, R, B = wall(9.9), left(8.1), side(9.9, 8.1), back(9.9, 8.1)
    b = [across(0, 9.9, [(0, LOW), (8.1, LOW), (8.1, 4.35), (0, 2.75)], "#5f5953")] + slope(-.2, 10.1, -.35, 8.4, 2.7, 4.45, zinc, "#9a6a50", over=(0, 0), step=1.0) + planks(F, 0, 9.9, .05, 2.7, tones, wide=.22) + planks(L, 0, 8.1, .05, (4.2, 2.6), tones, wide=.22) + planks(R, 0, 8.1, .05, (2.6, 4.2), tones, wide=.22) + [slab(-.2, 10.1, -.45, -.33, 2.58, 2.7, "#a5aaad")]
    b += [dict(rect_m=[round(t - w, 2), round(t + w, 2), -.5, .12], from_m=round(y, 2), to_m=round(y + h, 2), shape="bush", color=("#5d8a34", "#6a963c", "#527c2e")[k % 3], top="#74a044", pattern="leaf") for k in range(34) for t, y, w, h in [(.2 + (k * 37 % 97) / 10.0, max(0, (k * 23 % 40) / 20.0 - .1), .62, .95)]]
    b += plankdoor(B, 5.0, 2.4, .1, 2.6, tones, leaves=2)
    put("1135268102", "Szopa z desek w dzikiej winorośli, ul. Kwaśna", "a big shed of grey upright boards right by the street under one slope of old sheet, almost lost in wild vine that climbs to the gutter. The gate on the far side is guessed.",
        [22.9722269, 53.8439548], 9.9, 8.1, colors("#6d6660", zinc, WHITE, "#5f5953", door="#5f5953"), b, cap=[1, 9, 1, 7], seen="the street side")

    put = writer(street, "ulica Żeglarska", "look")
    drab, block, joint, sheet, brown = "#a8a49e", "#8d8a88", "#6f6c6a", "#b5b9bb", "#4f3630"
    F = wall(8.0, 0, 22.1)
    b = [body_([(22.1, LOW), (30.2, LOW), (30.2, 4.2), (22.1, 4.75)], 0, 18.3, drab), face(((0, 9.1), (15.6, 7.9)), [(.1, LOW), (15.5, LOW), (15.5, 3.4), (9.6, 4.4), (.1, 3.9)], block, out=0, near=-6.0), box(15.3, 22.1, 7.8, 13.6, 3.6, "#8a7a70"), box(15.3, 18.3, 1.3, 7.8, 3.0, block)]
    b += slope(21.9, 30.4, -.15, 18.5, 4.75, 4.2, "#6d5f56", axis="t", over=(0, 0), thick=.14) + slope(-.2, 9.6, 8.0, 15.4, 3.9, 4.5, "#4a4d52", over=(0, 0), step=.5) + slope(9.6, 15.6, 7.6, 14.4, 3.4, 3.9, sheet, over=(0, 0), step=.5) + slope(15.2, 22.0, 7.6, 13.8, 3.7, 4.3, "#6a4a42", over=(0, 0)) + slope(15.1, 18.5, 1.0, 7.7, 2.9, 3.3, "#6a4a42", over=(0, 0))
    b += blockwork(((15.3, 1.3), (18.3, 1.3)), 0, 3.0, .1, 2.9, joint, .25, .5) + blockwork(((0, 9.1), (15.6, 7.9)), 0, 15.6, .1, 3.3, joint, .25, .5)
    b += lit(F, [(1.0, .85, 1.55, 2.85, 2), (6.3, 1.3, .9, 2.8, 4)], "#5a453c") + [on(F, 1.3, 2.0, 3.1, 4.4, WHITE, out=.05), on(F, 1.38, 1.92, 3.18, 4.32, "#7d8488", out=.07)] + plankdoor(F, 3.05, 2.9, .1, 2.9, (brown, "#5a3e36", "#46302a"), leaves=2)
    b += lit(((30.2, 0), (30.2, 18.3)), [(s, 1.3, 1.6, 2.7, 2) for s in (3.0, 7.5, 12.0, 16.0)], WHITE) + garage(((0, 9.1), (15.6, 7.9)), 4.0, 2.6, 2.4, "#6a5a50", "#574a42") + lit(back(30.2, 18.3, 22.8), [(3.7, 1.3, 1.6, 2.7, 2)], WHITE) + lit(back(22.0, 14.0, 9.6), [(6.0, 1.0, 1.3, 2.1, 2)], WHITE) + [slab(20.4 + .5 * k, 20.95 + .5 * k, -1.8 - .5 * (k % 2), -1.3 - .5 * (k % 2), 0, .4 + .15 * (k % 3), "#a59e95") for k in range(4)]
    put("440236352", "Warsztat z brązowymi wrotami na końcu podjazdu, ul. Żeglarska", "a grey workshop at the end of a drive under one slope: a pair of dark brown gates, a barred window on each side and a small white hatch under the roof; to its left lower sheds of bare grey blocks. The sheds behind, known from the survey, and all the far sides are guessed.",
        [22.9715329, 53.8533666], 30.2, 18.3, colors(drab, "#6d5f56", WHITE, block, door=brown), b, cap=[23, 29, 1, 17], seen="the front of the workshop")

    put = writer(street, "ulica Wypusty", "look")
    grey, blue, band, lid = "#a5a7ad", "#8f9298", "#d3d5d8", "#8a7f7a"
    ring = [(3.1, 0), (7.4, 0), (10.4, 3.1), (10.3, 7.4), (7.4, 10.3), (2.9, 10.2), (0, 7.2), (0, 2.9)]
    b = [prism(ring, LOW, 3.3, grey), prism([(5.2 + (t - 5.2) * 1.05, 5.15 + (d - 5.15) * 1.05) for t, d in ring], 3.3, 3.62, band), prism([(5.2 + (t - 5.2) * 1.0, 5.15 + (d - 5.15) * 1.0) for t, d in ring], 3.62, 3.68, lid)]
    walls = list(zip(ring, ring[1:] + ring[:1]))
    b += [on(q, 0, 4.2, 0, .3, blue, out=.03) for q in walls] + leaf(walls[0], 2.85, 1.05, .1, 2.5, "#46525a", WHITE, ((.1, .9, .34, .95),)) + lit(walls[7], [(2.6, 1.1, 1.1, 2.5, 2)], WHITE) + lit(walls[1], [(2.1, 1.1, 1.1, 2.5, 2)], WHITE) + [z for k in (2, 3, 4, 5, 6) for z in lit(walls[k], [(2.1, 1.1, 1.1, 2.5, 2)], WHITE)]
    b += spruce(1.4, -2.8, 3.4, 8.5, "#5f7f74") + spruce(11.8, -3.4, 3.8, 9.0, "#557568") + [q for k in range(6) for q in clump(-1.0 + 1.9 * k, -6.4, 2.0, 1.3, ("#6d2f3f", "#7a3a48", "#4a6a34")[k % 3], "#5d8040")]
    put("440050128", "Ośmiokątny pawilon w świerkach, ul. Wypusty 64", "a low eight-sided pavilion of smooth grey render behind two old spruces and a row of red barberries: a white glazed door, a white window, a pale edge round the flat roof. The eight sides and the lid are on the orthophoto; the windows of the far sides are guessed.",
        [22.9806017, 53.8306596], 10.4, 10.3, colors(grey, lid, WHITE, blue, door="#46525a"), b, cap=[3.5, 7, 3, 7], seen="the side with the door")


def main_street(street):
    """The long wing with the rounded entrance on Wojska Polskiego, and the second workers' house of the sawmill on Robotnicza."""
    put = writer(street, "ulica Wojska Polskiego", "look")
    cream, pale, tile, rib, stone, brick, clear_ = "#ddd0a0", "#d8d2ab", "#4a4c50", "#3e4044", "#a3a19d", "#5a4540", "#8b979d"
    F, L = wall(14.0), left(26.6)
    b = [box(0, 11.1, 5.6, 26.6, 5.9, pale), box(4.6, 11.1, 20.2, 26.6, 5.9, pale), box(11.0, 14.0, 20.2, 26.6, 5.9, pale), box(0, 4.6, 5.0, 5.7, 5.9, pale)]
    b += [body_([(0, 5.85), (11.1, 5.85), (5.2, 6.95)], 5.62, 26.58, pale)] + slope(-.35, 5.2, 5.3, 26.9, 5.8, 7.05, tile, rib, axis="t", over=(0, 0), step=.35) + slope(5.2, 11.5, 5.3, 26.9, 7.05, 5.8, tile, rib, axis="t", over=(0, 0), step=.35) + slope(11.0, 14.3, 20.0, 26.8, 6.0, 6.6, tile, rib, over=(0, 0))
    ring = [(.05, 5.6), (.05, 3.9), (.35, 2.9), (1.1, 2.25), (2.2, 1.95), (3.4, 1.9), (4.6, 1.9), (4.6, 5.6)]
    grow = lambda o: [(.05 - o, 5.6), (.05 - o, 3.9), (.35 - o * .8, 2.9 - o * .5), (1.1 - o * .4, 2.25 - o), (2.2, 1.95 - o), (3.4, 1.9 - o), (4.6, 1.9 - o), (4.6, 5.6)]  # noqa: E731
    b += [prism([(.6, 5.6), (.6, 4.0), (1.4, 3.2), (4.6, 2.9), (4.6, 5.6)], LOW, 3.2, brick, pattern="brick"), prism([(.5, 5.6), (.5, 4.0), (1.4, 3.0), (4.6, 2.6), (4.6, 5.6)], 3.2, 5.5, pale), prism(ring, 3.15, 3.5, stone), prism(grow(.12), 5.5, 5.9, stone), prism(ring, LOW, .3, "#8a5a50"), prism(grow(.3), LOW, .15, "#8a5a50")]
    b += [slab(t - .17, t + .17, d - .17, d + .17, .3, 5.5, stone) for t, d in ((.3, 3.5), (4.4, 2.1))]
    edge_ = ring[1:7]
    b += [on((p_, q_), 0, ((q_[0] - p_[0]) ** 2 + (q_[1] - p_[1]) ** 2) ** .5, y, y + .07, "#d9dbdc", out=.04, near=-.04) for p_, q_ in zip(edge_, edge_[1:]) for y in (3.85, 4.3, 4.75, 5.2)]
    D = ((1.4, 3.2), (4.6, 2.9))
    U = ((1.4, 3.0), (4.6, 2.6))
    b += [on(D, s, s + 1.0, .3, 2.5, WHITE, out=.06) for s in (.25, 1.95)] + [on(D, s + .1, s + .9, y0, y1, clear_, out=.08) for s in (.25, 1.95) for y0, y1 in ((.5, 1.3), (1.4, 2.4))] + [on(D, 1.25, 1.95, .3, 2.5, "#46525a", out=.05)] + [on(U, .2, 2.0, 3.7, 4.95, "#6f7d84", out=.05), on(U, 1.08, 1.12, 3.7, 4.95, "#4a4c50", out=.07)] + [face(D, [(0, 2.6), (3.2, 2.6), (3.2, 2.75), (2.4, 3.0), (1.6, 3.08), (.8, 3.0), (0, 2.75)], "#6a524b", out=.07)]
    b += [on(L, 26.6 - d - .32, 26.6 - d, y0, y1, "#46525a", out=.04) for d in (10.2, 11.0, 11.8, 12.6, 14.6, 15.4, 16.2, 17.0, 19.0, 19.8, 20.6, 21.4) for y0, y1 in ((1.8, 2.75), (3.3, 5.0))] + [on(L, 0, 21.0, 2.95, 3.12, "#e9e6d2", out=.03), on(L, 0, 21.0, 0, .55, "#7a4a44", out=.03)] + pipes([(-.08, 5.75)], 5.8, "#33363a", .12)
    b += lit(((11.1, 5.6), (11.1, 20.2)), [(s, 1.2, y, y + 1.3, 2) for s in (3.0, 7.0, 11.0) for y in (1.0, 3.7)], WHITE) + lit(back(14.0, 26.6), [(s, 1.2, 3.7, 5.0, 2) for s in (2.5, 6.5, 10.5)], WHITE) + garage(back(14.0, 26.6), 4.0, 3.0, 2.8, "#8b8f93", "#75797d")
    put("245866532", "Długie skrzydło sklepu z zaokrąglonym wejściem, ul. Wojska Polskiego 30A", "a long two-storey shop wing behind the street house: cream render, along the drive two rows of tall slit windows over a wine-red foot, and at the inner corner a rounded bay with four white rails on grey posts over a brown brick entrance with glass doors. Signs and posters are left out. The far side and the back are guessed.",
        [22.9759057, 53.8409239], 14.0, 26.6, colors(cream, tile, WHITE, "#7a4a44", door="#46525a"), b, cap=[1, 10, 7, 25], seen="the entrance and the side along the drive")

    put = writer(street, "ulica Robotnicza", "2024-08")
    tones, white, brown, roof, rib, brick = ("#40332e", "#4a3b35", "#392d29", "#52433c"), "#eeece6", "#a8683c", "#8d8d88", "#7b7b76", "#8a5a48"
    F, L, R, B = wall(26.5), left(7.2), side(26.5, 7.2), back(26.5, 7.2)
    b = along(0, 26.5, 0, 7.2, 3.75, 7.15, 3.95, 3.7, "#40332e", roof, rib, l=0, r=.35, o=.5, step=.45)
    b += levels(F, 0, 26.5, .45, 3.45, tones, wide=.17) + levels(R, 0, 7.2, .45, 3.6, tones, wide=.17) + planks(R, .2, 3.6, 3.6, (3.7, 6.7), tones, wide=.2) + planks(R, 3.7, 7.0, 3.6, (6.7, 3.75), tones, wide=.2) + levels(B, 0, 26.5, .45, 3.6, tones, wide=.2) + foot([F, R, B], .45, "#8f8a82")
    for s, c, w in ((3.6, white, 1.5), (7.8, white, 1.5), (11.45, white, 1.55), (15.45, white, 1.55), (19.5, brown, 1.5), (23.5, "#6a5a50", 1.25)):
        b += lit(F, [(s, w, 1.35, 2.65, 2)], white if c == white else "#8a7a6c", c, .15, .06) + [on(F, s - w / 2 - .22, s + w / 2 + .22, 2.8, 2.88, c, out=.11), on(F, s - w / 2 - .2, s + w / 2 + .2, 1.12, 1.19, c, out=.12)]
    for s in (8.6, 17.4):                                       # hatches like eyes in the roof, their fronts nailed of three-cornered boards
        G = ((s - 1.1, 1.35), (s + 1.1, 1.35))
        b += [face(G, [(0, 4.9), (2.2, 4.9), (1.1, 5.75)], "#b08a62", out=0, near=-.5), face(G, [(.55, 4.98), (1.65, 4.98), (1.1, 5.42)], "#3a322e", out=.03)] + slope(s - 1.35, s, 1.05, 3.2, 4.72, 5.86, roof, axis="t", over=(0, 0), thick=.05) + slope(s, s + 1.35, 1.05, 3.2, 5.86, 4.72, roof, axis="t", over=(0, 0), thick=.05)
    b += [q for t in (5.8, 13.6, 21.4) for q in stack(t, 4.0, 6.7, 8.1, brick, 1.2, .6, pattern="brick")] + [slab(t, t + .04, 4.2, 4.24, 8.1, 10.2, "#7a7f84") for t in (5.9, 21.6)] + dish(9.7, .3, 2.7, .38) + pipes([(21.6, -.1)], 3.6, "#a5a8a8") + [on(F, 17.1, 17.5, 1.7, 2.1, "#8a8d90", out=.09)]
    b += plankdoor(B, 6.0, .95, .1, 2.1, ("#6a4a3a", "#5d4032")) + plankdoor(B, 20.0, .95, .1, 2.1, ("#6a4a3a", "#5d4032")) + lit(B, [(s, 1.3, 1.3, 2.6, 2) for s in (2.5, 10.0, 16.0, 24.0)], white, white, .12) + lit(R, [(3.6, .8, 4.3, 5.3, 2)], white, white, .1)
    b += net((-.2, -3.4), (26.5, -3.4), "#3f5a48", high=1.2) + [q for k in range(13) for q in clump(1.2 + 2.0 * k, -2.7, 1.7, .7 + .2 * (k * 5 % 4), ("#5d8040", "#6d8a48", "#4a6a34")[k % 3], "#7d9a55")]
    put("440039755", "Drugi dom robotników tartaku, ul. Robotnicza", "the twin of the workers' house at number 1, in one line with it: a long low house of level boards tarred almost black, broad windows in white frames, one in bright brown, under old grey corrugated sheets with two three-cornered hatches like eyes and squat brick chimneys. Young trees hide the left end; its window, the gable and the back are guessed.",
        [23.0275586, 53.8541977], 26.5, 7.2, colors("#40332e", roof, white, "#8f8a82", door="#6a4a3a", chimney=brick), b, cap=[1, 25, 1, 6], seen="the front but for its left end")


PARTS = (centre, edge, works, lake, houses, small, timber, yards, last, backyards, main_street)
