# SPDX-License-Identifier: GPL-3.0-or-later
"""The base layer painted from the scene itself (harness/stand_in_base.py)."""

import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from harness.context import write_json
from harness.package import runtime_files
from harness.stand_in_base import BARE, build

W, S, E, N = 10.0, 50.0, 10.006, 50.004


def square(lon, lat, d=0.0002):
    ring = [[lon, lat], [lon + d, lat], [lon + d, lat + d], [lon, lat + d], [lon, lat]]
    return dict(type="Polygon", coordinates=[ring])


def feature(geometry, **properties):
    return dict(type="Feature", geometry=geometry, properties=properties)


class StandInBase(unittest.TestCase):
    def test_every_building_road_and_wood_of_the_scene_is_in_the_file(self):
        road = dict(type="LineString", coordinates=[[W, S + 0.001], [E, S + 0.001]])
        scene = dict(
            terrain=dict(bbox=[W, S, E, N], columns=3, rows=3, elevations=[100, 100, 100, 100, 90, 100, 100, 100, None]),
            buildings=dict(features=[
                feature(square(W + 0.001, S + 0.002), height_m=6, floors=1, finish=dict(roof_color="#aa3322")),
                feature(square(W + 0.002, S + 0.002), height_m=52, floors=1),
            ]),
            geography=dict(features=[
                feature(road, kind="road", highway="residential", surface="asphalt"),
                feature(road, kind="road", highway="residential", tunnel="yes"),
            ]),
            land_cover=dict(features=[feature(square(W + 0.003, S + 0.002), cover="woodland")]),
        )
        with tempfile.TemporaryDirectory() as folder:
            bundle = Path(folder)
            write_json(bundle / "scene.json", dict(
                version=3, title="Test", origin=[W, N], tile_size_m=125, sources=[], terrain=dict(datum_m=100),
                tiles=[dict(column=0, row=0)]))
            write_json(bundle / "base-0123456789abcdef.json", {})
            with redirect_stdout(StringIO()):
                manifest = build(scene, bundle)
            entry = manifest["base"]
            self.assertTrue(entry["stand_in"])
            self.assertEqual([p.name for p in bundle.glob("base-*.json")], [entry["file"]])
            value = json.loads((bundle / entry["file"]).read_text())
            self.assertIn(entry["file"], runtime_files(dict(manifest, tiles=[])))
        (height, _, colour, tile), church = value["backdrop_buildings"]
        self.assertEqual((height, colour), (5.1, "#aa3322"))
        self.assertEqual(church[0], 16)
        self.assertIsNone(church[2])
        self.assertEqual((tile, church[3]), ([0, 1], [1, 1]))  # the tile that holds the middle of the house
        self.assertEqual(list(value["roads"]), ["local"])
        self.assertEqual(len(value["roads"]["local"]), 1)
        self.assertEqual([cls for cls, _ in value["green"]], ["forest"])
        self.assertEqual(value["ground"], BARE)
        self.assertEqual(list(value["tile_ground"]), ["0,0"])


if __name__ == "__main__":
    unittest.main()
