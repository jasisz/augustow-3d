"""Houses that a measurement of the whole town picked out in round forty-four (the same house on two outlines, a front on the wrong side of the outline, windows with
no wall behind them), looked at again and mended by hand. The register and the way of drawing are those of fronty.py; importing this file adds to them."""
from boki import without
from fronty import F, patch
from fronty2 import across
from schematy8 import slab
from schematy11 import on
from schematy24 import lit

A24 = "2024-08"


@patch("247017963", "ulica Nowomiejska", A24, "the narrow side of the house looks to the street, not the long one: over each of its two upper floors a balcony across the whole front behind three "
       "level brown boards, closed at both ends by a lattice, a flat slab over the upper one, two broad windows of three lights on every floor; in the long left wall one upright window on "
       "each upper floor and two low ones in the ground floor")
def nowomiejska94(p):
    wall, brown, slab_, W, D = "#cfccc4", "#6e3a2c", "#d9d6cf", 9.6, 14.9
    p["bodies"] = [dict(rect_m=[0, W, 0, D], height_m=9.15, plinth_m=.4, color=wall, pattern="brick")]
    p["colors"].update(wall=wall, trim=wall, sheet=wall, base=wall, accent=wall)
    p["roofs"] = [dict(kind="hip", ridge="perpendicular", rect_m=[0, W, 0, D], eave_m=9.3, ridge_m=10.9, overhang_m=.5, color="#6a4a40")]
    p["paint"], p["stacks"], p["blocks"] = [], [], []
    b = lit(F, [(t, 2.2, y0, y1, 3) for t in (2.5, 6.9) for y0, y1 in ((1.0, 2.35), (4.1, 5.6), (7.0, 8.4))], brown)
    edge = ((0, -1.25), (W, -1.25))
    for y in (3.25, 6.2):
        b += [slab(.05, W - .05, -1.3, 0, y - .2, y, slab_)] + [on(edge, .1, W - .1, y + .2 + .3 * k, y + .38 + .3 * k, brown, out=.05) for k in range(3)]
        b += [slab(t - .05, t + .05, -1.25, -1.15, y, y + 1.05, brown) for t in (.15, W / 2, W - .15)] + [slab(t - .05, t + .05, -1.25, 0, y + .8, y + .9, brown) for t in (.15, W - .15)]
    b += [slab(t - .06, t + .06, -1.24, -1.12, 0, 3.05, brown) for t in (.15, W / 2, W - .15)] + [slab(.05, W - .05, -1.45, 0, 8.85, 9.0, slab_)]
    for t in (.12, W - .12):                                     # the lattice at both ends of the upper balcony
        b += [slab(t - .02, t + .02, -1.2 + .24 * k, -1.17 + .24 * k, 7.1, 8.85, brown) for k in range(6)] + [slab(t - .02, t + .02, -1.2, 0, 7.1 + .3 * k, 7.13 + .3 * k, brown) for k in range(6)]
    left, back, right = ((0, D), (0, 0)), across(D, W, 0), ((W, 0), (W, D))
    b += lit(left, [(8.6, 1.0, y0, y1, 1) for y0, y1 in ((4.0, 5.5), (6.9, 8.4))] + [(t, .9, .9, 2.0, 1) for t in (9.4, 7.8)], brown)
    b += lit(right, [(t, 1.2, y0, y1, 2) for t in (4.2, 10.4) for y0, y1 in ((4.0, 5.5), (6.9, 8.4))] + [(4.2, .9, .9, 2.0, 1)], brown)               # not seen: guessed after the left side
    b += lit(back, [(t, 1.4, y0, y1, 2) for t in (2.6, 7.0) for y0, y1 in ((1.0, 2.3), (4.0, 5.5), (6.9, 8.4))], brown)                                # guessed
    return b + [slab(W / 2 - .4, W / 2 + .4, D * .45 - .35, D * .45 + .35, 9.8, 11.6, "#a89a88")]


@patch("440237636", "ulica Szkolna", "2025-05", "the building across the yard is no part of these workshops: it is the small house of the next plot, which has an outline and a model of its own and stood here twice")
def szkolna4a(p):
    p["bodies"] = [q for q in p["bodies"] if q["rect_m"][2] < 8]
    p["outline_m"] = [r for r in p["outline_m"] if r[2] < 8]
    without(p, lambda b: b["rect_m"][1] < 8.3 and b["rect_m"][2] > 8 and b["to_m"] > .5)
    return []


@patch("440049882", "ulica Arnikowa", "2023-10", "over the low wing at the left there is no window above the roof")
def arnikowa14(p):
    without(p, lambda b: b["rect_m"][1] < 0 and 2.8 < b["rect_m"][2] and b["rect_m"][3] < 4.8 and b["from_m"] > 5.8)
    return []


@patch("247159126", "ulica Złota", "2025-08", "the right part of the back wall stands four metres farther in than the left; its two windows are on that wall")
def zlota9(p):
    for b in p["blocks"]:
        if b["rect_m"][0] > 6.4 and b["rect_m"][2] > 13.8 and b["rect_m"][3] < 14.1:
            b["rect_m"] = [round(b["rect_m"][0] + .3, 3), round(b["rect_m"][1] + .3, 3), round(b["rect_m"][2] - 4.4, 3), round(b["rect_m"][3] - 4.4, 3)]
    return []


@patch("1086560757", "ulica Sucharskiego", "2024-09", "the glazed entrance and the board over it are set in the cut corner, not in the side wall")
def sucharskiego1(p):
    corner = [[23.43, .05], [26.68, 3.3]]                        # 4.6 m long
    for b in p["blocks"]:
        if b.get("shape") == "panel" and b["rect_m"][0] > 26.6 and b["rect_m"][3] < 3.3:
            s = [round(q[0] + .75, 3) for q in b["outline_m"]]
            new = on(corner, min(s), max(s), b["from_m"], b["to_m"], b["color"], out=b["reach_m"][1], near=b["reach_m"][0])
            b.update({k: new[k] for k in ("rect_m", "line_m", "outline_m", "reach_m")})
    return []


@patch("250098913", "ulica Kwaśna", "2024-09", "the house has fallen in: no wall and no roof stand over the outline in the survey of May 2025 either. Along the pavement the old board fence under wild vine is "
       "left, at its right end a stub of a plastered corner and a piece of wall in dark boards, inside a heap of timber", "Resztki zawalonego drewnianego domu za płotem w winorośli, ul. Kwaśna 22")
def kwasna22(p):
    p["annexes"] = [dict(rect_m=[-1, 17.6, -1, 13.1], height_m=0, color="#8b8a70", top="#8b8a70")]
    p.update(eave_m=.05, plinth_m=.0, storeys=[], blank=["left", "right", "back"], facades={s: dict(plain=True) for s in ("front", "right", "back", "left")}, cornice=dict(height_m=.02))
    p["roof"] = dict(overhang_m=.02, parts=[dict(kind="flat", rect_m=[3, 13, 2, 9], ridge_m=.07, color="#8b8a70")], dormers=[])
    p.pop("quiet_sides", None)
    without(p, lambda b: b["to_m"] > 2.42 or -.5 < b["rect_m"][2] and b["from_m"] > .5)
    boards = ("#5d554b", "#6e6458", "#4f4840", "#776c5e")
    b = [slab(11.0, 12.1, 0, .25, 0, 2.2, "#d5d1c6"), slab(11.0, 11.25, .25, 2.0, 0, 1.5, "#cbc6ba")]
    b += [on(F, .1 + .18 * k, .26 + .18 * k, 0, 1.75 + .05 * (k % 3), ("#a5763f", "#97693a", "#ad8048")[k % 3], out=.05, near=-.03) for k in range(15)] + [on(F, 2.9, 10.9, .05 + .24 * k, .26 + .24 * k, boards[k % 4], out=.04, near=-.04) for k in range(7)]
    b += [on(F, 12.1, 16.3 - .35 * k, .02 + .26 * k, .25 + .26 * k, boards[k % 4], out=.02, near=-.14) for k in range(7)] + [slab(16.15, 16.3, .1, 3.6 - .5 * k, .3 * k, .28 + .3 * k, boards[(k + 1) % 4]) for k in range(5)]
    for k in range(14):                                          # beams and boards where they fell
        t, d = 3.2 + (k * 37 % 83) / 10, 3.0 + (k * 53 % 47) / 10
        line = ((t, d), (t + 2.6 * (1 if k % 2 else .5), d + (1.9 if k % 3 else -1.4)))
        b.append(on(line, 0, 2.6, .05 + .1 * (k % 5), .2 + .1 * (k % 5), boards[k % 4], out=.09, near=-.09))
    return b


@patch("232510312", "ulica Wojska Polskiego", "2025-05", "seen from above the house is an L: the wing at its left end runs back, and there is no roof over the yard beside it")
def wezel(p):
    slope = dict(kind="hip", color="#5c5f62")
    p["roof"]["parts"] = [dict(slope, ridge="parallel", rect_m=[0, 32.9, 0, 15.4], ridge_m=8.1), dict(slope, ridge="perpendicular", rect_m=[0, 9.3, 11.0, 26.6], ridge_m=6.6)]
    return []


@patch("gugik-760896-672514", "ulica Kręta", A24, "on the outline that the map gives it there is only a lawn, in the picture as in the survey of 2025: the low building in cream boards stands twelve metres farther in, on an outline that had none")
def masztowa3b(p):
    p.update(eave_m=2.45)
    p["roof"]["parts"] = [dict(kind="flat", rect_m=[0, 4.3, 0, 7.2], color="#684739")]
    p["blocks"] = [slab(-.2, 4.5, -.5, .2, 2.4, 2.55, "#684739"), slab(2.95, 3.85, -.06, 0, 0, 2.05, "#654034")]
    return [wedge_window(1.35, 1.0, 1.7, 1.0)] + [wedge_window(1.35, 1.09, 1.42, .8, "#5b7a9a", .07)]


def wedge_window(t, y, w, h, color="#f1efe8", out=.05):
    """A window in the shape of a low triangle."""
    return dict(shape="panel", rect_m=[round(t - w / 2, 3), round(t + w / 2, 3), -out, 0.0], from_m=y, to_m=round(y + h, 3), line_m=[[0, 0], [10, 0]],
                outline_m=[[round(t - w / 2, 3), y], [round(t + w / 2, 3), y], [round(t, 3), round(y + h, 3)]], reach_m=[0.0, out], color=color, top=color)


# ---- before the fronts: houses that stood on two outlines, and houses of the map that are no more

GONE = {                                                         # no entry; area.json marks the outline as absent
    "244854927": "Not standing: the white bungalow of Nadrzeczna 84 was drawn here a second time, on the outline of the house that it replaced; open ground in the GUGiK survey of 2025-05-13.",
    "439594657": "Not standing: the brick-clad house of Waryńskiego 28 was drawn here a second time; open ground in the GUGiK survey of 2025-05-13 and on the orthophoto of 2025.",
    "252115463": "Not standing: a house of bare blocks was seen here in June 2019; a cleared plot in the GUGiK survey of 2025-05-13 and on the orthophoto of 2025.",
    "247161236": "Not standing: a lawn in Street View of August 2024 and in the GUGiK survey of 2025-05-13; the building meant stands on another outline, farther from the street.",
    "1104997262": "Not standing: no walls and no roof over the outline in the GUGiK survey of 2025-05-13, only a light slab on the orthophoto of 2025.",
    "building-bdot-e00d3c9b-742d-4780-ac25-9e30d6b0eb6c": "The same house as way 439594665, Śluzowa 8: the register draws the old timber house, the way its annexe; the model of the way draws both.",
    "1106006166": "Not standing: parked cars on open ground on the GUGiK orthophoto of 2025, and nothing above the ground in the GUGiK survey of 2025-05-13.",
}


def rearrange(entries, frame, town):
    """Hands the fence of Nadrzeczna 86 to the only house behind it and the cream outbuilding of Masztowa 3b to its own outline, then drops what is GONE."""
    by = {e["target"].removeprefix("building-").removeprefix("osm-way-"): e for e in entries}
    old, new = by["244854927"], by["1126997533"]
    f, g = (frame(town.plans[town.at[e["target"]]], e) for e in (old, new))
    for b in old["params"]["blocks"]:
        t0, t1, d0, d1 = b["rect_m"]
        if d1 < -3 and b["color"] in ("#a9a69f", "#454d55"):     # piers and slats
            ends = [(t0, (d0 + d1) / 2), (t1, (d0 + d1) / 2)]
            line = [tuple(round((x - g.o[0]) * v[0] + (y - g.o[1]) * v[1], 3) for v in (g.t, g.n)) for x, y in (f.world(*q) for q in ends)]
            new["params"]["blocks"].append(on(line, 0, round(t1 - t0, 3), b["from_m"], b["to_m"], b["color"], out=(d1 - d0) / 2, near=(d0 - d1) / 2))
    new["evidence"] += " The wall of split grey blocks with graphite slats along the pavement belongs to it, seen in the same picture."
    low = by["247161236"]
    low["target"] = "building-gugik-760896-672514"
    low["anchors"] = dict(front=[22.9682365, 53.8515675])
    entries[:] = [e for e in entries if e["target"].removeprefix("building-").removeprefix("osm-way-") not in GONE]
    return len(GONE)
