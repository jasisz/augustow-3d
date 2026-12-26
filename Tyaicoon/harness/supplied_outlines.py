# SPDX-License-Identifier: GPL-3.0-or-later
"""Buildings the map does not have, and outlines it draws beside their walls or only in part (`building_outlines_file`, docs/BUILD.md).

    {"sources": {"register": {"name": ..., "url": ..., "license": ..., "date": ..., "method": ...}},
     "buildings": {"building-register-17": {"from": "register", "outline": [[lon, lat], ...], "building": "shed"}},
     "moved": {"building-osm-way-42": {"from": "register", "move_m": [1.5, -0.5]}},
     "redrawn": {"building-osm-way-43": {"from": "register", "outline": [[lon, lat], ...]}}}

A building may also carry `holes`, `floors`, `name`, `status` ("Observed", "Derived" or "Estimated", by default "Derived") and `method`."""

import json
import math
from dataclasses import dataclass, field

from shapely.affinity import translate
from shapely.geometry import Polygon, shape
from shapely.strtree import STRtree

from .geo import METRES_PER_DEGREE_LAT, metres_per_degree_lon

STATUS = ("Observed", "Derived", "Estimated")
FARTHEST_M = 10          # a building drawn farther off than this is another building
MOST_SHARED = 0.05       # of the smaller outline: neighbours touch, they do not stand in each other


@dataclass
class Supplied:
    sources: dict = field(default_factory=dict)
    buildings: dict = field(default_factory=dict)
    moved: dict = field(default_factory=dict)
    redrawn: dict = field(default_factory=dict)

    def source(self, record):
        return self.sources[record["from"]]

    def outlines(self):
        """(id, record, polygon in degrees) of the buildings the map does not have, by id."""
        for key, record in sorted(self.buildings.items()):
            yield key, record, Polygon(record["outline"], record.get("holes") or ())

    def tagged(self):
        """The same buildings as the map would give them: (id, url, tags, polygon, date)."""
        for key, record, polygon in self.outlines():
            tags = {"building": record.get("building", "yes")}
            if record.get("name"):
                tags["name"] = record["name"]
            if record.get("floors"):
                tags["building:levels"] = str(record["floors"])
            source = self.source(record)
            yield key, source["url"], tags, polygon, record.get("date", source.get("date"))

    def place(self, key, polygon):
        """The mapped outline where the file says it stands, or the one the file has instead."""
        if record := self.redrawn.get(key):
            return Polygon(record["outline"], record.get("holes") or ())
        if not (record := self.moved.get(key)):
            return polygon
        east, north = record["move_m"]
        return translate(polygon, east / metres_per_degree_lon(polygon.centroid.y), north / METRES_PER_DEGREE_LAT)

    def told(self, key):
        """What a building's record says about its outline, when this file has a word in it."""
        if not (record := self.buildings.get(key) or self.moved.get(key) or self.redrawn.get(key)):
            return {}
        source = self.source(record)
        return dict(footprint_status=record.get("status", "Derived"), footprint_method=record.get("method", source["method"]),
                    **(dict(footprint_moved_m=record["move_m"], footprint_reference=source["url"]) if key in self.moved else {}),
                    **(dict(footprint_redrawn=True, footprint_reference=source["url"]) if key in self.redrawn else {}))


def _numbers(values, count):
    return isinstance(values, list) and len(values) == count and all(type(v) in (int, float) and math.isfinite(v) for v in values)


def load(context):
    """The file of the area, checked; empty when the area names none."""
    if not (name := context.config.get("building_outlines_file")):
        return Supplied()
    document = json.loads(context.reference(name).read_text())
    found = Supplied(document["sources"], document.get("buildings", {}), document.get("moved", {}), document.get("redrawn", {}))
    for key, record in {**found.buildings, **found.moved, **found.redrawn}.items():
        source = found.sources.get(record.get("from"))
        if not source or not all(source.get(k) for k in ("name", "url", "method")):
            raise ValueError(f"{name}: {key} needs a source with a name, a url and a method")
    for key, record in (*found.buildings.items(), *found.redrawn.items()):
        rings = [record.get("outline"), *(record.get("holes") or ())]
        if key in found.buildings and key.startswith("building-osm-"):
            raise ValueError(f"{name}: {key} looks like an id of the map; move or redraw that outline instead")
        if record.get("status", "Derived") not in STATUS:
            raise ValueError(f"{name}: {key} has the status {record['status']!r}, use one of {', '.join(STATUS)}")
        if any(not isinstance(r, list) or len(r) < 3 or not all(_numbers(p, 2) for p in r) for r in rings) or not Polygon(rings[0], rings[1:]).is_valid:
            raise ValueError(f"{name}: {key} needs one closed outline that does not cross itself, as [longitude, latitude]")
    for key, record in found.moved.items():
        if key in found.buildings:
            raise ValueError(f"{name}: {key} is supplied here, so give its outline where it stands")
        if key in found.redrawn:
            raise ValueError(f"{name}: {key} is both moved and redrawn")
        if not _numbers(record.get("move_m"), 2) or not 0 < math.hypot(*record["move_m"]) <= FARTHEST_M:
            raise ValueError(f"{name}: {key} needs move_m, metres [east, north], at most {FARTHEST_M} in all")
    return found


def check_room(supplied, features):
    """A ValueError when a supplied, moved or redrawn outline stands in another building: then one of the two is wrong."""
    placed = [k for k, f in enumerate(features) if f["id"] in supplied.buildings or f["id"] in supplied.moved or f["id"] in supplied.redrawn]
    if not placed:
        return
    shapes = [shape(f["geometry"]) for f in features]
    tree = STRtree(shapes)
    for k in placed:
        for j in tree.query(shapes[k], predicate="intersects"):
            if j == k:
                continue
            shared = shapes[k].intersection(shapes[j]).area / min(shapes[k].area, shapes[j].area)
            if shared > MOST_SHARED:
                raise ValueError(f"{features[k]['id']} stands in {features[j]['id']}: they share {shared:.0%} of the smaller outline")
