"""Houses of the old streets that older Street View (2012-2020) still shows: pulled down since (numbers from 60), or standing in a newer dress.

Street View is looked at, never copied. Where the map still holds the old outline the plan comes from it, elsewhere the place was worked out
from two or three viewpoints. Heights come from the perspective (camera at 2.5 m) and are good to some 0.3 m.
"""
import copy
import json

from widok import O, KX, KY, house

GLASS, WHITE, STONE = "#59646b", "#efece2", "#8c877c"


def _seen(when):
    return [dict(name=f"Google Street View, {when} (visual reference only, not redistributed)", url="https://www.google.com/maps", license="Google terms", date="2026-12-19", status="Estimated")]


class Timber:
    """A one-storey house of boards on the rectangle t0..t1, d0..d1 of its plan; the front is at d0."""

    def __init__(self, rect, eave, ridge, wall, roof, kind="gable", along="parallel", trim=WHITE, gable=None, plinth=.45, stone=STONE, pattern="timber", hip=.7):
        self.rect, self.eave, self.ridge, self.wall, self.roof, self.trim, self.stone, self.plinth = rect, eave, ridge, wall, roof, trim, stone, plinth
        self.outline, self.blocks, self.stacks = [list(rect)], [], []
        self.bodies = [dict(rect_m=list(rect), height_m=eave, plinth_m=plinth, color=wall, **(dict(pattern=pattern) if pattern else {}))]
        top = dict(rect_m=list(rect), kind=kind, ridge=along, eave_m=eave, ridge_m=ridge, overhang_m=.4, color=roof, gable=gable or wall)
        if pattern:
            top["pattern"] = "timber_upright"
        top.update(dict(verge_m=.3) if kind == "gable" else dict(hip_from=hip) if kind == "half_hip" else {})
        self.roofs = [top]

    def bar(self, t0, t1, a, b, low, high, color, **more):
        self.blocks.append(dict(rect_m=[round(v, 3) for v in (t0, t1, a, b)], from_m=round(low, 3), to_m=round(high, 3), color=color, top=more.pop("top", color), **more))

    def on(self, side, at0, at1, low, high, color, out=.06, back=0.0, plane=None, **more):
        """A flat piece on a wall; `plane` moves it to the face of a porch."""
        t0, t1, d0, d1 = self.rect
        p = plane if plane is not None else dict(front=d0, back=d1, left=t0, right=t1)[side]
        rect = dict(front=(at0, at1, p - out, p - back), back=(at0, at1, p + back, p + out), left=(p - out, p - back, at0, at1), right=(p + back, p + out, at0, at1))[side]
        self.bar(*rect, low, high, color, **more)

    def window(self, side, at, low, high, wide, casing=WHITE, frame=WHITE, across=2, rows=(.68,), border=.13, head=False):
        self.stacks.append(dict(side=side, kind="window", at_m=at, levels=[0], sill_m=low, height_m=round(high - low, 3), width_m=wide, surround=True, **(dict(wall_m=1.5) if high > self.eave else {})))
        a, b = at - wide / 2, at + wide / 2
        for x in (a - border, b):
            self.on(side, x, x + border, low - .04, high + .06, casing, .085)
        self.on(side, a - border, b + border, high, high + border, casing, .1)
        self.on(side, a - border - .03, b + border + .03, low - .1, low, casing, .12)
        if head:
            self.on(side, a - border - .08, b + border + .08, high + border, high + border + .07, casing, .16)
        for k in range(1, across):
            x = a + wide * k / across
            self.on(side, x - .03, x + .03, low, high, frame, .17, .09)
        for r in rows:
            y = low + (high - low) * r
            self.on(side, a, b, y - .022, y + .022, frame, .17, .09)

    def skirt(self, high, color, sides=("front", "left", "right"), rail=None, end=None):
        """Upright boards below the sills and the ledge over them."""
        t0, t1, d0, d1 = self.rect
        for s in sides:
            lo, hi = (t0, end or t1) if s == "front" else (d0, d1)
            self.on(s, lo, hi, self.plinth + .02, high, color, .04, pattern="timber_upright")
            self.on(s, lo, hi, high, high + .08, rail or color, .09)

    def corners(self, color, sides=(0, 1)):
        t0, t1, d0, d1 = self.rect
        for k in sides:
            t = (t0, t1)[k]
            for d, s in ((d0, -1), (d1, 1)):
                self.bar(t - .05 if not k else t - .15, t + .15 if not k else t + .05, min(d + s * .05, d - s * .15), max(d + s * .05, d - s * .15), self.plinth, self.eave - .05, color)

    def glazed(self, side, at0, at1, low, high, plane, cols, rows, frame=WHITE, bar=.05, glass=GLASS):
        """A stretch of small panes on the face of a veranda."""
        self.on(side, at0, at1, low, high, glass, .03, 0, plane)
        for k in range(cols + 1):
            x = at0 + (at1 - at0) * k / cols
            self.on(side, max(at0, x - bar / 2), min(at1, x + bar / 2), low, high, frame, .075, .03, plane)
        for k in range(rows + 1):
            y = low + (high - low) * k / rows
            self.on(side, at0, at1, max(low, y - bar / 2), min(high, y + bar / 2), frame, .075, .03, plane)

    def porch(self, a, b, out, high, color, pattern="timber_upright", plinth=.3):
        d0 = self.rect[2]
        self.outline.append([a, b, d0 - out, d0])
        self.bodies.append(dict(rect_m=[a, b, d0 - out, d0], height_m=high, plinth_m=plinth, color=color, pattern=pattern))
        return d0 - out

    def wing(self, a, b, deep, high, ridge, color, roof):
        """A lower part in the yard under its own gable."""
        d1 = self.rect[3]
        self.outline.append([a, b, d1, d1 + deep])
        self.bodies.append(dict(rect_m=[a, b, d1, d1 + deep], height_m=high, plinth_m=.3, color=color, pattern="timber_upright"))
        self.roofs.append(dict(rect_m=[a, b, d1 - 1.0, d1 + deep], kind="gable", ridge="perpendicular", eave_m=high, ridge_m=ridge, overhang_m=.25, verge_m=[0.0, .25], color=roof, gable=color, pattern="timber_upright"))

    def lean(self, a, b, out, low, high, color, thick=.09, into=.1):
        """A flat or falling roof over a porch."""
        d0 = self.rect[2]
        self.blocks.append(dict(shape="loft", axis="d", rect_m=[a, b, d0 - out, d0 + into], from_m=low, to_m=high + thick, ends_m=[[a, b, low, low + thick], [a, b, high, high + thick]], color=color, top=color))

    def chimney(self, t, d, color="#9c5f4a", wide=.4, deep=.35, over=.9):
        self.bar(t - wide, t + wide, d - deep, d + deep, self.eave, self.ridge + over, color, top="#5f463b", pattern="brick")

    def door(self, at, wide=1.05, high=2.1, sill=.45, steps=2, side="front"):
        self.stacks.append(dict(side=side, kind="door", at_m=at, width_m=wide, height_m=high, sill_m=sill, steps=steps))

    def params(self, front_at="front", base=.1, door="#5b4636"):
        c = dict(wall=self.wall, roof=self.roof, trim=self.trim, frame=WHITE, glass="#46525a", sheet=self.roof, base=self.stone, plinth=self.stone, accent=self.trim, door=door, rail=self.wall, side=self.wall, gable=self.wall)
        return dict(front_at=front_at, base_m=base, sills_m=[1.0], outline_m=self.outline, bodies=self.bodies, roofs=self.roofs, stacks=self.stacks, blocks=self.blocks, colors=c)


def _lost(ghost, number, name, corner, facing, h, seen, when, door="#5b4636"):
    _, w, _, d = h.rect
    g = house(ghost, number, name, corner, facing, w, d, h.eave, h.ridge, "")
    g["entry"].update(params=h.params("front", g["entry"]["params"]["base_m"], door), evidence=seen + " Age, by its looks: before 1940.", sources=_seen(when))
    return g


def _koscielna36(ghost):
    gold, sheet, pale = "#c8913c", "#b24f43", "#e3dfd4"
    h = Timber((0, 7.9, 0, 7.0), 3.4, 6.5, gold, sheet, plinth=.4)
    h.skirt(1.2, "#a06a34", ("front",))
    h.on("left", 0, 7.0, .42, 3.4, pale, .05, pattern="timber")
    h.blocks.append(dict(shape="panel", rect_m=[0, .05, 0, 7.0], from_m=3.4, to_m=6.5, line_m=[[0, 7.0], [0, 0]], outline_m=[[0, 3.4], [7.0, 3.4], [3.5, 6.45]], reach_m=[-.05, .05], color=pale, top=pale))
    h.corners("#8a4a36")
    for t in (1.45, 6.35):
        h.window("front", t, 1.35, 2.75, .9, rows=(.7,))
    p = h.porch(2.3, 5.1, 1.25, 2.95, gold, "timber", .35)
    h.glazed("front", 2.75, 4.65, 1.35, 2.6, p, 3, 1, bar=.09)
    h.on("front", 2.66, 4.74, 1.25, 1.35, WHITE, .12, 0, p)
    h.on("front", 2.62, 4.78, 2.6, 2.7, WHITE, .1, 0, p)
    h.lean(2.0, 5.4, 1.6, 2.95, 3.22, "#98948b")
    h.bar(2.0, 5.4, p - .37, p - .31, 2.9, 3.0, "#a34438")
    for side, at in (("right", 2.2), ("right", 5.0), ("back", 2.2)):
        h.window(side, at, 1.35, 2.7, .9)
    h.door(5.4, .95, 2.0, .4, 2, "back")
    h.window("left", 3.5, 4.0, 4.9, .7, rows=())
    h.chimney(4.05, 3.5, "#b39a72")
    corner = (-278.0 - .53 * 3.95, -279.7 - .848 * 3.95)
    return _lost(ghost, 60, "Złocisty dom pod czerwonym dachem, ul. Kościelna 36 (rozebrany po 2019)", corner, (.848, -.53), h,
                 "The house as Street View of 2012-2019 shows it (looked at, not copied); in September 2024 a new white house stands here. Golden boards, a red sheet roof, a low bay with a wide three-part window under its own flat roof, a white window on each side, "
                 "the end towards the crossing in white boards, a yellowish chimney on the ridge. No old outline survives on the map: place and width were worked out from two viewpoints, give or take two metres; the depth, the windows of both ends and the rear are estimates.",
                 "July 2012, September 2017 and June 2019")


def _wiejska1(ghost):
    honey, pale, wine = "#b07a30", "#dfe4e4", "#6f3f38"
    h = Timber((0, 13.8, 0, 7.4), 3.4, 7.3, honey, "#8d897d", "half_hip", trim=honey, plinth=.4, hip=.74)
    h.corners(wine)
    for t in (1.9, 4.2, 9.35, 11.5):
        h.window("front", t, 1.05, 2.65, .9, pale, rows=(.6,), border=.15)
    h.on("front", 6.4, 7.75, .4, 2.75, wine, .07)
    h.door(7.07, 1.0, 2.15, .4, 2)
    h.on("front", 6.57, 7.57, .42, 2.55, "#aebcc0", .1)
    for x in (6.68, 7.12):
        for a, b in ((.55, 1.1), (1.2, 1.75), (1.85, 2.4)):
            h.on("front", x, x + .34, a, b, "#93a3a8", .12)
    for side, at in (("left", 2.2), ("left", 5.4), ("right", 1.65), ("right", 5.4), ("back", 3.0), ("back", 6.9), ("back", 10.8)):
        h.window(side, at, 1.05, 2.65, .9, pale, rows=(.6,), border=.15)
    for side in ("left", "right"):
        h.window(side, 3.7, 4.65, 5.4, .45, pale, rows=(), border=.1)
        h.on(side, .1, 7.3, 3.3, 3.42, "#8a5f28", .1)
    for t in (-.37, 14.09):                                                                 # red-brown boards along the edges of both gables
        for e0, e1, f0, f1 in ((-.35, 2.74, 3.0, 6.25), (7.75, 4.66, 3.0, 6.25)):
            h.blocks.append(dict(shape="panel", rect_m=[t, t + .08, 0, 7.4], from_m=3.0, to_m=6.3, line_m=[[t + .04, 7.4], [t + .04, 0]], outline_m=[[7.4 - e0, f0 - .12], [7.4 - e1, f1 - .12], [7.4 - e1, f1 + .02], [7.4 - e0, f0 + .04]], reach_m=[-.04, .04], color=wine, top=wine))
    h.chimney(7.1, 3.7, "#8a6a52", .6)
    return _lost(ghost, 61, "Miodowy dom z jasnymi oknami, róg Wiejskiej i Zygmuntowskiej (rozebrany po 2013)", (-949.47, 467.13), (.761, -.649), h,
                 "The house as Street View of July 2012 and May 2013 shows it from the crossing and the roundabout (looked at, not copied); a new house stands here in August 2024. Honey-brown boards with red-brown corner posts and gable edges, pale window casings, pale double door, a long half-hipped roof of "
                 "old grey sheets, a wide brick chimney, climbers (left out). Place, length and heights were worked out from three viewpoints that agree to a degree. The left half of the front stood behind climbers and its two windows are an estimate, as are one window of each end and the rear.",
                 "July 2012 and May 2013", door="#aebcc0")


def _bociania(ghost):
    black, ochre, rust, grey, worn = "#544840", "#b8863c", "#8d5a45", "#85837d", "#b3aea2"
    W, D, eave, ridge, share = 9.6, 10.2, 3.55, 8.75, .62
    h = Timber((0, W, 0, D), eave, ridge, black, grey, "half_hip", trim=black, plinth=.3, pattern="timber_upright", hip=share)
    half, mid, level, slope = D / 2, D / 2, eave + share * (ridge - eave), (ridge - eave) / (D / 2)
    narrow, inset = half * (1 - share), half * (1 - share) * .9
    h.on("front", 5.2, W, .3, 3.5, ochre, .06)                                             # the plastered, lived-in end
    h.on("right", 0, D, .3, 3.5, ochre, .06)
    h.on("back", 5.2, W, .3, 3.5, ochre, .06)
    for side, lo, hi in (("right", 2.6, 7.7), ("left", 2.6, 7.7)):                         # lapped boards in the middle of both gables
        for k in range(12):
            y = 3.7 + k * .25
            lo = max(2.6, (y + .25 - eave) / slope + .12)
            hi = D - lo if lo > 2.6 else 7.7
            h.on(side, lo, hi, y, y + .17, ("#62554b", "#5a4d44")[k % 2], .09)
            h.on(side, lo, hi, y + .17, y + .25, "#3d342e", .05)
        for x in (2.52, 7.7):
            h.on(side, x, x + .08, 3.65, 5.95, "#453a33", .11)
        h.on(side, .15, D - .15, 3.5, 3.66, "#453a33", .1)
        h.on(side, 4.55, 5.55, 4.45, 5.75, "#4c413a", .13)
        h.on(side, 4.85, 5.25, 5.0, 5.65, "#1f1c1a", .15)
    h.on("front", 3.35, 5.05, .3, 2.75, "#a8a08f", .06, pattern="timber_upright")          # worn pale doors
    for x in (3.42, 4.27):
        h.on("front", x, x + .74, .32, 2.65, "#c4c2b8", .1)
        for a, b in ((.5, 1.05), (1.2, 1.75), (1.9, 2.5)):
            h.on("front", x + .12, x + .62, a, b, "#a9a79d", .12)
    h.on("front", 3.3, 3.36, .3, 2.8, "#453a33", .13)
    for side, at, wide in (("front", 5.8, .9), ("right", 1.8, .9)):                         # boarded windows
        h.on(side, at - wide / 2 - .12, at + wide / 2 + .12, 1.1, 2.95, "#c9c6ba", .1)
        h.on(side, at - wide / 2, at + wide / 2, 1.22, 2.83, "#5a5048", .12)
        for k in range(6):
            h.on(side, at - wide / 2, at + wide / 2, 1.26 + k * .26, 1.45 + k * .26, "#73685c", .14)
    h.on("front", 2.05, 2.95, 1.25, 2.6, "#7d7468", .07)
    h.on("front", 2.15, 2.85, 1.35, 2.5, "#4a413a", .09)
    h.on("left", 7.1, 8.5, .4, 2.5, worn, .08)                                             # the pale patched gate
    for k in range(4):
        h.on("left", 7.1, 8.5, .9 + k * .42, .94 + k * .42, "#8b857a", .1)
    for t in (2.5, 7.4):
        h.window("back", t, 1.25, 2.6, .85, "#7d7468", border=.1)
    sheet = lambda **k: h.blocks.append(dict(shape="loft", color=rust, top=rust, **k))      # rusty sheets over the left half of the roof
    low = eave - .4 * slope
    for s in (-1, 1):
        edge = lambda q: mid + s * q
        a, b = edge(half + .42), edge(narrow)
        lo = dict(rect_m=[-.34, 4.1, min(a, b), max(a, b)], axis="d", from_m=low, to_m=level + .1)
        pair = [[-.34, 3.9, low + .0, low + .07], [-.34, 4.2, level + .0, level + .07]]
        sheet(**lo, ends_m=pair if s < 0 else pair[::-1])
        a, b = edge(narrow), edge(0)
        pair = [[-.34, 4.2, level, level + .07], [inset, 4.45, ridge, ridge + .07]]
        sheet(rect_m=[-.34, 4.45, min(a, b), max(a, b)], axis="d", from_m=level, to_m=ridge + .1, ends_m=pair if s < 0 else pair[::-1])
    sheet(rect_m=[-.36, inset, mid - narrow, mid + narrow], axis="t", from_m=level, to_m=ridge + .1, ends_m=[[mid - narrow - .03, mid + narrow + .03, level, level + .08], [mid - .02, mid + .02, ridge, ridge + .08]])
    for t0, t1, face, c in ((1.1, inset + .5, 1.08, rust), (W - inset - .5, W - 1.1, W - 1.08, grey)):   # the little open gablets above the half hips
        line = [[(t0 + t1) / 2, D], [(t0 + t1) / 2, 0]]
        tri = lambda g: [[mid - .62 + g, ridge - .62], [mid + .62 - g, ridge - .62], [mid, ridge + .1 - g]]
        h.blocks.append(dict(shape="panel", rect_m=[t0, t1, 0, D], from_m=ridge - .7, to_m=ridge + .1, line_m=line, outline_m=tri(0), reach_m=[-(t1 - t0) / 2, (t1 - t0) / 2], color=c, top=c))
        h.blocks.append(dict(shape="panel", rect_m=[face - .03, face + .03, 0, D], from_m=ridge - .7, to_m=ridge, line_m=[[face, D], [face, 0]], outline_m=tri(.1), reach_m=[-.04, .04], color="#26211e", top="#26211e"))
    h.chimney(4.6, mid, "#a56a48", .5, .4, .55)
    return _lost(ghost, 66, "Stara chata pod wysokim dachem, ul. Bociania (rozebrana po 2019)", (-942.67, 526.4), (.264, .965), h,
                 "The house as Street View of July 2012, May 2013 and June 2019 shows it from four sides (looked at, not copied); a new house, Bociania 5, stands here in August 2024. One end plastered in ochre for living, the other in black boards, worn pale double doors between them, "
                 "a huge half-hipped roof with a small open gablet at each end of the ridge, half under rusty sheets, half under grey corrugated ones, black lapped boards in the gables, boarded windows. Place, plan and heights were worked out from five viewpoints that agree to about a degree. "
                 "The long side to the south-west was seen only over the bushes: its windows are an estimate. An old cottage with a farm part under the same roof by its form; its use is not documented.",
                 "July 2012, May 2013 and June 2019")


def _nadrzeczna86(ghost):
    gold, sheet, grey, plank, pale = "#bd8a41", "#a5584a", "#a7aaa8", "#97938a", "#d9dad6"
    h = Timber((0, 11.6, 0, 8.0), 3.5, 7.3, gold, sheet, trim=grey, plinth=.6, stone="#c2beb2")
    h.on("front", 0, 11.6, .6, .78, "#8b7c66", .05)
    h.corners("#a37636")
    for t in (1.5, 3.3, 7.8, 9.85):
        h.window("front", t, 1.35, 2.8, .86, grey, pale, border=.12)
    h.on("front", 3.95, 7.15, .7, 3.0, gold, .035, pattern="timber")                       # the old way in, closed with boards
    for x in (3.9, 4.72, 5.9, 7.1):
        h.on("front", x, x + .07, .62, 3.0, "#5a4a3c", .07)
    h.on("front", 5.97, 7.1, .78, 3.0, plank, .05, pattern="timber")
    h.on("front", 3.9, 7.17, 3.0, 3.42, "#4b3d33", .045)
    h.window("left", 4.0, 4.2, 5.5, .95, grey, pale, border=.12)
    h.window("right", 4.0, 4.2, 5.4, .85, grey, pale, border=.12)
    for d in (1.6, 4.3):
        h.window("right", d, 1.35, 2.8, .86, grey, pale, border=.12)
    for t in (2.5, 8.9):
        h.window("back", t, 1.35, 2.8, .86, grey, pale, border=.12)
    h.door(5.6, 1.0, 2.0, .6, 3, "back")
    h.chimney(5.7, 4.0, "#9b8f7c", .42)
    return _lost(ghost, 62, "Złocisty dom przy samej ulicy, ul. Nadrzeczna 86 (rozebrany po 2017)", (-449.2, 1000.9), (-.83, -.557), h,
                 "The house as Street View of July 2012, May 2013 and September 2017 shows it from the front and both ends (looked at, not copied); in June 2019 a new house set back from the street stands here. Golden boards on a whitewashed stone footing, four windows in grey casings, "
                 "the way in between them closed with golden and grey boards, a steep roof of red seamed sheet, a large attic window in each gable, a wide chimney. The ladder on the roof is left out. Plan and heights were worked out from the perspective; the wall at the "
                 "left end shows no window; the rear is an estimate.", "July 2012, May 2013 and September 2017")


def _wojska31(ghost):
    wall, mould, board, pale = "#bdb19b", "#96735f", "#857b6d", "#d8d0bd"
    h = Timber((0, 12.3, 0, 9.9), 3.6, 7.6, wall, "#93806f", trim=wall, plinth=.35, stone="#8d6a58", pattern=None)
    h.bodies.append(dict(rect_m=[3.1, 7.7, .02, 5.5], height_m=5.25, color=wall))
    h.roofs.append(dict(rect_m=[3.1, 7.7, .02, 5.5], kind="gable", ridge="perpendicular", eave_m=5.25, ridge_m=7.15, overhang_m=.3, verge_m=[.3, 0.0], color="#5b534b", gable=wall))
    h.on("front", 0, 12.3, 2.92, 3.05, mould, .09)
    h.on("front", 0, 12.3, 3.48, 3.62, mould, .14)
    h.on("front", 3.1, 7.7, 5.02, 5.14, mould, .1)
    h.on("front", 0, 12.3, .35, .5, mould, .05)
    for t in (1.2, 3.0, 7.75, 9.6, 11.3):                                                  # tall old windows, boarded up in 2012
        h.window("front", t, .95, 2.55, .95, board, pale, rows=(.7,), border=.1)
    h.door(5.4, 1.2, 2.3, .2, 1)
    for x in (4.72, 5.98):
        h.on("front", x, x + .1, .2, 2.6, board, .1)
    for x0, x1 in ((4.84, 5.37), (5.43, 5.96)):                                            # panels of the double door
        for y0, y1 in ((.35, .85), (.95, 1.45), (1.55, 2.4)):
            h.on("front", x0 + .07, x1 - .07, y0, y1, "#a39a8a", .1)
    for t in (4.2, 6.6):
        h.stacks.append(dict(side="front", kind="window", at_m=t, levels=[0], sill_m=3.8, height_m=1.1, width_m=.75, wall_m=4.5, surround=True))
    for t in (5.22, 5.58):
        h.on("front", t - .1, t + .1, 5.75, 6.2, "#4a443d", .04, -.04)
    for side in ("left", "right"):
        for d in (3.5, 6.4):
            h.window(side, d, 4.2, 5.5, .8, board, pale, rows=(.7,), border=.1)
    for d in (2.4, 7.2):
        h.window("right", d, .95, 2.55, .95, board, pale, rows=(.7,), border=.1)
    for t in (2.2, 5.0, 9.6):
        h.window("back", t, .95, 2.55, .95, board, pale, rows=(.7,), border=.1)
    h.door(7.3, 1.0, 2.1, .2, 1, "back")
    h.chimney(8.6, 4.95, "#9a5743")
    return _lost(ghost, 63, "Stara kamieniczka z facjatą, ul. Wojska Polskiego 31 (rozebrana po 2019)", (-319.76, -204.48), (-.846, .533), h,
                 "The house as Street View of 2012-2019 shows it behind two lime trees (looked at, not copied); in September 2024 the plot is bare. Peeling pale plaster with reddish mouldings, a grey panelled double door, tall windows (boarded up by 2012, drawn glazed), an attic under its own "
                 "gable with a pair of slits, a gable end with two attic windows, a rusty sheet roof and a brick chimney. Plan from the outline that the map still holds; heights from the perspective. The limes hid the sides of the attic and the right third of the front: "
                 "these, the left end and the rear are estimates.", "July 2012, May 2013, September 2017 and June 2019", door="#8f8778")


def _nadrzeczna_corner(ghost):
    dark, worn, pale = "#5f5145", "#b0aa9d", "#d8d2c4"
    h = Timber((0, 7.3, 0, 6.7), 2.35, 6.1, dark, "#8d8a80", trim=dark, plinth=.12, pattern="timber_upright", gable="#594b40")
    h.corners("#4c4037")
    for t, w in ((2.2, 1.1), (5.2, .85)):                                                 # two windows, boarded since
        h.window("front", t, .75, 1.95, w, worn, pale, rows=(.5,), border=.12)
    h.window("right", 2.0, .8, 1.95, .95, worn, pale, rows=(.5,), border=.12)
    h.window("left", 4.4, .8, 1.95, .85, worn, pale, rows=(.5,), border=.12)
    h.door(3.6, .95, 1.95, .1, 1, "back")
    h.window("back", 1.5, .8, 1.95, .85, worn, pale, rows=(.5,), border=.12)
    h.chimney(4.6, 3.35, "#95503d", over=.7)
    return _lost(ghost, 64, "Ciemna chata na rogu Nadrzecznej i Kwaśnej (rozebrana po 2017)", (-198.8, 667.8), (.682, .731), h,
                 "The house as Street View of 2012, 2013 and 2017 shows it from three sides (looked at, not copied); in June 2019 and later the corner is a lawn. A very low house in dark upright boards under a steep roof of grey corrugated sheets, a brick chimney on the ridge, "
                 "two windows to Nadrzeczna and one in the gable, all boarded up by then (drawn glazed). No old outline survives on the map: place and plan (7.3 x 6.7 m) were worked out from three viewpoints, give or take a metre. The yard side, the door and the left gable are estimates.",
                 "July 2012, May 2013 and September 2017")


def _nowomiejska79(ghost):
    pale, grey, slate, frame = "#bab6a8", "#8d8a80", "#4d4a46", "#d9d6ca"
    h = Timber((0, 10.2, 0, 7.5), 3.6, 6.9, pale, slate, "half_hip", trim=grey, plinth=.55, stone="#8f8b80", hip=.66)
    h.skirt(1.35, "#a9a596", rail="#77736a")
    h.corners("#8f8c80")
    h.window("front", 1.35, 1.6, 2.7, .95, grey, frame, rows=(.6,), border=.14, head=True)
    h.window("front", 8.5, 1.45, 2.8, .95, grey, frame, rows=(.6,), border=.16, head=True)
    h.on("front", 2.75, 6.75, .95, 2.75, "#a19d90", .06, pattern="timber_upright")         # the veranda closed with planks
    h.on("front", 2.7, 6.8, 2.75, 2.87, "#6f6b61", .1)
    h.on("front", 5.35, 5.45, .95, 2.75, "#6f6b61", .09)
    for y in (1.3, 1.95, 2.5):
        h.on("front", 5.45, 6.7, y, y + .07, "#8c887c", .08)
    h.outline.append([2.45, 6.75, -1.45, 0])                                              # a raised terrace before it
    h.bodies.append(dict(rect_m=[2.45, 6.75, -1.45, 0], height_m=.95, color="#97938a"))
    h.bar(2.4, 6.8, -1.5, 0, .95, 1.03, "#a5a198")
    h.wing(3.6, 7.7, 3.8, 2.6, 4.3, pale, slate)
    for side in ("left", "right"):
        for d in (2.2, 5.3):
            h.window(side, d, 1.45, 2.8, .9, grey, frame, rows=(.6,), border=.14)
        h.window(side, 3.75, 4.1, 4.95, .7, grey, frame, rows=(), border=.12)
    h.chimney(5.5, 3.75, "#b5aa93", .42)
    return _lost(ghost, 65, "Dom z białych desek, ul. Nowomiejska 79 (rozebrany po 2020)", (-734.39, 809.37), (.508, .861), h,
                 "The house as Street View of 2012-2019 and a visitor's panorama of May 2020 show it (looked at, not copied); in August 2024 the plot is bare earth. White paint flaking off grey boards, upright boards below the sills, a half-hipped roof of dark shingles, "
                 "a chimney on the ridge, a raised terrace before a veranda closed with planks, windows in grey casings. Plan, terrace and rear wing from the outline that the map still holds; heights from the perspective; the rear wing's height, the ends and the rear are estimates.",
                 "July 2012 and June 2019, and a visitor's panorama of May 2020")


def _jacwieska14(ghost):
    """Grey boards that never saw paint for decades, a glazed veranda over half of the front."""
    grey, frame, tar, weathered = "#8b8982", "#d9d6cc", "#4f4a46", "#a09d95"
    h = Timber((0, 11.0, 0, 6.8), 2.6, 5.9, grey, tar, "half_hip", trim=weathered, plinth=.3, hip=.72)
    h.corners("#75726b")
    h.window("front", 1.25, .95, 2.2, .85, weathered, frame, rows=(.65,), border=.12)
    h.window("front", 8.6, .95, 2.2, .9, weathered, frame, rows=(.65,), border=.12)
    p0 = h.porch(2.4, 7.0, 1.7, 2.3, weathered, plinth=.15)
    for k in range(5):
        h.glazed("front", 2.55 + .88 * k, 3.35 + .88 * k, 1.05, 2.15, p0, 1, 4, frame, .06)
    for s, x in (("left", 2.4), ("right", 7.0)):
        h.glazed(s, p0 + .2, -.2, 1.05, 2.15, x, 2, 4, frame, .06)
    h.lean(2.1, 7.3, 2.0, 2.25, 2.95, "#7d7973")
    for s in ("left", "right"):
        for d in (1.9, 4.9):
            h.window(s, d, .95, 2.2, .85, weathered, frame, rows=(.65,), border=.12)
        h.window(s, 3.4, 3.5, 4.2, .55, weathered, frame, rows=(), border=.1)
    for t in (2.5, 5.5, 8.5):
        h.window("back", t, .95, 2.2, .85, weathered, frame, rows=(.65,), border=.12)
    h.chimney(5.2, 3.4, "#a0533c", .38)
    return _lost(ghost, 67, "Szary drewniany dom z oszkloną werandą, ul. Jaćwieska 14 (rozebrany po 2012)", _spot(23.000181, 53.837832, (-.974, .225), 11.0), (-.974, .225), h,
                 "The house as Street View of July 2012 shows it from two places (looked at, not copied); today a car park takes up the plot (satellite view, and flat ground in the GUGiK survey). Silver-grey boards without paint, a roof of dark sheets with a clipped left end, a brick chimney, "
                 "a long veranda with five wide windows of small panes. No old outline survives on the map: place and plan were worked out from the perspective, give or take a metre or two; the depth, the windows of both ends and the rear are estimates.", "July 2012", door="#6d6a64")


def _jacwieska16(ghost):
    red, sheet, dark, frame = "#7a3a2f", "#98a09f", "#5c2c25", "#dcdad2"
    h = Timber((0, 8.2, 1.4, 9.0), 2.9, 5.6, red, sheet, trim=dark, plinth=.35)
    h.corners(dark)
    for t in (1.35, 6.75):
        h.window("front", t, 1.1, 2.35, 1.1, dark, frame, rows=(), border=.13)
    p0 = h.porch(2.55, 5.65, 1.4, 2.9, red, "timber", .35)
    h.roofs.append(dict(rect_m=[2.35, 5.85, p0, 5.0], kind="gable", ridge="perpendicular", eave_m=2.9, ridge_m=5.35, overhang_m=.25, verge_m=[.3, 0.0], color=sheet, gable=red, pattern="timber"))
    h.glazed("front", 2.95, 3.55, 1.1, 2.3, p0, 1, 1, frame, .08)
    h.glazed("front", 4.6, 5.2, 1.1, 2.3, p0, 1, 1, frame, .08)
    h.on("front", 3.65, 4.5, .4, 2.4, frame, .08, 0, p0)
    h.on("front", 3.77, 4.38, 1.15, 2.25, GLASS, .1, 0, p0)
    h.wing(0, 6.0, 4.9, 2.6, 4.4, red, sheet)
    for s in ("left", "right"):
        for d in (3.2, 6.9):
            h.window(s, d, 1.05, 2.35, 1.0, dark, frame, rows=(), border=.12)
        h.window(s, 5.2, 3.6, 4.5, .8, dark, frame, rows=(), border=.12)
    h.window("back", 7.1, 1.05, 2.35, .9, dark, frame, rows=(), border=.12)
    h.chimney(4.1, 5.2, "#c9bfae", .4)
    return _lost(ghost, 68, "Rudobrązowy drewniany dom ze spiczastym gankiem, ul. Jaćwieska 16 (rozebrany po 2012)", _spot(23.000196, 53.837994, (-.974, .225), 8.2), (-.974, .225), h,
                 "The house as Street View of July 2012 shows it (looked at, not copied); today a car park takes up the plot (satellite view, and flat ground in the GUGiK survey), though the map still holds its outline (way 440236214), which gives the plan. Red-brown boards, grey sheet, "
                 "a gabled porch as wide as a room with a white glazed door between two windows. Heights from the perspective; the ends, the wing in the yard and the rear are estimates. The boards, frames and roof looked renewed.", "July 2012", door="#dcdad2")


def _bystra6(ghost):
    """A turquoise cottage with the door in a gabled porch at its right end."""
    teal, pale, felt = "#93b8ab", "#c9d6cf", "#4f4742"
    h = Timber((0, 8.4, 2.5, 8.3), 2.35, 5.4, teal, felt, trim=pale, plinth=.3)
    h.corners("#7fa598", (0,))
    h.window("front", 3.5, .9, 2.0, 1.1, "#dfe3dd", rows=(), border=.1)
    p0 = h.porch(5.2, 8.4, 2.5, 2.4, teal, "timber", .3)
    h.roofs.append(dict(rect_m=[5.0, 8.6, p0, 5.4], kind="gable", ridge="perpendicular", eave_m=2.4, ridge_m=4.3, overhang_m=.25, verge_m=[.25, 0.0], color=felt, gable=teal, pattern="timber"))
    h.on("front", 6.1, 7.15, .3, 2.2, "#a8743c", .07, 0, p0)
    for k in range(3):
        h.on("front", 6.2, 7.05, .45 + .58 * k, .9 + .58 * k, "#8f5f2e", .09, 0, p0)
    for s, at in (("left", 4.0), ("left", 6.6), ("right", 6.4)):
        h.window(s, at, .9, 2.0, .9, "#dfe3dd", rows=(), border=.1)
    h.window("left", 5.4, 3.3, 4.0, .6, "#dfe3dd", rows=(), border=.08)
    for t in (2.2, 6.2):
        h.window("back", t, .9, 2.0, .9, "#dfe3dd", rows=(), border=.1)
    h.chimney(5.4, 5.4, "#8f5a46", .34)
    return _lost(ghost, 69, "Turkusowy drewniany domek z gankiem, ul. Bystra 6 (rozebrany po 2012)", _spot(23.000552, 53.839941, (.669, .743), 8.4), (.669, .743), h,
                 "The house as Street View of July 2012 shows it (looked at, not copied); today a long new house with a grey roof stands on the plot (way 1085184757). Pale turquoise boards, a roof of dark sheets, a gabled porch with a panelled door of golden wood. "
                 "No old outline survives: place and plan were worked out from the perspective, give or take a metre or two; the ends and the rear are estimates.", "July 2012", door="#a8743c")


def _bystra15(ghost):
    white, brown, dark = "#cfccc4", "#75604f", "#45444a"
    h = Timber((0, 9.1, 0, 5.8), 2.35, 4.2, white, dark, trim=white, plinth=.25)
    h.on("left", 0, 5.8, .25, 2.3, "#d8d6cf", .03)
    h.on("right", 0, 5.8, .25, 2.3, brown, .04)
    for k in range(14):
        h.on("right", .2 + .4 * k, .23 + .4 * k, .25, 2.3, "#5f4d40", .06)
    h.window("front", 1.6, .9, 1.9, 1.0, WHITE, rows=(), border=.08)
    h.window("front", 6.6, .9, 1.9, 1.0, WHITE, rows=(), border=.08)
    h.on("front", 4.1, 5.0, .25, 2.1, "#6a5040", .07)
    h.window("right", 3.0, .8, 1.9, 1.5, WHITE, rows=(), border=.08)
    for t in (2.4, 6.4):
        h.window("back", t, .9, 1.9, .9, WHITE, rows=(), border=.08)
    h.chimney(1.0, 2.9, "#2f2f31", .3, .3, 1.0)
    return _lost(ghost, 70, "Niski domek pod ciemnym dachem, ul. Bystra 15 (rozebrany po 2012)", _spot(23.00182, 53.839481, (-.669, -.743), 9.1), (-.669, -.743), h,
                 "The house as Street View of July 2012 shows it from two places (looked at, not copied); today the plot is an empty garden (satellite view). A very low house, plastered pale at the left end and the front, brown boards with a white window at the right end, a dark roof and a tall black flue. "
                 "No old outline survives: place and plan were worked out from the perspective, give or take a metre or two; the right half of the front, hidden by bushes, and the rear are estimates.", "July 2012", door="#6a5040")


def _bystra38(ghost):
    """Wine-red boards, a long white-framed veranda."""
    red, sheet, frame = "#9a3f34", "#85423c", "#ebe8e0"
    h = Timber((0, 8.8, 1.7, 7.9), 2.75, 5.9, red, sheet, trim=frame, plinth=.3)
    h.corners("#7a2f28")
    h.window("front", 7.5, .95, 2.35, 1.05, frame, rows=(.68,), border=.14)
    p0 = h.porch(.2, 6.2, 1.7, 2.3, red, plinth=.2)
    for a, b, n in ((.35, 1.0, 1), (1.05, 1.75, 1), (2.75, 4.4, 3), (4.45, 6.1, 3)):
        h.glazed("front", a, b, 1.0, 2.15, p0, n, 2, frame, .07)
    h.on("front", 1.85, 2.65, .25, 1.05, frame, .07, 0, p0)
    h.glazed("front", 1.85, 2.65, 1.05, 2.15, p0, 2, 2, frame, .07)
    for s, x in (("left", .2), ("right", 6.2)):
        h.glazed(s, p0 + .15, 1.55, 1.0, 2.15, x, 3, 2, frame, .07)
    h.lean(-.05, 6.45, 1.95, 2.3, 2.95, "#8a4a42")
    for s in ("left", "right"):
        for d in (3.3, 6.2):
            h.window(s, d, .95, 2.35, .95, frame, rows=(.68,), border=.14)
        h.window(s, 4.8, 3.4, 4.2, .6, frame, rows=(), border=.1)
    for t in (2.2, 6.4):
        h.window("back", t, .95, 2.35, .95, frame, rows=(.68,), border=.14)
    h.chimney(5.8, 4.8, "#54392f", .42)
    return _lost(ghost, 71, "Winny drewniany dom z białą werandą, ul. Bystra 38 (rozebrany po 2012)", _spot(23.004379, 53.837951, (.669, .743), 8.8), (.669, .743), h,
                 "The house as Street View of July 2012 shows it (looked at, not copied); today the plot is empty (satellite view, and flat ground in the GUGiK survey), though the map still holds its outline (way 440522071), which gives the place. Wine-red boards, patched red sheet, "
                 "a long veranda of small panes in white frames with a white double door. Heights from the perspective; the left end and the rear are estimates.", "July 2012", door="#ebe8e0")


def _warynskiego8(ghost):
    """Whitewashed logs on a tarred foot."""
    lime, tar, boards, roof = "#dfe0e0", "#3d3735", "#8a6446", "#5a4c46"
    h = Timber((0, 7.0, 1.3, 7.1), 2.2, 4.8, lime, roof, trim=lime, plinth=.2)
    h.skirt(.75, tar)
    h.window("front", 2.5, .95, 1.95, .85, "#eceae4", rows=(.65,), border=.1)
    p0 = h.porch(4.2, 6.0, 1.3, 2.0, boards, plinth=.1)
    h.roofs.append(dict(rect_m=[3.95, 6.25, p0, 3.0], kind="gable", ridge="perpendicular", eave_m=2.0, ridge_m=2.65, overhang_m=.2, verge_m=[.3, 0.0], color=roof, gable=boards, pattern="timber_upright"))
    h.on("front", 4.65, 5.55, .15, 1.9, "#6f4d35", .06, 0, p0)
    for s in ("left", "right"):
        h.window(s, 4.2, .95, 1.95, .85, "#eceae4", rows=(.65,), border=.1)
    for t in (2.0, 5.0):
        h.window("back", t, .95, 1.95, .85, "#eceae4", rows=(.65,), border=.1)
    h.chimney(5.0, 4.2, "#7d4f40", .4)
    return _lost(ghost, 72, "Bielona chata z bali, ul. Waryńskiego 8 (rozebrana w latach 2012-2013)", _spot(22.996414, 53.841617, (.731, .682), 7.0), (.731, .682), h,
                 "The house as Street View of July 2012 shows it (looked at, not copied); in May 2013 there was bare ground, and by 2017 today's house stood there (way 1085184755). Whitewashed logs on a tarred foot, a steep dark roof, one white window, a porch of raw boards under its own little gable. "
                 "No old outline survives: place and plan were worked out from the perspective, give or take a metre or two; both ends and the rear are estimates.", "July 2012", door="#6f4d35")


def _warynskiego48(ghost):
    """Weathered boards and a wide glazed veranda with an old white door."""
    worn, green, roof, frame = "#7d756a", "#8b8a6f", "#4d4540", "#dedacd"
    h = Timber((0, 8.8, 1.6, 8.4), 2.4, 5.3, worn, roof, trim=frame, plinth=.3)
    h.corners("#6a6258")
    h.window("front", 2.2, .95, 2.1, 1.0, frame, rows=(.65,), border=.15)
    p0 = h.porch(3.6, 8.2, 1.6, 2.2, green, plinth=.2)
    for a, b, n in ((3.75, 5.5, 4), (6.55, 8.05, 4)):
        h.glazed("front", a, b, 1.0, 2.05, p0, n, 3, frame, .08)
    h.on("front", 5.58, 6.47, .2, 1.0, frame, .07, 0, p0)
    h.glazed("front", 5.58, 6.47, 1.0, 2.05, p0, 2, 3, frame, .08)
    for s, x in (("left", 3.6), ("right", 8.2)):
        h.glazed(s, p0 + .15, 1.45, 1.0, 2.05, x, 3, 3, frame, .07)
    h.lean(3.35, 8.45, 1.85, 2.2, 2.75, roof)
    for s in ("left", "right"):
        for d in (3.2, 6.6):
            h.window(s, d, .95, 2.1, .9, frame, rows=(.65,), border=.14)
        h.window(s, 5.0, 3.2, 3.9, .55, frame, rows=(), border=.1)
    for t in (2.2, 6.4):
        h.window("back", t, .95, 2.1, .9, frame, rows=(.65,), border=.14)
    h.chimney(3.8, 5.0, "#a0503a", .45)
    return _lost(ghost, 73, "Spłowiała drewniana chata z oszkloną werandą, ul. Waryńskiego 48 (rozebrana po 2012)", _spot(23.001357, 53.838092, (.629, .777), 8.8), (.629, .777), h,
                 "The house as Street View of July 2012 shows it (looked at, not copied); in September 2024 only a little shed stood in the garden, though the map still holds the outline (way 440237484), which gives the plan. Boards without paint under old felt, a wide veranda with a white door between windows of small panes. "
                 "Heights from the perspective; both ends, a window hidden by the spruce and the rear are estimates.", "July 2012", door="#dedacd")


def _spot(lon, lat, facing, width):
    """The front corner on the viewer's left, in the metres of this file, from the middle of the front."""
    return ((lon - O[0]) * KX + facing[1] * width / 2, (lat - O[1]) * KY - facing[0] * width / 2)


def houses(ghost):
    return [f(ghost) for f in (_koscielna36, _wiejska1, _nadrzeczna86, _wojska31, _nadrzeczna_corner, _nowomiejska79, _bociania, _jacwieska14, _jacwieska16, _bystra6, _bystra15, _bystra38, _warynskiego8, _warynskiego48)]


def nowomiejska85(p):
    gold, worn, plaster = "#b07a2e", "#aaa192", "#c3aea2"
    h = Timber((0, 12.7, 0, 9.5), 3.5, 6.7, gold, "#8f8a7e", "half_hip", trim=worn, plinth=.4, hip=.85)
    h.skirt(1.1, "#9a6a28", ("front", "left"), end=7.7)
    h.on("front", 7.75, 12.7, .4, 3.48, plaster, .06)
    h.on("right", 0, 9.5, .4, 3.48, plaster, .06)
    h.corners("#8a4a30", (0,))
    h.window("front", 1.9, 1.15, 2.7, .95, worn, rows=(.35, .68), border=.2, head=True)
    h.window("front", 7.15, 1.2, 2.65, .55, across=1, rows=(.35, .68), border=.1)
    h.window("front", 9.5, 1.1, 2.5, 1.2, plaster, "#8f8c85", rows=(), border=.06)
    p0 = h.porch(4.2, 6.6, 1.5, 2.55, gold)
    h.glazed("front", 4.85, 5.95, .45, 2.35, p0, 2, 4, "#dcd8cb", .09)
    for x in (4.95, 5.45):
        h.on("front", x, x + .42, .5, 1.0, "#dcd8cb", .07, 0, p0)
    for a in (4.3, 6.05):
        h.glazed("front", a, a + .42, 1.0, 2.35, p0, 2, 4, "#e9e5d8")
    for s, x in (("left", 4.2), ("right", 6.6)):
        h.glazed(s, p0 + .12, -.15, 1.0, 2.35, x, 4, 4, "#e9e5d8")
    h.roofs.append(dict(rect_m=[4.2, 6.6, p0, 1.2], kind="gable", ridge="perpendicular", eave_m=2.55, ridge_m=3.75, overhang_m=.28, verge_m=[.3, 0.0], color="#9b5a42", gable=gold, pattern="timber_upright"))
    for d in (2.6, 6.6):
        h.window("left", d, 1.15, 2.65, .95, worn, rows=(.35, .68), border=.2)
        h.window("right", d, 1.1, 2.5, 1.0, plaster, "#8f8c85", rows=(), border=.06)
    for t in (2.5, 6.0, 10.0):
        h.window("back", t, 1.15, 2.6, .95, worn, border=.15)
    h.window("left", 4.75, 3.9, 4.9, .75, worn, rows=(), border=.14)
    h.chimney(5.0, 4.75, "#9c5a44")
    h.chimney(8.2, 4.75, "#7a5344", .5)
    return h.params(p["front_at"])


def studzieniczna5(p):
    """The hut of 2012; today's house stands on the same spot but reaches closer to the lane and to the south."""
    dark, golden = "#4a3d34", "#b98345"
    h = Timber((0.5, 9.4, 4.0, 9.4), 2.55, 5.3, dark, "#86513c", plinth=.3, trim=golden)
    h.corners("#3b3029")
    h.window("front", 1.9, .95, 2.15, .6, WHITE, across=1, rows=(), border=.07)
    for t, wide, low in ((4.5, 1.15, .45), (7.6, 1.0, .9)):
        h.window("front", t, low, 2.2, wide, golden, rows=(), border=.16)
    for d in (5.6, 7.8):
        h.window("right", d, .9, 2.1, .85, golden, rows=(), border=.14)
    h.window("back", 3.2, .9, 2.1, .85, golden, rows=(), border=.14)
    h.window("back", 6.8, .9, 2.1, .85, golden, rows=(), border=.14)
    h.outline.append([-1.6, .5, 4.6, 8.2])                         # the lower end under its own grey sheet
    h.bodies.append(dict(rect_m=[-1.6, .5, 4.6, 8.2], height_m=1.95, plinth_m=.25, color="#5f2f2c", pattern="timber_upright"))
    h.blocks.append(dict(shape="loft", axis="t", rect_m=[-1.6, .5, 4.6, 8.2], from_m=1.8, to_m=2.5, ends_m=[[4.6, 8.2, 1.8, 1.96], [4.6, 8.2, 1.8, 2.5]], color="#5f2f2c", top="#5f2f2c"))
    h.blocks.append(dict(shape="loft", axis="t", rect_m=[-1.85, .6, 4.4, 8.4], from_m=1.9, to_m=2.6, ends_m=[[4.4, 8.4, 1.95, 2.04], [4.4, 8.4, 2.5, 2.59]], color="#8f9290", top="#8f9290"))
    h.chimney(5.6, 6.7, "#8a5444", .3, .3, .7)
    return h.params(p["front_at"])


def nowomiejska91(p):
    gold = "#bf9036"
    h = Timber((0, 9.8, 1.5, 7.7), 3.2, 6.0, gold, "#98948a", plinth=.4)
    h.skirt(1.0, "#a97d2c")
    h.corners("#a17628")
    for t in (1.15, 8.65):
        h.window("front", t, 1.1, 2.55, .95, border=.16, head=True)
    p0 = h.porch(2.3, 7.4, 1.5, 2.6, gold, plinth=.25)
    for a, b in ((2.4, 2.8), (2.9, 4.05), (4.15, 5.3), (6.75, 7.3)):
        h.glazed("front", a, b, .85, 2.45, p0, 1, 1, WHITE, .1)
        h.on("front", a, b, 1.95, 2.0, WHITE, .075, .03, p0)
    h.glazed("front", 5.4, 6.65, .35, 2.45, p0, 2, 1, WHITE, .12)
    for x in (5.46, 6.1):
        h.on("front", x, x + .5, .4, 1.0, WHITE, .08, 0, p0)
    h.on("front", 5.35, 6.7, .1, .3, "#98948b", .5, 0, p0)
    for s, x in (("left", 2.3), ("right", 7.4)):
        h.glazed(s, .12, 1.4, .85, 2.45, x, 2, 1, WHITE, .09)
    h.lean(2.05, 7.65, 1.8, 2.6, 3.15, "#8f8b80")
    for s in ("left", "right"):
        for d in (3.3, 6.1):
            h.window(s, d, 1.1, 2.5, .9, border=.15)
        h.window(s, 4.6, 3.75, 4.6, .65, rows=(), border=.12)
    h.wing(3.8, 7.1, 2.5, 2.5, 3.6, gold, "#98948a")
    h.window("back", 2.0, 1.1, 2.5, .9, border=.15)
    h.chimney(5.2, 4.6, "#9a5a45", .35)
    return h.params(p["front_at"])


def nowomiejska33(p):
    gold, brown, tile = "#b98c35", "#8a5f2c", "#6a5348"
    h = Timber((0, 8.6, 2.2, 9.3), 3.6, 6.5, gold, tile, "half_hip", trim=gold, plinth=.4, hip=.6)
    h.skirt(1.15, "#a67b2d")
    h.corners("#99702a")
    h.window("front", 7.2, 1.3, 2.75, .85, rows=(.7,), border=.12)
    p0 = h.porch(1.4, 6.1, 2.2, 2.75, gold, plinth=.2)
    for a, b in ((1.65, 3.1), (4.45, 5.9)):                                               # wide windows of many small panes
        h.glazed("front", a, b, 1.3, 2.5, p0, 4, 4, "#d9cba6", .045)
        for x in (a - .1, b):
            h.on("front", x, x + .1, 1.2, 2.6, brown, .09, 0, p0)
        h.on("front", a - .1, b + .1, 2.5, 2.62, brown, .1, 0, p0)
        h.on("front", a - .12, b + .12, 1.18, 1.3, brown, .12, 0, p0)
    for x in (3.25, 3.8):                                                                 # the double door
        h.on("front", x, x + .52, .3, 2.5, "#c79a42", .05, 0, p0, pattern="timber_upright")
        h.glazed("front", x + .1, x + .42, 1.35, 2.35, p0 - .05, 1, 4, "#e2d7b6", .04)
    h.on("front", 3.1, 4.45, .05, .28, "#98948b", .45, 0, p0)
    for s, x in (("left", 1.4), ("right", 6.1)):
        h.glazed(s, .25, 1.9, 1.3, 2.5, x, 4, 4, "#d9cba6", .045)
    h.lean(1.1, 6.4, 2.5, 2.75, 3.45, tile, .12)
    for s in ("left", "right"):
        for d in (4.2, 7.3):
            h.window(s, d, 1.3, 2.75, .9, border=.12)
        h.window(s, 5.75, 4.0, 4.8, .65, rows=(), border=.1)
    h.wing(2.7, 6.2, 2.0, 2.6, 3.9, gold, tile)
    h.window("back", 1.4, 1.3, 2.7, .9, border=.12)
    h.chimney(4.4, 5.75, "#6d4a3e", .25, over=1.0)
    return h.params(p["front_at"])


def kopernika26(p):
    white, brown, red, log = "#e6e3da", "#5a3a2e", "#b0433c", "#4f3428"
    h = Timber((0, 9.7, 0, 8.2), 3.4, 7.2, log, red, trim=brown, plinth=.55)
    h.on("front", 0, 9.7, .55, 3.38, white, .05, pattern="timber")                         # only the street side is painted
    h.on("front", 0, 9.7, 3.2, 3.36, brown, .09)
    h.corners(brown)
    for t, w in ((1.95, 1.05), (7.75, 1.25)):
        h.window("front", t, 1.3, 2.75, w, brown, rows=(), border=.16)
    p0 = h.porch(3.05, 6.0, 1.4, 2.75, "#6b4636", plinth=.35)
    h.on("front", 3.2, 5.85, .75, 1.2, "#d9d2c4", .05, 0, p0)
    h.glazed("front", 3.2, 5.85, 1.3, 2.6, p0, 3, 1, brown, .1)
    h.on("front", 3.2, 5.85, 1.62, 1.68, brown, .075, .03, p0)
    for x in (3.05, 5.88):
        h.on("front", x, x + .12, .35, 2.7, brown, .08, 0, p0)
    h.on("left", p0 + .1, -.1, .75, 1.2, "#d9d2c4", .05, 0, 3.05)
    h.glazed("left", p0 + .1, -.1, 1.3, 2.6, 3.05, 2, 1, brown, .09)
    h.on("right", p0 + .12, p0 + 1.15, .35, 2.55, "#70493a", .05, 0, 6.0, pattern="timber_upright")      # the door at its side
    h.on("right", p0 + .3, p0 + .95, 1.3, 2.35, GLASS, .075, 0, 6.0)
    h.roofs.append(dict(rect_m=[3.05, 6.0, p0, .5], kind="gable", ridge="perpendicular", eave_m=2.75, ridge_m=3.35, overhang_m=.3, verge_m=[.3, 0.0], color="#7c4034", gable=white, pattern="timber_upright"))
    for s in ("left", "right"):
        for d in (2.4, 5.8):
            h.window(s, d, 1.3, 2.7, 1.0, brown, rows=(), border=.14)
        h.window(s, 4.1, 4.2, 5.2, .8, brown, rows=(), border=.12)
    for t in (2.4, 7.2):
        h.window("back", t, 1.3, 2.7, 1.0, brown, rows=(), border=.14)
    h.chimney(4.9, 4.1, "#b79a67", .45)
    return h.params(p["front_at"], door=brown)


def koscielna22(p):
    dark, rust = "#5d4b3e", "#7d5040"
    h = Timber((0, 9.0, 0, 6.8), 3.0, 5.9, dark, rust, plinth=.3)
    h.corners("#4c3d33")
    for t in (1.5, 3.4, 7.6):
        h.window("front", t, 1.05, 2.45, .95, border=.14, head=True)
    h.door(5.5, 1.0, 2.05, .3, 1)
    for d in (2.1, 4.8):
        h.window("left", d, 1.0, 2.45, .85, border=.14, head=True)
        h.window("right", d, 1.0, 2.45, .85, border=.14)
    for s in ("left", "right"):
        h.window(s, 3.4, 3.6, 4.4, .6, rows=(), border=.11)
    for t in (2.3, 6.5):
        h.window("back", t, 1.0, 2.4, .9, border=.14)
    slope = (5.9 - 3.0) / 3.4
    for t0, t1, a, b, c in ((2.0, 3.3, .5, 1.9, "#98999a"), (3.3, 4.4, 1.6, 2.8, "#c0b9ac"), (.3, 2.0, 1.8, 3.1, "#8f6450"), (6.2, 8.4, 1.2, 2.6, "#8d5c46")):      # patches of other sheets
        y0, y1 = 3.0 + a * slope + .02, 3.0 + b * slope + .02
        h.blocks.append(dict(shape="loft", axis="d", rect_m=[t0, t1, a, b], from_m=y0, to_m=y1 + .12, ends_m=[[t0, t1, y0, y0 + .12], [t0, t1, y1, y1 + .12]], color=c, top=c))
    h.chimney(5.1, 3.4, "#a08a69", .38)
    return h.params(p["front_at"], door="#4a3a30")


PANELS = "#1e2733"                                                 # solar panels in today's models


def _no_panels(p):
    p = copy.deepcopy(p)
    p["blocks"] = [b for b in p["blocks"] if b["color"] != PANELS]
    return p


def _painted(colors, panels=False):
    """Today's model in the colours of 2012, for a house whose shape has not changed."""
    def form(p):
        text = json.dumps(_no_panels(p) if panels else p)
        for new, old in colors.items():
            text = text.replace(new, old)
        return json.loads(text)
    return form


def nowomiejska24a(p):
    p = _no_panels(p)
    for paint in p.get("paint", []):
        if paint["color"] == "#6d3a32":
            paint["color"] = "#96453a"
    return p


_KNOWN = "The house as Street View of {} shows it (looked at, not copied): {} "
# way -> (a function of today's parameters, what is known). The recipe is "estate_block" both today and before.
BEFORE = {
    "247029923": (nowomiejska85, _KNOWN.format("July 2012 and June 2019", "golden boards, a gabled porch with a white double door and narrow panes, the right part in pink plaster, an old roof of corrugated sheets with two chimneys, before the rebuilding of about 2023-2025 took the porch away. The right end and the rear are estimates.")),
    "247029922": (nowomiejska91, _KNOWN.format("July 2012", "golden boards, a long veranda all of glass with white frames, white windows and a brick chimney, before climbers covered it whole. The ends and the rear are estimates.")),
    "247013780": (nowomiejska33, _KNOWN.format("July 2012", "golden boards and a veranda with wide windows of many small panes about a double door, before it was clad anew in rust-red boards. The veranda's sides, the left end and the rear are estimates.")),
    "250101334": (kopernika26, _KNOWN.format("July 2012", "the street side painted white with dark brown casings, a glazed porch under a little gable, the ends left dark, before the porch went and the front was stripped. The left and the right end and the rear are estimates.")),
    "244877266": (koscielna22, _KNOWN.format("July 2012 and May 2013", "a small dark timber house under rusty patched sheet, one white window showing beside the climbers and one in the end wall. Today it is a green mound. The middle and the left of the front were hidden already then: these, the right end and the rear are estimates.")),
    "1104997327": (studzieniczna5, _KNOWN.format("July 2012", "a small hut of nearly black boards under a steep roof of rusty brown-red sheets, white openings in golden casings and a lower end with wine-red boards under grey sheet, before today's timber house took its place. Its place is worked out from two views, its depth and height are estimates, as are the right end, the rear and the chimney.")),
    "250098914": (_no_panels, _KNOWN.format("July 2012", "as today but without the solar panels on its roof.")),
    "247013837": (nowomiejska24a, _KNOWN.format("July 2012", "as today but without the solar panels, the left half in brighter red boards.")),
    "245882917": (_no_panels, _KNOWN.format("July 2012", "as today but without the solar panels: the left half in white boards under rusty sheet, the right half in brown boards.")),
    "439594893": (_painted({"#d9d0be": "#83c3aa", "#56413c": "#8f8078"}), _KNOWN.format("July 2012", "turquoise paint with brown bands at the corners, a roof of rusty grey sheet, before it was clad in beige boards. Shape as today; the ends and the rear are estimates.")),
    "439594672": (_painted({"#b5703a": "#d5d8db", "#4f3b36": "#969fa6"}), _KNOWN.format("July 2012", "white boards under grey sheet, before today's honey-coloured ones. Shape as today; the rear is an estimate.")),
    "439595278": (_painted({"#3f4246": "#7a4a42", "#d9dad6": "#e3e3df"}), _KNOWN.format("July 2012", "white boards under red-brown sheet, before today's dark roof. Shape as today; the ends and the rear are estimates.")),
    "1106006247": (_painted({"#4f332f": "#8a3a2b", "#51342f": "#454e54", "#4a7256": "#45413f", "#4f7259": "#45413f"}), _KNOWN.format("July 2012", "red-brown boards under a black roof, before the dark stain, the shutters and the green tiles. Shape as today; the right end and the rear are estimates.")),
    "440236316": (_painted({"#8a2f33": "#5f3630", "#a9b3ac": "#8f3a3e"}, True), _KNOWN.format("July 2012", "dark brown boards under a wine-red sheet roof without solar panels. Shape as today; the ends and the rear are estimates.")),
}
# Names for the old view where today's name speaks of the newer state.
NAMES = {
    "247029923": "Złocisty dom z gankiem i podwójnymi drzwiami, ul. Nowomiejska 85",
    "247029922": "Złocisty dom z oszkloną werandą, ul. Nowomiejska 91",
    "247013780": "Złocisty dom z werandą w drobne szybki, ul. Nowomiejska 33",
    "250101334": "Biały dom z oszklonym gankiem, ul. Kopernika 26",
    "244877266": "Ciemny drewniany domek, ul. Kościelna 22",
    "1104997327": "Ciemna drewniana chata, ul. Studzieniczna 5",
    "439594893": "Turkusowy domek z wysuniętym szczytem, ul. Limanowskiego 3",
    "439594672": "Biały niski dom przy chodniku, ul. Limanowskiego 10",
    "439595278": "Biały drewniany dom pod brązową blachą, ul. Waryńskiego 31",
    "1106006247": "Rudy drewniany dom pod czarnym dachem, ul. Waryńskiego 31a",
    "440236316": "Brązowy drewniany dom z podcieniem, ul. Waryńskiego 55a",
}
# Houses of drewniane.REBUILT that stood in the same boards in July 2012: today's measured model is closer to the truth than a reconstruction by type.
SAME_IN_2012 = set("247011739 247011738 247013876 247013792 247013801 247016046 247014226 247017970 247017969 247029929 247017186 "
                   "250098894 250101907 250101911 250101913 245882926 245889945 377721071".split())
BRICK = "250101916"                                                # Kopernika 21: a red brick house in 2012 and today, not a timber one
