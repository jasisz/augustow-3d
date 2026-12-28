"""Houses of after the war, and new fronts on old houses, kept out of the old view.

A roof on the aerial photographs of 1944 proves that a house stood there, not that it is the house of today. heritage/dates-powojenne.json says for each building
in doubt which of the two it is; tools/dates.py never lets a roof of 1944 outrank a house judged modern without such an entry, and tools/nowe_w_dawnym.py looks for
what slips through. Here are the older forms of the houses that did stand but are refaced today. Plan, place and height come from today's house or from the shadow of
1944; windows, doors, plaster and roofing follow the neighbours and are guesses."""
import copy
import json
from pathlib import Path

import drewniane
from dawne_fronty import F, _sash
from schematy11 import on

# In the heritage list only by an address or a group that they share: a hostel at the number of the garrison church, the open altar of the new rotunda.
NOT_LISTED = {"245272610", "1354930485"}
ROOFS = {"245272623": "#8d8a84"}                                    # barracks block S2 without a model: grey like the others for the blue sheet of today
WOOD, SASH, STONE = "#5b4334", "#ece6d6", "#8c877c"


def later():
    """The houses that the review found to be of after the war."""
    rows = json.loads((Path(__file__).resolve().parents[1] / "heritage/dates-powojenne.json").read_text())
    return {way for way, r in rows.items() if (r["built"][0] or 0) >= 1945}


def _door(line, t, wide=1.15, high=2.5, trim="#e4dcc8", low=.15):
    """A boarded double door in a plain surround."""
    return [on(line, t - wide / 2 - .1, t + wide / 2 + .1, low, high + .12, trim, out=.03), on(line, t - wide / 2, t + wide / 2, low, high, WOOD, out=.05),
            on(line, t - .02, t + .02, low + .05, high - .05, "#3f2f25", out=.065, near=.03)]


def masonry(front_at, rect, eave, ridge, wall, roof, floors, front, doors=(), sides=(), back=(), chimneys=(), trim="#e4dcc8", band=None, kind="gable", blind=(), attic=True, high=2.5):
    """A plastered town house before the war: rows of casements at `front` metres on each floor, panelled doors, a cornice and one roof along the street."""
    t0, t1, d0, d1 = rect
    w, d = t1 - t0, d1 - d0
    lines = dict(front=((t0, d0), (t1, d0)), right=((t1, d0), (t1, d1)), back=((t1, d1), (t0, d1)), left=((t0, d1), (t0, d0)))
    b = []
    for n, (low, top) in enumerate(floors):
        for side, places in (("front", front), ("left", sides), ("right", sides), ("back", back)):
            if side in blind:
                continue
            for t in places:
                if side == "front" and n == 0 and any(abs(t - q) < 1.25 for q in doors):
                    continue
                b += [on(lines[side], t - .63, t + .63, low - .12, top + .1, trim, out=.03)] + _sash(lines[side], t, 1.05, low, top, SASH)
    for t in doors:
        b += _door(lines["front"], t, high=high, trim=trim) + [dict(rect_m=[t0 + t - .85, t0 + t + .85, d0 - .75, d0], from_m=-.2, to_m=.15, color=STONE, top=STONE)]
    if attic and kind == "gable" and ridge - eave > 2.4:
        b += [c for side in ("left", "right") if side not in blind for c in _sash(lines[side], d / 2, .75, eave + .45, eave + 1.5, SASH)]
    if band:
        b.append(on(lines["front"], 0, w, band, band + .16, trim, out=.07))
    b.append(on(lines["front"], 0, w, eave - .42, eave - .16, trim, out=.1))
    b += [dict(rect_m=[t0 + t - .35, t0 + t + .35, d0 + e - .3, d0 + e + .3], from_m=eave, to_m=ridge + .85, color="#9c5f4a", top="#5f463b", pattern="brick") for t, e in chimneys]
    return dict(front_at=front_at, base_m=.1, sills_m=[1.0], outline_m=[list(rect)], stacks=[], blocks=b, bodies=[dict(rect_m=list(rect), height_m=eave, plinth_m=.45, color=wall)],
                roofs=[dict(rect_m=list(rect), kind=kind, ridge="parallel", eave_m=eave, ridge_m=ridge, overhang_m=.35, color=roof, gable=wall, **(dict(verge_m=.12) if kind == "gable" else {}))],
                colors=dict(wall=wall, roof=roof, trim=trim, frame=SASH, glass="#4d575c", sheet=roof, base=STONE, plinth=STONE, accent=trim, door=WOOD, rail="#34302e", side=wall, gable=wall))


SLATE, TILE, SHEET = "#6f6a63", "#8a5444", "#7a7d7c"
TWO = ((.95, 2.65), (4.2, 5.8))


def maja5(p):
    return masonry(p["front_at"], (0, 11.8, 0, 11.4), 6.7, 10.2, "#d8cbb0", TILE, TWO, (1.5, 3.7, 5.9, 8.1, 10.3), doors=(5.9,), back=(2.2, 5.9, 9.6), chimneys=((3.7, 5.7), (8.6, 5.7)), band=3.5, blind=("left",))


def maja15(p):
    """One floor, as the short shadow of 1944 has it, and a low range in the yard."""
    q = masonry(p["front_at"], (0, 8.3, 0, 9.2), 3.4, 6.6, "#d9c48e", SHEET, ((1.0, 2.5),), (1.5, 4.15, 6.8), doors=(4.15,), sides=(2.6, 6.4), chimneys=((5.6, 4.6),), high=2.45)
    q["outline_m"].append([0, 5.2, 9.2, 15.7])
    q["bodies"].append(dict(rect_m=[0, 5.2, 9.2, 15.7], height_m=2.4, plinth_m=.2, color="#9a6c56", pattern="brick"))
    q["roofs"].append(dict(rect_m=[0, 5.2, 8.6, 15.7], kind="gable", ridge="perpendicular", eave_m=2.4, ridge_m=4.1, overhang_m=.2, color=SHEET, gable="#9a6c56", verge_m=[0.0, .15]))
    return q


def maja40(p):
    return masonry(p["front_at"], (0, 12, 0, 11.6), 6.5, 9.6, "#c8a47f", "#6b5b52", TWO, (1.8, 4.5, 7.4, 10.1), doors=(1.8,), sides=(3.0, 8.4), back=(2.4, 6.0, 9.6), chimneys=((6.0, 5.8),), band=3.4)


def wojska13(p):
    return masonry(p["front_at"], (0, 13.7, 0, 12.6), 7.1, 10.8, "#cdbd98", TILE, ((1.05, 2.8), (4.5, 6.15)), (1.3, 3.5, 5.7, 7.95, 10.2, 12.4), doors=(7.95,), sides=(3.2, 9.4), back=(2.6, 6.8, 11.0),
                   chimneys=((4.6, 6.3), (9.8, 6.3)), band=3.8)


def wojska33(p):
    return masonry(p["front_at"], (0, 11, 0, 7.9), 4.0, 7.7, "#ddd2ba", TILE, ((1.2, 2.8),), (1.6, 3.6, 5.5, 7.4, 9.4), doors=(5.5,), sides=(2.2, 5.7), back=(2.2, 5.5, 8.8), chimneys=((4.2, 4.0),))


def mlynska11(p):
    """The house at the street; its long rear wing is not there in 1944."""
    return masonry(p["front_at"], (.3, 12.5, 0, 13.2), 7.6, 10.8, "#d6ccb4", SLATE, ((1.2, 2.9), (4.7, 6.3)), (1.2, 3.2, 5.2, 7.1, 9.1, 11.1), doors=(1.2, 11.1), sides=(3.3, 9.9), back=(2.2, 6.1, 10.0), chimneys=((4.2, 6.6), (8.2, 6.6)), band=3.9)


def mlynska2(p):
    return masonry(p["front_at"], (.3, 10, 0, 9.1), 4.1, 7.6, "#d9d2c1", TILE, ((1.2, 2.75),), (1.4, 3.2, 4.85, 6.5, 8.3), doors=(4.85,), sides=(2.6, 6.5), back=(2.0, 4.8), chimneys=((6.1, 4.5),))


def koscielna2(p):
    return masonry(p["front_at"], (.3, 12.3, 0, 12.7), 7.6, 11.4, "#dcd3bf", TILE, ((1.1, 2.8), (4.7, 6.3)), (1.4, 3.6, 6.0, 8.4, 10.6), doors=(6.0,), sides=(3.2, 9.5), back=(2.4, 6.0, 9.6), chimneys=((3.6, 6.3), (8.6, 6.3)), band=3.9)


def komunalna3(p):
    """One long low block with a gate in its middle, like the lost blocks of the barracks."""
    bays = tuple(55.3 * (k + .5) / 18 for k in range(18))
    q = masonry(p["front_at"], (0, 55.3, 3.1, 19.1), 3.7, 7.4, "#d8c9a8", "#8d8a84", ((1.0, 2.7),), bays, doors=(bays[4], bays[13]), sides=(3.5, 8.0, 12.5), back=bays, chimneys=((13.8, 8.0), (41.5, 8.0)), trim="#cbbf9f", attic=False)
    return q


def _cut(p, keep, **more):
    p = copy.deepcopy(p)
    p["blocks"] = [b for b in p.get("blocks", []) if keep(b)]
    p.update(more)
    return p


def rynek30(p):
    """The two houses without the glazed dormer and the boarded loggia in their roofs."""
    p = _cut(p, lambda b: b["to_m"] <= 8.25)
    p["colors"] = dict(p["colors"], roof=TILE, sheet=TILE)
    p["roofs"] = [dict(r, ridge_m=eave + 3.3) for r, eave in zip(p["roofs"], (7.9, 8.2))]
    p["blocks"] += [dict(rect_m=[t - .4, t + .4, 6.1, 6.7], from_m=8.0, to_m=12.3, color="#9c5f4a", top="#5f463b", pattern="brick") for t in (3.4, 10.7)]
    return p


def rynek29(p):
    """The corner house without the two dormers and their railings."""
    p = _cut(p, lambda b: b["from_m"] < 7.85 or b["rect_m"][3] > 6.1)
    p["colors"] = dict(p["colors"], roof=TILE)
    return p


def wojska26(p):
    """No boarded attic room with its wide pane, no rail before the house."""
    p = _cut(p, lambda b: not (b["to_m"] > 4.4 and b.get("rect_m", [9])[0] < 7.7 and b["rect_m"][3] < 1) and not (b.get("rect_m", [0, 0, 0, 0])[3] < -3))
    p["front"] = dict(p["front"], gables=[])
    p["storeys"] = [dict(sill_m=1.2, height_m=1.6, width_m=1.05, bays_t_m=[1.6, 3.7, 8.2])]
    p["colors"] = dict(p["colors"], door=WOOD, gable=p["colors"]["wall"])
    return p


def zygmuntowska8(p):
    """The brick house before its attic room was built."""
    p = _cut(p, lambda b: b["to_m"] <= 3.4)
    p["storeys"] = [dict(sill_m=1.3, height_m=1.5, width_m=1.1, bays_t_m=[1.6, 3.4, 10.1])]
    p["colors"] = dict(p["colors"], door=WOOD, roof=TILE)
    return p


def zygmuntowska23(p):
    """Two casements in the bay for the one wide pane."""
    p = _cut(p, lambda b: b["color"] != "#7d8a90")
    line = ((4.4, -.1), (8.2, -.1))
    p["blocks"] += _sash(line, 1.15, 1.0, 1.15, 2.6, SASH) + _sash(line, 2.65, 1.0, 1.15, 2.6, SASH)
    return p


def wojska1(p):
    """No strip of glass in the roof; an iron rail for the green one."""
    p = _cut(p, lambda b: b["to_m"] < 8.3)
    p["colors"] = dict(p["colors"], rail="#34302e")
    return p


def wojska9(p):
    """Two ordinary windows for each broad shop pane, one in the middle of the gable for the three openings, no balcony."""
    p = copy.deepcopy(p)
    p["storeys"] = [dict(p["storeys"][0], width_m=1.1, bays_t_m=[3.4, 5.2, 7.2, 9.0])]
    gable = dict(p["front"]["gables"][0], openings=[dict(width_m=1.0, height_m=1.5, sill_m=4.6, offset_m=k) for k in (-.9, .9)])
    p["front"] = dict(p["front"], balconies=[], gables=[gable])
    p["blocks"] = [dict(b, top=SLATE) if b.get("shape") == "gable" and b.get("top") == p["colors"]["roof"] else b for b in p.get("blocks") or []]
    p["colors"] = dict(p["colors"], roof=SLATE)
    return p


def wybickiego6(p):
    """The long timber house before it was left empty: casements for the boarded openings and for the painted wall."""
    p = _cut(p, lambda b: b["color"] == "#93734a")
    p["blocks"] += [c for t in (2.3, 5.0, 11.4, 13.7) for c in _sash(F, t, 1.1, 1.05, 2.5, SASH)] + _door(F, 8.4, 1.1, 2.4, "#684f36")
    return p


def zlota14(left):
    """One low timber house over both halves of the pair."""
    def form(p):
        rect = [0, 7.1, 1.0, 9.2] if left else [.2, 6.4, 1.0, 9.0]
        q = drewniane.old("247159925", dict(front_at=p["front_at"], roofs=[dict(kind="gable", ridge="parallel", rect_m=rect, eave_m=3.2, ridge_m=7.2)]))
        inner = "right" if left else "left"
        q["roofs"][0]["verge_m"] = [.3, 0.0] if left else [0.0, .3]
        q["stacks"] = [s for s in q["stacks"] if s["side"] != inner]
        wall = rect[1] if left else rect[0]
        q["blocks"] = [b for b in q["blocks"] if "rect_m" not in b or abs(sum(b["rect_m"][:2]) / 2 - wall) > .3]
        return q
    return form


def slim(p):
    """Two narrow casements for each broad pane, one for a middling one."""
    p = copy.deepcopy(p)
    p["storeys"] = [dict(s, width_m=round(s["width_m"] * .5, 2), bays_t_m=[round(t + k * s["width_m"] * .34, 2) for t in s["bays_t_m"] for k in (-1, 1)]) if s["width_m"] >= 1.7 else
                    dict(s, width_m=1.15) if s["width_m"] > 1.3 else s for s in p["storeys"]]
    return p


def maja1(p):
    """The roof of 1944 runs on over nos 1, 3 and 5: a gable along the street for the flat green one."""
    p = slim(p)
    p.update(eave_m=7.0, roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=10.4)]), colors=dict(p["colors"], roof=TILE))
    p["storeys"][1].update(sill_m=4.55, height_m=1.6)
    return p


def koscielna4(p):
    return masonry(p["front_at"], (0, 12.1, 0, 12.8), 7.6, 11.4, "#d8cfba", SLATE, ((1.1, 2.8), (4.7, 6.3)), (1.4, 3.7, 6.05, 8.4, 10.7), doors=(10.7,), sides=(3.2, 9.6), back=(2.4, 6.0, 9.6), chimneys=((3.6, 6.4), (8.6, 6.4)), band=3.9)


def sienkiewicza10(p):
    """The two floors with the raised middle as measured, but bare boards, one kind of casement in every place and old sheet; no number plate."""
    text = json.dumps(p)
    for new, then in (("#cfcdc8", "#87775f"), ("#7a4a45", "#6a6256"), ("#4a3634", SASH), ("#f0efeb", SASH), ("#6b4340", SASH), ("#7f8a8c", "#5b5046")):
        text = text.replace(new, then)
    p = json.loads(text)
    front = lambda b: "rect_m" in b and b.get("shape") is None and b["rect_m"][3] < 1.35 and .9 < b["from_m"] and b["to_m"] < 6.4 and b["color"] in (SASH, "#4a555b")  # noqa: E731
    p["blocks"], p["lettering"] = [b for b in p["blocks"] if not front(b)], []
    low, up = ((0, .5), (15, .5)), ((0, 1.3), (15, 1.3))
    p["blocks"] += [c for t in (2.2, 5.4, 9.5, 12.8) for c in _sash(low, t, 1.05, 1.3, 2.85, SASH)] + [c for t in (5.75, 7.4, 9.05) for c in _sash(low, t, .95, 4.7, 6.1, SASH)]
    p["blocks"] += [c for t in (2.1, 3.3, 11.6, 12.8) for c in _sash(up, t, .95, 4.95, 6.2, SASH)]
    return p


def lesnicy(p):
    """The foresters' houses under old sheet for the green tile pattern."""
    return json.loads(json.dumps(p).replace("#3b6750", "#6a6256"))


_SEEN = "The old view shows an older front than today's: {} Windows, doors, plaster and roofing follow the neighbours and are guesses. Today: "
_ROOF = "the photographs of October 1944 show a gabled roof along the street on this plan, its lit half and a long shadow. "
BEFORE = {
    "244948451": (maja5, "Dom, ul. 3 Maja 5", _SEEN.format(_ROOF + "The shop panes, the stone facing and the flat roof are left out; the height is worked out from the shadow.")),
    "244949317": (maja15, "Dom, ul. 3 Maja 15", _SEEN.format(_ROOF + "The shadow is so short that the house had one floor; the upper floor and the flat roof came later. A low range stood in the yard.")),
    "245150838": (maja40, "Dom, ul. 3 Maja 40", _SEEN.format(_ROOF + "The shop windows are left out.")),
    "245869187": (wojska13, "Dom, ul. Wojska Polskiego 13", _SEEN.format("the heritage list has a house of the end of the 19th century here, and in 1944 a roof like that of number 11 beside it stood on this plan. The black house with balconies of today has nothing of it; the old one is drawn after number 11.")),
    "245867438": (wojska33, None, _SEEN.format("no attic room with a balcony, narrower windows.")),
    "245882889": (mlynska11, "Dom, ul. Młyńska 11", _SEEN.format("a big gabled roof stood on the body at the street in 1944, nothing on the long wing behind it.")),
    "245882903": (mlynska2, None, _SEEN.format("no glazed shop entrance and no broad steps.")),
    "244877277": (koscielna2, "Dom, ul. Kościelna 2", _SEEN.format("no blue foot and frames, no shop panes and no glazed annexe.")),
    "245272648": (komunalna3, "Koszary, blok M3, ul. Komunalna 3", _SEEN.format("block M3 of the barracks on the photographs of October 1944, long and low; the workshop of light brick on its plan was built or rebuilt after the war. The depth is a guess.")),
    "244872037": (rynek30, None, _SEEN.format("no glazed dormer and no loggia in the roofs, tiles for the dark sheet.")),
    "244872038": (rynek29, None, _SEEN.format("no dormers with French windows, tiles for the dark sheet.")),
    "245867642": (wojska26, None, _SEEN.format("no boarded attic room, a boarded door.")),
    "250105362": (zygmuntowska8, None, _SEEN.format("no attic room and no hood over the front.")),
    "250105366": (zygmuntowska23, None, _SEEN.format("two casements in the bay for one wide pane.")),
    "245870353": (wojska1, None, _SEEN.format("no strip of glass in the roof, an iron rail.")),
    "245870128": (wojska9, "Dom, ul. Wojska Polskiego 9", _SEEN.format("no shop panes and no balcony, a lighter roof.")),
    "246131085": (wybickiego6, "Dom drewniany, ul. Wybickiego 6", _SEEN.format("casements for the boarded openings, no painting on the wall.")),
    "247159925": (zlota14(True), "Stary dom drewniany, ul. Złota 14", _SEEN.format("in 1944 a broken roof with a long shadow lies on this pair; a low timber house by type for the pair rebuilt since.")),
    "247159932": (zlota14(False), "Stary dom drewniany, ul. Złota 14A", _SEEN.format("in 1944 a broken roof with a long shadow lies on this pair; a low timber house by type for the pair rebuilt since.")),
    "244948453": (maja1, None, _SEEN.format("the photographs of October 1944 show one gabled roof running over nos 1, 3 and 5.")),
    "244948454": (slim, None, _SEEN.format("narrower windows on the ground floor.")),
    "244949320": (slim, None, _SEEN.format("pairs of narrow windows for the shop panes.")),
    "244872035": (slim, None, _SEEN.format("a pair of narrow windows for the broad pane.")),
    "245868881": (slim, None, _SEEN.format("pairs of narrow windows for the broad panes.")),
    "244877279": (koscielna4, "Dom, ul. Kościelna 4", _SEEN.format("in 1944 the walls of a big house without its roof stood on this plan; the three low floors of today come from its rebuilding.")),
    "245895959": (sienkiewicza10, None, _SEEN.format("its tall body fits the great shadow of 1944. The raised middle and the upper floor that steps back are measured on today's house, which has the form of a timber house of the 1930s; "
                                                    "the mixed windows of several ages are drawn alike, and boards and sheet are old ones.")),
    "440039646": (lesnicy, None, _SEEN.format("the roof of 1944 lies on this plan; old sheet for the green tile pattern.")),
    "440039874": (lesnicy, None, _SEEN.format("the roof of 1944 lies on this plan; old sheet for the green tile pattern.")),
}
