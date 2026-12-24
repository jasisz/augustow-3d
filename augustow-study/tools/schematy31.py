"""Buildings that took their look from the generic recipe, read off Street View (round thirty-one).
Every building was looked at and carries its own colours, openings, roof, yard and fence, on each side that a picture shows. The plans from the
map, the eaves, ridges and slopes from the GUGiK surface model; places along the walls were read off the panoramas, with the camera fitted to
the mapped corners. Walls that were not seen are guessed and say so."""
from market import dates as _dates
from schematy8 import WHITE, slab
from schematy11 import on
from schematy12 import colors, sheet, unlined, wedge
from schematy13 import face
from schematy15 import MONTHS, body, flight, pitch, rubble, streets
from schematy16 import dish, lane, pots, side, spruce
from schematy17 import clump, tree
from schematy18 import grid, left, saddle
from schematy19 import flank, gablet, steps
from schematy20 import cypress, seams, settle
from schematy21 import net
from schematy23 import clear, gabled, joints
from schematy24 import blockwork, grained, leaf, lit, trellis, wall
from schematy25 import foot, houses
from schematy26 import gate_panel, prism, skylight, stack, tent
from schematy27 import arched, finish, gate, logs, lying, rear
from schematy28 import deck, gapped, pent
from schematy29 import across, bow_top, halfhip, hips, pipes, thujas
from schematy30 import balusters, pickets, ribs

for _k, _v in (("2012-07", "July 2012"), ("2017-09", "September 2017"), ("2019-06", "June 2019"), ("2023-10", "October 2023"), ("2026-05", "May 2026")):
    MONTHS.setdefault(_k, _v)
DATES = {
}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def entries(h):
    out = []
    street = streets(out, DATES)
    estate(street)
    partyzantow(street)
    wiejska(street)
    kopernika(street)
    storczykowa(street)
    zlota(street)
    letniskowa(street)
    sluzowa(street)
    przemyslowa(street)
    cienista(street)
    gajowa(street)
    mazurska(street)
    raczkowska(street)
    sportowa(street)
    klonownica(street)
    produkcyjna(street)
    spokojna(street)
    lasanek(street)
    plazowa(street)
    guzia(street)
    kamienna(street)
    for e in unlined(out):
        finish(e, BACKS, PROUD)
        e["params"]["blocks"] = settle(clear(e["params"]["blocks"], e["params"]["colors"]))
    return out


DATES.update({
    "245272654": (1975, 1990, "small service hut of the housing estate under a single slope, plastered and painted over"),
    "439600706": (1930, 1960, "end part of a boarded house, raised and boarded anew later"),
    "439575964": (1990, 2008, "narrow shop built on to the neighbouring house"),
    "1106005728": (1900, 1939, "log barn on a town plot, its gable of upright boards"),
    "439610524": (1970, 1990, "yard building of white silicate brick with red courses"),
    "439610183": (1980, 2000, "plastered workshop under a low gabled roof"),
    "440237391": (1985, 2005, "corner shop under a pointed sheet roof with two dormers"),
    "377719054": (1985, 2000, "house under a hipped roof of maroon tiles with small gabled dormers"),
    "439610155": (1965, 1985, "garage and stores of bare blocks"),
})


def estate(street):
    """Small buildings of the estates and yards west of the canal."""
    sep = houses(street("ulica Norwida", "2024-09"))
    straw, edge, haze, silver, ink = "#dccfa8", "#7f8486", "#8d83a8", "#b9bbbe", "#26242c"
    F, R, L, B = wall(7.3), side(7.3, 6.2), left(6.2), ((7.3, 6.2), (0, 6.2))
    b = [slab(0, 7.3, 0, 6.2, 0, 2.95, straw), across(0, 7.3, [(0, 2.9), (6.2, 2.9), (6.2, 3.2), (0, 3.02)], straw), sheet(-.12, 7.45, -.18, 6.35, 3.02, 3.2, edge, over=0, thick=.12)]
    b += [on(F, 3.5, 6.7, 2.2, 2.55, "#8b95a0", out=.05), face(F, [(1.75, 2.95), (2.0, 1.75), (2.3, 1.7), (2.55, 2.95)], "#b09c7c", out=.012), on(F, 0, 7.3, 0, .22, "#a8a08e", out=.015)]
    b += [face(F, [(1.2, .3), (6.4, .35), (6.75, 1.2), (6.2, 1.95), (1.5, 2.05), (1.15, 1.3)], haze, out=.022)]
    for a, z, y0, y1, k in ((1.45, 2.3, .55, 1.8, .1), (2.35, 3.0, .5, 1.75, -.08), (3.05, 3.75, .45, 1.85, .1), (3.8, 4.75, .5, 1.7, -.1), (4.85, 6.0, .55, 1.8, .16)):   # painted letters that spell nothing
        b += [face(F, [(a, y0), (z, y0 + .06), (z + k, y1), (a + k, y1 - .08)], ink, out=.034), face(F, [(a + .1, y0 + .12), (z - .1, y0 + .16), (z + k - .1, y1 - .12), (a + k + .1, y1 - .2)], silver, out=.046), on(F, (a + z) / 2 - .12, (a + z) / 2 + .1, (y0 + y1) / 2 - .1, (y0 + y1) / 2 + .14, ink, out=.058)]
    b += [on(F, .4, 1.0, .5, .9, "#5c4a86", out=.02), face(F, [(5.95, .5), (6.3, .85), (5.7, .95)], ink, out=.05)] + [on(L, 3.45, 4.7, .05, 1.95, "#c9cac4", out=.05), on(L, 2.9, 6.1, 2.2, 2.5, "#9aa0a2", out=.07), on(L, .1, .75, 2.28, 2.48, "#4a4c4a", out=.03), on(L, 1.25, 1.9, 2.28, 2.48, "#4a4c4a", out=.03), on(R, 2.6, 3.6, .05, 2.05, "#6a6f72", out=.05)]
    b += [on(B, 1.45, 2.55, .05, 1.95, "#a4a7a6", out=.05), on(B, .75, 3.4, 2.02, 2.42, "#a9adae", out=.08), on(B, 1.85, 2.1, 1.35, 1.7, "#d9b93a", out=.065), face(B, [(3.95, 0), (3.99, 0), (4.12, 1.5), (3.98, 2.9), (3.94, 2.9), (4.06, 1.5)], "#a89c7c", out=.012)] + pipes([(-.06, 6.1)], 2.9, "#8f9698")
    sep("245272654", "Budyneczek z malowidłem na ścianie, ul. Norwida", "a small hut of the estate between the blocks, straw-coloured plaster under a single slope of roofing, a patch where the plaster has fallen, a grey plate, and across the whole front a silver and violet spray painting, drawn here as shapes without words. Grey service doors under louvred strips stand in the back and at the left side, two small vents beside the latter.",
        [22.9742274, 53.8380595], 7.3, 6.2, colors(straw, edge, "#6a6f72", "#a8a08e"), .05, b, cap=[2, 5, 2, 4], low=[(-1, 8.3, -1, 7.2, 0)], seen="all four sides")


def partyzantow(street):
    """The end of a boarded house and the shop beside the restaurant."""
    sep = houses(street("ulica Partyzantów", "2024-08"))
    wine, brown, ochre, white, brick = "#693d39", "#5f4844", "#c79c72", "#f1efe8", "#8a4a40"
    F, L, D = wall(5.5), left(13.3), wall(4.35, 0, .5)
    b = [slab(.25, 5.5, 0, 13.3, 0, 3.4, wine, pattern="timber"), across(0, .28, [(0, 0), (13.3, 0), (13.3, 6.6), (11.8, 8.3), (4.5, 8.2), (0, 3.55)], ochre), wedge(.05, 5.5, 4.2, 11.8, 3.3, 8.45, 5.6, wine, axis="t", pattern="timber"), wedge(.05, 5.5, 11.7, 13.28, 3.3, 6.5, 5.5, wine, axis="t", pattern="timber"), across(.1, 5.5, [(0, 3.3), (4.3, 3.3), (4.3, 7.4), (0, 3.6)], wine)]
    b += [on(L, 0, 13.3, 0, .35, "#8a7264", out=.03), pitch(-.2, 8.62, 5.6, 5.62, 4.3, 11.95, brown, .14), pitch(-.2, 6.62, 5.6, 5.55, 11.9, 13.5, brown, .1), *(sheet(a, z, d, 4.5, 3.25 + 1.04 * (d + .45), 8.4, brown, over=0, thick=.13) for a, z, d in ((-.2, .5, -.45), (.5, 4.85, 2.4), (4.85, 5.6, -.45)))] + seams(.5, 4.85, 2.4, 4.5, 6.17, 8.35, "#4c3936", .55)
    b += [slab(.5, 4.85, -.02, 3.2, 3.2, 5.25, wine, pattern="timber"), tent([(.1, -.45), (5.25, -.45), (5.25, 3.6), (.1, 3.6)], [(2.65, .9), (2.65, 3.6)], 5.2, 7.1, brown), slab(.1, 5.25, -.5, -.42, 5.1, 5.24, "#4a3532")] + [on(F, 4.72, 4.86, .3, 5.2, "#4a3532", out=.05), on(F, 0, .14, .3, 3.4, "#4a3532", out=.05)]
    b += lit(F, [(2.73, 1.55, 3.6, 4.95, 2), (2.73, 1.6, .85, 2.25, 2)], white, case="#4a3532", wide=.12) + foot((F,), .35, brick, .04) + pipes([(.35, -.1)], 5.1, "#3a2b29")
    b += lane((.4, -3.4), (5.6, -3.4), "iron", "#4a3634", brick, (brick, .45), 1.3, 2.6, "#9a5a4c", wide=.36) + gate((-4.2, -3.5), (.2, -3.4), 1.45, "#4e3a37", fill="iron", n=22) + gate((-6.0, -3.5), (-4.5, -3.5), 1.4, "#4e3a37", fill="iron", n=8) + [slab(-4.6, -4.2, -3.7, -3.3, 0, 1.55, brick, pattern="brick")] + [q for t in (1.4, 2.8, 4.2) for q in clump(t, -2.3, 1.3, .9, "#5d7a40", "#6a8a48")]
    sep("439600706", "Lewy koniec drewnianego domu, ul. Partyzantów 20", "the left end of a long wine-brown boarded house: a full-height dormer under a small hipped roof of seamed brown sheet, white windows between dark boards, and at the side a tall blind wall of ochre plaster that climbs with the roof and runs on almost level towards the yard. The rear is guessed.",
        [22.9924851, 53.8471959], 5.5, 13.3, colors(wine, brown, white, brick), .05, b, cap=[2, 4, 5, 12], low=[(-1, 6.5, -1, 14.3, 0)], seen="the front and the left side")
    # 40B, the shop
    sep = houses(street("ulica Partyzantów", "2024-09"))
    pale, rust, sheet_, timber, white = "#d3d3d6", "#a4604c", "#7d5a55", "#4e342e", "#f0f0ee"
    F, E, L = wall(4.0, 0, 2.6), wall(2.7, 1.0, -.1), ((0, 6.1), (0, 1.0))
    b = [slab(2.6, 6.6, 0, 11.7, 0, 5.75, pale), across(2.6, 6.6, [(0, 5.7), (11.7, 5.7), (11.7, 7.0), (5.2, 7.2), (0, 5.85)], pale), sheet(2.45, 6.65, -.2, 5.2, 5.85, 7.25, sheet_, over=0), sheet(2.45, 6.65, 5.2, 11.8, 7.25, 7.05, sheet_, over=0), prism([(0, 1.0), (2.62, 1.0), (2.62, 9.4), (0, 6.1)], 0, 3.0, rust, pattern="brick")]
    b += [tent([(-.45, .55), (2.62, .55), (2.62, 10.2), (-.45, 6.6)], [(2.6, 2.5), (2.6, 9.6)], 2.95, 6.7, sheet_), slab(-1.2, 2.55, -.35, 1.0, 2.72, 2.82, "#b9b4ae")] + [on(((-.3, .75), (2.6, .75)), 0, 2.9, 3.55, 3.6, "#4a3a38", out=.2, near=.16)] + stack(5.0, 4.0, 6.6, 7.9, "#a8745c", .95, .5, cap="#6a4a40", pattern="brick")
    b += [on(F, 0, 4.0, 0, .95, rust, out=.03), on(F, 0, 4.0, 2.62, 3.0, white, out=.05), on(F, .38, 3.62, .1, 2.6, white, out=.05)] + lit(F, [(1.95, 2.95, 1.08, 2.5, 2)], white, out=.07, glass="#5a6468") + lit(F, [(1.95, 2.35, 3.75, 5.2, 3)], white, glass="#8f9fb0") + [slab(2.5, 6.7, -.75, 0, 2.98, 3.14, "#3f2f2b")] + [on(((2.55, -.7), (6.65, -.7)), 0, 4.1, y, y + .2, timber, out=.03, near=-.03) for y in (3.3, 3.62, 3.94)] + [on(((2.55, -.7), (6.65, -.7)), s, s + .08, 3.1, 4.15, timber, out=-.03, near=-.09) for s in (.05, 1.3, 2.7, 3.95)] + [slab(a, a + .05, -.7, 0, y, y + .2, timber) for a in (2.55, 6.6) for y in (3.3, 3.62, 3.94)]
    b += leaf(E, 1.85, 1.0, .5, 2.6, "#3a2a28", "#4a3632", ((.2, .8, .55, .92),)) + steps(1.1, 2.55, -.55, 1.0, .5, 3, "#7d7672") + grid(((.95, -.5), (.95, 1.0)), 0, 1.5, .1, 1.1, "iron", "#3f3431") + pipes([(6.55, -.06)], 5.6, "#3f3431") + lit(L, [(2.4, .9, 1.2, 2.2, 1)], white)
    b += [slab(-.7, 7.0, -4.4, 0, 0, .03, "#8f7f7a")] + lane((-6.0, -3.2), (-2.2, -3.0), "iron", "#4a3431", rust, None, 1.35, 1.9, "#7a4a3e") + [q for k in range(8) for q in cypress(-1.35 - .12 * k, 1.9 + 1.05 * k, 1.15, 3.7 + .2 * (k % 3))] + joints(((2.6, 2.6), (2.6, 0)), 0, 2.6, [3.1 + .3 * k for k in range(9)], "#b5b5ba", .015)
    sep("439575964", "Sklep z balkonem z desek, ul. Partyzantów 40B", "a narrow shop built on to the house with the restaurant: a broad display window between white boards on a rust-red foot, a balcony with three dark boards before a three-part window, and on the left a brick entrance under a steep slope of seamed brown sheet with a corrugated awning. A row of tall thujas hides the foot of the left side. The signs and the painted fish are left out; the rear is guessed.",
        [22.9970208, 53.8464529], 6.6, 11.7, colors(pale, sheet_, white, rust, chimney="#a8745c"), .05, b, cap=[3, 6, 2, 9], low=[(-1, 7.6, -1, 12.7, 0)], seen="the front and the left side")


def wiejska(street):
    """The old barn at Wiejska with the yard behind it, and the corner shop."""
    sep = houses(street("ulica Wiejska", "2024-08"))
    grey, dark, pale, moss, rust = "#6b6660", "#55504b", "#827c74", "#625f55", "#7a4638"
    F, L, R = wall(4.6), left(10.9), side(4.6, 10.9)
    b = [slab(0, 4.6, 0, 10.9, .1, 1.95, grey, pattern="timber"), body([(0, 1.95), (4.6, 1.95), (4.6, 2.35), (2.3, 4.6), (0, 2.35)], 0, 10.9, dark, pattern="timber_upright"), slab(.02, 4.58, .02, 10.88, 0, .12, "#8a857c")]
    b += [pitch(-.85, 1.55, 2.3, 4.6, -.3, 11.2, moss, .2), pitch(2.3, 4.6, 5.45, 1.55, -.3, 11.2, "#5c5955", .2), *(lying(a, 4.6 - .968 * (a - 2.3), z, 4.6 - .968 * (z - 2.3), d0, d1, c, .2, .02) for a, z, d0, d1, c in ((3.1, 4.0, 5.6, 7.9, "#bdbab4"), (3.9, 4.9, 6.6, 8.6, "#cfccc6"), (2.5, 3.3, .6, 2.6, "#6b6863"), (3.6, 4.7, 1.4, 3.4, "#4d4a47"), (2.6, 3.5, 3.4, 5.3, "#4a4744"), (4.2, 5.3, 3.6, 5.6, "#6f6c67"), (2.7, 3.7, 8.6, 10.6, "#6b6863"), (4.3, 5.3, 9.0, 10.8, "#4d4a47"))), pitch(-.8, 1.72, 2.3, 4.72, -.36, -.29, "#4a463f", .1), pitch(2.3, 4.72, 5.4, 1.72, -.36, -.29, "#4a463f", .1)]
    b += [face(F, [(.02, 2.02), (4.58, 2.02), (4.58, 2.36), (2.3, 4.55), (.02, 2.36)], dark, out=.04, pattern="timber_upright"), on(F, 0, 4.6, 1.93, 2.02, "#3f3b37", out=.07)] + joints(F, .02, 4.58, [.32 + .27 * k for k in range(6)], "#3a3734", .012, .04)
    b += [on(F, a, z, y0, y1, c, out=.03, pattern="timber") for a, z, y0, y1, c in ((.55, 1.85, .45, 1.5, "#7a746b"), (1.95, 3.1, .3, 1.5, pale), (3.2, 4.45, .5, 1.5, "#746e66"))] + [on(F, .1, .5, .3, 1.55, "#8a847a", out=.045, pattern="timber_upright"), on(F, .5, .62, 1.05, 1.5, "#1f1d1b", out=.05)] + [slab(-.62, .02, .1, 10.6, 0, 1.75, "#5f5a53", pattern="timber_upright"), on(((-.62, 10.6), (-.62, .1)), 5.4, 6.7, .55, 1.25, "#24211f", out=.02)] + [on(((-.62, 10.6), (-.62, .1)), 5.4 + .26 * k, 5.46 + .26 * k, .5, 1.3, "#6a645c", out=.035) for k in range(6)]
    b += [q for q in lane((-7.2, -4.4), (-1.6, -4.3), "none", rust, None, (rust, .28), 1.25, 2.8)] + net((-7.2, -4.4), (-1.6, -4.3), rust, high=1.25, gap=2.8) + [q for t, w, h in ((-10.0, 2.6, 1.7), (-7.2, 1.7, 1.3), (-1.4, 2.4, 1.4), (.6, 2.4, 1.35), (2.6, 2.5, 1.5), (4.8, 2.5, 1.6), (7.0, 2.8, 2.3)) for q in clump(t, -3.7, w, h, "#5f8a3a", "#74a048")] + tree(-1.9, 6.5, 3.6, 1.4, 8.2, ("#5d8240", "#6b924a", "#4f7436"))
    sep("1106005728", "Stara stodoła z bali, ul. Wiejska", "a barn of silver-grey logs left standing on a town plot: its gable of upright boards on level logs, patched with three wide panels of boards, a steep mossy roof reaching low on both sides with a boarded lean-to under the left eave, the right slope a patchwork of tarred felt with pale tears. Before it a rusty fence under a wall of creeper.",
        [22.9677275, 53.8475136], 4.6, 10.9, colors(grey, moss, "#8a847a", "#8a857c"), .05, b, cap=[1, 3, 2, 8], low=[(-1, 5.6, -1, 11.9, 0)], seen="the gable, the left side and the right slope of the roof")
    silicate, red, render, brown, tin = "#c9c8c2", "#a9694f", "#a9a69e", "#8a6358", "#7f909c"
    F, C, Q = wall(5.1, 0, 11.8), ((11.8, 15.7), (11.8, 0)), wall(4.1, 9.2, 16.9)
    b = [slab(11.8, 16.9, 0, 15.6, 0, 4.0, silicate), slab(16.8, 21.0, 9.2, 15.4, 0, 3.0, silicate), body([(11.8, 3.95), (16.9, 3.95), (16.9, 5.2), (16.6, 5.25), (11.8, 4.1)], 0, 15.6, render), face(Q, [(0, 2.95), (4.1, 2.95), (4.1, 3.05), (0, 4.3)], render, out=0, near=-6.2)]
    b += [pitch(11.35, 4.0, 16.7, 5.3, -.3, 15.9, brown, .13), pitch(16.7, 5.3, 21.4, 2.95, 9.0, 15.7, brown, .13), pitch(16.7, 5.3, 17.25, 5.05, -.3, 9.0, brown, .13)]
    b += [on(q, 0, n, .28 + .5 * k, .46 + .5 * k, red, out=.02, pattern="brick") for q, n in ((F, 5.1), (C, 15.7)) for k in range(7)] + [on(F, 0, 5.1, 3.62, 4.05, render, out=.025)]
    b += [slab(4.9, 11.8, 0, 5.3, 0, 2.3, silicate), body([(4.9, 2.2), (11.8, 2.2), (11.8, 3.5), (4.9, 2.4)], 0, 5.3, silicate), pitch(4.7, 2.38, 11.8, 3.55, -.2, 5.5, tin, .1)] + lit(wall(6.9, 0, 4.9), [(2.0, .9, 1.2, 1.9, 2)], "#6a5a4c") + [on(((21.0, 9.2), (21.0, 15.4)), 1.6, 4.2, .05, 2.4, "#5a4a42", out=.05, pattern="timber_upright")] + [on(((0, -.2), (4.6, -.2)), 0, 4.6, 0, 1.9, "#6a675f", out=.04, near=-.04, pattern="timber")]
    b += clump(13.4, -1.3, 3.0, 2.3, "#5a7a3a", "#6a8a44")
    sep("439610524", "Oficyna w czerwone pasy, ul. Wiejska", "a yard building behind the old barn, laid in white silicate brick with level courses of red brick, grey render under a single brown slope that climbs to the right; a lower store of the same brick under blue-grey sheet leans on its left side. The yard side and the lower wing are guessed.",
        [22.9680054, 53.8475375], 21.0, 15.7, colors(silicate, brown, "#6a5a4c", "#a9a69e"), .05, b, cap=[13, 16, 2, 9], low=[(-1, 22, -1, 16.7, 0)], seen="the front beside the barn")
    # the corner shop
    sep = houses(street("ulica Wiejska", "2024-09"))
    butter, tin, steel, white, choc = "#e0c081", "#98a2aa", "#6d7880", "#eef0f0", "#6e4636"
    A, B, G = ((0, 2.7), (3.5, 0)), ((3.5, 0), (8.35, 1.25)), wall(2.8, 1.7, 8.4)
    la, lb = 4.42, 5.01
    b = [prism([(0, 2.7), (3.5, 0), (8.35, 1.25), (8.2, 7.1), (0, 7.1)], 0, 4.05, butter), tent([(-.75, 2.55), (3.55, -.75), (9.05, .75), (8.9, 7.3), (-.75, 7.3)], [(3.95, 4.7), (3.95, 7.2)], 3.95, 7.75, tin)]
    b += [on(((-.75, 2.55), (3.55, -.75)), 0, 5.4, 3.82, 4.0, steel, out=.04), on(((3.55, -.75), (9.05, .75)), 0, 5.7, 3.82, 4.0, steel, out=.04)]
    for q, s in ((A, 2.2), (B, 2.35)):                                               # one steep dormer on either face
        b += [face(q, [(s - .72, 3.9), (s + .72, 3.9), (s + .72, 5.75), (s, 6.55), (s - .72, 5.75)], steel, out=0, near=-2.6), pent(q, s - 1.08, 5.42, s, 6.62, -2.9, .22, tin, .12), pent(q, s, 6.62, s + 1.08, 5.42, -2.9, .22, tin, .12)] + lit(q, [(s, 1.0, 4.45, 5.7, 1)], white, out=.05, glass="#7c8a98")
    b += [on(q, a, z, y, y + .07, choc, out=o) for q, a, z in ((A, .3, 1.3), (A, 3.1, 4.3), (B, .4, 1.5), (B, 3.2, 4.8)) for y, o in ((4.55, -.05),)]
    b += lit(A, [(1.05, .72, .75, 2.1, 1), (3.35, .78, .75, 2.1, 1)], white, glass="#8fa0a0") + leaf(A, 2.2, 1.45, .06, 2.15, white, white, ((.06, .46, .3, .95), (.54, .94, .3, .95))) + [on(A, .6, 3.85, 2.12, 2.24, white, out=.05), on(A, .6, 1.45, .6, .7, "#a5694a", out=.09), on(A, 2.95, 3.8, .6, .7, "#a5694a", out=.09)] + [on(B, 3.4, 4.3, 2.65, 3.35, "#e8eaea", out=.32), on(B, 3.5, 4.0, 2.72, 3.25, "#8a8f92", out=.335), on(B, 1.55, 2.2, .05, 1.1, "#3f4140", out=.75, near=.15)]
    b += pipes([(3.5, -.12), (8.35, 1.15), (-.05, 2.6)], 3.9, "#5f6a72") + foot((A, B), .18, "#c4a56c", .025)
    b += [slab(8.35, 11.2, 1.75, 7.1, 0, 2.5, "#d8c4a0"), sheet(8.3, 11.4, 1.5, 7.2, 2.5, 2.95, tin, over=0, thick=.1)] + gate_panel(G, .15, 2.55, 2.2, "#eceeee", "#c9cccc") + [slab(-1.5, 9.4, -3.2, 2.6, 0, .03, "#a8a29a"), on(((8.35, 1.25), (8.2, 7.1)), 0, 5.8, 2.9, 3.95, "#e6e7e5", out=.03), on(((0, 7.1), (0, 2.7)), 2.6, 3.0, 2.75, 3.05, "#7a7d7c", out=.12), slab(-1.0, .0, 5.0, 5.45, .38, .46, "#4a3a32"), slab(-1.0, -.9, 5.0, 5.45, 0, .4, "#4a3a32"), slab(-.15, -.05, 5.0, 5.45, 0, .4, "#4a3a32")]
    b += pickets((-1.0, -5.6), (9.0, -5.0), "#8a4a48", 1.1) + cypress(4.9, -4.2, .9, 1.7) + cypress(-.6, -4.6, .5, .9)
    sep("440237391", "Sklep pod szpiczastym dachem, ul. Wiejska", "a butter-yellow corner shop whose two faces turn from one street to the other under one pointed roof of ribbed sheet; on either face a steep dormer clad in grey sheet, a white glazed double door between two windows, an air conditioner, and on the right a low garage with a white panel door below a wall left white. What stands behind belongs to the next house.",
        [22.9696550, 53.8502702], 11.3, 7.1, colors(butter, tin, white, "#c4a56c"), .05, b, cap=[3, 6, 3, 6], low=[(-1, 12.3, -1, 8.1, 0)], seen="both faces, the left side and the top of the right one")


def kopernika(street):
    """A workshop at Kopernika, a house at Łopianowa and a garage at Bociania."""
    sep = houses(street("ulica Kopernika", "2012-07"))
    sand, white, rust, grime = "#cdb298", "#e6e2da", "#6d4038", "#8f7f70"
    F, L, R = wall(12.7), left(9.5), side(12.7, 12.7)
    b = [slab(0, 12.7, 0, 9.5, 0, 4.75, sand), slab(6.6, 12.7, 9.4, 12.7, 0, 4.4, sand), body([(0, 4.7), (12.7, 4.7), (12.7, 4.8), (6.4, 5.6), (0, 4.9)], 0, 9.5, sand), pitch(-.35, 4.88, 6.4, 5.66, -.35, 9.7, white, .13), pitch(6.4, 5.66, 13.05, 4.78, -.35, 9.7, white, .13), sheet(6.4, 12.9, 9.7, 12.9, 4.9, 4.4, white, over=0)]
    b += [pitch(-.4, 4.74, 6.4, 5.52, -.42, -.36, "#c9c4ba", .16), pitch(6.4, 5.52, 13.1, 4.64, -.42, -.36, "#c9c4ba", .16)] + pipes([(-.1, -.1), (12.8, -.1)], 4.7, "#6a4a3c", .14)
    b += lit(F, [(3.4, 1.9, 1.75, 2.75, 2)], rust, glass="#4a4744") + lit(F, [(8.75, 1.15, 1.9, 2.75, 2)], "#9a948a", glass="#6a6e6c") + [on(F, 2.35, 4.45, .05, 1.65, rust, out=.05, pattern="timber_upright"), sheet(2.0, 4.9, -.9, 0, 2.75, 3.0, "#8f8a80", over=0, thick=.06)] + foot((F, L), .35, "#a08a76", .025)
    b += logs(6.7, 7.9, -1.0, 1.9, 8) + [q for d_ in (4.6, 5.3) for q in clump(-.35, d_, .9, 3.6, "#4f7a34", "#5d8a40")]
    b += [on(R, 5.05, 6.2, 2.2, 3.6, rust, out=.06, pattern="timber_upright"), on(R, 5.6, 5.64, 2.2, 3.6, "#4f2c26", out=.075)] + lit(R, [(7.15, .75, 2.95, 3.7, 1), (4.0, .75, 1.2, 1.7, 1)], "#5a3a34") + [on(R, 5.1, 6.3, .05, 1.85, rust, out=.05, pattern="timber_upright")] + leaf(R, 8.75, .85, .05, 2.05, rust, "#d5cfc4") + leaf(R, 11.0, 2.1, .05, 2.75, rust, "#54302a", ((.08, .2, .72, .92), (.28, .44, .72, .92), (.56, .72, .72, .92), (.8, .92, .72, .92))) + [sheet(12.7, 13.9, 5.6, 7.9, 1.98, 1.98, "#8a7f74", over=0, thick=.06)] + pipes([(12.85, -.02)], 4.6, "#6a4a3c", .14)
    b += [q for d_, w, h, y in ((7.2, 1.6, 1.7, .9), (8.0, 1.3, 1.2, 1.9), (9.6, 1.2, .9, 2.8), (11.6, 1.6, 1.0, 2.8), (12.8, 1.4, 2.6, .4)) for q in clump(13.0, d_, w, h, "#4f8a30", "#5f9a3a", y)]
    foil = "#a9c4b8"
    b += [across(9.0, 17.0, [(-4.8, 0), (-2.4, 0), (-2.4, 1.1), (-2.85, 1.75), (-3.6, 2.0), (-4.35, 1.75), (-4.8, 1.1)], foil)] + [on(((8.95, -4.86), (17.05, -4.86)), 1.6 * k, 1.6 * k + .05, 0, 1.15, "#7f9a90", out=.01) for k in range(6)]
    b += [on(((3.0, -5.6), (17.5, -5.3)), .16 * k, .16 * k + .12, .1, 1.15, "#8a5a4a", out=.02, near=-.01) for k in range(12, 90)] + [on(((3.0, -5.6), (17.5, -5.3)), 1.9, 14.4, y, y + .08, "#7a3f34", out=-.02, near=-.06) for y in (.2, .95)] + [on(((-7.5, -5.85), (.2, -5.75)), 0, 7.7, 0, .3, "#a8a298", out=.08, near=-.08)] + net((-7.5, -5.85), (.2, -5.75), "#9a4a3c", high=1.2, gap=2.4, base=("#a8a298", .3))
    b += tree(6.0, -1.8, 2.8, 1.3, 5.4, ("#8a9a4a", "#9aa856", "#7a8a40")) + clump(1.0, -1.7, 2.6, 2.1, "#5d8a3c", "#6d9a48")
    sep("439610183", "Warsztat pod białym dachem, ul. Kopernika", "a long low workshop in the depth of a plot, sand-coloured plaster with hardly any opening under a flat white gable; a dark red door and window under a tin awning behind the pear tree, split logs stacked at the wall, a greenhouse of green foil and an old rust-brown fence before it. Along the right side dark red shutters, a narrow door and a tall double gate stand among vines; the left side is blank.",
        [22.9674754, 53.8481280], 12.7, 12.7, colors(sand, white, "#9a948a", "#a08a76"), .05, b, cap=[2, 10, 2, 8], low=[(-1, 13.7, -1, 13.7, 0)], seen="the front and the right side")
    # Łopianowa 53
    sep = houses(street("ulica Łopianowa", "2012-07"))
    cream, maroon, stone, white, yellow = "#d5bca8", "#7e3a3a", "#5a544f", "#eceae4", "#c4a860"
    F, R, L = wall(8.5), side(8.55, 15.1), left(15.1)
    b = [slab(0, 8.55, 0, 15.1, 0, 3.15, cream)] + hips(0, 8.6, 0, 15.1, 3.85, 7.9, maroon, over=.75) + [slab(-.6, 9.15, -.6, 15.7, 3.0, 3.08, "#e3d9cc")]
    b += rubble(F, 0, 8.5, 0, .62, "#8a8378", ("#5a544f", "#6b645d", "#4c4844"), .5) + [on(F, 0, 8.5, .62, .7, "#b89f8c", out=.05)] + lit(F, [(4.35, 1.35, 1.35, 2.75, 2)], white, sill="#7a3a34") + lit(F, [(6.0, .7, .12, .5, 1)], white)
    b += gablet(3.15, 5.35, .55, 4.2, 3.6, 5.75, 6.8, cream, maroon, over=.35, out=.45) + lit(wall(2.2, .55, 3.15), [(1.15, 1.0, 4.45, 5.65, 2)], white) + flank(((7.95, 0), (7.95, 15.1)), 6.2, 8.8, 3.0, 3.6, 5.1, 6.35, cream, maroon, over=.4, out=.35) + arched(((7.95, 6.2), (7.95, 8.8)), 1.3, 1.7, 4.2, 5.2, white, across=2, rise=.8)
    b += [q for t, d, h in ((4.9, 4.4, 8.9), (4.9, 7.4, 8.6)) for q in stack(t, d, 6.6, h, yellow, .8, .55, cap="#4a4440", pattern="brick")] + pipes([(.0, -.1), (8.62, -.1)], 3.0, "#e0dcd4") + lit(R, [(1.6, 1.25, 1.35, 2.6, 2), (4.0, .75, 1.35, 2.6, 1), (9.4, .8, 1.2, 2.6, 1), (12.0, 1.1, 1.2, 2.6, 2)], white) + [on(R, 5.0, 8.3, .55, 2.75, "#8f7a6c", out=.03)] + leaf(R, 6.0, .95, .6, 2.6, white, white, ((.2, .8, .4, .95),)) + lit(R, [(7.4, 1.1, 1.0, 2.55, 2)], white) + [slab(8.5, 10.2, 4.7, 8.5, 0, .5, "#9a8a80"), sheet(8.4, 10.35, 4.5, 8.7, 2.95, 2.95, maroon, over=0, thick=.12)] + [slab(9.85, 10.1, d_, d_ + .25, .5, 2.95, "#e6dccf") for d_ in (4.85, 8.1)] + [slab(10.0, 10.05, 6.4, 6.45, .5, 2.6, "#8a8a88"), dict(rect_m=[9.75, 10.3, 6.15, 6.7], from_m=1.0, to_m=2.6, shape="cone", color="#a8344a")] + lit(L, [(5.0, 1.3, 1.35, 2.75, 2), (10.0, 1.3, 1.35, 2.75, 2)], white)
    b += [pitch(-3.6, 1.95, 0, 2.6, 2.6, 8.0, "#9a4840", .1)] + [slab(t, t + .14, d, d + .14, 0, y, "#4e3a34") for t, y in ((-3.4, 1.95), (-.3, 2.5)) for d in (2.8, 7.6)] + trellis(((-3.4, 7.6), (0, 7.6)), 0, 3.3, .1, 1.7, .35, "#4e3a34")
    b += spruce(-6.0, 6.0, 3.0, 7.0, "#3f5a48") + [on(((-4.0, -5.6), (1.0, -5.5)), 0, 5.0, y, y + .1, "#8a7f74", out=.03, near=-.03) for y in (.1, 1.2)] + trellis(((-4.0, -5.6), (1.0, -5.5)), 0, 5.0, .15, 1.2, .24, "#8a7f74", .1) + trellis(((1.2, -5.5), (3.6, -5.4)), 0, 2.4, .1, 1.5, .4, "#4a3a34") + clump(7.4, -4.6, 2.2, 1.9, "#5d8a3c", "#6d9a48") + clump(9.6, -4.2, 2.4, 2.8, "#5d8a3c", "#74a050")
    sep("377719054", "Dom z małą facjatką pod bordową dachówką, ul. Łopianowa 53", "a cream house on a foot of broken stone under a hipped roof of maroon tiles: one steep gabled dormer over the single window of the front, another with a round-headed window at the right side above a porch on two pale pillars, two chimneys of yellow brick, a car shelter on the left and a slanted lattice of old boards for a fence.",
        [22.9656000, 53.8457117], 9.4, 15.1, colors(cream, maroon, white, stone, chimney=yellow), .05, b, cap=[2, 7, 2, 12], low=[(-1, 10.4, -1, 16.1, 0)], seen="the front, the right side and the slope behind it")
    # Bociania
    sep = houses(street("ulica Bociania", "2019-06"))
    block, joint, wine, tin, rust = "#9d988d", "#847f75", "#6b2e34", "#a8b0b8", "#8a4a48"
    F, S, B = wall(8.6, 0, 4.4), wall(4.4, 4.8), side(13.0, 9.3)
    b = [slab(4.4, 13.0, 0, 9.3, 0, 2.75, block), slab(0, 4.45, 4.8, 9.3, 0, 2.55, "#c4beb2")] + saddle(4.4, 13.0, 0, 5.4, 9.3, 2.95, 3.85, 3.2, 2.7, block, rust, .35, (.35, .35)) + seams(4.05, 13.35, -.35, 5.4, 2.86, 3.8, "#9a5f5c", .55) + [sheet(9.6, 13.3, .6, 5.4, 3.12, 3.92, tin, over=0, thick=.09), slab(-.25, 4.4, 4.5, 9.5, 2.55, 2.75, "#4a4644")]
    b += blockwork(F, .02, 8.58, 0, 2.75, joint, .28, .62) + blockwork(S, .02, 4.38, .3, 2.55, "#a59f94", .16, .4) + [on(F, 0, 8.6, 2.45, 2.62, "#5a4a42", out=.12)]
    b += [on(F, a, z, .06, 2.15, wine, out=.05, pattern="timber_upright") for a, z in ((1.0, 1.95), (3.68, 5.72), (6.78, 7.72))] + [on(F, 4.68, 4.72, .06, 2.15, "#3f1c20", out=.065), on(F, 6.1, 6.3, 2.2, 2.45, "#2f2b2a", out=.03), on(F, 7.95, 8.2, 1.3, 1.55, "#5a3a38", out=.05)] + pipes([(4.3, -.1)], 2.7, wine, .12) + [on(F, 0, 8.6, 0, .08, "#b0aaa0", out=.35)]
    b += lit(S, [(2.2, .9, 1.2, 1.9, 2)], "#7a746a") + [slab(1.8, 1.86, -3.0, -2.94, 0, 1.9, "#4a5250"), slab(4.4, 4.46, -1.8, -1.74, 0, 1.9, "#4a5250"), on(((1.83, -2.97), (4.43, -1.77)), 0, 2.86, 1.84, 1.9, "#4a5250", out=.03, near=-.03)] + clump(1.6, 3.6, 2.4, 1.5, "#6a6a3a", "#8a4a40") + clump(13.8, 1.6, 1.4, 2.0, "#6d9a48", "#5d8a3c")
    b += pickets((13.9, -6.4), (13.3, .8), "#6a4438", 1.1)
    sep("439610155", "Garaż z bordowymi wrotami, ul. Bociania", "a row of stores built of bare grey blocks with three wine-red plank doors under a roof patched from rusty and bright sheet, a lower annexe of pale brick with a tarred lid set back on the left, a clothes line on the grass before it. The rear is guessed.",
        [22.9662294, 53.8474803], 13.0, 9.3, colors(block, rust, "#7a746a", "#b0aaa0"), .05, b, cap=[6, 11, 2, 8], low=[(-1, 14, -1, 10.3, 0)], seen="the front")


DATES.update({
    "439564804": (2000, 2012, "arcaded porch before a tall house of pale brick"),
    "1126997540": (2017, 2023, "new house under graphite sheet tiles; one picture of 2012 still shows an empty plot"),
    "247158815": (1920, 1950, "old timber house, its roof patched from two kinds of sheet"),
    "247407878": (1972, 1985, "cube house of two storeys, lately painted white and green"),
    "439594891": (1970, 1985, "half of a tall pair with a balcony over a raised terrace"),
    "439594658": (1920, 1955, "small boarded house with an entrance bay"),
    "440237413": (1935, 1965, "timber house with a plastered wing built across it"),
    "1085382226": (1985, 2005, "low office of a works, painted green over a brick foot"),
    "440049852": (1975, 1995, "row of garages and stores in the depth of two plots"),
})


def arcade(line, s0, s1, top, places, color, spring, near=-.3, n=10):
    """A wall opened by round arches, each given as (middle, width, height of the crown), standing on the piers between them."""
    b, s = [], s0
    for c, w, crown in places:
        b.append(on(line, s, c - w / 2, 0, top, color, out=0, near=near))
        rise = crown - spring
        for k in range(n):
            u, v = (c - w / 2 + w * j / n for j in (k, k + 1))
            y = [spring + rise * max(0.0, 1 - ((q - c) / (w / 2)) ** 2) ** .5 for q in (u, v)]
            b.append(face(line, [(u, y[0]), (v, y[1]), (v, top), (u, top)], color, out=0, near=near))
        s = c + w / 2
    return b + [on(line, s, s1, 0, top, color, out=0, near=near)]


def storczykowa(street):
    """The arcaded porch at the corner of Storczykowa."""
    sep = houses(street("ulica Storczykowa", "2024-08"))
    white, tile, brick, brown, red = "#e6e4e0", "#3f4a49", "#c9a98a", "#7d5038", "#a5553f"
    F, L, R, K = wall(10.2), left(4.2), side(10.2, 4.2), wall(10.2, 4.1)
    b = arcade(F, .05, 10.15, 4.0, ((2.7, 3.7, 3.75), (7.3, 3.7, 3.75)), white, 1.95) + arcade(L, 0, 4.2, 4.0, ((2.1, 2.7, 3.4),), white, 2.05) + arcade(R, 0, 4.2, 4.0, ((2.1, 2.7, 3.4),), white, 2.05)
    b += [tent([(-.6, -.6), (10.8, -.6), (10.8, 4.2), (-.6, 4.2)], [(3.6, 4.15), (6.6, 4.15)], 3.95, 5.6, tile), slab(-.55, 10.75, -.55, 4.15, 3.84, 3.95, "#5a3a30"), slab(.3, 9.9, .3, 4.1, 3.7, 3.84, "#dedbd5"), slab(.02, 10.18, -.05, 4.15, 0, .5, "#b0a89c")]
    b += [on(K, 0, 10.2, .5, 3.7, brick, out=.04, pattern="brick")] + leaf(K, 4.75, 1.1, .5, 2.7, "#4a3028", "#4a3028", ((.25, .75, .45, .95),)) + pipes([(.1, -.35), (10.1, -.35)], 3.8, "#4a3230") + steps(-1.5, .1, 1.0, 3.4, .5, 3, "#c5c0b8")
    b += [q for t, d, w, h, c in ((1.0, -2.0, 1.9, 1.7, "#7aa040"), (3.6, -2.2, 2.0, 2.2, "#46703a"), (5.2, -2.2, 1.6, 2.1, "#7a9a4a"), (7.4, -2.4, 1.9, 1.3, "#b8a078"), (10.8, -2.4, 2.6, 1.4, "#b8a078")) for q in clump(t, d, w, h, c)] + tree(9.6, -2.8, 2.4, 1.5, 3.0, ("#3f5a30", "#4c6a3a", "#5a4a30"))
    foot_ = ("#c9ab84", .42)
    b += lane((-1.3, -10.2), (9.6, -10.2), "iron", "#7f868c", None, foot_, 1.45, 5.4) + lane((9.8, -10.2), (14.4, -2.4), "iron", "#7f868c", None, foot_, 1.45, 2.9)
    b += [q for t, d in ((-1.3, -10.2), (9.7, -10.2)) for q in (slab(t - .32, t + .32, d - .32, d + .32, 0, 1.6, red, pattern="brick"), slab(t - .4, t + .4, d - .4, d + .4, 1.6, 1.72, "#8a4634"))]
    sep("439564804", "Podcienia na rogu, ul. Storczykowa", "the porch of a tall brick house at the corner: a white arcade of two wide round arches to the street and one at either end under a low hipped roof of dark tiles, a brown door in a wall of pale brick behind it; a grey iron fence on two courses of pale brick runs round the corner between red brick piers.",
        [22.9830622, 53.8354705], 10.2, 4.2, colors(white, tile, brown, "#b0a89c"), .05, b, cap=[2, 8, 1, 3], low=[(-1, 11.2, -1, 5.2, 0)], seen="the front and both ends")


def zlota(street):
    """A new house and the old timber one beside it."""
    sep = houses(street("ulica Złota", "2024-08"))
    white, slate, coal, wood, block = "#e9e8e4", "#4b5a62", "#30373b", "#7d4a2c", "#d3d2cc"
    F, L, R, B = wall(12.7), left(9.8), side(12.7, 9.8), ((12.7, 9.8), (0, 9.8))
    b = [slab(0, 12.7, 0, 9.8, 0, 3.05, white), across(0, 12.7, [(0, 3.0), (9.8, 3.0), (9.8, 3.9), (4.9, 8.35), (0, 3.9)], white), sheet(-.5, 13.5, -.85, 4.9, 3.1, 8.42, slate, over=0, thick=.15), sheet(-.5, 13.5, 4.9, 10.65, 8.42, 3.1, slate, over=0, thick=.15), slab(-.5, 13.5, -.95, -.83, 3.0, 3.2, coal), slab(-.45, 13.45, -.8, 0, 2.98, 3.04, "#8a6a50")]
    b += lit(F, [(2.35, 2.0, .95, 2.25, 2)], wood, sill="#4a4e50", glass="#3f4a4c") + lit(F, [(11.0, .8, .95, 2.25, 1)], wood, glass="#3f4a4c") + leaf(F, 7.2, 1.1, .15, 2.35, wood, "#8f5a38", ((.12, .3, .1, .92),)) + [q for t in (5.1, 7.7) for q in skylight(t, 1.55, (-.85, 3.1), (4.9, 8.42), "#93a4ae")]
    b += stack(6.7, 4.6, 7.6, 9.3, "#4a565c", .7, .6, cap="#5f6a70") + stack(.6, 2.6, 6.2, 7.3, "#2f3436", .24, .24, cap="#2f3436") + pipes([(.2, -.1), (12.6, -.1)], 3.0, coal) + foot((F, L, R, B), .2, "#b8b4aa", .02)
    b += lit(L, [(2.6, 1.8, .2, 2.3, 2), (6.6, 1.2, 1.0, 2.3, 2), ], wood) + lit(L, [(3.55, 1.0, 4.35, 6.4, 2), (6.25, 1.0, 4.35, 6.4, 2)], wood) + [q for a in (2.9, 5.6) for q in grid(((-.12, 9.8), (-.12, 0)), a, a + 1.3, 4.25, .95, "iron", coal)] + lit(R, [(3.2, 1.2, 1.0, 2.3, 2), (4.9, 1.4, 4.4, 5.8, 2)], wood) + lit(B, [(3.0, 2.0, .2, 2.3, 2), (9.0, 1.4, 1.0, 2.3, 2)], wood)
    b += [slab(t, t + .12, d, d + .12, 0, 2.5, "#8a4a30") for t in (-3.4, -.6) for d in (1.0, 4.4)] + [slab(-3.6, -.3, 1.0 + .57 * k, 1.08 + .57 * k, 2.5, 2.62, "#a05a3a") for k in range(7)]
    p0, p1 = (-3.0, -8.2), (12.0, -8.2)
    for k in range(6):                                                               # piers and wall of white split blocks, five level slats between
        t = p0[0] + 2.55 * k
        b += [slab(t, t + .5, -8.45, -7.95, 0, 1.45, block, pattern="brick"), slab(t - .04, t + .54, -8.49, -7.91, 1.45, 1.55, "#bdbcb6")]
        if k < 5:
            b += [slab(t + .5, t + 2.55, -8.38, -8.02, 0, .5, block, pattern="brick")] + [slab(t + .5, t + 2.55, -8.24, -8.18, .6 + .17 * j, .7 + .17 * j, "#c5cacc") for j in range(5)]
    b += gate((10.35, -8.2), (11.6, -8.2), 1.5, "#4a5054", fill="slats") + [slab(11.7, 12.2, -8.45, -7.95, 0, 1.45, block, pattern="brick")] + gate((12.3, -8.2), (16.2, -8.2), 1.5, "#c5cacc", fill="slats") + [q for t in (9.6, 12.9) for q in clump(t, -.9, 1.5, 1.3, "#8a9a4a", "#a0a860")]
    sep("1126997540", "Biały dom pod grafitową dachówką, ul. Złota 21", "a new white house, long to the street, under one broad slope of graphite sheet tiles with two roof windows; brown windows, a wooden pergola on the left, and a fence of white split blocks with level white slats. The door, blurred in the picture from the front, was read from further up the street; the left gable has two French windows with iron rails over the pergola. The right gable and the back are guessed.",
        [22.9729998, 53.8525899], 12.7, 9.8, colors(white, slate, wood, "#b8b4aa", chimney="#4a565c"), .05, b, cap=[2, 10, 2, 8], low=[(-1, 13.7, -1, 10.8, 0)], seen="the front and the upper part of the left gable")
    tar, zinc, rust, brick, pale, frame = "#6b3a31", "#aab3ba", "#8f5a45", "#7d4438", "#c9c6bd", "#e6e6e2"
    F, S, L, P, Q = wall(11.5), wall(5.4, 0, 11.5), left(7.6), wall(3.4, -1.35, 5.9), ((5.9, 0), (5.9, -1.35))
    k = 3.96 / 4.2                                                                   # the slope of the main roof
    b = [slab(0, 11.5, 0, 7.6, 0, 2.95, tar, pattern="timber"), slab(11.5, 16.9, .4, 7.6, 0, 2.6, pale), across(0, 11.5, [(0, 2.9), (7.6, 2.9), (7.6, 3.05), (5.3, 5.2), (2.3, 5.2), (0, 3.05)], tar, pattern="timber"), across(1.9, 11.5, [(2.3, 5.15), (5.3, 5.15), (3.8, 6.85)], tar), across(11.5, 16.85, [(.4, 2.55), (7.6, 2.55), (7.6, 2.7), (3.6, 4.8), (.4, 2.75)], pale)]
    for a, z, c in ((-.35, 7.4, zinc), (7.4, 11.7, rust)):                           # the left end is cut off by a small hip, so the upper half of the slope starts further in
        cut = a < 0
        b += [sheet(a, z, -.4, 2.3, 2.98 - .4 * k, 2.98 + 2.3 * k, c, over=0, thick=.12), sheet(a, z, 5.3, 8.0, 2.98 + 2.3 * k, 2.98 - .4 * k, c, over=0, thick=.12)]
        b += [dict(sheet(a, z, 2.3, 3.8, 2.98 + 2.3 * k, 6.98, c, over=0, thick=.12), ends_m=[[a, z, 2.98 + 2.3 * k, 3.1 + 2.3 * k], [1.9 if cut else a, z, 6.98, 7.1]]), dict(sheet(a, z, 3.8, 5.3, 6.98, 2.98 + 2.3 * k, c, over=0, thick=.12), ends_m=[[1.9 if cut else a, z, 6.98, 7.1], [a, z, 2.98 + 2.3 * k, 3.1 + 2.3 * k]])]
    b += [dict(pitch(-.4, 5.1, 1.92, 7.0, 2.25, 5.35, zinc, .12), ends_m=[[2.2, 5.4, 5.1, 5.22], [3.77, 3.83, 7.0, 7.12]]), sheet(11.7, 17.1, 0, 3.6, 2.62, 4.88, "#9a8f86", over=0, thick=.1), sheet(11.7, 17.1, 3.6, 7.9, 4.88, 2.6, "#9a8f86", over=0, thick=.1), slab(-.35, 11.7, -.48, -.38, 2.5, 2.66, "#3f2a26")]
    b += seams(-.35, 7.4, -.4, 2.3, 2.9 - .4 * k, 2.9 + 2.3 * k, "#8f999f", .3) + seams(2.0, 7.4, 2.3, 3.75, 2.9 + 2.3 * k, 6.86, "#8f999f", .3) + seams(7.4, 11.7, -.4, 3.8, 2.9 - .4 * k, 6.9, "#75483a", .6) + stack(6.8, 3.9, 6.5, 8.1, brick, .95, .6, pattern="brick") + foot((F,), .55, "#6a3a32")
    b += lit(F, [(5.15, 1.05, 1.0, 2.35, 1)], frame, glass="#c9c5b8") + [on(F, 2.2, 2.6, 2.35, 2.7, "#c9c9c4", out=.06)] + blockwork(wall(5.4, .4, 11.5), .02, 5.38, 0, 2.6, "#aaa59a", .2, .42) + lit(F, [(10.4, 1.0, .75, 2.2, 2)], "#5f5650", glass="#2f3231") + [on(((16.9, .4), (16.9, 7.6)), 2.5, 3.6, .05, 2.0, "#6a5a4c", out=.05, pattern="timber_upright")]
    b += lit(L, [(4.7, .95, 1.0, 2.35, 2), (1.25, .95, 1.0, 2.35, 2)], frame, case="#d9d9d4", wide=.06) + lit(L, [(2.6, .75, 3.6, 4.75, 2)], frame) + joints(F, 0, 5.9, [.7 + .28 * j for j in range(8)], "#4a2722", .012, .02) + joints(L, 0, 7.6, [.7 + .28 * j for j in range(8)], "#4a2722", .012, .02)
    b += [slab(5.9, 9.3, -1.35, .02, 0, 2.45, tar, pattern="timber"), across(5.9, 9.3, [(-1.35, 2.4), (0, 2.4), (0, 2.85), (-1.35, 2.45)], tar), sheet(5.6, 9.6, -1.65, .1, 2.42, 2.95, zinc, over=0, thick=.07)] + seams(5.6, 9.6, -1.65, .1, 2.33, 2.86, "#8f999f", .3) + leaf(Q, .72, .85, .15, 2.1, "#7a5f4a", frame) + lit(P, [(1.95, 1.5, 1.05, 2.15, 2)], frame, case=frame, wide=.05) + [on(P, 0, 3.4, 0, .5, "#6a3a32", out=.03)] + pipes([(9.35, -1.4), (.05, -.1)], 2.4, "#b9bdbc", .08)
    b += [q for t, w, h in ((1.6, 1.8, .8), (4.0, 1.8, 1.0), (8.4, 1.5, .9), (11.6, 2.2, 1.4), (13.8, 2.0, 1.2), (15.6, 1.8, 1.1)) for q in clump(t, -2.2, w, h, "#6f8f3c", "#c2a83a" if t > 11 else "#7f9a48")] + pickets((-5.0, -1.4), (-.3, -.9), "#7a6a5a", 1.1, .17, .11)
    sep("247158815", "Stary dom z łatanym dachem, ul. Wioślarska 20", "an old timber house of dark red-brown level boards set askew behind the parking places of Złota: its steep roof is grey corrugated sheet as far as the thick brick chimney and rusty brown beyond it, the left end cut off by a small hip; before the middle a boarded porch under a slope of sheet, its door of old planks in the left cheek, a window with a drawn blind beside it, two white windows in the gable, a lower store of white brick at the right. The back is guessed.",
        [22.9726994, 53.8524834], 16.9, 8.8, colors(tar, zinc, frame, "#6a3a32", chimney=brick), .05, b, cap=[2, 9, 2, 6], low=[(-1, 17.9, -1.4, 9.8, 0)], seen="the front and the left gable")


def letniskowa(street):
    """A cube house at Letniskowa and the half of a pair at Krótka."""
    sep = houses(street("ulica Letniskowa", "2024-08"))
    white, mint, umber, bronze, glass, rust = "#eceeec", "#97c787", "#7d4c40", "#7a4a38", "#4f5a52", "#9a5038"
    F, P, W, L, R, B = wall(4.5, 0, 4.5), wall(4.5, 1.4), ((4.5, 1.4), (4.5, 0)), ((0, 13.6), (0, 1.4)), side(9.0, 13.6), ((9.0, 13.6), (.4, 13.6))
    b = [slab(0, 9.0, 1.4, 13.6, 0, 8.1, mint), slab(4.5, 9.0, 0, 1.5, 0, 8.1, mint)] + [across(0, 9.0, [(1.4, 8.0), (13.6, 8.0), (7.2, 9.4), (1.4, 8.15)], mint)] + [on(P, 0, 4.5, 1.1, 8.1, white, out=.025), on(L, 9.8, 12.2, 1.1, 8.1, white, out=.02)]
    b += [sheet(-.3, 9.3, 1.0, 7.2, 8.05, 9.5, bronze, over=0, thick=.12), sheet(-.3, 9.3, 7.2, 14.0, 9.5, 8.05, bronze, over=0, thick=.12), sheet(4.3, 9.3, -.35, 1.05, 7.85, 8.06, bronze, over=0, thick=.12)] + stack(1.8, 5.2, 8.6, 10.3, "#c9b294", 1.0, .6, cap="#a08a70", pattern="brick") + stack(4.6, 6.4, 9.0, 10.0, "#c9b294", .8, .6, cap="#6a4a3c", pattern="brick")
    b += foot((F, P, W, L, R, B), 1.1, umber, .03) + lit(P, [(2.35, 2.05, 5.25, 6.8, 2), (2.35, 2.05, 2.2, 3.65, 2)], white, sill=bronze, glass=glass) + lit(F, [(2.45, 1.95, 2.2, 3.65, 2), (1.75, 1.6, 4.45, 6.7, 2)], white, sill=bronze, glass=glass) + leaf(W, .75, .85, 1.1, 3.4, "#dfe4dc", white)
    b += deck(4.3, 9.1, -1.0, 0, 4.25, "#d9dcd4", "#4a5048", high=.95) + flight(4.4, 3.2, 1.05, .2, .1, 1.3, "#8f8a80", 5) + pipes([(.25, 1.3)], 8.0, bronze, .12)
    b += lit(L, [(3.0, 1.3, 5.25, 6.8, 2), (3.0, 1.3, 2.2, 3.65, 2), (8.6, 1.3, 5.25, 6.8, 2), (8.6, 1.3, 2.2, 3.65, 2)], white, sill=bronze, glass=glass) + lit(R, [(3.6, 1.3, 5.25, 6.8, 2), (3.6, 1.3, 2.2, 3.65, 2), (9.6, 1.3, 5.25, 6.8, 2), (9.6, 1.3, 2.2, 3.65, 2)], white, sill=bronze, glass=glass)
    b += lane((1.6, -7.8), (13.6, -7.4), "iron", rust, None, ("#b0aaa0", .4), 1.4, 2.9) + gate((.0, -7.9), (1.4, -7.8), 1.4, rust) + gate((-2.2, -8.0), (-.2, -7.9), 1.4, rust, n=12) + gate((-4.4, -8.1), (-2.4, -8.0), 1.4, rust, n=12) + [slab(t - .1, t + .1, -8.1, -7.8, 0, 1.55, rust) for t in (-4.5, -.1, 1.5)]
    b += clump(3.2, -1.0, 2.8, 1.8, "#5d8a4a", "#6d9a50") + clump(-4.0, -4.6, 2.5, 3.2, "#9aa04a", "#b57a3c")
    sep("247407878", "Biało-zielona kostka za sosnami, ul. Letniskowa 9A", "a cube house of two storeys over a brown foot, its left part white, the right one and the side light green; white windows in pairs, a balcony with an iron rail before the right half, a shallow brown roof; a rust-red iron fence and old pines before it. The right side behind birches and the back are guessed.",
        [22.9935218, 53.8496155], 9.0, 13.6, colors(mint, bronze, white, umber, chimney="#c9b294"), .05, b, cap=[2, 7, 3, 12], low=[(-1, 10, -1, 14.6, 0)], seen="the front and the left side")
    # Krótka
    sep = houses(street("ulica Krótka", "2012-07"))
    beige, red, clad, tilework, rail_, white, zinc = "#a5917c", "#a4544c", "#c09a86", "#7d4a3a", "#8f3a38", "#f0efeb", "#7f8a90"
    F, R, B, T = wall(6.8), side(6.8, 8.3), ((6.8, 8.3), (0, 8.3)), wall(4.1, -.75)
    b = [slab(0, 6.8, 0, 8.3, 0, 7.75, beige), slab(0, 3.9, 8.2, 11.3, 0, 3.6, beige), across(0, 6.8, [(0, 7.7), (8.3, 7.7), (8.3, 7.95), (4.15, 9.25), (0, 7.95)], beige), sheet(0, 7.2, -.5, 4.15, 7.8, 9.3, red, over=0, thick=.14), sheet(0, 7.2, 4.15, 8.8, 9.3, 7.8, red, over=0, thick=.14), sheet(0, 4.1, 8.3, 11.6, 3.95, 3.55, "#8a8f92", over=0, thick=.1)]
    b += [slab(0, 4.1, -.75, 0, 0, .8, clad), slab(0, 4.15, -.8, 0, .8, .92, "#c9c2b8"), slab(0, 4.15, -.8, .02, 3.45, 3.62, "#b0a698"), slab(0, 4.2, -.88, -.78, 3.42, 3.56, zinc)] + rubble(T, 0, 4.1, 0, .78, "#a5826f", ("#c9a593", "#b98f7a", "#d0ae9c"), .62) + [slab(t, t + .26, -.7, -.45, .9, 3.45, "#b5a898") for t in (.55, 3.8)]
    b += [on(F, 0, 3.85, .92, 3.4, tilework, out=.025, pattern="brick")] + lit(F, [(2.65, 1.5, .95, 3.2, 2), (2.65, 1.5, 3.75, 5.85, 2)], white, glass="#59636a") + lit(F, [(5.0, .95, 1.75, 3.25, 2), (5.05, .95, 4.55, 6.0, 2)], white, sill="#c5bcae", glass="#59636a") + [on(F, 4.1, 6.8, 0, .75, "#b57f6c", out=.03), on(F, 5.4, 6.0, .25, .6, "#4a4644", out=.05)]
    for y in (.92, 3.62):                                                            # the red rails: uprights, two levels, crossed bars in every field
        q = ((0, -.75), (4.1, -.75))
        b += [on(q, 0, 4.1, y + v, y + v + .05, rail_, out=.02, near=-.02) for v in (.08, .8, .95)] + [on(q, .51 * k, .51 * k + .04, y, y + 1.0, rail_, out=.025, near=-.025) for k in range(9)] + [face(q, [(a, y + .12), (a + .03, y + .12), (z + .03, y + .8), (z, y + .8)], rail_, out=.012, near=-.012) for k in range(8) for a, z in ((.51 * k + .06, .51 * k + .47), (.51 * k + .47, .51 * k + .06))] + grid(((4.1, -.75), (4.1, 0)), 0, .75, y, 1.0, "iron", rail_)
    b += flight(4.2, 5.7, .8, .1, -.62, -.06, "#b5a698", 5, rail_) + pipes([(4.0, -.85), (6.7, -.1)], 3.4, zinc) + pipes([(6.7, -.1)], 7.7, zinc) + stack(4.4, 4.4, 8.8, 10.0, "#8f5040", .8, .6, pattern="brick")
    b += [on(R, 0, 8.3, 0, 1.75, "#b57f6c", out=.03), on(R, 1.2, 4.2, 0, 1.7, "#8a2f35", out=.06, pattern="timber_upright"), on(R, 2.18, 2.21, 0, 1.7, "#5f2026", out=.075), on(R, 3.18, 3.21, 0, 1.7, "#5f2026", out=.075)] + [pitch(6.75, 2.55, 7.8, 1.85, .9, 4.6, "#a03a44", .08)] + [slab(6.8, 8.6, d_, d_ + .22, 0, h, "#b0646a") for d_, h in ((.75, .7), (4.45, 1.0))] + lit(R, [(6.2, .75, 7.2, 7.9, 1)], white) + [on(R, 0, 8.3, 1.75, 1.8, "#8f7a68", out=.05)] + lit(B, [(1.4, 1.2, 1.75, 3.2, 2), (1.4, 1.2, 4.55, 6.0, 2)], white) + leaf(B, 4.4, .95, 3.75, 5.9, white, white, ((.1, .9, .08, .95),)) + lit(B, [(5.9, 1.0, 4.55, 5.9, 2)], white) + grid(((3.95, 11.4), (0, 11.4)), 0, 3.95, 3.75, .95, "iron", "#6a5a52") + grid(((3.95, 8.3), (3.95, 11.4)), 0, 3.1, 3.75, .95, "iron", "#6a5a52") + cypress(6.3, -.45, .7, 1.7, ("#5d8a4a", "#6a9a52", "#4f7a40"))
    sep("439594891", "Dom z czerwonymi balustradami, ul. Krótka", "the right half of a tall beige pair: a terrace faced with pink stone and a balcony over it on square posts, both with red rails of crossed bars, French windows in a wall of brown split tiles, steps with a red rail at the end. The right end is a blank wall over a foot of pink stone, in it a dark red cellar gate under a red tin hood, between low ramped walls. The roof is red in the aerial picture of our time; the ground floor of the back is guessed.",
        [22.9957982, 53.8415545], 6.8, 11.3, colors(beige, red, white, "#b57f6c", chimney="#8f5040"), .05, b, cap=[2, 5, 2, 7], low=[(-1, 7.8, -1, 12.3, 0)], seen="the front, the right side and the upper part of the back")


def sluzowa(street):
    """A boarded house at Śluzowa and one at Wrzosowa."""
    sep = houses(street("ulica Śluzowa", "2012-07"))
    timber, tin, white, dark, rust = "#96592f", "#6a3c36", "#e8e8e4", "#4a2c22", "#a03c38"
    F, V, L, P = wall(8.8, 2.0), wall(3.5, 0, 2.5), ((0, 8.5), (0, 2.0)), ((2.5, 2.0), (2.5, 0))
    b = [slab(0, 8.8, 2.0, 5.8, 0, 2.5, timber, pattern="timber_upright"), slab(0, 4.1, 5.7, 8.5, 0, 2.4, timber, pattern="timber_upright"), slab(2.5, 6.0, 0, 2.1, 0, 2.3, timber, pattern="timber_upright"), across(.05, 8.75, [(2.0, 2.45), (5.8, 2.45), (5.8, 2.75), (3.9, 4.5), (2.0, 2.75)], timber, pattern="timber_upright")]
    b += [sheet(-.25, 9.0, 1.6, 3.9, 2.42, 4.6, tin, over=0, thick=.1), sheet(-.25, 9.0, 3.9, 6.2, 4.6, 2.42, tin, over=0, thick=.1), sheet(2.3, 6.2, -.3, 2.2, 2.3, 3.0, tin, over=0, thick=.1), sheet(-.2, 4.3, 5.8, 8.8, 2.9, 2.35, tin, over=0, thick=.1)] + [sheet(-.25 + .3 * k, -.13 + .3 * k, 1.6, 3.9, 2.53, 4.71, "#5f3f37", over=0, thick=.03) for k in range(31)]
    b += [on(((0, 8.5), (0, 5.8)), 0, 2.7, 0, 2.4, white, out=.03), sheet(-.34, -.24, 1.55, 3.9, 2.36, 4.6, "#c9cac6", over=0, thick=.16), sheet(-.34, -.24, 3.9, 6.25, 4.6, 2.36, "#c9cac6", over=0, thick=.16)] + lit(L, [(5.05, .95, .75, 1.95, 2)], white, case=white, wide=.05) + stack(4.6, 3.9, 4.2, 5.2, "#8a8680", .5, .45) + lit(F, [(1.35, .85, .8, 1.95, 2)], white, case=white, wide=.05) + lit(V, [(.55, .8, .75, 1.75, 2), (2.6, .9, .75, 1.75, 2)], white, case=white, wide=.05) + leaf(V, 1.55, .8, .1, 1.95, "#8a5a24", dark, ((.15, .85, .5, .95),)) + lit(F, [(7.5, .85, .8, 1.95, 2)], white, case=white, wide=.05)
    b += foot((F, V, P), .2, "#6a5a50") + dish(.1, 1.7, 3.0, .5, None, "#c5c8c8") + [slab(.45, 1.9, -2.6, 1.9, 0, .05, "#b5b0a4"), slab(-3.8, -1.2, 1.0, 3.6, 0, 1.9, "#d9dcd2"), tent([(-3.9, .9), (-1.1, .9), (-1.1, 3.7), (-3.9, 3.7)], [(-2.52, 2.3), (-2.48, 2.3)], 1.9, 2.8, "#4f9a80")]
    b += cypress(1.9, -.7, .9, 2.0, ("#5d8a4a", "#6a9a52", "#4f7a40")) + cypress(3.6, -1.0, .9, 2.0, ("#5d8a4a", "#6a9a52", "#4f7a40")) + tree(5.4, -1.8, 4.4, 1.5, 5.6, ("#5d8240", "#6b924a", "#4f7436")) + cypress(9.6, -1.2, 4.0, 7.4, ("#4a7048", "#557c50", "#3f623e")) + clump(-4.6, -1.6, 3.4, 3.4, "#55703a", "#637f44")
    b += lane((-2.6, -5.0), (3.4, -4.7), "iron", rust, None, ("#a8a298", .25), 1.1, 3.0) + lane((3.9, -4.7), (9.4, -4.3), "iron", rust, "#b5795c", ("#a8a298", .3), 1.15, 2.6, "#8f8a84", wide=.5)
    sep("439594658", "Drewniany dom za jabłonią, ul. Śluzowa", "a low house in upright red-brown boards under corrugated roofing, an ochre door between two windows in a bay before the middle, the gable end boarded alike between white verges, with one white window; two small thujas at the path, an old apple tree over the right half, a red iron fence. What the trees hide is guessed.",
        [22.9967585, 53.8408014], 8.8, 8.5, colors(timber, tin, white, "#6a5a50"), .05, b, cap=[3, 5, 3, 5], low=[(-1, 9.8, -1, 9.5, 0)], seen="the front and the left end")
    # Wrzosowa 17
    sep = houses(street("ulica Wrzosowa", "2024-09"))
    clay, umber, zinc, trim, wood, brick = "#94604f", "#3f302c", "#b3bdc6", "#6f7a82", "#7a4430", "#9a5a48"
    W, M, S, L, R = wall(4.6, 0, 2.6), wall(2.6, 2.2), ((2.6, 2.2), (2.6, 0)), ((0, 7.4), (0, 2.2)), side(7.2, 10.4)
    b = [slab(0, 7.2, 2.2, 7.4, 0, 2.7, umber, pattern="timber"), across(0, 7.15, [(2.2, 2.65), (7.4, 2.65), (7.4, 2.8), (4.8, 5.3), (2.2, 2.8)], umber, pattern="timber"), slab(2.6, 7.2, 0, 2.3, 0, 2.55, clay), body([(2.6, 2.5), (7.2, 2.5), (7.2, 2.65), (4.95, 4.15), (2.6, 2.55)], 0, 4.4, clay), slab(3.9, 7.2, 7.3, 10.4, 0, 3.2, clay), body([(3.9, 3.15), (7.2, 3.15), (7.2, 3.3), (5.55, 4.3), (3.9, 3.3)], 7.0, 10.4, clay)]
    b += [sheet(-.35, 7.45, 1.75, 4.8, 2.4, 5.4, zinc, over=0, thick=.1), sheet(-.35, 7.45, 4.8, 7.85, 5.4, 2.4, zinc, over=0, thick=.1), pitch(2.1, 2.2, 4.95, 4.22, -.4, 4.2, zinc, .12), pitch(4.95, 4.22, 7.75, 2.32, -.4, 4.2, zinc, .12), pitch(2.1, 2.14, 4.95, 4.16, -.5, -.4, trim, .24), pitch(4.95, 4.16, 7.75, 2.26, -.5, -.4, trim, .24), pitch(3.6, 3.15, 5.55, 4.38, 6.0, 10.7, zinc, .1), pitch(5.55, 4.38, 7.5, 3.15, 6.0, 10.7, zinc, .1)]
    b += [sheet(round(-.3 + .26 * k, 3), round(-.27 + .26 * k, 3), 1.75, 4.8, 2.51, 5.51, "#9fabb5", over=0, thick=.03) for k in range(13)]
    b += lit(M, [(1.4, 1.05, .95, 2.05, 2)], wood, case="#33251f", wide=.09, sill="#2b1f1b") + lit(W, [(1.6, 1.3, .95, 2.15, 2)], wood, sill="#5f3a30", glass="#5a8a50") + leaf(S, 1.2, .9, .35, 2.25, "#4a2a22", "#33251f") + [slab(1.3, 2.58, .7, 2.1, 0, .32, "#8f8a82"), slab(1.0, 1.4, .9, 1.9, 0, .16, "#8f8a82"), on(M, .1, .35, 2.2, 2.45, "#4f7a4a", out=.05)]
    b += stack(4.2, 4.7, 5.0, 6.5, brick, .7, .55, cap="#7f4a3c", pattern="brick") + pipes([(2.5, -.1), (.05, 2.1), (7.3, -.1)], 2.4, "#2b2321", .12) + dish(-.35, 3.6, 3.9, .45, ((-.3, 4.4), (-.3, 3.2)), "#8f9496") + lit(L, [(3.7, .9, .95, 2.05, 2)], wood, case="#33251f", wide=.08) + lit(R, [(5.55, 1.0, .85, 2.05, 2)], "#a08a5a", case="#8a5230", wide=.08) + lit(R, [(8.8, 1.0, 1.1, 2.3, 2)], wood) + foot((M, L), .25, "#6a625c", .02)
    b += net((-.1, -2.3), (8.2, -2.0), "#4a4a48", high=1.35, gap=2.5) + [q for a, z in ((-4.4, -1.75), (-1.55, -.2)) for q in gate((a, -2.3), (z, -2.3), 1.35, "#2f2b2a", fill="panel")] + [on(((-4.4, -2.34), (-.2, -2.34)), a, a + .8, 1.0, 1.22, "#565250", out=.02) for a in (.2, 1.4, 3.1)] + [q for k in range(6) for q in cypress(-5.4 + .15 * k, 1.0 + 1.1 * k, .8, 1.5)]
    sep("440237413", "Ciemny dom z ceglastym skrzydłem, ul. Wrzosowa", "an old house of dark brown boards under a roof of silver sheet, and before its right half a plastered wing the colour of baked clay with a wide low gable and one broad brown window; the entrance in the corner between the two, a black gate with scrolls. The rear wing is guessed.",
        [22.9661383, 53.8511068], 7.2, 10.4, colors(clay, zinc, wood, "#6a625c", chimney=brick), .05, b, cap=[3, 6, 1, 9], low=[(-1, 8.2, -1, 11.4, 0)], seen="the front and both sides")


def przemyslowa(street):
    """The office at Przemysłowa and the garages behind Bluszczowa."""
    sep = houses(street("ulica Przemysłowa", "2024-09"))
    green, brick, tin, brown, pipe, white = "#73c49a", "#7a5a4a", "#a9a08c", "#5a4236", "#3a2a26", "#eceeec"
    F, G, R, L = wall(7.6, 0, 7.2), wall(7.2, 1.8), side(14.8, 6.0), ((0, 8.2), (0, 1.8))
    b = [slab(0, 7.3, 1.8, 8.2, 0, 3.0, green), slab(7.2, 14.8, 0, 6.0, 0, 3.0, green)] + hips(0, 8.6, 1.8, 8.2, 3.4, 4.85, tin, over=.6) + hips(6.6, 14.8, 0, 6.0, 3.4, 4.75, tin, over=.65) + [slab(-.55, 8.0, 1.2, 8.75, 2.92, 3.02, pipe), slab(6.6, 15.4, -.62, 6.6, 2.92, 3.02, pipe)]
    b += [on(q, 0, n, 0, 1.2, brick, out=.025, pattern="brick") for q, n in ((F, 7.6), (R, 6.0))] + lit(F, [(2.05, .95, 1.3, 2.45, 1), (6.3, .95, 1.3, 2.45, 1)], brown) + leaf(F, 4.2, 1.35, .1, 2.45, white, white, ((.05, .47, .12, .95), (.53, .95, .12, .95))) + lit(G, [(1.5, .95, 1.2, 2.35, 1), (6.0, .95, 1.2, 2.35, 1)], brown) + leaf(G, 3.9, .85, .5, 2.35, "#e2e2da", white, ((.1, .9, .4, .95),)) + [slab(3.2, 4.7, .9, 1.8, 0, .48, "#8a5a40")]
    b += [on(q, s - .1, s + .1, 2.65, 2.85, "#e8e8e0", out=.12) for q, s in ((F, 4.2), (G, 3.9))] + pipes([(14.85, -.2)], 3.0, pipe, .16) + pipes([(7.1, -.1)], 3.0, pipe) + stack(3.0, 5.0, 4.5, 5.4, "#9a9484", .3, .3) + stack(9.0, 3.0, 4.5, 5.3, "#4a7a60", .5, .4)
    b += lit(R, [(3.0, 1.0, 1.3, 2.45, 1)], brown) + lit(L, [(3.2, 1.0, 1.2, 2.35, 1)], brown) + lit(((7.2, 8.2), (0, 8.2)), [(2.0, 1.0, 1.2, 2.35, 1), (5.2, 1.0, 1.2, 2.35, 1)], brown)
    b += [slab(6.8, 16.0, -3.6, -.05, 0, .04, "#8f8078")] + net((-4.5, -4.6), (6.4, -2.2), "#b9bfc0", high=1.7, gap=2.5, base=("#a8a298", .3)) + gate((6.5, -2.1), (7.15, -.2), 1.75, "#a9b0b0") + net((4.6, -6.0), (15.0, -6.0), "#4a7a5a", high=.55, gap=2.6) + [slab(.6, 3.6, -.3, .9, .7, 1.35, "#b0302c"), slab(.7, 3.5, -.2, .8, .35, .7, "#5a5a58")]
    sep("1085382226", "Zielone biuro zakładu, ul. Przemysłowa 7", "a low office in two parts, sea-green plaster over a foot of dark clinker, under two shallow hipped roofs of ribbed beige sheet; brown windows and a white double door, a wire fence and a trailer before the left part. The board with the name on the roof is left out; the ends and the back are guessed.",
        [22.9992360, 53.8436639], 14.8, 8.2, colors(green, tin, brown, brick), .05, b, cap=[2, 13, 2, 5], low=[(-1, 15.8, -1, 9.2, 0)], seen="the front")
    # Bluszczowa
    sep = houses(street("ulica Bluszczowa", "2024-08"))
    chalk, buff, rust, pale, dark, oak = "#dcd8d0", "#b9967c", "#a06a58", "#c2c8ca", "#3f2f2c", "#8a5a34"
    F, R = wall(19.3), side(19.3, 6.1)
    b = [slab(7.4, 19.3, 0, 6.1, 0, 2.65, chalk), slab(0, 7.42, 0, 6.1, 0, 2.65, buff), across(0, 7.42, [(0, 2.6), (6.1, 2.6), (6.1, 4.0), (0, 2.75)], buff), across(7.4, 19.3, [(0, 2.6), (6.1, 2.6), (6.1, 4.0), (0, 2.75)], chalk), sheet(-.2, 7.42, -.4, 6.3, 2.7, 4.1, rust, over=0, thick=.1), sheet(7.42, 19.6, -.4, 6.3, 2.7, 4.1, pale, over=0, thick=.1)] + seams(-.2, 7.4, -.4, 6.3, 2.62, 4.02, "#8a5648", .5) + seams(7.5, 19.5, -.4, 6.3, 2.62, 4.02, "#aab2b5", .5)
    b += gate_panel(F, 3.7, 6.4, 2.1, dark, "#2c201e") + gate_panel(F, 9.4, 10.85, 2.15, dark, "#2c201e") + leaf(F, 12.05, .95, .06, 2.1, oak, "#6a4a30") + lit(F, [(15.4, 1.35, .85, 1.75, 2)], dark) + [on(F, 10.9, 11.4, 0, .55, "#6a4038", out=.03), on(F, 13.2, 19.3, 0, .45, "#8a6a5c", out=.03)]
    b += [slab(.2, 2.3, -1.5, 0, 0, 2.05, "#d5d6d4"), sheet(.05, 2.45, -1.65, .05, 2.05, 2.35, "#9aa0a2", over=0, thick=.07)] + stack(2.4, 4.6, 3.5, 4.6, "#c0b4a0", .5, .4) + [q for t, d, w, y in ((14.0, -.3, 1.3, .5), (15.6, -.25, 1.4, 1.5), (17.2, -.25, 1.3, 1.5), (18.2, -.3, 1.2, 1.1)) for q in clump(t, d, w, .9, "#6d9040", "#7fa24c", y)] + lit(R, [(3.0, .9, 1.2, 1.9, 2)], dark) + [slab(8.6, 13.4, -6.0, 0, 0, .04, "#a88a80"), slab(18.6, 19.1, -.7, -.2, 0, 1.0, "#3f6a4a")]
    b += cypress(7.6, -5.4, 1.8, 3.9, ("#3f6a38", "#4a7840", "#355c30"))
    sep("440049852", "Rząd garaży w głębi, ul. Bluszczowa", "a long low row of garages and stores across the ends of two plots: the left third buff under rusty sheet, the rest white under pale sheet, dark garage doors, an oak-brown door and a vine over the window; a little lean-to on the left and a tall thuja between the two drives. The right end is guessed.",
        [22.9811963, 53.8333391], 19.3, 6.1, colors(chalk, pale, dark, "#8a6a5c"), .05, b, cap=[2, 17, 2, 4], low=[(-1, 20.3, -1, 7.1, 0)], seen="the front")


DATES.update({
    "440237624": (1925, 1955, "log house in level boards with a glazed porch"),
    "440236492": (1935, 1970, "dark timber house with a balcony in its gable"),
    "439594750": (1965, 1980, "low plastered dwelling and stores under a flat gable"),
    "629977948": (2000, 2011, "garden shed clad in half-round boards"),
    "1388843095": (2020, 2023, "long two-storey service building, new in September 2024"),
    "440236527": (2005, 2016, "house with an uneven sheet roof and a terrace"),
    "629993319": (1970, 1990, "farm building of a nursery, of white silicate brick"),
    "1085122201": (1985, 2010, "service house of a kayak landing"),
    "1107489762": (1990, 2015, "flat-roofed building behind a roadside inn"),
})


def cienista(street):
    """Two timber houses at Cienista."""
    sep = houses(street("ulica Cienista", "2024-08"))
    red, umber, zinc, seam, rust, wood, brick = "#7c4334", "#54362c", "#8b9db0", "#74869a", "#7a4e46", "#6a2c24", "#8f5646"
    F, P, S, L, R, B = wall(8.2), wall(3.45, -1.2, 2.95), ((2.95, 0), (2.95, -1.2)), left(6.4), side(8.25, 6.4), ((8.25, 6.4), (0, 6.4))
    b = [slab(0, 8.25, 0, 6.4, .1, 2.8, red, pattern="timber"), slab(.03, 8.22, .03, 6.37, 0, .12, "#8a857c"), across(.02, 8.23, [(0, 2.75), (6.4, 2.75), (6.4, 2.9), (3.2, 6.6), (0, 2.9)], umber, pattern="timber"), slab(3.9, 7.8, 6.3, 9.1, 0, 2.7, umber, pattern="timber"), across(3.9, 7.8, [(6.2, 2.65), (9.1, 2.65), (9.1, 2.8), (6.2, 4.3)], umber, pattern="timber")]
    b += [sheet(-.22, 8.6, -.3, 3.2, 2.62, 6.66, zinc, over=0, thick=.12), sheet(-.22, 8.6, 3.2, 6.7, 6.66, 2.62, zinc, over=0, thick=.12), sheet(3.75, 7.95, 6.3, 9.4, 4.5, 2.72, zinc, over=0, thick=.1)] + seams(-.22, 8.6, -.3, 3.2, 2.54, 6.58, seam, .44) + [slab(-.25, 8.6, -.4, -.28, 2.6, 2.72, "#5a3a30")]
    b += [slab(2.95, 6.4, -1.2, .05, 0, 2.05, wood, pattern="timber"), across(2.95, 6.4, [(-1.2, 2.0), (0, 2.0), (0, 2.5), (-1.2, 2.1)], wood), sheet(2.45, 6.75, -1.5, .1, 2.08, 2.66, rust, over=0, thick=.07)] + seams(2.45, 6.75, -1.5, .1, 2.0, 2.58, "#8f6a60", .5) + joints(S, 0, 1.2, [.3 * k for k in range(1, 7)], umber, .02)
    b += lit(P, [(.62, .85, .75, 1.85, 2), (2.8, .85, .75, 1.85, 2)], "#8a3a2e", case="#5a241e", wide=.06, glass="#8a8e88") + leaf(P, 1.7, .9, .08, 1.95, "#6d2a22", "#5a241e") + [on(P, 1.35 + .37 * (k % 2), 1.63 + .37 * (k % 2), y, y + .4, "#5a221c", out=.075) for k in range(4) for y in ((.25,), (.25,), (.85,), (.85,))[k]]
    b += lit(F, [(1.95, .95, .95, 2.3, 1)], "#5f2f26", case="#6a3a2e", wide=.08, glass="#9a9e9a") + [on(F, 0, .16, .1, 2.8, "#6a3a2e", out=.05), on(F, 8.05, 8.22, .1, 2.8, "#6a3a2e", out=.05)] + lit(L, [(2.6, .8, .95, 2.2, 2), (4.6, .8, .95, 2.2, 2), (3.2, .7, 3.6, 4.6, 2)], "#d5d0c4", case=umber, wide=.08) + [on(R, 0, 6.4, .1, 2.8, "#9c8c7e", out=.03, pattern="timber"), face(R, [(0, 2.78), (6.4, 2.78), (6.4, 2.88), (3.2, 6.5), (0, 2.88)], "#9c8c7e", out=.032, pattern="timber"), on(R, 2.75, 4.2, .6, 2.3, "#a5653a", out=.045, pattern="timber")] + lit(R, [(3.5, .62, 3.75, 4.5, 1)], "#4a3128", glass="#2f3233") + lit(F, [(7.35, .78, .95, 2.25, 2)], "#e2ddd0", case="#6a3a2e", wide=.06) + [sheet(8.3, 10.6, 4.0, 7.4, 2.55, 2.2, "#7d776f", over=0, thick=.07)] + [slab(10.4, 10.5, d_, d_ + .1, 0, 2.3, "#6a5a4c") for d_ in (4.2, 7.1)] + lit(B, [(6.4, .8, .95, 2.2, 2)], "#d5d0c4", case=umber, wide=.08)
    b += stack(4.7, 3.2, 6.2, 7.75, brick, .75, .55, cap="#8a5a4c", pattern="brick") + [slab(-.45, -.41, 1.9, 1.94, 2.6, 7.8, "#55585a")] + [slab(-.95, .05, 1.9, 1.94, y, y + .03, "#55585a") for y in (7.2, 7.45, 7.7)]
    b += [slab(-7.2, -3.0, 2.0, 5.4, 0, 2.0, "#4c3a33", pattern="timber"), sheet(-7.4, -2.8, 1.7, 5.7, 2.35, 1.95, "#3f3633", over=0, thick=.1), slab(-7.2, -3.0, 2.0, 5.4, 1.95, 2.25, "#4c3a33")] + pickets((-5.0, -2.7), (8.6, -2.3), "#7d6a5a", 1.15, .2, .12) + pickets((8.8, -2.3), (15.0, -1.8), "#6a584c", 1.5, .2, .14) + tree(-7.0, -.4, 4.4, 1.2, 6.2, ("#5d8240", "#6b924a", "#4f7436"))
    b += [slab(9.8, 12.6, 1.4, 2.6, .5, .95, "#a83a34"), slab(9.7, 12.8, 1.3, 2.7, .95, 1.05, "#dcdcd8")] + logs(9.6, 13.0, 4.0, 1.5, 12)
    sep("440237624", "Chata z oszkloną sienią, ul. Cienista 12", "a small timber house in red-brown level boards under a steep blue-grey roof of seamed sheet: before the right half a porch under a rusty slope, a panelled door between two small red windows; a dark log shed on the left, a grey weathered gable without a window but the small one in its peak, a boat and firewood under a tin awning on the right, and a fence of weathered pales. The back is guessed.",
        [22.9676989, 53.8532269], 8.3, 9.1, colors(red, zinc, "#5f2f26", "#8a857c", chimney=brick), .05, b, cap=[2, 6, 2, 5], low=[(-1, 9.3, -1, 10.1, 0)], seen="the front and the right gable")
    # the corner
    coal, tar, white, pine, iron = "#453a35", "#5a5048", "#dcdcd6", "#c79a5e", "#5a3a32"
    F, R, L, B = wall(4.4, 5.0, 1.7), ((6.1, 5.0), (6.1, 9.6)), ((1.7, 9.6), (1.7, 5.0)), ((6.1, 9.6), (1.7, 9.6))
    b = [slab(1.7, 6.1, 5.0, 9.6, 0, 2.9, coal, pattern="timber"), body([(1.7, 2.85), (6.1, 2.85), (6.1, 3.0), (3.9, 5.55), (1.7, 3.0)], 5.0, 9.6, coal, pattern="timber"), pitch(1.2, 2.45, 3.9, 5.58, 4.55, 9.9, tar, .13), pitch(3.9, 5.58, 6.6, 2.45, 4.55, 9.9, tar, .13)]
    b += [slab(6.0, 8.0, 6.4, 9.2, 0, 2.5, coal, pattern="timber"), face(((8.0, 6.4), (8.0, 9.2)), [(0, 2.45), (2.8, 2.45), (1.4, 3.7)], coal, out=0, near=-2.6, pattern="timber"), sheet(4.8, 8.35, 6.0, 7.8, 2.35, 3.9, tar, over=0, thick=.1), sheet(4.8, 8.35, 7.8, 9.6, 3.9, 2.35, tar, over=0, thick=.1)]
    b += lit(F, [(1.35, .95, 1.15, 2.25, 1)], white, case=white, wide=.05, glass="#9aa4a4") + leaf(F, 2.25, .8, 3.0, 4.75, white, white, ((.12, .88, .1, .95),)) + lit(F, [(3.1, .5, 3.0, 4.2, 1)], white, glass="#8f9a9c") + [slab(2.0, 5.9, 4.1, 5.0, 2.82, 2.96, "#5a4a40")] + [on(((1.95, 4.15), (5.95, 4.15)), 0, 4.0, y, y + .13, pine, out=.03, near=-.03) for y in (3.08, 3.38, 3.68)] + [slab(a, a + .08, 4.1, 5.0, y, y + .13, pine) for a in (1.95, 5.87) for y in (3.08, 3.38, 3.68)] + [slab(t, t + .08, 4.1, 4.18, 2.95, 3.85, pine) for t in (1.95, 3.9, 5.87)]
    b += [on(F, 3.9, 4.3, 1.3, 1.75, "#c5c8c4", out=.1)] + lit(R, [(.75, .6, 1.95, 2.5, 1)], "#8a8078") + leaf(((6.1, 6.4), (8.0, 6.4)), .95, .9, .1, 2.0, "#2f2826", "#4f433c") + lit(((8.0, 6.4), (8.0, 9.2)), [(1.45, 1.15, .95, 2.05, 3)], "#6f6258", glass="#8a8272") + lit(((8.0, 6.4), (8.0, 9.2)), [(1.4, .5, 2.65, 3.0, 1)], white) + lit(((8.0, 9.2), (6.1, 9.2)), [(.55, .85, 1.15, 2.2, 2)], white, case=white, wide=.05) + lit(L, [(1.4, .9, 1.15, 2.25, 2), (3.3, .9, 1.15, 2.25, 2)], white, case=white, wide=.05) + lit(B, [(1.9, .85, 3.65, 4.65, 2)], white, case=white, wide=.05) + stack(3.9, 7.8, 5.2, 6.1, "#6a4a40", .55, .5) + [slab(5.35, 5.41, 4.0, 4.06, 0, 7.6, "#6a6e6e"), slab(4.9, 5.9, 4.0, 4.04, 7.3, 7.34, "#6a6e6e"), slab(5.0, 5.8, 4.0, 4.04, 7.0, 7.04, "#6a6e6e")]
    g = ((8.0, -4.6), (8.8, -4.0), (10.9, -2.2))
    for p, q in zip(g, g[1:]):                                                       # a wicket and a gate of iron with rays rising from the middle of the foot
        n = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** .5
        b += gate(p, q, 1.3, iron, n=2) + [face((p, q), [(n / 2 - .015, .12), (n / 2 + .015, .12), (n / 2 + x * n * .46 + .015, h), (n / 2 + x * n * .46 - .015, h)] if x <= 0 else [(n / 2 - .015, .12), (n / 2 + .015, .12), (n / 2 + x * n * .46 + .015, h), (n / 2 + x * n * .46 - .015, h)], iron, out=.012, near=-.012) for x, h in ((-1, .3), (-.8, .55), (-.45, .7), (0, .75), (.45, .7), (.8, .55), (1, .3))] + [on((p, q), 0, n, .78, .83, iron, out=.02, near=-.02)]
    b += [q for t, d, w, h in ((6.6, -5.8, 2.6, 1.3), (4.4, -7.4, 2.8, 1.4), (2.2, -9.0, 2.8, 1.4), (12.2, .7, 1.8, 1.2), (13.2, 2.0, 1.9, 1.1), (13.6, 3.6, 2.0, 1.2), (9.6, 3.6, 2.6, 2.6)) for q in clump(t, d, w, h, "#4f7438", "#5f8444")] + tree(1.4, -.8, 5.4, 2.4, 9.2, ("#6d8040", "#7a8c4a", "#5f7238"), "#5a4a3c") + tree(11.2, 9.8, 4.4, 1.2, 6.4, ("#4f7436", "#5d8240", "#466a30"))
    sep("440236492", "Ciemny domek z balkonem w szczycie, róg ul. Cienistej", "a small house in nearly black boards with its steep gable to the corner: a tall glazed door and a narrow window above a balcony of three fresh pine boards, one white window below, a porch under its own little gable at the side; an iron gate with rays, a hedge round the corner and a chestnut before it. The left side is guessed.",
        [22.9674502, 53.8532772], 9.5, 9.6, colors(coal, tar, white, "#6a625a"), .05, b, cap=[3, 5, 6, 8], low=[(-1, 10.5, -1, 10.6, 0)], seen="the gable, the porch side and the rear gable")


def gajowa(street):
    """An outbuilding made into a dwelling at Gajowa, and a garden shed at Prądzyńskiego."""
    sep = houses(street("ulica Gajowa", "2012-07"))
    grey, rust, brown, white, red = "#aa9e8a", "#7a4a3e", "#5a3a32", "#dcd8ce", "#a8453f"
    F, L, K, at = wall(8.6), left(13.7), ((8.6, 13.7), (0, 13.7)), (lambda d: 13.7 - d)
    b = [slab(0, 8.6, 0, 13.7, 0, 3.4, grey), body([(0, 3.35), (8.6, 3.35), (8.6, 3.5), (5.0, 4.15), (0, 3.65)], 0, 13.7, grey), pitch(-.35, 3.6, 5.0, 4.2, -.3, 13.95, "#6a5a50", .1), pitch(5.0, 4.2, 9.0, 3.42, -.3, 13.95, "#6a5a50", .1), pitch(-.45, 3.52, 5.0, 4.13, -.36, -.3, brown, .14), pitch(5.0, 4.13, 9.1, 3.34, -.36, -.3, brown, .14)]
    b += lit(F, [(3.2, .5, 2.55, 3.55, 1)], "#8a5040", glass="#5a5f62") + [on(F, 3.5, 3.6, 2.5, 3.6, white, out=.04)] + lit(F, [(6.75, .65, 2.95, 3.5, 1)], brown) + [on(F, 0, 8.6, .15, 1.1, "#4f6468", out=.02)] + lit(F, [(.95, .5, 1.3, 1.9, 1)], "#8a7a6a", glass="#3f4446")
    b += [pitch(.15, 2.45, 6.4, 2.45, -.04, 0, red, .05), sheet(.15, 6.4, -1.8, 0, 2.05, 2.62, red, over=0, thick=.06)] + seams(.15, 6.4, -1.8, 0, 1.95, 2.52, "#8f3a36", .5) + [slab(t, t + .07, -1.7, -1.63, 0, 2.06, rust) for t in (.3, 1.8, 3.3, 4.8, 6.2)] + [slab(1.2, 6.0, -1.3, -.4, .8, 1.0, "#8a7f70"), slab(1.6, 6.1, -1.5, -.5, 1.15, 1.27, "#b5ab98"), slab(2.2, 5.6, -1.2, -.3, 1.4, 1.5, "#9a8f7e")] + [face(((1.0, -1.6), (6.0, -1.6)), q, "#7f8486", out=.02, near=-.02) for q in ([(.2, .1), (.26, .1), (1.4, 1.1), (1.34, 1.1)], [(1.4, .1), (1.46, .1), (2.8, 1.2), (2.74, 1.2)], [(4.2, .1), (4.26, .1), (2.9, 1.1), (2.84, 1.1)])]
    b += leaf(L, at(1.6), .95, .1, 2.15, rust, None) + leaf(L, at(3.7), .9, .15, 2.15, "#c9c2b4", white, ((.2, .8, .1, .9),)) + leaf(L, at(5.6), 1.0, .15, 2.15, "#3a2a26", white) + leaf(L, at(9.0), .85, .1, 2.1, rust, None) + lit(L, [(at(7.2), .9, .95, 2.0, 2), (at(11.0), 1.1, .9, 1.9, 2)], white) + lit(L, [(at(4.4), .8, 2.6, 3.15, 1), (at(10.6), .8, 2.45, 3.05, 1)], "#8a7a6a") + pipes([(-.12, .1)], 3.5, rust, .15)
    b += lit(K, [(2.45, .6, 2.45, 3.45, 1)], "#4a322a", glass="#3f4446") + [q for s_ in (1.05, 2.37) for q in (on(K, s_, s_ + 1.26, .1, 2.05, "#4f3d34", out=.05), *joints(K, s_ + .06, s_ + 1.2, [.25 + .17 * j for j in range(11)], "#6a5548", .065, .05))] + [on(K, a, z, .02, 2.1, "#6e4c3c", out=.05, pattern="timber_upright") for a, z in ((5.4, 6.55), (6.61, 7.76))] + lit(K, [(a, .36, 1.6, 1.95, 1) for a in (5.72, 6.2, 6.98, 7.46)], "#54382c", out=.06) + [on(K, 5.3, 7.86, 2.1, 2.2, "#54382c", out=.06)]
    b += [slab(1.0, 8.4, 13.7, 17.5, -.3, .1, "#9a6f60")] + pickets((8.9, 16.6), (12.6, 16.0), "#54503f", 1.35, .17, .12) + pickets((-3.4, 15.2), (-.3, 14.6), "#5f4438", 1.35, .17, .12) + pipes([(8.7, 13.8)], 3.4, rust, .13)
    b += [slab(4.0, 4.8, 3.4, 4.0, 4.1, 4.5, "#7a6a5e"), slab(-1.3, -.85, -.6, -.15, 0, .95, "#8f9698"), slab(-4.6, 0, 0, 13.0, 0, .03, "#a09a90")] + clump(-1.0, 3.0, 1.9, 1.7, "#4f7a3c", "#5d8a48") + clump(-.8, 7.0, 1.4, 1.4, "#4f7a3c", "#b0506a")
    b += pickets((-3.6, -1.6), (.4, -1.95), "#6a3f36", 1.0, .24, .14) + pickets((.4, -1.95), (7.4, -2.4), "#5f4a40", 1.35, .17, .13) + tree(10.8, 2.4, 3.0, 1.0, 3.8, ("#5d8240", "#6b924a", "#4f7436"))
    sep("439594750", "Dom gospodarczy z czerwonym okapem, ul. Gajowa", "a low grey plastered building under a nearly flat gable, half dwelling and half store: along the yard a row of doors and small windows of every kind, on the street end a red tin lean-to on thin posts full of old timber, behind a fence of uneven pales. The other end looks to Kanałowa: a pair of louvred gates and a pair of boarded garage doors with small panes, one narrow window above them; the right side is blank.",
        [22.9987123, 53.8360902], 8.6, 13.7, colors(grey, "#6a5a50", white, "#8a8378"), .05, b, cap=[2, 6, 2, 12], low=[(-1, 9.6, -1, 14.7, 0)], seen="all four sides")
    sep = houses(street("ulica Prądzyńskiego", "2012-07"))
    amber, tin, dark = "#a0522c", "#8f9ba3", "#4a3a34"
    F, L, R = wall(7.9), left(6.9), side(7.9, 6.9)
    b = [slab(0, 7.9, 0, 6.9, .1, 2.1, amber), across(0, 7.9, [(0, 2.05), (6.9, 2.05), (6.9, 2.15), (4.2, 2.85), (0, 2.1)], amber), slab(.03, 7.87, .03, 6.87, 0, .1, "#8f8a80"), sheet(-.4, 8.5, -.35, 4.2, 2.08, 2.92, tin, over=0, thick=.08), sheet(-.4, 8.5, 4.2, 7.3, 2.92, 2.08, tin, over=0, thick=.08)] + seams(-.4, 8.5, -.35, 4.2, 2.0, 2.84, "#7d8991", .35)
    b += [on(q, 0, n, .12 + .165 * k, .12 + .165 * k + .1, "#b4623a" if k % 2 else "#a85a32", out=.03) for q, n in ((F, 7.9), (L, 6.9), (R, 6.9)) for k in range(12)] + pipes([(-.06, -.1)], 2.0, dark) + [on(((-.4, -.42), (8.5, -.42)), 0, 8.9, 2.0, 2.12, dark, out=.03)] + [on(((7.9, 6.9), (0, 6.9)), 2.6, 4.8, .1, 2.0, "#7a4028", out=.05, pattern="timber_upright")]
    b += logs(-2.8, .3, 8.6, 1.9, 11) + net((-3.4, -1.7), (10.5, -1.5), "#3a6a58", high=1.4, gap=2.6) + [q for t, w, h in ((-2.4, 1.8, 1.3), (-.8, 1.5, 1.1), (8.8, 1.8, 2.2)) for q in clump(t, -.9, w, h, "#5f8a4a", "#7a9a5a")] + [slab(-2.3, -1.75, 1.7, 2.25, .45, 1.05, "#8f8078"), slab(-2.1, -1.95, 1.9, 2.05, 0, .45, "#5a5a58")]
    sep("629977948", "Szopa z bali w ogrodzie, ul. Prądzyńskiego", "a garden shed clad in amber half-round boards under a shallow roof of grey ribbed sheet, behind a green wire fence with firewood and a concrete mixer beside it. Two sides show from the road; the door is guessed at the back.",
        [22.9905155, 53.8313131], 7.9, 6.9, colors(amber, tin, dark, "#8f8a80"), .05, b, cap=[2, 6, 2, 4], low=[(-1, 8.9, -1, 7.9, 0)], seen="the front and the left side")


def mazurska(street):
    """The long black building between Mazurska and Chłopska."""
    sep = houses(street("ulica Chłopska", "2024-09"))
    black, tile, white, concrete, frame, glass = "#2f3033", "#33363a", "#e9e8e4", "#b5b2ab", "#1f2022", "#74828c"
    n, d = 15.2, 42.3
    F, L, R, B, at = wall(n), left(d), side(n, d), ((n, d), (0, d)), (lambda q: d - q)
    b = [slab(0, n, 0, d, 0, 6.52, black)] + gabled(n, d, (6.55, 6.55), (7.6, 9.75), white, tile, base=6.5, over=.25, out=.45, back=.4, verge="#3a3c40", thick=.22)
    b += [on(F, 0, n, 0, 3.25, concrete, out=.03), on(F, 0, n, 3.25, 6.56, white, out=.03), face(F, [(.02, 6.5), (n - .02, 6.5), (7.6, 9.65)], white, out=.032), on(F, 0, .35, 0, 6.5, "#3a3c40", out=.45, near=-.05), on(F, n - .35, n, 0, 6.5, "#3a3c40", out=.45, near=-.05)]
    b += lit(F, [(s, .6, 3.9, 5.75, 1) for s in (2.3, 4.0, 11.2, 12.9)] + [(7.6, 2.6, 3.7, 7.3, 2)], frame, glass="#4a5358") + lit(F, [(2.4, 1.1, .1, 2.55, 1), (4.6, .7, 2.0, 2.6, 1), (12.3, 2.2, .1, 2.6, 2)], frame, glass="#5f6f68")
    for a, z, places in ((5.8, 17.2, (7.8, 11.4, 15.2)), (19.0, 24.6, (20.4, 23.1)), (26.0, 38.4, (27.8, 30.9, 34.0, 37.0))):   # three broad white frames on the long wall
        p, q = at(z), at(a)
        b += [on(L, p, q, 3.35, 3.85, white, out=.55), on(L, p, q, 6.1, 6.6, white, out=.55), on(L, p, p + .45, 3.8, 6.15, white, out=.55), on(L, q - .45, q, 3.8, 6.15, white, out=.55), on(L, p + .4, q - .4, 3.8, 6.15, black, out=.12)]
        b += lit(L, [(at(v), 1.9, 4.45, 5.75, 1 if z < 20 else 2) for v in places], frame, glass=glass, out=.13)
    b += lit(L, [(at(v), w, y0, y1, 1) for v, w, y0, y1 in ((4.2, .9, 2.0, 2.55), (6.7, 1.6, .15, 2.5), (11.1, 1.7, .15, 2.5), (15.2, 1.7, .15, 2.5), (19.8, 1.7, .15, 2.5), (22.8, 1.6, .15, 2.5), (27.6, 1.7, .1, 2.6), (30.8, 1.6, .15, 2.5), (33.8, 1.2, .1, 2.5), (37.6, 1.8, .15, 2.5))], frame, glass=glass)
    b += stack(3.8, 40.4, 7.6, 9.6, "#2c2e31", .9, .7) + stack(3.0, 1.6, 7.5, 8.5, "#2c2e31", .25, .25) + stack(4.0, 1.9, 8.0, 8.9, "#2c2e31", .25, .25) + pipes([(-.08, .6), (-.08, 18.1), (-.08, 25.3)], 6.3, "#1f2022", .12) + [slab(t, t + .08, 2.4 + v, 2.5 + v, 0, .9, frame) for t in (-1.6, -1.1) for v in (0, .5)] + [slab(-1.7, -1.0, 2.3, 3.0, .45, .5, frame), slab(-9.5, -.1, 5.0, 42.0, 0, .04, "#8a8c8c")]
    b += lit(R, [(s, 1.6, 4.45, 5.75, 2) for s in (4.0, 9.0, 14.0, 19.0, 24.0, 29.0, 34.0, 39.0)] + [(s, 1.6, .9, 2.4, 2) for s in (6.5, 16.5, 26.5, 36.5)], frame, glass=glass) + [on(B, 0, n, 0, 6.56, white, out=.03), on(B, 0, .35, 0, 6.5, "#3a3c40", out=.45, near=-.05), on(B, n - .35, n, 0, 6.5, "#3a3c40", out=.45, near=-.05)] + lit(B, [(s, 1.0, y0, y1, 1) for s in (5.5, 7.65) for y0, y1 in ((.35, 2.2), (4.75, 6.4))], frame, glass="#4a5358")
    sep("1388843095", "Długi czarny budynek z białymi ramami, ul. Mazurska 51", "a long new two-storey building in black under a plain dark tiled gable: on the parking side its upper windows are gathered into three broad white frames that stand out of the wall, below them glazed doors; the end to Chłopska is white above and bare concrete below, set in a dark rim. The far end to Mazurska is white with four narrow windows. The signs are left out; the east side is guessed.",
        [22.9526017, 53.8443927], n, d, colors(black, tile, frame, concrete), .05, b, cap=[2, 13, 2, 40], low=[(-1, n + 1, -1, d + 1, 0)], seen="both ends and the long west side")


def raczkowska(street):
    """A house at Raczkowska and the barn of the nursery."""
    sep = houses(street("ulica Raczkowska", "2024-09"))
    pearl, stone, pine, white, coal = "#c3c3c5", "#7b7b82", "#4c6258", "#eceeee", "#3a3c40"
    W, V, E, F, R, B = ((.8, 12.4), (.8, 4.7)), ((2.3, 4.7), (2.3, .3)), wall(1.5, 4.7, .8), wall(11.2, .3, 2.3), ((13.5, .3), (13.5, 12.4)), ((13.5, 12.4), (.8, 12.4))
    b = [slab(2.3, 13.5, .3, 12.4, 0, 3.6, pearl), slab(.8, 2.35, 4.7, 12.4, 0, 3.6, pearl), across(2.3, 13.5, [(.3, 3.55), (12.4, 3.55), (12.4, 4.05), (6.8, 8.15), (.3, 3.7)], pearl), across(.8, 2.35, [(4.7, 3.55), (12.4, 3.55), (12.4, 4.05), (6.8, 8.15), (4.7, 6.7)], pearl)]
    b += [sheet(.2, 14.1, 6.8, 13.0, 8.3, 3.7, pine, over=0, thick=.13), sheet(.2, 14.1, 4.2, 6.8, 6.48, 8.3, pine, over=0, thick=.13), sheet(1.8, 14.1, -.4, 4.2, 3.27, 6.48, pine, over=0, thick=.13)]
    b += [sheet(a, a + .1, -.45, 4.2, 3.1, 6.35, "#3f5249", over=0, thick=.2) for a in (1.75, 14.05)] + [sheet(.15, .25, 4.2, 6.8, 6.35, 8.18, "#3f5249", over=0, thick=.2), sheet(.15, .25, 6.8, 13.0, 8.18, 3.58, "#3f5249", over=0, thick=.2), slab(1.7, 14.15, -.5, -.38, 3.12, 3.32, "#3f5249")]
    d2v = lambda d: 4.7 - d  # noqa: E731
    b += [on(V, d2v(4.6), d2v(1.9), 2.95, 4.15, stone, out=.025), on(V, d2v(4.6), d2v(1.9), .0, 1.45, stone, out=.025)] + lit(V, [(d2v(3.7), 1.2, 4.2, 5.35, 2), (d2v(2.4), .8, 4.2, 5.2, 1), (d2v(3.7), 1.2, 1.55, 2.85, 2), (d2v(2.4), .8, 1.55, 2.85, 1)], white) + [on(W, 5.0, 7.7, 0, 2.95, stone, out=.02)] + lit(W, [(6.3, 1.4, 1.5, 2.75, 2)], white) + pipes([(.7, 4.6)], 6.1, pine, .13) + pipes([(2.2, .1)], 3.2, pine, .13)
    b += lit(F, [(2.0, 1.2, 1.5, 2.8, 2), (7.6, 1.2, 1.5, 2.8, 2)], white) + leaf(F, 4.7, 2.7, .3, 2.85, white, white, ((.03, .32, .35, .95), (.36, .64, .1, .95), (.68, .97, .35, .95))) + [pitch(4.7, 3.0, 7.0, 4.75, -1.4, 3.2, pine, .12), pitch(7.0, 4.75, 9.3, 3.0, -1.4, 3.2, pine, .12), body([(5.2, 3.3), (8.8, 3.3), (7.0, 4.65)], .28, 2.8, pearl)] + [slab(2.0, 14.0, -3.6, .3, 0, .22, "#a8a6a2"), sheet(9.4, 13.9, -3.0, .4, 2.9, 3.5, "#dfe3e4", over=0, thick=.05), slab(9.45, 9.55, -2.95, -2.85, .2, 2.9, coal), slab(13.75, 13.85, -2.95, -2.85, .2, 2.9, coal)]
    b += stack(8.4, 6.4, 7.6, 9.5, coal, 1.0, .7, pattern="brick") + stack(10.2, 7.2, 7.6, 9.2, coal, .9, .7, pattern="brick") + lit(R, [(3.0, 1.2, 1.5, 2.8, 2), (9.0, 1.2, 1.5, 2.8, 2), (6.5, 1.4, 4.6, 5.9, 2)], white) + lit(B, [(3.0, 1.3, 1.5, 2.8, 2), (6.5, 1.3, 1.5, 2.8, 2), (10.0, 1.3, 1.5, 2.8, 2)], white)
    b += [q for t, d, h in ((1.6, -4.4, 2.5), (3.0, -5.2, 2.2), (5.8, -4.6, 2.0), (9.0, -6.4, 3.0), (12.4, -7.2, 2.8), (15.2, -5.4, 3.4)) for q in spruce(t, d, h * .55, h, "#3f6a44")] + [slab(-6.4, -1.8, 6.6, 11.4, 0, 2.1, "#7f8a90"), sheet(-6.6, -1.6, 6.4, 11.6, 2.1, 2.45, "#a9b4b8", over=0, thick=.08), slab(8.4, 10.2, -2.4, -1.6, .55, .65, "#6a3a2a"), slab(8.4, 10.2, -1.45, -1.38, .65, 1.05, "#6a3a2a")]
    sep("440236527", "Szary dom z opadającym dachem, ul. Raczkowska", "a pearl-grey house under a green sheet roof whose street slope runs from the ridge down to a low eave; at the left end the wall steps back and carries windows of two storeys between dark grey fields, over the terrace door a small gable, two graphite chimneys, young spruces before it. The right side and the back are guessed.",
        [22.9485932, 53.8495341], 14.3, 12.4, colors(pearl, pine, white, stone, chimney=coal), .05, b, cap=[4, 11, 2, 11], low=[(-1, 15.3, -1, 13.4, 0)], seen="the front and the left end")
    sep = houses(street("ulica Raczkowska", "2023-10"))
    chalk, joint, rust, green, plank = "#d5d1c6", "#b0ab9e", "#9a6a56", "#3f7a4c", "#7a6a58"
    n, d = 28.3, 8.7
    F, R, L, B = wall(n), side(n, d), left(d), ((n, d), (0, d))
    b = saddle(0, n, 0, 4.35, d, 4.0, 7.3, 4.0, 3.6, chalk, rust, .35, (.3, .3)) + [slab(0, n, 0, d, 0, 3.65, chalk)] + seams(-.3, n + .3, -.35, 4.35, 3.7, 7.26, "#84594a", .42) + blockwork(F, .02, n - .02, 0, 3.7, joint, .3, .62) + blockwork(R, .02, d - .02, 0, 4.0, joint, .3, .62)
    b += [on(F, a, z, .05, y, green, out=.05, pattern="timber_upright") for a, z, y in ((11.8, 14.9, 2.85), (22.6, 25.2, 2.85), (3.4, 6.2, 2.85))] + [on(F, a, z, 3.02, 3.75, plank, out=.04, pattern="timber") for a, z in ((8.4, 14.2),)] + [on(F, 15.9, 16.8, 2.2, 3.75, green, out=.05, pattern="timber_upright")] + lit(F, [(19.4, 1.15, 1.75, 3.2, 2)], "#e6e6e0", glass="#7a8486") + lit(F, [(9.2, 1.2, 1.4, 2.2, 2)], "#6a5a4c") + lit(R, [(4.35, .9, 4.6, 5.5, 2)], "#6a5a4c") + [on(R, 3.2, 5.6, .05, 2.7, green, out=.05, pattern="timber_upright")] + lit(B, [(s, 1.2, 1.6, 2.4, 2) for s in (4.0, 10.0, 16.0, 22.0)], "#6a5a4c") + stack(24.8, 4.1, 6.9, 8.1, "#a89a8a", .8, .6) + stack(10.2, 4.3, 7.2, 7.9, "#3a3a38", .25, .25)
    b += spruce(9.6, -4.0, 3.4, 9.0, "#4a6a4a") + spruce(12.4, -4.2, 2.6, 5.6, "#6d7a40") + clump(20.4, -4.2, 5.0, 4.6, "#3f6a4a", "#4a7854") + tree(28.6, -6.0, 4.0, .8, 6.0, ("#7a9a48", "#8aa856", "#6d8a3e"))
    sep("629993319", "Stodoła szkółki roślin, ul. Raczkowska 2", "a long farm building of white silicate brick under one roof of rusty corrugated sheet, tall green plank doors and a boarded opening above them, a pale chimney near the end; spruces and a broad pine stand before it. The sign of the nursery is left out; what the trees hide and the back are guessed.",
        [22.9452581, 53.8532812], n, d, colors(chalk, rust, "#6a5a4c", joint, chimney="#a89a8a"), .05, b, cap=[2, 26, 2, 7], low=[(-1, n + 1, -1, d + 1, 0)], seen="the front and the right gable")


def sportowa(street):
    """The house of the kayak landing at Sportowa and the building behind the inn at Białostocka."""
    sep = houses(street("ulica Sportowa", "2024-09"))
    white, tile, wood, dark = "#e3e8e0", "#3f5a4c", "#7a3f28", "#4a3230"
    F, R, L, B = wall(9.5), side(9.5, 5.9), left(5.9), ((9.5, 5.9), (0, 5.9))
    b = [slab(0, 9.5, 0, 5.9, 0, 3.2, white), across(0, 9.5, [(0, 3.15), (5.9, 3.15), (5.9, 3.4), (2.95, 5.75), (0, 3.4)], white), sheet(-1.6, 9.95, -.5, 2.95, 3.05, 5.85, tile, over=0, thick=.14), sheet(-1.6, 9.95, 2.95, 6.4, 5.85, 3.05, tile, over=0, thick=.14), slab(-1.6, 9.95, -.6, -.48, 2.9, 3.1, dark), slab(-1.4, .02, .05, 5.85, 2.45, 2.72, "#e6e8e2")]
    b += [on(((-1.35, 5.8), (-1.35, .1)), 0, 5.7, y, y + .09, dark, out=.04, near=-.04) for y in (2.78, 3.55)] + [on(((-1.35, 5.8), (-1.35, .1)), q, q + .09, 2.72, 3.6, dark, out=.045, near=-.045) for q in (0, 1.4, 2.8, 4.2, 5.6)] + [face(((-1.35, 5.8), (-1.35, .1)), z, dark, out=.03, near=-.03) for q in (.1, 1.5, 2.9, 4.3) for z in ([(q, 2.87), (q + .1, 2.87), (q + 1.3, 3.55), (q + 1.2, 3.55)], [(q + 1.2, 2.87), (q + 1.3, 2.87), (q + .1, 3.55), (q, 3.55)])] + [pitch(-1.55, 3.05, -.02, 3.05, d_, d_ + .1, "#6a4438", .1) for d_ in (.3, 5.5)]
    b += lit(F, [(2.55, .95, 1.6, 2.2, 1), (4.15, .75, 1.6, 2.2, 1), (7.9, .55, 1.6, 2.2, 1)], wood, glass="#3a3f3e") + [on(F, .2, .6, 1.0, 1.75, "#d5d8d4", out=.12), on(F, 0, 9.5, 0, .25, "#a5a89f", out=.02)] + pipes([(-.05, -.1), (9.45, -.1)], 3.0, wood, .12) + leaf(L, 1.6, 1.0, .1, 2.2, wood, wood, ((.14, .86, .4, .95),)) + leaf(L, 2.6, 1.05, 2.75, 4.85, wood, wood, ((.12, .88, .1, .95),)) + [on(L, 3.4, 4.7, 1.0, 2.0, "#c9cfa8", out=.05)] + lit(B, [(2.4, 1.2, 1.1, 2.2, 2), (6.8, 1.2, 1.1, 2.2, 2)], wood) + lit(R, [(3.2, .85, 3.55, 4.65, 1)], "#6a4a3c", glass="#8a9290") + [on(R, 4.7, 5.3, 3.6, 4.1, "#c5c8c4", out=.3)] + [on(((12.62, .6), (12.62, 4.6)), .25 * k, .25 * k + .04, 0, 2.05, "#a9b2b4", out=.03) for k in range(16)] + [on(((10.0, .55), (12.6, .55)), .25 * k, .25 * k + .04, 0, 2.05, "#8f9a9c", out=.03) for k in range(11)]
    b += [slab(10.0, 12.6, .6, 4.6, 0, 2.1, "#6f7a7c"), sheet(9.9, 12.7, .5, 4.7, 2.05, 2.3, "#8a9698", over=0, thick=.06), slab(-.4, .3, -1.6, -.9, 0, 1.05, "#4a7a54"), slab(-.45, .35, -1.65, -.85, 1.05, 1.15, "#3f5f9a"), slab(1.3, 1.8, -1.5, -1.0, 0, .95, "#9aa0a0")] + gate((-9.2, -4.6), (-5.0, -4.4), 1.6, dark, n=26) + gate((-4.8, -4.4), (-.6, -4.2), 1.6, dark, n=26) + [slab(t - .1, t + .1, d - .1, d + .1, 0, 1.75, dark) for t, d in ((-9.3, -4.6), (-.5, -4.2))] + net((-.4, -4.2), (11.0, -3.6), "#8f948f", high=1.4, gap=2.8) + tree(9.8, -3.0, 5.4, 4.2, 9.6, ("#5d8a40", "#6d9a4c", "#4f7a36"), "#7a6a58")
    sep("1085122201", "Domek przystani kajakowej, ul. Sportowa 4", "a small white house beside the gate of a kayak landing, its back to the street: three little brown windows under a steep roof of dark green sheet tiles that runs on at the left end over a white balcony with a brown crossed rail and the door of the reception below it; a brown iron gate, a wire fence and an oak before it. The banner is left out; the side to the water is guessed.",
        [23.0015861, 53.8621056], 9.5, 5.9, colors(white, tile, wood, "#a5a89f"), .05, b, cap=[2, 7, 2, 4], low=[(-1, 10.5, -1, 6.9, 0)], seen="the street side and both ends")
    # Białostocka
    sep = houses(street("ulica Białostocka", "2026-05"))
    white, rim, panel, line_, yellow = "#ecebe7", "#cfcabf", "#2f3a4e", "#9aa4b0", "#d9bf4a"
    n, d = 15.3, 6.7
    F, R, B, L = wall(n), side(n, d), ((n, d), (0, d)), left(d)
    b = [slab(0, n, 0, d, 0, 4.3, white), slab(-.4, n + .4, -.4, d + .4, 4.2, 4.42, rim)] + [q for k in range(7) for t in [.7 + 2.05 * k] for q in (wedge(t, t + 1.75, 2.2, 3.9, 4.5, 4.62, 5.25, panel), slab(t, t + 1.75, 3.9, 3.96, 4.42, 5.25, line_), slab(t, t + 1.75, 2.14, 2.2, 4.42, 4.64, line_))]
    y0, y1 = .45, 2.55
    up = lambda a: y0 + (y1 - y0) * (a + 7.6) / 2.4  # noqa: E731
    b += [q for k in range(14) for t in [-6.0 + 1.69 * k] for q in [sheet(t + .03, t + 1.66, -7.6, -5.2, y0, y1, panel, over=0, thick=.08)] + [sheet(t + .03, t + 1.66, a - .025, a + .025, up(a - .025) + .05, up(a + .025) + .05, line_, over=0, thick=.06) for a in (-7.0, -6.4, -5.8)] + [sheet(t - .03, t + .03, -7.6, -5.2, y0 + .01, y1 + .01, line_, over=0, thick=.08)]] + [slab(-5.6 + 3.3 * k, -5.5 + 3.3 * k, v, v + .1, 0, y, "#8a9094") for k in range(8) for v, y in ((-7.3, .6), (-5.6, 2.1))]
    b += lit(F, [(3.0, 1.4, 1.2, 2.4, 2), (12.0, 1.4, 1.2, 2.4, 2)], "#8a8f92") + leaf(F, 7.6, 1.1, .1, 2.3, "#7f8488", "#a9adb0") + lit(B, [(3.0, 1.4, 1.2, 2.4, 2), (8.0, 1.4, 1.2, 2.4, 2), (12.0, 1.4, 1.2, 2.4, 2)], "#8a8f92") + lit(R, [(3.3, 1.2, 1.2, 2.4, 2)], "#8a8f92") + lit(L, [(3.3, 1.2, 1.2, 2.4, 2)], "#8a8f92")
    b += [q for k in range(12) for a in [-8.0 + 2.6 * k] for l in [((a, -16.4), (a + 2.45, -16.4))] for q in [on(l, 0, 2.45, y, y + .06, yellow, out=.03, near=-.03) for y in (.2, 1.05)] + [on(l, .245 * j, .245 * j + .03, .2, 1.05, yellow, out=.015, near=-.015) for j in range(11)]] + [q for t, d_, w, h in ((19.4, -6.0, 1.8, 1.3), (21.4, -7.0, 2.2, 1.4), (23.4, -4.6, 1.8, 1.2)) for q in clump(t, d_, w, h, "#4f7a38", "#5d8a42")]
    sep("1107489762", "Biały pawilon za panelami, ul. Białostocka", "a plain white block with a flat concrete lid behind a roadside inn, seven tilted solar panels on its roof and a long bank of them on the grass before it, a yellow railing along the road. The panels hide the lower half of the wall, so its door and windows are guesses.",
        [22.9621463, 53.8248941], n, d, colors(white, rim, "#8a8f92", rim), .05, b, cap=[2, 13, 2, 5], low=[(-1, n + 1, -1, d + 1, 0)], seen="the upper part of the front")


DATES.update({
    "1216576374": (1930, 1960, "roadside house under a hipped roof of corrugated sheets"),
    "1216576344": (1955, 1975, "small plastered house with a great chimney, left empty"),
    "1223695602": (2012, 2020, "works hall with an office block of glass"),
    "1223695600": (2020, 2023, "office pavilion with two bands of glass"),
    "978800771": (1965, 1985, "barn of white silicate brick in the fields"),
    "978800790": (2005, 2012, "double garage under red sheet tiles"),
    "978800802": (2003, 2011, "garage wing of the house beside it"),
    "978800701": (2003, 2011, "house with two loggias in its boarded gable"),
    "978800643": (2010, 2012, "new house with a gable in the middle, not quite finished in July 2012"),
    "978800719": (1995, 2008, "tall house clad in pale siding"),
    "978800698": (2006, 2011, "villa under a many-sided tiled roof"),
    "737421705": (2008, 2016, "store and office of a building yard"),
    "737421702": (2010, 2016, "shop hall, seen from its delivery side"),
})


def klonownica(street):
    """Two old houses on the road at Klonownica."""
    sep = houses(street("Klonownica", "2024-09"))
    plum, slab_, pale, white, bark = "#7f6b68", "#77756f", "#cfd3cf", "#dfe2dc", "#6f6258"
    F, M, L, R, B = wall(2.5, 0, 5.8), wall(14.2, 2.0), ((0, 10.8), (0, 2.0)), ((14.2, 2.0), (14.2, 10.8)), ((14.2, 10.8), (0, 10.8))
    b = [slab(0, 14.2, 2.0, 10.8, 0, 3.0, plum), slab(5.8, 8.3, 0, 2.1, 0, 2.45, plum), slab(5.0, 11.7, 10.7, 17.3, 0, 3.0, plum)] + hips(0, 14.2, 2.0, 10.8, 3.45, 6.0, slab_, over=.55) + [pitch(4.6, 3.0, 8.35, 5.4, 9.0, 17.6, slab_, .12), pitch(8.35, 5.4, 12.1, 3.0, 9.0, 17.6, slab_, .12), body([(5.0, 2.95), (11.7, 2.95), (8.35, 5.3)], 10.0, 17.3, plum), sheet(5.4, 8.7, -.35, 2.1, 2.35, 2.95, slab_, over=0, thick=.09)]
    b += [sheet(5.5 + .3 * k, 5.62 + .3 * k, -.35, 2.0, 2.46, 3.04, "#686660", over=0, thick=.03) for k in range(11)] + [slab(-.4, 14.6, 1.55, 1.68, 2.92, 3.04, "#d5d2c8")]
    b += leaf(F, 1.15, .95, .1, 2.1, pale, "#e8eae6", ((.15, .85, .6, .95),)) + [on(F, .3, 2.25, 0, .1, "#8f8a80", out=.4)] + lit(F, [(.35, .5, .9, 2.05, 1), (2.0, .5, .9, 2.05, 1)], white, glass="#5f7a68") + lit(M, [(3.4, 1.0, .95, 2.2, 2), (10.4, 1.35, .95, 2.2, 2), (12.8, 1.0, .95, 2.2, 2), (1.4, 1.0, .95, 2.2, 2)], white, case="#b9a8a0", wide=.08, sill="#9a8a84")
    b += lit(L, [(2.6, 1.0, .95, 2.2, 2), (6.0, 1.0, .95, 2.2, 2)], white, case="#b9a8a0", wide=.08) + lit(R, [(2.6, 1.0, .95, 2.2, 2), (6.0, 1.0, .95, 2.2, 2)], white, case="#b9a8a0", wide=.08) + lit(B, [(1.2, 1.0, .95, 2.2, 2), (11.8, 1.0, .95, 2.2, 2)], white, case="#b9a8a0", wide=.08) + stack(6.6, 6.4, 5.4, 6.9, "#6f7478", 1.1, .6, cap="#5a5f62") + [slab(5.0, 9.4, 6.34, 6.46, 6.0, 6.16, "#a5674c")] + foot((M, L, R), .35, "#8f857c", .025)
    b += [q for a, z in (((-4.6, -4.6), (4.6, -4.4)), ((6.2, -4.4), (18.6, -4.0))) for q in pickets(a, z, bark, .95, .21, .11)] + [slab(t - .13, t + .13, -4.55, -4.25, 0, 1.15, "#8a7f76") for t in (4.7, 6.1, 9.4, 12.6, 15.8)] + pickets((4.85, -4.4), (5.95, -4.4), bark, 1.0, .21, .11)
    b += clump(1.0, -2.6, 3.8, 3.0, "#7a9a44", "#8aaa50") + clump(-2.2, -2.4, 3.6, 3.2, "#7a9a44", "#8aaa50") + clump(10.4, -2.0, 3.6, 3.6, "#7a9a44", "#8aaa50") + clump(14.8, -2.2, 3.2, 2.8, "#6d5a4a", "#7a8a48") + clump(17.6, -1.8, 3.2, 3.2, "#5f7a3c", "#6d5a4a")
    sep("1216576374", "Dom pod eternitem przy szosie, Klonownica", "an old roadside house of plum-grey plaster under a broad hipped roof of corrugated sheets, a pale door between two narrow panes in a porch before the middle, a leaning fence of pointed pales; bushes hide most of the wall, so the windows outside the porch are partly guesses, as are the sides and the back.",
        [22.9982052, 53.8657673], 14.2, 17.3, colors(plum, slab_, white, "#8f857c", chimney="#6f7478"), .05, b, cap=[2, 12, 4, 9], low=[(-1, 15.2, -1, 18.3, 0)], seen="the front and the roof from both sides")
    dun, chalk, slate, white, brick = "#a09788", "#d2cdc0", "#6d6c68", "#e8eae8", "#a5968a"
    F, L, R, B = wall(6.6), left(8.7), side(6.6, 8.7), ((6.6, 8.7), (0, 8.7))
    b = [slab(0, 6.6, 0, 8.7, 0, 3.95, dun)] + gabled(6.6, 8.7, (4.15, 4.15), (3.3, 6.65), dun, slate, base=3.9, over=.5, out=.35, back=.3, verge="#8a7466") + [q for k in range(9) for x in [.42 * k] for q in (pitch(-.5 + x, 3.83 + .76 * x, -.36 + x, 3.83 + .76 * (x + .14), -.27, 8.87, "#5d5c58", .16), pitch(6.96 - x, 3.83 + .76 * (x + .14), 7.1 - x, 3.83 + .76 * x, -.27, 8.87, "#5d5c58", .16))]
    b += [on(F, 0, .55, 0, 4.0, chalk, out=.03), on(F, 6.05, 6.6, 0, 4.0, chalk, out=.03), on(F, .55, 6.05, 2.75, 3.15, chalk, out=.03), face(F, [(0, 4.0), (.55, 4.0), (3.3, 6.05), (3.3, 6.6), (.0, 4.12)], chalk, out=.028), face(F, [(6.05, 4.0), (6.6, 4.0), (6.6, 4.12), (3.3, 6.6), (3.3, 6.05)], chalk, out=.028)] + lit(F, [(3.35, 1.3, 4.0, 5.2, 2)], white, case=chalk, wide=.14, sill="#b5b0a4")
    b += [face(F, [(2.0, 2.0), (2.12, 2.0), (3.3, 6.2), (3.16, 6.2)], "#5a4a40", out=.4, near=.3)] + stack(5.3, 4.4, 4.9, 7.5, brick, 1.35, .8, cap="#6a5a50", pattern="brick") + lit(L, [(2.7, 1.1, 1.05, 2.5, 2)], white, case=chalk, wide=.1) + [on(L, 8.25, 8.7, 0, 3.95, chalk, out=.03), on(L, 0, 8.7, 0, .35, chalk, out=.03)] + lit(F, [(3.05, .95, 1.3, 2.55, 2)], white, case=chalk, wide=.1) + [slab(3.24, 3.36, -.3, 8.8, 6.62, 6.82, "#a5674c")] + lit(R, [(4.4, 1.0, 1.0, 2.2, 2)], white, case=chalk, wide=.1) + lit(B, [(3.3, 1.1, 4.0, 5.2, 2), (4.6, 1.0, 1.0, 2.2, 2)], white, case=chalk, wide=.1) + leaf(B, 1.6, .95, .1, 2.1, "#6a4a3a", chalk)
    b += clump(4.8, -1.6, 3.2, 3.0, "#5f7f3a", "#74904a") + clump(7.6, -1.0, 3.4, 3.6, "#5f7f3a", "#74904a") + clump(10.0, -.6, 3.2, 3.6, "#6d7a40", "#5f7f3a") + clump(-3.0, 2.6, 3.0, 2.6, "#7a8a48", "#6a7f40")
    sep("1216576344", "Dom z potężnym kominem, Klonownica", "a small empty house below the road with its gable to it: dun panels between pale bands and corner strips, a white window below and another in the gable, a plank leaning on it, dark corrugated sheets and a huge weathered chimney of peeling brick. Bushes hide the ground floor on the right; the right side and the back are guessed.",
        [22.9975449, 53.8661822], 6.6, 8.7, colors(dun, slate, white, chalk, chimney=brick), .05, b, cap=[2, 5, 2, 7], low=[(-1, 7.6, -1, 9.7, 0)], seen="the gable and the left side")


def curtain(line, s0, s1, rows, step, bar, wide=.1, out=.05):
    """A wall of glass: rows given as (low, high, colour of the panes) between dark bars every `step` metres."""
    n = max(1, round((s1 - s0) / step))
    b = [on(line, s0, s1, a, z, c, out=out) for a, z, c in rows] + [on(line, s0, s1, y - wide / 2, y + wide / 2, bar, out=out + .06, near=out) for y in sorted({v for a, z, _ in rows for v in (a, z)})]
    return b + [on(line, max(s0, s0 + (s1 - s0) * k / n - wide / 2), min(s1, s0 + (s1 - s0) * k / n + wide / 2), rows[0][0], rows[-1][1], bar, out=out + .075, near=out) for k in range(n + 1)]


def produkcyjna(street):
    """The works hall at Produkcyjna and the pavilion at Składowa."""
    sep = houses(street("ulica Produkcyjna", "2024-09"))
    ash, white, bar, blue, mint, deep = "#7f8286", "#eceae5", "#24272b", "#3f5f8f", "#b5d8cc", "#4a6a7f"
    M, N, F, L, W = wall(34.3, 23.9), wall(50.9, 23.9, 34.3), wall(15.9, 0, 68.7), ((68.7, 15.7), (68.7, 0)), wall(3.0, 15.7, 65.7)
    b = [slab(0, 34.3, 23.9, 72.6, 0, 6.9, ash), slab(34.3, 85.2, 23.9, 72.6, 0, 10.2, ash), slab(68.7, 84.6, 0, 13.2, 0, 9.4, white), slab(65.7, 81.8, 13.1, 24.0, 0, 9.4, white), slab(63.4, 65.8, 16.4, 24.0, 0, 5.0, white)]
    b += [slab(-.1, 34.3, 23.78, 72.7, 6.9, 7.05, "#6a6d70"), slab(34.2, 85.3, 23.78, 72.7, 10.2, 10.35, "#6a6d70")] + [on(q, .02 + g * k, .05 + g * k, 0, h, "#74777b", out=.012) for q, h, g, n in ((M, 6.9, 5.7, 6), (N, 10.2, 5.7, 6)) for k in range(1, n)]
    b += [q for s, w in ((3.2, 4.4), (10.2, 5.4), (16.4, 5.5)) for q in curtain(N, s - w / 2, s + w / 2, ((6.7, 7.9, deep),), 1.35, bar, .1)] + [q for s, w, y in ((3.6, 5.6, 4.6), (16.9, 6.6, 4.6), (23.1, 5.2, 4.6)) for q in curtain(N, s - w / 2, s + w / 2, ((.1, 1.6, deep), (1.6, 3.1, deep), (3.1, y, deep)), 1.35, bar, .12)] + [on(N, 7.0, 13.0, .05, 4.5, "#2f3135", out=.05), on(N, 8.6, 11.4, .05, 3.6, "#1a1b1e", out=.07)]
    b += [q for s in (6.0, 14.0, 22.0, 30.0) for q in gate_panel(M, s - 2.0, s + 2.0, 4.2, "#6d7074", "#5a5d61")] + curtain(M, 31.6, 34.0, ((.1, 1.6, deep), (1.6, 3.1, deep), (3.1, 4.6, deep)), 1.2, bar, .12)
    rows = ((.15, 1.9, deep), (1.9, 3.7, deep), (3.7, 4.6, mint), (4.6, 6.6, blue), (6.6, 8.4, blue), (8.4, 9.0, mint))
    b += curtain(F, .1, 15.8, rows, 1.75, bar, .13) + curtain(L, 4.0, 15.6, rows, 1.3, bar, .13) + [on(L, .3, 3.9, 6.6, 8.6, "#5a5d62", out=.2, near=.14), on(L, 5.6, 7.6, .4, 3.9, "#7a7672", out=.2, near=.14), on(F, 5.4, 13.6, .3, 3.9, "#2b2c31", out=.2, near=.14)]
    b += [slab(65.4, 87.0, -2.6, -1.9, 9.1, 10.0, "#d9d8d4"), slab(65.4, 66.0, -1.95, 16.4, 9.1, 10.0, white), slab(86.4, 87.0, -1.95, 13.4, 9.1, 10.0, white), slab(68.7, 87.0, -2.0, .2, 9.55, 9.7, "#c9c7c0"), slab(68.6, 84.7, 0, 13.3, 9.4, 9.9, white)] + [slab(65.9, 68.8, d, d + .35, 9.2, 9.55, white) for d in (1.2, 4.8, 8.4, 12.0)] + [slab(84.6, 86.5, d, d + .35, 9.2, 9.55, white) for d in (1.2, 4.8, 8.4, 12.0)]
    b += curtain(((65.7, 23.9), (65.7, 13.1)), 6.0, 10.4, ((.1, 2.5, deep),), 1.1, bar, .1) + curtain(wall(2.3, 16.4, 63.4), .3, 2.1, ((.1, 2.6, deep),), .9, bar, .1) + [on(((63.4, 24.0), (63.4, 16.4)), .4, 7.2, 5.0, 5.9, "#9aa4a6", out=.0, near=-.05), on(((65.7, 23.9), (65.7, 13.1)), 0, 10.8, 7.7, 8.5, "#9a9c9e", out=.03)]
    S, P, Q = ((85.2, 23.9), (85.2, 72.6)), ((85.2, 72.6), (0, 72.6)), ((0, 72.6), (0, 23.9))
    b += [q for line, n in ((P, 85.2),) for k in range(int(n // 12)) for q in gate_panel(line, 4.0 + 12 * k, 8.0 + 12 * k, 4.2, "#6d7074", "#5a5d61")] + curtain(((84.6, 0), (84.6, 13.2)), .2, 13.0, rows, 1.6, bar, .13)
    b += [on(S, s, s + 1.1, .05, 2.15, "#5a5d61", out=.05) for s in (41.8, 45.2)] + [on(S, 5.7 * k, 5.7 * k + .03, 0, 10.2, "#74777b", out=.012) for k in range(1, 9)] + curtain(Q, 9.0, 47.0, ((3.3, 4.4, deep),), 2.4, bar, .1) + [on(Q, 4.6, 8.9, .05, 4.4, "#3f4246", out=.05)] + [on(Q, 5.7 * k, 5.7 * k + .03, 0, 6.9, "#74777b", out=.012) for k in range(1, 9)]
    b += [q for a, z in (((2.0, -7.6), (49.0, -7.6)), ((69.5, -7.6), (86.0, -7.6))) for q in net(a, z, "#2b2d30", high=1.6, gap=2.6, base=("#a8a6a0", .2), step=.24)] + gate((49.2, -7.6), (53.4, -5.4), 1.65, "#2b2d30", n=20) + [slab(0, 62.0, -7.4, 23.9, 0, .03, "#b0aba2"), slab(39.0, 41.4, 19.2, 20.6, 0, 1.7, "#8aa0a0"), slab(42.4, 45.0, 19.4, 20.8, 0, 1.9, "#b5895a"), slab(47.6, 50.4, 19.0, 20.4, 0, 1.8, "#8aa0a0"), slab(33.4, 36.0, 19.6, 21.0, 0, 1.6, "#8aa0a0")]
    sep("1223695602", "Fabryka ze szklanym biurowcem, ul. Produkcyjna 2", "a wide works hall of grey panels, its right part a storey higher with a ribbon of windows, and before it an office block of blue glass between black bars with a mint band half-way up, the whole edged by a white frame that stands off the corner on open beams. The far side is a blank wall with two small doors, the near one carries a level band of windows beside a gate. The back is guessed.",
        [22.9572480, 53.8255943], 85.2, 72.6, colors(ash, "#8a8d90", bar, "#6a6d70"), .05, b, cap=[2, 80, 30, 70], low=[(-1, 86.2, -1, 73.6, 0)], seen="the front and both sides")
    sep = houses(street("ulica Usługowa", "2024-09"))
    graphite, white, bar, sky, dusk = "#596067", "#e9e8e4", "#1e2125", "#4f6a8a", "#4a4e4c"
    n, d = 24.3, 13.3
    F, R, L, B = wall(n), side(n, d), left(d), ((n, d), (0, d))
    b = [slab(0, n, 0, d, 0, 7.5, graphite), slab(-.12, n + .12, -.14, d + .12, 7.5, 7.68, "#2b2f34"), slab(.2, n - .2, .2, d - .2, 7.45, 7.6, "#5a5d60")]
    b += [on(F, .6, n - .6, 2.55, 3.5, white, out=.1), on(F, .55, .8, 0, 6.15, white, out=.1), on(F, n - .8, n - .55, 0, 6.15, white, out=.1), on(F, .55, n - .55, 6.05, 6.2, white, out=.1)] + curtain(F, .8, n - .8, ((3.5, 5.55, sky), (5.55, 6.05, sky)), 1.88, bar, .1, .12) + curtain(F, .8, n - .8, ((.08, 2.55, dusk),), 1.88, bar, .1, .12) + leaf(F, 19.0, 1.8, .06, 2.3, bar, None, ((.05, .47, .06, .95), (.53, .95, .06, .95)))
    b = [dict(q, reach_m=[.12, .21]) if q.get("color") in (bar,) and q.get("shape") == "panel" and q["to_m"] == 2.3 else q for q in b]
    b += curtain(R, 8.9, 13.0, ((3.6, 5.0, sky), (5.0, 6.25, sky)), 1.02, bar, .1) + curtain(L, 1.0, 4.5, ((3.8, 5.1, sky), (5.1, 6.2, sky)), 1.17, bar, .1) + lit(R, [(9.65, 1.3, .1, 2.3, 2), (12.1, 1.3, .1, 2.3, 2)], bar, glass=sky) + lit(L, [(1.55, 1.0, .85, 2.5, 1), (4.05, 1.0, .85, 2.5, 1)], bar, glass=sky) + [slab(t - .16, t + .16, d + .1, d + .42, 3.0, y, "#c5cacd") for t, y in ((21.4, 9.2), (20.0, 9.0))] + [slab(t - .24, t + .24, d + .04, d + .48, y, y + .2, "#aab0b3") for t, y in ((21.4, 9.2), (20.0, 9.0))]
    b += [slab(-1.0, 27.0, -11.0, 0, 0, .04, "#8f9092")] + [slab(2.6 * k, 2.6 * k + .1, -8.4, -3.6, .04, .06, "#d9c98a") for k in range(1, 10)] + gate((26.0, 1.0), (29.6, 1.6), 1.7, bar, n=6) + gate((31.4, 1.8), (36.4, 2.2), 1.7, bar, n=8)
    sep("1223695600", "Pawilon z dwoma pasami szkła, ul. Składowa 20", "a new two-storey pavilion like a graphite box laid on its side: two bands of dark-framed glass across the whole front with a white strip between them, a glazed door at the right, a paved parking place before it. Either end has a broad window upstairs and two narrow ones below, the back two tall pipes of bright metal; the end to Składowa was still being plastered in September 2024. The sign is left out.",
        [22.9534313, 53.8254464], n, d, colors(graphite, "#5a5d60", bar, "#2b2f34"), .05, b, cap=[2, 22, 2, 11], low=[(-1, n + 1, -1, d + 1, 0)], seen="all four sides")


def spokojna(street):
    """The barn in the fields at Spokojna."""
    sep = houses(street("ulica Spokojna", "2013-05"))
    cream, joint, rust, zinc, ox, plank = "#d9d3c4", "#b8b1a0", "#9a5f4c", "#b0b0ac", "#7a3a34", "#6d625a"
    n, d = 32.7, 9.3
    F, R, L, B = wall(n), side(n, d), left(d), ((n, d), (0, d))
    b = [slab(0, n, 0, d, 0, 3.7, cream), across(0, n, [(0, 3.65), (d, 3.65), (d, 3.95), (4.65, 6.25), (0, 3.95)], cream)]
    for k, (a, z) in enumerate(((-.3, 3.4), (3.4, 7.2), (7.2, 11.0), (11.0, 14.6), (14.6, 18.0), (18.0, 21.2), (21.2, 26.2), (26.2, 33.0))):   # strips of sheet of unlike age
        c = (rust, "#a5806f", "#8f5a48", "#ab8a7a", "#94604e", "#a87e6c", zinc, ox)[k]
        b += [sheet(a, z, -.35, 4.65, 3.74, 6.36, c, over=0, thick=.1), sheet(a, z, 4.65, d + .35, 6.36, 3.74, c, over=0, thick=.1)]
    b += seams(-.3, 33.0, -.35, 4.65, 3.66, 6.28, "#8a6a5e", .62) + blockwork(F, .02, n - .02, 0, 3.7, joint, .28, .56) + blockwork(R, .02, d - .02, 0, 3.7, joint, .28, .56) + blockwork(L, .02, d - .02, 0, 3.7, joint, .28, .56)
    b += [on(F, a, z, .05, y, plank, out=.05, pattern="timber_upright") for a, z, y in ((4.15, 6.05, 3.4), (13.8, 17.25, 3.5), (26.5, 29.65, 2.15), (28.7, 29.7, 2.75, )[:3])] + [on(F, 28.7, 29.7, 2.75, 3.65, plank, out=.05, pattern="timber_upright")] + [on(F, 15.5, 15.55, .05, 3.5, "#4a423c", out=.065), on(F, 14.1, 17.0, 1.5, 1.62, "#5a5048", out=.07), on(F, 26.3, 30.2, 2.2, 2.38, "#b5a894", out=.07), on(F, 23.7, 25.4, 2.35, 2.5, "#b5a894", out=.07)] + lit(F, [(24.5, 1.25, 1.7, 2.3, 2), (31.3, 1.2, 1.75, 2.35, 2)], "#5f6a62", glass="#4f6468")
    b += lit(R, [(3.0, 1.1, 1.7, 2.3, 2), (6.4, 1.1, 1.7, 2.3, 2)], "#5f6a62") + [on(L, 4.45, 5.4, 3.95, 4.95, "#7a4f42", out=.04), on(L, 4.91, 4.95, 3.95, 4.95, "#4a322a", out=.055)] + lit(L, [(5.35, 1.15, .95, 2.1, 2)], "#7d7f7a", glass="#4f5654") + [on(L, 4.6, 6.1, 2.1, 2.28, "#b5a894", out=.03)] + lit(B, [(s, 1.2, 1.7, 2.3, 2) for s in (4.0, 10.0, 22.0, 28.0)], "#5f6a62") + [on(B, 14.6, 18.0, .05, 3.4, plank, out=.05, pattern="timber_upright")] + clump(33.6, 3.4, 2.8, 2.6, "#7a9a4a", "#c5cfa8")
    sep("978800771", "Stodoła w polach, ul. Spokojna", "a long barn of white silicate brick alone in a meadow, its roof laid in strips of rust, bare zinc and ox-red sheet, three pairs of weathered plank doors and two small windows. In the left gable a boarded hatch high up and a barred window below. In May 2013; the right end and the back are guessed.",
        [22.9352945, 53.8552986], n, d, colors(cream, rust, "#5f6a62", joint), .05, b, cap=[2, 30, 2, 7], low=[(-1, n + 1, -1, d + 1, 0)], seen="the front and the left gable")


def lasanek(street):
    """Two garages at Lasanek and the house at Sitowia 10."""
    sep = houses(street("ulica Lasanek", "2013-05"))
    peach, red, dark, brick, maroon = "#d9b79c", "#a8443e", "#3a302c", "#93503f", "#7a3a34"
    F, G, R, L, B = wall(8.0), wall(3.5, 1.5, 8.0), ((11.5, 1.5), (11.5, 6.0)), left(6.0), ((11.5, 6.0), (0, 6.0))
    b = [slab(0, 8.0, 0, 6.0, 0, 3.0, peach), slab(7.95, 11.5, 1.5, 6.0, 0, 2.6, peach), across(0, 8.0, [(0, 2.95), (6.0, 2.95), (6.0, 3.25), (3.0, 5.3), (0, 3.25)], peach), sheet(-.6, 8.5, -.6, 3.0, 2.9, 5.42, red, over=0, thick=.14), sheet(-.6, 8.5, 3.0, 6.6, 5.42, 2.9, red, over=0, thick=.14), slab(-.6, 8.5, -.7, -.58, 2.72, 2.95, dark)] + [tent([(8.0, .95), (12.1, .95), (12.1, 6.5), (8.0, 6.5)], [(8.0, 3.75), (9.4, 3.75)], 2.6, 4.0, maroon)]
    b += [q for s in (2.3, 5.75) for q in gate_panel(F, s - 1.2, s + 1.2, 2.2, dark, "#241d1b")] + [on(F, s - .08, s + .08, 2.5, 2.7, "#d5cfc0", out=.12) for s in (2.0, 5.9)] + [on(F, 0, 8.0, 0, .1, "#a08a78", out=.02)] + stack(7.6, 3.4, 4.9, 6.5, brick, .6, .55, cap="#7a4034", pattern="brick") + lit(G, [(1.9, 1.0, 1.0, 2.1, 2)], dark) + lit(B, [(3.0, 1.1, 1.0, 2.1, 2), (7.6, 1.1, 1.0, 2.1, 2)], dark) + lit(R, [(2.2, 1.0, 1.0, 2.1, 2)], dark) + lit(L, [(3.0, .7, 3.55, 4.35, 1)], dark) + pipes([(-.06, -.1)], 2.8, dark) + thujas((-.5, 7.4), (11.6, 7.4), 13, 1.0, 1.9)
    b += [slab(t - .3, t + .3, d - .3, d + .3, 0, 1.75, "#96503f", pattern="brick") for t, d in ((-1.0, -14.0), (6.6, -14.0), (8.7, -14.0))] + [slab(t - .4, t + .4, d - .4, d + .4, 1.75, 1.9, "#a58f84") for t, d in ((-1.0, -14.0), (6.6, -14.0), (8.7, -14.0))] + gate((-.7, -14.0), (2.75, -14.0), 1.65, maroon, n=22) + gate((2.85, -14.0), (6.3, -14.0), 1.65, maroon, n=22) + gate((6.95, -14.0), (8.35, -14.0), 1.65, maroon, n=9) + lane((9.0, -14.0), (17.6, -14.0), "iron", maroon, None, ("#a58a80", .3), 1.6, 2.9) + lane((-8.6, -14.0), (-1.3, -14.0), "iron", maroon, None, ("#a58a80", .3), 1.6, 2.4)
    b += [slab(-.6, 8.4, -13.8, 0, 0, .03, "#a89488")] + spruce(10.4, -2.6, 3.0, 5.6, "#3f5f48") + spruce(13.6, -7.0, 4.4, 8.6, "#5f7f88") + clump(9.4, -.4, 2.0, 2.4, "#6d9a4a", "#7aa856") + cypress(-1.4, 1.0, 1.3, 2.5, ("#a5a040", "#b5b04a", "#959036"))
    sep("978800790", "Garaż pod czerwoną dachówką, ul. Lasanek 11", "a peach-coloured double garage across the end of a paved drive, two dark doors and two lamps under a broad red tiled roof, a lower part with a hipped roof on the right; a maroon iron gate between brick piers and blue spruces before it. The back is guessed.",
        [22.9232335, 53.8658583], 11.5, 6.0, colors(peach, red, dark, "#a08a78", chimney=brick), .05, b, cap=[2, 6, 2, 4], low=[(-1, 12.5, -1, 7.0, 0)], seen="the front, the left gable and the roof from behind")
    lilac, tile, white, black = "#dcd4d2", "#4c4a4a", "#e6e4e2", "#2b2b2e"
    F, L, B = wall(6.5, .2), ((0, 9.4), (0, .2)), ((6.5, 9.4), (0, 9.4))
    b = [slab(0, 6.5, .2, 9.4, 0, 2.85, lilac), across(0, 6.5, [(.2, 2.8), (9.4, 2.8), (9.4, 2.85), (5.6, 4.9), (2.45, 4.9), (.2, 3.15)], lilac)]
    b += [sheet(-.1, 6.7, -.35, 2.6, 2.72, 5.0, tile, over=0, thick=.13), dict(sheet(-.1, 6.7, 2.6, 3.8, 5.0, 5.95, tile, over=0, thick=.13), ends_m=[[-.1, 6.7, 5.0, 5.13], [1.1, 6.7, 5.95, 6.08]]), dict(sheet(-.1, 6.7, 3.8, 5.47, 5.95, 5.0, tile, over=0, thick=.13), ends_m=[[1.1, 6.7, 5.95, 6.08], [-.1, 6.7, 5.0, 5.13]]), sheet(-.1, 6.7, 5.47, 9.8, 5.0, 2.55, tile, over=0, thick=.13), dict(pitch(-.3, 4.85, 1.12, 5.95, 2.6, 5.47, tile, .13), ends_m=[[2.45, 5.6, 4.85, 4.98], [3.78, 3.82, 5.95, 6.08]])]
    b += gate_panel(F, .6, 2.75, 2.15, white, "#cfccca") + gate_panel(F, 3.6, 5.9, 2.15, white, "#cfccca") + [on(F, 0, 6.5, 2.3, 2.42, "#cbc3c2", out=.05), on(F, 2.1, 2.35, 2.55, 2.7, black, out=.14)] + lit(L, [(5.0, .6, 3.3, 4.45, 1), (6.4, .6, 3.3, 4.45, 1), (2.2, .6, 1.2, 2.0, 1), (6.6, .7, .9, 2.05, 1)], "#c9c2b5") + lit(B, [(2.0, 1.0, .9, 2.1, 2), (4.6, 1.0, .9, 2.1, 2)], "#c9c2b5") + pipes([(-.05, .1)], 2.7, black) + [on(F, 0, .5, 2.45, 2.55, black, out=.05)]
    q0, q1, q2 = (-3.7, -6.9), (-2.4, -7.3), (.4, -7.4)
    b += [k for t, d in (q0, q1, q2) for k in (slab(t - .3, t + .3, d - .3, d + .3, 0, 1.75, lilac), tent([(t - .4, d - .4), (t + .4, d - .4), (t + .4, d + .4), (t - .4, d + .4)], [(t - .02, d), (t + .02, d)], 1.75, 2.0, "#cbbfbe"))] + gate((-3.4, -7.0), (-2.7, -7.2), 1.6, black, n=6) + gate((-2.1, -7.31), (.1, -7.39), 1.6, black, n=16)
    b += [k for i in range(5) for t, d in [(-3.8 - .12 * i, -4.6 + 2.3 * i)] for k in (slab(t - .2, t + .2, d - .2, d + .2, 0, 1.6, lilac), slab(t - .28, t + .28, d - .28, d + .28, 1.6, 1.72, "#cbbfbe"))] + [on(((-4.28, 4.6), (-3.7, -6.6)), 0, 11.2, .1, 1.35, "#b5a9a4", out=.05, near=-.05)] + [slab(-3.2, 6.4, -7.6, .1, 0, .03, "#a89a94")]
    sep("978800802", "Garaż przy domu z ostrołukowym oknem, ul. Lasanek 18", "the garage wing of the house beside it, in the same lilac-white plaster: two white sectional doors under a graphite sheet roof whose end peak is cut off, pairs of narrow windows in the gable. The back is guessed.",
        [22.9226386, 53.8665000], 6.5, 9.4, colors(lilac, tile, "#c9c2b5", "#8a7a76"), .05, b, cap=[1, 5, 2, 7], low=[(-1, 7.5, -1, 10.4, 0)], seen="the front and the gable")
    # Sitowia 10
    sep = houses(street("ulica Sitowia", "2013-05"))
    mist, leafg, plum, salmon, board, white, iron = "#dfe8d6", "#86c08c", "#5f2f3a", "#b5786a", "#7d4436", "#eef0ee", "#2f5a48"
    F, D, R, L, B, W = wall(10.1), wall(5.0, 1.5), side(10.1, 15.0), left(15.0), ((10.1, 15.0), (0, 15.0)), wall(4.6, 7.4, 10.1)
    b = [slab(5.05, 10.1, 0, 15.0, 0, 4.5, mist), slab(0, 5.1, 1.5, 15.0, 0, 4.5, leafg), slab(0, .3, 0, 15.0, 0, 4.4, mist), slab(0, 5.1, 0, 1.6, 0, .95, salmon), slab(0, 5.1, -.05, 1.6, .85, 1.0, "#d9d5cc"), slab(0, 5.1, -.05, 1.6, 3.35, 3.6, mist)]
    b += [body([(0, 4.45), (10.1, 4.45), (10.1, 4.5), (7.6, 6.7), (0, 4.5)], 1.5, 15.0, leafg), body([(5.05, 4.45), (10.1, 4.45), (10.1, 4.6), (5.05, 9.05)], 0, 15.0, mist), body([(0, 4.45), (5.05, 4.45), (5.05, 9.05), (0, 4.6)], 1.5, 15.0, leafg)]
    b += [pitch(-1.05, 3.72, 5.05, 9.15, -1.15, 15.6, plum, .15), pitch(5.05, 9.15, 11.15, 3.72, -1.15, 15.6, plum, .15), pitch(-1.1, 3.55, 5.05, 9.0, -1.25, -1.13, board, .24), pitch(5.05, 9.0, 11.2, 3.55, -1.25, -1.13, board, .24), face(wall(10.1, -1.05), [(1.55, 5.95), (8.55, 5.95), (5.05, 9.0)], board, out=.03, near=-.04, pattern="timber"), face(wall(10.1, -1.05), [(5.05, 6.75), (5.65, 7.45), (5.05, 8.15), (4.45, 7.45)], "#e8e8e4", out=.06)]
    b += foot((wall(5.05, 0, 5.05), R, L), .95, salmon, .03) + gate_panel(wall(5.05, 0, 5.05), 1.6, 3.65, 2.5, "#4a322c", "#3a2622") + [on(wall(5.05, 0, 5.05), a, z, y0, y1, leafg, out=.035) for a, z, y0, y1 in ((1.35, 1.6, 0, 2.75), (3.65, 3.9, 0, 2.75), (1.6, 3.65, 2.5, 2.75))] + lit(wall(5.05, 0, 5.05), [(2.2, 1.15, 4.4, 5.85, 2)], white, case=leafg, wide=.18)
    for y in (1.0, 3.6):                                                             # the two loggias
        b += grid(((.15, .05), (5.05, .05)), 0, 4.9, y, 1.0, "iron", iron) + lit(D, [(3.6, 1.0, y + .05, y + 2.05, 1), (1.95, 1.3, y + .7, y + 1.9, 2)], white)
    b += [slab(2.35, 2.5, .02, .17, .95, 3.4, "#2f3a34"), on(F, .5, 2.2, .1, .75, "#4a3a34", out=.02), on(F, 2.7, 4.7, .1, .75, "#4a3a34", out=.02)] + dish(-.55, .3, 3.2, .4, None, "#d5d8d8") + pipes([(10.2, -.1)], 3.9, "#4a322c") + lit(R, [(3.2, 1.55, 2.0, 3.25, 2)], white, case=leafg, wide=.18)
    b += [slab(10.0, 14.7, 7.4, 12.0, 0, 4.2, mist), across(10.0, 14.7, [(7.4, 4.15), (12.0, 4.15), (9.7, 7.3)], mist), sheet(7.0, 15.2, 6.2, 9.7, 3.9, 8.0, plum, over=0, thick=.14), sheet(7.0, 15.2, 9.7, 13.2, 8.0, 3.9, plum, over=0, thick=.14), slab(10.1, 14.9, 5.9, 7.4, .85, 1.0, "#d9d5cc"), slab(10.1, 14.9, 5.9, 7.4, 0, .85, salmon), slab(14.6, 14.75, 5.95, 6.1, 1.0, 4.0, "#2f3a34"), on(W, 0, 4.6, 1.0, 4.1, leafg, out=.03)] + grid(((10.1, 5.95), (14.9, 5.95)), 0, 4.8, 1.0, 1.0, "iron", iron) + leaf(W, 1.5, 1.0, 1.0, 3.1, white, white, ((.15, .85, .1, .95),)) + lit(W, [(3.2, 1.2, 1.9, 3.2, 2)], white) + stack(8.4, 9.7, 7.6, 9.3, "#8a4a3a", 1.0, .6, pattern="brick")
    b += [on(L, 0, 13.4, .95, 4.45, mist, out=.02)] + lit(L, [(6.8, 1.35, 1.6, 2.95, 2), (10.8, 1.35, 1.6, 2.95, 2)], white, case=leafg, wide=.18) + lit(L, [(s, .7, .2, .6, 1) for s in (5.0, 9.0, 12.0)], "#4a3a34") + flank(L, 8.0, 10.1, 3.4, 4.4, 4.75, 7.5, "#e6e9e5", "#dfe4e4", over=.3, out=-.05) + lit(((.0, 15.0), (.0, 0)), [(9.05, .95, 4.75, 5.3, 2)], white, out=.03)
    X = ((14.7, 7.4), (14.7, 12.0))                                                  # the end of the cross wing: a loggia under the same boarded peak
    b += [on(X, .5, 4.1, 3.2, 5.35, leafg, out=.03), slab(14.7, 15.5, 7.6, 11.8, 3.0, 3.2, mist), face(X, [(.75, 5.5), (3.85, 5.5), (2.3, 7.6)], board, out=.52, near=.44, pattern="timber"), face(X, [(2.3, 5.75), (2.75, 6.3), (2.3, 6.85), (1.85, 6.3)], "#e8e8e4", out=.55)] + grid(((15.45, 7.6), (15.45, 11.8)), 0, 4.2, 3.2, .95, "iron", iron) + leaf(X, 1.6, .95, 3.25, 5.2, white, white, ((.15, .85, .1, .95),)) + lit(B, [(2.6, 1.3, 2.0, 3.25, 2), (7.4, 1.3, 2.0, 3.25, 2), (5.0, 1.3, 5.2, 6.5, 2)], white, case=leafg, wide=.18)
    b += [slab(-1.0, 14.0, -8.0, 0, 0, .03, "#bdb8ae")] + bow_top((10.6, -11.8), (18.6, -10.6), "#2f2a2a", 1.5, 2.7) + lane((10.6, -11.8), (18.6, -10.6), "iron", "#2f2a2a", None, ("#8f4a3c", .15), 1.5, 2.7) + [slab(17.0, 17.5, -8.0, -7.5, 0, .1, "#8f4a3c")] + cypress(16.2, -4.4, 1.0, 2.6) + cypress(17.2, -5.2, 1.0, 2.3) + clump(15.4, -1.4, 2.0, 1.7, "#6d9a4a", "#e2e4d8")
    sep("978800701", "Dom z dwiema loggiami w szczycie, ul. Sitowia 10", "a house of pale green plaster on a salmon foot with a great gable to the street: its left half opens in two loggias one above the other with green walls and rails, the right one has the garage door edged in green, and high above them hangs a triangle of brown boards with a white diamond; plum-red tiles, a cross wing on the right with a porch and at its end a loggia under the same boarded peak; on the left slope a pointed dormer of white sheet. The back is guessed.",
        [22.9197798, 53.8646930], 10.1, 15.0, colors(mist, plum, white, salmon, chimney="#8a4a3a"), .05, b, cap=[2, 8, 3, 13], low=[(-1, 11.1, -1, 16.0, 0)], seen="the gable and both sides")


def plazowa(street):
    """The house at Plażowa 7 and two at Ciepła."""
    sep = houses(street("ulica Plażowa", "2012-07"))
    cream, tile, fascia, oak, slab_, black, brick = "#e0d5c0", "#8a4238", "#6a2f2a", "#6a4028", "#a59f94", "#26262a", "#9a5042"
    F, G, H, L, R, B = wall(5.4, 0, 3.3), wall(3.3, 1.0), wall(3.3, 1.0, 8.7), ((0, 8.5), (0, 1.0)), ((12.0, 1.0), (12.0, 9.3)), ((12.0, 8.9), (0, 8.9))
    b = [slab(0, 12.0, 1.0, 9.0, 0, 3.1, cream), slab(3.3, 8.7, 0, 1.2, 0, 4.0, cream), slab(3.3, 8.7, 8.8, 10.35, 0, 3.9, cream), across(0, 12.0, [(1.0, 3.05), (9.0, 3.05), (9.0, 3.95), (5.1, 8.25), (1.0, 3.95)], cream)]
    b += [sheet(a, z, d, 5.1, 3.0 + 1.06 * (d - .2), 8.35, tile, over=0, thick=.14) for a, z, d in ((-.75, 3.2, .2), (3.2, 8.8, 1.45), (8.8, 12.75, .2))] + [sheet(-.75, 12.75, 5.1, 9.9, 8.35, 3.2, tile, over=0, thick=.14)] + gablet(3.3, 8.7, 0, 4.4, 3.2, 4.45, 7.6, cream, tile, over=.75, out=.85) + rear(3.3, 8.7, 5.6, 10.3, 3.2, 4.45, 7.4, cream, tile, over=.6, out=.6)
    b += [pitch(2.55, 3.5, 6.0, 7.52, -.95, -.83, fascia, .24), pitch(6.0, 7.52, 9.45, 3.5, -.95, -.83, fascia, .24)] + [slab(a, z, .08, .2, 2.88, 3.08, fascia) for a, z in ((-.75, 3.2), (8.8, 12.75))]
    b += lit(F, [(1.7, .72, 3.2, 5.1, 1), (3.7, .72, 3.2, 5.1, 1)], oak, glass="#5a666e") + [slab(4.0, 8.5, -.85, 0, 2.7, 3.0, slab_)] + leaf(F, 1.8, 1.0, .12, 2.15, "#a5622e", oak, ((.66, .82, .1, .95),)) + lit(G, [(1.63, 1.05, .95, 2.25, 1)], oak) + lit(H, [(1.7, 1.05, .95, 2.25, 1)], oak) + foot((G, H, L, R), .28, brick, .025) + [slab(4.2, 6.2, -1.2, 0, 0, .14, "#b5b0a6")]
    b += stack(9.2, 6.0, 7.4, 8.9, brick, .7, .5, pattern="brick") + [pitch(-1.6, .1, -.6, 2.95, .1, .22, "#8f969a", .12), pitch(12.6, 2.95, 13.6, .1, .1, .22, "#8f969a", .12)] + lit(L, [(3.6, 1.3, .95, 2.25, 2), (3.9, 1.2, 4.2, 5.5, 2)], oak) + lit(R, [(4.0, 1.3, .95, 2.25, 2), (4.1, 1.2, 4.2, 5.5, 2)], oak) + lit(B, [(1.7, 1.2, .95, 2.25, 2), (10.2, 1.2, .95, 2.25, 2)], oak) + lit(((8.7, 10.35), (3.3, 10.35)), [(2.7, 2.4, .15, 2.3, 3), (2.7, 1.6, 4.0, 5.4, 2)], oak)
    b += bow_top((-8.0, -9.4), (9.8, -9.4), black, 1.55, 3.55) + lane((-8.0, -9.4), (9.8, -9.4), "iron", black, None, None, 1.6, 3.55) + [on(((-8.0, -9.4), (9.8, -9.4)), 0, 17.8, 0, .42, brick, out=.14, near=-.14, pattern="brick")] + gate((10.0, -9.4), (13.4, -9.4), 1.7, black, n=22) + [slab(t - .1, t + .1, -9.5, -9.3, 0, 1.85, black) for t in (-8.0, -.9, 6.2, 9.9, 13.5)] + [slab(-9.6, -8.4, -9.4, -8.9, 0, 1.2, "#c5c8c6")]
    b += [q for t, d, w, h in ((-7.4, -3.0, 4.2, 6.6), (-9.6, 1.4, 4.4, 7.4)) for q in tree(t, d, w, .4, h, ("#3f5f3c", "#4a6c46", "#365434"))]
    sep("978800643", "Dom z ostrym szczytem pośrodku, ul. Plażowa 7", "a cream house under red-brown tiles with a steep gable standing out in the middle: two tall narrow windows over a bare concrete ledge, an oak-coloured door below, one square window on either side, sheet pipes still propped at the corners; a black iron fence in waves on a brick foot. As it stood in July 2012; the back is guessed.",
        [22.9208500, 53.8677704], 12.0, 10.4, colors(cream, tile, oak, brick, chimney=brick), .05, b, cap=[2, 10, 2, 8], low=[(-1, 13.0, -1, 11.4, 0)], seen="the front")
    sep = houses(street("ulica Ciepła", "2012-07"))
    siding, slate, white, red, stone, brick = "#bdb0a4", "#4a525c", "#e6e4de", "#9a3a2c", "#b59a8c", "#7d4a3c"
    F, G, H, L, R, B = wall(4.7, 0, 4.9), wall(4.9, 3.0), wall(4.8, 3.0, 9.6), ((0, 13.6), (0, 3.0)), ((14.4, 3.0), (14.4, 11.1)), ((8.8, 13.6), (0, 13.6))
    b = [slab(0, 14.4, 3.0, 11.1, .6, 6.5, siding, pattern="timber"), slab(0, 8.8, 11.0, 13.6, .6, 6.5, siding, pattern="timber"), slab(4.9, 9.6, 0, 3.1, 3.3, 6.5, siding, pattern="timber"), slab(8.35, 9.6, 0, 3.1, .6, 3.4, siding, pattern="timber"), slab(0, 14.4, 3.0, 11.1, 0, .62, "#a5a098"), slab(4.9, 9.6, 0, 3.1, 0, .85, "#a5a098")]
    b += [across(0, 14.4, [(3.0, 6.45), (11.1, 6.45), (11.1, 6.7), (7.05, 9.7), (3.0, 6.7)], siding, pattern="timber"), sheet(-.4, 14.9, 2.4, 7.05, 6.32, 9.85, slate, over=0, thick=.14), sheet(-.4, 14.9, 7.05, 11.7, 9.85, 6.32, slate, over=0, thick=.14), sheet(-.3, 9.2, 11.1, 14.0, 7.0, 6.45, slate, over=0, thick=.12)] + gablet(4.9, 9.6, 0, 6.4, 6.4, 6.55, 8.95, siding, slate, over=.45, out=.45)
    b += lit(F, [(2.3, .75, 7.05, 7.75, 1), (2.3, 1.2, 4.3, 5.6, 2)], white, glass="#8f9ca4") + [slab(5.0, 8.35, 2.9, 3.05, .85, 3.3, white), sheet(4.6, 8.6, -.6, .1, 3.0, 3.45, slate, over=0, thick=.08), slab(8.15, 8.32, .02, .19, .85, 3.3, white), slab(4.92, 5.09, .02, .19, .85, 3.3, white)] + leaf(wall(3.35, 2.9, 5.0), 2.15, .95, .9, 3.0, red, white) + [on(wall(3.35, 2.9, 5.0), .3, 1.3, 1.8, 3.0, "#d5cfc4", out=.05)] + steps(7.0, 9.0, -2.0, 0, .85, 5, stone)
    b += lit(G, [(1.9, 1.3, 1.6, 3.0, 2), (3.6, 1.2, 1.7, 3.1, 2), (2.4, 1.3, 4.4, 5.7, 2)], white, glass="#8f9ca4") + lit(H, [(2.6, 1.3, 1.7, 3.1, 2), (2.6, 1.3, 4.4, 5.7, 2)], white, glass="#8f9ca4") + stack(5.4, 6.8, 9.2, 10.6, brick, 1.0, .7, pattern="brick") + stack(9.4, 7.2, 9.2, 10.5, brick, .9, .7, pattern="brick") + pipes([(4.8, 2.9), (.05, 2.9)], 6.3, "#3f454c")
    b += [slab(14.3, 16.0, 4.4, 8.6, 3.7, 3.9, "#6a4a3c")] + grid(((15.95, 4.4), (15.95, 8.6)), 0, 4.2, 3.9, 1.0, "boards", "#6a4436") + [slab(15.8, 15.95, d, d + .15, 0, 3.7, "#6a4436") for d in (4.5, 8.3)] + lit(R, [(3.4, 1.0, 3.95, 5.9, 2), (2.0, 1.2, 1.7, 3.0, 2), (6.0, 1.2, 1.7, 3.0, 2)], white) + lit(L, [(6.6, 1.45, 7.0, 8.4, 2), (4.7, 1.2, 4.6, 6.0, 2), (8.45, 1.6, 4.6, 6.0, 2), (4.75, 1.2, 1.9, 3.25, 2), (8.45, 1.6, 1.9, 3.25, 2)], white) + lit(B, [(1.85, 1.75, 1.8, 3.1, 2), (1.85, 1.75, 4.6, 5.95, 2), (6.35, 1.4, 5.05, 5.75, 1), (6.35, 1.3, 1.8, 3.1, 2)], white)
    b += [sheet(9.2, 14.9, 11.1, 14.0, 7.0, 6.45, slate, over=0, thick=.12), slab(8.8, 14.4, 11.1, 13.6, 3.4, 3.62, "#6a4a3c"), slab(14.2, 14.35, 13.4, 13.55, 0, 6.5, "#5f4338"), sheet(4.4, 5.2, 9.0, 10.0, 8.53, 7.77, "#aab6be", over=0, thick=.06)] + grid(((14.35, 13.55), (8.8, 13.55)), 0, 5.5, 3.62, 1.0, "boards", "#5f4338")
    b += [q for t, d, w in ((3.6, -6.4, 3.0), (8.0, -6.8, 3.4)) for q in tree(t, d, w, 3.4, 6.8, ("#5d7a40", "#6b8a4a", "#7a8a48"), "#7a6a5a")] + tree(-4.0, -5.0, 5.0, 3.6, 10.6, ("#3f5f3c", "#4a6c46", "#365434"), "#8a5a44") + [q for t, d, w, h, c in ((2.6, -1.4, 2.0, 1.6, "#6d9a40"), (.8, -.6, 1.6, 1.3, "#5d7a40"), (10.8, -.4, 2.0, 2.2, "#4a7040"), (5.4, -3.2, 1.8, 1.2, "#6a8a4a")) for q in clump(t, d, w, h, c)] + spruce(4.7, -2.0, 1.5, 2.5, "#7f9aa0") + spruce(12.6, .4, 1.4, 3.4, "#4a6f48") + spruce(15.4, .8, 1.6, 3.9, "#4a6f48")
    b += logs(-8.0, -3.6, 4.6, 1.7, 15) + [slab(-8.3, -4.6, 4.5, 5.7, 1.7, 1.85, "#3a6aa5")]
    sep("978800719", "Wysoki dom za przyciętymi lipami, ul. Ciepła 1", "a tall house clad in pale level siding under a slate-coloured roof: a bay with its own small gable in the middle, below it an open porch with white posts and a red door at the head of pink stone steps, two pollarded limes before it. Behind, the roof runs on over a deep balcony at the corner. The trees hide part of the windows of the front, which are guessed after those that show; so is the right side.",
        [22.9189562, 53.8661191], 14.4, 13.6, colors(siding, slate, white, "#a5a098", chimney=brick), .05, b, cap=[2, 12, 4, 10], low=[(-1, 15.4, -1, 14.6, 0)], seen="the front, the left gable and the back")
    vanilla, brown, brick, dark, foot_ = "#dfd0a2", "#4f4348", "#96503e", "#3f2b26", "#9a5a4c"
    F, M, N, L, R, B = wall(3.8, 0, 13.2), wall(5.0, 1.2, 8.2), wall(4.2, 1.2, 17.0), ((6.8, 9.6), (6.8, 1.4)), ((21.2, 1.2), (21.2, 9.6)), ((21.2, 9.6), (6.8, 9.6))
    b = [slab(8.2, 21.2, 1.2, 9.6, 0, 3.4, vanilla), slab(6.6, 8.3, 3.6, 9.6, 0, 3.1, vanilla), slab(13.2, 17.0, 0, 1.4, 0, 5.0, vanilla), slab(10.9, 18.0, 9.5, 11.6, 0, 3.4, vanilla)] + hips(6.6, 21.4, 1.2, 9.7, 3.95, 7.75, brown, over=.6) + hips(6.6, 12.4, 1.3, 9.4, 3.95, 6.55, brown, over=.6) + hips(16.4, 21.4, 1.3, 9.4, 3.95, 6.3, brown, over=.6) + [tent([(12.65, -.6), (17.55, -.6), (17.55, 5.0), (12.65, 5.0)], [(15.1, .7), (15.1, 5.0)], 4.75, 6.9, brown)]
    b += [on(F, 0, 3.8, .3, 3.0, brick, out=.03, pattern="brick")] + arched(F, 1.9, 1.45, 3.5, 4.75, dark, across=2) + lit(F, [(1.9, 1.35, .45, 2.4, 2)], dark) + lit(N, [(1.7, 1.15, 1.35, 2.4, 2)], dark) + foot((F, M, N, L, R), .35, foot_, .04) + [skylight(t, 2.2, (.6, 3.45), (5.4, 7.75), "#b9c4cc")[i] for t in (9.6, 19.0) for i in range(1)] + stack(11.0, 5.6, 6.4, 8.2, "#c08a4a", .7, .6, pattern="brick") + [slab(12.0, 14.8, -1.8, 0, 0, .3, foot_)]
    b += [slab(6.65, 6.95, 1.45, 1.75, 0, 2.9, brick), slab(21.5, 21.8, 1.3, 1.6, 0, 2.9, brick), slab(6.6, 8.2, 1.4, 3.6, 0, .3, foot_)] + leaf(((8.2, 3.6), (8.2, 1.2)), 1.2, 1.0, .3, 2.5, dark, dark) + lit(((6.6, 9.6), (6.6, 3.6)), [(3.0, 1.2, 1.35, 2.5, 2)], dark) + lit(R, [(2.4, 1.2, 1.35, 2.5, 2), (6.0, 1.2, 1.35, 2.5, 2)], dark) + lit(B, [(2.0, 1.2, 1.35, 2.5, 2), (12.4, 1.2, 1.35, 2.5, 2)], dark) + lit(((18.0, 11.6), (10.9, 11.6)), [(3.5, 2.6, .35, 2.5, 3)], dark)
    b += [slab(.1, 6.5, 1.1, 7.7, 0, 2.7, vanilla)] + hips(.1, 6.5, 1.1, 7.7, 3.1, 5.2, brown, over=.5) + gate_panel(wall(6.4, 1.1, .1), 1.7, 4.7, 2.2, dark, "#2b1d1a") + pipes([(13.1, 1.1), (17.1, 1.1)], 3.3, dark)
    b += net((4.0, -5.4), (23.6, -5.4), "#4a4a46", high=1.2, gap=3.2) + [slab(t - .22, t + .22, d - .22, d + .22, 0, 1.3, "#c09a5a", pattern="brick") for t, d in ((24.0, -5.4), (26.6, -4.2), (29.2, -3.0), (31.8, -1.8))] + [q for t in (8.6, 11.8, 15.4, 18.4, 21.6) for q in spruce(t, -3.6, .8, 1.5, "#5f7f6a")] + [q for t in (17.8, 19.2, 20.6) for q in clump(t, -1.4, 1.3, .5, "#c5803a", "#b5a03a")] + clump(9.4, -.4, 1.6, 1.4, "#d9d5b5", "#6d9a4a")
    sep("978800698", "Willa z półokrągłym oknem, ul. Ciepła", "a vanilla-coloured villa under a many-sided roof of dark brown tiles: a bay with a clipped roof and a round-headed window stands out before the middle, its ground floor faced with red brick; roof windows either side, a brick chimney, a low wire fence and young spruces. In July 2012; the garage wing on the left is newer than the picture and guessed from the aerial one, as are the sides and the back.",
        [22.9183201, 53.8661865], 21.8, 11.6, colors(vanilla, brown, dark, foot_, chimney="#c08a4a"), .05, b, cap=[9, 20, 3, 8], low=[(-1, 22.8, -1, 12.6, 0)], seen="the front from afar")


def guzia(street):
    """Two halls seen from Guzia."""
    sep = houses(street("ulica Guzia", "2017-09"))
    silver, lead, sheet_, coal, crate = "#c0c3c8", "#7f8288", "#a9adb2", "#3f4247", "#9a9a96"
    n, d = 46.9, 18.0
    F, G, R, L, B = wall(36.2, 0, 10.7), wall(10.7), side(n, d), left(d), ((n, d), (0, d))
    b = [slab(10.7, n, 0, d, 0, 5.6, silver), slab(0, 10.8, 0, d, 0, 4.8, lead), across(10.7, n, [(0, 5.55), (d, 5.55), (d, 5.75), (9.0, 7.9), (0, 5.75)], silver), across(0, 10.7, [(0, 4.75), (d, 4.75), (d, 4.95), (9.0, 6.75), (0, 4.95)], lead)]
    b += [sheet(10.5, n + .35, -.35, 9.0, 5.68, 8.05, sheet_, over=0, thick=.13), sheet(10.5, n + .35, 9.0, d + .35, 8.05, 5.68, sheet_, over=0, thick=.13), sheet(-.35, 10.6, -.35, 9.0, 4.88, 6.88, sheet_, over=0, thick=.13), sheet(-.35, 10.6, 9.0, d + .35, 6.88, 4.88, sheet_, over=0, thick=.13)] + seams(10.6, n + .3, -.35, 9.0, 5.6, 7.97, "#94999f", 1.1) + seams(-.3, 10.5, -.35, 9.0, 4.8, 6.8, "#94999f", 1.1)
    b += [q for a, z in ((.8, 4.8), (12.8, 16.8), (18.0, 23.4)) for q in (*gate_panel(F, a, z, 4.4, coal, "#2f3237", 6), on(F, a + .15, z - .15, 1.95, 2.55, "#b9c0c4", out=.075))] + lit(F, [(33.5, 1.5, 2.3, 3.2, 2)], coal) + lit(G, [(2.45, 1.15, 1.2, 2.55, 2), (8.6, 1.15, 1.2, 2.55, 2)], "#5a3f34") + leaf(G, 5.6, 1.05, .1, 2.45, "#6a4030", "#4f3228", ((.2, .8, .45, .92),)) + [on(F, 5.0 * k, 5.0 * k + .04, 0, 5.6, "#aeb1b6", out=.015) for k in range(1, 8)] + lit(R, [(4.5, 1.5, 2.3, 3.2, 2), (13.5, 1.5, 2.3, 3.2, 2)], coal) + lit(L, [(4.5, 1.4, 1.2, 2.5, 2), (9.0, 1.4, 1.2, 2.5, 2), (13.5, 1.4, 1.2, 2.5, 2)], coal) + [q for s in (6.0, 18.0, 30.0) for q in gate_panel(B, s, s + 4.0, 4.0, "#8f949a", "#7a7f85")]
    b += [q for k in range(9) for t in [6.0 + 3.0 * k] for h in [(2.0, 2.0, 2.0, 1.4, 2.0, 2.0, 1.4, 2.0, 2.0)[k]] for q in (slab(t, t + 2.4, -21.4, -20.2, .12, h, crate, pattern="brick"), slab(t, t + 2.4, -21.4, -20.2, 0, .12, "#8a6a4a"))] + net((-8.0, -15.9), (24.0, -32.6), "#7f858a", high=1.6, gap=2.6, base=("#a8a6a0", .25), step=.4) + [slab(-6.0, n, -19.6, 0, 0, .03, "#a5a19a")]
    sep("737421705", "Skład budowlany, ul. Włościańska 22", "the store of a building yard: a long hall of silver panels under a shallow sheet gable with three tall dark gates, each with a strip of panes, a lower lead-grey office at its left end, pallets of concrete blocks before it behind a wire fence. In September 2017; the ends and the back are guessed.",
        [22.9591263, 53.8411040], n, d, colors(silver, sheet_, coal, lead), .05, b, cap=[12, 45, 2, 16], low=[(-1, n + 1, -1, d + 1, 0)], seen="the front")
    panel, seam, dun, rim, steel = "#a9aeb6", "#989da5", "#7a7470", "#8a8f96", "#8f979c"
    F, C, R, B, L = wall(91.9), ((91.9, 0), (98.2, 4.8)), ((98.2, 4.8), (98.2, 43.6)), ((98.2, 43.6), (0, 43.6)), left(43.6)
    b = [prism([(49.8, 0), (91.9, 0), (98.2, 4.8), (98.2, 43.6), (49.8, 43.6)], 0, 5.75, panel), slab(0, 49.9, 0, 43.6, 0, 7.9, panel), prism([(49.8, -.1), (91.95, -.1), (98.32, 4.75), (98.32, 43.7), (49.8, 43.7)], 5.75, 5.92, rim), slab(-.1, 49.95, -.1, 43.7, 7.9, 8.08, rim)]
    b += [on(F, 5.7 * k, 5.7 * k + .05, 0, 7.9 if 5.7 * k < 49.8 else 5.75, seam, out=.015) for k in range(1, 17)] + joints(F, 0, 91.9, [1.15 * k for k in range(1, 5)], seam, .012, .03) + [on(F, 84.4, 91.9, .1, 5.75, dun, out=.03), on(F, 80.6, 83.0, .05, 2.6, "#5a6a4a", out=.05), on(C, 0, 7.9, 0, 5.75, "#d9d8d2", out=.02)] + [on(F, s - .3, s + .3, 5.0, 5.2, "#3a3d40", out=.4, near=.1) for s in (12.0, 28.0, 60.0, 74.0)]
    b += [slab(40.0, 47.0, -2.6, -.02, 1.2, 1.35, steel)] + grid(((40.0, -2.55), (47.0, -2.55)), 0, 7.0, 1.35, 1.0, "iron", steel) + flight(50.6, 47.0, .1, 1.35, -2.6, -1.3, steel, 7, steel) + leaf(F, 44.0, 1.2, 1.35, 3.5, "#c5c8c8", steel) + [q for s in (32.0, 36.4) for q in gate_panel(F, s, s + 3.2, 3.6, "#c9cccf", "#b0b4b8")] + [slab(20.0, 26.0, 20.0, 30.0, 7.9, 9.6, "#a89a8c"), slab(60.0, 63.0, 16.0, 19.0, 5.8, 7.2, steel), slab(68.0, 69.4, 24.0, 25.4, 5.8, 7.0, steel)] + [slab(66.0 + 2.0 * k, 67.2 + 2.0 * k, -1.6, -.4, .02, .9, "#8a6a4a") for k in range(3)]
    clinker, glassy, louvre = "#4f403c", "#5f6f78", "#b5b9bb"                        # the shop front: glass between fields of dark clinker, a dark band along the taller half
    b += [on(B, 27.0, 59.4, 0, 6.0, clinker, out=.03, pattern="brick"), on(B, 33.4, 56.0, .05, 3.15, glassy, out=.09), on(B, 33.2, 48.3, 3.6, 5.95, "#8f8a86", out=.3), on(B, 48.8, 54.0, 3.9, 6.0, louvre, out=.12), on(B, 33.2, 56.2, 3.15, 3.55, "#7d8286", out=.35), on(B, 48.3, 98.2, 6.05, 7.9, "#3a3d43", out=.04), on(B, 92.6, 98.2, 0, 6.1, "#3a3d43", out=.04), on(B, 48.0, 48.35, 0, 7.9, "#3a3d43", out=.05)]
    b += [on(B, 33.4 + 1.33 * k - .05, 33.4 + 1.33 * k + .05, .05, 3.15, "#d9dcdc", out=.13, near=.09) for k in range(18)] + [on(B, s, s + 2.2, .05, 2.4, "#2f3438", out=.11) for s in (38.4, 50.6)] + [on(B, 48.8 + .4 * k, 48.86 + .4 * k, 3.9, 6.0, "#9da2a5", out=.14) for k in range(1, 13)] + [on(B, 1.0 + 5.2 * k, 1.05 + 5.2 * k, 0, 5.75, seam, out=.02) for k in range(5)] + [on(B, 64.5 + 5.6 * k, 64.55 + 5.6 * k, 0, 6.05, seam, out=.02) for k in range(5)]
    b += curtain(B, 71.0, 75.6, ((1.5, 4.0, glassy),), 1.55, "#3a3d43", .1) + [on(R, 5.0 * k, 5.0 * k + .05, 0, 5.75, seam, out=.015) for k in range(1, 8)] + [on(R, 0, .45, 0, 5.75, "#3a3d42", out=.03)]
    b += [slab(37.0, 43.0, 48.6, 48.7, .1, 2.0, "#9fb0bc"), slab(37.0, 43.0, 51.6, 51.7, .1, 2.0, "#9fb0bc"), sheet(36.8, 43.2, 48.4, 51.9, 2.0, 2.3, "#c9d2d6", over=0, thick=.06), slab(-2.0, 100.0, 43.7, 62.0, 0, .03, "#a59d96")]
    b += [q for s in (12.0, 22.0) for q in gate_panel(L, s, s + 4.0, 4.2, "#c9cccf", "#b0b4b8")]
    b += [slab(-2.0, 100.0, -9.0, 0, 0, .03, "#8f8f90")] + [q for t, w in ((85.0, 3.6), (93.6, 2.8)) for q in tree(t, -5.4, w, 1.4, 4.6, ("#b5663f", "#8f9a48", "#c5804a"), "#8a7a6a")]
    sep("737421702", "Hala handlowa, ul. Mazurska 21", "a great shop hall of light grey panels seen from its delivery side: the left part taller, a steel landing with a stair and dock doors, a dun field with a green door near the corner, which is cut off. To Mazurska it turns a shop front of glass between fields of dark clinker, a dark band along the taller half, a shelter for trolleys before it. The delivery side in September 2017, the shop front in September 2024; the signs and flags are left out and the far left end is guessed.",
        [22.9586171, 53.8418951], 98.3, 43.6, colors(panel, "#8f9399", steel, rim), .05, b, cap=[3, 90, 3, 40], low=[(-1, 99.3, -1, 44.6, 0)], seen="the delivery side, the cut corner and the shop front")


DATES.update({
    "440049515": (2010, 2012, "right half of a new pair, rendered grey in July 2012"),
    "440049511": (2010, 2013, "left half of the pair, still bare blocks in July 2012"),
})


def kamienna(street):
    """The pair at Kamienna 47 and 49, the one half a mirror of the other."""
    sep = houses(street("ulica Kamienna", "2012-07"))
    grey, shingle, board, pine, oak = "#aba69b", "#6b4a42", "#5a4a42", "#8a6038", "#7a4230"
    n, d = 11.5, 10.9

    def half(way, name, what, anchor, n, front, other, note):
        """The half with its gable at the left: a steep cross gable, a lower garage part beside it that ends at the party wall."""
        G, H, Y, L, B = wall(6.8, 0, .8), wall(n - 7.6, 1.2, 7.6), ((7.6, 0), (7.6, 1.2)), ((.8, 10.9), (.8, 0)), ((n, d), (0, d))
        b = [slab(.8, 7.6, 0, d, 0, 3.9, grey), slab(7.5, n, 1.2, 9.6, 0, 3.2, grey), body([(.8, 3.85), (7.6, 3.85), (7.6, 4.25), (4.2, 7.35), (.8, 4.25)], 0, d, grey), across(7.5, n, [(1.2, 3.15), (9.6, 3.15), (9.6, 3.35), (5.2, 6.5), (1.2, 3.7)], grey)]
        b += [pitch(-.05, 3.55, 4.2, 7.42, -1.0, d + .6, shingle, .14), pitch(4.2, 7.42, 8.45, 3.55, -1.0, d + .6, shingle, .14), pitch(-.05, 3.44, 4.2, 7.31, -1.08, -.98, board, .26), pitch(4.2, 7.31, 8.45, 3.44, -1.08, -.98, board, .26), sheet(4.4, n, .55, 5.2, 3.3, 6.6, shingle, over=0, thick=.14), sheet(4.4, n, 5.2, 10.2, 6.6, 3.05, shingle, over=0, thick=.14), slab(8.2, n, .45, .57, 3.15, 3.36, "#33302e")]
        q = wall(6.8, -.95, .8)                                                     # the open timber truss in the peak
        b += [on(q, 1.7, 5.1, 5.35, 5.5, pine, out=.06, near=-.06), on(q, 3.33, 3.47, 4.9, 7.3, pine, out=.05, near=-.05), face(q, [(3.35, 5.6), (3.45, 5.6), (2.35, 6.45), (2.25, 6.4)], pine, out=.04, near=-.04), face(q, [(3.35, 5.6), (3.45, 5.6), (4.55, 6.4), (4.45, 6.45)], pine, out=.04, near=-.04)]
        b += front(G) + gate_panel(H, .55, 3.15, 2.35, oak, "#5f3224") + stack(9.6, 5.6, 6.2, 7.5, "#4a4442", .3, .3) + pipes([(7.75, 1.1)], 3.4, "#33302e") + skylight(9.2, 2.2, (.55, 3.3), (5.2, 6.6), "#aab4ba") + foot((G, H, Y, L), .2, "#8f8a80", .02)
        b += lit(L, [(3.4, 1.2, 1.0, 2.4, 2), (7.6, 1.2, 1.0, 2.4, 2)], oak) + lit(B, [(1.9, 1.4, 1.0, 2.4, 2), (7.3, 1.4, 1.0, 2.4, 2), (7.3, 1.2, 4.3, 5.7, 2)], oak) + [slab(-1.0, n, -8.0, 1.2, 0, .03, "#8a8782")]
        sep(way, name, what, anchor, n, d, colors(grey, shingle, oak, "#8f8a80"), .05, b, cap=[2, 9, 2, 8], low=[(-1, n + 1, -1, d + 1, 0)], seen="the yard side", mirror=other)

    def forty_nine(G):
        return leaf(G, 3.0, 1.0, .15, 2.35, oak, "#5f3224", ((.3, .7, .4, .9),)) + lit(G, [(5.7, .4, .9, 2.4, 1), (2.6, 1.0, 3.75, 5.0, 1), (4.3, 1.0, 3.75, 5.0, 1)], oak) + [pitch(2.4, 2.75, 3.8, 3.55, -1.2, 0, shingle, .1), pitch(3.8, 3.55, 5.2, 2.75, -1.2, 0, shingle, .1)] + pots(2.0, 3.0, -.5, .1, 3, "#b8403c") + pots(4.9, 6.4, -.6, .1, 4, "#c05a70") + [slab(4.9, 6.4, -.8, -.4, 0, .35, "#b5702f")]

    def forty_seven(G):
        return lit(G, [(1.7, 2.1, .85, 2.35, 2), (6.2, .4, .85, 2.35, 1), (2.4, 1.3, 3.65, 5.1, 1), (4.6, .85, 3.75, 4.95, 1)], oak) + leaf(G, 4.5, 1.05, .1, 2.3, "#e2e0d8", "#c5b8a0")
    half("440049515", "Bliźniak pod gontem, ul. Kamienna 49", "the half of a new pair in bare grey render under brown shingles: a steep gable with an open timber truss in its peak and a wide boarded overhang, a door under a little shingled hood with flower boxes, and beside it a lower part with an oak-coloured garage door. The sides and the back are guessed.",
         [22.9517518, 53.8485429], 11.5, forty_nine, False, "")
    half("440049511", "Lewa połowa bliźniaka, ul. Kamienna 47", "the other half of the pair, its mirror image: the same steep gable with a broad brown window, a door and two windows above. In July 2012 its walls were still of bare white blocks; the grey render is guessed after the half beside it, and so are the sides and the back.",
         [22.9516347, 53.8484649], 11.7, forty_seven, True, "")


# Walls away from the front that no picture shows: guessed windows, as (wall, places along it, heights of the rows).
BACKS = {
    "439594658": [(((8.8, 5.8), (4.1, 5.8)), (2.3,), ((.8, 1.9),)), (((4.1, 8.5), (0, 8.5)), (2.0,), ((.8, 1.9),))],
    "440237624": [(((7.8, 9.1), (3.9, 9.1)), (1.9,), ((1.0, 2.2),))],
    "1216576374": [(((11.7, 17.3), (5.0, 17.3)), (3.3,), ((1.0, 2.2),)), (((5.0, 17.3), (5.0, 10.8)), (3.2,), ((1.0, 2.2),))],
    "978800719": [(((14.4, 11.1), (8.8, 11.1)), (2.8,), ((1.7, 3.1), (4.4, 5.7)))],
}


# Where the mapped wall is not quite straight, what lies flat on it stands a little further out: the axis and the place of the wall, the tones
# concerned (none: all of them), and by how much.
PROUD = {
}
