"""Cut a bounding box out of an OSM extract (complete ways and multipolygon relations).
Usage: python cut_extract.py IN.osm.pbf OUT.osm WEST SOUTH EAST NORTH"""
import sys

import osmium

src, out = sys.argv[1], sys.argv[2]
west, south, east, north = map(float, sys.argv[3:7])
inside, ways, rels, need_nodes, rel_ways = set(), set(), set(), set(), set()

for o in osmium.FileProcessor(src, osmium.osm.NODE):
    if west <= o.location.lon <= east and south <= o.location.lat <= north:
        inside.add(o.id)
way_nodes = {}
for o in osmium.FileProcessor(src, osmium.osm.WAY):
    refs = [n.ref for n in o.nodes]
    if any(r in inside for r in refs):
        ways.add(o.id)
        need_nodes.update(refs)
for o in osmium.FileProcessor(src, osmium.osm.RELATION):
    if o.tags.get("type") == "multipolygon" and any(m.type == "w" and m.ref in ways for m in o.members):
        rels.add(o.id)
        rel_ways.update(m.ref for m in o.members if m.type == "w")
extra = rel_ways - ways
if extra:
    for o in osmium.FileProcessor(src, osmium.osm.WAY):
        if o.id in extra:
            need_nodes.update(n.ref for n in o.nodes)
    ways |= extra
keep_nodes = need_nodes | {i for i in inside}
with osmium.SimpleWriter(out, overwrite=True) as writer:
    for o in osmium.FileProcessor(src):
        if (o.is_node() and o.id in keep_nodes and (o.id in need_nodes or len(o.tags)))                 or (o.is_way() and o.id in ways) or (o.is_relation() and o.id in rels):
            writer.add(o)
print(len(keep_nodes), "nodes", len(ways), "ways", len(rels), "relations")
