"""The western corner of Baraki, between the lock and Kozi Rynek: ulica Waryńskiego from 1 to 30, Śluzowa, Saperów, Stawy, Krótka, Flisaków and Retmańska, with the inn by the pond.
Read off Street View: Waryńskiego and Saperów of September 2024, the other streets of July 2012, the only year there is; the inn off a photograph of November 2024 on its map page."""
import spolem
from market import dates as _dates
from plain import spruce
from przemyslowa import thujas as hedge_row
from swierkowa import thujas

URL, LIC = "https://www.google.com/maps", "(c) Google; consulted as reference"
NEW = {"name": "Google Street View, ulica Waryńskiego and ulica Saperów, September 2024 (looked at in a browser; visual reference only, not copied)", "url": URL, "license": LIC, "date": "2024-09", "status": "Observed"}
OLD = {"name": "Google Street View, Śluzowa, Stawy, Krótka, Flisaków and Retmańska, July 2012 (looked at in a browser; visual reference only, not copied)", "url": URL, "license": LIC, "date": "2012-07", "status": "Observed"}
INN = {"name": "Photograph of the inn from its yard on its map page, November 2024 (visual reference only, not copied)", "url": URL, "license": "All rights reserved; consulted as reference", "date": "2024-11", "status": "Observed"}
_T, _K, _C, _N = (1905, 1939, "timber house"), (1965, 1988, "two-storey cube"), (1930, 1965, "low house, altered later"), (1990, 2012, "house under a steep tiled roof")
DATES = {"247397620": (1990, 2005, "inn built of old timber"),
         **{w: _T for w in ("439595246", "439594779", "439594767", "439595276", "439594665", "439595259", "439594716")},
         **{w: _K for w in ("439594661", "439594746", "439594890", "439594760", "439594834", "439594897", "439594723", "439594703", "439594794", "439594752", "439594704", "439594796", "439594833", "439595255", "439594697", "439595289", "439595268", "439594676", "439594694", "439594860", "439594754", "439594849")},
         **{w: _C for w in ("439594683", "439594720", "439594830", "439594809", "439594755", "439594673", "439594770", "439594677", "439594922", "439594753", "439594751", "439594920", "439594921", "439594688", "439594690", "439595238", "439594800", "439595295", "439595256", "439594836", "439594731")},
         **{w: _N for w in ("439595244", "439594918", "439595231", "439594799", "439594719", "439595248", "439594828", "1106006236", "1106006259", "439595230", "439594700", "439594801", "439594675", "439594657")},
         "439594875": (2018, 2024, "house still being built in 2024"), "439594666": (2008, 2014, "house being built in 2012"), "439594876": (1975, 1995, "shop, refaced later")}
W, BR, DK = "#f1efe8", "#6b4a3a", "#2f3033"
LEAF = ("#4f7036", "#58793c", "#466530", "#5f8042")


# The aerial photographs of October 1944 set against the outlines of the map, good to about five metres.
STOOD = ("439595246", "439594779", "439595259", "439594767", "439594800", "439594809", "439594755")


def dates():
    out = _dates(DATES)
    for w in STOOD:
        out[w] = dict(built=[1905, 1944], how="aerial", note="a house of this size and lie stands here on the aerial photograph of October 1944")
    out["439594730"] = dict(built=[1945, 1960], how="aerial", note="an empty garden on the aerial photograph of October 1944, so built after it, timber or not")
    return out


def tools(h, street):
    """The parts these houses are put together from; tools/deski.py uses them too."""
    from types import SimpleNamespace

    import today
    E, add, pane, leaf, stack, many, balcony, levels, place, face, disc, gable_mark, put = today._blocks(h, street)
    sheet = put.sheet

    # --- small parts
    def slab(o, t0, t1, d0, d1, y0, y1, color, axis="d", thick=.12):
        o.block(t0, t1, d0, d1, min(y0, y1), max(y0, y1) + thick, color)
        a, b = (d0, d1) if axis == "t" else (t0, t1)
        o.j.blocks[-1].update(shape="loft", axis=axis, ends_m=[[a, b, y0, y0 + thick], [a, b, y1, y1 + thick]], caps=[True, True])

    def bush(o, t, d, r, high, color=None, low=-.2):
        o.block(t - r, t + r, d - r, d + r, low, high, color or LEAF[round(abs(t * 3 + d)) % 4])
        o.j.blocks[-1]["shape"] = "bush"

    def hedge(o, a, b, d, high):
        o.j.blocks += hedge_row(a, b, d, high)

    def upright(o, side, line, a, b, low, high, colors, step=.17, out=.03):
        """A field of upright boards, each a little apart from the next."""
        n = max(1, round((b - a) / step))
        for k in range(n):
            o.box(side, line, a + (b - a) * k / n, a + (b - a) * (k + .9) / n, 0, out + .006 * (k % 2), low, high, colors[k % len(colors)])

    def slanted(o, side, line, a, b, low, high, colors, rise=1, step=.2, out=.035):
        """A field of boards laid aslant at 45 degrees, rising (1) or falling (-1) along the wall."""
        width, k, c = b - a, 0, low - (b - a)
        while c < high + width:
            at = lambda t: c + (t - a if rise > 0 else b - t)  # noqa: E731
            lo, hi = max(a, a + (low - c) if rise > 0 else b - (high - c)), min(b, a + (high - c) if rise > 0 else b - (low - c))
            if hi - lo > .06:
                p, q = at(lo), at(hi)
                sheet(o, side, line, lo, hi, (max(low, p - step * .64), min(high, p + step * .64)), (max(low, q - step * .64), min(high, q + step * .64)), colors[k % len(colors)], out + .004 * (k % 2))
            c, k = c + step * 1.41, k + 1

    def gable_boards(o, side, line, a, b, low, top, colors, step=.2, out=.04, peak=None):
        """Upright boards filling a gable from a to b, cut along the slopes."""
        n, m = max(2, round((b - a) / step)), (a + b) / 2 if peak is None else peak
        y = lambda t: low + (top - low) * ((t - a) / (m - a) if t < m else (b - t) / (b - m))  # noqa: E731
        for k in range(n):
            t0, t1 = a + (b - a) * k / n, a + (b - a) * (k + .92) / n
            if max(y(t0), y(t1)) - low > .08:
                sheet(o, side, line, t0, t1, (low, max(low + .02, y(t0))), (low, max(low + .02, y(t1))), colors[k % len(colors)], out)

    def fence(o, a, b, d, color, kind="bars", high=1.35, gate=None, wall="#aaa59b", post=None):
        for lo, hi in ([(a, gate[0]), (gate[1], b)] if gate else [(a, b)]):
            o.block(lo, hi, d - .1, d + .1, -.3, .2, wall)
        n = max(1, round((b - a) / 2.4))
        for k in range(n + 1):
            t = a + (b - a) * k / n
            w = .2 if post else .05
            o.block(t - w, t + w, d - w, d + w, -.3, high + .1, post or color)
        if kind == "slats":
            for k in range(6):
                o.block(a, b, d - .02, d + .02, .25 + (high - .25) * k / 6, .25 + (high - .25) * (k + .8) / 6, color)
            return
        for y in (.35, high - .1):
            o.block(a, b, d - .02, d + .02, y, y + .05, color)
        step = {"bars": .22, "pales": .16, "mesh": .42}[kind]
        for k in range(int((b - a) / step)):
            t = a + step * k
            o.block(t, t + {"bars": .03, "pales": .11, "mesh": .012}[kind], d - .015, d + .015, .2, high + (.05 * (k % 3) if kind == "pales" else 0), color)

    def flight(o, side, line, a, b, top, deep, color="#a09a90", n=5):
        for k in range(n):
            o.box(side, line, a, b, 0, deep * (n - k) / n, -.4 if k == 0 else top * k / n, top * (k + 1) / n, color)

    def house(way, addr, name, anchor, m, eave, roof, wall, sheet_, look, *, plinth=("#928c84", .5), pat=None, gab=None, gpat=None, F=(), L=None, R=None, B=None, frame=W, annex=(), chim=(), more=None, seen=NEW, age=None):
        """One house: `m` the main body, `roof` = (kind, ridge, top[, overhang[, hip_from]]), windows as (place, width, sill, head[, panes]); sides left as None get plain ones."""
        o = today._School(h)
        skin = dict(color=wall, plinth_m=plinth[1], **({"pattern": pat} if pat else {}), **({"gable": gab} if gab else {}))
        o.body(*m, eave, **skin)
        kind, ridge, top, over, cut = (*roof, *(.4, None)[len(roof) - 3:])[:5] if len(roof) < 5 else roof
        extra = dict(color=sheet_, **({"gable": gab or wall}), **({"pattern": gpat or pat} if gpat or pat else {}), **({"hip_from": cut} if cut else {}))
        if kind == "flat":
            o.block(m[0] - over, m[1] + over, m[2] - over, m[3] + over, eave, eave + .18, sheet_)
        else:
            o.roof(kind, ridge, m, eave, top, over, **extra)
        for t0, t1, d0, d1, high, *rest in annex:
            o.body(t0, t1, d0, d1, high, plinth_m=min(plinth[1], high / 3), color=rest[0] if rest and rest[0] else wall, **({"pattern": pat} if pat and not (rest and rest[0]) else {}))
            o.block(t0 - .15, t1 + .15, d0 - .15, d1 + .15, high, high + .14, rest[1] if len(rest) > 1 else sheet_)
        rows = [y for y in (plinth[1] + .85, plinth[1] + 3.6, plinth[1] + 6.3) if y + 1.5 < eave + .15]
        for side, line, a, b, given in (("front", m[2], m[0], m[1], F), ("left", m[0], m[2], m[3], L), ("right", m[1], m[2], m[3], R), ("back", m[3], m[0], m[1], B)):
            if given is None:
                given = [(a + (b - a) * f, 1.05, y, y + 1.35) for f in (.28, .72) for y in rows]
                if kind in ("gable", "half_hip") and top - eave > 2.4 and (ridge == "parallel") == (side in ("left", "right")):
                    given.append(((a + b) / 2, .95, eave + .35, eave + 1.5))
            for t, w, lo, hi, *n in given:
                pane(o, side, line, t - w / 2, t + w / 2, lo, hi, frame, panes=n[0] if n else 1 if w < .95 else 2 if w < 1.75 else 3)
        for t, d, c in chim:
            stack(o, t, d, eave + .3, c, (.85, .55))
        if more:
            more(o)
        add(o, int(way), f"{name}, ul. {addr}", anchor, [list(b["rect_m"]) for b in o.bodies], dict(wall=wall, roof=sheet_, plinth=plinth[0]), f"{m[1] - m[0]:.1f} x {m[3] - m[2]:.1f} m, {eave:.1f} m to the eaves{'' if kind == 'flat' else f' and {top:.1f} m to the ridge'}.",
            look + " What fences and trees hide, and the sides not named, are drawn plainly.", age or "by its shape, see the date.", base=.0)
        E[-1]["_seen"] = seen
        return o

    return SimpleNamespace(**locals())


def entries(h):
    import today
    from market import mellow
    k = tools(h, "Baraki, Augustów")
    E, add, pane, leaf, stack, many, balcony, sheet = k.E, k.add, k.pane, k.leaf, k.stack, k.many, k.balcony, k.sheet
    slab, bush, hedge, upright, slanted, gable_boards, fence, flight, house = k.slab, k.bush, k.hedge, k.upright, k.slanted, k.gable_boards, k.fence, k.flight, k.house
    WA = "Waryńskiego"

    # --- Waryńskiego 17: honey-coloured boards, a glazed bay and a covered balcony over it
    honey, warm, deep = "#b98339", "#c28d42", "#a9752f"
    o = today._School(h)
    tin = "#b9bfc2"
    o.body(0, 7.1, 1.35, 8.4, 2.95, plinth_m=.25, color=honey, pattern="timber")
    o.roof("gable", "parallel", (0, 7.1, 1.35, 8.4), 2.95, 6.95, .35, color=tin, gable=honey, pattern="timber")
    o.body(1.95, 5.15, 1.36, 5.0, 5.35, plinth_m=.2, color=honey, pattern="timber")
    o.roof("gable", "perpendicular", (1.95, 5.15, 1.36, 5.2), 5.35, 7.55, .3, color=tin, gable=warm, pattern="timber_upright")
    for side, line in (("left", 0), ("right", 7.1)):                                     # the ends: a belt, then upright boards in the peak
        o.box(side, line, 1.4, 8.35, 0, .05, 2.95, 3.08, deep)
        gable_boards(o, side, line, 3.1, 6.65, 5.0, 6.85, (honey, warm, deep))
        o.box(side, line, 3.0, 6.75, 0, .06, 4.95, 5.05, deep)
        upright(o, side, line, 1.4, 8.35, .25, 1.0, (warm, honey, deep))
        pane(o, side, line, 4.45, 5.3, 3.5, 4.75, W, panes=2, transom=.6, casing=warm)
        for d in (2.9, 6.7):
            pane(o, side, line, d - .5, d + .5, 1.15, 2.5, W, panes=2, transom=.6, casing=warm)
    gable_boards(o, "front", 1.36, 1.95, 5.15, 5.4, 7.5, (warm, honey, "#c9964c"))
    upright(o, "front", 1.35, 0, 2.2, .25, 1.0, (warm, honey, deep))
    upright(o, "front", 1.35, 4.9, 7.1, .25, 1.0, (warm, honey, deep))
    for t in (1.05, 6.0):
        pane(o, "front", 1.35, t - .55, t + .55, 1.15, 2.5, "#d5dadb", panes=2, transom=.6, casing=warm)
    o.body(2.2, 4.85, 0, 1.4, 3.0, plinth_m=.2, color=honey)                              # the bay
    upright(o, "front", 0, 2.2, 4.85, .2, 1.0, (warm, honey, deep))
    upright(o, "front", 0, 2.2, 4.85, 2.55, 2.95, (deep, honey), .3)
    for t, w in ((2.6, .62), (3.52, 1.0), (4.45, .62)):
        pane(o, "front", 0, t - w / 2, t + w / 2, 1.05, 2.5, "#cfd6da", panes=2, casing="#dfe3e3", wide=.07)
    for side, line in (("left", 2.2), ("right", 4.85)):
        pane(o, side, line, .3, 1.1, 1.05, 2.5, "#cfd6da", panes=2)
    o.block(1.85, 5.25, -.35, 1.36, 2.98, 3.16, deep)                                     # the balcony: turned balusters, posts, a sagging roof
    for k in range(27):
        t = 1.95 + k * .122
        o.block(t, t + .07, -.3, -.25, 3.2, 3.95, (warm, honey)[k % 2])
    for t in (1.9, 5.13):
        for k in range(9):
            o.block(t, t + .05, -.2 + .17 * k, -.12 + .17 * k, 3.2, 3.95, (warm, honey)[k % 2])
    o.block(1.85, 5.25, -.35, -.2, 3.95, 4.04, deep)
    for t in (1.88, 3.5, 5.12):
        o.block(t, t + .1, -.34, -.24, 3.16, 5.1, deep)
    slab(o, 1.7, 3.55, -.55, 1.4, 5.22, 5.08, tin, axis="t", thick=.09)                             # the sheet over it, sagging in the middle
    slab(o, 3.55, 5.4, -.55, 1.4, 5.08, 5.22, tin, axis="t", thick=.09)
    o.block(1.9, 5.2, -.35, 1.35, 5.0, 5.07, "#d9d6cc")
    pane(o, "front", 1.36, 2.75, 4.4, 3.35, 4.8, W, panes=4, casing="#dfe3e3")
    stack(o, 5.6, 5.3, 6.3, 7.9, (.75, .6), "#9a6a50")
    o.j.blocks += thujas((.2, 2.6, 4.9, 7.2), -3.0, 3.1)
    for t in (1.4, 3.6, 6.0):
        bush(o, t, -2.6, .6, 1.0)
    hedge(o, -9, -1.2, -3.2, 2.4)
    fence(o, -9, 9, -4.2, "#7f9a78", "mesh", 1.4, (-2.2, -1.0), post=None)
    for k in range(6):
        o.block(-2.15 + .2 * k, -2.1 + .2 * k, -4.22, -4.18, .1, 1.5, "#6f7f74")
    add(o, 439595246, f"Drewniany dom z balkonem, ul. {WA} 17", [22.9970284, 53.841298], [[0, 7.1, 1.35, 8.4], [2.2, 4.85, 0, 1.35]], dict(wall=honey, roof=tin, plinth="#8f887c"), "7.1 x 8.4 m, the ridge at 7 m and the front gable at 7.5 m.",
        "honey-coloured boards: level on the walls, upright below the windows and in the peaks of the gables; a glazed bay in peeling white frames, over it a balcony with turned balusters and a third post in the middle under a sagging sheet roof; a pale sheet roof (its rust is left out). The back was not seen.", "before 1939 by its boards and bay.", base=0.0)
    E[-1]["_seen"] = NEW

    # --- Waryńskiego 19: brick-red boards, a glazed veranda with slanted boards, a terrace and a second storey set back
    red, red2, red3, brown = "#9c4a30", "#a65339", "#8f4029", "#5c4640"
    o = today._School(h)
    o.body(0, 13.4, 1.4, 12.0, 3.75, plinth_m=.45, color=red, pattern="timber")
    o.roof("gable", "parallel", (0, 6.7, 1.4, 12.0), 3.75, 8.9, .35, color=brown, gable="#bd852f")
    o.box("left", 0, 1.4, 12.0, 0, .03, .45, 3.75, "#bd852f")                              # the end towards 17 is plastered in ochre
    for d, w, y in ((5.2, .5, 5.6), (8.2, .5, 5.6)):
        pane(o, "left", 0, d - w / 2, d + w / 2, y, y + .6, "#7a5a3a", panes=1)
    o.body(6.7, 13.4, 4.1, 9.3, 6.95, plinth_m=.45, color=red, pattern="timber")          # the upper storey on the right, under its own hipped roof
    o.roof("hip", "parallel", (5.0, 13.4, 4.1, 9.3), 6.95, 8.9, .5, color=brown)
    o.body(3.3, 10.0, 1.9, 9.0, 7.15, plinth_m=.45, color=red, pattern="timber")
    o.roof("hip", "perpendicular", (3.3, 10.0, 1.9, 9.6), 7.15, 9.5, .55, color=brown)
    o.box("front", 1.9, 2.85, 10.45, .3, .55, 6.9, 7.15, red2)
    slab(o, 10.0, 13.9, .95, 4.1, 3.7, 4.95, brown)                                       # the skirt of sheet round the ground floor
    slab(o, 5.5, 13.9, 9.3, 12.45, 4.95, 3.7, brown)
    o.block(10.0, 13.95, .9, 1.4, 3.5, 3.72, red2)
    o.body(13.4, 14.2, 4.6, 8.8, 6.6, plinth_m=.45, color=red, pattern="timber")
    o.block(13.3, 14.4, 4.45, 8.95, 6.6, 6.75, brown)
    for d in (5.6, 7.8):
        for y in (1.6, 4.8):
            pane(o, "right", 14.2, d - .5, d + .5, y, y + 1.5, W, panes=2, transom=.65, casing=red2)
    pane(o, "right", 13.4, 2.2, 3.3, 1.5, 3.0, W, panes=2, transom=.65, casing=red2)
    for side, line, a, b in (("front", 1.4, 0, 3.4), ("front", 1.4, 10.0, 13.4), ("right", 13.4, 1.4, 4.6), ("right", 13.4, 8.8, 12.0)):
        upright(o, side, line, a, b, .45, 1.35, (red2, red, red3))
        o.box(side, line, a, b, 0, .07, 1.35, 1.46, red3)
    pane(o, "front", 1.4, 1.15, 2.55, 1.5, 3.25, W, panes=2, transom=.66, casing=red2)
    pane(o, "front", 1.4, 10.9, 12.6, 1.5, 3.35, W, panes=3, transom=.64, casing=W)
    o.body(3.4, 10.0, 0, 1.45, 3.45, plinth_m=.3, color=red3)                             # the veranda
    bays = ((3.5, 4.75), (4.85, 6.1), (7.35, 8.6), (8.7, 9.95))
    for k, (a, b) in enumerate(bays):
        slanted(o, "front", 0, a, b, .35, 1.3, (red2, red, red3), 1 if k % 2 else -1)
        pane(o, "front", 0, a + .06, b - .06, 1.42, 2.95, W, panes=5, transom=.5)
        upright(o, "front", 0, a, b, 3.02, 3.42, (red2, red3), .24)
    for t in (3.42, 4.8, 6.16, 7.3, 8.65, 9.98):
        o.box("front", 0, t - .07, t + .07, 0, .09, .3, 3.45, red2)
    for y in (1.3, 2.98):
        o.box("front", 0, 3.4, 6.15, 0, .07, y, y + .1, red2)
        o.box("front", 0, 7.3, 10.0, 0, .07, y, y + .1, red2)
    for side, line in (("left", 3.4), ("right", 10.0)):
        upright(o, side, line, .05, 1.35, .35, 1.3, (red2, red, red3))
        pane(o, side, line, .2, 1.2, 1.42, 2.95, W, panes=4, transom=.5)
    o.box("front", 0, 6.24, 7.24, 0, .04, .5, 3.0, "#6f3522")                             # a pair of doors with small panes
    for c in (6.5, 6.98):
        o.box("front", 0, c - .16, c + .16, .04, .06, 1.5, 2.85, "#4a555b")
        for y in (1.82, 2.16, 2.5):
            o.box("front", 0, c - .17, c + .17, .06, .075, y, y + .035, "#7d3d28")
        o.box("front", 0, c - .02, c + .02, .06, .075, 1.5, 2.85, "#7d3d28")
        o.box("front", 0, c - .17, c + .17, .04, .06, .65, 1.35, "#844230")
    flight(o, "front", 0, 5.9, 7.6, .5, 1.4, "#a8a196", 3)
    for t in (5.9, 7.6):
        for a, b, y in ((0, .05, 1.4), (.7, .75, 1.25), (1.35, 1.4, 1.0)):
            o.box("front", 0, t - .02, t + .02, a, b, 0, y, "#4a3a36")
    o.block(3.0, 10.4, -.4, 1.95, 3.45, 3.72, red2, brown)                                # the terrace and its lattice of iron
    iron = "#6a3f33"
    for y in (3.85, 4.7):
        o.block(3.15, 10.25, -.3, -.26, y, y + .04, iron)
        for t in (3.15, 10.21):
            o.block(t, t + .04, -.3, 1.9, y, y + .04, iron)
    for k in range(5):
        t = 3.15 + 7.06 * k / 4
        o.block(t, t + .05, -.32, -.25, 3.7, 4.75, iron)
    for k in range(16):
        a, b = 3.2 + 7.0 * k / 16, 3.2 + 7.0 * (k + 1) / 16
        sheet(o, "front", -.26, a, b, (3.87, 3.91), (4.66, 4.7), iron, .02)
        sheet(o, "front", -.26, a, b, (4.66, 4.7), (3.87, 3.91), iron, .02)
    for t in (4.6, 8.75):                                                                # upstairs: two white windows and a pair of shuttered doors
        pane(o, "front", 1.9, t - .62, t + .62, 4.55, 6.45, W, panes=2, transom=.62, casing=W, wide=.14)
    for a in (5.95, 6.85):
        o.box("front", 1.9, a, a + .8, 0, .05, 4.0, 6.5, red2)
        for k in range(12):
            o.box("front", 1.9, a + .1, a + .7, .05, .07, 4.15 + .19 * k, 4.28 + .19 * k, red3)
    stack(o, 9.3, 4.4, 8.2, 10.3, (.75, .6), "#a5523c")
    many(o, "back", 12.0, (2.2, 6.7, 11.2), 1.2, (1.5,), 1.5, transom=.65)
    for m, d in ((10.9, -.7), (11.9, -.8), (5.0, -1.0)):                                  # hydrangeas in flower
        bush(o, m, d, .55, .95)
        for k in range(11):
            f = k * 2.4
            bush(o, m + .13 * (k ** .5) * (f % 2 - 1) * 1.4, d - .42 + .11 * (k * 5 % 7), .15, .78 + .07 * (k * 3 % 6), ("#e6dcc0", "#efe9d8", "#dcc9b8")[k % 3], .5 + .07 * (k * 3 % 6))
    for t in (8.1, 9.2, 11.8):
        bush(o, t, -2.4, .4, .7)
    fence(o, -1.5, 15.2, -4.0, "#7fb18f", "mesh", 1.35, (2.2, 3.5))
    for a, b in ((2.2, 2.3), (3.45, 3.55)):
        o.block(a, b, -4.06, -3.96, -.2, 1.55, "#7fb18f")
    for y in (.2, .75, 1.45):
        o.block(2.2, 3.5, -4.03, -3.99, y, y + .06, "#7fb18f")
    fence(o, 15.6, 19.2, -4.0, DK, "bars", 1.6)
    add(o, 439594730, f"Drewniany dom z werandą, ul. {WA} 19", [22.9971946, 53.8411885], [[0, 13.4, 1.4, 12.0], [3.4, 10.0, 0, 1.4], [13.4, 14.2, 4.6, 8.8]], dict(wall=red, roof=brown, plinth="#8f887c"), "14.3 x 13.7 m over all, the skirt roof at 3.7 m, the second storey to 7 m and its roof to 9.5 m.",
        "brick-red boards: level on the walls, upright in the dado and aslant, leaning left and right in turn, under the windows of a long glazed veranda with a pair of brown doors. Over it a terrace with an iron lattice and an upper storey set back, white windows and shuttered doors, hipped roofs of brown sheet, and a skirt of sheet round the ground floor. "
        "The end towards 17 is plastered in ochre. The back was not seen.", "after 1944: the aerial photograph of that October shows a garden here, though the veranda and the boards look older.", base=0.0)
    E[-1]["_seen"] = NEW

    # --- Waryńskiego 14: a low log house right on the pavement, its tin half rusted
    wine, wine2 = "#6d3430", "#7a3d37"

    def fourteen(o):
        for k in range(13):
            a, b = -.3 + .66 * k, -.3 + .66 * (k + 1)
            for d0, d1, y0, y1 in ((-.35, 2.25, 2.95, 5.28), (2.25, 4.85, 5.28, 2.95)):
                slab(o, a + .03, b, d0, d1, y0, y1, ("#a5583c", "#c3c8c9", "#8f4a35", "#b9bfc1", "#9c5a44")[(k * 3 + (d0 > 0)) % 5], thick=.07)
        for side, line in (("left", 0), ("right", 8.0)):
            gable_boards(o, side, line, .1, 4.4, 3.25, 5.2, (wine, wine2))
        o.box("front", 0, 0, 8.0, 0, .12, -.4, .25, "#a39a8c")
        pane(o, "front", 0, 8.4, 10.0, 1.3, 2.3, W, panes=2)
        fence(o, 8.2, 17, -.5, "#5f3a34", "pales", 1.5)
        fence(o, -9, -.3, -.5, "#5f4a40", "pales", 1.6)
    house("439594779", f"{WA} 14", "Drewniany dom pod blaszanym dachem", [22.9968297, 53.8414288], (0, 8.0, 0, 4.5), 3.15, ("gable", "parallel", 5.25, .3), wine, "#a5583c",
          "a low house of dark red boards standing right on the pavement, one white window in its long wall, strips of bare and rusted sheet in turn on the roof, a lean-to with a wide window beside it and paling fences.", plinth=("#a39a8c", .3), pat="timber", F=((4.9, .85, 1.15, 2.35, 2),), annex=((8.0, 10.3, .3, 4.5, 2.65, wine, "#7a4a40"),), chim=((4.6, 2.4, 6.0),), more=fourteen, age="before 1939 by its logs and size.")

    # --- the row from the bridge, odd side
    def one(o):
        cream = "#efe6c8"
        for y in (3.05, 5.95):
            o.box("front", 0, 5.15, 8.85, -.02, .02, y, y + 2.3, "#e0d6b4")
            pane(o, "front", 0, 5.6, 7.1, y + .75, y + 2.1, W, panes=2)
            pane(o, "front", 0, 7.1, 8.0, y + .1, y + 2.1, W if y > 5 else "#b98a5c", panes=1)
            balcony(o, "front", 0, 5.0, 8.95, .6, y, "#7a5a48", cream)
        fence(o, -3, 13, -5.2, DK, "pales", 1.35)
        bush(o, 1.6, -2.4, 1.5, 4.2, "#5d7f3d", 1.4)
        hedge(o, -8, -3, -4.6, 3.4)
    house("439594661", f"{WA} 1", "Kremowy dom z dwiema loggiami", [22.9956801, 53.8421792], (0, 8.95, 1.05, 9.2), 8.85, ("hip", "parallel", 10.2, .3), "#efe6c8", "#8a4a3c", "a cream cube of three storeys, a plain wall on the left and two loggias with brown rails on the right, black railings before it.",
          plinth=("#8a5a50", .6), F=((2.6, 1.3, 7.1, 8.3),), annex=((5.0, 8.95, 0, 1.1, 8.6), (3.0, 8.4, 9.2, 12.9, 2.7)), chim=((4.4, 5.0, 10.9),), more=lambda o: (one(o), pane(o, "front", 0, 5.8, 8.0, 1.0, 2.2, W, panes=3)))
    house("439594746", f"{WA} 1", "Biały budynek pod płaskim dachem", [22.9958702, 53.842052], (0, 8.4, 0, 6.1), 6.7, ("flat", "parallel", 6.8, .15), "#e6e4dc", "#77736c", "a plain white block with a flat roof at the back of the plot, small dark windows.", F=((2.0, .8, 1.2, 2.4), (6.2, 1.0, 1.2, 2.3), (2.0, .8, 4.2, 5.2), (6.0, 1.4, 4.2, 5.2)), frame="#5a5552")
    grey = "#8f857a"
    house("439594890", f"{WA} 2", "Szary dom na rogu Stawy", [22.9957324, 53.8421443], (0, 8.9, 0, 8.6), 7.1, ("hip", "parallel", 8.9, .55), grey, "#7a6a60", "a grey-brown cube on the corner of Stawy, two windows on each floor, red pipes and a red rim to the roof.", plinth=("#7d746a", .5),
          F=tuple((t, 1.55, y, y + 1.45) for t in (2.5, 6.2) for y in (1.55, 4.35)), annex=((0, 4.2, 8.6, 11.2, 3.5),), chim=((3.6, 4.2, 9.7),),
          more=lambda o: [o.block(t, t + .12, -.14, -.02, .3, 7.1, "#a03c38") for t in (.15, 8.7)] + [o.block(-.6, 9.5, -.62, -.5, 6.95, 7.2, "#a03c38")])

    def three(o):
        o.box("front", 0, 3.9, 7.4, -.02, .02, 1.7, 4.25, "#d9d7d0")
        leaf(o, "front", 0, 4.5, .95, 1.75, 3.85, "#6f4636", "#6f4636")
        pane(o, "front", 0, 5.1, 7.3, 2.2, 3.85, BR, panes=3)
        o.box("front", 0, 2.6, 7.5, 0, 1.5, -.3, 1.7, "#a9a59c", "#c9c5bb")
        pane(o, "front", -1.5, 3.4, 6.1, .2, 1.3, BR, panes=3)
        for k in range(7):
            o.block(7.5 + .28 * k, 7.8 + .28 * k, -1.5, -.1, -.3, 1.6 - .24 * k, "#b0aba1")
        fence(o, -5, 14, -5.4, "#8d8172", "slats", 1.25, post="#c9c1b0")
        o.j.blocks += thujas((11, 12.1, 13.2), -1.0, 4.2)
        bush(o, -1.4, -3.4, 2.2, 3.4, "#8f9f3c")
    house("439595244", f"{WA} 3A", "Biały dom szczytem do ulicy", [22.9959602, 53.8419915], (0, 9.15, 0, 9.1), 7.0, ("gable", "perpendicular", 10.3, .8), "#f0f0ec", "#9a4a40", "a white house with its gable to the street under wide brown eaves, a loggia over a raised terrace, brown windows, a fence of weathered boards between pale piers.", plinth=("#a9a59c", 1.6),
          F=((1.9, 2.2, 4.95, 6.4, 3), (4.75, 1.0, 4.95, 6.4), (7.0, 1.9, 4.95, 6.4, 3), (1.7, 1.9, 2.2, 3.8, 2)), frame=BR, annex=((0, 4.3, 9.1, 12.0, 3.8),), chim=((6.0, 5.4, 11.0),), more=three)
    for way, nr, anchor, w, d1, high, wall in (("439594760", "3", [22.9960221, 53.8419499], 5.0, 10.0, 8.3, "#e6dfc6"), ("439594897", "5a", [22.9960776, 53.8419127], 6.05, 12.3, 7.0, "#d9cfb4")):
        house(way, f"{WA} {nr}", "Dom w głębi podwórza", anchor, (0, w, 0, d1), high, ("flat", "parallel", high, .2), wall, "#77736c", "a plain plastered block with a flat roof behind the houses of the street, hardly seen.", F=((w / 2, 1.5, 1.4, 2.8), (w / 2, 1.5, 4.5, 5.9)))

    def bay(o, line, a, b, d0, wall, rail, sill, seg):
        o.body(a, b, d0, line + .05, 3.2, plinth_m=.35, color=wall)
        o.block(a - .15, b + .15, d0 - .15, line, 3.2, 3.38, sill)
        o.rail("front", d0, a, b, 0, 3.38, rail, .95, .16)
        for t in (a, b):
            o.block(t - .03, t + .03, d0, line, 4.25, 4.33, rail)
        pane(o, "front", d0, (a + b) / 2 - 1.15, (a + b) / 2 + 1.15, 1.05, 2.65, W, panes=seg)
    lime = "#dfe0b8"
    house("439594834", f"{WA} 5", "Połowa bliźniaka z zielonym balkonem", [22.996153, 53.841862], (.8, 9.1, 0, 7.9), 7.3, ("gable", "parallel", 8.9, .35), lime, "#6a4a42", "the pale lime half of a pair, a bay with a wide window and a terrace with a green rail over it, dark railings.", plinth=("#b08a7c", .35),
          F=((2.3, 1.5, 1.25, 2.6), (2.3, 1.5, 4.4, 5.8), (6.3, 1.5, 4.4, 5.8), (5.1, .8, 3.45, 5.8)), annex=((.8, 5.5, 7.9, 11.0, 4.2),), chim=((4.3, 4.4, 9.7),), more=lambda o: (bay(o, 0, 3.7, 9.0, -1.7, lime, "#4f8a56", "#5a3a34", 3), fence(o, -2, 3.5, -2.6, DK, "bars", 1.5), o.j.blocks.extend(thujas((-.4, 1.2), -1.6, 2.4))))
    house("439594723", f"{WA} 7", "Połowa bliźniaka z tarasem", [22.9962486, 53.8417997], (0, 8.25, 1.9, 10.5), 7.3, ("gable", "parallel", 8.8, .35), "#e4e4e0", "#6a4a42", "the white half of the pair, a bay with a shutter drawn down and a terrace with a grey rail and flower boxes over it.", plinth=("#b5b3ad", .35),
          F=((1.6, 1.2, 1.25, 2.6), (1.6, 1.2, 4.4, 5.8), (6.2, 1.5, 4.4, 5.8), (5.1, .8, 3.45, 5.8)), annex=((1.2, 5.1, 10.5, 13.2, 3.9),), chim=((4.3, 6.4, 9.6),), more=lambda o: (bay(o, 1.9, 3.4, 7.9, 0, "#e4e4e0", "#6a6f72", "#8a4a40", 1), o.box("front", 0, 4.5, 6.8, .08, .13, 1.05, 2.65, "#d5d5d2"), fence(o, 0, 3.3, -.1, "#8a6a50", "pales", 1.0)))

    def thirteen(o):
        o.box("front", 0, 0, 4.1, 0, .05, .0, 2.6, "#a5614a")
        for t in (6.0, 8.3, 10.7):
            pane(o, "front", 1.5, t - .55, t + .55, 8.6, 9.1, W, panes=2)
        pane(o, "front", 0, 1.2, 2.9, 8.6, 9.1, W, panes=2)
        for t in (-1.5, 1.2, 2.6, 4.2, 9.0):
            o.j.blocks += thujas((t,), -11.5 if t > -1 else -6, 4.8)
        fence(o, -2, 12, -13.2, "#3a3032", "bars", 1.5, wall="#a5523c", post="#a5523c")
    house("439594703", f"{WA} 13", "Beżowy dom trzypiętrowy w głębi", [22.9964749, 53.8416552], (0, 12.1, 1.5, 8.4), 9.6, ("hip", "parallel", 11.5, .35), "#cdbfa8", "#9a4038", "a tall beige house of three storeys and a low attic behind golden thujas, brick piers on the street.", plinth=("#a5614a", 1.2),
          F=tuple((t, 1.5, y, y + 1.4) for t in (6.0, 8.3, 10.7) for y in (3.2, 6.0)), annex=((0, 4.1, 0, 1.6, 9.6), (4.1, 9.7, 8.4, 9.8, 9.2)), more=lambda o: (thirteen(o), many(o, "front", 0, (2.05,), 1.6, (3.2, 6.0), 1.4)))

    def gablets(o):
        for t in (2.5, 7.5):
            o.roof("gable", "perpendicular", (t - 1.0, t + 1.0, -.1, 3.4), 3.6, 5.1, .2, color="#b03a40", gable="#f0eee8")
            gable_mark_ = [(t + .17 * (k - 1), .16, 4.05 + .02, 4.05 + (.55 if k == 1 else .3)) for k in range(3)]
            for c, w, a, b in gable_mark_:
                o.box("front", -.1, c - w / 2, c + w / 2, 0, .04, a, b, "#4a555b")
        leaf(o, "front", 0, 5.1, .95, .4, 2.5, "#c99a5a")
        fence(o, -2, 11, -8.0, "#3a3032", "bars", 1.5, wall="#a5523c", post="#a5523c")
        o.j.blocks += thujas((7.4, 9.3), -5.6, 4.6)
    house("439594830", f"{WA} 13a", "Biały domek z dwoma szczycikami", [22.9965676, 53.8415961], (0, 10.2, 0, 8.2), 3.45, ("gable", "parallel", 5.95, .4), "#efeee8", "#b03a40", "a white house in level siding under a bright red roof, two gablets with three-cornered windows on the street.", pat="timber", F=((2.5, 1.7, 1.15, 2.6, 2), (7.6, 1.5, 1.15, 2.6)), more=gablets)

    def fifteen(o):
        for k in range(1):
            o.block(5.6, 6.5, 1.1, 2.2, 6.55, 6.75, "#59646b")
        for a, b in ((-4.5, -2.4), (2.2, 3.1), (4.8, 9.6)):
            o.block(a, b, -7.2, -6.9, -.2, 1.9 if b < 5 else 1.6, "#a5563f", "#8f4a38")
        for a, b in ((-2.4, 2.2), (3.1, 4.8)):
            upright(o, "front", -7.05, a, b, .05, 1.9, ("#8f5a30", "#85522b"), .16)
        o.block(9.6, 16, -7.15, -6.95, -.2, .6, "#a5563f")
        upright(o, "front", -7.05, 9.6, 16, .6, 1.7, ("#8f5a30", "#85522b"), .18)
        for t in (2.6, 5.0):
            bush(o, t, -3.8, 1.3, 3.4)
    house("439594918", f"{WA} 15", "Biały dom pod pomarańczową dachówką", [22.9967821, 53.8414591], (0, 9.15, 0, 8.0), 5.2, ("half_hip", "parallel", 8.7, .65, .65), "#eeeeea", "#b5552f", "a white house under an orange tiled roof with clipped ends, brown windows, a brick wall on the street with gates of upright planks.", F=((2.0, 1.4, 1.5, 2.9), (6.9, 1.8, 1.5, 3.0, 2)), frame=BR, annex=((1.5, 3.6, 8.0, 9.5, 5.2),), chim=((4.2, 3.4, 9.5),), more=fifteen)
    house("439594657", f"{WA} 30", "Dom z ciemnej cegły z facjatą", [22.998939, 53.8401972], (0, 9.0, .6, 9.9), 3.7, ("gable", "parallel", 8.2, .6), "#6b4238", "#5f3f38", "a house of dark brick under a steep brown roof with a wide flat dormer, white windows in pairs.", F=((2.3, 2.0, 1.2, 2.7, 2), (6.8, 2.0, 1.2, 2.7, 2)), chim=((4.8, 5.2, 9.1),),
          more=lambda o: (o.block(2.6, 7.4, 1.4, 5.4, 4.6, 7.0, "#6b4238"), o.block(2.2, 7.8, 1.0, 5.6, 7.0, 7.18, "#5f3f38"), [pane(o, "front", 1.4, t - w / 2, t + w / 2, 5.3, 6.6, W, panes=n) for t, w, n in ((3.8, .8, 1), (5.0, 1.3, 2), (6.2, .8, 1))], o.j.blocks.extend(thujas((9.8,), -1.2, 5.2)), fence(o, -.5, 9.5, -6.4, DK, "bars", 1.3)))

    def market(o):
        o.block(-.25, 16.4, -.5, .4, 2.75, 4.6, "#8d8a86", "#6d6a67")
        for k in range(5):
            o.block(2.0 + 1.2 * k, 3.15 + 1.2 * k, -.56, -.5, 2.8, 4.55, "#b5232c")
        for k in range(8):
            o.block(8.3 + k, 8.33 + k, -.53, -.5, 2.75, 4.6, "#74716e")
        for a, b in ((2.4, 3.6), (3.7, 4.65), (4.7, 5.65), (5.8, 7.1)):
            pane(o, "front", 0, a, b, .15, 2.55, "#9aa0a3", panes=1)
        for t in (9.6, 11.7, 13.8):
            pane(o, "front", 0, t - .8, t + .8, 2.05, 2.6, "#6d6a67", panes=1)
        for y in (.9, 1.8):
            o.box("front", 0, 7.3, 16.2, 0, .02, y, y + .03, "#7d7a77")
    o = today._School(h)
    o.body(0, 16.2, 0, 31.6, 4.15, plinth_m=.2, color="#a3a19d")
    o.body(3.0, 12.2, 31.6, 35.2, 3.5, plinth_m=.2, color="#a3a19d")
    o.block(-.1, 16.3, .3, 31.7, 4.15, 4.3, "#77746f")
    market(o)
    add(o, 439594876, f"Market Bystry, ul. {WA} 25", [22.9977691, 53.8408168], [[0, 16.2, 0, 31.6], [3.0, 12.2, 31.6, 35.2]], dict(wall="#a3a19d", roof="#77746f", plinth="#7d7a77"), "16 x 35 m, 4.2 m high, the fascia to 4.6 m.", "a long low shop faced with grey panels, a leaning fascia with a red field over the glazed entrance and on it the raised slanting orange capitals MARKET BYSTRY: a shop of the town's Społem cooperative (its photograph of about 2022 and Street View of September 2024). That the letters glow is the recollection of the site's owner (2026-12-22), not verified; the colour of the light is an estimate. The sides and the back were not seen.", "1970s to 1990s, refaced later.", base=0.0,
        signs=[spolem.slabs("MARKET BYSTRY", 8.85, 15.75, 3.2, 4.05, -.53, width=.13, look=spolem.AMBER, lean=.3)])
    E[-1]["sources"][:0] = [dict(spolem.SOURCE)]
    E[-1]["_seen"] = NEW
    house("439594731", f"{WA} 27", "Biały budynek z dwoma dachami", [22.9980562, 53.8406471], (7.2, 13.6, 0, 13), 4.1, ("hip", "perpendicular", 5.4, .4), "#e8e7e2", "#b5b3a8", "a low white building of two blocks under pale hipped roofs with a red rim, a brown door on a stone step and a barred window.", F=((9.0, 1.1, 1.3, 2.9),), frame="#8a8780", plinth=("#cfcdc6", .3),
          more=lambda o: (o.body(0, 7.2, 2.2, 11.1, 4.3, plinth_m=.3, color="#e8e7e2"), o.roof("hip", "parallel", (0, 7.2, 2.2, 11.1), 4.3, 5.6, .4, color="#b5b3a8"), many(o, "front", 2.2, (2.2, 5.2), 1.2, (1.7,), 1.7, "#5a5552"), leaf(o, "front", 0, 11.9, 1.0, .35, 2.6, "#6a4032", "#7a4a3a"),
                          o.block(6.8, 14.0, -.45, -.36, 3.85, 4.1, "#a03c38"), o.block(7.2, 13.4, -.9, 0, -.3, .3, "#a8a196"), o.body(2.2, 13.6, 11.1, 24.3, 4.4, plinth_m=.3, color="#e8e7e2"), o.block(2.1, 13.7, 13.2, 24.4, 4.4, 4.55, "#8a8780"), hedge(o, 14.6, 24, -1.5, 2.2)))

    # --- Waryńskiego, even side
    def four(o):
        o.body(3.0, 6.3, 0, 1.85, 2.9, plinth_m=.35, color="#d9cfb0", pattern="timber")
        slab(o, 2.6, 6.7, -.4, 1.9, 2.75, 3.75, "#6f5a4c")
        pane(o, "front", 0, 3.4, 4.4, 1.1, 2.3, BR, panes=2)
        pane(o, "front", 0, 4.9, 5.9, 1.1, 2.3, BR, panes=2)
        o.body(8.95, 10.7, 4.6, 10.3, 2.4, plinth_m=.1, color="#7a3a36")
        o.roof("gable", "perpendicular", (8.95, 10.7, 4.6, 10.3), 2.4, 3.3, .2, color="#8a4a42", gable="#7a3a36")
        leaf(o, "front", 4.6, 9.8, 1.4, .1, 2.0, "#6f3230", "#6f3230")
        fence(o, -2, 12, -1.6, "#7a3f3a", "bars", 1.3)
    house("439594683", f"{WA} 4", "Niski dom w jasnym sidingu", [22.9958688, 53.842053], (0, 8.8, 1.8, 10.3), 3.4, ("gable", "parallel", 7.7, .4), "#d9cfb0", "#6f5a4c", "a low house in pale siding under a brown sheet roof that comes down over a porch, a dark red garage under its own little gable beside it.", pat="timber",
          F=((1.4, 1.9, 1.1, 2.5, 3), (7.4, 1.2, 1.1, 2.5)), frame=BR, R=((4.2, .6, 4.2, 4.9), (6.4, 1.1, 4.2, 5.6)), chim=((5.0, 6.2, 8.5),), more=four)
    house("439594720", f"{WA} 6", "Szary domek na rogu Krótkiej", [22.9960835, 53.8419087], (0, 10.05, 1.7, 10.7), 3.5, ("gable", "parallel", 7.5, .4), "#8f9296", "#45484b", "a grey house under dark grey sheet, a square bay with a wide white window in the middle, a window on each side of it, a low mesh fence full of flowers.",
          F=((1.6, 1.3, 1.2, 2.5), (8.5, 1.0, 1.2, 2.5)), annex=((3.2, 6.9, 0, 1.7, 3.0), (3.3, 7.1, 10.7, 12.9, 2.8)), chim=((5.6, 6.2, 8.4),), more=lambda o: (pane(o, "front", 0, 3.6, 6.5, 1.15, 2.5, W, panes=3), slab(o, 2.9, 7.2, -.35, 1.8, 2.95, 3.6, "#45484b"), fence(o, -5, 10, -5.4, "#7f9a78", "mesh", 1.4),
                          [bush(o, t, -4.2, .5, .9, c) for t, c in ((-3, None), (-1, "#6f9a42"), (1.5, None), (4, "#c9a54a"), (6, None), (8, "#b5506a"))], fence(o, 10.5, 16, -5.4, "#5f6468", "bars", 1.5)))

    def ten(o):
        o.block(3.7, 8.1, .7, 3.6, 2.9, 4.9, "#8d887f")
        o.block(3.5, 8.3, .4, 3.8, 4.9, 5.05, "#34322f")
        for t in (4.9, 6.8):
            pane(o, "front", .7, t - .75, t + .75, 3.45, 4.5, W, panes=1)
        hedge(o, -3, 7.8, -3.0, 2.2)
        fence(o, 8.4, 14, -3.4, "#4d5054", "slats", 1.6)
    house("439594809", f"{WA} 10", "Niski dom pod czarną blachą", [22.9966474, 53.8415452], (0, 10.0, 0, 5.7), 2.7, ("gable", "parallel", 5.2, .35), "#c9c5bb", "#34322f", "a low house almost hidden by a hedge, a black sheet roof with a flat grey dormer of two windows, a grey slatted gate.", F=((1.6, 1.1, 1.0, 2.2), (5.0, 1.1, 1.0, 2.2)), more=ten)
    house("439594755", f"{WA} 16", "Domek w białym sidingu", [22.9971339, 53.8412285], (0, 8.7, 0, 5.8), 3.2, ("half_hip", "parallel", 5.4, .4, .5), "#e9e6dc", "#5b6663", "a small house in white siding under a grey-green sheet roof with clipped ends, three brown windows, a close brown paling fence between dark piers.", pat="timber",
          F=((2.2, 1.35, 1.1, 2.4, 2), (5.2, .75, 1.1, 2.4), (7.4, .75, 1.1, 2.4)), frame=BR, chim=((4.2, 2.9, 6.0),), more=lambda o: fence(o, -5.5, 16, -3.0, "#4a322b", "pales", 1.7))

    def eighteen(o):
        o.body(1.5, 10.2, .2, 3.2, 7.2, plinth_m=.5, color="#c9c3b4")
        o.block(1.2, 10.5, -.1, 3.4, 7.2, 7.35, "#6d5a50")
        many(o, "front", .2, (3.6, 8.0), 1.6, (5.5,), 1.2)
        o.body(8.8, 12.6, -11.5, -5.8, 2.6, plinth_m=.1, color="#3c463a", pattern="timber")
        o.roof("gable", "perpendicular", (8.8, 12.6, -11.5, -5.8), 2.6, 4.4, .5, color="#5a4640", gable="#3c463a", pattern="timber")
        leaf(o, "front", -11.5, 10.7, 2.9, .05, 2.3, "#35302f", "#c9c5bb")
        fence(o, -6, 8.6, -12.2, "#4a3532", "pales", 1.5, post="#4d4a4c", wall="#4d4a4c")
        hedge(o, -6, 8.4, -11.4, 2.5)
    house("439594799", f"{WA} 18", "Dom za żywopłotem z zielonym garażem", [22.9973337, 53.8410969], (0, 12.2, 0, 6.1), 5.7, ("gable", "parallel", 8.5, .5), "#c9c3b4", "#6d5a50", "a pale house far behind a hedge with a long flat dormer, and on the street a garage of dark green boards under a gable.", F=((2.5, 1.5, 1.2, 2.6), (9.5, 1.5, 1.2, 2.6)), chim=((5.0, 3.0, 9.4), (7.4, 3.0, 9.4)), more=eighteen)
    house("439595231", f"{WA} 18a", "Kremowy dom szczytem do ulicy", [22.9975289, 53.840971], (1.2, 7.3, 0, 9.1), 7.1, ("gable", "perpendicular", 9.5, .5), "#e3dcc8", "#8a4a3c", "a cream house of two storeys, its gable to the street under a red-brown tiled roof, behind a hedge.", F=((3.0, 1.2, 1.4, 2.8), (5.6, 1.2, 1.4, 2.8), (3.0, 1.2, 4.6, 5.9), (5.6, 1.2, 4.6, 5.9), (4.25, .8, 7.4, 8.3)), annex=((0, 1.2, 1.5, 5.7, 6.8),), chim=((5.0, 4.6, 10.3),), more=lambda o: hedge(o, -2, 9, -8, 2.3))

    # --- Śluzowa
    S = "Śluzowa"
    grey = "#93887e"

    def sl1(o):
        o.box("front", 0, .5, 4.5, -.02, .03, 1.6, 4.1, "#c9c3b6")
        pane(o, "front", 0, 1.5, 3.9, 1.9, 3.7, W, panes=3, casing="#8a8078")
        flight(o, "front", 0, 1.2, 2.7, 1.5, 2.2)
        for k in range(26):
            t, y = (.3 if k % 2 else 3.6) + (k * 37 % 100) / 100 * 1.3, .3 + (k * 53 % 100) / 100 * 3.2
            bush(o, t, -.35, .42, y + .42, LEAF[k % 4], y - .42)
        fence(o, -5, 12, -4.2, "#6a4a48", "mesh", 1.3)
        bush(o, 1.4, -3.2, .4, .6, "#c23a3a")
    house("439594796", f"{S} 1", "Dom z białymi obramieniami okien", [22.9971385, 53.8407729], (0, 9.1, 0, 8.6), 8.0, ("gable", "parallel", 9.6, .4), grey, "#4d4a48", "a grey-brown cube with broad white surrounds to its windows, a loggia and its steps hung with creeper, a garden of flowers.", plinth=("#a89f96", .9), seen=OLD,
          F=((2.5, 3.5, 5.2, 6.9, 4), (6.8, 1.9, 5.1, 6.9, 2), (6.8, 2.0, 1.7, 3.5, 2)), more=sl1)
    house("439594833", f"{S} 2A", "Brązowo-kremowy dom za żywopłotem", [22.9966585, 53.8409619], (2.9, 12.4, 0, 9.0), 8.0, ("gable", "parallel", 10.4, .35), "#cfc5b3", "#6a5a54", "a cube of two storeys and an attic behind a high thuja hedge, its upper part brown and the lower cream, two small attic windows.", seen=OLD,
          F=((5.5, 1.3, 4.4, 5.9), (9.0, 1.5, 4.4, 5.9), (3.7, .5, 4.4, 5.6), (5.5, .6, 7.0, 7.5), (9.0, .6, 7.0, 7.5)), annex=((0, 2.9, 0, 5.2, 5.9),), chim=((7.6, 4.0, 11.6),), more=lambda o: (o.box("front", 0, 2.9, 12.4, 0, .02, 6.2, 8.0, "#8a5a3c"), hedge(o, -2, 15, -6.5, 3.4)))
    house("439595255", f"{S} 3", "Szary dom za świerkami", [22.9967136, 53.8409384], (1.8, 10.6, 0, 9.0), 7.6, ("gable", "parallel", 10.1, .35), "#8d8a86", "#5a4f4b", "a grey house hidden by spruces, green blinds in its white windows, a red fence of bars between piers of mottled brick.", seen=OLD, F=((4.0, 1.9, 1.4, 2.9, 3), (8.2, 1.2, 1.4, 2.9), (4.0, 1.5, 4.3, 5.7), (8.2, 1.5, 4.3, 5.7)), annex=((0, 10.6, 9.0, 13.9, 5.4),),
          more=lambda o: ([o.j.blocks.extend(spruce(t, d, y, r)) for t, d, y, r in ((0, -2.4, 9.5, 1.7), (3.2, -3.0, 7.5, 1.5), (5.8, -2.2, 10, 1.6), (9.6, -2.6, 8.5, 1.6))], fence(o, -1, 12, -5.0, "#8a2f35", "bars", 1.4, post="#a88a78")))

    def sl4(o):
        o.block(5.4, 9.9, .5, 5.0, 3.9, 6.1, "#e4e2da")
        o.j.blocks[-1]["pattern"] = "timber"
        o.block(5.1, 10.2, .1, 5.2, 6.1, 6.25, "#7a7a55")
        pane(o, "front", .5, 5.9, 7.4, 4.5, 5.6, W, panes=2)
        pane(o, "front", .5, 8.2, 9.5, 4.5, 5.6, W, panes=2)
        for a, b, s in ((-6.5, -4.5, 1), (-2.0, .0, 1)):
            o.j.blocks.extend(hedge_row(a, b, -5.2, 3.4))
        for k in range(11):                                                              # thujas grown together into an arch over the gate
            from math import cos, pi, sin
            f = pi * k / 10
            bush(o, -3.25 - 2.2 * cos(f), -5.2, .95, 3.4 + 2.0 * sin(f) + .9, LEAF[k % 4], 3.4 + 2.0 * sin(f) - .9)
        fence(o, -4.4, 10, -6.0, "#5a3f3c", "bars", 1.5, post="#b5b1a8")
        o.j.blocks += spruce(6.8, -3.4, 9.5, 2.0, "#4a6258", "#5d776c")
        leaf(o, "front", 0, 4.2, .95, .5, 2.6, "#e6e4dc", W, 3)
    house("439594920", f"{S} 4", "Biały dom za bramą z tui", [22.9964509, 53.841039], (0, 10.1, .5, 10.1), 3.5, ("gable", "parallel", 7.1, .45), "#e4e2da", "#7a7a55", "a house in white siding under a mossy roof with a long flat dormer, a tall blue spruce before it and thujas grown into an arch over the gate.", pat="timber", seen=OLD, F=((1.6, 1.1, 1.2, 2.5), (7.4, 1.8, 1.2, 2.5)), chim=((3.0, 5.0, 8.0),), more=sl4)
    house("439594753", f"{S} 7", "Żółty parterowy dom za świerkami", [22.9961065, 53.8411043], (0, 9.6, 0, 8.3), 4.6, ("hip", "parallel", 6.0, .4), "#d3cb8f", "#8f9290", "a low house of greenish yellow under a shallow pale roof, a brown door, spruces and an old apple tree before it, a red gate in a mesh fence.", plinth=("#a39c90", .7), seen=OLD, F=((1.8, 1.5, 1.6, 3.0), (7.8, 1.5, 1.6, 3.0)), chim=((5.4, 4.2, 6.9),),
          more=lambda o: (leaf(o, "front", 0, 4.9, 1.0, .7, 2.9, "#b5722f", "#a5652b", 3), o.j.blocks.extend(spruce(6.6, -3.2, 6.2, 1.6)), o.j.blocks.extend(spruce(11.4, -2.6, 9.0, 1.9)), o.j.blocks.extend(thujas((13.2, 15.0), -5.0, 2.8)), fence(o, -4, 16, -6.6, "#8d8880", "mesh", 1.4, (8.6, 10.2)), o.rail("front", -6.6, 8.6, 10.2, 0, .1, "#b03a35", 1.5, .18)))

    def sl9(o):
        brick = "#a5664a"
        for a, b, y0, y1 in ((2.6, 6.6, 4.5, 6.9), (3.2, 6.4, 1.9, 4.0), (8.0, 10.2, 4.6, 6.9)):
            o.box("front", 1.6, a, b, 0, .03, y0, y1, brick)
            o.j.blocks[-1]["pattern"] = "brick"
        pane(o, "front", 1.6, 2.9, 4.6, 5.15, 6.6, W, panes=2)
        pane(o, "front", 1.6, 5.0, 5.9, 4.5, 6.6, W, panes=1)
        pane(o, "front", 1.6, 8.3, 9.9, 5.0, 6.6, W, panes=2)
        pane(o, "front", 1.6, 3.5, 6.0, 2.1, 3.8, W, panes=3)
        pane(o, "front", 1.6, 4.0, 5.2, .3, 1.1, W, panes=2)
        balcony(o, "front", 1.6, 2.4, 7.2, 1.2, 4.45, "#5a4a46", "#c9c5bb")
        o.j.blocks += thujas((7.7, 8.8, 11.0), -.6, 4.6)
        bush(o, -1.5, -4.2, 2.4, 6.2, "#5d7f3d", 1.6)
        fence(o, -2, 16, -5.0, "#5a3f3a", "bars", 1.3)
    house("439594697", f"{S} 9", "Biały dom z ceglanymi opaskami", [22.9955694, 53.8411657], (2.4, 11.5, 1.6, 9.7), 8.0, ("gable", "parallel", 9.6, .35), "#e0ded8", "#6a4a42", "a white cube with fields of brick round its windows, a long balcony on the left, a brick cellar, thujas at the door.", plinth=("#a5664a", 1.4), seen=OLD, annex=((0, 6.9, 9.7, 13.1, 6.8),), chim=((6.2, 5.4, 10.5),), more=sl9)

    def sl8(o):
        for k in range(9):
            t, y = .3 + (k * 37 % 100) / 100 * 8.6, .7 + (k * 53 % 100) / 100 * 2.0
            o.box("front", .3, t, t + .5 + .06 * (k % 4), 0, .012, y, y + .09, ("#b9b6ac", "#a9a59a")[k % 2])
        for t in (3.3, 6.0):                                                             # two-coloured casings of new wood
            pane(o, "front", .3, t - .5, t + .5, 1.15, 2.6, "#c9a25c", panes=2, transom=.6, casing="#b98f4a", wide=.16)
        for t in (2.3, 4.6):
            upright(o, "front", .3, t, t + .5, .5, 3.1, ("#d9d7d0", "#cfccc4"), .25)
        leaf(o, "front", .3, 8.4, 1.0, .45, 2.75, "#c9a25c", "#b98f4a", 3)
        for y in (.8, 1.35, 1.9, 2.4):
            o.box("front", .3, 8.0, 8.8, .1, .115, y, y + .05, "#b08743")
        fence(o, -6, 16, -7.6, DK, "mesh", 1.5)
    house("439594665", f"{S} 8", "Bielony dom z bali", [22.9946411, 53.841254], (0, 9.75, .3, 7.2), 3.15, ("half_hip", "parallel", 5.9, .55, .45), "#dedcd4", "#4b524f", "a small old house of whitewashed logs with the paint flaking, new casings and a door of bare wood, a dark sheet roof with clipped ends. The photographs are of 2012, when it was being put in order.", plinth=("#a39c90", .3), pat="timber", seen=OLD, L=((2.4, .9, 1.1, 2.4), (5.2, .9, 1.1, 2.4)), R=((2.2, .9, 1.1, 2.4),), annex=((9.75, 11.8, 3.7, 7.2, 3.0),), more=sl8, age="before 1939 by its logs and size.")

    def sl11(o):
        o.box("right", 10.1, 0, 8.3, 0, .05, .5, 4.1, "#b5764f")                            # the end facing 13 is brick, the long side red boards
        o.j.blocks[-1]["pattern"] = "brick"
        upright(o, "front", 0, 0, 7.2, .5, 1.1, ("#7d3328", "#86392d"))
        o.box("front", 0, 7.4, 10.1, 0, .05, .5, 4.0, "#b5764f")
        o.j.blocks[-1]["pattern"] = "brick"
        pane(o, "front", 0, 8.1, 9.3, 1.4, 2.9, W, panes=2, out=.12)
        o.j.blocks += spruce(5.0, -2.6, 10.5, 2.2)
        fence(o, 4, 12, -4.6, DK, "bars", 1.7)
        flight(o, "front", 0, 5.0, 6.8, .5, 1.0, "#8f5a4a", 3)
    house("439594751", f"{S} 11", "Dom z czerwonych desek z ceglanym szczytem", [22.9949647, 53.8412371], (0, 10.1, 0, 8.3), 4.0, ("gable", "parallel", 7.3, .35), "#8a3a2c", "#8f4338", "a house of red boards whose western end is faced with brick, a red sheet roof with two chimneys, a spruce before the door.", pat="timber", gab="#b5764f", gpat="brick", seen=OLD, F=((1.6, 1.1, 1.4, 2.8),), R=((2.3, .5, 4.7, 5.2), (5.0, 1.1, 4.5, 6.0), (5.9, 1.0, 1.5, 3.0)), chim=((4.2, 3.6, 8.1), (6.8, 4.4, 8.1)), more=sl11)
    green = "#a3a678"
    house("439594719", f"{S} 13", "Zielony dom pod brązową dachówką", [22.9946289, 53.8412523], (0, 10.1, 1.8, 10.1), 3.8, ("gable", "parallel", 7.8, .55), green, "#5f4f45", "an olive-green house under a brown tiled roof, a bay with its own hipped roof, white windows with broad white surrounds.", plinth=("#8a6f64", .7), seen=OLD,
          F=((1.6, 1.5, 1.5, 3.1, 2), (8.6, 1.3, 1.5, 3.1)), L=((5.4, 1.0, 4.4, 5.7), (3.6, .7, 1.6, 2.7), (8.0, 1.0, 1.5, 2.9)), chim=((3.4, 5.4, 8.7), (6.0, 5.6, 8.6)),
          more=lambda o: (o.body(3.4, 6.95, 0, 1.85, 3.4, plinth_m=.7, color=green), o.roof("hip", "perpendicular", (3.4, 6.95, 0, 3.4), 3.4, 4.6, .4, color="#5f4f45"), pane(o, "front", 0, 4.0, 6.3, 1.45, 3.0, W, panes=2, casing="#e6e4dc"), o.j.blocks.extend(thujas((-.6, 2.4), -1.8, 3.2)), fence(o, -3, 12, -4.6, "#6a4a40", "mesh", 1.3)))
    house("439595248", f"{S} 14", "Kremowy dom szczytem do ulicy", [22.9943949, 53.8411967], (1.7, 9.7, 0, 9.1), 4.4, ("gable", "perpendicular", 8.4, .5), "#d9ceb9", "#8f3a38", "a cream house with a tall gable to the street under red verges, windows with upright bars, hydrangeas by the fence.", plinth=("#b89a8a", .9), seen=OLD,
          F=((4.0, 1.4, 1.6, 3.2, 4), (6.9, 1.4, 1.6, 3.2, 4), (5.6, .95, 5.2, 6.3, 3), (3.8, .45, 5.15, 5.65), (7.6, .45, 5.15, 5.65), (4.3, .6, .25, .65)), annex=((0, 1.7, 3.6, 6.8, 4.2),), more=lambda o: ([bush(o, t, -2.4, .7, 1.1, c) for t, c in ((2.2, "#e9e8df"), (3.4, "#dfe3cf"), (5.8, "#e9e8df"), (7.6, "#e3e6d6"))], fence(o, -2, 12, -3.4, "#8a5a50", "mesh", 1.2)))

    def sl15(o):
        o.rail("right", 10.5, 1.4, 6.8, 0, 3.55, "#3a3032", .95, .16)
        o.rail("front", 1.4, 8.0, 10.5, 0, 3.55, "#3a3032", .95, .16)
        leaf(o, "front", 1.4, 8.8, .9, .9, 2.9, "#6a2f38", W, 4)
        pane(o, "front", 1.4, 9.6, 10.1, 1.5, 2.7, W, panes=1)
        o.box("front", 0, 0, 8.0, 0, .03, .0, .95, "#a5714a")
        o.j.blocks[-1]["pattern"] = "brick"
        pane(o, "front", 0, 5.0, 5.9, .25, .75, "#5a4a42", panes=2)
        o.j.blocks += thujas((2.0,), -1.2, 3.3)
        fence(o, -2, 12, -3.0, "#5f3a38", "bars", 1.4)
        for t, c in ((3.6, "#c9506a"), (5.4, "#e6e2da"), (7.6, "#d9b53a"), (8.4, "#d9b53a")):
            bush(o, t, -2.0, .45, .75, c)
    house("439594921", f"{S} 15", "Biały dom z tarasem nad wejściem", [22.9943068, 53.8411618], (0, 8.0, 0, 8.0), 4.1, ("gable", "parallel", 7.5, .45), "#e3e0cf", "#7a3a35", "a house in pale siding over a brick foot, a red-brown tiled roof, narrow windows with raspberry curtains, a maroon door at the side under a terrace.", plinth=("#a5714a", .95), pat="timber", seen=OLD, F=((2.9, 1.5, 1.6, 3.2, 2), (5.1, .7, 1.6, 3.2), (6.4, .7, 1.6, 3.2)), R=((4.0, 1.0, 4.6, 5.9),), annex=((8.0, 10.5, 1.4, 6.8, 3.4),), chim=((4.7, 3.8, 8.5),), more=sl15)
    house("439594828", f"{S} 17", "Szary dom szczytem do ulicy", [22.9940809, 53.8410723], (0, 8.6, 0, 8.9), 6.3, ("gable", "perpendicular", 7.7, .5), "#b0a594", "#5a4f4a", "a grey-beige house with a low broad gable to the street, carved plaques beside the entrance at the side, black gates.", seen=OLD, F=((2.2, 1.5, 4.3, 5.6), (6.6, 1.6, 4.3, 5.7, 2), (5.6, 1.9, 1.2, 2.8, 2)), more=lambda o: ([o.box("front", 0, a, b, 0, .05, 2.7, 3.05, "#8a5a3c") for a, b in ((.4, 1.0), (1.4, 2.5))], fence(o, -3, 10, -3.6, DK, "bars", 1.5)))

    # --- Krótka, Flisaków, Stawy
    house("439594694", "Krótka 1", "Dom w gęstwinie", [22.9957567, 53.8414419], (0, 9.1, 2.0, 10.1), 8.0, ("hip", "parallel", 9.7, .4), "#c9bfae", "#6a5a54", "a two-storey cube behind a wall of young maples; hardly anything of it was seen.", seen=OLD, F=((2.2, 1.5, 4.6, 6.0), (6.8, 1.5, 4.6, 6.0), (2.2, 1.5, 1.6, 3.0)), annex=((4.9, 9.1, 0, 2.0, 4.3), (.8, 6.2, 10.1, 12.6, 7.7)), more=lambda o: [bush(o, -2 + 2.0 * k, -5.5, 1.6, 4.2 + .5 * (k % 3), LEAF[k % 4]) for k in range(8)])
    tan = "#a5917c"

    def kr2(o):
        for lo in (.9, 4.2):
            o.box("front", 0, 2.7, 6.8, 0, .02, lo, lo + 2.6, "#7d4f3a")
            for t in (3.6, 5.8):
                pane(o, "front", 0, t - .8, t + .8, lo + .1, lo + 2.3, W, panes=2)
        o.box("front", 0, 2.6, 6.9, 0, 1.9, -.4, .9, "#a97f6c", "#c5beb2")
        o.box("front", 0, 2.4, 7.0, 0, 1.9, 3.95, 4.15, "#b9ad9c")
        for y in (.9, 4.15):
            o.rail("front", 0, 2.6, 6.9, 1.85, y, "#8a3a38", .95, .17)
        o.box("front", 0, 5.9, 6.3, 1.5, 1.9, .9, 3.95, tan)
        for k in range(5):
            o.block(2.6 - .3 * (k + 1), 2.6 - .3 * k, -1.8, -.6, -.4, .75 - .18 * k, "#b5aa9c")
    house("439594860", "Krótka 2", "Dom z balkonem na całą szerokość", [22.9958086, 53.841489], (0, 6.9, 0, 8.3), 7.9, ("gable", "parallel", 9.1, .4), tan, "#5f4a42", "a tall beige house, a balcony over a raised terrace with red rails, brown brick between their French windows.", plinth=("#a97f6c", .9), seen=OLD, F=((1.4, 1.5, 1.4, 3.0, 2), (1.4, 1.5, 4.8, 6.4, 2)), annex=((2.9, 6.9, 8.3, 11.3, 3.6),), more=kr2)
    house("439594754", "Krótka 3", "Skrzydło z przejazdem", [22.9957244, 53.8414126], (0, 9.0, 0, 8.2), 6.5, ("gable", "parallel", 7.4, .4), tan, "#5f4a42", "the lower wing of the house at number 2: a red garage door, three windows upstairs and a covered passage to the yard at its end.", plinth=("#b58a78", .6), seen=OLD, F=((1.6, 1.3, 4.5, 5.6), (4.8, 1.2, 4.5, 5.7), (7.2, 1.2, 4.6, 5.8), (4.7, 2.0, 1.6, 2.9, 2)),
          more=lambda o: (o.box("front", 0, .7, 2.7, 0, .04, 0, 2.4, "#8a3035"), [o.box("front", 0, .7, 2.7, .04, .05, .4 + .4 * k, .43 + .4 * k, "#742a2e") for k in range(5)], o.box("front", 0, 6.4, 8.6, 0, .02, 0, 3.2, "#3d3834"), o.box("front", 0, 6.9, 8.2, .02, .03, 0, 2.5, "#6a7064")))
    house("439594800", "Flisaków 1", "Ciemna drewniana chatka", [22.9960674, 53.8408421], (0, 5.0, 0, 9.1), 2.5, ("gable", "perpendicular", 4.9, .35), "#4d352c", "#a5563c", "a tiny dark house of boards in a garden of cherry trees, one white window in its gable, an old red roof.", pat="timber", gab="#8a4a34", gpat="timber_upright", seen=OLD, F=((1.9, .95, 1.0, 2.1, 1),), more=lambda o: (o.j.blocks.extend(spruce(-3.2, -3.6, 8.0, 2.0)), o.j.blocks.extend(spruce(1.4, -4.4, 2.6, 1.0, "#5a7a72", "#6b8a82")), bush(o, 6.4, -2.4, 2.0, 3.8, None, .6)))
    house("439595238", "Flisaków 2", "Jasnozielony dom pod szarą blachą", [22.9959974, 53.8407763], (0, 7.2, 1.3, 7.5), 5.4, ("gable", "parallel", 6.5, .35), "#cbc79a", "#b5b9bb", "a pale green house with a white belt under a grey sheet roof, hung with a hedge.", seen=OLD, F=((1.8, 1.3, 1.3, 2.7), (5.6, .7, 3.5, 4.0)), annex=((5.2, 7.2, 0, 1.3, 3.8),), chim=((4.0, 4.2, 7.6),), more=lambda o: (o.box("front", 1.3, 0, 7.2, 0, .03, 3.2, 3.32, "#eceadf"), hedge(o, -1, 8, -5, 1.6)))
    house("439594849", "Flisaków 3", "Kremowy dom za jabłonią", [22.9959405, 53.8407003], (1.7, 10.3, 0, 8.1), 8.3, ("gable", "parallel", 9.9, .35), "#d9d3a5", "#5a4a44", "a cream cube behind an old leaning apple tree, a gate of white bars in a green fence.", seen=OLD, F=((3.8, 1.5, 4.9, 6.4), (8.0, 1.5, 4.9, 6.4), (3.8, 1.5, 1.8, 3.2), (8.0, 1.5, 1.8, 3.2)), annex=((0, 1.7, 5.1, 8.1, 7.2),), more=lambda o: (fence(o, -7, 2, -8.4, "#3f7a5a", "bars", 1.4), fence(o, 2, 5.4, -8.4, "#e3e3df", "bars", 1.5), bush(o, 2.5, -4.6, 2.2, 4.4, None, 1.2)))

    ST = "Stawy"

    def st2(o):
        o.body(8.3, 10.7, 0, 6.7, 2.9, plinth_m=.3, color="#b5b2b0")
        slab(o, 8.2, 11.2, -.35, 5.6, 2.9, 3.6, "#a9adb0")
        pane(o, "front", 0, 9.5, 10.2, .8, 2.5, W, panes=2)
        hedge(o, -2, 13, -3.4, 1.1)
        for t in (1.8, 4.2, 6.4, 8.2):
            bush(o, t, -1.2, .55, 1.4, "#5f8a3c")
    house("439594688", f"{ST} 2", "Szary domek pod szeroką blachą", [22.9952892, 53.8420855], (0, 8.6, 0, 5.5), 3.1, ("half_hip", "parallel", 6.5, .5, .55), "#b5b2b0", "#a9adb0", "a low grey house under a high roof of pale ribbed sheet running down over a porch, round bushes and a low hedge of creeper before it.", seen=OLD, F=((2.2, 1.0, 1.0, 2.6), (7.2, .85, .9, 2.6)), chim=((4.8, 3.0, 7.2),), more=st2)
    house("439595289", f"{ST} 3", "Oliwkowy dom z podcieniem", [22.9950862, 53.8418094], (0, 9.6, 0, 9.0), 7.7, ("gable", "parallel", 9.3, .3), "#86935a", "#5a554f", "an olive-green cube with a deep open porch cut into its corner, a small terrace with steps and a pale rail, a spruce on the lawn.", plinth=("#8f8f88", .9), seen=OLD, F=((1.9, 1.5, 5.0, 6.6), (6.5, 1.9, 5.2, 6.9), (1.9, 1.5, 1.9, 3.5)), annex=((2.3, 5.8, 9.0, 11.2, 6.9),),
          more=lambda o: (o.box("front", 0, 4.2, 9.2, -.02, .03, 1.2, 4.0, "#c9c8c0"), o.box("front", 0, 4.2, 4.5, .03, .06, 1.2, 4.0, "#6f7c48"), o.box("front", 0, 4.2, 9.2, .03, .06, 3.85, 4.0, "#6f7c48"), pane(o, "front", 0, 6.0, 8.3, 1.25, 3.4, W, panes=3), o.box("front", 0, 4.3, 9.4, 0, 1.4, -.3, 1.15, "#a39e94", "#b9b4aa"), o.rail("front", 0, 5.6, 9.4, 1.35, 1.15, "#a9aca9", .9, .2), flight(o, "front", -.2, 3.0, 4.3, 1.1, 1.2), o.j.blocks.extend(spruce(-.6, -3.6, 3.8, 1.5)), fence(o, -5, 12, -5.4, "#8a3f3a", "mesh", 1.2), bush(o, 6.2, -4.6, 1.2, 1.5)))

    def st4(o):
        tin = "#3f4749"
        o.body(.0, 6.75, 0, 1.6, 5.2, plinth_m=1.1, color="#e6e2d8")
        o.roof("gable", "perpendicular", (2.0, 5.4, -.1, 5.0), 6.4, 8.6, .4, color=tin, gable="#e6e2d8")
        o.block(2.2, 5.2, 0, 4, 5.2, 6.5, "#e6e2d8")
        pane(o, "front", 0, 3.0, 4.4, 5.3, 7.2, W, panes=2)
        for t in (.9, 8.0):
            o.block(t - .75, t + .75, .9, 4, 5.4, 6.8, "#e6e2d8")
            o.roof("gable", "perpendicular", (t - .85, t + .85, .8, 4.6), 6.7, 7.8, .3, color=tin, gable="#e6e2d8")
            pane(o, "front", .9, t - .5, t + .5, 5.75, 6.8, W, panes=2)
        for t in (1.5, 4.6):
            pane(o, "front", 0, t - .8, t + .8, 2.1, 3.7, W, panes=2)
            pane(o, "front", 0, t - .6, t + .6, .25, .85, W, panes=2)
        o.block(9.6, 10.1, .1, .6, -.3, 4.9, "#c9c5bb")
        o.block(6.7, 10.2, 0, 1.6, 4.7, 5.0, "#c9c5bb")
    house("439594666", f"{ST} 4A", "Dom z trzema szczycikami", [22.9951699, 53.8419713], (0, 10.15, 1.5, 10.5), 5.1, ("gable", "parallel", 9.2, .5), "#e6e2d8", "#3f4749", "a house under a dark sheet roof with a big gable between two small ones and an open porch on a square pier. In 2012, the only year on Street View, its bricks were still bare; the pale plaster is a guess.", plinth=("#9a9a96", 1.1), seen=OLD, F=((8.3, 1.2, 2.1, 3.7),), annex=((3.3, 6.7, 10.5, 13.3, 6.6),), chim=((7.2, 5.4, 10.0),), more=st4)
    house("439594690", f"{ST} 5", "Domek w szarym sidingu pod bordową blachą", [22.995087, 53.8415507], (2.2, 10.8, 0, 6.0), 2.95, ("gable", "parallel", 5.5, .35), "#c5bfc0", "#8a2f35", "a low house in pale siding under a maroon sheet roof, a glazed porch at its left end, red mesh fence and gates, big spruces.", plinth=("#8f8c92", .5), pat="timber", seen=OLD, F=((4.6, 1.2, 1.0, 2.5), (8.4, 1.2, 1.0, 2.5)), annex=((0, 2.2, .7, 4.3, 2.7), (2.3, 7.6, 6.0, 8.4, 2.6)), chim=((6.0, 3.0, 6.2),),
          more=lambda o: (pane(o, "front", .7, .5, 1.7, 1.0, 2.3, "#7fb0b0", panes=2), fence(o, -1, 11.4, -2.6, "#a03c3a", "mesh", 1.3), o.rail("front", -2.6, 11.4, 16.6, 0, .1, "#b03a3a", 1.5, .2), o.j.blocks.extend(spruce(15.6, 1.5, 13.5, 2.8)), o.j.blocks.extend(spruce(12.8, 6.0, 9.5, 1.9))))

    def st7(o):
        for k in range(120):
            side = k % 3 == 0
            u, y = (k * 37 % 100) / 100, (k * 53 % 101) / 100
            if side:
                bush(o, 2.35, .4 + u * 5.2, .55, 1 + y * 7, LEAF[k % 4], 0 + y * 7)
            elif y * 7.4 + .6 < 8.0 - 2.6 * u * 1.2:
                bush(o, 2.5 + u * 4.8, -.05, .55, 1 + y * 7, LEAF[k % 4], y * 7)
        fence(o, -1, 14, -6.4, "#6a5a56", "bars", 1.2)
        for t, d, r, y, c in ((1.0, -4.6, .8, 2.8, "#a9a53a"), (5.0, -4.2, 1.1, 1.6, "#b5484a"), (7.4, -4.4, .9, 1.2, "#d9b53a"), (11.4, -4.8, 1.7, 2.6, "#c9c36a"), (13.6, -2.8, 2.0, 4.6, "#5a2f3c")):
            bush(o, t, d, r, y, c)
        o.j.blocks += thujas((3.2, 8.8), -3.0, 4.4)
        for k in range(3):
            bush(o, -1.2, -4.4, .6, 1.3 + .95 * k, "#7a9a3c", .2 + .95 * k)
    house("439595268", f"{ST} 7", "Dom w dzikim winie", [22.9951294, 53.8413484], (2.4, 12.4, 0, 10.1), 8.1, ("gable", "parallel", 10.1, .35), "#a89a86", "#8a4a3c", "a brown pebbled cube half swallowed by creeper, an ochre belt under the roof, a garden of clipped trees, thujas and flower beds behind wrought railings.", plinth=("#a5614a", 1.0), seen=OLD, F=((8.8, 1.6, 5.2, 6.8), (11.2, 1.2, 5.2, 6.8), (9.6, 2.2, 1.9, 3.5, 3), (5.0, 1.5, 5.2, 6.6)), annex=((0, 2.4, 5.2, 8.5, 4.7),), chim=((5.4, 4.8, 10.9),), more=lambda o: (o.box("front", 0, 2.4, 12.4, 0, .04, 7.4, 7.65, "#c98f4a"), st7(o)))

    def st9(o):
        for side, line, a, b in (("left", 0, 1.0, 10.9), ("front", 1.0, 0, 5.6)):
            upright(o, side, line, a, b, .3, 1.0, ("#74302f", "#7d3634"))
            o.box(side, line, a, b, 0, .06, 1.0, 1.08, "#5f2827")
        o.box("front", 1.0, .2, 5.4, .05, .08, 3.0, 3.1, "#5f2827")
        fence(o, -1, 6, -1.4, "#8a4a48", "mesh", 1.2)
    house("439595259", f"{ST} 9", "Domek z bordowych desek", [22.9952379, 53.8409177], (0, 6.0, 1.0, 10.9), 2.9, ("gable", "perpendicular", 4.9, .4), "#7a3433", "#a5443c", "a low house of maroon boards right on the street, level on the walls and upright in the dado and the gable, under a faded red sheet roof.", pat="timber", gab="#5f3a30", gpat="timber_upright", seen=OLD, F=((1.8, 1.0, 1.15, 2.4), (4.2, 1.0, 1.15, 2.4)), R=((3.2, .9, 1.15, 2.4), (7.8, .9, 1.15, 2.4)), chim=((3.0, 4.6, 5.9),), more=st9, age="before 1939 by its logs and size.")
    ash, coal = "#b9bcc0", "#5a5f66"

    def st11(o):
        o.box("front", 1.4, 0, 9.2, 0, .03, 6.1, 7.6, coal)
        o.body(0, 4.7, 0, 1.45, 3.5, plinth_m=.9, color=ash)
        o.block(-.1, 4.8, -.1, 1.4, 3.5, 3.65, coal)
        o.rail("front", 0, 0, 4.7, 0, 3.65, "#7d8286", .95, .13)
        pane(o, "front", 0, .6, 4.1, 1.4, 3.0, W, panes=3)
        pane(o, "front", 1.4, 1.2, 2.9, 3.8, 5.9, W, panes=2)
        for t in (0, 4.5, 9.0):
            o.box("front", 0 if t < 5 else 1.4, t, t + .2, 0, .03, .9, 3.5 if t < 5 else 6.1, coal)
        fence(o, 0, 10, -2.6, "#6a3f3c", "bars", 1.2)
    house("439594676", f"{ST} 11", "Szary dom z grafitowymi pasami", [22.9952673, 53.8407936], (0, 9.2, 1.4, 9.9), 7.6, ("gable", "parallel", 8.4, .2), ash, "#34373a", "a pale grey cube with bands of dark grey, a bay with a wide window under a balcony.", plinth=(coal, .9), seen=OLD, F=((7.0, 1.4, 4.2, 5.7), (7.0, 1.4, 1.5, 3.0)), annex=((2.2, 6.8, 9.9, 11.9, 5.0),), more=st11)
    rose = "#c5aea2"
    house("1106006236", f"{ST} 12", "Beżowy dom pod czerwoną dachówką", [22.9952241, 53.8409758], (0, 8.45, 0, 10.1), 4.6, ("gable", "perpendicular", 8.3, .35), rose, "#a5483a", "a rosy beige house with its gable to the street, brown windows, a flat dormer on the side of the garden and a row of young thujas.", plinth=("#e6e4df", .8), seen=OLD,
          F=((3.4, 1.3, 1.5, 3.3, 2), (4.3, 1.2, 4.9, 6.2, 2), (2.2, .55, 4.9, 5.5), (6.4, .55, 4.9, 5.5)), frame=BR, annex=((8.45, 10.3, 4.6, 7.2, 3.8),), chim=((2.6, 5.0, 8.6),),
          more=lambda o: (o.block(-.1, 3.0, 2.4, 7.0, 4.6, 6.6, rose), o.block(-.4, 3.4, 2.1, 7.3, 6.6, 6.75, "#a5483a"), [pane(o, "left", -.1, d - .5, d + .5, 5.1, 6.3, BR, panes=2) for d in (3.4, 4.7, 6.0)], o.j.blocks.extend(thujas((-3, -1.6, -.2, 1.2, 2.6, 4.0, 5.4, 6.8), -4.2, 1.7))))

    # --- Saperów
    SA = "Saperów"
    house("439594922", f"{SA} 1a", "Zielonkawy domek szczytem do ulicy", [22.997108, 53.8405985], (7.0, 11.6, 0, 7.5), 3.1, ("gable", "perpendicular", 5.2, .45), "#c3cfa8", "#8f989c", "a small house in pale green siding behind a high hedge, its gable to the street under grey sheet.", pat="timber", F=((9.3, .9, 3.35, 3.95), (9.3, 1.2, 1.0, 2.3)), annex=((.1, 7.0, 4.1, 7.5, 4.6, "#d9d5c8", "#8f989c"),), more=lambda o: (hedge(o, 2, 17, -4.2, 2.6), fence(o, 2, 17, -5.0, "#7a3f3a", "pales", 1.2)))
    house("439594704", f"{SA} 1", "Szary dom z daszkiem nad wejściem", [22.996951, 53.8405163], (0, 7.2, 1.3, 7.0), 6.3, ("hip", "parallel", 7.3, .55), "#96929a", "#5a4a44", "a lilac-grey cube under wide eaves, a porch under a brown gable beside it.", F=((2.0, 1.2, 4.0, 5.4, 2), (5.2, 1.5, 4.0, 5.4, 2)), chim=((4.2, 3.2, 8.0),),
          more=lambda o: (o.body(.6, 4.4, 0, 1.35, 2.5, plinth_m=.3, color="#96929a"), o.roof("gable", "perpendicular", (.3, 4.7, -.2, 1.4), 2.5, 4.0, .4, color="#5a4038", gable="#96929a"), pane(o, "front", 0, 1.4, 2.4, 1.2, 2.2, W, panes=2), fence(o, -2, 8, -4.6, "#8a6a48", "slats", 1.6)))
    house("439594770", f"{SA} 2", "Biały domek pod różową blachą", [22.9968397, 53.840458], (0, 8.1, 0, 8.6), 3.1, ("gable", "parallel", 6.1, .35), "#e3e1da", "#b5564c", "a low white house behind a hedge, a wide roof of faded red sheet, a white chimney, an apple tree full of fruit beside it.", F=((2.2, 1.3, 1.0, 2.4), (5.9, 1.3, 1.0, 2.4)),
          more=lambda o: (stack(o, 4.9, 3.4, 5.6, 6.9, (.8, .6), "#d9d7d0"), hedge(o, -3, 10, -3.4, 2.5), [bush(o, 11.5 + .9 * (k % 3), -2.4 + 1.1 * (k // 3), 1.1, 2.6 + .4 * (k % 2), LEAF[k % 4], .7) for k in range(6)], [bush(o, 11 + (k * 37 % 30) / 10, -3.2 + (k * 13 % 20) / 10, .09, 1.7 + (k * 7 % 12) / 10, "#c23a35", 1.55 + (k * 7 % 12) / 10) for k in range(14)]))
    pine, pine2 = "#9a6530", "#8a5828"

    def sa3(o):
        gable_boards(o, "front", 0, 1.7, 6.9, 2.75, 5.35, (pine, pine2, "#a56e36"), .22)
        o.box("front", 0, 1.5, 7.1, 0, .1, 2.6, 2.76, "#3f5a40")
        pane(o, "front", 0, 4.0, 4.6, 3.6, 4.2, "#8a6238", panes=1)
        o.block(-.3, 2.0, 1.0, 5.0, 2.4, 2.55, "#3f5a40")
        leaf(o, "front", 1.0, 1.0, .95, .2, 2.2, "#8a3a2c", "#7a3226")
        for k in range(5):                                                               # panels of interlaced boards with arched tops
            a = -3.0 + 2.6 * k
            for j in range(7):
                o.block(a + .06, a + 2.5, -3.62 + .03 * (j % 2), -3.56 + .03 * (j % 2), .15 + .19 * j, .33 + .19 * j, ("#7d6a48", "#86724f")[j % 2])
            for j, (p, q) in enumerate(((.35, 2.2), (.75, 1.8))):
                o.block(a + p, a + q, -3.6, -3.55, 1.48 + .11 * j, 1.6 + .11 * j, "#86724f")
            o.block(a - .05, a + .05, -3.65, -3.5, -.2, 1.6, "#6a5a3e")
        bush(o, 3.0, -1.6, 1.3, 2.6, "#8a8f4a")
        bush(o, 5.8, -1.6, 1.5, 3.2)
    house("439594677", f"{SA} 3", "Domek z drewnianym szczytem", [22.9968562, 53.8404667], (1.9, 6.7, 0, 8.7), 2.7, ("gable", "perpendicular", 5.3, .55), "#b5aca0", "#3f5a40", "a small plastered house whose gable is filled with upright boards of varnished pine, green edges to the roof, a fence of interlaced boards with arched tops.", gab=pine, gpat="timber_upright", F=((4.3, 1.2, 1.0, 2.2),), annex=((0, 1.9, 1.0, 8.7, 2.4), (3.4, 9.0, 8.7, 10.6, 2.6)), more=sa3)
    pink = "#c5807c"
    house("439594794", f"{SA} 4", "Różowy dom z balkonami", [22.9965969, 53.8403816], (0, 8.5, 0, 10.7), 7.9, ("gable", "parallel", 10.2, .4), pink, "#6a4a42", "a pink cube with a balcony over a terrace on its left side, brick-red rails, two little attic windows.", plinth=("#8f5f5a", .7),
          F=((6.4, 1.7, 1.6, 3.1, 2), (6.4, 1.7, 4.4, 5.8, 2), (2.2, 1.9, 1.5, 3.0, 3), (2.2, 1.9, 4.3, 5.8, 3), (2.4, .8, 7.0, 7.35), (6.2, .8, 7.0, 7.35)), chim=((4.6, 5.0, 11.0),), more=lambda o: ([balcony(o, "front", 0, .1, 4.2, 1.2, y, "#b5484a", "#d9b9b4") for y in (.9, 3.75)], o.block(0, 4.4, -1.4, 0, 6.5, 6.62, "#6a4a42"), flight(o, "front", -.3, 4.3, 5.4, .9, 1.2), fence(o, -1, 10, -7.0, "#8f9599", "bars", 1.3, post="#8f9092"), [bush(o, t, -3.4, .9, 1.4, c) for t, c in ((-.2, None), (1.4, "#d9a9b0"), (3.4, "#6f9a42"))]))

    def sa5(o):
        for k, t in enumerate((4.3, 4.85, 5.4)):
            slab(o, t - .27, t + .27, .65, 3.5, 2.62, 4.28, ("#b9c3c9", "#aab5bc", "#9a7a6c")[k], thick=.07)
        o.body(-3.2, 0, .2, 5.4, 2.3, plinth_m=.1, color="#d9d7d0")
        slab(o, -3.4, 0.2, -.1, 5.6, 2.3, 3.2, "#8a4434")
        leaf(o, "front", .2, -2.2, 1.3, .1, 2.1, "#c08a3c", "#b07d34")
        o.body(12.1, 15.1, 1.1, 4.1, 2.3, plinth_m=.2, color="#d9d7d0", pattern="timber")
        slab(o, 12.0, 15.4, .7, 4.4, 2.35, 3.3, "#7d4236")
        bush(o, 7.5, .85, .4, 2.2, "#8a5a8a", 1.4)
        fence(o, 0, 12, -1.6, "#a39278", "pales", 1.25)
        fence(o, 12, 17, -1.6, "#6a4a3c", "pales", 1.5)
    house("439594673", f"{SA} 5", "Długi niski dom pod rdzawą blachą", [22.996461, 53.8403388], (0, 12.1, 1.1, 5.9), 2.6, ("gable", "parallel", 4.4, .4), "#d9d7d0", "#82412f", "a long low house in white siding right by the street, a rusty sheet roof with three newer strips, a store with a door of yellow boards at its left end, old palings before it.", pat="timber", F=((4.9, 1.0, .9, 2.1), (9.8, .7, .9, 2.0)), chim=((3.4, 3.4, 5.2), (7.8, 3.4, 5.2)), more=sa5)

    def sa6(o):
        o.body(8.2, 11.85, 3.0, 9.3, 3.1, plinth_m=.3, color="#e9e2d3")
        o.roof("gable", "parallel", (8.2, 11.85, 1.6, 9.3), 3.1, 6.7, .4, color="#4f3d35", gable="#e9e2d3")
        o.box("front", 3.0, 8.7, 11.4, 0, .04, .05, 2.4, "#8a5a38")
        o.box("front", 0, 3.4, 6.4, 0, .05, .3, 2.7, "#a5815c")
        o.j.blocks[-1]["pattern"] = "brick"
        leaf(o, "front", -.05, 4.9, 1.0, .35, 2.5, "#5a3526", "#4a2c20", 2)
        o.roof("hip", "parallel", (2.6, 7.2, -1.7, .4), 2.75, 3.4, .2, color="#4f3d35")
        for t in (2.8, 7.0):
            o.block(t - .08, t + .08, -1.6, -1.44, 0, 2.75, "#5a3f34")
        for t in (1.4, 7.4):
            o.box("front", 0, t - .7, t + .7, 0, .3, 1.0, 1.25, "#c9607a")
        fence(o, -4, 6, -7.6, DK, "bars", 1.5, post="#c9b79a")
    house("1106006259", f"{SA} 6", "Biały dom z kamiennym gankiem", [22.9964588, 53.8403381], (0, 8.2, 0, 10.1), 4.3, ("gable", "perpendicular", 7.4, .8), "#efe9dc", "#4f3d35", "a cream house under a wide brown roof, its gable to the street, a porch on posts before a wall of split stone, flower boxes, a garage in the wing.", F=((1.4, 1.7, 1.3, 2.7, 2), (4.7, 1.2, 4.5, 5.8, 2), (7.5, .8, 4.2, 5.3)), frame=BR, chim=((6.2, 5.6, 8.4),), more=sa6, age="2000s by its shape.")

    def sa7(o):
        o.body(.6, 4.4, 0, 2.3, 3.0, plinth_m=.2, color="#a5a3ad")
        o.block(.3, 4.7, -.3, 2.3, 3.0, 3.2, "#4a322c")
        for k in range(4):
            o.block(.35, 4.65, -.28, -.22, 3.3 + .25 * k, 3.48 + .25 * k, "#4a322c")
            for t in (.3, 4.65):
                o.block(t, t + .06, -.25, 2.2, 3.3 + .25 * k, 3.48 + .25 * k, "#4a322c")
        for t in (.4, 4.6):
            o.block(t - .08, t + .08, -.26, -.1, 3.2, 5.6, "#4a322c")
        o.roof("gable", "perpendicular", (.1, 4.9, -.5, 5.5), 5.5, 7.0, .25, color="#4a4542", gable="#6a5a52")
        pane(o, "front", 2.2, 1.6, 3.6, 3.3, 5.3, "#b5823c", panes=3)
        pane(o, "front", 0, 1.8, 2.9, 1.1, 2.5, W, panes=2)
        leaf(o, "front", 2.2, 5.1, .95, .3, 2.4, "#d9d7d0")
        o.j.blocks += thujas((6.6,), -2.2, 7.2)
        fence(o, -4, 9, -5.4, "#4a3230", "bars", 1.4)
    house("439594675", f"{SA} 7", "Szary dom z drewnianym balkonem", [22.9960326, 53.8402681], (0, 7.2, 2.2, 8.5), 5.6, ("gable", "parallel", 7.6, .35), "#a5a3ad", "#4a4542", "a lilac-grey house with a deep balcony of dark planks under its own gable, a paved path and a tall thuja at the door.", F=((6.3, .9, 1.2, 2.6), (6.3, .9, 4.0, 5.3)), annex=((1.0, 4.4, 8.5, 10.2, 4.0),), more=sa7)

    def sa10(o):
        old = ("#6a5a4c", "#75655a", "#5f5044", "#7d6c5c")
        gable_boards(o, "front", 0, -.1, 4.9, 2.45, 4.5, old, .24)
        for k in range(8):
            t, y = .2 + (k * 37 % 100) / 100 * 4, .5 + (k * 53 % 100) / 100 * 1.5
            o.box("front", 0, t, min(4.7, t + .7), 0, .012, y, y + .3, ("#cfc8b0", "#d6d0bf")[k % 2])
        for k in range(3):                                                               # boards leaning on the corner
            slab(o, -.7 + .16 * k, -.55 + .16 * k, -.5, .1, 0, 2.2, old[k], thick=.1)
        for k in range(9):
            bush(o, -1.0 + .9 * k, -1.5 - .5 * (k % 2), .55, 1.1, ("#c9a92f", "#8f9a3c")[k % 2])
        bush(o, -3.2, 1.0, 2.0, 4.4, None, .4)
        fence(o, -6, 8, -3.2, "#8a7a66", "pales", .95)
    house("439595276", f"{SA} 10", "Opuszczony domek ze szczytem z desek", [22.996233, 53.8402705], (0, 4.8, 0, 10.5), 2.4, ("gable", "perpendicular", 4.55, .45), "#dedbcf", "#6f675f", "a deserted cottage of flaking white plaster under an old roof, its gable filled with grey upright boards, planks leaning at the corner, the garden gone to goldenrod.", gab="#6a5a4c", gpat="timber_upright", F=((3.6, .9, .9, 2.0, 2),), annex=((4.8, 6.8, 2.3, 8.5, 2.0),), more=lambda o: (stack(o, 1.2, 5.2, 3.6, 5.3, (.6, .6), "#a5998c"), sa10(o)), age="before 1939 by its size and gable.")
    house("439594752", f"{SA} 11", "Szary dom z zadaszonym tarasem", [22.9956548, 53.8404964], (0, 9.2, 0, 9.0), 8.6, ("gable", "parallel", 10.0, .3), "#a9a6a6", "#4d5258", "a tall grey house behind a thuja hedge, few small windows towards the street, a deck under a roof of dark timber at its side.", F=((2.6, .9, 7.4, 8.4), (6.2, .7, 4.8, 6.0), (6.2, .8, 3.0, 3.7)),
          more=lambda o: (o.box("right", 9.2, 1.0, 5.0, 0, 3.6, 2.6, 2.8, "#4a3a32"), [o.block(t - .06, t + .06, d - .06, d + .06, 0, 4.9, "#4a3a32") for t in (9.4, 12.7) for d in (1.1, 4.9)], slab(o, 9.2, 13.1, .7, 5.3, 4.8, 4.8, "#4a3a32"), [o.box("right", 9.2, 1.0, 1.06, 0, 3.6, 2.95 + .3 * k, 3.1 + .3 * k, "#4a3a32") for k in range(3)], hedge(o, -4, 18, -5.6, 2.3)))

    def sa12(o):
        block = "#c9c9c4"
        o.block(3.0, 7.4, -.1, 3.6, 3.2, 6.4, block)
        o.roof("gable", "perpendicular", (2.9, 7.5, -.2, 4.4), 6.4, 8.0, .5, color="#3a3d41", gable="#a5785c")
        pane(o, "front", -.1, 4.2, 6.0, 3.9, 6.0, "#5a5552", panes=2)
        for k in range(11):
            o.box("front", 0, 0, 10.2, 0, .012, .4 + .25 * k, .415 + .25 * k, "#adada8")
        upright(o, "front", -.02, 4.5, 5.9, .4, 2.7, ("#8f7a62", "#9a866c"), .24)
        o.block(4.0, 6.6, -1.2, 0, -.2, .35, "#9a8a74")
        fence(o, -3, 12, -6.5, "#9aa09a", "mesh", 1.4)
    house("439594875", f"{SA} 12", "Dom w budowie", [22.9958436, 53.8404575], (0, 10.2, 0, 7.3), 3.2, ("half_hip", "parallel", 8.4, .6, .4), "#c9c9c4", "#3a3d41", "a house still unplastered in September 2024: walls of pale blocks, a dark tiled roof with a big dormer, boards nailed over the doorway.", F=((1.8, 1.4, 1.2, 2.7), (8.6, .9, 1.2, 2.7)), frame="#5a5552", more=sa12)
    sun, sun2, ox = "#c98f2c", "#d09a38", "#8f2f2a"

    def sa13(o):
        gable_boards(o, "front", 0, -.1, 7.3, 3.0, 5.45, (sun, sun2, "#bd8427"), .2)
        for side, line, a, b in (("front", 0, 0, 7.2), ("left", 0, 0, 10.7), ("right", 7.2, 0, 10.7)):
            upright(o, side, line, a, b, .2, 1.05, (ox, "#9a3832"))
            o.box(side, line, a, b, 0, .07, 1.05, 1.15, sun2)
        o.box("front", 0, -.1, 7.3, 0, .09, 2.86, 3.02, sun2)
        for t in (.06, 3.6, 7.14):
            o.box("front", 0, t - .07, t + .07, 0, .08, 1.15, 2.9, sun2)
        fence(o, -3, 9, -3.4, "#8a6a5c", "mesh", 1.2)
        for t, d, r, y in ((4.6, -1.9, 1.3, 4.6), (6.2, -2.4, 1.6, 5.4), (7.8, -1.8, 1.4, 4.4), (-2.2, 2.0, 1.4, 3.6)):
            bush(o, t, d, r, y, None, .5)
    house("439594767", f"{SA} 13", "Żółty drewniany dom z czerwonym cokołem", [22.9949418, 53.8404684], (0, 7.2, 0, 10.7), 2.95, ("gable", "perpendicular", 5.45, .5), sun, "#8f3a34", "yellow weatherboards over a dado of red upright boards, upright boards again in the gable, white windows half lost in the trees.", plinth=("#8f8a82", .2), pat="timber", gab=sun, gpat="timber_upright", F=((2.0, 1.0, 1.3, 2.6, 2), (5.3, 1.1, 1.3, 2.6, 2)), L=((3.0, 1.0, 1.3, 2.6, 2), (7.6, 1.0, 1.3, 2.6, 2)), R=((3.0, 1.0, 1.3, 2.6, 2), (7.6, 1.0, 1.3, 2.6, 2)), chim=((3.0, 5.4, 6.4),), more=sa13, age="before 1939 by its boards.")
    brickred = "#a5523c"
    house("439594700", f"{SA} 16", "Biały dom pod pomarańczowym dachem", [22.9951244, 53.8404991], (4.6, 11.1, 0, 14.0), 5.0, ("gable", "perpendicular", 7.9, .5), "#e6e4dc", "#b5603a", "a white house with its gable to the street under an orange roof, tall brick chimneys.", pat="timber", F=((6.2, 1.2, 1.3, 2.7), (9.4, 1.2, 1.3, 2.7), (7.8, 1.2, 4.9, 6.2)), annex=((.6, 4.6, 5.0, 9.4, 2.9),), chim=((5.6, 5.0, 8.3), (6.4, 8.0, 8.8)))

    def sa18(o):
        o.body(0, 4.65, 0, .6, 6.9, plinth_m=2.5, color="#e6e4dc", pattern="timber")
        for side, line, a, b in (("front", 0, 0, 4.65), ("front", .6, 4.65, 9.0), ("right", 9.0, .6, 9.7), ("left", 0, 0, 9.7)):
            o.box(side, line, a, b, 0, .04, 0, 2.5, brickred)
        o.roof("gable", "perpendicular", (0, 9.0, 0, 5), 6.9, 10.4, .6, color="#b5603a", gable="#e6e4dc", pattern="timber")
        for y in (3.2, 5.6):
            pane(o, "front", 0, 1.4, 2.9, y, y + 1.3, "#4a2f2a", panes=2)
            pane(o, "front", .6, 5.9, 7.8, y, y + 1.3, "#4a2f2a", panes=3)
        pane(o, "front", .6, 5.2, 5.9, 8.0, 8.5, "#4a2f2a", panes=1)
        o.box("front", .6, 5.2, 8.2, .04, .08, .05, 2.2, "#5a382e")
        fence(o, -2, 14, -5.4, "#7d6f62", "pales", 1.4)
    house("439595230", f"{SA} 18", "Duży dom w białym sidingu na ceglanym parterze", [22.9949265, 53.8404649], (0, 9.0, .6, 9.7), 6.9, ("gable", "parallel", 10.2, .55), "#e6e4dc", "#b5603a", "a large house, white siding over a brick-red ground floor with a garage, dark windows, an orange tiled roof with brick chimneys, a round-topped paling fence.", plinth=(brickred, .4), pat="timber", F=(), frame="#4a2f2a", annex=((9.0, 13.0, 9.7, 13.5, 2.3, brickred, "#77736c"), (0, 9.0, 9.7, 15.0, 2.3, brickred, "#77736c")), chim=((3.6, 5.0, 11.3), (6.4, 5.0, 10.9)), more=sa18)

    # --- Retmańska
    RE = "Retmańska"
    leafg = "#b3c97a"

    def re1(o):
        o.body(-.2, 2.9, -1.1, .05, 5.1, plinth_m=.1, color=leafg)
        o.block(-.2, 2.9, -1.12, 0, -.1, 2.1, "#6f7f52")
        o.block(-2.6, 3.3, -1.5, 1.2, 5.1, 5.28, "#4a3a34")
        o.block(-2.4, -2.2, -1.3, -1.1, 0, 5.1, "#4a3a34")
        pane(o, "front", -1.1, 1.1, 2.1, 3.3, 4.7, W, panes=2)
        for k in range(8):
            o.block(-1.6, -.2, -1.1 - .3 * (k + 1), -1.1 - .3 * k, -.1, 2.1 - .27 * k, "#8a5a48")
        o.box("front", 0, 3.4, 6.2, 0, .05, .05, 2.2, "#5f2f33")
        o.box("front", 0, 3.0, 6.5, 0, .35, 2.45, 2.6, "#8a5a48")
        for k in range(7):
            o.box("front", 0, 3.2 + .45 * k, 3.55 + .45 * k, .05, .33, 2.6, 2.85, ("#c23a3f", "#d9606a", "#7a9a4a")[k % 3])
        fence(o, -4, 12, -5.4, DK, "bars", 1.5)
    house("439594801", f"{RE} 1", "Zielony dom z ukwieconym balkonem", [22.9966536, 53.8401633], (0, 7.0, 0, 9.0), 7.0, ("gable", "perpendicular", 10.1, .45), leafg, "#7a3a38", "a bright green house with a steep gable to the street, a garage below, a covered flight of steps at the side and a box of red flowers under the window.", plinth=("#6f7f52", 2.4), seen=OLD, F=((4.7, 2.0, 3.5, 5.1, 3), (3.4, 1.9, 6.4, 7.9, 3)), more=re1, age="1970s to 1990s by its shape.")

    def re2(o):
        slab(o, -.35, 5.9, 1.6, 4.35, 3.3, 5.75, "#d9a52f", thick=.14)
        slab(o, -.35, 5.9, 4.35, 7.1, 5.75, 3.3, "#d9a52f", thick=.14)
        o.block(3.2, 4.1, 2.6, 3.4, 4.45, 4.7, "#59646b")
        slab(o, 4.2, 10.4, -.2, 2.1, 2.5, 3.2, "#cdb26a")
        slab(o, 0, 4.2, -.2, 2.1, 2.5, 3.2, "#7d7d78")
        for t in (.3, 2.1, 4.1):
            o.block(t - .08, t + .08, -.1, .06, 0, 2.5, "#7a3a35")
        for k in range(9):
            bush(o, .4 + .45 * k, -.2, .25, 2.1, ("#c9506a", "#8a5aa5", "#6f9a42")[k % 3], 1.6)
        for t in (6, 7.4, 8.8):
            bush(o, t, -1.6, .7, 1.0, "#e6e6dc")
        fence(o, -2, 11, -2.4, "#4f8a72", "mesh", 1.4)
    house("439595295", f"{RE} 2", "Domek pod żółto-czerwonym dachem", [22.996518, 53.840096], (0, 9.1, 2.0, 6.7), 3.2, ("gable", "parallel", 5.75, .35), "#e0dedc", "#8a3035", "a low white house whose roof is yellow on one half and dark red on the other, a veranda on brown posts hung with flowers.", seen=OLD, F=((2.4, 1.5, 1.0, 2.3), (7.0, 1.3, 1.1, 2.3)), annex=((7.0, 10.0, 0, 2.0, 2.4, "#e0dedc", "#cdb26a"),), more=lambda o: (stack(o, 6.0, 4.4, 5.3, 6.5, (.7, .6), "#5f4038"), re2(o)))

    def re3(o):
        o.body(-.6, 2.4, 2.6, 6.7, 3.2, plinth_m=.6, color="#bdbbb6")
        o.block(-.8, 2.5, 2.4, 6.9, 3.2, 3.35, "#6f8a80")
        o.rail("left", -.6, 2.6, 6.7, 0, 3.35, "#4a4a4c", .95, .15)
        for t, d in ((-.5, 2.7), (-.5, 6.6)):
            o.block(t - .04, t + .04, d - .04, d + .04, 3.35, 5.9, "#5a4a44")
        slab(o, -.9, 2.5, 2.3, 7.0, 5.9, 5.9, "#b5b78f", thick=.06)
        pane(o, "left", -.6, 3.8, 5.6, 1.2, 2.7, W, panes=3)
        o.j.blocks += thujas((1.2, 4.6, 6.0, 7.4), -1.2, 3.6)
        fence(o, -2, 12, -3.0, "#8fb0b5", "mesh", 1.3)
    house("439595256", f"{RE} 3", "Szary dom z tarasem pod daszkiem", [22.9963951, 53.8399449], (2.4, 11.1, 0, 8.2), 4.3, ("gable", "parallel", 7.5, .4), "#c5c3bf", "#8f3a36", "a house of grey pebbledash under a dark red roof, a room with a terrace under a light canopy at its left end, thujas along the wall.", plinth=("#6f8a80", .9), seen=OLD, F=((4.0, 1.4, 1.7, 3.2, 2), (8.6, 1.4, 1.7, 3.2, 2)), L=((4.8, .9, 3.5, 5.4, 2), (2.3, .5, 4.8, 5.3)), chim=((5.8, 4.0, 8.4),), more=re3)
    log, log2 = "#8a4a2a", "#95532f"
    house("439594836", f"{RE} 5", "Brązowy dom z bali z gankiem", [22.9964353, 53.8398637], (3.2, 8.5, 0, 9.3), 3.1, ("gable", "perpendicular", 5.7, .5), log, "#3f3f42", "a house of brown logs under a dark roof, a raised porch with steps on the side of the yard, a high red fence.", pat="timber", seen=OLD, F=((4.6, 1.0, 1.3, 2.5), (7.1, 1.0, 1.3, 2.5), (5.85, .8, 3.5, 4.4)), L=((2.4, .9, 1.3, 2.5), (6.8, .9, 1.3, 2.5)), annex=((0, 3.2, 3.6, 9.3, 2.9),),
          more=lambda o: ([flight(o, "left", 3.2, 4.2 - 1.0, 4.2 + .3, .7, 1.4)], fence(o, 1, 12, -4.6, "#8a2f2a", "pales", 1.6)))

    def re6(o):
        gable_boards(o, "front", 1.4, 1.5, 8.2, 5.0, 7.15, (log2, "#a05c36"), .3)
        o.body(-1.5, 12.5, -1.6, 1.4, 2.6, plinth_m=.1, color="#d5d5d0")                   # the long garage of white blocks with a deck on top
        o.block(-1.8, 12.8, -1.9, 1.5, 2.6, 2.75, "#8f9092")
        for k in range(6):
            o.box("front", -1.6, 3.0, 12.5, 0, .012, .3 + .25 * k, .315 + .25 * k, "#b5b5b0")
        for k in range(21):
            o.box("front", -1.6, 3.1 + .45 * k, 3.115 + .45 * k, 0, .012, .05, 1.55, "#b5b5b0")
        o.box("front", -1.6, -1.2, 2.5, 0, .03, .05, 2.0, "#3a2824")
        for t, w in ((.65, 3.4), (4.8, 3.0), (8.0, 2.6), (11.0, 2.6)):
            pane(o, "front", -1.6, t - w / 2, t + w / 2, 1.75 if t > 2 else 2.05, 2.45, "#3f2a26", panes=6 if t < 2 else 4)
        for k in range(3):
            o.block(-1.5, 12.6, -1.75, -1.69, 3.0 + .42 * k, 3.2 + .42 * k, "#4a2c24")
        for k in range(7):
            o.block(-1.5 + 2.35 * k, -1.35 + 2.35 * k, -1.7, -1.55, 2.75, 4.1, "#4a2c24")
        for t in (-.5, 1.6):
            o.block(t - .8, t + .8, -2.0, -1.76, 3.35, 3.6, "#3f7a5a")
            for k in range(5):
                bush(o, t - .64 + .32 * k, -1.88, .2, 3.95, ("#c23a3f", "#d9606a")[k % 2], 3.55)
        leaf(o, "front", 1.4, 6.3, .9, 2.8, 4.6, "#e0ded6")
    house("439594716", f"{RE} 6", "Dom z desek nad długim garażem", [22.9961905, 53.8396955], (1.7, 8.0, 1.4, 8.0), 5.0, ("gable", "perpendicular", 7.2, .45), log2, "#8a3a35", "orange-brown boards under a low gable, set back on top of a long garage of white blocks whose roof is a deck with a heavy plank rail and green boxes of red flowers, rows of small brown panes below.", pat="timber", gab="#a05c36", gpat="timber_upright", seen=OLD, F=((3.4, 1.3, 3.2, 4.5, 2), (5.1, 1.0, 3.2, 4.5), (7.2, 1.0, 3.2, 4.5)), annex=((8.0, 10.2, 5.4, 8.0, 4.4),), more=re6)

    # --- the inn by the pond: weathered logs, carved pale casings and two eyebrow windows in the roof
    bark, bark2, carve, tiles = "#54423a", "#604c42", "#b3b9be", "#4b3a36"
    o = today._School(h)
    EA, RI, A0, MID = 4.2, 8.6, 1.1, 7.0
    o.body(A0, 12.9, 2.0, 21.0, EA, plinth_m=1.0, color=bark, pattern="timber")
    o.body(3.4, 11.8, 0.2, 2.1, EA, plinth_m=1.0, color=bark, pattern="timber")
    o.roof("half_hip", "perpendicular", (A0, 12.9, .6, 21.0), EA, RI, .8, color=tiles, gable=bark2, pattern="timber_upright", hip_from=.5)
    o.body(0, 1.2, 6.9, 13.2, 3.9, plinth_m=1.0, color=bark, pattern="timber")               # the long bay with four windows
    slab(o, -.6, 1.6, 6.4, 13.7, 3.75, 4.75, tiles, axis="t")

    def carved(side, line, a, b, low, high, n=2):
        """A window in a broad pale casing with a shaped head and foot."""
        pane(o, side, line, a, b, low, high, "#3f302a", panes=n, transom=.66, casing=carve, wide=.17)
        m, w = (a + b) / 2, (b - a) / 2
        for k in range(5):
            s = w * (1 - k / 5)
            o.box(side, line, m - s, m + s, 0, .07, high + .15 + .045 * k, high + .2 + .045 * k, carve)
        for c in (a - .1, b + .1):
            o.box(side, line, c - .13, c + .13, 0, .08, low - .3, low - .12, carve)
            o.box(side, line, c - .13, c + .13, 0, .08, high + .1, high + .3, carve)

    for d in (7.75, 9.3, 10.85, 12.4):
        carved("left", 0, d - .52, d + .52, 1.75, 3.35)
    for d in (3.6, 5.2, 15.2, 16.9, 19.0):
        carved("left", A0, d - .48, d + .48, 1.75, 3.35)
    for d in (4.0, 6.6, 9.2, 11.8, 14.4, 17.0):
        carved("right", 12.9, d - .48, d + .48, 1.75, 3.35)
    for t in (4.8, 10.4):
        carved("front", .2, t - .5, t + .5, 1.75, 3.35)
    for t in (3.4, 7.0, 10.6):
        carved("back", 21.0, t - .5, t + .5, 1.75, 3.35)
    carved("front", .6, 6.4, 7.6, 5.2, 6.6)
    leaf(o, "front", .2, 7.6, 1.5, 1.0, 3.3, "#4a2f24", carve, 4)
    from math import cos, pi
    for dc in (4.9, 15.6):                                                                # the eyebrow windows
        for k in range(-11, 12):
            d, y = dc + .19 * k, 5.05 + 1.3 * (.5 + .5 * cos(pi * k / 11.5))
            o.block(1.75, min(MID, A0 + (y + .2 - EA) * (MID - A0) / (RI - EA)), d - .1, d + .1, y, y + .16, tiles)
            if abs(k) < 11:
                o.block(2.1, 2.6, d - .1, d + .1, 4.7, y, carve if abs(k) in (6, 7) else "#4a555b" if abs(k) < 6 else bark2)
        for k in (-3, 0, 3):
            o.block(2.04, 2.1, dc + .19 * k - .03, dc + .19 * k + .03, 5.05, 6.2, carve)
        o.block(2.04, 2.1, dc - 1.3, dc + 1.3, 5.0, 5.1, carve)
    stack(o, 5.9, 14.2, 7.5, 9.6, (.9, .9), "#9a5440")
    for d in (2.1, 6.8, 13.3, 20.9):                                                      # log ends at the corners
        for k in range(8):
            o.block(A0 - .25, A0 + .02, d - .12, d + .12, 1.05 + .38 * k, 1.3 + .38 * k, bark2)
    for k in range(40):                                                                  # the bank of boulders under the bay
        d, y = 6.0 + (k * 37 % 100) / 100 * 8.2, (k * 53 % 100) / 100 * .8
        o.block(-1.3 - .5 * (1 - y), -.8 - .5 * (1 - y), d, d + .55, y - .2, y + .25, ("#8a8078", "#776e66", "#9a9086")[k % 3])
    o.block(-1.3, A0, 5.6, 14.6, -.3, .85, "#6f675f", "#5f7a42")
    for t, d, r, y, c in ((-2.6, 14.2, 1.5, 3.8, "#a9a545"), (-3.2, 8.6, .8, 1.0, "#5f8a6a"), (-3.4, 6.2, 1.1, 1.7, "#6f9a7a"), (-3.8, 11.0, .9, 1.1, "#8a6a5a"), (-2.6, 3.4, 1.0, 1.6, "#3f5f32"), (-2.6, 1.8, 1.0, 1.6, "#3f5f32"), (-1.6, 17.6, 1.3, 2.4, "#58793c")):
        bush(o, t, d, r, y, c)
    o.j.blocks += thujas((-1.0,), 5.6, 4.0) + spruce(-1.8, 18.6, 8.6, 1.5) + spruce(-3.0, 0.4, 6.0, 1.9, "#6a7a4a", "#7a8a55")
    hide, horn = "#8f7a4c", "#5a4a36"                                                     # the life-size bison by the gate of the garden

    def lump(t, d, y, rt, rd, ry, c=hide):
        o.block(t - rt, t + rt, d - rd, d + rd, y - ry, y + ry, c)
        o.j.blocks[-1]["shape"] = "bush"
    bt, bd = -5.6, -1.8
    lump(bt + .35, bd, 1.35, .95, .5, .6)
    lump(bt - .45, bd, 1.6, .75, .55, .75, "#86713f")
    lump(bt - 1.25, bd, 1.35, .42, .36, .48, "#7a663a")
    for s in (-1, 1):
        o.block(bt - 1.3, bt - 1.2, bd + s * .42 - .06, bd + s * .42 + .06, 1.65, 2.0, horn)
        for t in (-.65, .85):
            o.block(bt + t - .12, bt + t + .12, bd + s * .28 - .11, bd + s * .28 + .11, -.1, 1.0, "#7a663a")
    add(o, 247397620, "Karczma Kaktusik, ul. 29 Listopada 2", [22.992689, 53.8417185], [[1.1, 12.9, 2.0, 21.0], [0, 1.1, 6.9, 13.2], [3.4, 11.8, .2, 2.0]], dict(wall=bark, roof=tiles, plinth="#6f675f"), "14 x 23 m, 4.2 m to the eaves and 8.6 m to the ridge.",
        "an inn of dark weathered logs on a bank of boulders: pale carved casings, a long bay of four windows, a brown tiled roof with clipped ends and two round-browed windows, a brick chimney, clipped shrubs and a life-size bison by the entrance to the garden. Seen from the yard on the north-eastern side; the ends, the side of the pond and the place of the bison are drawn after it.", "1990s to 2000s by its looks; the logs may be older.", base=0.0)
    E[-1]["_seen"] = INN

    GUGIK = next(s for e in E for s in e["sources"] if "GUGiK" in s["name"])
    for e in E:
        e["sources"] = [GUGIK, e.pop("_seen")]
        e["params"] = mellow(e["params"])
    return E
