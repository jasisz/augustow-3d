"""The last fronts drawn in the early rounds, put beside the Street View picture taken from the same place (round forty-three), the seventeen that round
forty-two had left as different, and a sample of later houses; those that were plainly wrong are mended here. The register and the way of drawing are those of
fronty.py and fronty2.py; importing this file adds to them."""
from boki import railing_of, without
from fronty import F, GLASS, WHITE, gabled, moved, patch, tint
from fronty2 import A24, O23, S24, across, anew, paint, repaint_top
from schematy8 import slab
from schematy11 import on
from schematy12 import wedge
from schematy13 import face
from schematy24 import leaf, lit
from schematy26 import tent

STA, KON, RAG, WIE = "ulica Staszica", "ulica Konarskiego", "ulica Raginisa", "ulica Wiejska"


def lower(p, *parts, keep=True):
    """Parts of the outline that do not rise to the eave, as (t0, t1, d0, d1, height[, colour]); 0 leaves open ground."""
    p["annexes"] = [*((p.get("annexes") or []) if keep else []), *(dict(dict(rect_m=list(q[:4]), height_m=q[4]), **(dict(color=q[5]) if len(q) > 5 else {})) for q in parts)]


def plank_rail(line, s0, s1, y, reach, color, *, rows=3, high=.95, slab_color="#b9b5ac", ends=True):
    """A balcony with a few broad boards instead of bars."""
    (ax, ad), (bx, bd) = line
    n = ((bx - ax) ** 2 + (bd - ad) ** 2) ** .5
    ux, ud = (bx - ax) / n, (bd - ad) / n
    at = lambda s, o: (ax + ux * s + ud * o, ad + ud * s - ux * o)  # noqa: E731
    step = high / rows
    b = [on(line, s0, s1, y - .16, y, slab_color, out=reach, near=-.05)]
    for a, z in ((at(s0, reach), at(s1, reach)), *(((at(s0 + .02, 0), at(s0 + .02, reach)), (at(s1 - .02, reach), at(s1 - .02, 0))) if ends else ())):
        long = ((z[0] - a[0]) ** 2 + (z[1] - a[1]) ** 2) ** .5
        b += [on((a, z), 0, long, y + step * (k + .28), y + step * (k + 1), color, out=0, near=-.05) for k in range(rows)]
    return b


def thuja(t, d, high, wide, color="#4c5a2e", top="#5b6a38"):
    """A clipped or column-shaped conifer, a cone on a bush."""
    return [slab(t - wide / 2, t + wide / 2, d - wide / 2, d + wide / 2, -.2, high * .62, color, shape="bush", top=top), slab(t - wide * .42, t + wide * .42, d - wide * .42, d + wide * .42, high * .35, high, color, shape="cone", top=top)]


def narrow(p, factor, *, over=2.6):
    """Spruces far wider than on the picture: the same trees, drawn in towards their stems."""
    middle = lambda b: ((b["rect_m"][0] + b["rect_m"][1]) / 2, (b["rect_m"][2] + b["rect_m"][3]) / 2)  # noqa: E731
    stems = [middle(b) for b in p["blocks"] if b.get("shape") == "cone" and b["rect_m"][1] - b["rect_m"][0] > over]
    for b in p["blocks"]:
        t, d = middle(b)
        if b.get("shape") == "cone" and any(abs(t - a) + abs(d - c) < .3 for a, c in stems):   # the small tiers at the top go with the rest
            r = (b["rect_m"][1] - b["rect_m"][0]) / 2 * factor
            b["rect_m"] = [round(t - r, 3), round(t + r, 3), round(d - r, 3), round(d + r, 3)]


# ---- ulica Staszica and ulica Konarskiego

@patch("247162950", STA, A24, "a two-storey part at the left under a dark hipped roof of its own, the taller part set back to the right of it under another; grey plaster below, a pale lilac white above")
def staszica18(p):
    lower(p, (-.3, 4.7, -.3, 1.8, 6.9), keep=False)
    p["eave_m"] = 9.2
    without(p, lambda b: b["color"] == "#33353a")
    paint(p, "#a9abb1", roof="#3a3d42", trim="#a9abb1")
    p["roof"]["parts"] = [gabled("parallel", 11.0, (0, 9.1, 1.8, 14.7), "hip", overhang_m=.7)]
    M = across(1.8, 0, 9.1)
    b = [on(M, 4.7, 8.95, 4.4, 9.2, "#dddde3", out=.02), tent([[-.6, -.6], [5.3, -.6], [5.3, 1.75], [-.6, 1.75]], [[1.6, 1.6], [3.4, 1.6]], 6.85, 8.3, "#3a3d42")]
    return b + lit(M, [(7.2, 2.0, 5.6, 7.2, 2), (7.2, 1.6, 2.6, 4.0, 2), (6.5, .6, 8.1, 8.7, 1)], WHITE, out=.05)


@patch("247163046", STA, A24, "the whole front stands three metres back behind a low terrace: a narrow grey-white part with corner windows at the left, the rest in red-brown brick with a balcony along the first floor")
def staszica36(p):
    lower(p, (4.1, 10.2, -.3, 3.0, 1.0, "#a59d92"))
    without(p, lambda b: b["color"] == "#b5836b")
    return [on(across(3.0, 0, 9.9), 5.9, 9.9, 1.0, 7.9, "#a8705a", out=.005, near=-.03), *(slab(3.0 + .28 * k, 3.3 + .28 * k, .4, 2.4, -.1, .16 * (k + 1), "#a59d92") for k in range(4))]


@patch("247163561", KON, A24, "pale cream plaster and dark brown windows; before the right half an open porch on square posts with a terrace on its roof, not a solid block up to the eave")
def konarskiego6(p):
    lower(p, (4.85, 13.1, -.3, 2.4, 1.35, "#b59a86"), (9.45, 13.1, 2.3, 7.3, 1.35, "#b59a86"))
    paint(p, "#ddd8c3", trim="#ddd8c3", frame="#4a3a34")
    without(p, lambda b: b["color"] == "#6f6552" or b["rect_m"][3] <= -.02 and b["from_m"] > 1.4 and b["to_m"] < 3.9 or b["color"] == "#b59a86" and b["to_m"] == 1.35 or b["color"] in ("#f1efe8", "#4d5a62") and b["rect_m"][2] > 2)
    without(p, lambda b: b["rect_m"][3] < .6 and (b["rect_m"][1] < 4.9 or b["to_m"] < 1.3 and b["rect_m"][2] > -.2 and b["color"] in ("#f1efe8", "#4d5a62")))
    for b in p["blocks"]:                                      # the terrace covers the right half only
        if b["rect_m"][0] < .1 and b["rect_m"][1] > 12 and b["rect_m"][2] > -1:
            b["rect_m"] = [4.75, *b["rect_m"][1:]]
    M = across(2.4, 0, 9.5)
    b = lit(M, [(2.4, 1.9, 5.2, 6.7, 2), (2.4, 1.9, 2.3, 4.0, 2), (6.9, 1.5, 4.8, 7.0, 2), (6.9, 1.4, 1.5, 3.9, 2), (2.6, .8, 7.6, 8.0, 1), (6.9, .8, 7.6, 8.0, 1)], "#4a3a34")
    return b + [slab(12.38, 12.8, 4.4, 4.8, 1.35, 4.3, "#b59a86")] + lit(F, [(7.6, 1.7, .35, 1.05, 2)], "#8a8178")


@patch("247163573", KON, A24, "dusty pink plaster with old red bands, not brown; under the wide window the brown door of a garage")
def konarskiego12(p):
    paint(p, "#c9ada0", trim="#c9ada0", roof="#5d4a45")
    repaint_top(p, "#a08a76", "#c9ada0")
    repaint_top(p, "#8f5f55", "#b0766c")
    without(p, lambda b: b["to_m"] < 2 and b["rect_m"][3] == 0 and b["from_m"] < .2 and b["rect_m"][0] > 5.5)
    return [on(F, 5.6, 8.5, .0, 2.0, "#5a3c34", out=.05), *(on(F, 5.65, 8.45, .4 * k, .4 * k + .03, "#46302a", out=.065, near=.04) for k in range(1, 5))]


@patch("247163565", KON, A24, "creamy white plaster, not yellow; two dark-framed windows on either floor and no door in the middle, small attic windows under the eave")
def konarskiego20(p):
    paint(p, "#e6e0d0", trim="#e6e0d0", frame="#4a403c")
    repaint_top(p, "#b58a6b", "#8d7a6b")
    without(p, lambda b: b["color"] in ("#f1efe8", "#4d5a62"))
    return lit(across(1.6, 0, 8.7), [(2.0, 1.9, 5.0, 6.7, 2), (6.3, 1.9, 5.0, 6.7, 2), (2.0, .8, 7.5, 7.95, 1), (6.3, .8, 7.5, 7.95, 1)], "#4a403c") + lit(F, [(1.7, 1.6, 2.4, 3.9, 2), (5.8, 1.9, 2.4, 3.9, 2)], "#4a403c")


@patch("247163563", KON, O23, "two open balconies one above the other between square posts; the wall with its windows stands behind them and a pergola, not a block, at the right")
def konarskiego26(p):
    lower(p, (-.3, 8.65, -.3, 1.3, 0), (8.45, 11.1, -.3, 9.9, 0))
    return []


@patch("247163576", KON, O23, "the right part comes forward and ends in a terrace below the top floor, one window above the other in it; the big tree drawn before the house stands on the neighbouring plot")
def konarskiego30(p):
    anew(p)
    without(p, lambda b: b.get("shape") == "bush" or b["rect_m"][0] == 3.9)
    lower(p, (3.2, 9.5, -.3, 2.2, 6.2))
    p["roof"]["parts"] = [gabled("parallel", 10.4, (0, 9.2, 2.2, 13.7), "hip", overhang_m=.3)]
    b = lit(F, [(6.2, 1.9, 4.0, 5.3, 2), (6.2, 1.9, 1.5, 2.7, 2), (1.6, 1.3, 5.8, 7.2, 2), (1.6, 1.3, 2.7, 4.1, 2)], WHITE)
    return b + railing_of(across(2.2, 3.2, 9.2), 0, 6.0, 6.3, 2.1, "#5a5450") + lit(across(2.2, 0, 9.2), [(6.2, 2.2, 6.5, 8.4, 3)], WHITE)


@patch("247163786", KON, A24, "two white balconies run along the whole front, with two broad windows behind each; the plaster is a pale yellowish cream")
def konarskiego42(p):
    anew(p)
    paint(p, "#ddd4b8", trim="#ddd4b8", roof="#7d5a4c")
    b = [c for y in (4.85, 1.85) for c in railing_of(F, .05, 9.25, y, 1.1, "#efe9d6", step=.17, slab_color="#e0d8c2")]
    return b + lit(F, [(t, w, y, y + 1.9, n) for y in (5.0, 2.0) for t, w, n in ((2.4, 2.5, 3), (6.9, 2.3, 3))] + [(2.4, .8, 7.9, 8.35, 1), (6.9, .8, 7.9, 8.35, 1)], WHITE)


@patch("247163784", KON, A24, "the front is not blank: two balconies with brown rails run along it under the eave, two broad brown-framed windows behind each and brown boards between the upper ones")
def konarskiego40(p):
    lower(p, (-.3, 8.2, -.3, 1.6, 0))
    return [on(across(1.6, 0, 7.9), 3.75, 4.65, 5.1, 7.1, "#8a6650", out=.03)]


@patch("247163787", KON, A24, "only the right part of the ground floor is faced with stone, with a narrow window and a dark door at its end; the left part is white, with a wide window and a small balcony with dark boards")
def konarskiego36(p):
    without(p, lambda b: b["color"] in ("#593c31",) or b["color"] == "#4d5a62" and b["rect_m"][3] == 0)
    repaint_top(p, "#a58160", "#b39a80")
    repaint_top(p, "#8d6a53", "#9a8068")
    b = [on(F, -.02, 3.5, 0, 4.42, "#e6e4de", out=.05)] + lit(F, [(1.8, 2.0, 2.2, 4.0, 2), (2.2, .9, .4, 1.1, 1)], "#4a423e", out=.06)
    b += plank_rail(F, -.9, 3.2, 1.75, 1.0, "#4a342c") + lit(F, [(5.3, .65, 2.6, 4.2, 1)], "#3f4246") + leaf(F, 7.4, .95, .4, 2.7, "#3f4246", None, ((.25, .75, .2, .9),))
    return b


@patch("247163783", KON, A24, "white plaster above a pale green foot, brown window frames; the ground to the left of the house is open")
def konarskiego38(p):
    lower(p, (-.3, 1.5, -.3, 6.56, 0))
    paint(p, "#e9e7df", trim="#e9e7df", plinth="#a9bd90", roof="#80564a")
    repaint_top(p, "#c5cfb5", "#d9d8cf")
    repaint_top(p, "#7a8a70", "#c9c6bb")
    without(p, lambda b: b["color"] in ("#f1efe8", "#4d5a62"))
    return lit(F, [(3.6, 1.5, 5.4, 6.9, 2), (3.6, 1.5, 2.5, 4.0, 2), (7.4, 1.0, 4.85, 7.0, 1), (7.4, 1.0, 1.85, 4.0, 1)], "#5f443a")


# ---- ulica Raginisa and ulica Wiejska

@patch("248213778", RAG, S24, "the log gable stands in the front itself, with a small dark balcony in the middle of it, not a deep one across the whole house; two narrow windows below")
def raginisa8(p):
    anew(p, back=-1.6)
    b = lit(F, [(1.5, 1.0, 1.7, 3.1, 2), (5.4, 1.0, 1.7, 3.1, 2)], "#4a2c27")
    b += leaf(F, 4.0, 1.0, 4.05, 6.2, "#4a2c27", None, ((.12, .88, .1, .94),)) + railing_of(F, 1.6, 6.6, 4.0, .95, "#3a2521", step=.16, slab_color="#57342e")
    return b + [on(F, 0, 8.2, 3.62, 3.75, "#57342e", out=.05)]


@patch("248213784", RAG, S24, "three windows one above the other under the gable, a pent roof of dark tiles over the lowest, and no balcony")
def raginisa10(p):
    without(p, lambda b: b["rect_m"][2] > -1.4 and b["to_m"] < 7.41)
    p["front"]["gables"][0]["openings"] = []
    b = lit(F, [(6.75, 1.5, 1.2, 2.6, 2), (6.75, 1.4, 4.4, 5.8, 2), (6.75, 1.4, 7.1, 8.3, 2)], "#855742")
    return b + [wedge(4.7, 9.1, -1.1, 0, 3.0, 3.1, 3.75, "#4d4345"), *(slab(t, t + .12, -1.0, -.02, 2.75, 3.02, "#5f4438") for t in (4.9, 8.75))]


@patch("248212763", RAG, S24, "the weeping willow before the house reaches only up to the first floor windows")
def raginisa13(p):
    without(p, lambda b: b.get("shape") == "bush" and (b["to_m"] > 5.0 or b["rect_m"][2] < -3.3))
    return []


@patch("248213788", RAG, S24, "salmon-pink plaster over a foot of red brick, and a small pointed gable in the middle of the eave")
def raginisa18(p):
    paint(p, "#cf9d8a", trim="#cf9d8a", plinth="#a05c4c")
    return [slab(3.9, 6.5, -.45, 3.0, 8.85, 10.35, "#6b4a40", shape="gable", top="#4d3a36")]


@patch("252113636", WIE, A24, "the plaster is a creamy white, not yellow")
def wiejska9(p):
    paint(p, "#f0ebdb", trim="#e3dcc8")
    repaint_top(p, "#f1ecd9", "#f6f2e6")
    return []


@patch("252113631", WIE, S24, "boards painted a clear light blue under a grey-blue roof of ribbed sheet, a window near either end and no door between them; a wire fence on thin posts before the house")
def wiejska25(p):
    p["front"]["doors"] = []
    p["storeys"] = [dict(sill_m=1.5, height_m=1.4, width_m=1.4, bays_t_m=[2.7, 8.6])]
    tint(p, wall="#a9bccd", roof="#8d989e", trim="#e3e6e8")
    without(p, lambda b: b.get("shape") == "cone" or b["rect_m"][2] > -2.6 and b["to_m"] < 1 or b["rect_m"][1] < 12.9 and b["rect_m"][3] < -4.5)
    return [slab(t, t + .07, -5.05, -4.98, -.1, 1.35, "#8d8f8f") for t in (-3, 0, 3, 6, 9, 12)] + [slab(-3, 12, -5.03, -5.0, y, y + .03, "#9a9c9b") for y in (.35, .8, 1.28)]


@patch("252113639", WIE, S24, "the dark thujas stand to the left of the house, not before it; two small windows in the room on the roof, one window at the right below and no door towards the street; the roof is of dark ribbed sheet")
def wiejska27(p):
    p["storeys"] = [dict(sill_m=1.75, height_m=1.5, width_m=1.9, bays_t_m=[2.4, 8.0])]
    p["front"]["doors"] = []
    tint(p, roof="#4d4a4a")
    repaint_top(p, "#5a453d", "#4d4a4a")
    without(p, lambda b: b.get("shape") == "cone" or b["rect_m"][2] > -2.7 and b["to_m"] < 1 or 4.3 < b["rect_m"][0] < 4.5 and b["from_m"] > 5)
    b = lit(across(.9, 0, 10.4), [(4.7, .85, 5.35, 6.5, 1), (6.4, .85, 5.35, 6.5, 1)], WHITE)
    return b + [c for t, h in ((-4.4, 7.6), (-2.2, 8.2), (.4, 8.0), (2.3, 8.4)) for c in thuja(t, -2.6, h, 2.3)]


@patch("252113635", WIE, S24, "the roof is of dark brown sheet, not red")
def wiejska35(p):
    tint(p, roof="#5b4b47")
    repaint_top(p, "#794f44", "#5b4b47")
    return []


# ---- ulica Rybacka and ulica Nad Nettą

RYB, NET, TAR, BOR, KLU, WIO = "ulica Rybacka", "ulica Nad Nettą", "ulica Tartaczna", "ulica Borki", "ulica Klubowa", "ulica Wioślarska"


@patch("245946815", RYB, S24, "the log room with its three windows and the terrace on its roof is the part that stands out on the map; it had been drawn once more before it, on the pavement")
def rybacka4(p):
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if d1 <= .01 and t0 > 3 and t1 < 9:
            b["rect_m"] = [round(4.05 + (t0 - 3.7) * .761, 3), round(4.05 + (t1 - 3.7) * .761, 3), round(d0 + 1.72, 3), round(d1 + 1.72, 3)]
    p["front"]["gables"] = []
    M = across(1.75, 0, 11.3)
    b = [slab(3.9, 7.7, 1.8, 6.0, 3.3, 5.7, "#a07651"), slab(3.6, 8.0, 1.2, 6.2, 5.65, 7.6, "#a07651", shape="gable", top="#3f464a")]
    return b + lit(M, [(5.8, 2.2, 3.75, 5.6, 3)], "#664035", out=.08)


@patch("245946817", RYB, S24, "the right part stands out by one storey only, with one window, and carries a balcony with a thin rail before a three-light window; at the left one window above the other", "Kremowy dom z tarasem nad wykuszem, ul. Rybacka 6")
def rybacka6(p):
    anew(p, keep=lambda b: b["rect_m"][2] > 3)
    p["storeys"] = []
    paint(p, "#e2d9c6", trim="#c2a390")
    lower(p, (3.3, 9.6, -.5, 1.43, 4.3))
    M, G = across(1.43, 0, 9.2), ((3.5, .2), (9.0, 0))
    b = lit(M, [(1.6, 1.6, 4.95, 6.35, 2), (1.6, 1.6, 2.0, 3.4, 2), (6.3, 2.6, 4.45, 6.5, 3)], WHITE) + lit(G, [(2.8, 2.2, 1.95, 3.6, 2)], WHITE)
    b += [on(M, .05, 3.4, y, y + .16, "#c2a390", out=.02) for y in (4.2, 6.75)] + [on(G, .05, 5.45, 4.1, 4.32, "#c2a390", out=.1)]
    return b + railing_of(M, 3.5, 9.1, 4.42, 1.4, "#6a5d55")


@patch("245948025", RYB, S24, "the walls are plastered a pale lilac grey, lighter than drawn")
def rybacka18(p):
    paint(p, "#d9d8d8", trim="#d9d8d8")
    repaint_top(p, "#b9bdba", "#d9d8d8")
    return []


@patch("246795856", NET, A24, "the green is a dull blue-green and the roof of old grey-brown sheet; a low wide window in the upper floor, a covered balcony of dark boards round the left corner and a pale awning over a terrace at the right")
def nadnetta5(p):
    wall, roof, dark = "#79ab93", "#85786d", "#4b3b34"
    anew(p, keep=lambda b: b.get("shape") == "gable")
    paint(p, wall, trim=wall, roof=roof)
    p["front"]["doors"], p["storeys"] = [], []
    for b in p["blocks"]:
        if b.get("shape") == "gable" and b["to_m"] > 8:
            b["rect_m"][2:] = [.9, 4.6]
            b["from_m"], b["to_m"], b["color"], b["top"] = 5.9, 7.6, dark, roof
    b = plank_rail(F, -1.9, 3.0, 3.0, 1.2, dark, slab_color=dark) + [wedge(-2.2, 3.1, -1.5, .3, 5.45, 5.5, 5.75, roof), *(slab(t, t + .13, -1.2, -1.07, 0, 5.5, dark) for t in (-1.9, .6, 2.85))]
    without(p, lambda b: b["rect_m"][0] > 8.3 and b["to_m"] > 2.0 and b["rect_m"][2] > -4)
    b += [wedge(2.9, 9.3, -3.0, 0, 2.35, 2.42, 3.0, "#d6d5cc"), *(slab(t, t + .1, -2.95, -2.85, 0, 2.4, "#8a857c") for t in (3.0, 6.1, 9.1))]
    return b + lit(F, [(5.5, 1.6, 4.0, 4.9, 2), (1.2, 1.0, 3.1, 5.1, 1), (1.6, 1.3, 1.1, 2.5, 2), (5.0, 1.3, .4, 2.2, 2)], WHITE)


@patch("246795852", NET, A24, "the front stands free behind an ordinary fence; the tall block of hedge drawn across it is not there")
def nadnetta13(p):
    without(p, lambda b: b.get("shape", "box") == "box" and b["rect_m"][3] < -2.5 and b["to_m"] > 1.9 and b["rect_m"][1] - b["rect_m"][0] > 3)
    return []


@patch("246795848", NET, A24, "the part built out at the left is faced with dark red-brown tiles from the ground to the glazed room above, with a wide white window; at the right a window over a flight of steps and no orange door in the middle")
def nadnetta15(p):
    red = "#7a4a40"
    without(p, lambda b: b["rect_m"][3] <= -.15 and b["to_m"] < 4 and b["rect_m"][2] > -2 or b["from_m"] > .3 and b["to_m"] < 4.2 and -2 < b["rect_m"][2] and b["rect_m"][3] < 1.3)
    for b in p["blocks"]:
        if b["rect_m"] == [0, 5.2, -.2, 1.2]:
            b["color"] = b["top"] = red
    B, M = across(-.2, 0, 5.2), across(1.2, 0, 9.3)
    b = [on(B, 0, 5.2, .28 * k, .28 * k + .025, "#643a32", out=.012) for k in range(1, 16)] + lit(B, [(2.3, 2.7, 2.15, 3.9, 3), (2.0, .8, .4, .95, 1)], WHITE)
    b += lit(M, [(7.1, 1.7, 2.3, 3.8, 2), (7.1, .7, .4, .9, 1)], WHITE)
    return b + [slab(6.0 + .33 * k, 6.35 + .33 * k, .1, 1.2, -.1, 1.55 - .2 * k, "#9a8f7d") for k in range(8)]


@patch("246795858", NET, A24, "pale blue-grey plaster, not dark; panels of a darker grey with white-framed windows, those of the right part with a curved head")
def nadnetta19(p):
    wall, grey = "#d9dbe2", "#9b9dab"
    paint(p, wall, trim=wall, plinth="#9b9dab")
    repaint_top(p, "#77757b", wall)
    M = across(1.5, 0, 9.0)
    b = []
    for y in (2.2, 5.6):
        head = [(5.6, y - .3), (8.0, y - .3), (8.0, y + 1.6), (7.5, y + 1.85), (6.8, y + 1.95), (6.1, y + 1.85), (5.6, y + 1.6)]
        b += [face(M, head, grey, out=.03), face(M, [(6.8 + (x - 6.8) * .87, y + .7 + (z - y - .7) * .87) for x, z in head], wall, out=.045)] + lit(M, [(6.8, 1.6, y, y + 1.35, 2)], WHITE, out=.09)
    return b


def lean_roof(t0, t1, d0, d1, y0, y1, wall, roof, over=(.9, .9)):
    """One slope of a wide low gable that two houses share: the wall under it and the slab with its eaves; it rises from t0 to t1 or falls."""
    k = (y1 - y0) / (t1 - t0)
    a, z = (t0 - over[0], t1) if k > 0 else (t0, t1 + over[1])
    low, high = y0 + k * (a - t0), y0 + k * (z - t0)
    body = dict(shape="loft", axis="t", rect_m=[t0, t1, d0, d1], from_m=min(y0, y1) - .6, to_m=max(y0, y1), ends_m=[[d0, d1, min(y0, y1) - .6, y0], [d0, d1, min(y0, y1) - .6, y1]], color=wall, top=roof)
    top = dict(shape="loft", axis="t", rect_m=[a, z, d0 - 1.1, d1 + .5], from_m=round(min(low, high), 3), to_m=round(max(low, high) + .18, 3), ends_m=[[d0 - 1.1, d1 + .5, round(low, 3), round(low + .18, 3)], [d0 - 1.1, d1 + .5, round(high, 3), round(high + .18, 3)]], color=roof, top=roof)
    return [body, top]


@patch("246795845", NET, A24, "one wide low gable covers both halves of the pair, its ridge over the wall between them; two balconies of dark boards beside that wall, a slanting window under the roof")
def nadnetta20(p):
    anew(p, eave=7.2)
    p["roof"] = dict(overhang_m=0, parts=[dict(kind="flat", ridge="parallel", ridge_m=7.25)])
    wall, roof, dark = "#e4e2dc", "#5d5556", "#43352f"
    b = lean_roof(.0, 9.5, 0, 13.2, 7.55, 10.3, wall, roof) + [c for y in (2.95, 5.95) for c in plank_rail(F, 4.9, 9.35, y, 1.2, dark)]
    b += lit(F, [(7.2, 2.2, 3.05, 5.2, 2), (7.2, 2.2, 6.05, 8.1, 2), (3.0, 2.2, 3.9, 5.3, 2)], "#5a4238") + [face(F, [(1.9, 7.0), (4.3, 7.0), (4.3, 8.35), (1.9, 7.6)], "#5a4238", out=.03), face(F, [(2.0, 7.1), (4.2, 7.1), (4.2, 8.2), (2.0, 7.55)], GLASS, out=.05)]
    return b + [on(F, 5.0, 9.4, .0, 2.75, "#a08d80", out=.02), on(F, 5.6, 8.9, .02, 2.3, "#54423a", out=.05)]


@patch("246795846", NET, A24, "the other half under the same wide low gable: balconies of dark boards beside the wall between the houses, one window to the right of them and a small slanting one under the roof")
def nadnetta21(p):
    anew(p, eave=7.0)
    without(p, lambda b: b.get("shape") == "bush")
    p["roof"] = dict(overhang_m=0, parts=[dict(kind="flat", ridge="parallel", ridge_m=7.05)])
    wall, roof, dark = "#e4e2dc", "#5d5556", "#43352f"
    b = lean_roof(.0, 8.9, 0, 13.2, 10.3, 7.4, wall, roof) + [c for y in (2.95, 5.95) for c in plank_rail(F, .15, 3.6, y, 1.2, dark)]
    b += lit(F, [(1.9, 2.0, 3.05, 5.2, 2), (1.9, 2.0, 6.05, 8.1, 2), (5.7, 2.2, 3.8, 5.3, 2)], "#5a4238") + [face(F, [(4.6, 7.3), (5.6, 7.3), (5.6, 7.75), (4.6, 8.05)], "#5a4238", out=.03)]
    b += [on(F, .1, 3.6, .0, 2.75, "#a08d80", out=.02), on(F, .5, 3.2, .02, 2.3, "#54423a", out=.05)]
    return b + [slab(t, t + .4, -1.35, -1.2, 3.75, 4.1, c, shape="bush", top=c) for t, c in ((.3 + .42 * k, ("#b2594e", "#638847", "#9e4240")[k % 3]) for k in range(8))]


@patch("246795853", NET, A24, "the pine before the house is slim and stands to the left of the white balcony; it had been drawn as a spruce seven metres wide")
def nadnetta22(p):
    narrow(p, .3)
    return []


# ---- ulica Tartaczna, ulica Borki, ulica Klubowa

@patch("440042709", TAR, A24, "a broad hipped roof of green tiles on two brick posts runs over a white garage and the open entrance beside it; the roof ends ten metres from the left end, the rest is lower", "Dom z zielonym dachem na ceglanych słupach, ul. Tartaczna 42")
def tartaczna42(p):
    anew(p, back=-1.0)
    p["roof"]["parts"] = [gabled("perpendicular", 7.2, (.6, 10.0, .4, 21.6), "hip", overhang_m=.9)]
    lower(p, (10.0, 15.1, -.3, 21.9, 3.4), (-.3, 10.05, -.3, 4.4, .2), keep=False)
    p["eave_m"] = 5.0
    G, M = across(1.6, 2.9, 6.5), across(4.4, 0, 14.8)
    b = [slab(2.9, 6.5, 1.6, 4.5, 0, 4.9, "#dedfdc"), slab(-.2, 10.8, .0, 4.5, 4.85, 5.0, "#6b4b3e"), *(slab(t, t + .55, .7, 1.25, -.1, 4.9, "#8f5a4b") for t in (2.0, 8.6))]
    b += [on(G, .45, 2.85, .1, 2.75, "#4a342f", out=.05), *(on(G, .5 + .3 * k, .52 + .3 * k, .12, 2.7, "#38261f", out=.065, near=.04) for k in range(8))]
    b += [on(M, 6.6, 9.8, .2, 4.6, "#6e7270", out=.02)] + leaf(M, 7.4, 1.0, .3, 2.5, "#3f4442", WHITE, ((.2, .8, .3, .92),)) + lit(M, [(9.0, 1.1, 1.0, 2.4, 2)], WHITE)
    b += lit(F, [(12.4, 1.8, 1.2, 2.5, 3)], WHITE) + lit(((14.8, 0), (14.8, 21.6)), [(d, 1.4, 1.2, 2.5, 2) for d in (3.5, 8.0, 13.0, 18.0)], WHITE)   # not seen: guessed
    return b


@patch("247018648", BOR, A24, "brown window frames; two balconies one above the other at the right, the lower one over a garage and reached by steps from the left, a foot of brown plaster; only a vine at the right corner grows before the wall", "Kremowy dom z balkonami nad garażem, ul. Borki 3")
def borki3(p):
    anew(p, keep=lambda b: b["to_m"] == .5)
    without(p, lambda b: b.get("shape") == "bush")
    M, brown = across(1.4, 0, 9.0), "#7a4c36"
    b = [on(M, 0, 9.0, .3, 1.7, "#8d6555", out=.02), slab(4.0, 8.6, .15, 1.4, 1.85, 2.05, "#b5b0a8"), slab(4.0, 4.25, .2, 1.4, .4, 1.85, "#8d6555"), slab(8.35, 8.6, .2, 1.4, .4, 1.85, "#8d6555"), on(M, 4.7, 8.1, .4, 1.8, "#3a302c", out=.05)]
    b += railing_of(M, 4.0, 8.6, 2.05, 1.25, "#8a5a44") + railing_of(M, 4.0, 8.6, 4.95, 1.25, "#7a5040")
    b += lit(M, [(1.9, 1.5, 2.95, 4.25, 2), (1.9, 1.5, 5.45, 6.75, 2), (6.0, 2.1, 2.15, 4.25, 3), (6.0, 2.1, 5.05, 6.75, 3), (1.9, .8, 7.35, 7.8, 1), (6.0, .8, 7.35, 7.8, 1)], brown)
    b += [slab(2.2 + .3 * k, 2.52 + .3 * k, .35, 1.35, .2, .55 + .25 * k, "#9a8f84") for k in range(6)]
    return b + [slab(8.0 + .1 * (k % 3), 8.7 + .1 * (k % 2), .0, .6, .4 + .42 * k, 1.1 + .42 * k, ("#5f7a43", "#6f8a4d")[k % 2], shape="bush", top="#7f9a58") for k in range(6)]


@patch("247159123", BOR, O23, "the spruce before the house is narrow at the foot and lets the balcony and the steps be seen")
def borki6(p):
    narrow(p, .42)
    return []


@patch("247162218", BOR, O23, "the roof is of pale blue-grey ribbed sheet with two box dormers in it")
def borki10(p):
    roof, k = "#6d7d8d", 3.9 / 4.85
    tint(p, roof=roof)
    b = []
    for t0, t1, c in ((5.4, 7.0, "#4d565f"), (11.3, 13.2, "#d5cfc0")):
        b += [slab(t0, t1, 1.5, 4.6, 3.2 + 1.5 * k - .1, 6.2, c), wedge(t0 - .2, t1 + .2, 1.25, 5.0, 6.15, 6.23, 7.05, roof)] + lit(across(1.5, t0, t1), [((t1 - t0) / 2, 1.2, 4.65, 5.95, 2)], WHITE)
    return b


@patch("247162198", BOR, O23, "the two blue spruces beside the house are slim, so that its gable and the dark balcony show above the hedge")
def borki21(p):
    narrow(p, .38)
    return []


@patch("247162233", BOR, A24, "the middle room stands out one storey high and carries a loggia with white crossed boards in its rail under a big hipped roof on posts; the main roof comes down low on both sides", "Dom z loggią pod wielkim dachem, ul. Borki 23")
def borki23(p):
    anew(p, eave=3.05)
    wall, roof, dark = "#ecebe6", "#575a5f", "#4f3f3a"
    paint(p, wall, roof=roof)
    p["storeys"] = [dict(sill_m=1.1, height_m=1.3, width_m=1.5, bays_t_m=[1.8, 9.2])]
    p["roof"]["parts"] = [gabled("parallel", 7.2, (0, 11.1, 2.2, 11.3))]
    lower(p, (3.4, 7.6, -.3, 2.2, 3.5), keep=False)
    L, B = across(-.02, 3.8, 7.25), across(2.6, 3.8, 7.25)
    b = [slab(3.6, 7.5, -.15, 2.3, 3.4, 3.6, "#5a4a45"), slab(3.8, 7.25, 2.6, 6.0, 3.4, 6.6, "#c9b9a6"), tent([[2.9, -.55], [8.2, -.55], [8.2, 6.4], [2.9, 6.4]], [[5.5, 1.9], [5.5, 4.2]], 6.5, 8.4, dark)]
    b += [slab(t, t + .18, d, d + .18, 3.6, 6.55, dark) for t in (3.8, 7.07) for d in (.02, 2.2)]
    for a in (.1, 1.78):
        z = a + 1.6
        b += [on(L, a, z, 3.72, 3.84, "#ece9e2", out=.03), on(L, a, z, 4.6, 4.72, "#ece9e2", out=.03), on(L, a, a + .1, 3.72, 4.72, "#ece9e2", out=.03), on(L, z - .1, z, 3.72, 4.72, "#ece9e2", out=.03)]
        b += [face(L, [(a + .1, 3.84), (a + .22, 3.84), (z - .1, 4.6), (z - .22, 4.6)], "#ece9e2", out=.02), face(L, [(z - .22, 3.84), (z - .1, 3.84), (a + .22, 4.6), (a + .1, 4.6)], "#ece9e2", out=.012)]
    return b + lit(B, [(1.7, 1.8, 3.7, 5.6, 2)], "#6a4638") + lit(((3.8, 0), (7.3, 0)), [(1.75, 2.5, 1.3, 2.95, 2)], "#6a4638")


@patch("247162237", BOR, A24, "the roof is of dark brown tiles, not reddish")
def borki18(p):
    tint(p, roof="#5a4a45")
    repaint_top(p, "#6b4b3e", "#5a4a45")
    return []


@patch("440039906", KLU, A24, "two broad white windows one above the other in the left part, not narrow slits; grey bands on the room built out at the right under its balcony")
def klubowa8(p):
    anew(p, back=-.35, keep=lambda b: b["color"] == "#3f4145")
    grey = "#8a919c"
    M, G = ((0, .95), (4.3, 1.15)), ((4.3, .02), (8.9, .3))
    b = [on(G, .02, 4.6, .9, 3.9, "#c3c8d0", out=.07), *(on(G, .02, 4.6, y, y + .22, grey, out=.085) for y in (1.1, 2.4, 3.6)), on(across(1.2, 0, 8.9), 0, 8.9, 7.0, 7.6, grey, out=.03)]
    b += lit(M, [(2.1, 1.8, 5.0, 6.5, 2), (2.1, 1.8, 1.9, 3.35, 2)], WHITE) + lit(G, [(2.7, 1.9, 1.85, 3.3, 3)], WHITE, out=.09) + lit(across(1.2, 0, 8.9), [(6.8, 1.7, 4.2, 6.5, 2)], WHITE, out=.05)
    return b + railing_of(across(1.2, 0, 8.9), 4.4, 8.9, 4.15, 1.2, "#5d6168")


# ---- ulica Wioślarska: the pictures are of 2013, only its beginning was seen again in 2023

@patch("247158811", WIO, O23, "finished since 2013: white plaster over a foot of dark red brick, a hipped roof of dark tiles, brown window frames, two small balconies to the street and a window on every floor of the side", "Biały dom pod czterospadowym dachem, ul. Wioślarska 4")
def wioslarska4(p):
    anew(p, eave=8.6)
    paint(p, "#f1f0ec", roof="#3f454c", plinth="#7a4038", frame="#4a3b34", trim="#f1f0ec")
    p["plinth_m"] = 2.1
    p["storeys"] = []
    p["roof"]["parts"] = [gabled("parallel", 11.2, (0, 8.9, 0, 8.2), "hip", overhang_m=.7)]
    brown, R = "#4a3b34", ((8.9, 0), (8.9, 8.2))
    b = [c for y in (2.7, 5.6) for c in lit(F, [(2.3, 1.1, y + .75, y + 2.1, 1), (6.0, 1.2, y + .1, y + 2.2, 2)], brown) + [slab(5.1, 6.9, -.75, 0, y - .1, y + .05, "#c9c7c1")]]
    return b + lit(F, [(2.3, 1.1, .7, 1.5, 2)], brown) + lit(R, [(5.9, 1.2, 3.45, 4.8, 2), (5.9, 1.2, 6.35, 7.7, 2), (2.2, 1.1, .7, 1.5, 2), (5.9, 1.1, .7, 1.5, 2)], brown)


@patch("247158794", WIO, "2013-05", "the rough plaster is a sandy brown, lighter than drawn")
def wioslarska6(p):
    paint(p, "#a89880", trim="#a89880", roof="#76564a")
    repaint_top(p, "#6b5f55", "#8d7f70")
    return []


@patch("247158804", WIO, "2013-05", "the steep hipped roof of brown tiles covers the whole house with the arched loggia as well")
def wioslarska1(p):
    paint(p, "#a98271", trim="#a98271", roof="#80584a")
    repaint_top(p, "#a07a68", "#a98271")
    p["roof"]["parts"] = [gabled("parallel", 10.2, (0, 9.2, 0, 11.0), "hip", overhang_m=.45)]
    return [on(across(1.6, 0, 9.2), .2, 9.1, 2.5, 6.6, "#a98271", out=.0, near=-.05)]


@patch("247158805", WIO, "2013-05", "the spruce at the corner is narrower and leaves the brown side of the house in view")
def wioslarska12(p):
    narrow(p, .5)
    return []


@patch("247158799", WIO, "2013-05", "pale pink plaster under a gable roof of old silver-green sheet that comes down to the front; the front room has no flat roof of its own; the spruce beside the house is slim")
def wioslarska5(p):
    paint(p, "#e3b7a5", trim="#e3b7a5", roof="#a3b0a8", plinth="#b0705f", frame="#5a4038")
    without(p, lambda b: b["rect_m"][0] <= 0 and b["rect_m"][2] < 1 and b["rect_m"][3] == 4.1)
    p["roof"]["parts"] = [gabled("parallel", 7.6, (0, 9.2, 0, 12.7), "half_hip", hip_from=.6, overhang_m=.35)]
    narrow(p, .5)
    return [slab(9.0, 9.14, .1, .24, 0, 4.0, "#8a5044"), *leaf(across(2.3, 5.1, 9.2), 1.2, .95, .4, 2.5, "#8a5a48", WHITE, ((.2, .8, .45, .92),)), *lit(across(2.3, 5.1, 9.2), [(3.0, 1.2, 1.2, 2.6, 2)], WHITE)]


@patch("247158812", WIO, "2013-05", "whitish plaster with a tinge of lilac, brown window frames, and the gables under the roof clad in dark brown boards")
def wioslarska9(p):
    paint(p, "#dcd7d6", trim="#dcd7d6", roof="#85604f", frame="#8d5a3f")
    tint(p, gable="#5d4839")
    anew(p)
    return lit(F, [(2.6, 1.5, y, y + 1.45, 2) for y in (2.2, 5.2)] + [(7.4, 1.5, y, y + 1.45, 2) for y in (2.2, 5.2)], "#8d5a3f")


# ---- ulica Wiejska 21 and houses whose measured body was drawn too wide

@patch("252113624", WIE, "2019-06", "the long side with the entrance: two storeys of windows, two of them bricked up with green panes, a shallow bay at the left and a door up a flight of steps at the right")
def wiejska21(p):
    without(p, lambda b: b["rect_m"][0] >= 9.0 and b["rect_m"][1] <= 10.65 and b["rect_m"][2] < 2.61)
    R, green = ((9.0, 0), (9.0, 14.4)), "#6c7a70"
    p["facades"] = dict(p.get("facades") or {}, right=dict(plain=True, openings=[]))
    lower(p, (8.7, 10.9, 2.6, 6.2, 0), keep=False)
    b = [slab(9.0, 9.6, 1.9, 4.9, 0, 4.3, "#c4b59d"), *lit(((9.6, 1.9), (9.6, 4.9)), [(1.2, 1.2, 2.5, 4.0, 2)], "#5a4a42")]
    b += lit(R, [(4.3, 1.1, 5.0, 6.4, 2), (6.4, 1.1, 5.0, 6.4, 2), (6.4, 1.1, 2.5, 4.0, 2), (12.6, 1.2, 2.5, 4.0, 2)], WHITE) + [on(R, 8.2, 9.2, y, y + 1.4, green, out=.04) for y in (2.5, 5.0)]
    b += [on(R, .02, 14.38, .0, 1.4, "#7a5348", out=.03)] + leaf(R, 10.9, 1.0, 1.7, 3.9, "#6a4638", WHITE, ((.25, .75, .5, .92),))
    return b + [slab(9.0, 10.3, 10.2, 13.4, .1, 1.65, "#9a9086"), *(slab(9.0, 10.2, 10.2 - .32 * (k + 1), 10.2 - .32 * k, -.1, 1.45 - .22 * k, "#9a9086") for k in range(6))] + railing_of(((10.25, 10.2), (10.25, 13.4)), 0, 3.2, 1.7, .1, "#6a4a40")


@patch("245948018", RYB, S24, "the house is only seven and a half metres wide and stands a little back: pale yellow walls, one window high up in the side to the street and a tiny one under the eave; the low part at the right lies behind", "Bladożółty dom z jednym oknem od ulicy, ul. Rybacka 28")
def rybacka28(p):
    anew(p, eave=8.0)
    p["storeys"] = []
    paint(p, "#e9e0ba", trim="#e9e0ba", roof="#76594d")
    p["roof"]["parts"] = [gabled("perpendicular", 10.2, (0, 7.5, 1.4, 11.0), "hip", overhang_m=.45)]
    lower(p, (-.3, 10.8, -.3, 1.4, 0), (7.5, 10.8, 1.3, 5.05, 0), (7.5, 10.8, 5.0, 9.9, 4.6), (-.3, 6.7, 11.0, 13.7, 4.8), keep=False)
    M = across(1.4, 0, 7.5)
    return lit(M, [(3.4, 1.3, 5.5, 7.0, 2), (3.4, .7, 7.35, 7.75, 1)], "#4d4a48") + lit(across(5.0, 0, 10.5), [(9.0, 1.3, 1.8, 3.1, 2)], "#4d4a48") + lit(((10.5, 5.0), (10.5, 9.5)), [(2.2, 1.3, 1.8, 3.1, 2)], "#4d4a48") + [on(M, .02, 7.48, 0, 1.3, "#8b5c4e", out=.03), on(M, .02, 7.48, 4.7, 4.85, "#cdbf94", out=.03)]


# ---- ulica Wioślarska 13, ulica Żeglarska

ZEG, GRZ, DAB, GAR, SWI, KNP = "ulica Żeglarska", "ulica Grzybieniowa", "ulica Dąbrowskiego", "ulica Garncarska", "ulica Świerkowa", "ulica Marii Konopnickiej"


@patch("247158789", WIO, "2013-05", "the walls are white; only the room built out at the right with its balcony is mint green")
def wioslarska13(p):
    for b in p["blocks"]:
        if b["color"] == "#b5d3b8" and b["rect_m"][2] < -1:
            b["color"] = b["top"] = "#bfe0d0"
    paint(p, "#eef0ea", trim="#eef0ea")
    return []


@patch("247156418", ZEG, A24, "the side to the crossing: a white-grey wall with two windows one above the other at the left, steps up to a door in the middle and at the right a room under a covered balcony", "Jasnoszary dom z krytym balkonem, ul. Żeglarska 25")
def zeglarska25(p):
    paint(p, "#dcdcd8", trim="#dcdcd8")
    R, brown = ((8.3, 0), (8.3, 9.2)), "#7a5444"
    p["facades"] = dict(p.get("facades") or {}, right=dict(plain=True, openings=[]))
    p["roof"]["parts"] = [gabled("parallel", 9.9, (0, 8.3, 0, 9.3))]
    b = lit(R, [(2.1, 1.1, 5.6, 7.0, 2), (2.1, 1.1, 2.6, 3.9, 2), (2.1, .7, 7.6, 8.0, 1), (6.6, 1.8, 5.2, 7.0, 3)], WHITE) + leaf(R, 4.5, .95, 1.6, 3.8, brown, WHITE, ((.2, .8, .5, .92),))
    b += [slab(8.3, 9.3, 5.3, 9.0, -.1, 4.55, "#dcdcd8"), *lit(((9.3, 5.3), (9.3, 9.0)), [(1.9, 1.6, 2.6, 3.9, 2)], WHITE), on(R, .02, 5.3, 0, 1.4, "#b7b5af", out=.02)]
    b += [on(((9.45, 4.2), (9.45, 9.1)), 0, 4.9, 4.65, 5.6, "#a59888", out=.03), slab(8.3, 9.5, 4.2, 9.1, 4.5, 4.68, "#a59888"), slab(8.2, 9.7, 4.0, 9.3, 7.35, 7.5, "#6a4a3e"), *(slab(9.33, 9.47, d, d + .14, 4.65, 7.35, brown) for d in (4.2, 6.6, 8.96))]
    return b + [slab(8.3, 9.4, 4.9 - .33 * (k + 1), 4.9 - .33 * k, -.1, 1.5 - .2 * k, "#a5a199") for k in range(7)] + railing_of(((9.4, 2.6), (9.4, 5.2)), 0, 2.6, 1.55, .1, "#5a5450")


@patch("247156430", ZEG, A24, "the room in the roof is as wide as the front, with two windows and slanting sides under a hipped roof of the same brown sheet")
def zeglarska21(p):
    without(p, lambda b: b["rect_m"][3] == 4.1 or b["rect_m"][2] < 1 and b["from_m"] > 5.2 and b["rect_m"][0] > 1)
    roof = p["colors"]["roof"]
    b = [slab(2.6, 8.0, .7, 5.0, 4.9, 6.9, "#c9bfa9"), tent([[2.2, .3], [8.4, .3], [8.4, 6.2], [2.2, 6.2]], [[4.0, 5.2], [6.6, 5.2]], 6.85, 8.9, roof)]
    return b + lit(across(.7, 2.6, 8.0), [(1.5, 1.2, 5.35, 6.55, 2), (3.8, 1.2, 5.35, 6.55, 2)], WHITE)


@patch("247156428", ZEG, "2017-09", "a mint-green boarded house with a gabled room in the roof and a small balcony, half hidden between two slim spruces", "Miętowy dom z facjatą, ul. Żeglarska 14")
def zeglarska14(p):
    mint, roof = "#b4d0c2", p["colors"]["roof"]
    paint(p, mint, trim="#e3e8e2")
    p["walls"] = "timber"
    narrow(p, .5)
    without(p, lambda b: b.get("shape") == "bush" and b["to_m"] > 3.2)
    b = [slab(5.0, 9.4, .5, 5.0, 3.4, 5.9, mint), slab(4.6, 9.8, -.1, 5.4, 5.85, 8.1, mint, shape="gable", top=roof), slab(5.6, 8.8, -.6, .6, 3.45, 3.6, "#9aa39d")]
    return b + leaf(across(.5, 5.0, 9.4), 2.2, 1.3, 3.65, 5.6, WHITE, WHITE, ((.1, .9, .1, .92),)) + railing_of(across(.5, 5.0, 9.4), .7, 3.7, 3.65, 1.0, "#5a625e")


@patch("247156447", ZEG, "2017-09", "the front has no balcony and no garage: a column of two windows right of the middle, two tiny ones beside it at the edge and two attic windows under the eave")
def zeglarska19(p):
    anew(p, keep=lambda b: b["rect_m"][2] > 2)
    p["storeys"] = []
    without(p, lambda b: b.get("shape") == "sphere")
    p["roof"]["parts"] = [gabled("parallel", 9.6, (0, 10.7, 0, 9.0))]
    return lit(F, [(6.3, 1.4, 5.5, 6.95, 2), (6.3, 1.4, 2.2, 3.65, 2), (9.6, .7, 5.8, 6.6, 1), (9.6, .7, 3.8, 4.5, 1), (2.9, .8, 7.5, 7.9, 1), (7.9, .8, 7.5, 7.9, 1)], WHITE)


@patch("247156449", ZEG, "2017-09", "the roof is of dark brown sheet, not wine red, and the windows have brown frames")
def zeglarska5(p):
    tint(p, roof="#5b4a47", frame="#7a5240")
    return []


@patch("247156422", ZEG, "2017-09", "the bushes stand beside the house and leave its front in view, with two more windows under the pergola")
def zeglarska1(p):
    without(p, lambda b: b.get("shape") == "bush" and b["rect_m"][1] > -.6)
    return lit(F, [(2.4, 1.1, 1.3, 2.8, 2), (4.6, 1.5, 1.3, 2.8, 2)], WHITE)


# ---- ulica Grzybieniowa, ulica Dąbrowskiego, ulica Garncarska, ulica Świerkowa

@patch("237779747", GRZ, S24, "the spruce at the right is a small round one and does not cover the garage")
def grzybieniowa13(p):
    narrow(p, .42)
    return []


@patch("237779724", GRZ, S24, "the walls are white, not cream, with brown window frames")
def grzybieniowa11(p):
    paint(p, "#f0efeb", trim="#f0efeb")
    repaint_top(p, "#ddd5bd", "#f0efeb")
    repaint_top(p, "#f1efe8", "#8a5a42")
    return []


@patch("237779655", GRZ, S24, "a broad dormer with a balcony before it under the clipped end of a long tiled roof, not a pointed gable; the bricks are a paler, mixed pink", "Dom z jasnej cegły z szeroką lukarną, ul. Grzybieniowa 8")
def grzybieniowa8(p):
    brick, roof = "#bf8d76", "#b87559"
    without(p, lambda b: b.get("shape") == "gable" and b["from_m"] == 4.0 or b["from_m"] > 3.9 and b["rect_m"][0] > 8 and b["rect_m"][1] < 14)
    repaint_top(p, p["colors"]["wall"], brick)
    paint(p, brick, trim=brick, roof=roof)
    p["roof"]["parts"] = [gabled("parallel", 8.6, (5.9, 16.8, 2.6, 12.3), "half_hip", hip_from=.55, overhang_m=.6), gabled("parallel", 7.0, (0, 6.2, 4.3, 12.3), overhang_m=.4)]
    p["eave_m"] = 4.2
    D = across(3.0, 9.0, 13.6)
    b = [slab(9.0, 13.6, 3.0, 7.0, 4.0, 6.3, brick), tent([[8.6, 2.5], [14.0, 2.5], [14.0, 8.6], [8.6, 8.6]], [[10.6, 5.6], [12.0, 5.6]], 6.25, 8.0, roof), slab(8.8, 13.5, -.2, 3.1, 3.95, 4.15, "#a5684f")]
    return b + lit(D, [(2.3, 2.2, 4.2, 6.1, 3)], "#6a4030") + railing_of(F, 9.05, 13.25, 4.15, .12, "#3f3a38", slab_color="#a5684f")


@patch("237779631", GRZ, S24, "pale cream plaster over a foot of brown stone; the roof is broken at the ridge, the left slope runs up higher than the right one, with a slanting window in the step; the window frames are dark", "Kremowy dom o złamanym szczycie, ul. Grzybieniowa 5")
def grzybieniowa5(p):
    anew(p, back=-.02, eave=4.4)
    wall, roof, dark = "#eee4c8", "#6d5a50", "#4a3a34"
    paint(p, wall, trim=wall, roof=roof, plinth="#97837a")
    without(p, lambda b: b.get("shape") == "bush")
    p["plinth_m"] = 1.2
    p["roof"] = dict(overhang_m=0, parts=[dict(kind="flat", ridge="parallel", ridge_m=4.45)])
    b = lean_roof(0, 8.0, 0, 10.2, 5.9, 8.9, wall, roof, over=(.7, .5)) + lean_roof(7.6, 13.1, 0, 10.2, 7.3, 4.6, wall, roof, over=(.5, .8))
    b += lit(F, [(2.4, 1.9, 4.0, 5.4, 2), (5.7, .9, 3.9, 5.4, 1), (2.3, 1.7, 1.4, 2.5, 2), (5.7, .8, 1.3, 2.6, 1), (5.5, 1.1, 6.9, 7.5, 1), (11.9, 1.6, 2.7, 4.2, 2), (9.9, 1.1, 3.8, 4.2, 2)], dark)
    b += [face(F, [(8.3, 5.6), (9.9, 5.6), (9.9, 5.95), (8.3, 6.6)], dark, out=.03), face(F, [(8.4, 5.68), (9.8, 5.68), (9.8, 5.9), (8.4, 6.48)], GLASS, out=.05)] + leaf(F, 8.5, 1.0, 1.9, 4.1, "#5f4335", None, ((.2, .8, .4, .92),))
    b += plank_rail(F, -.6, 4.2, 3.3, 1.2, "#8a7a6c", slab_color="#d9cfb0", rows=4) + [slab(7.7, 9.4, -1.3, 0, -.1, 1.88, "#a0897c"), *(slab(8.0, 9.2, -1.3 - .3 * (k + 1), -1.3 - .3 * k, -.1, 1.65 - .25 * k, "#a0897c") for k in range(6))]
    return b + [slab(9.4 + .3 * k, 10.0 + .3 * k, -1.4, -.8, .1, .9 + .2 * (k % 2), c, shape="bush", top=c) for k, c in enumerate(("#b04a48", "#6f8a4d", "#c25a50"))]


@patch("237779599", GRZ, S24, "the blue spruce is slim and stands to the right of the garage")
def grzybieniowa4(p):
    narrow(p, .42)
    return []


@patch("244139888", DAB, A24, "grey-brown boards, a small and two larger windows in broad white frames and no door towards the street; the thujas drawn before the house are gone and low shrubs grow there")
def dabrowskiego4(p):
    without(p, lambda b: b.get("shape") == "cone")
    paint(p, "#a09789", trim="#efece4", roof="#ad6a4e")
    p["storeys"], p["front"]["doors"] = [], []
    b = lit(F, [(1.2, 1.1, 1.8, 2.45, 2), (3.9, 1.1, 1.05, 2.5, 2), (5.7, 1.0, 1.05, 2.5, 2)], WHITE, case="#efece4", wide=.12)
    return b + [slab(3.0 + .7 * k, 3.9 + .7 * k, -1.2 - .2 * (k % 2), -.5, -.2, .8 + .3 * (k % 3), "#64793f", shape="bush", top="#7a8f50") for k in range(6)]


@patch("244139889", DAB, A24, "a small gabled porch on white columns before the oak door and above it a dormer with a glazed triangle, not one wide pediment; dark grey tiles on the roof")
def dabrowskiego4a(p):
    roof = "#4b4e55"
    tint(p, roof=roof)
    without(p, lambda b: b["rect_m"][0] in (2.0, 2.3, 3.0) and b["from_m"] > 3.4 or b.get("shape") == "column" or b["color"] == "#f1efe8" and b["rect_m"][3] < .5 and b["to_m"] == 3.5 or b.get("shape") == "gable" or b["color"] == "#54606e")
    b = [slab(t, t + .28, d, d + .28, .7, 3.0, "#f1efe8") for t in (3.5, 7.0) for d in (.1, 2.6)] + [slab(3.3, 7.5, 0, 3.3, 2.95, 3.15, "#d9a86c"), slab(3.0, 7.8, -.4, 5.2, 3.1, 4.6, "#d9a86c", shape="gable", top=roof)]
    b += [slab(3.6, 7.2, 4.4, 8.0, 3.7, 5.2, "#dfe2e6"), slab(3.1, 7.7, 3.8, 9.4, 5.15, 6.9, "#dfe2e6", shape="gable", top=roof)]
    G = across(3.8, 3.1, 7.7)
    return b + [face(G, [(1.1, 5.35), (3.5, 5.35), (2.3, 6.35)], "#6a4a3c", out=.05), face(G, [(1.35, 5.43), (3.25, 5.43), (2.3, 6.22)], GLASS, out=.07)]


@patch("244139893", DAB, A24, "white rough plaster from the ground up, three plain windows with narrow grey frames and no red bands", "Biały dom szczytem do ulicy, ul. Dąbrowskiego 9")
def dabrowskiego9(p):
    without(p, lambda b: b["rect_m"][3] < .3 and b["rect_m"][2] > -.5)
    paint(p, "#eeede8", trim="#eeede8", plinth="#e3e2dc", frame="#77787a")
    p["storeys"] = []
    p["roof"]["parts"] = [{k: v for k, v in q.items() if k != "gable_windows"} for q in p["roof"]["parts"]]
    return lit(F, [(1.5, .85, 1.0, 2.2, 1), (3.5, 1.2, .9, 2.2, 2), (2.6, .8, 3.7, 4.5, 2)], "#77787a", sill="#cfcec9")


@patch("246799404", GAR, A24, "the roof is of dark brown tiles")
def garncarska17(p):
    tint(p, roof="#5a4640")
    return []


@patch("1085122154", SWI, A24, "a low white garage with a flat roof and a brown gate stands before the left half of the gable, a tall balcony window opens onto its roof")
def swierkowa4(p):
    p["storeys"] = []
    lower(p, (-.3, 4.96, -.3, 1.6, 2.95), (4.9, 10.7, -.3, 1.6, .05), keep=False)
    p["roof"]["parts"] = [gabled("perpendicular", 7.8, (.9, 10.4, 1.6, 12.3), overhang_m=.5)]
    without(p, lambda b: b["rect_m"][2] < 1 and b["rect_m"][3] > -.2)
    M = across(1.6, 0, 10.4)
    b = [slab(-.2, 5.2, -.25, 1.6, 2.85, 3.1, "#a9a5a0"), on(F, 1.4, 4.0, .02, 2.3, "#6b4a40", out=.04), *(on(F, 1.45, 3.95, .45 * k, .45 * k + .03, "#573a31", out=.055, near=.03) for k in range(1, 5))]
    return b + lit(M, [(5.2, 1.0, 3.3, 5.5, 1), (7.6, 1.2, 1.1, 2.4, 2)], "#4a3d3a")


# ---- ulica Konopnickiej, ulica Cicha, the Uhlans' street

@patch("247399578", KNP, S24, "the upper floor lies in a low roof with three broad dormers: the wall ends under a balcony at six metres, it does not run up to the roof at the right end")
def konopnickiej4a(p):
    p["eave_m"] = 6.3
    p["roof"]["parts"] = [gabled("parallel", 10.6, (0, 15.0, 0, 12.8), overhang_m=.5)]
    return []


@patch("247399583", KNP, A24, "a balcony under a recess on the first floor with a three-light window, the same window below it; the tree hides only the right half of the house")
def konopnickiej3a(p):
    for b in p["blocks"]:
        if b.get("shape") == "bush":
            b["rect_m"] = [round(b["rect_m"][0] + 3.6, 3), round(b["rect_m"][1] + 3.6, 3), *b["rect_m"][2:]]
    anew(p)
    b = [on(F, .5, 5.4, 4.9, 7.7, "#b89f55", out=.015)] + railing_of(F, .3, 5.6, 4.85, 1.0, "#6a5a40", slab_color="#cbb978")
    return b + lit(F, [(2.9, 2.6, 5.0, 6.95, 3), (2.7, 2.5, 2.3, 3.9, 3), (7.9, 1.4, 5.4, 6.9, 2), (7.9, 1.4, 2.4, 3.9, 2), (2.8, .8, .5, .95, 1)], WHITE)


@patch("247399584", KNP, A24, "the long side has a row of white windows of three sizes and no door")
def konopnickiej7(p):
    R = ((6.2, 0), (6.2, 31.6))
    without(p, lambda b: b["rect_m"][0] >= 5.9 and b["rect_m"][1] <= 7.5 and b["to_m"] < 3.05)
    p["facades"] = dict(p.get("facades") or {}, right=dict(plain=True, openings=[]))
    return lit(R, [(3.6, .8, 2.0, 2.6, 1), (9.9, 1.8, 1.0, 2.7, 2), (14.0, 1.2, .95, 1.95, 2), (17.3, 1.2, .95, 1.95, 2), (21.6, 1.9, 1.0, 2.7, 2), (26.0, 1.4, 1.0, 2.5, 2), (29.2, 1.4, 1.0, 2.5, 2)], WHITE, sill="#6a4a42")


@patch("247407874", KNP, A24, "at the right a room built out with a wide four-light window and a boarded balcony on its roof before a flat dormer; at the left one window and no door", "Biały dom z balkonem na wykuszu, ul. Marii Konopnickiej")
def konopnickiej_white(p):
    p["storeys"] = [dict(sill_m=1.3, height_m=1.5, width_m=1.4, bays_t_m=[2.4])]
    p["front"]["doors"] = []
    B = across(-1.3, 4.4, 9.0)
    b = [slab(4.4, 9.0, -1.3, .1, -.1, 3.55, "#eceae6"), slab(4.2, 9.2, -1.5, .3, 3.5, 3.7, "#a5595a"), slab(4.8, 8.6, 1.0, 5.0, 3.9, 6.2, "#eceae6"), slab(4.5, 8.9, .7, 5.4, 6.2, 6.35, "#a5595a")]
    b += lit(B, [(2.7, 2.6, 1.4, 2.95, 4), (.6, .6, 1.4, 2.95, 1)], WHITE) + lit(across(1.0, 4.8, 8.6), [(1.9, 2.0, 4.0, 5.9, 3)], WHITE)
    return b + plank_rail(B, .0, 4.6, 3.72, -.05, "#9a5a55", rows=4, slab_color="#a5595a", ends=False) + [on(l, 0, 1.3, y, y + .17, "#9a5a55", out=0, near=-.05) for l in (((4.45, 0), (4.45, -1.3)), ((8.95, -1.3), (8.95, 0))) for y in (3.79, 4.03, 4.27, 4.5)]


@patch("246799386", "ulica Cicha", A24, "the tiles are a dark brownish cherry, not red")
def cicha11(p):
    tint(p, roof="#5f403d")
    return []


ULA = "ulica 1 Pułku Ułanów Krechowieckich"


@patch("245272631", ULA, A24, "a low white shop with a flat roof: a red fascia along the right part, an empty red board and a brown double door under it; no grey gable", "Sklep z czerwoną markizą, ul. 1 Pułku Ułanów Krechowieckich 1A")
def ulans1a(p):
    p["storeys"], p["front"] = [], dict(doors=[])
    for key in ("facades", "ground_m", "ground_walls"):
        p.pop(key, None)
    p["colors"].pop("ground", None)
    paint(p, "#eceae5", trim="#eceae5", plinth="#8f8b84")
    b = [slab(1.8, 8.3, -.7, .1, 2.75, 3.65, "#b5303a"), on(F, 2.3, 4.4, .55, 2.65, "#e6dcd0", out=.04), on(F, 2.5, 4.2, .75, 2.45, "#b23a38", out=.06)]
    b += [on(F, 5.0, 6.9, .05, 2.45, "#4d3730", out=.05), *(on(F, a, a + .82, .15, 2.35, "#3f2c27", out=.065, near=.03) for a in (5.08, 6.0))] + lit(F, [(1.1, 1.0, 1.0, 2.3, 2), (7.6, .7, 1.0, 2.3, 1)], WHITE)
    return b + [slab(t, t + .4, -1.2, -.8, 0, .4, "#6a5a50") for t in (2.9, 4.4)] + [slab(t - .05, t + .45, -1.25, -.75, .35, 1.3, "#5f7a45", shape="cone", top="#6f8a50") for t in (2.9, 4.4)]


@patch("245272569", ULA, A24, "a house for two families under a low hipped roof with very wide eaves, its walls overgrown with vines that turn yellow at the right; brick posts and a red fence before it", "Dom w winorośli pod szerokim okapem, ul. 1 Pułku Ułanów Krechowieckich 7A")
def ulans7a(p):
    p["eave_m"] = 6.9
    p["roof"] = dict(overhang_m=1.2, parts=[gabled("parallel", 8.7, (0, 21.1, 0, 11.6), "hip", overhang_m=1.2)])
    p["storeys"] = []
    p["front"] = dict(doors=[])
    tint(p, roof="#6b5347")
    b = lit(F, [(t, 1.5, 4.9, 6.2, 2) for t in (4.6, 8.0, 13.1, 16.6)] + [(t, 1.5, 1.4, 2.8, 2) for t in (3.0, 8.0, 13.1, 18.0)], WHITE) + railing_of(F, 6.0, 10.4, 4.0, 1.1, "#6a5a50") + leaf(F, 10.6, 1.0, .45, 2.6, "#6a4638", WHITE, ((.2, .8, .5, .92),))
    greens, golds = ("#57733c", "#668446", "#4d6a38"), ("#a3a045", "#b3a84a", "#8f9540")
    for k in range(78):                                         # leaves on trellises before the wall, thick below and thinner between the windows above
        t, y = .3 + (k * 7 % 26) * .78, .1 + (k // 26) * 1.35
        if y < 2.6 and abs(t - 10.4) < .9 or y > 2.6 and k % 3 == 1:
            continue
        b.append(slab(t, t + 1.25, -.75 - .12 * (k % 3), -.05, y, y + 1.6, (golds if t > 13.6 else greens)[k % 3], shape="bush", top=("#c2b85a" if t > 13.6 else "#7a9a52")))
    for k in range(6):
        b.append(slab(.2 + 3.4 * k, .65 + 3.4 * k, -4.6, -4.15, -.1, 1.6, "#9a5a48"))
    return b + [slab(.65 + 3.4 * k, 3.6 + 3.4 * k, -4.4, -4.36, y, y + .06, "#8a4038") for k in range(5) for y in (.35, 1.25)] + [slab(.8 + 3.4 * k + .27 * i, .83 + 3.4 * k + .27 * i, -4.4, -4.36, .2, 1.4, "#8a4038") for k in range(5) for i in range(11)]


@patch("430333953", ULA, A24, "the long low part has only a row of small windows high under its flat roof; from the fifteenth metre the building is three storeys high, with broad windows", "Dawny budynek koszarowy z wysokim skrzydłem, ul. 1 Pułku Ułanów Krechowieckich 17")
def ulans17(p):
    p["storeys"], p["front"] = [], dict(doors=[])
    p["eave_m"] = 5.45
    p["roof"] = dict(p["roof"], parts=[dict(kind="flat", ridge="parallel", ridge_m=5.5)])
    wall = p["colors"]["wall"]
    b = [slab(15.2, 25.5, 0, 8.1, 5.3, 8.9, wall), slab(15.0, 25.7, -.2, 8.3, 8.9, 9.1, "#6a6a6c")]
    b += lit(F, [(t, .75, 3.75, 4.4, 1) for t in (.6, 2.4, 4.4, 6.2, 8.0, 10.3, 12.2, 14.0)] + [(t, 1.7, y, y + 1.6, 2) for t in (17.0, 20.3, 23.6) for y in (4.0, 6.5)] + [(t, 1.3, 1.8, 2.7, 2) for t in (17.0, 20.3, 23.6)], WHITE, sill="#a98a78")
    return b + lit(((25.5, 0), (25.5, 8.1)), [(t, 1.5, y, y + 1.5, 2) for t in (2.2, 5.9) for y in (1.5, 4.0, 6.5)], WHITE) + lit(((15.2, 8.1), (15.2, 0)), [(4.0, 1.2, 6.6, 7.9, 2)], WHITE)


# ---- corners of the market square and Mostowa

@patch("244872933", "ulica Polna", "2025-08", "the wall to Polna runs askew to the market front; the yellow courses, which had floated before it, lie on the wall itself")
def market20(p):
    corners = {"F": ((0, 0), (14.544, .275)), "R": ((14.544, .275), (15.655, 12.092))}
    laid, rest = [], []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        side = "R" if t0 >= 15.69 and d1 <= 12.11 and t1 < 16 else "F" if d1 <= .001 and d0 > -.2 and t0 >= 0 else None
        if b["color"] != "#cdb27e" or side is None:
            rest.append(b)
            continue
        s0, s1 = (d0, d1) if side == "R" else (t0, t1)
        long, out = (12.1, 11.869) if side == "R" else (15.7, 14.546), t1 - 15.7 if side == "R" else -d0
        s0, s1 = (max(0, s * long[1] / long[0]) for s in (s0, s1))
        laid.append(on(corners[side], s0, s1, b["from_m"], b["to_m"], b["color"], out=round(max(out, .025), 3), near=-.02, **({"pattern": b["pattern"]} if b.get("pattern") else {})))
    p["blocks"] = rest
    return laid


@patch("245475058", "ulica Mostowa", S24, "a white house of two storeys along the side street, windows in brown frames; only the end towards Mostowa is low, under a roof that slopes down to it", "Biały dom piętrowy z niskim skrzydłem, ul. Mostowa 22")
def mostowa22(p):
    wall, roof, brown = "#efeeea", p["colors"]["roof"], "#7d4f3e"
    p["eave_m"] = 7.2
    p["roof"]["parts"] = [gabled("perpendicular", 9.3, (0, 7.6, 5.0, 16.1), overhang_m=.35)]
    lower(p, (-.3, 7.66, -.3, 5.0, 3.4, wall), (7.6, 10.1, -.3, 9.8, 3.1, wall), keep=False)
    p["facades"] = dict({k: v for k, v in (p.get("facades") or {}).items() if k != "left"}, left=dict(plain=True, openings=[]))
    L = ((0, 16.1), (0, 0))
    b = [wedge(0, 7.6, 0, 5.0, 3.35, 3.5, 7.25, wall, top=roof), wedge(7.6, 9.8, 0, 4.85, 3.05, 3.1, 7.0, wall, top=roof), wedge(7.6, 9.8, 4.85, 9.6, 3.05, 7.0, 3.1, wall, top=roof)]
    b += lit(L, [(3.6, 2.2, 1.35, 2.9, 3), (8.0, 1.4, 1.6, 3.0, 2), (12.6, 1.3, 1.4, 2.8, 2), (3.6, 1.6, 4.9, 6.4, 2), (8.0, 1.4, 4.9, 6.4, 2)], brown, case="#a56a55", wide=.1)
    b += lit(F, [(1.9, 1.3, 1.45, 2.85, 2), (7.6, 1.2, 1.45, 2.75, 2)], WHITE) + leaf(F, 4.9, 1.15, .82, 2.95, "#5a4036", WHITE, ((.2, .8, .55, .92),))
    p["storeys"], p["front"] = [], dict(doors=[])
    return b


# ---- ulica Kościuszki, ulica Wojska Polskiego, ulica Partyzantów

@patch("250091706", "ulica Kościuszki", S24, "the side to the street is a pale cream with two brown bands, a narrow window beside a broad one on each floor")
def kosciuszki15(p):
    wall, band, L = "#e3dac3", "#8f6552", ((0, 8.9), (0, 0))
    paint(p, wall, trim=wall)
    p["facades"] = dict(p.get("facades") or {}, left=dict(plain=True, openings=[]))
    b = [on(L, .02, 8.88, y, y + .28, band, out=.02) for y in (5.25, 8.05)] + lit(L, [(7.3, 1.5, 5.95, 7.4, 2), (7.3, 1.5, 3.4, 4.85, 2), (7.3, 1.4, .95, 2.0, 2), (3.9, .7, 5.95, 7.4, 1), (3.9, .7, 3.4, 4.85, 1), (1.6, 1.2, 3.4, 4.85, 2), (1.6, 1.2, .95, 2.0, 2), (1.6, .7, 8.4, 8.75, 1), (7.3, .7, 8.4, 8.75, 1)], WHITE)
    return b


@patch("250081595", "ulica Kościuszki", S24, "both halves are plastered pale yellow; at the left end of the side to the street the upper floor opens in a deep loggia with a rail and flowers", "Jasnożółty dom z loggią, ul. Kościuszki 18")
def kosciuszki18(p):
    wall, R = "#e3dcb8", ((8.6, 0), (8.6, 9.9))
    old = p["colors"]["wall"]
    paint(p, wall, trim=wall, plinth="#9a7365")
    repaint_top(p, old, wall)
    p["facades"] = dict(p.get("facades") or {}, right=dict(plain=True, openings=[]))
    b = [on(R, .5, 4.6, 3.95, 6.85, "#8d8468", out=.02), on(R, .5, 4.6, 6.85, 7.05, "#6a4a3f", out=.35), slab(8.6, 9.15, .45, .7, 3.9, 6.9, wall), slab(8.6, 9.15, 4.5, 4.75, 3.9, 6.9, wall)] + railing_of(R, .5, 4.7, 3.95, .55, "#5a4d45")
    b += [slab(9.15, 9.4, .7 + .5 * k, 1.1 + .5 * k, 4.55, 4.95, c, shape="bush", top=c) for k, c in enumerate(("#c0504a", "#6f8a4d", "#d0605a", "#7a944f", "#b84a55", "#6f8a4d", "#cf6a5a"))]
    b += lit(R, [(1.6, 1.0, 4.1, 6.0, 1), (3.3, 1.4, 4.7, 6.0, 2), (2.6, 2.0, 1.55, 2.95, 3), (6.3, 1.2, 4.6, 5.95, 2), (9.0, 1.2, 4.6, 5.95, 2), (6.3, 1.2, 1.55, 2.95, 2), (9.0, 1.2, 1.55, 2.95, 2), (7.7, .6, 6.5, 6.9, 1)], WHITE)
    return b


@patch("247403656", "ulica Partyzantów", A24, "the roof runs on without a gable in the middle; the gabled box at the left end is a building of its own on the map and had been drawn a second time here; one window under the eave beside it, then the built-out room under its boarded balcony")
def partyzantow20(p):
    without(p, lambda b: b["rect_m"][1] < 3.9 and b["rect_m"][2] > -1 or b.get("shape") == "gable" and b["rect_m"][1] < 3.9 or 4.4 < b["rect_m"][0] < 6 and b["from_m"] < 3 and b["rect_m"][2] > 1)
    p["storeys"] = []
    wall, roof = p["colors"]["wall"], p["colors"]["roof"]
    for b in p["blocks"]:
        if b["rect_m"][2] > -1 and b["rect_m"][0] >= 4.2 and b["from_m"] > 3.5:
            b["rect_m"] = [round(b["rect_m"][0] - 1.5, 3), round(b["rect_m"][1] - 1.5, 3), *b["rect_m"][2:]]
        elif b["rect_m"][:3] == [3.4, 6.9, 1.2]:
            b["rect_m"], b["top"] = [3.3, 6.9, 0, 2.3], roof
    return lit(across(2.2, 0, 10.2), [(1.7, 1.5, 1.2, 2.6, 2), (8.6, 1.4, 1.2, 2.6, 2)], WHITE) + lit(F, [(5.1, 1.7, 1.1, 2.6, 2)], WHITE)


@patch("245867436", "ulica Wojska Polskiego", "2017-09", "the tall middle has a window on each of its two upper floors, a glazed door in a grey frame up a flight of steps and a shop window on either side; the foot of the house is brick red")
def wojska29a(p):
    paint(p, "#eeebe3", trim="#eeebe3", plinth="#a25c48")
    repaint_top(p, "#a9a093", "#eeebe3")
    without(p, lambda b: b["color"] in ("#55514c", "#d9d6cb", "#d3cfc4") or b["rect_m"][3] <= 0 and b["to_m"] < 1)
    p["storeys"], p["front"] = [], dict(doors=[])
    M, T = across(2.25, 0, 9.5), across(-.02, 0, 9.5)
    b = lit(M, [(1.45, 1.7, 1.35, 3.0, 1), (8.4, 1.7, 1.35, 3.0, 1), (1.45, 1.5, 4.3, 5.4, 2), (8.4, 1.5, 4.3, 5.4, 2)], "#7d7f82") + lit(T, [(5.05, 2.1, 4.3, 5.6, 2), (5.05, 1.7, 6.5, 7.6, 2)], WHITE)
    b += [slab(2.8, 7.3, -.02, 2.3, -.1, 3.35, "#eeebe3"), on(T, 2.8, 7.3, .0, .9, "#a25c48", out=.02), on(T, 3.9, 6.2, .9, 3.2, "#75787b", out=.04), *(on(T, a, a + .62, 1.0, 3.1, GLASS, out=.06, near=.02) for a in (4.0, 4.74, 5.48))]
    return b + [slab(3.3 - .3 * k, 6.8 + .3 * k, -.9 - .32 * k, -.02, -.1, .88 - .22 * k, "#a79f98") for k in range(4)]


# ---- the seventeen that round forty-two had left as different

NAD, LAZ, KAS, SLO, WYP = "ulica Nadrzeczna", "ulica Łazienna", "ulica Kasztanowa", "ulica Słowackiego", "ulica Wypusty"


@patch("247402154", KAS, S24, "at the left a flat dormer over a row of four brown-framed windows, at the right a tall boarded gable that rises from the eave; no door towards the street")
def kasztanowa5(p):
    wall, roof, oak = "#4a3f3c", p["colors"]["roof"], "#b5835a"
    anew(p, back=-.4)
    b = [slab(3.7, 6.3, 1.2, 4.4, 4.5, 6.5, wall), slab(3.4, 6.6, .8, 5.0, 6.45, 6.62, roof), slab(7.9, 12.4, -.25, 5.0, 0, 4.3, wall), slab(7.5, 12.8, -.7, 6.0, 4.25, 8.4, wall, shape="gable", top=roof)]
    b += lit(across(1.2, 3.7, 6.3), [(1.3, 1.7, 4.95, 6.2, 2)], oak) + lit(F, [(1.6, 1.3, 1.3, 2.8, 2), *((t, .95, 1.2, 2.8, 1) for t in (3.9, 5.0, 6.1, 7.2))], oak)
    return b + lit(across(-.25, 7.9, 12.4), [(2.7, 1.3, 1.3, 2.8, 2)], oak) + lit(across(-.7, 7.9, 12.4), [(2.25, 1.1, 5.3, 6.7, 2)], oak)


@patch("247403354", KAS, S24, "a steep dark roof with clipped ends over white boards; the room built out in the middle has a row of four lights in brown frames, and a boarded dormer stands behind it")
def kasztanowa34(p):
    anew(p, back=-.6)
    wall, roof, dark = "#eeece6", "#4c4a4b", "#6a4638"
    paint(p, wall, trim="#7a4d40", roof=roof, plinth="#8d7a70")
    p["storeys"] = []
    p["roof"]["parts"] = [gabled("parallel", 8.2, (0, 10.2, 2.1, 12.5), "half_hip", hip_from=.5)]
    lower(p, (2.9, 7.2, -.3, 2.15, 3.5))
    M = across(2.1, 0, 10.2)
    b = [slab(2.9, 7.2, -.3, 2.2, 3.5, 3.68, dark), slab(3.6, 6.6, 2.4, 6.0, 3.6, 6.0, wall), slab(3.3, 6.9, 2.0, 6.4, 6.0, 6.18, roof)]
    return b + lit(F, [(3.9 + .82 * k, .74, 1.35, 3.0, 1) for k in range(4)], dark) + lit(M, [(8.6, 1.4, 1.35, 2.9, 2), (1.6, 1.3, 1.35, 2.9, 2)], dark) + lit(across(2.4, 3.6, 6.6), [(1.5, 1.4, 4.1, 5.4, 2)], WHITE)


@patch("247403348", KAS, S24, "a roof of old purple-brown sheet with clipped ends and a boarded gable room in the middle of it; the boards are nearly black and the windows framed in yellow")
def kasztanowa26(p):
    wall, roof = "#5a5049", "#81727a"
    paint(p, wall, trim="#6a5e55", roof=roof)
    p["storeys"] = [dict(sill_m=1.1, height_m=1.5, width_m=1.3, bays_t_m=[2.7, 11.2])]
    p["front"]["doors"][0]["t_m"] = 7.4
    p["roof"]["parts"] = [gabled("parallel", 8.4, (0, 13.9, 0, 8.1), "half_hip", hip_from=.55)]
    b = [slab(4.6, 9.2, .9, 4.6, 3.6, 6.0, wall), slab(4.2, 9.6, .4, 5.0, 5.95, 8.2, wall, shape="gable", top=roof)]
    return b + lit(across(.9, 4.6, 9.2), [(1.5, .9, 4.3, 5.6, 2), (3.1, .9, 4.3, 5.6, 2)], "#d0b878") + lit(F, [(5.3, 1.1, 1.1, 2.6, 2)], "#d0b878")


@patch("244856031", NAD, A24, "a two-light window in the middle of the room under the balcony, a white one to the left of it and a narrow one at the right")
def nadrzeczna114(p):
    without(p, lambda b: b["color"] in ("#4d5a62", "#53616a", "#f1efe8", "#54433c", WHITE) and b["rect_m"][3] < -.9 and b["to_m"] < 3.4)
    p["storeys"] = []
    tint(p, frame=WHITE)
    return lit(across(-1.0, 4.4, 9.2), [(2.5, 1.9, 1.2, 2.95, 2)], WHITE) + lit(F, [(2.7, 1.7, 1.2, 2.9, 2), (10.4, .8, 1.2, 2.9, 1)], WHITE)


@patch("244850498", NAD, A24, "the roof is of old grey-brown sheet; one window at the left, a low one in the middle, two close together at the right")
def nadrzeczna2(p):
    tint(p, roof="#8a786e")
    p["storeys"] = [dict(sill_m=1.0, height_m=1.55, width_m=1.05, bays_t_m=[2.4]), dict(sill_m=1.0, height_m=1.55, width_m=.95, bays_t_m=[7.3, 8.9])]
    return []


@patch("246795336", NAD, A24, "the roof is of dark maroon-brown sheet, not red")
def nadrzeczna134(p):
    tint(p, roof="#583c37")
    repaint_top(p, "#694239", "#583c37")
    return []


@patch("244856022", NAD, A24, "a panel of brown boards at the left end beside the upper window, a brown foot of the wall and white two-light windows")
def nadrzeczna124(p):
    without(p, lambda b: b["rect_m"][3] <= .001 and b["rect_m"][2] > -.3 and b["rect_m"][1] < 5.2)
    return [on(F, .1, 1.75, 4.35, 5.6, "#94603f", out=.03), *(on(F, .1, 1.75, 4.35 + .21 * k, 4.37 + .21 * k, "#7a4c32", out=.04) for k in range(1, 6)), on(F, .02, 10.08, 0, .8, "#94705a", out=.02)] + lit(F, [(2.9, 1.8, 4.3, 5.65, 2), (2.9, 1.8, 1.6, 2.95, 2)], WHITE)


@patch("244856027", NAD, A24, "two balconies one over the other in a recess of the right half, at the levels of the two upper floors, and two slanting windows under the ridge", "Miętowy dom z ostrym szczytem, ul. Nadrzeczna 110")
def nadrzeczna110(p):
    anew(p)
    brown = "#5f4034"
    b = [face(F, [(5.5, .4), (9.4, .4), (9.4, 5.9), (8.05, 7.5), (5.5, 7.5)], "#a3cdb6", out=.012)] + [c for y, s1 in ((2.55, 9.5), (5.25, 8.9)) for c in plank_rail(F, 5.45, s1, y, 1.0, brown, slab_color="#a9d0bb")]
    b += lit(F, [(2.9, 1.5, 5.6, 6.8, 2), (2.9, 1.6, 2.8, 4.7, 2), (2.9, 1.4, .6, 1.7, 2), (6.7, 1.6, 5.3, 7.1, 2), (7.2, 2.4, 2.6, 4.5, 3), (7.2, 2.0, .45, 2.1, 3)], brown)
    return b + [face(F, q, brown, out=.03) for q in ([(3.7, 8.2), (4.35, 8.2), (4.35, 9.3)], [(5.55, 8.2), (6.2, 8.2), (5.55, 9.3)])]


@patch("244854876", NAD, A24, "a grey foot with two small windows, over it two broad ones in the low front part")
def nadrzeczna70(p):
    without(p, lambda b: b["rect_m"][3] < .4 and b["rect_m"][2] > -.35 and b["to_m"] < 4.0)
    G = ((0, .1), (8.5, 0))
    return [on(G, .02, 8.48, 0, 1.4, "#9a9b9c", out=.02)] + lit(G, [(2.7, 1.4, 2.15, 3.45, 2), (5.6, 1.4, 2.15, 3.45, 2), (2.4, 1.0, .45, 1.1, 2), (5.4, 1.0, .45, 1.1, 2)], WHITE)


@patch("439564777", SLO, A24, "the front is faced with sand-coloured brick of many shades; three dark-framed windows and a dark green door in the second place", "Niski dom z piaskowej cegły, ul. Juliusza Słowackiego 10")
def slowackiego10(p):
    p["storeys"], p["front"]["doors"] = [], []
    paint(p, "#b3927a", trim="#b3927a", plinth="#a3a19d")
    p["walls"] = "brick"
    spots = [(s, y) for y in range(17) for s in range(y % 2, 19, 5) if not ((s * .5 + .3) % 2.4 > 1.9 or any(a < s * .5 + .6 and s * .5 < z and 2 <= y <= 12 for a, z in ((1.5, 2.7), (3.2, 4.8), (5.1, 6.9), (7.8, 9.4))))]
    b = [on(F, .1 + .5 * s, .55 + .5 * s, .75 + y * .2, .95 + y * .2, ("#c9ad92", "#9d7862", "#d3bca0")[k % 3], out=.034) for k, (s, y) in enumerate(spots)]
    b += lit(F, [(2.1, .9, 1.35, 3.15, 1), (6.0, 1.5, 1.35, 3.15, 2), (8.6, 1.3, 1.35, 3.15, 2)], "#3a3d42") + leaf(F, 4.0, 1.2, .55, 3.1, "#24463c", "#3a3d42", ((.15, .85, .15, .92),))
    return b


@patch("440050182", WYP, A24, "the right half behind the balconies is a pale leaf green; the blue spruce beside the drive is slimmer")
def wypusty62(p):
    repaint_top(p, "#74a06c", "#a5c795")
    paint(p, "#a9ae66", trim="#a9ae66")
    narrow(p, .5)
    return []


@patch("250081577", LAZ, A24, "a broad field of brown boards runs across both floors behind the balconies between two white edges")
def lazienna58(p):
    anew(p)
    p["storeys"] = []
    b = [on(F, 1.2, 9.1, y, y + 2.3, "#a4694c", out=.02) for y in (3.0, 5.8)] + [c for y in (2.95, 5.75) for c in railing_of(F, 1.2, 9.3, y, 1.1, "#5a4a42", slab_color="#c9c4b8")]
    return b + lit(F, [(2.7, 1.7, y + .6, y + 2.05, 2) for y in (3.0, 5.8)] + [(7.2, 2.5, y + .1, y + 2.05, 3) for y in (3.0, 5.8)], WHITE, out=.03) + lit(F, [(2.7, 1.4, .9, 2.0, 2), (7.2, 1.8, .9, 2.0, 2)], WHITE)


@patch("250086556", LAZ, A24, "the left part stands out two floors high with a terrace on its roof; the right part, set back, has a small balcony up a flight of steps; a brick-red foot of the wall", "Dom bliźniaczy z tarasem, ul. Łazienna 66")
def lazienna66(p):
    anew(p, back=-.3)
    wall = "#dcd5c8"
    paint(p, wall, trim=wall, plinth="#a06a5a")
    p["storeys"], p["plinth_m"] = [], .9
    p["roof"]["parts"] = p["roof"]["parts"][:1]
    lower(p, (-.3, 4.45, -.3, 3.02, 5.25))
    M, rail = across(3.0, 0, 8.1), "#8a6a5a"
    b = lit(F, [(2.1, 2.0, 3.35, 4.8, 3), (2.0, 1.7, 1.2, 2.2, 2)], WHITE) + railing_of(M, .05, 4.35, 5.3, 2.95, rail) + lit(M, [(2.4, 1.3, 6.0, 7.1, 2), (6.4, 1.6, 5.9, 7.3, 2), (6.4, 1.8, 2.75, 4.8, 3)], WHITE)
    b += railing_of(M, 4.9, 8.05, 2.65, 1.2, rail) + [slab(4.5 + .1 * k, 5.6 + .1 * k, 3.0 - 1.25 - .3 * (k + 1), 3.0 - 1.25 - .3 * k, -.1, 2.4 - .3 * k, "#b0a69a") for k in range(8)]
    return b


@patch("250086955", LAZ, A24, "on both floors a two-light window at the left and a much wider one at the right; the balcony hangs without posts")
def lazienna86(p):
    without(p, lambda b: b["rect_m"][3] <= .001 and (b["rect_m"][2] > -.3 or b["rect_m"][1] - b["rect_m"][0] < .2 and b["to_m"] - b["from_m"] > 3))
    p["storeys"] = [dict(sill_m=y, height_m=1.5, width_m=w, bays_t_m=[t]) for y in (3.55, 6.15) for t, w in ((2.9, 1.4), (6.7, 2.8))]
    return [on(F, 8.0, 8.05, 0, .1, "#a59a88", out=.01)] + lit(F, [(2.7, .8, 8.1, 8.5, 1), (6.9, .8, 8.1, 8.5, 1)], "#6a5a50")


@patch("440236823", "ulica Łazienna", S24, "the low building beside the doctor's house: smooth blue-grey plaster over a foot of red brick", "Szaroniebieska przybudówka, ul. Szkolna")
def lazienna5_shed(p):
    old, new = p["bodies"][0]["color"], "#8d97a7"
    p["colors"].update(wall=new, trim="#7d8796", plinth="#8f5a4c")
    p["bodies"] = [dict(q, color=new) for q in p["bodies"]]
    repaint_top(p, old, new)
    return []


@patch("250085194", LAZ, A24, "a facing of pale stone in the right half of the ground floor, a dark red door at its left edge and a flight of steps that runs down from it along the wall to the right")
def lazienna65(p):
    without(p, lambda b: b["rect_m"][3] <= .1 and b["rect_m"][0] >= 4.9 and b["rect_m"][2] > -3)
    stone, dark = "#b9ad99", "#4a3630"
    b = [on(F, 4.9, 9.88, 1.9, 4.85, stone, out=.02), *(on(F, 5.0 + (k * 29 % 44) / 10, 5.45 + (k * 29 % 44) / 10, 2.0 + (k * 11 % 14) * .2, 2.03 + (k * 11 % 14) * .2, "#94897a", out=.03) for k in range(30))]
    b += leaf(F, 5.5, 1.0, 2.05, 4.3, "#6f3630", WHITE, ((.25, .75, .5, .9),)) + leaf(F, 5.5, .95, 5.05, 7.1, "#d9d6cf", WHITE, ((.12, .88, .12, .92),)) + plank_rail(F, 4.95, 9.0, 5.0, 1.2, dark, slab_color="#8d7d6a")
    b += [slab(4.9, 6.3, -1.2, 0, 1.0, 2.0, "#a59a8a"), *(slab(6.3 + .3 * k, 6.6 + .3 * k, -1.2, 0, 1.0 - .2 * min(k, 5), 1.8 - .22 * k, "#a59a8a") for k in range(8))]
    return b + [on(across(-1.2, 4.9, 6.3), 0, 1.4, y, y + .06, dark, out=.02) for y in (2.5, 2.95)] + [face(across(-1.2, 6.3, 8.7), [(0, 2.95 - .0), (0, 2.89), (2.4, 1.05), (2.4, 1.11)][::-1], dark, out=.02)]


@patch("440237569", "ulica Wrzosowa", A24, "the green of the gable is pale and minty, not vivid")
def wrzosowa29(p):
    repaint_top(p, "#83c770", "#a5d3ae")
    return []


@patch("247162932", STA, A24, "the spruce is slim and stands to the right of the house, before the greenhouse, and lets the white house with its dark roof be seen")
def staszica9a(p):
    narrow(p, .36)
    for b in p["blocks"]:
        if b.get("shape") == "cone":
            b["rect_m"] = [round(b["rect_m"][0] + 5.2, 3), round(b["rect_m"][1] + 5.2, 3), *b["rect_m"][2:]]
    return []


@patch("247162209", BOR, O23, "above the brown garage gate one two-light window, not two; a big round thuja hides the right half of the front, the spruce at the left is slim")
def borki19(p):
    anew(p, keep=lambda b: b["from_m"] < .5 and b["to_m"] < 3)
    narrow(p, .45)
    b = lit(F, [(2.1, 1.4, 2.85, 4.35, 2), (6.0, 1.4, 2.85, 4.35, 2)], WHITE)
    b += lit(across(2.8, 0, 11.7), [(9.9, 1.4, 2.0, 3.4, 2)], WHITE) + lit(((11.7, 2.8), (11.7, 12.3)), [(2.5, 1.4, 2.0, 3.4, 2), (6.8, 1.4, 2.0, 3.4, 2)], WHITE)   # the lower wing is not seen: guessed
    return b + [slab(5.4 + .4 * (k % 3), 8.2 + .4 * (k % 2), -4.0 + .3 * (k % 2), -1.4 + .2 * (k % 3), -.2 + 1.15 * k, 2.6 + 1.15 * k - .15 * k * k, ("#6b7a35", "#7d8a3f", "#5f6e30")[k % 3], shape="bush", top="#8f9a4a") for k in range(4)]


@patch("439610432", "ulica Czereśniowa", A24, "the clipped hedge runs along the garden to the left of the house and ends at its corner; before the brick ground floor with the garage there is only a low lawn")
def czeresniowa30(p):
    for b in p["blocks"]:
        if b["rect_m"][3] < -2.4 and 1.2 < b["to_m"] < 2.8 and (b.get("shape") == "bush" or b["rect_m"][1] - b["rect_m"][0] > 5):
            b["rect_m"] = [round(b["rect_m"][0] - 7.9, 3), round(b["rect_m"][1] - 7.9, 3), *b["rect_m"][2:]]
    brown = "#6f4636"
    return lit(across(.78, 0, 3.5), [(1.75, 2.1, 1.0, 2.05, 3)], brown) + [on(F, 4.5, 7.4, .02, 2.25, "#8a5238", out=.04), *(on(F, 4.55, 7.35, .44 * k, .44 * k + .03, "#6f4030", out=.055, near=.03) for k in range(1, 5))]
