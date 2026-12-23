# SPDX-License-Identifier: GPL-3.0-or-later
"""Compile landmark recipes into self-contained, metre-based scene geometry."""

import json
from functools import partial

from shapely.geometry import Point, Polygon, shape

from .build_cache import fingerprint
from .geo import METRES_PER_DEGREE_LAT, metres_per_degree_lon
from .geography_osm import _coordinates, _tags, area_document
from .landmark_model import SURFACE_PATTERNS as SURFACE_PATTERNS
from .landmark_model import Model, _number


def _clear_paths(apron, geography):
    """Cut mapped ground paths back to the edge of a modelled apron, keeping the longest part outside it."""
    for feature in geography["features"]:
        if feature["properties"].get("kind") != "path" or feature["geometry"]["type"] != "LineString":
            continue
        line = shape(feature["geometry"])
        if not line.intersects(apron):
            continue
        rest = line.difference(apron)
        pieces = [g for g in getattr(rest, "geoms", [rest]) if g.geom_type == "LineString" and g.length > 0]
        if pieces:
            keep = max(pieces, key=lambda g: g.length)
            feature["geometry"] = dict(type="LineString", coordinates=[list(c) for c in keep.coords])


def catalog_entries(entries, area):
    """A shared catalogue can include a landmark outside a smaller neighbouring window."""
    return [s for s in entries if "areas" not in s or area in s["areas"]]


def architecture_catalogs(config, reference):
    """Load an area's own entries and explicit hosts shared from other study windows."""
    area = config.get("id")
    primary = config.get("architecture_file")
    if primary:
        path = reference(primary)
        yield path, catalog_entries(json.loads(path.read_text()), area)
    for name, targets in config.get("architecture_imports", {}).items():
        if not isinstance(targets, list) or not targets or len(set(targets)) != len(targets):
            raise ValueError(f"Expected a non-empty list of unique architecture targets from {name}")
        path = reference(name)
        entries = [s for s in catalog_entries(json.loads(path.read_text()), area) if s["target"] in targets]
        if sorted(s["target"] for s in entries) != sorted(targets):
            raise ValueError(f"Missing or ambiguous architecture target for {area} in {name}")
        yield path, entries


YARD_REACH_M, YARD_STEP_M = 27, 3
# Entries whose frame reads mapped lines, which placing an earlier model may have cut back.
READS_PLACED = {"mapped_paths", "centerline", "roof_access"}


def _yards(buildings, geography, terrain, metres_lon):
    """What lies round a house, for recipes that also model its garden: the slope of the ground against the height
    the model stands at (cm, on a square grid), the carriageways in reach and the neighbours' walls."""
    from shapely.geometry import LineString, box
    from shapely.strtree import STRtree

    from .scene_tiles import elevation

    def flat(geometry):
        return [(x * metres_lon, y * 111132) for x, y in geometry]

    ways = []
    for feature in geography["features"]:
        kind, p = feature["properties"].get("kind"), feature["properties"]
        line = feature["geometry"]
        if kind == "road" and line["type"] == "LineString" and len(line["coordinates"]) > 1 and not p.get("bridge"):
            width = p.get("width") or p.get("width_m") or (p["lanes"] * 3.1 if p.get("lanes") else 4.5)
            ways.append(LineString(flat(line["coordinates"])).buffer(float(width) / 2, cap_style="flat"))
    houses = [(f["id"], Polygon(flat(f["geometry"]["coordinates"][0]))) for f in buildings["features"]
              if f["geometry"]["type"] == "Polygon"]
    way_tree, house_tree = STRtree(ways), STRtree([h for _, h in houses])

    def yard(target, lon, lat, ring, reach=YARD_REACH_M):
        ox, oy = lon * metres_lon, lat * 111132
        xs, zs = zip(*ring)
        x0, x1 = min(xs) - reach, max(xs) + reach
        z0, z1 = min(zs) - reach, max(zs) + reach

        def local(polygon):
            return [[round(x - ox, 2), round(oy - y, 2)] for x, y in polygon.simplify(0.05).exterior.coords]

        window = box(ox + x0, oy - z1, ox + x1, oy - z0)
        near = box(ox + min(xs) - 4, oy - max(zs) - 4, ox + max(xs) + 4, oy - min(zs) + 4)
        result = dict(
            ways=[local(ways[i]) for i in sorted(way_tree.query(window, "intersects"))],
            houses=[local(houses[i][1]) for i in sorted(house_tree.query(near, "intersects")) if houses[i][0] != target],
        )
        if terrain:
            base = elevation(terrain, 0, lon, lat)
            columns, rows = int((x1 - x0) / YARD_STEP_M) + 2, int((z1 - z0) / YARD_STEP_M) + 2
            result["grade"] = dict(
                x0=round(x0, 2), z0=round(z0, 2), step=YARD_STEP_M, columns=columns,
                cm=[round(100 * (elevation(terrain, 0, lon + (x0 + c * YARD_STEP_M) / metres_lon,
                                           lat - (z0 + r * YARD_STEP_M) / 111132) - base))
                    for r in range(rows) for c in range(columns)],
            )
        return result

    return yard


def _grave_obstacles(buildings, geography, vegetation, models, metres_lon):
    """Index the district once. Only local geometry and clearances enter each recipe cache key."""
    from shapely import STRtree
    from shapely.affinity import affine_transform
    from shapely.geometry import MultiPoint, mapping

    objects, gaps = [], []
    markers = {m["target"]: m for m in models}
    for layer in (buildings, geography, vegetation):
        for feature in (layer or {}).get("features", []):
            p = feature["properties"]
            if p.get("tunnel") or p.get("indoor") or p.get("location") == "underground":
                continue
            if layer is buildings:
                gap = 0.6
            elif layer is vegetation or p.get("kind") == "tree":
                gap = 0.85
            elif p.get("kind") in ("path", "road", "plaza"):
                width = p.get("width") or p.get("width_m") or 2
                gap = max(1.5, width / 2 + 0.5) if feature["geometry"]["type"].endswith("LineString") else 0.5
            elif p.get("kind") == "memorial" and feature["id"] in markers:
                # A mapped point can stand for a whole authored monument or collection of stones.
                marker = markers[feature["id"]]
                lon, lat = marker["origin"]
                points = []
                for part in marker["parts"]:
                    points.extend((x, z) for x, _, z in part.get("vertices", []))
                    for key in ("center", "start", "end"):
                        if key in part:
                            x, _, z = part[key]
                            points.append((x, z))
                if points:
                    hull = MultiPoint(points).convex_hull.buffer(0.6)
                    objects.append(affine_transform(hull, [1 / metres_lon, 0, 0, -1 / METRES_PER_DEGREE_LAT, lon, lat]))
                    gaps.append(0)
                continue
            else:
                continue
            objects.append(shape(feature["geometry"]))
            gaps.append(gap)
    index = STRtree(objects)
    reach = max(gaps, default=0) / min(metres_lon, METRES_PER_DEGREE_LAT)

    def nearby(footprint, lon, lat):
        matrix = [metres_lon, 0, 0, -METRES_PER_DEGREE_LAT, -lon * metres_lon, lat * METRES_PER_DEGREE_LAT]
        return [(mapping(affine_transform(objects[i], matrix)), gaps[i])
                for i in sorted(index.query(footprint, "dwithin", distance=reach))]

    return nearby


def recipe_table():
    """Every recipe by name: the engine's own and those of the host."""
    from .city_defaults import LANDMARKS
    from .landmark_community_pitch import community_football_pitch
    from .landmark_facades import diagonal_office, panel_hotel
    from .landmark_generic import GENERIC
    from .landmark_halls import air_dome, clock_office, factory_hall
    from .landmark_market import market_glazed_hall, market_hall, market_kiosks, market_pyramids
    from .landmark_perimeter import glazed_highrise, panel_point_block, perimeter_bays
    from .landmark_ribbon import ribbon_block
    from .landmark_monument import MONUMENTS
    from .model_platforms import coach_platform, platform_canopy
    recipes = dict(GENERIC, ribbon_block=ribbon_block, **MONUMENTS,
        market_pyramids=market_pyramids,
        market_glazed_hall=market_glazed_hall,
        market_hall=market_hall,
        market_kiosks=market_kiosks,
        platform_canopy=platform_canopy,
        coach_platform=coach_platform,
        community_football_pitch=community_football_pitch,
        diagonal_office=diagonal_office,
        panel_hotel=panel_hotel,
        air_dome=air_dome,
        factory_hall=factory_hall,
        clock_office=clock_office,
        perimeter_bays=perimeter_bays,
        panel_point_block=panel_point_block,
        glazed_highrise=glazed_highrise,
    )
    if LANDMARKS:
        recipes.update(LANDMARKS())
    return recipes


def compile_architecture(context, buildings, geography, terrain=None, vegetation=None):
    """Resolve recipes against stable geographic IDs before the game loads."""
    from .model_queue import ModelQueue

    with ModelQueue(getattr(context, "build_cache", None), getattr(context, "model_workers", None)) as queue:
        return _compile(context, buildings, geography, terrain, vegetation, queue)


def _compile(context, buildings, geography, terrain, vegetation, queue):
    cemeteries = [f for f in geography["features"] if f["properties"].get("structure") == "cemetery"]
    if not (cemeteries or context.config.get("architecture_file") or context.config.get("architecture_imports")):
        return []
    from .city_defaults import DECK_RECIPES, FIT_DECK

    recipes = recipe_table()
    features = {f["id"]: f for layer in (buildings, geography) for f in layer["features"]}
    _, south, _, north = context.bbox
    metres_lon = metres_per_degree_lon((south + north) / 2)
    houses = {f["id"] for f in buildings["features"]}
    result = []
    keys = {}  # target: what decides the parts of its model, for the build cache
    targets = set()
    osm = None

    def specifications():
        # Compile authored monuments first so a field can leave their footprints clear.
        fields = []
        for _, entries in architecture_catalogs(context.config, context.reference):
            for entry in entries:
                if entry["recipe"] == "grave_field":
                    fields.append(entry)
                else:
                    yield entry
        yield from fields
        # A reviewed treatment always wins, including a non-grave model of a memorial site.
        for site in cemeteries:
            if site["id"] not in targets:
                yield dict(target=site["id"], recipe="grave_field",
                           evidence="Illustrative grave plots within the mapped outline. Individual burials are unknown.",
                           sources=[context.config["source"]])

    def place(spec, lon, lat, local, point_model, key, parts, ground_cover):
        """Add a compiled model to the scene. Runs in catalogue order, after the models before it."""
        target, feature = spec["target"], features[spec["target"]]
        if not parts:
            return  # Tiny or completely occupied graveyard.
        if spec.get("fences"):
            from .fences import draw
            from .scene_tiles import elevation

            base = elevation(terrain, 0, lon, lat) if terrain else 0.0
            # The viewer lays a model on a mapped area or line over the ground point by point, unless it is anchored.
            draped = not (point_model or spec.get("ground_anchor") or target in houses)

            def ground(x, z):
                if draped or not terrain:
                    return 0.0
                return elevation(terrain, 0, lon + x / metres_lon, lat - z / METRES_PER_DEGREE_LAT) - base

            around = Model()
            draw(around, spec["fences"], local, ground)
            parts = [*parts, *around.parts]
            key = key and fingerprint([key, around.parts])
        keys[target] = key
        for covered in ground_cover:
            _clear_paths(Polygon([(lon + x / metres_lon, lat - z / 111132) for x, z in covered]), geography)
        result.append(
            dict(
                target=target,
                origin=[round(lon, 10), round(lat, 10)],
                name=spec.get("name") or feature["properties"].get("name"),
                parts=parts,
                evidence=spec["evidence"],
                sources=spec["sources"],
            )
        )
        if anchor := spec.get("ground_anchor"):
            result[-1]["ground_anchor"] = dict(
                location=anchor["location"], offset_m=_number(anchor["offset_m"])
            )

    yard = obstacles = None
    for spec in specifications():
        if READS_PLACED & spec.keys() or spec["recipe"] in ("grave_field", *DECK_RECIPES):
            queue.drain()
        target = spec["target"]
        if target in targets or target not in features:
            raise ValueError(f"Expected exactly one mapped object for landmark target {target}.")
        targets.add(target)
        feature = features[target]
        footprint = shape(feature["geometry"])
        point_model = footprint.geom_type == "Point" and feature["properties"].get("kind") == "memorial"
        if not point_model and footprint.geom_type != "Polygon":
            raise ValueError(f"Expected one polygon for landmark {target}.")
        lon, lat = footprint.centroid.coords[0]

        def local(coords, lon=lon, lat=lat):  # kept until the model is placed
            return [[(x - lon) * metres_lon, (lat - y) * METRES_PER_DEGREE_LAT] for x, y in coords]

        ring = local(footprint.coords if point_model else footprint.exterior.coords)
        x, z = zip(*ring)
        frame = dict(
            ring=ring,
            width=max(x) - min(x),
            depth=max(z) - min(z),
            id=target,
            height=feature["properties"].get("height_m", 0),
            floors=feature["properties"].get("floors"),
        )
        frame["courtyards"] = [] if point_model else [local(hole.coords) for hole in footprint.interiors]
        if not point_model and footprint.interiors:
            frame["interior_rings"] = [local(hole.coords) for hole in footprint.interiors]
        frame["anchors"] = {name: local([coords])[0] for name, coords in spec.get("anchors", {}).items()}
        if "params" in spec:
            frame["params"] = spec["params"]
        if spec["recipe"] == "grave_field":
            obstacles = obstacles or _grave_obstacles(buildings, geography, vegetation, result, metres_lon)
            frame["obstacles"] = obstacles(footprint, lon, lat)
            params = dict(context.config.get("grave_field", {}))
            religion = feature["properties"].get("religion")
            if religion == "jewish":
                params["style"] = "jewish"
            elif religion and religion != "christian":
                params.setdefault("crosses", 0)
            frame["params"] = {**params, **(spec.get("params") or {})}
        if spec["recipe"] == "town_house" and not spec.get("ground_anchor"):
            yard = yard or _yards(buildings, geography, terrain, metres_lon)
            frame["yard"] = yard(target, lon, lat, ring, (spec.get("params") or {}).get("ground_reach_m", YARD_REACH_M))
        elif "ground_reach_m" in (spec.get("params") or {}):  # a paved yard laid out by hand: only the slope of the ground
            yard = yard or _yards(buildings, geography, terrain, metres_lon)
            frame["yard"] = dict(yard(target, lon, lat, ring, spec["params"]["ground_reach_m"]), ways=[])
        if spec.get("mapped_paths"):
            frame["mapped_paths"] = {}
            for name, feature_id in spec["mapped_paths"].items():
                path = features.get(feature_id)
                if (
                    not path
                    or path["geometry"]["type"] != "LineString"
                    or path["properties"].get("kind") != "path"
                    or not footprint.buffer(0.00008).covers(shape(path["geometry"]))
                ):
                    raise ValueError(f"Mapped building access path does not match {target}: {feature_id}")
                path["properties"]["architecture_target"] = target
                frame["mapped_paths"][name] = local(path["geometry"]["coordinates"])
        if deck_axis := feature["properties"].get("deck_axis"):
            frame["line"] = local(deck_axis)
            frame["deck_lift_m"] = feature["properties"].get("deck_lift_m", 0)
            frame["carriageway_width_m"] = feature["properties"]["carriageway_width_m"]
        if spec["recipe"] in DECK_RECIPES:
            def geographic(point):
                return [lon + point[0] / metres_lon, lat - point[1] / METRES_PER_DEGREE_LAT]

            FIT_DECK(frame, feature, geography["features"], local, geographic)
        frame["part_rings"], frame["part_attributes"] = {}, {}
        for name, way_id in spec.get("osm_building_parts", {}).items():
            if osm is None:
                osm = area_document(context)
            nodes, ways, _ = osm
            way = ways.get(str(way_id))
            if way is None or _tags(way).get("building:part", "no") == "no":
                raise ValueError(f"Missing OSM building part {way_id} for {target}.")
            coords = _coordinates(way, nodes)
            if len(coords) < 4 or coords[0] != coords[-1]:
                raise ValueError(f"Expected a closed ring for OSM building part {way_id}.")
            part = Polygon(coords)
            overlap = spec.get("osm_part_minimum_overlap", 0.9)
            if (
                not 0.8 <= overlap <= 1
                or not part.is_valid
                or part.area == 0
                or part.intersection(footprint).area < overlap * part.area
            ):
                raise ValueError(f"OSM building part {way_id} does not match {target}.")
            frame["part_rings"][name] = local(coords)
            frame["part_attributes"][name] = _tags(way)
        centerline = spec.get("centerline")
        if centerline:
            line = features.get(centerline)
            if not line or line["geometry"]["type"] != "LineString":
                raise ValueError(f"Missing deck alignment for {target}.")
            frame["line"] = local(line["geometry"]["coordinates"])
        if access := spec.get("roof_access"):
            for ramp in [access, *access.get("other_ramps", [])]:
                drive = features.get(ramp["feature"])
                if not drive or drive["geometry"]["type"] != "LineString":
                    raise ValueError(f"Missing roof access line for {target}.")
                descending = ramp.get("descending", False)
                endpoint = drive["geometry"]["coordinates"][0 if descending else -1]
                if footprint.distance(Point(endpoint)) > 0.00001:
                    raise ValueError(f"Roof access does not meet {target}.")
                attrs = dict(target=target, origin=[lon, lat], height_m=access["height_m"])
                drive["properties"]["roof_access"] = dict(attrs, descending=True) if descending else attrs
            frame["roof_aisles"] = []
            for aisle_id in access.get("aisles", []):
                aisle = features.get(aisle_id)
                if (
                    not aisle
                    or aisle["geometry"]["type"] != "LineString"
                    or not footprint.buffer(1e-7).covers(shape(aisle["geometry"]))
                ):
                    raise ValueError(f"Roof parking aisle outside {target}: {aisle_id}")
                aisle["properties"]["roof_access"] = dict(attrs, level=True)
                frame["roof_aisles"].append(local(aisle["geometry"]["coordinates"]))
        if spec["recipe"] not in recipes:
            raise ValueError(f"Unknown recipe {spec['recipe']!r} for {target}. Choose from {sorted(recipes)}")
        queue.add(recipes[spec["recipe"]], spec, feature, frame, partial(place, spec, lon, lat, local, point_model),
                  may_be_empty=spec["recipe"] == "grave_field")
    queue.drain()
    _settle_row(result, {f["id"] for f in buildings["features"]}, terrain, metres_lon, queue, keys)
    return result


def _settle_row(models, buildings, terrain, metres_lon, queue, keys):
    """Houses that stand wall to wall are drawn by themselves, often a little into each other."""
    from .model_overlaps import settle_neighbours
    from .scene_tiles import elevation

    houses = [m for m in models if m["target"] in buildings]
    places = []
    for house in houses:
        anchor = house.get("ground_anchor") or dict(location=house["origin"], offset_m=0)
        base = elevation(terrain, 0, *anchor["location"]) if terrain else 0
        lon, lat = house["origin"]
        places.append((lon * metres_lon, base + anchor["offset_m"], -lat * METRES_PER_DEGREE_LAT))
    keys = [keys[house["target"]] for house in houses]

    def remember(a, b, compute):
        value, key = queue.settled([keys[a], keys[b], places[a], places[b]], compute)
        if value:
            keys[a], keys[b] = (key and [key, "first"]), (key and [key, "second"])
        return value

    settle_neighbours([house["parts"] for house in houses], places, remember if queue.cache else None)
