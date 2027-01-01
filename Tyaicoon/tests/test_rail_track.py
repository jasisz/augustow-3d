# SPDX-License-Identifier: GPL-3.0-or-later
import math
import unittest
from types import SimpleNamespace
from unittest.mock import patch
from xml.etree import ElementTree as ET

from harness.footprint_geometry import projection
from harness.geography_osm import build_vectors
from harness.rail_track import (
    PATH_M,
    PIECE_M,
    RAIL_M,
    ROAD_M,
    TREE_CLEAR_M,
    bed_cover,
    clear_of_tracks,
    lay,
    pieces,
    settings,
    signal_post,
)
from harness.terrain_crossings import Lattice

LON0, LAT0 = 5.0, 53.0
MX = 111320 * math.cos(math.radians(LAT0 + 0.0018))


def at(x, z):
    return [LON0 + x / MX, LAT0 + z / 111132]


def feature(fid, kind, points, geometry="LineString", **props):
    shape = dict(type=geometry, coordinates=[at(*p) for p in points])
    if geometry == "Polygon":
        shape["coordinates"] = [shape["coordinates"]]
    elif geometry == "Point":
        shape["coordinates"] = at(*points[0])
    return dict(type="Feature", id=fid, geometry=shape, properties=dict(kind=kind, osmId=fid.split("-")[0], **props))


def track(fid, *points, **props):
    return feature(fid, "rail", points, gauge_mm=1435, track=dict(sleepers="wood", **props))


def terrain(height=lambda x, z: 50.0):
    rows = [height(10 * i, 400 - 10 * j) for j in range(41) for i in range(41)]
    return dict(bbox=[*at(0, 0), *at(400, 400)], columns=41, rows=41, elevations=rows)


class RailTrack(unittest.TestCase):
    def test_settings(self):
        self.assertIsNone(settings({}))
        self.assertEqual(settings({"rail_track": {"sleepers": "wood"}}), {"sleepers": "wood"})
        for bad in ({"sleepers": "steel"}, {"gauge": 1}, True):
            with self.assertRaises(ValueError):
                settings({"rail_track": bad})

    def test_pieces_cover_the_way_and_share_their_ends(self):
        metres = projection([*at(0, 0), *at(400, 400)])[0]
        way = [at(0, 0), at(250, 0), at(250, 120)]
        parts = pieces(way, metres)
        self.assertEqual(parts[0][0], way[0])
        self.assertEqual(parts[-1][-1], way[-1])
        self.assertTrue(all(a[-1] == b[0] for a, b in zip(parts, parts[1:])))
        self.assertIn(way[1], [p for part in parts for p in part])
        length = [sum(math.dist(metres(*a), metres(*b)) for a, b in zip(p, p[1:])) for p in parts]
        self.assertAlmostEqual(sum(length), 370, delta=1)
        self.assertLessEqual(max(length), PIECE_M)

    def test_the_level_runs_through_a_bump_and_neighbours_meet(self):
        ground = terrain(lambda x, z: 51.0 if x == 200 and z == 200 else 50.0)
        features = [track("1-a", (100, 200), (200, 200)), track("1-b", (200, 200), (300, 200))]
        out, report = lay(ground, features)
        a, b = (f["properties"]["track"]["top"] for f in features)
        self.assertEqual(a[-1], b[0])
        self.assertLess(a[-1], 50.7 + RAIL_M)
        self.assertEqual(a[0], 50 + RAIL_M)
        lat = Lattice(out)
        self.assertLess(lat.at(*lat.xy(*at(200, 200))), a[-1] - 0.3)  # the bump no longer buries the rails
        self.assertEqual(report["pieces"], 2)
        self.assertTrue(all(len(f["geometry"]["coordinates"]) == len(f["properties"]["track"]["top"]) for f in features))

    def test_rails_are_flush_in_a_crossing(self):
        for kind, height in (("road", ROAD_M), ("path", PATH_M)):
            features = [
                track("1-a", (100, 200), (200, 200), (300, 200)),
                feature("2", kind, [(200, 100), (200, 300)], width=6),
            ]
            _, report = lay(terrain(), features)
            self.assertEqual(report["level_crossings"], 1)
            line = zip(features[0]["geometry"]["coordinates"], features[0]["properties"]["track"]["top"])
            _, middle = min(line, key=lambda row: abs(row[0][0] - at(200, 200)[0]))
            self.assertAlmostEqual(middle, 50 + height, delta=0.016)

    def test_a_span_keeps_its_grade_and_replaces_its_slab(self):
        ground = terrain(lambda x, z: 45.0 if 190 <= x <= 210 else 50.0)
        slab = [(190, 196), (210, 196), (210, 204), (190, 204), (190, 196)]
        features = [
            track("1-a", (100, 200), (190, 200)),
            track("2-a", (190, 200), (210, 200), bridge=True),
            track("3-a", (210, 200), (300, 200)),
            feature("9", "bridge", slab, "Polygon", structure="deck-outline"),
        ]
        _, report = lay(ground, features)
        self.assertEqual(report["bridge_outlines_replaced"], ["9"])
        self.assertEqual(len(features), 3)
        for f in features:
            for top in f["properties"]["track"]["top"]:
                self.assertAlmostEqual(top, 50 + RAIL_M, delta=0.05)
        self.assertGreater(min(features[1]["properties"]["track"]["abutments_m"]), 5)
        self.assertNotIn("bridge", features[1]["properties"]["track"])

    def test_a_platform_stands_over_the_rails_and_a_barrier_beside_the_road(self):
        edge = [(150, 203), (250, 203), (250, 207), (150, 207), (150, 203)]
        features = [
            track("1-a", (100, 200), (300, 200)),
            feature("5", "platform", edge, "Polygon", track={}),
            feature("2", "road", [(120, 100), (120, 300)], width=6),
            feature("7", "rail", [(120, 200)], "Point", track=dict(post="barrier")),
        ]
        _, report = lay(terrain(), features)
        self.assertGreaterEqual(min(features[1]["properties"]["track"]["top"][0]), 50 + RAIL_M + 0.2)
        posts = [f for f in features if f["properties"]["track" if "track" in f["properties"] else "kind"] != "road"][2:]
        self.assertEqual((report["posts"], len(posts)), (2, 2))
        metres = projection([*at(0, 0), *at(400, 400)])[0]
        x0, z0 = metres(*at(120, 200))
        for p in posts:
            x, z = metres(*p["geometry"]["coordinates"])
            self.assertGreater(abs(x - x0), 3)
            self.assertGreater(abs(z - z0), 3)

    def test_signals_and_trees(self):
        self.assertIsNone(signal_post({"railway:signal:main:form": "sign"}))
        self.assertTrue(signal_post({"railway:signal:shunting:form": "light"})["low"])
        metres = projection([*at(0, 0), *at(400, 400)])[0]
        tree = lambda z: dict(geometry=dict(type="Point", coordinates=at(200, z)))  # noqa: E731
        kept = clear_of_tracks(
            [tree(200 + TREE_CLEAR_M - 0.5), tree(200 + TREE_CLEAR_M + 0.5)],
            dict(features=[track("1-a", (100, 200), (300, 200))]),
            metres,
        )
        self.assertEqual(len(kept), 1)
        self.assertIsNone(bed_cover(dict(features=[]), metres))
        pair = [track("1-a", (100, 200), (300, 200)), track("2-a", (100, 212), (300, 212))]
        self.assertEqual(bed_cover(dict(features=pair), metres).geom_type, "Polygon")  # one bed, no grass between

    def test_only_an_area_that_asks_gets_tracks(self):
        points = {"1": tuple(at(10, 10)), "2": tuple(at(390, 10)), "3": tuple(at(200, 10))}
        way = lambda k, tag: ET.fromstring(  # noqa: E731
            f'<way id="{k}"><nd ref="1"/><nd ref="2"/><tag k="railway" v="{tag}"/></way>'
        )
        ways = {"4": way("4", "rail"), "5": way("5", "disused")}
        nodes = {k: (ET.Element("node", id=k), {}) for k in points}
        nodes["2"] = (nodes["2"][0], {"railway": "buffer_stop"})
        for config, count in (({}, 0), ({"rail_track": {"sleepers": "concrete"}}, 4)):
            context = SimpleNamespace(bbox=[*at(0, 0), *at(400, 400)], config=config)
            with patch("harness.geography_osm.area_document", return_value=(points, ways, {}, nodes)):
                found = [f for f in build_vectors(context)[0]["features"] if f["properties"]["kind"] == "rail"]
            self.assertEqual(len(found), count)
        self.assertEqual(found[-1]["properties"]["track"], {"sleepers": "concrete", "stops": [False, True]})


if __name__ == "__main__":
    unittest.main()
