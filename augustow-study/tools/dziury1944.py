"""Roofs and ruins of October 1944 that had no building in the old view, and lost houses moved onto the roofs they were read from (rounds 54, 55 and 56).

The old view was laid over the photographs street by street, from the Rynek outwards. Each place looked at, also the open ones, is in heritage/sprawdzone-dziury1944.json;
what became of it is in heritage/roofs-1944-dziury.json: `roofs` (new houses), `moved` (number of a lost house of the older surveys, whose keys repeat -> its corners read again) and `tower` (key of
heritage/z-wiezy.json -> metres east and north). All corners are in metres east and north of the basilica's origin, like those of the older surveys.

The photographs were first fitted to the map again: houses that stand today and stood then were matched in windows of 260 m, and the fit was bent to them
(about 1.2 m between the two). The older surveys lay up to ten metres off in the west, the north and the south of the town."""
import json
import math
from pathlib import Path

_FILE = json.loads((Path(__file__).resolve().parents[1] / "heritage/roofs-1944-dziury.json").read_text())
ROOFS = _FILE["roofs"]
MOVED = {int(key): [tuple(p) for p in corners] for key, corners in _FILE["moved"].items()}
TOWER = {key: tuple(step) for key, step in _FILE["tower"].items()}
STEPS = {int(key): tuple(step) for key, step in _FILE.get("steps", {}).items()}      # the same for lost houses known from photographs taken on the ground, by number
GONE = set(_FILE["gone"])                                          # numbers of lost houses, keys of tower houses: second readings of a roof that has its house, and roofs read on open ground
OPEN = set(_FILE.get("open", []))                                 # buildings of today where 1944 shows open ground, or no clear roof (Jaćwieska 5 and 11), hidden until now by a lost house put on them by mistake, or whose roof of 1944 lies across their plan and has its own lost house
BESIDE = set(_FILE.get("beside", []))                             # old houses of today that merely touch a lost one: both stand
LATE = set(_FILE.get("late", []))                                 # numbers of STEPS found in round 55
FIRST = 2600                                                       # the number of the first new house


def shifted(key, b):
    """A house seen from the tower, moved onto the roof that the photograph from the air shows beside its place."""
    if key not in TOWER:
        return b
    east, north = TOWER[key]
    step = lambda points: [[x + east, y + north] for x, y in points] if points else points  # noqa: E731
    return dict(b, **{k: step(b.get(k)) for k in ("corners_m", "front_corners_m", "ridge_xy_m")})


def settled(ghosts, kx, ky):
    """The lost houses modelled by hand, each on the roof the photographs of 1944 show for it; those that stood on open ground go."""
    out = []
    for g in ghosts:
        number = int(g["way"]) - 9_000_000_000
        if number in GONE:
            continue
        if number in STEPS:
            east, north = STEPS[number]
            step = lambda p: (p[0] + east / kx, p[1] + north / ky)  # noqa: E731, B023
            g["ring"] = [step(p) for p in g["ring"]]
            g["entry"]["anchors"] = {k: list(step(v)) for k, v in g["entry"]["anchors"].items()}
            g["entry"]["evidence"] += f" Moved {math.hypot(east, north):.0f} m onto the roof or the walls that the aerial photographs of October 1944 show there (round {55 if number in LATE else 54})."
        out.append(g)
    return out
