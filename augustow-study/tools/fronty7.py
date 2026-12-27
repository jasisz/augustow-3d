"""What was left over from fifty rounds, put right on houses that already had a model (round fifty-two): the villa with the eyelid window and its hedge, the garden of
the railway house, the corner fence on Leśna, and the low parts of three houses that the survey of 2025 has and the map does not. The register and the way of drawing are
those of fronty.py; importing this file adds to them."""
from math import cos, pi

from boki import without
from fronty6 import patch
from schematy8 import slab
from schematy11 import on
from schematy13 import face
from schematy20 import cypress
from schematy24 import lit

A24, S24 = "2024-08", "2024-09"


@patch("440042753", "ulica Świerkowa", A24, "the roof swells over the window in one smooth curve like an eyelid, with three brown-framed panes and white cheeks under it; along the pavement one close hedge of slim thujas, their tops "
       "in a row, over a low concrete edge, with tufts of blue grass before it; the frame with solar panels has a model of its own")
def swierkowa17(p):
    white, tile, edge = "#eceae4", "#9c4f3f", "#7a3a30"
    without(p, lambda q: q.get("shape") in ("bush", "loft") or q["rect_m"][0] < -1 or 4.1 < q["from_m"] < 5.9 and q["rect_m"][0] > 3)
    b = []
    c, half, sill, top = 6.8, 3.6, 4.15, 5.55
    bell = lambda s: sill + .12 + (top - sill) * (.5 + .5 * cos(pi * s)) ** .85  # noqa: E731
    n = 14
    spots = [(c + half * (2 * k / n - 1), bell(2 * k / n - 1)) for k in range(n + 1)]
    front = ((0, .75), (13.6, .75))
    b.append(face(front, [(c - 2.15, sill)] + [(c + 2.15, sill)] + [(t, y - .12) for t, y in reversed(spots) if abs(t - c) < 2.2], white, out=0, near=-1.6))
    for (t0, y0), (t1, y1) in zip(spots, spots[1:]):                # the tiles over the lid, falling back into the slope
        lo, hi = min(y0, y1), max(y0, y1)
        b.append(dict(shape="loft", axis="t", rect_m=[round(t0, 3), round(t1, 3), .3, 4.2], from_m=round(lo - .1, 3), to_m=round(hi + .06, 3), ends_m=[[.3, 4.2, round(y0 - .1, 3), round(y0 + .06, 3)], [.3, 4.2, round(y1 - .1, 3), round(y1 + .06, 3)]], color=edge, top=tile))
    brown = "#7a4a36"
    b += lit(front, [(c, 1.0, sill + .08, 5.05, 1), (c - 1.02, .92, sill + .08, 4.92, 1), (c + 1.02, .92, sill + .08, 4.92, 1)], brown, out=.05)
    d, tones = -9.8, ("#3f6b34", "#4a7a3a", "#35602d")
    b += [slab(-9.0, 15.6, d - .34, d + .34, -.1, 1.7, "#3f6b34", top="#4a7a3a", pattern="needle"), slab(-9.0, 15.8, d - .62, d - .46, -.1, .32, "#b0aca4")]
    for k in range(38):                                             # slim thujas shoulder to shoulder
        t, w, h = -8.7 + .65 * k, .43 + .05 * (k * 5 % 3), 2.35 + .35 * (k * 7 % 5) / 4
        for lo, hi, f, shape in ((-.1, 1.3, 1.0, "bush"), (.7, 2.0, .98, "bush"), (1.35, h, .8, "bush"), (1.7, h + .35, .5, "cone")):
            r = w * f
            b.append(dict(rect_m=[round(v, 3) for v in (t - r, t + r, d - r, d + r)], from_m=lo, to_m=round(hi, 2), shape=shape, color=tones[k % 3], top=tones[(k + 1) % 3], pattern="needle"))
    for k in range(20):
        t = -8 + 1.18 * k
        b.append(dict(rect_m=[round(v, 3) for v in (t - .6, t + .6, d - 1.5, d - .7)], from_m=-.1, to_m=.45 + .12 * (k * 3 % 4), shape="bush", color=("#8fa3a0", "#7f9592", "#9aaca6")[k % 3], top="#a5b5ae"))
    return b


@patch("440042661", "ulica Kolejowa", S24, "the dark conifer before the middle is broad and full down to the ground, not a thin angular one")
def kolejowa10(p):
    without(p, lambda q: q.get("shape") == "cone" and q["color"] == "#3a4f40")
    return cypress(7.4, -5.0, 3.9, 8.0, ("#33443a", "#3b4d42", "#2d3c34"))


@patch("440039732", "ulica Robotnicza", A24, "round the corner of the big garden runs a close fence of rough split boards weathered grey, shoulder high and uneven at the top")
def lesna12(p):
    grey, ends = ("#8f867c", "#7f766d", "#9a9187", "#746b63"), []
    for a, z in (((26.6, 3.0), (25.4, 37.0)), ((25.0, 38.2), (7.4, 39.0))):
        n = ((z[0] - a[0]) ** 2 + (z[1] - a[1]) ** 2) ** .5
        ends.append(on((z, a), 0, n, .05, 1.45, grey[0], out=.03, near=-.03, pattern="timber_upright"))
        ends += [on((z, a), .55 * k + .1, .55 * k + .28, .05, 1.52 + .16 * (k * 5 % 4) / 3, grey[k % 4], out=.055, near=-.05) for k in range(int(n / .55))]
    return ends


@patch("247390149", "ulica Słodowa", A24, "behind the house a low part under a flat roof of grey felt, known from the survey and the orthophoto and not seen from any street; its door is a guess")
def slodowa7(p):
    b = [slab(2.2, 7.8, 11.15, 14.3, -.2, 4.1, p["colors"]["wall"]), slab(2.05, 7.95, 11.1, 14.45, 4.1, 4.25, "#77787a"), on(((7.8, 14.3), (2.2, 14.3)), 2.2, 3.2, .1, 2.1, "#6a5a4e", out=.04)]
    return b


@patch("250086548", "ulica Łazienna", A24, "on the right a car shelter under a flat dark roof on thin posts leans against the wall and runs back to the sheds")
def lazienna74(p):
    dark, post = "#4a4a4c", "#5a4a42"
    b = [slab(8.1, 11.2, 4.6, 12.9, 2.42, 2.6, dark), slab(8.1, 11.3, 4.5, 4.62, 2.3, 2.62, "#6a6a6c")] + [slab(11.0, 11.12, d, d + .12, 0, 2.42, post) for d in (4.8, 7.4, 10.0, 12.6)]
    return b


@patch("245865943", "ulica Wojska Polskiego", "2026-12", "painted cream yellow since, with a wine-red foot: a balcony with a black rail before the middle door upstairs, white windows on both sides of it, two broad display windows below and a third in the side wall by the "
       "rounded entrance of the long wing; dark tiles; seen in Look Around of Apple Maps, undated, looked at in December 2026")
def wojska30a(p):
    cream, wine, tile = "#ddcf9c", "#6d3c3e", "#4a4c50"
    p["colors"].update(wall=cream, side=cream, gable=cream, trim=cream, plinth=wine, roof=tile)
    p["storeys"], p["blocks"] = [], []
    p["roof"] = dict(p["roof"], parts=[dict(kind="gable", ridge="parallel", ridge_m=9.3, rect_m=[0, 9.45, 0, 10.9], color=tile, overhang_m=.45)])
    p["eave_m"] = 7.2
    front, left = ((0, 0), (9.45, 0)), ((0, 10.9), (0, 0))
    b = lit(front, [(1.95, 1.35, 5.1, 6.5, 2), (6.6, 1.35, 5.1, 6.5, 2)], "#f1efe8") + [on(front, 3.75, 4.65, 4.55, 6.65, "#f1efe8", out=.05), on(front, 3.87, 4.53, 4.7, 6.53, "#4d5a62", out=.07)]
    b += [slab(2.7, 5.7, -.95, 0, 4.38, 4.55, "#b9ab84")] + [on(((2.75, -.9), (5.65, -.9)), .145 * k, .145 * k + .03, 4.55, 5.5, "#2f3234", out=.02, near=-.01) for k in range(21)] + [on(((2.75, -.9), (5.65, -.9)), 0, 2.93, y, y + .05, "#2f3234", out=.03, near=-.03) for y in (4.62, 5.47)]
    b += [on(line, s, s + .03, 4.55, 5.5, "#2f3234", out=.02) for line in (((2.75, 0), (2.75, -.9)), ((5.65, -.9), (5.65, 0))) for s in (.1, .3, .5, .7)] + [on(line, 0, .9, 5.47, 5.52, "#2f3234", out=.03) for line in (((2.75, 0), (2.75, -.9)), ((5.65, -.9), (5.65, 0)))]
    b += lit(front, [(2.0, 2.0, 1.75, 3.6, 2), (6.2, 3.4, 1.75, 3.6, 3)], "#e4e2dc", glass="#5f6d74") + lit(left, [(8.9, 3.0, 1.75, 3.7, 3)], "#e4e2dc", glass="#5f6d74") + [slab(-.1, 0, -.1, .02, .1, 7.1, "#33363a")]
    return b
