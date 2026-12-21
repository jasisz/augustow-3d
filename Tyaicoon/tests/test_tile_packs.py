# SPDX-License-Identifier: GPL-3.0-or-later
"""Tile packs (harness/tile_packs.py): plain leaves joined into fewer files, checked and read like single files."""

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from test_cli import CityCommands

from harness import tile_packs
from harness.context import ROOT, write_json
from harness.package import runtime_files
from harness.scene_tiles import load_bundle, store
from harness.validation import verify, verify_manifest


def bundle(directory, cells, built=()):
    """A minimal version 3 bundle: one leaf per cell; cells in `built` have a building."""
    tiles = []
    for column, row in cells:
        has = (column, row) in built
        render = dict(version=3, buildings=[dict(id=f"b{column}{row}")] if has else [], architecture=[],
                      vegetation=[dict(id=f"t{column}{row}", x=column)])
        props = dict(vegetation={f"t{column}{row}": dict(properties=dict(cell=[column, row]))})
        entry = dict(column=column, row=row, counts=dict(buildings=int(has), architecture=0, vegetation=1))
        entry["file"], entry["bytes"], entry["gzip_bytes"], _ = store(directory, f"tile-{column}-{row}", render)
        entry["props"], entry["props_bytes"], entry["props_gzip_bytes"], _ = store(directory, f"props-{column}-{row}", props)
        tiles.append(entry)
    write_json(directory / "scene.json", dict(version=3, kind="city-tiles", tiles=tiles, tile_size_m=125, origin=[0, 0]))
    return tiles


class TilePacks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.cells = [(c, r) for c in range(-2, 4) for r in range(0, 3)]
        self.tiles = bundle(self.dir, self.cells, built={(1, 1)})
        self.before = {e["file"]: (self.dir / e["file"]).read_bytes() for e in self.tiles} | {
            e["props"]: (self.dir / e["props"]).read_bytes() for e in self.tiles}

    def manifest(self):
        return json.loads((self.dir / "scene.json").read_text())

    def test_plain_leaves_are_packed_by_block_and_read_back_byte_for_byte(self):
        report = tile_packs.pack(self.dir, {"block": 4})
        manifest = self.manifest()
        packed = [e for e in manifest["tiles"] if e.get("pack")]
        self.assertEqual(len(packed), len(self.cells) - 1)
        self.assertNotIn("pack", next(e for e in manifest["tiles"] if (e["column"], e["row"]) == (1, 1)))
        # Columns -2..-1 fall in block -1, columns 0..3 in block 0 (floor division, negative cells too).
        self.assertEqual(report["packs"], 2)
        self.assertEqual({e["pack"]["file"].rsplit("-", 1)[0] for e in packed}, {"pack--4-0", "pack-0-0"})
        self.assertEqual(sorted(p.name for p in self.dir.glob("pack-*")), sorted(tile_packs.pack_names(manifest)))
        self.assertEqual(report["files_after"], 2 * len(self.cells) - 2 * len(packed) + 2)
        self.assertEqual(len(list(self.dir.glob("tile-*"))), 1)
        for name in tile_packs.pack_names(manifest):
            self.assertIsInstance(json.loads((self.dir / name).read_bytes()), list)
        reader = tile_packs.Reader(self.dir)
        for entry in manifest["tiles"]:
            self.assertEqual(reader.bytes(entry), self.before[entry["file"]])
            self.assertEqual(reader.bytes(entry, "props"), self.before[entry["props"]])
        verify(self.dir)
        _, tiles = load_bundle(self.dir)
        self.assertEqual(len(tiles), len(self.cells))
        self.assertEqual(manifest["tile_packs"]["tiles"], len(packed))
        names = runtime_files(manifest)
        self.assertTrue(tile_packs.pack_names(manifest) <= names)
        self.assertFalse({e["file"] for e in packed} & names)

    def test_max_bytes_splits_a_block(self):
        report = tile_packs.pack(self.dir, {"block": 8, "max_bytes": 600})
        self.assertGreater(report["packs"], 2)
        # A pack holds at least one leaf, so a lone leaf larger than the cap still gets a pack of its own.
        self.assertTrue(all(size <= 600 for size in report["bytes"]))
        verify(self.dir)

    def test_tampered_or_padded_packs_fail_verification(self):
        tile_packs.pack(self.dir, True)
        manifest = self.manifest()
        name = next(iter(tile_packs.pack_names(manifest)))
        path = self.dir / name
        raw = path.read_bytes()
        path.write_bytes(raw.replace(b'"x":', b'"y":', 1))
        with self.assertRaisesRegex(ValueError, "Checksum mismatch"):
            verify(self.dir)
        path.write_bytes(raw)
        entry = next(e for e in manifest["tiles"] if e.get("pack"))
        entry["pack"]["tile"][0] += 1
        with self.assertRaisesRegex(ValueError, "Checksum mismatch|Bad range"):
            verify_manifest(self.dir, manifest)
        # A member the manifest no longer lists is caught even when every listed slice is right.
        manifest = self.manifest()
        del next(e for e in manifest["tiles"] if e.get("pack", {}).get("file") == name)["pack"]
        with self.assertRaisesRegex(ValueError, "does not list"):
            tile_packs.verify(self.dir, manifest)

    def test_unpack_restores_the_single_file_bundle(self):
        original = (self.dir / "scene.json").read_bytes()
        tile_packs.pack(self.dir, {"block": 2})
        self.assertEqual(tile_packs.unpack(self.dir), len(self.cells) - 1)
        self.assertEqual((self.dir / "scene.json").read_bytes(), original)
        self.assertFalse(list(self.dir.glob("pack-*")))
        for name, data in self.before.items():
            self.assertEqual((self.dir / name).read_bytes(), data)
        self.assertEqual(tile_packs.unpack(self.dir), 0)

    def test_packing_keeps_the_scene_digest_the_facts_are_bound_to(self):
        from harness.city_facts import scene_digest

        before = scene_digest(self.dir / "scene.json")
        tile_packs.pack(self.dir, True)
        self.assertEqual(scene_digest(self.dir / "scene.json"), before)

    def test_settings(self):
        self.assertIsNone(tile_packs.settings(None))
        self.assertIsNone(tile_packs.settings(False))
        self.assertEqual(tile_packs.settings(True), dict(block=4, max_bytes=8 * 1024 * 1024))
        self.assertEqual(tile_packs.settings({"block": 8})["block"], 8)
        for bad in ({"block": 0}, {"block": 2.5}, {"size": 4}, "yes", {"max_bytes": -1}):
            with self.assertRaises(ValueError):
                tile_packs.settings(bad)


class PackedBuild(CityCommands):
    def test_build_packs_plain_leaves_verifies_rebuilds_and_packages(self):
        project = self.root / "orchard"
        shutil.copytree(ROOT / "examples" / "orchard", project)
        config = project / "area.json"
        options = json.loads(config.read_text())
        plain = {"block": 2}
        options["tile_packs"] = plain
        config.write_text(json.dumps(options))
        out = self.build(config, "--tiles")
        self.assertIn("Tile packs:", out)
        self.assertIn("Verified", out)
        self.assertNotIn("did not read the profile key 'tile_packs'", out)
        tiles = self.output / "orchard-tiles"
        manifest = json.loads((tiles / "scene.json").read_text())
        packed = [e for e in manifest["tiles"] if e.get("pack")]
        self.assertTrue(packed)
        self.assertTrue(all(not e["counts"]["buildings"] and not e["counts"]["architecture"] for e in packed))
        self.assertFalse(any((tiles / e["file"]).exists() or (tiles / e["props"]).exists() for e in packed))
        self.cli("verify", tiles, "--against", self.output / "orchard")
        names = sorted(p.name for p in tiles.glob("pack-*"))
        # A second build unpacks, reuses its tile receipts and packs the same files again.
        self.build(config, "--tiles")
        self.assertEqual(sorted(p.name for p in tiles.glob("pack-*")), names)
        self.assertEqual(json.loads((tiles / "scene.json").read_text())["tiles"], manifest["tiles"])
        site = self.root / "site"
        self.cli("package", tiles, "--out", site)
        staged = site / "generated" / tiles.name
        self.assertEqual(sorted(p.name for p in staged.glob("pack-*")), names)
        self.assertFalse(any((staged / e["file"]).exists() for e in packed))
        self.cli("verify", staged, "--against", self.output / "orchard")
        pack = tiles / names[0]
        old = pack.read_bytes()
        pack.write_bytes(old[:-1] + b" ]")
        self.assertIn("Checksum mismatch", self.cli("verify", tiles, success=False))
        pack.write_bytes(old)
        # Turned off again: the next build leaves every leaf a single file.
        del options["tile_packs"]
        config.write_text(json.dumps(options))
        self.build(config, "--tiles")
        self.assertFalse(list(tiles.glob("pack-*")))
        self.assertFalse(any(e.get("pack") for e in json.loads((tiles / "scene.json").read_text())["tiles"]))


if __name__ == "__main__":
    unittest.main()
