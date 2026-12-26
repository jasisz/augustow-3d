"""Walls towards small streets that were drawn blank, and what was left hanging or standing on a street, looked at one by one in round forty-five and mended by hand.
The register and the way of drawing are those of fronty.py; importing this file adds to them."""
from math import cos, pi, sin

from boki import railing_of, without
from fronty import patch
from fronty2 import across
from schematy8 import slab
from schematy11 import on
from schematy13 import face
from schematy24 import leaf, lit

A24, S24 = "2024-08", "2024-09"
WHITE = "#f1efe8"


# ---- walls that a picture shows

PAINTED = ((35.4, 0), (35.4, 6.8))                                # the end of the long annexe towards the car park of Żabia


def disc(line, s, y, r, color, out, n=8, flat=1.0):
    return face(line, [(s + r * cos(2 * pi * k / n), y + flat * r * sin(2 * pi * k / n)) for k in range(n)], color, out=out)


@patch("440236339", "ulica Żabia", S24, "the end wall is one great painting on dark grey: a young woman in a white blouse with fair plaits, red beads and a crown of flowers and ears of corn, beside her "
       "a white butterfly and flowers of the meadow; two windows in it one above the other. Drawn in large shapes only. Looked at again in round forty-six: "
       "the long wall towards the car park is a high blank wall of cream plaster in two smooth fields, for a lower house once stood against it, with a tall chimney of pale brick near its far end and one small opening low down at the street end; the wall towards the yard has "
       "windows in an even row upstairs, below them doors under little sheet awnings")
def zabia(p):
    w = PAINTED
    cream = ((0, .55), (35.4, .05))
    p["bodies"] = [dict(q, color="#d9cfb4") for q in p["bodies"]]
    p["blocks"] = [dict(q, color="#d9cfb4") if q.get("shape") == "loft" and q["rect_m"][1] - q["rect_m"][0] > 10 else q for q in p["blocks"]
                   if not (5.8 < q["rect_m"][2] < 6.9 and q["rect_m"][3] < 7.2 and q["from_m"] > .02 and q["to_m"] < 6.6)]            # the windows and doors of the yard, by a rule before
    plain_wall = [on(cream, 23.4, 23.44, 0, 9.0, "#b9b098", out=.02), on(cream, 26.6, 27.4, 1.15, 2.35, "#3f6ea0", out=.05), on(cream, 26.7, 27.3, 1.25, 2.25, "#4d575c", out=.065), slab(2.6, 3.8, -.75, .25, 0, 11.4, "#c9bda4", pattern="brick"), slab(2.52, 3.88, -.83, .33, 11.4, 11.55, "#a89c86")]
    deep = lambda t: 6.8 if t > 22.3 else 6.12  # noqa: E731
    for t in (33.6, 31.6, 29.2, 26.6, 24.0, 21.0, 18.4, 14.4, 11.9, 9.4, 7.2, 5.0, 2.8):
        plain_wall += lit(((35.4, deep(t)), (0, deep(t))), [(35.4 - t, .95, 4.75, 6.3, 2)], "#f0efeb")
    for t, door in ((33.4, 0), (28.6, 0), (25.0, 1), (20.2, 0), (17.8, 1), (13.6, 0), (10.4, 1), (6.6, 0), (3.6, 0)):
        line = ((35.4, deep(t)), (0, deep(t)))
        plain_wall += [on(line, 34.88 - t, 35.92 - t, .1, 2.25, "#6a4634", out=.05), slab(t - 1.0, t + 1.0, deep(t), deep(t) + 1.0, 2.6, 2.7, "#c9a066")] if door else lit(line, [(35.4 - t, 1.0, 1.2, 2.6, 2)], "#f0efeb")
    gold, skin, white, red, leafy, lilac, pink = "#d8c07a", "#e8cdb8", "#efece4", "#b3363a", "#5f7d52", "#8a6d94", "#c98f96"
    b = [face(w, [(0, 0), (6.8, 0), (6.8, 7.25), (0, 9.0)], "#3f3f3e", out=.03)]
    for k in range(15):                                          # ears of corn, like rays
        a = pi * (.03 + .94 * k / 14)
        b.append(face(w, [(4.85 + 1.15 * cos(a) - .05 * sin(a), 5.45 + 1.0 * sin(a) + .05 * cos(a)), (4.85 + 1.15 * cos(a) + .05 * sin(a), 5.45 + 1.0 * sin(a) - .05 * cos(a)),
                          (4.85 + 1.75 * cos(a), 5.45 + 1.6 * sin(a))][::-1], gold, out=.05))
    b += [disc(w, 4.85, 5.6, 1.18, "#b89a5a", .06, 12, .95)]
    b += [face(w, [(3.05, 0), (6.75, 0), (6.6, 2.9), (5.7, 3.45), (4.1, 3.45), (3.3, 2.7)], white, out=.05), face(w, [(4.45, 3.2), (5.3, 3.2), (5.25, 4.1), (4.5, 4.1)], "#d9b9a2", out=.07)]
    b += [disc(w, 4.85, 4.85, .8, skin, .09, 12, 1.12)]
    b += [face(w, [(s, 1.4), (s + .22, 1.4), (s + .26, 4.9), (s + .04, 5.0)], gold, out=.105) for s in (3.85, 5.55)]
    b += [disc(w, 4.05 + .2 * k, 5.62 + .26 * sin(pi * k / 8), .2, c, .12, 6) for k, c in enumerate((white, pink, "#7f9fc0", white, red, white, "#7f9fc0", pink, white))]
    b += [disc(w, s, 4.9, .09, "#4f6f8f", .11, 6) for s in (4.55, 5.15)] + [on(w, 4.7, 5.0, 4.33, 4.41, "#b2605a", out=.11)]
    b += [on(w, 4.45 - .06 * k, 5.3 + .06 * k, 3.15 - .22 * k, 3.25 - .22 * k, red, out=.12) for k in range(5)]
    b += [on(w, s, s + .42, 2.2, 2.55, white, out=.12) for s in (3.35, 6.05)] + [on(w, s, s + .42, 2.05, 2.22, red, out=.12) for s in (3.35, 6.05)]
    b += [face(w, q, "#dfe0dc", out=.06) for q in ([(2.0, 3.55), (1.95, 4.0), (.85, 4.6), (1.05, 3.8)], [(2.1, 3.55), (3.1, 3.8), (3.2, 4.6), (2.1, 4.0)], [(1.95, 3.5), (1.25, 3.4), (1.55, 3.12)], [(2.1, 3.5), (2.5, 3.12), (2.85, 3.4)])]
    b += [disc(w, s, y, r, c, .06, 7) for s, y, r, c in ((.35, 8.3, .32, lilac), (1.0, 8.0, .3, white), (1.7, 7.7, .34, pink), (.45, 7.4, .34, white), (1.25, 7.1, .3, lilac), (2.3, 7.35, .3, white), (2.9, 7.65, .26, lilac), (.35, 6.4, .3, pink),
                                                         (.4, 5.5, .32, lilac), (2.4, 6.4, .28, white), (2.55, 5.5, .28, lilac), (.45, 2.75, .36, lilac), (.45, 1.7, .4, white), (1.0, .7, .3, pink), (2.2, .75, .36, red), (.35, .55, .28, lilac))]
    b += [face(w, [(s, y), (s + .5, y + .1), (s + .75, y + .42), (s + .2, y + .34)], leafy, out=.045) for s, y in ((.6, 8.45), (1.3, 7.35), (.05, 6.85), (2.0, 6.75), (.1, 4.8), (2.4, 4.85), (.1, 3.2), (.75, 1.15), (1.6, .4), (2.6, .2), (0.05, 2.1))]
    return plain_wall + b + lit(w, [(1.46, 1.0, 4.94, 6.5, 2)], "#f0efeb", case="#8a7466", wide=.08, out=.05) + lit(w, [(2.14, 1.46, 1.8, 3.1, 2)], "#f0efeb", case="#8a7466", wide=.08, out=.05)


@patch("244877271", "ulica Kościelna", S24, "a small window in the boarded gable and an air brick in the wall of blocks below it")
def koscielna30(p):
    end = ((3.1, 0), (3.1, 5.2))
    return lit(end, [(2.6, .42, 3.75, 4.35, 1)], WHITE, out=.06) + [on(end, 1.0, 1.5, 1.85, 2.1, "#4b4a48", out=.04)]


@patch("247013790", "ulica Wierzbna", A24, "in the back wing two windows under the eaves, one broad and one narrow, and one in the short wall beside it; those of the ground floor stand behind a hedge and are guessed")
def loretanki(p):
    back = across(13.7, 7.1, 0)
    return lit(back, [(2.1, .8, 5.7, 7.1, 1), (4.5, 1.4, 5.7, 7.1, 2), (2.1, .8, 2.9, 4.2, 1), (4.5, 1.4, 2.9, 4.2, 2)], "#f0efeb") + lit(across(9.4, 9.9, 7.1), [(1.7, .65, 6.2, 7.6, 1)], "#f0efeb")


@patch("245272740", "ulica Sucharskiego", S24, "in the end wall one window above the other on every floor, to the right of the middle; the lowest two stand behind trees and are guessed")
def sucharskiego12(p):
    return lit(((63.2, 1.0), (63.2, 13.1)), [(6.1, 1.1, y, y + 1.4, 2) for y in (2.45, 5.27, 8.09, 10.91, 13.73)], "#6a4a40")


@patch("440522106", "ulica Wiklinowa", S24, "the south side: bands of peach between fields of grey, a window on each floor, beside it two loggias one over the other with an iron rail full of geraniums and a pier of brick "
       "at the corner; three solar panels on the roof")
def wiklinowa21(p):
    side, peach, brick, shade = ((0, 9.1), (0, 0)), "#bb815f", "#9c5440", "#7d7264"
    b = [on(side, 0, 9.1, 5.5, 6.9, peach, out=.03), on(side, 0, 9.1, 2.95, 4.1, peach, out=.03)]
    b += lit(side, [(2.75, 1.35, 4.1, 5.45, 2), (2.95, 1.7, 1.35, 2.75, 2)], WHITE)
    for y in (.35, 3.1):
        b += [on(side, 4.8, 8.75, y, y + 2.45, shade, out=.045)] + leaf(side, 6.7, 1.5, y, y + 2.1, WHITE, WHITE, ((.08, .46, .12, .94), (.54, .92, .12, .94)))
        b += [slab(-.95, 0, .35, 4.3, y - .2, y, "#c9c2b4")] + railing_of(((-.02, 4.3), (-.02, .35)), 0, 3.95, y, .95, "#4a4a4c")
        b += [dict(slab(-1.1, -.8, d, d + .6, y + .7, y + 1.1, c, shape="bush"), top=c) for d, c in ((.5, "#b9557a"), (1.15, "#c46a8a"), (1.8, "#e2d5d9"), (2.45, "#b9557a"), (3.1, "#c46a8a"), (3.65, "#a8486c"))]
    b += [slab(-.95, 0, 0, .3, 0, 6.3, brick, pattern="brick")]
    for d in (2.6, 4.6, 6.6):
        b.append(dict(shape="loft", axis="t", caps=[True, True], rect_m=[-.35, 1.05, d, d + 1.85], from_m=7.42, to_m=7.48, color="#2a3444", top="#2a3444", ends_m=[[d, d + 1.85, 7.42, 7.48], [d, d + 1.85, 8.54, 8.6]]))
    return b


@patch("439609647", "ulica Czereśniowa", A24, "the side towards the crossing: a tall window over a field of dark red brick, two little attic windows with a brick field below each, dark red quoins at the corners; the ground floor stands behind thujas and is guessed")
def czeresniowa15(p):
    side, red = ((12.8, 1.4), (12.8, 7.8)), "#7c453e"
    b = [on(side, 2.1, 3.35, 4.7, 6.25, red, out=.03)] + lit(side, [(2.72, 1.25, 6.25, 7.5, 2), (2.72, 1.25, 3.2, 4.6, 2), (2.15, .4, 8.05, 8.4, 1), (3.4, .45, 8.05, 8.4, 1)], WHITE)
    b += [on(side, s - .3, s + .3, 7.62, 8.0, red, out=.03) for s in (2.15, 3.4)] + [on(side, 0, 6.4, 0, 2.3, red, out=.03, pattern="brick")]
    return b + [on(side, a, a + w, y, y + .24, red, out=.035) for k, y in enumerate([2.35 + .28 * j for j in range(22)]) for w in ((.34 if k % 2 else .22),) for a in (0, 6.4 - w)]


@patch("440050127", "ulica Orla", A24, "the back: two old doors in white surrounds, a panelled brown one and a weathered one, a narrow window above the first and a white string course between the floors")
def orla1(p):
    back, w = across(11.7, 5.8, 0), "#e9e5da"
    b = [on(back, 0, 5.8, 2.72, 2.84, w, out=.05)] + lit(back, [(1.75, .6, 3.85, 5.2, 1)], WHITE, case=w)
    b += [on(back, 1.4, 2.55, 0, 2.6, w, out=.03), on(back, 1.55, 2.4, .35, 2.45, "#6b3f35", out=.055), on(back, 4.35, 5.55, 0, 2.6, w, out=.03), on(back, 4.5, 5.4, .35, 2.45, "#8f7468", out=.055)]
    b += [on(back, 1.62 + .4 * k, 1.93 + .4 * k, y, y + .42, "#7d4e42", out=.07, near=.04) for k in range(2) for y in (.5, 1.1, 1.75)] + [on(back, 4.7, 5.2, 1.5, 2.2, "#7f4038", out=.07, near=.04)]
    return b + [slab(0, 5.8, 11.7, 12.9, -.3, .3, "#9a968d")]


@patch("439564750", "ulica Arnikowa", "2019-06", "in the left side a glazed door of two leaves and a window, both in light brown frames")
def arnikowa(p):
    side, wood = ((0, 10.2), (0, 0)), "#81573f"
    return leaf(side, 3.3, 1.9, .12, 2.3, wood, wood, ((.07, .46, .06, .95), (.54, .93, .06, .95))) + lit(side, [(8.35, 1.5, 1.0, 2.4, 2)], wood)


@patch("247394519", "ulica Przemysłowa", S24, "white plaster, not brown; the gable is clad in upright boards painted turquoise and has one small window. No opening shows in the upper part of the long side; what stands behind the sumacs is guessed")
def przemyslowa17(p):
    p["colors"].update(wall="#d8d6cf", side="#d8d6cf", trim="#d8d6cf")
    side = ((5.5, 0), (5.5, 12.2))
    return [face(across(0, 0, 4.6), [(0, 3.95), (4.6, 3.95), (2.3, 6.75)], "#5c9a8c", out=.035, pattern="timber_upright")] + lit(across(0, 0, 4.6), [(2.3, .6, 4.5, 5.45, 1)], WHITE, out=.06) + lit(side, [(s, .9, .95, 2.1, 2) for s in (3.0, 8.6)], WHITE)


@patch("229427625", "ulica Waryńskiego", S24, "the side entrance is a high white gable, 8.6 m in the survey, with a second one drawn on it in brown: a broad brown door, a blind arch over it and a tall dark window at its left under a brown canopy; steps before it")
def milosierdzia(p):
    for r in p["roof"]["parts"]:
        if r.get("rect_m", [0])[0] == 23.8:
            r.update(eave_m=5.2, ridge_m=8.6)
    line, brown = ((27.4, 10.1), (27.4, 17.3)), "#5a4038"
    b = [slab(23.8, 27.4, 10.1, 17.3, 0, 5.15, WHITE)] + [face(line, [(0, 5.1), (7.2, 5.1), (3.6, 8.45)], WHITE, out=.02)]
    for (s, y), (e, z) in (((1.7, 4.95), (3.6, 6.85)), ((3.6, 6.85), (6.2, 5.0))):
        b.append(face(line, [(s, y), (e, z), (e, z + .22), (s, y + .22)], brown, out=.07))
    b += [on(line, 3.0, 5.4, .75, 3.35, brown, out=.05)] + [on(line, 3.0, 5.4, .95 + .32 * k, .98 + .32 * k, "#463029", out=.065, near=.03) for k in range(8)] + [on(line, 2.9, 5.5, 3.35, 3.6, "#dcd8cc", out=.12)]
    arch = [(4.2 + 1.05 * cos(pi * k / 10), 3.75 + 1.0 * sin(pi * k / 10)) for k in range(11)]
    b += [face(line, arch, "#d5d2c8", out=.06), face(line, [(4.2 + (s - 4.2) * .88, 3.75 + (y - 3.75) * .88) for s, y in arch], WHITE, out=.08, near=.04)]
    b += [on(line, 1.45, 2.3, 1.2, 4.2, "#59626c", out=.05), on(line, 1.45, 2.3, 2.65, 2.71, "#d5d2c8", out=.07, near=.03), on(line, 1.85, 1.9, 1.2, 4.2, "#d5d2c8", out=.07, near=.03), on(line, 1.1, 2.75, 4.35, 4.6, brown, out=.5)]
    return b + [slab(27.4, 28.6 + .32 * k, 11.3 - .1 * k, 16.0 + .1 * k, -.2, .72 - .18 * k, "#b5b0a6") for k in range(4)]


@patch("245272557", "ulica Tytoniowa", S24, "the end towards the meadery is clad to the top in upright boards, weathered nearly black")
def tytoniowa9(p):
    end = ((0, 10.4), (0, 0))
    return [on(end, 0, 10.4, 0, 7.3, "#5d5852", out=.05, pattern="timber_upright")]


@patch("978800751", "ulica Plażowa", "2013-05", "against the right gable stands an outer chimney in grey plaster from the ground to above the ridge, beside it a small attic window")
def plazowa(p):
    without(p, lambda b: b.get("shape", "box") == "box" and b["from_m"] > 6 and b["rect_m"][1] - b["rect_m"][0] < 1.4 and b["rect_m"][3] - b["rect_m"][2] < 1.4)
    p["chimneys"] = []
    return [slab(10.0, 10.6, 3.55, 4.4, -.9, 9.0, "#747b83"), slab(9.95, 10.65, 3.5, 4.45, 9.0, 9.12, "#5f656c"), slab(10.15, 10.45, 3.8, 4.15, 9.12, 9.5, "#4b4f54")] + lit(((10.0, 0), (10.0, 7.9)), [(2.75, .65, 5.2, 6.2, 1)], WHITE)


@patch("439609918", "ulica Wiśniowa", A24, "the garden side is beige, not orange, with two windows under the eaves; the ground floor stands behind shrubs and is guessed")
def jagodowa_back(p):
    back = across(11.7, 5.8, 0)
    return [on(back, 0, 5.8, 0, 5.3, "#c4a892", out=.03), on(back, 0, 5.8, 5.25, 7.55, "#c4a892", out=.03)] + lit(back, [(s, 1.05, y, y + 1.3, 2) for s in (1.6, 4.3) for y in (6.05, 3.4, .95)], WHITE, out=.06)


@patch("439610003", "ulica Wiśniowa", A24, "the garden side is white with level stripes of blue-grey beside two windows under the eaves, not green; the ground floor stands behind shrubs and is guessed")
def jagodowa13_back(p):
    back = across(11.7, 5.9, 0)
    b = [on(back, 0, 5.9, 0, 5.3, "#dcdbd6", out=.03), on(back, 0, 5.9, 5.25, 7.55, "#dcdbd6", out=.03)] + [on(back, 0, 5.9, y, y + .32, "#8d99a6", out=.045) for y in (6.0, 6.65, 7.25)]
    return b + lit(back, [(s, 1.2, y, y + 1.3, 2) for s in (1.5, 4.0) for y in (6.05, 3.4, .95)], WHITE, out=.06)


@patch("440042747", "ulica Bukowa", "2013-07", "the garden side: a porch under two low arches on a tapering pier at the left corner, a broad window, a glazed door, a dormer with a glazed door on a small balcony; one little window in the low wing")
def grabowa7(p):
    back, wood, gap = across(11.0, 12.4, .7), "#664634", "#3b3633"
    arches = [[(a + (e - a) * (1 - cos(pi * k / 6)) / 2, 1.95 + .3 * sin(pi * k / 6)) for k in range(7)][::-1] for a, e in ((.25, 1.75), (2.15, 3.3))]
    b = [face(back, [(q[-1][0], .1), (q[0][0], .1), *q], gap, out=.04) for q in arches] + [face(back, [(1.6, 0), (2.3, 0), (2.08, 2.0), (1.82, 2.0)], "#a7a49a", out=.12)] + leaf(back, .95, .85, .1, 1.95, wood, None, ((.15, .85, .1, .95),))
    b += lit(back, [(5.7, 1.9, .65, 2.35, 3)], wood) + leaf(back, 8.75, 1.15, .1, 2.3, wood, wood, ((.08, .46, .06, .95), (.54, .92, .06, .95)))
    b += leaf(across(11.02, 12.4, .7), 5.35, 1.1, 3.95, 6.15, wood, wood, ((.08, .46, .06, .95), (.54, .92, .06, .95))) + [slab(5.4, 8.7, 11.0, 12.0, 3.7, 3.9, "#b5b2a8")]
    return b + lit(across(10.4, .7, -2.6), [(1.0, .5, 1.6, 2.4, 1)], wood) + [slab(9.0, 12.6, 11.0, 12.3, -.4, .08, "#a5a49a"), slab(2.9, 4.6, 11.0, 12.1, -.4, .08, "#a5a49a")]


@patch("439594843", "ulica Retmańska", "2012-07", "in the side towards the lane two windows with blue curtains behind them")
def retmanska(p):
    return lit(((8.4, 0), (8.4, 4.4)), [(.95, .75, .7, 1.65, 2), (2.7, .95, .7, 1.65, 2)], WHITE, glass="#6d86a0")


@patch("247029912", "ulica Nowomiejska", S24, "the map holds only the front half of the shop: the land register draws it 40 m deep, and the survey of May 2025 finds one roof over the whole of it, its ridge "
       "running back from the street, with a lower part behind. The walls beyond the mapped outline are plain and guessed")
def borki(p):
    p["bodies"] = [dict(rect_m=[0, 18.6, 0, 34.2], height_m=5.0, plinth_m=0), dict(rect_m=[18.6, 29.2, 6.2, 21.2], height_m=4.6, plinth_m=0), dict(rect_m=[18.6, 24.4, 21.2, 26.4], height_m=4.6, plinth_m=0),
                   dict(rect_m=[0, 15.3, 34.2, 39.8], height_m=3.4, plinth_m=0)]
    p["outline_m"] = [list(b["rect_m"]) for b in p["bodies"]]
    p["roofs"] = [dict(kind="hip", ridge="perpendicular", rect_m=[2.0, 16.6, 2.4, 32.6], eave_m=5.0, ridge_m=8.3, overhang_m=.2, color="#6f7376")]
    for b in p["blocks"]:
        if b["rect_m"] == [-.95, .1, .5, 20.9]:
            b["rect_m"] = [-.95, .1, .5, 34.2]
    side = ((0, 34.2), (0, 0))
    return lit(side, [(s, 1.5, 2.1, 2.85, 1) for s in (6.0, 11.0, 16.0, 21.0, 26.0)], "#d9dcde")


# ---- walls that hedges, trees and neighbours hide: no wall of a home is left without an opening

W, B = 1.3, 1.1


def guessed(way, where, date, frame, *walls):
    """Plain windows after those of the same house on a wall that could not be seen: (line, places, width, (sill, head) of every floor)."""
    def draw(p):
        return [b for line, places, wide, floors in walls for b in lit(line, [(s, wide, y0, y1, 2) for s in places for y0, y1 in floors], frame)]
    patch(way, where, date, "the wall towards this street stands behind trees, hedges or other houses; its plain windows are a guess")(draw)


guessed("252116200", "ulica Jabłoniowa", "2019-06", WHITE, (((8.0, 15.2), (0, 15.1)), (2.2, 5.8), W, ((.9, 2.3), (3.6, 5.0))))
guessed("247163572", "ulica Staszica", A24, "#f3f2ec", (across(14.5, 10.6, 3.9), (1.8, 4.9), W, ((.9, 2.2), (3.3, 4.5))))
guessed("439609851", "ulica Rajgrodzka", S24, "#b8b2a3", (((0, 3.95), (0, 0)), (2.0,), .8, ((.8, 1.9),)))
guessed("439610020", "ulica Wiśniowa", "2012-07", "#f0efeb", (across(10.7, 13.5, 0), (2.8, 6.75, 10.7), B, ((2.2, 2.9),)))
guessed("440237343", "ulica Bobrowa", "2019-06", "#493029", (across(11.3, 13.2, 6.0), (1.85, 5.4), 1.2, ((.9, 2.25), (3.9, 5.2))))
guessed("439567036", "ulica Kwaśna", S24, "#f0efeb", (((8.1, 0), (8.1, 9.9)), (1.6, 6.4), B, ((1.0, 2.3),)))
guessed("440522097", "ulica Wiklinowa", S24, WHITE, (((7.0, 0), (7.0, 4.1)), (2.0,), 1.0, ((1.0, 2.3),)), (((9.6, 4.1), (9.6, 8.1)), (2.0,), 1.0, ((1.0, 2.3),)))
guessed("439595255", "ulica Flisaków", "2012-07", WHITE, (across(13.9, 10.6, 0), (2.6, 8.0), W, ((.9, 2.2), (3.4, 4.7))))
guessed("439610227", "ulica Wrzosowa", A24, WHITE, (across(15.6, 7.9, 0), (2.2, 5.7), 1.0, ((1.1, 2.0),)), (across(11.0, 7.9, 0), (2.1, 5.8), 1.2, ((3.65, 4.9),)))
guessed("440049900", "ulica Spójna", "2019-06", "#8b5c41", (across(8.3, 10.1, 0), (2.5, 7.2), 1.4, ((1.0, 2.4),)))
guessed("440236554", "ulica Waryńskiego", S24, WHITE, (across(10.0, 8.0, 0), (2.0, 5.6), .9, ((.95, 1.95),)))
guessed("440050148", "ulica Rosiczkowa", A24, "#2e2c2c", (((7.8, 12.7), (2.5, 12.6)), (2.7,), 1.4, ((1.0, 2.4), (3.1, 4.4))), (across(10.15, 7.8, 0), (2.0, 5.6), W, ((5.5, 6.8),)))
guessed("440237474", "ulica Myśliwska", S24, WHITE, (across(8.5, 8.8, 3.3), (2.75,), .9, ((1.0, 2.0),)))
guessed("440237280", "ulica Mostowa", S24, "#f0efeb", (((7.5, .4), (7.5, 23.1)), (3.0, 7.5, 12.0, 16.5, 21.0), 1.0, ((1.1, 2.4),)))
guessed("1106005587", "aleja Jana Pawła II", A24, "#9a6f48", (((13.1, 4.5), (13.1, 14.4)), (2.4, 7.4), B, ((1.0, 2.3),)), (((13.1, 4.5), (13.1, 14.4)), (4.95,), 1.2, ((4.5, 5.8),)))
guessed("439610302", "ulica Czereśniowa", "2012-07", WHITE, (across(10.1, 7.9, 0), (2.0, 5.9), W, ((1.0, 2.35), (3.8, 5.2), (6.5, 7.7))), (across(10.1, 7.9, 0), (5.75,), 1.1, ((8.9, 10.1),)))
guessed("439610235", "ulica Czereśniowa", "2012-07", "#4b2d28", (across(10.1, 8.0, 0), (2.0, 5.95), W, ((1.0, 2.35), (3.8, 5.2), (6.5, 7.7))))
guessed("440236460", "ulica Rumiankowa", "2012-07", "#f0efeb", (((0, 9.6), (0, 3.1)), (3.2,), 1.2, ((1.0, 2.4),)))


@patch("245272605", "ulica Kilińskiego", "2024-09", "the window of the attic at the right end is in the gable of the main house, not before it over the low wing")
def kilinskiego11(p):
    for b in p["blocks"]:
        if b["rect_m"][0] > 18.1 and b["from_m"] > 5:
            b["rect_m"] = [round(b["rect_m"][0] - 2.68, 3), round(b["rect_m"][1] - 2.68, 3), *b["rect_m"][2:]]
    return []


@patch("299817576", "ulica Tytoniowa", A24, "the shelter for bicycles is the last six metres of the row, lower than the garages, as the survey of May 2025 has it; it does not stand on the drive beyond")
def tytoniowa16(p):
    end = 20.3
    p["annexes"] = [dict(rect_m=[end, 27, -1, 8], height_m=0, color="#a9a59b", top="#a9a59b")]
    p["roof"]["parts"] = [dict(kind="flat", rect_m=[.2, end - .2, .2, 6.5], ridge_m=3.12, color="#6d6a66")]
    without(p, lambda b: b["rect_m"][0] > 19 and b["rect_m"][2] > 6)
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if t0 >= 26:
            b["rect_m"] = [round(t0 - 5.7, 3), round(min(t1, 31.7) - 5.7, 3), d0, 6.6 if d1 > 2.9 and b["from_m"] > 2 else d1]
        elif t1 > end:
            b["rect_m"] = [t0, end + .15 if t1 > 25.7 else end, d0, d1]
    for b in p["blocks"]:
        if b.get("pattern") == "brick":
            b["rect_m"] = [b["rect_m"][0], b["rect_m"][1], 6.3, 6.5]
    return [slab(t, t + .1, 6.35, 6.45, 0, 2.5, "#4d5a5a") for t in (20.7, 25.9)]

