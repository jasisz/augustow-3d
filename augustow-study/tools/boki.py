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
