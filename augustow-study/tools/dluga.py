"""Lost houses of Długa, today 3 Maja: one beside Dom Turka off a later photograph, and three read off a postcard of about 1914 that looks along the street towards the basilica.

The camera was fitted to the two towers (their axes measured on the GUGiK surface model), to the lines of the street and to the verticals; each house then follows from rays through its corners.
Moving the towers by half a metre moves the houses by about 3 m along the street. `s` runs along the street away from the church, `r` across it towards the odd numbers."""
import math

from rajgrodzka import Pen
from z_wiezy import GLASS, KX, KY, O, balcony, colors, steps

ALONG, ACROSS = (.834862, -.550459), (.550459, .834862)
CARD = "a postcard of about 1914 along Długa towards the basilica"
FITTED = " Place, height and openings come from a camera fitted to the towers and the street, within about 3 m; what the card does not show (the rear, the depth, the colours) is estimated."


def at(s, r):
    return O[0] + (ALONG[0] * s + ACROSS[0] * r) / KX, O[1] + (84 + ALONG[1] * s + ACROSS[1] * r) / KY


def arch(P, mid, half, low, spring, color, out, rise=None, n=10):
    """A round-headed plate on the front."""
    rise = half if rise is None else rise
    top = [[mid + half * math.cos(math.pi * k / n), spring + rise * math.sin(math.pi * k / n)] for k in range(n + 1)]
    plate(P, [[mid - half, low], [mid + half, low], *top], color, out)


def plate(P, outline, color, out, back=0.0):
    xs, ys = [p[0] for p in outline], [p[1] for p in outline]
    P.box(min(xs), max(xs), -out, -back + .02, min(ys), max(ys), color, shape="panel", line_m=[[0, 0], [30, 0]], outline_m=[[round(a, 3), round(b, 3)] for a, b in outline], reach_m=[back, out])


def curved(ghost):
    """The house of two floors with a curved gable over each gateway."""
    w, d, e, wall, trim, dark, iron = 21.4, 11.5, 9.9, "#dccba9", "#efe5cd", "#5b524b", "#34302d"
    P, a, b = Pen(), (0, 0), (21.4, 0)
    for t in (5.9, 8.15, 10.4, 12.65, 14.9):
        for low, high in ((1.75, 4.05), (5.95, 8.35)):
            arch(P, t, .72, low - .1, high - .15, trim, .07, .35)
            P.window(a, b, t, 1.0, low, high, 2, 1, "#e9dfc8", GLASS, trim)
            P.on(a, b, t - .5, t + .5, high - .78, high - .7, "#e9dfc8", .12)
        P.on(a, b, t - .62, t + .62, 5.12, 5.8, trim, .05)
        P.on(a, b, t - .45, t + .45, 5.25, 5.68, wall, .07)
    for s in (2.4, 19.0):                                                                  # the two gateway bays
        for x in (s - 2.15, s + 2.15):
            P.on(a, b, x - .22, x + .22, .5, 9.4, trim, .12)
        arch(P, s, 1.5, .1, 2.45, trim, .1)
        arch(P, s, 1.25, .1, 2.45, "#6a5140", .14)
        for x in (s - .45, s + .45):
            P.on(a, b, x - .05, x + .05, .1, 3.5, "#4b3a2f", .17)
        P.on(a, b, s - 1.2, s + 1.2, 2.4, 2.52, "#4b3a2f", .18)
        arch(P, s, .6, 5.75, 8.0, trim, .07)
        arch(P, s, .46, 5.9, 7.95, GLASS, .1)
        P.on(a, b, s - .46, s + .46, 7.2, 7.28, "#e9dfc8", .13)
        for x in (s - .98, s + .98):
            P.window(a, b, x, .36, 5.9, 7.9, 1, 2, "#e9dfc8", GLASS, trim)
        # the gable: two piers, shoulders, a round cap, the tablet
        for x in (s - 1.85, s + 1.85):
            P.box(x - .3, x + .3, -.22, .45, e, 11.6, trim)
            P.box(x - .4, x + .4, -.32, .55, 11.6, 11.78, trim)
            P.box(x - .24, x + .24, -.16, .38, 11.78, 12.05, trim)
        curve = [[s - 1.6, e], [s + 1.6, e], [s + 1.5, 10.9], [s + 1.15, 11.5], [s + .85, 12.2], [s + .72, 12.85], [s + .5, 13.25], [s, 13.45], [s - .5, 13.25], [s - .72, 12.85], [s - .85, 12.2], [s - 1.15, 11.5], [s - 1.5, 10.9]]
        plate(P, curve, wall, .08, -.35)
        plate(P, [[s + (x - s) * .34, 12.75 + (y - e) * .2] for x, y in curve], trim, .16, -.4)
        arch(P, s, .95, e + .1, 10.75, trim, .13)
        arch(P, s, .75, e + .2, 10.7, "#cdbb96", .16)
        for x in (s - .3, s, s + .3):
            P.on(a, b, x - .05, x + .05, 11.75, 12.45, "#a99873", .12)
    for low, high, out in ((4.85, 5.02, .16), (8.95, 9.05, .08), (9.5, 9.7, .28), (9.7, 9.9, .45)):
        P.on(a, b, 0, w, low, high, trim, out)
    for k in range(int(w / .46)):                                                          # the close row of blocks under the cornice
        P.on(a, b, .1 + .46 * k, .34 + .46 * k, 9.2, 9.5, trim, .24)
    P.on(a, b, 0, w, .05, .55, "#a59a86", .08)
    P.blocks += balcony(10.4, 2.6, 5.6, 1.1)
    for t in (7.85, 10.4, 12.95):
        P.box(t - .14, t + .14, -1.14, -.9, 5.6, 6.75, trim)
    for t in (8.6, 12.2):
        P.box(t - .12, t + .12, -.85, 0, 5.0, 5.5, trim)
    peak, near = 14.9, ((w, 0), (w, d))                                                      # a steep roof along the street between masonry gables (two cards of 1915)
    for line in (near, ((0, d), (0, 0))):
        end = lambda outline, color, out, back=0.0, line=line: P.box(min(line[0][0], line[0][0]), max(line[0][0], line[0][0]) + .01, 0, d, min(y for _, y in outline), max(y for _, y in outline), color, shape="panel",  # noqa: E731
                                                                     line_m=[list(line[0]), list(line[1])], outline_m=[[round(x, 3), round(y, 3)] for x, y in outline], reach_m=[back, out])
        end([(0, e - .05), (d, e - .05), (d / 2, peak + .2)], wall, .05, -.3)
        end([(-.1, e - .3), (d + .1, e - .3), (d + .1, e), (-.1, e)], trim, .12)
        # round-headed windows with a small one above them: towards the basilica two wide ones between two narrow ones (the far one of these is taken to match), at the other end three alike
        for m, half in ((1.7, .58), (-1.7, .58), (3.35, .26), (-3.35, .26)) if line is near else ((0, .4), (1.65, .4), (-1.65, .4)):
            m, tall = m + d / 2, .9 if half > .3 else .6
            ring = lambda r, low, up: [(m - r, low), (m + r, low), *((m + r * math.cos(math.pi * k / 8), low + up + r * .8 * math.sin(math.pi * k / 8)) for k in range(9))]  # noqa: E731, B023
            end(ring(half + (.17 if half > .3 else .1), 10.5, tall + .1), trim, .09)
            end(ring(half, 10.6, tall), GLASS, .12)
        end([(d / 2 - .45, 13.1), (d / 2 + .45, 13.1), (d / 2 + .4, 13.5), (d / 2, 13.75), (d / 2 - .4, 13.5)], GLASS, .1)
    P.solid("tent", [(.02, -.5), (w - .02, -.5), (w - .02, d + .4), (.02, d + .4)], e, peak, dark, dark, ridge_m=[[.02, d / 2], [w - .02, d / 2]])
    for t, a in ((w - 1.3, 2.2), (w - 1.3, 4.4), (1.3, 3.2)):
        P.box(t - .45, t + .45, a - .35, a + .35, e + 1.0, e + 5.0 * (a + .35) / (d / 2) + 1.1, "#cbb58f", "#5a4a42")
    # the front garden: iron bars between masonry posts on a low wall
    f = -3.6
    P.box(0, w, f - .15, f + .15, -.3, .45, "#b9ad98")
    for y in (.62, 1.3):
        P.box(0, w, f - .02, f + .02, y, y + .05, iron)
    for k in range(int(w / .2)):
        P.box(.2 * k, .2 * k + .025, f - .012, f + .012, .45, 1.45, iron)
    for k in range(10):
        t = .2 + (w - .4) * k / 9
        P.box(t - .2, t + .2, f - .2, f + .2, -.3, 1.55, "#d3c8b2")
        P.solid("tent", [(t - .27, f - .27), (t + .27, f - .27), (t + .27, f + .27), (t - .27, f + .27)], 1.55, 1.82, "#e0d7c3", "#e0d7c3", ridge_m=[[t, f]])
    return ghost(289, "Dawny sąd, ul. Długa, w miejscu kina Iskra (nie istnieje)", at(335.3 - w / 2, -11.4 - d / 2), ACROSS, w, d,
                 dict(colors=colors(wall, dark, plinth="#a59a86"), bodies=[dict(rect_m=[0, w, 0, d], height_m=e, plinth_m=.5, color=wall)], roofs=[], stacks=[], blocks=P.blocks),
                 f"Seen, not copied, on {CARD}: two floors, five windows, an iron balcony, arched gateways and a curved gable with a tablet, behind a garden fence with masonry posts. "
                 "It stood where the Iskra cinema was built later. The card cuts off its near end; two gables show on other postcards of 1907-1915 (fotopolska.eu and jzi.org.pl, looked at, not copied); two cards of 1915 give the steep roof between masonry gables, its attic windows and the chimneys by the north-western end, two more (looked at for round 70) give the narrow window beside the wide ones in that gable and three equal round-headed windows in the other. "
                 "That it was the court is local knowledge, told to this project." + FITTED)


def attic_house(ghost):
    """The low white house with a pediment and a balcony."""
    w, d, e, wall, trim, dark = 12.7, 11.0, 4.6, "#f2ecdf", "#fbf7ec", "#5d534b"
    P, a, b, left = Pen(), (0, 0), (12.7, 0), ((0, 11.0), (0, 0))
    t0, t1, top, peak = 2.3, 7.9, 6.15, 8.2
    P.box(t0, t1, -.06, 5.5, e - .1, top, wall)
    mid = (t0 + t1) / 2
    P.solid("tent", [(t0 - .35, -.4), (t1 + .35, -.4), (t1 + .35, 5.6), (t0 - .35, 5.6)], top, peak, dark, dark, ridge_m=[[mid, -.4], [mid, 5.6]])
    plate(P, [[t0 - .2, top], [t1 + .2, top], [mid, peak - .12]], wall, .42, .05)
    plate(P, [[t0 + .5, top + .22], [t1 - .5, top + .22], [mid, peak - .45]], trim, .45, .05)
    P.on(a, b, t0 - .2, t1 + .2, top - .16, top + .04, trim, .46)
    for t in (t0 + .15, t1 - .15):
        P.on(a, b, t - .15, t + .15, .4, top - .1, trim, .1)
    for t in (3.6, 5.1, 6.6):
        P.window(a, b, t + .4, .85, 1.05, 2.95, 2, 2, "#efe8d8", GLASS, trim)
        P.window(a, b, t, .8, 3.8 if t == 5.1 else 4.55, 5.75, 2, 2, "#efe8d8", GLASS, trim)
    P.window(a, b, 10.3, .9, 1.05, 2.95, 2, 2, "#efe8d8", GLASS, trim)
    P.on(a, b, 9.0, 9.75, 1.0, 3.0, "#d9cfba", .08)                                            # its open shutter
    P.on(a, b, 1.1, 2.1, .35, 2.7, "#6a5140", .08)
    P.blocks += steps(1.6, .35, .8)
    P.on(a, b, 0, w, 3.35, 3.5, trim, .1)
    for t in (.8, 1.7, 8.9, 9.9, 11.1, 12.1):
        P.on(a, b, t - .22, t + .22, 3.8, 4.2, "#d8d0c0", .03)
    P.on(a, b, 0, w, e - .2, e, trim, .2)
    P.blocks += balcony(5.1, 2.3, 3.75, .9)
    P.on(*left, 0, d, e - .25, e + .12, wall, .12)
    for s, high in ((3.0, 5.3),):                                                             # the small diamond in the blind gable wall
        long = d - s
        P.box(-.07, 0, s - .32, s + .32, high - .34, high + .34, "#3f3833", shape="panel", line_m=[[0, d], [0, 0]], outline_m=[[long - .3, high], [long, high - .32], [long + .3, high], [long, high + .32]], reach_m=[0, .07])
    P.box(4.2, 5.0, 4.8, 5.5, 6.8, 8.9, "#7a5a4c", "#5a4a42")
    return ghost(290, "Biały dom z facjatą i balkonem, ul. Długa, w miejscu 3 Maja 36 (nie istnieje)", at(308.3 - w / 2, -9.2 - d / 2), ACROSS, w, d,
                 dict(colors=colors(wall, dark, plinth="#c4baa8"), bodies=[dict(rect_m=[0, w, 0, d], height_m=e, plinth_m=.4, color=wall)],
                      roofs=[dict(rect_m=[0, w, 0, d], kind="gable", ridge="parallel", eave_m=e, ridge_m=7.9, overhang_m=.35, verge_m=.08, color=dark, gable=wall)], stacks=[], blocks=P.blocks),
                 f"Seen, not copied, on {CARD}: one floor under a steep dark roof, a blind gable wall with a diamond, three windows below and above under a pediment, a balcony. "
                 "It stood about where 3 Maja 36 is now, at the corner of today's Hoża. Another card of 1915, looking the other way from a place that fits this model within two metres, gives the order of the front: a door, three windows under the attic, one more window with a shutter." + FITTED)


def hipped(ghost):
    """The house of two floors, its roof hipped towards the camera of 1914 and ending in a blind gable at the other side."""
    w, d, e, wall, trim, dark = 8.8, 10.8, 6.7, "#cdbd9c", "#f1ead9", "#574e47"
    P, a, b = Pen(), (0, 0), (8.8, 0)
    left, right = ((0, d), (0, 0)), ((w, 0), (w, d))
    for p, q, long in ((a, b, w), (*left, d), (*right, d)):
        for s in (0, long - .55):
            P.on(p, q, s, s + .55, .3, e - .3, trim, .06)
        P.on(p, q, 0, long, 3.35, 3.5, trim, .09)
        P.on(p, q, 0, long, 4.2, 4.28, trim, .07)
        P.on(p, q, 0, long, e - .35, e, trim, .18)
    for p, q, places in ((a, b, (1.5, 3.3, 5.3, 7.2)), (*left, (d - 8.0, d - 4.9, d - 2.1))):
        for s in places:
            P.window(p, q, s, .95, 4.45, 6.0, 2, 2, "#f1ead9", GLASS, trim)
            P.window(p, q, s, .95, 1.3, 2.9, 2, 2, "#f1ead9", GLASS, trim)
    P.blocks += balcony(4.3, 2.2, 3.45, 1.0)
    P.on(a, b, 3.8, 4.8, 3.5, 5.9, "#6a5140", .1)
    top, m = e + 3.5, d / 2                                                                    # the north-western end is a blind gable with two small diamonds
    P.solid("tent", [(-.45, -.45), (w + .12, -.45), (w + .12, d + .45), (-.45, d + .45)], e, top, dark, dark, ridge_m=[[3.6, m], [w + .12, m]])
    P.box(w - .1, w + .14, 0, d, e, top - .1, wall, shape="panel", line_m=[[w, 0], [w, d]], outline_m=[[0, e], [d, e], [m, top - .12]], reach_m=[-.1, .14])
    for s, high in ((m, e + 2.3), (m - 2.6, e + .5)):
        P.box(w, w + .2, s - .3, s + .3, high - .32, high + .32, "#3f3833", shape="panel", line_m=[[w, 0], [w, d]], outline_m=[[s - .28, high], [s, high - .3], [s + .28, high], [s, high + .3]], reach_m=[0, .2])
    P.box(3.0, 3.9, 5.0, 5.7, 8.4, top + 1.3, "#7a5a4c", "#5a4a42")
    P.box(-18.5, 0, -.06, .06, -.3, 1.6, "#6e6052", pattern="timber_upright")                # the paling before the garden between the two houses
    return ghost(291, "Piętrowy dom ze ślepym szczytem, ul. Długa, w miejscu 3 Maja 34 (nie istnieje)", at(277 - w / 2, -7.9 - d / 2), ACROSS, w, d,
                 dict(colors=colors(wall, dark, plinth="#a99c86"), bodies=[dict(rect_m=[0, w, 0, d], height_m=e, plinth_m=.4, color=wall)], roofs=[], stacks=[], blocks=P.blocks),
                 f"Seen, not copied, on {CARD}: two floors with pale corner strips and window frames, a hipped roof with one stout chimney, an iron balcony to the street and a dark paling before the garden. It stood about where 3 Maja 32 and 34 are now. "
                 "A card of 1915 looking the other way (jzi.org.pl, looked at, not copied) shows its other end, a blind gable with two small diamonds and the same chimney; the roof is therefore drawn hipped at one end only, and the camera fitted to that card puts the gable within two metres of its place." + FITTED)


STREET = "a photograph from between the wars along 3 Maja from the side of the basilica"


def halicki(p):
    """3 Maja 12 with the urns on the attic at its far end and without today's shop boards between the floors."""
    side = dict(p["facades"]["left"])
    side["parapets"] = [dict(side["parapets"][0], height_m=1.3, urns=True)]
    boards = lambda b: b.get("color") == "#08754d" or (b.get("color") == "#e9ece8" and b["from_m"] == 4.12)
    return dict(p, facades=dict(p["facades"], left=side), blocks=[b for b in p["blocks"] if not boards(b)])


HALICKI = f"The urns on the attic towards 3 Maja follow {STREET}, seen and not copied, and the shop boards of today are left off; the rest is today's house: "


def low_house(ghost):
    """The low white house between 3 Maja 12 and Dom Turka."""
    w, d, e, wall, trim, dark = 14.9, 10.0, 5.5, "#f0e9da", "#fbf7ec", "#5d534b"
    P, a, b = Pen(), (0, 0), (14.9, 0)
    for t in (1.5, 3.6, 5.7, 9.2, 11.3, 13.4):
        P.window(a, b, t, 1.0, 1.15, 3.1, 2, 3, "#efe8d8", GLASS, trim)
    for k in range(7):
        P.on(a, b, 1.1 + 2.1 * k, 1.4 + 2.1 * k, 4.5, 4.95, "#4a443e", .04)
    P.on(a, b, 6.9, 8.0, .35, 2.9, "#6a5140", .08)
    P.blocks += steps(7.45, .35, .8)
    P.on(a, b, 0, w, 3.8, 3.95, trim, .1)
    P.on(a, b, 0, w, e - .22, e, trim, .22)
    P.box(8.6, 9.4, 4.6, 5.3, 7.9, 9.6, "#7a5a4c", "#5a4a42")
    return ghost(292, "Niski biały dom, ul. Długa, w miejscu 3 Maja 14 (nie istnieje)", at(142.95 - w / 2, -8.6 - d / 2), ACROSS, w, d,
                 dict(colors=colors(wall, dark, plinth="#c4baa8"), bodies=[dict(rect_m=[0, w, 0, d], height_m=e, plinth_m=.4, color=wall)],
                      roofs=[dict(rect_m=[0, w, 0, d], kind="gable", ridge="parallel", eave_m=e, ridge_m=8.5, overhang_m=.3, verge_m=.02, color=dark, gable=wall)], stacks=[], blocks=P.blocks),
                 f"Seen, not copied, on {STREET}: one floor, white, with small square vents under the eaves, between no. 12 and the bare gable of Dom Turka, which both still stand and gave the place and the scale. "
                 "Trees hide its ground floor: windows, door, roof and depth are estimated.")


def houses(ghost):
    return [curved(ghost), attic_house(ghost), hipped(ghost), low_house(ghost)]


def number18(today):
    """3 Maja 18 as a card of 1915 shows it: white, its side wall to the south-east blind but for a small diamond."""
    wall, roof = "#ece6d8", "#57514a"
    p = dict(today, colors=dict(today["colors"], wall=wall, side=wall, gable=wall, trim="#dcd4c2", roof=roof), chimneys=today["chimneys"])
    p["facades"] = dict(today["facades"], left=dict(color=wall, openings=[]), right=dict(today["facades"]["right"], color=wall))
    deep = 10.9
    p["blocks"] = [*today.get("blocks", []), dict(rect_m=[-.06, 0, 5.65, 6.35], from_m=5.05, to_m=5.75, color="#3f3833", top="#3f3833", shape="panel", line_m=[[0, deep], [0, 0]],
                                                  outline_m=[[deep - 6.3, 5.4], [deep - 6.0, 5.08], [deep - 5.7, 5.4], [deep - 6.0, 5.72]], reach_m=[0, .06])]
    return p


def number31(today):
    """3 Maja 31 as a card of 1915 shows it: its end wall to the north-west blind but for a small diamond."""
    wall, deep = today["colors"]["side"], 14.4
    p = dict(today, facades=dict(today.get("facades") or {}, left=dict(color=wall, openings=[])))
    p["blocks"] = [*today.get("blocks", []), dict(rect_m=[-.06, 0, 5.85, 6.55], from_m=4.85, to_m=5.55, color="#3f3833", top="#3f3833", shape="panel", line_m=[[0, deep], [0, 0]],
                                                  outline_m=[[deep - 6.5, 5.2], [deep - 6.2, 4.88], [deep - 5.9, 5.2], [deep - 6.2, 5.52]], reach_m=[0, .06])]
    return p


NUMBER31 = ("In the old view its end wall to the north-west is blind but for a small diamond, as on a card of 1915 (jzi.org.pl, looked at, not copied; the place was found by a camera fitted to this house and the old court). "
            "That it was still so in 1939 is a guess. ")


NUMBER18 = ("In the old view it is white and its side wall to the south-east is blind but for a small diamond, as on a card of 1915 (jzi.org.pl, looked at, not copied); the windows that this wall has today came later. "
            "No picture of between the wars was found, so that it still looked so in 1939 is a guess. ")
