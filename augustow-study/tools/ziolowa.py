"""The estate between ulica Ziołowa, Ruciana and Miętowa: blocks of flats with boarded upper storeys, struts under the eaves and crossed rails, a timber town made new.
Read off Street View of July 2012 (Ziołowa 10, Ruciana 8) and June 2019 (Miętowa, from afar) and a satellite picture; roofs from the surface model."""
from baraki_most import LIC, URL, W, tools


def _seen(what, date):
    return {"name": f"Google Street View, {what} (looked at in a browser; visual reference only, not copied)", "url": URL, "license": LIC, "date": date}


OLD = _seen("ulica Ruciana, Ziołowa and Miętowa, July 2012", "2012-07")
FAR = _seen("Miętowa from ulica Widłakowa, June 2019, and its shell from ulica Miętowa, July 2012", "2019-06")


def dates():
    from market import dates as _dates
    out = _dates({"439564828": (2008, 2011, "block of flats, finished on the street pictures of 2012"), "439564821": (2010, 2012, "block of flats, its last corner being finished in July 2012"),
                  "1085184717": (2012, 2014, "block of flats, a bare shell in July 2012"), "1085184716": (2011, 2013, "block of flats, a bare shell in July 2012")})
    return out


def entries(h):
    import today
    from market import mellow
    k = tools(h, "Ruciana, Augustów")
    E, add, pane, leaf, stack, sheet, bush, slab = k.E, k.add, k.pane, k.leaf, k.stack, k.sheet, k.bush, k.slab

    def out_of(side):
        return -1 if side in ("front", "left") else 1

    def strut(o, side, line, t, y, reach, color, drop=1.0, wide=.12):
        """A slanted brace from the wall up to the eave."""
        far = line + out_of(side) * reach
        p, q = sorted((line, far))
        low, high = (y - drop, y) if p == line else (y, y - drop)
        if side in ("front", "back"):
            o.block(t - wide / 2, t + wide / 2, p, q, y - drop - .14, y, color)
            o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[t - wide / 2, t + wide / 2, low - .14, low], [t - wide / 2, t + wide / 2, high - .14, high]], caps=[True, True])
        else:
            o.block(p, q, t - wide / 2, t + wide / 2, y - drop - .14, y, color)
            o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[t - wide / 2, t + wide / 2, low - .14, low], [t - wide / 2, t + wide / 2, high - .14, high]], caps=[True, True])

    def crossed(o, side, line, a, b, out, y, color, high=1.0):
        """A rail of timber with crossed braces."""
        for v in (y + .08, y + high - .08):
            o.box(side, line, a, b, out - .07, out, v, v + .08, color)
        n = max(1, round((b - a) / 2.0))
        w = (b - a) / n
        for m in range(n + 1):
            t = min(b - .08, a + w * m)
            o.box(side, line, t, t + .08, out - .08, out, y, y + high + .02, color)
        for m in range(n):
            p, q = a + w * m + .06, a + w * (m + 1)
            for u, v in ((y + .12, y + high - .16), (y + high - .16, y + .12)):
                sheet(o, side, line, p, q, (u, u + .07), (v, v + .07), color, out - .02, out - .06)

    def balcony(o, side, line, a, b, y, deep, slab_c, rail, boards=None, part=.6):
        """A slab with a boarded parapet on one part and a crossed rail on the other; ends closed by the same rail."""
        o.box(side, line, a, b, 0, deep, y - .2, y, slab_c)
        m = a + (b - a) * part if boards else a
        if boards:
            o.box(side, line, a, m, deep - .08, deep + .02, y - .3, y + 1.0, boards, pattern="timber")
        if b - m > .5:
            crossed(o, side, line, m, b, deep, y, rail)
        for t in (a, b - .07):
            o.box(side, line, t, t + .07, 0, deep - .05, y + .9, y + 1.0, boards or rail)
            o.box(side, line, t, t + .07, 0, deep - .05, y + .1, y + .18, boards or rail)
            o.box(side, line, t, t + .07, deep / 2 - .03, deep / 2 + .03, y + .1, y + .95, boards or rail)

    def doors(o, side, line, c, y, frame):
        pane(o, side, line, c - 1.15, c - .1, y + .05, y + 2.2, frame, panes=1)
        pane(o, side, line, c + .0, c + 1.15, y + .85, y + 2.2, frame, panes=2)

    def facade(o, side, line, a, b, cells, S, floors=5):
        """A row of cells between a and b; widths are shares. w window, v two windows, s stairwell, b balconies, n nothing."""
        total, t = sum(c[1] for c in cells), a
        foot, step = S["foot"], S["step"]
        board_from = S["boards_from"]
        if foot + step * board_from < S["eave"] - 1:
            o.box(side, line, a, b, 0, .06, foot + step * board_from - .1, S["eave"], S["timber"], pattern="timber")
        if S.get("ground"):
            o.box(side, line, a, b, 0, .03, foot - .4, foot + step * S.get("ground_floors", 1) - .1, S["ground"])
        for kind, share in cells:
            p, q = t, t + (b - a) * share / total
            t, c = q, (p + q) / 2
            for f in range(floors):
                y = foot + step * f
                lift = .06 if f >= board_from else .03 if S.get("ground") and f == 0 else 0
                at = line + out_of(side) * lift
                if kind == "w":
                    pane(o, side, at, c - .6, c + .6, y + .85, y + 2.2, S["frame"], panes=2)
                    if S["shutters"] and f < board_from:
                        for s in (c - 1.0, c + .64):
                            o.box(side, at, s, s + .36, 0, .05, y + .82, y + 2.22, S["frame"])
                    if f == floors - 1 and S["shutters"]:
                        crossed(o, side, at, c - .7, c + .7, .3, y + .75, S["rail"], .9)
                elif kind == "v":
                    for s in (-(q - p) / 4, (q - p) / 4):
                        pane(o, side, at, c + s - .55, c + s + .55, y + .85, y + 2.2, S["frame"], panes=2)
                elif kind == "b":
                    doors(o, side, at, c, y, S["frame"])
                    if f == 0:
                        o.box(side, line, p + .15, q - .15, 0, S["deep"], -.4, y, S["base"])
                        if S["wall_terrace"]:
                            o.box(side, line, p + .15, c, S["deep"] - .12, S["deep"], y, y + .95, S["base"])
                            crossed(o, side, line, c, q - .15, S["deep"], y, S["rail"])
                        else:
                            crossed(o, side, line, p + .15, q - .15, S["deep"], y, S["rail"])
                    elif f < floors - 1 or not S["shutters"]:
                        balcony(o, side, line, p + .15, q - .15, y, S["deep"], S["slab"], S["rail"], S.get("parapet"), .55)
                    else:
                        crossed(o, side, at, c - 1.25, c + 1.25, .3, y + .02, S["rail"])
            if kind == "s":
                w = min(1.5, (q - p) / 2 - .35)
                for s in (-w - .35, w):
                    o.box(side, line, c + s, c + s + .35, 0, .16, 0, foot + step * 4 + .4, S["pilaster"])
                o.box(side, line, c - w, c + w, .0, .05, .0, foot + step * 4 + .4, S["stair"])
                for f in range(4):
                    pane(o, side, line + out_of(side) * .05, c - w + .12, c + w - .12, foot + step * f + 1.55, foot + step * (f + 1) + .95, S["stair_frame"], panes=3, transom=.5)
                leaf(o, side, line + out_of(side) * .05, c - .55, 1.1, .1, 2.25, S["stair_frame"], "#5d6a70")
                o.box(side, line, c - w - .5, c + w + .5, 0, 1.3, 2.5, 2.62, S["stair_frame"])
        n = max(2, round((b - a) / 2.1))
        if S["struts"]:
            for m in range(n + 1):
                strut(o, side, line, a + .1 + (b - a - .2) * m / n, S["eave"] - .38 * S["struts"] - .12, S["struts"], S["dark"], .8)

    def verge(o, side, line, a, b, eave, top, tiles, board, out=.7, over=.9):
        m = (a + b) / 2
        low = eave - over * (top - eave) / (m - a)
        for p, q, y0, y1 in ((a - over, m, low, top), (m, b + over, top, low)):
            sheet(o, side, line, p, q, (y0 - .12, y0 + .04), (y1 - .12, y1 + .04), tiles, out, -.1)
            sheet(o, side, line, p, q, (y0 - .24, y0 + .06), (y1 - .24, y1 + .06), board, out + .05, out)

    def dormer(o, side, at, wide, line, inner, y, top, S):
        """A boarded gablet with a window on the slope."""
        a, b = at - wide / 2, at + wide / 2
        p, q = sorted((line, inner))
        rect = (a, b, p, q) if side in ("front", "back") else (p, q, a, b)
        o.block(*rect, S["eave"] - .2, y, S["timber"])
        o.roof("gable", "perpendicular" if side in ("front", "back") else "parallel", rect, y, top, .3, color=S["roof"], gable=S["timber"])
        verge(o, side, line, a, b, y, top, S["roof"], S["dark"], .4, .3)
        pane(o, side, line, at - .6, at + .6, y - 1.05, y - .05, S["frame"], panes=2)

    def wing(o, rect, ridge, S, top, ends=(), pattern=True):
        o.body(*rect, S["eave"], color=S["wall"], plinth_m=S["foot"] - .3)
        o.roof("gable", ridge, rect, S["eave"], top, S["over"], color=S["roof"], gable=S["timber"], pattern="timber")
        t0, t1, d0, d1 = rect
        for side in ends:
            line, a, b = dict(front=(d0, t0, t1), back=(d1, t0, t1), left=(t0, d0, d1), right=(t1, d0, d1))[side]
            verge(o, side, line, a, b, S["eave"], top, S["roof"], S["dark"], .7, S["over"])

    # --- Ziołowa 10: white below, boarded above, with shutters
    Z = dict(wall="#ece9e1", timber="#a5683b", frame="#4a3128", rail="#4d3a30", slab="#d9d3c6", parapet="#a86a3c", base="#e4e0d6", pilaster="#d9b98a", stair="#5b3f36", stair_frame="#4a3a3a", dark="#4a2f26",
             roof="#6e4038", foot=.9, step=2.8, eave=14.9, boards_from=3, shutters=True, deep=1.45, struts=.95, over=1.0, wall_terrace=False)
    o = today._School(h)
    wing(o, (0, 12.8, 2.6, 47.9), "perpendicular", Z, 17.6, ("front", "back"))
    wing(o, (12.7, 63.7, 1.5, 14.0), "parallel", Z, 16.8, ())
    wing(o, (12.7, 32.5, 38.1, 50.8), "parallel", Z, 17.2, ("right",))
    wing(o, (45.6, 64.6, 38.1, 50.8), "parallel", Z, 17.2, ("left",))
    for n, (t0, t1, d0, d1) in enumerate(((64.3, 77.6, 9.0, 19.2), (65.7, 79.0, 19.0, 29.4), (67.1, 80.4, 29.2, 39.6), (68.6, 81.9, 39.4, 49.6))):  # the east wing stands askew: four steps
        wing(o, (t0, t1, d0, d1), "perpendicular", Z, 17.3, ("front",) if n == 0 else ("back",) if n == 3 else ())
        facade(o, "right", t1, d0, d1, (("b", 3.6), ("w", 2.6), ("b", 3.6)) if n % 2 else (("w", 2.4), ("s", 3.4), ("b", 3.6)), Z)
        facade(o, "left", t0, d0, d1, (("w", 2.4), ("b", 3.6), ("w", 2.4)), Z)
        if n in (0, 3):
            facade(o, "front" if n == 0 else "back", d0 if n == 0 else d1, t0, t1, (("w", 2.4), ("b", 3.6), ("w", 2.6), ("w", 2.4)), dict(Z, struts=0))
    for a, b in ((22.8, 27.1), (51.0, 55.3)):                                             # white bays with shuttered windows, balconies on both sides of them
        for line, inner, side in ((0, 1.6, "front"), (36.6, 38.2, "front")):
            o.body(a, b, line, inner, Z["eave"], color=Z["wall"], plinth_m=.6)
            facade(o, side, line, a, b, (("v", 1),), Z)
    S = dict(Z, struts=.95)
    for a, b, cells in ((14.4, 22.8, (("b", 1), ("b", 1))), (27.1, 51.0, (("b", 4.2), ("b", 4.2), ("w", 2.8), ("b", 4.2), ("w", 2.6), ("b", 4.2))), (55.3, 63.7, (("b", 1), ("b", 1)))):
        facade(o, "front", 1.5, a, b, cells, S)
    facade(o, "back", 14.0, 13, 63.6, (("b", 4), ("w", 2.6), ("s", 3.4), ("w", 2.6), ("b", 4), ("b", 4), ("w", 2.6), ("s", 3.4), ("w", 2.6), ("b", 4), ("w", 2.6), ("b", 4), ("s", 3.4), ("w", 2.6)), Z)
    facade(o, "left", 0, 2.6, 47.9, (("w", 2.6), ("v", 4.2), ("s", 3.4), ("v", 4.2), ("w", 2.6), ("w", 2.6), ("v", 4.4), ("s", 3.4), ("v", 4.2), ("w", 2.6), ("w", 2.6), ("v", 4), ("s", 3.4), ("w", 2.6)), Z)
    facade(o, "right", 12.8, 14.2, 38, (("b", 4), ("w", 2.6), ("b", 4), ("b", 4), ("w", 2.6), ("b", 4)), Z)
    facade(o, "front", 2.6, 0, 12.7, (("b", 3.6), ("w", 2.6), ("w", 2.6), ("w", 2.4)), dict(Z, struts=0))
    o.box("front", 2.6, 0, 4.0, 0, .05, .4, 9.2, Z["timber"], pattern="timber")               # the corner boarded from top to bottom
    facade(o, "back", 47.9, 0, 12.7, (("w", 2.4), ("w", 2.6), ("n", 1.2), ("w", 2.6)), dict(Z, struts=0))
    o.box("back", 47.9, 0, 4.2, 0, .05, .4, 9.2, Z["timber"], pattern="timber")
    for c in (1.15,):
        for f in range(3):
            pane(o, "back", 47.95, c - .6, c + .6, Z["foot"] + 2.8 * f + .85, Z["foot"] + 2.8 * f + 2.2, Z["frame"], panes=2)
    for a, b in ((14.5, 32.5), (45.6, 63.6)):
        facade(o, "back", 50.8, a, b, (("v", 5.6), ("s", 3.4), ("w", 2.8), ("w", 2.8)), Z)
        for t, w in ((a + 2.9, 4.6), (b - 3.6, 4.8)):                                     # one long boarded balcony on either side of the stairs, on the fourth floor
            balcony(o, "back", 50.8, t - w / 2, t + w / 2, 9.3, 1.3, Z["slab"], Z["rail"], Z["parapet"], .45)
        facade(o, "front", 38.1, a, b, (("b", 4), ("b", 4)) if 0 else (("b", 4), ("n", 4.6), ("b", 4)), Z)
    facade(o, "right", 32.5, 38.1, 50.8, (("w", 2.6), ("b", 4), ("w", 2.6)), dict(Z, struts=0))
    facade(o, "left", 45.6, 38.1, 50.8, (("w", 2.6), ("b", 4), ("w", 2.6)), dict(Z, struts=0))
    o.body(63.6, 66.4, 12, 40, 12.4, color=Z["wall"], plinth_m=.6)
    for t, d in ((6.4, 12), (6.4, 24), (6.4, 37), (20, 7.2), (34, 7.2), (47, 7.2), (59, 7.2), (23, 44.4), (55, 44.4), (71, 14), (74, 34), (75, 45)):
        stack(o, t, d, 15.5, 18.6, (1.9, .8), "#d9d4c8")
    grey = "#9aa0a3"                                                                      # the steel fence along Ruciana and Miętowa
    for side, line, a, b in (("front", 1.5, -4, 70), ("left", 0, -2.5, 49)):
        for m in range(int((b - a) / 2.5) + 1):
            o.box(side, line, a + 2.5 * m, a + 2.5 * m + .08, 4.5, 4.58, -.4, 1.5, grey)
        for m in range(int((b - a) / .6)):
            o.box(side, line, a + .6 * m, a + .6 * m + .06, 4.52, 4.56, .1, 1.5, grey)
        for y in (.3, 1.2):
            o.box(side, line, a, b, 4.5, 4.54, y, y + .06, grey)
    for m in range(9):
        for d in (53.2, 54.6):
            bush(o, 34 + 1.3 * m, d + .3 * (m % 2), .42, .75, "#3f5a35")
    add(o, 439564828, "Blok z drewnianymi szczytami, ul. Ziołowa 10", [22.9857082, 53.8319352], [list(b["rect_m"]) for b in o.bodies], dict(wall=Z["wall"], roof=Z["roof"], plinth="#7a5a50"),
        "82.6 x 50.8 m, eaves 14.9 m, ridges 16.8-17.6 m", "four wings round two courts: three white storeys with brown shutters, over them two storeys of level boards with struts under far-reaching eaves, balconies with boarded parapets and crossed rails, stairs behind tall strips of glass between sand-coloured pilasters. "
        "The east wing stands askew and is drawn in four steps; it and the courts were not seen and repeat the rest.", "finished on the pictures of July 2012.", base=.0)
    E[-1]["_seen"] = OLD

    # --- Ruciana 8: cream over ochre, green balconies, boarded top storey and a row of gablets
    R = dict(wall="#e7d295", timber="#a3673c", frame="#8a4a30", rail="#31493a", slab="#d8c489", base="#6d4d42", pilaster="#6d4d42", stair="#6d4d42", stair_frame="#4a4440", dark="#4a2f26", ground="#c68f50",
             roof="#6d413a", foot=.9, step=2.8, eave=14.9, boards_from=4, shutters=False, deep=1.35, struts=1.0, over=1.1, wall_terrace=True)
    o = today._School(h)
    wing(o, (0, 33.2, 0, 16.4), "parallel", R, 18.2, ("left", "right"))
    o.body(33.0, 42.4, 0, 16.9, 13.1, color=R["wall"], plinth_m=.6)                       # the flat-topped corner with a shop, boards over dark brick
    o.body(42.2, 48.8, 1.8, 16.9, 13.1, color=R["wall"], plinth_m=.6)
    o.body(48.7, 50.6, 8.0, 14.3, 13.4, color=R["wall"], plinth_m=.6)
    o.block(32.9, 48.95, -.12, 17, 13.1, 13.35, R["dark"], "#8b8782")
    for side, line, a, b in (("front", 0, 36.2, 42.4), ("front", 1.8, 42.4, 48.8), ("right", 48.8, 1.8, 8.0)):
        o.box(side, line, a, b, 0, .08, .0, 6.6, R["base"])
        o.box(side, line, a, b, 0, .08, 6.6, 13.1, R["timber"], pattern="timber")
        n = 2
        for m in range(n):
            c = a + (b - a) * (m + .5) / n
            for y in (4.4, 7.5, 10.3):
                pane(o, side, line + out_of(side) * .08, c - .75, c + .75, y, y + 1.4, R["frame"], panes=2)
            pane(o, side, line + out_of(side) * .08, c - 1.2, c + 1.2, .3, 2.7, "#4a4440", panes=3, transom=.75)
        o.box(side, line, a - .2, b + .2, 0, .8, 3.1, 3.25, "#3f302b")
    facade(o, "front", 0, 33.0, 36.2, (("w", 1),), dict(R, boards_from=3, eave=13.1, struts=0), 4)
    Y = dict(R, boards_from=9, eave=13.1, struts=0, ground_floors=2)
    o.box("right", 50.6, 8.0, 14.3, 0, .03, .5, 6.4, R["ground"])
    for f in range(1, 4):
        y = .9 + 2.8 * f
        doors(o, "right", 50.63, 11.1, y, R["frame"])
        balcony(o, "right", 50.6, 8.7, 13.6, y, 1.3, R["slab"], R["rail"])
    crossed(o, "right", 50.6, 8.2, 14.1, .02, 13.3, R["rail"])
    wing(o, (36.4, 50.9, 17, 50.5), "perpendicular", R, 17.3, ("front",))
    wing(o, (41.2, 57.0, 50.4, 81.0), "perpendicular", R, 17.7, ("front", "back"))
    row = (("w", 2.2), ("b", 4.1), ("b", 4.1), ("w", 2.2))
    for line, a, b in ((50.9, 17.0, 35.3), (50.9, 38.0, 50.4), (57.0, 50.5, 62.9), (57.0, 65.5, 81.0)):
        facade(o, "right", line, a, b, (("w", 2.2), ("b", 4.1), ("b", 4.1), ("w", 2.2), ("b", 4.1)) if b - a > 15 else (("b", 4.1), ("w", 2.2), ("b", 4.1)), R)
    for line, c in ((50.3, 15.65), (50.4, 36.65), (56.5, 64.2)):                          # stairwells in dark brick and glass
        facade(o, "right", line, c - 1.35, c + 1.35, (("s", 1),), dict(R, ground=None, boards_from=9, eave=13.1, struts=0, wall=R["base"]))
    for c in (19.5, 23.8, 28.1, 32.4, 40.5, 44.6, 48.6):
        dormer(o, "right", c, 2.7, 50.3, 45.5, 15.7, 16.9, R)
        dormer(o, "left", c, 2.7, 37.0, 42.0, 15.7, 16.9, R)
    for c in (53.5, 57.8, 62.1, 67.4, 71.7, 76.0):
        dormer(o, "right", c, 2.7, 56.4, 51.4, 15.8, 17.1, R)
        dormer(o, "left", c, 2.7, 41.8, 46.8, 15.8, 17.1, R)
    for c in (3.6, 8.0, 12.4, 18.0, 22.4, 26.8):
        dormer(o, "front", c, 2.7, .6, 6.0, 15.9, 17.2, R)
        dormer(o, "back", c, 2.7, 15.8, 10.4, 15.9, 17.2, R)
    facade(o, "front", 0, 0, 33.0, (("b", 4.1), ("b", 4.1), ("w", 2.2), ("s", 3.0), ("w", 2.2), ("b", 4.1), ("b", 4.1), ("w", 2.2), ("b", 4.1), ("s", 3.0)), R)
    facade(o, "left", 0, 0, 16.4, (("w", 2.2), ("b", 4.1), ("w", 2.2), ("w", 2.2)), dict(R, struts=0))
    facade(o, "back", 16.4, 0, 33, (("b", 4.1), ("w", 2.2), ("b", 4.1), ("b", 4.1), ("w", 2.2), ("b", 4.1), ("b", 4.1)), R)
    facade(o, "left", 36.4, 17, 50.4, (("b", 4.1), ("w", 2.2), ("b", 4.1), ("b", 4.1), ("w", 2.2), ("b", 4.1), ("b", 4.1)), R)
    facade(o, "left", 41.2, 50.6, 81, (("b", 4.1), ("w", 2.2), ("b", 4.1), ("b", 4.1), ("w", 2.2), ("b", 4.1)), R)
    facade(o, "back", 81.0, 41.3, 57, (("w", 2.2), ("b", 4.1), ("b", 4.1), ("w", 2.2)), dict(R, struts=0))
    for r in ((12.2, 36.5, 16.4, 32.7), (15.2, 36.5, 32.7, 38.7), (24.2, 36.5, 38.7, 50.6), (27.3, 41.3, 50.6, 56.9), (36.3, 41.3, 56.9, 74.8)):
        o.body(*r, 2.5, color="#a89c8c", plinth_m=.2)                                     # the garage under the garden of the court
        o.block(*r, 2.5, 2.62, "#8f9a6a", "#7d9152")
    for t, d in ((16, 24), (22, 28), (20, 34), (29, 30), (31, 42), (28, 46), (33, 24), (38.6, 60), (38.6, 68)):
        bush(o, t, d, .9, 4.2, "#547038", 2.4)
    for t, d in ((7, 8.2), (16, 8.2), (25, 8.2), (43.6, 22), (43.6, 31), (43.6, 42), (49.2, 56), (49.2, 64.5), (49.2, 73)):
        stack(o, t, d, 15.5, 19.0, (1.9, .8), "#d9d4c8")
    add(o, 439564821, "Kremowy blok z rzędem szczycików, ul. Ruciana 8", [22.9854177, 53.8320246], [list(b["rect_m"]) for b in o.bodies], dict(wall=R["wall"], roof=R["roof"], plinth=R["base"]),
        "57 x 81 m, eaves 14.9 m, ridges 17.3-18.2 m", "cream storeys over an ochre ground floor, a boarded top storey under far-reaching eaves on struts, a row of boarded gablets on the roof, dark green balconies with crossed rails, stairs in dark brick and glass, and a flat-topped corner with shops. The courts and the far end were not seen and repeat the rest.",
        "its last corner was being finished in July 2012.", base=.0)
    E[-1]["params"]["frame_turn_deg"] = 7.5
    E[-1]["_seen"] = OLD

    # --- Miętowa 4 and 6: the same family, paler, with dark balconies
    M = dict(R, wall="#eadfbd", ground="#e3d3a4", base="#8a5a48", pilaster="#8a5a48", stair="#8a5a48", rail="#34322f", timber="#8a4f3a", roof="#6f5a52", slab="#d9cdb0", wall_terrace=False)
    seen = "Seen only from afar in 2019 and as a bare shell in 2012: pale cream walls over a low brick foot, a red-brown top storey, dark balconies in stacks and gablets on the roof; the order of the windows follows the next block."
    o = today._School(h)
    wing(o, (0, 44.1, 0, 16.0), "parallel", M, 17.6, ("left", "right"))
    wing(o, (0, 16.6, 15.9, 37.2), "perpendicular", M, 17.3, ("back",))
    facade(o, "front", 0, 0, 44.1, (("b", 4.1), ("v", 4.0), ("s", 3.0), ("w", 2.2), ("b", 4.1), ("b", 4.1), ("w", 2.2), ("s", 3.0), ("v", 4.0), ("b", 4.1)), M)
    facade(o, "back", 16.0, 16.7, 44.1, (("b", 4.1), ("w", 2.2), ("b", 4.1), ("b", 4.1), ("v", 4.0), ("b", 4.1)), M)
    facade(o, "left", 0, 0, 37.2, (("w", 2.2), ("b", 4.1), ("v", 4.0), ("s", 3.0), ("b", 4.1), ("w", 2.2), ("b", 4.1), ("v", 4.0), ("b", 4.1)), M)
    facade(o, "right", 44.1, 0, 16, (("w", 2.2), ("b", 4.1), ("w", 2.2)), dict(M, struts=0))
    facade(o, "right", 16.6, 16, 37.2, (("w", 2.2), ("b", 4.1), ("b", 4.1), ("v", 4.0)), M)
    facade(o, "back", 37.2, 0, 16.6, (("w", 2.2), ("b", 4.1), ("w", 2.2)), dict(M, struts=0))
    for c in (21, 25.6, 30.2, 34.8, 39.4):
        dormer(o, "front", c, 2.7, .7, 5.5, 15.7, 16.9, M)
        dormer(o, "back", c, 2.7, 15.3, 10.5, 15.7, 16.9, M)
    for c in (5, 12):
        dormer(o, "front", c, 2.7, .7, 5.5, 15.7, 16.9, M)
    for c in (19, 24, 29, 34):
        dormer(o, "left", c, 2.7, .7, 5.5, 15.7, 16.9, M)
        dormer(o, "right", c, 2.7, 15.9, 11.1, 15.7, 16.9, M)
    for t, d in ((13, 7.9), (24, 7.9), (36, 7.9), (8.2, 20), (8.2, 31)):
        stack(o, t, d, 15.5, 18.5, (1.9, .8), "#cfc8ba")
    add(o, 1085184717, "Kremowy blok z ciemnymi balkonami, ul. Miętowa 4", [22.984584, 53.8322823], [list(b["rect_m"]) for b in o.bodies], dict(wall=M["wall"], roof=M["roof"], plinth=M["base"]), "44.1 x 37.2 m, eaves 14.9 m, ridges 17.3-17.6 m", seen, "a shell in July 2012.", base=.0)
    E[-1]["_seen"] = FAR
    o = today._School(h)
    wing(o, (0, 15.1, 0, 30.5), "perpendicular", M, 17.3, ("front", "back"))
    facade(o, "front", 0, 0, 15.1, (("w", 2.2), ("b", 4.1), ("w", 2.2)), dict(M, struts=0))
    facade(o, "back", 30.5, 0, 15.1, (("w", 2.2), ("b", 4.1), ("w", 2.2)), dict(M, struts=0))
    facade(o, "left", 0, 0, 30.5, (("b", 4.1), ("w", 2.2), ("b", 4.1), ("s", 3.0), ("b", 4.1), ("v", 4.0), ("b", 4.1)), M)
    facade(o, "right", 15.1, 0, 30.5, (("b", 4.1), ("v", 4.0), ("b", 4.1), ("b", 4.1), ("v", 4.0), ("b", 4.1)), M)
    for c in (4, 10, 16, 22, 27):
        dormer(o, "left", c, 2.7, .7, 5.3, 15.7, 16.9, M)
        dormer(o, "right", c, 2.7, 14.4, 9.8, 15.7, 16.9, M)
    for d in (7, 15, 24):
        stack(o, 7.5, d, 15.5, 18.4, (1.9, .8), "#cfc8ba")
    add(o, 1085184716, "Kremowy blok z ciemnymi balkonami, ul. Miętowa 6", [22.9844857, 53.8323128], [list(b["rect_m"]) for b in o.bodies], dict(wall=M["wall"], roof=M["roof"], plinth=M["base"]), "15.2 x 30.6 m, eaves 14.9 m, ridge 17.3 m", seen, "a shell in July 2012.", base=.0)
    E[-1]["_seen"] = FAR
    GUGIK = next(s for e in E for s in e["sources"] if "GUGiK" in s["name"])
    for e in E:
        e["sources"] = [GUGIK, e.pop("_seen")]
        e["params"] = mellow(e["params"])
    return E
