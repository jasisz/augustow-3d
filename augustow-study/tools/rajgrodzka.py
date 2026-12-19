"""Ulica Rajgrodzka beyond the first numbers, towards the lake Necko. Seen in Street View of August 2024 and on aerial pictures."""
from market import dates as _dates
from market import writers

VIEW = {"name": "Google Street View and aerial pictures, ulica Rajgrodzka, August 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
DATES = {"220232029": (1990, 1999, "a manor of the 1990s; local knowledge, told to this project"), "1223695373": (1990, 2010, "garages of the manor, the same tiles")}


class Pen:
    """Blocks in the house's own frame; a wall is named by two points, seen from outside, the left one first."""

    def __init__(self):
        self.blocks = []

    def box(self, t0, t1, d0, d1, low, high, color, top=None, **more):
        self.blocks.append(dict(rect_m=[min(t0, t1), max(t0, t1), min(d0, d1), max(d0, d1)], from_m=low, to_m=high, color=color, top=top or color, **more))

    def solid(self, shape, plan, low, high, color, top=None, **more):
        ts, ds = zip(*plan)
        self.box(min(ts), max(ts), min(ds), max(ds), low, high, color, top, shape=shape, plan_m=[[round(v, 3) for v in q] for q in plan], **more)

    def on(self, a, b, s0, s1, low, high, color, out=.03, back=0.0, **more):
        """A panel on the wall from a to b, between s0 and s1 metres along it."""
        long = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5
        u = ((b[0] - a[0]) / long, (b[1] - a[1]) / long)
        n = (u[1], -u[0])
        self.solid("prism", [(a[0] + u[0] * s + n[0] * o, a[1] + u[1] * s + n[1] * o) for s, o in ((s0, back), (s1, back), (s1, out), (s0, out))], low, high, color, **more)

    def window(self, a, b, mid, wide, low, high, leaves=2, rows=2, frame="#5a3426", glass="#4a5660", trim="#f3f1ea"):
        self.on(a, b, mid - wide / 2 - .14, mid + wide / 2 + .14, low - .14, high + .14, trim, .05)
        self.on(a, b, mid - wide / 2, mid + wide / 2, low, high, frame, .07)
        pane = wide / leaves
        for k in range(leaves):
            x = mid - wide / 2 + pane * k
            for r in range(rows):
                y0, y1 = low + (high - low) * r / rows, low + (high - low) * (r + 1) / rows
                self.on(a, b, x + .05, x + pane - .05, y0 + .05, y1 - .04, glass, .09)

    def quoins(self, t, d, st, sd, low, high, color):
        """Corner stones; st and sd point from the corner into the two walls."""
        for k in range(int((high - low) / .42)):
            long, short = (.62, .4) if k % 2 else (.4, .62)
            y = low + .42 * k
            self.box(t, t + st * long, d - sd * .05, d + sd * .02, y, y + .37, color)
            self.box(t - st * .05, t + st * .02, d, d + sd * short, y, y + .37, color)


def manor(block):
    white, tile, brick, stone, trim = "#f4f2ec", "#c2452f", "#8a4a3b", "#e3dfd5", "#ffffff"
    P = Pen()
    G = 1.25                                                                # the raised ground floor
    # ---- the porch: steps, floor, four columns, entablature and a pediment with a round window
    P.box(10.9, 21.1, 2.9, 6.5, 0, G, brick, "#b98f7c")
    for k in range(7):                                                      # rounded steps
        reach, half = 2.1 - .3 * k, 4.3 - .28 * k
        P.solid("prism", [(16 - half, 2.95), (16 - half, 2.9 - reach * .45), (16 - half * .72, 2.9 - reach * .85), (16 - half * .3, 2.9 - reach), (16 + half * .3, 2.9 - reach), (16 + half * .72, 2.9 - reach * .85), (16 + half, 2.9 - reach * .45), (16 + half, 2.95)],
                0, G * (k + 1) / 7, brick, "#a8604e")
    for t in (11.6, 13.9, 18.1, 20.4):
        P.box(t - .34, t + .34, 3.1, 3.78, G, G + .25, stone)
        P.box(t - .25, t + .25, 3.19, 3.69, G + .25, 5.35, trim, shape="column")
        P.box(t - .36, t + .36, 3.08, 3.8, 5.35, 5.6, stone)
    P.box(10.9, 21.1, 2.95, 6.5, 5.6, 6.35, white)
    P.box(10.6, 21.4, 2.65, 6.5, 6.3, 6.52, trim)
    for k in range(17):                                                     # small blocks under the cornice
        P.box(10.95 + .62 * k, 11.2 + .62 * k, 2.72, 2.96, 6.14, 6.3, trim)
    for r, color, out in ((.72, stone, 2.9), (.56, "#3f4850", 2.85)):
        ring = [(16 + r * c, 7.45 + r * s) for c, s in ((-1, 0), (-.92, .38), (-.7, .7), (-.38, .92), (0, 1), (.38, .92), (.7, .7), (.92, .38), (1, 0))]
        for (t0, y0), (t1, y1) in zip(ring, ring[1:]):
            P.box(t0, t1, out, 3.1, 14.9 - max(y0, y1), max(y0, y1), color, shape="loft", axis="t", ends_m=[[out, 3.1, 14.9 - y0, y0], [out, 3.1, 14.9 - y1, y1]], caps=[False, False])
    P.on((10.9, 6.3), (21.1, 6.3), 4.1, 6.1, G, 4.5, trim, .06)               # the door with its side panes
    P.on((10.9, 6.3), (21.1, 6.3), 4.5, 5.7, G, 3.55, "#6a3a28", .1)
    P.on((10.9, 6.3), (21.1, 6.3), 4.3, 5.9, 3.65, 4.35, "#4a5660", .1)
    for m in (1.7, 8.5):
        P.window((10.9, 6.3), (21.1, 6.3), m, 1.5, 2.1, 4.2)
    # ---- main house, street side and lake side
    for m in (1.75, 18.3):
        P.window((6.0, 6.3), (27, 6.3), m, 1.6, 2.1, 4.1)
    for m in (8.4, 11.2, 20.8, 23.6):
        P.window((27, 16.5), (6.0, 16.5), 27 - m, 1.7, 1.45, 4.2, 2, 3)
    P.window((19.1, 16.5), (12.9, 16.5), 3.1, 4.2, 1.45, 4.3, 4, 3)
    P.box(6.0, 26.6, 16.5, 19.2, 0, 1.2, brick, "#c9b8a6")                     # the raised terrace towards the lake, a balcony on columns in its middle
    arc = [(12.6, 16.4), (12.9, 19.6), (14.2, 20.9), (16, 21.3), (17.8, 20.9), (19.1, 19.6), (19.4, 16.4)]
    P.solid("prism", arc, 0, 1.2, brick, "#c9b8a6")
    P.solid("prism", arc, 4.35, 4.7, white, "#c9c4ba")
    for t, d in ((13.2, 19.4), (14.5, 20.5), (17.5, 20.5), (18.8, 19.4)):
        P.box(t - .2, t + .2, d - .2, d + .2, 1.2, 4.35, trim, shape="column")
    for a, b in zip(arc, arc[1:]):                                          # the balustrade
        long = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5
        P.on(b, a, 0, long, 5.4, 5.5, trim, -.05, -.2)
        for k in range(int(long / .3)):
            P.on(b, a, .1 + .3 * k, .22 + .3 * k, 4.7, 5.4, trim, -.07, -.18)
    P.window((19.1, 16.5), (12.9, 16.5), 3.1, 2.6, 4.75, 7.0, 3, 2)
    # ---- the wings: tall attic window and a wide window below in each front
    for t0, t1 in ((-.6, 6.0), (27.0, 33.8)):
        long, d = t1 - t0, .25 if t0 < 0 else 1.0
        P.window((t0, d), (t1, d), long / 2, 1.9, 1.9, 3.8, 3, 1)
        P.window((t0, d), (t1, d), long / 2, 1.9, 5.15, 6.55, 3, 1)
        P.window((t1, 20.3), (t0, 20.3), long / 2, 2.0, 1.5, 4.1, 2, 2)
        for t, s in ((t0, 1), (t1, -1)):
            P.quoins(t, d, s, 1, 1.25, 5.0, stone)
    for m in (2.2, 9.6):                                                    # right side, seen from the street
        P.window((33.8, 1.0), (33.8, 20.3), m, 1.2, 1.9, 3.9)
    P.window((33.8, 1.0), (33.8, 20.3), 13.1, 2.2, 1.9, 4.0, 3)
    P.quoins(33.8, 16.6, -1, -1, 1.25, 4.8, stone)
    P.box(31.6, 33.86, 17.2, 20.36, 1.25, 4.75, "#b9b5ab")                     # the open corner towards the lake, with columns
    for t, d in ((33.75, 17.5), (33.75, 20.2), (31.8, 20.2)):
        P.box(t - .24, t + .24, d - .24, d + .24, 1.25, 4.9, trim, shape="column")
    for m in (4.0, 9.5, 15.0):
        P.window((-.6, 20.3), (-.6, .25), 20.05 - m, 1.4, 1.9, 3.9)
    # ---- eaves band
    for t0, t1, d0, d1 in ((-.6, 6.0, .25, 20.3), (27.0, 33.8, 1.0, 20.3)):
        P.box(t0 - .12, t1 + .12, d0 - .12, d1 + .12, 4.75, 5.0, trim)
    P.box(5.9, 27.1, 6.18, 16.62, 5.1, 5.4, trim)

    def dormer(side, at, foot, reach, wide=1.7, low=5.35, high=6.75, peak=7.7):
        """A gabled dormer on the left, right, front or back slope; foot is its face, reach the line it runs back to."""
        half = wide / 2
        a, b = {"left": ((foot, at + half), (foot, at - half)), "right": ((foot, at - half), (foot, at + half)), "back": ((at + half, foot), (at - half, foot)), "front": ((at - half, foot), (at + half, foot))}[side]
        rect = (foot, reach, at - half, at + half) if side in ("left", "right") else (at - half, at + half, foot, reach)
        P.box(*rect, low, high, white)
        P.window(a, b, half, wide - .55, low + .25, high - .05, 2, 1)
        return dict(kind="gable", ridge="parallel" if side in ("left", "right") else "perpendicular", rect_m=[min(rect[:2]), max(rect[:2]), min(rect[2:]), max(rect[2:])], eave_m=high, ridge_m=peak, overhang_m=.22, verge_m=.25, color=tile, gable=white)

    tops = [dormer("right", d, 33.3, 30.4) for d in (5.0, 10.8, 14.4)] + [dormer("left", d, -.1, 2.7) for d in (4.0, 8.6, 13.2, 16.0)] \
        + [dormer("right", 3.9, 5.3, 2.7), dormer("left", 4.4, 27.7, 30.4)] + [dormer("back", t, 16.0, 12.5, 1.8, 5.8, 7.3, 8.3) for t in (7.0, 11.4, 20.6, 24.8)] \
        + [dormer("back", 16.0, 16.3, 11.5, 3.4, 5.4, 7.7, 9.2)]
    block("220232029", "Pałac nad Neckiem, ul. Rajgrodzka 186",
          "a white manor between the road and the lake under red tiles: a porch with four columns, rounded steps and a pediment with a round window in the middle, two wings with clipped gables, corner stones and dormers, a brick-red foot, an open columned corner and a balcony on columns towards the lake. "
          "Local knowledge, told to this project: people call it the palace. Plan and roof measured on the 0.5 m height model (ridge 9.7 m, porch 8.8 m, wings 8 m). Seen from the road, 130 to 260 m away: the front and the right side; the lake side is drawn from aerial pictures and heights.",
          anchors={"front": [22.92953, 53.86037]}, base_m=.1,
          colors=dict(wall=white, roof=tile, gable=white, trim=trim, frame="#5a3426", glass="#4a5660", plinth=brick, base=brick, sheet=tile, accent=stone),
          outline_m=[[6.0, 27.0, 6.3, 16.5], [-.6, 6.0, .25, 20.3], [27.0, 33.8, 1.0, 20.3]],
          bodies=[dict(rect_m=[6.0, 27.0, 6.3, 16.5], height_m=5.5, plinth_m=1.2, color=white), dict(rect_m=[-.6, 6.0, .25, 20.3], height_m=5.0, plinth_m=1.2, color=white), dict(rect_m=[27.0, 33.8, 1.0, 20.3], height_m=5.0, plinth_m=1.2, color=white)],
          stacks=[], paint=[],
          roofs=[dict(kind="gable", ridge="parallel", rect_m=[1.2, 32.4, 6.3, 16.0], eave_m=6.0, ridge_m=9.7, overhang_m=.6, verge_m=.25, color=tile, gable=white),
                 dict(kind="gable", ridge="perpendicular", rect_m=[10.9, 21.1, 3.0, 11.0], eave_m=6.5, ridge_m=8.85, overhang_m=.35, verge_m=.35, color=tile, gable=white),
                 *(dict(kind="half_hip", ridge="perpendicular", rect_m=[t0, t1, d0, 20.3], eave_m=5.05, ridge_m=8.0, overhang_m=.5, verge_m=.4, color=tile, gable=white) for t0, t1, d0 in ((-.6, 6.0, .25), (27.0, 33.8, 1.0))), *tops],
          chimneys=[], blocks=[*P.blocks, *(dict(rect_m=[t, t + .9, 11.4, 12.0], from_m=8.6, to_m=10.5, color="#9a5a48", top="#5f524b") for t in (12.8, 18.4))])


def garage(block):
    white, tile, door = "#efece4", "#c2452f", "#7d3f31"
    P = Pen()
    wall = ((0, 0), (19.1, 0))                                                 # the long side with the gates looks onto the yard and the fountain
    for m in (2.55, 6.05, 9.55, 13.05, 16.55):                                 # two seen between the spruces, 3.4-3.5 m apart; the rest by the same step
        P.on(*wall, m - 1.25, m + 1.25, 0, 2.45, door, .06)
        for k in range(1, 5):
            P.on(*wall, m - 1.25, m + 1.25, .49 * k - .02, .49 * k + .02, "#5f2e24", .08)
    ring = [(12.5 + 2.3 * c, -12.8 + 2.3 * s) for c, s in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))]
    P.solid("prism", ring, 0, .5, "#d9d5cb", "#6f93a3")                        # the fountain on the round lawn
    P.box(12.2, 12.8, -13.1, -12.5, .4, 1.3, "#e6e2d8", shape="column")
    P.box(11.7, 13.3, -13.6, -12.0, 1.3, 1.5, "#e6e2d8", shape="column")
    block("1223695373", "Garaże pałacu, ul. Rajgrodzka 186",
          "a low white row of five brown-red gates under a hipped red roof, with a small fountain on the drive beside it. Seen from the road and on aerial pictures.",
          anchors={"front": [22.92932, 53.86008]}, base_m=.1,
          colors=dict(wall=white, roof=tile, gable=white, trim=white, frame=white, glass="#4a5660", plinth="#8a4a3b", base="#8a4a3b", sheet=tile, accent=door),
          outline_m=[[0, 19.1, 0, 8.6]], bodies=[dict(rect_m=[0, 19.1, 0, 8.6], height_m=3.2, plinth_m=.1, color=white)], stacks=[], paint=[],
          roofs=[dict(kind="hip", ridge="parallel", rect_m=[0, 19.1, 0, 8.6], eave_m=3.2, ridge_m=6.0, overhang_m=.5, color=tile)], chimneys=[], blocks=P.blocks)


def entries(h):
    out = []
    _, block = writers(out, DATES, VIEW, "Read off Street View")
    manor(block)
    garage(block)
    return out


def dates():
    return _dates(DATES)
