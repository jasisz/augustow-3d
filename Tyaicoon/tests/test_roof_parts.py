# SPDX-License-Identifier: GPL-3.0-or-later
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from shapely.geometry import Polygon

from harness import roof_parts

HOUSE = Polygon([(0, 0), (12, 0), (12, 8), (0, 8)])
SOURCES = {"survey": dict(name="Survey", url="https://example.org/survey", method="fitted to a survey"),
           "older": dict(name="Older", url="https://example.org/older", method="fitted to an older survey")}


class Rows(unittest.TestCase):
    def test_rows_that_do_not_hold_are_refused(self):
        good = ["gabled", 0, 0, 12, 8, 0, 3, 7]
        self.assertEqual(roof_parts.check([good]), [good])
        for rows in ([], [good] * 9, [["tent", *good[1:]]], [good[:7]], [["gabled", 0, 0, 12, 8, 0, 7, 3]], [["hipped", *good[1:]]],
                     [[*good, 1.2]], [["gabled", 0, 0, 12, 8, 0, 3, float("nan")]], [["around", *good[1:], 0, 3, 4], good]):
            with self.assertRaises(ValueError):
                roof_parts.check(rows)


class Surface(unittest.TestCase):
    def test_heights_and_walls_of_a_gable_across(self):
        roof = roof_parts.Roof([["gabled", 0, 0, 8, 12, 90, 3, 6]], HOUSE)
        self.assertAlmostEqual(roof.height(6, 1), 6)
        self.assertAlmostEqual(roof.height(3, 7), 4.5)
        run, = roof.runs((0, 0), (12, 0))
        self.assertAlmostEqual(run.low, 3)
        self.assertEqual(len(run.tops), 2)
        self.assertAlmostEqual(run.tops[0][3], 6)

    def test_a_low_part_has_a_wall_of_its_own(self):
        roof = roof_parts.Roof([["gabled", -2, 0, 8, 8, 0, 5, 8], ["shed", 4, 0, 8, 4, 90, 2.4, 3.2]], HOUSE)
        self.assertEqual([round(r.low, 3) for r in roof.runs((0, 0), (12, 0))], [5, 2.4])

    def test_the_other_eave_and_the_moved_ridge(self):
        roof = roof_parts.Roof([["gabled", 0, 0, 12, 8, 0, 3, 7, 0.5, 5]], HOUSE)
        self.assertAlmostEqual(roof.height(6, 0), 3)
        self.assertAlmostEqual(roof.height(6, 6), 7)
        self.assertAlmostEqual(roof.height(6, 8), 5)


class Files(unittest.TestCase):
    def test_measured_roofs_and_estimated_kinds(self):
        with tempfile.TemporaryDirectory() as folder:
            parts = [["shed", 0, 0, 12, 8, 0, 2.5, 3.5]]
            Path(folder, "roofs.json").write_text(json.dumps(dict(sources=SOURCES, buildings={
                "a": dict(height_m=3.5, shape="shed", error_m=0.04, near=0.99, parts=parts),
                "b": dict(height_m=4, shape="flat", error_m=0.1, near=0.9, **{"from": "older"}), "elsewhere": {}})))
            Path(folder, "kinds.json").write_text(json.dumps(dict(method="by size", buildings=dict(a="outbuilding", c="dwelling"))))
            context = SimpleNamespace(config=dict(building_roofs_file="roofs.json", building_kinds_file="kinds.json"), reference=lambda name: Path(folder, name))
            features = [dict(id=k, properties=dict(height_m=6, finish=dict(family="timber", wall_color="#aabbcc"))) for k in "abc"]
            self.assertEqual(roof_parts.apply(context, features), dict(measured_roofs=2, estimated_kinds=2))
            a, b, c = (f["properties"] for f in features)
            self.assertEqual((a["height_m"], a["roof_shape"], a["roof_status"], a["roof_parts"]), (3.5, "shed", "Derived", parts))
            self.assertIn("0.04 m, 99% within", a["roof_method"])
            self.assertEqual((a["finish"]["family"], a["finish"]["wall_color"], a["use_estimate"]["status"]), ("service", "#aabbcc", "Estimated"))
            self.assertEqual((b["roof_source"], "roof_parts" in b), ("https://example.org/older", False))
            self.assertEqual((c["height_m"], c["use_estimate"]["use"], c["finish"]["family"]), (6, "residential", "timber"))

    def test_an_area_without_the_files_is_untouched(self):
        features = [dict(id="a", properties=dict(height_m=6))]
        self.assertEqual(roof_parts.apply(SimpleNamespace(config={}), features), {})
        self.assertEqual(features, [dict(id="a", properties=dict(height_m=6))])


if __name__ == "__main__":
    unittest.main()
