# SPDX-License-Identifier: GPL-3.0-or-later
"""Binary tiles (harness/tile_binary.py) and trimmed parcels (harness/parcel_trim.py)."""

import copy
import hashlib
import json
import math
import random
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
from shapely.geometry import box, shape

sys.path.insert(0, str(Path(__file__).parent))
from test_cli import CityCommands

from harness import parcel_trim, tile_binary, tile_packs
from harness.context import ROOT
from harness.package import runtime_files
from harness.scene_tiles import Frame, load_bundle, reassemble, store
from harness.validation import validate_scene, verify

FIXTURES = ROOT / "game" / "tests" / "fixtures"


def point(lon, lat):
    return dict(type="Point", coordinates=[lon, lat])


def feature(identifier, geometry, order=0, **properties):
    return dict(type="Feature", id=identifier, order=order, geometry=geometry, properties=properties)


def box_mesh(x, y, z, a, b, c, turn=0.3, **more):
    """A rotated box as six quads with their own vertices, at 0.1 mm."""
    s, t = math.sin(turn), math.cos(turn)
    corner = lambda i, j, k: [round(x + t * a * i - s * c * k, 4), round(y + b * j, 4), round(z + s * a * i + t * c * k, 4)]
    quads = [
        [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], [(1, 0, 1), (0, 0, 1), (0, 1, 1), (1, 1, 1)],
        [(0, 0, 1), (0, 0, 0), (0, 1, 0), (0, 1, 1)], [(1, 0, 0), (1, 0, 1), (1, 1, 1), (1, 1, 0)],
        [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)], [(0, 0, 1), (1, 0, 1), (1, 0, 0), (0, 0, 0)],
    ]
    vertices = [corner(*v) for quad in quads for v in quad]
    faces = [f for q in range(0, 24, 4) for f in ([q, q + 1, q + 2], [q, q + 2, q + 3])]
    return dict(kind="mesh", color="#ecd8a4", vertices=vertices, faces=faces, **more)


def sample_tile():
    """A small tile with one of everything the format treats on its own."""
    lon, lat = 22.98, 53.84
    square = [lon, lat, lon + 0.0019, lat + 0.0011]
    pane = box_mesh(2, 1, 0, 0.8, 1.2, 0.05, illumination="window")
    pane["samples"] = [[2.4, 1.6, 0.0]] * 12 + [[2.5, 1.6, 0.025]] * 12
    # A pentagon and a triangle as fans, then a shared-vertex strip that is no fan.
    fan = dict(kind="mesh", color="#fff", pattern="timber",
               vertices=[[0, 0, 0], [2, 0, 0], [2.5, 1.0001, 0], [1, 2, 0], [-0.5, 1, 0], [0, 0, 1], [1, 0, 1], [0, 1, 1]],
               faces=[[0, 1, 2], [0, 2, 3], [0, 3, 4], [5, 6, 7]])
    strip = dict(kind="mesh", color="#fff", vertices=[[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 2, 0.5]],
                 faces=[[0, 1, 2], [2, 3, 0], [3, 2, 4]])
    unfit = dict(kind="mesh", color="#fff", vertices=[[0, 0, 0], [1, 0, 0], [1, 1, 0]], faces=[[0, 1, 9]])
    architecture = [
        dict(target="house", origin=[lon + 0.0005, lat + 0.0005],
             parts=[box_mesh(0, 0, 0, 10, 3, 8), dict(kind="box", size=[1, 2, 3], center=[0, 1, 0], color="#000"), pane, fan, strip, unfit]),
        dict(target="fence", origin=[lon, lat],
             parts=[dict(kind="instances", placements=[[0, 0, 0, 1, 1, 1, 0], [3, 40, 0, 1, 1, 1, 0]], parts=[box_mesh(0, 0, 0, 1, 1, 0.1)])]),
        dict(target="empty", origin=[lon, lat], parts=[]),
    ]
    trees = [
        feature(f"survey-tree-{round(x * 1e6)}-{round(y * 1e6)}", point(x, y), order, kind="tree", form="broadleaf",
                height_m=h, crown_diameter_m=4.6, trunk_diameter_m=0.204)
        for x, y, order, h in ((22.980476, 53.840174, 40, 8.2), (22.980513, 53.840606, 41, 12.25), (22.9811, 53.8407, 60, 9.0))
    ] + [feature("osm-node-1", point(22.9812345, 53.8401234), 61, kind="tree", leaf_type="needle")]
    ring = [[lon, lat], [lon + 0.0021, lat], [lon + 0.0021, lat + 0.0012], [lon, lat + 0.0012], [lon, lat]]
    hole = [[lon + 0.0005, lat + 0.0005], [lon + 0.0006, lat + 0.0005], [lon + 0.0006, lat + 0.0006], [lon + 0.0005, lat + 0.0005]]
    clipped = [[lon + 0.01 / 3, lat], [lon + 0.02 / 3, lat + 1 / 700], [lon + 0.005, lat - 1 / 900], [lon + 0.01 / 3, lat]]
    trimmed = dict(feature("forest", dict(type="Polygon", coordinates=[ring, hole]), 3, cover="woodland"), kept=[[9, [0, 1, 4, 5]], None])
    # The window reaches four kilometres east, the road in it only one and a half: the rest of the terrain is absent.
    rows, columns = 24, 240
    heights = [round(120 + 3 * math.sin(c / 9) + r / 50, 2) for r in range(rows) for c in range(columns)]
    return dict(
        version=3, column=-3, row=4, bbox=square, content_bounds=[lon, lat, lon + 0.06, lat + 0.0011],
        architecture=architecture, buildings=[feature("b", dict(type="Polygon", coordinates=[ring]), 1, height_m=7)],
        geography=[feature("road", dict(type="LineString", coordinates=[[lon, lat], [lon + 0.015, lat + 0.0006], [lon + 0.0212345, lat]]), 2, kind="road"),
                   feature("odd", dict(type="LineString", coordinates=[[lon + 1 / 300, lat], [lon, lat]]), 4, kind="path"),
                   dict(type="Feature", id="none", order=5, geometry=None, properties={})],
        vegetation=trees, street_lighting=[], outdoor_advertising=[], street_lighting_context=[],
        context=[dict(feature("near", dict(type="LineString", coordinates=[[lon, lat - 0.0001], [lon + 0.001, lat - 0.0001]]), 0, kind="road"), context=True)],
        land_cover=[feature("lawn", dict(type="MultiPolygon", coordinates=[[ring, hole], [clipped]]), 2, cover="lawn"), trimmed],
        shorelines=[dict(type="Polygon", coordinates=[ring]), dict(type="Polygon", coordinates=[clipped])],
        terrain=dict(bbox=[lon - 0.0002, lat - 0.0002, lon + 0.0618, lat + 0.0013], rows=rows, columns=columns, elevations=heights,
                     datum_m=122.87, lattice=dict(index=0, column=5, row=6)),
    )


def without_absent(source, decoded):
    """The decoded tile with the absent terrain samples filled from the source; returns (tile, how many)."""
    decoded = copy.deepcopy(decoded)
    terrain, absent = decoded["terrain"], decoded["terrain"].pop("absent", 0)
    terrain["elevations"] = [s if d is None else d for s, d in zip(source["terrain"]["elevations"], terrain["elevations"], strict=True)]
    return decoded, absent


class RoundTrip(unittest.TestCase):
    maxDiff = 2000

    def test_everything_comes_back_and_only_parcels_are_rounded(self):
        tile = sample_tile()
        source = copy.deepcopy(tile)
        data = tile_binary.encode(tile)
        self.assertEqual(tile, source, "the encoder changed its input")
        decoded, absent = without_absent(tile, tile_binary.decode(data))
        self.assertEqual(decoded, tile_binary.quantise_render(tile))
        self.assertGreater(absent, 2000)
        for section in ("buildings", "geography", "vegetation", "context", "shorelines", "architecture"):
            self.assertEqual(decoded[section], tile[section])
        self.assertLess(len(data), len(json.dumps(tile)) / 4)
        self.assertEqual(data, tile_binary.encode(tile), "the same tile gives the same bytes")

    def test_the_committed_fixture_is_what_the_encoder_writes(self):
        # game/tests/tile-binary.test.js decodes it, so the two readers cannot drift apart. TILE_FIXTURES=write renews it.
        import os

        data = tile_binary.encode(sample_tile())
        if os.environ.get("TILE_FIXTURES") == "write":
            FIXTURES.mkdir(exist_ok=True)
            (FIXTURES / "tile.ctb").write_bytes(data)
            (FIXTURES / "tile.json").write_text(json.dumps(tile_binary.decode(data), separators=(",", ":")) + "\n")
        self.assertEqual((FIXTURES / "tile.ctb").read_bytes(), data)
        self.assertEqual(json.loads((FIXTURES / "tile.json").read_text()), tile_binary.decode(data))

    def test_rounding_is_within_half_a_unit_and_the_same_everywhere(self):
        tile = sample_tile()
        random.seed(1)
        rough = [[22.98 + random.random() / 50, 53.84 + random.random() / 50] for _ in range(40)]
        ring = [*rough, rough[0]]
        tile["land_cover"] = [feature("a", dict(type="Polygon", coordinates=[ring]), 0, cover="lawn"),
                              feature("b", dict(type="Polygon", coordinates=[ring[::-1]]), 1, cover="paving")]
        first = tile_binary.decode(tile_binary.encode(tile))["land_cover"]
        other = dict(tile, column=9, land_cover=tile["land_cover"][1:])
        second = tile_binary.decode(tile_binary.encode(other))["land_cover"]
        self.assertLessEqual(np.abs(np.array(first[0]["geometry"]["coordinates"][0]) - np.array(ring)).max(), 0.5e-7 + 1e-14)
        # A border shared by two parcels, or by one parcel in two tiles, is the same doubles.
        self.assertEqual(first[0]["geometry"]["coordinates"][0], first[1]["geometry"]["coordinates"][0][::-1])
        self.assertEqual(first[1]["geometry"], second[0]["geometry"])

    def test_a_hair_wide_neck_may_close_in_a_packaged_parcel(self):
        ring = [[0, 0], [1e-3, 0], [1e-3, 1e-3], [5e-4, 1e-3], [5e-4, 2e-8], [4e-4, 1e-3], [0, 1e-3], [0, 0]]
        lawn = feature("lawn", dict(type="Polygon", coordinates=[ring]), 0, cover="lawn")
        scene = dict(version=1, land_cover=dict(features=[lawn]))
        validate_scene(scene)
        scene["land_cover"]["features"] = [tile_binary.quantise_feature("land_cover", lawn)]
        with self.assertRaisesRegex(ValueError, "Invalid geometry for lawn"):
            validate_scene(scene)
        validate_scene(scene, rounded=("land_cover",))

    def test_mesh_unit(self):
        part = dict(kind="mesh", vertices=[[0.00014, 0, 0], [1.23456, 0, 0], [1, 1, 0]], faces=[[0, 1, 2]])
        tile = dict(architecture=[dict(target="a", origin=[0, 0], parts=[part])])
        for units, x in ((10000, 1.2346), (100, 1.23)):
            back = tile_binary.decode(tile_binary.encode(tile, units))["architecture"][0]["parts"][0]
            self.assertEqual(back["vertices"][1], [x, 0, 0])
            self.assertEqual(back, tile_binary.quantise_spec(tile["architecture"][0], units)["parts"][0])

    def test_geometry_types_and_far_apart_positions(self):
        lines = [[[-179.9999999, -89.5], [179.9999999, 89.5]], [[0, 0], [1, 1]]]
        shapes = [dict(type="MultiLineString", coordinates=lines), dict(type="MultiPoint", coordinates=lines[0]), point(-180, 90),
                  dict(type="LineString", coordinates=lines[0][::-1]), dict(type="GeometryCollection", geometries=[point(1, 2)]),
                  dict(type="Point", coordinates=[1, 2, 3]), dict(type="Polygon", coordinates=[[[0, 0], [1, 0], [1, 1]]])]
        tile = dict(bbox=[0, 0, 1, 1], geography=[feature(str(i), g, i) for i, g in enumerate(shapes)])
        self.assertEqual(tile_binary.decode(tile_binary.encode(tile)), tile)

    def test_random_meshes(self):
        random.seed(2)
        for _ in range(60):
            count = random.randint(3, 40)
            pool = [[random.randint(-10**6, 10**6) / 1e4 for _ in range(3)] for _ in range(random.randint(1, count))]
            part = dict(kind="mesh", vertices=[random.choice(pool) for _ in range(count)],
                        faces=[random.sample(range(count), 3) for _ in range(random.randint(1, 30))])
            tile = dict(architecture=[dict(target="a", origin=[0, 0], parts=[part, part])])
            self.assertEqual(tile_binary.decode(tile_binary.encode(tile)), tile)

    def test_terrain_it_cannot_hold_stays_in_the_head(self):
        for heights in ([1.0, 2.0, None, 3.0], [1.00001, 2.0, 3.0, 4.0]):
            tile = dict(bbox=[0, 0, 1, 1], terrain=dict(bbox=[0, 0, 1, 1], rows=2, columns=2, elevations=heights))
            self.assertEqual(tile_binary.decode(tile_binary.encode(tile)), tile)

    def test_absent_terrain_is_far_from_the_square_and_the_content(self):
        tile = sample_tile()
        terrain = tile_binary.decode(tile_binary.encode(tile))["terrain"]
        w, s, e, n = terrain["bbox"]
        # Along the road the ground is there, 200 m beside its end it is not.
        def value(lon, lat):
            c = round((lon - w) / (e - w) * (terrain["columns"] - 1))
            r = round((n - lat) / (n - s) * (terrain["rows"] - 1))
            return terrain["elevations"][min(max(r, 0), terrain["rows"] - 1) * terrain["columns"] + min(max(c, 0), terrain["columns"] - 1)]
        for k in range(101):
            self.assertIsNotNone(value(22.98 + 0.015 * k / 100, 53.84 + 0.0006 * k / 100))
        self.assertIn(None, terrain["elevations"])


class Damage(unittest.TestCase):
    def test_every_cut_and_many_flipped_bytes_are_refused_or_harmless(self):
        data = tile_binary.encode(sample_tile())
        for end in [*range(0, 260), *range(260, len(data), 97)]:
            with self.assertRaises(ValueError):
                tile_binary.decode(data[:end])
        with self.assertRaises(ValueError):
            tile_binary.decode(data + b"\0")
        random.seed(3)
        for _ in range(400):
            broken = bytearray(data)
            broken[random.randrange(len(broken))] ^= 1 << random.randrange(8)
            try:
                tile_binary.decode(bytes(broken))
            except ValueError:
                pass  # json.JSONDecodeError is one too

    def test_another_version(self):
        data = bytearray(tile_binary.encode(dict(bbox=[0, 0, 1, 1])))
        data[4] = 2
        with self.assertRaisesRegex(ValueError, "version 2 is not supported"):
            tile_binary.decode(bytes(data))

    def test_ranges(self):
        head = dict(architecture=[dict(target="a", origin=[0, 0], parts=[dict(kind="mesh", mesh=1)])], mesh_units_per_m=10000)

        def tile(**streams):
            out = tile_binary.Writer()
            for tag, values in streams.items():
                out.add(tag, values)
            return out.bytes(head)

        good = dict(MESH=[3, 1 << 1, 0], FACE=[0, 1, 1], VREF=[0, 0, 0], VERX=[0, 1, 0], VERY=[0, 0, 1], VERZ=[0, 0, 0])
        self.assertEqual(tile_binary.decode(tile(**good))["architecture"][0]["parts"][0]["faces"], [[0, 1, 2]])
        for change in (dict(FACE=[0, 1, 2]), dict(FACE=[-1, 1, 1]), dict(VREF=[0, 2, 0]), dict(MESH=[3, 1, 0]), dict(MESH=[4, 2, 0]),
                       dict(MESH=[3, 2, 7]), dict(MESH=[3, 1 << 1 | 1, 2, 0]), dict(VERX=[0, 1]), dict(VERX=[0, 1, 2, 3])):
            with self.assertRaises(ValueError, msg=str(change)):
                tile_binary.decode(tile(**(good | change)))

    def test_option(self):
        self.assertIsNone(tile_binary.settings(None))
        self.assertEqual(tile_binary.settings(True), dict(mesh_units_per_m=10000))
        for bad in ({"units": 1}, {"mesh_units_per_m": 0}, {"mesh_units_per_m": True}, "yes"):
            with self.assertRaises(ValueError):
                tile_binary.settings(bad)


class Trim(unittest.TestCase):
    def pieces(self):
        """One wide wobbly parcel with a hole over a grid of 125 m tiles."""
        frame = Frame([23.0, 53.8], 125)
        random.seed(5)
        around = lambda r, n, jitter: [frame.unproject(*(np.array([math.cos(a), math.sin(a)]) * (r + random.random() * jitter)))
                                       for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
        rings = [[list(p) for p in ring] + [list(ring[0])] for ring in (around(600, 900, 60), around(180, 200, 30)[::-1])]
        whole = feature("forest", dict(type="Polygon", coordinates=rings), 0, cover="woodland")
        cells = [(c, r) for c in range(-6, 6) for r in range(-6, 6)]
        tiles = {cell: [copy.deepcopy(whole)] for cell in cells}
        windows = {(c, r): [c * 125 - 100, r * 125 - 100, c * 125 + 225, r * 125 + 225] for c, r in cells}
        return frame, whole, tiles, windows

    def test_the_window_shows_the_same_and_the_pieces_make_the_whole(self):
        frame, whole, tiles, windows = self.pieces()
        before, after = parcel_trim.trim(tiles, windows, frame.project)
        self.assertLess(after, before / 2)
        project = lambda geometry: shape(dict(type="Polygon", coordinates=[[frame.project(*p) for p in ring] for ring in geometry["coordinates"]]))
        full, joined = project(whole["geometry"]), None
        for cell, (piece,) in tiles.items():
            self.assertTrue(parcel_trim.piece_of(piece, whole))
            window = box(*windows[cell])
            # Rings of a trimmed parcel can touch themselves outside the window: buffer(0) is safe inside it.
            seen = shape(project(piece["geometry"])).buffer(0).intersection(window)
            self.assertLess(seen.symmetric_difference(full.intersection(window)).area, 1e-6, cell)
            joined = piece if joined is None else parcel_trim.join(joined, piece)
        self.assertEqual(joined, whole)

    def test_what_no_window_shows_stays_in_the_first_tile(self):
        frame, whole, tiles, windows = self.pieces()
        tiles = {cell: tiles[cell] for cell in ((4, 0), (5, 0))}
        parcel_trim.trim(tiles, windows, frame.project)
        self.assertEqual(parcel_trim.join(tiles[4, 0][0], tiles[5, 0][0]), whole)

    def test_pieces_of_different_parcels_are_refused(self):
        frame, whole, tiles, windows = self.pieces()
        parcel_trim.trim(tiles, windows, frame.project)
        a, b = tiles[4, 0][0], copy.deepcopy(tiles[4, 1][0])
        shared = next(i for i in b["kept"][0][1] if i in a["kept"][0][1])
        b["geometry"]["coordinates"][0][b["kept"][0][1].index(shared)][0] += 1e-6
        self.assertFalse(parcel_trim.piece_of(b, whole))
        with self.assertRaisesRegex(ValueError, "different parcels"):
            parcel_trim.join(a, b)


class Packs(unittest.TestCase):
    @staticmethod
    def bundle(directory, binary=lambda column: True):
        tiles, originals = [], {}
        for column in range(4):
            render = dict(sample_tile(), column=column, architecture=[], buildings=[])
            props = dict(vegetation={"t": dict(properties=dict(cell=column))})
            entry = dict(column=column, row=4, counts=dict(buildings=0, architecture=0))
            units = dict(mesh_units_per_m=10000) if binary(column) else None
            entry["file"], *_ = store(directory, f"tile-{column}-4", render, units)
            entry["props"], *_ = store(directory, f"props-{column}-4", props)
            originals.update({entry[k]: (directory / entry[k]).read_bytes() for k in ("file", "props")})
            tiles.append(entry)
        (directory / "scene.json").write_text(json.dumps(dict(version=3, tiles=tiles)))
        return originals

    def test_binary_leaves_make_a_binary_render_pack_and_a_json_properties_pack(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            originals = self.bundle(directory)
            tile_packs.pack(directory, True)
            manifest, read = load_bundle(directory)
            render_pack, props_pack = (manifest["tiles"][0]["pack"][k][0] for k in ("file", "props"))
            self.assertEqual({p.name for p in directory.iterdir()}, {"scene.json", render_pack, props_pack})
            files = [originals[t["file"]] for t in manifest["tiles"]]
            self.assertTrue(render_pack.endswith(".ctb") and props_pack.endswith(".json"))
            self.assertEqual((directory / render_pack).read_bytes(), b"CTPK\x01\0\0\0" + b"".join(files))
            self.assertEqual(len(json.loads((directory / props_pack).read_bytes())), 4)
            for entry, render, props in read:
                self.assertEqual((render["column"], props["vegetation"]["t"]["properties"]["cell"]), (entry["column"],) * 2)
            self.assertEqual({r["column"] for r in tile_packs.render_files(directory)}, {0, 1, 2, 3})
            tile_packs.unpack(directory)
            self.assertEqual({n: (directory / n).read_bytes() for n in originals}, originals)

    def test_the_byte_cap_counts_the_head_of_a_binary_pack(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            sizes = [len(v) for n, v in self.bundle(directory).items() if n.startswith("tile-")]
            report = tile_packs.pack(directory, dict(max_bytes=8 + sizes[0] + sizes[1]))
            self.assertEqual(report["bytes"], [8 + sizes[0] + sizes[1], 8 + sizes[2] + sizes[3]])
            tile_packs.unpack(directory)
            self.assertEqual(tile_packs.pack(directory, dict(max_bytes=7 + sizes[0] + sizes[1]))["packs"], 0)

    def test_a_pack_holds_tiles_of_one_form(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            originals = self.bundle(directory, binary=lambda column: column % 2)
            tile_packs.pack(directory, True)
            manifest, read = load_bundle(directory)
            for entry in manifest["tiles"]:
                self.assertEqual(Path(entry["pack"]["file"][0]).suffix, Path(entry["file"]).suffix)
            self.assertEqual([render["column"] for _, render, _ in read], [0, 1, 2, 3])
            tile_packs.unpack(directory)
            self.assertEqual({n: (directory / n).read_bytes() for n in originals}, originals)

    def test_a_padded_binary_pack_fails_verification(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            self.bundle(directory)
            tile_packs.pack(directory, True)
            manifest = json.loads((directory / "scene.json").read_text())
            raw = (directory / manifest["tiles"][0]["pack"]["file"][0]).read_bytes()
            for damaged in (raw + b"x", b"CTPX" + raw[4:]):
                name = f"pack-0-4-{hashlib.sha256(damaged).hexdigest()[:16]}.ctb"
                (directory / name).write_bytes(damaged)
                for entry in manifest["tiles"]:
                    entry["pack"]["file"][0] = name
                with self.assertRaisesRegex(ValueError, "does not list"):
                    tile_packs.verify(directory, manifest)


class Build(CityCommands):
    def test_build_verifies_against_the_scene_reuses_tiles_and_switches_back(self):
        project = self.root / "orchard"
        shutil.copytree(ROOT / "examples" / "orchard", project)
        config = project / "area.json"
        options = json.loads(config.read_text())
        self.build(config, "--tiles")
        folder = self.output / "orchard-tiles"
        plain = reassemble(folder)
        names = {p.name for p in folder.glob("tile-*")}
        original = dict(options)
        options.update(binary_tiles=True, tile_size_m=60)
        config.write_text(json.dumps(options))
        out = self.build(config, "--tiles")
        self.assertIn("Verified", out)
        self.assertNotIn("did not read the profile key 'binary_tiles'", out)
        manifest, sections, architecture = reassemble(folder)
        self.assertEqual(manifest["binary_tiles"], dict(version=1, mesh_units_per_m=10000))
        self.assertTrue(all(tile["file"].endswith(".ctb") for tile in manifest["tiles"]))
        self.assertFalse(list(folder.glob("tile-*.json")))
        self.assertTrue(all(tile["json_bytes"] > tile["bytes"] for tile in manifest["tiles"] if tile["counts"]["buildings"]))
        for name, features in plain[1].items():
            self.assertEqual(sections[name], {k: tile_binary.quantise_feature(name, f) for k, f in features.items()}, name)
        self.assertEqual(architecture, {k: tile_binary.quantise_spec(r, 10000) for k, r in plain[2].items()})
        self.assertTrue({t["file"] for t in manifest["tiles"]} <= runtime_files(manifest))
        verify(folder)
        # A second build takes every tile from its receipts; a changed one is checked next to reused pieces of its parcels.
        self.assertRegex(self.build(config, "--tiles"), rf"{len(manifest['tiles'])}/{len(manifest['tiles'])} tile pairs reused")
        next(folder.glob("tile-*.ctb")).unlink()
        self.assertIn("Verified", self.build(config, "--tiles"))
        victim = next(folder.glob("tile-*.ctb"))
        victim.write_bytes(victim.read_bytes()[:-1])
        with self.assertRaisesRegex(ValueError, "Checksum mismatch"):
            verify(folder)
        config.write_text(json.dumps(original))
        self.build(config, "--tiles")
        self.assertFalse(list(folder.glob("*.ctb")))
        self.assertEqual({p.name for p in folder.glob("tile-*")}, names)


if __name__ == "__main__":
    unittest.main()
