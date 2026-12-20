"""Ulica Marii Konopnickiej between the lake and the forest, house by house: the timber house of the Ursuline sisters (heritage list, the thirties), the red house with a veranda by the lake road and the later villas about them. Seen in Street View of August-September 2024."""
from lipowiec import pickets_on
from maja import flat_opening
from market import foliage, rail, writers
from market import dates as _dates
from plain import deeper, kit, pitched, shapes, spruce
from rozebrane_ulice import Timber
from z_profilu import PROFILE

VIEW = {"name": "Google Street View, ulica Marii Konopnickiej, August-September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
SISTERS, RED = "247399586", "247399585"
DATES = {"247399579": (1965, 1985, "house with its gable to the street, renewed"), "247399580": (1970, 1990, "house under a tall lopsided roof"), "247399581": (1955, 1980, "low house, loft raised later"), "247399582": (1978, 1992, "house with deep brown roof edges"),
         "247399578": (2000, 2015, "guest house with a restaurant"), "247399583": (1968, 1985, "cube house"), "247399584": (1975, 2000, "long low building"), "247399587": (1980, 1995, "tall villa with a covered balcony"), "247407874": (1955, 1980, "gabled house in white boards"), "439594905": (1975, 1995, "shop pavilion"), "439594848": (1975, 1995, "shop pavilion")}


def sisters(old=False):
    """Konopnickiej 3: near-black red boards, a three-storey gable in the middle over a wide veranda, a tall roof of olive sheets broken by a step half way up."""
    dark, frame = ("#5d3527", "#e9e2d0") if old else ("#4a2b28", "#ece8dc")
    sheet, slate = ("#6d5a4e", "#6b4a3a") if old else ("#a0987a", "#7d8790")
    h = Timber((0, 15.1, 0, 10.5), 4.2, 10.3, dark, sheet, gable=slate, plinth=.75, stone="#8d867c", trim=frame)
    h.roofs[0]["overhang_m"] = .55
    h.bodies.append(dict(rect_m=[4.2, 10.8, -.05, 3.4], height_m=6.7, plinth_m=.1, color=dark, pattern="timber"))
    h.roofs.append(dict(rect_m=[4.2, 10.8, -.05, 5.2], kind="gable", ridge="perpendicular", eave_m=6.7, ridge_m=10.0, overhang_m=.45, verge_m=[.5, 0.0], color=sheet, gable=dark, pattern="timber"))
    v = h.porch(3.6, 10.2, 1.4, 4.55, dark, "timber", .75)
    for a, b in ((3.8, 5.85), (7.7, 9.9)):                                           # two broad windows and a glazed door between them
        h.glazed("front", a, b, 1.95, 3.6, v, 2, 1, frame=frame, bar=.11)
    h.glazed("front", 6.25, 7.4, .85, 3.6, v, 2, 1, frame=frame, bar=.1)
    h.on("front", 6.3, 7.35, .85, 1.7, frame, .05, .03, v)
    for k in range(3):
        h.bar(6.1, 7.6, v - .32 * (k + 1), v - .32 * k, -.2, .7 - .22 * k, "#7a4a3a")
    h.bar(3.4, 10.4, v - .3, 0, 4.55, 4.7, "#8d8468" if not old else sheet)          # the veranda roof with its low board
    h.bar(3.4, 10.4, v - .34, v - .26, 4.35, 4.85, dark)
    for t in (5.85, 7.5, 9.2):
        h.on("front", t - .55, t + .55, 4.95, 6.25, frame, .11)
        for s in (-.26, .26):
            h.on("front", t + s - .2, t + s + .2, 5.05, 5.75, "#59666c", .14, .1)
            h.on("front", t + s - .2, t + s + .2, 5.82, 6.15, "#59666c", .14, .1)
    h.on("front", 4.2, 10.8, 6.45, 6.55, "#2f1c1a" if not old else "#3f261c", .12)
    for t in (7.0, 8.05):
        h.on("front", t - .42, t + .42, 7.25, 8.35, frame, .11)
        for s in (-.19, .19):
            h.on("front", t + s - .15, t + s + .15, 7.35, 8.25, "#59666c", .14, .1)
    h.window("front", 2.1, 1.9, 3.5, 1.2, casing=frame, frame=frame, rows=(.7,))
    h.window("front", 12.9, 1.9, 3.5, 1.1, casing=frame, frame=frame, rows=(.7,))
    for a, b in ((-.3, 4.1), (10.9, 15.4)):                                          # the step in the front slope
        h.bar(a, b, 1.5, 1.62, 5.85, 6.12, "#3d2d29")
    for side in ("left", "right"):
        for d in (2.6, 7.8):
            h.window(side, d, 1.9, 3.5, 1.1, casing=frame, frame=frame, rows=(.7,))
        for d in (3.9, 6.6):
            h.window(side, d, 5.2, 6.5, 1.0, casing=frame, frame=frame, rows=(.7,))
        h.window(side, 5.25, 7.7, 8.5, .7, casing=frame, frame=frame, rows=())
    for t in (10.2, 13.2):
        h.window("back", t, 1.9, 3.5, 1.1, casing=frame, frame=frame, rows=(.7,))
    h.wing(2.9, 8.0, 5.4, 3.2, 4.7, dark, sheet)
    h.chimney(11.2, 5.2, "#b5b2aa" if not old else "#8d5548", .4, .3, .8)
    if not old:                                                                     # the shrine at the corner of the garden, on one post
        h.bar(18.4, 18.6, -5.1, -4.9, -.1, 2.6, "#5a3d30")
        h.bar(18.05, 18.95, -5.4, -4.7, 1.5, 2.4, "#6b4535")
        h.bar(17.9, 19.1, -5.6, -4.5, 2.4, 3.1, "#5a3d30", shape="gable", top="#6b5548")
        h.on("front", 18.2, 18.8, 1.65, 2.3, "#d8cfb8", .03, 0, -5.4)
    return h.params("front", door=frame)


def red():
    """Konopnickiej 1: red-brown boards, a long veranda of big panes smothered in vine, over it a room in the roof with an iron balcony and a tiny gable on top."""
    wood, sheet, white = "#8d4a33", "#95655a", "#e9e5da"
    h = Timber((0, 11.0, 2.05, 10.05), 3.2, 7.4, wood, sheet, kind="half_hip", gable=wood, plinth=.5, stone="#8d8a83", hip=.6)
    h.roofs[0]["overhang_m"] = .45
    h.bodies.append(dict(rect_m=[3.1, 8.0, 1.4, 5.0], height_m=5.9, plinth_m=.1, color=wood, pattern="timber"))
    h.roofs.append(dict(rect_m=[3.1, 8.0, 1.4, 5.6], kind="hip", ridge="parallel", eave_m=5.9, ridge_m=7.2, overhang_m=.4, color=sheet, gable=wood))
    h.bar(4.9, 6.2, 1.5, 4.4, 6.6, 7.65, sheet, shape="gable", top=sheet)
    v = h.porch(3.1, 8.0, 2.05, 3.05, wood, "timber_upright", .5)
    h.glazed("front", 3.25, 7.85, 1.25, 2.8, v, 8, 2, frame=white, bar=.08)
    for t in (4.4, 5.55, 6.7):
        h.on("front", t - .07, t + .07, 1.2, 2.85, wood, .1, 0, v)
    h.bar(2.9, 8.2, v - .25, 2.05, 3.05, 3.2, "#7a4a3f")
    for k in range(32):
        h.bar(3.2 + .151 * k, 3.22 + .151 * k, v - .12, v - .1, 3.2, 4.1, "#3a3532")
    for y in (3.3, 4.1):
        h.bar(3.2, 7.9, v - .13, v - .09, y, y + .04, "#3a3532")
        for t in (3.2, 7.86):
            h.bar(t, t + .04, v - .1, 1.4, y, y + .04, "#3a3532")
    for t, w, low in ((4.1, .95, 4.1), (5.55, 1.0, 3.3), (7.0, .95, 4.1)):
        h.on("front", t - w / 2 - .08, t + w / 2 + .08, low - .06, 5.55, white, .08, 0, 1.4)
        for s in (-.25, .25):
            h.on("front", t + s * w - .2 * w, t + s * w + .2 * w, low + .05, 4.95, "#59666c", .1, .07, 1.4)
            h.on("front", t + s * w - .2 * w, t + s * w + .2 * w, 5.05, 5.45, "#59666c", .1, .07, 1.4)
    for t in (1.6, 9.5):
        h.window("front", t, 1.15, 2.65, 1.35, across=3, rows=(.66,))
    for side in ("left", "right"):
        for d in (4.2, 8.0):
            h.window(side, d, 1.15, 2.65, 1.1)
        h.window(side, 6.05, 4.0, 5.2, .95)
    for t in (2.6, 5.6):
        h.window("back", t, 1.15, 2.65, 1.1)
    h.bar(8.2, 10.6, 10.05, 11.6, -.1, 2.7, wood, pattern="timber_upright")
    h.bar(8.0, 10.8, 10.05, 11.8, 2.7, 2.85, sheet)
    h.chimney(3.6, 6.2, "#6b3f33", .35)
    h.blocks += foliage([(3.0, 4.2, 0, 3.6), (6.2, 8.6, 0, 3.3)], d=-.15, size=.34, colors=("#4f7a2f", "#5f8a35", "#6f9a42", "#456b2a")) + foliage([(4.2, 6.2, 2.6, 3.6)], d=-.15, size=.3, colors=("#5f8a35", "#6f9a42"))
    h.blocks += pickets_on(-3, 14, -5.4, "#8d4540", 1.25, 3.2, "#dcd9d0") + spruce(-.6, -2.4, 8.0, 1.9) + spruce(-3.4, -2.8, 9.0, 2.3)
    return h.params("front", door="#6b3a2c")


BEFORE = {SISTERS: (lambda p: sisters(True), "Drewniany dom ze szczytem i werandą, ul. Marii Konopnickiej 3 (lata 30.)", "The house of the thirties (heritage list), on the photographs of 1944 in this very outline; a lighter brown of its boards and a tiled roof are estimates. Today: ")}


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of 2024")
    low, cube = shapes(town, "Marii Konopnickiej")
    G, W, B, vine, ridge, loft, terrace, pickets, steps, wins, hip, loggia, piers = kit()
    hedge = ("#4f7a2f", "#5a8a35", "#456b2a")
    g = "#a5c57c"
    cube("247399579", "2", "a bright green house, its broad gable to the street: one white window above another, a small one beside, a white door under a little ledge and a low dark roof; a great double spruce hides the left corner, wood stacked under a balcony on the right.", g, [], 5.9, roof_color="#54433d", plinth=.3, trim="#8dae66", storeys=[], gable=g, drop=("annexes",),
         parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.7, rect_m=[0, 10.2, 0, 9.9], overhang_m=.6)],
         blocks=[*wins((4.0, 1.2, 5.7, 7.0), (6.0, .75, 6.0, 6.75), (3.9, 1.3, 3.5, 4.8), (2.3, 1.3, 1.1, 1.8)), *flat_opening(6.6, 1.0, .1, 2.2, "#eceae4", "#c9c6bd"), dict(rect_m=[5.9, 7.3, -.5, 0], from_m=2.3, to_m=2.4, color="#c9c6bd", top="#c9c6bd"), *spruce(-.6, -2.5, 9, 2.6), *spruce(1.4, -3.2, 8.2, 2.2),
                 *(dict(rect_m=[10.4 + .35 * (k % 3), 10.72 + .35 * (k % 3), 2.2, 4.4], from_m=.3 * (k // 3), to_m=.3 * (k // 3) + .27, color=("#b5976b", "#a5865a")[k % 2], top="#b5976b") for k in range(12)), dict(rect_m=[10.2, 11.6, 2, 6], from_m=3.6, to_m=3.75, color="#5a4038", top="#5a4038"), *rail(10.2, 11.6, 2.02, 3.75, .95, "#5a4038", .2)])
    s2 = "#b3b1a8"
    town("247399580", "Dom w szarych deskach pod wysokim dachem, ul. Marii Konopnickiej 2a", "a grey-boarded gable under one tall brown roof coming low on the left, a wide three-part window high up, a dark one and a small one below; a spruce, a thuja and a black fence.",
         dict(wall=s2, side=s2, gable=s2, trim="#99978e", plinth="#8d8b86", roof="#5d443c", frame="#5a4038", door="#5a4038", glass=G, rail="#5a4038", stone="#a5a198", chimney="#8d4a3f"), eave_m=4.4, plinth_m=.5, walls="timber", drop=("annexes",), roof=dict(dormers=[], parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.8, rect_m=[0, 8.6, 0, 9.5], overhang_m=.5)]), storeys=[], front=dict(doors=[]),
         blocks=[*wins((4.6, 2.2, 5.0, 6.3), frame=W), *wins((2.4, 1.9, 1.2, 2.9), (5.0, .8, 1.5, 2.3), frame="#5a4038"), *spruce(.4, -2.6, 5.4, 1.7), *rail(-2, 11, -6, .1, 1.5, "#4a3833", .18)])
    k4 = "#e3e3e6"
    low("247399581", "4", "Jasny dom z panelami na dachu", "a pale house with its long side to the street: two brown windows, a tall roof of white sheets with a gabled dormer at the left and solar panels at the right, outside stairs to a door in the end wall; a blue fence and roses.", k4, "#cfd6d8", [(2.2, 1.3), (6.2, 1.3)], eave=4.5, sill=2.2, high=1.2, plinth=1.0, gable=k4, side=k4, trim="#cfcfd3", frame="#6b4034", chimney="#8d8a85",
        drop=("annexes",), annexes=[dict(rect_m=[0, 8.2, 6.9, 11.6], height_m=2.8)], parts=[ridge(8.1, 8.2, 0, 6.9, .6)],
        blocks=[*pitched(2.4, 1.2, 6.2, .9, .9, 3.2, k4, "#cfd6d8"), dict(rect_m=[1.4, 3.4, 1.0, 3.2], from_m=5.0, to_m=6.2, color=k4, top=k4), *deeper(1.0, wins((2.4, 1.2, 5.2, 6.1), frame="#6b4034")), *(dict(shape="loft", axis="d", rect_m=[a, a + 1.5, .55, 2.9], from_m=5.1, to_m=7.9, ends_m=[[a, a + 1.5, 5.12, 5.2], [a, a + 1.5, 7.62, 7.7]], color="#2d3a52", top="#2d3a52") for a in (4.2, 5.8)),
                *rail(-3, 9, -5.5, .1, 1.5, "#3f5f86", .2), *foliage([(0, 4, 0, 1.4)], d=-3, size=.35, colors=("#4f7a2f", "#c9506b", "#5f8a35")), *(dict(rect_m=[8.2, 9.3, .4 + .3 * k, 2.6], from_m=-.1, to_m=.3 + .25 * k, color="#b5b2aa", top="#c5c2ba") for k in range(7))])
    p1 = "#d5a5a8"
    fascia = "#4a3635"
    cube("247399582", "1a", "a pink house in two flat-topped parts under deep edges of near-black boards: the taller left with a long covered balcony, the lower right carried on two round posts over the drive, a garage under it and stairs rising between; a hedge and a black gate on pink piers.", p1, [], 8.6, roof_color=fascia, plinth=.5, trim="#b58a8d", storeys=[], drop=("annexes",),
         annexes=[dict(rect_m=[10.9, 16.7, 0, 9.6], height_m=5.1)], parts=[dict(kind="flat", ridge="parallel", ridge_m=8.6, eave_m=8.6, rect_m=[0, 10.9, 0, 9.6])],
         blocks=[dict(rect_m=[-.5, 11.2, -1.0, .1], from_m=7.5, to_m=8.75, color=fascia, top="#5a4643"), dict(rect_m=[10.9, 17.0, -1.3, .1], from_m=4.1, to_m=5.25, color=fascia, top="#5a4643"), *wins((9.0, 1.6, 5.2, 6.8), (9.0, 1.3, 2.2, 3.4), (3.6, 2.4, 2.0, 3.4), (3.6, 2.6, 4.9, 7.0), frame="#5a4038"), dict(rect_m=[0, 6.6, -.03, 0], from_m=4.6, to_m=7.5, color="#c5959a", top="#c5959a"), *deeper(-.03, wins((3.4, 2.6, 4.8, 7.0), frame="#5a4038")),
                 *terrace(-.6, 6.8, 4.5, 1.0, "#b58a8d", fascia, planks=True), *wins((14.4, 1.4, 2.8, 3.5), frame="#5a4038"), *flat_opening(14.4, 2.8, .05, 2.2, "#5a423c", "#b58a8d"), *(dict(rect_m=[t, t + .22, -1.2, -.98], from_m=0, to_m=4.1, color=p1, top=p1) for t in (12.1, 16.5)), *(dict(rect_m=[10.9, 12.1, -2.4 + .3 * k, 0], from_m=-.1, to_m=.2 + .22 * k, color="#8d7a75", top="#a5918b") for k in range(8)),
                 *foliage([(-3, 9.6, 0, 2.4)], d=-6, size=.5, colors=hedge), *rail(10, 18, -6, .1, 1.6, B, .16)])
    kv = "#e6e3dc"
    cube("247399578", "4a", "a white guest house over a restaurant: a ground floor of raw concrete panels on the left and warm brown plaster under a deep porch on the right, above it two long terraces with black rails full of tables, three arched dormers behind the upper one.", kv, [], 8.9, roof_color="#4a4340", plinth=.2, trim="#c5c2ba", storeys=[], drop=("annexes",),
         annexes=[dict(rect_m=[15.0, 18.9, 0, 12.8], height_m=.1)], parts=[dict(kind="gable", ridge="parallel", ridge_m=11.2, rect_m=[0, 15.0, 0, 12.8], overhang_m=.7)],
         blocks=[dict(rect_m=[0, 7.2, -1.6, 0], from_m=0, to_m=3.4, color="#a9aaab", top="#a9aaab"), dict(rect_m=[7.2, 15.0, -.04, 0], from_m=0, to_m=3.2, color="#9a5f40", top="#9a5f40"), dict(rect_m=[14.5, 15.0, -1.6, -1.1], from_m=0, to_m=3.2, color="#9a5f40", top="#9a5f40"), *deeper(-.04, [*wins((10.2, 1.7, 1.0, 2.5), (12.3, 1.7, 1.0, 2.5), frame="#3d302b"), *flat_opening(8.2, 1.1, .1, 2.4, "#5a3a2f", "#3d302b")]),
                 *terrace(-.2, 15.3, 3.45, 1.6, "#d5d2ca", B), *wins(*[(t, 2.0, 3.6, 5.7) for t in (2.8, 7.4, 12.0)]), *terrace(-.4, 11.6, 6.5, 1.2, "#9a5f40", B), *(x for t in (2.8, 7.2, 11.4) for x in [dict(rect_m=[t - 1.3, t + 1.3, .2, 3.4], from_m=6.6, to_m=9.2, color=kv, top=kv), *deeper(.2, wins((t, 1.7, 6.7, 8.7))), dict(rect_m=[t - 1.6, t + 1.6, -.2, 3.6], from_m=9.1, to_m=9.4, color="#453c39", top="#453c39"), dict(rect_m=[t - .9, t + .9, -.2, 3.6], from_m=9.4, to_m=9.65, color="#453c39", top="#453c39")])])
    y3 = "#cdb26f"
    cube("247399583", "3a", "an ochre cube half hidden by a maple: a dark roof edge, a plinth of brick-red tiles, a loggia at the side; a wrought fence on brown brick piers along a yard paved in red.", y3, [], 8.4, roof_color="#4a3f3b", plinth=1.2, plinth_color="#8d4f3f", trim="#b0965a", storeys=[], drop=("annexes",), parts=[dict(kind="gable", ridge="parallel", ridge_m=9.2, rect_m=[0, 10.1, 0, 12.9], overhang_m=.4)],
         blocks=[*wins(*[(t, 1.7, a, a + 1.4) for t in (2.5, 7.4) for a in (2.4, 5.5)], frame=W), *foliage([(2.5, 7, 1.2, 6.0)], d=-3.4, size=.75, colors=("#6b8d3a", "#7a9d45", "#5a7a30")), *piers(-6, 12, -8, 4.5, "#6b3f36", "#54342d", "#4a3833", 1.8, 1), *rail(-6, 12, -8, .4, 1.1, "#4a3833", .17)])
    cube("247399584", "7", "a long low building with its narrow end to the street, pale pink-beige under a flat brown edge, two windows; green mesh on the fence at the corner of Zacisze.", "#cdb8a8", [], 3.3, roof_color="#6b4a42", plinth=.3, trim="#b5a092", storeys=[], drop=("annexes",), parts=[dict(kind="flat", ridge="parallel", ridge_m=3.3)], name="Niski budynek szczytem do ulicy",
         blocks=[*wins((1.7, 1.4, .9, 2.2), (4.5, 1.4, .9, 2.2), frame="#6b4a42"), dict(rect_m=[-.3, 6.6, -.35, 0], from_m=3.1, to_m=3.4, color="#6b4a42", top="#6b4a42"), *(dict(rect_m=[-8 + 2.4 * k, -5.7 + 2.4 * k, -5.03, -5], from_m=.1, to_m=1.5, color="#4a7a60", top="#4a7a60") for k in range(8))])
    o9 = "#93965c"
    cube("247399587", "9", "a tall olive-green villa: a covered balcony of dark timber under its own gable over the left bay, white windows in a column on the right, a small glazed gable on the roof, a porch on posts at the side; beds of box behind a silver iron fence.", o9, [], 8.5, roof_color="#453a37", plinth=.8, plinth_color="#8d4f3f", trim="#7d8049", storeys=[], drop=("annexes",),
         annexes=[dict(rect_m=[0, 3.0, 2.3, 9.5], height_m=6.4)], parts=[dict(kind="hip", ridge="parallel", ridge_m=9.6, rect_m=[3.0, 13.1, 0, 7.4], overhang_m=.8)],
         blocks=[dict(rect_m=[3.0, 8.6, -1.1, 0], from_m=0, to_m=4.4, color=o9, top=o9), *deeper(-1.1, wins((5.8, 2.6, 1.6, 3.2))), *terrace(2.8, 8.8, 4.4, 0, o9, "#4a332b", d=-1.1, planks=True), dict(rect_m=[2.8, 8.8, -1.15, -1.1], from_m=4.4, to_m=5.5, color="#4a332b", top="#4a332b", pattern="timber_upright"), *(dict(rect_m=[t, t + .18, -1.15, -.97], from_m=4.4, to_m=7.0, color="#4a332b", top="#4a332b") for t in (2.9, 5.7, 8.5)), *pitched(5.8, 3.3, 7.0, 1.5, -1.5, .4, "#6b4433", "#453a37"), dict(rect_m=[3.2, 8.4, -.03, 0], from_m=4.5, to_m=7.0, color="#8d5a3d", top="#8d5a3d"), *deeper(-.03, wins((5.8, 2.4, 4.9, 6.6))),
                 *wins((10.6, 1.4, 4.9, 6.3), (10.6, 1.4, 2.0, 3.5), (10.5, .9, 7.3, 7.7)), *pitched(10.6, 1.0, 8.7, 1.3, .6, 3, "#8fb0c0", "#453a37"), *(dict(rect_m=[t, t + .12, .9, 1.02], from_m=0, to_m=3.0, color="#6b4a3d", top="#6b4a3d") for t in (-1.6, .6, 2.6)), dict(rect_m=[-1.9, 3.0, .7, 2.4], from_m=3.0, to_m=3.2, color="#5a443c", top="#5a443c"), *(dict(rect_m=[3.4 + 1.3 * k, 4.2 + 1.3 * k, -3.4, -2.6], from_m=0, to_m=.7, color="#5a7a30", shape="sphere") for k in range(6)), *rail(-5, 16, -5.5, .2, 1.4, "#a5a7a5", .18)])
    w9 = "#eceae6"
    low("247407874", "", "Biały dom pod bordowym dachem", "a house in white boards under a steep wine-red roof, its gable with one wide window towards the crossing; a hedge on a red-and-grey fence.", w9, "#8d3540", [(2.2, 1.5), (6.8, 1.5)], door=4.5, eave=3.9, sill=1.3, high=1.4, plinth=.5, walls="timber", gable=w9, side=w9, trim="#d5d2cb", frame=W, drop=("annexes",), parts=[ridge(7.7, 9.2, .6, 8.9, .4)],
        blocks=foliage([(-2, 11, 0, 1.5)], d=-4, size=.42, colors=hedge))
    c9 = "#d6ca98"
    cube("439594905", "", "a long low shop: cream walls on a foot of dark green tiles, one band of big windows, a deep slanting hood of green sheets along the whole front. The signs are left out.", c9, [], 3.2, roof_color="#6f6d6a", plinth=.9, plinth_color="#3f4f38", trim="#b5a97d", storeys=[], drop=("annexes",), parts=[dict(kind="flat", ridge="parallel", ridge_m=3.2)], name="Pawilon pod zielonym daszkiem",
         blocks=[*wins((10.2, 2.1, .8, 2.3), (12.5, 2.1, .8, 2.3), (14.8, 2.1, .8, 2.3), (17.0, 2.1, .8, 2.3), frame="#a5503a"), *wins((3.4, 2.4, 1.2, 2.2), frame=W), *flat_opening(7.6, 1.7, .1, 2.3, "#dfe3e4", "#8d9498"),
                 *(dict(rect_m=[-.4, 20.8, -1.3 + .2 * k, -1.08 + .2 * k], from_m=2.55 + .2 * k, to_m=2.78 + .2 * k, color=("#4f6b45", "#59774e")[k % 2], top="#4f6b45") for k in range(7))])
    cube("439594848", "", "a long low pavilion in grey under a pale flat edge, glazed almost from end to end between white posts, a purple strip along the tops of the panes; a brown porch with a door at the left end. The signs are left out.", "#b5b2ae", [], 3.3, roof_color="#6f6d6a", plinth=.5, plinth_color="#8d7f78", trim="#d5d2cc", storeys=[], drop=("annexes",), parts=[dict(kind="flat", ridge="parallel", ridge_m=3.3)], name="Szklany pawilon",
         blocks=[*wins(*[(t, 1.9, .7, 2.6) for t in (4.7, 9.9, 12.0, 14.1, 16.2, 18.4)]), *(dict(rect_m=[t - .9, t + .9, -.16, -.1], from_m=2.15, to_m=2.55, color="#8d4a7a", top="#8d4a7a") for t in (4.7, 9.9, 12.0, 14.1, 16.2, 18.4)), *flat_opening(7.4, 1.4, .1, 2.4, "#4a3530", "#b5b2ae"), dict(rect_m=[-.2, 20.5, -.5, 0], from_m=2.9, to_m=3.4, color="#d5d2cc", top="#c5c2bc"), dict(rect_m=[0, 3.3, -.3, 0], from_m=0, to_m=3.0, color="#8d5a42", top="#8d5a42"), *deeper(-.3, wins((1.6, 1.5, .6, 2.4), frame="#5a3a2c"))])
    for e in out:
        e["name"] = e["name"].replace(", ul. Marii Konopnickiej ,", ",").rstrip()
    timber = [h["entry"](SISTERS, "Drewniany dom sióstr urszulanek, ul. Marii Konopnickiej 3", [22.9943756, 53.8477518], {k: v for k, v in sisters().items() if k != "front_at"}, "15.1 x 10.5 m with a veranda in front and a wing behind, eaves about 4.2 m, ridge about 10.3 m.",
                         "a large timber house on a garden bank, boards stained a brown close to black: a gable of three storeys in the middle, below it a wide veranda with two broad windows and a glazed door, a tall roof of olive sheets with a step half way up, grey-blue cladding in the end gables; a shrine on a post at the corner of Sosnowa. "
                         "On the town's heritage list (the thirties of the 20th century). Seen: the front and the right end. The left end and the rear are estimates.", [VIEW]),
              h["entry"](RED, "Rudy dom z werandą w winorośli, ul. Marii Konopnickiej 1", [22.9933905, 53.845635], {k: v for k, v in red().items() if k != "front_at"}, "11 x 8 m with a veranda 2 m deep, eaves about 3.2 m, ridge about 7.4 m.",
                         "a red-brown timber house: a veranda of large white-framed panes under climbing vine, over it a room in the roof with three tall windows, an iron balcony and a tiny gable on top, worn red sheets; a fence of red pickets between white piers, two great spruces. "
                         "Not yet there on the photographs of 1944. Seen: the front and the left side in part. The rest is an estimate.", [VIEW, PROFILE])]
    for e in timber:
        e["recipe"] = "estate_block"
    return out + timber


def dates():
    return _dates(DATES)
