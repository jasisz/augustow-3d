# SPDX-License-Identifier: GPL-3.0-or-later
"""Buildings the map does not have, and outlines moved onto their walls, in an invented town (tests/fictional_towns.py)."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import fictional_towns as towns
from shapely.geometry import shape

from harness.osm_footprints import build_osm_footprints

TOWN = "fern-close"
SOURCES = {"register": dict(name="Register", url="https://example.org/register", license="Open", date="2025-01-01", method="outline of the land register"),
           "survey": dict(name="Survey", url="https://example.org/survey", method="fitted to measured heights")}


def ring(east, north, width, depth):
    corners = ((0, 0), (width, 0), (width, depth), (0, depth))
    return [list(towns._point(towns.TOWNS[TOWN], east + x, north + y)) for x, y in corners]


class Outlines(unittest.TestCase):
    def build(self, buildings=None, moved=None, redrawn=None, sources=SOURCES, **config):
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            area = json.loads(towns.write(folder, TOWN).read_text()) | config
            if buildings is not None or moved is not None or redrawn is not None:
                (folder / "outlines.json").write_text(json.dumps(dict(sources=sources, buildings=buildings or {}, moved=moved or {}, redrawn=redrawn or {})))
                area["building_outlines_file"] = "outlines.json"
            collection, metrics = build_osm_footprints(SimpleNamespace(config=area, bbox=area["bbox"], reference=lambda n: folder / n))
            return {f["id"]: f for f in collection["features"]}, metrics

    def refused(self, text, **files):
        with self.assertRaises(ValueError) as error:
            self.build(**files)
        self.assertIn(text, str(error.exception))

    def test_a_building_of_a_register_stands_among_the_mapped_ones(self):
        plain, _ = self.build()
        record = {"from": "register", "outline": ring(150, 20, 10, 10), "building": "garage", "floors": 1, "name": "Boat house"}
        built, metrics = self.build({"building-register-17": record})
        added = built.pop("building-register-17")["properties"]
        self.assertEqual(built, plain)
        self.assertEqual((added["building_type"], added["floors"], added["name"], added["footprint_area_m2"]), ("garage", 1, "Boat house", 100.5))
        self.assertEqual((added["footprint_source"], added["footprint_status"]), ("https://example.org/register", "Derived"))
        self.assertEqual(added["footprint_method"], "outline of the land register")
        self.assertEqual(added["_activity_date"], "2025-01-01")
        self.assertEqual((metrics["supplied_outlines"], metrics["moved_outlines"]), (1, 0))
        self.assertIn(dict(name="Register", url="https://example.org/register", license="Open", date="2025-01-01"), metrics["sources"])

    def test_heights_of_the_area_file_reach_a_supplied_building(self):
        key = "building-register-17"
        override = {key: dict(height_m=4.2, height_method="Measured", height_status="Derived", url="https://example.org/survey")}
        built, _ = self.build({key: {"from": "register", "outline": ring(150, 20, 10, 10)}}, building_overrides=override)
        self.assertEqual((built[key]["properties"]["height_m"], built[key]["properties"]["height_status"]), (4.2, "Derived"))

    def test_an_outline_moves_and_says_so(self):
        key = towns.way_id(2001)
        before, after = self.build()[0][key], self.build(moved={key: {"from": "survey", "move_m": [2, -1.5]}})[0][key]
        a, b = (shape(f["geometry"]) for f in (before, after))
        west, south = towns._point(towns.TOWNS[TOWN], 0, 0)
        east, north = towns._point(towns.TOWNS[TOWN], 2, -1.5)
        self.assertAlmostEqual(b.centroid.x - a.centroid.x, east - west, 7)
        self.assertAlmostEqual(b.centroid.y - a.centroid.y, north - south, 6)
        self.assertEqual((after["properties"]["footprint_moved_m"], after["properties"]["footprint_reference"]), ([2, -1.5], "https://example.org/survey"))
        self.assertEqual(after["properties"]["footprint_source"], before["properties"]["footprint_source"])

    def test_an_outline_drawn_in_part_is_redrawn_and_keeps_its_identity(self):
        key = towns.way_id(2001)
        corners = ring(20, 20, 14, 11)
        before, (built, metrics) = self.build()[0][key], self.build(redrawn={key: {"from": "register", "outline": corners}})
        after = built[key]
        self.assertEqual(shape(after["geometry"]).normalize(), shape(dict(type="Polygon", coordinates=[corners + corners[:1]])).normalize())
        self.assertEqual((after["properties"]["footprint_redrawn"], after["properties"]["footprint_reference"], metrics["redrawn_outlines"]), (True, "https://example.org/register", 1))
        self.assertEqual((after["properties"]["name"], after["properties"]["footprint_source"]), (before["properties"]["name"], before["properties"]["footprint_source"]))
        self.assertNotAlmostEqual(after["properties"]["footprint_area_m2"], before["properties"]["footprint_area_m2"], 0)
        self.refused("both moved and redrawn", redrawn={key: {"from": "register", "outline": corners}}, moved={key: {"from": "survey", "move_m": [1, 0]}})
        self.refused("they share", redrawn={key: {"from": "register", "outline": ring(20, 20, 60, 20)}})
        self.refused("does not cross itself", redrawn={key: {"from": "register", "outline": [corners[k] for k in (0, 2, 1, 3)]}})

    def test_nothing_may_stand_in_another_building(self):
        self.refused("building-osm-way-2002", buildings={"building-register-17": {"from": "register", "outline": ring(55, 25, 10, 10)}})
        self.refused("they share", moved={towns.way_id(2002): {"from": "survey", "move_m": [9, 0]}},
                     buildings={"building-register-17": {"from": "register", "outline": ring(64, 25, 5, 5)}})
        built, _ = self.build({"building-register-17": {"from": "register", "outline": ring(62, 20, 10, 18)}})       # a shared wall is fine
        self.assertIn("building-register-17", built)

    def test_records_that_do_not_hold_are_refused(self):
        good = {"from": "register", "outline": ring(150, 20, 10, 10)}
        cross = [good["outline"][k] for k in (0, 2, 1, 3)]
        for text, record in (("needs a source", {**good, "from": "hearsay"}), ("does not cross itself", {**good, "outline": cross}),
                             ("does not cross itself", {**good, "outline": good["outline"][:2]}), ("status", {**good, "status": "Certain"})):
            self.refused(text, buildings={"building-register-17": record})
        self.refused("looks like an id of the map", buildings={towns.way_id(9): good})
        for move in ([0, 0], [30, 0], [1], ["a", 1]):
            self.refused("move_m", moved={towns.way_id(2001): {"from": "survey", "move_m": move}})


if __name__ == "__main__":
    unittest.main()
