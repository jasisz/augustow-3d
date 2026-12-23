# SPDX-License-Identifier: GPL-3.0-or-later
import unittest
from types import SimpleNamespace

from harness import geography_osm
from harness.landmark_monument import stacked_shapes


def volume_of(vertices, faces):
    """Positive only when the faces look out."""
    volume = 0
    for face in faces:
        a, b, c = (vertices[k] for k in face)
        volume += sum(a[i] * (b[(i + 1) % 3] * c[(i + 2) % 3] - b[(i + 2) % 3] * c[(i + 1) % 3]) for i in range(3)) / 6
    return volume


class Recorder:
    def __init__(self):
        self.parts = []

    def mesh(self, vertices, faces, color, **_):
        self.vertices, self.faces = vertices, faces


class BeamTest(unittest.TestCase):
    def test_a_beam_keeps_its_length_and_faces_out(self):
        model = Recorder()
        part = dict(shape="beam", start=[0, 0, 1], end=[3, 0, 5], size_m=[0.4, 0.2], color="#aa8855")
        stacked_shapes(model, dict(id="x", params=dict(parts=[part])))
        self.assertEqual(len(model.faces), 12)
        self.assertAlmostEqual(volume_of(model.vertices, model.faces), 5 * 0.4 * 0.2, places=6)

    def test_a_plate_leans_back_from_the_side_it_faces(self):
        model = Recorder()
        cross = [[-.1, 0], [.1, 0], [.1, .6], [.4, .6], [.4, .8], [.1, .8], [.1, 1], [-.1, 1], [-.1, .8], [-.4, .8], [-.4, .6], [-.1, .6]]
        part = dict(shape="plate", outline=cross, thick_m=0.1, at_m=[5, 7], from_m=0.5, turn_deg=90, lean_deg=30, color="#aa8855")
        stacked_shapes(model, dict(id="x", params=dict(parts=[part])))
        self.assertAlmostEqual(volume_of(model.vertices, model.faces), 0.032, places=6)   # the area of the cross by its thickness
        top = max(model.vertices, key=lambda v: v[1])
        self.assertAlmostEqual(top[1], 0.5 + 3 ** 0.5 / 2 + 0.025, places=6)
        self.assertGreater(top[0], 5.4)                                                 # turned to face west, it leans to the east
        for bad in ([[0, 0], [1, 1], [1, 0], [0, 1]], [[0, 0], [1, 0], [2, 0]]):
            with self.assertRaises(ValueError):
                stacked_shapes(Recorder(), dict(id="x", params=dict(parts=[dict(part, outline=bad)])))

    def test_a_repeat_keeps_its_parts_once(self):
        model = Recorder()
        stone = dict(shape="beam", start=[0, 0, 0], end=[0, 0, 1], size_m=[1, 1], color="#aa8855")
        repeat = dict(shape="repeat", parts=[stone], placements=[[1, 2], [3, 4, 90, 1.5], [5, 6, 0, [1, 2, 3]]])
        Recorder.mesh, plain = lambda self, *args, **_: self.parts.append(args), Recorder.mesh
        try:
            stacked_shapes(model, dict(id="x", params=dict(parts=[repeat])))
        finally:
            Recorder.mesh = plain
        (group,) = model.parts
        self.assertEqual((group["kind"], len(group["parts"])), ("instances", 1))
        self.assertEqual(group["placements"], [[1, -2, 0, 1, 1, 1, 0], [3, -4, -1.5708, 1.5, 1.5, 1.5, 0], [5, -6, 0, 1, 3, 2, 0]])
        with self.assertRaises(ValueError):
            stacked_shapes(model, dict(id="x", params=dict(parts=[dict(repeat, parts=[repeat])])))

    def test_gone_ways_leave_the_map(self):
        document = ({}, {"1": "a", "2": "b"}, {})
        original, geography_osm._document = geography_osm._document, lambda *_: document
        try:
            context = SimpleNamespace(config=dict(osm_file="x", gone_ways=[dict(way="1", evidence="seen")]), reference=lambda name: name)
            self.assertEqual(list(geography_osm.area_document(context)[1]), ["2"])
        finally:
            geography_osm._document = original
        self.assertEqual(len(document[1]), 2)

    def test_a_block_has_no_underside_and_may_taper(self):
        model = Recorder()
        stacked_shapes(model, dict(id="x", params=dict(parts=[dict(shape="block", size_m=[2, 1], top_m=[1, .5], from_m=1, to_m=3, color="#aa8855")])))
        self.assertEqual(len(model.faces), 10)
        flat = [face for face in model.faces if len({model.vertices[k][1] for k in face}) == 1]
        self.assertEqual({model.vertices[k][1] for face in flat for k in face}, {3})
        centre = [0, 2, 0]
        for face in model.faces:                                                        # every face looks away from the middle
            a, b, c = (model.vertices[k] for k in face)
            u, v = [b[i] - a[i] for i in range(3)], [c[i] - a[i] for i in range(3)]
            normal = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
            self.assertGreater(sum(normal[i] * (a[i] - centre[i]) for i in range(3)), 0)

    def test_a_repeat_carries_its_tints_and_its_far_model(self):
        class Whole(Recorder):
            def mesh(self, *args, **_):
                self.parts.append(args)
        stone = dict(shape="block", size_m=[1, 1], from_m=0, to_m=1, color="#ffffff")
        repeat = dict(shape="repeat", parts=[stone, stone], tints=["#111111", "#eeeeee"], placements=[[0, 0, 0, 1, 1], [1, 1]],
                      far=dict(parts=[stone], beyond_m=90), cell_m=100, reach_m=700)
        model = Whole()
        stacked_shapes(model, dict(id="x", params=dict(parts=[repeat])))
        (group,) = model.parts
        self.assertEqual([row[7] for row in group["placements"]], [1, 0])
        self.assertEqual((len(group["parts"]), len(group["far"]["parts"]), group["far"]["beyond_m"]), (2, 1, 90))
        self.assertEqual((group["cell_m"], group["reach_m"], group["tints"]), (100, 700, ["#111111", "#eeeeee"]))
        with self.assertRaises(ValueError):
            stacked_shapes(Whole(), dict(id="x", params=dict(parts=[dict(repeat, placements=[[0, 0, 0, 1, 2]])])))
