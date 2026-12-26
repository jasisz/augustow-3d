"""Houses of the old view whose front was mended from a picture of today (fronty.py, fronty2.py) and got what the old town did not have: here they keep the
shape that the picture shows and lose the glass and sheet of our time. The division of the windows follows their neighbours of before the war and is a guess."""
import copy
import math

from shapely import unary_union
from shapely.geometry import Polygon, box

from boki import railing_of
from fronty import F, WHITE
from na_miejscu import _along, _slant, _slant_plan, _strip
from schematy11 import on
from wojska_rogi import glazed

GLASS_OF_ROOF = 1.8                                            # square metres: the largest roof window met so far is .85 by 1.7


NAVY = {"#1f2733", "#252b36", "#262c36", "#33383f"}                       # other shades of solar panels, used by single models


def roof_window(b):
    """A small sloping plate of bluish grey glass in a roof, whatever colour of glass the drawing used."""
    if b.get("shape") != "loft" or b["from_m"] < 2.8 or "ends_m" not in b or len(b.get("color", "")) != 7:
        return False
    t0, t1, d0, d1 = b["rect_m"]
    red, green, blue = (int(b["color"][k:k + 2], 16) for k in (1, 3, 5))
    ends = b["ends_m"]
    slopes = abs(ends[0][3] - ends[-1][3]) > .25 * (d1 - d0 if b.get("axis") == "d" else t1 - t0)
    return slopes and .5 <= t1 - t0 <= 1.9 and .5 <= d1 - d0 <= 1.9 and .6 <= (t1 - t0) * (d1 - d0) <= GLASS_OF_ROOF and red < 0x70 and blue >= red + 9 and blue < 0x90


def _enamel(color):
    """The green, blue or silver of a painted or galvanised steel fence; brown, black and warm whites were there before the war as well."""
    red, green, blue = (int(color[k:k + 2], 16) for k in (1, 3, 5))
    return max(green, blue) >= red + 11 or blue >= red > 0x80 and red < 0xc8


def _place(b):
    """The ground under a block and its true thickness: what runs askew is known by its line, not by the box round it."""
    if _strip(b):
        s0, s1, plan = _along(b)
        return Polygon(plan(s0, s1)), min(s1 - s0, abs(b["reach_m"][1] - b["reach_m"][0]))
    if _slant(b):
        q = _slant_plan(b)
        long, wide = (math.dist(q[0], q[1]), math.dist(q[0], q[3]))
        return Polygon(q), min(long, wide)
    t0, t1, d0, d1 = b["rect_m"]
    return box(t0, d0, t1, d1), min(t1 - t0, d1 - d0)


def _yard(b):
    """A low thing that stands clear of the house, before it or beside it."""
    return "rect_m" in b and b.get("shape", "box") in ("box", "panel", "loft") and b["to_m"] < 2.35 and b["from_m"] < 1.9 and (b["rect_m"][3] <= -1.2 or b["rect_m"][1] <= -1.2)


def _steel_fence(b):
    """A bar, a post or a rail of such a fence, straight or askew."""
    return _yard(b) and len(b.get("color", "")) == 7 and _enamel(b["color"]) and _place(b)[1] <= .36


def _wide(b):
    return b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2]


def dish(b):
    """The round plate of a satellite dish as schematy16.dish draws it: an eight-sided disc five centimetres thick that stands off the wall, high up."""
    ring = b.get("outline_m") or []
    if b.get("shape") != "panel" or len(ring) != 8 or b["from_m"] < 1.5 or abs(b["reach_m"][1] - b["reach_m"][0] - .05) > .002 or not .5 < b["to_m"] - b["from_m"] < 1.7:
        return False
    s, y = (sum(q[k] for q in ring) / 8 for k in (0, 1))
    far = [math.hypot(q[0] - s, q[1] - y) for q in ring]
    red, green, blue = (int(b["color"][k:k + 2], 16) for k in (1, 3, 5))
    return max(far) - min(far) < .02 and max(red, green, blue) - min(red, green, blue) < 16 and red > 0xa0


def _arms(blocks, dishes):
    """The short arm behind each dish."""
    return [b for b in blocks if "rect_m" in b and any(b is not q and b["to_m"] - b["from_m"] < .13 and abs(b["from_m"] + b["to_m"] - q["from_m"] - q["to_m"]) < .03
            and math.dist(_centre(b), _centre(q)) < .4 and max(_wide(b)) < .42 for q in dishes)]


def _centre(b):
    return sum(b["rect_m"][:2]) / 2, sum(b["rect_m"][2:]) / 2


def _bars(rod, blocks):
    """The thin cross bars that a rod carries near its top."""
    t, d = _centre(rod)
    return [b for b in blocks if b is not rod and "rect_m" in b and b["to_m"] - b["from_m"] < .08 and min(_wide(b)) < .08 and max(_wide(b)) < 1.8 and rod["to_m"] - 1.6 < b["from_m"] < rod["to_m"] + .1
            and b["rect_m"][0] - .05 < t < b["rect_m"][1] + .05 and b["rect_m"][2] - .05 < d < b["rect_m"][3] + .05]


def aerials(blocks):
    """Bare rods, no thicker than nine centimetres, that end half a metre and more above everything beside them, with their cross bars. One that stands in the front
    garden is a flagpole and stays."""
    out = []
    for b in blocks:
        if "rect_m" not in b or b.get("shape", "box") not in ("box", "column") or max(_wide(b)) > .09 or b["to_m"] - b["from_m"] < 1.8 or b["to_m"] < 6 or b["from_m"] < .3 and b["rect_m"][3] < -1:
            continue
        (t, d), bars = _centre(b), _bars(b, blocks)
        own = {id(q) for q in (b, *bars)}
        if not any(id(q) not in own and "rect_m" in q and q["to_m"] > b["to_m"] - .5 and q["rect_m"][0] - .4 < t < q["rect_m"][1] + .4 and q["rect_m"][2] - .4 < d < q["rect_m"][3] + .4
                   and q.get("shape") not in ("bush", "cone") for q in blocks):
            out += [b, *bars]
    return out


def older(params, panels):
    """Every house of the old view, before its later parts are bleached: no solar panels, no roof windows, no satellite dishes, no aerials and no steel fences of our time."""
    blocks = params.get("blocks") or []
    dishes = [b for b in blocks if dish(b)]
    late = {id(b) for b in dishes + _arms(blocks, dishes) + aerials(blocks)}
    blocks = [b for b in blocks if id(b) not in late]
    params = dict(params, blocks=blocks) if late else params
    bars = [b for b in blocks if _steel_fence(b)]
    if sum(_place(b)[1] < .07 and b["to_m"] - b["from_m"] > .6 for b in bars) < 6 and len(bars) < 9:
        bars = []
    if bars:                                                     # what stood in the line of the bars goes with them: posts, boards of a gate
        line = unary_union([_place(b)[0].buffer(.22) for b in bars])
        bars += [b for b in blocks if _yard(b) and _wide(b)[0] <= .36 and _wide(b)[1] <= .36 and line.contains(_place(b)[0].centroid)]
    gone = {id(b) for b in bars} | {id(b) for b in blocks if b.get("color") == panels or b.get("color") in NAVY and b["from_m"] > 2.8 or roof_window(b)}
    return dict(params, blocks=[b for b in blocks if id(b) not in gone]) if gone else params


def _sash(line, s, w, y0, y1, frame=WHITE, cols=2):
    """A casement window with a bar at two thirds of its height, as before the war."""
    return glazed(line, s - w / 2, s + w / 2, y0, y1, frame, "#4d575c", cols, bars=(round(y0 + (y1 - y0) * .66, 3),))


def zygmuntowska12a(p):
    """One plain roof over both halves: no newer strip of sheet and no roof windows."""
    p = copy.deepcopy(p)
    p["blocks"] = [b for b in p["blocks"] if not (b.get("shape") == "loft" and b["color"] in ("#a8a9a6", "#5a666e"))]
    return p


def maja41(p):
    """Two ordinary windows in the place of each broad pane, a panelled double door and a balcony with an iron rail."""
    p = copy.deepcopy(p)
    p["storeys"] = [dict(sill_m=6.9, height_m=.8, width_m=1.0, bays_t_m=[5.5, 9.1, 12.7])]
    p["front"] = dict(doors=[dict(t_m=9.1, width_m=1.3, height_m=2.4, steps=2)])
    p["quiet_sides"] = dict(p["quiet_sides"], levels=[dict(sill_m=.9, height_m=1.6, width_m=1.05), dict(sill_m=4.3, height_m=1.6, width_m=1.05)])
    side = ((0, 1.6), (3.3, 1.6))
    b = railing_of(F, 7.6, 10.6, 3.55, .95, "#3a3633") + railing_of(side, .15, 3.2, 3.55, .95, "#3a3633")
    for t in (4.6, 6.2, 12.0, 13.6):
        b += _sash(F, t, 1.05, .9, 2.6) + _sash(F, t, 1.05, 4.3, 5.9)
    b += _sash(F, 9.1, 1.15, 3.6, 5.9) + _sash(side, 1.75, 1.05, .9, 2.6) + _sash(side, 1.75, 1.1, 3.6, 5.8)
    p["blocks"] = b
    return p


def wojska29a(p):
    """The tall middle and its two sides with old casement windows; a boarded door and a window in the place of the glazed shop entrance and the shop windows."""
    p = copy.deepcopy(p)
    plate = lambda b: min(b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2]) < .2  # noqa: E731
    p["blocks"] = [b for b in p["blocks"] if not (plate(b) and b["from_m"] > .5)]
    side, middle, wood = ((0, 2.25), (10, 2.25)), ((0, -.02), (10, -.02)), "#5b4334"
    b = [c for t in (1.45, 8.4) for y0, y1 in ((1.35, 2.95), (4.2, 5.5)) for c in _sash(side, t, 1.1, y0, y1)] + _sash(middle, 5.05, 1.2, 4.25, 5.7) + _sash(middle, 5.05, 1.1, 6.45, 7.65)
    b += [on(middle, 3.75, 5.05, .9, 3.15, "#d9d2c2", out=.03), on(middle, 3.85, 4.4, .9, 3.05, wood, out=.05), on(middle, 4.42, 4.95, .9, 3.05, wood, out=.05), *(on(middle, a, a + .37, y, y + .8, "#6e5341", out=.065, near=.03) for a in (3.94, 4.5) for y in (1.1, 2.1))]
    p["blocks"] += b + _sash(middle, 6.2, 1.1, 1.35, 2.95)
    return p


def mostowa22(p):
    """The same white house with casement windows; no broad panes in brown frames."""
    p = copy.deepcopy(p)
    p["blocks"] = [b for b in p["blocks"] if not (b.get("shape") == "panel" and (b["rect_m"][1] < .3 or -.3 < b["rect_m"][2] and b["rect_m"][3] < .1) and b["from_m"] > 1)]
    left = ((0, 16.1), (0, 0))
    b = [c for s, w, y0, y1 in ((3.6, 1.15, 1.4, 2.9), (8.0, 1.15, 1.4, 2.9), (12.6, 1.1, 1.4, 2.8), (3.6, 1.15, 4.9, 6.4), (8.0, 1.15, 4.9, 6.4)) for c in _sash(left, s, w, y0, y1)]
    p["blocks"] += b + _sash(F, 1.9, 1.15, 1.45, 2.85) + _sash(F, 7.6, 1.15, 1.45, 2.75) + [on(F, 4.3, 5.5, .82, 2.95, "#d9d2c2", out=.03), on(F, 4.4, 5.4, .82, 2.85, "#5b4334", out=.05)]
    return p


def zabia(p):
    """The end wall in plain plaster with its two windows, without the painting, the awnings, the blue window and the shelter in the yard of our time."""
    p = copy.deepcopy(p)
    p["blocks"] = [b for b in p["blocks"] if "rect_m" not in b or b["rect_m"][0] < 35.3 and b["color"] not in ("#c9a066", "#3f6ea0") and not (b["rect_m"][2] > 10 and b["to_m"] > .2)
                   and not (b["rect_m"][0] > 26.5 and b["rect_m"][1] < 27.5 and b["to_m"] < 2.4 and b["rect_m"][3] < 1)]
    end = ((35.4, 0), (35.4, 6.8))
    p["blocks"] += _sash(end, 1.46, 1.0, 4.94, 6.5) + _sash(end, 2.14, 1.3, 1.8, 3.1)
    return p


def ulanow17(p):
    """Block E1 of the aerial photograph: long and low under one gable roof over the whole plan, without today's tall wing. Bays like those of the lost blocks."""
    p = copy.deepcopy(p)
    width, depth, wall = 25.5, 11.8, "#d8c9a8"
    p.update(square=True, eave_m=3.6, plinth_m=.4, storeys=[], front={"doors": []}, chimneys=[], blocks=[], colors=dict(p["colors"], wall=wall, side=wall, trim=wall, gable=wall, roof="#8d8a84", plinth="#8f8b84"))
    p["roof"] = dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", rect_m=[0, width, 0, depth], ridge_m=6.4)])
    p.pop("quiet_sides", None)
    p["facades"], p["blank"] = {side: dict(plain=True) for side in ("front", "right", "back", "left")}, ["right", "back", "left"]
    line, back, right, left = F, ((width, depth), (0, depth)), ((width, 0), (width, depth)), ((0, depth), (0, 0))
    places = [width * (k + .5) / 7 for k in range(7)]
    b = [c for k, t in enumerate(places) if k != 3 for c in _sash(line, t, 1.1, .95, 2.7)] + [c for t in places for c in _sash(back, t, 1.1, .95, 2.7)] + [c for side in (left, right) for t in (3.4, 8.4) for c in _sash(side, t, 1.1, .95, 2.7)]
    p["blocks"] = b + [on(line, places[3] - .75, places[3] + .75, .1, 2.75, "#cbbf9f", out=.03), on(line, places[3] - .6, places[3] + .6, .1, 2.6, "#5b4334", out=.05)]
    return p


def bare(entry, plan, frame):
    """A house of after the war, shown in white, keeps nothing that lies loose about it today: plants, fences, stacks of wood. What is joined to its walls stays: a
    porch, its posts, a stair. Bleached like the house, the rest looked like boulders."""
    blocks = entry["params"].get("blocks") or []
    f = frame(plan, entry)
    house = Polygon([((x - f.o[0]) * f.t[0] + (y - f.o[1]) * f.t[1], (x - f.o[0]) * f.n[0] + (y - f.o[1]) * f.n[1]) for x, y in plan.exterior.coords]).buffer(.12)
    left = [b for b in blocks if b.get("shape") not in ("bush", "cone")]
    cube = lambda b: (b["rect_m"][0], b["rect_m"][2], b["from_m"], b["rect_m"][1], b["rect_m"][3], b["to_m"])  # noqa: E731
    kept, new = [], [b for b in left if "rect_m" not in b or house.intersects(box(b["rect_m"][0], b["rect_m"][2], b["rect_m"][1], b["rect_m"][3]))]
    left = [b for b in left if not any(b is q for q in new)]
    while new:
        kept += new
        cubes = [cube(q) for q in new if "rect_m" in q]
        new = [b for b in left if any(all(c[k] <= q[k + 3] + .1 and q[k] <= c[k + 3] + .1 for k in range(3)) for c in [cube(b)] for q in cubes)]
        ids = {id(b) for b in new}
        left = [b for b in left if id(b) not in ids]
    ids = {id(b) for b in kept}
    return dict(entry, params=dict(entry["params"], blocks=[b for b in blocks if id(b) in ids])) if len(kept) < len(blocks) else entry


# A roof of this plan stood in 1944, but the house that stands there today looks a generation or two younger: shown in white, without its garden
RESTYLED = {"246273172",                                       # Legionów 7: 1970 to 1988
            "440042674", "440050081", "440236484", "439610256", "245471694", "440039839", "247407872", "247029926", "247159932", "243388938"}   # the same, by the ages of their entries


_KNOWN = "The old view keeps the house as today's picture shows it, without what was added after the war: {} "
BEFORE = {
    "430333953": (ulanow17, "Koszary, ul. 1 Pułku Ułanów Krechowieckich 17", "The old view shows the block as the aerial photograph of 30 October 1944 has it (block E1 of the survey of the barracks, and a second reading of the same roofs): 25 by 12 m, three to five metres "
                  "high, one long roof. Eave, windows and the door are guesses after the other lost blocks; the three-storey wing and the wide windows of today are left out. "),
    "250105360": (zygmuntowska12a, None, _KNOWN.format("one roof of the same old sheet over both halves, without the roof windows.")),
    "440236339": (zabia, None, _KNOWN.format("the end wall in plain plaster, without the great painting; its windows with bars are guesses.")),
    "245867436": (wojska29a, None, _KNOWN.format("an old boarded door and casement windows in the place of the glazed entrance and the shop windows; their number and division are guesses.")),
    "245475058": (mostowa22, None, _KNOWN.format("casement windows with bars on both sides of the corner; their number and division follow today's openings and are guesses.")),
    "244949359": (maja41, None, _KNOWN.format("casement windows with bars like those of its neighbours in the place of broad panes; their number and division are guesses.")),
}
