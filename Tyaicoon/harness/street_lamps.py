# SPDX-License-Identifier: GPL-3.0-or-later
"""Street lamps for a town without a municipal lighting register (docs/BUILD.md, Street lamps).

Three sources, each lamp with its own evidence: the lamps mapped in OpenStreetMap, a reviewed list of the study, and
rows estimated along streets that are known to be lit. The scene layer is the one that street_lighting.py makes from a
register, so the tiles and the game draw both alike.
"""

import json
import math
from collections import Counter, defaultdict

from shapely import STRtree, transform
from shapely.geometry import LineString, Point, shape
from shapely.ops import nearest_points

from .geo import LocalFrame, NorthFrame
from .geography_osm import PATHS, ROADS, _tags, area_extract_path, read_extract
from .osm_values import length_m
from .scene_tiles import elevation
from .street_space import street_properties
from .traffic_controls import point_feature

STYLES = {"pendant", "bowl", "twin-lantern", "globe-cluster", "crook", "crook-globe"}
ROLES = {"roadway", "path"}
MATERIALS = {"steel", "concrete", "galvanized", "painted", "black"}
SIDES = {"left", "right", "both", "alternate"}
EVIDENCE = {"Observed", "Derived", "Estimated"}
# A lamp faces the carriageway it stands at. A parallel pavement is often nearer to the pole.
KERBSIDE_M = 3
FACING_M = 25
# Clear distance from the drawn edge of a street, and the farthest a pole is moved to keep it.
KERB_M = 0.45
MOVE_M = 4
# Two sources that give a lamp this close together mean the same one.
SAME_LAMP_M = 4
BUILT_IN = {
    "roadway": dict(style="pendant", height_m=8, kelvin=3000, evidence="Estimated"),
    "path": dict(style="bowl", height_m=4.5, kelvin=2700, evidence="Estimated"),
}


class Way:
    def __init__(self, key, tags, line):
        self.key, self.tags, self.line = key, tags, line
        self.road = tags["highway"] in ROADS
        self.bridge = tags.get("bridge", "no") != "no"
        self.half = street_properties(tags)["width"] / 2

    def frame(self, at):
        """Point at a distance along the way and the unit direction there."""
        p, q = (self.line.interpolate(max(0, min(self.line.length, at + d))) for d in (-0.5, 0.5))
        length = math.hypot(q.x - p.x, q.y - p.y) or 1
        c = self.line.interpolate(at)
        return c, (q.x - p.x) / length, (q.y - p.y) / length


def _bearing(dx, dy):
    return round(math.degrees(math.atan2(dx, dy))) % 360


def lamp_types(raw):
    """The configured lamp types over the built-in ones, checked."""
    types = dict(BUILT_IN)
    for name, spec in (raw or {}).items():
        spec = {**BUILT_IN["roadway"], **spec}
        if spec["style"] not in STYLES:
            raise ValueError(f"Lamp type {name}: unknown style {spec['style']!r}")
        if not 0.5 <= spec["height_m"] <= 25 or not 1500 <= spec["kelvin"] <= 10000:
            raise ValueError(f"Lamp type {name}: height_m 0.5 to 25, kelvin 1500 to 10000")
        if spec.get("material", "steel") not in MATERIALS or spec["evidence"] not in EVIDENCE:
            raise ValueError(f"Lamp type {name}: unknown material or evidence")
        for head in spec.get("heads", []):
            if head.get("role", "roadway") not in ROLES:
                raise ValueError(f"Lamp type {name}: a head lights a roadway or a path")
        types[name] = spec
    return types


def reviewed_lamps(document, types):
    """Rows of the study's list: position, type, source and evidence, and a bearing where it is known."""
    columns = document.get("columns", ["lon", "lat", "type", "source", "evidence", "bearing"])
    sources, defaults = document.get("sources", {}), document.get("defaults", {})
    for n, row in enumerate(document.get("lamps", [])):
        lamp = {**defaults, **(dict(zip(columns, row)) if isinstance(row, list) else row)}
        if lamp.get("type") not in types:
            raise ValueError(f"Lamp {n}: unknown type {lamp.get('type')!r}")
        if lamp.get("source") not in sources:
            raise ValueError(f"Lamp {n}: unknown source {lamp.get('source')!r}")
        if lamp.setdefault("evidence", "Observed") not in EVIDENCE:
            raise ValueError(f"Lamp {n}: unknown evidence {lamp['evidence']!r}")
        lamp.setdefault("id", f"lamp-{n}")
        yield lamp


def _directions(tags):
    out = []
    for value in tags.get("light:direction", tags.get("direction", "")).split(";"):
        try:
            out.append(float(value) % 360)
        except ValueError:
            return []
    return out


def _osm_type(tags, types, family):
    """A mapped lamp takes the default type of the street it stands at, with the height and colour its tags give."""
    spec = dict(types[family])
    if (height := length_m(tags.get("height"))) and 0.5 <= height <= 25:
        spec.update(height_m=height, heightEvidence="Observed")
    colour = tags.get("light:colour_temperature", "").upper().removesuffix("K").strip()
    if colour.isdigit() and 1500 <= int(colour) <= 10000:
        spec.update(kelvin=int(colour), colorEvidence="Observed")
    if tags.get("support:material", tags.get("material")) == "concrete":
        spec["material"] = "concrete"
    return spec


class Layout:
    """Places lamps among the streets, buildings and water of one area, in local metres."""

    def __init__(self, bbox, ways, buildings=(), water=(), decks=(), piers=()):
        self.frame = NorthFrame((bbox[0] + bbox[2]) / 2, (bbox[1] + bbox[3]) / 2, digits=7)
        self.bbox = bbox
        self.ways = [
            Way(key, tags, LineString([self.frame.to(p) for p in line]))
            for key, tags, line in ways
            if len(line) >= 2 and len(set(line)) >= 2
        ]
        self.roads = [w for w in self.ways if w.road]
        self.way_tree = STRtree([w.line for w in self.ways])
        self.road_tree = STRtree([w.line for w in self.roads])
        self.buildings, self.building_tree = self._areas(buildings)
        self.water, self.water_tree = self._areas(water)
        self.decks, self.deck_tree = self._areas(decks)
        self.piers, self.pier_tree = self._areas(piers)
        self.widest = max((w.half for w in self.ways), default=0)
        self.grid = defaultdict(list)
        self.features, self.report = [], Counter()

    def _areas(self, features):
        areas = [transform(shape(f["geometry"]), lambda x, y: self.frame.to((x, y)), interleaved=False) for f in features]
        areas = [a if a.area else a.buffer(f["properties"].get("width", 2) / 2) for a, f in zip(areas, features)]
        return areas, STRtree(areas)

    def facing(self, p):
        """The street a lamp at `p` lights, with the point of its centre line nearest to the lamp."""
        near = [self.roads[i] for i in self.road_tree.query(p, predicate="dwithin", distance=self.widest + KERBSIDE_M)]
        near = [w for w in near if w.line.distance(p) <= w.half + KERBSIDE_M]
        if not near:
            near = [self.ways[i] for i in self.way_tree.query(p, predicate="dwithin", distance=FACING_M)]
        if not near:
            return None, None
        way = min(near, key=lambda w: (w.line.distance(p), w.key))
        return way, way.line.interpolate(way.line.project(p))

    def blocked(self, p):
        if len(self.building_tree.query(p, predicate="intersects")):
            return "building"
        if len(self.water_tree.query(p, predicate="intersects")) and not any(
            len(tree.query(p, predicate="intersects")) for tree in (self.deck_tree, self.pier_tree)
        ):
            return "water"
        return None

    def ashore(self, p):
        """The nearest spot on land or on a pier for a lamp drawn just inside the water, or None."""
        near = [self.piers[i].buffer(-0.2) for i in self.pier_tree.query(p, predicate="dwithin", distance=MOVE_M)]
        spots = [nearest_points(pier, p)[0] for pier in near if not pier.is_empty]
        for i in self.water_tree.query(p, predicate="intersects"):
            shore = self.water[i].buffer(0.4).boundary
            spots.append(shore.interpolate(shore.project(p)))
        spots = [q for q in spots if q.distance(p) <= MOVE_M and not self.blocked(q)]
        return min(spots, key=p.distance, default=None)

    def beside(self, p):
        """Move a pole that stands on a drawn street to its edge: mapped widths are often only estimates."""
        q = p
        for _ in range(6):
            hits = []
            for i in self.way_tree.query(q, predicate="dwithin", distance=self.widest + KERB_M):
                way = self.ways[i]
                depth = way.half + (KERB_M if way.road else 0.1) - way.line.distance(q)
                if depth > 0.01:
                    hits.append((depth, way))
            if not hits:
                break
            depth, way = max(hits, key=lambda h: (h[0], h[1].key))
            at = way.line.project(q)
            c, tx, ty = way.frame(at)
            dx, dy = q.x - c.x, q.y - c.y
            length = math.hypot(dx, dy)
            if length < 0.05:
                dx, dy, length = ty, -tx, 1
            q = Point(q.x + dx / length * (depth + 0.02), q.y + dy / length * (depth + 0.02))
        moved = q.distance(p)
        # Between two streets there may be no clear spot. The given position is then better than a wandering one.
        if moved > MOVE_M or (self.blocked(q) and not self.blocked(p)):
            return p, 0
        return q, moved

    def on_deck(self, p, way):
        """A lamp of a bridge that falls just beside the drawn deck stands on its edge."""
        if not way or not way.bridge:
            return p
        near = self.deck_tree.query(p, predicate="dwithin", distance=3)
        if not len(near) or len(self.deck_tree.query(p, predicate="intersects")):
            return p
        inner = min((self.decks[i] for i in near), key=lambda d: d.distance(p)).buffer(-0.3)
        if inner.is_empty:
            return p
        edge = inner.exterior if inner.geom_type == "Polygon" else inner.boundary
        return edge.interpolate(edge.project(p))

    def near(self, p, distance):
        k = math.ceil(distance / 32)
        col, row = math.floor(p.x / 32), math.floor(p.y / 32)
        return any(
            q.distance(p) < distance
            for i in range(-k, k + 1)
            for j in range(-k, k + 1)
            for q in self.grid.get((col + i, row + j), ())
        )

    def inside(self, lon, lat):
        w, s, e, n = self.bbox
        return w <= lon <= e and s <= lat <= n

    def place(self, key, lon, lat, choose, evidence, source, bearings=(), facing=None):
        """Add one lamp. `choose` gives its type for the family of its street, "roadway" or "path"."""
        if not self.inside(lon, lat):
            return False
        given = Point(self.frame.to((lon, lat)))
        p, moved = self.beside(given)
        if self.blocked(p) == "water" and (spot := self.ashore(p)):
            p, moved = spot, spot.distance(given)
        if reason := self.blocked(p):
            self.report[f"left_out_{reason}"] += 1
            return False
        way, centre = (facing, facing.line.interpolate(facing.line.project(p))) if facing else self.facing(p)
        p = self.on_deck(p, way)
        family = "roadway" if way and way.road else "path"
        spec = choose(family)
        along = 0
        if way:
            _, tx, ty = way.frame(way.line.project(p))
            along = _bearing(tx, ty)
        aim = _bearing(centre.x - p.x, centre.y - p.y) if way else 0
        layout = spec.get("heads") or [{}]
        if bearings:  # an observed direction for every head
            heads = [dict(layout[i % len(layout)], bearing=round(b) % 360) for i, b in enumerate(bearings)]
        else:
            heads = [dict(head, bearing=round(aim + head.get("turn", 0)) % 360) for head in layout]
        self.features.append(
            point_feature(
                key,
                self.frame.back((p.x, p.y)),
                "street_lighting",
                style=spec["style"],
                height=spec["height_m"],
                material=spec.get("material"),
                streetBearing=along,
                heads=[
                    dict(
                        bearing=head["bearing"],
                        kelvin=head.get("kelvin", spec["kelvin"]),
                        role=head.get("role", spec.get("role", family)),
                        **({"mountHeight": head["height_m"]} if "height_m" in head else {}),
                    )
                    for head in heads
                ],
                way=way.key if way else None,
                positionEvidence=evidence,
                positionSource=source,
                positionMoved=round(moved, 1) if moved >= 0.05 else None,
                bearingEvidence="Observed" if bearings else "Derived from street" if way else "Estimated",
                heightEvidence=spec.get("heightEvidence", "Estimated"),
                appearanceEvidence=spec["evidence"],
                appearanceSource=spec.get("source"),
                colorEvidence=spec.get("colorEvidence", "Estimated"),
            )
        )
        self.grid[math.floor(p.x / 32), math.floor(p.y / 32)].append(p)
        self.report[evidence.lower()] += 1
        self.report["moved"] += moved >= 0.05
        return True

    def row(self, way, rule, types, source):
        """Lamps at an even spacing along a lit street, except where a lamp is already known."""
        spacing, side = rule["spacing_m"], rule.get("side", "right")
        out = way.half + rule.get("setback_m", 0.8)
        for n in range(max(1, round(way.line.length / spacing)) if way.line.length >= spacing / 2 else 0):
            c, tx, ty = way.frame((n + 0.5) * way.line.length / max(1, round(way.line.length / spacing)))
            sides = {"right": (1,), "left": (-1,), "both": (1, -1), "alternate": (1 - 2 * (n % 2),)}[side]
            if self.near(c, spacing * 0.7):
                continue
            for s in sides:
                lon, lat = self.frame.back((c.x + s * ty * out, c.y - s * tx * out))
                choose = (lambda _: types[rule["type"]]) if "type" in rule else types.__getitem__
                name = f"estimated-lamp-{way.key}-{n}" + ("b" if s < 0 and side == "both" else "")
                self.place(name, lon, lat, choose, "Estimated", source, facing=way)


def check_rows(rows, types):
    for name, rule in rows.items():
        if name not in ROADS | PATHS:
            raise ValueError(f"Lamp rows: {name!r} is not a street class")
        if not 5 <= rule.get("spacing_m", 0) <= 200 or rule.get("side", "right") not in SIDES:
            raise ValueError(f"Lamp rows for {name}: spacing_m 5 to 200, side one of {', '.join(sorted(SIDES))}")
        if rule.get("type", "roadway") not in types:
            raise ValueError(f"Lamp rows for {name}: unknown type {rule['type']!r}")


def compile_lamps(spec, document, layout, mapped):
    """All lamps of an area. The reviewed list goes first, then the map, then the estimated rows."""
    types = lamp_types(document.get("types"))
    rows = spec.get("rows", {})
    check_rows(rows, types)
    sources = document.get("sources", {})
    counts = {}

    def count(name):
        counts[name] = len(layout.features) - sum(counts.values())

    for lamp in reviewed_lamps(document, types):
        source = sources[lamp["source"]]
        bearings = [lamp["bearing"]] if lamp.get("bearing") is not None else ()
        layout.place(lamp["id"], lamp["lon"], lamp["lat"], lambda _, t=lamp["type"]: types[t],
                     lamp["evidence"], source.get("url") or source["name"], bearings)  # fmt: skip
    count("reviewed")
    if spec.get("osm", True):
        for ref, (lon, lat), tags in mapped:
            if layout.inside(lon, lat) and layout.near(Point(layout.frame.to((lon, lat))), SAME_LAMP_M):
                layout.report["mapped_and_reviewed"] += 1
                continue
            layout.place(
                f"osm-lamp-{ref}", lon, lat, lambda family, t=tags: _osm_type(t, types, family),
                "Observed", f"https://www.openstreetmap.org/node/{ref}", _directions(tags),
            )  # fmt: skip
    count("mapped")
    for way in sorted(layout.ways, key=lambda w: w.key):
        rule = rows.get(way.tags["highway"])
        if rule and way.tags.get("lit") in {"yes", "24/7", "automatic", "limited"}:
            layout.row(way, rule, types, f"https://www.openstreetmap.org/way/{way.key}")
    count("rows")
    return layout.features, counts


def read_streets(context):
    root = read_extract(area_extract_path(context))
    nodes, mapped, ways = {}, [], []
    gone = {str(record["way"]) for record in context.config.get("gone_ways", [])}
    for node in root.iter("node"):
        xy = nodes[node.get("id")] = (float(node.get("lon")), float(node.get("lat")))
        if len(node):
            tags = _tags(node)
            if tags.get("highway") == "street_lamp" or tags.get("man_made") == "street_lamp":
                mapped.append((int(node.get("id")), xy, tags))
    for way in root.iter("way"):
        tags = _tags(way)
        if (
            tags.get("highway") in ROADS | PATHS
            and way.get("id") not in gone
            and tags.get("area") != "yes"
            and tags.get("tunnel", "no") == "no"
            and tags.get("indoor", "no") == "no"
        ):
            line = [nodes[nd.get("ref")] for nd in way.findall("nd") if nd.get("ref") in nodes]
            ways.append((int(way.get("id")), tags, line))
    return ways, mapped


def stand_on_piers(lamps, piers, layout, terrain):
    """How far above the ground of the terrain a lamp on a pier stands: the pier's deck, as water-structures.js draws it."""
    for lamp in lamps:
        lon, lat = lamp["geometry"]["coordinates"]
        p = Point(layout.frame.to((lon, lat)))
        for i in layout.pier_tree.query(p, predicate="dwithin", distance=0.1):
            props = piers[i]["properties"]
            if "water_level_m" in props:
                over = props["water_level_m"] + (0.42 if props.get("floating") else 0.52) - elevation(terrain, 0, lon, lat)
                lamp["properties"]["standing_m"] = round(max(over, 0.22), 2)


def add_street_lamps(context, slots):
    spec = context.config.get("street_lamps")
    if not spec:
        return
    if context.config.get("street_lighting_file"):
        raise ValueError("Use either street_lamps or street_lighting_file: a register already supplies the lamps")
    spec = {} if spec is True else spec
    if unknown := set(spec) - {"osm", "file", "rows"}:
        raise ValueError(f"Unknown street_lamps setting: {', '.join(sorted(unknown))}")
    document = json.loads(context.reference(spec["file"]).read_text()) if spec.get("file") else {}
    ways, mapped = read_streets(context)
    geography = slots["geography"]["features"]
    decks = [f for f in geography if f["properties"].get("structure") == "deck-outline" and "Polygon" in f["geometry"]["type"]]
    piers = [f for f in geography if f["properties"].get("kind") == "pier"]
    water = [f for f in (slots.get("hydrography") or {}).get("features", [])
             if f["properties"].get("role") == "surface" and "Polygon" in f["geometry"]["type"]]  # fmt: skip
    layout = Layout(context.bbox, ways, slots["buildings"]["features"], water, decks, piers)
    lamps, counts = compile_lamps(spec, document, layout, mapped)
    stand_on_piers(lamps, piers, layout, slots["terrain"])
    slots["street_lighting"] = dict(type="FeatureCollection", version=1, features=lamps)
    report = {k: v for k, v in sorted(layout.report.items()) if v}
    slots["metrics"] = dict(
        slots["metrics"],
        street_lighting=dict(lamps=len(lamps), **counts, **report,
                             styles=dict(sorted(Counter(f["properties"]["style"] for f in lamps).items()))),
    )  # fmt: skip
    known = {s.get("url") for s in slots["sources"]}
    slots["sources"] = slots["sources"] + [
        dict(source) for source in document.get("sources", {}).values() if source.get("url") not in known
    ]


def far_points(scene):
    """Every lit lamp as a point for the far view: x and z from the middle of the area, y over the datum, in
    quarter metres, and the colour temperature. One flat list, so that a whole town is one small file."""
    west, south, east, north = scene["bbox"]
    frame = LocalFrame([(west + east) / 2, (south + north) / 2])
    terrain = scene["terrain"]
    datum = next((z for z in terrain["elevations"] if z is not None and math.isfinite(z)), 0)
    points = []
    for f in scene["street_lighting"]["features"]:
        lon, lat = f["geometry"]["coordinates"]
        x, z = frame.project(lon, lat)
        y = elevation(terrain, datum, lon, lat) + f["properties"].get("standing_m", 0) + f["properties"]["height"]
        points.extend((round(4 * x), round(4 * y), round(4 * z), f["properties"]["heads"][0]["kelvin"]))
    return dict(version=1, metres=0.25, points=points)
