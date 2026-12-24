"""Buildings that took their look from the generic recipe, read off Street View (round thirty-two).
Houses the round before left out for want of an angle, seen now from another street or from a service road. The plans from the map, the eaves,
ridges and slopes from the GUGiK surface model; places along the walls were read off the panoramas, with the camera fitted to the mapped
corners. What no picture shows is guessed and says so."""
from market import dates as _dates
from schematy8 import slab
from schematy11 import on
from schematy12 import colors, sheet, unlined, wedge
from schematy13 import face
from schematy15 import MONTHS, body, flight, pitch, streets
from schematy16 import lane, side, spruce
from schematy17 import clump, tree
from schematy18 import grid, left
from schematy19 import steps
from schematy20 import cypress, seams, settle
from schematy21 import net
from schematy23 import clear, joints
from schematy24 import blockwork, leaf, lit, wall
from schematy25 import foot, houses
from schematy26 import gate_panel, prism, stack, tent
from schematy27 import arched, finish, gate, logs
from schematy29 import across, pipes, thujas

for _k, _v in (("2012-07", "July 2012"), ("2019-06", "June 2019"), ("2023-10", "October 2023")):
    MONTHS.setdefault(_k, _v)
DATES = {
    "978800751": (1960, 1980, "house under one steep gable, rendered in rough grey plaster"),
    "246799400": (1975, 1988, "corner half of a tall pair with balconies along the front"),
    "540504596": (1965, 1985, "two-storey service wing of the hospital, insulated and painted later"),
    "540504599": (1970, 1985, "ward block of the hospital, insulated and painted later"),
    "1555086223": (1985, 2005, "narrow shop built between two houses, with stores behind it"),
    "1067357573": (1960, 1985, "garden building under one slope; its other half no longer stands"),
    "440236404": (1970, 1995, "workshops and stores in the depth of the plots"),
    "439564914": (1970, 1990, "flat-roofed building of two storeys behind a hedge"),
    "440236390": (1975, 2000, "garages and a store of bare blocks"),
    "439594735": (1960, 1990, "yard buildings of several plots grown into one"),
    "237779548": (2010, 2024, "garden greenhouse of foil"),
    "440236399": (1970, 1990, "workshop of white silicate brick behind the houses"),
    "440236413": (1965, 1990, "workshops and garages grown together in the middle of the block"),
    "440236314": (1975, 2000, "store with a blank white wall behind the house at the street"),
    "439594787": (1970, 1995, "row of stores along a yard"),
    "440237331": (1970, 1995, "garden building of bare blocks"),
}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def entries(h):
    out = []
    street = streets(out, DATES)
    houses_(street)
    hospital(street)
    yards(street)
    for e in unlined(out):
        finish(e, {}, {})
        e["params"]["blocks"] = settle(clear(e["params"]["blocks"], e["params"]["colors"]))
    return out


def houses_(street):
    """The neighbour of Plażowa 7, the corner of Sadowa and the little shop at Wojska Polskiego."""
    sep = houses(street("ulica Plażowa", "2012-07"))
    dun, warm, roof, white, brown, rail_ = "#8f8a80", "#a08f7a", "#4a403d", "#dfe2e0", "#6b3f2c", "#6a4438"
    F, L = wall(10.0), left(7.9)
    b = [slab(0, 10.0, 0, 7.9, 0, 4.25, warm), across(0, 10.0, [(0, 4.2), (7.9, 4.2), (7.9, 4.3), (3.95, 7.75), (0, 4.3)], dun), on(L, 0, 7.9, 0, 4.3, dun, out=.02)]
    b += [sheet(-.4, 10.4, -.45, 3.95, 3.92, 7.8, roof, over=0, thick=.13), sheet(-.4, 10.4, 3.95, 8.35, 7.8, 3.92, roof, over=0, thick=.13), slab(-.4, 10.4, -.53, -.43, 3.86, 4.02, "#d9d4c8")]
    b += [slab(1.9, 6.1, 5.4, 7.95, 4.0, 6.55, dun), sheet(1.7, 6.3, 3.95, 8.25, 7.85, 6.5, roof, over=0, thick=.12), slab(1.9, 6.1, 7.85, 9.6, 0, 3.7, dun), sheet(1.8, 6.2, 7.85, 9.85, 4.15, 3.72, roof, over=0, thick=.1)]
    b += lit(L, [(3.8, .75, 5.25, 6.35, 2), (5.5, .75, 5.25, 6.35, 2)], white, case="#c9c8c2", wide=.08) + leaf(F, 1.9, .95, 1.8, 3.72, brown, "#7a6a5a", ((.62, .85, .2, .9),)) + lit(F, [(4.35, .95, 2.4, 3.72, 2)], white, case="#d5d3cc", wide=.12)
    b += [sheet(-.1, 3.7, -1.35, .0, 3.62, 3.84, "#aebac8", over=0, thick=.05), slab(.25, 3.3, -1.25, 0, 1.62, 1.8, "#8d867c"), slab(.4, .6, -1.15, -.95, 0, 1.65, "#7d776e"), slab(2.9, 3.1, -1.15, -.95, 0, 1.65, "#7d776e")] + grid(((.25, -1.2), (3.3, -1.2)), 0, 3.05, 1.8, .9, "iron", rail_) + grid(((.3, 0), (.3, -1.2)), 0, 1.2, 1.8, .9, "iron", rail_)
    b += flight(4.9, 3.3, .1, 1.8, -1.25, -.35, "#8d867c", 7, rail_) + stack(9.2, 3.95, 7.4, 8.95, "#7f7b76", .6, .6) + pipes([(9.9, -.1)], 3.9, "#a9adb0") + foot((F, L), .5, "#7d776c", .035)
    b += lane((1.3, -8.6), (6.4, -8.9), "iron", "#9aa2a2", None, ("#8f8a80", .15), 1.35, 2.6) + lane((-1.6, -8.4), (1.2, -8.6), "none", "#8f8a80", None, ("#8f7f74", 1.0), 1.1, 2.8, stone=("#a08a7c", "#7d6f68", "#b59c8c")) + clump(-1.9, 3.2, 2.6, 2.6, "#5d7a3c", "#6d8a48") + clump(-1.4, .6, 1.6, 1.9, "#5d7a3c", "#6d8a48")
    sep("978800751", "Dom z podestem przed drzwiami, ul. Plażowa", "the house beside number 7, its rough grey gable with two small white windows to the lake road and one steep dark roof; the door stands high above the yard on a landing with iron rails, under an awning of pale sheet, one window beside it. The rear dormer is known from the height survey only, the far end is guessed.",
        [22.9205895, 53.8678826], 10.0, 7.9, colors(dun, roof, white, "#7d776c", chimney="#7f7b76"), .05, b, cap=[2, 8, 2, 6], low=[(-1, 11, -1, 8.9, 0)], seen="the front and the left gable")
    # Sadowa 1
    sep = houses(street("ulica Sadowa", "2024-08"))
    cream, umber, soffit, tan, frame, iron, dark, tile = "#d9c5a2", "#5e4a42", "#6f4636", "#c8a486", "#e9e6de", "#9a7a64", "#4a3a34", "#c9995c"
    F, B, P, Q = wall(7.8), ((7.8, 9.3), (0, 9.3)), ((-1.3, 9.3), (-1.3, 3.2)), wall(1.3, 3.2, -1.3)
    b = [slab(0, 7.8, 0, 9.3, 0, 8.2, cream), slab(-1.3, .05, 3.2, 9.3, 0, 4.95, cream), tent([(-1.55, -1.6), (7.85, -1.6), (7.85, 9.8), (-1.55, 9.8)], [(3.9, 4.8), (7.85, 4.8)], 8.2, 10.45, "#5d5654", under=soffit), slab(-1.55, 7.85, -1.68, -1.58, 8.12, 8.3, dark)]
    b += [slab(.1, 7.8, -1.3, 0, 2.3, 2.52, tan), slab(-1.3, 7.8, -1.3, .02, 5.02, 5.3, tan), slab(-1.3, .02, .02, 9.3, 4.95, 5.3, tan)] + grid(((.1, -1.25), (7.75, -1.25)), 0, 7.6, 2.52, .95, "iron", iron) + grid(((-1.3, -1.25), (7.75, -1.25)), 0, 9.0, 5.3, .95, "iron", iron) + grid(((-1.25, 9.2), (-1.25, -1.25)), 0, 10.4, 5.3, .95, "iron", iron)
    b += [slab(t - .05, t + .05, d - .05, d + .05, 5.3, 8.15, soffit) for t, d in ((-1.2, -1.2), (1.9, -1.2), (4.85, -1.2), (7.65, -1.2), (-1.2, 3.4), (-1.2, 9.1))] + [slab(-1.25, -1.15, -1.25, -1.15, 0, 5.0, soffit), on(F, 0, 7.8, 0, 2.3, umber, out=.03)]
    for y in (3.7, 6.25):                                                            # on both floors a window beside the balcony door, and a second one
        b += lit(F, [(1.6, 1.15, y, y + 1.18, 2), (5.95, 1.45, y, y + 1.18, 2)], frame, case=dark, wide=.05) + lit(F, [(2.72, .85, y - (1.05 if y < 5 else .85), y + 1.18, 1)], frame, case=dark, wide=.05)
    b += lit(F, [(2.1, 1.25, 1.35, 2.05, 2), (5.8, .95, 1.4, 2.05, 2)], frame, case=dark, wide=.04) + leaf(Q, .62, .95, 2.5, 4.7, "#3a302c", "#6a5548") + arched(Q, .62, .4, 3.1, 4.2, "#8a7a68", "#b9c4c0", across=1) + steps(-1.25, -.05, -1.2, 3.2, 2.5, 10, tile)
    b += lit(P, [(3.9, 1.35, 2.5, 4.1, 2)], frame, case=dark, wide=.05) + lit(((0, 9.3), (0, 0)), [(5.9, .9, 6.3, 7.2, 1)], frame, case=dark, wide=.05) + lit(B, [(1.75, 1.05, 5.45, 6.9, 2), (4.65, .72, 5.4, 6.9, 1), (6.1, .72, 5.4, 6.9, 1)], frame, case=dark, wide=.05) + [sheet(-.2, 7.8, 9.3, 10.9, 5.0, 4.25, "#4a3a34", over=0, thick=.1), slab(-.1, 7.8, 10.7, 10.85, 3.7, 4.25, soffit)]
    b += stack(3.4, 5.2, 9.6, 11.1, "#6a4036", .8, .6, cap="#4a322c") + stack(6.6, 8.2, 8.8, 10.7, "#6a4036", .7, .6, cap="#4a322c") + pipes([(-.06, 9.36), (7.75, -.06)], 8.1, dark) + [sheet(a, a + 1.6, .6, 2.3, 9.07, 9.67, "#2b303b", over=0, thick=.06) for a in (3.5, 5.15)]
    b += lane((-4.6, -5.0), (7.8, -5.0), "iron", "#33302f", "#e6e4de", ("#d9d6ce", .3), 1.35, 3.1, "#c9c6be", wide=.55) + thujas((.4, 12.2), (7.4, 12.2), 5, 1.4, 3.1) + [q for t, w, h, c in ((5.0, 1.8, 1.2, "#c23a6a"), (1.8, 1.4, 1.5, "#5d7a3c"), (-2.6, 2.2, 1.9, "#6a3a3a"), (6.9, 1.3, .9, "#c25a7a")) for q in clump(t, -3.2, w, h, c, "#5d8a40")] + clump(-3.6, 2.6, 3.4, 4.2, "#4f7a34", "#5d8a40") + clump(-3.4, 6.2, 3.4, 4.0, "#4f7a34", "#5d8a40")
    sep("246799400", "Dom z balkonami dookoła, ul. Sadowa 1", "the corner half of a tall cream pair: balconies with iron rails along both floors of the front, the upper one running round the corner under a deep brown boarded eave on thin posts, amber tiled steps to a dark door with an oval pane set back at the left end, a dark brown basement, white piers with an iron fence. The ground floor of the back is hidden by thujas.",
        [22.9733395, 53.8504212], 7.9, 9.3, colors(cream, "#5d5654", frame, umber, chimney="#6a4036"), .05, b, cap=[2, 6, 2, 7], low=[(-2.4, 8.0, -1.4, 10.3, 0)], seen="the front, the left side and the upper part of the back")
    # the shop between two houses
    sep = houses(street("ulica Wojska Polskiego", "2024-09"))
    blue, white, rust, grey, lid = "#93a5ae", "#e8eae8", "#7d4a3e", "#a9a59c", "#c3c8cc"
    F = wall(2.7)
    b = [slab(0, 2.7, 0, 7.9, 0, 2.95, grey), slab(0, 3.9, 7.85, 18.8, 0, 3.35, grey), slab(.02, 2.68, -.02, .1, 0, 2.95, blue), sheet(-.1, 2.75, -.3, .95, 2.9, 3.75, rust, over=0, thick=.08), across(0, 2.7, [(-.1, 2.9), (.95, 2.9), (.95, 3.7), (-.1, 3.0)], rust), sheet(-.05, 2.75, .95, 7.9, 3.3, 3.05, lid, over=0, thick=.08), sheet(-.1, 4.0, 7.85, 18.9, 3.35, 3.55, lid, over=0, thick=.1)] + seams(-.1, 2.75, -.3, .95, 2.82, 3.67, "#6a3c32", .34)
    b += lit(F, [(.88, 1.3, .62, 2.6, 1)], white, glass="#4a4f50") + [on(F, .3, 1.46, y, y + .03, "#b9bdb8", out=.085) for y in (1.25, 1.65, 2.0)] + leaf(F, 2.12, .78, .42, 2.5, white, white, ((.14, .86, .08, .95),)) + [slab(1.55, 2.68, -.75, -.02, 0, .2, "#a8a49c"), slab(1.65, 2.68, -.4, -.02, .2, .4, "#a8a49c"), on(F, .1, 1.6, .1, .5, "#c9d0d0", out=.03)] + pipes([(-.04, -.08)], 2.9, "#5a4a44", .08)
    sep("1555086223", "Sklepik wciśnięty między domy, ul. Wojska Polskiego", "a shop one window wide between the houses 33 and 33a: a tall display window with shelves, a glazed door up two steps, a blue-grey front under a short steep slope of brown seamed sheet, and behind it a low flat building the length of the plot. The sign is left out; everything behind the front is guessed from the aerial picture and the height survey.",
        [22.9762557, 53.8408159], 4.0, 18.8, colors(grey, lid, white, "#a8a49c"), .05, b, cap=[.5, 2.2, 2, 17], low=[(-1, 5, -1, 19.8, 0)], seen="the front")


def bands(line, n, colors_, levels, out=.02):
    """Level bands of two colours round a block, given by the heights where they change."""
    return [on(line, 0, n, a, z, colors_[k % 2], out=out) for k, (a, z) in enumerate(zip(levels, levels[1:]))]


def hospital(street):
    """Two buildings of the hospital in the pine wood."""
    sep = houses(street("aleja Ofiar Obławy Augustowskiej", "2024-08"))
    green, white, dark, roof, frame, steel = "#a6b384", "#e3e4e0", "#7f8b68", "#868e94", "#eef0ef", "#4a5058"
    F, E, C, N, L, B = wall(20.2), ((20.2, 0), (20.2, 7.9)), ((11.6, 7.9), (11.6, 20.0)), ((20.2, 7.9), (11.6, 7.9)), left(18.3), ((11.6, 20.0), (5.4, 20.0))
    b = [slab(0, 20.2, 0, 7.9, 0, 6.72, white), slab(0, 11.6, 7.8, 18.3, 0, 6.72, white), slab(5.4, 11.6, 18.2, 20.0, 0, 6.72, white)]
    b += [tent([(-.5, -.6), (20.8, -.6), (20.8, 8.5), (-.5, 8.5)], [(4.0, 4.0), (16.8, 4.0)], 6.6, 8.6, roof), tent([(-.5, 2.0), (12.2, 2.0), (12.2, 20.6), (-.5, 20.6)], [(5.85, 7.4), (5.85, 15.0)], 6.6, 8.6, roof)]
    levels = (0, .5, 1.2, 2.55, 4.3, 6.1, 6.6)
    for q, n in ((F, 20.2), (E, 7.9), (C, 12.1), (N, 8.6), (L, 18.3), (B, 6.2)):
        b += [on(q, 0, n, a, z, c, out=.02) for a, z, c in zip(levels, levels[1:], (dark, green, white, green, white, green)) if c != white]
    b += lit(F, [(t, w, 4.25, 5.7, 2) for t, w in ((.95, 1.0), (2.8, 1.1), (7.2, 1.1), (10.0, 1.3), (13.6, 1.2))] + [(13.6, 1.2, 1.3, 2.7, 2)], frame) + leaf(F, 1.5, 2.2, .1, 3.0, "#6a7078", steel) + leaf(F, 7.15, 1.0, .1, 2.8, "#3f454c", steel) + leaf(F, 17.0, 1.7, .1, 2.65, "#5a3f34", white, ((.04, .46, .05, .95),))
    b += [face(F, [(15.6, 2.85), (18.4, 2.85), (18.4, 3.0), (17.7, 3.3), (16.3, 3.3), (15.6, 3.0)], "#c9c8b8", out=1.5, near=0)] + [slab(t, t + .12, -1.45, -1.3, 0, 2.85, white) for t in (15.65, 18.23)] + [on(F, 4.9, 5.6, 4.6, 5.2, "#d5d8d8", out=.35)]
    b += lit(E, [(s, .75, 4.2, 5.7, 1) for s in (2.0, 3.8, 5.4)] + [(5.35, .8, 1.8, 2.45, 1)], frame) + [on(E, 3.0, 4.0, 3.3, 3.9, "#e8eaea", out=.35)] + lit(N, [(7.0, .85, 4.2, 5.75, 1), (6.7, .8, 1.35, 2.55, 1)], frame) + lit(C, [(s, 1.35, 4.15, 5.7, 2) for s in (1.95, 5.3, 8.7)], frame) + leaf(C, 2.0, 2.1, .1, 2.75, "#33383e", steel, ((.05, .45, .05, .95),)) + leaf(C, 9.1, 1.25, .1, 2.45, "#3a3f46", steel)
    b += lit(L, [(s, 1.2, 4.2, 5.7, 2) for s in (3.0, 6.4, 9.8, 13.2, 16.6)], frame) + lit(B, [(1.6, 1.2, 4.2, 5.7, 2), (4.4, 1.2, 4.2, 5.7, 2)], frame) + pipes([(20.28, -.08), (20.28, 7.98), (-.08, -.08), (11.5, 20.1)], 6.6, "#3f454a", .12) + [slab(t, t + .1, d, d + .1, 0, .95, "#c2402f") for t, d in ((21.6, .6), (21.6, 3.2), (21.6, 6.2))]
    sep("540504596", "Pawilon szpitala w zielone pasy, al. Ofiar Obławy Augustowskiej", "a two-storey wing of the hospital in two arms under grey hipped roofs of sheet, painted in level bands of white and olive green over a dark green foot: a broad door under an arched canopy, garage doors at the far end, a dark glazed entrance in the inner corner. The signs are left out; the sides to the wood are guessed.",
        [22.9930676, 53.8517975], 20.2, 20.0, colors(white, roof, frame, dark), .05, b, cap=[2, 10, 2, 16], low=[(-1, 21.2, -1, 21, 0)], seen="the front, the east end and the inner corner")
    sep = houses(street("ulica Marii Konopnickiej", "2024-08"))
    green, white, roof, gold, frame, grey, brown = "#aecaa4", "#e0e2de", "#8a5048", "#c9a45e", "#eef0ef", "#9aa396", "#4a3a34"
    n, d, top = 16.3, 42.2, 15.6
    F, E, W, S = wall(n), ((0, d), (0, 0)), side(n, 38.0), ((19.7, d), (0, d))
    b = [slab(0, n, 0, d, 0, top, white), slab(n - .05, 19.7, 38.0, d, 0, 5.0, white), slab(-.25, n + .25, -.3, d + .3, top, top + .18, brown)]
    b += [body([(.3, top), (n - .3, top), (n - .3, 15.9), (7.6, 19.3), (.3, 16.7)], 1.9, d, gold), pitch(-.35, 16.55, 7.6, 19.35, 1.5, d + .4, "#a86a5c", .16), pitch(7.6, 19.35, n + .35, 15.75, 1.5, d + .4, roof, .16)] + stack(9.4, 24.0, 18.2, 20.2, "#8a6a5a", 1.0, 1.4) + stack(9.4, 29.6, 18.2, 20.4, "#8a6a5a", 1.0, 1.4)
    floors = [2.2 + 3.27 * k for k in range(4)]                                      # the green bands between the rows of windows
    for q, m in ((F, n), (E, d), (W, 38.0), (S, 19.7)):
        b += [on(q, 3.4 if q is S and y > 3 else 0, m, y, y + 1.75, green, out=.02) for y in floors] + [on(q, 0, m, 0, .5, grey, out=.03)]
    rows = [4.15 + 3.27 * k for k in range(4)]
    b += lit(W, [(s, 1.55, y, y + 1.45, 2) for y in rows for s in [1.9 + 3.1 * k for k in range(11)] if not 32.2 < s < 37.6], frame, glass="#4f585c") + [on(W, 33.0, 37.2, 3.9, 15.0, "#5d666a", out=.05)] + [on(W, 33.0 + 1.05 * k - .05, 33.0 + 1.05 * k + .05, 3.9, 15.0, frame, out=.09) for k in range(5)] + [on(W, 33.0, 37.2, y, y + .1, frame, out=.09) for y in (3.9, 6.6, 9.4, 12.2, 14.9)]
    b += lit(E, [(s, 1.55, y, y + 1.45, 2) for y in rows for s in [2.0 + 3.1 * k for k in range(13)]] + [(s, 1.2, 1.0, 1.9, 2) for s in [3.5 + 6.2 * k for k in range(6)]], frame, glass="#4f585c") + lit(F, [(7.9, 1.5, y, y + 1.45, 2) for y in rows] + [(14.9, 1.4, .9, 2.1, 2)], frame, glass="#4f585c")
    b += [on(W, 8.0, 31.0, 1.9, 2.0, "#8f9a94", out=1.8, near=0)] + grid(((n + 1.75, 8.0), (n + 1.75, 31.0)), 0, 23.0, 2.0, .9, "iron", "#5a6a62") + lit(W, [(s, 1.2, .7, 1.6, 2) for s in [3.5 + 6.2 * k for k in range(5)]], frame)
    b += [sheet(2.9, 13.4, -2.6, 0, 4.1, 4.5, "#5a4a42", over=0, thick=.16), on(F, 3.3, 13.0, .1, 4.0, "#3a3532", out=.06), slab(3.0, 3.2, -2.4, -2.2, 0, 4.1, brown), slab(13.1, 13.3, -2.4, -2.2, 0, 4.1, brown)] + [on(F, 3.45 + 1.36 * k, 4.69 + 1.36 * k, 2.55, 3.8, ("#c08a3a", "#8a5030", "#a5703a", "#7a4028", "#c99a4a", "#8a5030", "#b5803a")[k], out=.09) for k in range(7)] + leaf(F, 8.1, 1.9, .1, 2.4, "#4a4540", "#2f2b29", ((.05, .46, .05, .95), (.54, .95, .05, .95)))
    b += steps(6.6, 9.6, -3.6, -2.6, .1, 1, "#a8a49c") + lit(S, [(s, 1.5, y, y + 1.45, 2) for y in rows for s in (6.0, 10.0, 14.0, 17.5)], frame, glass="#4f585c") + cypress(14.6, -2.0, 2.6, 6.0)
    sep("540504599", "Blok szpitala w zielono-białe pasy, ul. Marii Konopnickiej", "a tall ward block standing with its end to the street among the pines, painted in level bands of white and pale green, an ochre attic set back under a shallow maroon roof; at the foot of the end wall an entrance screened by panes of amber and brown under a wide canopy, on the west side a glazed staircase. Trees hide much of it: the long sides follow the parts that show, the west one as it was in July 2012, and the south end is guessed.",
        [22.9948712, 53.8513343], 19.7, 42.2, colors(white, roof, frame, grey), .05, b, cap=[2, 14, 2, 40], low=[(-1, 20.7, -1, 43.2, 0)], seen="the north end and parts of the long sides")


def yards(street):
    """Workshops, garages and stores behind the houses."""
    sep = houses(street("ulica Rybacka", "2024-09"))
    chalk, tin, rib, white, dark = "#d9d9d3", "#74716a", "#605d57", "#eceeec", "#4a4f50"
    F, R, S = wall(10.7, 0, 10.6), side(21.3, 5.0), ((10.6, 5.0), (10.6, 0))
    b = [slab(10.6, 21.3, 0, 5.0, 0, 2.5, chalk), across(10.6, 21.3, [(0, 2.45), (5.0, 2.45), (5.0, 4.1), (0, 2.6)], chalk), sheet(10.3, 21.6, -.4, 5.3, 2.5, 4.22, tin, over=0, thick=.1)] + seams(10.3, 21.6, -.4, 5.3, 2.42, 4.14, rib, .38)
    b += lit(F, [(3.8, 1.5, 1.55, 2.3, 2), (6.7, 1.2, 1.55, 2.3, 2)], white) + [on(F, 7.1, 9.5, 1.5, 2.4, white, out=.03), on(F, 7.5, 9.1, 1.58, 2.32, dark, out=.05), on(F, 7.3, 9.4, .2, 1.2, "#9fb0c0", out=.03), on(F, 7.2, 9.5, 1.2, 1.32, "#6a5a4c", out=.06)] + [on(F, 7.5, 9.1, y, y + .04, "#8f9696", out=.065) for y in (1.8, 2.05)] + lit(F, [(7.28, .3, 1.6, 2.3, 1), (9.33, .3, 1.6, 2.3, 1)], white)
    b += lit(R, [(4.1, .6, 2.95, 3.7, 1)], "#b5b8b2") + leaf(R, 1.0, .75, .05, 2.3, "#7d8a92", None) + [on(R, .68, 1.32, 1.9, 2.25, "#2f3334", out=.075), on(S, 1.3, 3.85, .05, 2.15, "#b0b7b7", out=.05)] + [on(S, 1.3 + .51 * k, 1.34 + .51 * k, .05, 2.15, "#8a9292", out=.075) for k in range(1, 5)] + [slab(10.0, 10.5, 5.0, 5.5, 0, 1.9, "#96503f", pattern="brick"), slab(0, 10.4, .4, 4.6, 0, .03, "#a5a29a")]
    b += [q for t, w, h in ((12.0, 2.2, 1.7), (15.8, 2.0, 1.3)) for q in clump(t, -1.4, w, h, "#5d7a3c", "#6d8a48")]
    sep("1067357573", "Biała szopa pod jednym spadem, między Rybacką a Sienkiewicza", "a white garden building seen over the hedges of two streets: one long slope of corrugated sheet falling to the garden, a row of little windows under the low eave, a narrow door and a window high in the end wall, a pale gate in the other end. The map draws it twice as long; the height survey of 2025 and the pictures show only this half standing. The lower walls behind the hedge are guessed.",
        [22.9874647, 53.8440547], 21.3, 5.0, colors(chalk, tin, white, "#a5a29a"), .05, b, cap=[11, 20.8, .5, 4.5], low=[(-1, 22.3, -1, 6, 0)], seen="the garden side and the north end; the south end from Sienkiewicza")
    # Orzeszkowej
    sep = houses(street("ulica Elizy Orzeszkowej", "2019-06"))
    mauve, grey, rim, lid, pink, board, brick = "#94786e", "#75726f", "#6f4238", "#8a8a88", "#9d7468", "#85502f", "#b0523c"
    F, L, M = wall(4.5, 0, 9.0), ((9.0, 9.7), (9.0, 0)), wall(6.0, 9.5, 3.0)
    b = [body([(9.0, 0), (13.5, 0), (13.5, 4.3), (9.0, 5.1)], 0, 9.7, mauve), pitch(8.75, 5.14, 13.75, 4.26, -.25, 9.7, rim, .14), body([(3.0, 0), (14.7, 0), (14.7, 3.6), (8.6, 4.85), (3.0, 3.8)], 9.6, 13.9, grey), body([(3.0, 0), (14.6, 0), (14.6, 3.0), (8.6, 4.1), (3.0, 3.95)], 13.8, 21.4, grey)]
    b += [pitch(2.8, 3.8, 8.6, 4.9, 9.4, 13.9, lid, .12), pitch(8.6, 4.9, 14.9, 3.6, 9.5, 13.9, pink, .12), pitch(2.8, 3.98, 8.4, 4.75, 13.9, 21.5, lid, .12), pitch(8.4, 4.2, 14.8, 3.05, 13.9, 21.5, pink, .12), body([(7.9, 3.8), (8.5, 3.8), (8.5, 4.72), (7.9, 4.64)], 13.9, 21.4, grey)]
    b += [across(0, 8.1, [(21.3, 0), (26.2, 0), (26.2, 3.6), (21.3, 4.3)], grey), sheet(-.2, 8.1, 21.3, 26.4, 4.35, 3.62, lid, over=0, thick=.12), body([(8.05, 0), (16.0, 0), (16.0, 2.6), (8.05, 4.35)], 21.3, 33.3, grey), pitch(7.9, 4.42, 16.25, 2.6, 21.2, 33.5, "#6d6460", .13)]
    b += lit(F, [(2.4, .85, 3.35, 3.95, 2)], "#4a3a34", glass="#8a9a90") + [slab(12.9, 13.0, -.2, -.1, 2.9, 5.6, "#c5c8c8"), slab(4.4, 8.5, 4.2, 8.8, 0, 1.85, board, pattern="timber"), body([(4.4, 1.8), (8.5, 1.8), (8.5, 1.88), (6.0, 2.35), (4.4, 1.95)], 4.2, 8.8, board), pitch(4.25, 1.95, 6.0, 2.42, 4.0, 9.0, "#6a4634", .07), pitch(6.0, 2.42, 8.65, 1.88, 4.0, 9.0, "#6a4634", .07)] + gate_panel(wall(4.1, 4.2, 4.4), .45, 3.3, 1.8, "#94592f", "#6f4226", 5)
    b += logs(8.6, 13.6, -2.7, 1.25, 15) + [q for k in range(6) for q in cypress(10.3 + .75 * k, -.9, .95, 2.1 + .12 * (k % 3), ("#5a8a3c", "#669645", "#4f7d34"))]
    b += lane((-1.8, -7.0), (4.9, -7.0), "iron", "#4a3a34", brick, (brick, .5), 1.35, 2.6, "#c4694e", wide=.7) + gate((5.35, -7.0), (8.0, -7.0), 1.45, "#3a2f2b", n=20) + [slab(8.1, 9.5, -7.25, -6.75, 0, 1.45, brick, pattern="brick"), slab(8.0, 9.6, -7.35, -6.65, 1.45, 1.6, "#c4694e")]
    sep("440236404", "Warsztat za stosem drewna, ul. Elizy Orzeszkowej", "a mauve plastered building in the depth of the plot, its blank wall to the street under one slope that falls to the right, with a single small window high up; at its left a lower grey wall, before it a garage of brown boards, a rough stack of logs and young thujas, brick piers with an iron gate. The long parts behind are guessed from the aerial picture and the height survey.",
        [22.9723176, 53.8514537], 16.0, 33.6, colors(mauve, lid, "#4a3a34", "#7d6a62"), .05, b, cap=[9.5, 12.5, 2, 9], low=[(-1, 17, -1, 34.6, 0)], seen="the front part")
    # Chreptowicza 2
    sep = houses(street("ulica Storczykowa", "2024-08"))
    straw, pale, rim, lid, frame = "#d8bd88", "#e3d0a5", "#5a4038", "#6f5f5a", "#5a3a30"
    F, L, R = wall(12.6), left(5.3), ((12.7, 0), (12.7, 9.8))
    b = [slab(0, 12.65, 0, 5.3, 0, 5.75, straw), slab(6.6, 13.4, 9.8, 19.85, 0, 5.75, straw), slab(6.7, 12.65, 5.2, 9.9, 0, 2.7, straw), slab(-.35, 13.0, -.4, 5.6, 5.75, 6.0, rim, top=lid), slab(6.3, 13.75, 9.5, 20.2, 5.75, 6.0, rim, top=lid), slab(6.6, 12.8, 5.25, 9.85, 2.7, 2.82, lid), on(L, 0, 5.3, 0, 5.75, pale, out=.02)]
    b += lit(F, [(4.8, 1.4, 4.0, 5.2, 2)], frame) + lit(F, [(8.7, .9, 4.0, 5.2, 1)], frame, glass="#9a3a34") + lit(F, [(4.8, 1.4, 1.2, 2.4, 2), (8.7, .9, 1.2, 2.4, 1)], frame) + stack(7.6, 3.4, 5.9, 6.7, "#8f8a84", .6, .5) + stack(2.0, 4.0, 5.9, 6.9, "#8f8a84", .4, .4) + pipes([(.1, -.1)], 5.7, rim) + foot((F, L, R), .35, "#8f7f70")
    b += lit(((13.4, 9.8), (13.4, 19.85)), [(s, 1.3, y, y + 1.2, 2) for y in (1.2, 4.0) for s in (2.4, 6.6)], frame) + lit(((6.6, 19.85), (6.6, 9.8)), [(s, 1.3, 4.0, 5.2, 2) for s in (2.6, 6.8)], frame) + [slab(8.0 + 1.75 * k, 9.6 + 1.75 * k, d_, d_ + 1.0, 6.02, 6.12, "#2f3644") for k in range(3) for d_ in (11.4, 13.0, 14.6, 16.2)]
    b += thujas((-5.0, -7.6), (15.5, -7.6), 22, 1.5, 3.3, ("#4f7a34", "#5d8a40", "#476d30"))
    sep("439564914", "Żółty dom z płaskim dachem, ul. Chreptowicza 2", "a straw-yellow building of two storeys under flat roofs with a dark brown rim, in two blocks joined by a low link; from the south its upper floor shows above a tall hedge, with a broad window, a narrow one hung in red and a paler end wall. The ground floor, the north side and the rear block are guessed.",
        [22.9730309, 53.8365322], 13.5, 19.9, colors(straw, lid, frame, "#8f7f70"), .05, b, cap=[1, 12, 1, 4], low=[(-1, 14.5, -1, 21, 0)], seen="the upper floor of the south side")
    # Straży Leśnej 8
    sep = houses(street("ulica Perstuńska", "2012-07"))
    block, joint, zinc, blue, brown, white = "#a29c90", "#858076", "#a5b0ba", "#4674a8", "#5a3a32", "#d5d5d0"
    F, G = wall(12.4, 0, .6), wall(18.5, 4.35, 3.0)
    b = [slab(.6, 13.0, 0, 4.4, 0, 2.3, white), slab(12.9, 20.6, 2.1, 4.4, 0, 2.4, block), across(3.0, 21.5, [(4.35, 0), (10.8, 0), (10.8, 4.0), (7.0, 4.8), (4.35, 3.95)], block), slab(0, 3.05, 4.35, 10.6, 0, 2.4, block)]
    b += [sheet(.3, 13.2, -.4, 4.35, 2.26, 2.85, zinc, over=0, thick=.09), sheet(12.95, 20.8, 1.8, 4.35, 2.45, 2.8, zinc, over=0, thick=.09), sheet(-.2, 3.0, 4.1, 10.8, 2.5, 3.0, zinc, over=0, thick=.09)] + seams(.3, 13.2, -.4, 4.35, 2.15, 2.74, "#8d98a2", .6)
    b += [sheet(a, z, 4.05, 7.0, 3.88, 4.84, c, over=0, thick=.12) for a, z, c in ((2.8, 8.0, zinc), (8.0, 21.7, blue))] + [sheet(a, z, 7.0, 11.1, 4.84, 3.95, c, over=0, thick=.12) for a, z, c in ((2.8, 8.0, zinc), (8.0, 21.7, blue))] + blockwork(G, .02, 18.48, 2.4, 3.92, joint, .25, .5)
    b += leaf(F, 8.95, .75, .05, 2.05, brown, white, ((.15, .85, .62, .92),)) + leaf(F, 11.1, 2.45, .05, 2.05, brown, "#4a2f28", ((.06, .28, .7, .92), (.3, .48, .7, .92), (.53, .7, .7, .92), (.73, .94, .7, .92))) + [on(F, 11.08, 11.12, .05, 2.05, "#3a2420", out=.09)] + leaf(F, 5.6, 2.3, .05, 2.05, brown, "#4a2f28") + lit(F, [(2.4, 1.0, 1.0, 1.8, 2)], brown)
    b += [slab(.6, 13.0, -9.0, 0, 0, .03, "#a5978a")] + thujas((13.9, -8.0), (13.9, -1.2), 8, 1.1, 2.6)
    sep("440236390", "Garaże pod murem z pustaków, ul. Straży Leśnej 8", "a row of garages at the end of a drive, brown panelled doors under a low slope of grey sheet, and behind them a longer store of bare grey blocks under a shallow roof, blue in the aerial picture. A neighbouring house hides the left half and thujas the right; the rest is guessed.",
        [23.0054107, 53.8366553], 21.7, 11.2, colors(block, zinc, brown, "#8f8a80"), .05, b, cap=[3.5, 21, 4.6, 10.5], low=[(-1, 22.7, -1, 12.2, 0)], seen="the middle of the front")
    # Szpitalna
    sep = houses(street("ulica Szpitalna", "2024-08"))
    mortar, ochre, tin, orange, dark = "#8f8780", "#b59c84", "#aeb8be", "#b06a2c", "#4a3a34"
    F, G, R = wall(5.0, 0, 3.4), ((7.8, 15.5), (18.4, 17.4)), ((8.5, 0), (8.5, 15.5))
    b = [body([(3.45, 0), (8.45, 0), (8.45, 3.32), (3.45, 3.0)], 0, 15.2, mortar), pitch(3.3, 3.0, 8.6, 3.34, -.15, 15.3, "#5a5654", .1), slab(.4, 7.1, 14.6, 28.4, 0, 3.05, mortar), prism([(7.0, 15.4), (18.4, 17.4), (17.7, 22.8), (7.0, 22.8)], 0, 2.65, ochre), prism([(7.0, 22.7), (30.6, 22.7), (30.6, 28.6), (7.0, 24.9)], 0, 2.65, ochre), prism([(24.6, 15.8), (31.2, 16.8), (30.6, 24.9), (23.8, 23.8)], 0, 2.9, mortar)]
    b += [slab(.2, 7.2, 14.5, 28.6, 3.05, 3.2, tin), prism([(6.9, 14.9), (18.75, 17.05), (18.0, 22.9), (6.9, 22.9)], 2.65, 2.8, tin), prism([(6.9, 22.7), (30.8, 22.7), (30.8, 28.9), (6.9, 25.2)], 2.62, 2.78, tin), prism([(24.4, 15.5), (31.5, 16.6), (30.9, 25.1), (23.6, 24.1)], 2.9, 3.05, "#8f8780")]
    b += [on(G, .55, 2.65, .05, 2.15, dark, out=.04), on(G, .62, 1.58, .08, 2.08, orange, out=.06), on(G, 1.62, 2.58, .08, 2.08, orange, out=.06)] + [on(G, s, s + .78, y, y + .8, "#bf7a38", out=.075) for s in (.71, 1.71) for y in (.2, 1.15)] + lit(G, [(3.5, .7, 1.05, 2.05, 1)], dark) + [on(G, -.3 + .3 * k, -.26 + .3 * k, 2.66, 2.82, "#8f999f", out=.5, near=.42) for k in range(36)]
    b += [q for d_, w, h in ((3.0, 1.2, 2.4), (6.5, 1.4, 2.9), (10.0, 1.3, 2.7), (13.4, 1.1, 2.4)) for q in clump(9.0, d_, w, h, "#4f7436", "#5d8442")] + logs(4.2, 8.3, -1.1, 2.1, 16) + logs(5.0, 7.6, -1.0, .45, 10, y0=2.1) + [on(F, 0, .9, .3, 2.0, "#d9cdb4", out=.3, near=.2)]
    b += [across(3.4, 7.4, [(-3.4, 0), (-1.5, 0), (-1.5, .8), (-2.0, 1.3), (-2.9, 1.3), (-3.4, .8)], "#8fb5a0")] + [q for a in (-1.2, 1.6, 4.4) for q in gate((a, -5.4), (a + 2.7, -5.4), 1.75, "#b0703a", fill="slats", n=8)] + [slab(8.0, 13.6, -5.4, 15.4, 0, .03, "#a59a90")]
    sep("439594735", "Garaż w głębi podwórza, ul. Szpitalna", "yard buildings of three plots grown into one low mass: to the street the blank end of a grey plastered shed under one slope, with split logs heaped against it behind a fence of orange laths, and at the end of the drive a garage with double doors of honey-coloured boards under ribbed grey sheet. What lies behind these two is guessed from the aerial picture and the height survey.",
        [22.9896288, 53.8483742], 31.2, 29.1, colors(mortar, tin, dark, "#8a857c"), .05, b, cap=[4, 8, 1, 14], low=[(-1, 32.2, -1, 30.1, 0)], seen="the shed end and the garage")
    # the greenhouse
    sep = houses(street("ulica Grzybieniowa", "2024-09"))
    foil, rib, frame, leafy = "#cbdcd6", "#a9beb8", "#8f9a98", "#4f6f48"
    F = wall(6.0)
    b = [body([(0, 0), (6.0, 0), (6.0, 1.25), (3.0, 2.85), (0, 1.25)], 0, 9.2, foil)] + [q for k in range(6) for d_ in [.02 + 1.81 * k] for q in (pitch(-.03, 1.26, 3.0, 2.88, d_, d_ + .07, rib, .05), pitch(3.0, 2.88, 6.03, 1.26, d_, d_ + .07, rib, .05), slab(-.05, .02, d_, d_ + .07, 0, 1.3, rib), slab(5.98, 6.05, d_, d_ + .07, 0, 1.3, rib))]
    b += [on(F, 2.25, 3.75, .05, 1.95, leafy, out=.03), on(F, 2.15, 2.25, 0, 2.05, frame, out=.05), on(F, 3.75, 3.85, 0, 2.05, frame, out=.05), on(F, 2.15, 3.85, 1.95, 2.05, frame, out=.05)] + [q for a in (.85, 3.85) for q in (on(F, a, a + 1.3, .08, 1.95, "#dbe6e2", out=.09), *(on(F, a, a + 1.3, y, y + .05, frame, out=.11) for y in (.08, 1.0, 1.9)), *(on(F, a + s, a + s + .05, .08, 1.95, frame, out=.11) for s in (0, 1.25)))] + clump(3.0, -.4, .8, .6, "#5d8a3c")
    sep("237779548", "Szklarnia z folii, ul. Grzybieniowa", "a garden greenhouse of clear foil on a steel frame between two houses, steep-sided, its two door leaves folded back against the front and tall plants inside.",
        [22.9965415, 53.8332347], 6.0, 9.2, colors(foil, foil, frame, frame), .05, b, cap=[1, 5, 1, 8], low=[(-1, 7, -1, 10.2, 0)], seen="the front")
    # Cienista
    sep = houses(street("ulica Cienista", "2023-10"))
    chalk, joint, rust, red, dark = "#dbd9d3", "#b9b6ae", "#a07a6c", "#9a5a50", "#6a7276"
    F, R, L, B = wall(7.1, 0, 2.1), side(9.2, 17.5), ((2.1, 9.8), (2.1, 0)), ((9.2, 17.5), (0, 17.5))
    b = [body([(2.1, 0), (9.2, 0), (9.2, 7.15), (2.1, 6.5)], 0, 9.8, chalk, pattern="brick"), body([(0, 0), (9.2, 0), (9.2, 7.65), (0, 6.95)], 9.75, 17.5, chalk, pattern="brick"), pitch(1.85, 6.5, 9.5, 7.2, -.3, 9.8, rust, .14), pitch(-.25, 6.95, 9.5, 7.7, 9.7, 17.8, red, .14)]
    b += lit(F, [(5.2, 1.1, 5.1, 6.1, 1)], dark, glass="#7f878a") + [slab(9.15, 11.8, 1.5, 5.8, 0, 2.6, "#8a8078"), slab(9.15, 11.85, 12.5, 16.2, 0, 2.6, "#8a8078"), pitch(9.2, 2.95, 12.05, 2.35, 1.3, 6.0, "#5f6a70", .1), pitch(9.2, 2.95, 12.05, 2.35, 12.3, 16.4, "#5f6a70", .1)] + lit(L, [(5.0, 1.2, 4.6, 5.7, 2)], dark) + lit(B, [(3.0, 1.2, 4.8, 5.9, 2), (6.4, 1.2, 4.8, 5.9, 2)], dark) + gate_panel(B, 3.0, 6.0, 3.0, "#7a4a3e", "#5a362e")
    sep("440236399", "Magazyn z białej cegły, między Cienistą a Żywiczną", "a tall windowless store of white silicate brick behind the timber houses of the corner, under one slope of rusty sheet that rises to the right; near the top of the wall one square vent, low lean-tos at its right side. The lower part is hidden by the gardens; the left side and the back are guessed.",
        [22.9674341, 53.8531332], 11.9, 17.5, colors(chalk, rust, dark, joint), .05, b, cap=[3, 8.5, 1, 16], low=[(-1, 13, -1, 18.5, 0)], seen="the upper part of the front and of the right side")
    # Hoża
    sep = houses(street("ulica Hoża", "2024-09"))
    pale, warm, tar, brick, concrete, dark, grey = "#b9bec4", "#a8a29e", "#4a4543", "#d2cfc4", "#a09a8c", "#3f4346", "#8d8983"
    F, S, L = wall(8.25, .4, 8.5), ((8.5, 4.8), (8.5, .4)), ((.7, 30.0), (.7, 15.7))
    b = [body([(8.5, 0), (16.7, 0), (16.7, 3.3), (8.5, 3.62)], .4, 14.3, pale), body([(11.8, 3.2), (15.5, 3.2), (15.5, 3.95), (11.8, 3.95)], 6.9, 14.3, grey), slab(7.3, 8.55, 7.3, 14.3, 0, 3.3, warm), body([(7.1, 0), (15.0, 0), (15.0, 5.8), (7.1, 5.45)], 14.2, 30.0, concrete), body([(.7, 0), (7.15, 0), (7.15, 3.75), (.7, 2.6)], 15.7, 30.0, brick, pattern="brick"), across(.3, 18.1, [(28.7, 0), (34.0, 0), (34.0, 3.3), (28.7, 4.9)], grey)]
    b += [pitch(8.3, 3.64, 16.95, 3.3, .2, 14.4, tar, .1), pitch(7.0, 5.47, 15.2, 5.83, 14.05, 30.15, tar, .12), pitch(.35, 2.55, 7.1, 3.76, 15.5, 30.1, "#5a5552", .1), sheet(.1, 18.3, 28.6, 34.3, 4.95, 3.25, "#6f6b67", over=0, thick=.1), slab(7.1, 8.6, 7.1, 14.3, 3.3, 3.4, tar)]
    b += [on(S, 0, 4.4, 0, 3.5, warm, out=.02), on(F, 3.0, 4.25, 1.55, 2.4, "#e6e9ea", out=.42, near=.08), on(F, 7.95, 8.1, 2.15, 2.2, "#e2e5e6", out=.05), on(F, 4.2, 8.05, 2.16, 2.2, "#e2e5e6", out=.05), on(F, 3.3, 3.34, .3, 1.55, "#e2e5e6", out=.05)] + [face(F, [(3.52 + .3 * x, 1.98 + .3 * y) for x, y in ((-.38, -.92), (.38, -.92), (.92, -.38), (.92, .38), (.38, .92), (-.38, .92), (-.92, .38), (-.92, -.38))], dark, out=.435, near=.42)]
    b += [q for a, z in ((1.0, 3.2), (3.8, 4.9), (6.4, 9.0), (10.2, 12.4)) for q in (on(L, a, z, .95, 1.75, "#6a5a4c", out=.04), on(L, a + .08, z - .08, 1.02, 1.68, "#4a4f50", out=.055))] + [on(L, .02, 14.28, 2.42, 2.6, "#5a5552", out=.3)] + [q for t, w, h in ((9.6, 2.2, 1.0), (12.4, 2.4, .9), (15.2, 2.2, 1.0)) for q in clump(t, -.9, w, h, "#8a8a58", "#75804a")] + [q for d_, h in ((1.2, 3.4), (2.6, 4.0), (4.0, 4.2)) for q in cypress(7.4, d_, 1.5, h)]
    sep("440236413", "Warsztaty w środku kwartału, ul. Hoża", "low workshops grown together in the middle of the block: to the parking place at Hoża a blank pale grey wall with an air conditioner, darker at the corner, under an almost flat tarred roof; from 3 Maja a long low wing of white brick with level windows before a taller wall of bare concrete. The parts between are guessed from the aerial picture and the height survey.",
        [22.9854823, 53.8425625], 18.3, 34.7, colors(pale, tar, dark, "#8a8782"), .05, b, cap=[9, 16, 1, 13], low=[(-1, 19.3, -1, 35.7, 0)], seen="the front; the other side from 3 Maja")
    # Nadrzeczna
    sep = houses(street("ulica Nadrzeczna", "2024-08"))
    white, brown, tin, plank, grey = "#eeeeec", "#4f3b35", "#9a9a94", "#6a4a36", "#bdb8ae"
    F, R, G = wall(22.5, 7.4), ((22.5, 7.4), (22.5, 13.3)), wall(9.6, 3.05, 24.4)
    b = [across(0, 22.5, [(7.4, 0), (13.3, 0), (13.3, 5.65), (7.4, 6.95)], white), sheet(-.3, 22.85, 7.05, 13.7, 7.02, 5.56, brown, over=0, thick=.16), slab(-.3, 22.85, 6.98, 7.08, 6.9, 7.2, brown), slab(22.75, 22.9, 13.5, 13.62, .1, 5.5, brown)]
    b += [prism([(22.4, 7.4), (24.4, 3.05), (33.9, 3.05), (34.1, 9.1)], 0, 3.6, white), slab(24.2, 34.2, 2.7, 9.2, 3.62, 3.76, tin), prism([(17.1, 7.4), (20.0, 0), (24.9, 2.0), (22.4, 7.4)], 0, 3.4, grey), prism([(16.8, 7.5), (19.8, -.3), (25.2, 1.9), (22.6, 7.5)], 3.4, 3.55, "#a5a29a")] + [slab(24.2 + .3 * k, 24.3 + .3 * k, 2.68, 9.1, 3.76, 3.8, "#84847e") for k in range(33)]
    b += [on(G, 2.5, 4.4, 2.05, 3.3, plank, out=.05, pattern="timber_upright"), on(G, 2.1, 5.2, 1.85, 1.98, "#5a5f5a", out=1.0), on(G, .5, 1.75, .3, 1.75, "#8a8078", out=.05, pattern="timber_upright"), on(G, 2.6, 4.2, .05, 1.8, "#4a3a30", out=.04)] + lit(R, [(4.6, .8, 3.4, 4.3, 1)], "#8a8078")
    b += [slab(19.6, 23.4, -4.6, -2.2, 0, 1.9, "#2f4fd0"), wedge(19.5, 23.5, -4.7, -3.4, 1.85, 1.9, 2.25, "#3355d8"), wedge(19.5, 23.5, -3.4, -2.1, 1.85, 2.25, 1.9, "#3355d8")] + [slab(12.0, 24.0, -.6, 0, 2.2, 2.32, "#2a4a78")] + [slab(t, t + .1, -.5, -.4, 0, 2.2, "#4a3a32") for t in (12.1, 16.0, 19.9, 23.8)] + clump(14.5, -2.4, 3.6, 4.0, "#7a9a48", "#8aa856")
    sep("440236314", "Biała ściana w podwórzu, ul. Nadrzeczna", "a long store behind the houses that turns a tall blank white wall to the street under one slope of sheet falling away from it, a brown rim on top; at its right a low white shed under corrugated sheet with plank doors, before it a car tent of blue canvas. The back and the grey wing between the two are guessed.",
        [22.9734159, 53.8542205], 34.1, 13.3, colors(white, brown, "#8a8078", "#bdb8ae"), .05, b, cap=[1, 21, 8, 12.5], low=[(-1, 35.1, -1, 14.3, 0)], seen="the white wall and its right end, from between the houses")
    # Pamięci Narodowej, from Przemysłowa
    sep = houses(street("ulica Przemysłowa", "2024-09"))
    ash, joint, tin, rust, pine, blue, dark = "#a5a09a", "#8a857f", "#cdd2d2", "#a5674c", "#a06a3a", "#4a5f8a", "#3a322e"
    F = wall(27.1)
    b = [across(0, 17.0, [(0, 0), (5.8, 0), (5.8, 5.0), (0, 6.2)], ash), across(17.0, 27.1, [(0, 0), (5.8, 0), (5.8, 3.9), (0, 4.75)], ash), sheet(-.2, 17.05, -.2, 6.1, 6.24, 4.95, "#a57a70", over=0, thick=.1), sheet(17.05, 27.3, -.05, 6.1, 4.78, 3.86, "#c9ccca", over=0, thick=.1)] + blockwork(F, 17.02, 27.08, 3.7, 4.75, joint, .26, .5)
    b += [sheet(21.2, 27.5, -3.7, 0, 2.2, 3.8, tin, over=0, thick=.06), sheet(16.6, 21.1, -2.6, 0, 1.95, 2.75, "#b5babb", over=0, thick=.06)] + [sheet(round(21.2 + .3 * k, 3), round(21.24 + .3 * k, 3), -3.7, 0, 2.27, 3.87, "#b0b6b6", over=0, thick=.03) for k in range(1, 21)] + [sheet(a, a + .5, -3.7, -2.9, 2.33, 2.67, rust, over=0, thick=.05) for a in (23.6, 25.0)] + [slab(t, t + .13, -3.55, -3.42, 0, 2.2, c) for t, c in ((21.3, blue), (21.65, pine), (27.25, pine))] + [slab(21.2, 27.4, -3.6, -3.45, 2.05, 2.2, pine)]
    b += [on(F, 21.6, 27.0, .02, 2.9, dark, out=.03), on(F, 22.0, 23.7, .05, 2.2, "#55483f", out=.05, pattern="timber_upright"), on(F, 25.7, 26.2, .05, 2.3, "#a5683f", out=.05), on(F, 26.3, 26.9, .1, 2.0, "#5a3f34", out=.05)] + lit(F, [(4.0, 1.2, 1.2, 2.2, 2), (9.0, 1.2, 1.2, 2.2, 2), (14.0, 1.2, 1.2, 2.2, 2)], "#6a5a4c") + [q for k in range(4) for q in clump(24.6 + .8 * k, -.5, 1.0, .7, "#5d8a3c", "#6d9a48", 4.2)]
    b += logs(16.8, 20.4, -5.6, .9, 9) + spruce(15.0, -10.0, 4.6, 9.0, "#4a6a4c") + spruce(18.4, -12.0, 3.4, 5.6, "#4f7050")
    sep("439594787", "Wiata z jasnej blachy w podwórzu, ul. Przemysłowa", "a row of stores along the end of a yard, seen past a boarded house: a wall of pale blocks and before its right end a shelter of bright corrugated sheet with two rusty patches, on posts of fresh pine and one painted blue. A maple and spruces hide the taller left half, which is guessed from the aerial picture and the height survey.",
        [23.0010125, 53.8422495], 27.1, 5.8, colors(ash, "#c9ccca", "#6a5a4c", "#8a8782"), .05, b, cap=[1, 16, .8, 5], low=[(-1, 28.1, -1, 6.8, 0)], seen="the right half")
    # Nadbrzeżna
    sep = houses(street("ulica Nadbrzeżna", "2024-08"))
    block, joint, tin, white, dark = "#9b9a94", "#7f7e79", "#8f999f", "#c9cbc8", "#33302e"
    F, R = wall(5.0, 0, 2.6), side(7.6, 11.1)
    b = [body([(2.6, 0), (7.6, 0), (7.6, 3.55), (2.6, 4.6)], 0, 11.1, block), pitch(2.3, 4.72, 8.1, 3.5, -.4, 11.4, tin, .13), pitch(2.3, 4.6, 8.1, 3.38, -.45, -.38, "#5a6266", .22), slab(0, 2.65, 6.9, 10.05, 0, 2.6, block), pitch(-.2, 2.55, 2.6, 3.4, 6.6, 10.3, tin, .1)] + blockwork(F, .02, 4.98, 0, 3.5, joint, .26, .5) + [on(R, 0, 11.1, 0, 3.5, white, out=.02)]
    b += lit(R, [(4.2, 1.0, 1.1, 2.1, 2), (8.0, 1.0, 1.1, 2.1, 2)], "#6a6a66", glass=dark) + leaf(R, 6.1, .95, .05, 2.1, dark, None) + pipes([(7.68, .1)], 3.5, "#b9bec0") + [face(F, z, c, out=o, near=o - .05) for z, c, o in (([(3.7, 0), (3.82, 0), (4.5, 2.2), (4.4, 2.2)], "#5a5048", .5), ([(4.1, 0), (4.2, 0), (4.7, 1.9), (4.6, 1.9)], "#7a6f64", .6), ([(4.6, 0), (4.75, 0), (4.85, 1.7), (4.72, 1.7)], "#6a5f56", .7))] + [slab(2.2, 5.2, -1.6, -.75, 0, .9, "#6d675f"), sheet(1.9, 5.6, -1.9, -.4, 1.0, 1.35, "#9aa0a2", over=0, thick=.05)]
    b += tree(1.6, -4.0, 5.6, 1.4, 6.4, ("#5f8038", "#6d9044", "#557534")) + net((-6.0, -9.4), (2.6, -9.2), "#2f5a48", high=1.35, gap=2.6) + gate((2.8, -9.2), (5.2, -9.15), 1.4, "#2f5a48", n=14) + gate((5.3, -9.15), (7.7, -9.1), 1.4, "#2f5a48", n=14) + net((7.9, -9.1), (14.0, -9.0), "#2f5a48", high=1.35, gap=2.6) + [slab(4.0, 7.0, -9.0, -.8, 0, .03, "#a59a86")]
    sep("440237331", "Szopa z pustaków w sadzie, ul. Nadbrzeżna", "a garden building of bare grey blocks under one slope of dull sheet, half hidden by a spreading tree, planks and old doors leaning at its corner; the side to the vegetable beds is whitened, with dark openings. A fence of green mesh with a wide gate runs along the boulevard. The left side and the back are guessed.",
        [22.9757642, 53.8518540], 7.6, 11.1, colors(block, tin, "#6a6a66", "#8a8782"), .05, b, cap=[3, 7, 1, 10], low=[(-1, 8.6, -1, 12.1, 0)], seen="the right part of the front and glimpses of the right side")
