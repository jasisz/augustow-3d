"""Boards looked at once more (December 2026): the pattern of the boarding on timber houses drawn earlier, and two odd timber gables.
`entries(h)` adds Tytoniowa 2 and Rajgrodzka 21a; `apply(E)` goes over the finished list: skirts of upright boards, gables that had been left smooth, herringbone gables."""
from baraki_most import tools
from market import dates as _dates

URL, LIC = "https://www.google.com/maps", "(c) Google; consulted as reference"
SEEN = {"name": "Google Street View, ulica Tytoniowa, ulica Kwaśna and ulica Rajgrodzka, September 2024 (looked at in a browser; visual reference only, not copied)", "url": URL, "license": LIC, "date": "2024-09", "status": "Observed"}
DATES = {"245272652": (1950, 1985, "long house with timber gables on an arcade"), "439610465": (1975, 2000, "house with carved horse heads on its gable")}


def dates():
    return _dates(DATES)


def entries(h):
    import today
    from market import mellow
    k = tools(h, "Augustów")
    pane, stack, leaf, add, sheet, bush, fence, upright, gable_boards, slab = k.pane, k.stack, k.leaf, k.add, k.sheet, k.bush, k.fence, k.upright, k.gable_boards, k.slab
    W = "#f1efe8"

    # --- Tytoniowa 2: weathered upright boards in two tiers with rounded ends, over an open arcade of braced posts
    old = ("#8a7264", "#957d6e", "#7d675a", "#9c8676")
    beam, cream, green, tiles = "#8a7467", "#d3c3a0", "#8fa87c", "#7a736b"
    L, R, RIDGE, EAVE, MID = .7, 8.9, 8.2, 3.55, 4.8
    o = today._School(h)
    o.body(L, R, 3.0, 12.4, EAVE, plinth_m=.35, color=cream)
    o.body(L, R, 12.4, 22.0, EAVE, plinth_m=.35, color=green)
    o.roof("gable", "perpendicular", (L, R, .35, 22.0), EAVE, RIDGE, .75, color=tiles, gable=old[0], pattern="timber_upright")
    gable_boards(o, "front", .35, L - .55, R + .55, 3.3, RIDGE + .02, old, .2, .05)
    for low, d, step in ((3.3, .30, .2), (5.95, .24, .2)):                                 # the rounded ends of both tiers hang below their line
        half = (MID - L + .55) * (RIDGE - low) / (RIDGE - 3.3) - .1
        n = round(2 * half / step)
        for i in range(n):
            t = MID - half + 2 * half * i / n
            o.block(t + .01, t + step * .95, d - .04, d, low - .16, low + .12, old[i % 4])
            o.block(t + .05, t + step * .75, d - .04, d, low - .23, low - .16, old[i % 4])
    gable_boards(o, "front", .3, MID - 2.35, MID + 2.35, 5.95, RIDGE - .1, old[::-1], .2, .05)
    for t in (3.95, 5.95):
        pane(o, "front", .3, t - .48, t + .48, 4.6, 5.85, "#d9dbe0", panes=1, out=.1, glass="#56606c", wide=.12)
    for s in (-1, 1):                                                                    # toothed verge boards
        far, foot, peak = MID + s * 4.85, 2.98, RIDGE + .06
        ends = [(far, foot), (MID, peak)] if s < 0 else [(MID, peak), (far, foot)]
        sheet(o, "front", -.4, ends[0][0], ends[1][0], (ends[0][1] - .12, ends[0][1] + .16), (ends[1][1] - .12, ends[1][1] + .16), old[3], .05)
        sheet(o, "front", .4, ends[0][0], ends[1][0], (ends[0][1] + .04, ends[0][1] + .17), (ends[1][1] + .04, ends[1][1] + .17), tiles, .8)
        for i in range(22):
            f = (i + .5) / 22
            t, y = far + (MID - far) * f, foot + (peak - foot) * f
            o.block(t - .075, t + .075, -.45, -.41, y - .26, y - .02, old[3])
    posts = (L - .25, 2.75, 4.8, 6.85, R + .25)
    o.block(L - .5, R + .5, .28, .52, 3.05, 3.32, beam)
    for t in posts:
        o.block(t - .13, t + .13, .27, .53, -.2, 3.1, beam)
        o.block(t - .2, t + .2, .2, .6, 1.95, 2.1, beam)
        for s in (-1, 1):
            if L - .4 < t + s * .7 < R + .4:
                a, b = sorted((t + s * .1, t + s * .8))
                ya, yb = ((2.25, 2.5), (2.85, 3.1)) if s > 0 else ((2.85, 3.1), (2.25, 2.5))
                sheet(o, "front", .5, a, b, ya, yb, beam, .2)
    for t in (L - .25, R + .25):                                                          # the arcade runs round the corners
        o.block(t - .1, t + .1, .4, 3.0, 3.05, 3.3, beam)
    for i in range(40):
        t = L + .05 + i * .2
        o.block(t, t + .11, .36, .42, .05, .95, old[i % 4])
    o.block(L - .2, R + .2, .33, .45, .85, .95, beam)
    for y in (1.0, 1.7, 2.4):                                                             # pale blocks of the back wall
        for i in range(6):
            o.box("front", 3.0, 1.3 + i * 1.2 + .3 * (y == 1.7), 2.4 + i * 1.2 + .3 * (y == 1.7), 0, .03, y, y + .62, ("#cfc9ba", "#c2bbab")[(i + int(y)) % 2])
    leaf(o, "front", 3.0, 4.6, .95, .1, 2.3, "#4d3a33")
    for side, line, s in (("left", L, -1), ("right", R, 1)):
        for d in (6.6, 8.9, 14.6, 17.4, 20.0):
            pane(o, side, line, d - .6, d + .6, 1.1, 2.4, W, panes=2)
        for d in (4.1, 4.9):
            o.box(side, line, d - .17, d + .17, 0, .04, 1.6, 2.9, "#7a6250")
        leaf(o, side, line, 11.0, .95, .1, 2.2, "#5a4034")
        for d in (3.6, 7.6, 11.6, 15.6, 19.4):                                            # five small dormers on each slope, their roofs lying back on the ridge side
            face = L + 1.35 if s < 0 else R - 1.35
            t0, t1 = sorted((face, MID + s * .9))
            o.block(t0, t1, d - .72, d + .72, 4.6, 6.15, old[1])
            o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[d - .72, d + .72, 4.6, y] for y in ((6.12, 7.0) if s < 0 else (7.0, 6.12))], caps=[True, True], top=tiles, pattern="timber_upright")
            a, b = sorted((face + s * .3, MID + s * .8))
            o.block(a, b, d - .95, d + .95, 6.05, 7.2, tiles)
            o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[d - .95, d + .95, y, y + .12] for y in ((6.02, 7.12) if s < 0 else (7.12, 6.02))], caps=[True, True])
            pane(o, side, face, d - .4, d + .4, 5.05, 5.95, W, panes=1, out=.05)
    pane(o, "back", 22.0, 3.6, 4.7, 1.2, 2.5, W, panes=2)
    pane(o, "back", 22.0, 5.2, 6.2, 4.7, 5.9, W, panes=2)
    stack(o, 5.3, 8.2, 7.4, 9.5, (.75, .75), "#7d7468")
    stack(o, 4.5, 15.6, 7.4, 9.2, (.7, .7), "#4f4844")
    o.block(5.2, 5.28, 1.0, 1.08, 8.0, 10.2, "#8d9092")
    for i in range(24):                                                                  # the concrete fence on the road
        t = 1.8 + i * .9
        o.block(t, t + .82, -5.3, -5.2, .5, .95, "#8d8880")
        o.block(t, t + .9, -5.32, -5.18, -.3, .5, "#9a958c")
        if i % 2 == 0:
            o.block(t - .08, t + .08, -5.36, -5.14, -.3, 1.15, "#8d8880")
    for i in range(9):
        o.block(-.4 + i * .22, -.27 + i * .22, -5.26, -5.2, 0, 1.2, "#5f4a40")
    for t in (-.7, -2.9):
        o.block(t - .2, t + .2, -5.5, -5.1, -.3, 1.4, "#8a7468")
    add(o, 245272652, "Dom z drewnianym szczytem na podcieniu, ul. Tytoniowa 2", [23.003828, 53.8559013], [[L, R, 3.0, 22.0]], dict(wall=cream, roof=tiles, plinth="#8f8a80"), "9.7 x 22.3 m, 3.6 m to the eaves and 8.2 m to the ridge.",
        "a long house whose whole gable of weathered upright boards stands out over an open arcade: two tiers of boards with rounded ends, toothed verges, five posts with carved braces and a picket rail between them. Cream in front and green behind, a roof of grey corrugated sheets with five small boarded dormers on each side. The back was not seen.", "1950s to 1980s by its walls, see the date.", base=0.0)
    k.E[-1]["_seen"] = SEEN

    # --- Rajgrodzka 21a: dark red behind its spruces, a green porch gable, and crossed horse heads on the end towards Kwaśna
    red, rose, verge, slate, sea = "#7d3238", "#c49a92", "#3f3433", "#4f4644", "#3f8a78"
    o = today._School(h)
    o.body(0, 11.4, .7, 9.9, 4.35, plinth_m=.6, color=red)
    o.roof("gable", "parallel", (0, 11.4, .7, 9.9), 4.35, 9.2, .65, color=slate, gable=rose)
    o.box("left", 0, .7, 9.9, 0, .03, .6, 4.45, rose)
    o.box("right", 11.4, .7, 9.9, 0, .03, .6, 4.45, rose)
    o.body(4.2, 8.6, 6.9, 10.1, 6.9, plinth_m=.6, color=red)                               # the raised part on the garden side
    o.block(4.0, 8.8, 6.2, 10.4, 6.9, 7.08, slate)
    for t in (5.4, 7.4):
        pane(o, "back", 10.1, t - .6, t + .6, 4.9, 6.3, "#5a4038", panes=2)
        pane(o, "back", 10.1, t - .6, t + .6, 1.5, 3.0, "#5a4038", panes=2)
    for side, line in (("left", 0), ("right", 11.4)):
        pane(o, side, line, 5.0, 6.15, 5.2, 6.5, "#4a342e", panes=3, transom=.5)
        pane(o, side, line, 5.9, 6.2, 7.3, 7.8, "#4a342e", panes=1)
        for d in (2.7, 7.6):
            pane(o, side, line, d - .6, d + .6, 1.6, 2.95, "#4a342e", panes=2)
        s = -1 if side == "left" else 1
        for m in (-1, 1):                                                                # carved verge boards
            far, foot, peak = 5.3 + m * 5.25, 3.78, 9.24
            ends = [(far, foot), (5.3, peak)] if m < 0 else [(5.3, peak), (far, foot)]
            sheet(o, side, line, ends[0][0], ends[1][0], (ends[0][1] - .1, ends[0][1] + .2), (ends[1][1] - .1, ends[1][1] + .2), verge, .70, .65)
            for i in range(26):
                f = (i + .5) / 26
                d, y = far + (5.3 - far) * f, foot + (peak - foot) * f
                o.box(side, line, d - .06, d + .06, .66, .70, y - .24, y - .02, verge)
        neck = ((-.35, 8.75), (-.05, 9.1), (.22, 9.45), (.46, 9.74), (.72, 9.86), (.98, 9.76), (1.14, 9.52))     # two horse heads, crossed
        wide = (.1, .11, .13, .15, .15, .11, .07)
        for m in (-1, 1):
            for (p, w0), (q, w1) in zip(zip(neck, wide), list(zip(neck, wide))[1:]):
                a, b = 5.3 + m * p[0], 5.3 + m * q[0]
                ya, yb = (p[1] - w0 - .03, p[1] + w0), (q[1] - w1 - .03, q[1] + w1)
                if b < a:
                    a, b, ya, yb = b, a, yb, ya
                sheet(o, side, line, a, b, ya, yb, verge, .70 + .05 * (m > 0), .64)
            o.box(side, line, *sorted((5.3 + m * .62, 5.3 + m * .74)), .64, .72, 9.95, 10.12, verge)          # an ear
    o.roof("gable", "perpendicular", (4.4, 6.9, -.6, 3.4), 3.5, 4.75, .25, color=sea, gable=sea, pattern="timber_upright")
    for t in (4.5, 6.8):
        o.block(t - .07, t + .07, -.6, -.46, 0, 3.5, "#5a3a34")
    leaf(o, "front", .7, 5.65, 1.0, .6, 2.8, "#4a2c26", "#5a3a34", 3)
    for i in range(9):
        o.j.blocks.append(dict(rect_m=[4.6 + .24 * i, 4.82 + .24 * i, -.72, -.5], from_m=2.0, to_m=2.3, color=("#d9605a", "#e08a4a", "#c9484f")[i % 3], shape="bush"))
    for t in (2.3, 9.0):
        pane(o, "front", .7, t - .75, t + .75, 1.45, 2.95, "#8a5a3a", panes=2)
        upright(o, "front", .7, t + .85, t + 1.75, 1.4, 3.0, (sea, "#4a9684"), .18, .05)
        upright(o, "front", .7, t - 1.75, t - .85, 1.4, 3.0, (sea, "#4a9684"), .18, .05)
    for a, b in ((2.0, 2.9), (8.2, 9.1)):                                                  # roof lights
        o.block(a, b, 2.6, 3.5, 6.2, 7.2, "#d9dbe0")
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[a, b, 6.44, 6.5], [a, b, 7.38, 7.44]], caps=[True, True])
        o.block(a + .1, b - .1, 2.7, 3.4, 6.2, 7.2, "#6f7f8a")
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[a + .1, b - .1, 6.5, 6.63], [a + .1, b - .1, 7.23, 7.36]], caps=[True, True])
    stack(o, 2.7, 5.9, 8.5, 10.1, (.75, .6), "#a5694a")
    for t, d in ((0.6, -8.6), (3.9, -9.6), (9.6, -8.2)):
        from plain import spruce
        o.j.blocks += spruce(t, d, 14.5, 2.3)
    for t, d, r, y in ((-1.4, -5, 1.4, 3.2), (6.8, -11, .9, 1.5), (8.4, -11.4, .9, 1.6), (12, -9, 1.6, 3.8), (2.2, -11.2, .9, 1.4)):
        bush(o, t, d, r, y)
    for t in (-.6, 3.6, 7.8, 11.6):
        o.block(t - .3, t + .3, -13.3, -12.7, -.3, 1.45, "#8f8378", "#8a3f3f")
        o.block(t - .38, t + .38, -13.38, -12.62, 1.45, 1.6, "#8a3f3f")
    fence(o, -.3, 11.3, -13.0, "#a03c3a", "pales", 1.15, wall="#b5aa98")
    add(o, 439610465, "Dom z końskimi łbami na szczycie, ul. Rajgrodzka 21a", [22.9719875, 53.8444656], [[0, 11.4, .7, 9.9]], dict(wall=red, roof=slate, plinth="#8f8378"), "11.4 x 9.9 m, 4.4 m to the eaves and 9.2 m to the ridge.",
        "a dark red house behind tall spruces: a sea-green gable on posts over the door, sea-green shutters, rose plaster on the ends with a four-paned window, carved verge boards and on the peak two crossed horse heads (śparogi), seen from ulica Kwaśna. Told of by the people of the town; the far end is drawn like the near one, and the garden side after the height model.", "1970s to 1990s by its shape.", base=0.0)
    k.E[-1]["_seen"] = SEEN

    gugik = next(s for e in k.E for s in e["sources"] if "GUGiK" in s["name"])
    for e in k.E:
        e["sources"] = [gugik, e.pop("_seen")]
        e["params"] = mellow(e["params"])
    return k.E


def _tri(d, a, b, low, top, color, left, right, out=.04, mid=None):
    """Two halves of a gable on the front at depth d, each with boards of its own lie."""
    m = (a + b) / 2 if mid is None else mid
    halves = [([a, m], [(low, low + .01), (low, top)], left), ([m, b], [(low, top), (low, low + .01)], right)]
    return [dict(rect_m=[*t, round(d - out, 3), d], from_m=low, to_m=top, color=color, top=color, shape="loft", axis="t", ends_m=[[round(d - out, 3), d, *e] for e in ends], caps=[True, True], pattern=p) for t, ends, p in halves]


def _strip(d, a, b, low, high, color, pattern=None, out=.06):
    return dict(rect_m=[a, b, round(d - out, 3), d], from_m=low, to_m=high, color=color, top=color, **({"pattern": pattern} if pattern else {}))


GABLES = {  # looked at on 20 December 2026, boards as they lie
    "247405253": lambda: [*_tri(-1.0, -.6, 8.8, 6.0, 8.45, "#9c8872", "timber_fall", "timber_rise"), _strip(-1.0, -.7, 8.9, 5.92, 6.06, "#b5aa86", out=.08), _strip(-.5, 3.4, 4.9, 3.95, 5.9, "#a5907a", "timber", .03), _strip(-1.0, 3.4, 4.8, 6.95, 7.6, "#e9e6dd", out=.09), _strip(-1.0, 3.52, 4.68, 7.06, 7.5, "#4a555b", out=.11)],
    "247403631": lambda: [*_tri(-.45, 1.6, 8.2, 3.52, 6.95, "#a3a5a8", "timber_fall", "timber_rise", .03), _strip(-.45, 3.6, 6.2, 5.62, 5.76, "#b5b7b9", out=.07)],
    "245481820": lambda: [*_tri(0, .1, 3.5, 2.95, 4.75, "#858078", "timber_upright", "timber_upright"), *_tri(2.51, .3, 7.4, 3.05, 6.2, "#7d8278", "timber_rise", "timber_fall", .03), _strip(2.51, 2.9, 4.9, 3.05, 5.1, "#83887e", "timber", .045)],
}
SKIRTS = {"250087447": (0.0, None, .35, 1.0), "244850496": (0.0, None, .4, 1.05)}          # upright boards under the windows that had been left out
GREY = {"250105378", "440236990", "439594671"}                                            # unpainted timber: a grey skirt is wood here, not stone


def _rgb(c):
    return [int(c[i:i + 2], 16) for i in (1, 3, 5)]


def apply(E):
    done = dict(skirts=0, gables=0, seen=0)
    for e in E:
        p, way = e["params"], e["target"].rsplit("-", 1)[-1]
        blocks, wall = p.get("blocks"), (p.get("colors") or {}).get("wall")
        timber = str(p.get("walls", "")).startswith("timber") or any(str(b.get("pattern", "")).startswith("timber") for b in (p.get("bodies") or [])[:1])
        if not blocks or not timber or not wall:
            continue
        for b in blocks:
            if b.get("pattern") or not b.get("rect_m") or len(b["rect_m"]) != 4:
                continue
            t0, t1, d0, d1 = b["rect_m"]
            color = _rgb(b["color"])
            if b.get("shape") == "gable" and t1 - t0 > 2 and max(abs(x - y) for x, y in zip(color, _rgb(wall))) < 45:
                b["pattern"] = "timber"
                done["gables"] += 1
            elif "shape" not in b and min(t1 - t0, d1 - d0) <= .075 and max(t1 - t0, d1 - d0) >= .85 and .4 <= b["to_m"] - b["from_m"] <= 1.15 and .05 <= b["from_m"] <= .65 and b["to_m"] <= 1.3 \
                    and b["color"] != "#4a555b" and (max(color) - min(color) > 22 or way in GREY):
                b["pattern"] = "timber_upright"
                done["skirts"] += 1
        if way in SKIRTS:
            a, b1, low, high = SKIRTS[way]
            parts = p.get("roof", {}).get("parts") or [{}]
            width = b1 or max((q.get("rect_m") or [0, 0])[1] for q in parts) or max(b["rect_m"][1] for b in blocks if b["rect_m"][2] > -.2)
            doors = sorted((q["t_m"] - q.get("width_m", 1) / 2 - .05, q["t_m"] + q.get("width_m", 1) / 2 + .05) for q in p.get("front", {}).get("doors", []))
            at = a
            for lo, hi in [*doors, (width, width)]:
                if lo - at > .3:
                    blocks.append(_strip(0, round(at, 2), round(lo, 2), low, high, "#%02x%02x%02x" % tuple(int(v * .9) for v in _rgb(wall)), "timber_upright", .04))
                at = hi
            done["seen"] += 1
        if way in GABLES:
            blocks += GABLES[way]()
            done["seen"] += 1
    return done
