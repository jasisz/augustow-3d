"""The market square house by house: Rynek Zygmunta Augusta, seen in Street View of September 2024 and in two public
panoramas of 2018. `entries(h)` is called by townhouses.py. Depths, eaves, ridges and the back parts of the roofs come from the
measured record of each house (heritage/street_auto.json); this file gives every house its own front.

No shop signs: shops change, the houses stay. The one exception is the neon of the town's own Społem cooperative. DATES holds the range in which each house may have been built, judged by eye.
"""
import copy
import json
import zlib

from shapely.geometry import Polygon

VIEW = {"name": "Google Street View, Rynek Zygmunta Augusta, September 2024, and public panoramas of 2018 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google and the panoramas' authors; consulted as reference", "date": "2024-09", "status": "Observed"}

DATES = {  # way: (earliest, latest, why)
    "244869341": (1880, 1930, "narrow two-storey town house"), "244869344": (1895, 1912, "yellow brick with terracotta dressings"),
    "244869343": (1900, 1939, "three storeys with a small gable"), "244869345": (1995, 2012, "new narrow house with a gabled attic and grooved plaster"),
    "244869342": (1990, 2012, "kiosks"), "244869487": (1900, 1960, "long low shop house, plain gables"), "244870156": (1880, 1914, "rich plaster front with balcony"),
    "244870153": (1880, 1920, "two-storey town house"), "244870152": (1870, 1939, "long two-storey row with plain surrounds"),
    "244870155": (1870, 1939, "long two-storey row with quoins"), "244870154": (1870, 1939, "corner of the same row with quoins"),
    "244868318": (1870, 1930, "two-storey town house with stairs to the shops"), "244868322": (1870, 1939, "pair of two-storey town houses"),
    "244872934": (1870, 1939, "low single-storey house with a steep roof"), "244872933": (1890, 1914, "red brick with corbelled bands"),
    "241440043": (1860, 1920, "low plastered corner house"), "241440037": (1850, 1910, "long classicising town house"),
    "241440045": (1945, 1970, "plain brick house with wide windows"), "244873559": (2000, 2015, "office block with glass corners"),
    "244872038": (1890, 1939, "two-storey corner house, later dormers"), "244872037": (1900, 1965, "pair of two-storey houses, one refaced in pebble-dash"),
    "244872034": (1920, 1975, "pair of plain two-storey houses"), "244872036": (1955, 1985, "plain cube house with a raised ground floor"),
    "244872039": (1992, 2010, "three storeys with grooved plaster"), "244829125": (1960, 1990, "plain two-storey shop house"),
    "244831443": (1965, 1985, "department store with a ribbon of glass"), "244830639": (1900, 1955, "two storeys on a high brick plinth"),
    "244830641": (1900, 1955, "two storeys with a gateway"), "244830642": (1994, 2008, "post-modern front with two arched attics"),
    "244872035": (1890, 1939, "half of a two-storey double house"), "244830638": (1890, 1939, "half of a two-storey double house"),
    "244870505": (2010, 2022, "new shop building with large panes"), "241440042": (1900, 1939, "brick town house"), "241440046": (1900, 1939, "brick town house with a gable"),
    "244873563": (1850, 1910, "long low house with a portico"),
}


def win(at, width=1.2, sill=.95, height=2.1, side="front", **more):
    return dict(side=side, at_m=at, sill_m=sill, height_m=height, width_m=width, **more)


def door(at, width=1.2, height=2.4, sill=0.0, color="#4d3a30", side="front", **more):
    return dict(side=side, at_m=at, kind="door", sill_m=sill, height_m=height, width_m=width, color=color, **more)


def stairs(t0, t1, top, n, color="#8d5a48", deep=.3, d=0.0, pad=0.0):
    """Outside steps straight down to the street from a landing `pad` deep."""
    out = [dict(rect_m=[t0, t1, d - pad, d], from_m=-.4, to_m=top, color=color, top=color)] if pad else []
    return out + [dict(rect_m=[t0, t1, d - pad - deep * (k + 1), d - pad - deep * k], from_m=-.4, to_m=top * (n - k) / (n + 1), color=color, top=color) for k in range(n)]


# The neon "ASS społem" (Augustowska Spółdzielnia Spożywców) on the roof of Rynek 36: white boxes with a glass tube round the edge of
# each. Outlines traced from the cooperative's own photograph, in its picture points; `cooperative_neon` takes the slant out.
_ASS = [
    [(265, 193), (330, 196), (224, 498), (157, 490)],
    [(338, 205), (350, 199), (397, 201), (397, 240), (411, 375), (408, 405), (385, 430), (358, 432), (350, 428), (352, 402), (285, 400), (288, 365), (300, 342), (345, 342), (343, 300), (332, 235)],
    [(485, 250), (505, 222), (522, 215), (602, 219), (586, 272), (556, 277), (549, 290), (497, 470), (480, 500), (455, 517), (304, 508), (325, 450), (415, 452), (425, 440)],
    [(620, 255), (640, 232), (660, 228), (730, 232), (712, 288), (688, 290), (682, 300), (625, 490), (608, 515), (585, 526), (500, 521), (518, 465), (543, 467), (553, 455)],
    [(740, 330), (748, 308), (768, 300), (803, 303), (880, 440), (893, 465), (890, 492), (836, 490), (755, 365)], [(825, 308), (878, 311), (878, 398), (868, 402)], [(745, 395), (755, 392), (818, 488), (765, 486), (748, 480)],
    [(893, 315), (962, 318), (982, 573), (915, 571)], [(968, 323), (990, 325), (1030, 345), (1055, 385), (1062, 425), (1050, 470), (1025, 498), (985, 503)],
    [(1145, 337), (1157, 515), (1120, 505), (1085, 470), (1068, 425), (1075, 385), (1100, 350)], [(1151, 340), (1185, 345), (1220, 375), (1240, 420), (1240, 465), (1215, 505), (1170, 518)],
    [(1232, 283), (1305, 285), (1308, 350), (1340, 333), (1342, 350), (1312, 374), (1328, 525), (1270, 523), (1255, 500)],
    [(1400, 362), (1375, 368), (1340, 395), (1325, 435), (1340, 480), (1375, 518), (1410, 533), (1450, 530), (1480, 508), (1487, 490), (1470, 500), (1440, 512), (1415, 505), (1408, 470)],
    [(1406, 365), (1440, 372), (1470, 395), (1485, 425), (1487, 455), (1425, 460), (1412, 445)],
    [(1482, 375), (1550, 377), (1564, 547), (1515, 545), (1500, 530)], [(1566, 382), (1625, 383), (1638, 553), (1595, 552), (1580, 540)], [(1642, 390), (1660, 388), (1690, 393), (1705, 410), (1720, 568), (1670, 560), (1655, 540)]]


def cooperative_neon(t0, rail_m, line_d, light="#fff1dc"):
    """The signs of `_ASS` standing on a rail `rail_m` high from t0 on, 8.7 m long; the colour of the light is an estimate."""
    scale = 8.7 / 1570
    faces = []
    for shape in _ASS:
        points = []
        for x, y in shape:
            up = 425 + 0.0845 * x - y
            points.append((t0 + (x + 0.085 * up - 150) * scale, rail_m + up * scale))
        faces.append(Polygon(points).buffer(0))
    line = dict(line_m=[[0, line_d], [30, line_d]])
    corners = lambda ring: [[round(s, 3), round(y, 3)] for s, y in list(ring.coords)[:-1] for _ in (0, 1)]  # noqa: E731
    tubes = [face.buffer(-0.035, join_style="mitre") for face in faces]
    return [dict(line, depth_m=[0, 0.16], color="#e6e9ec", side="#2b3d6b", light=dict(color="#dfe3ee", strength=0.5), outlines_m=[corners(face.exterior) for face in faces]),
            dict(line, depth_m=[0, 0.16], strokes_m=[[*corners(t.exterior), corners(t.exterior)[0]] for t in tubes if t.geom_type == "Polygon"],
                 tube=dict(radius_m=0.014, sides=4, color="#ece6d6", out_m=0.18, light=dict(color=light, strength=3)))]


def rail(t0, t1, d, base, high=.95, color="#2f3133", step=.16, ends=0.0):
    """An iron railing along the front at depth d, with returns to the wall at `ends`."""
    bar = lambda a, b, c, e, y, z: dict(rect_m=[a, b, c, e], from_m=y, to_m=z, color=color, top=color)  # noqa: E731
    out = [bar(t0, t1, d - .02, d + .02, y, y + .05) for y in (base + .08, base + high - .05)]
    n = max(1, round((t1 - t0) / step))
    out += [bar(t - .012, t + .012, d - .012, d + .012, base, base + high) for k in range(n + 1) for t in [t0 + (t1 - t0) * k / n]]
    if ends:
        out += [bar(t - .02, t + .02, d, d + ends, y, y + .05) for t in (t0, t1) for y in (base + .08, base + high - .05)]
    return out


def balcony(t0, t1, level, deep=1.0, slab="#b9b4aa", color="#2f3133", step=.16):
    return [dict(rect_m=[t0, t1, -deep, 0], from_m=level - .16, to_m=level, color=slab, top=slab), *rail(t0 + .03, t1 - .03, -deep + .04, level, color=color, step=step, ends=deep - .06)]


def _noise(*key):
    """A fixed number from 0 to 1 for a key, so that leaves fall the same way in every build."""
    return zlib.crc32(repr(key).encode()) % 1000 / 1000


def foliage(boxes, d=0.0, size=.42, colors=("#5d7040", "#6b7d48", "#50643a", "#768650")):
    """Creeper on a wall: each [t0, t1, low, high] is broken into leafy tufts of uneven depth with a ragged edge."""
    out = []
    for a, b, low, high in boxes:
        n, m = max(1, round((b - a) / size)), max(1, round((high - low) / size))
        for i in range(n):
            for j in range(m):
                edge = i in (0, n - 1) or j in (0, m - 1)
                if edge and _noise("gap", a, low, i, j) < .33:
                    continue
                t, y, r = a + (i + .5) * (b - a) / n, low + (j + .5) * (high - low) / m, size * (.5 + .3 * _noise("size", a, low, i, j))
                t, y, k = t + .16 * (_noise("t", a, low, i, j) - .5), y + .16 * (_noise("y", a, low, i, j) - .5), int(4 * _noise("leaf", a, low, i, j))
                deep = _noise("deep", a, low, i, j)
                near, far = (d - r * (.8 + .7 * deep), d + r) if d < -1.5 else (d - .16 - .24 * deep, d + .12)      # a shrub in the garden is round, a creeper lies flat
                out.append(dict(rect_m=[round(v, 3) for v in (t - r * 1.2, t + r * 1.2, near, far)], from_m=round(y - r * 1.2, 3), to_m=round(y + r * 1.2, 3), color=colors[k % len(colors)], top=colors[(k + 1) % len(colors)], shape="bush"))
    return out


def bow(c, half, level, deep, slab="#b9b4aa", color="#2f3133", n=13, high=.95, power=.5):
    """A balcony with a curved front: narrow strips whose depth follows an arc."""
    out, step = [], 2 * half / n
    for k in range(n):
        t = c - half + k * step
        x = (t + step / 2 - c) / half
        e = -round(deep * (1 - x * x) ** power, 3)
        out += [dict(rect_m=[t, t + step, e, 0], from_m=level - .18, to_m=level, color=slab, top=slab), *(dict(rect_m=[t, t + step, e, e + .04], from_m=level + y, to_m=level + y + .05, color=color, top=color) for y in (.08, high - .05)),
                *(dict(rect_m=[t + o * step, t + o * step + .025, e, e + .03], from_m=level, to_m=level + high, color=color, top=color) for o in (0, .5))]
        if k and (gap := abs(e - last)) > .05:
            out.append(dict(rect_m=[t - .02, t + .02, min(e, last), min(e, last) + gap], from_m=level + high - .05, to_m=level + high, color=color, top=color))
        last = e
    return out


def mellow(value):
    """Strong colours read off photographs look louder on plain flat walls than on weathered ones; calm them."""
    if isinstance(value, dict):
        return {k: mellow(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [mellow(v) for v in value]
    if not (isinstance(value, str) and len(value) == 7 and value[0] == "#"):
        return value
    rgb = [int(value[i:i + 2], 16) for i in (1, 3, 5)]
    strength = (max(rgb) - min(rgb)) / max(max(rgb), 1)
    share = max(0.0, min(.3, (strength - .4) * 1.1))
    grey = .3 * rgb[0] + .59 * rgb[1] + .11 * rgb[2] + 14
    return "#" + "".join(f"{round(c + (grey - c) * share):02x}" for c in rgb)


PANE = "#4d5a62"                                              # the glass of plain.kit and of balconies' French windows


def quiet(p, way):
    """How the walls out of sight are furnished, read off the front: the same windows, frames and levels."""
    blocks, plinth, eave = p.get("blocks") or [], p.get("plinth_m", .5), p["eave_m"]
    glass = {PANE, "#4d575c", p["colors"].get("glass")}
    flat = [(a, b) for a, b in zip(blocks, blocks[1:]) if b.get("color") in glass and a["from_m"] <= b["from_m"] and a["to_m"] >= b["to_m"] and 0 < b["rect_m"][3] - b["rect_m"][2] < .25]
    panes = [(b["from_m"], b["to_m"] - b["from_m"], b["rect_m"][1] - b["rect_m"][0], a["color"]) for a, b in flat]
    rooms = [x for x in panes if .8 <= x[1] < 1.9 and x[2] >= .7 and x[0] > .6]
    levels = []
    for s in sorted(p.get("storeys") or [], key=lambda s: (s["sill_m"], -abs(s["width_m"] - 1.2) < 0, abs(s["width_m"] - 1.2))):
        if s["height_m"] >= .8 and not any(abs(s["sill_m"] - x["sill_m"]) < 1.9 for x in levels):
            levels.append({k: v for k, v in s.items() if k not in ("bays_t_m", "pediment", "apron", "arched")} | dict(height_m=min(s["height_m"], 1.8)))
    for sill, high, wide, frame in sorted(rooms, key=lambda x: abs(x[2] - 1.35)):
        if not any(abs(sill - x["sill_m"]) < 1.9 for x in levels) and sill + high < eave - .1:
            levels.append(dict(sill_m=round(sill, 2), height_m=round(high, 2), width_m=round(min(wide, 1.5), 2), frame=frame))
    if not levels:
        return None
    levels.sort(key=lambda x: x["sill_m"])
    out, frames = dict(levels=levels, seed=int(way[-4:])), [x[3] for x in panes]
    if frames:
        out["frame"] = max(frames, key=frames.count)
    small = [x for x in panes if x[1] < .7 and x[0] > levels[-1]["sill_m"] + levels[-1]["height_m"]]
    if small:
        out["small_m"] = [round(small[0][0], 2), round(small[0][1], 2)]
    if plinth >= 1.2 and levels[0]["sill_m"] > plinth:
        out["cellar_m"] = [round(plinth - .75, 2), .45]
    front = p.get("front") or {}
    doors = front.get("doors") or front.get("gate") or [a for a, b in zip(blocks, blocks[1:]) if b["from_m"] <= plinth + .6 and 1.8 <= b["to_m"] - b["from_m"] <= 2.7 and .7 <= b["rect_m"][1] - b["rect_m"][0] <= 1.6 and b["rect_m"][3] - b["rect_m"][2] < .25 and b["rect_m"][2] > -1.6]
    if not doors:
        out["door"] = True
        out["stairs"] = len(levels) > 1
    return out


def _rynek20():
    """Rynek Zygmunta Augusta 20 in brick of two colours, as the municipal monument card of 2025 shows it (front and west gable,
    spring 2025): the ground floor laid in even, alternating courses of red and yellow brick with yellow arches over the
    openings, the first floor plain red; in the west gable a stepped triangle of yellow brick rising from the string course
    round the three first-floor windows, off centre towards the square. The back is plastered (card text), of seven axes: a
    terrace on posts before the first floor of the two axes at the west end with a balcony door, a door on steps in the fourth.
    Frame: t along the square from the east, d southwards; the west gable is the right side."""
    from cegla import _box, banded_brick
    red, yellow, wide, deep = "#8c4b3c", "#cdb27e", 15.7, 12.1
    front = [(1.4, 1.35, 2.9, .8), (5.6, 1.35, 2.9, .8), (8.3, 1.35, 2.9, .8), (13.4, 1.35, 2.9, .8), (3.5, 1.15, 2.5), (10.9, 1.2, 2.5)]
    west = [(3.1, 1.2, 3.2, 1.3), (8.9, 1.7, 3.1)]
    out = []
    for side, line, a, b, holes in (("front", 0, 0, wide, front), ("right", wide, 0, deep, west)):
        out += banded_brick(side, line, a, b, 3.45, holes, plinth=None, cornice=False, brick=red, creams=(yellow,), band=.22, spacing=.24, low=.35, arch=yellow)
    for k in range(int((7.6 - 3.95) / .15)):                         # the stepped triangle of yellow brick, stepping a quarter brick a course
        y = 3.95 + .15 * k
        u0 = round((.3 + (3.2 - .3) * (y - 3.95) / 3.65) / .25) * .25
        u1 = round((12.0 - (12.0 - 3.2) * (y - 3.95) / 3.65) / .25) * .25
        if u1 - u0 > .2:
            out.append(_box("right", wide, u0, u1, 0, .02, y, y + .15, yellow, "brick"))
    out.append(dict(rect_m=[0, wide, deep, deep + .035], from_m=-.1, to_m=7.0, color="#cbbfae", top="#cbbfae"))   # the plastered back
    out += [dict(rect_m=[11.3, wide, deep, deep + 2.4], from_m=4.05, to_m=4.25, color="#8f877d", top="#8f877d")]  # the terrace on posts
    out += [dict(rect_m=[t, t + .2, deep + 2.1, deep + 2.3], from_m=0, to_m=4.05, color="#e6e1d6", top="#e6e1d6") for t in (11.4, 15.4)]
    out += [dict(rect_m=[11.3, wide, deep + 2.35, deep + 2.4], from_m=4.25, to_m=5.2, color="#2f2b28", top="#2f2b28")]
    return out


def writers(out, dates, view, note="Street front read off panoramas of 2018 and 2024"):
    """The two ways to write a house: `town` keeps the measured house and gives it a front, `block` composes it."""
    # street_kept.json: measured records of outlines that have left the map, but that a model is still made from
    auto = {e["target"].rsplit("-", 1)[1]: e for f in ("street_kept", "street_auto") for e in json.load(open(f"heritage/{f}.json"))}

    def keep(way, name, seen, params, recipe):
        old = auto.get(way)
        measured = old["evidence"].split(" Seen and estimated:")[0] if old else "Heights from the GUGiK surface model."
        sources = [s for s in (old or next(iter(auto.values())))["sources"] if "GUGiK" in s["name"]]
        first, last, why = dates[way]
        out.append(dict(target=f"building-osm-way-{way}", recipe=recipe, name=name, anchors=params.pop("anchors", None) or old["anchors"], params=mellow(params),
                        evidence=f"{measured} {note}: {seen} Opening sizes, the sides and the back are estimates. "
                                 f"Built, judged by eye only, between {first} and {last}: {why}.", sources=[*sources, view]))

    def town(way, name, seen, colors, drop=(), roof=None, **changes):
        """The measured house with its own front."""
        p = copy.deepcopy(auto[way]["params"]) if way in auto else dict(front_at="front", colors={}, roof={})
        for key in ("string_courses_m", "ground_m", "walls", *drop):
            p.pop(key, None)
        base = {k: v for k, v in p["colors"].items() if k in ("glass", "chimney", "stone", "rail")}
        wall = colors["wall"]
        p["colors"] = dict(base, side=wall, gable=wall, trim=wall, frame="#f1efe8")
        p["colors"].update(colors)
        p.update(changes)
        if roof:
            p["roof"].update(roof)
        if roof and "parts" in roof and "annexes" not in changes:  # a lower roof means lower walls under it
            lows = [q for q in roof["parts"] if q.get("rect_m") and q.get("eave_m", 99) < p["eave_m"] - .6]
            if lows:
                p["annexes"] = [dict(rect_m=[a - .3, b + .3, c - .3 if c <= .1 else c, d if any(abs(o["rect_m"][2] - d) < .3 for o in roof["parts"] if o.get("rect_m")) else d + .3], height_m=q["eave_m"]) for q in lows for a, b, c, d in [q["rect_m"]]]  # outlines are never quite square
                p["roof"]["parts"] = [q for q in roof["parts"] if not (q in lows and q["kind"] == "flat")]
        ridges = [q["ridge_m"] for q in p["roof"].get("parts", []) if q.get("ridge_m")]
        if ridges and "chimneys" not in changes:  # the surveyed top is often the chimney's own, or an aerial's
            for c in p.get("chimneys") or []:
                c["top_m"] = round(min(c["top_m"], max(ridges) + .9), 2)
        p["colors"].setdefault("panes", [PANE])
        if "quiet_sides" not in p and (furnished := quiet(p, way)):
            p["quiet_sides"] = furnished
        keep(way, name, seen, p, "town_house")

    def block(way, name, seen, **p):
        keep(way, name, seen, dict(front_at="front", base_m=p.pop("base_m", .1), **p), "estate_block")

    return town, block


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW)

    white = dict(surround="#f6f3ea")
    # ---- south-east side
    town("244869345", "Kamienica, Rynek Zygmunta Augusta 5",
         "cream plaster with wide grooves, two tall French windows behind small railings in a gabled attic, two wide windows below and a shop on the ground floor.",
         dict(wall="#e7e0cf", side="#d9ccb0", gable="#d9ccb0", trim="#cfc6b2", plinth="#b4aa98", roof="#5b5c5c", frame="#5a4a3e", glass="#4d565a", rail="#4a4d50", door="#3d3a37"),
         storeys=[dict(sill_m=.7, height_m=2.3, width_m=1.9, bays_t_m=[1.7]), dict(sill_m=4.5, height_m=1.5, width_m=1.5, bays_t_m=[1.45, 4.3])],
         front=dict(doors=[dict(t_m=4.55, width_m=1.3, height_m=2.5, steps=2)],
                    balconies=[dict(t_m=t, width_m=1.25, level_m=7.55, depth_m=.3) for t in (1.75, 3.95)],
                    gables=[dict(t0_m=.45, t1_m=5.25, eave_m=10.35, peak_m=11.5, kind="gable", openings=[dict(width_m=.95, height_m=2.05, sill_m=7.6, offset_m=o) for o in (-1.1, 1.1)])]),
         string_courses_m=[3.75, 5.2, 6.35], blank=["left", "right"])
    block("244869342", "Dwa pawilony, Rynek Zygmunta Augusta 6", "a dark green timber kiosk with an awning and a yellow plastered one with a wide glazed front.",
          colors=dict(wall="#4b3d30", roof="#6b4a3c", trim="#d8c9a0", frame="#e6e1d2", glass="#59656a", plinth="#8d8a82", base="#4b3d30", sheet="#6b4a3c"),
          bodies=[dict(rect_m=[0, 4.5, 0, 5.2], height_m=3.2, color="#3c4a36"), dict(rect_m=[4.5, 9.1, .2, 5.2], height_m=3.0, color="#e0b552")],
          blocks=[dict(rect_m=[0, 4.5, -1.3 + .26 * k, -1.3 + .26 * (k + 1)], from_m=2.25 + .1 * k, to_m=2.31 + .1 * k, color=c, top=c) for k, c in enumerate(("#d9c9a2", "#8f7a52") * 2 + ("#d9c9a2",))]
          + [dict(rect_m=[0, 4.5, -.12, 5.2], from_m=3.2, to_m=3.36, color="#8a4636", top="#8a4636"), dict(rect_m=[4.5, 9.1, .05, 5.2], from_m=3.0, to_m=3.14, color="#9a8a66", top="#8d8a84")],
          stacks=[win(2.3, 3.4, 1.05, 1.15), win(6.2, 2.4, .9, 1.7), door(8.2, 1.0, 2.2, color="#8a8f90")])
    town("244870152", "Miejski Dom Kultury, Rynek Zygmunta Augusta 9", "light plaster, white surrounds, a red-brown plinth, a tall three-part window at the left and two string courses.",
         dict(wall="#e2ddd0", trim="#f4f1e8", surround="#f7f5ee", plinth="#7d5446", roof="#66504a", frame="#f4f2ec", door="#b9bcbc", glass="#56646c"),
         plinth_m=.75, string_courses_m=[4.15, 4.95], cornice=dict(height_m=.35),
         storeys=[dict(sill_m=.85, height_m=2.35, width_m=1.9, bays_t_m=[8.4, 11.2]), dict(sill_m=5.4, height_m=1.75, width_m=1.1, surround=True, bays_t_m=[2.3, 5.2, 8.3, 11.3])],
         front=dict(doors=[dict(t_m=2.0, width_m=2.5, height_m=2.9, color="#56646c"), dict(t_m=5.0, width_m=1.1, height_m=2.4)]))
    town("244870155", "Kamienica, Rynek Zygmunta Augusta 10", "cream plaster with white quoins, six windows in white surrounds, large shop windows over a red-brown terrace with a ramp, a gateway at the right.",
         dict(wall="#e6ddc4", trim="#f5f2e8", surround="#f7f5ee", plinth="#7a4a3c", roof="#664d45", frame="#f4f2ec", door="#cfd2d0", glass="#56646c", stone="#7a4a3c"),
         plinth_m=.85, string_courses_m=[4.35], cornice=dict(height_m=.4),
         storeys=[dict(sill_m=1.15, height_m=2.2, width_m=2.3, bays_t_m=[2.1, 9.4]), dict(sill_m=5.35, height_m=1.75, width_m=1.1, surround=True, bays_t_m=[1.25, 3.4, 5.55, 7.7, 9.85, 12.0])],
         front=dict(doors=[dict(t_m=5.9, width_m=1.5, height_m=3.2)], gate=dict(t_m=12.0, width_m=2.2, height_m=2.9)),
         blocks=[dict(rect_m=[3.2, 10.6, -1.5, 0], from_m=-.4, to_m=.8, color="#7a4a3c", top="#8c5c4c"), *rail(3.2, 10.6, -1.46, .8),
                 *(dict(rect_m=[3.2 - .3 * (k + 1), 3.2 - .3 * k, -1.5, 0], from_m=-.4, to_m=.8 - .16 * (k + 1), color="#7a4a3c", top="#8c5c4c") for k in range(4)),
                 *(dict(rect_m=[-.06, .4, -.07, 0], from_m=y, to_m=y + .3, color="#f5f2e8", top="#f5f2e8") for y in [.9 + .62 * k for k in range(12)])])
    town("244870154", "Kamienica, Rynek Zygmunta Augusta 11 (róg Wojska Polskiego)",
         "the end of the same row: cream plaster, white quoins at the corner, a balcony over the shop, a red-brown terrace with black railings.",
         dict(wall="#e6ddc4", trim="#f5f2e8", surround="#f7f5ee", plinth="#7a4a3c", roof="#664d45", frame="#f4f2ec", door="#cfd2d0", glass="#56646c", stone="#7a4a3c", rail="#2f3133"),
         plinth_m=.85, string_courses_m=[4.35], cornice=dict(height_m=.4),
         storeys=[dict(sill_m=1.15, height_m=2.2, width_m=2.2, bays_t_m=[2.2, 6.0]), dict(sill_m=5.3, height_m=1.8, width_m=1.1, surround=True, bays_t_m=[1.6, 4.2, 6.8, 9.3, 11.8])],
         front=dict(doors=[dict(t_m=9.0, width_m=1.5, height_m=3.2)], balconies=[dict(t_m=6.8, width_m=2.3, level_m=5.05, depth_m=.9)]),
         blocks=[dict(rect_m=[1.0, 10.8, -1.5, 0], from_m=-.4, to_m=.8, color="#7a4a3c", top="#8c5c4c"), *rail(1.0, 10.8, -1.46, .8),
                 *(dict(rect_m=[10.8 + .3 * k, 10.8 + .3 * (k + 1), -1.5, 0], from_m=-.4, to_m=.8 - .16 * (k + 1), color="#7a4a3c", top="#8c5c4c") for k in range(4)),
                 *(dict(rect_m=[12.85, 13.32, -.07, 0], from_m=y, to_m=y + .3, color="#f5f2e8", top="#f5f2e8") for y in [.9 + .62 * k for k in range(12)])])
    # ---- south-west side
    red = "#8a4a3b"
    town("244868318", "Kamienica, Rynek Zygmunta Augusta 13", "warm yellow plaster with white surrounds and a white string course, two flights of red steps with steel rails, low cellar windows.",
         dict(wall="#dfc274", trim="#f3eedd", surround="#f6f2e4", plinth="#8f4a3a", roof="#54524f", frame="#e8e2d2", door="#5d4a34", glass="#4d5557"),
         plinth_m=.95, string_courses_m=[4.75], cornice=dict(height_m=.4),
         storeys=[dict(sill_m=1.7, height_m=2.0, width_m=1.35, surround=True, bays_t_m=[1.5, 5.9, 8.1]), dict(sill_m=5.7, height_m=1.8, width_m=1.1, surround=True, bays_t_m=[1.5, 3.7, 5.9, 8.1, 10.4])],
         front=dict(doors=[]),
         blocks=[*stairs(2.3, 4.9, .95, 5, red, pad=.9), *stairs(9.1, 11.7, .95, 5, red, pad=.9), *rail(2.3, 2.34, -.88, .95), *rail(4.86, 4.9, -.88, .95), *rail(9.1, 9.14, -.88, .95), *rail(11.66, 11.7, -.88, .95),
                 *(b for t in (3.6, 10.4) for b in (dict(rect_m=[t - .78, t + .78, -.05, 0], from_m=.95, to_m=3.72, color="#f6f2e4", top="#f6f2e4"), dict(rect_m=[t - .6, t + .6, -.09, 0], from_m=.95, to_m=3.5, color="#5d4a34", top="#5d4a34"),
                                                    dict(rect_m=[t - .42, t + .42, -.12, 0], from_m=1.5, to_m=3.35, color="#4d5557", top="#4d5557")))])
    mint, rose = "#86cdb3", "#ddcdbd"
    ground = [win(t, 1.25, 1.5, 1.9, surround=True) for t in (1.6, 4.2, 6.7, 9.2)]
    ground += [win(t, w, 1.1, 2.4) for t, w in ((12.5, 1.9), (15.2, 2.0), (18.2, 2.2), (23.6, 1.4), (26.0, 1.5))] + [door(21.1, 1.3, 2.6, .9, "#5b4436")]
    upper = [win(t, 1.1, 5.3, 1.75, surround=True) for t in (1.6, 4.2, 9.2, 12.4, 14.7, 17.0, 19.3, 23.6, 26.0)] + [door(t, 1.1, 2.3, 4.85, "#56626a") for t in (6.7, 21.4)]
    block("244868322", "Dwie kamienice, Rynek Zygmunta Augusta 15", "two town houses under one roof: the left one mint green, the right one a pale pinkish beige, each with a balcony; a brick plinth and a railed terrace.",
          colors=dict(wall=mint, roof="#55565a", trim="#eef0e6", frame="#f4f2ec", glass="#4f5b60", plinth="#8a4e3f", base=mint, sheet="#4d4f52"),
          bodies=[dict(rect_m=[0, 10.7, 0, 14], height_m=8.3, color=mint, plinth_m=.9, bands=[[4.4, 4.62, "#eef0e6", .08], [7.95, 8.3, "#eef0e6", .14]]),
                  dict(rect_m=[10.7, 27.6, 0, 14], height_m=8.3, color=rose, plinth_m=.9, bands=[[4.4, 4.62, "#8f8378", .06], [7.95, 8.3, "#b7a797", .14]])],
          roofs=[dict(rect_m=[0, 27.5, 0, 13.7], kind="gable", ridge="parallel", eave_m=8.3, ridge_m=11.9, overhang_m=.35, gable=rose)],
          blocks=[*balcony(5.5, 7.9, 4.85), *balcony(20.1, 22.7, 4.85), dict(rect_m=[0, 10.7, -.05, 0], from_m=0, to_m=.9, color="#8a4e3f", top="#8a4e3f"),
                  dict(rect_m=[11.2, 24.6, -1.6, 0], from_m=-.4, to_m=.85, color="#8a4e3f", top="#9a6252"), *rail(11.2, 24.6, -1.56, .85),
                  *(dict(rect_m=[24.6 + .3 * k, 24.6 + .3 * (k + 1), -1.6, 0], from_m=-.4, to_m=.85 - .17 * (k + 1), color="#8a4e3f", top="#9a6252") for k in range(4)),
                  dict(rect_m=[2.3, 9.9, -2.6, 0], from_m=-.4, to_m=.35, color="#8a4e3f", top="#9a6252"), *rail(2.3, 9.9, -2.56, .35, ends=2.5),
                  *(dict(rect_m=[t - .45, t + .45, 6.2, 7.0], from_m=10.5, to_m=12.9, color="#77706a", top="#8d8a84") for t in (5.5, 17.5, 25.5))],
          stacks=ground + upper)
    town("244872934", "Dom parterowy, Rynek Zygmunta Augusta 19", "a low house of sand-coloured plaster, a red-brown plinth, four windows with white frames, a door with steps at the left and a white one at the right.",
         dict(wall="#d5cbb1", trim="#e6dfca", plinth="#8c4a3c", roof="#9a9b98", frame="#f6f4ee", door="#d9d8d0", stone="#b98f5a", glass="#545f63"),
         plinth_m=.45, storeys=[dict(sill_m=1.35, height_m=1.75, width_m=1.05, bays_t_m=[3.3, 5.6, 7.7, 9.9])],
         front=dict(doors=[dict(t_m=1.0, width_m=1.2, height_m=2.5, steps=2, color="#cfd3d2"), dict(t_m=12.0, width_m=1.0, height_m=2.4, steps=1, color="#ecebe4")]))
    town("244872933", "Kamienica z cegły, Rynek Zygmunta Augusta 20 (róg Polnej)", "dark red brick with a corbelled band between the floors and a brick cornice, six tall windows above, two shops below.",
         dict(wall="#8c4b3c", trim="#7a3f33", surround="#7a3f33", plinth="#6f5a50", roof="#77604f", frame="#d9cdbd", door="#4a3a30", glass="#4d5457", chimney="#7a4a3c"),
         walls="brick", plinth_m=.35, string_courses_m=[3.75, 4.1, 4.4], cornice=dict(height_m=.45, dentils=True),
         storeys=[dict(sill_m=.8, height_m=2.1, width_m=1.35, surround=True, bays_t_m=[1.4, 5.6, 8.3, 13.4]), dict(sill_m=4.95, height_m=1.75, width_m=1.0, surround=True, bays_t_m=[1.5, 3.8, 6.1, 8.4, 10.7, 13.0])],
         front=dict(doors=[dict(t_m=3.5, width_m=1.15, height_m=2.5, steps=1), dict(t_m=10.9, width_m=1.2, height_m=2.5, steps=1)]),
         facades=dict(right=dict(bays_m=[2.0, 4.6, 7.2, 9.8], color="#8c4b3c"),
                      back=dict(plain=True, openings=[dict(at_m=m, width_m=1.1, sill_m=s, height_m=1.5) for m in (1.25, 3.45, 5.6, 7.8, 10.0, 12.2, 14.4) for s in (1.0, 4.9) if (m, s) not in ((7.8, 1.0), (1.25, 4.9))]
                                + [dict(at_m=7.8, width_m=1.0, sill_m=0, height_m=2.3, steps=2), dict(at_m=1.25, width_m=1.0, sill_m=4.3, height_m=2.3)])),
         blocks=_rynek20())
    # ---- north-west side
    town("241440043", "Dom parterowy, Rynek Zygmunta Augusta 21 (róg Polnej)", "a low corner house of weathered grey-brown plaster with a dark foot, four windows with white frames, a grey corrugated roof with two chimneys.",
         dict(wall="#a3947f", trim="#8d7f6c", plinth="#75675a", roof="#7b7871", frame="#f2f0ea", door="#75675a", chimney="#6d5a4d", glass="#3f484b"),
         plinth_m=.8, eave_m=4.9, storeys=[dict(sill_m=1.5, height_m=1.75, width_m=1.2, bays_t_m=[1.8, 4.6, 7.4, 10.2])], front=dict(doors=[]),
         facades=dict(left=dict(bays_m=[2.0, 5.0, 8.0], color="#a3947f")))
    town("241440037", "Kamienica, Rynek Zygmunta Augusta 22 (róg Kopernika)",
         "a long white house with blue-grey dressings: dentils, a double string course, dark brown windows and doors below, an arched attic over a wide carved gate, two balconies, a dark sheet roof with a hip towards Kopernika.",
         dict(wall="#e6e7ec", side="#cfcddb", trim="#b9bcc8", surround="#f5f5f7", plinth="#8c6152", roof="#565a60", frame="#f4f4f4", door="#6f3322", glass="#4a4f57", rail="#2b2d30"),
         plinth_m=.75, string_courses_m=[4.1, 4.75], cornice=dict(height_m=.55, dentils=True),
         storeys=[dict(sill_m=.95, height_m=2.45, width_m=1.25, surround=True, bays_t_m=[2.0, 4.1, 8.4, 10.5, 17.6, 20.0, 24.9, 27.0]),
                  dict(sill_m=5.35, height_m=1.75, width_m=1.05, surround=True, lintel=True, bays_t_m=[2.0, 4.1, 6.2, 8.4, 10.5, 13.6, 17.6, 20.0, 22.4, 24.9, 27.0])],
         front=dict(doors=[dict(t_m=6.2, width_m=1.35, height_m=2.7, steps=3), dict(t_m=13.6, width_m=2.9, height_m=3.1, arched=True, steps=0),
                           dict(t_m=22.4, width_m=1.4, height_m=2.8, steps=3)],
                    balconies=[dict(t_m=13.6, width_m=3.0, level_m=5.0, depth_m=.9), dict(t_m=22.4, width_m=2.6, level_m=5.0, depth_m=.9)],
                    gables=[dict(t0_m=11.7, t1_m=15.6, eave_m=8.5, peak_m=10.3, kind="arched", roundel_m=1.0, plain=True)]),
         roof=dict(parts=[dict(kind="flat")]),                                                  # a gable towards no. 21, a hip towards Kopernika
         blocks=[dict(rect_m=[0, 28.9, -.4, 13.6], from_m=8.08, to_m=11.77, color="#565a60", top="#565a60", shape="tent", plan_m=[[0, -.4], [28.9, -.4], [28.9, 13.6], [0, 13.6]], ridge_m=[[0, 6.6], [21.5, 6.6]])],
         facades=dict(right=dict(bays_m=[2.2, 5.2, 8.2, 11.2], color="#d7d6e0")))
    town("241440045", "Dom z cegły, Rynek Zygmunta Augusta 24 (róg Kopernika)", "dark plum brick above a paler brick ground floor, wide windows, a shop door with steps, a gateway at the right, a red-brown sheet roof.",
         dict(wall="#845049", trim="#6f453f", plinth="#7d7468", roof="#8f4a3e", ground="#a68d76", frame="#f1efe8", door="#8d8f8d", rail="#3a3633", glass="#4d575b"),
         walls="brick", plinth_m=.5, ground_m=3.7,
         storeys=[dict(sill_m=.95, height_m=2.0, width_m=1.7, bays_t_m=[1.5, 6.3]), dict(sill_m=4.75, height_m=1.5, width_m=1.5, bays_t_m=[1.5, 4.0, 6.5, 9.2])],
         front=dict(doors=[dict(t_m=3.9, width_m=1.2, height_m=2.4, steps=4)], gate=dict(t_m=9.1, width_m=2.6, height_m=2.8)))
    brick = "#6f463b"
    glass = [win(t, 1.16, s, hh, out_m=.05) for t in (2.2, 3.4, 4.6, 5.8, 20.5, 21.7, 22.9) for s, hh in ((.6, 2.6), (4.55, 2.6), (7.25, 2.6))]
    block("244873559", "Biurowiec i hotel, Rynek Zygmunta Augusta 27", "a brown brick middle with a wide entrance, grey plaster corners with walls of dark glass, a dark eave.",
          colors=dict(wall="#8f8f8d", roof="#47494c", trim="#3b3e42", frame="#2c2f33", glass="#36424c", plinth="#7a4034", base="#8f8f8d", sheet="#3b3e42"),
          bodies=[dict(rect_m=[0, 25.1, 0, 13.2], height_m=10.3), dict(rect_m=[0, 8.8, 13.1, 30.7], height_m=10.3)],
          blocks=[dict(rect_m=[6.6, 19.8, -.14, .3], from_m=0, to_m=9.95, color=brick, top=brick, pattern="brick"), dict(rect_m=[-.3, 25.4, -.55, 13.4], from_m=10.0, to_m=10.4, color="#3b3e42", top="#47494c"),
                  dict(rect_m=[0, 25.1, -.06, 0], from_m=0, to_m=.6, color="#7a4034", top="#7a4034"), *stairs(10.6, 16.2, .6, 3, "#8d8c88", pad=1.4)],
          stacks=glass + [win(t, 1.25, 7.6, 1.7, out_m=.18) for t in (8.5, 11.6, 14.7, 17.8)] + [win(t, 1.25, 4.5, 1.7, out_m=.18) for t in (8.5, 11.6, 14.7, 17.8)]
          + [win(t, 1.2, .65, 2.6, out_m=.18) for t in (12.2, 13.4, 14.6)] + [win(d, 1.4, s, 1.7, side=side) for side, ds in (("left", (3, 6.5, 10, 14, 18, 22, 26)), ("right", (3, 6.5, 10))) for d in ds for s in (1.2, 4.5, 7.6)])
    # ---- north-east side
    town("244872038", "Kamienica, Rynek Zygmunta Augusta 29 (róg Wierzbnej)", "smooth white plaster, dark window sills, two large dormers with French windows and railings, a balcony over the entrance at the right, a dark sheet roof.",
         dict(wall="#efefec", trim="#e2e2de", plinth="#8a8a86", roof="#45494d", frame="#f7f7f5", door="#cfd4d2", glass="#4b5559", rail="#2b2d30", stone="#b5aa94"),
         plinth_m=.45, cornice=dict(height_m=.35),
         storeys=[dict(sill_m=1.2, height_m=1.95, width_m=1.15, bays_t_m=[2.0, 4.4, 6.7, 8.9, 13.2]), dict(sill_m=5.2, height_m=1.8, width_m=1.1, bays_t_m=[2.0, 4.4, 6.7, 8.9, 11.3, 13.2])],
         front=dict(doors=[dict(t_m=11.1, width_m=1.5, height_m=2.6, steps=2)], balconies=[dict(t_m=11.9, width_m=3.4, level_m=4.6, depth_m=1.0)]),
         facades=dict(left=dict(bays_m=[3.0, 6.5, 10.0], color="#e4e4e0")),
         blocks=[b for t in (3.6, 10.0) for b in (dict(rect_m=[t - 1.25, t + 1.25, .9, 5.2], from_m=7.9, to_m=10.9, color="#efefec", top="#45494d"),
                                                  dict(rect_m=[t - 1.5, t + 1.5, .55, 6.0], from_m=10.9, to_m=11.08, color="#34383c", top="#45494d"),
                                                  dict(rect_m=[t - .72, t + .72, .84, .9], from_m=8.45, to_m=10.55, color="#f7f7f5", top="#f7f7f5"), dict(rect_m=[t - .6, t + .6, .8, .9], from_m=8.55, to_m=10.42, color="#4b5559", top="#4b5559"),
                                                  dict(rect_m=[t - .03, t + .03, .78, .9], from_m=8.55, to_m=10.42, color="#f7f7f5", top="#f7f7f5"), *rail(t - .8, t + .8, .62, 8.4, color="#2b2d30", step=.13, ends=.25))])
    pebble = "#b3a48e"
    block("244872037", "Dwa domy, Rynek Zygmunta Augusta 30", "two houses: the left one white with a long balcony, red tiled steps and a wide dark dormer, the right one in pebble-dash on a fieldstone foot, with a gateway and a timber loggia in the roof.",
          base_m=4.6, colors=dict(wall="#efeeea", roof="#4c4f52", trim="#deddd6", frame="#f4f3ee", glass="#4d585c", plinth="#8d4a3c", base="#d9d5c9", sheet="#4c4f52", door="#5d4a3e"),
          bodies=[dict(rect_m=[0, 7.0, 0, 13.4], height_m=7.9, bands=[[7.6, 7.9, "#deddd6", .12]]), dict(rect_m=[7.0, 14.2, 0, 13.4], height_m=8.2, color=pebble)],
          roofs=[dict(rect_m=[0, 7.0, 0, 13.4], kind="gable", ridge="parallel", eave_m=7.9, ridge_m=12.0, overhang_m=.35, gable="#e4e3dd"),
                 dict(rect_m=[7.0, 14.2, 0, 13.4], kind="gable", ridge="parallel", eave_m=8.2, ridge_m=12.2, overhang_m=.35, gable=pebble)],
          blocks=[*balcony(1.6, 6.3, 4.35, 1.1, color="#5c6a66"), dict(rect_m=[0, 7.0, -.05, 0], from_m=0, to_m=.45, color="#8d4a3c", top="#8d4a3c"), *stairs(1.9, 5.6, .45, 2, "#9a4f3f"),
                  dict(rect_m=[1.2, 6.0, 1.0, 5.0], from_m=8.2, to_m=10.6, color="#43474b", top="#43474b"), dict(rect_m=[1.5, 5.7, .93, 1.0], from_m=9.0, to_m=10.3, color="#8f9da3", top="#8f9da3"),
                  *(dict(rect_m=[t - .04, t + .04, .9, 1.0], from_m=9.0, to_m=10.3, color="#f4f3ee", top="#f4f3ee") for t in (1.5, 2.9, 4.3, 5.7)),
                  dict(rect_m=[7.0, 14.2, -.07, 0], from_m=0, to_m=.75, color="#8f857a", top="#8f857a"), dict(rect_m=[8.6, 13.4, .5, 4.8], from_m=8.2, to_m=10.9, color="#5b3a29", top="#4c4f52"),
                  dict(rect_m=[8.2, 13.8, -.2, 5.0], from_m=10.9, to_m=11.05, color="#5f4a3c", top="#4c4f52"), *rail(8.4, 13.6, .05, 8.3, color="#6b4530", step=.3)],
          stacks=[win(1.2, 1.2, 1.1, 1.8), door(2.9, 1.2, 2.5, .45), win(4.9, 1.7, .8, 2.2), win(1.0, 1.0, 5.2, 1.7), door(2.9, 1.3, 2.3, 4.4, "#4d585c"), win(5.2, 1.4, 5.1, 1.8),
                  dict(side="front", at_m=8.9, kind="gate", width_m=2.6, height_m=2.9), win(12.2, 2.0, .85, 2.0), door(10.9, .95, 2.4), win(8.9, 1.7, 5.2, 1.5), win(12.1, 1.7, 5.2, 1.5)]
          + [win(t, 1.3, s, 1.5, side="back") for t in (2, 5, 9, 12) for s in (1.2, 5.2)])
    block("244872034", "Dwa domy, Rynek Zygmunta Augusta 31", "two houses round a gateway: a cream one with a tall attic at the left, a white one at the right with a curved brown balcony over a flower shop.",
          colors=dict(wall="#e8dcc3", roof="#6f5a50", trim="#cfc4ac", frame="#f1efe8", glass="#4f5a5d", plinth="#b7a98f", base="#e8dcc3", sheet="#57504b", door="#6b5343"),
          bodies=[dict(rect_m=[0, 7.9, 0, 13.1], height_m=8.2), dict(rect_m=[7.9, 13.7, 0, 13.1], height_m=7.5, color="#ecebe6")],
          roofs=[dict(rect_m=[0, 7.9, 0, 13.0], kind="gable", ridge="parallel", eave_m=8.2, ridge_m=12.2, overhang_m=.3, gable="#e8dcc3"),
                 dict(rect_m=[7.9, 13.6, 0, 13.0], kind="gable", ridge="parallel", eave_m=7.5, ridge_m=11.9, overhang_m=.3, gable="#ecebe6")],
          blocks=[dict(rect_m=[.5, 5.4, .05, 5.0], from_m=8.2, to_m=10.7, color="#e8dcc3", top="#6f5a50"), dict(rect_m=[.3, 5.6, -.2, 5.2], from_m=10.7, to_m=10.88, color="#57504b", top="#6f5a50"),
                  *(b for t in (1.8, 4.1) for b in (dict(rect_m=[t - .65, t + .65, 0, .05], from_m=8.75, to_m=10.25, color="#f1efe8", top="#f1efe8"), dict(rect_m=[t - .55, t + .55, -.03, .05], from_m=8.85, to_m=10.15, color="#4f5a5d", top="#4f5a5d"))),
                  *balcony(9.3, 13.5, 4.0, 1.05, slab="#7a4a40", color="#7a4a40", step=.14), dict(rect_m=[11.2, 13.0, -.5, 0], from_m=-.4, to_m=.17, color="#8f7a68", top="#8f7a68"), dict(rect_m=[7.85, 13.65, -.4, 0], from_m=7.42, to_m=7.56, color="#8a4a3c", top="#8a4a3c"),
                  *(b for k, c in enumerate(("#b84a56", "#d9d6cf", "#8f4d7a", "#c9643f", "#d9a0b0", "#7d9a52")) for b in [dict(rect_m=[8.9 + .4 * k, 9.2 + .4 * k, -.75, -.4], from_m=0, to_m=.42, color=c, top=c)])],
          stacks=[win(2.7, 2.6, .7, 2.2), door(5.0, 1.0, 2.5), win(1.8, 1.3, 5.0, 1.6), win(4.6, 1.3, 5.0, 1.6), dict(side="front", at_m=7.0, kind="gate", width_m=1.7, height_m=2.8),
                  win(10.2, 1.7, .6, 2.3), door(12.1, 1.0, 2.6, .17, "#8d9496"), win(10.2, 1.2, 4.9, 1.5), door(12.2, 1.4, 2.2, 4.05, "#4f5a5d")] + [win(t, 1.3, s, 1.5, side="back") for t in (2, 5, 9, 12) for s in (1.2, 5.0)])
    town("244872036", "Dom ze sklepami, Rynek Zygmunta Augusta 32", "a plain light grey house on a raised grey plinth with cellar windows, a door between two shop windows.",
         dict(wall="#dcdcd8", trim="#c6c6c1", plinth="#8e9091", roof="#54585c", frame="#f4f4f2", door="#9aa0a2", stone="#a8a7a2", glass="#4d585d"),
         plinth_m=.95, storeys=[dict(sill_m=1.25, height_m=1.9, width_m=1.6, bays_t_m=[1.25, 5.2]), dict(sill_m=4.9, height_m=1.5, width_m=1.35, bays_t_m=[1.25, 3.2, 5.2])],
         front=dict(doors=[dict(t_m=3.2, width_m=1.2, height_m=2.4, steps=4)]))
    town("244872039", "Kamienica, Rynek Zygmunta Augusta 33", "pale yellow plaster, a grooved ground floor with tall windows and two doors over brown steps, three storeys with balconies, a gateway at the right.",
         dict(wall="#e9e0b8", trim="#f2eedb", surround="#f5f2e4", plinth="#6d4b44", roof="#57585a", frame="#f1f1ee", door="#9ba1a3", stone="#7a4a42", glass="#4d585d", rail="#33363a"),
         plinth_m=.4, string_courses_m=[3.85], rustication=dict(to_m=3.8, step_m=.55, color="#cfc59c"), cornice=dict(height_m=.35),
         storeys=[dict(sill_m=.9, height_m=2.2, width_m=1.25, bays_t_m=[1.7, 3.9, 9.6]), dict(sill_m=4.7, height_m=1.7, width_m=1.2, bays_t_m=[1.8, 4.3, 7.2, 10.1, 12.7]), dict(sill_m=7.8, height_m=1.6, width_m=1.2, bays_t_m=[1.8, 4.3, 7.2, 10.1, 12.7])],
         front=dict(doors=[dict(t_m=6.1, width_m=1.6, height_m=2.7, steps=2), dict(t_m=7.95, width_m=1.0, height_m=2.7, steps=2)], gate=dict(t_m=12.6, width_m=2.5, height_m=2.9),
                    balconies=[dict(t_m=7.2, width_m=3.4, level_m=4.35, depth_m=.9), dict(t_m=7.2, width_m=3.4, level_m=7.45, depth_m=.9)]))
    ribbon = [win(8.3 + 1.2 * k, 1.12, s, hh) for k in range(15) for s, hh in ((1.15, 2.95), (5.35, 2.55))]
    iron = "#a9b2b8"
    block("244831443", "Dom handlowy, Rynek Zygmunta Augusta 36", "a department store of grey panels: the entrance at the left, a ribbon of glass above and a glazed ground floor, a pale band between them. On the roof the steel frame of a longer sign, "
          "empty but for the neon ASS społem at its right end: white boxes with glass tubes round their edges, as in the cooperative's own photographs and Street View of October 2023. "
          "That it glows was told by the site's owner on 2026-12-22; the white of the light and its strength are estimates. The other shop signs are left out.",
          base_m=7.9, colors=dict(wall="#b3aca4", roof="#6b6d6f", trim="#e9ebe8", frame="#eceeed", glass="#5d7078", plinth="#8c8980", base="#b3aca4", sheet="#c9cbc9"),
          bodies=[dict(rect_m=[0, 24.4, 1.0, 17], height_m=8.8), dict(rect_m=[0, 29.2, 0, 13.2], height_m=8.7, bands=[[8.45, 8.7, "#d5d7d5", .1]])],
          blocks=[dict(rect_m=[7.4, 27.0, -.1, 0], from_m=4.25, to_m=5.1, color="#e9ebe8", top="#e9ebe8"), *(dict(rect_m=[t, t + .04, -.03, 0], from_m=.5, to_m=8.4, color="#8b857e", top="#8b857e") for t in (.1, 1.9, 3.7, 5.5, 7.3)),
                  *(dict(rect_m=[0, 7.4, -.03, 0], from_m=y, to_m=y + .04, color="#8b857e", top="#8b857e") for y in (3.2, 4.5, 5.8, 7.1)),
                  *(dict(rect_m=[a, b, .5, .55], from_m=y, to_m=y + .05, color=iron, top=iron) for a, b, y in ((.85, 29.0, 9.45), (.85, 9.35, 10.2), (10.8, 13.65, 10.2), (13.65, 16.0, 10.55), (16.0, 18.5, 10.2), (20.4, 29.0, 10.2))),
                  *(dict(rect_m=[t, t + .05, .5, .55], from_m=8.7, to_m=top, color=iron, top=iron) for t, top in [(.85, 10.25), (3.0, 10.25), (5.1, 10.25), (7.2, 10.25), (9.3, 10.25), (10.8, 10.25), (13.65, 10.6), (15.95, 10.6), (18.45, 10.25), (20.4, 10.25), (22.6, 9.5), (24.8, 9.5), (26.9, 9.5), (28.95, 9.5)]),
                  *stairs(1.6, 7.0, .35, 2, "#a9a49b", pad=1.2), *rail(8.0, 10.6, -.9, .0)],
          signs=cooperative_neon(20.35, 9.45, .48),
          stacks=[win(t, 1.2, .4, 2.5) for t in (3.0, 4.25, 5.5)] + ribbon + [win(d, 1.6, 5.4, 1.8, side="left") for d in (4, 8, 12)])
    block("244829125", "Dom ze sklepem, Rynek Zygmunta Augusta 34", "a plain two-storey house of cream plaster with brown upper windows, a black balcony in the middle and two shop windows, a dark roof.",
          anchors={"front": [22.9788945, 53.8446511]}, colors=dict(wall="#e9e6d4", roof="#4a4d50", trim="#d8d4bf", frame="#8a5232", glass="#4b565a", plinth="#8f8c82", base="#e9e6d4", sheet="#3d4043", door="#e4e6e4"),
          bodies=[dict(rect_m=[0, 11.3, 0, 9.5], height_m=7.9)], roofs=[dict(rect_m=[0, 11.1, 0, 9.5], kind="gable", ridge="parallel", eave_m=7.9, ridge_m=9.9, overhang_m=.3, gable="#e9e6d4")],
          blocks=[*balcony(4.2, 7.6, 4.3), *stairs(5.0, 6.9, .34, 1, "#a09c92", pad=.5)],
          stacks=[win(2.3, 2.1, .9, 2.0), door(5.95, 1.2, 2.5, .34, "#59676c"), win(9.4, 2.1, .9, 2.0), win(2.3, 1.5, 5.0, 1.5), door(5.2, 1.0, 2.2, 4.35, "#5a4434"), win(6.6, 1.3, 5.0, 1.5), win(9.4, 1.6, 5.0, 1.5)])
    town("244830639", "Dom ze sklepami, Rynek Zygmunta Augusta 38", "very pale pink plaster on a high brick plinth with cellar windows, two flights of steps, plain windows above, red gutters and eaves.",
         dict(wall="#efe6df", trim="#e2d6cd", plinth="#8f4a3a", roof="#8a4a40", frame="#f6f6f4", door="#c9cdcd", stone="#a39e95", glass="#5a676b", rail="#5d5a57"),
         plinth_m=1.15, cornice=dict(height_m=.3),
         storeys=[dict(sill_m=1.35, height_m=2.2, width_m=1.35, bays_t_m=[4.3, 7.2, 11.5]), dict(sill_m=5.35, height_m=1.45, width_m=1.45, bays_t_m=[1.9, 4.9, 8.0, 11.5])],
         front=dict(doors=[]),
         blocks=[*stairs(8.4, 10.6, 1.15, 6, "#a39e95", pad=.5), *stairs(.6, 3.3, 1.15, 6, "#c08d7c", pad=.8),
                 *(b for t, c in ((2.0, "#6b4a3c"), (9.4, "#c9cdcd")) for b in (dict(rect_m=[t - .68, t + .68, -.05, 0], from_m=1.15, to_m=3.75, color="#f6f6f4", top="#f6f6f4"), dict(rect_m=[t - .55, t + .55, -.09, 0], from_m=1.15, to_m=3.62, color="#5a676b", top="#5a676b"),
                                                                                  dict(rect_m=[t - .55, t + .55, -.11, 0], from_m=2.0, to_m=2.12, color=c, top=c))),
                 *(dict(rect_m=[t - .45, t + .45, -.08, 0], from_m=.3, to_m=.75, color="#3f3a36", top="#3f3a36") for t in (4.3, 7.2, 11.9))])
    town("244830641", "Dom ze sklepami, Rynek Zygmunta Augusta 39", "yellow ground floor and beige upper floor, a shop on dark steps, a large shop window beside it, a small balcony and a gateway at the right.",
         dict(wall="#d2c8ab", ground="#e6d48c", trim="#dcd4bd", plinth="#6d6b69", roof="#6f564c", frame="#57504a", door="#3a3533", stone="#4b4a4b", glass="#4a5255", rail="#3a3634"),
         plinth_m=.7, ground_m=4.1,
         storeys=[dict(sill_m=1.3, height_m=1.9, width_m=1.6, bays_t_m=[1.4]), dict(sill_m=5.1, height_m=1.6, width_m=1.2, bays_t_m=[1.5, 3.8, 6.6, 9.4, 12.8])],
         front=dict(doors=[dict(t_m=3.8, width_m=1.2, height_m=2.5, steps=5), dict(t_m=7.6, width_m=3.4, height_m=2.7, steps=3, color="#4a5255")], gate=dict(t_m=12.9, width_m=2.6, height_m=3.0),
                    balconies=[dict(t_m=3.8, width_m=2.0, level_m=4.75, depth_m=.9)]))
    tower = lambda a, b: dict(t0_m=a, t1_m=b, eave_m=10.45, peak_m=11.7, projection_m=.3, kind="arched", openings=[  # noqa: E731
        dict(width_m=1.1, height_m=2.5, sill_m=7.75, arched=True), dict(width_m=.75, height_m=1.75, sill_m=7.85, offset_m=-1.2), dict(width_m=.75, height_m=1.75, sill_m=7.85, offset_m=1.2)])
    town("244830642", "Kamienica z wieżyczkami, Rynek Zygmunta Augusta 40", "a new front in old forms: an apricot grooved ground floor with wide shop windows, yellow plaster above, two projecting bays under arched attics and a round window between them.",
         dict(wall="#ead596", ground="#dfa578", trim="#f3ead0", plinth="#a08c78", roof="#5d4d45", frame="#a8702c", door="#7a4b22", stone="#8d5443", glass="#4c575c", rail="#4f3a30"),
         plinth_m=.5, ground_m=4.0, string_courses_m=[4.15], rustication=dict(to_m=4.0, step_m=.6, color="#c98f66"), cornice=dict(height_m=.35), eave_m=8.2,
         storeys=[dict(sill_m=.8, height_m=2.5, width_m=3.3, bays_t_m=[2.9, 11.1]), dict(sill_m=5.0, height_m=1.9, width_m=1.1, bays_t_m=[2.0, 3.9, 6.2, 8.1, 10.4, 12.3])],
         front=dict(doors=[dict(t_m=6.6, width_m=1.3, height_m=2.8, steps=1)], balconies=[dict(t_m=t, width_m=1.5, level_m=7.75, depth_m=.35) for t in (2.95, 11.35)],
                    gables=[tower(.95, 4.95), tower(9.35, 13.35), dict(t0_m=5.5, t1_m=8.8, eave_m=8.75, peak_m=10.0, kind="arched", plain=True, oculus=dict(level_m=9.0, radius_m=.42))]))
    half = dict(wall="#eee6d6", trim="#dfd5c2", roof="#7d4a3e", frame="#5b3d2c", glass="#4a5356", rail="#2f3133", stone="#c7b8a6")
    town("244872035", "Dom, Rynek Zygmunta Augusta 41", "cream plaster on a terracotta plinth, brown windows, a wide flight of pale steps with iron rails.",
         dict(half, plinth="#9a5740", door="#4a3a30"), plinth_m=1.1,
         storeys=[dict(sill_m=1.35, height_m=2.5, width_m=1.7, bays_t_m=[2.0]), dict(sill_m=5.2, height_m=1.6, width_m=1.2, bays_t_m=[1.8, 5.2])], front=dict(doors=[]),
         blocks=[*stairs(4.2, 6.9, 1.05, 5, "#c7b8a6", pad=.9), *rail(4.2, 4.24, -.88, 1.05), *rail(6.86, 6.9, -.88, 1.05),
                 dict(rect_m=[4.95, 6.15, -.06, 0], from_m=1.05, to_m=3.6, color="#5b3d2c", top="#5b3d2c"), dict(rect_m=[5.1, 6.0, -.09, 0], from_m=1.3, to_m=3.45, color="#4a5356", top="#4a5356")])
    town("244830638", "Dom, Rynek Zygmunta Augusta 41A (róg Mostowej)", "the other half: cream plaster on a sandstone foot, a panelled red door at the left, two windows with white frames.",
         dict(half, frame="#f1efe8", plinth="#b08a6c", door="#8a2f22"), plinth_m=.95,
         storeys=[dict(sill_m=1.75, height_m=1.5, width_m=1.35, bays_t_m=[3.5, 5.8]), dict(sill_m=5.2, height_m=1.6, width_m=1.2, bays_t_m=[2.0, 5.4])],
         front=dict(doors=[dict(t_m=1.0, width_m=1.1, height_m=2.9, steps=0)]))
    return out


def dates(table=DATES):
    return {way: dict(built=[a, b], how="looks", note=why) for way, (a, b, why) in table.items()}
