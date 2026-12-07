# Adatfájlok

A jegyzet és a kiegészítők feladataihoz tartozó adatfájlok és kapott kódok. A tanuló a megfelelő fájlt a saját munkamappájába másolja (`ch11`, `ch12`).

Minden adatfájl **kitalált** adatokat tartalmaz. A formátum az ágazati alapvizsga adatfájljait követi: UTF-8 kódolás (BOM nélkül), a mezők között pontosvessző, fejléc nincs, a sorvég LF.

| Fájl | Feladat | Sorok | Mezők | Mire jó? |
|---|---|---|---|---|
| `names.txt` | 11.1, 11.6 | 8 | név | első beolvasás; a sorvégi `\n` levágása; fájlba írás |
| `measurements.txt` | 11.2 | 15 | az első sor cím, utána soronként egy hőmérséklet | fejlécsor külön beolvasása (`readline()`), számmá alakítás |
| `library.txt` | 11.3 | 18 | cím; szerző; példányszám; kölcsönzések száma | sorból objektum, objektumlista, algoritmusok |
| `payroll.txt` | 11.4 | 12 | név; belépés dátuma; bér; város | mezőtisztítás: a bér `485 000 Ft` alakú |
| `recipes.txt` | 11.5 | 10 | név; elkészítési idő (perc); hozzávalók | második darabolás: a hozzávalók között `, ` áll |
| `results.txt` | 11.7 | 12 | név; pontszám | kiválogatás fájlba, hozzáfűzés (`"a"` mód) |
| `animals.txt` | 11.8 | 16 | név; faj; születési év; tömeg (kg); oltott-e (`igen`/`nem`) | a fejezet zárófeladata: logikai mező, 18 pontos pontozótábla |
| `ticket_office.py` | 12.5 | | kapott kód | kiegészítendő program |
| `race.txt` | 12.6 („A” feladatsor), D.15 | 15 | rajtszám; név; korcsoport; idő (perc) | a 3. részfeladat adatai |
| `orders.txt` | 12.7 („B” feladatsor) | 14 | azonosító; dátum; város; összeg; fizetési mód | mezőtisztítás (`12 990 Ft`), fájlba írás |
| `flights.txt` | 12.8 („C” feladatsor) | 16 | járatszám; célállomás; indulás; utasok száma; késés (perc) | hat kérdés |
| `word_list.py` | 12.8 („C” feladatsor) | | kapott modul | importálandó szólista a 2. részfeladathoz |
| `votes.txt` | A.33 (kiegészítők) | 23 | évfolyam; szavazatok száma; név; szervezet | holtverseny a legtöbb szavazatnál; csoportonkénti összegzés és szélsőérték |

A programok kimenetei (`names_upper.txt`, `qualified.txt`, `log.txt`, `big_orders.txt`, `representatives.txt`) nem részei a mappának: a feladat megoldása hozza létre őket.
