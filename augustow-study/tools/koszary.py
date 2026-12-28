"""The former barracks of the 1st Krechowce Uhlans along ulica 1 Pułku Ułanów Krechowieckich: three timber blocks with brick stair towers and three blocks of yellow brick.

Every one turns its long side with the stairs to a yard or to the avenue, not its narrow end to the street. The sides were settled by the surface model (the towers stand
above the roof edge on one side only) and by Street View of July 2012 inside the estate and of 2023-2024 from the streets. The brick blocks are of two bricks: a worn yellow
ground floor with relieving arches on a granite plinth and a smooth pale grey upper floor over a concrete band, so the upper floor is taken for a later addition (estimate)."""
from math import cos, pi, sin

from plain import deeper

VIEW = {"name": "Google Street View inside the former barracks estate, July 2012, and from the streets, 2023-2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
STREET = "ul. 1 Pułku Ułanów Krechowieckich"
BOARD, BROWN, BRICK, PALE, WHITE, GLASS = "#cf9c3c", "#6b3f2c", "#a5624a", "#c08a68", "#f1efe8", "#4d595e"
YELLOW, GREY, STONE = "#b9a273", "#aba79b", "#85786c"
TIMBER = {"245272682": "1", "245272661": "3", "245272596": "13"}
BRICKS = {"245272621": "5", "245272575": "11", "245272655": "15"}


def at(x, y):
    return [round(22.981364 + x / 65660, 7), round(53.842906 + y / 111132, 7)]


def box(t0, t1, d0, d1, low, high, color, top=None, **more):
    return dict(rect_m=[round(v, 3) for v in (t0, t1, d0, d1)], from_m=round(low, 3), to_m=round(high, 3), color=color, top=top or color, **more)


def arch(c, half, low, spring, rise, d, out, color):
    """A flat shape with a round head laid on the plane d, standing out by `out`."""
    line = [[-half, low], [half, low]] + [[round(half * cos(pi * k / 10), 3), round(spring + rise * sin(pi * k / 10), 3)] for k in range(11)]
    return box(c - half, c + half, d - out, d + .02, low, spring + rise, color, shape="panel", line_m=[[c, d], [c + 1, d]], outline_m=line, reach_m=[.02, out])


def tower(c, half, top, back, d=-.6, canopy=True):
    """A brick stair tower: corner strips, a tall round-headed window of many panes, a row of corbels, a stepped parapet, and the door under a lean-to hood."""
    B = [box(c - half, c + half, d, back, 0, top, BRICK, pattern="brick")]
    for s in (-1, 1):
        B.append(box(c + s * half - .3, c + s * half + .3, d - .14, d + .4, 0, top + .1, BRICK, pattern="brick"))
    B += [box(c - half - .3, c + half + .3, d - .16, d, 4.15, 4.35, "#8f4f3a"), box(c - half - .35, c + half + .35, d - .24, back, top, top + .22, "#8f4f3a")]
    n = round(2 * half / .4)
    B += [box(c - half + .4 * k + .12, c - half + .4 * k + .32, d - .13, d, top - .75, top - .35, "#b97258") for k in range(n)]
    B += [box(c - half - .05, c + half + .05, d, d + .45, top + .22, top + .62, BRICK, pattern="brick"), box(c - half * .62, c + half * .62, d - .05, d + .5, top + .62, top + 1.0, BRICK, pattern="brick")]
    w, low, spring = half * .56, 4.85, 7.25
    B += [arch(c, w + .42, spring - .25, spring, w + .42, d, .05, PALE), arch(c, w + .06, low, spring, w + .06, d, .09, WHITE)]
    cols = 4
    step = 2 * w / cols
    for k in range(cols):
        a = c - w + step * k + .05
        for y0, y1 in ((low + .08, low + .78), (low + .86, low + 1.56), (low + 1.64, spring)):
            B.append(box(a, a + step - .1, d - .12, d - .05, y0, y1, GLASS))
        x = max(abs(a - c), abs(a + step - .1 - c))
        B.append(box(a, a + step - .1, d - .12, d - .05, spring + .08, spring + max(.2, (max(w * w - x * x, 0)) ** .5 - .05), GLASS))
    B += [box(c - .95, c + .95, d - .06, d, .3, 2.9, "#5a3324"), *(box(c + s * .45 - .33, c + s * .45 + .33, d - .1, d - .05, 1.3, 2.7, GLASS) for s in (-1, 1)), box(c - 1.2, c + 1.2, d - .9, d, 0, .3, "#8f8b84")]
    if canopy:
        B.append(box(c - 1.5, c + 1.5, d - .85, d, 2.95, 3.6, "#5a3324", shape="tent", plan_m=[[c - 1.5, d - .85], [c + 1.5, d - .85], [c + 1.5, d], [c - 1.5, d]], ridge_m=[[c - 1.5, d], [c + 1.5, d]]))
    return B


def joinery(bays, skip=(), d=0.0, width=1.15, levels=((1.55, 3.55), (5.3, 7.2))):
    """Brown casings with a carved board over each window."""
    out = []
    for t in bays:
        for low, high in levels:
            out += [box(t - width / 2 - .2, t - width / 2 - .02, d - .08, d, low - .15, high + .1, BROWN), box(t + width / 2 + .02, t + width / 2 + .2, d - .08, d, low - .15, high + .1, BROWN),
                    box(t - width / 2 - .28, t + width / 2 + .28, d - .16, d, high + .05, high + .28, BROWN), box(t - width / 2 - .12, t + width / 2 + .12, d - .1, d, high + .28, high + .4, BROWN), box(t - width / 2 - .24, t + width / 2 + .24, d - .13, d, low - .22, low - .08, BROWN)]
    return out


def rails(spans, d=0.0, strips=(), top=8.45):
    """The brown boards that divide the timber wall: sill, floor band and frieze, and upright strips."""
    return [box(a, b, d - .07, d, y, y + h, BROWN) for a, b in spans for y, h in ((.95, .16), (4.3, .2), (4.75, .14), (top - .35, .22))] + [box(t - .1, t + .1, d - .09, d, .9, top - .1, BROWN) for t in strips]


def timber_params(long, deep, bays, blocks, ridge, chimneys, eave=8.5):
    sides = [round(deep * k / 3 + deep / 6, 2) for k in range(3)]
    n = round(long / 3.1)
    return dict(eave_m=eave, plinth_m=.9, walls="timber",
                colors=dict(wall=BOARD, trim=BROWN, plinth=STONE, roof="#5f4a42", gable=BOARD, glass=GLASS, door="#5a3324", frame=WHITE, chimney="#a0553f", stone=STONE),
                cornice=dict(height_m=.22), storeys=[dict(sill_m=1.55, height_m=2.0, width_m=1.15, bays_t_m=bays), dict(sill_m=5.3, height_m=1.9, width_m=1.15, bays_t_m=bays)],
                facades=dict(back=dict(bays_m=[round(long * (k + .5) / n, 2) for k in range(n)]), left=dict(bays_m=[sides[0], sides[2]]), right=dict(bays_m=[sides[0], sides[2]])),
                string_courses_m=[4.3], blocks=blocks, roof=dict(overhang_m=.55, parts=[dict(kind="hip", ridge="parallel", ridge_m=ridge)]),
                chimneys=[dict(t_m=t, d_m=d, top_m=ridge + 1.5, size_m=[1.2, .7]) for t, d in chimneys])


def long_block(long, deep, south, north, ridge):
    """Nos 3 and 13: two towers about a seventh and five sixths of the way, a narrow brick pier in the middle of the boards between them."""
    mid, half = long / 2, 2.55
    a, b = south + half + .3, north - half - .3
    bays = [round(v, 2) for v in (south - half - 4.0, south - half - 1.6, *(a + (mid - .6 - a) * (k + .5) / 4 for k in range(4)), *(mid + .6 + (b - mid - .6) * (k + .5) / 4 for k in range(4)), north + half + 1.6, north + half + 4.0)]
    blocks = [*tower(south, half, 10.7, 3.6), *tower(north, half, 10.7, 3.6), box(mid - .5, mid + .5, -.22, .3, 0, 9.5, BRICK, pattern="brick"), box(mid - .6, mid + .6, -.3, .4, 9.5, 9.75, "#8f4f3a"),
              *joinery(bays), *rails(((0, south - half), (a, mid - .5), (mid + .5, b), (north + half, long)), strips=(.1, long - .1))]
    return timber_params(long, deep, bays, blocks, ridge, [(t, deep * .52) for t in (4.0, 15.5, 21.5, 27.5, 33.5, long - 4.5)])


def short_block():
    """No 1: one tower in the middle of the side to the avenue and a narrow timber projection under its own gable at each end."""
    long, deep, d = 34.9, 13.3, 1.1
    mid, half = 17.45, 2.55
    bays = [round(v, 2) for v in (*(3.4 + (mid - half - .3 - 3.4) * (k + .5) / 4 for k in range(4)), *(mid + half + .3 + (31.6 - mid - half - .3) * (k + .5) / 4 for k in range(4)))]
    blocks = [*tower(mid, half, 10.6, 5.0, d=.5), *joinery(bays, d=d), *rails(((3.4, mid - half), (mid + half, 31.6)), d=d, strips=(3.5, 31.5))]
    for a, b in ((0, 3.4), (31.6, 34.9)):                                             # the end projections: small windows, a little gable breaking the eaves
        c = (a + b) / 2
        blocks += [*rails(((a, b),), strips=(a + .1, b - .1)), box(a - .5, b + .5, -.6, 4.5, 8.45, 10.0, BOARD, top="#5f4a42", shape="gable"), box(a - .5, b + .5, -.66, -.58, 8.35, 8.6, BROWN)]
        for low, high in ((2.2, 3.4), (5.0, 6.1), (6.9, 7.7)):
            blocks += [box(c - .62, c + .62, -.08, 0, low - .12, high + .12, BROWN), box(c - .75, c + .75, -.14, 0, high + .12, high + .32, BROWN), box(c - .48, c + .48, -.1, 0, low, high, WHITE), *(box(c + s * .23 - .18, c + s * .23 + .18, -.13, 0, low + .08, high - .08, GLASS) for s in (-1, 1))]
    p = timber_params(long, deep, bays, blocks, 10.9, [(7.5, 6.8), (13.2, 6.8), (22.4, 5.2), (28.5, 6.8)], eave=8.6)
    return p


def brick_block(long, deep, bays, door, ends, rail, ridge, old=False, inside=False):
    """Nos 5, 11 and 15. `ends`: depths of the low corner annexes, which carry balconies today; `inside`: the outline holds them."""
    reach = 2.2
    wall = YELLOW
    blocks = []
    for t in bays:                                                                    # relieving arches over the ground floor windows and their stone sills
        blocks += [box(t - .85, t + .85, -.05, 0, 3.62, 3.95, "#a58d5e", shape="panel", line_m=[[t, 0], [t + 1, 0]], outline_m=[[-.85, 3.62], [.85, 3.62], [.7, 3.86], [.3, 3.97], [-.3, 3.97], [-.7, 3.86]], reach_m=[.02, .05]), box(t - .72, t + .72, -.12, 0, 1.3, 1.42, "#7a4436")]
    for s in (-1, 1):                                                                 # blind panels beside the door
        blocks += [box(door + s * 1.65 - .35, door + s * 1.65 + .35, -.03, 0, 1.2, 3.7, "#a69064"), box(door + s * 1.65 - .45, door + s * 1.65 + .45, -.07, 0, 3.7, 3.85, "#a58d5e")]
    blocks += [box(door - .85, door + .85, -.05, 0, 2.75, 3.4, WHITE), box(door - .75, door + .75, -.08, 0, 2.83, 3.32, GLASS), box(door - 1.3, door + 1.3, -1.2, 0, 0, .25, "#a5a29a")]
    plan = [0, long] if not inside else [reach, long - reach]
    for end, sign in ((plan[0], -1), (plan[1], 1)):
        a, b = sorted((end, end + sign * reach))
        for d0, d1 in ends:
            if not inside:
                blocks.append(box(a, b, d0, d1, 0, 3.9, wall, top="#8d8981", pattern="brick"))
            blocks += [box(a - .1, b + .1, d0 - .1, d1 + .1, 3.85, 4.0, "#8a5a48"), box((a + b) / 2 - .45, (a + b) / 2 + .45, d0 - .04, d0, 1.5, 3.1, WHITE), box((a + b) / 2 - .37, (a + b) / 2 + .37, d0 - .07, d0, 1.58, 3.02, GLASS)]
            if not old:
                out = end + sign * reach
                blocks += [box(a, b, d0, d0 + .05, 4.0, 5.0, rail), box(a, b, d1 - .05, d1, 4.0, 5.0, rail), box(min(out, out - sign * .05), max(out, out - sign * .05), d0, d1, 4.0, 5.0, rail)]
    if not old:
        blocks += [box(door - 1.35, door + 1.35, -1.25, 0, 2.95, 3.2, "#9c958a"), *(box(door + s * 1.2 - .07, door + s * 1.2 + .07, -1.2, -1.06, .2, 2.95, "#8a3a30") for s in (-1, 1)), box(0 if not inside else reach, long if not inside else long - reach, -.1, 0, 4.25, 4.5, "#97503f")]
    sides = [round(deep * k / 4 + deep / 8, 2) for k in range(4)]
    n = round(long / 2.7)
    ground = dict(sill_m=1.42, height_m=2.2, width_m=1.15, bays_t_m=bays)
    rect = [0 if not inside else reach, long if not inside else long - reach, 0, deep]
    p = dict(eave_m=4.7 if old else 8.0, plinth_m=1.0, walls="brick",
             colors=dict(wall=wall if old else GREY, trim="#a58d5e" if old else "#8f8a80", plinth=STONE, roof="#7a5a4c" if old else "#777573", gable=wall if old else GREY, glass=GLASS, door="#5a3324", frame=WHITE, chimney="#9a4a3a", stone=STONE, ground=wall),
             cornice=dict(height_m=.3, dentils=old), storeys=[ground] if old else [ground, dict(sill_m=5.25, height_m=1.6, width_m=1.1, bays_t_m=[*bays, door])],
             front=dict(bays_t_m=sorted([*bays, door]), doors=[dict(t_m=door, width_m=1.3, height_m=2.4, steps=1)]),
             facades=dict(back=dict(bays_m=[round(rect[0] + (rect[1] - rect[0]) * (k + .5) / (n - 2), 2) for k in range(n - 2)]), left=dict(bays_m=sides[1:3]), right=dict(bays_m=sides[1:3])),
             blocks=blocks, roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=7.6 if old else ridge, rect_m=rect)]),
             chimneys=[dict(t_m=long * k, d_m=deep * .55, top_m=8.6 if old else ridge + 1.0, size_m=[.9, .6]) for k in (.22, .45, .78)])
    if not old:
        p.update(ground_m=4.25, ground_walls="brick")
    if inside:
        p["annexes"] = [dict(rect_m=[a, b, d0, d1], height_m=3.9, color=wall) for a, b in ((0, reach), (long - reach, long)) for d0, d1 in ends]
    return p


FORMS = {"245272621": lambda old=False: brick_block(28.0, 14.5, [2.2, 4.5, 6.8, 9.1, 11.2, 16.9, 19.6, 22.3, 25.2], 14.0, ((.4, 3.6), (11.0, 14.2)), "#3f6a58", 10.2, old),
         "245272575": lambda old=False: brick_block(28.05, 13.8, [2.0, 4.1, 6.2, 8.3, 10.4, 16.2, 18.7, 21.2, 23.6, 26.0], 13.2, ((.4, 3.4), (10.4, 13.4)), "#c9b48d", 9.9, old),
         "245272655": lambda old=False: brick_block(32.5, 13.9, [4.2, 6.3, 8.4, 10.5, 12.6, 18.4, 20.9, 23.4, 25.8, 28.2], 15.4, ((.5, 3.5), (10.5, 13.5)), "#b5ab95", 10.1, old, True)}
def _bays(long, door):
    return [round(2.0 + 2.3 * k, 2) for k in range(int((long - 4.0) / 2.3) + 1) if abs(2.0 + 2.3 * k - door) > 2.4]


# Nos 7 and 9: blocks of flats today, but by a resident's word barracks like 5, 11 and 15, built up later; a photograph of 1915 (private collection,
# looked at, not copied) shows such a block from the side: one storey of pale yellow brick, arched heads, a brick frieze, a hipped sheet roof, the lake behind.
# Plan from today's outline; everything else as on nos 11 and 15 (estimate).
ADDED = {"245272562": ("7", [23.0064028, 53.8581075], lambda old=True: brick_block(35.4, 11.8, _bays(35.4, 17.7), 17.7, ((.4, 3.2), (8.6, 11.4)), "#b5ab95", 9.6, True)),
         "245272586": ("9", [23.00666, 53.8584528], lambda old=True: dict(brick_block(20.9, 15.3, _bays(20.9, 10.45), 10.45, ((.4, 3.6),), "#b5ab95", 9.6, True),
                                                                             annexes=[dict(rect_m=[20.9, 22.9, 8.7, 15.6], height_m=3.9)]))}   # the step of the outline is one more low corner annexe
FORMS.update({way: form for way, (_, _, form) in ADDED.items()})
BRICKS.update({way: number for way, (number, _, _) in ADDED.items()})


def added_rows(have):
    """Entries for the blocks that have no model of today, so that the old form has something to take the place of."""
    return [dict(target=f"building-osm-way-{way}", recipe="town_house", name=f"Koszary ułanów, {STREET} {number}", anchors=dict(front=anchor), params={},
                 evidence="Plan from the OpenStreetMap outline. ", sources=[VIEW]) for way, (number, anchor, _) in ADDED.items() if f"building-osm-way-{way}" not in have]


BEFORE = {way: (lambda p, form=form: dict(form(True), front_at="front"), f"Koszary ułanów, {STREET} {BRICKS[way]}",
                "The barracks before their upper floor: the ground floor is of worn yellow brick with relieving arches, the floor above of another, smooth grey brick, so it is taken for a later addition and left out here, as are the balconies (estimate). Today: ")
          for way, form in FORMS.items()}


def entries(h):
    entry, out = h["entry"], []
    timber = "yellow-ochre boards between brown rails and strips, windows in carved brown casings, brick chimneys, a low brown roof. "
    out.append(entry("245272682", f"Dawne koszary z ceglaną wieżą, {STREET} 1", at(1550, 1749.6), short_block(),
                     "34.9 m long, 13.3 m deep; roof edge about 8.8-9 m, ridge about 10.9 m; one raised part on the western side between 15 and 20 m reaching 11.2 m; the western wall stands back by 1.1 m between its two ends.",
                     "front to Aleja Wyszyńskiego: " + timber + "In the middle a brick stair tower with a tall round-headed window and a stepped parapet, at each end a narrow projection under a little gable. The ground floor is hidden by trees and a shop; its door and the back are estimates.", [VIEW]))
    for way, long, deep, south, north, ridge, anchor in (("245272661", 48.33, 12.54, 9.0, 39.2, 10.8, (1630, 1727)), ("245272596", 48.44, 14.2, 9.6, 38.6, 10.9, (1740, 1695.4))):
        out.append(entry(way, f"Dawne koszary z dwiema ceglanymi wieżami, {STREET} {TIMBER[way]}", at(*anchor), long_block(long, deep, south, north, ridge),
                         f"{long:.1f} m long, {deep:.1f} m deep; roof edge about 8.5-9.3 m, ridge about {ridge} m; two raised parts on the eastern side at about {south:.0f} and {north:.0f} m from the street, reaching 11.2 m.",
                         "long front to the yard on the east: " + timber + "Two brick stair towers with tall round-headed windows, corbels and stepped parapets, a narrow brick pier between them, hoods over the doors." + (" The front of this one is drawn after its twin at no. 3, which the raised parts of the height model bear out; only its southern end is seen from the street." if way == "245272596" else ""), [VIEW]))
    for way, anchor, size in (("245272621", (1645, 1784.5), "28.0 m long, 14.5 m deep; roof edge about 8.2 m, ridge about 10.1 m"), ("245272575", (1675, 1775.8), "28.1 m long, 13.8 m deep; roof edge about 8.3 m, ridge about 9.8 m"), ("245272655", (1755, 1753), "32.5 m long with its low corners, 13.9 m deep; roof edge about 8.3 m, ridge about 10.1 m")):
        out.append(entry(way, f"Dawne koszary z żółtej cegły, {STREET} {BRICKS[way]}", at(*anchor), FORMS[way](), size + ".",
                         "a long block with its door in the middle of the side to the yard: the ground floor of worn yellow brick on a granite plinth, with relieving arches and blind panels beside the door, the upper floor of smooth grey brick above a red band, low annexes with balconies at the corners. "
                         + ("Its front is drawn after nos 5 and 11 and put on the flat eastern side, as at no. 5 (estimate)." if way == "245272655" else "The back and some of the low annexes are estimates."), [VIEW]))
    return out


def dates():
    return {w: dict(built=[1890, 1910], how="looks", note="barracks of the Russian regiments, later of the 1st Krechowce Uhlans; the upper floor looks later") for w in BRICKS}
