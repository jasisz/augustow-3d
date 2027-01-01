# SPDX-License-Identifier: GPL-3.0-or-later
import math
import unittest

from harness.bridge_banks import fill
from harness.terrain_crossings import Lattice

LON0, LAT0 = 5.0, 53.0
MX = 111320 * math.cos(math.radians(LAT0 + 0.0009))


def at(x, z):
    return [LON0 + x / MX, LAT0 + z / 111132]


def feature(fid, kind, geometry, points, **props):
    points = [at(*p) for p in points]
    return dict(
        id=fid,
        geometry=dict(type=geometry, coordinates=[points] if geometry == "Polygon" else points),
        properties=dict(kind=kind, **props),
    )


class BridgeBanks(unittest.TestCase):
    def setUp(self):
        # Flat ground at 50 m with a river at x = 90..110 whose banks begin 8 m beyond the ends of the mapped bridge.
        height = lambda x: 50.0 - 5 * max(0, min(1, (22 - abs(x - 100)) / 10))  # noqa: E731
        rows = [height(5 * i) for _ in range(41) for i in range(41)]
        self.terrain = dict(bbox=[*at(0, 0), *at(200, 200)], columns=41, rows=41, elevations=rows)
        self.features = [
            feature("w", "water", "Polygon", [(90, 0), (110, 0), (110, 200), (90, 200), (90, 0)]),
            feature("b", "bridge", "LineString", [(86, 100), (114, 100)], highway="primary", width=7),
            feature("r1", "road", "LineString", [(0, 100), (86, 100)], highway="primary", width=7),
            feature("r2", "road", "LineString", [(114, 100), (200, 100)], highway="primary", width=7),
        ]

    def test_the_road_keeps_its_ground_up_to_the_bridge(self):
        before, (terrain, report) = Lattice(self.terrain), fill(self.terrain, self.features)
        after = Lattice(terrain)
        self.assertLess(before.at(*before.xy(*at(85, 100))), 48)
        for x in (70, 80, 85, 115, 120, 130):
            self.assertGreater(after.at(*after.xy(*at(x, 100))), 49.6)
        for x, z in ((100, 100), (95, 100), (85, 120), (115, 80)):  # water, under the deck, and the bank beside the road
            self.assertEqual(after.at(*after.xy(*at(x, z))), before.at(*before.xy(*at(x, z))))
        self.assertEqual({r["road"] for r in report["approaches"]}, {"r1", "r2"})

    def test_a_channel_runs_through_under_the_bridge(self):
        rows = [47.0 if 80 <= 5 * i <= 120 and abs(100 - 5 * j) > 5 else 50.0 for j in range(41) for i in range(41)]
        terrain = dict(self.terrain, elevations=rows)  # a road bank 10 m wide, measured as if there were no bridge in it
        ditch = feature("w", "water", "LineString", [(100, 0), (100, 200)], width_m=4)
        out, report = fill(terrain, [ditch, *self.features[1:]])
        after = Lattice(out)
        self.assertEqual([c["hump_m"] for c in report["openings"]], [3.0])
        self.assertAlmostEqual(after.at(*after.xy(*at(100, 100))), 47)
        for x in (85, 115, 60, 140):  # the road up to the bridge
            self.assertAlmostEqual(after.at(*after.xy(*at(x, 100))), 50)

    def test_sound_banks_and_dry_bridges_stay(self):
        flat = dict(self.terrain, elevations=[50.0] * 1681)
        self.assertEqual(fill(flat, self.features)[1]["approaches"], [])
        dry = [f for f in self.features if f["id"] != "w"]
        self.assertEqual(fill(self.terrain, dry)[0]["elevations"], self.terrain["elevations"])


if __name__ == "__main__":
    unittest.main()
