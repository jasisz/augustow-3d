# SPDX-License-Identifier: GPL-3.0-or-later
import unittest
from types import SimpleNamespace

from harness import geography_osm
from harness.landmark_monument import stacked_shapes


class Recorder:
    def mesh(self, vertices, faces, color, **_):
        self.vertices, self.faces = vertices, faces


class BeamTest(unittest.TestCase):
    def test_a_beam_keeps_its_length_and_faces_out(self):
        model = Recorder()
        part = dict(shape="beam", start=[0, 0, 1], end=[3, 0, 5], size_m=[0.4, 0.2], color="#aa8855")
        stacked_shapes(model, dict(id="x", params=dict(parts=[part])))
        self.assertEqual(len(model.faces), 12)
        volume = 0
        for face in model.faces:
            a, b, c = (model.vertices[k] for k in face)
            volume += sum(a[i] * (b[(i + 1) % 3] * c[(i + 2) % 3] - b[(i + 2) % 3] * c[(i + 1) % 3]) for i in range(3)) / 6
        self.assertAlmostEqual(volume, 5 * 0.4 * 0.2, places=6)

    def test_gone_ways_leave_the_map(self):
        document = ({}, {"1": "a", "2": "b"}, {})
        original, geography_osm._document = geography_osm._document, lambda *_: document
        try:
            context = SimpleNamespace(config=dict(osm_file="x", gone_ways=[dict(way="1", evidence="seen")]), reference=lambda name: name)
            self.assertEqual(list(geography_osm.area_document(context)[1]), ["2"])
        finally:
            geography_osm._document = original
        self.assertEqual(len(document[1]), 2)
