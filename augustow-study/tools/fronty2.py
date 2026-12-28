"""Fronts of the side streets drawn in the early rounds, put beside the Street View picture taken from the same place (round forty-two), and those of them
mended that were plainly wrong. The register, the way of drawing and the list of what was compared are those of fronty.py; importing this file adds to them."""
from boki import railing_of, without
from fronty import F, GLASS, WHITE, gabled, moved, patch, tint
from schematy8 import slab
from schematy11 import on
from schematy12 import wedge
from schematy13 import face
from schematy24 import leaf, lit

A24, S24, O23, J19 = "2024-08", "2024-09", "2023-10", "2019-06"
NAD = "ulica Nadrzeczna"
GARDEN = ("bush", "cone", "sphere")


def anew(p, back=-1.9, keep=lambda b: False, eave=None, panes=(GLASS, "#53616a")):
    """Take the drawn front down to the bare walls; the fence, the garden before it and whatever `keep` holds stay."""
    p["storeys"], p["front"] = [], dict(doors=[])
    without(p, lambda b: b["rect_m"][3] > back and b.get("shape") not in GARDEN and not keep(b))
    if eave:
        p["eave_m"] = eave
    p["colors"]["panes"] = list(panes)


def paint(p, wall, **more):
    """One colour for all the walls of a house."""
    tint(p, wall=wall, side=wall, gable=wall, **more)


def across(d, t0, t1):
    """A line along the front, d metres behind it, from t0 to t1."""
    return (t0, d), (t1, d)


def quoins(t0, t1, y0, y1, color, step=.44, high=.24, line=F):
    """Every other course of a corner in brick."""
    return [on(line, t0, t1, y0 + step * k, y0 + step * k + high, color, out=.035) for k in range(int((y1 - y0) / step) + 1)]


# ---- ulica Nadrzeczna

@patch("244850495", NAD, A24, "a roof of nearly black ribbed sheet, a steep gable of brown boards running out at the right over a row of three windows; lawn and low plants before the house, no hedge")
def nadrzeczna11(p):
    anew(p)
    tint(p, roof="#4b4e51", chimney="#4a4a4c")
    without(p, lambda b: b.get("shape") == "bush")
    p["chimneys"] = [dict(t_m=7.6, d_m=4.4, top_m=8.6, size_m=[1.0, .7])]
    b = [slab(7.0, 12.6, -.5, 5.0, 3.35, 7.2, "#6b4f42", shape="gable", top="#4b4e51")]
    return b + lit(F, [(5.7, .9, 1.9, 3.2, 2), (7.4, 1.2, 1.9, 3.2, 2), (8.8, 1.2, 1.9, 3.2, 2), (10.2, 1.2, 1.9, 3.2, 2)], WHITE)


@patch("245481816", NAD, A24, "the boarded porch with the loggia on its roof is narrower than was drawn, and to the right of it the set-back wall has a white window")
def nadrzeczna10(p):
    fits = lambda t: round(2.8 + (t - 3.2) * 4.5 / 6.5, 3)  # noqa: E731
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if d0 > -.32 and d1 <= 2.01 and t0 > 3 and t1 > 3.3 and b.get("shape") != "bush" and b["color"] not in ("#f1efe8", "#4d5a62"):
            b["rect_m"] = [fits(t0), max(fits(t1), fits(t0) + .06), d0, d1]
        elif d1 > 6 or d1 > 2.4 and t0 > 3:
            b["rect_m"] = [round(t0 + .4, 3), round(t1 + .4, 3), d0, d1]
    p["blocks"] = [b for b in p["blocks"] if not (b["color"] in ("#f1efe8", "#4d5a62") and b["rect_m"][3] < .1)]
    return lit(F, [(5.6, 1.0, 1.55, 2.95, 2)], WHITE, out=.12) + lit(across(1.86, 0, 10), [(8.9, 1.0, 1.75, 2.95, 2)], WHITE)


@patch("244854928", NAD, A24, "the boarded porch stands in the middle of the front with one low wide window, a white window on either side of it; a roof window at the right")
def nadrzeczna12(p):
    anew(p)
    b = [slab(3.4, 6.9, -1.6, 0, -.1, 2.75, "#be9169"), slab(3.05, 7.25, -1.9, 1.8, 2.75, 3.65, "#be9169", shape="gable", top="#5c6166")]
    b += lit(across(-1.6, 3.4, 6.9), [(1.75, 1.5, 1.35, 1.95, 1)], WHITE, case="#6a4c3b", wide=.08) + [wedge(7.9, 8.6, 1.5, 2.4, 4.0, 3.2 + 1.5 * .796 + .1, 3.2 + 2.4 * .796 + .1, "#5a666e")]
    return b + lit(F, [(2.2, 1.15, 1.1, 2.55, 2), (8.1, 1.15, 1.1, 2.55, 2)], WHITE, case="#6a4c3b", wide=.1)


@patch("244854916", NAD, A24, "two windows in broad brown frames near the ends of the white cladding and no door between them")
def nadrzeczna31(p):
    p["front"]["doors"] = []
    moved(p, 0, (1.7, 8.0), width_m=1.05, sill_m=1.05, height_m=1.3)
    tint(p, frame="#7a5544")
    return []


@patch("244854897", NAD, A24, "the porch is clad in white like the house, with a panel of brown boards between two brown-framed windows; the balcony above it has a parapet of cut-out boards")
def nadrzeczna35(p):
    without(p, lambda b: b["color"] == "#6a483a" or b["color"] in ("#4d3630", "#4d5a62") and 3.9 < b["rect_m"][0] and b["rect_m"][1] < 7.5 and b["rect_m"][3] < .2 and b["to_m"] < 3.4)
    b = [slab(4.0, 7.3, 0, 2.0, -.1, 3.4, "#dedad0"), on(F, 4.15, 7.15, .95, 2.75, "#6a483a", out=.03), on(F, 4.0, 7.3, 3.3, 3.42, "#4d3630", out=.12)]
    b += [on(F, 5.15, 6.35, 1.0 + .22 * k, 1.17 + .22 * k, "#7d5a49", out=.045) for k in range(8)]
    return b + lit(F, [(4.7, .85, 1.45, 2.65, 1), (6.75, .75, 1.45, 2.65, 1)], "#4d3630", out=.04)


@patch("246780851", NAD, A24, "the glazed porch with its dark roof stands left of the middle, a window beside it and three windows in a row upstairs")
def nadrzeczna41(p):
    anew(p, keep=lambda b: b["color"] == "#e0ded8")
    M = across(4.3, 0, 9.46)
    b = [slab(3.45, 6.0, .3, 4.3, -.1, 2.55, "#c5c3bd"), wedge(3.2, 6.3, 0, 4.3, 2.5, 2.6, 3.6, "#4a4649")]
    b += lit(across(.3, 3.45, 6.0), [(.45, .7, 1.05, 2.35, 1), (1.27, .7, 1.05, 2.35, 1), (2.1, .7, 1.05, 2.35, 1)], WHITE)
    return b + lit(M, [(2.0, 1.2, 3.8, 5.0, 2), (5.1, 1.2, 3.8, 5.0, 2), (7.6, 1.3, 3.8, 5.0, 2), (1.8, 1.2, 1.1, 2.4, 2)], WHITE)


@patch("244854870", NAD, A24, "the long side to the street has only one narrow upright window; the roof is of grey waved sheet, the fence of dark boards between brick posts")
def nadrzeczna43(p):
    p["storeys"] = [dict(sill_m=2.0, height_m=1.45, width_m=.55, bays_t_m=[4.9])]
    tint(p, roof="#73787c")
    repaint_top(p, "#54484a", "#73787c")
    return []


def repaint_top(p, old, new):
    for b in p["blocks"]:
        for k in ("color", "top"):
            if b.get(k) == old:
                b[k] = new


@patch("245484546", NAD, A24, "three rows of windows up to the gable, the right half pale yellow between two edges of brick courses, a white-railed balcony on the first floor")
def nadrzeczna42a(p):
    anew(p)
    tint(p, side="#e9dfae")
    b = [on(F, 5.2, 10.05, .42, 5.35, "#e9dfae", out=.02), *quoins(4.7, 5.2, .5, 7.2, "#9a594c"), *quoins(9.6, 10.08, .5, 5.0, "#9a594c")]
    b += lit(F, [(2.8, 1.4, .85, 1.95, 2), (2.8, 1.4, 3.45, 4.75, 2), (3.6, 1.0, 5.75, 6.75, 1), (7.4, 2.1, .85, 1.95, 3), (7.2, 1.9, 2.75, 4.75, 3), (6.35, 1.0, 5.75, 6.75, 1)], "#7a4a3a")
    return b + railing_of(F, 5.35, 9.6, 2.65, .9, "#c9c5b8")


@patch("244854898", NAD, A24, "a white box of two storeys with tall windows joined by brown panels; the right part steps back under dark brown roofs with a small gabled window", "Biały dom z brązowymi oknami i wykuszem na poddaszu, ul. Nadrzeczna 49")
def nadrzeczna49(p):
    anew(p)
    without(p, lambda b: b.get("shape") == "bush")
    p["roof"]["parts"] = [dict(p["roof"]["parts"][0], overhang_m=.35)]
    for b in p["blocks"]:
        if b["color"] == "#865045":
            b["color"] = b["top"] = "#4a3d38"
    R = across(1.9, 5.1, 8.4)
    b = [on(F, 1.45, 3.1, y0, y1, "#b9a08c", out=.02) for y0, y1 in ((1.3, 2.9), (4.35, 5.85))] + lit(F, [(t, .8, y, y + 1.55, 1) for t in (1.05, 3.5) for y in (1.3, 4.35)], "#4d3a33")
    b += [wedge(5.1, 8.8, .3, 1.9, 2.75, 2.85, 3.5, "#4a3d3a"), slab(8.35, 8.5, .45, .6, 0, 2.8, "#4a3d3a"), slab(5.35, 8.2, 1.2, 3.4, 5.5, 6.9, "#d3d0c8", shape="gable", top="#4a3d3a")]
    return b + lit(R, [(1.6, 1.0, 4.2, 5.4, 2), (.9, .9, .4, 2.4, 1), (2.3, 1.1, 1.2, 2.4, 2)], "#4d3a33")


@patch("244854899", NAD, A24, "a gable roof with its ridge along the street; at the right a deep recess on a high grey foot behind a parapet of red boards, one window at the left")
def nadrzeczna44(p):
    anew(p, back=-1.0, eave=4.3)
    p["roof"]["parts"] = [gabled("parallel", 7.6, (0, 10.2, 0, 10.8)), gabled("perpendicular", 5.6, (3.0, 9.6, 10.8, 13.6))]
    tint(p, roof="#80675d", chimney="#9a8f88")
    p["chimneys"] = [dict(t_m=1.9, d_m=5.2, top_m=8.4, size_m=[1.1, .7])]
    R = across(3.6, 6.0, 10.2)
    b = [on(F, 0, 6.0, -.1, 1.25, "#8f9193", out=.03), slab(6.0, 10.2, 0, 3.6, -.1, 1.2, "#8f9193"), slab(9.95, 10.2, 0, .25, 1.2, 4.25, "#e9e7e0"), slab(6.0, 10.2, 0, .2, 3.75, 4.3, "#e9e7e0")]
    b += lit(F, [(2.45, 1.3, 2.2, 3.5, 2)], WHITE) + leaf(R, .8, .95, 1.2, 3.25, "#844842", WHITE, ((.2, .8, .5, .92),)) + lit(R, [(2.6, 1.7, 2.0, 3.25, 2)], WHITE)
    return b + [on(F, 6.05, 9.95, y, y + .17, "#954b47", out=-.03, near=-.07) for y in (1.4, 1.65, 1.9)]


@patch("244854894", NAD, A24, "the roof slopes to the street over the two garages, and out of it stands a gabled room with a balcony; at the right a low entrance under a small gable of its own")
def nadrzeczna48a(p):
    anew(p, eave=3.3)
    wall, roof = "#ecdcae", "#6d4a42"
    paint(p, wall, roof=roof)
    p["roof"]["parts"] = [gabled("perpendicular", 7.4, (0, 6.6, 0, 23.1), "hip", overhang_m=.5), gabled("parallel", 7.2, (0, 8.55, 10.2, 17.7), overhang_m=.5)]
    G = across(.35, 0, 6.6)
    b = [slab(1.9, 4.7, .35, 6.0, 3.2, 5.9, wall), slab(1.35, 5.25, -.35, 6.5, 5.6, 7.6, wall, shape="gable", top=roof)]
    b += [on(F, a, a + 2.45, .02, 2.25, "#6a4c3e", out=.05) for a in (.5, 3.5)] + [on(F, a + .05, a + 2.4, .45 * k, .45 * k + .03, "#54382e", out=.065, near=.04) for a in (.5, 3.5) for k in range(1, 5)]
    b += lit(G, [(3.3, 1.5, 3.4, 5.5, 2)], "#8a5238") + railing_of(F, 2.0, 4.6, 3.3, .9, "#4a3a30")
    return b + [slab(6.6, 8.5, 1.4, 10.2, -.1, 2.9, wall), slab(6.4, 8.9, 1.0, 10.2, 2.85, 4.3, wall, shape="gable", top=roof), on(across(1.4, 6.6, 8.5), .4, 1.5, .1, 2.35, "#4a4038", out=.03)]


@patch("244854905", NAD, A24, "the plaster is a dusty, faded pink and the foot of the walls a dull brown-red")
def nadrzeczna53(p):
    paint(p, "#c3a19d", plinth="#8f6a64")
    repaint_top(p, "#8a4d4c", "#8f6a64")
    return []


@patch("244854884", NAD, A24, "the tall gable is plastered pale cream like the balconies, not clad in red; a second small pointed gable over the ochre part")
def nadrzeczna56b(p):
    tint(p, gable="#ebe6d6")
    return [on(F, .35, 5.25, 6.55, 7.2, "#ebe6d6", out=.02), slab(5.9, 8.1, .1, 3.2, 6.9, 9.0, "#d0a86a", shape="gable", top="#8d8f92")]


@patch("246786559", NAD, A24, "a dark grey-green tiled roof; in the middle a broad porch of sand-coloured brick with one window under a pent roof of pale zinc sheet, a dark window on either side", "Dom bliźniaczy z ceglanym gankiem pod blachą, ul. Nadrzeczna 69")
def nadrzeczna69(p):
    anew(p)
    tint(p, roof="#4c5751")
    P = across(-1.3, 3.5, 7.1)
    b = [slab(3.5, 7.1, -1.3, 0, -.1, 2.95, "#b9a68a"), wedge(3.1, 7.5, -1.7, .5, 2.85, 2.95, 4.1, "#c6c7c4")]
    b += [on(P, 0, 3.6, .15 + .3 * k, .18 + .3 * k, "#a3917a", out=.012) for k in range(9)]
    return b + lit(P, [(1.8, 1.9, 1.75, 2.45, 2)], "#4a403e") + lit(F, [(2.2, 1.4, 1.35, 2.85, 2), (8.4, 1.2, 1.35, 2.85, 2)], "#4a403e")


@patch("244854888", NAD, O23, "the plaster is a pale grey-white; on the first floor one window at the left and a long balcony with brown boards before a wide window at the right, a low wide window in the gable; the ground floor is hidden by shrubs")
def nadrzeczna62a(p):
    anew(p)
    paint(p, "#dcd9cd", plinth="#8d8b86")
    b = lit(F, [(4.9, 1.1, 4.9, 6.3, 2), (8.8, 2.2, 4.4, 6.5, 3), (5.9, .9, 7.1, 7.6, 1), (4.0, 1.5, 1.5, 2.9, 2), (8.8, 1.9, 1.5, 2.9, 3)], "#6a5a50")
    b += [slab(6.9, 11.9, -1.2, 0, 4.15, 4.32, "#a59c80")]
    return b + [on(across(-1.2, 6.9, 11.9), 0, 5.0, y, y + .16, "#6a423b", out=.03) for y in (4.45, 4.7, 4.95, 5.2)] + [on(l, 0, 1.2, y, y + .16, "#6a423b", out=.03) for l in (((6.9, 0), (6.9, -1.2)), ((11.9, -1.2), (11.9, 0))) for y in (4.45, 4.7, 4.95, 5.2)]


@patch("244855468", NAD, A24, "the walls are plastered pale grey, not dark")
def nadrzeczna105(p):
    paint(p, "#bdbab5", trim="#a5a29d")
    repaint_top(p, "#8f9194", "#bdbab5")
    return []


@patch("246795341", NAD, "2024-08", "the side to the lane has a window on each of its three floors and is not blank")
def nadrzeczna98(p):
    side = ((9.3, 4.6), (9.3, 10.1))
    return lit(side, [(2.7, 1.5, y, y + h, 2) for y, h in ((1.0, 1.1), (3.2, 1.5), (5.6, 1.4))], WHITE, out=.03, sill="#b9b6ae")


@patch("244856020", NAD, A24, "a white flat-roofed box of two storeys at the right; the left part is lower and set back, orange-brown boards under a steep green roof")
def nadrzeczna100(p):
    anew(p, eave=3.7)
    p["roof"]["parts"] = [gabled("parallel", 6.9, (0, 4.3, 1.6, 12.6))]
    p["chimneys"] = [dict(t_m=3.3, d_m=6.3, top_m=7.7, size_m=[.7, .6])]
    M = across(1.6, 0, 4.3)
    b = [slab(4.3, 9.5, 0, 12.6, 3.6, 6.35, "#f2f1ee"), slab(4.1, 9.75, -.25, 12.85, 6.35, 6.55, "#4a5a50"), on(M, 0, 4.3, .4, 3.7, "#b6724e", out=.03)]
    b += [on(M, .3 * k + .28, .3 * k + .3, .4, 3.7, "#94573c", out=.04) for k in range(14)]
    return b + lit(F, [(7.4, 2.3, 4.35, 5.6, 2), (7.4, 2.3, 1.75, 2.95, 2)], WHITE) + lit(M, [(2.9, .9, 1.3, 2.5, 1)], WHITE)


@patch("244856030", NAD, A24, "a white wall up to the clipped gable: an arched door of light boards up a flight of steps at the left, an oval window over it, two windows one above the other and a garage at the right", "Biały dom z łukowymi drzwiami i owalnym oknem, ul. Nadrzeczna 109")
def nadrzeczna109(p):
    anew(p)
    paint(p, "#e9e6dd", roof="#7a5a4e")
    p["roof"]["parts"] = [gabled("perpendicular", 9.8, (0, 12.0, 0, 14.05), "half_hip", hip_from=.6, overhang_m=.9)]
    oval = [(3.9 + .62 * c, 7.2 + .4 * s) for c, s in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))]
    b = [face(F, [(3.35, 1.9), (4.45, 1.9), (4.45, 3.6), (4.2, 4.05), (3.9, 4.2), (3.6, 4.05), (3.35, 3.6)], "#a5714a", out=.05), face(F, oval, "#4d3a33", out=.03), face(F, [(3.9 + (x - 3.9) * .8, 7.2 + (y - 7.2) * .75) for x, y in oval], GLASS, out=.05)]
    b += lit(F, [(8.6, 1.3, 2.7, 4.2, 2), (8.6, 1.3, 5.6, 7.1, 2)], "#6a423b") + [on(F, 7.2, 10.1, .02, 1.75, "#5a4034", out=.05)]
    b += [slab(1.6, 5.6, -1.6, 0, -.1, 1.85, "#a09a90"), *(slab(1.6 - .32 * (k + 1), 1.6 - .32 * k, -1.6, -.2, -.1, 1.85 - .3 * (k + 1), "#a09a90") for k in range(5))]
    T = across(-1.55, 1.6, 5.6)
    return b + [on(T, 0, 4.0, y, y + .05, "#2f3033", out=.02) for y in (1.95, 2.7)] + [on(T, .25 * k, .25 * k + .025, 1.85, 2.75, "#2f3033", out=.015) for k in range(17)]


@patch("244856037", NAD, A24, "in the middle the wall runs up without a break into the attic storey with one window; two windows on the ground floor")
def nadrzeczna115(p):
    anew(p)
    wall = "#d5b771"
    b = [slab(2.2, 6.2, 0, 4.2, 3.8, 6.9, wall), slab(1.9, 6.5, -.4, 4.3, 6.9, 7.08, "#72383f")]
    return b + lit(F, [(1.6, 1.6, 1.45, 2.95, 2), (6.4, 1.2, 1.45, 2.95, 2), (4.1, 1.3, 4.9, 6.3, 2)], WHITE)


@patch("244856025", NAD, A24, "on the right a recess with a grey patterned rail runs over a wide window, on the left a single window; small attic windows under the eave and no door in the front")
def nadrzeczna120(p):
    anew(p)
    b = [on(F, 5.0, 9.4, 3.95, 6.35, "#c3c4c6", out=.02), *railing_of(F, 5.0, 9.75, 3.95, .9, "#5a5d60")]
    b += lit(F, [(2.7, 1.7, 4.75, 6.15, 2), (2.7, 1.7, 1.85, 3.25, 2), (7.2, 2.2, 4.0, 6.1, 3), (7.6, 1.8, 1.95, 3.3, 3), (8.0, .8, .35, .75, 1)], WHITE)
    return b + lit(F, [(2.7, .75, 6.45, 6.8, 1), (7.2, .75, 6.45, 6.8, 1)], "#6a6c6e")


@patch("244856023", NAD, A24, "brown panels at the left end beside the window, at the right a room built out with a brown and white balcony on its roof")
def nadrzeczna126(p):
    anew(p)
    b = [on(F, .05, 1.85, 4.35, 5.65, "#a1684c", out=.03), slab(4.7, 9.5, -1.6, 0, -.1, 3.6, "#f2f1ee"), on(across(-1.6, 4.7, 9.5), 0, 4.8, .0, .7, "#96604a", out=.02)]
    b += [slab(4.5, 9.7, -1.8, 0, 3.6, 3.75, "#cfcdc8"), slab(4.5, 9.7, -1.8, -1.7, 3.75, 4.35, "#a1684c"), slab(4.5, 9.7, -1.8, -1.7, 4.4, 4.8, "#e6e4de"), *(slab(t, t + .1, -1.7, 0, 3.75, 4.8, "#a1684c") for t in (4.5, 9.6))]
    return b + lit(F, [(2.8, 1.8, 4.35, 5.65, 2), (2.8, 1.8, 1.5, 2.9, 2), (7.2, 1.8, 4.7, 6.0, 2)], WHITE) + lit(across(-1.6, 4.7, 9.5), [(2.4, 2.4, 1.4, 2.8, 3)], WHITE)


@patch("244856021", NAD, A24, "at the right a white glazed veranda with a balcony on it behind a thin white rail, at the left one window on each floor; a clipped hedge before the whole house")
def nadrzeczna128(p):
    anew(p)
    b = [slab(4.9, 9.2, -1.5, 0, -.1, 3.6, "#eceae4")]
    b += lit(across(-1.5, 4.9, 9.2), [(.55 + 1.07 * k, .95, 1.1, 3.1, 1) for k in range(4)], WHITE) + railing_of(F, 4.9, 9.2, 3.7, 1.5, "#e2dfd6")
    return b + lit(F, [(2.8, 1.5, 4.5, 5.9, 2), (2.8, 1.5, 1.5, 2.9, 2), (7.2, 2.2, 3.75, 5.9, 3)], WHITE)


@patch("244856011", NAD, A24, "cream plaster paler than drawn and a light grey rail along the whole balcony")
def nadrzeczna130(p):
    paint(p, "#e0d6c0")
    repaint_top(p, "#2f3033", "#bfbcb4")
    return []


@patch("244856015", NAD, A24, "two white windows and no door between them in the red boards, under a roof of old grey-brown shingles; before it a hedge with a wire fence")
def nadrzeczna127(p):
    p["front"]["doors"] = []
    moved(p, 0, (1.7, 6.5))
    tint(p, roof="#75695f")
    without(p, lambda b: b["rect_m"][3] < -7 and b["color"] in ("#a5a198", "#b5b1a8"))
    return [slab(-1.2, 9.6, -7.9, -7.2, -.2, 1.25, "#4a6138", top="#577046")]


@patch("244856019", NAD, A24, "two windows side by side in the part built out and one wide window in the wall to the left of it, where a door had been drawn")
def nadrzeczna129(p):
    anew(p, keep=lambda b: b["to_m"] > 4.4 or b["color"] == "#d5be9c")
    b = lit(across(1.6, 0, 3.5), [(2.1, 1.5, 1.25, 2.65, 2)], "#9a5a3f") + lit(across(1.6, 7.6, 11.1), [(1.6, .8, 1.25, 2.65, 1)], "#9a5a3f")
    return b + lit(F, [(4.6, 1.5, 1.25, 2.65, 2), (6.5, 1.5, 1.25, 2.65, 2)], "#9a5a3f")


@patch("246795332", NAD, A24, "pale pebble-dash between upright strips of brown brick; at the right a white room with one wide window and on its roof a balcony with a dark sheet parapet", "Dom w grysie z pasami cegły, ul. Nadrzeczna 142")
def nadrzeczna142(p):
    anew(p)
    paint(p, "#d3cbbf")
    M, brick = across(1.5, 0, 4.7), "#a8765f"
    b = [on(M, 0, .4, .1, 7.2, brick, out=.03), on(M, 3.7, 4.7, .1, 7.2, brick, out=.03), on(F, 4.75, 8.95, .5, 3.75, "#f0eeea", out=.03)]
    b += [slab(4.6, 9.1, -.35, .1, 3.75, 3.9, "#cfcac0"), slab(4.6, 9.1, -.35, -.27, 3.9, 4.8, "#4a4c4e")]
    return b + lit(M, [(2.2, 1.5, 4.6, 6.0, 2), (2.2, 1.5, 1.75, 3.15, 2)], WHITE) + lit(F, [(6.8, 3.0, 1.85, 3.3, 3), (6.8, 2.5, 4.0, 6.1, 3)], WHITE)


@patch("246795311", NAD, A24, "windows in the long red wall to the right of the bay on the first floor, where the wall had been left bare; the ground floor there is behind shrubs and its windows are guessed")
def nadrzeczna139(p):
    return lit(((6.8, 2.0), (12.6, 1.8)), [(1.0, 1.4, 4.2, 5.6, 2), (4.6, 1.1, 4.7, 5.6, 2), (1.0, 1.4, 1.3, 2.7, 2), (4.6, 1.4, 1.3, 2.7, 2)], WHITE, out=.06)


LAZ, KAS, SLO, WYP = "ulica Łazienna", "ulica Kasztanowa", "ulica Słowackiego", "ulica Wypusty"


@patch("250087447", LAZ, J19, "the porch at the left is glazed across its whole width in small white panes under a low gable, a white door beside it, the windows in broad white frames")
def lazienna94(p):
    anew(p, back=-.5)
    tint(p, plinth="#b5743f")
    p["roof"]["parts"] = [p["roof"]["parts"][0]]
    M, G = across(2.2, 0, 9.0), across(0, .3, 3.1)
    b = [slab(.0, 3.5, -.35, 3.4, 2.75, 3.55, "#aa7e55", shape="gable", top="#a9b0b3")]
    b += lit(G, [(1.4, 2.45, 1.05, 2.35, 5)], WHITE, wide=.06) + [on(G, .2, 2.6, 1.68, 1.73, WHITE, out=.09)]
    return b + lit(M, [(4.75, .95, 1.15, 2.45, 2), (6.8, .95, 1.15, 2.45, 2)], WHITE, case="#f1efe8", wide=.14) + leaf(M, 3.6, .8, .45, 2.5, "#e9e6de", None, ((.2, .8, .5, .92),))


@patch("250085204", LAZ, A24, "the roof is of nearly black tiles, not brown")
def lazienna67(p):
    tint(p, roof="#454346", chimney="#5a5654")
    return []


@patch("250086960", LAZ, J19, "two rows of windows, not three; the room pushed forward at the right is one storey high and carries the timber loggia with its screen of slats; a big thuja hides the rest")
def lazienna92(p):
    p["storeys"], p["plinth_m"] = [dict(sill_m=s, height_m=1.45, width_m=1.5, bays_t_m=[1.6]) for s in (2.4, 5.4)], .6
    without(p, lambda b: b["rect_m"][3] < .2 and b["color"] == "#4d5a62" or b["color"] == "#593c32" and b["to_m"] < 3)
    for b in p["blocks"]:
        if b["rect_m"][2] < -1.3 and b["rect_m"][3] > -1.45:
            low = b["from_m"] < 1
            b["from_m"], b["to_m"] = (b["from_m"] if low else round(b["from_m"] - 1.4, 3)), round(b["to_m"] - 1.4, 3)
    return lit(across(2.4, 0, 3.0), [(1.5, .8, 7.6, 8.0, 1)], "#6a4c3e") + lit(F, [(4.0, 1.2, 5.4, 6.85, 2), (4.0, 1.2, 2.4, 3.85, 2)], "#593c32")


@patch("250086548", LAZ, A24, "the brown eave goes round the tall left part only and does not run on past the right-hand one")
def lazienna74(p):
    for b in p["blocks"]:
        if b["color"] == "#c7a270":
            b["rect_m"] = [-.35, 5.0, -1.0, 0]
    return []


def two_heights(p, low, high, front, body, ridge):
    """The part of the house nearer the street ends lower than the body behind it: a low annex over the first, the roof over the second only."""
    t0, t1, d0, d1 = front
    p["eave_m"] = high
    p["annexes"] = [q for q in p.get("annexes") or []] + [dict(rect_m=[t0 - .3 if t0 < .1 else t0, t1 + .3 if t1 > body[1] - .1 else t1, d0 - .3, d1], height_m=low)]
    p["roof"]["parts"] = [gabled("parallel", ridge, body)]


@patch("250086546", LAZ, J19, "the white part built out towards the street is lower than the house behind it, by a storey; its windows are white and of two lights", "Biały bliźniak z niższą częścią od ulicy, ul. Łazienna 76")
def lazienna76(p):
    p["storeys"] = []
    without(p, lambda b: b["rect_m"][3] < 4 and b["rect_m"][2] > -1)
    M = across(3.76, 0, 3.5)
    two_heights(p, 6.3, 8.6, (3.47, 8.1, 0, 3.76), (0, 8.1, 3.76, 12.9), 9.5)
    b = lit(M, [(1.8, 1.4, y, y + 1.3, 2) for y in (1.0, 3.8, 6.5)], WHITE) + lit(F, [(6.2, 1.8, y, y + 1.35, 2) for y in (.95, 3.8)], "#a9927f")
    return b + [slab(3.35, 8.2, -.12, 3.8, 6.3, 6.45, "#4a4644")]


@patch("250086542", LAZ, A24, "one long roof of moss-grown tiles covers the terrace along the whole first floor, with dark rails and flower boxes; below it a white room at the right and a covered seat at the left", "Dom z długim zadaszonym tarasem, ul. Łazienna 68")
def lazienna68(p):
    p["storeys"] = []
    without(p, lambda b: b["rect_m"][3] < 4 and b["rect_m"][2] > -2)
    dark = "#4d3d35"
    M = across(3.0, 0, 3.8)
    two_heights(p, 5.0, 8.0, (3.8, 8.2, 0, 2.98), (0, 8.2, 2.98, 13.0), 9.0)
    b = [wedge(-.4, 8.5, -.5, 3.0, 7.0, 7.1, 8.1, "#8a6b45"), slab(-.1, 8.3, -.25, 3.0, 4.95, 5.1, "#c9c4b8"), *(slab(t, t + .14, -.2, -.06, 0 if t < 3 else 5.1, 7.05, dark) for t in (-.1, 4.0, 8.15))]
    T = across(-.2, -.1, 8.3)
    b += [on(T, 0, 8.4, y, y + .06, dark, out=.02) for y in (5.25, 6.0)] + [on(T, .28 * k, .28 * k + .03, 5.1, 6.05, dark, out=.015) for k in range(31)] + [on(T, .3 + 1.7 * k, 1.7 + 1.7 * k, 5.95, 6.25, c, out=.14) for k, c in enumerate(("#8a4a55", "#6c8048", "#a05a64", "#6c8048", "#8a4a55"))]
    b += lit(M, [(1.9, 1.9, 2.9, 4.6, 3), (1.9, 1.9, 5.3, 6.9, 2)], "#5a463c") + lit(M, [(1.9, 1.9, .8, 2.1, 2)], "#5a463c", out=.09) + lit(across(3.0, 3.8, 8.2), [(2.2, 2.2, 5.1, 6.9, 3)], "#5a463c")
    return b + lit(F, [(6.1, 1.9, 2.9, 4.4, 2), (6.1, 1.6, .8, 2.0, 2)], WHITE)


@patch("250086555", LAZ, A24, "white plaster, a single slab over the whole ground floor of windows and no balconies on the second floor; brown shutter frames beside the upper left window")
def lazienna64(p):
    without(p, lambda b: b["rect_m"][2] < -.5 and b["color"] in ("#c9c4b8", "#5a453f"))
    paint(p, "#e8e6e1", trim="#e8e6e1")
    repaint_top(p, "#dcd8cd", "#e8e6e1")
    return [slab(2.9, 8.0, -1.3, 0, 5.65, 5.8, "#8d6a5c"), slab(3.0, 8.0, -1.2, 0, 2.75, 2.9, "#c9c4b8"), *(slab(t, t + .1, -1.2, -1.1, 2.9, 5.65, "#8d7468") for t in (3.0, 7.85))]


@patch("250081579", LAZ, A24, "the whole house is plastered white, not mustard")
def lazienna60(p):
    paint(p, "#edebe6", trim="#edebe6", plinth="#d8d4cc")
    return []


@patch("250085196", LAZ, A24, "a pale grey-pink plaster over a ground floor of dusty rose")
def lazienna43(p):
    repaint_top(p, "#c49a88", "#cfc4bf")
    paint(p, "#cfc4bf", trim="#cfc4bf", plinth="#c08d86")
    return []


@patch("250081603", LAZ, A24, "the upper floor has two windows and no balconies; the lower floors stand forward below a ledge")
def lazienna41(p):
    without(p, lambda b: b["rect_m"][2] < -.5 and b["color"] in ("#c9c4b8", "#5a453f"))
    return [slab(-.05, 9.35, -.12, 1.5, 5.75, 5.92, "#8f9395")]


@patch("250081576", LAZ, A24, "a balcony with a plain dark rail along the whole width of the upper floor; at the right a flight of steps leads up to the door under it")
def lazienna37(p):
    without(p, lambda b: b["color"] in ("#c9c4b8", "#5a453f"))
    p["storeys"] = [dict(p["storeys"][0], bays_t_m=[2.2]), p["storeys"][1]]
    R = across(1.4, 4.4, 8.8)
    b = railing_of(F, -.05, 8.8, 5.75, 1.0, "#5a453f") + leaf(R, 1.9, .95, 2.65, 4.75, "#6a4c3e", WHITE, ((.2, .8, .5, .92),)) + lit(R, [(3.3, .8, 3.2, 4.6, 1)], WHITE)
    return b + [slab(5.2, 7.2, -.1, 1.4, 2.45, 2.6, "#a59c94"), *(slab(7.2 + .28 * k, 7.48 + .28 * k, -.1, 1.0, -.1, 2.35 - .4 * k, "#a59c94") for k in range(6))]


@patch("250080507", LAZ, A24, "a pale plastered front with piers between the bays, a barred window, grey doors and a dark opening, all under old waved sheet; the left end is lower")
def lazienna32(p):
    p.pop("walls", None)
    p["storeys"] = []
    without(p, lambda b: b["rect_m"][3] < 1.6 and b.get("shape") != "bush")
    paint(p, "#d6ccbb", trim="#c5bba9", plinth="#a59c8e")
    p["roof"]["parts"] = [gabled("parallel", 7.19, (5.4, 24.7, 1.3, 12.7)), gabled("parallel", 5.6, (0, 5.4, 1.4, 12.7))]
    M = across(1.35, 0, 24.7)
    b = [on(M, t - .28, t + .28, 0, 3.4, "#b5a998", out=.09) for t in (9.4, 11.9, 14.0, 16.6, 19.0, 21.6)]
    b += lit(M, [(10.65, 1.4, 1.1, 2.9, 2), (17.8, 1.5, .9, 2.7, 2), (20.3, 1.3, 1.1, 2.7, 2)], "#4a4a48", glass="#3f454a") + [on(M, 10.0 + .2 * k, 10.03 + .2 * k, 1.1, 2.9, "#5a5a58", out=.1) for k in range(7)]
    return b + [on(M, 14.35, 16.3, .02, 2.9, "#8a8f8c", out=.05), on(M, 15.3, 15.35, .02, 2.9, "#6a6f6c", out=.065)]


@patch("250080264", LAZ, S24, "a hipped roof the colour of straw over white siding; in the middle a room built out between brick piers with one long window, over it a balcony with a wrought brown rail and a wide dormer", "Biały dom pod słomkowym dachem, ul. Łazienna 2")
def lazienna2(p):
    anew(p, eave=3.7)
    paint(p, "#eae6da", trim="#cfc9b8", roof="#b09b74")
    p["roof"]["parts"] = [gabled("parallel", 7.3, (0, 10, 0, 8.8), "hip"), gabled("perpendicular", 6.2, (3.4, 8.1, 8.8, 11.6))]
    G, brick = across(-1.3, 2.3, 6.4), "#8f5a48"
    b = [slab(2.3, 6.4, -1.3, 0, -.1, 3.35, "#eae6da"), slab(2.15, 6.55, -1.5, 0, 3.35, 3.55, "#d9d3c4"), slab(2.6, 6.3, .6, 5.0, 3.6, 6.0, "#e4dfd2"), slab(2.2, 6.7, .1, 5.2, 5.95, 7.1, "#e4dfd2", shape="gable", top="#b09b74")]
    b += [on(G, a, a + .5, -.05, 3.35, brick, out=.03) for a in (0, 3.6)] + [on(G, .5, 3.6, 2.75, 3.35, brick, out=.03)] + lit(G, [(2.05, 3.0, 1.45, 2.7, 4)], "#6a4a3a", glass="#a59880")
    b += lit(across(.6, 2.6, 6.3), [(1.85, 2.6, 3.8, 5.7, 3)], WHITE) + railing_of(F, 2.3, 6.4, 3.6, 1.45, "#6b4a35")
    return b + lit(F, [(1.2, 1.1, 1.3, 2.7, 2), (8.2, 1.1, 1.3, 2.7, 2)], WHITE)


@patch("247402155", KAS, A24, "the middle is a porch with a row of white-curtained windows under a pent roof, above it a broad dormer of three windows under a hipped roof; brown tiles with clipped gables")
def kasztanowa10(p):
    keep = [b for b in p["blocks"] if b["rect_m"][3] < -3]
    anew(p)
    p["blocks"] = keep
    wall, roof, frame = "#9a6a45", "#6d5650", "#e2dccf"
    paint(p, wall, roof=roof, trim="#7a5439")
    p["roof"]["parts"] = [gabled("parallel", 7.4, (1.5, 12.5, 1.5, 11.5), "half_hip", hip_from=.6)]
    M, G = across(1.5, 1.5, 12.5), across(0, 5.1, 8.9)
    b = [wedge(4.8, 9.2, -.4, 2.2, 3.0, 3.05, 3.9, roof), slab(5.2, 8.8, 2.0, 6.0, 3.7, 5.75, wall), slab(4.8, 9.2, 1.6, 6.4, 5.7, 7.0, wall, shape="gable", top=roof)]
    b += lit(across(2.0, 5.2, 8.8), [(t, .9, 4.0, 5.4, 2) for t in (.75, 1.8, 2.85)], frame) + lit(G, [(.85, 1.2, 1.2, 2.7, 2), (2.95, 1.2, 1.2, 2.7, 2)], frame) + leaf(G, 1.9, .75, .4, 2.6, "#6a4a38", None, ((.2, .8, .45, .92),))
    return b + lit(M, [(1.8, 1.0, 1.2, 2.6, 2), (9.2, 1.0, 1.2, 2.6, 2)], frame)


@patch("247402138", KAS, "2024-09", "pale cream plaster, not yellow; a steep red tiled roof and in it one narrow dormer with a glazed door at the party wall, no terrace", "Kremowy bliźniak pod czerwoną dachówką, ul. Kasztanowa 1")
def kasztanowa1(p):
    wall = "#e4dfd3"
    without(p, lambda b: b["color"] == "#b35f53" or b["color"] == "#e8d493" or b["rect_m"][3] < 2.6 and b["to_m"] > 3.4 and b.get("shape") != "bush")
    paint(p, wall, trim="#cfc9bc", plinth="#a59c90", roof="#b0604e")
    p["eave_m"] = 3.6
    p["roof"]["parts"] = [gabled("parallel", 7.2, (0, 8.3, 0, 11.4), "gable")]
    return [slab(5.8, 8.3, 1.2, 5.2, 3.5, 6.3, wall), slab(5.5, 8.35, .8, 5.4, 6.3, 6.45, "#7a5648"), *lit(across(1.2, 5.8, 8.3), [(1.25, 1.3, 3.9, 5.8, 2)], WHITE)]


@patch("247402171", KAS, A24, "through the trees: a room built out at the right with one broad window of four lights and a balcony on its roof, the door to the left of it")
def kasztanowa18(p):
    p["front"] = dict(doors=[dict(t_m=4.7, width_m=1.0, height_m=2.2, steps=2)])
    moved(p, 0, (1.8,))
    without(p, lambda b: -1.9 < b["rect_m"][2] and b["rect_m"][3] < .3 and b.get("shape") != "bush")
    G = across(-1.0, 5.8, 9.9)
    b = [slab(5.8, 9.9, -1.0, 0, -.1, 3.1, "#dedbd2"), *lit(G, [(2.05, 3.1, 1.2, 2.65, 4)], "#e9e2d2")]
    return b + railing_of(F, 5.8, 9.9, 3.25, 1.05, "#4a4a48")


@patch("247403349", KAS, A24, "the plaster is a pale blue-grey, not cream")
def kasztanowa22(p):
    paint(p, "#bfc9cc", trim="#a9b3b7")
    return []


@patch("247403342", KAS, A24, "the plaster is a pale salmon, not a strong orange-brown; most of the front stands behind tall thujas")
def kasztanowa22b(p):
    paint(p, "#dfb59c", trim="#c49a82")
    repaint_top(p, "#ad7658", "#c49a82")
    return []


@patch("247403351", KAS, A24, "dusty rose plaster: at the left a recess with a dark balcony on each floor under a sheet awning, at the right one white window on each floor", "Różowa połowa bliźniaka, ul. Kasztanowa 24c")
def kasztanowa24c(p):
    anew(p)
    paint(p, "#b98f8b", trim="#a87f7b")
    b = [on(F, .15, 4.1, 1.0, 3.7, "#a98480", out=.02), on(F, .15, 4.1, 4.1, 6.6, "#a98480", out=.02), *railing_of(F, .1, 4.1, 3.95, 1.1, "#4a4a4a"), wedge(-.1, 4.3, -1.3, 0, 6.35, 6.4, 6.8, "#6b5a58")]
    return b + lit(F, [(2.0, 2.1, 1.35, 3.1, 3), (2.0, 2.1, 4.0, 6.0, 3), (6.3, 1.9, 1.75, 3.1, 2), (6.3, 1.9, 4.6, 5.95, 2)], WHITE)


@patch("247402136", KAS, A24, "a white cube under a low hipped roof with a deep brown eave, two windows on the first floor; a row of tall thujas before it, two of them withered", "Biały dom za tujami, ul. Kasztanowa 27a")
def kasztanowa27a(p):
    anew(p, eave=7.8)
    paint(p, "#eeece7", trim="#dedbd4", roof="#5a4740")
    without(p, lambda b: b.get("shape") == "bush")
    p["roof"]["parts"] = [gabled("parallel", 9.15, (1.45, 10.6, 0, 9.0), "hip", overhang_m=.6)]
    p["annexes"] = [dict(rect_m=[-.3, 1.4, 7.9, 12.9], height_m=6.8), dict(rect_m=[1.4, 8.2, 9.0, 12.9], height_m=6.8)]        # the lower back: GUGiK surface model of 2025
    b = lit(F, [(4.9, 1.6, 4.75, 6.1, 2), (8.5, 1.6, 4.75, 6.1, 2), (4.9, 1.6, 1.6, 3.0, 2), (8.5, 1.6, 1.6, 3.0, 2)], WHITE)
    for t, high, green in ((1.9, 5.2, "#4e7440"), (3.7, 4.9, "#a0694a"), (5.3, 5.3, "#4e7440"), (7.0, 5.0, "#a0694a"), (8.4, 5.4, "#4e7440"), (10.4, 5.6, "#446a3a")):
        b.append(slab(t - .55, t + .55, -4.5, -3.4, -1.2, high - .4, green, shape="sphere"))
    return b


@patch("247403329", KAS, A24, "a wide low dormer of four lights in the middle of a brown roof, two windows below it and no door in the front")
def kasztanowa44(p):
    p["front"]["doors"] = []
    tint(p, roof="#75645e")
    wall = "#dcc58a"
    b = [slab(3.4, 8.2, .7, 4.6, 4.2, 6.6, wall), slab(3.1, 8.5, .25, 4.9, 6.6, 6.78, "#5a4a45")]
    return b + lit(across(.7, 3.4, 8.2), [(2.4, 3.4, 5.0, 6.15, 4)], WHITE)


@patch("440049877", SLO, A24, "an unfinished house of bare sand-lime and red brick: empty openings without glass, bare concrete slabs of two balconies, grey blocks round three small openings under the eave and a grey foot", "Dom w stanie surowym, ul. Słowackiego 44")
def slowackiego44(p):
    anew(p)
    brick, dark, concrete = "#a88a72", "#2f2a27", "#b1aca3"
    paint(p, brick, trim=brick, plinth="#a9a59c", chimney="#8d8a85")
    p["walls"] = "brick"
    b = [on(F, 0, 10.1, 7.05, 8.6, "#b7b4ae", out=.03), on(F, 0, 10.1, .0, 1.35, "#a9a59c", out=.03)]
    for t, w, y0, y1 in ((3.2, 1.45, 2.45, 3.9), (3.2, 1.45, 5.3, 6.75), (3.2, 1.0, 7.4, 7.95), (4.5, .75, 7.4, 7.95), (7.9, 1.0, 7.4, 7.95), (8.1, 3.1, 1.4, 4.0), (8.1, 3.1, 4.55, 7.0)):
        b.append(on(F, t - w / 2, t + w / 2, y0, y1, dark, out=.05))
    b += [on(F, 8.1 - .35, 8.1 + .1, y, y + 2.45, "#8f7460", out=.07) for y in (1.4, 4.55)] + [slab(6.4, 9.8, -1.1, 0, y, y + .16, concrete) for y in (1.25, 4.35)]
    return b + [slab(6.4, 9.8, -1.1, -1.0, y, y + .75, concrete) for y in (1.4, 4.5)]


@patch("440050090", SLO, A24, "a steep roof of grey tiles comes down low over the white brick front; at the left rises a narrow part in brown boards with two windows, a balcony and a roof of one slope that ends in a point", "Dom z drewnianą wieżyczką i stromym dachem, ul. Słowackiego 33b")
def slowackiego33b(p):
    keep = [b for b in p["blocks"] if b["rect_m"][3] < -8]
    anew(p)
    p["blocks"] = keep
    wall, roof, wood = "#e2dfd8", "#63696d", "#5e4034"
    paint(p, wall, roof=roof)
    p["eave_m"] = 2.3
    p["roof"]["parts"] = [gabled("parallel", 7.6, (2.8, 8.6, 0, 14.1)), gabled("parallel", 7.5, (0, 2.8, 2.7, 14.1))]
    L = across(2.6, 0, 2.9)
    b = [slab(0, 2.8, 2.65, 7.5, 2.2, 4.0, wall)]
    b += [slab(.0, 2.8, 2.5, 7.5, 3.9, 6.5, wood), wedge(-.35, 3.1, 1.9, 7.6, 6.4, 8.7, 7.0, wood, axis="t", top=roof), on(L, 0, 2.8, 3.0, 6.5, wood, out=.12)]
    b += lit(L, [(.75, .85, 4.1, 5.7, 1), (1.95, .85, 4.1, 5.7, 1)], WHITE, out=.14) + [on(across(1.7, 0, 2.8), 0, 2.8, y, y + .2, "#6b4a3b", out=.04) for y in (2.95, 3.25, 3.55)] + [slab(0, 2.8, 1.7, 2.6, 2.72, 2.88, "#8d8a84")]
    return b + [on(F, 4.0 + .02, 5.4, .9, 1.9, WHITE, out=.05), on(F, 4.1, 5.3, 1.0, 1.8, GLASS, out=.07), slab(3.4, 4.1, 4.6, 5.2, 7.0, 8.4, "#a59a8d")]


@patch("440049680", SLO, A24, "nearly black tiles; the room built out has one ordinary white window near its left end and the wall to the right of it another")
def slowackiego36(p):
    p["storeys"] = []
    tint(p, roof="#4b474a")
    repaint_top(p, "#6a473d", "#4b474a")
    without(p, lambda b: b["rect_m"][3] < .1 and b["rect_m"][2] > -1 and b["color"] in ("#f1efe8", "#4d5a62"))
    return lit(F, [(3.9, 1.4, 1.35, 2.85, 2)], WHITE, out=.03) + lit(across(2.3, 6.5, 9.1), [(1.4, 1.3, 1.35, 2.85, 2)], WHITE)


@patch("440049987", SLO, A24, "white plaster on a brown foot under a red-brown hipped roof, one window on each floor at the right and small attic windows; a tree hides the left half", "Biały dom na brązowym cokole, ul. Słowackiego 29")
def slowackiego29(p):
    anew(p, keep=lambda b: b["color"] in ("#5f4438", "#b5a58d"))
    paint(p, "#eae6dc", trim="#eae6dc", plinth="#7f5a4e", roof="#95604f")
    M = across(2.4, 5.0, 9.2)
    b = [on(F, 0, 5.0, -.05, 1.5, "#7f5a4e", out=.03), on(M, 0, 4.2, -.05, 1.5, "#7f5a4e", out=.03)]
    b += lit(M, [(2.1, 1.4, 2.4, 3.8, 2), (2.1, 1.4, 5.1, 6.5, 2)], WHITE) + lit(F, [(2.6, 2.2, 5.0, 7.0, 3), (2.6, 2.2, 2.0, 4.0, 3)], WHITE)
    return b + lit(M, [(2.1, .8, 7.6, 7.95, 1)], "#5a4a42") + lit(F, [(2.6, .8, 7.6, 7.95, 1)], "#5a4a42")


@patch("440050006", SLO, J19, "a white wall under a plain green tiled roof with two small roof windows; no timber dormer", "Biały dom pod zielonym dachem, ul. Słowackiego 32")
def slowackiego32(p):
    anew(p, keep=lambda b: b["rect_m"][0] > 10.9)
    paint(p, "#eceae2", trim="#eceae2", roof="#4c6353")
    k = (7.4 - 4.0) / 3.8
    b = [wedge(t, t + .75, 1.3, 2.3, 5.0, 4.0 + 1.3 * k + .1, 4.0 + 2.3 * k + .1, "#5a666e") for t in (4.6, 7.3)]
    return b + lit(F, [(5.0, 1.7, 1.5, 2.8, 3), (8.8, 1.5, 1.5, 2.8, 2)], WHITE) + leaf(F, 2.9, .95, .5, 2.65, "#dfdcd2", WHITE, ((.2, .8, .5, .9),))


@patch("440049932", SLO, J19, "the end to the street has no balconies: two windows on each floor and small ones under the eave; a balcony hangs on the left side")
def slowackiego19a(p):
    anew(p)
    b = lit(F, [(2.4, 1.9, 2.35, 3.75, 3), (5.9, 1.5, 2.35, 3.75, 2), (2.4, 1.9, 5.15, 6.55, 3), (5.9, 1.5, 5.15, 6.55, 2)], WHITE) + lit(F, [(2.4, 1.0, 7.5, 7.9, 1), (5.9, 1.0, 7.5, 7.9, 1)], "#6a665e")
    side = ((0, 9.1), (0, 0))
    return b + railing_of(side, 4.6, 7.6, 4.75, 1.1, "#6b6d6e") + lit(side, [(5.6, .95, 4.8, 6.9, 1)], WHITE)


@patch("440049638", SLO, J19, "the tall hedge begins only at the right half; at the left the house is open to the street over a low green fence, with a white door in the part built out")
def slowackiego17(p):
    without(p, lambda b: b["color"] == "#446a3a")
    b = [slab(6.4, 14.5, -4.4, -3.2, -.1, 2.5, "#3f5f36", top="#4b6d40")]
    fence = across(-3.8, -4.0, 6.3)
    b += [on(fence, 0, 10.3, y, y + .05, "#3f6b4f", out=.02) for y in (.15, .95)] + [on(fence, .2 * k, .2 * k + .04, .05, 1.0, "#3f6b4f", out=.015) for k in range(51)]
    without(p, lambda b: b["rect_m"][3] < .1 and b["rect_m"][2] > -.2 and b["color"] in ("#f1efe8", "#4d5a62") and b["to_m"] < 3.6)
    return b + leaf(F, 5.4, 1.0, .5, 2.75, "#e9e6dc", WHITE, ((.15, .85, .15, .92),)) + lit(F, [(4.15, .8, 1.4, 2.7, 1)], WHITE)


@patch("440049828", SLO, A24, "a dark grey tiled roof over walls of a grey-green shade")
def slowackiego14(p):
    paint(p, "#c0bba3", trim="#c0bba3", roof="#5a5c5e")
    repaint_top(p, "#b5aa84", "#c0bba3")
    repaint_top(p, "#5f4a40", "#5a5c5e")
    return []


@patch("439564820", SLO, A24, "whitish pebble-dash with white frames, on the ground floor two broad windows of three lights side by side")
def slowackiego11(p):
    wall = "#dcd8ce"
    paint(p, wall, trim=wall)
    repaint_top(p, "#857c6e", "#cfcabf")
    repaint_top(p, "#764f3e", WHITE)
    without(p, lambda b: b["to_m"] < 3.2 and b["rect_m"][2] > -.5 and b["color"] in (WHITE, "#f1efe8", "#4d5a62"))
    return lit(across(-.3, 0, 6.7), [(1.95, 2.0, 1.3, 2.75, 3), (4.75, 2.0, 1.3, 2.75, 3)], WHITE)


@patch("440049661", SLO, J19, "sand-coloured roughcast, not grey: the room built out has two broad windows of four white lights each and a terrace with an iron rail on its roof, a smaller window in the wall to the left; no door", "Dom z wielkimi białymi oknami, ul. Słowackiego 34")
def slowackiego34(p):
    keep = [b for b in p["blocks"] if b["rect_m"][3] < -5 or b.get("shape") == "bush" or b["to_m"] > 6.0 and b["rect_m"][2] > -.3]
    p["storeys"], wall = [], "#bdae96"
    p["blocks"] = [b for b in keep if b.get("shape") != "bush"]
    repaint_top(p, "#8f8a80", wall)
    paint(p, wall, trim=wall, plinth="#c5bba8")
    G = across(-2.6, 2.8, 9.7)
    b = [slab(2.8, 9.7, -2.6, 0, -.1, 4.75, wall), slab(2.55, 9.95, -2.9, 0, 4.75, 4.92, "#7d6a5e"), *railing_of(across(-.2, 2.8, 9.7), 0, 6.9, 5.0, 2.3, "#4a4644")]
    b += lit(G, [(1.55, 2.3, 1.95, 4.35, 4), (5.05, 2.5, 1.95, 4.35, 4)], WHITE, glass="#a9aca8", sill="#d9d4c8") + [on(G, 3.15 + .3 * k, 3.25 + .3 * k, 0, 4.75, "#a39d92", out=.12) for k in range(2)]
    return b + lit(F, [(1.4, 1.5, 2.0, 3.4, 3)], WHITE)


@patch("439564672", SLO, A24, "a pale plastered house of three rows of windows under a red hipped roof, a wide window at the left and two narrow ones close together at the right; no coloured panels")
def slowackiego1(p):
    anew(p)
    paint(p, "#e8ded6", trim="#e8ded6", roof="#b5483f")
    return lit(F, [(4.2, 1.5, 2.4, 3.6, 3), (7.0, .7, 2.4, 3.6, 1), (7.95, .7, 2.4, 3.6, 1), (4.2, 1.0, 5.1, 6.1, 1), (7.0, .7, 4.9, 6.1, 1), (7.95, .7, 4.9, 6.1, 1), (4.3, .9, 7.0, 7.6, 1), (7.3, .9, 7.0, 7.6, 1)], WHITE)


@patch("1085184698", WYP, A24, "the gable end to the street has a column of three balconies with arched rails in the middle, glazed doors behind them and a window on either side; brown sheet under the gable", "Dom gościnny z łukowymi balkonami, ul. Wypusty 45")
def wypusty45(p):
    anew(p)
    b = [on(F, 8.5, 21.4, 0, .9, "#77797c", out=.02)]
    for y in (1.0, 3.95, 6.9):
        b += lit(F, [(11.4, 1.3, y + .5, y + 1.95, 2), (14.6, 2.6, y - .05, y + 2.1, 3), (18.0, 1.3, y + .5, y + 1.95, 2)], "#5a463e")
        b += railing_of(F, 12.4, 16.9, y, 1.2, "#3f3a38") if y > 2 else []
    return b + lit(F, [(13.6, 1.0, 9.9, 11.1, 1), (15.8, 1.0, 9.9, 11.1, 1)], "#5a463e")


@patch("440049956", WYP, A24, "a white house under a steep roof of nearly black tiles with a small roof window: a dark door under a little gabled hood in the middle, a dark window on either side and a garage in brown cladding at the right; the fence is of level brown boards", "Biały dom pod czarną dachówką, ul. Wypusty 60")
def wypusty60(p):
    keep = lambda b: False  # noqa: E731
    anew(p, keep=keep)
    paint(p, "#eceae5", trim="#eceae5", roof="#434548")
    p["annexes"] = []
    without(p, lambda b: b["color"] in ("#e8e6e0", "#9a5e4d"))
    p["eave_m"] = 3.6
    M, k = across(1.6, 0, 7.7), 5.2 / 5.85
    p["roof"]["parts"] = [gabled("parallel", 8.8, (0, 11.7, 1.6, 13.3), overhang_m=.5)]
    b = [slab(7.7, 11.7, 0, 1.7, -.1, 3.15, "#5a443b"), wedge(7.5, 11.95, -.4, 3.4, 3.1, 3.15, 5.2, "#434548"), on(across(0, 7.7, 11.7), .7, 3.3, .05, 2.35, "#5f6468", out=.04)]
    b += [slab(3.6, 6.4, .4, 1.9, 3.1, 4.3, "#eceae5", shape="gable", top="#434548"), *(slab(t, t + .12, .5, .62, 0, 3.15, "#4a382f") for t in (3.85, 6.05)), wedge(6.7, 7.4, 3.6, 4.6, 5.2, 3.6 + 2.0 * k + .12, 3.6 + 3.0 * k + .12, "#5a666e")]
    b += leaf(M, 5.0, 1.0, .15, 2.3, "#34373a", "#34373a", ((.6, .85, .1, .92),)) + lit(M, [(2.2, 2.1, 1.0, 2.3, 2), (6.9, .8, .9, 2.3, 1)], "#34373a")
    f = across(-6.8, -.5, 11.9)
    return b + [on(f, 0, 12.4, y, y + .2, "#5a433a", out=.03) for y in (.15, .42, .69, .96, 1.23)] + [on(f, s - .05, s + .05, 0, 1.5, "#3f3431", out=.05) for s in (.05, 3.1, 6.2, 9.3, 12.35)]


@patch("439564941", WYP, A24, "the walls are plastered a pale grey-white above a red-brown foot, not ochre")
def wypusty32(p):
    paint(p, "#dbd6cd", trim="#dbd6cd")
    repaint_top(p, "#cdb591", "#dbd6cd")
    return []


@patch("439564857", WYP, A24, "no balconies in the front: two broad windows on each floor and three small ones under the eave; the plaster is a pale grey")
def wypusty22(p):
    anew(p, keep=lambda b: b["to_m"] > 9)
    paint(p, "#cfd1d1", trim="#cfd1d1", roof="#96685a")
    b = [on(F, 0, 9.0, 0, 1.3, "#a5847a", out=.02)] + lit(F, [(2.7, 2.2, 2.4, 3.8, 3), (7.3, 1.6, 2.4, 3.8, 2), (2.7, 2.2, 5.2, 6.6, 3), (7.3, 1.6, 5.2, 6.6, 2)], WHITE)
    return b + lit(F, [(t, .9, 7.45, 7.95, 1) for t in (2.7, 4.9, 7.3)], "#6a5a54")


@patch("439564949", WYP, A24, "a paler, sandy beige; the door stands in the middle under the balcony at the top of a flight of steps with an iron rail")
def wypusty20(p):
    paint(p, "#d3c5ae", trim="#d3c5ae", plinth="#8f7f70")
    repaint_top(p, "#cdb591", "#d3c5ae")
    M = across(1.4, 0, 9.0)
    b = leaf(M, 4.95, .95, 1.75, 3.9, "#5a4038", None, ((.25, .75, .5, .9),)) + [slab(4.3, 5.8, .1, 1.4, -.1, 1.7, "#a59a8c")]
    return b + [slab(4.3 - .3 * (k + 1), 4.3 - .3 * k, .1, 1.3, -.1, 1.7 - .24 * (k + 1), "#a59a8c") for k in range(6)]


@patch("439564927", WYP, A24, "the windows of the white half are brown, and the balcony before the upper ones has a parapet of crossed brown boards")
def wypusty18(p):
    repaint_top(p, "#f1efe8", "#5a3f35")
    without(p, lambda b: b["color"] == "#34363a")
    A = across(.1, 0, 4.2)
    b = [on(A, 0, 4.2, y, y + .1, "#5f4034", out=.04) for y in (4.85, 5.65)] + [on(A, 1.05 * k, 1.05 * k + .08, 4.8, 5.7, "#5f4034", out=.03) for k in range(5)]
    for k in range(4):
        s = 1.05 * k + .08
        b += [face(A, q, "#5f4034", out=.025) for q in ([(s, 4.95), (s + .1, 4.95), (s + .97, 5.65), (s + .87, 5.65)], [(s + .87, 4.95), (s + .97, 4.95), (s + .1, 5.65), (s, 5.65)])]
    return b


@patch("439564817", WYP, A24, "a steep dark sheet roof without a row of windows in it, over a white wall with a pale lilac band; two windows")
def wypusty12(p):
    anew(p, keep=lambda b: b["color"] == "#865f46")
    paint(p, "#e3e3e7", trim="#e3e3e7", roof="#4f565c")
    return [on(F, 0, 9.0, .5, 1.5, "#c5c5cf", out=.02), on(F, 0, 9.0, 1.9, 2.3, "#cfcfd8", out=.02), *lit(F, [(3.5, 1.5, 1.5, 2.75, 2), (7.5, 1.4, 1.5, 2.75, 2)], WHITE)]


@patch("439564933", WYP, A24, "old roughcast of a grey-brown shade, not a warm brown")
def wypusty8(p):
    old = p["colors"]["wall"]
    paint(p, "#a89e90", trim="#a89e90")
    repaint_top(p, old, "#a89e90")
    return []


@patch("439564891", WYP, A24, "grey-brown roughcast; the balcony lies at the left, on the roof of the room built out with its wide window of four lights, and the other windows are at the right, not the other way round")
def wypusty6(p):
    anew(p)
    paint(p, "#a1988b", trim="#a1988b")
    p["annexes"] = [dict(rect_m=[-.3, 4.7, -.3, 1.5], height_m=3.75), dict(rect_m=[4.4, 9.6, -.3, 1.5], height_m=.2)]
    M = across(1.5, 0, 9.3)
    b = [slab(-.1, 5.0, -.35, 1.6, 3.7, 3.88, "#6d6259"), *railing_of(F, 0, 4.7, 3.95, .3, "#5b5d5e")]
    b += lit(F, [(2.4, 3.2, 1.75, 3.3, 4)], WHITE) + lit(M, [(2.6, 2.3, 4.2, 6.1, 3), (7.2, 1.7, 4.7, 6.1, 2), (7.3, 1.5, 1.8, 3.2, 2)], WHITE) + leaf(M, 5.6, .9, .3, 2.5, "#d8d3c8", WHITE, ((.2, .8, .5, .92),))
    return b + [on(M, 0, 9.3, y, y + .06, "#8f8678", out=.02) for y in (4.4, 6.5)]


PAR = "ulica Partyzantów"


@patch("247405254", PAR, A24, "in the middle the red wall runs up without a break into an attic storey with a tall window between two narrow ones, under a hipped roof of its own; a broad dark window on either side, no door in the front, a roof window in each slope")
def partyzantow3(p):
    anew(p)
    paint(p, "#c4604c", trim="#c4604c", roof="#48545a")
    k = 3.8 / 5.35
    b = [slab(3.2, 7.8, 0, 4.6, 4.2, 6.6, "#c4604c"), dict(rect_m=[2.75, 8.25, -.45, 5.0], from_m=6.55, to_m=8.4, shape="tent", plan_m=[[2.75, -.45], [8.25, -.45], [8.25, 5.0], [2.75, 5.0]], ridge_m=[[5.5, 2.2], [5.5, 4.2]], color="#48545a", top="#48545a")]
    b += lit(F, [(4.35, .65, 5.0, 6.2, 1), (5.5, .8, 4.3, 6.3, 1), (6.65, .65, 5.0, 6.2, 1), (2.5, 1.8, 1.1, 2.9, 3), (8.5, 1.6, 1.1, 2.9, 3)], "#4a3f3d")
    return b + [wedge(t, t + .75, 1.4, 2.4, 5.2, 4.4 + 1.4 * k + .1, 4.4 + 2.4 * k + .1, "#5a666e") for t in (1.9, 8.5)]


@patch("247405253", PAR, A24, "the broad gable stands in the middle of the old sheet roof, not at its left end; under its two white-framed windows a porch roof on thin posts, and the ends of the roof are clipped")
def partyzantow5(p):
    anew(p, keep=lambda b: b["rect_m"][0] > 11)
    wall, sheet = p["colors"]["wall"], p["colors"]["roof"]
    p["roof"]["parts"] = [gabled("parallel", 8.4, (0, 13.7, 0, 9.1), "half_hip", hip_from=.5, overhang_m=.5)]
    G = across(-.3, 2.8, 9.0)
    b = [slab(2.8, 9.0, -.3, 4.5, 0, 6.0, wall), slab(2.2, 9.6, -.8, 4.7, 5.9, 8.9, "#a5917a", shape="gable", top=sheet), wedge(2.7, 6.6, -1.9, -.3, 3.7, 3.75, 4.05, "#a39a8c")]
    b += [slab(t, t + .12, -1.8, -1.68, 0, 3.75, "#8f867a") for t in (2.8, 4.6, 6.4)] + [on(G, 0, 6.2, .5 + .32 * k, .52 + .32 * k, "#75644f", out=.02) for k in range(17)]
    b += lit(G, [(1.7, 1.0, 4.5, 5.75, 2), (4.6, 1.0, 4.5, 5.75, 2), (5.1, 1.0, 1.2, 2.9, 2), (1.8, 1.4, 2.4, 2.9, 2)], "#f1efe8", case="#ece9e0", wide=.12)
    return b + lit(across(-.8, 2.2, 9.6), [(3.7, .7, 6.9, 7.35, 1)], "#6f5f50") + lit(F, [(1.4, 1.1, 1.3, 2.7, 2)], "#f1efe8", case="#ece9e0", wide=.12)


@patch("247403634", PAR, A24, "the tiles are a dark purple-brown, not red")
def partyzantow12(p):
    tint(p, roof="#6f555a")
    repaint_top(p, "#844242", "#6f555a")
    without(p, lambda b: b["color"] == "#3a3230")
    k = 4.1 / 7.4
    return [wedge(t, t + .8, 2.2, 3.3, 5.3, 4.3 + 2.2 * k + .1, 4.3 + 3.3 * k + .1, "#5a666e") for t in (3.3, 9.8)]


@patch("247404177", PAR, S24, "only the left half is the low yellow house under brown tiles; the right half is a grey flat-roofed cube of two storeys with two white windows upstairs, its ground floor hidden by a hedge and guessed", "Żółty dom z szarą kostką za ścianą, ul. Partyzantów 30b")
def partyzantow30b(p):
    anew(p)
    grey = "#a39b94"
    p["roof"]["parts"] = [gabled("parallel", 7.6, (0, 8.9, 0, 7.7), overhang_m=.5)]
    R = across(-.02, 8.9, 14.8)
    k = 3.7 / 3.85
    b = [slab(8.9, 14.8, 0, 7.7, 3.8, 7.3, grey), on(F, 8.9, 14.8, 0, 3.9, grey, out=.03), slab(8.75, 15.0, -.2, 7.9, 7.3, 7.48, "#6a5a54"), on(((14.8, 0), (14.8, 7.7)), 0, 7.7, 0, 3.9, grey, out=.03)]
    b += [wedge(1.4, 8.8, -1.5, .1, 3.0, 3.05, 3.95, "#5d4c46"), *(slab(t, t + .14, -1.4, -1.26, 0, 3.1, "#4a3830") for t in (1.5, 4.9, 8.5)), wedge(4.0, 4.8, 1.3, 2.3, 4.8, 3.9 + 1.3 * k + .1, 3.9 + 2.3 * k + .1, "#5a666e"), slab(6.0, 8.6, .6, 3.6, 4.4, 6.3, "#5d4c46", shape="gable", top="#4d3f3a")]
    b += lit(F, [(2.0, 1.2, 1.3, 2.7, 2), (7.3, 1.6, 1.2, 2.7, 2)], "#6a423b") + leaf(F, 4.9, 1.0, .4, 2.55, "#6a423b", "#5a3830", ((.25, .75, .5, .9),))
    return b + lit(R, [(1.9, 1.9, 4.7, 6.1, 3), (4.7, 1.4, 4.7, 6.1, 2), (1.9, 1.9, 1.5, 2.9, 3), (4.7, 1.4, 1.5, 2.9, 2)], WHITE, out=.05)


@patch("247404180", PAR, S24, "a gabled dormer rises in the middle over a porch on two white columns with the door in its shade; the tiles are a dark wine red")
def partyzantow30(p):
    p["front"]["doors"] = []
    wall, roof = p["colors"]["wall"], "#7d4a4c"
    tint(p, roof=roof)
    p["storeys"] = [dict(sill_m=1.1, height_m=1.35, width_m=1.2, bays_t_m=[1.5, 6.7])]
    b = [slab(2.7, 5.6, .5, 3.4, 3.3, 5.0, wall), slab(2.35, 5.95, .1, 3.6, 4.9, 6.1, wall, shape="gable", top=roof), wedge(2.2, 6.1, -1.1, .6, 2.75, 2.8, 3.55, roof), slab(2.4, 5.9, -1.0, 0, -.1, .25, "#a59c90")]
    b += [slab(t, t + .2, -.95, -.75, .25, 2.8, "#eeebe2") for t in (2.6, 5.5)] + leaf(F, 4.15, 1.0, .3, 2.45, "#5a3a34", "#5a3a34", ((.25, .75, .5, .9),))
    return b + lit(across(.5, 2.7, 5.6), [(1.45, 1.0, 3.75, 4.9, 2)], "#6a4c40")


KWA, ZAR = "ulica Kwaśna", "ulica Zarzecze"


def sloping(t0, t1, d0, d1, y0, y1, color, thick=.18):
    """A flat plate that rises along the front, from y0 at t0 to y1 at t1."""
    return dict(shape="loft", axis="t", rect_m=[t0, t1, d0, d1], from_m=min(y0, y1), to_m=max(y0, y1) + thick, ends_m=[[d0, d1, y0, y0 + thick], [d0, d1, y1, y1 + thick]], color=color, top=color)


@patch("250081571", KWA, S24, "most of the front is a wall clad in narrow upright honey-coloured laths with one broad dark window; only the left quarter is white, with the corner windows", "Dom z drewnianą okładziną i oknami w narożu, ul. Kwaśna 5")
def kwasna5(p):
    anew(p, keep=lambda b: b["rect_m"][1] < .05)
    wood = "#c39a6c"
    b = [slab(2.3, 8.6, -.35, 0, 1.15, 6.3, wood)] + [on(across(-.35, 2.3, 8.6), .14 * k, .14 * k + .045, 1.15, 6.3, "#9a744d", out=.025) for k in range(45)]
    b += lit(across(-.35, 2.3, 8.6), [(2.45, 2.9, 1.95, 3.95, 1)], "#2c2c2f") + [on(across(-.35, 2.3, 8.6), 1.1, 3.8, 2.05 + .17 * k, 2.09 + .17 * k, "#2c2c2f", out=.06) for k in range(11)]
    return b + lit(F, [(.65, 1.3, y, y + 1.4, 1) for y in (2.0, 4.9)], "#2c2c2f")


@patch("250081594", KWA, S24, "the yellow front ends in one slope rising to the right; the garage door in its brick frame stands in the middle, over it one low brown window; the stair and the terrace are at the right behind; the two windows in the left wall are a guess, a hedge hides it", "Żółty dom z ukośnym dachem i garażem, ul. Kwaśna 5a")
def kwasna5a(p):
    without(p, lambda b: b["rect_m"][3] > -1.9 and b["rect_m"][0] < 4.9)
    wall, brick, brown = "#cdbd7c", "#a3654f", "#6d4a3c"
    paint(p, wall, plinth=wall, trim=wall)
    p["eave_m"] = 4.6
    p["roof"]["parts"] = [gabled("perpendicular", 5.8, (5.6, 9.9, 3.8, 10.8))]
    b = [wedge(0, 5.6, 0, 10.8, 4.5, 6.0, 7.3, wall, axis="t"), sloping(-.4, 5.85, -.4, 11.1, 5.95, 7.4, brown)]
    b += [on(F, .8, 4.4, .02, 2.8, brick, out=.04), on(F, 1.2, 4.0, .02, 2.4, "#8a5a40", out=.06)] + [on(F, 1.2, 4.0, .4 * k, .4 * k + .03, "#6d452f", out=.075) for k in range(1, 6)]
    b += lit(((0, 10.8), (0, 0)), [(3.0, 1.2, 3.4, 4.4, 2), (7.6, 1.2, 3.4, 4.4, 2)], "#6a4034", sill="#b9b6ae")
    return b + lit(F, [(2.4, 1.9, 4.35, 5.25, 1)], "#6a4034")


@patch("247409700", ZAR, A24, "no door in the front: two windows on each floor and between them, upstairs, a balcony with a white rail")
def zarzecze13(p):
    without(p, lambda b: b["rect_m"][3] < .3 and b["rect_m"][2] > -.3 and b["color"] in ("#f1efe8", "#6a4b3c"))
    for k in (0, 1):
        moved(p, k, (2.6, 8.4))
    return railing_of(F, 4.6, 7.2, 3.65, .95, "#e3e1da", slab_color="#6a5a52") + leaf(F, 5.6, .95, 3.7, 5.85, WHITE, WHITE, ((.12, .88, .12, .92),))


@patch("247410233", ZAR, A24, "a timber porch with lattice boards and posts stands before the whole ground floor, the door and a window in its shade")
def zarzecze10b(p):
    anew(p)
    brown = "#7a5440"
    G = across(-1.7, 0, 5.2)
    b = [slab(0, 5.2, -1.8, 0, -.1, .75, "#cfc6b5"), wedge(-.15, 5.3, -2.0, 0, 4.2, 4.25, 4.65, "#8a5f4c"), *(slab(t, t + .13, -1.77, -1.64, .75, 4.25, brown) for t in (0, 1.7, 3.4, 5.07))]
    b += [on(G, 1.8, 5.1, .85 + .16 * k, .93 + .16 * k, brown, out=.02) for k in range(6)] + [on(G, 0, 5.2, 3.8 + .14 * k, 3.87 + .14 * k, brown, out=.02) for k in range(3)]
    b += leaf(F, 1.25, 1.0, .8, 2.95, "#6a4334", None, ((.2, .8, .45, .92),)) + lit(F, [(3.6, 1.7, 1.75, 3.25, 2)], "#6a4334")
    return b + lit(F, [(2.7, 2.0, 5.1, 6.45, 2)], "#6a4334")


@patch("247410236", ZAR, A24, "the part before the left half of the house is only a low entrance under a flat grey canopy, not a wall of three storeys; behind it two windows one above the other")
def zarzecze12(p):
    p["annexes"] = [*(p.get("annexes") or []), dict(rect_m=[-.3, 3.9, -.3, 4.1], height_m=.3)]
    return lit(across(4.1, .1, 10.4), [(2.0, 1.4, y, y + 1.35, 2) for y in (4.5, 7.3)], "#8d9094")


@patch("247409679", ZAR, A24, "the plaster is a cool grey-green, not olive, and the windows have plain dark brown frames")
def zarzecze19(p):
    paint(p, "#8fa897", trim="#8fa897")
    repaint_top(p, "#4f7a4a", GLASS)
    repaint_top(p, "#6a423b", GLASS)
    return []


@patch("247409687", ZAR, A24, "a house in wide bands of apricot plaster over a garage, a porch with a dark door under a small gable, a broad gabled dormer above a white window and solar panels on a brown tiled roof. The log lodge drawn before it is the building at number 29 and stood here a second time, on the open pavement", "Dom w morelowych pasach z ganeczkiem i garażem, ul. Zarzecze 27a")
def zarzecze27a(p):
    wall, roof, dark = "#d3a27c", "#6d544b", "#4a3b38"
    anew(p, eave=4.4)
    without(p, lambda b: b["rect_m"][0] < 11.8 and b["rect_m"][2] < -20)
    for b in p["blocks"]:                                      # the brick piers stood in the roadway
        if b["rect_m"][3] < -25:
            b["rect_m"] = [*b["rect_m"][:2], round(b["rect_m"][2] + 5, 3), round(b["rect_m"][3] + 5, 3)]
    paint(p, wall, trim=wall, roof=roof, plinth="#a99f92", chimney="#4d484a")
    p["plinth_m"] = 1.0
    p["roof"]["parts"] = [gabled("parallel", 8.7, (0, 13, 0, 15.5))]
    k = 4.3 / 7.75
    b = [on(F, 3.65, 13.0, y, y + .06, "#8f5f4a", out=.02) for y in (1.55, 2.1, 2.65, 3.2, 3.75)]
    b += [slab(6.4, 9.2, -.9, 0, 3.75, 4.0, wall), slab(6.0, 9.6, -1.2, 2.6, 3.95, 5.6, wall, shape="gable", top=dark), slab(6.6, 9.0, -1.1, 0, -.1, .95, "#a99f92"), *(slab(t, t + .16, -.85, -.69, .95, 3.8, "#e3d9c8") for t in (6.45, 9.0))]
    b += [slab(9.6, 12.5, .3, 5.0, 4.3, 6.4, "#d9d4c8"), slab(9.2, 12.9, -.15, 5.4, 6.35, 7.7, "#d9d4c8", shape="gable", top=dark)] + lit(across(.3, 9.6, 12.5), [(1.45, 2.3, 4.95, 6.2, 2)], WHITE)
    b += lit(F, [(11.1, 2.1, 1.95, 3.35, 2), (5.0, 1.4, 1.95, 3.35, 2)], WHITE, case=dark, wide=.09) + leaf(F, 7.9, 1.0, 1.0, 3.1, "#3a3230", dark, ((.2, .8, .4, .92),)) + railing_of(F, 6.6, 9.0, 1.0, 1.1, "#3f3a38")
    b += [on(F, 9.8, 12.6, -.05, 1.4, "#54504e", out=.1)]
    return b + [wedge(t, t + 1.55, 2.4, 6.2, 5.3, 4.4 + 2.4 * k + .1, 4.4 + 6.2 * k + .1, "#252b36") for t in (.8, 2.5, 4.2)]


@patch("247409698", ZAR, A24, "one storey of dark boards on a high foot under brown tiled roofs, not two; in the middle a square turret with one tall window and a hipped roof of its own, before it a porch under a low hipped roof", "Dom zakonny z wieżyczką, ul. Zarzecze 27")
def zarzecze27(p):
    anew(p, eave=5.0)
    wall, roof = "#5e3d34", "#7b5b50"
    tint(p, roof=roof, frame="#8a6250")
    p["roof"]["parts"] = [dict(q, ridge_m=11.8 if q["kind"] == "hip" else 8.2) for q in p["roof"]["parts"]]
    def tent(t0, t1, d0, d1, low, high, ridge):  # noqa: E306
        return dict(rect_m=[t0, t1, d0, d1], from_m=low, to_m=high, shape="tent", plan_m=[[t0, d0], [t1, d0], [t1, d1], [t0, d1]], ridge_m=ridge, color=roof, top=roof)
    k = 6.8 / 6.7
    b = [slab(10.1, 12.9, 0, 6.5, 0, 8.4, wall), tent(9.4, 13.6, -.7, 7.0, 8.35, 9.9, [[11.5, 1.6], [11.5, 4.6]]), tent(8.9, 14.1, -3.0, .4, 3.5, 5.0, [[11.1, -1.0], [11.9, -1.0]])]
    b += [slab(9.3, 13.7, -2.7, 0, -.1, 1.2, "#9f7a68"), *(slab(t, t + .18, -2.65, -2.47, 1.2, 3.55, "#492e28") for t in (9.35, 13.45)), slab(6.6, 7.8, 5.2, 9.0, 6.0, 8.5, wall)]
    b += lit(F, [(11.5, .95, 5.5, 7.8, 1)], "#8a6250") + leaf(F, 11.5, 1.3, 1.25, 3.4, "#492e28", None, ((.2, .8, .45, .92),))
    M = across(3.4, 0, 18.2)
    b += lit(M, [(t, 1.2, 2.3, 3.9, 2) for t in (6.3, 8.4, 14.6, 16.7)], "#8a6250")
    return b + [wedge(t, t + .8, 5.0, 6.0, 6.3, 5.0 + 1.6 * k + .15, 5.0 + 2.6 * k + .15, "#5a666e") for t in (8.6, 14.6)]
