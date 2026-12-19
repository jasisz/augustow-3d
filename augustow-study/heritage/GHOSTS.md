# Duchy: czego już nie ma

Plan: przełącznik „Czego już nie ma" z półprzezroczystymi modelami w dawnych miejscach, każdy z datami od–do, źródłami i
oznaczeniem, co jest pewne, a co odtworzone. Dopiero z nich ewentualnie pełny widok z roku (najlepszy kandydat: lato 1939).
Zdjęcia poglądowe lokalnie w `references/duchy/` (poza repo).

| Budynek | Lata | Miejsce | Zdjęcia (Commons, domena publiczna) | Stan wiedzy |
|---|---|---|---|---|
| Cerkiew śś. Piotra i Pawła | 1881–1884, rozebrana wiosną 1926 | rynek, część płd.-zach. [1] | Saints Peter and Paul orthodox church in Augustow before 1914; G. Avgustov (110358552) | dwa ujęcia, z dwóch stron; dokładne miejsce do ustalenia |
| Cerkiew Kazańskiej Ikony Matki Bożej (dawniej unicka, drewniana) | XVIII w. [1] (Wikipedia: XVI w.) – jeszcze stała w 1935 | róg Koziej i Ruskiej, nad Nettą; na północ od działki na rogu Hożej i Młyńskiej [1] | Church of Our Lady of Kazan in Augustow01; H. Poddębski 1935 (NAC); widoki od Hożej i Mostowej | bardzo dobre ujęcie z 1935; data zniknięcia nieznana |
| Wielka Synagoga | 1840 – II wojna światowa | 53.843667 N, 22.975556 E [2] | Synagogue in Augustow02 (widok z góry); ruiny 1945 w księdze pamięci [3] (prawa niejasne, tylko do wglądu) | bryła czytelna z góry |
| Ratusz | 1847 [2] lub 1836 (opis zdjęcia) – 1944 | rynek, do ustalenia | Town Hall in Augustow 01; ratusza 1901–14 | jedna strona, ostre zdjęcie |
| Kościół św. Bartłomieja | 1845–1905 | do ustalenia | Saint Bartholomew church in Augustow before 1905 | tylko zza drzewa, słabo |
| Kościół ewangelicki | 1841 – II wojna światowa [2] | do ustalenia | brak | brak zdjęcia |
| Jatke Klojz | 1925 [2] – ? | Street of the Butchers [3] | — | budynek mógł przetrwać wojnę, sprawdzić |

## Stoją do dziś, ale wyglądały inaczej
Drugi rodzaj ducha: dawny kształt nałożony na dzisiejszy budynek (zdjęcia z Commons, domena publiczna).

| Budynek | Dawniej | Dziś | Zdjęcie |
|---|---|---|---|
| Kościół MB Częstochowskiej w koszarach (cerkiew garnizonowa św. Mikołaja, między 1896 a 1909 [1]) | duży bęben z arkadowymi oknami nad nawą i osobna wieża-dzwonnica; szczyty obu ucięte kadrem | dach bez bębna, nowoczesna iglica nad wejściem | msza polowa 1922 (118739908) |
| Oficerski Yacht Club | taras z wieżyczką, przystań przed budynkiem | do porównania | 67507351 |
| Państwowy Zarząd Wodny | wieża z przeszkloną nadbudową | do porównania | 40775384 |
| Seminarium Nauczycielskie | gmach z wysokim dachem i lukarnami, 1929 | ustalić, który to dziś budynek | Seminarium Nauczycielskie (1929) |
| Willa Zasztowta | 1937, piętro nad tarasem | do porównania | Zasztowt's villa in 1937 |

## Dawne nazwy ulic
W starym widoku podpisy ulic z epoki, po przybliżeniu także dzisiejsza nazwa. Na razie pewne tylko, że nazwa była używana;
dopasowanie do dzisiejszych ulic trzeba potwierdzić planem z epoki albo monografią (Szlaszyński, Makowski, Augustów 2007).

- Długa (pocztówka 1899-1918, Lange-Gasse w [3]), Mostowa (Brik-Gasse), Młyńska (Mill Street), Hoża, Kozia, Ruska [1].
- Nazwy zwyczajowe żydowskich mieszkańców [3]: Szul-Gasse (przy Wielkiej Synagodze), Jatke-Gasse (Rzeźnicka), Szeroka (Broad Street).

Do widoku z epoki: rynek przed 1914 i ok. 1915 (z wieży kościoła), ul. Długa 1899–1918, plan miasta „Stand 1929" (wyd. 1941).
W 1939 nie było już cerkwi na rynku. Cegłę z niej według różnych relacji użyto do szkoły im. Piłsudskiego albo gimnazjum [1].

Źródła:
1. P. Zubowski, Władze wojskowe, cywilne i kościelne a problem cerkwi prawosławnych w II Rzeczypospolitej, „Dzieje Najnowsze" 2017, nr 4, https://www.dn-ihpan.edu.pl/images/DN2017-49-4/08_Zubowski.pdf
2. Wikipedia (pl): hasła „Augustów" i „Synagoga w Augustowie"
3. Księga pamięci Augustowa, JewishGen, https://www.jewishgen.org/yizkor/Augustow/aug343.html

## Jak to działa (od 2026-12-18)
`tools/dawny.py` składa z dzisiejszego miasta osobną scenę centrum (`area-dawny.json`): w kolorze domy, o których lista zabytków mówi, że
stały przed 1940, i pięć odtworzonych duchów; blado wszystko późniejsze albo bez znanej daty. Przełącznik „Dziś / Dawniej" w przeglądarce
(`experience.views`) otwiera to samo miejsce w drugiej scenie. Budowa: `python tools/dawny.py`, potem `./city build area-dawny.json --tiles`,
na końcu zwykła budowa i pakowanie `area.json` (druga scena dołącza się sama).

Ustalenia:
- Jatke Klojz (Jatke Kalniz) stoi do dziś jako tylne skrzydło Urzędu Skarbowego, Żabia 7: potwierdza to wiedza miejscowa, pl.wikipedia
  i księga pamięci. Dzisiejszy kształt jest w `_tax_office`, dawny (goła cegła) w `butchers_prayer_house`.
- Cerkiew na rynku: dziś stoi tam kolumna Zygmunta Augusta (pl.wikipedia). Drzwi na płd.-wsch., do dzisiejszej poczty: na pocztówce „Marktplatz in Augustowo. Rechts Feldpost" (polska-org.pl) stojąca do dziś stróżówka pokazuje długi bok i płn.-wsch. szczyt, więc fotograf stał na wschodzie i widział front; zgadza się z ujęciami od płd.-zach. (augustow.pl, OneBid).
- Cerkiew nad Nettą: przy dzisiejszym skateparku. Miejsce i kierunek dzwonnicy (na zachód-północny zachód) wyliczone z pocztówki z wieży bazyliki; zgadza się z wiedzą miejscową.
- Synagoga: róg dawnej Stodolnej i Wilczej (dziś Polna); ratusz: luka w płd.-zach. pierzei rynku (punkt z Wikipedii).
- Wymiary i kolory wszystkich pięciu są szacunkiem.
Kościół ewangelicki odtworzony ze zdjęcia z I wojny (ośmiobok z latarnią, łukowe okna, rzędy niemieckich mogił; kolory, tył i kierunek szacowane), obok w kolorze dawna plebania, Kilińskiego 10 (wiedza lokalna, źródła pisanego brak).
Cmentarz przy kościele: zdjęcie z lipca 1915 (fotopolska.eu, obiekt b319981, Kilińskiego 12 / Sienkiewicza 5): głaz pamiątkowy na murku z kamieni polnych, za nim długi, niski budynek z poziomych desek pod dachem z gontu lub dachówki. Komentarz pod zdjęciem umieszcza pomnik przy kościele. Nie wiadomo, czy budynek w tle to kościół: według Wikipedii kościół miał od 1890–1892 dach z blachy. Szukamy pocztówki, na której widać i cmentarz, i kościół.
Dawny sąd przy Długiej (dziś 3 Maja): fasada z pocztówek 1907, ok. 1910 i 1915; rola sądu to wiedza lokalna. Strona parzysta na pewno (bazylika w tle po lewej), miejsce z perspektywy: okolice nr 34–36, ±50 m. Prawdopodobnie zburzony (wiedza lokalna, niepewna).
Willa Zasztowta (1937) w dawnym widoku w kolorze, z jednym budynkiem obok (wiedza lokalna; który to budynek, to przypuszczenie: najbliższy, 1077415767).
Do zrobienia: więcej dat domów, więcej dawnych nazw ulic
(są trzy: Wilcza, Szewska, Ruska), płynne przenikanie zamiast przeładowania.

## Tartak na Lipowcu (w widoku „Dawniej" od 18.12.2026, `sawmill()` w tools/dawny.py)
- Komin: ceglany, okrągły, zwężany, 50 m, z ciemnymi obręczami i galeryjką w niespełna połowie wysokości; wysadzony 26.06.2024
  (radio.bialystok.pl/wiadomosci/suwalki/id/240270, augustow.org 2024). Miejsce: odczytane z ortofotomap GUGiK 2012, 2019 i 2020 (WMS StandardResolutionTime, parametr TIME), na wschód od hali; dokładność ok. 1 m.
- Hala: jasny tynk, wysoki łukowy dach, półkolisty szczyt, niższe skrzydło z pasmem okien; rozebrana wiosną 2021 (augustow.org 2021).
- Początek tartaku: 1937 według Radia Białystok; wynik wyszukiwania mówił o 1916 (Niemcy, z elektrownią), źródło do sprawdzenia.

## Trzy poziomy pewności (życzenie właściciela, 18.12.2026)
- w kolorze: budynki z rejestru lub spisu datowane przed 1940 i odtworzone, których już nie ma;
- na biało: dzisiejsze budynki bez znanej daty;
- nie ma ich wcale: na pewno powojenne (`surely_later()` i lista `LATER` w tools/dawny.py): 4 i więcej kondygnacji, szerokie płaskie dachy,
  garaże, markety, pawilony, „kostki", daty od 1940. To reguły z formy, nie źródła: gdy coś zniknęło niesłusznie, dopisać je do `old`.

## Pocztówka z wieży bazyliki (J. Rotsztejn, lata 1931–1939) i stare zdjęcia (19.12.2026)

Z pięciu stojących do dziś narożników wyliczono, gdzie stał aparat (błąd do 7 pikseli), a z niego miejsca domów, których już nie ma. Tylko do wglądu, zdjęć nie ma w repozytorium.

- `tools/widok.py`: biały dom na rogu ze ściętym narożnikiem i sąsiad (miejsce 3 Maja 23), drewniany z facjatą i biały w podwórzu, długi drewniany i stodoła przy ks. Skorupki, dom z białym szczytem, dwa białe domy przy Młyńskiej. Miejsca wyliczone, wysokości i boki niewidoczne na zdjęciu szacowane.
- 3 Maja 19: dawny niższy dom według Street View z lat 2012–2019 (przed przebudową). 3 Maja 29: piętro mniej, jak na pocztówce.
- Młyńska 31 i 39 na pocztówce najpewniej te same co dziś, więc w kolorze.
- Cerkiew garnizonowa (`tools/garrison.py`): obrys dzisiejszego kościoła, reszta z trzech zdjęć: negatyw z 1916, niemiecka pocztówka, msza polowa z 1922.
- Jatke Klojz: stoi dokładnie na obrysie dzisiejszego tylnego skrzydła Żabiej 7.

## Domy rozebrane lub przebudowane, widoczne na starszym Street View (19.12.2026)

Pomysł właściciela projektu. Street View tylko do wglądu, nic z niego nie trafia do repozytorium. Kod: `tools/rozebrane.py`, `tools/drewniane.py`.

- Rajgrodzka 63 (obrys 439610476): dom z grubych bali, stał jeszcze w październiku 2023, w sierpniu 2024 było tam gruzowisko. Okna zabite deskami narysowane jako oszklone.
- Rajgrodzka 73 i 57: według zdjęć z 2012 i 2017.
- Dom Turka: mury odsłonięte przy remoncie z lat 2023–2025 (żółta cegła), bez cynku, pawilonu i Muru Pamięci. W latach 2012–2019 był pod brązowym tynkiem, bez balkonu, z drzwiami po lewej.
- Kaplica Klęczącego Pana Jezusa: dzisiejsza jest z lat 1950–1954. Wcześniej stała tu drewniana (około lat 30. XIX w., naprawiana w 1872, spalona w 1944, ogrodzona i obsadzona topolami). Zdjęcia nie znaleziono, więc prosta biała bryła według typu.
- Metoda dalej: działki puste i domy po 2000 na miejscu starych, dla każdego najstarszy rok Street View.
- Młyńska 15 (obrys 245882892): czerwony dom z facjatą z gołych bali, stał jeszcze we wrześniu 2017; dziś betonowy szkielet.
- Kościuszki 10 (obrys 250088276): szara chata szczytem do ulicy, 2012; dziś nowy dom w budowie.
- Kościelna 18: złocisty dom z oszklonym gankiem, 2012; dziś nowy biały budynek. Miejsce wyliczone z trzech punktów Street View (do ok. 1 m).
- Kościelna 16 (obrys 244877281): dom z facjatą, balkonem i oszklonym gankiem, cały w 2012–2013; dziś ruina w pnączach.
- Sprawdzone, bez starego domu: Rajgrodzka 53, Kościelna 10 i 32, Rybacka 17, Mostowa 15, Wojska Polskiego 2A (wcześniej „kostka"), Kopernika 30, Kwaśna 5, Wierzbna 7.
- Do rozważenia (wiek niepewny): Wojska Polskiego 37 (dom z pięterkiem i tarasem, do ok. 2019), Zygmuntowska 19 (mały dom pod zardzewiałą blachą, 2012).
- Do sprawdzenia: Kościelna 36, Rybacka 18, Sienkiewicza 16, Wiejska 1, Nadrzeczna 48a, 51A, 86, 91, 125, Wilcza 19–57, Rynek 1 i 27, 3 Maja 6, 21, 54A, Wojska Polskiego 3, 32, Żabia 20, puste działki 250105369, 245867437, 250115299, 439567061.
