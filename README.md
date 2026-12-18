# Augustów 3D

Trójwymiarowy, klikalny model Augustowa w przeglądarce: ulice, Netta i Kanał Augustowski, teren i wysokości budynków
z pomiarów lotniczych oraz ręcznie opracowane zabytki (bazylika, kamienice przy Rynku i ul. 3 Maja, Stara Poczta,
Dom Turka po przebudowie, restauracja Albatros i kolejne).

**Zobacz:** https://augustow-3d.jasisz.workers.dev/ (wersja robocza, w budowie)

Projekt jest w budowie. Obecny zasięg to śródmieście, port, Zarzecze, Lipowiec i Borki z dworcem (ok. 14 km², 4832 budynki); docelowo całe miasto.

## Co jest w repozytorium

| Folder | Zawartość |
|---|---|
| `Tyaicoon/` | Silnik [Tyaicoon](https://github.com/shalenchanka/Tyaicoon) (GPL-3.0) w wersji z commita `721dc5d`, ze zmianami opisanymi niżej |
| `augustow-study/` | Dane Augustowa: zasięg, opisy budynków, źródła, lista zabytków i kolejka prac, narzędzia pomiarowe |

Zmiany względem oryginalnego silnika (wszystkie w `Tyaicoon/harness/`):
- `landmark_church.py` — nowy przepis `cross_church` (kościół z transeptem, wieżami i otwartym portykiem),
- `landmark_townhouse.py` — nowy przepis `town_house` (kamienice: elewacje, szczyty, balkony, ścięte i zaokrąglone narożniki),
- `landmark_generic.py` — rejestracja obu przepisów,
- `architecture.py` — ścieżki z mapy kończą się przy schodach modelu,
- `osm_footprints.py`, `building_fabric.py` — typ zabudowy (rodzina, dach, kolory) z pomiarów przez `building_overrides`,
- `engine.py` — opcjonalny prefiks adresu strony (`TYAICOON_BASE`) dla hostingu w podkatalogu.

## Jak zbudować lokalnie

Wymagania jak w `Tyaicoon/README.md` (Python, Node). Potem:

```sh
cd Tyaicoon
./city build ../augustow-study/area.json --tiles
./city play ../augustow-study/area.json --port 8137
```

Zbudowana strona nie jest w repozytorium. Paczka i wdrożenie na Cloudflare (statyczne pliki, `wrangler.jsonc`):

```sh
TYAICOON_BASE=/ ./Tyaicoon/city package augustow-rynek-tiles --engine --out "$PWD/site"
npx wrangler deploy
```

Surowe siatki wysokościowe GUGiK (ok. 5 GB) i wycinek mapy regionu nie są w repozytorium; `augustow-study/tools/`
zawiera skrypty, które z nich korzystają, a wyniki pomiarów (teren, wysokości budynków) są zapisane w `augustow-study/`.

## Źródła i licencje

- Mapa: © autorzy [OpenStreetMap](https://www.openstreetmap.org/copyright), ODbL 1.0.
- Teren i wysokości: GUGiK, numeryczny model terenu i pokrycia terenu (skaning laserowy 2025), dane PZGiK udostępniane
  bezpłatnie do dowolnego wykorzystania.
- Wygląd zabytków: odczytany ze zdjęć z Wikimedia Commons (autorzy i licencje przy każdym budynku w
  `augustow-study/architecture.json`); zdjęcia nie są częścią repozytorium. Dom Turka po przebudowie opracowano na
  podstawie publikacji prasowych, które służyły wyłącznie jako materiał poglądowy.
- Silnik: Tyaicoon, GPL-3.0 (`Tyaicoon/LICENSE`). Zmiany w silniku i narzędzia w tym repozytorium są udostępnione na tej samej licencji.
- Lista zabytków: rejestr i gminna ewidencja zabytków oraz Wikipedia; źródła w `augustow-study/heritage/list.json`.

Pozycje okien, kolory i detale są odczytane ze zdjęć i miejscami szacunkowe; model nie jest dokumentacją pomiarową.

Autor: Szymon Teżewski. Modelowanie wspomagane przez Claude i Codex.
