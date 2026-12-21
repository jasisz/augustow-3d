# SPDX-License-Identifier: GPL-3.0-or-later
"""Compile what the viewer's search finds: house numbers, streets and named places of one scene.

The index is a separate file that the viewer loads when the search is first opened. Every entry comes from the scene it
belongs to: a house number needs its building there, so two versions of a city each find only their own. The area's
`search_file` holds what only the city knows: which building names to list, words a visitor may leave out, shorter or
fuller names and places the map does not name. docs/SCENES.md describes the fields."""

import json
import math
import re
import unicodedata
from collections import Counter, defaultdict

from shapely import STRtree, line_merge, polygonize, transform, union_all
from shapely.geometry import Point, shape

VERSION = 1
STEP = 1e5  # positions are whole hundred-thousandths of a degree, about a metre
NEAR_BUILDING_M = 4
NEAR_STREET_M = 150
KINDS = {"landmark", "district", "monument", "school", "fountain", "water", "street", "place", "worship", "health",
         "culture", "office", "station", "bridge", "pier", "lake", "lock", "park", "cemetery", "beach"}
FIELDS = {"version", "optional", "words", "kinds", "skip", "rename", "aliases", "featured", "places"}
OTHER_LETTERS = str.maketrans("łøđ", "lod")
RENAMED = re.compile(r"^(.+?) \((.+)\)$")  # a street sign of another time: "Old name (now New name)"


def words(text):
    plain = unicodedata.normalize("NFKD", text.lower().translate(OTHER_LETTERS))
    return re.findall(r"[a-z0-9]+", "".join(c for c in plain if not unicodedata.combining(c)))


def check_profile(profile):
    if not isinstance(profile, dict) or profile.get("version") != VERSION:
        raise ValueError(f"The search profile needs version {VERSION}")
    if unknown := set(profile) - FIELDS:
        raise ValueError(f"Unknown search profile fields: {sorted(unknown)}")
    for kind in [k for k, _ in profile.get("kinds", [])] + [p.get("kind") for p in profile.get("places", [])]:
        if kind not in KINDS:
            raise ValueError(f"Unknown search kind: {kind}")
    for place in profile.get("places", []):
        if not place.get("name") or ("building" in place) == ("lon" in place and "lat" in place):
            raise ValueError("A search place needs a name and either a building or a position")


class Index:
    def __init__(self, scene, profile, area_id, fronts):
        check_profile(profile)
        self.profile, self.area_id, self.fronts = profile, area_id, fronts
        w, s, e, n = self.bbox = scene["bbox"]
        self.kx, self.ky = 111_320 * math.cos(math.radians((s + n) / 2)), 111_132
        self.kinds = [(kind, re.compile(pattern)) for kind, pattern in profile.get("kinds", [])]
        self.skip = [re.compile(pattern) for pattern in profile.get("skip", [])]
        self.buildings = {f["id"]: f for f in scene["buildings"]["features"]}
        self.plans = {key: self.metric(f["geometry"]) for key, f in self.buildings.items()}
        self.ids = list(self.plans)
        self.tree = STRtree(list(self.plans.values()))
        self.modelled = {m["target"]: m["name"] for m in scene.get("architecture") or [] if m.get("name")}
        self.geography = scene["geography"]["features"]
        self.fountains = (scene.get("fountains") or {}).get("features", [])
        lines = defaultdict(list)
        self.every_road = []
        for f in self.geography:
            p = f["properties"]
            if p["kind"] in ("road", "path") and f["geometry"]["type"].endswith("LineString"):
                line = self.metric(f["geometry"])
                if p["kind"] == "road":
                    self.every_road.append(line)
                if p.get("name"):
                    lines[p["name"]].append(line)
        self.roads = {name: union_all(parts) for name, parts in lines.items()}
        self.road_tree = STRtree(self.every_road)
        self.road_words = {name: set(self.spelled(name)) for name in self.roads}
        self.places = {}
        self.missing = 0

    def metric(self, geometry):
        geometry = shape(geometry) if isinstance(geometry, dict) else geometry
        return transform(geometry, lambda c: c * [self.kx, self.ky])

    def spelled(self, text):
        """Words of a name with the profile's abbreviations written out."""
        short = self.profile.get("words", {})
        return [w for word in words(text) for w in words(short.get(word, word))]

    def at(self, point, distance, heading):
        return [round(point.x / self.kx, 5), round(point.y / self.ky, 5), round(distance), round(heading) % 360]

    def renamed(self, name):
        return self.profile.get("rename", {}).get(name, name)

    def allowed(self, name):
        return not any(p.search(name) for p in self.skip)

    def kind(self, name, usual=None):
        return next((kind for kind, pattern in self.kinds if pattern.search(name)), usual)

    def view(self, key, street=None, point=None):
        """Look at a building from its street: from the front of a modelled one, else from the street it belongs to."""
        plan = self.plans[key]
        centre = point or plan.centroid
        x0, y0, x1, y1 = plan.bounds
        height = min(self.buildings[key]["properties"].get("height_m") or 6, 60)
        distance = min(180, 45 + 1.1 * math.hypot(x1 - x0, y1 - y0) + height)
        eye = None
        if front := self.fronts.get(key):
            eye = self.metric(Point(front))
            centre = plan.centroid
        else:
            road = self.roads.get(street)
            if road is None or road.distance(centre) > NEAR_STREET_M:
                nearest = self.road_tree.nearest(centre) if self.every_road else None
                road = None if nearest is None else self.every_road[nearest]
            if road is not None and road.distance(centre) <= NEAR_STREET_M:
                eye = road.interpolate(road.project(centre)) if road.geom_type == "LineString" else min(
                    (part.interpolate(part.project(centre)) for part in road.geoms), key=centre.distance)
        heading = 0
        if eye is not None and eye.distance(centre) > .5:
            heading = math.degrees(math.atan2(centre.x - eye.x, centre.y - eye.y))
        return self.at(point or centre, distance, heading)

    def add(self, name, kind, view, aliases=""):
        if not self.allowed(name):
            return
        w, s, e, n = self.bbox
        if w <= view[0] <= e and s <= view[1] <= n and (name, kind) not in self.places:
            extra = " ".join(filter(None, [aliases, self.profile.get("aliases", {}).get(name, "")]))
            self.places[name, kind] = [name, self.kind(name, kind), *view] + ([extra] if extra else [])

    def title(self, name):
        """A building's name without the address that follows it."""
        head, comma, tail = name.partition(", ")
        tail_words = set(words(tail))
        known = any(len(w) > 3 and w in tail_words for road in self.road_words.values() for w in road)
        return head if comma and known and head.count("(") == head.count(")") else name

    def add_buildings(self):
        for key, feature in self.buildings.items():
            for name in (self.modelled.get(key), feature["properties"].get("name")):
                if not name:
                    continue
                name = self.renamed(self.title(self.renamed(name)))
                # Only names of a listed kind: most named buildings of a map are shops and firms.
                if self.kind(name) and self.allowed(name):
                    self.add(name, None, self.view(key))
                    break

    def add_geography(self):
        waters = defaultdict(list)
        for f in self.geography:
            p = f["properties"]
            name = self.renamed(self.modelled.get(f["id"]) or p.get("name"))
            if not name or p["kind"] not in ("water", "pier", "memorial"):
                continue
            shape_m = self.metric(f["geometry"])
            if p["kind"] == "water":
                waters[name].append((shape_m, p.get("waterType")))
            else:
                x0, y0, x1, y1 = shape_m.bounds
                size = math.hypot(x1 - x0, y1 - y0)
                cemetery = p.get("structure") == "cemetery"
                kind = "cemetery" if cemetery else {"pier": "pier", "memorial": "monument"}[p["kind"]]
                distance = min(220 if cemetery else 350, max(60, 1.5 * size))
                self.add(name, kind, self.at(shape_m.representative_point(), distance, 0))
        for name, parts in waters.items():
            areas = [g for g, _ in parts if g.area]
            body = max(areas or [g for g, _ in parts], key=lambda g: g.area or g.length)
            if areas:
                point, distance = body.representative_point(), min(1300, max(250, .9 * math.sqrt(body.area)))
            else:
                point, distance = body.interpolate(.5, normalized=True), 260
            self.add(name, "lake" if any(kind == "lake" for _, kind in parts) else "water", self.at(point, distance, 0))
        for f in self.fountains:
            if name := f["properties"].get("name"):
                self.add(name, "fountain", self.at(self.metric(f["geometry"]), 70, 0))

    def add_profile_places(self):
        for place in self.profile.get("places", []):
            if place.get("only") and self.area_id not in place["only"]:
                continue
            if key := place.get("building"):
                if key not in self.plans:
                    self.missing += 1
                    continue
                view = self.view(key)
            else:
                view = self.at(self.metric(Point(place["lon"], place["lat"])), 200, 0)
            view[2:] = [place.get("distance_m", view[2]), place.get("heading_deg", view[3])]
            self.add(place["name"], place["kind"], view, place.get("aliases", ""))

    def street_view(self, road):
        merged = line_merge(road) if road.geom_type != "LineString" else road
        square = max(polygonize(getattr(road, "geoms", [road])).geoms, key=lambda g: g.area, default=None)
        if square and 2 * square.length > merged.length:  # a square or a roundabout: look at its middle
            return self.at(square.centroid, min(380, max(120, 1.4 * math.sqrt(square.area))), 0)
        line = max(getattr(merged, "geoms", [merged]), key=lambda g: g.length)
        middle = line.length / 2
        a, b = line.interpolate(max(0, middle - 15)), line.interpolate(middle + 15)
        heading = math.degrees(math.atan2(b.x - a.x, b.y - a.y))
        # Of the two ways along a street take the one that looks north: its houses then have the sun behind the viewer.
        if math.cos(math.radians(heading)) < 0:
            heading += 180
        return self.at(line.interpolate(middle), min(380, max(140, .6 * merged.length)), heading)

    def street_of(self, name):
        """(road, shown name, former name) of an address: spellings differ, and a sign may show a former name."""
        if name in self.roads:
            return name, name, None
        own = set(self.spelled(name))
        found = [road for road, have in self.road_words.items() if own and own <= have]
        if len(found) != 1:
            last = (self.spelled(name) or [""])[-1]
            found = [road for road, have in self.road_words.items() if len(last) > 3 and last in have]
        if len(found) != 1:
            return None, name, None
        if (parts := RENAMED.match(found[0])) and own & set(words(parts[2])):
            return found[0], name, parts[1]
        return found[0], found[0], None

    def streets(self, nodes, ways, relations, aliases):
        """House numbers from address points and building outlines, by street."""
        from .geography_osm import _tags

        found = defaultdict(dict)
        towns = Counter()
        resolved = {}

        def take(tags, key, point=None):
            number = tags.get("addr:housenumber")
            town = tags.get("addr:city") or tags.get("addr:place") or ""
            street = tags.get("addr:street") or tags.get("addr:place")
            if not number or not street or key not in self.plans:
                return
            if not tags.get("addr:street"):
                town = street
            if street not in resolved:
                resolved[street] = self.street_of(street)
            road, shown, former = resolved[street]
            towns[town] += 1
            for part in re.split(r"[;,]", number):
                if part := part.strip().upper():
                    found[road, shown, former, town].setdefault(part, (key, point))

        for kind, records in (("way", ways), ("relation", relations)):
            for ref, record in records.items():
                take(_tags(record), f"building-osm-{kind}-{ref}")
        for tags, position in nodes:
            point = self.metric(Point(position))
            near = self.tree.query(point, predicate="dwithin", distance=NEAR_BUILDING_M)
            if len(near):
                take(tags, self.ids[min(near, key=lambda i: self.tree.geometries[i].distance(point))], point)

        home = towns.most_common(1)[0][0] if towns else ""
        rows = []
        used = set()
        merged = defaultdict(dict)
        for (road, shown, former, town), numbers in found.items():
            town = "" if town in (home, shown) else town
            merged[road, shown, former, town] = numbers | merged[road, shown, former, town]
        for (road, shown, former, town), numbers in merged.items():
            homes = {n: self.view(key, road, point) for n, (key, point) in numbers.items()}
            listed = road and road not in used and not former
            view = self.street_view(self.roads[road]) if listed else [*next(iter(homes.values()))[:2], 0, 0]
            if listed:
                used.add(road)
            order = sorted(homes, key=lambda n: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", n)])
            packed = ";".join(
                f"{n},{round((homes[n][0] - view[0]) * STEP)},{round((homes[n][1] - view[1]) * STEP)},"
                f"{homes[n][2]},{homes[n][3]}" for n in order)
            rows.append([shown, town, former or "", aliases.get(road, ""), *view, packed])
        for road in self.roads:
            if road not in used and self.allowed(road):
                rows.append([road, "", "", aliases.get(road, ""), *self.street_view(self.roads[road]), ""])
        # Distance 0 marks a group of houses without a street of that name to look at.
        return sorted(rows, key=lambda row: (words(row[0]), row[1]))

    def featured(self, streets):
        names = [*(row[0] for row in self.places.values()), *(row[0] for row in streets if row[6])]
        return [name for start in self.profile.get("featured", []) if (name := next(
            (n for n in names if n.startswith(start)), None))]


def street_aliases(ways):
    """Other mapped names of a street, for the search only."""
    from .geography_osm import _tags

    found = defaultdict(dict)
    for way in ways.values():
        tags = _tags(way)
        if tags.get("highway") and tags.get("name"):
            for key in ("alt_name", "old_name", "loc_name", "official_name", "short_name"):
                if tags.get(key):
                    found[tags["name"]][tags[key]] = True
    return {name: " ".join(others) for name, others in found.items()}


def compile_index(scene, profile, area_id, fronts=None, osm=((), {}, {})):
    """`osm` holds address points [(tags, (lon, lat))], ways and relations."""
    index = Index(scene, profile, area_id, fronts or {})
    index.add_buildings()
    index.add_geography()
    index.add_profile_places()
    nodes, ways, relations = osm
    streets = index.streets(nodes, ways, relations, street_aliases(ways))
    short = {" ".join(words(k)): " ".join(words(v)) for k, v in profile.get("words", {}).items()}
    data = dict(
        version=VERSION, optional=[w for text in profile.get("optional", []) for w in words(text)], words=short,
        streets=streets, places=sorted(index.places.values(), key=lambda row: words(row[0])),
        featured=index.featured(streets),
    )
    return data, index.missing


def build(context, scene, directory):
    """Write the index beside the scene and return its reference."""
    from .bundle_io import store
    from .geography_osm import _tags, read_extract

    config = context.config
    profile = json.loads(context.reference(config["search_file"]).read_text(encoding="utf-8"))
    fronts = {}
    if name := config.get("architecture_file"):
        for entry in json.loads(context.reference(name).read_text(encoding="utf-8")):
            anchors = entry.get("anchors") or {}
            side = (entry.get("params") or {}).get("front_at", "front")
            if isinstance(side, str) and side in anchors:
                fronts[entry["target"]] = anchors[side]
    root = read_extract(context.reference(config["osm_file"]))
    ways = {e.get("id"): e for e in root.findall("way")}
    relations = {e.get("id"): e for e in root.findall("relation")}
    nodes = [(tags, (float(e.get("lon")), float(e.get("lat")))) for e in root.findall("node")
             if "addr:housenumber" in (tags := _tags(e))]
    data, missing = compile_index(scene, profile, config["id"], fronts, (nodes, ways, relations))
    reference = store(directory, "search", data)
    houses = sum(row[-1].count(";") + 1 for row in data["streets"] if row[-1])
    size = (directory / reference["file"]).stat().st_size
    print(f"Search: {houses} house numbers, {len(data['streets'])} streets, {len(data['places'])} places, "
          f"{size / 1000:.0f} kB" + (f"; {missing} profile places have no building here" if missing else ""))
    return dict(**reference, version=VERSION)
