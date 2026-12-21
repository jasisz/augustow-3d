# Read a Tyaicoon scene

[Home](../README.md) · [Build guide](BUILD.md) · [Package and deploy](DEPLOY.md)

## Start with the manifest

Read the integer `version` from `scene.json` before reading any features. Version 1 stores district features together. Version 3 groups them into square tiles. A consumer should reject unfamiliar versions explicitly.

| Path relative to a district | Purpose |
| --- | --- |
| `scene.json` | District metadata, features and references to optional companion files |
| `sources.json` | Source descriptions, hashes of direct inputs and the SHA-256 of the scene |
| `stages.json` | Local build diagnostics including code dependencies, timings and cache hits |
| `preview.svg` | Optional drawing that illustrates footprints and approximate roof families |
| `traffic-network-*.json` | Directed lanes, movements, crossings, controllers and platform bindings |
| `transit-*.json` | Scheduled trips, route geometry, calls, block ordinals and unmatched stops |

Read companion paths relative to their manifest. When distributing output, keep the full set of referenced files with the source credits. You can omit local diagnostics. The CLI accepts trusted local profiles. Check paths, source rights and file sizes before importing an unfamiliar dataset.

## District features

The bounding box uses west, south, east, north. GeoJSON positions use longitude, latitude. Building heights and terrain are metres. The local model frame uses **x east, y up, z south**. A building may extend beyond the district boundary.

- `buildings.features` contains footprints, stable feature IDs and height evidence. A fabric record describes an ordinary building's family and roof, the `rule` and `evidence` behind the family, and optionally its `form`, `variant`, `label`, `wall_color`, `basis` (`finish` or `structure`, what a supplied exterior fact stood on), `use` (`{value, basis: "supplied"}`, only when a host supplied the use the rules read; the mapped use is recomputed from the map) and `facts`. `facts` holds the [building facts](BUILD.md#building-facts) a city supplied and the rules used, each as `{value, status, source}` under `year_built`, `wall`, `finish`, `renovated`, `renovated_year` or `floors` (a `floors` entry that disagrees with the scene's storeys adds `conflict`, `{scene, basis}`; a `finish` no rule takes adds `unread: true`). `year_built` and `year_source` appear when the map or a facts file gives a construction year, and `year_built_status` when a facts file does. The build stores `metrics.buildings.fabric_facts`, `fabric_basis`, `fabric_unread_finish` and `fabric_fact_records` (with `rejected`, `rejected_by`, `rejected_by_basis`, `parts` and `rejected_records` when a [record was rejected](BUILD.md#check-the-records)) only with a facts file (`building_facts_file`), `fabric_reviewed_skipped` only when a profile's [reviewed contexts](BUILD.md#guard-reviewed-places) refused a rule and `fabric_reference` only with a `fabric_reference_file` (a district build adds `partial` and `min_not_checked`). Older scenes without these keys remain valid.
- `architecture` contains optional models. Join each `target` to a feature ID. Translate the model's local parts using its geographic `origin`.
- `geography.features` includes roads, paths, crossings, platforms, bridges, piers and water. Select by `properties.kind`.
- Optional `hydrography.features` stores surfaces, channels, routes and service piers in WGS84. A district or tiled scene can be inspected with `./city water`. See the [water guide](WATER.md) for evidence, geometry and seasonal behaviour.
- `vegetation` and `land_cover` separate individual trees from surface polygons.
- Both scene versions support an optional [`experience.seasons` calendar](BUILD.md#time-and-transport) with four annual start dates. The legacy menu switch `true` also works.
- `terrain` stores a row-major elevation grid. `experience` records a suggested starting view and limits. `clock` is optional. `language` (optional, for example `pl`) is the language of the interface. `page_title` (optional) names the browser tab and shared links. `search` (optional) points to the search index, described below.
- `airfield_lights` is optional (areas with an `airfield` block): runway, taxiway and approach lights and PAPI units as compact rows, not features. The layer is `{version, columns, kinds, colours, statuses, rows}`; its summary (counts by kind and status, the PAPI rows, what was dropped) is in `metrics.airfield_lights`. A row is `[id, lon, lat, kind, bearing, fwd, back, angle, status, angleStatus]`. `kind` indexes `kinds` (`rwe` runway edge, `rwc` runway centre line, `rwt` threshold and runway end, `tdz` touchdown zone, `txe` taxiway edge, `txc` taxiway centre line, `als` approach lights, `papi`). `bearing` is the true bearing of the light's axis in degrees. `fwd` is the colour an observer on the +axis side sees (ahead of the light along `bearing`) and `back` the colour from the -axis side, each an index into `colours` (`none` means not visible from that side). A runway light's axis runs along the runway from the way's first node to its last, so the colour for a pilot landing toward the last node is `back`; a PAPI unit's axis is the direction of a landing aircraft and only `back` shows. `angle` is a PAPI unit's transition angle in degrees (a pilot higher than this sees white, lower sees red), else `null`. `status` indexes `statuses`: `Observed` for a mapped `aeroway=navigationaid` position, `Estimated` for a light placed by a rule; `angleStatus` is the status of the angle (`Observed` when tagged, `Derived` from the glide path of `airfield.papi_deg`), else `null`. See [Lights and PAPI](BUILD.md#lights-and-papi).
- `geometry` is optional: viewer geometry settings copied from the configuration (`roof_detail`, `roof_tolerance_m`; see [the geometry audit](GEOMETRY-AUDIT.md#what-the-generator-does-about-it); [refine](REFINE.md#carry-the-viewer-geometry-settings) can set it on an existing atlas).
- `bench` is optional and not written by the build. Its `stops` list names the views that `?perf=report`, `?bench=1` and `game/scripts/bench.mjs` fly on a tiled scene (`name`, `lon`, `lat`, `distance_m`, `heading_deg`, `tilt_deg`, optional `hour`, the fields of `experience.home`). Without it a tiled scene gets a route derived from its home view. See [Bench stops](../game/README.md#bench-stops-on-a-tiled-scene).

Read the status together with the method and source. **Observed** means a source recorded the attribute. **Derived** means it was calculated from evidence. **Estimated** marks an inference or uncertain measurement. **Synthetic** marks an invented input or fallback. A synthetic example uses OSM-style identifiers to exercise the parser. Its IDs do not refer to real mapped objects.

### Landmark wall patterns

Any part in `architecture[].parts`, including a merged `mesh`, can set `"pattern": "brick"`, `"pattern": "timber"` (horizontal boards) `"pattern": "timber_upright"`, or boards set aslant with `"timber_rise"` and `"timber_fall"` (rising or falling to the right as one faces the wall; the two halves of a herringbone gable). Omit the field for a plain finish. The pattern shades the part's existing colour on near-vertical faces. Brick courses are 0.27 m high with staggered joints every 0.65 m. Timber boards are 0.20 m high. Both fade at a distance.

The `estate_block` recipe builds stepped blocks of flats: a ground-floor base on the whole footprint, bodies of different heights, mansards, and vertical stacks of windows, balconies and staircase windows that land on whichever wall stands there. Its parameters are listed in `harness/landmark_estate.py`.

The `town_house` recipe accepts the same names as `"walls"` in `params`. Other recipes can pass `pattern="brick"` or `pattern="timber"` to a model primitive or a surface helper. On a prism, the pattern applies only to the walls. Render tiles retain the full parts array.

### Repeated ground details

Cemetery polygons have `kind: "memorial"` and `structure: "cemetery"`. The [grave field](BUILD.md) uses architecture parts of `kind: "instances"`. Each holds a prototype in `parts` (plain landmark primitives with their own colours) and a list of `placements`. Each row is `[x, z, yaw, scaleX, scaleY, scaleZ, lean]`. Scale the prototype along its local axes, rotate around Z by the lean and then around Y by the yaw, both in radians. Translate by x east and z south in metres from the model origin and use terrain height there. The owner tile retains all placements. The viewer groups them spatially, draws them up close with the ordinary landmark material and omits them from distant parent tiles.

### Road surfaces

Road features carry the OSM `surface` tag. A crossing's optional `roadSurface` comes from the same road as its width and bearing. The viewer omits lane paint and zebra stripes on loose surfaces. Stone patterns and colours are estimates. Generic `paved` uses the asphalt finish. Missing or unknown tags retain the original asphalt mesh and class-based map colour.

In the optional municipal base, `road_surfaces[class][i]` is the tag for `roads[class][i]` after clipping and quantisation. A null value, a missing class or a missing `road_surfaces` field uses the class colour. Widths and casings still follow road class.

## Load a tile

After running `./city build harbor --tiles`, try this from the checkout.

```python
import json
from pathlib import Path

folder = Path("generated/harbor-tiles")
manifest = json.loads((folder / "scene.json").read_text())
assert manifest["version"] == 3 and manifest["kind"] == "city-tiles"
for tile in manifest["tiles"]:
    geometry = json.loads((folder / tile["file"]).read_text())
    details = json.loads((folder / tile["props"]).read_text())
    for building in geometry["buildings"]:
        extra = details.get("buildings", {}).get(building["id"], {})
        print(tile["column"], tile["row"], building["id"], extra)
```

Tile indices increase east and south from the manifest's `origin`. Read `tile_size_m` from the manifest. The default is 500 m. The examples use 125 m. An object's owner tile can contain geometry crossing its borders. Nearby roads may also be copied as context. Count owned records when calculating totals.

For a lossless join of the supported feature collections, use `harness.scene_tiles.reassemble(folder)`. It returns the manifest, collections indexed by feature ID, and architecture indexed by target. Geometry and descriptive records can contain nested attributes, so a shallow dictionary update is insufficient.

A tile's render file carries the light rows it owns as `airfield_lights[]`, the rows of the lights standing in its square (the manifest has the column legend, the colour table and the `count`; a tile entry's `counts.airfield_lights` appears only for a tile with lights). The rows of the far set are not in a tile (below). A row whose square has no tile is in the unplaced file, which the game does not read; the build clips lights to the area, whose squares all have tiles, so the manifest's `airfield_lights.unplaced` count is 0 and the build summary names any other case. The `statuses` legend (`Observed`, `Derived`, `Estimated`) is not rewritten for a synthetic source, so the status indexes of the rows keep three meanings. `harness.scene_tiles.reassemble_rows(folder)` joins them back into `{"airfield_lights": {id: row}}`, and `./city verify harbor-tiles --against harbor` compares them with the scene's rows as it does the feature collections. Scenes without the layer carry no trace of it: no manifest entry, no count, and no line in the manifest's layer index, so a bundle of an area without an airfield is byte-identical to one built before the layer existed. **The far set.** The game shows the leaf tiles as parent tiles beyond about 1.2 to 1.6 km, and parents carry no lights, so the lights that must be seen from far away (a PAPI is for a pilot 3 km out) are kept in `scene.json`, which is always loaded and needs no request: `airfield_lights.far` is a list of rows of the same columns, with `farBytes` and `farGzipBytes` (its size as JSON), and `farAirfields` ({rows, of, step, over} per airfield). It holds, per airfield, every PAPI unit, threshold and runway end row and approach light, every runway edge light, every 2nd centre line light and every 3rd taxiway edge light (the last of a row is always kept); the touchdown zone and taxiway centre line lights are in the tiles only. An airfield is the rows chained within 2.5 km of one another. At most 600 rows per airfield (`FAR_MAX_ROWS`): above that the steps of the thinned kinds grow (`step` in `farAirfields`, the build summary says so) and PAPI units and threshold rows are never thinned. The size therefore grows with the number of airfields, not districts or windows. The tiles carry exactly the other rows, so the far set and the tiles together are the full set and no light is in both; `count` is the full number and `reassemble_rows` joins the far set with the tiles. When windows are joined, rows of one kind within 1 m of each other are one fixture (windows that overlap give the same mapped node the same id, `<kind>-n<osm id>`, but rule lights of a window cut by its edge can differ): the one with an `Observed` position and then the lowest id stays (`dedupe_rows`).

The collection check covers `buildings`, `geography`, `vegetation`, `land_cover`, `street_lighting`, `outdoor_advertising` and `business_signs`. Check other layers such as fountains separately in your application.

`./city verify harbor-tiles` checks referenced tile and sidecar hashes. Adding `--against harbor` also compares the reconstructed feature collections and architecture with the original scene. This check covers the feature split. It does not certify external measurements, legal rights, rendering quality or byte equality of the two scene formats.

### Piers and road bridges

The district builder imports OSM `man_made=pier` ways as geography of kind `pier`. A LineString has a `width` in metres (estimated at 1.8 when absent) and `widthStatus`. A closed way uses its Polygon footprint unless marked `area=no`. Optional `surface` and boolean `floating` retain mapped values. A short `shore_join` runs from the deck to the bank in WGS84. The viewer estimates freeboard, piles and rails. A scheduled landing remains a separate `hydrography` point with `role=pier`.

An unambiguous road crossing carries `water_spans`, pairs of start and end fractions along the axis over open water. The deck owner is the road centreline or its mapped outline. In the latter case `deck_axis` and `deck_outline_id` link the road and parallel footways, `deck_side` identifies each walkway and `deck_sides_m` gives left and right distances from the road axis to the deck edges. Approaches use `start_deck_join` or `end_deck_join`. These references keep the crossing together in tiles. The viewer estimates abutments and support spacing. Piers and bridges can carry `water_level_m`, sampled from the fitted water plane in the terrain datum. Rebuild existing districts to derive these fields.

The viewer checks the ground just inland of each bridge end and eases the approach road and vehicle heights onto the deck. Separate pedestrian ways tagged `surface=asphalt` use the light sidewalk paving on the deck unless a pedestrian finish is specified. The carriageway keeps its mapped finish. The original tags remain available for inspection.

For timber road bridges, the builder sets `bridge_material: "wood"` from OSM `bridge:material=wood`, falling back to `material=wood` when the specific tag is absent. On a single-road water crossing, the road and its outline share this field. It selects transverse planks, timber posts with two rails and rows of piles below the deck. The original `surface` stays in the scene. The viewer estimates the number and spacing of piles from the deck width and span lengths and keeps the existing grade and approach joins.

### Profiled rivers and short road seams

A surface can supply `properties.level.profile` as ordered WGS 84 [longitude, latitude, absolute elevation in metres] points in the terrain datum. The nearest centreline segment sets the cross-section, with linear interpolation along it. Use a single reach per polygon and keep successive bends separated. Check both ends against adjacent water and sample the actual deck edges above the rendered mesh. Existing planes and terrain-relative surfaces still work.

To retain a reviewed short road across a district clip, list its OSM way ID as a string in `atlas_join.whole_road_ways` and the exported feature in `atlas_join.replace_geography` on the owner. The way must intersect the district. Verify revision, access, endpoints and adjacent road ownership before applying this to a seam. Bridge spans have a separate `whole_bridge_ways` list.

## Make a place searchable

Add `"search_file": "search.json"` to an area file. The build then writes `search-<hash>.json` beside the scene, and the viewer loads it when a visitor first opens the search. House numbers come from the OpenStreetMap extract and are listed only where the scene has the building. Streets, waters, piers and building names come from the scene. A modelled building is shown from its `front` anchor, any other from its own street. A street sign such as `Rope Walk (now New Street)` makes the addresses of New Street answer to both names.

`search.json` holds what only the city knows. All fields except `version` are optional.

| Field | Meaning |
|---|---|
| `version` | `1` |
| `kinds` | `[kind, pattern]` pairs. A building is listed only when its name matches one, so shops and firms stay out. See `KINDS` in [search_index.py](../harness/search_index.py) |
| `skip` | Patterns of names to leave out |
| `rename` | Better names for the result list |
| `aliases` | Extra words that find a name |
| `words` | Short forms: `{"st": "saint"}` |
| `optional` | Words a visitor may add or leave out |
| `featured` | Beginnings of the names offered before anything is typed, in order |
| `places` | `name`, `kind` and either `building` (left out when the scene lacks it) or `lon` and `lat`. Optional: `distance_m`, `heading_deg`, `aliases` and `only` (a list of area IDs) |
