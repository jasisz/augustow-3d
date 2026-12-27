# SPDX-License-Identifier: GPL-3.0-or-later
import copy
import json
import math
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

from harness import festive_homes as homes
from harness.build_cache import BuildCache
from harness.context import ROOT
from harness.decorations import built_homes, compile_decorations
from harness.festive_balconies import model_balconies
from harness.landmark_model import Model

METRE = 1 / 111320
FIXTURE = ROOT / "game/tests/fixtures/festive-walls.json"


def ring(x, y, w, d):
    return [[(x + dx) * METRE, (y + dy) * METRE] for dx, dy in ((0, 0), (w, 0), (w, d), (0, d), (0, 0))]


def house(number, x, y, w=11, d=8.5, **changes):
    props = dict(use="residential", building_type="house", height_m=6.4, floors=2, fabric=dict(family="plaster", roof="gabled"))
    return dict(type="Feature", id=f"house-{number}", properties={**props, **changes}, geometry=dict(type="Polygon", coordinates=[ring(x, y, w, d)]))


def scene(features):
    street = dict(properties=dict(kind="road"), geometry=dict(type="LineString", coordinates=[[-400 * METRE, 0], [400 * METRE, 0]]))
    return dict(bbox=[-500 * METRE, -500 * METRE, 500 * METRE, 500 * METRE], terrain=None, buildings=dict(features=features), geography=dict(features=[street]))


ROW = [house(k, -390 + 19 * k, 12) for k in range(40)]


def walls():
    """Homes of every family and roof with the places the build takes for their eaves, windows and doors. The game's own
    geometry is compared with the same file (game/tests/festive-homes.test.js), so the two cannot drift apart."""
    features = []
    for k, family in enumerate(homes.PANES):
        for j, roof in enumerate(("gabled", "hipped", "half-hipped", "flat")):
            turned = house(10 * k + j, 0, 12, 9 + 1.7 * j, 7.5 + 1.3 * k, height_m=5.5 + 1.3 * k + j, floors=None if j % 2 else 2, fabric=dict(family=family, roof=roof))
            turned["geometry"]["coordinates"] = [[[x - 0.1 * y, y + 0.1 * x] for x, y in turned["geometry"]["coordinates"][0]]]
            features.append(turned)
    # Measured roofs of several parts: a ridge across the long walls, a low part beside a tall one, a wing with an eave of its own.
    for k, (family, parts) in enumerate((
        ("plaster", [["gabled", 0, 0, 7.8, 13, 95.7, 3.1, 6.2]]),
        ("brick", [["gabled", -2.2, 0, 8, 11, 5.7, 5.6, 8.1, 0.2, 5], ["shed", 4.3, 0.6, 11, 5.4, 95.7, 2.4, 3.3]]),
        ("timber", [["hipped", 0, 0, 13, 11, 5.7, 3, 6, 0, 3, 3.5]]),
        ("rendered", [["half-hipped", 0, 0, 13, 11, 5.7, 5.9, 8.4, 0, 5.9, 2.4]]),
        ("timber", [["gabled", 0, 0, 13, 11, 5.7, 1.7, 6]]),
        ("plaster", [["around", 0, 0, 13, 11, 5.7, 3.2, 6.4, 0, 3.2, 4]]),
    )):
        turned = house(100 + k, 0, 12, 11, 8.2, height_m=max(p[7] for p in parts), floors=None if k % 2 else 2, fabric=dict(family=family, roof="gabled"), roof_parts=parts)
        turned["geometry"]["coordinates"] = [[[x - 0.1 * y, y + 0.1 * x] for x, y in turned["geometry"]["coordinates"][0]]]
        features.append(turned)
    # Doors that the build has put on another wall than the longest (harness/front_doors.py).
    for k, door in ((0, [-6, 0]), (6, [0, 6]), (24, [-6, 0]), (25, [-6, 0])):
        turned = json.loads(json.dumps(features[k]))
        turned["id"], turned["properties"]["fabric"]["door"] = f"house-{200 + k}", door
        features.append(turned)
    town = homes.Town(scene(features))
    near = lambda rows: [[round(v, 3) for v in row] for row in rows]
    out = []
    for i, feature in enumerate(features):
        home = town.home(i)
        ring = [[round(x, 6), round(-z, 6)] for x, z in town.polygons[i].exterior.coords]
        out.append(dict(ring=ring, properties=feature["properties"], edges=near([*e.a, *e.b] for e in home.edges),
                        windows=near([*w.left, *w.right, w.sill, w.height] for w in home.windows),
                        door=near([[*home.doors[0].left, *home.doors[0].right]])[0] if home.doors else None))
    return out


def balcony_house(rail="bars", extra=(), floor=3.0, over=0.0):
    """A model 10 by 8 m whose front (toward +z) has a balcony 4 m wide and 1.4 m deep."""
    m = Model()
    m.box((0, 3.5, 0), (10, 7, 8), "#dddddd")
    m.box((0, floor - 0.1, 4.7), (4 + over, 0.2, 1.4 + over), "#aaaaaa")
    if rail == "bars":
        for y in (floor + 0.1, floor + 1):
            m.box((0, y, 5.37), (4, 0.06, 0.05), "#222222")
            for x in (-1.97, 1.97):
                m.box((x, y, 4.7), (0.05, 0.06, 1.4), "#222222")
        for k in range(12):
            m.box((-1.9 + k * 0.345, floor + 0.5, 5.37), (0.03, 0.9, 0.03), "#222222")
    elif rail == "board":
        m.box((0, floor + 0.5, 5.35), (4, 1, 0.1), "#666666")
    for center, size in extra:
        m.box(center, size, "#994444")
    pane = [(-3, 1, 4.05), (-2, 1, 4.05), (-2, 2.4, 4.05), (-3, 2.4, 4.05)]
    m.mesh(pane, [(0, 1, 2), (0, 2, 3)], "#334455")
    m.parts[-1]["illumination"] = "window"
    return m.parts


def with_model(parts, **changes):
    return dict(scene([house(1, -5, -4, 10, 8, **changes)]), architecture=[dict(target="house-1", origin=[0, 0], parts=parts)])


class FestiveHomesTests(unittest.TestCase):
    def test_the_places_on_the_walls_are_those_the_game_is_tested_with(self):
        self.assertEqual(walls(), json.loads(FIXTURE.read_text()))

    def test_the_same_seed_gives_the_same_bytes_and_another_seed_others(self):
        spec = dict(seed="a", share=0.7)
        index, files, report = homes.compile_homes(spec, scene(ROW))
        self.assertEqual((index, files, report), homes.compile_homes(spec, scene(list(ROW))))
        self.assertNotEqual(files, homes.compile_homes(dict(spec, seed="b"), scene(ROW))[1])
        self.assertEqual(index["status"], "Synthetic")
        self.assertEqual(sum(map(len, files)), 16 * sum(c["rows"] + c["trees"] for c in index["cells"]))

    def test_a_new_building_far_away_changes_no_one(self):
        def rows(features):
            [data] = homes.compile_homes(dict(share=1), scene(features))[1]
            return set(homes.ROW.iter_unpack(data))

        before, after = rows(ROW), rows([*ROW, house(99, -380, -300)])
        self.assertTrue(before < after)

    def test_shares_are_kept_and_neighbours_differ(self):
        town, dice = homes.Town(scene(ROW)), lambda f: homes.Dice("homes", f["id"])
        rules = homes.rules_of({}, "here")
        many = [homes.first_choice(homes.Dice("homes", f"x{k}"), rules) for k in range(4000)]
        self.assertAlmostEqual(sum(c is not None for c in many) / 4000, homes.DEFAULTS["share"], delta=0.03)
        self.assertAlmostEqual(sum(c is not None and c[0] == "lavish" for c in many) / 4000, 0.024, delta=0.01)
        self.assertGreater(len({c[1:] for c in many if c}), 25)
        self.assertEqual(homes.first_choice(dice(ROW[3]), rules), homes.first_choice(dice(ROW[3]), rules))
        self.assertTrue(all(town.is_home(f, rules) for f in ROW))

    def test_eaves_windows_and_door_follow_the_walls(self):
        town = homes.Town(scene([house(1, 0, 12)]))
        home = town.home(0)
        level = [e for e in home.edges if e.level]
        self.assertEqual(len(level), 2)                                    # a gabled roof: two eaves and four slopes
        self.assertEqual(len(home.edges), 6)
        eave = 6.4 - min(6.4 * 0.36, 8.5 * 0.37)
        self.assertAlmostEqual(level[0].a[1], eave, places=2)
        self.assertEqual(len([w for w in home.windows if w.floor == 1]), 2 * (3 + 3))
        for w in home.windows:
            self.assertTrue(0 < w.sill < w.sill + w.height < eave)
            self.assertAlmostEqual(math.hypot(*w.out), 1)
        self.assertAlmostEqual(math.dist(home.doors[0].left, home.doors[0].right), homes.DOOR_M)

    def test_blocks_of_flats_get_a_few_windows_and_never_their_eaves(self):
        flats = [house(k, -300 + 90 * k, 14, 60, 12, building_type="apartments", height_m=16, floors=5) for k in range(6)]
        index, files, report = homes.compile_homes(dict(share=1, flats_share=1), scene(flats))
        self.assertEqual(report["flats"], 6)
        self.assertLessEqual(max(sum(report.get(k, 0) for k in homes.KINDS), 0), 6 * 12)
        self.assertFalse({"string", "icicles", "wash", "frame", "wreath", "halo"} & set(report))

    def test_who_is_left_alone(self):
        for change in (dict(building_type="church"), dict(use="public"), dict(building_type="garage")):
            self.assertEqual(homes.compile_homes(dict(share=1), scene([house(1, 0, 12, **change)]))[1], [])
        model = dict(target="house-1", origin=[0, 0], parts=[])
        modelled = dict(scene([house(1, 0, 12)]), architecture=[model])
        self.assertEqual(homes.compile_homes(dict(share=1), modelled, {"house-1": "manor"})[1], [])
        self.assertEqual(homes.compile_homes(dict(share=1, without=["house-1"]), scene([house(1, 0, 12)]))[1], [])

    def test_a_modelled_house_named_by_its_recipe_uses_its_own_roof_and_panes(self):
        roof = dict(kind="mesh", color="#aa3322", vertices=[[-5, 4, -4], [5, 4, -4], [5, 7, 0], [-5, 7, 0], [5, 4, 4], [-5, 4, 4]],
                    faces=[[0, 2, 1], [0, 3, 2], [3, 5, 4], [3, 4, 2]])
        pane = dict(kind="mesh", color="#334455", illumination="window", vertices=[[1, 1, 4.05], [2, 1, 4.05], [2, 2.4, 4.05], [1, 2.4, 4.05]],
                    faces=[[0, 1, 2], [0, 2, 3]])
        there = dict(scene([house(1, -5, -4, 10, 8)]), architecture=[dict(target="house-1", origin=[0, 0], parts=[roof, pane])])
        home = homes.Town(there, {"house-1": "manor"}).home(0)
        self.assertEqual(sorted(round(e.a[1]) for e in home.edges if e.level), [4, 4])
        self.assertEqual(sum(not e.level for e in home.edges), 4)          # the ridge has a face on either side: no string there
        [window] = home.windows
        self.assertEqual((round(window.sill, 2), round(window.height, 2), [round(v) for v in window.out]), (1, 1.4, [0, 1]))
        self.assertTrue(homes.compile_homes(dict(share=1, recipes=["manor"]), there, {"house-1": "manor"})[1])

    def test_a_hedge_wider_than_the_roof_takes_no_lights(self):
        roof = dict(kind="mesh", color="#aa3322", vertices=[[-5, 4, -4], [5, 4, -4], [5, 7, 0], [-5, 7, 0], [5, 4, 4], [-5, 4, 4]],
                    faces=[[0, 2, 1], [0, 3, 2], [3, 5, 4], [3, 4, 2]])
        hedge = dict(kind="mesh", color="#577840", vertices=[[-20, 2.5, 8], [20, 2.5, 8], [20, 2.5, 20], [-20, 2.5, 20]], faces=[[0, 2, 1], [0, 3, 2]])
        edges = lambda *parts: homes.Town(with_model(list(parts)), {"house-1": "manor"}).home(0).edges  # noqa: E731
        self.assertEqual(edges(roof, dict(hedge, pattern="leaf")), edges(roof))
        self.assertNotEqual(edges(roof, hedge), edges(roof))

    def test_a_wreath_hangs_on_the_door_of_a_model_and_nowhere_else(self):
        def board(x0, x1, low, high, z, color, **more):
            return dict(kind="mesh", color=color, vertices=[[x0, low, z], [x1, low, z], [x1, high, z], [x0, high, z]], faces=[[0, 1, 2], [0, 2, 3]], **more)

        frame, leaf = board(1, 2.2, 0.3, 2.6, 4.05, "#ffffff"), board(1.1, 2.1, 0.3, 2.5, 4.08, "#553322")
        rules = dict(share=1, lavish=0, recipes=["manor"], things=dict(wreath=1))

        def rows(*parts):
            there = dict(scene([house(1, -5, -4, 10, 8)]), architecture=[dict(target="house-1", origin=[0, 0], parts=list(parts))])
            files = homes.compile_homes(rules, there, {"house-1": "manor"})[1]
            return [row for data in files for row in homes.ROW.iter_unpack(data)]

        [wreath] = rows(frame, leaf)
        self.assertEqual(wreath[6], homes.CODE["wreath"])
        self.assertAlmostEqual((wreath[0] + wreath[3]) / 2 * homes.UNIT_M, 1.6, delta=0.03)
        self.assertAlmostEqual(wreath[2] * homes.UNIT_M, 4.17, delta=0.03)
        self.assertEqual(rows(frame), [])                                  # a board without a frame may be anything
        glass = board(1.2, 2.0, 0.4, 2.4, 4.1, "#334455", illumination="window")
        self.assertEqual(rows(frame, leaf, glass), [])                     # the door of a terrace

    def test_the_rail_of_a_balcony_is_read_from_the_model(self):
        for rail, see_through in (("bars", True), ("board", False)):
            [balcony] = model_balconies(dict(parts=balcony_house(rail)))
            front, *sides = balcony.rails
            self.assertAlmostEqual(balcony.floor, 3, delta=0.05)
            self.assertAlmostEqual(front.top, 4.03 if rail == "bars" else 4, delta=0.03)
            self.assertAlmostEqual(math.dist(front.left, front.right), 4, delta=0.1)
            self.assertEqual([round(v) for v in front.out], [0, 1])
            self.assertTrue(front.left[0] < front.right[0])                # seen from the street, which is south of it
            self.assertAlmostEqual(front.left[1], 5.4, delta=0.03)
            self.assertEqual((front.hangs, front.open), (True, see_through))
            self.assertEqual(sorted(round(r.out[0]) for r in sides), [-1, 1] if rail == "bars" else [])
            self.assertTrue(4.2 < balcony.spot[1] < 5.2)

    def test_what_is_no_balcony_gets_no_lights(self):
        found = lambda *a, **k: model_balconies(dict(parts=balcony_house(*a, **k)))  # noqa: E731
        self.assertEqual(found(floor=0.6), [])                             # a terrace
        landing = Model()
        landing.box((0, 3.5, 0), (10, 7, 8), "#dddddd")
        landing.box((0, 1.05, 4.7), (1.5, 2.1, 1.4), "#aaaaaa")
        landing.box((0, 3.1, 5.37), (1.5, 0.06, 0.05), "#222222")
        self.assertEqual(model_balconies(dict(parts=landing.parts)), [])   # the landing of outdoor steps
        self.assertEqual(found(None), [])                                  # a slab without a rail
        roof = Model()
        roof.box((0, 3, 0), (10, 6, 8), "#dddddd")
        for x, z, w, d in ((0, 3.95, 10, 0.1), (0, -3.95, 10, 0.1), (4.95, 0, 0.1, 8), (-4.95, 0, 0.1, 8)):
            roof.box((x, 6.5, z), (w, 1, d), "#888888")
        self.assertEqual(model_balconies(dict(parts=roof.parts)), [])      # the parapet of a flat roof
        shallow = Model()
        shallow.box((0, 3.5, 0), (10, 7, 8), "#dddddd")
        shallow.box((0, 2.9, 4.15), (1.6, 0.2, 0.3), "#aaaaaa")
        shallow.box((0, 4, 4.27), (1.6, 0.06, 0.05), "#222222")
        self.assertEqual(model_balconies(dict(parts=shallow.parts)), [])   # a grille before a window
        glazed = [((0, 4.8, 5.35), (4, 1.6, 0.04))]
        self.assertEqual(found("board", glazed), [])

    def test_flowers_and_partitions_stand_in_the_way(self):
        def read(*extra):
            return model_balconies(dict(parts=balcony_house("board", extra)))

        [low] = read(((0, 3.8, 5.52), (3.6, 0.2, 0.2)))                    # a box of flowers in front of the board
        self.assertFalse(low.rails[0].hangs)
        [half] = read(((1, 4.15, 5.35), (1.9, 0.4, 0.3)))                  # flowers over one half of the rail
        self.assertLess(max(half.rails[0].left[0], half.rails[0].right[0]), 0.05)
        flats = read(((0, 4.3, 4.7), (0.15, 2.6, 1.5)))                    # a partition between two flats
        self.assertEqual([round(math.dist(b.rails[0].left, b.rails[0].right), 1) for b in flats], [1.9, 1.9])
        [post] = read(((0, 4.3, 5.35), (0.15, 2.6, 0.15)))                 # a post in line with the rail
        self.assertEqual(len(post.rails), 2)

    def test_lights_on_a_modelled_balcony_hang_on_its_rail(self):
        rules = dict(share=1, lavish=0, recipes=["manor"], things=dict(balcony=1))
        kinds = set()
        for seed in range(40):
            there = with_model(balcony_house())
            _, files, report = homes.compile_homes(dict(rules, seed=str(seed)), there, {"house-1": "manor"})
            [data] = files
            rows = list(homes.ROW.iter_unpack(data))
            kinds |= {homes.KINDS[row[6]] for row in rows}
            for row in rows:
                self.assertAlmostEqual(row[1] * homes.UNIT_M, 4.03, delta=0.03)
            self.assertAlmostEqual(max(max(row[2], row[5]) for row in rows) * homes.UNIT_M, 5.45, delta=0.04)
            self.assertEqual(report["homes with a lit balcony"], 1)
        # No icicles and no trees where the town leaves them out of its things.
        self.assertEqual(kinds, {"garland", "string", "swags"})
        self.assertFalse(homes.compile_homes(dict(rules, things=dict(eaves=1)), there, {"house-1": "manor"})[2].get("homes with a lit balcony"))

    def test_a_balcony_changes_nothing_else_on_a_home(self):
        there, plain = with_model(balcony_house()), with_model(balcony_house(None))
        things = {**homes.DEFAULTS["things"], "garden-tree": 0, "eaves": 0, "gable": 0, "icicles": 0}
        for seed in range(30):
            rows = [{row for data in homes.compile_homes(dict(share=1, seed=str(seed), recipes=["manor"], things=things), s, {"house-1": "manor"})[1]
                     for row in homes.ROW.iter_unpack(data)} for s in (plain, there)]
            self.assertTrue(rows[0] <= rows[1])

    def test_each_flat_of_a_block_decides_for_itself(self):
        block = Model()
        block.box((0, 8, 0), (60, 16, 12), "#dddddd")
        for floor in range(1, 5):
            for k in range(10):
                x, y = -27 + 6 * k, 3.0 * floor
                block.box((x, y - 0.1, 6.6), (3, 0.2, 1.2), "#aaaaaa")
                block.box((x, y + 0.5, 7.15), (3, 1, 0.08), "#666666")
        block.mesh([(-1, 1, 6.05), (0, 1, 6.05), (0, 2.4, 6.05), (-1, 2.4, 6.05)], [(0, 1, 2), (0, 2, 3)], "#334455")
        block.parts[-1]["illumination"] = "window"
        there = dict(scene([house(1, -30, -6, 60, 12, building_type="apartments", height_m=16, floors=5)]),
                     architecture=[dict(target="house-1", origin=[0, 0], parts=block.parts)])
        self.assertEqual(len(model_balconies(there["architecture"][0])), 40)
        lit = []
        for seed in range(30):
            report = homes.compile_homes(dict(share=1, seed=str(seed), recipes=["manor"]), there, {"house-1": "manor"})[2]
            lit.append(sum(v for k, v in report.items() if k.endswith("on flats") and "tree" not in k))
        self.assertLessEqual(max(lit), homes.MOST_BALCONIES)
        self.assertTrue(3 < sum(lit) / len(lit) < 9)
        self.assertGreater(len(set(lit)), 4)
        without = homes.compile_homes(dict(share=1, recipes=["manor"], without=["house-1"]), there, {"house-1": "manor"})[1]
        self.assertEqual(without, [])

    def test_a_build_keeps_the_homes_until_something_they_stand_on_changes(self):
        with tempfile.TemporaryDirectory() as folder:
            context = SimpleNamespace(build_cache=BuildCache(folder, "town", folder))
            slots, asked = dict(buildings="a", terrain="b"), []
            real = homes.compile_homes
            with mock.patch.object(homes, "compile_homes", lambda *a: asked.append(1) or real(*a)):
                build = lambda spec, slots: built_homes(context, scene(ROW), spec, {}, "The homes", slots)  # noqa: E731
                first = build(dict(share=1), slots)
                self.assertEqual(json.dumps(build(dict(share=1), slots)[0]), json.dumps(first[0]))
                self.assertEqual(build(dict(share=1), slots)[1], first[1])
                self.assertEqual(len(asked), 1)
                build(dict(share=1), dict(slots, terrain="c"))
                build(dict(share=0.5), slots)
                self.assertEqual(len(asked), 3)

    def test_a_neighbourhood_has_rules_of_its_own(self):
        west = [[-450 * METRE, -400 * METRE], [0, -400 * METRE], [0, 400 * METRE], [-450 * METRE, 400 * METRE]]
        index, files, _ = homes.compile_homes(dict(share=1, neighbourhoods=[dict(polygon=west, share=0)]), scene(ROW))
        east = [x for x, *_ in homes.ROW.iter_unpack(files[0])]
        self.assertGreater(min(east), -200)                                # two houses stand across the border

    def test_mistakes_are_named(self):
        for spec, message in [(dict(shares=1), "unknown keys"), (dict(share=2), "between 0 and 1"), (dict(things=dict(rocket=1)), "unknown things"),
                              (dict(palettes=dict(warm=0)), "needs a palette")]:
            with self.assertRaisesRegex(ValueError, message):
                homes.compile_homes(spec, scene(ROW))

    def test_a_group_may_hold_homes_only(self):
        group = {"id": "homes", "from": "12-06", "to": "01-06", "homes": {}}
        [(entry, content, _)] = compile_decorations(dict(version=1, groups=[group]), copy.deepcopy(scene(ROW)))
        self.assertEqual((entry["id"], content["sites"]), ("homes", []))
        json.dumps(content)


if __name__ == "__main__":
    unittest.main()
