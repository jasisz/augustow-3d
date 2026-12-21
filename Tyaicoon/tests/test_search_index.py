# SPDX-License-Identifier: GPL-3.0-or-later
import json
import shutil
import unittest
from xml.etree import ElementTree

from test_cli import CityCommands

from harness.context import ROOT
from harness.search_index import check_profile, compile_index

PROFILE = dict(
    version=1, kinds=[["worship", "^Church"], ["school", "^School"]], skip=["^Service lane"],
    words={"str": "street"}, rename={"Mere": "Lake Mere"}, featured=["Church", "Quay"],
    places=[dict(name="Harbour office", kind="office", building="b-gone"),
            dict(name="Old bridge", kind="bridge", lon=.005, lat=.002, only=["other"]),
            dict(name="Quay", kind="district", lon=.005, lat=.002)],
)


def feature(key, geometry, **properties):
    return dict(type="Feature", id=key, geometry=geometry, properties=properties)


def house(way, x, y, **properties):
    d = .00005
    ring = [[x - d, y - d], [x + d, y - d], [x + d, y + d], [x - d, y + d], [x - d, y - d]]
    return feature(f"building-osm-way-{way}", dict(type="Polygon", coordinates=[ring]), height_m=8, **properties)


def way(key, **tags):
    element = ElementTree.Element("way", id=str(key))
    for k, v in tags.items():
        ElementTree.SubElement(element, "tag", k=k.replace("__", ":"), v=v)
    return element


def road(key, name, *points):
    return feature(key, dict(type="LineString", coordinates=points), kind="road", name=name)


class SearchIndex(unittest.TestCase):
    def setUp(self):
        self.scene = dict(
            bbox=[0, 0, .01, .01],
            architecture=[dict(target="building-osm-way-1", name="Church of Saint Ann, Mill Street 1")],
            buildings=dict(features=[
                house(1, .002, .0052, name="Parish hall"), house(2, .004, .0048, name="Corner Shop Ltd"),
                house(3, .006, .0052), house(4, .0052, .008, name="School 1")]),
            geography=dict(features=[
                road("r1", "Mill Street", [.001, .005], [.009, .005]), road("r2", "Rope Walk (now New Street)", [.005, .006], [.005, .009]),
                road("r3", "Service lane 4", [.001, .001], [.002, .001]),
                feature("w1", dict(type="Polygon", coordinates=[[[.007, .001], [.009, .001], [.009, .003], [.007, .003], [.007, .001]]]),
                        kind="water", name="Mere", waterType="lake")]),
        )
        self.ways = {k: way(k, **t) for k, t in {
            "1": dict(addr__housenumber="1", addr__street="Mill Str"), "2": dict(addr__housenumber="2;4", addr__street="Mill Street"),
            "3": dict(addr__housenumber="3", addr__street="Mill Street"), "4": dict(addr__housenumber="5", addr__street="New Street"),
            "9": dict(addr__housenumber="99", addr__street="Mill Street"),
        }.items()}

    def compile(self, **more):
        nodes = [({"addr:housenumber": "3a", "addr:street": "Mill Street"}, (.006, .00524)),
                 ({"addr:housenumber": "77", "addr:street": "Mill Street"}, (.001, .009))]
        return compile_index(self.scene, PROFILE, "port", more.get("fronts"), (nodes, self.ways, {}))

    def test_only_houses_of_the_scene_and_a_view_from_their_street(self):
        data, missing = self.compile(fronts={"building-osm-way-3": [.0062, .0052]})
        rows = {row[0]: row for row in data["streets"]}
        houses = {h.split(",")[0]: list(map(int, h.split(",")[1:])) for h in rows["Mill Street"][-1].split(";")}
        self.assertEqual(list(houses), ["1", "2", "3", "3A", "4"])  # 77 and 99 have no building here
        self.assertEqual(houses["1"][3], 0)  # north of the street: the camera looks north
        self.assertEqual(houses["2"][3], 180)
        self.assertEqual(houses["3"][3], 270)  # its modelled front faces east
        self.assertEqual(rows["New Street"][2], "Rope Walk")
        self.assertEqual(rows["New Street"][6], 0)
        self.assertGreater(rows["Rope Walk (now New Street)"][6], 0)
        self.assertNotIn("Service lane 4", rows)
        self.assertEqual(missing, 1)

    def test_names_by_kind_without_shops(self):
        data, _ = self.compile()
        self.assertEqual({(row[0], row[1]) for row in data["places"]}, {
            ("Church of Saint Ann", "worship"), ("School 1", "school"), ("Lake Mere", "lake"), ("Quay", "district")})
        self.assertEqual(data["featured"], ["Church of Saint Ann", "Quay"])

    def test_cemetery_search_uses_a_near_view(self):
        site = self.scene["geography"]["features"][-1]
        site["properties"] = dict(kind="memorial", structure="cemetery", name="Hill Cemetery")
        data, _ = self.compile()
        row = next(r for r in data["places"] if r[0] == "Hill Cemetery")
        self.assertEqual(row[1], "cemetery")
        self.assertLess(row[4], 300)

    def test_profile_mistakes_are_reported(self):
        for change in (dict(version=2), dict(kind=[]), dict(kinds=[["shop", "x"]]), dict(places=[dict(name="x", kind="park")])):
            with self.assertRaises(ValueError):
                check_profile(dict(PROFILE, **change))


class SearchBuild(CityCommands):
    def test_the_index_is_built_verified_and_packaged(self):
        project = self.root / "study"
        shutil.copytree(ROOT / "examples" / "orchard", project)
        config = json.loads((project / "area.json").read_text())
        config.update(search_file="search.json", page_title="Orchard in 3D")
        (project / "area.json").write_text(json.dumps(config))
        (project / "search.json").write_text(json.dumps(dict(version=1, kinds=[["school", "School"]])))
        self.assertIn("Search:", self.build(project / "area.json", "--tiles"))
        tiles = self.output / "orchard-tiles"
        scene = json.loads((tiles / "scene.json").read_text())
        self.assertEqual(scene["page_title"], "Orchard in 3D")
        data = json.loads((tiles / scene["search"]["file"]).read_text())
        self.assertIn("school", [row[1] for row in data["places"]])
        self.cli("package", tiles, "--out", self.root / "site")
        self.assertTrue((self.root / "site" / "generated" / "orchard-tiles" / scene["search"]["file"]).is_file())
        (tiles / scene["search"]["file"]).write_text("{}")
        self.assertIn("Checksum mismatch", self.cli("verify", tiles, success=False))


if __name__ == "__main__":
    unittest.main()
