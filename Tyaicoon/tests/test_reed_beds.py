# SPDX-License-Identifier: GPL-3.0-or-later
"""Surveyed reed beds end the open water, stand just above it and carry their own land cover."""

import copy
import unittest

from shapely.geometry import box, mapping, shape

from harness.buildings import projection
from harness.reed_beds import ABOVE_WATER_M, plant

BBOX = [-0.002, 39.998, 0.002, 40.002]
LEVEL = dict(origin=[0, 40], elevation=10.0, east=0.0, north=0.0)


def water(feature_id, geometry, **properties):
    return dict(type="Feature", id=feature_id, geometry=mapping(geometry),
                properties=dict(dict(kind="water", role="surface", type="lake", level=LEVEL), **properties))


def survey(*shapes, cover="reed"):
    areas = [[cover, [v for point in s.exterior.coords for v in point]] for s in shapes]
    return dict(source_url="https://example.org/photo", method="Aerial photo", areas=areas)


def ground(height=9.5, n=41):
    return dict(bbox=BBOX, columns=n, rows=n, elevations=[height] * (n * n))


def metres2(feature):
    from shapely import transform
    return transform(shape(feature["geometry"]), projection(BBOX)[0], interleaved=False).area


class ReedBedTests(unittest.TestCase):
    def setUp(self):
        self.lake = water("lake", box(-0.001, 39.999, 0.001, 40.001))

    def plant(self, *beds, lake=None, terrain=None):
        lake = lake or self.lake
        features, layer = [copy.deepcopy(lake)], dict(features=[copy.deepcopy(lake)])
        return (features, layer, *plant(survey(*beds), BBOX, features, layer, terrain or ground()))

    def test_bed_ends_the_open_water_in_both_lists(self):
        bed = box(-0.001, 39.999, -0.0008, 40.001)
        features, layer, _, cover, report = self.plant(bed)
        self.assertEqual([f["id"] for f in features], ["lake"])
        self.assertEqual(features[0]["geometry"], layer["features"][0]["geometry"])
        self.assertAlmostEqual(metres2(features[0]) / metres2(self.lake), 0.9, places=3)
        self.assertEqual([f["properties"]["cover"] for f in cover], ["reed"])
        self.assertAlmostEqual(report["takenFromWaterM2"], metres2(self.lake) * 0.1, delta=2)

    def test_bed_across_the_lake_leaves_two_open_parts(self):
        features, layer, *_ = self.plant(box(-0.0001, 39.9989, 0.0001, 40.0011))
        self.assertEqual([f["id"] for f in features], ["lake", "lake-open-1"])
        self.assertEqual([f["id"] for f in layer["features"]], ["lake", "lake-open-1"])

    def test_bed_ends_at_the_border_of_the_area(self):
        lake = water("lake", box(-0.003, 39.999, 0.001, 40.001))
        features, _, _, cover, _ = self.plant(box(-0.003, 39.999, -0.001, 40.001), lake=lake)
        self.assertAlmostEqual(shape(cover[0]["geometry"]).bounds[0], BBOX[0], places=7)
        self.assertEqual(len(features), 2)  # the water beyond the border goes on

    def test_small_pool_joins_the_bed(self):
        # A strip of 1.7 by 11 m stays between the bed and the western bank.
        lake = water("lake", box(-0.0001, 40, 0.0001, 40.0001))
        bed = box(-0.00008, 39.9999, 0, 40.0002)
        features, _, _, cover, _ = self.plant(bed, lake=lake)
        self.assertEqual(len(features), 1)
        self.assertAlmostEqual(metres2(cover[0]), metres2(dict(geometry=mapping(bed))) + 1.7 * 11.1, delta=0.3)

    def test_overgrown_pond_stays_water(self):
        features, _, _, cover, _ = self.plant(box(-0.0011, 39.9989, 0.0011, 40.0011))
        self.assertEqual(features[0]["geometry"], self.lake["geometry"])
        self.assertEqual(len(cover), 1)

    def test_floor_rises_to_the_water_near_the_bed_only(self):
        terrain = ground()
        *_, raised, _, report = self.plant(box(-0.001, 39.999, -0.0008, 40.001), terrain=terrain)
        self.assertEqual(max(raised["elevations"]), round(10 + ABOVE_WATER_M, 2))
        self.assertEqual(raised["elevations"].count(9.5), 41 * 41 - report["raisedSamples"])
        self.assertEqual(raised["elevations"][20 * 41 + 20], 9.5)
        self.assertEqual(terrain["elevations"][0], 9.5)

    def test_high_bank_is_not_lowered(self):
        *_, raised, _, report = self.plant(box(-0.001, 39.999, -0.0008, 40.001), terrain=ground(12.0))
        self.assertEqual(set(raised["elevations"]), {12.0})
        self.assertEqual(report["raisedSamples"], 0)

    def test_hidden_water_and_distant_beds_change_nothing(self):
        bed = box(-0.001, 39.999, -0.0008, 40.001)
        hidden = water("pipe", box(-0.001, 39.999, 0.001, 40.001), underground=True)
        self.assertEqual(self.plant(bed, lake=hidden)[0][0]["geometry"], hidden["geometry"])
        features, _, terrain, cover, report = self.plant(box(1, 41, 1.001, 41.001))
        self.assertEqual((features[0]["geometry"], cover, report), (self.lake["geometry"], [], dict(beds=0)))

    def test_other_covers_are_refused(self):
        with self.assertRaises(ValueError):
            plant(survey(box(0, 40, 0.0001, 40.0001), cover="meadow"), BBOX, [], dict(features=[]), ground())


if __name__ == "__main__":
    unittest.main()
