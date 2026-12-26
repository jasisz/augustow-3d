"""Houses that the map drew only in part and those that stood on open ground, laid on the survey of May 2025 and drawn again (round forty-six). The register and the
way of drawing are those of fronty.py; importing this file adds to them. Wings that stand as parts of their own are in skrzydla.py."""
from boki import railing_of, without
from fronty import PATCHES, WHITE, gabled, plain
from fronty import patch as register
from fronty2 import across
from schematy8 import slab
from schematy11 import on
from schematy13 import face
from schematy24 import leaf, lit
from schematy33 import slope

A24, S24 = "2024-08", "2024-09"


def patch(way, where, date, seen, name=None):
    """As in fronty.py; what an earlier round mended on the same house comes first."""
    before = PATCHES.get(way)

    def keep(f):
        def both(p):
            if before:
                p["blocks"] = [*(p.get("blocks") or []), *before[0](p)]
            return f(p)
        return register(way, where, date, f"{before[3]}. {seen}" if before else seen, name or before and before[4])(both)
    return keep


F = ((0, 0), (30, 0))


def shifted(p, test, dt, dd):
    """The blocks for which test(block) holds, by dt along the street and dd into the plot: the new outline begins at another corner."""
    out = []
    for b in p.get("blocks") or []:
        if "rect_m" in b and "line_m" not in b and test(b):
            t0, t1, d0, d1 = b["rect_m"]
            out.append(dict(b, rect_m=[round(t0 + dt, 3), round(t1 + dt, 3), round(d0 + dd, 3), round(d1 + dd, 3)]))
    return out


def garden(b):
    return b["rect_m"][3] < -1.2


@patch("244854920", "ulica Nadrzeczna", A24, "a new house still being built on the place of the old one: white blocks, a wide garage opening closed with chipboard under a concrete lintel, the gable above it to the street; behind it the higher main house under a grey roof with raw "
       "wooden eaves, chipboard in its gable, a fence of dark grey level panels. The map had only the front third of it; the sides are guessed", name="Dom w budowie, ul. Nadrzeczna 52")
def nadrzeczna52(p):
    white, roof, wood, chip, wet = "#dcdcd8", "#74787c", "#8a5f42", "#b98f6a", "#a9a89f"
    plain(p, white, roof, eave=4.6, plinth=.3, overhang=.6, stone=wet, trim=wet,
          parts=[gabled("perpendicular", 5.8, (0, 7.1, 0, 7.2), eave_m=3.0, overhang_m=.55), gabled("perpendicular", 7.7, (3.6, 11.5, 7.1, 24.2), eave_m=4.6, overhang_m=.55)],
          annexes=[dict(rect_m=[-.1, 7.1, -.1, 7.1], height_m=3.0), dict(rect_m=[-.1, 3.6, 7.1, 10.1], height_m=3.4, top=roof)], frame="#4a4c4e", door=chip, chimneys=[])
    b = [on(F, 0, 7.1, 2.45, 3.0, wet, out=.03), on(F, 1.0, 5.95, .05, 2.45, chip, out=.03)] + [on(F, s, s + .03, .05, 2.45, "#a07a58", out=.05) for s in (2.2, 3.4, 4.7)] + [on(F, 3.45, 3.62, 4.3, 5.0, "#c9a27a", out=.04)]
    back = across(7.1, 3.6, 11.5)
    b += [face(back, [(.2, 4.7), (7.7, 4.7), (4.6, 7.05), (3.95, 7.5), (3.3, 7.05)], chip, out=.03)]
    for t0, t1, d, e, r in ((-.6, 7.7, -.62, 2.68, 5.8), (3.0, 12.1, 6.5, 4.28, 7.7)):
        m, line = (t0 + t1) / 2, across(d, 0, 30)
        b += [face(line, [(t0, e - .1), (m, r - .1), (m, r + .12), (t0, e + .12)], wood, out=.05), face(line, [(m, r - .1), (t1, e - .1), (t1, e + .12), (m, r + .12)], wood, out=.05)]
    right, left = ((11.5, 7.1), (11.5, 24.2)), ((3.6, 24.2), (3.6, 10.1))
    b += lit(right, [(s, 1.6, 1.0, 2.4, 2) for s in (2.6, 7.0, 11.4)], "#4a4c4e") + lit(left, [(s, 1.6, 1.0, 2.4, 2) for s in (3.0, 8.0, 12.0)], "#4a4c4e")
    b += lit(across(24.2, 11.5, 3.6), [(4.0, 2.6, .3, 2.5, 3), (4.0, 1.3, 5.0, 6.3, 2)], "#4a4c4e")
    b += [slab(t, t + 3.9, -5.1, -5.02, .1 + .36 * k, .42 + .36 * k, "#50565d") for t in (-3.0, 1.1, 5.2, 9.3) for k in range(4)] + [slab(t - .15, t, -5.15, -4.98, 0, 1.6, "#7a4b3a") for t in (-3.0, 1.1, 5.2, 9.3, 13.35)]
    return b


@patch("250105372", "ulica Zygmuntowska", A24, "the long side stands to the street under one black tiled roof with two roof windows: a brown window at the left, a timber porch with its own gable before a dark door, a plain wall on the right behind junipers. The map had only the left two thirds of it")
def zygmuntowska19(p):
    posts = p["colors"].get("door", "#3a3531")
    old = shifted(p, garden, 4.95, -4.16 + 4.16)
    wood, roof = "#5d473a", p["colors"]["roof"]
    plain(p, "#c9b899", roof, eave=4.5, plinth=.35, overhang=.6, parts=[gabled("parallel", 8.7)], storeys=[(1.45, 1.35, 1.55, (2.4,))], doors=[(6.0, 1.0, 2.1, 1)], frame="#5a3d30", door=posts, chimneys=[(6.4, 5.6, 9.4)],
          facades=dict(left=dict(plain=True, openings=[dict(at_m=4.7, width_m=1.4, sill_m=1.45, height_m=1.35, frame="#5a3d30"), dict(at_m=4.7, width_m=1.2, sill_m=5.2, height_m=1.3, frame="#5a3d30")]),
                       right=dict(plain=True, openings=[dict(at_m=4.7, width_m=1.4, sill_m=1.45, height_m=1.35, frame="#5a3d30"), dict(at_m=4.7, width_m=1.2, sill_m=5.2, height_m=1.3, frame="#5a3d30")])))
    b = old + [slab(t, t + .16, -1.9, -1.74, 0, 2.75, wood) for t in (4.6, 7.6)] + [slab(4.3, 8.05, -2.2, .1, 2.75, 3.95, wood, shape="gable", top=roof), slab(4.4, 7.95, -2.0, 0, -.2, .2, "#8f8d88")]
    for t in (2.5, 8.2):                                                                 # the two roof windows
        y = lambda d: 4.6 + .885 * d  # noqa: E731
        b.append(dict(shape="loft", axis="d", rect_m=[t, t + .8, 1.6, 2.6], from_m=round(y(1.6), 3), to_m=round(y(2.6) + .12, 3), ends_m=[[t, t + .8, round(y(1.6) + .02, 3), round(y(1.6) + .12, 3)], [t, t + .8, round(y(2.6) + .02, 3), round(y(2.6) + .12, 3)]], color="#5a6a78", top="#5a6a78"))
    return b


@patch("247399581", "ulica Marii Konopnickiej", S24, "the front is ten and a half metres long: a gabled dormer over the left window, a field of solar panels on the right half of the roof of pale ribbed sheet, two brown windows in a blue-grey wall. The map had the house narrower and further back")
def konopnickiej4(p):
    old = shifted(p, garden, -.77, 2.73)
    wall, sheet, brown = "#c5cad4", "#a9adb0", "#694339"
    plain(p, wall, sheet, eave=4.4, plinth=.9, overhang=.45, stone="#a3a7ad", parts=[gabled("parallel", 8.4)], storeys=[(2.0, 1.35, 1.6, (2.5, 7.4))], frame=brown, chimneys=[(5.0, 5.4, 9.0)])
    y = lambda d: 4.5 + .82 * d  # noqa: E731
    b = old + [slab(1.45, 3.45, .5, 3.4, 4.6, 6.6, wall), slab(1.2, 3.7, .2, 4.4, 6.55, 7.75, wall, shape="gable", top=sheet)] + lit(across(.5, 0, 10), [(2.45, 1.35, 5.05, 6.25, 2)], brown)
    for row, (a, z, t0) in enumerate(((.5, 2.15, 5.6), (2.25, 3.9, 4.8))):
        for k in range(5 if row else 4):
            t = t0 + 1.05 * k
            b.append(dict(shape="loft", axis="d", rect_m=[round(t, 3), round(t + 1.0, 3), a, z], from_m=round(y(a), 3), to_m=round(y(z) + .14, 3), ends_m=[[round(t, 3), round(t + 1.0, 3), round(y(q) + .06, 3), round(y(q) + .14, 3)] for q in (a, z)], color="#2e3b51", top="#2e3b51"))
    return b


@patch("247390142", "ulica Pamięci Narodowej", S24, "an old timber house of ochre boards whose gable with a clipped tip faces the street: a broad window between two small square ones in the attic over a band of upright boards, brown surrounds, a pair of windows below. A low link and a second house stand behind it "
       "on the right, as the register and the survey have them; the map had only a small piece. The walls away from the street are guessed", name="Dom z desek, ul. Pamięci Narodowej 17")
def pamieci17(p):
    old = shifted(p, garden, .73, 3.95 - 3.95)
    ochre, brown, roof = "#b98a3e", "#5a3d2e", "#7d5a4c"
    plain(p, ochre, roof, eave=3.7, plinth=.35, overhang=.5, walls="timber", trim=brown,
          parts=[gabled("perpendicular", 7.6, (2.3, 10.5, 0, 14.0), kind="half_hip"), gabled("perpendicular", 6.5, (15.0, 20.0, 6.8, 14.0), eave_m=3.9)],
          annexes=[dict(rect_m=[-.1, 2.3, 2.3, 6.2], height_m=2.7, top=roof), dict(rect_m=[10.5, 17.5, 3.3, 7.1], height_m=3.4, top=roof), dict(rect_m=[17.4, 20.1, 6.7, 7.1], height_m=3.4, top=roof)], frame=WHITE, door=brown, chimneys=[(6.8, 7.4, 8.4)])
    line = across(0, 0, 20)
    b = old + [on(line, 2.3, 10.5, 3.0, 4.35, "#a97c36", out=.03, pattern="timber_upright"), on(line, 2.25, 10.55, 2.92, 3.0, brown, out=.07), on(line, 2.25, 10.55, 4.35, 4.42, brown, out=.07)]
    b += lit(line, [(4.4, 1.25, 1.2, 2.55, 2), (8.4, 1.25, 1.2, 2.55, 2), (6.4, 1.6, 4.5, 6.0, 2), (4.0, .75, 4.55, 5.25, 1), (8.8, .75, 4.55, 5.25, 1)], WHITE, case=brown, wide=.12, out=.05)
    b += lit(((2.3, 14.0), (2.3, 6.2)), [(2.0, 1.1, 1.2, 2.5, 2), (5.6, 1.1, 1.2, 2.5, 2)], WHITE, case=brown, wide=.12) + lit(((10.5, 7.1), (10.5, 14.0)), [(3.4, 1.1, 1.2, 2.5, 2)], WHITE, case=brown, wide=.12)
    b += lit(across(3.4, 10.5, 17.4), [(2.0, 1.1, 1.1, 2.3, 2), (5.4, 1.1, 1.1, 2.3, 2)], WHITE, case=brown, wide=.12) + lit(((20.0, 6.8), (20.0, 14.0)), [(2.0, 1.1, 1.1, 2.4, 2), (5.2, 1.1, 1.1, 2.4, 2)], WHITE, case=brown, wide=.12)
    return b + leaf(((15.0, 14.0), (15.0, 7.1)), 3.4, 1.0, .1, 2.1, brown) + lit(across(14.0, 20.0, 15.0), [(2.5, 1.1, 1.1, 2.4, 2), (2.5, .8, 4.3, 5.2, 1)], WHITE, case=brown, wide=.12)


@patch("440236654", "ulica Borki", "2023-10", "it stands north of the other half of the pair, under the same roof line; the long low range that the map drew in its place is gone, only a shed at its far end is left")
def borki_pair(p):
    p["annexes"] = []
    p["roof"]["parts"] = [dict(q, rect_m=[0, 7.2, 0, 10.9]) for q in p["roof"]["parts"][:1]]
    p["facades"]["back"] = dict(openings=[dict(at_m=s, width_m=1.4, sill_m=y, height_m=1.4, frame="#3a3c40") for s in (1.9, 5.2) for y in (1.0, 3.7)])
    return []


@patch("247409699", "ulica Zarzecze", A24, "two blocks under flat roofs: the left one taller, close to the street, with a few broad windows and the entrance at its right end under a red sheet canopy, its steps with rails; the right one lower and further back with two even rows of windows of three lights. "
       "White above a brick-red base, brown-red surrounds")
def zarzecze17a(p):
    red, white, shade = "#8d4a42", "#eceae6", "#4a5a62"
    plain(p, white, "#5d5a58", eave=7.35, plinth=1.35, overhang=.3, stone="#93534a", trim="#93534a", frame=red, parts=[dict(kind="flat", rect_m=[0, 11.8, 0, 13.2], ridge_m=8.6), dict(kind="flat", rect_m=[11.8, 31.9, 1.5, 13.2], ridge_m=7.5)])
    p["quiet_sides"] = dict(levels=[dict(sill_m=1.9, height_m=1.45, width_m=1.6, frame=red), dict(sill_m=4.9, height_m=1.45, width_m=1.6, frame=red)], seed=9699, frame=red)
    p["blank"] = ["right"]
    b = [slab(0, 11.8, 0, 13.2, 7.3, 8.55, white)] + [slab(-.3, 12.0, -.35, 13.4, 8.5, 8.68, "#4d5a52"), slab(11.8, 32.15, 1.2, 13.4, 7.36, 7.55, "#4d5a52")]
    left, right, rear, base = across(0, 0, 11.8), across(1.5, 11.8, 31.9), ((0, 13.2), (0, 0)), "#93534a"
    b += lit(left, [(s, w, y, y + 1.55, 1 if w < 1 else 3) for s, w in ((2.0, 2.1), (5.4, 2.0), (8.0, .6)) for y in (1.9, 4.95)] + [(10.3, 1.6, 4.95, 6.5, 3)], WHITE, case=red, wide=.12, glass=shade) + lit(left, [(s, 1.3, .35, .95, 2) for s in (2.0, 5.4)], WHITE, case=red, wide=.08, glass=shade, out=.05)
    b += [on(left, 9.4, 11.3, 1.2, 3.55, "#5a3a34", out=.05), on(left, 9.55, 10.3, 1.25, 3.4, "#6d7a80", out=.07), on(left, 10.4, 11.15, 1.25, 3.4, "#6d7a80", out=.07), slab(8.9, 11.9, -1.7, .02, 3.75, 3.95, red)]
    b += [slab(9.2, 11.5, -1.5 - .3 * (k + 1), -1.5 - .3 * k, -.2, 1.2 - .2 * (k + 1), "#a5a198") for k in range(5)] + [slab(9.2, 11.5, -1.5, 0, -.2, 1.2, "#a5a198")] + [slab(t, t + .06, -3.0, -.1, 1.25, 1.95, red) for t in (9.2, 11.44)] + [slab(t, t + .1, -1.65, -1.55, 1.2, 3.75, red) for t in (9.1, 11.6)]
    b += lit(right, [(1.6 + 2.83 * k, 2.1, y, y + 1.55, 3) for k in range(7) for y in (1.75, 4.75)], WHITE, case=red, wide=.12, glass=shade)
    return b + [on(right, 0, 20.1, -.1, 1.3, base, out=.03), on(rear, 0, 13.2, -.1, 1.3, base, out=.03)]


@patch("244854912", "ulica Nadrzeczna", A24, "the garage and the house stand apart, four metres of drive between them; the garage has one slope that rises towards the house")
def nadrzeczna71a(p):
    p["annexes"] = [dict(rect_m=[-.3, 6.7, -.3, 8.8], height_m=3.1), dict(rect_m=[6.7, 10.9, -.5, 9], height_m=0)]
    p["roof"]["parts"] = [dict(q, rect_m=[10.9, 21.3, 0, 8.5]) for q in p["roof"]["parts"]]
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if t0 < 10.8 and d1 > -.8 and d0 < 8.6 and "line_m" not in b:
            t0, t1 = (min(t0, 6.7), min(t1, 6.7)) if t0 < 10 else (10.9, max(t1, 10.9))
            if t1 - t0 < .01:
                continue
        out.append(dict(b, rect_m=[t0, t1, d0, d1]))
    p["blocks"] = out
    skin, roof = p["colors"]["wall"], p["colors"]["roof"]
    p["chimneys"] = [dict(q, t_m=14.2) for q in p.get("chimneys") or []]
    front, end = across(0, 0, 6.7), ((10.9, 8.4), (10.9, 0))
    return [face(front, [(0, 3.0), (6.7, 3.0), (6.7, 4.05), (0, 3.2)], skin, out=0, near=-8.4)] + slope(-.2, 6.9, -.25, 8.7, 3.2, 4.08, roof, axis="t", over=(0, 0)) + lit(end, [(2.4, 1.1, 1.3, 2.8, 2), (6.0, 1.1, 1.3, 2.8, 2), (4.2, 1.0, 5.4, 6.6, 2)], WHITE) + \
        lit(((6.7, 0), (6.7, 8.4)), [(4.2, 1.0, 1.4, 2.4, 2)], WHITE)


@patch("247406570", "ulica Zacisze", A24, "the steep gable stands at the left end; from it the tiled roof with solar panels runs to the right, and a second one behind it. Laid on the survey: there is a yard behind the right half")
def zacisze10(p):
    dark = p["colors"]["roof"]
    p["roof"]["parts"] = [dict(kind="gable", ridge="perpendicular", ridge_m=7.7, rect_m=[0, 8.4, 0, 8.6], color=dark), dict(kind="gable", ridge="parallel", ridge_m=7.7, rect_m=[6.0, 16.9, .9, 9.2], color=dark), dict(kind="gable", ridge="parallel", ridge_m=7.6, rect_m=[0, 8.4, 8.4, 13.7], color=dark)]
    p["annexes"] = [dict(rect_m=[8.5, 18, 9.3, 15], height_m=0)]
    for b in p["blocks"]:
        if b["rect_m"][3] <= .1 and b["rect_m"][0] > 4 and b["rect_m"][1] < 12 and b["from_m"] > 2:
            b["rect_m"] = [round(b["rect_m"][0] - 3.8, 3), round(b["rect_m"][1] - 3.8, 3), *b["rect_m"][2:]]
    side = ((16.9, .9), (16.9, 9.2))
    return lit(across(.9, 8.4, 16.9), [(s, 1.4, .9, 2.3, 2) for s in (2.2, 6.0)], "#2e2c2c") + lit(side, [(4.1, 1.3, 1.0, 2.3, 2), (4.1, 1.1, 4.4, 5.6, 2)], "#2e2c2c") + lit(across(9.2, 16.9, 8.4), [(s, 1.4, .9, 2.3, 2) for s in (2.2, 6.2)], "#2e2c2c")


@patch("245272700", "ulica Sucharskiego", S24, "the second wing begins behind the first one: at the outer corner of the two there is a lawn, as the survey has it; the balconies in the last column are read off the picture")
def sucharskiego5(p):
    p["bodies"] = [dict(p["bodies"][0], rect_m=[0, 52.3, 2.1, 13.4]), dict(p["bodies"][1], rect_m=[46.8, 58.3, 13.3, 56.2])]
    p["outline_m"] = [list(b["rect_m"]) for b in p["bodies"]]
    without(p, lambda b: "rect_m" in b and b["rect_m"][0] > 52.2 and b["rect_m"][3] < 13.45)
    end, front = ((52.3, 2.1), (52.3, 13.3)), across(13.3, 52.3, 58.3)
    levels = [2.95 + 2.78 * k for k in range(4)]
    street, tones = across(2.1, 47.0, 52.3), ("#6d4a40", "#8f8d88", "#6d4a40", "#b0a08c")
    b = lit(end, [(5.6, 1.2, y, y + 1.4, 2) for y in levels], WHITE) + lit(front, [(3.0, 1.5, y, y + 1.4, 2) for y in levels], WHITE)
    for y, tone in zip(levels, tones):
        b += lit(street, [(1.5, 1.4, y, y + 1.45, 2)], WHITE) + leaf(street, 3.6, .9, y - .75, y + 1.45, WHITE, WHITE, ((.12, .88, .1, .94),)) + railing_of(street, .7, 4.7, round(y - .75, 2), 1.15, tone) + [on(street, .8, 4.6, y - .65, y + .1, tone, out=1.06, near=1.0)]
    return b + [on(street, 1.2, 4.2, .05, 2.1, "#4a3d38", out=.04)]


@patch("439564861", "ulica Storczykowa", "2012-07", "the low tarred range before the house is gone: a lawn on the orthophoto and in the survey of 2025")
def storczykowa11(p):
    p["bodies"], p["roofs"], p["outline_m"] = p["bodies"][:2], p["roofs"][:2], p["outline_m"][:2]
    without(p, lambda b: "rect_m" in b and b["rect_m"][3] < -2.6 and b["rect_m"][2] > -6.8 and b["to_m"] < 2.6)
    return []


@patch("244856012", "ulica Nadrzeczna", A24, "the whole gable of the boarding house is as wide as its two loggias, eleven metres, under one graphite roof that comes down lower at both edges; the long side is plain light grey with two columns of broad graphite windows on three floors. "
       "The map had only a corner of it, eight metres by eight")
def nadrzeczna125(p):
    roof, grey, frame = p["colors"]["roof"], "#b5bac1", "#3a3d42"
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        out.append(dict(b, rect_m=[round(2.31 + 1.068 * t0, 3), round(2.31 + 1.068 * t1, 3), d0, d1]) if d0 > -7 else dict(b, rect_m=[round(t0 + 4.59, 3), round(t1 + 4.59, 3), round(d0 + 1.4, 3), round(d1 + 1.4, 3)]))
    p["blocks"], p["eave_m"] = out, 9.9
    p["colors"].update(wall=grey, side=grey, gable="#a97053")
    p["roof"] = dict(overhang_m=.4, parts=[gabled("perpendicular", 11.6, (2.2, 11.6, 0, 18.6), overhang_m=1.6)])
    p["annexes"] = [dict(rect_m=[-.1, 2.25, 8.4, 13.7], height_m=9.7, top=roof), dict(rect_m=[1.2, 2.4, 16.3, 18.7], height_m=9.0, top=roof), dict(rect_m=[11.55, 13.2, 4, 9.3], height_m=9.9, top=roof)]
    p["chimneys"] = [dict(t_m=5.2, d_m=8.0, top_m=12.4, size_m=[.7, .6]), dict(t_m=8.6, d_m=11.0, top_m=12.3, size_m=[.7, .6])]
    p["quiet_sides"] = dict(levels=[dict(sill_m=y, height_m=1.5, width_m=1.6, frame=frame) for y in (1.4, 4.3, 7.1)], seed=6012, frame=frame)
    left, right = ((2.2, 8.4), (2.2, 0)), ((11.55, 0), (11.55, 4.1))
    p["blank"] = ["left", "right"]
    b = lit(left, [(s, 1.7, y, y + 1.5, 2) for s in (2.4, 6.1) for y in (1.4, 4.3, 7.1)], frame) + lit(right, [(2.2, 1.6, y, y + 1.5, 2) for y in (1.4, 4.3, 7.1)], frame)
    far = ((11.55, 9.2), (11.55, 18.6))
    return b + lit(((13.1, 4.1), (13.1, 9.2)), [(2.55, 2.0, y, y + 1.5, 3) for y in (1.4, 4.3, 7.1)], frame) + lit(far, [(s, 1.6, y, y + 1.5, 2) for s in (2.4, 6.6) for y in (1.4, 4.3, 7.1)], frame)


@patch("252115462", "ulica Łąkowa", "2019-06", "bare white blocks up to a gable roof of dark sheet whose ridge runs with the street, a second gable behind it running into the plot; grey ring beams between the floors. The map had only the front half")
def lakowa19(p):
    roof, frame = "#4a4c50", "#684837"
    p["roof"] = dict(overhang_m=.4, parts=[gabled("parallel", 8.6, (0, 9.3, 0, 8.2), color=roof), gabled("perpendicular", 8.0, (3.8, 9.3, 4.2, 16.0), color=roof)])
    for b in p["blocks"]:
        if b["rect_m"][1] > 7.9 and b["from_m"] == 2.9:
            b["rect_m"] = [-.02, 9.32, *b["rect_m"][2:]]
    p["quiet_sides"].pop("stairs", None)
    p["blank"] = ["right"]
    right = ((9.3, 0), (9.3, 16.0))
    return [on(right, 0, 16.0, 2.9, 3.2, "#b8b6ae", out=.03)] + lit(right, [(s, 1.2, y, y + 1.3, 2) for s in (4.0, 8.6, 11.4, 14.2) for y in (.9, 4.0)], frame) + lit(across(0, 0, 9.3), [(1.7, 1.2, 4.0, 5.3, 2), (5.6, 1.2, 4.0, 5.3, 2)], frame)


@patch("247402144", "ulica Kasztanowa", S24, "one broad dark roof falls to all sides over the whole house, on the right over a lower part as well. The map had only the front half; the back is guessed")
def kasztanowa17(p):
    roof = p["colors"]["roof"]
    p["eave_m"] = 4.3
    p["roof"] = dict(overhang_m=.7, parts=[dict(kind="hip", ridge="perpendicular", rect_m=[0, 9.8, .4, 14.2], ridge_m=8.4, eave_m=4.4)])
    p["annexes"] = [dict(rect_m=[9.75, 12.3, 7.7, 14.7], height_m=3.2, top=roof)]
    p["storeys"] = [dict(p["storeys"][0], bays_t_m=[1.8, 8.0])]
    p["front"] = dict(p["front"], doors=[dict(p["front"]["doors"][0], t_m=4.8)])
    p["chimneys"] = [dict(t_m=6.0, d_m=8.2, top_m=8.9, size_m=[.7, .6])]
    p["quiet_sides"] = dict(levels=[dict(sill_m=1.0, height_m=1.5, width_m=1.7)], seed=2144)
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if d1 < -1.2:
            out.append(dict(b, rect_m=[round(t0 + 2.32, 3), round(t1 + 2.32, 3), round(d0 - .84, 3), round(d1 - .84, 3)]))
    p["blocks"] = out
    return slope(9.75, 12.3, 7.6, 14.7, 4.45, 3.4, roof, axis="t", over=(.3, .5), thick=.14) + lit(((12.2, 7.8), (12.2, 14.6)), [(s, 1.4, 1.0, 2.4, 2) for s in (1.9, 5.0)], "#f0efeb")


@patch("377721004", "ulica Młodości", S24, "the house stands two and a half metres further from the corner than the map had it and is deeper: a lower part under one slope runs along the whole back")
def mlodosci31(p):
    sand, brick, roof, frame = "#aaa28d", "#6a4a44", "#4f403c", "#f0efeb"
    p["bodies"] = [dict(p["bodies"][0], rect_m=[0, 9.1, 1.3, 9.4]), dict(p["bodies"][1], rect_m=[4.6, 9.1, .05, 1.4]), dict(rect_m=[2.2, 9.1, 9.3, 12.2], height_m=6.6, plinth_m=1.1, color=sand)]
    p["roofs"] = [dict(p["roofs"][0], rect_m=[0, 9.1, 1.3, 9.4], ridge_m=9.4), dict(p["roofs"][1], rect_m=[4.6, 9.1, .05, 2.2])]
    p["outline_m"] = [list(b["rect_m"]) for b in p["bodies"]]
    out = []
    for b in p["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if d1 < -1.2:
            out.append(dict(b, rect_m=[round(t0 - 2.34, 3), round(t1 - 2.34, 3), round(d0 - 1.3, 3), round(d1 - 1.3, 3)]))
        elif d0 > 2.0 and d1 < 2.3 and t1 < 9.52:                                                # what hangs on the main front
            out.append(dict(b, rect_m=[round(t0 * .958, 3), round(t1 * .958, 3), round(d0 - .9, 3), round(d1 - .9, 3)]))
        elif d1 < 2.0:
            out.append(dict(b, rect_m=[round(t0 * .958, 3), round(t1 * .958, 3), d0, min(d1, 1.3)]))
    p["blocks"] = out
    left, right, back = ((0, 9.4), (0, 1.3)), ((9.1, 1.3), (9.1, 12.2)), ((9.1, 12.2), (2.2, 12.2))
    b = [on(left, 0, 8.1, 6.95, 7.55, brick, out=.03), on(right, 0, 8.1, 6.95, 7.55, brick, out=.03), slab(0, 9.1, 1.3, 9.4, 7.5, 7.69, sand), slab(4.6, 9.1, .05, 1.35, 4.0, 4.19, "#cfd4da")]
    b += lit(left, [(s, 1.3, y, y + 1.4, 2) for s in (2.2, 5.9) for y in (2.45, 5.2)], frame) + lit(right, [(s, 1.3, y, y + 1.4, 2) for s in (2.2, 5.9, 9.6) for y in (2.45, 4.95)], frame) + lit(back, [(s, 1.3, y, y + 1.4, 2) for s in (1.8, 5.0) for y in (2.45, 4.95)], frame)
    return b + slope(2.2, 9.1, 9.35, 12.2, 7.3, 6.65, roof, over=(.3, .3), thick=.14)


@patch("439594877", "ulica Kozi Rynek", "2012-07", "a small beige house with its long side to the street under a dark roof, two white windows in it. In the picture of 2012 it is one storey high; the survey of 2025 finds the walls 5.7 m and the ridge 8.6 m high and the house ten metres deep, so it was built up since. "
       "The upper windows are guessed")
def kozi_rynek15(p):
    skin, roof, frame = "#c3b59a", "#4a5052", "#f0efeb"
    p["bodies"] = [dict(rect_m=[0, 7.6, 0, 10.5], height_m=5.6, plinth_m=.5, color=skin)]
    p["roofs"] = [dict(kind="gable", ridge="parallel", rect_m=[0, 7.6, 0, 10.5], eave_m=5.7, ridge_m=8.6, overhang_m=.4, color=roof, gable=skin, verge_m=.3)]
    p["outline_m"], p["blocks"] = [[0, 7.6, 0, 10.5]], [slab(0, 7.6, 0, 10.5, 5.5, 5.7, skin)]
    left, right, back = ((0, 10.5), (0, 0)), ((7.6, 0), (7.6, 10.5)), ((7.6, 10.5), (0, 10.5))
    b = lit(F, [(s, 1.15, y, y + 1.4, 2) for s in (2.0, 5.5) for y in (1.0, 3.75)], frame, case="#dcd8cc") + leaf(back, 3.8, 1.0, .1, 2.2, "#6a4634", frame)
    b += lit(back, [(s, 1.15, y, y + 1.35, 2) for s, y in ((1.6, 1.0), (6.0, 1.0), (1.6, 3.75), (6.0, 3.75))], frame)
    for line in (left, right):
        b += lit(line, [(s, 1.15, y, y + 1.35, 2) for s in (3.0, 7.5) for y in (1.0, 3.75)] + [(5.25, .9, 6.3, 7.3, 2)], frame)
    return b


@patch("978800806", "ulica Pensjonatowa", A24, "no hedge stands before the garage wing")
def pensjonatowa17(p):
    without(p, lambda b: b.get("shape") in ("bush", "cone") and b["rect_m"][0] > 11 and b["to_m"] > 1.2)
    return []


@patch("1085184698", "ulica Wypusty", A24, "grey-blue ends with windows and dark balconies on every floor; the skew wing had blank walls and has plain windows of the same kind now, which are a guess")
def wypusty45(p):
    b, dark = [], "#3f3d40"
    for line, long in ((((0, 34.5), (8.45, 29.95)), 9.6), (((6.1, 45.8), (0, 34.5)), 12.8), (((21.4, 37.6), (6.1, 45.8)), 17.3)):
        n = round(long / 3.4)
        b += lit(line, [(long * (k + .5) / n, 1.4, y, y + 1.5, 2) for k in range(n) for y in (1.4, 4.2, 7.0)], "#f1efe8")
    return b + [on(((0, 34.5), (8.45, 29.95)), 3.2, 6.4, y, y + .9, dark, out=1.0, near=.9) for y in (3.9, 6.7)] + [on(((0, 34.5), (8.45, 29.95)), 3.2, 6.4, y - .15, y, "#c9c6be", out=1.0) for y in (3.9, 6.7)]


@patch("247162929", "ulica Stanisława Staszica", A24, "white, with a grey panelled strip in the middle and brown windows left and right of it; at the right end a lower bay with a tall window behind a steel rail, below it the brown door under a little roof of black tiles. The map had the house without its front four metres")
def staszica28(p):
    frame, dark = "#8a4a34", "#33363a"
    p["eave_m"] = 9.0
    p["roof"] = dict(overhang_m=.5, parts=[dict(kind="hip", ridge="perpendicular", rect_m=[0, 9.35, 0, 13.7], ridge_m=10.3)])
    p["annexes"] = [dict(rect_m=[9.3, 12, -.1, 4], height_m=7.6, top="#5a5c5e"), dict(rect_m=[9.3, 12, 7.9, 13.8], height_m=6.7, top="#5a5c5e")]
    p["chimneys"] = [dict(t_m=4.0, d_m=7.5, top_m=11.0, size_m=[.7, .6])]
    without(p, lambda b: "rect_m" in b and b["rect_m"][0] > 8.5 and b["rect_m"][2] > .5)
    p["blocks"] = [b for b in p["blocks"] if not garden(b)] + shifted(p, garden, 0, 3.6)
    return lit(F, [(10.5, .95, 5.2, 7.2, 1)], frame) + railing_of(F, 9.95, 11.05, 5.2, .2, "#3a3d40") + leaf(F, 10.7, 1.0, .9, 3.0, "#6d3f30", dark) + slope(9.4, 11.9, -1.2, 0, 3.3, 3.75, dark, over=(0, 0)) + \
        [slab(9.8, 11.6, -.9 - .3 * k, 0, -.5, .85 - .2 * k, "#a5a198") for k in range(4)]


@patch("247162236", "ulica Żywiczna", A24, "a tall pebble-dashed house of three rows of two windows and two small ones under the eave, on a darker base; at its right a narrow bay: a garage below, over it a terrace with white balusters and a glazed wooden veranda on top. The map had the house four metres too far to the right and too narrow")
def zywiczna8(p):
    white, wood, base, dark = "#f1efe8", "#6d5a4e", "#8f7a6c", "#4d575c"
    p["roof"] = dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", rect_m=[1.5, 10.5, 0, 9.9], ridge_m=10.3, color=p["colors"]["roof"])])
    p["annexes"] = [dict(rect_m=[10.45, 13.5, -.1, 10.0], height_m=7.1, top=p["colors"]["roof"]), dict(rect_m=[-.1, 1.5, 4.9, 10.0], height_m=7.4, top=p["colors"]["roof"])]
    p["plinth_m"], p["colors"]["plinth"] = 2.2, base
    p["storeys"], p["front"], p["chimneys"] = [], dict(doors=[]), [dict(t_m=5.6, d_m=5.0, top_m=11.1)]
    p["quiet_sides"] = dict(levels=[dict(sill_m=2.9, height_m=1.4, width_m=1.2), dict(sill_m=5.6, height_m=1.4, width_m=1.2)], seed=2236)
    p["blocks"] = shifted(p, lambda b: b["rect_m"][3] < -2.2, 4.49, -.3)
    b = lit(F, [(s, w, y, z, 2) for s in (4.0, 7.9) for w, y, z in ((1.2, .9, 1.7), (1.45, 2.9, 4.4), (1.45, 5.4, 6.9), (1.2, 7.75, 8.25))], white, out=.05)
    b += [on(F, 10.6, 13.3, 0, 2.1, "#6a4438", out=.04), slab(10.4, 13.5, -.7, .02, 2.25, 2.5, "#6a4438"), on(F, 10.6, 13.3, 2.6, 4.85, "#6f6a64", out=.02), on(F, 10.5, 13.4, 4.85, 5.7, wood, out=.05), on(F, 10.5, 13.4, 6.75, 7.1, wood, out=.05)]
    b += lit(F, [(11.95, 2.7, 5.7, 6.75, 3)], wood, glass="#8fa0aa", out=.04)
    b += [on(F, 10.55, 13.35, y, y + .12, white, out=.12) for y in (2.6, 3.45)] + [on(F, 10.62 + .28 * k, 10.76 + .28 * k, 2.7, 3.45, white, out=.1) for k in range(10)] + [on(F, a, a + .22, 2.6, 4.85, white, out=.1) for a in (10.5, 13.18)]
    side = ((1.5, 5.0), (1.5, 0))
    return b + lit(side, [(2.4, 1.1, y, y + 1.3, 2) for y in (2.9, 5.6)], white) + lit(((13.4, 0), (13.4, 9.9)), [(s, 1.2, y, y + 1.3, 2) for s in (2.8, 7.0) for y in (2.9, 5.4)], white)


@patch("364437222", "ulica Przemysłowa", S24, "the front of the shop stands five and a half metres further out (skrzydla.py); the two spruces before it are those of the survey, which stood here a second time")
def przemyslowa2(p):
    without(p, lambda b: b.get("shape") == "cone" or b["rect_m"][3] < -2.4 and b["rect_m"][1] - b["rect_m"][0] < 1 and b["rect_m"][2] > -6)
    for b in p["blocks"]:
        if b["from_m"] < 0 and b["rect_m"][2] == -9.5:
            b["rect_m"] = [*b["rect_m"][:2], -14.0, -5.7]
    without(p, lambda b: -1 < b["rect_m"][2] < 0 and b["rect_m"][3] == 0 and b["rect_m"][0] > 10)
    return []


@patch("245272662", "ulica Wojska Polskiego", S24, "the long side towards the car park has one single brown window under the eave, no door")
def wojska37(p):
    p["facades"]["right"] = dict(plain=True, openings=[dict(at_m=6.2, width_m=1.2, sill_m=5.1, height_m=1.45, frame="#724d37")])
    return []


@patch("364436892", "ulica Tytoniowa", A24, "the two brown fronts are towers of their own that stand six and a half metres before the house (skrzydla.py)")
def tytoniowa12(p):
    without(p, lambda b: "rect_m" in b and b["rect_m"][2] < -1.2 and b["rect_m"][3] <= 0 and b["rect_m"][2] > -1.5 and b["to_m"] > 1 and (6.9 < b["rect_m"][0] < 15.1 or 31.4 < b["rect_m"][0] < 42.1))
    line = ((0, 0), (46.9, 0))
    return lit(line, [(s, 1.4, y, y + 1.5, 2) for s in (8.6, 11.8, 31.0, 40.6, 43.8) for y in (1.0, 4.2)], "#c9703a", case="#d9a04a", wide=.14)


@patch("247016054", "ulica Nowomiejska", A24, "the dormer with the balcony is the end part of the house, further to the right (skrzydla.py), not a dormer of this half")
def nowomiejska62(p):
    p["roofs"] = p["roofs"][:1]
    without(p, lambda b: "rect_m" in b and b["rect_m"][0] > 4.1 and b["rect_m"][2] < 1 and b["from_m"] > 3.55 and b["to_m"] > 5)
    return lit(F, [(5.6, 1.3, 1.1, 2.6, 2)], "#6a4634")
