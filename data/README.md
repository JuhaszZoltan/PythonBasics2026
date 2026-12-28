# Adatfájlok

A jegyzet és a kiegészítők feladataihoz tartozó adatfájlok és kapott kódok. A tanuló a megfelelő fájlt a saját munkamappájába másolja (például `ch11`, `ch12`).

Az adatfájlok **kitalált** adatokat tartalmaznak; két kivétel van, ezek a táblázatban jelölve vannak a forrásukkal. A formátum az ágazati alapvizsga adatfájljait követi: UTF-8 kódolás (BOM nélkül), a mezők között pontosvessző, fejléc nincs, a sorvég LF.

| Fájl | Feladat | Sorok | Mezők | Mire jó? |
|---|---|---|---|---|
| `cinema.py` | 02. fejezet, Kapott program | | kapott kód | bekérés, számolás, konstans |
| `delivery.py` | 03. fejezet, Kapott program | | kapott kód | többágú elágazás, konstansok |
| `savings.py` | 04. fejezet, Kapott program | | kapott kód | `while`, gyűjtőváltozó, számláló |
| `banner.py` | 05. fejezet, Kapott program | | kapott kód | `for`, `range()`, szövegműveletek |
| `class_trip.py` | 06. fejezet, Kapott program | | kapott kód | lista, `append()`, `sort()`, `join()` |
| `ticket_prices.py` | 07. fejezet, Kapott program | | kapott kód | függvények, paraméter, visszatérési érték |
| `rainfall.py` | 08. fejezet, Kapott program | | kapott kód | összegzés, megszámlálás, párhuzamos listák |
| `swim_race.py` | 09. fejezet, Kapott program | | kapott kód | minimumkiválasztás párhuzamos listákon |
| `rooms.py` | 10. fejezet, Kapott program | | kapott kód | osztály, objektumlista, algoritmusok |
| `song.py` | 10.7 | | kapott modul | készen kapott osztály: importálás, példányosítás, metódusok hívása |
| `trips.py`, `trips.txt` | 11. fejezet, Kapott program | 10 | úti cél; napok száma; ár | fájlból objektumlista; a módosítás fájlba is ír |
| `names.txt` | 11.1, 11.6, 14.3 | 8 | név | első beolvasás; a sorvégi `\n` levágása; fájlba írás |
| `measurements.txt` | 11.2 | 15 | az első sor cím, utána soronként egy hőmérséklet | fejlécsor külön beolvasása (`readline()`), számmá alakítás |
| `library.txt` | 11.3 | 18 | cím; szerző; példányszám; kölcsönzések száma | sorból objektum, objektumlista, algoritmusok |
| `payroll.txt` | 11.4, 13.6, 14. fejezet (gyakorló) | 12 | név; belépés dátuma; bér; város | mezőtisztítás: a bér `485 000 Ft` alakú |
| `recipes.txt` | 11.5 | 10 | név; elkészítési idő (perc); hozzávalók | második darabolás: a hozzávalók között `, ` áll |
| `results.txt` | 11.7 | 12 | név; pontszám | kiválogatás fájlba, hozzáfűzés (`"a"` mód) |
| `animals.txt` | 11.8 | 16 | név; faj; születési év; tömeg (kg); oltott-e (`igen`/`nem`) | a fejezet zárófeladata: logikai mező, 18 pontos pontozótábla |
| `ticket_office.py` | 12.5 | | kapott kód | kiegészítendő program |
| `race.txt` | E.1 (kiegészítők), D.15, 13. fejezet (gyakorló) | 15 | rajtszám; név; korcsoport; idő (perc) | a 3. részfeladat adatai |
| `orders.txt` | E.2 (kiegészítők) | 14 | azonosító; dátum; város; összeg; fizetési mód | mezőtisztítás (`12 990 Ft`), fájlba írás |
| `flights.txt` | E.3 (kiegészítők) | 16 | járatszám; célállomás; indulás; utasok száma; késés (perc) | hat kérdés |
| `word_list.py` | E.3 (kiegészítők) | | kapott modul | importálandó szólista a 2. részfeladathoz |
| `library_loans.py` | 13. fejezet, Kapott program | | kapott kód | szótáras program, átalakítandó |
| `weather_log.txt` | 14.4 | 11 | dátum; hőmérséklet | hibás és hiányos sorok: a program kihagyja és megszámolja őket |
| `converter.py` | 14. fejezet, Kapott program | | kapott kód | hibakezeléssel bővítendő program |
| `votes.txt` | A.33 (kiegészítők) | 23 | évfolyam; szavazatok száma; név; szervezet | holtverseny a legtöbb szavazatnál; csoportonkénti összegzés és szélsőérték |
| `employees.txt` | E.4 (kiegészítők) | 18 | név; éves jövedelem (`$61200`); születési év; ország | pénznem eltávolítása, átszámítás |
| `vending.txt` | E.5 (kiegészítők) | 14 | kód; név; kiszerelés (`500 ml`); ár; darabszám | a kiszerelés szétbontása, elfogyott termék (0 darab) |
| `video_games.txt` | E.6 (kiegészítők) | 15 | cím; korszak; megjelenés dátuma; költség; bevétel (millió dollár) | számított hányados, év kinyerése dátumból |
| `moons.txt` | E.7 (kiegészítők) | 22 | hold; bolygó; felfedezés éve; átmérő (km) | csoportonkénti megszámlálás. **Valós adatok**, forrás: [OpenStax Astronomy](https://openstax.org/books/astronomy/pages/g-selected-moons-of-the-planets) |
| `handball_team.txt` | E.8 (kiegészítők) | 14 | mezszám; név; poszt; születési év; gólok | átlagéletkor, arány százalékban |
| `observations.txt` | E.9 (kiegészítők) | 15 | dátum; égitest; fajta; idő (perc); láthatóság (1–5) | ismétlődő égitestek, fájlba írás |
| `board_games.txt` | E.10 (kiegészítők) | 12 | név; legkevesebb és legtöbb játékos; idő (perc); ár | feltétel két határral |
| `kart_race.txt` | E.11 (kiegészítők) | 11 | név; csapat; rajthely; idő (mp); pont | nem a befutás sorrendjében; pont nélküli csapat |
| `paralympics.txt` | E.12 (kiegészítők) | 17 | év; ország; város; magyar arany; ezüst; bronz | érem nélküli játékok. **Valós adatok**, forrás: [IPC](https://db.ipc-services.org/hira/countries/profile/code/HUN) |
| `dishes.py` | E.12 (kiegészítők) | | kapott modul | importálandó lista a 2. részfeladathoz |
| `movies.txt` | E.13 (kiegészítők) | 15 | cím; év; műfajok | második darabolás: a műfajok között `, ` áll |
| `race_seasons.txt` | E.14 (kiegészítők) | 25 | év; futamok száma; bajnok; gyártó | hiányzó adat szöveggel (`nem osztották ki`) |
| `books.txt` | E.15 (kiegészítők) | 16 | év; cím; szerző; oldalszám | egy- és többkönyves szerzők |

A programok kimenetei (`names_upper.txt`, `qualified.txt`, `log.txt`, `short_trips.txt`, `big_orders.txt`, `representatives.txt`, `best_nights.txt`) nem részei a mappának: a feladat megoldása hozza létre őket.
