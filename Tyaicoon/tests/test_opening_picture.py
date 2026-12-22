# SPDX-License-Identifier: GPL-3.0-or-later
"""The drawing an opening starts with, made from photographs of a small invented street."""

import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

from harness.opening_picture import between_lights, compose, path


W, H, FOV = 200, 160, 60


def photographs(folder):
    """A wall 20 m away with a door and a window, sky above, a lit tower 80 m away and a tree before it."""
    k = np.tan(np.radians(FOV / 2)) / (H / 2)
    y, x = np.mgrid[0:H, 0:W]
    away = np.zeros((H, W), np.float32)
    normal = np.zeros((H, W, 3), np.float32)
    tower = (y > 20) & (y < 100) & (x > 120) & (x < 160)
    house = (y >= 90) & (x < 150)
    ground = (y >= 140)
    for mask, depth in ((tower, 80), (house, 20)):
        away[mask], normal[mask] = depth, (0, 0, 1)
    slope = (y + 0.5 - H / 2) * k
    away[ground], normal[ground] = 6 / slope[ground], (0, 1, 0)
    door, pane = (house & (x > 30) & (x < 45) & (y > 110) & ~ground), (house & (x > 70) & (x < 90) & (y > 105) & (y < 125))
    tree = (x - 140) ** 2 + (y - 80) ** 2 < 150

    def picture(name, light, snow=False, trees=None, night=False):
        out = np.zeros((H, W, 3), np.float32)
        out[:] = (150, 180, 220)
        for mask, colour in ((tower, (200, 195, 185)), (house, (180, 110, 60)), (door, (120, 20, 20)), (pane, (90, 100, 110)), (ground, (120, 120, 120))):
            out[mask] = colour
        if snow:
            out[ground] = (235, 240, 250)
        out *= np.array(light)
        if night:
            out[tower] = (210, 200, 185)
            out[pane] = (248, 229, 165)
        if trees:
            out[tree] = np.array(trees) * np.array(light)
        Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(folder / f"{name}.png")

    lights = [(0.24, 0.3, 0.5)] * 3 + [(0.5, 0.45, 0.5), (0.9, 0.9, 0.9), (1, 1, 1)]
    for i, light in enumerate(lights):
        picture(f"dry-{i}", light, night=i < 3)
        picture(f"leafy-{i}", light, trees=(60, 110, 50), night=i < 3)
        picture(f"snow-{i}", light, snow=True, night=i < 3)
        picture(f"bare-{i}", light, snow=True, trees=(40, 35, 30), night=i < 3)
    picture("autumn", (1, 1, 1), trees=(200, 110, 30))
    picture("spring", (1, 1, 1), trees=(150, 200, 80))
    for name, trees in (("plain", False), ("leafy", True), ("bare", True)):
        depth, up = away.copy(), normal.copy()
        if trees:
            depth[tree], up[tree] = 60, (0, 0, 1)
        np.dstack([up, depth])[::-1].astype(np.float32).tofile(folder / f"{name}.f32")
    shot = dict(lon=0, lat=0, height=6, heading=0, tilt=0)
    sun = dict(summer=[-14, -8, -2, 3, 9, 58], winter=[-55, -8, -1, 2, 8, 16])
    (folder / "shot.json").write_text(json.dumps(dict(shot=shot, size=[W, H], fov=FOV, sun=sun)))


class OpeningPicture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as folder:
            photographs(Path(folder))
            cls.picture = compose(folder)

    def test_few_shapes_near_and_far_with_a_row_of_colours_each(self):
        planes, colours = self.picture["planes"], self.picture["colours"]
        self.assertLess(len(planes), 14)
        self.assertEqual({near for _, near, _ in planes}, {0, 1})
        self.assertEqual({len(row) for row in colours}, {36})
        self.assertLess(self.picture["ground"], len(colours))

    def test_the_window_comes_first_and_the_floodlit_tower_after_it(self):
        windows = self.picture["windows"]
        self.assertEqual(windows[0][1:], [1])
        self.assertAlmostEqual(self.picture["first"][0], 80, delta=3)
        flood = [w for w in windows if len(w) == 3]
        self.assertTrue(flood)
        self.assertTrue(all(near == 0 for _, near, _ in flood))
        # Until then its wall is as dark as the night: the lit colour is in no row of the walls.
        night = [between_lights(row, 0) for row in self.picture["colours"]]
        self.assertTrue(all(max(colour) < 150 for colour in night), night)

    def test_trees_have_the_colours_of_their_seasons(self):
        self.assertEqual(len(self.picture["leaves"][0][2]), 24)
        self.assertEqual(len(self.picture["branches"][0][2]), 18)

    def test_a_ring_is_written_as_short_steps(self):
        from shapely.geometry import Polygon

        self.assertEqual(path(Polygon([(1, 1), (5, 1), (5, 4), (1, 4)]).exterior), "M1 1l4 0 0 3-4 0z")


if __name__ == "__main__":
    unittest.main()
