# SPDX-License-Identifier: GPL-3.0-or-later
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from shapely.geometry import box, mapping

from harness.architecture import Model, compile_architecture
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

    def test_paving_looks_up_follows_the_ground_and_closes_a_ring(self):
        ring = [(10, 0), (0, 10), (-10, 0), (0, -10), (10, 0)]
        for line in ([(0, 0), (12, 0), (12, 9)], ring):
            points, model = build(dict(line=line, kind="paving", width_m=2, height_m=0.05), ground=lambda x, z: x / 10)
            for part in model.parts:
                v = part["vertices"]
                tops = [f for f in part["faces"] if all(abs(v[n][1] - v[n][0] / 10 - 0.05) < 1e-6 for n in f)]
                self.assertTrue(tops)
                for i, j, k in tops:
                    (ax, _, az), (bx, _, bz), (cx, _, cz) = v[i], v[j], v[k]
                    self.assertGreater((bz - az) * (cx - ax) - (bx - ax) * (cz - az), 0)
        self.assertAlmostEqual(max(x for x, _, _ in points), 10 + 2 ** 0.5, places=3)   # the mitre at the closing corner

    def test_walls_carry_a_coping_and_openwork_shows_its_gaps(self):
        line = [(0, 0), (9, 0)]
        plain, folded, opened = (build(dict(line=line, height_m=1.5, **k))[1] for k in (
            dict(kind="wall"), dict(kind="wall", folds_m=0.75, pattern="brick"), dict(kind="openwork")))
        reach = lambda m: max(abs(v[2]) for p in m.parts if p["color"] == "#8a8172" for v in p["vertices"])  # noqa: E731
        self.assertAlmostEqual(max(v[1] for p in plain.parts for v in p["vertices"]), 1.59)
        self.assertAlmostEqual(reach(plain), 0.125)
        self.assertAlmostEqual(reach(folded), 0.185)
        self.assertTrue(any(p.get("pattern") == "brick" for p in folded.parts))
        self.assertGreater(len({p["color"] for p in opened.parts}), len({p["color"] for p in plain.parts}))

    def test_a_model_the_viewer_drapes_gets_no_ground_of_its_own(self):
        """On a mapped area every point is laid on the ground by the viewer, so the heights must not be counted twice."""
        plot = dict(id="plot", properties=dict(kind="memorial"), geometry=mapping(box(-0.0004, -0.0004, 0.0004, 0.0004)))
        slope = dict(bbox=[-0.001, -0.001, 0.001, 0.001], columns=2, rows=2, elevations=[0, 20, 0, 20])
        spec = dict(target="plot", recipe="stacked_shapes", evidence="Synthetic", sources=[],
                    params=dict(parts=[dict(shape="box", size_m=[1, 1], from_m=0, to_m=1, color="#ffffff")]),
                    fences=[dict(line=[[-0.0003, 0], [0.0003, 0]], kind="paving", color="#010101")])
        spread = {}
        for name, more in (("draped", {}), ("anchored", dict(ground_anchor=dict(location=[0, 0], offset_m=0)))):
            with tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / "catalogue.json").write_text(json.dumps([dict(spec, **more)]))
                ctx = SimpleNamespace(config=dict(architecture_file="catalogue.json"), reference=Path(tmp).joinpath, bbox=slope["bbox"])
                model = compile_architecture(ctx, dict(features=[]), dict(features=[plot]), slope)[0]
            heights = [v[1] for p in model["parts"] if p["color"] == "#010101" for v in p["vertices"]]
            spread[name] = max(heights) - min(heights)
        self.assertAlmostEqual(spread["draped"], 0.3)
        self.assertGreater(spread["anchored"], 6)


if __name__ == "__main__":
    unittest.main()
