"""Walls beside streets and crossings that were drawn blank, looked at again in Street View wall by wall and given their real openings and
materials, or found to be really blank and marked so. Each patch adds to an entry written elsewhere: it is applied after the
streets, in the frame of that entry (t along its front, d into the plot; a wall is named by two points, the left one first as
seen from outside). Openings were measured from cameras fitted to the mapped corners, good to about 0.3 m."""
from market import mellow
from schematy8 import slab, view
from schematy11 import on
from schematy12 import wedge
from schematy13 import face
from wojska_rogi import FOOT, PALE, glazed, pavilion_front, turned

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
blank("250102553", "ulica Żabia", "2024-09", "the south-eastern wall, looked at: really blank, only boards hang on it and are left out")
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


@patch("244877272", "ulica Kościelna", "2024-09", "the north-eastern gable, looked at: really blank, in smooth grey plaster while the front is brick; no lean-to stands against it")
def koscielna12(p):
    p["blocks"] = [b for b in p["blocks"] if b["rect_m"][0] < 13.9]   # a lean-to that does not stand there
    return coat(((14.0, 0), (14.0, 14.0)), 14.0, 8.4, 13.2, "#b3b1ac", out=.05)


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


def apply(entries):
    """Add the patches to the entries, with their source and what was seen."""
    done = 0
    for e in entries:
        way = e["target"].rsplit("-", 1)[-1]
        if way not in PATCHES or not e["target"].startswith("building-osm-way-"):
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
