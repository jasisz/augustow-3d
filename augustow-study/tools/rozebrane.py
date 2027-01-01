"""Houses pulled down or replaced in recent years that older Street View still shows, and the wooden chapel that burned in 1944.

Street View is looked at, never copied. A house seen there keeps the plan of its old map outline; heights come from the perspective.
"""
import math

from widok import O, KX, KY, house

LOGS, GREY = "#77604d", "#8b8073"
WAYS = {"439610476": "Rajgrodzka 63"}                              # outlines that the map still holds and these houses replace


def _metres(lon, lat):
    return ((lon - O[0]) * KX, (lat - O[1]) * KY)


def _log_house(ghost):
    """Rajgrodzka 63, opposite the chapel: standing in October 2023, rubble in August 2024."""
    w, d, eave = 9.45, 7.5, 3.0
    blocks = []

    def bar(t0, t1, a, b, low, high, color, **more):
        blocks.append(dict(rect_m=[round(v, 3) for v in (t0, t1, a, b)], from_m=round(low, 3), to_m=round(high, 3), color=color, top=color, **more))

    rows = 9
    for k in range(rows):                                          # the logs: a dark joint under each, their ends crossing at the corners
        y0, y1 = .35 + k * (eave - .35) / rows, .35 + (k + 1) * (eave - .35) / rows
        for rect in ((0, w, -.02, 0), (-.02, 0, 0, d), (w, w + .02, 0, d)):
            bar(*rect, y0, y0 + .035, "#3d2e24")
        for t, s in ((0, -1), (w, 1)):
            for a, e in ((0, -1), (d, 1)):
                if k % 2:
                    bar(*sorted((t, t + s * .17)), *sorted((a, a - e * .2)), y0 + .03, y1, "#8a6f59")
                else:
                    bar(*sorted((t, t - s * .2)), *sorted((a, a + e * .17)), y0 + .03, y1, "#8a6f59")
    for t in (1.8, 7.6):                                           # grey casings, two leaves of three panes
        for x in (t - .72, t + .6):
            bar(x, x + .12, -.07, 0, .95, 2.72, GREY)
        bar(t - .72, t + .72, -.08, 0, 2.6, 2.74, GREY)
        bar(t - .72, t + .72, -.09, 0, .93, 1.05, GREY)
        bar(t - .03, t + .03, -.16, -.09, 1.08, 2.58, "#cfc8b8")
        for y in (1.57, 2.07):
            bar(t - .55, t + .55, -.16, -.09, y, y + .04, "#cfc8b8")
    for x in (3.93, 4.95):
        bar(x, x + .12, -.07, 0, .3, 2.65, GREY)
    bar(3.93, 5.07, -.08, 0, 2.55, 2.67, GREY)
    bar(3.8, 5.2, -.75, 0, -.3, .18, "#8f8b82")
    for t, high in ((0, 5.25), (w, 5.25)):                         # the flashing at the foot of each gable
        bar(*((t - .12, t) if t == 0 else (t, t + .12)), -.05, d + .05, eave - .03, eave + .06, "#8d8d88")
    side = [dict(side=s, kind="window", at_m=a, levels=[0], sill_m=1.1, height_m=1.45, width_m=n, surround=True) for s, a, n in (("left", 2.3, .55), ("left", 5.4, .55), ("right", 2.0, 1.0), ("right", 5.8, .6))]
    attic = [dict(side=s, kind="window", at_m=d / 2, levels=[0], sill_m=3.75, height_m=1.0, width_m=.5, wall_m=1.5) for s in ("left", "right")]
    g = house(ghost, 41, "Dom z bali, ul. Rajgrodzka 63 (rozebrany około 2024)", _metres(22.9658271, 53.8469534), (.610, .792), w, d, eave, 7.0,
              "", wall=LOGS, roof="#66605a", kind="half_hip", front=(1.8, 7.6), door=4.5, sill=1.05, high=1.55, wide=1.1, gable="#93816c", chimneys=(), blocks=blocks, more=[*side, *attic],
              )
    g["entry"]["params"]["colors"]["trim"] = "#8b8073"
    p = g["entry"]["params"]
    p["blocks"] += [dict(rect_m=[3.3, 8.4, d, d + 2.55], from_m=-.3, to_m=2.2, color="#c9bca8", top="#c9bca8"),
                    dict(shape="loft", axis="d", rect_m=[3.1, 8.6, d, d + 2.8], from_m=2.15, to_m=2.95, ends_m=[[3.1, 8.6, 2.85, 2.95], [3.1, 8.6, 2.15, 2.25]], color="#66605a", top="#66605a")]
    p["blocks"].append(dict(rect_m=[3.85, 4.55, 3.4, 4.1], from_m=5.6, to_m=7.85, color="#9a5138", top="#4d3a30", pattern="brick"))
    p["blocks"].append(dict(rect_m=[3.78, 4.62, 3.33, 4.17], from_m=7.55, to_m=7.7, color="#a65a40", top="#a65a40", pattern="brick"))
    g["entry"].update(evidence="The house as Street View of October 2023 shows it from three sides (looked at, not copied); in August 2024 only rubble lay here. Heavy dark logs crossing at the corners, two casement windows in grey "
                               "casings beside a plank door, a half-hipped roof of dark diamond-laid tiles, a brick chimney, gables of upright boards. Its windows were boarded up and are drawn glazed. Plan from the old map outline; "
                               "eaves and ridge worked out from the perspective; the rear and the small annex are estimates. Age, by its looks: before 1940.",
                      sources=[dict(name="Google Street View, October 2023 (visual reference only, not redistributed)", url="https://www.google.com/maps", license="Google terms", date="2026-12-19", status="Estimated")])
    return g


SEEN = [dict(name="Google Street View, July 2012 and September 2017 (visual reference only, not redistributed)", url="https://www.google.com/maps", license="Google terms", date="2026-12-19", status="Estimated")]


def _red_house(ghost):
    """Mlynska 15: the red house with a dormer of bare logs, standing in September 2017, a concrete frame by 2024."""
    red, dark, log, white, sheet, w, d, eave, ridge = "#a04a3c", "#5a4538", "#7c634c", "#efece2", "#9c5c4c", 10.4, 8.0, 3.2, 7.0
    blocks = []

    def bar(t0, t1, a, b, low, high, color, **more):
        blocks.append(dict(rect_m=[round(v, 3) for v in (t0, t1, a, b)], from_m=low, to_m=high, color=color, top=color, **more))

    for rect in ((0, w, -.05, 0), (-.05, 0, 0, d), (w, w + .05, 0, d)):                    # upright boards below the sills, a dark rail over them
        bar(*rect, .4, 1.15, red, pattern="timber_upright")
    for rect in ((-.1, w + .1, -.1, 0), (-.1, 0, 0, d), (w, w + .1, 0, d)):
        bar(*rect, 1.15, 1.25, dark)
    for t in (-.06, w - .12):
        bar(t, t + .18, -.07, .1, 1.25, eave - .05, dark)
    for t in (2.75, 8.0):                                          # dark casings round white two-leaf windows
        bar(t - .85, t - .68, -.08, 0, 1.25, 2.95, dark)
        bar(t + .68, t + .85, -.08, 0, 1.25, 2.95, dark)
        bar(t - .85, t + .85, -.09, 0, 2.82, 2.97, dark)
        bar(t - .05, t + .05, -.15, -.09, 1.35, 2.78, white)
    for x in (4.98, 6.22):
        bar(x, x + .15, -.09, 0, .3, 2.85, dark)
    bar(4.98, 6.37, -.1, 0, 2.72, 2.87, dark)
    for k in range(8):                                             # joints of the bare logs on the dormer
        bar(3.4, 7.0, .23, .25, round(3.65 + .22 * k, 2), round(3.68 + .22 * k, 2), "#3f3026")
    for x in (3.4, 5.1, 6.85):
        bar(x, x + .15, .16, .26, 3.5, 5.3, dark)
    half = (ridge - 5.65) * (d / 2) / (ridge - eave)
    for t, inner in ((w, 0), (0, 0)):                              # the green tip of each gable
        line = [[t, d / 2 - half], [t, d / 2 + half]]
        blocks.append(dict(shape="panel", rect_m=[min(t, t + .05), max(t, t + .05), d / 2 - half, d / 2 + half], from_m=5.65, to_m=ridge, line_m=line if t else line[::1], outline_m=[[0, 5.65], [2 * half, 5.65], [half, ridge - .05]], reach_m=[-.05, .05], color="#5f8a6e", top="#5f8a6e"))
    more = [dict(side="front", kind="window", at_m=t, levels=[0], sill_m=3.95, height_m=1.15, width_m=.75, wall_m=4.5, surround=True) for t in (4.35, 6.05)]
    more += [dict(side=s, kind="window", at_m=4.0, levels=[0], sill_m=4.0, height_m=1.05, width_m=.75, wall_m=1.5, surround=True) for s in ("left", "right")]
    g = house(ghost, 43, "Czerwony dom z facjatą, ul. Młyńska 15 (rozebrany po 2017)", _metres(22.9818141, 53.8444459), (-.57, -.82), w, d, eave, ridge, "", wall=red, roof=sheet, front=(2.75, 8.0), left=(2.2,), back=(2.5, 7.8), door=5.68,
              sill=1.35, high=1.45, wide=1.3, chimneys=((5.6, 4.9),), blocks=blocks, more=more, bodies=[dict(rect_m=[3.4, 7.0, .25, 4.0], height_m=5.3, color=log, pattern="timber")],
              parts=[dict(rect_m=[3.4, 7.0, .25, 4.0], kind="gable", ridge="perpendicular", eave_m=5.3, ridge_m=6.65, overhang_m=.35, verge_m=[.35, 0.0], color=sheet, gable=log, pattern="timber")])
    g["entry"]["params"]["colors"]["trim"] = "#efece2"
    g["entry"].update(evidence="The house as Street View of July 2012 and September 2017 shows it from the front and both ends (looked at, not copied); in September 2024 an unfinished concrete frame stands here. Red boards over a whitewashed "
                               "footing, dark casings, a dark double door, a gabled dormer of bare logs with two windows, red seamed sheet, the tips of the gables in green boards. Plan from the old map outline; heights worked out from "
                               "the perspective; the rear is an estimate. Age, by its looks: before 1940.", sources=SEEN)
    return g


def _hut(ghost):
    """Kosciuszki 10: the low grey log house with its gable to the street, seen in July 2012."""
    grey, w, d, eave, ridge = "#8d8375", 7.8, 10.0, 2.75, 6.6
    blocks = []

    def bar(t0, t1, a, b, low, high, color, **more):
        blocks.append(dict(rect_m=[round(v, 3) for v in (t0, t1, a, b)], from_m=low, to_m=high, color=color, top=color, **more))

    for k in range(8):
        for rect in ((0, w, -.02, 0), (-.02, 0, 0, d), (w, w + .02, 0, d)):
            bar(*rect, round(.4 + .29 * k, 2), round(.43 + .29 * k, 2), "#5a5146")
    bar(3.9, 6.0, -.09, 0, .8, 2.45, "#7d7263", pattern="timber_upright")                  # a window behind closed shutters
    for x in (3.85, 4.93, 5.95):
        bar(x, x + .08, -.12, 0, .75, 2.5, "#6b6154")
    for y in (1.35, 1.8):
        bar(1.4, 2.7, -.16, -.09, y, y + .04, "#e9e4d6")
    bar(2.02, 2.08, -.16, -.09, .95, 2.3, "#e9e4d6")
    bar(w, w + 1.5, 3.2, 6.9, -.3, 2.2, grey, pattern="timber_upright")                    # the porch on the yard side
    blocks.append(dict(shape="loft", axis="t", rect_m=[w, w + 1.75, 3.0, 7.1], from_m=2.15, to_m=2.75, ends_m=[[3.0, 7.1, 2.65, 2.75], [3.0, 7.1, 2.15, 2.25]], color="#8a5a48", top="#8a5a48"))
    more = [dict(side="front", kind="window", at_m=w / 2, levels=[0], sill_m=3.9, height_m=.6, width_m=.4, wall_m=1.5)]
    g = house(ghost, 44, "Stara chata, ul. Kościuszki 10 (rozebrana)", _metres(22.9755341, 53.8458033), (-.537, -.843), w, d, eave, ridge, "", wall=grey, roof="#9a6a54", along="perpendicular", front=(2.05,), left=(2.5, 6.5),
              right=(1.6, 8.4), sill=.95, high=1.35, wide=1.2, chimneys=((3.9, 5.6),), blocks=blocks, more=more)
    g["entry"].update(evidence="The house as Street View of July 2012 shows its street gable (looked at, not copied); in September 2024 a new house is being built here. Grey weathered logs, a gable of upright boards with one small opening, a white "
                               "six-pane window and one closed by boards, a red-brown roof, a porch in the yard. Plan from the old map outline; heights from the perspective; the sides and the rear are estimates. Age, by its looks: before 1940.",
                      sources=SEEN[:1])
    return g


def _golden_house(ghost):
    """Koscielna 18: golden boards and a glazed porch, seen in July 2012 and May 2013; its place taken from three viewpoints."""
    gold, brown, white, sheet, w, d, eave, ridge = "#c59a58", "#6b4a36", "#efece2", "#b3b6b3", 8.5, 6.6, 3.0, 6.4
    blocks = []

    def bar(t0, t1, a, b, low, high, color, **more):
        blocks.append(dict(rect_m=[round(v, 3) for v in (t0, t1, a, b)], from_m=low, to_m=high, color=color, top=color, **more))

    for t in (-.06, w - .14):
        bar(t, t + .2, -.07, .12, .35, eave - .05, brown)
    for t in (1.25, 7.1):                                          # brown casings, white sashes
        for x in (t - .66, t + .52):
            bar(x, x + .14, -.08, 0, .9, 2.45, brown)
        bar(t - .66, t + .66, -.09, 0, 2.36, 2.5, brown)
        bar(t - .66, t + .66, -.1, 0, .86, .97, brown)
        bar(t - .04, t + .04, -.16, -.09, 1.0, 2.35, white)
    a, b, out = 2.6, 5.8, -1.35
    blocks.append(dict(shape="loft", axis="d", rect_m=[a - .2, b + .2, out - .25, .1], from_m=2.4, to_m=3.05, ends_m=[[a - .2, b + .2, 2.4, 2.48], [a - .2, b + .2, 2.97, 3.05]], color=sheet, top=sheet))
    more = [dict(side="front", kind="window", at_m=t, levels=[0], sill_m=.85, height_m=1.4, width_m=.72, surround=True) for t in (3.1, 5.3)]
    more += [dict(side="front", kind="door", at_m=4.2, width_m=1.15, height_m=2.05, sill_m=.25, steps=1)]
    for t in (3.1, 5.3):
        bar(t - .02, t + .02, out - .16, out - .09, .85, 2.25, white)
        for y in (1.3, 1.78):
            bar(t - .36, t + .36, out - .16, out - .09, y, y + .04, white)
    bar(3.72, 4.68, out - .12, out - .05, 1.15, 2.15, "#59646b")                           # the glazed leaves of the door
    for x in (3.68, 4.17, 4.66):
        bar(x, x + .06, out - .17, out - .1, .3, 2.25, white)
    for y in (1.12, 1.64, 2.14):
        bar(3.7, 4.7, out - .17, out - .1, y, y + .05, white)
    more += [dict(side=s, kind="window", at_m=d / 2, levels=[0], sill_m=3.9, height_m=.9, width_m=.65, wall_m=1.5, surround=True) for s in ("left", "right")]
    corner = (_metres(22.978527, 53.841454)[0] - 6.8, _metres(22.978527, 53.841454)[1] + 3.6)
    g = house(ghost, 45, "Złocisty dom z oszklonym gankiem, ul. Kościelna 18 (rozebrany)", corner, (.841, -.541), w, d, eave, ridge, "", wall=gold, roof=sheet, front=(1.25, 7.1), left=(2.2,), back=(2.2, 6.2), door=None, sill=1.0, high=1.35, wide=1.0,
              chimneys=((4.3, 3.3),), blocks=blocks, more=more, bodies=[dict(rect_m=[a, b, out, 0], height_m=2.45, plinth_m=.2, color=gold, pattern="timber_upright")])
    g["entry"]["params"]["outline_m"] = [[0, w, 0, d], [a, b, out, 0]]
    g["entry"]["params"]["colors"]["trim"] = "#efece2"
    g["entry"].update(evidence="The house as Street View of July 2012 shows it from the front and both ends (looked at, not copied); a new white building stands here now. Golden boards with brown corner strips and casings, white windows, a glazed "
                               "porch under its own sheet roof, old grey seamed sheet, a chimney on the ridge. No old outline survives on the map: place, width and heights were worked out from three viewpoints, give or take a metre; the rear is an estimate. "
                               "Age, by its looks: before 1940.", sources=SEEN[:1])
    return g


def _carved_house(ghost):
    """Koscielna 16: a small house with a glazed porch, a balcony on it and a gabled attic; whole in 2013, a green ruin today."""
    gold, rust, maroon, pale, log, w, d, eave, ridge = "#c2954f", "#8f5646", "#8a4148", "#d6dcde", "#8a6c48", 8.3, 8.4, 3.15, 7.4
    a, b, out = 2.6, 5.7, -1.55
    blocks = []

    def bar(t0, t1, e, f, low, high, color, **more):
        blocks.append(dict(rect_m=[round(v, 3) for v in (t0, t1, e, f)], from_m=round(low, 3), to_m=round(high, 3), color=color, top=color, **more))

    for t in (1.3, 7.0):                                           # pale blue casings with a little cornice, six panes
        for x in (t - .72, t + .56):
            bar(x, x + .16, -.09, 0, .95, 2.75, pale)
        bar(t - .78, t + .78, -.13, 0, 2.68, 2.84, pale)
        bar(t - .74, t + .74, -.13, 0, .9, 1.02, pale)
        bar(t - .03, t + .03, -.17, -.09, 1.05, 2.6, pale)
        bar(t - .55, t + .55, -.17, -.09, 2.05, 2.12, pale)
        bar(t - .55, t + .55, -.17, -.09, 1.55, 1.59, pale)
    # the porch: maroon posts, grey panels below, tall windows of narrow panes, a double door
    for x in (a, 3.5, 4.68, b - .12):
        bar(x, x + .12, out - .06, out + .06, .2, 2.95, maroon)
    for x0, x1 in ((a + .12, 3.5), (4.8, b - .12)):
        bar(x0, x1, out - .03, out, .25, .85, "#b9bdb8")
        bar(x0, x1, out - .03, out, .92, 2.6, "#59646b")
        for k in range(1, 4):
            x = x0 + (x1 - x0) * k / 4
            bar(x - .015, x + .015, out - .07, out - .03, .92, 2.6, pale)
        for y in (.86, 1.45, 2.05, 2.6):
            bar(x0, x1, out - .07, out - .03, y, y + .05, pale)
    for x0, x1 in ((3.62, 4.13), (4.17, 4.68)):
        bar(x0, x1, out - .04, out, .25, 2.4, maroon)
        bar(x0 + .12, x1 - .12, out - .07, out - .03, 1.15, 2.2, "#59646b")
    bar(3.4, 4.9, out - .75, out, -.3, .18, "#98948b")
    for t in (a, b):                                               # its sides
        e0, e1 = (t - .03, t) if t == a else (t, t + .03)
        bar(e0, e1, out + .15, -.15, .92, 2.6, "#59646b")
        for k in range(5):
            y = out + .15 + (-.3 - out) * k / 4
            bar(*((t - .07, t - .03) if t == a else (t + .03, t + .07)), y - .02, y + .02, .9, 2.6, pale)
    bar(a - .12, b + .12, out - .15, .1, 2.95, 3.2, "#6e563f")
    for rect in ((a - .05, b + .05, out - .08, out - .02), (a - .05, a + .01, out, 0), (b - .01, b + .05, out, 0)):      # the balcony rail of upright slats
        bar(*rect, 4.05, 4.13, "#6e563f")
        bar(*rect, 3.3, 3.36, "#6e563f")
    for k in range(17):
        x = a + (b - a) * k / 16
        bar(x - .035, x + .035, out - .07, out - .03, 3.3, 4.05, "#7d6448")
    for k in range(1, 8):
        y = out * k / 8
        for t in (a - .02, b + .02):
            bar(t - .02, t + .02, y - .035, y + .035, 3.3, 4.05, "#7d6448")
    for line, up in (([2.05, 4.12], 1), ([4.12, 6.19], 0)):        # bright boards along the gable
        y0, y1 = (5.45, 7.25) if up else (7.25, 5.45)
        blocks.append(dict(shape="panel", rect_m=[*line, -.42, -.36], from_m=5.2, to_m=7.3, line_m=[[line[0], -.36], [line[1], -.36]], outline_m=[[0, y0 - .22], [2.07, y1 - .22], [2.07, y1], [0, y0]], reach_m=[-.04, .04], color="#d9dcd8", top="#d9dcd8"))
    more = [dict(side="front", kind="window", at_m=t, levels=[0], sill_m=4.35, height_m=1.1, width_m=.5, wall_m=5, surround=True) for t in (3.05, 5.2)]
    more += [dict(side="front", kind="door", at_m=4.12, width_m=.75, height_m=1.95, sill_m=3.35, wall_m=5, steps=0)]
    more += [dict(side=s, kind="window", at_m=d / 2, levels=[0], sill_m=4.3, height_m=1.1, width_m=.8, wall_m=1.5, surround=True) for s in ("left", "right")]
    base = _metres(22.978527, 53.841454)
    g = house(ghost, 46, "Dom z facjatą i oszklonym gankiem, ul. Kościelna 16 (dziś ruina)", (base[0] + 1.4, base[1] + 20.0), (.84, -.54), w, d, eave, ridge, "", wall=gold, roof=rust, kind="half_hip", front=(1.3, 7.0), left=(2.4, 6.0), right=(2.4, 6.0),
              back=(2.2, 6.0), door=None, sill=1.05, high=1.55, wide=1.1, chimneys=((4.1, 5.0),), blocks=blocks, more=more,
              bodies=[dict(rect_m=[2.4, 5.85, .05, 4.2], height_m=5.5, color=log, pattern="timber"), dict(rect_m=[a, b, out, 0], height_m=2.95, plinth_m=.2, color=maroon)],
              parts=[dict(rect_m=[2.4, 5.85, .05, 4.2], kind="gable", ridge="perpendicular", eave_m=5.5, ridge_m=7.15, overhang_m=.35, verge_m=[.4, 0.0], color=rust, gable=log, pattern="timber_upright")])
    g["entry"]["params"]["outline_m"] = [[0, w, 0, d], [a, b, out, 0]]
    g["entry"]["params"]["colors"]["trim"] = "#d6dcde"
    g["entry"]["params"]["roofs"][0]["hip_from"] = .76
    g["entry"].update(evidence="The house as Street View of July 2012 and May 2013 shows it (looked at, not copied); since then its roof and walls have fallen and climbers cover the rest. Golden boards, a half-hipped roof of rusted sheet, a glazed porch in "
                               "maroon with narrow panes, a balcony with upright slats on the porch, a gabled attic with bright boards along its edge, pale casings. The climbers that hid the attic and the balcony are left out, so the middle of both "
                               "is an estimate, as are the sides and the rear. Plan from the map outline; heights worked out from the perspective. Age, by its looks: before 1940.",
                      sources=[dict(SEEN[0], name="Google Street View, July 2012 and May 2013 (visual reference only, not redistributed)")])
    return g


def _chapel(ghost):
    """The wooden chapel of the Kneeling Jesus. Nothing seen so far shows it, so it stands white like everything unsure."""
    pale, tin, w, d, eave, ridge = "#e9e6de", "#d6d2c8", 5.6, 8.0, 3.3, 6.4
    front = (-.961, .276)
    u, centre = (-front[1], front[0]), _metres(22.966618, 53.846938)
    corner = tuple(centre[i] - u[i] * w / 2 + front[i] * d / 2 for i in (0, 1))
    blocks = [dict(rect_m=[x, x + .16, -1.5, -1.34], from_m=0, to_m=2.6, color=pale, top=pale) for x in (1.35, 4.09)]
    blocks += [dict(shape="gable", rect_m=[1.1, 4.5, -1.65, .1], from_m=2.6, to_m=3.9, color=pale, top=tin), dict(rect_m=[1.2, 4.4, -1.6, 0], from_m=-.3, to_m=.15, color=tin, top=tin)]
    blocks += [dict(rect_m=[2.2, 3.4, 1.3, 2.5], from_m=5.2, to_m=7.5, color=pale, top=pale, pattern="timber_upright"), dict(shape="cone", rect_m=[2.0, 3.6, 1.1, 2.7], from_m=7.5, to_m=9.0, color=tin, top=tin),
               dict(rect_m=[2.77, 2.83, 1.87, 1.93], from_m=8.9, to_m=10.0, color="#b9b4a8", top="#b9b4a8"), dict(rect_m=[2.55, 3.05, 1.87, 1.93], from_m=9.5, to_m=9.56, color="#b9b4a8", top="#b9b4a8")]
    for t0, t1, a, b in ((-3.2, 2.0, -3.6, -3.54), (3.6, 8.8, -3.6, -3.54), (-3.2, -3.14, -3.6, 10.5), (8.74, 8.8, -3.6, 10.5), (-3.2, 8.8, 10.44, 10.5)):     # the fence that the accounts mention
        blocks.append(dict(rect_m=[t0, t1, a, b], from_m=0, to_m=1.1, color=pale, top=tin, pattern="timber_upright"))
    g = house(ghost, 42, "Dawna drewniana kaplica Klęczącego Pana Jezusa", corner, front, w, d, eave, ridge, "", wall=pale, roof=tin, along="perpendicular", left=(2.4, 5.4), right=(2.4, 5.4), door=2.8,
              sill=1.2, high=1.3, wide=.8, pattern="timber", blocks=blocks)
    g["entry"].update(evidence="A wooden chapel stood on this spot from about the 1830s in place of a small booth; it was repaired in 1872, fenced, planted round with poplars, and burned in 1944 (today's brick one is of 1950-1954). "
                               "No picture or measurement of it has been found: the form is that of a plain wooden chapel of the region and it is left white.",
                      sources=[dict(name="Wikipedia, Kaplica Klęczącego Pana Jezusa w Augustowie (after J. Szlaszyński, A. Makowski, Augustów. Monografia historyczna, 2007)",
                                    url="https://pl.wikipedia.org/wiki/Kaplica_Kl%C4%99cz%C4%85cego_Pana_Jezusa_w_Augustowie", license="CC BY-SA 4.0", date="2026-12-19", status="Estimated")])
    return g


POPLARS = [[round(22.966618 + x / KX, 6), round(53.846938 + y / KY, 6), 17.0, 3.6, "broadleaf"] for x, y in ((-9, 8), (-1, 8.5), (7, 6.5), (9, -6), (1, -9), (-7, -7))]


def houses(ghost):
    return [_log_house(ghost), _chapel(ghost), _red_house(ghost), _hut(ghost), _golden_house(ghost), _carved_house(ghost)]


def turek(today):
    """Dom Turka before the war: the walls that the conservators laid bare, without the museum's zinc, fins, pavilion and memorial."""
    p = dict(today)
    p["blocks"] = [b for b in p["blocks"] if b["color"] == "#99503d" or (b.get("shape") == "panel" and b["rect_m"][1] > -2)]      # the plates of the memorial stand further out
    facades = {k: dict(v) for k, v in p["facades"].items()}
    left = facades["left"]
    left["bays_m"] = [2.6, 5.2, *left["bays_m"]]
    p["facades"] = facades
    p["colors"] = dict(p["colors"], roof="#8d9391", rail="#2f2d2b", door="#5a4030")
    brick, pale, w, d = "#97604c", "#cbb79a", 15.2, 12.4                           # the blind gable towards the basilica: bare brick, a ledge and pale courses along the verge
    def gable(outline, color, reach):  # noqa: E306
        xs, ys = [q[0] for q in outline], [q[1] for q in outline]
        p["blocks"].append(dict(shape="panel", rect_m=[w, w + reach, min(xs), max(xs)], line_m=[[w, 0], [w, d]], outline_m=[list(q) for q in outline], reach_m=[0, reach], from_m=min(ys), to_m=max(ys), color=color, top=color))
    gable([(0, .9), (d, .9), (d, 9.25), (d / 2, 12.3), (0, 9.25)], brick, .05)
    p["blocks"][-1]["pattern"] = "brick"
    # The other gable, over the low neighbour: dark bare brick with pale steps along the verge, a round window above two square ones (a card of 1915).
    p["colors"].update(side=brick, gable=brick)
    left.update(color=brick, openings=[])
    for side in (1, -1):
        for k in range(9):
            m, y = d / 2 + side * (.76 + .58 * k), 11.78 - .315 * k
            for a, b, low in ((m - .29, m + .29, y - .1), (m + side * .29 - .05, m + side * .29 + .05, y - .385)):
                if all(math.hypot(max(a - t, t - b, 0), max(low - h, h - y - .03, 0)) > .45 for t, h in ((3.0, 10.1), (6.2, 11.55), (9.4, 10.1))):      # broken off at the round windows
                    p["blocks"].append(dict(rect_m=[-.06, 0, a, b], from_m=low, to_m=y + .03, color=pale, top=pale))
    for a, b in ((0, d / 2), (d, d / 2)):
        for low in (.18, .5):
            gable([(a, 9.2 - low), (b, 12.3 - low), (b, 12.12 - low), (a, 9.02 - low)], pale, .09)
    gable([(0, 8.2), (d, 8.2), (d, 8.42), (0, 8.42)], pale, .14)
    return p


TUREK = ("The house before the museum: the same walls and front as the conservators uncovered in 2023-2025 (yellow brick with red dentils, probably its look before the war; from at least 2012 to 2019 Street View shows it under brown render, "
         "without the balcony and with a door at the left end). The bare brick gable towards the basilica follows a photograph from between the wars, the dark brick gable on the other side, with its steps and the round window, a card of 1915 (jzi.org.pl); both seen and not copied. That the yard side below it was bare brick as well is a guess. The zinc-clad end of the wing, the fins, the new pavilion and the memorial wall are left out; the windows at the wing's end are estimates. ")
