"""Buildings that took their look from the generic recipe, read off Street View (round twenty-five): Sajenek by the lake, Zielona, Perstuńska and the
yards behind Obrońców Westerplatte. Every building was looked at and carries its own colours, openings, roof, yard and fence, on each side that a
street shows. The plans from the map, the eaves, ridges and slopes from the GUGiK surface model; places along the walls were read off the
panoramas, with the camera fitted to the mapped corners. Walls that were not seen are guessed and say so."""
from math import cos, pi, sin

from market import dates as _dates
from schematy8 import WHITE, slab
from schematy11 import on
from schematy12 import colors, flat, sheet, unlined, wedge
from schematy13 import face
from schematy15 import MONTHS, body, flight, pitch, rubble, streets
from schematy16 import dish, lane, pots, side, spruce, thujas
from schematy17 import clump, tree
from schematy18 import grid, hedge, leaves, left, saddle
from schematy19 import flank, gablet, steps
from schematy20 import cypress, hipblocks, seams, settle, villa
from schematy21 import jerkin, net, tiled
from schematy23 import clear, gabled, joints, ribbed
from schematy24 import blockwork, grained, gutter, hedge_in, leaf, lid, lit, ring, trellis, wall

MONTHS.setdefault("2019-06", "June 2019")

DATES = {
}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def houses(street):
    """The writer of `streets` for a house that stands free: the mapped walls up to `eave` under a flat lid, everything above them drawn as blocks."""
    def put(way, name, what, anchor, w, depth, cols, eave, blocks, *, cap=None, **more):
        street(way, name, what, anchor, w, depth, cols, eave, [flat(cap or [.2, w - .2, .2, depth - .2], cols["roof"], eave + .02)], blocks, party=False, outer=(), over=.02, **more)
    return put


def foot(lines, high, color, out=.03, **more):
    """The base of a house: a band of another colour round the given walls, each named by its line."""
    return [on(q, 0, ((q[1][0] - q[0][0]) ** 2 + (q[1][1] - q[0][1]) ** 2) ** .5, -.1, high, color, out=out, **more) for q in lines]


def entries(h):
    out = []
    street = streets(out, DATES)
    sajenek_lake(street)
    sajenek_wood(street)
    zielona_odd(street)
    zielona_even(street)
    perstunska_west(street)
    perstunska_east(street)
    yards(street)
    yards_far(street)
    deszczowa(street)
    for e in unlined(out):
        e["params"]["blocks"] = settle(clear(e["params"]["blocks"], e["params"]["colors"]))
    return out


DATES.update({
    "896749921": (1960, 1972, "two-storey house of rendered blocks under a low hipped roof"),
    "896749919": (1970, 1985, "garage and workshop built on to one another"),
    "896749920": (1948, 1965, "boarded barn"),
    "896749916": (1950, 1965, "timber house with a glazed veranda"),
    "896760709": (2011, 2013, "new house still without a garden in May 2013"),
    "896760707": (1965, 1980, "house with a clipped gable"),
    "896760706": (1968, 1980, "two-storey cube house"),
    "896774558": (1950, 1970, "boarded barn turned into a cottage"),
    "896774557": (1995, 2010, "timber house with a pair of arched porches"),
    "896785837": (1985, 2000, "house of white brick with a loggia in the gable"),
    "896785822": (1980, 1995, "timber house under a mansard roof"),
    "896785826": (1998, 2010, "house under a red tiled roof"),
})


def sajenek_lake(street):
    """The side of the lake, from the grey house on the lawn to the red fence by the forest."""
    may = houses(street("ulica Sajenek", "2013-05"))
    # the grey house on the lawn
    ash, slate, pane = "#a59c8e", "#8f887e", "#e4e2da"
    F, R, L = wall(13.6), side(13.6, 9.6), left(9.6)
    b = villa(0, 13.6, 0, 9.6, 6.35, 8.75, slate, over=.45) + foot((F, R, L), .42, "#837b70") + gutter(13.6, 0, 6.2, "#6d5a4c", .45, (.05, 13.55, 6.35))
    b += lit(F, [(2.86, 1.4, 4.26, 5.84, 3), (2.9, 1.4, 1.4, 2.9, 3)], pane) + lit(F, [(7.95, 1.05, 4.26, 5.84, 2), (10.62, 1.5, 4.26, 5.88, 4)], "#b5a78c") + lit(F, [(7.98, 1.0, 1.28, 2.94, 2)], "#7f8a7a") + lit(F, [(10.64, 1.5, 1.25, 2.88, 4)], "#c5d8cc")
    b += [q for a, z, y in ((2.86, 1.4, 4.26), (2.9, 1.4, 1.4), (7.95, 1.05, 4.26), (7.98, 1.0, 1.28), (10.62, 1.5, 4.26), (10.64, 1.5, 1.25)) for q in (on(F, a - z / 2 - .1, a + z / 2 + .1, y - .15, y - .06, "#8d8578", out=.12),)]
    b += leaf(F, 5.6, 1.1, .6, 2.95, "#5a2c30", "#8a8278", ((.18, .44, .5, .9), (.56, .82, .5, .9))) + steps(4.7, 6.5, -1.1, 0, .58, 4, "#8a8278") + lit(R, [(2.6, 1.35, 4.26, 5.84, 3), (6.9, 1.35, 4.26, 5.84, 3), (2.6, 1.35, 1.35, 2.9, 3)], pane) + lit(L, [(3.0, 1.35, 4.26, 5.84, 3), (6.6, 1.35, 1.35, 2.9, 3)], pane)
    b += [slab(5.2, 5.75, 4.5, 5.1, 8.2, 9.3, "#8a4a38", pattern="brick"), slab(8.4, 9.15, 4.4, 5.1, 8.2, 9.45, "#5a5650"), slab(8.3, 9.25, 4.3, 5.2, 9.45, 9.55, "#4a4744"), on(F, 0, 6.3, 3.72, 3.78, "#8f8678", out=.02), on(F, 4.05, 4.09, .5, 3.7, "#5a5248", out=.05)]
    b += hedge(-6.0, 5.0, -15.2, 1.2, 0, 1.0) + hedge(8.6, 24.0, -15.2, 1.2, 0, 1.0) + lane((5.2, -14.7), (8.4, -14.7), "pales", "#7a5a3c", "#7a5a3c", None, 1.25, 1.6, wide=.18) + tree(-3.4, 1.5, 4.2, .6, 4.6, ("#7d9a48", "#6d8c3e", "#8aa652")) + spruce(20.0, -5.5, 3.6, 5.6, "#5f7a44") + spruce(6.6, -11.8, 1.2, 3.0, "#8a9058")
    may("896749921", "Szary dom na łące nad jeziorem, ul. Sajenek", "a plain two-storey house in bare grey render under a low hipped roof: old timber windows, each of another colour, with three or four upright lights, a wine-red door on a few steps, stains and thin cracks between the floors; a wide lawn runs down to the lake behind a hedge.",
        [23.0945320, 53.8369224], 13.6, 9.6, colors(ash, slate, pane, "#837b70", chimney="#8a4a38"), 6.3, b, seen="the front and, from farther along the road, both ends")
    # garage and workshop
    mint, lime, wine, board = "#b9d3c4", "#cfdcc5", "#8a2c38", "#5a5a46"
    G, F, L = ((0, .4), (5.9, .1)), ((5.9, 0), (11.5, 0)), ((.6, 10.1), (0, .4))
    b = [body([(5.9, 2.8), (11.5, 2.8), (11.5, 3.0), (8.7, 5.7), (5.9, 3.5)], .0, 17.0, lime), pitch(5.75, 3.4, 8.7, 5.72, -.25, 17.2, "#7a5648", .1), pitch(8.7, 5.72, 11.75, 2.82, -.25, 17.2, "#7a5648", .1), wedge(.3, 5.9, .4, 9.7, 2.6, 2.95, 3.5, mint, axis="t"), pitch(-.15, 2.94, 5.9, 3.58, .1, 9.9, "#7f6a60", .1)]
    b += [on(G, .02, 5.88, .15 * k, .15 * k + .025, "#96b3a4", out=.02) for k in range(1, 20)] + [on(G, 1.6, 4.85, .05, 2.72, "#c9e0d4", out=.04), on(G, 1.8, 4.68, .06, 1.9, wine, out=.06, pattern="timber_upright"), on(G, 3.22, 3.26, .06, 1.9, "#5a1c26", out=.08)] + lit(G, [(2.28, .58, 1.98, 2.52, 1), (2.97, .58, 1.98, 2.52, 1), (4.14, .7, 1.98, 2.52, 1)], WHITE, out=.05)
    b += [on(F, .75, 3.7, .05, 2.5, "#2e2a28", out=.03), on(F, .72, 1.3, .05, 2.5, wine, out=.07, pattern="timber_upright"), on(F, 3.2, 3.75, .05, 2.5, "#6d7a8a", out=.07, pattern="timber_upright"), on(F, 2.42, 2.84, 4.6, 5.02, "#2e2a28", out=.03), on(F, 1.9, 2.1, 2.75, 2.95, "#4a4a48", out=.12)]
    b += lane((-3.0, -10.6), (4.3, -12.1), "boards", board, None, ("#8f8a80", .25), 1.75, 2.4) + lane((4.5, -12.1), (13.4, -12.8), "boards", board, "#5a3a34", ("#8f8a80", .25), 1.8, 4.4, wide=.22) + tree(13.4, 4.2, 5.4, .8, 6.6, ("#7a9a3c", "#6d8c34", "#8aa84a")) + [slab(12.2, 16.8, -1.2, 1.6, 0, 1.0, "#6a5a48", pattern="timber"), sheet(12.0, 17.0, -1.4, 1.8, 1.1, 1.5, "#c0c6c8", thick=.06)]
    may("896749919", "Miętowy garaż z warsztatem, ul. Sajenek 31", "a garage clad in pale mint boards under a single slope, with a red gate and a row of three panes over it, against a pale green workshop with its gable to the road: a dark gateway between a red and a grey-blue leaf; firewood under corrugated sheet beside it, a high fence of dull green boards.",
        [23.0953403, 53.8370282], 11.5, 17.1, colors(lime, "#7a5648", WHITE, "#b5bfae"), 2.8, b, cap=[6.1, 11.3, .3, 16.8], low=[(-1, 5.88, -1, 11, 2.6)], seen="the front")
    # barn
    grey, moss = "#6d645a", "#8a6a50"
    F, R, L = wall(9.4), side(9.4, 9.0), left(9.0)
    b = grained(saddle(0, 9.4, 0, 4.7, 9.0, 3.0, 7.2, 2.7, 2.5, grey, moss, .4, (.25, .25)), grey, "timber_upright") + seams(-.2, 9.6, -.3, 4.7, 2.74, 7.2, "#75583f", .32)
    b += [on(F, 0, 9.4, 1.42, 1.56, "#5a5248", out=.05), on(F, 3.0, 6.6, 1.2, 1.32, "#8a8074", out=.08), on(R, 0, 9.0, 2.75, 2.92, "#8a8074", out=.06), on(R, .9, 4.2, 1.95, 2.05, "#8a8074", out=.07), on(L, 2.8, 5.8, .1, 2.6, "#5f564c", out=.05, pattern="timber_upright")] + [on(F, .3 + .37 * k, .325 + .37 * k, .1, 2.8, "#4a443c", out=.02) for k in range(25)] + leaves(3.6, 4.4, .2, 2.7)
    b += [slab(9.5, 11.6, 1.4, 5.0, 0, 1.4, "#c9ccca")] + lane((-1.4, -5.2), (11.6, -5.4), "boards", "#5f5c46", None, ("#8f8a80", .3), 1.85, 2.6) + lane((-1.5, 2.6), (-1.4, -5.1), "boards", "#5a2c28", None, None, 1.6, 2.6) + tree(-3.6, -5.0, 6.4, 3.4, 12.5, ("#6d8c44", "#7a9a50", "#5f7e3a"), "#5a4c40")
    may("896749920", "Stodoła z szarych desek, ul. Sajenek", "a barn of upright boards gone silver-grey, under a steep roof of corrugated sheets brown with moss, open lean-to timbers on the yard side and a creeper on the front; a high board fence before it and an old lime at the corner.",
        [23.0954673, 53.8371184], 9.4, 9.0, colors(grey, moss, "#8a8074", "#5a5248", door="#5f564c"), 2.6, b, walls="timber_upright", seen="the front, the side of the yard and, between the trees, the left end")
    # 27
    honey, rust, bark, lime = "#b9803f", "#8a6a52", "#4a3428", "#e6e2d8"
    F, V, R, L = wall(12.0, 2.35), ((3.0, 0), (8.5, 0)), ((11.95, 2.4), (11.95, 10.5)), ((0, 10.6), (0, 2.4))
    b = grained(saddle(0, 11.95, 2.35, 6.4, 10.55, 3.6, 7.3, 3.4, 3.2, honey, rust, .5, (.4, .4)), honey, "timber_upright") + seams(-.4, 12.3, 1.9, 6.4, 3.14, 7.25, "#765a44", .35) + [wedge(3.0, 8.5, 0, 2.4, 2.5, 2.7, 3.85, honey), sheet(2.8, 8.7, 0, 2.4, 2.75, 3.95, rust, over=.25, thick=.1)]
    b += [on(V, 0, 5.5, -.1, .55, lime, out=.03), on(V, 0, 5.5, .55, 1.5, "#c98a34", out=.03, pattern="timber"), on(V, 0, 5.5, 1.5, 2.65, bark, out=.03)] + lit(V, [(1.05, 1.75, 1.65, 2.5, 3), (2.75, 1.2, 1.65, 2.5, 2), (4.4, 1.75, 1.65, 2.5, 3)], bark, out=.05, glass="#b5b2a5") + foot((R, L), .55, lime)
    b += lit(R, [(1.5, 1.0, 1.1, 2.45, 2), (5.0, .95, 1.1, 2.45, 2), (4.0, 1.0, 4.3, 5.4, 2)], WHITE, case="#8a5a30") + lit(L, [(2.4, 1.0, 1.1, 2.45, 2), (5.8, 1.0, 1.1, 2.45, 2), (4.1, 1.0, 4.3, 5.4, 2)], WHITE, case="#8a5a30") + [on(R, 0, 8.1, 3.35, 3.55, "#8a5a30", out=.08)] + dish(5.3, .2, 5.5, .45, side(12.45, 9), "#2f2f30")
    b += [slab(11.95, 13.3, 8.3, 9.9, 0, .35, "#a5a196"), slab(13.05, 13.17, 8.35, 8.47, .3, 2.4, bark), slab(13.05, 13.17, 9.75, 9.87, .3, 2.4, bark), sheet(11.95, 13.4, 8.2, 10.0, 2.95, 2.45, rust, axis="t", over=.1, thick=.08), slab(7.2, 7.8, 6.0, 6.6, 6.6, 8.1, "#8a5040", pattern="brick")]
    b += lane((-2.0, -16.4), (18.6, -14.4), "pales", "#5a4438", "#5a4438", None, 1.15, 2.4, wide=.12) + lane((18.6, -14.4), (17.2, 5.0), "pales", "#5a4438", "#5a4438", None, 1.15, 2.4, wide=.12) + [q for t, d, y in ((3.2, -11.0, 7.0), (5.8, -11.8, 4.2), (8.8, -10.8, 7.4), (11.2, -10.6, 7.6), (14.0, -10.4, 5.0)) for q in spruce(t, d, 2.6, y, "#4d6a3c")] + tree(15.6, -.5, 4.0, .9, 4.4, ("#7d9a48", "#8aa652", "#6d8c3e"))
    may("896749916", "Drewniany dom z przeszkloną werandą, ul. Sajenek 27", "a timber house in honey-coloured boards, level on the walls and upright in the gables, under corrugated sheets: a long glazed veranda with dark frames over an orange boarded band looks to the road, white windows in plain surrounds, a small roof over the side door and a black dish; young spruces on the lawn behind brown pales.",
        [23.0959561, 53.8371315], 12.0, 13.0, colors(honey, rust, WHITE, lime, chimney="#8a5040"), 3.2, b, cap=[.2, 11.7, 2.6, 10.3], low=[(2.98, 8.52, -1, 2.34, 2.5), (8.9, 13, 10.52, 14, .05)], walls="timber", seen="the veranda between the spruces and the right end")
    # 25
    chalk, larch, zinc, coal = "#dedcd8", "#c08a5a", "#9a9d9c", "#33363a"
    F, R, L = wall(11.4), side(11.4, 11.1), left(11.1)
    b = saddle(0, 11.4, 0, 5.4, 11.1, 6.1, 11.0, 6.1, 5.5, chalk, zinc, .35, (.1, .1)) + seams(-.1, 11.5, -.3, 5.4, 5.83, 11.0, "#85898a", .5) + [on(F, 0, 11.4, 4.75, 5.55, coal, out=.03), slab(8.05, 11.36, -.09, -.02, .3, 6.0, larch, pattern="timber"), on(F, 0, 11.4, 5.98, 6.14, coal, out=.36)]
    b += lit(F, [(1.95, 2.5, 4.85, 5.42, 2), (9.7, 2.6, 4.85, 5.42, 2)], coal, out=.1, glass="#8a9a9c") + lit(F, [(9.65, 2.7, 1.7, 2.8, 2)], coal, out=.1, glass="#9fb5b8") + [on(F, 3.7, 6.0, .3, 2.8, coal, out=.04), on(F, 4.15, 4.75, .35, 2.75, "#d8b82c", out=.07), on(F, 4.85, 5.9, .35, 2.75, "#5a666c", out=.07), slab(3.0, 7.2, -1.1, 0, 3.75, 4.0, coal), slab(3.0, 7.2, -1.12, -1.02, 3.6, 4.25, coal)]
    b += [slab(-.02, .1, -.14, -.02, .1, 5.9, coal), slab(11.3, 11.42, -.16, -.04, .1, 5.9, coal), slab(3.0, 6.6, -1.7, 0, 0, .28, "#a09c94"), slab(3.4, 6.2, -2.1, -1.7, 0, .14, "#a09c94"), slab(1.6, 2.6, 5.0, 5.9, 9.8, 12.3, coal), slab(6.6, 7.3, 5.1, 5.8, 9.9, 12.1, coal)] + foot((F, L, R), .3, "#77787a")
    b += [on(R, 0, 11.1, 3.05, 5.5, larch, out=.04, pattern="timber"), face(R, [(.05, 5.5), (11.05, 5.5), (11.05, 6.0), (5.4, 10.8), (.05, 6.0)], larch, out=.04, pattern="timber")] + lit(R, [(4.6, 1.5, 5.6, 7.1, 1)], coal, out=.07) + [on(R, s - .32, s + .32, 5.55, 7.15, "#5a5e62", out=.12) for s in (3.5, 5.7)]
    b += [on(L, 0, 4.4, .3, 5.5, larch, out=.04, pattern="timber"), face(L, [(.05, 5.5), (4.4, 5.5), (4.4, 9.8), (.05, 6.0)], larch, out=.04, pattern="timber")] + lit(L, [(6.6, 1.0, .5, 6.6, 1)], coal, glass="#5a666c") + [on(L, 6.1, 7.1, y, y + .07, coal, out=.09) for y in (1.7, 2.9, 4.1, 5.3)] + lit(L, [(3.6, .55, 4.3, 5.4, 1)], coal, out=.07) + [on(L, 5.0, 5.25, 7.4, 7.7, "#8f9294", out=.05)]
    b += net((-1.0, -4.6), (9.4, -4.7), "#8f9294", high=1.3, gap=2.6) + lane((9.6, -4.8), (10.8, -4.8), "iron", "#6a3a2c", "#6a3a2c", None, 1.6, 1.2, wide=.1) + net((11.0, -4.8), (14.4, -4.9), "#8f9294", high=1.2, gap=1.7) + [slab(14.9, 15.5, -5.0, -4.6, 0, 1.0, "#c9c6be")] + [q for t in (1.0, 6.6, 8.3) for q in cypress(t, -3.4, 1.1, 1.9, ("#6d8c44", "#7a9a50", "#5f7e3a"))] + [q for k in range(5) for q in cypress(13.4, 1.0 + 1.8 * k, 2.2, 3.4, ("#7a9048", "#6a8440", "#86994e"))]
    b += [slab(3.9, 4.3, -3.9, -3.5, 0, 9.0, "#8a6a50"), *tree(4.1, -3.7, 5.2, 8.2, 13.0, ("#5f7e48", "#6d8c50", "#54723e"), "#8a6a50")[1:]]
    may("896760709", "Nowoczesny dom z modrzewia i bieli nad jeziorem, ul. Sajenek 25", "a new house with a plain steep roof of seamed grey sheet and no eaves: white render on one half, warm larch boards on the other, a dark band of windows right under the roof, a black canopy over a glazed entrance with a yellow door; the lake end is all larch with sliding shutters, the other has one window rising through two floors; a tall pine stands before the front. In the pictures the garden was still bare sand.",
        [23.0975574, 53.8381777], 11.4, 11.1, colors(chalk, zinc, coal, "#77787a", chimney=coal), 5.5, b, seen="the front and both ends; the lower part of the lake end is behind thujas")
    # 23
    ochre, wine, choco = "#c69a62", "#7a4438", "#6a4434"
    F, R, L = wall(8.3), side(8.3, 12.2), left(12.2)
    m, k = 4.15, .86
    b = [body([(0, 4.4), (8.3, 4.4), (8.3, 4.75), (5.0, 7.55), (3.3, 7.55), (0, 4.75)], 0, 12.2, ochre), pitch(-.35, 4.42, 3.3, 7.58, -.3, 12.5, wine), pitch(5.0, 7.58, 8.65, 4.42, -.3, 12.5, wine), pitch(3.3, 7.58, m, 8.3, .5, 11.7, wine), pitch(m, 8.3, 5.0, 7.58, .5, 11.7, wine), sheet(3.2, 5.1, -.3, .55, 7.6, 8.28, wine, over=0), sheet(3.2, 5.1, 11.65, 12.5, 8.28, 7.6, wine, over=0)]
    b += [body([(5.2, 5.0), (8.2, 5.0), (8.2, 7.15), (5.2, 7.6)], 2.6, 7.6, wine), pitch(4.9, 7.75, 8.6, 7.15, 2.35, 7.85, wine, .12)]
    D = ((8.2, 2.6), (8.2, 7.6))
    b += lit(D, [(1.1, .9, 5.7, 6.8, 2), (3.9, .9, 5.7, 6.8, 2)], WHITE, case=choco, wide=.09) + leaf(D, 2.5, .85, 4.75, 6.85, "#e8e4da", choco, ((.15, .85, .35, .93),)) + [slab(8.3, 9.4, 3.6, 6.8, 4.5, 4.68, choco)] + grid(((9.35, 3.6), (9.35, 6.8)), 0, 3.2, 4.68, .9, "iron", choco) + [slab(8.3, 9.35, d, d + .04, 5.5, 5.55, choco) for d in (3.62, 6.74)]
    b += lit(F, [(1.6, .75, 2.95, 4.3, 1), (3.95, .8, 5.55, 6.95, 1)], WHITE, case=choco, wide=.09) + [face(F, [(1.35, 5.45), (1.95, 5.45), (1.95, 6.0)], choco, out=.04), face(F, [(6.05, 5.45), (6.65, 5.45), (6.05, 6.0)], choco, out=.04), on(F, 0, 8.3, 4.62, 4.68, "#a97f4c", out=.03), on(F, 5.2, 5.35, 3.8, 4.05, "#5a3a30", out=.04)] + foot((F, R, L), 1.7, "#77503f")
    b += lit(R, [(1.6, .95, 2.75, 4.1, 2), (8.8, 1.2, 2.75, 4.1, 2)], WHITE, case=choco, wide=.1) + leaf(R, 4.4, .95, 1.75, 3.95, "#5a3428", choco, ((.2, .8, .5, .9),)) + lit(L, [(3.0, 1.2, 2.75, 4.1, 2), (8.6, 1.2, 2.75, 4.1, 2)], WHITE, case=choco, wide=.1) + [slab(8.3, 9.6, 3.6, 5.3, 0, 1.7, "#77503f"), slab(4.2, 4.85, 6.0, 6.6, 7.6, 8.95, "#b5a894"), slab(8.36, 8.46, .1, .2, .2, 4.6, wine)]
    b += lane((-4.6, -6.0), (1.6, -5.6), "iron", "#6a3428", "#8f8a86", ("#8f8a80", .15), 1.35, 3.1, wide=.5, cap="#a5583c") + lane((2.1, -5.5), (12.8, -5.0), "iron", "#6a3428", "#8f8a86", ("#8f8a80", .15), 1.35, 5.3, wide=.5, cap="#a5583c") + [q for t, d in ((-3.6, -1.6), (-2.0, -1.2), (-3.0, .6)) for q in cypress(t, d, 2.0, 7.0, ("#4d6e34", "#5a7a3c", "#436230"))] + clump(9.8, -1.8, 3.2, 3.0, "#7a9a48", "#6d8c3e")
    may("896760707", "Ochrowy dom ze ściętym szczytem, ul. Sajenek 23", "an ochre house whose clipped gable faces the road, on a high brown base: small half-round openings either side of the attic window, all framed in dark brown, a broad dormer with a balcony over the side entrance; concrete piers with tiled caps between wine-red bars, tall thujas at the left.",
        [23.0978746, 53.8382885], 8.3, 12.2, colors(ochre, wine, WHITE, "#77503f", chimney="#b5a894"), 4.6, b, seen="the front and the right side")
    # 21
    ash, brown, brick = "#aea598", "#6a3a30", "#b0664a"
    F, G, R, L = wall(10.1), ((1.6, 0), (10.1, 0)), side(10.1, 11.2), ((0, 11.2), (0, 5.0))
    b = saddle(0, 10.1, 0, 5.2, 11.2, 6.75, 8.0, 6.1, 5.9, ash, brick, .35, (.2, .2)) + [on(F, 1.6, 10.1, 6.55, 6.78, brown, out=.36)]
    b += lit(F, [(4.4, 1.35, 4.6, 6.1, 2), (4.58, 1.15, 1.9, 3.35, 2)], "#5a4438", case="#e2ded4", wide=.12) + leaf(F, 6.56, 1.0, 1.0, 3.3, "#6a2430", "#e2ded4") + foot((G, R, L, ((0, 5.0), (1.6, 5.0)), ((1.6, 5.0), (1.6, 0))), .95, "#8a5a4c") + flight(8.9, 7.2, 0, .98, -1.2, 0, "#a5a098", 5, "#6a4438") + [slab(5.6, 7.2, -1.2, 0, 0, .98, "#a5a098")] + grid(((5.6, -1.16), (7.2, -1.16)), 0, 1.6, .98, .9, "iron", "#6a4438")
    b += lit(R, [(2.2, .85, 4.5, 6.1, 1), (5.6, .85, 4.5, 6.1, 1), (2.2, .85, 1.8, 3.4, 1), (5.6, .85, 1.8, 3.4, 1), (9.0, .85, 4.5, 6.1, 1)], "#5a4438", case="#e2ded4", wide=.11) + [slab(9.96, 10.12, -.18, -.04, .1, 6.5, brown), on(F, 8.7, 8.95, 2.95, 3.2, "#4a4038", out=.05)]
    b += [slab(0, 1.6, 1.6, 5.0, 3.55, 3.75, "#9a958a"), slab(0, .14, 1.6, 1.74, .1, 6.2, brown), sheet(-.2, 1.6, 1.4, 5.0, 6.2, 6.7, brick, over=0)] + grid(((.03, 5.0), (.03, 1.65)), 0, 3.35, 3.75, .95, "boards", "#5a4030") + grid(((.05, 1.63), (1.6, 1.63)), 0, 1.55, 3.75, .95, "boards", "#5a4030")
    b += [slab(4.4, 5.2, 4.8, 5.4, 7.6, 9.0, "#a58a74"), slab(7.0, 7.9, 4.8, 5.4, 7.6, 9.1, "#a58a74")] + dish(1.75, .0, 5.3, .3) + lane((-4.0, -14.4), (7.0, -12.6), "iron", "#7a3a30", "#7a3a30", None, 1.2, 2.6, wide=.1) + lane((7.2, -12.5), (10.0, -12.0), "rays", "#7a3a30", "#7a3a30", None, 1.35, 1.4, wide=.12) + lane((10.2, -12.0), (15.0, -11.2), "iron", "#7a3a30", "#7a3a30", None, 1.35, 2.4, wide=.12)
    b += cypress(2.6, -6.2, 3.2, 5.6, ("#6d8c44", "#7a9450", "#60803c")) + cypress(-.3, -8.8, 2.0, 4.0, ("#7a9448", "#8a9c50", "#6d883e")) + [q for k in range(6) for q in clump(4.9 + .85 * k, -2.6, 1.1, .75, "#8ab040", "#9abc50")] + [q for k in range(3) for q in cypress(13.6, -6.0 + 2.4 * k, 2.4, 7.2, ("#3f5f2c", "#4a6a34", "#385626"))]
    may("896760706", "Szary dom z loggią w narożniku, ul. Sajenek 21", "a two-storey cube house in grey render over a brick-brown base: windows and a wine-red door in wide white bands, a railed landing with side steps, a balcony tucked into the left corner under the roof; wine-red bars and a gate with rays, ferns along the wall. The roof, brown in the pictures, is orange-red on the newer aerial photograph and is shown so.",
        [23.0981468, 53.8383432], 10.1, 11.2, colors(ash, brick, "#5a4438", "#8a5a4c", door="#6a2430", chimney="#a58a74"), 6.0, b, cap=[1.8, 9.9, .2, 11.0], low=[(-1, 1.58, -1, 4.98, .05)], seen="the front, the right side and the corner with the balcony")
    # the cottage in the barn
    log, pale, dark, tin = "#9a5a30", "#6a4a34", "#3f3028", "#bfc6ca"
    F, R, L = wall(8.5), side(8.5, 15.7), left(15.7)
    b = grained(gabled(8.5, 15.7, (3.2, 2.5), (3.7, 5.55), pale, tin, base=2.13, over=.35, out=.6, back=.4, verge="#a5adb0", thick=.09), pale, "timber")
    b += [on(F, 1.35, 6.0, 3.45, 3.55, dark, out=.05), face(F, [(1.35, 3.5), (2.95, 3.5), (2.95, 4.75)], dark, out=.04), face(F, [(1.65, 3.62), (2.8, 3.62), (2.8, 4.5)], "#5a6468", out=.06), face(F, [(4.35, 3.5), (6.0, 3.5), (4.35, 4.75)], dark, out=.04), face(F, [(4.5, 3.62), (5.6, 3.62), (4.5, 4.5)], "#5a6468", out=.06), on(F, 3.0, 4.3, 2.75, 4.95, "#6a5a4c", out=.05), on(F, 3.15, 3.58, 3.7, 4.8, "#5a6468", out=.07), on(F, 3.72, 4.15, 3.7, 4.8, "#5a6468", out=.07), on(F, 3.15, 4.15, 2.85, 3.6, "#7d6a58", out=.07)]
    b += [sheet(-.2, 8.6, -2.3, 0, 2.2, 2.75, tin, over=.1, thick=.07)] + [slab(t - .07, t + .07, -2.2, -2.06, 0, 2.2, dark) for t in (.1, 2.9, 5.7, 8.3)] + [on(F, .1, 8.4, .1, 2.1, dark, out=.045), on(F, 5.0, 6.6, .1, 1.7, "#8fa3a8", out=.07)] + lit(L, [(2.6, .9, 1.0, 2.1, 2), (5.6, .9, 1.0, 2.1, 2), (9.2, .9, 1.0, 2.1, 2), (12.6, .9, 1.0, 2.1, 2)], WHITE, case=dark) + leaf(L, 7.4, .95, .1, 2.15, "#4a3428", dark)
    b += lit(R, [(1.6, .9, 1.0, 2.0, 2)], WHITE, case=dark) + [on(R, 3.2, 6.8, .1, 2.35, "#a5653a", out=.05, pattern="timber"), on(R, 9.5, 11.5, .1, 2.2, "#7a5038", out=.05, pattern="timber_upright")] + [slab(-1.8, -1.68, d, d + .12, 0, 2.6, "#7a4a30") for d in (5.0, 8.0, 11.0, 14.0)] + [sheet(-1.9, 0, 4.8, 14.4, 2.6, 3.15, tin, axis="t", over=.05, thick=.07)]
    b += [q for a, z in ((-6.5, 1.0), (1.8, 7.4)) for q in lane((a, -8.1), (z, -8.1), "pales", "#8a7a64", "#d8d4c8", ("#a5a298", .25), 1.35, 2.7 if a < 0 else 2.8, wide=.45)] + hedge(-6.0, 1.2, -6.9, 1.6, 0, 2.6, ("#4d6e30", "#5a7c38", "#43612a")) + cypress(4.6, -4.2, 2.0, 4.8, ("#5f8038", "#6d8c42", "#527030"))
    may("896774558", "Letni dom w dawnej stodole, ul. Sajenek", "a long low timber building with its gable to the road, a barn made into a cottage: silver sheet roof, brown level boards, a three-part window following the slopes of the gable, below it an open shed on posts; orange-brown boards and a row of small white windows along the yard, a porch roof on posts; white brick piers with pales and a hedge.",
        [23.0982408, 53.8384535], 8.5, 15.7, colors(log, tin, WHITE, "#8a8478"), 2.1, b, walls="timber", seen="the gable, part of the right side and the yard side")
    # 19
    amber, tin, frost, brown = "#b8602a", "#b9c0c4", "#e6e6e0", "#6a4030"
    F, M, R, L = wall(5.3), ((3.0, 2.4), (18.1, 2.4)), ((18.1, 2.4), (18.1, 14.9)), ((2.5, 9.6), (2.5, 0))
    b = grained(jerkin(2.5, 18.1, 2.4, 7.9, 14.9, 3.5, 7.9, 3.5, 3.0, amber, tin, over=.5, ends=(.4, .4), cut=(1.0, 1.3), run=.9), amber, "timber") + seams(2.5, 18.0, 2.0, 7.2, 3.18, 7.34, "#a3abb0", .5)
    b += grained(gablet(9.5, 14.3, 2.55, 8.2, 3.6, 5.3, 7.7, amber, tin, over=.35, out=.45), amber, "timber") + lit(((9.5, 2.55), (14.3, 2.55)), [(2.4, .85, 4.7, 5.85, 2)], WHITE, case=brown, wide=.08)
    for c in (9.6, 13.0):                                                     # two porches side by side, each under a bowed roof
        bow = [(c - 1.75 + 3.5 * k / 8, 2.75 + .62 * (1 - ((k - 4) / 4) ** 2)) for k in range(9)]
        b += [pitch(a, ya, z, yz, .1, 2.5, tin, .09) for (a, ya), (z, yz) in zip(bow, bow[1:])] + [face(wall(18.1, .2), [(bow[0][0], 2.62), (bow[-1][0], 2.62), *bow[::-1]], frost, out=.05)]
        b += [face(wall(18.1, .14), [(c - .9, 2.68), (c + .9, 2.68), (c + .5, 3.12), (c - .5, 3.12)], amber, out=.02)] + [slab(t - .07, t + .07, .25, .39, 0, 2.7, brown) for t in (c - 1.55, c + 1.55)] + grid(((c - 1.5, .3), (c + (1.5 if c > 10 else .4), .3)), 0, 3.0 if c > 10 else 1.9, .25, .85, "pales", frost)
    b += [slab(7.9, 14.8, .2, 2.4, 0, .25, "#a5a098")] + lit(M, [(3.9, .85, 1.2, 2.5, 2), (6.0, 1.0, 1.1, 2.5, 2), (9.9, 1.3, 1.1, 2.5, 2), (13.6, 1.0, 1.1, 2.5, 2)], WHITE, case=brown, wide=.09) + leaf(M, 7.9, .95, .25, 2.4, "#5a3424", brown, ((.2, .8, .55, .92),))
    b += lit(R, [(6.1, 1.5, 4.55, 6.0, 2), (8.4, 1.7, 1.25, 2.9, 4)], WHITE, case=brown, wide=.09) + [slab(18.1, 19.1, 6.9, 10.2, 3.42, 3.58, brown)] + grid(((19.05, 6.9), (19.05, 10.2)), 0, 3.3, 3.58, .95, "pales", "#a8562a") + [slab(18.1, 19.05, d, d + .05, y, y + .1, "#a8562a") for d in (6.92, 10.14) for y in (3.8, 4.4)]
    b += [slab(18.1, 20.6, 11.6, 14.6, 0, .25, "#a5a098"), sheet(18.1, 20.8, 11.4, 14.8, 3.3, 2.75, tin, axis="t", over=.1, thick=.09), *(slab(20.5, 20.64, d, d + .14, .25, 2.8, frost) for d in (11.6, 14.4)), *leaf(R, 10.9, .95, .25, 2.4, "#5a3424", brown)]
    b += grained([wedge(0, 2.5, 1.4, 9.4, 2.2, 2.4, 3.3, "#7a3a2c", axis="t")], "#7a3a2c", "timber") + [sheet(-.2, 2.6, 1.2, 9.6, 2.42, 3.4, tin, axis="t", over=.1, thick=.09), on(wall(2.5, 1.4), 0, 2.5, .1, 2.35, "#7a3a2c", out=.03, pattern="timber")] + lit(((0, 9.4), (0, 1.4)), [(1.4, 1.5, 1.1, 2.1, 2), (3.8, 1.5, 1.1, 2.1, 2), (6.4, 1.5, 1.1, 2.1, 2)], frost) + lit(((2.1, 14.9), (2.1, 2.4)), [(7.0, .95, 4.4, 5.6, 2)], WHITE, out=.02)
    ivy = ("#4d7034", "#5a7e3c", "#6d9048")
    b += [dict(rect_m=[1.9, 2.5, 7.9 + a - .75, 7.9 + a + .75], from_m=round(y, 2), to_m=round(y + 1.1, 2), shape="bush", color=ivy[k % 3], top=ivy[(k + 1) % 3]) for k, (a, y) in enumerate([(v, 3.3 + .9 * j) for j in range(4) for v in (-4.2 + 1.05 * j, -2.9 + 1.05 * j, 2.9 - 1.0 * j, 4.3 - 1.0 * j)])]
    b += [slab(9.0, 9.7, 7.6, 8.2, 7.6, 9.1, "#8a5040", pattern="brick"), slab(6.4, 7.0, 7.6, 8.2, 7.6, 8.8, "#8a5040", pattern="brick")] + tree(4.6, -3.6, 7.6, 1.8, 11.5, ("#5f8038", "#6d9044", "#527234"), "#6d5a48") + clump(17.0, -1.0, 3.2, 3.6, "#5a2c34", "#6d3840") + cypress(19.6, 8.6, 1.5, 3.4) + hedge(9.0, 18.6, -4.2, 1.3, 0, 1.7, ("#4d6e30", "#5a7c38", "#43612a"))
    b += lane((-1.6, -5.2), (19.4, -4.9), "pales", "#7a6450", "#d8d4c8", ("#8f8a80", .3), 1.35, 3.5, wide=.5) + [slab(19.6, 22.6, -4.8, -4.4, 0, 1.4, "#d8d4c8", pattern="brick"), slab(19.5, 22.7, -4.86, -4.34, 1.4, 1.52, "#8f8a84")]
    may("896774557", "Dom z pomarańczowych bali z podwójnym łukowym gankiem, ul. Sajenek 19", "a big timber house in orange level boards under seamed silver sheet: before the front two small porches side by side, each under its own bowed roof with a white edge, over them a wide gable, at the end by the lawn a half-hipped gable with a balcony of upright boards, the other end grown over with ivy above a red-brown veranda; white brick piers with arched pales, a clipped hedge, an old lime and a red-leaved shrub.",
        [23.0987750, 53.8386575], 18.1, 14.9, colors(amber, tin, WHITE, "#8a8478", chimney="#8a5040"), 3.0, b, cap=[3.2, 17.9, 2.7, 14.6], low=[(-1, 2.5, -1, 9.62, .05), (2.5, 5.32, -1, 2.38, .05)], walls="timber", seen="the front, partly behind the lime, and both ends")
    # 17
    chalk, plum, wine, tar = "#cfcbc0", "#4a3034", "#6a2a30", "#2f2a28"
    F, R, L = wall(7.4), side(7.4, 10.8), left(10.8)
    A, k = 3.7, 1.0
    b = [body([(0, 3.0), (7.4, 3.0), (7.4, 3.6), (A, 7.3), (0, 3.6)], 1.4, 10.8, chalk), pitch(-.55, 3.07, A, 7.32, -.5, 11.2, plum), pitch(A, 7.32, 7.95, 3.07, -.5, 11.2, plum), pitch(-.5, 2.98, A, 7.18, -.56, -.5, tar, .2), pitch(A, 7.18, 7.9, 2.98, -.56, -.5, tar, .2)]
    U = wall(7.4, 1.4)
    b += [face(wall(7.4, .1), [(1.1, 4.7), (6.3, 4.7), (A, 7.2)], tar, out=.03, pattern="timber_upright"), slab(.05, 7.35, 0, 1.4, 3.35, 3.55, tar)] + grid(wall(7.4, .06), .1, 7.3, 3.55, .95, "boards", tar) + [slab(t - .08, t + .08, .02, .18, 1.1, y, tar) for t, y in ((.12, 3.6), (2.4, 5.8), (5.0, 5.8), (7.28, 3.6))] + lit(U, [(2.4, 1.0, 4.4, 5.8, 2)], "#4a3830") + leaf(U, 4.4, .9, 3.6, 5.7, "#4a3830")
    b += foot((F, R, L), 1.2, wine) + [on(Q, 0, z, y, y + .022, "#b5b0a4", out=.012) for Q, z in ((F, 7.4), (R, 10.8), (L, 10.8)) for y in (1.55, 1.9, 2.25, 2.6, 2.95)] + lit(L, [(2.6, 1.1, 1.85, 2.8, 2), (9.6, 1.1, 1.85, 2.8, 2)], "#4a3830", sill=wine) + lit(L, [(2.6, 1.0, .35, .95, 2), (9.6, 1.0, .35, .95, 2)], "#d8b890") + lit(R, [(3.0, 1.1, 1.85, 2.8, 2), (7.6, 1.1, 1.85, 2.8, 2)], "#4a3830", sill=wine)
    b += leaf(F, 2.0, .95, 1.2, 3.2, "#4a3830", tar) + lit(F, [(5.4, 1.1, 1.8, 2.95, 2)], "#4a3830") + [slab(1.2, 3.0, -1.4, 0, 0, 1.18, "#a5a098")] + flight(5.6, 3.0, 0, 1.18, -1.4, -.2, "#a5a098", 6, wine) + [slab(4.6, 5.3, 5.0, 5.7, 6.6, 8.5, "#8a6a58", pattern="brick")]
    b += lane((-6.0, -7.6), (6.6, -7.4), "pales", "#6a3a34", "#d5d1c6", ("#8f8a80", .1), 1.3, 3.15, wide=.5) + spruce(2.2, -4.6, 3.0, 7.4, "#3f5f38") + clump(-.8, -3.8, 3.4, 3.2, "#6d8c3c", "#5f7e34") + clump(6.0, -2.8, 1.4, 1.1, "#a5b040", "#7a9a40") + clump(8.0, -4.6, 2.6, 2.8, "#5a7a3c", "#6d8c48") + tree(-5.4, -4.4, 6.2, 3.6, 11.0, ("#7a9a4c", "#8aa858", "#6d8c42"), "#c9c4b8")
    may("896785837", "Domek z białej cegły z loggią w szczycie, ul. Sajenek 17", "a small house of white sand-lime brick on a high wine-red base under a steep plum-brown roof coming down low: the gable to the road shelters a loggia with black boards, wine-red steps climb along the front, basement windows show in the base; concrete piers and wine-red pales, a birch, a spruce and shrubs.",
        [23.0990874, 53.8386738], 7.4, 10.8, colors(chalk, plum, "#4a3830", wine, chimney="#8a6a58"), 3.0, b, seen="the side towards the forest road and, between the trees, the gable")
    # 11
    honey, foil, umber, lime = "#b8762c", "#b5bcc0", "#4a3428", "#e2dfd6"
    F, R, L = wall(9.6), side(9.6, 10.2), left(10.2)
    m, lo, brk, top, D1, D2 = 5.1, 4.2, 7.3, 9.0, 1.75, 4.6
    prof = [(0, lo - .1), (10.2, lo - .1), (10.2, lo), (10.2 - D1, brk), (m, top), (D1, brk), (0, lo)]
    b = [face(R, prof[:2] + prof[2:], honey, out=0, near=-9.6, pattern="timber")]
    b += [sheet(-.35, 9.95, -.35, D1, lo - .45, brk, foil, over=0), sheet(-.35, 9.95, D1, m, brk, top, foil, over=0), sheet(-.35, 9.95, m, 10.2 - D1, top, brk, foil, over=0), sheet(-.35, 9.95, 10.2 - D1, 10.55, brk, lo - .45, foil, over=0)] + seams(-.3, 9.9, -.3, D1, lo - .4, brk, "#a0a8ad", .55) + seams(-.3, 9.9, D1, m, brk, top, "#a0a8ad", .55)
    G = ((.9, -.1), (4.5, -.1))                                               # the small mansard gable over the front
    b += [body([(.9, lo), (4.5, lo), (4.5, lo + .3), (3.9, brk), (2.7, 8.4), (1.5, brk), (.9, lo + .3)], -.08, 4.4, honey, pattern="timber"), pitch(.45, lo - .15, 1.45, brk, -.4, 3.0, foil, .1), pitch(1.45, brk, 2.7, 8.5, -.4, 4.6, foil, .1), pitch(2.7, 8.5, 3.95, brk, -.4, 4.6, foil, .1), pitch(3.95, brk, 4.95, lo - .15, -.4, 3.0, foil, .1)] + lit(G, [(1.8, .95, 5.4, 6.8, 2)], umber, out=.05, case=umber, wide=.06)
    b += [sheet(-.5, 10.1, -.75, 0, lo - .55, lo - .15, foil, over=0, thick=.08)] + [slab(9.6, 10.3, .2, 10.0, lo - .12, lo - .04, foil)] + lit(F, [(3.4, 1.3, 2.75, 3.75, 2), (5.85, 1.3, 2.25, 3.75, 2), (1.2, .9, 2.75, 3.75, 1)], WHITE, case=umber, wide=.13, sill=umber) + foot((F, R, L), 1.35, lime) + lit(F, [(3.4, 1.2, .5, 1.0, 2), (5.85, 1.2, .5, 1.0, 2)], umber)
    b += [on(F, 8.0, 8.3, 2.85, 3.25, "#3a3a3a", out=.14), slab(9.5, 9.62, -.18, -.06, .2, 3.9, "#8f9aa0")] + lit(R, [(4.2, .9, 5.5, 6.9, 2), (1.8, .9, 2.4, 3.7, 1), (7.4, 1.2, 2.4, 3.7, 2)], WHITE, case=umber, wide=.12, sill=umber) + leaf(R, 4.3, .95, 1.35, 3.4, "#5a3a28", umber) + [slab(9.6, 10.9, 3.6, 5.0, 0, 1.3, lime)] + [slab(10.0, 10.8, 5.0 + .28 * k, 5.28 + .28 * k, 0, 1.12 - .22 * k, "#a5a098") for k in range(5)] + [slab(10.75, 10.8, 3.6, 5.0, 2.0, 2.05, umber), *(slab(10.75, 10.8, d, d + .04, 1.3, 2.05, umber) for d in (3.62, 4.3, 4.94))]
    b += lit(L, [(5.1, .9, 5.5, 6.9, 2), (3.0, 1.2, 2.4, 3.7, 2), (7.4, 1.2, 2.4, 3.7, 2)], WHITE, case=umber, wide=.12) + [slab(6.7, 7.4, 4.4, 5.0, 8.0, 10.2, "#9a8a7a", pattern="brick")]
    b += lane((-3.4, -11.2), (14.4, -8.6), "pales", "#b8702c", None, None, 1.6, 2.9) + lane((14.6, -8.5), (16.6, -8.3), "pales", "#5a4038", None, None, 1.4, 2.0) + [q for k in range(6) for q in cypress(-2.0 + 1.75 * k, -8.4 + .25 * k, 2.6, 7.6 + .5 * (k % 2), ("#5f8040", "#6d8c4a", "#527238"))] + clump(8.0, -2.0, 3.0, 1.5, "#8aa04a", "#7a9440") + clump(12.4, 1.6, 2.4, 3.2, "#6d8c3c", "#7a9a48")
    may("896785822", "Miodowy dom z dachem mansardowym, ul. Sajenek 11", "a timber house in honey-coloured level boards on a high white base under a mansard roof of seamed silver sheet: a small gable of the same broken outline stands over the front, narrow skirts of sheet run over the ground floor, windows in dark brown frames; an orange fence of close round stakes and a row of tall thujas.",
        [23.0999038, 53.8388761], 9.6, 10.2, colors(honey, foil, WHITE, lime, chimney="#9a8a7a"), 4.1, b, walls="timber", seen="the front and the right end")
    # 5
    pearl, tile, brick = "#d3d2cf", "#a5563a", "#8a4a40"
    F, R, L = wall(10.2), side(10.2, 10.1), left(10.1)
    b = saddle(0, 10.2, 0, 4.7, 10.1, 4.2, 8.4, 3.6, 3.4, pearl, tile, .55, (.4, .4)) + lid(3.9, 6.3, 1.2, 4.7, 6.7, 8.3, pearl, tile, base=5.0, over=.3, out=.35) + lit(((3.9, 1.2), (6.3, 1.2)), [(1.2, 1.35, 5.35, 6.45, 2)], "#7a4a34")
    b += foot((F, R, L), 1.25, brick, pattern="brick") + lit(F, [(5.95, .85, 2.85, 3.65, 1), (8.0, .85, 2.3, 3.6, 1), (1.9, 1.3, 2.3, 3.6, 2)], WHITE, case="#e8e6e0", wide=.12) + lit(F, [(5.95, .85, 1.55, 2.0, 1)], WHITE) + lit(R, [(2.6, 1.2, 2.3, 3.6, 2), (7.2, 1.2, 2.3, 3.6, 2), (4.9, 1.2, 5.0, 6.3, 2)], WHITE) + lit(L, [(3.0, 1.2, 2.3, 3.6, 2), (7.2, 1.2, 2.3, 3.6, 2), (5.1, 1.2, 5.0, 6.3, 2)], WHITE)
    b += [slab(7.6, 8.2, 4.2, 4.8, 7.8, 9.4, "#5a4038", pattern="brick"), slab(2.6, 3.2, 4.2, 4.8, 7.8, 9.2, "#5a4038", pattern="brick")] + gutter(10.2, 0, 3.7, "#6a3a30", .5, (.1, 10.1))
    b += lane((-2.6, -10.8), (8.6, -11.4), "rays", "#4a2c2c", "#a0463c", ("#a0463c", .4), 1.25, 2.8, wide=.5, cap="#8a3a34") + lane((8.8, -11.4), (12.4, -11.6), "iron", "#4a2c34", "#a0463c", None, 1.5, 3.6, wide=.5, cap="#8a3a34") + spruce(-1.4, -6.0, 3.6, 7.8, "#4a6a3a") + spruce(3.4, -5.4, 2.4, 4.2, "#6f8f8a") + thujas(3.0, 5.2, -9.4, 1.9, 2, wide=.9) + thujas(6.6, 8.2, -9.4, 1.7, 2, wide=.8) + [q for k in range(4) for q in cypress(-5.4, -7.6 + 2.2 * k, 2.4, 7.0)]
    may("896785826", "Jasny dom pod czerwoną dachówką, ul. Sajenek 5", "a pale grey house under a red tiled roof with one small dormer, on a base of red-brown brick; before it a silver spruce, clipped thujas and a fence of dark iron arches between red brick piers.",
        [23.1008707, 53.8389347], 10.2, 10.1, colors(pearl, tile, WHITE, brick, chimney="#5a4038"), 3.5, b, seen="the front between the trees")


DATES.update({
    "896760710": (1985, 2000, "house with an uneven gable and a timber loggia"),
    "896770836": (1970, 1990, "summer house with a porch"),
    "896785838": (1985, 2005, "small rendered house with a boarded porch"),
    "896785839": (2003, 2012, "house still unpainted in May 2013"),
    "896785840": (2000, 2012, "log house under a hipped tiled roof"),
})


def sajenek_wood(street):
    """The side of the forest."""
    may = houses(street("ulica Sajenek", "2013-05"))
    # 20
    cream, pine, umber, plinth = "#e0d3b4", "#2c332c", "#5a3a30", "#8a5a4c"
    F, U, R, L = wall(9.1), wall(9.1, 1.3), side(9.1, 9.7), left(9.7)
    low, apex, high = 4.55, (7.2, 7.75), 4.75
    y = lambda t: apex[1] - ((apex[1] - low) / apex[0] * (apex[0] - t) if t < apex[0] else (apex[1] - high) / (9.1 - apex[0]) * (t - apex[0])) - .05  # noqa: E731
    b = [body([(5.45, 4.1), (9.1, 4.1), (9.1, y(9.1)), (apex[0], apex[1] - .05), (5.45, y(5.45))], 0, 9.7, pine, pattern="timber_upright"), body([(0, 4.1), (5.45, 4.1), (5.45, y(5.45)), (0, y(0))], 1.3, 9.7, pine, pattern="timber_upright")]
    b += [pitch(-.6, low - .27, *apex, -.7, 10.0, umber), pitch(*apex, 9.6, high - .79, -.7, 10.0, umber), pitch(-.6, low - .4, apex[0], apex[1] - .13, -.76, -.7, "#3a2c28", .2), pitch(apex[0], apex[1] - .13, 9.6, high - .92, -.76, -.7, "#3a2c28", .2), slab(-.05, 5.45, -.1, 1.3, 3.95, 4.12, "#3a2c28")]
    b += grid(wall(9.1, -.05), .05, 5.4, 4.12, .95, "boards", pine) + leaf(U, 4.6, .9, 4.15, 6.05, "#3f4a42", umber, ((.15, .85, .3, .92),)) + lit(F, [(6.75, 1.5, 5.15, 6.1, 2)], WHITE, case="#dcd8cc", wide=.1) + lit(F, [(6.8, 1.35, 2.15, 3.55, 2)], WHITE, case="#c9d5d2", wide=.1) + leaf(F, 3.75, 1.0, 1.45, 3.45, "#4a2c26", umber, ((.2, .8, .5, .92),)) + lit(F, [(4.9, .55, 2.85, 3.4, 1), (1.6, 1.3, 2.15, 3.5, 2)], umber)
    b += foot((F, R, L), 1.35, plinth) + [slab(-.1, 4.6, -1.5, 0, 0, 1.42, plinth)] + grid(wall(4.6, -1.45), 0, 2.6, 1.42, .95, "boards", "#3a2c28") + [slab(2.8, 5.0, -1.5 - .3 * k, -1.2 - .3 * k, 0, 1.4 - .23 * k, "#a5786a") for k in range(1, 6)] + [slab(t - .06, t + .06, -1.45, -1.33, 1.42, 4.0, "#3a2c28") for t in (.05, 2.7)] + lit(R, [(2.6, 1.2, 2.15, 3.5, 2), (6.8, 1.2, 2.15, 3.5, 2)], WHITE) + lit(L, [(2.8, 1.2, 2.15, 3.5, 2), (6.4, 1.2, 2.15, 3.5, 2)], WHITE) + [slab(6.0, 6.5, 4.6, 5.1, 7.2, 8.6, "#a5907c")]
    b += lane((-3.4, -8.6), (3.0, -9.2), "pales", "#3a302c", None, ("#8f8a80", .15), 1.35, 2.4) + lane((3.2, -9.2), (4.8, -9.3), "pales", "#3a302c", "#b5aa9a", ("#a5a096", .15), 1.45, 1.6, wide=.45, cap="#8a4a3c", stone=("#c5baa8", "#a59a88", "#d5cbba")) + lane((5.0, -9.3), (9.6, -9.6), "pales", "#3a302c", None, ("#8f8a80", .15), 1.35, 2.3) + spruce(-1.8, -11.0, 6.0, 9.4, "#4a6a38") + spruce(9.6, -11.6, 5.0, 9.6, "#4a6a38") + spruce(7.4, -10.4, 2.6, 5.0, "#54743f") + clump(1.4, -6.6, 2.0, 1.1, "#b5b840", "#8aa042")
    b += [slab(-9.0, -5.4, -8.8, -3.4, 0, 2.0, "#a5a298", pattern="brick"), sheet(-9.1, -5.3, -8.9, -3.3, 2.05, 2.5, "#7a5648", over=.1, thick=.07), on(wall(3.6, -8.8, -9.0), .4, 3.2, .05, 1.85, "#6a5048", out=.04, pattern="timber_upright")]
    may("896760710", "Kremowy dom z niesymetrycznym szczytem, ul. Sajenek 20", "a cream house whose gable to the road has one long and one short slope: dark green boards above, a timber loggia under the long side, steps climbing through the middle to a brown door and a terrace with level boards; two big spruces stand either side of the gate with its stone piers, a small brick garage by the drive.",
        [23.0968467, 53.8381516], 9.1, 9.7, colors(cream, umber, WHITE, plinth, chimney="#a5907c"), 4.0, b, seen="the front")
    # the summer house
    russet, pale, white = "#7a4030", "#c9cfcb", "#dcdcd4"
    F, U = wall(8.5), ((3.2, 1.9), (8.5, 1.9))
    b = grained(saddle(3.2, 8.5, 1.9, 5.2, 8.6, 2.6, 4.1, 2.5, 2.3, "#8a8478", pale, .3, (.25, .25)), "#8a8478", "timber") + seams(3.0, 8.7, 1.6, 5.2, 2.47, 4.1, "#a8b0ac", .4) + [sheet(3.0, 8.7, 0, 1.9, 2.15, 2.6, pale, over=.12, thick=.08), slab(3.2, 8.5, .05, 1.9, 0, .3, "#a5a098")]
    b += [slab(t - .06, t + .06, .06, .18, .3, 2.2, white) for t in (3.3, 4.6, 5.9, 7.2, 8.4)] + grid(((3.3, .12), (8.4, .12)), 0, 5.1, .3, .8, "pales", russet) + [face(((0, .12), (9, .12)), [(t + w * .06, 2.14), (t + w * .06, 1.75), (t + w * .5, 2.14)][::w], white, out=.02) for t in (3.3, 4.6, 5.9, 7.2, 8.4) for w in (1, -1) if 3.2 < t + w * .5 < 8.6]
    b += lit(U, [(3.0, 1.4, 1.1, 2.1, 3), (1.0, .9, 1.1, 2.1, 2)], white) + leaf(U, 4.6, .9, .3, 2.2, russet, white) + [sheet(-.2, 3.2, 0, 5.6, 2.0, 2.45, "#7a7468", over=.1, thick=.08), slab(.1, 3.1, 1.2, 5.4, 0, 1.95, "#5a4a3c", pattern="timber_upright"), slab(.4, 2.8, 1.15, 1.2, .9, 1.9, "#5a666a")] + [slab(t - .05, t + .05, .05, .15, 0, 2.0, white) for t in (.1, 1.6)] + lit(side(8.5, 8.6), [(3.6, 1.0, 1.1, 2.1, 2), (6.4, 1.0, 1.1, 2.1, 2)], white)
    b += lane((-6.0, -11.6), (15.0, -10.8), "slats", "#6d6258", None, None, 1.15, 2.6) + cypress(8.4, -2.4, 1.2, 1.9, ("#4a6a34", "#54743c", "#3f5f2c")) + clump(6.4, -2.6, 1.8, 1.6, "#7a9a4c", "#8aa858") + leaves(13.0, 15.0, .2, 1.3, -11.0)
    may("896770836", "Letni domek z gankiem, ul. Sajenek", "a low summer house under pale corrugated sheet: a porch along the front with white posts, small braces and a red-brown balustrade, a darker lean-to at the left; a wide yard behind three rough rails gone grey.",
        [23.0981015, 53.8387062], 8.5, 10.8, colors("#8a8478", pale, white, "#a5a098"), 2.3, b, cap=[3.4, 8.3, 2.1, 8.4], low=[(-1, 3.18, -1, 12, .05), (3.18, 9, -1, 1.88, .05), (3.18, 9, 8.62, 12, .05)], walls="timber", seen="the front from the road")
    # 6A
    stone, bitumen, green, bark = "#b5b0a8", "#6d6c6a", "#5f7a5c", "#7a4e38"
    F, M, L = ((3.7, 0), (8.2, 0)), ((0, 3.8), (8.9, 3.8)), ((0, 8.9), (0, 3.8))
    b = saddle(0, 8.9, 3.8, 6.9, 10.0, 2.95, 5.65, 2.95, 2.6, stone, bitumen, .45, (.35, .35)) + [sheet(3.5, 8.4, 0, 4.0, 2.35, 3.2, "#5a7d58", over=.25, thick=.1), slab(3.7, 8.2, .05, 3.8, 0, .22, "#a5a098")] + seams(3.3, 8.6, -.2, 4.0, 2.3, 3.2, "#4d6d4c", .4)
    b += [on(F, a, z, .22, 1.2, bark, out=.03, pattern="timber_upright") for a, z in ((0, 1.7), (2.5, 4.5))] + [slab(3.7, 3.74, .05, 3.8, .22, 1.2, bark), slab(8.16, 8.2, .05, 3.8, .22, 1.2, bark)] + [slab(t - .06, t + .06, .04, .16, .2, 2.35, "#5a3a2c") for t in (3.78, 5.4, 6.2, 8.12)] + [face(F, [(s, 2.36), (s, 1.9), (s + g, 2.36)] if g < 0 else [(s, 1.9), (s + g, 2.36), (s, 2.36)], "#5a3a2c", out=.02) for s, g in ((.12, .45), (4.4, -.45))]
    b += leaf(M, 5.0, .95, .22, 2.25, "#a5653a", "#8a5030", ((.2, .8, .5, .92),)) + lit(M, [(6.9, 1.4, 1.2, 2.25, 2), (1.6, 1.0, 1.2, 2.25, 2)], "#8a5030") + lit(L, [(2.5, .9, 3.4, 4.5, 2), (2.0, 1.1, 1.1, 2.2, 2)], "#8a5030") + lit(((8.9, 3.8), (8.9, 10)), [(3.1, .8, 3.5, 4.6, 2), (3.0, 1.2, 1.1, 2.2, 2)], "#8a5030") + [on(M, 0, 8.9, -.1, .3, "#8f8a80", out=.03)]
    b += lane((-9.0, -10.4), (1.6, -13.6), "boards", "#5a2824", None, ("#a5a098", .3), 1.45, 2.3) + lane((1.6, -13.6), (12.6, -14.0), "boards", "#5a2824", None, ("#a5a098", .3), 1.45, 2.4) + [slab(-3.0, -2.86, -4.0, -3.86, 0, 2.0, "#6a8a6a"), slab(-1.0, -.86, -4.0, -3.86, 0, 2.0, "#6a8a6a"), slab(-3.0, -.86, -4.0, -3.86, 2.0, 2.1, "#6a8a6a")]
    may("896785838", "Mały dom z zielonym daszkiem i gankiem, ul. Sajenek 6A", "a small house in bare grey render under dark bitumen sheets, with a deep porch across the right part of its front: a green tiled lean-to on posts with braces, a closed balustrade of brown upright boards, a light timber door; a wine-red board fence on a concrete base steps down along the road.",
        [23.0988474, 53.8389494], 8.9, 12.9, colors(stone, bitumen, "#8a5030", "#8f8a80"), 2.6, b, cap=[.2, 8.7, 4.0, 8.7], low=[(-1, 9, -1, 3.78, .05), (-1, 9, 10.02, 14, .05)], seen="the front and part of the left end")
    # 6
    raw, leafy, umber = "#a39c92", "#5d7a52", "#7a4a30"
    F, R, L = wall(11.5), side(11.5, 8.0), left(8.0)
    b = saddle(0, 11.5, 0, 5.2, 11.1, 4.45, 8.7, 3.9, 3.6, raw, leafy, .75, (.75, .55)) + tiled(3.1, 3.1, 1.75, 5.88, 2.8, 6.74, 1, w=.9)
    b += lit(F, [(2.45, 1.3, 1.95, 3.4, 2), (9.2, 1.25, 1.95, 3.5, 2)], umber) + leaf(F, 6.3, 1.05, .95, 3.2, "#8a4a26", umber, ((.3, .7, .25, .9),)) + lit(L, [(2.6, .8, 4.6, 6.0, 1), (5.2, .8, 4.6, 6.0, 1), (2.6, 1.2, 1.9, 3.3, 2), (5.6, .95, 1.0, 3.2, 1)], umber) + lit(R, [(3.0, 1.2, 1.9, 3.3, 2), (6.0, 1.2, 1.9, 3.3, 2), (4.6, 1.2, 4.7, 6.0, 2)], umber)
    b += [slab(-.6, 7.6, -2.6, 0, 0, .95, "#8d877d"), sheet(1.0, 8.6, -2.2, 0, 3.55, 4.15, leafy, over=.2, thick=.12)] + [slab(t - .09, t + .09, -2.1, -1.92, .95, 3.55, umber) for t in (1.3, 7.4)] + [slab(2.2, 7.2, -2.6 - .32 * k, -2.28 - .32 * k, 0, .95 - .16 * k, "#b5b0a8") for k in range(1, 6)] + pots(2.6, 6.6, -2.4, .95, 4, "#c84a3c", "#6d8c48") + [sheet(-1.5, 0, 1.4, 7.4, 3.5, 4.0, leafy, axis="t", over=.1, thick=.1)] + [slab(-1.4, -1.26, d, d + .14, 0, 3.5, umber) for d in (1.6, 7.0)]
    b += [on(L, 0, 8.0, 3.9, 4.05, umber, out=.07), slab(5.7, 6.3, 5.0, 5.6, 8.0, 9.7, "#9a5a44", pattern="brick"), slab(11.42, 11.54, -.16, -.04, .1, 4.3, "#4a3428"), slab(12.2, 15.6, 3.0, 8.0, 2.2, 2.3, "#5a7fa5")] + [slab(t - .05, t + .05, d - .05, d + .05, 0, 2.2, "#7a6a58") for t in (12.3, 15.5) for d in (3.1, 7.9)] + lane((-3.0, -13.4), (15.4, -14.2), "boards", "#5a2824", None, ("#a5a098", .4), 1.55, 2.4)
    may("896785839", "Dom pod zielonym dachem z szerokimi schodami, ul. Sajenek 6", "a house left in raw grey render under a broad green tiled roof: a terrace across the front with wide steps and pots of flowers, sheltered by a green canopy on brown posts, a timber door with a tall pane, brown windows; the same wine-red board fence. The render may have been painted since.",
        [23.0991198, 53.8390120], 11.5, 11.1, colors(raw, leafy, umber, "#8d877d", chimney="#9a5a44"), 3.6, b, cap=[1.8, 8.1, .2, 10.9], low=[(-1, 1.58, 8.05, 12, 3.55), (8.32, 12, 8.02, 12, 3.55)], seen="the front and the left end")
    # 2
    cherry, fern, black = "#6d2c30", "#62805c", "#2e2826"
    F, R, L = wall(10.1), side(10.1, 9.7), left(9.7)
    b = villa(0, 10.1, 0, 9.7, 3.3, 7.4, fern, over=.6) + tiled(3.0, 7.2, 2.2, 5.16, 3.2, 6.0, 2, w=.85) + gutter(10.1, 0, 3.1, "#3a2c2a", .6, (.05, 10.05)) + [on(Q, 0, z, y, y + .03, "#54202a", out=.015) for Q, z in ((F, 10.1), (L, 9.7), (R, 9.7)) for y in (.55, .85, 1.15, 1.45, 1.75, 2.05, 2.35, 2.65)]
    b += lit(F, [(1.75, 1.0, 1.2, 2.55, 1), (4.3, 1.6, 1.2, 2.65, 2), (7.2, 1.6, 1.2, 2.65, 2)], black) + lit(L, [(7.4, 1.1, 1.15, 2.55, 1), (3.4, 1.1, 1.15, 2.55, 1)], black) + lit(R, [(3.0, 1.2, 1.15, 2.55, 2), (6.8, 1.2, 1.15, 2.55, 2)], black) + foot((F, R, L), .4, "#a5a098") + [slab(4.9, 5.5, 4.6, 5.2, 6.9, 8.6, "#c5a06a", pattern="brick"), slab(2.7, 3.3, 5.4, 6.0, 5.9, 7.9, "#c5a06a", pattern="brick")]
    b += lane((-3.6, -9.4), (6.4, -9.8), "pales", "#8a3430", None, ("#b56a58", .2), 1.4, 2.5) + lane((-3.8, 6.0), (-3.7, -9.2), "iron", "#3a3a3a", "#3a3a3a", None, 1.4, 2.5, wide=.1) + tree(5.0, -8.0, 4.8, .8, 6.4, ("#9aa858", "#8a9c4c", "#a8b468")) + clump(10.4, -7.0, 5.0, 4.6, "#8a9c60", "#a5b27a") + clump(-1.0, -11.4, 2.2, 1.6, "#a5b048", "#8a9c40") + [slab(1.4, 1.46, -4.6, -4.54, 0, 2.4, "#8a8a84"), dict(rect_m=[.7, 2.16, -5.3, -3.84], from_m=1.5, to_m=2.6, shape="cone", color="#5f7a6c")]
    may("896785840", "Wiśniowy dom z bali pod zielonym dachem, ul. Sajenek 2", "a low log house stained cherry-red under a tall hipped roof of green tiles with two roof windows and brick-yellow chimneys; single dark panes, red pales on the road side and bars towards the lane, flowering shrubs all along.",
        [23.0996538, 53.8390978], 10.1, 9.7, colors(cherry, fern, black, "#a5a098", chimney="#c5a06a"), 3.1, b, walls="timber", seen="the front, partly behind shrubs, and the left end")


DATES.update({
    "439610291": (1985, 2000, "workshops with a small pavilion for clients in front"),
    "440049908": (1978, 1990, "half of a pair with two storeys of balconies"),
    "440049880": (1980, 1995, "half of a pair left unfinished in bare blocks"),
    "440049947": (1972, 1985, "cube house with a terrace and an attic floor"),
    "440049999": (1958, 1970, "timber house with a later flat wing"),
    "440050101": (1982, 1995, "three-storey house with a steep gable leaning forward"),
    "1106005659": (1955, 1980, "boarded shed"),
    "440050156": (1962, 1975, "house on a high base, clad later"),
    "440050218": (1950, 1965, "timber house with a glazed dormer"),
    "440050223": (1962, 1978, "house of bare second-hand brick over a garage"),
    "440050145": (1955, 1970, "low house clad in white boards"),
    "440049797": (1975, 1990, "cube house of bare blocks"),
    "440050179": (1965, 1980, "house rebuilt with a gable over its balcony"),
})


def zielona_odd(street):
    """The east side of Zielona, June 2019; the corner by Malinowa in July 2012."""
    june, july = houses(street("ulica Zielona", "2019-06")), houses(street("ulica Zielona", "2012-07"))
    # the workshops with the pavilion
    ice, tin, brown, wine = "#bccadb", "#aab4b6", "#5a3a34", "#6a2f34"
    P, R, G = ((6.2, 0), (12.7, 0)), side(12.8, 21.0), ((0, 11.6), (6.2, 11.6))
    b = [dict(shape="loft", axis="d", rect_m=[5.7, 13.2, -.4, 3.6], from_m=3.35, to_m=4.75, ends_m=[[5.7, 13.2, 3.35, 3.5], [8.6, 10.3, 4.6, 4.75]], color=tin, top=tin), dict(shape="loft", axis="t", rect_m=[5.7, 8.65, -.4, 4.6], from_m=3.35, to_m=4.75, ends_m=[[-.4, 4.6, 3.35, 3.5], [3.55, 4.6, 4.6, 4.75]], color=tin, top=tin), dict(shape="loft", axis="t", rect_m=[10.25, 13.2, -.4, 4.6], from_m=3.35, to_m=4.75, ends_m=[[3.55, 4.6, 4.6, 4.75], [-.4, 4.6, 3.35, 3.5]], color=tin, top=tin), slab(8.6, 10.3, 3.55, 4.6, 4.6, 4.75, tin)]
    b += [wedge(6.4, 12.75, 4.6, 20.9, 3.2, 5.1, 6.1, "#d5cfc0", axis="t"), sheet(6.4, 12.75, 4.6, 20.9, 5.12, 6.14, brown, axis="t", over=.25, thick=.1), wedge(.1, 6.3, 11.6, 20.9, 2.9, 3.7, 4.6, "#cdd3da", axis="t"), sheet(.1, 6.3, 11.6, 20.9, 3.72, 4.64, tin, axis="t", over=.2, thick=.1), slab(8.0, 8.6, 9.0, 9.6, 5.3, 6.7, "#5a5450")]
    b += [on(P, 0, 6.5, -.1, .55, wine, out=.03), on(P, 0, 6.5, .55, 1.45, "#b0bfd0", out=.02), slab(5.75, 13.15, -.42, -.3, 3.25, 3.42, "#c5cdd2"), slab(6.15, 6.27, -.06, .06, .1, 3.3, "#aeb8bc"), slab(12.6, 12.72, -.08, .04, .1, 3.3, "#aeb8bc")] + lit(P, [(1.15, .5, 1.6, 3.0, 1), (4.7, 1.3, 1.6, 2.95, 2)], WHITE, sill=brown) + leaf(P, 2.5, .95, .5, 2.65, WHITE, "#dfe3e6", ((.14, .86, .1, .42), (.14, .86, .5, .94)))
    b += [slab(7.0 - .32 * k, 9.4 + .02 * k, -.9 - .32 * k, .1, 0, .5 - .12 * k, "#a5a39a") for k in range(4)] + grid(((9.35, .1), (9.35, -1.6)), 0, 1.6, .3, .95, "iron", brown) + [on(G, 1.6, 3.5, .1, 2.7, "#4a3836", out=.05), on(G, 4.6, 5.9, .1, 2.4, "#4a3836", out=.05)] + lit(R, [(2.2, 1.1, 1.5, 2.8, 2), (8.0, 1.4, 1.5, 2.8, 2), (13.0, 1.4, 1.5, 2.8, 2)], WHITE)
    b += net((3.0, -3.1), (9.0, -3.0), "#a9b1b8", high=1.35, gap=2.0) + net((9.1, -3.0), (13.4, -2.9), "#a9b1b8", high=1.35, gap=2.2) + net((13.5, -2.9), (13.5, 6.0), "#a9b1b8", high=1.35, gap=2.5) + lane((.8, -3.1), (2.9, -3.1), "iron", "#a9b1b8", "#a9b1b8", None, 1.35, 2.1, wide=.2) + [slab(-3.6, 5.9, -3.0, 11.4, -.05, .12, "#a5665a"), slab(12.9, 13.3, .3, 1.0, 0, .02, "#a5665a")]
    july("439610291", "Pracownia z małym pawilonem, ul. Zielona", "a small pale blue pavilion under a hipped roof of pale sheet stands before long low workshops: a white glazed door on broad concrete steps, one narrow and one wide window with brown sills, a wine-red base; brown gates in the yard behind, wire mesh in grey frames along the pavement. The sign over the door is left out.",
         [22.9626095, 53.8479816], 13.2, 21.0, colors(ice, tin, WHITE, wine, side="#cdd3da", chimney="#5a5450"), 3.2, b, cap=[6.5, 12.4, .4, 20.6], low=[(-1, 6.18, 11.7, 22, 2.9)], seen="the pavilion and the gates in the yard")
    # the pair: the mint half
    mint, slate, umber, rose = "#c3d3c8", "#5a4a44", "#5a3a2e", "#b5a59a"
    F, L = wall(9.2), left(8.7)
    b = saddle(0, 9.2, 0, 4.4, 8.7, 8.8, 10.75, 8.8, 8.4, mint, slate, .4, (.3, 0), .12) + [slab(-1.0, 9.15, -1.6, 0, 4.78, 4.98, "#b5b2a8"), slab(1.6, 9.15, -1.6, 0, 1.95, 2.15, "#b5b2a8"), slab(5.35, 5.8, -1.5, -1.05, 2.15, 4.78, WHITE), slab(8.7, 9.15, -1.5, -1.05, 2.15, 4.78, "#a5a29a"), slab(5.35, 5.8, -1.5, -1.05, 0, 1.95, rose)]
    b += grid(wall(9.2, -1.55), -.0, 9.1, 4.98, .95, "iron", "#2f3632") + grid(wall(9.2, -1.55), 5.9, 9.1, 2.15, .95, "iron", "#2f3632") + grid(((-.95, 0), (-.95, -1.55)), 0, 1.5, 4.98, .95, "iron", "#2f3632") + [slab(t - .07, t + .07, -1.6, -1.46, 4.98, 7.15, umber) for t in (.1, 2.3, 4.5, 6.7, 9.0)] + [sheet(-1.1, 9.2, -1.8, 0, 7.15, 7.6, umber, over=.05, thick=.09)] + [slab(t - .05, t + .05, -1.8, 0, 7.02, 7.16, umber) for t in (.1, 2.3, 4.5, 6.7, 9.0)]
    b += leaf(F, 4.5, .9, 5.0, 7.1, umber, "#d5dcd5", ((.15, .85, .3, .93),)) + lit(F, [(7.2, 1.9, 5.8, 7.1, 3)], umber) + lit(F, [(7.2, 1.6, 3.05, 4.35, 3), (2.9, 1.3, 3.05, 4.35, 2)], WHITE) + leaf(F, 4.5, .95, 2.15, 4.25, umber, "#d5dcd5", ((.2, .8, .5, .92),)) + [on(F, 0, 5.3, -.1, 2.1, rose, out=.03), on(F, 5.8, 9.1, .0, 1.9, "#4a332a", out=.03), on(((6.9, 0), (9.0, 0)), 0, 2.1, .05, 1.8, "#6a4632", out=.07, pattern="timber")] + [sheet(5.7, 9.1, -2.3, -1.4, 1.9, 2.35, "#7a4a44", over=.05, thick=.07)]
    b += flight(2.0, 5.3, 0, 2.15, -2.8, -1.65, "#a5a29a", 11, "#2f3632") + lit(L, [(2.8, 1.2, 5.6, 7.0, 2), (6.2, 1.2, 5.6, 7.0, 2), (2.8, 1.2, 2.9, 4.3, 2), (6.2, .9, 2.9, 4.3, 1)], WHITE) + [slab(2.2, 2.8, 4.2, 4.8, 10.2, 11.5, "#8a5a4a", pattern="brick")] + [slab(-.02, .1, -.14, -.02, .1, 8.6, umber)]
    b += lane((-1.6, -5.0), (5.6, -4.9), "iron", "#5a3a34", "#5a3a34", ("#a5a29a", .12), 1.35, 2.4, wide=.16) + lane((5.8, -4.9), (9.0, -4.8), "iron", "#5a3a34", "#5a3a34", None, 1.4, 1.6, wide=.2) + net((9.1, -4.7), (9.1, -.2), "#5a3a34", high=1.3, gap=2.2, base=("#a5a29a", .15)) + [on(((9.05, -4.7), (9.05, -.2)), .05, 4.4, .25, 1.2, "#3a6a5c", out=.0, near=-.02)] + thujas(-1.0, 4.4, -4.6, 5.6, 6, ("#4d6e34", "#5a7a3c"), 1.1) + [q for k in range(4) for q in clump(2.0 + 1.0 * k, -3.4, .75, .6, "#4d6e34", "#5a7a3c")]
    june("440049908", "Miętowa połowa bliźniaka z dwoma balkonami, ul. Zielona", "the finished half of a pair in pale mint render: two floors of balconies across the whole front with thin dark bars, the upper one under a brown pergola roof, an outside flight of stairs to the living floor, a boarded garage door under a small sheet roof; a row of tall thujas and brown iron along the pavement.",
         [22.9624144, 53.8478277], 9.2, 8.7, colors(mint, slate, WHITE, rose, chimney="#8a5a4a"), 8.5, b, seen="the front")
    # the pair: the bare half
    block, joint, rust, conc = "#b9b8b5", "#8f8e8b", "#9a5a44", "#a09e98"
    F, G, R = wall(8.9), wall(8.9, -1.3), side(8.9, 8.7)
    b = saddle(0, 8.9, 0, 4.4, 8.7, 8.8, 10.75, 8.8, 8.4, block, "#9a5f4a", .4, (0, .3), .12) + blockwork(F, 0, 8.9, 2.4, 7.9, joint) + blockwork(R, 0, 8.7, 2.0, 8.5, joint) + blockwork(R, 0, 8.7, .1, 1.35, joint, .2, .4)
    b += [on(F, 0, 8.9, 7.9, 8.02, rust, out=.03), on(F, 0, 8.9, 8.45, 8.7, rust, out=.03), on(R, 0, 8.7, 8.3, 8.45, rust, out=.03), on(R, 0, 8.7, 1.38, 1.95, rust, out=.03), slab(0, 8.95, -1.35, 0, 4.72, 4.92, conc), slab(-.5, 9.0, -1.4, 0, 1.95, 2.15, conc)]
    b += [on(F, a - .1, a + z + .1, h - .02, h + .16, conc, out=.03) for a, z, h in ((1.25, 1.85, 7.25), (4.55, .95, 7.2), (1.2, 1.9, 4.5), (4.5, .95, 4.4))] + [on(F, 1.25, 3.1, 5.22, 7.25, "#3a3836", out=.03), on(F, 4.55, 5.5, 5.0, 7.2, "#3a3836", out=.03), on(F, 1.2, 3.1, 2.3, 4.5, "#4a4846", out=.03), on(F, 4.5, 5.45, 2.2, 4.4, "#6a6660", out=.04)] + [on(F, 1.0, 3.4, y, y + .16, "#a58a68", out=.07) for y in (2.45, 2.95, 3.45, 3.95)]
    b += [slab(0, 1.4, -1.3, 0, 0, 1.95, block), slab(6.15, 8.9, -1.3, 0, 0, 1.95, block), slab(3.25, 3.75, -1.3, -1.0, 0, 1.95, block), slab(4.2, 4.45, -1.3, -1.05, 0, 1.95, block), slab(5.4, 5.65, -1.3, -1.05, 0, 1.95, block)] + blockwork(G, 0, 1.4, .1, 1.9, joint) + blockwork(G, 6.15, 8.9, .1, 1.9, joint) + [on(F, 1.45, 3.2, .05, 1.9, "#4a4644", out=.03), on(F, 1.6, 2.7, .05, 1.75, "#8a7f72", out=.06, pattern="timber_upright"), on(F, 3.8, 6.1, .05, 1.9, "#5a5856", out=.03)]
    b += [on(R, s - .42, s + .42, a, z, "#3a3836", out=.03) for s, a, z in ((1.0, 5.4, 7.1), (1.0, 2.5, 4.2), (3.4, 5.4, 7.1), (3.4, 2.5, 4.2), (1.05, 7.6, 8.3), (6.3, 7.45, 8.2))] + [on(R, .5, 1.5, y, y + .6, "#a5a39e", out=.05) for y in (5.45, 2.55)] + [on(R, 1.6, 3.0, .35, 1.2, "#c5c3be", out=.03), on(R, 3.9, 5.2, .35, 1.2, "#c5c3be", out=.03), slab(8.86, 8.98, -.2, -.08, .1, 8.6, "#8f9294")] + [slab(t - .05, t + .05, -1.36, -1.26, 2.15, 4.72, "#8a7a64") for t in (1.9, 5.5, 8.4)]
    b += [q for t, d, w, h in ((7.0, -3.2, 3.4, .9), (8.6, -2.8, 2.2, .7)) for q in clump(t, d, w, h, "#a8a5a0", "#bab8b2")] + clump(9.8, -2.2, 1.4, .5, "#a55a40", "#b56a4c") + clump(12.6, .6, 4.6, 1.3, "#c5ae84", "#b89e74") + [slab(9.5, 9.95, -1.2, -.75, 0, .95, "#2f5a9a"), slab(11.0, 11.8, -2.8, -2.1, .5, 1.1, "#8a7f72"), slab(11.3, 11.4, -2.9, -2.8, 0, .9, "#4a4038")]
    june("440049880", "Niedokończona połowa bliźniaka z bloczków, ul. Zielona 3", "the other half of the pair, still a bare shell of grey blocks in June 2019: dark openings without windows, boards nailed across one of them, thin brick courses, the balcony propped on poles, and in the yard heaps of rubble and sand with a barrel and a concrete mixer. On the newer aerial photograph the roof is orange, so work has gone on since.",
         [22.9623246, 53.8477658], 8.9, 8.7, colors(block, "#9a5f4a", "#3a3836", block), 8.5, b, seen="the front and the right side")
    # 5
    lead, umber, vine, mast = "#9a9a96", "#4a342c", ("#6d9a34", "#7fac3e", "#5f8a2e"), "#3a3f38"
    F, R, L = wall(9.1), side(9.1, 8.1), left(8.1)
    b = villa(0, 9.1, 0, 8.1, 9.35, 10.8, "#5a4640", over=.35) + [on(F, 0, 9.1, 9.12, 9.36, umber, out=.33), slab(-.1, 5.0, -1.25, 0, 5.0, 5.2, "#8d8b84"), slab(3.3, 9.0, -1.3, 0, 2.18, 2.38, "#b0ada4"), slab(8.95, 9.07, -.16, -.04, .1, 9.1, umber)]
    b += lit(F, [(2.15, 1.1, 8.3, 8.9, 1), (6.65, 1.1, 8.3, 8.9, 1), (6.55, 2.3, 6.1, 7.7, 3), (4.4, .85, 5.9, 7.45, 1), (2.2, 2.3, 3.35, 4.85, 3), (6.2, 1.5, 3.4, 4.8, 2), (6.55, 2.3, .9, 1.9, 3)], umber) + leaf(F, 1.6, .9, 5.2, 7.6, umber, None, ((.14, .86, .1, .94),)) + lit(F, [(2.75, 1.3, 5.9, 7.6, 2)], umber) + leaf(F, 4.4, .95, 2.4, 4.5, "#5a4034", umber, ((.2, .8, .35, .93),))
    b += grid(wall(9.1, -1.2), -.05, 4.95, 5.2, .95, "iron", mast) + grid(wall(9.1, -1.25), 3.4, 9.0, 2.38, .95, "iron", mast) + flight(1.0, 3.3, 0, 2.38, -1.3, -.2, "#a59a90", 10, mast) + [q for a, z, y0, y1 in ((.6, 5.0, 5.5, 6.4), (4.6, 8.9, 5.0, 6.6), (5.4, 7.0, 3.0, 5.2), (7.6, 9.1, 1.0, 5.4)) for q in leaves(a, z, y0, y1, -1.35 if y0 > 4 or a > 7 else -1.2, vine)] + [on(wall(9.1, -1.27), 3.7, 4.4, 2.3, 3.4, "#f0efe9", out=.02), on(wall(9.1, -1.27), 4.6, 5.9, 2.8, 3.38, "#f0efe9", out=.02)]
    for k, c in enumerate(("#d8a82e", "#d8a82e", "#2a6ab0", "#2a5a9a", "#d8a82e")):  # beehives on trestles under the terrace
        b += [slab(4.0 + .72 * k, 4.5 + .72 * k, -2.2, -1.75, .35, 1.05, c), slab(3.96 + .72 * k, 4.54 + .72 * k, -2.24, -1.71, 1.05, 1.13, "#d5d2c8"), slab(4.03 + .72 * k, 4.09 + .72 * k, -2.15, -1.8, 0, .35, c), slab(4.41 + .72 * k, 4.47 + .72 * k, -2.15, -1.8, 0, .35, c)]
    b += lit(R, [(2.0, .9, 6.1, 7.5, 1), (6.2, 1.2, 6.1, 7.6, 2), (4.2, .8, 3.3, 4.6, 1)], umber) + lit(L, [(4.0, 1.2, 6.1, 7.5, 2), (4.0, 1.2, 3.3, 4.6, 2)], umber) + [slab(3.6, 4.3, 3.6, 4.2, 10.3, 11.3, "#6d6a66"), slab(5.6, 6.6, 3.6, 4.4, 10.4, 11.5, "#8a8884"), slab(1.6, 2.6, -.9, -.4, 0, .5, "#5a3a2c")]
    b += lane((-5.6, -5.6), (9.6, -5.2), "iron", "#3a3634", "#3a3634", ("#a5a29a", .15), 1.3, 2.5, wide=.14) + lane((9.9, -5.2), (14.6, -5.1), "iron", "#3c6a48", "#3c6a48", None, 1.35, 1.6, wide=.12) + [q for t, w, h in ((-3.0, 3.6, 4.0), (-.6, 3.2, 4.2), (10.6, 3.4, 3.8)) for q in clump(t, -3.6, w, h, "#5a7a34", "#6d8c3c")] + [q for k in range(5) for q in cypress(10.4, .8 + 1.7 * k, 1.5, 5.6, ("#4d6e34", "#5a7a3c", "#436230"))]
    june("440049947", "Szary dom w winobluszczu z ulami, ul. Zielona 5", "a grey cube house of two floors, a basement and an attic with two small windows: a balcony and a terrace with thin dark bars, overgrown with a vine that hangs from one to the other, stairs along the front; under the terrace stand five beehives, yellow and blue, on crossed legs. Big round thujas and dark pales by the pavement.",
         [22.9618414, 53.8474338], 9.1, 8.1, colors(lead, "#5a4640", umber, "#8a8984", chimney="#8a8884"), 9.0, b, seen="the front and the right side")
    # 7
    walnut, ochre, rust = "#7a5434", "#c0a064", "#7a4a3e"
    F, W, R = ((3.95, 0), (11.0, 0)), ((0, 4.65), (4.0, 4.65)), side(11.0, 14.1)
    b = grained([body([(4.0, 2.9), (11.0, 2.9), (11.0, 3.2), (7.45, 5.75), (4.0, 3.55)], .05, 14.1, walnut)], walnut, "timber") + [pitch(3.5, 3.25, 7.45, 5.78, -.45, 14.4, rust), pitch(7.45, 5.78, 11.45, 2.9, -.45, 14.4, rust), pitch(3.5, 3.16, 7.45, 5.69, -.52, -.45, "#5a3a30", .2), pitch(7.45, 5.69, 11.45, 2.81, -.52, -.45, "#5a3a30", .2)]
    b += [wedge(0, 4.0, 4.65, 14.1, 2.9, 3.65, 4.25, ochre, axis="t"), sheet(-.1, 4.1, 4.5, 14.2, 3.67, 4.3, "#6a4a42", axis="t", over=.1, thick=.1)] + [on(W, 0, 3.95, -.1, 2.95, ochre, out=.02), on(((0, 14.1), (0, 4.65)), 0, 9.45, -.1, 2.95, ochre, out=.02)] + lit(W, [(2.75, 2.2, .95, 2.3, 3)], WHITE) + lit(F, [(3.6, 1.4, 3.55, 4.6, 2), (1.8, 1.1, 1.0, 2.2, 2), (5.2, 1.1, 1.0, 2.2, 2)], WHITE, case=walnut) + [on(F, 0, 7.05, -.1, .8, "#a58a58", out=.03), on(F, 0, 7.05, 2.75, 2.95, "#5a3a2c", out=.06), slab(3.9, 4.02, 4.45, 4.57, .1, 3.5, "#5a3a30")]
    b += lit(R, [(2.0, 1.0, 1.0, 2.3, 2), (6.3, 1.0, 1.0, 2.3, 2), (10.2, 1.0, 1.0, 2.3, 2), (12.4, .9, 1.0, 2.3, 2)], WHITE, case="#7a5a3c", wide=.1, out=.06) + [on(R, 0, 14.1, y, y + .03, "#a5854c", out=.02) for y in (.5, .85, 1.2, 1.55, 1.9, 2.25, 2.6)] + [slab(6.9, 7.5, 7.0, 7.6, 5.3, 6.9, "#4a4644"), slab(7.4, 7.9, 11.0, 11.5, 5.0, 6.2, "#4a4644")]
    b += lane((-1.2, -8.2), (10.6, -8.4), "mesh", "#4a7a54", "#4a7a54", None, 1.2, 2.4, wide=.1) + lane((-5.4, -8.1), (-1.4, -8.2), "iron", "#3c6a48", "#3c6a48", None, 1.35, 2.0, wide=.12) + tree(5.2, -4.6, 4.2, 1.0, 4.4, ("#5f8a34", "#6d9a3c", "#527a2e")) + tree(9.6, -4.0, 3.6, 1.0, 4.0, ("#5f8a34", "#6d9a3c", "#527a2e")) + [q for t, d, c in ((.8, -5.6, "#6d8c3c"), (2.8, -6.4, "#7a3a5a"), (6.2, -7.2, "#c0384a"), (8.4, -7.0, "#e0dcd0"), (4.4, -7.4, "#6d8c3c")) for q in clump(t, d, 1.7, 1.3, "#5f8038", c)]
    b += [dict(shape="loft", axis="d", rect_m=[3.0, 6.0, -7.0, -5.4], from_m=0, to_m=1.6, ends_m=[[3.0, 6.0, 0, .3], [3.2, 5.8, 0, 1.6]], color="#c5d0c8", top="#d0dad2"), dict(shape="loft", axis="d", rect_m=[3.0, 6.0, -5.4, -3.8], from_m=0, to_m=1.6, ends_m=[[3.2, 5.8, 0, 1.6], [3.0, 6.0, 0, .3]], color="#c5d0c8", top="#d0dad2")] + [slab(-5.8, -.6, 10.2, 14.0, 0, 2.3, "#8a5a34", pattern="timber"), slab(-6.0, -.4, 10.0, 14.2, 2.3, 2.5, "#8fa0ae"), on(((-5.8, 10.2), (-.6, 10.2)), 1.2, 4.0, .05, 1.95, "#3a3430", out=.04)]
    june("440049999", "Drewniany dom z ochrową przybudówką, ul. Zielona 7", "a low timber house with its gable to the road, walnut-brown level boards under a rust-brown sheet roof, one white window in the gable; an ochre wing with a flat roof fills the corner at the left, the long right side is clad in ochre shingles; it stands higher than the road behind a garden of roses, fruit trees and a foil tunnel, with a timber garage at the back.",
         [22.9617201, 53.8472875], 11.0, 14.1, colors(walnut, rust, WHITE, "#a58a58", side=ochre, chimney="#4a4644"), 2.9, b, cap=[.2, 10.8, 4.9, 13.9], low=[(-1, 3.92, -1, 4.62, .05)], walls="timber", facades={"right": dict(plain=True)}, seen="the gable, the front of the wing and the right side")
    # 11
    peach, zinc, stone, choco = "#e6cdb8", "#9fb0b8", "#a58a68", "#6a4434"
    G, W, R, L = ((0, 1.2), (3.85, 1.2)), ((3.8, 0), (8.6, 0)), side(8.6, 10.1), left(10.1)
    apex, foot_ = (2.0, 11.9), (-.95, 5.9)
    b = saddle(3.85, 8.6, 0, 5.5, 10.1, 9.05, 11.1, 9.2, 7.6, peach, zinc, .3, (0, .3), .1) + [body([(0, 7.6), (3.85, 7.6), (3.85, 9.95), (2.0, 11.8), (0, 7.75)], 1.2, 10.1, peach), pitch(*foot_, *apex, -.7, 10.2, zinc, .12), pitch(*apex, 3.95, 9.85, -.7, 10.2, zinc, .12), pitch(foot_[0] + .06, foot_[1] - .05, apex[0], apex[1] - .07, -.66, 1.2, choco, .05), pitch(apex[0], apex[1] - .07, 3.85, 9.88, -.66, 1.2, choco, .05)]
    b += seams(3.9, 8.8, -.2, 5.5, 8.98, 11.08, "#8a9ca5", .5) + [pitch(foot_[0], foot_[1] - .06, apex[0], apex[1] - .06, -.74, -.7, "#8a9ca5", .2), pitch(apex[0], apex[1] - .06, 3.95, 9.79, -.74, -.7, "#8a9ca5", .2)] + [on(q, 0, z, -.1, 2.72, stone, out=.03) for q, z in ((G, 3.85), (W, 4.8), (L, 8.9))] + [on(R, 0, 10.1, -.1, 2.72, "#c98a50", out=.03)]
    b += [on(W, 0, 4.8, y, y + .025, "#8a7050", out=.04) for y in (.55, 1.1, 1.65, 2.2)] + [on(W, .75 * k + .35 * (j % 2), .75 * k + .35 * (j % 2) + .025, .55 * j, .55 * j + .55, "#8a7050", out=.04) for k in range(1, 6) for j in range(5)] + lit(W, [(2.38, 1.7, 6.9, 8.45, 2), (2.35, 1.7, 3.85, 5.3, 2), (2.4, 1.7, .95, 2.2, 2)], WHITE) + lit(G, [(2.0, 1.7, 6.7, 8.35, 2), (1.6, 1.15, 3.95, 5.25, 2), (1.6, 1.15, 1.0, 2.25, 2)], WHITE) + leaf(G, 2.9, .85, 3.15, 5.25, WHITE, None, ((.14, .86, .1, .94),))
    for y, t0 in ((6.05, .1), (3.0, .3)):
        b += [slab(t0, 3.8, -.35, 1.2, y - .17, y, "#d5b89a")] + grid(((t0, -.3), (3.75, -.3)), 0, 3.7 - t0, y, .95, "iron", "#3a3030") + [slab(t0, t0 + .04, -.3, 1.2, y + v, y + v + .05, "#3a3030") for v in (.3, .6, .9)]
    b += [on(G, 1.45, 2.55, 9.5, 9.56, "#3a3030", out=.05), on(G, 1.6, 2.4, 9.85, 9.9, "#3a3030", out=.05), on(G, 1.7, 1.75, 9.2, 10.4, "#3a3030", out=.05), on(G, 2.25, 2.3, 9.2, 10.4, "#3a3030", out=.05), face(G, [(1.55, 10.4), (2.45, 10.4), (2.0, 11.2)], "#6a7a84", out=.04), slab(3.7, 3.82, -.14, -.02, .1, 9.5, "#9aa5aa")] + dish(.1, -.9, 6.6, .42, None, "#d9dada")
    b += [slab(-1.15, 0, 4.4, 6.0, 0, 2.55, "#d5b89a"), *(slab(-1.15, 0, 4.4 - .29 * k, 4.69 - .29 * k, 0, 2.55 - .26 * k, "#a59a8a") for k in range(1, 10))] + leaf(L, 5.2, .95, 2.6, 4.7, "#7a5a44", WHITE, ((.2, .8, .5, .92),)) + [slab(-1.15, -1.11, 4.4, 6.0, y, y + .05, "#3a3030") for y in (3.0, 3.45)] + lit(L, [(2.4, 1.0, 3.4, 4.6, 2)], WHITE) + lit(R, [(4.6, .8, 9.3, 10.2, 1)], WHITE)
    b += [slab(8.6, 11.6, 1.8, 7.6, 0, 2.2, "#4a4a48"), slab(8.5, 11.8, 1.7, 7.7, 2.2, 2.36, "#5a4440"), slab(10.2, 14.4, -.4, 1.4, 0, 1.75, "#a5683c", pattern="timber"), sheet(10.1, 14.5, -.5, 1.5, 1.85, 2.0, "#b5bcc0", thick=.05)] + lane((-3.6, -5.4), (-1.0, -5.4), "iron", "#2a2826", "#2a2826", None, 1.6, 1.3, wide=.16) + lane((-.8, -5.4), (8.2, -5.0), "iron", "#2a2826", "#2a2826", ("#a5a29a", .2), 1.35, 2.3, wide=.12) + lane((8.4, -5.0), (13.2, -4.8), "iron", "#2a2826", "#2a2826", None, 1.5, 2.4, wide=.18)
    b += [q for t, h in ((.5, 6.2), (1.5, 5.4), (3.7, 5.9)) for q in cypress(t, -1.9, 1.15, h, ("#4d7030", "#5a7e38", "#43622a"))]
    june("440050101", "Trzypiętrowy dom z wychylonym szczytem, ul. Zielona 11", "a tall narrow house in peach render: over its left half a very steep gable leans out in front of two balconies, one slope running down to the first floor like a sail of grey sheet, with an iron ornament under the peak; the right half rises straight with a window on every floor, the ground floor in brown stone slabs; stairs at the left side, slim thujas by the balconies and stacked firewood.",
         [22.9615182, 53.8472131], 8.6, 10.1, colors(peach, zinc, WHITE, stone, chimney="#8a8884"), 7.65, b, cap=[4.0, 8.4, .2, 9.9], low=[(-1, 3.78, -1, 1.18, .05)], seen="the front and both sides")
    # the shed on the meadow
    grey = "#7f7a70"
    F, R = wall(7.2), side(7.2, 6.1)
    b = grained(saddle(0, 7.2, 0, 3.0, 6.1, 2.45, 3.2, 2.4, 2.0, grey, "#6a6660", .3, (.25, .25), .08), grey, "timber_upright") + [on(F, 2.6, 5.4, .05, 2.05, "#a5946c", out=.05, pattern="timber_upright"), on(F, 3.97, 4.03, .05, 2.05, "#5a5448", out=.08), on(F, 2.6, 5.4, 1.0, 1.1, "#8a7a58", out=.08), on(F, 6.2, 6.9, .1, 1.8, "#8f98a0", out=.05)]
    b += [slab(-4.2, 0, .6, 4.8, 0, 1.4, "#8a7a66", pattern="timber_upright"), sheet(-4.3, 0, .4, 5.0, 1.45, 1.95, "#7a746a", axis="t", over=.1, thick=.07), slab(-6.0, -4.6, .4, 3.0, 0, .8, "#7a6a58"), *[q for k in range(4) for q in clump(-8.0 - 3.0 * k, 2.0 + .6 * k, 4.4, 4.6, "#5f8038", "#6d9040")], *tree(3.6, 9.4, 5.0, 1.2, 6.0, ("#5f8038", "#6d9040", "#527234"))]
    june("1106005659", "Szopa z desek na łące, ul. Zielona", "an old shed of upright boards gone grey, a pair of paler doors in front and a lower lean-to at the left, alone in the long grass.",
         [22.9614281, 53.8468628], 7.2, 6.1, colors(grey, "#6a6660", "#5a5448", grey), 2.1, b, walls="timber_upright", seen="the front")


def zielona_even(street):
    """The west side of Zielona, June 2019."""
    june = houses(street("ulica Zielona", "2019-06"))
    # 2
    ash, brick, umber, tarry = "#a8a39c", "#a04a44", "#3a2a26", "#4a3a34"
    F, R, L = wall(10.1), side(10.1, 9.1), left(9.1)
    b = saddle(0, 10.1, 0, 4.6, 9.1, 4.65, 8.65, 4.65, 4.2, ash, brick, .4, (.25, .25)) + seams(-.2, 10.3, -.35, 4.6, 4.35, 8.65, "#8a3f3a", .42) + [on(Q, 0, z, y, y + .025, "#8f8a84", out=.015) for Q, z in ((F, 10.1), (R, 9.1), (L, 9.1)) for y in (1.2, 1.45, 1.7, 1.95, 2.2, 2.45, 2.7, 2.95, 3.2, 3.45, 3.7, 3.95)] + foot((F, R, L), .98, tarry)
    b += lit(F, [(7.45, 1.6, 2.05, 3.6, 2)], WHITE, case=umber, wide=.13) + lit(F, [(1.7, .75, 2.05, 3.75, 1)], WHITE, case=umber, wide=.1) + leaf(F, 4.2, 1.0, 1.05, 3.15, "#d9dcda", umber, ((.2, .8, .3, .92),)) + [slab(3.3, 5.9, -1.3, 0, .82, 1.02, "#8f8d86"), slab(3.4, 3.75, -1.2, -.85, 0, .82, "#3a3634"), slab(4.7, 5.05, -1.2, -.85, 0, .82, "#3a3634")] + flight(8.3, 5.9, 0, 1.02, -1.3, -.15, "#8f8d86", 7, "#8a4038") + grid(wall(5.9, -1.25), 3.35, 5.85, 1.02, .8, "iron", "#8a4038") + pots(3.6, 5.0, -1.1, 1.05, 2, "#c86ab0", "#6d8c48")
    b += [on(F, 8.15, 9.3, .2, .85, "#c5c3bc", out=.04), on(F, 8.6, 9.5, 3.1, 3.3, "#b5a47a", out=.04), slab(9.98, 10.1, -.16, -.04, .1, 4.3, umber), slab(0, .12, -.16, -.04, .1, 4.3, umber)] + lit(R, [(4.4, 1.2, 5.0, 6.8, 3)], WHITE, case=umber, wide=.08) + lit(R, [(1.9, .6, 4.9, 5.6, 1), (7.2, .6, 4.9, 5.6, 1), (2.6, 1.2, 2.0, 3.4, 2), (6.6, 1.2, 2.0, 3.4, 2)], WHITE, case=umber, wide=.08) + [slab(10.1, 11.3, 3.2, 5.8, 4.6, 4.78, "#b5b2aa")] + grid(((11.25, 3.2), (11.25, 5.8)), 0, 2.6, 4.78, .95, "iron", "#2f2a28") + [slab(10.1, 11.25, d, d + .04, y, y + .05, "#2f2a28") for d in (3.22, 5.74) for y in (5.2, 5.65)]
    b += lit(L, [(3.0, 1.2, 2.0, 3.4, 2), (4.6, 1.1, 5.0, 6.3, 2)], WHITE, case=umber, wide=.08) + [slab(3.7, 4.4, 4.2, 4.8, 8.2, 9.6, "#a05a40", pattern="brick"), slab(6.6, 7.5, 4.2, 4.8, 8.2, 9.8, "#4a4240", pattern="brick")]
    b += net((-3.4, -4.1), (9.6, -3.9), "#6a5a5a", high=1.25, gap=2.4) + [on(((9.8, -4.1), (11.8, -4.0)), 0, 2.0, y, y + .05, "#8a3a40", out=.025, near=-.025) for y in (.15, 1.45)] + [on(((9.8, -4.1), (11.8, -4.0)), s, s + .06, 0, 1.6, "#8a3a40", out=.03, near=-.03) for s in (0, 1.0, 1.94)] + [on(((9.8, -4.1), (11.8, -4.0)), .06 + .24 * k, .1 + .24 * k, .2, 1.45, "#8a3a40", out=.012, near=-.012) for k in range(8)] + spruce(-1.6, -1.4, 3.6, 10.5, "#5f7f80") + clump(-3.8, -2.6, 3.8, 4.2, "#5f8038", "#6d9040")
    june("440050156", "Dom w szarym sidingu na wysokiej podmurówce, ul. Zielona 2", "a one-storey house in level grey boards on a high dark base, under a brick-red sheet roof: a small landing with steps to the side and thin red rails, windows in dark brown surrounds, a balcony high in the right gable; a tall blue spruce, wire mesh on mismatched posts and an old wine-red gate.",
         [22.9622120, 53.8478975], 10.1, 11.2, colors(ash, brick, WHITE, tarry, door="#d9dcda", chimney="#a05a40"), 4.3, b, cap=[.2, 9.9, .2, 8.9], low=[(3.38, 6.52, 9.12, 12, 3.4)], seen="the front, whose left half is blurred in the picture, and the right gable")
    # 4
    maple, tin, tarred, frost = "#7a4838", "#a5b0b6", "#3f3430", "#e9ebea"
    F, R, L, D = wall(8.8), side(8.8, 7.3), left(7.3), ((1.7, .95), (5.55, .95))
    b = grained(saddle(0, 8.8, 0, 3.7, 7.3, 3.05, 7.05, 3.1, 2.7, maple, tin, .5, (.55, .35)), maple, "timber") + seams(-.5, 9.1, -.45, .9, 2.6, 4.05, "#8f9ba2", .5) + seams(5.8, 9.1, .9, 3.7, 4.05, 7.05, "#8f9ba2", .5) + seams(-.5, 1.4, .9, 3.7, 4.05, 7.05, "#8f9ba2", .5)
    b += [dict(q, pattern="timber") if q["color"] == tarred and "pattern" not in q else q for q in lid(1.7, 5.55, .95, 3.9, 6.1, 7.15, tarred, tin, base=3.6, over=.45, out=.6, thick=.12)] + lit(D, [(.7, .85, 4.25, 5.8, 1), (1.9, .85, 4.25, 5.8, 1), (3.1, .85, 4.25, 5.8, 1)], "#5a4a42", case=tarred, wide=.06, glass="#8fa5b0") + [on(D, s - .04, s + .04, 4.7 + .1 * k, 5.4 - .12 * k, "#dfe6e8", out=.1) for k, s in enumerate((1.9, 3.1))]
    b += lit(F, [(1.8, 1.75, 1.05, 2.5, 2), (6.85, 1.75, 1.05, 2.5, 3)], frost, sill="#4a3028") + [on(Q, 0, z, .1, .95, "#8a5240", out=.03, pattern="timber_upright") for Q, z in ((F, 8.8), (R, 7.3), (L, 7.3))] + [on(F, 0, 8.8, .95, 1.03, "#5f382c", out=.05), slab(8.6, 8.72, -.16, -.04, .1, 2.9, "#a5b0b6"), slab(.02, .14, -.16, -.04, .1, 2.9, "#a5b0b6"), on(F, 8.05, 8.25, 2.35, 2.6, "#8a9a7a", out=.05)] + dish(.45, -.35, 2.25, .38, None, "#a5a8a8") + gutter(8.8, 0, 2.95, "#a5b0b6", .5)
    b += lit(R, [(3.6, .9, 4.0, 5.2, 2), (2.2, 1.0, 1.1, 2.4, 2)], frost) + lit(L, [(3.6, .9, 4.0, 5.2, 2), (3.6, 1.0, 1.1, 2.4, 2)], frost) + [slab(5.7, 6.2, 3.8, 4.3, 6.6, 7.9, "#5a4640", pattern="brick")] + [slab(-.55, .0, 0, .04, 2.55, 2.62, tarred)]
    b += lane((-3.0, -2.2), (7.4, -2.1), "pales", "#5a3330", "#a5604a", ("#a5a096", .3), 1.4, 2.5, wide=.12) + lane((7.6, -2.1), (9.2, -2.1), "pales", "#5a3330", "#8a4a40", None, 1.4, 1.6, wide=.14) + lane((9.4, -2.1), (15.0, -2.1), "pales", "#5a3330", "#8a4a40", None, 1.4, 2.8, wide=.14) + clump(-2.4, -.8, 2.4, 3.0, "#5f8038", "#6d9040") + tree(12.4, 1.4, 5.0, 1.2, 6.2, ("#5a7e34", "#6a8f3e", "#4d6e2c"))
    june("440050218", "Drewniany dom z przeszkloną facjatą, ul. Zielona 4", "a timber house stained maple-brown, level boards above and upright ones along the foot, with wide white windows; out of the seamed silver roof grows a broad dormer of old, almost black boards with three tall panes, two of them with etched ornaments; brown pales with rounded heads.",
         [22.9619412, 53.8476887], 8.8, 9.4, colors(maple, tin, frost, "#8a5240", chimney="#5a4640"), 2.8, b, cap=[.2, 8.6, .2, 7.1], low=[(-1, 9, 7.32, 12, 2.7)], walls="timber", seen="the front and, behind the trees, the right side")
    # 6
    brick_, cream, bluish, zinc, wood = "#b5946a", "#cdb588", "#9aa3ad", "#b0b8bc", "#6a3f30"
    F, R, L = wall(10.6), side(10.6, 10.0), left(10.0)
    b = saddle(0, 10.6, 0, 5.0, 10.0, 6.3, 10.1, 6.3, 5.8, brick_, zinc, .4, (.3, .3)) + seams(-.3, 10.9, -.35, 5.0, 6.04, 10.1, "#98a2a7", .45)
    speck = [(Q, .15 + .52 * i + .26 * (j % 2), 2.72 + .29 * j) for Q, z in ((F, 10.6), (R, 10.0), (L, 10.0)) for j in range(11) for i in range(int(z / .52) - 1) if (i * 7 + j * 5 + len(str(Q))) % 5 < 2]
    b += [on(Q, s, s + .26, y, y + .09, ("#a5553c", "#d8c79c", "#8a6248")[int(s * 10 + y * 7) % 3], out=.012) for Q, s, y in speck] + foot((F, R, L), 2.5, bluish)
    b += lit(F, [(2.45, 1.6, 3.65, 5.35, 2), (8.2, 1.75, 3.6, 5.35, 2)], WHITE, sill="#4a4644") + [on(F, a, z, 5.4, 5.7, "#a5643f", out=.03, pattern="brick") for a, z in ((1.5, 3.4), (7.2, 9.2))] + [on(F, 1.2, 3.95, .05, 2.4, "#d5d8d8", out=.045), on(F, 1.3, 3.85, .05, 2.3, wood, out=.06), *(on(F, 1.3 + .3 * k, 1.33 + .3 * k, .05, 2.3, "#4d2d24", out=.075) for k in range(1, 9))] + [slab(9.95, 10.2, -.2, 0, 5.0, 5.35, "#4a4a4a")]
    b += lit(L, [(4.8, 1.6, 7.0, 8.6, 2), (7.4, .55, 7.15, 7.8, 1), (4.8, .5, 9.05, 9.6, 1)], WHITE) + lit(L, [(2.2, .55, 7.1, 7.75, 1)], "#b5a88c") + lit(R, [(4.8, 1.5, 7.0, 8.5, 2), (2.6, 1.2, 3.7, 5.2, 2), (7.2, 1.2, 3.7, 5.2, 2)], WHITE) + [slab(4.6, 5.3, 4.7, 5.3, 9.7, 11.1, "#8a3f34", pattern="brick"), slab(-.02, .12, -.18, -.04, .1, 6.1, "#8f9aa0"), slab(10.48, 10.62, -.18, -.04, .1, 6.1, "#8f9aa0")] + gutter(10.6, 0, 6.2, "#8f9aa0", .4)
    b += [slab(a, a + .35, -2.6, -.3, 0, h, "#4a3434", pattern="brick") for a, h in ((.75, .8), (4.05, .6))] + [slab(a - .1, a + .45, -2.75, -2.3, h, h + .16, "#7a4038") for a, h in ((.75, .8), (4.05, .6))] + [slab(1.1, 4.0, -4.2, 0, -.05, .02, "#a5a5a0"), slab(4.4, 10.6, -4.2, 0, -.05, .02, "#a86a5e"), slab(-.5, -.1, -3.6, -.2, 0, 1.3, "#4a3434", pattern="brick"), slab(-.6, 0, -3.8, -3.3, 1.3, 1.45, "#7a4038")]
    june("440050223", "Dom z cegły z odzysku nad garażem, ul. Zielona 6", "a one-storey house raised over a garage, its walls laid bare in mixed second-hand bricks, straw-yellow with red and brown ones among them, over a smooth blue-grey ground floor: a brown ribbed garage door with low dark brick walls beside the ramp, two white windows under flat brick arches, seamed silver roof with a red chimney; the left gable has a window and three tiny ones.",
         [22.9617557, 53.8475811], 10.6, 11.1, colors(brick_, zinc, WHITE, bluish, chimney="#8a3f34"), 5.9, b, cap=[.2, 10.4, .2, 9.8], low=[(1.18, 3.82, 10.02, 12, .05)], walls="brick", seen="the front, blurred in the middle, and the left gable")
    # 8
    snow, plum, tarry = "#dfe4e8", "#8a4644", "#3f2f2c"
    F, R, L = wall(10.5), side(10.5, 8.9), left(8.9)
    b = saddle(0, 10.5, 0, 4.6, 8.9, 3.3, 6.95, 3.3, 2.9, snow, plum, .4, (.4, .2)) + seams(-.4, 10.7, -.35, 4.6, 3.02, 6.95, "#75393a", .5) + [on(Q, 0, z, y, y + .025, "#b9c2c9", out=.015) for Q, z in ((F, 10.5), (R, 8.9), (L, 8.9)) for y in [.35 + .26 * k for k in range(11)]] + [face(Q, [(8.9 * (.03 + .065 * k), 3.4 + .47 * k), (8.9 * (.97 - .065 * k), 3.4 + .47 * k), (8.9 * (.97 - .065 * k), 3.43 + .47 * k), (8.9 * (.03 + .065 * k), 3.43 + .47 * k)], "#b9c2c9", out=.015) for Q in (R, L) for k in range(7)]
    b += lit(F, [(2.75, 1.5, 1.0, 2.7, 3), (8.0, 1.45, 1.0, 2.7, 3)], WHITE, case="#cbd2d8", wide=.14) + lit(L, [(4.4, 1.1, 3.9, 5.1, 2), (2.6, 1.2, 1.1, 2.5, 2)], WHITE) + lit(R, [(3.4, .9, 3.9, 5.1, 1), (6.2, 1.2, 1.1, 2.5, 2)], WHITE) + gutter(10.5, 0, 3.15, tarry, .4, (.05, 10.45)) + [slab(6.9, 7.9, 4.3, 4.9, 6.5, 7.6, "#8a8680"), slab(6.8, 8.0, 4.2, 5.0, 7.6, 7.72, "#6a6660"), on(F, 9.8, 9.95, 2.6, 2.9, "#2a2828", out=.05)]
    b += hedge(-1.0, 11.6, -2.6, 1.4, 0, 1.45, ("#4d6e2e", "#5a7c36", "#426026")) + net((11.9, -2.0), (14.8, -2.0), "#3c6a54", high=1.5, gap=1.45) + leaves(11.4, 15.0, 1.5, 2.6, -2.0, ("#5f8a34", "#6d9a3c", "#527a2e")) + [slab(10.6, 15.6, 1.4, 6.8, 0, 2.5, "#dcc09a"), slab(10.55, 15.7, 1.2, 7.0, 2.5, 2.7, "#4f5a50"), on(((10.6, 1.4), (15.6, 1.4)), 1.6, 4.4, .05, 2.2, "#4a3830", out=.05)]
    june("440050145", "Biały domek za strzyżonym żywopłotem, ul. Zielona 8", "a low house in white level boards under a plum-red sheet roof, two windows set in shallow frames; a dense clipped hedge hides its foot, a creeper makes a green arch over the wire gate, a cream garage stands at the right.",
         [22.9615490, 53.8474405], 10.5, 11.2, colors(snow, plum, WHITE, "#b9c2c9", chimney="#8a8680"), 3.0, b, cap=[.2, 10.3, .3, 8.7], low=[(6.08, 8.52, 9.02, 12, 2.2)], seen="the front above the hedge and both gables from along the road")
    # 10
    block, joint, conc, bars = "#b8b3ab", "#918c85", "#9c988f", "#3a3634"
    F, R, L = wall(9.0), side(9.0, 8.0), left(8.0)
    b = villa(0, 9.0, 0, 8.0, 9.4, 10.8, "#8d8a88", over=.3) + [on(Q, 0, z, 9.2, 9.42, "#6a4038", out=.28) for Q, z in ((F, 9.0), (R, 8.0), (L, 8.0))] + blockwork(F, 0, 9.0, .1, 9.2, joint, .28, .62) + blockwork(R, 0, 8.0, .1, 9.2, joint, .28, .62)
    b += lit(F, [(2.55, 1.15, 8.4, 9.0, 1), (6.8, 1.15, 8.4, 9.0, 1), (6.8, 1.7, 6.4, 7.9, 2), (6.85, 1.7, 3.5, 5.0, 2)], WHITE) + [q for y in (5.45, 2.6) for q in (*leaf(F, 1.75, .9, y, y + 2.35, WHITE, None, ((.12, .88, .08, .95),)), *lit(F, [(2.85, 1.2, y + .85, y + 2.3, 1)], WHITE))] + lit(R, [(4.9, .95, 6.7, 8.1, 1), (6.8, 1.0, 7.25, 8.05, 1), (4.8, .85, 3.7, 5.2, 1), (6.5, .95, 5.4, 6.25, 1), (2.5, 1.5, 1.35, 2.25, 2)], WHITE) + [on(R, 1.6, 3.1, 3.7, 5.2, "#a5a098", out=.03), on(R, 2.0, 2.06, 3.7, 5.2, joint, out=.04)]
    b += [slab(-1.0, 6.9, -1.4, 0, 5.15, 5.35, conc), slab(.1, 5.0, -1.4, 0, 2.35, 2.55, conc), on(F, 1.0, 3.7, .05, 2.3, "#6a2f2c", out=.05), on(F, 2.32, 2.36, .05, 2.3, "#4a201e", out=.07), slab(.1, .5, -1.4, 0, 0, 2.35, block), slab(4.2, 5.0, -1.4, 0, 0, 2.35, block)] + [slab(t - .025, t + .025, -1.38, -1.33, 5.35, 6.35, bars) for t in (-.9, .9, 2.8, 4.8, 6.8)] + grid(wall(5.0, -1.35), .1, 4.4, 2.55, .9, "iron", bars) + flight(7.9, 5.0, 0, 2.55, -1.4, -.25, conc, 11, bars)
    b += [on(wall(9, -1.38), .7, 1.2, 2.7, 3.45, "#d9dde0", out=.02), on(wall(9, -1.38), 1.5, 2.3, 2.7, 3.5, "#a83a30", out=.02), slab(7.6, 8.5, 3.4, 4.0, 10.3, 11.8, "#6a3a30", pattern="brick"), slab(5.6, 6.2, 3.8, 4.3, 10.4, 11.2, "#6a3a30", pattern="brick")] + dish(.2, -.45, 7.9, .4, None, "#8f9294") + lit(L, [(4.0, 1.2, 6.4, 7.8, 2), (4.0, 1.2, 3.5, 4.9, 2)], WHITE)
    b += lane((-4.6, -9.0), (18.4, -8.4), "iron", bars, bars, None, 1.45, 3.4, wide=.22) + net((18.6, -8.4), (26.4, -8.2), bars, high=1.5, gap=2.6) + clump(-3.4, -4.8, 4.2, 2.6, "#7a9448", "#8aa552") + clump(10.6, -1.0, 2.2, 1.7, "#7a9a4c", "#6d8c42") + tree(17.0, -1.6, 3.2, .9, 3.6, ("#8ab03c", "#7aa034", "#98bc48")) + net((18.5, -8.2), (18.5, -1.0), "#6a6a66", high=1.6, gap=2.4) + spruce(12.0, 2.0, 1.6, 3.0, "#5f7f38")
    X = ((18.9, -3.9), (26.7, -3.6))                                            # garages of ribbed sheet on the next plot
    b += [slab(18.9, 22.8, 1.2, 1.35, 0, 2.3, "#8a8f90"), slab(18.9, 19.0, -3.8, 1.35, 0, 2.35, "#8f9596"), slab(22.75, 26.7, -3.75, 1.35, 0, 2.3, "#a3aaab"), slab(18.8, 26.8, -3.9, 1.5, 2.33, 2.45, "#7a3f34")] + ribbed(((22.75, -3.75), (26.7, -3.75)), 0, 3.95, .05, 2.3, "#8b9394", .28, .02) + [on(((22.75, -3.75), (26.7, -3.75)), s, s + .07, .05, 2.3, "#6a3830", out=.05) for s in (0, 2.1, 3.85)] + [face(((22.75, -3.75), (26.7, -3.75)), [(.05, a), (.15, a), (2.1, z), (2.0, z)] if a < z else [(.05, a), (2.0, z), (2.1, z), (.15, a)], "#6a3830", out=.05) for a, z in ((.1, 2.2), (2.2, .1))]
    june("440049797", "Dom z surowych bloczków z garażem pod balkonem, ul. Zielona 10", "a tall cube house whose walls of pale grey blocks were never rendered: small attic windows under a brown eave, two balconies on the left half, the lower one over a wine-red garage door with stairs climbing to it along the front; a wide lawn behind plain black bars, and on the next plot a pair of garages of ribbed sheet, one of them open.",
         [22.9610370, 53.8471905], 9.0, 8.0, colors(block, "#8d8a88", WHITE, block, door="#6a2f2c", chimney="#6a3a30"), 9.1, b, seen="the front and the right side")
    # 14
    vanilla, cocoa, terra, choc = "#e9dfcb", "#7a4c44", "#a5705c", "#5a3230"
    F, W, R, L = wall(11.1, 2.8), ((3.75, 0), (7.85, 0)), ((11.1, 2.8), (11.1, 11.8)), ((0, 11.8), (0, 2.8))
    b = saddle(0, 11.1, 2.8, 7.3, 11.8, 5.95, 8.5, 5.95, 5.5, vanilla, cocoa, .4, (.35, .35)) + [body([(3.75, 5.0), (7.85, 5.0), (7.85, 5.6), (5.8, 7.55), (3.75, 5.6)], 0, 5.6, vanilla), pitch(3.4, 5.27, 5.8, 7.57, -.35, 5.6, cocoa, .12), pitch(5.8, 7.57, 8.2, 5.27, -.35, 5.6, cocoa, .12)]
    b += [on(Q, a, z, y, y + .24, terra, out=.02) for Q, a, z, ys in ((W, 0, 1.2, (3.2, 3.62, 4.04, 4.46, 4.88)), (W, 3.6, 4.1, (3.2, 3.62, 4.04, 4.46, 4.88)), (L, 0, 5.4, (3.9, 4.35, 4.8)), (L, 3.4, 9.0, (.95, 1.35, 1.75, 2.15)), (R, 0, 5.2, (4.0, 4.4, 4.8, 5.2)), (F, 9.9, 11.1, (4.0, 4.4, 4.8, 5.2))) for y in ys] + foot((F, W, R, L, ((3.75, 2.8), (3.75, 0)), ((7.85, 0), (7.85, 2.8))), .62, "#8a4a40")
    b += [slab(3.6, 8.0, -1.4, 0, 2.75, 2.95, "#c5bfb2"), slab(7.5, 8.0, -1.4, -.9, 0, 2.75, "#a5786a"), slab(3.6, 4.0, -1.4, -1.0, 0, 2.75, "#a5786a"), *grid(wall(8.0, -1.35), 3.65, 7.95, 2.95, .85, "boards", choc), slab(3.6, 3.68, -1.3, 0, 3.2, 3.3, choc), slab(7.92, 8.0, -1.35, 0, 3.7, 3.8, choc), slab(7.92, 8.0, -1.35, 0, 3.3, 3.4, choc), sheet(3.2, 8.4, -1.6, 0, 5.05, 5.45, choc, over=.1, thick=.09)] + [slab(t - .04, t + .04, -1.4, -1.32, 2.95, 5.05, "#4a2c2a") for t in (3.75, 5.8, 7.9)] + [on(wall(9, -1.68), 3.15 + .24 * k, 3.3 + .24 * k, 4.72, 5.05, choc, out=.02) for k in range(22)]
    b += [q for k in range(4) for q in ([slab(3.9 + 1.02 * k, 4.8 + 1.02 * k, -1.62, -1.42, 3.72, 3.92, "#a5582c")] + clump(4.35 + 1.02 * k, -1.52, .8, .35, "#6d9a40", "#8ab050", 3.88))] + lit(W, [(1.9, 1.6, 3.0, 4.85, 2)], "#5a2420", case="#5a2420", wide=.08) + leaf(W, 3.05, .85, 2.97, 4.95, "#5a2420", None, ((.2, .8, .3, .92),)) + lit(W, [(2.1, .75, 1.35, 2.45, 1)], WHITE) + [on(W, 1.7, 2.5, 1.2, 1.28, choc, out=.12)] + flight(1.9, 3.6, .2, 2.95, -1.4, -.35, "#c5bfb2", 12, choc)
    b += lit(F, [(2.15, 1.65, 4.0, 5.3, 2), (2.2, 1.7, 1.05, 2.45, 2), (9.0, 1.65, 4.1, 5.5, 2), (9.0, 1.65, 1.1, 2.4, 2)], WHITE, sill=choc) + lit(L, [(3.65, 1.0, 6.55, 7.9, 1)], "#6a4a34") + lit(R, [(4.7, 1.05, 6.55, 7.9, 1), (6.2, 1.2, 1.15, 2.6, 2)], WHITE) + [on(W, 2.05, 2.1, 5.75, 6.75, "#2f2a28", out=.05), face(W, [(1.85, 5.95), (2.0, 5.8), (2.3, 5.95), (2.35, 6.2), (2.1, 6.3), (2.2, 6.1), (2.05, 5.95)], "#2f2a28", out=.06), face(W, [(2.1, 6.75), (2.25, 6.6), (2.2, 6.4), (2.1, 6.45)], "#2f2a28", out=.06)] + dish(6.6, -.5, 3.1, .45, L) + dish(8.0, -.5, 3.3, .35, L, "#c5c8c8")
    b += [sheet(7.9, 12.6, -.4, 2.8, 2.55, 3.0, "#5a5450", over=.05, thick=.08), slab(12.3, 12.42, -.3, -.18, 0, 2.55, choc), slab(7.95, 8.07, -.3, -.18, 0, 2.55, choc), *(on(((8.0, -.42), (12.6, -.42)), .2 * k, .2 * k + .13, 1.95, 2.55, choc, out=.02) for k in range(23)), on(((8.0, -.25), (11.2, -.25)), 0, 3.2, .05, .95, choc, out=.02, pattern="timber_upright"), slab(8.6, 10.6, -.45, -.25, .95, 1.1, "#a5582c"), *(q for k in range(3) for q in clump(8.9 + .7 * k, -.35, .6, .35, "#c8485a", "#6d9a40", 1.08))]
    b += [slab(4.2, 4.9, 7.0, 7.6, 8.0, 9.3, "#8a4238", pattern="brick"), slab(6.6, 7.4, 7.0, 7.6, 8.0, 9.3, "#8a4238", pattern="brick"), slab(-.05, .07, 2.66, 2.78, .1, 5.7, choc), slab(11.03, 11.15, 2.66, 2.78, .1, 5.7, choc)]
    b += [on(((-4.6, -2.7), (15.4, -2.5)), .22 * k + .02, .22 * k + .19, .05, 1.15 + .22 * abs((k % 12) / 6 - 1) ** 2 + .05 * (k * 5 % 3), ("#4a2f2c", "#55352f", "#432a28")[k % 3], out=.05, near=-.04) for k in range(90)] + [on(((-4.6, -2.7), (15.4, -2.5)), 0, 20, y, y + .09, "#432a28", out=-.05, near=-.1) for y in (.35, .95)] + [on(((-4.6, -2.7), (15.4, -2.5)), 0, 20, -.1, .05, "#a5a096", out=.1, near=-.1)] + clump(9.8, -1.6, 3.2, 2.0, "#6d9a34", "#7fac3e") + leaves(3.6, 4.4, 1.6, 4.0, -1.5, ("#6d9a34", "#7fac3e", "#5f8a2e")) + tree(-3.6, 2.0, 3.4, .8, 4.2, ("#5f8038", "#8a5a34", "#6d9040"))
    june("440050179", "Waniliowy dom z ukwieconym balkonem, ul. Zielona 14", "a vanilla-coloured house with brick-red stripes running round its corners: from the middle comes a gable with an iron violin key, a balcony of chocolate boards full of flower boxes under a fringed roof and open wooden stairs climbing to it; a second fringed roof shelters a terrace at the right, two satellite dishes hang on the left side, and the fence is made of round dark stakes whose tops rise and fall in waves.",
         [22.9609399, 53.8470507], 11.1, 11.8, colors(vanilla, cocoa, WHITE, "#8a4a40", chimney="#8a4238"), 5.6, b, cap=[.2, 10.9, 3.0, 11.6], low=[(-1, 3.72, -1, 2.78, .05), (7.88, 12, -1, 2.78, .05), (3.77, 7.83, .03, 2.78, 5.2)], seen="the front and both sides")


DATES.update({
    "440236245": (1970, 1984, "cube house with a bay under a flat roof"),
    "440237379": (1985, 2000, "wide-gabled house, finished and rendered between 2012 and 2024"),
    "440236217": (1960, 1975, "house with a balcony before its attic"),
    "440236597": (1948, 1962, "timber house"),
    "440236346": (1958, 1972, "low house with a small bay"),
    "440237425": (1985, 2000, "house with an arcade under its terrace and a stepped roof"),
    "440236306": (1970, 1984, "cube house behind a garage with a terrace on top"),
    "440236353": (1965, 1980, "timber or block house clad in boards, with a taller back"),
    "440236359": (1975, 1990, "house with arches under its balcony"),
    "440237541": (1978, 1992, "cube house with a bay that carries a balcony"),
    "440237133": (1978, 1992, "cube house under repair in July 2012"),
    "440237199": (1972, 1986, "cube house clad in boards over a wide ground floor"),
    "440236246": (1974, 1988, "cube house with a balcony round its corner"),
    "440236297": (1974, 1988, "cube house with a sunken garage"),
    "440237329": (1975, 1995, "workshop with a flat over its garages"),
    "440236871": (1965, 1980, "cube house by the forest"),
})


def scroll(line, s0, s1, y, high, color, step=.42):
    """A balustrade of thin bars with a ring bent into every field, the work of a village smith."""
    b, n = [on(line, s0, s1, v, v + .04, color, out=.02, near=-.02) for v in (y + .08, y + high - .04)], max(1, round((s1 - s0) / step))
    g = (s1 - s0) / n
    for k in range(n):
        s, m = s0 + g * k, y + high * .55
        b += [on(line, s, s + .025, y, y + high, color, out=.015, near=-.015)] + [face(line, [(s + g * .5 + a * .13, m + c * .17), (s + g * .5 + a * .1, m + c * .13), (s + g * .5 + d_ * .1, m + e * .13), (s + g * .5 + d_ * .13, m + e * .17)][::w], color, out=.012, near=-.012)
                                                                                for a, c, d_, e, w in ((-1, 0, 0, 1, -1), (0, 1, 1, 0, -1), (1, 0, 0, -1, -1), (0, -1, -1, 0, -1))]
    return b


def looped(p0, p1, color, *, high=1.05, gap=2.6, step=.17):
    """A fence of thin bars whose tops are bent over into small loops, between round posts."""
    long = ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    line, m = (p0, p1), max(2, round(long / step))
    b = lane(p0, p1, "mesh", color, None, None, high - .12, gap)
    for k in range(m):
        s = long * (k + .5) / m
        b += [on(line, s, s + .02, .12, high, color, out=.01, near=-.01), on(line, s, s + .1, high, high + .02, color, out=.01, near=-.01), on(line, s + .08, s + .1, high - .12, high, color, out=.01, near=-.01)]
    return b


def crossed(line, s0, s1, y, n, color, high=1.0):
    """A timber balustrade of fields crossed by two diagonals."""
    g = (s1 - s0) / n
    b = [on(line, s0, s1, v, v + .1, color, out=.05, near=-.03) for v in (y + .06, y + high - .08)] + [on(line, s0 + g * k - .06, s0 + g * k + .06, y, y + high + .1, color, out=.06, near=-.06) for k in range(n + 1)]
    for k in range(n):
        a, z, p, q = s0 + g * k + .06, s0 + g * (k + 1) - .06, y + .16, y + high - .08
        b += [face(line, [(a, p), (a + .1, p), (z, q), (z - .1, q)], color, out=.035), face(line, [(z - .1, p), (z, p), (a + .1, q), (a, q)], color, out=.02)]
    return b


def arched(p0, p1, color, lattice, *, gap=2.2, low=.12, high=1.2, rise=.4, base=("#a5a298", .15)):
    """A panel fence of level boards whose fields end in an arch filled with lattice."""
    line, long = (p0, p1), ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    n = max(1, round(long / gap))
    g, b = long / n, [on(line, 0, long, -.1, base[1], base[0], out=.1, near=-.1)] if base else []
    for k in range(n + 1):
        b += [on(line, g * k - .06, g * k + .06, 0, high + .3, color, out=.06, near=-.06)]
    for k in range(n):
        a, w = g * k + .06, g - .12
        b += [on(line, a, a + w, low + (high - low) * j / 7, low + (high - low) * (j + .9) / 7, color, out=.02 + .015 * (j % 2), near=-.02) for j in range(7)]
        top = [(a + w * i / 8, high + .12 + rise * (1 - ((i - 4) / 4) ** 2)) for i in range(9)]
        b += [face(line, [(s, y - .07), (t, z - .07), (t, z), (s, y)], color, out=.035, near=-.035) for (s, y), (t, z) in zip(top, top[1:])] + [on(line, a, a + w, high, high + .05, color, out=.035, near=-.035)]
        for i in range(1, 8):
            s, y = top[i]
            b += [face(line, [(s - .02, high + .05), (s + .02, high + .05), (min(a + w, s + .2) + .02, min(y, top[min(8, i + 1)][1]) - .06), (min(a + w, s + .2) - .02, min(y, top[min(8, i + 1)][1]) - .06)], lattice, out=.012),
                  face(line, [(s - .02, high + .05), (s + .02, high + .05), (max(a, s - .2) + .02, min(y, top[max(0, i - 1)][1]) - .06), (max(a, s - .2) - .02, min(y, top[max(0, i - 1)][1]) - .06)], lattice, out=-.002, near=-.014)]
    return b


def chevron_mesh(t, d, long, high=.8):
    """A low lattice fence that runs into the plot."""
    return lane((t, d + long), (t, d), "lattice", "#7a6a4a", "#5a4a3a", None, high, long, wide=.08)


def arcade(line, s0, s1, high, openings, crown, color, deep, thick=.3):
    """A wall in front of a sheltered walk: solid but for openings with segmental heads, given as (from, to) along the line; `crown` is their highest point."""
    d, cuts = line[0][1], [s0, *(v for o in openings for v in o), s1]
    b = [slab(line[0][0] + a, line[0][0] + z, d, d + thick, 0, high, color) for a, z in zip(cuts[::2], cuts[1::2]) if z - a > .05]
    for a, z in openings:
        n, w = 8, z - a
        arch_ = [(a + w * k / n, crown - .55 * ((k - n / 2) / (n / 2)) ** 2) for k in range(n + 1)]
        b += [face(((line[0][0], d), (line[0][0] + 30, d)), [(s, y), (t, v), (t, high), (s, high)], color, out=0, near=-thick) for (s, y), (t, v) in zip(arch_, arch_[1:])]
    return b + ([slab(line[0][0] + s0, line[0][0] + s0 + thick, d + thick, d + deep, high - .3, high, color), slab(line[0][0] + s1 - thick, line[0][0] + s1, d + thick, d + deep, high - .3, high, color)] if deep > thick else [])


def body_side(w, points, color):
    """A solid with a convex cross section given as (into the plot, height), running along the whole street front of a house w metres wide."""
    return face(((w, 0), (w, 30)), points, color, out=0, near=-w)


def brickframe(line, s, w, y0, y1, color, wide=.32, out=.035):
    """A frame of brick slips laid round a window."""
    return [on(line, s - w / 2 - wide, s + w / 2 + wide, y0 - .12, y1 + wide, color, out=out, pattern="brick")]


def perstunska_west(street):
    """Perstuńska from Waryńskiego to the bend, the west side, July 2012, with the corner seen again in September 2024."""
    july, sept = houses(street("ulica Perstuńska", "2012-07")), houses(street("ulica Ludwika Waryńskiego", "2024-09"))
    # the corner, on the west
    dun, lead, frost, pale = "#a3987f", "#7d7f7e", "#eceae4", "#b5ab98"
    U, B, R, L = wall(9.2, 1.4), ((4.7, 0), (9.3, 0)), side(9.2, 9.7), left(9.7)
    b = villa(0, 9.2, 1.4, 9.7, 7.3, 8.95, "#6d6a66", over=.35) + [on(U, 0, 9.2, 6.95, 7.32, frost, out=.3), slab(8.9, 9.06, 1.22, 1.36, .1, 7.0, "#8f9294"), on(R, 1.4, 9.7, 7.0, 7.3, frost, out=.28), on(L, 0, 8.3, 7.0, 7.3, frost, out=.28)]
    b += lit(U, [(2.08, 1.8, 4.45, 5.95, 3), (6.9, 1.05, 4.55, 5.95, 2), (2.07, 1.85, 1.5, 2.95, 2)], WHITE) + leaf(U, 5.95, .72, 3.6, 5.95, frost, None, ((.15, .85, .45, .95),)) + lit(B, [(2.25, 2.1, 1.45, 2.95, 3)], WHITE) + [sheet(4.4, 9.6, -.35, 1.4, 3.4, 3.6, "#a5a8a6", over=0, thick=.1), on(B, .7, 4.0, 1.3, 3.15, "#8f8f8c", out=.02)]
    b += lit(R, [(7.45, 1.45, 4.55, 5.95, 2), (7.5, 1.5, 1.7, 3.1, 2), (11.3, 1.15, 4.6, 5.8, 2)], WHITE) + [on(R, s - .28, s + .28, 6.62, 6.88, "#4a4844", out=.04) for s in (3.5, 7.55)] + [on(Q, a, z, -.1, .75, pale, out=.03) for Q, a, z in ((R, 1.4, 13.0), (B, 0, 4.6), (U, 0, 4.7))] + dish(2.5, .3, 3.9, .48, side(9.5, 9)) + dish(6.9, .3, 3.6, .42, side(9.5, 9), "#4a4e52") + lit(L, [(3.2, 1.2, 4.6, 5.9, 2), (6.4, 1.2, 1.5, 2.9, 2)], WHITE)
    b += [wedge(1.7, 9.0, 9.7, 13.0, 5.9, 6.5, 6.25, dun), sheet(1.7, 9.0, 9.7, 13.0, 6.52, 6.27, "#6d6a66", over=.2, thick=.1)] + leaves(3.6, 4.6, .1, 3.6, 1.2, ("#6d9a34", "#7fac3e", "#5f8a2e"))
    b += hedge(-6.0, 11.0, -5.6, 1.3, 0, 1.35, ("#4d6e2a", "#5a7c32", "#426022")) + hedge_in(11.2, 12.4, -5.0, 17.0, 0, 1.35, ("#4d6e2a", "#5a7c32", "#426022"))
    sept("440236245", "Szary dom na rogu za żywopłotem, ul. Waryńskiego 79 na rogu Perstuńskiej", "a cube house in old dun render at the corner: a low bay under a flat sheet roof fills half of the front, over it a white door leads out on to the roof; white windows, a pale cornice, two dishes and two attic vents on the side towards Perstuńska; a creeper climbs in the corner and a clipped thuja hedge runs round the garden.",
         [23.0050436, 53.8362017], 9.3, 13.0, colors(dun, "#6d6a66", WHITE, pale), 7.25, b, cap=[.3, 8.9, 1.6, 9.5], low=[(4.6, 9.4, -1, 1.38, 3.3), (1.6, 9.4, 9.72, 14, 5.9)], seen="the front in September 2024 and the side over Perstuńska in July 2012")
    # 1
    beige, apricot, oxblood, band = "#b0a08a", "#d8b078", "#7a3028", "#c5a08a"
    F, U, R = wall(10.2), wall(14.2, 3.4), side(14.2, 15.5)
    b = [wedge(5.0, 14.2, 3.4, 7.4, 6.2, 6.95, 8.0, beige), wedge(5.0, 14.2, 7.4, 15.5, 5.9, 8.0, 6.1, beige), sheet(4.8, 14.4, 3.1, 7.4, 6.93, 8.08, "#6a5a54", over=0, thick=.1), sheet(4.8, 14.4, 7.4, 15.8, 8.08, 6.1, "#6a5a54", over=0, thick=.1)]
    b += [on(U, 5.0, 14.2, y, y + .09, band if k % 2 else "#d5cbbb", out=.03 + .02 * k) for k, y in enumerate((6.1, 6.55, 6.68, 6.8))] + lit(U, [(7.4, 2.1, 4.45, 5.85, 3), (11.15, 1.4, 4.45, 5.8, 2), (11.1, 1.45, 1.35, 2.8, 2)], WHITE) + [on(U, s - .35, s + .35, 6.24, 6.5, "#4a4440", out=.05) for s in (7.84, 11.14)] + [on(U, 10.2, 14.2, -.1, .55, "#cfc8ba", out=.03), slab(10.4, 11.6, 2.4, 3.4, 3.05, 3.2, "#a5764a"), slab(13.95, 14.1, 3.2, 3.36, .1, 6.8, "#8f8f8c")]
    b += [slab(-.2, 10.45, -.35, 3.4, 3.42, 3.58, "#5a5450"), on(F, .1, 3.2, -.05, 2.7, oxblood, out=.04, pattern="timber_upright"), *(on(F, .2 + .5 * k, .62 + .5 * k, 1.75, 2.5, "#5a666c", out=.06) for k in range(6)), on(F, 1.63, 1.68, -.05, 2.7, "#5a201a", out=.08), slab(3.65, 3.85, -.16, -.02, 0, 3.4, "#7a4038")] + lit(F, [(7.6, 4.0, 1.3, 2.75, 5)], oxblood) + [on(F, 5.5, 9.7, 1.12, 1.22, "#8a5a50", out=.12), slab(9.95, 10.1, -.16, -.02, .1, 3.4, "#7a4038"), on(F, 9.75, 9.85, 2.2, 2.5, "#5a4a40", out=.03)]
    b += scroll(wall(10.2, -.2), 0, 10.2, 3.58, 1.0, oxblood) + scroll(((10.2, -.2), (10.2, 3.3)), 0, 3.4, 3.58, 1.0, oxblood) + lit(R, [(7.2, .75, 4.3, 5.4, 1), (8.4, .75, 4.3, 5.4, 1), (13.2, .8, 4.0, 5.2, 1), (13.2, .8, 1.3, 2.5, 1)], WHITE) + [on(R, 3.4, 15.5, -.1, .5, "#cfc8ba", out=.03), slab(7.4, 8.0, 7.4, 8.0, 7.4, 9.0, "#6a5a50")]
    b += lane((3.9, -2.6), (12.6, -1.6), "pales", "#7a4038", "#7a4038", ("#a5a298", .15), 1.35, 2.6, wide=.12) + lane((12.9, -1.6), (16.6, -1.2), "iron", "#9a3428", "#9a3428", None, 1.35, 1.8, wide=.16) + [q for t, c in ((5.0, "#eceae0"), (6.6, "#8aa04a"), (8.2, "#eceae0"), (10.6, "#e0b83c"), (11.8, "#eceae0")) for q in clump(t, -2.6, 1.2, 1.1, "#6d8c3c", c)] + clump(8.4, -1.2, 1.5, 1.5, "#7a9a5a", "#6d8c4c")
    july("440236306", "Dom za garażem z tarasem na dachu, ul. Perstuńska 1", "a cube house set back behind a long apricot ground floor: an oxblood garage gate with a row of panes, one wide window of five lights with lace curtains and, on the roof of it all, a terrace railed with thin oxblood bars and rings; the house itself in grey-beige render with a striped cornice; pales grown through with daisies.",
         [23.0053559, 53.8362966], 14.2, 16.6, colors(beige, "#6a5a54", WHITE, "#b5a58c"), 5.9, b + [on(F, 0, 10.2, -.1, 3.42, apricot, out=.02), on(((10.15, 0), (10.15, 3.4)), 0, 3.4, -.1, 3.42, apricot, out=.02), on(((0, 7.0), (0, .6)), 0, 6.4, -.1, 3.42, apricot, out=.02)],
         cap=[5.2, 14.0, 3.6, 15.3], low=[(-1, 4.96, -1, 7.6, 3.42), (4.96, 10.18, -1, 3.38, 3.42)], seen="the front and the right side")
    # 3
    mint, green, frost = "#d3dfd6", "#1f7a55", "#eef0ec"
    F, B, R, L, K_ = ((0, 2.65), (9.1, 2.65)), ((3.0, 0), (6.1, 0)), ((9.1, 2.7), (9.1, 8.9)), ((0, 10.8), (0, 2.6)), ((9.1, 8.9), (11.2, 8.9))
    side_ = ((9.1, 0), (9.1, 14))
    b = [wedge(0, 9.1, 2.65, 7.0, 2.9, 3.25, 7.05, mint), wedge(0, 9.1, 7.0, 10.8, 2.9, 7.05, 6.3, mint), wedge(2.3, 9.1, 10.8, 13.7, 2.9, 6.3, 5.75, mint), wedge(9.1, 11.2, 8.9, 13.7, 2.9, 6.65, 5.75, mint)]
    b += [sheet(-.3, 9.4, 2.2, 7.0, 2.9, 7.1, green, over=0), sheet(-.3, 9.4, 7.0, 10.8, 7.1, 6.32, green, over=0), sheet(2.1, 11.4, 10.8, 14.0, 6.32, 5.75, green, over=0), sheet(9.1, 11.4, 8.6, 10.8, 6.78, 6.32, green, over=0)] + seams(-.3, 9.4, 2.2, 7.0, 2.9, 7.1, "#186546", .55)
    b += [slab(3.0, 6.1, 0, 2.7, 2.6, 2.95, mint), sheet(2.8, 6.3, -.3, 2.6, 2.9, 3.2, green, over=0, thick=.1)] + lit(F, [(1.5, 1.7, 1.15, 2.6, 3), (7.55, 1.4, 1.2, 2.6, 2)], frost, case=green, wide=.1) + lit(B, [(1.55, 1.5, 1.2, 2.55, 2)], frost, case=green, wide=.1)
    b += [on(q, 0, z, y, y + .025, "#b5c5ba", out=.012) for q, z in ((F, 9.1), (B, 3.1), (R, 6.2), (K_, 2.1), (L, 8.2)) for y in (.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5)] + [on(q, 0, z, -.1, .5, "#3f8a62", out=.03) for q, z in ((F, 3.0), (((6.1, 2.65), (9.1, 2.65)), 3.0), (B, 3.1), (R, 6.2), (K_, 2.1), (L, 8.2))] + [slab(t - .05, t + .05, d - .08, d + .04, .1, 3.0, green) for t, d in ((.03, 2.56), (9.06, 2.56), (3.0, -.06), (6.1, -.06), (11.15, 8.8))]
    b += lit(side_, [(7.4, .95, 4.2, 5.35, 1)], frost, case=green, wide=.08) + lit(side_, [(7.6, .8, 1.2, 2.4, 1)], frost, case=green, wide=.08) + [on(R, 1.6, 3.8, 1.0, 2.7, "#e4ebe6", out=.03), on(R, 1.7, 3.7, 1.1, 2.6, "#c9d5cd", out=.045, pattern="timber_upright")] + leaf(K_, .95, .9, .75, 2.7, "#3a2f2a", green, ((.2, .8, .4, .92),)) + steps(9.3, 11.0, 7.2, 8.9, .72, 5, "#8a5a50", "#3a3a38") + [sheet(9.2, 11.0, 7.9, 8.9, 3.0, 4.3, green, over=.1, thick=.08)]
    b += [q for t, d in ((9.35, 7.0), (11.2, 7.1)) for q in pots(t, t + .4, d, 0, 1, "#8a4a3c", "#c0384a")] + [q for q in clump(11.0, 8.7, .6, .5, "#b0287a", "#c84a8c", 1.7)] + [slab(3.9, 4.5, 6.7, 7.3, 6.8, 8.0, "#6a5048", pattern="brick")] + lit(L, [(3.0, 1.1, 1.2, 2.5, 2), (5.0, .9, 4.3, 5.4, 2)], frost, case=green, wide=.08)
    b += lane((-1.0, -1.0), (9.2, -1.3), "iron", "#4a9a5a", "#e8e6de", ("#e0ddd2", .25), 1.15, 2.5, wide=.3, cap="#d5d2c6") + net((9.4, -1.3), (9.8, 4.8), "#4a9a5a", high=1.1, gap=2.0) + lane((14.8, -.8), (14.4, 7.0), "iron", "#4a9a5a", "#4a9a5a", None, 1.2, 2.6, wide=.08) + cypress(6.6, 1.2, 1.2, 2.3) + [q for t, d, c in ((1.4, .4, "#8a2a3c"), (4.4, -.8, "#b0385a"), (5.6, -.7, "#d8c84a"), (8.0, .8, "#6d9a40"), (2.6, -.2, "#6d9a40")) for q in clump(t, d, .9, .8, "#6d8c40", c)] + [q for k in range(7) for q in cypress(15.6, -.2 + 1.35 * k, 1.5, 2.7, ("#4d7030", "#5a7e38", "#43622a"))]
    b += [slab(9.8, 14.2, -1.2, 14.0, -.05, .1, "#b5a8a5")]
    july("440236353", "Miętowy dom pod zielonym dachem, ul. Perstuńska 3", "a house clad in pale mint boards with everything else in fresh green: a steep seamed roof on the street side, a much flatter one behind, green frames round white windows, a square bay in the middle and a green awning over the side steps, flowerpots on every tread and a hanging basket; white piers with green bars and a garden full of flowers.",
         [23.0055850, 53.8364343], 11.2, 13.7, colors(mint, green, frost, "#3f8a62", chimney="#6a5048"), 2.9, b, cap=[2.5, 8.9, 2.9, 13.5], low=[(3.0, 6.1, -1, 2.62, 2.62)], seen="the front and the right side")
    # 5
    chalk, rustred, iron = "#e4e2de", "#8a5a50", "#4a3a38"
    F, U, R, L = wall(8.7), wall(8.7, 2.4), ((8.7, 2.4), (8.7, 11.6)), ((0, 11.6), (0, 2.4))
    b = saddle(0, 8.7, 2.4, 7.0, 11.6, 5.75, 8.0, 5.9, 5.5, chalk, rustred, .4, (.3, .3)) + seams(-.3, 9.0, 2.0, 7.0, 5.56, 8.0, "#7a4c44", .5)
    b += arcade(F, 0, 8.7, 3.05, ((.35, 2.55), (6.15, 8.35)), 2.75, chalk, 2.4) + [slab(-.1, 8.8, -.1, 2.4, 3.05, 3.25, "#cfcbc2"), slab(2.9, 5.8, .02, 2.4, 0, 3.05, chalk), slab(0, 8.7, .3, 2.4, 0, .3, "#a5a098")] + lit(((2.9, .02), (5.8, .02)), [(1.2, 1.4, 1.0, 2.35, 3)], WHITE) + lit(wall(8.7, 2.4), [(7.2, 1.2, 1.1, 2.4, 2)], WHITE) + leaf(wall(8.7, 2.4), 1.5, .95, .3, 2.45, "#5a3a30", None, ((.2, .8, .5, .92),))
    b += scroll(F, 0, 8.7, 3.25, .95, iron) + scroll(((8.68, 0), (8.68, 2.4)), 0, 2.4, 3.25, .95, iron) + scroll(((.02, 2.4), (.02, 0)), 0, 2.4, 3.25, .95, iron) + lit(U, [(1.7, 1.0, 3.95, 5.1, 2), (6.35, 1.4, 3.95, 5.15, 2)], WHITE) + leaf(U, 3.7, .85, 3.27, 5.15, WHITE, None, ((.14, .86, .1, .94),)) + lit(R, [(4.3, 1.1, 3.9, 5.0, 2), (4.3, 1.1, 1.0, 2.2, 2)], WHITE) + lit(L, [(4.8, 1.1, 3.9, 5.0, 2), (4.8, 1.1, 1.0, 2.2, 2)], WHITE)
    b += [slab(5.4, 6.2, 6.8, 7.4, 7.6, 8.8, "#5a4640", pattern="brick")] + foot((R, L), .45, "#a5a098") + net((-1.0, -9.6), (8.6, -9.4), "#8a4a40", high=.95, gap=3.2) + chevron_mesh(-1.2, -9.4, 11.0) + [q for k in range(6) for q in cypress(-2.4, -8.4 + 1.5 * k, 1.5, 2.8, ("#4d7030", "#5a7e38", "#43622a"))] + [q for t, d in ((2.0, -5.6), (4.6, -4.8), (6.0, -7.4)) for q in clump(t, d, 1.4, .9, "#6d9040", "#7aa04a")] + clump(9.8, -4.6, 3.4, 2.6, "#5f8038", "#6d9040")
    july("440236359", "Biały dom z arkadami pod balkonem, ul. Perstuńska 5", "a white house under a red-brown sheet roof, set back on a lawn: the whole front of the ground floor comes forward, two round-headed openings either side of a closed middle, and carries a long balcony with thin iron bars and rings.",
         [23.0056700, 53.8366113], 8.7, 14.7, colors(chalk, rustred, WHITE, "#a5a098", chimney="#5a4640"), 5.5, b, cap=[.9, 7.6, 2.7, 14.5], low=[(-1, 9, -1, 2.38, .05)], seen="the front and the right side")
    # 7
    lemon, band, brickred, umber, blood = "#dccf8c", "#d8c04a", "#8a4a42", "#3a2c28", "#7a3a30"
    F, W, B, R, L = ((4.6, 0), (9.2, 0)), ((0, 1.4), (4.6, 1.4)), ((4.9, -1.9), (9.2, -1.9)), side(9.2, 9.5), left(11.1)
    b = hipblocks(0, 9.2, 0, 9.5, 7.45, 9.5, "#5a4c48", over=.4) + [on(R, 0, 9.5, 4.05, 4.3, band, out=.025), on(W, 0, 4.6, 4.05, 4.3, band, out=.025), on(L, 0, 9.7, 4.05, 4.3, band, out=.025)]
    b += [slab(4.9, 9.2, -1.9, 0, .8, 3.45, lemon), slab(4.9, 9.2, -1.9, 0, -.1, .8, blood, pattern="brick"), slab(4.75, 9.4, -2.1, 0, 3.45, 3.6, umber)] + foot((W, R, L), .8, blood, pattern="brick") + scroll(((4.8, -2.0), (9.35, -2.0)), 0, 4.55, 3.6, .95, "#4a3428") + scroll(((9.33, -2.0), (9.33, 0)), 0, 2.0, 3.6, .95, "#4a3428") + scroll(((4.82, 0), (4.82, -2.0)), 0, 2.0, 3.6, .95, "#4a3428")
    for Q, s, w, y0, y1, n in ((W, 1.8, 1.4, 4.7, 6.1, 2), (W, 1.77, 1.4, 1.5, 2.9, 2), (B, 2.4, 1.4, 1.45, 2.8, 1), (R, 6.35, 1.6, 4.8, 6.35, 2), (R, 6.35, 1.7, 1.85, 3.3, 2), (F, 1.0, 1.1, 4.7, 6.1, 1)):
        b += brickframe(Q, s, w, y0, y1, brickred) + lit(Q, [(s, w, y0, y1, n)], WHITE, out=.06)
    b += brickframe(F, 3.0, 1.5, 3.65, 6.0, brickred) + lit(F, [(3.3, .8, 4.6, 5.95, 1)], WHITE, out=.06) + leaf(F, 2.6, .75, 3.65, 5.95, WHITE, None, ((.14, .86, .35, .94),)) + lit(R, [(2.2, 1.0, 6.75, 7.25, 2), (6.5, 1.0, 6.85, 7.35, 2), (6.3, .9, .15, .6, 2)], WHITE) + lit(L, [(6.8, .9, 6.7, 7.3, 2), (2.6, 1.1, 6.7, 7.3, 2), (3.0, 1.5, 4.6, 6.1, 2), (2.4, .7, 1.5, 2.8, 1), (3.6, .7, 1.5, 2.8, 1), (7.6, .8, .15, .55, 1)], WHITE)
    b += [slab(9.1, 9.24, -.2, -.06, .1, 7.3, umber), slab(5.0, 5.6, 4.2, 4.8, 8.9, 10.4, "#6a4a40", pattern="brick"), *leaf(W, 3.8, .95, .8, 2.9, umber, None, ((.2, .8, .5, .92),)), *steps(3.2, 4.6, -.4, 1.4, .8, 5, "#a59a90", "#4a3428"), on(W, .25, .85, .5, 1.3, "#c5c8c8", out=.06), slab(-3.6, 3.0, -7.0, 10.0, -.05, .02, "#a59a8a")]
    b += looped((4.0, -5.0), (12.6, -5.1), "#7a4a40", gap=2.9) + looped((12.8, -5.1), (13.0, 9.0), "#7a4a40", gap=2.9) + clump(6.4, -4.0, 2.6, 3.4, "#5f7a34", "#6d8c3c") + clump(9.6, -3.6, 2.8, 1.8, "#6d8c3c", "#b5a84a") + tree(12.0, 1.4, 2.8, .7, 3.6, ("#7a9a5a", "#8aa868", "#6d8c4e")) + [q for k in range(4) for q in clump(11.0 + .3 * (k % 2), 2.8 + 1.7 * k, 1.8, .8, "#6d8c3c", "#7a9a48")] + clump(12.0, 11.0, 4.6, 4.6, "#5f8a34", "#6d9a3c")
    july("440237541", "Żółty dom z ceglanymi obramieniami, ul. Perstuńska 7", "a lemon-yellow cube house at the bend of the street, a deeper yellow band between its floors and every window set in a frame of dark red brick slips; a square bay carries a balcony with iron rings before a sheltered door, the base is faced with the same brick; an orchard garden behind brown bars bent over at the top.",
         [23.0059604, 53.8366845], 9.2, 11.1, colors(lemon, "#5a4c48", WHITE, blood, door=umber, chimney="#6a4a40"), 7.4, b, cap=[.3, 9.0, 1.6, 9.3], low=[(-1, 4.82, 9.52, 12, 6.6)], seen="the front and both sides")


def perstunska_east(street):
    """The east side with the corner house, and the lane beyond the bend, July 2012; the corner again in September 2024."""
    july, sept = houses(street("ulica Perstuńska", "2012-07")), houses(street("ulica Ludwika Waryńskiego", "2024-09"))
    # the corner, on the east
    pearl, coal, oak, steel = "#dcd8cc", "#3f3a3a", "#8a5430", "#c5c8ca"
    W, B, R, L = wall(9.1, 1.0), ((4.5, 0), (9.1, 0)), side(9.1, 9.1), left(12.1)
    b = [body_side(9.1, [(1.0, 4.8), (9.1, 4.8), (9.1, 7.1), (5.2, 9.05), (1.0, 6.55)], pearl), wedge(0, 6.0, 9.1, 12.1, 4.8, 7.1, 5.75, pearl)] + [sheet(-.6, 9.7, .3, 5.2, 6.2, 9.1, coal, over=0, thick=.16), sheet(-.6, 9.7, 5.2, 13.8, 9.1, 4.95, coal, over=0, thick=.16), slab(-.6, 9.7, .22, .3, 6.05, 6.36, "#2f2b2b")]
    b += lit(W, [(3.32, 1.5, 4.1, 5.6, 2), (3.36, 1.5, 1.3, 2.8, 2), (7.2, 1.0, 3.65, 5.65, 1)], oak, glass="#a5a8a6") + leaf(W, 6.25, .85, 3.45, 5.65, oak, None, ((.12, .88, .08, .95),)) + [slab(4.5, 9.1, 0, 1.0, 3.0, 3.35, pearl), slab(4.4, 9.2, -.1, 1.0, 3.33, 3.45, "#8f8c84")] + lit(B, [(2.3, 2.15, .55, 2.85, 3)], oak, glass="#b5b8b4") + [on(q, 0, z, -.1, .4, "#6a625a", out=.03) for q, z in ((((0, 1.0), (4.5, 1.0)), 4.5), (B, 4.6), (R, 9.1), (L, 11.1))]
    b += [q for ln, z in ((((4.45, -.05), (9.15, -.05)), 4.7), (((9.13, -.05), (9.13, 1.0)), 1.05)) for q in [on(ln, 0, z, v, v + .035, steel, out=.02, near=-.015) for v in (3.65, 3.85, 4.05, 4.25, 4.42)] + [on(ln, z * k / 4, z * k / 4 + .04, 3.45, 4.45, steel, out=.02, near=-.02) for k in range(5)]]
    b += lit(L, [(5.35, 1.4, 4.3, 5.8, 2), (8.7, 1.4, 4.3, 5.8, 2), (6.7, .8, 7.35, 8.1, 1), (8.6, 1.3, 1.4, 2.8, 2)], oak) + lit(L, [(4.8, .5, 2.2, 3.1, 1), (5.9, .5, 2.2, 3.1, 1), (9.0, .6, .05, .4, 1)], oak) + [slab(-.02, .12, .84, .98, .1, 6.2, "#2f2b2b"), slab(3.0, 3.9, 5.6, 6.3, 8.5, 10.2, "#b5a070", pattern="brick"), slab(6.4, 6.9, 6.4, 6.9, 8.2, 9.3, "#b5a070", pattern="brick")] + lit(R, [(3.0, 1.2, 4.3, 5.7, 2), (6.4, 1.2, 1.3, 2.7, 2)], oak)
    b += [slab(-2.4, 0, 9.4, 13.6, 0, 3.05, pearl), slab(-2.6, 0, 9.2, 13.8, 3.05, 3.2, "#8f8c84"), slab(-2.3, -2.1, 13.2, 13.4, 3.2, 5.3, coal), sheet(-2.8, 0, 9.2, 13.8, 5.5, 5.2, coal, over=0, thick=.12)] + [on(((-2.55, 13.75), (-2.55, 9.25)), 0, 4.5, v, v + .035, steel, out=.02, near=-.015) for v in (3.45, 3.65, 3.85, 4.05, 4.2)] + lit(((-2.4, 13.6), (-2.4, 9.4)), [(2.1, 1.5, 1.2, 2.5, 3)], oak) + leaf(((0, 13.4), (0, 9.4)), 2.6, 1.6, 3.2, 5.0, "#5a666c", oak)
    b += lane((-2.6, -5.0), (11.4, -4.2), "iron", "#26262a", "#26262a", ("#a5a298", .15), 1.35, 2.8, wide=.16) + lane((11.6, -4.2), (13.4, -4.1), "rays", "#26262a", "#26262a", None, 1.4, 1.8, wide=.16) + [q for k in range(8) for q in cypress(-4.0, -4.6 + 2.1 * k, 1.9, 2.4 + .3 * (k % 2), ("#4d6e30", "#5a7c38", "#426028"))] + [q for t, c in ((3.6, "#c0384a"), (4.6, "#b0305a"), (5.6, "#e8e6da"), (2.2, "#7a9a48"), (.8, "#7a9a48")) for q in clump(t, -1.6, 1.1, .8, "#6d8c40", c)] + [q for t in (12.0, 13.6) for q in clump(t, 2.0, 1.5, 1.1, "#5a7a38", "#6d8c42")]
    sept("440237379", "Jasny dom z szerokim szczytem na rogu, ul. Waryńskiego 81 na rogu Perstuńskiej", "a wide house at the corner, repaired and rendered anew in warm white since 2012: a dark roof with a long back slope that shelters a terrace over the yard, brown window frames with blinds, a small bay with a balcony railed in steel; the gable over Perstuńska with two windows upstairs, a pair of small ones between and one under the peak; arched black iron and thujas.",
         [23.0053046, 53.8360393], 9.1, 12.1, colors(pearl, coal, oak, "#6a625a", chimney="#b5a070"), 4.9, b, cap=[.2, 5.9, 1.2, 11.9], low=[(4.36, 10, -1, .98, 3.0)], seen="the front in September 2024 and the side over Perstuńska, mostly in July 2012")
    # 2
    shell, stone, ink, slate = "#c5beb2", "#a5a3a2", "#4a4a4c", "#4d5054"
    F, R, L = wall(9.1), side(9.1, 8.3), left(10.2)
    b = villa(0, 9.1, 0, 8.3, 7.3, 9.5, slate, over=.35) + [on(F, 0, 9.1, -.1, 3.1, stone, out=.02), on(R, 0, 8.3, -.1, 7.2, stone, out=.02), slab(.3, 7.2, -2.5, 0, 2.95, 3.2, "#b0aca4"), *(slab(t, t + .4, -2.45, -2.05, 0, 2.95, ink) for t in (.35, 4.6, 6.75)), slab(.3, 7.2, -2.5, 0, 0, .3, "#a5a298")]
    b += lit(F, [(2.75, 2.5, 4.25, 5.6, 4), (5.75, .85, 3.4, 5.6, 1), (2.8, 2.5, 1.3, 2.65, 4), (6.1, 1.5, .35, 2.65, 2)], WHITE) + lit(R, [(2.6, 1.2, 4.3, 5.6, 2), (5.8, 1.2, 4.3, 5.6, 2), (4.0, 1.2, 1.3, 2.6, 2)], WHITE) + lit(L, [(3.4, 1.2, 4.3, 5.6, 2), (6.8, 1.2, 4.3, 5.6, 2), (5.0, 1.2, 1.3, 2.6, 2)], WHITE) + [slab(4.2, 4.8, 4.0, 4.6, 9.0, 10.2, "#6a5a54", pattern="brick"), slab(9.0, 9.12, -.16, -.04, .1, 7.1, "#8f9294")]
    b += lane((-2.4, -15.0), (11.8, -13.8), "boards", "#5a332c", "#5a332c", None, 1.7, 3.6, wide=.12) + [q for k in range(5) for q in [slab(10.8 + .02 * (k % 2), 12.0, -9.0 + 2.3 * k, -6.8 + 2.3 * k, 0, 1.2, ("#b5854c", "#a5783f", "#c0905a")[k % 3], pattern="timber")]] + tree(-1.4, -6.0, 3.0, .9, 3.4, ("#7a9a48", "#6d8c3e", "#8aa852")) + tree(1.0, -9.4, 2.4, .8, 3.0, ("#7a9a48", "#6d8c3e", "#8aa852"))
    july("440237133", "Dom w remoncie za brązowym płotem, ul. Perstuńska 2", "a cube house at the back of its plot, under repair in July 2012: warm grey render above and cool grey below, wide windows of four lights, a concrete terrace on three dark pillars not yet railed; stacked firewood along the yard and a tall fence of brown sheet boards. The roof has the slate grey of the newer aerial photograph; how the terrace was finished is not known.",
         [23.0056302, 53.8361629], 9.1, 10.2, colors(shell, slate, WHITE, stone, chimney="#6a5a54"), 7.25, b, cap=[.2, 8.9, .2, 8.1], low=[(-1, 5.38, 8.32, 12, 6.3)], seen="the front")
    # 4
    snow, umber, plum = "#e2e3e1", "#4a3a36", "#6a3a38"
    F, U, R, L, S = ((2.0, 0), (11.1, 0)), ((2.0, 1.8), (11.1, 1.8)), side(11.1, 11.4), ((2.0, 6.2), (2.0, 0)), ((0, 11.4), (0, 6.2))
    b = hipblocks(2.0, 11.1, 1.8, 11.4, 7.0, 9.6, "#5a4e4c", over=.35) + [wedge(0, 2.0, 6.2, 11.4, 6.0, 6.45, 6.95, snow, axis="t"), sheet(-.2, 2.0, 6.0, 11.6, 6.45, 7.05, "#5a4e4c", axis="t", over=0, thick=.1), slab(1.8, 11.4, -.35, 1.8, 3.35, 3.55, umber)]
    b += [on(q, 0, z, y, y + .025, "#bcbfbf", out=.012) for q, z, ys in ((F, 9.1, (.7, .95, 1.2, 1.45, 1.7, 1.95, 2.2, 2.45, 2.7, 2.95, 3.2)), (U, 9.1, (3.9, 4.15, 4.4, 4.65, 4.9, 5.15, 5.4, 5.65, 5.9, 6.15, 6.4, 6.65)), (R, 11.4, [.7 + .25 * k for k in range(11)]), (((11.1, 1.8), (11.1, 11.4)), 9.6, [3.7 + .25 * k for k in range(13)]), (L, 4.4, [.7 + .25 * k for k in range(25)])) for y in ys]
    b += lit(F, [(1.75, 2.0, 1.25, 2.7, 3), (7.4, 1.8, 1.25, 2.7, 2)], WHITE, case=umber, wide=.06) + leaf(F, 4.65, .9, .45, 2.55, "#d5d7d6", umber, ((.35, .65, .35, .9),)) + lit(U, [(2.6, 1.2, 4.3, 5.55, 2), (6.15, 2.0, 4.15, 5.55, 3)], WHITE, case=umber, wide=.06) + scroll(((1.9, -.25), (11.3, -.25)), 0, 9.4, 3.55, .95, "#3a3432") + scroll(((11.28, -.25), (11.28, 1.8)), 0, 2.0, 3.55, .95, "#3a3432") + scroll(((1.92, 1.8), (1.92, -.25)), 0, 2.0, 3.55, .95, "#3a3432") + [q for t in (2.9, 4.4, 6.0, 8.0, 9.6, 10.8) for q in pots(t, t + .5, -.1, 3.95, 1, "#c0384a", "#6d9a40")]
    b += [on(q, 0, z, -.1, .45, plum, out=.03) for q, z in ((F, 9.1), (R, 11.4), (L, 6.2), (S, 5.2), (((0, 6.2), (2.0, 6.2)), 2.0))] + lit(R, [(3.9, .7, 6.4, 6.85, 1), (9.4, .7, 6.4, 6.85, 1), (5.0, 1.5, 4.5, 6.0, 2), (4.4, 1.5, 1.2, 2.6, 2)], WHITE, case=umber, wide=.06) + lit(L, [(4.2, .8, 1.2, 2.7, 1), (3.0, .5, 6.2, 6.8, 1)], WHITE, case=umber, wide=.06) + dish(1.0, -.2, 4.6, .5, side(11.3, 9))
    b += steps(5.6, 7.8, -1.2, 0, .43, 3, "#8a5a54", "#4a4442") + [slab(5.4, 6.1, 6.0, 6.6, 9.1, 10.4, "#8a5038", pattern="brick"), slab(1.85, 1.98, -.3, -.16, .1, 3.4, umber), slab(11.15, 11.28, -.3, -.16, .1, 3.4, umber)]
    b += lane((.6, -2.9), (12.6, -2.8), "mesh", "#3a3a36", None, ("#a5a298", .1), 1.15, 2.2) + [on(((.6, -2.9), (12.6, -2.8)), s - .1, s + .1, 0, 1.3, WHITE, out=.06, near=-.06) for s in (.1, 1.4, 3.8, 5.0, 7.4, 9.8, 12.0)] + [on(((.6, -2.9), (12.6, -2.8)), .2 * k, .2 * k + .02, .1, 1.1, "#4a4a44", out=.008, near=-.008) for k in range(60)] + lane((-3.6, -2.9), (.4, -2.9), "rays", "#4a2f2a", "#4a2f2a", None, 1.3, 2.0, wide=.14) + [q for t in (4.4, 6.9, 9.4, 11.4) for q in cypress(t, -1.6, .8, 1.4, ("#5f7a34", "#6d8c3c", "#7a9444"))] + [slab(-3.4, .4, -3.2, 12.0, -.05, .12, "#a5625a")] + clump(.9, 4.4, 1.2, 1.8, "#6d9048", "#c85a7a")
    july("440237199", "Biały dom z kwiatami na tarasie, ul. Perstuńska 4", "a house clad in white boards: a wide ground floor with two windows and a pale door comes forward and its flat roof is a terrace, railed with dark iron and lined with pots of red flowers; brown corner strips, a wine-red base and drive, white punched posts along the wire fence.",
         [23.0056984, 53.8363506], 11.1, 11.4, colors(snow, "#5a4e4c", WHITE, plum, chimney="#8a5038"), 6.95, b, cap=[2.2, 10.9, 2.0, 11.2], low=[(2.0, 12, -1, 1.78, 3.4), (-1, 1.98, 6.0, 12, 6.4)], seen="the front and both sides")
    # 6
    pistachio, plum, walnut = "#c3cc9e", "#7a4c44", "#6a4028"
    F, W, R, L = ((4.0, 0), (8.3, 0)), ((0, 1.4), (4.0, 1.4)), side(8.3, 9.3), ((0, 9.3), (0, 1.4))
    b = hipblocks(0, 8.3, 0, 9.3, 7.1, 9.4, "#7a4a40", over=.35) + [slab(2.0, 8.5, -1.15, .02, 3.4, 3.58, "#8a5a4a")] + [on(q, 0, z, -.1, .75, plum, out=.03) for q, z in ((F, 4.3), (W, 4.0), (R, 9.3), (L, 7.9))]
    b += lit(W, [(2.35, 1.1, 4.65, 6.05, 2), (2.35, 1.15, 1.75, 3.15, 2)], walnut) + leaf(((4.0, 1.4), (4.0, 0)), .7, .9, .75, 2.95, walnut, None, ((.2, .8, .3, .92),)) + lit(F, [(2.9, .75, 4.2, 5.65, 1), (2.55, 1.65, 1.95, 3.35, 3)], walnut) + leaf(F, 2.05, .8, 3.6, 5.65, walnut, None, ((.14, .86, .35, .93),))
    b += scroll(((2.05, -1.1), (8.45, -1.1)), 0, 6.4, 3.58, .95, "#7a5a40") + scroll(((8.43, -1.1), (8.43, 0)), 0, 1.1, 3.58, .95, "#7a5a40") + scroll(((2.07, 1.4), (2.07, -1.1)), 0, 2.4, 3.58, .95, "#7a5a40") + [q for t, c in ((2.6, "#a0286a"), (4.6, "#c03a4a"), (5.8, "#eceae0"), (7.8, "#a0286a")) for q in clump(t, -1.15, .8, .5, "#6d9a40", c, 4.1)] + steps(2.6, 4.0, -.9, 1.4, .75, 5, "#a06a58", "#6a4a3c")
    b += lit(R, [(2.4, .65, 6.25, 6.8, 1), (5.1, .85, 4.15, 5.6, 1), (5.2, 1.0, 1.4, 2.8, 2)], WHITE, case="#d8dcbc", wide=.08) + lit(R, [(1.6, .7, .1, .55, 1), (7.0, .7, .1, .55, 1)], "#4a4440") + lit(L, [(5.0, .6, 6.2, 6.8, 1), (3.0, .6, 6.2, 6.8, 1), (3.6, .75, 4.2, 5.6, 1), (3.4, .75, 1.8, 3.2, 1), (6.9, .7, .1, .6, 1)], walnut) + [slab(3.0, 4.3, 3.8, 4.4, 8.6, 10.0, "#7a4030", pattern="brick"), slab(8.2, 8.33, -.16, -.03, .1, 6.9, "#5a3a30"), slab(-.03, .1, 1.24, 1.37, .1, 6.9, "#5a3a30")]
    b += net((-4.6, -5.4), (9.6, -5.2), "#3f8a72", high=1.25, gap=2.8, base=("#a5a298", .12)) + lane((9.8, -5.2), (12.6, -5.1), "iron", "#3f8a72", "#3f8a72", None, 1.3, 2.7, wide=.08) + spruce(4.5, -1.9, 3.4, 5.6, "#5a7034") + spruce(.6, -3.6, 1.6, 2.4, "#6d8a5a") + [q for t in (8.0, 9.0) for q in cypress(t, -1.0, .95, 3.0, ("#4d7030", "#5a7e38", "#43622a"))] + [q for t in (3.0, 5.6, 7.6) for q in clump(t, -4.2, .7, .6, "#5a7a38", "#6d8c42")] + [slab(-3.8, -.6, -5.2, 12.0, -.05, .02, "#a5a098")]
    july("440236246", "Pistacjowy dom z balkonem wokół narożnika, ul. Perstuńska 6", "a cube house in pale pistachio render on a plum-brown base with walnut frames: a long balcony with iron rings and boxes of violet and red flowers runs along the front and shelters the steps and the door in the inner corner; a dense spruce by the wall, green mesh along the pavement.",
         [23.0059284, 53.8364473], 8.3, 11.2, colors(pistachio, "#7a4a40", walnut, plum, chimney="#7a4030"), 7.05, b, cap=[.2, 8.1, 1.6, 9.1], low=[(1.68, 5.92, 9.32, 12, 3.4)], seen="the front and both sides")
    # 8
    oat, choc, brickred, conc = "#cfcab4", "#6a4c44", "#a05038", "#a5a196"
    F, W, R, L = ((0, 0), (4.3, 0)), wall(8.8, 1.3), ((8.8, 1.3), (8.8, 9.3)), ((0, 9.3), (0, 1.3))
    b = villa(0, 8.8, 1.3, 9.3, 7.2, 9.2, "#6a4c46", over=.35) + [slab(0, 2.75, 0, 1.3, .45, 3.35, oat), slab(-.1, 4.5, -.2, 1.3, 3.35, 3.52, choc), slab(2.75, 4.4, .0, 1.3, 0, .5, "#a5705c")] + steps(2.8, 4.4, -1.4, 0, .5, 3, "#a5705c", "#4a3432") + [on(q, 0, z, -.1, .5, choc, out=.03) for q, z in ((W, 8.8), (R, 8.0), (L, 8.0), (((0, 0), (2.75, 0)), 2.75), (((0, 1.3), (0, 0)), 1.3))]
    b += lit(((0, 0), (2.75, 0)), [(1.35, 1.4, 1.65, 3.05, 2)], WHITE) + leaf(W, 3.4, .95, .5, 2.75, "#5a2f26", None, ((.2, .8, .45, .9),)) + lit(W, [(6.0, 1.35, 4.85, 6.3, 2), (6.0, 1.35, 1.75, 3.2, 2), (2.0, 1.0, 4.45, 5.9, 2), (1.44, 1.0, 6.45, 6.95, 1), (5.98, .85, 6.45, 6.95, 1)], WHITE, sill=choc) + leaf(W, 1.0, .8, 3.5, 5.9, WHITE, None, ((.14, .86, .1, .94),))
    b += scroll(((-.05, -.12), (4.45, -.12)), 0, 4.5, 3.52, .95, choc) + scroll(((4.43, -.12), (4.43, 1.3)), 0, 1.4, 3.52, .95, choc) + scroll(((-.03, 1.3), (-.03, -.12)), 0, 1.4, 3.52, .95, choc) + lit(R, [(5.9, 1.5, 4.7, 6.2, 2), (5.3, .6, 1.8, 3.2, 1), (6.3, .6, 1.8, 3.2, 1), (1.9, .8, .02, .42, 1)], WHITE) + lit(L, [(5.8, 1.3, 4.5, 5.9, 2), (5.8, 1.3, 1.6, 3.0, 2)], WHITE, sill=choc) + [on(L, 1.3, 2.0, .05, .4, "#3a3432", out=.05), slab(7.4, 8.3, 4.4, 5.1, 7.3, 9.4, brickred, pattern="brick"), slab(8.68, 8.82, 1.12, 1.26, .1, 7.0, choc), slab(-.03, .1, 1.12, 1.26, .1, 7.0, choc), on(W, 8.05, 8.2, 2.5, 2.75, "#4a4a4a", out=.03)]
    # the garage under the back terrace, seen from the lane
    b += [slab(0, 7.0, 9.32, 12.3, 3.1, 3.3, choc), on(((1.1, 12.3), (1.1, 9.3)), .25, 2.75, -.05, 1.75, "#6a4038", out=.05, pattern="timber_upright"), on(((1.1, 12.3), (1.1, 9.3)), .45, 1.4, 1.1, 1.5, "#4a5458", out=.07), on(((1.1, 12.3), (1.1, 9.3)), 1.6, 2.55, 1.1, 1.5, "#4a5458", out=.07)] + scroll(((1.0, 12.2), (1.0, 9.4)), 0, 2.8, 3.3, .95, "#5a4a44") + dish(.6, -.2, 5.2, .4, ((1.0, 12.4), (1.0, 9.0)), "#8f8f8a") + [slab(-3.4, 1.0, 12.2, 12.45, 0, .7, conc), slab(-3.4, 1.0, 9.2, 9.42, 0, .6, "#8a5a50")]
    b += looped((-2.0, -6.4), (13.4, -6.0), choc, gap=2.8) + looped((-3.4, 9.0), (-3.4, -6.4), choc, gap=2.8) + looped((-3.4, 14.6), (-3.4, 12.6), choc, gap=2.3) + [slab(5.4, 7.4, -7.0, 1.2, -.05, .02, "#a5a096")] + clump(.2, -2.6, 2.2, 1.0, "#5a7a3c", "#6d8c48")
    july("440236297", "Kremowoszary dom z garażem w skarpie, ul. Perstuńska 8", "a cube house in greyish cream render with chocolate trims: a small bay at the corner carries a railed balcony that also covers the door and its brick steps, on the lane side a garage is sunk under a back terrace between low concrete walls; a red chimney, brown bars bent over at the top all round the plot.",
         [23.0061696, 53.8365811], 8.8, 12.3, colors(oat, "#6a4c46", WHITE, choc, chimney=brickred), 7.15, b, cap=[.2, 8.6, 1.5, 9.1], low=[(-1, 9, -1, 1.28, .05), (1.08, 7.12, 9.32, 13, 3.1)], seen="the front, the left side over the lane and the right side")
    # the lane: salmon house
    salmon, brickish, tin, bark = "#d5a080", "#b5583a", "#a5b0b4", "#5a3a34"
    U, R, L = wall(8.9, 2.35), ((8.9, 2.35), (8.9, 12.7)), ((0, 10.5), (0, 2.35))
    b = saddle(0, 8.9, 2.35, 7.1, 11.6, 5.3, 8.55, 5.2, 4.9, salmon, tin, .5, (.35, .35)) + seams(-.3, 9.2, 1.9, 7.1, 5.0, 8.55, "#8f9ca2", .5) + [slab(3.1, 6.3, 2.0, 5.5, 5.0, 7.2, salmon), sheet(2.8, 6.6, 1.5, 6.2, 7.15, 7.9, tin, over=0, thick=.1)]
    b += [on(q, 0, z, -.1, 2.95, brickish, out=.02) for q, z in ((U, 8.9), (R, 10.3), (L, 8.1))] + [slab(3.0, 6.4, .1, 2.35, 2.85, 3.0, "#8a5a4a"), slab(3.1, 3.3, .15, .35, 0, 2.85, brickish), slab(6.1, 6.3, .15, .35, 0, 2.85, brickish)] + grid(((3.05, .15), (6.35, .15)), 0, 3.3, 3.0, .95, "iron", bark) + grid(((6.33, .15), (6.33, 2.3)), 0, 2.1, 3.0, .95, "iron", bark) + grid(((3.07, 2.3), (3.07, .15)), 0, 2.1, 3.0, .95, "iron", bark)
    b += lit(R, [(3.7, .65, 4.35, 5.65, 1), (6.4, .65, 4.35, 5.65, 1)], bark) + lit(R, [(2.4, 1.1, 1.2, 2.5, 2), (6.4, 1.1, 1.2, 2.5, 2)], WHITE) + lit(((3.1, 2.0), (6.3, 2.0)), [(2.3, 1.0, 5.35, 6.7, 2)], bark) + leaf(((3.1, 2.0), (6.3, 2.0)), .9, .85, 4.95, 6.75, bark, None, ((.15, .85, .4, .93),)) + lit(U, [(1.5, 1.2, 1.2, 2.5, 2), (7.5, 1.2, 1.2, 2.5, 2)], WHITE) + leaf(U, 4.7, .95, .2, 2.4, bark, None, ((.2, .8, .5, .92),)) + lit(L, [(3.0, 1.1, 1.2, 2.5, 2), (4.0, .9, 5.4, 6.6, 2)], WHITE) + [slab(3.6, 4.3, 7.2, 7.8, 8.1, 9.4, "#8a4a38", pattern="brick")]
    b += hedge(-1.0, 8.6, -2.4, 1.2, 0, 1.2, ("#4d6e30", "#5a7c38", "#426028")) + [q for t, d in ((1.0, .2), (7.6, .4)) for q in cypress(t, d, 1.2, 2.2, ("#4d7030", "#5a7e38", "#43622a"))] + net((9.8, -3.0), (9.6, 10.6), "#6a6a58", high=1.2, gap=2.6) + lane((-5.6, -3.2), (-1.2, -3.2), "rays", "#8a4438", "#8a4438", None, 1.25, 2.1, wide=.14)
    july("440236217", "Łososiowy dom z balkonem pod facjatą, ul. Perstuńska", "a house painted in two colours, brick-orange below and salmon above, under a steep pale sheet roof; the plain gable with two small windows looks down the lane, a dormer with a balcony stands over the entrance. Behind a clipped hedge, so the front is partly guessed.",
         [23.0059261, 53.8369188], 8.9, 12.7, colors(salmon, tin, WHITE, "#8a4a3a", door=bark, chimney="#8a4a38"), 4.9, b, cap=[.2, 8.7, 2.6, 11.4], low=[(3.05, 6.35, -1, 2.33, .05), (5.32, 9, 11.62, 14, 4.0)], seen="the gable over the lane and a part of the front")
    # the timber house
    rosewood, maroon, tin = "#a0705c", "#4f2c2a", "#a9b6ba"
    F, R, L = wall(9.4), side(9.4, 6.5), left(6.5)
    b = grained(saddle(0, 9.4, 0, 3.25, 6.5, 2.95, 6.1, 2.95, 2.6, rosewood, tin, .55, (.45, .45)), rosewood, "timber") + seams(-.45, 9.85, -.5, 3.25, 2.45, 6.08, "#8f9da2", .42) + [on(Q, 0, z, .12, 1.05, "#a87a64", out=.03, pattern="timber_upright") for Q, z in ((F, 9.4), (R, 6.5), (L, 6.5))] + [on(Q, 0, z, 1.05, 1.13, maroon, out=.05) for Q, z in ((F, 9.4), (R, 6.5), (L, 6.5))]
    b += lit(F, [(2.25, 1.25, 1.35, 2.6, 2), (6.95, 1.35, 1.3, 2.65, 2)], WHITE, case=maroon, wide=.22) + lit(R, [(2.0, .7, 3.7, 4.55, 1), (4.4, 1.0, 1.3, 2.5, 2)], WHITE, case=maroon, wide=.1) + lit(L, [(3.2, .7, 3.7, 4.55, 1), (3.2, 1.0, 1.3, 2.5, 2)], WHITE, case=maroon, wide=.1) + [on(F, 0, 9.4, 2.72, 2.86, maroon, out=.1), slab(9.25, 9.4, -.2, -.06, .1, 2.8, "#6a2a2c"), slab(0, .15, -.2, -.06, .1, 2.8, "#6a2a2c")] + dish(.2, -.45, 2.3, .42, None, "#4a4e52")
    b += [slab(5.5, 6.2, 3.0, 3.6, 5.7, 7.0, "#a5603f", pattern="brick"), slab(5.45, 6.25, 2.95, 3.65, 7.0, 7.1, "#6a4a40"), slab(5.7, 6.0, 3.15, 3.45, 7.1, 7.45, "#4a4a4a"), slab(5.55, 6.15, 3.0, 3.6, 7.45, 7.52, "#4a4a4a")] + net((-2.4, -2.4), (8.4, -2.4), "#8a6a50", high=1.15, gap=2.6) + lane((8.6, -2.4), (13.6, -2.3), "mesh", "#7a4c46", "#7a4c46", ("#7a4c46", .35), 1.3, 1.7, wide=.12) + [on(((8.6, -2.4), (13.6, -2.3)), .2 * k, .2 * k + .012, .35, 1.25, "#8a7a6a", out=.006, near=-.006) for k in range(25)]
    b += spruce(3.4, -1.5, 3.2, 3.8, "#7a9a98") + clump(6.6, -1.6, 1.8, 1.7, "#c5b03c", "#8aa04a") + [slab(8.6, 9.0, -.5, -.1, .55, .62, "#8a5a50"), *(slab(8.6 + .37 * i, 8.65 + .37 * i, -.5 + .35 * j, -.45 + .35 * j, 0, .9, "#8a5a50") for i in (0, 1) for j in (0, 1))] + clump(-1.6, -1.2, 2.2, 1.1, "#5f8038", "#6d9040") + [slab(9.8, 13.2, -2.2, 14.0, -.05, .02, "#a5a8a2")]
    july("440236597", "Różanobrązowy dom z desek pod srebrnym dachem, ul. Perstuńska", "a low timber house painted rosy brown, level boards above and upright ones along the foot, with broad maroon surrounds round its white windows; a steep pale sheet roof with fine seams and a brick chimney with a sheet cap; a blue spruce almost hides the middle of the front.",
         [23.0061431, 53.8368211], 9.4, 6.5, colors(rosewood, tin, WHITE, "#8a8478", chimney="#a5603f"), 2.7, b, walls="timber", seen="the front, partly blurred, and the right gable")
    # the low yellow house
    straw, rust, oxide = "#dcc488", "#7a443c", "#7a3a38"
    U, B, R, L = wall(8.4, 1.7), ((2.9, 0), (5.45, 0)), ((8.4, 1.7), (8.4, 10.6)), ((0, 10.6), (0, 1.7))
    b = saddle(0, 8.4, 1.7, 6.2, 10.6, 3.2, 7.2, 3.1, 2.8, straw, rust, .4, (.25, .25)) + seams(-.25, 8.65, 1.3, 6.2, 2.85, 7.2, "#6a3a34", .55)
    b += [body([(2.4, 2.75), (6.0, 2.75), (6.0, 2.95), (4.2, 3.35), (2.4, 2.95)], 0, 2.0, straw), slab(2.4, 2.9, .02, 1.7, 0, 2.8, straw), slab(5.45, 6.0, .02, 1.7, 0, 2.8, straw), pitch(2.2, 2.92, 4.2, 3.38, -.25, 2.6, rust, .1), pitch(4.2, 3.38, 6.2, 2.92, -.25, 2.6, rust, .1)] + lit(((2.4, 0), (6.0, 0)), [(1.8, 1.9, 1.15, 2.6, 4)], oxide) + leaf(U, 1.55, .9, .15, 2.35, "#4a302a", oxide) + [sheet(.7, 2.3, .5, 1.7, 2.35, 2.75, rust, over=0, thick=.07)] + lit(U, [(7.2, 1.1, 1.2, 2.5, 2)], oxide)
    b += lit(L, [(4.0, 1.1, 4.05, 5.4, 2), (6.4, .5, 3.95, 4.5, 1), (4.0, 1.1, 1.2, 2.5, 2)], "#5a3a34") + lit(R, [(4.8, 1.1, 4.05, 5.5, 2), (2.4, .4, 4.05, 4.6, 1), (7.2, .4, 4.05, 4.6, 1), (4.8, 1.1, 1.2, 2.5, 2)], "#5a3a34") + [slab(3.7, 4.9, 6.0, 6.6, 6.8, 7.9, "#8a867e"), slab(3.6, 5.0, 5.9, 6.7, 7.9, 8.0, "#6a665e"), slab(8.24, 8.38, 1.5, 1.64, .1, 3.0, oxide)]
    b += [q for k in range(14) for q in clump(-2.2 + .95 * k, -3.6 + .15 * (k % 2), 1.7, 1.6 + .12 * (k % 3), "#5a8038", "#6d9444")] + net((-3.0, -4.6), (11.0, -4.6), "#5a5a52", high=1.1, gap=2.6) + lane((-6.6, -4.6), (-3.2, -4.6), "iron", "#2f7a52", "#2f7a52", ("#2f7a52", .5), 1.35, 1.7, wide=.12)
    july("440236346", "Niski żółty domek z ganeczkiem, ul. Perstuńska", "a low straw-yellow house under a steep rust-brown sheet roof: a shallow bay with its own flat gable in the middle, a wide window of narrow panes in oxblood frames, the door beside it under a small awning; dense thujas and ivy hide everything below the sills.",
         [23.0063373, 53.8367201], 8.4, 13.3, colors(straw, rust, oxide, "#a5937a", chimney="#8a867e"), 2.8, b, cap=[.2, 8.2, 1.9, 10.4], low=[(-1, 9, -1, 1.68, .05), (2.58, 5.62, 10.62, 14, 2.4)], seen="the front above the hedge and both gables")
    # 12
    olive, moss, wenge = "#bfb878", "#8a8450", "#4a302a"
    F, U, R, L = wall(8.7), wall(8.7, 2.4), ((8.7, 2.4), (8.7, 13.6)), ((0, 13.6), (0, 2.4))
    b = [wedge(0, 8.7, 2.4, 6.2, 6.4, 6.95, 8.2, olive), slab(0, 8.7, 6.2, 6.4, 6.4, 10.1, olive), wedge(0, 8.7, 6.4, 13.6, 6.4, 10.1, 6.95, olive), sheet(-.3, 9.0, 1.9, 6.2, 6.82, 8.25, "#3f3a36", over=0, thick=.12), sheet(-.3, 9.0, 5.8, 13.9, 10.35, 6.85, "#3f3a36", over=0, thick=.14), slab(-.3, 9.0, 5.72, 5.8, 10.2, 10.5, "#8a857a"), slab(-.3, 9.0, 1.82, 1.9, 6.7, 6.95, "#5a4038")]
    b += arcade(F, 0, 8.7, 3.45, ((.25, 2.65), (6.0, 8.3)), 3.2, olive, 2.4) + [slab(2.65, 6.0, .02, 2.4, 0, 3.45, olive), slab(-.15, 8.85, -.2, 2.4, 3.45, 3.62, "#5a3a34"), slab(0, 8.7, .3, 2.4, 0, .5, "#a5a098")] + lit(((2.65, .02), (6.0, .02)), [(1.4, .85, 1.35, 2.7, 2)], WHITE) + lit(U, [(1.5, 1.3, 1.35, 2.7, 2), (7.0, 1.5, 1.2, 2.6, 2)], WHITE) + [on(((6.0, .15), (8.3, .15)), .18 + .3 * k, .32 + .3 * k, .5, 1.2, "#6a3a34", out=.05, near=-.05) for k in range(7)] + [on(((6.0, .15), (8.3, .15)), 0, 2.3, 1.2, 1.32, "#6a3a34", out=.09, near=-.09)]
    b += crossed(((-.05, -.12), (8.75, -.12)), 0, 8.8, 3.62, 6, wenge) + crossed(((8.73, -.12), (8.73, 2.3)), 0, 2.4, 3.62, 2, wenge) + crossed(((-.03, 2.3), (-.03, -.12)), 0, 2.4, 3.62, 2, wenge) + lit(U, [(1.35, 1.3, 4.45, 5.8, 2), (6.9, 1.5, 4.45, 5.8, 2)], WHITE) + leaf(U, 4.0, .85, 3.65, 5.85, "#dfe6e6", None, ((.14, .86, .1, .94),)) + [slab(5.4, 7.0, -.0, .6, 4.62, 4.7, "#e8e6e0"), slab(5.6, 6.8, .6, .7, 4.2, 5.5, "#6a9a4a")]
    b += lit(L, [(4.4, 1.2, 4.6, 6.0, 2), (7.2, 1.3, 2.9, 4.2, 2), (6.6, .9, 6.35, 6.9, 1), (6.4, .8, 8.2, 8.6, 1)], WHITE) + lit(R, [(4.0, 1.2, 4.5, 5.9, 2), (8.0, 1.2, 4.5, 5.9, 2), (5.6, 1.2, 1.4, 2.7, 2)], WHITE) + foot((R, L), .5, moss) + [slab(5.2, 6.2, 6.8, 7.5, 9.6, 10.9, "#4a4440"), slab(8.55, 8.7, -.24, -.1, .1, 3.5, "#5a3a34"), slab(0, .15, -.24, -.1, .1, 3.5, "#5a3a34")]
    b += arched((-1.0, -2.1), (13.6, -2.1), "#6a342c", "#7a4038", gap=2.4) + arched((-4.4, 9.0), (-4.4, -2.0), "#6a342c", "#7a4038", gap=2.4) + lane((-2.4, -2.1), (-1.1, -2.1), "boards", "#6a342c", "#8a4a34", None, 1.6, 1.2, wide=.16) + [slab(1.1, 1.6, -2.35, -2.15, 1.0, 1.4, "#4a5058"), dict(shape="cone", rect_m=[1.0, 1.7, -2.5, -1.9], from_m=1.4, to_m=1.65, color="#3f444c")] + clump(3.6, -1.6, 1.0, 1.1, "#7a9a48", "#8aa852") + tree(-2.0, 5.6, 3.2, 1.2, 4.2, ("#7a9a48", "#6d8c3e", "#8aa852"))
    july("440237425", "Oliwkowy dom z arkadami i drewnianym tarasem, ul. Perstuńska 12", "an olive-yellow house whose ground floor opens in two round arches either side of a closed middle; over them a terrace railed with dark timber fields crossed by diagonals, and the roof climbs in two steps like a saw tooth; the garden is closed by red-brown panels, each ending in an arch of lattice, with a letter box like a little house.",
         [23.0064976, 53.8365900], 8.7, 13.6, colors(olive, "#3f3a36", WHITE, moss, chimney="#4a4440"), 6.4, b, cap=[.2, 8.5, 2.6, 13.4], low=[(-1, 9, -1, 2.38, .05)], seen="the front and, from farther along, the left side")
    # the workshop
    putty, clay, tar, rose = "#c0b898", "#a5604a", "#3f3432", "#cbb9ac"
    F, R, T, E, L = ((5.4, 0), (12.4, 0)), side(12.4, 9.8), ((10.75, 9.8), (10.75, 20.2)), ((5.4, 9.8), (10.75, 9.8)), ((5.35, 9.8), (5.35, 0))
    b = [wedge(5.4, 12.45, 0, 9.8, 2.6, 5.45, 4.55, putty, axis="t"), sheet(5.2, 12.7, -.25, 9.8, 5.47, 4.55, clay, axis="t", over=0, thick=.1), wedge(5.35, 10.75, 9.8, 20.2, 2.6, 7.2, 6.45, rose, axis="t"), sheet(5.2, 11.0, 9.6, 20.4, 7.22, 6.42, "#7a4a40", axis="t", over=0, thick=.1), wedge(0, 5.35, 9.8, 20.2, 2.6, 3.6, 4.6, putty, axis="t"), sheet(-.2, 5.35, 9.6, 20.4, 3.6, 4.65, "#7a6a60", axis="t", over=0, thick=.1)]
    b += [on(F, 2.8, 5.5, .02, 2.7, "#4a322c", out=.05), *(on(F, 2.9 + .87 * k, 3.65 + .87 * k, .12 + .85 * j, .87 + .85 * j, "#5a3e36", out=.065) for k in range(3) for j in range(3)), on(F, 3.6, 4.6, 3.55, 4.75, "#4a322c", out=.05), on(F, 4.06, 4.1, 3.55, 4.75, "#2f201c", out=.07)] + lit(F, [(1.4, .9, 1.1, 2.8, 2)], "#4a322c") + [on(F, 0, 7.0, -.1, .35, "#8a8472", out=.03), slab(12.3, 12.45, -.16, -.02, .1, 4.5, "#7a4a40")]
    b += [sheet(12.4, 14.4, .2, 7.8, 3.05, 2.55, "#5a3a34", axis="t", over=.05, thick=.08), slab(14.2, 14.3, .2, 7.7, .1, 1.1, tar, pattern="timber"), *(slab(14.18, 14.32, d, d + .12, 0, 2.55, tar) for d in (.2, 2.6, 5.1, 7.6)), *(on(((14.25, .2), (14.25, 7.7)), 0, 7.5, 2.0 + .17 * k, 2.1 + .17 * k, "#4a3430", out=.02, near=-.02) for k in range(3))] + leaf(R, 8.65, .9, .1, 2.35, "#4a322c") + [on(R, s - .38, s + .38, 3.65, 4.05, "#4a4440", out=.04) for s in (2.0, 8.0)]
    b += [on(T, 2.0, 4.5, .05, 2.4, "#8a4a30", out=.05), *(on(T, 2.0, 4.5, .45 + .4 * k, .48 + .4 * k, "#6a3824", out=.065) for k in range(5))] + leaf(T, 5.6, .95, .1, 2.3, "#8a4a30", None, ((.2, .8, .5, .9),)) + lit(T, [(3.3, 1.5, 3.85, 5.2, 2), (8.3, 1.2, 1.2, 2.4, 2), (8.4, .9, 3.9, 5.2, 1)], "#6a3a2a") + leaf(T, 7.3, .8, 3.1, 5.2, "#6a3a2a", None, ((.15, .85, .1, .94),)) + [slab(10.75, 11.8, 15.4, 19.6, 2.9, 3.05, "#a5a098")] + grid(((11.75, 15.4), (11.75, 19.6)), 0, 4.2, 3.05, .9, "iron", "#3a3432") + [slab(8.2, 8.8, 14.6, 15.2, 6.4, 8.9, "#8a4a38", pattern="brick"), slab(9.0, 9.5, 6.6, 7.1, 4.6, 6.4, "#8a5a40", pattern="brick")]
    b += [slab(6.2, 12.2, -9.0, 0, -.05, .02, "#a59e94"), slab(5.35, 5.45, -8.6, -.2, 0, .02, "#a59e94")] + tree(2.9, -3.2, 3.2, 1.0, 4.4, ("#7a9a48", "#6d8c3e", "#8aa852")) + looped((1.0, -9.6), (5.0, -9.8), "#6a4038", gap=2.6)
    july("440237329", "Warsztat z mieszkaniem nad garażem, ul. Perstuńska", "a workshop in putty-coloured render under one long slope, with panelled brown gates and a loft hatch above; behind it, higher, a rose-grey flat over garages with a balcony, and between them a brown timber porch with louvres; it closes the yards of two houses and can be seen from both arms of the street.",
         [23.0063760, 53.8364199], 12.6, 20.3, colors(putty, clay, WHITE, "#8a8472", chimney="#8a4a38"), 2.6, b, cap=[.3, 10.5, 10.0, 20.0], low=[(-1, 5.33, -1, 9.78, .05), (12.46, 13, -1, 9.9, .05), (10.78, 13, 9.82, 21, .05)], seen="the gate side and, from the street, the yard side")
    # the house by the forest
    lilac, umber, frost = "#c5c2c6", "#5a4038", "#eceae6"
    F, R, L = wall(9.1), side(9.1, 8.1), left(9.3)
    b = villa(0, 9.1, 0, 8.1, 7.1, 8.4, "#a5907f", over=.3) + [on(Q, 0, z, 3.75, 3.82, "#e0dee0", out=.02) for Q, z in ((F, 9.1), (R, 8.1), (L, 8.1))] + foot((F, R, L), .5, umber) + leaf(F, 5.05, 1.0, .5, 2.6, frost, umber, ((.25, .75, .45, .9),)) + lit(F, [(4.87, .8, 4.25, 5.35, 1)], WHITE)
    b += [sheet(3.6, 6.4, -1.2, 0, 2.75, 3.2, "#6a4a42", over=.05, thick=.08), slab(4.2, 6.0, -1.1, 0, 0, .48, "#8a5a4c")] + steps(4.2, 6.0, -2.0, -1.1, .48, 3, "#8a5a4c", "#4a3a34") + lit(R, [(2.65, 1.3, 4.15, 5.6, 2), (2.2, .6, 1.6, 2.8, 1), (3.15, .6, 1.6, 2.8, 1), (6.2, 1.2, 4.15, 5.6, 2)], WHITE, sill=umber) + lit(L, [(3.0, 1.2, 4.15, 5.6, 2), (3.0, 1.2, 1.6, 2.9, 2)], WHITE, sill=umber) + [slab(9.0, 9.14, -.14, -.0, .1, 6.95, umber), slab(5.6, 6.6, 3.4, 4.1, 7.8, 9.5, "#b5a07a", pattern="brick"), slab(2.6, 3.4, 3.8, 4.4, 7.9, 9.2, "#b5a07a", pattern="brick")]
    b += pots(3.4, 4.2, -1.6, 0, 2, "#a04a3c", "#c0385a") + tree(12.4, 2.0, 3.8, .8, 4.0, ("#7a9a48", "#6d8c3e", "#8aa852")) + net((9.0, -7.6), (13.0, -7.4), "#6a4038", high=1.2, gap=2.0) + net((-4.0, -6.8), (8.6, -7.6), "#7a7a6a", high=1.15, gap=2.8) + looped((11.9, -6.8), (15.5, .4), "#6a4038", gap=2.6) + [q for t, d in ((-2.0, -3.6), (.6, -4.4), (-3.4, .4)) for q in clump(t, d, 2.0, 1.3, "#5a7a38", "#6d8c42")]
    july("440236871", "Liliowoszary dom pod lasem, ul. Perstuńska", "a cube house in pale lilac-grey render with a thin white line between the floors, at the very edge of the pine wood: the door under a brown awning looks to the lawn, brown corner pipes, two pale brick chimneys; at the end of the lane behind wire mesh.",
         [23.0065769, 53.8364065], 9.1, 9.3, colors(lilac, "#a5907f", WHITE, umber, chimney="#b5a07a"), 6.9, b, cap=[.2, 8.9, .2, 7.9], low=[(-1, 4.38, 8.12, 11, 3.4)], seen="the front and the right side")


DATES.update({
    "439564764": (1970, 1988, "blank flat-roofed store of a transport yard"),
    "439564841": (1970, 1988, "double row of garages"),
    "439564797": (1970, 1988, "double row of garages"),
    "439564736": (1970, 1988, "row of garages"),
    "439564680": (1970, 1985, "flat-roofed office block of two storeys"),
    "439564699": (1985, 2005, "house set at an angle to its garages"),
    "439564907": (1970, 1990, "long house under a low roof"),
    "439564822": (1970, 1988, "row of garages"),
    "629977960": (2008, 2019, "row of new garages under a sloping roof"),
    "439564745": (1970, 1988, "row of garages"),
    "439564780": (1970, 1988, "row of garages"),
    "237779735": (1968, 1982, "cube house with corners faced in mosaic"),
    "1085184759": (2014, 2023, "new house with a garage in a second gable"),
    "440236409": (2000, 2011, "log house with a garage wing"),
})


def gates(line, s0, s1, n, high, leafs, pier, *, lintel=.0, step=.42, out=.05):
    """A row of n garage gates between piers: `leafs` are their colours, taken in turn."""
    g, w = (s1 - s0) / n, 2.45 / 3.0
    b = [on(line, s0, s1, high + .02, high + .02 + lintel, pier, out=.03)] if lintel else []
    for k in range(n):
        a, z, c = s0 + g * (k + (1 - w) / 2), s0 + g * (k + (1 + w) / 2), leafs[k % len(leafs)]
        b += [on(line, a, z, .04, high, c, out=out), on(line, (a + z) / 2 - .02, (a + z) / 2 + .02, .06, high - .04, "#3a2c28", out=out + .015)]
        b += [on(line, s0 + g * k, a - .02, .02, high, pier, out=.03), on(line, z + .02, s0 + g * (k + 1), .02, high, pier, out=.03)]
    return b


def blob(line, s, y, w, h, color, out, n=10):
    """An oval field painted on a wall."""
    return face(line, [(s + w / 2 * cos(2 * pi * k / n), y + h / 2 * sin(2 * pi * k / n)) for k in range(n)], color, out=out)


def scrawl(line, s0, s1, y0, y1, tones, n, out=.03):
    """The tangle of slanting, overlapping strokes of a painted wall, without any letters."""
    b, g, h = [], (s1 - s0) / n, y1 - y0
    for k in range(n):
        a, lean, low, high = s0 + g * k, (.55, -.35, .8, -.6, .2)[k % 5], y0 + h * (.0, .22, .08, .3)[k % 4], y1 - h * (.05, .28, .0, .18, .1)[k % 5]
        w, m = g * (1.0, .7, 1.25)[k % 3], (low + high) / 2
        pts = [(a, low), (a + w, low), (a + w + lean * g, high), (a + lean * g, high)]
        pts = [(min(s1, max(s0, s)), y) for s, y in pts]
        b += [face(line, pts, tones[k % len(tones)], out=out + .004 * (k % 4)), face(line, ring([(max(s0, a - g * .3), m - h * .06), (min(s1, a + g * .9), m + h * (.1 - .2 * (k % 2))), (min(s1, a + g * .9), m + h * (.22 - .2 * (k % 2))), (max(s0, a - g * .3), m + h * .06)]), tones[(k + 2) % len(tones)], out=out + .018 + .003 * (k % 3))]
    return b


def yards(street):
    """The garages and yards behind Obrońców Westerplatte, August 2024."""
    aug = houses(street("ulica Obrońców Westerplatte", "2024-08"))
    # the blank store
    chalk, dirt, maroon = "#d8d3c4", "#a5a096", "#6a3230"
    F, R, L = wall(15.9), side(15.9, 9.9), left(9.9)
    b = [slab(-.05, 15.95, -.06, 9.95, 4.35, 4.62, "#c5c0b2"), slab(-.12, 16.02, -.14, -.04, 4.55, 4.68, "#5a4a44"), slab(.2, 15.7, .1, 9.7, 4.5, 4.66, "#7a7a78")] + foot((F, R, L), .38, maroon) + [on(F, 7.6, 7.66, .4, 4.35, "#b5afa0", out=.02), slab(7.55, 7.68, -.16, -.03, .2, 4.4, "#8a4a40"), slab(15.7, 15.84, -.16, -.03, .2, 4.4, "#5a2c2a")]
    b += [on(F, s, s + w, y, y + h, "#8f8d86", out=.015) for s, w, y, h in ((11.0, .5, 3.6, .3), (11.8, .3, 3.0, .45), (12.4, .7, 2.6, .25), (11.2, .3, 2.2, .3), (13.3, .5, 3.5, .5), (13.9, .3, 2.9, .3), (12.6, .4, 1.9, .3), (14.3, .6, 2.3, .22), (13.0, .25, 1.4, .35))] + [on(R, a, a + w, y, y + .06, "#8f8d86", out=.02) for a, w, y in ((.5, 3.0, 3.7), (2.6, 2.2, 2.9), (1.2, 1.8, 2.2), (4.6, 1.5, 3.4))]
    b += lit(R, [(7.4, 2.0, 1.4, 3.2, 3)], maroon) + [on(R, 6.4, 8.4, v, v + .06, maroon, out=.09) for v in (1.98, 2.58)] + lit(L, [(3.0, 2.0, 1.4, 3.2, 3), (7.0, 2.0, 1.4, 3.2, 3)], maroon) + [slab(16.4, 19.4, 5.0, 9.0, 0, 2.4, "#8a3f34"), sheet(16.3, 19.5, 4.9, 9.1, 2.42, 2.75, "#7a3a30", thick=.07)]
    b += lane((-9.0, -4.6), (15.6, -3.4), "mesh", "#7a3a34", "#7a3a34", None, 1.4, 2.7, wide=.1) + [on(((-9.0, -4.6), (15.6, -3.4)), .3 * k, .3 * k + .012, .06, 1.35, "#8a5a50", out=.006, near=-.006) for k in range(82)] + [on(((11.4, -3.75), (13.2, -3.65)), 0, 1.6, .1, 1.0, "#6a2a2a", out=.05, near=-.05)]
    aug("439564764", "Ślepy magazyn przy płocie bazy, ul. Obrońców Westerplatte", "a long flat-roofed store that turns a blank wall to the main road: whitish render patched in grey, a wine-red base and a rusty down pipe in the middle; the windows, barred in maroon, look to the yards on either side; a fence of rusty frames with wire mesh in front.",
        [22.9878655, 53.8355965], 15.9, 9.9, colors(chalk, "#7a7a78", maroon, maroon), 4.3, b, seen="the blank wall and the right side")
    # the double row on the west
    lime, choc, tin, sky = "#d9d5c8", "#5f4438", "#b9c0c2", "#4a8a9c"
    F, G, L, R = wall(6.1), ((6.1, 4.0), (12.5, 4.0)), left(33.2), side(12.55, 33.2)
    greens = ("#4d8a3a", "#b0342c", "#2f5a30", "#d8543a", "#6aa04a", "#8a2a28")
    b = [wedge(0, 6.1, .2, 33.2, 2.4, 2.6, 3.3, lime, axis="t"), wedge(6.1, 12.55, 4.1, 33.2, 2.4, 3.35, 2.75, lime, axis="t"), sheet(-.35, 6.1, .2, 33.4, 2.55, 3.32, tin, axis="t", over=0, thick=.08), sheet(6.1, 12.9, 4.2, 33.4, 3.36, 2.7, tin, axis="t", over=0, thick=.08), slab(0, 6.1, 0, .2, 2.4, 3.3, lime), slab(6.1, 12.5, 4.0, 4.2, 2.4, 3.3, "#cdc49c")] + [slab(t - .12, t + .12, d - .12, d + .12, 3.0, 3.62, "#a5aaac") for t in (3.0, 9.4) for d in (3.0, 6.0, 9.0, 12.0, 15.0, 18.0, 21.0, 24.0, 27.0, 30.0)]
    b += [on(F, .02, 6.08, .05, 3.28, sky, out=.02), on(F, .02, 6.08, .05, .6, "#2f6a80", out=.03), blob(F, 3.2, 2.7, 3.8, .7, "#a5cfd8", .03), *scrawl(F, 1.05, 4.9, .75, 2.05, greens, 9, .035)]
    for s, w in ((.62, 1), (5.45, -1)):                                          # the two figures at its ends, with their empty balloons
        b += [on(F, s - .3, s + .3, .3, 1.25, "#c58a4a", out=.06), blob(F, s, 1.55, .62, .62, "#e0b98a", .065), on(F, s - .33, s + .33, 1.72, 1.98, "#d8b04a" if w > 0 else "#4a6aa5", out=.075), blob(F, s + w * .95, 2.35, .85, .55, "#eef0ec", .06)]
    b += [on(G, 1.0, 3.7, .05, 2.05, "#2f2a28", out=.04)] + gates(L, .4, 33.0, 11, 2.05, (choc, "#6a4a3c", "#54392f", "#7a5a48"), "#e8e6de", lintel=.2) + gates(R, 4.4, 33.0, 10, 2.05, (choc, "#54392f", "#6a4a3c"), "#d5d0c0", lintel=.2)
    b += lane((-5.2, -9.0), (14.6, -9.6), "mesh", "#7a3a34", "#7a3a34", None, 1.4, 2.7, wide=.1) + [on(((-5.2, -9.0), (14.6, -9.6)), .3 * k, .3 * k + .012, .06, 1.35, "#8a5a50", out=.006, near=-.006) for k in range(66)] + clump(14.0, .6, 3.6, 2.6, "#7a9a48", "#8aa852")
    aug("439564841", "Garaże z niebieskim malowidłem, ul. Obrońców Westerplatte", "two rows of garages back to back: brown gates between whitewashed piers under pale corrugated sheet with little vents; the end wall towards the main road is one big painting on blue, a tangle of green and red strokes between two cartoon figures. The painting is simplified and its lettering left out.",
        [22.9869326, 53.8355898], 12.6, 33.3, colors(lime, tin, choc, "#a5a096"), 2.4, b, cap=[.2, 12.3, 4.4, 33.0], low=[(6.12, 13, -1, 3.98, .05)], seen="the painted end and the left side")
    # the double row in the middle
    rust, night = "#8a5a48", "#1f3a30"
    F, L, R = wall(12.8), left(33.3), side(12.8, 33.3)
    b = [wedge(0, 6.4, .2, 33.3, 2.4, 2.6, 3.3, lime, axis="t"), wedge(6.4, 12.8, .2, 33.3, 2.4, 3.3, 2.65, lime, axis="t"), sheet(-.35, 6.4, .2, 33.5, 2.55, 3.32, rust, axis="t", over=0, thick=.08), sheet(6.4, 13.15, .2, 33.5, 3.32, 2.6, tin, axis="t", over=0, thick=.08), slab(0, 12.8, 0, .2, 2.4, 3.4, lime), slab(-.05, 12.85, -.05, .25, 3.4, 3.48, "#8f9496")] + [slab(t - .12, t + .12, d - .12, d + .12, 3.0, 3.62, "#6a5a50") for t in (4.2, 8.6) for d in (3.0, 6.0, 9.0, 12.0, 15.0, 18.0, 21.0, 24.0, 27.0, 30.0)]
    b += [on(F, .02, 7.4, .05, 3.38, night, out=.02), on(F, 7.4, 12.78, .05, 3.38, "#2f7a80", out=.02), on(F, .02, 7.4, .05, .95, "#d8a83c", out=.03), *(on(F, .6 * k + .1, .6 * k + .16, .05, .95, "#7a5a28", out=.04) for k in range(12)), *(on(F, .02, 7.4, y, y + .05, "#7a5a28", out=.045) for y in (.3, .6))]
    b += [blob(F, 3.6, 2.1, 2.5, 2.4, "#e8b02c", .05, 14), *(on(F, 2.7, 4.5, 1.25 + .28 * k, 1.33 + .28 * k, "#c0641f", out=.06) for k in range(5))] + scrawl(F, .5, 6.6, .95, 1.9, ("#d8c84a", "#4a9aa0", "#e08a3c", "#2f6a70", "#c5d05a"), 11, .06)
    for s in (3.15, 4.05):
        b += [on(F, s - .24, s + .24, .75, 1.95, "#1a1c22", out=.1), blob(F, s, 2.15, .34, .4, "#c58a5a", .1), on(F, s - .3, s + .3, 2.3, 2.38, "#16181c", out=.115), on(F, s - .18, s + .18, 2.36, 2.62, "#16181c", out=.115)]
    b += [*(blob(F, s, y, w, h, c, .035) for s, y, w, h, c in ((8.6, 2.7, 1.6, .8, "#5aa04a"), (11.4, 2.8, 1.7, .7, "#8ac050"), (10.0, .6, 3.4, .7, "#1f5a50"))), *scrawl(F, 7.8, 12.2, .8, 2.7, ("#e0e4e2", "#5a6a70", "#a5b0b2", "#2a3438", "#c5cccc"), 10, .045)]
    b += gates(L, .3, 33.1, 11, 2.1, ("#4a3028", "#553a30", "#432a24"), "#d5d2ca", lintel=.25) + gates(R, .3, 33.1, 11, 2.1, (choc, "#4a5a50", "#6a4a3c", "#54392f"), "#e8e6de", lintel=.2)
    b += lane((-3.2, -9.0), (18.0, -8.6), "mesh", "#7a3a34", "#7a3a34", None, 1.4, 2.7, wide=.1) + [on(((-3.2, -9.0), (18.0, -8.6)), .3 * k, .3 * k + .012, .06, 1.35, "#8a5a50", out=.006, near=-.006) for k in range(70)] + tree(9.4, -6.2, 3.2, 1.2, 4.6, ("#7a8a44", "#a5783c", "#6d8040")) + clump(15.4, -5.4, 4.0, 2.2, "#7a9a48", "#8aa852")
    aug("439564797", "Garaże z malowidłem zachodu słońca, ul. Obrońców Westerplatte", "the middle double row of garages, brown gates between pale block piers: its long end wall carries a painting of two men in black hats before a big yellow sun, on a floor of golden tiles, with a tangle of white and grey strokes on turquoise beside them. The painting is simplified and its lettering left out.",
        [22.9872765, 53.8355591], 12.8, 33.3, colors(lime, rust, choc, "#a5a096"), 2.4, b, seen="the painted end and the left side")
    # the single row on the east
    cocoa, wine = "#6a4c42", "#a02c34"
    F, R, L = wall(6.5), side(6.5, 33.3), left(33.3)
    b = [wedge(0, 6.5, .2, 33.3, 2.4, 3.05, 2.65, "#c5bfb2", axis="t"), sheet(-.1, 6.85, .2, 33.5, 3.06, 2.62, "#5a5654", axis="t", over=0, thick=.08), slab(0, 6.5, 0, .2, 2.4, 3.15, cocoa), slab(-.05, 6.55, -.05, .25, 3.15, 3.22, "#4a3a34"), on(F, .02, 6.48, .05, 3.13, cocoa, out=.02), on(L, 0, 33.3, .05, 2.4, "#b5ab9a", out=.02)]
    b += [blob(F, 1.3, 1.6, 2.6, 2.2, wine, .03, 12), *scrawl(F, 2.5, 5.2, .75, 2.2, ("#8ab84a", "#e08a34", "#3f8a80", "#d8c04a", "#c0408a", "#5a9a48"), 10, .04), on(F, 5.0, 6.35, .85, 1.75, "#b03a5a", out=.03)]
    b += [face(F, [(.55, .3), (2.25, .3), (2.05, 1.05), (1.45, 1.3), (.8, 1.0)], "#e6e8ea", out=.06), face(F, [(1.0, .3), (1.6, .3), (1.5, 1.1), (1.2, 1.15)], "#2a2628", out=.075), blob(F, .95, 1.75, .85, 1.3, "#221e20", .06), blob(F, 1.45, 1.65, .8, 1.0, "#8a5a3c", .075), face(F, [(1.75, 1.5), (1.98, 1.55), (1.75, 1.75)], "#8a5a3c", out=.075), on(F, 1.4, 1.75, 1.78, 1.84, "#221e20", out=.09), on(F, 1.5, 1.75, 1.33, 1.39, "#6a2a2a", out=.09)]
    b += [blob(F, 1.35, 2.1, 1.9, .28, "#e8eaec", .1), face(F, [(.85, 2.1), (1.85, 2.1), (1.75, 2.65), (1.0, 2.7)], "#e8eaec", out=.105), on(F, .87, 1.85, 2.12, 2.28, "#26262a", out=.115)] + gates(R, .3, 33.1, 11, 2.05, ("#4a342c", "#6a4a3c", "#5a4a44", "#7a5a48"), "#e0ddd2", lintel=.2)
    b += tree(-2.6, -1.6, 7.0, 2.4, 9.4, ("#6d8450", "#7a925a", "#5f7646"), "#5a4a3c") + net((-3.6, -8.0), (6.0, -8.4), "#7a3a34", high=1.4, gap=2.5) + clump(-1.4, 1.4, 2.6, 2.0, "#6d9040", "#7aa04a")
    aug("439564736", "Garaże z malowidłem mężczyzny w kapeluszu, ul. Obrońców Westerplatte", "a single row of garages along the drive into the yards: brown gates towards the lane, and on the brown end wall a painted man in a white hat before a red disc, with bright green, orange and pink strokes next to him, under an old willow. The painting is simplified and its lettering left out.",
        [22.9875716, 53.8355337], 6.5, 33.3, colors("#c5bfb2", "#5a5654", choc, cocoa), 2.4, b, seen="the painted end and the right side")
    # the office block
    straw, umber, frost, cream = "#d8c380", "#4a3230", "#e4e6e2", "#c5b070"
    F, R, L, B = wall(24.1), side(24.1, 14.6), left(14.6), ((24.1, 14.6), (0, 14.6))
    b = [slab(-.2, 24.3, -.25, 14.8, 8.1, 8.28, umber), slab(.2, 23.9, .2, 14.4, 8.2, 8.7, "#7a7a78"), slab(23.75, 24.2, -.4, 14.7, 7.9, 8.85, cream), slab(-.1, .25, -.4, 14.7, 7.9, 8.85, cream)] + foot((F, R, L), .95, "#5a4a42")
    b += lit(F, [(1.75 + 2.9 * k + (.35 if k > 5 else 0), 2.35, 5.0, 7.0, 4) for k in range(8)] + [(s, 2.35, 1.55, 3.5, 4) for s in (1.75, 4.65, 7.55, 10.45, 13.35, 16.25, 22.4)], frost) + [on(F, s - 1.17, s + 1.17, y, y + .06, frost, out=.09) for s in (1.75, 4.65, 7.55, 10.45, 13.35, 16.25) for y in (6.35, 2.9)] + lit(F, [(s, 1.6, .25, .7, 3) for s in (3.0, 7.4, 11.8)], frost)
    b += leaf(F, 18.9, 1.6, .95, 3.4, "#4a3028", umber, ((.08, .46, .4, .94), (.54, .92, .4, .94))) + [slab(17.0, 20.9, -2.4, 0, 3.75, 4.15, "#d5d0c0"), slab(16.9, 21.0, -2.5, 0, 4.15, 4.28, umber), slab(17.0, 20.9, -2.4, 0, 0, .95, "#8a8070")] + [slab(t - .16, t + .16, -2.35, -2.03, .95, 3.75, frost) for t in (17.4, 20.5)] + flight(24.0, 20.9, 0, .95, -2.4, -1.1, "#a5a096", 6, umber) + grid(wall(24, -2.35), 17.7, 20.3, .95, .95, "iron", umber)
    b += [on(R, s - w / 2, s + w / 2, y0, y1, "#3f4648", out=.04) for s, w, y0, y1 in ((4.25, .9, 5.15, 7.4), (8.6, 1.1, 5.1, 7.35), (4.25, .9, 1.5, 3.5))] + [slab(24.1, 26.2, 8.6, 14.6, 3.3, 3.45, umber), *(slab(26.0, 26.12, d, d + .12, 0, 3.3, umber) for d in (8.7, 11.5, 14.3))] + leaf(R, 10.0, 1.1, .3, 2.5, umber) + [slab(23.96, 24.1, -.16, -.02, .2, 8.1, umber), slab(16.0, 16.1, 3.0, 3.1, 8.7, 21.0, "#9a9da0"), slab(19.8, 19.86, 4.0, 4.06, 8.7, 16.5, "#9a9da0"), slab(12.6, 13.2, 5.0, 5.6, 8.7, 9.7, umber)]
    b += lit(B, [(3.0 + 3.6 * k, 2.0, y, y + 1.9, 3) for k in range(6) for y in (1.55, 5.0)], frost) + lit(L, [(3.0, .9, 5.0, 7.0, 1), (3.0, .9, 1.5, 3.4, 1)], frost) + leaf(L, 12.6, 1.4, .97, 2.9, umber, frost, ((.1, .9, .3, .92),)) + [slab(-3.6, 0, .8, 2.8, 0, .4, "#a59a90")]
    b += [q for t, d, w, h in ((2.0, -6.0, 6.0, 9.0), (7.4, -6.4, 6.4, 9.6), (12.6, -6.0, 5.6, 8.2)) for q in tree(t, d, w, 2.2, h, ("#8a8a3c", "#a5782c", "#6d8038"), "#5a4a3c")]
    aug("439564680", "Żółty biurowiec bazy z białym portykiem, ul. Obrońców Westerplatte 8", "a flat-roofed office block of two storeys in straw-yellow render, rows of wide white windows of four lights, end walls rising a little over the roof: a white portico on two square posts with steps to the side, narrow upright windows at the end, aerial masts on the roof; chestnut trees hide the left half of the front, so its windows there are guessed.",
        [22.9891757, 53.8351763], 24.1, 14.6, colors(straw, "#7a7a78", frost, "#5a4a42", door="#4a3028"), 8.15, b, seen="the right end of the front, the end by the gate and, among the trees, the left end")
    # the corner house at an angle
    snow, ashen, graph, steel = "#dfe1e2", "#8d9196", "#3f464c", "#b5babd"
    at = lambda u, v: (round(.952 * u + .306 * v, 3), round(-.306 * u + .952 * v, 3))  # the axes of the house, turned against those of the plot  # noqa: E731
    along, end, far = (lambda v: (at(0, v), at(1, v))), (lambda u: (at(u, 20), at(u, 0))), (lambda u: (at(u, 0), at(u, 20)))  # noqa: E731
    E0, W0 = end(-2.5), along(7.75)
    P, D = (6.14, -1.29), (16.3, 3.0)
    Q, NW = (P, D), ((1.6, 7.6), (5.0, 1.4))
    A = ((P[0] - .389 * 2.95, P[1] + .921 * 2.95), P)
    b = [face(E0, [(20 - 15.2, 3.3), (20 - 7.75, 3.3), (20 - 7.75, 8.2), (20 - 10.6, 10.2), (20 - 15.2, 6.4)], snow, out=0, near=-17.1), face(E0, [(20 - 15.6, 6.15), (20 - 10.6, 10.28), (20 - 10.6, 10.42), (20 - 15.6, 6.29)], graph, out=.5, near=-17.5), face(E0, [(20 - 10.6, 10.28), (20 - 7.1, 7.9), (20 - 7.1, 8.04), (20 - 10.6, 10.42)], graph, out=.5, near=-17.5)]
    b += [on(Q, 0, 11.02, 3.55, 6.35, snow, out=0, near=-6.6), on(Q, 6.7, 11.02, 6.3, 8.1, snow, out=0, near=-5.6), on(Q, 6.4, 11.4, 8.08, 8.26, graph, out=.45, near=-6.0), on(Q, -.12, 6.8, 6.35, 6.52, graph, out=.12, near=-6.4), on(Q, 0, 6.7, 3.5, 3.58, ashen, out=.02, near=-6.5)]
    for u in (1.6, 8.0):                                                      # two dormers with their own gables over the terrace
        Z = along(6.3)
        b += [face(Z, [(u - 1.7, 6.4), (u + 1.7, 6.4), (u + 1.7, 7.7), (u, 9.55), (u - 1.7, 7.7)], ashen, out=0, near=-4.0), face(Z, [(u - 2.05, 7.35), (u, 9.6), (u, 9.78), (u - 2.05, 7.53)], graph, out=.6, near=-4.2), face(Z, [(u, 9.6), (u + 2.05, 7.35), (u + 2.05, 7.53), (u, 9.78)], graph, out=.6, near=-4.2)] + lit(Z, [(u, 1.35 if u < 5 else .95, 6.55, 8.35, 2 if u < 5 else 1)], WHITE, case=WHITE, wide=.12)
    b += lit(Q, [(1.9, 2.0, 3.95, 5.75, 2), (7.35, .95, 3.8, 5.95, 1), (9.7, .7, 4.0, 5.3, 1)], WHITE, glass="#c5cacc", out=.05) + lit(Q, [(6.0, 1.4, 1.35, 3.0, 2), (9.5, 1.0, 1.35, 3.0, 2)], WHITE) + [on(Q, 8.05, 9.05, .1, 8.05, "#a5a3a0", out=.03), on(Q, 9.95, 10.35, 7.3, 7.75, "#3a3d40", out=.03)] + lit(A, [(1.6, 1.9, 3.95, 5.8, 1)], WHITE, glass="#c5cacc") + [on(A, 0, 2.95, 3.5, 6.35, ashen, out=.015), slab(5.75, 6.15, -1.15, -.75, 0, 3.55, graph), on(((5.0, 1.4), (8.0, 2.7)), .3, 1.3, .3, 2.6, "#5a4a48", out=.05)]
    b += lit(NW, [(3.4, .9, 1.2, 2.5, 1), (3.0, .9, 4.4, 5.7, 1)], WHITE) + [on(NW, 0, 6.9, .1, 3.5, ashen, out=.015), on(NW, 0, 6.7, 3.5, 7.4, ashen, out=.015), on(E0, 4.8, 12.25, .1, 6.3, ashen, out=.015)] + [q for ln, z in ((Q, 6.6), (A, 2.95)) for q in [on(ln, .16 * k, .16 * k + .03, 6.52, 7.4, steel, out=.1, near=.06) for k in range(int(z / .16))] + [on(ln, 0, z, v, v + .06, steel, out=.11, near=.05) for v in (6.62, 7.4)]]
    b += lit(end(-2.5), [(9.6, .9, 4.4, 5.7, 1), (9.6, .9, 7.4, 8.5, 1)], WHITE) + [face(along(9.0), [(-1.2, 9.2), (-.6, 9.2), (-.6, 10.9), (-1.2, 10.9)], graph, out=0, near=-.6)]
    GF, GR = ((16.3, 3.0), (25.6, 0)), ((25.6, 0), (28.4, 9.0))                  # the garages of white blocks
    b += [face(far(24.4), [(7.85, 3.2), (17.2, 3.2), (17.2, 6.1), (7.85, 4.7)], "#d5d3cc", out=0, near=-9.75), face(far(24.4), [(7.4, 4.65), (17.5, 6.17), (17.5, 6.3), (7.4, 4.78)], "#aeb8bc", out=.35, near=-9.9), on(GF, -.1, 10.1, 4.5, 4.66, "#5a3a34", out=.42)]
    b += blockwork(GF, 0, 9.75, .3, 4.5, "#aaa8a2", .28, .6) + blockwork(GR, 0, 9.4, .3, 4.6, "#aaa8a2", .28, .6) + [on(GF, a, z, .05, 2.65, "#5a3c34", out=.05) for a, z in ((.3, 2.9), (3.3, 5.9))] + lit(GF, [(8.0, 2.3, .9, 2.65, 3)], "#4a2c2a") + [on(GF, a, z, 2.0, 2.6, "#3a3c3e", out=.07) for a, z in ((.4, 2.8), (3.4, 5.8))]
    b += lane((-6.0, 2.4), (9.0, -3.2), "pales", "#3f332e", None, None, 1.45, 2.6) + lane((10.6, -3.8), (24.4, -9.4), "pales", "#3f332e", None, None, 1.45, 2.7) + [q for t, d, h in ((.8, 4.6, 3.8), (2.8, .8, 4.0), (1.8, 2.8, 2.4), (4.6, -1.2, 4.2)) for q in cypress(t, d, 1.3, h, ("#4d7030", "#5a7e38", "#43622a"))] + tree(-3.8, 6.4, 6.4, .8, 6.0, ("#5f8a34", "#6d9a40", "#527a2e"))
    aug("439564699", "Dom narożny z balkonem na skos i garażami, ul. Obrońców Westerplatte 18D", "a big house in white and ash-grey render that meets the crossing at an angle: an upper floor juts out like a prow over the entrance, on it a terrace with a silver balustrade before two gabled dormers, a grey strip runs up the wall beside it; a lower wing of three garages in white blocks stands along the lane, dark pales and thujas before it.",
        [22.9899667, 53.8352614], 28.4, 13.5, colors(snow, graph, WHITE, "#a5938a", chimney=graph), 3.3, b, cap=[10.0, 14.0, 5.0, 9.0], seen="the front, the garages and the end towards the main road; the yard side is a guess")
    # 18C
    butter, brass, tile, brickred = "#e0d0a4", "#c59a58", "#7a5648", "#9a4a30"
    F, U, R, G = ((0, 0), (6.2, 0)), ((6.2, 2.5), (23.0, 2.5)), ((23.0, 2.5), (23.0, 9.9)), ((0, 9.9), (0, 0))
    b = [body([(0, 5.4), (6.2, 5.4), (6.2, 5.75), (3.1, 7.4), (0, 5.75)], 0, 9.9, butter), pitch(-.5, 5.5, 3.1, 7.42, -.6, 10.2, tile), pitch(3.1, 7.42, 6.7, 5.5, -.6, 10.2, tile), wedge(6.2, 23.0, 2.5, 9.9, 5.4, 5.6, 7.1, butter), sheet(6.2, 23.4, 2.0, 10.1, 5.52, 7.2, tile, over=0, thick=.12)] + seams(6.3, 23.4, 2.0, 10.1, 5.5, 7.18, "#6a483c", .45)
    b += lit(U, [(2.2, 1.25, 3.95, 5.1, 2), (13.1, 1.35, 3.95, 5.1, 2), (9.2, .75, 4.4, 5.1, 1), (2.2, 1.35, 1.0, 2.35, 2), (12.9, 1.5, 1.0, 2.35, 2)], WHITE, case=brass, wide=.13) + leaf(U, 5.55, 1.05, .25, 2.35, "#6a3a24", "#5a3020", ((.3, .7, .4, .85),)) + [on(U, a, z, .1, 2.35, brickred, out=.14, pattern="brick") for a, z in ((4.45, 4.85), (6.25, 6.65))] + [face(U, [(4.45, 2.35), (6.65, 2.35), (6.2, 2.75), (4.9, 2.75)], brickred, out=.14)]
    b += lit(F, [(3.1, 1.4, 3.6, 5.0, 2), (3.1, 1.6, 1.0, 2.4, 2)], WHITE, case=brass, wide=.13) + lit(G, [(3.0, 1.2, 3.6, 5.0, 2), (6.6, 1.2, 1.0, 2.4, 2)], WHITE, case=brass, wide=.13) + foot((F, U, R, G), .3, "#8a7a68") + [on(((6.2, 0), (6.2, 2.5)), 0, 2.5, -.1, .3, "#8a7a68", out=.03)]
    for t, n in ((7.2, 3), (10.4, 3)):                                          # solar panels set up on frames
        b += [sheet(t, t + 2.4, 3.2, 4.9, 6.3, 7.5, "#2a3a5a", over=0, thick=.06), slab(t + .1, t + .16, 4.7, 4.76, 6.4, 7.4, "#a5a8aa"), slab(t + 2.2, t + 2.26, 4.7, 4.76, 6.4, 7.4, "#a5a8aa"), *(sheet(t + .8 * k - .02, t + .8 * k + .02, 3.2, 4.9, 6.37, 7.57, "#c5cace", over=0, thick=.03) for k in range(1, n))]
    b += [sheet(16.4, 18.6, 4.6, 6.0, 7.0, 8.4, "#2a3a5a", over=0, thick=.06), slab(15.6, 16.1, 6.6, 7.1, 6.9, 7.9, "#4a4440"), slab(6.0, 6.5, 6.6, 7.1, 6.5, 7.9, "#8a4a38", pattern="brick"), slab(17.0, 17.05, 7.0, 7.05, 7.0, 9.6, "#8f9294")]
    b += [sheet(15.6, 22.6, -7.0, -.4, 2.9, 3.4, "#4a2c26", over=.2, thick=.16), slab(15.4, 22.8, -7.3, -7.2, 2.55, 3.05, "#4a2c26"), *(slab(t - .14, t + .14, d, d + .28, 0, 2.9, brickred, pattern="brick") for t in (15.9, 22.3) for d in (-6.8, -1.0)), ]
    b += lane((-4.6, -13.4), (10.6, -13.4), "iron", "#7a5038", "#7a5038", None, 1.45, 2.5, wide=.22) + lane((10.8, -13.4), (14.2, -13.4), "rays", "#7a5038", "#7a5038", None, 1.5, 1.7, wide=.24) + lane((14.4, -13.4), (23.0, -13.2), "iron", "#7a5038", "#7a5038", None, 1.5, 4.3, wide=.24) + [slab(11.0, 11.4, -13.7, -13.45, 1.2, 1.6, "#4a2c26")]
    b += spruce(1.0, -14.6, 3.4, 4.4, "#4a6a38") + spruce(4.0, -14.8, 3.2, 4.8, "#527240") + clump(6.4, -12.0, 4.2, 5.0, "#5f7a38", "#6d8a44") + spruce(9.0, -14.6, 3.0, 4.9, "#4a6a38") + spruce(14.0, -14.4, 2.2, 6.2, "#527240") + [q for k in range(9) for q in cypress(-3.6 - .9 * (k % 2), -11.0 + 2.2 * k, 1.9, 3.6, ("#6d8a34", "#7a963c", "#5f7c2c"))]
    aug("439564907", "Długi żółty dom z ceglanym gankiem, ul. Obrońców Westerplatte 18C", "a long house in butter-yellow render under a low brown roof, a gable at its left end, golden-brown bands round the windows and an arch of red brick over the door; solar panels stand up on frames all over the roof; a wide dark carport on brick posts against the white wall of the garages next door, bronze bars with spear heads and a wall of spruces.",
        [22.9897707, 53.8349731], 23.0, 9.9, colors(butter, tile, WHITE, "#8a7a68", chimney="#8a4a38"), 5.5, b, low=[(6.22, 24, -1, 2.48, .05)], cap=[.2, 22.8, 2.7, 9.7], seen="the front between the spruces; the gable at its left end is mostly guessed")


def yards_far(street):
    """The garages at the far end of the same road, August 2024, and the houses along the main road, September 2024."""
    aug, sept = houses(street("ulica Obrońców Westerplatte", "2024-08")), houses(street("ulica Obrońców Westerplatte", "2024-09"))
    chalk, tin, choc = "#dcdad4", "#b9c0c2", "#8a5a44"
    # the row by the lane
    F, R, L = wall(6.1), side(6.1, 49.0), left(49.0)
    b = [wedge(0, 6.1, 0, 49.0, 2.4, 3.75, 2.8, chalk, axis="t"), sheet(-.2, 6.6, -.25, 49.2, 3.78, 2.72, tin, axis="t", over=0, thick=.09)] + blockwork(F, 0, 6.1, .1, 2.8, "#b0aea6", .28, .55) + gates(R, .5, 48.8, 16, 2.05, (choc, "#a5644a", "#7a4c3c", "#8a5a44", "#94604c"), WHITE, lintel=.35) + [on(L, 0, 49.0, .1, 2.4, "#c5c3bc", out=.02)]
    b += lane((-6.4, -4.6), (4.2, -5.6), "none", "#8a7a60", None, None, .8, 2.6) + [on(((-6.4, -4.6), (4.2, -5.6)), 0, 10.6, .75, .84, "#8a7a60", out=.05, near=-.05)] + spruce(-1.4, -2.6, 5.4, 8.4, "#4a6a38") + spruce(-3.6, -1.4, 4.0, 6.8, "#527240")
    aug("439564822", "Rząd garaży z białymi filarami, ul. Obrońców Westerplatte", "a long row of garages in white blocks under one slope of pale sheet: sixteen brown gates, each a little different, between white piers; two big spruces and an old pipe rail before the end towards the road.",
        [22.9894739, 53.8349310], 6.1, 49.0, colors(chalk, tin, choc, "#a5a298"), 2.4, b, seen="the end and the gate side")
    # the new garages
    pearl, wenge, plum = "#d5d5d0", "#5f453a", "#6a4c48"
    F, L, R = wall(6.6), left(36.1), side(6.6, 36.1)
    b = [wedge(0, 6.6, 0, 36.1, 2.6, 3.05, 5.35, pearl, axis="t"), sheet(-.55, 6.9, -.35, 36.4, 2.9, 5.5, plum, axis="t", over=0, thick=.12), slab(-.6, -.5, -.35, 36.4, 2.78, 2.98, "#4a3430")]
    for k in range(10):
        a = .55 + 3.52 * k
        b += [on(L, a + .45, a + 3.1, .05, 2.3, wenge, out=.03), *(on(L, a + .45, a + 3.1, .4 + .38 * j, .42 + .38 * j, "#4a342c", out=.045) for j in range(5)), on(L, a + 3.12, a + 3.95, .05, .5, "#4a3a36", out=.05), slab(1.2 + .4 * (k % 2), 1.45 + .4 * (k % 2), a + 1.6, a + 1.85, 3.3, 4.05, "#4a3632")]
    b += leaf(L, 28.0, .85, .1, 2.1, "#6d5246", WHITE) + [on(L, 0, 1.0, .05, .5, "#4a3a36", out=.05), on(L, 0, 36.1, 2.35, 2.95, "#e8e8e4", out=.02), face(F, [(2.25, 3.15), (2.33, 3.15), (2.43, 3.75), (2.35, 3.75)], "#3a3a38", out=.02), face(F, [(2.5, 3.15), (2.58, 3.15), (2.45, 3.75), (2.37, 3.75)], "#3a3a38", out=.025), on(F, 2.3, 2.52, 3.33, 3.39, "#3a3a38", out=.03)] + foot((F, R), .35, "#a5a298")
    b += tree(5.4, -5.0, 3.6, .8, 6.6, ("#8a9a44", "#a5903c", "#7a8c3e"), "#6a5a48") + clump(1.4, -5.4, 3.0, 1.2, "#8a8a4c", "#7a8444") + clump(8.8, -4.6, 3.8, 1.8, "#6d8040", "#8a904c")
    aug("629977960", "Nowe garaże z literą A, ul. Obrońców Westerplatte", "a row of ten new garages in pale render under one steep slope of plum-brown sheet with small vents: brown gates of level panels, dark footings between them and a high back wall; the end towards the road carries a small letter A.",
        [22.9883318, 53.8338829], 6.6, 36.2, colors(pearl, plum, wenge, "#a5a298"), 2.6, b, seen="the end and the gate side")
    # the grey garages
    cement = "#a5a5a2"
    F, R, L = ((.4, 0), (6.0, 0)), side(6.0, 35.2), left(35.2)
    b = [wedge(.2, 6.0, 0, 35.2, 2.2, 3.2, 2.5, cement, axis="t"), sheet(0, 6.6, -.35, 35.4, 3.23, 2.44, "#d5d8d8", axis="t", over=0, thick=.09)] + gates(R, .4, 35.0, 12, 2.0, ("#8f9496", "#7d8488", "#9a4a40", "#8a8f90", "#b5504a", "#6a6f70", "#8a5a44"), "#c5c4be", lintel=.3)
    b += [face(F, [(2.2 + .32 * k, 1.1 + .1 * (k % 2)), (2.34 + .32 * k, 1.1 + .1 * (k % 2)), (2.5 + .32 * k, 1.6 - .08 * (k % 2)), (2.36 + .32 * k, 1.6 - .08 * (k % 2))], "#4a6a9a", out=.02) for k in range(5)] + [on(F, .6, 1.2, .1, .35, "#6a6a66", out=.03)] + tree(-2.6, -4.6, 4.2, .9, 4.4, ("#8a9a40", "#9aa84a", "#7a8c38")) + clump(1.0, -5.0, 3.0, 1.2, "#7a8a48", "#8a9450")
    aug("439564745", "Szare garaże pod białą blachą, ul. Obrońców Westerplatte", "a row of older garages in bare cement render under one slope of whitish sheet, with grey, red and brown gates towards the alley and a blue scribble on the end.",
        [22.9882676, 53.8337736], 6.0, 35.2, colors(cement, "#d5d8d8", "#7d8488", "#8f8f8a"), 2.2, b, cap=[.5, 5.8, .2, 35.0], seen="the end and the gate side")
    brickw, rusty = "#cfccc4", "#8a4a38"
    F, L, R = wall(6.0), left(35.2), side(6.0, 35.2)
    b = [wedge(0, 6.0, 0, 35.2, 2.2, 2.6, 3.5, brickw, axis="t"), sheet(-.45, 6.3, -.35, 35.4, 2.52, 3.58, "#c9cfd0", axis="t", over=0, thick=.09)] + blockwork(F, 0, 6.0, .1, 2.6, "#a5a39a", .28, .55) + [on(F, 1.3, 3.9, .05, 2.05, "#5a3c38", out=.05), on(F, 2.58, 2.62, .15, 2.05, "#3a2826", out=.075), on(L, 31.0, 35.2, .05, 2.45, rusty, out=.03)] + gates(L, .4, 31.0, 11, 2.0, (rusty, "#7a4a3c", "#8f8a80", "#6a4038", "#94604c"), "#c5c2b8", lintel=.25)
    b += tree(-3.0, -4.4, 4.6, 2.4, 9.4, ("#8a9a44", "#a5903c", "#7a8c3e"), "#6a5a48") + tree(3.4, -7.0, 5.4, 3.0, 10.5, ("#7a8c3e", "#8a9a44", "#a5903c"), "#5a4c40") + spruce(8.4, -4.0, 3.4, 9.6, "#6d8a4a")
    aug("439564780", "Garaże z białych bloczków przy alejce, ul. Obrońców Westerplatte", "a row of garages in whitish blocks and rust-brown sheet under a pale roof, facing the grey row across a narrow alley; one more gate opens in the end wall, old maples and a larch stand before it.",
        [22.9881174, 53.8336474], 6.0, 35.2, colors(brickw, "#c9cfd0", rusty, "#8f8f8a"), 2.2, b, seen="the end and a part of the gate side; most gates are guessed")
    # 21C
    skin, moss, oxide, steel = "#d8bd9c", "#6a7a4a", "#9a4038", "#e2e0d8"
    F, U, R, L = ((0, 0), (4.4, 0)), ((4.4, 1.2), (9.0, 1.2)), ((9.0, 1.2), (9.0, 9.3)), left(9.3)
    b = hipblocks(0, 9.0, 0, 9.3, 8.1, 9.7, oxide, over=.35) + [on(R, 0, 8.1, 7.85, 8.1, "#7a9a72", out=.3), on(F, 0, 9.0, 7.85, 8.1, "#7a9a72", out=.32)] + foot((F, U, R, L), .9, "#a59a88")
    chips = ("#5a7a42", "#8a4a38", "#a59068", "#4a5a3a", "#7a8a52")
    for q, a, z, lo in ((R, 0, .85, .9), (U, 3.75, 4.6, .9), (F, 0, .8, .9)):     # the corners faced in broken stone of many colours
        b += [on(q, a, z, lo, 7.8, moss, out=.02)] + [on(q, a + (z - a) * i / 3 + .02, a + (z - a) * (i + 1) / 3 - .02, lo + .22 * j + .02, lo + .22 * j + .2, chips[(i * 3 + j * 2 + (j // 3)) % 5], out=.032) for j in range(int((7.8 - lo) / .22)) for i in range(3)]
    b += [on(q, a, z, 7.45, 7.8, moss, out=.02) for q, a, z in ((R, .85, 8.1), (U, 0, 3.75), (F, .8, 4.4))] + [on(q, a + .3 * k, a + .3 * k + .26, 7.48, 7.77, chips[(k * 2 + k // 3) % 5], out=.032) for q, a, n in ((R, .9, 23), (U, .05, 12), (F, .85, 11)) for k in range(n)]
    b += lit(R, [(3.95, .55, 5.6, 7.0, 1), (4.95, .6, 5.6, 7.0, 1), (3.95, .5, 2.9, 4.2, 1), (4.95, .6, 2.9, 4.2, 1), (1.6, .7, .2, .6, 1)], WHITE) + lit(U, [(.65, 1.4, 4.9, 6.45, 2), (2.6, 1.3, 1.75, 3.2, 2)], WHITE) + leaf(U, .75, .95, 1.0, 3.2, steel, None, ((.15, .85, .4, .93),)) + lit(F, [(2.2, 1.7, 4.9, 6.45, 3), (2.2, 1.7, 1.75, 3.2, 3)], WHITE) + lit(L, [(3.0, 1.2, 4.9, 6.4, 2), (6.2, 1.2, 1.75, 3.2, 2)], WHITE)
    b += [slab(4.4, 9.1, -.1, 1.2, 4.3, 4.48, "#a59a88")] + grid(((4.4, -.05), (9.05, -.05)), 0, 4.65, 4.48, .95, "iron", "#8a4038") + grid(((9.05, -.05), (9.05, 1.2)), 0, 1.2, 4.48, .95, "iron", "#8a4038") + [slab(7.2, 8.1, 3.6, 4.3, 8.3, 10.6, "#5a4038", pattern="brick"), slab(8.86, 9.0, 1.04, 1.18, .1, 7.7, "#8a9a86"), slab(4.6, 6.6, -.6, 1.2, 0, 1.0, "#a59a88")] + steps(4.8, 6.4, -1.8, -.6, .98, 5, "#a59a88")
    b += clump(7.6, -1.2, 3.8, 6.2, "#7a9a2c", "#8aac34") + clump(3.0, -2.2, 2.8, 4.6, "#8a9438", "#a59c44") + clump(4.8, -3.4, 1.8, 1.8, "#8aa060", "#e8e6d5") + clump(-1.2, -9.4, 5.6, 6.8, "#6d8240", "#7a904a") + [q for k in range(4) for q in clump(-2.6 + 2.8 * k, -13.4, 3.0, 2.4 + .3 * (k % 2), ("#5a7434", "#6d8a3c")[k % 2], "#6d8a3c")]
    b += net((4.0, -8.6), (9.6, -3.6), "#7a4a40", high=1.15, gap=2.2) + [slab(9.4, 10.6, -3.8, -3.2, 0, .8, "#d5d0c4"), slab(9.2, 10.8, -4.0, -3.0, .8, .95, "#c5c0b2")] + net((-4.0, -15.4), (8.6, -15.8), "#8a7a6a", high=1.0, gap=1.4)
    sept("237779735", "Beżowy dom z narożnikami z mozaiki, ul. Obrońców Westerplatte 21C", "a beige cube house at the corner of Korczakowskiego whose corners, and a band under the eaves, are faced in broken stone of moss green, brick red and ochre; a railed balcony in the inner corner over the entrance, pairs of narrow windows on the side, a tall dark chimney; two huge thujas nearly hide the front, so the ground floor there is guessed.",
         [22.9940741, 53.8354868], 9.0, 9.3, colors(skin, oxide, WHITE, "#a59a88", chimney="#5a4038"), 8.0, b, cap=[.2, 8.8, 1.4, 9.1], low=[(4.42, 10, -1, 1.18, .05)], seen="the upper floor of the front and the right side")
    # 37
    snow, coal, sandst = "#eceeef", "#3d4248", "#cfc6b8"
    F, G, R, L = ((0, 0), (11.1, 0)), ((5.2, -1.6), (11.1, -1.6)), side(11.1, 11.9), left(11.9)
    b = [body([(0, 3.6), (11.1, 3.6), (11.1, 3.9), (5.55, 8.1), (0, 3.9)], 0, 11.9, snow), pitch(-.6, 3.45, 5.55, 8.12, -.7, 12.4, coal), pitch(5.55, 8.12, 11.7, 3.45, -.7, 12.4, coal), pitch(-.6, 3.28, 5.55, 7.95, -.76, -.7, coal, .3), pitch(5.55, 7.95, 11.7, 3.28, -.76, -.7, coal, .3)]
    b += [body([(4.9, 3.0), (11.1, 3.0), (11.1, 3.3), (8.0, 5.6), (4.9, 3.3)], -1.6, .1, snow), pitch(4.4, 2.95, 8.0, 5.62, -2.2, 1.6, coal), pitch(8.0, 5.62, 11.7, 2.9, -2.2, 1.6, coal), pitch(4.4, 2.78, 8.0, 5.45, -2.26, -2.2, coal, .3), pitch(8.0, 5.45, 11.7, 2.73, -2.26, -2.2, coal, .3), slab(7.3, 11.1, -1.6, 0, 0, 3.05, snow), slab(4.95, 5.3, -1.6, -1.25, 0, 3.05, sandst)]
    b += [on(((7.3, -1.6), (11.1, -1.6)), a, z, .1, 2.9, "#d9d3c8", out=.03, pattern="brick") for a, z in ((0, .75), (3.2, 3.8))] + [on(((7.3, -1.6), (11.1, -1.6)), .75, 3.2, 2.3, 2.9, "#d9d3c8", out=.03, pattern="brick"), on(((7.3, -1.6), (11.1, -1.6)), .8, 3.15, .05, 2.25, "#7a7472", out=.05), *(on(((7.3, -1.6), (11.1, -1.6)), .8, 3.15, .5 + .45 * j, .53 + .45 * j, "#5f5a58", out=.065) for j in range(4))]
    b += [face(((5.0, -1.6), (11.0, -1.6)), [(1.95, 3.75), (4.05, 3.75), (3.0, 4.75)], coal, out=.04), face(((5.0, -1.6), (11.0, -1.6)), [(2.15, 3.85), (2.95, 3.85), (2.95, 4.58)], "#5a686e", out=.055), face(((5.0, -1.6), (11.0, -1.6)), [(3.05, 3.85), (3.85, 3.85), (3.05, 4.58)], "#5a686e", out=.055)] + lit(F, [(2.75, 1.25, .95, 2.2, 1)], coal) + leaf(F, 6.1, 1.05, .1, 2.3, "#5a5654", coal, ((.55, .75, .15, .92),))
    b += lit(L, [(8.2, 1.1, .1, 2.3, 1), (4.6, 1.3, .1, 2.3, 2)], coal) + lit(R, [(4.0, 1.2, 1.0, 2.3, 2), (8.0, 1.2, 1.0, 2.3, 2)], coal) + [pitch(1.1, 5.0, 2.0, 5.68, 3.0, 4.2, "#8fa3b0", .16)] + dish(4.4, 1.6, 8.1, .45, None, "#8f9294") + foot((F, R, L), .22, "#8a8d90") + [slab(-3.4, -.2, 6.4, 10.6, 2.35, 2.5, "#e8e4da"), *(slab(t, t + .14, d, d + .14, 0, 2.35, "#e8e4da") for t in (-3.3, -.5) for d in (6.5, 10.3))]
    stone = ("#b5aa98", "#c5bcab", "#a59a88")
    for a, z, k in (((-7.4, -6.4), (6.4, -14.8), 4), ((6.6, -14.9), (8.0, -15.8), 1), ((8.2, -15.9), (12.6, -18.6), 1)):
        b += lane(a, z, "slats", coal, sandst, ("#b5aa98", .3), 1.45, (((z[0] - a[0]) ** 2 + (z[1] - a[1]) ** 2) ** .5) / k, wide=.38, cap="#8f8a80")
    b += [q for t, d in ((7.0, -4.4), (7.8, -4.8)) for q in cypress(t, d, .8, 1.5, ("#7a9a34", "#8aac3c", "#6d8c2c"))] + clump(-9.0, 2.0, 7.0, 5.0, "#7a9a44", "#8aa84e") + [q for k in range(5) for q in clump(-3.6, 1.0 + 1.6 * k, 1.6, 1.3, "#8aa838", "#9ab844")]
    sept("1085184759", "Biały dom z dwoma grafitowymi szczytami, ul. Obrońców Westerplatte 37", "a new white house of two gables, a lower one standing before the higher: the front gable holds a garage in a frame of pale stone with a three-cornered window above it, the door hides in the corner between them behind a post; graphite roofs with deep edges, a fence of dark level boards between stone piers.",
         [23.0028925, 53.8357839], 11.1, 11.9, colors(snow, coal, coal, "#8a8d90"), 3.7, b, seen="the front and the left side")
    # 47
    ember, jade, moss, cobble = "#b0502c", "#3f6a42", "#7d8a72", ("#a59a8a", "#8a7a6c", "#c5baa8", "#7a6e64", "#b5a08a")
    F, U, L, R, S = ((5.1, 0), (9.6, 0)), ((.6, 6.1), (5.1, 6.1)), ((.6, 9.4), (.6, 6.1)), side(9.6, 19.2), ((5.1, 6.1), (5.1, 0))
    top, slope = (5.2, 9.0), 1.0
    b = [body([(.6, 3.2), (9.6, 3.2), (9.6, 4.6), (top[0], top[1] - .05), (.6, 4.4)], 6.1, 19.2, ember, pattern="timber"), pitch(-.35, 3.45, *top, 4.9, 19.7, moss, .16), pitch(*top, 10.1, 4.1, 4.9, 19.7, moss, .16), pitch(-.35, 3.28, top[0], top[1] - .17, 4.84, 4.9, moss, .33), pitch(top[0], top[1] - .17, 10.1, 3.93, 4.84, 4.9, moss, .33)]
    b += [body([(5.1, 2.6), (9.6, 2.6), (9.6, 2.9), (7.35, 5.2), (5.1, 2.9)], 0, 6.3, ember, pattern="timber"), pitch(4.2, 2.05, 7.35, 5.25, -.9, 6.6, moss, .16), pitch(7.35, 5.25, 10.5, 2.05, -.9, 6.6, moss, .16), pitch(4.2, 1.88, 7.35, 5.08, -.96, -.9, moss, .33), pitch(7.35, 5.08, 10.5, 1.88, -.96, -.9, moss, .33)]
    J, K = ((0, 4.95), (10, 4.95)), ((0, -.85), (10, -.85))                      # the green trusses in both peaks
    b += [on(J, top[0] - 1.6, top[0] + 1.6, 7.0, 7.18, jade, out=.05, near=-.05), on(J, top[0] - .09, top[0] + .09, 6.5, 8.8, jade, out=.06, near=-.06), face(J, [(top[0] + .05, 7.18), (top[0] + .25, 7.18), (top[0] + .95, 8.0), (top[0] + .85, 8.1)], jade, out=.05, near=-.05), face(J, [(top[0] - .25, 7.18), (top[0] - .05, 7.18), (top[0] - .85, 8.1), (top[0] - .95, 8.0)], jade, out=.05, near=-.05)]
    b += [on(K, 6.35, 8.35, 4.0, 4.14, jade, out=.05, near=-.05), on(K, 7.27, 7.43, 3.7, 5.0, jade, out=.06, near=-.06), face(K, [(7.4, 4.14), (7.55, 4.14), (8.0, 4.6), (7.9, 4.7)], jade, out=.05, near=-.05), face(K, [(7.15, 4.14), (7.3, 4.14), (6.8, 4.7), (6.7, 4.6)], jade, out=.05, near=-.05)]
    b += lit(U, [(1.65, 1.0, 1.4, 2.5, 2), (3.5, .75, 3.35, 5.2, 1)], "#b57a3c", case="#8a4424", wide=.1) + lit(((.6, 6.1), (9.6, 6.1)), [(5.35, .8, 4.6, 5.2, 1)], "#b57a3c", case="#8a4424", wide=.08) + leaf(U, 3.55, .95, .35, 2.45, "#a5622c", "#8a4424", ((.3, .7, .55, .85),)) + [on(((.6, 6.1), (9.6, 6.1)), 4.3, 4.9, 6.3, 6.8, "#3a3432", out=.03)]
    b += [slab(1.9, 5.6, 4.9, 6.1, 2.95, 3.12, "#5a4a3c")] + scroll(((1.95, 4.95), (5.6, 4.95)), 0, 3.6, 3.12, .95, "#4a3a34") + [slab(1.95, 1.99, 4.95, 6.1, y, y + .04, "#4a3a34") for y in (3.4, 4.03)] + [slab(1.4, 5.1, 3.4, 6.1, 0, .33, "#a59a88")] + steps(2.8, 4.6, 2.4, 3.4, .33, 2, "#b5aa98")
    b += [on(F, .6, 3.6, .05, 2.3, "#8a4424", out=.03), face(F, [(.95, .05), (3.25, .05), (3.25, 1.95), (2.7, 2.25), (1.5, 2.25), (.95, 1.95)], "#b5938a", out=.05), *(on(F, .97, 3.23, .4 + .38 * j, .42 + .38 * j, "#9a7a72", out=.065) for j in range(4))] + rubble(F, 3.95, 4.5, .05, 2.5, "#a59a88", cobble, .36, .1) + [on(F, .3, .5, 1.95, 2.3, "#3a3432", out=.1)] + lit(S, [(2.2, .8, 1.2, 2.3, 1)], "#b57a3c", case="#8a4424", wide=.08)
    b += [slab(t, t + 1.2, d, d + 1.0, 6.6, h, "#a59a88") for t, d, h in ((1.4, 8.4, 9.2), (7.0, 9.4, 9.6))] + [q for t, d, h in ((1.4, 8.4, 9.2), (7.0, 9.4, 9.6)) for ln, z in ((((t, d), (t + 1.2, d)), 1.2), (((t, d + 1.0), (t, d)), 1.0)) for q in rubble(ln, 0, z, 6.8, h, "#a59a88", cobble, .3, .02)] + dish(2.2, 8.3, 9.7, .42, None, "#d9dada")
    b += grained([slab(-.6, .6, 9.6, 12.8, 3.0, 5.0, ember)], ember, "timber") + [sheet(-1.0, 2.6, 9.3, 13.1, 5.0, 7.4, moss, axis="t", over=0, thick=.14)] + lit(((-.6, 12.8), (-.6, 9.6)), [(1.6, 1.2, 3.4, 4.6, 2)], "#b57a3c", case="#8a4424") + lit(((.62, 17.8), (.62, 12.8)), [(2.4, 1.1, 1.3, 2.5, 2)], "#b57a3c", case="#8a4424", wide=.1) + lit(((0, 12.8), (0, 9.4)), [(1.7, 1.3, 1.2, 2.5, 2)], "#b57a3c", case="#8a4424", wide=.1) + lit(R, [(3.0, 1.0, 1.2, 2.3, 2), (9.0, 1.2, 1.2, 2.5, 2), (14.0, 1.2, 1.2, 2.5, 2)], "#b57a3c", case="#8a4424", wide=.1)
    b += foot((U, L, R, S, F), .3, "#a59a88") + [slab(-.2, -.06, 5.7, 5.84, .1, 3.4, "#4a3a34")]
    P, Q = (-9.6, -5.2), (16.4, -17.8)                                          # the fence along the road: cobble piers with green caps, bars bent in arches
    at = lambda f: (P[0] + (Q[0] - P[0]) * f, P[1] + (Q[1] - P[1]) * f)  # noqa: E731
    marks = (0, .055, .20, .255, .335, .47, .60, .75, .87, 1)
    for i, f in enumerate(marks):
        t, d = at(f)
        b += [slab(t - .3, t + .3, d - .3, d + .3, 0, 1.55, "#a59a88"), slab(t - .38, t + .38, d - .38, d + .38, 1.55, 1.7, "#4f7a6a"), *rubble(((t - .3, d - .3), (t + .3, d - .3)), 0, .6, 0, 1.5, "#a59a88", cobble, .3, .03), *rubble(((t - .3, d + .3), (t - .3, d - .3)), 0, .6, 0, 1.5, "#a59a88", cobble, .3, .03)]
        if i < len(marks) - 1:
            low = .55 if i in (4, 5, 7, 8) else 0
            ln = (at(f + .013), at(marks[i + 1] - .013))
            z = ((ln[1][0] - ln[0][0]) ** 2 + (ln[1][1] - ln[0][1]) ** 2) ** .5
            b += (rubble(ln, 0, z, 0, low, "#a59a88", cobble, .34, .16) if low else []) + [on(ln, .19 * k, .19 * k + .025, low, 1.15 + (.3 if not low else .22) * (1 - (2 * .19 * k / z - 1) ** 2), "#5a5f62", out=.012, near=-.012) for k in range(int(z / .19) + 1)] + [on(ln, 0, z, y, y + .05, "#5a5f62", out=.02, near=-.02) for y in (low + .1, 1.1)]
    b += [q for t, d, w, h, c in ((6.0, -3.2, 1.3, 1.9, "#6d9a3c"), (1.4, 2.2, 1.6, 1.0, "#8ab04a"), (5.0, -4.4, 1.8, 1.0, "#7a3a3a"), (8.8, -3.4, 2.0, 1.3, "#c5b83c"), (11.4, -2.6, 2.4, 1.0, "#6d8c3c"), (4.6, 1.6, 1.4, 1.2, "#6d8c3c")) for q in clump(t, d, w, h, c, "#5f7f38")] + [sheet(-7.2, -2.6, 3.4, 8.2, 2.3, 2.7, moss, over=.15, thick=.12), *(slab(t, t + .16, d, d + .16, 0, 2.3, "#6a3a28") for t in (-7.0, -2.9) for d in (3.6, 7.8))]
    sept("440236409", "Dom z bali z zielonymi krokwiami i ogrodzeniem z otoczaków, ul. Obrońców Westerplatte 47", "a big log house stained ember red under grey-green tiled roofs: a high gable and a lower one before it with an arched garage gate, both peaks filled with a truss painted green, chimneys and a corner of round field stones, a balcony of bent iron over a carved door; the fence runs between cobble piers with green caps, its bars rising in arches. The board offering it for sale is left out.",
         [23.0041664, 53.8357978], 9.6, 19.2, colors(ember, moss, "#b57a3c", "#a59a88", chimney="#a59a88"), 2.7, b, cap=[.9, 9.4, 6.4, 19.0], low=[(-1, 5.08, -1, 6.08, .05)], walls="timber", seen="the front and part of the left side")


DATES.update({
    "1135267373": (1945, 1960, "timber house of an old forest settlement"),
    "896795261": (1945, 1960, "log barn"),
    "896795266": (2008, 2013, "new house still being finished in May 2013"),
    "896795268": (1945, 1958, "boarded house with clipped gables, empty"),
    "896795287": (1985, 2000, "boarded summer house by the lake"),
    "896795285": (2005, 2013, "boarded summer house by the lake"),
    "896795286": (1998, 2012, "log house with a balcony in its roof"),
    "896795283": (1985, 2005, "small log summer house"),
    "896792875": (2005, 2013, "log house on low piers"),
})


def slanted(line, s0, s1, y0, y1, way, color, step=.22, wide=.035, out=.03):
    """The joints of boards nailed on a slant of 45 degrees within a field: `way` is 1 for boards rising to the right, -1 to the left."""
    b, w, h = [], s1 - s0, y1 - y0
    for k in range(1, int((w + h) / step)):
        c = step * k
        p, q = (max(0.0, c - h), min(c, h)), (min(c, w), max(0.0, c - w))
        if q[0] - p[0] < .08:
            continue
        m = (lambda s: s1 - s) if way > 0 else (lambda s: s0 + s)  # noqa: E731
        b.append(face(line, ring([(m(p[0]), y0 + p[1]), (m(q[0]), y0 + q[1]), (m(q[0]), min(y1, y0 + q[1] + wide)), (m(p[0]), min(y1, y0 + p[1] + wide))]), color, out=out))
    return b


def shuttered(line, s, w, y0, y1, frame, leafs, n=2, *, wide=.48, out=.05):
    """A window with an open shutter of louvred boards on either side."""
    b = lit(line, [(s, w, y0, y1, n)], frame, out=out - .01)
    for a in (s - w / 2 - wide - .04, s + w / 2 + .04):
        b += [on(line, a, a + wide, y0 - .06, y1 + .06, leafs, out=out)] + [on(line, a + .06, a + wide - .06, y0 + (y1 - y0) * (k + .5) / 7, y0 + (y1 - y0) * (k + .5) / 7 + .03, "#4a1c24", out=out + .012) for k in range(7)]
    return b


def well(t, d, wall_, roof, high=2.0):
    """A garden well: a boarded kerb under a small roof on two posts."""
    return [slab(t - .5, t + .5, d - .5, d + .5, 0, .85, wall_, pattern="timber"), slab(t - .5, t - .4, d - .05, d + .05, .85, high - .3, wall_), slab(t + .4, t + .5, d - .05, d + .05, .85, high - .3, wall_), sheet(t - .7, t + .7, d - .7, d, high - .45, high, roof, over=0, thick=.06), sheet(t - .7, t + .7, d, d + .7, high, high - .45, roof, over=0, thick=.06)]


def ribbed_roof(t0, t1, d0, d1, y0, y1, shade, step=.3):
    """The waves of corrugated sheets on a slope that rises away from the street."""
    return [sheet(round(t0 + step * k, 3), round(t0 + step * k + .08, 3), d0, d1, y0 + .09, y1 + .09, shade, over=0, thick=.025) for k in range(1, int((t1 - t0) / step))]


def flank_pair(w, d0, d1, wall_, roof, frame, case):
    """The same small dormer with a gable on either long slope of a house w metres wide."""
    b = []
    for ln, a, z in ((side(w - 1.6, 8.4), d0, d1), (((1.6, 8.4), (1.6, 0)), 8.4 - d1, 8.4 - d0)):
        b += flank(ln, a, z, 2.6, 4.6, 6.3, 7.2, wall_, roof, over=.25, out=.3) + lit(ln, [((a + z) / 2, .8, 5.0, 6.2, 1)], frame, case=case, wide=.12)
    return b


def deszczowa(street):
    """Deszczowa between the forest and the lake, May 2013."""
    may = houses(street("ulica Deszczowa", "2013-05"))
    oak = ("#5f8038", "#6d9040", "#527234")
    # 1
    russet, slate, pale, umber = "#6b352f", "#514c4b", "#d8d5cb", "#4a2824"
    F, R, L, A, B = ((2.5, 0), (12.5, 0)), side(12.5, 8.0), ((2.5, 8.0), (2.5, 0)), ((0, 7.9), (0, 3.9)), ((0, 3.9), (2.5, 3.9))
    b = grained(saddle(2.5, 12.5, 0, 4.0, 8.0, 2.85, 6.6, 2.85, 2.5, russet, slate, .45, (.35, .35)), russet, "timber") + seams(2.2, 12.8, -.4, 4.0, 2.48, 6.6, "#45403f", .7)
    b += grained([wedge(0, 2.5, 3.9, 7.9, 1.9, 2.25, 3.15, russet, axis="t")], russet, "timber") + [sheet(-.35, 2.5, 3.6, 8.2, 2.15, 3.2, slate, axis="t", over=0, thick=.09)]
    b += lit(F, [(5.9, 1.0, .95, 2.45, 2), (8.2, 1.0, .95, 2.45, 2)], pale, case=umber, wide=.09) + lit(R, [(4.2, .8, 3.9, 4.85, 2), (2.15, 1.0, .95, 2.4, 2), (5.8, 1.0, .95, 2.4, 2)], pale, case=umber, wide=.09) + lit(L, [(4.55, .92, 1.05, 2.45, 2)], pale, case=umber, wide=.08) + lit(L, [(2.85, 1.35, 4.0, 4.75, 1)], pale) + dish(4.8, .3, 4.1, .48, ((2.2, 8.0), (2.2, 0)), "#b5a89a")
    b += lit(A, [(3.25, .95, 1.25, 1.9, 1), (1.2, 1.2, 1.25, 1.9, 2)], pale) + leaf(B, 1.6, .9, .1, 2.0, "#7a4a3a", umber) + [on(Q, 0, z, -.1, .28, "#8a857c", out=.03) for Q, z in ((F, 10.0), (R, 8.0), (L, 4.1), (A, 4.0), (B, 2.5))] + [slab(7.0, 7.6, 3.7, 4.3, 6.2, 7.5, "#4a3a36", pattern="brick"), slab(1.0, 2.3, 1.8, 2.2, .38, .46, "#6a4a3a"), slab(1.05, 1.15, 1.9, 2.1, 0, .38, "#6a4a3a"), slab(2.15, 2.25, 1.9, 2.1, 0, .38, "#6a4a3a")]
    b += tree(5.2, -2.4, 7.6, 2.4, 13.5, oak, "#5a4c40") + well(-1.6, -4.2, "#6a5a50", "#5a4440", 1.6) + net((-12.0, -4.0), (-2.6, -5.0), "#8a8078", high=1.1, gap=2.4) + lane((-.6, -5.0), (1.2, -5.0), "pales", "#a59c8c", "#8a7a6a", None, 1.15, 1.6, wide=.16) + [q for t, d, w, h in ((-5.0, -2.4, 2.8, 2.0), (.6, -2.0, 2.4, 2.2), (-9.0, 1.0, 4.0, 3.2)) for q in clump(t, d, w, h, "#6d9040", "#7aa04a")]
    may("1135267373", "Bordowy dom z bali pod starym klonem, ul. Deszczowa 1", "a timber house of an old forest settlement, dark red level boards under a sheet roof gone grey: pale windows in dark boards, a low wide one in the gable next to a dish, a lean-to with small windows at that end; a huge old tree hides half of its front, a covered well and a patched fence stand by the road.",
        [23.1054764, 53.8386654], 12.5, 8.0, colors(russet, slate, pale, "#8a857c", chimney="#4a3a36"), 2.5, b, cap=[2.7, 12.3, .2, 7.8], low=[(-1, 2.48, -1, 3.88, .05), (-1, 2.48, 3.88, 9, 1.95)], walls="timber", seen="both gables and the right half of the front")
    # the barn
    grey, old, moss, dark = "#7d7266", "#6a6054", "#7a7a5c", "#2a2624"
    F, R, L = wall(15.2), side(15.2, 6.3), left(6.3)
    b = grained(saddle(0, 15.2, 0, 3.15, 6.3, 2.35, 5.4, 2.35, 2.1, grey, "#a09a92", .45, (.35, .35), .09), grey, "timber") + ribbed_roof(-.35, 15.55, -.45, 3.15, 1.93, 5.4, "#8a857c", .3) + [sheet(8.4, 15.56, -.46, 3.15, 2.02, 5.5, moss, over=0, thick=.03)]
    b += [q for a, z, leafs in ((2.95, 6.45, 6), (8.35, 9.8, 3)) for q in [on(F, a, z, .1, 2.15, "#8a7258", out=.05, pattern="timber_upright"), on(F, a, z, .55, .67, "#6a553f", out=.07), on(F, a, z, 1.65, 1.77, "#6a553f", out=.07), on(F, (a + z) / 2 - .02, (a + z) / 2 + .02, .1, 2.15, dark, out=.075)]] + [on(F, 12.4, 14.9, .05, 2.1, dark, out=.03), on(F, 12.2, 15.1, 2.1, 2.25, "#5a4c40", out=.06)] + [on(F, .1, .2, .1, 2.3, old, out=.05), on(F, 7.3, 7.42, .1, 2.3, old, out=.05), on(F, 11.4, 11.55, .1, 2.3, old, out=.05)]
    for p, q in (((12.35, -.05), (11.75, -1.25)), ((14.95, -.05), (17.0, -1.3))):  # the two leaves of the open gate
        z = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** .5
        b += [on((p, q), 0, z, .08, 2.05, "#8f8474", out=.03, near=-.03, pattern="timber_upright"), on((p, q), 0, z, .4, .52, old, out=.06, near=-.06), on((p, q), 0, z, 1.6, 1.72, old, out=.06, near=-.06), face((p, q), [(.05, .5), (.2, .5), (z - .05, 1.62), (z - .2, 1.62)], old, out=.055, near=-.055)]
    b += [face(R, [(.05, 2.3), (6.25, 2.3), (3.15, 5.25)], "#8f8478", out=.03, pattern="timber_upright"), on(R, 2.6, 3.5, 2.9, 4.2, "#6a5a4c", out=.05, pattern="timber_upright")] + [q for t, d, w, h in ((10.6, -1.2, 1.6, 1.7), (12.0, -2.0, 1.3, 1.0), (16.6, 2.4, 3.0, 2.0), (16.8, 5.0, 3.6, 2.6)) for q in clump(t, d, w, h, "#6d9a40", "#7aa84a")]
    may("896795261", "Stodoła z bali z otwartymi wrotami, ul. Deszczowa", "a long log barn standing right on the sandy road, its timbers silver-grey, under corrugated sheets half covered with moss: two pairs of old plank doors and a wide open gate whose braced leaves hang out over the grass, upright boards in the gable.",
        [23.1057870, 53.8385877], 15.2, 6.3, colors(grey, "#a09a92", old, old, door="#8a7258"), 2.1, b, walls="timber", seen="the front and the gable towards the road")
    # 12
    apricot, tile, plum, shell, umbra = "#dc9a50", "#9a4a34", "#7a4440", "#e0d2b8", "#5a2a24"
    F, R, L, P = wall(12.4), ((12.4, 0), (12.4, 8.4)), ((0, 8.5), (0, 0)), wall(12.4, -.02)
    b = hipblocks(0, 12.4, 0, 12.6, 3.95, 9.5, tile, over=.55) + hipblocks(1.5, 10.9, 5.0, 17.9, 3.95, 9.4, tile, over=.5) + [body([(3.55, 3.8), (8.7, 3.8), (8.7, 6.9), (6.12, 8.25), (3.55, 6.9)], -.02, 6.0, apricot), pitch(3.2, 6.72, 6.12, 8.28, -.4, 5.6, tile, .12), pitch(6.12, 8.28, 9.05, 6.72, -.4, 5.6, tile, .12)]
    b += [on(P, 4.6, 7.65, 3.72, 7.0, plum, out=.03), blob(P, 6.12, 6.35, 3.05, 1.7, plum, .03, 14)] + lit(P, [(6.12, 2.45, 3.8, 5.95, 3)], umbra, out=.05) + [face(P, [(4.95, 6.1), (7.3, 6.1), (7.15, 6.5), (6.75, 6.85), (6.12, 6.98), (5.5, 6.85), (5.1, 6.5)], "#4d575c", out=.05), on(P, 5.5, 5.55, 6.1, 6.8, umbra, out=.065), on(P, 6.7, 6.75, 6.1, 6.8, umbra, out=.065)]
    b += [on(P, s - 1.3, s + 1.3, 1.15, 3.05, plum, out=.03) for s in (2.35, 10.1)] + lit(P, [(2.35, 1.95, 1.4, 2.85, 2), (10.1, 1.95, 1.4, 2.85, 2)], umbra, out=.05) + [on(P, 5.0, 7.25, .45, 2.95, plum, out=.03), on(P, 5.2, 7.05, .45, 2.7, "#7a3a28", out=.05)] + [on(P, 5.3 + .43 * i, 5.62 + .43 * i, .6 + .52 * j, 1.0 + .52 * j, "#5a2a1c", out=.065) for i in range(4) for j in range(4)]
    b += [slab(3.4, 8.8, -2.2, 0, 3.2, 3.55, shell), slab(3.3, 8.9, -2.3, 0, 3.55, 3.66, "#c5bcae"), *(slab(t - .17, t + .17, -2.0, -1.66, .45, 3.2, shell) for t in (3.75, 8.45)), *(slab(t - .24, t + .24, -2.07, -1.59, y, y + .14, shell) for t in (3.75, 8.45) for y in (.45, 3.06)), slab(3.2, 9.0, -2.3, 0, 0, .45, "#b5aea2"), slab(3.0, 9.2, -2.7, -2.3, 0, .3, "#a59e92"), slab(2.8, 9.4, -3.1, -2.7, 0, .15, "#a59e92")]
    b += foot((F, R, L), .5, shell) + lit(R, [(2.3, 1.0, 1.45, 2.95, 1), (5.4, .75, 2.2, 3.0, 1)], umbra, case=plum) + lit(L, [(2.4, 1.0, 1.45, 2.95, 1), (5.8, 1.2, 1.45, 2.95, 2)], umbra, case=plum) + flank_pair(12.4, 3.6, 5.4, apricot, tile, umbra, plum) + [slab(12.4, 14.6, 8.6, 12.4, 0, .9, "#b5aea2"), *(slab(14.6 + .3 * k, 14.9 + .3 * k, 8.6, 12.4, 0, .75 - .15 * k, "#a59e92") for k in range(5))]
    b += [slab(3.4, 4.1, 7.4, 8.0, 7.0, 10.0, "#8a4030", pattern="brick"), slab(8.6, 9.2, 9.0, 9.6, 7.4, 9.9, "#8a4030", pattern="brick"), slab(-.08, .06, -.2, -.06, .1, 3.8, umbra), slab(12.34, 12.48, -.2, -.06, .1, 3.8, umbra)]
    for k in range(9):                                                         # boards rising in an arch between brick piers, iron scrolls above and below
        p, q = (-9.6 + 3.05 * k, -9.9 - .32 * k), (-6.55 + 3.05 * k, -10.22 - .32 * k)
        ln = (p, q)
        b += [on(ln, -.24, .24, 0, 1.75, "#9a4434", out=.24, near=-.24, pattern="brick"), on(ln, -.3, .3, 1.75, 1.88, "#a5504a", out=.3, near=-.3), on(ln, .24, 2.83, -.1, .35, "#9a4434", out=.12, near=-.12, pattern="brick")]
        ys = [1.2 + .42 * (1 - ((i - 5) / 5) ** 2) for i in range(11)]
        b += [face(ln, [(.3 + .247 * i, .5 + .22 * (1 - ((i - 5) / 5) ** 2)), (.3 + .247 * (i + 1) - .02, .5 + .22 * (1 - ((i - 4) / 5) ** 2)), (.3 + .247 * (i + 1) - .02, ys[i + 1]), (.3 + .247 * i, ys[i])], "#8f2c22", out=.03, near=-.03) for i in range(10)]
        b += [face(ln, [(.3 + .247 * i, ys[i]), (.3 + .247 * (i + 1), ys[i + 1]), (.3 + .247 * (i + 1), ys[i + 1] + .05), (.3 + .247 * i, ys[i] + .05)], "#26262a", out=.045, near=-.045) for i in range(10)] + [blob(ln, 1.53, 1.12, .32, .44, "#26262a", .05, 8), on(ln, 1.5, 1.56, 1.6, 1.95, "#26262a", out=.02, near=-.02), *(blob(ln, 1.53 + x, 1.72 - abs(x) * .16, .2, .13, "#26262a", .02, 7) for x in (-1.0, -.6, -.2, .2, .6, 1.0)), *(blob(ln, .6 + .47 * i, .44, .26, .14, "#26262a", .02, 7) for i in range(5))]
    may("896795266", "Morelowy dom z arkadowym oknem i kolumnami, ul. Deszczowa 12", "a new apricot house under a big hipped roof of red-brown tiles, still among sand heaps in May 2013: in the middle a gable with a tall window under a round fanlight, below it a small portico on two columns before a carved double door, windows in plum bands; the fence is a show of its own: red boards in arches between brick piers, with wrought-iron scrolls and a rosette in every field.",
        [23.1064374, 53.8386734], 12.4, 17.9, colors(apricot, tile, umbra, shell, chimney="#8a4030"), 3.9, b, cap=[1.7, 10.7, .3, 17.6], seen="the front and the right side")
    # 18
    char, rust, ghost, soot = "#564e48", "#7d4c2e", "#c5c0b2", "#3f3834"
    F, R, L = wall(9.3), side(9.3, 7.2), left(7.2)
    b = grained(jerkin(0, 9.3, 0, 3.6, 7.2, 3.05, 7.3, 3.05, 2.7, char, rust, over=.5, ends=(.4, .4), cut=(1.1, 1.1), run=1.0), char, "timber") + seams(-.3, 9.6, -.4, 2.6, 2.6, 6.1, "#6a4028", .55)
    b += [on(Q, 0, z, .1, 1.0, "#5f564f", out=.03, pattern="timber_upright") for Q, z in ((F, 9.3), (R, 7.2), (L, 7.2))] + [on(Q, 0, z, 1.0, 1.1, "#6a6058", out=.05) for Q, z in ((F, 9.3), (R, 7.2), (L, 7.2))] + [on(F, 0, 9.3, 2.72, 3.0, soot, out=.06)] + [on(F, a, z, 1.12, 2.7, "#5f564f", out=.03, pattern="timber_upright") for a, z in ((0, .35), (3.2, 4.5), (5.8, 6.55), (8.95, 9.3))]
    b += slanted(F, .4, 1.4, 1.14, 2.68, 1, soot) + slanted(F, 8.25, 8.92, 1.14, 2.68, -1, soot)
    for s in (2.3, 7.4):                                                       # three upright lights crossed low and high
        b += lit(F, [(s, 1.42, 1.15, 2.6, 3)], ghost, case="#8a8276", wide=.09) + [on(F, s - .7, s + .7, y, y + .05, ghost, out=.11) for y in (1.6, 2.15)]
    b += [on(F, 4.55, 5.75, .25, 2.7, "#8a8276", out=.03), on(F, 4.65, 5.13, .3, 2.6, ghost, out=.05), on(F, 5.17, 5.65, .3, 2.6, ghost, out=.05)] + [on(F, a, a + .3, y0, y1, c, out=.065) for a in (4.74, 5.26) for y0, y1, c in ((1.95, 2.45, "#3f3a36"), (1.1, 1.8, "#a59e90"), (.42, .95, "#a59e90"))] + [on(R, 3.0, 4.2, 3.6, 4.9, "#2f2a28", out=.03), on(R, 3.0, 4.2, 4.2, 4.28, char, out=.05)] + lit(L, [(3.6, 1.1, 1.15, 2.5, 2)], ghost)
    b += [slab(4.4, 5.1, 3.3, 3.9, 7.0, 8.0, "#8a6a50", pattern="brick"), slab(4.35, 5.15, 3.25, 3.95, 7.75, 7.85, "#5a4a40"), slab(2.0, 2.02, 3.5, 3.52, 7.3, 8.2, "#4a4a48")] + [q for t, w, h in ((.9, 1.2, .9), (2.0, 1.0, 1.4), (3.4, 1.4, 1.5), (4.2, .9, .8), (8.4, 1.1, 2.6), (9.2, 1.4, 2.0)) for q in clump(t, -.6, w, h, "#7a9a34", "#8aac3e")]
    lilac = ("#5f7f3c", "#6d8c48", "#7a7a88")
    b += [q for k, (t, d, w, h) in enumerate(((11.4, -1.4, 3.4, 3.2), (13.4, -3.0, 3.8, 3.4), (15.6, -4.0, 4.0, 3.2), (13.0, .8, 3.8, 3.6), (17.6, -5.0, 3.6, 2.8), (16.0, -1.0, 4.0, 3.4))) for q in clump(t, d, w, h, lilac[k % 2], lilac[2 if k % 2 else 1])] + [slab(-6.6, -3.2, 5.0, 9.0, 0, 1.75, "#6a625a", pattern="timber_upright"), sheet(-6.8, -3.0, 4.8, 9.2, 1.8, 2.15, "#8a857c", thick=.07), slab(-3.4, -1.2, 1.2, 2.6, 0, .35, "#a5a8a6")]
    may("896795268", "Opuszczony dom z naczółkami i skośnym szalunkiem, ul. Deszczowa 18", "an empty old house of dark, weathered boards under a rust-brown roof with clipped gables: upright boards at its foot, slanting ones like half a herring-bone beside the windows, a pale double door with panels and two windows of three lights with thin cross bars and lace still behind them; young maples climb the wall, a wall of lilacs hides one end.",
        [23.1080062, 53.8391985], 9.3, 7.2, colors(char, rust, ghost, "#6a6058", chimney="#8a6a50"), 2.75, b, walls="timber", seen="the front and the top of the right gable")
    # 7
    pine, deepg, claret, pink = "#2f5f48", "#28523e", "#7a2c38", "#b5788a"
    F, J, R = wall(8.8), wall(8.8, -.4), side(8.8, 13.2)
    b = [body([(0, 2.7), (8.8, 2.7), (8.8, 4.25), (4.4, 8.0), (0, 4.4)], -.4, 13.2, deepg, pattern="timber"), pitch(-2.4, 2.5, 4.4, 8.05, -1.1, 13.7, "#6a3a36", .13), pitch(4.4, 8.05, 9.5, 3.75, -1.1, 13.7, "#6a3a36", .13), pitch(-2.4, 2.34, 4.4, 7.89, -1.15, -1.1, claret, .22), pitch(4.4, 7.89, 9.5, 3.59, -1.15, -1.1, claret, .22)]
    b += slanted(J, 2.0, 4.38, 5.75, 6.4, 1, "#1f4434", .2) + slanted(J, 4.42, 6.8, 5.75, 6.4, -1, "#1f4434", .2) + [on(J, 1.75, 7.0, 5.6, 5.7, "#3a6e54", out=.05), on(J, 0, 8.8, 2.7, 2.85, "#3a6e54", out=.05)] + [q for s in (2.25, 4.4, 6.55) for q in shuttered(J, s, .8, 3.75, 5.1, claret, claret, 2, wide=.36)] + [q for s in (1.85, 4.55, 7.15) for q in shuttered(F, s, .95, .95, 2.35, claret, claret, 2)]
    b += [on(Q, 0, z, .6, 2.7, pine, out=.02, pattern="timber_upright") for Q, z in ((F, .45),)] + foot((F, R), .62, pink) + [q for s in (2.9, 7.6) for q in shuttered(R, s, .95, 1.4, 2.8, claret, claret, 2)] + [slab(8.7, 8.86, -.12, .04, .6, 3.6, deepg), slab(3.0, 3.7, 6.0, 6.7, 6.4, 8.6, "#a58a5a", pattern="brick"), slab(2.9, 3.8, 5.9, 6.8, 8.6, 8.72, "#6a5a48")]
    b += [slab(-2.2, 0, .2, 13.0, 0, .5, "#8a4a44"), *(slab(-2.1, -1.95, d, d + .15, .5, 2.75, claret) for d in (.3, 3.4, 6.6, 9.8, 12.7)), *grid(((-2.05, 13.0), (-2.05, 1.6)), 0, 11.4, .5, .85, "boards", claret), *steps(-2.0, -.3, -1.2, .2, .5, 4, "#a5463c", claret), slab(-2.35, -2.2, -1.0, 13.6, 2.3, 2.42, "#4a2c2a")]
    b += lane((-12.0, -4.8), (-3.6, -4.4), "pales", "#2f6a50", None, ("#a5a298", .1), 1.2, 2.6) + lane((-1.8, -4.3), (12.4, -3.6), "pales", "#2f6a50", None, ("#a5a298", .1), 1.2, 2.6) + lane((12.4, -3.5), (12.8, 8.0), "pales", "#2f6a50", None, ("#a5a298", .1), 1.2, 2.6)
    b += [slab(t - .06, t + .06, d - .06, d + .06, 0, 2.05, claret) for t in (-3.4, -2.0) for d in (-4.6, -3.6)] + [pitch(-3.8, 1.95, -2.7, 2.25, -4.65 + .5 * k, -4.55 + .5 * k, claret, .1) for k in range(3)] + [pitch(-2.7, 2.25, -1.6, 1.95, -4.65 + .5 * k, -4.55 + .5 * k, claret, .1) for k in range(3)] + trellis(((-3.4, -3.5), (-3.4, -4.7)), 0, 1.2, .3, 1.8, .25, claret, .04)
    b += spruce(5.9, -2.6, 3.6, 9.2, "#4a7050") + spruce(-.4, -3.2, 2.0, 3.0, "#6f8f90") + spruce(-4.6, -3.6, 2.4, 3.6, "#6f8f90") + clump(-5.6, -2.0, 2.0, 1.6, "#5f7a44", "#7a7a4c") + clump(2.4, -3.6, 1.4, .7, "#6d8c48", "#8aa060")
    may("896795287", "Zielony dom z bordowymi okiennicami nad jeziorem, ul. Deszczowa 7", "a dark green boarded house by the lake, its gable to the road leaning a little out over the ground floor: every window between claret shutters, slanting boards meeting in the peak, one long slope of the roof running down over a veranda with claret posts and brick-red steps, the base painted pink; a claret pergola over the gate, green pales and a tall spruce.",
        [23.1082620, 53.8394273], 8.8, 13.2, colors(pine, "#6a3a36", claret, pink, chimney="#a58a5a"), 2.75, b, cap=[.2, 8.6, .2, 13.0], walls="timber", seen="the front, the veranda and the right side")
    # 9
    milk, teal, log_, sheetg = "#e2e0d8", "#23685a", "#8f5630", "#6f8078"
    F, G, D = wall(7.1), ((7.1, .3), (12.3, .3)), ((.6, 8.6), (.6, .4))
    b = [body([(0, 2.4), (7.1, 2.4), (7.1, 3.85), (3.6, 6.95), (0, 3.85)], 0, 8.6, milk, pattern="timber"), pitch(-.5, 3.42, 3.6, 7.0, -.5, 9.0, sheetg), pitch(3.6, 7.0, 7.6, 3.42, -.5, 9.0, sheetg), pitch(-.5, 3.3, 3.6, 6.88, -.55, -.5, teal, .2), pitch(3.6, 6.88, 7.6, 3.3, -.55, -.5, teal, .2)]
    b += [wedge(.6, 3.6, 1.4, 7.4, 3.6, 5.6, 6.7, milk, axis="t", pattern="timber"), sheet(.2, 3.6, 1.1, 7.7, 5.5, 6.95, sheetg, axis="t", over=0, thick=.1)] + lit(D, [(2.2, 1.1, 4.5, 5.4, 2), (5.6, 1.1, 4.5, 5.4, 2)], teal) + [slab(2.6, 3.2, 6.2, 6.8, 6.4, 7.9, "#3f7a68")]
    b += lit(F, [(2.25, 1.35, 1.15, 2.6, 2), (3.65, .95, 4.35, 5.5, 2), (6.4, .5, .8, 2.1, 1), (6.2, .45, 3.0, 3.6, 1)], teal, case=teal, wide=.1) + [on(F, 4.5, 5.75, .05, 2.5, teal, out=.03), on(F, 4.95, 5.65, .1, 2.4, "#4a3a34", out=.05), on(F, 4.2, 4.6, .1, 2.4, teal, out=.09, pattern="timber_upright")] + [on(F, a, z, .05, 3.8, teal, out=.03) for a, z in ((0, .12), (6.98, 7.1))] + [on(F, 0, 7.1, -.05, .2, teal, out=.05), on(((0, 8.7), (0, 0)), 0, 8.7, -.05, .2, teal, out=.05)] + lit(((0, 8.7), (0, 0)), [(2.6, 1.1, 1.15, 2.5, 2), (6.0, 1.1, 1.15, 2.5, 2)], teal, case=teal, wide=.08)
    b += [slab(7.1, 9.4, .3, 6.0, 0, 2.35, milk, pattern="timber"), slab(9.4, 12.3, .3, 7.0, 0, 2.35, log_, pattern="timber"), sheet(7.0, 12.4, -.1, 7.0, 2.4, 2.95, "#5a5650", over=0, thick=.09), on(G, .35, 1.6, .05, 2.2, teal, out=.03), on(G, .55, 1.4, .1, 2.1, "#3a4a48", out=.05), on(G, 2.45, 4.0, .75, 2.15, "#3a2c26", out=.03), *trellis(G, 2.45, 4.0, .75, 2.15, .28, "#a5683c", .035), on(G, 4.1, 5.1, .1, 2.15, "#2a2a2c", out=.04)]
    b += net((-6.0, -4.9), (8.8, -5.9), "#6a6a62", high=1.0, gap=2.8) + [on(((1.6, -4.6), (6.4, -5.0)), 0, 4.8, y, y + .2, "#6a645c", out=.04, near=-.04) for y in (.05, .28, .51)] + spruce(-3.6, -3.8, 4.4, 11.0, "#46663a") + tree(3.4, -4.2, 4.4, 5.6, 12.5, ("#5f7e48", "#6d8c50", "#54723e"), "#7a6452") + tree(6.6, -4.8, 4.0, 5.0, 12.0, ("#5f7e48", "#6d8c50", "#54723e"), "#8a6a50") + [slab(-5.6, -1.4, 3.2, 4.2, 0, 1.1, "#8a6a4c", pattern="timber")]
    may("896795285", "Biały drewniany domek z zielonymi ramami, ul. Deszczowa 9", "a white boarded house by the lake with everything trimmed in deep teal green: frames, corner boards, a low base and the doors, under a green-grey sheet roof with a long dormer on the lake side; low rooms join it to the log house next door, the last of them brown with a lattice; stacked firewood and pines behind wire mesh.",
        [23.1085780, 53.8395083], 12.4, 8.7, colors(milk, sheetg, teal, teal), 2.45, b, cap=[.2, 6.9, .2, 8.4], low=[(7.12, 13, -1, 10, .05)], walls="timber", seen="the front between the pines")
    # 11
    honey, taupe, coffee, wine = "#a5653a", "#625c54", "#3a2a26", "#6a2430"
    F, U, R = ((.3, .15), (9.7, 0)), wall(9.7, .75), side(9.7, 8.7)
    b = grained(saddle(0, 9.7, .1, 4.4, 8.7, 2.9, 7.2, 2.9, 2.6, honey, taupe, .55, (.45, .45)), honey, "timber") + seams(-.4, 3.1, -.3, 4.4, 2.51, 7.2, "#56504a", .32) + seams(7.4, 10.1, -.3, 4.4, 2.51, 7.2, "#56504a", .32) + [dict(q, pattern="timber") if q["color"] == honey and "pattern" not in q else q for q in lid(3.3, 7.1, .75, 4.4, 5.9, 7.15, honey, taupe, base=3.0, over=.3, out=1.1)]
    b += [slab(3.1, 7.3, -1.7, .75, 2.75, 2.93, "#7a4a2c")] + crossed(((3.1, -1.65), (7.3, -1.65)), 0, 4.2, 2.93, 3, "#8f5630", 1.05) + [slab(t - .08, t + .08, -1.65, -1.49, .15, 2.75, "#8f5630") for t in (3.25, 7.15)] + [slab(3.12, 3.2, -1.6, .7, y, y + .1, "#8f5630") for y in (3.3, 3.85)] + [slab(7.2, 7.28, -1.6, .7, y, y + .1, "#8f5630") for y in (3.3, 3.85)] + [face(wall(9.7, -1.6), [(3.33, 2.2), (3.33, 2.72), (3.85, 2.72)][::-1], "#8f5630", out=.03), face(wall(9.7, -1.6), [(7.07, 2.2), (7.07, 2.72), (6.55, 2.72)], "#8f5630", out=.03)]
    b += lit(U, [(5.1, 1.9, 3.1, 5.35, 3)], coffee, glass="#8a9aa5") + lit(F, [(1.75, 1.4, 1.0, 2.5, 2), (7.45, 1.45, 1.0, 2.5, 2)], coffee, case=coffee, wide=.1) + leaf(F, 4.7, 1.0, .2, 2.5, "#3f2a28", coffee, ((.25, .75, .45, .9),)) + dish(3.0, .2, 4.9, .42, None, "#4a4644") + [on(Q, 0, z, -.1, .25, "#8a857c", out=.03) for Q, z in ((F, 9.4), (R, 8.7))] + [slab(5.6, 6.2, 4.1, 4.7, 6.8, 8.0, "#4a4644", pattern="brick"), slab(9.6, 9.74, -.2, -.06, .1, 2.75, coffee)]
    b += lit(R, [(4.4, 1.1, 3.9, 5.2, 2), (2.4, 1.1, 1.0, 2.4, 2), (6.4, 1.1, 1.0, 2.4, 2)], coffee, case=coffee, wide=.08) + leaves(6.9, 7.4, .2, 2.7, -1.75, ("#7a9a3c", "#8aac48", "#6d8c34")) + clump(2.6, -2.0, 1.3, .8, "#7a9a3c", "#8aac48") + [slab(4.0, 5.6, -6.9, -1.7, -.03, .03, "#a5756a")]
    b += lane((-.4, -7.0), (4.0, -7.0), "pales", wine, wine, ("#a5a298", .22), 1.65, 2.2, wide=.12) + lane((5.6, -7.0), (15.4, -7.3), "pales", wine, wine, ("#a5a298", .3), 1.65, 2.45, wide=.12) + lane((4.0, -7.0), (5.6, -7.0), "pales", wine, wine, None, 1.65, 1.6, wide=.12) + lane((-2.0, -.6), (-.5, -6.9), "pales", wine, wine, ("#a5a298", .2), 1.4, 2.4, wide=.1)
    may("896795286", "Dom z bali z balkonem w dachu, ul. Deszczowa 11", "a honey-brown log house under grey-brown tiles: a wide dormer in the middle opens on to a balcony of crossed beams that rests on two braced posts and covers the door, dark window frames, a dish beside it; wine-red pales on a concrete base step down along the road.",
        [23.1087383, 53.8395272], 9.7, 8.7, colors(honey, taupe, coffee, "#8a857c", chimney="#4a4644"), 2.65, b, cap=[.4, 9.5, .4, 8.5], walls="timber", seen="the front")
    # 15
    brickred, tiled_, ochre = "#8f4430", "#a5522f", "#a5703a"
    F, R, L = ((.75, .5), (5.45, .5)), ((5.45, .5), (5.45, 8.3)), ((.75, 8.3), (.75, .5))
    b = [slab(.75, 5.45, .5, 8.3, 0, 3.0, brickred, pattern="timber"), body([(.75, 3.0), (5.45, 3.0), (5.45, 3.9), (3.1, 7.3), (.75, 3.9)], .5, 8.3, brickred, pattern="timber"), pitch(0, 2.85, 3.1, 7.35, -.15, 8.8, tiled_), pitch(3.1, 7.35, 6.2, 2.85, -.15, 8.8, tiled_), pitch(0, 2.72, 3.1, 7.22, -.2, -.15, "#b5633c", .2), pitch(3.1, 7.22, 6.2, 2.72, -.2, -.15, "#b5633c", .2), slab(0, .75, .1, 8.6, 2.82, 2.9, "#7a3a28"), slab(5.45, 6.2, .1, 8.6, 2.82, 2.9, "#7a3a28")]
    b += lit(F, [(2.35, 1.0, 4.05, 5.2, 2)], "#7a3a20", case="#a5522f", wide=.09) + [on(F, 1.7, 3.0, 1.3, 2.62, "#7a3a20", out=.03), on(F, 1.78, 2.33, 1.38, 2.54, ochre, out=.06), on(F, 2.37, 2.92, 1.38, 2.54, ochre, out=.06), on(F, 0, 4.7, 2.72, 2.88, "#a04c34", out=.06)] + [on(R, a, a + .5, 1.4, 2.5, ochre, out=.05) for a in (3.1, 3.62)] + [on(L, a, a + .5, 1.4, 2.5, ochre, out=.05) for a in (3.1, 3.62)] + [on(Q, 0, z, 0, .28, "#a5a29a", out=.05) for Q, z in ((F, 4.7), (R, 7.8), (L, 7.8))]
    b += [slab(t - .12, t + .12, .42, .5, .3 + .22 * k, .42 + .22 * k, "#a04c34") for t in (.75, 5.45) for k in range(12)] + well(-.6, -1.6, "#7a3a2c", "#8a6a58", 1.9) + [face(((-.2, .2), (.7, .2)), [(.1 * k, 0), (.1 * k + .07, 0), (.1 * k + .5, 2.3 - .15 * k), (.1 * k + .43, 2.3 - .15 * k)], "#8a4a3a", out=.02) for k in range(4)]
    b += net((-1.8, -5.7), (2.0, -5.9), "#2f6a58", high=1.3, gap=1.9) + net((2.2, -5.9), (9.6, -6.3), "#2f6a58", high=1.3, gap=1.8) + net((-1.8, 2.0), (-1.8, -5.6), "#2f6a58", high=1.2, gap=2.4) + [q for k in range(6) for q in spruce(-2.8 + .3 * (k % 2), -4.6 + 1.7 * k, 2.0, 1.9 + .2 * (k % 3), "#4f7240")] + [q for k in range(7) for q in spruce(10.6, -5.6 + 1.7 * k, 1.8, 2.0 + .15 * (k % 3), "#5a7c46")] + [slab(t, t + .45, -7.0, 8.0, -.03, .02, "#b5b2a8") for t in (6.6, 8.4)]
    may("896795283", "Letni domek z bali o stromym dachu, ul. Deszczowa 15", "a small red-brown log cabin with a steep orange-brown tiled roof reaching almost to the ground floor's lintels: a window in the gable, closed ochre shutters below, crossed log ends at the corners; a boarded well with its own roof, green mesh gates and two strips of paving down to the lake. The map shows the outline of its roof, the walls are narrower.",
        [23.1093151, 53.8395862], 6.1, 8.9, colors(brickred, tiled_, "#7a3a20", "#a5a29a"), 2.8, b, cap=[1.0, 5.2, .8, 8.0], low=[(-1, 8, -1, 10, .05)], walls="timber", seen="the gable and both sides")
    # the log house on piers
    larch, olive, bark, lead = "#b56a30", "#6a7444", "#3f3028", "#4a5a58"
    F, P, E, G = ((4.7, 1.5), (8.4, 1.5)), ((1.6, 0), (4.7, 0)), ((0, 9.9), (0, 1.5)), ((-3.0, 4.0), (0, 4.0))
    b = grained(jerkin(0, 8.4, 1.5, 5.7, 9.9, 2.9, 6.9, 2.9, .35, larch, olive, over=.7, ends=(.5, 3.4), cut=(1.3, 1.3), run=1.2), larch, "timber") + [slab(0, 8.4, 1.5, 9.9, .35, 2.9, larch, pattern="timber"), slab(1.6, 4.7, 0, 1.6, .35, 2.75, larch, pattern="timber"), slab(-3.0, 0, 4.0, 9.6, .1, 2.45, larch, pattern="timber")]
    b += [body([(1.6, 2.7), (4.7, 2.7), (3.15, 3.75)], .05, 3.4, larch, pattern="timber"), pitch(.9, 2.25, 3.15, 3.85, -.7, 3.4, olive, .12), pitch(3.15, 3.85, 5.4, 2.25, -.7, 3.4, olive, .12), pitch(.9, 2.12, 3.15, 3.72, -.75, -.7, lead, .2), pitch(3.15, 3.72, 5.4, 2.12, -.75, -.7, lead, .2)]
    b += [slab(t - .11, t + .11, d, d + .22, 0, .38, "#d5d2c8") for t, d in ((1.75, .05), (4.55, .05), (4.95, 1.55), (6.6, 1.55), (8.2, 1.55), (11.3, 1.7), (11.3, 5.6), (11.3, 9.4))]
    b += leaf(P, 1.45, .95, .5, 2.5, "#c07a34", bark) + lit(P, [(.5, .5, 1.3, 2.5, 1), (2.45, .5, 1.3, 2.5, 1)], bark, case=bark, wide=.06) + lit(F, [(1.0, 1.05, 1.1, 2.35, 1), (2.6, 1.3, 1.1, 2.4, 1)], "#7a4424", case=bark, wide=.1) + tiled(4.6, 7.2, 3.3, 4.62, 4.3, 5.57, 2, w=.8) + [slab(5.4, 5.95, 5.0, 5.5, 5.9, 7.7, "#b58a50", pattern="brick")] + steps(2.3, 3.7, -1.3, 0, .5, 4, "#8f8a80")
    b += [on(E, 0, 8.4, 2.9, 3.0, bark, out=.03)] + lit(E, [(4.2, .8, 3.6, 4.7, 2), (2.9, .7, 3.5, 4.4, 1)], bark, case=bark, wide=.07) + [on(G, .25, 2.75, .12, 2.3, "#8f9294", out=.03), on(G, .35, 2.65, .15, 2.2, "#4a3230", out=.05), slab(-3.1, .1, 3.9, 9.6, 0, .12, "#a5a29a"), sheet(-7.6, .1, 3.3, 10.2, 2.35, 3.1, lead, axis="t", over=0, thick=.12), sheet(-7.6, .1, 3.3, 10.2, 2.47, 3.22, olive, axis="t", over=0, thick=.05)] + [q for d in (3.6, 6.6, 9.6) for q in (slab(-7.2, -7.04, d, d + .16, .4, 2.3, bark), slab(-7.27, -6.97, d - .07, d + .23, 0, .4, "#d5d2c8"))]
    b += [slab(8.4, 11.6, 1.7, 9.7, .3, .45, "#7a4a2c"), slab(8.4, 11.6, 1.6, 1.7, .2, .45, larch), *(slab(11.4, 11.56, d, d + .16, .45, 2.75, bark) for d in (1.75, 5.6, 9.5)), *grid(((8.4, 1.72), (11.5, 1.72)), 0, 3.1, .45, .95, "boards", "#5a3a28"), *grid(((11.52, 1.8), (11.52, 9.6)), 0, 7.8, .45, .95, "boards", "#5a3a28")] + [slab(-6.0, -4.0, 5.4, 6.4, 0, .5, "#6a5a4c", pattern="timber"), slab(-5.6, -4.8, 7.0, 8.4, .1, .75, "#4a5a50")]
    b += net((-16.0, 11.8), (14.0, 11.0), "#3f7a6a", high=1.4, gap=2.6) + [slab(16.2, 16.45, -.6, -.35, 0, 5.4, "#8a857c"), dict(rect_m=[12.8, 16.6, 1.6, 5.4], from_m=-.1, to_m=.9, shape="cone", color="#c5aa94"), slab(-21.0, -18.4, 7.4, 9.0, 0, 1.9, "#8a7a68", pattern="timber_upright"), slab(-21.2, -18.2, 7.2, 9.2, 1.9, 2.05, "#5a5048")]
    may("896792875", "Dom z bali na białych słupkach, ul. Deszczowa", "a new house of orange-brown logs raised on short white piers among tall pines: olive-green tiles with clipped gables, a small porch with its own gable, a carved door and loose slabs for steps, a covered terrace at the lake end, a garage and a wide carport at the other. The map shows only its middle part, the ends are placed by eye.",
        [23.1114345, 53.8393215], 7.1, 8.2, colors(larch, olive, bark, "#d5d2c8", chimney="#b58a50"), 2.8, b, low=[(-1, 9, -1, 10, .05)], cap=[1.0, 6.0, 2.0, 7.0], walls="timber", seen="the front, the garage end and, from farther along, the gable above it")
