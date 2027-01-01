"""The bank of the Netta between the lock and the meadow about 1935, read off two views from the same turret.

One is a postcard ("Widok ogólny"), the other a negative of Henryk Poddębski of 1935 in the National Digital Archive (3/131/0/-/3/12). Both cameras were
recovered from the towers of the basilica, the corners of the school on Mlynska and the water's edge; they come out within four metres of each other, in the
turret of the Water Board by the lock, and put the same corners on the ground within about five metres of each other. Both were looked at and not copied.
"""
import math

from rajgrodzka import Pen
from widok import GLASS, KX, KY, O, SHINGLE, TIN, WHITE, WOOD, colors, house

NOTE = ("Seen on a postcard and on a negative by Henryk Poddębski of 1935 (National Digital Archive), both taken from the turret of the Water Board: place and size worked out from the two perspectives, "
        "give or take some three metres; the hidden sides and the colours are estimated.")
PLANK = "#96856c"


def lonlat(x, y):
    return O[0] + x / KX, O[1] + y / KY


def centre(corner, f, w, d):
    """The middle of a plan w x d whose front left corner is given in metres from the basilica."""
    return lonlat(corner[0] - f[1] * w / 2 - f[0] * d / 2, corner[1] + f[0] * w / 2 - f[1] * d / 2)


def pickets(P, t0, t1, d, color="#a3947b", high=1.45):
    for a in range(int((t1 - t0) / .2)):
        P.box(t0 + .2 * a, t0 + .2 * a + .13, d - .02, d + .02, -.3, high + .06 * (a % 3), color)
    for y in (.4, 1.1):
        P.box(t0, t1, d + .02, d + .08, y, y + .09, "#7d705b")


def tenement(ghost):
    """The two-storey timber house on the towpath, with a glazed door under each end window and two small balconies."""
    W, D, f = 15.0, 12.0, (.84, .55)
    f = tuple(v / math.hypot(*f) for v in f)
    wall, frame, P = "#8f7a60", "#f0ece0", Pen()
    front, left, right = ((0, 0), (W, 0)), ((0, D), (0, 0)), ((W, 0), (W, D))
    for t in (2.35, 13.0):                                                                   # a window, a door and a window under one frame, on both floors
        for y in (.75, 4.0):
            P.on(*front, t - 1.2, t + 1.2, y + .55, y + 2.2, frame, .05)
            P.on(*front, t - .5, t + .5, y - .15, y + 2.2, frame, .06)
            for a, b in ((-1.1, -.6), (.6, 1.1), (-.42, -.04), (.04, .42)):
                for c, e in ((.65, 1.5), (1.6, 2.1)):
                    P.on(*front, t + a, t + b, y + c, y + e, GLASS, .08)
    for t, w in ((5.0, 1.15), (7.6, 1.15), (10.1, 1.15)):
        P.window(*front, t, w, 4.6, 6.05, 2, 2, frame, GLASS, frame)
        if t != 7.6:
            P.window(*front, t, w, 1.35, 2.8, 2, 2, frame, GLASS, frame)
    P.on(*front, 7.0, 8.2, .15, 2.75, frame, .05)                                             # the house door, half open
    P.on(*front, 7.12, 7.7, .2, 2.6, "#d9d2c0", .08)
    P.on(*front, 7.7, 8.08, .2, 2.6, "#3a332c", .07)
    for a, b in ((.7, 4.1), (12.0, 14.9)):                                                    # thin balconies on iron brackets
        P.box(a, b, -.95, 0, 3.6, 3.72, "#5d5043")
        for t in (a + .1, b - .16):
            P.box(t, t + .06, -.95, 0, 3.45, 3.6, "#4a4138")
            P.box(t, t + .06, -.93, -.87, 3.72, 4.6, "#4a4138")
        P.box(a, b, -.93, -.88, 4.55, 4.6, "#4a4138")
        for k in range(int((b - a) / .28)):
            P.box(a + .28 * k, a + .28 * k + .03, -.92, -.89, 3.72, 4.55, "#4a4138")
    for s in (3.4,):                                                                          # the near side has one window on each floor
        for y in (1.3, 4.55):
            P.window(*left, s, 1.2, y, y + 1.55, 2, 2, frame, GLASS, frame)
    for s in (3.0, 9.0):
        for y in (1.3, 4.55):
            P.window(*right, s, 1.1, y, y + 1.5, 2, 2, frame, GLASS, frame)
    for t in (0, W):                                                                          # corner boards and downpipes
        P.box(t - .05, t + .05, -.04, .16, 0, 6.5, "#a89377")
    P.box(W - .5, W - .4, -.12, -.02, 0, 6.5, "#8f9490")
    for t, d in ((4.0, 6.2), (6.9, 6.0), (10.4, 6.0)):
        P.box(t - .5, t + .5, d - .4, d + .4, 8.2, 9.9, "#ddd6c6", "#8c877c")
    # the yard before it: pickets on the towpath and the white wall of the boatyard towards the lock
    pickets(P, -1.0, 10.4, -3.6)
    pickets(P, 11.2, 21.5, -3.6)
    P.solid("prism", [(-1.2, -4.0), (-1.0, -3.6), (-24.0, 9.4), (-24.2, 9.0)], -.4, 1.9, "#e8e3d6", "#d6cfbf")
    return ghost(160, "Piętrowy dom drewniany nad Nettą (przed 1935 – nie istnieje)", centre((530.0, -38.2), f, W, D), f, W, D, dict(
        colors=colors(wall, "#7a7266", trim=frame), bodies=[dict(rect_m=[0, W, 0, D], height_m=6.6, plinth_m=.35, color=wall, pattern="timber")],
        roofs=[dict(rect_m=[0, W, 0, D], kind="hip", ridge="parallel", eave_m=6.6, ridge_m=9.0, overhang_m=.5, color="#7a7266")], blocks=P.blocks, ground_reach_m=36),
        "A two-storey timber house on the towpath, where the steamers moored: horizontal boards, a triple window with a glazed door at each end of both floors, two light balconies, a door in the middle and a low hipped roof. " + NOTE)


def school(ghost):
    """The school of 1928-1931 as first built: four floors to the south, a low hall and a two-storey pavilion to the north."""
    W, D, f = 45.1, 44.4, (.863, -.505)
    E0, white, shade = 15.9, "#f1eee5", "#c9c4b8"
    sills, P = [1.1, 5.2, 9.0, 12.5], Pen()
    st = []

    def win(side, at, low, high, wide=1.35, **more):
        st.append(dict(side=side, kind="window", at_m=at, levels=[0], sill_m=low, height_m=high, width_m=wide, **more))
    for y, h in zip((2.6, 7.0, 11.4), (1.6, 2.2, 3.3)):                                        # the staircase in the blind end
        win("front", 10.6, y, h, 1.3)
    for s in sills:
        for d in (1.5, 3.4, 6.0, 7.9, 10.6, 12.5):
            win("right", d, s, 2.2)
        for d in (17.2, 22.0, 26.4):
            win("right", d, s, 2.2, 1.2)
        for t in (15.4, 17.1, 18.8):
            if s > 2 or t < 18:
                win("front", t, s, 2.2, 1.25, from_m=20)
        for d in (4.0, 8.0, 20.0, 24.0, 28.0, 38.5):
            win("left", d, s, 2.1, 1.3)
        for t in (2.0, 4.6, 7.2, 9.8, 12.8, 15.4, 18.0):
            win("back", t, s, 2.1, 1.3)
    st.append(dict(side="front", kind="door", at_m=18.8, width_m=1.3, height_m=2.6, sill_m=.2, from_m=20, steps=1))
    for t in (22.2, 24.7, 27.2, 29.7, 32.2):                                                   # the hall
        win("front", t, 1.5, 2.7, 1.3, from_m=20)
        win("back", t, 1.5, 2.7, 1.3)
    for t in (36.1, 38.3, 39.4, 40.5, 42.7):                                                   # the pavilion
        win("front", t, 5.2, 1.7, .95 if 37 < t < 42 else 1.25)
    for t, low, h in ((36.2, 1.4, 1.5), (39.6, 1.4, 1.7), (42.7, 1.9, .95)):
        win("front", t, low, h, 1.3)
    for d in (34.6, 40.0):
        win("right", d, 5.2, 1.7, 1.1)
        win("right", d, 1.4, 1.5, 1.1)
    for t in (36.5, 39.6, 42.6):
        win("back", t, 5.2, 1.7, 1.2)
        win("back", t, 1.4, 1.7, 1.2)
    for a, b, d in ((0, 20, 0), (14, 20.3, 32.6)):
        P.box(a, b, d - .12, d, 4.15, 4.35, "#e2ddd0")
    P.box(14, 20.3, 32.54, 32.6, 0, 4.15, shade)
    for t, d, top, tint in ((7.6, 7.1, 20.9, "#e4dfd2"), (7.05, 34.0, 20.3, "#8f8578"), (38.0, 36.0, 12.1, "#d9d3c5"), (41.0, 36.4, 12.1, "#d9d3c5")):      # the negative shows two on the school, two on the pavilion
        P.box(t - .5, t + .5, d - .45, d + .45, top - 3, top - .35, tint)
        P.box(t - .58, t + .58, d - .53, d + .53, top - .35, top, "#4a443c")
    for a, b, y in ((0, 20, 8.35), (0, 20, 7.7)):                                              # the double string course
        P.box(a, b, -.06, .02, y, y + .14, "#e2ddd0")
    for t, d, face in ((11.3, 1.9, "front"), (12.6, 17.6, "right"), (12.6, 25.2, "right"), (19.0, 38.6, "right"), (27.5, 34.6, "front"), (39.4, 30.0, "front")):      # small triangular vents in the sheet
        h = 16.0 + (3.5 * d / 7.15 if d < 5 else 3.5 * (14.1 - t) / 7.05 if t < 14 else 3.5 * (20.3 - t) / 5.9 if t < 20 else (d - 32.6) * 3.6 / 5.9 - 10.8 if t < 30 else (d - 27.8) * 2.9 / 5.55 - 8)
        if face == "front":
            P.box(t - .4, t + .4, d - .05, d + 1.1, h - .1, h + .62, "#8d9091", shape="tent", plan_m=[[t - .4, d], [t + .4, d], [t + .4, d + 1.1], [t - .4, d + 1.1]], ridge_m=[[t, d], [t, d + 1.1]])
            P.solid("panel", [(0, d), (1, d)], 0, 1, "#33302c", line_m=[[0, d], [W, d]], reach_m=[0, .03], outline_m=[[t - .3, h + .02], [t + .3, h + .02], [t, h + .52]])
        else:
            P.box(t - 1.1, t, d - .4, d + .4, h - .1, h + .62, "#8d9091", shape="tent", plan_m=[[t - 1.1, d - .4], [t, d - .4], [t, d + .4], [t - 1.1, d + .4]], ridge_m=[[t, d], [t - 1.1, d]])
            P.solid("panel", [(t, 0), (t, 1)], 0, 1, "#33302c", line_m=[[t, 0], [t, D]], reach_m=[0, .03], outline_m=[[d - .3, h + .02], [d + .3, h + .02], [d, h + .52]])
    body = lambda r, h, **m: dict(rect_m=r, height_m=h, plinth_m=.5, color=white, **m)  # noqa: E731
    roof = lambda r, e, top, along: dict(rect_m=r, kind="hip", ridge=along, eave_m=e, ridge_m=top, overhang_m=.45, color=TIN)  # noqa: E731
    return ghost(161, "Szkoła Powszechna im. J. Piłsudskiego (1928–1931), dziś Urząd Miejski, ul. Młyńska 35", centre((364.8, -40.5), f, W, D), f, W, D, dict(
        colors=colors(white, TIN, trim="#e2ddd0", plinth="#a8a297"),
        bodies=[body([0, 20, 0, 14.3], E0), body([0, 14.1, 14.2, 33], E0), body([0, 20.3, 32.6, D], E0), body([20.2, 34.2, 32.6, D], 5.2), body([34, W, 27.8, D], 8.0)],
        roofs=[roof([0, 20, 0, 14.3], E0, 19.4, "parallel"), roof([0, 14.1, 4, 41], E0, 19.4, "perpendicular"), roof([0, 20.3, 32.6, D], E0, 19.4, "parallel"),
               roof([17, 37, 32.6, D], 5.2, 8.8, "parallel"), roof([34, W, 27.8, D], 8.0, 10.9, "perpendicular")], stacks=st, blocks=P.blocks),
        "The primary school in its first shape: four white floors under hipped roofs of bright sheet, classrooms to the north-east, a blind end with the staircase windows, and to the north a low hall with tall windows and a two-storey pavilion. "
        "Today's town hall has four floors there as well. The two chimneys, the vents in the roof, the stair windows and the double string course were read off the negative again (round 70); the aerial photographs of October 1944 show the same plan. The south wing follows today's measured plan and eaves (15.9 m). " + NOTE)


def steamer(ghost):
    """The white excursion boat that both photographs show at the bank."""
    L, B, f = 18.5, 4.2, (.962, .272)
    P, white, dark = Pen(), "#f2efe6", "#3d444a"
    P.solid("prism", [(0, 1.2), (1.2, 0), (15.0, 0), (L, B / 2), (15.0, B), (1.2, B), (0, B - 1.2)], -.2, .95, white, "#b9a98c")
    P.solid("prism", [(-.05, 1.15), (1.2, -.06), (15.0, -.06), (L + .1, B / 2), (15.0, B + .06), (1.2, B + .06), (-.05, B - 1.15)], .78, .9, "#6b5b4a")
    P.box(5.6, 14.6, .5, B - .5, .95, 2.45, white, "#d9d4c5")
    P.box(1.2, 5.6, .3, B - .3, 2.4, 2.5, "#e4dfd0")                                          # the awning over the stern
    for t in (1.4, 3.4, 5.4):
        for d in (.4, B - .45):
            P.box(t, t + .06, d, d + .06, .95, 2.4, "#8c877c")
    for t in (6.4, 8.4, *(10.6 + .85 * k for k in range(5))):
        P.box(t - .22, t + .22, .46, .5, 1.45, 2.0, dark)
        P.box(t - .22, t + .22, B - .5, B - .46, 1.45, 2.0, dark)
    P.box(8.8, 10.7, 1.2, B - 1.2, 2.45, 3.4, white, "#d9d4c5")                               # the wheelhouse
    P.box(8.9, 10.6, 1.16, 1.2, 2.8, 3.2, dark)
    P.box(10.7, 10.74, 1.3, B - 1.3, 2.8, 3.2, dark)
    P.box(7.6, 8.0, B / 2 - .2, B / 2 + .2, 2.45, 4.7, "#4a4541", shape="column")
    P.box(7.57, 8.03, B / 2 - .23, B / 2 + .23, 4.1, 4.35, "#e8e3d6", shape="column")
    P.box(13.6, 13.68, B / 2 - .04, B / 2 + .04, 2.45, 5.2, "#a3947b")
    P.box(.2, .26, B / 2 - .03, B / 2 + .03, .95, 3.0, "#a3947b")
    for k in range(9):
        P.box(5.8 + 1.05 * k, 5.83 + 1.05 * k, .5, .54, 2.45, 3.05, "#8c877c")
    P.box(5.8, 14.4, .5, .54, 3.0, 3.05, "#8c877c")
    return ghost(162, "Statek wycieczkowy przy brzegu Netty (1935)", lonlat(549.5, -25.7), f, L, B, dict(base_m=-.6,
        colors=colors(white, "#d9d4c5", trim=white), bodies=[dict(rect_m=[5.7, 14.5, .6, B - .6], height_m=2.3, color=white)], blocks=P.blocks, stacks=[]),
        "A white excursion boat with a saloon, a wheelhouse, a funnel and an awning over the stern, moored before the timber house on both views. " + NOTE)


def terraced(ghost):
    """The flat-topped white building at 3 Maja 37 with two roof terraces; the tall hipped roof of today is not there yet."""
    W, D, f = 14.3, 26.0, (.817, -.577)
    white, shade, dark, P = "#f1eee5", "#e0dbce", "#4d5a62", Pen()
    st = [dict(side="front", kind="window", at_m=t, levels=[0], sill_m=y, height_m=2.1, width_m=1.35) for t in (6.0, 8.1) for y in (1.85, 5.9)]
    st += [dict(side="front", kind="window", at_m=11.5, levels=[0], sill_m=1.85, height_m=2.1, width_m=1.35)]
    st += [dict(side="right", kind="window", at_m=d, levels=[0], sill_m=5.3, height_m=2.6, width_m=w) for d, w in ((3.4, 1.5), (6.5, 1.5), (10.6, .7), (12.0, 1.2), (13.4, .7))]
    st += [dict(side=s, kind="window", at_m=d, levels=[0], sill_m=y, height_m=2.0, width_m=1.3) for s in ("left",) for d in (3, 8, 13, 18, 23) for y in (1.85, 5.9)]
    st += [dict(side="back", kind="window", at_m=t, levels=[0], sill_m=y, height_m=2.0, width_m=1.3) for t in (3, 7.2, 11.4) for y in (1.85, 5.9)]
    for a, b, c, d in ((-.2, W + .2, -.2, 0), (-.2, W + .2, D, D + .2), (-.2, 0, 0, D), (W, W + .2, 0, D)):
        P.box(a, b, c, d, 9.0, 9.25, shade)                                                    # the cornice, and the parapet that hides the roof
    for r in ((W - .25, W, 0, D), (0, .25, 0, D), (0, W, D - .25, D), (0, W, 0, .25)):
        P.box(*r, 9.2, 10.9, white)
    brick = "#9c8674"                                                                          # this side is far darker than the plastered side of the school, which faces the same way
    P.box(W, W + .05, 0, D, .5, 10.7, brick)
    for a, b in ((0, 14.6), (16.2, 30.0)):
        P.box(W + 3.2, W + 3.24, a + (3.2 if a else 4.0), b, .5, 3.9, brick)
    for d in (7.6, 15.6, 23.6):
        P.box(W - .3, W + .12, d, d + .4, 9.2, 11.1, white)
    P.box(W - 6, W - 1.5, 12.5, 19.0, 9.2, 12.0, white, "#cfcabd")                             # the way out onto the roof
    for a, b in ((0, 14.6), (16.2, 30.0)):                                                    # two rooms on the ground floor with terraces over them
        for r in ((W + 2.95, W + 3.2, a, b), (W, W + 3.2, a, a + .25), (W, W + 3.2, b - .25, b)):
            P.box(*r, 4.4, 5.4, white)
        for k in range(int((b - a) / 3.4)):
            t = a + 1.6 + 3.4 * k
            P.box(W + 3.2, W + 3.3, t, t + 1.2, 1.6, 3.5, dark)
    body = lambda r, h: dict(rect_m=r, height_m=h, plinth_m=.5, color=white)  # noqa: E731
    return ghost(174, "Biały dom z tarasami, ul. 3 Maja 37 (około 1935)", centre((307.7, -90.1), f, W, D), f, W, D, dict(
        colors=colors(white, "#8b867b", trim=shade, plinth="#a8a297"),
        bodies=[body([0, W, 0, D], 9.2), body([W - .1, W + 3.2, 0, 14.6], 4.4), body([W - .1, W + 3.2, 16.2, 30.0], 4.4)],
        roofs=[dict(rect_m=[1.0, W - 1.0, 1.5, 12.0], kind="hip", ridge="parallel", eave_m=9.2, ridge_m=12.7, overhang_m=.05, color="#7d786d")], stacks=st, blocks=P.blocks),
        "Two storeys behind a high parapet, white to the river, with a low hipped roof in the middle and two terraces over the rooms of the ground floor. It stands on the plot of today's long building with the tall red roof, "
        "which neither view shows. The side wall is dark between white pilasters, as if the brick still waited for its plaster; perhaps the house was not finished, and today's building may have grown out of it. Neither is certain. " + NOTE)


# What stands, grows or is paved here today and is on neither view. Sienkiewicza 26 is not either, but its roof lies on both photographs of October 1944 (dach1944.py).
ABSENT = {"245895265", "245892651", "245892652", "245892653", "440237341", "1106006144", "1067357627", "1067357561", "1067357562", "1067357573", *(str(1067357579 + k) for k in range(6))}
# Crowns that stand in clear sky on the photographs of 1935 from the bank (zagadka20), metres from O: not there then.
SKY = [[-41.4, 223.7], [-54.4, -25.6], [-43.7, -31.1], [-37.6, -9.4], [-38.5, -45.5], [-33.0, -17.7], [-30.4, -24.9], [-29.0, -34.0], [-26.5, -44.1], [-18.5, -44.6], [-17.3, -58.6], [1.5, 277.3], [-3.0, -53.5], [1.3, -64.7], [6.8, -57.0], [40.3, 381.1], [46.3, 397.7], [47.7, 388.7], [51.1, 395.5], [30.1, -32.2], [55.9, 392.2], [64.1, 394.7], [42.1, -15.0], [46.8, -19.2], [69.8, 389.4], [60.1, 4.0], [65.7, 13.7], [85.3, 149.6], [147.1, 184.1], [155.8, 177.6], [159.6, 174.4], [165.2, 274.1], [179.6, 247.3], [188.3, 258.8], [189.3, 276.7], [194.2, 273.5], [196.5, 279.4], [200.7, 249.0], [203.5, 297.9], [206.5, 244.8], [210.8, 285.5], [215.8, -33.7], [232.9, 38.3], [252.1, 96.2], [258.0, 94.9], [270.4, 101.2], [259.5, -163.1], [274.2, 98.0], [280.9, 181.6], [279.0, 94.7], [283.3, 118.5], [296.7, 71.7], [304.1, 79.3], [330.5, 210.8], [317.9, -102.5], [322.2, -96.7], [325.6, -35.9], [325.9, -65.9], [330.3, -40.2], [343.9, 111.0], [337.0, -46.6], [345.2, -59.0], [364.7, 196.9], [353.6, -105.5], [367.8, 128.7], [356.3, -94.6], [357.4, -74.7], [357.7, -86.7], [361.3, -110.9], [367.6, -107.2], [394.5, 159.1], [382.9, -101.1], [398.2, -78.0], [400.9, -82.1], [411.8, 111.2], [430.1, -95.8], [469.9, 132.9], [472.4, 141.8], [461.9, -117.6], [490.0, -97.1], [499.1, -76.7], [511.6, 108.6], [502.3, -90.9], [511.2, -93.4], [516.6, -102.7], [520.9, -97.9], [531.7, -83.6], [534.1, -93.7], [548.5, -104.5], [549.7, -82.6], [551.1, -93.6], [561.9, -79.2], [561.6, -102.2], [567.4, -105.6], [569.1, -147.6], [574.9, -150.9], [576.5, -140.0], [579.8, -117.2], [580.2, -126.2], [590.9, -113.8], [602.9, -132.5], [433.6, -84.2], [445.6, -86.5], [440.4, -83.5], [436.2, -80.8]]
PATHS = {"1067357626", "1067396878", "1067357587", "1067357619", "1067357621", "1067357600", "1067357601", "1067357602"}
UNPAVED = {"245892649", "623116501", "244865332"}
CLEAR = [((372, -75), (565, -75), (565, 78), (372, 50)), ((590, -45), (730, -20), (730, 10), (590, 75))]        # the bank with its gardens, and the line of sight from the lock


# Moves read off the two photographs of 1935 by Henryk Poddebski, triangulated on the spires and the school (zagadka20, about 1.5 px):
# the store, and the cottages of the bank, stood nearer the landing than first placed. N20 (169) and N19 (170) stay: one would cross today's bank.
SHIFT = {163: (6.5, 2.0), 165: (21.9, -3.0), 166: (27.5, -4.8), 167: (39.0, -4.9), 168: (9.3, 3.5), 171: (3.0, 3.4)}


def houses(ghost):
    north, south = (.976, -.218), (.97, .243)
    def H(number, name, corner, facing, w, d, eave, ridge, seen, **k):  # noqa: E306
        dx, dy = SHIFT.get(number, (0, 0))
        g = house(ghost, number, name, (corner[0] + dx, corner[1] + dy), facing, w, d, eave, ridge, seen, **k)
        g["entry"]["evidence"] = seen + " " + NOTE + " No measurements survive: the plan, the heights and the colours are estimated."
        return g
    porch = lambda t, e: [dict(rect_m=[t - 1.0, t + 1.0, -1.4, 0], from_m=0, to_m=2.2, color="#efece2", top="#efece2"), dict(  # noqa: E731
        rect_m=[t - 1.25, t + 1.25, -1.6, 1.2], from_m=2.2, to_m=3.6, shape="tent", plan_m=[[t - 1.25, -1.6], [t + 1.25, -1.6], [t + 1.25, 1.2], [t - 1.25, 1.2]], ridge_m=[[t, -1.6], [t, 1.2]], color="#f4f1e8", top=SHINGLE),
        dict(rect_m=[t - .45, t + .45, -1.45, -1.4], from_m=.15, to_m=2.05, color="#4a3a2c", top="#4a3a2c")]
    lean = [dict(rect_m=[1.0, 4.6, -2.6, 0], from_m=1.2, to_m=2.2, shape="loft", axis="d", ends_m=[[1.0, 4.6, 1.2, 1.3], [1.0, 4.6, 2.1, 2.2]], caps=[True, True], color=PLANK, top="#a39a88")] + [
        dict(rect_m=[t, t + .1, -2.5, -2.4], from_m=-.3, to_m=1.25, color=PLANK, top=PLANK) for t in (1.1, 2.8, 4.4)]
    out = [tenement(ghost), school(ghost), steamer(ghost), terraced(ghost),
           H(163, "Składy przystani, nad Nettą", (503.0, -55.5), (.75, .66), 14.5, 8.0, 3.0, 6.3, "A long store of the boatyard beside the timber house, dark boards under a ribbed tiled roof.", wall="#85755f", roof="#a08d78", door=10.5),
           H(164, "Biały dom z gankiem za przystanią", (425.0, -35.0), (.95, -.31), 10.6, 8.0, 2.9, 6.9, "A white cottage under a steep dark roof, with a gabled porch on its front.", wall="#f0ede3", roof="#55504a", pattern=None, gable="#6b604f", front=(1.9, 8.2), right=(2.4, 5.4), blocks=porch(4.7, 2.9), chimneys=((6.9, 4.0),)),
           H(165, "Biały dom pod gontem, nad Nettą", (482.0, -14.5), north, 13.6, 8.5, 2.8, 6.6, "A white cottage with a small gabled porch and a ladder on its shingled roof.", wall="#efece2", roof="#665e53", pattern=None, gable=WOOD, front=(1.9, 3.6, 8.6, 11.4), left=(3.0,), blocks=porch(5.7, 2.8), chimneys=((8.0, 4.4),)),
           H(166, "Szary dom z przybudówką, nad Nettą", (498.5, -6.3), north, 8.6, 6.6, 2.5, 5.4, "A small grey house with a low lean-to towards the river.", wall="#c9c0ac", roof="#857a6a", pattern=None, gable=WOOD, front=(2.0, 6.6), blocks=lean, door=5.0),
           H(167, "Dom z kominem pod gontem, nad Nettą", (473.5, 1.4), (.93, -.37), 13.5, 8.8, 2.9, 6.8, "A larger house behind the orchard, steep shingles and a gable of upright boards.", wall="#dcd5c4", roof="#7d7262", pattern=None, gable="#6b5b47", front=(2.2, 4.6, 9.2, 11.6), right=(3.0, 6.0), door=7.0, chimneys=((8.6, 4.4),)),
           H(168, "Stodoła nad Nettą", (494.2, 8.0), (.93, -.37), 7.4, 7.2, 2.6, 5.3, "A small barn of boards with mossy shingles.", wall="#7d6c57", roof="#8a7f6c", door=3.6),
           H(169, "Dom pod jasną blachą, nad Nettą", (512.0, 16.6), south, 9.6, 6.6, 2.4, 5.1, "A white cottage under bright sheet metal, with a lean-to of boards on the towpath.", wall="#efece2", roof="#d9d8d2", pattern=None, gable=WOOD, front=(1.6, 5.6, 8.4), left=(2.2,), blocks=lean, chimneys=((4.8, 3.3),)),
           H(170, "Ostatni dom przed łąką, nad Nettą", (508.0, 27.4), (.998, .06), 6.8, 6.8, 2.2, 5.6, "The last cottage before the meadow, log walls under big old shingles.", wall="#a3927a", roof="#7a6d5c", front=(1.8, 5.0), right=(3.4,), chimneys=((3.2, 3.3),)),
           H(171, "Szopa w ogrodzie, nad Nettą", (492.0, -21.3), (.995, .1), 4.6, 4.8, 2.2, 4.3, "A garden shed with its gable to the river.", wall="#7d6c57", roof="#8a7f6c", along="perpendicular", door=2.3),
           H(172, "Szopa za szkołą", (373.0, 33.5), (.75, .66), 8.0, 5.2, 2.6, 3.6, "A board shed on the yard north of the school.", wall="#8f8069", roof="#7a7266", door=5.4),
           H(173, "Dom przy łące, ul. Hoża", (349.5, 48.6), (.95, -.31), 13.0, 8.2, 3.0, 6.9, "A cottage with pale walls and a dark steep roof between the school and the church, a picket fence before it.", wall="#d9d2c1", roof="#5f574c", pattern=None, gable="#6b5b47", front=(1.8, 4.2, 9.4, 11.6), right=(2.6, 5.6), door=6.8, chimneys=((6.2, 4.1),))]
    return out
