# SPDX-License-Identifier: GPL-3.0-or-later
import json
import math
import unittest

from harness import festive_homes as homes
from harness import front_doors as doors
from harness.geo import LocalFrame

FRAME = LocalFrame([0, 0])
BOX = [(0, 0), (14, 0), (14, 9), (0, 9)]


def at(points):
    """Metres east and north to a geometry's coordinates."""
    return [list(FRAME.unproject(x, -y)) for x, y in points]


def house(corners, x=0, y=0, family="plaster", **fabric):
    ring = [(x + dx, y + dy) for dx, dy in [*corners, corners[0]]]
    return dict(type="Feature", id=f"{x}/{y}", geometry=dict(type="Polygon", coordinates=[at(ring)]),
                properties=dict(use="residential", height_m=6.4, floors=2, fabric=dict(family=family, roof="gabled", **fabric)))


def road(*points, kind="road", **props):
    return dict(properties=dict(dict(kind=kind, highway="residential"), **props), geometry=dict(type="LineString", coordinates=at(points)))


def street(y, **props):
    return road((-300, y), (300, y), **props)


def scene(buildings, *roads):
    return dict(bbox=[-0.003, -0.003, 0.003, 0.003], terrain=None, buildings=dict(features=buildings), geography=dict(features=list(roads)))


def side(building):
    """The way the wall with the door looks: E, N, W or S."""
    ring = [FRAME.project(*c) for c in building["geometry"]["coordinates"][0]]
    k = doors.door_wall(ring, building["properties"]["fabric"].get("door"))
    (ax, az), (bx, bz), _ = doors.walls_of(ring)[k]
    turn = 1 if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:])) > 0 else -1
    return "ENWS"[round(math.atan2(turn * (bx - ax), turn * (bz - az)) / (math.pi / 2)) % 4]


def turned(buildings, *roads):
    built = scene(buildings, *roads)
    doors.turn_doors(built)
    return [side(b) for b in built["buildings"]["features"]]


class FrontDoorTests(unittest.TestCase):
    def test_a_door_turns_to_the_road_and_one_that_faces_it_stays(self):
        self.assertEqual(turned([house(BOX)]), ["S"])                          # no road: the first of the longest walls
        for corners in (BOX, BOX[::-1], BOX[2:] + BOX[:2]):
            self.assertEqual(turned([house(corners)], street(-12)), ["S"])
            self.assertEqual(turned([house(corners)], street(20)), ["N"])
            self.assertEqual(turned([house(corners)], road((25, -200), (25, 200))), ["E"])
        built = scene([house(BOX), house(BOX, 40)], street(-12))
        self.assertEqual(doors.turn_doors(built), 0)
        self.assertFalse(any("door" in b["properties"]["fabric"] for b in built["buildings"]["features"]))
        self.assertEqual(doors.turn_doors(scene([house(BOX)], street(20))), 1)

    def test_the_place_is_the_middle_of_the_wall(self):
        building = house(BOX, 30, 40)
        doors.turn_doors(scene([building], road((52, -200), (52, 200))))
        self.assertEqual(building["properties"]["fabric"]["door"], [7, 0])

    def test_the_nearest_street_counts_and_a_path_or_a_back_road_less(self):
        self.assertEqual(turned([house(BOX)], street(-30), street(19)), ["N"])
        self.assertEqual(turned([house(BOX)], street(-13), street(19)), ["N"])
        self.assertEqual(turned([house(BOX)], street(19), road((24, -200), (24, 200))), ["N"])      # a corner: the longer wall
        self.assertEqual(turned([house(BOX)], street(39), road((20, -200), (20, 200))), ["E"])      # unless its road is far
        for back in (dict(kind="path", highway="footway"), dict(highway="service"), dict(highway="track")):
            self.assertEqual(turned([house(BOX)], street(-5, **back), street(27)), ["N"])
            self.assertEqual(turned([house(BOX)], street(14, **back)), ["N"])

    def test_roads_that_nobody_walks_on_or_that_are_far_do_not_count(self):
        for props in (dict(highway="motorway"), dict(highway="trunk_link"), dict(tunnel=True), dict(indoor=True), dict(foot="no"), dict(kind="bridge")):
            self.assertEqual(turned([house(BOX)], street(20, **props)), ["S"], props)
        self.assertEqual(turned([house(BOX)], street(95)), ["S"])

    def test_a_wall_behind_a_neighbour_an_annex_or_a_wing_gets_no_door(self):
        self.assertEqual(turned([house(BOX), house(BOX, 0, 9)], street(26)), ["S", "N"])            # back to back
        self.assertEqual(turned([house(BOX), house([(0, 0), (5, 0), (5, 3), (0, 3)], 4.5, 9.4, "service")], street(20))[0], "S")
        court = [(0, 0), (30, 0), (30, 20), (24, 20), (24, 6), (6, 6), (6, 20), (0, 20)]
        self.assertEqual(turned([house(court)], street(40)), ["N"])
        narrow = [(0, 0), (3.5, 0), (3.5, 12), (0, 12)]
        self.assertEqual(turned([house(narrow)], street(20)), ["E"])                               # too short for a door

    def test_known_entrances_and_buildings_without_a_single_door_are_left_alone(self):
        for building in (house(BOX, apartment_entrances=[[0, -4.5]]), house(BOX, door=[-7, 0]), house(BOX, family="panel-loggia"),
                         house(BOX, family="canopy"), house(BOX, family="service")):
            before = json.dumps(building)
            self.assertEqual(doors.turn_doors(scene([building], street(20))), 0)
            self.assertEqual(json.dumps(building), before)
        parts = house(BOX)
        parts["geometry"] = dict(type="MultiPolygon", coordinates=[parts["geometry"]["coordinates"], house(BOX, 40)["geometry"]["coordinates"]])
        self.assertEqual(doors.turn_doors(scene([parts, dict(parts, properties={})], street(20))), 0)

    def test_the_order_of_the_map_does_not_matter(self):
        town = [house(BOX, 20 * k, 30 * (k % 3), family=("brick", "shopfront")[k % 2]) for k in range(-6, 6)]
        roads = [street(-8), street(24), street(52), road((3, -200), (3, 200), kind="path"), road((-90, -200), (90, 200))]
        sides = dict(zip((b["id"] for b in town), turned(json.loads(json.dumps(town)), *roads)))
        again = json.loads(json.dumps(town[::-1]))
        self.assertEqual(sides, dict(zip((b["id"] for b in again), turned(again, *roads[::-1]))))

    def test_a_low_piece_of_a_measured_wall_gets_no_door(self):
        # A tall part in the west and a low lean-to in the east, 5 m of the north wall each side of the jump and more.
        parts = lambda low: [["flat", -2.5, 0, 9, 9, 0, 6, 6], ["flat", 4.5, 0, 5, 9, 0, low, low]]  # noqa: E731
        for low, place in ((3.2, [4.5, 4.5]), (1.5, None)):
            building = house(BOX)
            building["properties"]["roof_parts"] = parts(low)
            other = house([(-1, 9.5), (8.8, 9.5), (8.8, 11), (-1, 11)], 0, 0)       # it hides the tall part
            doors.turn_doors(scene([building, other], street(20)))
            self.assertEqual(building["properties"]["fabric"].get("door"), place)

    def test_lights_on_a_home_follow_the_door(self):
        # The nearest road is a motorway in the south. The door and the street side are in the north.
        building = house(BOX)
        built = scene([building], street(-6, highway="motorway"), street(22))

        def hung():
            town = homes.Town(built)
            d = homes.Decorator(town, 0, town.home(0), homes.Dice("a", "b"))
            for thing in ("eaves", "wreath", "window-star"):
                self.assertTrue(d.hang(thing, "warm"))
            if d.turned:
                x = (d.turned.left[0] + d.turned.right[0]) / 2
                self.assertEqual([d._before_the_door(*at, 0.5) for at in ((x, -11), (x + 3, -11), (x, 3))], [True, False, False])
            return [p[2] for _, a, b, *_ in d.rows for p in (a, b)]

        self.assertTrue(all(z > -1 for z in hung()))
        doors.turn_doors(built)
        self.assertEqual(side(building), "N")
        self.assertTrue(all(z < -8 for z in hung()))


if __name__ == "__main__":
    unittest.main()
