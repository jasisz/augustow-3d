# SPDX-License-Identifier: GPL-3.0-or-later
import unittest

import numpy as np
import shapely

from harness.architecture import Model
from harness.model_overlaps import settle, settle_neighbours
from harness.model_surfaces import _sides, _Surfaces

WALL, TRIM, GLASS = "#c8b89a", "#8a4a3c", "#39434a"
FRONT = _sides([(0, 0), (6, 0), (6, 4), (0, 4)])[2]      # any one wall of a house, 6 m long


def area(part, axis=None, level=None):
    """The area of a mesh, or of its triangles that lie in the plane axis = level."""
    points = np.array(part["vertices"])[np.array(part["faces"])]
    if axis is not None:
        points = points[np.abs(points[:, :, axis] - level).max(axis=1) < 1e-6]
    return float(np.linalg.norm(np.cross(points[:, 1] - points[:, 0], points[:, 2] - points[:, 0]), axis=1).sum()) / 2


def house(*trims):
    """A plastered box of a house, with pieces of trim (from, to, low, high, colour, distance off the wall) on one wall."""
    surfaces, model = _Surfaces(), Model()
    surfaces.prism([(0, 0), (6, 0), (6, 4), (0, 4)], 0, 3, WALL, "#6a3b30")
    for start, end, low, high, color, out in trims:
        surfaces.wall(FRONT, start / 6, end / 6, low, high, color, out)
    surfaces.finish(model)
    return model.parts


class SettleTest(unittest.TestCase):
    def test_a_model_without_overlaps_is_returned_as_it_was(self):
        parts = house((1, 2, 1, 2, TRIM, 0.05))
        self.assertIs(settle(parts), parts)

    def test_the_wall_is_cut_away_under_trim_in_its_own_plane(self):
        parts = house((1, 3, 1, 2, TRIM, 0.0))
        wall, _, trim = settle(parts)
        self.assertEqual(trim, parts[2])
        self.assertLess(area(wall), area(parts[0]) - 1.95)
        self.assertGreater(area(wall), area(parts[0]) - 2)    # it still runs a little way under the trim
        self.assertEqual(np.ptp(np.array(wall["vertices"]), axis=0).tolist(), [6, 3, 4])

    def test_the_face_in_front_stays_whichever_is_larger(self):
        # A plinth passes 9 mm over the foot of a door frame: what is under it can never be seen.
        parts = house((0, 6, 0, 0.6, "#5a5f64", 0.06), (2, 3, 0, 2, TRIM, 0.051))
        settled = settle(parts)
        self.assertEqual(settled[2], parts[2])
        self.assertAlmostEqual(area(settled[3]), 1.4, delta=0.03)

    def test_a_centimetre_and_a_half_is_room_enough(self):
        parts = house((1, 3, 1, 2, TRIM, 0.015))
        self.assertIs(settle(parts), parts)

    def test_like_finishes_and_buried_faces_are_left_alone(self):
        parts = house((1, 3, 1, 2, "#c8b89b", 0.0))
        self.assertIs(settle(parts), parts)
        model = Model()
        model.box((0, 1, 0), (2, 2, 2), WALL)
        model.box((2, 1, 0), (2, 2, 2), TRIM)                 # the two touch: no one sees between them
        self.assertIs(settle(model.parts), model.parts)

    def test_boxes_that_share_a_top_keep_the_smaller_and_a_spot_keeps_one_cover(self):
        model = Model()
        model.box((0, 1, 0), (4, 2, 4), WALL)
        model.box((0, 1.5, 0), (2, 1, 2), TRIM, yaw=0.3)
        model.box((0.5, 1.75, 0), (1, 0.5, 1), GLASS)
        settled = settle(model.parts)
        self.assertEqual([p["kind"] for p in settled], ["mesh", "mesh", "box"])
        tops = [area(p, 1, 2) if p["kind"] == "mesh" else 1 for p in settled]
        self.assertGreaterEqual(sum(tops), 16)
        self.assertLess(sum(tops), 16.05)

    def test_a_plate_is_cut_though_only_a_narrow_rim_of_its_cover_shows(self):
        # A plate, a frame nine millimetres before it, and a pane before the frame that leaves three centimetres of it in view.
        parts = house((1, 5, 0.5, 2.5, TRIM, 0.04), (1.2, 4.8, 0.7, 2.3, WALL, 0.049), (1.23, 4.77, 0.73, 2.27, GLASS, 0.07))
        settled = settle(parts)
        self.assertEqual(settled[3:], parts[3:])
        self.assertAlmostEqual(area(settled[2]), 4 * 2 - 3.6 * 1.6, delta=0.25)

    def test_faces_that_cross_at_a_slight_angle_part_close_to_the_line_where_they_cross(self):
        model = Model()
        model.box((0, 1, 0), (6, 2, 0.2), WALL)
        model.box((0, 1, 0), (4, 1, 0.2), TRIM, yaw=0.003)     # three millimetres in a metre: the two fronts pass through each other
        fronts = []
        for part in settle(model.parts):
            points = np.array(part["vertices"])[np.array(part["faces"])]
            turned = np.cross(points[:, 1] - points[:, 0], points[:, 2] - points[:, 0])
            turned /= np.linalg.norm(turned, axis=1)[:, None]
            fronts.append(shapely.union_all(shapely.polygons(points[turned[:, 2] > 0.9][:, :, :2])))
        wall, trim = fronts
        for x in (-1.5, -0.5, -0.006, 0.006, 0.5, 1.5):
            spot = shapely.Point(x, 1.013)
            self.assertNotEqual(wall.contains(spot), trim.contains(spot), x)     # one of the two, and only one

    def test_lit_panes_keep_one_light_sample_each(self):
        parts = house((1, 2, 1, 2, GLASS, 0.0), (1.4, 1.6, 0.9, 2.1, TRIM, 0.0))
        glass = parts[2]
        glass["illumination"], glass["samples"] = "window", [[1.5, 1.5, 0]] * len(glass["vertices"])
        cut = settle(parts)[2]
        self.assertGreater(len(cut["faces"]), 2)
        self.assertEqual(cut["illumination"], "window")
        self.assertEqual(cut["samples"], [[1.5, 1.5, 0]] * len(cut["vertices"]))

    def test_a_drum_covers_a_deck_but_is_not_cut_itself(self):
        model = Model()
        model.box((0, 0.5, 0), (4, 1, 4), WALL)
        model.cylinder((0, 0.5, 0), 1, 1, 1, TRIM)
        deck, drum = settle(model.parts)
        self.assertEqual(drum, model.parts[1])
        self.assertAlmostEqual(area(deck, 1, 1), 16 - 3.1, delta=0.05)

    def test_neighbours_drawn_into_each_other_are_settled_where_they_stand(self):
        def cottage(width, color):
            model = Model()
            model.box((0, 1.5, 0), (width, 3, 4), color)
            return model.parts

        # The narrow house stands with its first metre inside the wide one, their fronts in one plane; a third is far away.
        rows = [cottage(6, WALL), cottage(4, TRIM), cottage(4, TRIM)]
        kept = rows[1], rows[2]
        self.assertEqual(settle_neighbours(rows, [(0, 2, 0), (4, 2, 0), (40, 2, 0)]), 1)
        self.assertEqual(rows[0][0]["kind"], "mesh")
        self.assertLess(area(rows[0][0], 2, 2), 15.05)
        self.assertGreaterEqual(area(rows[0][0], 2, 2), 15)
        self.assertEqual([r[0]["kind"] for r in kept], ["box", "box"])

    def test_a_neighbour_goes_back_to_its_own_place(self):
        rows = [[], []]
        for parts, width, color in zip(rows, (4, 6), (TRIM, WALL)):
            model = Model()
            model.box((0, 1.5, 0), (width, 3, 4), color)
            parts.extend(model.parts)
        settle_neighbours(rows, [(100, 5, 7), (104, 5, 7)])
        points = np.array(rows[1][0]["vertices"])
        self.assertEqual((points.min(axis=0).tolist(), points.max(axis=0).tolist()), ([-3, 0, -2], [3, 3, 2]))


if __name__ == "__main__":
    unittest.main()
