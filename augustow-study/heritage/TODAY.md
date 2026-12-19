# Present-day streets, notes to tools/today.py

Method: eaves, ridges and roof planes are least-squares fits to the GUGiK surface model of May 2025; openings are read off Google
Street View (August 2024, reference only) by projecting footprint corners into the panorama. What was not seen is named in each entry.

## ul. Tartaczna (Lipowiec)

Done: 1, 4, 5, 6, 8, 9, 12, 13, 14, 16, 17, 18, 20, 22, 24/26, 25, 28, 36 and the shop pavilion at 23. Dom Drzewiarza (19) stays in townhouses.py.

Two old plans repeat along the street:
- the cottage, 5.8-6.1 x 10 m with its short side to the street, eaves 3.5-3.9 m, ridge 7.2-7.5 m. Hipped at 12, 13 and 17 (17 is the
  closest to the original), gabled at 1, 5, 8 and 9. The gables may be later changes; no source checked.
- the semi-detached house, about 19 x 10 m. Timber with a hipped roof and verandas at 14 and 24/26, plastered at 4/6, 16/18 and 20/22.
  No. 28 has a similar length and is probably related.

Findings to act on:
- The sawmill halls are gone. The ground of ways 440042671, 440042672, 440042683 and 440042741 is empty in Street View (August 2024) and
  0-0.4 m high in the survey (May 2025). They belong in the old view only and should leave the present-day scene.
- Street View of July 2012, at 53.85477 N 23.03694 E, still shows the site: a hall with a low grey barrel roof and a long band of
  windows north of the street, a hall with a red-brown barrel roof south of it with blue and white additions, and a tall free-standing
  brick chimney behind. Plank fences stood on both sides of a street paved with hexagonal slabs. Matching them to 440042741 and 440042671 is a reading of one view.
- Way 1492635369 is a new block of flats (about 16 m high), under construction in August 2024; 1492635364 is a new low house.
- Municipal list "Tartaczna 24 i 26" is the pair on ways 440042787 and 440042781. OpenStreetMap gives number 24 to the gabled villa on way 440042737.
- No. 4 is 3 m wider and no. 36 stands about 1 m off compared with the mapped outlines; both models follow the survey.

Left out: 2 (blurred in Street View), the post-war and recent houses 3, 7, 10, 11, 15, 17A, 24 (villa), 30a, 34, 38, 40, 42, the school (21),
the fire station (27), and 32, an old-looking house with a green roof that trees hide almost entirely.

## ul. Chreptowicza 5-13

Done: 5 (way 244143004), 7 (244143002), 9 (244143007), 11 (244143006), 13 (244143005), all as `estate_block`, class `_Flats` in tools/today.py.

Two plans, four storeys and 13.2 m high, with a separate accent colour for each block (5 maroon, 7 coral, 9 orange, 11 green, 13 lime):
- long block (5, 9, 13), 29 m deep with its end to the street: two staircases on the west, a single and a double balcony stack on the
  east, one stack at the street end, no windows in the north gable or in the pieces of wall around the street corners;
- short block (7, 11), 16.5 x 10 m along the street: one staircase on the north, a double balcony stack to the street, blank ends.

Sources that show the blocks free of trees: Google Street View of September 2024 at 53.83743 N 22.97509 E and 53.83753 N 22.97370 E, and
user panoramas of July 2019 at 53.83722 N 22.97571 E and 53.83698 N 22.97661 E (no. 13 was then still bare concrete panels).

Not seen: both ends of 7, the east end of 11, the north gable of 13, the east side of 13 since its plastering, the upper west side of 9.
No. 13 stands about 0.6 m south and 0.4 m east of its mapped outline in the survey; the model keeps the outline and moves the openings.

## ul. Rajgrodzka, from ul. Polna to ul. Kwaśna

Done, north-east side: 2 (way 250102552), 4 (250102560), the garage beside it (439610499), 6 (439609953), 6A (439609913), 8 (439610312),
10 (439609624), 12 (439610343), 12A (439610482), 14 (439610408), 14A (439610539), 16 (439610478), 18 (439609681).
South-west side: Polna 8 (250102561), 1 = primary school no. 2 (228291562, `estate_block`), 3 (439610008), 3A (439609924), 5 (439609715),
7 (439610263), 9 (439610238), 11 (439609919), 13 (439609851), 15 (439610383), 17 (439609599), 19 (250098892).

The ordinary house here is 9-11 x 7-9 m, one storey, ridge along the street at 7-8 m; half of them have clipped gables (2/4, 8, 9, 10).
Three cube houses (3A, 6, 18) have a low roof hipped on one side only: drawn as a hip part and a gable part over each other.

Street View is from September 2024. Numbers 11 and 19 are hidden by thujas, so their fronts follow July 2012.

### Looks pre-war? Estimates from form only, no source checked, not dates

- Likely: 2/4, 10, 13, 15, 17 (timber, old plan, boarding, porches, panelled door).
- Possible, hidden by siding or plaster: 3, 5, 6A, 7, 8, 9, 12, 19. Form of an old cottage, but a house of about 1950 can look the same.
- Uncertain: 14/14A (bare brick, arched lintels; could be late 1940s or 50s), 16 (rebuilt with a dormer).
- Post-war: 1, 3A, 6, 11, 12A, 18, Polna 8, the garage beside 4.

### Outlines against the survey

Numbers 10, 14, 14A and 16 stand 1.0-1.2 m nearer to the street and 0.6-0.8 m further west than their outlines; the models follow the survey and
hide the outline under a flat strip 12 cm high. The outline of 13 reaches 2.2 m too far west. The lean-to of 2 is not on the map.

Left out: 15A and the sheds in the back yards.

## Cinema and schools (batch 4)

The OSM ways of the schools given at first are the school grounds; the entries target the buildings on them.

| Building | Way | Looked at | Main estimates |
|---|---|---|---|
| Kino Iskra, 3 Maja 38 | 245150840 | Street View 2024-09, three sides | left side towards the yard, roof vents, posters as plain colours |
| SP 3, Mickiewicza 1 | 228291561 | Street View 2024-09, two street sides | courtyard, sports hall windows, windows behind spruces; hall roof is symmetrical here and is not in reality |
| SP 4, Konopnickiej 5 | 228291565 | Street View 2024-08 from four sides | window places on the schoolyard side of the long wing, north side of the hall |
| SP 6, Tartaczna 21 | 228291563 | Street View 2024-08, Commons photo 2021 | eastern half of the rear, east end, windows behind lime trees |
| I LO, Śródmieście 31 | 244917846 | Street View 2013-05 and 2023-10, user panorama 2020-03, Commons photo 2013 | spacing of the long rows, eastern end; hall and courtyard show the look of 2013 |
| II LO, al. Wyszyńskiego 1 | 198312071 | Street View 2026-05, user panorama 2020-03 | northern side wall, ground level at the rear |
| ACE, al. Wyszyńskiego 3 | 256564962 | Commons photo 2021, Street View 2012 and 2023, user panorama 2019 | all walls towards the rear yard, workshops left blank |
| Former Technical Schools (ZSZ 2), brick wing | 291358448 | four press and web photographs; no Street View in ul. Komunalna | number and spacing of windows, all levels, whole rear |
| Former Technical Schools, three-storey block | 291358449 | press photograph, Street View 2024-09 from ul. Tytoniowa | windows, rear, low part |

Not modelled: the dormitory (198312070) and the sports hall (405417898) beside ACE.

Possibly from before 1940, no source found yet:
- 291358448: yellow brick barracks with stepped parapets. The press calls the building historic; readers' comments name the Krechowiecki Uhlans. Worth checking for the "Dawniej" view.
- 198312071: hipped tile-pattern roof, arched doorways and dormers; could also be from around 1950.

## Ul. Kilińskiego (batch 5)

Looked at in Street View of September 2024 (visual reference only); roofs from the GUGiK surface model and orthophoto. Openings were measured
from the pictures and then compared with them from the same camera places; they are good to about 0.3-0.5 m.

| No. | Way | What it is | Main estimates |
|---|---|---|---|
| 2 | 245884134 | low plastered house with a carved porch | window inside the porch, steps, rear |
| 4 | 245884133 | two-storey white cube | left two thirds of the front (thujas), sides, rear |
| 5 | 245936021 | white house with a covered terrace | wall behind the terrace, gable window places, rear |
| 6 | 217424483 | crèche (Żłobek nr 1) | right half of the front (trees), ends, rear, low wing |
| 8 | 245936020 | small red-brown boarded house | door, second front window, left gable, rear |
| 8A | 245936022 | boarded block of flats with a loggia | openings inside the loggia, rear |
| 10A | 245946323 | kindergarten (Przedszkole nr 4) | far part of the right wing (spruces), sides, rear; mural only hinted at |
| 11 | 245272605 | long mint house with a timber porch | right gable window, rear |
| 13 | 245274373 | narrow grey two-storey house | left side, rear, entrance |
| 15 | 245946319 | **gone**: bare ground in the survey, fenced gravel lot in 2024 | drawn as a flat patch; should be removed from the map |
| 16 | 245946331 | old cottage with a glazed veranda | left side, rear, rear wing |
| 17 | 245946327 | unfinished concrete house | third floor, right side, rear, roof details; the cut-off corner is drawn square |
| 18 | 245946322 | green boarded house | rear |
| 19A | 245946321 | dark brown half of a long timber house | left front window, rear |
| 19 | 245946325 | the other half, in pale siding | ground floor of the gable, entrance, rear |
| 20 | 245946324 | long dark brown boarded house | dormer windows, rear buildings |
| 21 | 245946332 | buff brick house with a hipped roof | garage side, long sides, rear |
| 22 | 245946330 | apartments, gable closing the street | both sides, rear |
| 23 | 245946329 | white villa with a terrace bay | openings behind the terrace, left side, rear |
| 25 | 245946334 | symmetrical cottage with a porch | rear part's windows |
| 27 | 245946326 | cream house with board shutters | left front window, doors, rear |

Already in townhouses.py: 10 and Sienkiewicza 7.

### Outlines against the survey

21 is mapped as a U; a full house 8.6 x 18.3 m stands there and reaches 9 m nearer to the street. 5 has a shop bay 2.6 m before its outline, 4 is
2 m deeper than mapped, 11 is 1 m longer on the right, 25 has a low rear part that the map lacks.

### Looks pre-1940 (from the looks only, no source found)

- 2: plaster with pilasters and panels, carved porch posts, on the old pavement line.
- 11: long storey-high house, tall windows with transoms, steep roof, timber porch.
- 16: cottage with a central glazed porch, clipped boarded gables, small panes.
- 18: log-house proportions, clipped gables, tall cased windows; renovated.
- 19 and 19A: one long timber house under one roof; 19 is hidden under siding.
- 20: timber core; dormers and cladding are recent.
- 25: strict symmetry, central porch, clipped gables; under siding.
- 27: storey-high house on the pavement line with old board shutters.
- 8 and 13: possible, but rebuilt or plain; least certain.

The grey house with the round gable between 15 and 17 carries the plate "15 B" (way 440237090, no address in OpenStreetMap) and is modelled: built about 1990-2010.

## No branding

Shop signs, shop names and advertising boards are not modelled. They were taken out of Kilińskiego 5, 8A and 22, Kino Iskra (hanging sign and side
banners) and Rajgrodzka 6A. Lettering that belongs to a building stays: the cinema's neon, schools, the kindergarten, house numbers.

## Ul. Sienkiewicza (batch 6)

Looked at in Street View of September 2024 (visual reference only), measured as in batch 5. Number 7 is in townhouses.py.

| No. | Way | What it is | Main estimates |
|---|---|---|---|
| 1 | 245895957 | low olive house, painted pediments over the windows, box dormer | right gable, rear |
| 2 | 245895955 | long cream corner house, clipped gables, green roof | side to ul. Kilińskiego, rear |
| 6 | 245895963 | low boarded house deep in its garden | left half of the front, sides |
| 8 | 245895964 | red boards, graphite trims, wide front gable | left gable windows, rear |
| 10 | 245895959 | two storeys, pale siding, raised middle part, rust roof | left side, rear |
| 12 | 245895958 | timber house in two colours, closed porch | place of the colour change, rear |
| 14 | 245895969 | tall white house with two gables over a brick ground floor | sides, rear, ground floor on the right |
| 16 | 245895961 | bungalow with a garage block | long sides, rear |
| 18 | 245895269 | two-household house, brick-tiled bay with a terrace | gable windows, rear |
| 18A | 245895262 | white house with a wide flush gable, green roof | right side, rear |
| 20 | 245895258 | grey cube with a terrace bay | left side, rear |
| 22 | 245895261 | small dark boarded house, orange roof | right gable, rear, window behind a tree |
| 22A | 245948033 | behind the street, only roofs seen | **all walls and windows** |
| 24 | 245895266 | long low house under creeper, diamond tiles and brown sheet | **all walls and openings** |
| 26 | 245895260 | low house in white siding | left gable, rear |
| 28 | 245895271 | white house with a small gabled dormer | gables, rear |
| 7A | 245895960 | balcony under the roof along the whole front | door, steps, sides, rear |
| 9 | 245895962 | salmon cube with a terrace bay | right side, rear |
| 11 | 245895967 | cube in white siding with a balcony bay | bay window, left side, rear |
| 13, 15 | 245895965, 245895968 | pair with loggias, ochre and grey | rear |
| 15A | 245895954 | roofed balcony along the front | left two thirds of the front (conifers), left side, rear |
| 19, 21 | 245895259, 245895275 | pair, blue-grey siding and mint plaster | sides, rear, entrance of 21 |
| 23 | 245895263 | tall grey house with two pointed dormers | sides, rear |
| 25 | 245895267 | bare cement gable to the street | sides, rear |
| 27 | 245895265 | brown boards, front gable with a timber balcony | rear wing |
| 29 | 245895264 | low cream house with a closed porch | side door, rear |
| Hoża 33 | 245893992 | villa at the roundabout with a columned porch | side towards 29, rear |

OpenStreetMap gives way 245893992 no address; the plate says 33 and the house stands on the corner with ul. Hoża.

### Outlines against the survey

14 stands about 1.8 m further left than its outline. 1, 9, 11, 13 and 15 reach 0.6-1.0 m nearer to the street, 19 and 21 stand 0.9 m further back,
8 is 1.5 m deeper. 9 and 11 have terrace bays 1.4 m deep that the map lacks.

## Ul. Żabia and ul. Polna (batch 7)

Function `_zabia` (numbers 1, 3, 3A, 5, 9, 20; 7 is in townhouses.py) and `_polna` (1-31; 8 was made with ul. Rajgrodzka).
Street View of August and September 2024 (Polna 4: August 2025), looked at again and measured against the survey. Heights of roofs come from the survey.

| No. | way | what it looks like | estimates |
|---|---|---|---|
| Żabia 1 | 250102559 | olive house with a round-topped middle gable, white arcade | rear |
| Żabia 3 | 250102557 | curved gable with a yellow panel, arcade on mauve columns | rear |
| Żabia 3A | 250102558 | two pairs of steep dormers over deep eaves | columns and doors seen at a slant, rear |
| Żabia 5 | 250102555 | long balconies under a vaulted roof, corner cut at an angle, passage | passage side, rear |
| Żabia 9 | 250102553 | two grit-plaster towers with brick strips, the right one cut to the corner | left wall, rear |
| Żabia 20 | 440236489 | narrow white house with loggias and a granite arcade | rear |
| 1 | 250102556 | mauve cube | left side, rear |
| 2 | 244874001 | long low pink house, white gable | rear; creeper on the corner left out |
| 3 | 250102551 | red-brown cottage with a middle porch | left side, rear wing |
| 3A | 1135268086 | sheds | **all walls** |
| 4 | 250102564 | unpainted wooden house, clipped gable to the street | side windows further back, door, rear |
| 9 | 250102550 | white house in an overgrown garden | **front**, left side, rear |
| 10 | 439567092 | cream villa with a very steep gable and shutters | rear |
| 11 | 439567111, 439567129 | grey-brown block in two halves | right upper windows (spruce), sides, rear |
| 12 | 439567029 | white house with a clipped tile gable | left half of the front (tree), left side, rear |
| 12A | 439567081 | cream house under dark shingles | right two thirds of the front (limes), right gable, rear |
| 13 | 439567084 | grey-green cube | right two thirds of the front (spruces), sides, rear |
| 14 | 439567060 | pale grey cube, one window a floor | sides, rear |
| 14A | 1135268057 | terrace with geraniums | terrace height, left gable, sides, rear |
| 17 | 439567121 | pale siding, bowed canopy | middle of the front (lime), sides, rear |
| 19 | 439567165 | sage-green cube with a flower balcony | right side, rear |
| 21 | 439567087 | long narrow single-slope building | left side, left part of the front (thujas) |
| 23 | 439567151 | green and beige cube with a canopy | right side, rear |
| 25 | 264420982 | tall gable with a timber balcony and truss | left side, rear |
| 27 | 439567063 | apricot gable with outside stairs | right side, rear |
| 29 | 440236716 | hidden; only the roof is known | **all walls and openings** |
| 31 | 439567027 | wide brown roof, corner porch | ground floor, right side, rear |

Way 439567129 has no address in OpenStreetMap; it is the right half of the house numbered 11.

Outlines against the survey: Żabia 1 stands 1.3 m and Żabia 3, 3A and 5 about 2 to 3 m further left (south-east) than their outlines, Polna 1 stands 1.6 m further back,
Polna 10 is 1.5 m wider on the right side.

Looks pre-1940 (form only, no source found): Polna 2 (long low town house on the old building line), Polna 3 (symmetrical wooden cottage with a porch),
Polna 4 (long wooden house with a clipped gable to the street). Ul. Żabia and ul. Polna lie outside the fitted photograph of 1944.

## The aerial photograph of 30 October 1944

`aerial1944-houses.json` says for each house of ul. Sienkiewicza and ul. Kilińskiego whether a building of the same shape stood at the spot.
The low sun from the south-west lights the south-west roof slopes. Around Sienkiewicza the houses lie about 6 m south of today's outlines, around Kilińskiego
about 8 m south-east; the streets show the same shift, so this is the fit of the photograph and not the houses.

- Yes: Sienkiewicza 2, 12, 18, 24, 26; Kilińskiego 18, 20, 25, 27. Sienkiewicza 24 is the best match: even its rear wing and the two kinds of roof agree.
- No, although the form looks old: Sienkiewicza 8, 10, 18A, 28, 29.
- Houses that stood then and are gone: a long one between Sienkiewicza 14 and 16, one partly under 14, one at 20, reaching to the edge of 22, one between 9 and 11.
- Kilińskiego 2-15B and Sienkiewicza 1 lie outside the photograph; exposure 957 of 26 October may cover them but is not fitted to the map.

`dates-today.json` holds a range of building years for every house in this file.

## Ul. Wierzbna (batch 8)

Seen in Street View of August and September 2024 (number 5 also in a 2019 panorama); heights from the national surface model, roofs from the orthophoto. The whole street lies outside the fitted aerial photograph of 30 October 1944, so nothing is claimed about 1944 here.

| No. | way | main estimates |
|---|---|---|
| 1 | 247012532 | left gable windows, rear |
| 2 | 247011864 | door and most windows (bushes), rear block |
| 3 | 247012519 | right gable windows behind a tree, rear |
| 4 | 247011862 | outside stairs simplified, rear |
| 5 | 247012526 | terrace parapet under advertising, right gable, rear |
| 6 | 247011863 | attic window of the street gable, rear; rust streaks averaged into one colour |
| 7 | 247012525 | everything below the site fence, rear |
| 9 | 247012531 | places of the windows on the left side |
| 11 | 247012520 | right side, rear |
| 13 | 247012527 | left side, rear |
| 15 | 247012529 | rear windows; the carriage passage is drawn as a dark gate, not as a hole |
| 17 | 247012521 | rear |
| 19 | 247012523 | entrances behind shrubs, right side, rear |
| 23 | 247012524 | places of the side windows, rear |
| 23A | 247012522 | left side, rear (the plate reads 23) |
| 23B | 439609774 | nearly everything but the front of the mustard part |

Outlines against the survey:

- Number 15 is mapped only as its left 9 m. The survey, the orthophoto and Street View show one house about 15 m wide reaching number 17, so the entry goes beyond the outline.
- Number 9 is the front half of a house; its rear half is way 247012530, without an address and not modelled.
- Way 247012528, the corner house right of number 17 (loggia on the upper floor, the same brick facing), belongs to ul. Nowomiejska and is not modelled.
- Way 439609774 holds two houses of different age and colour; it uses `frame_turn_deg` -18.4.

Pre-1940 looks plausible, by appearance only: numbers 3, 5, 6 and 23 (low houses on the old building line, timber or boarded). Number 1 may keep an old core under new plaster.

## Ul. Młyńska, the rest of the street (batch 9)

Seen in Street View of August and September 2024; heights from the national surface model, roofs from the orthophoto. Rear walls are estimates everywhere.

- Number 15 (245882892): the house of the mapped outline is gone. The entry shows the unfinished concrete frame that stands about 6 m further back.
- The map and the plates differ: 245882903 is 3 on the map and 2 on the plate, 245882912 carries the plate 5A. 440237286 is the corner house with the year 1950 on its gable, 245882887 its newer wing along ul. Wierzbna.
- Not visible from any street: 23B (1106006140) and 25A (440237253); their windows, doors and colours are estimates. Mostly hidden by trees: 45. Partly hidden: 21, 44, 46, 55, 57, 62.
- The joint between 56 and 58 lies further right than the map draws it.
- Lettering kept because it belongs to the building: 1950, the painted addresses of 26, 28, 30, 44 and 46, SĄD REJONOWY. Shop boards and banners are left out.
- Pre-1940 looks plausible, by appearance only: 10, 17, 18, 31, 32, 36, 39, 45, 51 and 53.

## Ul. Kościelna (batch 9)

- Number 16 (244877281) is an overgrown ruin: low walls, climbers and one chimney. The survey shows almost nothing there.
- Number 7 (244878103) is an estate block 60 m behind the street. The school at the street is way 228291561 and not part of this file.
- Number 40 (245272620) is not visible from any street; all but its outline and height is an estimate. Number 22 is wholly under climbers.
- Pre-1940 looks plausible: 20, 22, 26 and the cottage behind 30. The outline of 30 is only an addition to it.

## Ul. ks. Skorupki (batch 9)

Pictures of 2017 for numbers 10 to 21, of 2024 for the others; the courts of the estate from visitors' pictures of 2012 and 2019, so colours may have changed.

- Map and plates differ: the way with number 2a carries the plate 2, 2b is 2A, 2c is 2B and 2d is 2C with 2D. Two ways have the number 24.
- Number 17 is blurred in Street View, its front is an estimate. Number 6 was seen only from afar.
- 12A and 12C stand at an angle to their longest street side (`frame_turn_deg` 21 and 38).
- The cut corner of 2C and 2D is drawn with narrow steps, because the engine has no angled walls.
- Pre-1940 looks plausible: 7 (brick parish house, about 1890 to 1914 by its brickwork), 20, 21, 23, 24 (244878776) and 26; possible for 15, 22 and 28.

## Ul. Hoża (batch 9)

Street View of September 2024; numbers 1, 2, 2A, 2B and 3 only from visitors' pictures of February 2019.

| No. | way | main estimates |
|---|---|---|
| 1 | 245791701 | all but the side to the square |
| 2 | 217424505 | exact rhythm of windows and balconies, ends |
| 2A | 245768644 | order of windows and doors, left side |
| 2B | 245768645 | number of windows, right side, rear |
| 3 | 245791702 | all windows, door, balcony (a bush) |
| 4 | 225005371 | middle of the ground floor (trees), rear |
| 6 | 245151715 | sides, rear |
| 8 | 245880074 | rear, right side; notched corner of the low wing simplified |
| 9 | 245772041 | stairs simplified, order of doors behind the gallery, rear |
| 11, 11A, 11B, 11C, 13A | 245772613, 245772611, 245772614, 245772612, 245772615 | rear; bowed balconies of 13A drawn straight |
| 13 | 245772715 | right end (bushes), sides, rear |
| 15 | 245772717 | left half of the front (a spruce), rear |
| 17 | 245772716 | both ends of the front (trees), rear |
| 19, 23, 25 | 245893991, 245893988, 245893990 | sides, rear |
| 29 | 245893993 | left window, sides, rear |
| 31 | 245893989 | door, sides, rear |

- Number 29 looks rebuilt around 2020, judged by its materials only.
- Pre-1940 looks plausible: 13 and 17; a core of that age is possible in 6, 25 and 29.

The aerial photograph of 30 October 1944 begins at about 22.9845 E on ul. Młyńska and 22.9855 E on ul. Hoża; ul. Kościelna and ul. ks. Skorupki lie outside it. No house of the two streets fits a lit roof well enough for a yes.
Clear no: Młyńska 29, 30, 42, 44, 46, 49, 50, 55, 57, 59, 60, 62 and Hoża 8, 23. A bright roof lies about 8 m from Hoża 25 and another about 6 m from Hoża 29; the photograph is shifted by about that much elsewhere, so these two may be the same houses.

## Ul. Kopernika (batch 10)

Street View of August and September 2024; heights from the national surface model. Rear walls are estimates everywhere. The whole street lies west of the aerial photograph of 30 October 1944, so there are no records from it.

- Number 56 (250101349) is gone: the survey shows bare ground and Street View shows greenhouses. It has no entry.
- Number 2A (241440038) is twice as wide in the survey and on pictures as on the map, so its entry goes 5 m beyond the outline.
- The front stands 2 to 3 m behind the mapped line at 10B, 12B, 18A, 18B, 20 and 30.
- Number 7 (250098897) is drawn as seen in September 2024, with the right half of its roof burnt.
- Wholly or mostly hidden: 34 (only the top of the roof), 25A, 31, 36, 47, 52, 60; most of their windows and doors are estimates. Partly hidden: 10, 12A, 13, 16, 27, 48.
- The old log cottage against the right end of 32 is in none of the outlines listed for this street.
- Shop boards, banners and awnings of 2, 2A, 2B, 2C, 3, 4 and 5 are left out.
- Loggias of 30, 40, 42, 48, 53, 54 and 55 are drawn flat with a darker field, because a wall has no recess.
- Pre-1940 looks plausible, by appearance only: 7, 10, 14, 21, 25, 26, 28, 35 and 61; possible for 13, 18, 32 and 47.

## Ul. Nowomiejska 7 and the rear half of ul. Wierzbna 9 (batch 10)

- 247012528: the roofed terrace on the side of ul. Wierzbna lies outside the mapped outline; its depth comes from the survey.
- 247012530: the order of the shop windows along the square of ul. Raginisa is simplified.

## Ul. Mickiewicza (batch 11)

Street View of September 2024 and October 2023, visitors' pictures of 2019 and 2020 for the courtyards; heights from the national surface model. The street lies west of the aerial photograph of 30 October 1944.

- Painted addresses on the ends of the blocks are kept, because they belong to the buildings. Shop boards of 1A, 21 and 33 are left out.
- Blocks: the order of windows and loggias follows the pictures, but is drawn regularly; colours of parapets and the glazed loggias are a mix and not flat by flat.
- Estimates: the rear of 4; balcony side of 6; entrance side of 9; ends and entrance side of 8; the balconies of 7A and the rear wing of 13A (drawn after each other); outer side of the middle wings of 2A and its blank ends; front of 4A to the street; rear of 21.
- 27A to 27D and 29A to 29C face the side arm of the street, so their anchors lie on that arm and not on the nearest point of the main street.
- The shared roofs of the terraced houses sweep about 5.5 m beyond the mapped outlines to piers at the pavement.
- Nothing here looks pre-1940.

## Ul. Nowomiejska (batch 11)

Street View of August and September 2024; of July 2012 for 57, 59, 63, 70, 74, the right side of 80, the left of 84 and the right of 88, and for a part of 76; of October 2023 for 98B from ul. Złota. Heights from the national surface model. The street lies west of the aerial photograph of 30 October 1944, so nothing is dated by it.

- Left out on purpose: the company boards and banners of 1, 3A to 3C, 11, 23, 107 and 117, the pictogram strip on the gable of 107 and the old school name on the end wall of 41 (the school may have changed it). House numbers painted on the walls of 81, 93 and 95 are kept.
- Side walls: looked at one by one in Street View wherever the street shows them well; sides seen only at a narrow angle keep their estimates. For 71 houses the windows of one or both sides follow the pictures, and many sides turned out blank or with a single small window; the table SEEN in tools/today.py holds them (positions read by eye, about half a metre).
- 80 was refaced between July 2012 and August 2024 and is drawn as it is now, white with grey bands. 81 has a steep roof to the street and a flat one to the yard. 82 has its own entrance with steps on the side along ul. Cicha.
- Estimates: every rear wall, and every side or part of a side that stays hidden by trees, fences or neighbours (windows after those of the front, one stack of small ones to a side, an attic window in a gable). Also fronts that trees hide in part: 34, 48, 52, 54, 58A, 61, 87, 88, 98B, 110, 112, 117A, 119 and the left half of 15.
- 41, the school, stands behind a row of spruces: the number of window bays, the entrance and the whole yard side are estimates.
- 29 and 37: trees disturb the surface model, their heights are read off the pictures.
- The porches of 13, 25, 33, 66, 89, 100 and 126 stand partly outside the mapped outlines. 107 is drawn straight where its outline is slanted.
- 85 was being rebuilt in 2024 and is drawn as it stood then, with bare insulation beside the door.
- 117B is a working label for the unnumbered half of the double house 117; the hipped roof of both halves belongs to 117.
- Not modelled: 68 is blurred in Street View; 72, 75, 78, 98C, 98D, 108A and 109 stand behind other houses and were not seen; 53 and 114 are on the map only, with gardens in the pictures and no building in the survey.
- Houses that look pre-1940, by a low timber body, cut-off gables or a porch on the old building line: 8, 13, 16, 19, 24A, 25, 26, 32, 33, 47, 50, 62 and 62A, 66, 74, 85, 90, 91, 98, 99 and 126. Less certain, because plaster, siding or creeper covers them: 29, 52, 54, 64, 102, 112, 120 and 128. No source confirms any of them.

## Ul. Złota (batch 12)

Street View of October 2023, August 2024 and August 2025; of July 2012 for the left side of 2 and the left side of 14. Heights from the national surface model. The street lies west of the aerial photograph of 30 October 1944, so nothing is dated by it. The windows are placed by eye, to about half a metre.

- Left out on purpose: the company board of 9.
- Side walls were looked at for all 14 houses. Seen and drawn: both sides of 2, 3, 7, 8 and 9, the left of 14 and 17, the right of 4, 5, 6 and 11. The right sides of 5, 6, 9 and 11 are blank. Trees hide the other sides, which are estimates, as are all rear walls.
- 2 is an unfinished shell of bare blocks with a concrete frame; it looked the same in 2012 and 2023.
- 14 is drawn with the light plaster of 2024. Its left side is known from 2012 only, when boards covered the upper floor; the wall colour there is taken from the front.
- Estimates on fronts behind trees: the left window column of 11, the right end of 17, the ground floor of 8 and the garden door of 3.
- By eye, outside the mapped outlines: the carport of 6 and the low annexe of 9.
- Not modelled: 21 (way 1126997540) is partly blurred in Street View and keeps the generic recipe.
- Looks older than its neighbours: the pair 14 and 14A, by its steep old gables and the board cladding of 2012. No source confirms it.

## Ul. Młodości (batch 13)

Street View of July 2012, 2017 and 2024, the newest picture that shows each house; heights from the national surface model. The street lies west of the aerial photograph of 30 October 1944, so nothing is dated by it. The windows are placed by eye, to about half a metre.

- Left out on purpose: company plates, the board at the fence of 40, the house name on 72 and the cloth over the balcony of 26.
- Side walls were looked at from both ends of the street; those seen are in the table SEEN of `_mlodosci`, an empty list there is a wall without windows. Rear walls and everything behind trees are estimates.
- Partly seen: the door of 17, 38A (its gable from a distance), 34A (behind a garden), 42B (from a distance), the ground floor of 47A. The stairs of 34 and of the pair 32A and 37 follow pictures of 2012. The left half of 38 is drawn after its right half.
- The garage of 72 stands outside the mapped outline and is left out.
- Not modelled: 14, 16 and 36 are blurred in Street View. 1B, 2B, 2C, 4C, 5, 7a, 11B, 11C, 11D, 25, 26A, 37A, 37B, 41A and 45A stand behind other houses or are outbuildings and were not properly seen.
- Houses that look pre-1940, by a low timber body on the old line: 12, 23 and 8C. No source confirms any of them.

## Ul. Wilcza (batch 14)

Street View of August and September 2024 for 2 and for everything beyond ul. Kwaśna, of August 2025 for the crossing with ul. Kwaśna; of July 2012 and 2017 for 5 to 22E, which no newer picture shows. Heights from the national surface model. The street lies west of the aerial photograph of 30 October 1944, so nothing is dated by it. The windows are placed by eye, to about half a metre.

- Left out on purpose: the signs of the ground-floor rooms of 2.
- 8: the bay is broken on plan and is drawn with oblique blocks. The other balconies and bays were looked at from both ends of the street and are straight.
- 22D and 22E show their fronts to ul. Wilcza, but their frames follow the side lane, so the front is their right side in the code.
- 22A, 22B, 36A, 37, 37A and 82A were seen across gardens only: their roofs and gables are drawn as seen, the lower floors are estimates. 10 and 12 stand behind trees and are mostly estimates. The ground floor of 19 is hidden by thujas, that of 50 by a fence.
- 73: the front third of the mapped outline is a paved yard in the surface model and in the pictures, the house stands behind it.
- 36, 36A and 45 were being finished in September 2024 and are drawn as finished. The carport of 82 is a separate object and is left out.
- Not modelled: 28, 32A, 32B and 73A stand behind other houses or trees and were not properly seen.
- Houses that look pre-1940, by a low timber body and an old roof form: 25 and 27. Less certain, because of later cladding: 21. No source confirms any of them.

## Eaves behind flush gables (repair)

A main roof used to run its eave strip across doors and windows of gables and dormers that stand flush with the front wall. `_clear_eaves` in `tools/today.py` now splits such a roof round the gable; the table `FLUSH_GABLES` names the houses: Sienkiewicza 27, Żabia 20, Wierzbna 1, Młyńska 1, Kościelna 20, Kopernika 30 and 50, Nowomiejska 107, Złota 14A, Młodości 24 and 45, Wilcza 22C, 22D, 22E and 47. Wierzbna 9, Kopernika 5 and Nowomiejska 83 were put right by hand. Wilcza 22C to 22E follow the picture of July 2012 closer now: French windows under the dormers, balcony slabs on posts.

## Os. Śródmieście (batch 15)

Street View of 2023, September 2024 and May 2026, and visitors' panoramas of 2019 and 2020 between the blocks. Heights from the national surface model. Every wall is written as a row of cells (window, loggia, balcony, stairwell), see `_blocks` in `tools/today.py`.

- Three designs: long blocks (1, 2, 3, 16, 17, 18, 19, 26, 27, 28), point blocks of two halves with floors half a storey apart (4, 5, 7, 10 to 15, 20 to 25) and smaller point blocks (6, 8, 9). 19a, 17A and 18A are drawn singly.
- Loggias are recessed into the wall, checked from both ends of the blocks; the balconies of 19a, 6, 8 and 9 project and are straight.
- Wall paintings on the ends of 1, 2 and 3 are simplified figures read off pictures of May 2026. Names and marks of sponsors and makers are left out, so are shop signs; painted addresses are kept.
- Seen in full: both long sides of 17, the loggia side of 3, the entrance side of 26, the west side of 12 and 20, the east side of 10, 22 and 23. The others were seen slantwise or between trees.
- Estimates: the entrance side of 2 and, in part, of 27 and 28; the loggia side of 16; most of 6 and 7; the balcony side of 17A; the entrance side, the wing and the ends of 18A. Which loggias are glazed is a regular mix everywhere.

## Ul. Osiedlowa (batch 15)

Street View of September 2024 and October 2023.

- 1, 1a and 2 are one design, the same as the five-storey blocks of ul. Mickiewicza. 2a has balconies broken on plan, drawn with oblique blocks (the cut of about one metre at both corners is read by eye).
- Estimates: the yard side of 2a, the entrance side of 3 and 3a, the balcony side of 4 (places from the surface model, look taken from 5), the ends of 6, the south-east end of 7.

## Ul. Chwalczewskiego (batch 15)

Street View of May 2013, the only drive through the lane, and of August 2024 from ul. Kwaśna for 1 and 2. Newer colours of 3 to 11 are therefore unknown.

- Side walls seen: left of 1 and 9, right of 2, 3, 6 and 7, partly the left of 4, 5 and 8, the blank lane side and the balcony side of 11.
- The roofs of the double houses are drawn with equal slopes; the surface model shows the ridge of 1, 3 and 5 up to one and a half metres further back.
- 10 stands behind its timber shelter, its ground floor is an estimate.
- Not modelled: 15 (way 244854881), of which only the edge of one wall shows behind 11.

## Houses without an address, ul. Wilcza and ul. Młodości (batch 15)

- Way 1135268094 is Wilcza 71 by the number on its porch, way 1491859828 is Wilcza 40, a shell in bare blocks in September 2024 and drawn so. Way 377719037 is a double house between Młodości 40B and 42B; its outline on the map lies about 3.5 m too far to the north-west and the house is drawn where the surface model shows it.
- Not modelled: way 1080097053. The yellow corner house taken for it before is Kwaśna 39A (way 250100619); this one stands behind it and no picture shows it.
- None of the houses of this batch looks pre-1940. The 1944 photograph was not searched for the estate, whose blocks are post-war.

## Ul. Licealna (batch 16)

Street View of September 2024 and visitors' panoramas of 2017 and 2019. Heights and plans from the national surface model.

- 2 and 4 are one design with the blocks of ul. Osiedlowa: bands of windows behind small sheet balconies on one side, coloured fields and porches on the other.
- 2a and 3 are drawn singly. The balconies of 3 are broken on plan; how far the middle stands out (0.6 m) is read by eye.
- 4a, a low house with an open brick-lined porch, a terrace with an ornamented iron railing on its roof and a small upper room, is drawn piece by piece.
- Estimates: the far ends of 2 and 2a, the west end of 3, the north-west end of 4; both gables and the rear of 4a; the rear of 1, 6 and 8, the ground floor of 8 behind its hedge.

## Ul. Norwida (batch 16)

Street View of September 2024 and visitors' panoramas of 2019. All sixteen blocks are of one system of large slabs; wide bays of balconies stand between side walls that project from the house. They are told apart by plan, number of storeys, colours and painted ends.

- 1 and 1a are grey. 2 and 3 are one L-shaped design, 3 is 2 turned by half a turn in other colours. 4 and 6 have a colour for every storey. 5, 9, 15, 17 and 19 have five storeys, 7, 11, 13, 21 and 23 four.
- Painted addresses on the ends are the houses' own and are kept; nothing else is written on them.
- Seen in full: the entrance sides of 2, 3, 6, 7, 15, 19 and 23, the car park side of 4, the balcony sides of 5, 15 and 21, most ends.
- Known only from pictures of 2019, before the last painting: the inner sides of 3 and 4 and the garden side of 6. They are drawn in the present colours of the other sides.
- Estimates: both ends of 4, the left end of 1, the ends of 7, the entrance sides of 11 and 21, the street side of 19 behind trees, one end each of 5, 9, 11, 13 and 23; everywhere which balconies are glazed and the order of rails.

## Ul. Orzeszkowej (batch 17)

Street View of June 2019 and October 2023 (number 1), August 2024 (2 to 7) and July 2012 (8 to 22). Heights and plans from the national surface model.

- 1 is drawn piece by piece: hooded dormer, half-timbered porch, garden wing with a lozenge balustrade, carved balcony under the half hip.
- 3a and 21 have roofs whose ridge stands out of the middle. 4 is wrapped in ivy; which openings the leaves hide is not known.
- 12 and 14, 15 and 17, 16 and 18, 20 and 22 are double houses, each half with its own colour and finish.
- 3 had its roof open for renewal in August 2024; it is drawn finished in red, the real colour is not known.
- 18 was an unfinished shell in July 2012 and is drawn so; colours of 8 to 22 are those of 2012.
- Estimates: the right sides of 5 and 7, both sides of 19 and 21, the ground floor of 11 behind thujas, the fronts of 15 and 17 behind spruces, all rears.
- Not drawn: the old barn at the south-east end (way 440236572), no address.

## Ul. Sosnowa (batch 17)

Street View of August 2024. Heights and plans from the national surface model.

- Old timber houses drawn piece by piece: 6 with a glazed turret, 12 with a gabled porch, 14 with a boarded turret and lozenge slates, 18 with a balcony on carved posts, 20 of bare logs; 9 is a plainer one.
- 11 stands behind pines and was not seen from ul. Sosnowa nor from ul. Zacisze: only its shape is measured, every opening is an estimate.
- Estimates: the left sides of 3 and 5, the left half of 8, the left part of 7, the upper floor of 9a, parts of 10 and 10a behind trees, the garage doors in the base of 6, all rears.
- Advertising boards on fences are left out.

## Ul. Rajgrodzka, 14B to 41b (batch 18)

Street View of September 2024 (14B to 37) and August 2024 (36 to 41b). Heights and plans from the national surface model.

- Drawn piece by piece: 35 with its immense triangular roof, 34 with a turquoise glazed porch, 40a with twin gables, 41b with slanting attic windows and an arched entrance, 26 with a sheltered balcony, 23 with a gable rising from the front wall.
- 27 and 29 are an unequal pair: 27 is dark and has three levels, 29 is olive green and lower. 41 and 41a are a low double house; 41a still has its old plaster, many-paned windows and slates.
- 14B is one outline 107 m long: workshops, garages and sheds behind the houses of the north side. Only its garage end was seen, from ul. Kwaśna; heights are measured, all other openings are estimates.
- 15a, 18A, 27A and 38 stand in the yards. Of 18A nothing was seen; of the others a part of one side.
- Behind trees and hedges: the fronts of 21a, 32 and 36, the ground floors of 38a and 40. Their openings are estimates.
- 20 carries the number 20B in the map, the house itself shows 20.
- Estimates: the left sides of 15a, 21, 26, 30, 34, 40a and 41b, the right side of 40, both sides of 18A, 36 and 38, all rears. The colour of the right side of 28 is known only from a sharp angle.
- Sale banners on 27 and the banner and flag at 40a are left out.
- Most houses of this street carry their number on a separate point in the map, not on the outline.

## Ul. Rajgrodzka, 42 to 76 (batch 19)

Street View of August and September 2024. Heights and plans from the national surface model.

- Drawn piece by piece: 74 with its giant pointed gable lined in red, 57 with a glazed porch on the pavement and a half ruined end, 58 in honey-coloured boards, the barn 58b with a raised roof, 60 with a humpbacked bridge in the garden, 61 with a round bay and a vast timber roof, 48 and 76 as old log houses in their first shape, 62 with a long roof over the entrance, 49b with a glazed gable.
- 49 and 49A are one old timber house: the left half in grey boards, the right half rendered white. 47, 55/55a and 67/67A are double houses too.
- Map outlines without a house: 53 (way 440237307, replaced by an unfinished house on another plan), 63 (way 439610476, demolished), 68a (way 252115466, empty plot behind a fence). No entry was made.
- 62a, 58b and 74a are names given here: the house west of 62, the barn behind 58 and the garage beside 74 carry no number.
- Mostly estimates: 58a (only its roof was seen), the fronts of 45 and 50 in part, the left half of 72. Estimated sides: 42 both, 43 both, 44 right, 46 left, 43a left, 45 left, 60 both, 62a both, 67A right, 69 left; all rears.
- Boards, banners and adverts at 43, 51, 53, 69 and 70 are left out.

### Fences and hedges on ul. Rajgrodzka

Street fences, clipped hedges and rows of thujas stand on the plot edge, read from Street View and the orthophoto: for 27 plots of this batch and 18 of batch 18 (21, 21a, 22, 25, 26, 27, 28, 29, 31, 32, 33, 34, 35, 36, 38a, 40a, 40, 41b). Gates are left open as gaps. Patterns of ironwork are simplified to plain bars. All runs were checked against the mapped carriageways and footways.

### Old timber houses under newer skins on ul. Rajgrodzka

What still shows of the old house, for the old view. By looks only; no old photograph was found.

- 20: low plastered house under a grey corrugated roof; its height, roof pitch and the two windows to the street follow the old form.
- 20a, 25, 39: log or boarded houses in their old shape; 25 and 39 have newer varnished boards. Before: bare weathered boards, the same gable roof and window rhythm.
- 21: low house with a half-hipped roof and a closed porch left of the middle, now in siding. The roof shape and the porch are old.
- 22: low gabled house right on the pavement with two windows to the street, now plastered.
- 23: timber house at the pavement in new siding; the tall front gable was added. Before: a plain ridge along the street.
- 31: low house along the street; the lean-to and the dormer were added.
- 32: low plastered house, overgrown; line and height are old.
- 34: boarded house with a glazed porch, close to its old state.
- 37: low gabled house, now plastered, with a dormer added.
- 41 and 41a: one low double house; 41a keeps the old plaster, many-paned windows and slates and shows how 41 looked.
- 45: small house with a steep roof, in newer boards; size and pitch are old, the red sheet roof is new.
- 48: log house with its gable to the street, in its old state. Only the tile-sheet roof is new.
- 49 and 49A: one long house with its ridge along the street; 49 keeps the boarded walls, 49A was rendered and roofed anew. Before: both halves in boards under one roof.
- 57: low log house in boards with a glazed porch towards the street; the bare old boards show at the damaged right end.
- 58: log house with four small windows in wide surrounds and corner boards, close to its old state, now varnished; rear porch with a gable.
- 60: low house with a steep roof and three openings to the street, in newer blue-grey boards.
- 76: log house in its first shape, with a gabled glazed porch in the middle and many-paned windows.
- 58b: the barn can stand in the old view as it is.

## Ul. Rajgrodzka, 71a to 111 and 80 to 88 (batch 20)

Street View of 2024; only older pictures show 71, 73a, 73 and part of 75c (2012), 75, 75b, 75c and 77A (2017), 87, 89A and parts of 85 and 99A (2019). Heights and plans from the national surface model.

- Drawn piece by piece: 75 with two opposed roofs, 77A in old brick with a large gabled dormer, 81 in brick with a terrace over the projecting room, 81A with a glazed corner, 85 with baluster balconies, 87 with triangular windows in its gable, 93a with an outside stair and a narrow tall gable, 107 with a loggia in the gable, 88 with three floors and two pointed gables, Kwarcowa 1 with an open corner loggia.
- 91a and 91b are one double house.
- Map outline without a house: 439609697, between 75c and 77A (nothing in the surface model, an empty garden in 2017). No entry was made.
- 75a (way 439610398) and 89 (way 440050215) are blurred in Street View and stay with the generic recipe.
- Not on the map: a block house under construction in 2024, west of 91b, and a garage to the left of 105.
- Behind the street row and left to the generic recipe: ways 439610361, 439610212, 439609563, 439610291.
- Mostly estimates: the ground floor of 89A behind its fence, 71 and 75b behind trees, the left sides of 71 and Kwarcowa 1; all rears.
- The shop pavilion 91 is drawn without its signs and without the tents and shelters on the car park. Boards at 75, 87, 91a, 105 and 88 are left out.

### Fences and hedges

Street fences, hedges and rows of thujas stand on the plot edge for 30 of the 32 houses, read from Street View and the orthophoto; 87 and 91 have none. Gates are left open as gaps and ironwork is simplified to plain bars. All runs were checked against the mapped carriageways and footways.

### Old houses, for the old view

By looks only; no old photograph was found.

- 73: low timber house, close to its old state: a half-hipped roof of old sheets, a broad low plan, a porch in the middle, boarded walls and white windows. The roof windows are later. Before: the same house with a closed roof.
- 77A: an old brick house, not timber. It can stand in the old view nearly as it is.
- No other house of this batch shows an old timber house under newer skins.

## Ul. Rajgrodzka, 90 to 250 (batch 21)

Street View of August 2024 only. Heights and plans from the national surface model, roof colours of hidden houses from the orthophoto. With this batch every house of the street that the model's map holds is drawn, apart from the far ones listed below.

- Drawn piece by piece: the workshop 96 with a black gable, the grey double house west of it, 126 with its uneven glazed gable, 128 with an eyebrow window, the sage green cottage 136, 160 and 162, Wycieczkowa 1 with its colonnade, the olive double house 161 and 163, 165, 198 with a timber balcony, 200 in striped brick, 173 in bare brick.
- Read only from the surface model and the orthophoto, with every wall and opening an estimate: 140 (lower parts), the long house beside it (629993293), 142, 190A, 190B, 165A, 167, 189, 230, 119 (ground floor), the rear parts 440237255 and 978801126.
- Way 1495462495, west of 160, was an empty field in August 2024 and stands in the surface model of 2025: its size is real, its face is an estimate.
- Way 1495462496, west of 121, was a shell of bare blocks in August 2024 and is drawn so, with the finished roof of the orthophoto.
- 138: the brick gatehouse is not on the map; its place and size come from the surface model. The paling and the thujas run along the side of the plot.
- 195: the cut corner of the plan is drawn square.
- Two stork nests on poles: beside 121 and by the drive of 192.
- Boards, number plates, flags, the pylon of 190 and the goods in the yard of 90 are left out.
- Left to the generic recipe: the house 1223695340 near 198 and 978801124 (second row, not seen), 107a (629993278), 190C (978800684), 193 (1216576360), the barns and the houses of ul. Barwna and ul. Szuwarowa.
- Beyond the western edge of the map area (22.91 E) and so not in the model: the numbers from 211A on the south side and from 278 on the north side outwards, to 344.

### Fences and hedges

Street fences stand at 21 of the 44 buildings, and garden walls, a paling or hedges at 126, 128 and 138; gates are gaps, set where the mapped drives cross. Not seen or none: 90, 119, 114, 132, 136, 140, 142, 162, the new house west of 160, 190, 192, 230, 250. All runs were checked against the mapped carriageways, paths and drives.

### Old houses, for the old view

No house of this batch looks like an old timber house under newer skins; all of them belong to the years after about 1975. In the old view this stretch should be fields.

## Ul. Storczykowa (batch 22)

The whole street, 1 to 67 and 2 to 28. Street View of August 2024, and of July 2012 for 9, 11, 12a, 13, 16 to 28 and the house east of 21. Heights and plans from the national surface model, roof colours of hidden slopes from the orthophoto. Rear walls are estimates throughout.

- The type of this street is the tall house with a needle gable at one end of the front, loggias cut into it and a lower roof beside it: 5, 6, 8, 13, 21, 31, 35a, 37, 39, 59, 61, 65. It is drawn by one recipe (`tall`) with measured ridges and slopes. Double houses under one shared roof have recipes of their own: 16 and 18, 20 and 22, 23a and 25, 24 and 26, 25c and 25D, 51 and 53, 55 and 57.
- Drawn piece by piece: 1, 3, 7, 9, 10, 11, 12, 12a, 23, 25a, 25b, 27, 28, 29, 45, 63 and the house with the fan of steps east of 21 (no number on the map).
- Two houses are split into two outlines on the map: 29 (439564852 and 439564886) and the presbytery 45 (439564670 and 439564836). Each is drawn whole under its eastern outline; the western one holds only a hidden core.
- 33 is the garage wing of 35, not a house of its own.
- 3 was still bare brick and 31 bare blocks with boarded windows in August 2024; both are drawn so.
- 1: spruces hide the left half of the front; 55: shrubs hide most of the ground floor; 24: a spruce stands before the door.
- Number plates, the plates at the door of the presbytery and cars are left out.
- Left to the generic recipe: 15, 17, 17a and 19 (blurred in Street View), and the sheds and houses in the second row.

### Fences and hedges

Street fences or hedges stand at 41 of the houses; gates are gaps. All runs were checked against the mapped carriageways, paths and drives. The greenhouse of old windows at 9 and the long tarred garage before 11 are drawn with their houses.

### Old houses, for the old view

No house of this street looks like an old timber house under newer skins; all belong to the years after about 1975. In the old view the street should be fields.

## Ul. Studzieniczna and a barn (batch 23)

The street beyond the church, together with `tools/studzieniczna.py` and `tools/wskazane.py` (presbytery, organist's house, 8a, 12, 14, 16, 4D). Street View of August 2024 and July 2012; heights and roofs from the national surface model.

- Seen from the street: 4, 4A, 4B, 5, 9a, 12a, 18, 20, 26, the tavern by the bay (544485891), the grey shed (440044860) and the gable of the long red-brown house (440044863).
- Seen in part or from afar: 1, 4C (spruces), 6, 6A, 8, the house behind 9a (1492635372), the home 2 and its brick house (440042677). The yard of the home was read off photographs on the web, looked at and not copied.
- Read only from the surface model, with every wall and opening an estimate: 1a, 1B, 8b (a piece of its roof in 2012), the outbuilding behind the presbytery (440044866). These have no date range.
- The mapped outlines of 4, 4A and 4B stand about three metres west of the measured roofs, those of 5, 12a and 18 one to three metres off; the outlines were kept.
- 18 is drawn with its middle wing set at an angle between the two others.
- 12a: its fence stands about 32 m before the house, at the street, and is left out. 9a: the paling along the lane is drawn only for the southern third, where the mapped lane leaves room.
- Signs, parasols, stalls, a plaque on the long house, and the relief and inscription on the gable of the home are left out.
- The barn 1106005748 at the corner of ul. Łazienna and ul. Wiejska still stood in 2024 and belongs to both views.

### Old houses, for the old view

5 replaced a dark timber cottage under rusty sheet after 2012. 12a and the long house 440044863 may be older houses in later skins. All other houses of this batch belong to the years after about 1960.

## Batch 24: second rows of ul. Młodości and ul. Wilcza, the brick villa by the roundabout, ul. Chreptowicza 21

- 21 buildings in `_rear_houses` and `_chreptowicza_block` of `tools/today.py`.
- Seen well: the brick villa by the roundabout (252113652), Młodości 26A, the balcony side of Chreptowicza 21, the front of Wilcza 32B.
- Seen in part: Młodości 2C, 4C, 7a (July 2012), 25, 37A (July 2012), 41A.
- Not visible from any street, read from the surface model only, every colour and opening an estimate: Młodości 1B, 2B, 5, 11B, 11C, 11D, 37B, 45A, Wilcza 28, 32A, 73A.
- Houses that were not seen have no date range.
- Kalinowa 14 and Dąbrowskiej 12 are not on the map and no unnamed outline near them fits the number.
- The fence of the villa is drawn only where the mapped footway leaves room.

### Old houses, for the old view

Studzieniczna 5: the dark hut of 2012 is now in `tools/rozebrane_ulice.py` (BEFORE, way 1104997327).

## Batch 25: the Baraki district, part one (`tools/baraki.py`)

Ul. Ramotowskiego "Wawra" (46 buildings), ul. Ustronie (19), ul. Jaćwieska (19). Street View of September 2024; ul. Jaćwieska was photographed only once, in July 2012, so its colours may be out of date.

- Most houses are halves of twin houses or cubes of the 1970s and 1980s: one call with rows of windows, balconies and a fence describes one house, the measured plan and roof stand in a table.
- Not visible from any street, every colour and opening an estimate: Ustronie 6, 11, 13, 16, 17A, 19, Jaćwieska 12a. They have no date range. Seen only by a roof or a corner: Ustronie 9, 17, 20, Ramotowskiego 38, 42, Jaćwieska 13a, 13B, 15.
- Ramotowskiego 23 is drawn after its twin 25. Ramotowskiego 36 was being insulated in 2024: its colour is provisional.
- 246278268 is the other half of Ramotowskiego 18 and has no number on the map.
- Jaćwieska 16 (440236214) is gone: a car park takes up the plots 14 and 16.
- Left out: the shop boards at Jaćwieska 11 and Ustronie 14.

### Old houses of these three streets, for the old view

Timber and older than about 1955 by their form: Jaćwieska 4, 5, 6, 7, 10, 12 (and 11 under newer boards). Pulled down: Jaćwieska 14 and 16 (ghosts 67 and 68).

## Batch 26: the Baraki district, part two (`tools/baraki.py`)

Ul. Bystra (46 buildings), ul. Waryńskiego (33 and the neighbours 31a, 32, 33, 34, which have no number on the map), ul. Limanowskiego (33). Ul. Bystra and ul. Limanowskiego from number 25 on were photographed only in July 2012, the rest in September 2024.

- Not visible from any street, walls and openings estimated: Bystra 8, 13A, 24a, 26, 30, 30B; Waryńskiego 49A, 49B; Limanowskiego 22A, 40. Bystra 6 was built after 2012: only its roof was seen, on the satellite view. Seen only by glimpses: Bystra 12, 18 (front), 24 (front), 36; Waryńskiego 44, 50a; Limanowskiego 6a, 8, 22, 37a.
- Left on the recipe because Street View blurs them: Limanowskiego 28, 33, 35.
- Left on the recipe: the workshop hall 440236785 (its outline does not fit one rectangle).
- Gone, though the map still has them: Bystra 28 (440236555), Bystra 38 (440522071), Waryńskiego 48 (440237484). Limanowskiego 12 (1192609985) is an open yard of a stonemason with nothing on it.
- Numbers without an address on the map, read from Street View or Google Maps: Bystra 2 (440236521), 36 (440522110), 39 (440236205), 41 (440237092), Waryńskiego 32 (439594682), 33 (440236662), 34 (439594815). "31a" for 1106006247, "przy nr 10" for 440236454, "przy nr 35" for 440236741 and "przy nr 38" for 440522073 are our own labels.
- Left out: the signs of the pharmacy (Waryńskiego 55a), the nursery school (57) and the car workshop (45).

### Old houses of these streets, for the old view

By their form older than about 1955: Bystra 4, 5, 9, 13, 17, 17A, 22, 29, 39, przy nr 10, przy nr 38; Waryńskiego 24, 29, 31, 31a, 50, 52, 53, 55a, 61; Limanowskiego 6, 9, 10, 27, 36. Pulled down: Bystra 6, 15, 38, Waryńskiego 8, 48 (ghosts 69 to 73). Repainted or clad since 2012: Waryńskiego 31, 31a, 55a, Limanowskiego 3, 10 (`rozebrane_ulice.BEFORE`). Waryńskiego 28 was a grey plastered house with a terrace in 2012 and got a new roof and cladding since: its old form is not modelled.

## Batch 27: the Baraki district, part three (`tools/baraki.py`)

Ul. Prądzyńskiego (40 buildings), Proletariacka (16), Gajowa (13), Sarnia (11), Myśliwska (15), Ludowa (11), Kozi Rynek (12), Lelewela (8), Kanałowa (10), Wiklinowa (3), and three memorials in `baraki.monuments()`. Gajowa, Kozi Rynek, Wiklinowa, most of Ludowa and the inner ends of Proletariacka, Myśliwska and Sarnia were photographed only in July 2012, so their colours may be out of date; the rest is of September 2024.

- Not visible from any street, walls and openings estimated: Prądzyńskiego 1, 7a, 38, 38a, 40, 40C, 46, 48, 50; Gajowa 2; Sarnia 12; Myśliwska 6a; Ludowa 9, 13, 15; Lelewela 11. They have no date range. Seen only by a glimpse: Prądzyńskiego 30, 32, 36, 36A, 44A; Proletariacka 13; Sarnia 5, 9; Ludowa 19; Kanałowa 1, 7, 10; Lelewela 9.
- Left on the recipe: Sarnia 1 (blurred by Street View), Ludowa 3A (far from the street), Wiklinowa 21A and the buildings without a number, among them the new house 440236376 on ul. Myśliwska.
- The height survey reads about zero for Proletariacka 9 (439595240), Ludowa 11 (439595227) and Ludowa 18 (439594774): they seem to be pulled down.
- Kozi Rynek 15 was lower in 2012 than the survey of today: it was raised since, its upper floor is an estimate. Kozi Rynek 21 is drawn by the picture of 2012, higher than the survey says.
- The memorials hang on map nodes 9187941899 (cross of the Baraki suburb), 14112075846 (boulder and board by the lock) and 12168565333 (the old Jewish cemetery). The place of the cross was worked out from two views, good to about a metre. All inscriptions are left out.
- Left out: the sign at Prądzyńskiego 18.

### Old houses of these streets, for the old view

By their form older than about 1955: Prądzyńskiego 4, 6, 11; Proletariacka 2, 10; Gajowa 1, 3, 8, 10, 12; Myśliwska 1, 2, 7, 10, 12, 13; Ludowa 16, 23; Kozi Rynek 2, 4, 5, 6, 10, 12, 21; Lelewela 1, 3. Seen in July 2012 and not modelled: a grey plank barn beside Prądzyńskiego 44 (about 53.8299, 22.9865) and a ruin under a big tree at Kozi Rynek 19 (about 53.8394, 22.9993); whether they still stand was not checked.
