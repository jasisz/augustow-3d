"""The estate on ulica Obrońców Westerplatte and ulica Majora Sucharskiego: slabs of the eighties with painted ends, white blocks of the nineties with loggias, the red-roofed blocks on the main road and the swimming pool.
Read off Street View of July 2012, October 2023, August to September 2024 and May 2026."""
from math import cos, pi, sin

from market import dates as _dates

VIEW = {"name": "Google Street View, ulica Obrońców Westerplatte and Sucharskiego, July 2012, October 2023 and September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
_SLAB, _WHITE, _RED = (1980, 1990, "block of prefabricated slabs"), (1990, 2002, "white block with loggias"), (2000, 2011, "block with a red mansard")
DATES = {"217424503": _SLAB, "217424533": _SLAB, "217424496": _SLAB, "217424452": _SLAB, "217424521": _SLAB, "217424473": _WHITE, "245272740": _WHITE, "245272768": _WHITE, "245272769": _WHITE, "245272700": _WHITE,
         "245272732": (1995, 2006, "white block with bowed bays"), "245272715": (1995, 2006, "block over garages"), "245272635": (1995, 2006, "block over garages"), "246137953": _RED, "246137954": _RED, "246137680": _RED,
         "217424522": (1992, 2004, "row of shops"), "629977976": (1992, 2004, "row of shops"), "246134064": (1995, 2008, "house with offices"), "244224116": (1997, 2004, "swimming pool"),
         "217424481": _SLAB, "217424468": _SLAB, "232511169": _SLAB, "237779789": (1995, 2008, "long house under a pitched roof"), "1107489516": (1995, 2010, "chemist's with a tapering plan"), "237779697": (1992, 2010, "unfinished shell of blocks"),
         "237779615": (1990, 2002, "corner shop under a mansard of sheet"), "237779790": (1992, 2005, "tall gabled house"), "439564827": (1992, 2005, "annex"), "439564953": (1992, 2005, "gabled house with surgeries"), "237779587": (2000, 2012, "office with a bowed end")}
PALE, RED, GLASS = "#f0efeb", "#a8433a", "#4a555b"


def dates():
    return _dates(DATES)


def entries(h):
    import today
    from market import mellow
    E, add, pane, leaf, stack, many, balcony, levels, place, face, disc, gable_mark, put = today._blocks(h, "ul. Obrońców Westerplatte and Sucharskiego, Augustów")
    plate = put.plate
    tail = " The order of the cells follows the pictures where the wall was seen and is drawn regularly elsewhere."

    # --- helpers
    def paint(o, side, line, *fields):
        for a, b, low, high, color, *out in fields:
            o.box(side, line, a, b, 0, out[0] if out else 0.02, low, high, color)

    def outwards(side, line, out):
        return line - out if side in ("front", "left") else line + out

    def stair(o, side, line, a, b, high, wall, frame=PALE, twin=False, porch=None, door="#6a3a30", strip=True, cover=None, deep=1.6, step=None):
        """A stairwell read off the outline: a painted strip with its landing windows and a porch `deep` metres out."""
        m, foot, n, rise = (a + b) / 2, high["foot"], high["n"], high["step"]
        if strip:
            o.box(side, line, a - .1, b + .1, 0, .035, .2, high["top"] - .05, wall)
        for k in range(n - 1):
            y = foot + rise * (k + .5) + (.35 if twin else .65)
            for c, w, t in ((m - .62, .33, 1.25), (m + .62, .33, 1.25)) if twin else ((m, .6, .62),):
                pane(o, side, line, c - w, c + w, y, y + t, frame, panes=1, out=.09)
        if porch:
            o.box(side, line, a - .1, b + .1, 0, deep, -.5, 2.7, porch)
            o.box(side, line, a - .35, b + .35, 0, deep + .35, 2.7, 2.95, cover or "#5a4a40")
            leaf(o, side, outwards(side, line, deep), m, 1.3, .3, 2.35, door, "#4a3a34", steps=2)
        else:
            leaf(o, side, line, m, 1.4, .35, 2.4, door, "#4a3a34", steps=2)

    def garages(o, side, line, a, b, n, color="#5f4a40", sheet=None, top=2.1):
        w = (b - a) / n
        for k in range(n):
            c = a + w * (k + .5)
            o.box(side, line, c - w / 2 + .25, c + w / 2 - .25, 0, .06, -.1, top, color)
            for i in range(1, 6):
                o.box(side, line, c - w / 2 + .25, c + w / 2 - .25, .06, .08, top * i / 6, top * i / 6 + .03, "#4a3a32")
        if sheet:
            for i in range(4):
                o.box(side, line, a, b, 0, .95 - .22 * i, top + .12 + .16 * i, top + .32 + .16 * i, sheet)

    def light(o, side, line, at, width, f0, f1, low, top, lean=1.5):
        """A roof window lying on a mansard slope, from f0 to f1 of its height."""
        far = lambda f: .75 - (.65 + lean) * f  # noqa: E731
        for grow, lift, color in ((.08, .08, "#6a5a54"), (0, .14, "#5a6a74")):
            ends = [(outwards(side, line, far(f)), low + (top - low) * f + lift) for f in (f0 - grow / 3, f1 + grow / 3)]
            ends.sort()
            a, b = at - width / 2 - grow, at + width / 2 + grow
            (p, y0), (q, y1) = ends
            lo, hi = min(y0, y1), max(y0, y1) + .06
            o.block(*((a, b, p, q) if side in ("front", "back") else (p, q, a, b)), lo, hi, color)
            o.j.blocks[-1].update(shape="loft", axis="d" if side in ("front", "back") else "t", ends_m=[[a, b, y0, y0 + .06], [a, b, y1, y1 + .06]], caps=[True, True])

    def dormer(o, side, line, at, width, low, eave, peak, wall, tile, deep=2.4, out=.1, window=True):
        """A gabled dormer, or a gablet that carries the wall up through the eaves."""
        a, b = at - width / 2, at + width / 2
        p, q = sorted((outwards(side, line, out), outwards(side, line, -deep)))
        front = side in ("front", "back")
        rect = (a, b, p, q) if front else (p, q, a, b)
        o.block(*rect, low, eave, wall)
        o.roof("gable", "perpendicular" if front else "parallel", rect, eave, peak, .22, color=tile, gable=wall, verge_m=.18)
        if window:
            c = min(.62, width / 2 - .3)
            pane(o, side, outwards(side, line, out), at - c, at + c, max(low + .5, eave - 1.35), eave + .1, PALE, panes=1)

    def block(way, name, anchor, parts, faces, look, measured, seen, age, more=None, stacks=(), mansards=None, sheet=None, turn=None):
        o = put(way, name, anchor, parts, faces, look, measured, seen + tail, age, more, stacks=stacks)
        params = E[-1]["params"]
        for k, (top, rise, lean, *sides) in (mansards or {}).items():
            params["bodies"][k].update(height_m=top, mansard_m=rise, mansard_in_m=lean, mansard_sides=sides)
            t0, t1, d0, d1, high = parts[k]                                             # the eaves board runs only under the slopes
            edge = [round(v, 2) for v in (t0 - .12, t1 + .12, d0 - .12, d1 + .12)]
            for b in params["blocks"]:
                if b["from_m"] == high["top"] and [round(v, 2) for v in b["rect_m"]] == edge:
                    b["rect_m"] = [a if side in sides else a + turn_in for a, side, turn_in in zip(b["rect_m"], ("left", "right", "front", "back"), (.3, -.3, .3, -.3))]
        if sheet:
            params["colors"]["sheet"] = sheet
        if turn:
            params["frame_turn_deg"] = turn
        return o

    def crown(o, side, line, a, b, low, rise, color, deep=1.3):
        """The round head of a bay."""
        n, c, r = 14, (a + b) / 2, (b - a) / 2
        for k in range(n):
            s, e = -1 + 2 * k / n, -1 + 2 * (k + 1) / n
            m = (s + e) / 2
            o.box(side, line, c + r * s, c + r * e, -deep, .04, low - .05, low + rise * (1 - m * m) ** .5, color)

    prefab = "1980s block of prefabricated slabs by its shape, insulated and painted after 2005."
    sand, sage, brick = "#dcc596", "#aeb49c", "#8f4f40"

    # --- Westerplatte 1
    H = levels(16.0, n=5, step=2.82, foot=1.35)
    wells = ((5.2, 7.9), (18.6, 21.3), (32.4, 35.1))

    def one(o):
        o.box("right", 10, 0, 40.9, 0, .012, 1.3, 15.95, "#d5d6c2")
        for a, b in ((0, 5.1), (8, 18.5), (21.4, 32.3), (35.2, 40.9)):
            for k in range(1, 5):
                o.box("right", 10, a, b, 0, .03, H["foot"] + 2.82 * k + .55, H["foot"] + 2.82 * k + 2.35, "#e2c48e")
        for a, b in wells:
            stair(o, "right", 10, a, b, H, "#b7bca4", porch="#e0d79f", cover="#5a4038", deep=1.7, door="#8a3f30")
        paint(o, "front", 0, (0, 10, 1.3, 15.95, sand), (6.1, 8.3, 1.3, 15.95, sage, .03), (0, 10, 7.2, 9.3, sage, .04))
        paint(o, "back", 40.9, (0, 10, 7.2, 9.1, sage))
        for side, line in (("front", 0), ("back", 40.9)):
            o.text(side, line, 5, 7.95, .58, "OBR. WESTERPLATTE 1", "#4a4a44", out=.08)
    look = dict(wall="#ece9de", plinth=brick, rails=["#d9d4c4", "#8a8478", "#c9b56a", "#e4dfd0", "#9a6a50"], slab="#b9b4a8", colors=["#e0b25a", "#ece9de"], deep=1.1, glazed=5)
    sun = "W L:0 W B:0 W W B:0 W W B:0 W P W"
    north = [("right", 10, 0, 5.2, "W w", 0), ("right", 10, 7.9, 18.6, "w W W w", 0), ("right", 10, 21.3, 32.4, "w W W w", 0), ("right", 10, 35.1, 40.9, "w W", 0)]
    tops = [(5, t, 16.2) for t in (6.5, 14, 20, 28, 34)]
    block(217424503, "Blok, ul. Obrońców Westerplatte 1", [22.9900308, 53.8360038], [(0, 10, 0, 40.9, H)], [("left", 0, 0, 40.9, sun, 0), *north], look, "10 x 40.9 m, 16 m to the flat roof.",
          "five storeys: towards the yard pale green with yellow bands between the windows and little yellow porches, towards the main road white with yellow loggias, the end wall sand and sage with the address painted across it.", prefab, one, stacks=tops)

    # --- Westerplatte 3
    salmon, ash = "#d27a68", "#bcbcbc"

    def three(o):
        o.box("right", 10.5, 0, 41, 0, .012, 1.3, 15.95, "#ddd8c0")
        for a, b in wells:
            stair(o, "right", 10.5, a, b, H, "#c3c3bd", porch="#e0cf8a", cover="#5a4038", deep=1.5, door="#5f3028")
        paint(o, "front", 0, (0, 10.5, 1.3, 15.95, "#dcd5c2"), (1.0, 2.9, 12.2, 14.2, salmon, .03), (4.3, 6.2, 12.2, 14.2, "#ece4d4", .03), (7.4, 9.3, 12.2, 14.2, salmon, .03), (2.6, 4.5, 4.2, 6.0, "#ece4d4", .03), (6.0, 7.9, 4.2, 6.0, salmon, .03), (1.0, 2.6, 1.6, 3.2, salmon, .03))
        o.text("front", 0, 5.2, 8.6, .58, "OBR. WESTERPLATTE 3", "#5a5450", out=.08)
        for t in (36.2, 38.6):
            pane(o, "right", 15.6, t - .75, t + .75, .5, 2.1, "#3a3a3a", panes=4)
    L3 = dict(look, plinth="#7a7670", colors=["#e6b8a4", "#ece9de"], accent=[salmon, ash], beside=.95, rails=["#e4dfd0", "#8a8478", "#d9d4c4", "#5a7fa8", "#b9b4a8"])
    low3 = dict(top=2.9, n=1, step=2.6, foot=.3)
    faces = [(s, 10.5, a, b, spec.replace("W", "W+"), p) for s, _, a, b, spec, p in north]
    faces[-1] = ("right", 10.5, 35.1, 41, "w W+", 0, dict())
    block(217424533, "Blok, ul. Obrońców Westerplatte 3", [22.9901536, 53.8362921], [(0, 10.5, 0, 41, H), (10.5, 15.6, 34.9, 40.6, low3)], [("left", 0, 0, 41, "W P W B W W B W W B W P W", 0), *faces], L3, "10.5 x 41 m, 16 m to the flat roof, with a flat-roofed store at one corner.",
          "five storeys in beige with fields of salmon and grey beside the windows, yellow porches on posts; the end wall carries scattered squares and the address, white loggias look south.", prefab, three, stacks=tops)

    # --- Westerplatte 5
    brown, steel = "#8f7468", "#9aa2ac"
    wells5 = ((5.3, 8.1), (19.2, 22.0), (33.1, 35.9))

    def five(o):
        for a, b in wells5:
            stair(o, "front", 0, a, b, H, brown, porch="#b9bcbe", cover="#5f4a42", deep=1.9, door="#5a3a30")
        for a, b, floor in ((.3, 5.1, 2), (8.3, 13.5, 4), (13.7, 19.0, 1), (22.2, 30.2, 2), (27.6, 32.9, 4), (36.1, 41.0, 3), (22.2, 27.3, 0), (36.1, 41, 0)):
            if floor:
                y = 1.35 + 2.82 * floor
                o.box("front", 0, a, b, 0, .018, y + .5, y + 2.65, steel)
        paint(o, "left", 0, (0, 10.6, 1.3, 15.95, "#cdb684"), (3.2, 9.2, 11.2, 14.6, "#9fabbb", .03), (0.6, 4.4, 4.6, 12.4, "#9fabbb", .03), (1.4, 9.4, 11.6, 13.0, "#bf6a48", .045), (3.8, 7.2, 6.0, 10.9, "#bf6a48", .045), (0, 10.6, 15.0, 15.95, "#bf6a48", .05))
        o.text("left", 0, 5.4, 12.0, .62, "Obr. Westerplatte 5".upper(), "#efe6d0", out=.08)
    block(217424496, "Blok, ul. Obrońców Westerplatte 5", [22.9903033, 53.8364371], [(0, 41.3, 0, 10.6, H)],
          [("front", 0, 0, 5.3, "W W", 0), ("front", 0, 8.1, 19.2, "W W W W", 0), ("front", 0, 22.0, 33.1, "W W W W", 0), ("front", 0, 35.9, 41.3, "W W", 0), ("back", 10.6, 0, 41.3, "W P W B W W B W W B W P W", 0)],
          dict(look, wall="#e8e0cc", plinth="#83473c", frame="#f0efeb", colors=["#d9cdb0", "#e8e0cc"], rails=["#e4dfd0", "#8a8478", "#bf6a48", "#d9d4c4", "#7f8ea0"]), "41.3 x 10.6 m, 16 m to the flat roof.",
          "five storeys in cream with brown strips on the stairs and steel-blue fields that join neighbouring windows; the end wall is ochre, blue and brick red with the address.", prefab, five, stacks=[(t, 5.3, 16.2) for t in (6.5, 14, 21, 28, 35)])

    # --- Westerplatte 7
    def seven(o):
        o.box("left", 0, 0, 46.3, 0, .012, 1.3, 15.85, "#ddd0a4")
        for a, b in ((6.0, 8.8), (21.8, 24.6), (37.6, 40.4)):
            stair(o, "left", 0, a, b, H7, "#8fa6c4", porch="#c9ccd0", cover="#5a5450", deep=1.5)
        for a, b in ((0, 5.9), (8.9, 21.7), (24.7, 37.5), (40.5, 46.3)):
            for k in (1, 3):
                o.box("left", 0, a, b, 0, .02, 1.3 + 2.82 * k + .6, 1.3 + 2.82 * k + 2.4, "#b9c4d2")
        paint(o, "front", 0, (0, 10, 1.3, 15.85, "#d8c8a0"), (0, 10, 1.3, 3.7, "#b3b3ae", .03))
        for k, t in enumerate((.6, 2.9, 5.2, 7.5)):
            o.box("front", 0, t, t + 1.7, 0, .04, 4.4, 6.1, "#3f74b8")
            if k % 2:
                o.box("front", 0, t + .2, t + 1.2, 0, .04, 8.2, 9.2, "#9fb6d2")
            else:
                o.box("front", 0, t + .3, t + 1.9, 0, .04, 10.8, 12.4, "#b4c6da")
    H7 = levels(15.9, n=5, step=2.82, foot=1.3)
    block(217424452, "Blok, ul. Obrońców Westerplatte 7", [22.9900296, 53.835998], [(0, 10, 0, 46.3, H7)], [("right", 10, 0, 46.3, "W P W B W W B W W B W W B W P W", 0), ("left", 0, 0, 6, "w W", 0), ("left", 0, 8.8, 21.8, "w W W W w", 0), ("left", 0, 24.6, 37.6, "w W W W w", 0), ("left", 0, 40.4, 46.3, "W w", 0)],
          dict(look, wall="#e9e7e0", plinth="#6f6d6a", colors=["#dcd6c6", "#e9e7e0"], rails=["#d9d6cc", "#a8a8a4", "#8a8478", "#e4e0d6"]), "10 x 46.3 m, 15.9 m to the flat roof.",
          "five storeys in beige, its end wall dotted with blue squares; in September 2024 it stood in scaffolding and the south side was being clad in white.", prefab, seven, stacks=[(5, t, 16.1) for t in (7, 15, 23, 31, 39)])

    # --- the row of shops, Westerplatte 7a and 7b: gablets with clipped heads over arches
    ochre, pantile = "#c99a56", "#a4503c"

    def shops(o, side, line, a, b, n):
        w = (b - a) / n
        for k in range(n):
            c = a + w * (k + .5)
            tone = "#ead9a8" if k % 2 else "#efe8d4"
            o.box(side, line, c - w * .36, c + w * .36, -1.6, .25, -.5, 7.0, tone)
            o.shape(side, line, [(c - w * .36, 6.9), (c + w * .36, 6.9), (c + w * .36, 7.3), (c + w * .14, 8.35), (c - w * .14, 8.35), (c - w * .36, 7.3)], tone, out=.25, rows=8, back=-1.6)
            o.shape(side, line, [(c - w * .4, 7.28), (c - w * .36, 7.2), (c - w * .14, 8.3), (c + w * .14, 8.3), (c + w * .36, 7.2), (c + w * .4, 7.28), (c + w * .16, 8.48), (c - w * .16, 8.48)], pantile, out=.33, rows=8, back=-1.6)
            line2 = outwards(side, line, .25)
            pane(o, side, line2, c - .55, c + .55, 4.5, 6.2, PALE)
            for s in (-1, 1):
                o.box(side, line2, c + s * w * .33 - .14, c + s * w * .33 + .14, 0, .12, -.5, 2.6, ochre)
            for i in range(10):
                q, r = pi * i / 10, pi * (i + 1) / 10
                x, y = c - w * .33 * cos((q + r) / 2), 2.5 + .75 * sin((q + r) / 2)
                o.box(side, line2, x - .2, x + .2, 0, .12, y - .12, y + .12, ochre)
            pane(o, side, line2, c - .6, c + .6, .7, 2.5, PALE, panes=2)
            if k % 3 == 1:
                leaf(o, side, line2, c, 1.0, .15, 2.3, "#5f4a40", steps=1)
            o.box(side, line, c - w / 2 - .04, c - w / 2 + .04, 0, .12, 0, 5.8, "#7a4a3a")
    for way, anchor, w, d, long in ((217424522, [22.9899809, 53.8357692], 10.0, 11.3, "perpendicular"), (629977976, [22.9904113, 53.8355343], 12.1, 10.0, "parallel")):
        o = today._School(h)
        o.body(0, w, 0, d, 6.0, plinth_m=.4)
        end = "front" if way == 217424522 else "right"
        o.roof("gable", long, (0, w, 0, d), 6.0, 9.2, .3, color=pantile, gable="#b9ae90", verge_m=.12)
        if way == 217424522:
            shops(o, "right", w, 0, d, 4)
            shops(o, "left", 0, 0, d, 4)
            o.box("front", 0, 1.9, 2.4, 0, .12, 0, 7.4, "#8f7a66")
            o.box("front", 0, 7.6, 8.1, 0, .12, 0, 7.4, "#8f7a66")
            o.shape("front", 0, [(3.4, 6.5), (6.6, 6.5), (6.6, 7.6), (5, 8.5), (3.4, 7.6)], "#8f6f60", out=.05, rows=10)
            many(o, "front", 0, (1.0, 4.2, 5.8, 9.0), 1.05, (4.2,), 1.5)
            many(o, "front", 0, (1.1, 3.0, 7.0, 8.9), 1.3, (.8,), 1.7)
            leaf(o, "front", 0, 5, 1.6, .6, 2.8, "#5f4a44", steps=3)
        else:
            shops(o, "front", 0, 0, w, 4)
            shops(o, "back", d, 0, w, 4)
            many(o, "right", w, (3, 7), 1.0, (4.2,), 1.4)
            for k in range(7):                                                          # solar panels on the south slope
                for r in range(2):
                    y0, d0 = 6.35 + 1.15 * r, .45 + 1.8 * r
                    o.block(1.2 + 1.45 * k, 2.55 + 1.45 * k, d0 + .3, d0 + 1.9, y0, y0 + 1.1, "#26303c")
                    o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[1.2 + 1.45 * k, 2.55 + 1.45 * k, 6.0 + .64 * (d0 + .3) + .12, 6.0 + .64 * (d0 + .3) + .18], [1.2 + 1.45 * k, 2.55 + 1.45 * k, 6.0 + .64 * (d0 + 1.9) + .12, 6.0 + .64 * (d0 + 1.9) + .18]], caps=[True, True])
        stack(o, w * .5 if way == 217424522 else 2.0, d * .5 if way != 217424522 else 8.5, 8.4, 10.1, (.9, .6), "#c9b48a")
        add(o, way, "Rząd sklepów ze szczycikami, ul. Obrońców Westerplatte " + ("7b" if way == 217424522 else "7a"), anchor, [[-.3 if way == 217424522 else 0, w + (.3 if way == 217424522 else 0), 0 if way == 217424522 else -.3, d if way == 217424522 else d + .3]],
            dict(wall="#b9ae90" if way == 217424522 else "#e6dcc0", roof=pantile, plinth="#8a7f70"), f"{w} x {d} m, 6 m to the eaves and 9.2 m to the ridge.",
            "one half of a low row: wall dormers with clipped heads, cream and yellow in turn, arches of ochre plaster over the shop windows, red tiles. The signs are left out; the side away from the road is drawn like the one that was seen.", "1990s by its shape.", base=.2)

    # --- Westerplatte 9
    maroon, rust = "#5f3436", "#bf6f58"
    H9 = levels(16.1, n=5, step=2.82, foot=1.45)
    strips = dict(strip=(2.3, rust), gabled=("#6a3a36", "#6f4240"), frame="#6a4a40", rim="#553a3a")

    def ribs(o, side, line, places, top):
        for c in places:
            for s in (-1.35, 1.35):
                o.box(side, line, c + s - .16, c + s + .16, 0, .45, 1.4, top + .3, "#eae6dc")
            o.box(side, line, c - 1.5, c + 1.5, 0, .7, top, top + .45, "#553a3a")
    block(217424473, "Blok, ul. Obrońców Westerplatte 9", [22.9904322, 53.8365813], [(2.1, 12.35, 0, 50.7, H9), (0, 2.1, 0, 4.0, H9), (0, 2.1, 45.5, 50.7, H9)],
          [("left", 2.1, 4.0, 45.5, "S W W W W S W W W W S W W W W S", 0, strips), ("left", 0, 0, 4, "W", 1, strips), ("left", 0, 45.5, 50.7, "W", 2, strips), ("front", 0, 0, 12.35, ". W _ _ _ _", 0, strips),
           ("right", 12.35, 0, 8.4, "W W W", 0), ("right", 12.35, 8.4, 42.2, "N W W N W W N W W N", 0), ("right", 12.35, 42.2, 50.7, "W W W", 0), ("back", 50.7, 0, 12.35, "_ _ W _ _ _", 0)],
          dict(wall="#eae6dc", plinth=maroon, rails=["#a8604e", "#8a4f40", "#b5705c", "#6f4a3c"], slab="#b9b0a4", colors=["#c98068"], inner="#c98a74", fin="#eae6dc", frame="#efece4", rim="#553a3a", bay=1.0), "13.4 x 50.7 m, 16.1 m to the edge of the roof.",
          "five storeys in white between dark red base and dark sheet edge, rust-coloured strips on the stairs framed by white ribs, brown windows, rowans and a tall thuja before it; stepped balconies in wood brown on the other side.", "1990s by its shape.",
          lambda o: ribs(o, "left", 2.1, [4 + 41.5 * (k * 5 + .5) / 16 for k in range(4)], 16.1), stacks=[(7, t, 16.3) for t in (6, 17, 27, 37, 46)])

    # --- Westerplatte 11 and 13: garages under red sheet in the yard, a red mansard between the stacks of balconies on the road
    cream, lemon = "#ebe7da", "#eadfae"
    HR = levels(17.4, n=5, step=2.82, foot=2.75)
    HM = dict(HR, top=14.65, n=4)
    road = dict(wall=cream, plinth="#cdc6bc", rails=["#ece9e2", "#e6e2d8", "#ece9e2"], cap="#8a5040", slab="#a86a50", fin="#ece3c4", colors=[lemon, cream], rim=RED, bay=1.2, frame="#efeeea", jamb=.1, deep=1.1)
    yard = dict(wall=lemon)

    def court(o, side, line, places, high, doors):
        for a, b in places:
            m = (a + b) / 2
            stair(o, side, line, a, b, high, "#e2d49c", porch=None, strip=True)
            for s in (a + .1, b - .1):
                o.box(side, line, s - .05, s + .05, .03, .1, 3.2, high["top"] - 1.2, "#c9a35a")
            o.box(side, line, a, b, 0, 2.0, -.5, 3.2, "#ece3c4")
            front = outwards(side, line, 2.0)
            rect = (a, b, *sorted((line, front))) if side in ("front", "back") else (*sorted((line, front)), a, b)
            o.roof("gable", "perpendicular" if side in ("front", "back") else "parallel", rect, 3.2, 4.2, .35, color=RED, gable="#ece3c4", verge_m=.3)
            leaf(o, side, front, m, 1.2, 1.0, 3.0, "#e9e7e0", "#c9c5bc", steps=4)
            for k in (0, 1):
                light(o, side, line, m - .6 + 1.2 * k, .9, .2, .75, high["top"] - 2.2, high["top"], .6)
        for a, b, n in doors:
            garages(o, side, line, a, b, n, "#5f4238", RED)

    def lights(o, side, line, a, b, n, size=1.25):
        for k in range(n):
            light(o, side, line, a + (b - a) * (k + .5) / n, size, .28, .74, 14.65, 17.4)

    def eleven(o):
        paint(o, "back", 11.6, (12, 37.1, 2.7, 17.3, lemon, .015))
        paint(o, "right", 12, (11.6, 43, 2.7, 17.3, lemon, .015))
        court(o, "back", 11.6, [(27.2, 30.5)], HR, [(13.5, 26.6, 4), (31.2, 36.6, 2)])
        court(o, "right", 12, [(21.2, 24.5), (36.1, 39.5)], HR, [(13.2, 20.6, 2), (25.2, 35.4, 3)])
        lights(o, "front", .8, 6.2, 11.6, 3)
        lights(o, "front", .8, 21.3, 26.8, 3)
        lights(o, "left", 0, 13.2, 19.8, 3)
        lights(o, "left", 0, 28.2, 34.8, 3)
        o.text("right", 37.1, 6.2, 13.2, .6, "OBR. WESTERPLATTE 11", "#8a5a40", out=.06)
    parts = [(0, 6, .8, 11.6, HR), (6, 11.8, .8, 11.6, HM), (11.8, 21.1, .8, 11.6, HR), (21.1, 27, .8, 11.6, HM), (27, 37.1, .8, 11.6, HR),
             (0, 12, 11.6, 13, HR), (0, 12, 13, 20, HM), (0, 12, 20, 28, HR), (0, 12, 28, 35, HM), (0, 12, 35, 43, HR)]
    plain = dict(rim=RED)
    block(246137953, "Blok z czerwonym dachem, ul. Obrońców Westerplatte 11", [22.9911802, 53.8354738], parts,
          [("front", .8, 0, 6, "l . W", 0, dict(rails=["#a8604e", "#8a4f40"], slab="#b5654a")), ("front", .8, 6, 11.8, "W W", 1), ("front", .8, 11.8, 21.1, "n W:0 W:0 n", 2), ("front", .8, 21.1, 27, "W W", 3), ("front", .8, 27, 37.1, "W N", 4),
           ("left", 0, .8, 13, "n W W n", 5), ("left", 0, 13, 20, "W W", 6), ("left", 0, 20, 28, "n W n", 7), ("left", 0, 28, 35, "W W", 8), ("left", 0, 35, 43, "n W .", 9),
           ("back", 11.6, 12, 27.2, "W W W W W", 4, plain), ("back", 11.6, 30.5, 37.1, "W W", 4, plain), ("right", 12, 12.5, 21.2, "W W W", 5, plain), ("right", 12, 24.5, 36.1, "W W W W", 5, plain), ("right", 12, 39.5, 43, "W", 5, plain)],
          road, "two wings, 37 x 11 m and 12 x 43 m, 17.4 m to the edge of the roof.", "white and yellow, stacks of balconies with white boards and cream heads, a red sheet mansard full of roof windows between them; in the yard pale yellow over a row of garages under red sheet, porches with red gables. The address is drawn on the end wall.",
          "2000s by its shape.", eleven, mansards={k: (17.4, 2.75, 1.5, *s) for k, s in ((1, ("front",)), (3, ("front",)), (6, ("left",)), (8, ("left",)))}, sheet=RED)

    def thirteen(o):
        paint(o, "back", 11.5, (0, 38.2, 2.7, 17.3, lemon, .015))
        paint(o, "left", 38.2, (11.5, 22.6, 2.7, 17.3, lemon, .015))
        court(o, "back", 11.5, [(6.5, 9.7), (20.5, 23.7), (33.2, 36.4)], HR, [(.5, 6, 2), (10.4, 19.8, 3), (24.4, 32.6, 3)])
        for side, line, a, b in (("left", 38.2, 12.5, 22.6), ("back", 22.6, 38.2, 48.4)):
            o.box(side, line, a, b, 0, .05, .2, 4.1, "#cf8f55")
            for k in range(1, 6):
                o.box(side, line, a, b, .05, .065, .2 + .68 * k, .26 + .68 * k, "#efe3cc")
            o.box(side, line, a, b, 0, .14, 4.1, 4.3, "#b5763f")
        for k in range(5):
            y = 2.75 + 2.82 * k + .85
            pane(o, "back", 22.6, 41.2, 42.8, y, y + 1.45, "#efeeea", out=.1)
            pane(o, "left", 38.2, 19.4, 20.8, y, y + 1.45, "#efeeea", out=.1)
        lights(o, "front", .8, 7.2, 12.8, 3)
        lights(o, "front", .8, 21.2, 26.8, 3)
        lights(o, "front", .8, 34.2, 40.8, 4)
        for d in (2, 6.5, 11, 15.5):                                                    # the bay on timber posts at the east corner
            o.block(49.9, 50.1, d - .1, d + .1, 0, 14.6, "#c9965a")
        o.block(48.4, 50.2, 1.5, 6.5, 14.6, 17.6, "#ece3c4", "#8a8884")
        pane(o, "right", 50.2, 3.4, 4.8, 15.6, 16.8, PALE)
        for k in range(4):
            y = 2.75 + 2.82 * k
            o.block(49.2, 50.1, 1.5, 15.6, y - .16, y, "#a86a50")
            o.block(50.02, 50.1, 1.5, 15.6, y + .08, y + 1.0, "#ece9e2")
        for t in (26, 29):                                                              # aerials over the middle
            o.block(t - .05, t + .05, 6, 6.1, 17.6, 21.2, "#8a8d90")
            o.block(t - .3, t + .3, 5.9, 6.0, 19.6, 21.0, "#d9dadb")
    parts = [(0, 7, .8, 11.5, HR), (7, 13, .8, 11.5, HM), (13, 21, .8, 11.5, HR), (21, 27, .8, 11.5, HM), (27, 34, .8, 11.5, HR), (34, 41, .8, 11.5, HM), (41, 49.2, .8, 11.5, HR), (38.2, 48.8, 11.5, 22.6, levels(16.6, n=5, step=2.7, foot=2.6))]
    block(246137954, "Blok z czerwonym dachem, ul. Obrońców Westerplatte 13", [22.9919683, 53.8354118], parts,
          [("front", .8, 0, 7, ". W n", 0), ("front", .8, 7, 13, "n W", 1), ("front", .8, 13, 21, "n W:0 n", 2), ("front", .8, 21, 27, "W W", 3), ("front", .8, 27, 34, "N", 4), ("front", .8, 34, 41, "n W .", 5), ("front", .8, 41, 49.2, "W W .", 6),
           ("back", 11.5, 0, 6.5, "W W", 0, plain), ("back", 11.5, 9.7, 20.5, "W W W W", 0, plain), ("back", 11.5, 23.7, 33.2, "W W W", 0, plain), ("left", 0, .8, 11.5, "W _ W", 0, plain), ("right", 48.8, 16.5, 22.6, "W W", 7, plain), ("right", 49.2, .8, 11.5, "W w w W", 6, plain)],
          road, "a wing of 49.2 x 11 m and a short one of 10.6 x 11 m behind it, 17.4 m to the edge of the roof.", "the sister of no. 11: white and yellow, stepped stacks of balconies with white boards, a red mansard full of roof windows; towards the yard garages under red sheet, red-roofed porches and an end wall banded in orange at the foot.",
          "2000s by its shape.", thirteen, mansards={k: (17.4, 2.75, 1.5, "front") for k in (1, 3, 5)}, sheet=RED)

    # --- Westerplatte 15: the plan is turned in its rectangle
    wine, amber, lime = "#8a3f3c", "#d9a04a", "#8fa05a"
    HF = dict(top=14.9, n=4, step=2.85, foot=2.9)
    front = dict(top=14.9, n=4, step=2.85, foot=2.9)

    def fifteen(o):
        for a, b in ((1.3, 62.3),):
            for t in (25.6, 27.4, 52.6, 60.2):
                dormer(o, "front", 1.2, t, 1.5, 14.9, 16.4, 17.3, cream, RED)
            for t in (21.6, 30.2, 39.2, 49.8, 56.2):                                    # roof windows in pairs and little balconies in gabled dormers
                light(o, "front", 1.2, t - .65, 1.0, .3, .72, 14.9, 17.9, 2.0)
                light(o, "front", 1.2, t + .65, 1.0, .3, .72, 14.9, 17.9, 2.0)
            for t in (34.6, 44.6):
                dormer(o, "front", 1.2, t, 2.6, 14.9, 17.0, 18.3, cream, RED, window=False)
                pane(o, "front", 1.1, t - .8, t + .8, 14.95, 16.9, PALE, panes=3)
                balcony(o, "front", 1.1, t - 1.2, t + 1.2, .6, 14.95, "#6a6d70")
        wells = [("back", 12.4, 15.6, 18.9), ("back", 12.4, 29.7, 33.0), ("back", 12.4, 41.7, 45.0), ("back", 12.4, 53.6, 57.0), ("right", 12.4, 15.7, 19.0), ("right", 19.3, 29.5, 32.8)]
        for k, (side, line, a, b) in enumerate(wells):
            m, tone = (a + b) / 2, (lime, amber)[k % 2]
            o.box(side, line, a - .2, b + .2, -1.5, .12, 3.0, 17.0, "#c3c69a")
            o.box(side, line, a - .2, b + .2, .12, .14, 14.4, 17.0, tone)
            for i, (w, y) in enumerate(((1.5, 17.0), (1.15, 17.5), (.75, 17.95), (.4, 18.35))):  # the stepped, curly head
                o.box(side, line, m - w, m + w, -.5, .14, y - .1, y + .5, tone)
                o.box(side, line, m - w - .05, m + w + .05, -.5, .2, y + .48, y + .56, wine)
            for y in (3.9, 6.7, 9.6, 12.3, 15.0):
                pane(o, side, outwards(side, line, .14), m - .6, m + .6, y, y + (1.3 if y > 14 else 1.0), PALE)
            front_at = outwards(side, line, 2.1)
            o.box(side, line, a, b, 0, 2.1, -.5, 3.1, amber)
            for w, y in ((1.65, 3.1), (1.1, 3.5), (.6, 3.85)):
                o.box(side, front_at, m - w, m + w, -.4, .05, y - .05, y + .42, amber)
                o.box(side, front_at, m - w - .05, m + w + .05, -.4, .12, y + .4, y + .48, wine)
            leaf(o, side, front_at, m - .5, 1.1, .9, 3.0, "#8a5a38", steps=4)
            pane(o, side, front_at, m + .35, m + 1.25, 1.0, 3.0, PALE, panes=3)
        o.box("back", 12.4, 57.3, 62.3, 0, .03, 9.0, 14.7, amber)                        # amber and grey fields of the yard side
        o.box("back", 12.4, 45.4, 53.2, 0, .03, 3.2, 14.7, amber)
        o.box("back", 12.4, 33.4, 41.3, 0, .03, 3.2, 14.7, "#e3e0d6")
        o.box("back", 12.4, 19.3, 29.3, 0, .03, 3.2, 14.7, "#e3e0d6")
        for a, b, n in ((19.4, 29.2, 3), (33.5, 41.2, 2), (45.6, 53, 2)):
            garages(o, "back", 12.4, a, b, n, "#5a5048", wine)
        garages(o, "right", 12.4, 19.6, 24, 1, "#5a5048", wine)
        for t in (21.5, 24.3, 27.1, 35.2, 39.4, 47.2, 51.4, 59.8):
            if t in (21.5, 27.1, 35.2, 47.2, 59.8):
                dormer(o, "back", 12.4, t, 1.6, 14.9, 16.6, 17.6, amber, wine)
            else:
                light(o, "back", 12.4, t, .9, .28, .68, 14.9, 17.9, 2.0)
        for t in (12, 24, 37, 50):
            o.block(t, t + 1.3, 6.2, 7.0, 17.8, 19.7, "#9a4f40", "#6a3a34")
        for x in (7.2, 12.2):
            o.box("right", 62.3, x - .06, x + .06, 0, .12, 0, 14.9, "#5a3034")
        # the rounded corner towards the crossing: balconies on posts
        for k in range(4):
            y = 2.9 + 2.85 * k
            plate(o, "front", 0, [(1.8, -11.9), (1.2, -9.2), (3.0, -5.6), (6.2, -2.8), (9.0, -1.8), (9.0, -3.2), (3.4, -9.8)], y - .18, y, "#c9c2b4")
            for (t, d), (u, e) in zip([(1.2, 9.2), (3.0, 5.6), (6.2, 2.8)], [(3.0, 5.6), (6.2, 2.8), (9.0, 1.8)]):
                plate(o, "front", 0, [(t, -d), (u, -e), (u + .08, -e - .08), (t + .08, -d - .08)], y + .08, y + 1.0, "#e4e1d8")
        for t, d in ((1.3, 9.2), (3.1, 5.7), (6.3, 2.9), (8.9, 1.9)):
            o.block(t - .12, t + .12, d - .12, d + .12, 0, 14.9, cream)
    look15 = dict(wall=cream, plinth="#a9a494", rails=["#e9e6dd", "#dfe3da", "#e9e6dd", "#c9d6cc"], cap="#8a8d90", slab="#b9b0a0", fin=cream, colors=[amber, cream], rim=wine, bay=1.2, inner="#efe6c8", pipe="#6a3a34")
    parts = [(9, 62.3, 1.2, 12.4, HF), (4.2, 9, 5.4, 12.4, HF), (1.3, 12.4, 12.4, 24.3, HF), (8.2, 19.3, 24.2, 38.2, HF)]
    block(246137680, "Blok pod czerwonym dachem, ul. Obrońców Westerplatte 15", [22.9884136, 53.8359178], parts,
          [("front", 1.2, 9, 14, "W .", 0), ("front", 1.2, 14, 20.3, "N", 0), ("front", 1.2, 20.3, 24, "| W", 0), ("front", 1.2, 24, 48.6, "N | N | N | N", 0), ("front", 1.2, 48.6, 52.2, "W |", 0), ("front", 1.2, 52.2, 58.5, "N", 0), ("front", 1.2, 58.5, 62.3, "W", 0),
           ("left", 1.3, 12.6, 24.3, "n W N", 2), ("left", 8.2, 24.4, 38.2, "N W n", 3),
           ("back", 12.4, 19.2, 29.5, "W W W W", 0), ("back", 12.4, 33.2, 41.5, "W W W", 0), ("back", 12.4, 45.2, 53.4, "W W W", 0), ("back", 12.4, 57.2, 62.3, "W W", 0), ("right", 12.4, 19.2, 24.2, "W W", 2), ("right", 19.3, 24.2, 29.3, "W W", 3), ("right", 19.3, 33, 38.2, "W W", 3)],
          look15, "two wings set at a right angle, 62 x 11 m and 11 x 26 m, 14.9 m to the eaves and 18 m to the flat top of the mansard.",
          "white fronts with broken balconies between wine-red rain pipes, a red sheet mansard full of dormers and roof windows; towards the yard amber, lime and grey with curly gablets over the stairs and porches in the same cut. The right number of dormers comes from the pictures, their rhythm is estimated.",
          "2000s by its shape.", fifteen, mansards={k: (17.9, 3.0, 2.0, *s) for k, s in ((0, ("front", "back")), (1, ("left",)), (2, ("left", "right")), (3, ("left", "right")))}, sheet=RED, turn=31)

    # --- Sucharskiego 4, with the mural of a chess player
    orange = "#dda862"
    H4 = levels(15.9, n=5, step=2.82, foot=1.3)

    def mural(o):
        side, line = "front", 0
        o.box(side, line, 0, 10, 0, .02, .9, 15.85, "#1f2a3c")
        o.box(side, line, 0, 10, 0, .025, 9.3, 15.85, "#2f4f8a")
        for k, (t, y) in enumerate([(t, y) for y in (9.7, 11.2, 12.7, 14.2) for t in (.3, 1.9, 3.5, 5.1)]):   # books in a blue haze
            for i in range(4):
                tone = ("#4f74b0", "#86a2c8", "#26406f", "#6a8cc0")[(i + k) % 4]
                if k % 3:
                    o.box(side, line, t + .3 * i, t + .26 + .3 * i, 0, .035, y, y + 1.0 + .15 * ((i + k) % 2), tone)
                else:
                    o.box(side, line, t + .06 * (i % 2), t + 1.2 + .06 * (i % 2), 0, .035, y + .27 * i, y + .22 + .27 * i, tone)
        S = lambda pts, color, out, rows=20: o.shape(side, line, pts, color, out=out, rows=round(rows * 1.7))  # noqa: E731
        S([(9.95, 15.4), (8.2, 15.2), (6.6, 13.8), (5.6, 11.8), (4.9, 9.4), (5.3, 5.5), (6.0, 2.6), (9.95, 2.6)], "#dfe3e6", .045, 26)          # the white chessman
        S([(5.6, 10.6), (9.95, 11.9), (9.95, 11.5), (5.6, 10.1)], "#26303e", .055, 8)
        S([(7.6, 11.0), (9.2, 11.2), (9.4, 9.0), (8.6, 8.4), (7.2, 8.8)], "#a7adb4", .055)
        S([(6.2, 7.6), (9.4, 7.8), (9.7, 6.9), (6.0, 6.7)], "#c3c9ce", .055, 8)
        S([(6.5, 6.5), (8.9, 6.5), (9.5, 3.0), (6.0, 3.0)], "#b4bbc2", .055)
        S([(.2, 8.6), (2.0, 8.9), (2.4, 7.0), (1.2, 5.6), (.2, 6.0)], "#4f6f5c", .04)
        S([(2.0, 11.4), (3.2, 12.3), (4.5, 12.0), (5.0, 10.8), (4.4, 9.4), (2.4, 8.2), (1.8, 9.6)], "#2a2228", .06, 20)                        # head, hair, hands
        S([(2.6, 11.0), (3.6, 11.5), (4.8, 10.6), (5.0, 9.2), (4.9, 7.8), (4.3, 6.8), (3.5, 7.2), (2.9, 8.8)], "#d79a6c", .075, 22)
        S([(2.6, 11.0), (3.4, 11.4), (3.5, 9.6), (3.7, 7.3), (3.4, 7.2), (2.9, 8.8)], "#8f5638", .085, 18)
        S([(4.1, 9.75), (4.7, 9.85), (4.7, 9.6), (4.1, 9.5)], "#2a1f22", .1, 4)
        S([(4.1, 8.0), (4.7, 8.1), (4.7, 7.9), (4.1, 7.75)], "#7a3a30", .1, 4)
        S([(2.0, 7.0), (4.0, 6.6), (3.6, 5.6), (2.9, 4.4), (2.2, 5.2)], "#e2b48a", .08)
        S([(4.0, 5.2), (6.4, 5.6), (6.8, 4.4), (5.2, 3.4), (4.0, 3.8)], "#e8c49c", .085)
        S([(0.02, 3.2), (2.5, 3.5), (5.5, 3.1), (8.0, 3.4), (9.98, 3.1), (9.98, .9), (.02, .9)], "#a93a3c", .06, 12)
        S([(0.02, 3.25), (2.5, 3.6), (5.5, 3.2), (8.0, 3.5), (9.98, 3.2), (9.98, 2.9), (8.0, 3.1), (5.5, 2.8), (2.5, 3.1), (.02, 2.85)], "#ecd9cf", .07, 10)

    def four(o):
        mural(o)
        for a, b in ((5.6, 8.3), (19.1, 21.8)):
            stair(o, "right", 10, a, b, H4, orange, porch="#c9cfc8", cover="#8a9694", deep=1.6)
        paint(o, "back", 27.4, (0, 10, .9, 15.85, "#e6e2d0"), (0, 5.6, 2.6, 10.2, "#ddae6c", .03), (0, 5.6, 12.6, 15.85, "#ddae6c", .03), (0, 10, 10.2, 12.6, "#dfdcc6", .035))
        o.text("back", 27.4, 5, 11.0, .72, "MJR SUCHARSKIEGO 4", "#4a4844", out=.08)
    block(217424521, "Blok z muralem szachisty, ul. Sucharskiego 4", [22.9893845, 53.8371617], [(0, 10, 0, 27.4, H4)],
          [("right", 10, 0, 5.6, "W w", 0), ("right", 10, 8.3, 19.1, "w W W w", 0), ("right", 10, 21.8, 27.4, "w W", 0), ("left", 0, 0, 27.4, "W P W B W P W", 0)],
          dict(look, wall="#e6e2d0", plinth="#8a8f88", colors=[orange, "#e6e2d0"]), "10 x 27.4 m, 15.9 m to the flat roof.",
          "five storeys in cream with orange strips on the stairs; the end wall towards the street carries a mural over its whole height: a man in thought over a white chessman, blue books behind him and a red cloth below. The mural is redrawn in a few flat shapes, not copied.", prefab, four, stacks=[(5, t, 16.1) for t in (7, 14, 21)])

    # --- Sucharskiego 3
    graphite, snow = "#8b8f98", "#e9eaec"
    H3a, H3b = levels(13.4, n=4, step=2.82, foot=1.4), levels(13.9, n=4, step=2.82, foot=1.5)

    def three_s(o):
        for line, wells, high, span in ((16.7, ((5.4, 8.8), (19.3, 22.7)), H3a, (0, 28.1)), (12.6, ((33.4, 36.7), (47.2, 50.5)), H3b, (28.1, 56))):
            for a, b in wells:
                stair(o, "right", line, a, b, high, graphite, twin=True, porch="#9a9da6", cover="#5a5d64", deep=1.7, door="#3f4248")
            o.box("right", line, *span, 0, .05, high["top"] - .8, high["top"] - .02, graphite)
            for t in range(int(span[0]) + 2, int(span[1]), 3):
                o.box("right", line, t - .07, t + .07, .05, .07, high["top"] - .5, high["top"] - .3, "#3f4248")
        o.text("front", 0, 11, 6.6, .6, "MJR SUCHARSKIEGO 3", "#7a7d84", out=.06)
    white = dict(wall=snow, plinth="#5f626a", rails=["#d3d5d8", "#b4b7bc", "#e2e3e5", "#a39a90"], slab="#b9babc", fin=snow, colors=["#dcdde0"], rim="#7f838c", deep=1.1, glazed=7)
    block(245272769, "Blok, ul. Sucharskiego 3", [22.9909105, 53.8372551], [(5.1, 16.7, 0, 28.1, H3a), (0, 12.6, 28.1, 56, H3b)],
          [("right", 16.7, 0, 5.4, "W W", 0), ("right", 16.7, 8.8, 19.3, "W W W W", 0), ("right", 16.7, 22.7, 28.1, "W W", 0), ("right", 12.6, 28.3, 33.4, "W W", 1), ("right", 12.6, 36.7, 47.2, "W W W W", 1), ("right", 12.6, 50.5, 56, "W W", 1),
           ("left", 5.1, 0, 28.1, "g W W G W W g", 0), ("left", 0, 28.1, 56, "g W W G W W g", 1)], white, "two staggered parts, 11.6 and 12.6 x 28 m, 13.4 to 13.9 m to the flat roof.",
          "four storeys in white with graphite strips on the stairs, pairs of narrow windows on the landings and grey porches with a stepped window; thujas stand along the pavement.", "1990s by its shape, insulated after 2015.", three_s, stacks=[(11, 8, 13.6), (11, 20, 13.6), (6, 36, 14.1), (6, 48, 14.1)])

    # --- Sucharskiego 5 and 11: four storeys over a floor of garages
    mint, sky = "#a5d3c8", "#bccbe0"
    HG = levels(13.8, n=4, step=2.78, foot=2.4)

    def five_s(o):
        for side, line, spans, wells in (("front", 2.1, ((0, 5), (8.6, 18.4), (22, 32.2), (35.8, 47)), ((5.0, 8.5), (18.5, 21.9), (32.3, 35.7))), ("left", 46.8, ((13.5, 20.3), (23.9, 34.1), (37.6, 47.6), (51.2, 56.2)), ((20.4, 23.8), (34.2, 37.5), (47.7, 51.1)))):
            for a, b in spans:
                o.box(side, line, a, b, 0, .015, 2.2, 13.75, mint)
                o.box(side, line, a + .1, b - .1, 0, .03, 5.3, 12.9, sky)
                w = min(2.9, (b - a) / 2)
                for c in (a + w / 2 + .3, b - w / 2 - .3):
                    garages(o, side, line, c - w / 2, c + w / 2, 1, "#4a4542")
            for a, b in wells:
                stair(o, side, line, a, b, HG, "#9ccfc2", twin=True, porch="#a5d3c8", cover="#6a7a78", deep=2.0, door="#e9e7e0")
        for side, line, a, b in (("left", 0, 2.2, 13.4), ("back", 56.2, 46.8, 58.3)):
            paint(o, side, line, (a, b, 1.2, 13.75, mint, .02))
            o.text(side, line, (a + b) / 2, 8.8, .62, "MJR H. SUCHARSKIEGO 5", "#5a6a6a", out=.06)
    tone = dict(wall=snow, plinth="#a0766e", rails=["#8a6a58", "#d9d4c8", "#a5856e", "#c3b9a8"], slab="#c9c6be", colors=[snow], rim="#8fb5ab", hood="#8a9296", fin=snow)
    block(245272700, "Blok nad garażami, ul. Sucharskiego 5", [22.9902491, 53.8379373], [(0, 47, 2.1, 13.4, HG), (46.8, 58.3, 4.1, 56.2, HG)],
          [("front", 2.1, 0, 5, "W W", 0), ("front", 2.1, 8.5, 18.5, "W w w W", 0), ("front", 2.1, 21.9, 32.3, "W w w W", 0), ("front", 2.1, 35.7, 47, "W w w W", 0), ("back", 13.4, 0, 46.8, "P W W P W P W W P W P", 0), ("right", 58.3, 4.1, 56.2, "P W W P W P W W P W W P", 1),
           ("left", 46.8, 13.5, 20.4, "W W", 1), ("left", 46.8, 23.8, 34.2, "W w w W", 1), ("left", 46.8, 37.5, 47.7, "W w w W", 1), ("left", 46.8, 51.1, 56.2, "W", 1)], tone,
          "two wings, 47 x 11.3 m and 11.5 x 52 m, 13.8 m to the flat roof.", "four storeys over garages: mint and pale blue towards the street with slim thujas beside the doors, white with brown balconies under open steel frames on the other side.", "1990s to 2000s by its shape.", five_s, stacks=[(10, 8, 14.0), (27, 8, 14.0), (52, 20, 14.0), (52, 40, 14.0)])

    blue = "#4a72b0"

    def eleven_s(o):
        for a, b in ((17.1, 20.5), (31.4, 34.9), (45.9, 49.4)):
            stair(o, "front", 0, a, b, HG, "#c9c7bc", twin=True, porch="#b9bdc4", cover=blue, deep=1.8, door="#5a5d64")
        for a, b in ((11.3, 14.8), (25.7, 29.2)):
            stair(o, "left", 0, a, b, HG, "#c9c7bc", twin=True, porch="#b9bdc4", cover=blue, deep=1.8, door="#5a5d64")
        for a, b, n in ((15.2, 25.3, 3), (29.6, 35.2, 2)):
            garages(o, "left", 0, a, b, n, "#6a4a3a", blue)
        for a, b, n in ((21, 31, 3), (35.3, 45.5, 3), (12, 16.7, 1), (50, 54.6, 1)):
            garages(o, "front", 0, a, b, n, "#6a4a3a", blue)
        for k in range(4):                                                              # the corner of balconies on a post, green rails
            y = 2.4 + 2.78 * k
            o.block(-1.3, 3.2, 5.7, 7.1, y - .18, y, "#c9c6be")
            o.block(-1.3, 0, 5.7, 10.6, y - .18, y, "#c9c6be")
            o.rail("left", -1.2, 5.8, 10.5, 0, y, "#5f9478", 1.0, .16)
            o.rail("front", 5.8, -1.2, 3.1, 0, y, "#5f9478", 1.0, .16)
            pane(o, "left", 0, 8.2, 9.8, y + .1, y + 2.2, PALE)
        for t, d in ((-1.2, 5.8), (3.1, 5.8), (-1.2, 10.5)):
            o.block(t - .12, t + .12, d - .12, d + .12, 0, 13.6, "#dedbcf")
        o.block(-1.4, 3.3, 5.6, 7.1, 13.5, 13.8, "#c9c6be")
        for t0, t1, d0, d1 in ((-5.2, -2.0, 10.4, 10.6), (-5.2, -2.0, 8.6, 8.8)):        # the ramp
            o.block(t0, t1, d0, d1, -.5, .9, "#b9bdc4", "#6a6d78")
            o.rail("front", d0, t0, t1, 0, .9, "#3f7a5a", .9, .3)
        paint(o, "right", 55, (0, 11.5, 1.2, 13.7, "#cdd6d0", .02))
    block(245272715, "Blok nad garażami, ul. Sucharskiego 11", [22.9916319, 53.8383772], [(11.4, 55, 0, 11.5, HG), (0, 11.5, 7.1, 35.5, HG)],
          [("front", 0, 11.5, 17.1, "W W", 0), ("front", 0, 20.5, 31.4, "W W W W", 0), ("front", 0, 34.9, 45.9, "W W W W", 0), ("front", 0, 49.4, 55, "W W", 0), ("left", 0, 14.8, 25.7, "W W W W", 1), ("left", 0, 29.2, 35.5, "W W", 1),
           ("back", 11.5, 11.5, 55, "P W W P P W W P P W W P", 0), ("right", 11.5, 11.5, 35.5, "P W W P W W P", 1), ("back", 35.5, 0, 11.5, "W _ _ W", 1)],
          dict(wall="#e4e2d4", plinth="#9a9da4", rails=["#6f9a80", "#d9d4c8", "#6f9a80", "#b9c4b4"], slab="#c9c6be", colors=["#e4e2d4"], rim="#8a8d90"), "two wings, 43.6 x 11.5 m and 11.5 x 28 m, 13.8 m to the flat roof.",
          "four storeys in pale cream over brown garage doors under a strip of blue sheet, blue porch roofs, ramps with green railings and corner balconies standing on slim posts.", "1990s to 2000s by its shape.", eleven_s, stacks=[(26, 6, 14.0), (44, 6, 14.0), (6, 22, 14.0)])

    # --- Sucharskiego 13
    sea, skin = "#86c0a4", "#cfae92"

    def thirteen_s(o):
        o.box("front", .5, 0, 41.8, 0, .015, 2.2, 11.0, skin)
        o.box("front", .5, 0, 41.8, 0, .03, 11.0, 14.15, sea)
        o.box("back", 12.8, 0, 41.8, 0, .015, 11.0, 14.15, sea)
        for side, line in (("left", 0), ("right", 41.8)):
            paint(o, side, line, (.5, 12.8, 2.2, 11.0, skin, .02), (.5, 12.8, 11.0, 14.15, sea, .03))
        for a, b in ((8.7, 12.1), (30.6, 34.0)):
            stair(o, "front", .5, a, b, H13, sea, porch="#b9dccb", cover=sea, deep=1.7, door="#e9e7e0")
        for a, b, n in ((.6, 8.2, 2), (12.8, 30, 5), (34.8, 41.4, 2)):
            garages(o, "front", .5, a, b, n, "#5a4a44")
        o.text("right", 41.8, 6.6, 8.4, .55, "MJR SUCHARSKIEGO 13", "#6a5a50", out=.06)
        o.text("front", .5, 38.4, 5.0, .42, "SUCHARSKIEGO 13", "#6a5a50", out=.06)
    H13 = levels(14.2, n=4, step=2.82, foot=2.4)
    block(245272635, "Blok nad garażami, ul. Sucharskiego 13", [22.9918496, 53.8378466], [(0, 41.8, .5, 12.8, H13)],
          [("front", .5, 0, 8.7, "W W W", 0), ("front", .5, 12.1, 30.6, "W W g W W W", 0), ("front", .5, 34.0, 41.8, "W W .", 0), ("back", 12.8, 0, 41.8, "W g W G G W g W", 0), ("left", 0, .5, 12.8, "_ W _ _", 0), ("right", 41.8, .5, 12.8, "_ _ W _", 0)],
          dict(wall="#e9e5da", plinth="#8a7a70", rails=["#7fa58c", "#c9b98f", "#7fa58c", "#a8987a"], slab="#dfe6ea", colors=[skin], rim="#6fa58c", fin="#dfe6ea", bay=1.3), "41.8 x 12.3 m with bays, 14.2 m to the flat roof.",
          "four storeys over garages, skin-coloured with the top floor sea green, balconies between pale pillars; white with a green top and long green and straw-coloured balconies towards the pool.", "1990s to 2000s by its shape.", thirteen_s, stacks=[(12, 7, 14.4), (30, 7, 14.4)])

    # --- Sucharskiego 12 and 14: the long white blocks
    H12 = levels(16.3, n=5, step=2.82, foot=1.6)
    ends = [(0, 7.8, 0, 12.4, H12), (7.8, 38.7, .9, 12.0, H12), (38.7, 55.7, 2.5, 13.4, H12), (55.7, 63.2, 1.0, 13.1, dict(H12, top=17.2))]

    def twelve(o):
        ribs(o, "front", .9, [7.8 + 30.9 * (k * 5 + .5) / 11 for k in range(3)], 16.3)
        ribs(o, "front", 2.5, [38.7 + 17 * c / 6 for c in (2.5, 5.5)], 16.3)
        for a, b, line in ((.2, 7.2, 12.4), (15.2, 21.8, 12.0), (29.6, 36.4, 12.0), (44, 50.6, 13.4), (56, 63, 13.1)):      # red sheet over each stack of balconies
            for k in range(5):
                o.box("back", line, a + .12 * k, b - .12 * k, -.4, 1.25 - .25 * k, 16.2 + .24 * k, 16.48 + .24 * k, "#b5524a")
        for t0, t1, d0, d1, high in ends:
            o.block(t0, t1, d1 - .35, d1 + .16, high["top"] - .1, high["top"] + .7, "#b5524a")
            o.block(t0, t1, d0 - .2, d0 + .4, high["top"] - .1, high["top"] + .55, "#6f3a3c")
    wood = ["#8a4f3c", "#a5705a", "#6f5a44", "#7a3f34", "#8a8468"]
    pale = dict(wall="#ebe8df", plinth=maroon, rails=wood, slab="#b9b2a8", inner="#c9a088", fin="#ebe8df", frame="#6a4a40", rim="#8a4440", bay=1.15, cap="#5f4034", colors=["#d9c08a"])
    block(245272740, "Blok, ul. Sucharskiego 12", [22.9919571, 53.8368409], ends,
          [("front", 0, 0, 7.8, "_ W _", 0, strips), ("front", .9, 7.8, 38.7, "S W W W W S W W W W S", 1, strips), ("front", 2.5, 38.7, 55.7, "W W S W W S", 2, strips), ("front", 1.0, 55.7, 63.2, "_ W _", 3, strips),
           ("back", 12.4, 0, 7.8, "N", 0), ("back", 12.0, 7.8, 15, "W w", 1), ("back", 12.0, 15, 22, "N", 1), ("back", 12.0, 22, 29.4, "W w w", 1), ("back", 12.0, 29.4, 36.6, "N", 1), ("back", 12.0, 36.6, 38.7, "w", 1), ("back", 13.4, 38.7, 43.8, "W W", 2), ("back", 13.4, 43.8, 50.8, "N", 2), ("back", 13.4, 50.8, 55.7, "W W", 2), ("back", 13.1, 55.7, 63.2, "N", 3), ("left", 0, 0, 12.4, "_ W _ _", 0)],
          pale, "four staggered parts, 63 x 13 m in all, 16.3 to 17.2 m to the edge of the roof.", "five storeys in white on a dark red base, rust-coloured strips on the five stairs and brown windows towards the street; towards the lawn stacks of broken balconies in wood brown, each under a red sheet roof.", "1990s by its shape.", twelve,
          stacks=[(t, 7, 16.5) for t in (12, 22, 33, 47)])

    H14 = levels(14.0, n=4, step=2.82, foot=2.3)
    wings = [(.4, 14.3, 5.0, 16.2, H14), (14.3, 54.3, 2.6, 13.6, H14), (54.3, 62.2, 5.0, 16.6, H14)]
    straw = "#e3cf7a"

    def fourteen(o):
        for a, b, n in ((15, 26.5, 4), (28, 40.5, 4), (42, 53.6, 4)):
            garages(o, "front", 1.4, a, b, n, "#5a3a34")
        o.shape("front", 2.6, [(30.2, 13.9), (38.4, 13.9), (38.4, 14.9), (34.3, 15.8), (30.2, 14.9)], "#e6e2d6", out=1.2, rows=8, back=.2)
        for t0, t1, d0, d1, high in wings:
            o.block(t0, t1, d1 - .45, d1 + .25, 13.9, 14.6, "#6f4038")
        for a, b in ((.6, 6.6), (55, 61.8)):
            for k in range(4):
                o.box("front", 5.0, a + .15 * k, b - .15 * k, -.4, 1.2 - .25 * k, 13.9 + .24 * k, 14.18 + .24 * k, "#8a4a3c")
        for k, (line, c) in enumerate(((16.2, 12.9), (13.6, 21.1), (13.6, 34.3), (13.6, 47.6), (16.6, 55.8))):
            stair(o, "back", line, c - 1.3, c + 1.3, H14, straw if k % 2 else rust, frame="#e9e7e0", porch="#6f4240", cover="#6a3a36", deep=1.8)
            ribs(o, "back", line, [c], 14.0)
    block(245272768, "Blok, ul. Sucharskiego 14", [22.9930547, 53.8360559], wings,
          [("back", 16.2, .4, 11.6, "W W W W", 0, strips), ("back", 13.6, 14.3, 19.8, "W W", 1, strips), ("back", 13.6, 22.4, 33, "W W W W", 1, strips), ("back", 13.6, 35.6, 46.3, "W W W W", 1, strips), ("back", 13.6, 48.9, 54.3, "W W", 1, strips), ("back", 16.6, 57.1, 62.2, "W W", 2, strips),
           ("front", 2.6, 14.3, 54.3, "G G G", 1, dict(bay=1.2)), ("front", 5.0, .4, 14.3, "N W W", 0), ("front", 5.0, 54.3, 62.2, "N", 2), ("left", .4, 5, 16.2, "_ W _ _", 0), ("right", 62.2, 5, 16.6, "_ _ W _", 2)],
          dict(pale, under="#5a3a34", inner="#c9a35a"), "three staggered parts, 62 x 14 m in all, 14 m to the edge of the roof.", "four storeys in white: strips of straw yellow and rust in turn on its five stairs, red-brown sheet along the eaves, green benches by the doors; towards ul. Wybickiego a wall of loggias in yellow and wood brown over garages, a low pediment in the middle.", "1990s by its shape.", fourteen,
          stacks=[(t, 8, 14.2) for t in (8, 24, 36, 50)])

    # --- Sucharskiego 7: bays with round heads
    chalk = "#eeeeec"
    H7s = levels(14.4, n=4, step=2.85, foot=2.2)
    core = [(38, 50, 0, 30.2, H7s), (0, 46.4, 30.2, 42.1, H7s)]
    bows = [("back", 42.1, 35.6, 39.5), ("back", 42.1, 18.3, 24.2), ("back", 42.1, 3.3, 9.3), ("right", 50, 6.1, 12.0), ("right", 50, 21.1, 27.0), ("right", 46.4, 36.4, 40.2)]
    parts = core + [((a, b, line, line + 1.45) if side == "back" else (line, line + 1.4, a, b)) + (dict(H7s, top=14.9),) for side, line, a, b in bows]

    def seven_s(o):
        for side, line, a, b in bows:
            crown(o, side, line + 1.42, a, b, 14.9, .95, chalk)
            for s in (.3, .7):
                o.box(side, line + 1.42, a + (b - a) * s - .1, a + (b - a) * s + .1, 0, .05, 14.75, 14.95, "#6a6d70")
        for side, line, spans in (("back", 42.1, ((24.2, 35.6), (9.3, 18.3), (.2, 3.3), (39.5, 45.3))), ("right", 50, ((.3, 6.1), (12, 21.1), (27, 30)))):
            for a, b in spans:                                                          # timber bars over the upper balconies
                o.box(side, line, a, b, 1.3, 1.42, 13.75, 13.95, "#8a7a64")
                n = int((b - a) / .6)
                for k in range(n + 1):
                    t = a + (b - a - .08) * k / n
                    o.box(side, line, t, t + .08, 0, 1.6, 13.95, 14.07, "#9a8a72")
        for side, line, wells in (("left", 38, ((6.0, 9.3), (21.0, 24.3))), ("front", 30.2, ((5.9, 9.2), (20.9, 24.2)))):
            for a, b in wells:
                stair(o, side, line, a, b, H7s, "#d9dadb", twin=True, porch="#d3d4d6", cover="#8a8d90", deep=1.9, door="#5a5d64")
        for side, line, t in (("right", 50, 3.2), ("left", 0, 36.4)):
            o.text(side, line, t if side == "left" else 16.5, 5.6 if side == "left" else 2.0, .5, "MJR SUCHARSKIEGO 7", "#8a5a4c", out=.08)
    slats = dict(slats=True, rails=["#8f8a80", "#a09a8c", "#7f7a72"])
    faces7 = [(side, line + (1.45 if side == "back" else 1.4), a, b, "W w" if k % 2 else "w W", 2 + k) for k, (side, line, a, b) in enumerate(bows)]
    block(245272732, "Blok z łukowymi wykuszami, ul. Sucharskiego 7", [22.9914367, 53.8374393], parts,
          faces7 + [("back", 42.1, 24.2, 35.6, "G G", 1), ("back", 42.1, 9.3, 18.3, "G", 1), ("back", 42.1, 0, 3.3, "g", 1), ("back", 42.1, 39.5, 46.4, "g W", 1), ("right", 50, 0, 6.1, "g", 0), ("right", 50, 12, 21.1, "G", 0), ("right", 50, 27, 30.2, "g", 0),
                    ("left", 38, 0, 6, "W W", 0), ("left", 38, 9.3, 21, "W W W W", 0), ("left", 38, 24.3, 30, "W W", 0), ("front", 30.2, 0, 5.9, "W W", 1), ("front", 30.2, 9.2, 20.9, "W W W W", 1), ("front", 30.2, 24.2, 37.8, "W W W W", 1), ("front", 0, 38, 50, "_ W W _", 0)],
          dict(wall=chalk, plinth="#c3c4c4", rails=["#9a948a", "#b0a998", "#857f76", "#c9c2b2"], slab="#c9c9c6", fin=chalk, colors=[chalk], rim="#d9d9d6", bay=1.4, cap="#7a756c"), "two wings, 12 x 30 m and 46 x 12 m, with bays 1.4 m deep, 14.4 m to the flat roof.",
          "four storeys over a high base, all in white: shallow bays end in round heads, between them balconies with grey timber slats under open timber frames. The yard side was not seen.", "1990s to 2000s by its shape.", seven_s, stacks=[(44, 10, 14.6), (44, 24, 14.6), (12, 36, 14.6), (30, 36, 14.6)])

    # --- Sucharskiego 9
    o = today._School(h)
    lichen, butter, slate = "#b5c795", "#e0c56c", "#4a4a50"
    o.body(0, 12.6, 0, 23.7, 7.6, plinth_m=.5)
    o.body(12.6, 18.6, 6, 17.7, 7.6, plinth_m=.5)
    o.roof("hip", "perpendicular", (0, 12.6, 0, 23.7), 7.6, 13.4, .45, color=slate, gable=lichen)
    o.roof("gable", "parallel", (6.3, 18.6, 6, 17.7), 7.6, 12.9, .45, color=slate, gable=lichen, verge_m=.35)
    for side, line, a, b in (("front", 0, 0, 12.6), ("back", 23.7, 0, 12.6), ("left", 0, 0, 23.7), ("right", 12.6, 0, 6), ("right", 12.6, 17.7, 23.7), ("right", 18.6, 6, 17.7), ("front", 6, 12.6, 18.6), ("back", 17.7, 12.6, 18.6)):
        o.box(side, line, a, b, 0, .02, .5, 4.3, butter)
    for side, line, cols in (("front", 0, (2.6, 6.3, 10)), ("back", 23.7, (2.6, 6.3, 10)), ("left", 0, (2.5, 6.2, 9.9, 13.8, 17.5, 21.2)), ("right", 12.6, (3, 20.7)), ("right", 18.6, (8.2, 15.5)), ("front", 6, (15.8,)), ("back", 17.7, (15.8,))):
        many(o, side, line, cols, 1.3, (1.5, 5.0), 1.45)
    many(o, "right", 18.6, (11.0, 12.7), 1.1, (8.6,), 1.3)
    leaf(o, "right", 18.6, 11.8, 1.8, .4, 2.7, "#8a8d90", steps=2)
    o.rail("right", 18.6, 8.5, 15.2, 2.4, .5, "#c9ccd0", 1.0, .4)
    for k in range(6):                                                                  # solar panels on the south slope of the wing
        t = 10.4 + 1.1 * k
        o.block(t, t + 1.0, 7.0, 9.4, 8.5, 10.6, "#26303c")
        s = (12.9 - 7.6) / 5.85
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[t, t + 1.0, 7.6 + s * 1.0 + .15, 7.6 + s * 1.0 + .22], [t, t + 1.0, 7.6 + s * 3.4 + .15, 7.6 + s * 3.4 + .22]], caps=[True, True])
    stack(o, 5.2, 9, 11.5, 14.2, (.8, .6), "#8a5a48")
    add(o, 246134064, "Dom z usługami, ul. Sucharskiego 9", [22.991615, 53.8375912], [[0, 12.6, 0, 23.7], [12.6, 18.6, 6, 17.7]], dict(wall=lichen, roof=slate, plinth="#8a8578"), "12.6 x 23.7 m with a cross wing of 6 x 11.7 m, 7.6 m to the eaves and 13.4 m to the ridge.",
        "two storeys in moss green over butter yellow under a dark broken-edged roof with panels on its south side; thujas and a hedge towards the neighbours. The signs are left out; the sides away from the car park are estimated.", "1990s to 2000s by its shape.", base=.3)

    # --- Sucharskiego 15: the swimming pool
    o = today._School(h)
    shell, azure, deep_blue, coral = "#e3e8ec", "#4f86bf", "#2f5f9f", "#d08468"
    o.body(3.1, 52.3, 3.3, 26, 8.4, plinth_m=.9)
    o.body(4.2, 51.1, 26, 38.4, 8.6, plinth_m=.9)
    o.body(2.6, 53.2, 38.4, 46.2, 6.4, plinth_m=.9)
    o.body(12, 48, 26, 36.5, 10.6)

    def slab(a, b, y0, y1, color, d0, d1, low0, low1, along="d"):
        o.block(a, b, d0, d1, min(low0, low1), max(y0, y1), color)
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[a, b, low0, y0], [a, b, low1, y1]], caps=[True, True])
    for a, b, lift in ((2.7, 16, 0), (36, 52.7, 0)):                                     # the long blue roof, rising away from the street
        slab(a, b, 9.6, 14.0, azure, 2.8, 26.3, 8.3, 13.4)
    for k in range(10):                                                                 # its middle breaks into a low gable
        for s in (1, -1):
            t0, t1 = 26 + s * k, 26 + s * (k + 1)
            rise = 1.5 * (1 - (k + .5) / 10)
            slab(min(t0, t1), max(t0, t1), 9.6 + rise, 14.0 + rise * .4, azure, 2.8, 26.3, 8.3, 13.4)
            o.box("front", 3.3, min(t0, t1), max(t0, t1), 0, .1, 8.2, 8.35 + rise, shell)
    for side, line in (("left", 3.1), ("right", 52.3)):                                 # side walls under the slope
        for k in range(8):
            d0 = 3.3 + 22.7 * k / 8
            o.box(side, line, d0, d0 + 22.7 / 8, -.3, 0, 8.3, 8.6 + 4.9 * k / 8, shell)
            o.box(side, line, d0, d0 + 22.7 / 8, 0, .05, 8.2 + 4.6 * k / 8, 9.3 + 4.6 * k / 8, deep_blue)
    for y in (3.1, 5.0, 6.9):
        for side, line, a, b in (("front", 3.3, 3.1, 33), ("left", 3.1, 3.3, 17), ("right", 52.3, 3.3, 17)):
            o.box(side, line, a, b, 0, .03, y, y + .06, "#b9c9d6")
    for a, b in ((7.2, 13.6), (15.2, 21.6), (23.2, 29.2)):                               # glazed panels of the hall
        o.box("front", 3.3, a - .15, b + .15, 0, .08, 1.5, 7.2, "#b9a05f")
        for k in range(4):
            w = (b - a) / 4
            for y0, y1 in ((1.65, 3.3), (3.42, 7.05)):
                o.box("front", 3.3, a + w * k + .05, a + w * (k + 1) - .05, .08, .11, y0, y1, "#46535c")
    o.box("front", 3.3, 5.2, 5.9, 0, .08, .9, 8.3, coral)
    o.box("front", 3.3, 50.4, 51.1, 0, .08, .9, 8.3, coral)
    pane(o, "front", 3.3, 47, 50, 1.6, 7.0, "#b9a05f", panes=3)

    def drum(c, e, r, squash, levels_, part, n=14):
        """A bowed bay drawn as fans of prisms: (from, to, colour, how far out)."""
        for low, high, color, grow in levels_:
            for k in range(n):
                a0, a1 = part[0] + (part[1] - part[0]) * k / n, part[0] + (part[1] - part[0]) * (k + 1) / n
                pts = [(c, e)] + [(c + (r + grow) * cos(q), e + (r + grow) * squash * sin(q)) for q in (a0, a1)]
                ts, ds = [p[0] for p in pts], [p[1] for p in pts]
                o.block(min(ts), max(ts), min(ds), max(ds), low, high, color)
                o.j.blocks[-1].update(shape="prism", plan_m=[[round(v, 3) for v in p] for p in pts])
    drum(39.7, 3.4, 6.6, .5, [(-.5, 1.6, shell, 0), (1.6, 5.2, "#46535c", -.05), (1.5, 1.65, "#b9a05f", .04), (3.3, 3.4, "#b9a05f", .04), (5.1, 5.5, coral, .04), (5.5, 9.0, "#e9ecee", .02), (9.0, 9.15, "#a9b4bc", .1)], (pi, 2 * pi))
    for k in range(9):                                                                  # uprights of the bowed window
        q = pi + pi * (k + .5) / 9
        x, y = 39.7 + 6.62 * cos(q), 3.4 + 3.31 * sin(q)
        o.block(x - .06, x + .06, y - .06, y + .06, 1.6, 5.2, "#b9a05f")
    for centre, part in ((3.4, (pi / 2, 3 * pi / 2)), (52.0, (-pi / 2, pi / 2))):        # round balconies on both ends
        drum(centre, 21.4, 4.2, 1.0, [(-.5, .9, shell, -.7), (.9, 4.0, "#59666f", -.9), (4.0, 4.35, coral, .1), (4.35, 5.3, deep_blue, .05), (7.6, 8.0, coral, 0), (8.0, 10.6, "#e3e6e8", 0), (10.6, 10.75, "#9aa5ad", .1)], part)
        for k in range(4):
            q = part[0] + (part[1] - part[0]) * (k + .5) / 4
            x, y = centre + 4.0 * cos(q), 21.4 + 4.0 * sin(q)
            o.block(x - .18, x + .18, y - .18, y + .18, 0, 4.0, "#e9ecee")
            o.block(x - .14, x + .14, y - .14, y + .14, 5.3, 7.6, "#e9ecee")
            o.j.blocks[-1]["shape"] = o.j.blocks[-2]["shape"] = "column"
    for side, line, a, b, low in (("left", 4.2, 26, 38.4, 5.4), ("left", 2.6, 38.4, 46.2, 4.7), ("back", 46.2, 2.6, 53.2, 4.7), ("right", 53.2, 38.4, 46.2, 4.7)):
        o.box(side, line, a, b, 0, .35, low, low + 1.75, deep_blue)
    many(o, "left", 4.2, (27.6, 36.8), 1.5, (1.7,), 1.7, "#c9a94a")
    many(o, "left", 2.6, (40.6, 43.8), 1.5, (1.7,), 1.7, "#c9a94a")
    many(o, "back", 46.2, (6, 10, 14, 30, 34, 38, 42, 46, 50), 1.5, (1.7,), 1.7, "#c9a94a")
    o.box("back", 46.2, 18, 26, 0, .12, .5, 6.6, "#c9a94a")
    for k in range(8):
        o.box("back", 46.2, 18.1 + k, 18.95 + k, .12, .15, .6, 6.4, "#4f5d66")
    for k in range(5):                                                                  # the glass porch on yellow posts
        d = 29.4 + 1.3 * k
        for t in (-2.4, 1.2):
            o.block(t - .12, t + .12, d - .12, d + .12, .9, 4.2, "#d3b04c")
    o.roof("gable", "parallel", (-3.0, 4.2, 28.6, 35.4), 4.2, 5.7, .2, color="#4d4a44", gable="#5f5a50", verge_m=.1)
    for k in range(5):
        o.block(-3.4 - .35 * k, 4.2, 28.8 - .3 * k, 35.2, -.5, .9 - .18 * k, "#b9b6ae")
    for d in (28.4, 36.6):
        o.rail("front", d, -5.0, 2.5, 0, .9, "#3f74b4", .95, .3)
    leaf(o, "left", 4.2, 32, 2.6, .9, 3.3, "#4f5d66", "#d3b04c")
    for t, d in ((14, 33), (20, 33), (30, 32), (40, 33)):
        o.block(t - .5, t + .5, d - .4, d + .4, 10.5, 13.0, "#b59a5c", "#6a6d70")
    o.block(22, 28, 28.5, 34.5, 10.6, 12.2, shell, "#8a9298")
    # the slide: a blue tube in coils round a grey mast, then down along the wall into the hall
    c0, e0, r0, coils, per = -2.6, 4.9, 2.7, 2.75, 24
    for k in range(round(coils * per)):
        q0, q1 = 2 * pi * k / per, 2 * pi * (k + 1.12) / per
        y = 11.4 - 6.6 * k / (coils * per)
        for low, high, grow, color in ((-.15, .95, 0, azure), (.1, .7, .16, "#3f78b8")):
            pts = [(c0 + (r0 + s) * cos(q), e0 + (r0 + s) * sin(q)) for s, q in ((-.6 - grow, q0), (.6 + grow, q0), (.6 + grow, q1), (-.6 - grow, q1))]
            ts, ds = [p[0] for p in pts], [p[1] for p in pts]
            o.block(min(ts), max(ts), min(ds), max(ds), y + low, y + high, color)
            o.j.blocks[-1].update(shape="prism", plan_m=[[round(v, 3) for v in p] for p in pts])
    o.block(c0 - .55, c0 + .55, e0 - .55, e0 + .55, -.5, 12.6, "#b4b8ba")
    o.j.blocks[-1]["shape"] = "column"
    o.block(c0 - 1.1, c0 + 1.1, e0 - 1.1, e0 + 1.1, -.5, .6, "#c9c6be")
    for k in range(4):
        o.block(-2.6, 3.2, e0 + 2.0, e0 + 2.1, 9.8 - 2.4 * k, 9.9 - 2.4 * k, "#a9adb0")
    o.block(-.3, 3.3, e0 - .6, e0 + .6, 11.2, 12.3, azure)
    slope_at = dict(shape="loft", axis="t", caps=[True, True])
    for low, high, grow, color in ((0, 1.1, 0, azure), (.25, .85, .16, "#3f78b8")):       # the last straight run along the glass
        o.block(c0, 9.0, 1.6 - grow, 2.8 + grow, 2.4 + low, 4.8 + high, color)
        o.j.blocks[-1].update(slope_at, ends_m=[[1.6 - grow, 2.8 + grow, 4.8 + low, 4.8 + high], [1.6 - grow, 2.8 + grow, 2.4 + low, 2.4 + high]])
    for low, high, color in ((2.4, 3.5, azure),):
        o.block(8.4, 9.6, 2.2, 3.4, low, high, color)
    for t in (2.0, 6.0):
        o.block(t - .12, t + .12, 2.1, 2.3, 0, 3.8, "#b4b8ba")
    add(o, 244224116, "Pływalnia, ul. Sucharskiego 15", [22.9922761, 53.8367366], [[3.1, 52.3, 3.3, 26], [4.2, 51.1, 26, 38.4], [2.6, 53.2, 38.4, 46.2]], dict(wall=shell, roof="#8f989e", plinth="#8a94a0"), "55 x 46 m over all; the hall rises from 9.6 m at the street to 14 m, the rear stands 6.4 to 10.6 m high.",
        "a white hall under a blue sheet roof that breaks into a low gable in the middle, tall panels of glass in yellow frames, a bowed bay with a coral band, round balconies on the ends, a glass porch on yellow posts and a blue slide that coils round a mast outside the wall. The sign is left out; the rear is estimated from one oblique picture.", "around 2000 by its shape.", base=.3)

    # --- Sucharskiego 6
    H6 = levels(15.5, n=5, step=2.82, foot=.85)
    wells6, fog = ((4.6, 7.4), (19.6, 22.4), (36.4, 39.2)), "#a9aebb"

    def six(o):
        for a, b in wells6:
            stair(o, "front", 0 if a < 29 else 1.95, a, b, H6, "#ddd8cb", porch=None, strip=True, door="#5f4a38")
            line = 0 if a < 29 else 1.95
            m = (a + b) / 2
            o.box("front", line, m - 2.2, m + 2.2, 0, 2.0, 2.75, 2.95, "#4a4340")
            for t in (m - 2.1, m + 2.1):
                o.box("front", line, t - .05, t + .05, 1.85, 1.95, 0, 2.75, "#4a4340")
        for side, line, a, b in (("left", 0, 0, 9.8), ("right", 45.87, 1.95, 11.75)):
            m = (a + b) / 2
            o.box(side, line, m - 1.9, m + 1.9, 0, .02, 6.9, 15.4, "#cfcbc4")
            o.box(side, line, m - 2.6, m + 1.9, 0, .02, 1.5, 4.5, salmon)
            o.text(side, line, m, 5.2, .62, "MJR H. SUCHARSKIEGO 6", "#5a5450", out=.06)
    checks = dict(accent=[salmon, fog], alternate=True, beside=.95)
    block(217424481, "Blok, ul. Sucharskiego 6", [22.9901857, 53.8370908], [(0, 29.9, 0, 9.8, H6), (29.9, 45.87, 1.95, 11.75, H6)],
          [("front", 0, 0, 4.6, "W+", 0, checks), ("front", 0, 7.4, 19.6, "W+ W+ W+ W+", 0, checks), ("front", 0, 22.4, 29.9, "W+ W+", 0, checks), ("front", 1.95, 29.9, 36.4, "W+ W+", 1, checks), ("front", 1.95, 39.2, 45.87, "W+ W+", 1, checks),
           ("back", 9.8, 0, 29.9, "W+ L w L W+ W+ L w L W+", 0), ("back", 11.75, 29.9, 45.87, "W+ L w L W+", 1)],
          dict(look, wall="#e6e0d0", plinth="#a39a8c", accent=[salmon, fog], beside=.8, colors=["#ece9de", "#e6e0d0"], rails=["#8a6f5a", "#7a6452", "#9aa29a", "#a88a6a"], glazed=6), "46 x 10 m in two halves that step by two metres, 15.5 m to the flat roof.",
          "five storeys in warm beige; salmon and grey-blue squares sit in turn beside the windows of the street side, black canopies on posts lead to the doors, loggias with wooden fronts look south, and both end walls carry the address over a salmon square.", prefab, six,
          stacks=[(t, 4.9 if t < 30 else 6.8, 15.8) for t in (6, 14, 21, 37, 43)])

    # --- Westerplatte 1a
    H1a = levels(16.1, n=5, step=2.82, foot=1.35)
    mint, peach = "#bccbb0", "#e3b79c"

    def one_a(o):
        for a, b in ((11.0, 13.8), (23.0, 25.8)):
            stair(o, "right", 10, a, b, H1a, "#c4cfb4", porch="#d9d6b8", cover="#5a4038", deep=1.5, door="#6a3f34")
        paint(o, "front", 0, (6.0, 7.2, 5.0, 16.0, mint), (0, 7.2, 4.4, 5.2, mint), (4.4, 6.0, 8.6, 16.0, peach, .015))
        paint(o, "back", 30.15, (3.4, 4.6, 5.0, 16.0, mint), (3.4, 10, 4.4, 5.2, mint), (4.6, 6.2, 11.4, 14.6, peach, .015))
        o.text("front", 0, 5.2, 10.6, 1.0, "1A", "#8a4f44", out=.06)
        o.text("back", 30.15, 5.4, 10.2, 1.0, "1A", "#8a4f44", out=.06)
        o.text("back", 30.15, 5.2, 8.7, .55, "OBR. WESTERPLATTE", "#8a4f44", out=.06)
    block(217424468, "Blok, ul. Obrońców Westerplatte 1a", [22.9893683, 53.8371631], [(0, 10, 0, 30.15, H1a), (10, 15, .1, 5.7, H1a)],
          [("left", 0, 0, 30.15, "W L W P W P w P W P W", 0), ("right", 10, 5.7, 11, "W", 0), ("right", 10, 13.8, 23, "W W W", 0), ("right", 10, 25.8, 30.15, "W", 0), ("right", 15, .1, 5.7, "W", 1), ("back", 5.7, 10.1, 15, "W", 1)],
          dict(look, wall="#ebe9d8", plinth="#c08a68", rails=["#a08468", "#cfc8b8", "#8a7a68", "#d9d4c4", "#6f8f80"], colors=["#ebe9d8"], glazed=7), "10 x 30 m with a spur of 5 x 5.6 m, 16 m to the flat roof.",
          "five storeys in pale lime over a terracotta base, balconies of wood and white boards on the south-east side, bands of mint and a peach field on the end walls round the number. The side with the stairs was not seen.", prefab, one_a, stacks=[(5, t, 16.3) for t in (5, 12, 19, 25)])

    # --- Sucharskiego 2: a shop of grey panels wrapped round a block of five storeys
    H2, HS, HD = levels(14.9, n=5, step=2.82, foot=.3), dict(top=5.1, n=1, step=3, foot=.3), dict(top=4.9, n=1, step=3, foot=.3)
    ice, panel = "#a9c3ce", "#c3c5c8"

    def two(o):
        for side, line, a, b in (("front", .9, 6.4, 49.2), ("left", 6.4, .9, 15), ("right", 49.2, .9, 26)):
            o.box(side, line, a, b, 0, .05, 3.5, 5.15, "#b4b7bb")
            for y in (4.05, 4.6):
                o.box(side, line, a, b, .05, .06, y, y + .03, "#8f9397")
            n = round((b - a) / 3)
            for k in range(1, n):
                t = a + (b - a) * k / n
                o.box(side, line, t - .015, t + .015, 0, .06, .5, 5.1, "#9b9fa3")
            o.box(side, line, a, b, 0, .06, -.5, .45, "#6f7276")
        o.box("front", .9, 11.9, 23.8, 0, .9, 2.9, 3.6, "#e4e5e6")                      # the roller gate under its white hood
        o.box("front", .9, 12.3, 23.4, 0, .07, .3, 2.9, "#b9bbbe")
        for t in (12.3, 17.8, 23.3):
            o.box("front", .9, t - .05, t + .05, .05, .12, .3, 2.9, "#4a4d50")
        pane(o, "front", .9, 44.6, 49, .2, 3.1, "#5a5d60", panes=4)                     # glass only at the corner with the entrance
        o.block(49.2, 51.3, .8, 26, 3.6, 4.0, "#d9dadb")                                # the canopy along the car park
        for d in (1.2, 6.5, 12, 17.5, 23, 25.6):
            o.block(50.95, 51.2, d - .12, d + .12, -.5, 3.6, "#c4c6c8")
        for a, b in ((2, 6), (12.6, 24.5)):
            pane(o, "right", 49.2, a, b, .3, 3.1, "#5f6468", panes=max(3, round((b - a) / 1.3)))
        o.box("right", 49.2, 7.2, 11.4, 0, .5, 0, 3.4, "#e0b93c")
        pane(o, "right", 49.7, 7.5, 11.1, .1, 2.9, "#4a4d50", panes=4)
        o.block(0, 6.4, 14.6, 26.05, 4.0, 4.3, "#e6e6e4")                               # the loading bays
        o.block(1.2, 6.4, 15.4, 25.4, -.5, .9, "#8f8f8c")
        for d in (14.9, 20.3, 25.7):
            o.block(.1, .3, d - .1, d + .1, -.5, 4.0, "#b4b7ba")
        for d in (17.2, 23):
            o.box("left", 6.9, d - 1.1, d + 1.1, 0, .06, .9, 3.2, "#5a5f66")
        for t in (9.4, 16.6, 25.4, 32.6, 41.6):                                        # paler fields standing out from the blue wall
            o.box("front", 15.2, t - 1.7, t + 1.7, 0, .06, 5.2, 14.85, "#c6d8de")
        o.box("front", 15.2, 6.9, 45.9, 0, .12, 5.0, 5.6, ice)                          # the storey behind the roof of the shop has no windows
        o.box("right", 45.9, 16, 25.2, 0, .12, 6.2, 14.4, "#b5d0dc")
        for y in (8.2, 10.3, 12.4):
            o.box("right", 45.9, 16, 25.2, .12, .13, y, y + .04, "#7f9fae")
        for k in range(5):
            o.box("right", 45.9, 16 + 2.3 * k - .02, 16 + 2.3 * k + .02, .12, .13, 6.2, 14.4, "#7f9fae")
    block(232511169, "Blok nad sklepem, ul. Sucharskiego 2", [22.9887408, 53.8373157], [(6.9, 45.9, 15.2, 26.05, H2), (6.4, 49.2, .9, 15.2, HS), (45.9, 49.2, 15.2, 26.05, HD)],
          [("front", 15.2, 6.9, 45.9, "W W W W W W W W W W W W W", 0), ("back", 26.05, 6.9, 45.9, "W P W B W W B W W B W P W", 0)],
          dict(look, wall=ice, plinth="#8f9aa0", rails=["#6f6a66", "#8a8478", "#d9d4c4"], slab="#b9bcbe", colors=[ice, "#c6d8de"], rim="#8f9aa0", glazed=6), "39 x 11 m and 14.9 m high, standing behind and over a shop of 43 x 14 m and 5.1 m.",
          "five storeys in pale blue with lighter fields rise behind a flat shop clad in grey panels: a canopy on grey posts and a yellow frame round its entrance, a hooded roller gate towards the street, loading bays in white at the other end. Signs and pictures are left out; the south side was seen only at its edge.", "1980s block by its shape, the shop wrapped round it after 2000.",
          two, stacks=[(t, 21, 15.1) for t in (12, 20, 28, 37)])
    for body in E[-1]["params"]["bodies"][1:]:
        body["color"] = panel

    # --- Westerplatte 1b: the long house under a green roof
    H1b = dict(top=12.95, n=4, step=2.7, foot=2.0)
    straw, moss, fir = "#d8c8a4", "#8fae84", "#3f5f54"

    def one_b(o):
        o.roof("gable", "parallel", (0, 66.9, 3.83, 16.2), 13.05, 18.85, .5, color=fir, gable=straw, verge_m=.35)
        o.roof("gable", "perpendicular", (29.1, 37.7, 2.35, 17.1), 15.5, 18.95, .45, color=fir, gable=moss, verge_m=.4)
        o.box("front", 3.83, 0, 29.1, 0, .04, -.5, 1.3, "#7f9f78")
        for a, b in ((6.0, 9.5), (19.8, 23.3)):
            m = (a + b) / 2
            for k in range(3):
                pane(o, "front", 3.83, m - .65, m + .65, 4.1 + 2.7 * k, 4.8 + 2.7 * k, PALE, panes=1)
            o.box("front", 3.83, a, b, 0, 2.1, -.5, 2.7, "#8fa886")
            o.box("front", 3.83, a - .2, b + .2, 0, 2.4, 2.7, 2.95, fir)
            leaf(o, "front", 1.73, m, 1.5, .1, 2.3, "#4a4a44", "#2f3a34", steps=1)
        for k in range(4):                                                              # the green bay: windows on the street, balconies in the yard
            for t in (31.4, 35.4):
                pane(o, "front", 2.35, t - .75, t + .75, 2.9 + 2.7 * k, 4.35 + 2.7 * k, PALE)
        for t in (32.2, 34.6):
            pane(o, "front", 2.35, t - .45, t + .45, 14.0, 15.4, PALE, panes=1)
            pane(o, "back", 17.1, t - .45, t + .45, 14.0, 15.4, PALE, panes=1)
        o.block(37.7, 66.9, 0, 3.83, -.5, 4.3, "#d3c7a8")                               # the row of shops under a steep sheet
        for low, color in ((4.3, "#8fa39a"), (4.36, fir)):
            o.block(37.6, 67.0, -.35, 3.83, low, 8.2, color)
            o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[37.6, 67.0, low - .1, low], [37.6, 67.0, low + 3.7, low + 3.8]], caps=[True, True])
        for k in range(6):
            c = 40.1 + 4.85 * k
            pane(o, "front", 0, c - 1.5, c + .5, .5, 2.8, "#5f6f66", panes=2)
            leaf(o, "front", 0, c + 1.35, 1.0, .15, 2.4, "#4a5a52", steps=1)
        for side, line, places, base, deep in (("front", 3.83, (3, 11.5, 17.5, 26), 0, 1), ("back", 16.2, (3.5, 18.5, 26, 41, 52, 64), 0, -1)):
            for t in places:                                                            # roof windows
                for low, grow, color in ((0, .08, "#5a605c"), (.05, 0, "#5a6a74")):
                    d0, d1 = sorted((line + deep * 2.2, line + deep * 3.6))
                    ya, yb = 13.05 + .94 * 2.2 + .12 + low, 13.05 + .94 * 3.6 + .12 + low
                    if deep < 0:
                        ya, yb = yb, ya
                    o.block(t - .5 - grow, t + .5 + grow, d0 - grow, d1 + grow, min(ya, yb), max(ya, yb) + .06, color)
                    o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[t - .5 - grow, t + .5 + grow, ya, ya + .06], [t - .5 - grow, t + .5 + grow, yb, yb + .06]], caps=[True, True])
        for a, b in ((6.0, 14.8), (43.6, 47.1), (54, 62.8)):                             # gables over the stacks of balconies
            dormer(o, "back", 16.2, (a + b) / 2, b - a, 12.9, 13.6, 15.6, straw, fir, deep=3.2, out=.1, window=False)
        for a, b, n in ((.6, 5.6, 2), (15.2, 28.4, 4), (38.4, 43.2, 2), (47.6, 53.4, 2)):
            garages(o, "back", 16.2, a, b, n, "#7a4a44", top=1.95)
        o.box("back", 17.1, 32.2, 34.6, 0, 1.6, 2.5, 2.7, fir)
        leaf(o, "back", 17.1, 33.4, 1.6, .2, 2.3, "#4f6f5f", steps=1)
        o.shape("right", 66.9, [(4.2, 13.1), (15.8, 13.1), (10, 18.5)], moss, out=.03, rows=14)
        for d in (8.2, 11.8):
            pane(o, "left", 0, d - .5, d + .5, 14.2, 15.5, PALE, panes=1)
    green = dict(rails=["#8fb48a", "#e0b24a", "#8fb48a", "#d9a640", "#a5c09a"], slab="#8fae84", cap="#3a3f3c", out=1.5)
    block(237779789, "Długi dom pod zielonym dachem, ul. Obrońców Westerplatte 1b", [22.9888723, 53.8372721], [(0, 66.9, 3.83, 16.2, H1b), (29.1, 37.7, 2.35, 17.1, dict(H1b, top=15.4))],
          [("front", 3.83, 0, 6, "W W", 0), ("front", 3.83, 9.5, 19.8, "W w w W", 0), ("front", 3.83, 23.3, 29.1, "W W", 0), ("front", 3.83, 37.7, 66.9, "W W w W W w W W w W", 0), ("left", 0, 3.83, 16.2, "_ W _ W _", 0),
           ("back", 16.2, 0, 6, "W W", 0), ("back", 16.2, 6, 14.8, "P P", 0, green), ("back", 16.2, 14.8, 29.1, "W W P W", 0, green), ("back", 17.1, 29.1, 37.7, "P P", 1, green), ("back", 16.2, 37.7, 43.6, "W W", 0), ("back", 16.2, 43.6, 47.1, "P", 0, green), ("back", 16.2, 47.1, 54, "W W", 0), ("back", 16.2, 54, 62.8, "P P", 0, green), ("back", 16.2, 62.8, 66.9, "W", 0)],
          dict(look, wall=straw, plinth="#8f9f84", colors=[straw], rim=fir), "66.9 x 12.4 m with a cross bay of 8.6 m, 13 m to the eaves and 18.9 m to the ridge.",
          "four storeys in straw yellow under a long green roof with roof windows; a green bay with a gable of its own in the middle, balconies in green and yellow over garages on the yard side, small green porches on the other and a row of shops under steep sheet. The boards with advertisements on the end wall are left out.", "1995 to 2008 by its shape.", one_b)

    # --- Sucharskiego 8c, 8d, 8e, 10a, 10 and the grey office by the main road: each with roofs of its own
    def lie(o, t0, t1, d0, d1, y0, y1, color, thick=.16, far=None):
        """A sloping sheet from height y0 at d0 to y1 at d1; `far` gives other ends for d1."""
        a, b = far or (t0, t1)
        o.block(min(t0, a), max(t1, b), d0, d1, min(y0, y1), max(y0, y1) + thick, color)
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[t0, t1, y0, y0 + thick], [a, b, y1, y1 + thick]], caps=[True, True])

    def slope_wall(o, t0, t1, d0, d1, y0, y1, color):
        """A part of the house whose top follows the roof."""
        o.block(t0, t1, d0, d1, 0, max(y0, y1), color)
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[t0, t1, 0, y0], [t0, t1, 0, y1]], caps=[True, True])

    def arched(o, side, line, at, width, low, high, frame=PALE):
        r = width / 2
        curve = [(at + r * cos(pi * k / 10), high + r * .8 * sin(pi * k / 10)) for k in range(11)]
        big = [(at + (r + .1) * cos(pi * k / 10), high + (r * .8 + .1) * sin(pi * k / 10)) for k in range(11)]
        o.shape(side, line, big, frame, out=.05, rows=10)
        o.shape(side, line, curve, GLASS, out=.065, rows=10)
        pane(o, side, line, at - r, at + r, low, high, frame)
        o.box(side, line, at - .03, at + .03, 0, .08, high, high + r * .8, frame)

    aged = "1990s to 2000s by its shape."
    # the chemist's: the plan narrows towards the car park and the eaves climb with it
    o = today._School(h)
    lake, bark = "#8fb1c4", "#463d39"
    o.body(0, 6.45, 1.45, 9.9, 5.6, plinth_m=.4)
    o.body(1.2, 6.45, 0, 11.35, 5.4, plinth_m=.4)
    o.block(6.4, 13.3, 1.45, 9.9, 0, 7.5, lake)
    o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[1.45, 9.9, 0, 5.6], [3.88, 7.15, 0, 7.45]], caps=[True, True])
    for k in (0, 1):                                                                    # the two slopes over the narrowing half
        edge, tip, top = (1.0, 3.5, 5.67) if k == 0 else (10.35, 7.55, 5.67)
        a, b, c = 5.28, 7.28, 8.98
        if k == 0:
            lie(o, -.3, 6.4, edge, tip, a, b, bark, far=(-.3, 13.75))
            lie(o, -.3, 13.75, tip, top, b, c, bark)
        else:
            lie(o, -.3, 13.75, top, tip, c, b, bark)
            lie(o, -.3, 13.75, tip, edge, b, a, bark, far=(-.3, 6.4))
    o.roof("gable", "perpendicular", (1.2, 6.45, 0, 11.35), 5.45, 7.6, .4, color=bark, gable=lake, verge_m=.35)
    for t in (2.7, 5.0):
        arched(o, "front", 0, t, 1.15, 4.0, 5.0)
    arched(o, "front", 0, 3.2, 1.5, 1.1, 2.5)
    for t in (2.6, 5.1):
        many(o, "back", 11.35, (t,), 1.2, (1.1, 4.0), 1.4)
    for a, b in ((7.6, 9.4), (10.6, 12.2)):                                             # windows in the slanting walls
        for near in (True, False):
            f = (lambda x: 1.45 + (x - 6.4) * .352) if near else (lambda x: 9.9 - (x - 6.4) * .3986)
            s = -1 if near else 1
            for out, grow, color in ((.05, .08, PALE), (.07, 0, GLASS)):
                pts = [(a - grow, f(a - grow)), (b + grow, f(b + grow)), (b + grow, f(b + grow) + s * out), (a - grow, f(a - grow) + s * out)]
                o.block(a - grow, b + grow, min(q[1] for q in pts), max(q[1] for q in pts), 1.1 - grow, 2.6 + grow, color)
                o.j.blocks[-1].update(shape="prism", plan_m=[[round(v, 3) for v in q] for q in pts])
    leaf(o, "right", 13.3, 5.5, 1.5, .45, 2.75, "#dfe6e8", PALE, steps=2)
    pane(o, "right", 13.3, 4.85, 6.15, 2.8, 3.3, PALE)
    o.box("right", 13.3, 4.1, 6.95, 0, .9, 3.5, 3.65, "#b9c4c8")
    arched(o, "right", 13.3, 5.5, 1.5, 4.6, 5.5)
    for t, d in ((.6, 3.4), (6.2, 3.6)):
        stack(o, t, d, 6.5, 10.1, (.7, .7), "#4a4340")
    lie(o, 8.6, 9.4, 3.6, 4.4, 7.5, 8.05, "#5a6a74", .2)
    add(o, 1107489516, "Apteka, ul. Sucharskiego 8c", [22.9902564, 53.8370841], [[0, 1.2, 1.45, 9.9], [1.2, 6.45, 0, 11.35], [6.45, 8.8, 2.35, 8.9], [8.8, 11, 3.15, 8.05], [11, 13.3, 3.9, 7.1]], dict(wall=lake, roof=bark, plinth="#8a9aa4"), "13.3 x 11.4 m, its far end only 3.3 m wide, 5.6 m to the low eaves and 9 m to the ridge.",
        "lake blue under dark brown tiles: the plan narrows to the car park, so the eaves climb with the wall and the end reads as a steep gable; windows under round arches. The sign is left out.", aged, base=.15)

    # the house that was never finished: bare white blocks, holes for windows, no roof
    o = today._School(h)
    bare, joint, hole = "#cdccc6", "#a8a69e", "#38332f"
    o.body(0, 7.7, 0, 18.2, 7.2, plinth_m=.7)
    o.body(7.7, 11.9, 3.3, 18.2, 6.9, plinth_m=.7)
    walls = (("front", 0, 0, 7.7, 7.2), ("front", 3.3, 7.7, 11.9, 6.9), ("right", 7.7, 0, 3.3, 7.2), ("right", 11.9, 3.3, 18.2, 6.9), ("left", 0, 0, 18.2, 7.2), ("back", 18.2, 0, 7.7, 7.2), ("back", 18.2, 7.7, 11.9, 6.9))
    for j, (side, line, a, b, top) in enumerate(walls):
        for k in range(1, 14):
            o.box(side, line, a, b, 0, .012, .7 + .48 * k, .7 + .48 * k + .025, joint)
            n = max(1, int((b - a) / 1.2))
            for i in range(n):
                t = a + .3 + 1.2 * i + (.6 if k % 2 else 0)
                if t < b:
                    o.box(side, line, t, t + .025, 0, .012, .7 + .48 * k - .48, .7 + .48 * k, joint)
        o.box(side, line, a, b, 0, .03, 3.55, 3.8, "#b3afa5")
    for side, line, a, b, low, high in (("front", 0, 1.0, 3.1, 4.9, 6.7), ("front", 3.3, 8.3, 10.7, 4.5, 6.6), ("front", 3.3, 8.8, 10.0, .3, 2.5), ("back", 18.2, 1.5, 3.2, 4.6, 6.2), ("back", 18.2, 5, 6.6, 4.6, 6.2), ("back", 18.2, 2.8, 4.8, .4, 2.7), ("left", 0, 4.5, 6.2, 4.6, 6.2)):
        o.box(side, line, a, b, 0, .03, low, high, hole)
        o.box(side, line, a - .3, b + .3, 0, .035, high, high + .22, "#a39f94")
    o.block(.3, 7.4, .3, 17.9, 7.1, 7.22, "#6f6a62")
    for t0, t1, d0, d1, low, high in ((0, 2.2, 0, .25, 7.2, 7.7), (7.45, 7.7, 0, 1.5, 7.2, 8.2), (0, .25, 9, 18.2, 7.2, 7.7), (9.5, 11.9, 3.3, 3.55, 6.9, 7.4)):
        o.block(t0, t1, d0, d1, low, high, bare)
    add(o, 237779697, "Niedokończony dom z pustaków, ul. Sucharskiego 8d", [22.9904367, 53.837067], [[0, 7.7, 0, 18.2], [7.7, 11.9, 3.3, 18.2]], dict(wall=bare, roof="#8a857c", plinth="#a39f96"), "12 x 18.2 m, the walls about 7 m high.",
        "a shell of bare white blocks with empty window holes and no roof, its joints open to the weather. It stood like this in September 2024. The yard side is estimated.", "shell of the 1990s or 2000s.", base=.1)

    # the corner shop under a mansard of sheet
    o = today._School(h)
    tin, chalky = "#93a0ab", "#d6d7d8"
    o.body(0, 6.7, 0, 20.7, 8.2, plinth_m=.9, mansard_m=4.0, mansard_in_m=.75, mansard_sides=["left", "front", "back"])
    o.body(6.7, 9.8, 2.5, 20.7, 8.1, plinth_m=.9, mansard_m=3.9, mansard_in_m=.75, mansard_sides=["front", "back"])
    for side, line, a, b in (("left", 0, 0, 20.7), ("front", 0, 0, 6.7), ("front", 2.5, 6.7, 9.8), ("back", 20.7, 0, 9.8), ("right", 6.7, 0, 2.5)):
        o.box(side, line, a, b, 0, .22, 4.05, 4.25, "#5f4a40")
    for side, line, places in (("left", 0, (2.2, 4.2, 8.3, 10.3, 14.4, 16.4, 19.0)), ("front", 0, (2.1, 4.5)), ("front", 2.5, (8.2,)), ("back", 20.7, (2.5, 6.8))):
        for t in places:                                                                # upright windows standing out of the slope
            o.box(side, line, t - .8, t + .8, -1.1, .3, 5.1, 7.1, "#a9b4bd")
            pane(o, side, outwards(side, line, .3), t - .62, t + .62, 5.35, 6.9, PALE)
    for t, w in ((4.6, 1.8), (9.2, 2.2), (13, 1.4), (17.6, 2.2)):
        pane(o, "left", 0, t - w / 2, t + w / 2, 2.0 if w > 2 else 1.4, 3.1, "#6f7a80", panes=2)
    for d in (7.6, 12):
        o.box("left", 0, d - .4, d + .4, 0, .35, 3.1, 3.75, "#e2e3e2")
    pane(o, "front", 0, .9, 3.4, 1.9, 3.4, "#5f6a70")
    for t in (1.4, 4.2):
        o.box("front", 0, t - .4, t + .4, 0, .02, .3, .75, "#7f8488")
    o.block(6.7, 9.8, .3, 2.5, -.5, 1.35, "#8a6f62")                                    # the landing and its stairs towards the pavement
    for k in range(6):
        o.block(9.8 + .3 * k, 10.1 + .3 * k, .6, 2.3, -.5, 1.35 - .2 * (k + 1), "#8a6f62")
    o.rail("front", 2.5, 6.8, 9.8, 2.1, 1.35, "#3f4246", 1.0, .25)
    leaf(o, "front", 2.5, 8.2, 1.4, 1.35, 3.5, "#dfe3e4", PALE)
    add(o, 237779615, "Narożny sklep pod blaszaną mansardą, ul. Sucharskiego 8e", [22.9905949, 53.837052], [[0, 6.7, 0, 20.7], [6.7, 9.8, 2.5, 20.7]], dict(wall=chalky, roof="#8f989e", sheet=tin, plinth="#a9abad"), "9.8 x 20.7 m, 4 m to the eaves and 8.2 m to the flat top.",
        "a low pale grey house whose upper floor leans back in blue-grey sheet with white windows in pairs; the entrance stands in a notch over a flight of brown steps. Signs are left out.", aged, base=.15)

    # the green house on the corner, its low annex, and the beige one that leans on it
    o = today._School(h)
    jade, zinc, rustic = "#a3b9a8", "#a7b0b4", "#8a4f3c"
    o.body(0, 9.45, 1.8, 15.4, 9.6, plinth_m=.5)
    o.body(0, 5, 0, 16.1, 8.9, plinth_m=.5)
    o.body(5, 9.45, 1.81, 16.1, 11.6, plinth_m=.5)
    o.roof("gable", "parallel", (0, 9.45, 1.0, 15.4), 9.75, 16.05, .3, color=zinc, gable=jade, verge_m=.2)
    for a, b, d0, d1, eave, top in ((0, 5, 0, 7, 9.0, 11.2), (5, 9.45, 1.8, 8, 11.9, 13.85), (0, 4.9, 9, 16.1, 11.0, 13.4), (4.95, 9.45, 9, 16.1, 11.2, 13.4)):
        o.block(a, b, d0 + .02, d1 - .02, 8, eave - .05, jade)
        o.roof("gable", "perpendicular", (a, b, d0, d1), eave, top, .3, color=zinc, gable=jade, verge_m=.35)
    for side, line, cols, sills in (("front", 0, (1.5, 3.5), (1.2, 4.1, 6.9)), ("front", 1.8, (7.2,), (1.2, 4.1, 6.9, 9.8)), ("back", 16.1, (2.4, 7.2), (6.9, 9.7)), ("back", 16.1, (1.6, 3.4, 6.4, 8.2), (4.1,)), ("back", 16.1, (2.4, 7.0), (1.2,))):
        many(o, side, line, cols, 1.6 if len(cols) == 1 or sills[0] == 6.9 else 1.15, sills, 1.4, frame=rustic)
    many(o, "right", 9.45, (4.2, 8.4, 12.6), 1.2, (1.2, 4.1, 6.9), 1.4, frame=rustic)
    for t in (4.95,):
        o.box("back", 16.1, t - .06, t + .06, .02, .14, .3, 11.2, rustic)
    stack(o, 3.4, 8.2, 15.2, 17.0, (.9, .6), "#8a5a48")
    add(o, 237779790, "Wysoki zielony dom, ul. Sucharskiego 10a", [22.990928, 53.837021], [[0, 5, 0, 16.1], [5, 9.45, 1.8, 16.1]], dict(wall=jade, roof=zinc, plinth="#7f9084"), "9.5 x 16 m, the gables 11 to 14 m high and the ridge at 16 m.",
        "sage green under grey sheet, two tall gables with brown edges to the front and two to the yard, brown windows, tall spruces before it.", aged, base=.15)

    o = today._School(h)
    o.body(0, 6.4, 0, 3.9, 3.1, plinth_m=.4)
    lie(o, -.3, 6.7, -.1, 4.3, 4.15, 3.1, zinc, .12)
    slope_wall(o, 0, 6.4, 0, 3.9, 4.1, 3.2, jade)
    pane(o, "back", 3.9, 1.0, 2.4, 1.0, 2.5, rustic)
    leaf(o, "back", 3.9, 4.6, 1.0, .1, 2.3, "#5f6f64", rustic, steps=1)
    pane(o, "right", 6.4, 1.2, 2.6, 1.1, 2.4, rustic)
    add(o, 439564827, "Parterowa przybudówka, ul. Sucharskiego 10a", [22.9908307, 53.8370297], [[0, 6.4, 0, 3.9]], dict(wall=jade, roof=zinc, plinth="#7f9084"), "6.4 x 3.9 m, 4 m high.", "a low lean-to of the same sage green under grey sheet.", aged, base=.15)

    o = today._School(h)
    almond, steel2 = "#d8d0bf", "#a3adb2"
    o.body(0, 9.55, 1.8, 12.4, 7.0, plinth_m=.4)
    o.body(3.1, 9.55, 12.4, 19.6, 4.0, plinth_m=.4)
    o.body(0, 5.15, 0, 4, 5.9, plinth_m=.4)
    slope_wall(o, 0, 9.55, 1.8, 9, 7.0, 13.2, almond)
    slope_wall(o, 0, 9.55, 9, 12.4, 13.2, 10.25, almond)
    slope_wall(o, 3.1, 9.55, 12.4, 19.6, 10.25, 4.0, almond)
    lie(o, -.25, 9.7, 1.3, 9, 6.65, 13.3, steel2)
    lie(o, -.25, 9.7, 9, 12.6, 13.3, 10.2, steel2)
    lie(o, 2.85, 9.7, 12.6, 20.0, 10.2, 3.7, steel2)
    o.roof("gable", "perpendicular", (0, 5.15, 0, 4.2), 6.0, 7.95, .35, color=steel2, gable=almond, verge_m=.4)
    o.block(5.2, 9.5, 1.78, 5.5, 0, 9.1, almond)
    o.roof("gable", "perpendicular", (5.15, 9.6, 1.78, 6.0), 9.1, 10.65, .3, color=steel2, gable=almond, verge_m=.4)
    o.block(4.4, 7.8, 17.2, 19.65, 0, 5.3, almond)
    o.roof("gable", "perpendicular", (4.4, 7.8, 15.6, 19.65), 5.3, 6.85, .35, color=steel2, gable=almond, verge_m=.4)
    o.box("front", 0, .5, 4.6, 0, .04, .3, 3.0, "#9a7460")                              # brick round the door
    leaf(o, "front", 0, 3.2, 1.2, .5, 2.7, "#5a4038", "#4a3a34", steps=3)
    many(o, "front", 0, (2.5,), 1.8, (4.3,), 1.4)
    many(o, "front", 1.78, (7.4,), 1.5, (1.1, 4.2, 7.1), 1.4)
    for d in (4.5, 7.5, 10.5):
        many(o, "left", 0, (d,), 1.2, (1.1, 4.2), 1.4)
    many(o, "left", 0, (8.6,), 1.1, (7.6,), 1.3)
    o.box("back", 19.65, 4.8, 7.4, 0, .06, 0, 2.5, "#6a3f34")
    many(o, "back", 19.65, (6.1,), 1.3, (3.4,), 1.2)
    many(o, "left", 3.1, (14.2, 17), 1.1, (1.1,), 1.3)
    for t, d in ((2.2, 5.2), (4.6, 10.2), (6.0, 13.4), (8.0, 13.4), (7.2, 10.2)):       # roof windows
        y = (lambda x: 6.65 + (x - 1.3) * .8636) if d < 9 else (lambda x: 13.3 - (x - 9) * .87)
        lie(o, t - .4, t + .4, d, d + 1.1, y(d) + .17, y(d + 1.1) + .17, "#5a6a74", .07)
    stack(o, 6.4, 9.2, 12.4, 14.4, (.9, .6), "#8a5a48")
    add(o, 439564953, "Dom z gabinetami, ul. Sucharskiego 10", [22.9910681, 53.8370084], [[0, 5.15, 0, 12.4], [5.15, 9.55, 1.8, 19.6], [3.1, 5.15, 12.4, 19.6]], dict(wall=almond, roof=steel2, plinth="#9a8f80"), "9.6 x 19.6 m, the ridge at 13.3 m, the long roof falling to 4 m at the back.",
        "almond plaster under grey sheet: a low gable with the door framed in brick, a taller one beside it, and behind the ridge a roof that runs down to a garage under a little gable. The sign is left out.", aged, base=.15)

    # the grey office with the bowed end on Brzostowskiego
    o = today._School(h)
    cloud = "#c9ccce"
    o.body(0, 27.6, 0, 12.65, 7.5, plinth_m=.4)
    bow = [(27.5, 0), (32.06, 0), (32.11, 1.1), (31.76, 3.41), (31.33, 5.13), (30.77, 6.62), (29.62, 8.72), (27.5, 8.65)]
    for low, high, grow, color in ((-.5, 7.5, 0, cloud), (7.5, 7.85, .25, "#dfe1e2")):
        pts = [(x + (grow if x > 28 else 0), y + (-grow if y < .5 else grow if y > 8 else 0)) for x, y in bow]
        o.block(27.5, 32.4, -.3, 9.0, low, high, color)
        o.j.blocks[-1].update(shape="prism", plan_m=[[round(v, 3) for v in q] for q in pts])
    o.block(-.2, 27.6, -.2, 12.85, 7.4, 7.7, "#dfe1e2", "#8f9498")
    for (x0, y0), (x1, y1) in (((31.98, 1.9), (31.66, 3.8)), ((31.42, 4.8), (30.9, 6.3)), ((30.5, 7.15), (29.85, 8.3))):
        for low, high in ((.8, 3.2), (3.9, 6.8)):                                       # tall panes round the bow
            for out, grow, color in ((.09, .07, "#eef0f1"), (.11, 0, "#5f7f98")):
                long = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5
                ux, uy = (x1 - x0) / long, (y1 - y0) / long
                a, b = (x0 - ux * grow, y0 - uy * grow), (x1 + ux * grow, y1 + uy * grow)
                pts = [a, b, (b[0] + uy * out, b[1] - ux * out), (a[0] + uy * out, a[1] - ux * out)]
                o.block(min(q[0] for q in pts), max(q[0] for q in pts), min(q[1] for q in pts), max(q[1] for q in pts), low - grow, high + grow, color)
                o.j.blocks[-1].update(shape="prism", plan_m=[[round(v, 3) for v in q] for q in pts])
    many(o, "front", 0, (2.5, 6.2, 12.4, 17.5, 21.2, 24.9, 29.7), 1.9, (.9, 4.3), 1.7)
    many(o, "back", 12.65, (2.5, 6.8, 11.1, 15.4, 19.7, 24), 1.9, (.9, 4.3), 1.7)
    many(o, "left", 0, (3, 6.4, 9.8), 1.6, (.9, 4.3), 1.7)
    o.box("front", 0, 9.6, 15.2, 0, .7, 3.2, 3.5, "#dfe1e2")
    leaf(o, "front", 0, 12.4, 2.0, .15, 2.6, "#5f7f98", "#eef0f1", steps=1)
    add(o, 237779587, "Biurowiec z wygiętym narożem, ul. Brzostowskiego", [22.988348, 53.837446], [[0, 27.6, 0, 12.65], [27.6, 32.1, 0, 8.7]], dict(wall=cloud, roof="#8f9498", plinth="#8a8f93"), "32 x 12.7 m, two storeys, 7.5 m to the flat roof.",
        "pale grey, its end bowed towards the main road and filled with tall blue panes under a thin white cornice. Only the end on the road was seen; the long sides are estimated.", "2000s by its shape.", base=.1)

    GUGIK = next(s for e in E for s in e["sources"] if "GUGiK" in s["name"])
    for e in E:
        e["sources"] = [GUGIK, VIEW]
        e["params"] = mellow(e["params"])
    return E
