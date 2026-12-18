# SPDX-License-Identifier: GPL-3.0-or-later
import unittest
from unittest import mock

import shapely
from shapely.errors import GEOSException

from harness import model_surfaces as landmark_next
from harness.architecture import Model


class SurfacePatternTest(unittest.TestCase):
    def test_only_faces_with_matching_colour_and_pattern_merge(self):
        model = Model()
        surfaces = landmark_next._Surfaces()
        for i, pattern in enumerate(("brick", None, "timber", "brick")):
            surfaces.face("#123456", [(i, 0, 0), (i, 2, 0), (i, 0, 1)], pattern=pattern)
        surfaces.finish(model)
        self.assertEqual(
            [(p.get("pattern"), len(p["faces"])) for p in model.parts],
            [("brick", 2), (None, 1), ("timber", 1)],
        )
        self.assertNotIn("pattern", model.parts[1])
        self.assertEqual(model.parts[0]["faces"], [[0, 1, 2], [3, 4, 5]])

    def test_model_rejects_an_unknown_pattern(self):
        with self.assertRaisesRegex(ValueError, "pattern"):
            Model().box((0, 0, 0), (1, 1, 1), "#123456", pattern="unknown")


class RoofFallbackTest(unittest.TestCase):
    ring = [(0, 0), (10, 0), (10, 6), (5, 6.0000001), (0, 6)]

    def test_roof_triangulates_normally(self):
        surfaces = landmark_next._Surfaces()
        surfaces.roof(self.ring, 4.0, "#123456")
        model = Model()
        surfaces.finish(model)
        self.assertTrue(model.parts[0]["faces"])
        self.assertTrue(all(abs(v[1] - 4.0) < 1e-9 for v in model.parts[0]["vertices"]))

    def test_roof_retries_on_a_snapped_outline_when_geos_fails(self):
        real = shapely.constrained_delaunay_triangles
        calls = []

        def flaky(polygon):
            calls.append(polygon)
            if len(calls) == 1:
                raise GEOSException("IllegalStateException: Unable to find a convex corner")
            return real(polygon)

        surfaces = landmark_next._Surfaces()
        with mock.patch.object(landmark_next, "constrained_delaunay_triangles", side_effect=flaky):
            surfaces.roof(self.ring, 4.0, "#123456")
        self.assertEqual(len(calls), 2)
        model = Model()
        surfaces.finish(model)
        self.assertTrue(model.parts[0]["faces"])


if __name__ == "__main__":
    unittest.main()
