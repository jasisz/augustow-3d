# Rynek Zygmunta Augusta, Augustów, Poland · Work log

**5/19 planned tasks complete** · 5 active · 1 blocked · 0 skipped · 1 in backlog

Task counts exclude skipped work and backlog. They do not measure geographic coverage.

## Resume

- **survey** · active · Review the fountain and monuments on the Rynek
- **water** · active · Compare both banks and the bridge with an orthophoto; decide on a boat service
- **buildings** · active · Review tier-2 tower gables, aisle arcade band and colours against photos; sample ordinary roofs
- **transit** · blocked · Ask the operator or find a licensed feed
- **stories** · active · Open each card in the game and test its link
- **intro** · active · Check framing with ?intro=3 on desktop and phone

## Work by stage

| ID | Task | Status | Units | Last note | Next step | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| brief | Place, date, boundaries and recognisable views | done |  | First area: Rynek Zygmunta Augusta, basilica and the Netta reach, bbox 22.974 53.8412 22.988 53.8482, summer 2026. Recognition checks: park layout of the Rynek, twin-tower basilica, river with the Mostowa bridge. |  | area.json |
| research | Source availability, coverage and reuse terms | todo |  |  |  |  |
| survey | Buildings, landmarks, street furniture and local inventories | active | 1/2 | Survey run: 121 candidates, 1 fountain, 3 education sites, 0 fuel. Basilica ranks first. | Review the fountain and monuments on the Rynek | survey/inventory.json |
| terrain | LiDAR, ground and coverage gaps | done |  | terrain.json: 185 x 157 samples at 5 m from GUGiK NMT 1 m (2025-05-13), 122.2-128.8 m PL-EVRF2007-NH. |  | gugik/coverage.json |
| water | Water surfaces, banks, flow, crossings and seasonal navigation | active | 1/3 | River surface and directed channel present in district and tiles (./city water with both expectations). | Compare both banks and the bridge with an orthophoto; decide on a boat service |  |
| buildings | Ordinary roofs, landmarks and courtyards | active | 2/3 | 967 of 978 heights derived from NMPT minus NMT (7 canopy fallbacks to the median, 11 too small). Basilica rebuilt with the new cross_church recipe from measured sections and Commons photos; compared in views/v4-*.png. | Review tier-2 tower gables, aisle arcade band and colours against photos; sample ordinary roofs | views/v4-front.png |
| streets | Roads, crossings, bridges and signals | todo |  |  |  |  |
| details | Fountains, art, schools, shops, parks and lighting | todo |  |  |  |  |
| traffic | Typical vehicles, demand and lane behaviour | todo |  |  |  |  |
| transit | Timetable, fleet, stops and route checks | blocked |  | No official GTFS for ZKM Augustów; unofficial Transitland feed returned 403. | Ask the operator or find a licensed feed |  |
| stories | Verified facts, stories and sources | active | 8/8 | 8 cited cards (basilica, Albatros, Rynek 3/8/28, 3 Maja 12/16, Mostowa bridge) from the BIP heritage programme, Studia Ełckie and the city canal folder. | Open each card in the game and test its link | stories.json |
| intro | Opening subject, greeting and camera | active | 1/2 | Opening on the basilica, bearing 25, Polish greetings. | Check framing with ?intro=3 on desktop and phone |  |
| credits | Contributors, artwork and source register | todo |  |  |  |  |
| build | Cold build, cache, tile verification and second area | todo |  |  |  |  |
| review | Desktop, phone, day, night and comparison views | todo |  |  |  |  |
| release | Package, credits and publication decision | todo |  |  |  |  |
| heritage-four | Water Authority, canal museum, Zasztowt villa and chapel | done | 4/4 | Four town_house entries compiled from local OSM, the 2025 lidar sheets and 16 Commons references. Compared the port, museum, villa and chapel from three angles each. Museum canopy and villa orientation are the main uncertainties. 288 tiles verified, 3621 facts and 8 stories, 287 tests passed. The separate tools/landmark_townhouse.patch tested in a writable engine copy rounds the chapel shafts and balls. Stock engine retains square profiles. Offline views, no live server changes. |  | views/heritage-four |
| surfaces | Street surface rendering | done | 2/2 | Compared offline street and aerial renders of Mostowa setts and tagged Młyńska asphalt. Audited all 905 road features and both loose-surface crossings. The original 937-tile district passed reconstruction and budgets, with 4833 facts and 8 stories. The cold and warm hashes match. Tested the municipal base separately. 289 Python and 447 viewer tests passed. Browser launch failed, so live WebGL filtering remains unverified. The study bounds expanded during review. |  | views/surfaces/README.md |
| grave-field | Illustrative cemetery plots in both views | done | 2/2 | Both tiled views verified. Checked 27,715 illustrative plots for clearance and inspected offline renders of the three styles. Live WebGL remains unverified. |  | ../REPORT.md |

## Backlog

| ID | Task | Status | Units | Last note | Next step | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| city-data | Whole-city inputs: 58 GUGiK sheets and the podlaskie PBF | backlog |  | Queue in city/queue.txt downloading to city/gugik; boundary relation 3086462 saved as city/city.geojson | Verify sizes, then plan municipal coverage |  |

## History

- 2026-12-21T10:04:23+00:00 · grave-field · done · progress — 2/2 · note — Both tiled views verified. Checked 27,715 illustrative plots for clearance and inspected offline renders of the three styles. Live WebGL remains unverified. · evidence — ../REPORT.md
- 2026-12-21T09:50:52+00:00 · grave-field · active · progress — 1/2 · note — Mapped cemetery outlines now use the grave_field recipe. Tests cover clearance, pre-war crosses and upright matzevot. Individual graves remain illustrative. · next step — Verify the tiled current and historical districts and inspect the rendered models. · evidence — ../Tyaicoon/tests/test_grave_field.py
- 2026-12-18T15:37:15+00:00 · surfaces · done · progress — 2/2 · note — Compared offline street and aerial renders of Mostowa setts and tagged Młyńska asphalt. Audited all 905 road features and both loose-surface crossings. The original 937-tile district passed reconstruction and budgets, with 4833 facts and 8 stories. The cold and warm hashes match. Tested the municipal base separately. 289 Python and 447 viewer tests passed. Browser launch failed, so live WebGL filtering remains unverified. The study bounds expanded during review. · evidence — views/surfaces/README.md
- 2026-12-18T15:32:49+00:00 · surfaces · active · progress — 1/2 · note — Original 937-tile build verified with 4833 facts, 8 stories and zero over-budget leaves. Checked packed surfaces in the municipal painter and varied the sett shading after comparing offline street views. · next step — Check final overhead and street comparisons and repeat regression tests. · evidence — district.osm
- 2026-12-18T15:23:11+00:00 · surfaces · active · progress — 0/2 · note — Matched Mostowa setts and the nearest tagged Młyńska asphalt in the local extract. The tiled district has no separate municipal base. · next step — Compare street and aerial renders and verify the municipal painter separately. · evidence — district.osm
- 2026-12-18T13:26:10+00:00 · heritage-four · done · progress — 4/4 · note — Four town_house entries compiled from local OSM, the 2025 lidar sheets and 16 Commons references. Compared the port, museum, villa and chapel from three angles each. Museum canopy and villa orientation are the main uncertainties. 288 tiles verified, 3621 facts and 8 stories, 287 tests passed. The separate tools/landmark_townhouse.patch tested in a writable engine copy rounds the chapel shafts and balls. Stock engine retains square profiles. Offline views, no live server changes. · evidence — views/heritage-four
- 2026-12-18T13:13:44+00:00 · heritage-four · active · progress — 0/4 · note — Matched entrances and elevations to local OSM and 2025 lidar. Canopy obscures the museum, the villa view is inferred and the chapel is on sheet N-34-82-B-d-4-3. · next step — Compile the four town houses and compare views against the dated photographs · evidence — ../augustow-study/references/city
- 2026-12-18T10:46:47+00:00 · buildings · active · progress — 2/3 · note — 967 of 978 heights derived from NMPT minus NMT (7 canopy fallbacks to the median, 11 too small). Basilica rebuilt with the new cross_church recipe from measured sections and Commons photos; compared in views/v4-*.png. · next step — Review tier-2 tower gables, aisle arcade band and colours against photos; sample ordinary roofs · evidence — views/v4-front.png
- 2026-12-18T10:46:47+00:00 · terrain · done · note — terrain.json: 185 x 157 samples at 5 m from GUGiK NMT 1 m (2025-05-13), 122.2-128.8 m PL-EVRF2007-NH. · evidence — gugik/coverage.json
- 2026-12-18T10:37:33+00:00 · city-data · backlog · note — Queue in city/queue.txt downloading to city/gugik; boundary relation 3086462 saved as city/city.geojson · next step — Verify sizes, then plan municipal coverage
- 2026-12-18T10:37:33+00:00 · intro · active · progress — 1/2 · note — Opening on the basilica, bearing 25, Polish greetings. · next step — Check framing with ?intro=3 on desktop and phone
- 2026-12-18T10:37:33+00:00 · transit · blocked · note — No official GTFS for ZKM Augustów; unofficial Transitland feed returned 403. · next step — Ask the operator or find a licensed feed
- 2026-12-18T10:37:33+00:00 · stories · active · progress — 8/8 · note — 8 cited cards (basilica, Albatros, Rynek 3/8/28, 3 Maja 12/16, Mostowa bridge) from the BIP heritage programme, Studia Ełckie and the city canal folder. · next step — Open each card in the game and test its link · evidence — stories.json
- 2026-12-18T10:37:33+00:00 · buildings · active · progress — 1/2 · note — Basilica modelled with tiered_tower: two 50 m towers, nave, wings and front (architecture.json). Colours and tier proportions are estimates. Ordinary heights still estimated pending GUGiK NMPT. · next step — Run tools/gugik_heights.py when gugik/nmpt.asc is complete; compare the basilica with a dated photo · evidence — views/v2-bazylika.png
- 2026-12-18T10:29:43+00:00 · terrain · active · note — GUGiK NMT 1 m and NMPT 0.5 m (2025-05-13 laser scan) located for sheet N-34-82-B-d-4-4; LAS index returned HTTP 500. Ground is flat synthetic for now. · next step — Download the two grids with the user's approval, build terrain_file and height overrides
- 2026-12-18T10:29:42+00:00 · water · active · progress — 1/3 · note — River surface and directed channel present in district and tiles (./city water with both expectations). · next step — Compare both banks and the bridge with an orthophoto; decide on a boat service
- 2026-12-18T10:29:42+00:00 · survey · active · progress — 1/2 · note — Survey run: 121 candidates, 1 fountain, 3 education sites, 0 fuel. Basilica ranks first. · next step — Review the fountain and monuments on the Rynek · evidence — survey/inventory.json
- 2026-12-18T10:29:42+00:00 · brief · done · note — First area: Rynek Zygmunta Augusta, basilica and the Netta reach, bbox 22.974 53.8412 22.988 53.8482, summer 2026. Recognition checks: park layout of the Rynek, twin-tower basilica, river with the Mostowa bridge. · evidence — area.json
- 2026-12-18T10:21:11+00:00 · brief · active · note — Research folder created. · next step — Confirm the area, date and recognition checks in BRIEF.md.

Generated from progress.json. Use `./city track` to record changes.
