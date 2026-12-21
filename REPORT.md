# Cemetery plots in Tyaicoon

The existing `grave_field` recipe now runs for mapped `landuse=cemetery` and `amenity=grave_yard` polygons, including multipolygons with holes. A catalogue entry for a site still takes precedence. Existing recipe parameters remain available. The [build guide](Tyaicoon/docs/BUILD.md) describes the area defaults and site overrides.

## What changed

The previous recipe tested only plot centres. Rows could cross walks, and markers beyond the end of a slab started at slab height, leaving them apparently suspended. Widely spaced, repeated boxes made that particularly visible in Augustów.

- Rows follow a long interior walk or the longest boundary edge unless the author supplies a bearing. The site ID, row and column seed small changes in position, angle, dimensions and appearance. Typical plots measure 1 × 2.2 m with about 0.8 m between them.
- The entire rotated footprint must fit inside the inset boundary and clear paths, roads, buildings, trees and authored monuments. Family plots occupy two spaces. Walks have at least 1.5 m of clearance from their centreline, with extra room for wider ways.
- Kerbs frame slabs or grass. Markers now stand on their bases. The models include shaped headstones, stone and iron crosses, dark lanterns, light and dark stone, family graves and occasional tall monuments. The `old` style leaves more grass exposed and uses more crosses. Jewish sites use only narrow, weathered upright stones, some leaning. The mapped Jewish religion takes precedence over the area's historical style.
- The tile worker builds shared prototypes and places each grave as one rigid unit at the local ground height. Three.js draws each group with `InstancedMesh`, using the standard landmark material, shadows and snow handling. Groups switch off at about 320 m from their centre and are omitted from coarse parent tiles.

## Augustów

I adjusted the existing Catholic cemetery entry to use closer rows and fewer empty plots. The historical profile uses the smaller Catholic boundary and the pre-war style. It excludes the Soviet war cemetery that the study dates to 1949. Both study generators preserve these settings.

| Exported view | Sites with plots | Plots | Catholic cemetery | Closest plot edge to a path centreline |
| --- | ---: | ---: | ---: | ---: |
| Present day | 6 of 6 | 13,674 | 11,130 | 1.5037 m |
| Historical | 6 of 6 | 14,041 | 7,896 | 1.5018 m |

I reconstructed the rotated plot footprints from both tile exports. All fit their mapped sites. I found no overlapping pairs and no intersections with paths, roads, buildings or tree positions. The present-day plots also cleared the existing Waryńskiego memorial. The larger historical Jewish cemetery contained 3,765 matzevot, including 956 leaning stones, with no slabs or crosses.

## Verification

From `Tyaicoon/`, both test suites passed and both requested scenes ended with `Verified`.

| Command | Result |
| --- | --- |
| `.venv/bin/python -m unittest discover -s tests` | 797 passed |
| `cd game && npm test` | 743 passed |
| `./city build ../augustow-study/area.json --tiles` | 5,600 tiles verified |
| `./city build ../augustow-study/area-dawny.json --tiles` | 2,460 tiles verified |

The historical rebuild reused all 11 stages and all 2,460 tile pairs with the same scene hash. The Harbor and Orchard example tiles also verified against their source scenes. The game tests exercise worker transfer, terrain placement, shadows, distance switching and omission from parent tiles. The present-day Catholic cemetery used 11 shared prototypes for 11,130 placements, with about 0.78 MB of geometry and instance buffers.

## Limits

The grave positions, counts and designs are illustrative. The map supplies the grounds and obstacles. Individual burials have not been surveyed.

I inspected offline software renders of the three styles using the exported Three.js geometry. Headless Chrome aborted in the sandbox and the approval request for a retry failed. I could not verify the live WebGL appearance, snow cover or frame rate in a browser.
