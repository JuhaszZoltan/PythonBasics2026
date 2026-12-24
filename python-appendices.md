# Python programozási alapok: kiegészítők

<!-- pdf-cover-begin -->
<!-- pdf-only
<div class="cover-school">
<img src="img/school_crest.png" alt="címer">
<p>Budapesti Műszaki Szakképzési Centrum<br><strong><a href="https://www.verebelyszki.hu/">Verebélÿ László Technikum</a></strong></p>
</div>
<p class="cover-title">Python programozási alapok</p>
<p class="cover-sub">Kiegészítők: kihívások, klasszikus példák, teknőcgrafika, pythonosabban, vizsgamegoldások</p>
-->

<div class="credits">

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/)

Licenc: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu)

</div>

<!-- pdf-only
<p class="cover-year">2026</p>
-->
<!-- pdf-cover-end -->

## A kiegészítőkről

Ez a füzet a *Python programozási alapok* jegyzet párja. A jegyzet tizenkét fejezete elég az ágazati alapvizsgához; ami itt van, az **ráadás**: gyakorlás, játék, kitekintés. Nem kell sorban haladni benne, és nem kell mindent megoldani.

| Függelék | Mit találsz benne? | Mikortól használható? |
|---|---|---|
| **A – Kihívások** | 33 matekos és versenyjellegű feladat három nehézségi szinten, pontgyűjtő lappal és jelvényekkel | a 02. fejezettől; minden feladat fejében ott van, melyik fejezet után oldható meg |
| **B – Klasszikus programozási példák** | 11 feladat, amelyet „minden programozó megírt egyszer”: a FizzBuzztól Hanoi tornyaiig | a 04. fejezettől |
| **C – Teknőcgrafika** | 13 rajzoló program a `turtle` modullal: sokszögek, csillagok, spirálok, mandalák, rekurzív fa | a 05. fejezettől |
| **D – Pythonosabban** | ugyanaz rövidebben: amit a jegyzet kézzel írat meg, azt egy gyakorlott Python-fejlesztő hogyan írná | a 09. fejezettől, a java a 11. után |
| **E – A vizsgafeladatsorok megoldása** | a jegyzet 12.6–12.8 feladatsorainak teljes megoldása részfeladatonként, megjegyzésekkel | a 12. fejezetben, miután a feladatsort önállóan megoldottad |

**Mi kell a vizsgához ebből?** Az E függelék a vizsgára készülést segíti; a többiből közvetlenül semmi nem kell. Az A és a B függelék feladatai viszont ugyanazokat az algoritmusokat gyakoroltatják, amelyeket a vizsga kér, a D függelék megoldásai pedig a vizsgán is elfogadhatók, ha a feladat szövege nem írja elő, hogy az algoritmust neked kell megírnod.

**Jelölések.** Ugyanazok, mint a jegyzetben: a minta kimenetben a `«…»` jelek közötti részt a felhasználó gépeli be, az **Ellenőrizd** táblázat pedig megmutatja, mikor jó a program. A feladatokra és a szakaszokra a betűjelükkel hivatkozunk (például A.14, D.4, E.1), a jegyzet feladataira a számukkal (például 9.4).

**Eszközök.** Itt sem kell semmit telepíteni: minden program a Python és a vele együtt települő standard library (benne a `turtle`, a `random`, a `csv`, a `collections`) eszközeivel készül.

**Mintamegoldás.** Az A függelék feladataihoz nincs: a minta kimenet és az ellenőrző értékek alapján eldönthető, jó-e a program. A B és a C függelék az új elem lényegét megmutatja, a többit neked kell köré építened. A D függelék kódjai teljesek, mert ott éppen a megoldás formája a téma. Az E függelék a jegyzet három vizsgafeladatsorának teljes megoldása.

## Függelékek

| Függelék | Téma | Állapot |
|---|---|---|
| A | Kihívások: matekos és versenyjellegű feladatok | lektorálásra vár |
| B | Klasszikus programozási példák | lektorálásra vár |
| C | Teknőcgrafika (`turtle`) | lektorálásra vár |
| D | Pythonosabban | lektorálásra vár |
| E | A vizsgafeladatsorok megoldása | lektorálásra vár |

---

# A – Kihívások

| | |
|---|---|
| **Témakör** | matekos és versenyjellegű feladatok: számjegyek, osztók, prímek, sorozatok, számrendszerek, szimulációk, listás fejtörők; három nehézségi szint, pontgyűjtés, jelvények |
| **Előfeltétel** | feladatonként más: a feladat fejében ott van, melyik fejezet után oldható meg |
| **Forrás** | az A.5, A.8–A.13, A.15, A.16, A.18, A.20–A.23, A.25 és A.31–A.33 feladat Molnár Judit Zita feladatai és gyűjtései alapján készült |

A jegyzet feladatai hétköznapi helyzetekről szólnak, és kevés bennük a matematika. Ebben a függelékben fordítva van: itt gyűltek össze a **számolós, gondolkodtató, versenyfeladat jellegű** kihívások. Egyik sem kér új nyelvi elemet (egyetlen kivétellel: A.19), csak azt, hogy a már ismert eszközöket ügyesen rakd össze.

## A játék szabályai

- Minden feladatnak **szintje** van: ★ (10 pont), ★★ (25 pont) vagy ★★★ (50 pont). A szint a feladatot minősíti, nem azt, aki megoldja: egy ★ feladat is lehet valakinek az a pont, ahol összeáll a ciklus.
- A feladat fejében a **„Megoldható”** sor azt mutatja, a jegyzet melyik fejezete után van meg hozzá minden eszközöd. Korábban is megpróbálhatod, később pedig rövidebben is megírhatod.
- A pont akkor jár, ha a programod a **minta kimenetet** adja, és az **Ellenőrizd** sor minden értékére jól válaszol.
- A sorrend szabad. Ha egy feladat nem megy, tedd félre, és válassz másikat.
- A **Segítség** bekezdést csak akkor olvasd el, ha elakadtál. Ha nélküle oldod meg, az a te érdemed, de pontlevonás érte nincs.
- A **Továbbfejlesztés** megoldása feladatonként 5 bónuszpontot ér.
- A pontjaidat a függelék végén lévő **pontgyűjtő lapon** vezetheted. Bizonyos feladatcsoportokért **jelvény** jár.

Az elnevezési és formai szokások ugyanazok, mint a jegyzetben: beszédes angol nevek, type hint, magyar kiírás. A fájlnevet te választod meg; arra figyelj, hogy ne egyezzen egy Python-modul nevével (4. fejezet).

---

## A.1 Téglatest

**Szint:** ★ (10 pont) · **Megoldható:** a 02. fejezet után

Kérd be egy téglatest három élének hosszát centiméterben, és írd ki a felszínét, a térfogatát és a testátlóját két tizedesjegyre. A felszín 2 · (ab + ac + bc), a térfogat abc, a testátló az a² + b² + c² négyzetgyöke.

**Minta kimenet:**

```text
Az a él hossza (cm): «3»
A b él hossza (cm): «4»
A c él hossza (cm): «12»
Felszín: 192.00 cm²
Térfogat: 144.00 cm³
Testátló: 13.00 cm
```

**Ellenőrizd:** 1, 1, 1 → 6.00, 1.00, 1.73; 2.5, 4, 10 → 150.00, 100.00, 11.06.

**Segítség:** a hatványozás jele `**`, a négyzetgyök pedig a 0,5-ödik hatvány: `x ** 0.5`.

**Továbbfejlesztés:** írd ki azt is, hány literes a téglatest (1 liter = 1000 cm³).

---

## A.2 Másodfokú egyenlet

**Szint:** ★★ (25 pont) · **Megoldható:** a 03. fejezet után

Kérd be az ax² + bx + c = 0 egyenlet három együtthatóját, és írd ki a valós megoldásokat két tizedesjegyre. A megoldások száma a diszkriminánson (b² − 4ac) múlik: ha negatív, nincs valós megoldás; ha nulla, egy van; ha pozitív, kettő. Ha az `a` értéke 0, az egyenlet nem másodfokú: ezt a program közölje, és ne számoljon tovább.

**Minta kimenet:**

```text
a = «1»
b = «-5»
c = «6»
Két megoldás van: x1 = 3.00, x2 = 2.00
```

**Ellenőrizd:**

| a, b, c | Mi az elvárt eredmény? |
|---|---|
| 1, 2, 1 | `Egy megoldás van: x = -1.00` |
| 1, 0, 4 | `Nincs valós megoldás.` |
| 0, 2, 1 | `Ez nem másodfokú egyenlet.` |
| 2, -7, 3 | `Két megoldás van: x1 = 3.00, x2 = 0.50` |

**Segítség:** először a diszkriminánst számold ki egy változóba, és az elágazás erre a változóra épüljön. A megoldóképlet: (−b ± a diszkrimináns négyzetgyöke) / (2a).

**Továbbfejlesztés:** ha az `a` értéke 0, de a `b` nem, oldd meg az elsőfokú egyenletet (bx + c = 0).

---

## A.3 Fuvardíj

**Szint:** ★★ (25 pont) · **Megoldható:** a 03. fejezet után

Egy fuvarozó cég így számol:

- az alapdíj 4000 Ft;
- az első 50 kilométer díja kilométerenként 300 Ft, az 50 fölötti kilométereké 220 Ft;
- ha a rakomány 500 kg-nál nehezebb, az eddigi összeg 25%-kal nő;
- törékeny áru esetén a végén még 3500 Ft kezelési díj jön hozzá.

Kérd be a távolságot (egész km), a tömeget (egész kg) és azt, törékeny-e az áru (`i` vagy `n`), és írd ki a fuvar díját. A díjtételek legyenek konstansok.

**Minta kimenet:**

```text
Távolság (km): «120»
A rakomány tömege (kg): «650»
Törékeny? (i/n): «i»
A fuvar díja: 46500 Ft
```

**Ellenőrizd:** 50 km, 500 kg, `n` → 19000 Ft (mindkét határ még az olcsóbb oldalon van); 51 km, 501 kg, `n` → 24025 Ft; 0 km, 10 kg, `i` → 7500 Ft.

**Segítség:** a sorrend számít. A minta: 4000 + 50 · 300 + 70 · 220 = 34 400, ennek a 125%-a 43 000, és ehhez jön a 3500.

**Továbbfejlesztés:** hibás bemenetnél (negatív távolság, nulla vagy negatív tömeg, az `i` és az `n` betűtől eltérő válasz) a program ne számoljon, hanem írja ki, mi a baj.

---

## A.4 Számjegyösszeg

**Szint:** ★ (10 pont) · **Megoldható:** a 04. fejezet után

Kérj be egy pozitív egész számot, és írd ki a számjegyeinek összegét. A számot **számként** kezeld, ne alakítsd szöveggé.

**Minta kimenet:**

```text
Pozitív egész szám: «98765»
A számjegyek összege: 35
```

**Ellenőrizd:** 7 → 7; 1000 → 1; 99999 → 45.

**Segítség:** az utolsó számjegy a 10-zel való osztás maradéka (`% 10`), a „maradék szám” pedig az egész osztás eredménye (`// 10`). Addig ismételd, amíg a szám el nem fogy.

**Továbbfejlesztés:** az összegnek is vedd a számjegyösszegét, és így tovább, amíg egyjegyű szám nem marad (98765 → 35 → 8).

---

## A.5 Legnagyobb közös osztó

**Szint:** ★★ (25 pont) · **Megoldható:** a 04. fejezet után

Kérj be két pozitív egész számot, és írd ki a legnagyobb közös osztójukat és a legkisebb közös többszörösüket. Használd az **euklideszi algoritmust**, amely több mint kétezer éves, és ma is ezt használják: amíg a második szám nem nulla, az első helyére a második kerül, a második helyére pedig az első és a második osztási maradéka. Ami a végén az első helyen áll, az a legnagyobb közös osztó.

**Minta kimenet:**

```text
Első szám: «84»
Második szám: «36»
Legnagyobb közös osztó: 12
Legkisebb közös többszörös: 252
```

**Ellenőrizd:** 17 és 5 → 1 és 85; 12 és 12 → 12 és 12; 36 és 84 (fordított sorrend) → 12 és 252.

**Segítség:** a maradékot előbb tedd külön változóba, különben a csere közben elveszik az egyik érték. A legkisebb közös többszörös a két szám szorzata osztva a legnagyobb közös osztóval; ehhez az eredeti két számot is meg kell őrizned.

**Továbbfejlesztés:** kérj be egy törtet (számláló, nevező), és írd ki egyszerűsítve (84/36 → 7/3).

---

## A.6 Prímtényezők

**Szint:** ★★ (25 pont) · **Megoldható:** a 04. fejezet után · **Jelvény:** Prímvadász

Kérj be egy 1-nél nagyobb egész számot, és írd ki a prímtényezős felbontását a minta szerint.

**Minta kimenet:**

```text
Egynél nagyobb egész szám: «360»
360 = 2 * 2 * 2 * 3 * 3 * 5
```

**Ellenőrizd:** 97 → `97 = 97`; 1024 → tíz darab 2-es; 2026 → `2026 = 2 * 1013`.

**Segítség:** az osztó 2-ről indul. Ha a szám osztható vele, oszd el, és jegyezd fel az osztót; ha nem, növeld az osztót eggyel. Akkor van vége, amikor a szám 1-re fogyott. Azt nem kell külön vizsgálnod, hogy az osztó prím-e: gondold végig, miért nem.

**Továbbfejlesztés:** az ismétlődő tényezőket hatványként írd ki: `360 = 2^3 * 3^2 * 5`.

---

## A.7 Collatz-sorozat

**Szint:** ★★ (25 pont) · **Megoldható:** a 04. fejezet után · **Jelvény:** Sorozatgyáros

Válassz egy pozitív egész számot. Ha páros, felezd meg; ha páratlan, szorozd meg hárommal, és adj hozzá egyet. Ismételd, amíg 1 nem lesz belőle. Lothar Collatz német matematikus 1937-ben vetette fel, hogy így **minden** kezdőszámból eljutunk az 1-hez. A sejtést máig senki sem tudta bizonyítani, pedig a szabály két sor.

A program kérje be a kezdőszámot, írja ki a sorozatot, a lépések számát és a sorozat legnagyobb értékét.

**Minta kimenet:**

```text
Kezdőszám: «6»
6 3 10 5 16 8 4 2 1
Lépések száma: 8
A legnagyobb érték: 16
```

**Ellenőrizd:** 1 → 0 lépés; 27 → 111 lépés, a legnagyobb érték 9232; 1024 → 10 lépés.

**Segítség:** nem tudod előre, hány lépés lesz, ezért feltételes ciklus kell. A legnagyobb érték kezdőértéke maga a kezdőszám.

**Továbbfejlesztés:** keresd meg, melyik 100 alatti kezdőszámból indul a leghosszabb sorozat. (A válasz: 97, 118 lépés.)

---

## A.8 Osztók

**Szint:** ★ (10 pont) · **Megoldható:** a 05. fejezet után · **Jelvény:** Osztómester

Kérj be egy pozitív egész számot, írd ki egy sorban az összes osztóját, majd azt, hány osztója van.

**Minta kimenet:**

```text
Pozitív egész szám: «60»
Osztók: 1 2 3 4 5 6 10 12 15 20 30 60
Az osztók száma: 12
```

**Ellenőrizd:** 1 → egy osztó; 97 → két osztó (1 és 97); 36 → kilenc osztó.

**Segítség:** az `end=""` paraméterrel a `print()` nem kezd új sort (5. fejezet).

**Továbbfejlesztés:** írd ki azt is, melyik 100 alatti számnak van a legtöbb osztója. (Több ilyen is van, mindegyiknek 12 osztója van.)

---

## A.9 Prímteszt

**Szint:** ★ (10 pont) · **Megoldható:** a 05. fejezet után · **Jelvény:** Prímvadász

Kérj be egy egész számot, és döntsd el, prímszám-e. Prímszám az az 1-nél nagyobb egész, amelynek pontosan két osztója van: az 1 és önmaga.

**Minta kimenet:**

```text
Egész szám: «97»
97 prímszám.
```

**Egy másik futtatás:**

```text
Egész szám: «91»
91 nem prímszám.
```

**Ellenőrizd:** 1 → nem prím; 2 → prím; 0 és −7 → nem prím; 7919 → prím; 7917 → nem prím.

**Segítség:** logikai változó, amely igazról indul, és az első talált osztónál hamisra vált. Az 1-et és a nála kisebb számokat külön kell kezelned.

**Továbbfejlesztés:** elég a szám négyzetgyökéig keresni az osztót (ha `i * i` már nagyobb a számnál, kész). Számold meg, hány osztást végez így a program a 7919-hez, és hányat enélkül.

---

## A.10 Fibonacci-sorozat

**Szint:** ★ (10 pont) · **Megoldható:** a 05. fejezet után · **Jelvény:** Sorozatgyáros

A sorozat első két tagja 1 és 1, minden további tag az előző kettő összege. A sorozat Leonardo Fibonacci 1202-ben megjelent könyvének egyik feladatából (a nyulak szaporodásáról) lett híres. Kérd be, hány tagot írjon ki a program, és írd ki őket egy sorban.

**Minta kimenet:**

```text
Hány tagot írjak ki? «15»
1 1 2 3 5 8 13 21 34 55 89 144 233 377 610 
```

**Ellenőrizd:** 1 → `1`; 2 → `1 1`; 30 → az utolsó tag 832040.

**Segítség:** két változó elég: az aktuális és a következő tag. Minden lépésben előbb számold ki az összegüket egy harmadik változóba, és csak utána léptesd a kettőt.

**Továbbfejlesztés:** hányadik tag lépi át először az egymilliót, és mennyi az értéke? (A 31. tag: 1346269.)

---

## A.11 Faktoriális

**Szint:** ★ (10 pont) · **Megoldható:** a 05. fejezet után · **Jelvény:** Sorozatgyáros

Az n faktoriálisa (jele: n!) az egész számok szorzata 1-től n-ig; megállapodás szerint 0! = 1. Kérj be egy nem negatív egész számot, írd ki a faktoriálisát, és azt is, hány számjegyű az eredmény.

**Minta kimenet:**

```text
Nem negatív egész szám: «20»
20! = 2432902008176640000
Számjegyek száma: 19
```

**Ellenőrizd:** 0 → 1; 5 → 120; 100 → 158 számjegyű szám.

**Segítség:** a gyűjtőváltozó szorzásnál 1-ről indul, nem 0-ról. A számjegyek számához a számot szöveggé alakíthatod.

> **Jó tudni: a Python egész számai nem telnek be**
>
> A legtöbb nyelvben az egész típus mérete rögzített. A C# 64 bites `long` típusába a 20! még belefér, a 21! már nem. A Python `int` típusa akkorára nő, amekkorára kell: a 100! mind a 158 számjegyét pontosan megkapod.

**Továbbfejlesztés:** hány nullára végződik a 100 faktoriálisa? (24-re.) Számold meg ciklussal.

---

## A.12 Számtani sorozat

**Szint:** ★ (10 pont) · **Megoldható:** a 05. fejezet után · **Jelvény:** Sorozatgyáros

Kérd be egy számtani sorozat első tagját, a különbségét és a tagok számát. Írd ki a tagokat egy sorban, majd az összegüket kétféleképpen: ciklussal összeadva, és a képlettel (az első és az utolsó tag összege, szorozva a tagok számával, osztva kettővel).

**Minta kimenet:**

```text
Első tag: «3»
Különbség: «4»
Tagok száma: «10»
3 7 11 15 19 23 27 31 35 39 
Az összeg: 210
Képlettel: 210
```

**Ellenőrizd:** 1, 1, 100 → 5050 (a történet szerint a kisiskolás Gauss ezt fejben számolta ki); 10, −3, 5 → `10 7 4 1 -2`, az összeg 20; 5, 0, 4 → az összeg 20.

**Segítség:** az utolsó tag: első tag + (tagok száma − 1) · különbség.

**Továbbfejlesztés:** ugyanez mértani sorozattal (a következő tag az előző szorozva a hányadossal), képlet nélkül.

---

## A.13 VAKÁCIÓ

**Szint:** ★ (10 pont) · **Megoldható:** a 05. fejezet után · **Jelvény:** Szómágus

Kérj be egy szót, és írd ki úgy, hogy soronként egy betűvel hosszabb legyen, majd a teljes szó után soronként egy betűvel rövidebb.

**Minta kimenet:**

```text
Szó: «VAKÁCIÓ»
V
VA
VAK
VAKÁ
VAKÁC
VAKÁCI
VAKÁCIÓ
VAKÁCI
VAKÁC
VAKÁ
VAK
VA
V
```

**Ellenőrizd:** egybetűs szó → egyetlen sor; kétbetűs szó → három sor; a teljes szó csak egyszer szerepel.

**Segítség:** a szöveg eleje szeleteléssel kapható meg: `word[:3]` az első három karakter (5. fejezet).

**Továbbfejlesztés:** a sorok legyenek jobbra igazítva, így a betűk lépcsőt formálnak.

---

## A.14 Tökéletes számok

**Szint:** ★★ (25 pont) · **Megoldható:** a 05. fejezet után · **Jelvény:** Osztómester

Tökéletes az a szám, amely egyenlő a nála kisebb osztóinak összegével. A legkisebb a 6 (1 + 2 + 3). Keresd meg az összes tökéletes számot 10 000-ig.

**Minta kimenet:**

```text
6
28
496
8128
```

**Ellenőrizd:** pontosan ez a négy szám jelenik meg; a program néhány másodpercig is futhat.

**Segítség:** két egymásba ágyazott ciklus: a külső a vizsgált számokon megy végig, a belső az osztókat összegzi. Az összegző változót **minden** vizsgált számnál újra nullázni kell.

**Továbbfejlesztés:** gyorsítsd fel: egy szám önmagánál kisebb osztói közül a legnagyobb sem lehet nagyobb a szám felénél. A következő tökéletes szám a 33 550 336; próbáld ki, meddig jut el a programod egy perc alatt.

---

## A.15 Armstrong-számok

**Szint:** ★★ (25 pont) · **Megoldható:** a 05. fejezet után · **Jelvény:** Számjegyzsonglőr

Egy háromjegyű szám Armstrong-szám, ha a számjegyei köbének összege maga a szám: 153 = 1³ + 5³ + 3³. Írd ki az összes háromjegyű Armstrong-számot.

**Minta kimenet:**

```text
153
370
371
407
```

**Segítség:** a három számjegyet kétféleképpen is megkaphatod: osztással és maradékkal (`// 100`, `// 10 % 10`, `% 10`), vagy szöveggé alakítva, karakterenként.

**Továbbfejlesztés:** négyjegyű számoknál a negyedik hatványokat kell összeadni. Három ilyen szám van: 1634, 8208, 9474.

---

## A.16 Számháromszögek

**Szint:** ★★ (25 pont) · **Megoldható:** a 05. fejezet után

Kérd be a sorok számát, és rajzold ki egymás alá a három háromszöget. A harmadikban a számok folyamatosan nőnek (ezt Floyd-háromszögnek hívják).

**Minta kimenet:**

```text
Hány soros legyen? «5»
1 
1 2 
1 2 3 
1 2 3 4 
1 2 3 4 5 

        1 
      2 1 
    3 2 1 
  4 3 2 1 
5 4 3 2 1 

  1
  2  3
  4  5  6
  7  8  9 10
 11 12 13 14 15
```

**Ellenőrizd:** 1 sorral mindhárom háromszög egyetlen `1`; 9 sorral a második háromszög még szabályos; a harmadik utolsó száma 5 sornál 15, 9 sornál 45.

**Segítség:** mindhárom egymásba ágyazott ciklus: a külső a sorokat, a belső a soron belüli számokat adja. A másodikban minden sor szóközökkel kezdődik; a harmadikhoz külön számláló kell, amely a sorok között sem indul újra, és a számok szélességét a formátum adja (`{counter:3}`).

**Továbbfejlesztés:** negyedik alakzat: középre igazított piramis (`1`, `1 2 1`, `1 2 3 2 1`, …).

---

## A.17 Pitagoraszi számhármasok

**Szint:** ★★ (25 pont) · **Megoldható:** a 05. fejezet után · **Jelvény:** Mértantudor

Pitagoraszi számhármas három pozitív egész, amelyre a² + b² = c², vagyis egy derékszögű háromszög oldalai lehetnek. Írd ki az összes ilyen hármast, amelyben a < b < c, és a c legfeljebb 30. Minden hármas csak egyszer szerepeljen.

**Minta kimenet:**

```text
 3  4  5
 5 12 13
 6  8 10
 7 24 25
 8 15 17
 9 12 15
10 24 26
12 16 20
15 20 25
18 24 30
20 21 29
Összesen 11 számhármas.
```

**Segítség:** három egymásba ágyazott ciklus. Az ismétlődést az zárja ki, ha a `b` ciklusa az `a + 1` értékről, a `c` ciklusa a `b + 1` értékről indul.

**Továbbfejlesztés:** csak az „alaphármasokat” írd ki, amelyek nem egy kisebb hármas többszörösei (a 6, 8, 10 például a 3, 4, 5 kétszerese). 30-ig öt ilyen van. Ehhez az A.5 feladat algoritmusa kell.

---

## A.18 Kettes számrendszer

**Szint:** ★★ (25 pont) · **Megoldható:** a 05. fejezet után · **Jelvény:** Számjegyzsonglőr

Kérj be egy nem negatív egész számot, és írd ki kettes számrendszerben. Utána az így kapott szöveget váltsd vissza tízes számrendszerbe, és ezt is írd ki: ha a két szám egyezik, mindkét irány jó.

**Minta kimenet:**

```text
Nem negatív egész szám: «2026»
Kettes számrendszerben: 11111101010
Visszaváltva: 2026
```

**Ellenőrizd:** 0 → `0`; 1 → `1`; 255 → `11111111`; 256 → `100000000`.

**Segítség:** oda: a kettővel való osztás maradékai adják a számjegyeket, de **hátulról előre**, ezért minden új számjegyet a szöveg elejére kell fűzni. Vissza: balról jobbra haladva az eddigi értéket szorozd meg kettővel, és add hozzá a következő számjegyet. A 0-t külön kell kezelned.

> **Jó tudni: a beépített megfelelő**
>
> A `bin(2026)` eredménye a `"0b11111101010"` szöveg, az `int("11111101010", 2)` pedig visszaadja a 2026-ot. Az eredményed ellenőrzésére jók; a feladat lényege, hogy az átváltást te írd meg.

**Továbbfejlesztés:** a számrendszer alapját is kérd be (2 és 16 között). 10 fölött a számjegyek betűk: `DIGITS: str = "0123456789ABCDEF"`, és a maradék az index.

---

## A.19 Jogosultságok bitekkel

**Szint:** ★★ (25 pont) · **Megoldható:** a 05. fejezet után

Linux rendszeren a fájlok jogosultságait három számjegy írja le: az első a tulajdonosé, a második a csoporté, a harmadik mindenki másé. Egy számjegy három jog összege: olvasás (`r`) = 4, írás (`w`) = 2, futtatás (`x`) = 1. A 7 tehát mindhárom jog (4 + 2 + 1), az 5 olvasás és futtatás, a 0 semmi. A program kérje be a három számjegyet, és írja ki betűkkel; a hiányzó jog helyére kötőjel kerül.

**Minta kimenet:**

```text
Jogosultság három számjeggyel (például 754): «754»
Betűkkel: rwxr-xr--
```

> **Új elem: bitenkénti ÉS (`&`)**
>
> A 4, a 2 és az 1 kettes számrendszerben `100`, `010` és `001`: mindegyik egyetlen **bitet** jelent. Az `&` művelet két szám bitjeit páronként hasonlítja össze, és ott ad 1-et, ahol mindkettőben 1 áll. Így egy lépésben megkérdezhető, benne van-e egy jog a számjegyben:
>
> ```python
> READ: int = 4
>
> value: int = 5
> if value & READ != 0:
>     print("olvasható")
> ```
>
> Az 5 kettes számrendszerben `101`, a 4 pedig `100`: a közös bit a bal szélső, az eredmény 4, vagyis nem nulla.

**Ellenőrizd:** 644 → `rw-r--r--`; 000 → `---------`; 777 → `rwxrwxrwx`; 421 → `r---w---x`.

**Továbbfejlesztés:** írd meg a fordított irányt is (`rwxr-xr--` → 754). A jogokat a bitenkénti VAGY (`|`) művelettel add össze: `value = value | READ`. Nézz utána a többi bitműveletnek is: `^` (kizáró vagy), `<<` és `>>` (léptetés).

---

## A.20 Különböző karakterek

**Szint:** ★ (10 pont) · **Megoldható:** a 06. fejezet után · **Jelvény:** Szómágus

Kérj be egy szöveget, és írd ki, hány különböző karakterből áll, majd magukat a karaktereket az első előfordulásuk sorrendjében. A kis- és a nagybetű ugyanannak számít, a szóköz nem számít.

**Minta kimenet:**

```text
Szöveg: «Hull a pelyhes fehér hó»
Különböző karakterek száma: 12
hulapeysféró
```

**Ellenőrizd:** `AaAa` → 1; üres szöveg → 0; `abc abc` → 3.

**Segítség:** gyűjtsd listába azokat a karaktereket, amelyek még nincsenek benne (`not in`).

**Továbbfejlesztés:** írd ki azt is, melyik karakter fordul elő a legtöbbször, és hányszor.

---

## A.21 A szultán börtöne

*(a 2006. májusi emelt szintű informatikai alapismeretek érettségi feladata alapján)*

**Szint:** ★★ (25 pont) · **Megoldható:** a 06. fejezet után · **Jelvény:** Listaszelídítő

A szultán börtönében 100 cella van, mindegyik zárva. A szultán születésnapján 100 őr megy végig a folyosón. Az első őr minden cella zárján fordít egyet (vagyis kinyitja), a második minden másodikén (2., 4., 6., …), a harmadik minden harmadikén, és így tovább: a századik őr csak a 100. cella zárján fordít. Egy fordítás a zárt cellát kinyitja, a nyitottat bezárja. Akinek a cellája a végén nyitva marad, szabadon távozhat. Melyik cellák maradnak nyitva, és hány rab szabadul?

**Minta kimenet:**

```text
Nyitott cellák: 1 4 9 16 25 36 49 64 81 100
Szabadult rabok száma: 10
```

**Ellenőrizd:** 10 cellával és 10 őrrel az 1., a 4. és a 9. cella marad nyitva.

**Segítség:** logikai értékek listája, amelyben az index a cella sorszáma (a 0. elemet egyszerűen nem használod). A `range()` harmadik paramétere a lépésköz: `range(guard, CELL_COUNT + 1, guard)`. A fordítás: `is_open[cell] = not is_open[cell]`.

**Továbbfejlesztés:** miért éppen a négyzetszámok? Írd ki minden nyitva maradt cella mellé, hány őr fordított a zárján, és keresd meg a szabályt.

---

## A.22 Monoton feltöltés

**Szint:** ★★ (25 pont) · **Megoldható:** a 06. fejezet után · **Jelvény:** Listaszelídítő

Tölts fel egy tízelemű listát véletlenszámokkal úgy, hogy **monoton növekvő** legyen: egyik elem se legyen kisebb az előzőnél (egyenlő lehet). Az első elem 1 és 10 közötti véletlenszám, minden további elem az előzőnél 0–9-cel nagyobb. Írd ki a listát, majd egy külön ciklussal ellenőrizd is, valóban monoton-e.

**Minta kimenet:**

```text
[3, 12, 13, 17, 18, 25, 32, 39, 45, 48]
A lista monoton növekvő.
```

**Ellenőrizd:** többszöri futtatásra más-más lista, de mindig monoton; ha az ellenőrzés előtt kézzel elrontasz egy elemet (`numbers[4] = 0`), a program ezt írja: `A lista nem monoton növekvő.`

**Segítség:** a lista utolsó eleme a `numbers[-1]`. Az ellenőrzés a szomszédos elemeket hasonlítja össze, ezért az indexe 1-ről indul.

**Továbbfejlesztés:** másik módszer: húzz 1 és 100 közötti véletlenszámokat, és csak azt fűzd a listához, amelyik nem kisebb az utolsó elemnél. Számold meg, hány húzás kellett a tíz elemhez. Miért lesz ez a szám néha több száz?

---

## A.23 Anagramma

**Szint:** ★★ (25 pont) · **Megoldható:** a 06. fejezet után · **Jelvény:** Szómágus

Két szó anagramma, ha ugyanazokból a betűkből állnak, csak más sorrendben. Kérj be két szót, és döntsd el, anagrammák-e. A kis- és a nagybetű ugyanannak számít, a szóközök nem számítanak.

**Minta kimenet:**

```text
Első szó: «kelet»
Második szó: «telek»
Anagrammák.
```

**Ellenőrizd:** `Lima` és `Mali` → anagrammák; `alma` és `malac` → nem anagrammák; `rét` és `tér` → anagrammák; `aab` és `abb` → nem anagrammák (ugyanazok a betűk, de nem ugyanannyiszor).

**Segítség:** ha két szó betűit külön listába teszed, és mindkét listát rendezed, anagrammák esetén a két lista egyenlő. Listákat az `==` operátorral lehet összehasonlítani.

**Továbbfejlesztés:** oldd meg rendezés nélkül: az első szó minden betűjét keresd meg és töröld a második szó betűinek listájából (`remove()`).

---

## A.24 Száz év lottó

**Szint:** ★★ (25 pont) · **Megoldható:** a 06. fejezet után · **Jelvény:** Szerencsejátékos

Mi történik, ha valaki száz éven át (5200 héten keresztül) minden héten ugyanazt az öt számot játssza meg az ötöslottón? Szimuláld: a szelvény számai legyenek egy konstans listában, a program minden hétre sorsoljon öt különböző számot 1 és 90 között (6.7 feladat), számolja meg a találatokat, és a végén írja ki, hány héten lett 0, 1, 2, 3, 4 és 5 találat.

**Minta kimenet:**

```text
5200 hét ugyanazzal a szelvénnyel:
0 találat: 3845 hét
1 találat: 1228 hét
2 találat:  125 hét
3 találat:    2 hét
4 találat:    0 hét
5 találat:    0 hét
```

**Ellenőrizd:** a hat szám összege mindig 5200; a hetek nagyjából háromnegyedében nincs találat; kettes találat száz év alatt száz-egynéhányszor, hármas csak néhányszor fordul elő.

**Segítség:** a találatok számlálásához hatelemű lista kell, amelyben az index maga a találatszám: `hit_counts[hits] += 1`.

**Továbbfejlesztés:** növeld a hetek számát addig, amíg négyes találatot nem látsz. Öt számot 90-ből 43 949 268-féleképpen lehet kiválasztani: ennyi hét több mint 845 000 év.

---

## A.25 Prímek listája

**Szint:** ★★ (25 pont) · **Megoldható:** a 07. fejezet után · **Jelvény:** Prímvadász

Írj `is_prime()` függvényt, amely egy egész számról megmondja, prím-e. A főprogram kérjen be egy felső határt, írja ki addig az összes prímszámot tízesével egy sorba, négy karakter szélesen, a végén pedig a darabszámukat.

**Minta kimenet:**

```text
Meddig keressem a prímeket? «100»
   2   3   5   7  11  13  17  19  23  29
  31  37  41  43  47  53  59  61  67  71
  73  79  83  89  97
100-ig 25 prímszám van.
```

**Ellenőrizd:** 1 → nincs prím, a darabszám 0; 2 → egyetlen prím; 30 → pontosan tíz prím, és az utolsó sor után nincs üres sor; 1000 → 168 prím.

**Segítség:** a függvényben az első talált osztónál azonnal visszatérhetsz (`return False`). Sortörés akkor kell, amikor a kiírt prímek száma osztható tízzel.

**Továbbfejlesztés:** ugyanezt sokkal gyorsabban megcsinálja Eratoszthenész szitája (B.4 feladat). Hasonlítsd össze a kettőt 100 000-ig.

---

## A.26 Ikerprímek

**Szint:** ★★ (25 pont) · **Megoldható:** a 07. fejezet után · **Jelvény:** Prímvadász

Ikerprímnek hívunk két prímszámot, ha a különbségük 2 (például 11 és 13). Írd ki a 100 alatti ikerprímpárokat és a darabszámukat. Az A.25 feladat függvényét használd.

**Minta kimenet:**

```text
3 és 5
5 és 7
11 és 13
17 és 19
29 és 31
41 és 43
59 és 61
71 és 73
100 alatt 8 ikerprímpár van.
```

**Ellenőrizd:** 1000 alatt 35 pár van.

**Továbbfejlesztés:** senki sem tudja, végtelen sok ikerprímpár van-e. Keresd meg az első párt egymillió fölött.

---

## A.27 Relatív prímek

**Szint:** ★★ (25 pont) · **Megoldható:** a 07. fejezet után · **Jelvény:** Osztómester

Két szám relatív prím, ha az 1-en kívül nincs közös osztójuk (például a 8 és a 15, pedig egyikük sem prím). Írj `gcd()` függvényt (A.5 feladat), erre építve `is_coprime()` függvényt, és a főprogram írja ki, hogy a bekért számnál kisebb pozitív egészek közül melyek relatív prímek hozzá, és hány ilyen van.

**Minta kimenet:**

```text
Egynél nagyobb egész szám: «12»
Relatív prímek: 1 5 7 11
Darab: 4
```

**Ellenőrizd:** 7 → `1 2 3 4 5 6`, darab: 6 (prímszámnál minden kisebb szám megfelel); 10 → `1 3 7 9`; 100 → 40 darab.

**Továbbfejlesztés:** írd ki 2-től 30-ig minden számra, hány nála kisebb relatív prímje van. Melyik számoknál lesz ez éppen eggyel kevesebb, mint a szám?

---

## A.28 Palindromszámok

**Szint:** ★★ (25 pont) · **Megoldható:** a 07. fejezet után · **Jelvény:** Számjegyzsonglőr

Palindromszám az, amelyik visszafelé olvasva ugyanaz (121, 7, 9009). Írj `is_palindrome()` függvényt, és válaszold meg vele a két kérdést: hány palindromszám van 1 és 1000 között, és melyik a legnagyobb palindromszám, amely két kétjegyű szám szorzata?

**Minta kimenet:**

```text
1 és 1000 között 108 palindromszám van.
A legnagyobb palindromszorzat: 9009 = 91 * 99
```

**Segítség:** a számot szöveggé alakítva a megfordítás egyetlen szeletelés (5. fejezet). A második kérdés: két egymásba ágyazott ciklus és maximumkiválasztás; a szorzótényezőket is meg kell jegyezned.

**Továbbfejlesztés:** ugyanez két háromjegyű szám szorzatára (a válasz: 906609 = 913 · 993).

---

## A.29 Monty Hall-szimuláció

**Szint:** ★★★ (50 pont) · **Megoldható:** a 07. fejezet után · **Jelvény:** Szerencsejátékos

Egy tévés vetélkedőben három ajtó közül az egyik mögött autó van, a másik kettő mögött semmi. A játékos választ egy ajtót. A műsorvezető, aki tudja, hol az autó, a másik két ajtó közül kinyit egy üreset, majd megkérdezi: marad az első választásánál, vagy vált a másik csukott ajtóra? A legtöbb ember szerint mindegy. A feladat 1990-ben lett világhírű, amikor egy amerikai magazin rovatvezetője megírta a helyes választ, és olvasók ezrei (köztük matematikusok) tiltakoztak ellene.

Döntsd el szimulációval: játssz le 10 000 játékot úgy, hogy a játékos mindig marad, és 10 000-et úgy, hogy mindig vált. Írd ki, a játékok hány százalékában nyert.

**Minta kimenet:**

```text
Játékok száma: 10000
Marad az első ajtónál: 32.8% nyerés
Vált a másik ajtóra:   66.6% nyerés
```

**Ellenőrizd:** a két szám futtatásonként kicsit változik, de az első mindig 33, a második 67 körül van; a kettő összege nagyjából 100.

**Segítség:** írj `play()` függvényt, amely lejátszik egy játékot, és logikai értékkel adja vissza, nyert-e a játékos; a paramétere mondja meg, vált-e. Az ajtók legyenek az 1, 2, 3 számok. A műsorvezető olyan ajtót nyit ki, amely se nem a nyertes, se nem a játékosé; a váltás olyan ajtót jelent, amely se nem a játékos első választása, se nem a kinyitott.

**Továbbfejlesztés:** száz ajtóval a műsorvezető 98 üreset nyit ki. Mennyi most a két nyerési arány? Ha ezt látod, a háromajtós eredmény is érthetőbb lesz.

---

## A.30 Számok betűvel

**Szint:** ★★★ (50 pont) · **Megoldható:** a 07. fejezet után · **Jelvény:** Szómágus

Kérj be egy egész számot 0 és 999 között, és írd ki betűvel, ahogy egy számlára kerülne.

**Minta kimenet:**

```text
Egész szám 0 és 999 között: «999»
kilencszázkilencvenkilenc
```

**Ellenőrizd:**

| Szám | Mi az elvárt eredmény? |
|---|---|
| 0 | `nulla` |
| 10, 11, 12 | `tíz`, `tizenegy`, `tizenkettő` |
| 20, 21, 28 | `húsz`, `huszonegy`, `huszonnyolc` |
| 100, 101, 110 | `száz`, `százegy`, `száztíz` |
| 200, 222 | `kétszáz`, `kétszázhuszonkettő` |
| 305, 840 | `háromszázöt`, `nyolcszáznegyven` |

**Segítség:** két konstans lista kell (az egyesek és a tízesek nevei), az index maga a számjegy. Írj külön függvényt a százon aluli részre. A kivételek: a tíz és a húsz csak kereken hangzik így, különben `tizen…` és `huszon…`; az egyszáz helyett `száz`, a kettőszáz helyett `kétszáz` a szokásos alak.

**Továbbfejlesztés:** bővítsd 999 999-ig. Kétezer fölött a helyesírás az ezreseknél kötőjelet kér, ha az ezer után még áll valami: `kétezer-huszonhat`, de `ezerkilencszáz`.

---

## A.31 Hegycsúcsok

**Szint:** ★★ (25 pont) · **Megoldható:** a 08. fejezet után · **Jelvény:** Listaszelídítő

Egy túraútvonal mentén egyenlő távolságonként megmérték a tengerszint feletti magasságot. **Csúcs** az a mérési pont, amely mindkét szomszédjánál magasabb; az első és az utolsó pont nem lehet csúcs. Írd ki a csúcsok sorszámát és magasságát, majd a darabszámukat. A mérések méterben: `212, 340, 298, 415, 530, 487, 366, 402, 380, 611, 590, 455, 470, 318`.

**Minta kimenet:**

```text
2. mérés: 340 m
5. mérés: 530 m
8. mérés: 402 m
10. mérés: 611 m
13. mérés: 470 m
A csúcsok száma: 5
```

**Ellenőrizd:** kételemű listával a csúcsok száma 0, hiba nélkül; `[1, 2, 3, 4]` → 0 csúcs; `[1, 5, 5, 1]` → 0 csúcs (a fennsík nem csúcs).

**Segítség:** indexszel kell bejárni, mert a szomszédok is kellenek. Az index a második elemtől az utolsó előttiig megy, különben kifut a listából.

**Továbbfejlesztés:** keresd meg a legmélyebb völgyet (olyan pont, amely mindkét szomszédjánál alacsonyabb), és a leghosszabb emelkedőt (a legtöbb egymást követő, egyre magasabb mérés).

---

## A.32 Ki előtt áll a legtöbb magasabb?

**Szint:** ★★★ (50 pont) · **Megoldható:** a 09. fejezet után · **Jelvény:** Listaszelídítő

Nyolc ember áll sorban a pénztár előtt. A nevük a sor elejétől: `Bence, Lili, Ádám, Nóra, Máté, Kata, Zsolt, Emma`, a magasságuk centiméterben ugyanebben a sorrendben: `172, 181, 165, 178, 169, 185, 174, 160`. Írd ki mindenkiről, hány nála magasabb ember áll **előtte**, majd azt, ki előtt áll a legtöbb magasabb. Holtversenynél a sorban előrébb álló számít.

**Minta kimenet:**

```text
1. Bence (172 cm): 0
2. Lili (181 cm): 0
3. Ádám (165 cm): 2
4. Nóra (178 cm): 1
5. Máté (169 cm): 3
6. Kata (185 cm): 0
7. Zsolt (174 cm): 3
8. Emma (160 cm): 7
A legtöbb magasabb ember Emma előtt áll: 7
```

**Ellenőrizd:** ha Emma magasságát 190-re írod, a válasz: Máté, 3 (Zsolt előtt is három áll, de Máté van előrébb); ha mindenki egyforma magas, mindenkinél 0 áll.

**Segítség:** két párhuzamos lista (8.7 feladat) és két egymásba ágyazott ciklus: a belső megszámlálás csak az aktuális ember előtti indexeken megy végig. A külső ciklus közben maximumkiválasztás is fut.

**Továbbfejlesztés:** hány ember lát el a pénztárig? (Az lát el, aki előtt nem áll nála magasabb vagy vele egyforma magas ember.)

---

## A.33 Diákparlamenti választás

*(a 2013. májusi emelt szintű informatikaérettségi „Választások” feladata alapján, új adatokkal)*

**Szint:** ★★★ (50 pont) · **Megoldható:** a 11. fejezet után

Egy iskolában megválasztották a diákparlament képviselőit. Minden évfolyam egy képviselőt küld: azt a jelöltet, aki az évfolyamán a legtöbb szavazatot kapta. A jelöltek iskolai szervezetek (Zöld Suli, Sportkör, Diákrádió, Filmklub) színeiben vagy függetlenként indultak. Az eredmény a `votes.txt` fájlban van (a jegyzet `data` mappájában), soronként egy jelölt adataival:

```text
11;8;Orosz Kornél;Diákrádió
13;21;Urbán Luca;független
```

A mezők: évfolyam; a kapott szavazatok száma; a jelölt neve; a szervezet neve vagy a `független` szó. Minden tanuló egy jelöltre szavazhatott, a szavazásra jogosult tanulók száma 912. Készíts osztályt a jelölt adataihoz, olvasd be a fájlt objektumok listájába, és válaszolj a kérdésekre:

1. Hány jelölt indult a választáson?
2. Kérd be egy jelölt nevét, és írd ki, hány szavazatot kapott. Ha nincs ilyen nevű jelölt, ezt írd ki.
3. Hány tanuló szavazott, és ez a jogosultak hány százaléka (két tizedesjegyre)?
4. A leadott szavazatok hány százalékát kapták az egyes szervezetek jelöltjei együtt (két tizedesjegyre)? A függetlenek külön sorban szerepeljenek. A sorrend a fájlbeli első előfordulás sorrendje.
5. Ki kapta a legtöbb szavazatot? Holtversenynél minden érintettet írj ki, a szervezetével együtt.
6. Írd a `representatives.txt` fájlba a megválasztott képviselőket évfolyam szerint növekvő sorrendben: évfolyam, név, szervezet, pontosvesszővel elválasztva.

**Minta kimenet:**

```text
1. feladat: A választáson 23 jelölt indult.
2. feladat: Kérem egy jelölt nevét: «Illés Noel»
Illés Noel 45 szavazatot kapott.
3. feladat: A választáson 620 tanuló szavazott,
ez a jogosultak 67.98%-a.
4. feladat:
Diákrádió: 18.39%
független: 14.19%
Filmklub: 14.68%
Sportkör: 28.23%
Zöld Suli: 24.52%
5. feladat: A legtöbb szavazatot kapta:
Lengyel Sára (Zöld Suli), 52 szavazat
Pásztor Emília (Sportkör), 52 szavazat
6. feladat: Elkészült a representatives.txt fájl.
```

A `representatives.txt` tartalma:

```text
9;Deák Hanna;független
10;Illés Noel;Diákrádió
11;Lengyel Sára;Zöld Suli
12;Pásztor Emília;Sportkör
13;Vadász Zalán;Filmklub
```

**Ellenőrizd:** a 2. kérdésre `Kiss Pál` nevet adva: `Ilyen nevű jelölt nem indult.`; a 4. kérdés öt százaléka együtt 100 (a kerekítés miatt legfeljebb néhány századdal tér el); ha a fájl utolsó sorát kitörlöd, 22 jelölt marad, és a program ugyanúgy végigfut.

**Segítség:** a 4. és a 6. kérdés ugyanarra a mintára épül: előbb a különböző értékek listája (9.7 feladat), utána minden értékre egy belső algoritmus (összegzés, illetve maximumkiválasztás az adott évfolyamon belül). Az 5. kérdéshez két bejárás kell: az első megkeresi a legnagyobb szavazatszámot, a második kiírja mindenkit, akinek ennyi van.

**Továbbfejlesztés:** a szavazásra jogosultak számát kérd be, és ha kisebb a leadott szavazatok számánál, a program jelezze, hogy az adatok hibásak.

<!-- pdf-page-break -->

## Pontgyűjtő lap

Karikázd be a megoldott feladat pontszámát; a továbbfejlesztésért járó 5 pontot az utolsó oszlopba írd.

| Feladat | Megoldható | Szint | Pont | Bónusz |
|---|---|---|---|---|
| A.1 Téglatest | 02 | ★ | 10 | |
| A.2 Másodfokú egyenlet | 03 | ★★ | 25 | |
| A.3 Fuvardíj | 03 | ★★ | 25 | |
| A.4 Számjegyösszeg | 04 | ★ | 10 | |
| A.5 Legnagyobb közös osztó | 04 | ★★ | 25 | |
| A.6 Prímtényezők | 04 | ★★ | 25 | |
| A.7 Collatz-sorozat | 04 | ★★ | 25 | |
| A.8 Osztók | 05 | ★ | 10 | |
| A.9 Prímteszt | 05 | ★ | 10 | |
| A.10 Fibonacci-sorozat | 05 | ★ | 10 | |
| A.11 Faktoriális | 05 | ★ | 10 | |
| A.12 Számtani sorozat | 05 | ★ | 10 | |
| A.13 VAKÁCIÓ | 05 | ★ | 10 | |
| A.14 Tökéletes számok | 05 | ★★ | 25 | |
| A.15 Armstrong-számok | 05 | ★★ | 25 | |
| A.16 Számháromszögek | 05 | ★★ | 25 | |
| A.17 Pitagoraszi számhármasok | 05 | ★★ | 25 | |
| A.18 Kettes számrendszer | 05 | ★★ | 25 | |
| A.19 Jogosultságok bitekkel | 05 | ★★ | 25 | |
| A.20 Különböző karakterek | 06 | ★ | 10 | |
| A.21 A szultán börtöne | 06 | ★★ | 25 | |
| A.22 Monoton feltöltés | 06 | ★★ | 25 | |
| A.23 Anagramma | 06 | ★★ | 25 | |
| A.24 Száz év lottó | 06 | ★★ | 25 | |
| A.25 Prímek listája | 07 | ★★ | 25 | |
| A.26 Ikerprímek | 07 | ★★ | 25 | |
| A.27 Relatív prímek | 07 | ★★ | 25 | |
| A.28 Palindromszámok | 07 | ★★ | 25 | |
| A.29 Monty Hall-szimuláció | 07 | ★★★ | 50 | |
| A.30 Számok betűvel | 07 | ★★★ | 50 | |
| A.31 Hegycsúcsok | 08 | ★★ | 25 | |
| A.32 Ki előtt áll a legtöbb magasabb? | 09 | ★★★ | 50 | |
| A.33 Diákparlamenti választás | 11 | ★★★ | 50 | |
| **Összesen** | | | **790** | **165** |

## Jelvények

A jelvény akkor a tiéd, ha a hozzá tartozó feladatok mindegyike kész.

| Jelvény | Feladatok |
|---|---|
| **Prímvadász** | A.6 Prímtényezők, A.9 Prímteszt, A.25 Prímek listája, A.26 Ikerprímek |
| **Osztómester** | A.5 Legnagyobb közös osztó, A.8 Osztók, A.14 Tökéletes számok, A.27 Relatív prímek |
| **Számjegyzsonglőr** | A.4 Számjegyösszeg, A.15 Armstrong-számok, A.18 Kettes számrendszer, A.28 Palindromszámok |
| **Sorozatgyáros** | A.7 Collatz-sorozat, A.10 Fibonacci-sorozat, A.11 Faktoriális, A.12 Számtani sorozat |
| **Mértantudor** | A.1 Téglatest, A.2 Másodfokú egyenlet, A.17 Pitagoraszi számhármasok |
| **Szómágus** | A.13 VAKÁCIÓ, A.20 Különböző karakterek, A.23 Anagramma, A.30 Számok betűvel |
| **Listaszelídítő** | A.21 A szultán börtöne, A.22 Monoton feltöltés, A.31 Hegycsúcsok, A.32 Ki előtt áll a legtöbb magasabb? |
| **Szerencsejátékos** | A.24 Száz év lottó, A.29 Monty Hall-szimuláció |
| **Csúcstámadó** | mind a négy ★★★ feladat: A.29, A.30, A.32, A.33 |

## Szintek

Az összegyűjtött pontok alapján:

| Pont | Szint |
|---|---|
| 50 | Bemelegítő |
| 150 | Felfedező |
| 300 | Kódfejtő |
| 500 | Algoritmusépítő |
| 700 | Nagymester |

---

# B – Klasszikus programozási példák

| | |
|---|---|
| **Témakör** | felezéses keresés; FizzBuzz; maradékos trükk; Eratoszthenész szitája; Caesar-kód (`ord()`, `chr()`); egymásba ágyazott lista (amőba); elemek cseréje és buborékrendezés; bináris keresés; rekurzió; Hanoi tornyai; nyolc királynő |
| **Előfeltétel** | feladatonként más: a feladat fejében ott van, melyik fejezet után oldható meg |

Vannak feladatok, amelyeket a világ szinte minden programozója megírt egyszer: tankönyvekben, állásinterjúkon és versenyeken újra meg újra előkerülnek. Azért lettek klasszikusok, mert egy-egy **fontos gondolatot** mutatnak meg a lehető legkisebb programban. Ez a függelék tizenegyet gyűjt össze belőlük.

A feladatok felépítése a jegyzetét követi (cél, minta kimenet, új elem, működés, ellenőrzés), és mindegyik elején ott áll, **miért klasszikus**. Néhány feladat olyan eszközt is bevezet, amely a jegyzetből kimaradt, mert az alapvizsgához nem kell: az egymásba ágyazott listát (B.6), az elemek cseréjét és a rendezés megírását (B.7), a rekurziót (B.9–B.11).

---

## B.1 A gép találja ki a számot

**Megoldható:** a 04. fejezet után

**Miért klasszikus?** A számkitalálós játék (4.7 feladat) fordítottja: most te gondolsz egy számra, és a gép kérdez. A gép mindig a lehetséges számok **közepére** tippel, így minden válasz után a lehetőségek fele kiesik. Ez a felezés a programozás egyik leghasznosabb ötlete: ugyanerre épül a bináris keresés (B.8) és a telefonkönyv fellapozása is.

**Cél:** a program legfeljebb hét tippből kitalálja az 1 és 100 közötti számot, amelyre gondoltál.

**Minta kimenet** (a gondolt szám a 60):

```text
Gondolj egy számra 1 és 100 között!
Válaszok: k = kisebb, n = nagyobb, t = talált
1. tipp: 50. A számod? «n»
2. tipp: 75. A számod? «k»
3. tipp: 62. A számod? «k»
4. tipp: 56. A számod? «n»
5. tipp: 59. A számod? «x»
Csak k, n vagy t lehet a válasz.
5. tipp: 59. A számod? «n»
6. tipp: 60. A számod? «t»
Kitaláltam 6 tippből.
```

> **Új elem: felezés két határ között**
>
> A gép két változóban tartja, mettől meddig lehet még a szám. A tipp a kettő közepe; a válasz után az egyik határ a tipp mellé ugrik:
>
> ```python
> guess: int = (low + high) // 2
> if answer == "k":
>     high = guess - 1
> elif answer == "n":
>     low = guess + 1
> ```
>
> Száz számból egy felezés után legfeljebb 50 marad, utána 25, 12, 6, 3, 1: hét tipp mindig elég. Ezer számhoz tíz, egymillióhoz húsz tipp kell.

**Működés:**

1. Új fájl: `number_reader.py`. A két szélső érték legyen konstans; az alsó és a felső határ változója ezekről indul.
2. A ciklus addig fut, amíg nincs találat, és az alsó határ nem nagyobb a felsőnél.
3. A válasz lehet `k` (a gondolt szám kisebb a tippnél), `n` (nagyobb) vagy `t` (talált). Más válasznál a program figyelmeztet, és a tipp sorszáma nem nő.
4. Ha a két határ „átlépi egymást”, a válaszok ellentmondtak egymásnak: ilyen szám nincs.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A 60-ra gondolsz, és igazat válaszolsz | a minta szerinti tippek, a hatodik talál |
| Az 1-re, majd a 100-ra gondolsz | mindkettőt megtalálja, legfeljebb hét tippből |
| Mindig `n` a válaszod | a hetedik tipp a 100, utána: `Ilyen szám nincs. Valamelyik válasz nem volt igaz.` |
| A felső határt 1000-re írod | legfeljebb tíz tipp kell |

**Továbbfejlesztési lehetőségek:**

- A program a játék elején írja ki, legfeljebb hány tippre lesz szüksége. Ehhez számold meg ciklussal, hányszor felezhető a számok darabszáma.
- Kösd össze a 4.7 feladat programjával: a két „játékos” (a te tippelő algoritmusod és a gép gondolt száma) játsszon egymás ellen, emberi beavatkozás nélkül.

---

## B.2 FizzBuzz

**Megoldható:** a 05. fejezet után

**Miért klasszikus?** Eredetileg gyerekjáték az osztás gyakorlására: körben számolnak, de a hárommal osztható számok helyett „fizz”, az öttel oszthatók helyett „buzz” hangzik el. 2007 óta az állásinterjúk bemelegítő kérdéseként ismert: tízsoros program, mégis kiderül belőle, tudja-e valaki a ciklust, az elágazást és a maradékos osztást együtt használni.

**Cél:** a program kiírja a számokat 1-től 20-ig, de a hárommal oszthatók helyett `Fizz`, az öttel oszthatók helyett `Buzz`, a mindkettővel oszthatók helyett `FizzBuzz` áll.

**Minta kimenet:**

```text
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
16
17
Fizz
19
Buzz
```

> **Jó tudni: a csapda az ágak sorrendje**
>
> A többágú elágazásnak mindig csak az **első** igaz ága fut le (3. fejezet). Ha a hárommal való oszthatóság áll elöl, a 15 a `Fizz` ágba kerül, és a `FizzBuzz` soha nem jelenik meg. A legszűkebb feltételnek kell elöl állnia.

**Működés:**

1. Új fájl: `fizzbuzz.py`. A felső határ legyen konstans.
2. Számlálós ciklus 1-től a határig, benne négyágú elágazás.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta szerinti húsz sor |
| A határt 100-ra írod | a `FizzBuzz` hatszor jelenik meg (15, 30, 45, 60, 75, 90) |
| Az első két ágat megcseréled | a 15. sor `Fizz`: az ágak sorrendje számít |

**Továbbfejlesztési lehetőségek:**

- Oldd meg úgy, hogy a 15-tel való oszthatóságot nem vizsgálod külön: egy üres szövegből indulj, fűzd hozzá a `Fizz` és a `Buzz` szót, ha kell, és ha a szöveg üres maradt, a számot írd ki.
- Jöjjön hozzá a hetes: a héttel oszthatók helyett `Bazz` (a 21 `FizzBazz`, a 105 `FizzBuzzBazz`). Az előző megoldással ez egyetlen új elágazás.

---

## B.3 Kő–papír–olló maradékkal

**Megoldható:** a 06. fejezet után

**Miért klasszikus?** A játékot mindenki ismeri, és a 12. fejezet „A” feladatsorában meg is írtad: három feltétel dönti el, ki nyert. A klasszikus változat azt mutatja meg, hogy ha az adatokat **ügyes sorrendbe** teszed, a három feltétel helyett egyetlen számolás is elég.

**Cél:** egy kör kő–papír–olló a gép ellen; a nyertest egyetlen maradékos osztás dönti el.

**Minta kimenet:**

```text
Kő, papír vagy olló? «papír»
A gép választása: kő
Te nyertél.
```

> **Új elem: körbeérő sorrend és a maradék**
>
> A három lehetőség legyen listában, ebben a sorrendben: `["kő", "papír", "olló"]`. Így **mindegyik elemet a következő üti**: a követ (0) a papír (1), a papírt (1) az olló (2), az ollót (2) pedig a „körben következő” kő (0). A két index különbségének hármas maradéka megmondja az eredményt:
>
> ```python
> result: int = (player - computer) % 3
> ```
>
> Ha az eredmény 0, a két választás egyforma (döntetlen). Ha 1, a játékos választása a gépé után következik a körben, vagyis üti azt. Ha 2, a gép nyert. A Pythonban negatív szám maradéka sem negatív (`(0 - 2) % 3` értéke 1), ezért a kő és az olló esete is jól jön ki.
>
> Egy elem indexét a lista `index()` metódusa adja meg (9.8 feladat): `OPTIONS.index("papír")` értéke 1.

**Működés:**

1. Új fájl: `rock_paper_scissors.py`. A lehetőségek listája legyen konstans.
2. A játékos válaszát alakítsd kisbetűssé; ha nincs a listában, a program figyelmeztessen, és ne játsszon.
3. A gép **indexet** sorsol (0, 1 vagy 2), a kiírásnál a listából veszed a nevét.
4. Az eredményt a fenti képlet adja, háromágú elágazással írd ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Többször lefuttatod ugyanazzal a válasszal | mindhárom eredmény előfordul |
| Mind a kilenc párosítást végignézed (a gép választását ideiglenesen rögzítve) | a papír üti a követ, az olló a papírt, a kő az ollót; azonos választásnál döntetlen |
| A válaszod: `kavics` | `Csak ezt írhatod be: kő, papír, olló.` |
| A válaszod: `  OLLÓ ` | érvényes választás |

**Továbbfejlesztési lehetőségek:**

- A játék három nyert körig tartson, mint a 12. fejezetben.
- Öt lehetőséggel is működik a trükk: kő, papír, olló, gyík, Spock. Nézz utána a szabályoknak, találd meg a jó sorrendet, és azt, hogy az ötös maradék melyik értékei jelentenek nyerést.

---

## B.4 Eratoszthenész szitája

**Megoldható:** a 06. fejezet után

**Miért klasszikus?** Az egyik legrégebbi ma is használt algoritmus: Eratoszthenész görög tudós írta le a Kr. e. 3. században (ő volt az is, aki elsőként mérte meg a Föld kerületét). Azt mutatja meg, hogy néha gyorsabb **egyszerre mindent** kiszámolni, mint minden esetet külön megvizsgálni: itt egyetlen osztás sincs.

**Cél:** a program kiírja a prímszámokat 100-ig, osztás nélkül.

**Minta kimenet:**

```text
2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97 
100-ig 25 prímszám van.
```

> **Új elem: a szita**
>
> Írd fel a számokat 2-től 100-ig. A 2 prím: húzd ki az összes többszörösét. A következő ki nem húzott szám (a 3) prím: húzd ki a többszöröseit. Így tovább: ami a végén megmarad, az mind prím.
>
> A „kihúzva vagy sem” állapotot logikai lista tartja, amelyben az index maga a szám. A többszörösökön a `range()` harmadik paraméterével, a lépésközzel lehet végigmenni:
>
> ```python
> for multiple in range(number * number, LIMIT + 1, number):
>     is_prime[multiple] = False
> ```
>
> A kihúzás a szám négyzetétől indulhat, mert a kisebb többszöröseit egy korábbi, kisebb szám már kihúzta (a 3 · 2-t például a 2). Ugyanezért elég addig menni, amíg a szám négyzete nem nagyobb a határnál.

**Működés:**

1. Új fájl: `sieve.py`. A felső határ legyen konstans.
2. Tölts fel egy listát a határnál eggyel több `True` értékkel, majd a 0. és az 1. elemet állítsd hamisra (egyik sem prím).
3. A külső ciklus 2-től megy, amíg a szám négyzete nem nagyobb a határnál. Ha a szám még nincs kihúzva, a belső ciklus kihúzza a többszöröseit.
4. A végén járd be a listát, és írd ki azokat az indexeket, amelyeknél az érték igaz maradt; közben számold is meg őket.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta szerinti 25 prím |
| A határt 10-re írod | `2 3 5 7`, a darabszám 4 |
| A határt 1000-re írod | 168 prím |
| A határt 1 000 000-ra írod, és csak a darabszámot íratod ki | 78 498 prím, nagyjából egy másodperc alatt |

**Továbbfejlesztési lehetőségek:**

- Mérd össze az A.25 feladat programjával: melyik végez hamarabb 100 000-ig? Miért?
- Írd ki a prímeket tízesével egy sorba, mint az A.25 feladatban.

---

## B.5 Caesar-kód

**Megoldható:** a 07. fejezet után

**Miért klasszikus?** A legrégebbi ismert titkosítások egyike: az ókori források szerint Julius Caesar a leveleiben minden betűt az ábécében hárommal későbbi betűre cserélt. Ma már gyerekjáték feltörni (csak 25 lehetséges kulcs van), de ezen a feladaton tanulja meg mindenki, hogy a számítógép a **betűket is számként** tárolja.

**Cél:** a program a bekért szöveg betűit a megadott számú hellyel eltolja az ábécében, majd az eredményt vissza is fejti.

**Minta kimenet:**

```text
Szöveg: «Veni, vidi, vici!»
Eltolás: «3»
Titkosítva: Yhql, ylgl, ylfl!
Visszafejtve: Veni, vidi, vici!
```

> **Új elem: `ord()` és `chr()`**
>
> Minden karakternek van egy sorszáma (kódja). Az `ord()` függvény megadja egy karakter kódját, a `chr()` pedig a kódhoz tartozó karaktert:
>
> ```python
> print(ord("a"))
> print(ord("b"))
> print(chr(100))
> ```
>
> ```text
> 97
> 98
> d
> ```
>
> Az angol ábécé kisbetűinek kódjai sorban követik egymást (97-től 122-ig), a nagybetűké is (65-től 90-ig). Egy kisbetű **helye az ábécében** ezért `ord(char) - ord("a")`: az `a` a 0., a `z` a 25. Az eltolás után a 26-os maradék gondoskodik arról, hogy a `z` után újra az `a` következzen:
>
> ```python
> position: int = ord(char) - ord("a")
> shifted: str = chr(ord("a") + (position + shift) % 26)
> ```

**Működés:**

1. Új fájl: `caesar.py`. Írj `shift_char()` függvényt, amely egy karaktert és az eltolást kapja, és az eltolt karaktert adja vissza. A kisbetűt kisbetűre, a nagybetűt nagybetűre cseréli, minden más karaktert (szóköz, írásjel, számjegy, ékezetes betű) változatlanul hagy.
2. Azt, hogy egy karakter angol kisbetű-e, két összehasonlítás dönti el: `"a" <= char and char <= "z"`. A karakterek összehasonlítása a kódjuk szerint történik.
3. Írj `encode()` függvényt, amely a szöveg minden karakterére meghívja az előzőt, és az eredményt összefűzi.
4. A visszafejtéshez nem kell külön függvény: ugyanaz a titkosítás, **negatív** eltolással.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A szöveg `Zebra`, az eltolás 1 | `Afcsb`: a `Z` után az `A` következik, a nagybetű nagybetű marad |
| A szöveg `Hello`, az eltolás 13 | `Uryyb` |
| A szöveg `Hello`, az eltolás −3 | `Ebiil`, visszafejtve `Hello` |
| Az eltolás 26 | a titkosított szöveg azonos az eredetivel |
| A szöveg `Árvíztűrő tükörfúrógép`, az eltolás 5 | `Áwaíeyűwő yüpöwkúwóléu`: az ékezetes betűk a helyükön maradtak |

**Továbbfejlesztési lehetőségek:**

- A 13-as eltolásnak saját neve van (ROT13): kétszer egymás után alkalmazva az eredeti szöveget adja vissza. Miért?
- Feltörés: írd ki a titkosított szöveget mind a 25 lehetséges eltolással visszafejtve, és keresd meg szemmel az értelmeset.
- Magyar ábécével: a betűk legyenek egy konstans szövegben (`"aábcdeé…"`), a betű helye a `find()` metódussal kapható meg (5. fejezet), a maradék pedig a szöveg hosszával számol. Így az `ord()` és a `chr()` nem is kell.

---

## B.6 Amőba 3 × 3-as táblán

**Megoldható:** a 07. fejezet után

**Miért klasszikus?** A háromszor hármas amőba (angolul tic-tac-toe) a legkisebb „igazi” táblajáték: van tábla, vannak szabályos és szabálytalan lépések, van győzelem és döntetlen. Aki ezt megírta, annak a nagyobb táblás játékok (torpedó, aknakereső, négy a nyerő) már csak méretben különböznek.

**Cél:** két játékos felváltva tesz `X` és `O` jelet a táblára; a program kirajzolja a táblát, ellenőrzi a lépést, és felismeri a győzelmet és a döntetlent.

**Minta kimenet** (a játék vége):

```text
O következik.
Sor: «3»
Oszlop: «3»
  1 2 3
1 O X .
2 . X .
3 . . O
X következik.
Sor: «3»
Oszlop: «2»
  1 2 3
1 O X .
2 . X .
3 . X O
X nyert!
```

> **Új elem: lista a listában**
>
> A lista elemei maguk is lehetnek listák. A tábla három sor, minden sor háromelemű lista:
>
> ```python
> board: list[list[str]] = [
>     [".", ".", "."],
>     [".", ".", "."],
>     [".", ".", "."],
> ]
> ```
>
> Egy mezőt **két index** ér el: az első a sort, a második a soron belüli oszlopot választja ki. A `board[0]` az egész felső sor, a `board[0][2]` a jobb felső mező, a `board[1][1]` a középső. Az indexek itt is 0-tól indulnak, a játékos viszont 1-től számol: a bekért számból egyet le kell vonni.
>
> A kirajzoláshoz két egymásba ágyazott ciklus kell: a külső a sorokon, a belső az oszlopokon megy végig.

**Működés:**

1. Új fájl: `tic_tac_toe.py`. Az üres mező jele legyen konstans.
2. `print_board()` függvény: kiírja a táblát az oszlopok és a sorok sorszámával.
3. `read_position()` függvény: addig kérdez, amíg a válasz 1, 2 vagy 3 nem lesz, és az indexet (0, 1 vagy 2) adja vissza.
4. `is_winner()` függvény: a táblát és egy jelet kap, és megmondja, van-e a jelből három egy vonalban. Nyolc vonal van: három sor, három oszlop, két átló. A sorok és az oszlopok egy ciklussal vizsgálhatók, a két átló külön.
5. `play()` függvény: a játék ciklusa. Ha a választott mező foglalt, ugyanaz a játékos újra próbálkozik. Sikeres lépés után jön a kirajzolás, majd a győzelem és a döntetlen vizsgálata (döntetlen, ha a kilencedik lépés után sincs győztes); ha a játéknak nincs vége, a másik játékos következik.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az `X` kirak egy teljes sort, majd új játékban egy oszlopot, egy átlót és a másik átlót | mind a négy esetben `X nyert!` |
| Az `O` rak ki három jelet egy vonalban | `O nyert!` |
| Foglalt mezőre lépsz | `Ez a mező foglalt.`, és ugyanaz a játékos jön újra |
| Sornak 5-öt vagy betűt írsz | `1, 2 vagy 3 lehet.`, a program nem áll le |
| Betelik a tábla győztes nélkül | `Döntetlen.` |

**Továbbfejlesztési lehetőségek:**

- Az `O` helyett a gép lépjen: sorsoljon véletlen üres mezőt.
- Okosabb gép: ha egy lépéssel nyerhet, nyerjen; ha a játékos nyerne a következő lépéssel, akadályozza meg; különben a közepet, utána a sarkokat válassza. (Hibátlan játékkal ez a játék mindig döntetlen.)
- A tábla mérete legyen konstans, és a győzelem vizsgálata is ciklusokkal történjen, hogy 4 × 4-es táblán is működjön.

---

## B.7 Buborékrendezés

**Megoldható:** a 08. fejezet után

**Miért klasszikus?** A jegyzetben a listát a `sort()` metódus rendezte, és ez a gyakorlatban így is marad. De hogyan rendez a gép? A buborékrendezés a legegyszerűbb válasz: csak **szomszédos** elemeket hasonlít össze és cserél meg. Lassú, élesben senki sem használja, mégis mindenki ezen érti meg először, mit jelent rendezni.

**Cél:** a program növekvő sorrendbe rendez egy listát a `sort()` használata nélkül, és minden kör után megmutatja az állást.

**Minta kimenet:**

```text
Rendezés előtt: [34, 12, 45, 7, 29, 18]
A kör végén:    [12, 34, 7, 29, 18, 45]
A kör végén:    [12, 7, 29, 18, 34, 45]
A kör végén:    [7, 12, 18, 29, 34, 45]
A kör végén:    [7, 12, 18, 29, 34, 45]
A kör végén:    [7, 12, 18, 29, 34, 45]
Rendezés után:  [7, 12, 18, 29, 34, 45]
```

> **Új elem: két elem cseréje**
>
> Két változó értékét nem lehet két értékadással megcserélni, mert az első értékadás felülírja az egyik értéket. Kell egy harmadik, ideiglenes változó, ahogy két pohár tartalmának megcseréléséhez is kell egy harmadik pohár:
>
> ```python
> temp: int = numbers[i]
> numbers[i] = numbers[i + 1]
> numbers[i + 1] = temp
> ```

> **Új elem: a buborékrendezés**
>
> Menj végig a listán, és ha két szomszédos elem rossz sorrendben áll, cseréld meg őket. Egy ilyen kör végére a **legnagyobb elem** a lista végére kerül (felszáll, mint a buborék). A következő körnek az utolsó elemmel már nem kell foglalkoznia, az azutáninak az utolsó kettővel sem:
>
> ```python
> for last in range(len(numbers) - 1, 0, -1):
>     for i in range(last):
>         if numbers[i] > numbers[i + 1]:
>             …
> ```
>
> A külső ciklus változója azt mutatja, meddig tart a még rendezetlen rész; a belső ciklus eddig hasonlítja össze a szomszédokat.

**Működés:**

1. Új fájl: `bubble_sort.py`. A lista: `34, 12, 45, 7, 29, 18`.
2. Írd meg a két egymásba ágyazott ciklust a cserével.
3. A külső ciklus minden köre után írd ki a listát. Kövesd a mintán, hogyan vándorol előbb a 45, aztán a 34 a helyére.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta szerinti hét sor |
| A lista már rendezett: `[1, 2, 3, 4, 5, 6]` | minden kör után ugyanaz a lista, hiba nélkül |
| A lista fordított: `[6, 5, 4, 3, 2, 1]` | a végén rendezett; ez a legtöbb cserét kívánó eset (15 csere) |
| A lista egyelemű vagy üres | a program hiba nélkül lefut |
| A `>` jelet `<` jelre cseréled | csökkenő sorrend |

**Továbbfejlesztési lehetőségek:**

- A mintán a harmadik kör után a lista már rendezett, a program mégis fut tovább. Jelzőváltozóval (9.4 feladat) figyeld, volt-e csere a körben, és ha nem volt, lépj ki.
- Számold meg az összehasonlításokat és a cseréket. Hatelemű listánál 15 összehasonlítás van; mennyi ezereleműnél?
- Rendezz neveket ábécésorrendbe, majd objektumok listáját az egyik adattagjuk szerint (10. fejezet).

---

## B.8 Bináris keresés

**Megoldható:** a 09. fejezet után

**Miért klasszikus?** A lineáris keresés (9.6 feladat) sorban megnéz minden elemet: ezer elemnél akár ezer összehasonlítás. Ha a lista **rendezett**, a B.1 feladat felezése itt is működik, és ezer elemhez tíz, egymillióhoz húsz összehasonlítás elég. Az adatbázisok és a keresők gyorsasága végső soron ezen az ötleten múlik.

**Cél:** a program egy rendezett, ezerelemű listában keres meg egy számot kétféleképpen, és kiírja, melyik módszernek hány összehasonlítás kellett.

**Minta kimenet:**

```text
Melyik számot keressem? «2025»
Lineáris keresés: 675 összehasonlítás
Bináris keresés: 8 összehasonlítás
A szám indexe: 674
```

**Egy másik futtatás:**

```text
Melyik számot keressem? «2026»
Lineáris keresés: 1000 összehasonlítás
Bináris keresés: 10 összehasonlítás
Nincs ilyen szám a listában.
```

> **Új elem: bináris keresés**
>
> Két index jelöli, a lista melyik szakaszán lehet még a keresett elem. A középső elemet megnézve három eset van: megtaláltuk; a keresett érték nagyobb, tehát a szakasz bal fele eldobható; vagy kisebb, tehát a jobb fele.
>
> ```python
> low: int = 0
> high: int = len(items) - 1
> while low <= high:
>     middle: int = (low + high) // 2
>     if items[middle] == target:
>         return middle
>     if items[middle] < target:
>         low = middle + 1
>     else:
>         high = middle - 1
> return -1
> ```
>
> Ha a két index „átlépi egymást”, a szakasz elfogyott: nincs ilyen elem, az eredmény −1, ahogy a lineáris keresésnél. A módszer **csak rendezett** listán működik: rendezetlen listán hibás eredményt ad, hibaüzenet nélkül.

**Működés:**

1. Új fájl: `binary_search.py`. A listát ciklussal töltsd fel a hárommal osztható számokkal 3-tól 3000-ig (ezer elem, növekvő sorrendben).
2. Írj `linear_search()` és `binary_search()` függvényt: mindkettő a listát és a keresett értéket kapja, és az indexet vagy −1-et ad vissza. Mindkettő számolja az összehasonlításokat (hányszor nézett meg egy listaelemet), és visszatérés előtt írja ki a számukat.
3. A főprogram bekéri a keresett számot, meghívja mindkét függvényt, és kiírja az eredményt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A keresett szám a 3 (a lista első eleme) | lineáris: 1, bináris: 9 összehasonlítás; az index 0 |
| A keresett szám a 3000 (az utolsó elem) | lineáris: 1000, bináris: 10 összehasonlítás; az index 999 |
| A keresett szám a 2026 | nincs a listában; a bináris keresés ezt 10 összehasonlításból tudja |
| Bármilyen szám | a bináris keresés soha nem használ 10-nél több összehasonlítást |

**Továbbfejlesztési lehetőségek:**

- Az első sor tanulsága: a lista elején álló elemet a lineáris keresés találja meg hamarabb. Gondold végig, mikor éri meg mégis a bináris.
- Növeld a listát egymillió eleműre, és nézd meg a két számot a legrosszabb esetben.
- Keress nevet egy rendezett névsorban: a szövegek összehasonlítása ugyanúgy működik (az ékezetes betűkkel vigyázz, lásd a 6. fejezetet).

---

## B.9 Rekurzió: faktoriális és Fibonacci

**Megoldható:** a 07. fejezet után

**Miért klasszikus?** Egy függvény nemcsak más függvényeket hívhat meg, hanem **önmagát** is. Ez a rekurzió: a feladatot ugyanannak a feladatnak egy kisebb változatára vezetjük vissza. Elsőre furcsa, de sok feladat (mappák bejárása, fák rajzolása, a következő két klasszikus) így a legegyszerűbb. A faktoriális és a Fibonacci-sorozat a két szokásos első példa.

**Cél:** a program rekurzív függvénnyel számol faktoriálist és Fibonacci-számot.

**Minta kimenet:**

```text
5! = 120
20! = 2432902008176640000
A 10. Fibonacci-szám: 55
A 30. Fibonacci-szám: 832040
```

> **Új elem: rekurzív függvény**
>
> Az 5! kiszámolható úgy is, hogy 5 · 4!, a 4! pedig 4 · 3!, és így tovább. Az 1! értékét viszont már tudjuk: 1. A függvény pontosan ezt írja le:
>
> ```python
> def factorial(number: int) -> int:
>     if number <= 1:
>         return 1
>     return number * factorial(number - 1)
> ```
>
> Minden rekurzív függvénynek két része van. Az **alapeset** (base case) az a legkisebb feladat, amelyre a válasz közvetlenül megadható: itt az `if` ága. A **rekurzív lépés** a feladatot egy kisebbre vezeti vissza, és közben mindig **közelebb kerül** az alapesethez: itt a paraméter eggyel csökken. Ha az alapeset hiányzik, vagy a hívások nem közelednek hozzá, a függvény vég nélkül hívná önmagát; a Python ezt nagyjából ezer egymásba ágyazott hívás után `RecursionError` hibával megállítja.

**Működés:**

1. Új fájl: `recursion.py`. Írd meg a `factorial()` függvényt a fenti minta szerint.
2. Írj `fibonacci()` függvényt, amely a sorozat adott sorszámú tagját adja vissza (A.10 feladat). Az alapeset: az 1. és a 2. tag értéke 1. A rekurzív lépés: a tag az előző kettő összege, vagyis a függvény **kétszer** hívja meg önmagát.
3. A főprogram írja ki a minta szerinti négy értéket.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta szerinti négy sor |
| `factorial(0)` | 1 |
| A `factorial()` függvényből kiveszed az alapesetet (az `if` két sorát) | `RecursionError` |
| `factorial(2000)` | `RecursionError`: ennyi egymásba ágyazott hívást a Python nem enged; ciklussal (A.11 feladat) ugyanez gond nélkül megy |
| `fibonacci(35)`, majd `fibonacci(40)` | jó eredmény (9227465 és 102334155), de a másodikra már másodpercekig kell várni |

> **Jó tudni: a rekurzió nem mindig jó ötlet**
>
> A `fibonacci(30)` kiszámolásához a függvény 1 664 079-szer fut le, mert ugyanazokat a tagokat újra meg újra kiszámolja (a `fibonacci(28)` értékét például kétszer, a `fibonacci(27)` értékét háromszor). Ciklussal ugyanehhez 30 lépés kell. A rekurzió ott jó választás, ahol a feladat természeténél fogva ilyen szerkezetű, és nem számoljuk ki ugyanazt sokszor: ilyen a következő feladat.

**Továbbfejlesztési lehetőségek:**

- Számold meg egy modulszintű változóval vagy listával, hányszor fut le a `fibonacci()` függvény a 10., a 20. és a 30. tagnál.
- Írj rekurzív függvényt a számjegyösszegre (A.4 feladat): az alapeset az egyjegyű szám, a rekurzív lépés az utolsó számjegy plusz a maradék szám számjegyösszege.
- Írj rekurzív függvényt, amely megfordít egy szöveget: az üres szöveg fordítottja üres, különben az utolsó karakter és a maradék fordítottja.

---

## B.10 Hanoi tornyai

**Megoldható:** a B.9 feladat után

**Miért klasszikus?** A játékot Édouard Lucas francia matematikus adta ki 1883-ban, egy legendával együtt: egy távoli templomban a szerzetesek 64 aranykorongot raknak át egyik rúdról a másikra, és amikor végeznek, véget ér a világ. A feladat azért került be minden programozástankönyvbe, mert ciklussal nehéz megoldani, rekurzióval viszont **öt sor**.

A szabályok: három rúd van (A, B, C). Az A rúdon korongok állnak nagyság szerint, alul a legnagyobb. Egyszerre egy korongot lehet áttenni, mindig csak egy rúd legfelső korongját, és nagyobb korong soha nem kerülhet kisebbre. A cél az egész tornyot átrakni a C rúdra.

**Cél:** a program kiírja, milyen lépésekkel rakható át a torony, és hány lépés kell hozzá.

**Minta kimenet:**

```text
Hány korong legyen? «3»
1. korong: A -> C
2. korong: A -> B
1. korong: C -> B
3. korong: A -> C
1. korong: B -> A
2. korong: B -> C
1. korong: A -> C
Lépések száma: 7
```

> **Új elem: a megoldás önmagára épül**
>
> Hogyan kerül át a legnagyobb korong az A rúdról a C rúdra? Csak úgy, ha a fölötte lévő **összes többi** korong addigra a B rúdon áll. Tehát:
>
> 1. a felső *n* − 1 korongot át kell rakni az A rúdról a B rúdra (a C a segédrúd);
> 2. a legnagyobb korongot át kell tenni az A rúdról a C rúdra;
> 3. az *n* − 1 korongot át kell rakni a B rúdról a C rúdra (most az A a segédrúd).
>
> Az 1. és a 3. lépés ugyanaz a feladat eggyel kevesebb koronggal: ez a rekurzív lépés. Az alapeset: nulla korongot nem kell mozgatni.
>
> ```python
> def move(count: int, source: str, target: str, spare: str) -> int:
>     if count == 0:
>         return 0
>     moves: int = move(count - 1, source, spare, target)
>     print(f"{count}. korong: {source} -> {target}")
>     moves += 1
>     moves += move(count - 1, spare, target, source)
>     return moves
> ```
>
> A függvény a lépések számát adja vissza: az első rész lépései, plusz a legnagyobb korong egy lépése, plusz a harmadik rész lépései. A korongok sorszáma a méretük: az 1. a legkisebb.

**Működés:**

1. Új fájl: `hanoi.py`. Írd meg a `move()` függvényt.
2. A főprogram kérje be a korongok számát, hívja meg a függvényt az `"A"`, `"C"`, `"B"` rudakkal (honnan, hová, segédrúd), és írja ki a lépések számát.
3. Három érmével vagy három különböző méretű papírkoronggal játszd le a kiírt lépéseket.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 3 korong | a minta szerinti hét lépés |
| 1, 2 és 4 korong | 1, 3 és 15 lépés |
| 10 korong | 1023 lépés |
| 0 korong | `Lépések száma: 0`, egyetlen lépés kiírása nélkül |

A lépések száma *n* korongnál 2ⁿ − 1: minden újabb korong megduplázza a munkát, és hozzáad egyet. A legenda 64 korongjához 18 446 744 073 709 551 615 lépés kell. Ha a szerzetesek másodpercenként egy korongot tesznek át, ez nagyjából 585 milliárd év.

**Továbbfejlesztési lehetőségek:**

- Készíts változatot, amely nem írja ki a lépéseket, csak megszámolja őket, és nézd meg, hány korongig kapsz választ néhány másodpercen belül.
- Tartsd nyilván a három rúd tartalmát három listában (a lista vége a rúd teteje: `append()` és `pop()`), és minden lépés után rajzold ki az állást.
- Ellenőrizd a 2ⁿ − 1 képletet 1-től 20 korongig: a program írja ki egymás mellé a megszámolt és a képlettel kapott értéket.

---

## B.11 Nyolc királynő

**Megoldható:** a B.10 feladat után

**Miért klasszikus?** Max Bezzel sakkfeladvány-szerző 1848-ban tette fel a kérdést: el lehet-e helyezni nyolc királynőt a sakktáblán úgy, hogy egyik se üsse a másikat? (A királynő vízszintesen, függőlegesen és átlósan is üt.) A feladat a **visszalépéses keresés** (backtracking) tankönyvi példája: lépésről lépésre építjük a megoldást, és ha zsákutcába jutunk, visszalépünk az utolsó döntésig, és mást próbálunk. Így old meg a gép sudokut és labirintust is.

**Cél:** a program kirajzolja az első megoldást, és megszámolja az összeset.

**Minta kimenet:**

```text
Q . . . . . . . 
. . . . Q . . . 
. . . . . . . Q 
. . . . . Q . . 
. . Q . . . . . 
. . . . . . Q . 
. Q . . . . . . 
. . . Q . . . . 
Megoldások száma: 92
```

> **Új elem: visszalépéses keresés**
>
> Minden sorba pontosan egy királynő kerül, ezért elég egy lista: az *i*. eleme azt mondja meg, hogy az *i*. sor királynője **melyik oszlopban** áll. A minta megoldása: `[0, 4, 7, 5, 2, 6, 1, 3]`.
>
> A sorokat felülről lefelé töltjük ki. A következő sorban sorra próbáljuk az oszlopokat; ha egy mező biztonságos, odatesszük a királynőt (`append()`), és a **következő sorral** folytatjuk (ez a rekurzív hívás). Amikor a hívás visszatér, a királynőt levesszük (`pop()`), és a következő oszlopot próbáljuk: ez a visszalépés.
>
> ```python
> def place(columns: list[int], found: int) -> int:
>     if len(columns) == SIZE:
>         if found == 0:
>             print_board(columns)
>         return found + 1
>     for column in range(SIZE):
>         if is_safe(columns, column):
>             columns.append(column)
>             found = place(columns, found)
>             columns.pop()
>     return found
> ```
>
> Az alapeset: ha a lista már nyolcelemű, megoldást találtunk. A `found` paraméter az eddig talált megoldások száma: a függvény ezt kapja meg, és a megnövelt értéket adja vissza.

**Működés:**

1. Új fájl: `queens.py`. A tábla mérete legyen konstans.
2. `is_safe()` függvény: megkapja az eddigi királynők listáját és a kipróbálandó oszlopot, és megmondja, biztonságos-e a mező a **következő** sorban (a sor indexe a lista hossza). A mező nem biztonságos, ha egy korábbi királynő ugyanabban az oszlopban áll, vagy átlósan üti. Két mező akkor van egy átlón, ha az oszlopaik távolsága egyenlő a soraik távolságával; a távolsághoz az `abs()` beépített függvény kell, amely egy szám abszolút értékét adja.
3. `print_board()` függvény: soronként kiírja a táblát; a királynő jele `Q`, az üres mezőé pont.
4. `place()` függvény a fenti minta szerint. A főprogram üres listával és 0 találattal hívja meg, és kiírja az eredményt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta szerinti tábla és 92 megoldás |
| A kirajzolt táblán ellenőrzöd a királynőket | minden sorban és oszlopban egy áll, és egyetlen átlón sincs kettő |
| A méretet 4-re írod | 2 megoldás; az első: a királynők a 2., a 4., az 1. és a 3. oszlopban |
| A méretet 6-ra írod | 4 megoldás |
| A méretet 3-ra írod | 0 megoldás, tábla nélkül |

**Továbbfejlesztési lehetőségek:**

- Rajzold ki mind a 92 megoldást sorszámozva, üres sorral elválasztva.
- A 92 megoldásból csak 12 különbözik igazán: a többi ezek elforgatása vagy tükrözése. Gyűjtsd listába a megoldásokat, és keresd meg az első megoldás tükörképét (az oszlopok sorrendje megfordul) a többi között.
- Mérd meg, mekkora tábláig kapsz eredményt egy percen belül. A megoldások száma gyorsan nő: 10 × 10-es táblán 724, 12 × 12-esen 14 200.

---

# C – Teknőcgrafika

| | |
|---|---|
| **Témakör** | a `turtle` modul: mozgás és fordulás; sokszög ciklussal; csillag, spirál; toll, szín, kitöltés; koordináták; kör és körív; mandala ismétléssel; saját alakzat függvényben; véletlen; rekurzív fa; több teknőc mint objektum |
| **Előfeltétel** | 05. fejezet: `for` ciklus, `range()`; a későbbi feladatoknál a feladat fejében jelzett fejezet |

A teknőcgrafika ötlete az 1960-as évek végéről, a gyerekeknek tervezett Logo programozási nyelvből származik: egy képzeletbeli teknőc mászkál a rajzlapon, a farkához tollat kötöttek, és ahol jár, vonalat húz. A teknőc csak néhány parancsot ért (menj előre, fordulj), mégis bármit meg lehet vele rajzoltatni, mert a parancsokat **ciklusba és függvénybe** lehet szervezni.

Ezért jó gyakorlóterep: ugyanazokat az eszközöket használod, mint a jegyzetben, de az eredmény nem szöveg a terminálban, hanem rajz, amelyen **látszik**, mit csinál a ciklus. Ha a programban hiba van, a rajz is megmutatja, hol.

A `turtle` modul a Pythonnal együtt települ (Windowson és macOS-en biztosan; Linuxon előfordul, hogy a `python3-tk` csomagot külön kell feltenni). A rajz külön ablakban jelenik meg.

**Olvasnivaló a függelékhez:** [turtle — Turtle graphics](https://docs.python.org/3/library/turtle.html) (a modul hivatalos leírása az összes paranccsal, angolul).

> **Jó tudni: a fájl neve ne legyen `turtle.py`**
>
> Ugyanaz a csapda, mint a `random.py` esetében (4. fejezet): ha a saját fájlodat `turtle.py` néven mented, az `import turtle` a te fájlodat tölti be a modul helyett, és a program érthetetlen hibával leáll. A feladatok mindig megadják a javasolt fájlnevet.

---

## C.1 Az első vonal

**Megoldható:** a 05. fejezet után (ez a feladat akár a 01. után is)

**Cél:** megnyílik a rajzablak, és a teknőc két vonalat húz derékszögben.

<p class="figure"><img src="img/turtle/first_line.png" alt="Két vonal derékszögben, a végén a teknőc" width="170"></p>

> **Új elem: a `turtle` modul alapparancsai**
>
> ```python
> import turtle
>
> turtle.shape("turtle")
> turtle.forward(150)
> turtle.left(90)
> turtle.forward(100)
> turtle.done()
> ```
>
> - A teknőc a rajzlap **közepén** indul, és **jobbra** néz.
> - A `forward()` előre küldi a megadott számú képponttal, közben vonalat húz. A párja a `backward()`.
> - A `left()` balra, a `right()` jobbra fordítja helyben, a megadott számú fokkal. A fordulás nem rajzol.
> - A `shape("turtle")` csak a külsejét változtatja meg: nélküle a teknőc egy kis nyílhegy.
> - A `done()` mindig az **utolsó** sor: nyitva tartja az ablakot, amíg be nem zárod. Nélküle az ablak a rajz végén azonnal eltűnik.

**Működés:**

1. Új mappa: `turtle_drawings`, benne új fájl: `first_line.py`.
2. Gépeld be a fenti programot, és futtasd. A rajzablak a VS Code ablaka mögé is kerülhet: keresd a tálcán.
3. A program addig fut, amíg az ablakot be nem zárod.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | egy vízszintes vonal jobbra, a végén egy rövidebb felfelé; a teknőc felfelé néz |
| A `left` helyére `right` kerül | a második vonal lefelé megy |
| Kiveszed a `turtle.done()` sort | a rajz elkészül, de az ablak rögtön bezárul |
| A fordulás 90 helyett 45 fok | a második vonal ferdén, jobbra felfelé megy |

**Továbbfejlesztési lehetőségek:**

- Rajzolj lépcsőt: három lépcsőfok, mindegyik 50 képpont széles és 50 magas.
- Rajzold meg a monogramod egyik betűjét egyetlen vonallal.

---

## C.2 Négyzet

**Megoldható:** a 05. fejezet után

**Cél:** a teknőc négyzetet rajzol, és oda ér vissza, ahonnan indult.

<p class="figure"><img src="img/turtle/square.png" alt="Négyzet, a bal alsó sarkában a teknőc" width="170"></p>

> **Új elem: az ismétlődő lépések ciklusba kerülnek**
>
> A négyzet négyszer ugyanaz: egy oldal, utána egy derékszögű fordulás. Nyolc sor helyett egy kétsoros ciklus:
>
> ```python
> for i in range(4):
>     turtle.forward(SIDE)
>     turtle.left(90)
> ```
>
> A negyedik fordulás után a teknőc ugyanott áll és ugyanarra néz, mint induláskor. Ez később fontos lesz: az ilyen alakzatot bárhányszor egymás után lehet rajzoltatni.

**Működés:**

1. Új fájl: `square.py`. Az oldalhossz legyen konstans (150).
2. A ciklus előtt az `import` és a `shape()`, a ciklus után a `done()` áll.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | négyzet; a teknőc a bal alsó sarokban áll, és jobbra néz |
| Az oldalhosszt 50-re írod | kisebb négyzet, más módosítás nélkül |
| A ciklus háromszor fut | a négyzet bal oldala hiányzik |
| A fordulás 90 helyett 120 fok, és a ciklus háromszor fut | szabályos háromszög |

**Továbbfejlesztési lehetőségek:**

- Rajzolj téglalapot: a ciklus kétszer fut, és egy körben két oldal van.
- Rajzolj egymás mellé három négyzetet úgy, hogy a ciklus köré egy másik ciklust teszel, és a négyzetek között a teknőc előrébb megy.

---

## C.3 Sokszögek

**Megoldható:** a 05. fejezet után

**Cél:** a program bekéri az oldalak számát, és megrajzolja a szabályos sokszöget.

<p class="figure"><img src="img/turtle/polygon.png" alt="Szabályos hatszög" width="190"></p>

> **Új elem: a fordulás szöge kiszámolható**
>
> Mire a teknőc körbeér egy zárt alakzaton, összesen egy teljes fordulatot tesz: **360 fokot**. Ha az alakzatnak *n* egyforma oldala van, minden saroknál ennek az *n*-ed részét fordul:
>
> ```python
> angle: float = 360 / sides
> ```
>
> A háromszögnél ez 120, a négyzetnél 90, a hatszögnél 60 fok. Az osztás eredménye `float`: a hétszögnél a szög nem egész szám, és a teknőc ezzel is pontosan fordul.

**Működés:**

1. Új fájl: `polygon.py`. Az oldalhossz konstans (100), az oldalak számát a program a terminálban kéri be.
2. Számold ki a szöget, és a ciklus annyiszor fusson, ahány oldal van.

**Minta kimenet** (a terminálban; a rajz a fenti hatszög):

```text
Hány oldala legyen a sokszögnek? «6»
```

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A válasz 3, 4, 5, 6 | háromszög, négyzet, ötszög, hatszög; a teknőc mindig a kiindulópontra ér vissza |
| A válasz 7 | hétszög, a vonal a végén pontosan záródik |
| A válasz 36 | szinte kör, de nagy: kilóghat az ablakból. Az oldalhosszt csökkentsd 15-re |

**Továbbfejlesztési lehetőségek:**

- Az oldalhossz függjön az oldalak számától úgy, hogy a kerület mindig 600 képpont legyen.
- Sokszögcsalád: bekérés helyett egy külső ciklus rajzolja meg egymásra az összes sokszöget a háromszögtől a nyolcszögig, közös alsó oldallal:

<p class="figure"><img src="img/turtle/polygons.png" alt="Hat sokszög közös alsó oldallal, a háromszögtől a nyolcszögig" width="190"></p>

---

## C.4 Csillag

**Megoldható:** a 05. fejezet után

**Cél:** a teknőc ötágú csillagot rajzol egyetlen vonallal.

<p class="figure"><img src="img/turtle/star.png" alt="Ötágú csillag vastag vonallal" width="190"></p>

> **Új elem: a toll vastagsága és a csillag szöge**
>
> A `turtle.pensize(3)` után a teknőc három képpont vastag vonalat húz.
>
> A csillag ugyanaz a ciklus, mint az ötszög, csak a fordulás nagyobb: **144 fok**. Így a teknőc a csúcsoknál élesen visszafordul, és mire visszaér, nem egy, hanem **két** teljes fordulatot tesz (5 · 144 = 720).

**Működés:**

1. Új fájl: `star.py`. A csillag mérete konstans (200).
2. A ciklus ötször fut: előre, majd 144 fok jobbra.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | ötágú csillag, a közepén ötszög; a vonal a kiindulópontban záródik |
| A fordulás balra történik | ugyanaz a csillag, fejjel lefelé |
| A fordulás 144 helyett 72 fok | csillag helyett ötszög |

**Továbbfejlesztési lehetőségek:**

- Hétágú csillag kétféleképpen: a ciklus hétszer fut, a fordulás 360 · 2 / 7 vagy 360 · 3 / 7 fok. Miben különbözik a kettő?
- Sokágú „napocska”: a ciklus 36-szor fut, a fordulás 170 fok.

---

## C.5 Spirál

**Megoldható:** a 05. fejezet után

**Cél:** a teknőc szögletes spirált rajzol, amely kifelé haladva lassan elfordul.

<p class="figure"><img src="img/turtle/spiral.png" alt="Négyzetes spirál, amely kifelé haladva elcsavarodik" width="230"></p>

> **Új elem: a ciklusváltozó is rajzol**
>
> Eddig a ciklusváltozót nem használtuk semmire, minden kör ugyanazt rajzolta. Ha az oldal hossza a ciklusváltozótól függ, minden oldal hosszabb az előzőnél, és a vonal nem záródik: spirál lesz belőle.
>
> ```python
> for i in range(70):
>     turtle.forward(i * 4)
>     turtle.left(91)
> ```
>
> A 90 fokos fordulás szabályos négyzetes spirált adna. Az egyetlen foknyi eltérés körönként összeadódik, ettől csavarodik el a rajz.
>
> A `turtle.speed(0)` a leggyorsabb rajzolás (1 a leglassabb, 10 a gyors, a 0 jelentése: animáció nélkül). A `turtle.hideturtle()` elrejti a teknőcöt, hogy ne takarja a kész rajzot.

**Működés:**

1. Új fájl: `spiral.py`. Az elején állítsd be a sebességet.
2. A ciklus után rejtsd el a teknőcöt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a képen látható, elcsavarodó spirál |
| A fordulás pontosan 90 fok | szabályos négyzetes spirál, a sarkok négy egyenes mentén sorakoznak |
| A fordulás 121 fok | háromszöges spirál |
| A szorzó 4 helyett 8 | a spirál hamar kifut az ablakból |

**Továbbfejlesztési lehetőségek:**

- Próbáld ki a 59, a 89, a 144 és a 170 fokos fordulást.
- Kör alakú spirál: a fordulás kicsi (például 20 fok), az előrelépés pedig lassan nő (`i / 5`).

---

## C.6 Házikó

**Megoldható:** a 05. fejezet után

**Cél:** színes, kitöltött alakzatokból összerakott ház: fal, tető, ajtó.

<p class="figure"><img src="img/turtle/house.png" alt="Ház: világos fal, piros háromszög tető, barna ajtó" width="150"></p>

> **Új elem: szín és kitöltés**
>
> A `turtle.color()` két színt kap: az első a vonalé, a második a kitöltésé. A színeket az angol nevükkel lehet megadni (`"red"`, `"gold"`, `"navy"`, `"saddlebrown"` és még több száz név). Ami a `begin_fill()` és az `end_fill()` hívás között készül, azt a teknőc a végén kitölti:
>
> ```python
> turtle.color("saddlebrown", "wheat")
> turtle.begin_fill()
> for i in range(4):
>     turtle.forward(SIZE)
>     turtle.left(90)
> turtle.end_fill()
> ```

> **Új elem: a toll felemelése és a koordináták**
>
> A rajzlap minden pontjának két koordinátája van. A középpont a (0, 0); az első szám (x) jobbra nő, a második (y) **felfelé**. A `turtle.goto(x, y)` egyenesen a megadott pontba viszi a teknőcöt.
>
> Hogy útközben ne húzzon vonalat, a tollat fel kell emelni, a célnál pedig le kell tenni:
>
> ```python
> turtle.penup()
> turtle.goto(-80, 40)
> turtle.pendown()
> ```

**Működés:**

1. Új fájl: `house.py`. A ház szélessége konstans (160), a toll vastagsága 3.
2. A fal: 160 oldalú kitöltött négyzet, a bal alsó sarka a (−80, −120) pont.
3. A tető: 160 oldalú kitöltött szabályos háromszög, a bal alsó sarka a fal bal felső sarka, vagyis a (−80, 40) pont.
4. Az ajtó: 40 széles és 70 magas kitöltött téglalap, a bal alsó sarka a (−20, −120) pont.
5. A három alakzat között emelt tollal közlekedj; a végén rejtsd el a teknőcöt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a képen látható ház; az alakzatok között nincs összekötő vonal |
| Kiveszel egy `penup()` sort | ferde vonal húzódik az előző alakzattól az újig |
| Kiveszel egy `end_fill()` sort | az az alakzat üres marad |
| Az ajtót a fal előtt rajzolod meg | az ajtó nem látszik: a később rajzolt alakzat eltakarja a korábbit |

**Továbbfejlesztési lehetőségek:**

- Rajzolj ablakot, kéményt, a ház mellé fát és napot. A kitöltött körhöz a következő feladat `circle()` parancsa kell.
- A háttér is színezhető: `turtle.bgcolor("lightskyblue")`.

---

## C.7 Körmandala

**Megoldható:** a 05. fejezet után

**Cél:** egyetlen alakzat (egy kör) sokszori, elforgatott megismétléséből mandala lesz.

<p class="figure"><img src="img/turtle/circles.png" alt="Harminchat, egy pontból induló, körben elforgatott kör" width="250"></p>

> **Új elem: `circle()`, és az elforgatott ismétlés**
>
> A `turtle.circle(100)` 100 képpont sugarú kört rajzol. A teknőc a kör **vonalán** áll (a középpont tőle balra van), és a kör végén ugyanoda, ugyanabba az irányba ér vissza.
>
> A mandala receptje mindig ugyanaz: rajzolj egy alakzatot, amelynek a végén a teknőc a kiindulási helyén áll; fordulj egy kicsit; ismételd, amíg körbe nem érsz. Ha az alakzatot *n*-szer rajzolod meg, a fordulás 360 / *n* fok:
>
> ```python
> for i in range(COUNT):
>     turtle.circle(RADIUS)
>     turtle.left(360 / COUNT)
> ```

**Működés:**

1. Új fájl: `circles.py`. A körök száma (36) és a sugár (100) legyen konstans.
2. Állíts be gyors rajzolást és egy színt (`turtle.color("teal")`; ha csak egy színt adsz meg, a vonal és a kitöltés színe is ez lesz).
3. A ciklus után rejtsd el a teknőcöt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a képen látható mandala, a közepén sűrű, a szélén ritkább mintával |
| A körök száma 6 | hatszirmú „virág”, a körök jól megkülönböztethetők |
| A körök száma 120 | nagyon sűrű minta, ugyanazzal a külső körvonallal |
| A fordulás rögzített 10 fok, a körök száma 18 | a mandala fele készül csak el |

> **Jó tudni: ha lassú a rajzolás**
>
> A `turtle.speed(0)` mellett is látszik, ahogy a rajz készül. Ha a program elejére a `turtle.tracer(0)` sort írod, a teknőc a háttérben dolgozik, és csak a kész rajz jelenik meg; ilyenkor a `turtle.done()` elé egy `turtle.update()` sor is kell.

**Továbbfejlesztési lehetőségek:**

- Kör helyett négyzetet, hatszöget vagy csillagot forgass körbe (C.2–C.4 feladat): a külső ciklus a forgatás, a belső az alakzat.
- A `turtle.circle(100, 180)` csak félkört rajzol: a második paraméter a körív szöge. Nézd meg, milyen mintát ad a körbeforgatott félkör.

---

## C.8 Szivárványspirál

**Megoldható:** a 06. fejezet után

**Cél:** fekete háttéren hatszínű spirál, amelynek a karjai szín szerint válnak szét.

<p class="figure"><img src="img/turtle/rainbow_spiral.png" alt="Fekete háttéren hat színből álló, csavarodó spirál" width="250"></p>

> **Új elem: színek listából, körbejárva**
>
> A színek neve listába kerül, és minden vonal a soron következő színt kapja. Hogy a hatodik szín után újra az első jöjjön, az indexet a lista hosszával vett **maradék** adja (ugyanaz a trükk, mint a B.3 feladatban):
>
> ```python
> COLORS: list[str] = ["red", "orange", "yellow", "lime", "cyan", "violet"]
>
> for i in range(180):
>     turtle.color(COLORS[i % len(COLORS)])
>     turtle.forward(i * 1.5)
>     turtle.left(59)
> ```
>
> A fordulás majdnem 60 fok, ezért a rajz majdnem hatszög: minden hatodik vonal majdnem párhuzamos, és ugyanolyan színű. Ettől rendeződnek a színek karokba.

**Működés:**

1. Új fájl: `rainbow_spiral.py`. A háttér fekete (`turtle.bgcolor("black")`), a toll 2 képpont vastag, a rajzolás gyors.
2. A ciklus a fenti minta szerint; a végén rejtsd el a teknőcöt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a képen látható spirál, hat színes karral |
| A listából kiveszel egy színt | a karok eltűnnek, a színek összekeverednek: öt szín nem illik a hatszöghöz |
| Öt színnel a fordulás 71 fok | újra karok, ezúttal öt (a rajz majdnem ötszög) |
| A fordulás pontosan 60 fok | szabályos hatszöges spirál, egyenes karokkal |

**Továbbfejlesztési lehetőségek:**

- Négy színnel és 89 fokos fordulással négyzetes szivárványspirál készül.
- A toll vastagsága is nőhet kifelé haladva: `turtle.pensize(i / 30 + 1)`.

---

## C.9 Virág

**Megoldható:** a 07. fejezet után

**Cél:** tizenkét szirmú, kitöltött virág, amelyben a szirom és a virág is saját függvény.

<p class="figure"><img src="img/turtle/flower.png" alt="Tizenkét szirmú lila virág" width="220"></p>

> **Új elem: saját alakzat függvényben**
>
> Amit egyszer megrajzoltál, annak érdemes nevet adni: a függvény a teknőc új „parancsa” lesz. A szirom két körívből áll; a `circle()` második paramétere a körív szöge:
>
> ```python
> def petal(size: int) -> None:
>     for i in range(2):
>         turtle.circle(size, 60)
>         turtle.left(120)
> ```
>
> A két ív és a két fordulás együtt 360 fok (2 · 60 + 2 · 120), ezért a szirom végén a teknőc ott áll és arra néz, amerre induláskor. Ez a feltétele annak, hogy a szirmot körbe lehessen forgatni:
>
> ```python
> def flower(petal_count: int, size: int) -> None:
>     for i in range(petal_count):
>         petal(size)
>         turtle.left(360 / petal_count)
> ```

**Működés:**

1. Új fájl: `flower.py`. A két függvény a fájl elején áll, a főprogram alattuk (7. fejezet).
2. A főprogram beállítja a sebességet és a színeket (`"purple"` vonal, `"violet"` kitöltés), majd a kitöltés kezdete és vége között meghívja a `flower(12, 150)` függvényt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a képen látható virág |
| `flower(5, 150)` | ötszirmú virág, a szirmok nem érnek össze |
| `flower(12, 60)` | ugyanaz a virág kicsiben |
| A `petal()` függvényben a fordulás 120 helyett 100 fok | a szirmok nem záródnak, a virág „szétesik”: a teknőc nem a kiinduló irányba ér vissza |

**Továbbfejlesztési lehetőségek:**

- Rajzolj szárat és két levelet (a levél is lehet egy szirom, zölddel).
- Készíts `garden()` függvényt, amely három különböző méretű és színű virágot rajzol egymás mellé; a színt is paraméterben add át.

---

## C.10 Mandala rétegekből

**Megoldható:** a 07. fejezet után

**Cél:** négy, egymásra rajzolt gyűrűből álló mandala; minden gyűrű egy függvényhívás.

<p class="figure"><img src="img/turtle/mandala.png" alt="Négy színes rétegből álló mandala: hatszögek, szirmok, négyzetek" width="270"></p>

> **Új elem: függvény, amely függvényt hív**
>
> A mandala három szinten épül fel. Legalul az alakzatok állnak: a `polygon(sides, length)` szabályos sokszöget rajzol (C.3 feladat), a `petal(size)` szirmot (C.9 feladat). Fölöttük a gyűrűk: egy alakzat körbeforgatva.
>
> ```python
> def ring_of_polygons(count: int, sides: int, length: int) -> None:
>     for i in range(count):
>         polygon(sides, length)
>         turtle.left(360 / count)
> ```
>
> Legfölül a főprogram áll, amely már csak színt választ, és gyűrűket rendel:
>
> ```python
> turtle.color("navy")
> ring_of_polygons(18, 6, 90)
> turtle.color("crimson")
> ring_of_petals(18, 190)
> ```
>
> Minden szint csak az alatta lévőt ismeri. Új mandalához elég a főprogram néhány sorát átírni.

**Működés:**

1. Új fájl: `mandala.py`. Írd meg a négy függvényt: `polygon()`, `petal()`, `ring_of_polygons()`, `ring_of_petals()`.
2. A főprogram: gyors rajzolás, 2 képpont vastag toll, majd négy gyűrű egymásra: 18 hatszög 90-es oldallal (`"navy"`), 18 szirom 190-es mérettel (`"crimson"`), 12 négyzet 60-as oldallal (`"darkorange"`), 9 szirom 70-es mérettel (`"seagreen"`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a képen látható mandala |
| Csak az első gyűrűt hagyod meg | 18 körbeforgatott hatszög, egyetlen színnel |
| Minden gyűrű darabszámát megfelezed | ritkább, de ugyanolyan szimmetrikus mandala |
| A gyűrűk sorrendjét megfordítod | ugyanaz a minta, de más szín kerül felülre |

**Továbbfejlesztési lehetőségek:**

- Tervezz saját mandalát: legalább három gyűrű, köztük egy csillagokból (C.4 feladat).
- Írj `ring_of_circles()` függvényt is, és a gyűrűk egy részét töltsd ki színnel.
- Sötét háttéren, világos színekkel egészen más hatású ugyanaz a rajz.

---

## C.11 Csillagos ég

**Megoldható:** a 07. fejezet után

**Cél:** sötétkék égbolt negyven véletlen helyű, méretű és színű csillaggal. Minden futtatás más képet ad.

<p class="figure"><img src="img/turtle/starry_sky.png" alt="Sötétkék háttéren véletlenszerűen elszórt, különböző méretű fehér, sárga és világoskék csillagok" width="250"></p>

> **Új elem: véletlen a rajzban**
>
> A `randint()` (4. fejezet) itt koordinátát, méretet és listaindexet sorsol:
>
> ```python
> turtle.goto(randint(-270, 250), randint(-250, 270))
> turtle.color(COLORS[randint(0, len(COLORS) - 1)])
> star(randint(4, 14))
> ```
>
> A kitölthető csillag körvonala tíz szakaszból áll: minden ágnál egy éles forduló jobbra (144 fok), utána egy kisebb balra (72 fok). Így a vonal nem metszi önmagát, és a kitöltés az egész csillagot befesti:
>
> ```python
> def star(size: int) -> None:
>     turtle.begin_fill()
>     for i in range(5):
>         turtle.forward(size)
>         turtle.right(144)
>         turtle.forward(size)
>         turtle.left(72)
>     turtle.end_fill()
> ```

**Működés:**

1. Új fájl: `starry_sky.py`. A csillagok száma és a színek listája (`"white"`, `"lightyellow"`, `"gold"`, `"lightskyblue"`) legyen konstans.
2. A háttér `"midnightblue"`; a rajzolás gyors, a teknőc már az elején el van rejtve.
3. A ciklus minden körben emelt tollal új helyre ugrik, színt sorsol, és megrajzol egy véletlen méretű csillagot.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod kétszer | két különböző égbolt, mindkettőn negyven csillag |
| A csillagok száma 200 | sűrű égbolt, a csillagok egy része fedi egymást |
| Kiveszed a `penup()` sort | a csillagokat vonalak kötik össze |
| A `star()` függvényből kiveszed a második `forward()` és a `left()` sort | a C.4 feladat csillaga készül el; a közepe üres maradhat, mert az önmagát metsző vonal kitöltése a géptől függ |

**Továbbfejlesztési lehetőségek:**

- Rajzolj holdat: egy nagy, világos kitöltött kör, és rá egy kicsit eltolt, háttérszínű kör, hogy sarló maradjon belőle.
- A csillagok véletlen szögben elforgatva álljanak (`turtle.setheading()` állítja be az irányt fokban).
- Az égbolt aljára rajzolj háztetőket vagy hegyeket fekete kitöltéssel.

---

## C.12 Rekurzív fa

**Megoldható:** a B.9 feladat után

**Cél:** fa, amelynek minden ága két kisebb ágra bomlik, azok megint kettőre, amíg az ágak el nem fogynak.

<p class="figure"><img src="img/turtle/tree.png" alt="Sűrűn elágazó, szimmetrikus zöld fa" width="270"></p>

> **Új elem: rekurzív rajz**
>
> Mi egy fa? Egy törzs, amelynek a végén balra és jobbra egy-egy **kisebb fa** nő. A meghatározás önmagára hivatkozik, a függvény is:
>
> ```python
> def branch(length: float) -> None:
>     if length < SHORTEST:
>         return
>     turtle.forward(length)
>     turtle.left(ANGLE)
>     branch(length * 0.75)
>     turtle.right(2 * ANGLE)
>     branch(length * 0.75)
>     turtle.left(ANGLE)
>     turtle.backward(length)
> ```
>
> Az alapeset: a túl rövid ágat már nem rajzoljuk meg. (Az érték nélküli `return` egyszerűen visszatér a függvényből.) A rekurzív lépésben az ág háromnegyedére rövidül, így a hívások biztosan elérik az alapesetet.
>
> Az utolsó két sor a lényeg: a függvény a végén **visszaviszi a teknőcöt oda, ahonnan indult**, és arra fordítja, amerre nézett. Enélkül a jobb oldali ág nem a törzs végéből indulna, hanem onnan, ahol a bal oldali befejeződött.

**Működés:**

1. Új fájl: `tree.py`. A legrövidebb megrajzolt ág hossza (10) és az elágazás szöge (25 fok) legyen konstans.
2. A főprogram: gyors rajzolás, `"darkgreen"` szín. A teknőc forduljon felfelé (90 fok balra), emelt tollal menjen a (0, −250) pontba, majd hívja meg a `branch(120)` függvényt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a képen látható fa; a rajz végén a teknőc a törzs alján állna (el van rejtve) |
| A szög 25 helyett 40 fok | szélesebb, laposabb korona |
| A rövidülés 0,75 helyett 0,6 | ritkább fa, kevesebb szinttel |
| Kiveszed a `turtle.backward(length)` sort | összefüggéstelen vonalak fa helyett |
| A legrövidebb ág 10 helyett 2 | sokkal sűrűbb korona, és jóval tovább tart |

**Továbbfejlesztési lehetőségek:**

- A vastagság is függjön az ág hosszától (`turtle.pensize(length / 12)`), a rövid ágak pedig legyenek világosabb zöldek.
- A szög és a rövidülés minden ágnál kicsit más, véletlen érték legyen: a fa természetesebb lesz.
- Koch-görbe: egy szakasz helyett négy harmad akkora szakasz, a középső kettő 60 fokos „sátrat” formál. Három ilyen görbe háromszögben hópelyhet ad. Nézz utána, és írd meg rekurzívan.

---

## C.13 Két teknőc

**Megoldható:** a 10. fejezet után

**Cél:** két teknőc rajzol egyszerre: egy zöld és egy kék, ellentétes irányba induló négyzetes spirál.

<p class="figure"><img src="img/turtle/two_turtles.png" alt="Zöld és kék, egymásba fonódó négyzetes spirál, a végükön egy-egy teknőc" width="210"></p>

> **Új elem: a teknőc objektum**
>
> A `turtle` modulban a `Turtle` egy **osztály** (10. fejezet), és annyi teknőcöt példányosíthatsz belőle, amennyit akarsz. Mindegyik objektum a saját adatait tárolja (hol áll, merre néz, milyen színű a tolla), és a parancsok a metódusai:
>
> ```python
> first: turtle.Turtle = turtle.Turtle()
> first.shape("turtle")
> first.color("green")
> first.forward(100)
> ```
>
> A type hint itt a modul nevével együtt adja meg a típust: `turtle.Turtle`. Az eddig használt `turtle.forward()` alakú parancsok a háttérben ugyanígy egy teknőc objektumot mozgattak: azt az egyet, amelyet a modul az első parancsnál magától létrehozott.

**Működés:**

1. Új fájl: `two_turtles.py`. Hozz létre két teknőcöt (`first`, `second`), mindkettő teknőc alakú; az egyik zöld, a másik kék.
2. A második teknőc induláskor forduljon meg (180 fok).
3. Egyetlen ciklus mozgatja mindkettőt, 1-től 24-ig: mindkét teknőc előremegy a ciklusváltozó nyolcszorosával, majd 90 fokot fordul balra.
4. A végén a `turtle.done()` zár, ahogy eddig.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a két teknőc felváltva lép; a két spirál egymásba fonódik, de nem fedi egymást |
| A második teknőc nem fordul meg az elején | egyetlen spirál látszik: a kék pontosan a zöldre rajzol |
| A második teknőc jobbra fordul a ciklusban | a kék spirál a zöld tükörképe |

**Továbbfejlesztési lehetőségek:**

- Teknősverseny: négy teknőc áll a bal szélen egymás alatt, és minden körben mindegyik véletlen távolságot lép előre. Az nyer, aki először éri el a jobb szélt. (A teknőcök legyenek listában; a 4.9 feladat csigaversenye rajzban.)
- Készíts saját osztályt, amelynek egyik adattagja egy teknőc, a másik a versenyző neve, és van `step()` metódusa.

---

# D – Pythonosabban

| | |
|---|---|
| **Témakör** | PEP 8; láncolt összehasonlítás, feltételes kifejezés; `enumerate()`, `zip()`; listaértelmezés (list comprehension); `sum()`, `min()`, `max()`, `sorted()` és a `key`; `any()`, `all()`; `tuple`, `set`, `dict`, `Counter`; kivételkezelés (`try`–`except`, `raise`, `assert`); `__str__`, `@dataclass`, `None`; `csv`, `pathlib`; `main()` és `if __name__ == "__main__":`; docstring; `help()`, `dir()`; csomagok |
| **Előfeltétel** | a jegyzet 09. fejezete (D.1–D.9), 10. és 11. fejezete (D.10–D.15) |

A jegyzet a nevezetes algoritmusokat **kézzel** íratta meg: gyűjtőváltozó, ciklus, elágazás. Ennek két oka volt. Aki maga írta meg az összegzést és a maximumkiválasztást, az érti, mit csinál a gép, és át tudja alakítani, ha a feladat egy kicsit más. És ami így készül, az szinte szó szerint átírható C#-ra vagy bármely más nyelvre.

A Python azonban ennél többet tud. A gyakori feladatokra kész, rövid megoldásai vannak, és a Python-fejlesztők ezeket várják el egymástól: az ilyen kódra mondják, hogy „pythonos” (pythonic). Ez a függelék sorra veszi a jegyzet megoldásait, és megmutatja, **hogyan írná meg ugyanazt egy gyakorlott Python-fejlesztő**. Minden szakasz ugyanúgy épül fel: előbb a jegyzet megoldása, utána a rövidebb, végül az, mikor melyiket érdemes használni.

Két dolgot érdemes szem előtt tartani:

- **A rövidebb nem mindig jobb.** A cél az olvashatóság. Ha egy egysoros megoldást hosszabb megérteni, mint a négysoros ciklust, a ciklus a jobb.
- **A vizsgán** az itt bemutatott megoldások elfogadhatók, hacsak a feladat szövege nem írja elő, hogy az algoritmust neked kell megírnod. Pontot a helyes eredmény és a kért szerkezet (például az osztály) ér, nem a sorok száma. Amit nem értesz pontosan, azt vizsgán ne használd: a kézzel írt változatot ki tudod javítani, ha hibázik.

A „Pythonosabban” részek kódjai futtatható programok (néhány rövid részlet az előtte álló kód folytatása), és mindegyik alatt ott a valódi kimenetük. Gépeld be és futtasd őket: `pythonic` mappa, szakaszonként egy fájl.

---

## D.1 A stílus: PEP 8 és a Python zenje

A Python közössége írott stílusszabályokat követ: ez a [PEP 8](https://peps.python.org/pep-0008/). A jegyzet kezdettől ezt tartotta be, úgyhogy a legtöbb szabályát már ismered:

| Szabály | Példa |
|---|---|
| a változók és a függvények neve `snake_case` | `student_count`, `read_int()` |
| az osztályok neve `PascalCase` | `Student`, `Product` |
| a konstansok neve csupa nagybetű | `FILE_NAME`, `SPEED_LIMIT` |
| a behúzás négy szóköz | |
| a műveleti jelek körül szóköz áll, a zárójelen belül nem | `total = price * count` |
| egy sor legfeljebb 79 karakter | |
| a függvények és az osztályok között két üres sor áll | |
| az `import` sorok a fájl elején vannak | |

A szabályok mögötti szemléletet a nyelvbe rejtett kis vers foglalja össze. Írd be a terminálba a `python` parancsot, majd a megjelenő `>>>` jel után ezt: `import this`. Néhány sora:

```text
Beautiful is better than ugly.
Explicit is better than implicit.
Simple is better than complex.
Readability counts.
```

Vagyis: a szép jobb a csúnyánál, a kimondott a ki nem mondottnál, az egyszerű a bonyolultnál, és **az olvashatóság számít**. A függelék minden további szakaszát ezzel a mércével érdemes mérni.

> **Jó tudni: a formázást a gép is elvégzi**
>
> A szakmában a kódot formázóprogram igazítja a szabályokhoz, mentéskor, automatikusan (ilyen a Ruff és a Black). Ezek külön telepítendő csomagok, a jegyzethez nem kellenek; a VS Code beépített **Format Document** parancsa is ilyet használ, ha van telepítve.

---

## D.2 Rövidebb feltételek

**A jegyzetben így:**

```python
score: int = 73
if score >= 0 and score <= 100:
    print("Érvényes pontszám.")

result: str = ""
if score >= 40:
    result = "megfelelt"
else:
    result = "nem felelt meg"
print(result)

names: list[str] = []
if len(names) == 0:
    print("A lista üres.")
```

**Pythonosabban:**

```python
score: int = 73
if 0 <= score <= 100:
    print("Érvényes pontszám.")

result: str = "megfelelt" if score >= 40 else "nem felelt meg"
print(result)

names: list[str] = []
if not names:
    print("A lista üres.")
```

```text
Érvényes pontszám.
megfelelt
A lista üres.
```

Három különböző rövidítés:

- **Láncolt összehasonlítás:** a `0 <= score <= 100` úgy olvasható, ahogy a matematikában írnánk. A legtöbb nyelvben (a C#-ban is) ez hiba vagy mást jelent, ott marad az `and`.
- **Feltételes kifejezés:** `érték_ha_igaz if feltétel else érték_ha_hamis`. Akkor jó, ha egyetlen értéket választasz két lehetőség közül. Hosszabb vagy egymásba ágyazott esetben az `if`–`else` olvashatóbb.
- **Üres-e?** Az üres lista, az üres szöveg és a 0 feltételként hamisnak számít, minden más igaznak. Az `if not names:` ezért azt jelenti: ha a lista üres. A PEP 8 ezt az alakot ajánlja.

**Próbáld ki:** írd át a 3.2 feladat (Páros vagy páratlan?) kiírását feltételes kifejezéssel. A 7.5 feladat (Biztonságos bekérés) határellenőrzését fordítsd meg úgy, hogy a jó esetet vizsgálja láncolt összehasonlítással.

---

## D.3 Bejárás indexszel és párban: `enumerate()`, `zip()`

**A jegyzetben így** (8.7 feladat): ha a sorszám is kell, vagy két lista összetartozó elemei, az indexeken megyünk végig.

```python
names: list[str] = ["Anna", "Bence", "Csilla"]
scores: list[int] = [82, 47, 91]

for i in range(len(names)):
    print(f"{i + 1}. {names[i]}")

for i in range(len(names)):
    print(f"{names[i]}: {scores[i]} pont")
```

**Pythonosabban:**

```python
names: list[str] = ["Anna", "Bence", "Csilla"]
scores: list[int] = [82, 47, 91]

for number, name in enumerate(names, start=1):
    print(f"{number}. {name}")

for name, score in zip(names, scores):
    print(f"{name}: {score} pont")
```

```text
1. Anna
2. Bence
3. Csilla
Anna: 82 pont
Bence: 47 pont
Csilla: 91 pont
```

- Az **`enumerate()`** minden elem mellé odaadja a sorszámát is, ezért a ciklusnak **két** változója van. A számozás 0-ról indul, hacsak a `start` paraméterrel mást nem kérsz.
- A **`zip()`** két (vagy több) listát „cipzároz össze”: minden körben mindegyikből a soron következő elemet adja. Ha a listák nem egyforma hosszúak, a rövidebb végénél megáll, hibajelzés nélkül.

**Mikor melyik?** Ha az index csak arra kell, hogy elérd vele az elemet, az `enumerate()` és a `zip()` olvashatóbb, és nem lehet elrontani az indexelést. Ha a **szomszédos** elemeket hasonlítod össze (A.31 feladat), vagy az indexet meg kell jegyezned (a legnagyobb elem helye), a `range(len())` marad a természetes megoldás.

**Próbáld ki:** írd át a 8.7 feladatot (Gyorshajtók) `zip()` függvénnyel. Írd ki a 6.2 feladat (A hét napjai) listáját sorszámozva, `enumerate()` függvénnyel.

---

## D.4 Listaértelmezés (list comprehension)

**A jegyzetben így** (8.5 feladat): a kiválogatás üres listából indul, és a ciklus fűzi hozzá a megfelelő elemeket.

```python
scores: list[int] = [82, 47, 91, 38, 65]

passed: list[int] = []
for score in scores:
    if score >= 40:
        passed.append(score)
print(passed)
```

**Pythonosabban:**

```python
scores: list[int] = [82, 47, 91, 38, 65]

passed: list[int] = [score for score in scores if score >= 40]
print(passed)

doubled: list[int] = [score * 2 for score in scores]
print(doubled)

squares: list[int] = [number ** 2 for number in range(1, 6)]
print(squares)
```

```text
[82, 47, 91, 65]
[164, 94, 182, 76, 130]
[1, 4, 9, 16, 25]
```

A listaértelmezés a szögletes zárójelen belül írja le, **miből áll az új lista**. Balról jobbra három része van: mi kerüljön a listába (`score`), honnan vesszük az elemeket (`for score in scores`), és melyek kellenek (`if score >= 40`; ez a rész elhagyható). Így olvasd: „a `score`, minden `score`-ra a `scores` listából, ha a `score` legalább 40”.

Az első rész kifejezés is lehet: a második példa minden elem kétszeresét, a harmadik a számok négyzetét teszi a listába. Ezzel a kiválogatás mellett az **átalakítás** is egy sor.

**Mikor melyik?** Ha a lista egyetlen egyszerű szabállyal megadható, a listaértelmezés rövidebb és olvashatóbb. Ha a ciklusban több dolog történik (kiírás, számlálás, több feltétel), maradjon ciklus. Egymásba ágyazott listaértelmezést ritkán érdemes írni.

**Próbáld ki:** írd át a 8.5 feladatot (Hosszú szavak). A 11.3 feladat (Könyvtár) beolvasása is egy sor lehet: `books: list[Book] = [Book(line) for line in file]`.

---

## D.5 Összegzés és szélsőérték: `sum()`, `min()`, `max()`, `sorted()` és a `key`

A 9.8 feladatban már láttad, hogy számok listájára a `sum()`, a `min()` és a `max()` kész megoldás. A vizsga harmadik részfeladatában azonban **objektumok** listája van, és azt kell megmondani, melyik a legolcsóbb termék, nem azt, mennyi a legkisebb ár.

**A jegyzetben így** (10. fejezet):

```python
total: int = 0
for product in products:
    total += product.price

cheapest: Product = products[0]
for product in products:
    if product.price < cheapest.price:
        cheapest = product
```

**Pythonosabban:**

```python
class Product:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.name: str = parts[0]
        self.price: int = int(parts[1])


def price_of(product: Product) -> int:
    return product.price


ROWS: list[str] = ["kenyér;890", "tej;449", "sajt;2190", "vaj;1290"]
products: list[Product] = [Product(row) for row in ROWS]

total: int = sum(product.price for product in products)
print(f"Összesen: {total} Ft")

cheapest: Product = min(products, key=price_of)
print(f"A legolcsóbb: {cheapest.name}")

dearest: Product = max(products, key=lambda product: product.price)
print(f"A legdrágább: {dearest.name}")

for product in sorted(products, key=price_of, reverse=True):
    print(f"{product.name}: {product.price} Ft")
```

```text
Összesen: 4819 Ft
A legolcsóbb: tej
A legdrágább: sajt
sajt: 2190 Ft
vaj: 1290 Ft
kenyér: 890 Ft
tej: 449 Ft
```

- A **`sum()`** zárójelében egy listaértelmezés áll, szögletes zárójel nélkül: „a `product.price` értékek összege, minden termékre”.
- A **`key`** paraméter egy **függvény**, amely megmondja, mi szerint kell összehasonlítani az elemeket. A `min(products, key=price_of)` minden termékre meghívja a `price_of()` függvényt, és azt a **terméket** adja vissza, amelyikre az eredmény a legkisebb. Figyeld meg: a függvény neve után itt nincs zárójel, mert nem meghívjuk, hanem átadjuk.
- A **`lambda`** névtelen, egysoros függvény: a `lambda product: product.price` ugyanazt jelenti, mint a `price_of()`, csak helyben, név nélkül. Ilyen rövid kulcsfüggvényeknél ez a megszokott alak.
- A **`sorted()`** nem módosítja a listát (ebben különbözik a `sort()` metódustól), hanem új, rendezett listát ad vissza. A `key` itt is működik, a `reverse=True` csökkenő sorrendet kér.

Holtversenynél a `min()` és a `max()` az **első** megfelelő elemet adja vissza, ugyanúgy, mint a jegyzet algoritmusa a `<` és a `>` jellel.

**Mikor melyik?** A beépített függvény rövidebb, és nem lehet elrontani a kezdőértéket. A kézzel írt ciklus akkor kell, ha a feladat többet kér: az **összes** holtversenyes elemet, feltételes szélsőértéket bonyolult feltétellel, vagy több dolgot egyetlen bejárásból.

> **Jó tudni: a `sum()` tizedestörteknél pontosabban számol**
>
> A tizedestörteket a gép kettes számrendszerben tárolja, ezért a legtöbbjük csak közelítőleg pontos (`0.1 + 0.2` értéke `0.30000000000000004`). Sok tört összeadásakor ezek az apró eltérések felhalmozódhatnak. A `sum()` (a Python 3.12-es változata óta) ezt menet közben kiigazítja, a kézzel írt `total += …` ciklus nem. A különbség a sokadik tizedesjegyben van, kiíráskor, kerekítés után szinte soha nem látszik.

**Próbáld ki:** írd át a 10.5 feladat (Bolygók) szélsőérték-kérdéseit `key` paraméterrel, és írd ki a bolygókat átmérő szerint csökkenő sorrendben.

---

## D.6 Eldöntés: `any()`, `all()`

**A jegyzetben így** (9.4 és 9.5 feladat): jelzőváltozó, amely az első találatnál átbillen.

```python
grades: list[int] = [4, 3, 5, 2, 5, 4]

has_five: bool = False
for grade in grades:
    if grade == 5:
        has_five = True
        break
print(has_five)
```

**Pythonosabban:**

```python
grades: list[int] = [4, 3, 5, 2, 5, 4]

has_five: bool = any(grade == 5 for grade in grades)
print(has_five)

everyone_passed: bool = all(grade >= 2 for grade in grades)
print(everyone_passed)

print(5 in grades)
print(grades.count(5))
```

```text
True
True
True
2
```

- Az **`any()`** akkor igaz, ha a feltétel **legalább egy** elemre teljesül („van-e?”). Az első találatnál megáll, ahogy a `break`.
- Az **`all()`** akkor igaz, ha a feltétel **minden** elemre teljesül („mind?”). Az első ellenpéldánál megáll.
- Ha egyszerűen egy adott értéket keresel, az `in` operátor a legrövidebb; ha az is kell, hányszor fordul elő, a `count()` metódus.

Üres listára az `any()` hamis (nincs benne megfelelő elem), az `all()` igaz (nincs benne ellenpélda). Ugyanezt adja a jegyzet két algoritmusa is, gondold végig a kezdőértékük alapján.

**Próbáld ki:** írd át a 9.5 feladat (Mindenki átment?) függvényét egyetlen `return` sorra. Objektumokkal ugyanígy megy: `any(player.goals > 10 for player in players)`.

---

## D.7 Több érték együtt: `tuple` és kicsomagolás

A `tuple` (magyarul rendezett n-es, a gyakorlatban mindenki tuple-nek hívja) olyan, mint egy lista, amely **nem módosítható**: összetartozó értékek rögzített sorozata. Kerek zárójellel vagy egyszerűen vesszővel írjuk.

```python
a: int = 3
b: int = 8
a, b = b, a
print(a, b)

point: tuple[int, int] = (120, 45)
x, y = point
print(f"x = {x}, y = {y}")


def min_and_max(numbers: list[int]) -> tuple[int, int]:
    lowest: int = numbers[0]
    highest: int = numbers[0]
    for number in numbers:
        if number < lowest:
            lowest = number
        if number > highest:
            highest = number
    return lowest, highest


coldest, warmest = min_and_max([12, 7, 19, 15])
print(f"{coldest} és {warmest}")
```

```text
8 3
x = 120, y = 45
7 és 19
```

- **Csere egy sorban:** az `a, b = b, a` jobb oldalán egy tuple keletkezik a két régi értékből, a bal oldal pedig szétosztja őket. A B.7 feladat háromsoros cseréje Pythonban így szokásos; a legtöbb más nyelvben marad az ideiglenes változó.
- **Kicsomagolás** (unpacking): a tuple elemei egy lépésben külön változókba kerülnek. A változók száma egyezzen az elemek számával. Ezt használta a D.3 szakasz ciklusa is: az `enumerate()` és a `zip()` tuple-öket ad.
- **Több visszatérési érték:** a függvény valójában egyetlen tuple-t ad vissza, a hívó csomagolja ki. A type hint: `tuple[int, int]`.

A tuple elemét indexszel ki lehet olvasni (`point[0]`), de értéket adni neki nem lehet: a `point[0] = 0` sor `TypeError` hibát ad. Ez nem korlát, hanem védelem: amit nem szabad megváltoztatni, azt ne is lehessen.

**Mikor melyik?** Két-három szorosan összetartozó értékre (koordináta, legkisebb és legnagyobb) a tuple jó. Ha több adat van, vagy nevük is kell, osztály való (10. fejezet, D.11 szakasz).

**Próbáld ki:** a 2.5 feladatban (Hány óra, hány perc?) az egész osztás és a maradék egyszerre is megkapható: `hours, minutes = divmod(total_minutes, 60)`.

---

## D.8 Különböző értékek: `set`

**A jegyzetben így** (9.7 feladat): új lista, amelybe csak az kerül, ami még nincs benne.

```python
brands: list[str] = ["Opel", "Suzuki", "Opel", "Skoda", "Suzuki", "Opel"]

unique: list[str] = []
for brand in brands:
    if brand not in unique:
        unique.append(brand)
print(len(unique))
```

**Pythonosabban:**

```python
brands: list[str] = ["Opel", "Suzuki", "Opel", "Skoda", "Suzuki", "Opel"]

unique: set[str] = set(brands)
print(len(unique))
print(sorted(unique))

monday: set[str] = {"Anna", "Bence", "Csilla"}
tuesday: set[str] = {"Bence", "Dani", "Csilla"}
print(sorted(monday & tuesday))
print(sorted(monday | tuesday))
print(sorted(monday - tuesday))
```

```text
3
['Opel', 'Skoda', 'Suzuki']
['Bence', 'Csilla']
['Anna', 'Bence', 'Csilla', 'Dani']
['Anna']
```

A **`set`** (halmaz) olyan gyűjtemény, amelyben minden érték **csak egyszer** szerepelhet, és az elemeknek **nincs sorrendje**. Kapcsos zárójellel írjuk; listából a `set()` függvény készít halmazt, és közben az ismétlődések maguktól eltűnnek.

A halmazoknak saját műveleteik vannak: `&` (közös elemek, metszet), `|` (bármelyikben szereplő elemek, unió), `-` (az elsőben igen, a másodikban nem, különbség). A 6.8 feladat (Közös barátok) ciklusa egyetlen `&` jel.

**Mikor melyik?** Ha csak az kell, hányféle érték van, vagy közös elemeket keresel, a halmaz a legrövidebb. Két dologra figyelj: a halmaz **nem őrzi meg a sorrendet**, ezért kiírás előtt rendezni szokás (a `sorted()` listát ad vissza); és nem indexelhető. Ha az értékek az első előfordulásuk sorrendjében kellenek, ahogy a vizsgafeladatok mintakimenetében gyakran, a jegyzet listás megoldása a jó.

**Próbáld ki:** hányféle korcsoport van a 12.6 feladat `race.txt` fájljában? `len(set(runner.category for runner in runners))`

---

## D.9 Kulcs és érték: `dict` és `Counter`

A vizsgafeladatok gyakori kérdése: **melyik értékből hány van?** A jegyzet megoldása két lépés: a különböző értékek listája, majd mindegyikre egy megszámlálás (két egymásba ágyazott ciklus).

```python
brands: list[str] = ["Opel", "Suzuki", "Opel", "Skoda", "Suzuki", "Opel"]

unique: list[str] = []
for brand in brands:
    if brand not in unique:
        unique.append(brand)
for name in unique:
    count: int = 0
    for brand in brands:
        if brand == name:
            count += 1
    print(f"{name}: {count}")
```

**Pythonosabban:** ehhez új adatszerkezet kell, a **szótár** (`dict`). A szótár párokat tárol: minden **kulcshoz** (key) egy **érték** (value) tartozik, és az értéket nem sorszámmal, hanem a kulccsal érjük el.

```python
prices: dict[str, int] = {"kenyér": 890, "tej": 449, "sajt": 2190}
print(prices["tej"])
prices["vaj"] = 1290
print(len(prices))
print("túró" in prices)
print(prices.get("túró", 0))

for name, price in prices.items():
    print(f"{name}: {price} Ft")
```

```text
449
4
False
0
kenyér: 890 Ft
tej: 449 Ft
sajt: 2190 Ft
vaj: 1290 Ft
```

- A type hint a kulcs és az érték típusát is megadja: `dict[str, int]`.
- A `prices["tej"]` a kulcshoz tartozó értéket adja; nem létező kulcsra `KeyError` hiba jön. A `get()` metódus ilyenkor a második paraméterét adja vissza.
- Értékadással új pár kerül a szótárba, vagy a meglévő kulcs értéke változik meg.
- Az `items()` a párokon megy végig, ezért a ciklusnak két változója van. A szótár megőrzi a bekerülés sorrendjét.

A megszámlálás szótárral egyetlen bejárás; a `collections` modul `Counter` típusa pedig éppen erre készült:

```python
from collections import Counter

brands: list[str] = ["Opel", "Suzuki", "Opel", "Skoda", "Suzuki", "Opel"]

counts: dict[str, int] = {}
for brand in brands:
    counts[brand] = counts.get(brand, 0) + 1
print(counts)

counter: Counter[str] = Counter(brands)
print(counter["Opel"])
print(counter.most_common(1))
```

```text
{'Opel': 3, 'Suzuki': 2, 'Skoda': 1}
3
[('Opel', 3)]
```

A `counts.get(brand, 0) + 1` jelentése: az eddigi darabszám (vagy 0, ha a márka még nem szerepelt) plusz egy. A `Counter` ugyanezt egy lépésben megcsinálja, a `most_common()` metódusa pedig a leggyakoribb értékeket adja vissza, tuple-ök listájaként.

**Mikor melyik?** A „melyikből mennyi” kérdésre a szótár a természetes eszköz, és nagy adatmennyiségnél sokkal gyorsabb is, mint a két egymásba ágyazott ciklus. A C#-ban ugyanez a `Dictionary<TKey, TValue>` típus: érdemes megbarátkozni vele.

**Próbáld ki:** a 9.9 feladatban (Autókereskedés) számold meg márkánként az autókat szótárral, majd `Counter` típussal.

---

## D.10 Hibakezelés: `try`–`except`, saját kivétel, `assert`

**A jegyzetben így** (4.2 és 7.5 feladat): a hibát **megelőzzük**. Mielőtt a szöveget számmá alakítanánk, megnézzük, csupa számjegyből áll-e (`isdigit()`).

Ennek a módszernek van egy gyengéje: az `isdigit()` a `"-5"` szövegre hamisat ad (a mínuszjel nem számjegy), pedig az `int("-5")` rendben lefutna. Tizedestörtnél (`"3.5"`) ugyanez a helyzet. Minél összetettebb a bemenet, annál nehezebb előre megmondani, jó lesz-e.

**Pythonosabban:** megpróbáljuk, és ha nem sikerül, **kezeljük a hibát**. Amikor a Python futás közben hibába ütközik, **kivételt** (exception) dob: ez az, amit eddig piros hibaüzenetként láttál, például így:

```text
ValueError: invalid literal for int() with base 10: 'húsz'
```

A `try`–`except` szerkezettel a kivétel elkapható:

```python
def read_int(text: str) -> int:
    while True:
        try:
            return int(input(text))
        except ValueError:
            print("Egész számot írj be!")


age: int = read_int("Életkor: ")
print(f"Jövőre {age + 1} éves leszel.")
```

```text
Életkor: «húsz»
Egész számot írj be!
Életkor: «20»
Jövőre 21 éves leszel.
```

A `try` blokk utasításait a Python megpróbálja végrehajtani. Ha közben `ValueError` kivétel keletkezik, a blokk hátralévő része kimarad, és az `except` ág fut le; ha nincs hiba, az `except` ág marad ki. Itt a sikeres átalakítás után a `return` kilép a függvényből, hiba esetén a ciklus újra kérdez.

Mindig nevezd meg, **melyik** kivételt várod. A típus nélküli `except:` minden hibát elnyel, az elgépelt változónevet is, és a program úgy fut tovább, mintha minden rendben volna.

A másik gyakori eset a hiányzó fájl:

```python
FILE_NAME: str = "nincs_ilyen.txt"

try:
    with open(FILE_NAME, encoding="utf-8") as file:
        print(len(file.readlines()))
except FileNotFoundError:
    print(f"Nem találom a fájlt: {FILE_NAME}")
```

```text
Nem találom a fájlt: nincs_ilyen.txt
```

**Saját kivétel.** Kivételt te is dobhatsz a `raise` utasítással, és saját kivételtípust is készíthetsz: ez egy osztály, amely az `Exception` osztályra épül. A `pass` üres utasítás: azt jelzi, hogy az osztályba nem írunk semmi újat.

```python
class InvalidGradeError(Exception):
    pass


def check_grade(grade: int) -> None:
    if grade < 1 or grade > 5:
        raise InvalidGradeError(f"Nincs ilyen osztályzat: {grade}")


try:
    check_grade(4)
    check_grade(7)
except InvalidGradeError as error:
    print(f"Hiba: {error}")
```

```text
Hiba: Nincs ilyen osztályzat: 7
```

Az `as error` rész változóba teszi az elkapott kivételt, így az üzenete kiírható.

**`assert`.** Az `assert` azt ellenőrzi, amit a programozó **biztosra vesz**. Ha a feltétel hamis, a program `AssertionError` kivétellel megáll, és kiírja a megadott üzenetet:

```python
def average(numbers: list[int]) -> float:
    assert len(numbers) > 0, "üres listának nincs átlaga"
    return sum(numbers) / len(numbers)
```

Az `assert` nem a felhasználó hibáinak kezelésére való, hanem a programozóéinak felderítésére: fejlesztés közben azonnal megmutatja, ha egy függvényt rossz adattal hívtál meg. A tesztelésben ugyanez a gondolat tér vissza: a teszt azt állítja, hogy a függvény eredménye egy adott érték.

**Mikor melyik?** Egyszerű bemenetnél az elágazás és az `isdigit()` teljesen jó, a vizsgán is. A `try`–`except` akkor jobb, ha a hiba okát nehéz előre kizárni (negatív szám, tizedestört, hiányzó vagy hibás fájl). A C#-ban ugyanez a szerkezet `try`–`catch` néven szerepel.

**Próbáld ki:** írd át a 7.5 feladat `read_int()` függvényét `try`–`except` szerkezettel úgy, hogy a határok ellenőrzése megmaradjon. Működik-e most negatív alsó határral (például hőmérséklet bekérésénél)?

---

## D.11 Osztály rövidebben: `__str__`, `@dataclass`, `None`

**A jegyzetben így** (10.3 feladat): az osztály konstruktora megkapja a fájl egy sorát, feldarabolja, és eltárolja az adattagokat. Ez a vizsgán is ajánlott forma, és marad is. Három kiegészítés teszi kényelmesebbé.

**Az objektum kiírása: `__str__`.** Ha egy objektumot adsz a `print()` függvénynek, alapesetben ilyesmi jelenik meg: `<__main__.Runner object at 0x7f6…>`. A `__str__` nevű metódus megmondja, mi legyen helyette:

```python
class Runner:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.number: int = int(parts[0])
        self.name: str = parts[1]
        self.category: str = parts[2]
        self.time: float = float(parts[3])

    def __str__(self) -> str:
        return f"{self.number}. {self.name} ({self.time} perc)"


runner: Runner = Runner("101;Kiss Dóra;ifjúsági;27.4")
print(runner)
```

```text
101. Kiss Dóra (27.4 perc)
```

A két-két aláhúzással körülvett nevű metódusokat a Python maga hívja meg bizonyos helyzetekben: az `__init__` metódust példányosításkor, a `__str__` metódust akkor, amikor az objektumból szöveg kell.

**Adatosztály: `@dataclass`.** Ha az osztály dolga csak annyi, hogy adatokat tartson együtt, a konstruktort nem kell megírni: elég felsorolni az adattagokat a típusukkal, a többit a `dataclasses` modul elkészíti.

```python
from dataclasses import dataclass


@dataclass
class Runner:
    number: int
    name: str
    category: str
    time: float


def parse_runner(row: str) -> Runner:
    parts: list[str] = row.strip().split(";")
    return Runner(int(parts[0]), parts[1], parts[2], float(parts[3]))


first: Runner = parse_runner("101;Kiss Dóra;ifjúsági;27.4")
second: Runner = Runner(101, "Kiss Dóra", "ifjúsági", 27.4)
print(first)
print(first == second)
```

```text
Runner(number=101, name='Kiss Dóra', category='ifjúsági', time=27.4)
True
```

A `@dataclass` sor az osztály fölött egy **dekorátor**: kiegészíti az osztályt. A kész konstruktor az adattagokat a felsorolás sorrendjében várja, a kiírás olvasható, és két objektum egyenlő, ha minden adattagjuk egyezik (enélkül két külön objektum soha nem egyenlő). A sor feldarabolása itt külön függvénybe került, mert a konstruktor már kész adatokat vár. A C# `record` típusa ugyanezt a szerepet tölti be.

**A „nincs ilyen” jelzése: `None`.** A jegyzet keresése az indexet adja vissza, és a −1 jelzi, hogy nincs találat (9.6 feladat). Ha a függvény magát az **objektumot** adja vissza, a „nincs” jele a `None`: egy különleges érték, amely azt jelenti, hogy nincs érték.

Folytasd az előző programot:

```python
def find_runner(runners: list[Runner], number: int) -> Runner | None:
    for runner in runners:
        if runner.number == number:
            return runner
    return None


runners: list[Runner] = [first, parse_runner("102;Nagy Bence;felnőtt;22.8")]
found: Runner | None = find_runner(runners, 102)
if found is None:
    print("Nincs ilyen rajtszámú versenyző.")
else:
    print(found.name)
print(find_runner(runners, 999))
```

```text
Nagy Bence
None
```

A `Runner | None` type hint azt mondja: az érték vagy egy futó, vagy `None`. A vizsgálat az `is None`. Ha bekapcsoltad a típusellenőrzést (1.1 feladat), a VS Code jelez, ha az ellenőrzés előtt próbálod használni a `found.name` adattagot: éppen azt a hibát veszi észre, amelyet a −1-es indexnél neked kell fejben tartanod.

**Mikor melyik?** A vizsgán a jegyzet konstruktoros osztálya a biztos választás: a feladatok kifejezetten a sor feldolgozását kérik. A `__str__` metódust bármikor hozzáadhatod, sokat rövidít a kiírásokon. A `@dataclass` saját programjaidban kényelmes.

**Próbáld ki:** adj `__str__` metódust a 11.8 feladat (Állatmenhely) osztályához, és egyszerűsítsd vele a kiírásokat.

---

## D.12 Fájlok: `csv` és `pathlib`

**A jegyzetben így** (11. fejezet): a sorokat a `split(";")` darabolja fel. Ez addig jó, amíg az adatokban nincs pontosvessző. A valódi CSV-fájlokban viszont előfordul idézőjelek közé tett mező, amelyben az elválasztójel is szerepel (`"Kovács; Szabó és Társa";Budapest`): ezt a `split()` rossz helyen vágja el.

**Pythonosabban:** a `csv` modul ismeri ezeket a szabályokat.

```python
import csv

FILE_NAME: str = "race.txt"

with open(FILE_NAME, encoding="utf-8", newline="") as file:
    for parts in csv.reader(file, delimiter=";"):
        if parts[2] == "szenior":
            print(parts)
```

```text
['104', 'Varga Máté', 'szenior', '29.6']
['106', 'Horváth Gergő', 'szenior', '31.2']
['111', 'Simon Kristóf', 'szenior', '27.9']
['115', 'Major Levente', 'szenior', '33.7']
```

A `csv.reader()` a megnyitott fájlt kapja, és minden sort **kész listaként** ad vissza: a sorvégi `\n` már nincs benne, a `strip()` nem kell. A mezők itt is szövegek, a számokat neked kell átalakítanod. A modul leírása azt kéri, hogy a fájlt `newline=""` paraméterrel nyisd meg. Íráshoz a `csv.writer()` a párja.

**Fájlnevek és mappák: `pathlib`.** Az elérési út eddig egyszerű szöveg volt. A `pathlib` modul `Path` típusa tudja is, hogy útvonalról van szó:

```python
from pathlib import Path

path: Path = Path("race.txt")
print(path.exists())
print(path.suffix)
print(path.stem)
lines: list[str] = path.read_text(encoding="utf-8").splitlines()
print(len(lines))
print(Path("data") / "race.txt")
```

```text
True
.txt
race
15
data/race.txt
```

- Az `exists()` megmondja, létezik-e a fájl: megnyitás előtt ellenőrizhető vele.
- A `suffix` a kiterjesztés, a `stem` a fájlnév kiterjesztés nélkül.
- A `read_text()` egy lépésben beolvassa az egész fájlt, a `splitlines()` sorokra bontja.
- A `/` jellel útvonalat lehet összefűzni. Az eredmény Windowson fordított perjellel (`data\race.txt`) jelenik meg, máshol normál perjellel: a program mindkét rendszeren működik, neked nem kell foglalkoznod a különbséggel.

**Mikor melyik?** A vizsga adatfájljai egyszerűek, ott a `split(";")` elég, és kevesebb a hibalehetőség. Ha a fájl máshonnan (például táblázatkezelőből) származik, a `csv` modul a biztos. A `Path` akkor hasznos, ha a program mappákkal és több fájllal dolgozik.

**Próbáld ki:** írd át a 11.4 feladat (Bérlista) beolvasását `csv.reader()` függvénnyel. Marad-e még tisztítanivaló a mezőkön?

---

## D.13 A program szerkezete: `main()`, `if __name__ == "__main__":`, docstring

**A jegyzetben így** (7. fejezet): a fájl elején állnak a függvények, alattuk a főprogram. Ennek egy hátránya van: ha egy másik program importálja ezt a fájlt (hogy a függvényeit használja), az importálás a **főprogramot is lefuttatja**.

**Pythonosabban:**

```python
"""Köszöntő függvények (minta a főprogram elkülönítésére)."""


def greet(name: str) -> str:
    """Visszaadja a névre szóló köszönést."""
    return f"Szia, {name}!"


def main() -> None:
    name: str = input("Neved: ")
    print(greet(name))


if __name__ == "__main__":
    main()
```

Mentsd `greeting.py` néven, és futtasd: bekéri a neved, és köszön. Most készíts mellé egy másik fájlt:

```python
import greeting

print(greeting.greet("Anna"))
print(greeting.__name__)
print(greeting.greet.__doc__)
```

```text
Szia, Anna!
greeting
Visszaadja a névre szóló köszönést.
```

Importáláskor a `greeting.py` főprogramja **nem** futott le (nem kérdezte meg a neved), a függvénye mégis használható.

- A Python minden fájlhoz beállít egy `__name__` nevű változót. Ha a fájlt **közvetlenül futtatod**, az értéke `"__main__"`; ha **importálod**, a modul neve (itt `"greeting"`). Az `if __name__ == "__main__":` feltétel tehát azt jelenti: „csak akkor, ha engem futtattak”.
- A főprogram a `main()` függvénybe kerül. Így a változói nem lesznek az egész fájlból láthatók (7. fejezet, a változók hatóköre), és nem keveredhetnek össze a függvények változóival.
- A **docstring** a függvény (vagy a modul) első sorában álló, három-három idézőjel közé tett szöveg, amely leírja, mit csinál. Nem megjegyzés: a Python eltárolja, a VS Code megmutatja, ha az egeret a függvény neve fölé viszed, és a `help()` is ezt írja ki.

**Mikor melyik?** A rövid, egyfájlos gyakorlóprogramokhoz a jegyzet szerkezete elég, a vizsgán is. Amint egy fájl függvényeit máshonnan is használni akarod, vagy a programod több fájlból áll, ez a forma a megszokott: szinte minden nyílt forráskódú Python-programban ezt látod.

**Próbáld ki:** alakítsd át így a 12.2 feladat vázát (a három `task_…()` függvény hívása kerüljön a `main()` függvénybe), és írj docstringet a függvényekhez.

---

## D.14 Hol nézz utána? `help()`, `dir()`, modulok, csomagok

**A nyelv saját súgója.** Írd be a terminálba a `python` parancsot; a `>>>` jel után egyenként kipróbálhatod az utasításokat (kilépés: `exit()`).

- A `help(str.split)` kiírja a `split()` metódus leírását; a `help(len)` a `len()` függvényét. A saját függvényeidnél a docstringedet mutatja (D.13).
- A `dir(str)` felsorolja a szövegek összes metódusát, a `dir(list)` a listákét. Így rá lehet bukkanni olyanra is, amiről nem tudtál.

**A standard library.** A Pythonnal több mint kétszáz modul települ együtt; a jegyzet ebből a `random`, a kiegészítők a `turtle`, a `csv`, a `collections`, a `dataclasses` és a `pathlib` modult használták. A teljes lista a [Python Module Index](https://docs.python.org/3/py-modindex.html) oldalon van. Néhány, amelyre hamar szükséged lehet:

| Modul | Mire jó? |
|---|---|
| `math` | négyzetgyök, kerekítés, szögfüggvények, a π értéke |
| `datetime` | dátumok és időpontok, a köztük eltelt idő |
| `statistics` | átlag, medián, szórás |
| `json` | a webes adatcsere legelterjedtebb formátuma |
| `platform` | információ a gépről és a Python változatáról |

```python
import platform

print(platform.system())
print(platform.python_version())
```

Az első sor az operációs rendszer nevét írja ki (Windowson: `Windows`), a második a Python változatszámát.

**Csomagok (package).** Ami a standard libraryből hiányzik, azt mások megírták, és közzétették a [Python Package Index](https://pypi.org/) (PyPI) oldalon: táblázatkezelés, diagramrajzolás, webfejlesztés, képfeldolgozás, játékfejlesztés. A csomagokat a `pip` nevű program telepíti. A szakmai gyakorlat az, hogy minden projekt saját **virtuális környezetet** (virtual environment) kap, hogy a különböző projektek csomagjai ne zavarják egymást:

```text
python -m venv .venv
.venv\Scripts\activate
python -m pip install csomagnév
```

Ez már túlmutat az alapvizsgán: ott a Python és a standard library elég, ezért a jegyzet is ezeknél maradt. Ha a vizsga után is Pythonnal dolgozol, ez lesz a következő lépés.

---

## D.15 Ugyanaz a feladat kétszer

Zárásként a 12.6 feladatsor („A” feladatsor) harmadik részfeladata két változatban. A feladat: a `race.txt` fájl egy futóverseny eredményeit tartalmazza (rajtszám; név; korcsoport; idő percben); a program megszámolja a futókat, megkeresi a győztest, kilistázza az ifjúsági indulókat, megkeres egy futót a rajtszáma alapján, és kiírja a korcsoportok létszámát és átlagidejét. A két program **kimenete betűre azonos**.

**Vizsgaszinten**, a jegyzet eszközeivel:

```python
FILE_NAME: str = "race.txt"


class Runner:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.number: int = int(parts[0])
        self.name: str = parts[1]
        self.category: str = parts[2]
        self.time: float = float(parts[3])


runners: list[Runner] = []
with open(FILE_NAME, encoding="utf-8") as file:
    for line in file:
        runners.append(Runner(line))

print(f"#3.1: A versenyen {len(runners)} futó indult.")

winner: Runner = runners[0]
for runner in runners:
    if runner.time < winner.time:
        winner = runner
print(f"#3.2: A győztes: {winner.name} ({winner.time} perc)")

print("#3.3: Az ifjúsági korcsoport indulói:")
for runner in runners:
    if runner.category == "ifjúsági":
        print(f"    - {runner.name}")

number: int = int(input("#3.4: Rajtszám: "))
index: int = -1
for i in range(len(runners)):
    if runners[i].number == number:
        index = i
        break
if index == -1:
    print("    Nincs ilyen rajtszámú versenyző.")
else:
    found: Runner = runners[index]
    print(f"    {found.name}, {found.category}, {found.time} perc")

categories: list[str] = []
for runner in runners:
    if runner.category not in categories:
        categories.append(runner.category)
print("#3.5: Korcsoportok és átlagidők:")
for category in categories:
    count: int = 0
    total: float = 0
    for runner in runners:
        if runner.category == category:
            count += 1
            total += runner.time
    print(f"    - {category}: {count} fő, {total / count:.1f} perc")
```

**Pythonosabban**, a függelék eszközeivel:

```python
"""Futóverseny eredményeinek feldolgozása."""

import csv
from dataclasses import dataclass
from pathlib import Path

FILE_PATH: Path = Path("race.txt")


@dataclass
class Runner:
    number: int
    name: str
    category: str
    time: float


def read_runners(path: Path) -> list[Runner]:
    """Beolvassa a futókat a pontosvesszővel tagolt fájlból."""
    with open(path, encoding="utf-8", newline="") as file:
        return [
            Runner(int(row[0]), row[1], row[2], float(row[3]))
            for row in csv.reader(file, delimiter=";")
        ]


def find_runner(runners: list[Runner], number: int) -> Runner | None:
    """Visszaadja az adott rajtszámú futót, vagy None-t, ha nincs ilyen."""
    for runner in runners:
        if runner.number == number:
            return runner
    return None


def main() -> None:
    runners: list[Runner] = read_runners(FILE_PATH)
    print(f"#3.1: A versenyen {len(runners)} futó indult.")

    winner: Runner = min(runners, key=lambda runner: runner.time)
    print(f"#3.2: A győztes: {winner.name} ({winner.time} perc)")

    print("#3.3: Az ifjúsági korcsoport indulói:")
    for runner in runners:
        if runner.category == "ifjúsági":
            print(f"    - {runner.name}")

    number: int = int(input("#3.4: Rajtszám: "))
    found: Runner | None = find_runner(runners, number)
    if found is None:
        print("    Nincs ilyen rajtszámú versenyző.")
    else:
        print(f"    {found.name}, {found.category}, {found.time} perc")

    times: dict[str, list[float]] = {}
    for runner in runners:
        if runner.category not in times:
            times[runner.category] = []
        times[runner.category].append(runner.time)
    print("#3.5: Korcsoportok és átlagidők:")
    for category, values in times.items():
        average: float = sum(values) / len(values)
        print(f"    - {category}: {len(values)} fő, {average:.1f} perc")


if __name__ == "__main__":
    main()
```

**A közös kimenet:**

```text
#3.1: A versenyen 15 futó indult.
#3.2: A győztes: Molnár Zsófia (21.9 perc)
#3.3: Az ifjúsági korcsoport indulói:
    - Kiss Dóra
    - Tóth Lili
    - Balogh Ádám
    - Papp Zalán
    - Hegedűs Noel
#3.4: Rajtszám: «108»
    Balogh Ádám, ifjúsági, 23.7 perc
#3.5: Korcsoportok és átlagidők:
    - ifjúsági: 5 fő, 26.4 perc
    - felnőtt: 6 fő, 24.5 perc
    - szenior: 4 fő, 30.6 perc
```

Mit érdemes észrevenni?

- **A második nem rövidebb**, sőt néhány sorral hosszabb. Amit nyert: a beolvasás és a keresés önálló, névvel ellátott, újra felhasználható függvény lett, a főprogram pedig szinte felolvasható.
- A **3.3 kérdés mindkettőben ugyanaz a ciklus**. Ha a bejárás közben csak kiírunk, nincs mit rövidíteni rajta.
- A **3.5 kérdés** a legnagyobb különbség: az első változat minden korcsoportra újra végigmegy az összes futón, a második egyetlen bejárással szótárba gyűjti az időket. Tizenöt sornál ez mindegy, egymilliónál már nem.
- A **3.2 kérdés** négy sora egy sor lett, és a kezdőértéket sem lehet elrontani.
- Az első változatot **bármelyik nyelvre át tudod írni**, amelyet ezután tanulsz. A másodikhoz a nyelv saját eszközeit kell ismerned, cserébe azt a formát mutatja, amelyet egy Python-fejlesztő munkatársaid kódjában látni fogsz.

Egyik sem „a jó megoldás”. Aki mindkettőt meg tudja írni, és meg tudja mondani, mikor melyiket választaná, az érti a feladatot.

---

## Melyik jegyzetfeladathoz melyik szakasz tartozik?

| A jegyzetben | Amit ott kézzel írtál | Pythonosabban |
|---|---|---|
| 3. fejezet | összetett feltétel `and` kapcsolattal; értékválasztás `if`–`else` szerkezettel | D.2 |
| 4.2, 7.5 | bemenet ellenőrzése `isdigit()` metódussal | D.10 |
| 6.8 | két lista közös elemei | D.8 |
| 7. fejezet | függvények, alattuk a főprogram | D.13 |
| 8.1, 8.2 | összegzés, átlag | D.5 |
| 8.5, 8.6 | kiválogatás | D.4 |
| 8.7 | párhuzamos listák bejárása indexszel | D.3 |
| 9.1–9.3 | maximum- és minimumkiválasztás | D.5 |
| 9.4, 9.5 | eldöntés jelzőváltozóval | D.6 |
| 9.6 | keresés, −1 a „nincs ilyen” jele | D.11 |
| 9.7 | különböző értékek listája | D.8 |
| 9.9, 12.6–12.8 | megszámlálás és összegzés csoportonként | D.9 |
| 10. fejezet | osztály konstruktorral; az objektum kiírása | D.11 |
| 11. fejezet | sorok darabolása `split()` metódussal; fájlnevek | D.12 |
| 11. fejezet | hiányzó fájl | D.10 |
| B.7 | két elem cseréje | D.7 |

---

# E – A vizsgafeladatsorok megoldása

| | |
|---|---|
| **Témakör** | a jegyzet 12.6–12.8 feladatsorainak („A”, „B”, „C”) egy-egy teljes megoldása részfeladatonként, megjegyzésekkel |
| **Előfeltétel** | a jegyzet 12. fejezete; a feladatsort előbb oldd meg önállóan |

Ez a függelék a jegyzet három gyakorló vizsgafeladatsorának megoldását tartalmazza. A megoldások a jegyzet eszközeivel készültek, abban a formában, amelyet a 12.2 feladat mutat: a fájl elején az importok, a konstansok és az osztály, utána részfeladatonként egy függvény (`task_1()`, `task_2()`, `task_3()`), a végén a rövid főprogram.

**Hogyan használd?**

1. Előbb oldd meg a feladatsort egyedül, 60 perc alatt, ahogy a jegyzet 12.9 szakasza kéri.
2. Futtasd a programodat a minta kimenet bemeneteivel, és pontozd a jegyzet pontozótáblája szerint.
3. Csak ezután hasonlítsd össze az itteni megoldással. Azokat a részeket nézd meg figyelmesen, ahol pontot vesztettél.

Ez **egy** jó megoldás, nem az egyetlen. Ha a programod ugyanazt írja ki, a pontozótábla minden sorának megfelel, és el tudod magyarázni, akkor jó, akkor is, ha máshogy néz ki. Az „A” feladatsor harmadik részfeladatának rövidebb, „pythonosabb” változatát a D.15 szakasz mutatja meg.

A teljes fájlok a jegyzet repójában, a `solutions` mappában vannak (`exam_a.py`, `exam_b.py`, `exam_c.py`). Futtatáshoz másold melléjük a `data` mappából a feladatsor adatfájlját, a „C” feladatsornál a `word_list.py` modult is.

---

## E.1 Az „A” feladatsor megoldása

A feladat a jegyzet 12.6 szakaszában van; az adatfájl a `race.txt`.

**A fájl eleje:**

```python
from random import choice

FUEL_PRICE: int = 615
WINNING_SCORE: int = 3
OPTIONS: list[str] = ["kő", "papír", "olló"]
FILE_NAME: str = "race.txt"


class Runner:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.number: int = int(parts[0])
        self.name: str = parts[1]
        self.category: str = parts[2]
        self.time: float = float(parts[3])
```

- Minden szám, amelyet a feladat szövege megad (az üzemanyag ára, a győzelemhez kellő három kör), konstans. A három választható szó is az: listaként a bemenet ellenőrzéséhez és a gép választásához egyaránt jó.
- A `Runner` konstruktora darabolja a sort, és rögtön át is alakít: a rajtszám `int`, az idő `float`. A pontozótábla „helyes típusokkal” sora ezt kéri.

**1. feladat:**

```python
def task_1() -> None:
    distance: float = float(input("Távolság (km): "))
    consumption: float = float(input("Fogyasztás (liter/100 km): "))
    fuel: float = distance * consumption / 100
    cost: float = fuel * FUEL_PRICE
    print(f"Szükséges üzemanyag: {fuel:.1f} liter")
    print(f"Az út költsége: {cost:.0f} Ft")
```

- A feladat szerint mindkét adat lehet tört szám, ezért `float()` kell; az `int()` a `6.4` bemenetre hibával leállna.
- A kerekítés csak a kiírásban van (`:.1f`, `:.0f`). A költséget a pontos mennyiségből számoljuk, nem a kerekítettből: 11.84 liter × 615 Ft = 7282 Ft, a kerekített 11.8 literből 7257 Ft jönne ki.

**2. feladat:**

```python
def read_option() -> str:
    while True:
        answer: str = input("Kő, papír vagy olló? ").strip().lower()
        if answer in OPTIONS:
            return answer
        print("Csak ezt írhatod be: kő, papír, olló.")


def is_winner(first: str, second: str) -> bool:
    if first == "kő" and second == "olló":
        return True
    if first == "papír" and second == "kő":
        return True
    if first == "olló" and second == "papír":
        return True
    return False


def task_2() -> None:
    player_score: int = 0
    computer_score: int = 0
    while player_score < WINNING_SCORE and computer_score < WINNING_SCORE:
        player: str = read_option()
        computer: str = choice(OPTIONS)
        print(f"A gép választása: {computer}")
        if is_winner(player, computer):
            player_score += 1
            print("Ezt a kört te nyerted.")
        elif is_winner(computer, player):
            computer_score += 1
            print("Ezt a kört a gép nyerte.")
        else:
            print("Döntetlen.")
        print(f"Állás: te {player_score}, a gép {computer_score}")
    if player_score == WINNING_SCORE:
        print("NYERTÉL!")
    else:
        print("VESZTETTÉL!")
```

- A `read_option()` addig kér, amíg érvényes választ nem kap: `while True`, benne `return` (jegyzet, 4.8 és 7.5). A `strip()` és a `lower()` miatt a `Kő ` is elfogadható.
- Az `is_winner()` csak annyit mond meg, hogy az első választás üti-e a másodikat. Kétszer hívjuk, fordított sorrendű argumentumokkal; ha egyik hívás sem igaz, a kör döntetlen. Így a kilenc lehetséges párosításból csak hármat kell leírni.
- A ciklus addig fut, amíg **egyik** fél sem érte el a három pontot: a két feltétel között `and` áll. Gyakori hiba ide `or` kapcsolatot írni: akkor a játék addig tartana, amíg mindkét félnek három pontja nem lesz.

**3. feladat:**

```python
def task_3() -> None:
    runners: list[Runner] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            runners.append(Runner(line))

    print(f"#3.1: A versenyen {len(runners)} futó indult.")

    winner: Runner = runners[0]
    for runner in runners:
        if runner.time < winner.time:
            winner = runner
    print(f"#3.2: A győztes: {winner.name} ({winner.time} perc)")

    print("#3.3: Az ifjúsági korcsoport indulói:")
    for runner in runners:
        if runner.category == "ifjúsági":
            print(f"    - {runner.name}")

    number: int = int(input("#3.4: Rajtszám: "))
    index: int = -1
    for i in range(len(runners)):
        if runners[i].number == number:
            index = i
            break
    if index == -1:
        print("    Nincs ilyen rajtszámú versenyző.")
    else:
        found: Runner = runners[index]
        print(f"    {found.name}, {found.category}, {found.time} perc")

    categories: list[str] = []
    for runner in runners:
        if runner.category not in categories:
            categories.append(runner.category)
    print("#3.5: Korcsoportok és átlagidők:")
    for category in categories:
        count: int = 0
        total: float = 0
        for runner in runners:
            if runner.category == category:
                count += 1
                total += runner.time
        print(f"    - {category}: {count} fő, {total / count:.1f} perc")
```

- 3.2: minimumkiválasztás; a változó magát a legjobb futót jegyzi meg, így a neve és az ideje is kéznél van (10.5).
- 3.4: lineáris keresés −1 kezdőértékkel (9.6). A „nincs ilyen” ág két pontot ér, és csak akkor derül ki, hogy működik-e, ha nem létező rajtszámmal is kipróbálod.
- 3.5: két lépés. Előbb a különböző korcsoportok listája készül el (9.7), utána korcsoportonként megszámlálás és összegzés (9.9). Az osztás biztonságos: olyan korcsoport nem kerülhet a listába, amelynek nincs indulója.

**A főprogram:**

```python
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
```

---

## E.2 A „B” feladatsor megoldása

A feladat a jegyzet 12.7 szakaszában van; az adatfájl az `orders.txt`.

**A fájl eleje:**

```python
from random import choice

LETTERS: str = "abcdefghijklmnopqrstuvwxyz"
DIGITS: str = "0123456789"
MIN_LENGTH: int = 6
MAX_LENGTH: int = 12
PASSWORD_COUNT: int = 3
SOURCE_FILE: str = "orders.txt"
TARGET_FILE: str = "big_orders.txt"
BIG_ORDER_LIMIT: int = 20000


class Order:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.order_id: str = parts[0]
        self.date: str = parts[1]
        self.city: str = parts[2]
        amount_text: str = parts[3].replace(" Ft", "").replace(" ", "")
        self.amount: int = int(amount_text)
        self.payment: str = parts[4]
```

- A jelszó hosszának határai, a jelszavak száma, a két fájlnév és a 20 000 forintos határ mind konstans.
- A rendelés értéke a fájlban `12 990 Ft` alakú. A konstruktor előbb eltávolítja a pénznemet és a szóközt, és csak utána alakít számmá (11.4). Ha ez kimarad, az `int()` hibával leáll.

**1. feladat:**

```python
def task_1() -> None:
    name: str = input("A tanuló neve: ")
    first: int = int(input("1. jegy: "))
    second: int = int(input("2. jegy: "))
    third: int = int(input("3. jegy: "))
    average: float = (first + second + third) / 3
    print(f"{name} átlaga: {average:.2f}")
    if average >= 2.5 and first > 1 and second > 1 and third > 1:
        print("A tantárgyat teljesítette.")
    else:
        print("A tantárgyat nem teljesítette.")
```

- A feltétel a feladat szövegének mindkét felét tartalmazza: az átlag legalább 2,50, **és** egyik jegy sem elégtelen. Két esetet mindenképp próbálj ki: az `5`, `5`, `1` jegyek átlaga 3,67, de az egyik elégtelen; a `2`, `2`, `3` jegyek között nincs elégtelen, de az átlaguk csak 2,33. A tanuló egyik esetben sem teljesített.
- Az összehasonlítás a pontos átlaggal történik, a két tizedesjegy csak a kiírás formája.

**2. feladat:**

```python
def read_length() -> int:
    while True:
        text: str = input(f"A jelszó hossza ({MIN_LENGTH}-{MAX_LENGTH}): ")
        if not text.strip().isdigit():
            print("Számot adjon meg!")
        elif int(text) < MIN_LENGTH or int(text) > MAX_LENGTH:
            print("A megadott hossz nem megfelelő!")
        else:
            return int(text)


def has_digit(text: str) -> bool:
    for char in text:
        if char in DIGITS:
            return True
    return False


def generate_password(length: int) -> str:
    password: str = ""
    for i in range(length):
        password += choice(LETTERS + DIGITS)
    return password


def task_2() -> None:
    length: int = read_length()
    for i in range(PASSWORD_COUNT):
        password: str = generate_password(length)
        attempts: int = 1
        while not has_digit(password):
            password = generate_password(length)
            attempts += 1
        print(f"{i + 1}. jelszó: {password} (próbálkozások: {attempts})")
```

- A `read_length()` a két hibát külön kezeli, mert a feladat két külön üzenetet kér. A sorrend számít: előbb azt kell tudni, szám-e, mert az `int()` csak számjegyekből álló szövegre hívható.
- A `has_digit()` eldöntés függvényként: az első számjegynél `return True`, a ciklus után `return False` (9.4).
- A `generate_password()` gyűjtőváltozója üres szövegről indul, és karakterenként bővül.
- A próbálkozások számlálója 1-ről indul, mert az első jelszó elkészítése is próbálkozás.

**3. feladat:**

```python
def task_3() -> None:
    orders: list[Order] = []
    with open(SOURCE_FILE, encoding="utf-8") as file:
        for line in file:
            orders.append(Order(line))

    print(f"#3.1: A rendelések száma: {len(orders)}")

    total: int = 0
    for order in orders:
        total += order.amount
    print(f"#3.2: A bevétel összesen: {total} Ft")
    print(f"      Az átlagos rendelés: {total / len(orders):.0f} Ft")

    largest: Order = orders[0]
    for order in orders:
        if order.amount > largest.amount:
            largest = order
    print(f"#3.3: A legnagyobb rendelés: {largest.order_id}")
    print(f"      {largest.date}, {largest.city}, {largest.amount} Ft")

    city: str = input("#3.4: Város: ").strip()
    count: int = 0
    city_total: int = 0
    for order in orders:
        if order.city == city:
            count += 1
            city_total += order.amount
    if count == 0:
        print("      Ebből a városból nem érkezett rendelés.")
    else:
        print(f"      {count} rendelés, összesen {city_total} Ft")

    big_orders: int = 0
    with open(TARGET_FILE, "w", encoding="utf-8") as file:
        for order in orders:
            if order.amount >= BIG_ORDER_LIMIT:
                file.write(f"{order.order_id};{order.city};{order.amount}\n")
                big_orders += 1
    print(f"#3.5: {big_orders} rendelés került a {TARGET_FILE} fájlba.")
```

- 3.2: az átlaghoz nem kell új ciklus, az összeg már megvan.
- 3.4: megszámlálás és összegzés ugyanabban a ciklusban, ugyanazzal a feltétellel. A „nincs ilyen” ágat a darabszám dönti el.
- 3.5: írás `"w"` módban (11.6). A sor végére neked kell `\n` jelet tenned, és a sor formáját a feladat adja meg: az érték itt egész szám, pénznem nélkül. A kész fájlt nyisd meg, és hasonlítsd össze a mintával.

**A főprogram:**

```python
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
```

---

## E.3 A „C” feladatsor megoldása

A feladat a jegyzet 12.8 szakaszában van; az adatfájl a `flights.txt`, a kapott modul a `word_list.py`.

**A fájl eleje:**

```python
from random import choice

from word_list import WORDS

VOWELS: str = "aáeéiíoóöőuúüű"
ROUNDS: int = 3
MAX_ATTEMPTS: int = 3
FILE_NAME: str = "flights.txt"


class Flight:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.code: str = parts[0]
        self.destination: str = parts[1]
        self.departure: str = parts[2]
        self.hour: int = int(parts[2].split(":")[0])
        self.passengers: int = int(parts[3])
        self.delay: int = int(parts[4])
```

- A kapott modulból csak a `WORDS` listát vesszük át; a modult nem írjuk át (7.6, 10.7).
- A `Flight` az indulás idejét szövegként is megtartja a kiíráshoz, az órát pedig külön attribútumba teszi: ehhez a `06:15` szöveget másodszor is darabolni kell, most a kettőspontnál (11.5). Az óra számként az 5. kérdéshez kell.

**1. feladat:**

```python
def task_1() -> None:
    sentence: str = input("Írjon be egy mondatot: ")
    letters: int = len(sentence.replace(" ", ""))
    vowels: int = 0
    for char in sentence.lower():
        if char in VOWELS:
            vowels += 1
    print(sentence.upper())
    print(f"Karakterek száma szóközök nélkül: {letters}")
    print(f"Magánhangzók száma: {vowels}")
```

- A magánhangzók konstansa csak kisbetűket tartalmaz, ezért a ciklus a mondat kisbetűs változatán megy végig: így a nagybetűs magánhangzók is számítanak.
- A szóközök nélküli hosszhoz elég a szóközöket üres szövegre cserélni, és a kapott szöveg hosszát venni.

**2. feladat:**

```python
def mask(word: str, visible: int) -> str:
    result: str = ""
    for i in range(len(word)):
        if i < visible:
            result += word[i]
        else:
            result += "_"
    return result


def play_round(word: str) -> bool:
    for attempt in range(1, MAX_ATTEMPTS + 1):
        print(f"A szó: {mask(word, attempt)} ({len(word)} betű)")
        guess: str = input(f"{attempt}. tipp: ").strip().lower()
        if guess == word:
            return True
    return False


def task_2() -> None:
    score: int = 0
    for i in range(ROUNDS):
        word: str = choice(WORDS)
        print(f"{i + 1}. forduló")
        if play_round(word):
            score += 1
            print("Talált!")
        else:
            print(f"Nem sikerült. A szó: {word}")
    print(f"Eredmény: {score} / {ROUNDS}")
    if score >= 2:
        print("NYERTÉL!")
    else:
        print("VESZTETTÉL!")
```

- A `mask()` függvény a szó megjelenítését végzi, ahogy a feladat kéri: az első `visible` betű látszik, a többi helyén aláhúzásjel áll.
- A `play_round()` egy fordulót játszik le. A próbálkozás sorszáma egyben a látható betűk száma, ezért a `range()` 1-től indul. Találatnál a `return True` a fordulót is befejezi; ha a ciklus végigfutott, nem volt találat.
- A `task_2()` így rövid marad: szót választ, lejátssza a fordulót, számolja a pontokat.

**3. feladat:**

```python
def task_3() -> None:
    flights: list[Flight] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            flights.append(Flight(line))

    print(f"#3.1: A járatok száma: {len(flights)}")

    passengers: int = 0
    for flight in flights:
        passengers += flight.passengers
    print(f"#3.2: Az utasok száma összesen: {passengers}")

    latest: Flight = flights[0]
    for flight in flights:
        if flight.delay > latest.delay:
            latest = flight
    print(f"#3.3: A legtöbbet késő járat: {latest.code}")
    print(f"      {latest.destination}, {latest.delay} perc")

    on_time: int = 0
    for flight in flights:
        if flight.delay == 0:
            on_time += 1
    ratio: float = on_time / len(flights) * 100
    print(f"#3.4: A járatok {ratio:.1f}%-a indult pontosan.")

    morning: int = 0
    for flight in flights:
        if flight.hour < 12:
            morning += 1
    print(f"#3.5: Dél előtt {morning} járat indult.")

    destination: str = input("#3.6: Célállomás: ").strip()
    count: int = 0
    for flight in flights:
        if flight.destination == destination:
            print(f"      {flight.departure} {flight.code}")
            count += 1
    if count == 0:
        print("      Erre a célállomásra nem indult járat.")
```

- 3.3: maximumkiválasztás, a változó itt is magát a járatot jegyzi meg.
- 3.4: megszámlálás, utána arány (8.4): a darabszámot az összes járat számával osztjuk, és százzal szorozzuk.
- 3.5: a feltétel az óra attribútumra épül. Ha az indulás csak szövegként volna meg, a feltételhez itt kellene darabolni.
- 3.6: a felsorolás és a megszámlálás egy ciklusban történik; a számláló csak arra kell, hogy a ciklus után kiderüljön, volt-e találat.

**A főprogram:**

```python
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
```
