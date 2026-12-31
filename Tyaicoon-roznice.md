# Czym nasz `Tyaicoon/` różni się od oryginału

Stan: oryginał `8c507ac`. Lista jest po to, żeby następne dociąganie zmian było krótkie: przy konflikcie w pliku stąd zostaje opisane
niżej, a reszta jest z oryginału. Pliki spoza listy są takie same. Nową listę daje porównanie folderu z czystym oryginałem.

## Budowa modeli

| Plik | Dlaczego się różni |
|---|---|
| `game/src/architecture.js` | wzory desek i cegły (`masonry`), światło osobno dla szyby (`samples`), powtarzane małe modele (`landmarkInstances`), szyby za dnia |
| `game/src/landmark-record.js` | nasz: skrócony opis modelu, który zostaje na stronie |
| `game/src/hud/landmark-anchor.js` | wysokość modelu ze skróconego opisu |
| `game/src/object-inspection.js` | jak wyżej, do tego polskie teksty |
| `harness/architecture.py` | wzory ścian, podwórka wokół domów, modele cmentarzy, naprawa płaszczyzn w jednym miejscu |
| `harness/model_surfaces.py` | wzór ściany jako część powierzchni |
| `harness/model_overlaps.py` | nasz: ściany i listwy w jednej płaszczyźnie nie migają |
| `harness/landmark_church.py`, `harness/landmark_townhouse.py`, `harness/landmark_estate.py`, `harness/landmark_monument.py` | nasze przepisy: kościoły, kamienice, bloki, pomniki i groby (w pomnikach także płyty dowolnego kształtu i części powtarzane w wielu miejscach, z odcieniem kamienia dla każdej prostszą postacią z daleka i płaską plamą w kolorze kamienia jeszcze dalej; to ostatnie także w `game/src/architecture.js`, `geometry.js` i `tile-build.js`) |
| `harness/landmark_generic.py` | rejestruje przepisy z wiersza wyżej |
| `harness/fences.py` | nasz: płoty i bramy |
| `harness/layers.py` | podaje modelom teren i drzewa |
| `harness/building_fabric.py` | rodzina budynku z naszego przeglądu typów wygrywa z regułami |
| `harness/osm_footprints.py` | budynki oznaczone jako nieistniejące i poprawiony kształt dachu |
| `harness/roof_parts.py`, `game/src/roof-parts.js` | nasze: zmierzone dachy z kilku prostych części, z własnym kierunkiem kalenicy i wysokością okapu (`roof_parts`, `building_roofs_file`), oraz domysł, czym jest budynek (`building_kinds_file`) |
| `harness/supplied_outlines.py`, `harness/osm_footprints.py` | nasze: budynki, których nie ma na mapie, i obrysy przesunięte na mury (`building_outlines_file`) |
| `game/src/building-fabric.js`, `game/src/fabric-roofs.js`, `harness/festive_homes.py`, `harness/area_pipeline.py` | ściany, komin, drzwi i ozdoby pod dachem z wiersza wyżej |
| `harness/front_doors.py`, `game/src/building-fabric.js`, `harness/roof_parts.py`, `harness/festive_homes.py` | drzwi od strony drogi (`fabric.door`), jak w zgłoszeniu 148 do oryginału; u nas także pod zmierzonym dachem, gdzie ściana dzieli się na odcinki (`stretches_of`), a ozdoby domów idą za drzwiami; schodki przed drzwiami na skarpie (`fabric.steps`), jeszcze niezgłoszone |
| `game/src/flicker-audit.js`, `game/scripts/check-flicker.mjs` | nasze: kontrola migania |

## Kafle i telefon

| Plik | Dlaczego się różni |
|---|---|
| `game/src/tiles.js` | szybki start, kolejność „najpierw to, co w kadrze”, mniej kafli w ruchu, daleka bliższa płaszczyzna (koniec migania), podgląd drugiego widoku, kopia pliku tylko gdy trafia do pamięci |
| `game/src/tile-build.js` | gęsty grunt dla mapy ponad 4 km, wątek startuje przed manifestem i nie jest wymieniany przy otwarciu, rekord przychodzi z wątku, tekstury ulic z wyprzedzeniem |
| `game/src/tile-worker.js` | oddaje gotowy, skrócony rekord kafla zamiast pliku do ponownego czytania |
| `game/src/parcel-rings.js` | nasz: działki spakowane na drogę z wątku na stronę |
| `game/src/land-cover.js` | działki obok okna kafla nie są malowane, klasa nawierzchni bez mieszania na krawędzi |
| `game/src/hlod.js` | `GROUND_BLOCK`: węższy margines gruntu |
| `game/src/gpu-upload.js` | `cameraMotion`: czy kamera się rusza i czy klatki się spóźniają |
| `game/src/device-profile.js` | dwie wartości do wiersza wyżej |
| `game/src/water-setup.js` | przy otwarciu tylko wody widoczne w kadrze |
| `game/src/start-page.js`, `game/src/postcard-page.js` | plik sceny pobierany, zanim przyjdzie skrypt |
| `game/src/startup.js`, `game/src/perf.js`, `game/src/perf-report.js`, `game/src/parent-fetch-worker.js`, `game/src/parent-prefetch.js` | czasy startu w raporcie z telefonu |
| `game/src/bench-route.js` | przystanek w południe, z cieniami |
| `harness/tile_memory.py` | margines gruntu, mapa ponad 4 km, powtarzane modele |
| `harness/tile_trim.py` | teren pod powtarzanymi modelami |
| `harness/scene_tiles.py` | pola pomostów, mostów i wyszukiwarki, szybsze wycinki terenu i brzegi, mosty bez drugiego czytania kafli |

## Szybka odpowiedź na dotyk

| Plik | Dlaczego się różni |
|---|---|
| `game/src/turns.js` | nasz: długa praca w krótkich turach, a po dotknięciu ekranu najpierw klatka z odpowiedzią |
| `game/src/main.js`, `game/src/tile-build.js`, `game/src/street-space.js`, `game/src/water-setup.js` | składanie strony, tekstury ulic i woda w turach |
| `game/src/warmup.js`, `game/src/shader-compile.js` | programy karty graficznej oddawane po jednym, pytania o ich pola przed pierwszą klatką, a nie w niej |
| `game/src/tiles.js` | spis kafli bez liczenia tych samych pól dla każdego poziomu |
| `game/src/pick-bvh.js` | dotknięcie domu, zanim gotowe są drzewa wyboru: prosta pętla po trójkątach |
| `game/src/decorations.js` | siatka ozdób liczona w turach, z normalnymi raz na model |

## Pamięć podręczna budowy

| Plik | Dlaczego się różni |
|---|---|
| `harness/build_cache.py` | klucze modeli, etapów, kafli i faktów z treści kodu, który naprawdę je wyznacza; jeden magazyn modeli dla wszystkich kopii roboczych; sprzątanie z limitem bajtów; kafel przepisywany tylko wtedy, gdy zmienił się jego zapis; wyszukiwarka nie unieważnia kafli |
| `harness/model_queue.py`, `harness/landmark_compile.py` | nasze: brakujące modele liczone w kilku procesach, wyniki w kolejności katalogu |
| `harness/landmark_model.py`, `harness/sign_letters.py` | nasze: klasa `Model` i szerokość liter wydzielone, żeby przepis nie zależał od połowy silnika |
| `harness/stages.py`, `harness/stage_commands.py` | etapy z kluczem z zasięgu importów; polecenie sprzątania osobno |
| `harness/architecture.py`, `harness/model_overlaps.py` | modele przez kolejkę, poprawki między sąsiadami zapamiętane parami |
| `harness/validation.py`, `harness/cli.py`, `harness/district_facts.py`, `harness/scene_tiles.py`, `harness/transit_match.py`, `harness/municipal.py`, `harness/business_signs.py`, `harness/landmark_*.py` | drobne: podpięcie powyższego, kafle czytane przy sprawdzaniu raz, węższe importy |

## Latarnie

| Plik | Dlaczego się różni |
|---|---|
| `harness/street_lamps.py`, `game/src/lamp-models.js`, `game/src/lamp-points.js` | nasze: latarnie miasta bez rejestru lamp, jeden rysunek na rodzaj latarni w kaflu, światła całego miasta jako punkty |
| `game/src/street-lighting.js` | nasze: wzory `crook` i `crook-globe` (pastorał), kolor `black`, `lampFoot`, `townPool` |
| `game/src/tile-lighting.js`, `game/src/hlod-light.js`, `game/src/hlod-bake.js` | pola światła małych kafli: malowane od razu, najwyżej 1 MB, ciepły kolor. Tylko gdy scena ma `streetLamps` |
| `harness/area_pipeline.py`, `harness/cli.py`, `harness/package.py`, `harness/validation.py`, `harness/scene_tiles.py` | etap `street-lamps` i plik `street-lamps-*.json` obok sceny |

## Ozdoby świąteczne

Dekoracje miasta (`harness/decorations.py`, `game/src/decorations.js`) są takie jak w zgłoszeniu 127 do oryginału, a ozdoby na domach
(`harness/festive_homes.py`, `game/src/festive-homes.js`) jak w przygotowanym dla niego prototypie. Oba są jeszcze w drodze, więc lista porównuje
z nimi, nie z `8c507ac`.

| Plik | Dlaczego się różni |
|---|---|
| `harness/decorations.py` | `on_post` i `on_posts`: ozdoba idzie na latarnię tam, gdzie ją rysuje scena; `paving_m`: jedna wysokość bruku dla całej grupy (u nas 0,34 m); ozdoby na domach zapamiętane między budowami |
| `harness/festive_balconies.py` | nasz: balkony i loggie czytane z trójkątów gotowego modelu (poręcz, boki, miejsce na choinkę) |
| `game/src/festive-homes.js` | jeden rodzaj więcej: `swags`, girlanda bez igieł, czyli żarówki na drucie w łukach |
| `harness/festive_homes.py` | ozdoby na balkonach modeli; drzwi w naszych modelach; wianek, światełka przy drzwiach i na ścieżce tylko tam, gdzie są drzwi; więcej rodzajów budynków, które nie są domami |
| `harness/cli.py` | podaje ozdobom skróty części sceny, z których powstaje klucz pamięci |
| `game/src/main.js` | o ozdobach decyduje dzień pokazywanej pory roku, nie sam zegar |

## Ulice, woda, zieleń

| Plik | Dlaczego się różni |
|---|---|
| `game/src/street-space.js` | ulica 0,34 m nad terenem zamiast 0,62, zamknięte boki, nawierzchnie z mapy, chodniki na mostach |
| `game/src/road-surface.js` | nasz: jedna lista nawierzchni |
| `harness/stand_in_base.py`, `tests/test_stand_in_base.py`, `game/src/backdrop-buildings.js`, `game/src/device-profile.js` | nasze: lekki obraz całego miasta pod kaflami (ziemia, woda, lasy, drogi, bryły domów z kolorem dachu), z daleka zamiast kafli |
| `game/src/terrain-palette.js`, `game/src/base-layer.js`, `game/src/base-paint.js`, `game/src/base-window.js`, `game/src/base-worker.js`, `harness/base_layer.py`, `harness/street_atlas.py` | te same nawierzchnie na mapie z daleka i w atlasie |
| `game/src/road-traffic.js`, `game/src/transit-street.js`, `game/src/transport-stops.js`, `game/src/street-lighting.js`, `game/src/fountains.js`, `harness/terrain_crossings.py` | wysokość ulicy 0,34 m |
| `game/src/geometry.js` | pomosty, mosty, powtarzane modele, węższy margines gruntu |
| `game/src/water-structures.js`, `harness/water_structures.py` | nasze: pomosty i mosty |
| `harness/geography_osm.py`, `harness/area_pipeline.py`, `harness/validation.py` | pomosty, cmentarze i nawierzchnie z OpenStreetMap oraz ich kontrola |
| `harness/land_cover.py` | trawniki i lasy z pomiarów |
| `harness/tree_inventory.py`, `harness/vegetation.py` | drzewa z pomiarów, sosny, dosadzanie lasów |
| `game/src/vegetation.js`, `game/src/tree-impostors.js` | sosna jako osobna forma |
| `game/src/foliage.js`, `game/src/season.js` | pora roku z naszego przełącznika |

## Strona: dwa widoki, język, zdjęcia

| Plik | Dlaczego się różni |
|---|---|
| `game/src/main.js`, `game/src/hud/hud.js`, `game/index.html` | składają wszystko z tej tabeli |
| `game/src/hud/versions.js`, `game/src/hud/versions.css`, `game/src/hud/version-url.js`, `game/src/hud/version-prefetch.js`, `game/src/hud/twin.js` | nasze: „Dziś” i „Dawniej”, pory roku na górze |
| `game/src/city-clock.js`, `game/src/start-time.js`, `game/src/hud/graphics.js` | zostają przy przełączaniu widoku, prędkość czasu z adresu |
| `game/src/hud/photo-spots.js`, `game/src/hud/photo-spots.css`, `game/src/hud/photo-print.js`, `game/src/camera-rig.js` | nasze miejsca starych zdjęć i przybliżanie kadru |
| `game/src/hud/place-index.js`, `game/src/hud/place-search.js`, `game/src/hud/places.js`, `harness/search_index.py` | nasza wyszukiwarka adresów i miejsc |
| `game/src/hud/weather-panel.js`, `game/src/hud/weather-text.js`, `game/src/hud/weather-view.js`, `game/src/hud/weather.css` | pogoda tylko w „Dziś”, bez drugiego wyboru pory roku |
| `game/src/locale.js`, `game/src/locale/pl.js`, `game/scripts/lib/page-language.mjs`, `game/vite.config.js` | nasze: polski interfejs |
| `game/src/hud/city-pool.js`, `game/src/hud/collection.js`, `game/src/hud/credit-sources.js`, `game/src/hud/credits.js`, `game/src/hud/details-kinds.js`, `game/src/hud/details.js`, `game/src/hud/discovery.js`, `game/src/hud/entry-hint.js`, `game/src/hud/fact-text.js`, `game/src/hud/ride.js`, `game/src/hud/secret-progress.js`, `game/src/hud/secret-share.js`, `game/src/hud/selectable.js`, `game/src/hud/time-control.js`, `game/src/hud/transit-lookup.js`, `game/src/hud/walk.js`, `game/src/hud/hud.css` | teksty przez `tr()`, a w `hud.css` miejsce na dłuższe polskie słowa |
| `game/scripts/lib/credit-build.mjs` | silnik leży w cudzym repozytorium, więc jego historia nic nie mówi o wersji |
| `harness/cli.py`, `harness/experience.py`, `harness/package.py`, `harness/engine.py` | język, tytuł, wyszukiwarka, drugi widok i zdjęcia w pakiecie, strona w podfolderze |
| `harness/city_facts.py`, `harness/district_facts.py` | opisy pomostów |
| `harness/preview.py` | mniejszy podgląd SVG |

## Testy i opisy

| Plik | Dlaczego się różni |
|---|---|
| `game/tests/panel-blocks.test.js`, `game/tests/street-structures.test.js`, `game/tests/structure-decks.test.js`, `game/tests/strip-tolerance.test.js`, `game/tests/street-space.test.js`, `game/tests/unpaved-streets.test.js`, `game/tests/snow.test.js` | wysokość ulicy i nawierzchnie |
| `game/tests/landmark-geometry.test.js`, `game/tests/landmark-tiers.test.js`, `game/tests/architecture.test.js`, `tests/test_landmark_generic.py`, `tests/test_landmark_next.py` | wzory ścian i nasze przepisy |
| `game/tests/tile-memory.test.js`, `game/tests/tile-model.test.js`, `game/tests/tile-cache.test.js`, `game/tests/streaming-queue.test.js`, `game/tests/land-cover-paint.test.js`, `game/tests/hydrography.test.js`, `game/tests/start-page.test.js`, `game/tests/bench-route.test.js`, `game/tests/building-scan.test.js`, `tests/test_tile_memory.py`, `tests/test_tile_trim.py`, `tests/test_scene_tiles.py` | start, ruch i pamięć kafli |
| `game/tests/season.test.js`, `game/tests/photo-camera.test.js`, `game/tests/base-layer.test.js`, `game/tests/tree-impostors.test.js`, `game/tests/credit-build.test.js`, `tests/test_base_layer.py`, `tests/test_land_cover.py`, `tests/test_experience.py`, `tests/test_street_space.py` | pory roku, kamera, nawierzchnie, sosny |
| pozostałe testy, których oryginał nie ma | pilnują naszych plików z tabel wyżej |
| `docs/BUILD.md`, `docs/FIELDWORK.md`, `docs/QUALITY.md`, `docs/SCENES.md`, `docs/WEATHER.md`, `game/README.md` | opisy naszych dodatków |
| `.claude/skills/`, `docs/AIR*.md`, `docs/CITY-CARD.md`, `docs/FLIGHT*.md`, `docs/GEOMETRY-AUDIT.md`, `docs/LIVERIES.md`, `docs/LIVE_TRANSIT.md` | nie trzymamy ich: dotyczą rzeczy, których nie używamy |
