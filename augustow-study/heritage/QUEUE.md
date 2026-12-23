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
- Dom parafialny, ks. Skorupki 8 (rejestr) — zrobiony według Street View 2024.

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
ZROBIONE: kaplica Truszkowskich (way 1551117490, 53.84906/22.98925; zrzut `views/c-kaplica-truszkowskich.png`;
uproszczenia: dach czterospadowy zamiast wielobocznego, wieżyczka jako pełny klocek zamiast ażurowej dzwonniczki).
OPUBLIKOWANE 2026-12-18: repo jasisz/augustow-3d, strona https://jasisz.github.io/augustow-3d/ (Pages z `docs/`);
po każdej partii: build → `TYAICOON_BASE=/augustow-3d/ ./Tyaicoon/city package augustow-rynek-tiles --engine --out "$PWD/docs"`
(najpierw `rm -rf docs`, potem `touch docs/.nojekyll`) → commit → push.
ZROBIONE: Biblioteka i Muzeum Ziemi Augustowskiej, Hoża 7 (way 245772040; zrzut `views/c-mza-a.png`, kamera
22.98205,53.83948,48,290,62). Braki: loggia to ciemny panel, nie wnęka; cegła bez faktury i zbyt nasycona; boczne
elewacje zgadywane (brak zdjęć); strona wejścia przyjęta od trawnika przy Hożej.
Zdjęcia pobrane, do zrobienia: domek obsługi śluzy (`references/city/sluza-7,8,9.jpg`), Urząd Miejski/ratusz
(`ratusz-0,2,4,6.jpg`, kategoria „City Hall in Augustów").
ZROBIONE 2026-12-18 (2. partia): dom obsługi śluzy (way 245882909, `views/c-sluza-dom.png`; strona z gankiem
przyjęta wg nasłonecznienia na zdjęciu); kaplica Truszkowskich PRZEROBIONA po uwadze użytkownika („źle zorientowana"):
szczyt wejściowy to ściana SW (lewa strona ramy, krawędź 7,5 m), wieloboczne zamknięcie od NE, przybudówka od NW;
UWAGA: na bocznej elewacji m liczy się od pełnej głębokości obrysu (9,1 m), nie od długości ściany.
Codex (Astra) oddał: Zarząd Wodny, Dworek Zarządu Portu, Willa Zasztowta, kaplica Klęczącego Pana Jezusa
(`views/c-wodny.png`, `c-zasztowt.png`, `c-kleczacy.png` obejrzane; `c-dworek.png` – zrzut nieudany, obejrzeć z bliska).
Jego łatka silnika (bloki `shape: column | sphere`) nałożona, testy 287 OK.
LEKCJA: przed wpisem obejrzeć WSZYSTKIE zdjęcia obiektu i wydrukować narożniki obrysu w metrach – nie zgadywać frontu.
NOWE ŻYCZENIE UŻYTKOWNIKA (2026-12-18): oddać augustowskie TYPY zwykłej zabudowy (bloki z wielkiej płyty, domy
jednorodzinne – „to też lekko schematy"), zamiast ogólnych ceglanych brył silnika. Plan: zebrać zdjęcia typowych bloków
i domów (Commons „Streets in Augustów" itd.), pogrupować budynki z OSM (building=apartments/house, kondygnacje,
obrys, wysokość z pomiaru) w kilka typów i podpiąć typy w profilu miasta (sprawdzić w silniku mechanizm stylów
zwykłych budynków: `harness/buildings.py`, `docs/BUILD.md`).
TYPY ZABUDOWY v1 ZROBIONE 2026-12-18: `tools/typology.py` (po gugik_heights; dopisuje do building_overrides
`roof_shape` i `finish{family,type,wall_color,roof_color}`); silnik: osm_footprints.py przyjmuje je z overrides,
building_fabric.py honoruje `finish.family`. Wynik: dom 1864, kostka 453, drewniany 156, blok 132, kamienica 106,
hala 10, bez zmian 858. Zrzuty `views/t-*.png`. Kolory i podział typów są SZACUNKOWE – do weryfikacji na zdjęciach
(Commons geosearch dostał limit zapytań; ponowić pojedynczymi zapytaniami, zdjęcia do `references/types/`).
Do poprawy w v2: strefy (centrum = kamieniczki), udział domów drewnianych wg ulic, dachy kopertowe, kolory bloków
wg osiedli, garaże/budynki gospodarcze.
UWAGA DYSK: 2026-12-18 build padł na braku miejsca (48 GB zajmuje tmp innego projektu użytkownika – nie ruszać).
ZROBIONE (3. partia 2026-12-18): Urząd Miejski, Młyńska 35 (way 228291564; `views/c-urzad-a.png`, `c-urzad-b.png`;
braki: ciemny parter tylko od ulicy, szczyciki attyk od Młyńskiej, okna szacunkowe). UWAGA: prostokąt `annexes`
trzeba dać z zapasem poza obrys, inaczej zostają cienkie ściany na pełną wysokość.
Typy v1.1: palety wg zdjęć z `references/types/` (widok z komina MPEC: bloki kremowe/żółte/seledynowe/łososiowe,
dachy domów czerwone, brązowe, grafitowe; nowsze apartamentowce z brązowymi dachami).
UWAGA użytkownika 2026-12-18: Urząd Miejski (dawna SP1, Młyńska 35) jest teraz BIAŁY – zmienione; kolor parteru po
przemalowaniu nieznany (zostawiony ciemnoszary), brak aktualnego zdjęcia.
DO ZROBIENIA w zasięgu: śluza Augustów (komora),
cmentarze na Zarzeczu, pomniki.

## Wycinek powiększony 2. raz 2026-12-18: bbox 22.966,53.8375 – 23.034,53.866 (4832 budynki, 4767 z pomiarem)
Kopia poprzedniego: `backup-centrum/`. `tools/grow.sh` robi teraz też typy zabudowy. Zrzuty `views/big2-*.png`.
W zasięgu doszły (na razie bryły z pomiaru + typ): cerkiew garnizonowa / kościół MB Częstochowskiej, Oficerski
Yacht Club (budynek, portiernia), Dom Turysty (Hetman), willa prezydenta (YKP), dworzec kolejowy, wieża ciśnień,
Dom Drzewiarza, przystanek Augustów Port, cmentarz żydowski. NASTĘPNE: te obiekty po kolei (zdjęcia z Commons wg
kategorii z list.json), zaczynając od cerkwi garnizonowej i Yacht Clubu.
Poza zasięgiem zostają: Studzieniczna (kościół, kaplica, dzwonnica; cmentarz parafialny już jest), śluzy Przewięź i Swoboda, obwodnica.

## Nadal poza wycinkiem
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

## 2026-12-18 (popołudnie) — kościoły, Rynek, nagrobki, „ołówki"

Zrobione i obejrzane na zrzutach:
- Kościół MB Częstochowskiej (dawna cerkiew garnizonowa, way 245272553): town_house + bloki wieży i iglicy; iglica szacowana (ok. 36 m).
- Kościół Miłosierdzia Bożego (way 229427625): nowy parametr `frame_turn_deg` (plan obrócony o 45° w działce); ściany boczne schodkowo.
- Sześć obiektów NE od Codexa/Astry (OYC 303728338, Dom Turysty 245170407, wieża ciśnień 289951617, Dom Drzewiarza 440039663, willa YKP 245272671 — NIE 245272584, dworzec 70993213 przy Kolejowej 13). Podglądy w views/heritage-ne/.
- Rynek: kolumna Zygmunta Augusta (`stacked_shapes`, cel osm-node-846078373-memorial-0, area.json `memorial_nodes`), 81 drzew w parku (`planted_covers`), fontanna (fountains.json; wygląd SZACOWANY, brak zdjęcia), start mapy na Rynku (`experience.home`).
- Nagrobki cmentarza katolickiego: od 23.12.2026 prawdziwe miejsca z ortofotomapy (tools/cmentarz_parafialny.py) zamiast `grave_field`.
- Mostowa 21 (drewniany dom z gankiem, way 245475206).
- tools/slender.py: 110 małych budynków z wysokością korony drzewa dostało domyślną wysokość (w grow.sh przed typology.py).
- Typologia v1.1: domy ceglane, więcej drewnianych, szersze palety.

Lekcje:
- Identyfikatory OSM w area.json (memorial_nodes/ways itp.) muszą być TEKSTEM.
- Wpisy pomników i nagrobków pisze tools/monuments.py (townhouses.py ich nie rusza).
- street_frame.py czyta mozaikę arkuszy; `WAY:ulica@45` obraca ramę.
- Nie zapisywać stron WWW w references/ (*.html jest teraz ignorowany); zdjęcia prasowe tylko lokalnie, bez wpisu w sources.
- Sprawdzać „largest render tile" w wyniku buildu (limit 1,57 MB).

Otwarte:
- Atol (way 244913029): moja wersja odrzucona przez użytkownika; przerabia Codex/Astra ze zdjęcia z drona (references/atol/a1.jpg), podglądy mają trafić do views/atol/.
- Mostowa: 44 budynki, zrobione tylko nr 3 (Albatros) i 21. Commons nie ma więcej zdjęć — potrzebne zdjęcia uliczne (Mapillary/KartaView) albo wskazówki użytkownika.
- Fontanna na Rynku: znaleźć zdjęcie. Ścieżka wchodzi na cokół kolumny. Nawierzchnia placu (mozaiki) niezrobiona.
- Cmentarze: (nagrobki na alejkach: poprawione. Cmentarze żydowskie: zrobione, tools/cmentarze_zydowskie.py.) (Cmentarz żołnierzy radzieckich, 1314900512: zrobiony, tools/cmentarz_radziecki.py.)
- Iglica cerkwi: prawdziwa jest wklęsła; schody boczne Miłosierdzia Bożego do wygładzenia.

## 2026-12-18 (wieczór)
Zrobione:
- Kolory dachów z ortofotomapy GUGiK (tools/roof_colors.py, w grow.sh po typologii): 4695 dachów, szaro-niebieskie odczyty sprowadzone do szarości.
- Atol i stróżówka od nowa (Codex/Astra, wg zdjęcia z drona); wejście stróżówki przeniesione na przeciwną długą ścianę po uwadze właściciela — strona do potwierdzenia.
- Z własnych zdjęć właściciela i zrzutów Street View (lokalnie w references/moje, bez współrzędnych): 3 Maja 20, Wojska Polskiego 29, 29A, 39, księgarnia „Weritas” (Wojska Polskiego 9; do 20 XII 2026 omyłkowo wpisana jako Skorupki 9), Rynek 1, Mostowa 12A, Mostowa 12B (niebieski dom ze Słodziakiem).
Lekcje:
- W zrzutach `cam` heading to kierunek patrzenia kamery (fasada na NW → heading ok. 140); po każdym buildzie trzeba zrestartować serve.sh.
- Zdjęcia z komunikatora nie mają GPS: dopasowanie po szyldach i numerach.
Otwarte:
- 3 Maja 12 (Halickiego) przerabia Codex/Astra wg dwóch zrzutów — sprawdzić i wypchnąć.
- Niedopasowane zdjęcia: Greek Zorbas (adres niepewny, Kościelna 4?), Prestige House, Chreptowicza 11, dom nr 16, nr 18A, nr 5/5A, fryzjer Marek, nowe domy — zapytać o adresy.
- Rynek 1: ścięty narożnik bez własnych okien; 3 Maja 20: obejrzeć front od ulicy; WP 29A: okna wieżyczki i podcień to płaskie panele; Mostowa 12A: szczyt mało schodkowy.
- Bazylika: porównać bok z u10.jpg; kościół Miłosierdzia: iglica wg u12.jpg; kolumna Zygmunta wg u03.jpg.

- Street View w Chrome działa (2026-12-18): tools/street_views.py STUDY "ulica" daje po jednym widoku na budynek, obserwacje wpisuję do heritage/street_obs.json, tools/street_auto.py mierzy resztę i pisze heritage/street_auto.json (townhouses.py dołącza). Właściciel: "tak zrobimy całe miasto", Rynek koniecznie.
- Nawierzchnie ulic (prośba właściciela): Mostowa i Rynek mają kostkę z wachlarzowym wzorem, reszta asfalt — sprawdzić, co silnik robi z tagiem surface.

## 2026-12-18 (noc) — stan pętli
- Strona: https://augustow-3d.jasisz.workers.dev/ (Cloudflare, `npx wrangler deploy` z katalogu głównego po `city package … --out site`, baza `/`). `docs/` usunięte z repo i historii, GitHub Pages wyłączone.
- Obszar: bbox 22.910–23.121 / 53.817–53.871 (8626 obiektów). Poza nim brak arkuszy NMT/NMPT (północ > 53.875, skraje W/E) — dociągnąć arkusze, potem poszerzyć.
- Zasada właściciela: typy + adjust dla zwykłych budynków; każdy dom odstający od swojej ulicy dostaje ręczny wpis; zabytki pełna jakość.
- Ulice pierwszego przejścia (street_obs.json → street_auto.py): Mostowa cała, Rynek 4 pierzeje, 3 Maja nr 1–23 + 14. Dalej: 3 Maja od 18/25 w górę (lista: tools/street_views.py . "3 Maja"), potem Wojska Polskiego, Kościelna, Żabia, Młyńska, Kopernika, Hoża, Nowomiejska.
- Drugie przejście ręczne (odstające): Mostowa 12B niebieski, 22 czerwony drewniak, 18 wąska ceglana, 17 Żabka z kamienną wieżą, 6 dom handlowy z łukiem; Rynek 22 z attyką, 33, 27 biurowiec.
- Świecące okna: town_house gotowe (samples na szybę). Brakuje w landmark_church, Atolu, pomnikach; szyldy/witryny do zrobienia.
- Typy osiedlowe (bloki) — zrobić przy pierwszym osiedlu.
- Stróżówka przy Atolu: strona wejścia nadal nieustalona — zajrzeć w Street View.

## 2026-12-18 (noc) — priorytety od właściciela
„kościoły pozostałe, szkoły, kino, wszystko po kolei, sanatoria, mola, Willa Zasztowta do poprawki, pałac na wodzie, most".
Dodatkowo: Mostowa 6 przepisana ręcznie (była źle przypisana); cegła/deski na ręcznych budynkach — parametr `walls`
(Codex/Astra w silniku, pole części `pattern`); wiszące dachy — street_auto dzieli dach na skrzydła (roof_rects).
Stan priorytetów (2026-12-18 noc): kościoły Św. Rodziny (way 245960751) i św. Jana Chrzciciela (1414649447) — u Codexa
(zdjęcia `references/city/rodz-*.jpg`, `jan-*.jpg`); zostają: cerkiew (737421707), Studzieniczna (243385804, 243385803).
Pałac na Wodzie (244868321) — pierwsze przejście w street_obs, do ręcznego wpisu (rotunda od jeziora, wieże klatek).
Willa Zasztowta (439594803): za wysoki ślepy cokół na skarpie, brak sosen wokół, lewe skrzydło ma być kamienne — do poprawki.
Most na Mostowej (way 41336330): pomost ma trójkątne artefakty, brak barier i podpór — zadanie silnikowe (mosty).
Mola: silnik nie rysuje `man_made=pier` z OSM (ok. 180 w zasięgu) — zadanie silnikowe (pomosty na palach).
Szkoły: SP3 (228291569), SP4 (228291567), SP6 (228291568), I LO (245952068), II LO (245956073), ACE (245956074), ZSZ2 (291358448).
Kino Iskra (3 Maja 38, way 245150840) — pierwsze przejście zrobione, do ręcznego dopracowania. Sanatorium MOR (623099566).
Koszary (os. Bema, ul. 1 Pułku Ułanów Krechowieckich) — typy: „koszary drewniane" (żółte deski, brązowe listwy, dach
czterospadowy, ceglane kominy: nr 1, 3, 13) i „koszary ceglane" (żółtoszara cegła, czerwony gzyms: nr 5, 15, 11-szac.);
nr 1 ma ceglane ryzality ze schodkową attyką i wielkim oknem łukowym — do ręcznego wpisu. Szkoła nr 19, sklep 1A, 7A, 17
w pierwszym przejściu. Street View wewnątrz osiedla jest z 2012 r. Nieobejrzane: 245272549 (2), 245272770 (3), 245272690 (6),
245272668 (8), 245272644 (14) — osiedle Polanica/Turystyczna obok.

## 2026-12-18 (późny wieczór) — stan
- Zrobione i wdrożone: mola (128 z OSM, silnik `water_structures`), most na Mostowej (jeden pokład, barierki, podpory), kościoły Św. Rodziny i św. Jana Chrzciciela (+ plebania 244227221), koszary nr 1 ręcznie (front do dziedzińca, 3 ceglane ryzality), wykusze boczne Mostowej 6, mocniejsze deski w shaderze, `pattern` na pojedynczym bloku.
- Typy budynków: `heritage/types.json` + klucz `type` w `street_obs.json` (obserwacja nadpisuje typ, pomiar zostaje indywidualny). 5 koszar już na typach; przepinać resztę ulic i dodać typy bloków osiedlowych.
- Do poprawki: most — chodniki wyszły ciemne jak asfalt, jasny klocek przy południowym przyczółku; molo — jasny pasek ścieżki na pokładzie; kościoły bez rysunku cegły (dodać `walls="brick"`); wielkie okno koszar nr 1 powinno być łukowe; koszary 3 i 13 sprawdzić pod kątem ryzalitów; 52 mola z OSM nie weszły do sceny (128 z ~180) — sprawdzić dlaczego.
- Dalej z listy właściciela: cerkiew 737421707, Studzieniczna 243385804/243385803, szkoły, Kino Iskra, sanatorium MOR, Willa Zasztowta, Pałac na Wodzie (ręcznie).

## 2026-12-18 (noc) — po Studzienicznej
- Zrobione: białe trójkąty na brzegach (teren cięty po linii wody), jasne chodniki i najazd mostu, 4 mola z relacji OSM, poręcze tylko na szerokich molach, cegła na kościołach św. Jana i Św. Rodziny, kościół 243385804 i kaplica 243385803 w Studzienicznej.
- Do zrobienia: drzewa! Studzieniczna stoi w lesie i starym drzewostanie, a w scenie jest prawie łysa (tak samo Willa Zasztowta bez sosen); sprawdzić zadrzewienie z NMPT-NMT. Kościół w Studzienicznej: deski na elewacji frontowej pionowe, w szczycie ukośne (rysujemy poziome), brakuje drewnianej dzwonnicy i płotu z bramą.
- Widok na telefonie nigdy nie był sprawdzany.
- Pałac na Wodzie 244868321 zmierzony: skrzydło ok. 10.5-11.5 m, zaokrąglona część nad wodą 13-14.7 m, wieża klatki t 55-59 ok. 16.3 m, niski pas 6 m z tyłu (d > 31).

## Partia: drzewa, pałac, dzwonnica, bloki (2026-12-18)
ZROBIONE: 198 tys. drzew z NMPT−NMT (`tools/trees_from_heights.py` → `trees.json`, forma i korona szacowane); Pałac na Wodzie
(244868321); dzwonnica w Studzienicznej (1308484266); pionowe deski (`timber_upright`) na kościele 243385804.
NOWY TYP `estate_block` (silnik: `harness/landmark_estate.py`): bloki Wojska Polskiego 47, 51, 53 i Chreptowicza 1, 3.
Elewacje od Norwida według Street View (loggie, klatki, mansardy, napisy). Braki: schody i podjazdy przed usługami, szyldy; układ części okien od podwórek i oba fronty
Chreptowicza 3 są szacowane. Chreptowicza 5–13 to zwykłe czterokondygnacyjne płyty (następny kandydat na typ, z numerami
i pomarańczowymi polami przy klatkach).
- 2026-12-18 (poprawka): bloki WP 47/51/53 - rozstaw osi od ulicy policzony ze Street View (47 na wprost), balkony z dwoma otworami i belką, pionowe pasy, wnęki, piętro wysunięte nad balkony od Norwida. Szacowane: które otwory to drzwi, prawa część 53.

## Najpierw: duchy (od 2026-12-18)
Lista i źródła w `GHOSTS.md`. Kolejność: 1) ustalić położenie cerkwi na rynku i ratusza (zdjęcia rynku + plan 1929), 2) modele:
synagoga, cerkiew na rynku, cerkiew nad Nettą, ratusz, 3) warstwa „Czego już nie ma" w przeglądarce. Potem szkoły i kino.

Z listy właściciela (2026-12-18): Żabia 7 - skarbówka z dawnym Jatke Klojzem z tyłu (way 250102563, zrobione w `_tax_office`, w starym
widoku ceglany stan z 1945 r.: szczyt z czterema półokrągłymi oknami i okrągłym okienkiem); ul. Tartaczna: tartak, Dom Drzewiarza i
zachowane stare domy (w tym Tartaczna 24/26 z listy zabytków) - do zrobienia teraz i jako „stoją do dziś" w starym widoku.

Puste obrysy: 4 hale tartaku usunięte (`absent` w `building_overrides`, zawsze z dowodem). Bez zmierzonej wysokości jest jeszcze 130
budynków, 65 z nich większych niż 60 m2 (największe: 440042684, 1529402830, 1563108059). Każdy jest albo rozebrany, albo nowszy niż pomiar
z maja 2025; sprawdzać pojedynczo, nie usuwać hurtem. Hale tartaku do widoku „Dawniej": opis w TODAY.md.

## Noc 2026-12-18/19: ulice dom po domu (Street View + pomiar + arkusz zrzutów)
ZROBIONE: Rynek, 3 Maja, Mostowa, Wojska Polskiego, Żabia, Polna, Kilińskiego, Sienkiewicza, Wierzbna, Zygmuntowska,
Jonkajtysa, Rybacka (bez kilku), Łazienna (cała poza 75 – dom zamazany w Street View, zostaje schemat), Kościuszki
(bez 58 i 18a), Raginisa, Kwaśna, Nadrzeczna 1-142 (bez 13A, 15A, 16, 30, 54, 65B, 68, 79, 82, 101, 106, 111, 113, 143, 145, 147A), Zarzecze 2-27, Partyzantów 1-42, Kasztanowa 1-46 (bez niewidocznych 3, 12, 16, 27, 31a, 32, 32a, 33, 35, 35A, 21), Portowa, Wybickiego 2-54,
Młyńska, Kościelna, ks. Skorupki, Hoża. W toku (agent): Kopernika, Nowomiejska, Mickiewicza, Młodości, Wilcza.
Zrobione też: Dąbrowskiego, Garncarska, Ogrodowa (bez 14a), Wiejska (bez zamazanych 15 i 17), Żytnia 2, 3, 5, 7, 9, Jarzębinowa (bez 2A, 12a, 22), Cicha (bez 2 i 6).
DALEJ: Storczykowa, Licealna.
TYPY: `tools/plain.py` – `low` (niski dom), `cube` (kostka), `twins` (połówka bliźniaka z lat 70.; `back` = cofnięty
kawałek frontu, `sills` = poziomy okien). Każda ulica ma `tools/<ulica>.py` i przedziały lat w `heritage/dates-<ulica>.json`.
Kościuszki 10 we wrześniu 2024 było w budowie – wygląd zgadywany, do sprawdzenia na miejscu.

## Boki domów (życzenie: sprawdzać każdy dom, o ile widać bok)
Punkty widokowe: 309 ścian w centrum (Rynek, 3 Maja, Mostowa, Wojska Polskiego, Skorupki, Kościelna, Hoża). Zmierzone wpisy w `tools/sides.py`; reszta ma boki z automatu (`quiet_sides`).
Zrobione (tools/sides.py): Rynek, 3 Maja, Mostowa, Wojska Polskiego, Kościelna, ks. Skorupki, Hoża, Zygmuntowska, Kilińskiego, Sienkiewicza, Młyńska, Wybickiego (większość boków za drzewami), Rybacka, na ile widać boki. W toku: Nadrzeczna, Portowa, Wierzbna (zmierzone najlepiej widoczne ściany; zostały ukośne widoki). DALEJ: pozostałe ulice, od centrum na zewnątrz.

## Dawniej: do odtworzenia z pamięci mieszkańca
- **Spartak** – zrobiony 2026-12-20 (`tools/spartak.py`).
- **Stodoła nad Neckiem** – PRL (podane przez mieszkańca); miejsce, lata i wygląd do ustalenia.
- **Motel** – powojenny, dziś go nie ma; miejsce i lata do ustalenia. Powojenny, więc nie pasuje do widoku przedwojennego: osobna decyzja, jak pokazywać budynki PRL-u.

## Wskazane przez mieszkańca
- **„Dom Muminków”** – aleja Jana Pawła II; do obejrzenia w Street View i zrobienia ręcznie (bez nazwy na ścianie, jeśli to szyld).
- **Perełki**: przy obchodzeniu ulic wypatrywać nietypowych domów (wieżyczki, dziwne dachy, własnoręczne detale) i robić je ręcznie, jak zabytki.

## Wygładzanie (19 grudnia 2026)

- `tools/smooth.py` zamienia rzędy cienkich plasterków (wykusze, łuki, skośne dachy, poręcze) na gładkie bryły `loft`; prawdziwe schody zostają. 394 budynki.
- `_cut` w `tools/today.py` rysuje skośną ścianę jako jeden `prism`; `out` przesuwa prostopadle do ściany, więc szyby trafiają w ramy (Młyńska 20).
- 3 Maja 57 to dom zakonny Franciszkanek Rodziny Maryi: pełne ceglane szczyty o zaokrąglonym obrysie (wskazane przez mieszkańca).
- Śródmieście 31/31, Osiedlowa 10/10, Chwalczewskiego 11/12 gotowe. Dalej: Licealna, Norwida, Orzeszkowej, Sosnowa.
- Pałac nad Neckiem, Rajgrodzka 186, z garażami i fontanną (`tools/rajgrodzka.py`; lata 90., wiedza miejscowa). Strona od jeziora to szacunek ze zdjęć lotniczych. Brak białego ogrodzenia przy drodze.
- Rajgrodzka do końca: 105 adresów, od miasta na zewnątrz, po Orzeszkowej i Sosnowej.

## Stare drewniane, dziś przebudowane → „Dawniej” (19 grudnia 2026)

Domy, w których widać starą drewnianą bryłę pod nowym tynkiem, sidingiem czy blachą, dostają w „Dawniej” wygląd sprzed przebudowy:
deski, małe okna ze szprosami i okiennicami, ganek, gont lub dachówka, bez nowych lukarn, balkonów i dobudówek. Bryła i miejsce prawdziwe,
wykończenie „odtworzone według typu” (Estimated), chyba że jest stare zdjęcie. Kandydaci (na oko):
Kopernika 7, 10, 14, 21, 25, 26, 28, 35, 61 (może 13, 18, 32, 47); Młyńska 10, 17, 18, 31, 32, 36, 39, 45, 51, 53; Kościelna 20, 22, 26;
Skorupki 7, 20, 21, 23, 24, 26 (może 15, 22, 28); Hoża 13, 17 (może 6, 25, 29); Partyzantów 5, 10, 14, 24, 26, 28, 32, 36; Kasztanowa 5, 8A, 26, 31, 37;
Dąbrowskiego 1, 2, 15 (może 4, 8, 11); Wiejska 6, 12, 20, 29, 31 (może 25); Nowomiejska 8, 13, 16, 19, 24A, 25, 26, 32, 33, 47, 50, 62, 62A, 66, 74, 85, 90, 91, 98, 99, 126;
Młodości 8C, 12, 23; Wilcza 25, 27 (może 21); Sosnowa 9, 14, 16, 20 (może 6, 12, 18); Orzeszkowej 1 (może).

## Pory roku i trawa (19 grudnia 2026)

- Pora roku wynika z daty zegara miasta (`game/src/season.js`): zima 1.12–14.03, wiosna 15.03–31.05, lato 1.06–14.09, jesień 15.09–30.11; `?date=RRRR-MM-DD`. Liściaste zimą gołe.
- Trawa z ortofotomapy GUGiK (`tools/lawns.py` → `lawns.json`, `surveyed_cover_file`); grunt 60 cm zamiast 7 m na piksel.
- Rajgrodzka partia 1 (Kwaśna – 41b, 31 domów) w `tools/today.py`; do końca ulicy jeszcze ok. 150–200 domów.

## Mostki, cerkiew garnizonowa, następne stare zdjęcia (19 grudnia 2026)

- Zrobione: dwa mostki zwodzone na bulwarze przy Zarzeczu (`lifting_bridge()` w `tools/monuments.py`; dawne schodki wyłączone przez `gone_ways`), cerkiew garnizonowa i domy z pocztówki w „Dawniej”, Rajgrodzka 71–111.
- Do zrobienia w „Dawniej”: rynek z wieży ok. 1910 (młyn parowy z kominem przy Nowomiejskiej, stróżówka cerkwi ze schodkowym szczytem, cała pierzeja), panorama znad Netty (piętrowy drewniany dom nad rzeką), dawny most zwodzony na kanale, sąd przy Długiej.
- Dzisiejszy kościół w koszarach: ganki boczne są po obu stronach, 16,9–21,6 m od frontu; dziś model ma jeden i w złym miejscu.

## Told by a resident, 2026-12-19
- [x] Yacht club before the war: bare brick, confirmed by photographs of 1935-1938 (tools/wskazane.py)
- [x] Nowomiejska 3: the shopping pavilion with the zigzag roof (way 247011212, tools/wskazane.py)
- [x] Kwaśna near Nadrzeczna: the tobacco drying barn, gone since, seen in Street View of May 2013 (old view); others still to find
- [ ] Hunt for old barns everywhere, also in older Street View and on the 1944 aerials
- [x] Studzieniczna: the presbytery of today is new, the old one burned down (old view: today's house goes)
- [x] The organist's house: Studzieniczna 9 (way 440044861), rebuilt from 2024 as the parish house; old form from Street View 2012 (tools/wskazane.py)

## Pointed out on 2026-12-19
- [x] The yards behind the market (tools/podworka.py): the brick house and the long wing by Kościelna, the flats with five gables, the rear of the culture house, Skorupki 2, Rynek 11a and 11b, the corner house at Mostowa, the shops of Kościuszki, the hotel wing on Kopernika, sheds and garages.
- [x] The water sports base (the canoeists), the timber steps on the jetty and the skatepark.
- [ ] Baraki, a neglected district with many good houses: Ustronie, Bystra, Waryńskiego, Limanowskiego, Ramotowskiego, Jaćwieska, Prądzyńskiego (tools/baraki.py).
- [ ] Still generic near the market: Targowa 247010345, Kościelna 1085184708, Kościuszki 440237603 and 440236298, yard buildings 440236257, 440236401, 440236753, 440236777, 440236824, 440236914, 440236438, 244877265, 440237271, 1174740730.

## Old panoramas (found on 2026-12-19, looked at, never copied)
- [x] The bank of the Netta about 1935 (tools/nadnetta.py): a postcard and a negative of Henryk Poddebski, National Digital Archive 3/131/0/-/3/12, both from the turret of the Water Board by the lock.
- [x] The river church moved some 65 m west after the two views; close views are scans 17-20 of the same unit.
- [ ] Same unit, 24 scans of 1935-1936: 1, 14, 15, 16 the Water Board with its turret and the steamer "Emilia Plater"; 11 the timber yards, rafts and a bridge to the north-east; 2, 3, 8-10 the town from the lake; 21 a school; 24 the Officers' Yacht Club.
- [ ] 3 Maja 37 on both views: two storeys with roof terraces; today it looks different.
- [ ] 41 photographs of 1915 by Alfred Kuehlewindt on jzi.org.pl: the market, its church, the streets, the canal bridge, the town from across the river.
- [ ] The market from the basilica tower before 1915: the whole south-east row, the steam mill with its chimney, the lodge with stepped gables.

## 2026-12-19: Długa, Necko, koszary
- [x] Długa z dwóch zdjęć: dawny sąd w miejscu kina Iskra, trzy nieistniejące domy, ceglana ściana Domu Turka, wazony na 3 Maja 12 (`tools/dluga.py`)
- [x] Drewniana pływalnia na Necku i Biała Góra jako goły piasek (`tools/plywalnia.py`); położenie pływalni z dokładnością do kilkudziesięciu metrów
- [x] Kasyno oficerskie i 19 nieistniejących bloków koszar (`tools/kasyno.py`); kasyno z dokładnością do ok. 20 m, obok dzisiejszej bieżni
- [x] Dziewięć zdjęć lotniczych z października 1944 dopasowanych do planu; wynik dla każdego budynku w `heritage/dates-aerial.json`, zniknione domy w `tools/z_lotu.py`
- [x] Ulice, brzegi Netty, port i wyspy z 1944 (`tools/plan1944.py`, `heritage/plan-1944.json`); poza zasięgiem zdjęć zostaje plan dzisiejszy
- [ ] Brzeg Necka, pola i sady z 1944; drzewa na dzisiejszych osiedlach, których wtedy nie było

**PRL odłożone (2026-12-19):** robimy tylko „Dziś” i „Dawniej”. Motel, stodoła nad Neckiem i rynek z czasów PRL czekają. Spartak jest przedwojenny: robimy do „Dawniej”.

## 2026-12-20: „Dawniej” dom po domu
- [x] Osiedla, wille, altanki i szopy powojenne wyszły z „Dawniej” razem z ulicami (`tools/pozniejsze.py` → `heritage/dates-later.json`); zostaje 879 dzisiejszych budynków
- [x] 18 stojących domów odnalezionych na zdjęciach z 1944 (`heritage/dates-dachy.json`): Tartaczna 22A, 30, 32, 34, Klubowa 5, 29 Listopada 7, Skorupki 9 i inne
- [x] Domy bez dat ocenione po wyglądzie (`heritage/old-by-look.json`): stare w kolorze, przebudowane w deskach, późniejsze tylko w „Dziś”
- [ ] „Dziś”: Tartaczna (pozostałe domy), 29 Listopada, Słowackiego, Staszica, Konarskiego, Borki; potrzebny podgląd ulic
- [x] Białe, niepewne domy porównane po kolei ze zdjęciami z 1944: 61 z dachem zostaje w kolorze, 256 bez dachu wypada; na biało zostały tylko okolice poza zdjęciami (około 60, głównie wsie za lasem)
- [x] Trzecie przejście: razem 177 zaginionych domów i stodół w `heritage/roofs-1944.json`; w mieście nie widać już pominiętych dachów
- [x] Drugi przegląd zdjęć z 1944: 146 kolejnych domów i stodół, których dziś nie ma (`heritage/roofs-1944.json`); zwykłe zaginione domy pokazane w deskach, nie na biało
- [x] Ulice w „Dawniej” przestały być łyse: 42 km płotów, bram i słupów, ok. 4 tys. drzewek, grządki (`tools/ploty.py`, silnik `harness/fences.py`)
- [x] Spartak (`tools/spartak.py`), śluza ze zwodzonym mostem i tratwami (`tools/sluza.py`), spalony dom Kościelna 16 w „Dawniej” (`tools/z_profilu.py`)
- [x] „Dziś”: Klubowa i Tartaczna (`tools/lipowiec.py`), chatki Chreptowicza (`tools/chreptowicza.py`; w 1944 stał tylko nr 10), Konopnickiej (`tools/konopnickiej.py`, bloki i klinika w `tools/today.py`), Świerkowa (`tools/swierkowa.py`)
- [x] Konopnickiej 3 (ewidencja, lata 30.) w obu widokach
- [ ] Konopnickiej 16 (ewidencja aug-034, ok. 1930): pod tym numerem nie ma budynku na mapie; ustalić, który to dom
- [x] Długi dom robotników tartaku, Tartaczna 30 (55 m, stał w 1944), w obu widokach (`tools/swierkowa.py`)
- [x] „Dziś”: Staszica, 24 domy (`tools/staszica.py`); zostają 3, 7, 40–46
- [x] Ratusz z trzech pocztówek: wieża przy froncie, skrzydła pod przyczółkami (`tools/dawny.py`)
- [x] Koszary 1, 3, 5, 11, 13, 15 odwrócone frontem we właściwą stronę (`tools/koszary.py`); ceglane w „Dawniej” parterowe, bo piętro jest z innej cegły (oszacowanie)
- [x] Wielka Synagoga w rozmiarze z murów widocznych w 1944 (36 × 20 m), Jatke z gankiem, nowy Bejt Midrasz po drugiej stronie Zygmuntowskiej (miejsce oszacowane), studzienka w Studzienicznej sprzed wojny
- [ ] Koszary nr 17 i 19 (szkoła): obejrzeć fronty tak samo
- [ ] dziedzictworegionalne.pl: otwarte archiwum zdjęć regionu, przejrzeć Augustów
- [ ] Do „Dawniej” ze starych fotografii na Facebooku (tylko do oglądania): dom Ślusarskich na Długiej ok. 1910, pierzeje rynku z 1915, biały budynek nad Neckiem 1933
- [x] Duży dom na Zarzeczu spalony w lipcu 2023: Zarzecze 20 (`tools/zarzecze.py`), stoi; przedwojenny (wiedza miejscowa), zgodnie ze zdjęciem z 1944
- [x] Skorupki 9 na rogu Ściegiennego: drewniany dom zamiast omyłkowego „Weritas”; Skorupki 8: front według Street View

## 2026-12-20: Słowackiego, Konarskiego, 29 Listopada
- [x] Słowackiego 1–46 (tools/slowackiego.py), Konarskiego 2–44 (tools/konarskiego.py), 29 Listopada 7, 11, 13, 15, 17 and the concrete frame 4b (tools/listopada.py).
- [x] The red timber house Słowackiego 8 is of after the war: a field with shell holes on the aerial photograph of 1944.
- [x] Trace of a foundation: the plot of the Great Synagogue is empty and fenced to this day; the ground model shows it 10–25 cm higher than the land around, the orthophotograph a pale strip along the street. The place of the evangelical church lies under a low modern building, nothing to be seen.
- [ ] Not seen well from the street: Słowackiego 2b, 5, 17b, 17c, 21, 25, 26, 9B, 9C, 48–70; Konarskiego 46; 29 Listopada 9 (hotel), 2, 6–20.
- [ ] 29 Listopada 7 stood in 1944: what was it, and how did it look?
- [x] The Paszkowski collection in the Podlaska Digital Library: two panoramas from the tower already used; the rest of "Augustów i okolice" is lakes and woods of the sixties.
- [x] Borki by the river: Nad Nettą 3–22 (tools/ulica_nad_netta.py), Żeglarska 1–25 (tools/zeglarska.py), Wioślarska 1–18A (tools/wioslarska.py).
- [ ] Wioślarska 2: a hut of dark logs, older than its street, outside the aerial photographs of 1944 - how old? Still standing after 2013?
- [ ] Not seen: Nad Nettą 2; Żeglarska 6, 8, 16, 18, 27 (7 and 17 are blurred); Wioślarska 3 (the ground is empty on the height model), 15, 18, 20.
- [x] architecture.json holds one building a line: 46 MB instead of 80.
- [x] Borki 3–29 (tools/borki.py, 16 houses). In the old view too: the log cottage by Borki 24 (way 440237082, no address on the map), Wioslarska 2, and Borki 5 in boards; ages estimated, outside the photographs of 1944.
- [ ] Borki 1, 1a, 2, 3a, 14, 15, 17, 20, 20a, 22 and the house numbered 24 not seen; 11 and 13 are blurred.
- [x] The estate on Obroncow Westerplatte (1, 1a, 3, 5, 7, 9, 11, 13, 15) and Sucharskiego (2-15), recipe estate_block as in Norwida 1-2 of tools/today.py. Seen: no. 1 has a beige end wall with a sage field and six floors of loggias at its side; no. 5 is white-grey with brown stair strips, a blue-grey field and a porch with a ramp; no. 7 beige with blue and grey squares; no. 11 and 13 white and yellow with stepped loggias and red roofs full of roof windows; Sucharskiego 8 a blue-grey corner house with an upper floor in sheet, beside it a house of bare pale block never finished; no. 9 under a hipped roof with solar panels behind thujas.
- [ ] Parts of a house that lie wholly over the roadway are dropped by the builder: a porch standing 1.6 m out lost its doors at Wioslarska 12.

## Wypusty (Street View, August 2024): the trial of guessed fronts compared with the street
Guessing failed: the ten houses 58-40 were drawn as steep gables to the street; they are semi-detached pairs with the ridge along the street. Only size and height from the survey may be taken over; the ridge direction needs a look.
- 64 green house, gable to the street, grey ground floor, two floors of balconies on the right half under the deep gable; 62 white, grey tile roof, garage wing.
- 60 low salmon house, dark tile roof, gable sideways. 58/56 brown-pink, 54/52 yellow and cream, 50/48 cream over grey-brown, red-brown door canopies, 46/44 pale cream, blue-grey sheet on 46, 42/40 grey-cream, shop in the yard of 40 (no signs). Type: three rows of windows, two windows a house in each, a lean-to strip of roof under the top row, low ridge along the street, chimney on the party wall, low garages between the pairs, brick or stone piers and wooden or iron pickets, red block paving.
- 38 white, wide gable to the street, deep timber veranda on the first floor, brown ground floor, yellow brick piers.
- 33 new grey plaster house, steep brown roof, gable with two windows, hipped porch on two posts over stone steps, bare yard; 35 yellow twin with two front gables far back; a brown boarded garage at the road. 29 building site in 2024.
- 27 grey-white modern house with orange panels, corner terrace, stone garden wall with grey slats; 25/23 twin cubes: 25 salmon with two balconies full of flowers and a trellis, 23 green. 21 cream, broad low gable, brown stone ground floor, two balconies, outside steps in the middle, red pickets on yellow brick piers. 19, 17 behind tall hedges.
- 13/11 cream, long brown tile roof with a small gabled dormer, fieldstone wall with rails. 9 yellow shop house with three front gables and brown tile roof, low side canopies. 3 low grey sided house with a hipped sheet roof, black iron fence on red brick.
- 32 beige over red ground floor, grey seamed roof with a shed dormer; 30 mint gable, dark red roof, balcony; 28 behind two spruces; 26 white cube with grey-striped corner and wooden balcony; 24 white-grey cube behind thujas; 22 white cube with two balconies right, pink ground floor; 20 grey cube; 18/16 beige and white twin, dark tile roof, long balcony; 14 behind a spruce; 12 white cube with a pink ground floor.
- 10 low grey house under a wide seamed roof; 8 beige cube with a red chimney, garden fence of blue, green and yellow frames; 6 brown-grey cube with quoins and balcony; 4 grey-beige brick cube, balcony; 2 white and grey with brown panels; 69 green house with a deep timber balcony under a steep gable with an arched window.
- Done in tools/wypusty.py: 60, 58-40, 33, 25, 23, 6, 4, 2. The notes above from 14 down are one number off: the green timber-balcony house is 2, white with brown panels 4, bare brick cube 6, cube with quoins 8, beige cube with the red chimney 10, low grey house 12, white cube with the pink ground floor 14, behind the spruce 16, twin 18/20, grey cube 22 (or 24), behind thujas 24, white with grey stripes 26, behind spruces 28.
- Quick loop for one street: scratch/ulica.sh MODULE builds only the cut-out around Wypusty in seconds; tools/street_auto.py keeps its measurements (city/street_auto.cache.json).
- Wypusty second half done: 62 (the green gable; 60 is the white and salmon one beside it), 38, 32-8, 11, 9 (way 484959412), 3, 1, 43, 45, 27. Left to the engine: 64 (a low flat thing), 21 (half of the broad cream gable; the other half is another way), 19, 17, 13, 13A (behind hedges), 35, 31, 29 (building site), 41, 47a, 49, 51, 53 far from the street, 66-76 works and car yards.

## Rejestr: skąd wiemy i jak pewnie
- [x] `tools/rejestr.py` zapisuje dla każdego budynku źródło i pewność frontu, boków, tyłu i wieku; `heritage/BRAKI.md` to lista do uzupełniania, a nowe ustalenia (od mieszkańców, ze zdjęć) idą do `heritage/ustalenia.json` i wygrywają z wyliczeniem. Uruchamiać po każdej pełnej budowie.
- [x] Grzybieniowa, Prądzyńskiego 1 i 3, dom z bloczków z „2" (`tools/grzybieniowa.py`); Mur Pamięci (`tools/mur.py`); amfiteatr, Hotel Warszawa, sanatorium z pawilonem (`tools/uzdrowisko.py`)
- [x] Osada tartaczna z lat 20. (tools/robotnicza.py): Robotnicza 1, 2, 3, 5 z drugimi połowami; Leśna 4, 6, 8, 10, 12; Turystyczna 39; bloki Robotnicza 4, 6, 8; przy okazji Jeziorna 12 i 29, Turystyczna 79, Kolejowa 11, Wyszyńskiego 2 (hostel, błędnie przypisany wpis cerkwi) i 4 (żółta cegła). Leśna 4 zasłonięta drzewami, wzięta z bliźniaczej 6; tyły domów nieoglądane.
- [ ] Dalej z ewidencji: Tartaczna 19 (440039855, czy nie pomylona z 440039663); bez adresu 440039651 (białe ściany, ciemny szczyt, brązowa dachówka), 440039735; Wojska Polskiego 18

### Osiedle Westerplatte i Sucharskiego (zrobione 2026-12-20, tools/westerplatte.py)

Dwadziescia budynkow: Westerplatte 1, 3, 5, 7, 7a, 7b, 9, 11, 13, 15 i Sucharskiego 3, 4, 5, 7, 9, 11, 12, 13, 14, 15 (plywalnia).
- Nie widziane: podworko Sucharskiego 7, tyl plywalni, boki Sucharskiego 9 od sasiadow. Westerplatte 7 we wrzesniu 2024 bylo w rusztowaniach: kolory do sprawdzenia.
- [x] Dokonczone: Sucharskiego 2 (blok nad sklepem), 6, 8c (apteka), 8d (niedokonczony dom z pustakow), 8e (narozny sklep), 10, 10a z przybudowka; Westerplatte 1a i 1b; biurowiec z wygietym narozem przy Brzostowskiego (237779587). Nieogladane: podworko Sucharskiego 2 i 8e, wejscia Westerplatte 1a, dlugie boki biurowca. Zostal automat: niski budynek 629977917 przed 1b, garaze 245272767 i 245274324, sklep 1086560757.
- Pozniej, jezeli bedzie zrodlo: prawdziwa pogoda zamiast samej pory roku (setWeather w game/src/weather.js).
- Przewiez (59 budynkow, glownie domki nad woda): brak Street View na calej ulicy (sprawdzone 2026-12-20 w pieciu miejscach). Czeka na zdjecia; frontow nie zgadywac.
- [x] Turystyczna 43-69 (tools/turystyczna.py): 43, 45, 47, 49, 51, 53, 55, 57, 63, 65, 67, 69 z plotami. 41 zamazany w Street View; 49A, 59 i 61 w glebi, prawie niewidoczne.
- [x] Turystyczna 6, 8, 10, 12 (punktowce) i bialy blok 12A z dwoma skrzydlami.
- [x] Uwaga mieszkanca: Partyzantow 2 i 34a byly zgadywane zza drzew i wyszly zle. Zrobione od nowa (tools/partyzantow_drewno.py). Stary Dom 34a to jeden budynek przeciety na mapie na dwie czesci (247404175 i 247404178).
- [ ] Wniosek: przejrzec inne wpisy z "only glimpses", "hidden", "estimated" w opisie i obejrzec je z drugiej ulicy oraz ze starszych lat; sprawdzic, czy dom nie jest na mapie przeciety.
- [ ] Turystyczna dalej: osiedle lesnikow 1-21 (trzy powtarzalne typy, nadlesnictwo pod 19), 23-31, 77, 79A, 81. Potem Bluszczowa.

## 2026-12-20: Baraki, deskowanie, szyby; potem hotele i nowe bloki

- [x] Zachodnie Baraki (tools/baraki_most.py): Warynskiego 17, 19 i sasiedzi, Sluzowa, Krotka, Flisakow, Stawy, Saperow, Retmanska, Karczma Kaktusik. Zostaly: Warynskiego 9, 11, 12, 23, 48-73; Sluzowa 3a, 6, 10; Stawy 8; Saperow 6A, 9; Retmanska 2A, 4, 7.
- [x] Pomnik przy sluzie to kapliczka sw. Jana Nepomucena (wiedza miejscowa); podpis bierze nazwe z modelu.
- [x] tools/deski.py: Tytoniowa 2 (szczyt na podcieniu), Rajgrodzka 21a (sparogi od Kwasnej), szczyty w jodelke: Partyzantow 5 i 10, skosne pola Nadrzeczna 9; pionowe deski pod oknami w domach drewnianych.
- [ ] Deskowanie, dalsze sprawdzanie na Street View: Zygmuntowska 40, 44, 45, 47, 48, 64; Nadrzeczna 21, 23, 72; Kasztanowa 14, 28, 30, 38, 40; Skorupki 9; Kwasna 7, 38, 44; Rybacka 13; Kilinskiego 18, 20; Mostowa 6, 23; 3 Maja 58; Dabrowskiego 15; Kosciuszki 6, 13, 17, 23, 32 (opaski i okiennice). Szukac innych sparogow.
- [x] Szyby w dzien: firanki i odbicie nieba zamiast czerni (silnik). Do przejrzenia okna szersze niz 1,2 m bez podzialu.
- [x] Tytoniowa 1 (430332414), Retmanska 4, Saperow 6A, Stawy 6A. Saperow 9 to pusta dzialka. Turystyczna 1-21 (tools/turystyczna_lesnicy.py); 13, 13A, 15A, 17 i 21 maja kolory zgadywane.
- [x] Pionowe deski: Skorupki 9, Mostowa 23, Zygmuntowska 44; dwubarwny szczyt Nadrzecznej 21.
- [x] Dawniej: cmentarz ewangelicki i inne cmentarze bez grzadek; seminarium biale, bez dzisiejszego podjazdu.
- [x] Hotele (tools/hotele.py, tools/hotele_astra.py): Amber Bay, Augustowia z pawilonem, Karmel z pomnikiem morsa, Spacerowa 4, hotel w Wojciechu, Zacisze 7, Zeglarska 18. Gosciniec Rospuda lezy poza granica mapy.
- [ ] Hotele nad Neckiem (tools/wczasowa.py): Laguna, BPIS, hotel przystani, Nadrzeczna 147A i 147B, 147C (1135268666 + 1135268676); Forest House z barem nad woda (nie ma go w OSM); domki letniskowe jako typ (tools/domki.py); Krolowa Woda nad Sajnem; Stacja Wypoczynkowa, Kolejowa 1.
- [x] Nowe bloki (tools/ziolowa.py): Ziolowa 10, Ruciana 8, Mietowa 4 i 6 (Mietowa widziana tylko z daleka).
- [ ] Nowe bloki dalej: Arnikowa 10B-10D i Miodowa 17 (tools/bloki_arnikowa.py), Villa Park przy Wypoczynkowej (tools/wczasowa.py), nowy blok przy Ziolowej (nie ma go w OSM, wyglad ze strony dewelopera: biale sciany, szara blacha na gorze, szczyty, szklane balkony).
- [ ] Dawniej: pusty plac wzdluz 3 Maja zaraz za rynkiem (uwaga uzytkownika, stare zdjecia pokazuja zabudowe) - sprawdzic lotnicze 1944 i widoki z wiezy.
- [ ] Laznia miejska: dziwny budynek z boku poczatku Laziennej (pamiec miejscowa, niepewne) - sprawdzic i ewentualnie wstawic do Dawniej. Ulica Szkolna: przejsc cala, dzis i dawniej.

## Podrzucone 20 grudnia 2026 (odhaczać po kolei)

- [ ] Dziura wzdłuż 3 Maja od rynku w „Dawniej”: na zdjęciu z 1944 długie cienie dwóch piętrowych domów, mniej więcej na miejscu dzisiejszych nr 4 i 6. Postawić białe domy, sprawdzić pocztówkę z wieży.
- [ ] Każda „dziura” przy głównych ulicach w „Dawniej” jest podejrzana: przejść Rynek, 3 Maja, Mostową, Wojska Polskiego, Kościelną, Skorupki, Młyńską ze zdjęciem z 1944.
- [ ] Dawna łaźnia miejska, Łazienna 8 (powojenna, tylko „Dziś”); w „Dawniej” mykwa przy Łaziennej 6 (rozebrana 1968–69).
- [ ] Szkolna cała, dziś i dawniej. Perełka: Szkolna 5, dom z czerwonej cegły w żółte pasy (stoi na zdjęciu z 1944, więc i do „Dawniej”).
- [ ] Skośne płoty w „Dawniej”: poprawione w tools/ploty.py (płot idzie linią ulicy i załamuje się pod kątem prostym); obejrzeć.
- [ ] Powiatowy Urząd Pracy (Mickiewicza 2, relacja 3302017) wyrzucić z „Dawniej”, a w „Dziś” go zrobić.
- [ ] Ulica Gęsia w „Dawniej” jako prawdziwa ulica (dziś chodnik 300179570).
- [ ] Bloki-statki: Młyńska 26, 28, 30 i Gęsia 2: nadbudówki, bulaje, dziób nad szczytem (tools/flota.py).
- [ ] 3 Maja 39: jeden blok, który mapa tnie wzdłuż na dwa (tools/flota.py).
- [ ] Inne takie sklejki, duże niezrobione bryły przy zrobionych domach: 245471695 i 245474245 (za Mostową 12A i 12B), 245869498 (Wojska Polskiego 6), 245848015 (Wilcza 2), 1389162666 (3 Maja 54A), 245866532 (WP 30A), 439575966 (Partyzantów 40), 440236400 (Kopernika 4), 245272618 (Tytoniowa 6), 440039755 (Robotnicza 1), 440236424 (Jaćwieska 18), 1085184711 (Mostowa 10), 439564903 (WP 32), 1085184762 (Skorupki 9).
- [ ] Nowy blok przy Ziołowej według obrazka dewelopera; reszta hoteli i pensjonatów (lista wyżej).
- [ ] Drewniane synagogi: przy dawnej drodze do stodół między 3 Maja a Skorupki oraz na Mostowej.
- [ ] Turystyczna 12A (1191552931), blok z 2017–23, siedzi w „Dawniej” przez pomyłkę.

## Zdjęcia Poddębskiego 1935–36 (NAC 3/131/0/-/3, domena publiczna) — 20 grudnia 2026
- Pięć ujęć „gdzie coś się dzieje” (lokalnie w references/nac/, nie w repo): miasto nad wodą z parowcem, tratwy, brukowany brzeg, „Emilia Plater” przy Drodze Wodnej, przystań Jacht-Klubu. Kamery ustala Astra (scratch/zagadka12), potem nowe pocztówki w „Dawniej”.
- Użytkownik: przy zarządzie Drogi Wodnej (zdjęcie D) widać inne ciekawe budynki — duży dom pod stromym dachem z wysokim szczytem, dom z muru pruskiego, domy z kominami, wieżyczka. Odczytać je i postawić w „Dawniej” (czy stoją dziś?).
- Zdjęcie A: długi piętrowy dom drewniany na nabrzeżu z parowcem, drewniana zabudowa nad wodą — też do „Dawniej”.
- Tartaczna w sosnach, zdjęcie Judela Rotsztejna (zbiory Muzeum Ziemi Augustowskiej; użytkownik: prawa są) — references/rotsztejn/tartaczna.jpg, kamerę i domy odczytuje Astra (scratch/zagadka13). Uwaga: przy tej pocztówce sosny wzdłuż drogi MAJĄ zostać — klin bez drzew przed obiektywem (dawny.py, sight) wyłączyć dla niej albo ograniczyć do samej jezdni. Domy pod stromymi czterospadowymi dachami z gontu, sztachety po obu stronach.
- Tartak na Lipowcu: 6 zdjęć z Muzeum Ziemi Augustowskiej (references/rotsztejn/tartak1-6.jpg; użytkownik: prawa są). Wieża ciśnień biała ze stożkowym dachem, wysoki komin kotłowni, drewniana wieża (kratownica/oszalowana), długie hale z łukowymi dachami i świetlikami, szopy, stosy desek, kolejka wąskotorowa, las sosnowy. Historia: Niemcy 1916 (kotłownia z kominem, hala traków, 2 baraki na 9 i 5 mieszkań), elektrownia na trociny dla miasta, miasto kupiło 21.12.1918. Odtwarza Astra (scratch/zagadka14, z lotniczych 150/151 z 1944).
- Lipowiec, 2 dalsze zdjęcia z muzeum (references/rotsztejn/lip7.jpg, lip8.jpg): lip7 = terpentyniarnia przy tartaku zimą — murowany korpus z dwoma kominami i schodkową attyką, przed nim drewniana, pionowo szalowana dobudowa z dwoma szczytami z ozdobnymi wiązarami, schody zewnętrzne, stalowe schody pożarowe z boku, rura na słupie, beczki. lip8 = drewniany dom z ośmioboczną wieżyczką pod hełmem z łusek i krzyżem, szczyt z gwiazdą/krokwiami na kalenicy, balkon z krzyżową balustradą, ganek na słupach, sztachety, sosny = willa z wieżyczką, Turystyczna 33 (tools/willa.py) — drugie ujęcie: porównać i poprawić dawną postać (gwiazda z krokwi na szczycie, krzyżowa balustrada balkonu, ganek na słupach, hełm z łusek). Uwaga: obecny `sawmill()` w dawny.py to powojenna tynkowana hala z łukiem i komin 50 m — przedwojenny tartak wyglądał inaczej (drewniane hale), poprawić wg zagadka14.
- Willa Warmuza na Lipowcu (references/rotsztejn/warmuz.jpg, muzeum): drewniany dom, poziome szalowanie, dach kryty gontem/papą z wysokim szczytem, piętrowa przeszklona weranda (rzędy wąskich okien) pod własnym szczytem na lewym końcu, okna w białych opaskach z podziałem na 6–8 kwater, sztachety, sosny, słup z latarnią. Miejsce nieznane — zapytać użytkownika. W sieci nic nie znaleziono.
- Strona FB z przedwojennymi pocztówkami (prywatna kolekcja): ~110 zdjęć z opisami, spis w scratch/pocztowki/opisy.txt (nie w repo). TYLKO DO WGLĄDU — na stronę dopiero, gdy użytkownik zdobędzie zgodę. Najcenniejsze do modelu „Dawniej”: Rynek z wieży ratusza (przed 1913), z wieży bazyliki na Rynek (cerkiew, garbarnia, ratusz, synagoga), kościół ewangelicki na rogu Kilińskiego/Sienkiewicza (front i bok, 1916), kasyno oficerskie 104 pułku przy Komunalnej z pomnikiem Bagrationa, cerkiew garnizonowa, koszary i koszarowiec, drewniana cerkiew Kazańskiej Ikony nad Nettą, młyn przy 29 Listopada, kamienica przy kinie na 3 Maja, kamienice 3 Maja i Gęsiej (1941), Rynek ok. 1905, panorama Gęsia/3 Maja/Młyńska, przystań na Netcie, jaz i Baraki 1915/1941.
- Willa z wieżyczką na Lipowcu = Turystyczna 33 — potwierdzone przez użytkownika.
- Rynek z wieży ratusza (przed 1913, prywatna kolekcja — tylko do wglądu): Astra (scratch/zagadka16) stawia aparat 16 m nad ziemią, 12 m od frontu naszego ratusza — potwierdza miejsce ratusza. Pierzeja NW (od Kopernika do Wierzbnej): Rynek 24 piętrowy narożnik ze ściętym rogiem pod spiczastym daszkiem, balkon, szczyty z trzema oknami na obie ulice; 25 parterowy; 26 piętrowy w ceglane pasy z dwoma frontonikami; 27 białe domy z dwoma trójkątnymi szczytami; 28 parterowy z poddaszem, naczółkowy dach, lukarna (przetrwał). Plac pusty, bez drzew, słupki. Porównać z naszym „Dawniej” i poprawić pierzeję.
- „Augustów, widok ogólny” od mostu na Mostowej (references/pocztowki/od_mostu.jpg) — prywatna kolekcja, tylko do wglądu; nabrzeże Netty z drewnianymi domami, łodziami, pomostem i brukowanym wałem; Astra: scratch/zagadka19.
- 9 pocztówek z prywatnej kolekcji (references/pocztowki/p1-p9, Astra: scratch/zagadka17/answer.md, tylko do wglądu): pewne P6 (Długa 1916 z Rynku w stronę bazyliki: niski narożny dom, drewniane szczyty, otwarty plac kościelny), P9 (defilada na Rynku: ozdobna siedmioosiowa fasada prawdopodobnie Rynek 3, piętrowe balkony obok), P2 (Rynek lata 40., powojenne ruiny — nie do Dawniej). P7 (Hindenburg na Rynku: niski drewniany dom szczytem między tynkowanymi) — strona Rynku niepewna. P1, P3, P4, P5, P8 nieumiejscowione.
  - zagadka19 gotowa: aparat z mostu na Mostowej (22.985524, 53.847750, 5.2 m nad wodą, kierunek 208°, pole 30.9°). Do zrobienia: render w Dawniej i porównanie; usunąć z Dawniej blok 245476223 (12.6 m, zasłania wieże), łąka podmokła, zatoczka, kamienny wał, niskie domy A1–A16, drewniane nabrzeże, pomost, łodzie.
- Partyzantów/Kasztanowa (pytanie użytkownika 21.12): na zdjęciu z 1944 Partyzantów zabudowana gęsto po obu stronach, w Dawniej połowa. Przyczyny: nałożenie zdjęcia przesunięte o 6-10 m (fałszywe „brak dachu”), a domy powojenne na miejscu przedwojennych znikają bez śladu (dziura). Astra: scratch/zagadka21 (dziury jako białe domy). Potem ta sama kontrola dla innych ulic.
- Użytkownik 21.12: Zarzecze 2a to dawny żydowski dom przedpogrzebowy (bet tahara); cmentarz żydowski obejmował teren, gdzie dziś niższy las (obok dzisiejszego pomnika 1314692349). W Dawniej: cmentarz żydowski w granicach z 1944, dom z nazwą. Cmentarz katolicki (1 Maja) przed wojną mniejszy — tylko zachodnia część do płotu (zdjęcie 640), dalej las — zrobione w tools/cmentarz.py.
- 21.12 zagadka21 wpięta: heritage/dates-partyzantow.json (8 tak / 6 nie), z_lotu P01–P04; Konopnickiej 5 (R38 tylko południowe skrzydło), powiększenia Partyzantów 9 (R05), Kasztanowa 27 (R28), Partyzantów 34a (R16) i 10 śladów niepewnych jeszcze do zrobienia.

## 2026-12-21 · photo audit (scratch/zagadka22/answer.json) and Lipowiec
- Done: Mostowa dormer house drawn once (od_mostu R4 dropped, mlyn.corner 715 kept); 3 Maja yard house 23 moved 12 m east; Netta shed 171 moved 4 m west; rafts of 15–18 half-sunk logs; sorting canopies open on posts; turpentine works (ghost 812) placed at the weak 1944 lead (3435, 1206) m, site uncertain.
- Glazed-gable hall seen on Street View 2012 (hall G, about 3668, 1383 m, 26 × 27 m) is post-war: absent on frames 150/151. Not in Dawniej.
- Next from the audit: three side windows in the gable of the house beside the old court on Długa (P4); yard ranges behind Rynek 34–40 (density only); ~110 "refine_or_retain" facade details (cornices, balconies, shutters, awnings), ~74 "test_variant" items; market booth; Evangelical church portico (four columns, pediment, octagonal lantern).
- Listed monuments that may be dated wrongly by the aerial or "looks" readings: check by hand that the heritage-list point really falls on the right building: Dom Turka (3 Maja 14?), houses at 3 Maja 26, 28, 32, Poczta (Rynek 1), Rynek 5 and 6, Dom parafialny (3 Maja 7?), Wojska Polskiego 12.
- Graves: Astra improves the grave_field recipe in worktree scratchpad/groby (branch silnik-groby); then add grave fields for the old Catholic cemetery (style old) and the Jewish cemetery (style jewish) in the old view.

## Schematy → Street View (agent w tle, gałąź schematy)
- [x] Paczka 1 (tools/klubowa.py, tools/wojska_bloki.py): zabytki tartaku — długi dom drewniany Tartaczna 19 od Klubowej (440039855), dom z ok. 1917 przy Robotniczej (440039735), zielony dom ze schodami na strych przy Jeziornej (440039651); dom z dwiema wieżyczkami Jeziorna 31 (440039752); blok Wojska Polskiego 43 (245272672). Wojska Polskiego 18 (245868092) zamazany w Street View 2017 — czeka na zdjęcie.
- [x] Paczka 2 (tools/wojska_domy.py, tools/cegla.py, tools/wojska_bloki.py): zabytek Wojska Polskiego 18 (245868092) ze zdjęcia właściciela z czerwca 2023 — odsłonięta cegła w jasne pasy, nowy wspólny pomocnik `banded_brick` w tools/cegla.py; bloki Wojska Polskiego 41 (245272746), 45 (245272697, L), 49a (245272664), 49b (245272577) ze Street View z września 2024. Do zrobienia: przerobić ręczne pasy (3 Maja 20, Szkolna, Baraki 22) na `banded_brick`; przeliczyć dawny.py, żeby WP 18 pojawił się w „Dawniej” (bez stalowego balkonu).

## 2026-12-21 · Dawniej: chałupki ze zdjęć lotniczych w całym mieście
- [ ] Baraki (zagadka24, Astra): dachy z 1944 → białe biedne chałupki.
- [ ] Potem tak samo reszta miasta, sektor po sektorze (Zarzecze, Lipowiec, Rajgrodzka, Nowomiejska, Partyzantów, Turystyczna, Klonownica, Szkolna/Łazienna, Kolejowa): każdy dach z 1944 bez budynku w „Dawniej” dostaje białą chałupkę, nieco bogatszą niż na Barakach (ganek, okiennice, komin, czasem szczyt deskowany).
- [x] Paczka 3 (tools/cegla.py, tools/wojska_domy.py, tools/karty.py, tools/schematy3.py): cegła w pasy bardziej augustowska — cętkowana czerwono-brązowa ściana, nieregularne, urwane pasy ochry, pojedyncze jasne cegły; na nią przepięte 3 Maja 20, szkoła przy Szkolnej, dom 22 na Barakach (Prądzyńskiego 22) i dom w pasy przy Chreptowicza; Wojska Polskiego 18 poprawiony (cienki balkon z ażurową balustradą, zamurowany otwór, szczyty i tynkowany tył z karty); boki z kart adresowych GEZ: Wojska Polskiego 15 i 24, Rynek 13 i 16, wschodni szczyt 3 Maja 20; nowe: pawilon z lukarnami Wojska Polskiego 42b i 42c, duży dom Rajgrodzka 82.
- [x] Paczka 4 (tools/schematy3.py): narożny dom z wieżyczką Wojska Polskiego 40D (klinkier i krem, zaokrąglony narożnik, balkon z cienką balustradą). Dalej: 40B, 40C, 38C, 38D, 32B, 42a i nienumerowane budynki przy Żytniej/Łanowej (dużo „ogólnych” tuż za Wojska Polskiego).
- [x] Paczka 5 (tools/cegla.py, tools/wojska_domy.py): pasy cegły równe i ciągłe, cegła jednego koloru (cętki to było wieczorne słońce na zdjęciu). Wojska Polskiego 18 od nowa: parter z żółtej cegły z czerwonymi węgarami przy oknach, nad łukami fryz z równych pasów czerwonych i żółtych, wystawka w szersze pasy z żółtymi ząbkami, szczyty gładkie czerwone z żółtymi narożnikami i ząbkami wzdłuż krawędzi (karta), zamurowane drzwi z lewej z czerwonej cegły pod łukiem (w „Dawniej” jako drzwi — wojska_domy.BEFORE, do podpięcia w dawny.py), tył tynkowany bez wzoru cegły. Równe pasy też na 3 Maja 20, szkole przy Szkolnej, Prądzyńskiego 22 i domu przy Stawy/Saperów.
- [x] Paczka 6 (tools/karty.py, tools/market.py, Rynek 7 w townhouses.py): boki i tyły z kart adresowych — Rynek 2, 3, 4, 7 (skrzydło), 8, 15, 21, Kolejowa 11, Jeziorna 29, Robotnicza 5, Wyszyńskiego 4, szczyt Domu Turka; Rynek 20 w dwukolorowej cegle (parter w równe pasy, schodkowy żółty trójkąt w szczycie zach., tynkowany tył z tarasem). Zostało: okna w szczytach Rynku 7, Rynek 9/10 (który budynek to który), II LO, Dąbek 6, dworzec, Hetman, wieża ciśnień, Zarzecze 30, dawna drewniana plebania przy Kościelnej (440236687?, dziś „ogólna”).
- [x] Paczka 7 (tools/plebania_drewniana.py): dawny drewniany budynek plebanii przy ks. Skorupki (karta GEZ 2025, dz. 3544/24) — różowy, deski pionowo do parapetów i poziomo wyżej, 7 osi, przeszklony ganek pod własnym szczytem, brązowe okiennice, malinowa blacha, dwa różowe kominy; przypisany do budynku OSM 440236687 (prawdopodobne, nie pewne). Wcześniej „ogólny przepis”.
- [x] Paczka 8 (tools/cegla.py, tools/wojska_domy.py, tools/schematy5.py, tools/rynek_9_10.py, tools/lanowa.py): Wojska Polskiego 18 — fryz nad łukami to szlaczek (kropkowane warstwy cegły na przemian żółtej i czerwonej, wysunięta żółta warstwa, czerwona cegła), nie pasy; niski dom w podwórzu za 40A (widoczny w przesmyku przy 38B); Rynek 9 i 10 wg Street View i kart — dom kultury jasnoszary ciągnie się na połowę budynku z OSM 10a, Rynek 10 piaskowy z bramą wspólną z 11; cała Łanowa (1–7), w tym 7 obłożona kamieniem polnym (perełka); Żytnia 4 (biały, szczytem do ulicy); biurowiec Wojska Polskiego 54 (szary klin na jaśniejszej elewacji, ochrowe pasy, cokół z kamienia); okna w szczytach Rynku 7 wg karty; WP 18 w „Dawniej” bez późniejszego stalowego balkonu, a szczyt płd. bez skośnej szczeliny (ściany stoją na prostokącie planu); Prądzyńskiego 22 bez fałszywych jasnych pasków — czerwona płytka ceglana, biały siding w szczycie (Street View IX 2024).
- [x] Paczka 9 (tools/baraki.py, tools/wojska_reszta.py): Prądzyńskiego 22 — brązowe ramy okien, prawa cofnięta część to ceglany parter z zadaszonym tarasem na słupach (jednospadowy daszek na zastrzałach); Wojska Polskiego za rondem: 56 (zielona dachówka, naczółki, balkon francuski w szczycie; obrys z mapy trochę za szeroki — zostawiony), 58 (duża lukarna), 60 (willa z łukowymi lukarnami i portykiem; obrys z mapy ok. 3 m za domem — zostawiony), 62 (oliwkowy, taras z ozdobną balustradą), 65b, 65C (ceglane pilastry), 67 (balustrady w romby), 69 (biurowiec z przeszklonym narożnikiem), 71 (stary domek szczytem), pawilon sklepowy za 67 (bez szyldu) i wąski zielony dom przy 37.
- [x] Paczka 10 (tools/wojska_reszta.py, tools/schematy6.py): Wojska Polskiego 53a, 55, 55B, 55C, 57 (tabliczka „59”) z garażami, 62a z budynkiem gospodarczym, 74 (restauracja z rzędem lukarn i tarasem na klinkierowych słupach); Rajgrodzka 85B — wysoki dom w sidingu z dwoma balkonami na białych tralkach. Mostowa 12d–12i, Mostowa 26 i 3 Maja 44 niewidoczne z ulicy — zostają.
- [x] Paczka 11 (tools/schematy7.py): Rajgrodzka 59 to nie plac budowy, tylko mały stary dom pod rdzawą blachą; Nowomiejska 68 (lustrzana połowa bliźniaka z 70, bok z szarego tynku); 3 Maja 54 widziany od Ogrodowej (szałwiowy, balkon pod zielonym szklanym daszkiem); Kościuszki 18a (domek z zielonym szczytem i gankiem z desek); Tytoniowa 3 (zakłady: wysoka, niska i znów wysoka część), 4 (przeszklony salon), 8F (ganek na czerwonych słupach), 9 (biurowiec w koralowe pasy), 12 (przedszkole z kolorowymi ramami i dwiema wieżyczkami); Wojska Polskiego 54a, 54b, 54C (domki w sidingu). Niewidoczne: Rajgrodzka 83 (za 85B), 55B (za 55/55a), 107a (za świerkami), 190C (brak Street View), dalekie 129B–135C; 3 Maja 28A, Mostowa 19A, WP 9A, 30b, 32B, 42a — w podwórzach za domami frontowymi; Nowomiejska 53 — na zdjęciu ogród, w pomiarze pusto.
- [x] Paczka 12 (tools/schematy7.py): ulica Marii Dąbrowskiej 1 (łososiowy z balkonem), 3 (miętowy z dwoma wysuniętymi balkonami o brązowych barierkach), 5 (niewykończony, z gołych bloczków silikatowych, płaski dach), 7 (kremowy z balkonem na stalowej barierce) i budynek gospodarczy za nimi (biała i szara część); Zakątek 1 (kremowy siding na murowanym parterze), 3 (czerwona cegła, lukarna ścienna z balkonem), 5 i 7 (brzoskwiniowy z wykuszem i balkonem) — wszystko ze Street View, boki i tyły dopowiedziane.
- [x] Paczka 13 (tools/schematy7.py): Sadowa 2 (szczytem do ulicy, z długim balkonem i gankiem), Sadowa 3, Cicha 6 (taras i balkon pod szklanym daszkiem), Cicha 2 (zielony drewniany domek pod malinową blachą); Marii Dąbrowskiej 4, 11, 13, 15; Ukośna 2B i biały dom bez numeru obok (para pod brązową dachówką z gankami w szczytach); Kręta 1 (zielony drewniany, szczytem do ulicy), 2, 3 i 5 (stary bliźniak pod srebrną i szarą blachą), 7 (deski w kolorze miodu), 11 (balkony na drewnianych słupach), 13 (biały domek z kapliczką przy płocie). Niewidoczne: Sadowa 1 (orzech), Ukośna 4 i 2 (zamazane na zdjęciach), Masztowa 5 (wiśnia).
- [x] Paczka 14 (tools/schematy7.py): Sadowa 4 (beżowa połowa bliźniaka z ażurowym balkonem) i 5 (szara kostka z ceglanymi narożnikami), Marii Dąbrowskiej 2 (żółta cegła klinkierowa), 2A (balkon w szczycie nad garażem), 9 (lukarna ścienna, deskowy balkon w szczycie) i 17 (trzy balkony pod niskim szczytem); perełka Kręta 15 — dwa szczyty z lakierowanych desek z rzeźbionymi krokwiami pod zieloną blachą; poprawki: Kręta 13 ma dach dwuspadowy ze szczytem od wschodu, Dąbrowskiej 11 balkon na stalowych prętach i ceglany cokół ze schodami.
- [x] Paczka 15 (tools/schematy7.py): Masztowa 5 (biały w deskach z przeszkloną werandą — jednak widoczny z ulicy wyżej); Cienista 6 (stary domek z szarymi deskami w szczycie), 10, 12 (za tujami), 15 (brązowe lakierowane deski), 17 (niski dom z pomarańczowej cegły i szara kostka), 19 (beżowe deski z werandą pod malinową blachą); Łąkowa 1, 3 (dwa balkony na całą szerokość pod szerokim okapem z desek), 4, 5 (czerwone obramienia okien), 6 (poziome pasy ochry i szarości — tynk, nie cegła), niewykończony dom z bloczków obok 4; poprawki: Dąbrowskiej 2 i 2A bez zbędnych prostokątów w szczytach, Kręta 15 z deskami w obu szczytach.
- [x] Paczka 16 (tools/schematy7.py): Łąkowa 7 (czerwone narożniki) i 11 (drewniany balkon na słupach); Bociania 2 (siding, lukarna ścienna, taras na przybudówce), 4 (beżowy pod czerwoną dachówką; warsztat w podwórzu bez szyldów), 5 (stary dom z wysokim szczytem z ciemnych desek, w sadzie), 6, 8 (balkon na parterowej przybudówce), 10 i 12 (szary bliźniak z długim balkonem na belkach — jedna połowa z kutą barierką, druga ze szkłem); Żywiczna 3, 4, 5, 6, 7 (drewniany balkon pod okapem), 8 (drewniana przeszklona weranda nad tarasem z tralkami), 9 (kremowe deski), 10 (ciemny drewniany szczyt z balkonami); Malinowa 48. Niewidoczne lub zamazane: Łąkowa 9, Malinowa 46 (niepewna identyfikacja — zostawiona).
- [x] Paczka 17 (tools/schematy8.py): szeregowiec po parzystej stronie Malinowej, 6–22 — każdy segment z cofniętym ryzalitem wejścia pod łukiem, szczytem nad głównym traktem i garażem pod daszkiem; 12 z szarych bloczków łupanych, 22 z klinkieru.
- [x] Paczka 18 (tools/schematy8.py): dalsza część szeregu na Malinowej, 24–40 i dom z tabliczką 42 (24 w białym sidingu, tarasy nad garażami); Malinowa 46 (na mapie 42, miętowy, wolnostojący).
- [x] Paczka 19 (tools/schematy8.py): bliźniacze kostki po nieparzystej stronie Malinowej 3–13 (wnęki, balkony z prętów i desek), perełka 15/17 ze stromymi szczytami w kształcie litery A, 19/21 szczytami do ulicy z trójkątnymi oknami, 23/25.
- [x] Paczka 20 (tools/schematy8.py): północny koniec Malinowej — 32A (dwa dachy jednospadowe, ganek na ceglanych słupach), 34 (na mapie 50) i dom „46” z dwoma balkonami w szczycie; Agrestowa 1–12 według Street View z lipca 2012 (4 — różowy z deskową więźbą w szczycie, prawie perełka; 6 w sidingu; 8 z drewutnią; 12 — kostka).
- [x] Paczka 21 (tools/schematy8.py): Borki 15, 17 (ceglany pod rdzawą blachą), 22, 24; Kręta 17 (nietynkowane pustaki szczytem do ulicy) i 19 (czerwony z desek pod eternitem).
- [x] Paczka 22 (tools/schematy9.py): Masztowa 1 (stary dom z desek pod czerwoną blachą), 3 i oficyna 3b; Kręta 9A (balkon z prętów, loggia w połaci) i kremowo-oliwkowy dom bez numeru z długim drewnianym balkonem; Borki 15 — sprawdzona boczna ściana z dwojgiem drzwi. Malinowa 4B schowana za płotem i drzewami, nie do odczytania.
- [x] Paczka 23 (tools/schematy9.py): Tytoniowa 8A (pasiasty blok), 10 (sklep z czerwonym pasem, bez napisów), 14a, blok bez numeru obok i długi blok 16. Tytoniowa 6, 8, 8b–8G, 13, 14, 14b zasłonięte płotami albo za daleko.
- [x] Paczka 24 (tools/schematy9.py): Łąkowa 12–27 według Street View z czerwca 2019 (18 — z drewnianą więźbą w szczycie, prawie perełka; 19 — niedokończony z silikatów ze studnią; 25 — balkon z desek na krzyż; 27 — narożny pod zieloną blachą). Łąkowa 10 za świerkami.
- [x] Paczka 25 (tools/schematy9.py): Cienista 2, 3, 4; Żeglarska 6, 16 (stary biały dom pod eternitem), 17; Wioślarska 15; Żywiczna 1 (brązowy drewniany dom z zielonymi narożnikami); nowy dom przy Nowomiejskiej 135. Cienista 1, 8, 9, 11, 13 i Żeglarska 7, 8 rozmazane albo daleko w ogrodach.
- [x] Paczka 26 (tools/schematy10.py): ulica Jasna, 20 domów z Street View 2024 i 2012: Jasna 4 (czerwone deski z lukarną), Jasna 21, turkusowy dom z pionowych desek szczytem do ulicy, dom z lukarną (1106005609), kremowy dom w terakotowe pasy z długim balkonem, kostka z balkonem na dwóch słupach i reszta pierzei. Ukryte za domami albo rozmazane: 440236440, 440237611, 440236437, 440237020, 440237644, 440236209, 440236934; 440237403 na skarpie, wysokość niepewna.
- [x] Paczka 27 (tools/schematy10.py): ulica Staszica, 11 domów: Staszica 3 i 7, 40, 42, 44 (szczyt w stylu górskim z deskami), 46, stacja transformatorowa, Żeglarska 27 (stary drewniany dom ze studnią pod daszkiem). Nowomiejska 114 to wiata bez wysokości, 108a i 109 schowane za sąsiadami; 440236904 bez wysokości, 440236389 to garaże.
- [x] Paczka 28 (tools/schematy10.py): hala przy Tytoniowej (bez napisów), nowy bliźniak na Borkach (obie połówki), stodoła na Borkach w czerwono-białe pasy cegły, różowy dom szczytem do ulicy i drewniany domek Borki 3a; ulica Spacerowa 1, 2, 3, 5, 6, 7 (wrzesień 2017); warsztat przy Wioślarskiej. Borki 11 i 13 nadal rozmazane.
- [x] Paczka 29 (tools/schematy11.py): Wojska Polskiego 8 (narożnik z granitowym parterem i dwoma łukowymi szczytami), Wojska Polskiego 22 (szczyt do ulicy przy 24), Wojska Polskiego 37a (beżowy dom z drewnianym biurem i pergolą na tarasie), Kwaśna 9 (czerwony taras na słupach z pergolą) i ruina Kwaśnej 22, pawilon targowy przy Targowej, Kilińskiego 8 (szary blok z garażami), Kilińskiego 29A przy Mostowej (nowy blok z czerwonej i grafitowej cegły z białym domem z bramą), jasnozielony warsztat przy Kilińskiego 21, Kopernika 1 (kamienica z gołej czerwonej cegły z balkonem). Wojska Polskiego 864295025 w rusztowaniach (tylko 2017), Wojska Polskiego 42a schowane za pawilonem; puste: zabudowa przy Polnej (439610475) i ogród przy Wojska Polskiego 42 (245844333) oznaczone jako nieistniejące.
- [x] Paczka 30 (tools/schematy11.py): ulica Zacisze 1, 2, 3, 4 (czerwone deski z lukarną ścienną), 6 (ciemnoczerwona cegła), 6a (białe z ceglanymi obramieniami), 8 i 8a (stary czerwony drewniany dom z przeszkloną werandą), 10 (tylko szczyt nad tujami) i stary ciemny drewniany dom szczytem do ulicy; Szpitalna 2, 4, 6, 6a i 8 (szary dom z deskami w szczycie i wnęką ganku); Borki 2; Wojska Polskiego 55a (stary drewniany dom za świerkami, maj 2026); Wiejska 72 i kremowy dom obok; szary dom dobudowywany po kawałku przy Dąbrowskiego; stary długi drewniany dom z kremowym gankiem przy Skorupki (tylko 2017); Rajgrodzka 87 (bladoniebieskie deski, otwarty ganek) i żółty dom obok. Łabędzia za żywopłotem, Nowomiejska (zaułek bez Street View), Żytnia 6–12 (tylko 2013, puste działki), 3 Maja 440237242 i 440237168 do sprawdzenia (zachodzą na 51 i 53).
- [x] Paczka 31 (tools/schematy12.py), śródmieście: ul. Ściegiennego 3 (nowy szary dom z przeszkloną klatką), Polna (warsztat z żółtej cegły z dwoma szczytami), Nowomiejska (pawilon z trzema czerwonymi szczytami wśród tuj), Sienkiewicza (biały budynek w ogrodzie i ochrowo-różowy budynek bez okien przy chodniku), port przy Kilińskiego (drewniana hala z kioskiem i biały namiot), Kopernika 12 (biała kostka), 32 (szare deski i osobno stara chata z bali z okiennicami — wcześniej szary dom stał na obrysie chaty), 56 (tunele foliowe zamiast domu z mapy) i warsztat w głębi; Kościuszki 29 (tył z garażem); Kwaśna: 4 (czerwony domek z białą lukarną), 9 (warsztat), 30 (bladozielony dom, różowa oficyna i szary domek), pawilon sklepowy, drewutnia, szary budynek i bladoniebieski warsztat. Przy 3 Maja 41, 51 i 53 oraz Nowomiejskiej 58 i 64 mapa miała resztki starych obrysów wystające przed fronty — oznaczone jako nieistniejące; puste jest też podwórze przy Rajgrodzkiej (439609553). Niewidoczne: Kościuszki 440236474 (gęsta zieleń), 439609780 i Kopernika 250101912, 250101903 (świerki i krzewy), Jonkajtysa 439567159, Nadrzeczna 439610015, Partyzantów 439594733, Sadowa 1, Nadrzeczna 54, Cicha 440236332; Miła i Żytnia bez zdjęć z ulicy; Kwaśna 27 i Młodości 14 zamazane.
- [x] Paczka 32 (tools/schematy12.py), dalej od Rynku: ul. Brzostowskiego 2 (straż pożarna z wieżą i ośmioma bramami, maj 2026), 6 (komenda policji), 10 (biały biurowiec); Sucharskiego 1 (sklep z cegły malowanej na szaro), Chreptowicza 15, Wojska Polskiego 28 i 52 (duże sklepy i pawilon stacji, bez znaków i barw firm); Jarzębinowa 22 (blok z balkonami na słupach); Partyzantów 9A; Mickiewicza 2c (domek z szałwiowych desek) i mały biały biurowiec; Kasztanowa (łososiowa połowa bliźniaka w pnączach); Garncarska 7 (klinkierowy ganek); Orzeszkowej (stara stodoła, tylko zdjęcie z 2012); Szpitalna (szary nieotynkowany dom); Śródmieście (garaże); Nadrzeczna 68 (opuszczony dom w dzikim winie) i ochrowy dom z dwóch brył przy Nadbrzeżnej.
- [x] Paczka 33 (tools/schematy13.py), podwórza śródmieścia ze Street View z sierpnia i września 2024: za ul. Młyńską 28–32 wozownia z żółtej cegły z dwiema lukarnami, niski dom pod starą dachówką z długą lukarną, szara oficyna i wysoka oficyna w bluszczu; budynek gospodarczy z zieloną klapą za Młyńską 23; Mostowa 12h (biało-śliwkowy z gontowym mansardem) i 12i (trzy szczyciki i balkony z desek); za Kilińskiego 21 i 23 stodoła pod łataną rdzawą blachą, niski szary dom i oliwkowy garaż; Kopernika 6 (wielki brązowy szczyt z ceglaną wnęką); Kościuszki 5 i 9 (dwa domy w podwórzu); Skorupki 25 (garaż z bielonych pustaków); Nadrzeczna 16 (obie połówki; wschodnia jest większa niż obrys na mapie); Nowomiejska 52 i 52a (dwa domy w głębi); Rajgrodzka 15 (niski dom w podwórzu); pawilon przy Mickiewicza 3; kiosk i brzoskwiniowy dom przy Kwaśnej; Rybacka 11; ciemna szopa przy Mostowej 40; warsztaty za Portową 50. Poprawki: Kwaśna 4 (białe okno lukarny, miodowe deski i zielone słupki między oknami), 3 Maja 53 (bladozielony tynk), Portowa 14 (ganek na ceglanych słupach pod końcem dachu; pasek 439600708 z mapy to właśnie ten ganek, oznaczony jako nieistniejący osobno). Za mało widać, żeby modelować (zasłonięte albo skrawek dachu): Kilińskiego 439610116 i 439610141, Mostowa 439609784, Sienkiewicza 440237212 i 439609726, Kościuszki 440237273, Skorupki 440236581, 440237649 i 1106006089, Kopernika 439609825 i 439610298, Rybacka 1067357567, Zygmuntowska 439609823 (biała bryła za jabłonią), Kwaśna 439609874 i 439610209, 3 Maja 44. Przy Kwaśnej 24 stoi garaż pod czerwoną blachą z panelami, którego nie ma na mapie.
- [x] Paczka 34 (tools/schematy13.py), dalej od Rynku: Łabędzia 1, 4, 5, 7 i 6 (piętrowy drewniany dom nad jeziorem, wrzesień 2024); Żytnia tylko z maja 2013: dom w kremowym sidingu, dwa warsztaty ze ślepymi ścianami, Żytnia 10 i długi budynek pod jasną blachą (trzy obrysy) za betonowym płotem; Łanowa 6 (budynek z zewnętrznymi schodami w podwórzu); Brzostowskiego 5 (brązowe deski i głęboki szczyt, 2013 i 2026); Mazurska 4 (pawilon handlowy bez znaków i barw firm); bloki Chreptowicza 23 i 25; Chwalczewskiego 5. Niewidoczne: Brzostowskiego 1 (drzewa, widać komin i róg czerwonego dachu), Wojska Polskiego 32B (tylko dachy za płotem, 2013), Łabędzia 2 (żywopłot). Łabędzia 11: na zdjęciu z sierpnia 2019 stoi biały ceglany dom, a pomiar GUGiK z 2025 pokazuje na części obrysu nowy budynek wysoki na 10 m — do sprawdzenia, gdy będą nowe zdjęcia.
- [x] Paczka 35 (tools/schematy14.py), nad rzeką i przy lesie, ze Street View z sierpnia i września 2024: Nadbrzeżna 13 i 15 (kremowy bliźniak z winnymi szczytami, przy 15 oranżeria), 17 (pomarańczowy z loggiami i jedenastoma schodami), 19 (trzy balkony pod jednym szczytem), 21 (loggia z szerokich desek, garaż z ciemnej cegły, płot ze sztachet) i 23 (pod jasnoniebieską blachą); róg ul. Nad Nettą: łatana stodoła z bloczków, cegły i starych desek w dzikim winie, szopa za szarym parkanem i ślepy warsztat; al. Ofiar Obławy Augustowskiej 8b (miodowe deski, wiśniowy parkan) i 10 (weranda z ciemnych desek); Śluzowa 11 (tylko lipiec 2012); zielony blaszany garaż na Zarzeczu; ulica Letniskowa: 1, 2 (boniowane narożniki, srebrna blacha), 4, 6 z przybudówką 6a, 10 i 12 (cztery drewniane domy, trzy na ten sam wzór), 8, 8a, 8b, 10a (bliźniaki z lat siedemdziesiątych), 13a (białe kwadratowe płytki), 13b i biurowiec 14; Szpitalna 10 (opuszczony dom z łupkowym dachem), zielony pawilon, budynek z kaplicą i ciemnozielony budynek techniczny szpitala. Niewidoczne: Letniskowa 5 (247407871, jarzębiny) i 11 (247407879, lipy, widać sam szczyt), domy w głębi za Nadbrzeżną (440236600, 440236946), na Zarzeczu szklarnie za świerkami (439609764) i pusty obrys (439609853, w pomiarze zero).
- [x] Paczka 36 (tools/schematy14.py), pojedyncze: Wojska Polskiego 40 (oliwkowy sklep o dwóch bryłach, bez znaków i barw firm); Jarzębinowa 2A (żółty blok ze szczytami, październik 2023, za rusztowaniem), nowy dom z surowego betonu obok (jeszcze w budowie w 2023) i ślepy garaż za 14; Dąbrowskiej przy Nowomiejskiej: oliwkowy dom z lukarną ścienną, altana za betonowym płotem i szopa z dziurawych pustaków; Nadrzeczna 73, niska przednia część. Garaż pod czerwoną blachą z panelami przy Kwaśnej 24, którego nie ma na mapie, stoi teraz w modelu domu Zygmuntowska 22 (tools/zygmuntowska.py), z obrysem z pomiaru GUGiK. Schowane: Osiedlowa 237779575 (szpaler tuj), Rajgrodzka 439609819 (widać jedną białą ścianę w głębi), Zygmuntowska 439610209 (za tym garażem). Nowomiejska 98c (247018351) i 98d (247018353) nie mają zdjęcia z bliska, widać tylko dachy za krzewami; Letniskowa 15 (247407882) za lipami.
- [x] Paczka 37 (tools/schematy15.py), osiedle z lat osiemdziesiątych za Storczykową, całe ze Street View z sierpnia 2024; połówki bliźniaków powtarzają kilka projektów, każdy dom obejrzany osobno (kolory, okna, balustrady, schody, garaże, płoty). „Koperta” z wysokim krzywym szczytem nad loggiami: Bluszczowa 2, 2A, 7, 9, 11, 13, 38, 40, 42, Pełnikowa 4, 6, 12, 14, Liliowa 17 i 19, Kalinowa 13 i 15; skrzydło pod długą połacią: Bluszczowa 8, 10, 12, 14, 19, 21, 23, 25, 34, 36, Pełnikowa 8 i 10; zwykłe kostki: Bluszczowa 3, 5, 27, 29, Liliowa 5, 7, 21, 23; pary z dwoma szczytami: Bluszczowa 16, 18, 20, 22; niskie pary z gankiem: Bluszczowa 26, 28, Liliowa 9, 11, 2, 4; szeroki szczyt od ulicy: Bluszczowa 15 i 17, Liliowa 13, 25, 27, Kalinowa 4, 6, 7, 9. Pojedyncze: Bluszczowa 1, 4 (przełamany szczyt), 6 (modernistyczny dom ze stalowymi żebrami) i 32 (ślepa ściana w brązowe pasy), Pełnikowa 2 i dom przy placu, Liliowa 1 i 3 (jasna cegła pod zieloną blachą), nowy biały dom przy Liliowej, Kalinowa 2 (willa z gankiem na ceglanych filarach), 3, 5 i 11 (drewniany dom w kolorze buraka). Pełnikowa 6 stoi nieotynkowana, z gołej cegły i pustaków. Niewidoczne: Kalinowa 1 (439564674, świerk, widać róg białej ściany), Kalinowa 10 (439564766, drzewa, widać kawałek ściany z desek); Kalinowa 23 (439564810) bez zdjęcia z bliska.
- [x] Paczka 38 (tools/schematy16.py), dokończone Bluszczowa i Liliowa oraz Wrzosowa, ze Street View z sierpnia i września 2024 (Wrzosowa 14 tylko z maja 2013); każdy dom obejrzany osobno. „Koperta” z wysokim krzywym szczytem: Bluszczowa 44, 45, 48, Liliowa 29 i 31 (galeria na łukach wzdłuż boku), Wrzosowa 81 i 83. Pojedyncze przy Bluszczowej: 29A (loggie wycięte w szczycie), 31 (weranda z czerwonych desek), 37 (willa z ceglastymi wnękami), 41 (ganek na pniach drzew), 46 (przeszklona weranda), 52, 56 (na mapie dwa obrysy, 440049735 i 440050052, jeden dom; na ścianie numer 56), 58, 60 (łukowe drzwi w szczycie), 62, 64 (dwie mijające się połacie). Wrzosowa, wschodni koniec: 2, 6, 7 (tuje strzyżone w korkociągi), 8, 9, 11, 13 (parter z kamieni polnych), 14, 15, 18, 20 z drugą połówką (taras na całe piętro pod czerwonym dachem), 24, 27, 29 (zielony, z wysuniętym szczytem), 26 i domy bez czytelnego numeru: bordowy drewniany domek, miodowy drewniany dom z przeszkloną werandą, stary ciemny drewniany dom za drzewami, piaskowy w pasy, różowy z żelaznymi rozetami, biały w sidingu, oliwkowobeżowy z figurą, cytrynowy. Pary kostek dalej na zachód: 30 (nieotynkowany), 32 i 34, 36, 38 (z gołych bloczków) i 40, 42 i 44 (loggie w białej ramie), 45, 47, 49 i 51, 53 (siding) i 55 (w pasy), 61 (w dzikim winie) i 63 (białe kule na bramie), 65 i 67, 69 i 71, 73 i 75, 77 i 79, 87 i 89, 91 i 93 (białe tralki); między nimi 33 (nowy, dwie połacie), 35, 37 i 39, 43, 95, 99 i 101, 103 (nowy, z gołej cegły bez pasów). Schowane za zielenią: Wrzosowa 440236941 (szpaler tuj), 440236519 (druga połówka domu 30, wierzba) i 198905434 (nr 85, zarośla). Na zachodnim ramieniu Wrzosowej, za skrzyżowaniem przy lesie, zostało sześć domów jeszcze nieobejrzanych.
- [x] Paczka 39 (tools/schematy17.py), zachodnie ramię Wrzosowej, Porzeczkowa i Słoneczna. Porzeczkowa ma w Street View tylko zdjęcia z lipca 2012, więc kolory i niedokończone ściany mogły się od tamtej pory zmienić (bryły zgadzają się z pomiarem GUGiK z 2025). Wrzosowa, sierpień 2024: niedokończony dom na rogu Śliwkowej, koniec szeregu (439609753, front z października 2023), beżowy dom pod półszczytem, dwa wąskie domy ze stromym szczytem (439609729 i zielony w waniliowe pasy 439609586), biały pod czerwoną blachą za żywopłotem, na rogu Rajgrodzkiej para z długimi balkonami (439610018 i 439610505). Porzeczkowa: 2 z gołym sąsiadem, żółty i jasnoszary bliźniak, zielony i kremowy (12), seledynowy z trzema loggiami i kapliczką, 18 i 20 (goła cegła, okna zabite płytami), 22, 24 i 26, po drugiej stronie 5, 7, 9, 11, 13, 15, para z desek 15a i 17a, 19 i 21; część numerów odczytana z sąsiadów. Słoneczna, sierpień 2024: 3 i 5 (stare parterowe domy z oszkloną werandą), 9, 9a (willa stoi o 5 m bliżej ulicy niż na mapie), 11 i 13, 15 i 17, 19 i 21, para pod wspólnym szczytem na rogu, 6 i 8, 10 i 12, 14 i 16, 18 i 20 (schodkowy dach), kremowy dom w ogrodzie i buraczkowy drewniany. Słoneczna 7 (439609622) leży w gruzach na zdjęciu z sierpnia 2024, oznaczona jako nieistniejąca. Dom obok Porzeczkowej 22 (439610245) jest na zdjęciach zamazany i został bez zmian.
- [x] Paczka 40 (tools/schematy17.py), Legionów nad Nettą (październik 2023 i wrzesień 2024): 1 (kremowe ramki na brązowym tynku), 2 (czarny ryglowy balkon), 3 (ceglane narożniki), 4 (łupkowe okładziny), 5 (miodowy klinkier, widać prawą połowę), 6 (za kasztanowcem), 7 (przeszklone piętro), 10 (taras w winorośli) i budynek z białej cegły pod skośnym dachem przy zakręcie. Wiśniowa przy Śliwkowej (sierpień 2024): szereg 58, 60, 62, 64, 66, 68 i trójka 80, 82, 84, jeden projekt z wykuszowym szczytem w różnych kolorach. Schowane: Legionów 8 (246273177, za bluszczem widać tylko szczyt starej szopy) i 440236331.
- [x] Paczka 41 (tools/schematy18.py), Wiśniowa. Zdjęcia z sierpnia 2024, tylko początek ulicy (numery 2–8) z lipca 2012, więc kolory tych czterech domów mogły się zmienić; bryły zgadzają się z pomiarem GUGiK. Strona parzysta: 2 (biały występ z tarasem na dachu), 4 (różowy, srebrne świerki), 6 (alpejska chata z balkonem w krzyże), 8 (stromy dach z łuszczącą się farbą), 18, 20 (w dzikim winie i milinie), 22, 24 (szczyty z gołych pustaków), para 24A i sąsiad, 26 (srebrny daszek i łukowy ganek), 28 (róg Jana Pawła II, bok z czerwca 2019), 32, 34, 36, 38 (dwie połowy przesunięte o pół piętra), 40, 42 (środek zasłania kuliste drzewo), para „kopert” 48 i 50. Szeregi: 70, 72, 74, 76, 78 (stan surowy) oraz 86, 88, 90 (wspólny balkon w białych kwiatach), 92, 94 (połowę zasłania świerk). Biały warsztat z pustaków (439609879) i dwa garaże w głębi ogrodów (439610296, 439610096; bramy zgadnięte). Zamazany na zdjęciach: 439609755.
- [x] Paczka 42 (tools/schematy18.py), Śliwkowa (sierpień 2024): cały szereg po stronie nieparzystej, 11, 13, 15, 17, 19, 21, 23 (rzeźbiona drewniana loggia), 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47; większość numerów widać na domach, pozostałe wynikają z kolejności.
- [x] Paczka 43 (tools/schematy18.py), Rajgrodzka: bliźniaki między Rajgrodzką a Wiśniową, obejrzane z obu ulic (sierpień 2024): 439610062 i 439610173, 439610451 i 439609915, 439610314 i 439610176 (kasztanowa w białe prążki), 439610192 (szałwiowa), 439610428 i 439610406, 439610351 i 439610080 (front zasłonięty wierzbą, zgadnięty z układu sąsiadów), 439610126 i 439610142 (balkony pod markizami), 439610171 i 439610364 (ostry szczyt nad tarasem od ogrodu); para przy al. Jana Pawła II 439610179 i 439610282 (czerwiec 2019), stary domek z cegły bez pasów 439609659 (czerwiec 2019), dom w trakcie ocieplania 439609678 z garażem 439609980 (docelowy kolor nieznany). Dwa budynki gospodarcze, których nie ma na mapie, stoją w modelach 439610451 (garaż pod dachówką) i 439610171 (szopa pod srebrną blachą). Schowane: 439610243 (druga połówka szałwiowego domu, świerki z obu stron), 439609601 (ceglany szczyt za drzewami), 440236233 (w głębi za świerkiem); zamazany: 439610398.
- [x] Paczka 44 (tools/schematy19.py), Śliwkowa po stronie domów wolno stojących. Do skrzyżowania z Czereśniową i do nr 18 zdjęcia z sierpnia 2024: 2 (na mapie dwa obrysy, 439610420 i 439609901, jeden dom), 4 (ganek w czerwonych deskach), 6 (oliwkowożółty, łatany dach), 8, 10, 18; drewniany dom pod zieloną dachówką na rogu Czereśniowej (439610042; bok z października 2023). Dalej na zachód Street View ma tylko lipiec 2012, więc kolory mogły się zmienić, a dwa domy były wtedy w budowie (1106005700 z gołych bloczków, 1106005681 w szarej podkładowej wyprawie; docelowy kolor nieznany): 439609782, 28 (ceglane obwódki okien), „koperta” 439610295, 440237112, 38, 52 (portyk na czterech kolumnach), 83. Bez zdjęcia, bo w 2012 stało tam jeszcze puste pole: 1314900514, 1106005686 (nr 36), 1106005685 (nr 40), 1106005684 (nr 46); przybudówka 440236458 też nowsza niż zdjęcie.
- [x] Paczka 45 (tools/schematy19.py), pary między Rajgrodzką a Wiśniową, z obu ulic: 439610228 i 439610325 (front z września 2017 prawie cały za jarzębiną i żywopłotem, okna z układu sąsiedniej pary; tył z lipca 2012), 439610152 i 439610289 (wrzesień 2017 i lipiec 2012), 439610320 i 439610244 (szara i z białych bloczków, z wąskimi szczytami przy wspólnej ścianie, lipiec 2012), 439610548 i 439610272 (lipiec 2012), 439610416 i 439610400 (loggie na cały front, sierpień 2024). Wiśniowa, sierpień 2024: 439610047 to dwupiętrowe skrzydło z białych bloczków za kasztanową połową 439610176, prawie całe w zieleni; szopa 111 (439609995), dwie szopy 113 (439609931; lewej nie ma na mapie), miętowy garaż 117 (439610450). Dwa niskie garaże za połówkami (439609989, 439610133) mają wysokość z pomiaru, a ściany i bramy zgadnięte, bo zasłania je płot. Niewidoczne: 439609972 (za zielenią na rogu Wrzosowej). Odcinek Wiśniowej za Wrzosową nie ma zdjęć: 440236469, 440236269, 1106005664 (nr 114), 1106005669.
- [x] Paczka 46 (tools/schematy19.py), Konwaliowa cała: szeregi 1–9, 11–45 i 6–26, jeden projekt w 34 wersjach (dwa okna nad dwoma, drugie piętro w dachu nad fartuchem z blachy, garaże między parami), oraz ceglana willa 2 i 2B (jeden dom na dwóch obrysach, zwykła cegła bez pasów). Zdjęcia z sierpnia 2024; 2, 2B i 11–17 z października 2023, 19 i 21 z czerwca 2019. Schowany: 2A (440049692, za dwoma świerkami).
- [x] Paczka 47 (tools/schematy20.py), Zawilcowa. Od garaży do skrzyżowania z Arnikową Street View ma tylko lipiec 2012 (garaże: sierpień 2024), więc kolory mogły się zmienić, a trzy domy stały wtedy bez ostatniej warstwy tynku: 32 (439564755), 30, 29 (z gołych bloczków), 24 (miodowa cegła przy wejściu), 22 (łukowe okno), 25 (murek z łupanych bloczków); garaże 629977957, 629977959 (bramy na bokach z widocznego odcinka), 439564769, 439564798. Dalej wrzesień 2024: 23 (zielony rygiel), 19, 12 (lewy koniec zamazany), 10 (ciemnoczerwony klinkier bez pasów), 8, bliźniak 237779779 i 439564700, 11, hala namiotowa 1223695518, 1 (petunie na schodach), 1A, 2 (front za srebrnymi świerkami, okna zgadnięte), szopa za parkanem 237779748, śliwkowy domek 237779625 (według pomiaru stoi 4,4 m głębiej niż obrys na mapie). Zamazane: 1107489449 (nr 18), 1107489535 (nr 14). Bez zdjęcia, bo w 2012 była tam jeszcze pusta działka: 629977962 (nr 27). Schowane za halą i parkanem: 439564717.
- [x] Paczka 48 (tools/schematy20.py), Wiklinowa. Od Obrońców Westerplatte do Waryńskiego tylko lipiec 2012: 2 (drewniany, stare płytki na dachu), 5 (miętowy), 4, 7 (koła od wozu), 6 (niebieskie deski), 11, 15 (szeroki okap), 14 (ceglany bez pasów, z żelazną szopą, której nie ma na mapie), 440236764 w głębi podwórza, 440237067 na rogu Waryńskiego (boki z maja 2013). Od Waryńskiego do Portowej wrzesień 2024: 440522097 na rogu (weranda z maja 2013), 16 i 440237118, 440522082, 19 (tabliczka na domu), 18 (okna za tujami zgadnięte), 21 (lewa część frontu zamazana), 22, 24, 23, 25, 26, 28, 28A. Schowane: 440236541 (nr 8, ściana krzewów), 440236603 (za wysokimi tujami przy 28), 440236452 (niski dach za siatką i żywopłotem).
- [x] Paczka 49 (tools/schematy20.py), Żurawia. Czerwiec 2019: 1 (440049611), 2 (żółta cegła w winie), 3, 4, 5, 6 i 440049604 (skraj zamazany razem z sąsiadem), 7, 9 i jego garaż, 11, 13, 13A, 14 (w przebudowie, docelowy kolor nieznany; garażu nie ma na mapie, wysokość z pomiaru). Sierpień 2024: długi budynek z bloczków przy rogu (439610212), 17, 19, 21, 23 (budynek gospodarczy i szklarnia, której nie ma na mapie), 29, 44, 20, 18 (front za orzechami zgadnięty, widać oba szczyty). Zamazany: 440049936. Schowany za świerkiem i jarzębiną: 440049565.
- [x] Paczka 50 (tools/schematy21.py), Waryńskiego. Wrzesień 2024: drewniany bliźniak 23 (439594659 i 439595233, prawa połowa pod czerwoną blachą), rozpadający się dom z werandą obok 53 (440236325, okna werandy częściowo zgadnięte), 54 (zielona i ceglana ściana, płot z desek z korą), 60 (niebieskie deski), 62 i 62A (jeden budynek, 440236482), 63 (440237011), sklepik 65 (440522100, bez szyldów), 67 (wykusz pod szczytem, 440522102), 68 (balkon pod daszkiem, 440237381; front z maja 2013), 70 (żółta), 72 (zielona), 74, 76 (w bluszczu, górne okna zgadnięte), 77 (szeroka lukarna, 440236602), 78, ostatni domek pod niebieskim dachem (440237488). Maj 2013: 64 (chałupa z oszkloną werandą, 440236619), 66 (miętowy, 440237282), 73 (dachówka w kolorowe pasy, 440237087), 75 (ciemne bale, okna frontu zamazane na zdjęciu, 440236599). Rozebrany: 440522109 (pusta działka na zdjęciu z września 2024 i płaski grunt w pomiarze, na mapie jeszcze jest). Schowane: 440236421 (warsztat w głębi podwórza), 439594878 (niski dach za krzewami przy 22), 439594734 (baza ze składem piasku, z ulicy widać tylko róg).
- [x] Paczka 51 (tools/schematy21.py), Arnikowa. Od Obrońców Westerplatte do Rysiej czerwiec 2019: 63, 55 (na wzór dworku, z kolumnami), 53 (gołe bloczki, bez okien; późniejszy kolor nieznany), 51 (garażu nie ma na mapie), 64 (1107489522), 58 i jego budynek gospodarczy (629977941), 56 (przeszklony szczyt, parter w przebudowie), 46, 44, 42 (balkon i studnia), 43A (1107489515), 45 (prawa połowa tylko między brzozami); Rysia 1A i 43 od strony Kreciej (czarny szczyt z łukowym oknem; oba lipiec 2012). Od Rosiczkowej w stronę Goryczkowej październik 2023: blok Rosiczkowa 2A (737421709, skrzydło od podwórza zgadnięte), 2, 4 (żółta cegła bez pasów), 8, 10 (wieża i weranda); sierpień i wrzesień 2024: 7 (płacząca wierzba), 11 (dach łamany w dwa poziomy), 13, nowy bliźniak 10A i 10E (1388778601). Schowane za zielenią: 439567088, 440050235, 440049582 (nr 9). Zamazany: 439564684 (Obrońców Westerplatte 20a). Bez zdjęcia: 629977950 (nr 38). Ruina bez ujęcia z drogi: 440236415.
- [x] Paczka 52 (tools/schematy21.py), Jeziorna cała. Sierpień 2024: cztery niskie bliźniaki z jednego projektu, każda połowa przerobiona inaczej: 1 i 3, 5 i 7, 9 i 11, 13 i 15, oraz 2 i 4 po drugiej stronie; 6 (duży dom z bloczków, od lat bez tynku; tył zgadnięty), 8 (rzeźbione balkony), 10 (karmelowe pasy), 16 (w trakcie ocieplania, późniejszy kolor nieznany), 17 (parter za świerkiem częściowo zgadnięty), 20, 22 (okna za świerkiem zgadnięte), 23 (podcień na słupach), 24, 25 (kamienny garaż), 26, 27; październik 2023: 18, 19.
- [x] Paczka 53 (tools/schematy22.py), Goryczkowa i Rosiczkowa. Goryczkowa sierpień 2024: 1, 2, 3 i 3a, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16 (połówki kilku powtarzanych projektów, każda wykończona inaczej). Rosiczkowa lipiec 2012: 1, 1a, 1b; sierpień 2024: 5 (front z lipca 2012), 7, 8, 9, 10 (440049747, w głębi działki), 11, 13, 14 (piętro nad żywopłotem, parter zgadnięty), 15a, 20, 22 (440050189), 24 (440049873, gołe bloczki, środek frontu zgadnięty), warsztat z czterema lukarnami (440049798), długi warsztat na tyłach (440050022, lewa połowa zgadnięta), 6 i budynek na podwórzu od strony Goryczkowej (440050111, 440050177), Miłkowa 1 i 2 od strony Rosiczkowej (440049625, 440050135); październik 2023: 15, 17, 26. Schowane: 440049946 (nr 12, za świerkiem), 439567054 (nr 2, za lipami i ogrodzeniem, tylko lipiec 2012), 439567124 (nr 4, za krzewami), 440049643 (Arnikowa 5, za świerkami).
- [x] Paczka 54 (tools/schematy22.py), Rysia i Jagodowa, obie tylko lipiec 2012. Rysia: 1, 3, 4, 6 i 6A (połowa jeszcze w budowie, późniejszy kolor nieznany), kremowy domek ze szklarnią (629977943), stodoła (629977942, wrota zgadnięte). Jagodowa: 6 i 8 (bez tynku), 10 z garażem (439609971), 12, 13 (dwie połowy), 14, 15 (bez tynku), 17 i 19 z tylnymi częściami (439609709, 439610479), 20 (bez tynku), 23 (parter za tujami zgadnięty), 27, 29, ślepy budynek za sadem (439610436), al. Jana Pawła II 7 od strony Czereśniowej (198905423, 198905428). W 2012 jeszcze nie stały, bez późniejszego zdjęcia: 440237369 (Rysia 5, same ściany parteru), 1106005593 (fundament), 1106005608, 1223695415 (Czereśniowa 54), 1085184688 (płyta).
- [x] Paczka 55 (tools/schematy22.py), Czereśniowa cała. Lipiec 2012: 6, 8 (goła cegła, okna zabite deskami; późniejszy wygląd nieznany), 10, 21, 58; sierpień 2024: 5, 12, 13 (goły pustak), 14, 15, 16, 18, 22, 24, 26, 28 (parter częściowo zgadnięty), 30, dom na rogu alei (439610215); październik 2023: 64, 70 (bale), zabudowania z szopą (198905437), dom z drewnianym garażem (1034202756).
- [x] Paczka 56 (tools/schematy23.py), Tytoniowa. Sierpień i wrzesień 2024: pawilon bazy maszyn (245272744), magazynek z luksferami (430332405), biurowiec nr 10 (364436703), warsztat z drewnianą głowicą nr 7 (245272572), kremowy budynek na placu (245272583), magazyn z blachy (364436700), nr 11 (476321640, 476321641), rząd magazynów (439595236), biurowiec, hala i garaże fabryki papierosów (299640545, 299640549, 299817576, 299640548) oraz widoczne nad nimi łącznik, biała wieża z kominami i hala z rurami (299640551, 299640547, 299640554); lipiec 2012: blok 14b (299640537), wielka hala (299640536), pawilon ogrodniczy i wiata w alejce (439594789, 439594818); lipiec 2021 z panoramy gościa: portiernia (299817580). Schowane: Urząd Celny nr 13 (439594667, za drzewami), długi budynek za bazą maszyn (245272674, tylko z daleka). Nowa wielka hala z białym dachem stoi na obrysie 299640555 (na mapie wciąż niski budynek z 2012 r.), a 299640546 zniknął pod jej dachem.
- [x] Paczka 57 (tools/schematy23.py), Juliusza Słowackiego i Groszkowa 3b. Sierpień 2024: obora z bloczków nr 2, 7, Groszkowa 3b, 41, 58 (440050233, 440050079), stocznia jachtowa nr 43 (440050149, 440050021, 440050133, 440050027), 60 (440049703, 440050237), 66, 68, 68A; czerwiec 2019: budynek gospodarczy przy nr 26 (440050236) i nr 27. Schowane: nr 39 (440049820, za żywopłotem), nr 56 (440049866, za ciężarówkami i zielenią), nr 64 (440049616, za drzewem), nr 45 (440049832, za ciężarówkami).
- [x] Paczka 58 (tools/schematy23.py), Młodości za strumieniem. Sierpień 2024: 58, 60, dom z bloczków naprzeciw (440049863), 61, 62 (440050197), 63, 64 (440049563), 65, 67, 69a, 70, drewniany dom przy Żurawiej (440050196); wrzesień 2024: 51 (ściany za żywopłotem zgadnięte). Zamazane na zdjęciach: nr 14, 16 i 36 (377719041, 377719049, 377719061). Schowane: 440049641 (za drzewami), nr 71 (440050012, za tujami).
- [x] Paczka 59 (tools/schematy23.py), Jabłoniowa. Sierpień 2024: 3, 4a, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 (połówki kilku powtarzanych projektów); czerwiec 2019: 1a i 1b, warsztat z białej cegły (439610013), ślepa ściana szeregu (439610025). Schowany: nr 2 (439609615, za tujami).
- [x] Paczka 60 (tools/schematy24.py), Straży Leśnej cała, lipiec 2012, narożniki przy Waryńskiego także z września 2024: 1 z warsztatem w podwórzu (440236945, 440236455), 2 (nowe deski, parter za żywopłotem zgadnięty), 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 16, drewniany dom z werandą (440236225), a przy Grzybowej drewniany dom nr 4 (440236304) i rząd komórek (440237521). Późniejszego wyglądu większości nie znamy.
- [x] Paczka 61 (tools/schematy24.py), Wilcza za Głowackiego, sierpień i wrzesień 2024: 52, Głowackiego 17 na rogu, bliźniak 440049895 i 440049916, 66, 440049843, 440049707, 1106005601, 1106005650, bliźniak 440050001 i 440050069, dom na skarpie (440050103), dom w budowie (1223695305, szary tynk; późniejszy kolor nieznany); przy Kwaśnej, lipiec 2012: stodoła, szopa i budynek z bloczków (439567095, 1135268062, 1135268096). Schowane: 245844101 (Wojska Polskiego 42a, za żywopłotem), 245272696 (za drzewami, tylko lipiec 2012), 440049941 (za szklarnią i płotem). Jeszcze nie stały na zdjęciach: 1080097053 (tylko lipiec 2012), 1491859826 (sierpień 2024).
- [x] Paczka 62 (tools/schematy24.py), Emilii Plater, sierpień 2024: 1, 3, 4, 6, 7B, 8, 9, 10, 11 (wejście z czerwca 2019), 13 (w rusztowaniu, późniejszy kolor nieznany), 15, 17, dom przy chodniku (440236907), biały domek (440236972), długi budynek (440236358), drewniany domek w podwórzu (440237503), dom z żółtą loggią (440237659). Budynek 440237593 z mapy nie stoi (ogród), a 440236483 to garaż pod tarasem tego domu; oba oznaczone w area.json.
- [x] Paczka 63 (tools/schematy24.py), Widłakowa, czerwiec 2019: 2, 3, 4, 5, 5a, 6, 8, 8A, 9, stodoła nr 10 przy drodze (440049893), długi biały dom (440049800, 440049864), 20, 22 (440049984), szopa przy zakręcie (440049859). Schowane: nr 1 (440050086, za tujami), Wypusty 17 (440049986, za żywotnikami), nr 10 w głębi (440049699, za drzewami).
- [x] Paczka 64 (tools/schematy24.py), Leśna, strona nieparzysta. Lipiec 2012: 1 (bok od Turystycznej z sierpnia 2024), 3, 5, 9, 11, 13; sierpień 2024: 15 (układ z 2012, kolory z 2024), 17, 19, 21, 23, 25, 27, 29, 31, 33, 35 (440039879), 37. Zamazany na zdjęciach: nr 7 (440039670).
- [x] Paczka 65 (tools/schematy25.py), Sajenek, maj 2013 (nowszych zdjęć nie ma). Od strony jeziora: szary dom na łące (896749921), miętowy garaż z warsztatem (896749919), stodoła (896749920), 27, 25, 23, 21 (dach w nowym kolorze z ortofotomapy), domek w dawnej stodole (896774558), 19, 17, 11, 5; od strony lasu: 20, letni domek (896770836), 6A, 6, 2. Zamazane na zdjęciach: nr 13, 15 i 9 (896785836, 896785835, 896785823). Schowane za drzewami: nr 30 (896749922), nr 42 (896718708, widać tylko róg), Pogodna 6 (896785841). Drewniany dom nr 14 (896760708) ze zdjęć z 2013 już nie stoi, na nowszej ortofotomapie jest po nim gruz; oznaczony w area.json. Budynku z szarym dachem, który stanął przed nim, nie ma na mapie ani na zdjęciach.
- [x] Paczka 66 (tools/schematy25.py), Zielona, czerwiec 2019: 2, 3 (połowa bliźniaka w stanie surowym, dach na nowszej ortofotomapie już inny) i jej miętowa druga połowa (440049908), 4, 5, 6, 7, 8, 10, 11, 14, szopa na łące (1106005659); narożna pracownia z pawilonem (439610291) z lipca 2012. Schowane: 440049766 (za garażami), 440049810 (za zielenią). Szopa 440050075 z mapy nie stoi (trawnik); oznaczona w area.json.
- [x] Paczka 67 (tools/schematy25.py), Perstuńska cała, lipiec 2012; narożniki przy Waryńskiego (79 i 81) także z września 2024: 1, 2 (w remoncie, dalszy wygląd nieznany), 3, 4, 5, 6, 7, 8, 12, łososiowy dom w głębi (440236217), dom z różanych desek (440236597), żółty domek (440236346), warsztat z mieszkaniem (440237329), dom pod lasem (440236871). Od podwórza zasłonięty: długi budynek 440236422.
- [x] Paczka 68 (tools/schematy25.py), Obrońców Westerplatte. Sierpień 2024: ślepy magazyn bazy (439564764), trzy rzędy garaży z malowidłami (439564841, 439564797, 439564736), biurowiec nr 8, 18D, 18C, cztery dalsze rzędy garaży (439564822, 629977960, 439564745, 439564780); wrzesień 2024: 21C, 37 (1085184759), dom z bali nr 47 (440236409). Schowane: hala 439564697 (za drzewami), 440522096 (za nią).
- [x] Paczka 69 (tools/schematy25.py), Deszczowa, maj 2013 (nowszych zdjęć nie ma): 1, stodoła (896795261), 7, 9, 11, 12, 15, 18, dom z bali na słupkach (896792875). Schowane za świerkami i krzewami: 13 (896795284, widać tylko kawałek czerwonej ściany), 21, 29, 31 i 33 (896792868, 896792872, 896792871, 896792873).
- [x] Paczka 70 (tools/schematy26.py), Glinki, wrzesień 2024. Od strony lasu: 5, szarozielony dom (440050085), 19, 21, brązowy dom z desek (440049559), 35; od strony Zakola: Prosta 2 (440050088, bok i tył z lipca 2012), 10, oliwkowy dom z trapezową lukarną (440236361), 22, 24, 26, 28. Cała trzynastka zrobiona.
- [x] Paczka 71 (tools/schematy26.py), Myśliwska. Wrzesień 2024: nowy biały dom (440236499; mapa ma tam jeszcze dawny budynek gospodarczy), 13, 14 (nowy dom, mapa ma jeszcze dawną chatę), 16, 18, szary dom tyłem do ulicy (440236240, tablice reklamowe pominięte); lipiec 2012: 17, 20 (440522077), pomarańczowy dom na śliwkowym cokole (440522114). Zamazane: 440522112, 440522081 i 440522091 (część 440522081). Schowany w podwórzu za ogrodem słoneczników: 440236354.
- [x] Paczka 72 (tools/schematy26.py), Wspólna, sierpień 2024 (17 także z lipca 2012): 1, 4, 6, 8, 9, 10, 11, 12, 14, 15, 17. Schowane: 440050140 (za drzewami, widać tylko dach), 440050119 (szopa w głębi, za płotem). Zgadnięte: parter nr 8 za żywotnikami i większość frontu nr 9.
- [x] Paczka 73 (tools/schematy26.py), Derak. Ze zdjęć właściciela: kremowa willa z okrągłym oknem w murze (1106005698), biała willa Śliwkowa 36 (1106005686) i jej garaż (1314900518). Street View jest tu tylko z lipca 2012 i pokazuje cztery z dzisiejszych domów: 2 (439609947), 4 (440236733), 13 (440237529), 15 (1106005670, jeszcze w szarym tynku).
- [ ] Derak, domy nowsze niż Street View (na zdjęciach z 2012 pusta łąka); potrzebne zdjęcia właściciela: Derak 6 (1106005699), 1106005694, 1314900517, 11 (1298851863), 11A (1298851864), 17 (1106005687), 19 (1106005693). Na budowie na ortofotomapie: 1495462494.
- [x] Paczka 74 (tools/schematy26.py), Zakole, lipiec 2012 (nowszych zdjęć nie ma): 13 (440049618, płot z polnych kamieni), pomarańczowy dom z kominem (440049544), 28 (440050097), dom z bloczków z czerwoną bramą (440050073) i szary dom z kolumnami (440236462), oba jeszcze niewykończone.
- [ ] Zakole, domy nowsze niż Street View (w lipcu 2012 łąka albo budowa); potrzebne zdjęcia z miejsca: 1491859830, 1106005765, 1106005787, 1106005766, Zakole 36 (1223695383), 1106005789, Zakole 26 (1106005806).
- [x] Paczka 75 (tools/schematy26.py), Pensjonatowa. Sierpień 2024: 7, szeregi 4C, 4D, 4F i 4G, 6C (jeszcze bez elewacji), jasny dom z dwoma garażami (978800677); maj 2013: szary domek z desek (978800649). Bez zdjęć Street View: 30 (1389117727), 1495462500, 24 (1223695367). Schowane: 25 (978800752, za klonem), 6A (978800739, za żywotnikami). W 2013 na budowie: 978800646.
- [x] Paczka 76 (tools/schematy26.py), Kamienna, lipiec 2012 (nowszych zdjęć nie ma): 19, 21, 23 (440050199, jeszcze bez tynku) i Kwarcowa 17 (440049695). Drugi obrys domu nr 23 (440049794) leży na trawniku; oznaczony w area.json. Nowsze niż Street View albo wtedy na budowie, potrzebne zdjęcia: 1106005775, 57 (1106005779), 1106005786, 1106005776, 36 (1106005757), 1106005752, 1106005781. Schowane: 440050005 (za zielenią), 440049709 (w głębi, widać tylko szczyt).
- [x] Paczka 77 (tools/schematy26.py), Bobrowa cała, czerwiec 2019: 1, 1a, 3, 4, 5, 6, 8, 10, 12, 14. Front nr 3 za drzewami, częściowo zgadnięty.
- [x] Paczka 78 (tools/schematy26.py), Groszkowa, sierpień 2024: 1, 1a (stoi tylko garaż z desek, obrys na mapie jest trzy razy za szeroki), 2 (439564815), 3, 4, 5, 6, 7, biały budynek gospodarczy (440050228). Schowany: 440049739 (za ogrodem nr 1).
- [x] Paczka 79 (tools/schematy27.py), Mazurska, wrzesień 2024: 1B, 6 (dawny zakład z kominem i wieżą), 7, 7A, 8, 14, 23, 45, granatowa hala przy szosie (466550195), hala centrum ogrodniczego na rogu Głowackiego (1135268088) i Kwaśna 64 na rogu (1474997231, jeszcze za płotem budowy). Szyldy, flagi i banery pominięte. Ciągniki przy nr 14 stoją bliżej ściany niż naprawdę, bo na mapie przed budynkiem biegnie droga. Sklep przy Mazurskiej 25 (1473553902) jest nowszy niż Street View (we wrześniu 2024 łąka); potrzebne zdjęcie.
- [x] Paczka 80 (tools/schematy27.py), Bartosza Głowackiego. Wrzesień 2024: 6, 18, 20, 22, 27, 31; sierpień 2024: dom na rogu Młodości (1085184682), budynek gospodarczy z białej cegły (377719040); Łopianowa 55 (377719012, szczyt z lipca 2012, strona od Głowackiego z sierpnia 2024). Schowany: 377719031 (za klonem, widać kawałek drewnianej szopy).
- [x] Paczka 81 (tools/schematy27.py), Limanowskiego. Wrzesień 2024: 1, 2, 7, 14, pracownia kamieniarska (439594826); lipiec 2012 (nowszych zdjęć nie ma): 30, 32 (439595281), szopa z bali (439594778), szopa pod rdzewiejącą blachą (439594777). Zamazany: 28 (439595241). Schowany w podwórzu za nr 19 i 21: 439594712.
- [x] Paczka 82 (tools/schematy27.py), Ślepsk, maj 2013 (nowszych zdjęć nie ma): 17 (bliźniak wtedy w stanie surowym, dzisiejszy wygląd nieznany), 24, 26, 27 z garażem (978800703, 978801100), 29 (strona od Pensjonatowej z sierpnia 2024), 32, 34 (parter za żywopłotem zgadnięty). Zamazane: 1216576402, 978800822. Nowszy niż zdjęcia (w 2013 łąka): 978800639.
- [x] Paczka 83 (tools/schematy27.py), Kwaśna. Wrzesień 2024: 49 z garażem (250100612, 1135268047), 53; maj 2013: komórki za nr 44 (377720982), budynek gospodarczy za nr 29 (377721073, długa część zgadnięta). Zamazane: 27 (250098900) i 51 (250100622). Schowany za świerkami: 55 (250100613).
- [x] Paczka 84 (tools/schematy27.py), Korczakowskiego cała, wrzesień 2024: 1, 2, 3, 4, 5, 6, 7, 8, 10.
- [x] Paczka 85 (tools/schematy27.py), Prosta i Gołębia, lipiec 2012 (nowszych zdjęć nie ma): Prosta 4, 8, 9, 10, 11, 12, 14, z tego 4, 9 i 12 jeszcze bez elewacji; Gołębia 8 i parterowy dom z falującym okapem (440049960). Obrys domu Prosta 9 (440049827) jest na mapie o 5 m za daleko w lewo.
- [ ] Prosta i Gołębia, domy nowsze niż Street View (w lipcu 2012 łąka); potrzebne zdjęcia z miejsca: Prosta 13 (1106005802), 1106005796, Gołębia 9 (1106005759), 11 (1106005797), 17 (1106005790), 19 (1106005760), 1106005754, 1106005801. Za drzewami: 440049930.
- [x] Paczka 86 (tools/schematy27.py), Komunalna, sierpień 2024: 1, 2, dom przewoźników (430332423), długi warsztat z jasnej cegły (245272648) i jego koniec z luksferami (245272670), warsztat w głębi placu (430332410). Szyldy pominięte. Na budowie w sierpniu 2024: 1594085505. Bez zdjęć Street View: hala Tytoniowa 6 (245272722) i 1216592985 (schowany za nr 8 przy Tytoniowej).
- [x] Paczka 87 (tools/schematy27.py), Piaskowa. Czerwiec 2019: 1 (gołe bloczki), 6 (białe bloczki), 10, brzoskwiniowy dom za żywotnikami (440049561), dom z długim balkonem i jego garaż (440049569, 1106005782), dom z czerwoną wiatą (440050180, parter częściowo zgadnięty); lipiec 2012: dwie obory na łące (440049902, 440049844). Późniejszego wyglądu nie znamy. Widać tylko z daleka: 1106005785.
- [x] Paczka 88 (tools/schematy27.py), Jesionowa. Sierpień 2024: 1; lipiec 2012 (nowszych zdjęć nie ma): 4, 6, 8, 9, 11, z tego 6 i 8 jeszcze bez elewacji.
- [ ] Jesionowa, domy nowsze niż Street View (w lipcu 2012 łąka); potrzebne zdjęcia z miejsca: 3 (1085122156), 7 (440042763), 10 (1191273907).
- [x] Paczka 89 (tools/schematy28.py), Rajgrodzka 193 i dalej, sierpień 2024: biurowiec i pięć hal stoczni (978800731, 466546111, 466546120, 466546119, 466546110), granatowa hala składu (1223695465). Szyldy pominięte. Brak wysokiego ciemnego płotu przed halami: na mapie biegnie tam droga wewnętrzna i silnik dosuwa płot pod ścianę.
- [ ] Rajgrodzka 227C i cztery budynki gospodarcze na końcu (978801561, 978801588, 978801594, 978801582, 978801558): Street View tam nie wjeżdża.
- [x] Paczka 90 (tools/schematy28.py), Skrajna, maj 2013 (nowszych zdjęć nie ma): 1, 3, 4, 5, 6, 7, garaże (440237147) i rząd komórek (440236523).
- [x] Paczka 91 (tools/schematy28.py), Ziemiańska. Wrzesień 2024: tyły pawilonów 1 i 1A (fronty od parkingu zgadnięte), 6 i 8 (jeszcze bez elewacji); maj 2013: stodoła (440236447).
- [ ] Ziemiańska: 12 zamazana (440237003); 28 (1107489312) i dom obok (1085184737) są nowsze niż Street View (maj 2013, łąka).
- [x] Paczka 92 (tools/schematy28.py), Targowa. Czerwiec 2019: 11, 17; lipiec 2012: 13, 15.
- [ ] Targowa: 8 (1085184697) w czerwcu 2019 na budowie, 9 (440050036) przebudowana po zdjęciach, 12 i 14 (1192609993, 1192609994) nowsze niż zdjęcia.
- [x] Paczka 93 (tools/schematy28.py), Sasankowa, czerwiec 2019: 1 (439564896), 4, 6, 8.
- [ ] Sasankowa: zamazane 3 (439564704), 5 (439564740), 7 (629977965) i dom naprzeciw (439564742).
- [x] Paczka 94 (tools/schematy28.py), Wypusty, sierpień 2024: biuro placu budowlanego z halami (439564943; hale zgadnięte z daleka i z pomiaru), dom 19 w trzech częściach (440049972, 440050227, 440049871), myjnia 9B (1085184718).
- [ ] Wypusty: 29 na budowie w sierpniu 2024 (440049847); schowane za świerkami i żywotnikami: 64 (440050128), 72 (440049819), hala 439564710.
- [ ] **Bagienna**: jedyne zdjęcia są z lipca 2012 i pokazują łąkę, domy są nowsze: 4 (834029464), 12 (834029461), 14 (834029460), 15 (834029462), 16 (834029459), 1491859818, 440049557; za żywopłotem 24 (440049905). Potrzebne zdjęcia z miejsca.
- [ ] **Mirabelki**: w lipcu 2012 łąka albo brak zdjęć: 440236548, 1495462493, 440236395, 440236362, 440237333, 629993307, 440237409, 1106005666. Potrzebne zdjęcia z miejsca.
- [ ] **Pogodna**: Street View tam nie wjeżdża: 896764926, 896764928, 896764925, 896764927, 896789108, 896789116, 896789117, 896789118. Potrzebne zdjęcia z miejsca.
- [ ] **Krzywa**: Street View tam nie wjeżdża: 440049806, 440049737, 1106005803, 440049823, 440049855, 440049965.
- [x] Paczka 95 (tools/schematy28.py), Orla, sierpień 2024: 1 z garażem (1106005656), 3, dom z portykiem (440049759), biały dom na rogu (440049632), długi ślepy budynek (440049979), oficyna w chwastach (440050013). Schowany: 440050029.
- [x] Paczka 96 (tools/schematy28.py), Miłkowa, sierpień 2024: 5, 6, 7.
- [ ] Miłkowa: schowane za żywopłotami i drzewami 3 (440050007), 4 (440049904), 9 (440050151), 440049792.
- [x] Paczka 97 (tools/schematy28.py), Łąkowa, czerwiec 2019: 8, 9, 22 (252114471), stodoła z oborą (440236844). Zamazana: 10 (252114474). Pominięta otwarta wiata za kamiennym murem (1223695333).
- [x] Paczka 98 (tools/schematy28.py), Ludowa. Wrzesień 2024: 8, niski dom na rogu (439594900), bliższa część domu Limanowskiego 3 (439595297; szczyt od południa z lipca 2012); lipiec 2012: 10 (439594680).
- [ ] Ludowa: 4 (439594692, 439594814) za ścianą żywotników, 439594668 za drzewami.
- [x] Paczka 99 (tools/schematy28.py), Kalmusowa i Lasanek, maj 2013 i lipiec 2012 (nowszych zdjęć nie ma): Kalmusowa 978800654, 978800647, 978800645, 978800704, 978800803, 978800821, 978800723; Lasanek 12 (978800714) i 18 (978800734).
- [ ] Lasanek: 978800695 w maju 2013 na budowie, 1495462499 wtedy las, 978800707 za żywotnikami.
- [x] Paczka 100 (tools/schematy28.py), Kręta i Masztowa, październik 2023: Masztowa 2, 9, stodoła (440236495); Żywiczna, sierpień 2024: 2 (szopa), żółty dom obok (440236473). Rozebrany: 440237606.
- [x] Paczka 101 (tools/schematy28.py), Weterynaryjna, lipiec 2012 (nowszych zdjęć nie ma): 2 (440049678), 4 (440050157, jeszcze bez elewacji), zielony dom (440050025), Słowicza 1, Żurawia 46.
- [ ] Bez zdjęć albo nowsze niż Street View: Spójna (440050067, 440050125), Miła 11 (1086921632), Żytnia 8 (1080097058); Dębowa 8 (1191273910) za drzewami.
- [ ] **Przewięź** (20 budynków od strony jeziora: 364882091, 439075634, 439075635, 439075636, 439075628, 439075629, 638348949, 439075630, 439075631, 439075632, 439075633, 638348960, 638348957, 638348959, 638348953, 638348956, 638348944, 638348954, 638348948, 638348947). Street View nie wjeżdża w tę drogę, a z szosy widać tylko płoty i zieleń. Potrzebne zdjęcia z miejsca.
- [x] Wojska Polskiego 2A i 8 od nowa (tools/wojska_rogi.py), po uwadze właściciela. Zdjęcia z września 2024, nr 8 także z września 2017; miejsca okien zmierzone na zdjęciach z kamer dopasowanych do narożników z mapy. 2A: ścięty róg z własnym szczytem, cofnięte wejście z wygiętą szklaną ścianą, okna z luksferów od podwórza. 8: nadwieszone piętra nad podcieniami od Jonkajtysa, cztery łukowe szczyty, wygięty balkon, ścięte przeszklone rogi. Schowany: bok nr 8 za sąsiadem nr 6 (sześć zgadniętych okien).

## Neony i świecące napisy (2026-12-22)

W „Dziś” świecą tylko te, które dziś wiszą i na zdjęciach naprawdę się świecą. W „Dawniej” nie ma żadnego.

- [x] **Restauracja Albatros, Mostowa 3** (tools/townhouses.py, `_albatros`): neon z początku lat 60., rejestr zabytków ruchomych B-394. Blaszane litery, z przodu białe, z boków srebrne, w środku szklane rurki, które świecą na czerwono (gaz: neon; Podlaskie24 i Radio Białystok, listopad 2020, oraz zdjęcia konserwatora). Po remoncie po 2002 roku poprzeczka litery „t” jest krótsza niż dawniej. Na zimowym zdjęciu właściciela strony litery „ros” nie świecą: u nas świeci całe słowo, a te trzy czasem gasną. Parametr `dark` w `_albatros` gasi wskazane litery na stałe.
- [x] **Kino Iskra, 3 Maja 38** (tools/today.py): litery BAR, 3D, KINO, ukośne „iskra” i żółta gwiazda, podświetlone od środka (panorama gościa z lutego 2019 o zmierzchu, Street View z września 2024). To nie jest neon, ale słowo i gwiazda powtarzają dawny neon kina.
- [ ] **Do widoku PRL: dawny neon kina Iskra.** Zdjęcie około 1980 ze zbiorów Muzeum Ziemi Augustowskiej (za opisem skrzynki na opencaching.pl, cacheid 25865): na gładkiej ścianie nad daszkiem owal z pojedynczej linii, w nim gwiazda i ukośne słowo „iskra”, obok na ścianie okrągłe tarcze z literami KINO. Kolor nieznany, zdjęcie jest czarno-białe. Około 1961 zamiast neonu były malowane litery ISKRA i KINO przy narożniku. Z pamięci właściciela strony: iskra i gwiazda.
- [x] **Dom handlowy, Rynek Zygmunta Augusta 36** (tools/market.py): neon „ASS społem” (Augustowska Spółdzielnia Spożywców) na dachu, białe skrzynki ze szklaną rurką po obrysie; zdjęcia ze strony spółdzielni (dział „Sklepy” i „Społem Augustów wczoraj”) i Street View z października 2023. Że świeci: właściciel strony, 2026-12-22. Barwa światła (biała) i jasność są szacunkiem. Reszta stalowej ramy stoi pusta.
- [ ] **Do widoku PRL: dawny neon Domu handlowego, Rynek 36.** Ten „ładniejszy”: na dachu wolno stojące litery DOM HANDLOWY i pisany znak „Społem” z linią u góry i u dołu, białe z różowoczerwonymi rurkami, a nad parterem czerwone SPOŻYWCZY. Zdjęcie z lat 80. lub 90. na stronie spółdzielni, dział „Społem Augustów wczoraj”. Potem, do około 2022 roku, stało tam DELIKATESY CENTRUM (kremowe litery w ciemnoczerwonym obrysie) obok „ASS społem”; Street View z lipca 2012.
- [ ] **Do dawniejszego widoku: neon Banku Spółdzielczego, 3 Maja 13** (way 244949308), naprzeciw bazyliki; ten z pamięci właściciela strony. Na dachu od strony ulicy litery BANK SPÓŁDZIELCZY z podwójnych zielonych rurek na białej stalowej ramie, z lewej jasnozielona pochylona tablica z białym znakiem w kształcie liścia, pod spodem drugi, niższy rząd cienkich zielonych liter KREDYTY, OSZCZĘDNOŚCI, ROZLICZENIA przedzielony białoczerwonymi strzałkami. Street View: lipiec 2012, maj 2013, wrzesień 2017, czerwiec 2019 i październik 2023; we wrześniu 2024 dach jest już pusty, dlatego w „Dziś” go nie ma.
- [ ] **Port żeglugi, Portowa** (way 229425999): niebieskie litery ŻEGLUGA na frontonie i ceglany maszt z napisem PORT. W maju 2013 litery na maszcie były ciemne na jasnych polach, we wrześniu 2024 maszt ma odnowione niebieskie i białe pola. Zdjęcia o zmierzchu ani nocą nie znalazłem, więc zostają ciemne.
- [ ] Kino Iskra w lipcu 2012 miało te same litery co dziś (Street View), więc zmiana z neonu nastąpiła wcześniej, najpewniej przy remoncie w latach 2007–2009.
- [ ] Pomysł na zimę: zimne białe sople świetlne na krawędzi sali Albatrosa (dekoracja świąteczna ze zdjęcia właściciela). Silnik nie umie jeszcze pokazać części budynku tylko w jednej porze roku.
- [x] Cmentarz Żołnierzy Radzieckich (tools/cmentarz_radziecki.py), z ośmiu zdjęć na Wikimedia Commons (wrzesień 2024 i kwiecień 2011), ortofotomapy z wiosny 2019 i pomiaru GUGiK: brama i mur z białej cegły, aleja, obelisk z gwiazdą i tablicą (dziś pomalowany na ciemnoszaro), dwa wybrukowane kręgi, granitowy blok z tablicami, sosny i żywotniki z pomiaru. Nad trawnikiem nie widać osobnych mogił, więc ich nie ma. Zgadnięte: mur z dala od bramy i bruk za obeliskiem; pomogłyby zdjęcia zza obelisku, z kręgów i wzdłuż muru od strony cmentarza katolickiego.
- Do poprawienia: ul. Wojska Polskiego 2 (244868315). Pomiar GUGiK i zdjęcie z września 2024 pokazują lewy pawilon szeroki na 8,5 m, z okapem na 7,7 m i kalenicą 9,4 m na całą głębokość domu; w modelu jest niższy i węższy, a jego bok ma złe okna. Nr 4 (245869499): w ściętym rogu brakuje drzwi z balkonem na piętrze i wejścia pod nimi. Oba trzeba obejrzeć z bliska od frontu.

### Sklepy i lokale Społem (2026-12-22)

Właściciel strony pozwolił na szyldy tylko tej spółdzielni. Zdjęcia sklepów z około 2022 roku są na spolem.augustow.pl/sklepy.

Na zdjęciach widać światło:
- [x] **Bistro Ptyś, 3 Maja 21** (way 244949309): prawdziwy neon, czerwony, z odblaskiem na zwiniętym daszku (zdjęcie w Mapach Google z czerwca 2015); wisi też w lipcu 2026.
- [x] **Jedynka i Delikatesy Mięsne, Młyńska 5** (way 247010342): w nocy, w grudniu 2026, litery Jedynka i linia pod czerwonym pasem świecą na żółto, płaski znak jest ciemny. Delikatesy Mięsne przyjęte tak samo.
- [x] **Market Borki, Nowomiejska 83** (way 247029912): czerwony neon „Społem” w oknie nad drzwiami.

Że świecą te, wiemy tylko z pamięci właściciela, a barwa jest szacunkiem:
- [x] litery MARKET BORKI; Market Bystry, Waryńskiego 25 (way 439594876); Market Lipowiec, Turystyczna 35 (way 440039749); Delikatesy Hoża, Hoża 4 (way 225005371); neon „ASS społem”, Rynek 36.

Bez światła:
- [x] Aldona, Malinowa 1 (way 439610020): litery i znak są płaskie, z lampami na wysięgnikach nad pasem.
- [ ] Gama i Gama Mini (Nadrzeczna 105, Ułanów Krechowieckich 4, Śródmieście 1a, 29 Listopada 8a, sklep nr 16): znak sieci Gama, nie spółdzielni, więc bez niego.
- [x] Wojska Polskiego 2 i 4 (tools/wojska_rogi.py), wrzesień 2024: lewy pawilon nr 2 na całą głębokość domu; prawy pawilon to osobny dom, Rynek 12, dotąd narysowany dwa razy; ścięty róg nr 4 z balkonem i roletą. Nr 6 bez wyraźnych błędów.
- [x] Ślepe ściany przy ulicach (tools/boki.py), obejrzane jedna po drugiej w Street View: 39 domów w Rynku i wzdłuż 3 Maja, Mostowej, Wojska Polskiego, Nowomiejskiej, Zygmuntowskiej, Hożej i Kościelnej. Okna albo prawdziwy tynk dostało 21, reszta jest naprawdę ślepa i ma to zapisane. Niewidoczne: bok 3 Maja 36 od Hożej (kasztany) i Młyńska 25A.
- [x] Drugi krąg ślepych ścian (tools/boki.py), do około 800 m od Rynku i dalej wzdłuż Portowej, Norwida, Hożej: boki sklepów Społem (Młyńska 5 od Targowej, 3 Maja 21, Waryńskiego 25) i kina Iskra oraz 39 innych domów. 19 poprawionych, 15 sprawdzonych i zostawionych, 5 zasłoniętych (Łabędzia 7 i 4, Polna 9, Partyzantów 1, dom przy Portowej). Hoża 6 stoi 3,7 m bliżej ulicy niż na mapie i ma teraz dach z kalenicą pośrodku.
- Do poprawienia: Młyńska 5, front Delikatesów Mięsnych. Portal, okna i świecący napis stoją około 5 m za daleko od rogu Targowej, bo mapa wycina róg, którego nie ma. Na boku od Targowej wisi drugi taki sam napis i znak.
- [x] Nowy cmentarz żydowski przy Zarzeczu (tools/cmentarze_zydowskie.py), z pięciu zdjęć na Wikimedia Commons (wrzesień 2024): czarny pomnik z 1981 r., płotek z czarnych słupków, ścieżka z płyt, niski kamień z tablicą, ściana szesnastu macew i siedem okruchów. W mapie brakuje obrysu, więc dodaje go overlays.json (granice z 1944, dokładność ok. 15 m). Zgadnięte: miejsce w lesie co do ok. 4 m, lewy koniec ściany, młode drzewa dookoła.
- [x] Cmentarz ofiar getta przy Waryńskiego (tools/cmentarze_zydowskie.py): 22 duże kamienie i 23 mniejsze rozłożone według ortofotomapy z 2025, żeliwna macewa, nagrobek z napisem, siatka na podmurówce. Sprostowane: nie jest pewne, że to stary cmentarz z XVII–XIX w. (źródła są sprzeczne), pomnik z 1981 r. stoi przy Zarzeczu, a kamienie przywieziono w latach 2014–2016. W „Dawniej” (1939) tego miejsca nie ma.
- [x] Cmentarz parafialny w Studzienicznej (tools/cmentarz_studzieniczna.py, heritage/studzieniczna-groby.json): 991 grobów tam, gdzie widać je na ortofotomapach z 2019 i 2025, 28 dawnych i nietypowych nagrobków ze zdjęć na Wikimedia Commons (marzec 2022), kwatera sióstr, ceglana kapliczka, płot, trzy bramy, mogiła 22 ofiar zbrodni w Serwach z 2 czerwca 1944 z wysokim krzyżem. Zgadnięte: miejsca większości dawnych nagrobków, wysokości, płot między drzewami od wschodu, groby pod koronami sosen. Pomogłyby zdjęcia alei z kilku stron i kwatery z łańcuchem pod dębami. W „Dawniej” rzadsze stare groby na dzisiejszym obrysie; zasięg przed wojną nieznany.
- [x] Ślepe ściany przy ulicach (tools/boki.py), obejrzane jedna po drugiej w Street View: 39 domów w Rynku i wzdłuż 3 Maja, Mostowej, Wojska Polskiego, Nowomiejskiej, Zygmuntowskiej, Hożej i Kościelnej. Okna albo prawdziwy tynk dostało 21, reszta jest naprawdę ślepa i ma to zapisane. Niewidoczne: bok 3 Maja 36 od Hożej (kasztany) i Młyńska 25A. Do zrobienia: brakujący koniec pawilonu przy Młyńskiej (247010342) od Targowej.

## Podświetlone budowle nocą (2026-12-22)

- [x] **Bazylika** (architecture-own.json, `floodlights`): zdjęcie całego frontu na stronie wykonawcy (oswietleniesakralne.pl, „Realizacje”, po remoncie z lat 2023–2024) i zdjęcie z ulicy z grudnia 2026. Białe światło, u dołu cieplejsze; najjaśniej rozeta, figury i gzymsy wież; hełmy i okna ciemne. Miejsca i moc lamp są szacunkiem.
- [ ] Bazylika w biało-czerwonym świetle: drugie zdjęcie wykonawcy, lewa połowa biała, prawa czerwona. Pomysł na 11 listopada i 3 maja.
- [ ] **Most drogowy nad Nettą** (ten widoczny z bulwaru): na zdjęciu z grudnia 2026 filary białoróżowe i zielona krawędź pomostu, na starszych zdjęciach żółta krawędź i kolorowe filary. Barwy się zmieniają; mosty rysuje silnik, więc trzeba by osobnego pola dla mostów.
- [ ] **Napis #AUGUSTÓW nad Nettą** (węzeł 9941109809): białe litery z lampami w podłożu, zimne białe światło od dołu (zdjęcia na augustow.pl). Nie ma jeszcze modelu.
- Bez zdjęcia z podświetleniem, więc ciemne: kolumna Zygmunta Augusta, fontanna, kościół Matki Boskiej Częstochowskiej, Stara Poczta, budynek Zarządu Wodnego, pałac na wodzie.
- [x] Główny cmentarz parafialny (tools/cmentarz_parafialny.py, heritage/augustow-groby.json): 10620 grobów tam, gdzie widać je na ortofotomapach z 2019 i 2025, 55 dawnych nagrobków ze zdjęć, żeliwny baldachim z sąsiadami, lapidarium przy kaplicy, kopiec żeliwnych krzyży, pomnik żołnierzy, kwatera z białymi obramowaniami, anioł, obelisk z pochodniami, ceglana kaplica rodzinna, mur, płoty i bramy ze Street View, aleje. Zgadnięte: rzędy pod koronami (ok. 9 % terenu), pojedyncze groby w głębokim cieniu, część zwrotów nagrobków poza nową częścią, płot od lasu, krany, ławki, tył ceglanej kaplicy. Pomogłyby zdjęcia kwatery wojennej z bliska, rogu z grobami dzieci i bramy od środka.

## Latarnie (2026-12-23, `tools/latarnie.py`)
Zrobione w „Dziś”: położenie z mapy uzbrojenia terenu (KIUT), rodzaj z miejskiego audytu oświetlenia i ze Street View. „Dawniej” bez latarni.
- [ ] Latarnie na podwórkach i przy alejkach (`podworze`, `alejka`) mają wygląd szacowany z rodzaju drogi. Do obejrzenia: osiedla, park przy bazylice, Oficerski Yacht Club.
- [ ] Audyt podaje słup i wysokość każdej lampy z jej numerem. Jego załącznik 3 to schemat rozmieszczenia opraw; jeśli ma numery, można by dopasować lampy po kolei, a nie ulicami.
- [ ] Ozdobne latarnie: wysokość zmierzona na Street View z dokładnością do około metra.
- [ ] „Dawniej”: dawne zdjęcia z latarniami nie były jeszcze przeglądane.
- [x] Święta na Rynku (tools/swieta.py, decorations.json): choinka, skrzydła na latarniach, sanie z reniferami, świetlna fontanna, wianek z napisem, jedna girlanda dookoła całego Rynku, dwanaście klonów przy rabatach w lampkach (siedem dosadzonych: na ortofotomapie widać ich cienie). Widoczne od 5 grudnia do 2 lutego, tylko w widoku „Dziś”. Miejsce sań i wianka co do kilku metrów, wymiary oszacowane.
- [x] Ozdoby na domach (tools/swieta.py, grupa „domy” w decorations.json): sznury pod okapem i na szczytach, sople, wianki i światełka przy drzwiach, drzewka w ogrodach, choinki, gwiazdy i świece w oknach. Wymyślone: który dom co ma, wynika z ziarna i numeru budynku. Przy Rynku tylko okna i balkony. Nic na kościołach, szkołach, sklepach, biurach, hotelach, domkach letniskowych i w widoku „Dawniej”.
- [x] Iluminacje poza Rynkiem, ze zdjęć właściciela (grudzień 2026, tylko do wglądu): bombka-tunel i kwiaty na latarniach na bulwarach, złota choinka z ławeczką na skwerku przy bibliotece (Hoża 7), pochylona choinka za napisem AUGUSTÓW.
- [x] Korony z gałązek na siedmiu słupach dziedzińca i parkingu Urzędu Miejskiego, Młyńska 35 (miejsce podał właściciel; które dokładnie słupy, to odczyt ze zdjęcia).
- [x] Napis #AUGUSTÓW na północnym brzegu Netty (tools/napis.py, węzeł OSM 9941109811): różowy hasztag i białe litery podświetlone od dołu. Pominięte: drobne IS THE FUTURE i zmieniające się rysunki na literach.
- [x] Ozdoby na słupach ulic, ze zdjęć właściciela z grudnia 2026 (tylko do wglądu): gwiazda z zasłoną świateł na Wojska Polskiego, śnieżynka z żaglem na 3 Maja, korony na Mostowej, kratownice pod skrzydłami i druga girlanda po stronie kamienic na Rynku. Co drugi słup z każdej strony; na Wojska Polskiego od Rynku do Ronda Solidarności (podał właściciel), na 3 Maja i Mostowej zasięg jest zgadnięty.
