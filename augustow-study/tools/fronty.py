"""Fronts of the main streets put beside the Street View picture taken from the same place (round forty-one), and those of them mended that were
plainly wrong: another colour, another roof, windows and doors that are not there, a house that was only measured and never drawn from a picture.
Every front that was compared is listed in heritage/sprawdzone-fronty.json. Applied after boki.py, wspolne_dachy.py and dachy.py, in the frame of each entry (t along its front from
the left as seen from the street, d into the plot). Openings are read off the picture against the ends of the house, good to about 0.4 m."""
from boki import railing_of, repaint, window, without
from market import mellow
from schematy8 import slab, view
from schematy11 import on
from schematy12 import wedge
from schematy13 import face
from schematy24 import leaf, lit
from schematy26 import tent
from wojska_rogi import glazed

WHITE, BROWN, DARK, GLASS = "#efeeea", "#6a4638", "#3a3d40", "#4d575c"
S24, A24 = "2024-09", "2024-08"
PATCHES = {}
MEASURED = "Seen and estimated: measured only; the front is written in tools/. Storey heights, evenly spaced bays, opening sizes, the sides and the back are schematic estimates."


def patch(way, where, date, seen, name=None):
    """Register a function (params) -> blocks for one building; `seen` goes into its evidence, `name` replaces a bare address."""
    def keep(f):
        PATCHES[way] = (f, where, date, seen, name)
        return f
    return keep


def tint(p, **colors):
    p["colors"].update(colors)


def front(p):
    """The line of the front, left end first."""
    return (0, 0), (10, 0)


F = front(None)


def gabled(ridge, top, rect=None, kind="gable", **more):
    """One part of a roof."""
    return dict(dict(kind=kind, ridge=ridge, ridge_m=top), **({"rect_m": list(rect)} if rect else {}), **more)


def plain(p, wall, roof, *, eave, parts, plinth=.4, storeys=(), doors=(), frame=WHITE, door=BROWN, walls=None, stone="#8f8b84", chimney="#8a5a4c", overhang=.4, side=None, chimneys=None, facades=None, annexes=None, **colors):
    """A house drawn anew on its measured body: colours, floors as (sill, height, width, places), doors as (place, width, height, steps)."""
    levels = [dict(sill_m=s, height_m=h, width_m=w, bays_t_m=list(ts)) for s, h, w, ts in storeys]
    for key in ("walls", "annexes", "blocks", "facades", "blank", "string_courses_m", "ground_m"):
        p.pop(key, None)
    p["colors"] = dict(wall=wall, side=side or wall, gable=side or wall, trim=colors.pop("trim", wall), plinth=stone, roof=roof, glass="#55626a", panes=[GLASS, "#53616a"], door=door, frame=frame, chimney=chimney, stone="#a5a198", rail="#3a3633", **colors)
    p.update(eave_m=eave, plinth_m=plinth, cornice=dict(height_m=.2), storeys=levels, front=dict(doors=[dict(t_m=t, width_m=w, height_m=h, steps=n) for t, w, h, n in doors]),
             roof=dict(overhang_m=overhang, parts=parts), quiet_sides=dict(levels=[dict({k: v for k, v in q.items() if k != "bays_t_m"}, width_m=min(q["width_m"], 1.3)) for q in levels[:2]] or [dict(sill_m=1.2, height_m=1.3, width_m=1.0)], seed=p.get("quiet_sides", {}).get("seed", 1)))
    if chimneys is not None:
        p["chimneys"] = [dict(t_m=t, d_m=d, top_m=y, size_m=[.8, .6]) for t, d, y in chimneys]
    p.update({k: v for k, v in (("walls", walls), ("facades", facades), ("annexes", annexes)) if v})


def moved(p, k, bays, **more):
    """Other places, and other measures, for the windows of one floor."""
    p["storeys"][k] = dict(p["storeys"][k], bays_t_m=list(bays), **more)


# ---- Rynek Zygmunta Augusta

@patch("244872037", "Rynek Zygmunta Augusta", S24, "a small balcony with an iron rail over the shop of the pebble-dashed half")
def market30(p):
    return railing_of(F, 9.5, 13.1, 4.45, .95, "#4a4a48")


@patch("244872036", "Rynek Zygmunta Augusta", S24, "a balcony with a thin dark rail along the whole first floor, its door in the middle")
def market32(p):
    return railing_of(F, .15, 6.45, 4.35, .95, "#3b3c3e") + leaf(F, 3.2, 1.1, 4.4, 6.4, WHITE, WHITE, ((.12, .88, .1, .92),))


@patch("244831443", "Rynek Zygmunta Augusta", S24, "the south-eastern end over the gateway to the yard: pale plaster, a dark passage and four small windows above it")
def spolem_gate(p):
    p["stacks"] = [q for q in p["stacks"] if q["side"] != "front" or q["at_m"] < 23.2]
    p["blocks"] = [dict(b, rect_m=[b["rect_m"][0], 23.6, *b["rect_m"][2:]]) if b["color"] == "#e9ebe8" and b["rect_m"][1] > 26 and b["rect_m"][0] < 9 else b for b in p["blocks"]]
    b = [on(F, 25.9, 28.98, .0, 7.3, "#d5d2cb", out=.04), on(F, 25.9, 28.98, 7.3, 8.75, "#bfbcb6", out=.03), on(F, 26.1, 28.8, .02, 3.5, "#1d1e20", out=.06), on(F, 25.95, 28.95, 3.5, 3.7, "#a9a69f", out=.12)]
    return b + lit(F, [(t, .42, 5.0, 6.3, 1) for t in (26.35, 27.05, 27.75, 28.45)], "#4a4d50", out=.06)


# ---- ulica 3 Maja

@patch("244948048", "ulica 3 Maja", S24, "above the shops only two upright rows of tall narrow windows near the right end; the rest of the grey wall is covered by a hoarding, drawn as an empty board")
def maja4(p):
    moved(p, 1, (11.9, 14.6), width_m=.95, height_m=2.1, sill_m=5.0)
    moved(p, 2, (11.9, 14.6), width_m=.95, height_m=2.1, sill_m=8.5)
    return [on(F, .7, 9.6, 5.2, 10.9, "#8e8d8a", out=.07), on(F, .8, 9.5, 5.3, 10.8, "#c4c6c6", out=.09)]


@patch("244949310", "ulica 3 Maja", S24, "two small balconies, over the third and over the eighth window, not one in the middle")
def maja25(p):
    p["front"]["balconies"] = [dict(t_m=t, width_m=2.7, level_m=4.5, depth_m=.95) for t in (5.9, 17.4)]
    return []


@patch("245162689", "ulica 3 Maja", S24, "the whole house in old pink plaster with paler mouldings, no longer green; brown window frames and a red-brown door")
def maja24(p):
    tint(p, wall="#d9b8ae", trim="#e3cbc2", plinth="#8a7570", frame="#6f3b32", door="#7a3a30", side="#d9b8ae", gable="#d9b8ae", stone="#a8746a", roof="#6d6f72")
    p["annexes"] = [dict(q, color="#cdb0a6") for q in p["annexes"]]
    moved(p, 0, (1.35, 3.05, 6.35, 9.1))
    return []


@patch("244949359", "ulica 3 Maja", S24, "shop windows on both sides of a middle door, on the first floor two windows and a balcony with brown boards between them; a set-back left part with its own balcony and shop")
def maja41(p):
    p["storeys"] = [dict(sill_m=.6, height_m=2.2, width_m=2.5, bays_t_m=[5.3, 12.8]), dict(sill_m=4.3, height_m=1.6, width_m=1.35, bays_t_m=[5.5, 12.7]), dict(sill_m=6.9, height_m=.8, width_m=1.0, bays_t_m=[5.5, 9.1, 12.7])]
    p["front"] = dict(doors=[dict(t_m=9.1, width_m=1.3, height_m=2.3, steps=2)])
    b = railing_of(F, 7.2, 11.2, 3.55, 1.0, "#6a4a3c") + [on(((7.2, -1.0), (11.2, -1.0)), 0, 4.0, 3.65, 4.5, "#7a5847", out=.03), *lit(F, [(9.1, 1.9, 3.65, 5.9, 3)], WHITE)]
    side = ((0, 1.6), (3.3, 1.6))
    return b + lit(side, [(1.75, 1.9, .5, 2.7, 2), (1.9, 1.7, 3.6, 5.8, 2)], WHITE) + railing_of(side, .15, 3.2, 3.55, 1.0, "#4a4743")


@patch("245877218", "ulica 3 Maja", S24, "one window to the left of the bay and two to the right of it, on both floors")
def maja49(p):
    moved(p, 0, (5.5, 11.45, 13.1))
    moved(p, 1, (5.5, 11.45, 13.1))
    return []


@patch("245877217", "ulica 3 Maja", S24, "five windows on the first floor with a short balcony before the middle one, a door at each end below")
def maja51(p):
    moved(p, 1, (1.7, 4.3, 6.7, 9.0, 10.95))
    p["front"]["balconies"] = [dict(t_m=6.75, width_m=2.9, level_m=4.5, depth_m=1.0)]
    return []


@patch("245877212", "ulica 3 Maja", S24, "a tall foot of brick, the door in the middle of it at the top of two flights of steps that meet, a window on either side")
def maja55(p):
    p.update(plinth_m=1.95, storeys=[dict(sill_m=2.25, height_m=1.4, width_m=2.3, bays_t_m=[2.35]), dict(sill_m=2.25, height_m=1.4, width_m=2.0, bays_t_m=[8.05]), dict(sill_m=4.9, height_m=1.5, width_m=2.1, bays_t_m=[2.35, 8.0])])
    p["front"]["doors"] = []
    b = leaf(F, 5.4, 1.1, 1.95, 4.0, "#5a5450", WHITE, ((.15, .85, .5, .92),)) + [slab(4.4, 6.4, -1.4, 0, -.4, 1.93, "#a4654f")]
    b += [slab(4.4 - .32 * (k + 1), 4.4 - .32 * k, -1.4, 0, -.4, 1.93 - .21 * (k + 1), "#a4654f") for k in range(8)] + [slab(6.4 + .32 * k, 6.4 + .32 * (k + 1), -1.4, 0, -.4, 1.93 - .21 * (k + 1), "#a4654f") for k in range(8)]
    return b + [on(F, 4.5, 6.3, 4.15, 4.27, "#8a5a4c", out=.7)]


@patch("1389162666", "ulica 3 Maja", S24, "the greys of the plaster have a tinge of lilac beside the sand-coloured middle")
def maja56(p):
    for old, new in (("#9d9a97", "#a5a1a7"), ("#8d8a87", "#949096"), ("#6d6a68", "#77747b")):
        repaint(p, old, new)
        p["paint"] = [dict(q, color=new) if q["color"] == old else q for q in p["paint"]]
    return []


@patch("244949320", "ulica Kilińskiego", S24, "the bare render is grey, on the side to Kilińskiego down to the ground; only the front has a white ground floor")
def maja11(p):
    tint(p, wall="#a49f96", side="#a49f96", gable="#a49f96", trim="#8f7466")
    side = ((0, 12.9), (0, 0))
    return [on(side, .02, 12.88, .5, 4.23, "#a49f96", out=.055), *lit(side, [(1.5, .95, 1.5, 3.0, 1), (4.0, .8, 1.5, 3.0, 1)], WHITE, out=.06)]


# ---- ulica Mostowa

@patch("245166446", "ulica Mostowa", S24, "the balcony of the wooden attic has an open iron rail, not a closed black front")
def mostowa6(p):
    without(p, lambda b: b["color"] in ("#3a3a3c", "#f4f4f0"))
    return railing_of(((3.8, .75), (8.8, .75)), 0, 5.0, 3.65, .7, "#33363a", slab_color="#b0793c")


@patch("245474237", "ulica Mostowa", S24, "the ground floor in the same pale blue as the house, with white pillars between the shop windows")
def mostowa12b(p):
    tint(p, ground="#a9c8e2")
    return [on(F, t - .16, t + .16, .9, 3.5, "#eef1f2", out=.1) for t in (.35, 3.6, 7.3, 11.45)]


@patch("245475775", "ulica Mostowa", A24, "beige plaster and, at the right end, a plain garage door of brown boards under the window")
def mostowa28a(p):
    tint(p, wall="#d9c3a0", side="#d9c3a0", gable="#d9c3a0", trim="#c4ae8c")
    p["front"].pop("gate", None)
    return [on(F, 7.85, 10.6, .0, 2.75, "#4d3a33", out=.07), *(on(F, 7.9 + .45 * k, 7.92 + .45 * k, .05, 2.7, "#3a2a25", out=.085, near=.05) for k in range(1, 6))]


@patch("245475774", "ulica Mostowa", A24, "the plaster is beige")
def mostowa28(p):
    tint(p, wall="#d9c3a0", side="#d9c3a0", gable="#d9c3a0", trim="#c4ae8c")
    return []


@patch("245475932", "ulica Mostowa", A24, "white windows, the panes no darker than those below")
def mostowa30(p):
    tint(p, panes=["#4d5a62", GLASS])
    return lit(F, [(4.75, 1.05, 5.05, 6.65, 2)], WHITE, out=.09)


@patch("245475933", "ulica Mostowa", A24, "white windows, the panes no darker than those below")
def mostowa30left(p):
    tint(p, panes=["#4d5a62", GLASS])
    return lit(F, [(5.5, .9, 5.05, 6.65, 2)], WHITE, out=.09)


@patch("247402141", "ulica Mostowa", A24, "the long side to the bridge: two floors of windows under a skirt of green sheet, above it the set-back attic with rows of small windows")
def kasztanowa6(p):
    side = ((16.8, 8.3), (16.8, 33.0))
    corner = ((11.8, 1.4), (16.8, 8.3))
    p["facades"] = dict(p.get("facades") or {}, right=dict(plain=True, openings=[]))
    b = [on(q, 0, n, 6.75, 6.95, "#5f8a70", out=.75) for q, n in ((corner, 8.52), (side, 24.7))] + [on(q, 0, n, 6.95, 7.15, "#5f8a70", out=.35) for q, n in ((corner, 8.52), (side, 24.7))]
    b += lit(corner, [(2.2, 1.0, y, y + 1.6, 1) for y in (1.2, 4.3)] + [(5.9, 1.7, y, y + 1.6, 2) for y in (1.2, 4.3)] + [(3.0 + 1.2 * k, .8, 7.6, 8.9, 1) for k in range(4)], "#6a423b")
    return b + lit(side, [(s, 1.6, y, y + 1.6, 2) for s in (2.6, 8.0, 12.2) for y in (1.2, 4.3)] + [(s, 1.0, y, y + 1.5, 1) for s in (18.7,) for y in (1.2, 4.3)] + [(s, .9, 7.6, 8.9, 1) for s in (1.6, 2.9, 4.2, 7.0, 8.3, 9.6, 10.9)], "#6a423b")


# ---- ulica Wojska Polskiego

@patch("439567122", "ulica Wojska Polskiego", "2026-05", "the glazing fills only the left half of the front and stops at the third floor, the wall beside it is blank; a glazed triangle stands in the middle of the gable")
def wojska69(p):
    p.update(blocks=[], storeys=[], front=dict(doors=[]), quiet_sides=dict(p["quiet_sides"], levels=[dict(sill_m=1.0, height_m=1.5, width_m=1.0, frame="#3a2f2c")]))
    dark, pane = "#3a2f2c", "#59666e"
    tint(p, panes=[pane, GLASS])
    b = [slab(-.12, 5.25, -.3, 0, .25, 7.45, dark)]
    for k, (a, z) in enumerate(((0, 1.05), (1.05, 2.1), (2.1, 3.15), (3.15, 4.2), (4.2, 5.2))):
        b += [on(((0, -.3), (10, -.3)), a + .06, z - .06, y0, y1, pane, out=.03) for y0, y1 in ((.4, 2.4), (2.55, 4.7), (4.85, 7.3))]
    L = ((0, 3.2), (0, 0))
    b += [on(L, 0, 3.2, .25, 7.45, dark, out=.1)] + [on(L, a + .06, a + 1.0, y0, y1, pane, out=.13) for a in (0, 1.07, 2.14) for y0, y1 in ((2.55, 4.7), (4.85, 7.3))] + leaf(L, 1.6, 1.8, .3, 2.4, "#2a2c2e", None, ((.06, .47, .06, .94), (.53, .94, .06, .94)))
    b += [face(F, [(2.0, 9.15), (8.3, 9.15), (5.15, 10.75)], dark, out=.05), face(F, [(2.5, 9.25), (4.55, 9.25), (4.55, 10.3)], pane, out=.08), face(F, [(5.75, 9.25), (7.8, 9.25), (5.75, 10.3)], pane, out=.08), on(F, 4.65, 5.65, 9.25, 10.25, pane, out=.08)]
    return b + [slab(-1.6, 0, -.4, 3.4, -.3, .3, "#a9a59c")]


@patch("439567049", "ulica Wojska Polskiego", S24, "over the glazed projection stands an attic wall with two windows and a clipped gable of its own; the brown roof falls away to both sides of it; broad windows of three lights below")
def wojska57(p):
    brown = "#6d4b3f"
    p["roof"]["parts"] = [gabled("perpendicular", 6.7, (0, 10.2, 2.2, 10.3), "half_hip", eave_m=3.2, hip_from=.5)]
    p["storeys"] = []
    without(p, lambda b: True)
    tint(p, panes=[GLASS, "#4d5a62"])
    B, U = ((2.9, 0), (6.7, 0)), ((2.6, 1.55), (7.0, 1.55))
    b = [slab(2.6, 7.0, 1.55, 6.5, 3.2, 5.75, "#d8d2c0", pattern="timber"), tent([(2.3, 1.2), (7.3, 1.2), (7.3, 7.0), (2.3, 7.0)], [(4.8, 2.6), (4.8, 6.9)], 5.7, 6.75, brown)]
    b += lit(U, [(1.15, 1.0, 4.0, 5.3, 1), (3.2, 1.0, 4.0, 5.3, 1)], WHITE, case="#8a6a58", wide=.09) + [wedge(2.5, 7.1, -.35, 1.6, 2.9, 3.0, 3.85, brown)]
    b += lit(B, [(1.0, 1.25, 1.05, 2.5, 3), (2.75, 1.25, 1.05, 2.5, 3)], WHITE, case="#8a6a58", wide=.08)
    return b + lit(((0, 2.2), (10.2, 2.2)), [(1.5, .8, 1.05, 2.5, 1), (8.4, 1.0, 1.05, 2.5, 2)], WHITE, case="#8a6a58", wide=.08)


@patch("245843254", "ulica Wojska Polskiego", S24, "orange posts and strips stand between the balconies on this side too, the wall behind the loggias is dark grey")
def chreptowicza1(p):
    b = []
    for t, d in ((4.8, 5.5), (12.6, 5.2), (18.9, 5.2), (25.4, 3.0), (31.0, 3.0), (35.4, 3.6)):
        line = ((t - 5, d), (t + 5, d))
        b += [on(line, 5 + s - .13, 5 + s + .13, 4.3, 13.6, "#ea8423", out=1.34, near=1.12) for s in ((-1.75, 1.75) if t < 30 else (-1.45, 1.35))]
        b += [on(line, 5 + s * 1.95 - .25, 5 + s * 1.95 + .25, 4.3, 13.6, "#6f747b", out=.04) for s in (-1, 1)]
    return b


@patch("245848015", "ulica Wojska Polskiego", S24, "the rounded side to the parking place: dark shop windows between brick piers under a red band, tall dark windows above them, and at the end a yellow wall with small square windows that rises over the eave")
def wojska40d(p):
    brick, frame, pane, yellow = "#8a5648", "#3b2f2c", "#56646c", "#d8bf82"
    tint(p, panes=[pane, GLASS, "#4d5a62"])
    p["roof"] = dict(p["roof"], overhang_m=.3, parts=[dict(q, rect_m=[0, 19.6, 0, 12.7]) for q in p["roof"]["parts"]])
    P = [(14.5, .7), (15.5, 2.3), (17.1, 3.7), (18.6, 5.5), (19.6, 7.4), (20.3, 9.5)]
    b = []
    for k, (a, z) in enumerate(zip(P, P[1:])):
        n, line = ((z[0] - a[0]) ** 2 + (z[1] - a[1]) ** 2) ** .5, (a, z)
        b += [on(line, 0, n, 0, 7.15, brick, out=.04, pattern="brick"), on(line, 0, n, 3.55, 3.85, "#6d4438", out=.1)]
        b += glazed(line, .2, n - .2, .35, 2.7, frame, pane, 2, out=.08) + [on(line, .2, n - .2, 2.72, 3.3, "#b04a5a", out=.1)]
        b += glazed(line, .25, n - .25, 4.1, 6.6, frame, pane, 2, (5.6,), out=.08)
    E = (P[-1], (19.8, 12.7))
    b += [slab(17.0, 20.15, 9.6, 12.65, 3.4, 9.2, yellow), slab(16.9, 20.3, 9.5, 12.75, 9.2, 9.35, "#6b4b3e"), on(E, 0, 3.23, 0, 9.2, yellow, out=.06), on(E, 0, 3.23, 0, .5, "#8a7a62", out=.09)]
    b += leaf(E, 1.5, 1.8, .15, 2.5, "#34383b", None, ((.06, .47, .05, .95), (.53, .94, .05, .95))) + [on(E, .2, 2.9, 2.8, 3.4, "#8a4a4c", out=.8)]
    return b + lit(E, [(s, .75, y, y + .75, 1) for s in (1.0, 2.2) for y in (4.2, 5.5, 6.8)] + [(2.2, .75, 8.1, 8.8, 1)], "#5a4034", out=.07)


@patch("245870129", "ulica Wojska Polskiego", S24, "white plaster; one brown door at the left, three brown windows under the balcony and one at the right")
def wojska7(p):
    tint(p, wall="#ebe9e3", side="#e4e1da", gable="#ebe9e3", trim="#f4f3ef", door="#7a4a34", frame="#6d4330")
    p["rustication"] = dict(p["rustication"], color="#dddad2")
    p["annexes"] = [dict(q, color="#dedad0") for q in p["annexes"]]
    p["front"]["doors"] = p["front"]["doors"][:1]
    moved(p, 0, (4.05, 5.7, 7.35, 10.1), width_m=1.05)
    return []


@patch("1085184675", "ulica Wojska Polskiego", S24, "the gateway at the right end is square, closed by a grille")
def wojska5(p):
    p["front"].pop("gate")
    tint(p, wall="#b3b4bb", side="#b3b4bb", gable="#b3b4bb")
    return [on(F, 12.15, 14.45, .0, 3.45, "#202225", out=.07), *(on(F, 12.3 + .25 * k, 12.33 + .25 * k, .1, 2.6, "#4a4d51", out=.1, near=.07) for k in range(9)), on(F, 12.15, 14.45, 2.6, 2.68, "#4a4d51", out=.1, near=.07)]


@patch("245870353", "ulica Wojska Polskiego", S24, "the stained render is a light grey")
def wojska1(p):
    tint(p, wall="#b6b4ae", side="#b6b4ae", gable="#b6b4ae", trim="#a5a29b", surround="#c3c1ba", plinth="#9a9892")
    for old, new in (("#8f8a7d", "#a19e97"), ("#938d80", "#a5a29b"), ("#8a8478", "#9d9a93"), ("#8d877a", "#a09d96"), ("#8d8573", "#a3a099")):
        repaint(p, old, new)
    return []


# ---- ulica Kościuszki

@patch("250091698", "ulica Kościuszki", A24, "the plaster is a warm ochre yellow, the windows dark")
def kosciuszki20(p):
    tint(p, wall="#e6bd6c", side="#e6bd6c", gable="#e6bd6c", trim="#d9ae5c", frame="#40403f", roof="#8a939b")
    repaint(p, "#c49367", "#d99f52")
    return []


@patch("250091715", "ulica Kościuszki", A24, "cream-yellow plaster behind the white fronts of the balconies")
def kosciuszki38(p):
    tint(p, wall="#ece0b6", side="#ece0b6", gable="#ece0b6", trim="#ece0b6")
    return []


@patch("250091696", "ulica Kościuszki", "2013-05", "a low house of dark red boards with white windows under a red-brown sheet roof, its gable to the street, deep in the yard behind trees; the side wing and the back are guessed", "Dom z czerwonych desek w głębi podwórka, ul. Kościuszki")
def kosciuszki_red(p):
    red, roof = "#7d3a33", "#8a5048"
    plain(p, red, roof, eave=2.95, plinth=.35, walls="timber", storeys=[(1.15, 1.35, 1.0, (2.6, 5.6))], doors=[(7.4, .95, 2.0, 1)], door="#5a463c",
          parts=[gabled("perpendicular", 6.3, (.6, 11.0, 4.0, 11.7)), gabled("perpendicular", 6.0, (1.6, 8.4, 0, 6.0)), gabled("parallel", 5.1, (8.4, 13.7, 4.0, 11.7))], chimneys=[(5.8, 7.0, 7.0)])
    return [on(F, 0, 8.4, 2.75, 2.93, WHITE, out=.05), *lit(F, [(5.0, 1.0, 3.7, 4.8, 2)], WHITE, case=WHITE, wide=.08)]


# ---- ulica Zygmuntowska

@patch("250105486", "ulica Zygmuntowska", A24, "a low house of brown brick under a brown tiled roof, its ridge along the street, behind a tall clipped hedge of thuja; the front behind the hedge is guessed", "Niski dom z brązowej cegły za żywopłotem z tui, ul. Zygmuntowska")
def zygmuntowska63(p):
    plain(p, "#8f5f4e", "#7d5044", eave=3.4, plinth=.35, walls="brick", storeys=[(1.2, 1.35, 1.2, (1.7, 8.3))], doors=[(5.0, 1.0, 2.1, 1)],
          parts=[gabled("parallel", 7.0, (0, 9.93, 1.96, 8.91)), gabled("perpendicular", 5.2, (3.14, 7.83, 7.0, 12.44)), gabled("perpendicular", 4.5, (3.3, 6.7, 0.0, 4.0))], chimneys=[(8.6, 5.4, 7.8)],
          facades=dict(right=dict(plain=True, openings=[dict(at_m=5.6, width_m=.7, sill_m=1.3, height_m=1.1, frame=WHITE), dict(at_m=5.6, width_m=.6, sill_m=4.4, height_m=.9, frame=WHITE)])))
    return [slab(-5.0, 9.6, -2.6, -1.7, -.3, 2.3, "#3f5a34", top="#4d6b3e")]


def grey_row(p):
    tint(p, wall="#aaa196", side="#aaa196", gable="#aaa196", trim="#9d948a", surround="#f1efe9", plinth="#8d857c")
    for q in p["storeys"]:
        q["surround"] = False


@patch("250105483", "ulica Zygmuntowska", A24, "the old render is a light grey-beige, the windows in plain white frames")
def zygmuntowska59a(p):
    grey_row(p)
    return []


@patch("250105484", "ulica Zygmuntowska", A24, "the old render is a light grey-beige, the windows in plain white frames")
def zygmuntowska59(p):
    grey_row(p)
    return []


@patch("250105485", "ulica Zygmuntowska", A24, "the render is grey")
def zygmuntowska61(p):
    tint(p, wall="#b0ada8", side="#b0ada8", gable="#b0ada8", trim="#a09d98")
    return []


@patch("250105376", "ulica Zygmuntowska", A24, "four white windows in broad frames, two on either side of a panelled door of ochre-brown boards in the middle")
def zygmuntowska47(p):
    p["storeys"] = []
    tint(p, panes=[GLASS, "#4d5a62"])
    without(p, lambda b: b.get("shape") == "bush" and b["rect_m"][1] > 1.5 and False)
    b = [on(F, 3.75, 4.95, .25, 3.0, "#8a4f34", out=.09)] + leaf(F, 4.35, .95, .25, 2.4, "#a0683f", None, ()) + [on(F, 3.95, 4.75, 2.48, 2.85, "#5a666c", out=.11)] + [on(F, 4.0 + .38 * k, 4.3 + .38 * k, y, y + .75, "#8a5533", out=.075, near=.05) for k in range(2) for y in (.4, 1.45)]
    return b + lit(F, [(t, 1.0, 1.0, 2.6, 2) for t in (1.1, 2.75, 6.2, 8.2)], WHITE, case="#ddd8c9", wide=.14, out=.09)


@patch("250115283", "ulica Zygmuntowska", A24, "a red sheet roof with its ridge along the street over a low wall grown with vines; behind the garden a green wire fence and at the right a gate of red boards", "Czerwony drewniany dom w winorośli, ul. Zygmuntowska 48")
def zygmuntowska48(p):
    p["roof"]["parts"] = [gabled("parallel", 7.0, (0, 10.2, .6, 9.2), color="#93453f"), gabled("parallel", 4.4, (0, 6.9, 9.2, 13.1), "hip", color="#93453f")]
    p["chimneys"] = [dict(t_m=5.4, d_m=5.0, top_m=7.9, size_m=[.8, .6])]
    without(p, lambda b: b["rect_m"][3] < -4.5 or b["from_m"] > 3.4 and b["rect_m"][3] < .3)
    p["storeys"] = [dict(sill_m=1.2, height_m=1.4, width_m=1.0, bays_t_m=[1.7, 4.9, 8.4])]
    fence = [on(((-3.4, -4.9), (12.3, -4.9)), 0, 15.7, y, y + .05, "#4f8a63", out=.02) for y in (.05, .7, 1.3)] + [on(((-3.4, -4.9), (12.3, -4.9)), s - .03, s + .03, 0, 1.4, "#3f7a55", out=.03) for s in (0, 2.6, 5.2, 7.8, 10.4, 13.0, 15.6)]
    return fence + [on(((12.4, -4.9), (18.0, -4.9)), .16 * k, .16 * k + .12, .08, 1.5, "#8d4d44", out=.03) for k in range(35)]


@patch("250105379", "ulica Zygmuntowska", A24, "two roof slopes set off against each other: the left half of the gable rises to the middle of the front and drops there by a storey, the right one falls to the other side; between them a strip of split stone with the door and a window above it", "Dom z przełamanym szczytem i pasem kamienia, ul. Zygmuntowska 43")
def zygmuntowska43(p):
    wall, roof, stone = p["colors"]["wall"], "#4a4d50", "#b1a898"
    without(p, lambda b: b["rect_m"][3] > -1.0 and b["rect_m"][0] > 7 or b["color"] == "#a59a86")
    p["storeys"], p["front"], p["eave_m"], p["facades"] = [], dict(doors=[]), 4.2, dict(front=dict(plain=True))
    p["roof"]["parts"] = [gabled("parallel", 4.3, (7.1, 13.5, 8.4, 11.6), "hip")]
    p["chimneys"] = [dict(t_m=5.2, d_m=3.6, top_m=8.4, size_m=[1.1, .7])]
    tint(p, panes=[GLASS, "#4d5a62"], frame="#5a3f35")
    b = [face(F, [(0, 4.1), (7.6, 4.1), (7.6, 7.85), (0, 5.95)], wall, out=0, near=-9.1), face(F, [(7.6, 4.1), (13.6, 4.1), (13.6, 4.62), (7.6, 6.35)], wall, out=0, near=-8.3)]
    b += [face(F, [(-.5, 5.8), (7.75, 7.88), (7.75, 8.08), (-.5, 6.0)], roof, out=.45, near=-9.5), face(F, [(7.62, 6.33), (14.0, 4.5), (14.0, 4.7), (7.62, 6.53)], roof, out=.45, near=-8.7)]
    b += [on(F, 7.62, 10.6, .3, 5.4, stone, out=.05, pattern="brick"), on(F, 4.9, 6.9, .3, 1.0, stone, out=.05, pattern="brick")]
    b += lit(F, [(2.2, 1.3, 1.6, 3.2, 2), (5.6, 1.2, 4.9, 5.9, 2), (9.9, 1.3, 3.7, 4.6, 2), (12.0, 1.4, 1.5, 3.0, 2)], "#5a3f35", out=.07) + leaf(F, 9.1, 1.0, .75, 2.95, "#5a352b", "#5a3f35", ((.3, .7, .55, .9),))
    return b + [slab(8.4 - .15 * k, 9.8 + .15 * k, -.6 - .3 * (k + 1), 0, -.3, .75 - .19 * k, "#8d6a60") for k in range(4)]


@patch("250105358", "ulica Zygmuntowska", A24, "three white windows, one by itself at the left and two together at the right, straight in the roughcast without coloured borders")
def zygmuntowska41(p):
    p["storeys"] = [dict(sill_m=1.35, height_m=1.45, width_m=1.05, bays_t_m=[2.85, 7.1, 9.1])]
    without(p, lambda b: b["color"] == "#eeeeea")
    tint(p, trim="#e9e6de")
    p["cornice"] = dict(height_m=.12)
    return [on(F, t - .62, t + .62, 2.82, 3.05, "#eeeeea", out=.13) for t in (2.85, 7.1, 9.1)]


@patch("250105364", "ulica Zygmuntowska", A24, "the garage stands in the set-back middle under the balcony; the door is in the right-hand bay under a small gabled porch on dark posts, a gabled dormer above the balcony")
def zygmuntowska37(p):
    without(p, lambda b: b["color"] in ("#e6e4de", "#d9d5ca"))
    M = ((5.05, 2.15), (9.65, 2.1))
    moved(p, 0, (2.5, 13.1))
    moved(p, 1, (2.5, 13.1))
    tint(p, panes=[GLASS, "#4d5a62"])
    b = [on(M, .85, 3.7, .02, 2.35, "#e6e4de", out=.05)] + [on(M, .9, 3.65, .02 + .46 * k, .05 + .46 * k, "#c9c7c0", out=.07, near=.04) for k in range(1, 5)] + lit(M, [(2.3, 2.4, 3.2, 5.0, 3)], WHITE)
    b += leaf(F, 11.05, 1.0, .3, 2.5, "#e8e5dc", "#6d4a3c", ((.25, .75, .5, .88),)) + [slab(10.1, 12.0, -1.2, 0, -.3, .28, "#b07a5c")]
    b += [slab(t, t + .1, -1.15, -1.05, .28, 2.65, "#4a342c") for t in (10.15, 11.85)] + [slab(9.95, 12.15, -1.35, 0, 2.65, 3.5, "#5a3f38", shape="gable", top="#4d4f55")]
    return b + [slab(5.6, 9.2, 2.3, 5.0, 5.6, 7.3, p["colors"]["wall"]), slab(5.3, 9.5, 2.0, 6.4, 7.3, 8.6, p["colors"]["wall"], shape="gable", top="#4d4f55"), *lit(((5.6, 2.3), (9.2, 2.3)), [(1.8, 1.3, 6.2, 7.3, 1)], WHITE)]


@patch("250115308", "ulica Zygmuntowska", A24, "beside the white glazed door a window of three lights and a single window at the right, all in broad ochre frames")
def zygmuntowska58(p):
    p["storeys"], p["front"]["doors"] = [], []
    tint(p, panes=[GLASS, "#4d5a62", "#5a666c"])
    b = [on(F, 1.35, 4.2, .4, 2.95, "#b98a62", out=.03)] + leaf(F, 1.95, .9, .45, 2.75, WHITE, None, ((.18, .82, .4, .92),)) + lit(F, [(3.3, 1.5, 1.3, 2.75, 3)], WHITE, out=.05)
    return b + lit(F, [(7.7, 1.3, 1.3, 2.75, 2)], WHITE, case="#b98a62", wide=.16)


@patch("439610337", "ulica Zygmuntowska", A24, "two white windows in broad white frames in the wall of honey-brown boards")
def zygmuntowska28left(p):
    p["storeys"] = []
    tint(p, panes=[GLASS, "#4d5a62"])
    return lit(F, [(1.5, .95, 1.15, 2.5, 2), (3.55, .95, 1.15, 2.5, 2)], WHITE, case="#ece8dc", wide=.13)


@patch("250105360", "ulica Zygmuntowska", A24, "the roof of the right half is of old grey sheet with a pair of roof windows, that of the left one brown")
def zygmuntowska12a(p):
    k = (7.75 - 3.6) / 5.2
    return [wedge(4.5, 8.85, -.42, 5.2, 3.6 - .42 * k - .1, 3.6 - .42 * k + .04, 7.79, "#a8a9a6"), wedge(5.6, 6.35, 2.0, 3.1, 4.9, 3.6 + 2.0 * k + .12, 3.6 + 3.1 * k + .12, "#5a666e"), wedge(6.5, 7.25, 2.0, 3.1, 4.9, 3.6 + 2.0 * k + .12, 3.6 + 3.1 * k + .12, "#5a666e")]


# ---- ulica Wybickiego

@patch("237779593", "ulica Wybickiego", S24, "a low timber house of dark brown boards with two white windows in the end wall, a clipped gable and an old grey sheet roof with its ridge running back from the street; the long sides are guessed", "Ciemnobrązowy drewniany dom z naczółkiem, ul. Wybickiego")
def wybickiego_brown(p):
    plain(p, "#523730", "#8d959a", eave=2.95, plinth=.3, walls="timber", storeys=[(1.05, 1.4, 1.25, (2.2, 5.3))], parts=[gabled("perpendicular", 6.15, (0, 7.4, 0, 9.2), "half_hip", hip_from=.62)], trim="#6a4a3e",
          annexes=[dict(rect_m=[-.2, 7.6, 9.2, 11.8], height_m=2.6, color="#5a4034", top="#8d959a")], chimneys=[(3.2, 5.5, 6.9)], facades=dict(right=dict(plain=True, openings=[dict(at_m=t, width_m=1.0, sill_m=1.05, height_m=1.3, frame=WHITE) for t in (2.4, 6.2)])))
    return [on(F, .02, 7.38, 2.85, 3.0, "#6a4a3e", out=.08)] + [on(F, t - .85, t + .85, .95, 2.6, "#e4e0d4", out=.03) for t in (2.2, 5.3)]


def twin_roof(p, color):
    for b in p["blocks"]:
        if b["color"] == "#6f6f73":
            b.update(color=color, top=color)


@patch("246273840", "ulica Wybickiego", S24, "the right half of a pair: white plaster under a roof of green tiles, broad white windows upstairs, a glazed terrace door, a small window and a broad one below", "Biała połowa bliźniaka pod zieloną dachówką, ul. Wybickiego")
def wybickiego_twin_white(p):
    tint(p, wall="#e9e7e1", side="#e9e7e1", gable="#e9e7e1", trim="#e9e7e1", roof="#6b8a74", door="#d9d6cd")
    repaint(p, "#d8d2c4", "#e9e7e1")
    twin_roof(p, "#6b8a74")
    p["storeys"] = [dict(sill_m=1.3, height_m=1.4, width_m=1.8, bays_t_m=[7.0]), dict(sill_m=4.3, height_m=1.4, width_m=2.0, bays_t_m=[2.6, 6.8])]
    p["front"] = dict(doors=[])
    gable, wing = ((8.1, 0), (8.1, 9.8)), ((9.9, -.2), (9.9, 5.7))      # the side to the open garden: guessed
    return lit(F, [(2.7, 2.0, .5, 2.7, 3), (4.8, .55, 1.7, 2.6, 1)], WHITE) + lit(gable, [(2.6, 1.4, 4.9, 6.2, 2), (4.9, 1.2, 7.2, 8.4, 2)], WHITE) + lit(wing, [(2.9, 1.5, 1.3, 2.7, 2)], WHITE)


@patch("246273837", "ulica Wybickiego", S24, "the left half of a pair: old terracotta-pink plaster under a brown roof, white windows in two floors; most of it stands behind trees", "Różowa połowa bliźniaka za drzewami, ul. Wybickiego")
def wybickiego_twin_pink(p):
    tint(p, wall="#cda78f", side="#cda78f", gable="#cda78f", trim="#cda78f", roof="#8a6250")
    repaint(p, "#d8d2c4", "#cda78f")
    twin_roof(p, "#8a6250")
    p["storeys"] = [dict(sill_m=1.3, height_m=1.4, width_m=1.9, bays_t_m=[7.0]), dict(sill_m=4.3, height_m=1.4, width_m=1.9, bays_t_m=[3.0, 7.0])]
    p["front"] = dict(doors=[dict(t_m=3.4, width_m=1.0, height_m=2.1, steps=2)])
    return lit(((-.2, 5.7), (-.2, -.2)), [(2.9, 1.5, 1.3, 2.7, 2)], WHITE)


@patch("246273158", "ulica Wybickiego", S24, "a low broad gable to the street under a very flat green roof, two brown windows and a little square one under the ridge")
def wybickiego27(p):
    p["eave_m"] = 2.75
    p["roof"] = dict(overhang_m=.45, parts=[gabled("perpendicular", 3.95)])
    tint(p, roof="#5d6f5f", panes=[GLASS, "#4d5a62"])
    p["storeys"] = []
    return lit(F, [(4.6, 1.8, 1.0, 2.2, 2), (8.1, 1.8, 1.0, 2.2, 2), (7.0, .5, 2.75, 3.25, 1)], "#6a4030")


@patch("246273490", "ulica Wybickiego", S24, "pale yellow plaster under roofs of dark red sheet: a tall gable to the street with a window, a door below it under a little red hipped porch, and a lower wing at the left with the garage", "Żółty dom pod czerwoną blachą z garażem w skrzydle, ul. Wybickiego")
def wybickiego_yellow(p):
    roof = "#8f3f42"
    plain(p, "#ece3b0", roof, eave=3.6, plinth=.3, storeys=[(1.1, 1.4, 1.3, (9.2,)), (1.1, 1.4, .9, (4.9,))], doors=[(6.7, 1.05, 2.15, 1)], door="#5a3a30",
          parts=[gabled("perpendicular", 7.65, (2.8, 10.3, 0, 12.3)), gabled("parallel", 7.0, (0, 6.5, 2.7, 12.2))], chimneys=[(4.6, 7.2, 8.4)])
    b = lit(F, [(6.0, 1.2, 4.5, 5.9, 2)], WHITE) + [on(F, .45, 2.75, .02, 2.2, "#4a3a35", out=.07)]
    return b + [slab(5.6, 8.0, -1.3, 0, 2.55, 2.68, "#e2d9a6"), tent([(5.45, -1.45), (8.15, -1.45), (8.15, .3), (5.45, .3)], [(6.8, -.3), (6.8, .2)], 2.68, 3.4, roof)] + [slab(t, t + .1, -1.25, -1.15, 0, 2.55, WHITE) for t in (5.65, 7.85)]


@patch("246273486", "ulica Wybickiego", S24, "a white cube of two storeys under a low roof of grey sheet, a broad window over a small balcony at the right and a narrower one beside it; the lower floor stands behind a pine", "Biała kostka z balkonem, ul. Wybickiego")
def wybickiego_cube(p):
    plain(p, "#e6e4de", "#8f9397", eave=7.65, plinth=.7, storeys=[(1.5, 1.4, 1.8, (3.0, 8.6)), (4.7, 1.4, 1.5, (4.0,)), (4.7, 1.4, 2.6, (8.3,))], doors=[(5.7, 1.0, 2.1, 4)], parts=[gabled("parallel", 9.6, kind="hip")], chimneys=[(4.0, 4.0, 10.4)], side="#e6e4de")
    return railing_of(F, 6.6, 10.4, 4.35, 1.0, "#4a4d50")


@patch("246273169", "ulica Wybickiego", S24, "the right part of the house is a tall gable to the street with two windows, the left a lower wing with a brown garage door; the door between them under a hipped porch of red tiles")
def wybickiego13(p):
    roof = p["colors"]["roof"]
    p["roof"]["parts"] = [gabled("perpendicular", 7.7, (4.0, 10.4, 0, 8.8), eave_m=3.65), gabled("parallel", 7.3, (0, 4.2, .5, 18.2))]
    p["storeys"], p["front"], p["eave_m"], p["cornice"] = [], dict(doors=[]), 3.6, dict(height_m=.02)
    without(p, lambda b: b["rect_m"][2] > -2)
    tint(p, panes=[GLASS, "#4d5a62"], trim=p["colors"]["wall"])
    b = lit(F, [(6.2, .95, 4.5, 5.8, 1), (8.3, .95, 4.5, 5.8, 1), (9.0, 1.4, 1.1, 2.5, 2)], "#6a4030") + [on(F, .6, 3.3, .02, 2.3, "#5a3d30", out=.06)]
    b += [wedge(4.2, 6.75, .5, 8.8, 3.55, 3.6, 7.07, p["colors"]["wall"], top=roof)]
    b += leaf(F, 5.9, 1.0, .2, 2.3, "#6a4030", "#6a4030", ((.2, .8, .45, .92),)) + [slab(4.3, 7.9, -1.6, 0, 2.6, 2.72, "#d9d4c8"), tent([(4.1, -1.8), (8.1, -1.8), (8.1, .3), (4.1, .3)], [(6.1, -.5), (6.1, .2)], 2.72, 3.75, roof)]
    return b + [slab(t, t + .28, -1.55, -1.27, 0, 2.6, "#b5ada0") for t in (4.35, 7.55)] + [slab(4.3, 7.9, -1.6, 0, -.3, .18, "#a5806c")]


@patch("246273167", "ulica Wybickiego", S24, "a low house of dark red-brown boards under a broad roof of rust-red sheet with a big dormer of dark green boards in the middle; the left end stands behind larches and is guessed", "Drewniany dom z zieloną facjatą pod rudą blachą, ul. Wybickiego")
def wybickiego_dormer(p):
    red, green, roof = "#6e3d33", "#3d5a4c", "#8f4d40"
    plain(p, red, roof, eave=3.2, plinth=.4, walls="timber", storeys=[(1.15, 1.35, 1.2, (1.5, 8.4))], doors=[(5.9, 1.0, 2.05, 2)], parts=[gabled("parallel", 7.75, kind="half_hip", hip_from=.55)], chimneys=[(5.9, 4.2, 8.6)], overhang=.45)
    b = [slab(2.7, 6.9, .15, 4.0, 3.3, 6.3, green, pattern="timber"), tent([(2.4, -.2), (7.2, -.2), (7.2, 4.6), (2.4, 4.6)], [(4.8, 1.7), (4.8, 4.5)], 6.3, 7.5, roof)]
    b += lit(((2.7, .15), (6.9, .15)), [(2.1, 1.8, 4.1, 5.5, 3)], WHITE, case=WHITE, wide=.08) + [wedge(2.5, 7.1, -.9, .3, 3.05, 3.1, 3.75, roof)]
    return b + [on(F, t - .75, t + .75, 1.0, 2.65, "#c9a070", out=.02) for t in (1.5, 8.4)]


@patch("246273181", "ulica Wybickiego", S24, "the walls beside the porch are of honey-coloured boards, the roof of old grey fibre-cement")
def wybickiego7(p):
    tint(p, wall="#bf8f55", side="#bf8f55", gable="#bf8f55")
    p["walls"] = "timber"
    return []


@patch("217424538", "ulica Wybickiego", S24, "the squares are a faded pink and a pale cream-green")
def wybickiego2(p):
    for old, new in (("#cf9f8d", "#d2aea8"), ("#a9ae86", "#c6c9a6")):
        repaint(p, old, new)
    return []


def old_post(p):
    tint(p, trim="#e6e3da", surround="#e6e3da", plinth="#dfdbd1", roof="#79807e", frame="#6d4732", door="#6d4732")
    repaint(p, "#d2a03f", "#6d4732")
    repaint(p, "#474c50", "#79807e")
    if "pilasters" in p:
        p["pilasters"] = dict(p["pilasters"], color="#e6e3da")
    if "annexes" in p:
        p["annexes"] = [dict(q, top="#79807e") if q.get("top") == "#474c50" else q for q in p["annexes"]]


@patch("246273175", "ulica Wybickiego", S24, "white plaster without coloured borders, brown windows, a grey-green roof of old standing-seam sheet")
def post_wing(p):
    old_post(p)
    p["front"]["bays_t_m"] = [1.2, 4.6, 7.9, 11.0, 14.5, 18.1, 22.6]
    return []


@patch("246273171", "ulica Wybickiego", S24, "white plaster without coloured borders, brown windows, a grey-green roof of old standing-seam sheet with a low dormer over the end to the square")
def post_main(p):
    old_post(p)
    tint(p, panes=[GLASS, "#5d676c"])
    b = [slab(6.6, 9.9, 1.9, 4.5, 4.4, 6.35, "#5d6361"), wedge(6.3, 10.2, 1.6, 4.9, 6.2, 6.35, 7.0, "#79807e")]
    return b + lit(((6.6, 1.9), (9.9, 1.9)), [(1.0, .8, 5.55, 6.2, 1), (2.3, .8, 5.55, 6.2, 1)], "#6d4732")


# ---- ulica Portowa

@patch("247401197", "ulica Portowa", S24, "the left half of a white pair under a red-brown roof, its corner edged in red-brown, white windows and a balcony on the first floor", "Biała połowa bliźniaka z balkonem, ul. Portowa")
def portowa_white(p):
    tint(p, wall="#ebe8e2", side="#ebe8e2", gable="#ebe8e2", trim="#ebe8e2", roof="#8d4b45")
    repaint(p, "#d8d2c4", "#ebe8e2")
    twin_roof(p, "#8d4b45")
    p["annexes"] = [dict(q, top="#8d4b45") for q in p["annexes"]]
    p["storeys"] = [dict(sill_m=1.2, height_m=1.4, width_m=1.5, bays_t_m=[2.1, 6.9]), dict(sill_m=3.9, height_m=1.4, width_m=1.4, bays_t_m=[2.0])]
    p["front"] = dict(doors=[])
    return [on(F, .02, .2, .5, 5.7, "#8d4b45", out=.08), *lit(F, [(5.6, 1.7, 3.45, 5.4, 2)], WHITE), *railing_of(F, 4.0, 7.4, 3.4, 1.0, "#5a5a58")]


@patch("217424502", "ulica Portowa", S24, "the end wall is a faded salmon pink")
def kasztanowa46c(p):
    p["paint"] = [dict(q, color="#cf9d8f") if q["color"] == "#b97870" else q for q in p["paint"]]
    return []


# ---- ulica Obrońców Westerplatte and beside it

@patch("237779615", "ulica Sucharskiego", S24, "the side to the street is a grey wall with a row of low windows in green film right under the sheet mansard")
def sucharskiego8e(p):
    p["blocks"] = [dict(q, rect_m=[*q["rect_m"][:2], q["rect_m"][2] - 2.4, q["rect_m"][3] - 2.4]) if q["color"] == "#e2e3e2" and q["rect_m"][1] < .1 and 7 < q["rect_m"][2] < 7.5 else q for q in p["blocks"]]
    without(p, lambda b: b["rect_m"][1] < .1 and b["to_m"] < 3.3 and b["color"] in ("#6f7a80", "#4a555b"))
    L = ((0, 20.7), (0, 0))
    return [q for s, w in ((3.0, 3.0), (6.4, 1.6), (11.0, 1.6), (13.2, 1.5), (16.9, 1.3), (19.2, 1.3)) for q in glazed(L, s - w / 2, s + w / 2, 2.95, 3.6, WHITE, "#6fae45" if s > 5 else GLASS, 2, out=.05, rim=.05)] + [on(L, 9.0, 10.0, .25, .6, "#3a3d40", out=.03)]


@patch("237779790", "ulica Sucharskiego", S24, "the side to the street: two pairs of windows low down and between them a tall glazed bay over a glazed porch with a fan of steps")
def sucharskiego10a(p):
    without(p, lambda b: b["rect_m"][0] > 9.3)
    R = ((9.45, 1.8), (9.45, 16.1))
    b = [on(R, 5.9, 9.1, 3.4, 10.9, "#e4e7e6", out=.55, near=-.2)]
    b += [on(R, 5.9 + 1.06 * k + .08, 5.9 + 1.06 * (k + 1) - .02, y, y + 1.65, "#7c95a8", out=.6, near=.5) for k in range(3) for y in (3.55, 5.35, 7.25, 9.1)]
    b += [on(R, 5.5, 9.5, .75, 3.4, "#e4e7e6", out=1.5, near=-.1), on(R, 5.4, 9.6, 3.35, 3.5, "#d5d8d7", out=1.65, near=0)] + [on(R, a, z, .95, 3.2, "#6d7d86", out=1.54, near=1.4) for a, z in ((5.65, 6.55), (6.7, 7.45), (7.55, 8.3), (8.45, 9.35))]
    b += [on(R, 4.8 - .35 * k, 9.8 + .35 * k, -.3, .75 - .18 * k, "#8a8c8e", out=2.5 + .32 * k, near=0) for k in range(4)]
    return b + lit(R, [(s, 1.0, 1.35, 2.75, 1) for s in (2.0, 3.8)] + [(s, .8, 1.35, 2.65, 1) for s in (10.4, 11.9)], "#855445") + [on(R, .05, 14.2, 3.1, 3.3, "#c9b79a", out=.03), on(R, 2.4, 3.3, .1, .5, DARK, out=.03)]


@patch("440237585", "ulica Obrońców Westerplatte", S24, "since the picture of 2012 the house has been clad anew: dark red-brown boards and a graphite sheet roof with a broad dormer; under a pent roof the glazed white veranda", "Ciemny drewniany dom z lukarną i oszkloną werandą, ul. Limanowskiego 37")
def limanowskiego37(p):
    dark, roof = "#6d4538", "#585c60"
    for q in p["bodies"]:
        q["color"] = dark
    for old, new in (("#c08a3a", dark), ("#6a4038", roof)):
        repaint(p, old, new)
    without(p, lambda b: b["rect_m"][0] >= 2.9 and b["rect_m"][1] <= 6.4 and b["rect_m"][3] < 2.05)
    b = [slab(2.6, 6.7, 1.5, 5.6, 3.7, 5.9, dark, pattern="timber"), wedge(2.3, 7.0, 1.1, 5.8, 5.8, 5.95, 7.2, roof)] + lit(((2.6, 1.5), (6.7, 1.5)), [(1.35, .95, 4.35, 5.55, 2), (2.65, .95, 4.35, 5.55, 2)], WHITE, case=WHITE, wide=.07)
    b += [wedge(2.8, 6.5, -.35, 1.95, 3.0, 3.05, 3.95, roof)] + glazed(F, 3.2, 6.1, 1.0, 2.75, WHITE, GLASS, 5, (2.2,)) + glazed(((3.1, 1.9), (3.1, 0)), .15, 1.8, 1.0, 2.75, WHITE, GLASS, 3, (2.2,)) + glazed(((6.2, 0), (6.2, 1.9)), .1, 1.75, 1.0, 2.75, WHITE, GLASS, 3, (2.2,))
    tint(p, panes=[GLASS, "#4a555b"])
    return b


# ---- ulica Nadrzeczna

@patch("244854885", "ulica Nadrzeczna", A24, "the right part of the front opens in two loggias with ochre-yellow walls, glazed doors and green rails; only the left one has the window with a green shutter")
def nadrzeczna46(p):
    without(p, lambda b: b["rect_m"][0] > 5.3 and b["rect_m"][1] < 9.0 and b["rect_m"][2] > -.2)
    tint(p, panes=[GLASS, "#4d5a62"])
    b = [on(F, 5.35, 8.95, .5, 6.6, "#d9a65c", out=.03)]
    for y in (.7, 3.75):
        b += lit(F, [(6.9, 1.9, y + .05, y + 2.25, 3)], WHITE, out=.05) + railing_of(F, 5.35, 8.95, y, .95, "#4f7a62", slab_color="#e2dccd")
    return b + [on(F, 5.2, 5.35, .3, 6.7, "#f1efe8", out=.95, near=0)]


@patch("246795315", "ulica Nadrzeczna", A24, "the left half of one timber house for two families: honey-brown level boards, white windows in broad frames, a hipped roof of grey sheet with a small gable in the middle, a porch with its own hipped roof before the middle", "Miodowy drewniany dom dwurodzinny, lewa połowa, ul. Nadrzeczna")
def nadrzeczna_double(p):
    wood, roof = "#a9753f", "#8b8d8f"
    plain(p, wood, roof, eave=5.75, plinth=.4, walls="timber", storeys=[], trim="#8a5c33", parts=[gabled("perpendicular", 7.85, (0, 10.05, 0, 10.9), "hip")], chimneys=[(4.0, 5.6, 8.5)])
    b = lit(F, [(3.0, 1.15, 3.9, 5.2, 2), (3.0, 1.15, 1.3, 2.7, 2), (1.0, .95, 1.3, 2.7, 1)], WHITE, case=WHITE, wide=.1)
    b += [slab(3.95, 7.7, -1.7, 0, -.3, 2.75, wood, pattern="timber"), tent([(3.6, -2.05), (8.05, -2.05), (8.05, .2), (3.6, .2)], [(5.0, -.2), (6.6, -.2)], 2.75, 3.75, "#6f6566"), *lit(((3.95, -1.7), (7.7, -1.7)), [(1.0, 1.0, 1.2, 2.4, 2), (2.75, 1.0, 1.2, 2.4, 2)], WHITE, case=WHITE, wide=.08)]
    return b + [slab(4.2, 6.0, -.35, 2.4, 5.8, 6.95, wood, shape="gable", top=roof)]


@patch("246795323", "ulica Nadrzeczna", A24, "the right half of one timber house for two families: honey-brown level boards and white windows; the roof is drawn with the left half", "Miodowy drewniany dom dwurodzinny, prawa połowa, ul. Nadrzeczna")
def nadrzeczna_double_right(p):
    plain(p, "#a9753f", "#8b8d8f", eave=5.75, plinth=.4, walls="timber", storeys=[], trim="#8a5c33", parts=[gabled("parallel", 5.75, kind="flat")], chimneys=[], overhang=.05)
    return lit(F, [(3.0, 1.15, 3.9, 5.2, 2), (3.7, .95, 1.3, 2.7, 2)], WHITE, case=WHITE, wide=.1)


def cube(p, wall, roof, eave, top, *, plinth=1.0, chimney=(3.0, 4.0)):
    """A two-storey cube over a raised cellar under a low hipped roof."""
    plain(p, wall, roof, eave=eave, plinth=plinth, storeys=[], parts=[gabled("parallel", top, kind="hip")], stone="#8d8a82", chimneys=[(chimney[0], chimney[1], top + .9)])
    p["quiet_sides"]["levels"] = [dict(sill_m=2.0, height_m=1.4, width_m=1.2), dict(sill_m=5.0, height_m=1.4, width_m=1.2)]


@patch("246795335", "ulica Nadrzeczna", A24, "a white-grey cube of two storeys and a low attic: at the left a window over the stairs to the door under a canopy, at the right a projecting part with a balcony; the right-hand end is blurred on the picture and guessed", "Biała kostka z balkonem i schodami, ul. Nadrzeczna")
def nadrzeczna_white(p):
    cube(p, "#dfdfdd", "#74706d", 8.3, 9.7)
    b = lit(F, [(3.4, 1.9, 5.1, 6.6, 2), (7.6, 1.1, 4.55, 6.6, 1), (7.5, 1.6, 2.0, 3.4, 2), (2.7, .7, 7.4, 7.8, 1), (7.6, .7, 7.4, 7.8, 1)], WHITE) + railing_of(F, 5.1, 9.3, 4.45, 1.05, "#33363a")
    b += [on(F, .1, 9.9, y, y + .28, "#eeeeec", out=.02) for y in (4.0, 6.85)] + leaf(F, 3.4, 1.1, 1.35, 3.4, "#6d4c3e", WHITE) + [on(F, .5, 4.9, 3.75, 3.9, "#5a4a44", out=1.2)]
    return b + [slab(2.6, 4.4, -1.3, 0, -.3, 1.3, "#9a9790")] + [slab(2.6, 4.4, -1.3 - .3 * (k + 1), -1.3 - .3 * k, -.3, 1.3 - .19 * (k + 1), "#9a9790") for k in range(6)]


@patch("246793168", "ulica Nadrzeczna", A24, "a cube in light beige render: broad white windows at the left, at the right a balcony over a wide window, a small attic window, stairs with a rail up to the door", "Beżowa kostka z balkonem, ul. Nadrzeczna 157")
def nadrzeczna_beige(p):
    cube(p, "#cdc6b4", "#9a9690", 8.1, 9.5, chimney=(2.6, 4.2))
    b = lit(F, [(2.6, 2.2, 5.0, 6.4, 3), (2.6, 2.2, 2.0, 3.4, 3), (6.6, 2.0, 4.5, 6.4, 3), (6.7, 3.0, 2.0, 3.5, 4), (4.6, .55, 7.2, 7.6, 1)], WHITE)
    return b + railing_of(F, 4.1, 8.8, 4.4, 1.05, "#4a4744") + leaf(F, 4.6, .95, 1.1, 3.2, "#7a5a48", WHITE) + [slab(4.0, 5.2, -.5 - .3 * (k + 1), -.3 * k if k else 0, -.3, 1.05 - .17 * k, "#a5a29a") for k in range(6)]


@patch("246793160", "ulica Nadrzeczna", A24, "a cube in light beige render set back in the garden: at the left a balcony over a glazed bay, at the right windows, a low hipped roof of old sheet", "Beżowa kostka w głębi ogrodu, ul. Nadrzeczna")
def nadrzeczna_beige_back(p):
    cube(p, "#cbc4b3", "#8d857c", 8.5, 9.9, chimney=(6.6, 4.4))
    b = lit(F, [(5.2, 2.0, 5.0, 6.4, 2), (1.9, 1.6, 4.6, 6.4, 2), (5.2, 2.0, 2.0, 3.4, 2)], WHITE)
    b += [slab(.3, 3.7, -1.3, 0, -.3, 4.2, "#cbc4b3"), *lit(((.3, -1.3), (3.7, -1.3)), [(1.7, 2.8, 2.0, 3.6, 4)], WHITE), *railing_of(((.3, -1.3), (3.7, -1.3)), -.05, 3.45, 4.35, .12, "#8aa394")]
    return b


@patch("244854914", "ulica Nadrzeczna", A24, "a new white house under a graphite roof: a gable to the street with one tall window and a glazed rail, below it a door of orange-brown boards and a wall of grey stone; the wing to the right is guessed", "Nowy biały dom z grafitowym szczytem, ul. Nadrzeczna")
def nadrzeczna_new(p):
    roof = "#4a4e53"
    plain(p, "#eceae6", roof, eave=5.7, plinth=.15, storeys=[(1.0, 1.5, 1.6, (9.4,)), (3.6, 1.4, 1.2, (9.4,))], frame="#3c3f43", door="#b8713f", parts=[gabled("perpendicular", 8.2, (0, 7.7, 0, 14.0)), gabled("parallel", 7.6, (3.8, 11.2, 1.9, 11.0))], chimneys=[(5.6, 6.0, 9.2)])
    A, B = ((0, 1.9), (3.5, 1.9)), ((3.5, 0), (7.7, 0))
    b = lit(A, [(2.0, .9, 3.4, 5.5, 1)], "#3c3f43") + railing_of(A, 1.4, 2.6, 3.35, .18, "#5a5f63") + leaf(A, 1.9, 1.3, .12, 2.4, "#b8713f", "#3c3f43")
    return b + [on(B, .05, 4.15, .1, 2.8, "#9a958c", out=.05, pattern="brick"), *lit(B, [(2.1, 2.2, .3, 2.4, 2), (2.1, 1.0, 3.6, 5.4, 1)], "#3c3f43", out=.07)]


# ---- ulica Kasztanowa, Śródmieście

@patch("247403333", "ulica Kasztanowa", S24, "a timber house in dark red-brown boards under a blue-grey sheet roof broken like a mansard: the middle runs up in a gabled attic with a balcony over the porch, a white window with small panes at the right; the left end stands behind a chestnut and is drawn like the right one", "Ciemnoczerwony drewniany dom z balkonem nad gankiem, ul. Kasztanowa")
def kasztanowa_timber(p):
    red, roof = "#623b34", "#626780"
    plain(p, red, roof, eave=3.5, plinth=.5, walls="timber", storeys=[], trim="#4d302a", parts=[gabled("parallel", 7.6, (0, 12.1, 0, 8.0), "half_hip", hip_from=.6), gabled("perpendicular", 7.8, (3.4, 8.7, .3, 10.6), eave_m=5.4)], chimneys=[(8.8, 4.2, 8.5)])
    U = ((3.4, .3), (8.7, .3))
    b = [slab(3.4, 8.7, .3, 4.0, 3.4, 5.45, red, pattern="timber"), face(U, [(0, 5.4), (5.3, 5.4), (2.65, 7.7)], red, out=.02, near=-.2, pattern="timber")]
    b += lit(U, [(1.4, 1.2, 4.0, 5.3, 2), (3.7, 1.1, 3.6, 5.6, 2)], WHITE, case="#8a5a48", wide=.08) + railing_of(((3.6, 0), (8.5, 0)), 0, 4.9, 3.5, 1.5, "#6d4438", slab_color="#4d302a")
    b += [slab(t, t + .14, -1.45, -1.31, 0, 3.35, "#5a3a32") for t in (3.7, 6.0, 8.3)] + leaf(F, 5.4, 1.1, .5, 2.6, "#4d302a", WHITE, ((.2, .8, .5, .9),)) + [slab(3.6, 8.5, -1.5, 0, -.3, .48, "#8a7f74")]
    for t in (1.8, 10.3):
        b += lit(F, [(t, 1.7, 1.3, 2.8, 4)], WHITE, case=WHITE, wide=.1) + [on(F, t - .8, t + .8, y, y + .04, WHITE, out=.115, near=.05) for y in (1.8, 2.3)]
    return b


@patch("245164270", "ulica Śródmieście", S24, "a low shop: a wall of olive-green brick with a band of cream plaster and a row of high windows above it, a white glazed door and shop windows further on, over it all a broad edge of green corrugated sheet; the sides away from the street are guessed", "Parterowy sklep z oliwkowej cegły pod zieloną blachą, Śródmieście")
def srodmiescie_shop(p):
    olive, cream, green = "#8d9068", "#ece5cd", "#6f8a5a"
    plain(p, cream, green, eave=3.35, plinth=.2, storeys=[(1.7, .7, 1.8, (2.2, 6.1, 10.0))], parts=[gabled("parallel", 3.45, kind="flat")], chimneys=[], overhang=.05, side=cream, facades=dict(right=dict(plain=True, openings=[])))
    R = ((12.3, 0), (12.3, 24.6))
    b = [on(R, 0, 11.75, 0, 1.55, olive, out=.05, pattern="brick"), on(R, 14.0, 24.6, 0, 1.4, olive, out=.05, pattern="brick"), on(F, 0, 10, 0, 1.55, olive, out=.05, pattern="brick"), on(((10, 0), (12.3, 0)), 0, 2.3, 0, 1.55, olive, out=.05, pattern="brick")]
    b += lit(R, [(s, 2.2, 1.9, 2.55, 2) for s in (1.4, 4.0, 6.8, 9.6)] + [(15.6, 3.0, 1.45, 2.65, 2), (18.3, 1.4, 1.45, 2.65, 1), (21.6, 3.4, 1.9, 2.6, 2)], WHITE) + leaf(R, 12.85, 1.8, .15, 2.4, WHITE, WHITE, ((.07, .46, .1, .93), (.54, .93, .1, .93)))
    for line, n in ((R, 24.6), (((0, 0), (12.3, 0)), 12.3), (((0, 24.6), (0, 0)), 24.6)):
        b += [on(line, -.4, n + .4, 2.85, 3.05, "#5a7048", out=.55), on(line, -.4, n + .4, 3.05, 3.75, green, out=.4)]
    return b


# ---- ulice Słowackiego, Storczykowa, Konarskiego, Kwaśna

@patch("440049744", "ulica Słowackiego", A24, "a broad house of light grey plaster under a red tiled roof with clipped ends: a gable in the middle over a balcony, a dormer on either side of it, windows in pairs", "Jasny dom z czerwonym dachem i dwiema lukarnami, ul. Słowackiego")
def slowackiego_red(p):
    wall, roof = "#dcdad6", "#a5564a"
    plain(p, wall, roof, eave=6.6, plinth=.5, storeys=[(1.3, 1.4, 1.1, (2.9, 4.5, 12.6, 14.4)), (4.3, 1.4, 1.1, (2.9, 4.5, 12.6, 14.4))], doors=[], parts=[gabled("parallel", 10.35, (.9, 16.7, 0, 10.3), "half_hip", hip_from=.55), gabled("perpendicular", 9.75, (6.9, 10.4, 0, 6.0), eave_m=7.6)], chimneys=[(9.6, 4.4, 11.0)])
    M, U = ((7.4, 1.4), (9.9, 1.4)), ((6.9, 0), (10.4, 0))
    b = [slab(6.9, 10.4, 0, 4.0, 6.5, 7.65, wall), face(U, [(0, 7.6), (3.5, 7.6), (1.75, 9.65)], wall, out=.02, near=-.2), *lit(U, [(1.75, 1.3, 7.0, 8.3, 2)], WHITE)]
    b += lit(M, [(1.25, 1.5, 3.7, 5.8, 2)], WHITE) + leaf(M, 1.25, 1.1, .5, 2.7, "#7a5545", WHITE) + railing_of(U, .1, 3.4, 3.6, .3, "#4a4744") + [on(U, .05, 3.45, 3.45, 3.6, "#c9c5bb", out=.3, near=-1.4), on(U, .05, 3.45, 6.1, 6.2, "#a9b0a9", out=.8, near=-.2)]
    for t in (3.6, 13.6):
        b += [slab(t - 1.0, t + 1.0, .9, 4.0, 6.9, 8.3, wall), slab(t - 1.35, t + 1.35, .5, 4.6, 8.3, 9.0, wall, shape="gable", top=roof), *lit(((t - 1.0, .9), (t + 1.0, .9)), [(1.0, 1.1, 7.2, 8.2, 2)], WHITE)]
    return b


@patch("439564835", "ulica Słowackiego", A24, "white plaster behind a row of thujas: the end of a two-storeyed house with its gable to the street, a window under the ridge and a loggia with a brown rail at the right, and a long low wing under light grey sheet", "Biały dom z loggią w szczycie i długim niskim skrzydłem, ul. Słowackiego")
def slowackiego_white(p):
    wall, roof = "#eae8e2", "#a9adaf"
    plain(p, wall, roof, eave=4.7, plinth=.3, storeys=[(1.0, 1.4, 1.1, (1.6, 4.9, 8.2))], parts=[gabled("parallel", 7.3, (0, 9.8, 0, 5.4), eave_m=5.0), gabled("parallel", 4.75, (0, 6.5, 5.4, 18.2), "flat")], chimneys=[(5.6, 5.9, 7.3)], frame=BROWN, facades=dict(right=dict(plain=True, openings=[])))
    R, S = ((9.82, 0), (9.82, 5.4)), ((6.53, 5.4), (6.53, 18.2))
    b = [slab(0, 9.8, 0, 5.4, 4.6, 5.0, wall), wedge(0, 6.5, 5.4, 18.2, 4.65, 5.85, 4.85, wall, "t", top=roof), on(R, 3.2, 5.35, 2.75, 5.0, "#a9a49a", out=.02)]
    b += lit(R, [(1.9, .95, 1.0, 2.3, 1), (4.2, .95, .2, 2.3, 1), (1.9, .95, 3.6, 4.9, 1), (2.7, .9, 5.75, 6.3, 1), (4.3, .95, 2.8, 4.9, 1)], BROWN) + railing_of(R, 3.2, 5.35, 2.75, .3, "#7a4a3c")
    return b + lit(S, [(2.4, 1.1, 1.4, 2.6, 2), (6.4, 1.1, 1.4, 2.6, 2), (10.4, 1.1, 1.4, 2.6, 2)], BROWN)


@patch("440049742", "ulica Słowackiego", A24, "beige plaster over a grey foot under a big roof of grey tiles with its ridge along the street and two roof windows, a tall chimney of yellow brick; one floor over a cellar, steps up to the door at the right, beside it a low roof over the garage", "Beżowy dom z szarą dachówką i garażem, ul. Słowackiego 72")
def slowackiego72(p):
    roof = "#90979c"
    plain(p, "#dccaa6", roof, eave=5.9, plinth=1.9, storeys=[(3.0, 1.5, 1.5, (3.0,)), (3.1, 1.3, 1.1, (6.9,)), (.7, .6, 1.3, (2.6,))], doors=[], parts=[gabled("parallel", 10.0, (.9, 10.4, 0, 10.1)), gabled("parallel", 7.1, (10.3, 13.6, 1.2, 8.0), eave_m=3.4)], stone="#a8a08f", chimneys=[(4.6, 3.4, 11.6)], chimney="#c0a470")
    p["chimneys"][0]["size_m"] = [.7, 1.0]
    p["annexes"] = [dict(rect_m=[10.4, 13.8, .9, 8.2], height_m=3.4, color="#d3c19d", top=roof)]
    b = leaf(F, 9.0, 1.0, 1.9, 4.0, "#6d4c3e", WHITE) + [slab(8.0, 10.0, -1.2, 0, -.3, 1.88, "#a89a86")] + [slab(8.3, 9.7, -1.2 - .3 * (k + 1), -1.2 - .3 * k, -.3, 1.88 - .2 * (k + 1), "#a89a86") for k in range(8)]
    k = (10.0 - 5.9) / 5.05
    b += [wedge(t, t + .8, 1.8, 2.9, 6.5, 5.9 + 1.8 * k + .14, 5.9 + 2.9 * k + .14, "#56646d") for t in (5.8, 8.2)]
    return b + [on(((10.4, .9), (13.8, .9)), .5, 2.9, .05, 2.3, "#4d4540", out=.05)] + [on(((10.4, .9), (13.8, .9)), 0, 3.4, 2.35, 3.4, "#7d6a5e", out=.03)]


def slowackiego_twin(p, wall, left):
    """Half of a pair of three rows of windows: cellar, two floors of rooms with balconies upstairs, attic lights under a low hipped roof of rust-red sheet."""
    edge = 5.6 if left else 2.6                                            # the rear parts are low
    W = 8.4 if left else 8.2
    plain(p, wall, "#a06052", eave=8.1, plinth=1.2, storeys=[], stone="#8f887c", parts=[gabled("parallel", 9.75, (0, W, 0, 10.0), "hip")], chimneys=[(1.6 if left else 6.4, 5.0, 10.7)])
    p["annexes"] = [dict(rect_m=[2.4, 8.7, 10.0, 14.9] if left else [-.2, 5.6, 10.0, 14.9], height_m=4.2, color=wall, top="#8d8a86")]
    p["quiet_sides"]["levels"] = [dict(sill_m=2.1, height_m=1.4, width_m=1.2), dict(sill_m=5.0, height_m=1.4, width_m=1.2)]
    A = ((4.5, 0), (8.4, 0)) if left else ((0, 0), (3.9, 0))               # the part that comes forward
    Z = ((0, 1.6), (4.5, 1.6)) if left else ((3.9, 1.4), (8.2, 1.4))
    b = lit(A, [(1.95, 1.9, 2.1, 3.5, 2), (1.95, 1.9, 4.7, 6.5, 2), (1.95, 1.3, .4, .95, 2), (1.95, .9, 7.3, 7.75, 2)], WHITE) + railing_of(A, .15, 3.7, 4.5, 1.0, "#5a4f48")
    return b + lit(Z, [(2.2, 1.7, 2.1, 3.5, 2), (2.2, 1.7, 5.0, 6.4, 2), (2.2, .9, 7.3, 7.75, 2)], WHITE)


@patch("440050136", "ulica Słowackiego", "2019-06", "the left half of a pair in old grey-brown render: broad white windows, a balcony on the first floor, small lights under the eave, a rust-red sheet roof; its outer end is blurred and guessed", "Szarobrązowa połowa bliźniaka z balkonem, ul. Słowackiego 30")
def slowackiego30(p):
    return slowackiego_twin(p, "#a89d8d", True)


@patch("440050134", "ulica Słowackiego", "2019-06", "the right half of a pair in pale green plaster, white below the balcony; broad white windows, small lights under the eave, a rust-red sheet roof; a tree hides its outer end", "Zielona połowa bliźniaka z balkonem, ul. Słowackiego")
def slowackiego30a(p):
    b = slowackiego_twin(p, "#aebf9f", False)
    return [on(((0, 0), (3.9, 0)), 0, 3.9, 1.2, 4.2, "#e6e6dd", out=.02), *b]


@patch("440050061", "ulica Słowackiego", "2019-06", "the left half of an ochre-orange pair: a long balcony on each floor before a window and a glazed door, small lights under the eave, a flight of steps along the foot of the wall; the end wall is partly blurred", "Pomarańczowa połowa bliźniaka z balkonami, ul. Słowackiego 24")
def slowackiego24(p):
    plain(p, "#d9a562", "#5f5a56", eave=8.9, plinth=1.7, storeys=[], stone="#a39c90", parts=[gabled("parallel", 10.8, (0, 8.5, 0, 9.4))], chimneys=[(1.6, 5.4, 11.7)],
          facades=dict(left=dict(plain=True, openings=[dict(at_m=3.4, width_m=1.0, sill_m=y, height_m=1.5, frame=WHITE) for y in (2.7, 5.6)] + [dict(at_m=8.0, width_m=1.0, sill_m=y, height_m=1.5, frame=WHITE) for y in (2.7, 5.6)])))
    b = []
    for y in (1.85, 5.0):
        b += lit(F, [(3.2, 1.5, y + .95, y + 2.35, 2), (5.6, 1.9, y + .1, y + 2.35, 3)], WHITE) + railing_of(F, .4, 8.5, y, 1.0, "#6a4a3a", slab_color="#c9b08a")
    b += lit(F, [(3.0, 1.2, 8.1, 8.5, 1), (6.2, 1.2, 8.1, 8.5, 1), (5.4, 1.4, .5, 1.1, 2)], WHITE)
    return b + [slab(1.7 - .32 * (k + 1), 1.7 - .32 * k, -1.05, 0, -.3, 1.8 - .22 * k, "#a8a298") for k in range(8)]


@patch("247163789", "ulica Konarskiego", A24, "a tall house of white silicate brick over a foot of red-brown clinker, its gable to the street, single windows in white frames, brown ones in the set-back part beside it; before the front lies open ground, although the plan of the map runs on", "Dom z białej cegły na ceglanym cokole, ul. Konarskiego")
def konarskiego_white(p):
    plain(p, "#dedbd3", "#6a5a52", eave=7.9, plinth=1.4, walls="brick", storeys=[], stone="#a06a52", parts=[gabled("perpendicular", 11.0, (0, 11.7, 3.0, 14.3))], chimneys=[(5.0, 9.0, 11.8)],
          annexes=[dict(rect_m=[-.4, 9.2, -.4, 3.0], height_m=0), dict(rect_m=[6.0, 9.2, 2.9, 5.6], height_m=0)])
    p["quiet_sides"]["levels"] = [dict(sill_m=2.1, height_m=1.5, width_m=1.1), dict(sill_m=5.1, height_m=1.5, width_m=1.1)]
    A, B = ((0, 3.0), (6.0, 3.0)), ((6.0, 5.6), (12.1, 5.6))
    b = lit(A, [(3.6, 1.2, y, y + 1.6, 2) for y in (2.1, 5.1)] + [(3.6, 1.1, .5, 1.0, 1), (4.2, 1.1, 8.3, 9.4, 1)], WHITE, sill="#b9b5ab")
    return b + lit(B, [(1.6, 1.3, y, y + 1.5, 2) for y in (2.1, 5.1)] + [(4.2, 1.3, y, y + 1.5, 2) for y in (2.1, 5.1)], "#6a4a3a")


def kwasna_half(p, wall, roof, left):
    plain(p, wall, roof, eave=8.0, plinth=1.2, storeys=[], stone="#9a958b", parts=[gabled("parallel", 10.0, (0, 7.9 if left else 6.2, 0, 12.3) if left else (0, 6.2, 0, 12.3), "gable")], chimneys=[(2.6, 6.0, 10.8)])
    p["quiet_sides"]["levels"] = [dict(sill_m=2.1, height_m=1.4, width_m=1.2), dict(sill_m=5.0, height_m=1.4, width_m=1.2)]


@patch("250098898", "ulica Kwaśna", "2013-05", "the left half of a pair in salmon-beige render under a red-brown roof: a balcony door on each floor with an iron rail, windows beside them behind a tree", "Beżowa połowa bliźniaka z balkonami, ul. Kwaśna 43")
def kwasna43(p):
    kwasna_half(p, "#dcc6b2", "#8a5f52", True)
    b = []
    for y in (1.35, 4.45):
        b += lit(F, [(2.6, 1.5, y + .08, y + 2.2, 2), (6.1, 1.6, y + .85, y + 2.2, 2)], WHITE) + railing_of(F, 1.2, 4.6 if y > 4 else 5.6, y, 1.0, "#8a6a58")
    return b + lit(F, [(6.0, .8, 7.3, 7.7, 1)], WHITE)


@patch("250098918", "ulica Kwaśna", "2013-05", "the right half of the pair, painted white, with long balconies on both floors between white posts under a wide eave; its upper corner is blurred", "Biała połowa bliźniaka z balkonami, ul. Kwaśna")
def kwasna45(p):
    kwasna_half(p, "#e3e1da", "#8a5f52", False)
    p["annexes"] = [dict(rect_m=[6.2, 8.0, -.3, 7.2], height_m=0), dict(rect_m=[6.2, 8.0, 7.2, 12.6], height_m=4.4, color="#e3e1da", top="#8d8a86")]
    b = []
    for y in (1.35, 4.45):
        b += lit(F, [(2.0, 1.5, y + .85, y + 2.2, 2), (4.5, 1.7, y + .08, y + 2.2, 2)], WHITE) + railing_of(F, .5, 6.1, y, 1.3, "#4a4d50")
    return b + [slab(t, t + .16, -1.3, -1.14, 0, 7.8, "#e9e7e0") for t in (.5, 5.9)] + [slab(.3, 6.3, -1.45, .1, 7.75, 7.9, "#dcd9d0")]


@patch("439564945", "ulica Słowackiego", "2019-06", "the gable away from its own street, seen from the main road: rough grey render, a window on each floor and a narrow one beside it, a brown tiled roof, a lean-to of brown sheet along the foot", "Szary dom z wysokim szczytem, ul. Storczykowa")
def storczykowa(p):
    tint(p, wall="#aaa59b", side="#aaa59b", gable="#aaa59b", trim="#aaa59b", roof="#7a5c50", panes=[GLASS, "#5c676c"])
    B = ((9.3, 11.4), (0, 11.4))
    p["facades"] = dict(back=dict(plain=True, openings=[]))
    b = lit(B, [(4.1, 1.5, 3.6, 5.0, 2), (4.1, 1.5, 6.6, 8.0, 2), (6.4, .7, 6.6, 8.0, 1), (6.6, 1.2, 3.6, 5.0, 2)], WHITE)
    return b + [wedge(.2, 8.9, 11.4, 13.4, 2.35, 3.1, 2.4, "#7d5f52")] + [slab(t, t + .14, 13.1, 13.24, 0, 2.4, "#6a4a3e") for t in (.4, 4.5, 8.6)]


# ---- faults noted in earlier rounds

@patch("377719044", "ulica Młodości", "2012-07", "a gabled dormer on the right slope stands flush with the side wall over the door, its window above the door; the side is blank from the street to the door and has one window beyond it")
def mlodosci38b(p):
    wall, roof = "#bccbb0", "#5c7459"
    p["roofs"] = []
    without(p, lambda b: b["rect_m"][0] > 8.8 and 3.2 < b["rect_m"][2] < 4 and b["to_m"] > 3)
    R = ((8.9, 0), (8.9, 15.6))
    b = [face(F, [(0, 4.0), (8.9, 4.0), (8.9, 4.15), (4.45, 8.92), (0, 4.15)], wall, out=0, near=-15.6)]
    for t0, t1, a, z in ((-.5, 4.45, -.5, 16.1), (4.45, 9.4, -.5, 6.0), (4.45, 8.9, 6.0, 9.2), (4.45, 9.4, 9.2, 16.1)):
        y0, y1 = (round(9.0 - abs(t - 4.45) * 1.0787, 3) for t in (t0, t1))
        b.append(dict(shape="loft", axis="t", rect_m=[t0, t1, a, z], from_m=min(y0, y1), to_m=9.16, ends_m=[[a, z, y0, round(y0 + .16, 3)], [a, z, y1, round(y1 + .16, 3)]], color=roof, top=roof))
    b.append(face(R, [(6.0, 4.0), (9.2, 4.0), (9.2, 6.0), (7.6, 8.1), (6.0, 6.0)], wall, out=.015, near=-3.6))
    for a, z, low, high in ((5.55, 7.6, 5.41, 8.1), (7.6, 9.65, 8.1, 5.41)):
        b.append(dict(shape="loft", axis="d", rect_m=[5.0, 9.4, a, z], from_m=5.41, to_m=8.24, ends_m=[[5.0, 9.4, low, low + .14], [5.0, 9.4, high, high + .14]], color=roof, top=roof))
    return b + lit(R, [(7.6, 1.0, 5.0, 6.3, 2), (11.6, 1.2, 1.9, 3.3, 2)], "#f0efeb", out=.05)


@patch("440236410", "ulica Bobrowa", "2019-06", "the roof over the bay is tiled like the rest; only its edge towards the street is black")
def bobrowa5(p):
    tiles = p["colors"]["roof"]
    p["blocks"] = [dict(b, color=tiles, top=tiles, rect_m=[*b["rect_m"][:2], b["rect_m"][2] + .16, b["rect_m"][3]], ends_m=[[q[0] + .16, *q[1:]] for q in b["ends_m"]]) if roof_of_bay(b) else b for b in p["blocks"]] \
        + [dict(b, rect_m=[*b["rect_m"][:2], b["rect_m"][2], b["rect_m"][2] + .16], ends_m=[[q[0], q[0] + .16, *q[2:]] for q in b["ends_m"]]) for b in p["blocks"] if roof_of_bay(b)]
    return []


def roof_of_bay(b):
    """The two slopes over the bay of Bobrowa 5, both ends of each given across its length."""
    return b.get("shape") == "loft" and b["to_m"] > 8.5 and b["rect_m"][3] - b["rect_m"][2] > 6 and b["rect_m"][2] < -.5


def apply(entries):
    """Draw the mended fronts, with their source and what was seen."""
    done = 0
    for e in entries:
        way = e["target"].removeprefix("building-").removeprefix("osm-way-")
        if way not in PATCHES:
            continue
        f, where, date, seen, name = PATCHES[way]
        p = e["params"]
        new = f(p)
        p["colors"] = mellow(p["colors"])
        p["blocks"] = [*(p.get("blocks") or []), *mellow(new)]
        year, month = date.split("-")
        if MEASURED in e["evidence"]:
            e["evidence"] = e["evidence"].replace(MEASURED, f"Read off the picture from {where}, {month}/{year}, and estimated: {seen}. Opening sizes and what the picture does not show are estimates.")
        else:
            e["evidence"] += f" The front put beside the picture from {where}, {month}/{year}, and mended: {seen}."
        if name:
            e["name"] = name
        source = view(where, date)
        if "Look Around" in seen:
            source.update(name=f"Apple Maps, Look Around, {where}, undated (looked at in a browser; visual reference only, not copied)", url="https://maps.apple.com/look-around", license="(c) Apple; consulted as reference")
        e["sources"] = [*e["sources"], source]
        done += 1
    missing = set(PATCHES) - {e["target"].removeprefix("building-").removeprefix("osm-way-") for e in entries}
    if missing:
        raise SystemExit(f"fronts without an entry: {sorted(missing)}")
    return done
