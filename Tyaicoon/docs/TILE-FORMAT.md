# Binary tiles

The area option `"binary_tiles": true` writes the render file of every tile as `tile-<column>-<row>-<hash>.ctb` instead of JSON. Meshes, ground parcels, terrain, trees and other geometry become streams of small whole numbers; everything irregular stays a JSON head inside the same file. Properties files stay JSON. On a town of detailed models (Augustów, 5,600 tiles of 125 m) the render files shrink from 212 to 46 MB of gzip, a tile parses about five times faster, and its record takes about a sixth of the memory.

Writer and Python reader: [harness/tile_binary.py](../harness/tile_binary.py). Browser and Node reader: [game/src/tile-binary.js](../game/src/tile-binary.js). `tile_binary.loads(data)` and `parseTile(bytes)` take either form, so a bundle may mix both. The option is off by default.

## File

All fixed-size numbers are little endian.

| Bytes | Content |
| --- | --- |
| 4 | `CTIL` |
| 1 | version, 1 |
| 1 | number of streams |
| 2 | 0 |
| 12 per stream | tag (4 ASCII letters), length in bytes (u32), number of values (u32) |
| rest | the streams, one after the other, to the last byte |

The first stream is `HEAD`, UTF-8 JSON (its value count is 0). Each other stream is a run of unsigned [LEB128](https://en.wikipedia.org/wiki/LEB128) numbers below 2³²: seven bits per byte, the lowest first, the high bit set on every byte but the last. Signed streams are zigzag coded (0, -1, 1, -2, ... as 0, 1, 2, 3, ...). Sums and differences wrap at 32 bits. A stream without values is left out. The rest appear in the order below; a reader takes the values of each from front to back and must use them all.

A reader refuses an unknown version, another order of tags, a file that is longer or shorter than its directory says, a number of more than five bytes, and any count or index out of range.

| Tag | Signed | Values |
| --- | --- | --- |
| `MESH` | | per mesh part: vertices, face code, fan sizes, sample code |
| `FACE` | yes | listed face indices, each minus the one before in the part |
| `VREF` | | per vertex: 0, or how many new positions back its position was |
| `VERX` `VERY` `VERZ` | yes | per new position: coordinate minus the predicted one |
| `SREF` | | as `VREF`, for samples |
| `SAMP` | yes | x, y, z of each new sample point, minus the one before in the part |
| `TBLK` | | runs of absent and present terrain blocks, absent first |
| `TERR` | yes | terrain samples minus the predicted ones |
| `GEOM` | | per geometry: type, counts |
| `GPOS` | yes | longitude and latitude of each position, minus the position before |
| `LAND` `LPOS` | , yes | the same for ground parcels |
| `TREE` | | per tree: its template |
| `TNUM` | yes | the columns of the trees |

## Meshes

In the head a mesh part has `"mesh": 1` in place of `vertices`, `faces` and `samples`; `mesh_units_per_m` is at the top of the head. Parts take their values in the order they stand in `architecture`, the parts of an `instances` part included. Coordinates are whole units, `n / mesh_units_per_m` metres. The default unit is 0.1 mm: models put trims and frames 1 mm proud of a wall, and rounding to 1 mm pressed some of them into it.

`MESH` holds the number of vertices, then the face code:

- 1: every four vertices are a quad, `[q, q+1, q+2] [q, q+2, q+3]`.
- another odd number, `2 n + 1`: n fans; their sizes follow. A fan of m vertices starting at b is `[b, b+1, b+2] [b, b+2, b+3] ...`.
- an even number, `2 t`: t triangles listed in `FACE`.

then the sample code, 0 or 1 (one sample point per vertex follows in `SREF` and `SAMP`).

Hand-made models repeat each corner in every face that meets there, so a position is written once per part and referred to afterwards. A new position is predicted from, in this order: the parallelogram a - b + c of the three vertices before it, for the fourth vertex of a fan of four; the last new position, for the first vertex of a fan; the vertex before; or 0 for the first vertex of a part.

## Geometry

In the head a feature whose geometry is in the streams has no `geometry` key, and a shoreline is `0`. Coordinates are units of 1e-7 degrees (11 mm north, less east), the grid of OpenStreetMap; the grid is global, so a border shared by two tiles is the same numbers in both. Only a geometry that lies exactly on the grid goes into `GEOM` and `GPOS`; anything else stays in the head. **Ground parcels are rounded to the grid.** Nothing else about geometry is approximated.

`GEOM` holds the type (0 Point, 1 LineString, 2 Polygon, 3 MultiPolygon, 4 MultiPoint, 5 MultiLineString), then the counts from the outside in: positions of a line; rings and the positions of each; polygons and for each its rings and their positions. Rings are written without their closing position. The sections come in the order vegetation, buildings, geography, street_lighting, outdoor_advertising, context, street_lighting_context, shorelines.

`LAND` is the same for `land_cover`, with 8 added to the type of a **trimmed parcel**. A tile is given every parcel near it, but paints only its square and a 100 m margin. A run of vertices that all lie beyond one side of that window is left out but for its first and last: the line between those stays beyond the side too, so the fill in the window is exact ([harness/parcel_trim.py](../harness/parcel_trim.py)). After the counts of a trimmed parcel comes, per ring, 0 for a whole ring, or the number of vertices of the whole ring and the runs kept, left out, kept, ... until all the ring's positions here are placed. Every vertex stays in at least one tile; `reassemble` and the parents of the level-of-detail tree join the pieces by these numbers.

## Trees

When every tree of a tile is a Point on the grid with an order and flat properties, `vegetation` in the head is `{count, templates, ids}`. A template has the properties that are not numbers, the names of those that are, a decimal scale for each (0 for whole numbers) and an `id` prefix, or null. `TREE` names each tree's template; `TNUM` has the orders of all trees, then column by column the numbers of each template's trees, each minus the one before. The identifier of a surveyed tree follows from its position, `<prefix>-<longitude x 1e6>-<latitude x 1e6>`; others are in `ids`.

## Terrain

`terrain` in the head keeps its window and gains `scale` (100 or 1000 per metre); a grid that does not fit one of these exactly stays in the head. A sample is predicted from its western, northern and north-western neighbours as `(3 w + 3 n - 2 nw + 2) >> 2`, in the first row by the western one, in the first column by the northern one.

A tile's window covers everything the tile owns, so one long road can stretch it over kilometres. In windows of 4,096 samples or more, blocks of 16 x 16 samples farther than 80 m from the tile square and from everything the tile draws or looks at are absent. `terrain.absent` counts their samples. For the prediction, and in the browser, an absent sample repeats its western neighbour (in the first column the northern one); in Python it is `None`.

## Packs

[Tile packs](BUILD.md#fewer-files-to-publish) of binary tiles come in pairs, like those of JSON tiles. The render pack is `pack-<column>-<row>-<hash>.ctb`: `CTPK`, version 1, three zero bytes, then the render files of the members one after the other, with nothing between them. The properties pack stays a JSON array. The manifest has the byte range of each member.

## Checks

Files are named by the SHA-256 of their bytes, as JSON tiles are, and `./city verify` checks them the same way. A `--tiles` build, and `verify --against`, decode every new tile and compare it with the scene: exactly, after rounding the scene's mesh coordinates and parcels to the units above with separate code. The manifest says `binary_tiles: {version, mesh_units_per_m}`. A tile's entry has `json_bytes`, the size of its record as JSON, next to `bytes`: on phones the viewer predicts what a tile will cost in memory from that size (`renderSize` in [game/src/tiles.js](../game/src/tiles.js)), and a binary file is far smaller than what it builds.

## Serving

Compression still matters: numbers take about half their size again off with gzip, Brotli or Zstandard. Hosts compress by content type, and `application/octet-stream`, the usual guess for an unknown extension, is commonly left out. Serve `.ctb` under a type the host compresses. Cloudflare [lists its types](https://developers.cloudflare.com/speed/optimization/content/compression/); `application/x-protobuf` is the one for binary data. With a [`_headers` file](DEPLOY.md):

```text
/generated/:scene/*.ctb
  Content-Type: application/x-protobuf
```

The viewer does not look at the type. Check a published tile once:

```sh
curl -sI -H 'Accept-Encoding: zstd, br, gzip' https://example.com/generated/harbor-tiles/tile-0-0-….ctb | grep -i content-encoding
```
