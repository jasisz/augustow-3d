"""The plain beyond the border of both views: woods, waters and main roads for the strip of 1500 m that has ground but no survey.

    python tools/okolica.py EXTRACT.osm.pbf        (after dawny.py; writes okolica.json and okolica-dawny.json for `stand_in_surroundings`)

Today: OpenStreetMap as it is (extract for Podlaskie, Geofabrik). Ground that the map leaves without a use is drawn as meadow: a guess.

Before the war: today's shapes, kept only where the map of 1:100,000 of 1929 (Military Geographical Institute, looked at with today's outlines laid over it) has the same thing. The lakes, the woods north, east
and south of the town and the two highways agree within the width of the map's own lines. Left out: the bypass and the later roads in the west, ponds, every wood west of the Netta (meadow, marsh and scrub on the map) and
the two marshes on the map that are wooded today. Added from the map: the road along the Netta and the one going west. The border of the woods between these marks is today's and so a guess, as is meadow
for all the rest.
"""
import json
import sys
from pathlib import Path

import numpy as np
from shapely import transform
from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "Tyaicoon"))
from harness import base_layer as B  # noqa: E402
from harness.scene_tiles import Frame  # noqa: E402

STEP = 2e-5                                                        # degrees: 1.3 m by 2.2 m
REACH, INSIDE = B.MARGIN_M + 200, 40                               # metres beyond the border, and back over it
LEAST = {"woodland": 4000, "scrub": 4000, "water": 3000}           # square metres
PLAIN = {"forest": "woodland", "scrub": "scrub"}
ROADS = ("major", "primary", "secondary", "tertiary", "local")
METRES = (22.981364, 53.842906, 65660, 111132)                     # the basilica, as in the other tools
# Read off the map of 1929, metres east and north of the basilica.
WEST = Polygon([(-9000, 1360), (-2030, 1370), (-2020, -1270), (-820, -1620), (-830, -1750), (-890, -2400), (-1030, -9000), (-9000, -9000)])
MARSHES = [Polygon([(-830, -1750), (-330, -1670), (-170, -2150), (-80, -2680), (160, -3390), (-1030, -3390), (-890, -2400)]),
           Polygon([(1050, 3180), (1560, 3140), (1980, 3070), (2200, 2830), (1210, 2830)])]
LATER_ROADS = box(-9000, -2300, -1990, 1215)                       # the bypass with its links; the highway to the south-west runs south of this, the one to the north-west north of it
OLD_ROADS = [("tertiary", "ground", [(-680, -1650), (-870, -1830), (-1080, -2010), (-1120, -2400), (-1060, -2750), (-890, -3320), (-880, -4000)]),
             ("local", "ground", [(-4400, 600), (-3760, 660), (-3200, 750), (-2640, 880), (-2030, 820)])]
SOURCE = dict(source_url="https://www.openstreetmap.org/copyright", license="ODbL 1.0", step=STEP)


def parts(geometry, kind="Polygon"):
    return [g for g in getattr(geometry, "geoms", [geometry]) if g.geom_type == kind and not g.is_empty]


def before(layers, roads, plane):
    """What of it the map of 1929 shows."""
    away = unary_union([plane(g) for g in (WEST, *MARSHES)])
    west, later = plane(WEST), plane(LATER_ROADS)
    layers = dict(woodland=layers["woodland"].difference(away), water=unary_union([p for p in parts(layers["water"]) if p.area > 20000 or not p.intersects(west)]))
    roads = [(cls, "cobblestone", part) for cls, _, line in roads if cls in ("primary", "secondary", "tertiary") for part in parts(line.difference(later), "LineString")] + [
        ("rail", None, line) for cls, _, line in roads if cls == "rail"] + [(cls, surface, plane(LineString(line))) for cls, surface, line in OLD_ROADS]
    return layers, roads


def surroundings(extract, bbox, old):
    frame = Frame([(bbox[0] + bbox[2]) / 2, (bbox[1] + bbox[3]) / 2], 125)
    lon, lat, kx, ky = METRES
    plane = lambda g: transform(g, lambda x, y: frame.project(lon + x / kx, lat + y / ky), interleaved=False)  # noqa: E731
    x0, z0, x1, z1 = frame.metric(bbox)
    rect = (x0 - REACH, z0 - REACH, x1 + REACH, z1 + REACH)
    strip = box(*rect).difference(box(x0 + INSIDE, z0 + INSIDE, x1 - INSIDE, z1 - INSIDE))
    polygons, lines, *_ = B.scan_osm(extract, rect, frame)
    layers = {cover: unary_union([p for (_, cls), shapes in polygons.items() for p in shapes if PLAIN.get(cls, cls) == cover]) for cover in ("woodland", "scrub", "water")}
    layers["woodland"] = layers["woodland"].buffer(7, join_style="mitre").buffer(-7, join_style="mitre")     # the rides between the compartments are no open ground
    roads = [("rail" if layer == "rail" else cls, surface, line) for (layer, cls), rows in sorted(lines.items()) for line, surface in rows if cls == "rail" or layer == "road" and cls in ROADS]
    if old:
        layers, roads = before(layers, roads, plane)
    origin = [round(v, 3) for v in frame.unproject(rect[0], rect[3])]

    def flat(points):
        steps = np.rint((np.array([frame.unproject(*p[:2]) for p in points]) - origin) / STEP).astype(int)
        return np.diff(steps, axis=0, prepend=[[0, 0]]).ravel().tolist()

    areas = [["meadow", *(flat(r.coords[:-1]) for r in (p.exterior, *p.interiors))] for p in parts(strip)]
    for cover, shape in layers.items():
        for p in parts(shape.intersection(strip).simplify(6 if cover == "woodland" else 4).buffer(0)):
            if p.area >= LEAST[cover]:
                areas.append([cover, *(flat(r.coords[:-1]) for r in (p.exterior, *(h for h in p.interiors if Polygon(h).area > LEAST[cover])))])
    ways = [[cls, surface, flat(part.coords)] for cls, surface, line in roads for part in parts(line.intersection(strip).simplify(3), "LineString") if part.length > 60]
    return dict(SOURCE, origin=origin, areas=areas, lines=ways), {k: round(v.intersection(strip).area / 1e4) for k, v in layers.items()}, len(ways)


if __name__ == "__main__":
    for name, area, old in (("okolica.json", "area.json", False), ("okolica-dawny.json", "area-dawny.json", True)):
        value, hectares, ways = surroundings(sys.argv[1], json.loads((HERE / area).read_text())["bbox"], old)
        (HERE / name).write_text(json.dumps(value, separators=(",", ":")) + "\n")
        print(name, hectares, "ha,", ways, "roads and tracks,", (HERE / name).stat().st_size, "bytes")
