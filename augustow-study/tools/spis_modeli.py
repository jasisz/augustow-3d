"""The list of modelled buildings, architecture-list.txt: one line per entry of architecture.json with its target, a
fingerprint of everything in it, and its name.

architecture.json (over 80 MB) is not in the repository: tools/townhouses.py and tools/monuments.py write all of it from
files that are. This list is, so a review and a merge still see which models came, went or changed, and a fresh copy can
be checked against it.

  python3 -I tools/spis_modeli.py            write the list from architecture.json
  python3 -I tools/spis_modeli.py --check    exit 1 when the list does not match it"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
MODELS, LIST = HERE / "architecture.json", HERE / "architecture-list.txt"


def lines(entries):
    for e in sorted(entries, key=lambda e: e["target"]):
        text = json.dumps(e, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        yield f'{e["target"]} {hashlib.sha256(text.encode()).hexdigest()[:12]} {e["name"]}\n'


def write(entries):
    LIST.write_text("".join(lines(entries)), encoding="utf-8")


if __name__ == "__main__":
    entries = json.loads(MODELS.read_text(encoding="utf-8"))
    if "--check" in sys.argv:
        if LIST.read_text(encoding="utf-8") != "".join(lines(entries)):
            sys.exit("architecture.json and architecture-list.txt differ: run tools/townhouses.py, then tools/monuments.py")
        print(len(entries), "models match the list")
    else:
        write(entries)
        print(len(entries), "models listed")
