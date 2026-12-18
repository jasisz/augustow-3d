# SPDX-License-Identifier: GPL-3.0-or-later
"""Incremental district builds on fictional, local inputs."""

import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from harness import build_cache
from harness.architecture import compile_architecture
from harness.landmark_generic import GENERIC


class RecipeCacheTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.source = self.folder / "harness"
        self.source.mkdir()
        (self.source / "recipe.py").write_text("# original\n")
        self.buildings = []
        self.entries = []
        for x, target in enumerate(("a", "b")):
            ring = [[x, 0], [x + 1, 0], [x + 1, 1], [x, 0]]
            self.buildings.append(
                dict(id=target, properties={}, geometry=dict(type="Polygon", coordinates=[ring]))
            )
            self.entries.append(
                dict(
                    target=target,
                    recipe="fixture",
                    params={"color": "#123456"},
                    evidence="Synthetic",
                    sources=[],
                )
            )
        self.calls = []

    def build(self):
        def fixture(model, frame):
            self.calls.append(frame["id"])
            model.box([0, 0, 0], [frame["width"], 1, 1], frame["params"]["color"])

        self.calls.clear()
        (self.folder / "models.json").write_text(json.dumps(self.entries))
        context = SimpleNamespace(
            config={"architecture_file": "models.json"},
            reference=self.folder.joinpath,
            bbox=[0, 0, 2, 1],
            build_cache=self.folder / build_cache.source_key(self.source),
        )
        with patch.dict(GENERIC, fixture=fixture):
            return compile_architecture(context, dict(features=self.buildings), dict(features=[]))

    def test_hit_does_not_run_recipes(self):
        first = self.build()
        self.assertEqual(self.calls, ["a", "b"])
        self.assertEqual(self.build(), first)
        self.assertEqual(self.calls, [])

    def test_only_edited_entry_misses(self):
        self.build()
        self.entries[1]["params"]["color"] = "#abcdef"
        self.assertEqual(self.build()[1]["parts"][0]["color"], "#abcdef")
        self.assertEqual(self.calls, ["b"])

    def test_footprint_changes_the_effective_frame(self):
        first = self.build()
        self.buildings[0]["geometry"]["coordinates"][0][1][0] = 1.5
        self.assertNotEqual(first, self.build())
        self.assertEqual(self.calls, ["a"])

    def test_source_edit_invalidates_even_if_size_is_unchanged(self):
        self.build()
        (self.source / "recipe.py").write_text("# modified\n")
        self.build()
        self.assertEqual(self.calls, ["a", "b"])

    def test_truncated_record_is_a_miss(self):
        self.build()
        next(self.folder.glob("*/models/*")).write_bytes(b"partial")
        self.build()
        self.assertEqual(len(self.calls), 1)


class TileCacheTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.root = self.folder / "cache"
        self.tile = dict(architecture=[], props={"architecture": {}}, bounds=None, render={}, unrendered={})

    def build(self, elevation=1, size=100, shared=None):
        with build_cache.TileWriter(self.folder, self.root, shared or {}) as writer:
            writer.start([0, 0], size)
            for x, z in enumerate([elevation, 2]):
                cell = (x, 0)
                terrain = {"elevations": [z]}
                if not writer.reuse(cell, self.tile, terrain):
                    writer.write(cell, {}, {"terrain": terrain}, {})
            writer.finish()
        return writer.hits

    def test_only_changed_window_misses(self):
        self.assertEqual(self.build(), 0)
        self.assertEqual(self.build(), 2)
        self.assertEqual(self.build(elevation=3), 1)

    def test_frame_and_shared_features_are_dependencies(self):
        self.build()
        self.assertEqual(self.build(size=200), 0)
        self.assertEqual(self.build(size=200, shared={"geography": "changed"}), 0)

    def test_missing_and_modified_files_are_repaired(self):
        self.build()
        render = next(self.folder.glob("tile-0-*.json"))
        props = next(self.folder.glob("props-1-*.json"))
        original = render.read_bytes()
        render.write_bytes(b"?" * len(original))
        props.unlink()
        self.assertEqual(self.build(), 0)
        self.assertEqual(render.read_bytes(), original)
        self.assertTrue(props.is_file())
        self.assertEqual(self.build(), 2)

    def test_interrupted_export_keeps_the_previous_receipt(self):
        self.build()
        with self.assertRaises(RuntimeError):
            with build_cache.TileWriter(self.folder, self.root, {}) as writer:
                writer.start([0, 0], 200)
                raise RuntimeError("interrupted")
        self.assertEqual(self.build(), 2)


class FactCacheTests(unittest.TestCase):
    def test_render_edit_refreshes_pointer_and_story_edit_rebuilds_records(self):
        from harness import city_facts, district_facts

        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            source = dict(name="Fixture", status="Synthetic", date="2020-01-01", license="Test")
            config = dict(source=source, _directory=temporary, stories_file="stories.json")
            feature = dict(id="one", geometry=dict(type="Point", coordinates=[0, 0]), properties={})
            scene = dict(title="Fixture", buildings=dict(features=[feature]), geography=dict(features=[]))

            def build(render, story):
                manifest = dict(origin=[0, 0], tile_size_m=100, tiles=[render])
                (folder / "scene.json").write_text(json.dumps(manifest))
                record = dict(source=dict(source, checked=source["date"]), lines=[["Name", story]])
                (folder / "stories.json").write_text(json.dumps({"one": record}))
                district_facts.compile_facts(folder, scene, config, cache=folder / "cache")
                current = json.loads((folder / "scene.json").read_bytes())
                district_facts.check_files(folder, current)
                return json.loads((folder / "facts" / "manifest.json").read_bytes())

            with patch.object(city_facts, "write_bundle", wraps=city_facts.write_bundle) as write:
                first = build("blue", "First")
                changed = build("red", "First")
                self.assertEqual(write.call_count, 1)
                self.assertEqual(first["tiles"], changed["tiles"])
                self.assertNotEqual(first["scene"]["sha256"], changed["scene"]["sha256"])
                edited = build("red", "Second")
                self.assertEqual(write.call_count, 2)
                self.assertNotEqual(changed["tiles"], edited["tiles"])
