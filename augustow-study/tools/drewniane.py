"""Timber houses that stand in newer skins (siding, plaster, new tiles) as they may have looked before they were rebuilt.

Plan, eaves, ridge and roof form are those measured on the house of today. The dress follows the ordinary Augustow timber house: boards with
corner strips, small many-paned windows with shutters, a porch where one shows today, shingles, old sheet or tiles, one brick chimney.
It is a reconstruction by type and marked so; a photograph of the house itself, once found, takes its place.
"""
import json
import random
from pathlib import Path

import rysunki63

WAYS = {  # rebuilt, by looks: the low broad body, the roof form or the rhythm of windows of an old timber house still shows
    "Rajgrodzka": "439609631 439610472 439609757 439610469 439610335 439609662 439609799 440236223 440237156 440237080 440237023 440236990 440237145 440236535",
    "Kopernika": "250098914 250098894 250101916 250101913 250101334 250101333 250101907 250101911",
    "Mlynska": "245882882 245882917 245882926 245889961 245889945",
    "Koscielna, ks. Skorupki, Hoza": "244877273 244877266 244877269 244878319 244878316 244878766 244878773 245772715 245772716",
    "Partyzantow, Kasztanowa, Dabrowskiego, Wiejska": "247403631 247403653 247403639 247404173 247404171 247404170 247402154 247402142 247403348 247403346 "
                                                      "244223892 244140806 244141260 252113644 252113629 252113648 252113651 252113638",
    "Nowomiejska": "247011739 247013876 247011738 247013849 247013837 247013884 247013792 247013801 247013780 247016046 247014226 247016054 244266864 247017182 247017186 "
                   "247029923 247017969 247029922 247017970 247029916 247029929",
    "Mlodosci, Wilcza, Sosnowa": "439567047 377719014 377721083 377721071 377720977 247405539 247405526 247405524 247405540"}
LOOK = json.loads((Path(__file__).resolve().parents[1] / "heritage/old-by-look.json").read_text())
REBUILT = {way for row in WAYS.values() for way in row.split()} | set(LOOK["rebuilt"])
# Close to their old state today: they stand in the old view in today's colours.
STILL = set("439594717 244878099 440237082 247158796 252113623 439610023 439610193 440236873 440237178 440237325 252115459 440237115 439610454 250098897 245889948 245889941 247405253 440237496 440236251 440236386 440236307 440236258 440237077 440236498 440236963 440237373 440236756 440236234 1192609974 440237599 440236957 440237205 440236205 440236454 440522073 439594785 439594687 439595278 1106006247 440236948 440237441 440236911 440236316 440237183 237779527 237779544 237779766 1107489751 439594914 439594671 439594872 439594857 439595282 439594686 440236230 440236578 440236347 440236620 440236508 440237094 439594839 439594850 439595226 439594884 439594709 439594772 439595232 439595299 439594685 439594695 439594663 439594748 439594728 439594672 439595269 439595267".split())
# Old in form, but the aerial photograph of 1944 shows open ground in their place: the photograph is surer than the look.
OPEN_1944 = {"439594748", "439595267", "439594914", "440237183", "439594663",      # Limanowskiego 6 and 36, Proletariacka 10, Waryńskiego 61, Lelewela 3
             "247402155", "247403346", "247403348", "377721071", "440236230", "440236347", "440236508", "440236620", "440237094", "440522073"}      # Kasztanowa 10, 37 and 26, Wilcza 25, Myśliwska 1, 7, 12, 10 and 13, the one by Bystra 38
CHERRY = "439609698"                                               # Rajgrodzka 73, seen between its cherry trees in 2012

WALLS = ["#7a6a55", "#6c5b48", "#87775f", "#71614f", "#7d4a35", "#9c773f", "#66593f"]
ROOFS = ["#6a6256", "#5b554c", "#8d9694", "#8f5240", "#6a6256"]
SHUTTERS = ["#4f6b52", "#4b6475", "#e2ddcd", "#5b3f2c", "#6f7d58"]
GLASS, FRAME = "#46525a", "#ece6d6"
NOTE = ("Reconstruction by type, not from a picture of this house: today's house keeps the body of an old timber house under a newer skin. Plan, eaves, ridge and roof form are measured today; "
        "boards, small windows, shutters, porch and roofing follow the old timber houses that still stand in the town. ")
CHERRY_NOTE = ("The house as Street View of July 2012 shows it between fruit trees (looked at, not copied): rust-red boards on a stone foot, white windows, a great half-hipped roof of old seamed sheet, "
               "broad stone steps in the middle. The later roof window is left out; the half behind the trees, the canopy and the rear are estimates. ")


def _main(p):
    """The main roof of today's house: its rectangle, kind, direction, eaves and ridge."""
    parts = p.get("roofs") or [dict(q, eave_m=q.get("eave_m", p.get("eave_m"))) for q in (p.get("roof") or {}).get("parts", []) if "rect_m" in q]
    parts = [q for q in parts if q.get("kind") in ("gable", "half_hip", "hip")]
    if not parts:
        rect, eave = p["bodies"][0]["rect_m"], p["bodies"][0]["height_m"]
        along = rect[1] - rect[0] >= .75 * (rect[3] - rect[2])
        return list(rect), "gable", along, eave, eave + .42 * min((rect[3] - rect[2]) if along else (rect[1] - rect[0]), 9)
    first = max(parts, key=lambda q: (q["rect_m"][1] - q["rect_m"][0]) * (q["rect_m"][3] - q["rect_m"][2]))
    along, rect = first.get("ridge", "parallel") == "parallel", list(first["rect_m"])
    for q in parts:                                                # a roof cut in three by a newer dormer is one again
        if along and q.get("ridge", "parallel") == "parallel" and abs(q["ridge_m"] - first["ridge_m"]) < .25:
            rect[0], rect[1] = min(rect[0], q["rect_m"][0]), max(rect[1], q["rect_m"][1])
    return rect, first["kind"], along, float(first["eave_m"]), float(first["ridge_m"])


def old(way, p):
    pick = random.Random(int(way))
    cherry = way == CHERRY
    (t0, t1, d0, d1), kind, along, eave, ridge = rysunki63.MAIN.get(way) or _main(p)
    eave = min(eave, 3.9)
    span = (d1 - d0) if along else (t1 - t0)
    ridge = min(ridge, eave + .56 * span)
    wide, deep = t1 - t0, d1 - d0
    wall, roof, shutter = (pick.choice(q) for q in (WALLS, ROOFS, SHUTTERS))
    if cherry:
        wall, roof, shutter = "#a56a50", "#98a2a2", None
    trim = FRAME if pick.random() < .55 or cherry else wall
    timber, plinth = dict(pattern="timber"), .45
    bodies = [dict(rect_m=[t0, t1, d0, d1], height_m=eave, plinth_m=plinth, color=wall, **timber)]
    roofs = [dict(rect_m=[t0, t1, d0, d1], kind=kind, ridge="parallel" if along else "perpendicular", eave_m=eave, ridge_m=ridge, overhang_m=.45, color=roof, gable=wall,
                  pattern="timber_upright", **(dict(verge_m=.3) if kind == "gable" else dict(hip_from=.58) if kind == "half_hip" else {}))]
    outline, blocks, stacks, porch = [[t0, t1, d0, d1]], [], [], None
    for rect in p.get("outline_m") or []:
        a, b, c, e = rect
        if e <= d0 + .4 and cherry:
            continue
        if e <= d0 + .4 and b - a < .6 * wide and e - c > .9:
            porch = [max(a, t0 + .3), min(b, t1 - .3), c, d0]
        elif c >= d1 - .4 and e - c > 1.2:                         # a lower wing in the yard
            a, b = max(a, t0), min(b, t1)
            if b - a < 1.5:
                continue
            high = min(2.7, eave - .3)
            outline.append([a, b, d1, e])
            bodies.append(dict(rect_m=[a, b, d1, e], height_m=high, plinth_m=.3, color=wall, pattern="timber_upright"))
            roofs.append(dict(rect_m=[a, b, d1 - 1.2, e], kind="gable", ridge="perpendicular", eave_m=high, ridge_m=min(high + .38 * (b - a), ridge - .6), overhang_m=.25, color=roof, gable=wall,
                              verge_m=[0.0, .2], pattern="timber_upright"))
    look = dict(kind="window", levels=[0], sill_m=1.0, height_m=1.3, width_m=.9, surround=True)

    def pane(t, side="front", half=.45, low=1.0, high=2.3, mullions=True):
        """Glazing bars: one upright and two across, proud of the pane."""
        for x0, x1, y0, y1 in ((t - .025, t + .025, low, high), *((t - half, t + half, low + (high - low) * k / 3 - .02, low + (high - low) * k / 3 + .02) for k in (1, 2))):
            rect = dict(front=[x0, x1, d0 - .17, d0 - .1], back=[x0, x1, d1 + .1, d1 + .17], left=[t0 - .17, t0 - .1, x0, x1], right=[t1 + .1, t1 + .17, x0, x1])[side]
            blocks.append(dict(rect_m=rect, from_m=y0, to_m=y1, color=FRAME, top=FRAME))

    door = (porch[0] + porch[1]) / 2 if porch else t0 + wide * (.5 if cherry or wide > 10.5 else pick.choice((.3, .7)) if wide > 7.5 else .5)
    entrance = along or porch
    count = max(1, round((wide - (1.6 if entrance else 0)) / 2.5))
    if entrance:
        left = max(1, round(count * (door - t0) / wide)) if door - t0 > 2.2 else 0
        right = max(1, count - left) if t1 - door > 2.2 else 0
        gap = (porch[1] - porch[0]) / 2 if porch else .7
        spots = [t0 + (door - gap - t0) * (2 * k + 1) / (2 * left) for k in range(left)] + [door + gap + (t1 - door - gap) * (2 * k + 1) / (2 * right) for k in range(right)]
    else:
        spots = [t0 + wide * (2 * k + 1) / (2 * count) for k in range(count)]
    for t in spots:
        stacks.append(dict(look, side="front", at_m=t))
        pane(t)
        if shutter and all(abs(t - s) > 1.75 for s in spots if s != t) and t - 1.0 > t0 and t + 1.0 < t1 and (not entrance or abs(t - door) > (gap + 1.0)):
            for s in (-1, 1):
                x = t + s * .76
                blocks.append(dict(rect_m=[x - .2, x + .2, d0 - .07, d0 - .005], from_m=1.0, to_m=2.3, color=shutter, top=shutter))
    for side, lo, hi in (("left", d0, d1), ("right", d0, d1)):
        for k in range(2 if deep > 6 else 1):
            at = lo + deep * (k + 1) / (3 if deep > 6 else 2)
            stacks.append(dict(look, side=side, at_m=at))
            pane(at, side)
    rear = [t0 + wide * k / 4 for k in (1, 3)]
    stacks += [dict(look, side="back", at_m=t) for t in rear if not any(a - .6 < t < b + .6 for a, b, c, _ in outline[1:])]
    if kind != "hip" and ridge - eave > 2.4:                       # the attic is lit from its gables
        ends = (("left", (d0 + d1) / 2), ("right", (d0 + d1) / 2)) if along else (("front", (t0 + t1) / 2), ("back", (t0 + t1) / 2))
        for side, at in ends:
            stacks.append(dict(side=side, kind="window", at_m=at, levels=[0], sill_m=eave + .35, height_m=.95, width_m=.7, wall_m=1.5, surround=True))
    for a, c in ((t0, d0), (t1, d0), (t0, d1), (t1, d1)):          # corner boards
        blocks.append(dict(rect_m=[a - .04 if a == t0 else a - .16, a + .16 if a == t0 else a + .04, c - .04 if c == d0 else c - .16, c + .16 if c == d0 else c + .04], from_m=plinth, to_m=eave - .05, color=trim, top=trim))
    if porch:
        a, b, c, e = porch
        high, peak = min(2.6, eave - .35), min(eave + .35, 2.6 + .35 * (b - a))
        roofs.append(dict(rect_m=[a, b, c, e + 1.0], kind="gable", ridge="perpendicular", eave_m=high, ridge_m=max(peak, high + .7), overhang_m=.25, color=roof, gable=wall, verge_m=[.25, 0.0], pattern="timber_upright"))
        outline.append([a, b, c, e])
        if pick.random() < .6:                                     # a glazed veranda
            bodies.append(dict(rect_m=[a, b, c, e], height_m=high, plinth_m=.3, color=wall, pattern="timber_upright"))
            third = (b - a) / 3
            for k in (0, 2):
                stacks.append(dict(side="front", kind="window", at_m=a + third * (k + .5), levels=[0], sill_m=1.1, height_m=1.25, width_m=min(.9, third - .2), surround=True))
            stacks.append(dict(side="front", kind="door", at_m=(a + b) / 2, width_m=min(.95, third), height_m=2.0, sill_m=.35, steps=2))
        else:                                                      # an open porch on posts
            bodies.append(dict(rect_m=[a, b, c, e], height_m=.35, color="#8c877c"))
            for x in (a + .1, (a + b) / 2 - .55, (a + b) / 2 + .55, b - .1):
                blocks.append(dict(rect_m=[x - .07, x + .07, c + .05, c + .19], from_m=.35, to_m=high + .05, color=trim, top=trim))
            for x0, x1 in ((a + .1, (a + b) / 2 - .55), ((a + b) / 2 + .55, b - .1)):
                blocks.append(dict(rect_m=[x0, x1, c + .08, c + .15], from_m=.45, to_m=1.2, color=wall, top=trim, pattern="timber_upright"))
            stacks.append(dict(side="front", kind="door", at_m=(a + b) / 2, width_m=1.0, height_m=2.05, sill_m=.4, from_m=d0 - .3, steps=0))
    elif entrance:
        stacks.append(dict(side="front", kind="door", at_m=door, width_m=1.05, height_m=2.1, sill_m=.45, steps=0 if cherry else 2))
        if cherry:                                                 # broad stone steps under a little gabled roof on two posts
            for k in range(3):
                blocks.append(dict(rect_m=[door - 1.5, door + 1.5, d0 - 1.9 + .35 * k, d0], from_m=-.2, to_m=.15 + .15 * k, color="#8f8b82", top="#a19c92"))
            for s in (-1, 1):
                blocks.append(dict(rect_m=[door + s * 1.05 - .07, door + s * 1.05 + .07, d0 - 1.1, d0 - .96], from_m=.45, to_m=2.75, color=wall, top=wall))
            blocks.append(dict(shape="gable", rect_m=[door - 1.35, door + 1.35, d0 - 1.35, d0 + .1], from_m=2.75, to_m=3.5, color=wall, top=roof))
        elif pick.random() < .5:
            blocks.append(dict(shape="gable", rect_m=[door - .85, door + .85, d0 - .85, d0 + .1], from_m=2.75, to_m=3.2, color=wall, top=roof))
    middle = (t0 + wide * pick.choice((.42, .5, .58)), (d0 + d1) / 2) if along else ((t0 + t1) / 2, d0 + deep * .5)
    blocks.append(dict(rect_m=[middle[0] - .35, middle[0] + .35, middle[1] - .35, middle[1] + .35], from_m=eave, to_m=ridge + .85, color="#9c5f4a", top="#5f463b", pattern="brick"))
    return dict(front_at=p["front_at"], base_m=.1, sills_m=[1.0], outline_m=outline, bodies=bodies, roofs=roofs, stacks=stacks, blocks=blocks,
                colors=dict(wall=wall, roof=roof, trim=trim, frame=FRAME, glass=GLASS, sheet=roof, base="#8c877c", plinth="#8c877c", accent=trim, door="#4e3a2a", rail=wall, side=wall, gable=wall))


PORCH = "439609559"                                               # Rajgrodzka 57 by the chapel and the roundabout
PORCH_NOTE = ("The house as Street View of 2012 and 2017 shows it from the corner, before its roof came off (looked at, not copied): honey-brown boards, upright ones below the windows and in the gable, "
              "a steep roof half in brown and half in green sheet, a chimney on the ridge, a glazed porch in dark maroon boards right on the pavement with its door at the side. Plan from the mapped outline; "
              "eaves and ridge worked out from the door and the perspective; the right end and the rear are estimates. ")


def porch_house(p):
    honey, dark, maroon, white, brown, green = "#b27b48", "#9a6638", "#4a2c28", "#efece2", "#6b5146", "#3f7a56"
    eave, ridge, seam, t1, d0, d1 = 2.75, 7.1, 7.5, 11.0, 2.0, 9.5
    blocks, stacks = [], []

    def bar(t0, t1_, a, b, low, high, color, top=None, **more):
        blocks.append(dict(rect_m=[round(v, 3) for v in (t0, t1_, a, b)], from_m=low, to_m=high, color=color, top=top or color, **more))

    def glaze(side, at, wide, low, high, plane, across=3):
        """White frame with glazing bars over a pane."""
        spans = [(at - .02, at + .02, low, high)] if wide > .6 else []
        spans += [(at - wide / 2, at + wide / 2, low + (high - low) * k / across - .02, low + (high - low) * k / across + .02) for k in range(1, across)]
        for x0, x1, y0, y1 in spans:
            bar(*((x0, x1, plane - .17, plane - .1) if side == "front" else (plane - .17, plane - .1, x0, x1)), y0, y1, white)

    window = dict(kind="window", levels=[0], sill_m=1.0, height_m=1.35, width_m=.9, surround=True)
    for t in (1.7, 3.9, 9.8):
        stacks.append(dict(window, side="front", at_m=t))
        glaze("front", t, .9, 1.0, 2.35, d0)
    for d in (3.8, 7.5):
        stacks.append(dict(window, side="left", at_m=d))
        glaze("left", d, .9, 1.0, 2.35, 0)
        stacks.append(dict(window, side="right", at_m=d))
    stacks.append(dict(window, side="back", at_m=7.0))
    for side in ("left", "right"):
        stacks.append(dict(side=side, kind="window", at_m=5.9, levels=[0], sill_m=4.0, height_m=.95, width_m=.62, wall_m=1.5, surround=True))
    # upright boards below the sills, a ledge over them, corner strips, the white flashing at the foot of the gable
    for rect in ((-.05, t1 + .05, d0 - .05, d0), (-.05, 0, d0, d1), (t1, t1 + .05, d0, d1)):
        bar(*rect, .2, .82, dark, pattern="timber_upright")
    for rect in ((-.1, t1 + .1, d0 - .1, d0), (-.1, 0, d0, d1), (t1, t1 + .1, d0, d1)):
        bar(*rect, .82, .9, honey)
    for t in (-.04, t1 - .14):
        bar(t, t + .18, d0 - .06, d0 + .1, .9, eave - .05, dark)
    for a, b in ((-.12, 0), (t1, t1 + .12)):
        bar(a, b, d0 - .1, d1 + .1, eave - .04, eave + .05, "#d8d3c6")
    # the glazed porch on the pavement
    a, b = 5.4, 8.4
    for k in range(5):
        t = a + .36 + k * .57
        stacks.append(dict(side="front", kind="window", at_m=t, levels=[0], sill_m=.95, height_m=1.2, width_m=.46, surround=True))
        glaze("front", t, .46, .95, 2.15, 0)
    for d in (.3, 1.7):
        stacks.append(dict(side="left", kind="window", at_m=d, levels=[0], sill_m=.95, height_m=1.2, width_m=.36, surround=True))
    stacks.append(dict(side="left", kind="door", at_m=1.0, width_m=.8, height_m=1.98, sill_m=.15, steps=0))
    bar(a - .3, b + .25, -.3, 2.05, 2.35, 2.85, "#a4786a", shape="loft", axis="d", ends_m=[[a - .3, b + .25, 2.35, 2.43], [a - .3, b + .25, 2.77, 2.85]])
    # the dark lean-to behind, under green sheet
    bar(-.15, 3.2, 9.4, 11.3, 1.95, 2.6, green, shape="loft", axis="d", ends_m=[[-.15, 3.2, 2.52, 2.6], [-.15, 3.2, 1.95, 2.03]])
    bar(5.9, 6.7, 5.45, 6.05, 6.4, 7.75, "#8f4a38", "#4a5a4a", pattern="brick")
    roof = lambda x0, x1, color, verge: dict(rect_m=[x0, x1, d0, d1], kind="gable", ridge="parallel", eave_m=eave, ridge_m=ridge, overhang_m=.35, color=color, gable=dark, verge_m=verge, pattern="timber_upright")  # noqa: E731
    return dict(front_at=p["front_at"], base_m=.1, sills_m=[1.0], outline_m=[[0, t1, d0, d1], [a, b, 0, d0], [.1, 3.0, d1, 11.0]],
                bodies=[dict(rect_m=[0, t1, d0, d1], height_m=eave, plinth_m=.2, color=honey, pattern="timber"), dict(rect_m=[a, b, 0, d0], height_m=2.4, plinth_m=.1, color=maroon, pattern="timber_upright"),
                        dict(rect_m=[.1, 3.0, d1, 11.0], height_m=1.95, plinth_m=.1, color="#39302b", pattern="timber_upright")],
                roofs=[roof(0, seam, brown, [.4, 0.0]), roof(seam, t1, green, [0.0, .4])], stacks=stacks, blocks=blocks,
                colors=dict(wall=honey, roof=brown, trim=white, frame=white, glass=GLASS, sheet=brown, base="#7a5238", plinth="#7a5238", accent=white, door="#33211e", rail=dark, side=honey, gable=dark))


def _measured(p):
    return bool(p.get("bodies") or p.get("roofs") or any("rect_m" in q for q in (p.get("roof") or {}).get("parts", [])))


def dress(entry):
    """Today's entry of one of these houses becomes the old one, in place."""
    way = entry["target"].rsplit("-", 1)[1]
    if way == PORCH:
        entry.update(recipe="estate_block", params=porch_house(entry["params"]), evidence=PORCH_NOTE + "Today: " + entry["evidence"])
    elif not _measured(entry["params"]):
        return                                                     # no rectangle to build the old house on: today's form stays
    elif way in REBUILT or way == CHERRY:
        street = entry["name"].rsplit(", ", 1)[-1]
        entry.update(recipe="estate_block", name=f"Stary dom drewniany, {street}", params=old(way, entry["params"]), evidence=(CHERRY_NOTE if way == CHERRY else NOTE) + "Today: " + entry["evidence"])
