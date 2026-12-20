"""Houses that a postcard shows from the basilica tower about 1931-1939 (J. Rotsztejn, "Widok ogólny") and that are gone or rebuilt.

The camera was recovered from buildings that still stand (the school on Mlynska, 3 Maja 29, the Water Board, the lock house); it puts
them within a few pixels. The corners of the vanished houses were then read off the postcard and laid on the ground. Looked at, not copied.
"""
import math

from rajgrodzka import Pen

# The postcard also shows Mlynska 31 and 39, timber houses that still stand.
STILL = {"245889958", "245889939"}

O, KX, KY = (22.981364, 53.842906), 111320 * math.cos(math.radians(53.844)), 111132
SW, NW = (-.559, -.829), (-.829, .559)
GLASS, WHITE, TIN, SHINGLE, WOOD = "#46525a", "#e6e1d3", "#9aa19f", "#5d564d", "#6d5b47"
NOTE = ("From a postcard taken from the tower of the basilica between 1931 and 1939: place and plan worked out from the perspective, give or take three metres; "
        "the walls that it shows are drawn as seen, the others and the colours are estimated.")


def colors(wall, roof, **more):
    return dict(dict(wall=wall, roof=roof, trim=wall, glass=GLASS, sheet=roof, plinth="#8c877c", base=wall, door="#4a3a2c", frame="#ece8dc", accent=wall, rail="#2f2d2b",
                     side=wall, gable=wall), **more)


def lonlat_of(x, y):
    return O[0] + x / KX, O[1] + y / KY


def house(ghost, number, name, corner, facing, w, d, eave, ridge, seen, wall=WOOD, roof=SHINGLE, kind="gable", along="parallel", front=(), left=(), right=(), back=(), door=None,
          sill=.95, high=1.3, wide=.95, pattern="timber", gable=None, chimneys=(), blocks=(), parts=(), more=(), bodies=()):
    """A plain house: `corner` is its front left corner in metres from the basilica."""
    u, v = (-facing[1], facing[0]), (-facing[0], -facing[1])
    at = (O[0] + (corner[0] + u[0] * w / 2 + v[0] * d / 2) / KX, O[1] + (corner[1] + u[1] * w / 2 + v[1] * d / 2) / KY)
    look = dict(pattern=pattern) if pattern else {}
    st = [dict(side=s, kind="window", at_m=a, levels=[0], sill_m=sill, height_m=high, width_m=wide, surround=True) for s, row in (("front", front), ("left", left), ("right", right), ("back", back)) for a in row]
    if door is not None:
        st.append(dict(side="front", kind="door", at_m=door, width_m=1.1, height_m=2.1, sill_m=max(.15, sill - .75), steps=2))
    top = dict(rect_m=[0, w, 0, d], kind=kind, ridge=along, eave_m=eave, ridge_m=ridge, overhang_m=.4, color=roof, gable=gable or wall)
    if pattern:
        top["pattern"] = "timber_upright" if pattern == "timber" else pattern
    return ghost(number, name, at, facing, w, d, dict(
        colors=colors(wall, roof), bodies=[dict(rect_m=[0, w, 0, d], height_m=eave, plinth_m=max(.35, sill - .7), color=wall, **look), *bodies], roofs=[top, *parts], stacks=[*st, *more],
        blocks=[*blocks, *(dict(rect_m=[t - .35, t + .35, e - .3, e + .3], from_m=eave, to_m=ridge + .9, color="#a5705a", top="#6b4a3c") for t, e in chimneys)]), seen + " " + NOTE)


def corner_house(ghost):
    """3 Maja and the side street: white plaster, a cut corner with the shop door, a gabled attic on each street."""
    W, D = 16, 12.6
    P, left = Pen(), ((0, 12.6), (0, 0))
    P.box(0, 2.6, 2.9, 9.1, 4.6, 7.0, WHITE)
    for m in (5.2, 7.5):
        P.window(*left, m, .95, 5.1, 6.6, 2, 2, "#8a7f6c", GLASS, WHITE)
    P.on(*left, 3.3, 9.9, 6.85, 7.1, "#f0ecdf", .12)
    P.on(*left, 0, 9.9, 4.55, 4.75, "#f0ecdf", .1)
    P.box(-1.7, 0, 3.4, 7.4, .5, 3.2, "#54473a", pattern="timber_upright")                  # the boarded porch
    P.box(-1.7, 0, 3.4, 7.4, -.3, .5, "#8c877c")
    P.box(-1.2, 0, 2.0, 3.4, -.3, .4, "#8c877c")
    at = (O[0] + (116.6 - SW[1] * W / 2 - SW[0] * D / 2) / KX, O[1] + (17.0 + SW[0] * W / 2 - SW[1] * D / 2) / KY)
    g = ghost(20, "Dom na rogu, ul. 3 Maja (miejsce nr 23)", at, SW, W, D, {}, "A white corner house with a shop door in the cut corner, gabled attics and a balcony. " + NOTE)
    window = dict(sill_m=1.6, height_m=1.75, width_m=1.0)
    g["entry"].update(recipe="town_house", params=dict(
        front_at="front", eave_m=4.9, plinth_m=.95, colors=colors(WHITE, "#8b8d89", trim="#f0ecdf", frame="#8a7f6c", chimney="#9a6a52"), cornice=dict(height_m=.3),
        storeys=[dict(window, bays_t_m=[4.2, 5.9, 7.7, 9.2, 10.7, 12.5, 14.4])],
        corners=[dict(at="front-left", kind="chamfer", size_m=2.7, bays_m=[], storeys=[], doors=[dict(t_m=1.9, width_m=1.9, height_m=2.9, steps=4, color="#3a332c")])],
        front=dict(balconies=[dict(t_m=9.2, width_m=2.6, level_m=4.85, depth_m=.9)],
                   gables=[dict(t0_m=6.7, t1_m=11.7, eave_m=7.5, peak_m=8.8, openings=[dict(width_m=.95, height_m=2.0, sill_m=5.0, door=True), dict(width_m=.8, height_m=1.4, sill_m=5.5, offset_m=-1.6), dict(width_m=.8, height_m=1.4, sill_m=5.5, offset_m=1.6)])]),
        facades=dict(left=dict(bays_m=[1.4, 3.8, 9.3], storeys=[window]), right=dict(plain=True, bays_m=[]), back=dict(bays_m=[3, 7, 11], storeys=[window])),
        roof=dict(overhang_m=.35, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.3), dict(rect_m=[0, 7.5, 2.9, 9.1], kind="gable", ridge="parallel", eave_m=7.0, ridge_m=8.4)]),
        chimneys=[dict(t_m=6.2, d_m=7.2, top_m=10.4, size_m=[1.0, .7])],
        blocks=[*P.blocks, dict(rect_m=[-1.95, .1, 3.2, 7.6], from_m=3.2, to_m=3.9, shape="tent", plan_m=[[-1.95, 3.2], [.1, 3.2], [.1, 7.6], [-1.95, 7.6]], ridge_m=[[-1.0, 5.4], [0, 5.4]], color="#4d4740", top="#4d4740")]))
    return g


def houses(ghost):
    """The block between 3 Maja and Mlynska east of the side street."""
    H = lambda *a, **k: house(ghost, *a, **k)  # noqa: E731
    balcony = [dict(rect_m=[4.3, 7.1, -1.0, 0], from_m=3.15, to_m=3.3, color="#4a4036", top="#4a4036"), *(dict(rect_m=r, from_m=3.3, to_m=4.2, color="#3f382f", top="#3f382f", pattern="timber_upright") for r in ([4.3, 7.1, -1.0, -.94], [4.3, 4.36, -1.0, 0], [7.04, 7.1, -1.0, 0])),
               ]
    upper = [dict(side="front", kind="window", at_m=t, levels=[0], sill_m=3.9, height_m=1.2, width_m=.9, surround=True) for t in (4.1, 7.3)] + [dict(side="front", kind="door", at_m=5.7, sill_m=3.3, height_m=1.95, width_m=.9)]
    return [
        corner_house(ghost),
        H(21, "Dom parterowy, ul. 3 Maja (miejsce nr 23)", (130.2, 7.9), SW, 9.2, 11.5, 4.6, 8.4, "A one-storey house next to the corner one, under a dark shingled roof.", wall=WHITE, pattern=None, front=(1.5, 3.4, 7.4), door=5.4, sill=1.5, high=1.7, chimneys=((2.2, 6.0),)),
        H(22, "Drewniany dom z facjatą w głębi podwórza, ul. 3 Maja", (154.5, 26.0), NW, 11.4, 9.5, 3.4, 7.3, "A dark timber house in the yard under a sheet roof, with a gabled attic and a wooden balcony.", wall="#5d4c3b", roof=TIN, front=(1.5, 4.0, 9.8), door=5.8,
          blocks=balcony, more=upper, bodies=[dict(rect_m=[3.0, 8.4, 0, 3.5], height_m=5.5, color="#5d4c3b", pattern="timber")], parts=[dict(rect_m=[3.0, 8.4, 0, 5.5], kind="gable", ridge="perpendicular", eave_m=5.5, ridge_m=7.2, overhang_m=.35, color=TIN, gable="#5d4c3b", pattern="timber_upright")]),
        H(23, "Biały domek w podwórzu, ul. 3 Maja", (151.8, 17.0), SW, 7.0, 8.5, 3.4, 5.6, "A small white house in the yard under a dark sheet roof.", wall=WHITE, roof="#55524d", pattern=None, front=(2.2,), left=(5.6,), door=5.2),
        H(24, "Długi dom drewniany, ul. ks. Skorupki", (141.7, 53.2), NW, 15.6, 8.6, 3.2, 7.4, "A long dark timber house on the side street under a steep shingled roof, five windows and a door with steps, a picket fence in front.", wall="#4f4236", front=(1.8, 4.2, 10.6, 13.4), right=(2.4, 6.4), door=7.6, chimneys=((8.4, 4.3),),
          blocks=[dict(rect_m=[t, t + .1, -1.95, -1.91], from_m=-.2, to_m=1.1, color="#6f6557", top="#6f6557") for t in [k * .16 for k in range(98)] if not 6.9 < t < 8.3] + [dict(rect_m=[a, b, -1.91, -1.86], from_m=.75, to_m=.83, color="#5d5448", top="#5d5448") for a, b in ((0, 6.9), (8.3, 15.6))]),
        H(25, "Stodoła, ul. ks. Skorupki", (152.5, 62.0), NW, 8.5, 9.5, 3.0, 7.0, "A barn behind the long house, under a shingled roof.", wall="#4a3f34", along="perpendicular", door=4.2),
        H(26, "Dom z białym szczytem, ul. ks. Skorupki", (114.7, 50.7), SW, 8.5, 15.5, 3.3, 7.6, "A long house with a gable of white boards, a door with shutters and two windows.", wall="#ddd8ca", pattern="timber_upright", gable="#ddd8ca", along="perpendicular", front=(6.5,), left=(3, 6, 10), door=4.2, chimneys=((4.3, 9.0),),
          more=[dict(side="front", kind="window", at_m=4.2, levels=[0], sill_m=4.3, height_m=1.2, width_m=1.2, wall_m=2.5)]),
        H(27, "Biały dom z gankiem, ul. Młyńska", (183.0, 71.2), SW, 13.0, 14.0, 6.0, 9.0, "A white house on a high cellar with seven windows to Mlynska and a glazed porch on the side.", wall="#e9e5d9", roof="#45423e", pattern=None, front=[1.3 + 1.75 * k for k in range(7)], sill=2.5, high=1.85, wide=.95, chimneys=((3, 7), (6.5, 7.4), (10, 7)),
          blocks=[dict(rect_m=[-2.4, 0, 5.2, 8.4], from_m=-.3, to_m=3.9, color="#ddd8c9", top="#8d8a83"), *(dict(rect_m=[-2.43, -2.4, 5.4 + .75 * k, 5.95 + .75 * k], from_m=1.9, to_m=3.4, color=GLASS, top=GLASS) for k in range(4))],
          more=[dict(side="left", kind="window", at_m=7.0, levels=[0], sill_m=6.3, height_m=1.2, width_m=.8, wall_m=5)] + [dict(side="front", kind="window", at_m=1.3 + 1.75 * k, levels=[0], sill_m=.5, height_m=.6, width_m=.8) for k in range(7)]),
        H(29, "Długi biały dom, ul. Młyńska", (255.5, 21.4), SW, 16.5, 10.0, 4.3, 7.4, "A long white house with eight windows to Mlynska.", wall=WHITE, roof="#5f5b55", pattern=None, front=[1.4 + 1.95 * k for k in range(8)], left=(3, 7), sill=1.4, high=1.7, chimneys=((4, 5), (12, 5))),
    ]


def maja19():
    """3 Maja 19 before it was pulled down and built anew: lower, in bare plaster, known from Street View of 2012-2019."""
    wall = "#c3b69d"
    light = dict(sill_m=1.0, height_m=1.8, width_m=1.05)
    part = lambda t0, t1, at: dict(t0_m=t0, t1_m=t1, eave_m=6.55, peak_m=8.1, openings=[dict(width_m=.95, height_m=2.0, sill_m=3.85, door=True), dict(width_m=.95, height_m=1.45, sill_m=4.4, offset_m=-at), dict(width_m=.95, height_m=1.45, sill_m=4.4, offset_m=at)])  # noqa: E731
    return dict(
        front_at="front", eave_m=4.4, plinth_m=.45, colors=colors(wall, "#7b746a", trim="#d0c5ae", frame="#f0ede4", door="#6a4030", chimney="#9a6a52", plinth="#9b9284"), cornice=dict(height_m=.3),
        pilasters=dict(at_t_m=[12.2, 15.4], width_m=.35, color="#cbbfa8"), string_courses_m=[3.55],
        storeys=[dict(light, bays_t_m=[1.9, 6.4, 10.6, 12.9, 14.9, 19.0, 22.6])],
        front=dict(doors=[dict(t_m=4.2, width_m=1.0, height_m=2.4, steps=1), dict(t_m=8.5, width_m=1.2, height_m=2.6, steps=2), dict(t_m=17.1, width_m=1.0, height_m=2.4, steps=2), dict(t_m=20.8, width_m=1.2, height_m=2.6, steps=1), dict(t_m=24.8, width_m=1.0, height_m=2.4, steps=2)],
                   balconies=[dict(t_m=8.5, width_m=4.0, level_m=3.75, depth_m=1.0), dict(t_m=20.8, width_m=3.4, level_m=3.75, depth_m=1.0)],
                   gables=[part(5.4, 11.6, 2.05), part(18.4, 23.2, 1.5)]),
        roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.4)], dormers=[dict(t_m=13.1, width_m=1.2, height_m=1.2), dict(t_m=16.6, width_m=1.1, height_m=1.0)]),
        chimneys=[dict(t_m=3.0, d_m=6.8, top_m=8.3, size_m=[.8, .6]), dict(t_m=15.0, d_m=6.8, top_m=8.4, size_m=[.8, .6])], quiet_sides=dict(levels=[light], seed=19))


def maja29(today):
    """3 Maja 29 before its top floor: two storeys on a high cellar under a bright hipped roof."""
    p = dict(today)
    p.update(eave_m=10.6, string_courses_m=[], storeys=p["storeys"][:2], front=dict(doors=p["front"]["doors"]), roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=14.2)]),
             blocks=[b for b in p.get("blocks", []) if b["to_m"] <= 10.4], colors=dict(p["colors"], wall="#ebe8de", side="#ebe8de", gable="#ebe8de", trim="#e2ddcf", surround="#e2ddcf", roof=TIN, plinth="#b3aea2"),
             chimneys=[dict(t_m=t, d_m=d, top_m=15.0, size_m=[.9, .6]) for t, d in ((5, 4.5), (9, 4.8), (13, 4.5), (6, 9), (10, 8.6), (14.5, 9))])
    return p


# Standing houses that looked different: way -> (parameters or a function of today's, what is known)
BEFORE = {
    "244949318": (lambda today: maja19(), "The house as it stood until about 2020, read off Street View of 2012-2019 (looked at, not copied): lower than today's new building, two gabled attics with iron balconies, five doors, small dormers. The eaves and ridge are estimated from the doors. "),
    "244949311": (maja29, "A postcard from the basilica tower (1931-1939) shows the same walls two storeys high on a cellar, under a hipped roof of bright sheet with many chimneys; the third floor and the arched attic came later. The old height is worked out from the perspective. "),
}
