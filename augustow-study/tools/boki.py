"""Walls beside streets and crossings that were drawn blank, looked at again in Street View wall by wall and given their real openings and
materials, or found to be really blank and marked so. Each patch adds to an entry written elsewhere: it is applied after the
streets, in the frame of that entry (t along its front, d into the plot; a wall is named by two points, the left one first as
seen from outside). Openings were measured from cameras fitted to the mapped corners, good to about 0.3 m."""
from market import mellow
from schematy8 import slab, view
from schematy11 import on
from schematy12 import wedge
from schematy13 import face
from wojska_rogi import FOOT, PALE, glazed, pavilion_front, pipe, prism, spire, turned

WHITE, DARK, GLASS = "#efeeea", "#3f444a", "#53616a"
PATCHES = {}


def patch(way, where, date, seen):
    """Register a function (params) -> blocks for one building; `seen` goes into its evidence."""
    def keep(f):
        PATCHES[way] = (f, where, date, seen)
        return f
    return keep


def blank(way, where, date, seen):
    """A wall looked at and found blank as drawn."""
    PATCHES[way] = (lambda p: [], where, date, seen)


def coat(line, long, eave, ridge, color, *, low=0.0, at=None, out=.03, pattern=None):
    """A whole gable wall in its own plaster or brick: the wall up to the eave and the triangle above it."""
    more = dict(pattern=pattern) if pattern else {}
    top = [(0, eave), (long, eave), (long / 2 if at is None else at, ridge)]
    return [on(line, 0, long, low, eave, color, out=out, near=-.05, **more), face(line, top, color, out=out, near=-.05, **more)]


def window(line, c, w, y0, y1, frame=WHITE, lights=2, *, sill="#b9b6ae", around=None, glass=GLASS, out=.05):
    """An ordinary window: an optional painted surround, the frame, the panes and the sill."""
    b = [on(line, c - w / 2 - .16, c + w / 2 + .16, y0 - .1, y1 + .16, around, out=out - .02, near=-.02)] if around else []
    b += glazed(line, c - w / 2, c + w / 2, y0, y1, frame, glass, lights, out=out)
    return b + ([on(line, c - w / 2 - .08, c + w / 2 + .08, y0 - .08, y0 - .01, sill, out=out + .07)] if sill else [])


def leaf(line, c, w, h, color, *, base=0.0, frame=None, glass=None):
    """A door in its frame, with a pane if it has one."""
    b = [on(line, c - w / 2 - .1, c + w / 2 + .1, base, base + h + .1, frame, out=.03)] if frame else []
    b += [on(line, c - w / 2, c + w / 2, base, base + h, color, out=.055)]
    return b + ([on(line, c - w / 2 + .15, c + w / 2 - .15, base + h * .45, base + h - .15, glass, out=.07, near=.03)] if glass else [])


def bush(t, d, w, h, color="#5d7340", top="#6d8449", base=0.0):
    return slab(t - w / 2, t + w / 2, d - w / 2, d + w / 2, base - .2, base + h, color, shape="bush", top=top)


# ---- up to 400 m from the market square

@patch("439567112", "ulica Jonkajtysa", "2024-09", "the north-western end: two windows on every floor and one in the peak, dark bands between them, a glazed door below; the low part beside it on the map is a hedge")
def jonkajtysa1(p):
    side, band = ((22.9, 0), (22.9, 10.3)), "#8a8378"
    p["colors"] |= dict(wall="#cdbfa8", side="#cdbfa8", gable="#cdbfa8", roof="#48635c")
    p["annexes"] = [dict(q, height_m=.05, color="#b9b4a8", top="#a9a59a") for q in p["annexes"]]
    p["blank"] = [*(p.get("blank") or []), "right"]
    b = [on(side, 0, 10.3, y0, y1, band, out=.02, near=-.02) for y0, y1 in ((5.6, 6.85), (8.6, 9.0))] + [face(side, [(.55, 9.0), (9.75, 9.0), (8.95, 9.85), (1.35, 9.85)], band, out=.02, near=-.02)]
    b += [on(side, .02, 1.45, y0, y1, "#cdbfa8", out=.03, near=0) for y0, y1 in ((5.55, 6.9), (8.55, 9.9))]
    for y0, y1 in ((5.6, 6.88), (8.55, 9.75)):
        b += window(side, 2.35, 1.45, y0, y1) + window(side, 4.6, .78, y0, y1, lights=1)
    b += window(side, 5.15, .75, 10.85, 11.75, lights=1) + window(side, 2.3, 1.5, 1.95, 3.6, DARK) + leaf(side, 4.55, 1.0, 2.3, DARK, base=.9, glass=GLASS) + [on(side, 3.9, 5.2, -.2, .88, "#8d7a6b", out=1.1)]
    b += [bush(t, d, 2.6, 2.9) for t in (25.2, 26.6) for d in (3.4, 5.4, 7.4, 9.3)]
    return b


@patch("1491859813", "ulica Kopernika", "2024-09", "the last axis of the front to Kopernika: a window under a moulded hood on the upper floor and a tall brown one below, a framed panel between them")
def hotel_end(p):
    wall, white, brown = ((0, 8.6), (0, 4.86)), "#f4f3f0", "#7a4526"
    b = [on(wall, 1.2, 2.55, 5.22, 7.08, white, out=.1), on(wall, 1.02, 2.73, 7.05, 7.2, white, out=.2), on(wall, 1.0, 2.75, 7.2, 7.26, "#4a4f56", out=.24)]
    b += glazed(wall, 1.38, 2.37, 5.3, 6.85, white, GLASS, 2, (6.35,), out=.13)
    b += [on(wall, 1.25, 2.5, 1.0, 3.42, white, out=.05)] + glazed(wall, 1.4, 2.35, 1.0, 3.28, brown, GLASS, 1, (2.75,), out=.08)
    return b + [on(wall, 1.3, 2.45, 4.4, 4.92, white, out=.1), on(wall, 1.36, 2.39, 4.46, 4.86, "#ced0d4", out=.115, near=.05)]


@patch("291376848", "ulica Szkolna", "2024-09", "the end towards Szkolna: pink like the front above, with one window on the upper floor; the ground floor is hidden behind a row of thujas and a fence, so it is left plain")
def shops_end(p):
    wall, iron = ((0, 7.05), (0, 0)), "#5a4038"
    b = window(wall, 3.7, 1.25, 4.6, 5.55, around="#efe9e4") + [on(wall, 2.95, 4.45, 5.62, 5.74, "#efe9e4", out=.09), on(wall, .5, .55, 3.2, 6.6, "#6a5a55", out=.12, near=.07), on(wall, .95, 1.0, 3.2, 6.6, "#6a5a55", out=.12, near=.07)]
    for k, (d, h) in enumerate(((6.4, 4.6), (4.7, 4.2), (3.0, 5.0), (1.6, 5.3), (.3, 5.0))):
        b += [slab(-2.7, -1.1, d - .8, d + .8, .4 * h * n, .4 * h * n + .62 * h, c, shape="cone", top=c) for n, c in enumerate(("#4f6a34", "#5c7a3c"))] + [slab(-2.0, -1.8, d - .1, d + .1, -.2, .8, "#6a4a38")]
    b += [slab(-3.25, -3.2, -1.0, 7.4, y, y + .05, iron) for y in (.25, 1.15)] + [slab(-3.24, -3.21, -1.0 + .28 * k, -.97 + .28 * k, .1, 1.3, iron) for k in range(31)]
    return b


@patch("244872034", "Rynek Zygmunta Augusta", "2024-09", "the south-eastern gable, looked at: really blank, in smooth dark grey plaster")
def market31(p):
    return coat(((13.7, 0), (13.7, 13.1)), 13.1, 7.45, 11.85, "#8b8e90", out=.06)


@patch("244877275", "ulica Kościelna", "2024-09", "the south-western gable, looked at: no openings, white blocks left bare next to the front and white plaster beyond")
def koscielna4a(p):
    wall = ((0, 14.4), (0, 0))
    return coat(wall, 14.4, 7.55, 11.7, "#e6e5e1", at=7.2, out=.05) + [on(wall, 12.2, 14.35, .7, 7.5, "#dedcd5", out=.065, near=0, pattern="brick"), on(wall, .02, 14.37, -.2, .5, "#a5a39c", out=.075)]


@patch("244868317", "ulica Wojska Polskiego", "2024-09", "the gable to Wojska Polskiego: the twin of the pavilion of no. 2 on the other side of the low range, white, with the same pilasters, hoods, balcony and grooved ground floor")
def market12(p):
    p["colors"] |= dict(wall=PALE, side=PALE, gable=PALE, plinth=FOOT, roof="#454b51", rail="#33353a", chimney="#33383c")
    p["eave_m"] = 7.6
    p["roof"] = dict(p["roof"], parts=[dict(q, ridge_m=9.5) for q in p["roof"]["parts"]])
    p["facades"] = dict(p["facades"], left=dict(plain=True, openings=[]))
    return [dict(b, rect_m=[round(v, 3) for v in b["rect_m"]]) for b in turned(pavilion_front(9.12, flowers=False), 9.15)]


blank("245889965", "ulica Młyńska", "2024-09", "the north-western side, looked at: really blank, old dark plaster with bare brick showing at the edges, a cable and two pipes on it")
blank("244870387", "ulica Skorupki", "2024-09", "the south-eastern gable, looked at: really blank above the lower shop built against it")
@patch("250102553", "ulica Żabia", "2024-09", "the south-eastern gable, looked at twice: really blank, but it rises above the roof in small steps to a flat top, beige above and yellower below, with three thin yellow bands; the boards hung on it are left out")
def zabia9(p):
    wall, beige, yellow = ((.5, 10.0), (.5, .26)), "#d2c8ae", "#d3b67c"
    b = [on(wall, 0, 9.7, .3, 3.2, yellow, out=.08, near=-.03), on(wall, 0, 9.7, 3.2, 12.3, beige, out=.08, near=-.03)]
    b.append(face(wall, [(0, 12.3), (9.7, 12.3), (9.4, 13.0), (7.5, 14.1), (7.2, 14.9), (5.7, 16.4), (4.0, 16.4), (2.5, 14.9), (2.2, 14.1), (.2, 13.0)], beige, out=.08, near=-.3))
    return b + [on(wall, 0, 9.7, y, y + .16, yellow, out=.095, near=.05) for y in (6.6, 9.2, 11.7)]
blank("245162828", "ulica Hoża", "2024-09", "the south-western end stands behind chestnuts and could not be seen from Hoża; it is left as it was")
blank("440237253", "ulica Młyńska", "2024-09", "looked for from Młyńska: hidden behind the blocks of flats, so its walls stay estimates")


# ---- along the main streets beyond

@patch("245272662", "ulica Wojska Polskiego", "2024-09", "the front and the north-eastern side: three brown windows on the upper floor, the middle one behind the solid parapet of a balcony standing on a bay, "
       "white strips at the corners, two windows and a slit in the side wall, a fence of old roofing sheets between brick piers")
def villa37(p):
    wall, white, brown = "#d8ccbf", "#ecebe8", "#7a4526"
    p["colors"] |= dict(wall=wall, side=wall, gable=wall, frame=brown)
    p.update(storeys=[], blocks=[], annexes=[dict(rect_m=[-1, 12, -1, 1.51], height_m=4.75, color=wall, top="#a9a49c")])
    p["facades"] = dict(p.get("facades") or {}, left=dict(plain=True, openings=[]))
    front, bay, side = ((.17, 1.51), (10.46, 1.52)), ((3.45, 0), (6.8, 0)), ((.17, 10.9), (.17, 1.51))
    b = [on(front, a, z, .3, 7.7, white, out=.05) for a, z in ((0, .5), (9.79, 10.29))] + [on(side, 8.9, 9.39, .3, 7.7, white, out=.05)]
    b += window(front, 1.95, 1.3, 5.15, 6.7, brown, out=.06) + window(front, 5.0, 1.2, 4.75, 6.65, brown, out=.06, sill=None) + window(front, 8.35, 1.5, 5.2, 6.7, brown, out=.06)
    b += window(front, 8.2, 1.4, 1.0, 2.6, brown, out=.06) + window(front, 1.7, 1.3, 1.0, 2.6, brown, out=.06) + [on(bay, .02, 3.33, 2.78, 2.84, "#bfb3a6", out=.03)] + glazed(bay, .9, 2.2, .35, 2.6, brown, GLASS, 2, out=.05)
    b += glazed(((6.8, .02), (6.82, 1.5)), .5, 1.25, .35, 2.6, brown, GLASS, 1, out=.05) + [slab(3.4, 6.85, -.05, .12, 4.72, 4.8, "#b9ada0")]
    b += window(side, 7.3, 1.25, 5.25, 6.75, brown, out=.06) + window(side, 2.8, 1.15, 5.3, 6.75, brown, out=.06) + glazed(side, 6.95, 7.45, .9, 2.7, brown, GLASS, 1, out=.05)
    rust, tin = ("#8a4b33", "#9a5a3c", "#7d4632"), ("#9da2a4", "#a9adae", "#8f9597")
    for k in range(10):                                               # the fence along the pavement
        t = -1.3 + 1.05 * k
        b += [slab(t, t + 1.02, -2.72, -2.68, .25, 1.75 + .12 * (k % 3), rust[k % 3] if k in (2, 3, 6, 8, 9) else tin[k % 3])] + [slab(t + .2 * i, t + .2 * i + .02, -2.735, -2.72, .25, 1.7, "#6f6a66") for i in range(5)]
    b += [slab(t, t + .32, -2.85, -2.5, -.2, 1.75, "#cbbfa8", pattern="brick") for t in (-1.65, 1.8, 4.95, 9.25, 13.2)] + [slab(-1.6, 13.4, -2.78, -2.62, -.2, .25, "#a8a297")]
    return b + [slab(9.62 + .2 * k, 9.75 + .2 * k, -2.71, -2.67, .3, 1.55, "#8a7a68") for k in range(18)]


@patch("247010344", "ulica Nowomiejska", "2024-09", "the south-eastern end: two narrow windows one above the other in a wall painted in two shades of beige with broad crooked strips")
def nowomiejska3a(p):
    wall, sand, pale = ((0, 12.1), (0, 0)), "#cfa989", "#dfd2ae"
    b = [face(wall, [(.3, .8), (11.2, .8), (9.7, 5.4), (11.2, 9.2), (3.2, 10.1), (.3, 9.3)], sand, out=.03), face(wall, [(2.5, 6.6), (7.9, 6.9), (8.4, 9.0), (3.0, 9.1)], pale, out=.045),
         face(wall, [(2.6, 2.6), (8.9, 2.9), (7.6, 5.5), (2.4, 5.8)], pale, out=.045), face(wall, [(3.1, 6.9), (7.5, 7.2), (7.9, 8.7), (3.5, 8.8)], sand, out=.06), face(wall, [(3.1, 3.0), (8.2, 3.3), (7.2, 5.2), (2.9, 5.4)], sand, out=.06)]
    return b + window(wall, 5.5, .95, 7.2, 8.6, out=.08) + window(wall, 5.5, .95, 4.1, 5.5, out=.08)


@patch("247029908", "ulica Nowomiejska", "2024-08", "the wall on the pavement and the gable to the yard: brown boards darkened by weather, one boarded window, a glazed door in the gable, rust and grey paint on the sheet roof")
def shed_on_nowomiejska(p):
    old = {"#b8693a": "#84553b", "#9a4a2c": "#a5603f", "#a5705c": "#a58e84"}
    p["colors"] = {k: old.get(v, v) for k, v in p["colors"].items()}
    for part in p["bodies"] + p["roofs"] + p["blocks"]:
        for key in ("color", "top", "gable"):
            if part.get(key) in old:
                part[key] = old[part[key]]
    p["blocks"] = [b for b in p["blocks"] if not b["rect_m"][0] >= 8.6]
    gable = ((8.7, 0), (8.7, 4.8))
    b = leaf(gable, 2.4, 1.0, 1.95, "#4a3a34", base=.15, frame="#5a4238", glass=GLASS) + [on(gable, 0, 4.8, 2.55, 2.68, "#6a4632", out=.05)]
    slope = 1.6 / 2.4
    return b + [wedge(t, t + w, d, d + long, 2.7, 2.7 + slope * d + .06, 2.7 + slope * (d + long) + .06, c) for t, w, d, long, c in ((.6, .7, .2, 1.5, "#94604c"), (2.1, .6, .9, 1.4, "#9c6d5a"), (3.6, .8, .1, 1.2, "#94604c"), (5.2, .7, .7, 1.6, "#8c5a46"), (6.9, .6, .3, 1.7, "#9c6d5a"))]


@patch("245150838", "ulica 3 Maja", "2024-09", "the north-western gable: a plain gable roof, a white wall above an olive band and one window in the peak")
def maja40(p):
    p["roof"]["parts"] = [dict(q, kind="gable", ridge="parallel") for q in p["roof"]["parts"]]
    facades = p["facades"]
    facades["right"] = dict(facades.get("right") or {}, openings=[], color="#dadad2", plain=True)
    wall = ((12.06, 0), (12.06, 11.55))
    return coat(wall, 11.55, 6.5, 9.5, "#dadad2", low=2.95, out=.05) + [on(wall, 0, 11.55, .3, 2.95, "#a3a377", out=.05)] + window(wall, 6.2, .95, 6.7, 8.1, out=.09)


@patch("250115289", "ulica Zygmuntowska", "2024-08", "the north-western side: a low gable to the garden with three little windows under it and one window on each floor near the back; the walls in grey roughcast")
def zygmuntowska46(p):
    grey = "#b1a898"
    p["colors"] |= dict(wall=grey, side=grey, gable=grey)
    p["roof"]["parts"] = [dict(kind="gable", ridge="parallel", ridge_m=8.6, eave_m=7.35, rect_m=[0, 7.7, 0, 8.86], color="#6b5a50")]
    p.update(eave_m=7.35, annexes=[dict(rect_m=[-1, 9, 8.87, 12], height_m=3.2, color=grey)])
    p["facades"] = dict(p["facades"], left=dict(plain=True, openings=[]))
    wall = ((.04, 8.85), (.04, 0))
    return [w for c, wide, y0, y1, n in ((2.2, 1.2, 1.6, 3.05, 2), (2.2, 1.2, 4.5, 5.9, 2), (4.3, .85, 6.95, 7.7, 2), (2.2, .55, 6.9, 7.4, 1), (6.5, .4, 6.95, 7.35, 1)) for w in window(wall, c, wide, y0, y1, lights=n, sill=None if wide < 1 else "#9a9488", out=.06)]


@patch("245893993", "ulica Hoża", "2012-07", "the south-western gable: a window on the ground floor and a narrow one in the peak, both in white frames, upright boards above the eave and a brown-red sheet roof; this street was photographed only in July 2012")
def hoza29(p):
    old, red = p["colors"]["roof"], "#7a4a44"
    p["colors"]["roof"] = red
    for part in p["roofs"] + p["blocks"]:
        for key in ("color", "top"):
            if part.get(key) == old:
                part[key] = red
    wall, board = ((0, 7.7), (0, 0)), p["colors"]["wall"]
    b = [face(wall, [(.1, 3.55), (7.6, 3.55), (3.85, 6.8)], board, out=.03, pattern="timber_upright"), on(wall, 0, 7.7, 3.4, 3.55, "#6a4a2c", out=.06), on(wall, 0, 7.7, -.1, .95, "#6f5a48", out=.04, pattern="timber_upright")]
    return b + window(wall, 5.75, 1.05, 1.45, 3.0, around="#e9e6de", out=.06, sill=None) + window(wall, 3.75, .5, 4.1, 5.35, lights=1, around="#e9e6de", out=.07, sill=None)


@patch("247017182", "ulica Nowomiejska", "2024-08", "the street front beside the glazed porch: a window in a red-brown frame with flowers")
def nowomiejska66(p):
    front, red = ((0, 0), (10.3, 0)), "#5a2a24"
    for q in p["blocks"]:                                             # the white frames of the porch lay in the plane of its wall
        if q["rect_m"][2] in (-1.56, -1.585):
            q["rect_m"] = [*q["rect_m"][:2], round(q["rect_m"][2] - .035, 3), q["rect_m"][3]]
    b = window(front, 9.1, 1.05, 1.0, 2.35, red, 1, around="#5a2a24", out=.07, sill=red)
    return b + [slab(8.65 + .22 * k, 8.9 + .22 * k, -.3, -.08, 1.0, 1.25, c, shape="bush") for k, c in enumerate(("#6a8a4c", "#b85a4a", "#6a8a4c", "#c9705a"))]


@patch("245475774", "ulica Mostowa", "2024-08", "the north-eastern gable: two little windows under the roof, the rest of the wall blank")
def mostowa28(p):
    return window(((0, 10.4), (0, 0)), 2.7, .6, 6.9, 7.6, "#b59a70", 1, out=.06, sill=None)


@patch("247013784", "ulica Nowomiejska", "2019-06", "the south-eastern gable: blank smooth grey plaster with a pair of windows and a small one under the roof")
def nowomiejska24(p):
    wall = ((11.5, 0), (11.5, 10.3))
    return window(wall, 6.2, .75, 7.5, 8.7, lights=1, out=.05) + window(wall, 7.1, .75, 7.5, 8.7, lights=1, out=.05) + window(wall, 3.4, .6, 7.6, 8.2, lights=1, out=.05, sill=None)


@patch("247013812", "ulica Nowomiejska", "2019-06", "the south-eastern end, looked at: really blank, in dark grey-brown roughcast like the front of that part")
def nowomiejska9(p):
    return [on(((0, 9.7), (0, 0)), 0, 9.7, .5, 6.72, "#877c71", out=.03)]


@patch("245162696", "ulica 3 Maja", "2024-09", "the north-western gable, looked at: really blank, laid in plain orange-red brick without the pale courses of the front")
def maja20(p):
    return coat(((6.33, 0), (6.33, 13.3)), 13.3, 7.3, 10.85, "#bd7252", low=.5, out=.1, pattern="brick")


@patch("244877272", "ulica Kościelna", "2024-09", "both gables, looked at: really blank, the north-eastern in smooth grey plaster, the south-western, seen between the trees, in white, without the four windows drawn there before; no lean-to stands against the house")
def koscielna12(p):
    without(p, lambda q: q["rect_m"][1] < .2 and q["rect_m"][0] > -.3 and q["rect_m"][3] - q["rect_m"][2] < 2.2)
    p["blocks"] = [b for b in p["blocks"] if b["rect_m"][0] < 13.9]   # a lean-to that does not stand there
    return coat(((14.0, 0), (14.0, 14.0)), 14.0, 8.4, 13.2, "#b3b1ac", out=.05) + coat(((0, 14.0), (0, 0)), 14.0, 8.4, 13.2, "#e3e1db", out=.05)


@patch("245864589", "ulica Wojska Polskiego", "2024-09", "the north-eastern side, looked at: really blank, in pale blue plaster with white stones at the corner")
def villa34(p):
    p["colors"] |= {k: "#bccbde" for k in ("wall", "side", "gable")}
    wall = ((10.7, 1.8), (10.7, 11.3))
    return [on(wall, 0, .55 if k % 2 else .4, .8 + .42 * k, 1.16 + .42 * k, "#eef0f2", out=.05) for k in range(10)]


@patch("217424509", "ulica 3 Maja", "2024-09", "the end wall to 3 Maja: a tall house painted in two shades of peach on pale green, with the number and the name of the estate high up in it")
def block26(p):
    wall, tint = ((0, 11.5), (0, 0)), "#e2c3a0"
    p["blocks"] = [b for b in p["blocks"] if b["color"] != "#dba28c" or b["rect_m"][1] > .1]
    for q in p["lettering"]:
        if q["side"] == "left":
            q.update(base_m=9.9 if q["text"].isdigit() else 8.75, height_m=1.25 if q["text"].isdigit() else .55)
    return [face(wall, [(.6, 1.45), (10.9, 1.45), (10.9, 11.6), (5.75, 15.7), (.6, 11.6)], tint, out=.03), face(wall, [(2.6, 1.45), (8.9, 1.45), (8.9, 10.9), (5.75, 13.2), (2.6, 10.9)], "#dba98e", out=.045)]


@patch("245166447", "ulica Mostowa", "2024-09", "the passage at the left end: a plain rectangular opening, not an arch; the north-eastern end wall is really blank")
def mostowa8(p):
    p["front"] = {k: v for k, v in p["front"].items() if k != "gate"}
    front = ((0, 0), (18.1, 0))
    return [on(front, .55, 4.15, 0, 3.45, "#26282a", out=.03), on(front, .45, .6, 0, 3.55, "#8f9190", out=.06), on(front, 4.1, 4.25, 0, 3.55, "#8f9190", out=.06), on(front, .45, 4.25, 3.4, 3.6, "#8f9190", out=.06)]


blank("245877674", "ulica 3 Maja", "2024-09", "the north-western side, looked at: really blank, old brown plaster")
blank("245877215", "ulica 3 Maja", "2024-09", "the south-eastern gable, looked at: yellow brick, blank but for the windows under the roof; the great picture hung on it is left out")
blank("245162693", "ulica 3 Maja", "2024-09", "the north-western gable, looked at: really blank, in pale yellow plaster")
blank("245470007", "ulica Mostowa", "2024-09", "the north-eastern gable, looked at: blank but for one narrow window under the roof, as drawn")
blank("247011737", "ulica Nowomiejska", "2024-09", "the south-eastern gable, looked at: really blank, smooth pale grey plaster")
blank("247017178", "ulica Nowomiejska", "2024-08", "the north-western side, looked at: really blank, olive roughcast over a dark brown foot")
blank("247017965", "ulica Nowomiejska", "2024-08", "the gable to Dąbrowskiego, looked at: blank but for one small vent high up")
blank("247161240", "ulica Nowomiejska", "2024-08", "the long wall behind the fence, looked at: really blank, white siding")
blank("250105485", "ulica Zygmuntowska", "2024-08", "the north-western side, looked at: really blank, grey roughcast in a darker frame")
blank("250105381", "ulica Zygmuntowska", "2024-08", "the north-western side, looked at: no windows seen above the garden trees")
blank("250115308", "ulica Zygmuntowska", "2024-08", "the north-western gable, looked at: really blank, white plaster")
blank("250105385", "ulica Zygmuntowska", "2024-08", "the north-western gable, looked at: blank but for two small vents, as drawn")
blank("245843254", "ulica Wojska Polskiego", "2024-09", "the narrow end towards Wojska Polskiego, looked at past no. 53: really blank, in dark grey plaster")


# ---- the shops of the cooperative and the cinema: their side walls. The lit signs are left exactly as they were drawn.

def without(p, test):
    """Take away the blocks for which test(block) holds."""
    p["blocks"] = [q for q in p["blocks"] if not test(q)]


def joints(line, uprights, levels, s0, s1, y0, y1, color, out=.02):
    """The dark joints of a wall of panels."""
    return [on(line, s - .012, s + .012, y0, y1, color, out=out) for s in uprights] + [on(line, s0, s1, y - .012, y + .012, color, out=out) for y in levels]


@patch("247010342", "ulica Targowa", "2024-09", "the north-western end and the corner: the hall runs on to Targowa in one line, where the map cuts a corner out of it (the height model shows a full rectangle): light grey panels over a dark foot, "
       "a dark band with three small level windows, the red band above them stepping up towards the corner, a tall window at the corner of the front. The golden letters and the mark that hang on this end as well are not drawn, "
       "and neither is a line of light under the new piece of the band; the portal and the sign of Delikatesy Mięsne really stand about 5 m nearer the corner than here")
def spolem_end(p):
    light, white, dark, red, joint, seam = "#b3b8bd", "#dfe5e9", "#575a5b", "#c4202b", "#3b3d3e", "#7d141c"
    p["bodies"] = [b for b in p["bodies"] if b["rect_m"][0] > 1]
    p["outline_m"] = [[0, 38.4, 1.3, 11.4]]
    end, front = ((0, 11.4), (0, 1.3)), ((0, 1.3), (5.3, 1.3))
    b = [slab(0, 5.3, 1.3, 11.4, -.4, 4.77, light, top="#8c8e90")]
    b += [on(end, 0, 10.1, -.3, .55, dark, out=.05), on(end, 0, 10.1, 2.05, 2.68, dark, out=.03), on(end, 0, 10.1, 2.68, 3.8, white, out=.025)]
    b += joints(end, (2.0, 4.05, 6.1, 8.0), (1.3,), 0, 10.1, .55, 3.7, joint, out=.04)
    for s in (3.75, 5.05, 6.4):
        b += glazed(end, s, s + .95, 2.08, 2.65, "#dfe5e9", GLASS, 1, out=.06)
    b += [on(end, -.05, 6.1, 3.6, 4.79, red, out=.3, near=-.02), on(end, 6.1, 10.45, 3.78, 5.15, red, out=.34, near=-.02)] + [on(end, s - .012, s + .012, 3.8, y, seam, out=.355, near=.3) for s, y in ((1.6, 4.79), (3.2, 4.79), (4.7, 4.79), (7.7, 5.15), (9.2, 5.15))]
    b += [on(front, 0, 5.3, -.3, .1, dark, out=.055), on(front, 0, 5.3, 2.43, 2.88, dark, out=.05), on(front, 0, 5.3, 2.88, 3.8, white, out=.05), on(front, 3.4, 5.3, .1, 2.43, dark, out=.04)]
    b += [on(front, -.3, 4.95, 3.78, 5.15, red, out=.35), slab(-.3, 4.95, 1.3, 3.2, 4.77, 5.15, red, top="#8c8e90")] + joints(front, (1.4, 3.4), (1.27,), 0, 5.3, .1, 3.7, joint, out=.065)
    b += [on(front, 1.4, 3.3, .5, 2.43, dark, out=.055)] + glazed(front, 1.5, 3.2, .55, 2.4, "#a9b0b6", GLASS, 2, out=.08) + [on(front, 1.45, 3.25, y, y + .03, "#a9b0b6", out=.16, near=.13) for y in (.75, 1.0)]
    return b


@patch("245150840", "ulica Hoża", "2024-09", "the long side: four picture frames of brown wood on the pale panels, one of them over the canopy; what hangs in them is left as plain colour. The rear third is as it was drawn: two doors of the club and one small window, otherwise blank")
def iskra_side(p):
    side, wood = ((20.7, 0), (20.7, 37.5)), "#7a4a38"
    b = []
    for a, z, fields in ((.45, 2.15, ("#a33a35",)), (7.15, 9.95, ("#d9e0c4", "#c98a4a")), (14.75, 17.9, ("#5a6570", "#b03a34")), (22.6, 25.7, ("#dfe2e2",))):
        b += [on(side, a, z, 3.2, 4.9, wood, out=.12, near=0)]
        wide = (z - a - .24) / len(fields)
        b += [on(side, a + .12 + wide * k, a + .12 + wide * (k + 1), 3.32, 4.78, c, out=.135, near=.05) for k, c in enumerate(fields)]
    return b


@patch("244949309", "ulica 3 Maja", "2024-09", "both sides: the roof falls from 6.7 m at the canopy to 4.6 m at the rear, as the height model shows too; along the drive on the left grey panels with dark joints, a darker field with four small windows, "
       "an air conditioner, a chimney and a low concrete step; on the right the same panels, whose windows further back are half hidden by rowans and are estimates")
def ptys_sides(p):
    panel, pale, joint = "#a3a9ad", "#b4babe", "#6d7479"
    p["bodies"] = [dict(q, height_m=4.55) for q in p["bodies"]]
    p["stacks"] = [q for q in p["stacks"] if q["side"] == "front"]
    top = lambda d: 6.7 - (d - 3.2) * 2.05 / 21.3  # noqa: E731
    b = [slab(0, 14.0, .46, 3.3, 4.5, 5.21, panel), wedge(0, 14.0, 3.2, 24.5, 4.5, top(3.2), top(24.5), panel, top="#6a6f74"), wedge(-.12, 14.12, 3.2, 24.62, 4.52, top(3.2) + .1, top(24.5) + .1, "#3a3d40", top="#6a6f74")]
    b[-1] = dict(b[-1], ends_m=[[-.12, 14.12, top(3.2) - .06, top(3.2) + .12], [-.12, 14.12, top(24.5) - .06, top(24.5) + .12]], from_m=round(top(24.5) - .06, 3), to_m=round(top(3.2) + .12, 3))
    left, right = ((0, 24.5), (0, .4)), ((14.0, .4), (14.0, 24.5))
    for line, flip in ((left, False), (right, True)):
        at = (lambda s: 24.1 - s) if flip else (lambda s: s)
        rise = lambda s: top(24.5 - s) - .1  # noqa: E731
        q = [(at(0), 3.45), (at(21.3), 5.35), (at(21.3), rise(21.3)), (at(0), rise(0))]
        b.append(face(line, q if not flip else [q[1], q[0], q[3], q[2]], pale, out=.12, near=-.02))
        cuts = [2.0 + 2.05 * k for k in range(11)]
        b += [on(line, at(s) - .012, at(s) + .012, .25, 3.45 + 1.9 * s / 21.3, joint, out=.015) for s in cuts] + [on(line, 0, 24.1, y - .012, y + .012, joint, out=.015) for y in (1.35, 2.5)]
        b += [on(line, at(s + 1) - .012, at(s + 1) + .012, 3.5 + 1.9 * (s + 1) / 21.3, rise(s + 1), joint, out=.135, near=.1) for s in cuts if s < 20] + [on(line, 0, 24.1, -.3, .25, "#5a5d60", out=.03)]
        low, high = sorted((at(14.5), at(20.2)))
        b.append(on(line, low, high, 1.75, 3.8, "#878580", out=.03))
        for k in range(4):
            c = low + .95 + k * 1.27
            b += glazed(line, c - .38, c + .38, 2.25, 3.35, "#eceeee", GLASS, 1, out=.06) + [on(line, c - .43, c + .43, 2.18, 2.25, "#c5c9cb", out=.12)]
    b += [on(left, 7.1, 8.1, 2.95, 3.75, "#e8e8e4", out=.4), on(left, 7.3, 7.9, 3.05, 3.65, "#8f9496", out=.415, near=.38), on(left, 10.6, 11.2, 3.85, 4.55, "#c5c9cb", out=.35), on(left, 9.6, 17.0, -.3, .12, "#a39f97", out=1.0), on(left, 5.6, 6.7, -.3, 1.5, "#cfcfca", out=.5)]
    b += [slab(1.7, 2.9, 3.6, 4.5, 6.0, 7.75, "#6e6a66"), slab(1.65, 2.95, 3.55, 4.55, 7.75, 7.87, "#4d4b49")]
    return b


@patch("439594876", "ulica Waryńskiego", "2024-09", "the side to the yard: grey panels, under a pale leaning fascia a dark strip with four low windows; further back the shop steps down under a roof falling away from the street, as the height model shows; a van hid the doors there. "
       "The left side: plain panels at the front, the rest behind greenery")
def bystry_side(p):
    panel, dark, pale, joint = "#a3a19d", "#5f5e5c", "#b1afac", "#7d7a77"
    without(p, lambda q: q["rect_m"][3] > 31 and q["from_m"] > 4)
    main = p["bodies"][0]
    p["bodies"] = [dict(main, rect_m=[0, 16.2, 0, 21.5], height_m=4.1), dict(main, rect_m=[0, 16.2, 21.5, 31.6], height_m=2.95), *p["bodies"][1:]]
    b = [slab(-.1, 16.3, .3, 21.6, 4.1, 4.28, "#77746f"), wedge(0, 16.2, 21.5, 31.6, 2.9, 4.35, 3.1, panel, axis="t", top="#77746f")]
    side, left = ((16.2, .1), (16.2, 31.6)), ((0, 21.5), (0, .1))
    b += [on(side, .3, 14.6, 2.14, 2.92, dark, out=.03), on(side, .3, 12.9, 2.92, 4.45, pale, out=.3, near=0), on(side, 12.9, 21.4, 2.92, 4.2, pale, out=.22, near=0), on(side, 21.5, 31.4, 2.35, 3.2, pale, out=.12, near=0)]
    for a, z in ((2.2, 3.8), (4.6, 6.0), (8.3, 9.6), (10.6, 12.2), (26.0, 26.7), (28.0, 28.7)):
        y = 2.2 if a < 20 else 1.6
        b += glazed(side, a, z, y, y + .66, "#d9d8d4", GLASS, 1, out=.05) + [on(side, a - .04, z + .04, y - .07, y, "#c9c7c2", out=.11)]
    b += joints(side, [2.0 + 2.05 * k for k in range(9)], (1.1,), .1, 21.4, 0, 2.14, joint) + [on(side, 1.9 * k, 1.9 * k + .02, 2.95, 4.42, joint, out=.315, near=.28) for k in range(1, 7)]
    b += joints(left, [1.5 + 2.05 * k for k in range(10)], (1.1, 2.2), 0, 21.4, 0, 2.9, joint) + [on(left, 0, 21.2, 2.92, 4.3, pale, out=.1, near=0), pipe(left, 21.2, 0, 2.9, "#c9c7c2", out=.2)]
    b += [slab(12.3, 13.5, 7.0, 8.3, 4.28, 5.35, "#d9d8d4"), slab(12.6, 14.0, 11.6, 12.4, 4.28, 4.9, "#6d6a67")]
    for k in range(3):                                                # hoops for bicycles by the wall
        b += [slab(16.9, 16.94, 4.0 + 1.1 * k, 4.04 + 1.1 * k, 0, .8, "#c5c7c6"), slab(17.7, 17.74, 4.0 + 1.1 * k, 4.04 + 1.1 * k, 0, .8, "#c5c7c6"), slab(16.9, 17.74, 4.0 + 1.1 * k, 4.04 + 1.1 * k, .78, .82, "#c5c7c6")]
    return b


# ---- the next ring, up to about 800 m, and the streets beyond the centre

@patch("245882912", "ulica Młyńska", "2024-09", "the south-eastern gable: raw grey-brown plaster unlike the yellow front, with one window high under the ridge")
def mlynska5a(p):
    wall = ((11.2, 2.8), (11.2, 11.2))
    return coat(wall, 8.4, 7.68, 10.3, "#a99d8d", low=.9, out=.04) + [on(((11.2, 11.2), (11.2, 15.6)), 0, 4.4, .5, 5.75, "#a99d8d", out=.04)] + window(wall, 4.2, 1.0, 8.05, 9.2, out=.08) + [pipe(wall, .15, .2, 7.6, "#6d6f70")]


@patch("245946816", "ulica Rybacka", "2024-09", "the gable on the pavement is not blank: a white window right of the middle and a slit under the ridge, all in level white boards")
def rybacka8a(p):
    p["walls"] = "timber"
    p["colors"] |= dict(wall="#e2e3e1", side="#e2e3e1", gable="#e2e3e1")
    p["facades"] = {k: dict(v, color="#e2e3e1") if "color" in v else v for k, v in p["facades"].items()}
    front = ((0, 0), (6.99, 0))
    return window(front, 4.55, .85, .95, 2.2, sill="#d5d5d1", out=.07) + window(front, 3.5, .42, 3.35, 4.2, lights=1, sill=None, out=.07)


@patch("250102562", "ulica Żabia", "2024-09", "the side to the yard, seen past the garden: a window and a loggia with a balcony on each of three floors over an open ground floor, under an arched brow; the end of the balconies is hidden by thujas, their length is an estimate")
def jonkajtysa10(p):
    wall, plaster, rail, void = ((0, 11.9), (0, 0)), "#cfccc3", "#2f3234", "#5a5752"
    facades = dict(p["facades"])
    facades["left"] = dict(plain=True, openings=[])
    p["facades"] = facades
    arch = [(11.9 - 11.9 * k / 12, 12.6 + 1.75 * (1 - ((6 - k) / 6) ** 2)) for k in range(13)]
    b = [face(wall, [(0, .9), (11.9, .9), *arch], plaster, out=.05, near=-.3)]
    b += [face(wall, [(a, y1 - .02), (z, y0 - .02), (z, y0 + .17), (a, y1 + .17)], "#3f4448", out=.45, near=-.3) for (z, y0), (a, y1) in zip(arch, arch[1:])]
    b += [on(wall, 2.4, 9.3, 0, 2.75, void, out=.07)] + [on(wall, a, a + .45, 0, 2.75, plaster, out=.1) for a in (2.4, 5.6, 8.85)] + [on(wall, 0, 11.9, y, y + .06, "#b9b6ad", out=.065) for y in (2.9,)]
    for y in (3.05, 5.95, 8.85):
        b += window(wall, 1.25, 1.25, y + .95, y + 2.4, around="#e6e4de", out=.1)
        b += [on(wall, 2.5, 9.2, y, y + 2.55, "#a8a59d", out=.06), on(wall, 2.45, 9.25, y - .16, y, "#bdbab2", out=1.0)]
        b += glazed(wall, 4.2, 6.2, y + .05, y + 2.3, WHITE, GLASS, 3, out=.09) + window(wall, 8.0, 1.1, y + .95, y + 2.3, sill=None, out=.09)
        b += [on(wall, 2.5, 9.2, y + h, y + h + .05, rail, out=1.0, near=.95) for h in (.12, 1.05)] + [on(wall, 2.5 + .26 * k, 2.54 + .26 * k, y + .12, y + 1.05, rail, out=.99, near=.96) for k in range(26)]
    return b + [slab(-3.6, -2.4, 3.0 + 1.5 * k, 4.2 + 1.5 * k, 0, 2.4, "#55703a", shape="cone") for k in range(3)] + [pipe(wall, .1, .2, 12.4, "#3f4448", out=.17)]


@patch("439567133", "ulica Żytnia", "2013-05", "the southern gable: two windows one above the other in its rear half, one more below near the front, a window in the attic and two vents, a white dish, all in level cream boards")
def zytnia3(p):
    wall = ((0, 13.46), (0, 1.7))
    p["blank"] = ["left", "right"]
    b = window(wall, 4.8, 1.3, 4.45, 5.95) + window(wall, 4.8, 1.3, 1.6, 2.95) + window(wall, 10.5, 1.35, 1.5, 2.95) + window(wall, 6.6, 1.15, 7.25, 8.6, "#7a5a44")
    return b + [on(wall, s - .22, s + .22, 7.45, 8.0, "#d3cdba", out=.05) for s in (4.0, 9.3)] + [on(wall, 11.0, 11.7, 4.3, 5.0, "#e6e6e2", out=.4, near=.3)]


@patch("244878772", "ulica Skorupki", "2024-09", "the south-western gable, looked at: blank but for one small vent, in old raw brown plaster while the front is grey-white")
def skorupki31(p):
    wall = ((0, 12.3), (0, 1.7))
    return [face(wall, [(0, .3), (10.6, .3), (10.6, 8.02), (5.3, 9.1), (0, 7.78)], "#9d8676", out=.16, near=-.05), on(wall, 5.3, 5.6, 7.75, 8.2, "#d9d5cc", out=.18), on(wall, 0, 9.4, .2, .62, "#c9c0b4", out=.175), pipe(wall, 10.45, .1, 8.0, "#2c2f32", out=.27)]


@patch("377719021", "ulica Młodości", "2024-09", "the south-eastern side above the green wall: four brown windows in two pairs in its rear half, each with a slatted shutter over the right half; the front part stands behind tall thujas")
def mlodosci22(p):
    wall, brown = ((8.7, 0), (8.7, 12.0)), "#5a4236"
    b = []
    for s in (6.4, 9.2):
        for y in (1.95, 4.9):
            b += window(wall, s, 1.45, y, y + 1.4, brown, sill="#8d857c", out=.05) + [on(wall, s + .05, s + .68, y + .06 + .13 * k, y + .15 + .13 * k, "#4a362c", out=.11, near=.06) for k in range(10)]
    b += [slab(10.4, 10.8, 1.0, 11.6, 0, 1.75, "#55703a"), slab(10.9, 11.0, 1.0, 11.6, 0, 1.45, "#7a3f30")]
    return b + [slab(10.6, 12.4, 1.2 * k - .6, 1.2 * k + 1.1, .5, h, "#5d7340", shape="cone") for k, h in ((0, 6.0), (1, 7.2), (2, 5.6))]


@patch("244850499", "ulica Nadrzeczna", "2024-08", "the north-western end: the corner cased in stone-coloured brick up to the eave with a tall narrow window on each side of it, one small window in the white upper wall, a long tiled lean-to on struts, clipped thujas and a black fence with gilt spikes; a skylight in the roof is left out")
def zajazd_end(p):
    brick, black, tile = "#b39a80", "#26282a", "#a1463f"
    side, front = ((29.4, 0), (29.4, 12.68)), ((0, 0), (29.4, 0))
    p["facades"] = dict(p.get("facades") or {}, right=dict(plain=True, openings=[]))
    b = [on(front, 26.9, 29.45, .1, 6.5, brick, out=.09, pattern="brick"), on(side, -.09, .42, .1, 6.5, brick, out=.09, pattern="brick")]
    b += glazed(front, 28.0, 28.75, 2.8, 6.3, black, GLASS, 1, out=.12) + glazed(side, .5, 1.3, 2.8, 6.3, black, GLASS, 1, out=.08) + [on(side, .42, 1.4, 2.66, 2.78, "#4a3a34", out=.16)]
    b += window(side, 7.05, 1.2, 4.6, 5.55, "#5a4a40", lights=1, sill="#6a4a40") + [pipe(side, s, .1, 6.4, "#4a3430", out=.2) for s in (1.75, 12.3)]
    b += [slab(29.42, 31.1, 1.6, 12.3, 2.55, 3.35, tile, shape="loft", axis="t", ends_m=[[1.6, 12.3, 3.2, 3.32], [1.6, 12.3, 2.55, 2.67]])] + [slab(29.42 + .28 * k, 29.5 + .28 * k, 1.6, 12.3, 3.17 - .11 * k, 3.36 - .11 * k, "#8d3a34") for k in range(6)]
    b += [slab(30.85, 30.97, d, d + .12, 0, 2.6, "#5a4438") for d in (1.8, 5.2, 8.7, 12.1)] + [on(side, 4.4, 5.4, .1, 2.2, "#4a3a34", out=.05), on(side, 9.6, 10.6, .1, 2.2, "#4a3a34", out=.05)]
    for k in range(5):
        b.append(slab(31.6, 32.7, 6.6 + 1.15 * k, 7.7 + 1.15 * k, 0, 2.3, "#4c6a38", shape="cone"))
    b += [slab(31.4, 31.46, .2, 6.2, .1, 1.75, black)] + [slab(31.4, 31.46, .3 + .3 * k, .36 + .3 * k, 1.75, 1.95, "#b39a4a") for k in range(20)]
    return b


@patch("250091712", "ulica Kościuszki", "2024-08", "the north-western gable: red brick below and pale silicate brick above, as on the front, two white windows on the upper floor, a bricked-up opening below plastered over, a small vent under the ridge; the roof ends over this wall and a lower one covers the bay behind, which is an estimate")
def kosciuszki28a(p):
    wall, red, pale = ((11.07, 1.75), (11.07, 10.7)), "#b8705a", "#cfc4b0"
    p["roof"] = dict(p["roof"], parts=[dict(kind="gable", ridge="parallel", ridge_m=8.7, rect_m=[0, 11.09, 1.75, 10.7], overhang_m=.4), dict(kind="gable", ridge="perpendicular", ridge_m=7.2, rect_m=[3.46, 7.47, 9.6, 12.48], overhang_m=.2)])
    p["facades"] = dict(p["facades"], right=dict(plain=True, openings=[], color=pale))
    b = [on(wall, 0, 8.95, .1, 3.15, red, out=.04, pattern="brick"), on(wall, 0, 8.95, 3.15, 5.75, pale, out=.04, pattern="brick"), face(wall, [(.1, 5.75), (8.85, 5.75), (4.47, 8.45)], pale, out=.04, pattern="brick")]
    b += window(wall, 2.4, 1.2, 4.1, 5.5, sill=None, out=.08) + window(wall, 5.85, 1.3, 4.1, 5.5, sill=None, out=.08) + [on(wall, s - .75, s + .75, 5.52, 5.68, red, out=.06, pattern="brick") for s in (2.4, 5.85)]
    return b + [on(wall, 6.0, 7.45, .9, 2.9, "#cdc6b8", out=.055), on(wall, 4.22, 4.72, 7.0, 7.5, "#4a4038", out=.055), pipe(wall, .1, .2, 5.7, "#6a4a3e")]


@patch("245848016", "ulica Wilcza", "2024-09", "the south-western gable, looked at: really blank, in weathered grey-brown plaster and not in the pink of the stairs")
def wilcza2(p):
    return coat(((0, 9.0), (0, 0)), 9.0, 11.15, 14.75, "#94897a", low=.4, out=.06)


@patch("245946815", "ulica Rybacka", "2024-09", "the wall towards no. 6: a fire wall in yellow plaster, blank, rising with the front slope and falling behind the ridge in a hollow curve, for the rear part stands higher than the front one, as the height model shows")
def rybacka4(p):
    wall, plaster = ((11.33, 1.79), (11.33, 10.48)), "#dfc48f"
    p["roof"] = dict(p["roof"], parts=[dict(q, verge_m=[.4, 0]) for q in p["roof"]["parts"]])
    b = [wedge(.1, 11.2, 5.75, 10.4, 3.3, 7.2, 5.75, plaster, top="#3f464a")]
    b += [face(wall, line, plaster, out=.06, near=-.25) for line in ([(0, -.2), (8.69, -.2), (8.69, 3.4), (0, 3.4)], [(0, 3.4), (3.6, 3.4), (3.6, 7.8), (0, 4.0)], [(3.6, 3.4), (8.69, 3.4), (8.69, 6.35), (6.4, 6.6), (5.2, 7.0), (4.3, 7.5), (3.6, 7.8)])]
    return b + [on(wall, 0, 5.4, 3.35, 3.5, "#cfb37e", out=.1), pipe(wall, .12, .2, 3.4, "#2f3436", out=.2)]


@patch("247016061", "ulica Nowomiejska", "2024-08", "the south-western side over the hedge: the lean-to of the entrance has a white window and a brown sloping roof")
def nowomiejska45(p):
    return window(((0, 10.4), (0, 5.3)), 2.3, 1.35, 2.6, 4.1) + [wedge(-.2, 1.5, 5.1, 10.55, 6.3, 6.42, 6.95, "#6a4a3c", axis="t")]


@patch("244878769", "ulica Skorupki", "2024-09", "the north-eastern side, looked at: really blank, but whitewashed while the front is beige")
def skorupki25(p):
    wall = ((7.5, 0), (7.5, 9.4))
    return [on(wall, 0, 9.4, .5, 7.35, "#efefec", out=.04, near=-.03), face(((7.68, 0), (7.68, 9.4)), [(0, 7.35), (9.4, 7.35), (4.9, 8.42), (0, 7.7)], "#efefec", out=.03, near=-.1)]


@patch("217424451", "ulica Portowa", "2024-09", "the end towards Portowa: old pink with a sage strip running up it, a small landing window on every floor in the strip")
def kasztanowa46b(p):
    wall = ((60.13, 0), (60.13, 11.79))
    b = [on(wall, 0, 11.79, 1.1, 15.85, "#bb8d86", out=.03), on(wall, 3.0, 6.3, 1.1, 15.85, "#a9ad9c", out=.045, near=0)]
    return b + [q for y in (3.2, 6.0, 8.8, 11.6, 14.4) for q in window(wall, 4.85, .85, y, y + .7, lights=1, sill=None, out=.08)]


@patch("222699682", "ulica Norwida", "2024-09", "the north-western end is not blank: a column of windows and beyond it a column of loggias with pale parapets, half hidden by a spruce; the address on this end could not be seen")
def norwida6(p):
    wall = ((51.36, 1.0), (51.36, 11.95))
    b = []
    for k in range(5):
        y = 1.0 + 2.85 * k
        b += window(wall, 3.3, 1.2, y + .95, y + 2.35, out=.06)
        b += [on(wall, 5.6, 10.7, y, y + 2.6, "#9ea4a7", out=.04)] + glazed(wall, 6.1, 8.3, y + .1, y + 2.3, WHITE, GLASS, 3, out=.07) + window(wall, 9.6, 1.1, y + .9, y + 2.3, sill=None, out=.07)
        b += [on(wall, 5.5, 10.8, y - .1, y + .08, "#c3c8ca", out=1.1), on(wall, 5.5, 10.8, y + .12, y + .95, "#bcc3c6", out=1.1, near=1.04), on(wall, 5.5, 10.8, y + 1.0, y + 1.05, "#4a4e50", out=1.1, near=1.05)]
        b += [on(wall, s, s + .08, y - .1, y + 2.75, "#c9ced0", out=1.05) for s in (5.45, 10.75)]
    return b


@patch("237779578", "ulica Osiedlowa", "2024-09", "the end wall, looked at: really blank, over a dark foot; its painted address is left out")
def chreptowicza23(p):
    return [on(((50.42, 0), (50.42, 10.07)), 0, 10.07, -.3, .6, "#4a4742", out=.03), on(((0, 10.07), (0, 0)), 0, 10.07, -.3, .6, "#4a4742", out=.03)]


@patch("247014223", "ulica Nowomiejska", "2024-08", "the north-western side, looked at: really blank, in upright pale green-grey cladding, without the window drawn there before")
def nowomiejska52a(p):
    without(p, lambda q: q["rect_m"][1] < .05 and q["rect_m"][2] > 8 and q["rect_m"][3] < 9.3)
    return [on(((0, 11.9), (0, 1.8)), 0, 10.1, 1.0, 7.9, "#b9bca6", out=.03, near=-.02, pattern="timber_upright")]


@patch("244949318", "ulica 3 Maja", "2024-09", "the south-eastern gable towards the bistro: two square windows on the upper floor, one below and a wide dark glazed front beside it, a white dish; the rear end is hidden behind the bistro")
def maja19(p):
    wall, dark = ((25.96, 0), (25.96, 13.57)), "#2e3133"
    p["facades"] = dict(p.get("facades") or {}, right=dict(plain=True, openings=[]))
    b = window(wall, 4.35, .95, 4.85, 6.1, dark, sill="#4a4d50", out=.05) + window(wall, 7.4, .95, 4.85, 6.1, dark, sill="#4a4d50", out=.05) + window(wall, 2.05, 1.05, 1.3, 2.95, dark, sill="#4a4d50", out=.05)
    return b + glazed(wall, 3.9, 6.6, .5, 2.95, dark, GLASS, 3, (2.1,), out=.05) + [on(wall, 2.35, 3.2, 5.2, 6.1, "#e9eaea", out=.45, near=.35), on(wall, 2.7, 2.8, 5.55, 5.65, "#6a6d70", out=.36)]


@patch("245151715", "ulica Hoża", "2024-09", "the south-western gable: white plaster beside the grey front, two narrow windows under the ridge, a latticed brown porch up a flight of steps; the height model shows the house 3.7 m nearer the street than the map does, with its ridge in the middle, so it was moved and roofed anew")
def hoza6(p):
    out = 3.7
    roofed = lambda q: q.get("shape") == "loft" and q["color"] in ("#6a4238", "#b5ada0") or q["rect_m"][:2] == [-.13, 14.43] or q["rect_m"][0] > 14.26 or q["rect_m"][:2] == [4.35, 5.25] or q["rect_m"][:2] == [4.29, 5.31]  # noqa: E731
    without(p, roofed)
    p["blocks"] = [dict(q, rect_m=[*q["rect_m"][:2], round(q["rect_m"][2] - out, 3), round(q["rect_m"][3] - out, 3)]) if q["rect_m"][3] < .5 else q for q in p["blocks"]]
    p["bodies"] = [dict(p["bodies"][0], rect_m=[0, 14.3, -out, 6.0], height_m=6.85)]
    p["outline_m"] = [[0, 14.3, -out, 6.0]]
    p["roofs"] = [dict(kind="gable", ridge="parallel", rect_m=[0, 14.3, -out, 6.0], eave_m=6.85, ridge_m=10.1, overhang_m=.35, color="#6a4238", gable="#b5ada0", verge_m=.12)]
    wall, white, brown = ((14.3, -out), (14.3, 6.0)), "#efeeea", "#7a4438"
    b = coat(wall, 9.7, 6.8, 9.98, white, low=.2, out=.04) + window(wall, 4.85, .5, 7.35, 8.65, lights=1, out=.08) + window(wall, 5.5, .45, 4.7, 6.1, lights=1, out=.08)
    b += [on(wall, 0, 9.7, -.3, .2, "#b9a89c", out=.06), pipe(((0, -out), (14.3, -out)), 14.1, .1, 6.8, "#7a3f33", out=.2), slab(4.35, 5.25, .9, 1.4, 9.4, 11.0, "#a5573f"), slab(4.29, 5.31, .84, 1.46, 11.0, 11.1, "#6f675f")]
    # The porch: a landing 1.2 m up, a lattice towards the garden, a flat brown roof, steps along the wall from the street.
    b += [slab(14.34, 15.9, 2.0, 4.4, -.3, 1.2, white), slab(14.3, 16.1, .9, 4.6, 3.3, 3.45, brown), on(wall, 5.8, 6.8, 1.2, 3.2, brown, out=.07)]
    b += [slab(15.8, 15.86, 2.0 + .24 * k, 2.06 + .24 * k, 1.2, 3.3, brown) for k in range(11)] + [slab(15.79, 15.85, 2.0, 4.4, 1.3 + .27 * k, 1.35 + .27 * k, brown) for k in range(8)]
    return b + [slab(14.34, 15.7, 2.0 - .3 * (k + 1), 2.0 - .3 * k, -.3, 1.0 - .2 * k, "#9a5a4c") for k in range(5)]


@patch("245946326", "ulica Kilińskiego", "2024-09", "the south-western gable, looked at: really blank, in cream plaster behind a row of eight thujas; the shuttered window in the other gable is there")
def kilinskiego27(p):
    return [slab(-1.6, -.7, 1.0 + .95 * k, 1.9 + .95 * k, 0, 2.2, "#4c6a38", shape="cone") for k in range(8)]


blank("217424479", "ulica Norwida", "2024-09", "the long rear wall, looked at: really blank, in grey concrete panels with dark joints")
blank("245946330", "ulica Kilińskiego", "2024-09", "the north-western gable, looked at: really blank, white plaster, a board hung on it left out")
blank("247013833", "ulica Chwalczewskiego", "2013-05", "the side with the stairs, looked at: the door under the corner balcony as drawn, no windows seen beside it")
blank("440236489", "ulica Żabia", "2024-09", "the south-eastern wall, looked at: really blank, smooth grey plaster over all four floors")
blank("440237363", "ulica Rajgrodzka", "2024-08", "the north-western side, looked at: grey siding with one small window under the eave, as drawn")
blank("244854905", "ulica Nadrzeczna", "2024-08", "the south-eastern side, looked at: blank but for one window on the lower floor, as drawn")
blank("244878765", "ulica Skorupki", "2024-09", "the eastern gable, looked at: really blank, pale plaster")
blank("247012521", "ulica Wierzbna", "2019-06", "the side with two pairs of windows, looked at: as drawn")
blank("247011862", "ulica Wierzbna", "2024-08", "the side with its three rows of windows, looked at: as drawn")
blank("439609757", "ulica Rajgrodzka", "2024-09", "the north-western gable, looked at: blank but for one small attic window, as drawn")
blank("244141263", "ulica Dąbrowskiego", "2024-08", "the gable to the street, looked at: really blank but for a narrow vent; bushes hide the long side")
blank("247014221", "ulica Nowomiejska", "2024-08", "the long wall, looked at: wholly under Virginia creeper, no opening seen")
blank("244854891", "ulica Nadrzeczna", "2024-08", "the street front, looked at again: the glazed porch and one window with a brown blind, as drawn")
blank("245946324", "ulica Kilińskiego", "2024-09", "the gable to Kilińskiego, looked at: two windows below and one above, as drawn")
blank("439564957", "ulica Żytnia", "2013-05", "the end wall, looked at from the lane: really blank, beige plaster")
blank("245892653", "ulica Łabędzia", "2024-09", "the north-eastern side stands behind a tree and could not be seen; it is left as it was")
blank("250102550", "ulica Jonkajtysa", "2024-09", "only the top of the gable shows between the spruces, blank; the rest of the wall could not be seen")
blank("247405249", "ulica Szpitalna", "2024-08", "looked for from Szpitalna: hidden behind spruces, so this side stays an estimate")
blank("440237341", "ulica Łabędzia", "2024-09", "looked for from Łabędzia: hidden behind trees, so this side stays an estimate")
blank("992806052", "ulica Portowa", "2024-09", "looked for from Portowa: hidden behind an orchard, so the walls stay estimates")


# ---- round forty: the walls that streets see over a wide angle and that still had no opening, ranked by a measurement of the built scene

def railing_of(line, s0, s1, y, reach, color="#2f3133", high=1.0, step=.14, slab_color="#b9b5ac", thick=.16):
    """A balcony on any wall: the slab, two rails and thin uprights along its edge and both ends."""
    (ax, ad), (bx, bd) = line
    n = ((bx - ax) ** 2 + (bd - ad) ** 2) ** .5
    ux, ud = (bx - ax) / n, (bd - ad) / n
    at = lambda s, o: (ax + ux * s + ud * o, ad + ud * s - ux * o)  # noqa: E731
    b = [on(line, s0, s1, y - thick, y, slab_color, out=reach, near=-.05)]
    r = reach - .06
    for a, z in ((at(s0 + .04, 0), at(s0 + .04, r)), (at(s0 + .04, r), at(s1 - .04, r)), (at(s1 - .04, r), at(s1 - .04, 0))):
        long = ((z[0] - a[0]) ** 2 + (z[1] - a[1]) ** 2) ** .5
        b += [on((a, z), 0, long, y + v, y + v + .05, color, out=.02, near=-.02) for v in (.08, high - .05)]
        k = max(1, round(long / step))
        b += [on((a, z), long * i / k - .012, long * i / k + .012, y, y + high - .05, color, out=.012, near=-.012) for i in range(k + 1)]
    return b


def boards(line, s0, s1, y0, y1, tone, lines, step=.3, out=.03):
    """Level siding: the sheet and the shadow line under every board."""
    n = int((y1 - y0) / step)
    return [on(line, s0, s1, y0, y1, tone, out=out)] + [on(line, s0, s1, y0 + step * k, y0 + step * k + .03, lines, out=out + .014, near=out - .02) for k in range(1, n + 1)]


def repaint(p, old, new):
    """One colour of the entry changed wherever it stands."""
    p["colors"] = {k: new if v == old else v for k, v in p["colors"].items()}
    for part in [*(p.get("bodies") or []), *(p.get("roofs") or []), *(p.get("blocks") or [])]:
        for key in ("color", "top", "gable"):
            if part.get(key) == old:
                part[key] = new


@patch("440237296", "Rynek Zygmunta Augusta", "2024-09", "the front to the square: ochre plaster over a high foot of dark green glazed brick, a deep fascia of green sheet, in the middle one long glazed front with the door up three steps, a second door in the corner where the right part steps forward, a window in that part")
def pavilion17a(p):
    ochre, tile, sheet, white, grey = "#c6a45c", "#55645b", "#61736a", "#e9e9e5", "#a3a09a"
    back, wing, turn = ((24.4, 6.4), (6.2, 6.4)), ((6.2, 8.4), (0, 8.4)), ((6.2, 6.4), (6.2, 8.4))
    for q in p["blocks"][:2]:
        q.update(from_m=3.75, to_m=5.0, color=sheet, top="#6d7d74")
    b = []
    for line, long in ((back, 18.2), (wing, 6.2), (turn, 2.0)):
        b += [on(line, 0, long, 1.35, 3.8, ochre, out=.02, near=-.03), on(line, 0, long, -.3, 1.35, tile, out=.05, near=-.03)] + [on(line, .02, long - .02, y, y + .025, "#3f4b44", out=.062, near=.03) for y in (.2, .47, .74, 1.01, 1.28)]
    b += glazed(back, 5.7, 10.35, 1.4, 3.7, white, GLASS, 4, (3.05,), out=.09) + [on(back, 5.95, 8.0, 1.5, 3.0, "#d5d8d8", out=.115, near=.05)] + glazed(back, 11.95, 13.2, 1.4, 3.7, white, GLASS, 1, (3.05,), out=.09)
    b += [on(back, 10.35, 11.95, .5, 3.7, white, out=.09)] + [on(back, a, z, 1.35, 2.95, GLASS, out=.105, near=.05) for a, z in ((10.5, 11.25), (11.5, 11.85))] + [on(back, 10.5, 11.85, 3.1, 3.6, GLASS, out=.105, near=.05), on(back, 10.1, 12.2, 3.0, 3.1, "#3b3f3d", out=.7, near=.05)]
    b += [on(back, 9.9 - .25 * k, 12.4 + .25 * k, -.3, .5 - .17 * k, grey, out=1.25 + .32 * k, near=0) for k in range(3)]
    b += [on(back, s, s + .05, .5, 1.45, "#c3c7c8", out=1.2, near=1.15) for s in (9.95, 10.35, 10.75)] + [on(back, 9.95, 10.8, y, y + .05, "#c3c7c8", out=1.2, near=1.15) for y in (.7, .95, 1.2, 1.42)]
    b += leaf(turn, 1.0, 1.0, 2.3, "#5b4a40", base=.45, glass=GLASS, frame=white) + [on(turn, .2, 1.9, 2.95, 3.05, "#3b3f3d", out=.7)] + [on(turn, .15, 2.0, -.3, .45 - .17 * k, grey, out=1.0 + .32 * k, near=0) for k in range(3)]
    return b + glazed(wing, 1.1, 2.4, 1.4, 3.6, "#2d2f31", "#3b3c40", 1, out=.08) + glazed(wing, 2.9, 5.2, 1.4, 3.6, white, GLASS, 2, out=.08)


@patch("440236954", "Rynek Zygmunta Augusta", "2024-09", "the front to the square: two shops, the left one in green plaster with a two-light window and an open door on two tiled steps, the right one in mauve-grey with a door and two windows; the side towards the parking place stands behind a chestnut and stays plain")
def pavilion17(p):
    front, green, mauve, white, tile = ((12.37, 9.42), (0, 9.42)), "#8fab72", "#a5938b", "#eceae5", "#8d4f3c"
    b = [on(front, .17, 6.6, .25, 3.2, green, out=.02, near=-.05), on(front, 6.6, 12.2, -.2, 3.2, mauve, out=.02, near=-.05), on(front, .17, 6.6, -.2, .25, "#5b3a32", out=.05, near=-.05, pattern="brick"), on(front, .12, 12.25, 2.8, 3.25, "#59685f", out=.12, near=-.05)]
    b += glazed(front, 2.15, 4.2, .95, 2.65, white, GLASS, 2, out=.07) + [on(front, 4.25, 5.15, .4, 2.6, "#3a3634", out=.05), on(front, 4.95, 5.12, .4, 2.55, white, out=.75, near=.05)]
    b += [on(front, 8.35, 9.2, .3, 2.55, "#4f3f3c", out=.05), on(front, 8.5, 9.05, 1.2, 2.4, GLASS, out=.065, near=.03)] + glazed(front, 9.4, 10.7, .95, 2.6, "#5a4a46", GLASS, 1, out=.06) + glazed(front, 10.85, 12.1, .95, 2.6, "#5a4a46", GLASS, 1, out=.06)
    return b + [on(front, a - .3 * k, z + .3 * k, -.3, .36 - .18 * k, tile, out=.75 + .32 * k, near=0) for a, z in ((3.5, 5.6), (8.1, 9.5)) for k in range(2)]


@patch("237779567", "ulica Obrońców Westerplatte", "2024-08", "the end towards the parking place: two windows on the upper floor, one below and a dark door up a stair with rails")
def office10_end(p):
    wall, white, dark = ((30.39, 0), (30.39, 12.54)), "#f4f4f2", "#3a4144"
    b = [w for c, y in ((6.15, 4.75), (10.5, 4.75), (10.5, 1.65)) for w in window(wall, c, 1.45, y, y + 1.4, white, 2, sill="#c9cbca")]
    b += leaf(wall, 6.35, 1.0, 2.2, dark, base=.85, frame="#c6c9c9", glass=GLASS) + [on(wall, 5.6, 7.2, -.3, .85, "#c3c1bb", out=1.3, near=0)] + [on(wall, 7.2 + .3 * k, 7.5 + .3 * k, -.3, .68 - .17 * k, "#b7b5af", out=1.3, near=0) for k in range(4)]
    return b + [on(wall, 5.62, 7.2, y, y + .05, "#7d8386", out=1.27, near=1.22) for y in (1.3, 1.75)] + [on(wall, s, s + .05, .85, 1.75, "#7d8386", out=1.27, near=1.22) for s in (5.62, 6.4, 7.15)]


@patch("gugik-762759-671112", "ulica Wybickiego", "2024-09", "the long side above the fence: four little white-framed windows at uneven heights and an air conditioner between them")
def annexe_wybickiego(p):
    wall = ((3.65, 0), (3.65, 12.2))
    b = [w for c, wide, y0, y1 in ((5.0, .5, 1.35, 1.95), (7.55, .7, 1.0, 1.95), (11.45, .55, 1.15, 1.85)) for w in window(wall, c, wide, y0, y1, "#e9e7e0", 1, sill=None, out=.06)]
    return b + [on(wall, 9.3, 10.2, 1.35, 1.95, "#d5d6d3", out=.42, near=.1), on(wall, 9.4, 9.9, 1.4, 1.9, "#8d908e", out=.435, near=.3)]


@patch("430332424", "ulica Komunalna", "2024-08", "the end to the street: eleven narrow upright windows in one row high in the wall, one apart on the left, a pale sill under each")
def works3_end(p):
    wall = ((0, 28.59), (0, .6))
    return [w for c in (1.6, 6.4, 8.0, 9.55, 11.2, 12.8, 14.4, 15.95, 17.5, 19.1, 20.7) for w in window(wall, c, .8, 3.35, 4.85, "#e6e4de", 1, sill="#c9c5bb")]


@patch("244873559", "ulica Kościuszki", "2024-09", "the two wings round the yard, seen from the street over the parking place: weathered brick with rows of paired white windows on three floors, pale plaster between them, five windows only under the roof of the front part with a door and air conditioners below; the glazed corner of the front turns the corner")
def office27_yard(p):
    brick, pale, white = "#c0957c", "#cfb597", "#ecebe7"
    long, north, side = ((8.8, 13.2), (8.8, 30.65)), ((25.08, 13.2), (8.8, 13.2)), ((25.08, 0), (25.08, 13.2))
    b = [on(long, .02, 17.4, .72, 10.08, brick, out=.03, near=-.05), on(north, .02, 16.25, .72, 10.08, brick, out=.03, near=-.05), on(((8.8, 30.65), (0, 30.65)), .02, 8.78, .72, 10.08, brick, out=.03, near=-.05)]
    for y in (2.1, 5.2, 8.3):
        b += [on(long, 1.2, 15.6, y - .05, y + 1.65, pale, out=.045, near=0)] + window(long, 1.9, .85, y, y + 1.6, white, 1, sill=None, out=.08) + window(long, 3.5, .85, y, y + 1.6, white, 1, sill=None, out=.08)
        b += [w for c in (5.75, 8.05, 10.35, 12.6, 14.85) for w in window(long, c, 1.45, y, y + 1.6, white, 2, sill=None, out=.08)]
    b += [w for c in (.9, 3.4, 6.4, 9.3, 12.4) for w in window(north, c, 1.35, 8.3, 9.75, white, 2, sill=None, out=.08)] + window(north, 2.4, 1.5, 1.2, 2.3, "#8a8077", 2, sill=None, out=.07) + leaf(north, 5.9, 1.0, 2.5, "#4a3d38", base=.35, frame="#7c5a48")
    b += [on(north, s, s + .85, 4.0, 4.65, "#d9dad8", out=.45, near=.1) for s in (10.0, 11.4)] + [on(north, 11.0, 14.5, -.3, .6, "#8f7466", out=1.2, near=0)]
    b += [w for y0, y1 in ((1.05, 3.55), (4.75, 9.9)) for w in glazed(side, .08, 1.55, y0, y1, "#2c2f33", GLASS, 1, tuple(v for v in (6.5, 8.2) if y0 < v < y1), out=.05)]
    return b


@patch("1106006084", "ulica Kilińskiego", "2024-08", "the long side to the street: a deep dark doorway between posts, a window on each side of it")
def tavern(p):
    wall, dark, pale = ((0, 11.91), (0, 0)), "#3a2a22", "#d8cbb2"
    b = [on(wall, 5.0, 7.6, 0, 2.45, "#2b211c", out=.03), on(wall, 5.8, 6.8, .1, 2.2, "#5c4030", out=.05), on(wall, 5.95, 6.65, 1.0, 2.05, GLASS, out=.065, near=.03)] + [on(wall, s, s + .16, 0, 2.6, "#6a4230", out=.14) for s in (4.85, 7.6)]
    return b + window(wall, 2.4, 1.5, 1.0, 2.2, dark, 2, sill="#6a4230") + window(wall, 10.4, 2.0, .8, 2.3, dark, 2, sill="#6a4230") + [on(wall, 4.6, 8.0, 2.45, 2.6, pale, out=.1)]


@patch("1106006138", "ulica Kilińskiego", "2024-08", "the long side to the street beside the tavern: a shop window, a glazed door and a pale board on the timber wall")
def landing_stage(p):
    wall, dark = ((0, 7.0), (0, 0)), "#3a2a22"
    return window(wall, 1.0, 1.6, .7, 2.3, dark, 2, sill="#6a4230") + leaf(wall, 2.8, .95, 2.15, dark, base=.05, glass=GLASS) + [on(wall, 5.1, 6.7, .9, 2.1, "#d6cdb9", out=.04)]


@patch("245272681", "ulica Mickiewicza", "2023-10", "the long side is the shop front: five tall bays of glass through two floors between dark panels, the door in the middle one, a gabled dormer with a balcony over them, the wall below the first floor cased in darker grey; the other side has two slits of window with bars, one above the other")
def corner37(p):
    shop, side, dark, panel, dusk, wall = ((0, 11.37), (0, 0)), ((9.59, 0), (9.59, 11.37)), "#2e3236", "#3d4044", "#8d938b", "#b9c3a8"
    b = [on(shop, .01, 11.36, .2, 4.1, dusk, out=.02, near=-.05), on(shop, .55, 9.95, .4, 7.05, dark, out=.05), on(shop, .6, 9.9, 3.05, 4.15, panel, out=.065, near=.02)]
    for k in range(5):
        s = .65 + 1.86 * k
        b += [on(shop, s, s + 1.42, 4.2, 6.95, GLASS, out=.075, near=.02)] + ([on(shop, s, s + 1.42, .5, 3.0, "#5b686f", out=.075, near=.02)] if k != 2 else [on(shop, s, s + 1.42, .45, 3.0, "#e2e3e0", out=.085, near=.02), on(shop, s + .12, s + .95, .55, 2.35, GLASS, out=.1, near=.05), on(shop, s + .12, s + 1.3, 2.5, 2.92, GLASS, out=.1, near=.05)])
    b += [on(shop, 2.4 - .3 * k, 6.0 + .3 * k, -.3, .4 - .16 * k, "#6d6b68", out=1.5 + .3 * k, near=0) for k in range(3)] + [on(shop, 6.0, 9.8, y, y + .05, "#b9bdbe", out=1.45, near=1.4) for y in (.75, 1.1)] + [on(shop, s, s + .05, 0, 1.15, "#b9bdbe", out=1.45, near=1.4) for s in (6.0, 7.9, 9.75)]
    roof = p["colors"]["roof"]
    b += [face(shop, [(2.5, 7.3), (6.9, 7.3), (6.9, 9.35), (4.7, 11.2), (2.5, 9.35)], wall, out=.03, near=-3.6), face(shop, [(1.95, 8.88), (4.7, 11.2), (4.7, 11.4), (1.95, 9.08)], roof, out=.55, near=-4.2), face(shop, [(4.7, 11.2), (7.45, 8.88), (7.45, 9.08), (4.7, 11.4)], roof, out=.55, near=-4.2)]
    b += [on(shop, 4.1, 5.3, 7.75, 9.7, "#4a3f3a", out=.05), on(shop, 4.2, 4.66, 7.85, 9.6, GLASS, out=.065, near=.03), on(shop, 4.74, 5.2, 7.85, 9.6, GLASS, out=.065, near=.03)] + railing_of(shop, 2.8, 6.6, 7.7, 1.1, "#6d7376", step=.3) + [on(shop, 2.86, 6.54, y, y + .04, "#6d7376", out=1.055, near=1.025) for y in (7.95, 8.13, 8.31, 8.49)]
    return b + [w for y in (1.0, 4.1) for w in glazed(side, 4.9, 5.6, y, y + 1.55, "#232628", "#3b4247", 2, (y + .5, y + 1.0), out=.05)] + [on(side, .01, 7.0, 3.95, 4.05, "#93a088", out=.03)]


@patch("244829125", "Rynek Zygmunta Augusta", "2024-09", "the south-eastern gable beside the grocery: smooth olive-grey plaster and one small brown window high under the ridge")
def market34(p):
    wall = ((11.24, 0), (11.24, 9.5))
    return coat(wall, 9.5, 7.9, 9.85, "#929a88", low=.5, out=.05) + window(wall, 4.9, .55, 8.35, 9.0, "#6a4232", 1, sill=None, out=.08)


@patch("245475772", "ulica Sienkiewicza", "2024-09", "the rear wing, which stands back from the side street: windows on the upper floor, a door with a pane under the second one, letter boxes, a string course as on the front, two air conditioners in the corner")
def mostowa24_rear(p):
    wall, white = ((5.95, 8.15), (5.95, 18.6)), "#f6f6f4"
    b = [w for c in (2.6, 5.6, 8.6) for w in window(wall, c, 1.4, 5.1, 6.6, white, 2, sill="#9a9da2")] + leaf(wall, 5.6, 1.0, 2.35, white, base=.2, glass=GLASS) + window(wall, 8.6, 1.4, 1.1, 2.6, white, 2, sill="#9a9da2")
    return b + [on(wall, 3.4, 4.4, 1.35, 1.85, "#c9ccca", out=.16), *(on(wall, 3.45 + .33 * k, 3.72 + .33 * k, 1.5, 1.75, "#9da19f", out=.175, near=.1) for k in range(3))] + [on(wall, .5, 1.25, y, y + .75, "#dcdedd", out=.45, near=.1) for y in (3.2, 4.5)] + [pipe(wall, 1.4, .1, 8.1, "#4a5058")]


@patch("440236838", "ulica Kościuszki", "2024-09", "the end to the street: cream plaster on the ground floor under bare grey-brown brick, a glazed door up a step, a barred window and above it a hatch behind two timber shutters")
def store_kosciuszki(p):
    wall = ((0, 8.61), (0, 0))
    b = [on(wall, .02, 8.59, .3, 4.45, "#d3c7a6", out=.03, near=-.05), on(wall, .02, 8.59, 4.45, 7.6, "#8d7d6a", out=.02, near=-.05, pattern="brick")]
    b += [on(wall, 5.35, 7.05, .35, 2.75, "#efeeea", out=.06)] + [on(wall, a, z, .5, 2.6, GLASS, out=.075, near=.03) for a, z in ((5.45, 5.85), (6.0, 6.55), (6.65, 6.97))] + [on(wall, 5.2, 7.2, -.3, .35, "#8d8a84", out=.9, near=0)]
    b += window(wall, 2.65, 1.1, 1.6, 3.1, "#5a4a3e", 2, sill="#b5aa90") + [on(wall, 2.1 + .22 * k, 2.13 + .22 * k, 1.6, 3.1, "#3a3532", out=.11, near=.09) for k in range(6)]
    return b + [on(wall, a, a + .62, 3.9, 6.0, c, out=.07, pattern="timber_upright") for a, c in ((2.0, "#a5763f"), (2.66, "#9a6c38"))]


@patch("245272663", "ulica Tytoniowa", "2024-09", "both walls to the street over the fence, in white painted blocks under a pale curved roof: a row of narrow dark windows, a glazed door, blue corner strips and a flat arched canopy on tall blue posts along the front; the short end has no window")
def machines(p):
    front, end, blue, pale, dark = ((19.81, 13.28), (0, 13.28)), ((19.81, 0), (19.81, 13.28)), "#3f6fa5", "#d5d9da", "#3d444a"
    p["roof"] = dict(p["roof"], parts=[dict(q, color="#b7bdbd") for q in p["roof"]["parts"]])
    b = [w for c in (4.2, 6.1, 9.4, 12.7, 14.6, 17.6) for w in window(front, c, .7, 1.15, 2.6, dark, 1, sill=None, out=.05)] + leaf(front, 7.9, 1.0, 2.25, "#eceeed", base=.1, glass=GLASS)
    b += [on(front, 5.6, 14.6, 2.75, 2.95, pale, out=1.5, near=0), on(front, 5.6, 14.6, 2.72, 2.98, blue, out=1.53, near=1.49)] + [on(front, s, s + .16, 0, 4.4, blue, out=1.68, near=1.54) for s in (8.0, 10.6)] + [on(front, 8.0, 10.76, 4.2, 4.4, blue, out=1.68, near=1.54)]
    return b + [on(end, 11.4, 12.5, .3, 2.9, blue, out=.03), on(end, .05, .75, .3, 3.2, blue, out=.03), on(front, .05, .7, .3, 3.2, blue, out=.03), on(front, 19.1, 19.75, .3, 3.2, blue, out=.03)]


@patch("245272687", "ulica Tytoniowa", "2024-09", "the long low wing behind the showroom, both sides: a close row of windows from end to end between pale mullions; on the right a glazed entrance under a white canopy on blue posts; one window in the left wall of the showroom")
def salon4(p):
    right, left, white, blue = ((14.32, 0), (14.32, 33.64)), ((0, 33.64), (0, 0)), "#f3f2ee", "#3d5f9a"
    b = [w for k in range(11) for w in window(left, 1.5 + 2.05 * k, 1.45, 1.35, 2.85, white, 2, sill="#c9c6bd")] + window(left, 28.8, 1.6, 2.1, 3.1, "#c9cdce", 1, sill=None)
    b += [w for c in (11.2, 14.2, 22.6, 24.8, 27.0, 29.2, 31.4) for w in window(right, c, 1.45, 1.1, 2.7, white, 2, sill="#c9c6bd")] + glazed(right, 17.2, 20.2, .15, 2.6, white, GLASS, 4, (2.1,), out=.05)
    b += [on(right, 16.2, 21.2, 2.85, 3.05, white, out=1.7, near=0)] + [on(right, s, s + .14, 0, 3.9, blue, out=1.85, near=1.71) for s in (17.0, 20.3)] + [on(right, 17.0, 20.44, 3.72, 3.9, blue, out=1.85, near=1.71)]
    return b


@patch("247029912", "ulica Malinowa", "2024-09", "the wall to Malinowa: a row of low windows right under the grey panels, a down-pipe on the dark brick")
def market_borki(p):
    wall = ((29.2, 0), (29.2, 20.89))
    return [w for c in (8.1, 11.5, 14.4, 17.5) for w in glazed(wall, c - .75, c + .75, 2.15, 2.85, "#8d9599", "#3a4247", 2, out=.05)] + [pipe(wall, 9.7, .1, 3.0, "#c3c7c8"), pipe(wall, 16.0, .1, 3.0, "#c3c7c8")]


@patch("440039749", "ulica Turystyczna", "2012-07", "the end to the side street in July 2012, the only picture: a shop window and a glazed door in white frames under the sheet fascia; the left half stands behind a spruce")
def market_lipowiec(p):
    wall, white = ((0, 18.8), (0, 4.05)), "#eceae4"
    return glazed(wall, 7.9, 9.6, 1.0, 2.75, white, GLASS, 1, out=.06) + leaf(wall, 11.0, 1.0, 2.35, white, base=.1, glass=GLASS) + glazed(wall, 3.0, 4.7, 1.0, 2.75, white, GLASS, 1, out=.06) + [on(wall, 10.3, 11.7, -.3, .1, "#9a978f", out=.9, near=0)]


@patch("1086560757", "ulica Sucharskiego", "2024-09", "the right side: a glazed corner entrance and beyond it a row of low windows high in the brick, in groups of two, one and five, with concrete sills")
def shop1(p):
    wall, white, sill = ((26.69, 0), (26.69, 25.51)), "#f1f0ec", "#b9b5aa"
    b = glazed(wall, .15, 3.0, .1, 3.1, white, GLASS, 4, (2.45,), out=.05) + [on(wall, 0, 3.2, 3.2, 4.1, "#b9553a", out=.35, near=0)]
    for a, z, n in ((5.7, 7.2, 2), (7.9, 9.4, 2), (11.6, 12.4, 1), (13.3, 14.2, 1), (16.0, 19.8, 5), (22.4, 24.8, 3)):
        b += glazed(wall, a, z, 2.65, 3.45, white, GLASS, n, out=.05) + [on(wall, a - .1, z + .1, 2.5, 2.62, sill, out=.12)]
    return b


@patch("439564801", "ulica Obrońców Westerplatte", "2024-08", "the row seen up the alley: double timber doors in five dull tones between white posts")
def painted_garages(p):
    wall = ((12.87, 0), (12.87, 21.64))
    b = [on(wall, .1, 21.5, 0, 2.38, "#dfdcd5", out=.02)]
    for k, c in enumerate(("#5c4048", "#75687a", "#54363c", "#8d8994", "#5f5c6a", "#6a5a52")):
        s = 1.0 + 3.35 * k
        b += [on(wall, s, s + 2.4, .05, 2.2, c, out=.05, pattern="timber_upright"), on(wall, s + 1.18, s + 1.22, .05, 2.2, "#2f2a2c", out=.062, near=.03), on(wall, s + 1.05, s + 1.35, 1.05, 1.2, "#3a3638", out=.075, near=.03)]
    return b


@patch("440236504", "ulica Kościuszki", "2024-09", "the long side to the yard gate: whitewashed, with a brown panelled door under a narrow tiled roof and a small window beside it; a van hid the rest, which is left plain")
def clothes_yard(p):
    wall = ((24.93, 6.12), (0, 6.12))
    b = [on(wall, .15, 24.8, .2, 2.6, "#ebe9e2", out=.02, near=-.05)] + leaf(wall, 1.0, 1.15, 2.1, "#6e4430", base=.05, frame="#5a3a2a") + [on(wall, .5 + .55 * k, .92 + .55 * k, y, y + .55, "#7d5238", out=.07, near=.03) for k in range(2) for y in (.25, .95, 1.5)]
    return b + window(wall, 3.4, 1.3, 1.6, 2.2, "#8a6248", 2, sill=None) + [on(wall, .2, 4.4, 2.3, 2.42, "#7a4a3a", out=.75, near=0)]


@patch("364436892", "ulica Elektryczna", "2024-09", "the end among the pines: three narrow windows on each floor, one in a red and one in a violet frame, and beside them a painted picture as high as the house, an orange sun over green firs")
def kindergarten_end(p):
    wall, near, dark, sun, fir = ((45.9, 0), (45.9, 8.4)), ((46.92, 8.4), (46.92, 17.6)), "#4a3a30", "#d98a3c", "#4f8a45"
    b = [w for c, y, around in ((3.05, 4.35, "#b33a30"), (4.95, 4.35, None), (6.75, 4.35, None), (3.05, 1.3, None), (4.95, 1.3, "#6a4a8a"), (6.75, 1.3, None)) for w in window(wall, c, .9, y, y + 1.5, dark, 1, sill="#cfc4a4", around=around, out=.06)]
    from math import cos, pi, sin
    ring = lambda r, n=14: [(3.2 + r * cos(2 * pi * k / n), 5.0 + r * sin(2 * pi * k / n)) for k in range(n)]  # noqa: E731
    b += [face(near, ring(.95), sun, out=.02)]
    for k in range(10):
        a = 2 * pi * k / 10 + .2
        u, v = cos(a), sin(a)
        r0, r1 = 1.3, 2.45 if k % 2 else 2.0
        b.append(face(near, [(3.2 + u * r0 + v * .12, 5.0 + v * r0 - u * .12), (3.2 + u * r1 + v * .12, 5.0 + v * r1 - u * .12), (3.2 + u * r1 - v * .12, 5.0 + v * r1 + u * .12), (3.2 + u * r0 - v * .12, 5.0 + v * r0 + u * .12)], sun, out=.02))
    for c, h, w in ((5.1, 2.4, 1.8), (6.6, 4.4, 2.2), (8.3, 3.7, 1.7)):
        b += [face(near, [(c - w / 2 * (1 - .22 * k), .5 + h * .27 * k), (c + w / 2 * (1 - .22 * k), .5 + h * .27 * k), (c, .5 + h * (.46 + .27 * k))], fir if k % 2 else "#5d9a50", out=.02 + .012 * k) for k in range(3)]
    return b


@patch("247016046", "ulica Nowomiejska", "2024-08", "the south-western end over the gate: a two-light window in a white frame in the middle of the amber boards, another in the low lean-to, and weathered upright boards in the whole gable")
def nowomiejska47(p):
    wall, white = ((10.19, 2.4), (10.19, 11.9)), "#eceae2"
    without(p, lambda q: q["rect_m"][0] > 10.05 and q["rect_m"][2] > 9.5)
    b = [face(wall, [(.05, 3.12), (9.45, 3.12), (4.75, 7.2)], "#665248", out=.04, near=-.05, pattern="timber_upright"), on(wall, 0, 9.5, 3.02, 3.14, "#54423a", out=.08)]
    return b + window(wall, 2.0, 1.05, 1.25, 2.65, white, 2, sill="#8a6238") + window(((10.2, 11.8), (10.2, 14.7)), 1.4, .95, 1.2, 2.35, white, 2, sill="#8a6238")


@patch("1487283901", "ulica Glinki", "2024-09", "the rear across the meadow: the low part ends in three wide gables edged in grey, dark steel doors and a cage of grey bars under them, a dark door in the long wall")
def pavilion91(p):
    low, wall, grey, dark = ((19.7, 37.6), (0, 37.6)), ((44.7, 31.7), (19.7, 31.7)), "#7d8286", "#565d63"
    b = [face(low, [(a, 3.8), (a + 6.2, 3.8), (a + 3.1, 5.2)], "#e3e5e4", out=.02, near=-1.6) for a in (.45, 6.75, 13.05)]
    for a in (.35, 6.65, 12.95):
        b += [face(low, [(a - .1, 3.75), (a + 3.2, 5.2), (a + 3.2, 5.45), (a - .1, 4.0)], grey, out=.3, near=-1.8), face(low, [(a + 3.2, 5.2), (a + 6.5, 3.75), (a + 6.5, 4.0), (a + 3.2, 5.45)], grey, out=.3, near=-1.8)]
    b += [on(low, a, z, .1, 2.9, dark, out=.04) for a, z in ((5.3, 7.5), (14.6, 18.6))] + [on(low, 8.4 + .3 * k, 8.45 + .3 * k, .05, 3.0, grey, out=1.4, near=1.35) for k in range(20)] + [on(low, 8.4, 14.15, y, y + .06, grey, out=1.41, near=1.34) for y in (.1, 1.55, 2.95)]
    return b + leaf(wall, 14.6, 1.1, 2.3, dark, base=.1) + leaf(wall, 21.5, 1.1, 2.3, dark, base=.1) + [on(low, 9.8, 11.6, 3.75, 4.6, "#d9dbda", out=.7, near=.32)]


@patch("245272744", "ulica Tytoniowa", "2024-09", "the end with the entrance: a two-light window, a glazed door under a white arched canopy on blue posts and a blue strip under the roof")
def machine_base(p):
    wall, white, blue = ((50.84, 0), (50.84, 14.34)), "#f1efe8", "#4a86b8"
    b = window(wall, 2.6, 1.2, 1.3, 2.75, white, 2) + window(wall, 11.6, 1.2, 1.3, 2.75, white, 2) + leaf(wall, 8.0, 1.0, 2.2, white, base=.15, glass=GLASS) + window(wall, 9.1, .8, .9, 2.35, white, 1, sill=None)
    b += [on(wall, .1, 5.8, 3.35, 3.85, blue, out=.03)] + [on(wall, 6.3 + .5 * k, 6.8 + .5 * k, y, y + .1, "#e6e9ea", out=1.7, near=0) for k, y in enumerate((2.75, 2.9, 3.0, 3.06, 3.08, 3.06, 3.0, 2.9, 2.75))]
    return b + [on(wall, s, s + .1, 0, 2.8, "#4a5f9a", out=1.65, near=1.55) for s in (6.4, 10.6)]


@patch("440236619", "ulica Wiklinowa", "2012-07", "the gable to the crossing: a window with a pale surround in level boards, upright boards above it up to the peak")
def cottage64(p):
    wall = ((0, 5.99), (0, 0))
    return window(wall, 2.5, .95, .95, 2.05, "#7a7468", 2, around="#cfcabd", sill=None, out=.07) + [on(wall, .3, 4.6, 2.3, 2.42, "#463930", out=.07)]


@patch("252116200", "ulica Jabłoniowa", "2019-06", "the long side: over the garage a room with a wide window on a ground floor of red brick, a brown gate and a door under a little arched hood; two tiny attic windows and one large window in the tall part, the rest behind trees and repeated by guess")
def malinowa3(p):
    low, tall, white, brick = ((-.2, 15.4), (-.2, 9.12)), ((0, 9.1), (0, 0)), "#f1efe8", "#a5603f"
    p["facades"] = dict(p["facades"], left=dict(plain=True, openings=[]))
    b = [on(low, .02, 6.25, -.2, 3.1, brick, out=.03, near=-.04, pattern="brick"), on(low, 1.0, 3.7, .05, 2.4, "#7a4f3c", out=.05)] + [on(low, 1.0, 3.7, .45 * k, .45 * k + .03, "#5d3a2c", out=.062, near=.03) for k in range(1, 6)] + window(low, 2.2, 1.9, 4.0, 5.15, white, 2)
    b += leaf(low, 5.3, 1.0, 2.15, "#5a3828", base=.1, glass=GLASS) + [face(low, [(4.45, 2.45), (6.15, 2.45), (6.15, 2.6), (5.7, 2.95), (4.9, 2.95), (4.45, 2.6)], "#6a5248", out=.8, near=0)]
    b += [w for c in (2.4, 6.9) for w in window(tall, c, .85, 8.55, 9.05, white, 1, sill=None)] + [w for c in (2.4, 6.6) for y in (6.1, 3.3) for w in window(tall, c, 1.4, y, y + 1.4, white, 2)]
    return b


@patch("217424488", "ulica Mazurska", "2024-09", "the end over the boards: square windows with bars in the white low wall, a small one higher up, a steel ladder to the roof")
def transport_end(p):
    wall, grey = ((0, 22.16), (0, 0)), "#8d8f8e"
    b = [w for c in (2.9, 7.4, 10.4, 15.8, 19.0) for w in window(wall, c, 1.25, 1.55, 2.85, "#d9d9d5", 2, sill=None)] + [on(wall, c - .62, c + .62, y, y + .03, grey, out=.12, near=.1) for c in (2.9, 7.4, 10.4, 15.8, 19.0) for y in (1.8, 2.05, 2.3, 2.55)] + window(wall, 12.8, .6, 3.55, 4.0, "#d9d9d5", 1, sill=None)
    return b + [on(wall, s, s + .05, .5, 6.0, grey, out=.35, near=.3) for s in (17.2, 17.8)] + [on(wall, 17.2, 17.85, .8 + .35 * k, .83 + .35 * k, grey, out=.35, near=.3) for k in range(15)]


@patch("439594788", "ulica Ludowa", "2024-09", "the end in white siding: one window in a dark frame on the upper floor")
def ludowa8(p):
    return window(((0, 8.09), (0, 0)), 2.7, 1.15, 4.35, 5.85, "#4a4644", 2, sill=None, out=.08)


@patch("246273166", "ulica Legionów", "2024-09", "the end to the parking place: one two-light window in a grey-brown frame, the corners laid in blocks of plaster")
def old_post_yard(p):
    wall, cut = ((0, 8.84), (0, 0)), "#dcd8cc"
    b = window(wall, 4.6, .95, 1.15, 2.75, "#7a6a5c", 2, sill="#c9c4b8", around="#e4e0d5", out=.07)
    return b + [on(wall, a, z, .55 + .44 * k, .93 + .44 * k, cut, out=.035) for k in range(6) for a, z in ((.02, .75 if k % 2 else .5), (8.82 - (.75 if k % 2 else .5), 8.82))]


@patch("247163572", "ulica Konarskiego", "2024-08", "both sides: brown-framed windows on every floor and in the lower wing, the high base laid in red-brown brick right round")
def konarskiego18(p):
    right, wing, left, brown, brick = ((10.7, 0), (10.7, 9.2)), ((11.0, 9.2), (11.0, 14.8)), ((0, 9.2), (0, 0)), "#7a4a34", "#a5705a"
    b = [on(right, 0, 9.18, -.2, 2.08, brick, out=.09, near=-.05, pattern="brick"), on(wing, 0, 5.58, -.2, 2.08, brick, out=.05, near=-.05, pattern="brick"), on(left, 0, 9.2, -.2, 2.08, brick, out=.09, near=-.05, pattern="brick")]
    b += [w for c, wide, y0, y1 in ((3.6, 1.45, 6.0, 7.45), (3.6, 1.45, 3.25, 4.75), (7.0, 1.7, 3.25, 4.75), (3.6, 1.4, .8, 1.75), (7.0, 1.5, .8, 1.75)) for w in window(right, c, wide, y0, y1, brown, 2, around="#c3b9a2", sill=None, out=.12)]
    b += window(wing, 2.1, 2.3, 3.3, 4.8, brown, 3, around="#c3b9a2", sill=None, out=.08) + window(wing, 1.9, 1.5, .8, 1.75, brown, 2, sill=None, out=.08)
    return b + [w for c, wide, y0, y1 in ((1.9, 1.45, 6.0, 7.45), (1.9, 1.45, 3.25, 4.75), (2.7, .8, .8, 1.8), (6.6, .7, .8, 1.8)) for w in window(left, c, wide, y0, y1, brown, 2 if wide > 1 else 1, sill=None, out=.12)]


@patch("440237278", "ulica Arnikowa", "2019-06", "the dormer to Arnikowa: two upright windows side by side in white frames")
def arnikowa56(p):
    wall = ((0, 8.34), (0, 0))
    return [w for c in (2.35, 3.75) for w in window(wall, c, .95, 4.6, 6.2, "#f1efe8", 1, sill="#8d8a84", out=.06)]


@patch("237779760", "ulica Zawilcowa", "2024-09", "the side with the porch: a gable wall with one window on each floor, beside it a red lean-to roof on posts over the door")
def zawilcowa2(p):
    wall, back, white, red = ((9.1, 0), (9.1, 4.0)), ((6.05, 4.0), (6.05, 10.1)), "#f1efe8", "#a04038"
    b = window(wall, 2.05, .9, 3.35, 4.65, white, 2) + window(wall, 2.05, .9, 1.0, 2.3, white, 2) + leaf(back, 1.6, 1.0, 2.1, "#5a4034", base=.15) + window(back, 4.2, 1.3, 1.0, 2.35, white, 2)
    return b + [wedge(6.1, 8.7, 4.05, 7.4, 2.45, 3.25, 2.55, red, axis="t")] + [slab(8.45, 8.6, d, d + .15, 0, 2.5, "#7a4a3a") for d in (4.3, 7.1)]


@patch("247390168", "ulica Pamięci Narodowej", "2024-09", "both gables of the old house: a window in a brown frame in the attic of each, a white one on the ground floor of the left one, and slits of cellar windows at the foot")
def pamieci5(p):
    right, left, brown = ((10.77, 0), (10.77, 10.08)), ((0, 10.08), (0, 0)), "#8a5a40"
    b = window(right, 6.7, 1.2, 4.95, 6.3, brown, 2) + window(left, 3.4, 1.2, 4.95, 6.35, brown, 2) + window(left, 6.5, 1.1, 1.4, 3.05, "#f1efe8", 2)
    return b + [w for line, cs in ((left, (1.3, 5.2)), (right, (5.4, 8.2))) for c in cs for w in window(line, c, .7, .55, .85, "#6d6a64", 1, sill=None, out=.07)]


@patch("247390171", "ulica Piwna", "2013-05", "the side with the entrance: brick to the eave on the left with an arched window over a white door up a few steps, on the right a loggia with a black railing and flowers, cream siding beside it, a window below")
def piwna11(p):
    wall, white, brick, dark, cream = ((0, 11.49), (0, 0)), "#f3f2ec", "#a45c4e", "#4a3c38", "#d9d2ba"
    for q in p["blocks"]:                                             # the casing of the upper floor ends at this wall, which is drawn piece by piece
        if q["color"] == "#dcd8cc" and q["rect_m"][0] < 0:
            q["rect_m"] = [.02, *q["rect_m"][1:]]
    b = [on(wall, .02, 4.6, 3.4, 6.2, brick, out=.075, near=-.05, pattern="brick"), on(wall, 4.7, 9.3, 3.5, 6.15, "#cfc6b2", out=.035, near=-.05)] + boards(wall, 9.3, 11.47, 3.5, 6.1, cream, "#b5ae98")
    b += [face(wall, [(2.75, 5.0), (4.05, 5.0), (4.05, 5.45), (3.75, 5.85), (3.05, 5.85), (2.75, 5.45)], white, out=.1), face(wall, [(2.87, 5.1), (3.93, 5.1), (3.93, 5.42), (3.68, 5.74), (3.12, 5.74), (2.87, 5.42)], GLASS, out=.115, near=.05)] + window(wall, 1.2, 1.1, 4.75, 5.9, white, 2, sill=None, out=.125)
    b += leaf(wall, 3.4, 1.0, 2.15, white, base=.65, glass=GLASS) + [on(wall, 2.4 - .28 * k, 4.4, -.3, .65 - .16 * k, "#8a5a4c", out=1.2 + .28 * k, near=0) for k in range(4)] + window(wall, 7.4, 1.0, 1.4, 2.6, white, 2)
    b += leaf(wall, 6.0, .9, 2.1, white, base=3.6, glass=GLASS) + window(wall, 7.9, 1.4, 4.4, 5.7, white, 2) + railing_of(wall, 4.7, 9.3, 3.5, .95, dark)
    return b + [on(wall, 5.0 + .7 * k, 5.55 + .7 * k, 4.3, 4.6, ("#a8423a", "#6a8a4c")[k % 2], out=1.1, near=.95) for k in range(6)]


@patch("440050092", "ulica Żurawia", "2019-06", "the gable to the neighbour: honey-brown boards, upright above the ground floor, a white window in the peak and one below")
def zurawia4(p):
    wall, amber, white = ((0, 10.1), (0, 0)), "#9a5f38", "#f1efe8"
    b = [on(wall, 3.8, 10.05, .15, 2.5, amber, out=.03, near=-.05, pattern="timber"), face(wall, [(3.8, 2.62), (9.75, 2.62), (7.0, 5.85), (3.8, 4.0)], "#a5683e", out=.03, near=-.05, pattern="timber_upright")]
    return b + window(wall, 7.2, .8, 3.85, 4.95, white, 1, sill=None, out=.08) + window(wall, 5.7, .95, .95, 2.05, white, 2, sill=None, out=.08)


@patch("440039901", "ulica Jeziorna", "2024-08", "the gable over the porch: a white window in the attic, beside a lime tree that hides the wall below")
def jeziorna13(p):
    return window(((1.6, 9.78), (1.6, 0)), 5.9, 1.15, 5.1, 6.45, "#f1efe8", 2, out=.08)


@patch("439610003", "ulica Jagodowa", "2012-07", "the gable: mint green over a base of red brick, one square window on each floor near the left corner; the rest stands behind a birch")
def jagodowa13(p):
    wall, white = ((0, 11.69), (0, 0)), "#f1efe8"
    repaint(p, "#7ba56a", "#8fb893")
    return [on(wall, .02, 11.67, .1, 2.55, "#a0503f", out=.03, near=-.05, pattern="brick")] + window(wall, 1.6, .9, 3.95, 4.95, white, 2, out=.06) + window(wall, 1.7, .8, 1.25, 2.0, white, 1, sill=None, out=.08)


@patch("440039852", "ulica Jeziorna", "2024-08", "the gable: a window in the attic and one under the strip of roof on the ground floor, both white")
def jeziorna4(p):
    return window(((2.35, 10.1), (2.35, 0)), 5.1, .95, 4.75, 5.9, "#f1efe8", 2, out=.08) + window(((0, 10.1), (0, 0)), 5.9, 1.2, 1.25, 2.45, "#f1efe8", 2, out=.06)


@patch("247017967", "ulica Nowomiejska", "2024-08", "the south-western side: really blank, but clad in the same level siding as the front, down to a row of young thujas")
def nowomiejska69(p):
    wall = ((8.5, 0), (8.5, 9.9))
    b = boards(wall, .02, 9.88, 1.55, 8.35, "#d6dadb", "#b3b9bb", out=.02)
    return b + [slab(9.3, 10.1, 1.0 + 1.35 * k, 1.8 + 1.35 * k, 0, 2.0 + .3 * (k % 2), "#4c6a38", shape="cone") for k in range(6)]


@patch("440049900", "ulica Żurawia", "2019-06", "the gable to the street: two windows in the attic and one below in honey-brown frames, the wall still in grey insulation boards up to the peak, bare blocks at the foot")
def zurawia14(p):
    wall, brown, grey = ((0, 8.34), (0, 0)), "#a5643c", "#909394"
    b = [face(wall, [(.05, 1.7), (8.28, 1.7), (8.28, 4.0), (4.4, 8.35), (.05, 4.0)], grey, out=.04, near=-.05), on(wall, .05, 8.28, .3, 1.7, "#c9c5ba", out=.06, near=-.05, pattern="brick")]
    return b + [w for c, y0, y1 in ((2.9, 5.2, 6.55), (5.7, 5.2, 6.55), (6.1, 2.4, 3.75)) for w in window(wall, c, 1.55, y0, y1, brown, 2, sill=None, out=.08)]


@patch("440049955", "ulica Żurawia", "2019-06", "the gable to the street corner: a white window in the attic; the wall below stands behind a tree, its window is a guess")
def zurawia3(p):
    wall, white = ((8.82, 0), (8.82, 7.7)), "#f1efe8"
    return window(wall, 5.0, .9, 4.4, 5.6, white, 2, out=.07) + window(wall, 5.3, 1.3, 1.2, 2.5, white, 2, out=.07)


@patch("439594659", "ulica Waryńskiego", "2024-09", "the gable over the hedge: a broad window of three lights in a white frame under the peak")
def warynskiego23(p):
    return window(((0, 11.04), (0, 0)), 8.0, 2.1, 3.85, 4.95, "#f1efe8", 3, around="#e6e2d8", sill=None, out=.08)


@patch("440236228", "ulica Wrzosowa", "2024-08", "the end over the neighbour's garden: a loggia cut into the corner with an iron railing and a white two-light window beside it on the upper floor")
def wrzosowa(p):
    wall, white = ((12.7, 0), (12.7, 9.81)), "#f1efe8"
    return window(wall, 3.6, 1.4, 5.0, 6.35, white, 2, out=.08) + window(wall, 3.6, 1.4, 2.0, 3.3, white, 2, out=.08) + window(wall, 7.4, 1.4, 5.0, 6.35, white, 2, out=.08)


@patch("1106006265", "ulica Słodowa", "2024-09", "the end over the shrubs is a gable, not a hip: white plaster with a small attic window and a large one under it")
def slodowa1(p):
    wall, white, roof = ((0, 8.0), (0, 0)), "#ebe8dd", "#50565a"
    b = [face(wall, [(2.6, 4.8), (7.95, 4.8), (5.3, 6.95)], white, out=.05, near=-2.2)]
    b += [face(wall, [(2.15, 4.55), (5.3, 6.95), (5.3, 7.13), (2.15, 4.73)], roof, out=.4, near=-2.9), face(wall, [(5.3, 6.95), (8.45, 4.55), (8.45, 4.73), (5.3, 7.13)], roof, out=.4, near=-2.9)]
    return b + window(wall, 5.5, .9, 5.1, 5.9, "#e6e6e2", 1, sill=None, out=.08) + window(wall, 5.0, 1.3, 2.9, 4.2, "#e6e6e2", 2, out=.06) + window(wall, 5.0, 1.3, .9, 2.2, "#e6e6e2", 2, out=.06)


@patch("440039925", "ulica Leśna", "2024-08", "the gable to the street: dark brown level boards above the ground floor and a wide window in them")
def lesna16(p):
    wall, bark = ((2.3, 9.87), (2.3, 0)), "#4d3a32"
    b = [face(wall, [(.02, 3.45), (9.85, 3.45), (4.95, 8.48)], bark, out=.04, near=-.05, pattern="timber"), on(wall, .1, 9.75, 3.35, 3.47, "#3a2b26", out=.08)]
    return b + window(wall, 4.95, 2.4, 4.6, 6.0, "#6a4a3c", 3, sill=None, out=.09) + window(wall, 2.0, 1.3, 1.2, 2.5, "#593c32", 2, out=.06)


@patch("440236377", "ulica Wrzosowa", "2024-09", "the side behind the walnut: a white two-light window and a little red roof over the door near the street")
def wrzosowa8(p):
    wall, white = ((12.74, 0), (12.74, 9.92)), "#f1efe8"
    return window(wall, 5.6, 1.5, 1.25, 2.55, white, 2, out=.07) + leaf(wall, 1.6, 1.0, 2.1, "#6a4a36", base=.2) + [wedge(12.75, 14.3, .6, 2.8, 2.55, 3.1, 2.65, "#9a4034", axis="t")] + [slab(14.1, 14.22, d, d + .12, 0, 2.6, "#5a3a2c") for d in (.75, 2.55)]


@patch("1034202756", "ulica Czereśniowa", "2023-10", "the gable: white plaster over a grey foot, a French window with a black railing in the attic and a second one beside it")
def czeresniowa(p):
    wall, white, brown = ((0, 10.68), (0, 0)), "#ece8df", "#815740"
    repaint(p, "#dcc6ac", white)
    b = [on(wall, .02, 5.6, .1, 1.5, "#8f9193", out=.02, near=-.05)]
    for c in (3.1, 5.6):
        b += [on(wall, c - .6, c + .6, 3.45, 5.75, brown, out=.05)] + [on(wall, c - .5 + .52 * k, c - .04 + .54 * k, 3.55, 5.65, GLASS, out=.065, near=.02) for k in range(2)]
        b += [on(wall, c - .75, c + .75, y, y + .05, "#2b2c2e", out=.2, near=.15) for y in (3.5, 4.45)] + [on(wall, c - .73 + .162 * k, c - .7 + .162 * k, 3.5, 4.5, "#2b2c2e", out=.19, near=.16) for k in range(10)]
    return b + window(wall, 3.1, 1.2, 1.7, 2.8, brown, 2, sill=None, out=.05)


@patch("440049719", "ulica Bluszczowa", "2024-08", "the side over the garden: a dark-framed window beside the boarded bay")
def bluszczowa46(p):
    wall = ((10.6, 0), (10.6, 13.12))
    return window(wall, 1.5, 1.35, 2.0, 3.2, "#4d3a34", 2, out=.07) + window(wall, 10.2, 1.35, 2.0, 3.2, "#4d3a34", 2, out=.07)


@patch("440049910", "ulica Żurawia", "2019-06", "the wall to the lane: brown windows one above the other near the right corner, one more pair behind the shrubs by guess, a white dish on the brick")
def zurawia2(p):
    wall, brown = ((0, 9.45), (0, 0)), "#663735"
    return [w for c in (2.6, 7.7) for y0, y1 in ((2.95, 4.3), (.6, 1.55)) for w in window(wall, c, 1.65, y0, y1, brown, 2, sill="#8a4a40", out=.05)] + [on(wall, 0, 9.45, 2.35, 2.5, "#b08a5c", out=.03, pattern="brick")]


@patch("439594800", "ulica Flisaków", "2012-07", "the side with the firewood: a low lean-to of upright boards under old red sheet along the whole wall, with one small window; the main roof is grey-violet sheet")
def flisakow1(p):
    p["roofs"] = [dict(q, color="#8a8490") for q in p["roofs"]]
    wall, tones = ((6.5, .3), (6.5, 8.9)), ("#5a4034", "#4d362d", "#66493a")
    b = [wedge(5.0, 6.5, .3, 8.9, -.3, 2.2, 1.75, "#4d362d", axis="t"), wedge(4.95, 6.75, .1, 9.1, 2.0, 2.3, 1.84, "#7d5750", axis="t")]
    b += [on(wall, .02 + .215 * k, .2 + .215 * k, .1, 1.72, tones[(k * 5 + k // 3) % 3], out=.02 + .006 * (k % 2)) for k in range(40)] + window(wall, 6.8, .6, .85, 1.3, "#8a7a6a", 1, sill=None, out=.05)
    return b + [slab(7.2, 7.75, .8 + .32 * k, 1.1 + .32 * k, .1 + .3 * j, .38 + .3 * j, ("#a5825c", "#8f6d4a", "#b8966c")[(k + j) % 3]) for k in range(20) for j in range(4)]


@patch("439610416", "ulica Rajgrodzka", "2024-08", "the end behind the garden: one square window on each of the two upper floors, one above the other")
def rajgrodzka_twin(p):
    wall, brown = ((2.1, 12.15), (2.1, 0)), "#724739"
    return [w for y in (6.2, 3.9) for w in window(wall, 5.9, .9, y, y + 1.1, brown, 1, out=.07)]


@patch("439567150", "ulica Polna", "2024-09", "the rear wall to Polna: white, not beige, with one tiny window, and a lean-to of old boards under a rusty sheet roof against it")
def mlodosci1b(p):
    repaint(p, "#d3c6b0", "#ebe9e4")
    wall, tones = ((13.4, 9.6), (7.8, 9.6)), ("#5a443a", "#6b5246", "#4d3a32")
    b = window(((13.48, 7.71), (0, 7.71)), 10.4, .45, 1.85, 2.6, "#6d625a", 1, sill=None) + [wedge(7.8, 13.4, 7.72, 9.6, -.3, 2.2, 1.55, "#5a443a"), wedge(7.6, 13.6, 7.72, 9.9, 1.9, 2.32, 1.55, "#8a5a44")]
    return b + [on(wall, .02 + .2 * k, .185 + .2 * k, .05, 1.5, tones[(k * 5 + k // 3) % 3], out=.02 + .006 * (k % 2)) for k in range(28)]


@patch("439564756", "ulica Żytnia", "2013-05", "the end to the lane: brick-red plaster, a deep awning of red tiles over the entrance on two posts, a shuttered hatch in the gable")
def zytnia_west(p):
    wall, red, tile = ((0, 6.57), (0, 0)), "#a5543f", "#a5402f"
    b = coat(wall, 6.57, 3.6, 5.0, red, low=.1, out=.04) + [wedge(-1.7, 0, 1.6, 6.8, 2.15, 2.27, 2.95, tile, axis="t")] + [slab(-1.6, -1.45, d, d + .15, 0, 2.25, "#6a3a2e") for d in (1.8, 6.5)]
    return b + leaf(wall, 2.4, 1.0, 2.05, "#6a3a2e", base=.1, frame="#7a4434") + window(wall, 1.0, .8, 1.0, 2.0, "#e9e6de", 1) + [on(wall, 3.5, 4.3, 3.3, 4.0, "#7f2f28", out=.07)]


@patch("439609776", "ulica Śliwkowa", "2024-08", "the side beside no. 21: three narrow windows one above the other in a strip of pinkish plaster, the dark foot only as high as a table")
def sliwkowa23(p):
    wall, brown = ((0, 13.72), (0, 0)), "#7a4a38"
    b = [on(wall, .05, 13.68, 1.35, 3.05, "#c8c8a4", out=.05, near=-.05), on(wall, 6.25, 7.15, 1.35, 8.0, "#d3b79c", out=.065, near=-.05)]
    return b + [w for y in (1.6, 4.0, 6.75) for w in window(wall, 6.7, .72, y, y + 1.15, brown, 1, sill="#7a4a38", out=.1)]


@patch("439609918", "ulica Jagodowa", "2012-07", "the gable: two small white windows, not one above the other")
def jagodowa13_right(p):
    wall, white = ((5.83, 0), (5.83, 11.69)), "#f1efe8"
    return window(wall, 2.6, .85, 6.1, 7.35, white, 1, out=.06) + window(wall, 4.4, .85, 3.1, 4.4, white, 1, out=.06)


@patch("440050103", "ulica Żurawia", "2024-08", "the rear to the meadow: a balcony with an iron railing before a French window, a two-light window under it, and by guess one pair more behind the tall thuja")
def wilcza_rear(p):
    wall, white = ((12.44, 12.84), (0, 12.84)), "#f1efe8"
    b = [on(wall, 1.5, 2.35, 3.75, 5.85, white, out=.05), on(wall, 1.6, 2.25, 3.85, 5.75, GLASS, out=.065, near=.02)] + window(wall, 2.95, 1.0, 4.45, 5.85, white, 1) + window(wall, 2.4, 1.6, 1.4, 2.8, white, 2) + railing_of(wall, .2, 3.9, 3.7, 1.1, "#4a4648")
    return b + window(wall, 7.4, 1.4, 4.4, 5.8, white, 2) + window(wall, 7.4, 1.4, 1.4, 2.8, white, 2)


@patch("439610215", "ulica Czereśniowa", "2024-08", "the two sides seen over the hedges: loggias with railings and windows in the gable, two small windows one above the other in the long wall behind")
def czeresniowa_corner(p):
    left, back, white, brown = ((0, 8.07), (0, 0)), ((10.88, 8.07), (0, 8.07)), "#eceae2", "#774d41"
    b = [w for y0, y1 in ((5.6, 7.1), (2.75, 4.25)) for w in window(left, 5.2, 1.5, y0, y1, white, 2, sill=brown, out=.06)] + window(left, 4.2, .9, 8.6, 9.5, white, 2, sill=brown, out=.06)
    for y in (4.85, 2.0):
        b += [on(left, .5, 2.0, y + .05, y + 2.2, white, out=.05), on(left, .6, 1.2, y + .15, y + 2.1, GLASS, out=.065, near=.02), on(left, 1.3, 1.9, y + .15, y + 2.1, GLASS, out=.065, near=.02)] + railing_of(left, .15, 2.5, y, .9, "#3f3532")
    return b + [w for y in (4.9, 2.1) for w in window(back, 7.3, 1.35, y, y + .85, white, 2, sill=brown, out=.06)]


@patch("440236381", "ulica Jagodowa", "2012-07", "the gable over the hedge: one brown window under the peak")
def jagodowa23(p):
    return window(((13.83, 12.1), (0, 12.1)), 4.9, 1.05, 5.0, 6.3, "#4d3a32", 2, sill=None, out=.08)


@patch("439567082", "ulica Młodości", "2024-09", "the end wall, looked at past the blue spruce: blank, pink with a level grey band between the floors")
def mlodosci6(p):
    return [on(((0, 9.54), (0, 0)), 0, 9.54, 4.1, 4.95, "#bfb6b6", out=.02, near=-.05)]


@patch("1135268096", "ulica Kwaśna", "2024-09", "the gable to the fields: bare weathered plaster, grey-beige with dark streaks, and one small whitened window high on the right")
def wilcza_farm(p):
    wall = ((15.11, 0), (15.11, 4.74))
    b = coat(wall, 4.74, 3.6, 5.25, "#a3937f", low=.05, out=.05)
    return b + [on(wall, 2.75, 3.1, 3.45, 4.2, "#dcd9d0", out=.08)] + [on(wall, s, s + w, y0, y1, "#8d7d6b", out=.064, near=.02) for s, w, y0, y1 in ((.6, .15, 1.6, 3.4), (1.9, .08, 2.2, 4.8), (3.6, .2, 2.4, 2.8), (1.2, .3, 2.8, 2.95))]


@patch("247401266", "ulica Portowa", "2024-09", "the front, looked at again: a cube of two full floors under a low roof, not a house with its gable to the street; ivory plaster, a wide white three-light window on each floor, the upper one with a balcony door in a yellow recess, a loggia on the left with geraniums, a thin brown ledge over the ground floor; the dish is left out")
def portowa60(p):
    white, brown, yellow, ivory = "#f3f2ec", "#7d5a48", "#d3b574", "#f0e8cf"
    front = ((0, 0), (11.35, 0))
    without(p, lambda q: not q.get("shape") and q["rect_m"][2] > -1.35)
    p.update(eave_m=8.45, plinth_m=1.0, storeys=[], annexes=[dict(rect_m=[-1, 1.35, -1, 6.1], height_m=.05, color="#a8a296", top="#a8a296"), dict(rect_m=[-1, 12.4, 7.9, 13.7], height_m=4.35, color=ivory, top="#8b5c4e")])
    p["roof"] = dict(p["roof"], overhang_m=.3, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.5, rect_m=[1.35, 11.35, 0, 7.9])])
    p["chimneys"] = [dict(t_m=4.4, d_m=3.6, top_m=10.2, size_m=[1.1, .6])]
    b = [w for c in (3.0, 7.0) for line, y in ((((11.35, 7.9), (1.35, 7.9)), 5.6), (((11.35, 12.7), (0, 12.7)), 1.6)) for w in window(line, c, 1.4, y, y + 1.4, white, 2, out=.06)]     # the yard side by guess
    b += [on(front, 6.7, 10.75, 4.55, 7.15, yellow, out=.02), on(front, 1.37, 5.9, 1.0, 4.15, yellow, out=.02), on(front, .6, 11.4, 4.2, 4.42, brown, out=.5, near=0)]
    b += window(front, 4.05, 1.8, 5.2, 6.65, white, 2, sill=brown) + window(front, 8.95, 1.55, 5.1, 6.6, white, 2, sill=None) + leaf(front, 7.8, .75, 2.1, white, base=4.5, glass=GLASS)
    b += window(front, 8.45, 2.65, 2.05, 3.7, white, 3, sill=brown) + window(front, 4.15, 1.6, 2.1, 3.55, white, 2, sill=brown)
    b += [slab(3.0 + .32 * k, 3.36 + .32 * k, -.38, -.08, 2.0, 2.4, ("#c0463c", "#678847", "#c9604c")[k % 3], shape="bush") for k in range(7)]
    b += [on(front, 1.75 + .3 * k, 2.05 + .3 * k, -.2, 1.05 - .17 * abs(6 - k) if k < 6 else 1.05, "#a5755f", out=1.05, near=0) for k in range(11)]
    return b


@patch("1085184676", "ulica Kościelna", "2024-09", "the gable with the address is the left one, blank and white, without the windows drawn there before; the right side has balconies with grey panels on both upper floors, as the front has")
def koscielna10(p):
    without(p, lambda q: 1.0 < q["rect_m"][0] and q["rect_m"][1] < 1.45 and q["rect_m"][3] < 10.2 and q["rect_m"][3] - q["rect_m"][2] < 2.2)
    p["lettering"] = [dict(q, side="left", at_m=3.4, height_m=.4, color="#7d8082") for q in p["lettering"]]
    p["paint"] = [q for q in p["paint"] if q["side"] != "right"]
    wall, end = ((1.2, 10), (1.2, .2)), ((18.4, 3.9), (18.4, 10))
    b = [on(wall, 4.35, 8.95, 5.65, 6.45, "#c3c5c5", out=.02, near=-.05)]
    for y in (3.15, 6.0):
        b += [on(end, .6, 2.0, y + .05, y + 2.25, "#f0efeb", out=.05), on(end, .7, 1.25, y + .15, y + 2.15, GLASS, out=.065, near=.02), on(end, 1.35, 1.9, y + .15, y + 2.15, GLASS, out=.065, near=.02)]
        b += [on(end, .1, 3.6, y - .15, y, "#d5d5d2", out=1.3, near=-.05), on(end, .1, 3.6, y + .1, y + 1.0, "#a9abab", out=1.28, near=1.22), on(end, .1, .16, y + .1, y + 1.0, "#a9abab", out=1.22, near=0), on(end, 3.54, 3.6, y + .1, y + 1.0, "#a9abab", out=1.22, near=0)]
    return b


for _way, _where, _date, _seen in (
        ("250115298", "ulica Zygmuntowska", "2024-09", "the south-eastern gable, looked at: really blank, pale plaster"),
        ("250115285", "ulica Zygmuntowska", "2024-08", "the south-eastern gable, looked at: really blank, bare brick"),
        ("629977960", "ulica Obrońców Westerplatte", "2024-08", "the wall to the main road, looked at: really blank"),
        ("439567135", "ulica Wojska Polskiego", "2024-09", "the two walls to the street, looked at: blank white blocks"),
        ("245796325", "ulica Mickiewicza", "2024-09", "the side to the crossing, looked at: grey level boards with an air conditioner and no window"),
        ("250105356", "ulica Zygmuntowska", "2024-08", "looked at: ribbed sheet without an opening on the side to the street"),
        ("439594731", "ulica Waryńskiego", "2024-09", "the long north-western side, looked at: no window in it"),
        ("237779789", "ulica Brzostowskiego", "2026-05", "the end to the crossing, looked at: a blank gable hung with boards, which are left out"),
        ("439610499", "ulica Rajgrodzka", "2024-09", "looked at: a blank old wall, patched and whitewashed"),
        ("247029927", "ulica Nowomiejska", "2024-08", "the south-western gable, looked at: really blank, white plaster"),
        ("440050079", "ulica Słowackiego", "2024-08", "looked at over the fence: a blank grey wall with a wavy top, as drawn"),
        ("247013871", "ulica Nowomiejska", "2024-08", "the south-eastern side, looked at beside a spruce: level boards, no window seen"),
        ("377719074", "ulica Młodości", "2024-09", "the side next to no. 26, looked at: really blank"),
        ("439609617", "ulica Wiśniowa", "2024-08", "the long side, looked at over the hedge: blank red plaster under the silver roof"),
        ("245272610", "aleja Wyszyńskiego", "2024-08", "the end behind the trees, looked at: blank but for a small opening near the top")):
    blank(_way, _where, _date, _seen)


def before(m):
    """The store at Kościuszki in the old view: the glazed door of the laundry is of our time, so a timber door stands in its place."""
    kept = []
    for b in m["params"]["blocks"]:
        s = [q[0] for q in b.get("outline_m") or []] if b.get("shape") == "panel" else []
        if s and 5.3 < min(s) and max(s) < 7.1 and b["from_m"] > .3 and b["to_m"] < 2.8:
            if max(s) - min(s) < 1.5:                                 # its panes
                continue
            b = dict(b, color="#6a4a36", top="#6a4a36", pattern="timber_upright")
        kept.append(b)
    m["params"] = dict(m["params"], blocks=kept)
    m["evidence"] = "In the old view its door is a timber one, by guess. " + m["evidence"]


def apply(entries):
    """Add the patches to the entries, with their source and what was seen."""
    done = 0
    for e in entries:
        way = e["target"].removeprefix("building-").removeprefix("osm-way-")
        if way not in PATCHES:
            continue
        f, where, date, seen = PATCHES[way]
        p = e["params"]
        new = mellow(f(p))                                            # a patch may take old blocks away first
        p["blocks"] = [*(p.get("blocks") or []), *new]
        year, month = date.split("-")
        e["evidence"] += f" Looked at again from {where}, {month}/{year}: {seen}."
        e["sources"] = [*e["sources"], view(where, date)]
        done += 1
    return done
