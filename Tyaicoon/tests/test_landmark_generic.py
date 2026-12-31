# SPDX-License-Identifier: GPL-3.0-or-later
import unittest

import numpy as np

from harness.architecture import Model
from harness.landmark_generic import domed_drum, model_vertices, part_vertices, tiered_tower, town_house


def frame(params, anchors=None):
    # A 16 m by 40 m nave, long side along local x, with two west-front anchors and a crossing.
    ring = [[-20, -8], [20, -8], [20, 8], [-20, 8], [-20, -8]]
    return dict(ring=ring, id="building-test", height=18, anchors=anchors or {}, params=params)


TOWER = {
    "tiers": [
        {
            "plan": "square",
            "width_m": 6.0,
            "height_m": 14.0,
            "color": "#e7d3c4",
            "cornice": {"height_m": 0.5, "overhang_m": 0.3, "color": "#f4ece2"},
        },
        {
            "plan": "square",
            "width_m": 5.2,
            "height_m": 6.0,
            "color": "#e7d3c4",
            "openings": {"width_m": 1.2, "height_m": 3.0, "color": "#2e2a28"},
        },
        {"plan": "octagon", "width_m": 4.2, "height_m": 5.0, "color": "#e7d3c4"},
    ],
    "cap": {"kind": "baroque", "height_m": 7.0, "color": "#3f5a4c"},
    "finial": {"height_m": 2.0, "color": "#c9a54a", "cross": True},
}
DOME = {
    "at": "crossing",
    "base_m": 16.0,
    "drum": {"plan": "round", "width_m": 10.0, "height_m": 4.0, "color": "#e9e1d0"},
    "dome": {
        "profile": "hemisphere",
        "height_m": 6.0,
        "color": "#5f7d6b",
        "ribs": {"count": 8, "color": "#c9a54a"},
    },
    "lantern": {
        "width_m": 2.4,
        "height_m": 2.0,
        "color": "#e9e1d0",
        "cap": {"kind": "dome", "height_m": 1.2, "color": "#5f7d6b"},
    },
    "crown": {"height_m": 3.0, "width_m": 2.6, "arches": 8, "color": "#c9a54a"},
    "finial": {"height_m": 1.5, "color": "#c9a54a", "cross": True},
}


def build(recipe, params, anchors=None):
    model = Model()
    recipe(model, frame(params, anchors))
    return model.parts


class TownHouseTest(unittest.TestCase):
    def house(self, **params):
        return build(town_house, dict(
            front_at="street", eave_m=6, ground_m=3,
            colors=dict(wall="#ba7351", side="#a46342", ground="#985a43", gable="#ae795e", roof="#553333",
                        glass="#334455", door="#694428", frame="#ffffff", chimney="#773322"),
            storeys=[dict(sill_m=1, height_m=1.8, width_m=1.2)],
            front=dict(bays=8, doors=[dict(t_m=4, height_m=2.2, width_m=1.4)],
                       gables=[dict(t0_m=15, t1_m=21, eave_m=7, peak_m=9, projection_m=0.5)]),
            roof=dict(parts=[dict(kind="gable", ridge_m=10)],
                      dormers=[dict(t_m=8, width_m=2, height_m=2),
                               dict(t_m=12, width_m=2, height_m=2, color="#555555")]),
            annexes=[dict(rect_m=[30, 40, 10, 16], height_m=3, color="#aa7744")],
            blocks=[dict(rect_m=[12, 14, 1, 3], from_m=6, to_m=8),
                    dict(rect_m=[22, 24, 1, 3], from_m=6, to_m=8, color="#666666")],
            chimneys=[dict(t_m=10, d_m=5, top_m=11)], **params,
        ), {"street": [0, 10]})

    def test_a_square_house_builds_on_its_framing_rectangle(self):
        # One corner traced 0.4 m short: by default the walls follow the trace, with square they stand on the rectangle.
        ring = [[-20, -8], [20, -8], [20, 7.6], [-20, 8], [-20, -8]]
        params = dict(front_at="street", eave_m=6, colors=dict(wall="#ba7351", side="#a46342", roof="#553333"),
                      roof=dict(parts=[dict(kind="gable", ridge_m=10)]))
        for square in (False, True):
            model = Model()
            town_house(model, dict(ring=ring, id="building-test", height=10, anchors={"street": [0, -10]}, params=dict(params, square=square)))
            low = [v for p in model.parts if p.get("kind") == "mesh" for v in p["vertices"] if v[1] < 0.5 and abs(v[0] - 20) < 0.05]
            self.assertEqual(any(abs(v[2] - 8) < 0.05 for v in low), square)
            self.assertEqual(any(abs(v[2] - 7.6) < 0.05 for v in low), not square)

    def roofed(self, ring, **params):
        model = Model()
        town_house(model, dict(ring=[*ring, ring[0]], id="building-test", height=10, anchors={"street": [0, -10]},
                               params=dict(front_at="street", eave_m=6, colors=dict(wall="#ba7351", roof="#553333"), lit=False, **params)))
        return model

    def corners(self, model, color):
        return [v for p in model.parts if p.get("kind") == "mesh" and p["color"] == color for v in p["vertices"]]

    def test_a_cornice_goes_under_a_steep_roof(self):
        ring = [[-10, -5], [10, -5], [10, 5], [-10, 5]]
        for under in (0, .2):
            colors = dict(wall="#ba7351", roof="#553333", trim="#ffffff")
            params = dict(front_at="street", eave_m=6, colors=colors, lit=False, cornice=dict(height_m=.25, under_m=under), roof=dict(parts=[dict(kind="gable", ridge_m=11)]))
            model = Model()
            town_house(model, dict(ring=[*ring, ring[0]], id="building-test", height=10, anchors={"street": [0, -10]}, params=params))
            band = [v[1] for v in self.corners(model, "#ffffff")]
            self.assertAlmostEqual(max(band), 6 - under)
            self.assertAlmostEqual(min(band), 5.75 - under)

    def test_a_cross_gable_taller_than_the_ridge_ends_at_the_ridge(self):
        ring = [[-10, -5], [10, -5], [10, 5], [-10, 5]]
        for kind in ("gable", "arched"):
            for peak in (9.0, 11.5):
                with self.subTest(kind=kind, peak=peak):
                    model = self.roofed(ring, front=dict(gables=[dict(t0_m=7, t1_m=13, eave_m=8, peak_m=peak, kind=kind)]),
                                        roof=dict(parts=[dict(kind="gable", ridge_m=10)]))
                    high = [v for v in self.corners(model, "#553333") if 8.2 < v[1] and abs(v[0]) < 2.9]
                    self.assertLessEqual(max(v[2] for v in high), 0.01)       # the ridge lies half-way, at 0
                    closed = [v for v in self.corners(model, "#ba7351") if abs(v[2]) < 0.01 and v[1] > 10.2]
                    self.assertEqual(bool(closed), peak > 10)                 # what stands above it has a back

    def test_a_roof_on_walls_leaves_the_hollow_of_the_outline_open(self):
        hollow = [[-10, -5], [10, -5], [10, 1], [4, 1], [4, 5], [-10, 5]]
        def over(model):
            return [v for v in self.corners(model, "#553333") if v[0] > 4.4 and v[2] > 1.4 and v[1] > 5.5]
        for kind in ("gable", "hip"):
            with self.subTest(kind=kind):
                part = dict(kind=kind, ridge_m=10)
                self.assertTrue(over(self.roofed(hollow, roof=dict(parts=[part]))))
                model = self.roofed(hollow, roof=dict(parts=[dict(part, on_walls=True)]))
                self.assertEqual(over(model), [])
                # The wall in the hollow rises to the slope: at z = 1 it is 4 m inside the back eave.
                wall = [v[1] for v in self.corners(model, "#ba7351") if abs(v[2] - 1) < 0.01 and abs(v[0] - 4) < 0.01]
                self.assertAlmostEqual(max(wall), 9.2, places=2)
                kept = self.roofed(hollow, roof=dict(parts=[dict(part, on_walls=[[0, 6, 6, 10]])]))
                self.assertTrue(over(kept))

    def test_a_side_wall_before_the_outline_stays_under_the_slope(self):
        ring = [[-10, -5], [10, -5], [10, 1], [-10, 1]]                          # the back wall stands 4 m inside the eave of the back slope
        model = Model()
        town_house(model, dict(ring=[*ring, ring[0]], id="building-test", height=10, anchors={"street": [0, -10]},
                               params=dict(front_at="street", eave_m=6, colors=dict(wall="#ba7351", side="#c0c0b0", gable="#d0d0c0", roof="#553333"), lit=False,
                                           roof=dict(parts=[dict(kind="gable", ridge="parallel", ridge_m=10, rect_m=[0, 20, 0, 10], on_walls=True)]))))
        side = [v for v in self.corners(model, "#c0c0b0") if v[2] > 0.99 and v[1] > 8]
        self.assertTrue(side)
        for _, y, z in side:
            self.assertLessEqual(y, 6 + 0.8 * (5 - z) + 1e-6)

    def test_a_hipped_roof_on_walls_deeper_than_wide_stays_under_its_ridge(self):
        ring = [[-5.3, -6.3], [5.3, -6.3], [5.3, 2.1], [2.6, 2.1], [2.6, 6.3], [-5.3, 6.3]]
        for ridge in ("parallel", "perpendicular"):
            with self.subTest(ridge=ridge):
                model = self.roofed(ring, roof=dict(parts=[dict(kind="hip", ridge=ridge, ridge_m=8.1, rect_m=[1.45, 10.6, 0, 12.6], overhang_m=0.7, on_walls=True)]))
                self.assertAlmostEqual(max(v[1] for v in self.corners(model, "#553333")), 8.1, delta=0.05)

    def test_a_roof_starting_above_the_walls_is_closed_from_the_top_of_the_walls(self):
        ring = [[-10, -5], [10, -5], [10, 5], [-10, 5]]
        model = self.roofed(ring, roof=dict(parts=[dict(kind="gable", ridge="parallel", ridge_m=10, eave_m=7.0, on_walls=True)]))
        raised = [[p["vertices"][k][1] for k in face] for p in model.parts if p.get("kind") == "mesh" and p["color"] == "#ba7351" for face in p["faces"]]
        raised = [heights for heights in raised if max(heights) > 6.5]
        self.assertAlmostEqual(min(map(min, raised)), 6.0, delta=0.01)
        self.assertAlmostEqual(max(map(max, raised)), 10.0, delta=0.05)

    def test_a_long_wall_reaches_a_raised_roof_over_one_end_of_it(self):
        ring = [[-10, -5], [10, -5], [10, 5], [-10, 5]]
        model = self.roofed(ring, roof=dict(parts=[dict(kind="flat", ridge_m=6.1), dict(kind="gable", ridge="parallel", ridge_m=10, eave_m=8.0, rect_m=[13, 20, 0, 10], on_walls=True)]))
        raised = [v for p in model.parts if p.get("kind") == "mesh" and p["color"] != "#553333" for v in p["vertices"] if abs(v[1] - 8) < .02]
        for z in (-5, 5):   # the middle of both long walls lies outside the raised part
            along = [v[0] for v in raised if abs(v[2] - z) < .05]
            self.assertAlmostEqual(max(along) - min(along), 7, delta=.15)

    def test_a_clipped_gable_on_walls_closes_its_ends_up_to_the_clip(self):
        ring = [[-10, -5], [10, -5], [10, 5], [-10, 5]]
        boxes = []
        for on_walls in (False, True):
            model = self.roofed(ring, roof=dict(parts=[dict(kind="half_hip", ridge="parallel", ridge_m=10, on_walls=on_walls)]))
            points = self.corners(model, "#553333") + self.corners(model, "#ba7351")
            boxes.append([round(f(v[k] for v in points), 3) for k in range(3) for f in (min, max)])
            ends = [v[1] for v in self.corners(model, "#ba7351") if abs(abs(v[0]) - 10) < 0.05]
            self.assertAlmostEqual(max(ends), 6 + 0.55 * 4, delta=0.05)
        self.assertEqual(*boxes)

    def test_a_part_on_a_plan_of_its_own_stands_set_back_on_a_lower_roof(self):
        ring = [[-10, -5], [10, -5], [10, 5], [-10, 5]]
        plan = [[-4, -2], [4, -2], [4, 2], [-4, 2]]
        low = dict(kind="flat", ridge_m=6.1)
        high = dict(kind="hip", ridge_m=10, eave_m=8, rect_m=[6, 14, 3, 7], overhang_m=0, on_walls=True, from_m=5.5, plan_m=[[x + 10, z + 5] for x, z in plan])
        model = self.roofed(ring, roof=dict(parts=[low, high]))
        roof = [v for v in self.corners(model, "#553333") if v[1] > 7.5]
        self.assertAlmostEqual(max(v[1] for v in roof), 10, delta=0.05)
        self.assertLessEqual(max(abs(v[0]) for v in roof), 4.3)
        self.assertLessEqual(max(abs(v[2]) for v in roof), 2.3)
        walls = [v[1] for v in self.corners(model, "#ba7351") if abs(v[0]) < 4.05 and abs(v[2]) < 2.05]
        self.assertAlmostEqual(min(walls), 5.5, delta=0.01)
        self.assertAlmostEqual(max(walls), 8, delta=0.05)

    def test_a_roof_on_the_walls_of_a_plain_rectangle_has_the_same_extent(self):
        ring = [[-10, -5], [10, -5], [10, 5], [-10, 5]]
        for kind in ("gable", "hip"):
            for ridge in ("parallel", "perpendicular"):
                with self.subTest(kind=kind, ridge=ridge):
                    boxes = []
                    for on_walls in (False, True):
                        model = self.roofed(ring, roof=dict(parts=[dict(kind=kind, ridge=ridge, ridge_m=10, on_walls=on_walls)]))
                        points = self.corners(model, "#553333") + self.corners(model, "#ba7351")
                        boxes.append([round(f(v[k] for v in points), 3) for k in range(3) for f in (min, max)])
                    self.assertEqual(*boxes)

    def test_an_annex_without_height_leaves_open_ground(self):
        def corners(height):
            model = Model()
            town_house(model, dict(
                ring=[[-20, -8], [20, -8], [20, 8], [-20, 8], [-20, -8]], id="building-test", height=10, anchors={"street": [0, -10]},
                params=dict(front_at="street", eave_m=6, colors=dict(wall="#ba7351", side="#a46342", roof="#553333"),
                            roof=dict(parts=[dict(kind="flat", rect_m=[12, 38, 2, 14], ridge_m=6.1)]), blank=["left", "right", "back"],
                            annexes=[dict(rect_m=[0, 10, 0, 16], height_m=height, color="#aa7744")])))
            return [p for p in model.parts if p["color"] == "#aa7744"]
        self.assertTrue(corners(3))
        self.assertEqual(corners(0), [])

    def test_patterns_follow_wall_faces_even_when_trim_and_plinth_share_the_wall_colour(self):
        for pattern in ("brick", "timber"):
            with self.subTest(pattern=pattern):
                parts = self.house(walls=pattern)
                patterned = [p for p in parts if "pattern" in p]
                self.assertEqual({p["pattern"] for p in patterned}, {pattern})
                self.assertEqual({p["color"] for p in patterned},
                                 {"#ba7351", "#a46342", "#985a43", "#ae795e", "#aa7744"})
                self.assertEqual([p["kind"] for p in patterned if p["kind"] != "mesh"], ["box"])
                wall = next(p for p in patterned if p["kind"] == "mesh" and p["color"] == "#ba7351")
                self.assertIn([-2, 9, 8.5], wall["vertices"])  # front gable peak
                self.assertIn([-8, 8, 7], wall["vertices"])  # wall-coloured block
                plain = [p for p in parts if "pattern" not in p]
                trim = next(p for p in plain if p["kind"] == "mesh" and p["color"] == "#ba7351")
                self.assertIn([-20, 0.6, 8.06], trim["vertices"])  # plinth
                self.assertIn([-20, 6, 8.13], trim["vertices"])  # cornice
                expected_plain = {"#553333", "#694428", "#ffffff", "#773322", "#555555", "#666666"}
                self.assertTrue(expected_plain <= {p["color"] for p in plain})
                glass = next(p for p in plain if p["color"] == "#334455")
                self.assertEqual(glass["illumination"], "window")
                self.assertEqual(len(glass["samples"]), len(glass["vertices"]))

    def test_a_gable_block_has_sloping_roofs_and_a_wall_behind_its_edge(self):
        def porch(**more):
            return build(town_house, dict(
                front_at="street", eave_m=6, colors=dict(wall="#ba7351", roof="#553333"),
                blocks=[dict(dict(rect_m=[12, 16, -2, 3], from_m=3, to_m=5, shape="gable", color="#123456", top="#654321"), **more)],
            ), {"street": [0, 10]})

        meshes = {p["color"]: p["vertices"] for p in porch() if p["kind"] == "mesh"}
        self.assertEqual({round(v[1], 2) for v in meshes["#654321"]}, {3, 5, 2.88, 4.88})
        self.assertEqual({round(v[1], 2) for v in meshes["#123456"]}, {2.88, 4.88})
        self.assertEqual(len({round(v[0], 2) for v in meshes["#654321"] if v[1] > 4.9}), 1)  # one ridge line over the middle
        with self.assertRaisesRegex(ValueError, "gable"):
            porch(to_m=3)

    def test_plants_fill_their_rectangle_and_need_a_size(self):
        def garden(shape, high=4, color="#123456"):
            return build(town_house, dict(
                front_at="street", eave_m=6, colors=dict(wall="#ba7351", roof="#553333"),
                blocks=[dict(rect_m=[12, 14, -4, -2], from_m=2, to_m=high, shape=shape, color=color, top="#654321")],
            ), {"street": [0, 10]})

        bush = {p["color"]: p for p in garden("bush") if p["kind"] == "mesh"}
        self.assertEqual(sum(len(bush[c]["faces"]) for c in ("#123456", "#654321")), 20)
        heights = [v[1] for c in ("#123456", "#654321") for v in bush[c]["vertices"]]
        self.assertTrue(1.7 < min(heights) < 2.6 and 3.4 < max(heights) < 4.3)
        cone = next(p for p in garden("cone") if p["color"] == "#123456")
        self.assertEqual((len(cone["vertices"]), len(cone["faces"])), (9, 8))
        roof = next(p for p in garden("cone", color="#b66e56") if p["color"] == "#b66e56")  # the roof of a turret, closed below
        self.assertEqual((roof.get("pattern"), len(roof["vertices"]), len(roof["faces"])), (None, 8, 12))
        with self.assertRaisesRegex(ValueError, "bush"):
            garden("bush", 2)

    def test_plants_carry_leaves_that_face_outward(self):
        def garden(*blocks):
            parts = build(town_house, dict(front_at="street", eave_m=6, colors=dict(wall="#ba7351", roof="#553333"), blocks=[
                dict(dict(rect_m=[12, 14, -4, -2], from_m=0, to_m=1.5), **block) for block in blocks]), {"street": [0, 10]})
            return [p for p in parts if p["kind"] == "mesh" and p["color"] in ("#577840", "#30502c", "#d67a8c", "#808284", "#c5b8a0")]

        pattern = lambda *blocks: {(p["color"], p.get("pattern")) for p in garden(*blocks)}  # noqa: E731
        light, dark = dict(shape="bush", color="#577840"), dict(shape="bush", color="#30502c")
        self.assertEqual(pattern(light), {("#577840", "leaf")})
        self.assertEqual(pattern(dark), {("#30502c", "needle")})
        self.assertEqual(pattern(dict(shape="cone", color="#577840")), {("#577840", "needle")})
        self.assertEqual(pattern(dict(shape="bush", color="#d67a8c")), {("#d67a8c", "leaf")})
        self.assertEqual(pattern(dict(shape="bush", color="#808284")), {("#808284", None)})  # a boulder
        self.assertEqual(pattern(dict(shape="bush", color="#c5b8a0")), {("#c5b8a0", None)})  # a heap of sand
        self.assertEqual(pattern(dict(light, pattern=None)), {("#577840", None)})
        # One hedge is of one kind, and its solid core is as leafy as the bushes along it, on top as well.
        beside = dict(light, rect_m=[13.5, 15.5, -4, -2])
        core = dict(color="#577840", top="#577840", rect_m=[12, 16, -3.5, -2.5], to_m=1.4)
        self.assertEqual(pattern(light, dict(beside, pattern="needle"), core), {("#577840", "needle")})
        self.assertEqual(pattern(light, beside, core), {("#577840", "leaf")})
        self.assertEqual(pattern(core), {("#577840", None)})  # a green box by itself may be anything
        for shape, high in (("bush", 1.5), ("cone", 1.5), ("cone", 6)):
            (part,) = garden(dict(shape=shape, color="#577840", to_m=high))
            middle = [sum(v[k] for v in part["vertices"]) / len(part["vertices"]) for k in range(3)]
            for face in part["faces"]:
                a, b, c = (part["vertices"][i] for i in face)
                u, v, out = ([q - p for p, q in zip(start, end)] for start, end in ((a, b), (a, c), (middle, a)))
                self.assertGreater(sum(n * o for n, o in zip((u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]), out)), 0)

    def test_gardens_follow_the_ground_and_stay_off_the_carriageway(self):
        params = dict(front_at="street", eave_m=6, colors=dict(wall="#ba7351", roof="#553333"),
                      blocks=[dict(rect_m=[2, 12, -8.1, -8], from_m=0, to_m=1, color="#123456", top="#123456")])
        frame = dict(width=24, depth=16, height=10, floors=2, id="test", params=params, anchors={"street": [0, 20]},
                     ring=[(-10, -6), (10, -6), (10, 6), (-10, 6), (-10, -6)])

        def fence(yard):
            model = Model()
            town_house(model, frame | ({"yard": yard} if yard else {}))
            return [v for p in model.parts if p["color"] == "#123456" for v in p["vertices"]]

        self.assertEqual({round(v[1], 3) for v in fence(None)}, {0, 1})
        slope = dict(x0=-40, z0=-40, step=10, columns=9, cm=[-10 * (c - 4) for _ in range(9) for c in range(9)])
        tops = [v[1] + v[0] / 100 for v in fence(dict(grade=slope)) if v[1] > .5]
        self.assertTrue(all(abs(y - 1) < .02 for y in tops))
        self.assertGreater(min(v[2] for v in fence(None)), 13.9)
        road = [[-30, 12], [30, 12], [30, 18], [-30, 18]]
        self.assertLess(max(v[2] for v in fence(dict(ways=[road]))), 11.3)

    def test_a_level_block_stays_with_the_house(self):
        def tops(**more):
            params = dict(front_at="street", eave_m=6, colors=dict(wall="#ba7351", roof="#553333"),
                          blocks=[dict(rect_m=[2, 6, -6, -3], from_m=0, to_m=2, color="#123456", top="#123456", **more)])
            slope = dict(x0=-40, z0=-40, step=10, columns=9, cm=[10 * (r + 1) for r in range(9) for _ in range(9)])
            model = Model()
            town_house(model, dict(width=24, depth=16, height=10, floors=2, id="test", params=params, anchors={"street": [0, 20]},
                                   ring=[(-10, -6), (10, -6), (10, 6), (-10, 6), (-10, -6)], yard=dict(grade=slope)))
            return max(v[1] for p in model.parts if p["color"] == "#123456" for v in p["vertices"])

        self.assertAlmostEqual(tops(level=True), 2)
        self.assertGreater(tops(), 2.3)

    def test_quiet_sides_borrow_the_front_windows_but_not_towards_a_neighbour(self):
        def glass(yard=None, **more):
            model = Model()
            frame = dict(width=24, depth=16, height=10, floors=2, id="test", anchors={"street": [0, 20]}, yard=yard or {},
                         ring=[(-10, -6), (10, -6), (10, 6), (-10, 6), (-10, -6)],
                         params=dict(front_at="street", eave_m=6, colors=dict(wall="#ba7351", roof="#553333", glass="#445566"),
                                     quiet_sides=dict(levels=[dict(sill_m=1, height_m=1.4, width_m=1.2, frame="#ffffff")], **more)))
            town_house(model, frame)
            return [v for p in model.parts if p["color"] == "#445566" for v in p["vertices"]]

        self.assertTrue({-1, 1} <= {round(v[0] / 10.1) for v in glass()})
        wall = [[10.3, -8], [16, -8], [16, 8], [10.3, 8]]
        self.assertFalse([v for v in glass(dict(houses=[wall])) if v[0] > 10])

    def test_a_painted_layer_of_a_side_ends_under_the_tiles(self):
        def tops(under, **params):
            model = build(town_house, dict(
                dict(front_at="street", eave_m=6, cornice=dict(under_m=under), colors=dict(wall="#ba7351", roof="#553333", side="#123456", ground="#654321"),
                     roof=dict(parts=[dict(kind="gable", ridge="parallel", ridge_m=14)])), **params), {"street": [0, 10]})
            return {c: round(max(v[1] for p in model if p["color"] == c and p["kind"] == "mesh" for v in p["vertices"]), 3)
                    for c in {p["color"] for p in model} & {"#123456", "#654321", "#abcdef"}}

        self.assertEqual(tops(0)["#123456"], 6)
        self.assertEqual(tops(0.26)["#123456"], 5.96)
        self.assertEqual(tops(0.26, facades=dict(left=dict(color="#abcdef")))["#abcdef"], 5.96)
        self.assertEqual(tops(0.26, ground_m=6)["#654321"], 5.94)     # painted up to the eave
        self.assertEqual(tops(0.26, ground_m=3)["#654321"], 3)

    def test_openings_seen_on_a_side_stand_where_they_were_read(self):
        item = dict(at_m=3, width_m=1, sill_m=2, height_m=1, frame="#ffffff", color="#445567")
        model = build(town_house, dict(
            front_at="street", eave_m=6, colors=dict(wall="#ba7351", roof="#553333"),
            roof=dict(parts=[dict(kind="gable", ridge="parallel", ridge_m=10)]),
            facades=dict(left=dict(openings=[item, dict(item, sill_m=6.5)])),
        ), {"street": [0, 10]})
        panes = [v for p in model if p["color"] == "#445567" and p["kind"] == "mesh" for v in p["vertices"]]
        self.assertEqual({round(v[1], 1) for v in panes}, {2, 3, 6.5, 7.5})
        self.assertEqual(len({round(v[2], 1) for v in panes}), 2)

    def test_an_opening_asked_for_too_near_a_corner_is_moved_not_dropped(self):
        def panes(t, width=1.2, ring=None):
            storeys = [{"sill_m": 1, "height_m": 1.5, "width_m": width, "bays_t_m": [t]}]
            params = {"front_at": "front", "eave_m": 6, "colors": {"wall": "#ba7351", "roof": "#553333", "glass": "#123456"}, "storeys": storeys, "quiet_sides": {"levels": [{"sill_m": 1, "height_m": 1, "width_m": 1}]}, "blank": ["left", "right", "back"], "roof": {"parts": [{"kind": "flat"}]}}
            model = Model()
            town_house(model, dict(frame(params, {"front": [-30, 0]}), **({"ring": ring} if ring else {})))
            found = [np.array(p["vertices"]) for p in model.parts if p["kind"] == "mesh" and p["color"] == "#123456"]
            return np.concatenate(found) if found else np.empty((0, 3))

        for t in (0.3, 15.8):                                # the house is 16 m wide
            pane = panes(t)
            self.assertAlmostEqual(np.ptp(pane[:, 2]), 1.2, places=3)
            self.assertLess(np.abs(pane[:, 2]).max(), 8)
        # a needless point in the middle of the front does not cut the wall in two
        ring = [[-20, -8], [20, -8], [20, 8], [-20, 8], [-20, 0.2], [-20, -8]]
        self.assertAlmostEqual(panes(8, 3, ring)[:, 2].mean(), panes(8, 3)[:, 2].mean(), places=3)
        self.assertAlmostEqual(np.ptp(panes(8, 3, ring)[:, 2]), 3, places=3)

    def test_a_door_leaves_out_only_the_windows_it_would_cut(self):
        storeys = [{"sill_m": sill, "height_m": 1.4, "width_m": 1.2, "bays_t_m": [8]} for sill in (1, 4)]
        params = {"front_at": "front", "eave_m": 7, "colors": {"wall": "#ba7351", "roof": "#553333", "glass": "#123456"}, "storeys": storeys[1:], "front": {"doors": [{"t_m": 8, "width_m": 1.1, "height_m": 2.2, "steps": 2}]},
                  "blank": ["left", "right", "back"], "roof": {"parts": [{"kind": "flat"}]}}
        for floors, low in ((storeys[1:], 4), (storeys, 4)):
            model = Model()
            town_house(model, frame(dict(params, storeys=floors), {"front": [-30, 0]}))
            panes = np.concatenate([np.array(p["vertices"]) for p in model.parts if p["kind"] == "mesh" and p["color"] == "#123456"])
            self.assertAlmostEqual(panes[:, 1].min(), low, delta=0.01)

    def test_plain_by_default_and_unknown_pattern_rejected(self):
        self.assertTrue(all("pattern" not in p for p in self.house()))
        with self.assertRaisesRegex(ValueError, "walls"):
            self.house(walls="unknown")


class GenericRecipeTest(unittest.TestCase):
    def test_vertex_counts_match_the_game_geometry(self):
        # Counts read from three.js r16x: CylinderGeometry(1, 1, 1, 8) = 52, a cone of 8 sides = 35,
        # SphereGeometry(0.5, 20, 10) = 231, BoxGeometry = 24.
        self.assertEqual(part_vertices(dict(kind="cylinder", sides=8, top=1, bottom=1)), 52)
        self.assertEqual(part_vertices(dict(kind="cylinder", sides=8, top=0, bottom=1)), 35)
        self.assertEqual(part_vertices(dict(kind="sphere", sides=20)), 231)
        self.assertEqual(part_vertices(dict(kind="beam", sides=4, radius=0.1)), 28)
        self.assertEqual(part_vertices(dict(kind="box")), 24)

    def test_paired_towers_on_a_gabled_body(self):
        params = {
            "body": {
                "height_m": 16,
                "color": "#e7d3c4",
                "roof": {"kind": "gable", "height_m": 7, "color": "#8a4b3a"},
            },
            **TOWER,
            "towers": [{"at": "north_tower"}, {"at": "south_tower"}],
        }
        parts = build(tiered_tower, params, {"north_tower": [-17, -5], "south_tower": [-17, 5]})
        towers = [p for p in parts if p["kind"] != "mesh"]
        # per tower: 3 tiers, 1 cornice, 4 openings, baroque cap (helm, lantern, onion bulb and tip), finial and cross
        self.assertEqual(len(towers), 2 * (3 + 1 + 4 + 4 + 2))
        per_tower = model_vertices(towers) / 2
        # two square tiers 28 + 28, octagon 52, square cornice 28, openings 4 x 24, helm 153 (16-sided sphere),
        # lantern 52, onion bulb 91 and tip 35, finial 28 and cross 24
        self.assertEqual(per_tower, 28 + 28 + 52 + 28 + 96 + 153 + 52 + 91 + 35 + 28 + 24)
        self.assertLess(per_tower, 700)
        self.assertLess(model_vertices(parts), 1500)
        tops = [p["center"][1] + p.get("height", 0) / 2 for p in towers if p["kind"] == "cylinder"]
        self.assertGreater(max(tops), 25)

    def test_crowned_dome_on_a_drum(self):
        parts = build(domed_drum, {"domes": [DOME]}, {"crossing": [8, 0]})
        vertices = model_vertices(parts)
        # drum 124 (20-sided cylinder), shell 231, rib mesh 216 (8 ribs x 3 x 9 stops), lantern 52, lantern dome 91,
        # crown band 100, 16 arch beams 448, orb 45, finial 28 and cross 24
        self.assertEqual(vertices, 124 + 231 + 216 + 52 + 91 + 100 + 448 + 45 + 28 + 24)
        self.assertLess(vertices, 1700)
        lean = dict(DOME, dome={k: v for k, v in DOME["dome"].items() if k != "ribs"})
        lean.pop("crown")
        self.assertLess(model_vertices(build(domed_drum, {"domes": [lean]}, {"crossing": [8, 0]})), 600)
        drum = parts[0]
        self.assertEqual((drum["center"][0], drum["center"][2]), (8.0, 0.0))

    def test_every_profile_and_cap_builds(self):
        for profile in ("hemisphere", "onion", "pointed"):
            spec = dict(DOME, dome=dict(DOME["dome"], profile=profile))
            self.assertTrue(build(domed_drum, {"domes": [spec]}, {"crossing": [0, 0]}))
        for kind in ("spire", "cone", "pyramid", "dome", "onion", "lantern", "baroque", "flat"):
            params = dict(TOWER, cap=dict(TOWER["cap"], kind=kind))
            self.assertTrue(build(tiered_tower, params))

    def test_hip_and_flat_bodies(self):
        for roof in (
            {"kind": "hip", "height_m": 5, "color": "#7b4a3c"},
            {"kind": "flat", "color": "#777777"},
        ):
            parts = build(tiered_tower, dict(TOWER, body={"height_m": 12, "color": "#dddddd", "roof": roof}))
            self.assertEqual(parts[0]["kind"], "mesh")

    def test_bad_parameters_are_named(self):
        with self.assertRaisesRegex(ValueError, "cap kind"):
            build(tiered_tower, dict(TOWER, cap={"kind": "tulip", "height_m": 3, "color": "#000000"}))
        with self.assertRaisesRegex(ValueError, "unknown anchor 'west'"):
            build(tiered_tower, dict(TOWER, towers=[{"at": "west"}]))
        with self.assertRaisesRegex(ValueError, "missing 'tiers'"):
            build(tiered_tower, {"cap": TOWER["cap"]})
        with self.assertRaisesRegex(ValueError, "dome profile"):
            build(
                domed_drum,
                {"domes": [dict(DOME, dome=dict(DOME["dome"], profile="flat"))]},
                {"crossing": [0, 0]},
            )
        with self.assertRaisesRegex(ValueError, "six-digit"):
            build(tiered_tower, dict(TOWER, cap=dict(TOWER["cap"], color="green")))

    def test_deterministic(self):
        self.assertEqual(
            build(domed_drum, {"domes": [DOME]}, {"crossing": [8, 0]}),
            build(domed_drum, {"domes": [DOME]}, {"crossing": [8, 0]}),
        )


class CombinedChurchTest(unittest.TestCase):
    def test_towers_and_a_dome_in_one_entry(self):
        params = {
            "body": {
                "height_m": 16,
                "color": "#e7d3c4",
                "roof": {"kind": "gable", "height_m": 7, "color": "#8a4b3a"},
            },
            "domes": [DOME],
            **{k: TOWER[k] for k in ("tiers", "cap", "finial")},
            "towers": [{"at": "north_tower"}, {"at": "south_tower"}],
        }
        anchors = {"north_tower": [-17, -5], "south_tower": [-17, 5], "crossing": [8, 0]}
        both = [build(domed_drum, params, anchors), build(tiered_tower, params, anchors)]
        for parts in both:
            solids = [p for p in parts if p["kind"] != "mesh"]
            self.assertEqual(model_vertices(solids), 2 * 615 + 1359 - 216)  # the rib mesh is not a solid
        self.assertEqual(sorted(map(str, both[0])), sorted(map(str, both[1])))


def nave_frame(params, anchors):
    # A 40 m nave along local x (front at x = -20, where the towers stand) with a 10 m chapel on its south side.
    ring = [[-20, -8], [20, -8], [20, 8], [5, 8], [5, 18], [-5, 18], [-5, 8], [-20, 8], [-20, -8]]
    return dict(ring=ring, id="building-test", height=18, anchors=anchors, params=params)


ANCHORS = {"north_tower": [-16, -5], "south_tower": [-16, 5], "crossing": [8, 0], "chapel": [0, 13]}
NAVE = {
    "height_m": 16,
    "color": "#f2ece2",
    "roof": {
        "kind": "gable",
        "height_m": 7,
        "color": "#8a4b3a",
        "start_m": 8,
        "end_m": 0,
        "width_m": 16,
        "offset_m": -5,
    },  # the oriented rectangle spans z -8..18; the nave is z -8..8
    "front": {
        "height_m": 22,
        "color": "#f6f1e8",
        "depth_m": 2,
        "width_m": 14,
        "top": {"kind": "pediment", "height_m": 4},
        "openings": [{"width_m": 2.4, "height_m": 5, "sill_m": 0, "across_m": [0], "color": "#2e2a28"}],
    },
    "wings": {"height_m": 9, "roof": {"kind": "hip", "height_m": 3, "color": "#8a4b3a"}},
}


def build_nave(params):
    model = Model()
    tiered_tower(model, nave_frame(params, ANCHORS))
    return model.parts


class NaveBodyTest(unittest.TestCase):
    def test_roof_starts_behind_the_front_towers(self):
        parts = build_nave({"body": NAVE, **TOWER, "towers": [{"at": "north_tower"}, {"at": "south_tower"}]})
        roof = [v for p in parts if p["kind"] == "mesh" and p["color"] == "#8a4b3a" for v in p["vertices"]]
        nave_roof = [v for v in roof if v[1] >= 16 - 1e-9]  # wings are pitched from 9 m to 12 m
        self.assertTrue(nave_roof)
        self.assertAlmostEqual(
            min(v[0] for v in nave_roof), -12.0, places=6
        )  # 8 m behind the front at x = -20
        self.assertAlmostEqual(max(v[1] for v in nave_roof), 23.0, places=6)
        # The front: a 14 m wall box 22 m high (sunk 1.5 m), its pediment and a door on the outer face.
        front = [p for p in parts if p["kind"] == "box" and p["color"] == "#f6f1e8"]
        self.assertEqual(len(front), 1)
        self.assertEqual([round(v, 6) for v in front[0]["size"]], [14.0, 23.5, 2.0])
        self.assertAlmostEqual(front[0]["center"][0], -19.0, places=6)
        pediment = [
            v for p in parts if p["kind"] == "mesh" and p["color"] == "#f6f1e8" for v in p["vertices"]
        ]
        self.assertEqual(len(pediment), 3 + 3 + 4 + 4)
        self.assertAlmostEqual(max(v[1] for v in pediment), 26.0, places=6)
        door = [p for p in parts if p["kind"] == "box" and p["color"] == "#2e2a28" and p["center"][1] == 2.5]
        self.assertEqual(len(door), 1)
        self.assertLess(door[0]["center"][0], -20)

    def test_the_chapel_is_a_lower_wing(self):
        parts = build_nave({"body": NAVE, **TOWER, "towers": [{"at": "north_tower"}, {"at": "south_tower"}]})
        walls = [v for p in parts if p["kind"] == "mesh" and p["color"] == "#f2ece2" for v in p["vertices"]]
        chapel = [v for v in walls if v[2] > 8.5]
        self.assertTrue(chapel)
        self.assertAlmostEqual(max(v[1] for v in chapel), 9.0, places=6)
        nave = [v for v in walls if v[2] < 7.5]
        self.assertAlmostEqual(max(v[1] for v in nave), 23.0, places=6)  # the gable ends take the wall colour
        self.assertTrue(any(abs(v[1] - 16.0) < 1e-9 for v in nave))
        # The chapel keeps its own small dome: a tower entry with one drum tier and a dome cap.
        chapel_dome = {
            "at": "chapel",
            "base_m": 9,
            "tiers": [{"plan": "octagon", "width_m": 6, "height_m": 2, "color": "#f2ece2"}],
            "cap": {"kind": "dome", "height_m": 3, "color": "#5f6f6a"},
            "finial": None,
        }
        parts = build_nave(
            {"body": NAVE, **TOWER, "towers": [{"at": "north_tower"}, {"at": "south_tower"}, chapel_dome]}
        )
        self.assertTrue([p for p in parts if p["kind"] == "sphere" and p["color"] == "#5f6f6a"])

    def test_front_top_profiles_and_their_cost(self):
        for kind, extra in (("flat", 0), ("pediment", 14), ("curved", 9 * 2 + 8 * 4), ("stepped", 3 * 24)):
            body = dict(
                NAVE, front=dict(NAVE["front"], top={"kind": kind, "height_m": 4, "color": "#e0d0c0"})
            )
            body.pop("wings")
            parts = build_nave({"body": body, **TOWER, "towers": [{"at": "north_tower"}]})
            top = [p for p in parts if p["color"] == "#e0d0c0"]
            self.assertEqual(model_vertices(top), extra, kind)

    def test_without_the_new_keys_the_body_is_unchanged(self):
        # The whole-footprint body: one wall prism, a roof over the full oriented rectangle from end to end.
        body = {
            "height_m": 16,
            "color": "#f2ece2",
            "roof": {"kind": "gable", "height_m": 7, "color": "#8a4b3a"},
        }
        parts = build_nave({"body": body, **TOWER, "towers": [{"at": "north_tower"}]})
        roof = [v for p in parts if p["kind"] == "mesh" and p["color"] == "#8a4b3a" for v in p["vertices"]]
        self.assertAlmostEqual(min(v[0] for v in roof), -20.0, places=6)
        self.assertAlmostEqual(max(v[2] for v in roof), 18.0, places=6)  # over the chapel too, as before

    def test_bad_extents_are_named(self):
        body = dict(NAVE, roof=dict(NAVE["roof"], start_m=30, end_m=15))
        with self.assertRaisesRegex(ValueError, "leave no nave"):
            build_nave({"body": body, **TOWER})
        body = dict(NAVE, front=dict(NAVE["front"], top={"kind": "onion", "height_m": 2}))
        with self.assertRaisesRegex(ValueError, "top kind"):
            build_nave({"body": body, **TOWER})


class DomeJointTest(unittest.TestCase):
    def test_round_drum_turns_with_the_sphere(self):
        parts = build(domed_drum, {"domes": [DOME]}, {"crossing": [8, 0]})
        drum, shell = parts[0], parts[1]
        self.assertAlmostEqual(drum["yaw"], -1.5707963267948966, places=4)  # parts keep 4 decimals
        self.assertEqual(drum["sides"], shell["sides"])
        self.assertAlmostEqual(
            drum["center"][1] + drum["height"] / 2, shell["center"][1]
        )  # drum top = equator
        self.assertAlmostEqual(drum["bottom"], shell["size"][0] / 2)
        with self.assertRaisesRegex(ValueError, "equator"):
            build(domed_drum, {"domes": [DOME], "round_sides": 18}, {"crossing": [8, 0]})

    def test_cornice_and_openings(self):
        spec = dict(
            DOME,
            drum=dict(
                DOME["drum"],
                cornice={"height_m": 0.6, "overhang_m": 0.4, "color": "#f4ece2"},
                openings={"width_m": 1.0, "height_m": 2.0, "count": 8, "color": "#2e2a28"},
            ),
            lantern=dict(DOME["lantern"], openings={"width_m": 0.5, "height_m": 1.2, "color": "#2e2a28"}),
        )
        parts = build(domed_drum, {"domes": [spec]}, {"crossing": [8, 0]})
        cornice = [p for p in parts if p["color"] == "#f4ece2"]
        self.assertEqual(len(cornice), 1)
        self.assertAlmostEqual(cornice[0]["bottom"], 5.4)
        self.assertAlmostEqual(cornice[0]["center"][1] + 0.3, 20.0)
        openings = [p for p in parts if p["kind"] == "box" and p["color"] == "#2e2a28"]
        self.assertEqual(len(openings), 8 + 8)
        drum_openings = [p for p in openings if p["center"][1] < 20]
        for p in drum_openings:  # on the drum's flats, never inside it
            self.assertGreater(((p["center"][0] - 8) ** 2 + p["center"][2] ** 2) ** 0.5, 5 * 0.98)
        with self.assertRaisesRegex(ValueError, "need a count"):
            build(
                domed_drum,
                {
                    "domes": [
                        dict(
                            DOME,
                            drum=dict(
                                DOME["drum"], openings={"width_m": 1, "height_m": 2, "color": "#2e2a28"}
                            ),
                        )
                    ]
                },
                {"crossing": [8, 0]},
            )

    def test_ribs_stand_clear_of_the_shell(self):
        parts = build(domed_drum, {"domes": [DOME]}, {"crossing": [8, 0]})
        ribs = next(p for p in parts if p["kind"] == "mesh")
        for x, y, z in ribs["vertices"]:
            rho = ((x - 8) ** 2 + z**2) ** 0.5
            self.assertGreater((rho / 5) ** 2 + ((y - 20) / 6) ** 2, 1.0)
        self.assertEqual(len(ribs["vertices"]), 8 * 3 * 9)

    def test_crown_core(self):
        spec = dict(DOME, crown=dict(DOME["crown"], core={"color": "#1f2a2a"}, arch_radius_m=0.12))
        parts = build(domed_drum, {"domes": [spec]}, {"crossing": [8, 0]})
        core = [p for p in parts if p["color"] == "#1f2a2a"]
        self.assertEqual(len(core), 1)
        self.assertEqual(core[0]["kind"], "sphere")
        self.assertLess(core[0]["size"][0], DOME["crown"]["width_m"])
        self.assertEqual(model_vertices(core), 153)
        arches = [p for p in parts if p["kind"] == "beam" and p["color"] == "#c9a54a" and p["radius"] == 0.12]
        self.assertEqual(len(arches), 16)

    def test_an_overhanging_cap_is_a_closed_hemisphere(self):
        # The lantern's dome cap is wider than the lantern: no part of it may hang below the lantern's top.
        spec = dict(
            DOME,
            lantern=dict(
                DOME["lantern"], cap={"kind": "dome", "height_m": 1.2, "width_m": 3.0, "color": "#35413d"}
            ),
        )
        parts = build(domed_drum, {"domes": [spec]}, {"crossing": [8, 0]})
        cap = [p for p in parts if p["color"] == "#35413d"]
        self.assertEqual([p["kind"] for p in cap], ["mesh"])
        self.assertEqual(model_vertices(cap), 12 * 3 + 2)  # 12 sides x 3 rings + base centre + top
        lantern_top = 20 + 6 + 2  # drum top + dome + lantern
        self.assertAlmostEqual(min(v[1] for v in cap[0]["vertices"]), lantern_top, places=4)
        # A cap no wider than its support stays the sphere it was.
        parts = build(domed_drum, {"domes": [DOME]}, {"crossing": [8, 0]})
        self.assertEqual([p["kind"] for p in parts if p["color"] == "#5f7d6b"][-1], "sphere")


if __name__ == "__main__":
    unittest.main()
