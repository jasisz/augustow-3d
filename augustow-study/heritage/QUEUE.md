# Kolejka zabytków (pętla)

Lista źródłowa: `heritage/list.json` (159 pozycji). Każdy obiekt: zdjęcie (Commons) → pomiar (`tools/street_frame.py`) →
wpis w `tools/townhouses.py` → build → zrzut (`tools/shoot_entries.py` + `tools/shot.mjs`) → porównanie ze zdjęciem.

## Zrobione (zdjęcie + pomiar + obejrzany zrzut)
Bazylika; Rynek 3, 4, 8, 12 (= Wojska Polskiego 2), 14, 16, 28; 3 Maja 9, 12, 16, 24, 30; Wojska Polskiego 7, 14.

Albatros, Mostowa 3 (zrobił Codex/Astra 2026-12-18: napis i ptak od Mostowej, taras ze schodami, hala z przeszkleniem,
długa elewacja od Młyńskiej; obejrzane 2 z 4 stron). Dom Turka po przebudowie + nowy pawilon (way 1085184707) + Mur Pamięci
(zrzuty `views/dt-*.png`; brak: rampa, okulusy w szczycie, nawierzchnia dziedzińca, strona pawilonu od dziedzińca do
porównania). Rynek 2 (zdjęcie Przykuta 2009).
Rynek 9 (Przykuta 2009; dach symetryczny, tylna połać niżej niż w pomiarze), Rynek 25 i 26 (Rakoon 2021, zdjęcie 7589;
przypisanie do adresów z geotagu i szerokości frontów – do potwierdzenia; dach za jaskrawy, przyciemnić).

## Zrobione tylko z pomiaru (wygląd tymczasowy, brak zdjęcia)
- Dom parafialny, ks. Skorupki 8 (rejestr) — szukać zdjęcia.

## Do zrobienia w obecnym wycinku (gminna ewidencja, bez zdjęć na Commons)
Rynek 7, 10, 11, 13, 15, 19, 20, 21, 30; 3 Maja 15, 19, 20, 25, 27, 31, 37 (d. starostwo); Polna 2, 3, 4;
Wojska Polskiego 1, 5, 9, 11, 13, 15, 18, 24; ks. Skorupki 7; Młyńska 35 (szkoła); Żabia 7; Tartaczna 24/26.
Zdjęcia: geotagowane serie „October 2021 in Augustów” (Rakoon, CC0) i „20181222 …” na Commons mogą je pokazywać.

## Wycinek powiększony 2026-12-18 (bbox 22.966,53.8375 – 22.998,53.854; 3620 budynków, 3579 z wysokością z pomiaru)
Mapa: `tools/cut_extract.py` z `city/podlaskie-latest.osm.pbf` (Overpass odrzuca automaty). Wysokości i teren:
`tools/gugik_heights.py` skleja arkusze z `city/gugik/`. Kolejność przy zmianie zasięgu: build bez `terrain_file` →
gugik_heights → wpisać overrides i `terrain_file` do area.json → build --tiles (skrypt wzorcowy: patrz historia, grow.sh).
Stary wycinek: `backup-rynek/`. Nie sprawdzone po powiększeniu: `./city water`, płynność w przeglądarce, intro.
ZROBIONE: Stara Poczta – 3 budynki (ways 246273171, 246273175, 246273166; zrzuty `views/c-poczta-*.png`; brak lukarn,
wschodnia ściana budynku głównego wyższa w pomiarze niż w modelu).
U CODEXA (Astra, zlecone 2026-12-18): Zarząd Wodny (247400029), Dworek Zarządu Portu (247400028), Willa Zasztowta
(439594803), kaplica Klęczącego Pana Jezusa (250105676); zdjęcia w `references/city/`. Po powrocie: build, testy, zrzuty.
DO ZROBIENIA w zasięgu: śluza Augustów, kaplica Truszkowskich (brak budynku w OSM przy podanych współrzędnych) i
cmentarze na Zarzeczu, MZA (biblioteka), pomniki.

## Nadal poza wycinkiem (następne powiększenie na NE)
Yacht Club, dworzec, cerkiew garnizonowa,
Dom Turysty, kościół MB Częstochowskiej, dworzec, kaplica Truszkowskich, Studzieniczna, Dom Drzewiarza i reszta listy.

## Cel
Całe miasto oddane możliwie wiernie i klimatycznie. Przy każdym domu: najpierw WSZYSTKIE zdjęcia z kategorii Commons,
ustalić która elewacja jest od której ulicy, dopiero potem model; zrzut każdej strony od ulicy porównać ze zdjęciami.

## Narożniki
W Augustowie jest sporo domów ze ściętym albo półokrągłym narożnikiem (parametr `corners` w przepisie `town_house`).
Przejrzeć wszystkie domy narożne: Rynek 12/Wojska Polskiego 2, Rynek 28, 3 Maja 9, 3 Maja 16 i kolejne z listy.
- 3 Maja 12: narożnik zaokrąglony zrobiony; brak łukowej attyki „1911” nad nim, wolutowych spływów szczytu ryzalitu,
  wsporników balkonów, podziałów okna klatki; najniższy stopień schodów wystaje spod chodnika.

- Sprawdzone na zdjęciach, narożnik prosty: Rynek 12, 3 Maja 16, 3 Maja 9. Do sprawdzenia: Rynek 28 i kolejne.
- 3 Maja 12: narożnik jest ŚCIĘTY (nie okrągły) i ma własną elewację: wejście, balkon, okna, attyka „1911” — zrobione.
- Dach nad ściętym/okrągłym narożnikiem: zlecone Codexowi (model Astra), po powrocie sprawdzić build, testy i zrzut.

## Trudne zadania → Codex (Astra)
Użytkownik pozwolił posiłkować się modelem Astra przez Codex przy trudniejszych budynkach (agent `codex:codex-rescue`,
`--model gpt-6.3-astra` — sama nazwa „astra” jest odrzucana). Albatros zlecony 2026-12-18. Nie edytować równolegle plików, nad którymi pracuje, i nie odpalać w tym czasie buildów.

## Dom Turka (3 Maja 16) – po przebudowie na Dom Pamięci Obławy Augustowskiej (otwarcie 2025-07-12)
Stan do oddania: front w żółtej cegle, boki kremowe z czerwonymi lizenami, szary dach, koniec skrzydła w cynku z
żyletkami, nowy pawilon (way 1085184707, 12×30 m), Mur Pamięci ze stel. Zdjęcia prasowe (tylko podgląd, nie publikować):
`references/domturka/`. Wgrane i sprawdzone na zrzutach 2026-12-18.
Artykuły podają adres 3 Maja 49, rejestr/Wikipedia/OSM – 16 (niewyjaśnione).

## Obejrzane zrzuty (2. przejście): Rynek 12, 14, 28, ks. Skorupki 8 – bez błędów; Skorupki 8 nadal bez zdjęcia.

## Poprawki do wcześniejszych
- Bazylika: pas arkadek pod rozetą transeptu i fryz arkadowy na szczytach, maswerki dużych okien
  (widać na `references/heritage/sk-gorski.jpg`), szczyciki na wieżach.
- Kamienice: tylne połacie Rynku 3 i 14 (wyższy okap od podwórza), faktura dachów, szyldy.
- Uwaga: `rtk grep` dopisuje numery linii — nie podawać jego wyniku jako ścieżek do `shot.mjs`.
- Restart serwera (`tools/serve.sh`) i zrzuty robić osobno, nie równolegle.
