"""Buildings that streets see over some twenty to thirty degrees, and the well visible small ones near the centre, read off Street View (round thirty-eight).
Houses, garages, barns and yard buildings of Sasankowa, Obrońców Westerplatte, Nad Nettą, Kasztanowa, Partyzantów, Widłakowa, Wiśniowa,
Zakole, Zielona, Kilińskiego, Malinowa, Kręta, Młyńska, Weterynaryjna, Ziemiańska, Łazienna and some thirty streets beside them. Eaves, ridges
and slopes from the GUGiK surface model, places along the walls read off the panoramas. What no picture shows is guessed and says so."""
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
from schematy35 import back, deck
from schematy36 import along, gable
from schematy37 import panels, windows

for _k, _v in (("2012-07", "July 2012"), ("2013-05", "May 2013"), ("2017-09", "September 2017"), ("2019-06", "June 2019"), ("2023-10", "October 2023"), ("2026-05", "May 2026")):
    MONTHS.setdefault(_k, _v)
DATES = {
    "gugik-761556-670787": (1995, 2010, "garage of logs"),
    "1107489836": (1985, 2000, "timber inn by the road"),
    "896795288": (1980, 2000, "cabin at the edge of the forest"),
    "1135268017": (2010, 2020, "office of a car dealer"),
    "439564803": (1968, 1982, "two-storey cube house"),
    "439594674": (1970, 1990, "workshop and house in a yard"),
    "1107489904": (2015, 2022, "modern house"),
    "440236546": (1950, 1975, "row of stores"),
    "440039858": (1950, 1975, "log workshop with a newer lean-to"),
    "562035070": (1975, 2000, "timber house in the forest"),
    "246795851": (1985, 1998, "house with a cross gable"),
    "440237557": (1970, 1990, "garages"),
    "237779783": (1985, 2000, "house in level siding"),
    "bdot-548c1c05-48c1-4e01-926d-763731c9a270": (1990, 2005, "garage with a terrace"),
    "908041292": (1975, 1992, "house among blocks of flats"),
    "1106006086": (2020, 2024, "new wing"),
    "978800806": (2000, 2012, "house under two hipped roofs"),
    "gugik-762943-671164": (1990, 2012, "yard shelter"),
    "245948036": (1965, 1985, "house with a terrace on a flat part"),
    "629977946": (2005, 2016, "garden house with a garage"),
    "896718698": (1980, 1998, "steep-roofed cabin"),
    "439564765": (1975, 1990, "three-storey cube, renovated later"),
    "440236315": (1985, 2005, "yard building of blocks"),
    "439610081": (1950, 1980, "open shed in decay"),
    "996654570": (2005, 2020, "shelter beside the hospital"),
    "439600703": (1965, 1985, "garages"),
    "440049689": (1950, 1980, "yard buildings grown together"),
    "1314900513": (2005, 2018, "steep-roofed house"),
    "439564676": (1975, 1995, "garage and workshop"),
    "405416257": (1985, 2005, "garages"),
    "440050065": (2006, 2012, "large house, front half"),
    "440050062": (2006, 2012, "large house, rear half"),
    "gugik-760513-672021": (1995, 2015, "garage of boards"),
    "440049841": (1975, 1992, "unrendered block house"),
    "439610333": (1980, 2000, "unfinished house and garages"),
    "440042745": (1935, 1965, "timber barn"),
    "440236303": (1980, 2000, "garages and workshop"),
    "1106006198": (1975, 1990, "garages"),
    "1106006088": (1995, 2010, "timber pavilion"),
    "1106006124": (1980, 2000, "long store"),
    "1107489758": (1970, 1990, "yard building of blocks"),
    "bdot-dfa18e9e-95e0-4438-91b8-3d61d44dc0f7": (2008, 2022, "garage of blocks"),
    "1106006233": (1970, 1990, "garage"),
    "1106005726": (1925, 1955, "old timber house"),
    "1106005702": (2000, 2015, "workshop"),
    "1106006110": (1935, 1960, "timber barn, restored later"),
    "978800785": (2000, 2012, "garages"),
    "978800808": (1925, 1960, "timber barn"),
    "1106005691": (1985, 2005, "garage of boards"),
    "1107489446": (1995, 2010, "garage"),
    "245272624": (1975, 1995, "row of sheet garages"),
    "466540908": (1975, 1995, "barn on a rendered base"),
    "1107489451": (1960, 1985, "farm building in two lengths"),
    "1106005723": (1970, 1990, "narrow yard building"),
    "1106005745": (1970, 1990, "small yard building"),
    "gugik-761740-671050": (1995, 2015, "small gabled shop"),
    "gugik-761706-671027": (1975, 1990, "transformer house"),
    "gugik-761905-670409": (1980, 2000, "transformer house"),
    "gugik-761455-672109": (1970, 1990, "garage"),
    "gugik-761167-671621": (1970, 1990, "transformer house"),
    "gugik-761790-671769": (1995, 2015, "stall"),
    "gugik-763054-671615": (1955, 1980, "garage of boards"),
    "gugik-762135-672147": (1985, 2005, "kiosk"),
    "bdot-190004c2-4303-47f1-a59d-45bedabb0faf": (1950, 1975, "yard building"),
    "gugik-762839-671342": (1950, 1975, "yard house"),
    "gugik-761476-671821": (1985, 2005, "sheet store"),
    "gugik-760849-672396": (1985, 2010, "garden shed"),
    "gugik-762501-672325": (2000, 2018, "car shelter"),
    "gugik-760941-670752": (2000, 2018, "thatched pavilion"),
    "1106005674": (1980, 2000, "long two-storey house, renovated"),
    "1104997282": (1935, 1965, "timber barn"),
    "1107489311": (1965, 1985, "block-built farm building"),
    "1223695439": (1970, 1990, "double garage"),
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
        if way == "440050062":                                                # the rear half stands on the ground of the front one, so that their roof is one
            e["ground_anchor"] = dict(location=[22.953012, 53.8491348], offset_m=0)
        if not way.isdigit():                                             # from the register or the survey, not from OpenStreetMap
            e["target"] = f"building-{way}"
    return out


def bagienna(street):
    """The log garage on Bagienna, the timber inn on Białostocka, a cabin at Sajenek and the car dealer on Guzia."""
    put = writer(street, "ulica Bagienna", "2012-07")
    logs, tar, green, leafs, wood = ("#3f342d", "#4a3d34", "#382e28"), "#2e2a28", "#6f8a78", "#4a3a30", ("#a5845c", "#8a6a46", "#bd9a6c")
    F, L, R, B = wall(6.7), left(7.4), ((6.7, 0), (6.7, 3.3)), back(8.7, 7.4)
    b = [body([(0, LOW), (6.7, LOW), (6.7, 2.6), (0, 3.45)], 0, 3.4, "#42362e"), body([(0, LOW), (8.7, LOW), (8.7, 2.65), (0, 3.5)], 3.4, 7.4, "#42362e")]
    b += slope(-.35, 7.2, -.45, 3.4, 3.5, 2.55, tar, axis="t", over=(0, 0), thick=.16) + slope(-.35, 9.0, 3.4, 7.7, 3.5, 2.6, tar, axis="t", over=(0, 0), thick=.16)
    b += levels(F, 0, 6.7, .05, 2.5, logs, wide=.2) + [on(F, .6, 2.85, .05, 2.3, green, out=.07)] + [on(F, .7, 2.75, .05, 2.2, leafs, out=.1)] + joints(F, .7, 2.75, [.45, .9, 1.35, 1.8], "#3b2d25", .115, .02)
    b += [slab(3.3 + .36 * k, 3.64 + .36 * k, -.42, -.02, .05 + .34 * j, .36 + .34 * j, wood[(k * 2 + j) % 3]) for k in range(9) for j in range(6 - k // 4)] + levels(L, 0, 7.4, .05, 3.3, logs, wide=.2) + levels(R, 0, 3.3, .05, 2.5, logs, wide=.2) + levels(B, 0, 8.7, .05, 2.55, logs, wide=.2)
    b += lit(B, [(3.0, 1.0, 1.2, 2.0, 2), (6.0, 1.0, 1.2, 2.0, 2)], WHITE) + thujas((-.6, -8.2), (-.3, -4.5), 4, 1.0, 2.9) + cypress(3.1, -1.6, .8, 2.7)
    put("gugik-761556-670787", "Garaż z ciemnych bali, ul. Bagienna", "a garage of near-black logs under one tarred slope that falls to the right, its brown door in a pale green frame, firewood stacked against the rest of the front and a row of thujas along the drive; seen in July 2012. The sides and the back are guessed.",
        [22.9766778, 53.8357218], 8.7, 7.4, colors("#42362e", tar, WHITE, "#5a4d42", door=leafs), b, cap=[1, 6, 3.6, 7], seen="the front")

    put = writer(street, "ulica Białostocka", "2026-05")
    plank, dark, tile, rib, porchtile, rail = "#5a3a34", ("#5a3a34", "#52342f", "#63423a"), "#6e5148", "#5c433b", "#8a5248", "#7a5648"
    F, L, R, B, A = wall(9.0), left(10.0), side(9.0, 10.0), back(9.0, 10.0), back(8.5, 12.4)
    b = gable(0, 9.0, 0, 10.0, 3.55, 8.1, 3.3, 4.5, plank, tile, rib, f=.9, k=.2, l=.45, r=.45, step=.35, trim=rail) + pent(0, 8.5, 10.0, 12.4, 3.2, 2.9, plank, tile, rib, over=(.1, .25))
    b += planks(F, 0, 9.0, .1, 3.5, dark, wide=.22, out=.015) + [on(F, .9 + .22 * k, 1.1 + .22 * k, 3.6, 3.55 + (4.5 - abs(3.45 - .22 * k)) * .97, dark[k % 3], out=.015) for k in range(32)]
    b += leaf(F, 3.35, 1.25, 4.05, 6.1, "#8a969a", WHITE, ((.05, .47, .08, .94), (.53, .95, .08, .94))) + leaf(F, 5.75, 1.25, 4.05, 6.1, "#8a969a", WHITE, ((.05, .47, .08, .94), (.53, .95, .08, .94))) + deck(.9, 8.1, 3.95, 1.1, "boards", rail, plank) + [slab(t, t + .16, -1.05, -.9, 0, 3.8, plank) for t in (1.0, 4.4, 7.8)]
    b += lit(F, [(2.4, 1.9, .95, 2.05, 3), (6.4, 1.7, .95, 2.05, 2)], WHITE) + dish(4.6, -.3, 6.9, .42)
    b += [prism([(-3.0, 3.6), (0, 3.6), (0, 8.8), (-3.0, 8.8)], 2.35, 2.6, plank)] + slope(-3.35, .9, 3.1, 6.2, 2.45, 4.45, porchtile, "#7a463d", over=(0, 0), step=.35) + slope(-3.35, .9, 6.2, 9.3, 4.45, 2.45, porchtile, "#7a463d", over=(0, 0), step=.35) + [extrude((-3.02, 6.2), (-2.9, 6.2), [(-2.6, 2.6), (2.6, 2.6), (0, 4.3)], plank)] + [slab(-2.95, -2.75, d, d + .2, 0, 2.4, plank) for d in (3.7, 6.1, 8.5)]
    b += planks(L, 0, 10.0, .1, 3.5, dark, wide=.25, out=.015) + leaf(L, 3.8, 2.2, .1, 2.3, "#7f8c90", WHITE, ((.04, .32, .05, .95), (.36, .64, .05, .95), (.68, .96, .05, .95))) + lit(L, [(8.2, 1.5, .95, 2.05, 2)], WHITE, out=.06) + planks(R, 0, 10.0, .1, 3.2, dark, wide=.25, out=.015) + lit(R, [(2.6, 1.4, 1.0, 2.1, 2), (6.8, 1.4, 1.0, 2.1, 2)], WHITE, out=.06) + planks(A, 0, 8.5, .1, 2.8, dark, wide=.25, out=.015) + lit(A, [(2.4, 1.2, 1.0, 2.0, 2), (6.0, 1.2, 1.0, 2.0, 2)], WHITE, out=.06)
    b += stack(4.5, 2.2, 7.7, 9.0, "#a85a48", .8, .6, pattern="brick") + [q for t, d, w, h in ((-4.6, -1.6, 2.0, 1.6), (-2.2, -2.6, 2.2, 1.7), (.4, -3.2, 2.0, 1.5), (2.6, -3.6, 1.7, 1.3), (10.6, -3.4, 2.4, 2.2)) for q in clump(t, d, w, h, "#4f7a34", "#5d8a40")]
    put("1107489836", "Drewniany zajazd z balkonem, ul. Białostocka 9", "a roadside inn like a mountain hut: dark brown upright boards under a steep brown roof, a balcony with two glazed doors in the gable and a deep gabled porch over the side door, clipped bushes around it; seen in May 2026 without its signs. The right side and the back are guessed.",
        [22.9622698, 53.8245739], 9.0, 12.4, colors(plank, tile, WHITE, "#7a6a5e", door=rail, chimney="#a85a48"), b, cap=[2, 7, 1, 9], seen="the gable and the left side")

    put = writer(street, "ulica Deszczowa", "2013-05")
    red, tones, tin, rib, brown = "#7a3a28", ("#7a3a28", "#70331f", "#854330"), "#a4a6a2", "#8f918d", "#9a4f30"
    F, G, L, R, B, C = wall(6.3), wall(8.4, 1.7, 6.3), left(7.7), ((8.4, 1.7), (8.4, 9.9)), back(3.7, 7.7), back(8.4, 9.9, 3.7)
    b = [body([(0, LOW), (5.4, LOW), (5.4, 2.55), (2.55, 5.15), (0, 2.75)], 0, 7.4, red), across(5.3, 8.4, [(1.7, LOW), (7.7, LOW), (7.7, 3.0), (3.6, 4.55), (1.7, 2.6)], red), slab(5.3, 6.3, 0, 1.8, LOW, 2.5, red), across(3.7, 8.4, [(7.7, LOW), (9.9, LOW), (9.9, 2.75), (7.7, 3.05)], red)]
    b += slope(-.45, 2.55, -.5, 7.6, 2.3, 5.2, tin, rib, axis="t", over=(0, 0), step=.7) + slope(2.55, 5.95, -.5, 7.6, 5.2, 2.05, tin, rib, axis="t", over=(0, 0), step=.7) + slope(4.0, 8.75, 1.2, 3.6, 2.1, 4.6, tin, rib, over=(0, 0), step=.6) + slope(4.0, 8.75, 3.6, 7.7, 4.6, 3.05, tin, rib, over=(0, 0), step=.6) + slope(3.5, 8.75, 7.7, 10.2, 3.05, 2.65, tin, rib, over=(0, 0), step=.6) + slope(5.4, 6.6, -.5, 1.7, 2.35, 2.5, tin, axis="d", over=(0, 0))
    b += [face(F, [(0, 2.62), (5.35, 2.5), (2.55, 5.05)], brown, out=.03), on(F, -.3, 5.6, 2.42, 2.6, "#5a2e20", out=.12)] + planks(F, .1, 6.2, .1, 2.4, tones, wide=.2) + [on(F, s, s + .12, .1, 2.42, "#5a2e20", out=.07) for s in (0, 3.0, 6.15)] + planks(G, .1, 2.1, .1, 2.4, tones, wide=.2) + planks(L, 0, 7.7, .1, 2.6, tones, wide=.2) + planks(R, 0, 8.2, .1, 2.5, tones, wide=.2) + planks(B, 0, 3.7, .1, 2.5, tones, wide=.2) + planks(C, 0, 4.7, .1, 2.6, tones, wide=.2)
    b += lit(R, [(3.6, 1.1, 1.0, 2.1, 2), (5.6, 1.1, 1.0, 2.1, 2)], WHITE, out=.06) + leaf(R, 1.6, .9, .1, 2.0, "#5a2e20") + lit(C, [(2.3, 1.0, 1.0, 2.0, 2)], WHITE, out=.06) + lit(L, [(3.4, 1.0, 1.0, 2.0, 2)], WHITE, out=.06) + stack(5.6, 3.9, 4.0, 5.6, "#6a6660", .6, .5) + dish(8.7, 2.4, 4.7, .5) + [slab(8.65, 8.72, 2.35, 2.42, 0, 4.8, "#5a5a58")]
    put("896795288", "Drewniany domek pod lasem, ul. Deszczowa 3", "a cabin of red-brown upright boards at the edge of the forest under a roof of pale sheet: a steep gable over a blank boarded wall that looks like shutters closed for the season, a lower wing beside it and a dish on a mast; seen in May 2013. White-framed windows look out to the right; the left side and the back are guessed.",
        [23.1061566, 53.8389999], 8.4, 9.9, colors(red, tin, WHITE, "#5f5a52", door="#5a2e20", chimney="#6a6660"), b, cap=[1, 5, 1, 7], seen="the front and, from afar, the right side")

    put = writer(street, "ulica Guzia", "2024-09")
    graphite, seam, pale, glassy = "#3c444c", "#31383f", "#59636b", "#6a7a82"
    F, G, L, R, B = wall(7.0), wall(12.5, .1, 7.0), left(8.9), side(12.5, 8.9), back(12.5, 8.9)
    b = [slab(0, 7.0, .3, 8.9, LOW, 3.0, graphite), slab(7.0, 12.5, .1, 8.9, LOW, 3.95, graphite), slab(0, 7.0, 0, .35, 2.75, 4.0, graphite), slab(-.25, 0, 0, .5, 0, 4.0, graphite), slab(0, 7.0, .2, .3, 0, 2.75, pale)] + slope(0, 7.0, .35, 8.9, 3.0, 2.85, "#5a5f62", over=(0, 0)) + slope(7.0, 12.5, .1, 8.9, 3.95, 3.75, "#5a5f62", over=(0, 0))
    b += joints(wall(7.0, .2), 0, 7.0, [1.95, 2.3], seam, .02, .03) + [on(wall(7.0, .2), 1.0 * k, 1.0 * k + .03, .1, 2.75, seam, out=.02) for k in range(1, 7)] + leaf(wall(7.0, .2), 4.1, 1.0, .05, 1.9, glassy, "#c9cdcf", ((.08, .92, .05, .95),)) + lit(wall(7.0, .2), [(2.7, 1.5, .5, 1.9, 1), (5.4, 1.3, .5, 1.9, 1)], "#c9cdcf")
    b += [on(G, .75 * k, .75 * k + .03, .1, 3.9, seam, out=.02) for k in range(1, 8)] + garage(G, 3.0, 2.9, 2.6, "#4a545c", "#6d7880", "#2f353b") + lit(G, [(3.0, 2.5, 1.35, 1.85, 4)], "#4a545c", out=.09)
    b += [on(L, 4.9, 6.4, .05, 2.2, "#4a545c", out=.05)] + lit(L, [(2.6, 1.3, .9, 2.1, 2), (7.6, 1.2, .3, 2.2, 1)], "#c9cdcf") + lit(R, [(4.4, 1.6, 1.4, 2.4, 2)], "#c9cdcf") + lit(B, [(3.2, 1.4, 1.2, 2.2, 2), (9.4, 1.4, 1.2, 2.2, 2)], "#c9cdcf") + net((-4.0, -8.5), (15.0, -8.5), "#a9b0b2", high=1.6, gap=2.5)
    put("1135268017", "Grafitowy pawilon komisu samochodowego, ul. Guzia 1", "the office of a car dealer: two boxes clad in graphite sheet, the left with a glazed front under a broad band, the right taller with a sectional gate. The lettering is left out; parked cars hide the foot. The left wall is seen from Mazurska, the right wall and the back under the trees are guessed.",
        [22.9602619, 53.8415873], 12.5, 8.9, colors(graphite, "#5a5f62", "#c9cdcf", "#59636b", door="#4a545c"), b, cap=[1, 11.5, 1, 8], seen="the front and the left side")


def kasztanowa(street):
    """The white house behind Słowackiego, the two wings of a yard on Kasztanowa and the modern house on Konwaliowa."""
    put = writer(street, "ulica Juliusza Słowackiego", "2024-08")
    white, grey, red = "#eeece4", "#c9c4b8", "#a9523f"
    F, L, R, B, E = wall(6.9, 2.3), ((0, 12.8), (0, 2.3)), ((6.9, 2.3), (6.9, 12.8)), back(6.9, 12.8), wall(6.9)
    b = [slab(0, 6.9, 2.3, 12.8, LOW, 7.45, white), slab(0, 6.9, 0, 2.3, LOW, 3.9, white), tent([(-.5, 1.8), (7.4, 1.8), (7.4, 13.3), (-.5, 13.3)], [(3.45, 5.4), (3.45, 9.8)], 7.3, 9.8, red, under="#8a6a5a"), slab(-.1, 7.0, -.1, 2.3, 3.9, 4.05, "#8a5a4c"), on(R, 0, 10.5, 0, 7.3, grey, out=.02)]
    b += grid(((0, 0), (6.9, 0)), 0, 6.9, 4.05, .95, "iron", "#6a6460") + lit(F, [(3.4, .8, 6.35, 6.95, 2), (1.6, .7, 6.35, 6.95, 2), (5.1, 1.3, 4.4, 5.8, 2)], WHITE) + leaf(F, 2.0, .95, 4.1, 6.0, "#9aa3a6", WHITE, ((.12, .88, .08, .94),)) + lit(E, [(1.8, 1.4, 1.2, 2.5, 2), (5.1, 1.4, 1.2, 2.5, 2)], WHITE)
    b += lit(R, [(3.0, 1.3, 1.5, 2.8, 2), (7.4, 1.3, 1.5, 2.8, 2), (7.4, 1.3, 4.4, 5.8, 2)], WHITE) + lit(L, [(3.0, 1.3, 4.4, 5.8, 2), (7.4, 1.3, 4.4, 5.8, 2), (3.0, 1.3, 1.5, 2.8, 2), (7.4, 1.3, 1.5, 2.8, 2)], WHITE) + lit(B, [(1.8, 1.3, 4.4, 5.8, 2), (5.1, 1.3, 4.4, 5.8, 2), (1.8, 1.3, 1.5, 2.8, 2), (5.1, 1.3, 1.5, 2.8, 2)], WHITE)
    b += stack(4.0, 6.2, 9.0, 10.5, "#b5a898", .7, .6) + stack(1.8, 9.0, 8.4, 10.0, "#b5a898", .7, .6) + tree(1.2, -4.2, 4.6, 1.0, 5.4, ("#6d8a3c", "#7d9a48", "#5f7f34"))
    put("439564803", "Biały dom pod czerwonym dachem, w głębi ul. Słowackiego", "a white cube of two floors under a red hipped roof with little attic windows, its right side grey with bare render, standing behind number 11a. Thujas and an orchard hide the lower half: the ground floor, the low part before it and the back are guessed.",
        [22.9731718, 53.8350566], 6.9, 12.8, colors(white, red, WHITE, "#a8a196", chimney="#b5a898"), b, cap=[1, 6, 3.3, 11.8], seen="the upper floor")

    put = writer(street, "ulica Kasztanowa", "2024-09")
    render, white, zinc, rib, dark, rust = "#a39c90", "#dcdad4", "#c4c6c2", "#aeb1ad", "#4d5358", "#7a3f34"
    F, G, N, L, R, K, B = wall(14.1, 3.0), wall(20.4, 0, 14.1), ((14.1, 3.0), (14.1, 0)), ((0, 15.1), (0, 3.0)), side(20.4, 12.3), back(14.2, 15.1), back(24.5, 18.3, 14.2)
    b = [across(0, 14.15, [(3.0, LOW), (15.1, LOW), (15.1, 5.6), (10.5, 6.2), (3.0, 4.9)], render), body([(14.1, LOW), (20.4, LOW), (20.4, 5.7), (17.25, 7.35), (14.1, 5.7)], .1, 12.3, white), across(14.2, 24.5, [(12.3, LOW), (18.3, LOW), (18.3, 5.2), (12.3, 5.8)], render)]
    b += slope(-.2, 14.1, 2.6, 10.5, 4.85, 6.25, zinc, rib, over=(0, 0), step=.8) + slope(-.2, 14.1, 10.5, 15.4, 6.25, 5.55, zinc, rib, over=(0, 0), step=.8) + slope(14.0, 24.7, 12.3, 18.6, 5.85, 5.2, zinc, rib, over=(0, 0), step=.8)
    b += slope(13.6, 17.25, -.5, 12.6, 5.45, 7.45, dark, "#40464a", axis="t", over=(0, 0), step=.4) + slope(17.25, 20.9, -.5, 12.6, 7.45, 5.45, dark, "#40464a", axis="t", over=(0, 0), step=.4) + [face(G, [(.1, 5.7), (6.2, 5.7), (3.15, 7.3)], "#5a6064", out=.04)]
    b += lit(F, [(5.6, .75, 3.2, 4.0, 2), (8.1, 1.25, 3.05, 4.1, 2), (11.2, 1.25, 3.05, 4.1, 2), (2.6, 1.25, 3.05, 4.1, 2)], WHITE) + [on(F, 6.3, 8.9, .1, 2.05, rust, out=.05), on(F, 7.57, 7.63, .1, 2.05, "#5a2e26", out=.065)] + leaf(F, 11.4, .95, .1, 2.0, "#5a4a42") + lit(F, [(2.6, 1.1, .9, 1.8, 2)], WHITE)
    b += lit(G, [(2.5, 2.1, 3.7, 5.0, 3)], WHITE) + [on(G, 1.4, 4.4, .1, 2.6, "#38332f", out=.03), on(G, 1.5, 2.4, .1, 2.2, "#6a4a3c", out=.06)] + leaf(G, 5.1, .9, 2.95, 4.95, "#8f9a9e", WHITE, ((.12, .88, .08, .94),)) + deck(14.15, 20.3, 2.9, 1.1, "iron", "#8f9296", "#b9b4aa", ends=True)
    b += windows(R, 3, 12.3, 1.3, 3.6, 4.9, WHITE) + windows(R, 3, 12.3, 1.3, 1.0, 2.2, WHITE) + windows(L, 3, 12.1, 1.2, 3.0, 4.1, WHITE) + windows(K, 4, 14.2, 1.2, 3.2, 4.4, WHITE) + windows(B, 3, 10.3, 1.2, 3.2, 4.4, WHITE) + windows(K, 4, 14.2, 1.2, .9, 2.1, WHITE) + windows(B, 3, 10.3, 1.2, .9, 2.1, WHITE) + lit(((24.5, 12.3), (24.5, 18.3)), [(3.0, 1.2, 3.2, 4.4, 2)], WHITE) + lit(wall(24.5, 12.3, 20.4), [(2.1, 1.2, 3.2, 4.4, 2)], WHITE) + stack(6.5, 9.6, 5.8, 7.3, "#8a5a48", .6, .5, pattern="brick")
    put("439594674", "Oficyny z balkonem w głębi podwórza, ul. Kasztanowa 18", "two wings at the end of a long yard: on the left a workshop of grey render under pale sheet with a red-brown gate and a row of windows above it, on the right a white house with a wide window, a narrow balcony over a dark passage and a pointed graphite roof. A pine hides the right edge; the sides and the back are guessed.",
        [22.9890397, 53.8467052], 24.5, 18.3, colors(render, zinc, WHITE, "#8f887c", door=rust, chimney="#8a5a48"), b, cap=[1, 13, 4, 14], seen="most of the front")

    put = writer(street, "ulica Konwaliowa", "2024-08")
    blue, white, dark, rib, box_, wood = "#98a3ad", "#e9e9e6", "#4a4446", "#3d383a", "#5d6066", "#a56a44"
    F, L, R, B = wall(4.6, 1.4), left(14.2), side(8.3, 14.2), back(8.3, 13.6)
    b = [across(0, 8.3, [(1.4, LOW), (13.6, LOW), (13.6, 5.6), (7.7, 9.35), (1.4, 5.2)], white), slab(0, .55, .8, 14.1, LOW, 5.0, white), slab(4.6, 8.3, 0, 5.4, 3.05, 6.45, white), slab(4.6, 8.3, .9, 5.4, LOW, 3.05, box_), slab(4.6, 4.95, 0, .9, LOW, 3.05, box_), slab(7.95, 8.3, 0, .9, LOW, 3.05, box_), extrude((0, 0), (.3, 0), [(.8, LOW), (14.1, LOW), (14.1, 5.75), (7.7, 9.75), (.8, 5.35)], blue), extrude((8.0, 0), (8.3, 0), [(5.4, 6.0), (13.8, 6.0), (13.8, 5.9), (7.7, 9.75), (5.4, 8.1)], white)]
    b += slope(.3, 8.0, 1.0, 7.7, 5.0, 9.45, dark, rib, over=(0, 0), step=.45) + slope(.3, 8.0, 7.7, 14.0, 9.45, 5.45, dark, rib, over=(0, 0), step=.45) + [slab(4.45, 8.4, -.1, 5.4, 6.45, 6.55, dark), slab(4.3, 4.6, 1.9, 5.4, 5.4, 6.9, "#5a3a34")]
    b += [q for t, d in ((1.5, 5.2), (3.7, 2.6), (6.2, 5.8)) for q in slope(t - .5, t + .5, d, d + 1.3, 5.0 + (d - 1.0) * .664 + .12, 5.0 + (d + .3) * .664 + .12, "#d5dade", over=(0, 0), thick=.07)] + stack(2.0, 8.4, 9.0, 10.3, "#5a565a", .7, .6) + stack(5.4, 8.6, 8.8, 9.9, "#5a565a", .9, .5) + [slab(4.6, 4.72, 5.6, 7.6, 7.9, 9.5, white)]
    b += [on(wall(8.3, 0), 5.05, 7.95, 4.0, 5.55, "#c9c9c6", out=.03)] + lit(wall(8.3, 0), [(6.5, 2.7, 4.05, 5.35, 3)], "#4a4a4c", out=.06, glass="#5a666c") + levels(F, .6, 3.0, 3.15, 4.75, (wood, "#99603c", "#b0744e"), wide=.18) + lit(F, [(1.75, 1.75, 1.2, 2.45, 2)], "#4a4a4c") + leaf(F, 3.85, 1.0, .15, 2.4, "#d9d9d4", "#4a4a4c", ((.3, .7, .15, .9),))
    b += garage(wall(8.3, .9), 6.45, 2.7, 2.6, "#a8948a", "#97847a") + [slab(4.0, 8.3, -.6, .9, 0, .15, "#a9a49a")] + lit(R, [(8.2, 1.4, 1.0, 2.4, 2), (11.4, 1.4, 1.0, 2.4, 2), (8.0, 1.4, 4.2, 5.6, 2)], "#4a4a4c") + leaf(B, 5.6, 2.6, .15, 2.45, "#8a969a", "#4a4a4c", ((.03, .32, .04, .96), (.35, .65, .04, .96), (.68, .97, .04, .96))) + lit(B, [(2.2, 1.4, .9, 2.4, 2)], "#4a4a4c")
    b += [slab(8.7, 9.6, -3.2, -2.7, 0, 1.2, "#c9c8c2")] + [slab(t, t + .08, -1.4, -1.32, 0, 1.4, "#7a7268") for t in (-2.6, .2, 3.0)]
    put("1107489904", "Nowoczesny dom z wysuniętym pudłem, ul. Konwaliowa 36", "a modern house: its whole left side is one tall blue-grey wall without a window, as the picture shows, the steep roof is graphite sheet with three roof windows, and at the front a white box with a long window hangs over the garage beside a field of warm boards. The right side and the back are guessed.",
        [22.9791250, 53.8305456], 8.3, 14.2, colors(white, dark, "#4a4a4c", box_, door="#a8948a", chimney="#5a565a"), b, cap=[1, 7.3, 6, 12.5], seen="the front and the left side")


def koscielna(street):
    """The row of stores behind Kościelna, a workshop on Leśna and the timber house in the forest at Mgielna."""
    put = writer(street, "ulica Kościelna", "2024-09")
    drab, lid, wood, green = "#b3a38c", "#5a5048", "#7a4a34", ("#5f8a34", "#6d9a40")
    F, L, B, R = wall(19.8), left(6.4), back(19.8, 6.4), side(19.8, 6.4)
    b = [across(0, 19.8, [(0, LOW), (6.4, LOW), (6.4, 2.8), (0, 3.0)], drab)] + slope(-.15, 19.95, -.35, 6.6, 3.03, 2.85, lid, over=(0, 0), thick=.16)
    b += [q for s, w in ((3.1, 1.2), (7.4, 1.0), (9.9, .9), (13.0, 1.0), (15.6, .9), (18.0, 1.0)) for q in plankdoor(F, s, w, .05, 2.1, ("#7a4a34", "#6d412d", "#86543c"), frame="#5a3a2c")] + lit(F, [(5.2, .7, 1.5, 2.1, 2), (11.4, .7, 1.5, 2.1, 2)], "#6a5a4c")
    b += lit(L, [(3.2, .8, 1.4, 2.1, 2)], "#6a5a4c") + lit(R, [(3.2, .8, 1.4, 2.1, 2)], "#6a5a4c") + windows(B, 4, 19.8, .8, 1.5, 2.1, "#6a5a4c")
    b += [q for t, d, w, h in ((2.9, -.9, 2.6, 2.1), (4.8, -1.0, 2.4, 1.8), (11.8, -1.2, 2.8, 2.9), (14.2, -1.6, 3.4, 3.4), (17.0, -1.8, 3.6, 3.2)) for q in clump(t, d, w, h, *green)]
    put("440236546", "Szereg komórek w zaroślach, ul. Kościelna", "a long low row of stores in drab render under one flat dark roof, brown plank doors one beside another, half buried in climbing hops. A van and the hops hide the right half: its doors are guessed like the ends and the back.",
        [22.9783043, 53.8417941], 19.8, 6.4, colors(drab, lid, "#6a5a4c", "#8f826e", door=wood), b, cap=[1, 18, 1, 5.5], seen="the left half of the front")

    put = writer(street, "ulica Leśna", "2024-08")
    log_, dark, black, light, osb, zinc = ("#4a3a32", "#41332c", "#54433a"), "#463730", "#3a3a3c", ("#b9834c", "#ab7843", "#c48f58"), "#c9a878", "#a9b0b4"
    F, G, L, B, R = wall(4.1), wall(8.1, .1, 4.1), left(10.1), back(8.1, 10.1), side(8.1, 10.1)
    b = [slab(0, 4.1, 0, 10.1, LOW, 3.25, dark), body([(4.1, LOW), (8.1, LOW), (8.1, 2.25), (4.1, 3.0)], .1, 10.1, "#b07c48"), tent([(-.5, -.5), (4.6, -.5), (4.6, 10.5), (-.5, 10.5)], [(2.1, 2.4), (2.1, 7.8)], 3.1, 4.35, black, under="#2f2826")] + slope(4.3, 8.5, -.35, 10.4, 3.02, 2.2, black, axis="t", over=(0, 0), thick=.12)
    b += levels(F, 0, 4.1, .05, 3.15, log_, wide=.2) + levels(L, 0, 10.1, .05, 3.15, log_, wide=.2) + levels(G, 0, 4.0, 2.05, 2.25, light) + levels(G, 0, .35, .05, 2.05, light) + levels(G, 2.65, 2.95, .05, 2.05, light) + levels(G, 3.75, 4.0, .05, 2.05, light) + [face(G, [(0, 2.25), (4.0, 2.25), (0, 2.95)], light[0], out=.03)]
    b += [on(G, .4, 2.6, .05, 2.05, osb, out=.03)] + plankdoor(G, 3.35, .75, .05, 2.0, ("#8a5a38", "#7d5030", "#96643f")) + slope(1.75, 4.0, -.95, 0, 2.45, 2.95, zinc, "#949ca0", over=(0, 0), step=.25) + [slab(1.8, 1.9, -.85, -.75, 0, 2.45, "#6a5a4c"), slab(3.85, 3.95, -.85, -.75, 0, 2.45, "#6a5a4c")]
    b += [slab(2.1 + .3 * k + .05 * j, 2.38 + .3 * k + .05 * j, -.6, -.1, .05 + .24 * j, .27 + .24 * j, ("#c9a878", "#b8945f", "#d6b98c")[(k + j) % 3]) for j in range(4) for k in range(5 - j)] + plankdoor(F, .9, 1.0, .05, 2.0, ("#5a463a", "#4f3d32"))
    b += lit(L, [(3.2, .8, 1.3, 2.1, 2), (7.0, .8, 1.3, 2.1, 2)], WHITE, out=.06) + lit(R, [(3.0, .9, 1.1, 1.8, 2), (7.2, .9, 1.1, 1.8, 2)], WHITE) + lit(B, [(2.0, .9, 1.1, 1.9, 2), (6.0, .9, 1.4, 2.2, 2)], WHITE)
    put("440039858", "Warsztat z bali i jasnych desek, ul. Leśna 10", "a workshop in two parts: a low house of nearly black logs under a tarred hipped roof, with firewood under a little sheet awning, and beside it a lean-to of fresh pale boards with a sheet of plywood for a gate and a plank door. A lime tree hides the left half; the sides and the back are guessed.",
        [23.0274783, 53.8556507], 8.1, 10.1, colors(dark, black, WHITE, "#6a5f56", door="#8a5a38"), b, cap=[.5, 3.6, 1, 9], seen="the right half of the front")

    put = writer(street, "ulica Mgielna", "2024-09")
    red, tones, tile, rib, plank, dark = "#84382e", ("#84382e", "#793229", "#8f4035"), "#7a4a40", "#693e35", "#9a5a3c", "#4a2e28"
    F, G, L, R, B, K = wall(12.8, 0, 4.9), wall(4.9, 1.2), ((0, 7.2), (0, 1.2)), side(12.8, 12.4), back(12.8, 12.4, 4.9), back(4.9, 7.2)
    b = [body([(4.9, LOW), (12.8, LOW), (12.8, 3.4), (10.6, 5.6), (6.6, 5.6), (4.9, 3.9)], 0, 12.4, red), body([(6.6, 5.55), (10.6, 5.55), (8.6, 7.6)], 2.2, 10.2, red), across(0, 5.0, [(1.2, LOW), (7.2, LOW), (7.2, 3.8), (3.9, 7.1), (1.2, 4.6)], plank)]
    b += [q for a, z, y0, y1 in ((4.2, 8.6, 3.2, 7.75), (8.6, 13.4, 7.75, 2.8)) for q in slope(a, z, 2.0, 10.4, y0, y1, tile, rib, axis="t", over=(0, 0), step=.35)] + [q for d0, d1 in ((-.6, 2.0), (10.4, 13.0)) for q in slope(4.2, 6.65, d0, d1, 3.2, 5.73, tile, axis="t", over=(0, 0)) + slope(10.6, 13.4, d0, d1, 5.69, 2.8, tile, axis="t", over=(0, 0))]
    b += [tent([(6.5, -.6), (10.7, -.6), (10.7, 2.05), (6.5, 2.05)], [(8.55, 2.0), (8.65, 2.0)], 5.62, 7.85, tile, under=dark), tent([(6.5, 10.35), (10.7, 10.35), (10.7, 13.0), (6.5, 13.0)], [(8.55, 10.4), (8.65, 10.4)], 5.62, 7.85, tile, under=dark)]
    b += slope(-.6, 6.0, .7, 3.9, 4.1, 7.2, tile, rib, over=(0, 0), step=.35) + slope(-.6, 6.0, 3.9, 7.7, 7.2, 3.4, tile, rib, over=(0, 0), step=.35) + slope(1.2, 5.2, -.6, 1.2, 2.7, 3.4, tile, rib, over=(0, 0), step=.35) + [slab(t, t + .14, -.5, -.36, 0, 2.75, dark) for t in (1.3, 3.2, 5.0)]
    b += planks(F, 0, 7.9, .1, 3.35, tones, wide=.24) + planks(G, 0, 4.9, .1, 4.1, ("#9a5a3c", "#8f5236", "#a56344"), wide=.24) + planks(L, 0, 6.0, .1, 3.7, ("#9a5a3c", "#8f5236", "#a56344"), wide=.24) + planks(R, 0, 12.4, .1, 3.3, tones, wide=.24)
    b += lit(F, [(4.0, 1.15, 4.35, 5.5, 2), (2.2, 1.2, 1.0, 2.3, 2), (5.6, 1.2, 1.0, 2.3, 2)], dark, case="#6a3028", out=.06) + leaf(G, 3.1, 1.0, .1, 2.2, dark) + lit(G, [(1.2, 1.1, 1.0, 2.2, 2)], dark, out=.06) + lit(L, [(3.0, 1.1, 1.0, 2.2, 2), (3.2, 1.0, 4.2, 5.3, 2)], dark, out=.06) + lit(R, [(2.8, 1.2, 1.0, 2.3, 2), (6.2, 1.2, 1.0, 2.3, 2), (9.6, 1.2, 1.0, 2.3, 2)], dark, out=.06) + lit(B, [(2.4, 1.2, 1.0, 2.3, 2), (5.6, 1.2, 1.0, 2.3, 2), (3.9, 1.2, 4.2, 5.4, 2)], dark) + lit(K, [(2.4, 1.1, 1.0, 2.2, 2)], dark)
    b += stack(4.7, 3.9, 6.9, 8.5, "#a5583f", .9, .7, pattern="brick") + [q for t, d, w, h in ((3.4, -4.6, 3.8, 2.8), (6.8, -4.0, 3.0, 2.0)) for q in clump(t, d, w, h, "#6d7a3c", "#7d8a48")]
    put("562035070", "Czerwony dom w lesie, ul. Mgielna", "a timber house in a forest clearing by the road: a red-stained gable with its top hipped back, a lower wing in brown boards with a porch along it, brown tiles and a brick chimney. Limes hide the ground floor and everything to the right, which is guessed with the back.",
        [23.0804397, 53.8335522], 12.8, 12.4, colors(red, tile, dark, "#8a7f74", door=dark, chimney="#a5583f"), b, cap=[5.5, 12, 1, 11], seen="the upper floor and the wing")


def nad_netta(street):
    """The house with red verges by the Netta, garages behind Nadrzeczna and the white house at the corner of Sasankowa and Zawilcowa."""
    put = writer(street, "ulica Nad Nettą", "2024-08")
    white, red, verge, brown, rail = "#e9e7de", "#94403a", "#a83c3c", "#5a4438", "#6a5044"
    F, G, L, R, B = wall(8.4, 0, 4.2), wall(11.7, 1.6), ((.5, 9.3), (.5, 1.6)), ((11.7, 1.6), (11.7, 9.3)), back(11.7, 9.3, 1.0)
    b = [across(.5, 11.7, [(1.6, LOW), (9.3, LOW), (9.3, 4.3), (5.5, 8.45), (1.6, 4.2)], white), body([(4.2, LOW), (8.4, LOW), (8.4, 5.55), (6.25, 7.5), (4.2, 5.2)], 0, 5.2, white)]
    b += slope(-.5, 12.2, .6, 5.5, 3.1, 8.55, red, "#83362f", over=(0, 0), step=.35, thick=.14) + slope(-.5, 12.2, 5.5, 10.2, 8.55, 3.5, red, "#83362f", over=(0, 0), step=.35, thick=.14) + slope(2.9, 6.25, -.9, 5.0, 3.75, 7.65, red, "#83362f", axis="t", over=(0, 0), step=.35, thick=.14) + slope(6.25, 10.9, -.9, 5.0, 7.65, 3.45, "#a5694c", "#935a40", axis="t", over=(0, 0), step=.35, thick=.14)
    b += slope(-.62, -.5, .6, 5.5, 2.85, 8.3, verge, over=(0, 0), thick=.42) + slope(-.62, -.5, 5.5, 10.2, 8.3, 3.25, verge, over=(0, 0), thick=.42) + slope(2.9, 6.25, -1.02, -.9, 3.5, 7.4, verge, axis="t", over=(0, 0), thick=.42) + slope(6.25, 10.9, -1.02, -.9, 7.4, 3.2, verge, axis="t", over=(0, 0), thick=.42) + slope(12.2, 12.32, .6, 5.5, 2.85, 8.3, verge, over=(0, 0), thick=.42) + slope(12.2, 12.32, 5.5, 10.2, 8.3, 3.25, verge, over=(0, 0), thick=.42)
    b += panels(.2, 3.7, 1.7, 5.2, 4.5, 8.36, 4, rows=4) + [q for k in range(3) for q in panels(4.0, 6.0, -.5 + 1.15 * k, .6 + 1.15 * k, 5.18, 7.5, 1, axis="t", rows=2)] + panels(8.3, 10.4, 3.4, 5.2, 6.35, 8.36, 2, rows=1) + stack(6.0, 5.9, 8.0, 9.2, "#8a5a4c", .8, .55, pattern="brick")
    b += lit(F, [(2.0, .95, 4.5, 5.9, 2), (2.1, 1.4, 1.1, 2.4, 2)], WHITE) + lit(L, [(4.7, .95, 4.5, 5.8, 2), (4.2, 1.1, 1.3, 2.5, 2)], WHITE) + leaf(L, 2.7, .85, 3.95, 5.9, "#8a969a", WHITE, ((.12, .88, .08, .94),)) + [slab(-.6, .5, 5.0, 9.0, 3.65, 3.8, rail)] + grid(((-.55, 9.0), (-.55, 5.0)), 0, 4.0, 3.8, .9, "boards", rail) + dish(5.5, .25, 3.7, .5, line=L) + [face(L, [(2.4, 6.4), (5.6, 6.4), (3.9, 8.1)], brown, out=.03)]
    b += lit(R, [(2.2, 1.2, 1.1, 2.4, 2), (5.4, 1.2, 1.1, 2.4, 2)], WHITE) + [face(R, [(2.4, 6.5), (5.4, 6.5), (3.9, 8.1)], "#6a3a34", out=.03)] + lit(B, [(2.6, 1.2, 1.1, 2.4, 2), (5.4, 1.2, 1.1, 2.4, 2), (8.4, 1.2, 1.1, 2.4, 2)], WHITE) + leaf(G, 10.0, .95, .2, 2.3, brown) + lit(G, [(2.2, 1.3, 1.1, 2.4, 2)], WHITE)
    b += [q for k in range(6) for q in cypress(13.6 + .1 * k, -2.0 + 1.5 * k, 1.1, 3.8 + .4 * (k % 3))] + clump(1.4, -2.8, 3.4, 2.4, "#5d8a4a", "#6d9a58") + clump(4.8, -3.4, 3.2, 2.6, "#5d8a4a", "#6d9a58") + clump(8.4, -2.4, 2.6, 2.0, "#4f7a34", "#5d8a40")
    put("246795851", "Dom z czerwonymi wiatrownicami, ul. Nad Nettą 2", "a white house by the river under a steep dark red roof with bright red verge boards: a big field of solar panels on the main slope and another on the side of the front gable, whose right slope is of older, rusty sheet; on the left end a balcony under the brown boarded peak and a dish. Bushes hide the ground floor in front, which is guessed with the back.",
        [22.9744012, 53.8532042], 11.7, 9.3, colors(white, red, WHITE, "#a39c90", door=brown, chimney="#8a5a4c"), b, cap=[1.5, 10.5, 2, 9], seen="the front, the left end and the roof")

    put = writer(street, "ulica Nadrzeczna", "2024-08")
    white, red, plank, zinc, tan, grey = "#e2ddd0", "#a04a3e", ("#8a6a4c", "#7d5f43", "#977656"), "#7f868a", "#b0763f", "#b9b4a8"
    F, G, L, B, K, R = wall(12.1, .3), wall(27.3, 0, 12.1), ((0, 12.0), (0, .4)), back(22.0, 12.0), back(27.3, 6.1, 22.0), side(27.3, 6.1)
    b = [across(0, 12.1, [(.3, LOW), (12.0, LOW), (12.0, 4.1), (5.6, 5.05), (.3, 4.5)], white), across(12.1, 22.0, [(0, LOW), (12.0, LOW), (12.0, 3.6), (5.6, 4.4), (0, 3.9)], grey), across(22.0, 27.3, [(0, LOW), (6.1, LOW), (6.1, 4.3), (0, 3.9)], grey)]
    b += slope(-.3, 12.1, -.2, 5.6, 4.5, 5.15, zinc, "#70777b", over=(0, 0), step=.5) + slope(-.3, 12.1, 5.6, 12.3, 5.15, 4.1, zinc, "#70777b", over=(0, 0), step=.5) + slope(12.1, 22.1, -.4, 5.6, 3.9, 4.5, zinc, "#70777b", over=(0, 0), step=.5) + slope(12.1, 22.1, 5.6, 12.3, 4.5, 3.6, zinc, "#70777b", over=(0, 0), step=.5) + slope(22.1, 27.5, -.4, 6.3, 3.9, 4.35, zinc, "#70777b", over=(0, 0), step=.5)
    b += planks(F, 0, 12.1, 2.75, 4.35, plank, wide=.2) + lit(F, [(9.0, .9, 3.0, 3.8, 3), (3.0, .9, 3.0, 3.8, 3)], WHITE, out=.06) + [q for a in (1.0, 4.5, 8.0) for q in [on(F, a, a + 2.7, .05, 2.2, red, out=.05), on(F, a + 1.32, a + 1.38, .05, 2.2, "#7a382f", out=.065), *joints(F, a, a + 2.7, [.75, 1.45], "#7a382f", .065, .03)]]
    b += [q for a, c in ((1.0, tan), (4.6, tan), (8.4, "#8f8a80"), (11.8, "#8f8a80")) for q in garage(G, a + 1.2, 2.5, 2.1, c, "#8f6034" if c == tan else "#7a766d")] + windows(B, 5, 22.0, 1.0, 1.4, 2.2, WHITE) + lit(K, [(2.6, 1.0, 1.4, 2.2, 2)], WHITE) + lit(L, [(3.4, 1.0, 1.4, 2.3, 2), (8.0, 1.0, 1.4, 2.3, 2)], WHITE) + lit(R, [(3.0, 1.0, 1.4, 2.3, 2)], WHITE)
    put("440237557", "Garaże z deskami nad bramami, ul. Nadrzeczna 130", "a row of garages at the end of a drive between two houses: a white block with pairs of red doors and a band of old boards with a small window above them, then a lower grey part with a brown sectional gate. The houses hide both ends, so the further gates, the sides and the back are guessed.",
        [22.9725435, 53.8554682], 27.3, 12.0, colors(white, zinc, WHITE, "#a39c90", door=red), b, cap=[1, 21, 1, 11], seen="the middle of the front")

    put = writer(street, "ulica Sasankowa and aleja Zawilcowa", "2024-09")
    white, joint, tile, brown, open_ = "#eceade", "#cfccbe", "#7a4f44", "#4f3a32", "#2f2b2a"
    F, L, R, B = wall(11.2), left(10.3), side(11.2, 8.7), back(11.2, 8.7)
    b = gable(0, 11.2, 0, 8.7, 7.0, 10.1, 6.75, 5.35, white, tile, "#6a443a", f=.45, k=.4, l=.5, r=.7, step=.4, trim=brown) + [slab(0, 6.3, 8.7, 10.3, LOW, 5.5, white)] + slope(-.2, 6.5, 8.7, 10.6, 5.9, 5.4, tile, over=(0, 0))
    b += joints(F, 0, 11.2, [.2 * k for k in range(1, 34)], joint, .012, .018) + joints(F, 2.2, 8.6, [6.9 + .2 * k for k in range(7)], joint, .012, .018) + joints(L, 0, 10.3, [.2 * k for k in range(1, 27)], joint, .012, .018) + joints(R, 0, 8.7, [.2 * k for k in range(1, 33)], joint, .012, .018)
    b += lit(F, [(2.3, 1.1, 6.35, 7.65, 2), (8.2, 1.25, 6.35, 7.75, 2), (2.0, .9, 3.9, 5.1, 2)], WHITE, case=brown) + leaf(F, 6.6, 1.8, 3.2, 5.2, "#5a666c", WHITE, ((.04, .48, .05, .95), (.52, .96, .05, .95))) + lit(F, [(9.3, 1.0, 3.9, 5.1, 2)], WHITE, case=brown) + slope(3.3, 5.9, -.9, 0, 6.35, 7.7, "#33445a", over=(0, 0), thick=.08) + [slab(3.4, 3.5, -.85, 0, 6.2, 6.3, brown), slab(5.7, 5.8, -.85, 0, 6.2, 6.3, brown)]
    b += lit(L, [(3.2, .55, 6.1, 6.65, 1), (6.4, .55, 6.1, 6.65, 1), (3.2, .95, 3.9, 5.2, 2), (6.4, .95, 3.9, 5.2, 2), (3.2, .9, 1.3, 2.4, 2)], WHITE, case=brown) + lit(R, [(1.6, 1.2, 3.9, 5.2, 2), (1.8, .9, 1.4, 2.2, 2), (5.0, .8, 6.1, 6.5, 2)], WHITE, case=brown) + leaf(R, 7.4, .95, .15, 2.2, brown) + slope(11.2, 12.4, 6.6, 8.4, 2.9, 2.5, tile, axis="t", over=(0, 0)) + lit(B, [(2.0, 1.2, 3.9, 5.2, 2), (5.4, 1.2, 6.5, 7.8, 2), (2.0, 1.2, 1.2, 2.4, 2)], WHITE, case=brown)
    b += stack(5.0, 4.4, 9.7, 11.0, "#d5cfc2", 1.1, .6) + pipes([(-.06, .3), (11.26, .3)], 6.7, brown) + [q for k in range(6) for q in cypress(-3.0, 9.4 - 2.2 * k, 1.5, 3.2, ("#4f8a34", "#5b983e", "#467c2e"))] + spruce(-2.6, 6.4, 3.4, 7.0, "#3f6250") + spruce(-4.4, 9.4, 3.2, 6.6, "#466a56")
    put("237779783", "Biały dom z zadaszonym balkonem, ul. Sasankowa 2", "a tall house in white level siding at the corner of Sasankowa and Zawilcowa: solar heaters on the gable and rows of brown-framed windows in three storeys on both sides. The back is guessed, for spruces hide it.",
        [22.9950237, 53.8348540], 11.2, 10.3, colors(white, tile, WHITE, "#b5b0a4", door=brown, chimney="#d5cfc2"), b, cap=[1, 10, 1, 8], seen="the front and both sides")
    F, L, R = wall(5.6), left(6.0), side(5.6, 6.0)
    b = [slab(0, 5.6, 0, 6.0, LOW, 2.95, white), slab(-.15, 5.8, -.15, 6.0, 2.95, 3.15, "#d9d4c6")] + [q for q, n in ((F, 5.6), (L, 6.0), (R, 6.0)) for q in joints(q, 0, n, [.2 * k for k in range(1, 15)], joint, .012, .018)]
    b += [on(F, 1.4, 4.7, .05, 2.4, open_, out=.03), on(F, 1.28, 4.82, 2.4, 2.54, brown, out=.06), on(F, 1.28, 1.4, .05, 2.4, brown, out=.06), on(F, 4.7, 4.82, .05, 2.4, brown, out=.06)] + lit(R, [(2.2, .9, 1.4, 2.2, 2), (4.4, .9, 1.4, 2.2, 2)], WHITE, case=brown)
    b += grid(((0, -.05), (5.6, -.05)), 0, 5.6, 3.15, 1.0, "pales", brown) + grid(((-.05, 6.0), (-.05, 0)), 0, 6.0, 3.15, 1.0, "pales", brown) + [slab(5.6, 5.68, 0, 6.0, 3.15, 4.15, "#6a4a3e")] + [slab(.1 + .5 * k, .5 + .5 * k, -.3, -.12, 3.2, 3.5, ("#b03a4a", "#5d8a40")[k % 2]) for k in range(11)]
    b += slope(-.5, 6.2, -.7, 5.95, 4.95, 6.0, tile, "#6a443a", over=(0, 0), step=.4) + [slab(-.5, 6.2, -.76, -.68, 4.75, 5.0, brown)] + [slab(t, t + .14, d, d + .14, 3.15, 4.95 + .16 * d, brown) for t in (0, 5.45) for d in (0, 2.9)] + [slab(2.7, 2.84, 0, .14, 3.15, 4.95, brown)] + [slab(0, 5.6, 0, .14, 4.75, 4.95, brown)]
    b += slope(-1.9, 0, .1, 3.4, 2.2, 2.55, tile, over=(0, 0)) + [slab(-1.8, -1.68, .2, .32, 0, 2.2, brown), slab(-1.0, 0, 1.6, 1.7, 0, 2.2, brown)] + clump(4.9, -2.4, 3.6, 4.6, "#5a8a34", "#689a40")
    put("bdot-548c1c05-48c1-4e01-926d-763731c9a270", "Garaż z zadaszonym tarasem przed białym domem, ul. Sasankowa 2", "the part before the white house: an open garage in the same white siding, six metres deep, and on it a terrace with flower boxes behind a railing under a long brown tiled roof on timber posts; a small porch leans on its left side and a big thuja stands at the right corner. The windows of the right side, behind a trampoline, are guessed.",
        [22.9950433, 53.8347975], 5.6, 6.0, colors(white, tile, WHITE, "#b5b0a4", door=brown), b, cap=[1, 4.6, 1, 5], seen="the front and the right side")


def partyzantow(street):
    """The grey-green house among the blocks on Osiedlowa and the new wing behind the orange house on Partyzantów."""
    put = writer(street, "ulica Osiedlowa", "2023-10")
    pale, green, rib, brown = "#aeb8b2", "#4d5f58", "#42534c", "#5a463c"
    F, L, R, B, K = wall(9.3), left(11.9), side(9.3, 11.9), back(9.4, 11.9), wall(12.2, 4.6, 9.3)
    b = [body([(0, LOW), (9.3, LOW), (9.3, 6.45), (6.0, 7.3), (4.4, 8.05), (0, 4.2)], 0, 11.9, pale), body([(9.2, LOW), (12.2, LOW), (12.2, 3.75), (9.2, 4.7)], 4.6, 8.1, pale)]
    b += slope(-.7, 4.5, -.7, 12.3, 3.6, 8.2, green, rib, axis="t", over=(0, 0), step=.4, thick=.14) + slope(4.5, 9.9, -.7, 12.3, 8.2, 6.2, green, rib, axis="t", over=(0, 0), step=.4, thick=.14) + slope(9.2, 12.6, 4.3, 8.4, 4.75, 3.65, green, rib, axis="t", over=(0, 0), step=.4) + slope(-.7, 4.5, -.78, -.7, 3.35, 7.95, brown, axis="t", over=(0, 0), thick=.36) + slope(4.5, 9.9, -.78, -.7, 7.95, 5.95, brown, axis="t", over=(0, 0), thick=.36)
    b += lit(F, [(4.0, 1.15, 4.9, 6.2, 2), (1.7, .4, 5.0, 5.5, 1), (4.15, .4, 7.0, 7.35, 1), (7.4, 1.3, 4.6, 5.9, 2), (2.4, 1.5, 1.3, 2.7, 3), (6.6, 1.5, 1.3, 2.7, 3)], WHITE) + [on(F, a, a + .42, 4.85, 6.25, brown, out=.07) for a in (2.95, 4.65)]
    b += windows(L, 3, 11.9, 1.2, 1.3, 2.6, WHITE) + lit(R, [(2.2, 1.2, 1.3, 2.6, 2), (2.2, 1.2, 4.2, 5.5, 2), (10.2, 1.2, 4.2, 5.5, 2)], WHITE) + leaf(K, 1.5, .95, .3, 2.4, brown) + lit(((12.2, 4.6), (12.2, 8.1)), [(1.75, 1.0, 1.3, 2.4, 2)], WHITE) + lit(B, [(2.4, 1.2, 1.3, 2.6, 2), (6.8, 1.2, 1.3, 2.6, 2), (4.6, 1.2, 4.6, 5.9, 2)], WHITE) + stack(3.6, 4.0, 7.2, 9.0, "#7a5a50", .9, .6, pattern="brick")
    b += [slab(-3.0, 9.4, -4.2, -3.4, 0, 1.9, "#4f6a34")] + [q for k in range(9) for q in clump(-2.4 + 1.4 * k, -3.8, 1.9, 2.3 + .2 * (k % 3), "#5a7a3a", "#688a44")] + clump(6.6, -1.8, 3.0, 3.6, "#4f7034", "#5d8040")
    put("908041292", "Szarozielony dom między blokami, ul. Osiedlowa 8", "a grey-green house left among blocks of flats: a broad gable whose right side is raised, bottle-green sheet, a window with brown shutters and a tiny one under the peak. A tall hedge hides the ground floor, which is guessed with the right annex, the sides and the back.",
        [22.9835381, 53.8374755], 12.2, 11.9, colors(pale, green, WHITE, "#8f968f", door=brown, chimney="#7a5a50"), b, cap=[1, 8, 1, 11], seen="the upper part of the gable")

    put = writer(street, "ulica Partyzantów", "2024-08")
    white, orange, steel, rib, dark = "#eceae6", "#c9573f", "#5a686c", "#4d5a5e", "#3c4448"
    F, L, B, G, K, R = wall(6.6, 2.6, 2.0), ((2.0, 13.5), (2.0, 2.6)), back(6.6, 13.5, 2.0), wall(17.7, 0, 6.6), back(17.7, 13.5, 6.6), side(17.7, 13.5)
    b = [across(2.0, 6.7, [(2.6, LOW), (13.5, LOW), (13.5, 5.2), (9.2, 7.95), (2.6, 3.9)], white), extrude((1.8, 0), (2.1, 0), [(2.5, LOW), (13.6, LOW), (13.6, 5.6), (9.2, 8.35), (2.5, 4.3)], white), body([(6.6, LOW), (17.7, LOW), (17.7, 4.7), (12.5, 8.0), (6.6, 4.6)], 0, 13.5, orange), across(12.5, 17.65, [(5.6, LOW), (12.6, LOW), (12.6, 5.6), (9.2, 7.75), (5.6, 5.6)], orange)]
    b += slope(2.1, 7.2, 2.2, 9.2, 3.7, 8.05, steel, rib, over=(0, 0), step=.5, thick=.12) + slope(2.1, 7.2, 9.2, 13.9, 8.05, 5.0, steel, rib, over=(0, 0), step=.5, thick=.12) + slope(6.2, 12.5, 0, 13.9, 4.4, 8.1, steel, rib, axis="t", over=(0, 0), step=.5, thick=.12) + slope(12.5, 18.2, 0, 13.9, 8.1, 4.45, steel, rib, axis="t", over=(0, 0), step=.5, thick=.12) + slope(12.5, 18.1, 5.2, 9.2, 5.4, 7.85, steel, rib, over=(0, 0), step=.5, thick=.12) + slope(12.5, 18.1, 9.2, 13.0, 7.85, 5.4, steel, rib, over=(0, 0), step=.5, thick=.12)
    b += slope(4.4, 5.3, 5.6, 6.8, 5.98, 6.73, "#d0d8dc", over=(0, 0), thick=.07) + [q for t in (3.4, 5.0) for q in slope(t, t + .8, 10.6, 11.7, 7.32, 6.6, "#d0d8dc", over=(0, 0), thick=.07)] + leaf(F, 4.15, .85, .15, 2.5, "#5a666c", dark, ((.1, .9, .05, .95),)) + pipes([(2.3, 2.52)], 3.8, dark) + [slab(2.6, 6.2, 2.62, 2.7, 4.32, 4.5, dark)]
    b += lit(R, [(2.2, 1.2, 1.0, 2.6, 2), (9.1, 1.3, 1.0, 2.6, 2), (9.1, 1.2, 4.5, 5.9, 2)], dark) + lit(K, [(3.0, 1.3, 1.0, 2.5, 2), (7.4, 1.3, 1.0, 2.5, 2), (5.3, 1.3, 4.4, 5.8, 2)], dark) + lit(B, [(2.4, 1.6, .9, 2.4, 2)], dark) + stack(8.0, 8.2, 5.1, 8.6, "#3f4448", .9, .7)
    put("1106006086", "Nowe skrzydło za pomarańczowym domem, ul. Partyzantów 1", "the new part behind the orange corner house: a white wing whose left gable is one plain wall standing up over the roof, as the picture shows, a front with nothing but a narrow glazed door in the corner, and a taller orange part under the same steel-grey seamed roof with roof windows. The orange house hides the rest, so the right side and the back are guessed.",
        [22.9895843, 53.8479816], 17.7, 13.5, colors(orange, steel, dark, "#a39c94", door=dark, chimney="#3f4448"), b, cap=[7.5, 17, 1, 12.5], seen="the white wing, its left gable and the roofs")


def pensjonatowa(street):
    """The house behind thujas on Pensjonatowa, the wood store on Proletariacka, the garden house on Rybacka and the green-roofed garage off Prądzyńskiego."""
    put = writer(street, "ulica Pensjonatowa", "2024-08")
    white, tile, rib, brown, brick, plinth = "#e4e4da", "#6a5a52", "#5b4c45", "#5a3c30", "#a5653f", "#6e4a3c"
    F, G, L, R, B = wall(3.9, 2.5), wall(8.7, 1.1, 9.1), ((0, 11.1), (0, 2.5)), ((17.8, 1.1), (17.8, 10.0)), back(17.8, 10.0, 9.2)
    b = [slab(0, 6.7, 2.5, 11.1, LOW, 3.6, white), slab(6.6, 9.2, 2.1, 8.7, LOW, 3.6, white), slab(9.1, 17.8, 1.1, 10.0, LOW, 3.6, white), slab(3.9, 4.2, 0, .3, LOW, 3.3, white), slab(6.3, 6.6, 0, .3, LOW, 3.3, white)]
    b += [tent([(-.6, 1.9), (8.4, 1.9), (8.4, 11.7), (-.6, 11.7)], [(3.9, 5.2), (3.9, 9.4)], 3.45, 6.7, tile, under=brown), tent([(8.5, .5), (18.4, .5), (18.4, 10.6), (8.5, 10.6)], [(13.3, 4.6), (13.5, 6.4)], 3.45, 6.75, tile, under=brown), tent([(3.4, -.5), (7.1, -.5), (7.1, 5.0), (3.4, 5.0)], [(5.25, 1.4), (5.25, 5.0)], 3.25, 4.9, tile, under=brown)] + slope(4.0, 13.2, 3.0, 5.6, 4.4, 6.4, tile, rib, over=(0, 0), step=.35) + slope(4.0, 13.2, 5.6, 8.2, 6.4, 4.4, tile, rib, over=(0, 0), step=.35)
    b += gable_bay(12.4, 15.8, 1.6, 4.6, 3.7, 5.35, 6.45, white, tile, rib, over=.4, trim=brown) + lit(wall(3.4, 1.6, 12.4), [(1.7, 1.25, 4.35, 5.5, 2)], brown)
    b += lit(G, [(2.8, 1.0, .9, 2.4, 1), (6.4, 1.3, .9, 2.4, 2)], brown) + leaf(wall(9.1, 2.5, 6.7), 1.2, 1.1, .15, 2.3, brown) + lit(F, [(1.9, 1.5, .9, 2.4, 2)], brown) + foot((F, G, L, R, B), .35, plinth) + stack(6.4, 5.6, 6.0, 7.3, brick, 1.0, .6, pattern="brick") + stack(12.6, 5.0, 6.4, 7.6, brick, .9, .6, pattern="brick") + pipes([(9.25, 1.0)], 3.4, brown)
    b += lit(R, [(2.4, 1.3, .9, 2.4, 2), (6.4, 1.3, .9, 2.4, 2)], brown) + lit(L, [(2.4, 1.3, .9, 2.4, 2), (6.0, 1.3, .9, 2.4, 2)], brown) + lit(B, [(2.4, 1.8, .1, 2.4, 2), (6.2, 1.3, .9, 2.4, 2)], brown) + lit(back(6.7, 11.1), [(3.3, 1.6, .9, 2.4, 2)], brown)
    b += [q for k in range(9) for q in cypress(20.6 + .15 * k, -7.6 + 1.35 * k, 1.35, 3.9 + .3 * (k % 3), ("#3f6a34", "#4a763c", "#38602e"))] + spruce(14.8, -3.4, 1.9, 2.3, "#5a7a74")
    put("978800806", "Dom za szpalerem żywotników, ul. Pensjonatowa 17", "a broad white house of one floor under two hipped roofs of brown tiles joined by a ridge, a small gable with a window over the front, brown window frames and a recessed door between two pillars. A row of tall thujas hides the right side and a big blue spruce the left wing; both are guessed with the back.",
        [22.9204414, 53.8658298], 17.8, 11.1, colors(white, tile, brown, plinth, door=brown, chimney=brick), b, cap=[1, 6, 3, 10], seen="the middle of the front")

    put = writer(street, "ulica Proletariacka", "2024-09")
    dark, tones, roof, rib, red = "#4a2e24", ("#5a3428", "#502d22", "#643b2e"), "#5f5a5c", "#524d4f", "#8a4a3a"
    F, B, L = wall(4.9, 1.0), back(8.3, 7.9), left(7.9)
    b = [slab(2.1, 4.8, 1.0, 7.8, LOW, 2.75, dark), slab(0, .12, 1.0, 7.8, LOW, 2.75, dark), slab(0, 4.9, 7.7, 7.9, LOW, 3.4, dark), slab(4.9, 8.3, 4.6, 7.9, LOW, 2.35, dark)] + slope(-.2, 5.2, -.4, 7.9, 2.7, 3.6, roof, rib, over=(0, 0), step=.3) + slope(5.2, 8.4, 1.9, 7.9, 2.05, 2.9, roof, rib, over=(0, 0), step=.3)
    b += [slab(t, t + .2, .05, .25, 0, 2.65, "#6a4032") for t in (.05, 2.0, 4.65)] + [slab(0, 4.85, .08, .24, 2.45, 2.68, "#5a3428")] + plankdoor(F, 3.3, 2.2, .05, 2.4, tones, leaves=2, out=.05) + [slab(.4 + .32 * k, .68 + .32 * k, 5.6, 6.6, .05 + .28 * j, .3 + .28 * j, ("#a08058", "#8a6a4c", "#b0906a")[(k + j) % 3]) for k in range(5) for j in range(5)]
    b += grid(wall(3.2, 3.4, 5.0), 0, 1.6, .1, 1.8, "pales", dark) + [slab(5.0, 6.6, 3.45, 4.6, 0, .95, dark)] + slope(4.9, 6.7, 2.4, 3.6, 1.95, 2.15, "#9aa3a6", over=(0, 0))
    b += [slab(6.7, 8.1, 1.2, 2.6, LOW, 1.85, "#5a3428")] + levels(((8.1, 1.2), (8.1, 2.6)), 0, 1.4, .05, 1.85, ("#4f3026", "#5a3a2e"), wide=.14) + [body([(6.7, 1.85), (8.1, 1.85), (7.4, 2.6)], 1.2, 2.6, "#8a4a34")] + slope(6.45, 7.4, 1.0, 2.8, 1.62, 2.65, red, "#7a3f30", axis="t", over=(0, 0), step=.2) + slope(7.4, 8.35, 1.0, 2.8, 2.65, 1.62, red, "#7a3f30", axis="t", over=(0, 0), step=.2) + plankdoor(wall(8.1, 1.2, 6.7), .55, .8, .05, 1.75, ("#8a4a30", "#7d4229"))
    b += planks(B, 0, 8.3, .05, 2.3, tones) + planks(L, 0, 6.9, .05, 2.6, tones) + clump(-.4, -2.4, 3.2, 3.0, "#8a9a4c", "#7a8a40") + clump(1.7, -1.0, 1.4, 1.5, "#4f7034", "#5d8040")
    put("gugik-762943-671164", "Wiata z drewnianą bramą i budką, ul. Proletariacka", "a yard shelter of dark brown boards under one sheet slope on posts, a pair of plank gates in it, a lower wood store beside it and a tiny hut with a red peaked roof. The back and the left side are guessed; behind it stands a neighbour's bare wall of blocks.",
        [22.9981474, 53.8384178], 8.3, 7.9, colors(dark, roof, "#6a4032", "#6a5a50", door="#5a3428"), b, cap=[2.2, 4.7, 1.2, 7], seen="the front")

    put = writer(street, "ulica Rybacka", "2024-09")
    grey, tar, rib, pine, plum, brick = "#b9b1ab", "#5d5a62", "#504d55", "#c98f58", "#8a8288", "#7a3f38"
    F, G, L, R, B = wall(9.0, 0, 3.8), wall(3.8, 4.9), ((0, 14.3), (0, 4.9)), side(9.0, 14.3), back(9.0, 14.3)
    b = [slab(3.8, 9.0, 0, 5.0, LOW, 4.35, grey), across(0, 9.0, [(4.9, LOW), (14.3, LOW), (14.3, 4.2), (9.1, 8.85), (4.9, 5.0)], grey), slab(3.7, 9.1, -.1, 4.9, 4.35, 4.5, "#8a858c")]
    b += slope(-.3, 9.3, 4.7, 9.1, 4.85, 8.95, tar, rib, over=(0, 0), step=.5, thick=.12) + slope(-.3, 9.3, 9.1, 14.7, 8.95, 3.95, tar, rib, over=(0, 0), step=.5, thick=.12) + [slab(2.6, 6.2, 5.4, 8.6, 4.6, 7.15, grey)] + slope(2.35, 6.5, 5.0, 9.0, 7.15, 8.95, plum, "#7c747a", over=(0, 0), step=.4, thick=.1)
    b += lit(wall(6.2, 5.4, 2.6), [(1.9, 1.9, 5.15, 6.75, 3)], WHITE) + grid(((3.8, .05), (9.0, .05)), 0, 5.2, 4.5, .95, "boards", pine) + grid(((8.95, 0), (8.95, 4.9)), 0, 4.9, 4.5, .95, "boards", pine) + grid(((3.85, 4.9), (3.85, 0)), 0, 4.9, 4.5, .95, "boards", pine)
    b += lit(F, [(1.4, 1.1, 2.3, 3.6, 2), (3.7, 1.6, 2.2, 3.6, 2)], WHITE) + leaf(G, 2.2, .95, .3, 2.4, "#6a4a3c") + pipes([(8.85, -.08)], 4.3, "#8a4a42") + stack(4.3, 9.1, 8.6, 9.9, brick, .9, .6, pattern="brick") + lit(R, [(2.5, 1.2, 2.2, 3.6, 2), (7.4, 1.2, 2.2, 3.6, 2), (9.3, 1.2, 5.6, 6.9, 2)], WHITE) + lit(L, [(5.2, 1.2, 5.6, 6.9, 2), (3.0, 1.2, 1.4, 2.7, 2), (7.0, 1.2, 1.4, 2.7, 2)], WHITE) + windows(B, 3, 9.0, 1.2, 1.4, 2.7, WHITE)
    b += [q for k in range(7) for q in clump(-3.0 + 2.1 * k, -4.6 + .3 * (k % 2), 2.8, 3.0 + .5 * (k % 3), "#5d7a3c", "#6d8a48")] + tree(-2.6, .6, 4.6, 1.2, 8.2) + tree(12.6, -2.4, 4.2, 1.0, 7.0, ("#7d9a5a", "#8aa868", "#6f8c4e"))
    put("245948036", "Dom w zieleni z tarasem z jasnych desek, ul. Rybacka 20", "a grey house half lost behind climbing plants: a flat-roofed front part carries a terrace with a rail of fresh level boards, behind it a dark tarred gable roof along the street with a wide dormer under its own slope and a brick chimney. The ground floor, the sides and the back are guessed.",
        [22.9868109, 53.8447362], 9.0, 14.3, colors(grey, tar, WHITE, "#8a8480", door="#6a4a3c", chimney=brick), b, cap=[1, 8, 5.5, 13.5], seen="the upper part of the front")

    put = writer(street, "ulica Generała Ignacego Prądzyńskiego and ulica Rysia", "2019-06")
    brick, orange, green, rib, zinc = "#a8604c", ("#c07848", "#b06c3f", "#cc8654"), "#7d978c", "#6d877c", "#a9adb0"
    F, L, R, B = wall(7.4), left(9.2), side(7.4, 9.2), back(7.4, 9.2)
    b = gable(0, 7.4, 0, 9.2, 2.95, 5.85, 2.95, 3.7, brick, green, rib, f=.5, k=.3, l=.55, r=.55, step=.35, trim="#8fae98") + joints(F, 1.0, 6.4, [3.05 + .2 * k for k in range(4)], "#955442", .015, .02) + lit(F, [(3.7, .75, 3.7, 4.55, 1)], "#5a4438")
    b += slope(-.4, 7.0, -1.3, 0, 2.35, 2.85, zinc, "#9a9ea1", over=(0, 0), step=.4) + [slab(t, t + .14, -1.2, -1.06, 0, 2.4, "#a0583e") for t in (2.5, 5.0, 6.8)] + [on(F, .1, 2.45, .05, 2.3, "#e4e4e0", out=.05), on(F, .1, 2.45, 1.75, 2.3, "#9aa0a4", out=.06)] + joints(F, .1, 2.45, [.45, .9, 1.35], "#c9c9c4", .065, .02)
    b += planks(F, 2.6, 7.3, .05, 2.4, orange, wide=.2) + lit(F, [(5.6, 1.1, 1.05, 2.15, 2)], "#a0583e", out=.06, glass="#d08a50") + leaf(F, 3.6, .95, .05, 2.1, "#8a4a34") + grid(((2.5, -1.15), (6.9, -1.15)), 0, 4.4, 0, 1.0, "pales", "#a0583e")
    b += lit(R, [(2.6, 1.1, 1.0, 2.1, 2), (6.4, 1.1, 1.0, 2.1, 2)], "#5a4438") + lit(L, [(2.6, 1.1, 1.0, 2.1, 2), (6.4, 1.1, 1.0, 2.1, 2)], "#5a4438") + lit(B, [(3.7, 1.2, 1.0, 2.2, 2), (3.7, .9, 3.6, 4.6, 2)], "#5a4438") + clump(8.6, -1.6, 2.4, 2.0, "#6d9a48", "#7daa55")
    put("629977946", "Domek z zielonym dachem przy lesie, ul. Rysia 8", "a small garden house with a garage: a brick-red gable with a little window under a grey-green roof with pale green verges, a sheet awning along the front over a white garage door and orange boards. It is seen from Prądzyńskiego between two old trees, one of which hides the middle; the other sides are guessed.",
        [22.9911130, 53.8318748], 7.4, 9.2, colors(brick, green, "#5a4438", "#9a8a7c", door="#8a4a34"), b, cap=[1, 6.4, 1, 8.2], seen="the gable towards Prądzyńskiego")


def sajenek(street):
    """The steep-roofed cabin at Sajenek, the green house on Obrońców Westerplatte, a workshop behind Wrzosowa and two open sheds."""
    put = writer(street, "ulica Sajenek", "2013-05")
    plank, tones, red, rib, green, dark = "#8a6a56", ("#8a6a56", "#7d5f4c", "#977662"), "#c03a4a", "#a83040", "#3f7a68", "#3a302a"
    F, G, L, R, B = wall(8.3, 0, 1.4), wall(8.3, 1.4, 1.4), ((1.4, 9.5), (1.4, 0)), ((8.3, 0), (8.3, 9.5)), back(9.0, 14.4)
    b = [body([(1.4, LOW), (8.3, LOW), (8.3, 2.7), (1.4, 2.7)], 0, 9.5, plank), body([(1.5, 2.65), (8.2, 2.65), (4.85, 7.8)], 1.4, 14.2, dark), body([(0, LOW), (9.0, LOW), (9.0, 2.2), (0, 2.2)], 9.5, 14.4, plank), body([(1.0, 2.15), (8.0, 2.15), (6.4, 5.5), (3.3, 5.5)], 9.6, 14.3, plank)]
    b += slope(.95, 4.85, -.7, 14.7, 2.15, 8.05, red, rib, axis="t", over=(0, 0), step=.3) + slope(4.85, 8.75, -.7, 14.7, 8.05, 2.15, red, rib, axis="t", over=(0, 0), step=.3) + slope(7.9, 9.6, 9.2, 14.7, 3.2, 1.9, red, rib, axis="t", over=(0, 0), step=.3) + slope(-.6, 1.6, 9.2, 14.7, 1.9, 3.2, red, rib, axis="t", over=(0, 0), step=.3)
    b += planks(F, 0, 6.9, .05, 1.0, tones, wide=.2) + [on(F, 0, 6.9, 2.35, 2.68, "#75594a", out=.04)] + [q for k in range(5) for s in [.75 + 1.35 * k] for q in lit(F, [(s, 1.15, 1.05, 2.25, 4)], WHITE, out=.05) + joints(F, s - .55, s + .55, [1.44, 1.84], WHITE, .1, .045)]
    b += [slab(1.4, 8.3, 0, 1.4, 2.66, 2.76, "#7d5f4c")] + grid(((1.7, .05), (8.0, .05)), 0, 6.3, 2.76, .95, "boards", green) + leaf(wall(8.3, 1.4, 1.4), 3.45, 1.1, 2.8, 4.7, "#5a463a")
    b += lit(R, [(2.2, 1.1, 1.0, 1.9, 3), (6.4, 1.1, 1.0, 1.9, 3)], WHITE) + lit(((9.0, 9.5), (9.0, 14.4)), [(2.4, 1.1, .9, 1.8, 3)], WHITE) + lit(L, [(3.0, 1.1, 1.0, 1.9, 3), (6.8, 1.1, 1.0, 1.9, 3)], WHITE) + lit(((0, 14.4), (0, 9.5)), [(2.4, 1.1, .9, 1.8, 3)], WHITE) + lit(B, [(3.0, 1.1, .9, 2.0, 2), (4.5, 1.2, 3.2, 4.4, 2)], WHITE) + leaf(B, 6.4, .9, .1, 2.0, "#5a463a") + stack(6.0, 5.6, 6.4, 8.5, "#d9d4ca", .6, .6)
    b += [slab(1.2 + 7.2 * k, 1.34 + 7.2 * k, -.5, -.36, 0, 2.2, "#75594a") for k in (0, 1)] + lane((-5.0, -6.0), (11.0, -6.4), "pales", "#8a8478", None, None, 1.5, 2.6) + clump(9.8, .6, 2.4, 2.6, "#8fae58", "#9fbc68")
    put("896718698", "Domek ze stromym czerwonym dachem, Sajenek 44", "a timber cabin among birches: a very steep raspberry-red sheet roof that comes down almost to the ground, an open loft behind a green balustrade in the gable, under it a band of windows with many small white panes; the rear is wider, with its own low slopes. Seen in May 2013 through leaves. The left side and the back are guessed.",
        [23.0915276, 53.8375132], 9.0, 14.4, colors(plank, red, WHITE, "#7a7268", door="#5a463a", chimney="#d9d4ca"), b, cap=[2, 7.7, 2, 9], seen="the front and the right slope")

    put = writer(street, "ulica Obrońców Westerplatte", "2024-09")
    mint, ochre, rim, lid, iron, white = "#a5cfb0", "#cba46c", "#b98f68", "#54504e", "#3a3836", "#e9e9e4"
    F, L, R, B = wall(8.3), left(8.3), side(8.3, 8.3), back(8.3, 8.3)
    b = [slab(0, 8.3, 0, 8.3, 2.7, 9.2, mint), slab(0, 8.3, 0, 8.3, LOW, 2.7, ochre), tent([(-.6, -.6), (8.9, -.6), (8.9, 8.9), (-.6, 8.9)], [(4.0, 4.15), (4.3, 4.15)], 9.05, 10.6, lid, under="#6a5a50"), on(L, 0, 8.3, 0, 9.1, white, out=.02)]
    b += [on(q, a, a + .42, 2.7, 9.1, rim, out=.03) for q, w in ((F, 8.3), (B, 8.3), (R, 8.3)) for a in (0, w - .42)] + lit(F, [(5.9, 1.4, 3.6, 5.1, 2), (5.9, 1.4, 6.7, 8.2, 2)], WHITE, case=rim, wide=.28) + [q for y in (2.95, 5.95) for q in leaf(F, 2.3, 1.8, y, y + 2.1, "#8f9a9e", WHITE, ((.04, .48, .3, .95), (.52, .96, .05, .95))) + [on(F, 1.05, 1.35, y, y + 2.35, rim, out=.03), on(F, 3.25, 3.55, y, y + 2.35, rim, out=.03), on(F, 1.35, 3.25, y + 2.15, y + 2.35, rim, out=.03)]]
    b += deck(-.15, 4.2, 2.95, 1.15, "iron", iron, "#4a4644") + deck(-.15, 4.2, 5.95, 1.15, "iron", iron, "#4a4644") + garage(F, 1.75, 2.1, 2.15, "#4a3430", "#3a2824") + lit(F, [(6.2, 1.15, 1.4, 2.2, 2)], "#4a3430") + pipes([(8.25, -.08), (4.15, -.08)], 9.0, iron)
    b += lit(R, [(2.8, .85, 3.7, 5.1, 1), (2.8, .85, 6.8, 8.2, 1), (6.0, .8, 4.2, 5.0, 1), (6.0, .8, 7.3, 8.1, 1)], WHITE, case=rim) + lit(R, [(2.0, .7, 1.2, 2.1, 1), (5.4, .7, 1.4, 2.1, 1)], "#4a3430") + lit(L, [(1.0, .6, 1.2, 2.0, 1)], "#4a3430")
    b += lit(B, [(6.4, 1.4, 6.7, 8.2, 2), (6.4, 1.4, 3.7, 5.1, 2)], WHITE, case=rim) + leaf(B, 4.4, .85, 5.95, 8.1, "#8f9a9e", WHITE, ((.12, .88, .06, .94),)) + leaf(B, 4.4, .85, 2.95, 5.0, "#5a3a30") + lit(B, [(2.2, 1.2, 1.2, 2.2, 2)], WHITE) + [slab(.2, 8.1, 8.3, 9.4, 5.75, 5.95, "#4a4644"), slab(2.0, 8.1, 8.3, 9.4, 2.75, 2.95, "#4a4644")] + grid(((8.1, 9.35), (.2, 9.35)), 0, 7.9, 5.95, .95, "iron", iron) + grid(((8.1, 9.35), (2.0, 9.35)), 0, 6.1, 2.95, .95, "iron", iron)
    b += stack(3.4, 4.6, 9.9, 11.4, "#a5503c", 1.0, .6, pattern="brick") + [slab(1.6 + .1 * j, 5.6 - .15 * j, -3.4, -2.2, .1 + .25 * j, .33 + .25 * j, ("#a59a8c", "#b5a898")[j % 2]) for j in range(5)] + slope(.7, 2.7, -3.6, -2.5, 1.55, 2.1, "#4a403c", over=(0, 0)) + slope(.7, 2.7, -2.5, -1.4, 2.1, 1.55, "#4a403c", over=(0, 0)) + [slab(.8, .95, -2.6, -2.4, 0, 2.0, "#8a5a3c"), slab(2.4, 2.55, -2.6, -2.4, 0, 2.0, "#8a5a3c")]
    b += [q for k in range(5) for q in cypress(-2.4, 1.0 + 1.6 * k, 1.4, 5.6 + .4 * (k % 2), ("#3f6a34", "#4a763c", "#38602e"))]
    put("439564765", "Miętowa kostka z balkonami, ul. Obrońców Westerplatte 22", "a cube of three storeys, mint green above an ochre base, with ochre bands round the windows and at the corners, wrought balconies one above the other at the front and wider ones at the back, a brown garage door and a pile of firewood under a small roof. The left wall is plain white with a single cellar window, as the picture from Sasankowa of June 2019 shows. A blurred patch hides the right rear corner.",
        [22.9934906, 53.8350763], 8.3, 8.3, colors(mint, lid, WHITE, "#b5905c", door="#4a3430", chimney="#a5503c"), b, cap=[1, 7.3, 1, 7.3], seen="all four sides")

    put = writer(street, "ulica Wrzosowa", "2024-08")
    block, joint, zinc, gate_, concrete = "#dcdcd8", "#b5b5b0", "#b9c2c6", "#5a2c26", "#a39c92"
    F, G, L, R, B, K = wall(5.0, .05), wall(9.2, 1.0, 5.0), left(12.4), side(9.1, 10.8), back(8.8, 10.8, 3.8), back(3.8, 12.4)
    b = [across(0, 5.0, [(0, LOW), (12.4, LOW), (12.4, 4.85), (5.5, 6.1), (0, 5.1)], block), across(4.95, 9.1, [(1.0, LOW), (10.8, LOW), (10.8, 5.1), (5.5, 6.1), (1.0, 5.25)], block)] + slope(-.3, 9.3, -.4, 5.5, 5.05, 6.15, zinc, "#a5aeb2", over=(0, 0), step=.5) + slope(-.3, 9.0, 5.5, 12.7, 6.15, 4.8, zinc, "#a5aeb2", over=(0, 0), step=.5)
    b += blockwork(F, 0, 5.0, 2.95, 5.0, joint, .25, .5, .015) + [on(F, 0, 5.0, 2.55, 2.9, concrete, out=.06), on(F, 0, 5.0, 0, 2.55, "#cfcdc6", out=.02)] + lit(F, [(2.6, 2.0, 3.55, 4.95, 3)], WHITE) + [on(F, 1.2, 3.85, .05, 2.3, gate_, out=.05), on(F, 2.5, 2.56, .05, 2.3, "#42201c", out=.065)] + lit(F, [(3.15, 1.1, 1.75, 2.15, 2)], "#42201c", out=.07)
    b += lit(G, [(2.1, 1.4, 3.5, 4.9, 2)], WHITE) + blockwork(L, 0, 12.4, .1, 4.8, joint, .25, .5, .012) + lit(L, [(4.0, 1.2, 3.5, 4.7, 2), (8.6, 1.2, 3.5, 4.7, 2)], WHITE) + lit(R, [(3.0, 1.2, 3.5, 4.7, 2), (7.4, 1.2, 3.5, 4.7, 2)], WHITE) + lit(B, [(2.4, 1.2, 3.4, 4.6, 2)], WHITE) + lit(K, [(1.9, 1.2, 3.2, 4.4, 2)], WHITE) + tree(-.9, -1.9, 3.2, 1.0, 5.6, ("#4f6a38", "#5d7a44", "#435c30"))
    put("440236315", "Budynek z bloczków z bramą garażową, ul. Wrzosowa 39", "a yard building at the end of a passage: bare white blocks under pale sheet, a white window of three lights upstairs and a dark red gate below. A tree and the house in front hide its edges, so the right half, the sides and the back are guessed.",
        [22.9624761, 53.8519756], 9.2, 12.4, colors(block, zinc, WHITE, concrete, door=gate_), b, cap=[1, 8, 1.5, 10], seen="the middle of the front")

    put = writer(street, "ulica Szkolna", "2024-09")
    old, tones, sheet, roof = "#5d5650", ("#5d5650", "#524c46", "#69615a"), "#a5a9ab", "#7a736c"
    F, B = wall(14.5), back(11.2, 4.7)
    b = [slab(t, t + .16, .05, .21, 0, 2.85, "#6a5a4c") for t in (.05, 2.4, 4.8, 7.2, 9.6, 12.0, 14.2)] + [slab(0, 14.4, .06, .2, 2.7, 2.88, "#4a403a"), slab(0, 11.2, 4.5, 4.7, 0, 2.1, old), slab(0, .15, .1, 4.7, 0, 2.2, old)] + [slab(t, t + .1, .3, 4.6, 0, 2.1, old) for t in (2.4, 4.8, 7.2, 9.6)] + [extrude((11.2, 4.7), (14.4, .1), [(0, 0), (.12, 0), (.12, 2.1), (0, 2.1)], old)]
    b += slope(-.2, 11.2, -.35, 4.8, 2.95, 2.1, roof, "#6a645e", over=(0, 0), step=.6) + slope(11.2, 12.8, -.35, 2.4, 2.95, 2.5, roof, over=(0, 0)) + slope(12.8, 14.6, -.35, .9, 2.95, 2.74, roof, over=(0, 0)) + [on(F, .1, 14.2, .25, 1.35, sheet, out=.04)] + [on(F, .12 + .3 * k, .16 + .3 * k, .25, 1.35, "#8a9092", out=.055) for k in range(47)] + planks(B, 0, 11.2, .05, 2.0, tones)
    b += [slab(1.0 + 2.6 * k, 1.8 + 2.6 * k, 3.0, 4.0, .1, .9 + .2 * (k % 2), ("#7a6a58", "#6a625a")[k % 2]) for k in range(4)] + [q for k in range(9) for q in clump(-.5 + 1.8 * k, -3.0 - .5 * (k % 2), 2.0, .9, "#b5a878", "#a59a6a")]
    put("439610081", "Rozpadająca się szopa na pustej parceli, ul. Szkolna", "a long decaying shed at the back of an empty plot: open bays between grey posts under a sagging roof of tarred boards, the lower half closed with old corrugated sheet; dry grass before it. The back and the ends are guessed.",
        [22.9757574, 53.8442038], 14.5, 4.8, colors(old, roof, "#4a403a", "#6a645e"), b, cap=[1, 10.5, .8, 4], seen="the front")

    put = writer(street, "ulica Szpitalna", "2024-08")
    green, pale, roof, mesh, white = "#8fb08c", "#a9c0a4", "#7f858a", "#4f7a68", "#eceeee"
    F, B, R, L = wall(15.9), back(15.9, 3.6), side(15.9, 3.6), left(3.6)
    ring = [(.9 * c, .9 * s) for c, s in ((1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707))]
    b = [slab(12.2, 15.8, .1, 3.5, LOW, 2.4, green), slab(0, 15.9, 3.4, 3.6, LOW, 3.0, green), slab(.0, .15, .1, 3.5, LOW, 2.5, green)] + slope(-.2, 16.1, -.4, 3.7, 2.35, 3.15, roof, "#71777c", over=(0, 0), step=.4) + [slab(t, t + .12, .05, .17, 0, 2.35, mesh) for t in (.1, 3.1, 6.1, 9.1, 12.1)] + grid(F, .1, 12.1, .05, 1.9, "iron", mesh)
    b += [on(F, 13.1, 14.9, .05, 2.05, pale, out=.04), on(F, 13.98, 14.02, .05, 2.05, "#6f9070", out=.055)] + lit(B, [(3.0, .9, 1.8, 2.4, 2), (8.0, .9, 1.8, 2.4, 2), (13.0, .9, 1.8, 2.4, 2)], WHITE) + lit(R, [(1.8, .9, 1.4, 2.0, 2)], WHITE) + [prism([(5.8 + x, -3.6 + y) for x, y in ring], .5, 5.2, white), prism([(5.8 + .6 * x, -3.6 + .6 * y) for x, y in ring], 5.2, 5.5, "#dfe2e2"), slab(4.7, 6.9, -4.7, -2.5, 0, .2, "#a9a8a2")] + [slab(5.8 + x - .07, 5.8 + x + .07, -3.6 + y - .07, -3.6 + y + .07, .2, 1.0, "#c9cccc") for x in (-.5, .5) for y in (-.5, .5)]
    b += [slab(3.6, 4.0, -3.8, -3.4, 0, 4.4, "#c9cccc")] + lane((1.0, -6.0), (9.6, -6.0), "iron", mesh, None, None, 1.5, 2.6)
    put("996654570", "Wiata przy zbiorniku tlenu, szpital, ul. Szpitalna 12", "a long narrow shelter along the hospital wall: a grey sheet slope over green walls, a mesh screen in front of most of it and a closed room at the right end; before it stands the tall white oxygen tank inside a green fence. The back lies against the hospital yard and is guessed.",
        [22.9929637, 53.8512408], 15.9, 3.6, colors(green, roof, WHITE, "#7a9a78", door=pale), b, cap=[1, 15, .5, 3.2], seen="the front")


def szpitalna(street):
    """The red-roofed garages between Partyzantów and Szpitalna, a yard on Widłakowa, the graphite house on Wiśniowa and two garages."""
    put = writer(street, "ulica Partyzantów", "2024-08")
    red, rib, brick, joint, gate_, low = "#a8443c", "#953a33", "#d5cfc0", "#bcb5a4", ("#5e3028", "#542a23", "#6a382f"), "#c4bfb2"
    F, G, R, B, K = wall(14.6, 0, 5.0), wall(5.0), side(14.6, 5.9), back(14.6, 5.9, 7.1), back(7.1, 5.7, .8)
    b = [across(5.0, 14.6, [(0, LOW), (5.9, LOW), (5.9, 3.9), (0, 2.8)], brick), across(.4, 5.0, [(0, LOW), (5.7, LOW), (5.7, 2.2), (0, 2.45)], low), extrude((14.4, 0), (14.65, 0), [(3.0, LOW), (6.0, LOW), (6.0, 4.05), (3.0, 3.45)], "#c9c9c4")] + slope(4.6, 14.5, -.7, 5.9, 2.65, 3.95, red, rib, over=(0, 0), step=.35) + slope(.1, 4.7, -.3, 5.9, 2.5, 2.2, "#7a7672", over=(0, 0))
    b += [q for s, w in ((1.35, 2.1), (4.5, 2.7), (7.9, 2.8)) for q in plankdoor(F, s, w, .05, 2.3, gate_, leaves=2)] + blockwork(F, 0, 9.6, .1, 2.6, joint, .13, .3, .012) + blockwork(R, 0, 5.9, .1, 2.8, joint, .13, .3, .012) + [on(G, .9, 3.4, .05, 2.1, gate_[0], out=.05), on(G, 2.12, 2.18, .05, 2.1, "#3f201b", out=.065)]
    b += lit(R, [(4.4, .8, 1.7, 2.3, 2)], WHITE) + lit(B, [(2.2, .9, 1.9, 2.6, 2), (5.4, .9, 1.9, 2.6, 2)], WHITE) + lit(K, [(3.0, .9, 1.2, 1.9, 2)], WHITE) + clump(6.2, -3.6, 2.2, 2.0, "#6d8a48", "#5d7a3c")
    put("439600703", "Garaże pod czerwonym dachem, między Partyzantów a Szpitalną", "a row of garages of pale brick under one red sheet slope, three pairs of dark brown plank gates with braces, a lower flat part at the left end. The left end and the back are guessed.",
        [22.9893505, 53.8480872], 14.6, 5.9, colors(brick, red, WHITE, "#a39c90", door=gate_[0]), b, cap=[5.5, 14, 1, 5], seen="the front and the right end")

    put = writer(street, "ulica Widłakowa", "2019-06")
    pink, mauve, rust, rib, red, trim = "#a06a5e", "#a89a94", "#8a5a4e", "#79493e", "#7a3230", "#6a2c2a"
    F, G, L, R, B, K = wall(3.9), wall(7.2, 0, 3.9), left(13.4), side(16.9, 11.1), back(17.0, 11.1, 7.4), back(7.4, 13.7)
    b = [slab(0, 3.9, 0, 13.4, LOW, 2.5, pink), body([(3.9, LOW), (7.2, LOW), (7.2, 2.55), (3.9, 2.95)], 0, 5.3, mauve), across(3.9, 16.9, [(5.2, LOW), (11.2, LOW), (11.2, 3.0), (8.2, 5.6), (5.2, 2.7)], "#8f7a70"), slab(13.3, 16.8, 2.4, 5.3, LOW, 2.4, "#8f7a70"), slab(3.9, 7.4, 11.1, 13.7, LOW, 2.6, mauve)]
    b += slope(-.1, 3.95, -.3, 13.5, 2.55, 2.8, "#c5c3bd", "#a9a7a1", over=(0, 0), step=.22) + slope(3.85, 7.6, -.2, 5.2, 3.02, 2.55, "#6a605a", axis="t", over=(0, 0), thick=.12) + [slab(3.9, 7.5, -.26, -.2, 2.55, 2.95, trim)][:0] + slope(3.85, 7.6, -.27, -.2, 2.9, 2.43, trim, axis="t", over=(0, 0), thick=.22)
    b += slope(3.9, 17.1, 5.0, 8.2, 2.65, 5.7, rust, rib, over=(0, 0), step=.4) + slope(3.9, 17.1, 8.2, 11.5, 5.7, 2.9, rust, rib, over=(0, 0), step=.4) + slope(13.2, 17.0, 2.1, 5.3, 2.4, 2.75, rust, over=(0, 0)) + slope(3.9, 7.6, 11.4, 13.9, 2.9, 2.6, rust, over=(0, 0))
    b += lit(F, [(2.05, 2.3, 1.0, 1.95, 3)], "#e0d8c8", wide=.2) + [on(G, .4, 2.6, .05, 2.25, red, out=.05), on(G, 1.47, 1.53, .05, 2.25, "#541f1e", out=.065)] + lit(G, [(2.05, .95, 1.65, 1.9, 2)], "#541f1e", out=.07) + pipes([(7.15, -.08)], 2.4, trim) + stack(2.7, 8.0, 2.6, 4.4, "#8a8680", .7, .6) + [slab(2.6, 2.8, 7.9, 8.1, 4.4, 6.5, "#8a4a40")]
    b += lit(L, [(4.0, 1.1, 1.0, 1.9, 2), (9.0, 1.1, 1.0, 1.9, 2)], WHITE) + lit(R, [(4.4, 1.0, 1.0, 1.9, 2), (7.6, .9, 3.4, 4.2, 2)], WHITE) + lit(B, [(2.4, 1.0, 1.0, 1.9, 2), (6.4, 1.0, 1.0, 1.9, 2)], WHITE) + lit(K, [(1.8, .9, 1.0, 1.8, 2), (5.6, .9, 1.0, 1.8, 2)], WHITE)
    b += [on(wall(13.3, 5.2, 7.2), 1.2, 3.4, .05, 2.2, "#5a3a34", out=.04)] + lit(wall(16.8, 2.4, 13.3), [(1.8, .9, 1.0, 1.8, 2)], WHITE)
    put("440049689", "Podwórze z garażem i stodołą, ul. Widłakowa 5", "yard buildings grown into one: a low pinkish workshop with a wide window, a garage with dark red gates under a roof that slants to the right, and behind them a barn under a steep rusty roof; firewood piled before them. The house in front hides the right part, which is guessed with the sides and the back.",
        [22.9827439, 53.8310142], 17.0, 13.8, colors(pink, rust, WHITE, "#8a7a72", door=red, chimney="#8a8680"), b, cap=[8, 16, 6, 10], seen="the left half of the front and the roofs")

    put = writer(street, "ulica Wiśniowa", "2024-08")
    grey, steel, rib, dark = "#aeb4b6", "#4d555a", "#40474c", "#33383b"
    F, L, R, B = wall(9.7), left(17.4), side(9.7, 12.7), back(9.8, 17.4)
    b = along(0, 9.7, 0, 14.6, 2.9, 8.55, 4.2, 8.2, grey, steel, rib, l=.7, r=.4, o=.5, step=.45) + [across(0, 9.8, [(14.5, LOW), (17.4, LOW), (17.4, 2.9), (14.5, 3.7)], grey)] + slope(-.4, 9.9, 14.5, 17.8, 3.75, 2.85, steel, rib, over=(0, 0), step=.45)
    b += slope(-.82, -.7, -.5, 8.2, 2.35, 8.35, dark, over=(0, 0), thick=.42) + slope(-.82, -.7, 8.2, 15.0, 8.35, 3.75, dark, over=(0, 0), thick=.42)
    b += [body([(2.2, 2.9), (7.4, 2.9), (7.4, 4.4), (4.8, 6.35), (2.2, 4.4)], .9, 5.0, grey)] + slope(1.6, 4.8, -.5, 6.0, 4.0, 6.5, steel, rib, axis="t", over=(0, 0), step=.4) + slope(4.8, 8.0, -.5, 6.0, 6.5, 4.0, steel, rib, axis="t", over=(0, 0), step=.4) + [body([(2.4, 4.75), (7.2, 4.75), (4.8, 6.3)], -.1, .1, dark), slab(2.2, 7.4, -.3, .9, 2.85, 3.0, dark)]
    b += grid(((2.3, -.25), (7.3, -.25)), 0, 5.0, 3.0, 1.0, "boards", "#c9cdd0") + leaf(wall(7.4, .9, 2.2), 1.7, 1.7, 3.05, 4.65, "#5a666c", dark, ((.04, .48, .04, .96), (.52, .96, .04, .96))) + leaf(wall(7.4, .9, 2.2), 3.9, 1.5, 3.05, 4.65, "#5a666c", dark, ((.04, .48, .04, .96), (.52, .96, .04, .96))) + [q for k, c in enumerate(("#6d8a48", "#c4574a", "#8a9a5a", "#b0484a", "#5d7a40")) for q in [slab(2.7 + .95 * k, 3.0 + .95 * k, -.2, .1, 4.2, 4.5, c)]] + [slab(2.25, 2.4, -.25, -.1, 3.0, 4.3, dark), slab(7.2, 7.35, -.25, -.1, 3.0, 4.3, dark)]
    b += lit(L, [(8.6, .8, 6.6, 7.4, 1), (8.4, .55, 3.9, 5.3, 1), (4.6, 1.4, 3.9, 5.0, 1), (12.0, 1.5, 1.0, 2.4, 2), (6.2, 1.5, 1.0, 2.4, 2)], dark) + lit(F, [(2.4, 1.6, .9, 2.3, 2), (7.2, 1.6, .9, 2.3, 2)], dark) + leaf(F, 4.8, 1.0, .1, 2.2, dark) + lit(R, [(4.0, 1.3, .9, 2.3, 2), (8.0, 1.3, 4.2, 5.5, 2), (9.6, 1.3, .9, 2.3, 2)], dark) + lit(B, [(2.6, 1.3, .9, 2.2, 2), (7.0, 1.3, .9, 2.2, 2)], dark) + stack(6.2, 9.0, 7.6, 9.1, "#5a6064", 1.2, .6)
    b += [q for k in range(5) for q in cypress(-3.4 + .1 * k, 12.6 - 1.7 * k, 1.5, 3.3 + .4 * (k % 2), (("#b5a848", "#c4b658", "#a5983c") if k % 2 else ("#4a7a38", "#558744", "#406a30")))] + clump(2.4, -3.2, 3.6, 2.7, "#6a4038", "#7a4c42") + spruce(-2.6, 1.0, 3.2, 5.2, "#4a6a5a") + clump(8.6, -3.4, 3.2, 2.4, "#6d8a48", "#5d7a3c")
    put("1314900513", "Grafitowy dom z balkonem pod szczytem, ul. Wiśniowa 53", "a grey house under a steep roof of graphite seamed sheet that reaches down to one storey; from the slope a second little gable juts out over a balcony with hanging flower baskets. The side gable has a tiny window under the peak and tall narrow ones below. Hedges hide the ground floor, which is guessed with the right side and the back.",
        [22.9611137, 53.8499607], 9.8, 17.4, colors(grey, steel, dark, "#8a9092", door=dark, chimney="#5a6064"), b, cap=[1, 8.5, 2, 13], seen="the left gable, the front slope and the balcony")

    put = writer(street, "ulica Liliowa and ulica Wypusty", "2024-08")
    white, joint, cream, zinc, rib, brown, slate = "#e2e0d9", "#c4c1b8", "#cfc5b4", "#b4bbbf", "#a0a8ac", "#6a4036", "#8a9094"
    F, L, B, K, M, R, P = wall(7.6), left(12.4), back(16.5, 13.8, 10.6), back(3.9, 12.4), back(10.5, 10.4, 3.9), ((16.4, 5.4), (16.4, 13.7)), wall(16.2, 5.4, 7.6)
    b = [body([(0, LOW), (7.6, LOW), (7.6, 4.1), (0, 3.5)], 0, 10.4, white), slab(0, 3.9, 10.3, 12.4, LOW, 3.6, white), body([(7.5, LOW), (16.4, LOW), (16.4, 5.2), (7.5, 4.6)], 5.4, 10.4, cream), body([(10.6, LOW), (16.4, LOW), (16.4, 4.8), (10.6, 4.55)], 10.4, 13.8, cream)]
    b += slope(-.25, 7.7, -.4, 10.5, 3.5, 4.15, zinc, rib, axis="t", over=(0, 0), step=.4) + slope(-.2, 4.0, 10.5, 12.6, 3.7, 3.6, zinc, over=(0, 0)) + slope(7.7, 16.7, 5.1, 10.5, 4.65, 5.25, slate, axis="t", over=(0, 0)) + slope(10.4, 16.7, 10.5, 14.1, 4.62, 4.88, zinc, rib, axis="t", over=(0, 0), step=.4)
    b += garage(F, 2.4, 2.6, 2.15, brown, "#55322a") + blockwork(F, 0, 7.6, 2.3, 3.4, joint, .25, .5, .015) + lit(F, [(1.6, .5, 2.95, 3.25, 1), (3.0, .5, 2.95, 3.25, 1), (4.4, .5, 2.95, 3.25, 1), (6.0, 1.1, 1.0, 2.1, 2)], "#6a5a50") + [slab(.6, 4.6, -.9, 0, 2.3, 2.42, "#7a8a50")] + clump(4.6, -.7, 1.6, 2.7, "#7a8a48", "#8a9a55") + clump(1.0, -.6, 1.2, 2.6, "#6d7a40", "#7d8a4c")
    b += [on(B, 1.4, 4.4, .05, 3.95, brown, out=.05), on(B, 2.87, 2.93, .05, 3.95, "#4a2c25", out=.065)] + lit(B, [(2.15, 1.25, 3.0, 3.75, 3), (3.65, 1.25, 3.0, 3.75, 3)], "#4a2c25", out=.07) + lit(L, [(4.0, 1.1, 1.2, 2.2, 2), (8.8, 1.1, 1.2, 2.2, 2)], WHITE) + lit(K, [(2.0, .9, 1.2, 2.0, 2)], WHITE) + lit(M, [(2.0, 1.0, 1.1, 2.0, 2), (4.8, 1.0, 1.1, 2.0, 2)], WHITE) + lit(P, [(2.4, 1.2, 1.2, 2.4, 2), (6.2, 1.2, 1.2, 2.4, 2)], WHITE) + lit(R, [(2.4, 1.1, 1.4, 2.4, 2), (6.0, 1.1, 1.4, 2.4, 2)], WHITE)
    put("439564676", "Garaż i warsztat na dwóch podwórkach, ul. Liliowa 17 i Wypusty 16", "a yard building reached from two streets: towards Liliowa a low garage of white blocks with a brown door, three little openings under the sheet roof and a vine over the drive, towards Wypusty a tall cream-coloured part with a pair of high brown gates glazed at the top. The middle and the sides are guessed.",
        [22.9829724, 53.8344001], 16.5, 13.9, colors(white, zinc, WHITE, "#a8a296", door=brown), b, cap=[1, 7, 1, 10], seen="the garage door on one side and the high gates on the other")

    put = writer(street, "ulica Zacisze", "2024-08")
    brown, dark, pale, rib, wood = "#8a5a48", "#54382e", "#d0d3d1", "#b9bdbb", ("#6a4638", "#5e3d30", "#765042")
    F, L, B, R, G = wall(12.5, 0, 2.6), left(14.1), back(12.5, 14.1), side(12.5, 14.1), wall(2.6, 6.2)
    b = [across(2.6, 12.5, [(0, LOW), (14.1, LOW), (14.1, 2.7), (5.0, 3.2), (0, 2.75)], brown), across(0, 2.6, [(6.2, LOW), (14.1, LOW), (14.1, 2.7), (6.2, 3.9)], brown)] + slope(2.4, 12.8, -.4, 5.0, 2.75, 3.25, pale, rib, over=(0, 0), step=.3) + slope(2.4, 12.8, 5.0, 14.4, 3.25, 2.7, pale, rib, over=(0, 0), step=.4) + slope(-.2, 2.6, 5.9, 14.4, 3.95, 2.72, dark, over=(0, 0))
    b += planks(F, 0, 9.9, .05, 2.65, wood, wide=.24) + [q for s, w in ((2.7, 2.9), (6.6, 2.8)) for q in garage(F, s, w, 2.2, "#4a3028", "#3a2520")] + [on(F, a, a + .16, 0, 2.7, "#8f6a52", out=.07) for a in (0, 4.65, 9.7)] + levels(((0, 2.0), (2.6, 2.0)), 0, 2.6, .1, 2.2, wood, wide=.26)
    b += leaf(G, 1.3, .9, .1, 2.1, dark) + lit(L, [(3.4, 1.0, 1.4, 2.2, 2)], WHITE) + lit(R, [(4.0, 1.0, 1.4, 2.2, 2), (9.6, 1.0, 1.4, 2.2, 2)], WHITE) + windows(B, 3, 12.5, 1.0, 1.4, 2.2, WHITE) + cypress(-1.0, -4.6, 1.9, 5.6) + clump(4.4, -9.0, 2.6, 1.3, "#5d8a3c", "#6d9a48")
    put("405416257", "Garaże z jasnym dachem, w głębi ul. Zacisze 6", "brown garages at the end of a drive under a low roof of nearly white ribbed sheet, two dark sectional doors between boarded walls. A hedge and thujas hide the left part, a house the right end; the sides and the back are guessed.",
        [22.9917054, 53.8488959], 12.5, 14.1, colors(brown, pale, WHITE, "#7a6a60", door="#4a3028"), b, cap=[3.5, 11.5, 1, 13], seen="the front")


def peach_house(shift_t, shift_d, near):
    """The peach-coloured pair of houses on Zakole under one roof, measured in the frame of its front half: `near` draws the part before the
    seam at 10.5 metres, otherwise the part behind it; the shift carries it into the frame of the mapped half that wears it."""
    peach, tile, rib, brown, grey = "#e0b487", "#3f4a50", "#353f45", "#6a4030", "#a5a39c"
    d0, d1 = (5.7, 10.5) if near else (10.5, 20.3)
    e, L_, R_ = (.7, 4.0, 5.2), .3, 12.6

    def x(q):                                                                 # a block moved by the shift
        q = dict(q)
        r = q["rect_m"]
        q["rect_m"] = [round(r[0] - shift_t, 3), round(r[1] - shift_t, 3), round(r[2] - shift_d, 3), round(r[3] - shift_d, 3)]
        for k in ("plan_m", "ridge_m", "line_m"):
            if k in q:
                q[k] = [[round(u - shift_t, 3), round(v - shift_d, 3)] for u, v in q[k]]
        if q.get("shape") == "loft":
            w = shift_d if q["axis"] == "t" else shift_t                      # its strips measure across the slope
            q["ends_m"] = [[round(a - w, 3), round(z - w, 3), lo, hi] for a, z, lo, hi in q["ends_m"]]
        return q
    F, B, L, R = wall(R_ - L_, d0, L_), back(R_, d1, 1.5), ((L_, d1), (L_, d0)), ((R_, d0), (R_, d1))
    W = ((1.45, d1), (1.45, d0))
    f, k = (.6, 0) if near else (0, .5)
    if near:
        b = [body([(L_, LOW), (R_, LOW), (R_, e[2]), (6.6, 9.5), (L_, e[1] + .3)], d0, d1, peach)]
    else:                                                                     # the rear half steps back on the left, where the terrace lies
        b = [body([(L_, LOW), (R_, LOW), (R_, e[2]), (6.6, 9.5), (L_, e[1] + .3)], d0, 12.2, peach), body([(1.5, LOW), (R_, LOW), (R_, e[2]), (6.6, 9.5), (1.5, 5.3)], 12.2, d1, peach)]
    for a, z, u in (((d0 - f, d1 + k, -.3),) if near else ((d0, 12.4, -.3), (12.4, d1 + k, 1.0))):
        b += slope(u, 6.6, a, z, 9.65 - .855 * (6.6 - u), 9.65, tile, rib, axis="t", over=(0, 0), step=.4, thick=.13) + slope(6.6, 13.3, a, z, 9.65, 4.65, tile, rib, axis="t", over=(0, 0), step=.4, thick=.13)
    if near:
        b += lit(F, [(4.85, 1.6, 2.35, 3.8, 2), (8.2, 1.6, 2.35, 3.8, 2), (4.85, 1.6, 5.3, 6.7, 2), (8.2, 1.6, 5.3, 6.7, 2), (6.55, .7, 8.05, 8.6, 1)], brown) + foot((F, L, R), 1.4, grey) + lit(F, [(4.8, 1.3, .45, .95, 1), (8.2, 1.3, .45, .95, 1)], "#5a5a56", out=.05) + dish(6.45, .35, 3.0, .42, line=F) + slope(-.3, 6.6, d0 - .68, d0 - .6, 3.5, 9.4, "#2f383d", axis="t", over=(0, 0), thick=.34) + slope(6.6, 13.3, d0 - .68, d0 - .6, 9.4, 4.4, "#2f383d", axis="t", over=(0, 0), thick=.34)
        b += leaf(L, 3.0, .85, 1.5, 3.8, "#5a4a42", brown) + lit(R, [(2.4, 1.3, 2.35, 3.7, 2)], brown) + pipes([(.2, 5.65), (12.66, 5.65)], 4.2, "#3a4248")
    else:
        b += [slab(1.45, 12.6, 12.1, 17.1, LOW, 6.15, peach), tent([(.8, 11.4), (13.4, 11.4), (13.4, 17.8), (.8, 17.8)], [(3.3, 14.6), (11.6, 14.6)], 5.95, 8.95, tile, under="#5a4a42")] + foot((B, W, R), 1.4, grey)
        b += lit(W, [(d1 - 12.9, .7, 2.35, 3.8, 1), (d1 - 15.6, .6, 2.6, 3.8, 1), (d1 - 13.2, .7, 4.7, 5.9, 1), (d1 - 15.6, .7, 4.7, 5.9, 1)], brown) + leaf(W, d1 - 14.3, 1.0, 1.45, 3.7, "#8a5a3c", brown) + [slab(-.3, 1.45, 12.6, 16.4, 0, 1.4, "#b0aca4")]
        b += lit(R, [(2.0, 1.3, 2.35, 3.7, 2), (5.2, 1.3, 2.35, 3.7, 2), (3.2, 1.2, 5.0, 6.2, 2), (5.6, 1.2, 5.0, 6.2, 2)], brown) + lit(B, [(3.6, 1.4, 2.35, 3.8, 2), (8.4, 1.4, 2.35, 3.8, 2), (3.9, 1.4, 5.3, 6.7, 2), (8.1, 1.4, 5.3, 6.7, 2)], brown) + stack(6.6, 13.0, 9.2, 10.4, "#5a4a46", .9, .6)
    return [x(q) for q in b]


def zakole(street):
    """The peach-coloured pair on Zakole and three buildings between Zielona and Żurawia, a yard on Łąkowa and a barn on Świerkowa."""
    put = writer(street, "ulica Zakole", "2012-07")
    peach, tile, brown, grey = "#e0b487", "#3f4a50", "#6a4030", "#a5a39c"
    put("440050065", "Brzoskwiniowy dom pod ciemnym dachem, front, ul. Zakole 28", "the front half of a large peach-coloured house on a grey plinth: a broad gable with four brown windows and a small one under the peak, a dish between the lower two, dark graphite tiles. The survey places it some six metres deeper in the plot than the mapped outline. Seen in July 2012; the right side is guessed.",
        [22.9529781, 53.8490917], 11.8, 10.6, colors(peach, tile, brown, grey, door=brown), peach_house(0, 0, True), cap=[1.5, 11, 6.2, 10], seen="the front and the left side")
    put("440050062", "Brzoskwiniowy dom pod ciemnym dachem, tył, ul. Zakole 28", "the rear half of the same peach-coloured house: a cross wing under a hipped roof rises to two storeys on either side, with narrow brown windows and a door over an unfinished terrace on the left, as July 2012 shows. The right side and the back are guessed.",
        [22.9530371, 53.8491395], 9.8, 14.0, colors(peach, tile, brown, grey, door=brown, chimney="#5a4a46"), peach_house(2.31, 6.5, False), cap=[1, 9, 4.8, 13], seen="the left side")

    put = writer(street, "ulica Zielona", "2019-06")
    boards_, tones, sheet, rib, dark = "#a5683f", ("#a5683f", "#985d37", "#b27448"), "#b9c4cc", "#a5b0b8", "#2f2a28"
    F, L, R, B = wall(8.9), left(7.2), side(8.9, 7.2), back(8.9, 7.2)
    b = pent(0, 8.9, 0, 7.2, 2.55, 3.8, boards_, sheet, rib, over=(.25, .35), step=.3) + levels(F, 0, 8.9, .05, 2.5, tones, wide=.2) + levels(R, 0, 7.2, .05, 2.5, tones, wide=.2) + levels(L, 0, 7.2, .05, 2.5, tones, wide=.2)
    b += [on(F, 5.2, 7.8, .05, 2.15, dark, out=.05), on(F, 5.05, 7.95, 2.15, 2.3, "#6a4028", out=.08)] + [slab(5.4 + .4 * k, 5.76 + .4 * k, -.12, -.06, .1 + .28 * j, .34 + .28 * j, ("#c9a878", "#b8945f")[(k + j) % 2]) for k in range(5) for j in range(4 - abs(k - 2))] + lit(L, [(3.4, 1.0, 1.1, 2.0, 2)], WHITE, out=.06) + lit(R, [(3.4, 1.0, 1.1, 2.0, 2)], WHITE, out=.06) + lit(B, [(2.6, 1.0, 1.4, 2.3, 2), (6.4, 1.0, 1.4, 2.3, 2)], WHITE)
    b += [slab(3.3 + .3 * k, 3.36 + .3 * k, -.5 + .05 * k, -.4 + .05 * k, 0, 1.3, "#a59a8c") for k in range(4)]
    put("gugik-760513-672021", "Garaż z desek pod jasną blachą, ul. Zielona 7", "a garage of warm brown level boards under one slope of bluish sheet, open in front with firewood stacked inside. Thujas hide its left part and a pear tree the right one; both are guessed with the sides and the back.",
        [22.9619228, 53.8473335], 8.9, 7.2, colors(boards_, sheet, WHITE, "#8a7a6c", door=dark), b, cap=[1, 8, 1, 6], seen="the middle of the front")

    block, joint, band, dark, tar = "#d2d0c8", "#aeaba2", "#a39c90", "#4a403a", "#5a5652"
    F, L, R, B = wall(19.2), left(6.8), side(19.2, 6.8), back(19.2, 6.8)
    b = pent(0, 19.2, 0, 6.8, 8.6, 8.95, block, tar, over=(.1, .3), thick=.14) + blockwork(F, 0, 19.2, 3.6, 8.5, joint, .25, .5, .015) + blockwork(F, 6.7, 19.2, .1, 3.3, joint, .25, .5, .015) + [on(F, 0, 19.2, y, y + .2, band, out=.035) for y in (3.35, 6.45)] + blockwork(B, 0, 19.2, .1, 8.7, joint, .3, .6, .012) + blockwork(L, 0, 6.8, .1, 8.5, joint, .3, .6, .012)
    b += garage(F, 4.8, 3.5, 3.0, "#e9ebea", "#c9cccb", n=12) + lit(F, [(8.7, 2.1, 1.5, 3.05, 1)], WHITE) + leaf(F, 10.4, 1.0, .1, 2.6, "#7f8c90", WHITE, ((.1, .9, .06, .48), (.1, .9, .54, .95))) + lit(F, [(8.95, 2.7, 4.75, 6.2, 3), (5.0, 1.4, 4.75, 6.2, 2), (2.0, 1.4, 4.75, 6.2, 2), (13.4, 1.4, 4.75, 6.2, 2), (16.8, 1.4, 4.75, 6.2, 2)], dark)
    b += [on(F, s - .75, s + .75, 6.95, 7.95, "#bcb8ae", out=.03) for s in (2.0, 5.0, 9.0, 13.4, 16.8)] + lit(F, [(13.4, 1.4, 1.4, 2.8, 2), (16.8, 1.4, 1.4, 2.8, 2), (1.4, 1.2, 1.4, 2.8, 2)], dark) + stack(10.0, 1.2, 8.7, 9.9, "#8a8680", .6, .5) + stack(3.4, 5.4, 8.8, 10.0, "#8a8680", .8, .5)
    b += lit(B, [(3.0 + 4.4 * k, 1.2, y, y + 1.3, 2) for k in range(4) for y in (1.4, 4.8)], dark) + lit(L, [(3.4, 1.2, 4.8, 6.1, 2)], dark) + lit(R, [(3.4, 1.2, 4.8, 6.1, 2)], dark) + [q for t in (3.4, 5.2, 7.0) for q in clump(t, 7.3, 2.6, 8.6 - .3 * t, "#4f7a34", "#5d8a40")]
    put("440049841", "Trzypiętrowy dom z gołych bloczków, ul. Zielona 3", "a long bare house of white blocks in three storeys, never rendered: concrete bands between the floors, a white roller door, a shop window and a glazed door below, a wide dark-framed window above and openings walled up under the flat roof; ivy climbs its back. A blurred patch and a brick house hide both ends, which are guessed with the back windows.",
        [22.9615291, 53.8476654], 19.2, 6.8, colors(block, tar, dark, band, door="#e9ebea", chimney="#8a8680"), b, cap=[1, 18, 1, 6], seen="the middle of the front and the top of the back")

    put = writer(street, "ulica Łąkowa", "2019-06")
    grey, joint, hole, red, rib, cream, blue = "#a9a7a1", "#8f8d87", "#2f2c2a", "#a0565a", "#8d4a4e", "#cfc4b2", "#6d7392"
    F, G, L, R, B = wall(8.9), wall(20.4, 2.1, 8.9), left(7.0), ((20.45, 2.1), (20.45, 7.0)), back(20.5, 7.0)
    b = [across(0, 8.9, [(0, LOW), (7.0, LOW), (7.0, 7.1), (0, 6.35)], grey), across(8.9, 20.45, [(2.1, LOW), (7.0, LOW), (7.0, 3.6), (2.1, 2.55)], cream)] + slope(-.1, 9.05, -.15, 7.1, 6.35, 7.15, "#6a6864", over=(0, 0), thick=.1) + slope(8.9, 12.4, .9, 7.1, 2.4, 3.65, blue, "#5f6584", over=(0, 0), step=.3) + slope(12.4, 20.6, 1.6, 7.1, 2.5, 3.65, red, rib, over=(0, 0), step=.3)
    b += blockwork(F, 0, 8.9, .1, 6.3, joint, .25, .5, .015) + blockwork(((8.9, 0), (8.9, 2.1)), 0, 2.1, .1, 6.3, joint, .25, .5, .015) + [on(F, a, z, y0, y1, hole, out=.03) for a, z, y0, y1 in ((3.2, 4.6, .05, 2.4), (5.2, 7.6, .05, 2.4), (4.0, 4.6, 3.8, 5.0), (5.8, 7.5, 3.5, 5.0), (5.6, 6.5, 5.7, 6.1), (1.2, 2.6, 3.6, 5.0), (1.0, 2.4, .9, 2.3))]
    b += [on(G, 2.3, 4.7, .05, 2.15, "#3a2f2c", out=.05)] + joints(G, 2.35, 4.65, [.5, .95, 1.4, 1.85], "#2a211f", .06, .02) + [on(G, 7.2, 9.6, .05, 2.15, "#6a4038", out=.05)] + joints(G, 7.25, 9.55, [.5, .95, 1.4, 1.85], "#55322c", .06, .02) + stack(14.2, 6.0, 3.0, 4.6, "#8a5048", .7, .5, pattern="brick")
    b += [on(L, a, a + 1.2, y, y + 1.4, hole, out=.03) for a in (1.2, 4.4) for y in (.9, 3.6)] + [on(B, a, a + 1.3, y, y + 1.4, hole, out=.03) for a in (13.0, 16.8) for y in (.9, 3.8)] + lit(B, [(3.0, 1.0, 1.2, 2.1, 2), (8.0, 1.0, 1.2, 2.1, 2)], WHITE) + lit(R, [(2.4, 1.0, 1.1, 2.0, 2)], WHITE) + clump(8.6, -2.4, 2.6, 3.4, "#8a6a4c", "#7a7a48") + tree(1.0, -2.4, 4.4, 1.2, 7.2)
    put("439610333", "Niedokończony dom i garaże, ul. Łąkowa 9", "a house of bare grey blocks that was never finished, with empty openings on two floors, and beside it a low row of garages under red and violet sheet with a dark door and a brick chimney. The left edge, the further garage, the sides and the back are guessed.",
        [22.9670159, 53.8488588], 20.5, 7.0, colors(grey, red, WHITE, "#8a8680", door="#3a2f2c", chimney="#8a5048"), b, cap=[1, 8, 1, 6], seen="most of the front")

    put = writer(street, "ulica Świerkowa", "2024-08")
    black, tones, tar, rust, patch = "#4a433d", ("#4a433d", "#403a34", "#565048"), "#5a4f49", "#7a5244", ("#a5a19a", "#8a8078", "#b0635a", "#9aa3a8", "#a85a4e", "#b5b0a4")
    F, L, R, B = wall(12.8), left(5.8), side(12.8, 5.8), back(12.8, 5.8)
    b = gabled(0, 12.8, 0, 5.8, 3.3, 4.6, black, tar, "#4d4440", eave2=3.3, over=(.3, .35), step=.9) + slope(3.6, 13.1, -.36, 2.9, 3.17, 4.62, rust, "#6a453a", over=(0, 0), step=.9, thick=.1) + planks(F, 0, 12.8, .05, 3.2, tones, wide=.24) + planks(R, 0, 5.8, .05, 3.2, tones, wide=.24) + planks(L, 0, 5.8, .05, 3.2, tones, wide=.24) + planks(B, 0, 12.8, .05, 3.2, tones, wide=.24)
    b += [q for k, c in enumerate(patch) for q in slope(.8 + 1.1 * k, 1.9 + 1.1 * k, -2.3, 0, 1.75, 2.95, c, over=(0, 0), thick=.06)] + [slab(t, t + .12, -2.15, -2.03, 0, 1.8, "#5a5048") for t in (.9, 3.0, 5.2, 7.2)] + planks(wall(5.2, -2.1, .9), 0, 2.4, .05, 1.6, tones, wide=.24) + [slab(3.7, 4.7, -2.7, -2.25, .1, 1.1, "#a9bcc2")]
    b += plankdoor(F, 9.6, 2.2, .05, 2.3, ("#565048", "#4a443d"), leaves=2) + plankdoor(R, 2.9, 1.0, .05, 2.1, ("#565048", "#4a443d")) + lit(B, [(3.6, .8, 1.5, 2.1, 2), (9.2, .8, 1.5, 2.1, 2)], "#5a5048", out=.06) + lit(L, [(2.9, .8, 1.5, 2.1, 2)], "#5a5048", out=.06)
    b += tree(8.4, -2.6, 3.2, .8, 3.8, ("#8aa04a", "#97ad58", "#7c923e"), "#6a5a48") + clump(-.6, -2.4, 2.6, 2.0, "#7d9a48", "#6d8a3c") + net((-2.0, -8.0), (13.0, -8.4), "#7a5a4c", high=1.2, gap=2.8)
    put("440042745", "Stara szopa z łatanym dachem, ul. Świerkowa 3", "a long barn of blackened boards under a tarred roof gone rusty, with a lean-to in front covered in odd sheets of grey, red and silver; a small willow stands before it. The gates behind the willow, the left end and the back are guessed.",
        [23.0307066, 53.8522561], 12.8, 5.8, colors(black, tar, "#5a5048", "#5a5048", door=tones[2]), b, cap=[1, 12, 1, 5], seen="the front and the right end")

    put = writer(street, "ulica Żywiczna", "2024-08")
    drab, cream, tar, brown = "#9a7d6c", "#d9b983", "#6a5650", "#5a3730"
    F, G, L, R, B, K, H = wall(16.7, 0, 10.6), wall(21.2, 2.05, 16.7), ((10.6, 7.8), (10.6, 0)), ((21.1, 2.1), (20.8, 14.4)), back(20.8, 14.3, 10.6), back(10.6, 15.0), wall(10.6, 7.9)
    b = [body([(10.6, LOW), (16.7, LOW), (16.7, 4.75), (10.6, 3.95)], .1, 14.2, drab), body([(16.65, LOW), (21.1, LOW), (21.1, 3.7), (16.65, 4.75)], 2.05, 14.3, cream), across(0, 10.6, [(7.9, LOW), (15.0, LOW), (15.0, 4.9), (7.9, 3.85)], cream)]
    b += slope(10.4, 16.7, -.1, 14.4, 3.95, 4.82, tar, axis="t", over=(0, 0), thick=.12) + slope(16.7, 21.4, 1.85, 14.5, 4.82, 3.68, tar, axis="t", over=(0, 0), thick=.12) + slope(-.2, 10.5, 7.6, 15.2, 3.85, 4.95, tar, over=(0, 0), thick=.12)
    b += plankdoor(F, 4.6, .9, 2.65, 3.5, ("#8a4a3c", "#7d4236"), frame="#6a4038") + garage(G, 2.3, 3.2, 2.15, brown, "#472a25", n=6) + lit(L, [(3.0, 1.1, 1.6, 2.6, 2)], WHITE) + lit(F, [(1.6, 1.0, 1.4, 2.2, 2)], WHITE) + lit(R, [(3.4, 1.1, 1.4, 2.4, 2), (8.4, 1.1, 1.4, 2.4, 2)], WHITE) + lit(B, [(2.6, 1.1, 1.4, 2.4, 2), (7.4, 1.1, 1.4, 2.4, 2)], WHITE) + lit(K, [(2.6, 1.1, 1.4, 2.4, 2), (7.6, 1.1, 1.4, 2.4, 2)], WHITE)
    b += [q for s in (2.6, 7.4) for q in garage(H, s, 2.6, 2.15, brown, "#472a25", n=6)] + lit(left(15.0), [(3.4, 1.0, 1.4, 2.4, 2)], WHITE) + stack(12.2, 9.0, 4.2, 5.2, "#7a5a50", .6, .5) + [q for k in range(7) for q in clump(15.6 + .2 * k, -13.0 + 1.6 * k, 2.0, 1.9, "#4f7034", "#5d8040")]
    put("440236303", "Garaże i warsztat za domami, ul. Żywiczna", "a flat-roofed workshop behind the houses: a drab brown wall that rises to the right with one little hatch high up in it, and round the corner a cream wall with a dark garage door. A hedge and a yellow house hide the left wing: its gates are guessed, like the sides and the back.",
        [22.9671859, 53.8528068], 21.2, 15.0, colors(cream, tar, WHITE, "#a08f7c", door=brown, chimney="#7a5a50"), b, cap=[11, 20, 2.6, 13.5], seen="the front")


def kilinskiego(street):
    """The garages, the timber pavilion and the long white store behind Kilińskiego, the block house on Jaćwieska and a garage on Słowackiego."""
    put = writer(street, "ulica Jana Kilińskiego", "2024-09")
    white, wood, grey, groove, tar = "#d9d7d0", ("#4a403a", "#54483f", "#403631"), "#7f8482", "#6c7170", "#5a544f"
    F, L, R, B = wall(18.4), left(6.4), side(18.3, 6.4), back(18.2, 6.4)
    b = [across(0, 18.3, [(0, LOW), (6.4, LOW), (6.4, 2.45), (0, 2.6)], white)] + slope(-.1, 18.2, -.2, 6.5, 2.72, 2.5, tar, over=(0, 0), thick=.1) + [slab(18.15, 18.4, 0, 6.4, LOW, 2.85, white)] + levels(F, 0, 18.1, 2.12, 2.75, wood, wide=.2)
    b += [q for k, c in enumerate((grey, "#3a3533", grey, "#3a3533", grey, grey, grey)[:6]) for s in [1.75 + 3.12 * k] for q in [on(F, s - 1.25, s + 1.25, .05, 2.05, c, out=.04), *[on(F, s - 1.25 + .21 * j, s - 1.23 + .21 * j, .05, 2.05, groove, out=.055) for j in range(1, 12)], on(F, s - 1.33, s + 1.33, 2.03, 2.12, "#5a4a42", out=.07)]]
    b += lit(L, [(3.2, .8, 1.6, 2.1, 2)], WHITE) + windows(B, 5, 18.2, .8, 1.6, 2.1, WHITE) + [q for k in range(5) for q in cypress(20.6, -4.6 + 1.5 * k, 1.4, 3.6, ("#3f6a34", "#4a763c", "#38602e"))]
    put("1106006198", "Szereg garaży z ciemnym drewnianym pasem, ul. Kilińskiego 2", "six garages in one white row, grey and near-black up-and-over doors between white piers under a band of old dark boards; the right end is one plain white wall, as the picture shows. The first door on the left, the left end and the back are guessed.",
        [22.9815433, 53.8439350], 18.4, 6.4, colors(white, tar, WHITE, "#b5b2a9", door=grey), b, cap=[1, 17.5, 1, 5.5], seen="the front and the right end")

    log_, tones, orange, tile, sheet, pale = "#463c3a", ("#463c3a", "#3d3432", "#504542"), "#a85a34", "#6a5048", "#574c49", ("#a07a62", "#946f58", "#ab866d")
    F, R, L, B = wall(5.1), side(5.1, 12.0), left(12.0), back(5.1, 12.0)
    b = gable(0, 5.1, 0, 12.0, 2.75, 3.95, 3.0, 2.55, log_, tile, "#5a433c", f=.45, k=.2, l=.4, r=-.02, step=.3, trim="#4a3a34") + levels(F, 0, 5.1, .1, .85, tones, wide=.2) + levels(F, 0, 5.1, 2.1, 2.72, tones, wide=.2) + joints(F, 1.4, 3.9, [2.95, 3.15, 3.35], "#352c2a", .02, .02)
    b += lit(F, [(.55, .85, .95, 2.05, 1), (1.55, .85, .95, 2.05, 1), (2.55, .85, .95, 2.05, 1), (3.5, .75, .95, 2.05, 1), (4.45, .95, .95, 2.05, 1)], orange, case=orange, wide=.1)
    b += levels(R, 0, 12.0, .05, 2.4, pale, wide=.2) + lit(R, [(2.0, 1.1, 1.15, 1.95, 2), (5.4, 1.1, 1.15, 1.95, 2), (8.4, 1.1, 1.15, 1.95, 2)], "#7a5a48", out=.06) + [slab(5.0, 5.2, -.05, 12.05, 2.4, 4.05, sheet)] + [on(R, .3 * k, .3 * k + .04, 2.42, 4.0, "#4a403d", out=.12) for k in range(1, 40)] + pipes([(4.95, -.1)], 2.7, "#3a302e")
    b += levels(L, 0, 12.0, .05, 2.7, tones, wide=.2) + lit(L, [(3.0, 1.0, 1.1, 2.0, 2), (8.4, 1.0, 1.1, 2.0, 2)], orange, out=.06) + levels(B, 0, 5.1, .05, 2.7, tones, wide=.2) + leaf(B, 2.5, 1.0, .1, 2.1, orange) + lane((-3.4, -4.0), (6.2, -4.6), "pales", "#5a3a34", None, None, 1.0, 2.6) + [q for k in range(6) for q in clump(-2.6 + 2.2 * k, -6.2 - .1 * k, 2.8, 1.8, "#5d8a34", "#6d9a40")]
    b += [slab(t, t + .07, -3.0, -2.93, 0, 6.2, "#c9cccc") for t in (-1.2, 2.0, 4.6)]
    put("1106006088", "Drewniany pawilon z ciemnych bali, ul. Kilińskiego 6", "a timber pavilion on an empty plot: a low gable of nearly black logs over a band of orange-framed windows, its long right side in pale boards with three small windows under a high fascia of brown ribbed sheet; three bare flagpoles in front. The left side and the back are guessed.",
        [22.9823164, 53.8444006], 5.1, 12.0, colors(log_, tile, orange, "#5a4c46", door=orange), b, cap=[1, 4.5, 1, 11], seen="the front and the right side")

    blue, cope, drab = "#c9cbd0", "#5a463e", "#b5b0a8"
    F, R, L, B = wall(5.5), side(5.5, 21.6), left(21.9), back(5.5, 21.7)
    b = [body([(0, LOW), (5.5, LOW), (5.5, 4.4), (0, 3.4)], 0, 21.7, blue)] + slope(-.2, 5.4, -.1, 21.9, 3.4, 4.42, "#6a6460", "#5a5450", axis="t", over=(0, 0), step=.6) + [slab(5.35, 5.65, -.1, 21.8, 4.35, 4.62, cope)]
    b += [on(F, 1.4, 3.9, .05, 2.3, "#6a5a50", out=.05), on(F, 2.62, 2.68, .05, 2.3, "#4a3e37", out=.065)] + lit(F, [(4.7, .7, 2.6, 3.2, 1)], WHITE) + windows(L, 5, 21.9, 1.1, 1.6, 2.6, WHITE) + lit(B, [(2.7, 1.2, 1.4, 2.6, 2)], WHITE) + [slab(5.5, 5.85, 2.2, 3.1, 2.7, 3.4, "#dcdcd8"), slab(5.85, 5.88, 2.35, 2.95, 2.78, 3.32, "#8a8c8c")]
    put("1106006124", "Długi biały magazyn przy parkingu, ul. Kilińskiego 10", "a long narrow store whose whole side towards the car park is one plain whitish wall under a brown coping with an air conditioner on it, as the picture shows. The front, the left side and the back are hidden by neighbours and guessed.",
        [22.9826670, 53.8447856], 5.5, 21.9, colors(blue, "#6a6460", WHITE, "#a5a4a4", door="#6a5a50"), b, cap=[1, 4.5, 1, 20.5], seen="the right side")

    put = writer(street, "ulica Jaćwieska", "2012-07")
    block, joint, base, tar, board, blue = "#bdbab2", "#97948c", "#8a807a", "#5a5a58", ("#5a4034", "#4d362c", "#684b3d"), "#8a9aa5"
    F, L, R, B = wall(11.5), left(5.3), side(11.5, 5.3), back(11.5, 5.3)
    b = pent(0, 11.5, 0, 5.3, 4.6, 5.6, block, tar, "#4d4d4b", over=(.25, .35), step=.7, thick=.12) + foot((F, L, R, B), .8, base) + blockwork(F, 0, 11.5, .85, 4.5, joint, .25, .5, .015)
    b += plankdoor(F, 6.2, 1.3, 1.6, 3.4, board, leaves=2) + leaf(F, 8.0, .8, 2.1, 3.15, blue, "#a5b2ba", ((.2, .8, .5, .85),)) + lit(F, [(9.2, .65, 2.45, 3.05, 1), (10.4, .65, 2.45, 3.05, 1), (8.2, 1.2, 4.0, 4.5, 2), (2.6, 1.2, 1.7, 3.0, 2)], "#4a3f38") + lit(F, [(2.5, .45, .3, .65, 1), (5.7, .45, .35, .7, 1)], "#4a3f38", out=.06)
    b += lit(L, [(2.6, 1.0, 1.8, 3.0, 2)], WHITE) + lit(R, [(2.6, 1.0, 1.8, 3.0, 2)], WHITE) + lit(B, [(2.6, 1.1, 1.8, 3.0, 2), (5.8, 1.1, 1.8, 3.0, 2), (9.0, 1.1, 1.8, 3.0, 2)], WHITE) + stack(4.8, 3.6, 5.0, 6.2, "#a59a8c", .7, .5) + tree(1.6, -2.2, 3.6, .8, 4.4, ("#4f6a34", "#5d7a40", "#435c2c"))
    b += [slab(7.0, 7.9, -4.6, -3.8, 0, 2.0, "#5a463c"), slab(7.95, 8.6, -4.7, -3.8, 0, 1.9, "#7a4a42")] + slope(6.8, 8.9, -4.9, -3.5, 1.95, 2.3, "#7a4a40", over=(0, 0))
    put("1107489758", "Budynek z bloczków z zabitym oknem, ul. Jaćwieska 7", "a yard building of bare grey blocks on a plinth under one flat slope: a pair of brown boarded shutters, a pale blue hatch above it, small windows in a row and a wide one under the eave; seen in July 2012. A tree hides the left third, which is guessed with the ends and the back.",
        [22.9995735, 53.8378442], 11.5, 5.3, colors(block, tar, "#4a3f38", base, door=board[0], chimney="#a59a8c"), b, cap=[1, 10.5, 1, 4.5], seen="most of the front")

    put = writer(street, "ulica Juliusza Słowackiego", "2024-08")
    ytong, joint, felt, soffit = "#dfd3bb", "#c4b79d", "#a8998a", "#7a4f3c"
    F, L, R, B = wall(6.9), left(8.3), side(6.9, 8.3), back(6.9, 8.3)
    b = [across(0, 6.9, [(0, LOW), (8.3, LOW), (8.3, 2.75), (3.7, 4.3), (0, 3.1)], ytong)] + slope(-.35, 7.3, -.55, 3.7, 2.95, 4.35, felt, "#988a7b", over=(0, 0), step=.6) + slope(-.35, 7.3, 3.7, 8.7, 4.35, 2.62, felt, "#988a7b", over=(0, 0), step=.6) + slope(-.4, -.33, -.55, 3.7, 2.72, 4.12, soffit, over=(0, 0), thick=.24) + slope(-.4, -.33, 3.7, 8.7, 4.12, 2.4, soffit, over=(0, 0), thick=.24) + [slab(-.35, 7.3, -.6, -.53, 2.72, 2.95, soffit)]
    b += blockwork(L, 0, 8.3, .1, 2.9, joint, .25, .6, .012) + [on(L, 0, 8.3, 2.55, 2.75, "#b5a893", out=.03), on(F, .9, 6.0, .05, 2.45, "#3a322e", out=.04), on(F, .7, 6.2, 2.45, 2.7, "#cfc2a8", out=.06), on(F, 3.6, 4.4, .05, 1.5, "#d9cfba", out=.07)] + blockwork(R, 0, 8.3, .1, 2.9, joint, .25, .6, .012) + lit(B, [(3.4, 1.2, 1.4, 2.2, 2)], WHITE) + lit(R, [(4.0, 1.0, 1.4, 2.2, 2)], WHITE)
    b += [q for q in clump(-2.0, -3.0, 4.0, 2.5, "#3f5a30", "#4a683a")]
    put("bdot-dfa18e9e-95e0-4438-91b8-3d61d44dc0f7", "Garaż z jasnych bloczków, ul. Słowackiego 16", "a garage of bare cream-coloured blocks with a low felt gable roof and brown eaves, open in front; its left gable has no window, as the picture shows. A big round yew stands before it. The right side and the back are guessed.",
        [22.9729141, 53.8345851], 6.9, 8.3, colors(ytong, felt, WHITE, "#b5a893", door="#3a322e"), b, cap=[1, 6, 1, 7], seen="the front and the left gable")


def kasztanowa_yards(street):
    """The garage with a lattice shed on Kasztanowa, the timber house on Kręta, the narrow workshop on Malinowa and the barn on Młyńska."""
    put = writer(street, "ulica Kasztanowa", "2024-09")
    cream, tile, rib, black, wood, trim = "#e4dcc4", "#8a564a", "#7a493e", ("#3f3834", "#36302c", "#48403b"), ("#5f4a40", "#54413a", "#6a5449"), "#7a4238"
    F, L, R, B = wall(9.0), ((.7, 6.1), (0, 0)), ((9.0, 0), (9.6, 6.6)), ((9.6, 6.6), (.7, 6.3))
    b = [across(0, 9.3, [(0, LOW), (6.5, LOW), (6.5, 4.1), (0, 3.25)], cream)] + slope(-.25, 9.7, -.4, 6.9, 3.2, 4.2, tile, rib, over=(0, 0), step=.35) + [slab(-.25, 9.7, -.46, -.38, 3.0, 3.24, trim)]
    b += [q for a, w in ((3.45, 2.6),) for q in plankdoor(F, a + 1.3, w, .05, 2.9, black, leaves=2)] + [q for s in (4.1, 5.4) for q in joints(F, s - .5, s + .5, [.75, 1.45, 2.1], "#6a605a", .1, .05)] + [on(F, 6.55, 8.65, .05, 2.45, "#2b2624", out=.035)] + [slab(6.5, 6.56, -1.1, 0, .05, 2.4, black[0]), slab(8.64, 8.7, -1.2, 0, .05, 2.4, "#5a3a34")] + [on(F, 1.2, 2.0, 2.4, 2.95, "#38302c", out=.04)]
    b += lit(R, [(3.4, 1.0, 1.6, 2.5, 2)], WHITE) + lit(L, [(3.0, 1.0, 1.6, 2.5, 2)], WHITE) + lit(B, [(2.4, 1.0, 1.8, 2.7, 2), (6.4, 1.0, 1.8, 2.7, 2)], WHITE)
    b += [slab(-.3, 3.3, -4.6, -2.2, 0, 1.45, wood[0]), slab(-.3, 3.3, -2.3, -2.2, 1.45, 2.3, wood[1])] + levels(wall(3.6, -4.6, -.3), 0, 3.6, .05, 1.45, wood, wide=.18) + lattice((-.3, -4.6), (3.3, -4.6), 1.45, 2.05, "#8a5a48", .3) + slope(-.7, 3.7, -5.0, -1.9, 2.1, 2.55, trim, "#6a382f", over=(0, 0), step=.3) + levels(((-.3, -2.2), (-.3, -4.6)), 0, 2.4, .05, 1.45, wood, wide=.18)
    put("1106006233", "Garaż z altaną z kratki, ul. Kasztanowa 41", "a cream garage under a brown sheet slope with two pairs of nearly black panelled gates, one standing open; before it a small shed of level boards with a trellis under its own roof. The sides and the back are guessed.",
        [22.9972959, 53.8457771], 9.6, 6.9, colors(cream, tile, WHITE, "#b5ad98", door=black[0]), b, cap=[1, 8.5, 1, 5.5], seen="the front")

    put = writer(street, "ulica Kręta and ulica Masztowa", "2024-08")
    old, tones, zinc, rib, red = "#8d7f73", ("#8d7f73", "#7f7267", "#9a8c80"), "#a9b2b5", "#98a1a4", ("#6a2f28", "#5d2822", "#783830")
    F, L, R, B, W = wall(10.5), left(6.1), side(10.5, 6.1), back(10.5, 6.1), wall(3.0, -7.4, -.4)
    b = [across(0, 10.5, [(0, LOW), (6.1, LOW), (6.1, 3.15), (3.05, 6.35), (0, 3.15)], old)] + slope(-.35, 10.8, -.45, 3.05, 2.85, 6.45, zinc, rib, over=(0, 0), step=.35) + slope(-.35, 10.8, 3.05, 6.55, 6.45, 2.85, zinc, rib, over=(0, 0), step=.35)
    b += [body([(-.4, LOW), (3.0, LOW), (3.0, 2.75), (1.25, 4.4), (-.4, 2.55)], -7.4, .1, old)] + slope(-1.0, 1.25, -7.65, 1.0, 1.95, 4.5, zinc, rib, axis="t", over=(0, 0), step=.35) + slope(1.25, 3.4, -7.65, 1.0, 4.5, 2.4, zinc, rib, axis="t", over=(0, 0), step=.35) + [slab(3.0, 10.7, -.9, -.4, 2.55, 2.72, zinc)]
    b += planks(W, 0, 3.4, .05, 2.5, tones, wide=.2) + [on(W, .2 + .2 * k, .38 + .2 * k, 2.55, min(2.5 + 1.1 * (.2 + .2 * k), 4.3 - .95 * (.38 + .2 * k - 1.65)), tones[k % 3], out=.03) for k in range(15)] + [on(W, 0, 3.4, 2.5, 2.56, "#6a5f55", out=.05)] + planks(((-.4, .1), (-.4, -7.4)), 0, 7.5, .05, 2.4, tones, wide=.2) + planks(((3.0, -7.4), (3.0, 0)), 0, 7.4, .05, 2.6, tones, wide=.2)
    b += levels(F, 3.2, 10.5, .05, 2.5, red, wide=.2) + leaf(F, 4.4, .95, .1, 2.2, "#7a3a30") + lit(F, [(6.0, 1.1, 1.0, 2.3, 2), (8.6, 1.1, 1.0, 2.3, 2)], WHITE, case="#8a4a40", out=.06) + planks(L, 0, 6.1, .05, 3.0, tones, wide=.2) + planks(R, 0, 6.1, .05, 3.0, tones, wide=.2) + lit(L, [(3.0, .8, 3.7, 4.7, 2)], "#6a4a3c", case="#7a5a4a", out=.06) + lit(R, [(3.05, .8, 3.7, 4.7, 2)], "#6a4a3c", case="#7a5a4a", out=.06) + lit(R, [(2.0, .9, 1.0, 2.2, 2)], WHITE, out=.06)
    b += lit(B, [(2.4, 1.0, 1.0, 2.2, 2), (5.4, 1.0, 1.0, 2.2, 2), (8.4, 1.0, 1.0, 2.2, 2)], WHITE) + stack(6.2, 3.1, 6.1, 7.3, "#a5806a", .8, .6, pattern="brick") + clump(-1.6, -5.2, 1.4, 2.2, "#4f7a34", "#5d8a40") + clump(5.8, -6.4, 2.6, 1.6, "#6d8a48", "#c4506a") + lane((3.6, -8.6), (11.0, -7.0), "pales", "#6a4a3c", None, None, 1.5, 2.6)
    put("1106005726", "Stary drewniany dom z przybudówką w szczycie, ul. Kręta 13", "a small old timber house at the bend of Kręta under pale zinc sheet, weathered upright boards and little windows in the gables, a brick chimney; a barn-like wing with its own steep gable juts out to the front, and beside it a red-boarded porch wall with white windows. The back is guessed.",
        [22.9688116, 53.8517766], 10.5, 6.1, colors(old, zinc, WHITE, "#8a7f76", door="#7a3a30", chimney="#a5806a"), b, cap=[1, 9.5, 1, 5], seen="the front and both gables")

    put = writer(street, "ulica Malinowa", "2024-09")
    grey, slate, tar, dark = "#b9b8b6", "#5f6670", "#5a5f62", "#3f444a"
    F, L, R, B = wall(7.2), left(11.4), side(7.2, 11.4), back(7.2, 11.4)
    b = [body([(0, LOW), (7.2, LOW), (7.2, 6.75), (0, 4.5)], 0, 2.3, grey), body([(0, LOW), (7.2, LOW), (7.2, 6.8), (0, 5.8)], 2.3, 9.5, grey), body([(0, LOW), (7.2, LOW), (7.2, 6.75), (0, 4.5)], 9.5, 11.4, grey)]
    b += slope(-.3, 7.25, -.3, 2.3, 4.45, 6.8, tar, axis="t", over=(0, 0), thick=.14) + slope(-.4, 7.25, 2.1, 9.7, 5.8, 6.85, tar, axis="t", over=(0, 0), thick=.14) + slope(-.3, 7.25, 9.7, 11.6, 4.45, 6.8, tar, axis="t", over=(0, 0), thick=.14) + [slab(7.15, 7.35, -.3, 11.6, 6.5, 7.0, tar)]
    b += [on(L, 0, 11.4, 0, 2.7, slate, out=.02), on(F, 0, 7.2, 3.0, 3.12, "#a09f9d", out=.03), on(F, 0, 7.2, 0, .5, "#c9bfa8", out=.03)] + [q for s in (4.4, 7.2) for q in garage(L, s, 2.3, 2.25, dark, "#30343a")] + lit(L, [(4.4, 1.1, 3.0, 5.0, 2), (7.2, 1.1, 3.0, 5.0, 2)], WHITE)
    b += lit(F, [(4.6, 1.3, 3.5, 4.7, 2), (4.6, 1.3, 1.2, 2.4, 2)], WHITE) + lit(R, [(3.4, 1.1, 1.4, 2.6, 2), (7.6, 1.1, 1.4, 2.6, 2), (3.4, 1.1, 4.2, 5.4, 2), (7.6, 1.1, 4.2, 5.4, 2)], WHITE) + lit(B, [(2.4, 1.2, 3.4, 4.7, 2), (5.0, 1.2, 1.2, 2.4, 2)], WHITE)
    b += tree(5.4, -3.0, 4.4, .8, 6.2, ("#4f6a38", "#5d7a44", "#435c30")) + tree(-3.4, -4.4, 4.6, .8, 6.8, ("#4f6a38", "#5d7a44", "#435c30"))
    put("1106005702", "Wysoki warsztat pod skośnym dachem, ul. Malinowa 43", "a tall narrow workshop in grey render whose roof climbs steeply to the right: on its left side two dark garage doors under two high white windows in a slate-grey base. Apple trees hide most of the front; the windows drawn there are guessed, like the right side and the back.",
        [22.9679466, 53.8502750], 7.2, 11.4, colors(grey, tar, WHITE, slate, door=dark), b, cap=[1, 6, 1, 10], seen="the left side and part of the front")

    put = writer(street, "ulica Młyńska", "2024-09")
    log_, tones, pale, tile, rib, dark = "#8a5638", ("#8a5638", "#7a4a30", "#9a6444"), ("#d0a878", "#c49a6a", "#dcb68a"), "#6a4a40", "#5b3e35", "#5a3a2c"
    F, L, R, B = wall(6.4), left(10.4), side(6.4, 10.4), back(6.4, 10.4)
    b = gable(0, 6.4, 0, 10.4, 2.95, 6.85, 2.95, 3.2, log_, tile, rib, f=.3, k=.3, l=.6, r=.6, step=.35, trim="#7a4a38") + levels(F, 0, 6.4, .05, 2.9, tones, wide=.2) + [on(F, s, s + .12, .05, 2.9, "#6a4430", out=.07) for s in (0, 2.85, 6.28)] + [on(F, 0, 6.4, 2.88, 3.0, "#6a4430", out=.08)]
    b += [on(F, .2 + .2 * k, .38 + .2 * k, 3.0, 6.75 - 1.22 * max(3.2 - (.2 + .2 * k), (.38 + .2 * k) - 3.2) - .04, pale[k % 3], out=.03) for k in range(30) if 3.05 < 6.75 - 1.22 * max(3.2 - (.2 + .2 * k), (.38 + .2 * k) - 3.2) - .04] + lit(F, [(3.35, .55, 4.75, 5.4, 1)], dark, out=.06)
    b += levels(R, 0, 10.4, .05, 2.9, ("#54382c", "#4a3026", "#5f4133"), wide=.2) + plankdoor(R, 2.3, 2.1, .05, 2.75, ("#a56c44", "#97603b", "#b27a50"), leaves=1, braces="#8a5633") + [q for s in (5.5, 7.9, 9.2) for q in leaf(R, s, .95, .1, 2.75, "#a0683f", dark, ((.15, .85, .72, .95),))] + levels(L, 0, 10.4, .05, 2.9, tones, wide=.2) + levels(B, 0, 6.4, .05, 2.9, tones, wide=.2)
    b += slope(4.2, 6.6, 5.0, 8.4, 5.35, 4.15, tile, rib, axis="t", over=(0, 0), step=.35) + [body([(4.35, 4.2), (6.05, 3.35), (6.05, 4.35), (4.35, 5.25)], 5.2, 8.2, pale[1])] + lit(((6.05, 5.2), (6.05, 8.2)), [(.8, .8, 3.45, 4.25, 1), (2.2, .8, 3.45, 4.25, 1)], dark) + lit(L, [(3.0, .8, 1.4, 2.2, 2), (7.2, .8, 1.4, 2.2, 2)], dark, out=.06) + lit(B, [(3.2, .8, 4.2, 5.0, 2), (3.2, 1.0, 1.2, 2.2, 2)], dark, out=.06)
    b += [slab(-6.2, -2.6, -.6, 5.2, 0, 1.9, "#a0453f")] + slope(-6.4, -4.4, -.8, 5.4, 1.85, 2.45, "#a35a4c", axis="t", over=(0, 0)) + slope(-4.4, -2.4, -.8, 5.4, 2.45, 1.85, "#a35a4c", axis="t", over=(0, 0)) + [body([(-6.2, 1.88), (-2.6, 1.88), (-4.4, 2.42)], -.6, -.5, "#a0453f")] + [on(((-6.2, -.6), (-2.6, -.6)), .7, 2.9, .05, 1.85, "#8f3b36", out=.04), on(((-6.2, -.6), (-2.6, -.6)), 1.77, 1.82, .05, 1.85, "#6d2c28", out=.055)]
    b += lane((-6.0, -6.2), (9.0, -6.2), "lattice", "#8fae98", None, None, 1.15, 3.2) + clump(8.6, -4.2, 2.0, 1.3, "#7daa40", "#8dba50") + clump(-6.0, -3.6, 2.0, 1.3, "#7daa40", "#8dba50")
    put("1106006110", "Odnowiona stodoła z jasnym szczytem, ul. Młyńska 68", "a restored timber barn on a lawn: a front of broad red-brown level boards like a pair of gates, a gable of fresh pale upright boards with one tiny window, brown ribbed sheet, on the right side a braced gate, narrow doors and a long dormer; a red sheet garage stands beside it. The left side and the back are guessed.",
        [22.9910370, 53.8412116], 6.4, 10.4, colors(log_, tile, dark, "#8a7f74", door="#a56c44"), b, cap=[1, 5.4, 1, 9.4], seen="the front and the right side")


def outer(street):
    """Garages and barns of Pensjonatowa, Konarskiego, Storczykowa, Turystyczna, Weterynaryjna, Ziemiańska and Łazienna."""
    put = writer(street, "ulica Pensjonatowa", "2024-08")
    white, zinc, rib, brown, dark = "#dadad6", "#bfc3bf", "#a5aaa6", "#4f3430", "#3a3230"
    F, G, R, B, K = wall(5.6), wall(10.1, 0, 5.6), side(10.1, 11.0), back(10.1, 11.0, 6.8), back(6.6, 6.3, 1.6)
    b = [prism([(.4, 0), (5.6, 0), (5.6, 6.3), (1.6, 6.4)], LOW, 2.75, white), across(5.55, 10.1, [(0, LOW), (6.3, LOW), (6.3, 3.2), (2.4, 4.05), (0, 3.6)], white), across(6.8, 10.1, [(6.3, LOW), (11.0, LOW), (11.0, 2.5), (6.3, 3.2)], white)]
    b += slope(-2.3, 5.5, -.5, 2.4, 2.7, 3.2, zinc, rib, over=(0, 0), step=.22) + slope(.2, 5.5, 2.4, 6.6, 3.2, 2.3, zinc, rib, over=(0, 0), step=.4) + slope(5.35, 10.35, -.45, 2.4, 3.55, 4.15, zinc, rib, over=(0, 0), step=.22) + slope(5.35, 10.35, 2.4, 6.5, 4.15, 3.2, zinc, rib, over=(0, 0), step=.4) + slope(6.6, 10.3, 6.5, 11.2, 3.2, 2.5, zinc, rib, over=(0, 0), step=.4)
    b += [slab(-2.3, 5.5, -.56, -.48, 2.45, 2.74, dark), slab(5.35, 10.35, -.51, -.43, 3.3, 3.6, dark), slab(-2.2, -2.06, -.4, -.26, 0, 2.6, "#5a3a34"), slab(-2.3, -2.2, -.5, 2.0, 2.45, 2.75, dark)] + garage(F, 2.65, 2.5, 2.15, brown, "#3d2825", n=6) + garage(G, 2.35, 2.6, 2.75, brown, "#3d2825", n=7)
    b += lit(R, [(3.0, 1.1, 1.4, 2.4, 2), (8.0, 1.1, 1.4, 2.2, 2)], WHITE) + lit(B, [(1.6, 1.1, 1.2, 2.1, 2)], WHITE) + lit(K, [(2.4, 1.0, 1.2, 2.0, 2)], WHITE) + tree(12.0, -2.6, 3.4, .2, 7.0, ("#3a4a34", "#44563c", "#32402c"))
    put("978800785", "Garaże pod jasną blachą, ul. Pensjonatowa 3", "two garages beside a house, a lower and a higher one, white walls under pale ribbed sheet with dark fascia boards and brown up-and-over doors; the lower roof runs on to the left over an open passage on one post. A dark conifer hides the right end; the sides and the back are guessed.",
        [22.9205792, 53.8660201], 10.1, 11.1, colors(white, zinc, WHITE, "#a9a9a4", door=brown), b, cap=[6, 9.6, 1, 10], seen="the front")

    put = writer(street, "ulica Pensjonatowa", "2013-05")
    black, tones, roof, white_ = "#3d352f", ("#3d352f", "#332c27", "#484038", "#50473f"), "#6a5a50", "#c9c8c4"
    F, L, R, B = wall(7.0), left(11.9), side(7.0, 11.9), back(7.0, 11.9)
    b = gable(0, 7.0, 0, 11.9, 3.35, 6.75, 3.35, 3.5, black, roof, "#5c4e45", f=.15, k=.2, l=.45, r=.45, step=.6) + planks(F, 0, 7.0, .1, 3.3, tones, wide=.2) + [on(F, .1 + .2 * k, .28 + .2 * k, 3.36, 6.65 - .97 * max(3.5 - (.1 + .2 * k), (.28 + .2 * k) - 3.5) - .06, tones[k % 4], out=.05) for k in range(34) if 3.5 < 6.65 - .97 * max(3.5 - (.1 + .2 * k), (.28 + .2 * k) - 3.5) - .06] + [on(F, 0, 7.0, 3.28, 3.36, "#5a5048", out=.08)]
    b += [on(F, 2.35, 3.05, 2.25, 2.95, "#4a3a40", out=.08)] + [on(F, .9 + .45 * k, 1.3 + .45 * k, .05, .95, white_, out=.09) for k in range(3)] + planks(L, 0, 11.9, .1, 3.3, tones, wide=.24) + planks(R, 0, 11.9, .1, 3.3, tones, wide=.24) + planks(B, 0, 7.0, .1, 3.3, tones, wide=.24) + [on(R, 4.4, 7.2, .1, 2.6, "#50463e", out=.07), on(R, 5.77, 5.83, .1, 2.6, "#2b2521", out=.085)]
    b += lit(L, [(3.0, .7, 1.6, 2.2, 1), (8.6, .7, 1.6, 2.2, 1)], "#5a5048", out=.06) + [slab(-1.3, -.1, .3, .4, .1, 1.7, "#a39a8e"), slab(7.1, 8.1, .2, .3, .1, 1.6, "#8f857a")] + clump(4.7, -1.6, 2.2, 2.0, "#7d9a48", "#8aa855")
    put("978800808", "Czarna stodoła nad jeziorem, ul. Pensjonatowa 35", "a barn of blackened upright boards by the lake, its steep gable to the lane with one shut hatch and white bags stacked at its foot, pale gates on either side; seen in May 2013. The long sides and the back are guessed.",
        [22.9238335, 53.8675274], 7.0, 11.9, colors(black, roof, "#5a5048", "#5a5048"), b, cap=[1, 6, 1, 11], seen="the gable")

    put = writer(street, "ulica Stanisława Konarskiego", "2024-08")
    brown, tones, dark, red, rib, ochre = "#5e3630", ("#5e3630", "#54302b", "#683d36"), "#33292a", "#a05048", "#8d453e", "#a5783c"
    F, G, L, R, B = wall(8.0, 0, 3.8), wall(3.8, 1.2), ((0, 8.2), (0, 1.2)), side(8.0, 8.2), back(8.0, 8.2)
    b = [body([(3.8, LOW), (8.0, LOW), (8.0, 3.35), (3.8, 3.95)], 0, 8.2, brown), body([(0, LOW), (3.85, LOW), (3.85, 3.45), (0, 3.0)], 1.2, 8.2, ochre)] + slope(3.7, 8.5, -.5, 8.5, 3.98, 3.3, red, rib, axis="t", over=(0, 0), step=.4) + slope(-.3, 3.8, .9, 8.5, 2.98, 3.47, red, rib, axis="t", over=(0, 0), step=.4)
    b += levels(F, 0, 4.2, .05, 3.3, tones, wide=.13) + garage(F, 2.1, 2.7, 2.4, dark, "#241d1e", n=8) + [on(F, .6, 3.6, 2.4, 2.46, "#6a5a56", out=.06)] + levels(R, 0, 8.2, .05, 3.2, tones, wide=.2) + leaf(R, 1.0, .9, .1, 2.2, "#8a5038", "#7a463a") + lit(R, [(2.6, 1.0, 1.1, 2.4, 2), (5.6, 1.1, 1.1, 2.4, 2)], WHITE, out=.06) + pipes([(7.95, -.1)], 3.2, "#7a4038")
    b += levels(G, 0, 3.8, .05, 2.9, (ochre, "#97702f", "#b38444"), wide=.2) + leaf(G, 1.9, .95, .1, 2.1, "#6a4a30") + lit(L, [(3.4, 1.0, 1.4, 2.3, 2)], WHITE) + lit(B, [(2.0, 1.0, 1.4, 2.3, 2), (5.8, 1.0, 1.4, 2.3, 2)], WHITE)
    put("1106005691", "Garaż z ciemnoczerwonych desek, ul. Konarskiego 46", "a garage of dark red level boards under one red sheet slope that falls to the right, a nearly black sectional door in front and a door with a white window on the right side; an ochre part beside it. The left part and the back are guessed.",
        [22.9701150, 53.8555379], 8.0, 8.2, colors(brown, red, WHITE, "#6a5a54", door=dark), b, cap=[4.4, 7.4, .8, 7.4], seen="the right half of the front and the right side")

    put = writer(street, "ulica Storczykowa", "2024-08")
    white, sheet, green, trim = "#eeeeea", "#a5b1b8", "#3f8a3c", "#5a3f38"
    F, L, R, B = wall(8.1), left(8.5), side(8.1, 8.5), back(8.1, 8.5)
    b = [slab(0, 8.1, 0, 8.5, LOW, 3.15, white), tent([(-.55, -.55), (8.65, -.55), (8.65, 9.05), (-.55, 9.05)], [(4.0, 4.15), (4.1, 4.35)], 3.05, 4.55, sheet, under=trim)] + foot((F, L, R, B), .35, "#4f7a4c") + lit(F, [(3.4, 1.25, 1.6, 2.6, 1)], "#6a5a52", sill="#6a5a52") + pipes([(8.02, -.1)], 3.1, trim)
    for s in (2.35, 5.95):
        b += [on(R, s - 1.35, s + 1.35, .05, 2.65, green, out=.05)] + joints(R, s - 1.35, s + 1.35, [.55, 1.05, 1.55, 2.0], "#2f6a2e", .065, .025) + [on(R, s - 1.2 + .62 * k, s - .68 + .62 * k, 2.1, 2.5, "#dfe5d8", out=.07) for k in range(4)]
    b += [on(R, a, a + .22, .3, 3.0, white, out=.09) for a in (0, 3.95, 8.28)] + lit(L, [(4.2, 1.2, 1.6, 2.6, 2)], "#6a5a52") + lit(B, [(2.4, 1.2, 1.6, 2.6, 2), (5.8, 1.2, 1.6, 2.6, 2)], "#6a5a52") + [slab(10.2 + .9 * k, 11.0 + .9 * k, -2.0, -1.0, 0, .9 - .1 * (k % 2), "#a9a498") for k in range(5)]
    put("1107489446", "Biały garaż z zielonymi bramami, ul. Storczykowa 63", "a neat white garage under a low hipped roof of bluish sheet: a single window towards the street, and on its right side two green gates with little glazed lights at the top between white piers. The other two sides are guessed.",
        [22.9836480, 53.8353879], 8.1, 8.5, colors(white, sheet, "#6a5a52", "#4f7a4c", door=green), b, cap=[1, 7, 1, 7.5], seen="the front and the right side")

    put = writer(street, "ulica Turystyczna", "2023-10")
    tin, line_, lid = "#84898a", "#6f7475", "#a5a29a"
    F, L, R, B = wall(21.4), left(5.8), side(21.4, 5.8), back(21.4, 5.8)
    b = pent(0, 21.4, 0, 5.8, 2.1, 2.45, tin, lid, "#928f87", over=(.05, .12), step=1.0) + [on(q, .4 * k, .4 * k + .04, .05, h, line_, out=.02) for q, n, h in ((F, 21.4, 2.05), (B, 21.4, 2.35), (L, 5.8, 2.05), (R, 5.8, 2.05)) for k in range(1, int(n / .4))] + [on(F, 2.65 * k, 2.65 * k + .09, .02, 2.1, "#5a5e5f", out=.035) for k in range(1, 8)]
    b += [on(F, 13.3, 14.6, .05, 1.95, "#2b2a2a", out=.04)] + [on(B, .2 + 2.67 * k, 2.5 + 2.67 * k, .05, 2.0, c, out=.05) for k, c in enumerate(("#7a8486", "#8a5a48", "#7a8486", "#6a7a6c", "#7a8486", "#8a5a48", "#7a8486", "#6a7a6c"))] + clump(-3.6, -6.0, 4.6, 4.8, "#4f5f38", "#5d6d44")
    put("245272624", "Szereg blaszanych garaży przy bloku, ul. Turystyczna 10", "eight garages of grey ribbed sheet standing in one row at the edge of a yard, their backs to Turystyczna: a plain ribbed wall with one dark gap in it, as the picture shows. The gates on the far side are guessed.",
        [23.0095588, 53.8581239], 21.4, 5.8, colors(tin, lid, WHITE, line_), b, cap=[1, 20, 1, 5], seen="the long wall towards the street")

    put = writer(street, "ulica Weterynaryjna", "2012-07")
    white, green, tones, roof, rib, dark = "#dfe0e0", "#4a5f50", ("#4a5f50", "#425548", "#536959"), "#5f7a6e", "#516a5f", "#34453b"
    F, L, R, B = wall(8.9), left(15.3), side(8.9, 15.3), back(8.9, 15.3)
    b = gable(0, 8.9, 0, 15.3, 5.55, 6.75, 5.55, 4.45, "#3f5145", roof, rib, f=.35, k=.35, l=.5, r=.5, step=.4, trim="#5f7a68") + [on(q, 0, n, -.3, 2.68, white, out=.03) for q, n in ((F, 8.9), (L, 15.3), (R, 15.3), (B, 8.9))] + levels(F, 0, 8.9, 2.75, 5.45, tones, wide=.15) + [q for k in range(6) for y in [5.47 + .17 * k] for q in [on(F, (y - 5.5) / .27 + .25, 8.65 - (y - 5.5) / .27, y, y + .155, tones[k % 3], out=.03)]]
    b += [on(F, s, s + .12, 2.7, 5.5 + t, dark, out=.06) for s, t in ((0, 0), (4.4, 1.0), (8.78, 0))] + levels(L, 0, 15.3, 2.75, 5.45, tones, wide=.15) + levels(R, 0, 15.3, 2.75, 5.45, tones, wide=.15) + levels(B, 0, 8.9, 2.75, 5.45, tones, wide=.15) + [on(q, 0, n, 2.65, 2.75, dark, out=.05) for q, n in ((F, 8.9), (L, 15.3), (R, 15.3), (B, 8.9))]
    b += lit(R, [(5.4, 1.1, 3.3, 4.9, 2), (9.4, 1.1, 3.3, 4.9, 2), (12.6, 1.1, 3.3, 4.9, 2)], dark, out=.06) + pipes([(8.85, -.1)], 5.4, "#2b3530") + [on(B, 2.6, 6.2, .05, 2.6, "#4f5f56", out=.05)] + lit(L, [(4.0, 1.0, 1.4, 2.1, 2), (10.4, 1.0, 1.4, 2.1, 2)], dark) + lit(B, [(4.45, 1.2, 3.5, 4.7, 2)], dark, out=.06)
    b += [slab(-1.4 + .5 * k, -.95 + .5 * k, -2.2, -1.0, .05 + .2 * j, .24 + .2 * j, ("#8a6a5a", "#a5806a", "#75594c")[(k + j) % 3]) for k in range(5) for j in range(4 - abs(k - 2))] + tree(12.4, -4.0, 4.4, .8, 5.4, ("#4f5f34", "#5d6d40", "#435228"))
    put("466540908", "Zielona stodoła na białej podmurówce, ul. Weterynaryjna 4", "a tall barn in two halves: a white rendered storey without a window below, as both pictures show, and above it walls of dark green level boards with corner posts under a green sheet roof; seen in July 2012. The right side has windows upstairs behind a tree; the back, turned to Mazurska, now stands behind pines and is guessed.",
        [22.9556648, 53.8443970], 8.9, 15.3, colors(white, roof, dark, "#a9aaa8", door="#4f5f56"), b, cap=[1, 7.9, 1, 14.3], seen="the front and both long sides in part")

    put = writer(street, "ulica Ziemiańska", "2024-09")
    clay, joint, brown, rib, pale, cement, sheet = "#b39a80", "#9a826a", "#6f564e", "#604a43", "#c4baa6", "#8f8a80", "#8f999f"
    F, L, M, R, B = wall(6.5, 0, 1.6), ((1.6, 13.1), (1.6, 0)), ((0, 29.4), (0, 13.2)), side(6.5, 29.4), back(6.5, 29.4)
    b = [body([(1.6, LOW), (6.5, LOW), (6.5, 3.2), (4.2, 5.3), (1.6, 3.1)], 0, 13.2, clay), body([(0, LOW), (6.5, LOW), (6.5, 3.4), (3.5, 5.6), (0, 3.3)], 13.1, 29.4, pale)]
    b += slope(1.2, 4.2, -.3, 13.0, 2.8, 5.4, brown, rib, axis="t", over=(0, 0), step=.4) + slope(4.2, 6.9, -.3, 13.0, 5.4, 2.85, brown, rib, axis="t", over=(0, 0), step=.4) + slope(.5, 1.7, 8.6, 13.0, 2.5, 2.95, brown, axis="t", over=(0, 0)) + slope(-.4, 3.5, 13.0, 29.7, 3.05, 5.7, cement, "#7f7a71", axis="t", over=(0, 0), step=.8) + slope(3.5, 6.9, 13.0, 29.7, 5.7, 3.1, cement, "#7f7a71", axis="t", over=(0, 0), step=.8)
    b += blockwork(F, 0, 4.9, .1, 3.0, joint, .22, .5, .015) + blockwork(L, 0, 13.1, .1, 2.8, joint, .22, .5, .015) + lit(L, [(3.4, 1.1, 1.2, 2.5, 2)], WHITE) + leaf(L, 5.4, .95, .1, 2.4, "#6a3f38") + [on(M, 13.0, 15.4, .05, 2.4, "#6a4a44", out=.04)] + lit(M, [(3.0, .8, 1.7, 2.4, 1), (9.6, .8, 1.7, 2.4, 1)], "#5a5048")
    b += [slab(1.7, 5.6, -2.6, 0, LOW, 2.05, sheet)] + slope(1.4, 9.4, -3.0, 0, 2.05, 2.7, "#9fa9ae", "#8c969b", over=(0, 0), step=.5) + [slab(9.1, 9.22, -2.8, -2.68, 0, 2.1, "#7a5a48"), on(wall(5.6, -2.6, 1.7), 1.3, 1.8, 1.0, 1.4, "#4a4f52", out=.04)] + lit(R, [(3.0, 1.0, 1.4, 2.3, 2), (8.0, 1.0, 1.4, 2.3, 2), (16.0, .8, 1.7, 2.4, 1), (24.0, .8, 1.7, 2.4, 1)], WHITE) + lit(B, [(3.2, 1.0, 1.4, 2.2, 2), (3.4, .9, 3.8, 4.6, 1)], "#5a5048")
    put("1107489451", "Długi budynek gospodarski z bloczków, ul. Ziemiańska 1", "a long farm building in two lengths behind a field: the near one of bare clay-coloured blocks under brown sheet with a blank gable, a door and a white window at the side, the far one rendered pale under old cement sheets; a tin lean-to with a canopy at its end. The right side and the back are guessed.",
        [22.9679577, 53.8355633], 6.5, 29.5, colors(clay, brown, WHITE, "#a39480", door="#6a3f38"), b, cap=[2.5, 5.8, 1, 12], seen="the front gable and the left side")

    put = writer(street, "ulica Łazienna", "2024-08")
    white, edge, red, brick = "#e3e3de", "#4a4543", ("#9a3a32", "#8d342d", "#a84239"), "#a0503f"
    F, L, B, R, K = wall(5.1), left(14.8), back(5.1, 14.8), ((5.1, 2.2), (5.1, 14.7)), wall(6.75, 0, 5.1)
    b = [body([(0, LOW), (5.1, LOW), (5.1, 4.25), (0, 5.2)], 0, 14.8, white), slab(5.0, 6.75, 0, 2.2, LOW, 2.75, white)] + slope(-.12, 5.4, -.15, 15.0, 5.2, 4.2, "#5a5452", axis="t", over=(0, 0), thick=.12) + slope(5.1, 6.95, -.2, 2.4, 2.95, 2.7, "#5a5452", axis="t", over=(0, 0)) + [slab(-.14, -.02, -.15, 15.0, 5.12, 5.38, edge)]
    b += lit(F, [(1.5, 1.2, 2.9, 4.1, 2), (3.7, 1.2, 2.9, 4.0, 2), (1.5, 1.2, .9, 2.0, 2)], WHITE) + leaf(F, 3.7, .95, .1, 2.1, "#5a4a42") + lit(K, [(.85, .8, 1.2, 2.0, 1)], WHITE) + windows(R, 3, 12.5, 1.1, 2.6, 3.7, WHITE) + lit(R, [(4.0, 1.2, .9, 2.0, 2), (9.0, 1.2, .9, 2.0, 2)], WHITE) + lit(B, [(2.5, 1.2, 2.7, 3.8, 2), (2.5, 1.2, .9, 2.0, 2)], WHITE)
    b += stack(.6, 1.0, 4.9, 5.7, brick, .8, .6, pattern="brick") + [slab(.5, .66, .92, 1.08, 5.7, 6.6, "#c9cccc")] + [q for k in range(6) for q in cypress(.5 + 1.25 * k, -1.5, 1.35, 5.4 + .5 * (k % 3), ("#4a6a38", "#557844", "#406030"))] + planks(wall(6.9, -3.0, -.2), 0, 7.1, .1, 1.6, red, wide=.16)
    put("1106005723", "Biały budynek za żywotnikami, ul. Łazienna 52", "a narrow building along the edge of a plot whose whole left side is one tall white wall without a window, as the picture shows, with a brick chimney and a steel pipe at the corner. A row of thujas behind a red board fence hides the front, whose windows are guessed like the right side and the back.",
        [22.9705210, 53.8483657], 6.8, 14.9, colors(white, "#5a5452", WHITE, "#b5b4ae", door="#5a4a42", chimney=brick), b, cap=[1, 4.2, 1.6, 14], seen="the left side")

    put = writer(street, "ulica Łazienna", "2024-09")
    cream, edge, old, brown = "#d6c8a9", "#6a3a34", ("#8a8074", "#7d7469", "#978d80"), "#5a3f34"
    F, L, R, B = wall(6.1), left(10.2), side(6.1, 10.2), back(6.1, 10.2)
    b = [body([(0, LOW), (6.1, LOW), (6.1, 5.2), (0, 4.05)], 0, 10.2, cream)] + slope(-.35, 6.15, -.3, 10.4, 4.0, 5.24, "#5f5652", axis="t", over=(0, 0), thick=.1) + slope(-.35, 6.15, -.36, -.28, 3.86, 5.1, edge, axis="t", over=(0, 0), thick=.24) + [slab(6.05, 6.2, -.3, 10.4, 5.1, 5.38, edge)]
    b += lit(F, [(2.4, 1.25, 3.0, 3.85, 2)], brown) + leaf(F, 4.3, 1.0, .1, 2.2, brown) + lit(F, [(1.6, 1.2, .9, 2.0, 2)], brown) + lit(L, [(3.0, 1.1, 1.0, 2.2, 2), (7.2, 1.1, 1.0, 2.2, 2)], brown) + lit(B, [(3.0, 1.2, 2.8, 3.8, 2), (3.0, 1.2, .9, 2.0, 2)], brown) + stack(5.0, 7.0, 4.9, 6.0, "#d9d6ce", .8, .6) + clump(4.6, -1.0, 2.0, 2.6, "#5d7a3c", "#6d8a48")
    b += [slab(t, t + .12, d, d + .12, 0, 2.6 + (.5 if t > -3 else 0), old[k % 3]) for k, (t, d) in enumerate(((-4.6, -4.4), (-3.0, -4.6), (-1.4, -4.8), (.2, -5.0), (-4.6, -1.6), (.2, -1.8), (-2.2, -1.7)))] + [slab(-4.6, .3, -4.95 + .02 * k, -4.9 + .02 * k, y, y + .2, old[k % 3]) for k, y in enumerate((.3, 1.0, 1.7, 2.3))] + [slab(.24, .3, -5.0, -1.7, y, y + .2, old[k % 3]) for k, y in enumerate((.3, 1.1, 1.9, 2.5))] + slope(-4.9, .5, -5.2, -1.4, 2.6, 3.15, "#8a8078", over=(0, 0), step=.6) + [slab(-4.2 + .4 * k, -3.84 + .4 * k, -3.6, -2.4, .05 + .3 * j, .32 + .3 * j, ("#b98a60", "#a5774f", "#c99a70")[(k + j) % 3]) for k in range(10) for j in range(3)]
    put("1106005745", "Kremowy budynek z drewutnią, ul. Łazienna", "a small cream building of two low floors under one slope with a dark red edge, a brown window high in the front and a right side that is one plain wall, as two pictures show; before it an open wood store nailed together of grey boards. The left side, the lower windows and the back are guessed.",
        [22.9675300, 53.8496410], 6.1, 10.2, colors(cream, "#5f5652", brown, "#a89c82", door=brown, chimney="#d9d6ce"), b, cap=[1, 5.2, 1, 9.2], seen="the front and the right side")


def substation(t0, t1, d1, near, far, skin, lid, foot_, door, vents):
    """A small brick transformer house in render: walls under a nearly flat slab, a steel double door with louvres at its foot and narrow
    louvred slits under the eave. `door` is (along, width, head), `vents` are (along, width, sill, head)."""
    F, L, R, B = wall(t1 - t0, 0, t0), left(d1), side(t1, d1), back(t1, d1, t0)
    b = pent(t0, t1, 0, d1, near, far, skin, lid, over=(.12, .15), thick=.12) + foot((F, L, R, B), .3, foot_)
    s, w, y = door
    b += [on(F, s - w / 2, s + w / 2, .05, y, "#6a4438", out=.05), on(F, s + w * .22, s + w * .24, .05, y, "#4a2f27", out=.065)] + [q for a, z in ((s - w * .42, s - w * .02), (s + w * .02, s + w * .42)) for q in joints(F, a, z, [.15 + .1 * k for k in range(5)], "#3f2a24", .065, .035)]
    for s, w, y0, y1 in vents:
        b += [on(F, s - w / 2, s + w / 2, y0, y1, "#4a3028", out=.04)] + joints(F, s - w / 2, s + w / 2, [y0 + .05 + .07 * k for k in range(int((y1 - y0) / .07))], "#7a5a4c", .055, .02)
    for q in (L, R, B):
        n = d1 if q is not B else t1 - t0
        b += [on(q, n * .3, n * .7, min(near, far) - .5, min(near, far) - .32, "#4a3028", out=.04)]
    return b


def small(street):
    """Little buildings close to the pavement: a studio, transformer houses, garages, kiosks and garden shelters."""
    put = writer(street, "ulica Adama Mickiewicza", "2024-09")
    white, dark, rib, frame = "#e3e2de", "#4a5250", "#3f4644", "#34383a"
    F, L, R, B = wall(6.5), left(4.4), side(6.5, 4.4), back(6.5, 4.4)
    b = gable(0, 6.5, 0, 4.4, 2.8, 4.3, 2.8, 3.05, white, dark, rib, f=.35, k=.15, l=.4, r=.4, step=.4, trim=dark) + lit(F, [(2.9, 2.0, 1.2, 2.45, 1)], frame, sill=frame, glass="#9aa0a4") + leaf(F, 4.65, .8, .3, 2.35, frame) + [on(F, 5.35, 5.6, 1.3, 1.65, "#2f3335", out=.08), on(F, 4.92, 5.02, 2.5, 2.85, "#2f3335", out=.1), slab(4.0, 5.6, -1.0, 0, 0, .28, "#9a9a98"), slab(3.9, 5.7, -1.35, -1.0, 0, .14, "#9a9a98")]
    b += lit(R, [(2.2, .9, 1.4, 2.2, 2)], WHITE) + lit(L, [(2.2, .9, 1.4, 2.2, 2)], WHITE) + [across(0, 6.5, [(4.3, LOW), (7.9, LOW), (7.9, 2.9), (5.2, 4.5), (4.3, 4.2)], white)] + slope(-.3, 6.8, 4.55, 5.2, 4.3, 4.6, "#8f979a", over=(0, 0)) + slope(-.3, 6.8, 5.2, 8.3, 4.6, 2.75, "#8f979a", "#7f878a", over=(0, 0), step=.4)
    b += lit(back(6.5, 7.9), [(2.0, 1.1, 1.0, 2.1, 2), (4.6, 1.1, 1.0, 2.1, 2)], WHITE)
    put("gugik-761740-671050", "Mały biały lokal pod blokami, ul. Mickiewicza 23a", "a tiny white gabled house in front of the blocks of flats: one wide window in a dark frame and a graphite door up two steps under dark verge boards. Its lettering is left out. Behind it a part under grey sheet, missing from the map, was added from the survey; that part, the sides and the back are guessed.",
        [22.9797156, 53.8380000], 6.5, 4.4, colors(white, dark, WHITE, "#b5b4b0", door=frame), b, cap=[1, 5.5, 1, 3.8], seen="the front")

    brown = "#7a4f3e"
    b = substation(0, 5.6, 5.3, 3.15, 3.0, "#efefeb", "#4a4a4a", brown, (1.55, 1.6, 2.35), [(.55 + 1.35 * k, .95, 2.65, 2.82) for k in range(4)]) + [slab(4.3, 5.5, -.5, -.1, 0, 1.15, "#cfcfc9")]
    put("gugik-761706-671027", "Biała stacja transformatorowa, ul. Mickiewicza 25", "a white transformer house on a brown foot at the entrance to the blocks: a brown steel double door with louvres and four slits under a flat roof, a pale meter box beside it. Signs are left out. The sides and the back, with a slit each, are guessed.",
        [22.9792435, 53.8377897], 5.6, 5.3, colors("#efefeb", "#4a4a4a", WHITE, brown, door="#6a4438"), b, cap=[1, 4.6, 1, 4.3], seen="the front")

    put = writer(street, "ulica Konwaliowa", "2024-08")
    b = substation(0, 5.3, 5.4, 3.25, 2.9, "#f0f0ec", "#5a5a58", "#d5d4ce", (1.4, 1.5, 2.45), [(.85, .85, 2.6, 2.76), (1.85, .85, 2.6, 2.76)]) + [slab(.05, .6, .1, .8, 3.2, 3.5, "#4f4f4e"), slab(4.7, 5.25, .1, .8, 3.2, 3.5, "#4f4f4e")]
    put("gugik-761905-670409", "Stacja transformatorowa przy rondzie, ul. Konwaliowa", "a snow-white transformer house by the road, a brown double door at the left with two slits over it, the rest of the front plain, as the picture shows, and two little dark hoods on the roof. Signs are left out. The sides and the back are guessed.",
        [22.9816916, 53.8321334], 5.3, 5.4, colors("#f0f0ec", "#5a5a58", WHITE, "#d5d4ce", door="#6a4438"), b, cap=[1, 4.3, 1.2, 4.4], seen="the front")

    put = writer(street, "ulica Kwaśna", "2024-08")
    drab, red, groove, lid, wood = "#c9bfb2", "#a0523a", "#8a4632", "#7a736c", "#6a4438"
    F, L, R, B = wall(5.0), left(5.9), side(5.0, 5.9), back(5.0, 5.9)
    b = pent(0, 5.0, 0, 5.9, 2.75, 2.3, drab, "#5f5a56", axis="t", over=(.12, .15), thick=.12) + [slab(-.14, 0, -.12, 5.9, LOW, 2.98, "#d9d2c6"), on(F, .75, 4.0, .1, 2.12, "#6a3a2c", out=.03), on(F, .85, 3.9, .1, 2.02, red, out=.05)] + [on(F, .85 + .16 * k, .88 + .16 * k, .1, 2.02, groove, out=.065) for k in range(1, 19)]
    b += [slab(4.9, 5.15, -.5, 6.0, 2.24, 2.36, wood)] + lit(R, [(3.0, .8, 1.3, 1.95, 2)], WHITE) + lit(B, [(2.5, .9, 1.3, 1.95, 2)], WHITE) + lit(L, [(3.0, .8, 1.5, 2.1, 2)], WHITE) + lane((4.4, -2.6), (9.6, -2.6), "pales", "#8a5f4c", None, None, 1.35, 2.4) + gate((.2, -2.6), (4.2, -2.6), 1.3, "#7a4a3c", fill="iron")
    put("gugik-761455-672109", "Garaż z rdzawą bramą, ul. Kwaśna 2", "a small garage in drab render whose flat slope falls to the right, with a parapet at the left edge and a rust-red ribbed gate; a fence of pales with a mesh gate stands before it. The sides and the back are guessed.",
        [22.9763690, 53.8476154], 5.0, 5.9, colors(drab, "#5f5a56", WHITE, "#b0a698", door=red), b, cap=[1, 4, 1, 5], seen="the front")

    put = writer(street, "ulica Kwaśna", "2024-09")
    b = substation(0, 4.6, 4.5, 3.05, 3.2, "#d9dad8", "#7a5a50", "#b5b5b1", (1.35, 1.35, 2.3), [(1.75, 3.2, 2.5, 2.72)]) + [slab(.1, .9, .3, 1.0, 3.1, 3.4, "#a0604c")] + tree(6.0, -.6, 4.0, .8, 6.0, ("#4a6a34", "#557840", "#3f5c2c")) + clump(4.6, -2.0, 1.8, 2.2, "#4a6a34", "#557840")
    put("gugik-761167-671621", "Stacja transformatorowa w krzakach, ul. Kwaśna 34", "a pale grey transformer house half swallowed by hazel bushes: a dark brown double door and one long louvred slit above it; the right part of the front is plain as far as the leaves let one see. Signs are left out. The sides and the back are guessed.",
        [22.9715205, 53.8434100], 4.7, 4.5, colors("#d9dad8", "#7a5a50", WHITE, "#b5b5b1", door="#4a3028"), b, cap=[1, 3.6, 1, 3.6], seen="the left half of the front")

    put = writer(street, "ulica Mostowa", "2024-09")
    pale, sheet, band, dark, post = "#d5d3cc", "#c5cacb", "#e6e4de", "#3a3330", "#8f9496"
    F, L, R, B = wall(6.7), left(5.9), side(6.7, 5.9), back(6.7, 5.9)
    b = [slab(0, 6.7, 5.7, 5.9, LOW, 3.0, pale), slab(0, .15, .1, 5.8, LOW, 3.0, pale), slab(6.55, 6.7, .1, 5.8, LOW, 3.0, pale), slab(0, 6.7, 3.6, 3.7, LOW, 3.0, dark), slab(0, 6.7, .1, 5.8, 2.95, 3.05, pale)] + slope(-.3, 3.35, -.4, 6.0, 2.9, 3.95, sheet, "#b0b6b8", axis="t", over=(0, 0), step=.4) + slope(3.35, 7.0, -.4, 6.0, 3.95, 2.9, sheet, "#b0b6b8", axis="t", over=(0, 0), step=.4) + [body([(.1, 3.02), (6.6, 3.02), (3.35, 3.88)], 0, .12, pale)]
    b += [slab(-.1, 6.8, -.5, -.42, 3.0, 3.6, band)] + [slab(t, t + .12, -.4, -.28, 0, 3.0, post) for t in (0, 3.3, 6.6)] + [slab(0, 6.7, -.3, 3.6, 0, .18, "#8a6a58")]
    b += [slab(t, t + .5, d, d + .4, y, y + .42, c) for k, c in enumerate(("#c95a6a", "#5a8ac0", "#e0b04a", "#d98ab0", "#6aa86a", "#e8e4dc", "#7a5aa0", "#d0604a")) for t, d, y in ((.4 + .75 * k, 3.1, .9), (.5 + .72 * k, 3.15, 1.6), (.35 + .78 * k, 3.12, 2.2)) if t < 6.1]
    b += [slab(-3.4 + 1.2 * k, -2.4 + 1.2 * k, -.35, -.25, .1, 1.95, "#dcdcd8") for k in range(3)] + [slab(-3.35 + 1.2 * k + .24 * i, -3.2 + 1.2 * k + .24 * i, -.4, -.35, .3 + .4 * j, .55 + .4 * j, ("#5a6a7a", "#8a5a6a", "#5a7a6a", "#3a3a3c")[(i + j + k) % 4]) for k in range(3) for i in range(4) for j in range(4)]
    b += lit(L, [(3.0, .9, 1.4, 2.2, 2)], WHITE) + lit(R, [(3.0, .9, 1.4, 2.2, 2)], WHITE) + lit(B, [(3.3, 1.0, 1.5, 2.3, 2)], WHITE)
    put("gugik-761790-671769", "Budka z pamiątkami, ul. Mostowa", "a souvenir stall on the way to the lake: an open front under a low gable of pale sheet with a blank white board, coloured wares on the shelves and racks beside it. The writing is left out. The sides and the back are guessed.",
        [22.9810768, 53.8444241], 6.8, 5.9, colors(pale, sheet, WHITE, "#a9a59c", door=dark), b, cap=[1, 5.7, 1, 5], seen="the open front")

    put = writer(street, "ulica Pamięci Narodowej", "2024-09")
    plank, tones, lid = "#7a5044", ("#7a5044", "#6d463b", "#875a4d"), "#5a4540"
    F, L, R, B = wall(3.95), left(6.5), side(3.95, 6.5), back(3.95, 6.5)
    b = [body([(0, LOW), (3.95, LOW), (3.95, 2.55), (0, 2.7)], 0, 6.5, plank)] + slope(-.2, 4.45, -.3, 6.7, 2.7, 2.52, lid, axis="t", over=(0, 0), thick=.12) + [slab(-.15, 4.4, -.34, -.28, 2.5, 2.72, "#8a5548")]
    b += [q for s, w in ((.95, 1.2), (2.17, 1.2)) for q in plankdoor(F, s, w, .1, 2.3, ("#8f5a4c", "#83503f", "#9a6456"))] + [on(F, s - .55, s + .55, y, y + .14, "#6a3f34", out=.085) for s in (.95, 2.17) for y in (.35, 1.2, 2.1)] + planks(F, 2.85, 3.95, .05, 2.45, tones, wide=.14) + planks(F, 0, .3, .05, 2.45, tones, wide=.14) + planks(R, 0, 6.5, .05, 2.4, tones, wide=.2) + planks(L, 0, 6.5, .05, 2.5, tones, wide=.2) + planks(B, 0, 3.95, .05, 2.4, tones, wide=.2)
    b += lit(R, [(3.4, .7, 1.4, 1.95, 2)], "#5a3a30", out=.06) + pipes([(4.1, -.2)], 2.3, "#7a4a3e") + lane((-2.0, -.1), (-.1, -.1), "pales", "#8a4f40", None, None, 1.2, 1.9)
    put("gugik-763054-671615", "Garaż z desek, ul. Pamięci Narodowej 4", "a garage of narrow brown upright boards right at the pavement between two houses: a pair of faded red-brown plank gates with ledges under a flat roof. The long sides and the back are guessed.",
        [23.0001223, 53.8423690], 4.5, 6.5, colors(plank, lid, "#5a3a30", "#6a5a50", door="#8f5a4c"), b, cap=[.8, 3.2, 1, 5.5], seen="the front")

    put = writer(street, "ulica Portowa", "2013-05")
    white, seam = "#ecebe7", "#d0cfca"
    F, L, R, B = wall(4.9), left(7.8), side(4.9, 7.8), back(4.9, 7.8)
    b = [slab(0, 4.9, 0, 7.8, LOW, 2.35, white), slab(-.2, 5.1, -.4, 8.0, 2.25, 2.8, white)] + joints(F, 0, 4.9, [.2 * k for k in range(1, 12)], seam, .012, .02) + [on(wall(5.3, -.4, -.2), .16 * k, .16 * k + .02, 2.27, 2.78, seam, out=.02) for k in range(1, 33)] + joints(L, 0, 7.8, [.2 * k for k in range(1, 12)], seam, .012, .02) + joints(R, 0, 7.8, [.2 * k for k in range(1, 12)], seam, .012, .02)
    b += lit(F, [(1.6, .85, 1.25, 2.1, 1)], "#8a8c8c") + leaf(F, 2.75, .8, .1, 2.15, white, "#c4c3be", ((.3, .7, .35, .9),)) + leaf(F, 3.65, .85, .1, 2.15, "#4a4a4c", "#c4c3be", ((.1, .9, .06, .95),)) + lit(R, [(2.6, 1.0, 1.1, 2.0, 2), (5.6, 1.0, 1.1, 2.0, 2)], WHITE) + lit(L, [(2.6, 1.0, 1.1, 2.0, 2), (5.6, 1.0, 1.1, 2.0, 2)], WHITE) + lit(B, [(2.4, 1.0, 1.1, 2.0, 2)], WHITE)
    b += lane((-7.4, -1.0), (-.6, -.4), "iron", "#2f3132", None, None, 1.4, 3.2) + clump(-1.4, .8, 2.4, 1.6, "#7a3a40", "#8a4a4c")
    put("gugik-762135-672147", "Biały pawilonik, ul. Portowa 62", "a low white pavilion in narrow level siding under a projecting ribbed fascia, a small window and two doors beside each other; seen in May 2013, and the survey of 2025 finds the same low roof. Its signs are left out. The sides and the back are guessed.",
        [22.9866302, 53.8476085], 4.9, 7.8, colors(white, "#b5b5b0", WHITE, "#c9c8c2", door="#4a4a4c"), b, cap=[1, 4, 1, 6.8], seen="the front")

    put = writer(street, "ulica Proletariacka", "2024-09")
    drab, low, lid, brown = "#b5a692", "#a6987f", "#6a4a40", "#6a4a3c"
    F, L, B, R = wall(7.1), left(3.9), back(9.2, 3.9), ((7.1, 0), (7.1, 3.9))
    b = pent(0, 7.1, 0, 3.9, 3.75, 4.3, drab, lid, over=(.15, .25), thick=.12) + [slab(7.1, 9.2, 1.5, 3.9, LOW, 2.0, "#7a6a5c")] + slope(7.1, 9.5, .3, 4.1, 2.6, 1.9, "#a08a7c", axis="t", over=(0, 0)) + [slab(8.9, 9.02, .4, .52, 0, 2.0, "#8a6a54"), on(F, 0, 7.1, 2.45, 2.52, "#9a8c78", out=.04), on(F, 0, 7.1, 0, .22, "#dedbd2", out=.03)]
    b += plankdoor(F, 1.1, .8, .22, 2.25, ("#7a5444", "#6d493b", "#865f4e")) + plankdoor(F, 3.4, .8, .15, 2.25, ("#7a5444", "#6d493b", "#865f4e")) + lit(F, [(2.3, .72, 1.75, 2.25, 1), (2.3, .6, 3.2, 3.55, 1), (5.35, .7, 3.2, 3.6, 1), (5.2, .95, 1.6, 2.3, 2)], WHITE) + lit(R, [(1.0, .8, 2.8, 3.5, 2)], WHITE) + windows(B, 3, 9.2, .8, 1.3, 1.85, WHITE) + lit(back(7.1, 3.9), [(2.0, .8, 3.0, 3.6, 2), (5.0, .8, 3.0, 3.6, 2)], WHITE) + lit(L, [(2.0, .8, 1.4, 2.0, 2)], WHITE)
    ring = [(0, 0), (.25, 1.1), (.8, 1.75), (1.35, 1.75), (1.9, 1.1), (2.15, 0)]
    b += [extrude((4.3, -3.4), (7.9, -3.4), [(p, max(q, 0)) for p, q in reversed(ring)], "#8fc0a0")] + [slab(5.0 + 1.1 * k, 5.35 + 1.1 * k, -3.3, -3.22, .7, .95, "#dfe9e2") for k in range(3)] + stack(2.2, 3.3, 4.1, 5.0, "#8a8680", .4, .4)
    put("bdot-190004c2-4303-47f1-a59d-45bedabb0faf", "Dwupiętrowy budynek gospodarczy, ul. Proletariacka 1", "a narrow drab yard building of two low floors under one slope beside a timber house: two brown plank doors, tiny windows upstairs, a lean-to at the right and a green foil greenhouse on the grass before it. The back and the sides are guessed.",
        [22.9982371, 53.8378687], 9.2, 3.9, colors(drab, lid, WHITE, "#9a8f80", door=brown), b, cap=[1, 6, .8, 3.2], seen="the front")

    put = writer(street, "ulica Retmańska", "2012-07")
    grey, stripe, red, brick = "#9c9288", "#8a3a3c", ("#8a4038", "#7d372f", "#974a41"), "#a05a44"
    F, L, R, B = wall(4.2), left(7.4), side(4.2, 7.4), back(4.2, 7.4)
    b = pent(0, 4.2, 0, 7.4, 3.6, 3.0, grey, "#4a4644", axis="t", over=(.2, .3), thick=.1) + slope(-.3, 4.5, -.26, -.18, 3.48, 2.86, stripe, axis="t", over=(0, 0), thick=.22) + lit(F, [(1.05, .5, 2.3, 3.0, 2)], "#d9d6ce") + [on(F, 1.35, 2.25, .85, 1.95, "#c99a50", out=.05), on(F, 1.3, 2.3, .78, .85, "#d9d6ce", out=.08)]
    b += [q for s, w in ((1.1, .85), (2.95, .65), (4.05, .65)) for q in plankdoor(R, s, w, .1, 2.0, red, frame="#c4bcae")] + [slab(4.25, 4.35, -.1, 0, 1.0, 2.8, "#a5303a"), slab(4.3, 4.4, .1, .2, .2, 1.4, "#a5303a")] + [on(R, 2.6, 6.9, 2.35, 2.42, "#8a7a6a", out=.2), on(R, 2.6, 6.9, 2.6, 2.67, "#8a7a6a", out=.2)] + [on(R, 2.8 + .35 * k, 2.85 + .35 * k, 2.35, 2.67, "#8a7a6a", out=.21) for k in range(12)]
    b += stack(3.2, 2.8, 3.1, 4.1, brick, .6, .5, pattern="brick") + [slab(3.1, 3.3, 2.7, 2.9, 4.1, 4.8, "#9a9a98")] + lit(L, [(3.6, .8, 1.3, 2.0, 2)], WHITE) + lit(B, [(2.1, .8, 1.3, 2.0, 2)], WHITE) + clump(1.0, -1.6, 2.4, .8, "#c9a030", "#6d8a48") + clump(-.8, -1.4, 1.8, .7, "#6d8a48", "#c9a030")
    put("gugik-762839-671342", "Komórka z trzema drzwiami, ul. Retmańska 1", "a yard house in grey unpainted render under one slope with a red edge: a boarded window and a small one in the narrow front, three red-brown doors, a hanging ladder and a red rain pipe on the side, a brick chimney; seen in July 2012. The left side and the back are guessed.",
        [22.9966343, 53.8400795], 4.2, 7.4, colors(grey, "#4a4644", WHITE, "#8a8078", door=red[0], chimney=brick), b, cap=[.8, 3.4, 1, 6.4], seen="the front and the right side")

    put = writer(street, "ulica Szkolna", "2024-09")
    plum, groove, brown, lid, rail = "#6a3f42", "#573236", "#5f4a44", "#6a5a56", "#7a4a40"
    F, L, R, B = wall(4.2), left(8.4), side(4.2, 8.4), back(4.2, 8.4)
    b = pent(0, 4.2, 0, 8.4, 2.85, 3.7, plum, lid, over=(.12, .3), thick=.1) + [on(R, .2 * k, .2 * k + .05, .05, 2.8 + .101 * .2 * k, groove, out=.03) for k in range(1, 42)] + [on(q, .2 * k, .2 * k + .05, .05, h, "#4f3c38", out=.03) for q, h in ((F, 2.8),) for k in range(1, 21)] + [on(F, 0, 4.2, 0, 2.8, brown, out=.015)]
    b += [on(F, .8, 3.2, .05, 2.2, "#574340", out=.05)] + [on(L, .2 * k, .2 * k + .05, .05, 2.8, groove, out=.03) for k in range(1, 42)] + [on(B, .2 * k, .2 * k + .05, .05, 3.6, groove, out=.03) for k in range(1, 21)] + lane((-1.4, -1.6), (5.7, -1.6), "iron", rail, None, ("#a59f98", .25), 1.15, 2.4) + lane((5.7, -1.6), (5.7, 8.4), "iron", rail, None, ("#a59f98", .25), 1.15, 2.4)
    put("gugik-761476-671821", "Blaszany magazynek na rogu podwórza, ul. Szkolna 6", "a store of dark plum-red ribbed sheet behind a rusty fence, its slope climbing away from the drive, brown sheet at the narrow end with a gate. The long wall towards the street is plain ribbed sheet without an opening, as the picture shows; the other two sides are guessed.",
        [22.9764396, 53.8450613], 4.2, 8.4, colors(plum, lid, "#5a4a44", "#6a5a56", door="#574340"), b, cap=[1, 3.2, 1, 7.4], seen="the long right wall and the narrow end")

    put = writer(street, "ulica Wrzosowa", "2024-09")
    zinc, groove, wood, tones = "#8fa0ab", "#7a8b96", "#6a4a3c", ("#6f6258", "#63574e", "#7b6e63")
    F, R, B, L = wall(4.9, 0, 1.8), side(4.9, 10.7), back(4.9, 10.5), ((1.8, 7.7), (1.8, 0))
    b = [body([(1.8, LOW), (4.9, LOW), (4.9, 2.85), (1.8, 1.95)], 0, 10.5, zinc), slab(0, 1.8, 7.7, 10.4, LOW, 1.7, tones[0])] + slope(.2, 5.1, -.3, 7.7, 1.55, 2.95, "#a9b8c0", groove, axis="t", over=(0, 0), step=.22) + slope(-.2, 5.1, 7.7, 10.8, 1.5, 2.95, "#a9b8c0", groove, axis="t", over=(0, 0), step=.22)
    b += [on(F, .18 * k, .18 * k + .04, .05, 1.9 + .29 * .18 * k, groove, out=.025) for k in range(1, 17)] + [on(R, .25 * k, .25 * k + .05, .05, 2.75, groove, out=.025) for k in range(1, 42)] + planks(L, 0, 7.7, .05, 1.85, tones) + [slab(.5, .62, d, d + .12, 0, 1.6, wood) for d in (.2, 2.6, 5.0)] + [on(L, 5.2, 6.4, .05, 1.8, "#4a403a", out=.05)] + planks(B, 0, 4.9, .05, 1.6, tones)
    b += [slab(1.1, 1.24, -2.6, -2.46, 0, 2.05, wood), slab(4.6, 4.74, -2.6, -2.46, 0, 2.05, wood)] + [slab(1.0 + .55 * k, 1.62 + .55 * k, -2.7, -2.36, 1.95 + h, 2.12 + h, wood) for k, h in enumerate((0, .16, .28, .32, .28, .16, 0))] + [slab(-6.0, .7, -3.2, -2.4, 0, 1.75, "#6d9a3c")] + [q for k in range(6) for q in clump(-5.6 + 1.15 * k, -2.8, 1.6, 2.05, "#7dab48", "#93b050")]
    put("gugik-760849-672396", "Szopka z niebieskawej blachy, ul. Wrzosowa 1", "a garden shed of bluish ribbed sheet whose roof slants down to the left over a wood store, behind a clipped hedge and a bent garden arch of brown timber. The right side and the back are guessed.",
        [22.9673978, 53.8505569], 4.9, 10.7, colors(zinc, "#a9b8c0", "#5a4a44", "#7a7a78", door="#4a403a"), b, cap=[2.4, 4.4, 1, 9], seen="the front")

    put = writer(street, "ulica Zacisze", "2024-08")
    pale, tile, rib, under = "#d5cfc6", "#5f463e", "#50392f", "#8a7a70"
    b = [slab(t, t + .16, d, d + .16, 0, 2.35, pale) for t in (.15, 4.0) for d in (.1, 3.1, 6.2)] + [slab(0, 4.3, d, d + .16, 2.25, 2.45, pale) for d in (.1, 3.1, 6.2)] + [slab(t, t + .16, 0, 6.5, 2.3, 2.45, pale) for t in (.15, 4.0)]
    b += slope(-.75, 2.15, -.7, 6.9, 2.1, 3.45, tile, rib, axis="t", over=(0, 0), step=.3, thick=.1) + slope(2.15, 5.05, -.7, 6.9, 3.45, 2.1, tile, rib, axis="t", over=(0, 0), step=.3, thick=.1) + slope(-.75, 2.15, -.76, -.68, 1.94, 3.3, "#4a332a", axis="t", over=(0, 0), thick=.24) + slope(2.15, 5.05, -.76, -.68, 3.3, 1.94, "#4a332a", axis="t", over=(0, 0), thick=.24)
    b += [on(wall(4.3, .05), 2.15 - 1.75 + .25 * k, 2.15 - 1.75 + .25 * k + .05, 2.46, 2.46 + max(.05, .8 - .46 * abs(-1.75 + .25 * k + .02)), pale, out=.03) for k in range(15)] + joints(wall(4.3, .05), .9, 3.4, [2.62, 2.8], pale, .05, .04)
    b += [extrude((a, .12), (z, .12), [(0, y0), (.12, y0), (.12, y0 + .16), (0, y0 + .16)], pale) for a, z, y0 in ((.3, .7, 1.75), (.5, .95, 2.05), (3.35, 3.8, 2.05), (3.6, 4.0, 1.75))]
    b += lane((-6.4, -2.2), (5.6, -1.9), "iron", "#3a322f", None, ("#9a5a48", .3), 1.35, 2.7) + clump(5.0, .4, 1.6, 2.6, "#4f7034", "#5d8040")
    put("gugik-762501-672325", "Biała wiata garażowa z kratką, ul. Zacisze 5", "an open shelter for a car: six white posts with braces, a lattice in the low gable and a brown tiled roof, behind a black iron fence on a brick foot. The far end is guessed as a repeat of the near one.",
        [22.9923903, 53.8490692], 4.3, 6.6, colors(pale, tile, WHITE, under), b, cap=[1, 3.3, 1, 5.6], seen="the gable towards the street")

    put = writer(street, "ulica Ziemiańska", "2024-09")
    reed, dark, wood, foil, log_ = "#8a7a6a", "#75675a", "#9a6a4c", "#a5a49c", ("#8a6a50", "#7a5c44")
    m, n = 2.85, 3.2
    ring = lambda r: [(round(m + r * c, 3), round(n + r * s, 3)) for c, s in ((.924, .383), (.383, .924), (-.383, .924), (-.924, .383), (-.924, -.383), (-.383, -.924), (.383, -.924), (.924, -.383))]  # noqa: E731
    b = [prism(ring(2.35), .55, 2.25, foil), prism(ring(2.5), .3, .5, log_[0]), prism(ring(2.6), LOW, .3, log_[1])]
    P = ring(2.35)
    for p, q in zip(P, P[1:] + P[:1]):
        line_ = (q, p)
        long_ = ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** .5
        b += [on(line_, 0, .12, .5, 2.25, wood, out=.05), on(line_, 0, long_, 2.1, 2.25, wood, out=.05), on(line_, 0, long_, .5, .62, wood, out=.05), on(line_, 0, long_, 1.15, 1.23, wood, out=.05)] + [on(line_, .12 + .2 * k, .16 + .2 * k, .62, 1.15, wood, out=.04) for k in range(1, int(long_ / .2) - 1)]
    for r0, r1, y0, y1, c in ((3.05, 2.2, 2.15, 2.85, reed), (2.2, 1.3, 2.75, 3.5, reed), (1.3, .5, 3.4, 4.1, reed), (.7, .3, 4.04, 4.3, dark)):
        O, I = ring(r0), ring(r1)
        for i in range(8):
            j = (i + 1) % 8
            b.append(dict(tent([O[i], O[j], I[j], I[i]], [I[i], I[j]], y0, y1, c, under=dark)))
    b += [slab(m - .09, m + .09, n - .09, n + .09, 4.0, 4.75, dark), slab(m - .14, m + .14, n - .14, n + .14, 4.75, 4.9, dark)] + cypress(-1.7, 1.2, 1.3, 3.1, ("#3f6a34", "#4a763c", "#38602e")) + thujas((-3.5, 9.6), (12.5, 9.4), 13, 1.3, 2.9)
    put("gugik-760941-670752", "Altana pod strzechą, ul. Ziemiańska 1", "an eight-sided garden pavilion under a heavy thatched roof with a carved finial, foil stretched between its brown posts over a trellis, standing on logs in tall grass before a row of thujas. A notice on it is left out; the far sides repeat the near ones.",
        [22.9673649, 53.8356916], 5.7, 6.4, colors(foil, reed, wood, log_[1], door=wood), b, cap=[2.4, 3.3, 2.7, 3.7], seen="the three near sides")


def last(street):
    """The white house on Staszica, the barn at Studzieniczna, the block-built farmhouse on Włościańska and the double garage on Łazienna."""
    put = writer(street, "ulica Stanisława Staszica", "2024-08")
    white, red, tile, brown, log_, brick = "#eeeeea", "#8a3f3a", "#7a5a4c", "#6a4638", ("#7d5a46", "#8a6550", "#70503e"), "#cfc6b8"
    F, L, R, B = wall(7.0, .2), left(19.9), ((7.0, .2), (7.0, 15.8)), back(7.0, 22.4, 3.0)
    b = [body([(0, LOW), (7.0, LOW), (7.0, 5.55), (0, 6.3)], .2, 15.8, white), slab(0, 7.0, 15.8, 19.9, LOW, 3.0, white), slab(3.0, 7.0, 19.9, 22.4, LOW, 2.6, white)] + slope(-.35, 7.4, -.2, 16.1, 6.3, 5.5, red, "#7b3833", axis="t", over=(0, 0), step=.4, thick=.14) + slope(-.2, 7.2, 15.9, 20.2, 3.3, 2.9, red, over=(0, 0)) + slope(2.8, 7.2, 20.2, 22.6, 2.9, 2.6, red, over=(0, 0))
    b += lit(F, [(1.7, 1.0, 4.0, 5.2, 1), (2.2, 1.2, 1.0, 2.2, 2)], brown) + pipes([(6.95, .1)], 5.4, brown) + slope(-2.6, 6.4, -3.3, .2, 2.5, 3.4, tile, "#6b4e42", over=(0, 0), step=.35) + [slab(t, t + .16, -3.1, -2.94, 0, 2.5, brown) for t in (-2.4, 1.6, 6.0)] + levels(wall(3.0, -3.0, 3.2), 0, 3.0, .05, 1.1, log_, wide=.18)
    b += lit(R, [(2.6, 1.0, 3.7, 5.0, 2), (7.6, 1.0, 3.7, 5.0, 2), (11.4, 1.0, 3.7, 5.0, 2), (7.4, 1.2, .9, 2.2, 2), (13.0, 1.2, .9, 2.2, 2)], brown) + leaf(R, 4.2, 1.8, .1, 2.3, "#8a969a", WHITE, ((.04, .48, .05, .95), (.52, .96, .05, .95))) + leaf(R, 10.0, 1.0, .1, 2.3, "#8a969a", WHITE, ((.1, .9, .05, .95),))
    b += lit(L, [(6.0, 1.2, 1.0, 2.2, 2), (11.0, 1.2, 1.0, 2.2, 2), (8.0, 1.0, 4.2, 5.4, 2), (14.0, 1.0, 4.2, 5.4, 2)], brown) + lit(B, [(2.0, 1.2, 1.0, 2.0, 2)], brown) + stack(1.6, 6.0, 6.0, 7.3, brick, .9, .6)
    b += [q for k in range(4) for q in cypress(1.5 + 1.5 * k, -6.4, 1.3, 2.8 + .3 * (k % 3), ("#4a7a34", "#558740", "#406a2c"))] + [q for k in range(3) for q in cypress(8.8 + .3 * k, -2.2 + 2.6 * k, 1.5, 3.4, ("#4a7a34", "#558740", "#406a2c"))]
    put("1106005674", "Biały dom za żywotnikami, ul. Staszica 25", "a long white house of two floors under one sheet roof with a red edge that falls to the right: one small brown window high in the narrow front, a tiled porch roof below it, brown windows and glazed doors along the right side. Clipped thujas hide the ground floor in front, which is guessed with the left side and the low rear parts.",
        [22.9716097, 53.8548184], 7.0, 22.4, colors(white, red, WHITE, "#b5b2aa", door=brown, chimney=brick), b, cap=[1, 6, 1.2, 15], seen="the upper front and the right side")

    put = writer(street, "ulica Studzieniczna", "2024-08")
    dark, tones, rust, rib = "#54382f", ("#54382f", "#4a3029", "#604137"), "#8f4a3e", "#7f4035"
    F, L, R, B = wall(17.2), left(8.1), side(17.2, 8.1), back(17.2, 8.1)
    b = [across(0, 17.2, [(0, LOW), (8.1, LOW), (8.1, 3.3), (0, 3.3)], dark), tent([(-.5, -.6), (17.7, -.6), (17.7, 8.7), (-.5, 8.7)], [(2.4, 4.05), (15.0, 4.05)], 2.95, 7.55, rust, under="#3f2a24")]
    b += [q for k in range(1, 34) for t in [-.5 + .535 * k] for f in [min(1, (t + .5) / 2.9, (17.7 - t) / 2.7)] if f > .15 for q in slope(t - .02, t + .02, -.6, -.6 + 4.65 * f, 2.97, 2.97 + 4.6 * f, rib, over=(0, 0), thick=.04)] + [q for line_, n in ((F, 17.2), (B, 17.2), (L, 8.1), (R, 8.1)) for q in planks(line_, 0, n, .05, 3.15, tones, wide=.26)]
    b += plankdoor(F, 6.0, 3.0, .05, 2.7, ("#4a3029", "#412a24", "#54382f"), leaves=2) + plankdoor(F, 12.6, 2.2, .05, 2.4, ("#4a3029", "#412a24", "#54382f"), leaves=2) + lit(B, [(5.0, .8, 1.6, 2.2, 2), (12.0, .8, 1.6, 2.2, 2)], "#6a4a3e", out=.06) + lit(L, [(4.0, .8, 1.6, 2.2, 2)], "#6a4a3e", out=.06) + lit(R, [(4.0, .8, 1.6, 2.2, 2)], "#6a4a3e", out=.06) + [slab(6.8, 6.86, -1.0, -.1, .05, 2.0, "#8a6a50")]
    b += [q for q in clump(4.4, -1.8, 2.2, .8, "#2f5f9a", "#3a6cab")]
    put("1104997282", "Stodoła pod czerwoną blachą, ul. Studzieniczna 16", "a big barn of dark brown upright boards under a hipped roof of rust-red ribbed sheet at the edge of a playing field. The gates in its long front lie in deep shade and are partly guessed, like the ends and the back.",
        [23.0962003, 53.8584226], 17.2, 8.1, colors(dark, rust, "#6a4a3e", "#6a5a50", door=tones[1]), b, cap=[1, 16, 1, 7], seen="the front and the roof")

    put = writer(street, "ulica Włościańska", "2012-07")
    block, joint, eternit, rib, brown = "#dedcd6", "#bcb9b1", "#5a5652", "#4d4a46", "#5a3f34"
    F, L, R, B = wall(18.1), left(6.3), side(18.1, 6.3), back(18.1, 6.3)
    b = along(0, 18.1, 0, 6.3, 3.75, 6.95, 4.9, 4.2, block, eternit, rib, l=.35, r=.3, o=.35, step=.6)
    b += [q for q, n, h in ((F, 18.1, 3.6), (R, 6.3, 3.7), (L, 6.3, 3.7), (B, 18.1, 4.6)) for q in blockwork(q, 0, n, .1, h, joint, .25, .55, .015)] + [on(F, 5.7, 7.0, 2.6, 3.6, "#b08a5a", out=.03), on(F, 6.35, 7.0, 2.6, 3.6, "#3a302a", out=.04)] + lit(F, [(7.9, 1.2, 1.0, 2.2, 2), (13.4, 1.2, 1.0, 2.2, 2), (2.4, 1.2, 1.0, 2.2, 2)], brown)
    b += lit(R, [(2.0, 1.2, 1.4, 2.7, 2), (3.4, .7, 4.0, 4.7, 1)], brown) + lit(L, [(3.0, 1.1, 1.4, 2.6, 2), (3.0, .7, 4.0, 4.7, 1)], brown) + lit(B, [(3.0, 1.2, 1.2, 2.4, 2), (8.0, 1.2, 1.2, 2.4, 2), (14.6, 1.2, 1.2, 2.4, 2)], brown) + leaf(B, 11.2, 1.0, .1, 2.2, brown) + stack(12.6, 3.8, 6.4, 7.5, "#5f5a56", .7, .6)
    b += [slab(18.6, 20.4, .6 + .02 * j, 2.4 - .1 * j, .05 + .22 * j, .26 + .22 * j, ("#a08068", "#8f7059")[j % 2]) for j in range(4)] + net((-1.0, -2.6), (16.6, -2.2), "#5a6a5c", high=1.3, gap=2.5)
    put("1107489311", "Dom z białych bloczków pod eternitem, ul. Włościańska 3", "a long bare building of white blocks under a dark cement-sheet roof at the edge of the fields: brown windows, a hatch under the eave half boarded up, a tall window and a tiny one in the right gable; seen in July 2012, and the survey of 2025 finds the same roof. The left third of the front, the left end and the back are guessed.",
        [22.9640211, 53.8379741], 18.1, 6.3, colors(block, eternit, WHITE, joint, door=brown, chimney="#5f5a56"), b, cap=[1, 17, 1, 5.5], seen="the front and the right gable")

    put = writer(street, "ulica Łazienna", "2024-09")
    white, zinc, brown, groove, edge = "#e9e4dc", "#a9b3b6", "#7a4a42", "#643b35", "#6a4a42"
    F, L, R, B = wall(8.4), left(8.8), side(8.4, 8.8), back(8.4, 8.8)
    b = gable(0, 8.4, 0, 8.8, 4.0, 4.85, 3.85, 3.9, white, zinc, "#98a2a5", f=.3, k=.2, l=.25, r=.25, step=.5, trim=edge) + slope(.05, 4.4, -.75, 0, 2.6, 2.9, zinc, "#98a2a5", over=(0, 0), step=.3)
    b += [q for s in (1.75, 5.95) for q in [on(F, s - 1.3, s + 1.3, .05, 2.4, brown, out=.05), on(F, s - .03, s + .03, .05, 2.4, groove, out=.09), *[on(F, s - 1.3 + .22 * k, s - 1.27 + .22 * k, .05, 2.4, groove, out=.075) for k in range(1, 12)]]] + [on(F, s - .32, s + .32, 3.25, 4.1, "#8a5a4e", out=.05) for s in (2.75, 5.0)] + blockwork(F, 7.3, 8.4, .1, 2.6, "#cdc8bf", .2, .4, .015)
    b += [q for s, w, h in ((3.6, .42, 1.6), (3.6, .42, .9)) for q in [on(F, s - w / 2, s + w / 2, h, h + .5, "#6a5a40", out=.2), on(F, s - w / 2, s + w / 2, h + .3, h + .6, "#5d8a3c", out=.24)]] + lit(L, [(4.4, 1.0, 1.6, 2.4, 2)], WHITE) + lit(R, [(4.4, 1.0, 1.6, 2.4, 2)], WHITE) + lit(B, [(2.4, 1.0, 1.6, 2.4, 2), (6.0, 1.0, 1.6, 2.4, 2)], WHITE) + net((4.0, -4.6), (4.2, -.4), "#8a8f8c", high=1.2, gap=2.1)
    put("1223695439", "Podwójny garaż między domami, ul. Łazienna 16", "a double garage at the end of a yard: a broad low white gable with two shuttered hatches, two brown gates below it, a strip of sheet over the left one and flower boxes between them. The sides and the back are guessed.",
        [22.9765931, 53.8462884], 8.4, 8.9, colors(white, zinc, WHITE, "#c4beb4", door=brown), b, cap=[1, 7.4, 1, 7.8], seen="the front")


PARTS = (bagienna, kasztanowa, koscielna, nad_netta, partyzantow, pensjonatowa, sajenek, szpitalna, zakole, kilinskiego, kasztanowa_yards, outer, small, last,)
