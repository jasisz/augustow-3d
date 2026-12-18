# SPDX-License-Identifier: GPL-3.0-or-later
import unittest

from harness.vegetation import review_trees

BOX = [0.0, 50.0, 0.01, 50.01]
EMPTY = dict(type="FeatureCollection", features=[])


def wood(leaf):
    ring = [[0.005, 50.0], [0.01, 50.0], [0.01, 50.01], [0.005, 50.01], [0.005, 50.0]]
    return dict(features=[dict(id="w", properties=dict(cover="woodland", leafType=leaf),
                               geometry=dict(type="Polygon", coordinates=[ring]))])


def mapped(lon, lat):
    return dict(id="osm", geometry=dict(type="Point", coordinates=[lon, lat]), properties=dict(kind="tree"))


class SurveyedTreesTest(unittest.TestCase):
    def review(self, rows, **document):
        survey = dict(source_url="https://example.org", method="canopy tops",
                      columns=["lon", "lat", "height_m", "crown_diameter_m"], trees=rows) | document
        return review_trees(dict(bbox=BOX), [mapped(0.002, 50.005)], EMPTY, EMPTY, wood("needleleaved"), survey)

    def test_measured_height_estimated_crown_and_mapped_tree_wins(self):
        trees, report = self.review([[0.002, 50.00501, 9, 4], [0.003, 50.005, 12.5, 5], [0.007, 50.005, 20, 6],
                                     [0.02, 50.005, 8, 3]])
        self.assertEqual(report["surveyed"], 2)
        self.assertEqual([t["id"] for t in trees][0], "osm")
        tree, forest = trees[1:]
        self.assertEqual((tree["properties"]["height_m"], tree["properties"]["crown_diameter_m"]), (12.5, 5))
        self.assertEqual(tree["properties"]["evidence"]["height"], "Observed")
        self.assertEqual(tree["properties"]["evidence"]["crown"], "Estimated")
        self.assertEqual(forest["properties"]["form"], "conifer")

    def test_rejects_missing_source_and_bad_heights(self):
        with self.assertRaises(ValueError):
            self.review([], source_url="")
        with self.assertRaises(ValueError):
            self.review([[0.003, 50.005, float("nan"), 5]])


if __name__ == "__main__":
    unittest.main()
