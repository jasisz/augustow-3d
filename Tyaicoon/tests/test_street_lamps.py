# SPDX-License-Identifier: GPL-3.0-or-later
"""Street lamps without a register, on fictional streets near the equator (1e-5 degree ~ 1.11 m)."""

import json
import tempfile
import unittest
from pathlib import Path

from harness.context import BuildContext
from harness.street_lamps import Layout, add_street_lamps, compile_lamps, far_points, lamp_types, stand_on_piers

M = 1 / 111132
BBOX = [-0.01, -0.01, 0.01, 0.01]
FLAT = dict(bbox=BBOX, rows=2, columns=2, elevations=[100.0] * 4)
MAIN = (1, dict(highway="tertiary", width="6", lit="yes"), [(-100, 0), (100, 0)])


def geo(points):
    return [(x * M, y * M) for x, y in points]


def square(x0, y0, x1, y1, **properties):
    ring = geo([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)])
    return dict(properties=properties, geometry=dict(type="Polygon", coordinates=[ring]))


def layout(ways=(MAIN,), **areas):
    return Layout(BBOX, [(key, tags, geo(line)) for key, tags, line in ways], **areas)


def study(*lamps, **types):
    sources = dict(walk=dict(name="Field notes", url="https://example.org/walk"))
    return dict(columns=["lon", "lat", "type"], defaults=dict(source="walk", evidence="Observed"), sources=sources,
                types=types, lamps=[[x * M, y * M, kind] for x, y, kind in lamps])  # fmt: skip


def metres(lamp):
    return tuple(round(v / M, 1) for v in lamp["geometry"]["coordinates"])


class StreetLampTests(unittest.TestCase):
    def test_a_lamp_faces_its_street_not_the_nearer_pavement(self):
        pavement = (2, dict(highway="footway"), [(-100, 6), (100, 6)])
        lamps, _ = compile_lamps({}, study((0, 4, "roadway")), layout([MAIN, pavement]), [])
        p = lamps[0]["properties"]
        self.assertEqual((p["way"], p["heads"][0]["bearing"], p["heads"][0]["role"]), (1, 180, "roadway"))
        self.assertEqual(p["streetBearing"], 90)
        self.assertEqual((p["positionEvidence"], p["positionSource"]), ("Observed", "https://example.org/walk"))

    def test_heads_of_a_type_keep_their_heights_and_turns(self):
        post = dict(style="crook", material="black", height_m=7, kelvin=3000, evidence="Observed",
                    heads=[dict(height_m=7), dict(height_m=6, turn=180, role="path")])  # fmt: skip
        lamps, _ = compile_lamps({}, study((0, 4, "old"), old=post), layout(), [])
        self.assertEqual(
            lamps[0]["properties"]["heads"],
            [
                dict(bearing=180, kelvin=3000, role="roadway", mountHeight=7),
                dict(bearing=0, kelvin=3000, role="path", mountHeight=6),
            ],
        )

    def test_a_pole_on_the_drawn_carriageway_moves_to_its_edge(self):
        lamps, _ = compile_lamps({}, study((0, 2, "roadway")), layout(), [])
        self.assertAlmostEqual(metres(lamps[0])[1], 3.5, delta=0.1)
        self.assertEqual(lamps[0]["properties"]["positionMoved"], 1.5)

    def test_no_lamp_in_a_house_or_in_water_but_one_on_a_bridge(self):
        areas = dict(buildings=[square(-60, 3.2, -40, 12)], water=[square(-20, -20, 20, 20)], decks=[square(-20, -5, 20, 5)])
        place = layout(**areas)
        lamps, _ = compile_lamps({}, study((-50, 8, "roadway"), (0, 15, "roadway"), (0, 4, "roadway")), place, [])
        self.assertEqual([metres(f)[1] for f in lamps], [4])
        self.assertEqual((place.report["left_out_building"], place.report["left_out_water"]), (1, 1))

    def test_a_lamp_stands_on_its_pier_or_comes_ashore(self):
        areas = dict(water=[square(-90, 20, 90, 90)], piers=[square(-2, 20, 2, 60)])
        place = layout(**areas)
        lamps, _ = compile_lamps({}, study((0, 50, "path"), (3, 40, "path"), (50, 22, "path"), (50, 60, "path")), place, [])
        got = [metres(f) for f in lamps]
        self.assertEqual(got, [(0, 50), (1.8, 40), (50, 19.6)])
        self.assertEqual(place.report["left_out_water"], 1)

    def test_a_lamp_on_a_pier_stands_on_its_deck(self):
        pier = square(-2, 20, 2, 60, water_level_m=102, floating=False)
        place = layout(piers=[pier])
        lamps, _ = compile_lamps({}, study((0, 50, "path"), (30, 50, "path")), place, [])
        stand_on_piers(lamps, [pier], place, FLAT)
        self.assertEqual([f["properties"].get("standing_m") for f in lamps], [2.52, None])

    def test_a_lamp_in_the_list_replaces_the_mapped_one(self):
        mapped = [(7, geo([(1, 5)])[0], {}), (8, geo([(50, 5)])[0], {"light:direction": "170;350", "height": "11 m"})]
        lamps, counts = compile_lamps({}, study((0, 4, "roadway")), layout(), mapped)
        self.assertEqual([f["id"] for f in lamps], ["lamp-0", "osm-lamp-8"])
        self.assertEqual(counts, dict(reviewed=1, mapped=1, rows=0))
        p = lamps[1]["properties"]
        self.assertEqual([h["bearing"] for h in p["heads"]], [170, 350])
        self.assertEqual((p["height"], p["heightEvidence"], p["bearingEvidence"]), (11, "Observed", "Observed"))

    def test_rows_only_along_lit_streets_and_not_beside_a_known_lamp(self):
        dark = (3, dict(highway="tertiary", lit="no"), [(-100, 60), (100, 60)])
        unknown = (4, dict(highway="tertiary"), [(-100, -60), (100, -60)])
        rows = dict(tertiary=dict(spacing_m=50, side="right"))
        lamps, counts = compile_lamps(dict(rows=rows), study((-75, 4, "roadway")), layout([MAIN, dark, unknown]), [])
        self.assertEqual(counts["rows"], 3)
        rowed = [f for f in lamps if f["id"].startswith("estimated-lamp-1-")]
        self.assertEqual([metres(f) for f in rowed], [(-25, -3.8), (25, -3.8), (75, -3.8)])
        self.assertEqual({f["properties"]["positionEvidence"] for f in rowed}, {"Estimated"})
        self.assertEqual({f["properties"]["heads"][0]["bearing"] for f in rowed}, {0})

    def test_mistakes_in_the_study_are_named(self):
        with self.assertRaisesRegex(ValueError, "unknown style"):
            lamp_types(dict(odd=dict(style="candle")))
        with self.assertRaisesRegex(ValueError, "unknown type"):
            compile_lamps({}, study((0, 4, "none")), layout(), [])
        with self.assertRaisesRegex(ValueError, "not a street class"):
            compile_lamps(dict(rows=dict(river=dict(spacing_m=30))), {}, layout(), [])

    def test_an_area_without_the_setting_is_untouched(self):
        slots = {}
        with tempfile.TemporaryDirectory() as folder:
            add_street_lamps(BuildContext(dict(bbox=BBOX, _directory=folder), Path(folder), True), slots)
        self.assertEqual(slots, {})

    def test_mapped_lamps_reach_the_scene_with_the_setting_alone(self):
        osm = """<osm><node id="1" lon="-0.001" lat="0"/><node id="2" lon="0.001" lat="0"/>
          <node id="3" lon="0" lat="0.00005"><tag k="highway" v="street_lamp"/></node>
          <way id="9"><nd ref="1"/><nd ref="2"/><tag k="highway" v="residential"/></way></osm>"""
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "town.osm").write_text(osm)
            config = dict(bbox=BBOX, _directory=folder, osm_file="town.osm", street_lamps=True)
            slots = dict(geography=dict(features=[]), buildings=dict(features=[]), metrics={}, sources=[], terrain=FLAT)
            add_street_lamps(BuildContext(config, Path(folder), True), slots)
        lamp = slots["street_lighting"]["features"][0]
        self.assertEqual((lamp["id"], lamp["properties"]["heads"][0]["bearing"]), ("osm-lamp-3", 180))
        self.assertEqual(slots["metrics"]["street_lighting"]["mapped"], 1)
        points = far_points(dict(bbox=BBOX, terrain=FLAT, **{k: slots[k] for k in ("street_lighting",)}))
        self.assertEqual(points["points"], [0, 32, -22, 3000])
        json.dumps(points)


if __name__ == "__main__":
    unittest.main()
