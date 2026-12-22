"""The face of the opening, cut down to the letters it shows: intro-font.woff2 out of Limelight-Regular.ttf.

    python -m pip install --target /tmp/fonttools fonttools brotli
    PYTHONPATH=/tmp/fonttools python tools/intro_font.py Limelight-Regular.ttf

The font is Limelight (Sorkin Type, 2011), SIL Open Font License 1.1 (Tyaicoon/game/public/fonts/intro/OFL-limelight.txt), from github.com/google/fonts/tree/main/ofl/limelight.
Its name is reserved, so the cut file is called "Opening". Run it again when a title or a greeting changes.
"""

import json
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

STUDY = Path(__file__).resolve().parent.parent
words = set(" .,")
for name in ("intro.json", "intro-dawny.json"):
    profile = json.loads((STUDY / name).read_text())
    words |= set(profile["title"].upper()) | set(profile.get("line", "")) | set("".join(profile.get("greetings", {}).values()))
font = TTFont(sys.argv[1])
missing = [c for c in words if ord(c) not in font.getBestCmap()]
if missing:
    raise SystemExit(f"The face has no {missing}")
options = subset.Options(layout_features=["kern"], hinting=False, notdef_outline=False, name_IDs=[0, 1, 2, 4, 6, 13, 14])
cut = subset.Subsetter(options)
cut.populate(text="".join(sorted(words)))
cut.subset(font)
for row in font["name"].names:
    if row.nameID in (1, 4, 6):
        row.string = "Opening"
font.flavor = "woff2"
font.save(STUDY / "intro-font.woff2")
print((STUDY / "intro-font.woff2").stat().st_size, "bytes,", len(words), "characters")
