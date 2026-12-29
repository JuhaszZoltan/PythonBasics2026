# A vizsgafeladatsorok megoldása

A kiegészítők E függelékének tizenöt feladatsorához (a kiegészítők PDF-je a jegyzet [kiadási oldaláról](https://github.com/JuhaszZoltan/PythonBasics2026/releases/latest) tölthető le) egy-egy teljes, futtatható megoldás, kommentelt kóddal. A számok párban járnak: az E.4 megoldása az `exam_04.py`.

**Előbb oldd meg magad.** A megoldást csak azután nyisd meg, hogy a feladatsort időre megoldottad és a pontozótáblával pontoztad.

Ez **egy** jó megoldás, nem az egyetlen: ha a programod ugyanazt írja ki, a pontozótábla minden sorának megfelel, és el tudod magyarázni, akkor jó.

| Feladatsor | Címe | Megoldás | Mi kell mellé? |
|---|---|---|---|
| E.1 | Kő–papír–olló, futóverseny | [`exam_01.py`](exam_01.py) | [`race.txt`](../data/race.txt) |
| E.2 | Jelszógeneráló, webáruház | [`exam_02.py`](exam_02.py) | [`orders.txt`](../data/orders.txt) |
| E.3 | Szókitaláló, repülőjáratok | [`exam_03.py`](exam_03.py) | [`flights.txt`](../data/flights.txt), [`word_list.py`](../data/word_list.py) |
| E.4 | Lottószelvény, alkalmazottak | [`exam_04.py`](exam_04.py) | [`employees.txt`](../data/employees.txt) |
| E.5 | Parkolóautomata, snackautomata | [`exam_05.py`](exam_05.py) | [`vending.txt`](../data/vending.txt) |
| E.6 | Pizzarendelés, videojátékok | [`exam_06.py`](exam_06.py) | [`video_games.txt`](../data/video_games.txt) |
| E.7 | Törtek egyszerűsítése, a Naprendszer holdjai | [`exam_07.py`](exam_07.py) | [`moons.txt`](../data/moons.txt) |
| E.8 | Csomagautomata, kézilabdacsapat | [`exam_08.py`](exam_08.py) | [`handball_team.txt`](../data/handball_team.txt) |
| E.9 | Véletlen háromszög, csillagászati napló | [`exam_09.py`](exam_09.py) | [`observations.txt`](../data/observations.txt) |
| E.10 | Taxis műszak, társasjátékok | [`exam_10.py`](exam_10.py) | [`board_games.txt`](../data/board_games.txt) |
| E.11 | Relatív prímek, gokartverseny | [`exam_11.py`](exam_11.py) | [`kart_race.txt`](../data/kart_race.txt) |
| E.12 | Vacsorasorsoló, nyári paralimpiák | [`exam_12.py`](exam_12.py) | [`paralympics.txt`](../data/paralympics.txt), [`dishes.py`](../data/dishes.py) |
| E.13 | Huszonegy kockával, filmek | [`exam_13.py`](exam_13.py) | [`movies.txt`](../data/movies.txt) |
| E.14 | Kódfejtő, autóverseny-bajnokok | [`exam_14.py`](exam_14.py) | [`race_seasons.txt`](../data/race_seasons.txt) |
| E.15 | Páros vagy páratlan, könyvek | [`exam_15.py`](exam_15.py) | [`books.txt`](../data/books.txt) |

## Futtatás

A megoldás a saját mappájában keresi az adatfájlt. Másold egy mappába a programot és a táblázat utolsó oszlopában álló fájlokat a [`data`](../data/README.md) mappából, nyisd meg a mappát a VS Code-ban, és futtasd a programot.

## Hogyan épülnek fel?

A megoldások a jegyzet eszközeivel készültek, a 12.2 szakasz szerkezetében:

1. a fájl elején az importok, a konstansok és az osztály;
2. részfeladatonként egy függvény (`task_1()`, `task_2()`, `task_3()`), előtte a hozzá tartozó segédfüggvények;
3. a végén a főprogram, amely mindegyikben azonos: kiírja a részfeladat sorszámát, és meghívja a függvényét.

A megjegyzések azt magyarázzák, miért így készült az adott rész, és hol szokás hibázni. A „3.2:” alakú kezdet a harmadik részfeladat kérdésének száma, a zárójelben álló szám a jegyzet szakaszáé.

Az E.1 harmadik részfeladatának rövidebb, „pythonosabb” változatát a kiegészítők D.15 szakasza mutatja meg.
