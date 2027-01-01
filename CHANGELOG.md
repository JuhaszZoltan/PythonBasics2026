# Változásnapló

A formátum a [Keep a Changelog](https://keepachangelog.com/) ajánlását követi; a verziószámok jelentése a README „Verziószámozás” részében olvasható.

## [1.1.1] – 2027-01-01

Pontosítások és rövid kiegészítések, főként az első három fejezetben: miért érdemes begépelni a kódot, mit ír be magától a szerkesztő, és mi kerül a minta kimenetből a terminálba.

### Szövegváltozás a lektorált részekben

- 1.2: két új „Jó tudni” doboz: miért érdemes begépelni a kódot, és mit ír be magától a szerkesztő (záró zárójel és idézőjel, felajánlott nevek). A Működés 2. lépése és az Ellenőrizd egy új sora ehhez igazodik.
- 1.3: emlékeztető a billentyűzet táblázata alatt: a záró jelet a VS Code már beírhatta.
- 1.5: a `SyntaxError` tipikus okai között a fölösleges jel is szerepel. A Működés 1. lépése és az 1. fejezet 6. gyakorló feladata jelzi, hogy a hibás program begépelésekor ki kell törölni, amit a szerkesztő hozzátesz.
- 2.1: új „Jó tudni” doboz arról, hogy a minta kimenetben a `«…»` közötti választ futás közben, a terminálba kell begépelni, nem a kódba. Rövid emlékeztető ugyanerről: 2.2, 3.1, 4.2. A változó példája előtt egy mondat jelzi, hogy ott még a kódban áll az érték.
- 2.2, Ellenőrizd: két új sor, az üres válasz (csak Enter) és a kérdésbe beleírt minta esete.
- 3.3: a minta és az Ellenőrizd táblázat a 2026-os évvel készült.
- 11. fejezet bevezetője és 11.1: kiderül, hogy a `names.txt` fájlt itt az olvasó maga írja meg.
- kiegészítők, B.8: a bináris keresés kódrészlete a teljes függvényt mutatja, a fejsorával együtt.

### Módosítva

- A jegyzet eleje, „A minta kimenetek jelölései”: kiemelve, hogy a `«…»` közötti rész nem kerül bele a kódba.
- 0.1, a Python nevének eredete: érthetőbb mondat.
- 14.6: a betöltő kódrészlet a teljes `load_expenses()` függvényt mutatja, a fejsorával együtt.

## [1.1.0] – 2026-12-29

A vizsgafeladatsorok megoldása a PDF-ből a repó `samples` mappájába került, kommentelt kóddal, és a szövegben említett fájlok neve hivatkozás lett.

### Módosítva

- Az F függelék (a tizenöt feladatsor megoldása) kikerült a kiegészítőkből. A kód a `samples` mappában van (`exam_01.py`–`exam_15.py`, a korábbi `solutions` mappa új neve). Ami eddig megjegyzésként állt a megoldás mellett, az most komment a kód megfelelő sora előtt; a megoldások felépítését a `samples/README.md` írja le. A programok utasításai nem változtak. Az A–E függelék betűje és számozása ugyanaz maradt.
- Az E.1–E.15 feladatsor végén hivatkozás mutat a saját megoldására.
- Az adatfájlok és a kapott programok neve az első említéskor hivatkozás a `data` mappa fájljára. A PDF-ben ezek a kiadás fájljaira mutatnak. Érintett részek:
  - jegyzet: 02–11., 13. és 14. fejezet, Kapott program; 10.7; 11.2–11.8; 12. fejezet eleje és 12.5; 13.6; 14.3; 14.4; 11., 13. és 14. fejezet, Gyakorló feladatok;
  - kiegészítők: A.33; D.8; D.15; az E függelék bevezetője és mindegyik feladatsora.
- A feladatok zipjében a `data` mellett a `samples` mappa is benne van. A nyomtatható feladatlapok zipjében továbbra sincs megoldás.

### Javítva

- `samples/exam_09.py` (az 1.0.1-ben F.9): a lebegőpontos összehasonlítás hibájára hozott példa rossz volt, a 0,3, 0,4 és 0,5 oldalaknál az `==` éppen jó eredményt ad. Az új példa: 0,5, 1,2 és 1,3.

### Szövegváltozás a lektorált részekben

Csak ott, ahol a szöveg az F függelékre hivatkozott, vagy a fájlok helyéről szólt:

- jegyzet: „A jegyzetről: célok és elvek” (a mintamegoldásról és a letöltésről szóló pont), a függelékek felsorolása, a 7. fejezet „Vizsgaszemmel” dobozának egyik pontja, 12.6 első bekezdése;
- kiegészítők: a bevezető táblázata, a „Mi kell a vizsgához ebből?” és a „Mintamegoldás” bekezdés, az E függelék „Hogyan használd?” listájának 5. pontja.

## [1.0.1] – 2026-12-28

A kiegészítőkben a feladatok megelőzik a megoldásokat, és minden letölthető feladatlap mellett ott vannak a fájljai.

### Módosítva

- Az E és az F függelék helyet cserélt: az E a tizenöt vizsgafeladatsor (E.1–E.15), az F a megoldásuk (F.1–F.15), továbbra is azonos számmal. A jegyzet, a `data` mappa leírása és a feladatlapok ehhez igazodnak. A `solutions` mappa fájljainak neve nem változott.
- A feladatlapok zipjében minden feladatsornak saját mappája van: a PDF mellett ott vannak a hozzá tartozó adatfájlok és kapott modulok.

### Javítva

- A kiegészítők elején a függelékek állapota: lektorálva (eddig a README-től eltérően „lektorálásra vár” állt ott).
- `data/dishes.py`: a megjegyzés a megfelelő feladatsorra mutat (E.12).

## [1.0.0] – 2026-12-28

A jegyzet teljes: új kezdő fejezet a telepítéshez, két ráadásfejezet, és tizenöt nyomtatható vizsgafeladatsor.

### Hozzáadva

- 00. fejezet: *Kezdés*. Mi az a program és a programozási nyelv, szintaxis és szemantika, a hibák három fajtája; fájlok és mappák; a Python és a VS Code telepítése, első beállítások képernyőképekkel, hibaelhárító táblázatokkal.
- 13. fejezet: szótár (`dict`), hat feladattal; 14. fejezet: kivételkezelés (`try`–`except`), hat feladattal. Mindkettő ráadás, a vizsgához nem szükséges.
- „Háttér” dobozok a fejezetekben: honnan jön egy fogalom, és miért így működik valami. A feladatok megoldásához nem kellenek.
- D függelék: szótárértelmezés és `Counter`, saját kivételtípus és `assert`.
- Nyomtatható feladatlapok: a tizenöt vizsgafeladatsor megoldás nélkül, külön PDF-ekben, az adatfájlokkal egy zipben (`tools/exam_sheets.py`).
- Új fájlok a `data` mappában: `library_loans.py`, `converter.py`, `weather_log.txt`.

### Módosítva

- A 12. fejezet három feladatsora átkerült a kiegészítők F függelékébe, ahol így tizenöt feladatsor van (F.1–F.15). A megoldások az E függelékben állnak, azonos számmal (E.1–E.15). A `solutions` mappa fájljai ugyanezt a számozást követik (`exam_01.py`–`exam_15.py`). A korábbi F.1–F.12 új száma F.4–F.15.
- 12. fejezet: a módszer, az ellenőrzőlista és a típushibák mellé gyakorlási ütemterv került.
- 1.1: a telepítés és a beállítás a 00. fejezetbe került; a VS Code lépései a jelenlegi (1.151-es) változathoz igazodnak (bejelentkezés kihagyása, megbízható mappa).
- 4.5: a hibakereső leírása képernyőképet kapott, és megemlíti, hogy a futtatás gombja megjegyzi az utolsó választást.
- A „Vizsgaszemmel” dobozok pontokba szedve; az első fejezetekben kevesebb a félkövér kiemelés.
- A 01–12. fejezet és a függelékek állapota: lektorálva.
- F függelék: a bevezető megmondja, mikor kell a keresésnél a kis- és nagybetűt azonosnak venni; az F.6 második feladatának szövege egyértelműbb.

## [0.12.2] – 2026-12-28

Új függelék a vizsgára készüléshez: tizenkét teljes feladatsor, megoldással.

### Hozzáadva

- Kiegészítők, F függelék: *Vizsgafeladat-gyűjtemény*. Tizenkét teljes, 8 + 14 + 18 pontos feladatsor a 2021–2026-os ágazati alapvizsgák, próba- és pótvizsgák nyomán, egységes, magázó szöveggel, minta kimenettel, pontozással és a jegyzet stílusában írt megoldással. Az ismétlődő feladatok helyén rokon témájú újak állnak.
- Tizenkét adatfájl és egy kapott modul a `data` mappában, tizenkét futtatható megoldás a `solutions` mappában (`exam_01.py`–`exam_12.py`).

### Módosítva

- 12.9: a gyakorláshoz a kiegészítők F függelékét ajánlja, javasolt sorrenddel.
- 2., 4., 5., 7–12. fejezet: a korábbi vizsgafeladatsorokra mutató hivatkozások helyén a kiegészítők F függeléke áll. Az eredeti feladatsorok külön repója megszűnik, a régebbi kiadásokban rá mutató link nem működik.

## [0.12.1] – 2026-12-25

Javítások a gyakorló feladatok szövegében, és új nevek a letölthető fájloknak.

### Hozzáadva

- A feladatok adatfájljai és a kapott programok egyetlen zip fájlban is letölthetők a [kiadás oldaláról](https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v0.12.1). A jegyzet eleje megmondja, hol találod.

### Módosítva

- 1., 3–7., 9. és 11. fejezet: tizenhárom gyakorló feladat pontosabb szöveggel, a megoldásukkor előkerült buktatókkal (azonos nevű résztvevők a tombolában, ismeretlen műveleti jel, ezres tagolású szám és logikai adat visszaírása fájlba).
- A letölthető fájlok neve a verziószámot is tartalmazza (például `PythonBasicsNotes2026ByJZv0.12.1.pdf`), és a `tools/release.sh` állítja elő őket.
- A GitHub által készített forráskód-csomagban csak a README, a licenc, a változásnapló és a `data` mappa van; a jegyzet forrása a repóban olvasható.

### Javítva

- 1. fejezet, 5. gyakorló feladat: a kiírandó két sor a PDF-ben és a GitHubon egy sorba folyt össze; most kódblokkban áll.

## [0.12] – 2026-12-24

Javítások egy teljes átnézés után, és új verziószámozás: a 0.12 azt jelenti, hogy mind a tizenkét fejezet kész.

### Hozzáadva

- 2.5: a `//` és a `%` viselkedése negatív számnál, és az eltérés a C#-tól.

### Módosítva

- 12.7 („B” feladatsor), 1. feladat: a teljesítéshez legalább 2,50-os átlag kell (eddig 2,00). Így a feltétel mindkét fele számít. A megoldás (E.2, `solutions/exam_b.py`) is ezt követi, és egy új próbaesettel bővült.
- 1.5: az ellenőrzőtáblázatban a teljes hibaüzenet áll, megjegyzéssel, hogy a Python tippje nem mindig talál.
- 3.5: a ponthatárok a szakmai vizsga skáláját követik (40, 50, 60 és 80 pont).
- 2.3, D.14: pontosabb megfogalmazás a lebegőpontos számokról és a vizsgán használt eszközökről.
- A forrásmegjelölés a fejezetek fejtáblájában áll, feladatszámokkal (**Forrás** sor); a borítóról lekerült.
- A verziószámozás szabálya (README).

### Javítva

- 11. fejezet, 5. gyakorló feladat (selejtezés): a második feltételre eddig egyetlen könyv sem illett. A határ most húsz kölcsönzés, és három könyv kerül a fájlba.
- A jegyzet elején a kiegészítők felsorolásából hiányzott az E függelék.
- PDF: a táblázatok fejsorába írt kód (például `max_index`) nem alakul nagybetűssé.

## [0.2] – 2026-12-09

Összefoglalók, kapott programok, ábrák, fogalomtár és a vizsgafeladatsorok megoldása.

### Hozzáadva

- **Összefoglalás** a 01–11. fejezet végén: a fejezet lényege néhány pontban és egy rövid programban.
- **Kapott program** rész a 02–11. fejezet végén: egy kész program megértése, majd módosítása ellenőrzőtáblázattal. A programok a `data` mappában vannak.
- **Törzsfeladatok** sor a 01–11. fejezet fejlécében: az az öt-hat feladat, amely a továbbhaladáshoz feltétlenül kell.
- 10.7 Lejátszási lista: készen kapott osztály használata modulból (`data/song.py`).
- Hat magyarázó ábra: változó (2.1), `while` ciklus (4.1), index (5.7), szeletelés (5.8), osztály és példány (10.1), fájlsorból objektum (11.3). Az ábrákat a `tools/figures.py` állítja elő.
- A hibakereső (debugger) használata a 4.5 feladatnál.
- Fogalomtár a jegyzet végén: 84 fogalom magyarul és angolul, rövid magyarázattal és az első előfordulás helyével.
- Kiegészítők, E függelék: a 12.6–12.8 feladatsorok megoldása részfeladatonként, megjegyzésekkel. A teljes fájlok a `solutions` mappában vannak.
- „Jó tudni” megjegyzések: az `isdigit()` korlátja (7.5), a paraméterként kapott lista nem másolat (7.8).

### Módosítva

- A 10. fejezet záró feladata (Focicsapat) új száma 10.8.
- 3.3: a születési év ellenőrzése az idei évet már nem fogadja el; az ellenőrzőtáblázat határesetekkel bővült.
- Pontosítások: típusjelölés a máshol talált kódban (2.2), a `**=` operátor (2.6, 2.8), a csomag fogalma (7.6), a sort feldolgozó konstruktor mint egyszerűsítés (10.3), a „mind olyan?” kérdés a nevezetes algoritmusok táblázatában (09. fejezet), a vizsga időbeosztása (12.2).
- README: a verziószám az aktuális kiadás (release) oldalára mutat; állandó link a legfrissebb kiadásra (`/releases/latest`).
- CHANGELOG: a verziók címsora a kiadás oldalára mutat.

## [0.1] – 2026-12-07

Az első változat.

### Hozzáadva

- Jegyzet (`python-notes.md`): tizenkét fejezet az első programtól a teljes vizsgafeladatsorokig. Minden feladat felépítése: cél, minta kimenet, új elem, működés, ellenőrzőtáblázat, továbbfejlesztési lehetőségek; a fejezetek végén „Mit ír ki?” kérdések, gyakorló feladatok és „Vizsgaszemmel” összefoglaló.
- 12. fejezet: a vizsga menete, munkamódszer, ellenőrzőlista, a tíz leggyakoribb hiba, kapott kód kiegészítése, három teljes feladatsor („A”, „B”, „C”) mintakimenettel és pontozótáblával.
- Kiegészítők (`python-appendices.md`): A – 33 kihívás pontgyűjtő lappal és jelvényekkel; B – 11 klasszikus programozási példa; C – 13 teknőcgrafikás feladat; D – 15 „pythonosabban” szakasz. A jegyzet feladatai végén utalás mutat a D függelék megfelelő szakaszára.
- Adatfájlok és kapott kódok a `data` mappában (UTF-8, pontosvesszővel tagolt, fejléc nélküli, kitalált adatok), leírásuk a `data/README.md` fájlban.
- PDF-építés: `tools/build.sh` (pandoc és Chromium), a teknőcgrafikás képekhez `tools/turtle_shot.py`.

[1.1.1]: https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v1.1.1
[1.1.0]: https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v1.1.0
[1.0.1]: https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v1.0.1
[1.0.0]: https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v1.0.0
[0.12.2]: https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v0.12.2
[0.12.1]: https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v0.12.1
[0.12]: https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v0.12
[0.2]: https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v0.2
[0.1]: https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v0.1
