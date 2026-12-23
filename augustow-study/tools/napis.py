"""The name of the town on the north bank of the Netta, by ulica Portowa: a pink # and white letters on a long low bench of concrete and boards.

Place: OpenStreetMap node 9941109811 and the orthophoto (18 m from end to end, facing the water). Looks: press photographs by day and by night of the
unveiling and later years (looked at, none copied); the small line IS THE FUTURE and the drawings that come and go on the letters are left out.
Lamps in the bench light the letters from below, so they are brightest at the foot. Sizes of the letters are estimated from the pictures."""
from math import cos, pi, radians, sin

from shapely.geometry import LineString, box
from shapely.ops import unary_union

NODE, TURN = 9941109811, 41                                          # the letters run toward the south-east and look over the water to the south-west
HIGH, BENCH, THICK = 2.15, .75, .42
WHITE, PINK, CONCRETE, BOARD = "#efeeea", "#d92a86", "#a9a7a1", "#8a6f55"
arc = lambda x, y, rx, ry, a, b, n=18: [(x + rx * cos(radians(a + (b - a) * k / n)), y + ry * sin(radians(a + (b - a) * k / n))) for k in range(n + 1)]  # noqa: E731
LETTERS = {                                                          # middle lines of the strokes on a height of 1
    "#": (.98, [[(.3, .02), (.42, .98)], [(.62, .02), (.74, .98)], [(.06, .33), (.94, .33)], [(.1, .68), (.98, .68)]]),
    "A": (.98, [[(.09, 0), (.49, .98), (.89, 0)], [(.24, .27), (.74, .27)]]),
    "U": (.84, [[(.1, 1), (.1, .4), *arc(.42, .4, .32, .3, 180, 360), (.74, .4), (.74, 1)]]),
    "G": (.92, [[*arc(.48, .5, .38, .4, 48, 312), (.8, .24), (.8, .47), (.52, .47)]]),
    "S": (.74, [[*arc(.37, .705, .25, .2, 35, 270), *arc(.37, .3, .27, .205, 90, -145)]]),
    "T": (.76, [[(0, .9), (.76, .9)], [(.38, .9), (.38, 0)]]),
    "O": (.96, [arc(.48, .5, .38, .4, 0, 360, 32)]),
    "W": (1.22, [[(.08, 1), (.34, .03), (.61, .9), (.88, .03), (1.14, 1)]]),
}
ACUTE = [(.44, 1.06), (.64, 1.24)]


def _pieces(shape):
    """Polygons without holes: a shape with a hole is cut through the middle of it."""
    for p in getattr(shape, "geoms", [shape]):
        if p.geom_type != "Polygon" or p.area < 1e-3:
            continue
        if not p.interiors:
            yield p.simplify(.004)
            continue
        x = p.interiors[0].centroid.x
        for side in (box(-99, -99, x, 99), box(x, -99, 99, 99)):
            yield from _pieces(p.intersection(side))


def sign():
    parts, text, gap = [], "#AUGUSTOW", .13
    long = sum(LETTERS[c][0] for c in text) + gap * (len(text) - 1)
    wide = 17.4 / (long * HIGH)                                      # a broad face: 17.4 m of letters
    x = -long / 2
    along = (cos(radians(TURN)), -sin(radians(TURN)))                # east and north of a metre along the letters
    spot = lambda u, d=0: [round(u * along[0] + d * along[1], 3), round(u * along[1] - d * along[0], 3)]  # noqa: E731   d: toward the water
    for k, c in enumerate(text):
        width, strokes = LETTERS[c]
        weight = .085 if c == "#" else .105
        lines = [LineString(s).buffer(weight, cap_style="flat", join_style="mitre", mitre_limit=2.2) for s in strokes]
        if c == "O":
            lines.append(LineString(ACUTE).buffer(.07, cap_style="flat"))
        shape = unary_union(lines).intersection(box(-1, 0, 3, 1.4))
        color = PINK if c == "#" else WHITE
        for low, high, strength in ((0, .22, 1.5), (.22, .5, .95), (.5, .8, .6), (.8, 1.4, .4)):
            for p in _pieces(shape.intersection(box(-1, low, 3, high))):
                ring = [[round((u + x) * HIGH * wide, 3), round(v * HIGH, 3)] for u, v in p.exterior.coords[:-1]]
                parts.append(dict(shape="plate", outline=ring, thick_m=THICK, from_m=BENCH, turn_deg=TURN, color=color,
                                  light=dict(color="#ff4fa8" if c == "#" else "#f4f7ff", strength=strength)))
        x += width + gap
    parts += [dict(shape="box", size_m=[18.4, 1.0], from_m=-.4, to_m=BENCH - .1, at_m=spot(0), turn_deg=TURN, color=CONCRETE),
              dict(shape="box", size_m=[18.6, 1.15], from_m=BENCH - .1, to_m=BENCH, at_m=spot(0), turn_deg=TURN, color=CONCRETE),
              dict(shape="box", size_m=[17.6, .5], from_m=-.3, to_m=.36, at_m=spot(0, .85), turn_deg=TURN, color=CONCRETE)]
    for k in range(3):
        parts.append(dict(shape="box", size_m=[17.6, .14], from_m=.36, to_m=.42, at_m=spot(0, .68 + .17 * k), turn_deg=TURN, color=BOARD))
    return {"target": f"osm-node-{NODE}-memorial-0", "recipe": "stacked_shapes", "name": "Napis #AUGUSTÓW", "params": {"parts": parts},
            "evidence": __doc__.split("\n\n")[1].replace("\n", " "),
            "sources": [{"name": "OpenStreetMap contributors", "url": f"https://www.openstreetmap.org/node/{NODE}", "license": "ODbL 1.0", "date": "2026-12-18", "status": "Observed"},
                        {"name": "Augustow.org: Napis „AUGUSTÓW to przyszłość” stanął nad Nettą (zdjęcia tylko obejrzane)", "url": "https://augustow.org", "license": "Bez wykorzystania zdjęć", "date": "2026-12-23", "status": "Observed"}]}
