# SPDX-License-Identifier: GPL-3.0-or-later
"""Incremental district builds on fictional, local inputs."""

import importlib.util
import json
import os
import pickle
import re
import shutil
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stderr
from concurrent.futures import ThreadPoolExecutor
from io import StringIO
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from test_cli import CityCommands

from harness import build_cache, model_overlaps, model_queue
from harness.architecture import compile_architecture, recipe_table
from harness.context import ROOT, digest
from harness.landmark_generic import GENERIC
from harness.landmark_monument import MONUMENTS


class RecipeCacheTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.source = self.folder / "harness"
        self.source.mkdir()
        (self.source / "recipe.py").write_text("# original\n")
        (self.source / "model_overlaps.py").write_text("")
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
            build_cache=build_cache.BuildCache(
                self.folder, "area", self.folder / "out", build_cache.Engine(self.source)
            ),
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
        next(self.folder.glob("area/models/*/*")).write_bytes(b"partial")
        self.build()
        self.assertEqual(len(self.calls), 1)


class CodeKeyTests(unittest.TestCase):
    """A result is keyed by the code that can decide it: no less, and no more than that."""

    MODULES = {
        "__init__": "",
        "recipe": "from .helper import size\n\n\ndef draw(model, frame):\n    from .lazy import color\n\n"
                  "    model.box([0, 0, 0], [size(), 1, 1], color())\n",
        "helper": "def size():\n    return 1\n",
        "lazy": "def color():\n    from . import palette\n\n    return palette.RED\n",
        "palette": "RED = '#ff0000'\n",
        "compiler": "from .helper import size as size\n",
        "unrelated": "import os\n\nfrom .recipe import draw as draw\n",
    }

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name).resolve()
        for name, text in self.MODULES.items():
            (self.folder / f"{name}.py").write_text(text)
        (self.folder / "table.json").write_text("[1]")
        spec = importlib.util.spec_from_file_location("cache_fixture_recipe", self.folder / "recipe.py")
        module = importlib.util.module_from_spec(spec)
        module.__package__ = "harness"
        sys.modules[spec.name] = module
        self.addCleanup(sys.modules.pop, spec.name)
        source = (self.folder / "recipe.py").read_text().replace("from .helper import size", "size = lambda: 1")
        exec(compile(source, str(self.folder / "recipe.py"), "exec"), module.__dict__)
        self.draw = module.draw

    def key(self, spec="spec", feature="feature", frame="frame"):
        cache = build_cache.BuildCache("root", "area", "out", build_cache.Engine(self.folder))
        return cache.model_key(self.draw, spec, feature, frame, "compiler")

    def test_every_dependency_changes_the_key(self):
        first = self.key()
        self.assertEqual(self.key(), first)
        for name in ("recipe.py", "helper.py", "lazy.py", "palette.py", "compiler.py", "__init__.py", "table.json"):
            with self.subTest(name):
                path = self.folder / name
                before = path.read_text()
                path.write_text(before + "\n")
                self.assertNotEqual(self.key(), first)
                path.write_text(before)
                self.assertEqual(self.key(), first)
        for change in (dict(spec="other"), dict(feature="other"), dict(frame="other")):
            self.assertNotEqual(self.key(**change), first)
        with patch.object(build_cache.shapely, "geos_version", (0, 0, 0)):
            self.assertNotEqual(self.key(), first)

    def test_an_edit_out_of_reach_keeps_the_key(self):
        first = self.key()
        (self.folder / "unrelated.py").write_text("# edited\n")
        (self.folder / "new.py").write_text("")
        self.assertEqual(self.key(), first)

    def test_code_that_can_reach_further_depends_on_the_whole_engine(self):
        for text in ("def size():\n    return open('size.txt').read()\n", "import os\n", "from pathlib import Path\n",
                     "def size():\n    return __import__('harness.unrelated')\n",
                     "from importlib import import_module\n"):
            with self.subTest(text):
                (self.folder / "helper.py").write_text(text)
                (self.folder / "unrelated.py").write_text("# one\n")
                first = self.key()
                (self.folder / "unrelated.py").write_text("# two\n")
                self.assertNotEqual(self.key(), first)

    def test_a_recipe_made_at_run_time_depends_on_the_whole_engine(self):
        value = 1

        def draw(model, frame):
            model.box([0, 0, 0], [value, 1, 1], "#ffffff")

        self.draw = draw
        first = self.key()
        (self.folder / "unrelated.py").write_text("# edited\n")
        self.assertNotEqual(self.key(), first)

    def test_engine_edited_while_building(self):
        engine = build_cache.Engine(self.folder)
        since = max(p.stat().st_mtime_ns for p in self.folder.iterdir())
        self.assertFalse(engine.moved(since))
        os.utime(self.folder / "lazy.py", ns=(since + 1, since + 1))
        self.assertTrue(engine.moved(since))

    def test_a_half_written_module_stops_no_build(self):
        engine = build_cache.Engine(self.folder)
        (self.folder / "helper.py").write_text("def size(:\n")
        cache = build_cache.BuildCache("root", "area", "out", engine)
        self.assertIsNone(cache.model_key(self.draw, "spec", "feature", "frame", "compiler"))
        with self.assertRaises(SyntaxError):  # it was broken before the build began
            self.key()

    def test_a_copy_that_keeps_its_time_is_an_edit(self):
        engine = build_cache.Engine(self.folder)
        self.assertFalse(engine.moved())
        os.utime(self.folder / "lazy.py", ns=(1, 1))
        self.assertTrue(engine.moved())

    def test_no_recipe_depends_on_the_whole_engine(self):
        """A module of the recipes that reads files would silently bring back a cold build after every edit."""
        engine = build_cache.Engine()
        for recipe in [*GENERIC.values(), *MONUMENTS.values()]:
            names = [recipe.__module__.rpartition(".")[2], "landmark_compile"]
            self.assertNotEqual(engine.code_key(names, pure=True), engine.whole(), names)
            self.assertNotIn("architecture", engine.closure(names))


def stones(count):
    """Buildings side by side, each with an authored model that differs from its neighbours."""
    buildings, entries = [], []
    for x in range(count):
        ring = [[x, 0], [x + 1, 0], [x + 1, 1], [x, 0]]
        buildings.append(dict(id=f"b{x}", properties={}, geometry=dict(type="Polygon", coordinates=[ring])))
        part = dict(shape="box", from_m=0, to_m=1 + x / 7, size_m=[1 / 3, 1], at_m=[x, 0], color="#123456")
        entries.append(dict(target=f"b{x}", recipe="stacked_shapes", params=dict(parts=[part]),
                            evidence="Synthetic", sources=[]))
    return buildings, entries


class ModelQueueTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.buildings, self.entries = stones(12)

    def build(self, workers, cache=None):
        (self.folder / "models.json").write_text(json.dumps(self.entries))
        context = SimpleNamespace(
            config={"architecture_file": "models.json"}, reference=self.folder.joinpath, bbox=[0, 0, 12, 1],
            model_workers=workers,
            build_cache=cache and build_cache.BuildCache(self.folder / cache, "area", self.folder / "out"),
        )
        with patch.object(model_queue, "START_AFTER", 2):
            return compile_architecture(context, dict(features=self.buildings), dict(features=[]))

    def test_workers_change_neither_the_models_nor_their_order(self):
        alone = self.build(1)
        self.assertEqual([m["target"] for m in alone], [e["target"] for e in self.entries])
        self.assertEqual(self.build(3), alone)
        self.assertEqual(self.build(3, "parallel"), alone)
        self.assertEqual(self.build(1, "serial"), alone)
        receipts = [{p.name: p.read_bytes() for p in (self.folder / name / "area" / "models").glob("*/*")}
                    for name in ("parallel", "serial")]
        self.assertEqual(receipts[0], receipts[1])
        self.assertEqual(len(receipts[0]), len(self.entries))
        with patch.object(model_queue, "_compile", side_effect=AssertionError("compiled again")):
            self.assertEqual(self.build(3, "parallel"), alone)

    def test_what_neighbours_hide_of_each_other_is_remembered(self):
        # Two houses 4 m apart, each drawn 6 m wide with its front in the same plane.
        self.entries = self.entries[:3]
        for k, (building, entry) in enumerate(zip(self.buildings, self.entries)):
            x, step = (4 * k + (100 if k == 2 else 0)) / 111320, 1e-5
            building["geometry"]["coordinates"] = [[[x, 0], [x + step, 0], [x + step, step], [x, step], [x, 0]]]
            entry["params"]["parts"][0].update(size_m=[6, 4 + 2 * k], at_m=[0, 0], color=("#aa3311", "#2255ee", "#118833")[k], to_m=3)
        alone = self.build(1)
        self.assertEqual([m["parts"][0]["kind"] for m in alone], ["box", "mesh", "box"])
        self.assertEqual(self.build(1, "cache"), alone)
        with patch.object(model_overlaps, "_settle_pair", side_effect=AssertionError("settled again")):
            self.assertEqual(self.build(1, "cache"), alone)
        self.entries[1]["params"]["parts"][0]["to_m"] = 2
        edited = self.build(1)
        self.assertNotEqual(edited[1]["parts"][0]["faces"], alone[1]["parts"][0]["faces"])  # its roof shows whole
        self.assertEqual(self.build(1, "cache"), edited)

    def test_a_worker_finds_every_recipe_by_name(self):
        for recipe in recipe_table().values():
            self.assertTrue(model_queue._portable(recipe))
            self.assertIs(pickle.loads(pickle.dumps(recipe)), recipe)

    def test_a_worker_that_dies_is_replaced_by_this_process(self):
        alone = self.build(1)
        start = model_queue.ModelQueue._start

        def fragile(queue):
            start(queue)
            queue.processes[-1].kill()

        with patch.object(model_queue.ModelQueue, "_start", fragile), redirect_stderr(StringIO()) as said:
            self.assertEqual(self.build(3), alone)
        self.assertIn("This process compiles the other models", said.getvalue())

    def test_a_worker_of_an_edited_engine_makes_nothing(self):
        job = pickle.dumps((recipe_table()["stacked_shapes"], dict(id="b", params=self.entries[0]["params"]), False, None, None))
        self.assertIsNotNone(model_queue._work(job, time.time_ns())[0])
        self.assertEqual(model_queue._work(job, 1), (None, "a file of the engine changed"))

    def test_a_callable_object_is_drawn_each_time_in_this_process(self):
        calls = []

        class Recipe:
            def __call__(self, model, frame):
                calls.append(os.getpid())
                model.box([0, 0, 0], [1, 1, 1], "#123456")

        for entry in self.entries:
            entry["recipe"] = "fixture"
        with patch.dict(GENERIC, fixture=Recipe()):
            self.assertEqual(self.build(3, "cache"), self.build(3, "cache"))
        self.assertEqual(calls, [os.getpid()] * 2 * len(self.entries))

    def test_nothing_is_looked_up_or_stored_after_an_engine_edit(self):
        alone = self.build(1)
        with patch.object(build_cache.ENGINE, "since", 1):
            self.assertEqual(self.build(1, "cache"), alone)
        self.assertFalse(list((self.folder / "cache").rglob("models/*/*")))

    def test_an_error_in_a_worker_names_the_model(self):
        self.entries[9]["params"]["parts"][0]["to_m"] = -1
        with self.assertRaisesRegex(ValueError, "stacked_shapes b9"):
            self.build(3)


class PruneTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.root = self.folder / "receipts"

    def use(self, output, *keys, age=0):
        """A finished build that used these models."""
        (self.folder / output).mkdir(exist_ok=True)
        cache = build_cache.BuildCache(self.root, "area", self.folder / output)
        for key in (key * 32 for key in keys):
            if cache.model(key) is None:
                build_cache.write_bytes(cache.model_path(key), build_cache.pack(key, [key, []]))
        cache.record_run()
        self.age(age)
        return cache

    def age(self, days):
        then = time.time() - days * 86400
        for path in self.root.rglob("*"):
            if path.is_file() and path.stat().st_mtime > then:
                os.utime(path, (then, then))

    def left(self):
        return {p.name[:2] for p in self.root.glob("area/models/*/*")}

    def test_only_what_no_output_uses_goes(self):
        self.use("one", "aa", "bb", age=9)
        self.use("two", "cc", age=9)
        self.assertEqual(build_cache.prune(self.root)["removed"], 0)
        self.use("one", "aa", "dd", age=9)
        self.assertEqual(build_cache.prune(self.root)["removed"], 0)  # the previous run still used it
        self.use("one", "aa", "dd", age=9)
        self.assertEqual(build_cache.prune(self.root, dry_run=True)["removed"], 1)
        self.assertEqual(build_cache.prune(self.root)["removed"], 1)
        self.assertEqual(self.left(), {"aa", "cc", "dd"})
        shutil.rmtree(self.folder / "two")
        build_cache.prune(self.root)
        self.assertEqual(self.left(), {"aa", "dd"})
        self.assertEqual(len(list(self.root.glob("area/outputs/*"))), 1)

    def test_a_build_that_asked_for_no_model_keeps_the_list(self):
        self.use("one", "aa", age=9)
        for _ in range(3):
            self.use("one", age=9)
        build_cache.prune(self.root)
        self.assertEqual(self.left(), {"aa"})

    def test_recent_receipts_of_a_running_build_stay(self):
        running = build_cache.BuildCache(self.root, "area", self.folder / "running")
        build_cache.write_bytes(running.model_path("aa" * 32), build_cache.pack("aa" * 32, []))
        self.assertEqual(build_cache.prune(self.root)["removed"], 0)
        self.assertEqual(self.left(), {"aa"})
        self.age(2)
        self.assertEqual(running.model("aa" * 32), [])  # asked for again, so in use
        self.assertEqual(build_cache.prune(self.root)["removed"], 0)

    def test_the_cap_takes_the_oldest_but_never_the_current_build(self):
        self.use("one", "aa", age=3)
        self.use("two", "bb", age=2)
        current = self.use("three", "cc", "dd")
        self.assertEqual(build_cache.prune(self.root, keep=current.used)["removed"], 0)
        size = build_cache.prune(self.root)["total"]
        self.assertEqual(build_cache.prune(self.root, keep=current.used, cap=size - 1)["removed"], 1)
        self.assertEqual(self.left(), {"bb", "cc", "dd"})
        build_cache.prune(self.root, keep=current.used, cap=0)
        self.assertEqual(self.left(), {"cc", "dd"})

    def test_receipts_of_an_earlier_layout_go_when_unused(self):
        old = self.root / "area" / ("0" * 64)
        build_cache.save(old / "models" / ("1" * 64), "key", [])
        build_cache.save(old / "tiles", "key", {})
        build_cache.prune(self.root)
        self.assertTrue(old.is_dir())
        self.age(2)
        build_cache.prune(self.root)
        self.assertFalse(old.exists())

    def test_foreign_files_stay(self):
        self.use("one", "aa", age=9)
        outside = self.folder / "outside"
        outside.mkdir()
        foreign = [self.root / "area" / "notes.txt", self.root / "area" / "models" / "aa" / "notes.txt",
                   self.root / "area" / "outputs" / ("0" * 24) / "notes.txt", outside / ("b" * 64)]
        for path in foreign:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("mine")
        (self.root / "area" / "models" / "bb").symlink_to(outside)
        self.age(9)
        os.utime(outside / ("b" * 64), (1, 1))
        build_cache.prune(self.root, cap=0)
        self.assertTrue(all(path.is_file() for path in foreign))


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
                    writer.write(cell, {}, {"terrain": terrain, "architecture": []}, {})
            writer.finish()
        return writer.hits

    def test_only_changed_window_misses(self):
        self.assertEqual(self.build(), 0)
        self.assertEqual(self.build(), 2)
        self.assertEqual(self.build(elevation=3), 1)

    def test_the_frame_is_a_dependency(self):
        self.build()
        self.assertEqual(self.build(size=200), 0)

    def test_a_shared_change_that_leaves_the_records_as_they_were_reuses_the_files(self):
        self.build()
        self.assertEqual(self.build(shared={"geography": "changed"}), 2)
        self.assertEqual(self.build(shared={"geography": "changed"}), 2)
        self.assertEqual(self.build(elevation=3, shared={"geography": "again"}), 1)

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


class DistrictCacheTests(CityCommands):
    def misses(self, name):
        report = json.loads((self.output / name / "stages.json").read_bytes())
        return {row["name"] for row in report["stages"] if not row["hit"]}

    def test_tile_size_change_rebuilds_the_bundle(self):
        folder = shutil.copytree(ROOT / "examples" / "orchard", self.root / "profile")
        profile = folder / "area.json"
        config = json.loads(profile.read_text())
        self.build(profile, "--tiles")
        profile.write_text(json.dumps(dict(config, tile_size_m=40)))
        self.build(profile, "--tiles")
        bundle = self.output / "orchard-tiles"
        self.assertEqual(json.loads((bundle / "scene.json").read_bytes())["tile_size_m"], 40)
        self.cli("verify", bundle, "--against", self.output / "orchard" / "scene.json")

    def test_damaged_receipts_and_outputs_recover(self):
        self.build("harbor", "--tiles")
        bundle = self.output / "harbor-tiles"

        def contents():
            return {p.relative_to(bundle): digest(p) for p in bundle.rglob("*.json")}

        expected = contents()
        stages = self.cache / ".stages" / "harbor"
        next(stages.glob("architecture/*/*.json.gz")).write_bytes(b"partial")
        next(stages.glob("terrain/*/*.deps.json")).write_text("{}")
        next(stages.glob("buildings/*/*.json.gz")).unlink()
        next((bundle / "facts").glob("facts-*.json")).write_bytes(b"damaged")
        next(bundle.glob("props-*.json")).unlink()
        self.build("harbor", "--tiles")
        self.assertEqual(self.misses("harbor"), {"architecture", "terrain", "buildings"})
        self.assertEqual(contents(), expected)
        self.build("harbor", "--tiles")
        self.assertFalse(self.misses("harbor"))

        # Bypassing the cache must neither read nor repair an old receipt.
        receipt = next(self.cache.rglob("tiles"))
        receipt.write_bytes(b"partial")
        log = self.build("harbor", "--tiles", "--no-stage-cache")
        self.assertNotIn("reused", log.lower())
        self.assertEqual(receipt.read_bytes(), b"partial")
        self.assertEqual(contents(), expected)
        count = len(json.loads((bundle / "scene.json").read_bytes())["tiles"])
        self.assertIn(f"0/{count} tile pairs reused", self.build("harbor", "--tiles"))
        self.assertIn(f"{count}/{count} tile pairs reused", self.build("harbor", "--tiles"))

    def test_competing_builds_publish_one_complete_district(self):
        folder = shutil.copytree(ROOT / "examples" / "orchard", self.root / "profile")
        config = json.loads((folder / "area.json").read_text())

        def build(size):
            path = folder / f"{size}.json"
            path.write_text(json.dumps(dict(config, tile_size_m=size, elevation_m=size, facts=True)))
            self.build(path, "--tiles", "--cache", self.root / f"cache-{size}")

        # Different profiles, caches and tile sets, but a single output.
        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(build, [20, 25]))
        scene = self.output / "orchard"
        bundle = self.output / "orchard-tiles"
        self.cli("verify", scene)
        self.cli("verify", bundle, "--against", scene)
        size = json.loads((bundle / "scene.json").read_bytes())["tile_size_m"]
        self.assertEqual(json.loads((scene / "scene.json").read_bytes())["terrain"]["elevations"], [size] * 4)

    def test_two_checkouts_build_at_once_from_one_cache(self):
        folders = [shutil.copytree(ROOT / "examples" / "harbor", self.root / name / "study") for name in "ab"]

        def build(folder, *flags):
            return self.build(folder / "area.json", "--tiles", "--output", folder.parent / "built", *flags)

        def contents(folder):
            return {str(p.relative_to(folder.parent)): digest(p) for p in (folder.parent / "built").rglob("*")
                    if p.is_file() and p.name != "stages.json"}

        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(build, folders))
        self.assertEqual(contents(folders[0]), contents(folders[1]))
        # A third checkout finds everything the first two left, wherever it lies.
        third = shutil.copytree(folders[0], self.root / "c" / "study")
        build(third)
        report = json.loads((self.root / "c" / "built" / "harbor" / "stages.json").read_bytes())
        self.assertEqual({row["name"] for row in report["stages"] if not row["hit"]}, set())
        self.assertEqual(contents(third), contents(folders[0]))

    def test_an_edited_feature_rewrites_only_the_tiles_it_reaches(self):
        folder = shutil.copytree(ROOT / "examples" / "harbor", self.root / "profile")
        osm = folder / "district.osm"
        bundle = self.output / "harbor-tiles"
        self.build(folder / "area.json", "--tiles")
        text = osm.read_text()
        # The name reaches the tile of the road and those that list the road as context.
        osm.write_text(text.replace('v="Dock Road"', 'v="Changed Road"'))
        log = self.build(folder / "area.json", "--tiles")
        reused, count = map(int, re.search(r"(\d+)/(\d+) tile pairs reused", log).groups())
        self.assertTrue(0 < reused < count, log)
        self.cli("verify", bundle, "--against", self.output / "harbor" / "scene.json")
        edited = {p.name: digest(p) for p in bundle.glob("*.json")}
        self.build(folder / "area.json", "--tiles", "--no-stage-cache", "--output", self.root / "cold")
        self.assertEqual({p.name: digest(p) for p in (self.root / "cold" / "harbor-tiles").glob("*.json")}, edited)
