"""Lipowiec: ulica Klubowa and the houses of Tartaczna between the old timber ones, house by house. Seen in Street View of August 2024.

Most of Klubowa is one design of the seventies: a two-storey cube under a low gable along the street, its right half pushed out a step at the ground floor with a terrace on top."""
from maja import flat_opening
from market import foliage, rail, writers
from market import dates as _dates
from plain import deeper, kit, pitched, shapes, spruce
from rozebrane_ulice import Timber

VIEW = {"name": "Google Street View, ulica Klubowa and ulica Tartaczna, August 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
LOGS = "440039915"

_CUBE = (1968, 1985, "cube house with a terrace")
DATES = {"440039896": _CUBE, "440039857": _CUBE, "440039935": _CUBE, "1191273973": (1975, 2005, "garage"), "440039946": _CUBE, "440039932": (1975, 1992, "cube house with stone piers"), "440039906": _CUBE, "440039921": _CUBE,
         LOGS: (1920, 1938, "timber house for two families, like the sawmill workers' houses of Tartaczna"), "440039911": _CUBE, "440039703": _CUBE, "440039849": (1975, 1990, "cube house with plank balconies"), "440039876": _CUBE, "440039923": (1990, 2008, "gabled house in the yard"),
         "440039660": (1950, 1970, "low house, loft raised later"), "440039943": _CUBE, "440039924": _CUBE, "440039888": (1978, 1992, "three-storey cube house"),
         "440039856": (1975, 1992, "house with a covered balcony"), "440039927": _CUBE, "440039834": (1970, 2000, "flat-roofed house in the yard"), "1085122220": (1975, 2005, "garage"), "440042804": (1972, 1985, "cube house with a stair tower"), "440039907": _CUBE, "440039815": (1975, 2005, "outbuilding"),
         "440042800": _CUBE, "440039919": (1968, 1985, "cube house, renewed about 2018"), "440039757": (1980, 1995, "house under a steep lopsided gable"), "440042762": (1930, 1970, "timber shed"), "440042737": (1985, 2000, "villa with a tall gable"), "440042797": (2005, 2020, "new gabled house"),
         "440042674": (1960, 1990, "house in an orchard"), "440042806": (1998, 2012, "bungalow under a tiled roof"), "1085122157": (2005, 2020, "long new house"), "440042812": (1985, 2005, "gabled house with a balcony"), "440042709": (1988, 2005, "corner house on brick columns")}


def black_house(old=False):
    """Klubowa 5: tarred boards over a skirt of upright ones, a porch on a red post, two brick chimneys. Empty today, its windows nailed up; `old` gives it glass again."""
    black, skirt, sheet, red, board = "#3b2f29", "#5e3a2a", ("#8a8780", "#85827b")[old], "#7c3a31", "#c9a26a"
    h = Timber((0, 15.9, 1.7, 9.3), 3.15, 6.9, black, sheet, kind="half_hip", gable="#4a3a31", plinth=.3, stone="#8d8a83", hip=.74)
    h.roofs[0]["overhang_m"] = .45
    h.skirt(1.15, skirt, sides=("front", "left", "right", "back"))
    p = h.porch(5.5, 8.8, 1.7, 2.7, black)
    h.on("front", 5.5, 8.8, .32, 1.15, skirt, .04, 0, p, pattern="timber_upright")
    h.lean(5.15, 9.15, 2.1, 2.72, 3.35, sheet)

    def hole(side, at, low, high, wide, plane=None):
        if old and plane is None:
            h.window(side, at, low, high, wide, rows=(.66,))
        elif old:
            h.glazed(side, at - wide / 2, at + wide / 2, low, high, plane, 2, 2)
        else:
            h.on(side, at - wide / 2 - .1, at + wide / 2 + .1, low - .08, high + .1, board, .09, 0, plane)

    hole("front", 4.5, 1.2, 2.65, 1.1)
    hole("front", 10.0, 1.2, 2.65, 1.0)
    hole("front", 12.6, 1.2, 2.65, 1.2)
    if old:
        hole("front", 2.0, 1.2, 2.65, 1.1)
    hole("front", 7.6, 1.25, 2.45, .85, p)
    h.on("front", 5.75, 6.65, .3, 2.4, red, .07, 0, p)
    h.bar(8.72, 8.84, p - .42, p - .3, 0, 2.75, red)
    h.bar(5.6, 6.9, p - .6, p, -.2, .25, "#a5a198")
    for side in ("left", "right"):
        for d in (4.4, 6.6):
            hole(side, d, 1.2, 2.6, .95)
        h.window(side, 5.5, 3.9, 5.2, .8, rows=(.5,))
    for t in (2.6, 6.0, 10.0, 13.4):
        hole("back", t, 1.2, 2.6, 1.0)
    for t in (5.0, 10.8):
        h.chimney(t, 5.3, "#b09a6c" if not old else "#8d5548", .5)
    return h.params("front", door=red)


BEFORE = {LOGS: (lambda p: black_house(True), "Drewniany dom dwurodzinny, ul. Klubowa 5",
                 "The black timber house of today before its windows were nailed up; the windows follow the openings seen in August 2024, their bars are estimates. Today: ")}


def pickets_on(t0, t1, d, color, high, gap, pier):
    """A picket fence between square masonry piers."""
    n = max(1, round((t1 - t0) / gap)); s = (t1 - t0) / n
    return [x for k in range(n + 1) for x in [dict(rect_m=[round(t0 + s * k - .2, 2), round(t0 + s * k + .2, 2), d - .2, d + .2], from_m=-.1, to_m=high + .3, color=pier, top=pier)]] \
        + [dict(rect_m=[round(t0 + .18 * k, 2), round(t0 + .18 * k + .07, 2), d - .03, d + .03], from_m=.15, to_m=high, color=color, top=color) for k in range(int((t1 - t0) / .18))]


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of August 2024")
    G, W, B, vine, ridge, loft, terrace, pickets, steps, wins, hip, loggia, piers = kit()
    hedge = ("#4f7a2f", "#5a8a35", "#456b2a")

    def house(street):
        low, cube = shapes(town, street)

        def klub(way, no, seen, w, d, wall, eave, top, step=(4.5, 1.25), bay=None, left=(), right=(), full=False, bars="#4a4644", slab="#c9c4b8", roof="#5a4a44", awning=None, planks=False, base=None, door=None, skirt=.95, frame=W, stair="#a5a198", blocks=(), back=None, over=.45, rails=True, **more):
            """The cube: `step` = (where the right half begins, how far the left stands back); `full` when the right half stands forward on both floors."""
            at, by = step
            deck = 3.95
            parts = [dict(kind="gable", ridge="parallel", ridge_m=top, rect_m=[0, w, 0 if full else by, d], overhang_m=over)]
            annexes = [] if full else [dict(rect_m=[at, w, 0, by + .02], height_m=deck)]
            if back:
                annexes.append(dict(rect_m=list(back[:4]), height_m=back[4]))
            face = 0 if full else by
            b = [*deeper(by, [x for q in left for x in flat_opening(*q, G, frame)]), *(x for q in right for x in (flat_opening(*q, G, frame) if q[2] < deck - .3 else deeper(face, flat_opening(*q, G, frame))))]
            if bay:
                b.append(dict(rect_m=[at, w, -.03, 0], from_m=skirt, to_m=deck, color=bay, top=bay))
            if rails:
                b += [dict(rect_m=[at - .15, w + .15, -.15, face + .02], from_m=deck - .02, to_m=deck + .14, color=slab, top=slab)]
                b += terrace(at - .1, w + .1, deck + .14, .1, slab, bars, planks=planks) if planks else rail(at - .1, w + .1, -.08, deck + .14, .95, bars, .16, ends=by)
            if awning:
                b.append(dict(rect_m=[at - .5, w + .4, -.5, by + .1], from_m=6.85, to_m=6.97, color=awning, top=awning))
                b += [dict(rect_m=[t, t + .08, -.1, -.02], from_m=deck, to_m=6.85, color=bars, top=bars) for t in (at, (at + w) / 2, w - .08)]
            if door is not None:
                b += deeper(by, [*flat_opening(door, 1.0, 1.0, 3.1, "#5f4a3e", W), *steps(door - .6, door + .6, 1.0, 5, stair), dict(rect_m=[door - .66, door - .61, -1.5, 0], from_m=.9, to_m=1.9, color=bars, top=bars)])
            cube(way, no, seen, wall, [], eave, roof_color=roof, plinth=skirt, plinth_color=base or "#8d8b86", trim=more.pop("trim", wall), storeys=[], drop=("annexes",), annexes=annexes, parts=parts, blocks=[*b, *blocks], **more)

        return low, cube, klub

    low, cube, klub = house("Klubowa")
    g2 = "#a3adb5"
    cube("440039896", "2", "a smooth blue-grey cube without a cornice, its narrow end to the street: two slit windows upstairs, one wide window low at the right, a blue spruce at the corner; fences of brown boards.", g2, [], 8.5, roof_color="#4d4a49", plinth=.8, plinth_color="#8b959d", trim=g2, storeys=[], drop=("annexes",),
         annexes=[dict(rect_m=[3.8, 9.42, 8.64, 12.86], height_m=4.4)], parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.4, rect_m=[0, 8.03, 0, 8.64], overhang_m=.15)],
         blocks=[*wins((1.8, .5, 5.6, 7.0), (3.0, .5, 5.6, 7.0), (5.7, 1.6, 2.2, 3.6)), *spruce(.6, -1.8, 5.0, 1.5, "#5d7a7c", "#7a9698"), *pickets(-1, 14, -8, "#6b3f2f", 1.6, .17)])
    k4 = "#dcdadd"
    klub("440039857", "4", "a pale cube: two windows at the left, a balcony with a light scrolled rail at the right under a sheet awning, steps with a rail between them; a dark red plinth and a low mesh fence.", 9.1, 12.3, k4, 7.5, 9.0, (4.9, 1.0), left=[(2.6, 1.5, 4.9, 6.3), (2.6, 1.5, 1.9, 3.3)], right=[(7.0, 2.0, 1.9, 3.3), (7.0, 2.2, 4.2, 6.3)],
         door=4.2, bars="#8d8a86", awning="#6b6f6b", base="#7a5a50")
    k1 = "#e9e7e2"
    cube("440039935", "1", "a white cube under a low brown hip with a gabled loft window in the middle, its door side hidden behind a great blue spruce.", k1, [], 7.7, roof_color="#7a4f40", plinth=.8, trim="#cfccc4", storeys=[], drop=("annexes",), annexes=[dict(rect_m=[0, 5.2, 9.48, 11.33], height_m=6.8)], parts=[hip(8.9, 8.9, 0, 9.5, .7)],
         blocks=[*wins((7.0, 1.5, 4.9, 6.4), (7.0, 1.5, 1.9, 3.3), frame="#b58a5a"), *deeper(1.4, wins((2.2, 1.5, 4.9, 6.4), (2.2, 1.5, 1.9, 3.3), frame="#b58a5a")), dict(rect_m=[3.0, 6.2, 1.6, 5.0], from_m=7.9, to_m=9.2, color=k1, top=k1), dict(rect_m=[2.6, 6.6, 1.2, 5.2], from_m=9.2, to_m=9.36, color="#7a4f40", top="#7a4f40"),
                 *deeper(1.6, wins((4.6, 1.9, 8.2, 9.05), frame="#b58a5a")), *spruce(4.6, -3.2, 7.8, 2.5, "#54706f", "#6f8c8c"), *foliage([(-9, -1, 0, 2.6)], d=-7, size=.5, colors=hedge)])
    cube("1191273973", "1A", "a low flat-roofed outbuilding in the yard; only its roof and measured height are known, the front is an estimate.", "#d5d0c5", [], 4.0, roof_color="#6b6a68", plinth=.2, storeys=[], blocks=[*flat_opening(3.0, 2.6, .1, 2.5, "#7a5a4a", "#b5b0a5"), *wins((9.0, 1.4, 1.2, 2.3))], name="Budynek w podwórzu")
    k6 = "#c9c7ae"
    klub("440039946", "6", "a yellow-green roughcast cube: along the whole upper floor a loggia behind rails of brown planks under the deep edge of the roof, a pale blue tiled plinth, a fence of dark red boards.", 8.9, 13.3, k6, 7.0, 8.9, (4.7, 1.2), left=[(2.6, 2.0, 2.0, 3.4), (2.7, 1.9, 4.9, 6.4)], right=[(6.8, 2.2, 2.0, 3.4), (6.6, 2.6, 4.2, 6.4)],
         rails=False, base="#7fa5b5", door=4.1, bars="#54423a", roof="#54463f", back=(0, 3.4, 9.2, 13.3, 1.0),
         blocks=[dict(rect_m=[-.1, 9.0, -.5, 1.22], from_m=3.9, to_m=4.08, color="#54423a", top="#8d8a83"), *(dict(rect_m=r, from_m=4.25 + .3 * k, to_m=4.45 + .3 * k, color="#54423a", top="#54423a") for k in range(3) for r in ([-.1, 9.0, -.5, -.44], [-.1, -.04, -.5, 1.2], [8.94, 9.0, -.5, 1.2])),
                 dict(rect_m=[-.5, 9.4, -.9, 1.3], from_m=6.95, to_m=7.25, color="#54463f", top="#54463f"), *(dict(rect_m=[t, t + .1, -.48, -.38], from_m=4.0, to_m=6.95, color="#54423a", top="#54423a") for t in (0, 4.4, 8.8)), *pickets(-1, 12, -8, "#6b2f2c", 1.5, .18)])
    k3 = "#ebe9e4"
    stone = "#8d8a7d"
    cube("440039932", "3", "a wide white cube: at the left a garage door of brown boards, over it a window and a dark covered loggia faced with stone, at the right a corner terrace on a stone pier, two blue spruces; a brown fence between piers of grey blocks.", k3, [], 7.5, roof_color="#5a443c", plinth=.5, plinth_color="#a5604d", trim="#d5d2ca", storeys=[], drop=("annexes",),
         annexes=[dict(rect_m=[9.48, 12.49, 1.16, 2.8], height_m=.4)], parts=[ridge(8.8, 12.49, 0, 9.74, .5)],
         blocks=[dict(rect_m=[.2, 4.4, -.04, 0], from_m=4.2, to_m=7.3, color=stone, top=stone), *deeper(-.04, wins((2.6, 2.2, 4.4, 6.5), frame="#5a3f35")), *terrace(0, 4.6, 4.2, .9, k3, "#54423a", planks=True), dict(rect_m=[-.3, 4.9, -1.2, 0], from_m=7.0, to_m=7.2, color="#54423a", top="#5a443c"), *wins((2.4, 2.2, 2.4, 3.8), frame="#5a3f35"),
                 *flat_opening(2.3, 2.6, 0, 2.0, "#5a3a30", "#5a443c"), *deeper(1.2, wins((6.6, 1.6, 2.2, 3.6), frame="#5a3f35")), *deeper(2.8, [*flat_opening(10.6, 1.0, .5, 2.7, "#54382d", "#5a3f35"), *wins((11.0, 1.6, 4.4, 6.5), frame="#5a3f35")]), *terrace(9.4, 12.5, 4.1, 1.6, k3, "#54423a", d=2.8, planks=True), dict(rect_m=[12.0, 12.45, 1.25, 1.7], from_m=0, to_m=7.1, color=stone, top=stone),
                 *spruce(-1.8, -3.2, 5.2, 2.0, "#5a7573", "#76918f"), *spruce(5.8, -2.6, 5.6, 1.7, "#5a7573", "#76918f"), *piers(-2, 18, -7.5, 5, "#a5a39b", "#b5b3ab", "#5a4038", 1.6, 1), *pickets(-2, 18, -7.5, "#5a4038", 1.4, .18)])
    klub("440039906", "8", "a white cube with a grey field under its roof, the bay at the right grey with white stripes and a dark edge, on it a terrace behind a light scrolled rail; a fence of wide dark planks on grey blocks.", 8.9, 12.9, "#e6e5e1", 7.6, 8.9, (4.3, 1.2), bay="#8d9098", left=[(2.6, 1.8, 4.9, 6.3), (2.6, 1.8, 1.9, 3.4)], right=[(6.6, 2.0, 1.9, 3.4), (6.5, 2.0, 4.15, 6.3)],
         bars="#6b6a6d", slab="#3f4145", base="#6f7278", roof="#4a4a4d", door=.9, blocks=[dict(rect_m=[4.3, 8.9, -.05, -.03], from_m=y, to_m=y + .09, color="#e6e5e1", top="#e6e5e1") for y in (1.5, 3.55)] + deeper(1.2, [dict(rect_m=[0, 8.9, -.02, 0], from_m=6.7, to_m=7.6, color="#8d9098", top="#8d9098")]) + piers(-2, 14, -8, 5.3, "#3d3a3a", "#4a4646", "#4d4140", 1.6, 5))
    klub("440039921", "10", "a grey roughcast cube left as it was built: a brick-red plinth, steps with a rail to the door in the corner of the bay, the terrace behind a light rail, an aerial on a mast, a rusty mesh fence and a lawn.", 9.1, 12.4, "#b5b5b4", 7.5, 9.0, (4.6, 1.2), left=[(2.6, 1.9, 4.9, 6.3), (2.6, 1.9, 1.9, 3.3)], right=[(6.8, 2.5, 1.9, 3.5), (6.5, 2.0, 4.15, 6.3)],
         bars="#6b4a42", slab="#7a4a40", base="#6b3f36", door=4.0, roof="#5a3d36", blocks=[dict(rect_m=[9.2, 9.25, -.1, -.05], from_m=3, to_m=9.8, color="#54423d", top="#54423d"), *rail(-2, 12, -8, 0, 1.4, "#7a4a3c", .5)])
    mint = "#a3cfb0"
    klub("440039911", "12", "a mint green cube with white windows, a sandstone-coloured plinth, curly black rails on its terrace and an awning of sheet over it; a fence with brick piers.", 9.0, 11.9, mint, 7.5, 8.9, (4.6, 1.2), left=[(2.5, 1.7, 4.9, 6.3), (2.5, 1.9, 1.9, 3.3)], right=[(6.8, 2.2, 1.9, 3.5), (6.3, 2.0, 4.15, 6.3)],
         awning="#6f7a76", bars="#3d4644", slab="#7fae8e", base="#c08a5a", door=3.9, roof="#54605a", blocks=piers(-5, 0, -8, 2.5, "#b5714d", "#8d5040", "#3d4644", 1.6, 1))
    klub("440039703", "11", "a white cube deep in the plots behind the street; seen only over the roofs, so its openings are estimates after its neighbours.", 8.9, 11.8, "#e3e2de", 7.5, 9.0, (4.55, 1.9), left=[(2.4, 1.6, 4.9, 6.3), (2.4, 1.6, 1.9, 3.3)], right=[(6.8, 2.0, 1.9, 3.3), (6.6, 2.0, 4.15, 6.3)], door=3.9)
    k7 = "#c2b49e"
    cube("440039849", "7a", "a beige cube on a tall basement faced with crazy stone: two balconies of dark brown planks one above the other at the right, a deep brown roof edge, a wooden canopy over the drive; a trimmed hedge along the fence.", k7, [], 7.9, roof_color="#5a3f37", plinth=1.5, plinth_color="#9a6f5d", trim="#a5967f", storeys=[], parts=[ridge(9.4, 9.1, 0, 8.4, .6)], drop=("annexes",),
         blocks=[*wins((2.6, 1.5, 5.4, 6.8), (2.6, 1.5, 2.4, 3.9), (6.6, 2.4, 5.0, 6.9), (6.6, 2.4, 2.1, 3.9)), *terrace(4.7, 8.9, 4.75, 1.1, k7, "#4d3832", planks=True), *terrace(4.7, 8.9, 1.9, 1.1, k7, "#4d3832", planks=True), *foliage([(-3, 13, .3, 2.6)], d=-8, size=.5, colors=hedge), *rail(-4, 14, -8.5, .1, 1.5, "#5a3a33", .2)])
    oc = "#c48f3e"
    cube("440039876", "14", "an ochre house in two steps: the taller right half stands forward over a garage, the olive left half back with a balcony and a flight of red steps to the door; a small attic window in each, a fence with sun rays in its gates.", oc, [], 8.8, roof_color="#54463f", plinth=.9, plinth_color="#8d8b86", trim="#a5762f", storeys=[], drop=("annexes",),
         annexes=[dict(rect_m=[0, 4.65, 0, 1.3], height_m=.5)], parts=[ridge(9.7, 9.0, 1.3, 9.3, .4), dict(kind="flat", ridge="parallel", ridge_m=9.3, eave_m=8.8, rect_m=[4.6, 9.0, 0, 1.35])],
         blocks=[*deeper(1.3, [dict(rect_m=[0, 4.6, -.03, 0], from_m=4.6, to_m=8.6, color="#a5904d", top="#a5904d"), *deeper(-.03, wins((2.4, 1.9, 5.1, 7.0), (2.4, 1.4, 7.7, 8.15))), *wins((2.4, 1.9, 2.5, 3.9)), *terrace(-.1, 4.6, 4.75, 1.2, "#c9bda5", "#3f3a36")]), *wins((6.8, 2.1, 5.4, 6.9), (6.8, 2.1, 2.5, 4.0), (6.8, 1.4, 7.9, 8.35)),
                 *flat_opening(6.8, 2.6, 0, 1.9, "#5a4038", "#8d8b86"), *(dict(rect_m=[.2 + .3 * k, .2 + .3 * k + .3, -.1, 1.3], from_m=-.1, to_m=.3 + .2 * k, color="#8d4a3a", top="#a5604d") for k in range(10)), *rail(3.0, 4.5, -.05, 2.2, .9, "#3f3a36", .16), *spruce(4.4, -2.6, 5.4, 1.1)])
    k9 = "#e5e0d5"
    low("440039923", "9", "Dom w głębi podwórza", "a cream house deep in its garden under a steep wine-red roof, a gabled wing with a balcony in the middle of its front, a brown shed beside it; pines behind.", k9, "#8d3f3f", [(8.8, 1.3)], eave=3.4, sill=1.2, high=1.4, plinth=.5, gable=k9, side=k9, trim="#c9c2b3", frame=W, drop=("annexes",), parts=[ridge(7.4, 10.14, 2.52, 11.57, .5)],
        blocks=[dict(rect_m=[2.8, 7.36, 0, 2.6], from_m=0, to_m=4.4, color=k9, top=k9), *pitched(5.08, 2.6, 4.4, 2.5, -.3, 6.5, k9, "#8d3f3f"), *wins((5.08, 1.6, 1.2, 2.6)), *deeper(-.3, wins((5.08, 1.3, 4.4, 6.0))), *terrace(3.4, 6.8, 3.3, .9, "#c9c2b3", "#54423a")])
    k77 = "#dcc9a0"
    low("440039660", "7", "Dom z miętową facjatą", "a low cream house with a wide flat-topped loft in mint-coloured boards, one broad window in its middle and a slit at each side, dark red roof edges; a hedge clipped in arches over the fence, pines at the side.", k77, "#6b3f3a", [(3.0, 1.9), (8.0, 1.9)], eave=3.6, sill=1.3, high=1.4, plinth=.5, gable=k77, side=k77, trim="#b5a47c", frame=W, chimney="#8d5548",
        drop=("annexes",), annexes=[dict(rect_m=[0, 10.09, 8.9, 13.0], height_m=3.2)], parts=[ridge(7.5, 10.09, 0, 8.94, .55)],
        blocks=[*loft(1.2, 8.9, 3.9, 6.5, "#b3cdb8", "#6b3f3a", [(3.0, 1.4, 5.3, 5.9), (5.4, 2.0, 4.6, 6.0), (7.9, 1.4, 5.3, 5.9)], d=.5, deep=4.2), *foliage([(a, a + 2.6, 0, 2.3) for a in (-2.5, .6, 3.7, 6.8)], d=-7, size=.46, colors=hedge)])
    k16 = "#cfc0aa"
    klub("440039943", "16", "a beige cube under the widest roof of the street, carried over the terrace on dark timber posts, rails with crosses, the number 16 on the bay; a tall hedge and a grey gate.", 8.9, 13.0, k16, 7.4, 9.1, (4.5, 1.4), left=[(2.6, 1.5, 5.0, 6.4), (2.6, 1.6, 2.0, 3.4)], right=[(6.8, 2.0, 2.0, 3.5), (6.2, 1.8, 4.15, 6.3)], rails=False, roof="#4a3a36", door=3.7, over=.9,
         blocks=[dict(rect_m=[4.3, 9.1, -.15, 1.42], from_m=3.93, to_m=4.1, color="#b5a68f", top="#b5a68f"), *(dict(rect_m=[4.4, 9.0, -.1, -.02], from_m=y, to_m=y + .09, color="#4a342c", top="#4a342c") for y in (4.25, 4.95)), *(dict(rect_m=[4.4 + .38 * k, 4.46 + .38 * k, -.09, -.03], from_m=4.3, to_m=5.0, color="#4a342c", top="#4a342c") for k in range(13)),
                 *(dict(rect_m=[t, t + .16, -.12, .04], from_m=4.1, to_m=7.2, color="#4a342c", top="#4a342c") for t in (4.5, 6.6, 8.8)), *foliage([(-1, 12, 0, 2.2)], d=-8, size=.5, colors=hedge)])
    li = "#c3bac2"
    cube("440039924", "18", "a lilac-grey cube under a deep brown roof: the right half stands forward over a sunken garage, its loggia framed in wine-red posts and full of flowers; steps with a rail over a wine-red plinth.", li, [], 7.8, roof_color="#54403a", plinth=1.2, plinth_color="#6b3f40", trim="#a59ba5", storeys=[], drop=("annexes",),
         annexes=[dict(rect_m=[0, 4.4, 0, 1.32], height_m=.4)], parts=[ridge(9.0, 8.9, 0, 13.0, .8)], chimney="#8d5548",
         blocks=[*deeper(1.3, [*wins((2.3, 1.8, 5.2, 6.5), (2.3, 1.9, 2.3, 3.7)), *flat_opening(4.0, .8, 1.2, 3.3, "#5a3a35", W)]), *wins((6.6, 2.2, 2.3, 3.8)), dict(rect_m=[4.5, 8.8, -.03, 0], from_m=4.4, to_m=7.0, color="#a59aa0", top="#a59aa0"), *deeper(-.03, wins((6.6, 2.6, 4.6, 6.5))), *terrace(4.3, 8.9, 4.4, .8, "#a59ba5", "#6b2f33"),
                 *(dict(rect_m=[t, t + .09, -.78, -.69], from_m=4.4, to_m=7.0, color="#6b2f33", top="#6b2f33") for t in (4.32, 5.8, 7.3, 8.8)), *foliage([(4.5, 8.8, 4.9, 5.4)], d=-.85, size=.2, colors=("#c9506b", "#b53f55", "#5f8a35")), *flat_opening(6.6, 2.4, 0, 1.8, "#3d3434", "#6b3f40"), *deeper(1.3, steps(2.9, 4.4, 1.2, 6, "#8d5a50")), *rail(2.9, 4.4, -.4, .4, .9, "#54423d", .16)])
    k20 = "#c9cac9"
    cube("440039888", "20", "a tall pale grey cube of three floors: two long balconies of dark planks across the whole front, the lower one hung with red geraniums, brick under it, brown windows on every floor; a picket fence on brick piers with white corners.", k20, [], 10.2, roof_color="#5a5654", plinth=1.6, plinth_color="#a5683f", trim="#b0b1b0", storeys=[], parts=[ridge(10.7, 9.0, 0, 9.8, .2)],
         blocks=[*wins(*[(t, 2.0, a, b) for t in (2.2, 6.7) for a, b in ((2.2, 4.0), (5.2, 6.9), (8.4, 9.4))], (2.2, 1.8, .2, 1.3), (6.5, 2.0, .7, 1.3), frame="#54382f"), *terrace(-1.1, 9.0, 1.95, 1.3, "#b0aeaa", "#453631", planks=True), *terrace(-.6, 9.0, 4.95, 1.3, "#b0aeaa", "#453631", planks=True), *(dict(rect_m=[t, t + .1, -1.3, -1.2], from_m=0, to_m=5.0, color="#453631", top="#453631") for t in (-1.0, 8.9)),
                 *foliage([(a, a + .9, 2.2, 2.9) for a in (-.8, 1.2, 3.3, 5.6, 7.8)], d=-1.35, size=.22, colors=("#c43f45", "#d5555a", "#4f7a2f", "#a83238")), *(x for t in (-3, 1.3, 5.6, 9.9) for x in [dict(rect_m=[t, t + .5, -7.2, -6.7], from_m=0, to_m=1.7, color="#a5623f", top="#8d5040"), dict(rect_m=[t - .03, t + .1, -7.23, -6.67], from_m=.1, to_m=1.6, color="#e0ddd5", top="#e0ddd5")]), *pickets(-3, 10, -6.9, "#4a3630", 1.4, .2)])

    low, cube, klub = house("Tartaczna")
    t3 = "#e8e6e1"
    cube("440039856", "3", "a house in white siding: a covered balcony with brown timber rails over the right half, a round-topped loft window above it, steps with a lattice between; a black iron fence with thujas.", t3, [], 7.2, roof_color="#4a3a37", plinth=.9, plinth_color="#8d4f45", trim="#cfccc5", storeys=[], drop=("annexes",), walls="timber", annexes=[dict(rect_m=[0, 4.6, 0, 1.5], height_m=.6)], parts=[hip(9.9, 9.0, 0, 9.6, .7)],
         blocks=[*deeper(1.5, wins((2.6, 1.5, 4.6, 6.0), (2.6, 1.5, 1.7, 3.1))), *wins((6.9, 2.2, 1.7, 3.2), (6.6, 2.4, 4.4, 6.2)), *terrace(4.2, 9.0, 4.1, 1.1, "#8d8378", "#5a3d33"), *(dict(rect_m=[t, t + .14, -1.1, -.96], from_m=4.1, to_m=7.0, color="#5a3d33", top="#5a3d33") for t in (4.25, 8.85)), dict(rect_m=[3.9, 9.4, -1.5, .4], from_m=7.0, to_m=7.22, color="#4a3a37", top="#4a3a37"),
                 dict(rect_m=[5.4, 7.8, .6, 4], from_m=7.4, to_m=8.9, color=t3, top=t3), *deeper(.6, wins((6.6, 1.1, 7.7, 8.8))), *pitched(6.6, 1.6, 8.9, .6, .3, 4.4, t3, "#4a3a37"), *deeper(1.5, steps(3.6, 4.6, .9, 5, "#a5a198")), dict(rect_m=[4.3, 4.6, -.6, -.5], from_m=.2, to_m=3.6, color="#6b4a3d", top="#6b4a3d"), *(x for t in (3.4, 5.2, 7.2, 9.4) for x in spruce(t, -2.5, 2.6, .6)), *rail(-5, 12, -5, .2, 1.2, "#2f3033", .18)])
    t7 = "#b5aa94"
    klub("440039927", "7", "a grey-beige cube with a ground floor of dark pebbledash: a balcony with a rusty rail along the whole front, two windows upstairs, a red roof edge; lilacs and a low hedge in front.", 9.05, 11.3, t7, 7.1, 8.4, (4.5, 1.3), bay="#8d8a86", left=[(2.3, 1.8, 4.9, 6.3), (2.3, 1.8, 1.9, 3.3)], right=[(6.8, 1.9, 1.9, 3.3), (6.6, 1.6, 4.1, 6.3)],
         rails=False, roof="#7a4038", over=.15, back=(6.14, 9.05, 9.39, 11.28, 3.8), blocks=[dict(rect_m=[-.2, 9.4, -.2, 1.32], from_m=3.93, to_m=4.1, color="#8d4f40", top="#a5a198"), *rail(-.2, 9.4, -.18, 4.1, 1.0, "#7a4a3c", .16, ends=1.45), *foliage([(-3, 4, 0, 1.5), (5, 12, 0, 2.9)], d=-5, size=.5, colors=hedge)])
    cube("440039834", "9A", "a low white house with a flat roof at the end of a paved drive: one small window over another, a dark door up a flight of outside steps.", "#e0dfda", [], 5.3, roof_color="#6b6a68", plinth=.4, plinth_color="#8d8b86", storeys=[], parts=[dict(kind="flat", ridge="parallel", ridge_m=5.3)], drop=("annexes",), annexes=[dict(rect_m=[0, 2.9, 0, 4.8], height_m=2.2)],
         blocks=[*wins((4.6, 1.2, 3.4, 4.4), (4.6, 1.2, 1.0, 2.0), (9.8, 1.4, 3.4, 4.6)), *flat_opening(7.2, 1.0, 2.2, 4.3, "#4d4a49", W), *(dict(rect_m=[7.8 + .3 * k, 8.1 + .3 * k, -1.1, 0], from_m=0, to_m=2.2 - .2 * k, color="#c5c3bc", top="#c5c3bc") for k in range(10)), dict(rect_m=[6.6, 7.8, -1.1, 0], from_m=0, to_m=2.2, color="#c5c3bc", top="#c5c3bc")], name="Dom w podwórzu")
    cube("1085122220", "8A", "a long flat garage behind the houses; its doors are estimates.", "#a9a6a0", [], 4.4, roof_color="#6b6a68", plinth=.2, storeys=[], blocks=flat_opening(2.7, 2.8, .1, 2.7, "#6f6a64", "#8d8b86"), name="Budynek gospodarczy")
    t10 = "#a39f98"
    cube("440042804", "10", "a plain grey roughcast cube of the seventies: windows in pairs, a broad and a narrow one on each floor, three square vents under the roof, and standing back at the left a stair tower with four slots framed in red-brown; a rusty gate, a pole before the door.", t10, [], 8.1, roof_color="#54504d", plinth=1.0, plinth_color="#8b8782", trim=t10, storeys=[], drop=("annexes",),
         annexes=[dict(rect_m=[0, 2.85, 0, 2.5], height_m=.3)], parts=[ridge(8.7, 9.98, 0, 13.5, .25)],
         blocks=[*wins((6.0, 2.3, 5.2, 6.7), (8.5, .9, 5.2, 6.7), (6.0, 2.3, 2.0, 3.5), (8.5, .9, 2.0, 3.5)), *(dict(rect_m=[t, t + .5, -.03, 0], from_m=7.2, to_m=7.75, color="#4d3f3b", top="#4d3f3b") for t in (4.9, 5.8, 6.7)), *deeper(2.5, [dict(rect_m=[.7, 2.3, -.03, 0], from_m=.9, to_m=7.5, color="#8f8b85", top="#8f8b85"), *deeper(-.03, wins(*[(1.5, 1.2, y, y + .6) for y in (2.3, 3.8, 5.3, 6.7)], frame="#7a4038"))]),
                 *rail(-9, 12, -7, 0, 1.3, "#7a4a3c", .4)])
    t11 = "#c2ac8d"
    klub("440039907", "11", "a beige cube: a bay at the right with a terrace on it under a sheet awning on dark red posts, potted flowers, wide white windows; a grey slatted gate.", 8.9, 11.7, t11, 7.2, 8.8, (4.6, 1.3), left=[(2.4, 1.9, 4.8, 6.2), (2.3, 2.1, 1.9, 3.3)], right=[(6.6, 2.4, 1.8, 3.4), (6.4, 2.4, 4.15, 6.2)], awning="#6f8a78", bars="#6b4038", slab="#a5906f", door=3.9, roof="#7a4a3f", base="#a5a198",
         back=(0, 8.9, 9.2, 11.7, 6.2))
    cube("440039815", "13a", "a flat outbuilding in the yard behind 13; only its measured height is known.", "#b8ada0", [], 5.3, roof_color="#6b6a68", plinth=.2, storeys=[], blocks=[*wins((2.4, 1.4, 3.2, 4.4), (7.2, 1.4, 3.2, 4.4)), *flat_opening(2.4, 2.5, .1, 2.4, "#7a5a4a", "#8d8b86"), *flat_opening(7.0, 2.5, .1, 2.4, "#7a5a4a", "#8d8b86")], name="Budynek w podwórzu")
    cube("440042800", "12a", "a grey two-storey house deep behind the old timber ones, under a low hip; seen small at the end of the yard, so the openings are estimates.", "#b3b0a8", [(1.7, (3.6, 7.0)), (4.7, (3.6, 7.0))], 7.5, roof_color="#54504d", plinth=.9, parts=[hip(9.6, 8.9, 0, 12.6, .5)], drop=("annexes",))
    t15 = "#dddcd9"
    oak = "#a8693a"
    cube("440039919", "15", "a cube renewed throughout: smooth white walls, an upright band of honey-coloured boards between the windows and more of them across the ground floor, a thin graphite hip with broad eaves and solar panels; a slatted graphite fence with golden thujas.", t15, [], 5.9, roof_color="#3f4245", plinth=.3, plinth_color="#8d8d8d", trim=t15, storeys=[], frame="#3f4245", drop=("annexes",),
         parts=[hip(6.9, 9.02, 0, 12.71, .8)], blocks=[dict(rect_m=[4.0, 4.7, -.05, 0], from_m=.3, to_m=5.8, color=oak, top=oak, pattern="timber"), dict(rect_m=[0, 4.0, -.05, 0], from_m=.3, to_m=2.9, color=oak, top=oak, pattern="timber"), *deeper(-.05, wins((2.1, 1.9, 1.0, 2.5), frame="#3f4245")), *wins((2.1, 2.0, 3.9, 5.3), (5.8, 1.2, 3.9, 5.3), frame="#3f4245"),
                dict(rect_m=[2.5, 6.5, 2.2, 2.35], from_m=6.75, to_m=7.15, color="#2d3440", top="#2d3440"), *spruce(-.5, -2, 3.0, .9, "#8a9a3a", "#a5b34a"), *spruce(3.6, -2.2, 3.2, 1.0, "#a5a53a", "#b8b84a"), *piers(-9, 12, -4.5, 4.2, "#9a9b9c", "#85878a", "#3f464b", 1.6, 7)])
    t17 = "#cfdcc6"
    town("440039757", "Dom pod wysokim szczytem, ul. Tartaczna 17A", "a pale mint house with a lopsided gable to the street, the left slope falling steeply, the right one long; a balcony of near-black planks across the whole width, a small window high in the gable, a row of thujas before it.",
         dict(wall=t17, side=t17, gable=t17, trim="#b0bda5", plinth="#8d8b86", roof="#453a37", frame=W, door="#4a3a33", glass=G, rail="#3d302b", stone="#a5a198", chimney="#54504d"), eave_m=5.6, plinth_m=.6, drop=("annexes",), roof=dict(dormers=[], overhang_m=.7, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.4, rect_m=[0, 9.7, 0, 11.0], verge_m=.8)]), storeys=[], front=dict(doors=[]),
         blocks=[*wins((3.9, 2.6, 4.0, 5.9), (2.2, 1.8, 1.2, 2.7), (7.0, 2.0, 1.2, 2.7)), *wins((4.4, .8, 7.0, 7.6), frame="#453a37"), *terrace(-.2, 9.9, 3.5, 1.2, "#b5b2aa", "#3d302b", planks=True), *(x for t in (-3, -1.4, .2, 1.8, 3.4, 5.0, 6.6) for x in spruce(t, -4, 3.6, .75))])
    low("440042762", "22A", "Stara szopa w podwórzu", "a dark boarded shed under grey sheets far back in the yard, seen over the garden between two houses; the doors are estimates.", "#54453a", "#85837d", [], eave=4.0, plinth=.2, walls="timber", gable="#54453a", side="#54453a", drop=("annexes",), parts=[ridge(6.7, 9.5, 0, 6.5, .3)],
        blocks=[*flat_opening(4.7, 2.8, .1, 2.9, "#463930", "#3b302a"), dict(rect_m=[4.66, 4.74, -.1, 0], from_m=.1, to_m=2.9, color="#2f2722", top="#2f2722")])
    t24 = "#a9a294"
    cube("440042737", "24", "a grey-beige villa of three floors: a steep tall gable at the left with two balconies of brown rails, the rest flat-topped with a pointed skylight on the roof, red-brown roof edges and tall chimney; columnar thujas and a wide picket fence.", t24, [], 9.2, roof_color="#8d4238", plinth=1.8, plinth_color="#6f6a64", trim="#948d7f", storeys=[], drop=("annexes",),
         parts=[ridge(9.8, 8.6, 0, 9.5, .3)], chimney="#a5a39b",
         blocks=[*pitched(1.5, 2.6, 5.6, 6.2, -.5, 7.5, t24, "#8d4238"), *deeper(-.5, [*wins((1.8, 1.4, 7.0, 8.4), (1.8, 1.4, 4.3, 5.8), frame="#54382f")]), *terrace(.2, 3.4, 6.6, 1.0, "#948d7f", "#6b4034", d=-.4), *terrace(.2, 3.4, 3.8, 1.0, "#948d7f", "#6b4034", d=-.4), *wins((5.9, 1.9, 7.0, 8.2), (5.9, 1.9, 4.4, 5.8), (1.8, 1.4, .5, 1.5), (5.9, 1.6, .5, 1.5), frame="#54382f"),
                 *pitched(5.9, .9, 9.5, 1.5, .6, 3.4, "#59708a", "#8d4238"), *(x for t in (3.5, 6.2, 9.6) for x in spruce(t, -2.4, 4.2, .6)), *pickets(-6, 13, -7, "#54423a", 1.5, .2)])
    t30, mid = "#8b8f9c", "#dcdcdb"
    cube("440042797", "30a", "a new house, gable to the street: a blue-grey top with two tall windows, a white band below with a long graphite strip joining its two windows, a garage at the right and a sheltered door against red brick at the left; a fence of graphite slats.", t30, [], 7.0, roof_color="#3d3f43", plinth=.3, plinth_color="#77797d", trim=t30, storeys=[], drop=("annexes",),
         annexes=[dict(rect_m=[0, 3.0, 0, 2.32], height_m=.2)], parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.8, rect_m=[0, 8.4, 0, 11.9], overhang_m=.5)],
         blocks=[dict(rect_m=[0, 8.4, -.1, 2.4], from_m=3.0, to_m=6.0, color=mid, top=mid), dict(rect_m=[0, 8.4, 0, 2.4], from_m=6.0, to_m=7.0, color=t30, top=t30), *wins((3.0, .8, 6.7, 8.1), (5.6, .8, 6.7, 8.1), frame="#3d3f43"), *deeper(-.1, [dict(rect_m=[1.9, 7.1, -.03, 0], from_m=4.1, to_m=5.5, color="#3d3f43", top="#3d3f43"), *deeper(-.03, wins((2.8, 1.7, 4.2, 5.4), (6.0, 1.6, 4.3, 4.8), frame="#3d3f43"))]),
                 *flat_opening(5.7, 2.6, .05, 2.3, "#45474b", "#6f7278"), *deeper(2.32, [dict(rect_m=[0, 3.0, -.03, 0], from_m=0, to_m=3.0, color="#a5503f", top="#a5503f", pattern="brick"), *deeper(-.03, flat_opening(1.7, 1.1, .2, 2.4, "#3d3f43", "#3d3f43"))]), dict(rect_m=[.1, .4, .1, .4], from_m=0, to_m=3.0, color="#8d8f94", top="#8d8f94"), *piers(-7, 12, -8, 4.7, "#a5a6a8", "#8d8f92", "#34373b", 1.6, 8)])
    gr = "#c5c2b5"
    low("440042674", "32", "Dom w sadzie", "a low house deep in an orchard under blue-green sheets, its green roof edge just seen between the trees; a long wing runs to the street and a shorter one to the garden. The front itself is hidden, the openings are estimates.", gr, "#6f8785", [(2.2, 1.4), (6.0, 1.4), (9.8, 1.4), (13.0, 1.4)], eave=3.3, plinth=.4, gable=gr, side=gr, drop=("annexes",),
        parts=[ridge(6.4, 23.65, 2.03, 9.66, .4), dict(kind="gable", ridge="perpendicular", ridge_m=5.6, eave_m=3.3, rect_m=[15.51, 23.65, 0, 4.5], overhang_m=.3)], blocks=[*foliage([(-4, 1, .8, 3.4), (4, 8, .8, 3.6), (11, 16, .8, 3.2)], d=-11, size=.6, colors=hedge), *rail(-4, 22, -20, 0, 1.3, "#3f6b54", .6)])
    t34 = "#e6e2d8"
    cube("440042806", "34", "a white bungalow under a many-sided red tiled roof: a gabled porch with an arched window over a brick-framed door, a garage under its own hip at the right, clipped thujas along the wall, two great trees at the road.", t34, [], 3.2, roof_color="#a5493a", plinth=.4, plinth_color="#a5604d", trim="#cfcabf", storeys=[], drop=("annexes",),
         parts=[hip(5.7, 16.1, 0, 9.5, .7), dict(kind="hip", ridge="perpendicular", ridge_m=4.9, rect_m=[14.0, 20.2, .6, 8.9], overhang_m=.5)], chimney="#8d4a3f",
         blocks=[*pitched(5.0, 2.3, 3.2, 1.7, -1.2, 4.5, t34, "#a5493a"), *deeper(-1.2, flat_opening(5.0, 1.5, 3.4, 4.1, "#4d5a62", "#8d4a3f")), *(dict(rect_m=[t, t + .35, -1.2, -.85], from_m=0, to_m=3.2, color=t34, top=t34) for t in (3.1, 6.6)), *flat_opening(5.0, 1.2, .4, 2.5, "#6b3a30", W), *wins((10.5, 2.4, .9, 2.4), (1.6, 1.4, .9, 2.4), frame="#7a4a3a"), *deeper(.6, flat_opening(18.0, 3.0, .1, 2.4, "#7a4436", "#8d4a3f")),
                 *(x for t in (7.6, 8.6, 9.6, 11.2, 12.4, 13.6) for x in spruce(t, -1.6, 1.8, .5)), *rail(0, 15, -3.2, .1, 1.3, B, .2)])
    t38 = "#cfd0d1"
    low("1085122157", "38", "Dom pod grafitowym dachem", "a long new house beside the old timber one: pale grey walls, graphite standing-seam sheets, small roof windows, young thujas and palms in pots behind a screened fence.", t38, "#4a4d51", [(5.0, 2.2), (9.0, 2.2), (12.6, 1.4)], eave=3.8, sill=1.0, high=1.5, plinth=.3, gable=t38, side=t38, frame="#3f4245", drop=("annexes",), annexes=[dict(rect_m=[16.2, 20.5, 0, 11.1], height_m=3.7)],
        parts=[ridge(7.6, 16.3, 0, 11.1, .4)], blocks=[*flat_opening(18.3, 3.0, .1, 2.5, "#45474b", "#5f6266"), *(x for t in (2, 3, 4, 14, 15) for x in spruce(t, -2.4, 2.8, .5))])
    t40 = "#d9d0b5"
    low("440042812", "40", "Dom z zielonym balkonem", "a cream house whose gable turns to the street under green sheets: a wide balcony with a green rail under it, French windows behind, a lower wing at the left; great pines and a fence of dark red boards on white piers.", t40, "#5a7260", [(2.4, 1.3), (5.6, 1.3)], eave=3.6, sill=1.2, high=1.4, plinth=.5, gable=t40, side=t40, frame=W, drop=("annexes",),
        parts=[dict(kind="gable", ridge="perpendicular", ridge_m=7.4, eave_m=4.4, rect_m=[8.08, 14.39, 0, 13.9], overhang_m=.6), ridge(6.9, 10.5, 4.28, 11.21, .5)],
        blocks=[dict(rect_m=[8.08, 14.39, 0, 4.4], from_m=0, to_m=4.4, color=t40, top=t40), *wins((9.8, 1.2, 1.1, 2.5), (12.6, 1.2, 1.1, 2.5), (11.2, 2.4, 3.8, 5.7)), *terrace(8.6, 13.9, 3.5, 1.1, "#b5ad96", "#4a6b54"), *deeper(0, []), *pickets(0, 16, -7, "#6b3230", 1.7, .18), *(dict(rect_m=[t, t + .4, -7.2, -6.8], from_m=0, to_m=1.8, color="#dcdad5", top="#8d8b86") for t in (0, 4.6, 9.4, 14.2))])
    t42, brick, field = "#c9c9c6", "#8d4a3c", ("#8a7468", "#9a7f70", "#776a66", "#a38d7d", "#6f625f")
    wall = [dict(rect_m=[round(-1.6 + .72 * k + .1 * (r % 2), 2), round(-1.6 + .72 * (k + 1) + .1 * (r % 2) - .04, 2), -5.6, -5.1], from_m=.42 * r - .1, to_m=.42 * (r + 1) - .14, color=field[(k * 7 + r * 3) % 5], top=field[(k + r) % 5]) for r in range(3) for k in range(24) if not 8 <= k <= 13]
    cube("440042709", "42", "the corner house on brick columns: a green hipped roof runs far out over the drive and stands on two red columns, under it a dark garage door and steps to a door framed in black stones; about the whole corner a wall of field stones with brick caps and iron gates.", t42, [], 5.4, roof_color="#4f6b58", plinth=.5, plinth_color="#8d8b86", trim="#b0b0ad", storeys=[], drop=("annexes",),
         annexes=[dict(rect_m=[0, 14.8, 0, 4.4], height_m=.2)], parts=[dict(kind="hip", ridge="perpendicular", ridge_m=8.0, rect_m=[1.2, 14.8, .4, 21.6], overhang_m=.8)], chimney=brick,
         blocks=[dict(rect_m=[4.6, 9.4, 1.6, 4.5], from_m=0, to_m=5.3, color=t42, top=t42), dict(rect_m=[1.0, 14.9, .2, 4.5], from_m=5.1, to_m=5.4, color="#6b4a3c", top="#6b4a3c"), *deeper(1.6, flat_opening(7.0, 3.0, .1, 2.7, "#4a322d", "#8d8b86")), *(dict(rect_m=[t, t + .6, .8, 1.4], from_m=-.1, to_m=5.2, color=brick, top=brick, pattern="brick") for t in (2.4, 11.6)),
                 *deeper(4.4, [*flat_opening(10.6, 1.1, 1.0, 3.2, "#54382f", W), *wins((12.9, 1.3, 3.4, 4.5)), *steps(9.6, 11.8, 1.0, 5, "#8d8b86"), *(dict(rect_m=[12.0 + .5 * (k % 3), 12.4 + .5 * (k % 3), -.04, 0], from_m=1.0 + .5 * k, to_m=1.4 + .5 * k, color="#2f2d2d", top="#2f2d2d") for k in range(5))]),
                 *wall, *(x for t in (-1.9, 3.7, 8.6, 12.2, 15.8) for x in [dict(rect_m=[t, t + .8, -5.75, -4.95], from_m=-.1, to_m=1.7, color="#86705f", top="#86705f"), dict(rect_m=[t - .12, t + .92, -5.87, -4.83], from_m=1.7, to_m=1.86, color=brick, top="#a5604d"), dict(rect_m=[t + .12, t + .68, -5.63, -5.07], from_m=1.86, to_m=2.05, color="#77706c", top="#77706c")]),
                 *rail(4.5, 8.6, -5.35, 0, 1.75, B, .16)])
    logs = h["entry"](LOGS, "Czarny dom z zabitymi oknami, ul. Klubowa 5", [23.0289102, 53.8539244], {k: v for k, v in black_house().items() if k != "front_at"}, "15.9 x 7.6 m with a porch 3.3 m wide and 1.7 m deep, eaves about 3.1 m, ridge about 6.9 m.",
                      "the last untouched timber house of the street, a long one for two families: nearly black boards over a skirt of upright red-brown ones, grey corrugated sheets with clipped ends, two brick chimneys, a porch on a dark red post. Empty, its windows nailed up with boards. "
                      "Seen: the front and the left end. The right end stands behind birches; it and the rear are estimates. Age, by its looks and its neighbours of the old sawmill: between the wars.", [VIEW])
    logs["recipe"] = "estate_block"
    return out + [logs]


def dates():
    return _dates(DATES)
