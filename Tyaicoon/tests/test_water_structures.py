# SPDX-License-Identifier: GPL-3.0-or-later
"""Fictional 90 m crossing and timber landings, with a tile boundary through the river."""

import json
from xml.etree import ElementTree as ET

from test_cli import CityCommands

from harness.city_facts import Scene, pier_facts, thing_kind
from harness.context import ROOT
from harness.footprint_geometry import projection
from harness.validation import validate_scene
from harness.water_structures import attach_water_structures


def crossing(folder, timber=False):
    config = json.loads((ROOT / "examples/orchard/area.json").read_text())
    config.update(id="crossing", title="River crossing fixture", facts=True)
    _, to_lonlat = projection(config["bbox"])
    osm = ET.Element("osm", version="0.6")
    nodes = {}

    def way(identifier, points, **tags):
        element = ET.SubElement(osm, "way", id=str(identifier))
        for xy in points:
            if xy not in nodes:
                nodes[xy] = str(len(nodes) + 1)
                lon, lat = to_lonlat(*xy)
                ET.SubElement(osm, "node", id=nodes[xy], lon=str(lon), lat=str(lat))
            ET.SubElement(element, "nd", ref=nodes[xy])
        for key, value in tags.items():
            ET.SubElement(element, "tag", k=key, v=value)

    def rect(x0, y0, x1, y1):
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]

    way(10, rect(-45, -80, 45, 80), natural="water", water="river")
    way(11, rect(-52, -7, 52, 5), man_made="bridge", layer="1")
    road = dict(highway="tertiary", surface="sett", width="6")
    material = {"bridge:material": "wood"} if timber else {}
    way(12, [(-52, 0), (52, 0)], bridge="yes", layer="1", **road, **material)
    way(13, [(-90, -2), (-52, 0)], **road)
    way(14, [(52, 0), (90, 2)], **road)
    way(15, [(52, 4), (-52, 4)], highway="footway", bridge="yes", layer="1", surface="asphalt")
    way(16, [(-52, -6), (52, -6)], highway="footway", bridge="yes", layer="1", surface="paving_stones")
    way(17, [(52, 4), (90, 6)], highway="footway")
    way(18, rect(64, 15, 72, 26), building="house")
    way(20, [(-43, 21), (-14, 21), (-14, 26)], highway="footway", man_made="pier", surface="wood")
    way(21, [(47, -23), (25, -23)], man_made="pier", floating="yes", width="3.2 m", name="East landing")
    way(22, rect(-45, -36, -22, -30), man_made="pier", area="yes", floating="no", surface="wood")
    way(23, [(45, 34), (31, 34)], man_made="pier", width="nan")
    way(24, [(200, 30), (300, 30)], man_made="pier")
    way(25, [(2, 45), (2, 45)], man_made="pier")
    if timber:
        way(30, [(-52, 60), (52, 60)], bridge="yes", material="wood", **{"bridge:structure": "strut_frame"}, **road)
        way(31, [(52, 60), (90, 60)], material="wood", **road)
        steel = {"bridge:material": "steel", "material": "wood"}
        way(32, [(-52, -60), (52, -60)], bridge="yes", **steel, **road)
        way(33, [(-52, 70), (52, 70)], highway="footway", bridge="yes", material="wood")
        way(34, rect(-52, -53, 52, -47), man_made="bridge", material="wood")
        way(35, [(-52, -50), (52, -50)], bridge="yes", **road)
    (folder / "district.osm").write_bytes(ET.tostring(osm))
    path = folder / "area.json"
    path.write_text(json.dumps(config))
    return path


class WaterStructures(CityCommands):
    def test_timber_road_bridge_tags_reach_the_render_tile(self):
        profile = crossing(self.root, timber=True)
        self.build(profile, "--tiles", "--preview")
        plain, tiles = self.output / "crossing", self.output / "crossing-tiles"
        self.cli("verify", tiles, "--against", plain)
        scene = json.loads((plain / "scene.json").read_text())
        features = {f["properties"]["osmId"]: f for f in scene["geography"]["features"]}
        manifest = json.loads((tiles / "scene.json").read_text())
        packed = {
            f["id"]: f["properties"]
            for tile in manifest["tiles"]
            for f in json.loads((tiles / tile["file"]).read_text())["geography"]
        }
        for key in (11, 12, 30, 34, 35):
            self.assertEqual(packed[features[key]["id"]]["bridge_material"], "wood")
        self.assertEqual(packed[features[30]["id"]]["bridge_frame"], "struts")
        for key in (11, 12, 32, 34, 35):
            self.assertNotIn("bridge_frame", packed[features[key]["id"]])
        self.assertIn("water_spans", packed[features[30]["id"]])
        self.assertEqual(features[12]["properties"]["surface"], "sett")
        for key in (13, 15, 31, 32, 33):
            self.assertNotIn("bridge_material", packed[features[key]["id"]])
        self.assertNotIn('fill="#b7bab8"', (plain / "preview.svg").read_text())

    def test_import_tiles_facts_and_warm_build(self):
        profile = crossing(self.root)
        self.build(profile, "--tiles", "--preview")
        plain, tiles = self.output / "crossing", self.output / "crossing-tiles"
        svg = (plain / "preview.svg").read_text()
        self.assertIn("#b88d61", svg)
        self.assertIn("#b7bab8", svg)
        data = (plain / "scene.json").read_bytes()
        scene = json.loads(data)
        self.cli("verify", tiles, "--against", plain)
        self.build(profile, "--tiles", "--offline")
        self.assertEqual((plain / "scene.json").read_bytes(), data)
        self.assertEqual(json.loads((plain / "stages.json").read_text())["runs"], 0)

        self.assertEqual(scene["metrics"]["geography"]["vectorCounts"]["pier"], 4)
        features = {f["properties"]["osmId"]: f for f in scene["geography"]["features"]}
        props = {k: f["properties"] for k, f in features.items()}
        self.assertEqual([props[i]["width"] for i in (20, 21, 23)], [1.8, 3.2, 1.8])
        self.assertTrue(props[21]["floating"])
        self.assertFalse(props[22]["floating"])
        self.assertEqual(features[22]["geometry"]["type"], "Polygon")
        self.assertEqual(props[20]["water_level_m"], 0.22)
        self.assertEqual(len(props[20]["shore_join"]), 2)
        self.assertEqual(sum(f["properties"]["osmId"] == 20 for f in scene["geography"]["features"]), 1)

        deck = features[11]["id"]
        self.assertEqual(props[11]["deck_sides_m"], [5, 7])
        [[start, end]] = props[11]["water_spans"]
        self.assertAlmostEqual((end - start) * 104, 90, places=4)
        self.assertEqual([props[i]["deck_outline_id"] for i in (12, 15, 16)], [deck] * 3)
        self.assertEqual([props[i]["deck_side"] for i in (15, 16)], ["left", "right"])
        self.assertEqual(props[13]["end_deck_join"]["target"], deck)
        self.assertEqual(props[14]["start_deck_join"]["target"], deck)
        self.assertEqual(props[17]["start_deck_join"]["rise_m"], 0.12)

        manifest = json.loads((tiles / "scene.json").read_text())
        renders = [json.loads((tiles / t["file"]).read_text()) for t in manifest["tiles"]]
        group = {features[i]["id"] for i in range(11, 18)}
        self.assertEqual(sum(group <= {f["id"] for f in r["geography"]} for r in renders), 1)
        packed = {f["id"]: f["properties"] for r in renders for f in r["geography"]}
        for k, fields in [
            (11, ["deck_sides_m", "water_spans", "water_level_m"]),
            (15, ["deck_side"]),
            (20, ["width", "surface", "water_level_m", "shore_join"]),
            (21, ["floating"]),
        ]:
            for field in fields:
                self.assertEqual(packed[features[k]["id"]][field], props[k][field])

        catalog = Scene(tiles, None, None)
        self.assertEqual(len(catalog.piers), 4)
        key = features[21]["id"]
        self.assertEqual(thing_kind(key, {}), "pier")
        cell = ",".join(map(str, catalog.ids[key]))
        directory = tiles / "facts"
        entry = json.loads((directory / "manifest.json").read_text())["tiles"][cell]
        facts = json.loads((directory / entry["file"]).read_text())["things"][key]
        self.assertEqual(facts["width_m"]["value"], 3.2)
        self.assertEqual(facts["name"]["value"], "East landing")
        self.assertTrue(facts["floating"]["value"])

    def test_channels_leave_dry_spans_and_reviewed_decks_alone(self):
        bounds = [-0.002, -0.001, 0.002, 0.001]
        _, at = projection(bounds)

        def line(fid, x0, y0, x1, y1, **props):
            return dict(
                id=fid,
                properties=props,
                geometry=dict(type="LineString", coordinates=[at(x0, y0), at(x1, y1)]),
            )

        water = dict(
            features=[
                line(str(x), x, -20, x, 20, role="channel", width_m=10, underground=x == 0)
                for x in (-30, 0, 30)
            ]
        )
        road = dict(kind="bridge", structure="centerline", highway="secondary", width=6)
        crossing = line("road", -50, 0, 50, 0, **road)
        dry = line("dry", -50, 25, 50, 25, **road)
        reviewed = line("reviewed", -50, 10, 50, 10, **road, standalone_deck=True)
        attach_water_structures([crossing, dry, reviewed], water, bounds)
        self.assertEqual(crossing["properties"]["water_spans"], [[0.15, 0.25], [0.75, 0.85]])
        self.assertNotIn("water_spans", dry["properties"])
        self.assertNotIn("water_spans", reviewed["properties"])

    def test_validation_and_estimates(self):
        props = dict(kind="pier", width=1.8, widthStatus="estimated")
        feature = dict(
            id="landing", properties=props, geometry=dict(type="LineString", coordinates=[[0, 0], [1, 0]])
        )
        scene = dict(version=1, geography=dict(features=[feature]))
        validate_scene(scene)
        width = pier_facts(props, "Observed", "osm", "2026-01-01")["width_m"]
        self.assertEqual(width["status"], "Estimated")
        self.assertTrue(width["method"])
        for bad in [
            dict(width=0),
            dict(width=True),
            dict(floating="no"),
            dict(shore_join=[[1, 2]]),
            dict(water_level_m="high"),
            dict(kind="bridge", water_spans=[[0.8, 0.1]]),
        ]:
            feature["properties"] = props | bad
            with self.assertRaises(ValueError):
                validate_scene(scene)
        feature.update(geometry=dict(type="Point", coordinates=[0, 0]), properties=props)
        with self.assertRaises(ValueError):
            validate_scene(scene)
