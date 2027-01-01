"""The bridges of the old view: all of timber, as the pictures of the time show or as is most likely.

What is known, and from where (looked at, never copied):
- map of 1:100 000, Military Geographical Institute, Warsaw 1929, checked in the field in 1927, and its sheets of 1:25 000 printed in 1931 (maps.mapywig.org): which roads crossed the water;
- the aerial photographs of October 1944, exposures 959 and 639: every bridge near the town lies blown up but the one over Kanał Bystry;
- a card of 1915, "Brücke über Augustower Kanal" (jzi.org.pl, number 8): a timber deck on four double trestles with raking struts, two rails, high banks at both ends, the channel against
  the left bank with tall pines behind it, a flat shore with logs to the right. By the height of the people on it the bridge is some 49 m long and its deck 6.5 m above the water.
  The road embankments of today's Obrońców Westerplatte stand 48 m apart and 6.4 m above the canal; the channel keeps to the eastern bank, pines grew south-east of the bridge and a flat
  shore lies north-west of it in 1944. No other crossing has these measures (Przewięź 35 m, Klonownica 20 m, Kanał Bystry 3 m high), so the card is placed there.

Kept as they are: the lifting bridge of the lock (sluza.py), which only gets a deck of planks.
"""
import math
import xml.etree.ElementTree as ET

from plan1944 import ROADS, lines, tags

CARD = "the card of 1915 shows its frame"
GUESS = "a plain timber bridge is a guess"
BRIDGES = {                                                        # the bridge on the map, or a name for the two laid by plan1944.py: what is known of it
    "41336330": ("Mostowa, the Netta", "timber on a photograph of 1934; wreckage of the frame in the water in 1944; not yet on the map of 1929"),
    "51763092": ("29 Listopada, the lock", "the stone piers and the leaf of sluza.py; planks between them"),
    "51763097": ("Obrońców Westerplatte, Kanał Augustowski", "on the map of 1929; blown up in 1944; " + CARD),
    "51763104": ("29 Listopada, the southern arm to Kanał Bystry", "on the map of 1929 as a causeway; a gap with debris in 1944; " + GUESS),
    "north": ("29 Listopada, the northern arm by the mill", "on the map of 1929 as a causeway; a gap in 1944; " + GUESS),
    "bystry": ("the road to Lipsk, Kanał Bystry", "on the map of 1929 with the same double bend; whole in October 1944, about 40 m long and 5 m wide; that it was of timber is a guess"),
    "178988705": ("Klonownica", "road and railway side by side on the map of 1929; " + GUESS),
    "300748915": ("the road to Sejny at Przewięź", "on the map of 1929; " + GUESS),
    "76416133": ("Studzieniczna, the causeway to the island", "on the map of 1929; " + GUESS),
    "539324847": ("Wojciech", "on the maps of 1929 and 1931; " + GUESS),
    "439564669": ("the road beside the railway between lake Sajno and its northern arm", "on the map of 1929; " + GUESS),
}
FRAMED = {"51763097"}                                              # raking struts, seen on the card
# The road over Kanał Bystry in October 1944, metres from the basilica: no tree of today on it or close beside the bridge.
BYSTRY = [(1759, -818.4), (1770, -823), (1800, -832), (1840, -844), (1880, -855), (1905, -863), (1930, -868), (1950, -869), (1968, -863), (1982, -853), (1990, -844), (2011, -814), (2022, -801),
          (2034, -792), (2050, -786)]
DECK = (1990, -844), (2011, -814)


def put(way, key, value):
    for t in way.findall("tag"):
        if t.get("k") == key:
            t.set("v", value)
            return
    ET.SubElement(way, "tag", k=key, v=value)


def joined(root):
    """Two decks that meet over the water, one of the map and one added for the wider water of 1944, become one."""
    ways = {k: (w, line) for k, (w, line) in lines(root).items() if tags(w).get("bridge") == "yes" and tags(w).get("highway") in ROADS and len(line) > 1}
    for key, (way, line) in ways.items():
        if not key.startswith("98"):
            continue
        for other, (to, course) in ways.items():
            if other.startswith("98") or tags(to).get("name") != tags(way).get("name"):
                continue
            refs, more = [n.get("ref") for n in to.findall("nd")], [n.get("ref") for n in way.findall("nd")]
            a, b = min(((a, b) for a in (0, -1) for b in (0, -1)), key=lambda e: math.dist(course[e[0]], line[e[1]]))
            if math.dist(course[a], line[b]) > .5:
                continue
            tail = more[1:] if b == 0 else more[::-1][1:]
            for n in to.findall("nd"):
                to.remove(n)
            for k, ref in enumerate(refs + tail if a == -1 else tail[::-1] + refs):
                to.insert(k, ET.Element("nd", ref=ref))
            root.remove(way)
            break


def timber(root):
    """Every road bridge gets planks, trestles and a rail; the concrete slabs of today, drawn as outlines, and their pavements go."""
    for way in list(root.iter("way")):
        t = tags(way)
        if t.get("man_made") == "bridge" or "bridge" in t and "barrier" in t:
            root.remove(way)
    joined(root)
    if lost := [k for k in BRIDGES if k.isdigit() and k not in lines(root)]:
        print("bridges described in mosty.py but not on the map:", lost)
    for key, (way, line) in lines(root).items():
        t = tags(way)
        if t.get("bridge") in (None, "no") or t.get("highway") not in (*ROADS, "steps", "footway", "path"):
            continue
        for tag in list(way.findall("tag")):
            if tag.get("k").startswith(("sidewalk", "cycleway")) or tag.get("k") == "bridge:structure":
                way.remove(tag)
        put(way, "bridge:material", "wood")
        if key in FRAMED:
            put(way, "bridge:structure", "strut_frame")
        if len(line) > 1 and math.dist([sum(p[i] for p in line) / len(line) for i in (0, 1)], [sum(p[i] for p in DECK) / 2 for i in (0, 1)]) < 12:
            put(way, "width", "5")                                 # narrower than the road, as in 1944
