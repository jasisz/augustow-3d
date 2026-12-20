"""The timber villa with a turret opposite the water tower, ul. Turystyczna 33: as it stands today and as an old photograph shows it.

The photograph (a glass slide of the early 20th century, seen and not copied) bears no address; a resident recognised the house. The plan agrees: the turret stands on the same spot and reaches
the same height, the side porches lie where today's bays are, and the tall gabled part fills the right third of the front, which the later roof has swallowed.
The frame is the plan's: t to the right and d backwards, seen from the street in the south-west."""
import math

from rajgrodzka import Pen

WAY = "440039740"
NAME = "Dom z wieżyczką, ul. Turystyczna 33"
ANCHOR = [23.02455, 53.85382]
GLASS = "#4a5660"


def slope(P, a, b, d0, d1, y0, y1, color, thick=.12):
    """A lean-to roof between the depths d0 and d1."""
    P.box(a, b, d0, d1, min(y0, y1) - thick, max(y0, y1), color, color, shape="loft", axis="d", ends_m=[[a, b, y0 - thick, y0], [a, b, y1 - thick, y1]], caps=[True, True])


def stick(P, a, b, s0, y0, s1, y1, wide, color, out=.05):
    """A slanting bar in the upright plane from a to b, between two points (metres along, height)."""
    long = math.hypot(s1 - s0, y1 - y0)
    u, v = (s1 - s0) / long * wide / 2, (y1 - y0) / long * wide / 2
    outline = [[s0 + v, y0 - u], [s1 + v, y1 - u], [s1 - v, y1 + u], [s0 - v, y0 + u]]
    ts, ds = (a[0], b[0]), (a[1], b[1])
    P.box(min(ts) - .05, max(ts) + .05, min(ds) - .05, max(ds) + .05, min(y for _, y in outline), max(y for _, y in outline), color, color, shape="panel", line_m=[list(a), list(b)],
          outline_m=[[round(s, 3), round(y, 3)] for s, y in outline], reach_m=[-out, out])


def fretwork(P, a, b, low, color, high=.85, step=.8):
    """A balustrade of crossed laths."""
    long = math.dist(a, b)
    for y in (low + .06, low + high):
        P.on(a, b, 0, long, y - .04, y + .04, color, .04, -.04)
    n = max(1, round(long / step))
    for k in range(n):
        s0, s1 = long * k / n, long * (k + 1) / n
        stick(P, a, b, s0, low + .06, s1, low + high, .06, color, .025)
        stick(P, a, b, s0, low + high, s1, low + .06, .06, color, .025)
        P.on(a, b, (s0 + s1) / 2 - .03, (s0 + s1) / 2 + .03, low, low + high, color, .03, -.03)
    for s in (0, long):
        P.on(a, b, max(0, s - .05), min(long, s + .05), low, low + high + .08, color, .05, -.05)


def post(P, t, d, low, high, color, arms=()):
    P.box(t - .07, t + .07, d - .07, d + .07, low, high, color)
    for s in arms:                                                       # the branching struts under the eaves
        stick(P, (t - 1, d), (t + 1, d), 1, high - .75, 1 + .55 * s, high - .08, .09, color, .04)


def ring(t, d, r, n=8):
    return [(t + r * math.cos(2 * math.pi * (k + .5) / n), d + r * math.sin(2 * math.pi * (k + .5) / n)) for k in range(n)]


def today():
    wall, pale, sheet, brown, board, rust = "#e6cfbc", "#efe9df", "#b4b8ba", "#6d4a3c", "#57402f", "#96503f"
    P, white = Pen(), "#f4f2ec"
    front, right = ((2.2, 2.3), (13.4, 2.3)), ((13.4, 2.3), (13.4, 17.2))
    cross_r, cross_l = ((15.6, 7.4), (15.6, 12.6)), ((0, 12.6), (0, 7.4))
    P.box(1.8, 13.8, 1.95, 2.35, 4.72, 4.9, brown)                                           # the ledge across the front gable
    # ---- the bay with the open loggia of dark boards
    P.box(5.3, 10.1, -.35, 2.35, 4.0, 4.15, brown)
    P.box(5.6, 9.8, .0, 2.3, 4.15, 4.25, board)
    for a, b in (((5.6, 0), (9.8, 0)), ((9.8, 0), (9.8, 2.3)), ((5.6, 2.3), (5.6, 0))):
        P.on(a, b, 0, math.dist(a, b), 4.2, 5.35, board, .05, -.05, pattern="timber")
        P.on(a, b, 0, math.dist(a, b), 5.35, 5.43, "#7b5c44", .09, -.09)
        P.on(a, b, 0, math.dist(a, b), 6.95, 7.12, board, .06, -.06)
    for t in (5.68, 7.7, 9.72):
        post(P, t, .08, 5.35, 7.0, board)
    for s0, s1 in ((.05, .6), (2.15, 2.7), (2.05, 1.5), (4.15, 3.6)):
        stick(P, (5.6, .08), (9.8, .08), s0, 6.35, s1, 6.95, .1, board, .05)
    P.on((5.6, 2.3), (9.8, 2.3), 0, 4.2, 4.25, 7.0, wall, .03)
    P.on((5.6, 2.3), (9.8, 2.3), 1.5, 2.5, 4.3, 6.4, "#5b4436", .06)
    for t, color in ((6.3, "#c25a78"), (7.0, "#d8d0d4"), (8.3, "#c25a78"), (9.2, "#d0708c")):      # the flower boxes on the parapet
        P.box(t - .3, t + .3, -.28, -.08, 5.2, 5.38, "#a8603f")
        P.box(t - .3, t + .3, -.3, -.04, 5.38, 5.6, color, "#6f8a52")
    # ---- the turret
    P.box(1.75, 4.85, 3.75, 6.85, 7.28, 7.4, brown)
    c = (3.3, 5.3)
    square = lambda q: [(c[0] - q, c[1] - q), (c[0] + q, c[1] - q), (c[0] + q, c[1] + q), (c[0] - q, c[1] + q)]  # noqa: E731
    P.solid("tent", square(1.65), 7.4, 8.75, rust, rust, ridge_m=[c])
    P.solid("tent", square(.78), 8.0, 10.9, rust, "#8a4638", ridge_m=[c])
    # ---- windows
    for a, b, places in ((*front, ((1.7, 1.2), (9.6, 1.2))), (*right, ((2.6, 1.2),)), (*cross_r, ((1.4, 1.1), (3.8, 1.1))), (*cross_l, ((1.5, 1.1), (3.7, 1.1))), ((9.8, 0), (9.8, 2.3), ((1.15, 1.0),)), ((13.4, 17.2), (2.2, 17.2), ((1.8, 1.1), (9.4, 1.1)))):
        for s, wide in places:
            P.window(a, b, s, wide, 1.35, 2.95, 2, 1, white, GLASS, wall)
    P.window(*cross_r, 2.6, 1.0, 5.45, 6.85, 1, 1, white, GLASS, wall)
    P.window(*cross_l, 2.6, 1.0, 5.45, 6.85, 1, 1, white, GLASS, wall)
    P.window(*front, 8.6, .6, 5.2, 6.1, 1, 1, white, GLASS, wall)
    P.window((13.4, 17.2), (2.2, 17.2), 5.6, 1.1, 5.4, 6.8, 2, 1, white, GLASS, wall)
    P.window((13.0, 19.3), (3.0, 19.3), 3, 1.1, 1.2, 2.5, 2, 1, white, GLASS, wall)
    P.on((13.0, 19.3), (3.0, 19.3), 6.2, 7.2, .4, 2.5, "#6a4a38", .06)
    P.box(5.0, 5.75, 7.0, 7.6, 7.3, 9.7, "#cfc9be", "#6d4a3c")
    return dict(front_at="front", base_m=.25, colors=dict(wall=wall, trim=brown, frame=white, glass=GLASS, plinth="#8f867b", base=wall, sheet=sheet, roof=sheet, accent=brown),
                bodies=[dict(rect_m=[2.2, 13.4, 2.3, 17.2], height_m=4.75, plinth_m=.6, color=wall), dict(rect_m=[0, 15.6, 7.4, 12.6], height_m=4.75, plinth_m=.6, color=wall),
                        dict(rect_m=[5.6, 9.8, 0, 2.3], height_m=4.0, plinth_m=.6, color=pale), dict(rect_m=[1.9, 4.7, 3.9, 6.7], height_m=7.3, plinth_m=.6, color=pale),
                        dict(rect_m=[2.3, 6.2, 6.6, 7.9], height_m=8.0, plinth_m=.6, color="#cdd1d2", pattern="timber_upright"), dict(rect_m=[3.0, 13.0, 17.2, 19.3], height_m=3.3, plinth_m=.5, color=wall)],
                roofs=[dict(rect_m=[2.2, 13.4, 2.3, 17.2], kind="gable", ridge="perpendicular", eave_m=4.8, ridge_m=8.6, overhang_m=.4, verge_m=.35, color=sheet, gable=wall),
                       dict(rect_m=[0, 15.6, 7.4, 12.6], kind="gable", ridge="parallel", eave_m=4.8, ridge_m=8.3, overhang_m=.4, verge_m=.35, color=sheet, gable=wall),
                       dict(rect_m=[5.6, 9.8, 0, 4.5], kind="gable", ridge="perpendicular", eave_m=7.1, ridge_m=8.0, overhang_m=.45, verge_m=.35, color=sheet, gable=board, pattern="timber_upright"),
                       dict(rect_m=[3.0, 13.0, 17.2, 19.3], kind="gable", ridge="perpendicular", eave_m=3.4, ridge_m=4.6, overhang_m=.3, verge_m=.2, color=sheet, gable=wall)],
                stacks=[], blocks=P.blocks)


def before(_params):
    """The villa of the photograph: boards, a turret over the corner room, a loggia over a veranda and a tall gabled part."""
    board, trim, sheet, dark, frame = "#c0a27c", "#8a6a4e", "#c4c1b6", "#9c7c5c", "#a98a68"
    P = Pen()
    lay = dict(pattern="timber")
    # ---- veranda and loggia between the turret and the gabled part
    P.box(4.6, 9.2, 2.1, 4.9, .05, .42, "#9a8c7a", "#a89880")
    for t, arms in ((4.75, (1,)), (6.2, (-1, 1)), (7.65, (-1, 1)), (9.1, (-1,))):
        post(P, t, 2.25, .42, 3.25, trim, arms)
        post(P, t, 3.05, 3.75, 6.5, trim)
    fretwork(P, (7.65, 2.25), (9.1, 2.25), .42, trim, .8)
    slope(P, 4.45, 9.2, 1.8, 3.0, 3.25, 3.75, sheet)
    P.box(4.6, 9.2, 2.9, 4.9, 3.6, 3.75, "#a89880")
    fretwork(P, (4.6, 3.05), (9.2, 3.05), 3.75, trim)
    slope(P, 4.5, 9.3, 2.6, 5.0, 6.5, 6.95, sheet)
    ground, upper = ((4.6, 4.9), (9.2, 4.9)), ((4.6, 4.9), (9.2, 4.9))
    P.on(*ground, .4, 1.5, .42, 2.75, dark, .06)
    P.window(*ground, 3.2, 1.1, 1.1, 2.7, 2, 2, frame, GLASS, trim)
    P.window(*upper, 3.6, 1.0, 4.7, 6.1, 2, 2, frame, GLASS, trim)
    P.on(*upper, 1.0, 2.0, 3.8, 6.0, dark, .06)
    # ---- the corner room with its terrace and the eight-sided turret
    P.box(1.95, 4.75, 2.1, 5.2, 3.45, 3.6, sheet)
    fretwork(P, (2.1, 2.25), (4.55, 2.25), 3.6, trim)
    fretwork(P, (2.1, 5.0), (2.1, 2.25), 3.6, trim)
    P.window((2.2, 2.3), (4.6, 2.3), 1.25, 1.0, 1.0, 2.8, 2, 2, frame, GLASS, trim)
    P.window((2.2, 9.0), (2.2, 2.3), 5.6, .9, 1.0, 2.8, 2, 2, frame, GLASS, trim)
    c = (3.4, 5.25)
    walls = ring(*c, 1.45)
    P.solid("prism", walls, 3.5, 6.85, board, sheet, **lay)
    for k in range(8):
        b, a = walls[k], walls[(k + 1) % 8]
        if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) < 0:
            a, b = b, a
        long = math.dist(a, b)
        P.on(a, b, 0, .1, 3.6, 6.8, trim, .03)
        P.on(a, b, long - .1, long, 3.6, 6.8, trim, .03)
        P.on(a, b, 0, long, 6.6, 6.82, trim, .05)
        if max(a[1], b[1]) < c[1] + .7:
            door = k % 4 == 1
            P.window(a, b, long / 2, .62, 3.75 if door else 4.6, 6.2, 1 if not door else 2, 2, frame, GLASS, trim)
    P.solid("tent", ring(*c, 1.9), 6.78, 9.0, sheet, sheet, ridge_m=[c])
    P.solid("tent", ring(*c, 1.3), 7.4, 10.9, sheet, "#cdcabf", ridge_m=[c])
    P.box(c[0] - .03, c[0] + .03, c[1] - .03, c[1] + .03, 10.8, 11.7, trim)
    # ---- the tall gabled part
    a, b = (9.2, 2.0), (13.4, 2.0)
    P.on(a, b, .5, 1.6, .45, 2.85, dark, .07)
    P.on(a, b, .4, 1.7, 2.85, 3.0, trim, .1)
    for t in (3.0,):
        P.window(a, b, t, 1.0, 1.1, 2.9, 2, 2, frame, GLASS, trim)
    for t in (1.15, 3.0):
        P.window(a, b, t, .95, 4.9, 6.75, 2, 2, frame, GLASS, trim)
    for s in (0, 4.1):
        P.on(a, b, s, s + .1, .4, 7.5, trim, .04)
    P.on(a, b, 0, 4.2, 3.55, 3.68, trim, .05)
    P.on(a, b, 0, 4.2, 7.35, 7.5, trim, .07)
    for s0, y0, s1, y1 in ((-.75, 7.0, 2.1, 9.45), (4.95, 7.0, 2.1, 9.45), (.75, 8.25, 3.45, 8.25), (2.1, 7.5, 2.1, 10.7), (1.75, 9.0, 2.55, 10.1), (2.45, 9.0, 1.65, 10.1)):   # the truss before the gable
        stick(P, (9.2, 1.45), (13.4, 1.45), s0, y0, s1, y1, .13, trim, .05)
    side = ((13.4, 2.0), (13.4, 9.0))
    P.window(*side, 4.8, .95, 4.9, 6.6, 2, 2, frame, GLASS, trim)
    # ---- the low wing at the right behind its porch, the small porch at the left
    P.box(13.2, 18.4, 8.2, 13.2, .4, 3.4, board, board, **lay)                # beyond today's outline, so blocks and not a body: a body would be cut at the outline
    P.box(13.2, 18.45, 8.15, 13.25, -.2, .4, "#8d8478")
    P.box(13.4, 18.4, 6.4, 8.2, .05, .4, "#9a8c7a", "#a89880")
    for t, arms in ((13.55, (1,)), (15.2, (-1, 1)), (16.8, (-1, 1)), (18.3, (-1,))):
        post(P, t, 6.55, .4, 2.95, trim, arms)
    slope(P, 13.4, 18.7, 6.1, 8.3, 2.95, 3.35, sheet)
    P.on((13.4, 8.2), (18.4, 8.2), .7, 1.7, .4, 2.5, dark, .06)
    P.window((13.4, 8.2), (18.4, 8.2), 3.3, 1.0, 1.0, 2.5, 2, 2, frame, GLASS, trim)
    P.window((18.4, 8.2), (18.4, 13.2), 2.5, 1.0, 1.0, 2.5, 2, 2, frame, GLASS, trim)
    P.box(.2, 2.2, 3.4, 8.2, .05, .4, "#9a8c7a", "#a89880")
    for d in (3.55, 5.8, 8.05):
        post(P, .35, d, .4, 2.75, trim)
    fretwork(P, (.35, 8.05), (.35, 3.55), .4, trim, .8)
    P.box(0, 2.3, 3.2, 8.4, 2.7, 3.3, sheet, sheet, shape="loft", axis="t", ends_m=[[3.2, 8.4, 2.63, 2.75], [3.2, 8.4, 3.18, 3.3]], caps=[True, True])
    for s in (2.2, 5.0, 7.8):
        for y in (1.1, 4.7):
            P.window((9.2, 14.0), (2.2, 14.0), min(s, 6), 1.0, y, y + 1.6, 2, 2, frame, GLASS, trim)
    for t, d, low, high in ((7.2, 9.5, 7.2, 8.9), (16.6, 11.0, 3.4, 4.9)):
        P.box(t - .3, t + .3, d - .25, d + .25, low, high, "#b98a70", "#6b5a4c")
    wood = lambda t0, t1, d0, d1, high: dict(rect_m=[t0, t1, d0, d1], height_m=high, plinth_m=.4, color=board, **lay)  # noqa: E731
    return dict(front_at="front", base_m=.25, colors=dict(wall=board, trim=trim, frame=frame, glass=GLASS, plinth="#8d8478", base=board, sheet=sheet, roof=sheet, accent=trim),
                bodies=[wood(2.2, 4.6, 2.3, 5.0, 3.45), wood(2.2, 9.2, 4.9, 14.0, 6.6), wood(9.2, 13.4, 2.0, 9.0, 7.5), wood(9.2, 13.4, 9.0, 14.0, 3.4)],
                roofs=[dict(rect_m=[2.2, 9.2, 4.9, 14.0], kind="gable", ridge="parallel", eave_m=6.65, ridge_m=8.0, overhang_m=.35, verge_m=.3, color=sheet, gable=board, **lay),
                       dict(rect_m=[9.2, 13.4, 2.0, 9.0], kind="gable", ridge="perpendicular", eave_m=7.5, ridge_m=9.5, overhang_m=.6, verge_m=.6, color=sheet, gable=dark, pattern="timber_upright"),
                       dict(rect_m=[9.2, 18.4, 8.2, 14.0], kind="gable", ridge="parallel", eave_m=3.4, ridge_m=4.3, overhang_m=.35, verge_m=.3, color=sheet, gable=board, **lay)],
                stacks=[], blocks=P.blocks)


SEEN = ("pale pink plaster under light sheet roofs that cross in the middle, a white square turret with a steep rusty spire, a bay towards the street with an open loggia of dark boards and flower boxes above it; seen from two places on ul. Turystyczna "
        "in August 2024. The rear, the north-western side and some windows are estimates. Age: the city's list of monuments says the beginning of the 20th century.")
MEASURED = "core 11.2 x 14.9 m crossed by a part 15.6 m long, eaves about 4.9 m, ridges 8.6 and 8.3 m, the turret 2.8 m wide with its tip above 10 m, a lower porch at the rear."
STREET = [dict(name="Google Street View, ul. Turystyczna, August 2024 (visual reference only, not redistributed)", url="https://www.google.com/maps", license="Google terms", date="2026-12-19", status="Consulted as reference")]
OLD_NAME = "Drewniana willa z wieżyczką, dziś ul. Turystyczna 33"
KNOWN = ("The villa as a glass slide of the early 20th century shows it, seen and not copied: boards, an eight-sided turret over the corner room, a loggia over a veranda and a tall gabled part with a timber truss. The slide bears no address; a resident recognised the house, "
         "and place, width and height of the turret, the side porches and the width of the front agree with today's plan. Colours, the depth of the parts, the low wing at the right and the rear are estimates. Today: ")
BEFORE = {WAY: (before, OLD_NAME, KNOWN)}


def houses(h, _today):
    look = {k: v for k, v in today().items() if k != "front_at"}
    return [dict(h["entry"](int(WAY), NAME, ANCHOR, look, MEASURED, SEEN, STREET), recipe="estate_block")]
