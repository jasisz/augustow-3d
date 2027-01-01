"""The railway of the old view: the tracks of the station and of the line as they lay before the war, as far as it is known.

What is known, and from where (looked at, never copied):
- map of 1:25 000, Military Geographical Institute, printed in 1931 (maps.mapywig.org): the line with the same course as today, a station block, no siding drawn apart, and no halt at the port;
- the aerial photographs of October 1944, exposures 150, 151 and 640, with today's tracks laid over them: the station bed holds a fan of at least five tracks where tracks 1, 2, 3, 4 and 5 lie
  today, the northern track beside the line as far as 400 m west of the station (track 11, lifted there since), and two tracks with a row of waggons at the loading yard by the barracks (today's
  loading track, and track 8, out of use today). On the course of siding 6 stands something light, no track. Between the tracks there is no raised platform: the strip before the station house is
  bare and light, and a path crosses all the tracks west of it. The two spurs east of the station, abandoned today, run on the photograph under a road and through a field: laid later.

How many of these tracks lay there in 1939 no source says; the state of 1944 is taken. Wooden sleepers are the rule of the time. The look of the two railway bridges is a guess."""
import xml.etree.ElementTree as ET

from shapely.geometry import LineString
from shapely.ops import unary_union

from plan1944 import metres, tags

BACK = {"302446655": "track 8 of the loading yard, out of use today", "9900000002": "the western end of track 11, lifted since"}
LATER = {"1519562644": "the island platform", "289950278": "the platform of the halt at the port",
         "1519562622": "its railing", "1519562623": "its railing", "1519562661": "its railing", "1519562662": "its railing"}
HOUSE_PLATFORM = "289951314"
STATION = (2000, 3450)                                             # metres east of the basilica: the bed was open ground there in 1944


def before(root):
    """Put the lifted tracks back; take out platforms, light signals and barriers of later years."""
    for way in list(root.iter("way")):
        t = tags(way)
        if way.get("id") in LATER or t.get("railway") == "platform_edge":
            root.remove(way)
        elif way.get("id") in BACK:
            next(x for x in way.findall("tag") if x.get("k") == "railway").set("v", "rail")
        elif way.get("id") == HOUSE_PLATFORM:
            next(x for x in way.findall("tag") if x.get("k") == "surface").set("v", "gravel")
    for node in root.iter("node"):
        for tag in list(node.findall("tag")):
            if tag.get("k").startswith("crossing:") or tag.get("k") == "railway" and tag.get("v") == "signal":
                node.remove(tag)
    if lost := {*BACK, HOUSE_PLATFORM} - {w.get("id") for w in root.iter("way")}:
        print("tracks named in tory.py but not on the map:", sorted(lost))


def lines(root):
    at = {n.get("id"): metres(float(n.get("lon")), float(n.get("lat"))) for n in root.iter("node")}
    return [LineString([at[n.get("ref")] for n in w.findall("nd")]) for w in root.iter("way") if tags(w).get("railway") == "rail"]


def open_ground(root):
    """Nothing grew on the bed: 6 m beside the line, 13 m beside the tracks of the station."""
    out = []
    for line in lines(root):
        x = line.interpolate(.5, normalized=True).x
        out.append(line.buffer(13 if STATION[0] < x < STATION[1] else 6))
    return unary_union(out)


def cut_fences(root, rows):
    """No fence across a track. Returns the targets that lost one."""
    bed, gone = unary_union(lines(root)).buffer(3), []
    for m in rows:
        kept = [f for f in m.get("fences") or [] if not any(
            isinstance(v, list) and len(v) > 1 and isinstance(v[0], (list, tuple)) and LineString([metres(*p[:2]) for p in v]).intersects(bed) for v in f.values())]
        if len(kept) < len(m.get("fences") or []):
            m["fences"] = kept
            gone.append(m["target"])
    return gone
