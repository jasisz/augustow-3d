# SPDX-License-Identifier: GPL-3.0-or-later
import unittest

from harness.landmark_generic import estate_block
from harness.architecture import Model


def build(**params):
    frame = dict(id="test", ring=[[0, 0], [30, 0], [30, 12], [0, 12], [0, 0]], anchors={"front": [15, -10]}, params=dict(dict(
        front_at="front", base_m=4, colors=dict(wall="#cccccc", roof="#777777", glass="#334455", accent="#ff8800"),
        bodies=[dict(rect_m=[0, 15, 3, 12], height_m=14), dict(rect_m=[15, 30, 5, 12], height_m=17, mansard_m=3)]), **params))
    model = Model()
    estate_block(model, frame)
    return model


def glass_depths(model):
    return {round(v[2], 1) for p in model.parts if p.get("illumination") for v in p["vertices"]}


class EstateBlockTest(unittest.TestCase):
    def test_stacks_land_on_the_wall_of_their_level(self):
        model = build(stacks=[dict(side="front", at_m=20, levels=[0], sill_m=1), dict(side="front", at_m=20, levels=[1])])
        depths = sorted(glass_depths(model))
        self.assertEqual(len(depths), 2)
        self.assertAlmostEqual(depths[1] - depths[0], 5, delta=0.2)

    def test_panes_light_up_as_wholes(self):
        model = build(stacks=[dict(side="back", at_m=8)])
        pane = next(p for p in model.parts if p.get("illumination"))
        self.assertEqual(len({tuple(s) for s in pane["samples"]}), 4)

    def test_bars_and_panels_are_drawn_only_when_asked_for(self):
        window, door = dict(side="front", at_m=8, sill_m=1, width_m=0.9), dict(side="front", at_m=8, kind="door", color="#553322")
        faces = lambda **spec: sum(len(p["faces"]) for p in build(stacks=[spec]).parts)  # noqa: E731
        self.assertEqual(faces(**window), faces(**window, bars=False))
        self.assertGreater(faces(**window, bars=True), faces(**window))
        self.assertEqual(faces(**door), faces(**door, panels=False))
        paints = {p["color"] for p in build(stacks=[dict(door, panels=True)]).parts}
        self.assertLessEqual({"#553322", "#683e29", "#352015"}, paints)                         # the leaf, its lighter fields and the dark seam between two of them

    def test_a_barrel_roof_keeps_its_crown_and_eaves(self):
        model = build(roofs=[dict(rect_m=[0, 15, 3, 12], kind="barrel", eave_m=14, ridge_m=17, overhang_m=0, color="#abcdef")])
        heights = [v[1] for p in model.parts if p.get("color") == "#abcdef" for v in p["vertices"]]
        self.assertAlmostEqual(max(heights), 17, places=3)
        self.assertAlmostEqual(min(heights), 14, places=3)

    def test_a_body_under_a_pitched_roof_can_go_without_its_coping(self):
        sheets = lambda **more: sum(len(p["faces"]) for p in build(  # noqa: E731
            colors=dict(wall="#cccccc", roof="#777777", glass="#334455", accent="#ff8800", sheet="#fedcba"), bodies=[dict(rect_m=[0, 15, 3, 12], height_m=14, **more)]).parts if p.get("color") == "#fedcba")
        self.assertGreater(sheets(), sheets(coping=False))
        self.assertEqual(sheets(), sheets(coping=True))

    def test_a_chimney_tapers_to_its_head(self):
        model = build(caps=[dict(kind="chimney", t_m=5, d_m=6, base_m=0, width_m=4, top_m=2, height_m=40, rings_m=[10, 20], gallery_m=18,
                                 color="#aa5533")])
        shafts = [p for p in model.parts if p.get("color") == "#aa5533"]
        self.assertEqual(len(shafts), 3)

    def test_a_measured_outline_replaces_the_mapped_one(self):
        model = build(outline_m=[[0, 34, 3, 12]], stacks=[dict(side="front", at_m=32, sill_m=1)])
        self.assertEqual(len(glass_depths(model)) > 0, True)

    def test_a_verge_can_reach_out_at_one_end(self):
        reach = lambda **more: [v[0] for p in build(roofs=[dict(  # noqa: E731
            rect_m=[0, 15, 3, 12], kind="gable", eave_m=14, ridge_m=17, color="#abcdef", **more)]).parts
            if p.get("color") == "#abcdef" for v in p["vertices"]]
        plain, deep = reach(), reach(verge_m=[1.25, 0.25])
        self.assertAlmostEqual((max(deep) - min(deep)) - (max(plain) - min(plain)), 1, places=3)

    def test_an_octagonal_body_takes_windows_on_its_slanting_walls(self):
        body = dict(rect_m=[0, 9, 3, 12], height_m=14, octagon=True, bands=[[5, 5.3, "#fedcba", 0.1]])
        model = build(bodies=[body], stacks=[dict(kind="facet", body=0, face=1, width_m=1, sill_m=2, height_m=1.5)])
        self.assertTrue(any(p.get("color") == "#fedcba" for p in model.parts))

    def test_a_stack_beside_the_building_is_an_error(self):
        with self.assertRaises(ValueError):
            build(stacks=[dict(side="front", at_m=40)])

    def test_lettering_reads_left_to_right_for_the_viewer(self):
        text = lambda side: [v[0] for p in build(  # noqa: E731
            lettering=[dict(side=side, at_m=8, base_m=6, height_m=1, text="L ", color="#010101")]).parts
            if p.get("color") == "#010101" for v in p["vertices"]]
        self.assertAlmostEqual(max(text("front")) - min(text("front")), max(text("back")) - min(text("back")), delta=0.01)
        with self.assertRaises(ValueError):
            build(lettering=[dict(side="front", at_m=8, base_m=6, height_m=1, text="%")])

    def test_every_kind_builds(self):
        kinds = [dict(side="front", at_m=8, kind=k, levels=[1, 2]) for k in ("balcony", "stair")]
        model = build(stacks=[*kinds, dict(side="back", at_m=20, kind="dormer", sill_m=14.2), dict(side="front", at_m=4, kind="gate")],
                      canopy=[["front", 0, 30]], paint=[dict(side="left", from_m=5, to_m=8, low_m=5, high_m=9, color="#ff8800")])
        self.assertGreater(len(model.parts), 5)

    def test_pitched_roof_and_gable_window(self):
        model = build(roofs=[dict(rect_m=[0, 15, 3, 12], kind="gable", ridge="perpendicular", eave_m=14, ridge_m=18, gable="#aa5544",
                                  pattern="brick")], skylights=[dict(roof=0, at_m=6, side=1)], blocks=[dict(rect_m=[1, 2, 1, 3], from_m=4, to_m=5)],
                      stacks=[dict(side="front", at_m=7.5, sill_m=14.5, height_m=1, levels=[0], wall_m=10)])
        self.assertAlmostEqual(max(v[1] for p in model.parts for v in p.get("vertices", [])), 18, delta=0.2)
        self.assertIn("brick", {p.get("pattern") for p in model.parts if p.get("color") == "#aa5544"})

    def _block(self, **block):
        plain, model = build(), build(blocks=[dict(dict(color="#123456", top="#654321"), **block)])
        return [p for p in model.parts if p.get("color") in ("#123456", "#654321")], plain

    def test_a_loft_keeps_both_its_ends(self):
        parts, _ = self._block(shape="loft", axis="t", rect_m=[2, 4, -1, 0], from_m=6, to_m=8, ends_m=[[-1, 0, 6, 7], [-.5, 0, 6, 8]])
        heights = sorted({round(v[1], 2) for p in parts for v in p["vertices"]})
        self.assertEqual(len(heights), 3)
        self.assertAlmostEqual(heights[1] - heights[0], 1, delta=.01)
        self.assertAlmostEqual(heights[2] - heights[0], 2, delta=.01)

    def test_a_loft_needs_two_ends(self):
        with self.assertRaises(ValueError):
            self._block(shape="loft", axis="t", rect_m=[2, 4, -1, 0], from_m=6, to_m=8, ends_m=[[-1, 0, 6, 7]])

    def test_a_tent_rises_to_its_point(self):
        parts, _ = self._block(shape="tent", rect_m=[2, 4, -2, 0], plan_m=[[2, 0], [2, -2], [4, -2], [4, 0]], ridge_m=[[3, -1]], from_m=6, to_m=9)
        heights = [v[1] for p in parts for v in p["vertices"]]
        self.assertAlmostEqual(max(heights) - min(heights), 3, delta=.01)

    def test_a_panel_is_closed_and_stands_before_its_wall(self):
        parts, _ = self._block(shape="panel", rect_m=[2, 4, -1, 0], from_m=6, to_m=8, line_m=[[2, 0], [4, 0]], reach_m=[0, .5],
                               outline_m=[[0, 6], [2, 6], [1.5, 7], [1, 8], [.5, 7]])
        points = [v for p in parts for v in p["vertices"]]
        for axis, size in ((1, 2), (2, .5)):
            self.assertAlmostEqual(max(v[axis] for v in points) - min(v[axis] for v in points), size, delta=.01)
        volume = 0
        for part in parts:
            for face in part["faces"]:
                a, b, c = (part["vertices"][k] for k in face)
                volume += sum(a[i] * (b[(i + 1) % 3] * c[(i + 2) % 3] - b[(i + 2) % 3] * c[(i + 1) % 3]) for i in range(3)) / 6
        self.assertAlmostEqual(volume, (1.5 + .5) * .5, delta=.01)

if __name__ == "__main__":
    unittest.main()
