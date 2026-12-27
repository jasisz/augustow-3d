"""Windows, doors, gates and paint of the old view (round forty-nine).

The houses that stood before the war are drawn from pictures of today, and so they kept single panes, glazed shops, smooth white doors, openings of garages and the
bright paint of our time. The rules here work on every house shown in colour: they leave walls, roofs and the places of the openings alone and change only what fills
them. What they put there (casements with a bar at two thirds, doors with fields, boarded gates, limewash) follows the neighbours known from old photographs and is a
guess; the entry says so. The lost houses have colours of their own already and get the joinery only."""
import copy
import math
import re

import drewniane

WOOD, SASH, IRON, SLATE, RUST = "#5b4334", "#ece6d6", "#34302e", "#6f6a63", "#6a6256"
NOTE = "In the old view the windows are divided into casements, doors and gates are of wood and the paint is calmer than today's: guesses after the neighbours, where no old photograph is named. "
JOINERY = "In the old view the bars of the windows and the fields of the doors follow the neighbours and are guesses."
# The owner decides whether these stay at all (QUEUE.md, round forty-eight): as they are.
UNTOUCHED = {"439594748", "439595267", "439594914", "440237183", "439594663"}
SHUTTERS = set(drewniane.SHUTTERS)                               # blue ones could pass for panes
# Drawn after photographs of the thirties, or modern when they were built, with broad panes of their own: the yacht club, Biały Domek, the tourist house, the railway station.
KNOWN = {"303728338", "439594691", "245170407", "70993213"}
# The paint is known, or kept by the register: Halicki's house, Turek's house (as the conservators found it), the villa of 1937.
PAINTED = {"245162697", "245162694", "247410238"}
ROOF_GLASS = ("#56646d", "#55616a", "#4f5d66", "#505c62")
PLANTS = ("bush", "cone")


def _rgb(color):
    return [int(color[k:k + 2], 16) for k in (1, 3, 5)]


def _hex(rgb):
    return "#" + "".join(f"{min(255, max(0, round(v))):02x}" for v in rgb)


def _light(color):
    red, green, blue = _rgb(color)
    return .3 * red + .59 * green + .11 * blue


def _chroma(color):
    rgb = _rgb(color)
    return max(rgb) - min(rgb)


def _capped(color, most):
    """The colour with no more than `most` between its strongest and its weakest part, as light as before."""
    grey, chroma = _light(color), _chroma(color)
    return color if chroma <= most else _hex([grey + (v - grey) * most / chroma for v in _rgb(color)])


def _of_light(color, light):
    return _hex([v * light / _light(color) for v in _rgb(color)])


def lime(color):
    """Plaster as limewash: earth colours stay, though paler; white is not whiter than lime; pink, green, blue and graphite turn to the greyish yellow of old plaster."""
    red, green, blue = _rgb(color)
    light = _light(color)
    if _chroma(color) < 0x1c and light > 0xd2:
        return color if red - blue >= 0x0c and light < 0xe0 else "#ddd6c5"
    if light < 0x80 and (_chroma(color) < 0x14 or _chroma(color) < 0x20 and red < blue + 8):          # graphite and dark concrete: grey lime
        return "#b7ae9b"
    if red > 1.3 * green and blue >= green + 2 and light < 0x90:              # crimson sheet
        return "#8a5444"
    if red > 1.45 * green and light < 0x80 or light < 0x50 and red >= blue:  # bare or red-washed brick drawn without its joints; dark boards
        return color
    if red >= green >= blue and red - green <= .72 * (red - blue):
        if _chroma(color) <= 0x34 and light < 0xd8:
            return color
        soft = [.5 * a + .5 * b for a, b in zip(_rgb(_capped(color, 0x3c)), _rgb(_of_light("#d8be8c", light)))]
        return _of_light(_hex(soft), min(light, 0xd6))
    pale = _of_light("#d8ccb4", min(max(light, 0x90), 0xd2))
    return _hex([.35 * a + .65 * b for a, b in zip(_rgb(_capped(color, 0x20)), _rgb(pale))])


def _trim(color):
    """Bands, surrounds and cornices: whitewash stays lighter than the wall, the rest goes with it."""
    if _light(color) < 0x92 and _rgb(color)[0] >= _rgb(color)[2] + 6:
        return _capped(color, 0x40)
    return SASH if _light(color) > 0xd2 and _chroma(color) < 0x26 else lime(color)


def roofing(color):
    """Tiles, rusty or zinc sheet and tarred paper for enamelled sheet of any bright colour."""
    red, green, blue = _rgb(color)
    light, chroma = _light(color), _chroma(color)
    if chroma >= 0x20 and green >= red:
        return RUST
    if blue >= red and light < 0x78:
        return SLATE
    if blue > red + 0x10:
        return "#9aa19f"
    if blue > green + 5 and red > green + 3 and chroma < 0x1c:                                    # sheet bleached to mauve
        return _of_light("#8d8a84", light)
    if red > green + 0x14 and light > 0x84:                                 # sheet once red, bleached to pink
        return "#93705f"
    if red > green and (chroma > 0x46 or chroma > 0x20 and blue >= green - 2):
        return _of_light("#8a5444", min(max(light, 0x4a), 0x68))
    return color


def _wood(color):
    """A smooth white, grey, bright or black door leaf becomes one of brown boards; a brown one keeps its shade."""
    red, green, blue = _rgb(color)
    brown = red > green >= blue - 4 and 0x28 <= _light(color) <= 0x72 and _chroma(color) <= 0x40 and red - blue >= 0x10
    return color if brown else WOOD


def _frame(color):
    red, _, blue = _rgb(color)
    return SASH if _light(color) > 0xe6 or blue >= red - 6 and _light(color) < 0xa0 else color


def glass(color):
    """Whether a colour is one of those used for panes: grey or bluish, neither light nor quite dark."""
    if not isinstance(color, str) or len(color) != 7 or color in SHUTTERS:
        return False
    red, green, blue = _rgb(color)
    return 0x2c <= _light(color) <= 0xa6 and blue >= red + 5 and blue >= green - 2 and blue - red <= 0x2c


class Plate:
    """A thin block on a wall: the side it looks to, where it lies along it, its heights and how far out it stands."""
    __slots__ = ("block", "side", "a", "b", "y0", "y1", "plane", "back", "line", "s0", "s1")

    def __init__(self, block, width, depth):
        self.side = None
        if "rect_m" not in block or block.get("shape", "box") not in ("box", "panel"):
            return
        self.block, self.y0, self.y1, self.line = block, block["from_m"], block["to_m"], None
        t0, t1, d0, d1 = block["rect_m"]
        if block.get("shape") == "panel":
            (ax, ad), (bx, bd) = block["line_m"]
            long = math.hypot(bx - ax, bd - ad)
            ux, ud = (bx - ax) / long, (bd - ad) / long
            s = [q[0] for q in block["outline_m"]]
            if len(s) != 4 or len({round(v, 2) for v in s}) != 2:           # a gable end or an arch
                return
            self.line, self.s0, self.s1 = block["line_m"], min(s), max(s)
            self.back, out = block["reach_m"]
            if abs(ux) >= abs(ud):
                self.side = "front" if ux > 0 else "back"
                self.a, self.b = sorted((ax + ux * self.s0, ax + ux * self.s1))
                self.plane = (-1 if ux > 0 else 1) * ad + out
            else:
                self.side = "right" if ud > 0 else "left"
                self.a, self.b = sorted((ad + ud * self.s0, ad + ud * self.s1))
                self.plane = (1 if ud > 0 else -1) * ax + out
        elif min(t1 - t0, d1 - d0) > .26:
            return
        elif max(-d0, d1 - depth) >= max(-t0, t1 - width) if max(t1 - t0, d1 - d0) < .16 else d1 - d0 <= t1 - t0:      # a rod belongs to the wall it stands out of
            self.side, self.a, self.b = ("front" if d0 + d1 < depth else "back"), t0, t1
            self.plane, self.back = (-d0, -d1) if self.side == "front" else (d1, d0)
        else:
            self.side, self.a, self.b = ("left" if t0 + t1 < width else "right"), d0, d1
            self.plane, self.back = (-t0, -t1) if self.side == "left" else (t1, t0)

    @property
    def wide(self):
        return self.s1 - self.s0 if self.line else self.b - self.a

    @property
    def high(self):
        return self.y1 - self.y0

    def over(self, other):
        """Whether this plate lies before the middle of another one."""
        m, y = (other.a + other.b) / 2, (other.y0 + other.y1) / 2
        return other.plane - .02 < self.plane < other.plane + .4 and self.a <= m <= self.b and self.y0 <= y <= self.y1

    def within(self, a, b, y0, y1):
        """How much of the field a..b, y0..y1 the plate shares, as lengths along both."""
        return min(self.b, b) - max(self.a, a), min(self.y1, y1) - max(self.y0, y0)

    def piece(self, a, b, y0, y1, color, out):
        """Another plate on the same wall, `out` metres before this one."""
        p = self.block
        near = max(out - .035, .001)
        if self.line:
            (ax, ad), (bx, bd) = self.line
            long = math.hypot(bx - ax, bd - ad)
            ux, ud = (bx - ax) / long, (bd - ad) / long
            back = lambda v: (v - ax) / ux if abs(ux) >= abs(ud) else (v - ad) / ud  # noqa: E731
            s0, s1 = sorted((back(a), back(b)))
            r0, r1 = p["reach_m"][1] + out - .035, p["reach_m"][1] + out
            ts = [ax + ux * s + ud * o for s in (s0, s1) for o in (r0, r1)]
            ds = [ad + ud * s - ux * o for s in (s0, s1) for o in (r0, r1)]
            return dict(shape="panel", rect_m=[round(v, 3) for v in (min(ts), max(ts), min(ds), max(ds))], from_m=round(y0, 3), to_m=round(y1, 3), line_m=self.line,
                        outline_m=[[round(s, 3), round(y, 3)] for s, y in ((s0, y0), (s1, y0), (s1, y1), (s0, y1))], reach_m=[round(r0, 3), round(r1, 3)], color=color, top=color)
        lo, hi = sorted((self.plane + near, self.plane + out)) if self.side in ("back", "right") else sorted((-self.plane - near, -self.plane - out))
        rect = [a, b, lo, hi] if self.side in ("front", "back") else [lo, hi, a, b]
        return dict(rect_m=[round(v, 3) for v in rect], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color)


def _divided(plates, side, a, b, y0, y1, plane=None):
    """(the uprights, whether a level bar crosses, whether something else covers the middle) of a field on a wall."""
    uprights, level, covered = [], False, False
    for q in plates:
        if q.side != side or plane is None and q.high < .5 and q.wide > b - a + .6 or plane is not None and not plane - .02 < q.plane < plane + .4:
            continue
        wide, high = q.within(a, b, y0, y1)
        if wide <= 0 or high <= 0:
            continue
        if q.wide <= .17 and high >= .55 * (y1 - y0):
            if a + .1 * (b - a) < (q.a + q.b) / 2 < b - .1 * (b - a):
                uprights.append(q)
        elif q.high <= .17 and wide >= .55 * (b - a) / 2:
            level = level or y0 + .1 * (y1 - y0) < (q.y0 + q.y1) / 2 < y1 - .1 * (y1 - y0)
        elif q.a <= (a + b) / 2 <= q.b and q.y0 <= (y0 + y1) / 2 <= q.y1 and (plane is not None or not glass(q.block.get("color"))):
            covered = True
    return uprights, level, covered


def _size(params):
    rects = [b["rect_m"] for b in params.get("bodies") or []] or [q["rect_m"] for q in (params.get("roof") or {}).get("parts") or [] if "rect_m" in q]
    rects = rects or [b["rect_m"] for b in params.get("blocks") or [] if "rect_m" in b and b["rect_m"][0] > -1 and b["rect_m"][2] > -1] or [[0, 10, 0, 10]]
    return max(r[1] for r in rects), max(r[3] for r in rects)


def _whole(marks, wide):
    """The places of the uprights that a pane still wants, given those it has."""
    out = []
    for a, b in zip([0, *marks], [*marks, wide]):
        parts = 1 if b - a < (.95 if marks else .72) else 2 if b - a < 1.5 else round((b - a) / .62)
        out += [a + (b - a) * k / parts for k in range(1, parts)]
    return out


def _before(block, plate):
    """Whether a block stands out before a plate, as steps do before a door."""
    t0, t1, d0, d1 = block["rect_m"]
    a, b, out = dict(front=(t0, t1, -d0), back=(t0, t1, d1), left=(d0, d1, -t0), right=(d0, d1, t1))[plate.side]
    return a <= (plate.a + plate.b) / 2 <= b and out > plate.plane + .25


def panes(params):
    """Bars over every pane drawn as a plate, and the two kinds of glass that no old house had: a glazed door leaf and a shop window down to the pavement."""
    width, depth = _size(params)
    blocks = params.get("blocks") or []
    plates = [q for q in (Plate(b, width, depth) for b in blocks) if q.side]
    new, gone, frame = [], set(), _frame(params.get("colors", {}).get("frame", SASH))
    for q in plates:
        if not glass(q.block.get("color")) or q.wide > 4.5 or q.wide < .4 or q.high < .55 or id(q.block) in gone:
            continue
        near = [r for r in plates if r is not q and r.side == q.side and abs(r.plane - q.plane) < .45]
        uprights, level, covered = _divided(near, q.side, q.a, q.b, q.y0, q.y1, q.plane)
        if covered:
            continue
        rims = [r for r in near if r.a <= q.a + .01 and r.b >= q.b - .01 and r.y0 <= q.y0 + .01 and r.y1 >= q.y1 - .01 and r.plane <= q.plane + .03 and r.wide < q.wide + .7 and r.high < q.high + .9]
        rim = min(rims, key=lambda r: r.wide * r.high).block["color"] if rims else frame
        stepped = any("rect_m" in b and b.get("shape") not in PLANTS and rims and abs(b["to_m"] - min(r.y0 for r in rims)) < .16 and .3 < b["to_m"] < 1.6 and _before(b, q) for b in blocks)
        door = (q.y0 < .3 or q.y0 < .8 and q.wide < 1.6 or stepped and q.wide < 1.4) and q.high > 1.6 and q.y1 < 4.4
        door = door and not (uprights and level and q.y0 > .6 and not stepped)              # a tall window with its bars, as at Kilińskiego 27
        shop = q.y0 < 1.0 and q.wide > 1.75 and q.high > 1.5 and q.y1 < 4.2
        if shop or door:                                                      # out goes the glass with its bars and frame; the wall behind is whole
            a, b, y0, y1 = q.a - .3, q.b + .3, q.y0 - .35, q.y1 + .3
            for r in near + [q]:
                if r.a >= a and r.b <= b and r.y0 >= y0 and r.y1 <= y1 and r.plane - r.back < .3 and q.plane - .16 < r.plane < q.plane + .2:
                    gone.add(id(r.block))
            base = min(rims, key=lambda r: r.plane) if rims else q
            lift = max(.05, q.plane - base.plane + .02)
            if door:
                half, middle = min(q.wide, 1.35) / 2, (q.a + q.b) / 2
                new += leaves(base, middle - half, middle + half, base.y0 if stepped else min(q.y0, .6), min(q.y1, q.y0 + 2.6), WOOD, lift)
                rest = [(q.a + middle - half) / 2, (q.b + middle + half) / 2] if q.wide > 3.6 else []
            else:
                count = max(2, round(q.wide / 1.5))
                rest = [q.a + q.wide * (k + .5) / count for k in range(count)]
            low = max(q.y0, .95)
            for m in rest:
                new += casement(base, m - .5, m + .5, low, min(q.y1, low + 1.85), SASH if _frame(rim) == SASH else rim, lift)
            continue
        rim = _frame(rim)
        turn = (q.b - q.a) / q.wide                                             # on an oblique wall lengths along the frame are shorter
        marks = sorted({round(((u.a + u.b) / 2 - q.a) / turn, 2) for u in uprights})
        if len(marks) == 1 and abs(marks[0] / q.wide - .5) > .08 and q.wide > .9:     # one narrow wing beside a broad pane
            gone |= {id(u.block) for u in uprights}
            marks = []
        for m in _whole(marks, q.wide):
            new.append(q.piece(q.a + (m - .03) * turn, q.a + (m + .03) * turn, q.y0, q.y1, rim, .034))
        if not level and q.high >= .75:
            y = q.y0 + q.high * .68
            new.append(q.piece(q.a, q.b, y - .03, y + .03, rim, .03))
    if new or gone:
        params["blocks"] = [b for b in blocks if id(b) not in gone] + new


def casement(base, a, b, y0, y1, frame, lift):
    """A window of two lights with a bar on the wall that a plate lies on."""
    m, y = (a + b) / 2, y0 + (y1 - y0) * .68
    return [base.piece(a - .07, b + .07, y0 - .07, y1 + .07, frame, lift), base.piece(a, b, y0, y1, "#4d575c", lift + .02),
            base.piece(m - .035, m + .035, y0, y1, frame, lift + .045), base.piece(a, b, y - .03, y + .03, frame, lift + .04)]


def leaves(base, a, b, y0, y1, color, lift):
    """A door of one or two leaves, each with two fields."""
    out, count = [base.piece(a - .1, b + .1, y0, y1 + .1, "#d9d2c2", lift), base.piece(a, b, y0, y1, color, lift + .02)], 2 if b - a >= 1.05 else 1
    return out + fields(out[1], base, a, b, y0, y1, color, lift + .04, count)


def fields(_, base, a, b, y0, y1, color, out, count):
    pale = _hex([v * 1.22 for v in _rgb(color)])
    parts = [base.piece((a + b) / 2 - .015, (a + b) / 2 + .015, y0 + .02, y1 - .02, _hex([v * .62 for v in _rgb(color)]), out)] if count == 2 else []
    for k in range(count):
        s0, s1 = a + (b - a) * k / count + .11, a + (b - a) * (k + 1) / count - .11
        parts += [base.piece(s0, s1, y0 + (y1 - y0) * u, y0 + (y1 - y0) * v, pale, out) for u, v in ((.08, .4), (.47, .92))]
    return parts


def doors(params):
    """Door leaves drawn as plates: of wood, and with fields where they are one smooth slab; a wide dark opening gets the boards of a gate."""
    width, depth = _size(params)
    blocks = params.get("blocks") or []
    plates = [q for q in (Plate(b, width, depth) for b in blocks) if q.side]
    walls = {c for k, c in (params.get("colors") or {}).items() if k in ("wall", "side", "gable", "ground", "base", "trim", "plinth")} | {b.get("color") for b in params.get("bodies") or []}
    new, brown = [], {}
    for q in plates:
        color = q.block.get("color", "")
        if q.y0 > 1.35 or not 1.75 <= q.high <= 3.6 or q.y1 > 4.3 or not .7 <= q.wide <= 3.2 or q.block.get("pattern") or len(color) != 7 or glass(color) or color in walls:
            continue
        near = [r for r in plates if r is not q and r.side == q.side and abs(r.plane - q.plane) < .4]
        inner = [r for r in near if r.plane > q.plane and min(r.within(q.a, q.b, q.y0, q.y1)) > .2 and glass(r.block.get("color"))]
        if inner and all(r.a >= q.a - .02 and r.b <= q.b + .02 and r.y0 > q.y0 + .25 for r in inner) and q.wide < 1.9 and _chroma(color) > 0x50:
            brown[id(q.block)] = WOOD                                                                      # a leaf with panes: of wood, not of bright enamel
            continue
        if any(r.over(q) and r.wide > .17 and r.high > .17 or r.plane > q.plane and glass(r.block.get("color")) and min(r.within(q.a, q.b, q.y0, q.y1)) > .2 for r in near):
            continue                                                                                       # a surround, a frame, or a leaf that is drawn in full
        dark = _light(color) < 0x30
        if q.wide > 1.95 and not dark or q.wide <= 1.95 and any(r.plane > q.plane and min(r.within(q.a, q.b, q.y0, q.y1)) > .05 for r in near):
            continue
        wood = _wood(color)
        brown[id(q.block)] = wood
        if q.wide > 1.7:
            count = 2 * round(q.wide / .5)
            deep = _hex([v * .62 for v in _rgb(wood)])
            new += [q.piece(q.a + q.wide * k / count - (.025 if 2 * k == count else .012), q.a + q.wide * k / count + (.025 if 2 * k == count else .012), q.y0, q.y1, deep, .02) for k in range(1, count)]
        else:
            new += fields(None, q, q.a, q.b, q.y0, q.y1, wood, .02, 2 if q.wide >= 1.05 else 1)
    if brown:
        params["blocks"] = [dict(b, color=brown[id(b)], top=brown[id(b)]) if id(b) in brown else b for b in blocks] + new


def openings(params):
    """The same for what the recipes draw themselves: windows, doors and gates given by numbers."""
    width, depth = _size(params)
    plates = [q for q in (Plate(b, width, depth) for b in params.get("blocks") or []) if q.side]

    def door(d, base=WOOD):
        d.update(color=_wood(d.get("color", base)), panels=True)

    for s in params.get("stacks") or []:
        if "at_m" not in s:
            continue
        wide, high = s.get("width_m", 1.3 if s.get("kind") in ("door", "gate") else 1.5), s.get("height_m", 2.3 if s.get("kind") in ("door", "gate") else 1.4)
        a, b = s["at_m"] - wide / 2, s["at_m"] + wide / 2
        if s.get("kind", "window") == "window":
            lows = [s["sill_m"]] if "sill_m" in s else [params["sills_m"][k] for k in s.get("levels", range(len(params.get("sills_m") or [])))]
            found = [_divided(plates, s["side"], a, b, y, y + high) for y in lows]
            if not any(u or level or covered for u, level, covered in found):
                s["bars"] = True
        elif s.get("kind") in ("door", "gate"):
            low = s.get("sill_m", .15)
            if low > 2.4:                                                       # a door to a balcony is a window down to the floor
                s.update(kind="window", levels=[0], bars=True)
                s.pop("color", None)
                s.pop("steps", None)
                continue
            if not any(q.side == s["side"] and min(q.within(a, b, low, low + high)) > .1 and q.high > 1.2 for q in plates):
                door(s, params["colors"].get("door", WOOD) if s["kind"] == "door" else WOOD)
        elif s.get("kind") == "dormer":
            s["bars"] = True
    front, own = params.get("front") or {}, params.get("colors", {}).get("door", WOOD)
    faces = [f for f in (params.get("facades") or {}).values() if isinstance(f, dict)] + list(params.get("corners") or [])
    for part in (front, *faces):
        for d in part.get("doors") or []:
            door(d, own)
    for gable in [*(front.get("gables") or []), *((params.get("back") or {}).get("gables") or [])]:
        for item in gable.get("openings") or []:
            if item.pop("door", False) and item.get("sill_m", 0) < 2.4:         # the recipe sets every door on the ground: one upstairs is a window down to the floor
                item["door"] = True
    if front.get("gate"):
        door(front["gate"])
    if "door" in params.get("colors", {}):
        params["colors"]["door"] = _wood(params["colors"]["door"])
    for level in [*(params.get("storeys") or []), *(v for f in faces for v in f.get("storeys") or []), *((params.get("quiet_sides") or {}).get("levels") or []), *((params.get("roof") or {}).get("dormers") or []),
                  *(g[k] for g in [*(front.get("gables") or []), *((params.get("back") or {}).get("gables") or [])] for k in ("window",) if g.get(k)),
                  *(v for g in front.get("gables") or [] for v in g.get("openings") or []), *(r["gable_windows"] for r in (params.get("roof") or {}).get("parts") or params.get("roofs") or [] if r.get("gable_windows"))]:
        level["bars"] = True
    for f in faces:
        for item in f.get("openings") or []:
            if item.get("steps") or item["sill_m"] < .6 and item["height_m"] > 1.75 and item["width_m"] < 1.9:
                item.pop("frame", None)
                item.update(color=_wood(item["color"]) if "color" in item and not glass(item["color"]) else WOOD, panels=True)
            elif not item.get("blind") and "color" not in item:
                item["bars"] = True


def _roles(params):
    """(what a colour is used for, the colour) all over the drawing, the use that decides first."""
    colors, roof, bodies, blocks, roofs = (params.get("colors") or {}, params.get("roof") or {}, params.get("bodies") or [], params.get("blocks") or [], params.get("roofs") or [])
    walls = params.get("walls") or ""
    big = [b for b in blocks if "rect_m" in b and max(b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2]) > 1.7]          # no chimneys
    drawn = [(b.get("pattern"), b.get("color")) for b in [*bodies, *big]] + [(r.get("pattern"), r.get("gable") or colors.get("wall")) for r in roofs] + ([(walls, colors.get(k)) for k in ("wall", "side", "gable")] if walls else [])
    out = [("bricks" if p == "brick" else "boards", c) for p, c in drawn if p]
    out += [("wall", colors.get(k)) for k in ("wall", "side", "gable", "ground", "base")] + [("wall", b.get("color")) for b in [*bodies, *(params.get("paint") or [])]] + [("wall", r.get("gable")) for r in roofs]
    out += [("wall", f if isinstance(f, str) else f.get("color")) for f in (params.get("facades") or {}).values()]
    out += [("roof", colors.get("roof")), ("roof", roof.get("color"))] + [("roof", r.get("color")) for r in [*roofs, *(roof.get("parts") or [])]] + [("roof", d.get("roof_color")) for d in roof.get("dormers") or []]
    out += [(k, a.get(c)) for a in params.get("annexes") or [] for k, c in (("wall", "color"), ("roof", "top"))] + [("wall", d.get("color")) for d in roof.get("dormers") or []] + [("sheet", colors.get("sheet")), ("foot", colors.get("plinth")), ("stone", colors.get("stone"))]
    out += [("trim", colors.get(k)) for k in ("trim", "surround", "accent")] + [("frame", colors.get("frame")), ("rail", colors.get("rail"))]
    return [(k, c) for k, c in out if isinstance(c, str) and re.fullmatch("#[0-9a-fA-F]{6}", c)]


def _boards(color):
    """Oil paint on boards: loud blue and red become dull, pale cool shades turn to limewash."""
    red, _, blue = _rgb(color)
    if _light(color) > 0x90 and blue >= red:
        return lime(color)
    if blue > red + 0x20 and _chroma(color) > 0x44:
        return _capped(color, 0x34)
    return _capped(color, 0x4e) if _light(color) > 0x60 or _chroma(color) > 0x54 else color


def _foot(color):
    return "#8c877c" if _light(color) < 0x50 else _capped(color, 0x34) if _rgb(color)[0] >= _rgb(color)[2] else _of_light("#8c877c", _light(color))


def paint(params):
    """Every colour of the walls, the roof, the frames and the rails in its calmer form, wherever the drawing uses it."""
    new = {}
    rules = dict(wall=lime, roof=roofing, sheet=roofing, frame=_frame, foot=_foot, rail=lambda c: IRON if _light(c) > 0x58 or _chroma(c) > 0x18 else c, boards=_boards, bricks=lambda c: c, trim=_trim, stone=lambda c: "#a39c8f" if _chroma(c) > 0x2c else c)
    for role, color in _roles(params):
        new.setdefault(color.lower(), rules[role](color))

    size = _size(params)
    plates = [q for q in (Plate(b, *size) for b in params.get("blocks") or []) if q.side]
    windows = [q for q in plates if glass(q.block.get("color"))]
    bars = {id(q.block) for q in plates if min(q.wide, q.high) <= .17 and any(w.side == q.side and abs(w.plane - q.plane) < .2 and min(q.within(w.a - .1, w.b + .1, w.y0 - .1, w.y1 + .1)) > .03 for w in windows)}

    def other(block):
        """Loose pieces in colours of their own: only what is loud."""
        color = block.get("color", "")
        if len(color) != 7 or color.lower() in new or block.get("shape") in PLANTS or block.get("pattern") == "brick" or glass(color):
            return color
        thin = sorted((block["rect_m"][1] - block["rect_m"][0], block["rect_m"][3] - block["rect_m"][2], block["to_m"] - block["from_m"]))[1] <= .09 if "rect_m" in block else False
        red, green, blue = _rgb(color)
        if thin and id(block) not in bars and _light(color) < 0xc0 and (max(green, blue) >= red + 9 or blue >= red or _chroma(color) > 0x40):
            return IRON
        if block.get("shape") in ("loft", "tent", "gable", "prism") and block["from_m"] > 2.4 and not block.get("pattern") and red > green and _chroma(color) > 0x46:
            return roofing(color)
        if block.get("shape") in ("loft", "tent", "gable", "prism") and block["from_m"] > 1.8 and not block.get("pattern") and (max(green, blue) >= red + 4 or blue >= green + 5) and _chroma(color) >= 0x14:      # the roof of a porch in green, blue or pink sheet
            return roofing(color)
        return _capped(color, 0x4e) if _chroma(color) > 0x5e else color

    def turn(value, plant=False):
        if isinstance(value, dict):
            plant = value.get("shape") in PLANTS
            return {k: turn(v, plant) for k, v in value.items()}
        if isinstance(value, list):
            return [turn(v, plant) for v in value]
        return new.get(value.lower(), value) if isinstance(value, str) and not plant else value

    params["blocks"] = [dict(b, color=other(b), **({"top": other(b) if b["top"] == b["color"] else other(dict(b, color=b["top"]))} if len(b.get("top") or "") == 7 else {})) if "color" in b else b for b in params.get("blocks") or []]
    return turn(params)


def later_things(params):
    """No sloping panes in a roof, whatever the drawing cut them into, no enamelled number plates and no fences of dark steel sheets."""
    def late(b):
        if "rect_m" not in b or len(b.get("color", "")) != 7:
            return False
        t0, t1, d0, d1 = b["rect_m"]
        wide, deep, high = max(t1 - t0, d1 - d0), min(t1 - t0, d1 - d0), b["to_m"] - b["from_m"]
        red, green, blue = _rgb(b["color"])
        return b.get("shape") == "loft" and b["from_m"] > 2.8 and b["color"] in ROOF_GLASS or deep < .12 and wide < .75 and high < .75 and blue > red + 0x30 or \
            deep < .2 and wide > 1.6 and high > .9 and d1 < -1.2 and b["to_m"] < 2.4 and not b.get("pattern") and blue >= red - 2 and _light(b["color"]) < 0x60

    if params.get("blocks"):
        params["blocks"] = [b for b in params["blocks"] if not late(b)]
    roof = params.get("roof") or {}
    if roof.get("parts"):                                                      # and none drawn as narrow strips of blue glass on the roof itself
        roof["parts"] = [q for q in roof["parts"] if "rect_m" not in q or q.get("overhang_m") != 0 or _rgb(q.get("color", "#808080"))[2] < _rgb(q.get("color", "#808080"))[0] + 0x10 or min(q["rect_m"][1] - q["rect_m"][0], q["rect_m"][3] - q["rect_m"][2]) > .5]


def numbers(params):
    """No plates with house numbers of today."""
    if params.get("lettering"):
        params["lettering"] = [q for q in params["lettering"] if not re.fullmatch(r"\d{1,3} ?[A-Za-z]?", q.get("text", ""))]


def before(entry, lost=False):
    """The entry of a house in colour with the joinery and the paint of before the war."""
    if entry["recipe"] not in ("town_house", "estate_block") or entry["target"][17:] in UNTOUCHED | KNOWN:
        return entry
    params = copy.deepcopy(entry["params"])
    numbers(params)
    if not lost:
        later_things(params)
    doors(params)
    panes(params)
    openings(params)
    if lost and params == entry["params"]:
        return entry
    if lost or entry["target"][17:] in PAINTED or re.search(r"colou?rs (?:are|were) estimated|colou?rs estimated|Reconstruction by type", entry["evidence"]):          # drawn after an old photograph: its paint is chosen already
        return dict(entry, params=params, evidence=entry["evidence"].rstrip() + " " + JOINERY)
    return dict(entry, params=paint(params), evidence=entry["evidence"].rstrip() + " " + NOTE.rstrip())
