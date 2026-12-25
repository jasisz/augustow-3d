"""Houses, yard buildings and halls that a street sees over some twenty to thirty degrees, read off Street View (round thirty-seven):
Zygmuntowska, Kopernika, Żurawia, Kwaśna, Wilcza, Wiejska, Letniskowa, Śliwkowa, Jeziorna, Sitowia, Jagodowa, Nowomiejska, Glinki, Raczkowska,
Myśliwska, Westerplatte, Sarnia and the streets around them. Eaves, ridges and slopes from the GUGiK surface model, places along the walls
read off the panoramas with the camera fitted to the outline. What no picture shows is guessed and says so."""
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
from schematy34 import extrude, garage, gable_bay
from schematy35 import back, deck, hip
from schematy36 import along, gable, porch

for _k, _v in (("2012-07", "July 2012"), ("2013-05", "May 2013"), ("2017-09", "September 2017"), ("2019-06", "June 2019"), ("2023-10", "October 2023"), ("2026-05", "May 2026")):
    MONTHS.setdefault(_k, _v)
DATES = {
    "250115282": (1980, 1995, "long two-storey house, renovated later"),
    "439610260": (1990, 2010, "garage with an older wing"),
    "439610457": (1970, 1985, "two-storey cube house with a wing"),
    "439610349": (1980, 2000, "workshop at the back of a yard"),
    "gugik-760336-671944": (1970, 1995, "farm shed"),
    "440049796": (2005, 2015, "house under two unequal slopes"),
    "440049523": (1965, 1985, "shed between two yards"),
    "440236503": (1992, 2005, "house under a steep roof with a cross gable"),
    "377721074": (1995, 2010, "workshop of two wings"),
    "377721066": (1975, 1995, "open shelter for cars"),
    "439609925": (1965, 1985, "yard building faced with slabs"),
    "439610412": (1978, 1992, "flat-roofed two-storey house, renovated"),
    "247407872": (1995, 2010, "timber-clad house under a steep roof"),
    "405416274": (1965, 1985, "low building at the back of a plot"),
    "440236439": (1998, 2010, "hall of ribbed sheet"),
    "440236505": (1998, 2010, "house with two tiers of eaves"),
    "440039937": (1985, 2000, "tall house in two wings, renovated about 2018"),
    "978800697": (2009, 2013, "large house just finished in May 2013"),
    "978800804": (2006, 2012, "house with a hipped bay"),
    "198905432": (1985, 2005, "barn of white blocks"),
    "896785824": (1990, 2008, "timber-clad house by the lake"),
    "439609703": (1975, 1995, "workshop with a broad gable"),
    "gugik-761010-672361": (1955, 1985, "patched shed"),
    "439610435": (1960, 1980, "yard building"),
    "439609611": (1965, 1990, "long shed"),
    "440236265": (1965, 1985, "house clad in boards, with a raised floor"),
    "439564860": (1998, 2010, "house with a tall gable and garage"),
    "gugik-762699-671103": (2005, 2018, "tiled shelter beside a house"),
    "440050008": (2008, 2016, "house under a steep tiled roof"),
    "440050071": (1985, 1998, "house of bare white blocks"),
    "439610485": (1968, 1982, "two-storey cube with quoins"),
    "1223695581": (2021, 2024, "new house in bare render"),
    "1106005805": (1975, 1988, "cube of bare brick"),
    "440236929": (1975, 1995, "garage and store"),
    "440236213": (1975, 1995, "garage and workshop"),
    "963910584": (1985, 2005, "house on a high basement, renovated"),
    "237779558": (1998, 2010, "house with a sweeping tiled roof"),
    "237779756": (1975, 1988, "cube with stone quoins"),
    "237779566": (2000, 2012, "long house, solar panels added later"),
    "439594792": (1946, 1965, "timber barn"),
    "247162207": (1985, 2000, "house with a dormer and a roof terrace"),
    "440237421": (1978, 1992, "cube house with a boarded wing"),
    "440050026": (1965, 1985, "farm building of blocks"),
    "439610138": (1975, 1990, "narrow two-storey house"),
    "439610050": (1980, 2000, "garages of white blocks"),
    "440236397": (1960, 1985, "woodshed in two wings"),
    "440237549": (1970, 1990, "house with a row of garages"),
    "237779686": (1990, 2008, "sales pavilion"),
    "972521290": (1975, 1992, "flat-roofed house"),
    "430332406": (1975, 2000, "row of garages"),
    "1085184704": (1995, 2010, "guest house"),
    "247161248": (1980, 2000, "workshop"),
    "440039925": (1965, 1985, "long house, renovated after 2012"),
    "1491859831": (2015, 2023, "sales hall"),
    "1216576381": (2018, 2023, "new house, still in bare render"),
    "439594757": (1950, 1975, "old workshop"),
    "gugik-762533-670487": (1990, 2012, "shed and new workshop"),
    "440236627": (1970, 1990, "row of stores"),
    "440236596": (1990, 2010, "workshop clad in boards"),
    "384184312": (1965, 1980, "flat-roofed office building"),
    "440236380": (1998, 2008, "house with many gables"),
    "440049865": (1995, 2015, "woodshed and store"),
    "1106005771": (2005, 2012, "small new house"),
    "440039873": (1965, 1985, "half of a long house"),
    "440236893": (1960, 1985, "wing of a yard"),
    "bdot-0fbb7fa5-ed0a-421e-93bf-ac984ca5bb56": (2016, 2024, "open shelter"),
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


def shut(line, spec, color, groove):
    """Windows behind lowered roller shutters, given as (along the wall, width, sill, head)."""
    return [q for s, w, y0, y1 in spec for q in [on(line, s - w / 2, s + w / 2, y0, y1, color, out=.05), on(line, s - w / 2 - .06, s + w / 2 + .06, y1, y1 + .14, color, out=.09), *joints(line, s - w / 2 + .03, s + w / 2 - .03, [y0 + .2 * k for k in range(1, int((y1 - y0) / .2))], groove, .058, .02)]]


def panels(t0, t1, d0, d1, y0, y1, n, axis="d", rows=1):
    """Solar panels laid on a slope that measures y0 at the near (or left) edge and y1 at the far one."""
    b = []
    for r in range(rows):
        f, g = r / rows, (r + 1) / rows - .03 / rows
        for k in range(n):
            if axis == "d":
                w = (t1 - t0) / n
                b += slope(t0 + w * k, t0 + w * (k + 1) - .06, d0 + (d1 - d0) * f, d0 + (d1 - d0) * g, y0 + (y1 - y0) * f, y0 + (y1 - y0) * g, "#222a36", over=(0, 0), thick=.05)
            else:
                w = (d1 - d0) / n
                b += slope(t0 + (t1 - t0) * f, t0 + (t1 - t0) * g, d0 + w * k, d0 + w * (k + 1) - .06, y0 + (y1 - y0) * f, y0 + (y1 - y0) * g, "#222a36", axis="t", over=(0, 0), thick=.05)
    return b


def windows(line, n, long, w, y0, y1, frame, lights=2, **more):
    """Plain windows at even steps, for the walls that no picture shows."""
    return lit(line, [(long * (k + .5) / n, w, y0, y1, lights) for k in range(n)], frame, **more)


def zygmuntowska(street):
    """The long white house behind Zygmuntowska and three buildings behind Kopernika."""
    put = writer(street, "ulica Zygmuntowska", "2024-08")
    white, slate, rib, dark, stone = "#efede2", "#56646c", "#485560", "#474e54", "#a9a49a"
    F, M, G, L, B = wall(6.1, 0, .7), wall(12.2, 2.4, 6.8), wall(3.1, .8, 12.4), ((.7, 9.9), (.7, 0)), back(19.0, 9.9, .5)
    b = [across(.7, 6.8, [(0, LOW), (9.9, LOW), (9.9, 7.65), (0, 6.75)], white), across(6.8, 19.0, [(2.4, LOW), (9.9, LOW), (9.9, 7.65), (2.4, 6.95)], white), slab(12.4, 15.5, .8, 2.4, LOW, 2.85, white)]
    b += slope(.4, 12.2, -.35, 10.2, 6.75, 7.7, slate, rib, over=(0, 0), step=.4, thick=.14) + slope(12.2, 19.3, 1.95, 10.2, 6.95, 7.7, slate, rib, over=(0, 0), step=.4, thick=.14) + slope(12.15, 15.75, .45, 2.4, 2.85, 4.0, slate, rib, over=(0, 0), step=.35)
    b += shut(F, [(2.5, 1.55, 4.3, 5.8)], "#b9bcb8", "#9a9d99") + lit(F, [(5.45, 1.25, 4.4, 5.8, 2)], WHITE) + garage(F, 3.6, 3.0, 2.95, dark, "#3a4046") + slope(2.2, 6.1, -.95, 0, 3.0, 3.9, slate, rib, over=(0, 0), step=.35)
    b += [slab(6.8, 12.3, .7, 2.4, 3.2, 3.36, "#d9d6cc")] + grid(((6.8, .75), (12.3, .75)), 0, 5.5, 3.36, .95, "iron", "#5a5f62") + leaf(M, 3.2, 1.5, 3.4, 5.6, "#8a939a", WHITE, ((.05, .47, .05, .95), (.53, .95, .05, .95))) + lit(M, [(1.0, 1.0, 4.3, 5.6, 1), (3.0, 1.6, .9, 2.4, 2)], WHITE)
    b += lit(M, [(8.0, 1.5, 4.4, 5.8, 2), (9.2, 1.85, 6.2, 6.62, 3)], WHITE) + shut(M, [(10.4, 1.5, 4.4, 5.8)], "#b9bcb8", "#9a9d99") + lit(G, [(1.5, 1.8, 1.15, 2.6, 2)], WHITE) + lit(M, [(10.6, 1.5, 1.0, 2.4, 2)], WHITE) + dish(12.5, 2.0, 5.4, .42)
    b += stack(6.4, 6.8, 7.3, 8.6, "#59646a", .55, .5) + stack(12.4, 6.8, 7.3, 8.6, "#59646a", .55, .5) + dish(7.6, 5.4, 8.0, .3)
    b += windows(B, 5, 18.4, 1.4, 4.4, 5.8, WHITE) + windows(B, 5, 18.4, 1.4, 1.2, 2.6, WHITE) + lit(L, [(3.2, 1.1, 4.4, 5.8, 2), (6.8, 1.1, 1.2, 2.5, 2)], WHITE) + lit(side(19.0, 9.9), [(4.4, 1.2, 4.4, 5.8, 2), (7.4, 1.2, 1.2, 2.5, 2)], WHITE)
    b += [slab(6.9, 19.0, -2.6, -2.3, 0, 1.35, stone)] + blockwork(wall(12.1, -2.6, 6.9), 0, 12.1, 0, 1.35, "#7f7a72", .3, .55, .015) + clump(8.4, -4.0, 3.0, 1.2, "#5d7a3c", "#6d8a48") + cypress(1.4, -2.6, 1.3, 3.8) + cypress(6.5, -.9, .9, 2.6) + cypress(17.4, -5.0, 3.6, 4.0, ("#4d6f38", "#5a7e42", "#436230")) + clump(12.9, -4.2, 2.2, 1.7, "#4f7438", "#5d8444")
    put("250115282", "Długi biały dom za ogrodem, ul. Zygmuntowska 60a", "a long white house of two floors under one sheet roof that rises gently to the back: a graphite garage door under its own little sheet roof, lowered shutters, a recessed balcony, a low bay with a hipped roof and a terrace wall of grey stone before it. The middle hides behind a pine; the back and the sides are guessed.",
        [22.9685211, 53.8471011], 19.0, 9.9, colors(white, slate, WHITE, stone, door=dark, chimney="#59646a"), b, cap=[2, 17, 3.5, 9], seen="the front")

    put = writer(street, "ulica Mikołaja Kopernika", "2024-08")
    sand, brown, dark, plank = "#d8c39c", "#5a3d34", "#4a3a36", "#6a4c3e"
    F, R, B, L = wall(5.2, 0, 4.9), side(10.1, 10.1), back(10.1, 10.1, 5.2), left(11.5)
    b = pent(4.9, 10.1, 0, 10.1, 4.7, 3.85, sand, dark, axis="t", over=(.15, .3), thick=.16) + pent(0, 4.9, .1, 11.4, 2.35, 2.95, "#b3ab9c", "#6a6460", "#5a5450", axis="t", over=(.1, .15), step=.3)
    b += garage(F, 2.25, 3.5, 2.2, brown, "#4a322a", dark) + slope(4.6, 10.4, -.32, -.26, 4.42, 3.6, dark, axis="t", over=(0, 0), thick=.3) + pipes([(10.05, -.08)], 3.7, dark)
    b += lit(R, [(3.0, 1.0, 1.3, 2.3, 2), (7.2, 1.0, 1.3, 2.3, 2)], WHITE) + lit(B, [(2.5, 1.4, 1.2, 2.4, 2)], WHITE) + [on(wall(4.9, .1), .4, 4.5, .1, 2.2, plank, out=.03)] + joints(wall(4.9, .1), .4, 4.5, [.5, .9, 1.3, 1.7], "#54392f", .04, .02) + lit(L, [(5.5, 1.0, 1.2, 2.0, 2)], WHITE)
    b += lane((-5.0, -1.2), (4.7, -1.2), "slats", "#7a4a3a", None, None, 1.75, 2.0) + clump(3.0, -3.0, 2.4, 3.2, "#5d7a3c", "#6d8a48") + [q for k in range(4) for q in cypress(-3.8 + 1.7 * k, -2.0, .7, 1.4)] + clump(10.4, -2.2, 2.4, 2.4, "#7a4a40", "#8a5a48")
    put("439610260", "Garaż pod jednospadowym dachem, ul. Kopernika 28", "a tall garage of sand-coloured render whose single slope falls to the right behind a dark fascia, one wide brown door, and a low grey wing under corrugated sheet beside it behind a fence of brown slats. The wing's gate, the sides and the back are guessed.",
        [22.9718147, 53.8460063], 10.1, 11.6, colors(sand, dark, WHITE, "#b3ab9c", door=brown), b, cap=[6, 9, 2, 8], seen="the front")

    white, red, rail, cream = "#f0ece0", "#a85a4c", "#c9c4b6", "#e0cfae"
    F, S, L, B, R = wall(8.6, 1.0), wall(4.3, 0, 8.6), left(10.7), back(8.6, 10.7), side(12.9, 8.0)
    b = [slab(0, 8.6, 1.0, 10.7, LOW, 7.45, white), slab(8.6, 12.9, 0, 8.0, LOW, 5.5, cream), tent([(-.5, .5), (9.1, .5), (9.1, 11.2), (-.5, 11.2)], [(3.7, 5.5), (4.9, 5.5)], 7.3, 10.05, red, under="#8a6a5a"), slab(8.6, 13.1, -.2, 8.2, 5.5, 5.68, "#8a5a4c")] + slope(8.6, 12.9, 0, 8.0, 5.7, 7.6, red, axis="d", over=(.2, .2), thick=.1)
    b += lit(F, [(2.4, 1.35, 5.2, 6.7, 2), (6.4, 2.1, 5.2, 6.7, 3)], WHITE) + lit(F, [(2.1, .45, 6.95, 7.3, 1), (6.45, .45, 6.95, 7.3, 1)], WHITE) + lit(F, [(6.3, 2.1, 2.2, 3.7, 3), (2.2, 1.8, 2.2, 3.7, 2)], WHITE)
    b += [slab(.2, 8.6, -.4, 1.0, 4.35, 4.55, "#d9cfb8")] + grid(((.2, -.35), (8.6, -.35)), 0, 8.4, 4.55, .95, "iron", rail) + [slab(1.0, 3.6, -.3, 1.0, 4.55, 6.75, "#aeb6b4"), slab(.9, 3.7, -.4, 1.0, 6.75, 6.87, "#c9beb0")] + lit(wall(2.6, -.3, 1.0), [(1.3, 2.4, 5.0, 6.6, 4)], WHITE)
    b += panels(1.3, 6.8, .75, 3.2, 7.55, 8.85, 4) + stack(5.6, 6.6, 9.2, 10.6, "#c9c4b8", .8, .6) + [prism([(8.9, 0), (9.1, -.8), (9.8, -1.3), (10.6, -1.3), (11.3, -.8), (11.5, 0)], LOW, 3.9, cream)] + panels(8.7, 11.7, -1.7, 0, 4.0, 4.9, 3) + [on(wall(1.2, -1.3, 9.6), .1, 1.1, 1.4, 3.0, "#6a4a3c", out=.03)]
    b += lit(S, [(3.2, 1.2, 4.0, 5.2, 2)], WHITE) + lit(L, [(3.0, 1.2, 5.1, 6.5, 2), (7.4, 1.2, 5.1, 6.5, 2), (3.0, 1.2, 2.2, 3.6, 2), (7.4, 1.2, 2.2, 3.6, 2)], WHITE) + windows(B, 3, 8.6, 1.3, 5.1, 6.5, WHITE) + windows(B, 3, 8.6, 1.3, 2.2, 3.6, WHITE) + lit(R, [(2.4, 1.2, 3.6, 5.0, 2), (5.8, 1.2, 1.5, 2.9, 2)], WHITE)
    b += [slab(t, t + .12, d, d + .12, 0, 2.6 if d < -6 else 3.1, "#6a6460") for t in (-1.2, 3.2) for d in (-8.6, -4.6)] + panels(-1.5, 3.6, -8.9, -4.3, 2.55, 3.2, 5, rows=2) + [slab(2.0, 5.6, -2.6, -1.6, 0, 3.2, "#5d8a3c")] + clump(3.8, -2.7, 3.8, 3.3, "#5d8a3c", "#6d9a48") + clump(10.8, -4.4, 4.4, 4.4, "#5d7f3a", "#6d8f46")
    put("439610457", "Dom z panelami i oszkloną loggią, ul. Kopernika 46", "a white cube of two floors under a red hipped roof with solar panels on it, a glazed box on its long balcony, two small attic windows, a rounded cream bay with more panels on its little roof, and a carport roofed with panels before it. The right wing hides behind a cherry tree and creepers and is mostly guessed, as are the back and the sides.",
        [22.9695385, 53.8475831], 12.9, 10.7, colors(white, red, WHITE, "#b9b0a0", chimney="#c9c4b8"), b, cap=[1, 7.5, 2, 9.7], seen="the upper front and the bay")

    block, red, rust, green = "#dcdad2", "#a8604c", "#8a3c34", "#b9b2a4"
    F, W, R, B, L = wall(5.2, 0, 15.3), wall(15.3, 5.4), side(20.5, 11.9), back(20.5, 11.8), ((0, 11.7), (0, 5.4))
    b = [body([(15.3, LOW), (20.5, LOW), (20.5, 5.0), (15.3, 4.35)], 0, 5.4, block), across(0, 20.5, [(5.4, LOW), (11.8, LOW), (11.8, 5.55), (5.4, 4.35)], "#a8a49a")] + slope(15.1, 20.7, -.2, 5.8, 4.35, 5.0, red, axis="t", over=(0, 0), thick=.13) + slope(-.2, 20.7, 5.3, 12.0, 4.4, 5.6, red, "#96543f", over=(0, 0), step=.4, thick=.12)
    b += blockwork(F, 0, 5.2, .1, 4.3, "#c0bdb4", .25, .5, .015) + [on(F, 1.2, 4.05, .05, 2.3, "#3a3634", out=.035)] + [on(F, 1.2, 2.5, .05, 2.3, rust, out=.06), on(F, 1.0, 4.25, 2.3, 2.5, "#a08a78", out=.09)] + lit(F, [(2.15, 1.15, 2.8, 3.4, 2)], "#6a4a3c")
    b += windows(W, 4, 15.3, 1.2, 1.4, 2.5, WHITE) + leaf(W, 7.6, 1.0, .1, 2.1, rust) + windows(B, 5, 20.5, 1.2, 2.6, 3.7, WHITE) + lit(R, [(2.7, 1.2, 1.6, 2.8, 2), (8.6, 1.2, 1.6, 2.8, 2)], WHITE) + lit(L, [(3.0, 1.2, 1.6, 2.8, 2)], WHITE) + clump(13.2, -1.2, 2.8, 3.2, "#6d8a3c", "#7d9a48") + clump(16.0, -4.6, 1.6, .7, "#c25a7a", "#5d8a40") + stack(4.0, 9.0, 5.0, 6.3, "#7a7672", .6, .5)
    put("439610349", "Warsztat ze skośnym dachem, ul. Kopernika 45", "a workshop at the end of a yard: a gable of white blocks under one red slope, a wide gate with one rust-red wing open and a flat window above it. The long wing behind it hides behind a house and trees; its windows are guessed.",
        [22.9700848, 53.8473609], 20.5, 11.9, colors(block, red, WHITE, green, door=rust), b, cap=[1, 14, 6.5, 11], seen="the gable with the gate")


def zurawia(street):
    """The shed of a farmyard, two buildings behind Żurawia and the house with two balconies between Kwaśna and Ziemiańska."""
    put = writer(street, "ulica Zakole and ulica Żurawia", "2024-08")
    grey, tones, tin, white = "#7d756c", ("#7d756c", "#6f675f", "#8a8278", "#645c55"), "#8a8f8c", "#d9dcda"
    F, R, L = wall(12.4, 5.0), side(12.4, 10.0), ((0, 10.2), (0, 5.0))
    b = [slab(t, t + .2, d, d + .2, 0, 2.75 + .13 * d, "#5a524b") for t in (2.6, 5.8, 9.0, 12.1) for d in (.1, 2.5)] + [slab(2.5, 12.4, .1, .28, 2.6, 2.8, "#5a524b")] + slope(2.2, 12.8, -.5, 5.2, 2.75, 3.6, tin, "#787d7a", over=(0, 0), step=.35)
    b += [across(0, 12.4, [(5.0, LOW), (10.0, LOW), (10.0, 2.1), (5.0, 3.1)], grey)] + slope(-.1, 12.5, 5.0, 10.2, 3.15, 2.1, tin, "#787d7a", over=(0, 0), step=.35) + planks(F, 0, 12.4, .05, 2.95, tones, ragged=.1)
    b += [on(F, 1.4, 3.8, .1, 2.1, "#6a625a", out=.06), on(F, 6.4, 9.4, .1, 2.1, "#6a625a", out=.06), on(F, 4.0, 4.7, .1, 2.0, "#38332f", out=.055)] + [on(F, a, a + .1, .1, 2.1, "#8f877d", out=.075) for a in (1.4, 2.6, 3.7, 6.4, 7.9, 9.3)]
    b += [on(R, 5.0, 10.0, .05, 2.05, white, out=.015)] + joints(R, 5.0, 10.0, [.25 + .22 * k for k in range(8)], "#b0b4b2", .02, .025) + planks(L, .1, 5.2, .05, (1.95, 2.9), tones) + planks(back(12.4, 10.0), 0, 12.4, .05, 2.0, tones)
    b += [slab(9.2, 11.6, 3.2, 4.6, 0, 1.4 + .5 * k, "#e9ebe8") for k in (0,)] + clump(9.6, 3.2, 2.4, 2.4, "#eef0ec", "#dfe2de")
    b += [q for k in range(3) for j in range(2 if k < 2 else 1) for q in clump(-4.4 + 1.5 * k + .5 * j, -.6, 1.6, 1.2, "#e6e8e4", "#d6d9d4", base=1.1 * j)]
    put("gugik-760336-671944", "Szopa w gospodarstwie, między ul. Zakole i Żurawią", "a farm shed of weathered upright planks with two plank gates, seen in July 2012; by August 2024 an open shelter on posts under a sheet roof had been built before it and its end towards Żurawia clad in white boards. Round bales wrapped in white foil stand under the roof and beside it. The back is guessed.",
        [22.9591569, 53.8466752], 12.4, 10.2, colors(grey, tin, DARK, "#6a625a"), b, cap=[1, 11, 6, 9], seen="the front in 2012 and the open end in 2024")

    put = writer(street, "ulica Żurawia", "2019-06")
    cream, tile, rib, brown = "#e9dfc2", "#6a5a52", "#5a4b44", "#5a3d30"
    F, R, L, B = wall(9.2, -2.6), ((9.2, -2.6), (9.2, 5.4)), ((0, 5.4), (0, -2.6)), back(9.2, 5.4)
    b = along(0, 9.2, -2.6, 5.4, 4.75, 7.25, 3.35, 1.4, cream, tile, rib, l=.4, r=.5, o=.5, step=.3)
    b += gable_bay(.4, 3.4, -2.75, .2, 4.0, 5.1, 6.5, cream, tile, rib, over=.35, trim=brown) + lit(wall(3.0, -2.75, .4), [(1.5, 1.1, 4.3, 5.4, 2)], brown) + lit(R, [(2.6, .75, 4.3, 5.5, 1), (4.2, .75, 4.3, 5.5, 1), (1.9, .7, 1.4, 2.6, 1), (3.1, .7, 1.4, 2.6, 1)], brown) + leaf(R, 4.4, .95, .15, 2.4, brown, "#7a5a48", ((.2, .8, .5, .92),))
    b += lit(F, [(2.0, 1.5, 1.2, 2.6, 2), (5.0, 1.5, 1.2, 2.6, 2), (7.6, 1.0, 1.2, 2.6, 2)], brown) + windows(B, 3, 9.2, 1.2, 1.2, 2.5, brown) + lit(L, [(2.8, 1.1, 4.0, 5.2, 2), (5.0, 1.1, 4.0, 5.2, 2), (4.0, 1.2, 1.2, 2.5, 2)], brown) + stack(3.6, 1.6, 6.9, 7.9, "#5a5250", .4, .4) + pipes([(9.1, -2.7)], 4.5, brown)
    b += tree(1.6, -6.2, 5.0, .6, 5.0) + tree(7.8, -5.0, 3.8, .9, 5.2) + clump(-1.6, -4.6, 3.6, 3.6, "#5d8038", "#6d9044")
    put("440049796", "Kremowy dom za sadem, ul. Żurawia 5", "a cream house under a brown tiled roof of two unequal slopes, two narrow windows over two more and a door in the gable that looks at the yard, a little gable over the front; fruit trees hide most of the front, so its windows are guessed like the back. The survey places the house some three metres nearer the street than the mapped outline, whose right third is an open yard.",
        [22.9607524, 53.8481551], 13.0, 6.5, colors(cream, tile, brown, "#b9ad94", door=brown), b, cap=[1, 8, -1.5, 4.5], seen="the right gable and the roof")

    rust, tin, plank, edge = "#8a6654", "#a9b3b8", "#5a3a34", "#7a4a3c"
    F, R, B = wall(12.6), side(12.6, 4.1), back(8.1, 8.7, .9)
    b = [across(0, 12.6, [(0, LOW), (4.1, LOW), (4.1, 3.75), (0, 3.05)], "#8a5a48"), across(.9, 8.1, [(4.1, LOW), (8.7, LOW), (8.7, 2.6), (4.1, 3.4)], plank)] + slope(0, 11.2, 0, 4.1, 3.1, 3.8, rust, "#7a5848", over=(.15, .25), step=.3) + slope(11.2, 12.7, -.2, 4.2, 3.1, 2.6, tin, "#98a2a6", axis="t", over=(0, 0), step=.3) + slope(.7, 8.4, 4.1, 8.9, 3.4, 2.6, tin, "#98a2a6", over=(0, 0), step=.25)
    b += planks(R, 0, 4.1, .05, 2.55, ("#9a5038", "#8c4631", "#a65a40")) + planks(F, 0, 12.6, .05, 2.95, ("#7a5040", "#6d4638", "#865a48")) + [on(F, 2.0, 4.4, .1, 2.2, "#4a332c", out=.07), on(F, 7.0, 7.9, .1, 2.0, "#4a332c", out=.07)] + lit(F, [(5.6, .9, 1.1, 1.9, 2), (9.6, .9, 1.1, 1.9, 2)], "#4a332c")
    b += [on(B, 0, 7.2, .05, 2.5, plank, out=.03)] + [on(B, a, z, .1, 2.35, "#64302c", out=.06) for a, z in ((1.0, 3.4), (3.5, 5.9))] + joints(B, 1.05, 5.85, [.5 + .4 * k for k in range(5)], "#52282a", .085, .03) + stack(6.6, 3.2, 3.6, 4.5, "#8f8578", .5, .5)
    b += lane((-2.0, -5.6), (9.6, -1.6), "pales", "#7a6452", None, None, 1.4, 2.3) + cypress(1.4, -3.0, 1.6, 4.6) + cypress(7.0, -1.2, 1.4, 3.4, ("#3f5a34", "#4a673c", "#365030")) + clump(5.0, -1.6, 2.4, 2.6, "#6d8a3c", "#7d9a48")
    put("440049523", "Szopa między podwórzami, ul. Żurawia 13 i Zielona 14", "a low shed of red-brown boards between two yards, its patched rusty roof rising to the middle and falling as pale sheet to Zielona, where it opens with a pair of wide dark gates. Behind a row of thujas the front towards Żurawia is partly guessed.",
        [22.9607261, 53.8472096], 12.6, 8.9, colors("#8a5a48", rust, "#4a332c", plank), b, cap=[1, 11, .6, 3.6], seen="both sides that look at the streets")

    put = writer(street, "ulica Kwaśna and ulica Ziemiańska", "2024-09")
    white, red, rib, yellow, wood, brick = "#efefea", "#8f3038", "#7d2830", "#e0c060", "#5a3f34", "#a06050"
    F, R, B, L = wall(11.3), side(11.3, 9.0), back(11.3, 9.0), left(9.0)
    b = along(0, 11.3, 0, 9.0, 5.35, 9.35, 5.35, 4.5, white, red, rib, l=.6, r=.6, o=.8, step=.35, thick=.14) + foot((F, R, B, L), 1.85, brick)
    b += [body([(3.0, 4.6), (9.1, 4.6), (9.1, 5.5), (6.05, 8.35), (3.0, 5.5)], 6.6, 9.02, yellow)] + slope(2.2, 6.05, 5.2, 10.3, 4.95, 8.55, red, rib, axis="t", over=(0, 0), step=.4) + slope(6.05, 9.9, 5.2, 10.3, 8.55, 4.95, red, rib, axis="t", over=(0, 0), step=.4)
    b += [slab(3.4, 8.7, 9.0, 10.2, y - .18, y, "#b9a890") for y in (2.3, 5.2)] + [q for y in (2.3, 5.2) for q in grid(((8.7, 10.15), (3.4, 10.15)), 0, 5.3, y, .95, "iron", wood)] + [slab(t, t + .2, 9.95, 10.15, 0, 5.9, wood) for t in (3.45, 8.45)] + [on(B, 2.9, 7.6, 2.0, 5.1, "#e6dcc0", out=.02)]
    b += leaf(B, 4.4, .8, 5.25, 7.1, "#8a939a", WHITE, ((.12, .88, .08, .94),)) + leaf(B, 6.15, .8, 5.25, 7.1, "#8a939a", WHITE, ((.12, .88, .08, .94),)) + leaf(B, 5.3, 1.6, 2.35, 4.45, "#8a939a", WHITE, ((.05, .47, .05, .95), (.53, .95, .05, .95))) + lit(B, [(1.45, .6, .9, 1.6, 1), (9.05, 1.05, .9, 1.6, 2)], WHITE)
    b += lit(L, [(2.0, .8, 5.9, 7.1, 2), (4.6, .95, 5.7, 7.1, 2), (6.0, .95, 5.7, 7.1, 2)], WHITE) + lit(L, [(2.6, 1.1, 2.7, 4.1, 2), (6.2, 1.1, 2.7, 4.1, 2), (3.8, .8, .8, 1.4, 1)], WHITE) + lit(R, [(2.4, .8, 2.7, 4.2, 1), (6.8, .8, 2.7, 4.2, 1), (4.5, 1.0, 6.0, 7.2, 2)], WHITE)
    b += [body([(4.6, 5.0), (6.6, 5.0), (6.6, 6.0), (5.6, 6.9), (4.6, 6.0)], -.1, 3.0, white)] + slope(4.2, 5.6, -.6, 2.4, 5.7, 7.0, red, axis="t", over=(0, 0)) + slope(5.6, 7.0, -.6, 2.4, 7.0, 5.7, red, axis="t", over=(0, 0)) + lit(wall(2.0, -.1, 4.6), [(1.0, 1.0, 5.2, 6.2, 2)], WHITE)
    b += lit(F, [(2.0, 1.4, 2.7, 4.2, 2), (8.8, 1.4, 2.7, 4.2, 2)], WHITE) + leaf(F, 5.6, 1.0, 1.9, 4.1, wood) + steps(4.8, 6.4, -2.0, -.7, 1.9, 8, "#a59a8c", bars="#5a4a42") + stack(3.2, 4.3, 9.0, 10.2, "#a85a48", 1.0, .55, pattern="brick") + stack(8.6, 4.5, 9.0, 10.3, "#a85a48", 1.0, .55, pattern="brick") + dish(8.2, 4.7, 10.6, .42, color="#e0e0dc") + [slab(5.6, 6.3, 2.0, 2.9, 7.5, 7.56, "#5a666c")]
    b += thujas((1.6, 11.4), (9.4, 11.4), 7, 1.1, 1.9) + clump(-2.4, 1.0, 3.6, 4.0, "#5d7a3c", "#6d8a48") + clump(3.0, -4.4, 5.2, 4.0, "#7a7a40", "#6a7a3c") + clump(9.4, -4.0, 5.2, 4.4, "#5d7038", "#6d8044") + spruce(-1.6, 5.6, 2.4, 4.4, "#4a6a4a")
    put("440236503", "Dom z żółtym szczytem i dwoma balkonami, ul. Kwaśna 74", "a white house on a red-brown plinth under a dark red roof; towards the field a broad cross gable painted yellow shelters two balconies on thin brown posts, one over the other, with two glazed doors above and one below. Two brick chimneys with a dish between them. Trees hide the front towards Kwaśna, so its door and windows are guessed. The field side is known from May 2013.",
        [22.9636501, 53.8376266], 11.3, 9.0, colors(white, red, WHITE, brick, door=wood, chimney="#a85a48"), b, cap=[1, 10.3, 1, 8], seen="the garden side, the left gable and the roof")


def wilcza(street):
    """The workshop between Wilcza and Głowackiego, a car shelter on Wilcza and two houses on Wiejska."""
    put = writer(street, "ulica Wilcza and ulica Głowackiego", "2024-09")
    grey, tile, rib, white, brown, dark = "#d3d3d0", "#a04a38", "#8c3f30", "#eceae4", "#6a4638", "#3a322e"
    F, G, L, R, B = wall(6.1, 0, .3), wall(6.2, 2.6, 6.4), ((.3, 8.3), (.3, 0)), side(12.6, 8.3), back(12.6, 8.3, .3)
    b = [body([(.3, LOW), (6.4, LOW), (6.4, 2.95), (.3, 4.35)], 0, 8.3, grey), across(.3, 12.6, [(2.6, LOW), (8.3, LOW), (8.3, 4.5), (2.6, 3.0)], grey)]
    b += slope(.05, 6.75, -.3, 2.9, 4.42, 2.9, tile, rib, axis="t", over=(0, 0), step=.3, thick=.12) + slope(.05, 12.9, 2.2, 8.6, 2.9, 4.6, tile, rib, over=(0, 0), step=.3, thick=.12) + slope(.05, 4.6, 2.9, 8.3, 4.42, 3.4, tile, axis="t", over=(0, 0), thick=.12) + slope(.05, 6.75, -.38, -.3, 4.25, 2.73, white, axis="t", over=(0, 0), thick=.24)
    b += [on(F, 1.0, 5.4, .05, 2.25, dark, out=.03)] + lit(G, [(.95, .75, .8, 2.15, 1)], brown) + lit(G, [(4.4, 1.6, 1.0, 2.1, 2)], brown) + [on(G, 3.3, 5.5, 2.2, 2.3, "#b9b4aa", out=.3)]
    b += [slab(t, t + .1, -2.6, -2.5, 0, 2.25, white) for t in (.2, 6.3, 6.6)] + [slab(0, 6.8, -2.65, -2.5, 2.2, 2.32, tile)] + slope(-.05, 6.85, -2.7, 0, 2.3, 2.55, "#8f4434", rib, over=(0, 0), step=.3)
    b += lit(R, [(4.4, 1.1, 2.45, 2.95, 2)], WHITE) + lit(L, [(2.2, 1.2, 1.1, 2.3, 2), (5.8, 1.2, 1.1, 2.3, 2)], WHITE) + [on(B, 0, 12.3, .0, 4.3, "#dcdad4", out=.02), on(B, 0, 12.3, 0, .5, "#c9c5bb", out=.035)] + [on(B, 1.1 * k + .3, 1.1 * k + .42, 3.4 - .3 * (k % 3), 4.25, "#c4c0b6", out=.03) for k in range(11)] + stack(10.9, 5.4, 3.7, 5.0, "#9a4a3c", .7, .6, pattern="brick") + [slab(t, t + .16, d, d + .16, 3.6, 4.6, tile) for t, d in ((4.9, 4.2), (8.7, 4.4), (9.2, 3.8))]
    b += lane((1.2, -14.8), (7.2, -14.8), "iron", "#ecebe6", None, None, 1.35, 3.0) + [slab(-1.6, 1.0, -15.0, -14.6, 0, 1.5, "#b9b5ab"), slab(7.4, 10.0, -15.0, -14.6, 0, 1.5, "#b9b5ab")] + clump(-.9, -6.4, 3.2, 2.1, "#cfc4b2", "#ddd3c2")
    put("377721074", "Warsztat z wiatą na samochody, ul. Wilcza 66", "a pale grey workshop in the shape of an L under red tiled slopes: the gable slants down to the right over a dark gateway and a shelter on white posts, the wing beside it has a brown-framed window; a broad brick chimney. The back, turned to the meadow on Głowackiego, is one bare streaked wall without a window, as the picture shows it, and the right end has a single small window under the slope. The left side is guessed.",
        [22.9629382, 53.8436781], 12.6, 8.3, colors(grey, tile, WHITE, white, door=dark, chimney="#9a4a3c"), b, cap=[1, 5.5, 3.4, 7.6], seen="the front, the back and the right end")

    put = writer(street, "ulica Wilcza", "2024-09")
    rust, zinc, post, dark = "#96584a", "#9aa1a4", "#5a4a42", "#5d544c"
    b = [slab(.05, .2, 0, 9.7, 0, 2.4, dark), slab(.05, 8.7, 9.5, 9.7, 0, 4.1, dark), slab(8.5, 8.65, 0, 9.7, 0, 2.4, dark), slab(5.7, 5.8, 3.0, 9.5, 0, 2.8, dark)] + [slab(t, t + .16, d, d + .16, 0, 2.35 + .18 * d, post) for t in (.1, 1.95, 5.0, 8.4) for d in (.1, 4.8)] + [slab(0, 8.7, .08, .26, 2.2, 2.4, post)]
    b += slope(-.2, 4.2, -.4, 9.9, 2.4, 4.25, rust, "#84493c", over=(0, 0), step=.3) + slope(4.2, 6.6, -.4, 9.9, 2.4, 4.25, "#a87a6c", "#8f6456", over=(0, 0), step=.3) + slope(6.6, 8.95, -.4, 9.9, 2.4, 4.25, zinc, "#8a9194", over=(0, 0), step=.3)
    b += planks(left(9.7), 0, 9.7, .05, (4.0, 2.35), ("#6a5a50", "#5f5047", "#74645a"), wide=.22) + planks(side(8.7, 9.7), 0, 9.7, .05, (2.35, 4.0), ("#6a5a50", "#5f5047", "#74645a"), wide=.22) + planks(back(8.7, 9.7), 0, 8.7, .05, 3.95, ("#6a5a50", "#5f5047", "#74645a"), wide=.22) + [on(back(8.7, 9.7), 3.0, 5.6, .1, 2.4, "#4a3f38", out=.07)]
    b += tree(-6.4, -7.0, 4.4, .5, 4.0) + clump(-1.8, 2.0, 2.4, 2.2, "#6d8a3c", "#7d9a48")
    put("377721066", "Wiata pod pordzewiałym dachem, ul. Wilcza 27", "a deep shelter for cars behind a white house: thin posts along its open front and one long slope of sheet, rust red on the left and pale zinc on the right. The sides and the back behind it, drawn as old boards, are guessed.",
        [22.9686378, 53.8419894], 8.7, 9.7, colors(dark, rust, DARK, "#8a857c"), b, cap=[1, 7.7, 2, 8], seen="the open front and the roof")

    put = writer(street, "ulica Wiejska and ulica Kopernika", "2024-08")
    slabs_, brown, shut_, white = "#cfd2d0", "#9a7060", "#6a3f36", "#eeede7"
    F, R, L, B = wall(12.1), side(12.1, 6.2), left(6.2), back(12.1, 6.2)
    b = pent(0, 12.1, 0, 6.2, 3.85, 4.85, slabs_, brown, "#8a6252", over=(.25, .4), step=.4, thick=.12) + blockwork(F, 0, 12.1, .1, 3.8, "#aeb2b0", .32, .6, .015) + [on(R, 0, 6.2, 0, 3.8, white, out=.02), face(R, [(0, 3.8), (6.2, 3.8), (6.2, 4.8)], white, out=.02)]
    b += lit(F, [(3.85, .85, 2.75, 3.6, 1), (7.6, 1.05, 2.6, 3.6, 1)], shut_, glass=shut_) + lit(R, [(3.2, .8, 2.7, 3.35, 2)], WHITE) + stack(7.9, 3.0, 4.2, 5.7, "#7a5a50", .55, .5) + stack(9.4, 5.0, 4.6, 6.4, "#8a4a3c", .3, .3)
    b += [slab(1.6, 12.0, -3.0, -1.9, 0, 2.2, "#46663a")] + [q for k in range(9) for q in clump(2.0 + 1.2 * k, -2.5, 1.6, 2.4 + .12 * (k % 3), "#4a6a3c", "#557747")] + lit(B, [(3.0, 1.2, 2.0, 3.2, 2), (8.6, 1.2, 2.0, 3.2, 2)], WHITE) + leaf(B, 6.0, .95, .1, 2.1, shut_) + lit(L, [(3.0, .9, 2.3, 3.2, 2)], WHITE) + clump(11.6, -1.0, 2.6, 3.4, "#6d8f3c", "#7d9f48")
    put("439609925", "Budynek za żywopłotem, ul. Wiejska", "a yard building faced with pale square slabs under a gently tilted roof of brown sheet, two openings closed with brown shutters just under the eave, a square chimney and a thin red one; a clipped hedge hides its lower part. The end towards Kopernika is white with one small window. The back and the left end are guessed.",
        [22.9687480, 53.8481349], 12.1, 6.2, colors(slabs_, brown, WHITE, "#b9bab4", chimney="#7a5a50"), b, cap=[1, 11, 1, 5.5], seen="the upper front and the right end")

    put = writer(street, "ulica Wiejska", "2024-08")
    white, grey, dark, pane = "#e4e5e4", "#c4c8ca", "#4a4d50", "#8a8f92"
    F, M, S, L, B, W = wall(6.8, 1.2), wall(3.7, 1.2, 6.8), side(10.5, 8.4), left(8.4), back(14.3, 8.4), wall(3.8, 1.2, 10.5)
    b = [across(0, 6.8, [(1.2, LOW), (8.4, LOW), (8.4, 7.75), (1.2, 6.75)], white), across(6.8, 10.5, [(2.2, LOW), (8.4, LOW), (8.4, 7.75), (2.2, 6.95)], white), slab(6.8, 10.5, 1.2, 2.2, LOW, 4.4, white), slab(6.8, 7.0, 1.2, 2.2, 4.4, 6.9, white), pent(10.5, 14.3, 1.2, 8.4, 2.1, 2.6, "#cfcfca", "#8a8f92", over=(.1, .2))[0]] + slope(10.4, 14.45, .95, 8.5, 2.1, 2.6, "#8a8f92", "#7c8184", over=(0, 0))
    b += slope(-.4, 6.9, .7, 8.8, 6.7, 7.85, dark, over=(0, 0), thick=.2) + slope(6.8, 10.8, .7, 8.8, 6.85, 8.0, dark, over=(0, 0), thick=.2) + [on(S, 1.2, 8.4, 0, 6.75, grey, out=.02), face(S, [(1.2, 6.75), (8.4, 6.75), (8.4, 7.75)], grey, out=.02)]
    b += lit(F, [(2.1, 1.9, 5.2, 6.05, 3), (5.3, .9, 5.2, 6.05, 1)], DARK) + lit(wall(3.7, 2.2, 6.8), [(2.3, 1.05, 5.75, 6.4, 1), (1.0, .95, 4.6, 6.5, 1)], DARK) + grid(((7.0, 1.25), (10.5, 1.25)), 0, 3.5, 4.4, .95, "iron", pane) + dish(4.0, 1.0, 5.0, .32, color="#4a4d50") + pipes([(.1, 1.1)], 6.6, dark)
    b += lit(F, [(2.1, 1.5, 1.6, 3.0, 2), (5.3, 1.5, 1.6, 3.0, 2)], DARK) + leaf(M, 1.2, .95, .4, 2.5, dark) + lit(M, [(2.7, 1.1, 1.6, 3.0, 1)], DARK) + [slab(3.4, 5.9, .1, 1.2, LOW, 2.4, white)] + garage(wall(2.5, .1, 3.4), 1.25, 2.1, 2.1, pane, "#767b7e") + lit(W, [(1.9, 1.2, .9, 1.8, 2)], WHITE)
    b += lit(L, [(2.4, 1.2, 5.0, 6.2, 2), (5.4, 1.2, 5.0, 6.2, 2), (4.0, 1.2, 1.6, 3.0, 2)], DARK) + lit(B, [(5.6, 1.4, 5.0, 6.3, 2), (9.0, 1.4, 5.0, 6.3, 2), (12.4, 1.4, 5.0, 6.3, 2), (5.6, 1.4, 1.6, 3.0, 2), (9.0, 1.4, 1.6, 3.0, 2), (12.4, 1.4, 1.6, 3.0, 2)], DARK) + stack(8.2, 5.2, 7.2, 8.5, "#7a7d80", .9, .5)
    b += clump(1.6, -2.4, 4.4, 4.4, "#8a9440", "#9aa34a") + clump(5.8, -2.8, 4.6, 4.0, "#7d8a3c", "#8d9a48") + clump(12.4, -1.0, 3.4, 4.6, "#5d7a3c", "#6d8a48") + [slab(8.6, 15.2, -6.0, -4.9, 0, 1.5, "#8a705c"), slab(8.4, 15.4, -6.2, -4.7, 1.5, 1.6, "#7fa3bb")]
    put("439610412", "Biały dom pod ciemnym okapem, ul. Wiejska 15", "a white two-storey house under two dark flat slopes that rise to the back, a recessed loggia with two dark windows in the right third, a bare grey end wall; fruit trees and a long stack of firewood under a blue sheet hide the ground floor, which is guessed together with the back and the left side. The low wing at the right is known from the survey only.",
        [22.9679888, 53.8483847], 14.3, 8.4, colors(white, dark, DARK, "#b9bab8", chimney="#7a7d80"), b, cap=[1, 9.5, 3, 7.5], seen="the upper floor and the right end")


def letniskowa(street):
    """The timber house with the carved star at Letniskowa and the low white-roofed one behind it, and two buildings on Śliwkowa."""
    put = writer(street, "ulica Letniskowa", "2024-08")
    red, tones, green, rib, beam, dark, trim = "#8a3a2e", ("#8f3c30", "#84362b", "#993f33"), "#5a7048", "#4c603c", "#9a3a2c", "#4a2a24", "#7d9a78"
    F, M, R, L, B, P = wall(3.6, .1, 3.45), wall(3.5, 1.5, 7.05), side(10.55, 9.6), left(9.6), back(10.55, 9.6), wall(3.6, 1.5, 3.45)
    b = [across(0, 10.55, [(1.5, LOW), (9.6, LOW), (9.6, 4.1), (5.45, 8.5), (1.5, 4.1)], red), slab(3.45, 7.05, .1, 1.5, LOW, 3.55, red), body([(3.45, 3.5), (7.05, 3.5), (7.05, 6.7), (5.25, 8.3), (3.45, 6.7)], 1.5, 5.0, red)]
    b += slope(-.4, 10.95, .85, 5.45, 3.4, 8.55, green, rib, over=(0, 0), step=.3, thick=.12) + slope(-.4, 10.95, 5.45, 10.2, 8.55, 3.45, green, rib, over=(0, 0), step=.3, thick=.12)
    b += slope(2.55, 5.25, -.75, 5.4, 6.05, 8.6, green, rib, axis="t", over=(0, 0), step=.3, thick=.12) + slope(5.25, 7.95, -.75, 5.4, 8.6, 6.05, green, rib, axis="t", over=(0, 0), step=.3, thick=.12)
    b += slope(2.5, 5.25, -.85, -.75, 5.86, 8.42, trim, axis="t", over=(0, 0), thick=.3) + slope(5.25, 8.0, -.85, -.75, 8.42, 5.86, trim, axis="t", over=(0, 0), thick=.3) + [face(wall(3.6, .1, 3.45), [(-.2, 5.9), (3.8, 5.9), (3.8, 6.35), (1.8, 8.2), (-.2, 6.35)], dark, out=-1.25, near=-1.35)]
    b += [face(wall(1, -.6, 4.75), [(.5 + r * x, 7.45 + r * y * 1.25) for r, x, y in ((.42, 0, -1), (.12, .7, -.7), (.3, 1, 0), (.12, .7, .7), (.42, 0, 1), (.12, -.7, .7), (.3, -1, 0), (.12, -.7, -.7))], beam, out=.03)]
    b += [slab(t, t + .17, .12, .29, 3.55, 6.45, beam) for t in (3.45, 6.88)] + [slab(3.45, 7.05, .12, .29, 5.75, 5.93, beam)] + [face(F, q, beam, out=.0, near=-.14) for q in ([(.17, 4.95), (.32, 4.95), (1.15, 5.75), (.95, 5.75)], [(3.28, 4.95), (3.43, 4.95), (2.65, 5.75), (2.45, 5.75)])] + grid(((3.45, .15), (7.05, .15)), 0, 3.6, 3.55, 1.0, "boards", "#5f3a30") + grid(((7.0, .15), (7.0, 1.5)), 0, 1.35, 3.55, 1.0, "boards", "#5f3a30")
    b += levels(F, 0, 3.6, .3, 3.45, tones, wide=.2) + levels(M, 0, 3.5, .3, 3.5, tones, wide=.2) + levels(R, 1.5, 9.6, .3, 4.0, tones, wide=.2) + levels(L, 0, 8.1, .3, 4.0, tones, wide=.2) + levels(B, 0, 10.55, .3, 4.0, tones, wide=.2) + levels(P, 0, 3.6, 3.7, 5.7, tones, wide=.2)
    b += lit(P, [(1.9, 2.5, 3.75, 5.5, 3)], WHITE, case=dark, wide=.08, out=.075) + lit(F, [(1.4, 1.1, 1.35, 2.6, 2)], WHITE, case=dark, wide=.1, out=.075) + lit(M, [(2.15, 1.75, 1.6, 2.95, 2)], WHITE, case=dark, wide=.1, out=.075) + leaf(M, .5, .9, .4, 2.4, dark, "#6a3028") + dish(5.95, -.2, 3.15, .42) + slope(6.95, 8.1, .3, 1.5, 2.6, 3.4, green, rib, over=(0, 0))
    b += [q for t in (9.55, 1.4) for q in slope(t - .45, t + .45, 2.6, 3.35, 5.44, 6.28, "#d9ddda", over=(0, 0), thick=.05) + slope(t - .34, t + .34, 2.7, 3.25, 5.58, 6.19, "#4d575c", over=(0, 0), thick=.06)] + stack(7.6, 5.6, 8.2, 9.3, "#a0563f", .8, .55, pattern="brick") + [on(F, a, a + .14, .3, 3.5, dark, out=.07) for a in (0, 3.46)]
    b += lit(R, [(4.0, 1.1, 1.3, 2.6, 2), (7.0, 1.1, 1.3, 2.6, 2), (5.5 - 1.5 + .0, 1.1, 5.0, 6.2, 2)], WHITE, case=dark, wide=.1, out=.075) + lit(L, [(2.6, 1.1, 1.3, 2.6, 2), (6.0, 1.1, 1.3, 2.6, 2), (4.15, 1.2, 5.0, 6.2, 2)], WHITE, case=dark, wide=.1, out=.075) + lit(B, [(2.0, 1.3, 1.3, 2.6, 2), (8.4, 1.3, 1.3, 2.6, 2)], WHITE, case=dark, wide=.1, out=.075) + leaf(B, 5.2, 1.5, .4, 2.5, dark, None, ((.1, .46, .2, .9), (.54, .9, .2, .9)))
    b += [slab(-1.0, 5.8, -8.0, -7.1, 0, 1.4, "#5d8040")] + [q for k in range(7) for q in clump(-.6 + 1.05 * k, -7.6, 1.5, 1.65, "#5d8040", "#6d9048")] + clump(13.6, -4.6, 2.8, 5.4, "#7d9440", "#8fa04a") + clump(14.4, -2.6, 2.4, 4.8, "#a08a48", "#7d9440") + lane((6.2, -9.4), (11.6, -9.4), "iron", "#a0705c", None, ("#a89a8c", .2), 1.2, 2.6)
    put("247407872", "Drewniany dom z gwiazdą w szczycie, ul. Letniskowa 9", "a house of dark red level boards under a steep green tiled roof: its gable stands forward on two braced posts over a balcony with a rail of level boards, a carved four-pointed star hangs from its peak and a glazed door with three lights opens behind. A hood of the same tiles covers the door in the corner. A hedge and hops hide the foot; the sides and the back are guessed.",
        [22.9932763, 53.8497132], 10.6, 9.6, colors(red, green, WHITE, "#7a6a60", door=dark, chimney="#a0563f"), b, cap=[1, 9.5, 3, 8], seen="the front")

    grey, sheet, brown = "#c9cac9", "#dfe1de", "#4a3a34"
    F, R, L, B = wall(15.3, .1), side(15.35, 5.7), left(5.7), back(15.35, 5.7)
    b = pent(.1, 15.3, .1, 5.7, 2.45, 3.4, grey, sheet, "#cdd0cc", over=(.15, .3), step=.5) + lit(F, [(7.9, 1.25, .8, 1.95, 2), (4.0, 1.25, .8, 1.95, 2), (1.6, 1.0, .8, 1.95, 2), (13.3, 1.25, .8, 1.95, 2)], WHITE) + leaf(F, 10.9, .95, .1, 2.1, brown) + pipes([(9.9, 0)], 2.4, "#6a5a54") + [slab(0, 15.4, -.32, -.24, 2.3, 2.42, "#5a4a46")]
    b += lit(R, [(2.8, 1.0, 1.0, 2.0, 2)], WHITE) + lit(L, [(2.8, 1.0, 1.0, 2.0, 2)], WHITE) + lit(B, [(3.0, .9, 1.9, 2.6, 2), (7.6, .9, 1.9, 2.6, 2), (12.2, .9, 1.9, 2.6, 2)], WHITE) + clump(5.4, -2.6, 2.8, 2.5, "#5d7a3c", "#6d8a48") + clump(3.0, -3.6, 2.8, 2.8, "#5d7a3c", "#6d8a48") + [slab(9.0, 9.6, -.9, -.3, 0, .85, "#2f5a9a")]
    put("405416274", "Niski budynek pod białą blachą, ul. Letniskowa 10A", "a long low building of grey render behind number 10A, one slope of white sheet, a white window of two lights and a brown door in the part the street sees. The other windows, the sides and the back are guessed.",
        [22.9933034, 53.8492403], 15.4, 5.7, colors(grey, sheet, WHITE, "#b0aea8", door=brown), b, cap=[1, 14, 1, 5], seen="the middle of the front")

    put = writer(street, "ulica Śliwkowa", "2012-07")
    taupe, line_, red, rib, gate_ = "#a08f86", "#8a7a72", "#a8404a", "#96363f", "#b23a3e"
    F, L, R, B = wall(6.7), ((0, 16.0), (0, 0)), side(6.7, 16.0), back(6.7, 16.0)
    ribs = lambda line, long, y: [on(line, .3 * k, .3 * k + .03, .05, y, line_, out=.02) for k in range(1, int(long / .3))]  # noqa: E731
    b = gable(0, 6.7, 0, 16.0, 3.0, 5.0, 3.0, 3.35, taupe, red, rib, f=.25, k=.25, l=.35, r=.35, step=.35) + ribs(F, 6.7, 2.95) + ribs(L, 16.0, 2.95) + ribs(R, 16.0, 2.95) + ribs(B, 6.7, 2.95)
    b += lit(F, [(4.0 + 1.0 * k, .85, 1.0, 2.0, 1) for k in range(-1, 2)], "#6a4a40") + [on(L, a, z, .1, 2.8, gate_, out=.04) for a, z in ((0.1, 2.3), (3.25, 5.65), (6.8, 11.2), (11.3, 15.8))] + [on(L, a, a + .05, .1, 2.8, "#8c2c30", out=.055) for a in (1.2, 4.45, 9.0, 13.5)] + [on(B, 2.0, 4.8, .1, 2.6, gate_, out=.04)]
    b += [slab(.9, 2.3, -1.6, -.3, 0, 1.6, "#8f877c")] + planks(wall(1.4, -1.6, .9), 0, 1.4, .02, 1.6, ("#8f877c", "#7f776d", "#9f978b")) + clump(4.6, -1.2, 2.6, 1.8, "#5d7a3c", "#6d8a48")
    put("440236439", "Hala z czerwonymi bramami, ul. Śliwkowa", "a hall of taupe ribbed sheet under a red sheet roof, a strip of three windows in its gable; the long side towards the yard is almost all red gates, the other long side is bare, as the pictures show. Street View knows this end of the street from July 2012 only; the survey of 2025 finds the same hall. The far gable is guessed.",
        [22.9501691, 53.8538607], 6.7, 16.0, colors(taupe, red, "#6a4a40", "#8a7a72", door=gate_), b, cap=[1, 5.7, 2, 14], seen="the front gable and both long sides")

    cream, tile, rib, crimson, wood, teal, brick = "#ecd89a", "#6a3f42", "#5c3639", "#96343c", "#8a5236", "#48b09a", "#c9a45c"
    F, R, L, B, U = wall(5.9), side(5.9, 15.1), left(15.1), back(5.9, 15.1), side(4.7, 15.1)
    b = [slab(0, 5.9, 0, 15.1, LOW, 3.35, cream), slab(.5, 4.7, 0, 15.1, 3.3, 5.0, cream), tent([(-.9, -.95), (6.1, -.95), (6.1, 15.9), (-.9, 15.9)], [(2.6, 2.6), (2.6, 12.4)], 4.95, 6.35, tile, under=crimson)] + [slab(-.95, 6.15, -1.0, -.92, 4.82, 5.04, crimson), slab(6.08, 6.16, -.95, 15.9, 4.82, 5.04, crimson), slab(-.96, -.88, -.95, 15.9, 4.82, 5.04, crimson), slab(-.95, 6.15, 15.87, 15.95, 4.82, 5.04, crimson)]
    b += slope(4.7, 6.35, -.35, 15.4, 4.2, 3.4, tile, rib, axis="t", over=(0, 0), step=.35, thick=.12) + [slab(6.33, 6.41, -.35, 15.4, 3.26, 3.54, crimson)] + slope(-1.6, .5, -.35, 15.4, 3.15, 4.2, tile, rib, axis="t", over=(0, 0), step=.35, thick=.12) + [slab(-1.68, -1.6, -.35, 15.4, 3.0, 3.3, crimson)] + slope(4.65, 6.4, -.43, -.35, 4.05, 3.2, crimson, axis="t", over=(0, 0), thick=.3) + slope(-1.65, .55, -.43, -.35, 2.95, 4.05, crimson, axis="t", over=(0, 0), thick=.3)
    b += [on(U, .1, 15.0, 4.0, 4.95, wood, out=.03)] + joints(U, .1, 15.0, [4.2, 4.4, 4.6, 4.8], "#6d3f2a", .042, .02) + lit(U, [(3.4, .9, 4.35, 4.85, 2), (8.0, .9, 4.35, 4.85, 2), (13.4, .9, 4.35, 4.85, 2)], "#6a3a2a", out=.05)
    b += slope(4.6, 6.5, 7.6, 9.9, 3.3, 4.85, tile, rib, over=(0, 0), step=.4, thick=.12) + slope(4.6, 6.5, 9.9, 12.2, 4.85, 3.3, tile, rib, over=(0, 0), step=.4, thick=.12) + [face(R, [(9.9, 1.95), (11.85, 3.42), (9.9, 4.78), (7.95, 3.42)], teal, out=.42, near=.0)] + [face(R, q, crimson, out=.5, near=.42) for q in ([(7.75, 3.28), (7.95, 3.28), (9.98, 4.82), (9.9, 4.95)], [(12.05, 3.28), (9.9, 4.95), (9.82, 4.82), (11.85, 3.28)])]
    b += [prism([(2.6 + x, z + y) for x, y in ((-.55, -.35), (.55, -.35), (.4, .5), (-.4, .5))], 5.75, 6.25, crimson) for z in (2.5, 12.5)] + [dict(rect_m=[2.6 - w, 2.6 + w, z - w, z + w], from_m=y0, to_m=y1, shape="cone", color=crimson) for z in (2.5, 12.5) for w, y0, y1 in ((.45, 6.2, 6.75), (.22, 6.5, 7.4))] + stack(2.9, 7.6, 5.9, 7.1, brick, 1.1, .7, cap="#b8934e", pattern="brick")
    b += lit(F, [(2.9, 1.7, 3.55, 4.75, 2)], "#5a3a30") + [on(F, 1.0, 4.1, .1, 2.6, "#8a9aa8", out=.03)] + lit(L, [(3.0, 1.3, 1.0, 2.4, 2), (7.5, 1.3, 1.0, 2.4, 2), (12.0, 1.3, 1.0, 2.4, 2)], "#5a3a30") + lit(B, [(1.6, 1.2, 1.0, 2.4, 2), (3.3, 1.7, 3.55, 4.75, 2)], "#5a3a30") + leaf(B, 4.2, .95, .1, 2.2, "#5a3a30")
    b += [slab(-1.2, 5.6, -6.0, -.6, 0, 2.2, "#a08478")] + slope(-1.4, 5.8, -6.3, -.4, 2.2, 2.7, "#8fb4ac", "#7da299", over=(0, 0), step=.3) + [on(wall(6.8, -6.0, -1.2), .45 * k, .45 * k + .05, .05, 2.15, "#8c5a48", out=.02) for k in range(1, 15)] + clump(7.0, 12.0, 1.6, 1.0, "#6d8a3c", "#7d9a48")
    put("440236505", "Dom jak pagoda z turkusowym rombem, ul. Śliwkowa", "a long narrow house of cream render under two tiers of eaves like a pagoda: a hipped roof of dark red tiles with a horn at each end of its ridge, a skirt of tiles lower down, a strip of boarding with small windows between them, and in the middle of the bare side wall a little gable filled with a turquoise diamond. A rusty shed under green sheet stands before it. Street View knows it from July 2012 only; the survey of 2025 finds the same roofs. The left side and the back are guessed.",
        [22.9507850, 53.8536870], 5.9, 15.1, colors(cream, tile, "#5a3a30", "#cfc09a", chimney=brick), b, cap=[1, 4.4, 2, 13], seen="the front above the shed and the right side")


def jeziorna(street):
    """The white house with portholes on Jeziorna, two houses on Sitowia, the block barn on Jagodowa and the red house by the lake at Sajenek."""
    put = writer(street, "ulica Jeziorna", "2024-08")
    white, wood, tin, seam, slate, frame = "#edeeec", "#6a5048", "#84605a", "#74524c", "#5c5a62", "#3a3634"
    F, S, C, R, L, B, H = wall(5.5), ((5.5, 0), (5.5, 2.6)), wall(3.5, 2.6, 5.5), side(9.0, 12.0), left(10.6), back(9.0, 12.0, 4.6), wall(3.5, 2.6, 5.5)
    b = [slab(0, 5.5, 0, 10.6, LOW, 8.6, white), slab(4.6, 9.0, 2.6, 12.0, LOW, 8.7, white), body([(0, 8.5), (5.5, 8.5), (2.75, 10.75)], 0, 10.6, wood), across(4.6, 9.0, [(2.6, 8.6), (12.0, 8.6), (7.3, 10.6)], wood)]
    b += slope(-.45, 2.75, -.45, 10.9, 8.25, 10.85, tin, seam, axis="t", over=(0, 0), step=.6, thick=.12) + slope(2.75, 5.95, -.45, 10.9, 10.85, 8.25, tin, seam, axis="t", over=(0, 0), step=.6, thick=.12) + slope(4.6, 9.35, 2.1, 7.3, 8.4, 10.7, tin, seam, over=(0, 0), step=.6, thick=.12) + slope(4.6, 9.35, 7.3, 12.5, 10.7, 8.4, tin, seam, over=(0, 0), step=.6, thick=.12)
    b += gable_bay(5.9, 8.0, 2.55, 7.0, 7.3, 9.8, 10.75, wood, tin, seam, over=.25) + leaf(H, 1.45, .9, 7.5, 9.6, frame, WHITE, ((.1, .9, .05, .95),)) + grid(((6.1, 2.45), (7.8, 2.45)), 0, 1.7, 7.4, .85, "iron", frame)
    b += lit(F, [(.95, 1.4, 5.7, 7.05, 2), (3.1, 1.4, 5.7, 7.05, 2)], frame) + [on(F, 1.75, 2.3, 5.62, 7.12, wood, out=.03), on(F, 3.9, 5.5, 5.62, 7.12, wood, out=.03), on(S, 0, 2.6, 5.62, 7.12, "#5a3d36", out=.03), on(C, 0, .9, 5.62, 7.12, "#5a3d36", out=.03)] + lit(F, [(3.45, .85, 8.75, 9.95, 1)], frame, case=WHITE, wide=.06)
    ring = lambda s, y, r, c, o: face(F, [(s + r * x, y + r * z) for x, z in ((0, -1), (.5, -.866), (.866, -.5), (1, 0), (.866, .5), (.5, .866), (0, 1), (-.5, .866), (-.866, .5), (-1, 0), (-.866, -.5), (-.5, -.866))], c, out=o)  # noqa: E731
    b += [q for s, y, r in ((.55, 4.25, .17), (1.15, 3.8, .22), (.85, 3.12, .24)) for q in (ring(s, y, r + .07, "#8f8a86", .03), ring(s, y, r, "#2c3236", .045))]
    b += lit(F, [(3.35, 1.8, 2.75, 4.2, 2)], frame, case=wood, wide=.08) + [on(line, 0, n, -.1, 1.75, slate, out=.05) for line, n in ((F, 5.5), (S, 2.6), (C, 3.5), (((9.0, 2.6), (9.0, 12.0)), 9.4))] + blockwork(F, 0, 5.5, .05, 1.7, "#77747c", .18, .42, .062) + [on(L, 0, 4.6, -.1, 1.75, slate, out=.05)]
    b += [on(L, 5.0, 10.2, .3, 4.0, "#2f2a2a", out=.03), on(L, 7.2, 8.2, 1.0, 3.1, "#5a3a34", out=.05), slab(-1.9, 0, .4, 5.6, 4.0, 4.2, frame), slab(-1.8, -1.6, .5, .7, 0, 4.0, "#5a3d36"), slab(-1.8, -1.6, 3.2, 3.4, 0, 4.0, "#5a3d36"), slab(-1.8, 0, 2.4, 3.6, 0, .9, "#6d6a68")] + steps(-1.7, -.2, .9, 2.4, .9, 5, "#7a7672", bars=frame)
    b += lit(L, [(2.6, 1.3, 2.7, 4.1, 2), (2.6, 1.3, 5.7, 7.05, 2), (7.6, 1.3, 5.7, 7.05, 2)], frame) + lit(B, [(1.4, 1.2, 2.7, 4.1, 2), (3.0, 1.2, 5.7, 7.05, 2)], frame) + lit(back(4.6, 10.6), [(2.3, 1.3, 5.7, 7.05, 2)], frame) + pipes([(5.6, -.08), (8.95, 2.5)], 8.4, frame) + stack(5.0, 6.4, 10.0, 11.5, "#a0523c", .9, .6, pattern="brick")
    b += lane((-1.6, -4.4), (4.4, -4.2), "pales", "#4a3834", None, None, 1.0, 2.4) + cypress(8.2, .8, 1.6, 5.4, ("#8a8a4a", "#7a803f", "#98944f")) + spruce(11.6, -4.6, 5.0, 10.5, "#8fa6a0") + tree(-3.6, -.8, 3.2, 2.4, 7.0, ("#7a9a48", "#89a955", "#6d8d3e"))
    put("440039937", "Biały dom z iluminatorami, ul. Jeziorna 37", "a tall white house with three round portholes scattered beside the corner of its front, bands of dark boarding between the windows and in both gables, a foot of dark split stone and a brown sheet roof over two wings set at right angles; a boarded dormer with a glazed door looks over the inner corner. The long right wall is bare, as the picture shows. A porch on posts at the left stands half behind a weeping willow; the back is guessed.",
        [23.0298879, 53.8560724], 9.0, 12.0, colors(white, tin, frame, slate, door="#5a3a34", chimney="#a0523c"), b, cap=[1, 8, 3, 10], seen="the front and the right side")

    put = writer(street, "ulica Sitowia", "2013-05")
    shell, white, tile, rib, oak, soffit, stone = "#c9bfa8", "#eceae2", "#6a4c40", "#5a4036", "#8a5230", "#a06a3c", "#9a8f80"
    F, W, L, G, R, B = wall(10.0, 0, 1.1), wall(14.8), ((1.1, 10.6), (1.1, 0)), ((0, 8.3), (0, 4.1)), side(14.75, 8.8), back(7.6, 10.6, 1.1)
    b = [body([(1.1, LOW), (11.4, LOW), (11.4, 4.35), (6.6, 8.75), (1.1, 3.7)], 0, 10.6, shell), across(7.0, 14.75, [(0, LOW), (8.8, LOW), (8.8, 3.0), (4.4, 7.05), (0, 2.75)], shell)]
    b += slope(.2, 6.6, -.75, 11.0, 2.9, 8.85, tile, rib, axis="t", over=(0, 0), step=.35, thick=.13) + slope(6.6, 11.4, -.75, 11.0, 8.85, 4.45, tile, rib, axis="t", over=(0, 0), step=.35, thick=.13) + slope(10.9, 15.2, -.6, 4.4, 2.15, 7.15, tile, rib, over=(0, 0), step=.35, thick=.13) + slope(8.5, 15.2, 4.4, 9.4, 7.15, 2.15, tile, rib, over=(0, 0), step=.35, thick=.13) + slope(8.6, 10.9, 1.2, 4.4, 3.95, 7.15, tile, rib, over=(0, 0), step=.35, thick=.13)
    b += slope(.2, 6.6, -.83, -.75, 2.72, 8.67, "#5a3a2c", axis="t", over=(0, 0), thick=.32) + slope(6.6, 11.4, -.83, -.75, 8.67, 4.27, "#5a3a2c", axis="t", over=(0, 0), thick=.32) + slope(.4, 6.6, -.7, 0, 2.9, 8.68, soffit, axis="t", over=(0, 0), thick=.05) + slope(6.6, 11.3, -.7, 0, 8.68, 4.36, soffit, axis="t", over=(0, 0), thick=.05)
    b += [prism([(1.1, 4.1), (0, 5.2), (0, 7.1), (1.1, 8.3)], LOW, 2.9, white), across(-.0, 3.4, [(4.1, 2.8), (8.3, 2.8), (8.3, 5.6), (6.2, 7.6), (4.1, 5.6)], white)] + slope(-.45, 4.8, 3.6, 6.2, 5.1, 7.75, tile, rib, over=(0, 0), step=.4, thick=.12) + slope(-.45, 4.8, 6.2, 8.8, 7.75, 5.1, tile, rib, over=(0, 0), step=.4, thick=.12)
    A_ = ((-.02, 8.3), (-.02, 4.1))
    b += [face(A_, [(1.6, 3.2), (2.6, 3.2), (2.6, 4.9), (2.5, 5.25), (2.1, 5.5), (1.7, 5.25), (1.6, 4.9)], oak, out=.03), face(A_, [(1.68, 3.28), (2.52, 3.28), (2.52, 4.9), (2.42, 5.18), (2.1, 5.4), (1.78, 5.18), (1.68, 4.9)], "#4d575c", out=.045), on(A_, 2.07, 2.13, 3.28, 5.4, oak, out=.055)] + lit(((0, 7.1), (0, 5.2)), [(.95, 1.1, .75, 2.3, 1)], oak) + lit(((1.1, 8.3), (0, 7.1)), [(.8, .8, .75, 2.3, 1)], oak) + lit(((0, 5.2), (1.1, 4.1)), [(.8, .8, .75, 2.3, 1)], oak)
    b += lit(F, [(3.65, 1.0, 3.75, 5.15, 1), (5.05, .85, 2.95, 5.15, 1), (6.5, 1.0, 3.8, 5.15, 1), (2.15, 1.7, .7, 2.2, 2), (7.2, .5, .7, 2.2, 1), (8.35, .5, .7, 2.25, 1)], oak) + leaf(F, 5.0, 1.4, .38, 1.95, "#a8763c", oak, ((.12, .3, .3, .9),)) + [slab(3.7, 8.3, -.9, 0, 2.5, 2.72, "#a59a84")] + garage(W, 12.6, 2.6, 1.95, "#8a4a30", "#713b26", oak)
    b += [body([(11.4, 3.4), (13.8, 3.4), (13.8, 4.75), (12.6, 5.75), (11.4, 4.75)], .4, 3.8, "#a0683c")] + slope(11.0, 12.6, .0, 3.4, 4.45, 5.95, tile, axis="t", over=(0, 0)) + slope(12.6, 14.2, .0, 3.4, 5.95, 4.45, tile, axis="t", over=(0, 0)) + lit(wall(2.4, .4, 11.4), [(1.2, 1.15, 3.65, 4.6, 1)], oak)
    b += [slab(3.7, 8.3, -1.6, 0, 0, .3, stone), slab(3.2, 8.8, -2.1, -1.6, 0, .15, stone)] + foot((F, L), .35, "#a89a88") + stack(8.6, 5.0, 7.4, 9.0, "#4a3a34", .5, .5) + lit(L, [(1.4, 1.1, .8, 2.1, 2), (8.6, 1.1, .8, 2.1, 2)], oak) + lit(B, [(1.6, 1.4, .8, 2.2, 2), (4.4, 1.6, .1, 2.2, 2), (3.2, 1.4, 3.8, 5.1, 2)], oak) + lit(back(14.75, 8.8, 7.6), [(3.4, 1.5, .8, 2.2, 2)], oak) + lit(R, [(4.4, 1.2, 3.8, 5.0, 2), (3.0, 1.0, .9, 2.0, 2)], oak)
    b += [q for a, z in ((-2.2, 2.9), (3.1, 7.2)) for q in lane((a, -11.6), (z, -11.6), "iron", "#6a5a50", None, ("#b5aa9a", .25), 1.5, 5.0)] + [slab(t, t + .5, -11.9, -11.4, 0, 1.75, "#a89a86") for t in (-2.6, 2.8, 7.1)] + clump(6.9, -8.6, 1.4, 1.2, "#4f6a34", "#5d7a40")
    put("978800697", "Dom z łukowym oknem w bocznym szczycie, ul. Sitowia 23", "a large house of bare grey-beige render under brown tiles: one broad gable over the front with three upper windows, the middle one down to the floor, a slab over the door, a wing with a brown garage and a boarded dormer, and on the left a white gable on an angled bay with an arched window. In the picture of May 2013, the last there is, it had just been finished; the survey of 2025 finds the same roofs. The back and the right side are guessed.",
        [22.9198818, 53.8641988], 14.8, 10.6, colors(shell, tile, oak, "#a89a88", door="#a8763c", chimney="#4a3a34"), b, cap=[2, 13, 1, 8], seen="the front and the left side")

    black, rib, maroon, beige, band, tan, brick = "#4a4a46", "#3e3e3a", "#7a2e34", "#d8c0a4", "#eae4d4", "#5a4038", "#c08a3c"
    F, M, N_, L, R, B = wall(8.7, 0, 2.7), wall(2.65, 3.5, 0), wall(2.6, 3.4, 11.4), ((0, 13.5), (0, 3.5)), ((14.0, 3.4), (14.0, 16.1)), back(14.0, 16.1, 4.1)
    b = [across(0, 14.0, [(3.5, LOW), (13.5, LOW), (13.5, 3.3), (8.4, 7.3), (3.5, 3.3)], beige), slab(2.7, 11.4, 0, 3.6, LOW, 2.7, maroon), slab(4.1, 14.0, 13.4, 16.1, LOW, 3.4, beige), body([(4.1, 3.3), (14.0, 3.3), (9.3, 6.95)], 13.0, 16.1, beige)]
    b += slope(-.5, 14.5, 2.5, 8.4, 2.55, 7.35, black, rib, over=(0, 0), step=.35, thick=.13) + slope(-.5, 14.5, 8.4, 14.2, 7.35, 2.75, black, rib, over=(0, 0), step=.35, thick=.13) + slope(-1.2, 15.2, 2.5, 5.3, 2.56, 4.84, black, rib, over=(0, 0), step=.35, thick=.14) + slope(-1.2, 15.2, 11.6, 14.2, 4.81, 2.76, black, rib, over=(0, 0), step=.35, thick=.14)
    b += [tent([(2.1, -.6), (12.0, -.6), (12.0, 7.4), (2.1, 7.4)], [(7.05, 4.4), (7.05, 7.4)], 2.45, 5.95, black, under="#5a4038")] + slope(3.5, 9.3, 12.4, 16.6, 2.75, 7.1, black, rib, axis="t", over=(0, 0), step=.4, thick=.13) + slope(9.3, 14.6, 12.4, 16.6, 7.1, 2.85, black, rib, axis="t", over=(0, 0), step=.4, thick=.13)
    b += lit(F, [(2.65, 1.65, .75, 2.2, 2), (5.3, 1.75, .75, 2.2, 2)], tan, case=band, wide=.16) + lit(M, [(1.55, 1.2, .75, 2.2, 2)], tan, case=band, wide=.12) + leaf(N_, 1.3, 1.0, .1, 2.2, tan, band) + stack(3.1, 5.1, 4.2, 7.0, brick, .65, .5, cap="#a8742c", pattern="brick") + dish(6.9, 8.0, 7.7, .3)
    b += lit(L, [(2.4, 1.3, .75, 2.2, 2), (6.8, 1.3, .75, 2.2, 2), (5.1, 1.2, 4.0, 5.4, 2)], tan, case=band, wide=.12) + lit(R, [(2.4, 1.3, .75, 2.2, 2), (7.0, 1.3, .75, 2.2, 2), (5.0, 1.2, 4.0, 5.4, 2)], tan, case=band, wide=.12) + lit(B, [(2.4, 1.5, .75, 2.2, 2), (5.2, 2.2, .1, 2.2, 3), (5.0, 1.2, 4.0, 5.4, 2)], tan, case=band, wide=.12) + lit(back(4.1, 13.5), [(2.0, 1.3, .75, 2.2, 2)], tan, case=band, wide=.12) + foot((F,), .25, "#6a5a58")
    b += tree(13.8, -6.4, 2.8, .4, 3.6, ("#9ab04a", "#a8bc58", "#8ca040")) + tree(-1.6, -12.0, 2.4, .8, 3.8, ("#8aa048", "#98ae54", "#7d9440"))
    put("978800804", "Bordowy dom z czarnym dachem, ul. Sitowia", "a long house under black tiles: a dark maroon bay with two cream-framed windows under its own hipped roof stands before beige walls, the main roof ends in lower verges at both sides and a yellow brick chimney rises from its slope. It stands in an open lawn. Street View of May 2013 is the last there is; the survey of 2025 agrees. The sides and the garden wing behind are guessed.",
        [22.9203578, 53.8646112], 14.0, 16.1, colors(beige, black, tan, "#6a5a58", chimney=brick), b, cap=[1, 13, 5, 12], seen="the front")


def jagodowa(street):
    """The block barn on Jagodowa and the red house on the lake shore at Sajenek."""
    put = writer(street, "ulica Jagodowa", "2012-07")
    block, joint, tin, rust, log_ = "#cfccc4", "#b0ada5", "#9aa2a4", "#6a4438", ("#b08a62", "#9d7850", "#c29c74")
    F, L, R, B = wall(8.9), left(14.9), side(8.9, 14.9), back(8.9, 14.9)
    b = pent(0, 8.9, 0, 14.9, 4.25, 5.45, block, tin, "#8a9294", axis="t", over=(.2, .25), step=.5, thick=.12) + blockwork(F, 0, 8.9, .1, 4.25, joint, .25, .5, .015) + blockwork(L, 0, 14.9, .1, 4.2, joint, .25, .5, .015)
    b += [face(F, [(0, 4.25), (8.9, 4.25), (8.9, 5.4)], "#d5d2ca", out=.012), on(F, 1.35, 2.35, 2.7, 3.5, "#b9b4a8", out=.035), on(F, 1.42, 2.28, 2.75, 3.45, "#c9c5ba", out=.05), on(F, 1.25, 2.45, 3.5, 3.62, "#a59f94", out=.06)]
    b += [on(L, .6, 5.4, .05, 2.3, "#4f3830", out=.05), on(L, 2.95, 3.05, .05, 2.3, "#3f2c26", out=.065), on(L, 10.1, 12.1, .9, 2.95, rust, out=.05), on(L, 11.06, 11.14, .9, 2.95, "#553429", out=.065), on(L, 4.6, 5.5, 2.5, 3.6, rust, out=.05)] + lit(L, [(7.0, .8, 2.6, 3.0, 1)], "#8a857a")
    b += slope(.4, 6.2, -2.0, 0, 1.55, 2.6, tin, "#8a9294", over=(0, 0), step=.4) + [on(((.5, 0), (.5, -1.9)), 0, 1.9, .05, 1.6, "#a3a9aa", out=.03)] + [slab(t, t + .13, -1.9, -1.77, 0, 1.6, "#6a4a3a") for t in (.5, 3.2, 5.9)] + [slab(1.6 + .42 * k, 1.98 + .42 * k, -1.2, -.2, .02 + .3 * j, .3 + .3 * j, log_[(k + j) % 3]) for k in range(10) for j in range(4)]
    b += [q for k in range(5) for q in clump(-1.4 + .75 * k * .6, -3.0 - .2 * k, 1.1, .7 + .15 * (k % 2), "#b08a62", "#c29c74")] + slope(-1.6, -.05, .6, 2.4, 1.6, 2.2, tin, axis="t", over=(0, 0))
    b += lit(R, [(3.4, .9, 3.0, 3.7, 2), (9.0, .9, 3.0, 3.7, 2)], WHITE) + leaf(R, 6.2, 1.0, .05, 2.1, rust) + lit(B, [(2.6, .9, 2.6, 3.3, 2), (6.2, .9, 2.6, 3.3, 2)], WHITE) + clump(7.2, -1.6, 2.4, 2.2, "#5d7a3c", "#6d8a48") + clump(-2.4, 6.4, 2.6, 2.4, "#5d7a3c", "#6d8a48")
    b += lane((-7.6, -12.6), (10.8, -15.0), "iron", "#2f2c2c", None, None, 1.15, 2.6)
    put("198905432", "Stodoła z białych bloczków, ul. Jagodowa 29", "a big barn of bare white blocks under a single slope of ribbed sheet that climbs to the right: a wide dark gate, a tall brown one and a loft hatch in the long side, a walled-up window in the gable and a lean-to of sheet full of split firewood before it. Street View knows it from July 2012 only; the survey of 2025 finds the same roof. The far sides are guessed.",
        [22.9586729, 53.8523578], 8.9, 14.9, colors(block, tin, WHITE, "#b0ada5", door=rust), b, cap=[1, 8, 2, 13], seen="the front and the left side")

    put = writer(street, "Sajenek", "2013-05")
    red, tones, tile, rib, dark, pale = "#7a2c26", ("#7d2e28", "#732923", "#87342d"), "#5f5750", "#524a44", "#3a302c", "#b9c2c2"
    F, L, R, B = wall(8.3), left(10.9), side(8.3, 10.9), back(8.3, 10.9)
    b = [body([(0, LOW), (8.3, LOW), (8.3, 2.35), (6.2, 4.3), (2.1, 4.3), (0, 2.35)], 0, 9.6, red), across(0, 8.3, [(4.3, LOW), (8.6, LOW), (8.6, 4.4), (6.45, 5.55), (4.3, 4.4)], red)]
    b += slope(-.5, 4.15, 2.1, 9.9, 1.95, 6.2, tile, rib, axis="t", over=(0, 0), step=.35, thick=.12) + slope(4.15, 8.8, 2.1, 9.9, 6.2, 1.95, tile, rib, axis="t", over=(0, 0), step=.35, thick=.12) + slope(-.5, 2.05, -.5, 2.1, 1.95, 4.28, tile, rib, axis="t", over=(0, 0), step=.35, thick=.12) + slope(6.25, 8.8, -.5, 2.1, 4.28, 1.95, tile, rib, axis="t", over=(0, 0), step=.35, thick=.12)
    b += [tent([(1.95, -.55), (6.35, -.55), (6.35, 2.6), (1.95, 2.6)], [(4.15, 2.1), (4.15, 2.6)], 4.35, 6.25, tile, under=dark)] + slope(-.45, 8.75, 3.9, 6.45, 4.2, 5.75, tile, rib, over=(0, 0), step=.35, thick=.12) + slope(-.45, 8.75, 6.45, 9.0, 5.75, 4.2, tile, rib, over=(0, 0), step=.35, thick=.12)
    b += levels(F, 0, 8.3, .1, 2.5, tones, wide=.2) + [on(F, .02 + (y - 2.34) * 1.1, 8.28 - (y - 2.34) * 1.1, y, y + .19, tones[k % 3], out=.03 + .006 * (k % 2)) for k, y in enumerate((2.5, 2.7, 2.9, 3.1, 3.3, 3.5, 3.7, 3.9, 4.1, 4.3))] + [on(L, 1.3, 10.9, 0, 2.45, "#a3adad", out=.02)] + levels(L, 1.3, 10.8, .1, 2.4, ("#a9b4b4", pale, "#b0babb"), wide=.2, out=.04) + levels(R, .1, 9.6, .1, 2.4, tones, wide=.2)
    b += lit(F, [(4.3, 1.75, 2.75, 3.95, 3)], dark, out=.06) + [tent([(1.0, -2.2), (6.0, -2.2), (6.0, .1), (1.0, .1)], [(3.4, -.4), (3.6, .1)], 2.15, 2.75, "#6d6d70", under=dark)] + [slab(t, t + .15, -2.0, -1.85, 0, 2.15, dark) for t in (1.2, 5.65)] + leaf(F, 3.5, 1.0, .1, 2.0, dark, "#8a5a48") + lit(F, [(1.4, 1.0, .9, 2.0, 2), (6.9, 1.0, .9, 2.0, 2)], dark, out=.06)
    b += lit(L, [(3.0, 1.0, 1.0, 2.1, 2), (8.0, 1.0, 1.0, 2.1, 2), (4.45, 1.4, 3.1, 4.4, 2)], WHITE, out=.06) + lit(R, [(2.6, 1.0, 1.0, 2.1, 2), (6.45, 1.4, 3.1, 4.4, 2), (8.0, 1.0, 1.0, 2.1, 2)], dark, out=.06) + lit(back(8.3, 9.6), [(4.15, 2.6, .1, 2.2, 3), (4.15, 1.6, 2.9, 4.1, 2)], dark, out=.06) + [slab(.2, 8.2, 9.6, 10.9, 0, .25, "#8a7060")] + slope(1.0, 1.5, 1.2, 2.0, 3.45, 3.92, "#c4cdd0", axis="t", over=(0, 0), thick=.18) + [slab(8.3, 8.42, -.45, -.33, .1, 2.0, dark), slab(-.4, -.28, -.45, -.33, .1, 2.0, pale)]
    put("896785824", "Czerwony dom nad jeziorem, Sajenek 7", "a small house of red level boards that stands below the lane with the lake behind it: a gable clipped by a hip, a dark window of three lights under it, a hipped porch roof before the door and a cross gable on either side; its left wall is clad in pale boards. May 2013 is the only date. Only the part above the lane can be seen: the ground floor, the lake side and the right side are guessed.",
        [23.1006157, 53.8388378], 8.3, 10.9, colors(red, tile, dark, "#8a857c", door=dark), b, cap=[1.5, 6.8, 2, 8], seen="the upper front, the roof and the left side")


def nowomiejska(street):
    """Four yard buildings on both sides of Nowomiejska."""
    put = writer(street, "ulica Nowomiejska", "2024-08")
    grey, side_, shingle, dark, trim = "#a9a49c", "#d5cfc4", "#8f6f52", "#4a4a4c", "#cfcdc6"
    F, L, G, R, B, K = wall(8.0), left(15.5), wall(7.4, .7, 8.0), side(15.4, 21.4), back(15.0, 21.4, 8.1), back(8.1, 15.5)
    b = [across(0, 8.2, [(0, LOW), (15.5, LOW), (15.5, 3.7), (6.2, 4.95), (0, 3.95)], side_), across(8.0, 15.4, [(.7, LOW), (9.0, LOW), (9.0, 4.2), (.7, 2.75)], grey), body([(8.1, LOW), (15.1, LOW), (15.1, 3.75), (8.1, 5.0)], 8.0, 21.4, "#c4bfb4")]
    b += slope(-.35, 8.3, -.9, 6.2, 3.85, 5.0, shingle, over=(0, 0), thick=.14) + slope(-.35, 8.3, 6.2, 15.9, 5.0, 3.65, shingle, over=(0, 0), thick=.14) + slope(8.3, 15.7, -.4, 8.0, 2.62, 4.05, shingle, over=(0, 0), thick=.14) + slope(8.0, 15.4, 8.0, 21.7, 5.05, 3.7, shingle, axis="t", over=(0, 0), thick=.14) + slope(-.4, -.32, -.95, 6.2, 3.66, 4.84, trim, over=(0, 0), thick=.32) + slope(-.4, -.32, 6.2, 15.95, 4.84, 3.5, trim, over=(0, 0), thick=.32)
    b += [on(F, 0, 8.0, 0, 3.85, grey, out=.02)] + [on(F, a, z, .1, 2.75, "#3a3e42", out=.04) for a, z in ((1.2, 3.8), (4.8, 7.3))] + [on(F, a, a + w, .15, 2.0, "#6a7478", out=.055) for a, w in ((1.25, .55), (1.88, .55), (2.55, .55), (3.18, .55), (4.85, .55), (5.45, .55), (6.05, .55), (6.65, .55))] + [on(F, a, z, 2.02, 2.1, trim, out=.06) for a, z in ((1.2, 3.8), (4.8, 7.3))] + [slab(t, t + .09, -.75, 0, 3.35, 3.44, dark) for t in (1.6, 2.9, 4.2, 5.5, 6.8)]
    b += lit(L, [(15.5 - d, w, y0, y1, 1) for d, w, y0, y1 in ((6.5, .95, 2.75, 3.95), (8.4, .95, 2.75, 3.9), (6.5, .95, .9, 2.1), (8.4, .95, .9, 2.1), (11.2, .7, 1.0, 1.9), (13.4, .7, 1.0, 1.9))], dark) + pipes([(-.06, -.06)], 3.8, dark) + stack(3.4, 7.2, 4.8, 5.7, "#b9bcbc", .35, .35)
    b += lit(G, [(1.8, 1.6, .8, 2.0, 2), (5.4, 1.6, .8, 2.0, 2)], dark) + lit(R, [(3.4, 1.4, .9, 2.0, 2), (12.0, 1.4, 1.2, 2.4, 2), (17.0, 1.4, 1.2, 2.4, 2)], dark) + lit(B, [(2.0, 1.3, 1.2, 2.4, 2), (5.0, 1.3, 1.2, 2.4, 2)], dark) + lit(K, [(4.0, 1.6, .9, 2.2, 2)], dark)
    b += [q for k in range(6) for q in clump(2.6 + 1.0 * k, -3.6, 1.2, 1.3 + .2 * (k % 2), "#b9a878", "#cbbb90")]
    put("439609703", "Warsztat z szerokim szczytem, ul. Nowomiejska 86", "a low workshop behind a garden: a broad side gable of pale render with slim windows on two floors, a front of grey render with two wide groups of dark-framed panes under a deep eave on iron brackets, brown shingles on the flat slopes, pampas grass before it. The lower right part and the rear wing hide behind the neighbour and are guessed after the survey.",
        [22.9712955, 53.8494538], 15.9, 21.5, colors(side_, shingle, dark, "#9f9a90", chimney="#b9bcbc"), b, cap=[1, 7, 2, 14], seen="the left gable and the front")

    tin, rib, wood, clay, dark = "#c4c6bf", "#a89a8c", ("#6f5a4c", "#7d6758", "#61504a"), "#a08a70", "#3e3733"
    F, L, R, B = wall(7.2), left(13.0), side(7.2, 13.0), back(7.2, 13.0)
    b = [across(0, 7.2, [(3.0, LOW), (10.6, LOW), (10.6, 3.25), (3.0, 2.65)], "#6a574b"), across(0, 7.2, [(10.6, LOW), (13.0, LOW), (13.0, 3.4), (10.6, 3.2)], clay)] + slope(-.25, 7.4, -.3, 13.2, 2.38, 3.5, tin, rib, over=(0, 0), step=.35)
    b += [slab(t, t + .16, .05, .21, 0, 2.38, "#6a574b") for t in (.05, 2.2, 4.6, 7.0)] + planks(L, 7.6, 10.0, .05, (2.7, 2.6), wood, ragged=.1) + [on(L, 10.0, 13.0, .9, 2.3, "#6f5a4c", out=.02)] + [on(L, 2.4 + .5 * k, 2.86 + .5 * k, .05, 3.1 - .03 * k, ("#a9b0b0", "#98a0a2", "#b4b9b6")[k % 3], out=.05) for k in range(10)] + joints(L, 0, 2.4, [.35 + .28 * k for k in range(10)], "#8c775f", .02, .03)
    b += planks(wall(7.2, 3.0), 0, 7.2, .05, 2.5, wood) + planks(R, 3.0, 10.6, .05, (2.6, 3.1), wood) + [on(B, 2.6, 3.8, .1, 2.0, dark, out=.04)] + stack(3.0, 11.4, 3.0, 3.95, "#7a5a4a", .7, .4, pattern="brick") + [slab(1.2, 2.6, .8, 1.6, .6, .68, "#d9dcd9"), slab(4.8, 6.4, 1.0, 1.8, 0, .9, "#8a857c")] + [face(((-.9, 8.0), (-.9, 5.6)), [(0, .05), (.6, .0), (1.6, 1.5), (1.0, 1.7)], "#a9a196", out=.05)]
    b += clump(-2.6, 12.0, 2.0, 1.4, "#6d8a3c", "#7d9a48")
    put("gugik-761010-672361", "Szopa z łat, ul. Nowomiejska 100", "a shed patched together over the years: posts and a dark plank wall under a long slope of pale rusty sheet, its left side made of boards, upright strips of zinc and at the far end a wall of bare clay-coloured blocks, with old doors leaning against it. The right side and the back are guessed.",
        [22.9698341, 53.8501631], 7.2, 13.0, colors("#6a574b", tin, dark, "#8a7a6c", chimney="#7a5a4a"), b, cap=[1, 6, 4, 12], seen="the front and the left side")

    umber, sheet, rib, door, dark = "#8f8078", "#a06a58", "#8c5a4a", "#6a4434", "#4a3a34"
    F, L, R, B, K = wall(16.4, .4), left(16.4), ((16.5, 0), (16.5, 4.0)), back(5.9, 16.4), back(15.1, 7.9, 5.8)
    b = [across(0, 16.4, [(.4, LOW), (4.0, LOW), (4.0, 4.55), (.4, 3.55)], umber), across(0, 15.0, [(4.0, LOW), (7.9, LOW), (7.9, 2.75), (4.0, 4.55)], umber), body([(0, LOW), (5.8, LOW), (5.8, 3.6), (0, 4.65)], 4.0, 16.4, "#c4bcb0")]
    b += slope(-.25, 16.6, 0, 4.1, 3.45, 4.7, sheet, rib, over=(0, 0), step=.35) + slope(5.6, 15.2, 4.1, 8.2, 4.7, 2.7, sheet, rib, over=(0, 0), step=.35) + slope(-.25, 6.0, 4.1, 16.6, 4.75, 3.6, sheet, rib, axis="t", over=(0, 0), step=.35)
    b += leaf(F, 7.1, .95, .2, 2.3, door, dark) + lit(F, [(8.65, .75, 1.65, 2.15, 2)], dark) + [on(F, 8.0, 9.4, .3, 1.35, "#a3978f", out=.03)] + lit(F, [(2.4, 1.3, 1.1, 2.3, 2), (12.6, 1.3, 1.1, 2.3, 2), (15.0, .9, 1.1, 2.3, 1)], WHITE) + stack(8.8, 3.6, 4.2, 5.6, "#8a5a48", .7, .5, pattern="brick") + pipes([(6.3, .3)], 3.5, dark)
    b += lit(L, [(3.0, 1.2, 1.4, 2.6, 2), (8.0, 1.2, 1.4, 2.6, 2), (13.0, 1.2, 1.4, 2.6, 2)], WHITE) + lit(R, [(1.9, 1.1, 1.1, 2.3, 2)], WHITE) + lit(B, [(2.9, 1.3, 1.4, 2.6, 2)], WHITE) + lit(K, [(2.4, 1.2, 1.1, 2.2, 2), (6.8, 1.2, 1.1, 2.2, 2)], WHITE)
    b += [slab(9.9, 13.2, -1.6, .4, 2.5, 2.62, "#7a5a50"), slab(10.0, 10.14, -1.5, -1.36, 0, 2.5, dark), slab(13.0, 13.14, -1.5, -1.36, 0, 2.5, dark)] + thujas((4.6, -2.8), (12.4, -4.2), 9, .9, 1.5) + lane((4.4, -4.0), (12.8, -5.6), "iron", "#3f7a5c", None, ("#b0aaa0", .15), 1.2, 2.6)
    put("439610435", "Podwórzowy budynek w głębi, ul. Nowomiejska 77", "a yard building of dull brown render at the end of a drive, behind a hedge of young thujas: a plank door, one small barred window, a brick chimney and a reddish sheet roof. Between two houses the street sees only the middle of its front; the rest of it, the wing behind and the other sides are guessed after the survey.",
        [22.9709780, 53.8496211], 16.6, 16.4, colors(umber, sheet, WHITE, "#7d7068", door=door, chimney="#8a5a48"), b, cap=[1, 5, 5, 15], seen="the middle of the front")

    put = writer(street, "ulica Nowomiejska and ulica Wiejska", "2024-09")
    pale, sheet, rib, dark, timber = "#c4c4c2", "#6a5048", "#5a433c", "#38322e", "#6d5a4c"
    G, L, R, B = wall(5.0, 0, 2.5), ((2.4, 17.2), (2.4, 0)), side(7.5, 20.4), back(7.5, 20.4, 2.2)
    b = [body([(2.5, LOW), (7.5, LOW), (7.5, 2.35), (4.9, 4.65), (2.5, 2.35)], 0, 17.2, pale), body([(0, LOW), (2.5, LOW), (2.5, 2.1), (0, 1.25)], 10.3, 17.2, "#a59f94"), slab(2.2, 7.5, 17.2, 20.4, LOW, 1.95, "#a59f94"), slab(2.1, 7.6, 17.2, 20.5, 1.95, 2.05, "#7d7672")]
    b += slope(2.1, 4.9, -.15, 17.3, 2.0, 4.72, sheet, rib, axis="t", over=(0, 0), step=.4) + slope(4.9, 7.9, -.15, 17.3, 4.72, 2.02, sheet, rib, axis="t", over=(0, 0), step=.4) + slope(-.2, 2.5, 10.2, 17.3, 1.2, 2.15, "#8a8580", axis="t", over=(0, 0))
    b += [on(L, a, z, .05, 2.0, dark, out=.02) for a, z in ((7.4, 11.0), (11.6, 15.2))] + [on(L, a, a + .16, .05, 2.05, timber, out=.05) for a in (7.2, 11.2, 15.3)] + [on(L, 7.2, 15.5, 2.0, 2.15, timber, out=.05)] + stack(4.9, 9.4, 4.4, 5.3, "#6a5a54", .45, .45)
    b += lit(R, [(4.0, 1.0, 1.1, 2.0, 2), (9.0, 1.0, 1.1, 2.0, 2)], WHITE) + leaf(R, 12.6, 1.0, .05, 2.0, "#5a4038") + slope(7.5, 9.6, 5.0, 10.4, 2.1, 1.5, "#dfe3e2", "#c9cecd", axis="t", over=(0, 0), step=.6) + [slab(9.35, 9.45, d, d + .1, 0, 1.5, timber) for d in (5.2, 10.1)] + [on(B, 2.0, 3.0, .05, 1.8, dark, out=.03)]
    b += tree(-1.8, 7.0, 4.4, 1.0, 4.2, ("#7d9440", "#8fa04a", "#6d8438")) + clump(-1.6, 1.6, 3.0, 1.0, "#6d8a3c", "#7d9a48")
    put("439609611", "Szopa z szarym szczytem, ul. Nowomiejska", "a long shed under a steep brown sheet roof in the open ground between Nowomiejska and Wiejska: its near gable is plain grey render without an opening, as three pictures show, and the long side opens in two dark bays between timber posts. A pale lean-to roof stands at the other side. The far end is guessed.",
        [22.9701209, 53.8499392], 7.5, 20.4, colors(pale, sheet, WHITE, "#a59f94", chimney="#6a5a54"), b, cap=[3, 7, 1, 16], seen="the near gable and the long side towards Nowomiejska")


def ramotowskiego(street):
    """The house behind a garage on Nadbrzeżna, the lime green house and a shelter on Ramotowskiego."""
    put = writer(street, "ulica Nadbrzeżna", "2024-08")
    brown, tones, sheet, rib, white = "#7a4238", ("#7f463b", "#744035", "#874c40"), "#a9b4bc", "#98a4ac", "#e6e4dd"
    F, M, D_, L, R, B, P = wall(3.7), wall(8.0, 2.2, 3.7), wall(3.9, 2.0, 3.7), left(8.3), ((11.7, 2.2), (11.7, 8.3)), back(11.7, 8.3), wall(3.3, .7, 6.2)
    b = [across(0, 11.7, [(2.2, LOW), (8.3, LOW), (8.3, 3.55), (5.0, 6.35), (2.2, 3.7)], brown), slab(0, 3.7, 0, 2.3, LOW, 3.7, "#a39e94"), slab(3.7, 7.6, 2.0, 5.0, 3.0, 5.85, brown), slab(6.2, 9.5, .7, 2.3, LOW, 2.95, brown)]
    b += slope(-.3, 3.66, -.35, 5.0, 3.65, 6.42, sheet, rib, over=(0, 0), step=.5) + slope(3.76, 12.0, 1.8, 5.0, 3.4, 6.42, sheet, rib, over=(0, 0), step=.5) + slope(-.3, 12.0, 5.0, 8.7, 6.42, 3.25, sheet, rib, over=(0, 0), step=.5) + slope(3.5, 7.8, 1.6, 4.9, 5.85, 6.5, "#c4ccd0", rib, over=(0, 0), step=.5) + slope(6.0, 9.7, .35, 2.3, 2.95, 3.35, sheet, rib, over=(0, 0), step=.5)
    b += levels(D_, 0, 3.9, 3.8, 5.8, tones, wide=.2) + levels(M, 0, 8.0, .4, 3.35, tones, wide=.2) + levels(P, 0, 3.3, .4, 2.9, tones, wide=.2) + levels(R, 0, 6.1, .4, 3.4, tones, wide=.2)
    b += lit(D_, [(2.5, 1.7, 4.25, 5.35, 3)], white, out=.06) + lit(M, [(1.6, 1.15, 1.3, 2.55, 2), (6.8, 1.0, 1.3, 2.4, 2)], white, out=.06) + lit(P, [(1.2, 1.3, 1.2, 2.4, 2)], white, out=.06) + leaf(P, 2.7, .85, .35, 2.4, "#5a342c") + grid(((7.7, 1.9), (11.7, 1.9)), 0, 4.0, 3.55, .85, "iron", "#8a6a60")
    b += lit(F, [(1.8, 1.3, 1.2, 2.4, 2)], white) + lit(L, [(2.2, 1.2, 1.2, 2.4, 2), (5.6, 1.2, 1.2, 2.4, 2)], white) + lit(R, [(2.8, 1.2, 1.2, 2.4, 2), (3.0, 1.1, 3.9, 5.0, 2)], white, out=.06) + windows(B, 4, 11.7, 1.2, 1.2, 2.4, white) + stack(7.4, 5.2, 6.1, 7.3, "#c0a058", .9, .55, cap="#8a7a50", pattern="brick")
    b += clump(8.2, -3.0, 2.8, 2.9, "#5d7a3c", "#7a8a48") + [slab(8.6, 13.8, -1.6, -.9, 0, 1.1, "#4a6a34")] + tree(13.4, -4.6, 3.6, .8, 5.6)
    put("440236265", "Brązowy dom z dobudowanym piętrem, ul. Nadbrzeżna", "a house clad in red-brown boards behind a garage of grey blocks: a boxed-out upper floor with a window of three lights under its own flat slope of pale sheet, a railing beside it, white windows below, a yellow brick chimney. The left wing hides behind the garage and is guessed, as are the back and the sides.",
        [22.9754619, 53.8518535], 11.7, 8.3, colors(brown, sheet, white, "#8f8a82", chimney="#c0a058"), b, cap=[1, 10.7, 3.2, 7.4], seen="the middle and the right part of the front")

    put = writer(street, "ulica Ramotowskiego „Wawra”", "2024-09")
    lime, tile, rib, brown, brick, trim = "#b9c04c", "#6a4640", "#5c3a36", "#4a3230", "#7a4238", "#54382f"
    F, G, R, L, B, V = wall(6.2, 4.7), wall(2.9, 2.6, 6.6), ((9.5, 2.6), (9.5, 8.0)), left(8.0), back(9.5, 8.0), wall(3.4, 4.7, 3.2)
    b = [body([(0, LOW), (6.2, LOW), (6.2, 5.0), (3.15, 8.35), (0, 5.0)], 4.7, 8.0, lime), across(6.2, 9.5, [(4.7, LOW), (8.0, LOW), (8.0, 5.7), (6.9, 6.45), (4.7, 4.4)], lime), across(6.6, 9.5, [(2.6, LOW), (4.8, LOW), (4.8, 4.35), (2.6, 2.75)], lime)]
    b += slope(-.7, 3.15, 4.1, 8.5, 4.3, 8.45, tile, rib, axis="t", over=(0, 0), step=.35, thick=.13) + slope(3.15, 7.0, 4.1, 8.5, 8.45, 4.3, tile, rib, axis="t", over=(0, 0), step=.35, thick=.13) + slope(6.4, 9.9, 4.6, 6.9, 4.42, 6.5, tile, rib, over=(0, 0), step=.35, thick=.13) + slope(6.4, 9.9, 6.9, 8.5, 6.5, 5.4, tile, rib, over=(0, 0), step=.35, thick=.13) + slope(3.1, 9.9, 2.1, 4.7, 2.62, 4.5, tile, rib, over=(0, 0), step=.35, thick=.13)
    b += slope(-.75, 3.15, 4.02, 4.1, 4.1, 8.28, trim, axis="t", over=(0, 0), thick=.32) + slope(3.15, 7.05, 4.02, 4.1, 8.28, 4.1, trim, axis="t", over=(0, 0), thick=.32) + [slab(3.08, 3.22, 4.03, 4.15, 6.9, 8.3, trim), face(wall(6.3, 4.15), [(2.2, 7.25), (4.1, 7.25), (4.1, 7.37), (2.2, 7.37)], trim, out=.05)] + [slab(3.1, 9.9, 2.0, 2.12, 2.5, 2.66, trim)]
    b += lit(F, [(2.25, 1.75, 4.1, 5.45, 2), (2.25, 1.75, 1.5, 2.65, 2), (5.15, .7, 4.65, 5.4, 1)], brown, sill=trim) + garage(G, 1.65, 2.7, 2.05, "#4f3630", "#402b27") + [on(V, 0, 3.4, 0, 2.9, brick, out=.03, pattern="brick"), on(((6.6, 4.7), (6.6, 2.6)), 0, 2.1, 0, 2.9, brick, out=.02, pattern="brick"), slab(3.2, 3.42, 2.6, 2.82, 0, 2.7, brick), slab(4.0, 6.6, 2.62, 2.74, 0, .8, brick)] + leaf(V, 1.2, 1.0, .15, 2.35, "#5a3a30", brown, ((.2, .8, .4, .9),)) + lit(V, [(2.5, .8, 1.0, 2.3, 1)], brown)
    b += [q for t in (7.5, 8.75) for q in slope(t - .5, t + .5, 3.7, 4.4, 4.0, 4.5, "#d9dcda", over=(0, 0), thick=.05) + slope(t - .4, t + .4, 3.8, 4.32, 4.13, 4.5, "#5a6a72", over=(0, 0), thick=.06)] + stack(3.15, 6.7, 8.0, 9.2, "#6a4a44", .4, .5) + stack(6.0, 7.2, 5.4, 7.4, "#8a4a40", .6, .5, pattern="brick")
    b += slope(9.9, 12.2, 2.4, 7.4, 2.75, 2.4, tile, rib, axis="t", over=(0, 0), step=.4) + [slab(12.0, 12.12, d, d + .12, 0, 2.4, brown) for d in (2.5, 4.9, 7.2)] + [slab(9.9, 12.1, 2.4, 2.5, 2.25, 2.4, brown)] + lit(L, [(1.6, 1.0, 1.4, 2.6, 2)], brown) + lit(R, [(3.4, 1.0, 3.6, 4.6, 2)], brown) + lit(B, [(1.8, 1.4, 1.2, 2.5, 2), (6.2, 1.8, .1, 2.4, 2), (6.35, 1.4, 5.0, 6.4, 2)], brown)
    b += lane((1.4, -14.0), (12.0, -14.0), "iron", "#2f2b2b", "#7a4a42", ("#8a7a72", .2), 1.25, 3.5, wide=.35) + [q for k in range(7) for q in cypress(-3.0, -8.5 + 1.6 * k, 1.5, 3.6, ("#3f5a34", "#4a673c", "#5a4a48"))] + clump(-.4, 1.4, 1.5, 1.6, "#5d7a3c", "#6d8a48") + spruce(13.6, -7.0, 4.2, 6.6, "#8fa6a0")
    put("439564860", "Limonkowy dom ze szczytem i garażem, ul. Ramotowskiego 38", "a lime green house under red-brown tiles: a tall gable with a little cross of beams at its peak, roof windows over a lower wing whose slope runs down over a porch lined with dark brick and over a brown garage door, a small carport on posts at the side. Thujas and a tall blue spruce, black iron between brick piers. The back and the sides are guessed.",
        [22.9947859, 53.8367490], 9.5, 8.0, colors(lime, tile, brown, "#9aa040", chimney="#8a4a40"), b, cap=[1, 8.5, 5, 7.6], seen="the front")

    tile, rib, post, dark = "#8f5c44", "#7d4f3a", "#4a3a32", "#3a322e"
    b = [slab(t, t + .16, d, d + .16, 0, 2.55 + (.55 if t < 1 else 0), post) for t in (.1, 2.9, 5.6) for d in (.15, 3.2, 6.3, 9.25)] + [slab(0, 5.9, .1, .26, 2.35, 2.55, post), slab(5.6, 5.76, .1, 9.5, 2.35, 2.55, post), slab(0, 5.9, 9.3, 9.46, 2.35, 2.55, post), slab(.0, .1, .4, 9.2, 0, 2.6, "#d9d6cd")]
    b += [tent([(-.2, -.45), (6.4, -.45), (6.4, 10.05), (-.2, 10.05)], [(.35, 2.7), (.35, 7.2)], 2.5, 4.3, tile, under=dark)] + [slab(0, .5, 2.8, 7.1, 4.25, 4.35, dark)] + thujas((2.6, -1.4), (6.8, -.6), 5, .9, 2.2) + clump(1.4, -1.8, 1.8, 2.0, "#8a9a48", "#9aa84f") + [slab(1.2, 4.8, 7.8, 8.8, 0, 1.5, "#6a564a")]
    put("gugik-762699-671103", "Wiata pod dachówką, ul. Ramotowskiego 27", "an open shelter leaning on the side of a white house: brown tiled slopes hipped at both ends on dark posts, a row of young thujas before it. What stands under its roof and its far end are guessed.",
        [22.9942749, 53.8379462], 5.9, 9.6, colors("#d9d6cd", tile, dark, "#a59f94"), b, cap=[1, 5, 1, 9], seen="the end towards the street and the roof")


def glinki(street):
    """Three houses on Glinki and two on Raczkowska."""
    put = writer(street, "ulica Glinki", "2024-09")
    cream, red, rib, trim, stone, brick = "#ddd6c4", "#9a3440", "#872c38", "#7a2a34", "#9a8878", "#b98f54"
    F, L, R, B, N_ = wall(7.3, 0, 1.7), left(9.0), side(9.0, 9.0), back(9.0, 9.0), wall(1.7, 2.0)
    b = [across(1.7, 9.0, [(0, LOW), (9.0, LOW), (9.0, 4.3), (4.5, 8.3), (0, 4.3)], cream), across(0, 1.7, [(2.0, LOW), (9.0, LOW), (9.0, 4.3), (4.5, 8.3), (2.0, 6.0)], cream), across(0, 1.7, [(0, 2.75), (2.0, 2.75), (2.0, 6.05), (0, 4.3)], cream)]
    b += slope(-.45, 9.45, 1.4, 4.5, 5.63, 8.4, red, rib, over=(0, 0), step=.3, thick=.13) + slope(-.45, 3.95, -.75, 1.4, 3.7, 5.63, red, rib, over=(0, 0), step=.3, thick=.13) + slope(7.25, 9.45, -.75, 1.4, 3.7, 5.63, red, rib, over=(0, 0), step=.3, thick=.13) + slope(-.45, 9.45, 4.5, 9.75, 8.4, 3.7, red, rib, over=(0, 0), step=.3, thick=.13) + slope(-.52, -.45, -.8, 4.5, 3.5, 8.22, trim, over=(0, 0), thick=.3) + slope(-.52, -.45, 4.5, 9.8, 8.22, 3.5, trim, over=(0, 0), thick=.3)
    b += [body([(4.1, 3.6), (7.1, 3.6), (7.1, 5.4), (5.6, 7.0), (4.1, 5.4)], -.02, 3.6, cream), body([(3.4, 3.6), (6.6, 3.6), (6.6, 6.2), (5.0, 7.75), (3.4, 6.2)], 5.6, 9.02, cream)] + slope(3.65, 5.6, -.5, 3.4, 5.0, 7.15, red, rib, axis="t", over=(0, 0), step=.3) + slope(5.6, 7.55, -.5, 3.4, 7.15, 5.0, red, rib, axis="t", over=(0, 0), step=.3) + slope(2.9, 5.0, 5.0, 9.4, 5.85, 7.85, red, axis="t", over=(0, 0)) + slope(5.0, 7.1, 5.0, 9.4, 7.85, 5.85, red, axis="t", over=(0, 0))
    b += slope(3.6, 5.6, -.58, -.5, 4.8, 6.98, trim, axis="t", over=(0, 0), thick=.28) + slope(5.6, 7.6, -.58, -.5, 6.98, 4.8, trim, axis="t", over=(0, 0), thick=.28)
    b += lit(F, [(3.9, 1.3, 2.3, 4.6, 3)], WHITE) + [on(F, 3.2, 4.6, y, y + .04, WHITE, out=.09) for y in (2.9, 3.5, 4.1)] + lit(F, [(6.4, 1.5, .95, 2.3, 3), (1.65, .45, .85, 2.4, 1)], WHITE) + [on(F, 5.65, 7.15, 1.6, 1.64, WHITE, out=.09)] + pipes([(3.75, -.08)], 3.6, "#3a2c2c")
    b += [on(N_, 0, 1.7, 0, 2.75, stone, out=.03), on(((1.7, 2.0), (1.7, 0)), 0, 2.0, 0, 2.75, stone, out=.03), slab(.05, .5, .05, .5, 0, 2.75, "#5a4a48")] + [slab(.02, .53, .02, .53, y, y + .1, "#c9bcae") for y in (.7, 1.4, 2.1)] + blockwork(N_, 0, 1.7, .05, 2.7, "#7d6c5e", .14, .4, .045) + leaf(N_, 1.05, .95, .15, 2.35, "#4a3230", "#3a2826", ((.6, .8, .2, .9),))
    b += lit(L, [(4.65, 1.05, 3.6, 5.0, 2), (6.6, 1.05, 3.6, 5.0, 2), (4.75, .85, .85, 2.25, 2), (6.4, .8, .85, 2.25, 2)], WHITE) + lit(R, [(2.4, 1.1, .9, 2.3, 2), (6.0, 1.1, .9, 2.3, 2), (3.4, 1.0, 3.6, 5.0, 2), (5.4, 1.0, 3.6, 5.0, 2)], WHITE) + lit(B, [(1.6, 1.4, .9, 2.3, 2), (4.0, 2.0, .1, 2.3, 2), (7.2, 1.2, .9, 2.3, 2), (4.0, 1.2, 4.2, 5.7, 2)], WHITE)
    b += stack(2.5, 4.5, 7.9, 9.2, brick, .9, .6, cap="#a07a44", pattern="brick") + stack(7.3, 4.5, 7.9, 9.2, brick, 1.2, .6, cap="#a07a44", pattern="brick") + [slab(-2.7, -1.0, 6.0, 9.6, 0, 3.3, "#4a6a34")] + clump(-1.8, 7.6, 2.2, 3.8, "#4a6a34", "#557840") + cypress(11.6, .6, 1.2, 1.7)
    b += lane((-1.0, -8.0), (5.6, -8.0), "pales", "#c9c0b0", None, None, 1.35, 3.3) + lane((5.9, -8.0), (12.2, -8.0), "pales", "#c9c0b0", None, None, 1.35, 3.1) + [on(((-1.0, -8.0), (12.2, -8.0)), s, s + .1, 0, 1.75, "#2f2b2b", out=.08, near=-.08) for s in (0, 3.3, 6.6, 7.0, 10.1, 13.1)]
    put("440050008", "Dom z czerwonym dachem i wysokim oknem, ul. Glinki 31", "a cream house under a steep wine-red tiled roof: a gable flush with the front holds one tall barred window that reaches from the ground floor to the attic, the door hides in a recess lined with split stone behind a dark pillar with pale bands, two yellow brick chimneys. The fence of white pales between black posts loses its iron scrolls. The right side and the back are guessed.",
        [22.9545846, 53.8472359], 9.0, 9.0, colors(cream, red, WHITE, "#b9b2a0", door="#4a3230", chimney=brick), b, cap=[1, 8, 2, 7], seen="the front and the left side")

    white, joint, tin, rib, brown, grey = "#e2e1dc", "#c4c3bd", "#93a0a6", "#82909a", "#5a3f38", "#8f8d88"
    F, G, L, R, B = wall(3.1, 1.9), wall(4.4, 0, 3.1), ((0, 12.1), (0, 1.9)), side(7.5, 12.1), back(7.5, 12.1)
    b = [across(0, 7.5, [(1.9, LOW), (12.1, LOW), (12.1, 7.9), (7.0, 9.65), (1.9, 7.9)], white), slab(3.1, 7.5, 0, 2.0, LOW, 5.65, white), body([(0, 7.7), (3.1, 7.7), (1.5, 9.0)], 1.88, 5.0, white)]
    b += slope(-.25, 7.75, 1.7, 7.0, 7.85, 9.75, tin, rib, over=(0, 0), step=.5) + slope(-.25, 7.75, 7.0, 12.5, 9.75, 7.8, tin, rib, over=(0, 0), step=.5) + slope(-.3, 1.5, 1.45, 5.6, 7.7, 9.15, tin, rib, axis="t", over=(0, 0), step=.5) + slope(1.5, 3.4, 1.45, 5.6, 9.15, 7.6, tin, rib, axis="t", over=(0, 0), step=.5) + slope(3.0, 9.6, -.5, 1.9, 5.5, 6.75, tin, rib, over=(0, 0), step=.5)
    b += gable_bay(4.4, 6.4, 1.4, 5.2, 6.2, 7.8, 8.9, white, tin, rib, over=.25) + lit(wall(2.0, 1.4, 4.4), [(1.0, 1.1, 6.55, 7.55, 2)], brown) + blockwork(F, 0, 3.1, .1, 7.7, joint, .25, .5, .015) + blockwork(G, 0, 4.4, .1, 5.5, joint, .25, .5, .015) + blockwork(L, 0, 10.2, .1, 7.8, joint, .25, .5, .015)
    b += lit(F, [(1.5, 1.5, 6.0, 7.45, 2), (1.5, 1.55, 3.0, 4.4, 2)], brown, sill=brown) + [on(F, .4, 2.7, .05, 1.65, "#3a3432", out=.03), on(F, 1.35, 1.65, 8.05, 8.4, "#3a3432", out=.03), on(L, 0, 10.2, 1.95, 2.05, "#b5b4ae", out=.05)] + lit(G, [(1.6, .8, 3.35, 4.3, 1)], brown) + [face(G, [(.15, .1), (1.05, .1), (1.05, 1.35), (.85, 1.65), (.6, 1.75), (.35, 1.65), (.15, 1.35)], "#3a3432", out=.035)]
    b += stack(.35, 7.9, 9.0, 10.9, "#d2d0c8", .55, 1.0) + stack(4.9, 5.0, 8.8, 9.9, "#d2d0c8", .5, .7) + panels(.3, 3.3, 6.0, 7.0, 9.5, 10.4, 3)
    b += [slab(7.5, 9.6, .0, 3.4, 1.75, 1.95, grey), slab(9.3, 9.6, .0, .3, 0, 5.4, white), slab(7.5, 9.6, .0, .3, 4.75, 5.45, white), slab(9.3, 9.6, 3.1, 3.4, 0, 5.4, white)] + grid(((7.5, .05), (9.5, .05)), 0, 2.0, 1.95, .95, "pales", brown) + grid(((9.5, .05), (9.5, 3.3)), 0, 3.25, 1.95, .95, "pales", brown) + leaf(R, 1.4, 1.0, 1.95, 4.1, brown) + steps(7.6, 8.7, -2.6, 0, 1.9, 9, grey, bars=brown)
    b += lit(R, [(4.4, 1.2, 3.0, 4.4, 2), (8.8, 1.2, 3.0, 4.4, 2), (4.4, 1.2, 6.0, 7.4, 2), (8.8, 1.2, 6.0, 7.4, 2)], brown) + lit(B, [(1.8, 1.4, 6.0, 7.4, 2), (5.6, 1.4, 6.0, 7.4, 2), (1.8, 1.4, 3.0, 4.4, 2), (5.6, 1.4, 3.0, 4.4, 2)], brown) + pipes([(.08, 1.82)], 7.6, "#b9b8b2")
    b += clump(2.6, -1.8, 2.8, 1.3, "#c9a83c", "#6d8a3c") + clump(5.4, -2.2, 2.4, 1.4, "#c9a83c", "#5d7a3c") + clump(7.4, -4.2, 2.2, 1.2, "#8a6aa0", "#5d7a3c") + tree(15.0, 7.0, 6.0, 1.0, 9.0)
    put("440050071", "Dom z białych bloczków z wieżyczką szczytu, ul. Glinki 9", "a tall house of bare white blocks that was never rendered: a narrow gabled part over a garage, beside it a lower front under a sheet slope with a gabled dormer, a raised porch with arched openings at the right, solar tubes on the roof. Its long left wall, with a chimney running up it, has no window, as the picture shows. The back and the right side are guessed.",
        [22.9577571, 53.8490587], 7.5, 12.1, colors(white, tin, brown, "#c9c8c2", chimney="#d2d0c8"), b, cap=[1, 6.5, 3, 11], seen="the front and the left side")

    grey, quoin, rust, rib, pale = "#948d82", "#a39a8c", "#80584c", "#704b40", "#d5d3cb"
    F, W, L, R, B = wall(9.7, 0, 1.4), wall(3.1, .2, 11.1), ((1.4, 9.2), (1.4, 0)), ((14.2, .2), (14.2, 6.6)), back(10.6, 9.2, 1.4)
    b = [slab(1.4, 11.1, 0, 9.2, LOW, 7.75, grey), slab(11.1, 14.2, .2, 6.6, LOW, 7.2, grey), tent([(.9, -.5), (11.5, -.5), (11.5, 9.7), (.9, 9.7)], [(5.4, 4.6), (7.0, 4.6)], 7.6, 10.55, rust, under="#5a4a42")] + slope(11.1, 14.6, -.1, 6.9, 7.95, 7.15, rust, rib, axis="t", over=(0, 0), step=.5)
    b += [on(F, .02, .5, .3 + .5 * k, .72 + .5 * k, quoin, out=.05) for k in range(14)] + [on(F, 9.2, 9.68, .3 + .5 * k, .72 + .5 * k, quoin, out=.05) for k in range(14)]
    b += lit(F, [(7.0, 1.0, 5.15, 6.75, 2), (3.7, .8, 7.1, 7.45, 2), (8.3, .8, 7.1, 7.45, 2)], WHITE) + [on(F, 7.6, 8.0, 5.1, 6.8, "#b5aea2", out=.03)] + lit(W, [(.95, 1.1, 5.55, 6.2, 3), (1.6, 1.1, 2.2, 3.4, 2)], pale) + lit(F, [(2.6, 1.3, 2.0, 3.4, 2), (7.0, 1.0, 2.0, 3.4, 2)], WHITE)
    b += [q for y in (4.55, 1.75) for q in [slab(.3, 1.4, 4.4, 7.4, y - .15, y, "#8a857c"), *grid(((.35, 7.4), (.35, 4.4)), 0, 3.0, y, .95, "iron", "#8a9aa8"), *leaf(L, 3.0, .85, y, y + 2.1, pale, WHITE, ((.15, .85, .1, .92),)), *lit(L, [(4.1, 1.0, y + .8, y + 2.1, 2), (6.9, 1.2, y + .8, y + 2.1, 2)], WHITE)]]
    b += lit(R, [(2.4, 1.2, 5.2, 6.5, 2), (2.4, 1.2, 2.0, 3.4, 2)], WHITE) + lit(B, [(2.2, 1.3, 5.2, 6.6, 2), (6.4, 1.3, 5.2, 6.6, 2), (2.2, 1.3, 2.0, 3.4, 2), (6.4, 1.3, 2.0, 3.4, 2)], WHITE) + stack(5.7, 3.4, 9.6, 11.4, "#7a7168", .7, .7) + stack(6.8, 4.4, 10.3, 11.2, "#7a7168", .9, .5) + pipes([(1.32, -.08)], 7.5, "#b9b4a8") + dish(1.0, 4.2, 5.4, .3)
    b += [q for t, w, h in ((1.0, 3.4, 3.4), (4.4, 3.8, 2.8), (8.0, 3.6, 3.2), (11.6, 4.0, 4.4), (14.8, 3.6, 3.6)) for q in clump(t, -3.4, w, h, "#5d7a3c", "#6d8a48")] + tree(-3.0, -2.6, 4.4, .6, 4.6)
    put("439610485", "Szara kostka z balkonami, ul. Glinki 3", "a grey rendered cube with rough quoins at its corners under a rusty hipped roof, a lower wing at the right, two small balconies one over the other on the side towards the crossing. Bushes hide the ground floor, so its windows are guessed, as are the back and the wing's end.",
        [22.9585053, 53.8494741], 14.3, 9.2, colors(grey, rust, WHITE, "#7d766c", chimney="#7a7168"), b, cap=[2.5, 10, 1.5, 7.5], seen="the upper front and the left side")

    put = writer(street, "ulica Raczkowska", "2024-09")
    raw, slate, rib, dark, wood = "#b0aea6", "#4a525a", "#3f474e", "#363b40", "#9a6a42"
    F, W, R, L, B = wall(10.0, 0, 6.2), wall(6.2, 1.5), side(16.2, 10.9), ((0, 10.9), (0, 1.5)), back(16.2, 10.9)
    b = [body([(6.2, 2.4), (16.2, 2.4), (16.2, 3.6), (11.2, 8.25), (6.2, 3.6)], 0, 10.9, raw), body([(9.9, LOW), (16.2, LOW), (16.2, 2.5), (9.9, 2.5)], 0, 10.9, raw), slab(6.2, 9.9, 1.6, 10.9, LOW, 2.5, raw), across(0, 7.0, [(1.5, LOW), (10.9, LOW), (10.9, 3.35), (6.2, 7.2), (1.5, 3.35)], raw), slab(6.4, 6.8, .05, .45, 0, 2.5, raw), slab(8.2, 8.5, 0, 1.7, 0, 2.5, raw), slab(8.4, 10.0, 0, 1.7, LOW, 2.5, raw)]
    b += slope(5.5, 11.2, -.75, 11.4, 3.05, 8.4, slate, rib, axis="t", over=(0, 0), step=.35, thick=.14) + slope(11.2, 16.9, -.75, 11.4, 8.4, 3.05, slate, rib, axis="t", over=(0, 0), step=.35, thick=.14) + slope(-.6, 6.9, .7, 6.2, 2.75, 7.3, slate, rib, over=(0, 0), step=.35, thick=.14) + slope(-.6, 8.0, 6.2, 11.6, 7.3, 2.8, slate, rib, over=(0, 0), step=.35, thick=.14)
    b += slope(5.7, 11.2, -.7, 0, 3.05, 8.24, wood, axis="t", over=(0, 0), thick=.05) + slope(11.2, 16.7, -.7, 0, 8.24, 3.05, wood, axis="t", over=(0, 0), thick=.05) + slope(5.45, 11.2, -.83, -.75, 2.9, 8.24, dark, axis="t", over=(0, 0), thick=.3) + slope(11.2, 16.95, -.83, -.75, 8.24, 2.9, dark, axis="t", over=(0, 0), thick=.3)
    b += lit(F, [(4.1, 1.35, 3.1, 5.35, 2), (6.35, 1.4, 3.1, 5.35, 2)], dark) + lit(F, [(4.9, .8, .95, 2.25, 1), (7.9, 1.8, .95, 2.2, 2)], dark) + garage(W, 3.4, 3.3, 2.15, "#5d666e", "#4f575e", dark) + leaf(wall(1.5, 1.6, 6.8), .75, 1.0, .1, 2.2, dark, "#4a4f54")
    b += lit(R, [(5.3, 1.6, .75, 2.3, 2)], dark) + lit(L, [(4.7, 1.2, 4.2, 5.5, 2), (2.6, 1.2, 1.0, 2.2, 2), (7.0, 1.2, 1.0, 2.2, 2)], dark) + lit(B, [(3.4, 2.4, .1, 2.3, 3), (7.2, 1.4, .95, 2.3, 2), (5.0, 1.6, 3.2, 5.3, 2), (12.6, 1.4, .95, 2.3, 2)], dark) + stack(11.8, 7.4, 7.7, 8.9, "#3f454b", .7, .55)
    put("1223695581", "Dom w surowym tynku, ul. Raczkowska 29", "a new house still in bare cement render under graphite tiles, its eaves boarded in light wood: a broad gable with two tall windows, a deep corner entrance behind two square piers, a lower wing with a wide grey garage door. In September 2024 it stood in an unfenced meadow. The left end and the back are guessed.",
        [22.9492134, 53.8485990], 16.2, 10.9, colors(raw, slate, dark, "#a3a19a", door=dark, chimney="#3f454b"), b, cap=[2, 14.5, 3, 9.5], seen="the front and the right side")

    brick, joint, band, rust, rib, white, slat = "#a87762", "#8f5240", "#c9c5bc", "#8f6a5c", "#7d5a4e", "#dfe0da", "#6a4a3e"
    F, L, R, B = wall(10.4), left(9.55), side(10.4, 9.6), back(10.4, 9.6)
    b = [slab(0, 10.4, 0, 9.55, LOW, 8.1, brick), tent([(-.55, -.55), (10.95, -.55), (10.95, 10.1), (-.55, 10.1)], [(4.6, 4.6), (5.8, 4.6)], 7.95, 10.4, rust, under="#8a8078"), slab(-.55, 10.95, -.62, -.52, 7.86, 8.04, "#a9b0b0"), slab(-.62, -.52, -.55, 10.1, 7.86, 8.04, "#a9b0b0")]
    b += [on(q, 0, n, 0, 6.55, brick, out=.02, pattern="brick") for q, n in ((F, 10.4), (L, 9.55), (R, 9.6), (B, 10.4))] + [on(q, 0, n, 6.55, 7.95, band, out=.035) for q, n in ((F, 10.4), (L, 9.55), (R, 9.6), (B, 10.4))] + [x for q, n in ((F, 10.4), (L, 9.55)) for x in blockwork(q, 0, n, 6.6, 7.9, "#aaa69c", .25, .5, .045)]
    b += lit(F, [(2.65, 1.45, 4.7, 6.15, 2), (7.35, 1.45, 4.7, 6.15, 2), (2.45, 1.6, 1.65, 3.15, 2), (7.4, 1.45, 1.65, 3.15, 2)], white, sill="#b9b5ab") + leaf(F, 3.75, .85, 4.05, 6.15, white, None, ((.12, .88, .42, .94),)) + leaf(F, 6.2, .85, 4.05, 6.15, white, None, ((.12, .88, .42, .94),)) + leaf(F, 6.3, .85, 1.05, 3.15, white, None, ((.12, .88, .42, .94),)) + [on(F, 3.35, 4.3, 1.1, 3.15, "#b57a62", out=.04)]
    b += lit(F, [(2.9, .85, 6.95, 7.65, 1), (7.8, .85, 6.95, 7.65, 1), (1.2, .8, .15, .55, 2)], "#5a4a44", out=.05) + [slab(1.2, 10.6, -1.2, 0, 3.86, 4.02, "#8a8278")] + grid(((1.2, -1.15), (10.6, -1.15)), 0, 9.4, 4.02, .95, "pales", slat) + grid(((1.25, 0), (1.25, -1.15)), 0, 1.15, 4.02, .95, "pales", slat) + grid(((10.55, -1.15), (10.55, 0)), 0, 1.15, 4.02, .95, "pales", slat)
    b += [slab(4.2, 9.4, -1.4, 0, .88, 1.02, "#9a9184")] + [slab(t, t + .1, -1.35, -1.25, 0, .9, "#7a7168") for t in (4.3, 6.8, 9.2)] + [slab(4.2, 9.4, -1.38, -1.32, y, y + .06, "#7a7168") for y in (1.45, 1.85)] + [slab(t, t + .06, -1.38, -1.32, 1.0, 1.9, "#7a7168") for t in (4.2, 5.9, 7.6, 9.34)] + steps(9.4, 10.3, -1.4, -.1, 1.0, 5, "#9a9184")
    b += lit(L, [(9.55 - 5.6, .75, 4.65, 6.15, 1), (9.55 - 5.6, .75, 1.65, 3.15, 1)], white, sill="#b9b5ab") + lit(L, [(9.55 - 5.6, .85, 6.95, 7.65, 1)], "#5a4a44", out=.05) + lit(R, [(3.0, 1.3, 4.7, 6.1, 2), (6.8, 1.3, 4.7, 6.1, 2), (3.0, 1.3, 1.7, 3.1, 2), (6.8, 1.3, 1.7, 3.1, 2)], white) + lit(B, [(2.4, 1.3, 4.7, 6.1, 2), (8.0, 1.3, 4.7, 6.1, 2), (2.4, 1.3, 1.7, 3.1, 2), (8.0, 1.3, 1.7, 3.1, 2)], white) + leaf(B, 5.2, 1.0, .3, 2.4, slat)
    b += stack(5.3, 4.2, 10.0, 11.4, "#d5d2c8", .6, .7) + pipes([(-.06, -.06)], 7.9, "#a9b0b0") + lane((-4.4, -3.8), (10.8, -4.6), "pales", "#8a8078", None, None, 1.2, 2.5) + tree(-3.4, -.6, 2.4, .8, 4.8) + clump(-1.2, .6, 1.4, 1.4, "#6d8a3c", "#7d9a48")
    put("1106005805", "Dom z nieotynkowanej cegły z białą opaską, ul. Raczkowska 21", "a tall cube of bare brick that never got its render, finished under the eave with a broad band of white blocks; a rusty hipped roof with a white chimney, a long balcony of brown pales across the whole front, a rickety landing with steps under it, slim windows one over the other in the side wall. The right side and the back are guessed.",
        [22.9494214, 53.8482157], 10.4, 9.6, colors(brick, rust, white, "#8f5240", chimney="#d5d2c8"), b, cap=[2, 8.5, 2, 7.5], seen="the front and the left side")


def mysliwska(street):
    """Two yard buildings on Myśliwska and the house beside the running track on Konopnickiej."""
    put = writer(street, "ulica Myśliwska", "2012-07")
    render, tin, rib, brown, trellis = "#b5aca0", "#b0bac0", "#9aa5ac", "#4f3530", "#6a5048"
    F, M, L, R, B = wall(4.6), wall(6.4, 1.0, 4.6), left(6.5), ((11.0, 1.0), (11.0, 6.5)), back(11.0, 6.5)
    b = [across(0, 4.6, [(0, LOW), (6.5, LOW), (6.5, 3.35), (0, 2.45)], render), across(4.6, 11.0, [(1.0, LOW), (6.5, LOW), (6.5, 3.35), (1.0, 2.6)], render)] + slope(-.35, 11.4, -.45, 6.8, 2.42, 3.45, tin, rib, over=(0, 0), step=.45, thick=.1) + [slab(-.35, 11.4, -.55, -.45, 2.28, 2.44, brown)]
    b += [on(F, 1.75, 4.0, .1, 1.95, brown, out=.04)] + [on(F, a, a + .05, .1, 1.95, "#3a2622", out=.055) for a in (2.3, 2.87, 3.4)] + lit(F, [(2.87, 2.0, 1.5, 1.8, 6)], brown, out=.05) + leaf(M, 5.45, .8, .1, 2.05, brown) + pipes([(.05, -.1), (10.95, .9)], 2.3, brown)
    b += [on(M, .1 + .4 * k, .16 + .4 * k, 0, 2.35, trellis, out=.12, near=.08) for k in range(3)] + [q for t, w, h in ((6.6, 1.5, 2.2), (7.7, 1.6, 2.3), (8.8, 1.5, 2.2)) for q in clump(t, .75, w, h, "#4f6f34", "#5d7f40")] + clump(7.7, .3, 1.5, 1.5, "#a04a9a", "#5d7f40", base=.5) + clump(3.6, -1.2, 1.4, 1.1, "#7a9a48", "#89a955")
    b += lit(L, [(3.0, 1.0, 1.3, 2.0, 2)], WHITE) + lit(R, [(2.8, 1.0, 1.3, 2.1, 2)], WHITE) + lit(B, [(2.6, 1.0, 1.7, 2.4, 2), (7.6, 1.0, 1.7, 2.4, 2)], WHITE) + lane((-1.8, -5.8), (3.6, -1.6), "pales", "#7a4438", None, None, 1.2, 2.2)
    put("440236929", "Garaż z pnączami na kracie, ul. Myśliwska 19", "a low garage and store of grey-beige render under one slope of pale sheet: brown gates with a strip of small panes, a door at the other end and between them a trellis covered with climbing flowers, a vegetable bed before it. July 2012 is the only date; the survey of 2025 finds the same roof. The other sides are guessed.",
        [23.0029760, 53.8380373], 11.0, 6.5, colors(render, tin, WHITE, "#9f978b", door=brown), b, cap=[1, 10, 1.5, 5.5], seen="the front")

    put = writer(street, "ulica Myśliwska", "2024-09")
    white, brickish, dark, gate_, joint = "#e0dfda", "#c9bfa8", "#57504c", "#4a5a78", "#a99f8a"
    F, N_, S, R, B, L = wall(4.7, 0, 2.1), wall(2.1, 1.8), wall(6.1, 5.8, 6.8), side(12.9, 17.8), back(12.9, 17.8, 6.8), ((0, 11.1), (0, 1.8))
    b = [body([(0, LOW), (6.8, LOW), (6.8, 4.55), (0, 2.95)], 1.8, 11.1, white), body([(2.1, LOW), (6.8, LOW), (6.8, 4.55), (2.1, 3.45)], 0, 1.9, white), body([(6.8, LOW), (12.9, LOW), (12.9, 4.55), (6.8, 5.35)], 5.8, 17.8, brickish)]
    b += slope(-.2, 6.9, -.25, 11.2, 2.95, 4.62, dark, axis="t", over=(0, 0), thick=.16) + slope(6.65, 13.2, 5.5, 18.1, 5.42, 4.55, dark, axis="t", over=(0, 0), thick=.16) + [on(F, .9, 3.6, .05, 2.05, gate_, out=.04)] + joints(F, .95, 3.55, [.45, .85, 1.25, 1.65], "#3f4d68", .05, .02) + [on(N_, .5, 1.5, .05, 2.05, "#3f4048", out=.04)]
    b += blockwork(S, 0, 6.1, .1, 4.6, joint, .13, .26, .012) + blockwork(R, 5.8, 17.8, .1, 4.4, joint, .13, .26, .012) + lit(S, [(2.8, .6, 1.0, 2.35, 1)], WHITE, sill="#a59b88") + lit(R, [(9.2, 1.0, 1.0, 2.4, 1), (15.6, 1.0, 1.0, 2.4, 1)], WHITE, sill="#a59b88") + leaf(R, 11.9, 1.0, .3, 2.5, "#6a6460", WHITE, ((.15, .85, .4, .92),)) + leaf(R, 13.0, .9, .3, 2.5, "#6a6460", WHITE, ((.15, .85, .1, .92),)) + [slab(12.9, 14.3, 11.0, 13.8, 0, .28, "#a59f94")]
    b += lit(B, [(3.0, 1.2, 1.2, 2.5, 2)], WHITE) + lit(L, [(2.4, 1.0, 1.4, 2.2, 2), (6.4, 1.0, 1.4, 2.2, 2)], WHITE) + lit(((6.8, 17.8), (6.8, 11.1)), [(3.3, 1.2, 1.2, 2.5, 2)], WHITE) + lane((6.4, -9.0), (6.6, -.4), "pales", "#6a3f34", None, None, 1.4, 2.4) + [slab(6.5, 6.66, -.6, -.44, 0, 2.6, "#6a4a3a")] + tree(6.0, -1.6, 3.4, 1.9, 4.4, ("#4f7a34", "#5d8a40", "#477030"))
    put("440236213", "Garaż z niebieską bramą i ceglany warsztat, ul. Myśliwska 14", "two buildings that share one wall at the end of a drive: a white garage with a blue door whose flat roof climbs towards its neighbour, and a long workshop of cream brick with single windows and a pair of doors in its side. A vine grown into a ball hides the corner. The backs are guessed.",
        [23.0021222, 53.8369307], 12.9, 17.8, colors(white, dark, WHITE, "#b5ae9e", door=gate_), b, cap=[1, 6, 3, 10], seen="the front and the side of the workshop")

    put = writer(street, "ulica Marii Konopnickiej", "2024-08")
    white, slate, rib, dark, red = "#e4e4e1", "#565d63", "#495056", "#43403e", "#9a4a40"
    F, L, R, B = wall(10.5), left(7.6), side(10.5, 7.6), back(10.5, 7.6)
    b = [across(0, 10.5, [(0, LOW), (7.6, LOW), (7.6, 5.2), (3.7, 8.6), (0, 5.55)], white)] + slope(-.45, 11.0, -.75, 3.7, 5.05, 8.7, slate, rib, over=(0, 0), step=.3, thick=.13) + slope(-.45, 11.0, 3.7, 8.2, 8.7, 4.8, slate, rib, over=(0, 0), step=.3, thick=.13)
    b += [on(F, 5.6, 7.6, 2.4, 5.0, "#6a625c", out=.03)] + lit(F, [(3.0, 1.25, 3.3, 4.6, 2), (8.7, 1.1, 3.3, 4.55, 2), (5.1, .5, 3.9, 4.65, 1)], dark) + leaf(F, 6.6, .95, 2.45, 4.6, dark, "#8a8580", ((.6, .8, .2, .9),)) + [slab(5.4, 8.0, -1.4, 0, 2.2, 2.42, "#a59f98"), slab(5.4, 5.6, -1.4, -1.2, 0, 5.1, white), slab(7.8, 8.0, -1.4, -1.2, 0, 5.1, white)] + steps(5.7, 7.7, -4.2, -1.4, 2.4, 11, "#a59f98", bars=dark)
    b += lit(F, [(2.4, 1.2, .9, 1.9, 2), (9.0, 1.2, .9, 1.9, 2)], dark) + lit(L, [(3.0, 1.1, 5.4, 6.7, 2), (4.9, 1.1, 5.4, 6.7, 2), (3.9, 1.4, 3.3, 4.6, 2), (3.9, 1.1, .9, 1.9, 2)], dark) + lit(R, [(2.9, 1.1, 5.4, 6.7, 2), (4.7, 1.1, 5.4, 6.7, 2), (3.8, 1.3, 3.3, 4.6, 2)], dark) + windows(B, 3, 10.5, 1.4, 3.2, 4.5, dark) + windows(B, 3, 10.5, 1.2, .9, 1.9, dark)
    b += stack(6.6, 3.5, 8.1, 9.5, red, .8, .5, pattern="brick") + slope(-4.0, -.1, 1.0, 6.4, 3.0, 3.6, dark, axis="t", over=(0, 0), thick=.16) + [slab(-3.9, -3.75, d, d + .15, 0, 3.0, dark) for d in (1.1, 6.1)] + slope(4.0, 4.8, 1.9, 2.6, 7.25, 7.83, "#8f979c", over=(0, 0), thick=.1)
    b += [slab(-7.0, 12.4, -5.5, -5.4, .05, 2.1, "#eef0ee")] + [slab(t, t + .16, -5.55, -5.35, 0, 2.3, "#2f3132") for t in (-7.0, -2.2, 2.6, 7.4, 12.3)] + [on(wall(19.4, -5.5, -7.0), .4 * k, .4 * k + .04, .1, 2.05, "#c9cdca", out=.02) for k in range(1, 48)]
    put("963910584", "Dom za białym ekranem przy bieżni, ul. Konopnickiej 8", "a white house under a wide ribbed roof of graphite sheet, one storey above a high basement: a recessed dark entrance between the windows, a red brick chimney, a dark lean-to roof at the left gable. A tall fence of white sheet between black posts hides everything below the sills, so the basement and the steps are guessed; the back and the right side too.",
        [22.9944735, 53.8488854], 10.5, 7.6, colors(white, slate, dark, "#b9b8b4", door=dark, chimney=red), b, cap=[1, 9.5, 1.5, 6.5], seen="the front above the fence and part of the left gable")


def westerplatte(street):
    """The red-roofed house, the quoined cube and the house with solar panels between Westerplatte and Korczakowskiego."""
    put = writer(street, "ulica Obrońców Westerplatte and ulica Korczakowskiego", "2024-09")
    white, cream, red, rib, brown, rail, brick = "#ecebe5", "#d9cdb8", "#b23a34", "#9c312c", "#5f3a32", "#4a4340", "#a5563f"
    F, M, L, R, B, K = wall(4.4), wall(7.6, 2.1, 4.4), left(13.6), ((12.0, 2.1), (12.0, 12.2)), back(12.0, 12.2, 6.6), back(6.6, 13.6)
    b = [across(4.4, 12.0, [(2.1, LOW), (12.1, LOW), (12.1, 4.35), (6.9, 8.5), (2.1, 4.65)], cream), across(0, 4.4, [(0, LOW), (12.1, LOW), (12.1, 4.35), (6.9, 8.5), (0, 2.95)], cream), across(0, 6.6, [(12.0, LOW), (13.6, LOW), (13.6, 3.0), (12.0, 4.3)], cream), slab(0, 4.4, 0, 1.5, LOW, 2.85, white)]
    b += slope(-.35, 12.35, 3.2, 6.9, 5.5, 8.6, red, rib, over=(0, 0), step=.3, thick=.13) + slope(-.35, 12.35, -.45, 0, 2.48, 2.85, red, rib, over=(0, 0), step=.3, thick=.13) + slope(4.5, 12.35, 0, 3.2, 2.85, 5.5, red, rib, over=(0, 0), step=.3, thick=.13) + slope(-.35, 12.35, 6.9, 12.7, 8.6, 3.85, red, rib, over=(0, 0), step=.3, thick=.13) + slope(3.5, 4.5, 1.5, 3.2, 4.09, 5.5, red, over=(0, 0), thick=.13) + slope(-.35, .5, 1.8, 3.2, 4.34, 5.5, red, over=(0, 0), thick=.13) + slope(-.35, 6.8, 12.6, 14.0, 3.95, 2.75, red, rib, over=(0, 0), step=.3, thick=.13)
    b += [body([(.05, 2.7), (4.35, 2.7), (3.5, 5.45), (.6, 5.45)], -.02, 3.6, white)] + slope(-.35, .5, -.4, 3.3, 2.95, 5.55, red, rib, axis="t", over=(0, 0), step=.35) + slope(3.6, 5.1, -.4, 3.3, 5.55, 2.95, red, rib, axis="t", over=(0, 0), step=.35) + [tent([(.2, -.5), (3.9, -.5), (3.9, 5.4), (.2, 5.4)], [(2.05, 1.2), (2.05, 5.4)], 5.42, 7.15, red, under=white)]
    b += lit(F, [(1.95, 1.3, 3.85, 5.2, 2)], WHITE, sill="#a5563f") + garage(F, 1.95, 2.8, 2.15, brown, "#4d2e28") + [slab(t, t + .4, .0, .4, 0, 2.75, white) for t in (5.9, 11.5)] + leaf(M, .45, .9, .15, 2.3, "#dcdcd6", WHITE, ((.3, .7, .3, .9),)) + lit(M, [(3.6, 2.3, .95, 2.3, 3), (6.2, 1.2, .95, 2.3, 2)], brown) + [on(((4.4, 2.1), (4.4, 0)), 0, 2.1, 0, 2.8, cream, out=.02)]
    b += [slab(4.4, 12.0, 0, 2.1, 0, .15, "#b5a99a")] + grid(((6.3, .2), (11.5, .2)), 0, 5.2, .15, .9, "iron", rail) + [q for t in (7.2, 8.4, 9.6, 10.6) for q in clump(t, .1, .8, .45, "#c94a7a", "#d8b83c", base=.95)] + [slab(12.0, 13.4, 4.2, 9.6, 2.6, 2.8, "#d9d2c4")] + grid(((13.35, 4.2), (13.35, 9.6)), 0, 5.4, 2.8, .95, "iron", rail) + grid(((12.0, 4.25), (13.35, 4.25)), 0, 1.35, 2.8, .95, "iron", rail)
    b += leaf(R, 3.9, .9, 2.85, 5.0, "#8a939a", WHITE, ((.1, .9, .05, .95),)) + lit(R, [(5.5, 1.3, 3.7, 5.0, 2), (3.0, 1.2, .95, 2.2, 2), (7.0, 1.2, .95, 2.2, 2)], WHITE) + lit(L, [(4.6, .9, 4.0, 5.2, 1), (6.4, .9, 4.0, 5.2, 1), (8.2, .9, 4.0, 5.2, 1), (5.0, 1.1, .95, 2.2, 2)], WHITE) + lit(B, [(2.4, 1.4, .95, 2.2, 2)], WHITE) + lit(K, [(1.8, 1.2, .95, 2.2, 2), (4.6, 1.2, .95, 2.2, 2)], WHITE)
    b += stack(3.1, 6.7, 8.3, 9.3, brick, .5, .5, pattern="brick") + dish(3.0, 6.3, 9.0, .42) + stack(6.0, 9.6, 5.8, 9.7, brick, 1.0, .5, pattern="brick") + lane((-1.0, -8.2), (15.0, -8.8), "iron", "#3f3a38", "#a5563f", ("#b5aa9a", .25), 1.25, 3.0) + [q for k in range(8) for q in clump(1.0 + 1.9 * k, -7.2, 2.0, 1.4, "#7d9a50", "#c9d0b0")] + [slab(-2.6, -1.0, 1.0, 1.4, 0, 2.0, "#9a5a34")]
    put("237779558", "Dom z czerwonym dachem do ziemi, ul. Obrońców Westerplatte 23b", "a house whose bright red tiled roof falls in one sweep over a porch on white posts; at its left a white bay with a clipped hood of the same tiles stands over a brown garage door, at the right gable hangs a balcony with an iron rail. Flowers on the porch rail, brick piers with iron bars along the road. The part of the back that Korczakowskiego shows is its long slope with a tall brick chimney; the walls below it are guessed.",
        [22.9949839, 53.8353904], 12.0, 13.6, colors(cream, red, WHITE, "#b5aa9a", door=brown, chimney=brick), b, cap=[1, 11, 4, 11], seen="the front, both gables and the rear slope")

    put = writer(street, "ulica Obrońców Westerplatte", "2024-09")
    white, beige, stone, band, red, rust, foot_ = "#ecebe6", "#d8cab2", "#b59c8c", "#a9a89c", "#a0564a", "#8a4a3c", "#a8957c"
    F, R, L, B, S = wall(9.0), side(9.05, 8.0), ((0, 8.0), (0, 0)), back(9.2, 12.1), ((9.15, 8.0), (9.2, 12.1))
    b = [slab(0, 9.05, 0, 8.0, LOW, 8.15, beige), across(0, 9.15, [(7.9, LOW), (12.1, LOW), (12.1, 7.05), (7.9, 7.7)], rust), tent([(-.5, -.5), (9.55, -.5), (9.55, 8.4), (-.5, 8.4)], [(3.6, 3.9), (5.5, 3.9)], 8.05, 9.9, red, under="#7a6a60"), slab(-.52, 9.57, -.58, -.48, 7.96, 8.14, "#6a5048")] + slope(-.15, 9.35, 7.9, 12.4, 7.8, 7.05, red, over=(0, 0), thick=.12)
    b += [on(F, .55, 8.45, 1.0, 7.4, white, out=.03)] + [x for q, n in ((F, 9.0), (R, 8.0), (L, 8.0)) for x in [on(q, 0, n, 7.4, 7.72, stone, out=.045), on(q, 0, n, 7.72, 8.0, band, out=.07), *[on(q, .55 * k + .04, .55 * k + .3, 7.45, 7.67, "#d9cfc0", out=.055) for k in range(int(n / .55))]]]
    b += [x for q, a in ((F, 0), (F, 8.45), (R, 0)) for k in range(16) for x in [on(q, a, a + .55, 1.05 + .4 * k, 1.42 + .4 * k, (stone, "#c9b8a8", "#a08c80")[k % 3], out=.05)]] + [on(q, 0, n, -.1, 1.0, foot_, out=.05) for q, n in ((F, 9.0), (R, 8.0), (L, 8.0))] + blockwork(R, 0, 8.0, .05, .95, "#8c7a64", .3, .5, .062)
    b += lit(F, [(1.95, .9, 5.35, 6.7, 2), (7.35, 1.3, 5.35, 6.7, 2), (2.6, 1.9, 1.75, 3.2, 3), (6.2, 1.5, 1.75, 3.2, 2)], WHITE, out=.05) + leaf(F, 2.95, .9, 4.35, 6.7, WHITE, "#d9d8d2", ((.12, .88, .35, .94),)) + leaf(F, 6.15, .9, 4.35, 6.7, WHITE, "#d9d8d2", ((.12, .88, .35, .94),))
    b += [slab(.8, 9.2, -1.3, 0, 4.1, 4.28, "#c9c4b8")] + grid(((.8, -1.25), (9.2, -1.25)), 0, 8.4, 4.28, .9, "iron", "#8a8f8a") + [q for k in range(8) for q in clump(1.3 + 1.05 * k, -1.35, 1.2, .8 + .2 * (k % 3), "#6d8a3c", "#8a9a44", base=4.0)] + lit(R, [(5.9, 1.05, 4.95, 6.45, 1), (5.9, 1.05, 2.1, 3.6, 1), (1.9, .9, .2, .8, 2), (4.6, .9, .2, .8, 2)], WHITE, sill="#a5563f")
    b += lit(S, [(2.0, 2.6, 5.3, 6.8, 6)], "#5a332a", glass="#8a939a") + [on(S, .3, 3.8, 3.4, 5.0, "#7a3f33", out=.03)] + leaf(S, 1.2, .95, 1.2, 3.2, "#5a332a") + [slab(9.2, 10.4, 8.6, 11.8, 1.0, 1.2, "#a59a8c")] + steps(9.3, 10.3, 6.4, 8.6, 1.1, 5, "#a59a8c", bars="#8a4a3c") + lit(B, [(2.2, 1.3, 4.9, 6.3, 2), (6.6, 1.3, 4.9, 6.3, 2), (2.2, 1.3, 2.0, 3.4, 2), (6.6, 1.3, 2.0, 3.4, 2)], WHITE)
    b += lit(L, [(3.0, .55, 6.75, 7.2, 1), (5.7, .55, 6.75, 7.2, 1), (2.2, 1.0, 4.9, 6.3, 2), (5.4, 1.0, 2.1, 3.5, 2)], WHITE) + stack(3.2, 2.6, 8.9, 10.4, "#ddd8cc", .9, .5) + stack(6.0, 4.6, 9.3, 10.3, "#8a7a70", .8, .5) + steps(5.0, 6.8, -4.0, -1.4, 1.5, 7, "#a8957c") + [slab(5.0, 6.8, -1.4, 0, 0, 1.5, "#a8957c")]
    b += [slab(-7.0, 2.6, -7.4, -6.2, 0, 2.7, "#7d9040")] + [q for k in range(9) for q in clump(-6.4 + 1.08 * k, -6.8, 1.7, 3.0 + .2 * (k % 3), "#8a9a48", "#7d9040")] + clump(3.6, -3.2, 2.6, 2.6, "#3f6034", "#4a6c3c") + clump(8.4, -2.8, 2.6, 2.6, "#3f6034", "#4a6c3c") + lane((3.4, -10.6), (9.6, -10.6), "iron", "#b0604c", "#a5563f", ("#b5aa9a", .2), 1.1, 3.0)
    put("237779756", "Kostka z obramieniem z kamienia, ul. Obrońców Westerplatte 21b", "a two-storey cube with a white front framed by quoins of pinkish stone and a patterned frieze under the eave, a long balcony overgrown with vine, beige side walls on a stone foot, a red hipped roof; at the back a lower part clad in red-brown boards with a strip of small panes. A tall hedge hides the lower left. The back is guessed.",
        [22.9938091, 53.8354687], 9.2, 12.1, colors(beige, red, WHITE, foot_, chimney="#ddd8cc"), b, cap=[1, 8, 1.5, 6.5], seen="the front and both sides")

    put = writer(street, "ulica Wojciecha Korczakowskiego", "2024-09")
    pale, slate, rib, dark, brick = "#d9d7d0", "#7f8990", "#6f7980", "#3f4448", "#b9905c"
    F, R, L, B = wall(17.0), side(17.0, 9.9), left(9.9), back(17.0, 9.9)
    b = along(0, 17.0, 0, 9.9, 3.75, 8.45, 3.75, 4.95, pale, slate, rib, l=.4, r=.5, o=.7, step=.35, thick=.14) + slope(17.42, 17.5, -.75, 4.95, 2.95, 8.4, dark, over=(0, 0), thick=.32) + slope(17.42, 17.5, 4.95, 10.65, 8.4, 2.95, dark, over=(0, 0), thick=.32)
    b += [q for k in range(5) for r in range(5) for q in slope(9.2 + 1.55 * r, 10.7 + 1.55 * r, -.4 + 1.02 * k, .57 + 1.02 * k, 3.5 + .97 * k, 4.42 + .97 * k, "#232b38", over=(0, 0), thick=.05)]
    b += lit(R, [(3.9, 1.05, 4.9, 6.25, 2)], WHITE) + pent(17.0, 19.8, 2.6, 9.9, 2.75, 3.15, pale, dark, over=(.15, .4), thick=.16) + garage(wall(2.8, 2.6, 17.0), 1.4, 2.4, 2.15, "#4a4f54", "#3c4146") + lit(((19.8, 2.6), (19.8, 9.9)), [(3.6, 1.0, 1.0, 2.1, 2)], WHITE) + stack(2.6, 5.2, 7.9, 9.4, brick, 1.0, .55, pattern="brick")
    b += lit(F, [(2.4, 1.4, .95, 2.35, 2), (6.0, 1.4, .95, 2.35, 2), (14.6, 1.6, .95, 2.35, 2)], WHITE) + leaf(F, 10.4, 1.0, .15, 2.3, dark, WHITE) + lit(L, [(3.2, 1.2, .95, 2.35, 2), (6.8, 1.2, .95, 2.35, 2), (4.95, 1.3, 4.5, 5.9, 2)], WHITE) + lit(B, [(2.6, 1.4, .95, 2.35, 2), (7.0, 2.0, .15, 2.35, 2), (11.4, 1.4, .95, 2.35, 2), (15.0, 1.2, .95, 2.35, 2)], WHITE)
    b += cypress(14.4, -3.0, 1.1, 2.4) + cypress(15.8, -3.2, 1.1, 2.4) + clump(18.6, -2.6, 2.6, 2.0, "#7d8a44", "#5d7a3c") + clump(11.0, -5.0, 2.4, 3.0, "#8a5048", "#5d7a3c") + clump(7.6, -4.4, 2.2, 3.6, "#9ab83c", "#a8c44a")
    put("237779566", "Dom z dachem pełnym paneli, ul. Korczakowskiego 3", "a long house seen between two others: half of its grey tiled front slope is covered with solar panels, one white window sits in the pale gable under dark verges, a flat-roofed lower part stands beside it. The front wall behind the garden, the far gable and the back are guessed.",
        [22.9943342, 53.8357890], 17.0, 9.9, colors(pale, slate, WHITE, "#b5b2aa", door=dark, chimney=brick), b, cap=[1, 16, 1.5, 8.5], seen="the roof and the right gable")


def borki(street):
    """The old barn on Armii Krajowej and houses and yards of Cienista, Emilii Plater, Jabłoniowa, Dąbrowskiego and Jasna."""
    put = writer(street, "ulica Armii Krajowej", "2024-09")
    wood, tones, logs, zinc, rust, dark = "#5a4a40", ("#6a584c", "#5a4a40", "#74624f", "#4f4138"), ("#5f4638", "#54402f", "#6a4f3f"), "#9aa1a6", "#8f6250", "#322a26"
    F, L, R, B = wall(5.4), left(18.9), side(5.4, 18.9), back(5.4, 18.9)
    b = [body([(0, LOW), (5.4, LOW), (5.4, 2.7), (2.7, 5.75), (0, 2.7)], 0, 18.9, wood)]
    skins = (zinc, rust, "#a8aeb2", "#9a7060", zinc, "#a8aeb2", rust, zinc, "#8f959a", rust, zinc)
    b += [q for k, c in enumerate(skins) for d0, d1 in [(-.3 + 19.5 * k / 11, -.3 + 19.5 * (k + 1) / 11)] for q in slope(-.6, 2.7, d0, d1, 2.05, 5.85, c, "#7d7a78", axis="t", over=(0, 0), step=.6) + slope(2.7, 6.0, d0, d1, 5.85, 2.05, skins[-k - 1], "#7d7a78", axis="t", over=(0, 0), step=.6)]
    b += levels(F, 0, 5.4, .1, 2.45, logs, wide=.26) + [q for k in range(18) for a in [.3 * k] for q in [face(F, [(a, 2.45), (a + .28, 2.45), (a + .28, 2.62 + 1.12 * min(a + .28, 5.4 - a - .28)), (a, 2.62 + 1.12 * min(a, 5.4 - a))], tones[(k * 5) % 4], out=.04 + .006 * (k % 3))]] + levels(L, 0, 18.9, .1, 2.55, logs, wide=.26)
    b += [q for d, w in ((4.6, 2.2), (11.0, 2.4), (16.6, 2.0)) for q in [on(L, 18.9 - d - w / 2, 18.9 - d + w / 2, .05, 2.2, "#4a3a30", out=.08), on(L, 18.9 - d - w / 2, 18.9 - d + w / 2, .5, .62, "#6f5a4a", out=.1), on(L, 18.9 - d - w / 2, 18.9 - d + w / 2, 1.6, 1.72, "#6f5a4a", out=.1)]] + [on(L, 18.9 - 8.4, 18.9 - 6.7, 1.75, 2.35, "#cfc9bd", out=.1), on(L, 18.9 - 13.6, 18.9 - 12.6, .8, 1.9, dark, out=.07)] + [slab(-.32, -.14, d, d + .18, 0, 2.3, "#8a7a68") for d in (2.6, 3.4)]
    b += slope(-.1, 1.2, 8.6, 11.4, 2.95, 3.55, rust, axis="t", over=(0, 0)) + [slab(-.05, .0, 8.8, 11.2, 2.66, 3.0, dark)] + levels(R, 0, 18.9, .1, 2.55, logs, wide=.26) + levels(B, 0, 5.4, .1, 2.45, logs, wide=.26) + [on(B, 1.5, 3.9, .05, 2.2, "#4a3a30", out=.08)] + clump(4.6, -.4, 1.4, 3.4, "#4f6f3a", "#5d7f44")
    b += lane((-7.6, -7.2), (3.2, -10.2), "none", "#5a4a42", None, None, 1.3, 2.6) + net((-7.6, -7.2), (3.2, -10.2), "#8a8f8c", high=1.25, gap=2.6)
    put("439594792", "Stara stodoła pod łatanym dachem, ul. Armii Krajowej 22", "an old timber barn, dark logs below and upright boards in the gable, under a steep roof patched together of zinc and rusty sheets with one flap standing up; plank gates along the yard, posts under the eave. Ivy climbs the gable where a shed of clay blocks stands before it. The far side and the back are guessed.",
        [23.0012896, 53.8461201], 5.4, 18.9, colors(wood, zinc, dark, "#6a584c"), b, cap=[1.8, 3.6, 2, 17], seen="the gable and the side towards the yard")

    put = writer(street, "ulica Cienista", "2024-08")
    sand, tile, rib, wood, brick, soffit = "#cdc2aa", "#6b594e", "#5c4c43", "#7a5038", "#b5866c", "#5a4a40"
    F, W, L, R, B = wall(8.6, 0, 1.6), wall(3.0, 3.5, 10.25), ((0, 10.6), (0, 4.3)), ((13.3, 3.5), (13.3, 10.6)), back(13.3, 10.6)
    b = [across(0, 13.3, [(4.3, LOW), (10.6, LOW), (10.6, 5.05), (5.1, 8.55), (4.3, 8.0)], sand), across(1.6, 10.25, [(0, LOW), (5.0, LOW), (5.0, 8.4), (0, 4.95)], sand), across(10.2, 13.3, [(3.5, LOW), (5.0, LOW), (5.0, 8.3), (3.5, 5.3)], sand)]
    b += slope(-.3, 9.3, -.6, 5.1, 4.5, 8.65, tile, rib, over=(0, 0), step=.3, thick=.13) + slope(-.3, 13.6, 5.1, 11.1, 8.65, 4.6, tile, rib, over=(0, 0), step=.3, thick=.13) + slope(9.3, 13.6, 3.3, 5.1, 7.3, 8.65, tile, rib, over=(0, 0), step=.3, thick=.13) + slope(12.9, 13.6, -.6, 3.3, 4.5, 7.3, tile, over=(0, 0), thick=.13) + slope(9.3, 12.9, -.6, .5, 4.5, 5.28, tile, rib, over=(0, 0), step=.3, thick=.13)
    b += [slab(9.4, 12.9, .3, 3.5, 4.4, 4.6, "#a59a8a"), slab(9.3, 9.4, .4, 3.4, 4.6, 6.5, sand)] + slope(12.45, 12.6, .3, 3.4, 5.1, 7.35, wood, over=(0, 0), thick=.18) + slope(11.0, 11.15, .3, 3.4, 5.1, 7.35, wood, over=(0, 0), thick=.18) + leaf(wall(3.0, 3.5, 9.6), 1.4, 1.6, 4.6, 6.6, "#8a939a", WHITE, ((.05, .47, .05, .95), (.53, .95, .05, .95))) + dish(11.6, .5, 6.1, .45)
    b += [body([(3.2, 5.3), (8.0, 5.3), (7.3, 6.75), (3.9, 6.75)], .5, 2.8, sand)] + slope(3.4, 7.8, .15, 3.6, 6.7, 7.75, tile, rib, over=(0, 0), step=.3) + slope(2.5, 3.7, .3, 2.6, 5.2, 6.85, tile, axis="t", over=(0, 0)) + slope(7.5, 8.7, .3, 2.6, 6.85, 5.2, tile, axis="t", over=(0, 0)) + lit(wall(4.8, .5, 3.2), [(1.55, 1.0, 5.5, 6.6, 2), (3.5, 1.0, 5.5, 6.6, 2)], WHITE)
    b += [q for k in range(2) for r in range(3) for q in slope(-.1 + 1.12 * k, .98 + 1.12 * k, .4 + 1.45 * r, 1.8 + 1.45 * r, 5.36 + 1.055 * r, 6.38 + 1.055 * r, "#20242e", over=(0, 0), thick=.06)] + [q for k in range(6) for q in slope(6.6 + 1.1 * k, 7.66 + 1.1 * k, 3.5, 4.9, 7.6, 8.6, "#20242e", over=(0, 0), thick=.06)] + slope(3.8, 7.2, 1.9, 3.3, 7.35, 7.8, "#5a6e82", over=(0, 0), thick=.06) + stack(2.9, 4.0, 7.2, 10.1, brick, 1.5, .7, cap="#8a5a44", pattern="brick")
    b += lit(F, [(2.3, 1.35, 2.7, 3.95, 2), (6.4, 1.35, 2.7, 3.95, 2), (2.3, 1.2, .7, 1.7, 2)], WHITE) + leaf(F, 4.4, 1.0, .3, 2.4, wood) + lit(W, [(1.5, 1.2, 2.7, 3.9, 2)], WHITE) + lit(L, [(3.0, 1.1, 2.7, 3.9, 2), (4.2, 1.1, 5.6, 6.8, 2)], WHITE) + lit(R, [(3.4, 1.1, 2.7, 3.9, 2), (3.0, 1.1, 5.6, 6.8, 2)], WHITE) + lit(B, [(2.4, 1.3, 2.7, 3.9, 2), (6.6, 1.3, 2.7, 3.9, 2), (10.8, 1.3, 2.7, 3.9, 2)], WHITE)
    b += [q for t, w, h in ((5.6, 3.6, 3.4), (8.8, 4.2, 3.6), (12.4, 3.8, 3.2)) for q in clump(t, -4.4, w, h, "#4f7a34", "#5d8a40")]
    put("247162207", "Dom z panelami, lukarną i tarasem w dachu, ul. Cienista 8", "a sand-coloured house under a deep brown tiled roof that carries two kinds of solar panels, a wide brick chimney, a long trapezoid dormer with two white windows and at the right an open terrace cut into the slope behind wooden rafters, a dish on its edge. Fruit trees and a neighbour's carport hide the ground floor, which is guessed together with the sides and the back.",
        [22.9686662, 53.8532337], 13.3, 10.6, colors(sand, tile, WHITE, "#a59a8a", door=wood, chimney=brick), b, cap=[1, 12, 5.5, 10], seen="the roof and the upper front")

    put = writer(street, "ulica Emilii Plater", "2024-08")
    grey, dark, white, red, tile, rib, brown = "#a59c90", "#4f4a4a", "#d9dde0", "#7a4038", "#6f5f58", "#60514b", "#5a4038"
    F, S, L, R, B, C = wall(8.2), wall(7.1, 1.1, 8.2), left(6.2), ((15.3, 1.1), (15.3, 5.2)), back(8.2, 6.2), back(15.3, 5.2, 8.2)
    b = [across(0, 8.2, [(0, LOW), (6.2, LOW), (6.2, 8.4), (0, 7.55)], grey), across(8.2, 15.3, [(1.1, LOW), (5.2, LOW), (5.2, 2.85), (3.15, 4.9), (1.1, 2.85)], red)] + slope(-.35, 8.6, -.45, 6.5, 7.5, 8.5, dark, over=(0, 0), thick=.2) + slope(8.2, 15.7, .7, 3.15, 2.55, 5.0, tile, rib, over=(0, 0), step=.3) + slope(8.2, 15.7, 3.15, 5.6, 5.0, 2.55, tile, rib, over=(0, 0), step=.3)
    b += lit(F, [(2.15, 1.05, 3.95, 5.2, 2), (4.7, .65, 3.95, 5.2, 1), (6.6, 1.1, 3.95, 5.2, 1), (2.2, 1.1, 6.1, 6.6, 1), (6.3, 1.1, 6.1, 6.6, 1)], white, sill="#7a5a50") + leaf(F, 3.15, .8, 3.1, 5.2, white, "#c9ccca", ((.12, .88, .1, .92),)) + [slab(1.0, 7.9, -1.1, 0, 2.85, 3.02, "#8a7f74")] + grid(((1.0, -1.05), (7.9, -1.05)), 0, 6.9, 3.02, .95, "iron", "#8a6a60") + leaf(F, 6.4, .9, .1, 2.2, brown) + lit(F, [(2.4, 1.4, .9, 2.1, 2)], white)
    b += planks(S, 0, 7.1, .1, 2.75, ("#7f443b", "#743b34", "#874c42"), wide=.3) + leaf(S, 5.6, .95, .1, 2.1, brown) + lit(S, [(2.4, 1.2, 1.0, 1.9, 2)], white, out=.06) + lit(L, [(3.0, 1.1, 3.95, 5.2, 2), (3.0, 1.1, 1.0, 2.1, 2)], white) + lit(B, [(2.2, 1.3, 4.0, 5.2, 2), (6.0, 1.3, 4.0, 5.2, 2), (2.2, 1.3, 1.0, 2.2, 2), (6.0, 1.3, 1.0, 2.2, 2)], white) + lit(R, [(2.05, 1.0, 1.0, 2.0, 2)], white, out=.05) + [on(C, 2.0, 4.6, .1, 2.2, brown, out=.04)] + lit(((8.2, 1.1), (8.2, 6.2)), [(1.5, .8, 5.6, 6.6, 1)], white)
    b += stack(6.6, 2.8, 7.9, 9.0, "#5a4a46", .8, .5) + dish(1.6, 1.6, 8.6, .3) + cypress(6.4, -4.2, 1.0, 2.6) + cypress(8.4, -4.6, 1.2, 3.0) + cypress(10.0, -4.0, 1.0, 2.6) + tree(-1.0, -4.6, 3.6, .8, 5.0) + clump(12.4, -3.4, 2.0, 1.3, "#7d9a3c", "#8fa848") + spruce(9.4, -1.0, 2.2, 4.4, "#7f968c")
    put("440237421", "Szary dom z brązowym skrzydłem, ul. Emilii Plater 16", "a grey rendered cube under one dark slope that rises to the back, small windows in pale frames, a long balcony across its first floor; beside it a low wing clad in red-brown boards under brown tiles. A garden of thujas lies before it. The left side and the back are guessed.",
        [22.9645194, 53.8515824], 15.3, 6.2, colors(grey, dark, white, "#8f867a", door=brown, chimney="#5a4a46"), b, cap=[1, 7, 1, 5.2], seen="the front and the wing")

    put = writer(street, "ulica Prądzyńskiego and aleja Chabrowa", "2012-07")
    block, joint, whitew, clay, zinc, rib, rust, plank, bluegrey = "#a39b8c", "#8d8576", "#dedcd6", "#a8705c", "#a3afaf", "#92a0a0", "#8a4a3a", "#6a4a3a", "#8fa0a6"
    F, G, R, S, L, B, K = wall(5.9), wall(5.2, 3.6, .7), side(5.9, 16.4), ((5.9, 0), (5.9, 3.6)), ((.7, 16.4), (.7, 3.6)), back(5.9, 16.4, .7), ((0, 3.6), (0, 0))
    b = [body([(.7, LOW), (5.9, LOW), (5.9, 3.45), (3.3, 5.95), (.7, 3.45)], 3.6, 16.4, block), across(0, 5.9, [(0, LOW), (3.6, LOW), (3.6, 3.2), (0, 2.5)], whitew)]
    b += slope(.25, 3.3, 3.25, 16.75, 3.0, 6.05, zinc, rib, axis="t", over=(0, 0), step=.3) + slope(3.3, 6.35, 3.25, 16.75, 6.05, 3.0, zinc, rib, axis="t", over=(0, 0), step=.3) + slope(-.2, 6.1, -.3, 3.6, 2.45, 3.25, "#8a7568", "#7a665a", over=(0, 0), step=.5) + [slab(-.2, 6.1, -.36, -.28, 2.28, 2.5, rust)]
    b += blockwork(F, 0, 5.9, .9, 2.45, "#c0bdb4", .25, .5, .02) + [on(F, 0, 5.9, 0, .85, "#b98a78", out=.035), on(S, 0, 1.7, 0, .85, "#b98a78", out=.035), on(S, 1.7, 3.6, 0, .7, clay, out=.035)] + blockwork(F, 0, 5.9, .05, .8, "#96604e", .13, .3, .045) + blockwork(S, 0, 3.6, .9, 2.5, "#c0bdb4", .25, .5, .02) + [face(G, [(0, 3.4), (5.2, 3.4), (2.6, 5.85)], "#cfcabc", out=.02), on(G, 2.4, 2.85, 4.55, 4.85, "#3a3632", out=.04)]
    b += lit(S, [(.7, .5, 1.95, 2.5, 1), (1.9, .5, 1.95, 2.5, 1)], "#6a5a4e") + lit(R, [(4.75, .7, 1.7, 2.4, 2), (13.4, .8, 1.7, 2.4, 2)], "#6a5a4e") + leaf(R, 6.8, .95, .05, 1.9, plank, clay) + slope(5.9, 7.1, 6.0, 7.8, 2.35, 2.0, rust, axis="t", over=(0, 0)) + [slab(5.9, 6.0, 6.0, 6.2, 0, 2.2, clay), slab(5.9, 6.0, 7.5, 7.7, 0, 2.2, clay)]
    b += slope(5.9, 8.2, 9.0, 14.4, 2.95, 2.3, zinc, axis="t", over=(0, 0)) + [slab(8.0, 8.12, d, d + .12, 0, 2.3, plank) for d in (9.1, 11.6, 14.2)] + [slab(6.2, 7.6, 9.3 + .5 * k, 9.76 + .5 * k, .05 + .3 * j, .33 + .3 * j, ("#8a6a4c", "#a08058", "#74573e")[(k + j) % 3]) for k in range(9) for j in range(6)]
    b += [on(K, .5, 3.3, .05, 2.2, "#7a4a3c", out=.05)] + [on(K, 1.88, 1.93, .05, 2.2, "#5a342a", out=.065)] + [on(L, 16.4 - d - w / 2, 16.4 - d + w / 2, .05, 2.0, c, out=.05) for d, w, c in ((7.7, 1.3, bluegrey), (10.4, 1.05, bluegrey), (11.9, .95, plank))] + lit(L, [(16.4 - 6.2, .5, 1.3, 1.8, 1), (16.4 - 13.6, .5, 1.3, 1.8, 1)], "#6a5a4e") + [on(L, 16.4 - d - .5, 16.4 - d + .5, 2.35, 3.2, "#2f2b28", out=.03) for d in (8.9, 13.5)] + blockwork(L, 0, 12.8, .1, 3.3, joint, .25, .5, .012) + blockwork(R, 3.6, 16.4, .1, 3.3, joint, .25, .5, .012)
    b += stack(3.4, 14.6, 5.6, 6.5, "#5a4a44", .4, .4) + lit(B, [(2.6, .9, 4.2, 4.9, 2)], "#6a5a4e") + [slab(.4, 1.0, -.9, -.8, .05, 1.2, "#e9eae6"), slab(1.3, 3.2, -1.3, -1.2, .05, 1.1, "#7a6a5c")] + planks(wall(2.0, -1.35, 1.3), 0, 2.0, .05, 1.1, ("#8a7a6a", "#7a6a5c"), wide=.2)
    put("440050026", "Obora z bloczków w gospodarstwie, ul. Prądzyńskiego i aleja Chabrowa", "a farm building of bare grey blocks under a steep roof of ribbed zinc, with a low whitewashed end on a foot of red brick, a small hooded door, an open lean-to full of firewood; towards Chabrowa a row of blue-grey and brown doors with loft holes above. Both streets show it in July 2012 only; the survey of 2025 finds the same roofs. The far gable is guessed.",
        [22.9805266, 53.8292788], 5.9, 16.4, colors(block, zinc, "#6a5a4e", joint, door=plank, chimney="#5a4a44"), b, cap=[1.5, 5, 4.5, 15.5], seen="the front and both long sides")

    put = writer(street, "ulica Jabłoniowa", "2024-08")
    white, sand, dark, red, rib, post = "#e9e6dd", "#cfc0a0", "#6a5048", "#9a3a3e", "#86323a", "#4a3a34"
    F, L, R, B = wall(6.1, .1), left(12.6), side(5.95, 12.5), back(5.7, 12.5, .8)
    b = [body([(0, LOW), (6.05, LOW), (6.05, 7.0), (0, 6.1)], .1, 12.5, sand)] + slope(-.3, 6.35, -.2, 12.8, 6.1, 7.1, dark, axis="t", over=(0, 0), thick=.18) + [face(F, [(0, 0), (6.05, 0), (6.05, 6.95), (0, 6.05)], white, out=.025)] + [on(F, a, a + w, y, y + h, "#d3cec0", out=.035) for a, w, y, h in ((.6, 1.3, 4.6, .5), (2.4, 1.6, 5.2, .5), (3.6, 1.2, 3.9, .4), (1.2, .9, 3.6, .4))]
    b += [tent([(.6, -3.6), (5.95, -3.6), (5.95, .1), (.6, .1)], [(2.4, .0), (4.8, .1)], 2.35, 3.55, red, under=post)] + [slab(t, t + .14, d, d + .14, 0, 2.4, post) for t in (.8, 5.7) for d in (-3.4,)] + [slab(.8, 5.8, -3.4, -3.28, 2.2, 2.38, post)] + [slab(2.0, 4.6, -2.4, -1.4, .68, .76, "#7a5a44")]
    b += blockwork(R, 0, 12.4, 3.0, 6.8, "#b9ab8e", .25, .5, .012) + lit(R, [(4.4, 1.2, 4.4, 5.6, 2), (8.8, 1.2, 4.4, 5.6, 2), (4.4, 1.2, 1.4, 2.6, 2), (8.8, 1.2, 1.4, 2.6, 2)], WHITE) + lit(L, [(3.0, 1.2, 4.1, 5.4, 2), (7.6, 1.2, 4.1, 5.4, 2), (3.0, 1.2, 1.4, 2.6, 2), (7.6, 1.2, 1.4, 2.6, 2)], WHITE) + pipes([(-.06, .3)], 6.0, "#5a4a44") + lit(B, [(1.4, 1.2, 4.1, 5.4, 2), (3.7, 1.2, 4.1, 5.4, 2), (1.4, 1.2, 1.4, 2.6, 2), (3.7, 1.2, 1.4, 2.6, 2)], WHITE)
    b += stack(1.4, 7.4, 6.3, 7.5, "#a59a8a", .5, .5) + [slab(-3.0, -.4, -2.4, -1.4, 0, 2.9, "#5d8a34")] + [q for k in range(3) for q in clump(-2.6 + 1.1 * k, -1.9, 1.5, 3.2, "#5d8a34", "#6d9a40")] + clump(.2, -3.4, 1.5, 1.9, "#5d7a3c", "#6d8a48")
    put("439610138", "Dom z białą ścianą i czerwoną altaną, ul. Jabłoniowa 6", "a tall narrow house under a gently tilted roof: the side it turns to the street is one whitewashed wall with flaking patches and no window, as the picture shows, and before it stands a garden shelter under a red hipped roof. Its long sides and the back are guessed.",
        [22.9631928, 53.8496768], 6.1, 12.7, colors(sand, dark, WHITE, "#b5a98e", chimney="#a59a8a"), b, cap=[1, 5, 2, 11], seen="the wall towards the street and the upper part of the right side")

    white, joint, slate, brown = "#dfdcd3", "#bdb9ae", "#8f9090", "#5a3a32"
    F, L, R, B = wall(11.0), left(6.1), side(11.0, 6.1), back(11.0, 6.1)
    b = gable(0, 11.0, 0, 6.1, 3.0, 4.45, 3.0, 5.5, white, slate, "#7f8080", f=.35, k=.3, l=.3, r=.3, step=.6) + blockwork(F, 0, 11.0, .1, 3.0, joint, .25, .5, .015) + [face(F, [(0, 3.0), (11.0, 3.0), (5.5, 4.4)], "#d3d0c6", out=.02)]
    b += [on(F, .1, .95, .05, 1.95, brown, out=.05), on(F, 2.1, 4.5, .05, 2.25, brown, out=.05), on(F, 3.27, 3.33, .05, 2.25, "#42281f", out=.065), on(F, 6.8, 9.2, .05, 2.25, brown, out=.05), on(F, 7.97, 8.03, .05, 2.25, "#42281f", out=.065)] + lit(L, [(3.0, 1.0, 1.6, 2.3, 2)], WHITE) + lit(R, [(3.0, 1.0, 1.6, 2.3, 2)], WHITE) + lit(B, [(3.0, 1.0, 1.6, 2.3, 2), (8.0, 1.0, 1.6, 2.3, 2)], WHITE)
    b += clump(6.0, -4.4, 3.2, 3.8, "#3f6034", "#4a6c3c") + clump(8.8, -5.6, 3.0, 4.4, "#4a6c3c", "#55783f") + [slab(1.4, 1.9, -.9, -.4, 0, .8, "#5a7a50")]
    put("439610050", "Garaże z białych bloczków, ul. Jabłoniowa 11", "a broad garage of white blocks under a flat gable at the end of a drive, a brown door and a pair of brown gates in the part the street sees. A yew hides the right half: the second pair of gates there is guessed, like the sides and the back.",
        [22.9628215, 53.8503940], 11.0, 6.1, colors(white, slate, WHITE, joint, door=brown), b, cap=[2, 9, 1, 5], seen="the left half of the front")

    put = writer(street, "ulica Jarosława Dąbrowskiego", "2024-08")
    grey, tin, rib, post, tones, log_ = "#8f877c", "#a4aeb8", "#93a0ac", "#b5b0a5", ("#6a5a4c", "#5f5044", "#75655a"), ("#a88460", "#8f6c4c", "#bd9a72")
    F, L, B = wall(9.7, 3.9), ((0, 8.1), (0, 3.8)), back(9.2, 7.5)
    b = [across(0, 9.6, [(4.3, LOW), (7.8, LOW), (7.8, 2.9), (5.6, 4.5), (4.3, 3.3)], grey)] + slope(-.35, 9.8, 2.7, 5.6, 1.9, 4.6, tin, rib, over=(0, 0), step=.25) + slope(-.35, 9.8, 5.6, 8.1, 4.6, 2.7, tin, rib, over=(0, 0), step=.4) + [slab(t, t + .13, 2.9, 3.03, 0, 2.1, post) for t in (.1, 2.0, 3.9, 5.8, 7.7, 9.4)]
    b += planks(L, 0, 4.3, .05, (2.8, 2.3), tones) + [slab(a + .3 * k, a + .28 + .3 * k, 3.2, 4.1, .05 + .27 * j, .3 + .27 * j, log_[(k * 2 + j) % 3]) for a, n in ((.4, 5), (2.3, 5), (6.1, 5)) for k in range(n) for j in range(4 if k in (0, n - 1) else 5)] + [on(wall(9.4, 4.3), 4.4, 5.4, .05, 2.0, "#4a3d34", out=.04), on(wall(9.4, 4.3), 8.0, 8.9, .05, 2.0, "#4a3d34", out=.04)]
    b += lit(back(9.6, 7.8), [(3.0, .9, 1.4, 2.1, 2), (6.6, .9, 1.4, 2.1, 2)], WHITE) + lane((-2.2, -5.4), (6.4, -4.8), "none", "#5a4a42", None, None, 1.3, 2.6) + net((-2.2, -5.4), (6.4, -4.8), "#8a8f8c", high=1.25, gap=2.6) + clump(1.0, -3.6, 1.8, 1.0, "#7d9a48", "#6d8a3c")
    put("440236397", "Drewutnia pod niebieskawą blachą, ul. Dąbrowskiego", "a yard building under corrugated bluish sheet whose front slope runs down over a row of thin posts, with stacks of firewood behind them; its left end is boarded. The back is guessed.",
        [22.9755503, 53.8500466], 13.9, 9.4, colors(grey, tin, WHITE, "#7d766c"), b, cap=[1, 9, 4.8, 7.2], seen="the front and the left end")
    G, R = wall(4.2, .5, -1.3), ((2.9, .5), (2.9, 9.8))
    b = [body([(-1.3, LOW), (2.9, LOW), (2.9, 2.75), (.8, 4.65), (-1.3, 2.65)], .5, 9.8, grey)] + slope(-1.8, .8, .15, 10.1, 2.15, 4.75, tin, rib, axis="t", over=(0, 0), step=.4) + slope(.8, 3.3, .15, 10.1, 4.75, 2.4, tin, rib, axis="t", over=(0, 0), step=.4)
    b += [on(G, 1.2, 3.2, .05, 2.2, "#5f5044", out=.04)] + lit(R, [(3.0, .9, 1.3, 2.0, 2), (6.6, .9, 1.3, 2.0, 2)], WHITE) + lit(back(2.9, 9.8, -1.3), [(2.1, 1.0, 1.3, 2.1, 2)], WHITE) + lit(((-1.3, 4.4), (-1.3, .5)), [(2.0, .9, 1.3, 2.0, 2)], WHITE)
    put("440236893", "Drugie skrzydło podwórza, ul. Dąbrowskiego", "the second wing of the yard, set at a right angle to the woodshed under the same bluish sheet, its gable to the street. Only its roof and one side show between the woodshed and an old timber house: the gate in the gable, the windows and the back are guessed.",
        [22.9756133, 53.8500935], 5.1, 8.6, colors(grey, tin, WHITE, "#7d766c"), b, cap=[0, 2, 1, 8], seen="the roof and the side towards the yard")

    put = writer(street, "ulica Jasna", "2012-07")
    cream, block, joint, white, tin, rib, brown, brick = "#d5cfbf", "#a89f94", "#91887d", "#dddcd6", "#b9c2c6", "#a5b0b4", "#5a4038", "#a8764c"
    F, G, S, R, W, B, E = wall(5.4, .5, 1.2), wall(8.4, 1.1, 6.6), ((6.6, .5), (6.6, 15.2)), ((15.0, 1.0), (15.0, 5.6)), left(15.2), back(5.5, 15.2), back(15.0, 5.7, 6.6)
    b = [body([(1.2, LOW), (6.5, LOW), (6.5, 5.95), (1.2, 4.75)], .5, 7.4, cream), body([(0, LOW), (5.6, LOW), (5.6, 5.95), (0, 4.6)], 7.3, 15.2, block), slab(0, 1.3, 6.4, 7.6, LOW, 4.3, block), across(6.5, 15.0, [(1.1, LOW), (5.6, LOW), (5.6, 3.4), (1.1, 2.55)], white)]
    b += slope(1.0, 6.75, .2, 7.28, 4.75, 6.05, tin, rib, axis="t", over=(0, 0), step=.6, thick=.12) + slope(-.2, 5.85, 7.3, 15.5, 4.6, 6.05, "#8a8580", axis="t", over=(0, 0), thick=.14) + slope(6.5, 15.25, .5, 5.9, 2.5, 3.5, tin, rib, over=(0, 0), step=.5, thick=.12)
    b += lit(F, [(3.35, .7, 3.75, 4.35, 2), (3.1, .7, 1.05, 2.3, 1)], WHITE) + [on(G, .55, 3.0, .05, 2.05, "#2f2c2a", out=.03), on(G, 3.7, 5.5, .05, 2.05, "#8a918f", out=.05), on(G, 6.3, 7.4, .05, 2.05, brown, out=.05)] + joints(G, 3.75, 5.45, [.45, .85, 1.25, 1.65], "#757c7a", .06, .025) + blockwork(G, 0, 8.4, .1, 2.45, "#bdbbb2", .25, .5, .012)
    b += blockwork(B, 0, 5.5, .1, 4.7, joint, .25, .5, .015) + blockwork(W, 0, 7.8, .1, 4.5, joint, .25, .5, .015) + lit(W, [(3.0, 1.1, 3.0, 4.1, 2), (10.8, 1.1, 3.0, 4.1, 2), (12.8, 1.0, 1.0, 2.2, 2)], WHITE) + lit(S, [(10.0, 1.1, 3.2, 4.4, 2), (12.6, 1.1, 1.0, 2.2, 2)], WHITE) + lit(R, [(2.3, 1.0, 1.2, 2.1, 2)], WHITE) + lit(E, [(2.2, 1.1, 1.6, 2.5, 2), (5.8, 1.1, 1.6, 2.5, 2)], WHITE) + lit(S, [(3.0, .8, 4.2, 5.0, 2)], WHITE)
    b += stack(5.2, 3.2, 5.6, 7.9, brick, .7, .5, pattern="brick") + stack(3.6, 13.0, 5.3, 6.4, "#8a6a54", .7, .5, pattern="brick") + clump(7.6, -3.6, 1.9, 2.1, "#7d9450", "#8fa45c") + clump(12.0, -4.4, 1.0, .9, "#c98aa8", "#7d9a48") + clump(6.4, 16.6, 1.8, 2.4, "#5d8a3c", "#6d9a48")
    put("440237549", "Dom z garażami w szeregu, ul. Jasna 9", "a narrow cream house under a flat slope of pale sheet with a stepped brick chimney, beside it a long low row of white blocks with an open bay, a grey door and a brown one. Its rear part is built of bare grey blocks: towards Wrzosowa it ends in a blank wall, as the picture of May 2013 shows. The front is known from July 2012; the long sides are guessed.",
        [22.9663595, 53.8515022], 15.0, 15.2, colors(cream, tin, WHITE, "#b5aea0", chimney=brick), b, cap=[2, 5, 2, 14], seen="the front and the rear wall")


def wybickiego(street):
    """The kiosk at Wybickiego, the turquoise house by Portowa, garages on Komunalna and a guest house on Konwaliowa."""
    put = writer(street, "ulica Wybickiego", "2024-09")
    pale, line_, tin, rib, dark, brick, slat = "#aab0ae", "#969d9b", "#a9b8c0", "#94a4ac", "#4a3f3c", "#8a4a3c", "#8a3f34"
    F, R, L, B, Q = wall(6.5, .6, .6), ((7.1, .6), (7.1, 6.0)), ((.6, 6.0), (.6, .6)), back(7.1, 8.9, .2), wall(6.5, .4, .6)
    b = [body([(.6, LOW), (7.1, LOW), (7.1, 1.75), (3.9, 4.65), (.6, 1.75)], .6, 6.0, pale), slab(.2, 7.1, 5.9, 8.9, LOW, 2.05, brick)] + slope(.2, 3.9, .1, 6.3, 1.42, 4.72, tin, rib, axis="t", over=(0, 0), step=.4) + slope(3.9, 7.5, .1, 6.3, 4.72, 1.42, tin, rib, axis="t", over=(0, 0), step=.4) + slope(0, 7.4, 6.1, 9.1, 2.5, 2.1, "#8f9698", rib, over=(0, 0), step=.5)
    b += [on(F, .3 * k, .3 * k + .03, .05, 1.75 + .88 * min(.3 * k, 6.5 - .3 * k), line_, out=.02) for k in range(1, 22)] + [on(R, .3 * k, .3 * k + .03, .05, 1.7, line_, out=.02) for k in range(1, 18)] + slope(.3, 7.0, -.7, .6, 2.05, 2.4, "#8f9698", rib, over=(0, 0), step=.4) + [slab(t, t + .08, -.62, -.54, 0, 2.05, dark) for t in (.5, 3.6, 6.7)]
    b += lit(F, [(1.8, 1.9, .35, 1.8, 3), (4.8, 1.9, .35, 1.8, 3)], "#d8d3bf", out=.05) + [on(F, s - .95 + .24 * k, s - .92 + .24 * k, .35, 1.8, "#4a4a48", out=.09) for s in (1.8, 4.8) for k in range(1, 8)] + leaf(F, 3.3, .85, .05, 1.95, dark) + lit(L, [(2.7, 1.2, .7, 1.5, 2)], WHITE) + leaf(((7.1, 6.0), (7.1, 8.9)), 1.4, .9, .05, 1.9, dark) + lit(B, [(3.4, 1.4, 1.0, 1.8, 2)], WHITE)
    b += lane((-2.6, -9.9), (10.9, -9.6), "slats", slat, None, ("#a59f98", .15), 1.25, 2.6) + [on(((-2.6, -9.9), (10.9, -9.6)), a, a + .09, 0, 1.55, "#2f2b2b", out=.07, near=-.07) for a in (0, 2.7, 5.4, 8.1, 10.8, 13.4)] + clump(-3.6, -4.6, 2.4, 1.9, "#5d7a3c", "#7d9a48")
    put("237779686", "Pawilon pod blaszanym dachem, ul. Wybickiego 54", "a tiny pavilion of pale ribbed sheet whose steep roof comes down almost to the ground: a gable towards the street with two barred windows under a thin awning, a low brick part behind it. Its signs are left out. A fence of dark red level slats in black frames, without its iron scrolls. The left side and the back are guessed.",
        [22.9965809, 53.8361220], 7.1, 8.9, colors(pale, tin, WHITE, "#8f8a85", door=dark), b, cap=[2, 5.5, 1.5, 5], seen="the front and the right side")

    put = writer(street, "ulica Kasztanowa and ulica Portowa", "2024-09")
    drab, mint, red, white = "#a3aaa4", "#a9ccc6", "#8f4a42", "#e6e7e3"
    F, L, B, R = wall(7.4), left(10.2), back(7.4, 10.2), side(7.4, 10.2)
    b = [body([(0, LOW), (7.4, LOW), (7.4, 6.05), (0, 5.4)], 0, 10.2, drab)] + slope(-.75, 7.6, -.4, 10.5, 5.32, 6.12, red, axis="t", over=(0, 0), thick=.18) + [on(L, 0, 10.2, 0, 5.3, mint, out=.025)]
    b += lit(F, [(3.5, 1.15, 3.65, 5.0, 2), (3.5, 1.05, .55, 1.9, 2)], WHITE, sill="#7d847f") + leaf(F, 1.7, 1.0, .1, 1.95, white, WHITE) + dish(3.4, .6, 5.9, .3) + lit(L, [(3.2, 1.4, 3.6, 4.9, 2), (7.1, 1.4, 3.6, 4.9, 2), (5.1, .5, 4.35, 4.85, 1), (3.2, 1.3, .8, 2.1, 2), (7.1, 1.3, .8, 2.1, 2)], WHITE, sill="#8f4a42") + pipes([(-.08, .2), (-.08, 9.95)], 5.2, red)
    b += lit(B, [(2.4, 1.3, 3.7, 5.0, 2), (2.4, 1.3, .8, 2.1, 2)], WHITE) + lit(R, [(3.0, 1.2, 3.8, 5.1, 2), (7.2, 1.2, 3.8, 5.1, 2)], WHITE) + stack(1.6, 6.4, 5.4, 6.3, "#9a5a48", .8, .5, pattern="brick")
    b += [tent([(1.9, -4.6), (4.9, -4.6), (4.9, -1.6), (1.9, -1.6)], [(3.3, -3.1), (3.5, -3.1)], 2.0, 2.75, "#8a5048")] + [slab(t, t + .1, d, d + .1, 0, 2.0, "#5a4038") for t in (2.1, 4.6) for d in (-4.4, -1.9)] + [q for k in range(7) for q in clump(-.8 + 1.4 * k, -6.4, 1.9, 1.7, "#5d8a3c", "#6d9a48")] + [q for k in range(5) for q in clump(-4.6, 1.0 + 2.0 * k, 2.4, 2.3, "#6d9a40", "#7daa4c")] + cypress(-1.6, 3.2, 1.6, 4.0, ("#3f6a34", "#4a763c", "#38602e")) + tree(7.0, -2.6, 3.0, 1.4, 6.6, ("#5a7a3c", "#688a46", "#4f6d35"))
    put("972521290", "Turkusowy dom między Kasztanową a Portową", "a two-storey house under one flat slope with a red-brown edge: grey-green render towards the garden on Kasztanowa, turquoise towards Portowa with a small square window between two larger ones. A little garden shelter and thick hedges hide the ground floor on that side, so its windows are guessed, like the right side and the back.",
        [22.9954572, 53.8456941], 7.4, 10.2, colors(drab, red, WHITE, "#8f968f", chimney="#9a5a48"), b, cap=[1, 6.4, 1, 9], seen="the front and the left side")

    put = writer(street, "ulica Komunalna", "2024-08")
    red, streak, pale, concrete, lid, white = "#a84a38", "#94402f", "#c4bfb4", "#b5b0a5", "#5a4c46", "#e2e0d8"
    F, R, L, B = wall(7.1), side(7.1, 31.7), left(31.7), back(7.1, 31.7)
    b = [body([(0, LOW), (6.9, LOW), (6.9, 3.4), (0, 3.2)], .1, 6.0, red), body([(0, LOW), (7.1, LOW), (7.1, 3.65), (0, 3.3)], 6.0, 13.0, pale), body([(0, LOW), (7.1, LOW), (7.1, 3.45), (0, 3.15)], 13.0, 31.7, white)] + slope(-.15, 7.1, -.05, 6.1, 3.22, 3.42, lid, axis="t", over=(0, 0), thick=.12) + slope(-.2, 7.5, 6.1, 13.1, 3.32, 3.68, lid, axis="t", over=(0, 0), thick=.16) + slope(-.2, 7.5, 13.1, 31.9, 3.17, 3.48, lid, axis="t", over=(0, 0), thick=.16)
    b += [on(F, a, a + .05, .05, 3.15, streak, out=.12, near=.0) for a in (.05, 1.4, 2.8, 4.2, 5.6, 6.8)] + [on(F, .3 * k, .3 * k + .02, .05, 3.15, streak, out=-.08, near=-.1) for k in range(1, 23)] + [on(((6.9, .1), (6.9, 6.0)), a, z, .1, 3.0, "#b2523f", out=.04) for a, z in ((.5, 2.6), (3.1, 5.4))] + [on(((6.9, .1), (6.9, 6.0)), a, a + .06, .1, 3.0, streak, out=.055) for a in (1.55, 4.25)]
    b += [on(R, 6.05, 9.0, 0, 3.5, "#aaa59b", out=.02), on(R, 9.4, 12.4, .05, 2.8, red, out=.05), on(R, 9.4, 12.4, 2.8, 3.4, "#7a4038", out=.05), on(R, 10.87, 10.93, .05, 2.8, streak, out=.065), slab(7.1, 7.5, 9.1, 9.3, 0, 3.4, concrete)]
    b += [q for k in range(6) for d in [15.2 + 2.85 * k] for q in ([on(R, d - 1.1, d + 1.1, .05, 2.5, "#8a9290" if k < 4 else "#9a8f80", out=.05), *joints(R, d - 1.05, d + 1.05, [.5, 1.0, 1.5, 2.0], "#767e7c", .06, .025)] if k != 1 else leaf(R, d, .95, .05, 2.2, "#6a4a3a"))] + stack(3.6, 20.0, 3.4, 5.4, "#dcdccf", 1.0, .7)
    b += lit(L, [(4.0 + 5.0 * k, 1.2, 2.0, 2.6, 2) for k in range(5)], WHITE) + lit(B, [(3.5, 1.2, 1.6, 2.4, 2)], WHITE) + [slab(7.6, 8.8, 14.2, 15.1, .1, 1.2, "#3f5a34"), slab(7.6, 8.8, 14.2, 15.1, 1.2, 1.3, "#2f4628")]
    put("430332406", "Szereg garaży za czerwonym blaszakiem, ul. Komunalna 1", "a long row of garages of different ages under one flat line of roofs: a rust-red box of steel sheet at the street, a bay of bare render with red gates behind it and then a white row of doors along the lane. The far part of the row, the back and the side towards the yellow building are guessed.",
        [23.0081838, 53.8556620], 7.1, 31.7, colors(pale, lid, WHITE, concrete, door=red, chimney="#dcdccf"), b, cap=[1, 6, 1, 30], seen="the end at the street and the side along the lane")

    put = writer(street, "ulica Konwaliowa", "2024-08")
    white, brick, tile, rib, log_, frame = "#dedbd4", "#8a4a42", "#6d5a52", "#5e4d46", ("#6a4a38", "#5f4232", "#755440"), "#6a4636"
    F, R, L, B, W = wall(16.4, 0, 5.2), side(21.6, 9.6), ((5.2, 9.6), (5.2, 0)), back(21.6, 9.6, 5.2), wall(5.2, 5.7)
    b = [across(5.2, 21.6, [(0, LOW), (9.6, LOW), (9.6, 8.2), (4.8, 11.2), (0, 8.2)], white), pent(5.2, 21.6, 9.5, 18.3, 3.45, 2.7, white, "#5a4a46", over=(.1, .2))[0], pent(0, 5.2, 5.7, 15.3, 3.2, 3.7, white, tile, over=(.1, .2))[0]] + slope(5.0, 21.8, 9.5, 18.5, 3.45, 2.7, "#5a4a46", "#4d3f3b", over=(0, 0)) + slope(-.2, 5.2, 5.4, 15.5, 3.2, 3.7, tile, rib, over=(0, 0))
    b += slope(4.7, 22.1, -.7, 4.8, 7.75, 11.3, tile, rib, over=(0, 0), step=.35, thick=.14) + slope(4.7, 22.1, 4.8, 10.3, 11.3, 7.75, tile, rib, over=(0, 0), step=.35, thick=.14)
    for a, z, m, top in ((7.1, 10.9, 9.0, 10.5), (10.9, 16.3, 13.6, 11.2), (16.6, 20.4, 18.5, 10.5)):                       # the third gable stands behind the thujas and mirrors the first
        b += [body([(a, 7.6), (z, 7.6), (z, 9.0), (m, top - .1), (a, 9.0)], -.02, 4.6, white)] + slope(a - .4, m, -.55, 4.6, 8.75, top, tile, axis="t", over=(0, 0)) + slope(m, z + .4, -.55, 4.6, top, 8.75, tile, axis="t", over=(0, 0))
    b += [on(q, 0, n, -.1, 3.1, brick, out=.03, pattern="brick") for q, n in ((F, 16.4), (R, 9.6), (L, 9.6))] + [q for s in (3.7, 13.3) for q in levels(F, s - .95, s + .95, 3.9, 7.9, log_, wide=.24)] + levels(F, 8.85, 10.35, 6.2, 7.7, log_, wide=.24)
    b += lit(F, [(3.7, 1.35, 7.95, 9.25, 2), (7.4, 1.35, 7.95, 9.3, 2), (9.6, 1.2, 7.9, 9.2, 2), (13.3, 1.35, 7.95, 9.25, 2), (3.7, 1.4, 4.7, 6.1, 2), (7.4, 1.4, 4.6, 6.05, 2), (9.6, 1.3, 4.6, 6.05, 2), (13.3, 1.4, 4.7, 6.1, 2), (3.7, 1.4, 1.2, 2.6, 2), (7.4, 1.35, 1.25, 2.7, 2), (13.3, 1.4, 1.2, 2.6, 2)], frame, out=.07)
    b += porch(8.6, 11.0, 1.9, 2.6, 3.5, frame, tile) + leaf(F, 9.6, 1.3, .1, 2.4, "#5a3a30", frame, ((.1, .45, .4, .92), (.55, .9, .4, .92))) + lit(R, [(2.6, 1.3, 4.6, 6.0, 2), (7.0, 1.3, 4.6, 6.0, 2), (4.8, 1.4, 7.7, 9.1, 2), (2.6, 1.3, 1.2, 2.6, 2), (7.0, 1.3, 1.2, 2.6, 2)], frame, out=.07)
    b += lit(L, [(2.6, 1.3, 4.6, 6.0, 2), (7.0, 1.3, 4.6, 6.0, 2), (4.8, 1.4, 7.7, 9.1, 2), (7.0, 1.3, 1.2, 2.6, 2)], frame, out=.07) + [q for y in (4.6, 7.0) for q in windows(B, 5, 16.4, 1.3, y, y + 1.1 if y > 5 else y + 1.4, frame)] + windows(back(21.6, 18.3, 5.2), 5, 16.4, 1.3, 1.0, 2.2, frame) + lit(W, [(2.6, 1.6, 1.0, 2.3, 2)], frame) + stack(14.8, 5.4, 10.8, 12.2, brick, .9, .6, pattern="brick")
    b += lit(back(5.2, 15.3), [(2.6, 1.4, 1.0, 2.3, 2)], frame) + lit(((0, 15.3), (0, 5.7)), [(3.0, 1.2, 1.0, 2.2, 2), (6.8, 1.2, 1.0, 2.2, 2)], frame) + [q for k in range(5) for q in cypress(27.6 + 1.05 * k, -12.6 + .1 * k, 1.9, 8.2 + .4 * (k % 3), ("#3f6a34", "#4a763c", "#38602e"))] + clump(8.2, -2.4, 2.4, .8, "#a03a4a", "#5d7a3c") + clump(5.6, -2.0, 2.0, 1.4, "#5d7a3c", "#6d8a48")
    put("1085184704", "Pensjonat z trzema szczytami, ul. Konwaliowa 11", "a guest house of three floors: red brick below, white render above, fields of dark level boards between the windows, brown tiles with small gables over the front and a gabled porch before the door. A wall of tall thujas hides the right half, which is guessed as a repeat of the left; the sides, the back and the low wings are guessed too.",
        [22.9799926, 53.8318960], 21.6, 18.3, colors(white, tile, frame, "#8a4a42", door="#5a3a30", chimney=brick), b, cap=[6, 21, 1, 9], seen="the left half of the front")


def roof_window(t, d0, d1, k=1.03, eave=3.45, w=.72):
    """A roof window between the depths d0 and d1 of a street slope that rises by k from the height `eave` of the front wall."""
    y = lambda d: eave + k * d + .15  # noqa: E731
    return slope(t - w / 2, t + w / 2, d0, d1, y(d0), y(d1), "#d9dcda", over=(0, 0), thick=.07) + slope(t - w / 2 + .08, t + w / 2 - .08, d0 + .08, d1 - .08, y(d0 + .08) + .05, y(d1 - .08) + .05, "#5a666c", over=(0, 0), thick=.06)


def masztowa(street):
    """The white workshop on Masztowa, the long tiled house on Leśna, a sales hall on Mazurska and the new house on Pensjonatowa."""
    put = writer(street, "ulica Masztowa", "2023-10")
    white, tin, rib, rust, glass = "#ebeae4", "#b9c4c8", "#a4b0b5", "#8f4a3c", "#c9b8b0"
    F, L, R, B = wall(7.1), left(11.5), side(7.1, 11.5), back(7.1, 11.5)
    b = [across(0, 7.1, [(0, LOW), (11.5, LOW), (11.5, 3.85), (5.8, 6.0), (0, 4.2)], white)] + slope(-.4, 7.4, -.5, 5.8, 4.05, 6.05, tin, rib, over=(0, 0), step=.6, thick=.12) + slope(-.4, 7.4, 5.8, 11.9, 6.05, 3.75, tin, rib, over=(0, 0), step=.6, thick=.12)
    b += [on(F, 2.0, 5.2, .05, 3.9, rust, out=.05), on(F, 2.15, 5.05, 2.3, 3.55, glass, out=.065)] + [on(F, a, a + .07, .05, 3.9, "#6f382e", out=.08) for a in (2.75, 3.55, 4.35)] + [on(F, 2.1, 5.1, y, y + .07, "#6f382e", out=.08) for y in (1.1, 2.25)] + stack(1.0, 5.0, 5.5, 7.0, "#a05a48", .16, .16, cap="#a05a48")
    b += lit(L, [(3.4, 1.2, 1.6, 2.8, 2), (7.6, 1.2, 1.6, 2.8, 2)], WHITE) + lit(R, [(3.4, 1.2, 1.6, 2.8, 2), (7.6, 1.2, 1.6, 2.8, 2)], WHITE) + lit(B, [(2.0, 1.2, 1.6, 2.8, 2), (5.2, 1.2, 1.6, 2.8, 2)], WHITE) + lane((-2.0, -4.2), (9.4, -4.2), "iron", "#8a4a40", None, None, 1.35, 2.5) + clump(8.0, -2.4, 2.8, 2.9, "#a08a4a", "#7d8a40") + clump(1.0, -3.2, 1.4, 1.2, "#6d8a3c", "#7d9a48")
    put("247161248", "Biały warsztat z oszkloną bramą, ul. Masztowa 7", "a tall white workshop under a pale sheet roof, its ridge along the lane: one wide rust-brown gate with a row of milky panes fills the front. The sides and the back are guessed.",
        [22.9691565, 53.8516203], 7.1, 11.5, colors(white, tin, WHITE, "#c9c6bd", door=rust), b, cap=[1, 6, 1.5, 10], seen="the front")

    put = writer(street, "ulica Leśna and ulica Robotnicza", "2024-08")
    white, tile, rib, umber, brick, dark = "#e3e1db", "#5f4a46", "#52403c", "#5a3a30", "#c09a58", "#3a3230"
    F, L, R, B = wall(11.3, 0, 2.3), ((2.4, 9.9), (2.4, 0)), side(13.6, 9.9), back(13.6, 9.9, 2.4)
    b = along(2.3, 13.6, 0, 9.9, 3.45, 8.55, 3.45, 4.95, white, tile, rib, l=.5, r=0, o=.7, step=.3, thick=.13) + slope(-.3, 2.4, 3.0, 5.9, 2.5, 3.4, "#4a4244", axis="t", over=(0, 0)) + [slab(-.1, .02, d, d + .12, 0, 2.5, dark) for d in (3.2, 5.6)]
    b += lit(F, [(2.5, 1.25, 1.45, 2.85, 2), (9.9, 1.2, 1.45, 2.8, 2)], umber, case="#c9c4ba", wide=.06) + porch(4.35, 8.35, 1.5, 2.65, 4.55, white, tile, rib=rib, deep=1.6, over=.35, w=.35, skin=dark) + leaf(F, 5.85, 1.05, .15, 2.45, umber, "#7a5a4c", ((.55, .85, .5, .9),)) + leaf(F, 6.75, .5, .15, 2.45, umber, None, ((.15, .85, .1, .92),)) + [slab(4.4, 8.3, -1.6, 0, 0, .15, "#a59f98")]
    b += [q for t in (4.92, 9.6, 12.95) for q in roof_window(t, 1.7, 2.5)] + stack(10.2, 4.95, 8.1, 9.2, brick, .4, .5, cap="#a07f48", pattern="brick") + stack(13.15, 4.9, 8.1, 9.4, brick, .8, .55, cap="#a07f48", pattern="brick")
    b += lit(B, [(7.3, 1.4, 1.15, 2.7, 2), (3.2, 1.2, 1.15, 2.7, 2)], umber) + slope(4.0, 7.6, 9.9, 11.4, 1.1, .9, "#8f9698", over=(0, 0)) + lit(L, [(3.2, 1.2, 5.0, 6.3, 2), (6.6, 1.2, 5.0, 6.3, 2), (2.4, 1.1, 1.2, 2.45, 2)], umber)
    b += lane((-1.6, -8.2), (5.2, -8.2), "pales", "#6a625a", None, None, 1.5, 2.6) + lane((6.4, -8.2), (13.4, -8.2), "pales", "#6a625a", None, ("#a8a094", .35), 1.55, 2.6) + [slab(t, t + .7, -8.5, -7.9, 0, 1.75, c) for t, c in ((-2.4, "#a8a094"), (5.45, "#b0a89c"))] + cypress(11.4, -5.6, 1.7, 3.9, ("#4f7a34", "#5d8a40", "#456d2e"))
    put("440039925", "Długi dom z gankiem, ul. Leśna 16", "the left half of a long white house of one storey under a steep brown tiled roof with roof windows and yellow brick chimneys; a gabled porch on white piers shelters a carved door. A fence of weathered pales between piers of field stone. Robotnicza showed its back in July 2012, when this half still had a roof of white sheet: the walls and windows there follow that picture, the roof the newer one. The gable is guessed.",
        [23.0280442, 53.8562004], 13.6, 9.9, colors(white, tile, umber, "#bab6ac", door=umber, chimney=brick), b, cap=[3, 13, 1.5, 8.5], seen="the front, and the back in 2012")
    F, R, B, W, S = wall(7.6), ((7.6, 0), (7.6, 9.9)), back(7.6, 9.9), wall(3.3, 2.6, 7.6), ((10.9, 2.6), (10.9, 9.9))
    b = along(0, 7.6, 0, 9.9, 3.45, 8.55, 3.45, 4.95, white, "#5a4844", "#4e3e3a", l=0, r=.5, o=.7, step=.3, thick=.13) + pent(7.6, 10.9, 2.6, 9.9, 3.75, 2.75, white, "#5a4844", "#4e3e3a", axis="t", over=(.2, .2))
    b += lit(F, [(1.85, 1.6, 1.5, 2.8, 2), (5.4, 1.2, 1.5, 2.8, 2)], umber, case="#c9c4ba", wide=.06) + [q for t in (1.3,) for q in roof_window(t, 2.1, 2.7)] + stack(3.5, 5.2, 8.0, 9.2, brick, .45, .5, cap="#a07f48", pattern="brick") + slope(.6, 2.4, 3.2, 3.6, 6.92, 7.33, dark, over=(0, 0), thick=.18)
    b += lit(B, [(7.6 - 2.4, 1.3, 1.2, 2.75, 2), (7.6 - 5.8, 1.3, 1.2, 2.75, 2)], umber) + slope(4.2, 5.2, 7.4, 8.4, 6.17, 5.14, "#d9dcda", over=(0, 0), thick=.08) + slope(4.3, 5.1, 7.5, 8.3, 6.2, 5.38, "#5a666c", over=(0, 0), thick=.06) + lit(R, [(3.4, 1.2, 5.0, 6.3, 2), (6.4, 1.2, 5.0, 6.3, 2)], umber) + leaf(W, 1.2, 1.0, .15, 2.3, umber) + lit(W, [(2.5, .8, 1.3, 2.3, 1)], umber) + lit(S, [(2.2, 1.0, 1.2, 2.2, 2), (5.2, 1.0, 1.2, 2.2, 2)], umber) + lit(back(10.9, 9.9, 7.6), [(1.6, 1.0, 1.2, 2.2, 2)], umber)
    b += lane((-.1, -8.2), (6.8, -8.2), "pales", "#6a625a", None, ("#a8a094", .35), 1.55, 2.6) + [slab(6.9, 7.6, -8.5, -7.9, 0, 1.75, "#a8a094")] + tree(5.0, -3.8, 4.0, .9, 4.6, ("#5d7a4a", "#6d8a55", "#527042"))
    put("440039873", "Druga połowa długiego domu, ul. Leśna 14", "the right half of the same long white house, its tiles a shade darker: a window of two lights beside the seam, one roof window and a snow guard above. A small tree hides the rest of the front, so the second window and the low wing at the right are guessed. The back with its two windows and roof window follows the picture from Robotnicza of July 2012.",
        [23.0279762, 53.8560990], 10.9, 9.9, colors(white, "#5a4844", umber, "#bab6ac", door=umber, chimney=brick), b, cap=[1, 6.6, 1.5, 8.5], seen="the left part of the front, and the back in 2012")

    put = writer(street, "ulica Mazurska", "2024-09")
    grey, groove, white, red, dark = "#6f7577", "#5c6264", "#e9ebe9", "#a23a36", "#4a4f52"
    F, R, L, B = wall(20.2), ((20.2, 0), (20.2, 12.2)), left(12.2), back(20.2, 12.2)
    b = along(0, 20.2, 0, 12.2, 3.4, 7.2, 3.4, 6.1, grey, white, "#d5d8d6", l=1.0, r=1.4, o=.6, step=1.0, thick=.12) + [on(q, 0, n, .22 * k, .22 * k + .03, groove, out=.02) for q, n in ((F, 20.2), (L, 12.2), (R, 12.2), (B, 20.2)) for k in range(1, 15)]
    b += [on(F, max(0, s - .12), min(20.2, s + .12), 0, 3.4, red, out=.05) for s in (.12, 5.1, 9.95, 15.2, 20.08)] + [on(F, 5.3, 6.4, .05, 2.1, dark, out=.05), on(F, 15.4, 16.7, .05, 2.05, "#8a9092", out=.05), on(F, 5.35, 6.35, .1, 1.3, "#5a6266", out=.065)] + [on(F, 6.6 + .42 * k, 6.65 + .42 * k, 0, 1.55, "#4a7ab0", out=.45, near=.4) for k in range(8)] + [on(F, 6.6, 9.6, y, y + .05, "#4a7ab0", out=.46, near=.41) for y in (.2, 1.5)]
    b += [on(L, 3.0, 6.6, .05, 3.0, "#8a9092", out=.05)] + joints(L, 3.05, 6.55, [.5, 1.0, 1.5, 2.0, 2.5], "#757b7d", .065, .03) + lit(B, [(3.4, 1.8, 2.0, 2.8, 3), (8.4, 1.8, 2.0, 2.8, 3), (13.4, 1.8, 2.0, 2.8, 3), (17.6, 1.4, 2.0, 2.8, 2)], "#c9ccca")
    put("1491859831", "Hala z białym dachem, ul. Mazurska", "a sales hall clad in graphite boards of sheet between narrow red strips, under a large plain white roof; two doors in its front. Names and advertisements are left out. The left end and the back are guessed.",
        [22.9530728, 53.8454679], 21.8, 12.2, colors(grey, white, "#c9ccca", groove, door=dark), b, cap=[2, 18, 1.5, 10.5], seen="the front")
    post, sheet = "#5a4a42", "#4a4f52"
    b = [slab(t, t + .16, d, d + .16, 0, 2.95 + .1 * (5 - min(t, 5)), post) for t, d in ((.45, .1), (2.8, .1), (5.0, .1), (.2, 5.3), (7.2, 5.3), (.1, 10.6), (4.8, 10.6), (9.6, 10.6))]
    b += [face(((0, 10.9), (0, 0)), [(0, 0), (10.8, 0), (10.8, 3.8), (0, 3.8)], "#6f7577", out=.0, near=-.06)] + [extrude((0, 10.8), (9.9, 10.8), [(0, 0), (.08, 0), (.08, 2.9), (0, 2.9)], "#6f7577")]
    b += [prism([(.1, -.35), (5.4, -.35), (9.95, 11.0), (-.05, 11.0)], 3.9, 4.06, sheet)] + [slab(1.0, 4.2, 2.6, 4.8, 0, 1.1, "#8a8f92"), slab(1.2, 5.6, 6.0, 7.6, 0, .8, "#a0563f"), slab(1.2, 5.6, 6.1, 7.4, .8, 1.5, "#4a5a48"), slab(2.0, 7.0, 8.6, 9.8, 0, 1.0, "#8a7058")]
    put("bdot-0fbb7fa5-ed0a-421e-93bf-ac984ca5bb56", "Wiata na blachy przy hali, ul. Mazurska", "an open shelter for sheets and boards beside the sales hall, a dark flat roof on posts. What lies under it, its rear wall and its far side are guessed.",
        [22.9533046, 53.8454359], 10.1, 10.9, colors("#6f7577", sheet, "#c9ccca", "#8a8f92"), b, cap=[1, 5, 1, 9], seen="the open front")

    put = writer(street, "ulica Pensjonatowa and ulica Tatarakowa", "2024-08")
    raw, slate, rib, oak, dark = "#cfcabd", "#454b56", "#3a404a", "#96562e", "#33363c"
    F, W, L, R, B = wall(5.1, 0, 5.3), wall(5.3, 1.6), ((0, 11.8), (0, 1.6)), ((10.4, 0), (10.3, 11.8)), back(10.3, 11.8)
    b = [slab(5.3, 10.4, 0, 4.0, LOW, 3.75, raw), slab(0, 10.35, 1.6, 11.8, LOW, 3.9, raw), slab(2.75, 3.1, -.0, .35, 0, 3.6, raw), slab(2.75, 5.3, 0, 1.7, 3.3, 3.75, raw)]
    b += [tent([(-.6, 1.0), (10.95, 1.0), (10.95, 12.4), (-.6, 12.4)], [(5.0, 6.3), (5.3, 7.2)], 3.7, 9.6, slate, under="#b9b4a8"), tent([(2.5, -.6), (10.95, -.6), (10.95, 8.0), (2.5, 8.0)], [(6.7, 3.4), (6.7, 6.2)], 3.68, 7.95, slate, under="#b9b4a8"), slab(-.62, 2.5, .92, 1.02, 3.58, 3.74, dark), slab(2.5, 10.97, -.68, -.58, 3.56, 3.72, dark)]
    for t in (3.3, 3.9, 4.5, 5.1, 5.7, 6.3, 7.1, 7.7, 8.3, 8.9, 9.5, 10.1):                                                    # the seams of the lower hip, each up to its edge
        far = min((t - 2.5) / 4.2, (10.95 - t) / 4.25) * 3.75
        b += slope(t - .02, t + .02, -.6, -.6 + far, 3.7, 3.7 + 4.27 * far / 4.0, rib, over=(0, 0), thick=.05)
    b += lit(W, [(2.25, 1.6, 1.3, 2.7, 2)], oak, sill="#8a5a3a") + lit(F, [(2.7, 1.65, 1.3, 2.7, 2)], oak, sill="#8a5a3a") + leaf(wall(2.2, 1.6, 3.1), 1.15, 1.0, .35, 2.5, oak, "#d5d0c4", ((.15, .5, .06, .94),)) + [on(wall(2.2, 1.6, 3.1), 0, 2.2, 0, 3.4, "#b5afa2", out=.015), slab(2.6, 5.7, -1.0, 1.6, 0, .3, "#b9b3a7"), slab(2.2, 6.0, -1.5, -1.0, 0, .16, "#b9b3a7")] + slope(7.7, 8.5, .75, 1.7, 5.18, 6.15, dark, over=(0, 0), thick=.08) + slope(7.8, 8.4, .85, 1.6, 5.35, 6.1, "#5a666c", over=(0, 0), thick=.08)
    b += lit(R, [(5.6, 1.4, 1.3, 2.7, 2), (2.2, 1.2, 1.3, 2.7, 2), (9.4, 1.2, 1.3, 2.7, 2)], oak) + slope(10.4, 13.2, 5.6, 11.6, 3.1, 2.5, "#7a5a48", "#6a4c3c", axis="t", over=(0, 0), step=.5) + [slab(13.0, 13.12, d, d + .12, 0, 2.5, "#7a5a48") for d in (5.7, 8.5, 11.4)] + lit(L, [(2.6, 1.6, 1.3, 2.7, 2), (7.0, 1.6, 1.3, 2.7, 2)], oak) + lit(B, [(2.4, 1.4, 1.3, 2.7, 2), (5.4, 2.2, .3, 2.7, 2), (8.4, 1.2, 1.3, 2.7, 2)], oak)
    b += panels(.2, 3.9, 4.4, 8.6, 4.75, 8.55, 4, axis="t", rows=3) + stack(5.8, 8.3, 8.6, 10.0, dark, .5, .7) + thujas((-4.6, 1.0), (-4.6, 13.0), 9, 1.5, 3.4) + clump(2.0, -1.2, 1.2, .5, "#a59a88", "#8f8a7a")
    put("1216576381", "Nowy dom pod ciemnym dachem namiotowym, ul. Pensjonatowa 15", "a compact new house still in bare pale render: two steep hipped roofs of anthracite standing seam pushed into one another, brown-framed windows, a door deep in the corner under a square pier, solar panels on the slope towards Pensjonatowa and a light awning on the side of Tatarakowa. Birches and thujas hide its left side: the windows there are guessed, like the back.",
        [22.9194446, 53.8657944], 10.4, 11.8, colors(raw, slate, oak, "#b9b3a7", door=oak, chimney=dark), b, cap=[1, 9, 2.5, 11], seen="the front, the left roof and the right side")


def sarnia(street):
    """Yard buildings of Przemysłowa, Rysia, Sarnia and Wspólna, and the houses on Szosa do Sejn, Wrzosowa and Zakole."""
    put = writer(street, "ulica Przemysłowa", "2024-09")
    wood, sheet, seam, dark, rust = "#5a4a42", "#bdb8a8", "#a39d8e", "#3a322d", "#8a4a3c"
    F, L, R, B = wall(18.4, 0, .7), ((0, 5.8), (.7, 0)), side(19.1, 5.8), back(19.1, 5.8)
    b = [across(.4, 19.1, [(0, LOW), (5.8, LOW), (5.8, 4.9), (2.9, 6.55), (0, 4.4)], wood)] + slope(.0, 19.4, -.45, 2.9, 4.1, 6.65, sheet, seam, over=(0, 0), step=1.1, thick=.08) + slope(.0, 19.4, 2.9, 6.2, 6.65, 4.75, sheet, seam, over=(0, 0), step=1.1, thick=.08) + [on(((.4, 0), (19.1, 0)), 0, 18.7, y, y + .02, "#4a3c35", out=.02) for y in (.6, 1.2, 1.8, 2.4, 3.0, 3.6)]
    b += lit(F, [(5.0, 4.4, .75, 1.95, 9)], "#c9c4b4", out=.05) + slope(2.9, 8.2, -1.0, 0, 2.1, 2.55, "#a9aca8", seam, over=(0, 0)) + [on(F, 9.4, 12.6, .05, 2.9, dark, out=.05), on(F, 13.6, 16.8, .05, 2.9, dark, out=.05), on(F, 10.97, 11.03, .05, 2.9, "#5a4a42", out=.07), on(F, 15.17, 15.23, .05, 2.9, "#5a4a42", out=.07)] + slope(8.9, 17.6, -.8, 0, 3.1, 3.4, "#a09a8c", over=(0, 0))
    b += stack(11.4, 1.5, 4.9, 6.6, rust, .45, .45, pattern="brick") + [slab(14.0, 14.12, 1.2, 1.32, 4.9, 5.7, dark)] + lit(L, [(3.0, 1.0, 1.4, 2.4, 2)], WHITE) + lit(R, [(3.0, 1.0, 1.4, 2.4, 2)], WHITE) + windows(B, 4, 19.1, 1.4, 1.6, 2.6, WHITE) + clump(9.4, -9.0, 4.4, 1.8, "#6d9a48", "#7daa55") + clump(14.6, -9.6, 4.6, 1.8, "#5d8a3c", "#6d9a48") + tree(20.6, -5.0, 4.6, .8, 6.2, ("#6d9a48", "#7daa55", "#5d8a3c"))
    put("439594757", "Stary warsztat pod wielką połacią blachy, ul. Przemysłowa 21", "a long dark workshop whose pale roof of old seamed sheet is as tall as its walls: a strip of small panes under a little lean-to roof, a wide awning over two dark gates, a slim brick chimney. Bushes and parked cars hide the right half of the front, so its gates are guessed, like the ends and the back.",
        [23.0007142, 53.8423875], 19.1, 5.8, colors(wood, sheet, WHITE, "#4a3c35", door=dark, chimney=rust), b, cap=[2, 18, 1, 5], seen="the roof and the left half of the front")

    put = writer(street, "ulica Rysia", "2012-07")
    pine, joint, old, tin, orange, dark = "#c99a62", "#b58650", ("#8f877d", "#7f776d", "#9f978b", "#736b62"), "#8f8f8c", "#b5562f", "#3a322d"
    F, M, L, R, B = wall(4.6), wall(4.7, .15, 4.7), ((0, 3.7), (0, 0)), side(11.6, 7.3), back(11.6, 7.3, 4.7)
    b = pent(0, 4.6, 0, 3.7, 2.15, 2.7, old[1], tin, "#a3a09a", over=(0, .4), step=.5) + [across(4.7, 9.4, [(.15, LOW), (7.3, LOW), (7.3, 3.0), (.15, 2.95)], pine), slab(9.4, 11.6, 7.15, 7.3, LOW, 3.0, orange), slab(9.4, 9.55, 3.7, 7.3, LOW, 3.0, orange), slab(11.45, 11.6, 2.6, 7.2, LOW, 3.0, orange)] + slope(4.4, 11.9, -.35, 7.6, 2.95, 3.12, "#8a5a38", over=(0, 0), thick=.18)
    b += planks(F, 0, 4.6, .05, 2.05, old, ragged=.12) + planks(L, 0, 3.7, .05, (2.6, 2.1), old, ragged=.1) + [on(F, 1.6, 2.5, .05, 1.8, "#5f5850", out=.07)] + joints(M, 0, 4.7, [.3 + .28 * k for k in range(10)], joint, .02, .025) + lit(M, [(.95, .95, 2.25, 2.7, 1), (2.1, .95, 2.25, 2.7, 1), (3.3, .95, 2.25, 2.7, 1)], "#a8773f", out=.05)
    b += [slab(t, t + .16, d, d + .16, 0, 2.95, orange) for t, d in ((9.4, .15), (11.4, .15))] + [on(R, 2.6, 7.3, .3 + .4 * k, .32 + .4 * k, "#9c4726", out=.02) for k in range(7)] + [slab(10.0, 11.2, 5.8, 6.8, 0, 1.3, "#a08058")] + leaf(B, 2.0, 1.0, .05, 2.1, dark) + lit(B, [(4.6, 1.2, 1.3, 2.2, 2)], "#a8773f")
    b += clump(6.4, -1.4, 1.6, .9, "#a59a88", "#8f8676") + [q for k in range(5) for q in clump(.4 + 2.2 * k, -5.0 - .2 * k, 2.2, .7, "#5d7a48", "#6d8a55")]
    put("gugik-762533-670487", "Szopa ze starych i nowych desek, ul. Rysia", "a yard building of two ages: an old shed of grey ragged planks under a rusty sheet at the left, and beside it a new workshop of fresh pine boards with three small windows in a row, open at the right under a flat roof with orange-stained boards. July 2012 is the only date; the survey of 2025 finds the same roofs. The back is guessed.",
        [22.9912539, 53.8325224], 11.6, 7.3, colors(pine, "#8a5a38", "#a8773f", old[1], door=dark), b, cap=[5, 9, 4.2, 7], seen="the front and the right end")

    put = writer(street, "ulica Sarnia", "2024-09")
    cream, block, felt, dark, tin, brown = "#e6dcc8", "#d5d2c8", "#5a4c46", "#3f322c", "#8a7a70", "#6a5a50"
    F, R, L, B = wall(5.0), side(5.0, 14.8), left(15.1), back(5.0, 14.9)
    b = [body([(0, LOW), (5.0, LOW), (5.0, 2.55), (0, 2.6)], 0, 3.9, cream), body([(0, LOW), (5.0, LOW), (5.0, 3.05), (0, 4.0)], 3.9, 11.0, cream), slab(0, .15, 11.0, 14.8, LOW, 3.9, block), slab(0, 5.0, 14.7, 14.85, LOW, 3.0, brown)]
    b += slope(-.25, 5.25, -.4, 4.0, 1.95, 2.9, tin, "#7a6a60", over=(0, 0), step=.4) + slope(-.25, 5.6, 3.9, 15.1, 4.05, 2.95, felt, axis="t", over=(0, 0), thick=.16) + [face(wall(5.0, 3.9), [(0, 2.8), (5.0, 2.8), (5.0, 3.0), (0, 3.95)], block, out=.02)] + blockwork(wall(5.0, 3.9), 0, 5.0, 2.85, 3.1, "#b5b1a6", .25, .5, .035)
    b += [on(R, 1.3, 3.8, .05, 1.95, dark, out=.05)] + [on(R, a, a + .05, .05, 1.95, "#5a463c", out=.07) for a in (1.9, 2.52, 3.15)] + lit(R, [(5.2, .42, .9, 1.85, 1), (8.1, .75, .95, 1.8, 1), (8.9, .7, 2.3, 2.85, 1)], dark) + [on(R, 5.9, 6.9, .05, 1.95, dark, out=.05), on(R, 9.4, 10.8, .05, 1.95, dark, out=.05)] + [slab(.5, 4.2, 11.6 + .5 * k, 12.06 + .5 * k, .05 + .32 * j, .35 + .32 * j, ("#a8784c", "#8f6440", "#bd9060")[(k + j) % 3]) for k in range(6) for j in range(6)] + [slab(4.9, 5.05, d, d + .15, 0, 2.95, dark) for d in (11.1, 14.6)]
    b += lit(F, [(1.6, 1.0, .9, 1.7, 2)], WHITE) + lit(L, [(4.8, 1.2, 2.3, 3.1, 2)], WHITE) + lit(B, [(2.5, 1.2, 1.6, 2.4, 2)], WHITE) + clump(3.6, -1.0, 1.9, 2.2, "#3f5a34", "#4a673c") + clump(-2.4, -5.6, 3.0, 2.4, "#7d9a40", "#6d8a38") + clump(5.6, -1.2, 1.4, .9, "#c9a83c", "#6d8a3c")
    put("440236627", "Rząd komórek z ciemnymi drzwiami, ul. Sarnia 6", "a long cream outbuilding in two steps: a low garage under ribbed sheet and behind it a higher part under one flat slope, with a row of dark plank doors and slit windows along the drive and an open bay stacked with firewood at the end. The far side and the back are guessed.",
        [23.0011658, 53.8372474], 5.0, 15.1, colors(cream, felt, WHITE, "#c4b9a4", door=dark), b, cap=[1, 4, 4.5, 14], seen="the end and the side along the drive")

    pine, tones, tile, rib, dark, brick = "#a8703f", ("#b07845", "#a06a3a", "#b9824e"), "#7a4038", "#6a3630", "#5a3a2c", "#8a4a3c"
    F, L, R, B = wall(8.2), left(10.2), side(8.2, 10.2), back(8.2, 10.2)
    b = gable(0, 8.2, 0, 10.2, 3.2, 3.85, 3.2, 4.2, pine, tile, rib, f=.3, k=.3, l=.35, r=.35, step=.4) + levels(F, 0, 8.2, .1, 3.15, tones, wide=.2) + levels(R, 0, 10.2, .1, 3.15, tones, wide=.2) + levels(L, 0, 10.2, .1, 3.15, tones, wide=.2) + levels(B, 0, 8.2, .1, 3.15, ("#8a5a3a", "#7f5234", "#956342"), wide=.2)
    b += leaf(B, 5.4, .95, .1, 2.1, dark, "#6f4630", ((.15, .85, .5, .9),)) + lit(B, [(2.4, 1.0, 1.1, 2.1, 2)], WHITE, out=.06) + lit(R, [(3.0, 1.1, 1.1, 2.1, 2), (7.2, 1.1, 1.1, 2.1, 2)], WHITE, out=.06) + lit(L, [(3.0, 1.1, 1.1, 2.1, 2), (7.2, 1.1, 1.1, 2.1, 2)], WHITE, out=.06) + lit(F, [(1.9, 1.1, 1.1, 2.1, 2)], WHITE, out=.06) + stack(5.4, 8.2, 3.6, 4.9, brick, .55, .5, pattern="brick")
    b += tree(-.6, -4.6, 3.6, .7, 4.0, ("#7d8a44", "#8a964c", "#6d7a3c")) + tree(11.0, -5.6, 3.6, .8, 4.2, ("#7d8a44", "#8a964c", "#6d7a3c")) + thujas((5.6, -2.4), (10.8, -3.2), 5, .8, 1.5) + thujas((9.6, 13.4), (4.6, 14.6), 7, .8, 1.9)
    put("440236596", "Drewniana pracownia na tyłach, ul. Sarnia i Waryńskiego", "a low building clad in warm level boards under a flat gable of dark red sheet, seen between trees from Sarnia and past a timber house from Waryńskiego, where it shows a dark door. Trees hide the left half of the front, whose window is guessed like those of the long sides.",
        [23.0013324, 53.8377364], 8.2, 10.2, colors(pine, tile, WHITE, "#8a5a3a", door=dark, chimney=brick), b, cap=[1, 7, 1, 9], seen="the right half of the front and part of the back")

    put = writer(street, "Szosa do Sejn", "2026-05")
    white, band, grey, blue, rail = "#e5e3dc", "#b9b9b6", "#a59f94", "#8aa0ac", "#8a9092"
    F, L, R, B = wall(15.8), left(12.1), side(15.8, 12.1), back(15.8, 12.1)
    b = [slab(0, 15.8, 0, 12.1, LOW, 7.3, white), slab(.3, 15.5, .3, 11.8, 7.3, 7.42, "#8f8a85"), slab(-.02, .4, -.12, 12.1, 0, 7.9, white), slab(15.4, 15.82, -.12, 12.1, 0, 7.9, white), slab(.4, 15.4, -.22, .3, 7.05, 7.3, blue), slab(-.06, .44, -.16, 12.14, 7.9, 7.98, "#8a9296"), slab(15.36, 15.86, -.16, 12.14, 7.9, 7.98, "#8a9296")]
    b += [on(F, .5, 15.3, y - .05, y + 1.45, band, out=.02) for y in (2.2, 5.1)] + [on(F, a, z, y - .07, y + 1.47, white, out=.03) for y in (2.2, 5.1) for a, z in ((.5, .62), (15.2, 15.3))] + foot((F, L, R), 1.0, grey) + [on(F, s, s + .06, 5.05, 6.55, "#cfcfcb", out=.035) for s in (3.4, 6.6, 9.6, 12.7)]
    b += lit(F, [(1.75, 2.0, 5.15, 6.5, 3), (5.0, 1.85, 5.15, 6.5, 3), (8.0, 2.1, 5.15, 6.5, 3), (11.0, 2.2, 5.15, 6.5, 3), (14.1, 2.3, 5.15, 6.5, 4), (1.75, 2.0, 2.25, 3.55, 3), (5.0, 1.85, 2.25, 3.55, 3), (11.0, 2.2, 2.25, 3.55, 3), (14.1, 2.3, 2.25, 3.55, 4)], WHITE, sill="#9aa0a2") + leaf(F, 8.1, 2.0, 1.15, 3.7, "#7a868c", WHITE, ((.04, .33, .06, .94), (.37, .63, .06, .94), (.67, .96, .06, .94)))
    b += [slab(6.4, 10.0, -1.7, 0, 0, 1.1, grey), slab(6.2, 10.0, -1.9, 0, 3.95, 4.1, "#8f8a85"), slab(6.25, 6.33, -1.85, -1.77, 1.1, 3.95, rail), slab(9.85, 9.93, -1.85, -1.77, 1.1, 3.95, rail)] + steps(4.6, 6.4, -1.6, -.2, 1.1, 6, grey) + grid(((6.4, -1.65), (10.0, -1.65)), 0, 3.6, 1.1, .9, "iron", rail) + lit(F, [(11.3, 2.6, .1, .6, 3), (14.2, 1.8, .1, .6, 2), (1.8, 1.8, .1, .6, 2)], "#8a8f92", out=.05)
    b += lit(R, [(3.4, 1.4, 5.2, 6.5, 2), (8.4, 1.4, 5.2, 6.5, 2)], WHITE) + lit(L, [(3.4, 1.4, 5.2, 6.5, 2), (8.4, 1.4, 5.2, 6.5, 2)], WHITE) + [q for y in (2.25, 5.15) for q in windows(B, 5, 15.0, 2.0, y, y + 1.35, WHITE, 3)] + stack(3.0, 6.0, 7.3, 8.2, "#7a7570", 1.2, .6) + stack(12.2, 6.0, 7.3, 8.2, "#7a7570", 1.2, .6) + dish(2.6, .4, 8.0, .35) + [slab(9.0, 9.08, 7.0, 7.08, 7.3, 11.6, "#8a4a40")]
    b += tree(-4.0, 1.0, 6.0, .8, 9.4, ("#7daa3c", "#8bb84a", "#6d9a34")) + clump(4.6, -4.2, 2.2, 2.4, "#8a9a5a", "#7d9048") + clump(1.0, -5.0, 2.8, 2.4, "#6d8a48", "#5d7a3c") + clump(18.0, 1.0, 3.6, 4.4, "#7daa3c", "#6d9a34") + clump(18.4, 6.0, 3.6, 4.4, "#6d9a34", "#7daa3c")
    put("384184312", "Biurowiec przy Szosie do Sejn, Przewięź 6", "a flat-roofed office building of two floors from the sixties or seventies set in the pine wood: long bands of windows joined by grey strips between two upright end walls, a glazed door under a thin canopy, a grey basement. The sign over the door is left out. The bushes hide the right end wall, whose windows are guessed, like the left one and the back.",
        [23.0935234, 53.8686022], 15.8, 12.1, colors(white, "#8f8a85", WHITE, grey, door="#7a868c", chimney="#7a7570"), b, cap=[1, 14.8, 1, 11], seen="the front and the top of the right end")

    put = writer(street, "ulica Wrzosowa and ulica Jasna", "2013-05")
    grey, tile, rib, trim, oak, brick = "#d2d1cb", "#5f7a40", "#526b36", "#3f5a34", "#a8743c", "#8a5a44"
    F, M, S, R, B, L, W = wall(3.5, 0, 5.0), wall(2.9, 2.4, 8.4), wall(4.9, 2.2), side(11.3, 14.5), back(11.3, 14.5, 4.2), ((0, 6.9), (0, 2.2)), ((4.2, 14.5), (4.2, 6.9))
    b = [body([(5.0, LOW), (8.5, LOW), (8.5, 4.9), (6.75, 6.45), (5.0, 4.9)], 0, 8.0, grey), body([(4.2, LOW), (11.3, LOW), (11.3, 5.0), (7.2, 7.9), (4.2, 5.0)], 5.0, 14.5, grey), across(0, 5.2, [(2.2, LOW), (6.9, LOW), (6.9, 4.9), (4.9, 7.15), (2.2, 4.2)], grey), across(5.0, 11.3, [(2.4, LOW), (7.4, LOW), (7.4, 4.5), (4.9, 7.15), (2.4, 4.4)], grey), slab(1.0, 4.3, 6.8, 9.2, LOW, 4.0, grey)]
    b += slope(3.6, 7.2, 5.4, 15.1, 4.45, 8.0, tile, rib, axis="t", over=(0, 0), step=.35, thick=.12) + slope(7.2, 11.9, 5.4, 15.1, 8.0, 4.6, tile, rib, axis="t", over=(0, 0), step=.35, thick=.12)
    b += slope(8.5, 10.4, .4, 4.9, 2.35, 7.25, tile, rib, over=(0, 0), step=.35, thick=.12) + slope(6.8, 8.5, 2.6, 4.9, 4.75, 7.25, tile, rib, over=(0, 0), step=.35, thick=.12) + slope(10.4, 11.9, 1.7, 4.9, 3.77, 7.25, tile, rib, over=(0, 0), step=.35, thick=.12) + slope(11.0, 11.9, 4.9, 8.0, 7.25, 3.9, tile, rib, over=(0, 0), step=.35, thick=.12)
    b += slope(4.4, 6.75, -.5, 4.6, 4.3, 6.6, tile, rib, axis="t", over=(0, 0), step=.35, thick=.12) + slope(6.75, 9.1, -.5, 4.6, 6.6, 4.3, tile, rib, axis="t", over=(0, 0), step=.35, thick=.12) + slope(-.4, 6.0, 1.7, 4.9, 3.75, 7.25, tile, rib, over=(0, 0), step=.35, thick=.12) + slope(-.4, 6.0, 4.9, 7.6, 7.25, 4.2, tile, rib, over=(0, 0), step=.35, thick=.12) + slope(.6, 4.4, 6.8, 9.6, 5.0, 3.8, tile, rib, over=(0, 0), step=.35, thick=.12)
    b += slope(11.9, 11.98, 1.7, 4.9, 3.6, 7.07, trim, over=(0, 0), thick=.28) + slope(11.9, 11.98, 4.9, 8.0, 7.07, 3.72, trim, over=(0, 0), thick=.28)
    b += slope(4.35, 6.75, -.58, -.5, 4.1, 6.42, trim, axis="t", over=(0, 0), thick=.28) + slope(6.75, 9.15, -.58, -.5, 6.42, 4.1, trim, axis="t", over=(0, 0), thick=.28) + slope(3.55, 7.2, 15.1, 15.18, 4.25, 7.82, trim, axis="t", over=(0, 0), thick=.28) + slope(7.2, 11.95, 15.1, 15.18, 7.82, 4.4, trim, axis="t", over=(0, 0), thick=.28)
    b += [face(F, [(1.0, 3.6), (2.5, 3.6), (2.5, 4.4), (1.75, 5.45), (1.0, 4.4)], WHITE, out=.03), face(F, [(1.08, 3.68), (2.42, 3.68), (2.42, 4.38), (1.75, 5.3), (1.08, 4.38)], "#5a6a72", out=.045), on(F, 1.72, 1.78, 3.68, 5.3, WHITE, out=.055)] + lit(F, [(2.35, .65, 1.4, 2.45, 1)], WHITE) + leaf(M, .5, .8, .35, 2.25, oak, WHITE) + lit(M, [(1.7, 1.15, 1.25, 2.4, 2)], WHITE) + [slab(8.5, 10.0, 1.2, 2.4, 0, .35, "#a59f94")]
    b += [body([(1.4, 4.0), (3.4, 4.0), (3.4, 5.3), (2.4, 6.4), (1.4, 5.3)], 1.6, 4.4, grey)] + slope(.9, 2.4, 1.2, 4.2, 5.0, 6.55, tile, axis="t", over=(0, 0)) + slope(2.4, 3.9, 1.2, 4.2, 6.55, 5.0, tile, axis="t", over=(0, 0)) + lit(wall(2.0, 1.6, 1.4), [(1.0, .9, 4.2, 5.2, 1)], WHITE) + [slab(1.0, 3.9, 1.1, 2.2, 3.4, 3.55, "#8a7a68")] + leaf(S, 2.4, 1.6, .2, 2.3, "#8a939a", WHITE, ((.05, .47, .05, .95), (.53, .95, .05, .95)))
    b += lit(R, [(4.1, 1.0, 3.0, 4.4, 1), (8.4, 1.2, 1.1, 2.4, 2), (12.0, 1.2, 1.1, 2.4, 2)], WHITE) + lit(B, [(2.6, 1.05, 4.7, 6.1, 1), (4.9, 1.05, 4.7, 6.1, 1), (2.2, 1.4, 1.0, 2.3, 2), (5.2, 1.4, 1.0, 2.3, 2)], WHITE) + [face(B, [(3.75 + .33 * x, 7.0 + .33 * y) for x, y in ((0, -1), (.7, -.7), (1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7))], "#6a8a9a", out=.04)] + lit(L, [(2.35, 1.3, 1.0, 2.3, 2), (2.35, 1.1, 4.6, 5.8, 2)], WHITE) + lit(W, [(3.0, 1.2, 1.1, 2.3, 2)], WHITE)
    b += stack(8.4, 5.0, 6.9, 8.3, brick, .7, .5, pattern="brick") + stack(7.2, 8.6, 7.7, 9.2, brick, 1.2, .5, pattern="brick") + pipes([(8.55, 2.3), (5.05, -.1)], 3.8, trim) + clump(3.0, -2.2, 2.4, .6, "#6d9a3c", "#7daa48") + clump(9.6, -4.6, 1.6, .7, "#7daa3c", "#6d9a34")
    put("440236380", "Dom o wielu zielonych szczytach, ul. Wrzosowa 10", "a pale grey house under green tiles that breaks into gables on every side: a narrow projecting one with a pointed window, a long roof along the street with a tall gable at the right, a wing with a dormer over a balcony, a slope that runs down over the door. Jasna shows its rear gable with two windows and a round one. Street View knows it from 2012 and 2013 only, and blurs the garden at its right; the right and left sides are partly guessed.",
        [22.9659483, 53.8514088], 11.3, 14.5, colors(grey, tile, WHITE, "#b5b2aa", door=oak, chimney=brick), b, cap=[5, 10.5, 3, 13.5], seen="the front and the upper part of the back")

    put = writer(street, "ulica Wspólna and ulica Makowa", "2024-08")
    drab, edge, brown, plank, wood = "#b3a69c", "#5a4c46", "#5a423a", "#6a3f34", ("#a8845c", "#8f6c48", "#bd9a70")
    F, L, R, B = wall(6.4), left(11.4), side(6.4, 11.4), back(6.4, 11.4)
    b = [slab(0, 6.4, 5.3, 11.4, LOW, 2.7, drab), body([(0, 2.6), (6.4, 2.6), (6.4, 3.3), (0, 2.65)], 5.3, 11.4, drab), slab(0, .15, 0, 5.4, LOW, 2.6, brown), slab(6.25, 6.4, 0, 5.4, LOW, 3.2, brown)] + slope(-.3, 6.7, -.4, 11.7, 2.6, 3.32, edge, axis="t", over=(0, 0), thick=.24) + [slab(t, t + .16, 0, .16, 0, 2.7 + .1 * t, edge) for t in (0, 2.1, 4.3, 6.24)]
    b += [slab(.5 + .5 * k, .96 + .5 * k, 1.0, 2.6, .05 + .32 * j, .35 + .32 * j, wood[(k + 2 * j) % 3]) for k in range(11) for j in range(5 + (k > 4))] + [slab(.4, 4.2, .8, 2.7, 1.5, 2.0, "#2f3440")] + [on(R, 0, 5.3, 1.5, 3.05, "#7a5f54", out=.04), on(R, 0, 5.3, .0, 1.5, "#4a3832", out=.05)]
    b += lit(R, [(8.4, 1.0, 1.6, 2.3, 2)], WHITE) + leaf(L, 4.2, 1.0, .05, 2.1, brown) + lit(L, [(2.0, 1.0, 1.2, 2.0, 2)], WHITE) + lit(B, [(2.0, 1.0, 1.4, 2.2, 2), (4.6, 1.0, 1.4, 2.2, 2)], WHITE)
    b += lane((-1.0, -4.2), (6.4, -4.0), "slats", plank, None, None, 1.5, 1.85) + [q for k in range(5) for q in cypress(-6.4 + 1.5 * k, -5.4, 1.4, 3.0 + .25 * (k % 3), ("#4f7a34", "#5d8a40", "#456d2e"))] + clump(7.6, 8.8, 1.8, 1.6, "#5d6a4a", "#6d7a55")
    put("440049865", "Drewutnia i garaż na rogu ul. Wspólnej i Makowej", "a flat-roofed woodshed and store: an open front full of split logs under a dark sheet, a deep dark roof edge that climbs to the right, brown boards and then drab render along the side towards the garden; before it a screen of red-brown level slats and a row of thujas. The left side and the back are guessed.",
        [22.9781620, 53.8290115], 6.4, 11.4, colors(drab, edge, WHITE, "#a0948a", door=brown), b, cap=[1, 5.5, 5.8, 11], seen="the front and the right side")

    put = writer(street, "ulica Zakole", "2012-07")
    peach, tile, rib, dark, brick = "#d8a274", "#2f5a3c", "#264d32", "#25352a", "#7a3a34"
    F, L, R, B = wall(9.9), left(7.9), side(9.9, 7.9), back(9.9, 7.9)
    b = [across(0, 9.9, [(0, LOW), (7.9, LOW), (7.9, 4.05), (4.0, 7.5), (0, 4.05)], peach)] + slope(-.4, 3.0, -.6, 4.0, 3.5, 7.6, tile, rib, over=(0, 0), step=.35, thick=.13) + slope(6.55, 10.3, -.6, 4.0, 3.5, 7.6, tile, rib, over=(0, 0), step=.35, thick=.13) + slope(3.0, 6.55, 1.4, 4.0, 5.28, 7.6, tile, over=(0, 0), thick=.13) + slope(-.4, 10.3, 4.0, 8.5, 7.6, 3.55, tile, rib, over=(0, 0), step=.35, thick=.13)
    b += [body([(3.15, 3.5), (6.4, 3.5), (6.4, 5.45), (4.78, 6.75), (3.15, 5.45)], -.02, 3.2, peach)] + slope(2.6, 4.78, -.55, 3.4, 5.1, 6.9, tile, rib, axis="t", over=(0, 0), step=.35, thick=.12) + slope(4.78, 6.95, -.55, 3.4, 6.9, 5.1, tile, rib, axis="t", over=(0, 0), step=.35, thick=.12) + slope(2.55, 4.78, -.63, -.55, 4.92, 6.72, dark, axis="t", over=(0, 0), thick=.26) + slope(4.78, 7.0, -.63, -.55, 6.72, 4.92, dark, axis="t", over=(0, 0), thick=.26)
    b += slope(-.48, -.4, -.6, 4.0, 3.32, 7.42, dark, over=(0, 0), thick=.28) + slope(-.48, -.4, 4.0, 8.5, 7.42, 3.37, dark, over=(0, 0), thick=.28) + slope(10.3, 10.38, -.6, 4.0, 3.32, 7.42, dark, over=(0, 0), thick=.28) + slope(10.3, 10.38, 4.0, 8.5, 7.42, 3.37, dark, over=(0, 0), thick=.28) + pipes([(.05, -.1), (9.85, -.1)], 3.6, dark)
    b += lit(F, [(3.53, .8, 1.05, 2.45, 1), (7.3, 1.4, 1.0, 2.42, 3), (4.83, 1.05, 4.15, 5.45, 2)], WHITE, sill="#d9d6ce") + lit(L, [(2.2, .75, 4.35, 5.5, 1), (4.0, .8, 4.35, 5.6, 1), (5.9, .75, 4.35, 5.5, 1), (1.5, .75, 1.15, 2.4, 1), (5.9, .75, 1.1, 2.45, 1)], WHITE) + lit(R, [(4.2, 1.35, 4.35, 5.6, 2), (2.7, 1.25, 1.05, 2.4, 2), (6.0, .85, 1.1, 2.35, 1)], WHITE)
    b += lit(B, [(2.2, 1.2, 1.0, 2.4, 2), (5.0, 1.8, .15, 2.4, 2), (7.8, 1.0, 1.0, 2.4, 1)], WHITE) + stack(2.4, 3.9, 7.1, 8.3, brick, 1.1, .55, pattern="brick") + clump(4.0, -1.4, 2.6, .7, "#6d8a48", "#7d9a55") + clump(12.8, -2.4, 2.2, 1.0, "#5d7a48", "#6d8a48")
    put("1106005771", "Brzoskwiniowy dom z zielonym dachem, ul. Zakole 25", "a small peach-coloured house alone in a meadow: a bottle-green tiled roof cut open by a wall gable that rises straight from the front with one window, plain white windows on all sides, three little ones over two in the left gable. July 2012 is the only date; the survey of 2025 finds the same roof. The back is guessed.",
        [22.9546656, 53.8482233], 9.9, 7.9, colors(peach, tile, WHITE, "#c4906a", chimney=brick), b, cap=[1, 9, 1, 7], seen="the front and both gables")


PARTS = (zygmuntowska, zurawia, wilcza, letniskowa, jeziorna, jagodowa, nowomiejska, ramotowskiego, glinki, mysliwska, westerplatte, borki, wybickiego, masztowa, sarnia,)
