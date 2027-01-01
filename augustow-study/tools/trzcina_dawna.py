"""Reed beds of the old view, read by eye off the German aerial photographs of 26 October 1944, and written to reeds-dawny.json for `reed_beds_file`.

    python tools/trzcina_dawna.py        (after trzcina.py: two rules use the outline of today's beds)

Frames 959 (mouth of the Netta), 638 (Lake Sajno) and 150/151 (Lake Białe). In October a bed is the smooth grey or bright belt between the dark water and the lit edge of the wood.
Frames 959 and 150/151 lie on the map to some five metres. On frame 638 the shore of the lake lies some fifty metres off the map, and its beds have
the shape of today's: they are taken from today's survey where the frame shows them, and end a little before the border of the view.
What the photographs do not reach (most of Necko, the Sejny road, Studzieniczna, Sajno farther east) has no reeds in the old view: nothing is known there, and today's beds are no proof.
"""
import json
import sys
from pathlib import Path

import shapely

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from grunt import ORIGIN, STEP, back, forth  # noqa: E402
from trzcina import of_the_map, rows  # noqa: E402

STUDY = HERE.parent
BASILICA, KX, KY = (22.981364, 53.842906), 65660, 111132
# Metres east and north of the basilica.
NETTA_BANK = [(-425, 1493), (-385, 1500), (-330, 1470), (-290, 1440), (-260, 1415), (-238, 1395), (-222, 1372), (-210, 1350), (-214, 1330), (-228, 1305), (-247, 1290), (-262, 1274), (-285, 1255),
              (-300, 1238), (-318, 1225), (-322, 1200), (-312, 1180), (-298, 1160), (-275, 1140), (-250, 1120), (-225, 1107), (-195, 1095), (-170, 1085), (-145, 1068), (-128, 1045), (-150, 1050),
              (-170, 1068), (-195, 1083), (-225, 1088), (-262, 1095), (-275, 1108), (-282, 1125), (-305, 1143), (-330, 1150), (-345, 1175), (-350, 1190), (-338, 1215), (-330, 1245), (-310, 1258),
              (-285, 1275), (-262, 1292), (-242, 1315), (-236, 1340), (-240, 1368), (-270, 1398), (-300, 1425), (-330, 1450), (-365, 1473)]
NETTA_ISLAND = [(-212, 1270), (-190, 1268), (-175, 1250), (-165, 1225), (-162, 1190), (-158, 1170), (-170, 1165), (-200, 1165), (-225, 1175), (-245, 1185), (-255, 1205), (-250, 1230), (-228, 1248), (-225, 1262)]
WHITE_LAKE_CAPE = [(1935, 2292), (1948, 2290), (1958, 2262), (1962, 2225), (1958, 2190), (1948, 2180), (1950, 2215), (1947, 2260), (1943, 2280)]
# Where the same bed or belt shows on both photographs: (west, south, east, north), and the widest belt from the bank seen in 1944, or None for the whole bed of today.
AS_TODAY = [((2840, -1641, 3020, -1470), None), ((4135, 1842, 4275, 1925), None), ((2950, -1520, 3340, -1400), 14)]


def metric(points):
    return shapely.Polygon([forth.transform(BASILICA[0] + x / KX, BASILICA[1] + y / KY) for x, y in points])


def main():
    data = json.loads((STUDY / "reeds.json").read_text())
    today = []
    for _, *rings in data["areas"]:
        out = []
        for ring in rings:
            x = y = 0
            points = []
            for dx, dy in zip(ring[::2], ring[1::2]):
                x, y = x + dx, y + dy
                points.append(forth.transform(ORIGIN[0] + x * STEP, ORIGIN[1] + y * STEP))
            out.append(points)
        today.append(shapely.Polygon(out[0], out[1:]).buffer(0))
    today = shapely.union_all(today)
    found = [metric(NETTA_BANK), metric(NETTA_ISLAND), metric(WHITE_LAKE_CAPE)]
    water, *_ = of_the_map(STUDY, [22.9, 53.81, 23.13, 53.88])
    land = shapely.union_all([w.boundary for w in water if w.area > 8000])
    for (w, s, e, n), belt in AS_TODAY:
        part = today.intersection(metric([(w, s), (e, s), (e, n), (w, n)]))
        found.append(part if belt is None else part.intersection(land.buffer(belt)))
    whole = shapely.union_all([g.buffer(0) for g in found]).buffer(-1).buffer(1).simplify(.8)
    beds = [p for p in shapely.get_parts(whole) if p.area > 60]
    areas = rows(beds)
    (STUDY / "reeds-dawny.json").write_text(json.dumps(dict(
        source_url="https://catalog.archives.gov/", license="Public domain; read as reference", method="Aerial photographs of 26 October 1944, read by eye", step=STEP, origin=ORIGIN, areas=areas),
        separators=(",", ":")) + "\n")
    print(len(areas), "beds,", round(sum(p.area for p in beds) / 1e4, 1), "ha")


if __name__ == "__main__":
    main()
