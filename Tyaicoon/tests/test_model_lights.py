# SPDX-License-Identifier: GPL-3.0-or-later
import copy
import math
import unittest

import numpy as np

from harness import tile_binary
from harness.architecture import Model
from harness.landmark_generic import GENERIC
from harness.model_lights import Glow, cast, check_light, curve, linear, tube
from harness.model_overlaps import settle
from harness.validation import validate_scene

WALL = ([(-2, 0, 0), (2, 0, 0), (2, 3, 0), (-2, 3, 0)], [(0, 1, 2), (0, 2, 3)])
FALTERS = {"every_s": [50, 130], "dark_s": [5, 20]}


def brightness(light, index):
    color = light["color"]
    return float(linear(color if isinstance(color, str) else color[index]).max()) * light["strength"]


class PartLight(unittest.TestCase):
    def test_the_field_is_checked(self):
        for light in ({"color": "#ff2f1c"}, {"color": "#ff2f1c", "strength": 3, "falters": {"share": 0.5, **FALTERS}},
                      {"color": ["#000000"] * 3, "falters": {"share": [0, 1, 0.5]}}):
            self.assertIs(check_light(light, 3), light)
        for light in ({}, {"color": "red"}, {"color": "#ff2f1c", "strength": -1}, {"color": "#ff2f1c", "glow": 1}, {"color": ["#000000"] * 2},
                      {"color": "#ff2f1c", "falters": {"share": 2}}, {"color": "#ff2f1c", "falters": {"dark_s": [9, 2]}}, "red"):
            with self.assertRaises(ValueError):
                check_light(light, 3)
        with self.assertRaises(ValueError):
            check_light({"color": ["#000000"] * 3})     # a list belongs to a mesh

    def test_a_scene_with_a_bad_light_is_refused(self):
        part = dict(kind="box", color="#ffffff", center=[0, 1, 0], size=[1, 1, 1], light={"color": "#ff2f1c"})
        scene = dict(version=1, architecture=[dict(target="a", origin=[0, 0], parts=[part])])
        validate_scene(scene)
        part["light"] = {"color": "bright"}
        with self.assertRaisesRegex(ValueError, "colour.*a"):
            validate_scene(scene)

    def test_a_model_without_light_has_no_field(self):
        model = Model()
        model.mesh(*WALL, "#aabbcc")
        self.assertEqual(set(model.parts[0]), {"kind", "color", "vertices", "faces"})

    def test_binary_tiles_carry_it(self):
        model = Model()
        model.mesh(*WALL, "#aabbcc", light={"color": ["#ff0000", "#000000", "#010203", "#ff0000"], "strength": 2, "falters": {"share": [0, 1, 0, 1]}})
        render = dict(version=3, column=0, row=0, architecture=[dict(target="a", origin=[0, 0], parts=model.parts)])
        before = copy.deepcopy(render)
        self.assertEqual(tile_binary.decode(tile_binary.encode(render))["architecture"], before["architecture"])

    def test_faces_that_meet_keep_the_light(self):
        """A sheet whose light fades is not cut, a plain lit face keeps its light when it is."""
        fading, plain = (dict(kind="mesh", color=c, vertices=[[x, y, 0.0] for x, y in q], faces=[[0, 1, 2], [0, 2, 3]], light=light)
                         for c, q, light in (("#aa0000", ((0, 0), (4, 0), (4, 4), (0, 4)), {"color": ["#ff0000"] * 4}),
                                             ("#00aa00", ((3, 1), (6, 1), (6, 2), (3, 2)), {"color": "#00ff00"})))
        parts = settle([fading, plain])
        self.assertEqual(len(parts), 2)
        self.assertEqual(len(parts[0]["light"]["color"]), len(parts[0]["vertices"]))
        self.assertEqual(parts[1]["light"], {"color": "#00ff00"})


class Shapes(unittest.TestCase):
    def test_a_curve_passes_its_points_and_keeps_corners(self):
        line = curve([(0, 0), (1, 1), (2, 0), (2, 0), (3, 0)], 0.1)
        for point in ((0, 0), (1, 1), (2, 0), (3, 0)):
            self.assertLess(min(math.dist(point, p) for p in line), 1e-9)
        turns = [abs(math.remainder(math.atan2(c[1] - b[1], c[0] - b[0]) - math.atan2(b[1] - a[1], b[0] - a[0]), 2 * math.pi))
                 for a, b, c in zip(line, line[1:], line[2:])]
        self.assertGreater(max(turns), 0.7)                             # the corner
        self.assertLess(sorted(turns)[-2], 0.4)                         # everything else bends gently
        self.assertEqual(len(curve([(0, 0), (1, 0), (2, 0)], 0.1)), 3)  # a straight run needs no points between

    def test_a_tube_is_closed_and_as_thick_as_asked(self):
        vertices, faces = tube([(0, 0, 0), (1, 0, 0), (1.5, 1, 0)], 0.1, 6)
        edges = {}
        for a, b, c in faces:
            for edge in ((a, b), (b, c), (c, a)):
                edges[edge] = edges.get(edge, 0) + 1
        self.assertTrue(all(n == 1 and (b, a) in edges for (a, b), n in edges.items()))
        self.assertTrue(all(abs(math.hypot(y, z) - 0.1) < 1e-9 for x, y, z in vertices[:6] if abs(x) < 1e-9))


class CastLight(unittest.TestCase):
    def glow(self, falters=False):
        glow = Glow("#ff2a18", 0.4, FALTERS)
        glow.add([(-1, 1.5, 0.2), (0, 1.5, 0.2)])
        glow.add([(0, 1.5, 0.2), (1, 1.5, 0.2)], falters)
        return glow

    def test_the_wall_is_brightest_at_the_tube_and_whole(self):
        vertices, faces, light = cast(*WALL, "#ffffff", [self.glow()], 0.25)
        self.assertGreater(len(faces), 20)
        level = [brightness(light, i) for i in range(len(vertices))]
        near = max(range(len(level)), key=level.__getitem__)
        self.assertLess(abs(vertices[near][1] - 1.5), 0.3)
        self.assertLess(level[0], 0.2 * level[near])
        area = sum(np.linalg.norm(np.cross(np.subtract(vertices[b], vertices[a]), np.subtract(vertices[c], vertices[a]))) / 2 for a, b, c in faces)
        self.assertAlmostEqual(area, 12, places=6)
        # No corner lies inside another triangle's edge: the sheet has no gaps.
        edges = {tuple(sorted(e)) for f in faces for e in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0]))}
        for a, b in edges:
            p, q = np.array(vertices[a]), np.array(vertices[b])
            for v in vertices:
                t = (np.array(v) - p) @ (q - p) / ((q - p) @ (q - p))
                if 1e-6 < t < 1 - 1e-6:
                    self.assertGreater(np.linalg.norm(p + t * (q - p) - v), 1e-6)

    def test_a_sheet_at_a_slant_is_lit_at_every_corner(self):
        for turn in (0.3, 0.7, 1.1, 1.9, 2.3, 2.9):
            c, s = math.cos(turn), math.sin(turn)
            turned = [(x * c + 12.3, y + 4.1, x * s - 7.9) for x, y, _ in WALL[0]]
            lamp = Glow("#ffffff", 3)
            lamp.add([(12.3 - 2 * s, 5.6, 2 * c - 7.9)])
            for faces in (WALL[1], [face[::-1] for face in WALL[1]]):       # whichever way its corners run
                vertices, _, light = cast(turned, faces, "#ffffff", [lamp], 0.25)
                self.assertGreater(min(brightness(light, i) for i in range(len(vertices))), 0.05)

    def test_what_a_failing_letter_gave_falters(self):
        vertices, _, light = cast(*WALL, "#ffffff", [self.glow(falters=True)], 0.25)
        self.assertEqual({k: light["falters"][k] for k in FALTERS}, FALTERS)
        share = dict(zip(((round(x, 2), round(y, 2)) for x, y, _ in vertices), light["falters"]["share"]))
        self.assertLess(share[-2, 1.5] if (-2, 1.5) in share else share[-2, 0], 0.5)
        self.assertGreater(share[2, 0], 0.5)

    def test_a_solid_is_lit_only_from_outside(self):
        model = Model()
        box = np.array([(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)], float)
        for quad in ((0, 1, 3, 2), (4, 5, 7, 6)):       # its ends at x = 0 and x = 1
            model.mesh(box[list(quad)], [(0, 1, 2), (0, 2, 3)], "#ffffff")
        lamp = Glow("#ffffff", 1)
        lamp.add([(3, 0.5, 0.5)])
        lit = [cast(part["vertices"], part["faces"], "#ffffff", [lamp], 1, solid=box)[2] for part in model.parts]
        self.assertIsNone(lit[0])
        self.assertIsNotNone(lit[1])


class Signs(unittest.TestCase):
    FRAME = dict(id="house", ring=[(0, 0), (10, 0), (10, -8), (0, -8)], anchors={"front": (5, 1)})
    PARAMS = dict(front_at="front", eave_m=5, colors=dict(wall="#a0a0a0", roof="#606060"))

    def house(self, **params):
        model = Model()
        GENERIC["town_house"](model, dict(self.FRAME, params={**self.PARAMS, **params}))
        return model.parts

    def sign(self, **more):
        light = dict(color="#ff2f1c", falters=dict(FALTERS))
        return dict(dict(line_m=[[0, 0], [10, 0]], depth_m=[0, 0.2], width_m=0.12, color="#e9ebe8", side="#909090", light=light, tube=dict(radius_m=0.02, color="#ffeedd", light=light),
                         strokes_m=[[[2, 3], [3, 4], [4, 3]], dict(points_m=[[5, 3], [6, 4]], falters=True), dict(points_m=[[7, 3], [8, 4]], dark=True)]), **more)

    def test_strokes_light_falter_or_stay_dark(self):
        parts = self.house(signs=[self.sign()])
        self.assertEqual([p for p in parts if "light" not in p and p["color"] not in ("#e9ebe8", "#909090", "#ffeedd")], self.house())
        for color in ("#e9ebe8", "#ffeedd"):
            made = [p.get("light") for p in parts if p["color"] == color]
            self.assertEqual([m and "falters" in m for m in made], [False, True, None])
        face = next(p for p in parts if p["color"] == "#e9ebe8")
        self.assertTrue(all(abs(z - 0.2) < 1e-3 for _, _, z in face["vertices"]))       # before the wall that faces +z

    def test_blocks_shine_or_catch_the_glow(self):
        block = dict(rect_m=[0, 10, -0.05, 0], from_m=2, to_m=5, color="#c0c0c0", top="#c0c0c0")
        glows = dict(neon=dict(color="#ff2a18", strength=0.4, signs=[0], falters=FALTERS), lamp=dict(color="#ffd68c", strength=1, points_m=[[5, -1, 4]]))
        parts = self.house(signs=[self.sign()], glows=glows, blocks=[dict(block, lit_by=["neon", "lamp"]), dict(block, from_m=0, to_m=1, light=dict(color="#ffffff"))])
        caught, own = [p for p in parts if p["color"] == "#c0c0c0"]
        self.assertEqual(len(caught["light"]["color"]), len(caught["vertices"]))
        self.assertLess(0, max(caught["light"]["falters"]["share"]))
        self.assertEqual(own["light"], {"color": "#ffffff"})
        with self.assertRaisesRegex(ValueError, "unknown glow"):
            self.house(blocks=[dict(block, lit_by=["moon"])])

    def test_ground_the_model_covers_is_reported(self):
        model = Model()
        GENERIC["town_house"](model, dict(self.FRAME, params=dict(self.PARAMS, ground_cover_m=[[2, 5, -3, 0]])))
        ((ring,), corners) = model.ground_cover, {(2, 3), (5, 3), (5, 0), (2, 0)}
        self.assertEqual({(round(x, 6), abs(round(z, 6))) for x, z in ring}, corners)


if __name__ == "__main__":
    unittest.main()
