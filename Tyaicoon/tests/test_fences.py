# SPDX-License-Identifier: GPL-3.0-or-later
import unittest

from harness.architecture import Model
from harness.fences import bays, draw


def build(*fences, ground=lambda x, z: 0.0):
    model = Model()
    draw(model, fences, lambda line: [tuple(p) for p in line], ground)
    return [v for p in model.parts for v in p["vertices"]], model


class FenceTest(unittest.TestCase):
    def test_bays_fill_the_line(self):
        self.assertAlmostEqual(sum(b[2] for b in bays([(0, 0), (10, 0), (10, 5)])), 15)

    def test_the_fence_follows_the_ground(self):
        points, _ = build(dict(line=[(0, 0), (20, 0)], kind="pickets", height_m=1.2), ground=lambda x, z: x / 10)
        self.assertLess(max(y for x, y, _ in points if x < 1), 1.45)
        self.assertGreater(max(y for x, y, _ in points if x > 19), 2.9)

    def test_boards_are_lighter_than_pickets_and_the_seed_repeats(self):
        line = [(0, 0), (24, 0)]
        boards, pickets = (build(dict(line=line, kind=k))[0] for k in ("boards", "pickets"))
        self.assertLess(len(boards), len(pickets))
        self.assertEqual(pickets, build(dict(line=line, kind="pickets"))[0])

    def test_beds_lie_side_by_side_and_look_up(self):
        points, model = build(dict(line=[(0, 0), (12, 0)], kind="beds", width_m=6, color="#6b5544"))
        self.assertLess(max(abs(z) for _, _, z in points), 3.2)
        for part in model.parts:
            for i, j, k in part["faces"]:
                (ax, _, az), (bx, _, bz), (cx, _, cz) = (part["vertices"][n] for n in (i, j, k))
                self.assertGreater((bz - az) * (cx - ax) - (bx - ax) * (cz - az), 0)

    def test_poles_and_gates_stand_and_unknown_kinds_fail(self):
        poles, _ = build(dict(line=[(0, 0), (30, 0)], kind="poles", height_m=7))
        self.assertAlmostEqual(max(p[1] for p in poles), 7)
        self.assertTrue(build(dict(line=[(0, 0), (3, 0)], kind="gate"))[1].parts)
        with self.assertRaises(ValueError):
            build(dict(line=[(0, 0), (3, 0)], kind="hedge"))


if __name__ == "__main__":
    unittest.main()
