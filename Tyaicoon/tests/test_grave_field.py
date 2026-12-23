# SPDX-License-Identifier: GPL-3.0-or-later
"""Fictional burial grounds in local metres and in a small OSM extract."""

import json
import math
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from shapely.affinity import rotate, translate
from shapely.geometry import LineString, Point, Polygon, box, mapping

from harness.architecture import Model, compile_architecture
from harness.build_cache import BuildCache
from harness.geo import LocalFrame
from harness.geography_osm import build_vectors
from harness.landmark_monument import grave_field


def field(params=None, **changes):
    frame = dict(id="osm-way-23-memorial-0", ring=list(box(-40, -20, 40, 20).exterior.coords), params=params)
    model = Model()
    grave_field(model, dict(frame, **changes))
    return model.parts


def placements(groups):
    return [row for group in groups for row in group["placements"]]


def plots(groups):
    for group in groups:
        # A family lid spans both places. Open plots have a kerb, or just an iron cross.
        width = 2.12 if any(p.get("size", [0])[0] > 1.5 for p in group["parts"]) else 1
        for x, z, yaw, sx, _, sz, _ in group["placements"]:
            a, b = width * sx / 2, 1.1 * sz
            yield translate(rotate(box(-a, -b, a, b), -yaw, use_radians=True), x, z)


class GraveFieldTests(unittest.TestCase):
    def test_seed_and_spacing(self):
        groups = field()
        self.assertEqual(groups, field())
        self.assertNotEqual(groups, field(id="other"))
        self.assertGreater(len(placements(groups)), 200)
        self.assertLess(len(groups), 16)
        self.assertTrue(any(g.area > 4 for g in plots(groups)))
        self.assertTrue(any(p["kind"] == "cylinder" and p["height"] < 0.1 for g in groups for p in g["parts"]))
        self.assertEqual(field(dict(fill=0)), [])
        self.assertEqual(field(dict(margin_m=21)), [])
        self.assertEqual(field(dict(aisle_every=1)), [])
        self.assertGreater(len(placements(field(dict(spacing_m=1.8)))), len(placements(field(dict(spacing_m=3.0)))))
        with self.assertRaisesRegex(ValueError, "style"):
            field(dict(style="unknown"))

    def test_alignment_and_whole_plot_clearance(self):
        path = LineString([(0, -30), (0, 30)])
        road = LineString([(-15, -12), (12, -9)])
        chapel, tree = box(12, -11, 19, 7), Point(-24, 5)
        # A perimeter footway can touch the original boundary but miss the inset entirely.
        perimeter = LineString([(-40, -20), (40, -20)])
        obstacles = [(perimeter, 1.5), (path, 1.5), (road, 2.5), (chapel, 0.6), (tree, 0.85)]
        hole = box(-35, -10, -27, -2)
        frame = dict(obstacles=[(mapping(g), r) for g, r in obstacles], courtyards=[list(hole.exterior.coords)])
        groups = field(dict(fill=1), **frame)
        self.assertGreater(len(placements(groups)), 250)
        for plot in plots(groups):
            self.assertTrue(box(-38, -18, 38, 18).covers(plot))
            self.assertGreaterEqual(plot.distance(hole), 2)
            for geom, radius in obstacles:
                self.assertGreaterEqual(plot.distance(geom), radius - 0.002)
        self.assertTrue(all(abs(math.cos(row[2])) < 0.05 for row in placements(groups)))
        manual = field(dict(yaw_deg=30), **frame)
        self.assertTrue(all(abs(row[2] - math.pi / 6) < 0.05 for row in placements(manual)))
        self.assertTrue(all(abs(math.sin(row[2])) < 0.05 for row in placements(field())))

    def test_split_inset_and_cross_controls(self):
        outline = box(0, 0, 14, 14).union(box(20, 0, 34, 14)).union(box(12, 6, 22, 8))
        groups = field(dict(crosses=1, cross_color="#412211", colors=["#abcdef"], aisle_every=0),
                       ring=list(outline.exterior.coords))
        self.assertEqual({row[0] > 17 for row in placements(groups)}, {True, False})
        for group in groups:
            self.assertEqual({p["color"] for p in group["parts"]}, {"#412211", "#abcdef"})
            self.assertEqual(len([p for p in group["parts"] if p["color"] == "#412211"]), 2)

    def test_old_grass_and_iron_crosses(self):
        def count(groups, predicate):
            return sum(len(g["placements"]) for g in groups if any(predicate(p) for p in g["parts"]))

        old, modern = field(dict(style="old")), field()
        lid = lambda p: p["kind"] == "box" and p["size"][0] > 0.8 and p["size"][2] > 2
        iron = lambda p: p["kind"] == "box" and p["size"][0] < 0.06 and p["size"][1] > 1
        self.assertLess(count(old, lid), count(modern, lid) / 3)
        self.assertGreater(count(old, iron), 50)
        self.assertEqual(count(modern, iron), 0)

    def test_matzevot(self):
        groups = field(dict(style="jewish", crosses=1))
        leans = [row[-1] for row in placements(groups)]
        self.assertIn(0, leans)
        self.assertTrue(any(leans))
        for group in groups:
            stone, = group["parts"]
            self.assertEqual(stone["kind"], "mesh")
            top = max(y for _, y, _ in stone["vertices"])
            self.assertTrue(all(0.8 <= top * row[4] <= 1.6 for row in group["placements"]))
            self.assertLess(max(abs(x) for x, _, _ in stone["vertices"]), 0.35)

    def test_automatic_catalogue_and_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            frame = LocalFrame((0, 0))
            xml = ['<osm>']
            for i, (x, z) in enumerate([(-40, -20), (-40, 20), (0, 20), (0, -20), (40, 20), (40, -20),
                                         (10, -5), (20, -5), (20, 5), (10, 5), (-20, -20), (-20, 20)]):
                lon, lat = frame.unproject(x, z)
                xml.append(f'<node id="{i}" lon="{lon}" lat="{lat}"/>')
            for i, refs, tags in [(1, [0, 1, 2, 3, 0], {"amenity": "grave_yard"}),
                                  (2, [3, 2, 4, 5, 3], {"landuse": "cemetery"}),
                                  (3, [6, 7, 8, 9, 6], {}), (4, [10, 11], {"highway": "footway"})]:
                xml.append(f'<way id="{i}">')
                xml.extend(f'<nd ref="{ref}"/>' for ref in refs)
                xml.extend(f'<tag k="{k}" v="{v}"/>' for k, v in tags.items())
                xml.append('</way>')
            xml.append('''<relation id="5"><member type="way" ref="2" role="outer"/>
                <member type="way" ref="3" role="inner"/><tag k="type" v="multipolygon"/>
                <tag k="landuse" v="cemetery"/><tag k="religion" v="jewish"/></relation></osm>''')
            (folder / "test.osm").write_text("".join(xml))
            config = dict(osm_file="test.osm", source=dict(status="Synthetic"), grave_field=dict(style="old"))
            ctx = SimpleNamespace(config=config, bbox=[-0.001, -0.001, 0.001, 0.001],
                                  reference=folder.joinpath,
                                  build_cache=BuildCache(folder / "cache", "area", folder / "out"))
            geography, _ = build_vectors(ctx)
            buildings = dict(features=[])
            tree = dict(id="tree", properties={}, geometry=mapping(Point(frame.unproject(-30, 0))))

            def compile_with(trees):
                return compile_architecture(ctx, buildings, geography, vegetation=dict(features=trees))

            first = compile_with([])
            self.assertEqual(first, compile_with([]))
            self.assertEqual({m["target"] for m in first}, {"osm-way-1-memorial-0", "osm-relation-5-memorial-0"})
            jewish = next(m for m in first if "relation" in m["target"])
            self.assertTrue(all(len(g["parts"]) == 1 and g["parts"][0]["kind"] == "mesh" for g in jewish["parts"]))
            config.update(architecture_file="catalogue.json", memorial_ways=["1"])
            (folder / "catalogue.json").write_text(json.dumps([dict(target="osm-way-1-memorial-0",
                recipe="grave_field", params=dict(fill=1, crosses=0), evidence="Synthetic", sources=[])]))
            geography, _ = build_vectors(ctx)
            explicit = compile_with([])
            self.assertEqual(len(explicit), 2)
            self.assertNotEqual(explicit, compile_with([tree]))
            buildings["features"].append(dict(id="chapel", properties={}, geometry=mapping(
                Polygon([frame.unproject(x, z) for x, z in box(-15, -10, -5, 10).exterior.coords]))))
            model, _ = compile_with([tree])
            self.assertEqual(model["evidence"], "Synthetic")
            for plot in plots(model["parts"]):
                self.assertGreaterEqual(plot.distance(LineString([(0, -20), (0, 20)])), 1.5)
                self.assertGreaterEqual(plot.distance(Point(-10, 0)), 0.84)
                self.assertFalse(plot.intersects(box(5, -10, 15, 10)))
            config["memorial_ways"].append("2")
            geography, _ = build_vectors(ctx)
            member = [f for f in geography["features"] if f["properties"].get("religion") == "jewish"]
            self.assertEqual([f["id"] for f in member], ["osm-way-2-memorial-0"])
            self.assertEqual(len(member[0]["geometry"]["coordinates"]), 2)

    def test_authored_point_monument_and_nonreligious_site(self):
        frame = LocalFrame((0, 0))
        ring = [frame.unproject(x, z) for x, z in box(-20, -20, 20, 20).exterior.coords]
        site = dict(id="field", properties=dict(kind="memorial", structure="cemetery", religion="none"),
                    geometry=mapping(Polygon(ring)))
        marker = dict(id="marker", properties=dict(kind="memorial"), geometry=mapping(Point(0, 0)))
        markers = [dict(shape="box", at_m=[x, z], size_m=[1, 1], from_m=0, to_m=1, color="#ffffff")
                   for x in (-5, 5) for z in (-5, 5)]
        specs = [
            dict(target="field", recipe="grave_field", params=dict(fill=1, cross_color="#000001"),
                 evidence="Synthetic", sources=[]),
            dict(target="marker", recipe="stacked_shapes", params=dict(parts=markers), evidence="Synthetic", sources=[]),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "catalogue.json"
            path.write_text(json.dumps(specs))
            ctx = SimpleNamespace(config=dict(architecture_file=path.name), reference=path.parent.joinpath,
                                  bbox=[-0.001, -0.001, 0.001, 0.001])
            models = compile_architecture(ctx, dict(features=[]), dict(features=[site, marker]))
        groups = next(m["parts"] for m in models if m["target"] == "field")
        self.assertGreater(len(placements(groups)), 100)
        self.assertTrue(all(plot.disjoint(box(-5, -5, 5, 5)) for plot in plots(groups)))
        self.assertFalse(any(p["color"] == "#000001" for g in groups for p in g["parts"]))
