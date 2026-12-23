# SPDX-License-Identifier: GPL-3.0-or-later
import unittest

from harness.festive_lights import PAVED_M, compile_festive, hang

BBOX = [-0.01, -0.01, 0.01, 0.01]
FLAT = dict(bbox=BBOX, rows=2, columns=2, elevations=[100.0] * 4)
STAR = dict(bulbs=[dict(color="#ffffff", size_m=0.2, at=[[0, 0, 3]])])


def document(**changes):
    base = {"version": 1, "from": "12-05", "to": "01-06", "models": dict(star=STAR), "sites": [dict(model="star", at=[0, 0], turn_deg=30, standing_m=2)]}
    return {**base, **changes}


class FestiveLightsTests(unittest.TestCase):
    def test_a_site_stands_on_the_paving(self):
        out = compile_festive(document(), BBOX, FLAT)
        name, x, y, z, turn = out["sites"][0]
        self.assertEqual((name, x, z, turn), ("star", 0, 0, 30))
        self.assertAlmostEqual(y, PAVED_M + 2, places=2)
        self.assertEqual((out["from"], out["to"]), ("12-05", "01-06"))

    def test_a_string_hangs_between_its_posts(self):
        line = hang((0, 0, 5), (10, 0, 5), 0.5, 1)
        self.assertEqual((line[0], line[-1]), ([0, 0, 5], [10, 0, 5]))
        self.assertAlmostEqual(min(p[2] for p in line), 4.5)
        string = dict(path=[[0, 0], [0.0001, 0]], height_m=5, sag_m=0.5, every_m=1, color="#ffffff", size_m=0.4)
        out = compile_festive(document(strings=[string]), BBOX, FLAT)
        self.assertEqual(out["sites"][-1][0], "string-0")
        self.assertEqual(len(out["models"]["string-0"]["bulbs"][0]["at"]), 3 * 10)

    def test_a_decoration_on_a_post_goes_to_the_drawn_lamp(self):
        site = dict(model="star", at=[0.00001, 0], on_post=True)
        out = compile_festive(document(sites=[site]), BBOX, FLAT, [(0.00003, 0), (0.0005, 0)])
        self.assertAlmostEqual(out["sites"][0][1], 0.00003 * 111320, places=1)
        with self.assertRaisesRegex(ValueError, "No lamp post"):
            compile_festive(document(sites=[site]), BBOX, FLAT, [(0.0005, 0)])

    def test_mistakes_are_refused(self):
        for wrong in (
            document(version=2),
            document(to="13-01"),
            document(sites=[dict(model="moon", at=[0, 0])]),
            document(sites=[dict(model="star", at=[1, 0])]),
            document(models=dict(star=dict(sparks=[]))),
            document(models=dict(star=dict(bulbs=[dict(color="white", size_m=1, at=[])]))),
            document(models=dict(star=dict(solids=[dict(color="#ffffff", vertices=[[0, 0, 0]], faces=[[0, 1, 2]])]))),
        ):
            with self.assertRaises(ValueError):
                compile_festive(wrong, BBOX, FLAT)


if __name__ == "__main__":
    unittest.main()
