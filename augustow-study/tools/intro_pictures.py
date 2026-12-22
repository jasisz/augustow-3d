"""Draw the pictures the opening starts with: intro/*.json for the shots of intro.json (today) and intro-dawny.json (long ago).

    ../Tyaicoon/.venv/bin/python -I tools/intro_pictures.py --url http://127.0.0.1:8137/ --work /tmp/zdjecia [--only sosnowa-18] [--keep]

Needs a served site with both views built, Node 24 on the PATH and about a minute for each shot. Run it again when a house, its
neighbours or the lights of the night change. --keep draws again from the photographs of the last run. Shots are photographed
from their `camera`; `first` (pixels of the 1048 x 800 photograph) names the window that comes on first.
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

STUDY = Path(__file__).resolve().parent.parent
ENGINE = STUDY.parent / "Tyaicoon"
VIEWS = {"intro.json": None, "intro-dawny.json": "/generated/augustow-dawny-tiles/scene.json"}

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--url", required=True)
parser.add_argument("--work", type=Path, required=True)
parser.add_argument("--only", nargs="*", help="Shot ids, or picture names without .json")
parser.add_argument("--keep", action="store_true")
args = parser.parse_args()
for profile, scene in VIEWS.items():
    for shot in json.loads((STUDY / profile).read_text())["shots"]:
        target = STUDY / shot["picture"]
        if args.only and not {shot["id"], target.stem} & set(args.only):
            continue
        folder = args.work / target.stem
        if not (args.keep and (folder / "shot.json").exists()):
            command = ["node", ENGINE / "game/scripts/opening-capture.mjs", "--url", args.url, "--out", folder, "--shot", json.dumps(shot["camera"])]
            subprocess.run([*command, *(["--scene", scene] if scene else [])], check=True, env=dict(os.environ, TZ="Europe/Warsaw"))
        target.parent.mkdir(exist_ok=True)
        first = ["--first", ",".join(map(str, shot["first"]))] if shot.get("first") else []
        subprocess.run([sys.executable, "-m", "harness.opening_picture", folder, "--out", target, *first], check=True, cwd=ENGINE)
