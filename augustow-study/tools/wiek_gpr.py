"""Houses of the old view settled with the aerial photographs of October 1944 and the age map of the city's revitalisation programme (heritage/wiek-gpr.json).

The dates are in heritage/dates-gpr.json. Here: which houses go, which lost roofs are the roofs of houses that still stand, and the older form of the few houses that
the common reconstruction of timber houses (drewniane.py) cannot make. The model of today stays as it is."""
import copy
import re

import drewniane
from dawne_fronty import F, _sash
from schematy11 import on

# Kept in the old view for their looks until now, but open ground on two exposures of 1944.
OPEN = {"439610023", "244877273", "245946815"}                      # Rajgrodzka 20a, Kościelna 20, Rybacka 4
# Lost roofs of the surveys of 1944 that are the roofs of houses which stand here again: the photographs lie a few metres off the map there.
SAME_ROOF = {"H165", "R10"}                                        # Ludowa 17, Zygmuntowska 54
# Lost houses that stood too near to one that is here again: moved onto their own roofs (metres east and north).
MOVED = {"B60": (-3, 4), "H089": (-7.5, 0), "R57": (-4.7, 1.5), "B78": (-3.3, 3.3), "B27": (-5, 3)}
# Seen today much as they were then: they keep their walls and roof, but not the fences, sheds and plants of today round them. New fences come from ploty.py.
PLAIN = {"439594893", "1106006247", "439594658", "439594659", "439595233", "439594709", "439594772", "439594884", "439595278", "440236756", "250091718", "247403325", "440236301"}
# A house on the canal without a model of today; the height measured there is that of the trees over it. The middle of its long side to the path.
LONG_SIDE = {"1106006277": (22.9943138, 53.8414601)}


def reread(way, evidence):
    """Sienkiewicza 8 and 10: the sentence of an earlier reading, which saw no sunlit slope there, does not hold any more."""
    return re.sub(r"On the aerial photograph of 30 October 1944 no roof stands here[^.]*\. ?", "", evidence) if way in ("245895964", "245895959") else evidence


def maja22(p):
    """Two casement windows on each floor, a boarded door and a gable roof along the street, for the panes and the flat roof of today."""
    p = copy.deepcopy(p)
    p.update(eave_m=7.7, storeys=[], front=dict(doors=[]), roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=10.6)]),
             quiet_sides=dict(levels=[dict(sill_m=1.3, height_m=1.6, width_m=1.05), dict(sill_m=4.9, height_m=1.6, width_m=1.05)], seed=2692, frame="#ece6d6"))
    b = [c for t, y in ((1.7, 4.9), (5.4, 4.9), (5.4, 1.3)) for c in _sash(F, t, 1.05, y, y + 1.6)]
    p["blocks"] = b + [on(F, 1.0, 2.3, .15, 2.75, "#f0e6d0", out=.03), on(F, 1.1, 2.2, .15, 2.6, "#5b4334", out=.05)]
    p["colors"] = dict(p["colors"], frame="#ece6d6", door="#5b4334")
    return p


def sienkiewicza10(p):
    """Bare boards and darker sheet in the place of the pale siding; no number plate."""
    p = drewniane.json.loads(drewniane.json.dumps(p).replace("#cfcdc8", "#87775f"))
    p["lettering"] = []
    return p


def koscielna8(p):
    """The brick house alone, without the newer dormers and the white wing behind it, which has no such form in 1944."""
    p = copy.deepcopy(p)
    deep = 16.4
    p["bodies"], p["outline_m"] = p["bodies"][:1], p["outline_m"][:1]
    inside = lambda r: r[0] > .2 and r[1] < 8.3 and r[2] > -2 and r[3] < deep + .2  # noqa: E731
    p["blocks"] = [b for b in p["blocks"] if "rect_m" in b and inside(b["rect_m"]) and b["to_m"] <= 4.7 and b.get("shape") not in ("bush", "cone")]
    p["blocks"].append(dict(rect_m=[3.9, 4.5, 9.7, 10.3], from_m=4.6, to_m=8.0, color="#9c5f4a", top="#5f463b", pattern="brick"))
    return p


def warynskiego23(p):
    """The left half of the timber pair without the window in its roof."""
    return dict(p, blocks=[b for b in p["blocks"] if not (b.get("shape") == "loft" and b["from_m"] > 4.5 and b["color"] in ("#4a4e52", "#8fa3b0"))])


def kilinskiego15(p):
    """The little white house of 2012 with its gable to the street: boards in the gable, rusty sheet, a brick chimney. Sashes for the planks nailed over its windows."""
    x0, x1, d0, d1 = p["outline_m"][0]
    white, boards, rust, pale = "#e9e7e0", "#d5ccb4", "#84503c", "#c9c8c2"
    line, eave, top, middle = ((0, d0), (1, d0)), 2.5, 5.3, (x0 + x1) / 2
    bar = lambda *r, low, high, color: dict(rect_m=list(r), from_m=low, to_m=high, color=color, top=color)  # noqa: E731
    blocks = [c for t, w in ((1.75, .8), (4.9, .9)) for c in _sash(line, t, w, .95, 2.05)]
    blocks += [bar(middle + .55, middle + 1.1, 4.3, 4.85, low=eave, high=top + .75, color="#a47a52"), bar(middle + .48, middle + 1.17, 4.23, 4.92, low=top + .75, high=top + .87, color="#6e6257"),
               on(line, middle - .1, middle + .1, 4.1, 4.3, "#3a3633", out=.04)]
    window = dict(kind="window", levels=[0], sill_m=.95, height_m=1.1, width_m=.85, surround=True)
    stacks = [dict(window, side="left", at_m=3.0), dict(window, side="left", at_m=6.5), dict(window, side="right", at_m=3.0), dict(side="right", kind="door", at_m=7.4, width_m=.95, height_m=1.95, sill_m=.2, steps=1)]
    return dict(front_at=p["front_at"], base_m=.1, sills_m=[1.0], outline_m=[[x0, x1, d0, d1]], bodies=[dict(rect_m=[x0, x1, d0, d1], height_m=eave, plinth_m=.2, color=white)],
                roofs=[dict(rect_m=[x0, x1, d0, d1], kind="gable", ridge="perpendicular", eave_m=eave, ridge_m=top, overhang_m=.3, color=rust, gable=boards, verge_m=.25, pattern="timber")], stacks=stacks, blocks=blocks,
                colors=dict(wall=white, roof=rust, trim=pale, frame="#ece6d6", glass="#46525a", sheet=rust, base="#b9b4aa", plinth="#b9b4aa", accent=pale, door="#5e554a", rail=white, side=white, gable=boards))


def sluzowa(p):
    """Without the concrete path of today."""
    return dict(p, blocks=[b for b in p["blocks"] if b["color"] != "#b5b0a4"])


def added_rows(have):
    """An entry for the house without a model, so that the old form has something to take the place of."""
    return [dict(target=f"building-osm-way-{way}", recipe="estate_block", name="Stary dom drewniany nad kanałem", anchors=dict(front=list(at)), params=dict(front_at="front"), evidence="a house in the land register; no picture of it was found. ",
                 sources=["https://www.openstreetmap.org/way/" + way]) for way, at in LONG_SIDE.items() if f"building-osm-way-{way}" not in have]


def timber(way, rect, ridge, eave, top):
    """An ordinary timber house on the main body of today's, whose roof the entry draws in loose pieces."""
    return lambda p: drewniane.old(way, dict(front_at=p["front_at"], roofs=[dict(kind="gable", ridge=ridge, rect_m=rect, eave_m=eave, ridge_m=top)]))


_SEEN = "The old view shows the house as it may have looked before the war; that it stood is read on the aerial photographs of October 1944. {} Today: "
BEFORE = {
    "245162692": (maja22, None, _SEEN.format("Plan and height are those of today; the sunlit half of the roof shows a ridge along the street; windows and door follow the neighbours and are guesses.")),
    "245895959": (sienkiewicza10, None, _SEEN.format("Its tall body fits the great shadow of 1944; bare boards for the siding of today are a guess.")),
    "440236301": (koscielna8, None, _SEEN.format("The brick house without its dormers and without the wing behind it, which is not in this form in 1944; the chimney is a guess.")),
    "439594658": (sluzowa, None, _SEEN.format("Boards and roof as in July 2012.")),
    "439594659": (warynskiego23, None, _SEEN.format("Boards and windows as today, without the roof window.")),
    "245946319": (kilinskiego15, "Biały domek szczytem do ulicy, ul. Kilińskiego 15 (rozebrany po 2012)", "The house as Street View of July 2012 shows it (looked at, not copied), empty and with planks over its windows; the lot is bare in 2024. "
                  "Its roof stands on the aerial photographs of October 1944. Read off the picture: the gable of level boards, white plaster, two windows at uneven distances, rusty sheet, the brick chimney; heights are worked out from the windows. "
                  "Sashes, the long sides, the door and the rear are guesses. "),
    **{way: (timber(way, *shape), name, drewniane.NOTE + "Today: ") for way, name, *shape in (
        ("1106006277", "Stary dom drewniany nad kanałem", [0, 10.1, 0, 4], "parallel", 2.7, 4.6),
        ("250115306", "Stary dom drewniany, ul. Zygmuntowska 54", [0, 11.4, 0, 9], "parallel", 3.2, 6.9),
        ("439594680", "Stary dom drewniany, ul. Ludowa 10", [5.1, 9.7, 0, 9.4], "perpendicular", 2.6, 5.4),
        ("439594783", "Stary dom drewniany, ul. Limanowskiego 1", [0, 7.7, 0, 8.3], "parallel", 2.6, 6.2),
        ("439595297", "Stary dom drewniany, ul. Limanowskiego 3", [3.1, 7.8, .2, 7.5], "perpendicular", 2.6, 5.1))},
}
