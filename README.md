# Augustów 3D

Augustów w przeglądarce: całe miasto w trzech wymiarach, dzisiejsze i dawne. Działa z linku, także na telefonie.

**Zobacz:** https://augustow-3d.jasisz.workers.dev/ (wersja robocza, wciąż w budowie)

![Pierzeja Rynku w widoku „Dawniej”](obrazy/rynek-dawniej.jpg)

## Co można zrobić

- **Przełączyć „Dziś” i „Dawniej”.** Kamera zostaje w miejscu, zmienia się miasto.
- **Stanąć tam, gdzie stał fotograf.** Ikony aparatu na mapie prowadzą do miejsc, z których zrobiono stare zdjęcia, z tym samym kadrem i obiektywem.
- **Zmienić porę roku i godzinę.** Śnieg, jesień, zachód słońca, zapalone okna.
- **Kliknąć budynek** i sprawdzić, skąd wiadomo, jak wygląda, a co jest domysłem.
- **Wyszukać** adres, ulicę albo miejsce i wysłać komuś link do widoku.

## Skąd wiadomo, jak to wyglądało

**Dziś.** Około 8600 budynków. Obrys pochodzi z OpenStreetMap, teren i wysokości z pomiarów lotniczych GUGiK. Ponad 2300 budynków
ma własny opis wyglądu: zabytki i kamienice opracowane osobno, zwykłe domy złożone z typów i dopasowane do zdjęć. Reszta powstaje
z ogólnego przepisu.

**Dawniej.** To nie jest jeden rok, tylko mieszanka od początku XX wieku do wojny, z kilkoma późniejszymi wyjątkami.

| W widoku | Znaczy |
|---|---|
| Budynek w kolorze | stał tu dawniej: wiadomo to z rejestru, zdjęcia albo oceny po wyglądzie |
| Budynek biały | nie wiadomo, kiedy powstał |
| Brak dzisiejszego budynku | najpewniej powstał po wojnie |
| Budynek, którego dziś nie ma | odtworzony ze starych zdjęć |

Położenie wielu zburzonych domów wyliczono z perspektywy starych fotografii: najpierw odtworzono, gdzie stał aparat, potem
obrysy i wysokości. Dokładność jest różna, od około metra do kilkudziesięciu metrów na dalekim planie.

**To nie jest dokumentacja pomiarowa.** Kolory, niewidoczne ściany i część dat są szacunkiem i tak są opisane przy budynkach.
Jeśli coś się nie zgadza albo masz stare zdjęcie, załóż zgłoszenie w zakładce *Issues*.

## Co jest w repozytorium

| Folder | Zawartość |
|---|---|
| `Tyaicoon/` | silnik [Tyaicoon](https://github.com/shalenchanka/Tyaicoon) w wersji `8c507ac`, z naszymi zmianami |
| `augustow-study/` | dane Augustowa: opisy budynków, daty, źródła, narzędzia pomiarowe |
| `augustow-study/tools/` | skrypty, z których powstają opisy; `dawny.py` składa widok „Dawniej” |
| `augustow-study/heritage/` | lista zabytków, daty budynków, dziennik prac i zburzone domy |

Najważniejsze zmiany w silniku:

- przepisy na kościoły, kamienice, bloki z domami i pomniki (`harness/landmark_*.py`),
- tryb fotografa: kamera w dowolnym punkcie, z dowolnym obiektywem (`game/src/camera-rig.js`, `game/src/hud/photo-spots.js`),
- przełącznik wersji miasta i pory roku (`game/src/hud/versions.js`, `game/src/season.js`),
- polski interfejs i wyszukiwarka (`game/src/locale.js`, `harness/search_index.py`),
- mosty, pomosty i brzegi wody (`harness/water_structures.py`, `game/src/shoreline.js`).

Rzeczy przydatne innym miastom zgłaszamy do oryginału:
[tryb fotografa](https://github.com/shalenchanka/Tyaicoon/pull/29), [pory roku](https://github.com/shalenchanka/Tyaicoon/pull/63) i szybsze budowanie ([42](https://github.com/shalenchanka/Tyaicoon/pull/42), [43](https://github.com/shalenchanka/Tyaicoon/pull/43)).

## Jak zbudować lokalnie

Wymagania są takie jak w `Tyaicoon/README.md` (Python i Node).

```sh
cd augustow-study                                         # opisy modeli, około 40 sekund
../Tyaicoon/.venv/bin/python -I tools/townhouses.py
../Tyaicoon/.venv/bin/python -I tools/monuments.py
cd ../Tyaicoon
./city build ../augustow-study/area.json --tiles          # Dziś
./city play ../augustow-study/area.json --port 8137
```

Widok „Dawniej” składa `augustow-study/tools/dawny.py`. Korzysta on też z plików roboczych w `augustow-study/city/`, których
nie ma w repozytorium, tak samo jak surowych siatek wysokościowych GUGiK (około 5 GB) i gotowej strony.

## Źródła i licencje

- **Mapa:** © autorzy [OpenStreetMap](https://www.openstreetmap.org/copyright), ODbL 1.0.
- **Teren i wysokości:** GUGiK, numeryczne modele terenu i pokrycia terenu (skaning laserowy 2025).
- **Wygląd budynków:** odczytany z Wikimedia Commons, Google Street View, zdjęć własnych, publikacji prasowych oraz starych pocztówek
  i fotografii, między innymi z Narodowego Archiwum Cyfrowego i Podlaskiej Biblioteki Cyfrowej. Służyły do obejrzenia i **nie ma ich
  w repozytorium**. Strona pokazuje osiem starych pocztówek i zdjęć, do których prawa wygasły, nałożonych na miasto.
- **Zabytki:** rejestr i gminna ewidencja zabytków oraz Wikipedia, źródła w `augustow-study/heritage/list.json`.
- **Kod:** GPL-3.0, jak oryginalny silnik (`Tyaicoon/LICENSE`).

Autor: Szymon Teżewski. Modelowanie wspomagane przez Claude i Codex.
