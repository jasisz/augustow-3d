"""Sides and backs of listed houses read off the municipal monument cards (gminna ewidencja zabytków, karty adresowe, Urząd
Miejski w Augustowie, 2025). A card describes every elevation axis by axis ("the north gable blind below, two windows in
the gable"); where Street View shows only the front, the card says how many openings the other walls have and where the
doors are. Their exact places and sizes are estimates spread evenly over the measured walls."""

BIP = "https://bip.um.augustow.pl/gminna-ewidencja-zabytkow/komunikaty_1/"
W = "#f1efe8"


def card(what, page, month="2025-09"):
    return {"name": f"Gminna ewidencja zabytków, karta adresowa (Urząd Miejski w Augustowie), 2025: {what}",
            "url": page if page.startswith("http") else BIP + page, "license": "public record; consulted as reference", "date": month, "status": "Observed"}


def row(sill, high, wide, *at, **more):
    return [dict(at_m=m, width_m=wide, sill_m=sill, height_m=high, frame=W, **more) for m in at]


def door(at, high=2.2, wide=1.0, steps=2):
    return dict(at_m=at, width_m=wide, sill_m=0, height_m=high, steps=steps, color="#5a4438", frame="#5a4438")


# way: (source, what the card says, facades in the town_house frame: metres from the left end of each wall seen from outside)
CARDS = {
    "245869186": (card("Wojska Polskiego 15", "dom-xixxx-w-wojska-polskiego-15--.html", "2025-06"),
                  "the north gable blind below with two windows in the gable, the south gable blind below with three; the back of five axes with a door in the middle",
                  dict(left=dict(openings=row(5.0, 1.0, .8, 4.8, 8.6)), right=dict(openings=row(5.0, 1.0, .8, 3.7, 6.7, 9.7)),
                       back=dict(openings=[*row(1.0, 1.4, 1.0, 1.6, 4.0, 8.8, 11.2), door(6.4)]))),
    "245867641": (card("Wojska Polskiego 24", "dom-xixxx-w-wojska-polskiego-24--.html"),
                  "the north gable plastered, two windows below and four in the gable, the outer ones small; the back plastered, of five axes with a door in the middle",
                  dict(right=dict(color="#b9b2a4", openings=[*row(1.15, 1.5, 1.0, 3.5, 8.5), *row(4.9, .6, .5, 2.9, 9.2), *row(4.7, 1.1, .8, 5.0, 7.1)]),
                       back=dict(color="#b9b2a4", openings=[*row(1.1, 1.4, 1.0, 1.5, 3.9, 8.6, 11.0), door(6.25)]))),
    "244868319": (card("Rynek Zygmunta Augusta 16", "https://bip.um.augustow.pl/resource/28477/RZA+16.pdf"),
                  "the east gable with a door below and one window in the gable, the west gable with one small window in the gable; the back of three storeys and five axes with a door in the middle",
                  dict(left=dict(openings=[door(6.45), *row(8.3, 1.0, .7, 6.45)]), right=dict(openings=row(8.7, .6, .5, 6.45)),
                       back=dict(openings=[*row(.9, 1.3, 1.0, 1.8, 4.8, 9.3, 12.3), door(7.05), *row(3.3, 1.3, 1.0, 1.8, 4.8, 7.05, 9.3, 12.3), *row(5.6, 1.2, 1.0, 1.8, 4.8, 7.05, 9.3, 12.3)]))),
    "244868318": (card("Rynek Zygmunta Augusta 13", "dom-xixxx-w-rynek-zygmunta-augusta-13--.html"),
                  "the east wall on ulica Wojska Polskiego uneven: three windows on each storey, two in the gable",
                  dict(left=dict(openings=[*row(1.0, 1.6, 1.1, 2.5, 5.5, 10.5), *row(4.6, 1.5, 1.1, 2.5, 5.5, 10.5), *row(8.6, 1.1, .8, 5.5, 9.0)]))),
}


def apply(entries):
    """Lay the walls the cards describe over the guessed ones; returns how many houses changed."""
    n = 0
    for e in entries:
        got = CARDS.get(e["target"].rsplit("-", 1)[-1])
        if not got or e["recipe"] != "town_house":
            continue
        source, what, facades = got
        p = e["params"]
        p["facades"] = dict(p.get("facades") or {}) | {side: dict(plain=True) | v for side, v in facades.items()}
        p["blank"] = [b for b in p.get("blank") or [] if b not in facades]
        e["evidence"] += f" After the municipal monument card of 2025: {what}; their exact places are estimates."
        e["sources"] = [*e["sources"], source]
        n += 1
    return n
