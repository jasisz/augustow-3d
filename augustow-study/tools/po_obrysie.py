"""Roofs over a plan that is not a rectangle. The town house recipe lays a roof on the whole framing rectangle; at the
houses below the outline leaves a hollow in it, and the height model shows a yard, a terrace or a low annexe there and no
roof. Their roofs end at the outline (`on_walls`). Listed parts of the rectangle stay covered: a deep eave, a balcony.
Hollows were measured on a 0.2 m grid; one counts as open where, 0.75 m and more from the walls,
at least 60 percent of it lies more than 1.5 m under the eave. Only hollows deeper than 1.2 m: a shallower one is an eave."""

TODAY = {   # way: (roof part, True or the hollows that stay covered); then the height found in the open hollow, its area
    "229426003": (0, True),   # Dom z kolumienkami, ul. Portowa 1: eave 4.3, in the hollow 0.5, -0.3, -0.2, -0.1; 99.7 m2
    "439594708": (0, [[9.0, 12.8, 0.0, 23.8], [0.0, 0.4, 28.0, 63.0]]),   # Dom, ul. Zarzecze: eave 5.6, in the hollow 0.0; 98.8 m2
    "247402141": (0, True),   # Duży żółty budynek, ul. Kasztanowa 6: eave 10.2, in the hollow 1.3, 0.3, -0.3; 94.9 m2
    "244854919": (0, True),   # Długi dom drewniany z gankiem, ul. Nadrzeczna 29: eave 3.1, in the hollow -0.1, -0.2, 0.0, 0.1; 35.8 m2
    "246795311": (0, True),   # Dom, ul. Nadrzeczna 139: eave 6.2, in the hollow -0.0, 1.8, 1.8; 34.8 m2
    "250105375": (0, True),   # Dom wielorodzinny, ul. Zygmuntowska 11: eave 3.5, in the hollow -0.1, 0.1, 0.1; 34.2 m2
    "250080514": (0, True),   # Dom bliźniaczy, ul. Łazienna 11: eave 8.9, in the hollow -0.3; 33.6 m2
    "247162941": (0, True),   # Dom, ul. Stanisława Staszica 24: eave 8.7, in the hollow 3.2, 4.2, 5.0; 32.2 m2
    "245170407": (1, [[5.88, 18.88, 74.25, 80.25]]),   # Dom Turysty (Zajazd Hetman), ul. Sportowa 1: eave 6.9, in the hollow 1.0; 31.2 m2
    "246793166": (0, [[0.0, 1.8, 0.2, 1.4]]),   # Biały dom za żywopłotem, ul. Nadrzeczna 88: eave 5.4, in the hollow -0.2; 29.5 m2
    "1085122163": (0, [[7.4, 18.8, 1.0, 7.4], [14.8, 18.8, 10.0, 14.6]]),   # Dom, ul. Świerkowa 8: eave 3.4, in the hollow -0.1; 27.6 m2
    "252114473": (0, True),   # Dom w poziome pasy ochry i szarości, z loggiami, ul. Łąkowa 6: eave 7.2, in the hollow -0.2, -0.1; 26.3 m2
    "250081572": (0, True),   # Dom bliźniaczy, ul. Łazienna 33: eave 8.9, in the hollow -0.0, 2.3; 26.2 m2
    "247401272": (0, True),   # Dom, ul. Portowa 52: eave 6.4, in the hollow 2.1, -0.2; 24.5 m2
    "247162936": (0, True),   # Dom, ul. Stanisława Staszica 10: eave 8.6, in the hollow 0.8, 0.1, 6.1; 24.4 m2
    "250105364": (1, True),   # Dom, ul. Zygmuntowska 37: eave 3.6, in the hollow 0.0; 24 m2
    "245475059": (0, True),   # Dom drewniany, ul. Mostowa 20: eave 3.9, in the hollow 0.7; 23.5 m2
    "244856036": (0, True),   # Dom, ul. Nadrzeczna 132: eave 8.6, in the hollow 1.8, 1.2; 23.2 m2
    "247409687": (0, True),   # Dom w morelowych pasach z ganeczkiem i garażem, ul. Zarzecze 27a: eave 4.4, in the hollow -0.0, -0.1; 22.5 m2
    "246795341": (0, [[8.4, 9.2, 0.0, 4.4]]),   # Dom, ul. Nadrzeczna 98: eave 7.4, in the hollow -0.2; 22.3 m2
    "247401275": (0, True),   # Dom, ul. Portowa 54: eave 6.6, in the hollow 0.8, 0.2; 21.6 m2
    "439609685": (0, True),   # Dom, ul. Zygmuntowska 22A: eave 3.6, in the hollow 0.0, -0.2, -0.1; 21.4 m2
    "250091687": (0, True),   # Dom, ul. Kościuszki 41: eave 8.9, in the hollow -0.1, -0.1; 20.8 m2
    "250091724": (0, True),   # Dom, ul. Kościuszki 39: eave 8.9, in the hollow -0.1, -0.1; 20 m2
    "247401274": (0, [[0.0, 1.2, 10.4, 13.4]]),   # Dom, ul. Portowa 56: eave 6.8, in the hollow 2.6; 19.8 m2
    "250088276": (0, [[8.0, 9.2, 0.0, 3.0]]),   # Dom w budowie, ul. Kościuszki 10: eave 6.9, in the hollow -0.4; 19.5 m2
    "245272575": (0, True),   # Dawne koszary z żółtej cegły, ul. 1 Pułku Ułanów Krechowieckich 11: eave 8, in the hollow 0.1; 19.4 m2
    "245870128": (0, True),   # Dom ze sklepem, ul. Wojska Polskiego 9: eave 4.7, in the hollow -0.4, -0.4; 19.3 m2
    "245848015": (0, [[0.0, 3.8, 0.0, 0.4]]),   # Narożny dom z wieżyczką, ul. Wojska Polskiego 40D: eave 7.3, in the hollow 1.0; 18.8 m2
    "244856011": (0, True),   # Dom, ul. Nadrzeczna 130: eave 7, in the hollow 4.4, 4.4; 18.5 m2
    "250085196": (0, True),   # Dom bliźniaczy, ul. Łazienna 43: eave 8.9, in the hollow 5.2, 5.3; 18.4 m2
    "245946815": (0, True),   # Dom drewniany, ul. Rybacka 4: eave 3.4, in the hollow -0.0, 0.0, 0.1; 18.3 m2
    "439567158": (0, True),   # Żółty dom pod brązową blachą, ul. Wojska Polskiego 65b: eave 5.9, in the hollow 0.3, -0.1; 17.9 m2
    "247403336": (0, [[4.8, 8.0, 0.0, 0.6]]),   # Dom, ul. Kasztanowa: eave 6.01, in the hollow 1.0, 0.5; 17.7 m2
    "250085202": (0, True),   # Dom bliźniaczy, ul. Łazienna 59: eave 8.9, in the hollow 3.7, 2.1; 17.5 m2
    "247162216": (0, [[6.4, 8.4, 0.0, 2.2]]),   # Kremowy dom w deskach pod czerwoną blachą, ul. Żywiczna 9: eave 3.4, in the hollow -0.3, -0.0; 17.4 m2
    "247162213": (0, True),   # Żółty dom z ochrowym gzymsem, ul. Żywiczna 5: eave 7.6, in the hollow 0.4, 0.3; 17.3 m2
    "245272595": (0, True),   # Kostka w dwóch połówkach z długim balkonem i szklaną nadbudówką, ul. Zacisze 3: eave 8.5, in the hollow -0.0, -0.1, 1.4, 0.0; 17.2 m2
    "247404174": (0, True),   # Dom, ul. Partyzantów 34: eave 6.9, in the hollow 0.1, -0.3; 16.9 m2
    "250081605": (0, True),   # Dom bliźniaczy, ul. Łazienna 31: eave 8.9, in the hollow -0.0; 16.8 m2
    "250081599": (0, True),   # Dom, ul. Łazienna 48: eave 8.9, in the hollow 2.7; 16.6 m2
    "250080509": (0, True),   # Dom bliźniaczy, ul. Łazienna 15: eave 8.9, in the hollow 3.6, 0.9; 16.2 m2
    "245272621": (0, True),   # Dawne koszary z żółtej cegły, ul. 1 Pułku Ułanów Krechowieckich 5: eave 8, in the hollow -0.3; 16 m2
    "439567147": (0, True),   # Dom z obramieniami, ul. Łanowa 4: eave 7, in the hollow 0.5, -0.0; 15.8 m2
    "250091722": (0, True),   # Dom bliźniaczy, ul. Kościuszki 46: eave 8.9, in the hollow 4.4; 15.4 m2
    "250080508": (0, True),   # Dom bliźniaczy, ul. Łazienna 17: eave 8.9, in the hollow 6.1, -0.1; 15.3 m2
    "246273162": (0, True),   # Dom, ul. Wybickiego 17: eave 6.3, in the hollow -0.0, 2.5, -0.0; 15.3 m2
    "250105382": (0, True),   # Dom, ul. Zygmuntowska 55: eave 4, in the hollow -0.3; 15.2 m2
    "247162197": (0, True),   # Beżowy dom z drewnianym balkonem na słupach pod okapem, ul. Żywiczna 7: eave 7.6, in the hollow 1.2, -0.0; 15.2 m2
    "439567046": (0, True),   # Kremowy dom z ceglanymi pilastrami, ul. Wojska Polskiego 65C: eave 5.7, in the hollow 0.6, 2.9, 2.9; 15.1 m2
    "250081589": (0, True),   # Dom z oszklonym gankiem, ul. Kwaśna 8: eave 6.4, in the hollow 1.6, 0.7, 3.5; 15.1 m2
    "250091711": (0, True),   # Dom bliźniaczy, ul. Kościuszki 42: eave 8.9, in the hollow 0.9; 15 m2
    "250091718": (0, True),   # Dom drewniany, ul. Kościuszki 32: eave 3, in the hollow -0.5, -0.4; 14.6 m2
    "247409700": (0, True),   # Dom, ul. Zarzecze 13: eave 6.8, in the hollow 3.0; 14.6 m2
    "439564829": (0, True),   # Niski dom za świerkami od Storczykowej, ul. Pełnikowa 2: eave 4.4, in the hollow -0.1; 14.6 m2
    "248212766": (0, True),   # Dom, ul. Raginisa 3: eave 8.6, in the hollow 2.2; 14.4 m2
    "244854922": (0, True),   # Dom w czerwonych deskach, ul. Nadrzeczna 47: eave 3.3, in the hollow 0.0, -0.0; 14.4 m2
    "237779771": (0, True),   # Dom drewniany za bzami, ul. Wybickiego 26: eave 3, in the hollow -0.3; 14.4 m2
    "439567167": (0, True),   # Różowy dom z balkonem, ul. Łanowa 6: eave 6.8, in the hollow 0.1, 0.3; 14.4 m2
    "245948028": (0, True),   # Dom, ul. Rybacka 18A: eave 7.6, in the hollow -0.1; 14.3 m2
    "250087447": (0, True),   # Dom drewniany, ul. Łazienna 94: eave 3, in the hollow 0.1; 14.2 m2
    "250091690": (0, True),   # Dom bliźniaczy, ul. Kościuszki 44: eave 8.9, in the hollow -0.1; 14.1 m2
    "244850495": (0, [[11.2, 13.2, 0.0, 2.0]]),   # Dom pod szarym dachem, ul. Nadrzeczna 11: eave 3.4, in the hollow -0.0, 0.4; 14 m2
    "247162938": (1, True),   # Długi niski budynek: część z gołych bloczków, część w szarym tynku, ul. Staszica 7: eave 3, in the hollow 0.2; 14 m2
    "245475056": (0, True),   # Kamienica, ul. Mostowa 15 (róg): eave 8.7, in the hollow 4.4; 13.9 m2
    "439564679": (0, True),   # Dom, ul. Juliusza Słowackiego 3: eave 8.9, in the hollow 0.8; 13.8 m2
    "247162205": (0, True),   # Biały dom szczytem do ulicy z dwoma balkonami, ul. Żywiczna 3: eave 8.2, in the hollow -0.2; 13.6 m2
    "244854900": (0, [[9.6, 13.6, 2.6, 12.0]]),   # Dom ze sklepem, ul. Nadrzeczna 78: eave 4, in the hollow 0.1; 13.5 m2
    "252114470": (0, [[5.2, 9.0, 0.0, 0.4]]),   # Beżowy dom z balkonami nad wejściem, ul. Łąkowa 4: eave 8.6, in the hollow 3.6, 0.1; 13.5 m2
    "246795338": (0, True),   # Domek pod grafitową blachą, ul. Nadrzeczna 121: eave 2.9, in the hollow -0.1; 13.4 m2
    "244854898": (0, True),   # Biały dom z brązowymi oknami i wykuszem na poddaszu, ul. Nadrzeczna 49: eave 6, in the hollow 3.3, 3.7, 1.2; 13 m2
    "250085199": (0, True),   # Dom bliźniaczy, ul. Łazienna 47: eave 8.9, in the hollow -0.0; 12.9 m2
    "244854882": (0, True),   # Zielony domek w ogrodzie, ul. Nadrzeczna 62: eave 2.7, in the hollow -0.2; 12.9 m2
    "248213773": (0, True),   # Dom, ul. Raginisa 22: eave 5.6, in the hollow 3.2; 12.8 m2
    "246795318": (0, [[0.0, 2.6, 0.0, 9.2]]),   # Willa nad jeziorem, ul. Nadrzeczna 141: eave 7, in the hollow 3.6, 2.7; 12.8 m2
    "250080512": (0, True),   # Dom bliźniaczy, ul. Łazienna 13: eave 8.9, in the hollow 6.9, 0.1; 12.7 m2
    "252113649": (0, True),   # Dom, ul. Wiejska 23: eave 8, in the hollow 3.8; 12.7 m2
    "247163052": (0, True),   # Dom z klinkierowym parterem i długim balkonem, ul. Staszica 42: eave 6.6, in the hollow 3.6, -0.4; 12.6 m2
    "250091726": (0, True),   # Dom, ul. Kościuszki 25: eave 6.6, in the hollow 1.8, 2.4, -0.0; 12.3 m2
    "248212759": (0, True),   # Dom bliźniaczy, ul. Raginisa 5: eave 8.9, in the hollow 1.5; 12.3 m2
    "250115279": (0, True),   # Dom drewniany, ul. Zygmuntowska 40: eave 3.3, in the hollow -0.3, -0.3; 12.2 m2
    "250080256": (0, True),   # Dom bliźniaczy, ul. Łazienna 18: eave 8.9, in the hollow 6.7, 3.1; 12.2 m2
    "250085203": (0, True),   # Dom bliźniaczy, ul. Łazienna 49: eave 8.9, in the hollow 0.0; 12.2 m2
    "250081590": (0, True),   # Dom, ul. Kwaśna 4: eave 3.6, in the hollow 0.1, 0.1; 12.2 m2
    "440039946": (0, True),   # Dom, ul. Klubowa 6: eave 7, in the hollow 0.9; 12.2 m2
    "440237615": (0, True),   # Czerwony drewniany dom, ul. Jasna: eave 3, in the hollow 0.2, 1.2; 12.1 m2
    "252115474": (0, True),   # Morelowa kostka z garażem i schodami, ul. Łąkowa 13: eave 10, in the hollow -0.1, -0.2; 12.1 m2
    "250105374": (0, True),   # Dom, ul. Zygmuntowska 27: eave 3.5, in the hollow -0.2; 12 m2
    "250086960": (0, True),   # Dom bliźniaczy, ul. Łazienna 92: eave 8.9, in the hollow 1.9, 0.9; 11.9 m2
    "440237383": (0, True),   # Beżowy dom trzykondygnacyjny pod niskim dachem, ul. Jasna: eave 9.4, in the hollow 1.7, 0.4; 11.9 m2
    "250091707": (0, True),   # Dom, ul. Kościuszki 22: eave 7.6, in the hollow 1.9; 11.8 m2
    "440039932": (0, True),   # Dom, ul. Klubowa 3: eave 7.5, in the hollow 0.3; 11.8 m2
    "439594738": (2, True),   # Dom, ul. Portowa: eave 5.6, in the hollow -0.5; 10.7 m2
    "440039919": (0, True),   # Dom, ul. Tartaczna 15: eave 5.9, in the hollow 1.2, 2.6; 11.4 m2
    "250100620": (0, True),   # Dom z balkonem na słupach, ul. Kwaśna 41: eave 3.4, in the hollow -0.3, -0.1; 11.2 m2
    "440236912": (0, True),   # Drewutnia pod czerwoną blachą, ul. Agrestowa 8: eave 2.5, in the hollow 0.0; 11.2 m2
    "250105387": (0, True),   # Dom drewniany, ul. Zygmuntowska 4: eave 3.15, in the hollow 0.3, 0.4; 11 m2
    "252115460": (0, [[4.6, 9.2, 0.0, 1.0]]),   # Kremowy dom z czerwonymi obramieniami, ul. Łąkowa 5: eave 8.4, in the hollow 3.8; 10.7 m2
    "250080279": (0, True),   # Dom bliźniaczy, ul. Łazienna 20: eave 8.9, in the hollow 3.1, 1.2; 10.6 m2
    "245481817": (0, True),   # Dom, ul. Nadrzeczna 17: eave 7, in the hollow 2.9; 10.4 m2
    "439564887": (0, True),   # Zielony dom z naczółkiem i lukarną, ul. Wojska Polskiego 55: eave 3.6, in the hollow 1.8; 10.4 m2
    "440236311": (1, [[3.4, 9.8, 9.6, 10.2], [9.6, 13.8, 15.2, 15.4]]),   # Ochrowy drewniany dom w dwóch skrzydłach pod czerwoną blachą, ul. Jasna: eave 3, in the hollow 0.4; 10.3 m2
    "244854928": (0, True),   # Dom drewniany, ul. Nadrzeczna 12: eave 3.2, in the hollow 0.1, 0.0; 10.1 m2
    "244854892": (0, True),   # Dom, ul. Nadrzeczna 51: eave 6.6, in the hollow 0.2, 4.6; 10.1 m2
    "439567157": (0, True),   # Szary dom z balkonem w romby, ul. Wojska Polskiego 67: eave 6.9, in the hollow 0.3, -0.0; 10.1 m2
    "246786559": (0, [[3.6, 9.6, 10.4, 10.8]]),   # Dom bliźniaczy z ceglanym gankiem pod blachą, ul. Nadrzeczna 69: eave 3.8, in the hollow 0.4, -0.2; 10 m2
    "245163299": (0, True),   # Szałwiowy dom z balkonem pod szklanym daszkiem, ul. 3 Maja 54: eave 7.6, in the hollow 0.3, 2.7; 9.9 m2
    "245772040": (0, True),   # Biblioteka i Muzeum Ziemi Augustowskiej, ul. Hoża 7: eave 10.2, in the hollow 5.5; 9.8 m2
    "439567028": (0, [[0.0, 1.0, 10.2, 11.6]]),   # Kremowy dom z ceglanymi lizenami, ul. Wojska Polskiego 55B: eave 6.4, in the hollow 1.6, 4.8; 9.7 m2
    "250080249": (0, True),   # Dom bliźniaczy, ul. Łazienna 22: eave 8.9, in the hollow 6.3; 9.6 m2
    "250086955": (0, [[0.0, 2.2, 8.8, 12.0]]),   # Dom bliźniaczy, ul. Łazienna 86: eave 8.9, in the hollow 0.8; 9.6 m2
    "250091713": (0, True),   # Dom, ul. Kościuszki 31a: eave 6.8, in the hollow 0.9; 9.6 m2
    "247402136": (0, True),   # Biały dom za tujami, ul. Kasztanowa 27a: eave 6.9, in the hollow -0.3; 9.6 m2
    "440039735": (0, True),   # Dom tartaku z około 1917 roku, ul. Robotnicza: eave 3.6, in the hollow -0.0, 0.9; 9.6 m2
    "248213772": (0, True),   # Dom z gankiem i pracownią, ul. Raginisa 24: eave 5.6, in the hollow 3.5; 9.4 m2
    "250088279": (0, True),   # Dom, ul. Kościuszki 14: eave 7.6, in the hollow 2.7, 0.1; 9.3 m2
    "250081586": (0, True),   # Dom bliźniaczy, ul. Łazienna 29: eave 8.9, in the hollow 2.6; 9.2 m2
    "252114475": (0, [[0.0, 4.6, 0.0, 1.0]]),   # Łososiowy dom z balkonami w podcięciu, ul. Łąkowa 1: eave 9.4, in the hollow 7.9; 9.2 m2
    "440237622": (0, True),   # Biały dom pod brązową dachówką z ganekiem w szczycie, ul. Jasna: eave 3.3, in the hollow 1.6; 9.2 m2
    "248212761": (0, True),   # Dom bliźniaczy, ul. Raginisa 11: eave 8.9, in the hollow 5.4; 9 m2
    "439567030": (0, [[0.0, 3.2, 0.0, 1.2], [6.4, 9.2, 0.0, 1.2]]),   # Stary domek szczytem do ulicy, ul. Wojska Polskiego 71: eave 3, in the hollow 0.5; 9 m2
    "247156416": (0, True),   # Dom, ul. Żeglarska 12: eave 3.7, in the hollow 0.8, 1.3; 8.9 m2
    "250085197": (0, True),   # Dom bliźniaczy, ul. Łazienna 55: eave 8.3, in the hollow 2.1, 3.1; 8.7 m2
    "247401263": (0, True),   # Dom, ul. Portowa 50: eave 6.3, in the hollow -0.1; 8.6 m2
    "245877212": (0, True),   # Dom, ul. 3 Maja 55: eave 8.3, in the hollow -0.6; 8.4 m2
    "250088278": (0, [[0.0, 1.0, 0.0, 4.2], [8.0, 9.8, 7.2, 9.4], [0.0, 1.0, 7.8, 9.4]]),   # Dom drewniany, ul. Kościuszki 16: eave 2.9, in the hollow 0.2; 8.4 m2
    "250091710": (0, True),   # Dom bliźniaczy, ul. Kościuszki 48: eave 8.9, in the hollow 0.0; 8.4 m2
    "247401196": (0, True),   # Dom, ul. Portowa 4: eave 5.8, in the hollow -0.1; 8.4 m2
    "247406578": (0, [[7.4, 14.2, 0.0, 10.2]]),   # Stary drewniany dom z przeszkloną werandą, ul. Zacisze 8a: eave 2.6, in the hollow 0.3; 8.4 m2
    "250081577": (0, True),   # Dom bliźniaczy, ul. Łazienna 58: eave 8.9, in the hollow -0.0; 8.3 m2
    "244223884": (0, True),   # Dom, ul. Garncarska 9: eave 9, in the hollow 2.2; 8.3 m2
    "439567122": (0, True),   # Biurowiec z przeszklonym narożnikiem, ul. Wojska Polskiego 69: eave 8.9, in the hollow 5.3; 8.3 m2
    "247403645": (0, True),   # Dom, ul. Partyzantów 6a: eave 7.3, in the hollow 3.8; 8.2 m2
    "246795849": (0, True),   # Dom, ul. Nad Nettą 14: eave 8.3, in the hollow -0.0; 8.2 m2
    "246786558": (0, [[0.0, 5.6, 10.0, 10.4]]),   # Dom bliźniaczy pod brązowym dachem, ul. Nadrzeczna 67: eave 3.6, in the hollow 0.4, 0.1; 8.1 m2
    "244854910": (0, True),   # Dom z drewnianą facjatą, ul. Nadrzeczna 15: eave 6.9, in the hollow 4.9; 8 m2
    "247401273": (0, True),   # Dom ze słonecznym dachem, ul. Portowa 44: eave 7.6, in the hollow 3.0; 8 m2
    "247399583": (0, True),   # Dom, ul. Marii Konopnickiej 3a: eave 8.4, in the hollow 4.0; 8 m2
    "247401206": (0, True),   # Dom, ul. Portowa 40: eave 6, in the hollow 1.2; 7.9 m2
    "247405250": (0, True),   # Dom, ul. Partyzantów 7: eave 6.8, in the hollow 0.9; 7.9 m2
    "1135268084": (0, [[6.2, 8.6, 0.0, 2.0]]),   # Biała kostka z wnęką wejścia, ul. Kopernika 12: eave 6.3, in the hollow 3.4; 7.9 m2
    "252117690": (1, True),   # Biały dom pod czerwoną dachówką z tarasem na skrzydle, ul. Agrestowa 2: eave 8.6, in the hollow -0.1, 0.1; 7.9 m2
    "250086543": (0, True),   # Dom bliźniaczy, ul. Łazienna 62: eave 8.9, in the hollow -0.1; 7.8 m2
    "250081580": (0, True),   # Dom, ul. Kwaśna 10: eave 8.5, in the hollow -0.1, 2.7; 7.8 m2
    "247401198": (0, True),   # Dom, ul. Portowa 34: eave 6.2, in the hollow 3.3; 7.8 m2
    "247397622": (0, True),   # Dom, ul. Armii Krajowej 28: eave 5.6, in the hollow -0.0; 7.8 m2
    "248213782": (0, True),   # Dom bliźniaczy, ul. Raginisa 4: eave 8.9, in the hollow 7.2; 7.7 m2
    "248213790": (0, True),   # Dom bliźniaczy, ul. Raginisa 2: eave 8.9, in the hollow 2.8; 7.7 m2
    "244856016": (0, True),   # Dom, ul. Nadrzeczna 122: eave 7, in the hollow 1.2; 7.6 m2
    "246795313": (0, True),   # Domek z oszkloną werandą, ul. Nadrzeczna 131: eave 3.2, in the hollow 0.1; 7.6 m2
    "244854880": (0, True),   # Dom z balkonem w dachu, ul. Nadrzeczna 84: eave 4.1, in the hollow -0.0; 7.5 m2
    "244854874": (0, True),   # Dom z deskowanymi facjatkami, ul. Nadrzeczna 32: eave 3.1, in the hollow -0.2; 7.4 m2
    "439609687": (0, [[1.6, 1.8, 0.0, 8.0]]),   # Kremowy dom z balkonem na narożniku w ogrodzie, ul. Słoneczna: eave 6.75, in the hollow 2.8; 7.2 m2
    "250081573": (0, True),   # Dom bliźniaczy, ul. Łazienna 42: eave 8.9, in the hollow 4.3; 7 m2
    "246780851": (0, True),   # Dom w ogrodzie, ul. Nadrzeczna 41: eave 5.6, in the hollow 0.2; 7 m2
    "439567143": (0, True),   # Dom z balkonami, ul. Łanowa 1: eave 8.2, in the hollow 5.5, -0.2; 7 m2
    "252115467": (0, [[0.6, 4.4, 0.0, 0.4], [10.2, 12.0, 0.0, 0.8]]),   # Miętowa kostka z balkonami jeden nad drugim, ul. Łąkowa 15: eave 6.9, in the hollow -0.1; 7 m2
    "247409679": (0, True),   # Dom, ul. Zarzecze 19: eave 7.6, in the hollow 0.1; 6.9 m2
    "246786562": (0, True),   # Dom bliźniaczy, ul. Nadrzeczna 59: eave 7.2, in the hollow 4.4; 6.8 m2
    "247410242": (0, True),   # Dom, ul. Zarzecze 6a: eave 8.6, in the hollow 0.6; 6.7 m2
    "439567152": (0, [[0.0, 4.2, 0.0, 1.0]]),   # Dom pod czerwonym dachem, ul. Łanowa 5: eave 6.6, in the hollow 0.2; 6.7 m2
    "250091721": (0, True),   # Dom, ul. Kościuszki 52: eave 7.4, in the hollow 5.5; 6.6 m2
    "246795843": (0, True),   # Dom, ul. Nad Nettą 3: eave 8.6, in the hollow 2.7; 6.6 m2
    "247162946": (0, [[1.4, 5.6, 0.0, 1.2]]),   # Dom, ul. Stanisława Staszica 22: eave 8.4, in the hollow 4.3; 6.5 m2
    "250091688": (0, True),   # Dom bliźniaczy, ul. Kościuszki 19: eave 7.7, in the hollow 2.3; 6.4 m2
    "247161230": (0, True),   # Żółty dom z drewnianymi balkonami na słupach, ul. Kręta 11: eave 6.2, in the hollow 4.4; 6.4 m2
    "250086538": (0, True),   # Dom bliźniaczy, ul. Łazienna 82: eave 8.9, in the hollow 4.3; 6.2 m2
    "250086541": (0, True),   # Dom bliźniaczy, ul. Łazienna 84: eave 8.9, in the hollow 0.2; 6.2 m2
    "439564869": (0, True),   # Niski dom w jasnym sidingu, ul. Wojska Polskiego 54C: eave 3, in the hollow 1.2; 6.1 m2
    "246795342": (0, [[0.0, 2.0, 9.4, 15.4]]),   # Stary dom za brzozą, ul. Nadrzeczna 133: eave 3.6, in the hollow 0.3; 5.9 m2
    "247405251": (0, [[9.4, 12.6, 7.6, 9.8]]),   # Łososiowy dom z szerokim szczytem i balkonem na schodach, ul. Szpitalna 6a: eave 5.9, in the hollow -0.3, 4.2; 5.9 m2
    "440050136": (0, True),   # Szarobrązowa połowa bliźniaka z balkonem, ul. Słowackiego 30: eave 8.1, in the hollow 3.5; 5.9 m2
    "250081603": (0, [[0.0, 1.8, 9.8, 11.8]]),   # Dom bliźniaczy, ul. Łazienna 41: eave 8.9, in the hollow 1.8; 5.8 m2
    "250100616": (0, [[5.0, 7.0, 0.0, 1.0]]),   # Dom w szeregu, ul. Kwaśna 33: eave 6.3, in the hollow 2.2; 5.8 m2
    "439610258": (0, True),   # Różowobeżowy dom z balkonem pod daszkiem, róg ul. Wiśniowej i al. Jana Pawła II: eave 9.35, in the hollow 2.4; 5.8 m2
    "250081602": (0, True),   # Dom bliźniaczy, ul. Łazienna 44: eave 8.9, in the hollow 1.8; 5.7 m2
    "247402138": (0, True),   # Kremowy bliźniak pod czerwoną dachówką, ul. Kasztanowa 1: eave 3.6, in the hollow -0.1; 5.7 m2
    "440042804": (0, True),   # Dom, ul. Tartaczna 10: eave 8.1, in the hollow 1.1; 5.7 m2
    "440042797": (0, [[4.8, 8.4, 10.8, 11.8]]),   # Dom, ul. Tartaczna 30a: eave 7, in the hollow 3.4; 5.6 m2
    "440236918": (0, True),   # Biały dom pod ciemnym dachem z oknem połaciowym, ul. Jasna: eave 3, in the hollow -0.1; 5.6 m2
    "245868353": (0, [[0.0, 1.2, 11.4, 13.4]]),   # Dom ze sklepami, ul. Wojska Polskiego 23: eave 8, in the hollow 4.1; 5.4 m2
    "250100615": (0, True),   # Dom w szeregu, ul. Kwaśna 35: eave 6.3, in the hollow 2.6; 5.4 m2
    "246795332": (0, True),   # Dom w grysie z pasami cegły, ul. Nadrzeczna 142: eave 7.4, in the hollow 2.8; 5.3 m2
    "439609772": (0, True),   # Stary drewniany dom w bladoniebieskich deskach z otwartym gankiem, ul. Rajgrodzka 87: eave 3, in the hollow -0.1; 5.3 m2
    "247163047": (0, True),   # Dom, ul. Stanisława Staszica 32: eave 9.2, in the hollow 1.0; 5 m2
    "250081601": (0, True),   # Dom bliźniaczy, ul. Łazienna 38: eave 8.9, in the hollow -0.0; 4.8 m2
    "250081570": (0, True),   # Dom bliźniaczy, ul. Łazienna 40: eave 8.9, in the hollow -0.2; 4.8 m2
    "247407867": (0, True),   # Wysoki biały dom z wejściem z boku, ul. Letniskowa 13b: eave 8, in the hollow -0.0; 4.7 m2
    "250081581": (0, True),   # Dom bliźniaczy, ul. Łazienna 39: eave 8.9, in the hollow 3.6; 4.5 m2
    "248212760": (0, True),   # Dom bliźniaczy, ul. Raginisa 7: eave 8.9, in the hollow 4.6; 4.3 m2
    "247409683": (0, [[9.7, 11.5, 0.0, 1.8]]),   # Dom z balkonem na drewnianych słupach, ul. Zarzecze 21: eave 4.6, in the hollow 0.2; 4.3 m2
    "440039927": (0, True),   # Dom, ul. Tartaczna 7: eave 7.1, in the hollow 3.5; 4.2 m2
    "440042800": (0, [[0.0, 0.8, 5.2, 12.6]]),   # Dom, ul. Tartaczna 12a: eave 7.5, in the hollow -0.5; 4.2 m2
    "244949359": (0, True),   # Dom, ul. 3 Maja 41: eave 9.86, in the hollow 7.2; 4.2 m2
    "247163049": (0, True),   # Szary dom z wysuniętym piętrem, ul. Staszica 40: eave 6.3, in the hollow 2.2; 3.8 m2
}
# Where the ridge was measured clearly off the middle of the framing rectangle, the roof spans the main body only: its front
# and back line, then what stands out of it: "high" under a cross gable up to that height at most, "low" under a flat roof at it.
WIDTHS = {   # width of the roof, metres along the front
    "244854919": (0, 13.2), "250105375": (0, 25.35), "250081572": (0, 12.5), "244856036": (0, 12.82), "250091687": (0, 10.5), "250091724": (0, 11),
    "245272575": (0, 28.05), "245870128": (0, 12.68), "250085202": (0, 10.3), "247162213": (0, 8.9), "250081605": (0, 11.1), "245272621": (0, 28),
    "250091722": (0, 8.6), "250080508": (0, 9.4), "247162197": (0, 8.7), "250091711": (0, 8.8), "250091718": (0, 10.51), "247409700": (0, 11.09),
    "244854922": (0, 11.07), "245948028": (0, 11.73), "250087447": (0, 9.06), "250091690": (0, 8.6), "250085199": (0, 9.2), "250080256": (0, 9.1),
    "250085203": (0, 9), "250081590": (0, 10.13), "440039946": (0, 8.9), "252115474": (0, 10.9), "250105374": (0, 11.97), "250086960": (0, 10),
    "250091707": (0, 9.2), "250100620": (0, 11.11), "250105387": (0, 14.3), "250080279": (0, 9.2), "245481817": (0, 9.56), "439564887": (0, 10.62),
    "244854928": (0, 10.3), "246786559": (0, 9.63), "245163299": (0, 13.8), "250080249": (0, 8.6), "250091713": (0, 8.91), "250088279": (0, 9.13),
    "250081586": (0, 10.8), "247401273": (0, 10.4), "247401206": (0, 9.54), "250086543": (0, 8.1), "244856016": (0, 9.27), "246795313": (0, 8.3),
    "440050136": (0, 8.4), "440236918": (0, 7.7), "247162216": (0, 8.4)}
DEEP = {
    "244854919": (1.2, 10.8, [('high', [5.84, 8.17, 0.0, 1.2], 3.4), ('high', [4.76, 6.87, 10.8, 13.0], 3.2)]),   # Nadrzeczna 29: ridge measured at 5.9 m from the front line, the middle of the rectangle 6.5
    "250105375": (0, 11.4, [('high', [18.27, 20.86, 11.4, 13.17], 2.8), ('high', [2.29, 5.0, 11.4, 13.17], 2.7)]),   # Zygmuntowska 11: ridge measured at 5.4 m from the front line, the middle of the rectangle 6.6
    "250081572": (0, 10.2, [('low', [0.1, 6.5, 10.2, 12.3], 5.5)]),   # Łazienna 33: ridge measured at 5.1 m from the front line, the middle of the rectangle 6.2
    "244856036": (0, 9.2, [('high', [0.0, 6.13, 9.2, 12.02], 8.3)]),   # Nadrzeczna 132: ridge measured at 4.4 m from the front line, the middle of the rectangle 6
    "250091687": (0, 11.4, [('low', [4.1, 10.5, 11.4, 15.7], 5.7)]),   # Kościuszki 41: ridge measured at 6 m from the front line, the middle of the rectangle 7
    "250091724": (0, 9.8, [('low', [4.5, 11.0, 9.8, 13.9], 2.4)]),   # Kościuszki 39: ridge measured at 4.7 m from the front line, the middle of the rectangle 6.5
    "245272575": (0, 12.6, [('high', [22.38, 28.0, 12.6, 13.8], 8.2), ('high', [0.0, 5.77, 12.6, 13.8], 8.2)]),   # 1 Pułku Ułanów Krechowieckich 11: ridge measured at 6.2 m from the front line, the middle of the rectangle 6.9
    "245870128": (0, 14.2, [('high', [4.92, 7.45, 14.2, 16.18], 5.8)]),   # Wojska Polskiego 9: ridge measured at 7.1 m from the front line, the middle of the rectangle 8.1
    "250085202": (0, 10.0, [('low', [4.2, 10.2, 10.0, 14.0], 5.3)]),   # Łazienna 59: ridge measured at 4.9 m from the front line, the middle of the rectangle 6.5
    "247162213": (0, 9.4, [('high', [0.1, 5.09, 9.4, 13.3], 7.3)]),   # Żywiczna 5: ridge measured at 5 m from the front line, the middle of the rectangle 6.7
    "250081605": (0, 8.6, [('high', [0.0, 4.72, 8.6, 12.5], 8.7)]),   # Łazienna 31: ridge measured at 3 m from the front line, the middle of the rectangle 5.8
    "245272621": (0, 13.4, [('high', [22.32, 27.91, 13.4, 14.5], 7.9), ('high', [0.0, 5.84, 13.4, 14.5], 7.8)]),   # 1 Pułku Ułanów Krechowieckich 5: ridge measured at 5.9 m from the front line, the middle of the rectangle 7.2
    "250091722": (0, 9.4, [('low', [0.1, 5.01, 9.4, 14.1], 4.9)]),   # Kościuszki 46: ridge measured at 4.5 m from the front line, the middle of the rectangle 7
    "250080508": (0, 8.4, [('high', [0.0, 8.08, 8.4, 11.2], 9.0), ('low', [0.0, 5.7, 11.2, 13.0], 5.3)]),   # Łazienna 17: ridge measured at 4.5 m from the front line, the middle of the rectangle 6.2
    "247162197": (0, 9.6, [('low', [0.0, 4.9, 9.6, 12.7], 5.3)]),   # Żywiczna 7: ridge measured at 5.2 m from the front line, the middle of the rectangle 6.3
    "250091711": (0, 9.6, [('high', [0.0, 5.13, 9.6, 14.0], 8.6)]),   # Kościuszki 42: ridge measured at 4.5 m from the front line, the middle of the rectangle 7
    "250091718": (0, 6.4, [('high', [2.02, 5.6, 6.4, 8.65], 4.8)]),   # Kościuszki 32: ridge measured at 3 m from the front line, the middle of the rectangle 4.3
    "247409700": (0, 10.2, [('low', [6.17, 10.71, 10.2, 12.8], 3.8)]),   # Zarzecze 13: ridge measured at 4.7 m from the front line, the middle of the rectangle 6.4
    "244854922": (2, 9.34, [('low', [3.89, 7.24, 0.0, 2.0], 0)]),   # (round 59: Street View shows a straight front, the step of the outline is open ground) Nadrzeczna 47: ridge measured at 5.8 m from the front line, the middle of the rectangle 4.7
    "245948028": (0, 12.4, [('high', [4.47, 11.73, 12.4, 15.85], 8.6)]),   # Rybacka 18A: ridge measured at 5.5 m from the front line, the middle of the rectangle 7.9
    "250087447": (2.18, 9.38, [('high', [0.0, 4.15, 9.38, 12.57], 5.7)]),   # Łazienna 94: ridge measured at 5 m from the front line, the middle of the rectangle 7.4
    "250091690": (0, 9.6, [('low', [3.5, 8.5, 9.6, 14.2], 5.2)]),   # Kościuszki 44: ridge measured at 4.6 m from the front line, the middle of the rectangle 7
    "250085199": (0, 9.6, [('high', [4.11, 9.2, 9.6, 13.5], 9.2)]),   # Łazienna 47: ridge measured at 5 m from the front line, the middle of the rectangle 6.5
    "250080256": (0, 7.8, [('high', [0.0, 7.88, 7.8, 10.3], 9.8), ('low', [-0.0, 5.41, 10.3, 12.9], 2.4)]),   # Łazienna 18: ridge measured at 4.6 m from the front line, the middle of the rectangle 5.8
    "250085203": (0, 9.8, [('high', [0.0, 4.96, 9.8, 13.7], 9.1)]),   # Łazienna 49: ridge measured at 4.8 m from the front line, the middle of the rectangle 6.5
    "250081590": (1.8, 11.16, [('high', [3.62, 6.56, 0.0, 1.8], 4.4)]),   # Kwaśna 4: ridge measured at 6.6 m from the front line, the middle of the rectangle 5.6
    "440039946": (1.2, 9.4, [('high', [3.4, 8.89, 9.4, 13.3], 7.6)]),   # Klubowa 6: ridge measured at 5.2 m from the front line, the middle of the rectangle 7.2
    "252115474": (2.3, 12.5, [('low', [3.58, 8.4, 12.5, 14.8], 8.0)]),   # Łąkowa 13: ridge measured at 7.2 m from the front line, the middle of the rectangle 8.6
    "250105374": (0, 10.2, [('high', [1.53, 11.97, 10.2, 13.8], 4.9)]),   # Zygmuntowska 27: ridge measured at 5.3 m from the front line, the middle of the rectangle 6.9
    "250086960": (2.2, 11.5, [('high', [2.99, 7.06, 0.0, 2.2], 9.7)]),   # Łazienna 92: ridge measured at 6.9 m from the front line, the middle of the rectangle 5.8
    "250091707": (0, 8.8, [('high', [0.0, 4.72, 8.8, 11.6], 7.4)]),   # Kościuszki 22: ridge measured at 4.3 m from the front line, the middle of the rectangle 5.8
    "250100620": (1.64, 12.04, [('high', [3.01, 6.73, 12.04, 13.62], 3.5)]),   # Kwaśna 41: ridge measured at 6.7 m from the front line, the middle of the rectangle 7.6
    "250105387": (0, 9.2, [('high', [2.97, 10.78, 9.2, 11.0], 3.6)]),   # Zygmuntowska 4: ridge measured at 4.6 m from the front line, the middle of the rectangle 5.5
    "250080279": (0, 9.8, [('low', [3.5, 9.2, 9.8, 12.8], 5.0)]),   # Łazienna 20: ridge measured at 4.7 m from the front line, the middle of the rectangle 5.8
    "245481817": (1.81, 11.21, [('high', [-0.0, 5.4, 11.21, 13.9], 8.2)]),   # Nadrzeczna 17: ridge measured at 6.9 m from the front line, the middle of the rectangle 7.9
    "439564887": (0, 9.4, [('high', [0.02, 2.9, 9.4, 10.82], 3.6)]),   # Wojska Polskiego 55: ridge measured at 4.5 m from the front line, the middle of the rectangle 5.4
    "244854928": (1.4, 9.8, [('high', [3.55, 6.25, 0.0, 1.4], 3.4)]),   # Nadrzeczna 12: ridge measured at 5.7 m from the front line, the middle of the rectangle 4.9
    "246786559": (1.8, 10.9, [('high', [3.13, 6.48, 0.0, 1.8], 4.5)]),   # Nadrzeczna 69: ridge measured at 6.3 m from the front line, the middle of the rectangle 5.5
    "245163299": (0, 7.2, [('high', [3.56, 8.43, 7.2, 8.5], 9.1)]),   # 3 Maja 54: ridge measured at 3.5 m from the front line, the middle of the rectangle 4.2
    "250080249": (0, 10.2, [('high', [0.0, 5.31, 10.2, 14.5], 9.1), ('low', [-0.0, 5.3, 14.5, 17.4], 4.4)]),   # Łazienna 22: ridge measured at 5 m from the front line, the middle of the rectangle 6.8
    "250091713": (1.29, 9.49, [('high', [0.0, 4.78, 9.49, 11.84], 7.5)]),   # Kościuszki 31a: ridge measured at 5.2 m from the front line, the middle of the rectangle 6.6
    "250088279": (0, 9.4, [('low', [2.9, 5.7, 9.4, 10.9], 4.6)]),   # Kościuszki 14: ridge measured at 4.4 m from the front line, the middle of the rectangle 5.5
    "250081586": (0, 9.2, [('high', [4.36, 10.74, 9.2, 12.8], 8.4)]),   # Łazienna 29: ridge measured at 3.6 m from the front line, the middle of the rectangle 5.8
    "247401273": (1.6, 13.4, [('high', [0.0, 5.07, 0.0, 1.6], 8.4)]),   # Portowa 44: ridge measured at 8.2 m from the front line, the middle of the rectangle 6.7
    "247401206": (0, 9.6, [('low', [4.7, 9.5, 9.6, 11.4], 4.6)]),   # Portowa 40: ridge measured at 4.5 m from the front line, the middle of the rectangle 5.7
    "250086543": (0, 10.2, [('low', [0.0, 4.9, 10.2, 13.1], 5.1)]),   # Łazienna 62: ridge measured at 5 m from the front line, the middle of the rectangle 6.5
    "244856016": (0, 8.8, [('high', [0.0, 4.72, 8.8, 10.65], 8.1)]),   # Nadrzeczna 122: ridge measured at 3.4 m from the front line, the middle of the rectangle 5.3
    "246795313": (4.1, 10.3, [('high', [3.76, 8.29, 10.3, 17.0], 5.4)]),   # Nadrzeczna 131: ridge measured at 7.3 m from the front line, the middle of the rectangle 8.3
    "440050136": (1.4, 10, [('high', [4.52, 8.4, 0.0, 1.4], 7.1)]),   # Słowackiego 30: ridge measured at 5.9 m from the front line, the middle of the rectangle 5
    "440236918": (2, 6.9, [('high', [3.06, 7.66, 0.0, 2.0], 2.8)]),   # Jasna: ridge measured at 4.5 m from the front line, the middle of the rectangle 3.5
}


def _span(params, part, way, deep):
    """Draw the roof in to the main body and cover what stands out of it."""
    d0, d1, rest = deep[way]
    t0, t1 = part.get("rect_m", (None, None))[:2] if part.get("rect_m") else (None, None)
    if t0 is None:
        t0, t1 = WIDTHS[way]
    part["rect_m"] = [t0, t1, d0, d1]
    colors, eave = params["colors"], part.get("eave_m", params["eave_m"])
    slope = (part["ridge_m"] - eave) / ((d1 - d0) / 2)
    for kind, (a, b, near, far), top in rest:
        front = near < d0
        if kind == "low":
            params["annexes"] = [*(params.get("annexes") or []), dict(rect_m=[a - .3, b + .3, near - .3, far] if front else [a - .3, b + .3, near, far + .3], height_m=min(top, eave))]
            if not front and b - a >= 2.5:      # a window or two on each floor of its back wall, which nobody has photographed: a guess
                count = max(1, round((b - a) / 3))
                spots = [(a + (b - a) * (k + .5) / count, sill) for sill in (1.1, 3.8, 6.4) if sill + 1.4 < min(top, eave) - .2 for k in range(count)]
                params["blocks"] = [*(params.get("blocks") or []), *(
                    dict(rect_m=[round(t - w, 3), round(t + w, 3), round(far - .06, 3), round(far + out, 3)], from_m=round(sill + .65 - h, 3), to_m=round(sill + .65 + h, 3), color=color, top=color)
                    for t, sill in spots for w, h, out, color in ((.65, .7, .05, colors.get("frame", "#f1efe8")), (.55, .6, .08, colors.get("glass", "#5d6b74"))))]
            continue
        rise = max(.3, min(slope * (b - a) / 2, top + .4 - eave, part["ridge_m"] - eave - .15))
        run = rise / slope
        rect = [round(a - .25, 3), round(b + .25, 3), *((round(near - .3, 3), round(far + run, 3)) if front else (round(near - run, 3), round(far + .3, 3)))]
        block = dict(rect_m=rect, from_m=eave, to_m=round(eave + rise, 3), shape="gable", color=colors.get("gable", colors["wall"]),
                     top=part.get("color") or params["roof"].get("color") or colors["roof"], level=True)
        if block not in (params.get("blocks") or []):
            params["blocks"] = [*(params.get("blocks") or []), block]


def apply(models, table=TODAY, deep=DEEP):
    """Mark the roofs; a roof described since then by its own shapes is left alone. Returns how many were marked."""
    done = 0
    for model in models:
        way = model["target"].rsplit("-", 1)[-1]
        part, how = table.get(way, (0, None))
        parts = (model["params"].get("roof") or {}).get("parts") or [] if model["recipe"] == "town_house" else []
        if not how or part >= len(parts) or parts[part].get("kind", "gable") not in ("gable", "hip", "half_hip") or "ridge_m" not in parts[part] or "on_walls" in parts[part]:
            continue
        if way in deep:
            _span(model["params"], parts[part], way, deep)
            how = True
        parts[part]["on_walls"] = how
        done += 1
    return done
