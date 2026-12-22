# SPDX-License-Identifier: GPL-3.0-or-later
import json
import shutil

from test_cli import CityCommands

from harness.context import ROOT
from harness.presentation import credit_reel, intro_board, opening_pictures


class Presentation(CityCommands):
    def test_author_build_verify_and_package(self):
        src = self.root / "source"
        shutil.copytree(ROOT / "examples/orchard", src)
        area = src / "area.json"
        self.build(area)
        district = self.output / "orchard"
        self.assertIn("building-osm-way-109", self.cli("intro", district, "--list"))
        intro, credits = src / "intro.json", src / "credits.json"
        self.cli(
            "intro",
            district,
            "--target",
            "building-osm-way-109",
            "--out",
            intro,
            "--greeting",
            "05:00=Good morning",
            "--greeting",
            "17:00=Good evening",
        )
        self.cli(
            "credits", district, "--out", credits, "--author", "Example team", "--card", "Research=Library",
            "--city-repository", "https://example.org/orchard",
        )
        self.cli("credits", district, "--out", credits, "--author", "Other team", success=False)
        area.write_text(
            json.dumps(json.loads(area.read_text()) | dict(intro_file=intro.name, credits_file=credits.name))
        )
        self.build(area, "--tiles")
        tiles = self.output / "orchard-tiles"
        staged = self.root / "site"
        self.cli("package", tiles, "--out", staged)
        manifest = json.loads((staged / "generated" / tiles.name / "scene.json").read_text())
        data = manifest["presentation"]
        opening = data["intro"]["opening"]
        self.assertAlmostEqual(opening["shots"][0]["landmark"]["height_m"], 9.6)
        self.assertEqual(opening["greetings"][1]["text"], "Good evening")
        self.assertEqual(data["credits"]["cards"][0], ["Research", "Library"])
        self.assertEqual(data["credits"]["author"], "Example team")
        self.assertEqual(data["credits"]["cityRepository"], "https://example.org/orchard")
        self.assertNotIn("cityLicense", data["credits"])
        self.assertNotIn(str(src), json.dumps(data))
        self.assertFalse(any(staged.rglob("progress.json")))
        profile = json.loads(intro.read_text())
        profile["title"] = "School Square"
        intro.write_text(json.dumps(profile))
        self.build(area, "--tiles")
        self.assertEqual(
            json.loads((tiles / "scene.json").read_text())["presentation"]["intro"]["opening"]["title"],
            "School Square",
        )

    def test_credits_do_not_publish_private_fields_or_unsafe_links(self):
        scene = dict(title="Alder")
        config = dict(version=1, author="Crew", role="Design", cards=[["Team", "Artist"]], private="scratch")
        linked = ["Traffic", "Example", "https://example.org/profile"]
        self.assertEqual(credit_reel(scene, config | dict(cards=[linked]))["cards"], [linked])
        with self.assertRaises(ValueError):
            credit_reel(scene, config | dict(cards=[["Team", "Artist", "javascript:void(0)"]]))
        self.assertNotIn("private", credit_reel(scene, config))
        self.assertNotIn("cityRepository", credit_reel(scene, config))
        for bad in (
            dict(authorUrl="javascript:void(0)"),
            dict(authorUrl="https://foo@example.org"),
            dict(cityRepository="http://example.org/unsafe"),
            dict(cityRepository="https://foo@example.org"),
            dict(cityLicense="unspecified"),
            dict(cards=[]),
            dict(cards=["A"]),
            dict(author=""),
        ):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                credit_reel(scene, config | bad)

    def test_grouped_credits(self):
        scene = dict(title="Alder")
        groups = dict(
            people=[["Designed the station", "A. Example", "https://example.org/artist"]],
            tools=[["City engine", "Example Engine"]],
            data=[["Street geometry", "Example Survey"]],
            thanks=[["Early feedback", "Example Group"]],
        )
        config = dict(version=1, author="Crew", role="Design", groups=groups)
        reel = credit_reel(scene, config)
        self.assertEqual(reel["groups"], groups)
        self.assertNotIn("cards", reel)
        longest = dict(people=[["x" * 150, "A"]])
        self.assertEqual(credit_reel(scene, config | dict(groups=longest))["groups"], longest)
        for bad in (
            dict(groups={}),
            dict(groups={"unknown": [["Role", "Name"]]}),
            dict(groups={"people": []}),
            dict(groups={"people": [["Role", "Name", "http://example.org"]]}),
            dict(groups={"people": [["x" * 151, "Name"]]}),
            dict(groups={"people": [["Role"]]}),
            dict(cards=[["Role", "Name"]]),
        ):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                credit_reel(scene, config | bad)

    def test_invalid_intro(self):
        self.build("harbor")
        scene = json.loads((self.output / "harbor" / "scene.json").read_text())
        sample = json.loads((ROOT / "examples/harbor/intro.json").read_text())
        self.assertAlmostEqual(intro_board(scene, sample)["opening"]["shots"][0]["landmark"]["height_m"], 45)
        for changes in (
            dict(shots=[]),
            dict(shots=[{"target": "missing"}]),
            dict(shots=[sample["shots"][0] | dict(distance=0)]),
            dict(greetings={"26:00": "Hi"}),
            dict(absence_days=-1),
            dict(greetings={}),
            dict(title=""),
        ):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                intro_board(scene, sample | changes)
        with self.assertRaisesRegex(ValueError, "clock"):
            intro_board(scene | {"clock": {}}, sample)

    def test_window_opening_keeps_pictures_beside_the_scene(self):
        scene = dict(bbox=[20, 50, 20.01, 50.01], clock=dict(timeZone="Europe/Warsaw"))
        camera = dict(lon=20.001, lat=50.002, height=7.5, heading=8, tilt=2)
        shot = dict(id="mill", camera=camera, picture="mill.json", first=[1, 2], name="Not published")
        config = dict(version=1, style="window", title="Grove", line="today and long ago", lit="today", shots=[shot])
        files = {"mill.json": json.dumps(dict(version=1, planes=[["M0 0h1z", 0, 0]])).encode(), "font": b"wOF2" + b"x" * 90,
                 "bad.json": b"{}", "big": b"wOF2" + b"x" * 30000}
        kept = []

        def keep(picture):
            kept.append(picture)
            return dict(file=f"opening-picture-{len(kept):016x}.json", sha256="0")

        def board(**change):
            return intro_board(scene, config | change, files.__getitem__, keep)

        made = board(font_file="font")
        self.assertEqual((made["style"], made["line"], made["lit"], made["greetings"]), ("window", "today and long ago", "today", []))
        self.assertEqual(made["shots"], [dict(id="mill", camera=camera, picture=dict(file=f"opening-picture-{1:016x}.json", sha256="0"))])
        self.assertEqual([p["file"] for p in opening_pictures(dict(presentation=dict(intro=made)))], [f"opening-picture-{1:016x}.json"])
        self.assertEqual(opening_pictures(dict(presentation=dict(intro=dict(opening={}, studies=[])))), [])
        night = dict(shot, id="neon", when="night")
        self.assertEqual(board(shots=[shot, night])["shots"][1]["when"], "night")
        for bad in (
            dict(shots=[]), dict(shots=[shot, shot]), dict(shots=[night]), dict(shots=[shot | dict(picture="bad.json")]),
            dict(shots=[shot | dict(camera=camera | dict(lon=21))]), dict(shots=[shot | dict(camera=dict(lon=20.001))]),
            dict(lit="never"), dict(tone="sepia"), dict(font_file="mill.json"), dict(font_file="big"), dict(line=None),
        ):
            with self.assertRaises(ValueError, msg=str(bad)):
                board(**bad)

    def test_window_opening_travels_with_the_tiles(self):
        src = self.root / "source"
        shutil.copytree(ROOT / "examples/orchard", src)
        area = json.loads((src / "area.json").read_text())
        west, south, east, north = area["bbox"]
        camera = dict(lon=(west + east) / 2, lat=(south + north) / 2, height=7, heading=0, tilt=2)
        (src / "mill.json").write_text(json.dumps(dict(version=1, planes=[["M0 0h1z", 0, 0]])))
        (src / "intro.json").write_text(json.dumps(dict(
            version=1, style="window", title="Orchard", greetings={"05:00": "Hello"},
            shots=[dict(id="mill", camera=camera, picture="mill.json")])))
        (src / "area.json").write_text(json.dumps(area | dict(intro_file="intro.json")))
        self.build(src / "area.json", "--tiles")
        staged = self.root / "site"
        self.cli("package", self.output / "orchard-tiles", "--out", staged)
        bundle = staged / "generated" / "orchard-tiles"
        shot = json.loads((bundle / "scene.json").read_text())["presentation"]["intro"]["shots"][0]
        self.assertEqual(json.loads((bundle / shot["picture"]["file"]).read_text())["planes"], [["M0 0h1z", 0, 0]])
        (bundle / shot["picture"]["file"]).write_text("{}")
        self.cli("verify", bundle, success=False)
