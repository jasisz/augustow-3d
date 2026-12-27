"""Garden plants of today: which stay green in winter, and which green boxes are plants. The engine takes cones and dark greens for evergreens and lets every other bush
turn and fall with the street trees; where the notes of a house name a thuja, a yew or a juniper (a spruce is drawn with cones), or ivy on the wall, its greens are marked `needle` here. Virginia creeper
and vines do shed their leaves. Hedges and thick climbers drawn as plain boxes get leaves too; a leaf is a yellowish green, the paint of a door or a water butt a bluish one."""
import re

from shapely.geometry import Point

from wiszace import KX, KY, outline

CONIFER = re.compile(r"\b(thujas?|yews?|junipers?|cypress(es)?|box hedges?|boxwood)\b")
IVY, SHEDS = re.compile(r"\bivy\b"), re.compile(r"virginia|creeper|\bvines?\b")
DEEP, WALL = 0x80, .55                                         # the greens of a conifer are below the first; metres from the wall that a climber takes
LOW = .9                                                       # a crown that begins higher is an apple tree; the upper pieces of a hedge follow the lower ones
DARK, THICK, HIGH = 0x60, .3, 9                                # a green below the first stays green; a box thinner than the second is a board; above the third are roofs


def _green(b):
    red, green, blue = (int(b["color"][k:k + 2], 16) for k in (1, 3, 5))
    return green if green >= red + 0x0c and green > blue else 0


def _hedges(blocks, conifer):
    tones, done = {b[k] for b in blocks if b.get("shape") in ("bush", "cone") for k in ("color", "top") if k in b}, 0
    for b in blocks:
        if b.get("shape", "box") != "box" or "pattern" in b or "color" not in b or b["color"] in tones or b["from_m"] > HIGH:
            continue                                          # a box in the green of the bushes about it is the engine's own business
        red, green, blue = (int(b["color"][k:k + 2], 16) for k in (1, 3, 5))
        t0, t1, d0, d1 = b["rect_m"]
        if green < 0x9c and green >= red + 0x0c and green >= blue + 0x1c and red >= blue + 5 and min(t1 - t0, d1 - d0, b["to_m"] - b["from_m"]) >= THICK:
            b["pattern"] = "needle" if green < (DEEP if conifer else DARK) else "leaf"
            done += 1
    return done


def settle(entry, ring):
    """Returns how many bushes were marked evergreen and how many boxes got leaves."""
    text, done = f"{entry['name']} {entry.get('evidence', '')}".lower(), 0
    conifer, ivy = CONIFER.search(text), IVY.search(text) and not SHEDS.search(text)
    if conifer or ivy:
        house = outline(ring, [entry["anchors"]["front"][0] * KX, entry["anchors"]["front"][1] * KY]) if ivy else None
        for b in entry["params"].get("blocks") or []:
            if b.get("shape") != "bush" or "pattern" in b or not (green := _green(b)):
                continue
            t0, t1, d0, d1 = b["rect_m"]
            if conifer and green < DEEP and b["from_m"] < LOW or ivy and house.distance(Point((t0 + t1) / 2, (d0 + d1) / 2)) < WALL:
                b["pattern"] = "needle"
                done += 1
    return done, _hedges(entry["params"].get("blocks") or [], conifer)
