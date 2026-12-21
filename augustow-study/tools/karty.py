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


# way: (source, what the card says, facades in the town_house frame: metres from the left end of each wall seen from outside;
# add=True keeps the wall as it is and only adds the openings)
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
    "244869341": (card("Rynek Zygmunta Augusta 2", "https://bip.um.augustow.pl/resource/28424/RZA+2.pdf"),
                  "the back of three axes, annexes before the outer two and windows in the middle one on both floors; the north wall blind",
                  dict(back=dict(openings=[*row(1.0, 1.6, 1.1, 3.85), *row(4.9, 1.8, 1.1, 3.85)]))),
    "244869344": (card("Rynek Zygmunta Augusta 3 (poczta)", "https://bip.um.augustow.pl/resource/28425/RZA+3.pdf"),
                  "the back of three storeys over the lower yard, seven axes of windows; two annexes before it, a one-storey one five axes wide and a narrow two-storey one",
                  dict(back=dict(openings=[*row(1.0, 1.5, 1.1, *[round(17.6 * (k + .5) / 7, 2) for k in range(7)]), *row(4.0, 1.5, 1.1, *[round(17.6 * (k + .5) / 7, 2) for k in range(7)]),
                                           *row(7.0, 1.4, 1.1, *[round(17.6 * (k + .5) / 7, 2) for k in range(7)])]))),
    "244869343": (card("Rynek Zygmunta Augusta 4", "https://bip.um.augustow.pl/resource/28426/RZA+4.pdf"),
                  "the back of three storeys and four axes: the staircase in a shallow bay of the second axis lit between the floors, a gateway in the fourth",
                  dict(back=dict(openings=[*row(1.0, 1.5, 1.0, .9, 4.5), *row(4.1, 1.5, 1.0, .9, 4.5, 6.3), *row(7.2, 1.4, 1.0, .9, 4.5, 6.3),
                                           *row(2.6, 1.3, .9, 2.7), *row(5.7, 1.3, .9, 2.7), dict(at_m=6.3, width_m=2.6, sill_m=0, height_m=3.0, color="#4a3a30", frame="#4a3a30")]))),
    "244870156": (card("Rynek Zygmunta Augusta 8", "https://bip.um.augustow.pl/resource/28428/RZA+8.pdf"),
                  "the north gable of three axes on both floors with a door in the axis next to the square and one window in the gable; the back of five axes with a door in a narrow bay at its north end and an annex at its south end",
                  dict(left=dict(color="#a39b8d", openings=[*row(1.4, 2.2, 1.2, 2.3, 7.0), door(11.7, 2.6, 1.2, 3), *row(5.1, 2.0, 1.2, 2.3, 7.0, 11.7), *row(9.0, 1.0, .7, 7.0)]),
                       back=dict(openings=[*row(1.4, 2.0, 1.1, 4.0, 6.7, 9.4), door(12.06, 2.5, 1.1, 2), *row(5.1, 2.0, 1.1, 1.34, 4.0, 6.7, 9.4, 12.06)]))),
    "241440043": (card("Rynek Zygmunta Augusta 21", "https://bip.um.augustow.pl/resource/28480/RZA+21.pdf"),
                  "the south gable with a door below and two windows in the gable; the north gable against the neighbour",
                  dict(left=dict(color="#a3947f", openings=[door(27.7, 2.3, 1.0, 2), *row(5.5, 1.1, .8, 26.4, 29.0)]))),
    "289952370": (card("Kolejowa 11", "https://bip.um.augustow.pl/resource/28183/Kolejowa+11+skan+karty.pdf"),
                  "the back of four axes with a door under a little roof in the second; both gable ends blind below, a small window in the eastern gable, a little door in the western",
                  dict(back=dict(openings=[*row(1.0, 1.3, .9, 1.9, 9.6, 13.4), door(5.7, 2.1, .95, 2)]),
                       left=dict(openings=row(4.15, .6, .55, 4.4)), right=dict(openings=[dict(at_m=4.4, width_m=.6, sill_m=3.9, height_m=1.0, color="#6b4a32", frame="#6b4a32")]))),
    "440039887": (card("Jeziorna 29", "https://bip.um.augustow.pl/resource/28182/Jeziorna+29+skan+karty+.pdf"),
                  "the east side of four windows, the west side towards ulica Lipowa of three axes with a door on steps in the middle, the south side of three axes with a porch in the middle",
                  dict(left=dict(openings=row(1.0, 1.3, 1.0, 1.9, 5.6, 9.4, 13.2)), right=dict(openings=[*row(1.0, 1.3, 1.0, 3.8, 11.3), door(7.55, 2.2, 1.0, 3)]),
                       back=dict(openings=[*row(1.0, 1.3, 1.0, 2.4, 11.8), door(7.1, 2.2, 1.0, 2)]))),
    "440039700": (card("Robotnicza 5", "https://bip.um.augustow.pl/resource/28423/Robotnicza+5.pdf"),
                  "the south side of four axes, the north of three, the back of five, all windows",
                  dict(left=dict(openings=row(1.0, 1.4, 1.1, 2.0, 5.8, 9.6, 13.4)), right=dict(openings=row(1.0, 1.4, 1.1, 2.6, 7.7, 12.8)),
                       back=dict(openings=row(1.0, 1.4, 1.1, 1.9, 5.7, 9.55, 13.4, 17.2)))),
    "198310970": (card("al. Wyszyńskiego 4 (dawne koszary)", "https://bip.um.augustow.pl/resource/29545/aleja+kard+wyszy%C5%84skiego+4.pdf"),
                  "both gables blind on both storeys with two windows in each gable; the back of eleven axes, symmetrical, the door in a shallow middle bay",
                  dict(left=dict(openings=row(9.45, .8, .6, 6.3, 9.8)), right=dict(openings=row(9.45, .8, .6, 6.3, 9.8)),
                       back=dict(openings=[*row(1.2, 1.7, 1.1, *[round(28.2 * (k + .5) / 11, 2) for k in range(11) if k != 5]), door(14.1, 2.6, 1.3, 2),
                                           *row(5.4, 1.7, 1.1, *[round(28.2 * (k + .5) / 11, 2) for k in range(11)])]))),
    "245162694": (card("3 Maja 16 (Dom Turka)", "https://bip.um.augustow.pl/resource/28208/DomTurka.pdf"),
                  "the front of six axes with the door in the fourth and a balcony over it and the east side of seven axes with doors at both ends agree with the model; "
                  "the plastered gable of the main block towards the east has two narrow windows and above them two small round windows",
                  dict(left=dict(add=True, openings=[*row(9.6, 1.2, .6, 26.4, 28.4), *[dict(at_m=m, width_m=.5, sill_m=11.0, height_m=.5, frame=W, arched=True) for m in (26.9, 27.9)]]))),
    "244868322": (card("Rynek Zygmunta Augusta 15", "https://bip.um.augustow.pl/resource/28476/RZA+15.pdf"),
                  "the back towards the yard of three storeys and eleven axes, its eastern five axes set slightly back, doors on steps in the second, sixth and eighth "
                  "axes below; the western wall blind (the lowest storey and its doors are left out: the yard falls away there)",
                  dict(stacks=[dict(side="back", at_m=round(27.6 * (k + .5) / 11, 2), sill_m=s, height_m=1.6, width_m=1.15) for k in range(11) for s in (1.5, 4.9)])),
}


def apply(entries):
    """Lay the walls the cards describe over the guessed ones; returns how many houses changed."""
    n = 0
    for e in entries:
        got = CARDS.get(e["target"].rsplit("-", 1)[-1])
        if not got:
            continue
        source, what, facades = got
        p = e["params"]
        if e["recipe"] == "estate_block" and "stacks" in facades:        # a composed block takes the card's windows as stacks
            p["stacks"] = [s for s in p.get("stacks", []) if s["side"] not in facades.get("clear", ())] + facades["stacks"]
            e["evidence"] += f" After the municipal monument card of 2025: {what}; their exact places are estimates."
            e["sources"] = [*e["sources"], source]
            n += 1
            continue
        if e["recipe"] != "town_house":
            continue
        old = dict(p.get("facades") or {})
        p["facades"] = old | {side: (dict(old.get(side) or {}, openings=[*(old.get(side) or {}).get("openings", []), *v["openings"]]) if v.get("add")
                                     else dict(plain=True) | v) for side, v in facades.items()}
        for f in p["facades"].values():
            f.pop("add", None)
        p["blank"] = [b for b in p.get("blank") or [] if b not in facades]
        e["evidence"] += f" After the municipal monument card of 2025: {what}; their exact places are estimates."
        e["sources"] = [*e["sources"], source]
        n += 1
    return n
