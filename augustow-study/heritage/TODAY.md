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
