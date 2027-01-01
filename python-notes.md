# Python programozási alapok

<!-- pdf-cover-begin -->
<!-- pdf-only
<div class="cover-school">
<img src="img/school_crest.png" alt="címer">
<p>Budapesti Műszaki Szakképzési Centrum<br><strong><a href="https://www.verebelyszki.hu/">Verebélÿ László Technikum</a></strong></p>
</div>
<p class="cover-title">Python programozási alapok</p>
<p class="cover-sub">Jegyzet és feladatgyűjtemény az ágazati alapvizsgához</p>
-->

<div class="credits">

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/)

Licenc: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu)

</div>

<!-- pdf-only
<p class="cover-year">2026</p>
-->
<!-- pdf-cover-end -->

## A jegyzetről: célok és elvek

**Mi a cél?** Aki végigdolgozza, meg tudja oldani az ágazati alapvizsga „Programozás Pythonban” feladatát. Ez három, egyre nehezebb részfeladat (8, 14 és 18 pont): egy rövid számolós vagy szöveges program, egy több lépésből álló program (gyakran játék), és egy adatfájl feldolgozása saját osztállyal (class). A jegyzet nulláról indul: a 00. fejezet az alapfogalmakkal, a telepítéssel és az első beállításokkal kezd.

**Programozni tanulsz, nem csak Pythont.** A Python jó első nyelv, mert kevés benne a kötelező formaság. A vizsga után más nyelv jön (C#), ezért a jegyzet azt tanítja, ami minden nyelvben ugyanúgy működik: változó, típus, elágazás, ciklus, lista, függvény, osztály, fájl. A nevezetes algoritmusokat (összegzés, megszámlálás, maximumkeresés, keresés) kézzel írjuk meg, mert így érted meg, mit csinál a gép. A Python saját, kényelmes megoldásairól a kiegészítők D függeléke szól.

**Hogyan épül fel?**

- **Egy fejezet egy alkalom.** Kivétel a 00.: azt saját gépen, az első alkalom előtt érdemes elvégezni. Az első hét fejezet az eszközöket adja a kezedbe, a 08–11. fejezet az algoritmusokat és az adatfájlok feldolgozását, a 12. fejezet a vizsgára készít fel. A 13. és a 14. fejezet ráadás: akkor kerül sorra, ha marad idő.
- Minden feladat **egy-két új elemet** hoz, minden más már ismert.
- A feladatok hétköznapi helyzetekről szólnak, és **kevés bennük a matematika**. A matekos és a versenyjellegű feladatok a kiegészítők A függelékében vannak.
- A feladatokhoz nincs mintamegoldás: a leírás, a minta kimenet és az **Ellenőrizd** táblázat együtt megmutatja, mikor jó a program. Kivétel a kiegészítők E függelékének tizenöt vizsgafeladatsora: a megoldásuk, kommentelt kóddal, a jegyzet repójának [`samples`](samples/README.md) mappájában van.
- **Honnan töltöd le az adatfájlokat és a kapott programokat?** A jegyzet [kiadási oldaláról](https://github.com/JuhaszZoltan/PythonBasics2026/releases/latest): a PDF mellett ott van a `PythonBasicsFiles2026ByJZ` kezdetű zip fájl. Kicsomagolva a `data` mappát találod benne: a feladatok erre hivatkoznak. Mellette a `samples` mappa a vizsgafeladatsorok megoldása. A szövegben a fájlok neve hivatkozás is: a repóban nyitja meg a fájlt.

**Milyen eszközökkel?** Python, Visual Studio Code, és semmi más. A programok a terminálba írnak és onnan olvasnak. Külön telepítendő csomag (package) egyik feladathoz sem kell.

**Elnevezés, tiszta kód.** A kódot embereknek írjuk: beszédes, angol nevek (`price`, `student_count`), sorszámozott név (`a1`, `szam2`) nincs. A Python elnevezési szokásait a [PEP 8](https://peps.python.org/pep-0008/) írja le: a változók és a függvények neve csupa kisbetű, a szavak között aláhúzás (`snake_case`). A kiírt szöveg magyar. A 02. fejezettől minden változó mellé odaírjuk a típusát is (type hint): a Python nem követeli meg, de így már most megszokod, amit a C# kötelezővé tesz.

**Felkészítés a tesztelésre.** Minden feladat végén az **Ellenőrizd** táblázat tesztesetek (test case) listája: mit csinálsz, és mi az elvárt eredmény (expected result). Van köztük tipikus eset, határérték (boundary value) és hibás bemenet is.

<!-- pdf-page-break -->

## Fejezetek

| Fejezet | Téma | Állapot |
|---|---|---|
| 00 | Kezdés: alapfogalmak, telepítés, első beállítások | lektorálásra vár |
| 01 | Első lépések: az első program | lektorálva |
| 02 | Változók, bekérés, számolás | lektorálva |
| 03 | Elágazások | lektorálva |
| 04 | Ismétlés feltétellel: `while` és a véletlen | lektorálva |
| 05 | Számlálós ciklus és szövegek: `for`, `range()`, `str` | lektorálva |
| 06 | Listák | lektorálva |
| 07 | Függvények és modulok | lektorálva |
| 08 | Nevezetes algoritmusok I.: összegzés, átlag, megszámlálás, kiválogatás | lektorálva |
| 09 | Nevezetes algoritmusok II.: minimum, maximum, eldöntés, keresés | lektorálva |
| 10 | Saját típus: osztály és objektum | lektorálva |
| 11 | Fájlkezelés | lektorálva |
| 12 | Vizsgafelkészítés | lektorálva |
| 13 | Ráadás: szótár (`dict`) | lektorálásra vár |
| 14 | Ráadás: kivételkezelés (`try`–`except`) | lektorálásra vár |

Kiegészítők (külön dokumentum): A – Kihívások, B – Klasszikus programozási példák, C – Teknőcgrafika (`turtle`), D – Pythonosabban, E – Vizsgafeladat-gyűjtemény.

## Hogyan használd?

Egy feladat felépítése:

1. **Cél**: mit tud majd a program.
2. **Minta kimenet**: ezt látod a terminálban, ha a program kész. A kiírásnak nem kell betűre egyeznie, de az adatoknak igen.
3. **Új elem**: amit ebben a feladatban tanulsz. A **Háttér** doboz arról szól, honnan jön egy fogalom: a megoldáshoz nem kell.
4. **Működés**: lépésről lépésre, mit csináljon a program.
5. **Ellenőrizd**: próbáld ki ezeket az eseteket. Ha mind jól működik, kész vagy.
6. **Továbbfejlesztési lehetőségek**: ötletek a program bővítésére, ha maradt időd.

**Ha kevés az idő.** Egy fejezet több feladatot tartalmaz, mint amennyi egy alkalomba kényelmesen belefér. A fejezet fejlécében a **Törzsfeladatok** sor azt az öt-hat feladatot nevezi meg, amelyre a következő fejezetek építenek: ezeket mindenképp oldd meg. A többi feladat ugyanazt gyakoroltatja más helyzetben; órán akkor kerül sorra, ha marad idő, különben otthonra való.

A fejezetek végén négy rövid rész áll: az **Összefoglalás** egy helyre gyűjti a fejezet új elemeit; a **Mit ír ki?** kódolvasást gyakoroltat; a **Kapott program** kész programot ad, amelyet előbb megértesz, utána átalakítasz (a vizsgán is előfordul ilyen feladat); a **Gyakorló feladatok** otthonra valók. A jegyzet végén **Fogalomtár** segít visszakeresni a szakszavakat.

### A minta kimenetek jelölései

| Jelölés | Jelentés |
|---|---|
| sima szöveg | amit a program ír ki |
| `«valami»` | amit **te** gépelsz be a terminálba, legtöbbször egy futó program kérdésére; a végén Entert nyomsz |
| `← megjegyzés` | magyarázat a mintához, nem része a kimenetnek |

**Ami a `«…»` jelek között áll, az nem kerül bele a kódba.** Csak azt mutatja, mit válaszolhat a felhasználó a futó programnak. Magukat a `«` és `»` jeleket sehová nem kell beírni, a terminálba sem.

A feladatokban szereplő nevek és adatok kitaláltak, és csak példák: a saját programodban nyugodtan használj másokat.

---

# 00 – Kezdés: alapfogalmak, telepítés, első beállítások

| | |
|---|---|
| **Témakör** | program, programozási nyelv, szintaxis és szemantika; fájl és mappa; a Python és a Visual Studio Code telepítése és beállítása |
| **Előfeltétel** | semmi: elég, ha tudsz gépelni és egeret használni |
| **Törzsfeladatok** | 0.1, 0.2, 0.5 (saját gépen a 0.3 és a 0.4 is) |
| **Becsült idő** | saját gépen kb. 1 óra, az első alkalom előtt otthon is elvégezhető |

Ez a fejezet azoknak szól, akik még soha nem programoztak. Először néhány alapfogalmat tisztázunk, utána felkerül a gépedre a két program, amelyre szükséged lesz. Ha iskolai gépen dolgozol, a Python és a VS Code már fent van: a 0.3 és a 0.4 kimarad.

---

## 0.1 Mi az a program, és mi az a programozási nyelv?

**Cél:** tudod, mit jelent a program, a forráskód, a szintaxis és a szemantika, és meg tudod különböztetni a programhibák három fajtáját.

> **Új elem: program, programozási nyelv, forráskód**
>
> A **program** utasítások (statement) sorozata, amelyeket a számítógép pontosan végrehajt. Olyan, mint egy recept, csak a szakács most nem gondolkodik: ha a receptből kimaradt, hogy a tojást fel kell törni, akkor héjastul kerül a tésztába.
>
> A számítógép processzora csak számokból álló utasításokat ért. Ezt embernek írni és olvasni nagyon nehéz, ezért születtek a **programozási nyelvek** (programming language): szigorú szabályú, emberek számára is olvasható nyelvek, amelyeket egy másik program fordít le a gépnek. Ilyen nyelv a Python, a C#, a Java és a JavaScript.
>
> Amit te írsz, az a **forráskód** (source code): egyszerű szöveg egy fájlban.

> **Új elem: szintaxis és szemantika**
>
> - A **szintaxis** (syntax) a nyelv írásszabályait jelenti: hová kell zárójel, vessző, idézőjel. Olyan, mint a helyesírás és a nyelvtan.
> - A **szemantika** (semantics) a leírtak jelentése: mi történik, ha a gép végrehajtja az utasítást.
>
> A magyar nyelvben is két külön dolog: „A szék megitta a reggelit.” nyelvtanilag hibátlan mondat, csak nincs értelme. A „Reggeli a megitta szék” viszont már mondatnak sem jó.
>
> A különbség azért fontos, mert egy ember a hibás mondatot is megérti, a számítógép nem: egyetlen hiányzó zárójel miatt az egész program el sem indul.

> **Új elem: háromféle hiba**
>
> | Hiba | Mi történik? | Példa |
> |---|---|---|
> | szintaktikai hiba (syntax error) | a program el sem indul | lemaradt egy záró idézőjel |
> | futás közbeni hiba (runtime error) | a program elindul, aztán megáll | nullával akarsz osztani |
> | logikai, más néven szemantikai hiba (logic error) | a program lefut, de rossz eredményt ad | az átlaghoz összeadás helyett szoroztál |
>
> Az első kettőnél a gép hibaüzenettel segít. A harmadikat neked kell észrevenned: ezért van minden feladat végén **Ellenőrizd** táblázat.

> **Háttér: honnan kapta a nevét a Python?**
>
> Nem a kígyóról. Guido van Rossum holland programozó 1989 karácsonyán, amikor zárva volt az irodája, szabadidős munkaként kezdett új nyelvet írni. Rajongott a *Monty Python Repülő Cirkusza* című angol humoros sorozatért, és tréfás kedvében erről nevezte el a nyelvet. A kígyós logó később született.
>
> A nyelv első nyilvános változata 1991-ben jelent meg. Ma a világ egyik legtöbbet használt programozási nyelve: adatelemzéshez, webes alkalmazásokhoz, tudományos számításokhoz és oktatáshoz is ezt választják.

**Működés:**

Ehhez a feladathoz nem kell gép. Döntsd el az alábbi hibákról, melyik fajtába tartoznak:

1. A program a bruttó ár helyett a nettó árat írja ki.
2. A `print("Szia"` sorból hiányzik a záró zárójel.
3. A program bekér egy számot, de a felhasználó azt írja be, hogy `tíz`, és a program hibaüzenettel leáll.
4. A program a téglalap területét kérdezi, de a kerületét számolja ki.

**Ellenőrizd:**

| Kérdés | Válasz |
|---|---|
| 1. | logikai: a program lefut, csak nem azt adja, amit kell |
| 2. | szintaktikai: a program el sem indul |
| 3. | futás közbeni: az indulás és a bekérés még rendben volt |
| 4. | logikai: a képlet szabályosan van leírva, de mást jelent |

**Továbbfejlesztési lehetőségek:**

- Írj egy pontos „programot” egy ismerősödnek: hogyan készül a szendvics? Ő csak azt tegye meg, ami szó szerint le van írva. Hányadik lépésnél akadt el?
- Nézz utána, milyen nyelven készült a kedvenc játékod vagy alkalmazásod.

---

## 0.2 Fájlok és mappák

**Cél:** látod a fájlok kiterjesztését, és van egy mappád, amelybe a programjaid kerülnek.

> **Új elem: fájl, mappa, kiterjesztés, útvonal**
>
> - A **fájl** (file) egy névvel ellátott adatcsomag a gépen: egy kép, egy dokumentum vagy éppen a programod.
> - A **mappa** (folder, más néven könyvtár, directory) fájlokat és további mappákat tartalmaz.
> - A fájl nevének vége, a pont utáni rész a **kiterjesztés** (extension). Ebből tudja a gép, mi van a fájlban. A Python-programok kiterjesztése `.py`, például `hello.py`.
> - Az **útvonal** (path) megmondja, hol van a fájl: `C:\Users\boglarka\Documents\python\ch01\hello.py`. A mappákat a `\` jel (backslash) választja el.
>
> Névadás: a mappák és a fájlok nevében ne legyen ékezet és szóköz. Használj angol kisbetűket, számokat és aláhúzást: `business_card.py`, nem `névjegy kártya.py`.

**Működés:**

1. Nyisd meg a Fájlkezelőt (**Windows + E**).
2. A Windows alapból elrejti a kiterjesztéseket. Kapcsold be őket: *Megtekintés → Megjelenítés → Fájlnévkiterjesztések*.

   <p class="figure screenshot"><img src="img/screens/explorer_extensions.png" alt="A Fájlkezelő Megtekintés menüjében a Megjelenítés almenü; bekeretezve a Fájlnévkiterjesztések" width="460"></p>

3. A *Dokumentumok* mappában hozz létre egy új mappát `python` néven (jobb gomb → *Új → Mappa*). Ebbe kerül majd minden fejezet saját mappája.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnézel egy tetszőleges fájlt a Fájlkezelőben | a nevében látszik a kiterjesztés (például `.txt`, `.pdf`, `.jpg`) |
| Megnyitod a *Dokumentumok* mappát | ott van benne a `python` mappa, csupa kisbetűvel |

**Továbbfejlesztési lehetőségek:**

- Ha a *Dokumentumok* mappádat a OneDrive szinkronizálja, az nem baj: a programjaidról így másolat is készül. Ha viszont internet nélkül is dolgoznál, a mappára jobb gombbal kattintva válaszd a *Mindig megőrizve ezen az eszközön* lehetőséget.

---

## 0.3 A Python telepítése

**Cél:** a gépeden fut a Python.

**Minta kimenet** (a terminálban):

```text
PS C:\Users\boglarka> «python --version»
Python 3.15.3      ← nálad más szám is állhat itt
```

> **Új elem: értelmező és terminál**
>
> - A Python az **értelmező** (interpreter): az a program, amely elolvassa és végrehajtja, amit írtál. Ablaka nincs, a háttérben dolgozik.
> - A **terminál** (terminal) egy ablak, amelybe parancsokat gépelsz, és amelybe a programod ír. A parancsot Enterrel indítod. A sor eleje azt a mappát mutatja, amelyben éppen állsz.

**Működés:**

1. Nyisd meg a Microsoft Store-t, és keresd meg a **Python Install Manager** alkalmazást, vagy kattints erre a hivatkozásra: [Python Install Manager](https://apps.microsoft.com/detail/9NQ7512CXL7T). A kiadója a Python Software Foundation.

   <p class="figure screenshot"><img src="img/screens/store_python_install_manager.png" alt="A Python Install Manager oldala a Microsoft Store-ban" width="460"></p>

2. Kattints a *Beszerzés* (vagy *Telepítés*) gombra, és várd meg, amíg végez. Ha a Store nálad nem működik, a [python.org/downloads](https://www.python.org/downloads/) oldalról ugyanezt a telepítőt töltheted le. A kettő közül csak az egyikre van szükség.
3. Nyiss egy terminált: kattints a Start gombra, írd be, hogy `terminál`, és nyomj Entert.
4. Írd be, hogy `python`, és nyomj Entert. Az első alkalommal a telepítő letölti a legfrissebb Pythont: várd meg, amíg végez. Közben beállítási kérdéseket is feltehet: mindegyiknél elég Entert nyomnod, az alapválasz megfelel.
5. Ha megjelent a `>>>` jel, a Python elindult, és utasításra vár. Írd be, hogy `exit()`, és nyomj Entert: ezzel kilépsz.
6. Írd be, hogy `python --version`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `python --version` | megjelenik a verziószám: 3.12 vagy nagyobb |
| `python`, majd a `>>>` után `2 + 3` | `5`; a kilépés: `exit()` |

> **Ha nem működik**
>
> | Mit látsz? | Mit tegyél? |
> |---|---|
> | „Python was not found”, vagy megnyílik a Store | a Gépházban keress rá: *Alkalmazás-végrehajtási aliasok* (App execution aliases), és kapcsold be a *Python* nevű sorokat; utána nyiss új terminált |
> | a `python` nem indul, de a `py` igen | ugyanez a megoldás; addig is használhatod a `py` parancsot |
> | régi verzió jelenik meg | a gépen már volt Python, és az indul el. Írd be, hogy `pymanager install 3`: ez telepíti a legfrissebbet. Ezután a Gépházban, a *Telepített alkalmazások* között keresd meg a régi Pythont és a *Python Launchert*, távolítsd el őket, és nyiss új terminált. A telepített változatokat a `pymanager list` sorolja fel |
> | macOS-t vagy Linuxot használsz | a python.org telepítője vagy a rendszered csomagkezelője kell; a parancs neve `python3` |

---

## 0.4 A Visual Studio Code telepítése

**Cél:** a gépeden van egy szerkesztő, amelyben a programjaidat írod.

> **Jó tudni: miért kell külön szerkesztő?**
>
> Programot a Jegyzettömbben is lehetne írni, hiszen a forráskód egyszerű szöveg. A **Visual Studio Code** (röviden VS Code) viszont színezi a kódot, már gépelés közben jelzi a hibákat, és egy kattintással futtatja a programot. Ingyenes. A hasonló nevű Visual Studio egy másik, jóval nagyobb program: a C# tanulásakor találkozol majd vele.

**Működés:**

1. Töltsd le a telepítőt innen: [code.visualstudio.com](https://code.visualstudio.com/). Windowson a kék *Download for Windows* gomb a megfelelő.
2. Indítsd el a letöltött fájlt, és fogadd el a felajánlott beállításokat. Rendszergazdai jog nem kell hozzá.
3. Indítsd el a VS Code-ot. Az első alkalommal üdvözlőablak fogad, és GitHub-bejelentkezést kínál. Erre most nincs szükséged: kattints jobb alul a *Continue without Signing In* feliratra.
4. A következő lapon válassz színtémát, majd kattints a *Get Started* gombra. A jegyzet képein a *Light 2026* téma látszik; a sötét téma is jó, válaszd azt, amelyik nem fárasztja a szemed.
5. Ha jobb oldalon megjelenik egy *Chat* panel, zárd be a sarkában lévő ✕ gombbal. A 0.5 feladatban végleg kikapcsolod.

> **Jó tudni: miért nincs most szükség a Chat panelre?**
>
> A panel mögött egy mesterséges intelligencia van, amely kódot ír helyetted. Később hasznos segítség lehet, de most éppen az a cél, hogy **te** tanulj meg programozni: a vizsgán segítség nélkül kell megoldanod a feladatokat. Aki az elején a géppel íratja a megoldást, az nem tudja megítélni, jó-e, amit kapott.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elindítod a VS Code-ot a Start menüből | megnyílik, a menüsorában *File*, *Edit*, *Selection*, *View* áll |

**Továbbfejlesztési lehetőségek:**

- A VS Code felülete magyarra állítható, de maradj az angolnál: a hibaüzenetek, a leírások és a későbbi munkahelyed eszközei is angolul beszélnek.
- A színtémát később is lecserélheted: *File → Preferences → Themes → Color Theme*.

---

## 0.5 A VS Code beállítása

**Cél:** a VS Code érti a Pythont, magától ment, és szól, ha elrontod a típusokat. Ezt a beállítást egyszer kell elvégezned, utána minden fejezetben érvényes.

**Működés:**

1. Nyisd meg a 0.2 feladatban készített `python` mappát: *File → Open Folder…*, keresd meg a mappát, és kattints a *Mappa kiválasztása* gombra.
2. Jelöld megbízhatónak a mappát. Ha felül a *Restricted Mode* kezdetű szürke sáv látszik, kattints benne a *Manage* feliratra, majd a *Trust* gombra. (Régebbi változatban felugró ablak kérdez rá: ott a *Yes, I trust the authors* a jó válasz.) A bizalom a mappában lévő összes almappára is érvényes, ezért elég egyszer megtenned.

<p class="figure screenshot"><img src="img/screens/vscode_trust.png" alt="A Workspace Trust lap két oszlopa; a bal oldaliban bekeretezve a Trust gomb" width="560"></p>

3. Telepítsd a Python bővítményt (extension). Kattints a bal oldali sávban az *Extensions* ikonra (négy kis négyzet), írd be a keresőbe, hogy `Python`, és annál, amelyiknek a kiadója a **Microsoft**, kattints az *Install* gombra. Ha már megnyitottál egy `.py` fájlt, a VS Code magától is felajánlja ezt a bővítményt.

<p class="figure screenshot"><img src="img/screens/vscode_python_extension.png" alt="Az Extensions panel a Python bővítménnyel; bekeretezve az Extensions ikon és az Install gomb" width="560"></p>

4. A telepítés után megnyílhat egy *Get Started with Python Development* lap: bezárhatod.
5. Kapcsold be az automatikus mentést: *File → Auto Save*. Ha bekapcsoltad, a menüben pipa áll előtte.
6. Kapcsold be a típusellenőrzést: *File → Preferences → Settings* (vagy **Ctrl + ,**), a keresőbe írd be, hogy `type checking mode`, és a *Python › Analysis: Type Checking Mode* beállítást állítsd `basic` értékre. A kereső alatt a *User* fül legyen kiválasztva, mert az minden mappára érvényes.

<p class="figure screenshot"><img src="img/screens/vscode_type_checking.png" alt="A beállítások között a Type Checking Mode; bekeretezve a User fül és a basic érték" width="400"></p>

7. Ugyanitt kapcsold ki a mesterséges intelligenciát: a keresőbe írd be, hogy `disable ai features`, és tegyél pipát a *Chat: Disable AI Features* elé. Eltűnik a *Chat* panel, és a VS Code nem ajánl fel kész kódot gépelés közben.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnézed az ablak tetejét | nincs ott a *Restricted Mode* sáv |
| Az *Extensions* ikonra kattintasz | a telepített bővítmények között ott a **Python** |
| Lenyitod a *File* menüt | az *Auto Save* előtt pipa áll |
| A beállítások keresőjébe beírod: `type checking mode` | a beállítás értéke `basic` |
| A beállítások keresőjébe beírod: `disable ai features` | a beállítás előtt pipa áll, *Chat* panel nincs |

---

## 0.6 Az első próba

**Cél:** meggyőződsz róla, hogy minden a helyén van: a gépeden lefut egy egysoros program. Azt, hogy mit jelent, az 1.2 feladatban tanulod meg.

**Minta kimenet:**

```text
Működik!
```

**Működés:**

1. Az *Explorer* panelen (a bal oldali sáv legfelső ikonja) vidd az egeret a `python` mappanév fölé, és kattints a *New File…* ikonra.
2. A fájl neve legyen `test.py`. A kiterjesztést is írd be.
3. Gépeld be ezt az egy sort: `print("Működik!")`
4. Kattints jobb felül a ▷ gombra (*Run Python File*). Alul megnyílik a terminál, és megjelenik a kimenet.

<p class="figure screenshot"><img src="img/screens/vscode_window.png" alt="A VS Code ablaka az első programmal, négy számozott résszel" width="540"></p>

A kép számai: ① a fájljaid listája (*Explorer*), ② a szerkesztő, ide írod a programot, ③ a futtatás gombja, ④ a terminál, itt jelenik meg a kimenet. A terminálban a kimenet előtt mindig ott áll egy hosszú sor: ez az a parancs, amellyel a VS Code elindította a programodat (a képen a felhasználó neve ki van takarva). Nem kell vele foglalkoznod.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatod a programot | a terminálban megjelenik: `Működik!` |
| Átírod a szöveget, és újra futtatod | az új szöveg jelenik meg |

> **Ha nem működik**
>
> | Mit látsz? | Mit tegyél? |
> |---|---|
> | nincs ▷ gomb a jobb felső sarokban | nincs telepítve a Python bővítmény (0.5), vagy a fájl neve nem `.py` végű |
> | felül szürke sáv: *Restricted Mode* | a mappa nem megbízható: *Manage → Trust* (0.5) |
> | az ékezetes betűk körül kis keret van | ugyanez az ok, és ugyanez a megoldás |
> | a VS Code azt kéri, válassz értelmezőt (*Select Interpreter*) | válaszd a listából a legnagyobb számú Pythont; ha üres a lista, a 0.3 maradt ki |
> | a kimenet a régi szöveg | nem mentetted el a fájlt: **Ctrl + S**, és kapcsold be az *Auto Save*-et |

---

## Összefoglalás

| Fogalom | Mit jelent? |
|---|---|
| program | utasítások sorozata, amelyet a gép pontosan végrehajt |
| forráskód | a program szövege, ahogy te megírod |
| szintaxis | az írásszabályok: hogyan kell leírni |
| szemantika | a jelentés: mit csinál |
| értelmező | a program, amely a forráskódodat végrehajtja: nálunk ez a Python |
| terminál | ablak, amelybe parancsokat gépelsz, és amelybe a programod ír |

Ha a 0.6 programja lefutott, a géped készen áll. Jöhet az első fejezet.

---

# 01 – Első lépések: az első program

| | |
|---|---|
| **Témakör** | munkakörnyezet; az első program; kiírás (`print()`); megjegyzés; a hibaüzenetek olvasása; egész szám, valós szám, szöveg |
| **Előfeltétel** | 00. fejezet: a Python és a VS Code telepítve és beállítva |
| **Törzsfeladatok** | 1.1, 1.2, 1.3, 1.5, 1.6 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |

A program utasításait a számítógép sorban, felülről lefelé hajtja végre. Ebben a fejezetben megírod az első programjaidat, és megtanulod elolvasni, mit üzen a Python, ha valamit elrontottál. Hibázni fogsz, mindenki hibázik: a programozás nagy része a hibák megkeresése és kijavítása.

---

## 1.1 Munkakörnyezet

**Cél:** megvan az első fejezet mappája, nyitva van a VS Code-ban, és a terminál is ebben a mappában áll.

**Minta kimenet** (a VS Code termináljában):

```text
PS C:\Users\boglarka\Documents\python\ch01> «python --version»
Python 3.15.3      ← nálad más szám is állhat itt
```

> **Jó tudni: miért kell minden fejezetnek saját mappa?**
>
> A VS Code mindig egy mappával dolgozik: annak a fájljait mutatja, és a terminálja is ott indul. A programod is innen keresi majd az adatfájlokat (11. fejezet). Ha rossz mappa van nyitva, a program nem találja a fájlt. Szokd meg: minden óra elején az aznapi fejezet mappáját nyitod meg.

**Működés:**

1. A *Dokumentumok* `python` mappájában hozz létre egy `ch01` nevű mappát (chapter 01, vagyis 1. fejezet).
2. Nyisd meg a VS Code-ban: *File → Open Folder…* Ha felül megjelenik a *Restricted Mode* sáv, tedd megbízhatóvá a mappát (0.5 feladat). Ha a `python` mappát már megbízhatónak jelölted, ez a sáv nem jelenik meg.
3. Nyiss terminált: *Terminal → New Terminal*.
4. Írd be: `python --version`, és nyomj Entert.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A terminálba beírod: `python --version` | megjelenik a verziószám, például `Python 3.15.3` |
| Megnézed a terminál sorának elejét | a `ch01` mappád útvonalát mutatja |
| Megnézed az *Explorer* panel tetejét | a mappa neve `ch01` |

**Továbbfejlesztési lehetőségek:**

- A terminálban a `dir` parancs kilistázza a mappa tartalmát. Most még üres.

---

## 1.2 Helló, világ!

**Cél:** az első programod kiír egy köszönést a terminálba. A programozók hagyományosan ezzel a programmal kezdenek minden új nyelvet.

**Minta kimenet:**

```text
Helló, világ!
```

> **Új elem: a `print()` függvény és a szöveg**
>
> ```python
> print("Helló, világ!")
> ```
>
> - A `print` egy **függvény** (function): egy névvel ellátott, kész művelet. A `print` azt írja ki a terminálba, amit a zárójelek között megadsz neki.
> - A zárójelek közé írt adat neve **argumentum** (argument).
> - A szöveget idézőjelek közé kell tenni. A programozók a szöveget **stringnek** hívják (magyarul karakterlánc); a Pythonban a típus neve `str`.
> - A Python megkülönbözteti a kis- és a nagybetűt: a `print` működik, a `Print` nem.

> **Új elem: a program futtatása**
>
> - Új fájl: a VS Code bal oldalán, az *Explorer* panelen kattints a *New File…* ikonra, és add meg a nevet kiterjesztéssel együtt: `hello.py`.
> - Futtatás: a szerkesztő jobb felső sarkában kattints a ▷ gombra (*Run Python File*). Alul megnyílik a terminál, és megjelenik a kimenet.
> - A futtatás mindig a lemezre mentett fájlt futtatja. Ha a fájl nevénél a fülön egy pötty látszik, még nincs elmentve (**Ctrl+S**). Bekapcsolt *Auto Save* mellett ezzel nincs dolgod.
>
> **Hogyan fut a programod?** A Python **értelmezett** (interpreted) nyelv: az értelmező fogja a `.py` fájlt, és sorról sorra végrehajtja. A **fordított** (compiled) nyelveknél, mint amilyen a C#, egy fordítóprogram (compiler) előbb az egész forráskódból futtatható fájlt készít, és azt indítod el.

> **Háttér: honnan jön a „Hello, World!”?**
>
> Szinte minden nyelv tanulása ezzel a programmal kezdődik. A szokás Brian Kernighan nevéhez fűződik: az első ismert változat az ő 1972-es oktatóanyagában szerepel, igazán ismertté pedig az 1978-as *The C Programming Language* című könyv tette, amelyet Dennis Ritchie-vel írt.
>
> A program azóta próba is. Ha lefut, akkor a szerkesztő és az értelmező is rendben van a gépeden.

> **Jó tudni: miért gépeld be, ha másolni is lehet?**
>
> Másolni gyorsabb, de a jegyzet arra épít, hogy közben rutint szerzel a kódírásban, és azt a másolás nem adja meg. Gépelés közben minden jelet észreveszel: hol van idézőjel, zárójel, vessző. Néha el is rontasz valamit, és ezekből a hibákból tanulod meg olvasni a hibaüzeneteket.
>
> A mozdulatokat a kezed is megjegyzi, ugyanúgy, mint rajzolásnál vagy hangszeren: ez az izommemória. Eleinte lassú leszel, és sok jelet keresned kell a billentyűzeten. Ez mindenkinél így kezdődik. Később a gyakori sorok maguktól jönnek, és a figyelmed a feladatra marad.

> **Jó tudni: a szerkesztő is ír helyetted**
>
> A kódot nem mindig balról jobbra írjuk, mint egy levelet, és a VS Code is besegít. Eleinte ez szokatlan, ezért tudd, mire számíts:
>
> - **A párokat bezárja.** Ha leírod a `(` vagy a `"` jelet, rögtön megjelenik mögötte a párja, a kurzor pedig a kettő között marad. Írd be a tartalmat, utána begépelheted a záró jelet is: a szerkesztő ilyenkor átlép a meglévőn, nem ír be még egyet.
> - **Kétszer is ott lehet a záró jel.** Ha a nyilakkal, az **End** billentyűvel vagy az egérrel már a záró jel mögé léptél, ne gépeld be újra, mert megduplázódik. Ebből `SyntaxError` lesz, pedig te azt gépelted, ami a jegyzetben áll.
> - **Neveket ajánl.** Néhány betű után lista nyílik; az **Enter** és a **Tab** beírja a kijelölt nevet, az **Esc** bezárja a listát. Ha új sort szeretnél kezdeni, de a lista nyitva van, előbb nyomj **Esc**-et.
>
> Sok programozó előbb a párt írja meg, `print("")`, és csak utána tölti ki: így nem marad le a záró jel. Próbáld ki te is. Bármelyik módszert választod, minden zárójel és idézőjel után nézz fel a képernyőre, és azt olvasd el, ami ott áll, ne azt, amit gépelni akartál.

**Működés:**

1. Hozd létre a `ch01` mappában a `hello.py` fájlt.
2. Írd bele a fenti egy sort. Gépeld be, ne másold, és figyeld meg, mikor jelenik meg a záró zárójel és a záró idézőjel.
3. Futtasd a programot.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatod a programot | a terminálban megjelenik: `Helló, világ!` |
| Átírod a szöveget a saját nevedre, és újra futtatod | a terminálban az új szöveg áll |
| A `print` szót nagy `P`-vel írod, és futtatod | a program nem ír ki semmit, hibaüzenetet kapsz (`NameError`); javítsd vissza |
| Kitörlöd a záró idézőjelet, és futtatod | hibaüzenetet kapsz (`SyntaxError`); javítsd vissza |
| A sor végére még egy `)` jelet írsz, és futtatod | megint `SyntaxError`: a fölösleges jel ugyanúgy hiba, mint a hiányzó; javítsd vissza |

**Továbbfejlesztési lehetőségek:**

- Írj a program végére még egy `print()` sort, amely a mai dátumot írja ki szövegként.
- A terminálból is futtathatod a programot: írd be, hogy `python hello.py`. A ▷ gomb ugyanezt teszi helyetted.

---

## 1.3 Névjegykártya

**Cél:** a program egy karakterekből rajzolt névjegykártyát ír ki. A kódban megjegyzés jelzi, mit csinál a program, és ki készítette.

**Minta kimenet:**

```text
+--------------------------------+
|  Kiss Boglárka                 |
|  szoftverfejlesztő tanuló      |
|                                |
|  boglarka.kiss@example.com     |
+--------------------------------+

Kelt: Budapest
```

> **Új elem: több utasítás, üres sor, megjegyzés**
>
> - Egy sorba egy utasítást írunk. A Python felülről lefelé, sorban hajtja végre őket.
> - Minden `print()` új sorban kezdi a kiírást. Az üres zárójeles `print()` egy üres sort ír ki.
> - A `#` jeltől a sor végéig tartó rész **megjegyzés** (comment): a Python nem foglalkozik vele, az embereknek szól. Azt írd le benne, amit a kódból nem lehet kiolvasni: mire való a program, miért így oldottad meg.
>
> ```python
> # Névjegykártya
> # Készítette: Kiss Boglárka
>
> print("+--------+")
> print()             # üres sor
> ```
>
> A kódban hagyott üres sor nem jelenik meg a kimenetben: csak a kód tagolására való.

> **Új elem: a programozás jelei a magyar billentyűzeten**
>
> | Jel | Neve | Hogyan írod be? |
> |---|---|---|
> | `"` | idézőjel | Shift + 2 |
> | `'` | aposztróf | Shift + 1 |
> | `(` `)` | zárójelek | Shift + 8, Shift + 9 |
> | `=` | egyenlőségjel | Shift + 7 |
> | `+` | plusz | Shift + 3 |
> | `/` | perjel | Shift + 6 |
> | `_` | aláhúzás | Shift + - |
> | `:` | kettőspont | Shift + . |
> | `#` | kettőskereszt | AltGr + X |
> | `*` | csillag | AltGr + - |
> | `\` | fordított perjel (backslash) | AltGr + Q |
> | <code>&#124;</code> | függőleges vonal | AltGr + W |
> | `[` `]` | szögletes zárójelek | AltGr + F, AltGr + G |
> | `{` `}` | kapcsos zárójelek | AltGr + B, AltGr + N |
> | `<` `>` | kisebb, nagyobb | AltGr + Í, AltGr + Y (vagy AltGr + M, AltGr + .) |
> | `;` | pontosvessző | AltGr + , |
>
> Az **AltGr** a szóköz jobb oldalán lévő billentyű. A számbillentyűzeten a `+`, `-`, `*`, `/` jelek kombináció nélkül is elérhetők.
>
> Amíg a jeleket keresed, a billentyűzetet nézed, és könnyű nem észrevenni, hogy a VS Code a záró jelet már beírta (1.2). Minden zárójel és idézőjel után nézz vissza a képernyőre.

**Működés:**

1. Hozz létre új fájlt `business_card.py` néven.
2. Az első két sor megjegyzés legyen: a program címe és a készítő neve.
3. Írd ki a saját névjegyedet a minta szerint: felső keret, név, foglalkozás, üres sor a kereten belül, e-mail-cím, alsó keret.
4. A névjegy alá írj ki egy üres sort, majd a keltezést.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatod a programot | a keret jobb oldala egyenes: minden sor ugyanolyan hosszú |
| Megszámolod a kimenet sorait | a névjegy hat sor, utána egy üres sor, majd a keltezés |
| Megnézed a kimenetet | a megjegyzések szövege nem jelenik meg |
| Az egyik `print` elé `#` jelet írsz, és futtatod | az a sor hiányzik a kimenetből |

**Továbbfejlesztési lehetőségek:**

- Tegyél a névjegyre telefonszámot és weboldalt is.
- A keret vízszintes vonalát nem kell végiggépelned: a `print("-" * 32)` harminckétszer írja ki a kötőjelet.
- Egy sort gyorsan megjegyzéssé alakíthatsz és vissza a **Ctrl + ü** kombinációval (angol billentyűzeten **Ctrl + /**).

---

## 1.4 Étlap

**Cél:** egy étterem napi ajánlata jelenik meg rendezett oszlopokban. Közben megtanulod, hogyan írsz ki több adatot egyetlen `print()` utasítással, és hogyan kerül a szövegbe sortörés, tabulátor vagy idézőjel.

**Minta kimenet:**

```text
MAI AJÁNLAT
===========
Leves:  gulyásleves
Főétel: rántott sajt
        rizzsel és tartármártással
Ital:   házi málnaszörp

A ház kedvence: "Nagyi rétese"
Menü ára: 2890 Ft
Asztalfoglalás: 06-1-555-0199
Nyitva:
H-P 11-15
Szo 11-14
```

> **Új elem: escape karakterek**
>
> Vannak jelek, amelyeket nem tudsz egyszerűen begépelni egy szövegbe. Ezeket a `\` jellel kezdődő **escape karakterekkel** (escape sequence) írod le:
>
> | Ezt írod | Ez lesz belőle |
> |---|---|
> | `\n` | új sor (new line) |
> | `\t` | tabulátor: a következő oszlopra ugrik |
> | `\"` | idézőjel a szövegen belül |
> | `\\` | maga a `\` jel |
>
> ```python
> print("Nyitva:\nH-P 11-15")
> print("Leves:\tgulyásleves")
> print("A ház kedvence: \"Nagyi rétese\"")
> ```

> **Új elem: több argumentum, `sep` és `end`**
>
> - A `print()` egyszerre több adatot is kiír, ha vesszővel választod el őket. A kimenetben szóköz kerül közéjük:
>   `print("Menü ára:", 2890, "Ft")` → `Menü ára: 2890 Ft`
> - A `sep` (separator, elválasztó) megadja, mi kerüljön az adatok közé a szóköz helyett:
>   `print("06", "1", "555", "0199", sep="-")` → `06-1-555-0199`
> - Az `end` megadja, mi kerüljön a kiírás végére az új sor helyett. Ha üres szöveget adsz meg, a következő `print()` ugyanabban a sorban folytatja:
>
> ```python
> print("Asztalfoglalás: ", end="")
> print("06", "1", "555", "0199", sep="-")
> ```
>
> A `sep` és az `end` névvel megadott argumentum (keyword argument): mindig a többi adat után áll.

**Működés:**

1. Hozz létre új fájlt `menu.py` néven.
2. Írd ki a címet, és húzd alá egyenlőségjelekkel.
3. A leves, a főétel és az ital neve előtt tabulátor álljon, hogy egy oszlopba kerüljenek. A főétel köretét a következő sorban írd ki, szintén tabulátorral kezdve.
4. Egy üres sor után írd ki a ház kedvencét: a neve idézőjelek között jelenjen meg.
5. A menü árát három argumentummal írd ki: szöveg, szám, szöveg.
6. A telefonszámot négy darabból rakd össze a `sep` segítségével. Az „Asztalfoglalás:” felirat külön `print()` legyen, és a telefonszám ugyanabban a sorban folytatódjon.
7. A nyitvatartás három sorát egyetlen `print()` írja ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatod a programot | az ételek neve egy oszlopban kezdődik |
| Megnézed a ház kedvencét | a név körül idézőjel látszik, a `\` jel nem |
| Megnézed az árat | a szám előtt és után pontosan egy szóköz van |
| Megnézed a telefonszámot | a felirattal egy sorban áll, a részei között kötőjel van |
| Megszámolod a `print` szót a nyitvatartásnál | egy van belőle, a kimenet mégis három sor |
| Az „Ital:” címkét átírod „Üdítőital:”-ra, és futtatod | az ital neve kijjebb csúszik: a tabulátor nem igazít, csak a következő oszlopra ugrik |

**Továbbfejlesztési lehetőségek:**

- Írd ki a főételt és a köretet egyetlen `print()` utasítással.
- Írj az étlap alá egy útvonalat, amelyben `\` jel van: `C:\menu\today.txt`. Mi történik, ha csak egy `\` jelet írsz a `t` elé?
- Próbáld ki: `print("a", "b", "c", sep="\n")`.

---

## 1.5 Hibavadászat

**Cél:** egy kapott program öt hibáját keresed meg és javítod ki a hibaüzenetek alapján. A vizsgán is előfordulhat, hogy kész kódot kell javítanod vagy kiegészítened.

**Minta kimenet** (a kijavított programé):

```text
Bevásárlólista
--------------
1. kenyér
2. tej
3. alma
4. sajt
5. vaj
```

**A hibás program:** gépeld be pontosan így, a hibákkal együtt, `shopping_list.py` néven.

```python
print("Bevásárlólista")
print("--------------")
print("1. kenyér)
Print("2. tej")
print("3. alma"
  print("4. sajt")
print(5. vaj)
```

> **Új elem: a hibaüzenet olvasása**
>
> Ha a Python nem érti a programodat, megáll, és a terminálba írja, mi a baja:
>
> ```text
>   File "C:\Users\boglarka\Documents\python\ch01\shopping_list.py", line 3
>     print("1. kenyér)
>           ^
> SyntaxError: unterminated string literal (detected at line 3)
> ```
>
> Alulról felfelé olvasd:
>
> 1. Az utolsó sor a hiba fajtája és rövid leírása.
> 2. Fölötte a hibás sor, alatta egy `^` jel mutatja, hol akadt el a Python.
> 3. A `line 3` a sor száma a fájlban. A VS Code a sorok elé írja a sorszámot.
>
> | Hiba | Mit jelent? | Tipikus ok |
> |---|---|---|
> | `SyntaxError` | szintaktikai hiba (syntax error): a sor nem szabályos Python | hiányzó vagy fölösleges idézőjel, zárójel, vessző |
> | `IndentationError` | hibás behúzás (indentation) | szóköz a sor elején, ahol nem kell |
> | `NameError` | a Python nem ismeri ezt a nevet | elgépelt név, nagybetű kisbetű helyett, lemaradt idézőjel |
> | `TypeError` | a művelet nem végezhető el ilyen típusú adatokkal | szöveg és szám összeadása |
>
> A Python egyszerre csak egy hibát mutat. Javítsd ki, futtasd újra, és jön a következő. A hiba néha nem abban a sorban van, amelyet az üzenet mutat, hanem az előzőben: ha egy sorban nem találod, nézd meg a fölötte lévőt is.
>
> A VS Code már gépelés közben piros hullámvonallal jelzi a gyanús részeket. Vidd fölé az egeret, és megmutatja az okát.

> **Háttér: az első „bug”**
>
> A programhibát az egész világon *bug*nak, vagyis bogárnak hívják, a hibakeresés ezért *debugging*. A szó a mérnökök nyelvében régi: Thomas Edison már az 1870-es években így nevezte az elektromos berendezések hibáit.
>
> A leghíresebb bogár azonban igazi volt. 1947-ben a Harvard Egyetem Mark II számítógépe hibázott, és a kezelői az egyik relében egy beszorult molylepkét találtak. Beragasztották a gép naplójába ezzel a megjegyzéssel: „az első eset, amikor tényleg bogarat találtunk”. A történetet Grace Hopper, a programozás egyik úttörője tette ismertté.

**Működés:**

1. Gépeld be a hibás programot. A VS Code közben beírja a hiányzó záró jeleket (1.2), és a 7. sort is beljebb kezdi: ezeket most töröld ki. Akkor jó, ha a programod betűre olyan, mint a fenti. Ezután futtasd.
2. Olvasd el a hibaüzenet utolsó sorát és a sor számát. Javítsd ki a hibát, és futtasd újra.
3. Ismételd, amíg a program hibaüzenet nélkül le nem fut. Jegyezd fel megjegyzésként a program végére, melyik sorban mi volt a hiba.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatod az eredeti programot | `SyntaxError: unterminated string literal`, 3. sor (lezáratlan szöveg) |
| Kijavítod a 3. sort, futtatod | `SyntaxError: '(' was never closed`, 5. sor (hiányzó záró zárójel) |
| Kijavítod az 5. sort, futtatod | `IndentationError: unexpected indent`, 6. sor (szóközök a sor elején) |
| Kijavítod a 6. sort, futtatod | `SyntaxError: invalid syntax. Perhaps you forgot a comma?`, 7. sor (a szöveg nincs idézőjelben; a Python vesszőt javasol, de ez csak tipp, és nem mindig talál) |
| Kijavítod a 7. sort, futtatod | az első három sor megjelenik, utána `NameError: name 'Print' is not defined`, 4. sor |
| Kijavítod a 4. sort, futtatod | a teljes lista megjelenik, hibaüzenet nincs |

Figyeld meg az utolsó előtti esetet: a `NameError` csak akkor derült ki, amikor a futás odaért, ezért előtte három sor már megjelent. A szintaktikai hibáknál a program el sem indult.

**Továbbfejlesztési lehetőségek:**

- Rontsd el szándékosan a `hello.py` programot háromféleképpen, és nézd meg, milyen üzenetet kapsz. Melyiket jelzi előre a VS Code piros hullámvonallal?
- Cserélj programot a padtársaddal: mindketten rejtsetek el három hibát a saját névjegykártyátokban, és javítsátok ki a másikét.

---

## 1.6 Pénztár

**Cél:** a Python számol helyetted: a program egy bevásárlás tételeit és a végösszeget írja ki. Közben kiderül, mi a különbség a `3` és a `"3"` között.

**Minta kimenet:**

```text
Pénztár
-------
3 kenyér: 2697 Ft
2 tej: 898 Ft
1 sajt: 1890 Ft
-------
Fizetendő: 5485 Ft
Fejenként (4 fő): 1371.25 Ft
```

> **Új elem: számok és műveletek**
>
> Az idézőjel nélkül írt szám szám, és számolni lehet vele. A Python kétféle számot ismer:
>
> - **egész szám** (integer), a típus neve `int`: `3`, `899`, `-12`
> - **valós szám**, más néven lebegőpontos szám (floating-point number), a típus neve `float`: `2.5`, `1371.25`. A tizedesjel pont, nem vessző!
>
> | Művelet | Jel | Példa | Eredmény |
> |---|---|---|---|
> | összeadás | `+` | `3 + 4` | `7` |
> | kivonás | `-` | `10 - 4` | `6` |
> | szorzás | `*` | `3 * 899` | `2697` |
> | osztás | `/` | `10 / 4` | `2.5` |
>
> A műveleti jeleket **operátornak** (operator) hívjuk. A sorrend ugyanaz, mint matematikából: előbb a szorzás és az osztás, utána az összeadás és a kivonás. Zárójellel változtathatsz rajta: `(2 + 3) * 4`.
>
> Az osztás eredménye mindig `float`, akkor is, ha egész jön ki: `8 / 2` eredménye `4.0`.

> **Új elem: a szám és a szöveg nem ugyanaz**
>
> ```python
> print(3 + 4)        # 7      két szám összege
> print("3" + "4")    # 34     két szöveg egymás után fűzve
> print("3" * 4)      # 3333   a szöveg négyszer egymás után
> print(2,5 + 1)      # 2 6    a vessző itt két külön adatot jelent!
> print(2.5 + 1)      # 3.5
> ```
>
> A `"3"` egy szöveg, amely történetesen egy számjegyből áll. A Python nem találgat: a szöveget szövegként, a számot számként kezeli. Ha kíváncsi vagy egy adat típusára, kérdezd meg a `type()` függvénnyel: `print(type("3"))` → `<class 'str'>`.

**Működés:**

1. Hozz létre új fájlt `checkout.py` néven.
2. Írd ki a fejlécet és az elválasztó vonalat.
3. Egy kenyér 899 Ft, egy tej 449 Ft, a sajt 1890 Ft. A tételek árát a Python számolja ki: a `print()` argumentuma a szorzás legyen, ne a fejben kiszámolt eredmény.
4. A végösszeget egyetlen kifejezéssel számold ki.
5. Négyen vásároltatok közösen: írd ki, mennyi jut egy főre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatod a programot | a tételek: 2697, 898 és 1890 Ft; a végösszeg 5485 Ft |
| Megnézed az egy főre jutó összeget | `1371.25` (tizedesponttal) |
| A kenyér árát mindenhol 900-ra írod át | a kenyér 2700 Ft, a végösszeg 5488 Ft, fejenként `1372.0` |
| A fejenkénti összegnél kitörlöd a zárójelet az összeg körül | más, hibás eredményt kapsz: az osztás megelőzi az összeadást |
| A `3 * 899` köré idézőjelet teszel | a kimenetben a `3 * 899` szöveg áll, nem az eredmény |
| Új sorba beírod: `print("3" + 4)` | a VS Code már futtatás előtt pirossal aláhúzza; futtatva `TypeError` (szöveget és számot nem lehet összeadni); töröld ki a sort |

Az átírásnál három helyen kellett javítanod a kenyér árát. A következő fejezetben megtanulod, hogyan elég egy helyen megadni: erre való a változó.

**Továbbfejlesztési lehetőségek:**

- Írd ki, mennyi a visszajáró egy 10 000 forintos bankjegyből.
- Vegyél fel még két tételt, és igazítsd hozzá a végösszeget.
- Próbáld ki: `print(10 / 3)`. Hány tizedesjegyet kapsz? A kerekítésről a következő fejezet szól.

---

## Összefoglalás

- A program utasítások sorozata egy `.py` kiterjesztésű szövegfájlban. A Python felülről lefelé, sorban hajtja végre őket.
- A `print()` kiír a terminálba. A szöveg idézőjelek között áll; az üres `print()` üres sort ad.
- A `#` jel utáni rész megjegyzés: az olvasónak szól, a Python átugorja.
- Escape karakterek a szövegben: `\n` új sor, `\t` tabulátor, `\"` idézőjel, `\\` maga a `\` jel.
- A `print()` több adatot is kiír, vesszővel elválasztva. A `sep` megadja, mi kerüljön közéjük, az `end` azt, mi kerüljön a végére.
- A hibaüzenetet alulról felfelé olvasd: az utolsó sor a hiba fajtája (`SyntaxError`, `IndentationError`, `NameError`), fölötte a hibás sor és a sorszáma. A Python egyszerre egy hibát mutat.
- A `3` szám, a `"3"` szöveg. Számolni számokkal lehet (`+`, `-`, `*`, `/`); az egész szám típusa `int`, a valósé `float`, a szövegé `str`. A tizedesjel pont.

A fejezet mintái egy programban:

```python
# Napi ajánlat: a megjegyzés megmondja, mit csinál a program.
print("Napi ajánlat")                       # szöveg kiírása
print()                                     # üres sor
print("Leves:\tgulyásleves")                # \t: tabulátor
print("Ár:", 1890, "Ft")                    # több adat, közöttük szóköz
print("06", "1", "555", "0199", sep="-")    # 06-1-555-0199
print("Két menü: ", end="")                 # a sor nem ér véget
print(2 * 1890)                             # 3780: a Python számol
print("3" + "4")                            # 34: két szöveg összefűzve
print(10 / 4)                               # 2.5: az osztás eredménye float
```

## Mit ír ki?

Előbb írd le papírra, szerinted mi jelenik meg, utána futtasd le. Ahol tévedtél, keresd meg az okát a fejezetben.

```python
print("2 + 2")
print(2 + 2)
print("2" + "2")
print("Ha", "ha", sep="")
print("A", end="-")
print("B")
print("x\ny")
print(1, 2, 3, sep=" < ")
print(9 / 3)
```

## Gyakorló feladatok

1. **Levélcím.** Írd ki a saját (vagy egy kitalált) postacímedet három sorban: név, utca és házszám, irányítószám és település. Oldd meg három `print()` utasítással, majd egyetlen eggyel is.
2. **Fenyőfa.** Rajzolj karakterekből fenyőfát vagy házat. Legalább hat sorból álljon.
3. **Órarend.** Írd ki egy napod beosztását két oszlopban (időpont és tevékenység), tabulátorral igazítva.
4. **Mennyi az annyi?** Számoltasd ki a Pythonnal, és írd ki mondatba foglalva: hány perc egy hét, és hány másodperc egy nap.
5. **Idézet.** Írd ki pontosan ezt a két sort:

   ```text
   Azt mondta: "szia"
   C:\python\ch01
   ```

   Ha a két sor jól jelenik meg, de mellettük egy `SyntaxWarning: invalid escape sequence` figyelmeztetést is látsz, akkor a `\` jelet csak egyszer írtad le. Ez itt véletlenül működik; egy `C:\new` nevű mappánál a `\n` már új sort kezdene.
6. **Javítsd ki!** Az alábbi program négy hibát tartalmaz. Gépeld be betűre így, és töröld ki, amit a szerkesztő hozzátesz. Javítás után az első sora ez legyen: `Összesen: 12 alma`

   ```python
   # Almák összeszámolása
   print("Összesen:" 5 + 7, "alma)
     print("Kész")
   prnt("Viszlát!")
   ```

---

# 02 – Változók, bekérés, számolás

| | |
|---|---|
| **Témakör** | változó és értékadás; bekérés a billentyűzetről (`input()`); típusok és típuskonverzió (`int()`, `float()`); type hint; f-string és kerekítés; aritmetikai operátorok (`//`, `%`, `**`); konstans |
| **Előfeltétel** | 01. fejezet: `print()`, szöveg és szám, a program futtatása |
| **Törzsfeladatok** | 2.1, 2.2, 2.3, 2.5, 2.6, 2.9 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |
| **Forrás** | a 2.2, 2.3 és 2.6–2.9 feladat, valamint az 1. és az 5–8. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Az előző fejezet programjai mindig ugyanazt írták ki. Egy igazi program adatot kér a felhasználótól, megjegyzi, számol vele, és az eredményt írja ki. Ehhez kell a **változó**. A fejezet végére meg tudod oldani az alapvizsga első, legkönnyebb részfeladatának több korábbi változatát.

**Olvasnivaló a fejezethez:** [An Informal Introduction to Python](https://docs.python.org/3/tutorial/introduction.html) (a hivatalos Python-oktatóanyag bevezetője, angolul).

---

## 2.1 Bemutatkozás

**Cél:** a program megkérdezi a nevedet és a lakhelyedet, majd név szerint köszönt.

**Minta kimenet:**

```text
Hogy hívnak? «Boglárka»
Hol laksz? «Vác»
Szia, Boglárka!
Vác szép hely. Üdv a tanfolyamon!
```

> **Jó tudni: mi kerül a kódba, és mi a terminálba?**
>
> Ez az első program, amely választ vár tőled. A mintában a `«…»` jelek között az áll, amit **futás közben, a terminálba** gépelsz be:
>
> | A mintában | Ki írja? | Hová kerül? |
> |---|---|---|
> | `Hogy hívnak?` | a program | a kódodba, az `input()` zárójelei közé (ezt mindjárt megtanulod) |
> | `«Boglárka»` | te, a felhasználó szerepében | a terminálba, a kérdés után, a `« »` jelek nélkül; a végén Entert nyomsz |
>
> A kódban tehát sem a `Boglárka` szó, sem a `« »` jel nem szerepel. A válasz minden futtatáskor más lehet, éppen ezért kéri be a program. Ugyanez érvényes a jegyzet összes mintájára.

> **Új elem: változó és értékadás**
>
> A **változó** (variable) egy névvel ellátott tároló a gép memóriájában: adatot teszel bele, és később a nevével hivatkozol rá.
>
> Ebben a kis példában még mi írjuk be az értéket a kódba. A feladatban majd a felhasználó adja meg, az `input()` segítségével (lásd lejjebb).
>
> ```python
> name = "Boglárka"
> print(name)
> ```
>
> - Az `=` jel itt nem egyenlőséget jelent, hanem **értékadást** (assignment): a jobb oldalon álló érték bekerül a bal oldalon álló változóba. Úgy olvasd: „a `name` legyen `"Boglárka"`”.
> - A változó neve idézőjel nélkül áll. A `print(name)` a változó tartalmát írja ki, a `print("name")` magát a `name` szót.
>
> **Névadás:**
>
> - a név betűvel kezdődik, betűkből, számjegyekből és aláhúzásból állhat, szóköz nem lehet benne;
> - csupa kisbetű, a szavak között aláhúzás (`snake_case`): `first_name`, `total_price`;
> - angol szó legyen, és mondja meg, mi van a változóban: `city` jó, `c` vagy `valtozo1` nem;
> - a Python saját szavai (keyword, például `if`, `for`, `class`) nem használhatók névnek. A VS Code ezeket más színnel írja.

<p class="figure diagram"><img src="img/figures/variable.svg" alt="Két változó: a name tárolóban a Boglárka, a city tárolóban a Vác szöveg" width="440"></p>

> **Új elem: bekérés (`input()`)**
>
> ```python
> name = input("Hogy hívnak? ")
> ```
>
> Az `input()` függvény kiírja a zárójelben megadott kérdést, megvárja, amíg a felhasználó begépel valamit és **Entert** nyom, majd a begépelt szöveget visszaadja. Az értékadás ezt teszi el a `name` változóba. A kérdés végére tegyél szóközt, hogy a válasz ne tapadjon hozzá.
>
> A futó program a terminálban vár rád: kattints a terminálba, ott gépeld be a választ.

> **Új elem: f-string**
>
> Ha egy szöveg nyitó idézőjele elé `f` betűt írsz, a szövegben a kapcsos zárójelek közé írt változó helyére a tartalma kerül:
>
> ```python
> print(f"Szia, {name}!")
> ```
>
> Ezt **f-stringnek** (formatted string) hívják. A `{ }` közé számítás is kerülhet: `f"Jövőre {age + 1} éves leszel."`

**Működés:**

1. Hozz létre a `python` mappádban egy `ch02` mappát, nyisd meg a VS Code-ban, és készíts benne `intro.py` nevű fájlt.
2. Kérd be a nevet a `name`, a lakhelyet a `city` változóba.
3. Írd ki a két mondatot f-stringgel.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Boglárka`, `Vác` | `Szia, Boglárka!` és `Vác szép hely. Üdv a tanfolyamon!` |
| Két szóból álló név: `Kiss Boglárka` | a teljes név megjelenik |
| Mindkét kérdésre csak Entert nyomsz | `Szia, !`: a program lefut, a változóban üres szöveg van |
| Kitörlöd az `f` betűt az egyik `print()`-ből | a kimenetben szó szerint `{name}` áll |

**Továbbfejlesztési lehetőségek:**

- Kérd be a kedvenc ételt is, és írj róla egy harmadik mondatot.
- Írd ki a nevet kétszer egy mondatban: egy változót akárhányszor felhasználhatsz.

---

## 2.2 Éves fizetés

**Cél:** a program bekéri a havi fizetést, és kiírja az éveset. Közben kiderül, hogy a bekért adat mindig szöveg, és számolni csak átalakítás után lehet vele.

**Minta kimenet:**

```text
Havi bruttó fizetés (Ft): «450000»
Éves fizetés: 5400000 Ft
```

*Emlékeztető: a `«450000»` a te válaszod. Ne a kódba írd, hanem a futó programnak, a terminálba, a `« »` jelek nélkül, majd nyomj Entert (2.1 feladat).*

> **Új elem: típuskonverzió (`int()`)**
>
> Az `input()` mindig szöveget (`str`) ad vissza, akkor is, ha számjegyeket gépeltél be. Próbáld ki:
>
> ```python
> salary = input("Havi bruttó fizetés (Ft): ")
> print(salary * 12)      # 450000450000450000… tizenkétszer egymás után
> ```
>
> Az `int()` függvény a szövegből egész számot készít. Ezt **típuskonverziónak** (type conversion) hívjuk:
>
> ```python
> salary = int(input("Havi bruttó fizetés (Ft): "))
> ```
>
> Belülről kifelé olvasd: az `input()` bekéri a szöveget, az `int()` számmá alakítja, az értékadás elteszi a változóba.
>
> Ha a szöveg nem egész szám (`sok`, `450 000`, `12.5`), az `int()` nem tud vele mit kezdeni, és a program `ValueError` hibával leáll. Egyelőre ezt elfogadjuk; a 04. fejezetben megtanulod újra bekérni a hibás adatot.

> **Új elem: type hint**
>
> A változó neve után kettősponttal odaírhatod, milyen típusú adatot szánsz bele. Ez a **type hint** (típusjelölés):
>
> ```python
> monthly_salary: int = int(input("Havi bruttó fizetés (Ft): "))
> name: str = input("Hogy hívnak? ")
> ```
>
> A Python futás közben nem ellenőrzi a jelölést, de a VS Code igen: ha bekapcsoltad a típusellenőrzést (0.5 feladat), aláhúzza, ha a változóba más típusú adat kerülne. A jelölés tehát nem alakít át semmit, csak kimondja a szándékodat, hogy a szerkesztő számon kérhesse.
>
> <p class="figure screenshot"><img src="img/screens/vscode_type_error.png" alt="A quantity: int = &quot;3&quot; sorban a VS Code pirossal aláhúzza a szöveget" width="400"></p>
>
> A képen a `quantity` egész számnak van szánva, de szöveget kapna: a hibás rész piros aláhúzást kap, még a futtatás előtt.
>
> Mostantól minden változót type hinttel hozunk létre. Sok más nyelvben, például a C#-ban, ez nem választható, hanem kötelező.
>
> Az interneten és más könyvekben talált Python-kódban a változók mellől a típusjelölés többnyire hiányzik. Ez nem hiba: a Python nem követeli meg, a program nélküle is ugyanúgy fut. Mi azért írjuk ki, mert segít a szerkesztőnek és az olvasónak, és előkészíti a következő nyelvet.

> **Háttér: kinek szól a típus?**
>
> A nyelvek két táborra oszlanak aszerint, mikor derül ki, hogy rossz típusú adat van egy változóban. A **statikusan típusos** nyelvekben (C#, Java) a változó típusa rögzített, és a fordító a program indítása előtt ellenőrzi. A **dinamikusan típusos** nyelvekben (Python, JavaScript) a típus az értékhez tartozik, ugyanaz a változó később mást is tárolhat, és a hiba csak futás közben jön elő.
>
> A type hint a kettő között van: a Python átugorja, a szerkesztő viszont ellenőrzi helyetted. A gyakorlott Python-fejlesztők nagyobb programban ezért használják, te pedig így könnyebben váltasz majd C#-ra.

**Működés:**

1. Új fájl: `salary.py`.
2. Kérd be a havi fizetést egész számként a `monthly_salary` változóba.
3. Számold ki az éves fizetést egy új változóba (`yearly_salary`), és írd ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `450000` | `Éves fizetés: 5400000 Ft` |
| `0` | `Éves fizetés: 0 Ft` |
| `sok` | a program leáll: `ValueError: invalid literal for int()…` |
| `450 000` (szóközzel) | ugyanúgy `ValueError` |
| Szám nélkül, csak Entert nyomsz | `ValueError: invalid literal for int() with base 10: ''`. A két aposztróf között nincs semmi: üres szöveget kapott az `int()` |
| A kérdésbe beleírod a mintabeli választ is: `"Havi bruttó fizetés (Ft): «450000» "` | a program kiírja, de ez csak a kérdés szövege: a választ ugyanúgy neked kell begépelned. Ha csak Entert nyomsz, az előző sor hibáját kapod |
| Kitörlöd az `int( )` hívást, a type hint marad | a VS Code aláhúzza a sort: a változó `int`, de szöveget kapna |

**Továbbfejlesztési lehetőségek:**

- Írd ki a heti fizetést is (egy év 52 hét). Milyen típusú lesz az eredmény?
- Kérd be a nevet is, és a válasz így szóljon: `Boglárka éves fizetése: 5400000 Ft`.

---

## 2.3 Pénzváltó

**Cél:** a program eurót vált forintra egy rögzített árfolyamon, és az eredményt két tizedesjegyre írja ki.

**Minta kimenet:**

```text
Hány eurót váltasz? «120.5»
Árfolyam: 1 EUR = 392.5 Ft
120.5 EUR = 47296.25 Ft
```

> **Új elem: valós szám bekérése és kiírása**
>
> - A `float()` függvény a szövegből valós számot készít: `eur: float = float(input("Hány eurót váltasz? "))`. A tizedesjel itt is pont: a `120,5` hibát okoz.
> - Az f-stringben a változó neve után kettősponttal megadhatod a kiírás formáját. A `:.2f` jelentése: valós szám, két tizedesjegyre kerekítve.
>
> ```python
> price: float = 1234.5678
> print(f"{price:.2f}")    # 1234.57
> print(f"{price:.0f}")    # 1235
> print(f"{price}")        # 1234.5678
> ```
>
> A formázás csak a kiírást változtatja meg, a változóban a pontos érték marad.
>
> **Miért kell kerekíteni?** A gép a valós számokat kettes számrendszerben tárolja, ezért némelyik számítás eredménye a sokadik tizedesjegyben pontatlan: `print(0.1 + 0.2)` eredménye `0.30000000000000004`. Ez nem hiba, a lebegőpontos számokkal minden nyelvben így van. Pénzt és mért adatot ezért mindig formázva írunk ki.

> **Új elem: konstans**
>
> Azt az értéket, amely a program futása közben nem változik, a program elején adjuk meg, csupa nagybetűs névvel. Ez a **konstans** (constant):
>
> ```python
> EUR_RATE: float = 392.5    # 1 euró ára forintban
> ```
>
> A Python nem tiltja meg, hogy később átírd: a nagybetűs név egy megállapodás, amely azt üzeni az olvasónak, hogy ehhez ne nyúljon. Ha az árfolyam változik, egyetlen helyen kell átírnod.

**Működés:**

1. Új fájl: `exchange.py`. Az első sorban add meg az árfolyamot konstansként (a mintában kitalált érték szerepel).
2. Kérd be az eurót valós számként.
3. Számold ki a forintösszeget, majd írd ki az árfolyamot és az eredményt két tizedesjegyre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `120.5` | `120.5 EUR = 47296.25 Ft` |
| `100` | `100.0 EUR = 39250.00 Ft` (az egésznek begépelt szám is `float` lett) |
| `0.1` | `0.1 EUR = 39.25 Ft` |
| `120,5` (vesszővel) | a program leáll: `ValueError: could not convert string to float` |
| Az árfolyamot 400-ra írod át, és `100`-at váltasz | `40000.00 Ft`; csak a konstans sorát kellett módosítanod |

**Továbbfejlesztési lehetőségek:**

- A pénzváltó 0,3% kezelési költséget von le. Írd ki a költséget és a kézhez kapott összeget is.
- Készítsd el a fordított irányt: forintból euró.

---

## 2.4 Szobafestés

**Cél:** a program a szoba méreteiből kiszámolja a festendő felületet és a szükséges festék mennyiségét.

**Minta kimenet:**

```text
Szoba hossza (m): «4.2»
Szoba szélessége (m): «3.5»
Belmagasság (m): «2.6»
Falfelület: 40.04 m2
Mennyezet: 14.70 m2
Festendő összesen: 54.74 m2
Két réteghez 13.7 liter festék kell.
```

> **Új elem: kifejezés és műveleti sorrend**
>
> A **kifejezés** (expression) értékekből, változókból és operátorokból áll, és a Python egyetlen értékké számolja ki: `2 * (length + width) * height`.
>
> A műveletek sorrendje (precedencia):
>
> 1. zárójel
> 2. szorzás és osztás (`*`, `/`)
> 3. összeadás és kivonás (`+`, `-`)
>
> Az azonos szintű műveletek balról jobbra haladnak. Ha bizonytalan vagy, tegyél zárójelet: a fölösleges zárójel nem hiba, a hiányzó az.
>
> ```python
> print(2 + 3 * 4)      # 14
> print((2 + 3) * 4)    # 20
> ```
>
> Hosszú számítást bonts lépésekre, és minden részeredménynek adj beszédes nevet. Így könnyebb megtalálni a hibát, és a kód magától elmondja, mit számol.

**Működés:**

1. Új fájl: `painting.py`. Két konstans: egy liter festék 8 m²-re elég (`COVERAGE`), és két réteget festünk (`LAYERS`).
2. Kérd be a szoba hosszát, szélességét és magasságát méterben.
3. A falfelület a szoba kerülete szorozva a magassággal: 2 · (hossz + szélesség) · magasság. Az ajtót és az ablakot most nem vonjuk le.
4. A mennyezet területe: hossz · szélesség.
5. Az összes felületet szorozd a rétegek számával, és oszd el azzal, amennyire egy liter elég.
6. A területeket két, a festéket egy tizedesjegyre írd ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `4.2`, `3.5`, `2.6` | fal 40.04, mennyezet 14.70, összesen 54.74 m2; 13.7 liter |
| `5`, `4`, `2.7` | fal 48.60, mennyezet 20.00, összesen 68.60 m2; 17.1 liter |
| A falfelület képletéből kitörlöd a zárójelet | hibás eredmény: a szorzás megelőzi az összeadást |
| A `LAYERS` értékét 1-re írod | a festék mennyisége a felére csökken |

**Továbbfejlesztési lehetőségek:**

- Vonj le a falfelületből egy ajtót (0,9 m × 2,1 m) és egy ablakot (1,5 m × 1,2 m).
- A festék literenként 3490 Ft. Írd ki, mennyibe kerül a festés.

---

## 2.5 Hány óra, hány perc?

**Cél:** a program egy percben megadott időtartamot órára és percre vált át. Ez a feladat szerepelt már alapvizsgán.

**Minta kimenet:**

```text
Időtartam percben: «135»
135 perc = 2 óra 15 perc
```

> **Új elem: egész osztás és maradék**
>
> Az osztásnak három operátora van:
>
> | Operátor | Jelentés | Példa | Eredmény |
> |---|---|---|---|
> | `/` | osztás, az eredmény mindig `float` | `135 / 60` | `2.25` |
> | `//` | egész osztás: hányszor van meg benne egészben | `135 // 60` | `2` |
> | `%` | maradék: mennyi marad az egész osztás után | `135 % 60` | `15` |
>
> A kettő együtt adja ki az eredeti számot: 2 · 60 + 15 = 135.
>
> A maradék sok mindenre jó: átváltásra (perc, óra, nap), oszthatóság vizsgálatára (ha `n % 2` értéke `0`, a szám páros), az utolsó számjegy leválasztására (`n % 10`).
>
> Negatív számnál a `//` lefelé kerekít, és pozitív osztónál a maradék sem lesz negatív: `-7 // 2` értéke `-4`, `-7 % 2` értéke `1`. Más nyelvekben ez eltérhet: C#-ban ugyanez `-3` és `-1`.

**Működés:**

1. Új fájl: `duration.py`. Kérd be az időtartamot egész számként.
2. Az órák száma az egész osztás eredménye, a megmaradó perceké a maradék.
3. Írd ki a minta szerint.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `135` | `135 perc = 2 óra 15 perc` |
| `60` | `1 óra 0 perc` |
| `59` | `0 óra 59 perc` |
| `1440` | `24 óra 0 perc` |
| `0` | `0 óra 0 perc` |

**Továbbfejlesztési lehetőségek:**

- Ugyanez másodpercekkel: 135 másodperc = 2 perc 15 másodperc.
- Bővítsd napokkal: 3000 perc = 2 nap 2 óra 0 perc.

---

## 2.6 Bankjegykiadó

**Cél:** a bankjegykiadó automata 10 000, 5 000 és 1 000 forintos bankjegyeket ad. A program megmondja, melyikből hány darab kell, ha a lehető legkevesebb bankjeggyel fizet ki egy ezerrel osztható összeget.

**Minta kimenet:**

```text
Felvenni kívánt összeg (Ft): «87000»
10 000 Ft-os: 8 db
5 000 Ft-os: 1 db
1 000 Ft-os: 2 db
```

> **Új elem: a változó értéke változhat; rövidített értékadás**
>
> A változóba új értéket tehetsz, a régi ilyenkor elvész. Az új érték számításához a régit is felhasználhatod:
>
> ```python
> amount: int = 87000
> amount = amount % 10000    # az amount új értéke 7000
> ```
>
> Matematikában ez a sor értelmetlen lenne, programban mindennapos: előbb kiszámolódik a jobb oldal a régi értékkel, az eredmény pedig bekerül a változóba.
>
> Mivel ez nagyon gyakori, van rövidebb írásmódja:
>
> | Rövid alak | Ugyanaz, mint |
> |---|---|
> | `x += 5` | `x = x + 5` |
> | `x -= 5` | `x = x - 5` |
> | `x *= 2` | `x = x * 2` |
> | `x /= 2` | `x = x / 2` |
> | `x //= 2` | `x = x // 2` |
> | `x %= 10` | `x = x % 10` |
> | `x **= 2` | `x = x ** 2` (a `**` a hatványozás jele, a 2.8 feladatban jön) |
>
> A type hintet csak egyszer, a változó létrehozásakor kell kiírni.

**Működés:**

1. Új fájl: `atm.py`. Kérd be az összeget egész számként.
2. A tízezresek száma: az összeg egész osztva 10 000-rel. Utána az összegből csak a maradék marad meg.
3. Ugyanez az ötezresekkel, majd az ezresekkel.
4. Írd ki a három darabszámot.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `87000` | 8, 1 és 2 db |
| `5000` | 0, 1 és 0 db |
| `4000` | 0, 0 és 4 db |
| `300000` | 30, 0 és 0 db |
| `87500` | 8, 1 és 2 db: az 500 Ft-ot a program szó nélkül elnyeli |

**Továbbfejlesztési lehetőségek:**

- Írd ki, mennyi maradt, amit az automata nem tud kifizetni (az `87500` esetén 500 Ft).
- Bővítsd 20 000 és 2 000 forintos bankjegyekkel.
- Írd ki, összesen hány darab bankjegyet ad ki az automata.

---

## 2.7 Útiköltség

**Cél:** a program kiszámolja, mennyi üzemanyag kell egy autóúthoz, és mennyibe kerül.

**Minta kimenet:**

```text
Út hossza (km): «215»
Fogyasztás (l/100 km): «6.4»
Üzemanyag ára (Ft/l): «615»
Szükséges üzemanyag: 13.76 liter
Útiköltség: 8462 Ft
```

> **Új elem: kerekítés (`round()`)**
>
> A `round()` függvény magát az értéket kerekíti, nem csak a kiírást:
>
> ```python
> print(round(8462.4))       # 8462    egészre kerekít, az eredmény int
> print(round(13.7649, 2))   # 13.76   két tizedesjegyre
> ```
>
> Mikor melyiket használd?
>
> - Ha csak a kiírás legyen rövidebb: `f"{value:.2f}"`.
> - Ha a kerekített értékkel akarsz tovább számolni, vagy egész számra van szükséged (forint, darab): `round()`.

**Működés:**

1. Új fájl: `trip.py`. Kérd be a három adatot valós számként.
2. A szükséges üzemanyag: út · fogyasztás / 100.
3. A költség az üzemanyag és az ár szorzata, egész forintra kerekítve (`int` típusú változóba).
4. Az üzemanyagot két tizedesjegyre, a költséget egészként írd ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `215`, `6.4`, `615` | `13.76 liter`, `8462 Ft` |
| `100`, `5`, `600` | `5.0 liter`, `3000 Ft` |
| `0`, `6.4`, `615` | `0.0 liter`, `0 Ft` |

**Továbbfejlesztési lehetőségek:**

- Négyen utaztok: írd ki az egy főre jutó költséget egész forintra kerekítve.
- Oda-vissza útra számolj.
- Próbáld ki: `round(2.5)` és `round(3.5)`. A Python a pontosan félre végződő számot a legközelebbi páros egész felé kerekíti, ezért az első eredménye `2`, a másodiké `4`.

---

## 2.8 Testtömegindex

**Cél:** a program a testtömegből és a magasságból kiszámolja a testtömegindexet (TTI): a kilogrammban mért tömeget el kell osztani a méterben mért magasság négyzetével.

**Minta kimenet:**

```text
Testtömeg (kg): «72»
Magasság (cm): «178»
Testtömegindex: 22.7
```

> **Új elem: hatványozás (`**`)**
>
> A `**` operátor hatványoz: `5 ** 2` eredménye `25`, `2 ** 10` eredménye `1024`. Rövidített értékadása is van: az `x **= 2` ugyanaz, mint az `x = x ** 2` (2.6 feladat).
>
> A hatványozás megelőzi a szorzást és az osztást, ezért a `weight / height ** 2` kifejezésben előbb a négyzetre emelés történik meg, utána az osztás. A teljes sorrend:
>
> 1. zárójel
> 2. hatványozás (`**`)
> 3. szorzás, osztás, egész osztás, maradék (`*`, `/`, `//`, `%`)
> 4. összeadás, kivonás (`+`, `-`)

**Működés:**

1. Új fájl: `bmi.py`. Kérd be a tömeget kilogrammban és a magasságot centiméterben.
2. Váltsd át a magasságot méterre egy új változóba. Jó szokás a mértékegységet a változó nevébe írni: `height_cm`, `height_m`.
3. Számold ki a testtömegindexet, és írd ki egy tizedesjegyre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `72`, `178` | `Testtömegindex: 22.7` |
| `90`, `200` | `22.5` |
| Kihagyod az átváltást, és centiméterrel számolsz | `0.0`: a mértékegység-hiba nem ad hibaüzenetet, csak rossz eredményt |

**Továbbfejlesztési lehetőségek:**

- Írd ki, hány kilogramm tartozna ugyanehhez a magassághoz 25-ös testtömegindex mellett.
- A magasságot méterben és centiméterben is írd ki: `178 cm = 1.78 m`.

---

## 2.9 Zöldséges nyugta

**Cél:** a fejezet záró feladata. A zöldséges három gyümölcsöt árul; a program megkérdezi, melyikből mennyit kérsz, és rendezett nyugtát ír ki.

**Minta kimenet:**

```text
Zöldséges stand
Alma: 450 Ft/kg, szilva: 690 Ft/kg, szőlő: 1290 Ft/kg

Hány kg almát kérsz? «1.5»
Hány kg szilvát kérsz? «0.8»
Hány kg szőlőt kérsz? «2»

NYUGTA
alma       1.5 kg      675 Ft
szilva     0.8 kg      552 Ft
szőlő      2.0 kg     2580 Ft
-----------------------------
Fizetendő:            3807 Ft
```

> **Új elem: igazítás az f-stringben**
>
> A kettőspont után megadhatod, hány karakter széles helyre kerüljön az érték, és melyik szélére igazodjon:
>
> ```python
> cost: int = 675
> print(f"{cost:>9} Ft")      #       675 Ft   jobbra igazítva, 9 karakter szélesen
> print(f"{1.5:>6.1f} kg")    #    1.5 kg      6 széles, egy tizedesjegy
> print(f"{'alma':<8}|")      # alma    |      balra igazítva, 8 karakter szélesen
> ```
>
> A `>` jobbra, a `<` balra igazít. A számokat jobbra szokás igazítani, hogy a helyiértékek egymás alá kerüljenek. A tabulátorral szemben ez akkor is tartja az oszlopot, ha az adatok hossza eltér.

**Működés:**

1. Új fájl: `greengrocer.py`. A három egységár konstans legyen.
2. Írd ki a kínálatot a konstansok felhasználásával, ne a számokat gépeld be újra.
3. Kérd be a három mennyiséget valós számként.
4. Számold ki a három részösszeget egész forintra kerekítve, majd a végösszeget.
5. Írd ki a nyugtát: a mennyiségek egy tizedesjeggyel, a forintösszegek jobbra igazítva álljanak egymás alatt.
6. Az elválasztó vonalat a `"-" * 29` kifejezéssel írd ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `1.5`, `0.8`, `2` | 675, 552 és 2580 Ft; fizetendő 3807 Ft |
| `0`, `0`, `0` | minden összeg 0 Ft, az oszlopok így is egymás alatt állnak |
| `10`, `10`, `10` | 4500, 6900 és 12900 Ft; fizetendő 24300 Ft; az ötjegyű szám sem tolja el az oszlopot |
| Az alma árát 500-ra írod át a konstansban | a kínálatban és a nyugtán is az új ár szerepel |

**Továbbfejlesztési lehetőségek:**

- Kérd be, mennyi pénzt ad a vevő, és írd ki a visszajárót.
- A végösszeg 5 forintra kerekítve fizetendő készpénzben: nézz utána a kerekítés szabályának, és valósítsd meg a `round()` segítségével.
- Vegyél fel egy negyedik gyümölcsöt.

---

## Összefoglalás

- A változó névvel ellátott tároló, az `=` jel értéket ad neki. A neve beszédes, kisbetűs, a szavak között aláhúzás áll.
- Az `input()` mindig szöveget ad vissza. Számoláshoz át kell alakítani: `int()` egész, `float()` valós számot készít belőle.
- Type hint: a név után kettősponttal a típus (`age: int = 32`). A változó létrehozásakor írjuk ki, egyszer.
- F-string: `f"Szia, {name}!"`. Formázás a kapcsos zárójelben: `:.2f` két tizedesjegy, `:>8` jobbra, `:<8` balra igazítás 8 karakter szélesen.
- A konstans a program elején áll, a neve CSUPA_NAGYBETŰ, és a program nem változtatja meg.
- Operátorok: `+`, `-`, `*`, `/`, egész osztás `//`, maradék `%`, hatványozás `**`. A sorrend: zárójel, hatványozás, szorzás és osztás, összeadás és kivonás.
- Rövidített értékadás: az `x += 5` ugyanaz, mint az `x = x + 5`.
- A `round(x)` egészre, a `round(x, 2)` két tizedesjegyre kerekít.

A fejezet mintái egy programban:

```python
EUR_RATE: float = 392.5                          # konstans

name: str = input("Hogy hívnak? ")               # szöveg bekérése
minutes: int = int(input("Hány perc? "))         # egész szám bekérése
euros: float = float(input("Hány euró? "))       # valós szám bekérése

hours: int = minutes // 60                       # egész osztás
rest: int = minutes % 60                         # maradék
forints: float = euros * EUR_RATE
total: int = round(forints)                      # kerekítés egészre
total += 500                                     # rövidített értékadás

print(f"Szia, {name}!")
print(f"{minutes} perc = {hours} óra {rest} perc")
print(f"{euros:.2f} euró = {forints:.2f} Ft")
print(f"{'Fizetendő':<12}{total:>8} Ft")
```

## Mit ír ki?

Előbb írd le papírra, szerinted mi jelenik meg, utána futtasd le.

```python
a: int = 7
b: int = 2
print(a / b)
print(a // b)
print(a % b)
print(a ** b)
print(2 + 3 * 4)
print(2 * 3 ** 2)
print(10 - 4 - 3)

x: int = 10
x += 5
x *= 2
x //= 4
print(x)

word: str = "12"
print(word + word)
print(int(word) + int(word))
print(f"{a} + {b} = {a + b}")
print(f"{3.14159:.2f}")
```

## Kapott program: mozijegy

A [`cinema.py`](data/cinema.py) fájl a jegyzet `data` mappájában van. Másold a `ch02` mappádba, és futtasd le néhányszor, mielőtt bármit átírsz.

```python
# Kapott program a 02. fejezethez: mozijegy-foglalás.
TICKET_PRICE: int = 2600
POPCORN_PRICE: int = 1500

name: str = input("Név: ")
tickets: int = int(input("Jegyek száma: "))
popcorns: int = int(input("Popcorn (db): "))

ticket_total: int = tickets * TICKET_PRICE
popcorn_total: int = popcorns * POPCORN_PRICE
total: int = ticket_total + popcorn_total

print(f"Foglalás: {name}")
print(f"{'Jegy':<10}{tickets:>3} db{ticket_total:>8} Ft")
print(f"{'Popcorn':<10}{popcorns:>3} db{popcorn_total:>8} Ft")
print(f"{'Összesen':<16}{total:>8} Ft")
```

**Előbb értsd meg:**

1. Mit ír ki a program 3 jegyre és 2 popcornra? Számold ki fejben, utána futtasd le.
2. Mit jelent a kiíró sorokban a `:<10`, a `:>3` és a `:>8`? Írd át az egyiket, és nézd meg, mi változik.
3. Miért éppen `:<16` áll az „Összesen” sorban? Számold össze, hány karakter széles a fölötte lévő sorokban az első két oszlop a `db` szóval együtt.

**Módosítsd:**

1. Lehessen üdítőt is rendelni, darabja 900 Ft. Az ár konstans legyen, az üdítő kapjon saját sort a kiírásban, és számítson bele a végösszegbe.
2. Az online foglalás 10% kedvezményt ad. A kedvezmény mértéke konstans. A program írja ki a kedvezmény összegét egészre kerekítve, alatta a fizetendő összeget.
3. A társaság egyenlően osztja el a fizetendő összeget, annyi felé, ahány jegyet vettek. Írd ki, mennyi jut egy főre egész forintban, és mennyi marad ki az osztásból.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 4 jegy, 2 popcorn, 1 üdítő | összesen 14300 Ft, kedvezmény 1430 Ft, fizetendő 12870 Ft; fejenként 3217 Ft, marad 2 Ft |
| 3 jegy, 0 popcorn, 0 üdítő | összesen 7800 Ft, kedvezmény 780 Ft, fizetendő 7020 Ft; fejenként 2340 Ft, marad 0 Ft |
| Megnézed a kiírás oszlopait | az új sorokban is pontosan egymás alatt állnak |


## Gyakorló feladatok

1. **Lakcím.** Kérd be az irányítószámot, a települést, a közterület nevét, jellegét (utca, tér…) és a házszámot, majd írd ki egy sorban: `2600 Vác, Tavasz utca 12.`
2. **Hány éves leszel?** Kérd be a születési évet, és írd ki, hányadik életévét tölti be a felhasználó idén. Az aktuális év legyen konstans.
3. **Mérföld.** Kérd be egy út hosszát mérföldben, és írd ki kilométerben, három tizedesjegyre. Egy mérföld 1,609344 km.
4. **Hányados.** Kérj be két egész számot, és írd ki a hányadosukat két tizedesjegyre, majd az egész hányadost és a maradékot is.
5. **Kör.** Kérd be egy kör sugarát, és írd ki a kerületét és a területét két tizedesjegyre. A π értéke legyen konstans: `PI: float = 3.14159`.
6. **Átlagsebesség.** Kérd be a megtett utat kilométerben és az időt órában, és írd ki az átlagsebességet egy tizedesjegyre.
7. **Üzemidő.** Kérd be egy gép üzemidejét másodpercben, és írd ki nap, óra, perc, másodperc bontásban.
8. **Hordó és kancsó.** Kérd be egy hordó és egy kancsó térfogatát literben, egész számként. Hány teli kancsó mérhető ki a hordóból, és mennyi marad benne?
9. **Utolsó számjegyek.** Kérj be egy legalább háromjegyű egész számot, és írd ki külön az utolsó számjegyét, majd az utolsó két számjegyéből álló számot.

> **Vizsgaszemmel.** Az ágazati alapvizsga első részfeladata (8 pont) jellemzően ennyit kér:
>
> - egy-két bekérés és típuskonverzió;
> - egy számítás;
> - formázott kiírás.
>
> A kiegészítők E függelékében tizenöt teljes gyakorló feladatsor van. Az E.1 és az E.15 első feladatát már most meg tudod oldani.

---

# 03 – Elágazások

| | |
|---|---|
| **Témakör** | logikai érték (`bool`) és relációs operátorok; `if`, `else`, `elif`; blokk és behúzás; szövegek összehasonlítása, `lower()`; logikai operátorok (`and`, `or`, `not`); egymásba ágyazott elágazás; gyökvonás a `math` modulból |
| **Előfeltétel** | 02. fejezet: változó, bekérés, típuskonverzió, f-string, aritmetikai operátorok (`%`, `**`), konstans |
| **Törzsfeladatok** | 3.1, 3.2, 3.3, 3.4, 3.6, 3.7 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |
| **Forrás** | a 3.1, 3.2, 3.5, 3.7 és 3.8 feladat, valamint az 1., 3., 4., 6. és 7. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Az eddigi programjaid minden futáskor ugyanazokat az utasításokat hajtották végre, ugyanabban a sorrendben. A legtöbb programnak azonban döntenie kell: más történik, ha a jelszó helyes, és más, ha hibás. Ebben a fejezetben megtanulod, hogyan válasszon a program két vagy több lehetőség közül. Ez az **elágazás** (branch).

**Olvasnivaló a fejezethez:** [if Statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements) (a hivatalos Python-oktatóanyagból, angolul).

---

## 3.1 Fagy van?

**Cél:** a program bekéri a külső hőmérsékletet. Ha fagypont alatt van, figyelmeztet; jó utat mindenképp kíván.

**Minta kimenet:**

```text
Külső hőmérséklet (°C): «-3.5»
Fagy van, öltözz fel melegen!
Jó utat!
```

Egy másik futtatás:

```text
Külső hőmérséklet (°C): «5»
Jó utat!
```

*Emlékeztető: a `«…»` közötti választ futás közben, a terminálba gépeled be, nem a kódba (2.1 feladat).*

> **Új elem: logikai érték és relációs operátorok**
>
> Egy összehasonlítás eredménye nem szám és nem szöveg, hanem **logikai érték** (`bool`). Kétféle lehet: `True` (igaz) vagy `False` (hamis). Mindkettőt nagy kezdőbetűvel kell írni.
>
> ```python
> print(-3.5 < 0)     # True
> print(5 < 0)        # False
> ```
>
> Az összehasonlítás jelei a **relációs operátorok**:
>
> | Operátor | Jelentés | Igaz például |
> |---|---|---|
> | `<` | kisebb | `3 < 5` |
> | `>` | nagyobb | `5 > 3` |
> | `<=` | kisebb vagy egyenlő | `5 <= 5` |
> | `>=` | nagyobb vagy egyenlő | `6 >= 5` |
> | `==` | egyenlő | `5 == 5` |
> | `!=` | nem egyenlő | `5 != 3` |
>
> Az egyenlőség jele a dupla egyenlőségjel. Az egyszeres (`=`) az értékadás: az nem kérdez, hanem beállít.

> **Új elem: `if` és a behúzás**
>
> Az `if` (ha) után egy **feltétel** (condition) áll, a sor végén kettőspont. Az alatta lévő, beljebb húzott sorok csak akkor futnak le, ha a feltétel igaz:
>
> ```python
> if temperature < 0:
>     print("Fagy van, öltözz fel melegen!")
>
> print("Jó utat!")
> ```
>
> Az összetartozó, egyformán behúzott sorok egy **blokkot** (block) alkotnak. A Pythonban a behúzás nem díszítés: ebből tudja a program, mi tartozik az `if`-hez. A blokk ott ér véget, ahol a sorok újra a margón kezdődnek.
>
> A behúzás mindig négy szóköz. Nem kell számolgatnod: a kettőspont utáni **Enter** után a VS Code magától beljebb kezd, a **Tab** négy szóközt ír be, a **Shift+Tab** egy szinttel kijjebb hoz.

> **Háttér: igaz vagy hamis: George Boole**
>
> Az igaz–hamis értékekkel való számolást George Boole angol matematikus írta le, a fő műve 1854-ben jelent meg. Nála az „és”, a „vagy” és a „nem” ugyanolyan művelet, mint a számoknál az összeadás. Az ő nevét őrzi a `bool` típus.
>
> A számítógéppel C. E. Shannon amerikai mérnök kapcsolta össze 1937-ben: megmutatta, hogy a kapcsolókból épített áramkörök éppen Boole szabályai szerint működnek. A mai processzorok is ilyen kapcsolók milliárdjaiból állnak.

**Működés:**

1. Új fájl: `frost.py`.
2. Kérd be a hőmérsékletet valós számként.
3. Ha a hőmérséklet 0-nál kisebb, írd ki a figyelmeztetést.
4. A `Jó utat!` kiírása az elágazás után, a margón álljon, így mindig megjelenik.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `-3.5` | mindkét sor megjelenik |
| `5` | csak a `Jó utat!` jelenik meg |
| `0` | csak a `Jó utat!`: a 0 nem kisebb a 0-nál |
| `-0.1` | mindkét sor megjelenik |
| A `Jó utat!` sorát is beljebb húzod | a jókívánság ezután csak fagyban jelenik meg |
| Kitörlöd a kettőspontot az `if` sorának végéről | `SyntaxError: expected ':'`, a program el sem indul |

**Továbbfejlesztési lehetőségek:**

- 30 fok fölött a program írja ki: `Kánikula van, igyál sok vizet!` Ehhez egy második, az elsőtől független `if` kell.
- Fagyban a figyelmeztetés után írja ki azt is, hány fokkal van hidegebb a fagypontnál.

---

## 3.2 Páros vagy páratlan?

**Cél:** a program bekér egy egész számot, és megmondja, páros-e vagy páratlan.

**Minta kimenet:**

```text
Kérek egy egész számot: «14»
A(z) 14 páros szám.
```

Egy másik futtatás:

```text
Kérek egy egész számot: «7»
A(z) 7 páratlan szám.
```

> **Új elem: `else`**
>
> Az `else` (különben) ága akkor fut le, ha az `if` feltétele hamis. A két ág közül mindig pontosan az egyik hajtódik végre:
>
> ```python
> if number % 2 == 0:
>     print("páros")
> else:
>     print("páratlan")
> ```
>
> Az `else` ugyanolyan mélyen áll, mint az `if`, amelyhez tartozik. Feltétel nem áll utána, csak kettőspont.
>
> A feltétel a 02. fejezet maradékképzését használja: egy szám akkor páros, ha 2-vel osztva 0 a maradéka.

**Működés:**

1. Új fájl: `parity.py`.
2. Kérd be a számot egész számként.
3. Ha a 2-vel vett osztási maradéka 0, írd ki, hogy páros, különben azt, hogy páratlan. A szám is szerepeljen a mondatban.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `14` | `A(z) 14 páros szám.` |
| `7` | `A(z) 7 páratlan szám.` |
| `0` | páros |
| `-3` | páratlan |
| A feltételben `==` helyett `=` jelet írsz | `SyntaxError`, a VS Code is aláhúzza |

**Továbbfejlesztési lehetőségek:**

- Írd át úgy, hogy azt döntse el, osztható-e a szám 5-tel.
- Kérj be egy második számot is, és a program azt mondja meg, osztható-e az első a másodikkal.

---

## 3.3 Hány éves leszel?

**Cél:** az előző fejezet egyik gyakorló feladatának folytatása. A program a születési évből kiszámolja az életkort, de előbb megnézi, hogy a kapott adat egyáltalán lehetséges-e.

**Minta kimenet:**

```text
Születési éved: «1994»
Idén a(z) 32. életévedet töltöd be.
```

Egy másik futtatás:

```text
Születési éved: «2027»
Hibás adat: a születési év csak 2026 előtti lehet.
```

> **Új elem: `bool` típusú változó**
>
> A feltétel eredményét változóban is eltárolhatod. A típusa `bool`:
>
> ```python
> is_valid: bool = birth_year < CURRENT_YEAR
>
> if is_valid:
>     print("Az adat rendben van.")
> ```
>
> A logikai változó neve legyen eldöntendő kérdés: `is_valid` (érvényes?), `is_adult` (nagykorú?), `has_ticket` (van jegye?). Így az `if` sora szinte mondatként olvasható. Azt, hogy `if is_valid == True:`, nem írjuk ki: a változó értéke már maga az igaz vagy a hamis.

> **Új elem: a bemenet ellenőrzése**
>
> A felhasználó bármit begépelhet. A jó program nem számol hibás adattal, hanem előbb megvizsgálja, és ha baj van, érthető üzenetet ad. A szokásos szerkezet: az egyik ágban a számítás, a másikban a hibaüzenet.

**Működés:**

1. Új fájl: `age.py`. Az aktuális év legyen konstans. A minta és az Ellenőrizd táblázat 2026-tal készült: ha ugyanezeket az eredményeket szeretnéd látni, te is ezt írd be.
2. Kérd be a születési évet egész számként.
3. Az `is_valid` változóba tedd el, hogy a születési év korábbi-e az aktuálisnál. Aki idén született, annak még nincs betöltött életéve, ezért az idei évet sem fogadjuk el.
4. Ha az adat érvényes, számold ki és írd ki az életkort. Különben írj ki hibaüzenetet; az évszámot a konstansból vedd.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `1994` | `Idén a(z) 32. életévedet töltöd be.` |
| `2025` | az 1. életév: ez a legkésőbbi érvényes születési év |
| `2026` | hibaüzenet: ez a határeset, az idei év már nem érvényes |
| `2027` | hibaüzenet |
| `2008` | a 18. életév |

**Továbbfejlesztési lehetőségek:**

- A program az 1900 előtti születési évet se fogadja el. Ehhez egyelőre egy második elágazás kell az elsőn belül; a 3.7 feladat után egyetlen feltétellel is meg tudod írni.
- Érvényes adat esetén írja ki azt is, nagykorú-e a felhasználó. Használj `is_adult` nevű változót.

---

## 3.4 Belépőjegy

**Cél:** a múzeum pénztára az életkor alapján négyféle jegyet ad. A program megmondja, melyik jár, és mennyibe kerül.

**Minta kimenet:**

```text
Életkor: «12»
Diákjegy: 1900 Ft
```

A díjszabás: 6 éves kor alatt ingyenes; 6 és 17 év között diákjegy, 1900 Ft; 18 és 64 év között felnőttjegy, 3900 Ft; 65 éves kortól nyugdíjasjegy, 2500 Ft.

> **Új elem: `elif`**
>
> Kettőnél több lehetőség közül az `elif` (az *else if* rövidítése: különben, ha) segít választani:
>
> ```python
> if age < 6:
>     print("Gyerekjegy: ingyenes")
> elif age < 18:
>     print("Diákjegy: 1900 Ft")
> else:
>     print("…")
> ```
>
> A Python felülről lefelé vizsgálja a feltételeket, és **az első igaz ágnál megáll**: azt végrehajtja, a többit meg sem nézi. Ezért a második feltételbe nem kell beleírni, hogy az életkor legalább 6: ha a program odáig eljutott, az első feltétel biztosan hamis volt.
>
> Ebből következik, hogy **a feltételek sorrendje számít**. Ha az `age < 18` állna elöl, a négyéves gyerek is diákjegyet kapna. Az `else` ág a végén minden maradék esetet elkap; el is hagyható, ha nincs rá szükség.

**Működés:**

1. Új fájl: `ticket.py`.
2. Kérd be az életkort egész számként.
3. Írd meg a négy ágat a díjszabás sorrendjében: `if`, két `elif`, a végén `else`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `5`, majd `6` | gyerekjegy, majd diákjegy |
| `17`, majd `18` | diákjegy, majd felnőttjegy |
| `64`, majd `65` | felnőttjegy, majd nyugdíjasjegy |
| Felcseréled az első két ágat (`age < 18` kerül előre) | az 5 éves is diákjegyet kap: a sorrend számít |

Az elágazásokat mindig a határokon próbáld ki: ott derül ki, hogy `<` vagy `<=` kell-e. A legtöbb hiba éppen egy ilyen eggyel elcsúszott határ.

**Továbbfejlesztési lehetőségek:**

- A negatív életkorra a program most gyerekjegyet ad. Kezdd egy új ággal, amely erre hibaüzenetet ír ki.
- A jegyárak legyenek konstansok.
- Kérd be azt is, hány jegyet kér a látogató, és írd ki a végösszeget.

---

## 3.5 Érdemjegy pontszámból

**Cél:** a program egy 100 pontos dolgozat pontszámából megadja az érdemjegyet számmal és szöveggel.

**Minta kimenet:**

```text
Elért pontszám (0-100): «73»
Érdemjegy: 4 (jó)
```

A ponthatárok: 40 pont alatt elégtelen (1), 40-től elégséges (2), 50-től közepes (3), 60-tól jó (4), 80-tól jeles (5).

> **Új elem: értékadás az ágakban, kiírás a végén**
>
> Az előző feladatban minden ágban külön `print()` állt. Ha később változtatnál a kiírás szövegén, négy helyen kellene átírnod. Jobb, ha az ágak csak kiszámolják az eredményt, és a kiírás egyetlen helyen, az elágazás után történik:
>
> ```python
> grade: int = 0
> text: str = ""
>
> if points < 40:
>     grade = 1
>     text = "elégtelen"
> elif points < 50:
>     grade = 2
>     text = "elégséges"
>
> print(f"Érdemjegy: {grade} ({text})")
> ```
>
> A változókat az elágazás előtt hozd létre kezdőértékkel: a type hintet így csak egyszer kell kiírni, és a változó akkor is létezik, ha egyik ág sem adna neki értéket. Az `""` az **üres szöveg**: nulla karakterből áll.
>
> Egy ágban több utasítás is állhat. Mindegyik ugyanolyan mélyen van behúzva.

**Működés:**

1. Új fájl: `grade.py`.
2. Kérd be a pontszámot egész számként.
3. Hozd létre a `grade` és a `text` változót kezdőértékkel.
4. Öt ágban állítsd be a két változót a ponthatárok szerint.
5. Az elágazás után egyetlen `print()` írja ki az eredményt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `73` | `Érdemjegy: 4 (jó)` |
| `39`, majd `40` | elégtelen, majd elégséges |
| `49`, `50`, `59`, `60`, `79`, `80` | a jegy mindig a második számnál vált |
| `0` és `100` | elégtelen és jeles |
| `120` vagy `-5` | jeles, illetve elégtelen: a program még nem veszi észre a lehetetlen pontszámot |

**Továbbfejlesztési lehetőségek:**

- A 100-nál nagyobb és a 0-nál kisebb pontszámra a program hibaüzenetet adjon, érdemjegy nélkül.
- A dolgozat maximális pontszáma legyen konstans (például 60), a határok pedig százalékban értendők. A program előbb számolja ki a százalékot.

---

## 3.6 J vagy LY?

**Cél:** helyesírási kvíz egyetlen kérdéssel. A program akkor is elfogadja a jó választ, ha a felhasználó nagybetűvel írja.

**Minta kimenet:**

```text
J vagy LY hiányzik a „go_ó” szóból? «LY»
Helyes, a szó: golyó.
```

Egy másik futtatás:

```text
J vagy LY hiányzik a „go_ó” szóból? «j»
Nem jó, a helyes válasz: ly (golyó).
```

> **Új elem: szövegek összehasonlítása**
>
> Szövegeket is össze lehet hasonlítani az `==` és a `!=` operátorral. Két szöveg akkor egyenlő, ha karakterre megegyezik. A kis- és a nagybetű különböző karakter, és a szóköz is számít:
>
> ```python
> print("ly" == "ly")     # True
> print("ly" == "LY")     # False
> print("ly" == " ly")    # False
> ```

> **Új elem: `lower()`, az első metódus**
>
> A `lower()` a szöveg csupa kisbetűs változatát adja vissza. Nem a zárójelébe írod a szöveget, mint a `print()` esetén, hanem a szöveg után, ponttal hívod meg:
>
> ```python
> answer: str = input("Válasz: ")
> answer = answer.lower()
> ```
>
> Az ilyen, egy értékhez tartozó függvényt **metódusnak** (method) hívjuk. A `lower()` az eredeti szöveget nem változtatja meg, hanem újat ad vissza, ezért az eredményt vissza kell tenni a változóba. A párja az `upper()`, amely csupa nagybetűssé alakít.
>
> A bekért választ összehasonlítás előtt érdemes mindig egységes alakra hozni, így a felhasználónak nem kell eltalálnia, kis- vagy nagybetűt vársz-e.

**Működés:**

1. Új fájl: `spelling.py`.
2. Kérd be a választ, és alakítsd kisbetűssé.
3. Ha a válasz `ly`, írd ki, hogy helyes, különben a helyes megoldást.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `ly`, `LY`, `Ly` | mindhárom helyes |
| `j` | `Nem jó, a helyes válasz: ly (golyó).` |
| ` ly` (előtte szóközzel) | nem jó: a szóköz is karakter |
| csak Entert nyomsz | nem jó: az üres szöveg sem egyenlő az `ly` szöveggel |

**Továbbfejlesztési lehetőségek:**

- A `strip()` metódus levágja a szöveg elejéről és végéről a szóközöket. Alkalmazd a válaszra a `lower()` előtt vagy után.
- Tegyél fel három kérdést egymás után, számold a jó válaszokat egy változóban, és a végén írd ki az eredményt: `3 kérdésből 2 helyes.`

---

## 3.7 Szökőév

**Cél:** a program egy évszámról megmondja, szökőév-e.

**Minta kimenet:**

```text
Évszám: «2024»
2024 szökőév.
```

A szabály: szökőév az az év, amely osztható 4-gyel, de 100-zal nem; a 400-zal osztható évek mégis szökőévek. Ezért volt szökőév 2000, de nem volt az 1900.

> **Új elem: logikai operátorok**
>
> Több feltételt a **logikai operátorok** kapcsolnak össze:
>
> | Operátor | Jelentés | Mikor igaz? |
> |---|---|---|
> | `and` | és | ha mindkét oldala igaz |
> | `or` | vagy | ha legalább az egyik oldala igaz |
> | `not` | nem | ha az utána álló feltétel hamis |
>
> ```python
> age: int = 30
> print(age >= 18 and age < 65)    # True: mindkettő teljesül
> print(age < 6 or age >= 65)      # False: egyik sem teljesül
> print(not age < 18)              # True
> ```
>
> Mindkét oldalra teljes feltételt kell írni: az `age >= 18 and < 65` hibás. A hétköznapi „vagy” gyakran kizáró (kávé vagy tea); az `or` akkor is igaz, ha mindkét oldala teljesül.
>
> A műveleti sorrend: előbb a `not`, utána az `and`, végül az `or`. Ha `and` és `or` keveredik, tedd ki a zárójelet, akkor is, ha a sorrend miatt nem volna kötelező: így az olvasónak nem kell fejben tartania a szabályt.

> **Háttér: a szökőév és egy híres hiba**
>
> A szabály 1582 óta érvényes, amikor XIII. Gergely pápa bevezette a ma is használt naptárat. A Föld valamivel kevesebb, mint 365 és negyed nap alatt kerüli meg a Napot, ezért marad ki néhány századforduló: 1900 nem volt szökőév, 2000 az volt.
>
> A szabály második felét könnyű elfelejteni. A nyolcvanas évek népszerű táblázatkezelője, a Lotus 1-2-3 az 1900-as évet szökőévnek vette, és az Excel a kompatibilitás miatt átvette ezt. Az Excelben ezért ma is létezik 1900. február 29.

**Működés:**

1. Új fájl: `leap_year.py`.
2. Kérd be az évszámot egész számként.
3. Írd fel a szabályt egyetlen feltételként: (osztható 4-gyel és nem osztható 100-zal) vagy osztható 400-zal.
4. Írd ki az eredményt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `2024` | szökőév |
| `2023` | nem szökőév |
| `1900` | nem szökőév: 100-zal osztható, 400-zal nem |
| `2000` | szökőév: 400-zal osztható |
| `2100` | nem szökőév |

**Továbbfejlesztési lehetőségek:**

- A feltétel eredményét előbb tedd egy `is_leap_year` nevű `bool` változóba, és az `if` már csak ezt vizsgálja.
- Írd ki azt is, hány napos az adott évben a február, és hány napból áll az év.
- Írd át a 3.5 feladat programját: egyetlen feltétel döntse el, hogy a pontszám 0 és 100 közé esik-e.

---

## 3.8 Számológép

**Cél:** a program bekér két számot és egy műveleti jelet, majd elvégzi a műveletet. A nullával osztást és az ismeretlen műveleti jelet hibaüzenettel kezeli.

**Minta kimenet:**

```text
Első szám: «12»
Művelet (+, -, *, /): «/»
Második szám: «5»
12.0 / 5.0 = 2.4
```

Egy másik futtatás:

```text
Első szám: «8»
Művelet (+, -, *, /): «/»
Második szám: «0»
Nullával nem lehet osztani.
```

> **Új elem: egymásba ágyazott elágazás**
>
> Egy ág belsejében újabb elágazás is állhat. A belső elágazás egy szinttel beljebb, nyolc szóközzel kezdődik:
>
> ```python
> if operation == "/":
>     if second == 0:
>         print("Nullával nem lehet osztani.")
>     else:
>         print(first / second)
> else:
>     print("Ez nem osztás.")
> ```
>
> A belső `if` csak akkor kerül sorra, ha a külső feltétel igaz volt. Azt, hogy egy `else` melyik `if`-hez tartozik, a behúzása mutatja meg: mindig ahhoz, amelyikkel egy vonalban áll.
>
> Kettőnél mélyebb egymásba ágyazás már nehezen követhető. Ha idáig jutsz, gondold át, nem lehetne-e `elif` ágakkal vagy `and` operátorral egyszerűbben megírni.

**Működés:**

1. Új fájl: `calculator.py`.
2. Kérd be az első számot valós számként, a műveleti jelet szövegként, majd a második számot.
3. A négy műveletnek legyen egy-egy ága (`if` és három `elif`). Mindegyik a teljes műveletet írja ki az eredménnyel.
4. Az osztás ágán belül vizsgáld meg, nulla-e az osztó.
5. Az `else` ág írja ki, hogy a műveleti jel ismeretlen.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `12`, `/`, `5` | `12.0 / 5.0 = 2.4` |
| `7`, `*`, `6` | `7.0 * 6.0 = 42.0` |
| `8`, `/`, `0` | `Nullával nem lehet osztani.` |
| `2`, `x`, `3` | `Ismeretlen művelet: x` |
| `0.1`, `+`, `0.2` | `0.1 + 0.2 = 0.30000000000000004` (lásd a 2.3 feladat megjegyzését) |
| Ideiglenesen kiveszed a nullaellenőrzést, majd `8`, `/`, `0` | a program `ZeroDivisionError` hibával leáll; állítsd vissza az ellenőrzést |

**Továbbfejlesztési lehetőségek:**

- Az eredményt két tizedesjegyre formázva írd ki.
- Vedd fel a hatványozást (`**`) és a maradékképzést (`%`) is. Melyiknél kell még figyelni a nullára?
- Az ismeretlen műveleti jelet most csak a második szám bekérése után jelzi a program. Rendezd át úgy, hogy rossz jel esetén a második számot már ne kérje be.

---

## 3.9 Milyen háromszög?

**Cél:** a program bekéri egy háromszög három oldalát. Megvizsgálja, létezik-e ilyen háromszög, egyenlő szárú-e, derékszögű-e, végül kiszámolja a kerületét és a területét.

**Minta kimenet:**

```text
a oldal (cm): «3»
b oldal (cm): «4»
c oldal (cm): «5»
A háromszög létezik.
Nem egyenlő szárú.
Derékszögű.
Kerület: 12 cm
Terület: 6.00 cm2
```

Egy másik futtatás:

```text
a oldal (cm): «1»
b oldal (cm): «2»
c oldal (cm): «3»
Ilyen oldalakkal nem létezik háromszög.
```

A szükséges geometria:

- A háromszög akkor létezik, ha bármely két oldalának összege nagyobb a harmadiknál.
- Egyenlő szárú, ha van két egyenlő oldala.
- Derékszögű, ha két oldal négyzetének összege egyenlő a harmadik oldal négyzetével (Pitagorasz-tétel). Előre nem tudhatod, melyik a leghosszabb oldal, ezért mindhárom lehetőséget meg kell nézni.
- A terület Hérón képletével számolható: ha `s` a kerület fele, akkor a terület `s · (s − a) · (s − b) · (s − c)` négyzetgyöke.

> **Új elem: gyökvonás a `math` modulból**
>
> A négyzetgyökvonás nincs az alapból elérhető függvények között. A Pythonnal együtt települő `math` **modulban** (module) található, ahonnan a program elején be kell hozni:
>
> ```python
> from math import sqrt
>
> print(sqrt(16))     # 4.0
> ```
>
> Az `import` sorok mindig a fájl legelején állnak. A `sqrt()` (square root) eredménye mindig valós szám. A modulokról a 07. fejezet szól részletesen; addig elég ez az egy sor.

> **Jó tudni: miért egész számok az oldalak?**
>
> A 2.3 feladatban láttad, hogy a valós számokkal végzett számítás a sokadik tizedesjegyben pontatlan lehet: a `0.1 + 0.2 == 0.3` feltétel hamis. Ezért valós számok egyenlőségét nem szokás vizsgálni, a Pitagorasz-tétel pedig éppen egyenlőséget kérdez. Egész számokkal a számítás pontos.

**Működés:**

1. Új fájl: `triangle.py`. Az első sora az `import`.
2. Kérd be a három oldalt egész számként.
3. A külső elágazás feltétele a létezés: három összehasonlítás `and` operátorral összekapcsolva. Az `else` ága a hibaüzenet.
4. Az igaz ágon belül két, egymástól független belső elágazás következik: az egyik az egyenlő szárúságot, a másik a derékszöget vizsgálja. Mindkettő feltételében három eset áll `or` operátorral.
5. A derékszög vizsgálata előtt tedd el az oldalak négyzetét egy-egy változóba (`a2`, `b2`, `c2`), így a feltétel rövid és olvasható marad.
6. Számold ki és írd ki a kerületet, majd a területet két tizedesjegyre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `3`, `4`, `5` | létezik, nem egyenlő szárú, derékszögű; kerület 12 cm, terület 6.00 cm2 |
| `5`, `4`, `3` | ugyanaz: a derékszög nem függ az oldalak sorrendjétől |
| `5`, `5`, `8` | egyenlő szárú, nem derékszögű; kerület 18 cm, terület 12.00 cm2 |
| `2`, `2`, `2` | egyenlő szárú, nem derékszögű; kerület 6 cm, terület 1.73 cm2 |
| `1`, `2`, `3` | nem létezik: 1 + 2 nem nagyobb 3-nál |
| `6`, `8`, `10` | derékszögű; kerület 24 cm, terület 24.00 cm2 |

**Továbbfejlesztési lehetőségek:**

- Írd ki azt is, ha a háromszög szabályos (mindhárom oldala egyenlő).
- A 0 vagy negatív oldalhosszt a program már a vizsgálatok előtt utasítsa el, külön hibaüzenettel.
- A három vizsgálat eredményét előbb tedd `bool` változókba (`exists`, `is_isosceles`, `is_right`), és az elágazások ezekre hivatkozzanak.

---

## 3.10 Kávéautomata

**Cél:** a fejezet záró feladata. Az automata háromféle kávét árul; az extra cukor felárat, a saját pohár kedvezményt jelent. A program kiszámolja a fizetendő összeget.

**Minta kimenet:**

```text
KÁVÉAUTOMATA
presszó: 380 Ft, hosszú: 420 Ft, cappuccino: 520 Ft
extra cukor: +30 Ft, saját pohár: -50 Ft

Milyen kávét kérsz? «Cappuccino»
Kérsz bele extra cukrot (i/n)? «i»
Van saját poharad (i/n)? «n»
Fizetendő: 550 Ft
```

Ha a kért kávé nincs a kínálatban, a fejléc után csak ennyi történik:

```text
Milyen kávét kérsz? «tea»
Ilyen kávénk nincs.
```

> **Új elem: egymást kizáró és egymástól független feltételek**
>
> Az `if`–`elif` lánc ágai **kizárják egymást**: legfeljebb egy fut le közülük. A kávé fajtája ilyen, hiszen egyszerre csak egyfélét választasz.
>
> A cukor és a saját pohár viszont független egymástól: lehet, hogy mindkettő kell, lehet, hogy egyik sem. Ezekhez két külön `if` tartozik, `elif` nélkül, és mindkettőt megvizsgálja a program:
>
> ```python
> if sugar == "i":
>     price += SUGAR_PRICE
> if own_cup == "i":
>     price -= OWN_CUP_DISCOUNT
> ```
>
> Ha a második `if` helyén `elif` állna, a cukrot kérő vásárló sosem kapná meg a pohárkedvezményt.

**Működés:**

1. Új fájl: `coffee.py`. Az öt ár konstans legyen, és a fejlécet ezek felhasználásával írd ki.
2. Kérd be a kávé nevét, és alakítsd kisbetűssé.
3. Hozz létre egy `price` változót 0 kezdőértékkel. Egy `if`–`elif` lánc állítsa be az árat a kávé neve szerint. `else` ág nem kell: ismeretlen név esetén az ár 0 marad.
4. Ha az ár 0 maradt, írd ki, hogy ilyen kávé nincs. Különben kérdezd meg a cukrot és a saját poharat, módosítsd az árat, és írd ki a fizetendő összeget.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Cappuccino`, `i`, `n` | `Fizetendő: 550 Ft` |
| `presszó`, `n`, `n` | `Fizetendő: 380 Ft` |
| `Hosszú`, `i`, `i` | `Fizetendő: 400 Ft` |
| `presszó`, `n`, `i` | `Fizetendő: 330 Ft` |
| `tea` | `Ilyen kávénk nincs.`, és a program a cukrot már nem kérdezi meg |
| `presszó`, `I`, `N` (nagybetűvel) | `Fizetendő: 410 Ft`: a válaszokat is kisbetűssé kell alakítani |

**Továbbfejlesztési lehetőségek:**

- Az automata kérje be a bedobott összeget. Ha kevés, írja ki, mennyi hiányzik; ha elég, írja ki a visszajárót.
- Vegyél fel egy negyedik italt.
- A cukor kérdésére a program most mindent nemnek vesz, ami nem `i`. Az `i` és az `n` betűn kívül minden másra jelezzen hibát.

---

## Összefoglalás

- A feltétel értéke `True` vagy `False`, a típusa `bool`. Relációs operátorok: `==`, `!=`, `<`, `<=`, `>`, `>=`.
- Az `if` sora kettősponttal végződik, a hozzá tartozó blokk négy szóközzel beljebb áll. A behúzás mutatja meg, mi tartozik az elágazáshoz.
- Az `else` a „különben” ág. Az `elif` további feltételeket ad: felülről lefelé az első igaz ág fut le, a többi kimarad.
- A változó az elágazás előtt kap kezdőértéket, az ágak csak módosítják, a kiírás a végén áll, egyszer.
- A szövegek összehasonlítása betűre pontos; a `lower()` metódussal a kis- és nagybetű különbsége eltüntethető.
- Logikai operátorok: `and` (mindkettő igaz), `or` (legalább az egyik igaz), `not` (tagadás).
- Egymást kizáró esetekre `if`–`elif`–`else` való, egymástól független feltételekre külön `if` utasítások.
- A bemenetet számolás előtt ellenőrizd, és hibás adatra adj érthető üzenetet.

A fejezet mintái egy programban:

```python
ADULT_AGE: int = 18

age: int = int(input("Életkor: "))
has_card: str = input("Van törzskártyád (i/n)? ").lower()
price: int = 0                               # kezdőérték az elágazás előtt

if age < 0 or age > 120:                     # a bemenet ellenőrzése
    print("Hibás életkor.")
else:
    if age < 6:                              # egymást kizáró esetek
        price = 0
    elif age < ADULT_AGE:
        price = 1900
    else:
        price = 3800

    if has_card == "i" and price > 0:        # független feltétel
        price -= 500

    is_free: bool = price == 0               # a feltétel értéke változóban
    if is_free:
        print("A belépés ingyenes.")
    else:
        print(f"A jegy ára: {price} Ft")
```

## Mit ír ki?

Előbb írd le papírra, szerinted mi jelenik meg, utána futtasd le. Ahol tévedtél, keresd meg az okát a fejezetben.

```python
a: int = 7
b: int = 3
print(a > b)
print(a == b)
print(a != b)
print(a % 2 == 0)
print(a > 5 and b > 5)
print(a > 5 or b > 5)
print(not a > 5)
print("alma" == "Alma")
print("Alma".lower() == "alma")

points: int = 55
if points >= 50:
    print("A")
if points >= 55:
    print("B")
if points > 55:
    print("C")

if points >= 40:
    print("megfelelt")
elif points >= 50:
    print("jól megfelelt")
else:
    print("nem felelt meg")

temperature: int = 0
if temperature > 0:
    print("olvad")
    print("plusz")
print("vége")
```

## Kapott program: kiszállítási díj

A [`delivery.py`](data/delivery.py) fájl a jegyzet `data` mappájában van. Másold a `ch03` mappádba, és futtasd le néhányszor, mielőtt bármit átírsz.

```python
# Kapott program a 03. fejezethez: kiszállítási díj.
FREE_LIMIT: int = 15000
NEAR_FEE: int = 990
FAR_FEE: int = 1690

order_value: int = int(input("A rendelés értéke (Ft): "))
distance_km: float = float(input("Távolság (km): "))
fee: int = 0

if order_value >= FREE_LIMIT:
    fee = 0
elif distance_km <= 5:
    fee = NEAR_FEE
else:
    fee = FAR_FEE

if fee == 0:
    print("A kiszállítás ingyenes.")
else:
    print(f"Kiszállítási díj: {fee} Ft")
print(f"Fizetendő: {order_value + fee} Ft")
```

**Előbb értsd meg:**

1. Mennyi a díj egy 9000 Ft-os rendelésre 3, 5 és 5.1 kilométer távolságra? Tippelj, utána próbáld ki.
2. Egy 20 000 Ft-os rendelés 3 kilométerre megy. Melyik ág fut le? Mi lenne az eredmény, ha az első két feltétel sorrendjét felcserélnéd?
3. Miért kap a `fee` változó értéket már az elágazás előtt?

**Módosítsd:**

1. Az 5 kilométeres határ legyen konstans.
2. A bolt 20 kilométernél messzebbre nem szállít. Ilyenkor a program csak ennyit írjon ki: `Ilyen messzire nem szállítunk.`
3. Ha a rendelés értéke nem pozitív, vagy a távolság negatív, a program `Hibás adat.` üzenetet adjon, és ne számoljon.
4. Az expressz kiszállítás 500 Ft felárral jár, akkor is, ha a kiszállítás egyébként ingyenes volna. A program kérdezze meg, kérik-e (`i` vagy `n`), de csak akkor, ha egyáltalán szállít.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `9000`, `3`, `n` | díj 990 Ft, fizetendő 9990 Ft |
| `9000`, `3`, `i` | díj 1490 Ft, fizetendő 10490 Ft |
| `20000`, `12`, `n` | a kiszállítás ingyenes, fizetendő 20000 Ft |
| `20000`, `3`, `i` | díj 500 Ft, fizetendő 20500 Ft: az expressz felár az ingyenes kiszállításra is rákerül |
| `9000`, `25` | `Ilyen messzire nem szállítunk.`; az expresszre nem kérdez rá |
| `-5`, `3` | `Hibás adat.` |
| `9000`, `20`, `n` | még szállít, a díj 1690 Ft: a 20 kilométer a határ, és az még belefér |


## Gyakorló feladatok

1. **Előjel.** Kérj be egy valós számot, és írd ki, hogy pozitív, negatív vagy nulla.
2. **Melyik a nagyobb?** Kérj be két egész számot, és írd ki a nagyobbat. Ha egyenlők, azt írd ki, hogy egyenlők.
3. **Hőmérő.** Egy kültéri hőmérő mérése akkor hihető, ha −30 és 40 °C közé esik (a határokat is beleértve). Kérd be a mért értéket, és írd ki, hihető-e.
4. **Osztható-e?** Kérj be két egész számot, és írd ki, osztható-e az első a másodikkal. Ha a második szám 0, a program hibaüzenetet adjon.
5. **Webáruház.** Kérd be egy termék egységárát és a rendelt darabszámot. Tíz darabtól 10% kedvezmény jár. A szállítás 1490 Ft, de 20 000 Ft-os (kedvezménnyel csökkentett) rendelési értéktől ingyenes. Írd ki a rendelés értékét, a szállítási díjat és a végösszeget.
6. **Település.** Kérd be egy település lakosainak számát, és sorold be: 5000 fő alatt falu, 100 000 fő alatt város, 100 000 főtől nagyváros. (A határok a feladat kedvéért kitaláltak.)
7. **Osztályzat szövegesen.** Kérj be egy osztályzatot (1–5), és írd ki szöveggel: elégtelen, elégséges, közepes, jó, jeles. Más számra a válasz: `Nincs ilyen osztályzat.`
8. **A legnagyobb.** Kérj be három egész számot, és írd ki közülük a legnagyobbat. Próbáld ki úgy is, hogy két vagy három szám egyenlő.
9. **Tört.** Kérj be két valós számot (`a` és `b`), és számold ki az `(a + b) / (a * b)` kifejezés értékét. Ha a nevező 0 volna, a program számolás helyett hibaüzenetet írjon ki.
10. **Hány napos a hónap?** Kérd be egy hónap sorszámát (1–12) és az évszámot, és írd ki, hány napos az a hónap. A februárhoz használd fel a szökőév szabályát.
11. **Kő, papír, olló.** Két játékos egymás után begépeli a választását (`kő`, `papír` vagy `olló`). A program írja ki, ki nyert, vagy azt, hogy döntetlen. Az érvénytelen választást jelezze.

> **Vizsgaszemmel.** Az alapvizsga második részfeladatában (14 pont) jellemzően elágazás is van: a program besorol, ellenőriz vagy kiértékel egy választ.
>
> - Javításkor az számít, hogy **minden ág** jól működik-e.
> - A kész programot a határokon és a hibás adatokkal is próbáld ki, ahogy az „Ellenőrizd” táblázatokban láttad.
> - Ami még hiányzik a teljes feladatokhoz: az ismétlés és a véletlen. A következő fejezet erről szól.

---

# 04 – Ismétlés feltétellel: `while` és a véletlen

| | |
|---|---|
| **Témakör** | ismétlés feltétellel (`while`); ciklusváltozó és számláló; végtelen ciklus; a hibás bemenet újrakérése; összetett ciklusfeltétel; véletlenszám (`random`, `randint()`); összegzés végjelig; `while True` és `break` |
| **Előfeltétel** | 03. fejezet: feltétel, `if`, `elif`, `else`, logikai operátorok (`and`, `or`); 02. fejezet: összevont értékadás (`+=`, `-=`) |
| **Törzsfeladatok** | 4.1, 4.2, 4.4, 4.5, 4.6, 4.8 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |
| **Forrás** | a 4.1–4.3, 4.6 és 4.9 feladat, valamint a 3. és a 7. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

A számítógép abban a legjobb, amit az ember a leghamarabb megun: ugyanazt a lépést akárhányszor megismétli, hiba nélkül. Az ismétlést **ciklusnak** (loop) hívjuk. Ebben a fejezetben a ciklus addig fut, amíg egy feltétel igaz. A fejezet második felében a programjaid véletlen számokat is használnak, ettől lesznek belőlük játékok.

**Olvasnivaló a fejezethez:** [First Steps Towards Programming](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming) (a hivatalos Python-oktatóanyagból, angolul).

---

## 4.1 Visszaszámlálás

**Cél:** a program a megadott számtól visszaszámol 1-ig, majd elindítja a rakétát.

**Minta kimenet:**

```text
Honnan számoljak vissza? «5»
5
4
3
2
1
Kilövés!
```

> **Új elem: `while`**
>
> A `while` (amíg) úgy néz ki, mint az `if`, de a blokkját nem egyszer hajtja végre, hanem **újra és újra, amíg a feltétel igaz**:
>
> ```python
> while counter > 0:
>     print(counter)
>     counter -= 1
>
> print("Kilövés!")
> ```
>
> A program megvizsgálja a feltételt. Ha igaz, végrehajtja a behúzott sorokat (ez a **ciklusmag**), majd **visszaugrik** a `while` sorára, és újra megvizsgálja a feltételt. Ha a feltétel hamis, a ciklus utáni első sorral folytatja.
>
> A feltételben szereplő változó a **ciklusváltozó**. Három dolog kell hozzá, mindig ugyanabban a sorrendben:
>
> 1. **kezdőérték** a ciklus előtt;
> 2. **feltétel** a `while` sorában;
> 3. **léptetés** a ciklusmagban, hogy a feltétel egyszer hamissá váljon.

<p class="figure diagram"><img src="img/figures/while_loop.svg" alt="A while ciklus folyamatábrája: kezdőérték, feltétel, igaz ágon a ciklusmag és visszaugrás, hamis ágon a ciklus utáni sor" width="470"></p>

> **Új elem: végtelen ciklus**
>
> Ha a léptetés kimarad, a feltétel örökre igaz marad, és a program soha nem áll le. Ez a **végtelen ciklus** (infinite loop). A futó programot a terminálban a **Ctrl+C** billentyűkombinációval állíthatod le: előbb kattints a terminálba, utána nyomd meg. A terminálban ilyenkor `KeyboardInterrupt` üzenet jelenik meg, ez nem hiba, csak a megszakítás jele.

> **Háttér: meg lehet mondani előre, hogy egy program leáll-e?**
>
> Hasznos volna egy eszköz, amely minden programról megmondja, végtelen ciklusba kerül-e. Ilyen nem létezik, és nem azért, mert még senki nem írta meg: bizonyítható, hogy **nem is lehet** megírni. Az alapgondolat Alan Turing angol matematikusé, aki 1936-ban, az első számítógépek előtt, egy képzeletbeli gépen vizsgálta, mit lehet egyáltalán kiszámolni. A kérdést később *halting problem* (megállási probléma) néven ismerték meg.
>
> Egy-egy konkrét ciklusról persze te el tudod dönteni: nézd meg, változik-e valami a ciklusmagban, ami a feltételt hamissá teheti.

**Működés:**

1. Új fájl: `countdown.py`.
2. Kérd be a kezdőértéket egész számként a `counter` változóba.
3. Amíg a `counter` nagyobb 0-nál: írd ki az értékét, majd csökkentsd eggyel.
4. A ciklus után írd ki: `Kilövés!`

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `5` | öt sor 5-től 1-ig, majd `Kilövés!` |
| `1` | egyetlen `1`, majd `Kilövés!` |
| `0` | csak a `Kilövés!`: a ciklusmag egyszer sem fut le, mert a feltétel már elsőre hamis |
| Kitörlöd a `counter -= 1` sort, majd `5` | végtelen sok 5-ös; állítsd le a Ctrl+C-vel, és írd vissza a sort |
| A `Kilövés!` sorát beljebb húzod | a felirat minden szám után megjelenik |

**Továbbfejlesztési lehetőségek:**

- A program fölfelé számoljon 1-től a megadott számig.
- Kettesével számoljon vissza. Mi történik páratlan kezdőértéknél?
- Valódi visszaszámlálás: a fájl elejére írd be: `from time import sleep`, a ciklusmagba pedig: `sleep(1)`. Ez a sor egy másodpercig várakoztatja a programot.

---

## 4.2 Csak pozitív számot!

**Cél:** a program bekéri egy négyzet oldalát, és kiszámolja a kerületét és a területét. Ha a kapott adat nem pozitív, nem áll le hibaüzenettel, hanem addig kéri újra, amíg jót nem kap.

**Minta kimenet:**

```text
A négyzet oldala (cm): «-2»
Az oldal hossza csak pozitív szám lehet.
A négyzet oldala (cm): «0»
Az oldal hossza csak pozitív szám lehet.
A négyzet oldala (cm): «4.5»
Kerület: 18.00 cm
Terület: 20.25 cm2
```

*Emlékeztető: itt háromszor válaszolsz egymás után, mindig a terminálba. A kódban egyik szám sem szerepel (2.1 feladat).*

> **Új elem: a hibás bemenet újrakérése**
>
> A 03. fejezetben a hibás adatra a program üzenetet írt ki, és véget ért. Ciklussal ennél többet tehet: újra megkérdezi. A szerkezet mindig ugyanaz:
>
> ```python
> side: float = float(input("A négyzet oldala (cm): "))
>
> while side <= 0:
>     print("Az oldal hossza csak pozitív szám lehet.")
>     side = float(input("A négyzet oldala (cm): "))
> ```
>
> - Az első bekérés a ciklus **előtt** áll.
> - A ciklusfeltétel a **hibát** írja le: „amíg az adat rossz”.
> - A ciklusmag szól a hibáról, és **újra bekéri** az adatot. Ez a bekérés a léptetés: enélkül a ciklus végtelen lenne.
>
> Ha az első adat jó, a ciklusmag egyszer sem fut le. A ciklus után biztos lehetsz benne, hogy a változóban érvényes adat van.

**Működés:**

1. Új fájl: `square.py`.
2. Kérd be az oldal hosszát valós számként.
3. Amíg az érték nem pozitív, írj ki hibaüzenetet, és kérd be újra.
4. A ciklus után számold ki és írd ki a kerületet és a területet két tizedesjegyre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `3` | nincs hibaüzenet; kerület 12.00 cm, terület 9.00 cm2 |
| `-2`, `0`, `4.5` | két hibaüzenet, majd kerület 18.00 cm, terület 20.25 cm2 |
| Ötször egymás után `0` | öt hibaüzenet, a program türelmesen kér tovább |
| `négy` | a program még mindig leáll `ValueError` hibával: a ciklus csak a rossz számot szűri ki, a nem számot nem |

**Továbbfejlesztési lehetőségek:**

- Kérj be egy téglalapot: mindkét oldalára külön ciklus vigyázzon.
- Írd át a 3.5 feladatot (érdemjegy pontszámból) úgy, hogy a pontszámot addig kérje, amíg az 0 és 100 közé nem esik.

*Folytatása: 14.2 (bekérés kivételkezeléssel).*

---

## 4.3 PIN-kód

**Cél:** a bankautomata legfeljebb háromszor kéri a PIN-kódot. Jó kód esetén beenged, a harmadik hibás kód után letiltja a kártyát.

**Minta kimenet:**

```text
PIN-kód: «1111»
Hibás PIN-kód. Még 2 próbálkozásod van.
PIN-kód: «0428»
Sikeres belépés.
```

Egy másik futtatás:

```text
PIN-kód: «1»
Hibás PIN-kód. Még 2 próbálkozásod van.
PIN-kód: «2»
Hibás PIN-kód. Még 1 próbálkozásod van.
PIN-kód: «3»
Hibás PIN-kód. A kártyát letiltottuk.
```

> **Új elem: számláló és összetett ciklusfeltétel**
>
> Az előző feladat ciklusa akármeddig kérdezett. Ha a próbálkozások számát korlátozni akarod, számolnod kell őket egy **számláló** (counter) változóban, és a ciklusnak két okból is véget kell érnie:
>
> ```python
> guess: str = input("PIN-kód: ")
> attempts: int = 1
>
> while guess != PIN and attempts < MAX_ATTEMPTS:
>     guess = input("PIN-kód: ")
>     attempts += 1
> ```
>
> A ciklus addig fut, amíg a kód rossz **és** maradt még próbálkozás. Amint az egyik feltétel hamissá válik, kilép.
>
> A ciklus után **nem tudhatod, melyik ok miatt** ért véget, ezért ezt egy elágazással újra meg kell vizsgálni: ha a kód jó, belépés, különben letiltás.

> **Jó tudni: miért szöveg a PIN-kód?**
>
> A PIN-kód számjegyekből áll, mégsem szám: nem számolunk vele, és kezdődhet nullával. Egész számként a `0428` kódból 428 lenne. Amivel nem számolsz (telefonszám, irányítószám, bankkártyaszám), azt szövegként tárold.

**Működés:**

1. Új fájl: `pin.py`. A helyes kód (`"0428"`) és a próbálkozások legnagyobb száma (3) legyen konstans.
2. Kérd be az első kódot, és a számláló induljon 1-ről.
3. Amíg a kód hibás és a számláló kisebb a megengedettnél: írd ki, hány próbálkozás maradt, kérd be újra a kódot, és növeld a számlálót.
4. A ciklus után döntsd el elágazással, hogy belépés vagy letiltás következik.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `0428` | azonnal `Sikeres belépés.` |
| `1111`, `0428` | egy hibaüzenet, utána belépés |
| `1`, `2`, `0428` | két hibaüzenet, a harmadik próbálkozás még sikeres |
| `1`, `2`, `3` | a harmadik hiba után letiltás, negyedik kérdés nincs |
| `428` | hibás: a kezdő nulla is a kód része |
| A `MAX_ATTEMPTS` értékét 5-re írod | öt próbálkozás van, és a hibaüzenet is ehhez igazodik |

**Továbbfejlesztési lehetőségek:**

- Sikeres belépés után a program írja ki, hányadik próbálkozásra sikerült.
- A program a belépés előtt kérje be az új PIN-kódot kétszer, és csak akkor fogadja el, ha a két bekérés megegyezik.

---

## 4.4 Kockadobás hatosig

**Cél:** a program addig dob egy dobókockával, amíg hatost nem dob, és megszámolja, hány dobás kellett hozzá.

**Minta kimenet:**

```text
1. dobás: 2
2. dobás: 3
3. dobás: 1
4. dobás: 6
4 dobás kellett a hatoshoz.
```

A te kimeneted más lesz, és minden futtatáskor változik: éppen ez a lényeg.

> **Új elem: véletlenszám**
>
> A véletlen számokat a `random` modul állítja elő. A `randint()` függvényét a 3.9 feladatban megismert módon kell behozni:
>
> ```python
> from random import randint
>
> dice: int = randint(1, 6)
> ```
>
> A `randint(1, 6)` egy véletlen **egész** számot ad vissza 1 és 6 között. **Mindkét határ beletartozik**, és minden érték ugyanakkora eséllyel jön ki. Minden híváskor új számot kapsz.
>
> A saját fájlodat soha ne nevezd el `random.py`-nak. A Python ilyenkor a te fájlodat tölti be a modul helyett, és a program hibaüzenettel leáll. Ugyanez igaz a többi modul nevére is (`math.py`, `time.py`).

> **Háttér: mennyire véletlen a véletlen?**
>
> A számítógép szabályokat követ, magától nem tud véletlent kitalálni. A `random` modul egy kezdőszámból (seed, vagyis mag) bonyolult számolással állítja elő a következő számot, abból a következőt. Az eredmény véletlennek **látszik**, ezért a neve álvéletlen (pseudorandom).
>
> Ha a `seed` függvényt is behozod (`from random import randint, seed`), és a programod elején meghívod, hogy `seed(1)`, minden futásnál ugyanazokat a számokat kapod. Hibakereséskor ez hasznos, jelszóhoz viszont a `random` nem való: arra a Pythonban a `secrets` modul készült.

**Működés:**

1. Új fájl: `dice.py`. Az első sora az `import`.
2. Hozz létre egy számlálót 0 kezdőértékkel, és egy `dice` változót is 0-val. A 0 olyan érték, amelyet a kocka nem dobhat, így a ciklus biztosan elindul.
3. Amíg a dobás nem 6: dobj újat, növeld a számlálót, és írd ki, hányadik dobás mit hozott.
4. A ciklus után írd ki a dobások számát.

**Ellenőrizd:**

A véletlent használó programnál nem tudhatod előre, mi lesz a kimenet. Azt viszont igen, hogy minek kell **mindig** teljesülnie:

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod ötször egymás után | a dobássorozatok különböznek, hol rövidebbek, hol hosszabbak |
| Megnézed a dobott értékeket | mindegyik 1 és 6 közé esik |
| Megnézed az utolsó sort a végeredmény előtt | mindig 6, és előtte sehol nincs hatos |
| Összeveted a sorok számát a végeredménnyel | megegyeznek |
| A hívást `randint(1, 5)`-re írod át | hatos sosem jön ki: végtelen ciklus; állítsd le, és írd vissza |

**Továbbfejlesztési lehetőségek:**

- Dobj két kockával, amíg a két érték meg nem egyezik (dupla).
- Számold meg azt is, hány egyest dobott közben a program.
- Hibakereséshez hasznos, ha a „véletlen” mindig ugyanaz. Hozd be a `seed` függvényt is (`from random import randint, seed`), és a dobások előtt hívd meg: `seed(1)`. Mit tapasztalsz több futtatás után? A kész programból ezt a sort vedd ki.

---

## 4.5 Persely

**Cél:** a program egymás után kéri a perselybe dobott összegeket. A bevitel a 0 beírásával ér véget; ekkor kiírja, hányszor dobtál be pénzt, és mennyi gyűlt össze.

**Minta kimenet:**

```text
Bedobott összeg (0 = vége): «200»
Bedobott összeg (0 = vége): «500»
Bedobott összeg (0 = vége): «50»
Bedobott összeg (0 = vége): «0»
3 alkalommal dobtál be pénzt, összesen 750 Ft-ot.
```

> **Új elem: végjel**
>
> Ha előre nem tudni, hány adat érkezik, megegyezhetsz egy különleges értékben, amely a bevitel végét jelzi. Ez a **végjel**. Olyan értéket válassz, amely valódi adatként nem fordulhat elő: a perselybe senki nem dob be 0 forintot.
>
> A szerkezet ugyanaz, mint a 4.2 feladatban: az első bekérés a ciklus előtt áll, a következő a ciklusmag **végén**. A végjelet így a program már nem dolgozza fel.

> **Új elem: gyűjtőváltozó**
>
> Az összeget egy változóban gyűjtöd, amely a ciklus előtt **0-ról indul**, és a ciklusmagban mindig hozzáadod az új adatot:
>
> ```python
> total: int = 0
>
> while amount != 0:
>     total += amount
>     amount = int(input("Bedobott összeg (0 = vége): "))
> ```
>
> Ezt a mintát **összegzésnek** hívjuk. A 08. fejezetben, a nevezetes algoritmusok között újra találkozol vele.

> **Jó tudni: a hibakereső (debugger)**
>
> Ha a program lefut, de rossz eredményt ad, hibaüzenet nem segít: a hibát neked kell megkeresned. Erre való a **hibakereső** (debugger): megállítja a programot az általad kijelölt sornál, onnan soronként léptetheted, és közben látod a változók értékét. Próbáld ki a kész `piggy_bank.py` programon:
>
> 1. Kattints a `total += amount` sor sorszámától balra: piros pötty jelenik meg. Ez a **töréspont** (breakpoint). Az **F9** is ki- és bekapcsolja abban a sorban, ahol a kurzor áll.
> 2. A ▷ gomb melletti kis nyílra kattintva válaszd a *Python Debugger: Debug Python File* parancsot.
> 3. Írd be a terminálba az első összeget. A program a töréspontnál megáll: a sor kiemelést kap, és **még nem hajtódott végre**.
> 4. Bal oldalon, a *Run and Debug* panel *Variables* részében nyisd ki a *Locals* sort: ott látod a változók pillanatnyi értékét. A szerkesztő a sorok végén, halványan is kiírja őket.
> 5. Az **F10** (*Step Over*) végrehajtja a kiemelt sort, és a következőn áll meg. Lépkedj, és figyeld, hogyan változik a `total` és a `count`. Amikor a program bekérésnél vár, a terminálba kell gépelned.
> 6. Az **F5** (*Continue*) a következő töréspontig futtatja a programot, a **Shift+F5** (*Stop*) leállítja.
>
> A képen a 200 beírása és egy **F10** utáni állapot látszik: a töréspont sora (1) már lefutott, a kiemelt sor (2) következik. A `total` értéke (3) ezért már 200, a `count` még 0. Az **F10** gombja a felső sávban is megvan (4).
>
> <p class="figure screenshot"><img src="img/screens/vscode_debugger.png" alt="A hibakereső egy lépés után: balra a változók, jobbra a kód a töréspont piros pöttyével és a kiemelt következő sorral" width="560"></p>
>
> A végén kapcsold ki a töréspontot: kattints újra a piros pöttyre. A futtatás gombja megjegyzi az utolsó választást: ha hibakereső nélkül futtatnál, a kis nyílnál válaszd újra a *Run Python File* parancsot. A hibakereső nem csak hibás programhoz jó: ha egy ciklus működését nem érted, léptesd végig vele.

**Működés:**

1. Új fájl: `piggy_bank.py`.
2. Hozd létre a `total` (összeg) és a `count` (darabszám) változót 0 kezdőértékkel.
3. Kérd be az első összeget.
4. Amíg az összeg nem 0: add hozzá a `total` változóhoz, növeld a `count` értékét, és kérd be a következőt.
5. A ciklus után írd ki a darabszámot és az összeget.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `200`, `500`, `50`, `0` | 3 alkalom, összesen 750 Ft |
| `0` | 0 alkalom, összesen 0 Ft |
| `1000`, `0` | 1 alkalom, összesen 1000 Ft |
| `100`, `-30`, `0` | 2 alkalom, 70 Ft: a program a negatív összeget is elfogadja |
| A `total: int = 0` sort a ciklusmag elejére teszed át | az összeg minden körben lenullázódik, a végén csak az utolsó adat marad |

**Továbbfejlesztési lehetőségek:**

- Írd ki az átlagosan bedobott összeget is egy tizedesjegyre. Mi történik, ha rögtön 0-t írsz be? Kezeld ezt az esetet.
- A negatív összeget a program utasítsa el: ne adja hozzá, ne számolja, hanem figyelmeztessen.
- Gyűjtés célra: a program az elején kérdezze meg, mennyi a cél, és addig kérje az összegeket, amíg össze nem gyűlt. Itt nincs szükség végjelre.

---

## 4.6 Szorzótábla-kikérdező

**Cél:** a program öt véletlen szorzást kérdez, mindegyik válaszról megmondja, jó-e, és a végén kiírja az eredményt.

**Minta kimenet:**

```text
1. kérdés: 7 * 4 = «28»
Helyes!
2. kérdés: 8 * 2 = «16»
Helyes!
3. kérdés: 3 * 3 = «9»
Helyes!
4. kérdés: 7 * 2 = «12»
Nem jó, a helyes válasz: 14.
5. kérdés: 5 * 2 = «10»
Helyes!
Eredmény: 4 / 5
```

> **Új elem: adott számú ismétlés**
>
> Ha pontosan tudod, hányszor kell ismételni, a ciklusváltozó maga a sorszám: 1-ről indul, minden kör végén eggyel nő, és a ciklus addig fut, amíg el nem hagyja a kívánt darabszámot.
>
> ```python
> round_number: int = 1
>
> while round_number <= ROUNDS:
>     print(f"{round_number}. kérdés")
>     round_number += 1
> ```
>
> Figyelj a feltételre: `<=` kell, mert az utolsó körnek is le kell futnia. A léptetés a ciklusmag **utolsó** sora legyen, így a ciklusmagban végig az aktuális kör sorszámát látod.
>
> Az ilyen, előre ismert számú ismétlésre a következő fejezetben rövidebb írásmódot tanulsz (`for`).

**Működés:**

1. Új fájl: `times_table.py`. A körök száma legyen konstans.
2. Hozd létre a pontszámot 0, a kör sorszámát 1 kezdőértékkel.
3. Minden körben sorsolj két szorzótényezőt 2 és 9 között, és kérdezd meg a szorzatukat. A kérdés szövegét f-stringgel állítsd össze: az `input()` zárójelébe f-string is írható.
4. Ha a válasz helyes, jár egy pont, különben írd ki a helyes eredményt.
5. A ciklus után írd ki a pontszámot és a körök számát.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Minden kérdésre jól válaszolsz | öt `Helyes!`, a végén `Eredmény: 5 / 5` |
| Minden kérdésre `0` a válaszod | öt javítás a helyes szorzattal, a végén `Eredmény: 0 / 5` |
| Megnézed a tényezőket több futtatásban | mindegyik 2 és 9 közé esik |
| A `ROUNDS` értékét 3-ra írod | három kérdés jön, és az eredmény is `/ 3` alakú |
| A feltételben `<=` helyett `<` áll | csak négy kérdés jön: tipikus, eggyel elcsúszott határ |

**Továbbfejlesztési lehetőségek:**

- A végén szöveges értékelés is legyen: hibátlan, szép munka, gyakorolj még.
- A program az elején kérdezze meg, melyik szorzótáblát gyakorolnád: az egyik tényező ekkor rögzített.
- Hibás válasz esetén ugyanazt a kérdést tegye fel újra, amíg jó választ nem kap. Ehhez a ciklusmagba egy belső ciklus kell.

---

## 4.7 Számkitaláló

**Cél:** a gép gondol egy számra 1 és 100 között, neked hét tippből kell kitalálnod. Minden tipp után megmondja, kisebbre vagy nagyobbra gondolt.

**Minta kimenet:**

```text
Gondoltam egy számra 1 és 100 között. 7 tipped van.
1. tipp: «50»
Nagyobbra gondoltam.
2. tipp: «75»
Kisebbre gondoltam.
3. tipp: «62»
Nagyobbra gondoltam.
4. tipp: «68»
Nagyobbra gondoltam.
5. tipp: «72»
Nagyobbra gondoltam.
6. tipp: «74»
NYERTÉL! 6 tippből kitaláltad.
```

> **Új elem: a véletlent használó program kipróbálása**
>
> Ezt a programot nehéz ellenőrizni, ha te sem tudod, mire gondolt a gép. Fejlesztés közben ezért **írasd ki a titkos számot**:
>
> ```python
> secret: int = randint(1, 100)
> print(f"(teszt) a titkos szám: {secret}")
> ```
>
> Így szándékosan elő tudod idézni az összes esetet: találat elsőre, találat az utolsó tippre, vereség. Ha minden működik, a tesztsort töröld ki, vagy tegyél elé `#` jelet.

**Működés:**

1. Új fájl: `guessing.py`. A tippek legnagyobb száma konstans.
2. Sorsold ki a titkos számot. A tippek számlálója és a tipp is 0-ról indul: a 0 nem lehet a titkos szám, így a ciklus biztosan elindul.
3. A ciklus addig fut, amíg a tipp nem egyezik a titkos számmal **és** maradt még tipp. Ez a 4.3 feladat szerkezete.
4. A ciklusmagban növeld a számlálót, kérd be a tippet a sorszámával együtt, és ha nem talált, írd ki, merre van a titkos szám.
5. A ciklus után döntsd el elágazással, hogy a játékos nyert-e, és írd ki az eredményt. Vereség esetén áruld el a számot.

**Ellenőrizd:**

A tesztsor bekapcsolásával próbáld ki:

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Elsőre a titkos számot írod be | `NYERTÉL! 1 tippből kitaláltad.` |
| Kisebbet tippelsz, mint a titkos szám | `Nagyobbra gondoltam.` |
| Nagyobbat tippelsz | `Kisebbre gondoltam.` |
| Hatszor tévedsz, hetedikre találsz | nyertél: az utolsó tipp is érvényes |
| Hétszer tévedsz | `VESZTETTÉL!` és a titkos szám; nyolcadik kérdés nincs |

**Továbbfejlesztési lehetőségek:**

- Az 1-nél kisebb és a 100-nál nagyobb tippre a program figyelmeztessen, és ezt a tippet ne számolja bele a hétbe.
- A játék végén kérdezze meg, kérsz-e új játékot. Ehhez az egész játék egy külső ciklus magjába kerül.
- Nehézségi szint: a játékos az elején választ, és ettől függ a számok felső határa és a tippek száma.
- Gondold végig: ha mindig a még lehetséges számok közepére tippelsz, hét tipp mindig elég. Miért?

---

## 4.8 Piaci vásárlás

**Cél:** a program a piacon egyesével kérdezi, mit veszel és mennyiért. Minden tétel után megkérdezi, veszel-e még valamit; ha nem, kiírja a tételek számát és a végösszeget.

**Minta kimenet:**

```text
Mit veszel? «alma»
Mennyibe kerül a(z) alma (Ft)? «450»
Veszel még valamit (i/n)? «i»
Mit veszel? «tej»
Mennyibe kerül a(z) tej (Ft)? «399»
Veszel még valamit (i/n)? «I»
Mit veszel? «sajt»
Mennyibe kerül a(z) sajt (Ft)? «1290»
Veszel még valamit (i/n)? «N»
3 tételt vettél, összesen 2139 Ft értékben.
```

> **Új elem: `while True` és `break`**
>
> Itt a ciklusmagnak **legalább egyszer** le kell futnia, és csak a **végén** derül ki, kell-e folytatni. A Pythonban erre az a szokásos megoldás, hogy a ciklus feltétele egyszerűen `True`, a kilépésről pedig a ciklusmagban egy `if` dönt:
>
> ```python
> while True:
>     name: str = input("Mit veszel? ")
>
>     answer: str = input("Veszel még valamit (i/n)? ").lower()
>     if answer == "n":
>         break
>
> print("Vége a vásárlásnak.")
> ```
>
> A `break` (megszakítás) azonnal **kilép a ciklusból**, és a program a ciklus utáni első sorral folytatódik. A `while True` enélkül végtelen ciklus lenne.
>
> Mikor melyiket használd? Ha a kilépés feltétele már a ciklus elején vizsgálható, írd a `while` sorába, ahogy eddig: aki a kódot olvassa, rögtön látja, meddig tart az ismétlés. A `while True` és a `break` párosa arra való, amikor a döntés a ciklusmag közepén vagy végén születik meg. Egy ciklusban lehetőleg egyetlen `break` legyen.

**Működés:**

1. Új fájl: `market.py`.
2. A végösszeg és a tételek száma 0-ról indul.
3. A `while True` ciklus magjában kérd be a tétel nevét és árát, add hozzá az árat a végösszeghez, és növeld a tételek számát.
4. Kérdezd meg, folytatódik-e a vásárlás. A választ alakítsd kisbetűssé; ha `n`, lépj ki a ciklusból.
5. A ciklus után írd ki a tételek számát és a végösszeget.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `kenyér`, `890`, `n` | `1 tételt vettél, összesen 890 Ft értékben.` |
| A minta kimenet három tétele | 3 tétel, 2139 Ft; a nagybetűs `I` és `N` is működik |
| `kenyér`, `890`, `x`, `tej`, `400`, `n` | 2 tétel, 1290 Ft: a program mindent igennek vesz, ami nem `n` |
| A `break` sorát kitörlöd | a vásárlás soha nem ér véget; állítsd le a Ctrl+C-vel |

**Továbbfejlesztési lehetőségek:**

- A „Veszel még valamit” kérdésre csak `i` vagy `n` legyen elfogadható: a 4.2 feladat mintájára kérdezz újra, amíg más válasz érkezik.
- A program az elején kérdezze meg, mennyi pénz van nálad. Ha egy tétel árát már nem tudnád kifizetni, ne adja hozzá, hanem figyelmeztessen. A végén írja ki a megmaradt összeget.
- Írd át a 4.5 feladatot (persely) `while True` és `break` használatával. Melyik változatot találod olvashatóbbnak?

---

## 4.9 Csigaverseny

**Cél:** a fejezet záró feladata. Két csiga versenyez egy 20 centiméteres pályán. A verseny előtt fogadhatsz az egyikre; a program körönként kirajzolja az állást, a végén kihirdeti a győztest, és megmondja, nyertél-e.

**Minta kimenet:**

```text
CSIGAVERSENY
Melyik csigára fogadsz (1 = Turbó, 2 = Villám)? «3»
Csak 1 vagy 2 lehet a válasz.
Melyik csigára fogadsz (1 = Turbó, 2 = Villám)? «1»

1. kör
.....@ Turbó
...@ Villám

2. kör
...........@ Turbó
......@ Villám

3. kör
.................@ Turbó
............@ Villám

4. kör
.......................@ Turbó
.................@ Villám

Turbó nyert a(z) 4. körben!
Gratulálok, megnyerted a fogadást!
```

A szabályok: mindkét csiga minden körben 1 és 6 centiméter közötti véletlen távot tesz meg. A verseny abban a körben ér véget, amelyikben legalább az egyik eléri a célt. Az nyer, aki messzebbre jutott; ha pontosan egyforma messze vannak, döntetlen, és a tét visszajár.

> **Új elem: rajzolás szövegismétléssel**
>
> A 2.9 feladatban a `"-" * 29` kifejezés vonalat rajzolt. A szorzó változó is lehet, így a megtett út hosszából egyetlen sorban kirajzolható a csiga helyzete:
>
> ```python
> first: int = 5
> print("." * first + "@ Turbó")     # .....@ Turbó
> ```
>
> A `+` a két szöveget egymás után fűzi: előbb a pontok, utána a csiga a nevével.

**Működés:**

1. Új fájl: `snail_race.py`. A pálya hossza legyen konstans.
2. Kérd be a fogadást szövegként, és ismételd a kérdést, amíg a válasz nem `1` és nem is `2`.
3. A két csiga megtett útja és a körök számlálója 0-ról indul.
4. A verseny ciklusa addig fut, amíg **mindkét** csiga a cél előtt van. A ciklusmagban növeld a körszámlálót, léptesd mindkét csigát egy-egy véletlen értékkel, és rajzold ki az állást.
5. A ciklus után állapítsd meg a győztest. Tedd el egy `winner` változóba: `"1"`, `"2"`, döntetlen esetén `"0"`.
6. Végül hasonlítsd össze a győztest a fogadással, és írd ki, nyert-e a játékos.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fogadásra `3`, `x`, majd `2` a válaszod | két hibaüzenet, a verseny csak az érvényes válasz után indul |
| Megnézed két egymást követő kör állását | mindkét csiga legalább 1, legfeljebb 6 ponttal jutott előrébb |
| Megnézed az utolsó kört | legalább az egyik csiga előtt 20 vagy több pont áll, a korábbi körökben egyik előtt sem |
| Többször lefuttatod, mindig az 1-esre fogadva | hol nyersz, hol veszítesz; az üzenet mindig egyezik a győztessel |
| Ideiglenesen egyetlen sorsolt értékkel lépteted mindkét csigát | mindig döntetlen: `A tétet visszakapod.` |
| A `FINISH` értékét 50-re írod | a verseny hosszabb, a program más módosítás nélkül működik |

**Továbbfejlesztési lehetőségek:**

- Induljon egy harmadik csiga is.
- A csigák néha elalszanak: minden körben tíz százalék eséllyel a csiga nem lép. (Sorsolj 1 és 10 között, és csak akkor léptesd, ha nem 1 jött ki.)
- Fogadás pénzzel: a játékos 1000 forinttal indul, minden verseny előtt megadja a tétet, győzelem esetén a tét dupláját kapja vissza. A játék addig tart, amíg van pénze, és játszani akar.

---

## Összefoglalás

- A `while` ciklus magja addig ismétlődik, amíg a feltétel igaz. A feltételt a ciklusmag előtt vizsgálja, ezért előfordulhat, hogy a mag egyszer sem fut le.
- Három dolog kell hozzá: kezdőérték a ciklus előtt, feltétel, és a ciklusmagban egy lépés, amely a feltételt egyszer hamissá teszi. Ha ez kimarad, végtelen ciklus lesz; a programot a Ctrl+C állítja le.
- Hibás bemenet újrakérése: bekérés a ciklus előtt, és újra a ciklusmag végén.
- A számláló egyesével nő (`count += 1`), a gyűjtőváltozó összead (`total += amount`); mindkettő 0-ról indul.
- A végjel megbeszélt érték (például a 0), amely a bevitel végét jelzi, és nem számít bele az adatokba.
- Véletlen egész szám: `from random import randint`; a `randint(1, 6)` mindkét határt tartalmazza.
- Összetett ciklusfeltételnél a ciklus után kell eldönteni, melyik rész miatt állt meg.
- A `while True:` és a `break` akkor jó, ha a kilépés feltétele a ciklusmag közepén derül ki.

A fejezet mintái egy programban:

```python
from random import randint

MAX_ROLLS: int = 10

total: int = 0                               # gyűjtőváltozó
count: int = 0                               # számláló
amount: int = int(input("Összeg (0 = vége): "))

while amount != 0:                           # ismétlés végjelig
    total += amount
    count += 1
    amount = int(input("Összeg (0 = vége): "))

print(f"{count} tétel, összesen {total} Ft")

rolls: int = 1
dice: int = randint(1, 6)                    # véletlen egész 1 és 6 között

while dice != 6 and rolls < MAX_ROLLS:       # összetett feltétel
    dice = randint(1, 6)
    rolls += 1

if dice == 6:                                # miért állt meg a ciklus?
    print(f"{rolls} dobás kellett a hatoshoz.")
else:
    print(f"{MAX_ROLLS} dobásból nem jött ki hatos.")

while True:                                  # kilépés a ciklus közepéről
    answer: str = input("Kilépsz (i/n)? ").lower()
    if answer == "i":
        break
```

## Mit ír ki?

Előbb írd le papírra, szerinted mi jelenik meg, utána futtasd le. Érdemes táblázatban követned, hogyan változik körönként a változók értéke.

```python
i: int = 1
while i <= 4:
    print(i)
    i += 1
print("A:", i)

n: int = 10
while n > 0:
    n -= 3
print("B:", n)

k: int = 5
while k < 5:
    print("ciklus")
    k += 1
print("C:", k)

total: int = 0
number: int = 1
while number <= 5:
    if number % 2 == 1:
        total += number
    number += 1
print("D:", total)

x: int = 1
steps: int = 0
while x < 100:
    x *= 2
    steps += 1
print("E:", x, steps)

word: str = ""
count: int = 0
while count < 3:
    word += "ha"
    count += 1
print("F:", word)
```

## Kapott program: gyűjtés

A [`savings.py`](data/savings.py) fájl a jegyzet `data` mappájában van. Másold a `ch04` mappádba, és futtasd le néhányszor, mielőtt bármit átírsz.

```python
# Kapott program a 04. fejezethez: gyűjtés egy célra.
GOAL: int = 30000

saved: int = 0
weeks: int = 0

while saved < GOAL:
    amount: int = int(input("Mennyit teszel félre ezen a héten (Ft)? "))
    saved += amount
    weeks += 1
    print(f"Eddig {saved} Ft gyűlt össze.")

print(f"Megvan! {weeks} hét alatt {saved} Ft-ot gyűjtöttél.")
```

**Előbb értsd meg:**

1. Hányszor fut le a ciklusmag, ha minden héten 10 000 Ft-ot teszel félre? És ha az első héten 40 000 Ft-ot?
2. Mi történik, ha minden héten `0`-t írsz be? Hogyan állítod le a programot?
3. Mi történik, ha negatív összeget írsz be?

**Módosítsd:**

1. A cél ne konstans legyen: a program az elején kérje be.
2. Az „Eddig … gyűlt össze” sor helyett a program azt írja ki, mennyi hiányzik még. Ha a cél megvan, ez a sor maradjon el.
3. A program ne fogadjon el negatív összeget: figyelmeztessen, és kérje újra (4.2 feladat). A hibás próbálkozás ne számítson hétnek.
4. A gyűjtés legfeljebb 10 hétig tart; a határ konstans. Ha addig nem jön össze a cél, a program ezt írja ki, azzal együtt, mennyi hiányzik.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Cél `30000`; `10000`, `15000`, `5000` | `Még 20000 Ft hiányzik.`, `Még 5000 Ft hiányzik.`, majd `Megvan! 3 hét alatt 30000 Ft-ot gyűjtöttél.` |
| Cél `30000`; `10000`, `-500`, `15000`, `5000` | a `-500` után figyelmeztetés és új kérdés; a végén ugyanúgy 3 hét |
| Cél `30000`; tízszer `1000` | a tizedik hét után: `10 hét alatt nem jött össze: 20000 Ft hiányzik.` |
| Cél `30000`; kilencszer `1000`, majd `21000` | a tizedik héten éppen összejön: `Megvan!` |
| Cél `0` | a ciklusmag egyszer sem fut le: `Megvan! 0 hét alatt 0 Ft-ot gyűjtöttél.` |


## Gyakorló feladatok

1. **Páros számok.** Írd ki a páros számokat 2-től 20-ig, mindegyiket külön sorba.
2. **Összeg 1-től n-ig.** Kérj be egy pozitív egész számot (`n`), és számold ki az 1 + 2 + … + n összeget ciklussal.
3. **Osztályzat.** Kérj be egy osztályzatot egész számként, és ismételd a kérdést, amíg az érték nem esik 1 és 5 közé. (A betűt még nem tudod kivédeni, lásd a 4.2 feladatot.) A végén írd ki szöveggel is (3.5 feladat).
4. **Jelszó kétszer.** Kérj be egy új jelszót kétszer egymás után. Ha a kettő nem egyezik, kezdd elölről mindkét bekérést. A végén írd ki: `A jelszó beállítva.`
5. **Fej vagy írás.** Dobj fel egy érmét tízszer (sorsolj 0 és 1 között), írd ki minden dobás eredményét szöveggel, a végén pedig azt, hány fej és hány írás volt.
6. **Dupla.** Dobj két kockával, amíg mindkettő hatos nem lesz. Hány dobás kellett? Futtasd le többször: nagyjából mennyi szokott kelleni?
7. **Jegyek átlaga.** Kérj be osztályzatokat 0 végjelig, és írd ki az átlagukat két tizedesjegyre. Ha egyetlen jegy sem érkezett, az átlag helyett ezt írd ki: `Nincs adat.`
8. **Megtakarítás.** Kérd be, mennyit tudsz félretenni havonta, és mennyi a cél. Nulla vagy negatív havi összeget ne fogadjon el a program: abból sosem gyűlne össze a cél, és a ciklus végtelen lenne. Írd ki hónapról hónapra a megtakarítás összegét, a végén pedig azt, hány hónap alatt gyűlik össze a cél.
9. **Felezés.** Egy 1024 lapos papírköteget addig felezel, amíg egyetlen lap nem marad. Írd ki minden felezés után a lapok számát, a végén a felezések számát. Használj egész osztást.
10. **Kő, papír, olló a gép ellen.** A gép véletlenül választ (sorsolj 1 és 3 között, és elágazással rendelj hozzá szöveget), te begépeled a választásod. A játék addig tart, amíg valaki három kört meg nem nyer.

> **Vizsgaszemmel.** Az alapvizsga második részfeladata (14 pont) az utóbbi években jellemzően egy rövid játék.
>
> - A váza: véletlen érték; ismétlés, amíg a játékos nem nyer, vagy el nem fogynak a próbálkozásai; a végén kiértékelés.
> - Mielőtt egy játékot késznek tekintesz, próbáld ki rajta a 4.7 „Ellenőrizd” táblázatának eseteit: hibás bevitel, győzelem, vereség.
> - Ilyen játék a kiegészítők E.1, E.13, E.14 és E.15 feladatsorának második feladata. A többséghez saját függvény is kell: a 07. fejezet után vedd elő őket.

---

# 05 – Számlálós ciklus és szövegek: `for`, `range()`, `str`

| | |
|---|---|
| **Témakör** | számlálós ciklus (`for`, `range()`); ciklus és elágazás együtt; egymásba ágyazott ciklus; a szöveg mint karaktersorozat: `len()`, indexelés, bejárás, szeletelés; szövegmetódusok (`upper()`, `strip()`, `replace()`, `isalpha()`, `isdigit()`, `startswith()`, `endswith()`); tartalmazás (`in`) |
| **Előfeltétel** | 04. fejezet: `while`, számláló, gyűjtőváltozó; 03. fejezet: elágazás, `lower()`; 02. fejezet: igazítás az f-stringben |
| **Törzsfeladatok** | 5.1, 5.2, 5.5, 5.7, 5.8, 5.10 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |
| **Forrás** | az 5.1, 5.2 és 5.6–5.10 feladat, valamint a 3. és a 7. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Az előző fejezet 4.6 feladatában pontosan ötször kellett ismételni, és ehhez három sor kellett: kezdőérték, feltétel, léptetés. Ha a három közül egy kimarad, kész a végtelen ciklus. Az előre ismert számú ismétlésre a `for` ciklus való, amely mindhármat egyetlen sorba sűríti. A fejezet második felében kiderül, hogy a `for` a szöveg betűin is végig tud menni, és megtanulod darabokra szedni a szövegeket.

**Olvasnivaló a fejezethez:** [for Statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements) és [The range() Function](https://docs.python.org/3/tutorial/controlflow.html#the-range-function) (a hivatalos Python-oktatóanyagból, angolul).

---

## 5.1 Tízszer a nevem

**Cél:** a program annyiszor írja ki a nevedet sorszámozva, ahányszor kéred.

**Minta kimenet:**

```text
Hogy hívnak? «Boglárka»
Hányszor írjam ki? «3»
1. Boglárka
2. Boglárka
3. Boglárka
```

> **Új elem: `for` és `range()`**
>
> A `for` ciklus magja annyiszor fut le, ahány számot a `range()` előállít:
>
> ```python
> for i in range(3):
>     print(i)        # 0, majd 1, majd 2
> ```
>
> A `range(3)` három számot ad, **0-tól kezdve**: 0, 1, 2. A 3 már nincs köztük. A ciklusváltozó (`i`) minden körben megkapja a következő számot; kezdőértékkel és léptetéssel nem kell törődnöd, és végtelen ciklust sem tudsz így írni.
>
> A ciklusváltozó neve hagyományosan `i` (index), ha csak sorszámként szolgál. A `for` sorában nem kell hozzá type hint: a szerkesztő tudja, hogy a `range()` egész számokat ad.
>
> Ugyanez `while` ciklussal négy sor volna. Ha előre tudod, hányszor kell ismételni, mostantól a `for` ciklust használd; ha az ismétlés egy feltételtől függ (amíg nem találta el, amíg nem ír be 0-t), marad a `while`.

**Működés:**

1. Új fájl: `repeat_name.py`.
2. Kérd be a nevet és a darabszámot.
3. A `for` ciklus annyiszor fusson, amennyi a darabszám. A sorszám a ciklusváltozónál eggyel nagyobb, mert a számolás 0-ról indul.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Boglárka`, `3` | három sor, 1-től 3-ig számozva |
| `Bence`, `1` | egyetlen sor: `1. Bence` |
| `Bence`, `0` | egyetlen sor sem: a ciklusmag nem fut le |
| A sorszámnál `i + 1` helyett `i` áll | a számozás 0-tól indul |

**Továbbfejlesztési lehetőségek:**

- A sorok elé annyi szóköz kerüljön, amennyi a sorszám, így a nevek lépcsőt formálnak (`" " * i`).
- Írd át a 4.6 feladatot (szorzótábla-kikérdező) `for` ciklusra.

---

## 5.2 Négyzetszámok

**Cél:** a program táblázatba írja a számokat és a négyzetüket 1-től a megadott határig.

**Minta kimenet:**

```text
Meddig írjam ki a négyzetszámokat? «10»
  1     1
  2     4
  3     9
  4    16
  5    25
  6    36
  7    49
  8    64
  9    81
 10   100
```

> **Új elem: a `range()` három alakja**
>
> | Alak | Mit állít elő? | Példa |
> |---|---|---|
> | `range(stop)` | 0-tól `stop` előttig | `range(4)`: 0, 1, 2, 3 |
> | `range(start, stop)` | `start`-tól `stop` előttig | `range(1, 5)`: 1, 2, 3, 4 |
> | `range(start, stop, step)` | ugyanaz, `step` lépésközzel | `range(0, 10, 3)`: 0, 3, 6, 9 |
>
> A felső határ **soha nincs benne**. Ha 1-től 10-ig szeretnél számolni úgy, hogy a 10 is szerepeljen, `range(1, 11)` kell; ha a határ egy változóban van, akkor `range(1, limit + 1)`.
>
> A lépésköz negatív is lehet, ekkor a számok csökkennek: a `range(5, 0, -1)` értékei 5, 4, 3, 2, 1.

**Működés:**

1. Új fájl: `squares.py`.
2. Kérd be a felső határt.
3. A ciklus 1-től a határig menjen, a határt is beleértve. A ciklusváltozó itt nem sorszám, hanem maga a szám, ezért beszédes nevet kap (`number`).
4. Írd ki a számot 3, a négyzetét 6 karakter szélesen, jobbra igazítva.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `10` | tíz sor, az utolsó: 10 és 100; a számok jobbra igazítva állnak egymás alatt |
| `1` | egyetlen sor: 1 és 1 |
| `0` | egyetlen sor sem |
| A `limit + 1` helyére `limit` kerül, majd `10` | csak 9 sor: a felső határ kimarad |

**Továbbfejlesztési lehetőségek:**

- Csak a páratlan számok négyzetét írd ki. Oldd meg lépésközzel, elágazás nélkül.
- A táblázat visszafelé készüljön, a határtól 1-ig.
- Egy harmadik oszlopba kerüljön a köbszám is.
- Írd át a 4.1 feladatot (visszaszámlálás) `for` ciklusra.

---

## 5.3 Visszhang

**Cél:** a program bekér egy szót és egy darabszámot, és a szót ennyiszer megismétli, háromféle módon.

**Minta kimenet:**

```text
Mit kiáltasz? «hahó»
Hányszor visszhangzik? «3»
hahó
hahó
hahó
hahó hahó hahó
hahó hahó hahó
```

> **Új elem: kiírás egy sorba ciklusból**
>
> A `print()` minden hívás után új sort kezd. Az 1.4 feladatban megismert `end` argumentummal ez átállítható, így a ciklus egyetlen sorba is írhat:
>
> ```python
> for i in range(count):
>     print(word, end=" ")
> print()
> ```
>
> A ciklus után álló üres `print()` zárja le a sort. Ha kimarad, a program következő kiírása ugyanabban a sorban folytatódik.
>
> Egyszerű ismétlésre ciklus sem kell, hiszen a szöveg szorozható: `(word + " ") * count`. A zárójel fontos: nélküle csak a szóköz ismétlődne.

**Működés:**

1. Új fájl: `echo.py`.
2. Kérd be a szót és a darabszámot.
3. Első változat: ciklus, minden ismétlés új sorba kerül.
4. Második változat: ciklus, az ismétlések egy sorban állnak, szóközzel elválasztva.
5. Harmadik változat: ugyanez ciklus nélkül, szorzással.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `hahó`, `3` | három külön sor, majd két egyforma sor |
| `hé`, `1` | három sor, mindegyikben egyetlen `hé` |
| Kitörlöd a ciklus utáni üres `print()` sort | a harmadik változat a második sorának végén folytatódik |
| A szorzásból kihagyod a zárójelet | a szó egyszer jelenik meg, utána csak szóközök |

**Továbbfejlesztési lehetőségek:**

- Az ismétlések közé vessző és szóköz kerüljön, de az utolsó után ne álljon vessző.
- A visszhang halkuljon: az első ismétlés csupa nagybetűs legyen, a többi kisbetűs.

---

## 5.4 Hatványok

**Cél:** a program kiírja egy szám hatványait az első hatványtól a megadott kitevőig.

**Minta kimenet:**

```text
Alap: «2»
Legnagyobb kitevő: «10»
2 ^ 1 = 2
2 ^ 2 = 4
2 ^ 3 = 8
2 ^ 4 = 16
2 ^ 5 = 32
2 ^ 6 = 64
2 ^ 7 = 128
2 ^ 8 = 256
2 ^ 9 = 512
2 ^ 10 = 1024
```

> **Új elem: gyűjtés szorzással**
>
> A 4.5 feladat gyűjtőváltozója 0-ról indult, és összeadással nőtt. Szorozva is lehet gyűjteni, de ekkor a kezdőérték **1**, hiszen a 0-val szorzás mindent lenulláz:
>
> ```python
> value: int = 1
> for exponent in range(1, max_exponent + 1):
>     value *= base
> ```
>
> A hatványt a `**` operátor ciklus nélkül is kiszámolja. A lépésenkénti szorzás azért hasznos minta, mert sok számítás így épül fel: az előző eredményből készül a következő.

**Működés:**

1. Új fájl: `powers.py`.
2. Kérd be az alapot és a legnagyobb kitevőt.
3. A gyűjtőváltozó induljon 1-ről. A ciklus a kitevőkön megy végig 1-től; minden körben szorozd meg a gyűjtőváltozót az alappal, és írd ki a sort.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `2`, `10` | tíz sor, az utolsó: `2 ^ 10 = 1024` |
| `10`, `3` | 10, 100, 1000 |
| `1`, `5` | minden sorban 1 az eredmény |
| `2`, `100` | az utolsó szám 31 jegyű: a Python egész számai akármekkorák lehetnek |
| A kezdőértéket 0-ra írod | minden eredmény 0 |

**Továbbfejlesztési lehetőségek:**

- Ellenőrzésként minden sor végére írd ki a `**` operátorral számolt értéket is.
- Faktoriális: kérj be egy számot (`n`), és számold ki az 1 · 2 · … · n szorzatot.
- Kamatos kamat: 100 000 forintot kötsz le évi 5%-os kamatra. Írd ki évről évre, mennyi pénzed lesz tíz éven át.

---

## 5.5 Hárommal oszthatók

**Cél:** a program két szám között felsorolja a hárommal osztható számokat, és megszámolja őket.

**Minta kimenet:**

```text
Mettől? «10»
Meddig? «30»
12 15 18 21 24 27 30
10 és 30 között 7 darab hárommal osztható szám van.
```

> **Új elem: elágazás a ciklusmagban**
>
> A ciklus minden számot sorra vesz, de nem mindegyikkel kell foglalkozni. A ciklusmagban álló `if` választja ki, melyik szám érdekes:
>
> ```python
> count: int = 0
> for number in range(first, last + 1):
>     if number % 3 == 0:
>         print(number, end=" ")
>         count += 1
> ```
>
> Az `if` blokkja a ciklusmaghoz képest még egy szinttel beljebb van. Itt két minta dolgozik együtt: a feltételnek megfelelő elemek kiírása a **kiválogatás**, a számolásuk a **megszámlálás**. A 08. fejezetben mindkettővel részletesen foglalkozunk.

**Működés:**

1. Új fájl: `divisible.py`.
2. Kérd be a két határt. A felső határ is tartozzon bele a vizsgált számok közé.
3. A számláló induljon 0-ról. A ciklusmagban vizsgáld meg, osztható-e a szám 3-mal; ha igen, írd ki ugyanabba a sorba, és növeld a számlálót.
4. A ciklus után zárd le a sort, és írd ki az összesítést.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `10`, `30` | 12-től 30-ig hét szám; a 30 is szerepel |
| `4`, `5` | üres sor, majd 0 darab |
| `-6`, `6` | −6, −3, 0, 3, 6: öt darab, a 0 is osztható 3-mal |
| `30`, `10` | üres sor és 0 darab: fordított határokkal a `range()` egyetlen számot sem ad |

**Továbbfejlesztési lehetőségek:**

- Az osztót is kérd be, ne legyen a programba égetve.
- Ha a felhasználó fordított sorrendben adja meg a határokat, a program cserélje fel őket.
- Írd ki a talált számok összegét is.

---

## 5.6 Szorzótábla

**Cél:** a program kiírja a szorzótáblát 1-től 9-ig, rendezett oszlopokban.

**Minta kimenet:**

```text
   1   2   3   4   5   6   7   8   9
   2   4   6   8  10  12  14  16  18
   3   6   9  12  15  18  21  24  27
   4   8  12  16  20  24  28  32  36
   5  10  15  20  25  30  35  40  45
   6  12  18  24  30  36  42  48  54
   7  14  21  28  35  42  49  56  63
   8  16  24  32  40  48  56  64  72
   9  18  27  36  45  54  63  72  81
```

> **Új elem: egymásba ágyazott ciklus**
>
> Egy ciklus magjában állhat egy másik ciklus. A **külső** ciklus minden egyes körében a **belső** ciklus elejétől a végéig lefut:
>
> ```python
> for row in range(1, 4):
>     for column in range(1, 4):
>         print(row * column, end=" ")
>     print()
> ```
>
> Itt a külső ciklus a sorokon megy végig, a belső egy soron belül az oszlopokon. A sort lezáró üres `print()` a külső ciklus magjához tartozik: a belső ciklus **után**, de a külső cikluson **belül** áll. A behúzása mutatja meg, hová tartozik.
>
> A két ciklusváltozónak különböző nevet kell adni. Háromszor három körnél a belső ciklusmag kilencszer fut le.

**Működés:**

1. Új fájl: `multiplication_table.py`. A tábla mérete legyen konstans.
2. A külső ciklus a sorokat, a belső az oszlopokat számolja 1-től a méretig.
3. A belső ciklusmag a két ciklusváltozó szorzatát írja ki 4 karakter szélesen, sortörés nélkül.
4. Minden sor végén zárd le a sort.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | kilenc sor, kilenc oszlop; a jobb alsó sarokban 81 |
| Megnézed az első sort és az első oszlopot | mindkettő 1-től 9-ig tart |
| A `SIZE` értékét 12-re írod | 12 × 12-es tábla; a háromjegyű számok sem csúsznak össze |
| Az üres `print()` sort egy szinttel beljebb húzod | minden szám külön sorba kerül |
| Az üres `print()` sort a margóra húzod ki | az egész tábla egyetlen sor |

**Továbbfejlesztési lehetőségek:**

- A tábla kapjon fejlécet és bal oldali címoszlopot a szorzótényezőkkel.
- Rajzolj csillagokból derékszögű háromszöget: az első sorban egy, a másodikban kettő, az ötödikben öt csillag álljon.
- Sakktábla: nyolc sorban és nyolc oszlopban váltakozzon a `#` és a szóköz.

---

## 5.7 Betűzés

**Cél:** a program egy szóról megmondja, hány karakterből áll, mi az első és az utolsó betűje, majd betűnként kiírja.

**Minta kimenet:**

```text
Írj be egy szót: «alma»
A szó 4 karakterből áll.
Első betűje: a, utolsó betűje: a
0: a
1: l
2: m
3: a
A L M A
```

> **Új elem: hossz és index**
>
> A szöveg karakterek sorozata, és minden karakternek sorszáma, **indexe** van. A számozás **0-val kezdődik**:
>
> ```python
> word: str = "alma"
> print(len(word))    # 4: a szöveg hossza
> print(word[0])      # a: az első karakter
> print(word[3])      # a: a negyedik, egyben az utolsó
> print(word[-1])     # a: az utolsó, hátulról számolva
> print(word[-2])     # m: hátulról a második
> ```
>
> A `len()` függvény a karakterek számát adja meg. A legnagyobb érvényes index ennél eggyel kisebb. Ha nem létező indexre hivatkozol (`word[4]`), a program `IndexError` hibával leáll.
>
> A szöveg karakterei nem írhatók át: a `word[0] = "A"` hibát okoz. Ha más szöveg kell, újat kell készíteni.

<p class="figure diagram"><img src="img/figures/string_index.svg" alt="Az alma szó négy karaktere a 0–3 indexszel, alatta a hátulról számolt −4 és −1 közötti indexek" width="400"></p>

> **Új elem: a szöveg bejárása**
>
> A karaktereken kétféleképp mehetsz végig. Ha a sorszámra is szükséged van, az indexeken:
>
> ```python
> for i in range(len(word)):
>     print(i, word[i])
> ```
>
> Ha csak maguk a karakterek kellenek, a `for` közvetlenül a szövegen is végigmegy, és a ciklusváltozó sorra megkapja a betűket:
>
> ```python
> for char in word:
>     print(char)
> ```
>
> A második alak rövidebb, és nem lehet benne elrontani az indexet. Amikor csak teheted, ezt használd.

> **Háttér: az ASCII-tól a Unicode-ig**
>
> A számítógép a betűket is számként tárolja; hogy melyik szám melyik betű, azt egy kódtábla mondja meg. Az 1963-as amerikai ASCII tábla 128 jelet ismert, ékezetes betű nem fért bele. Később minden nyelvterület saját kiegészítést kapott: a nyugat-európaiból hiányzott az ő és az ű, ezért áll régi feliratokon néha „õ” és „û”.
>
> A megoldás a **Unicode** (1991): egyetlen közös tábla a világ minden írásának, az emojikkal együtt. A Python szövegei ezt használják. Egy betű számát az `ord("ű")`, a számhoz tartozó betűt a `chr(369)` adja meg.

**Működés:**

1. Új fájl: `spelling_out.py`.
2. Kérd be a szót, és írd ki a hosszát.
3. Írd ki az első és az utolsó karaktert indexeléssel.
4. Írd ki a karaktereket egymás alá a sorszámukkal együtt (bejárás indexszel).
5. Írd ki a szót nagybetűkkel, a betűk között szóközzel (bejárás közvetlenül).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `alma` | 4 karakter; a sorszámozás 0-tól 3-ig tart |
| `ő` | 1 karakter; az első és az utolsó betű ugyanaz |
| `két szó` | 7 karakter: a szóköz is karakter, saját indexe van |
| csak Entert nyomsz | 0 karakter, utána `IndexError`: az üres szövegnek nincs első karaktere |

**Továbbfejlesztési lehetőségek:**

- Az üres bemenetet a program kezelje: kérje újra, amíg legalább egy karaktert nem kap.
- Írd ki a szó középső karakterét. Páros hosszúságú szónál a két középső közül a másodikat.
- Írd ki csak a páros indexű karaktereket.

---

## 5.8 Fordítva

**Cél:** a program egy szót kiír visszafelé, nagybetűvel, megmutatja az első és az utolsó három betűjét, és eldönti, hogy visszafelé olvasva is ugyanaz-e.

**Minta kimenet:**

```text
Írj be egy szót: «Görög»
Visszafelé: göröG
Nagybetűvel: GÖRÖG
Az első három betű: Gör
Az utolsó három betű: rög
Ez a szó visszafelé olvasva is ugyanaz.
```

> **Új elem: szeletelés**
>
> A szögletes zárójelbe kettősponttal tartományt is írhatsz, így a szöveg egy darabját, **szeletét** (slice) kapod meg. A szabály ugyanaz, mint a `range()` esetén: a kezdőindex beletartozik, a záróindex már nem.
>
> ```python
> word: str = "Python"
> print(word[1:4])    # yth: az 1., 2. és 3. indexű karakter
> print(word[:2])     # Py: az elejétől a 2. index előttig
> print(word[2:])     # thon: a 2. indextől a végéig
> print(word[-3:])    # hon: az utolsó három karakter
> print(word[::-1])   # nohtyP: a teljes szöveg −1 lépésközzel, vagyis visszafelé
> ```
>
> A szeletelés az indexeléssel ellentétben nem okoz hibát, ha a szöveg rövidebb: az `"ab"[:3]` eredménye egyszerűen `ab`.

<p class="figure diagram"><img src="img/figures/string_slice.svg" alt="A Python szó hat karaktere indexekkel; kiemelve az 1–3 indexű karakterek, vagyis a word[1:4] szelet" width="440"></p>

**Működés:**

1. Új fájl: `mirror.py`.
2. Kérd be a szót, és készítsd el a megfordított változatát egy új változóba.
3. Írd ki a megfordított és a nagybetűs alakot, majd az első és az utolsó három karaktert.
4. Hasonlítsd össze az eredeti és a megfordított szöveget úgy, hogy a kis- és nagybetű különbsége ne számítson, és írd ki az eredményt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Görög` | visszafelé `göröG`; visszafelé olvasva is ugyanaz |
| `Python` | `nohtyP`, `Pyt`, `hon`; visszafelé más |
| `ab` | az első három és az utolsó három betű is `ab`, hiba nélkül |
| `Indul a görög aludni` | visszafelé más: a szóközök nem ugyanott állnak |

**Továbbfejlesztési lehetőségek:**

- A megfordítást oldd meg szeletelés nélkül is: járd be a szöveget, és minden karaktert az eredmény **elejére** fűzz.
- Az összehasonlítás előtt a `replace(" ", "")` hívással távolítsd el a szóközöket, így az egész mondatok is vizsgálhatók. (A `replace()` metódusról az 5.10 feladat szól.)

---

## 5.9 Magánhangzók

**Cél:** a program megszámolja, hány magánhangzó van egy mondatban.

**Minta kimenet:**

```text
Írj be egy mondatot: «Árvíztűrő tükörfúrógép»
A mondatban 9 magánhangzó van.
```

> **Új elem: tartalmazás (`in`)**
>
> Az `in` operátor azt vizsgálja, hogy egy szöveg szerepel-e egy másikban. Az eredménye logikai érték:
>
> ```python
> print("a" in "alma")        # True
> print("x" in "alma")        # False
> print("lm" in "alma")       # True: több karaktert is kereshetsz
> print("x" not in "alma")    # True: a tagadása a not in
> ```
>
> Ezzel sok `or` megspórolható. Ahelyett, hogy tizennégyszer leírnád: `char == "a" or char == "á" or …`, elég megkérdezni, benne van-e a karakter a magánhangzókat felsoroló szövegben.

**Működés:**

1. Új fájl: `vowels.py`. A magyar magánhangzók (kisbetűvel) legyenek egy `VOWELS` nevű konstansban.
2. Kérd be a mondatot.
3. Járd be a mondat kisbetűs alakját karakterenként. Ha a karakter szerepel a magánhangzók között, növeld a számlálót.
4. Írd ki az eredményt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Árvíztűrő tükörfúrógép` | 9: a nagybetűs és az ékezetes magánhangzó is számít |
| `Brrr, hm!` | 0 |
| csak Entert nyomsz | 0, hiba nélkül: az üres szövegen a ciklus egyszer sem fut le |
| A bejárásból kihagyod a `lower()` hívást, majd `Alma` | csak 1: a nagy `A` nincs a konstansban |

**Továbbfejlesztési lehetőségek:**

- Számold meg a mássalhangzókat is. Vigyázz: a szóköz és az írásjel egyik sem.
- Írd ki a mondatot úgy, hogy minden magánhangzó helyén csillag áll.
- Kérj be egy betűt is, és azt számold meg, hányszor szerepel a mondatban.

---

## 5.10 Felhasználónév-ajánló

**Cél:** a program a névből és a születési évből felhasználónevet javasol: a vezetéknév első három betűje, a keresztnév első két betűje és az évszám utolsó két számjegye, kisbetűvel.

**Minta kimenet:**

```text
Vezetéknév: «  Kovács »
Keresztnév: «Boglárka»
Születési év: «1994»
Javasolt felhasználónév: kovbo94
```

> **Új elem: `strip()` és `replace()`**
>
> A felhasználó gyakran véletlenül szóközt hagy a begépelt adat előtt vagy után. A `strip()` metódus a szöveg **két végéről** levágja ezeket; a belsejében lévőket nem bántja:
>
> ```python
> name: str = input("Név: ").strip()
> ```
>
> A `replace()` a szövegben mindenhol kicseréli az egyik részletet a másikra. Ha a második argumentum üres szöveg, a keresett részlet eltűnik:
>
> ```python
> print("kis pál".replace(" ", ""))     # kispál
> print("alma".replace("a", "e"))       # elme
> ```
>
> A metódusok egymás után fűzhetők, balról jobbra hajtódnak végre: `text.lower().replace(" ", "")`. Mindegyik új szöveget ad vissza, az eredetit nem változtatja meg.

**Működés:**

1. Új fájl: `username.py`.
2. Kérd be a három adatot, és mindegyikről vágd le a fölösleges szóközöket. A születési év maradjon szöveg: nem számolunk vele, csak az utolsó két karaktere kell.
3. Fűzd össze a három szeletet a `+` operátorral.
4. Az eredményt alakítsd kisbetűssé, és távolítsd el belőle az esetleg benne maradt szóközt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `  Kovács ` (szóközökkel), `Boglárka`, `1994` | `kovbo94` |
| `Ó`, `Ági`, `2001` | `óág01`: a rövid név sem okoz hibát |
| `Kis Pál`, `Anna`, `87` | `kisan87` |
| Kihagyod a `strip()` hívást, majd a vezetéknév elé két szóközt írsz | a felhasználónév rövidebb lesz: a két szóköz is beleszámít az első három karakterbe |

**Továbbfejlesztési lehetőségek:**

- A felhasználónévben ne legyen ékezet: cseréld az ékezetes betűket ékezet nélkülire (`á` helyett `a`, `é` helyett `e` és így tovább).
- A program készítsen e-mail-címet is `keresztnév.vezetéknév@pelda.hu` alakban.
- Ha a felhasználónév rövidebb hét karakternél, egészítsd ki a végén `x` betűkkel.

---

## 5.11 Jelszóellenőr

**Cél:** a fejezet záró feladata. A program megvizsgál egy új jelszót, felsorolja, mely szabályoknak nem felel meg, és kimondja az ítéletet.

**Minta kimenet:**

```text
Új jelszó: «Jelszo123»
- ne kezdődjön a „jelszo” szóval
- ne végződjön 123-ra
A jelszó nem megfelelő, 2 hibát találtam.
```

Egy másik futtatás:

```text
Új jelszó: «Tavasz2026»
A jelszó megfelelő.
```

A szabályok: a jelszó legalább 8 karakter hosszú; van benne betű; van benne számjegy; nem a `jelszo` szóval kezdődik (akár kis-, akár nagybetűvel írva); nem végződik `123`-ra.

> **Új elem: vizsgáló metódusok**
>
> Néhány metódus nem új szöveget, hanem logikai értéket ad vissza, vagyis kérdésre válaszol:
>
> | Metódus | Mikor igaz? | Példa (igaz) |
> |---|---|---|
> | `isalpha()` | ha a szöveg csupa betű | `"alma".isalpha()` |
> | `isdigit()` | ha a szöveg csupa számjegy | `"2026".isdigit()` |
> | `startswith(x)` | ha a szöveg az `x` szöveggel kezdődik | `"Python".startswith("Py")` |
> | `endswith(x)` | ha a szöveg az `x` szöveggel végződik | `"kép.png".endswith(".png")` |
>
> Az első kettőt leggyakrabban egyetlen karakterre kérdezzük meg, a szöveg bejárása közben. Az `isalpha()` az ékezetes betűket is betűnek tekinti; az üres szövegre mindkettő hamis.

**Működés:**

1. Új fájl: `password_check.py`. A legkisebb megengedett hossz legyen konstans.
2. Kérd be a jelszót. Itt ne használd a `strip()` metódust: a jelszóban a szóköz is számít.
3. Járd be a jelszót, és két számlálóban számold meg, hány betű és hány számjegy van benne.
4. A hibák számlálója induljon 0-ról. Az öt szabályt öt **független** `if` vizsgálja (lásd a 3.10 feladatot): amelyik sérül, arról írj ki egy sort, és növeld a számlálót.
5. Végül a hibák száma alapján írd ki, megfelelő-e a jelszó.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Tavasz2026` | megfelelő |
| `abc` | két hiba: rövid, és nincs benne számjegy |
| `12345678` | egy hiba: nincs benne betű |
| `Jelszo123` | két hiba: a kezdete és a vége |
| `almafa körte` | egy hiba: nincs benne számjegy; a szóköz nem betű és nem számjegy |
| csak Entert nyomsz | három hiba, a program nem áll le |
| `Abcdefg1` (pontosan 8 karakter) | megfelelő: a határ még jó |

**Továbbfejlesztési lehetőségek:**

- A program addig kérjen új jelszót, amíg megfelelőt nem kap.
- Új szabály: legyen a jelszóban kis- és nagybetű is. Az `islower()` és az `isupper()` metódus segít.
- Új szabály: a jelszó nem tartalmazhatja a felhasználónevet, amelyet a program előbb szintén bekér.
- A jelszót a program kérje be kétszer, és csak akkor vizsgálja, ha a két bekérés megegyezik.

---

## Összefoglalás

- A `for i in range(n):` ciklus n-szer ismétel; az `i` értéke 0-tól n − 1-ig megy.
- A `range()` három alakja: `range(vég)`, `range(kezdet, vég)`, `range(kezdet, vég, lépés)`. A vég soha nincs benne.
- Ha előre tudod, hány ismétlés kell, `for` ciklust írj; ha nem, `while` ciklust.
- Kiírás egy sorba ciklusból: `print(…, end=" ")`, a ciklus után egy üres `print()` zárja le a sort.
- A szöveg karakterek sorozata: a `len()` a hosszát adja, az index 0-tól indul, a `-1` az utolsó karakter.
- Bejárás karakterenként: `for char in text:`. Ha az index is kell: `for i in range(len(text)):`.
- Szeletelés: `text[kezdet:vég]`, a vég itt sincs benne; a `text[::-1]` a szöveg visszafelé.
- Tartalmazás: `in` és `not in`. Szövegmetódusok: `upper()`, `lower()`, `strip()`, `replace()`, `isalpha()`, `isdigit()`, `startswith()`, `endswith()`. A metódus új szöveget ad vissza, az eredeti nem változik.

A fejezet mintái egy programban:

```python
VOWELS: str = "aáeéiíoóöőuúüű"

for i in range(1, 10, 2):                    # 1 3 5 7 9
    print(i, end=" ")
print()                                      # a sor lezárása

text: str = input("Szöveg: ").strip()        # szóközök le a két végéről
print(len(text))                             # a szöveg hossza
print(text[0], text[-1])                     # az első és az utolsó karakter
print(text[:3], text[-3:])                   # az első és az utolsó három
print(text[::-1].upper())                    # visszafelé, nagybetűvel

vowels: int = 0
digits: int = 0
for char in text.lower():                    # bejárás karakterenként
    if char in VOWELS:                       # tartalmazás
        vowels += 1
    elif char.isdigit():
        digits += 1
print(f"{vowels} magánhangzó, {digits} számjegy")

for i in range(len(text)):                   # bejárás indexszel
    print(f"{i}: {text[i]}")
```

## Mit ír ki?

Előbb írd le papírra, szerinted mi jelenik meg, utána futtasd le.

```python
for i in range(4):
    print(i, end=" ")
print()

for i in range(2, 6):
    print(i, end=" ")
print()

for i in range(10, 0, -3):
    print(i, end=" ")
print()

total: int = 0
for i in range(1, 5):
    total += i
print(total)

word: str = "Python"
print(len(word))
print(word[0], word[-1])
print(word[1:4])
print(word[:2] + word[-2:])
print(word[::-1])
print(word.upper())
print("th" in word, "py" in word)

for char in "abc":
    print(char * 2, end="")
print()

for row in range(3):
    for column in range(row + 1):
        print("*", end="")
    print()
```

## Kapott program: felirat keretben

A [`banner.py`](data/banner.py) fájl a jegyzet `data` mappájában van. Másold a `ch05` mappádba, és futtasd le néhányszor, mielőtt bármit átírsz.

```python
# Kapott program az 05. fejezethez: felirat keretben.
text: str = input("Felirat: ").strip()
width: int = len(text) + 4

print("*" * width)
print(f"* {text.upper()} *")
print("*" * width)

for i in range(len(text)):
    print(f"{i + 1}. karakter: {text[i]}")

spaces: int = 0
for char in text:
    if char == " ":
        spaces += 1
print(f"Szóközök száma: {spaces}")
```

**Előbb értsd meg:**

1. Miért `len(text) + 4` a keret szélessége?
2. Milyen számokat állít elő a `range(len(text))` a `Nyitva tartás` feliratra, és miért `i + 1` áll a kiírásban?
3. Mit ír ki a program, ha a felirat elé és mögé szóközöket gépelsz? És ha csak Entert nyomsz?

**Módosítsd:**

1. A keret karakterét is kérd be. Ha a felhasználó több karaktert ír be, csak az elsőt használd.
2. A keretbe a felirat alá kerüljön be a felirat visszafelé is, szintén nagybetűvel.
3. A karakterek felsorolása hátulról előre haladjon; a sorszámok maradjanak az eredetiek.
4. A szóközök helyett a magánhangzókat számold meg; a nagybetűs magánhangzó is számítson (5.9 feladat).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Nyitva tartás`, `#` | a keret `#` karakterekből áll; a két belső sor: `# NYITVA TARTÁS #` és `# SÁTRAT AVTIYN #` |
| ugyanez | a felsorolás első sora `13. karakter: s`, az utolsó `1. karakter: N`; magánhangzók száma: 4 |
| `Zárva`, `=+` | a keret karaktere `=`; magánhangzók száma: 2 |
| `ÁÉÍ`, `*` | magánhangzók száma: 3 |


## Gyakorló feladatok

1. **Számsor.** Írd ki egy sorba, szóközzel elválasztva az egész számokat 1-től 20-ig, a következő sorba visszafelé 20-tól 1-ig, a harmadikba ötösével 0-tól 100-ig.
2. **Összeg és átlag.** Kérj be öt egész számot `for` ciklussal, és írd ki az összegüket és az átlagukat.
3. **Osztók.** Kérj be egy pozitív egész számot, és írd ki az összes osztóját egy sorba. Hány osztója van?
4. **Edzésterv.** Az első napon 5 fekvőtámaszt csinálsz, minden nap kettővel többet. Írd ki a 14 nap adatait napról napra, a végén az összes fekvőtámasz számát.
5. **Téglalap csillagokból.** Kérd be a téglalap szélességét és magasságát, és rajzold ki csillagokból.
6. **Monogram.** Kérd be a vezeték- és a keresztnevet, és írd ki a monogramot nagybetűkkel, pontokkal: `K. B.`
7. **Szóközök.** Kérj be egy mondatot, és számold meg, hány szóköz van benne. Ha a szavak között mindig egy szóköz áll, hány szóból áll a mondat? Próbáld ki üres sorral is: ott nulla szó van, nem egy.
8. **Titkosírás.** Kérj be egy szót, és írd ki úgy, hogy minden betűje után egy `p` betű és ugyanaz a betű áll még egyszer: az `alma` szóból `apalplmpmapa` lesz. (Ez a madárnyelv egyszerűsített változata.)
9. **Rendszám.** Egy régi típusú rendszám három betűből, kötőjelből és három számjegyből áll: `ABC-123`. Kérj be egy szöveget, és döntsd el, megfelel-e ennek a formának.
10. **Fájlnevek.** Kérj be egy fájlnevet, és írd ki, kép-e (`.png` vagy `.jpg` a vége), Python-program-e (`.py`), vagy egyéb. A kis- és nagybetű ne számítson.
11. **Számjegyek összege.** Kérj be egy pozitív egész számot **szövegként**, és add össze a számjegyeit: járd be a szöveget, és minden karaktert alakíts számmá.

> **Vizsgaszemmel.** Szöveggel az alapvizsgán két helyen is dolgozol.
>
> - Az első részfeladatban több évben szöveget kellett átalakítani: 2022-ben például egy legalább kilenc karakteres szöveget kisbetűssé tenni és visszafelé kiírni (kiegészítők, E.6).
> - A harmadik részfeladatban minden sort szét kell szedni és meg kell tisztítani: a `strip()` ott is az első lépés.
> - A `range()` felső határát és a szeletek záróindexét mindig ellenőrizd egy olyan esettel, ahol éppen a határ a kérdés.

---

# 06 – Listák

| | |
|---|---|
| **Témakör** | lista (`list[str]`, `list[int]`): létrehozás, index, hossz, bejárás, elem módosítása; üres lista feltöltése (`append()`); rendezés (`sort()`); tartalmazás (`in`, `not in`); szöveg darabolása és összefűzése (`split()`, `join()`); `choice()`; `insert()`, `remove()` |
| **Előfeltétel** | 05. fejezet: `for`, `range()`, `len()`, index, bejárás, `in`; 04. fejezet: `while`, végjel, `randint()` |
| **Törzsfeladatok** | 6.1, 6.3, 6.4, 6.5, 6.6, 6.8 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |
| **Forrás** | a 6.2, 6.3, 6.5 és 6.7 feladat, valamint a 2. és a 11. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Eddig minden adatnak külön változó kellett. Három vendég nevéhez három változó még elmegy, de harminchoz vagy előre nem ismert számúhoz már nem. A **lista** (list) egyetlen változó, amelyben akárhány adat elfér, sorszámozva. Amit az előző fejezetben a szövegről tanultál (index, hossz, bejárás, `in`), szinte változtatás nélkül működik a listán is. Az alapvizsga legnagyobb feladata listával dolgozik, ezért ez a fejezet a jegyzet egyik legfontosabb része.

**Olvasnivaló a fejezethez:** [Lists](https://docs.python.org/3/tutorial/introduction.html#lists) (a hivatalos Python-oktatóanyagból, angolul).

---

## 6.1 Bevásárlólista

**Cél:** a program egy előre megadott bevásárlólistáról kiírja, hány tétel van rajta, melyik az első és az utolsó, majd felsorolja a tételeket. Végül az egyik tételt kicseréli.

**Minta kimenet:**

```text
A listán 5 tétel van.
Az első: kenyér, az utolsó: sajt
- kenyér
- tej
- vaj
- alma
- sajt
['kenyér', 'kakaó', 'vaj', 'alma', 'sajt']
```

> **Új elem: lista**
>
> A lista elemeit szögletes zárójelek között, vesszővel elválasztva sorolod fel. A type hintben azt is megadod, milyen típusú elemek vannak benne:
>
> ```python
> shopping_list: list[str] = ["kenyér", "tej", "vaj"]
> prices: list[int] = [890, 399, 1250]
> ```
>
> Egy listába mindig **egyforma típusú** adatokat teszünk. A lista neve legyen többes számú főnév (`names`, `prices`) vagy gyűjtőnév (`shopping_list`), így a nevéből látszik, hogy több adat van benne.
>
> A szövegnél megismert eszközök itt is működnek:
>
> ```python
> print(len(shopping_list))     # 3: az elemek száma
> print(shopping_list[0])       # kenyér: az első elem
> print(shopping_list[-1])      # vaj: az utolsó elem
>
> for item in shopping_list:    # bejárás
>     print(item)
> ```
>
> A ciklusváltozó neve a lista nevének egyes számú alakja szokott lenni: `for name in names`, `for price in prices`.

> **Új elem: a lista eleme módosítható**
>
> A szöveg karakterei nem írhatók át, a lista elemei igen:
>
> ```python
> shopping_list[1] = "kakaó"
> ```
>
> Ha a teljes listát adod a `print()` függvénynek, a Python a szögletes zárójelekkel és az idézőjelekkel együtt írja ki. Ez ellenőrzésre jó; a felhasználónak szánt kiíráshoz járd be a listát.

> **Háttér: miért 0 az első index?**
>
> Az index azt mondja meg, **hány elemnyit kell lépni** a lista elejétől. Az első elemhez nem kell lépni, ezért az indexe 0, az utolsóé pedig eggyel kisebb az elemek számánál. A szokást a C nyelv terjesztette el.
>
> Van egy kényelmes következménye: a `range(len(numbers))` pontosan a lista indexeit adja, se többet, se kevesebbet. Nem minden nyelv számol így: a Lua és a MATLAB első indexe 1.

**Működés:**

1. Új fájl: `shopping_list.py`.
2. Hozd létre a listát öt tétellel.
3. Írd ki az elemek számát, az első és az utolsó elemet.
4. Járd be a listát, és írd ki a tételeket egymás alá, gondolatjellel.
5. Cseréld ki a második tételt, és ellenőrzésként írd ki az egész listát.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet; az utolsó sorban a `tej` helyén `kakaó` áll |
| Felveszel egy hatodik tételt a lista végére | a darabszám 6, az utolsó elem az új tétel; a program többi sorához nem kellett nyúlni |
| A `shopping_list[5]` elemet próbálod kiírni az ötelemű listából | `IndexError: list index out of range`: a legnagyobb index a 4 |

**Továbbfejlesztési lehetőségek:**

- A tételeket sorszámozva írd ki (1-től). Ehhez indexszel kell bejárnod a listát, ahogy az 5.7 feladatban a szöveget.
- Vegyél fel egy második listát az árakkal, ugyanabban a sorrendben, és írd ki a tételeket az árukkal együtt. A két lista azonos indexű elemei tartoznak össze.

---

## 6.2 A hét napjai

**Cél:** a program a hét egy napjának sorszámából megmondja a nap nevét.

**Minta kimenet:**

```text
A nap sorszáma (1-7): «3»
A hét 3. napja: szerda
```

> **Új elem: keresés helyett indexelés**
>
> Ezt a feladatot a 03. fejezet eszközeivel hét ágú elágazással oldanád meg. Ha a lehetséges válaszok egy listában állnak, a sorszámból **egyetlen lépésben** megvan az eredmény:
>
> ```python
> DAYS: list[str] = [
>     "hétfő", "kedd", "szerda", "csütörtök",
>     "péntek", "szombat", "vasárnap",
> ]
>
> print(DAYS[number - 1])
> ```
>
> Az ember 1-től számol, a lista 0-tól, ezért az index a sorszámnál **eggyel kisebb**.
>
> A hosszú lista több sorba is törhető: a szögletes zárójelek között a sortörés és a behúzás szabad. Az utolsó elem után is állhat vessző, így egy új elem felvételekor nem marad le. A lista itt konstans, mert a program nem változtat rajta.

**Működés:**

1. Új fájl: `weekdays.py`. A napok nevei konstans listában legyenek.
2. Kérd be a sorszámot egész számként.
3. Ha a sorszám 1 és 7 közé esik, írd ki a hozzá tartozó napot, különben hibaüzenetet.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `1`, majd `7` | hétfő, illetve vasárnap |
| `8` | `Nincs ilyen sorszámú nap.` |
| `0` | `Nincs ilyen sorszámú nap.` |
| Ideiglenesen kiveszed az ellenőrzést, majd `8` | `IndexError` |
| Ellenőrzés nélkül `0` | **vasárnap**, hibaüzenet nélkül: a 0 − 1 = −1 index a lista utolsó elemét jelenti. Az ilyen csendes hiba veszélyesebb, mint az, amelyik leállítja a programot. Tedd vissza az ellenőrzést. |

**Továbbfejlesztési lehetőségek:**

- Írd ki azt is, hogy a nap hétköznap vagy hétvége.
- Készíts hasonló programot a hónapokkal: a sorszámból a hónap nevét és (egy második listából) a napjainak számát írja ki.

---

## 6.3 Vendéglista

**Cél:** a program egyesével bekéri a vendégek nevét, amíg üres sort nem kap, majd névsorba rendezve, sorszámozva kiírja őket.

**Minta kimenet:**

```text
Vendég neve (üres sor = vége): «Zita»
Vendég neve (üres sor = vége): «Bence»
Vendég neve (üres sor = vége): «Anna»
Vendég neve (üres sor = vége): «»
3 vendég jön:
1. Anna
2. Bence
3. Zita
```

> **Új elem: üres lista és `append()`**
>
> Ha az adatok a program futása közben érkeznek, a lista **üresen** indul, és az `append()` metódus fűzi a **végére** az új elemeket:
>
> ```python
> guests: list[str] = []
>
> guests.append("Zita")
> guests.append("Bence")
> print(guests)           # ['Zita', 'Bence']
> ```
>
> Az üres lista type hintje különösen fontos: a szerkesztő csak ebből tudja, milyen elemek kerülnek majd bele.
>
> A feltöltés a 4.5 feladat mintáját követi: bekérés a ciklus előtt, a ciklusmag végén újra. A végjel most az **üres szöveg** (`""`), vagyis az, hogy a felhasználó csak Entert nyom.

> **Új elem: `sort()`**
>
> A `sort()` metódus növekvő sorrendbe rendezi a listát: a számokat nagyság szerint, a szövegeket ábécérendbe. **Magát a listát rendezi át**, nem ad vissza újat, ezért nem kell (és nem is szabad) értékadásba írni:
>
> ```python
> guests.sort()
> ```
>
> Két dologra figyelj. A nagybetűk a rendezésben megelőzik a kisbetűket, tehát a `Zita` előbbre kerül, mint az `anna`. Az ékezetes kezdőbetűk pedig az ábécé végére kerülnek: a `sort()` nem ismeri a magyar ábécét, ezért az `Ádám` a `Zita` után áll. A helyes magyar névsor túlmutat az alapvizsga anyagán.

**Működés:**

1. Új fájl: `guest_list.py`.
2. Hozz létre egy üres listát.
3. Kérd be az első nevet, és vágd le róla a fölösleges szóközöket.
4. Amíg a név nem üres: fűzd a listához, és kérd be a következőt.
5. Rendezd a listát, írd ki a vendégek számát, majd a neveket sorszámozva.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Zita`, `Bence`, `Anna`, Enter | 3 vendég, névsorban |
| Azonnal Enter | `0 vendég jön:`, és nincs több sor |
| Egy név elé és mögé szóközöket írsz | a név szóközök nélkül, a helyén szerepel a névsorban |
| `Zita`, `Ádám`, `Bence`, Enter | Bence, Zita, Ádám: az ékezetes kezdőbetű a végére kerül |
| Ugyanazt a nevet kétszer adod meg | kétszer szerepel: a lista nem szűri az ismétlődést |

**Továbbfejlesztési lehetőségek:**

- Ha nincs egy vendég sem, a program ezt írja ki: `Még senki nem jelezte, hogy jön.`
- Egy nevet csak egyszer lehessen felvenni: ha már szerepel a listán, a program figyelmeztessen (`in`).
- A névsort fordított sorrendben is írd ki. Nézz utána a `sort(reverse=True)` hívásnak.

---

## 6.4 Kockadobások

**Cél:** a program tízszer dob a kockával, és a dobásokat listában őrzi meg. Kiírja a dobásokat, megszámolja a hatosokat, és megmondja, hányadik dobások voltak azok.

**Minta kimenet:**

```text
Dobások: [1, 1, 1, 3, 2, 6, 6, 3, 3, 5]
Hatosok száma: 2
Hatos volt a(z) 6. dobás.
Hatos volt a(z) 7. dobás.
```

> **Új elem: előbb eltárolni, utána feldolgozni**
>
> A 4.4 feladat is kockával dobott, de minden dobást rögtön elfelejtett. Ha az adatokat listába gyűjtöd, **többször is végigmehetsz rajtuk**, minden kérdéshez külön ciklussal:
>
> ```python
> rolls: list[int] = []
> for i in range(ROLLS):
>     rolls.append(randint(1, 6))
> ```
>
> Ez a szétválasztás (előbb az adatok összegyűjtése, utána a kérdések megválaszolása) az alapvizsga harmadik feladatának a szerkezete is.
>
> A bejárás módját a kérdés dönti el. Ha csak az értékek kellenek (hány hatos volt?), járd be közvetlenül: `for roll in rolls`. Ha az is kell, **hányadik** elemről van szó, járd be indexszel: `for i in range(len(rolls))`, és az elemet `rolls[i]` alakban éred el.

**Működés:**

1. Új fájl: `dice_rolls.py`. A dobások száma legyen konstans.
2. Töltsd fel az üres listát a véletlen dobásokkal.
3. Ellenőrzésként írd ki az egész listát.
4. Számold meg a hatosokat közvetlen bejárással.
5. Indexes bejárással írd ki, hányadik dobások voltak hatosok.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod többször | a lista mindig 10 elemű, minden eleme 1 és 6 közötti |
| Összeveted a hatosok számát a listával | a szám egyezik, és ugyanennyi „Hatos volt” sor következik |
| Megnézed a sorszámokat | a listában tényleg azokon a helyeken áll hatos (a számolás 1-től indul) |
| Olyan futást kapsz, amelyben nincs hatos | `Hatosok száma: 0`, és nincs több sor |
| A `ROLLS` értékét 100-ra írod | a program módosítás nélkül működik |

**Továbbfejlesztési lehetőségek:**

- Írd ki a dobások összegét és átlagát.
- Számold meg, hányszor fordult elő, hogy két egymást követő dobás egyforma. (Az indexes bejárásban a `rolls[i]` és a `rolls[i + 1]` elemet hasonlítsd össze; vigyázz, meddig mehet az index.)
- Készíts gyakorisági táblázatot: melyik értékből hány darab volt.

---

## 6.5 Szavakra bontva

**Cél:** a program egy mondatot szavakra bont, megmondja, hány szóból áll, kiírja a szavakat a hosszukkal, végül más elválasztóval újra összefűzi.

**Minta kimenet:**

```text
Írj be egy mondatot: «Ez egy rövid   mondat.»
A mondat 4 szóból áll.
- Ez (2 karakter)
- egy (3 karakter)
- rövid (5 karakter)
- mondat. (7 karakter)
Ez | egy | rövid | mondat.
EZ-EGY-RÖVID-MONDAT.
```

> **Új elem: `split()` és `join()`**
>
> A `split()` metódus a szöveget darabokra vágja, és a darabokat **listában** adja vissza. Argumentum nélkül a szóközöknél vág, és nem zavarja, ha több szóköz áll egymás mellett:
>
> ```python
> words: list[str] = "Ez egy  mondat.".split()
> print(words)        # ['Ez', 'egy', 'mondat.']
> ```
>
> A `join()` ennek a fordítottja: a lista szöveges elemeit egyetlen szöveggé fűzi össze. Szokatlan, hogy az **elválasztó** szövegen kell meghívni, és a lista kerül a zárójelbe:
>
> ```python
> print(", ".join(words))     # Ez, egy, mondat.
> ```
>
> A `join()` csak szövegeket tud összefűzni; számokat tartalmazó listára hibát ad.

**Működés:**

1. Új fájl: `words.py`.
2. Kérd be a mondatot, és bontsd szavakra.
3. Írd ki a szavak számát, majd egymás alá a szavakat a hosszukkal.
4. Fűzd össze a szavakat függőleges vonallal elválasztva, majd kötőjellel elválasztva, csupa nagybetűvel.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Ez egy rövid   mondat.` (három szóközzel) | 4 szó: a többszörös szóköz nem ad üres szót |
| `szia` | 1 szó; az összefűzött sorokban nincs elválasztó |
| csak Entert nyomsz | 0 szó, a két utolsó sor üres |
| Megnézed az utolsó szót | a pont a szóhoz tartozik: a `split()` csak a szóközöknél vág |

**Továbbfejlesztési lehetőségek:**

- Írd ki a mondat első és utolsó szavát. Mi történik üres mondatnál? Kezeld.
- Írd ki a mondatot úgy, hogy a szavak fordított sorrendben állnak.
- Számold meg, hány szó kezdődik nagybetűvel (`isupper()` a szó első karakterén).

---

## 6.6 Adatsor

**Cél:** a program egyetlen sorban kapja meg egy ember adatait pontosvesszővel elválasztva, szétszedi, és a megfelelő típusú változókba teszi őket.

**Minta kimenet:**

```text
Adatsor (név;születési év;lakhely): «Kovács Anna;1994;Vác»
Név: Kovács Anna
Életkor: 32 év
Lakhely: Vác
```

> **Új elem: darabolás elválasztó karakternél**
>
> A `split()` zárójelébe beírhatod, minél vágjon. Az adatfájlokban egy sor több adatot tartalmaz, amelyeket legtöbbször pontosvessző választ el:
>
> ```python
> row: str = "Kovács Anna;1994;Vác"
> data: list[str] = row.strip().split(";")
> print(data)         # ['Kovács Anna', '1994', 'Vác']
> ```
>
> A darabok **mind szövegek**, akkor is, ha számjegyekből állnak. Amivel számolni akarsz, azt át kell alakítani: `int(data[1])`.
>
> Azt, hogy melyik indexen melyik adat áll, a sor leírása mondja meg (itt: 0 a név, 1 a születési év, 2 a lakhely). A darabokat érdemes rögtön beszédes nevű, megfelelő típusú változókba tenni, és a program többi részében már azokat használni.
>
> Ez a néhány sor a 11. fejezetben (fájlkezelés) és a vizsgán is szó szerint így kell majd.

**Működés:**

1. Új fájl: `record.py`. Az aktuális év legyen konstans.
2. Kérd be az adatsort.
3. Vágd le a sor két végéről a szóközöket, majd darabold a pontosvesszőknél.
4. A három darabot tedd egy-egy változóba; a születési évet alakítsd egész számmá.
5. Írd ki a nevet, a kiszámolt életkort és a lakhelyet.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Kovács Anna;1994;Vác` | a név egyben marad (a szóköznél nincs vágás), 32 év, Vác |
| `Nagy Béla; 2001 ;Győr` | 25 év: az `int()` nem akad fenn az évszám körüli szóközökön |
| `Kovács Anna;1994` | `IndexError`: nincs harmadik darab |
| `Kovács Anna,1994,Vác` (vesszővel) | `IndexError`: pontosvessző híján az egész sor egyetlen darab |
| `Kovács Anna;kilencvennégy;Vác` | `ValueError`: a második darab nem alakítható számmá |

**Továbbfejlesztési lehetőségek:**

- Darabolás után ellenőrizd a darabok számát. Ha nem három, a program hibaüzenetet írjon ki, és ne próbálja feldolgozni a sort.
- A sor végére kerüljön egy negyedik adat, a testmagasság centiméterben (valós szám is lehet). Írd ki méterben, két tizedesjegyre.
- A név is legyen szétszedve vezeték- és keresztnévre (szóköznél darabolva), és a program a keresztnevén köszöntse az illetőt.

---

## 6.7 Lottósorsolás

**Cél:** a program kisorsolja az ötöslottó nyerőszámait: öt **különböző** számot 1 és 90 között, és emelkedő sorrendben is kiírja őket.

**Minta kimenet:**

```text
A húzás sorrendjében: [18, 73, 9, 33, 16]
Emelkedő sorrendben:  [9, 16, 18, 33, 73]
```

> **Új elem: ismétlődés kizárása**
>
> A `randint()` nem emlékszik a korábbi értékeire, ugyanazt a számot többször is kiadhatja. Az `in` és a `not in` operátor a listán is működik, így minden új számról megnézheted, szerepel-e már:
>
> ```python
> while len(numbers) < COUNT:
>     number: int = randint(1, MAX_NUMBER)
>     if number not in numbers:
>         numbers.append(number)
> ```
>
> Itt `for` helyett `while` kell: nem tudni előre, hány sorsolás lesz, hiszen az ismétlődő számot el kell dobni. A ciklus addig fut, amíg a lista el nem éri a kívánt hosszt.

**Működés:**

1. Új fájl: `lottery.py`. A húzott számok darabszáma és a legnagyobb húzható szám legyen konstans.
2. Az üres listát a fenti ciklussal töltsd fel.
3. Írd ki a listát a húzás sorrendjében, majd rendezd, és írd ki újra.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod többször | mindig öt szám, mind 1 és 90 közötti, nincs köztük két egyforma |
| A legnagyobb számot ideiglenesen 5-re írod | az öt szám mindig az 1, 2, 3, 4, 5, változó sorrendben: az ismétlődés kizárása működik |
| A legnagyobb számot 4-re írod | végtelen ciklus: öt különböző számot nem lehet négyből húzni; állítsd le, és írd vissza |
| A darabszámot 6-ra, a legnagyobb számot 45-re írod | hatoslottó, más módosítás nélkül |

**Továbbfejlesztési lehetőségek:**

- A számokat a szögletes zárójelek nélkül, szóközzel elválasztva írd ki.
- A sorsolás előtt kérd be a játékos öt tippjét egy másik listába, és a végén írd ki, hány találata van.
- A tippeknél se lehessen ugyanazt a számot kétszer megadni, és csak 1 és 90 közötti számot fogadjon el a program.

---

## 6.8 Közös barátok

**Cél:** adott két baráti kör névsora. A program megkeresi, kik szerepelnek mindkettőben.

**Minta kimenet:**

```text
Közös barátok száma: 2
- Bence
- Emese
```

> **Új elem: új lista készítése válogatással**
>
> Az 5.5 feladat a feltételnek megfelelő számokat rögtön kiírta. Ha az eredményre később is szükség van (meg kell számolni, rendezni kell, tovább kell szűrni), a megfelelő elemeket egy **új listába** gyűjtöd:
>
> ```python
> common: list[str] = []
> for friend in my_friends:
>     if friend in your_friends:
>         common.append(friend)
> ```
>
> A minta három lépése mindig ugyanaz: üres eredménylista; a forráslista bejárása; ha az elem megfelel a feltételnek, bekerül az eredménybe. A 08. fejezetben ez lesz a **kiválogatás** tétele.

**Működés:**

1. Új fájl: `common_friends.py`.
2. Vedd fel a két névsort a programban: `Anna, Bence, Csilla, Dénes, Emese`, illetve `Bence, Emese, Ferenc, Gizi`.
3. Gyűjtsd új listába azokat, akik az első listáról a másodikon is szerepelnek.
4. Ha az eredménylista üres, írd ki, hogy nincs közös barát. Különben írd ki a közös barátok számát és a nevüket.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod a megadott listákkal | 2 közös barát: Bence és Emese |
| A második listát erre cseréled: `Ferenc, Gizi` | `Nincs közös barátotok.` |
| A második listába beírod az első összes nevét | 5 közös barát, az első lista sorrendjében |
| A második listában `bence` kisbetűvel áll | Bence nem számít közösnek: a szövegek összehasonlítása betűre pontos |

**Továbbfejlesztési lehetőségek:**

- Írd ki azokat is, akik csak az első listán szerepelnek.
- Készíts egyesített névsort, amelyben mindenki egyszer szerepel, ábécérendben.
- A két névsort a program kérje be egy-egy sorban, vesszővel elválasztva (`split(",")`), és minden névről vágja le a szóközöket.

*Pythonosabban: kiegészítők, D.8 (halmaz: `set`).*

---

## 6.9 Kutyanév-sorsoló

**Cél:** a program egy névlistából véletlenül ajánl kutyanevet, és addig ajánl újat, amíg valamelyik meg nem tetszik.

**Minta kimenet:**

```text
Javaslat: Füles
Tetszik (i/n)? «n»
Javaslat: Mázli
Tetszik (i/n)? «N»
Javaslat: Morzsi
Tetszik (i/n)? «i»
Akkor a kutyád neve: Morzsi
```

> **Új elem: `choice()`**
>
> A `random` modul `choice()` függvénye egy lista **véletlenül kiválasztott elemét** adja vissza:
>
> ```python
> from random import choice
>
> name: str = choice(DOG_NAMES)
> ```
>
> Ugyanezt a `randint()` függvénnyel is megírhatnád: sorsolsz egy indexet 0 és a lista hossza mínusz 1 között, és az annyiadik elemet veszed. A `choice()` rövidebb, és nem lehet benne elrontani a határt.

**Működés:**

1. Új fájl: `name_picker.py`. A nevek konstans listában legyenek: `Bodri, Morzsi, Vacak, Füles, Mázli, Bundás, Zsömi, Pötyi`.
2. A `name` változó üres szöveggel, a válasz `"n"` értékkel induljon, így a ciklus biztosan elindul.
3. Amíg a válasz nem `i`: sorsolj nevet, írd ki, és kérdezd meg, tetszik-e.
4. A ciklus után írd ki a kiválasztott nevet.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az első javaslatra `i` a válaszod | egyetlen javaslat, és az lesz a név |
| Többször `n`, majd `i` | a végső név mindig az utoljára ajánlott |
| Sokszor egymás után `n` | minden javaslat szerepel a listában; ugyanaz a név többször is előjöhet, akár kétszer egymás után |
| A listát egyetlen névre szűkíted | mindig ugyanazt ajánlja |

**Továbbfejlesztési lehetőségek:**

- Ugyanazt a nevet a program ne ajánlja kétszer: az elutasított nevet vegye ki a listából (`remove()`, lásd a következő feladatot). Mi történjen, ha elfogytak a nevek?
- A program kérdezze meg, kan vagy szuka a kutya, és két külön listából ajánljon.
- Írd meg a sorsolást `randint()` és indexelés segítségével is.

---

## 6.10 Teendőlista

**Cél:** a fejezet záró feladata. A program menüből vezérelhető teendőlista: lehet új teendőt felvenni a lista végére, sürgőset az elejére, és törölni azt, ami elkészült.

**Minta kimenet:**

```text
Nincs teendőd.
1 = új teendő, 2 = sürgős teendő, 3 = elkészült, 0 = kilépés
Választás: «1»
Új teendő: «számla befizetése»

1. számla befizetése
1 = új teendő, 2 = sürgős teendő, 3 = elkészült, 0 = kilépés
Választás: «1»
Új teendő: «bevásárlás»

1. számla befizetése
2. bevásárlás
1 = új teendő, 2 = sürgős teendő, 3 = elkészült, 0 = kilépés
Választás: «2»
Sürgős teendő: «gyógyszer kiváltása»

1. gyógyszer kiváltása
2. számla befizetése
3. bevásárlás
1 = új teendő, 2 = sürgős teendő, 3 = elkészült, 0 = kilépés
Választás: «3»
Melyik készült el? «bevásárlás»

1. gyógyszer kiváltása
2. számla befizetése
1 = új teendő, 2 = sürgős teendő, 3 = elkészült, 0 = kilépés
Választás: «0»
Viszlát!
```

> **Új elem: `insert()` és `remove()`**
>
> Az `append()` mindig a lista végére tesz. Az `insert()` a megadott **indexre** szúr be, a mögötte állók eggyel hátrébb csúsznak:
>
> ```python
> todos.insert(0, "gyógyszer kiváltása")     # a lista elejére
> ```
>
> A `remove()` a megadott **értékű** elemet törli (ha több ilyen van, az elsőt), a mögötte állók előrébb lépnek. Ha nincs ilyen elem, a program `ValueError` hibával leáll, ezért törlés előtt mindig ellenőrizd az `in` operátorral, hogy megvan-e:
>
> ```python
> if done in todos:
>     todos.remove(done)
> ```

> **Új elem: menü ciklusban**
>
> A menüvel vezérelt program váza mindig ugyanaz: egy ciklus, amely kiírja az állapotot és a lehetőségeket, bekéri a választást, egy `if`–`elif` lánccal végrehajtja, és addig ismétli, amíg a felhasználó a kilépést nem választja. A választást szövegként érdemes kezelni: így a program akkor sem áll le, ha valaki betűt ír be szám helyett.

**Működés:**

1. Új fájl: `todo.py`.
2. A teendők listája üresen, a parancs üres szöveggel indul. A ciklus addig fut, amíg a parancs nem `"0"`.
3. A ciklusmag elején írd ki a teendőket sorszámozva, vagy azt, hogy nincs teendő; utána a menüt, és kérd be a parancsot.
4. Az `1` a lista végére, a `2` az elejére vesz fel egy bekért teendőt.
5. A `3` bekéri az elkészült teendő szövegét. Ha szerepel a listán, törli, különben hibaüzenetet ír ki.
6. Bármi másra, ami nem `0`, a program jelezze, hogy a parancs ismeretlen.
7. A ciklus után köszönj el.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Végigjátszod a minta kimenetet | a lista minden lépés után úgy változik, ahogy a mintában |
| `3`, majd olyan szöveg, amely nincs a listán | `Nincs ilyen teendő.`, a lista változatlan, a program fut tovább |
| `9` vagy `x` a menüben | `Ismeretlen parancs.`, a menü újra megjelenik |
| Kétszer felveszed ugyanazt a teendőt, majd egyszer törlöd | az első előfordulás tűnik el, a második marad |
| Azonnal `0` | a `Nincs teendőd.` és a menü után rögtön `Viszlát!` |

**Továbbfejlesztési lehetőségek:**

- A törléshez ne a szöveget, hanem a teendő **sorszámát** kelljen megadni. Nézz utána a `pop()` metódusnak, és ellenőrizd, hogy a sorszám érvényes-e.
- Új menüpont: a teendők ábécérendbe rendezése.
- Új menüpont: egy teendő szövegének átírása a sorszáma alapján.
- Kilépéskor a program írja ki, hány teendő maradt.

---

## Összefoglalás

- A lista több adatot tárol egyetlen változóban, sorrendben: `names: list[str] = ["Anna", "Bence"]`. Az üres lista: `[]`.
- Ami a szövegnél működött, itt is működik: `len()`, index 0-tól, `-1` az utolsó, bejárás `for` ciklussal, `in` és `not in`. A különbség: a lista eleme felülírható (`names[0] = "Zita"`).
- Az `append()` a lista végére tesz, az `insert(0, …)` az elejére; a `remove()` kiveszi az első ilyen elemet, de előbb nézd meg, benne van-e.
- A `sort()` helyben rendez. A nagybetű megelőzi a kisbetűt, az ékezetes kezdőbetű a végére kerül.
- Előbb eltárolni, utána feldolgozni: a listában megmaradnak az adatok, így többször is bejárhatod őket.
- A `split()` a szöveget darabolja listává (elválasztóval: `split(";")`), a `join()` a listát fűzi szöveggé. A darabok mind szövegek.
- Új lista válogatással: üres lista, bejárás, feltétel, `append()`.
- A `choice()` véletlen elemet ad a listából (`from random import choice`).

A fejezet mintái egy programban:

```python
from random import choice

names: list[str] = ["Lili", "Bence", "Anna"]
names.append("Dóra")                         # a lista végére
names.insert(0, "Máté")                      # a lista elejére
names[1] = "Lilla"                           # elem felülírása
print(len(names), names[0], names[-1])       # 5 Máté Dóra

if "Bence" in names:                         # törlés előtt ellenőrzés
    names.remove("Bence")

names.sort()                                 # rendezés helyben
for i in range(len(names)):                  # bejárás indexszel
    print(f"{i + 1}. {names[i]}")
print(", ".join(names))                      # listából szöveg
print(choice(names))                         # véletlen elem

row: str = "Kovács Anna;1994;Vác\n"
data: list[str] = row.strip().split(";")     # szövegből lista
birth_year: int = int(data[1])               # a darabok szövegek!

short_names: list[str] = []                  # új lista válogatással
for name in names:
    if len(name) <= 4:
        short_names.append(name)
print(short_names)
```

## Mit ír ki?

Előbb írd le papírra, szerinted mi jelenik meg, utána futtasd le.

```python
numbers: list[int] = [4, 8, 15, 16, 23, 42]
print(len(numbers))
print(numbers[0], numbers[-1])
print(numbers[1] + numbers[2])
print(numbers[1:3])

numbers[0] = 0
numbers.append(7)
print(numbers)

names: list[str] = ["Dóra", "Anna", "Csaba"]
names.append("Bence")
names.sort()
print(names)
print("Anna" in names, "anna" in names)
names.insert(1, "Áron")
names.remove("Csaba")
print(names)

parts: list[str] = "alma;körte;szilva".split(";")
print(parts[1])
print(len(parts))
print(", ".join(parts))

evens: list[int] = []
for number in range(1, 10):
    if number % 2 == 0:
        evens.append(number)
print(evens)

total: int = 0
for value in [3, 5, 7]:
    total += value
print(total)
```

## Kapott program: jelentkezés a kirándulásra

A [`class_trip.py`](data/class_trip.py) fájl a jegyzet `data` mappájában van. Másold a `ch06` mappádba, és futtasd le néhányszor, mielőtt bármit átírsz.

```python
# Kapott program a 06. fejezethez: jelentkezés a kirándulásra.
names: list[str] = ["Dóra", "Bence", "Lili", "Máté", "Anna"]

print(f"Jelentkezők száma: {len(names)}")
print("Névsor:", ", ".join(names))

new_name: str = input("Új jelentkező: ").strip()
names.append(new_name)
names.sort()

for i in range(len(names)):
    print(f"{i + 1}. {names[i]}")
```

**Előbb értsd meg:**

1. Mit ír ki a `", ".join(names)` kifejezés? Cseréld ki a sort erre: `print(names)`. Miben más a kimenet?
2. Jelentkezzen `Gergő`, majd egy másik futtatásban `Ádám`. Hányadik lesz a névsorban, és miért (6.3 feladat)?
3. Mi történik, ha olyan valaki jelentkezik, aki már szerepel a listán?

**Módosítsd:**

1. Aki már szerepel a listán, azt a program ne vegye fel újra, hanem írja ki: `Ő már jelentkezett.`
2. Egy név helyett akárhányat lehessen megadni, üres sorig (6.3 feladat).
3. A kiránduláson 7 hely van; ez konstans. Aki ezután jelentkezik, várólistára kerül: ez egy második lista. A program a végén a várólistát is írja ki.
4. A jelentkezés lezárása után a program kérdezze meg, ki mondja le a kirándulást, és törölje a névsorból (6.10 feladat). Ha nincs ilyen nevű jelentkező, közölje; üres sorra ne tegyen semmit.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Gergő`, `Lili`, `Zsófi`, `Ádám`, Enter; lemondja: `Bence` | `Lili` nevére `Ő már jelentkezett.`; `Ádám` várólistára kerül; a névsor: Anna, Dóra, Gergő, Lili, Máté, Zsófi; várólista: Ádám |
| Enter; lemondja: `Peti` | `Nincs ilyen nevű jelentkező.`; a névsor az eredeti öt név |
| Enter, Enter | az eredeti öt név, a várólista üres |
| `Ádám`, `Ádám`, Enter, Enter | a második `Ádám` nevére `Ő már jelentkezett.`; a névsorban egyszer szerepel, a végén |


## Gyakorló feladatok

1. **Évszakok.** Vedd fel listába a négy évszak nevét, és írd ki őket sorszámozva, majd fordított sorrendben is.
2. **Hónap neve.** Kérd be egy hónap sorszámát, és írd ki a nevét. Hibás sorszámra a program hibaüzenetet adjon.
3. **Öt szám.** Kérj be öt egész számot egy listába, majd írd ki őket a bevitel sorrendjében, fordított sorrendben és növekvő sorrendben.
4. **Osztálykirándulás.** Kérd be a jelentkezők nevét üres sorig. Írd ki a létszámot, a névsort ábécérendben, és azt, hány négyfős szobára van szükség.
5. **Hőmérsékletek.** Töltsd fel egy hét (7 nap) hőmérsékleti adatait véletlen egész számokkal −5 és 15 között. Írd ki a listát, a fagyos napok számát, és azt, hogy a hét hányadik napjain fagyott.
6. **Dátum.** Kérj be egy dátumot `2026-12-07` alakban, szedd szét, és írd ki így: `2026. december 7.` A hónap nevét listából vedd.
7. **Monogram.** Kérj be egy teljes nevet (akárhány tagból állhat), és írd ki a monogramját: minden tag első betűje, ponttal. Például: `Kis Nagy Anna` → `K. N. A.`
8. **Bevásárlás két boltban.** Adott két lista: mit lehet kapni az egyik, illetve a másik boltban. Kérd be, mit keresel, és írd ki, melyik boltban kapható: csak az elsőben, csak a másodikban, mindkettőben vagy egyikben sem.
9. **Kártyahúzás.** Egy 32 lapos magyar kártyából (számozd a lapokat 1-től 32-ig) húzz öt különböző lapot, és írd ki őket növekvő sorrendben.
10. **Tombola.** Kérd be a résztvevők nevét üres sorig, majd sorsolj ki közülük három nyertest úgy, hogy egy ember csak egyszer nyerhessen: a kihúzott nevet vedd ki a listából (`remove()`). A 6.7 feladat `not in` módszere itt végtelen ciklus lehet, ha két résztvevőnek ugyanaz a neve. Ha háromnál kevesebb a résztvevő, mindenki nyer.
11. **Jegyek.** Kérj be osztályzatokat 0 végjelig egy listába. Írd ki a jegyek számát, az átlagukat két tizedesjegyre, és azt, hány ötös van köztük.

> **Vizsgaszemmel.** Az alapvizsga harmadik, legtöbb pontot érő részfeladata (18 pont) az elejétől a végéig listával dolgozik.
>
> - A fájl sorait szét kell darabolni (6.6) és listába gyűjteni (6.3).
> - A kérdésekre a lista bejárásával válaszolsz (6.4, 6.8).
> - A második részfeladatban is gyakori a programban megadott lista, amelyből véletlenül kell választani (6.9): 2025-ben például szavak közül.

---

# 07 – Függvények és modulok

| | |
|---|---|
| **Témakör** | saját függvény (`def`); paraméter és argumentum, alapértelmezett érték; visszatérési érték (`return`), `None`; logikai függvény; lokális változó; saját modul (`import`, `from … import`, `as`); kapott program kiegészítése; program felépítése függvényekből |
| **Előfeltétel** | 06. fejezet: lista, `split()`, `choice()`; 05. fejezet: szövegek bejárása, szövegmetódusok; 04. fejezet: `while True` és `break` |
| **Törzsfeladatok** | 7.1, 7.2, 7.3, 7.4, 7.5, 7.6 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |
| **Forrás** | a 7.3 és a 7.4 feladat Molnár Judit Zita feladatai alapján készült |

Függvényeket az első programod óta használsz: a `print()`, az `input()`, a `len()` és a `randint()` mind az. Eddig mások által megírt függvényeket hívtál meg; ebben a fejezetben sajátokat írsz. A **függvény** (function) névvel ellátott programrészlet, amelyet annyiszor hívhatsz meg, ahányszor csak kell. Ettől a program rövidebb lesz, mert semmit nem kell kétszer leírni, és olvashatóbb, mert a részek neve elárulja, mit csinálnak. Aki a függvényt használja, annak nem kell tudnia, hogyan működik belül: elég a neve, a bemenete és az eredménye.

**Olvasnivaló a fejezethez:** [Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions) és [Modules](https://docs.python.org/3/tutorial/modules.html) (a hivatalos Python-oktatóanyagból, angolul).

---

## 7.1 Elválasztó vonal

**Cél:** a program pénztárbizonylatot ír ki, amelyben négyszer szerepel ugyanaz az elválasztó vonal. A vonalat egy saját függvény rajzolja.

**Minta kimenet:**

```text
------------------------
PÉNZTÁRBIZONYLAT
------------------------
kenyér            890 Ft
tej               399 Ft
------------------------
Összesen:        1289 Ft
------------------------
```

> **Új elem: függvény definiálása és hívása**
>
> A függvényt a `def` kulcsszóval **definiálod**: megadod a nevét, és a behúzott blokkban azt, hogy mit csináljon. Ez a **függvény törzse**.
>
> ```python
> def print_line() -> None:
>     print("-" * 24)
>
>
> print_line()
> print("PÉNZTÁRBIZONYLAT")
> print_line()
> ```
>
> A definíció önmagában **semmit nem hajt végre**, csak megtanítja a programnak az új utasítást. A törzs akkor fut le, amikor a függvényt a nevével és a zárójelpárral **meghívod**. A hívás után a program ott folytatódik, ahonnan a hívás történt.
>
> - A definíciónak meg kell előznie az első hívást, ezért a függvények a fájl **elejére** kerülnek, a konstansok után. Alattuk áll a főprogram.
> - A `-> None` a visszatérési érték típusjelölése. A `None` azt jelenti: ez a függvény csak csinál valamit, eredményt nem ad vissza. (Erről a 7.3 feladat szól.)
> - A függvény neve kisbetűs, a szavakat aláhúzás választja el, és **igével kezdődik**, mert a függvény csinál valamit: `print_line`, `read_number`, `calculate_area`.
> - A függvénydefiníció elé és mögé két üres sort szokás tenni.

> **Háttér: az első alprogramok**
>
> Az ötlet majdnem egyidős a számítógéppel. Az 1949-ben elkészült cambridge-i EDSAC gép programozói észrevették, hogy ugyanazokat a részeket újra meg újra megírják. David Wheeler megoldása: a közös részt egyszer kell megírni, a program bárhonnan odaugorhat, a végén pedig visszatér oda, ahonnan jött.
>
> A kész részeket lyukszalagon gyűjtötték. A kész programrészek gyűjteményét ma is könyvtárnak (library) hívjuk: ilyen a Python *standard library*-je is.

**Működés:**

1. Új fájl: `receipt.py`.
2. A fájl elején definiáld a `print_line()` függvényt, amely 24 kötőjelből álló vonalat ír ki.
3. A főprogram írja ki a bizonylatot; ahol vonal kell, a függvényt hívd meg.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet, négy egyforma vonallal |
| A függvényben a kötőjelet egyenlőségjelre cseréled | mind a négy vonal megváltozik, pedig csak egy helyen írtál át valamit |
| A hívásból lehagyod a zárójelpárt (`print_line`) | hibaüzenet nincs, de vonal sem: zárójel nélkül a függvény nem hívódik meg; a VS Code figyelmeztet |
| A definíciót a fájl végére teszed át | `NameError`: az első híváskor a program még nem ismeri a függvényt |
| A főprogramból kitörlöd az összes hívást | a vonalak eltűnnek: a definíció magától nem fut le |

**Továbbfejlesztési lehetőségek:**

- Írj egy `print_header()` függvényt is, amely a vonalat, a címet és még egy vonalat ír ki. Függvény a törzsében másik függvényt is hívhat.
- A vonal hossza legyen konstans, és a függvény ezt használja.

---

## 7.2 Köszöntő

**Cél:** a program különböző embereket köszönt különböző köszönésekkel, és a vonal hosszát, anyagát is meg lehet adni. Mindezt két függvény végzi, amelyek a hívásukkor kapják meg az adatokat.

**Minta kimenet:**

```text
--------------------
Szia, Anna!
Jó reggelt, Bence!
Helló, Csilla!
====================
```

> **Új elem: paraméter és argumentum**
>
> Az előző feladat függvénye mindig ugyanazt csinálta. A zárójelben felsorolt **paramétereken** (parameter) keresztül a függvény adatot kaphat, és ettől függően mást csinálhat:
>
> ```python
> def greet(name: str, greeting: str = "Szia") -> None:
>     print(f"{greeting}, {name}!")
> ```
>
> A paraméter a függvényen belül használható változó; a type hintje kötelező része a jó függvénynek. Az értékét a híváskor átadott **argumentum** (argument) adja:
>
> ```python
> greet("Bence", "Jó reggelt")            # sorrend szerint
> greet(greeting="Helló", name="Csilla")  # név szerint, a sorrend szabad
> greet("Anna")                           # a greeting az alapértelmezett "Szia"
> ```
>
> - Sorrend szerinti átadásnál az első argumentum az első paraméterbe kerül, a második a másodikba.
> - Név szerinti átadásnál te mondod meg, melyik érték melyik paraméteré. Ezt már ismered: a `print("A", end="-")` hívásban az `end` ilyen.
> - Az **alapértelmezett értékkel** (default value) rendelkező paraméter elhagyható a hívásból. Az ilyen paraméterek a felsorolás végén állnak.

**Működés:**

1. Új fájl: `greeting.py`.
2. A `print_line()` függvény két paramétert kap: a vonal hosszát és a karaktert, amelyből a vonal áll. A karakter alapértelmezett értéke a kötőjel.
3. A `greet()` függvény a nevet és a köszönést kapja; a köszönés alapértelmezett értéke `"Szia"`.
4. A főprogram rajzoljon egy 20 hosszú vonalat, köszöntsön három embert háromféle hívással, majd rajzoljon egy vonalat egyenlőségjelekből.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet |
| `greet()` argumentum nélkül | `TypeError`: a `name` paraméternek nincs alapértelmezett értéke, kötelező megadni |
| `greet("Jó reggelt", "Bence")` | `Bence, Jó reggelt!`: a sorrend számít, a program nem tudja, melyik a név |
| `print_line("20")` | a VS Code aláhúzza: a paraméter `int`, szöveget nem fogad el |
| `print_line(5, "=-")` | `=-=-=-=-=-`: a karakter helyén több karakter is állhat |

**Továbbfejlesztési lehetőségek:**

- A `greet()` kapjon egy harmadik paramétert: hányszor ismételje a köszöntést. Az alapértelmezett értéke 1.
- Írj `print_title(title: str)` függvényt, amely a címet pontosan olyan hosszú vonallal húzza alá, amilyen hosszú a cím.

---

## 7.3 Terület és kerület

**Cél:** a program egy téglalap alakú szoba méreteiből kiszámolja, mennyi padlóburkolat és mennyi szegélyléc kell. A két számítást egy-egy függvény végzi, amely az eredményt **visszaadja** a főprogramnak.

**Minta kimenet:**

```text
A szoba szélessége (m): «3.5»
A szoba hossza (m): «4.2»
Padlóburkolat: 14.70 m2
Szegélyléc: 15.40 m
```

> **Új elem: visszatérési érték (`return`)**
>
> Az eddigi függvényeid kiírtak valamit. A legtöbb függvénytől azonban nem kiírást, hanem **eredményt** várunk, amellyel a hívó azt kezd, amit akar: eltárolja, tovább számol vele, vagy kiírja a saját formájában. Az eredményt a `return` utasítás adja vissza:
>
> ```python
> def calculate_area(width: float, length: float) -> float:
>     return width * length
>
>
> area: float = calculate_area(3.5, 4.2)
> ```
>
> A nyíl után most az eredmény típusa áll (`-> float`). A hívás helyére a visszaadott érték kerül, ugyanúgy, ahogy a `len("alma")` helyére a 4.
>
> A `return` egyben **befejezi a függvényt**: ami a törzsben utána következne, már nem fut le.

> **Jó tudni: kiírni vagy visszaadni?**
>
> A `print()` a képernyőre ír, az eredmény a program számára elveszett. A `return` a programnak adja vissza az értéket, a képernyőn semmi nem jelenik meg. Egy számoló függvény **ne írjon ki semmit**: adja vissza az eredményt, és a kiírásról a főprogram döntsön. Így ugyanaz a függvény másik programban, más kiírással is használható.
>
> Annak a függvénynek, amelyben nincs `return`, a visszatérési értéke a `None`: ez a „nincs érték” jele. Ezért írtuk az eddigi függvényekhez: `-> None`.

**Működés:**

1. Új fájl: `room.py`.
2. Írd meg a `calculate_area()` és a `calculate_perimeter()` függvényt: mindkettő a szélességet és a hosszt kapja, és valós számot ad vissza.
3. A főprogram kérje be a két méretet, hívja meg a két függvényt, az eredményeket tegye változóba, és írja ki két tizedesjegyre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `3.5`, `4.2` | 14.70 m2 és 15.40 m |
| `1`, `1` | 1.00 m2 és 4.00 m |
| A területszámító függvényben a `return` szót `print`-re cseréled (zárójelekkel) | a szám formázatlanul megjelenik, a burkolat sorában pedig hiba keletkezik: a függvény `None` értéket adott vissza, azt nem lehet két tizedesjegyre formázni |
| A `return` sor alá, ugyanabba a blokkba beírsz egy `print("kész")` sort | soha nem jelenik meg; a VS Code halványan szedi az elérhetetlen kódot |

**Továbbfejlesztési lehetőségek:**

- Írj `calculate_cost(area: float, price_per_m2: int) -> float` függvényt, és a főprogram számolja ki vele a burkolat árát.
- A burkolatból 10% ráhagyással kell vásárolni. Írj erre is függvényt, amely a szükséges mennyiséget adja vissza.
- Írd át a 2.8 feladatot (testtömegindex) úgy, hogy az indexet függvény számolja.

---

## 7.4 Páros-e?

**Cél:** a program egy `is_even()` függvénnyel dönti el egy bekért számról, hogy páros-e, majd ugyanezzel a függvénnyel kiírja a páros számokat 1 és 20 között.

**Minta kimenet:**

```text
Kérek egy egész számot: «7»
A(z) 7 páratlan.
Páros számok 1 és 20 között:
2 4 6 8 10 12 14 16 18 20
```

> **Új elem: logikai értékkel visszatérő függvény**
>
> A függvény eldöntendő kérdésre is válaszolhat. Ilyenkor `bool` értéket ad vissza, a neve pedig maga a kérdés, `is_` vagy `has_` kezdettel, ahogy a 3.3 feladat logikai változóinál:
>
> ```python
> def is_even(number: int) -> bool:
>     return number % 2 == 0
> ```
>
> A feltétel értéke már maga az igaz vagy a hamis, ezért közvetlenül visszaadható; nem kell elágazást írni köré. A hívás ott áll, ahol eddig a feltétel állt:
>
> ```python
> if is_even(number):
>     print("páros")
> ```
>
> Ezek a vizsgáló függvények teszik igazán olvashatóvá a programot: az `if is_even(number)` sor magyarázat nélkül is érthető. Az `isdigit()` és az `isalpha()` metódus ugyanilyen.

**Működés:**

1. Új fájl: `parity.py`.
2. Írd meg az `is_even()` függvényt.
3. A főprogram kérjen be egy számot, és a függvény eredménye alapján írja ki, páros-e.
4. Ezután egy ciklus menjen végig a számokon 1-től 20-ig, és írja ki azokat, amelyekre a függvény igazat ad.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `7` | páratlan |
| `0`, majd `-4` | mindkettő páros |
| Megnézed a felsorolást | 2-től 20-ig tíz szám |
| A függvényben `== 0` helyett `== 1` áll | a program mindkét része egyszerre romlik el: ugyanazt a függvényt használják |

**Továbbfejlesztési lehetőségek:**

- Írj `is_leap_year(year: int) -> bool` függvényt a 3.7 feladat feltételével, és írd ki vele a szökőéveket 2000 és 2050 között.
- Írj `is_divisible(number: int, divisor: int) -> bool` függvényt, és írd át vele az 5.5 feladatot.
- Írj `is_vowel(char: str) -> bool` függvényt, és használd az 5.9 feladat programjában.

---

## 7.5 Biztonságos bekérés

**Cél:** egyetlen függvény, amely egész számot kér be, és addig ismétli a kérdést, amíg megfelelő választ nem kap. Ha a felhasználó betűt ír, a program többé nem áll le hibával. A főprogram ugyanazt a függvényt két különböző adat bekérésére használja.

**Minta kimenet:**

```text
Életkor: «abc»
Csak számjegyeket írj be.
Életkor: «130»
A szám 0 és 120 közé essen.
Életkor: «32»
Osztályzat: «6»
A szám 1 és 5 közé essen.
Osztályzat: «4»
Életkor: 32 év, osztályzat: 4
```

> **Új elem: újrafelhasználás**
>
> A 4.2 feladat ellenőrző ciklusát minden bekérésnél újra le kellene írni. Függvénybe téve elég egyszer megírni, és a paraméterek döntik el, éppen mit és milyen határok között kér:
>
> ```python
> def read_int(prompt: str, minimum: int, maximum: int) -> int:
>     while True:
>         text: str = input(prompt).strip()
>
>         if not text.isdigit():
>             print("Csak számjegyeket írj be.")
>         elif int(text) < minimum or int(text) > maximum:
>             print(f"A szám {minimum} és {maximum} közé essen.")
>         else:
>             return int(text)
> ```
>
> A bemenetet a függvény előbb szövegként vizsgálja meg, és csak akkor alakítja számmá, ha csupa számjegyből áll. A `return` a ciklus közepéből is kilép: nemcsak a ciklust, az egész függvényt befejezi, ezért itt nincs szükség `break` utasításra.

> **Új elem: lokális változó**
>
> A függvényben létrehozott változó (itt a `text`) és a paraméterek csak a függvényen **belül** léteznek: ezek **lokális változók** (local variable). A főprogram nem látja őket, és a függvény befejeztével megszűnnek. Ezért nem baj, ha két függvényben ugyanolyan nevű változó van: nem zavarják egymást.
>
> A függvény a külvilággal a paraméterein és a visszatérési értékén keresztül érintkezik. A program elején megadott konstansokat a függvények is olvashatják.

> **Jó tudni: az `isdigit()` nem tökéletes szűrő**
>
> Az `isdigit()` néhány különleges karakterre is igazat ad, amelyből az `int()` nem tud számot készíteni. Ilyen a felső indexbe írt kettes: a `"²".isdigit()` értéke `True`, az `int("²")` mégis `ValueError` hibával leáll. Ritka eset, a vizsgán nem kell vele számolnod.
>
> A teljes megoldás a **kivételkezelés** (exception handling): a program megpróbálja az átalakítást, és ha nem sikerül, nem áll le, hanem azt teszi, amit előírsz neki. Ez a `try`–`except` szerkezet: a 14. fejezet mutatja be, ugyanezen a függvényen.

> **Háttér: DRY, vagyis ne ismételd önmagad**
>
> A programozók egyik legismertebb jelszava a **DRY**: *Don't Repeat Yourself*. Andrew Hunt és David Thomas fogalmazta meg *The Pragmatic Programmer* című, 1999-es könyvében.
>
> Miért baj az ismétlés? Ha ugyanaz az ellenőrzés három helyen áll, és változik a szabály, mindhármat át kell írni; amelyik kimarad, abból hiba lesz. A függvény és a konstans ugyanarra való: a szabályt egyszer írod le, és névvel hivatkozol rá.

**Működés:**

1. Új fájl: `safe_input.py`.
2. Írd meg a `read_int()` függvényt a fenti minta szerint.
3. A főprogram kérje be vele az életkort 0 és 120 között, majd egy osztályzatot 1 és 5 között, és írja ki a két adatot.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `abc` | `Csak számjegyeket írj be.`, és a kérdés megismétlődik; a program nem áll le |
| csak Entert nyomsz | ugyanez: az üres szövegre az `isdigit()` hamis |
| `130` az életkorra | `A szám 0 és 120 közé essen.` |
| `-3` | `Csak számjegyeket írj be.`: a mínuszjel nem számjegy, így ez a függvény negatív számot nem tud bekérni |
| `0`, majd `120` | mindkettő elfogadva: a határok érvényesek |
| A főprogram végére beírod: `print(text)` | a VS Code aláhúzza, futtatva `NameError`: a `text` a függvény lokális változója |

**Továbbfejlesztési lehetőségek:**

- Írj `read_yes_no(prompt: str) -> bool` függvényt, amely csak `i` vagy `n` választ fogad el, és igazat ad vissza, ha a válasz `i`.
- Írj `read_text(prompt: str) -> str` függvényt, amely nem fogad el üres választ.
- Tedd alkalmassá a `read_int()` függvényt negatív számok bekérésére is. Ötlet: ha a szöveg mínuszjellel kezdődik, a többi részét vizsgáld.
- Cseréld le a 4.7 feladat (számkitaláló) bekérését erre a függvényre.

*Folytatása: 14.2 (bekérés kivételkezeléssel).*

---

## 7.6 Átváltó modul

**Cél:** a mértékegység-átváltó függvények külön fájlba kerülnek, a főprogram pedig onnan használja őket, ugyanúgy, ahogy a `random` modulból a `randint()` függvényt.

**Minta kimenet:**

```text
Távolság (mérföld): «26.2»
26.2 mérföld = 42.165 km
Hőmérséklet (°C): «20»
20.0 °C = 68.0 °F
```

> **Új elem: saját modul**
>
> Minden `.py` fájl **modul** (module): a benne lévő függvényeket és konstansokat más fájlok is használhatják. A modul neve a fájlnév a kiterjesztés nélkül. Ha a `converter.py` és a `main.py` **ugyanabban a mappában** van, a főprogram háromféleképp hozhatja be a függvényeket:
>
> | Az `import` sor | A hívás alakja | Mikor jó? |
> |---|---|---|
> | `from converter import miles_to_km` | `miles_to_km(26.2)` | ha a modulból néhány függvény kell; a jegyzetben ezt használjuk |
> | `import converter` | `converter.miles_to_km(26.2)` | ha sok minden kell belőle, és látszani kell, honnan való |
> | `import converter as conv` | `conv.miles_to_km(26.2)` | ugyanaz, rövidebb névvel |
>
> A `from … import` sorban több név is felsorolható, vesszővel elválasztva.
>
> Az importáláskor a Python **lefuttatja a modul teljes tartalmát**. Ezért a modulba csak konstansok és függvénydefiníciók kerüljenek, bekérés és kiírás ne: az a főprogram dolga.
>
> A modul neve ne egyezzen a Python saját moduljainak nevével (lásd a 4.4 feladat figyelmeztetését).
>
> Több összetartozó modul egy mappába gyűjtve **csomagot** (package) alkot. A Pythonnal együtt települő modulok és csomagok neve együtt standard library. Mások csomagjait külön telepíteni is lehet, de ehhez a jegyzethez egyre sincs szükség; a kiegészítők D.14 szakasza szól róluk.

**Működés:**

1. Hozz létre egy új mappát `converter` néven, és nyisd meg a VS Code-ban. Ebben lesz mindkét fájl.
2. Új fájl: `converter.py`. Kerüljön bele a `MILE_IN_KM` konstans (1.609344) és négy függvény: `miles_to_km()`, `km_to_miles()`, `celsius_to_fahrenheit()`, `fahrenheit_to_celsius()`. Mindegyik egy valós számot kap, és egy valós számot ad vissza.
3. A hőmérséklet átváltása: °F = °C · 9 / 5 + 32, visszafelé °C = (°F − 32) · 5 / 9.
4. Új fájl: `main.py`. Hozd be a modulból a mérföldet kilométerre és a Celsius-fokot Fahrenheit-fokra váltó függvényt.
5. A főprogram kérjen be egy távolságot és egy hőmérsékletet, és írja ki az átváltott értékeket. Mindig a `main.py` fájlt futtasd.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `26.2`, `20` | 42.165 km és 68.0 °F |
| `0`, `-40` | 0.000 km és −40.0 °F: ez az a hőmérséklet, ahol a két skála megegyezik |
| `0`, `100` | 212.0 °F: a víz forráspontja |
| A `converter.py` fájlt futtatod | semmi nem jelenik meg: a modulban csak definíciók vannak |
| Az `import` sorban elírod a függvény nevét | `ImportError`; a VS Code már futtatás előtt aláhúzza |
| A `main.py` fájlt átmásolod egy másik mappába, és ott futtatod | `ModuleNotFoundError`: a modult a program a saját mappájában keresi |

**Továbbfejlesztési lehetőségek:**

- Írd át a főprogramot az `import converter` alakra.
- Bővítsd a modult hüvelyk és centiméter, font és kilogramm közötti átváltással.
- A főprogram menüből engedje kiválasztani, melyik átváltást kéri a felhasználó, és visszafelé is tudjon váltani.

*Pythonosabban: kiegészítők, D.13 (`main()` függvény, `if __name__ == "__main__":`, docstring).*

---

## 7.7 Hiányzó függvények

**Cél:** ebben a feladatban a főprogramot készen kapod, és nem változtathatsz rajta. A te dolgod megírni a hozzá tartozó modult. A vizsgán és a munkahelyen is gyakori helyzet: valaki más kódjához kell illeszkedned.

**A kapott főprogram** (`main.py`):

```python
from text_tools import count_char, initials, is_palindrome, reverse

text: str = input("Írj be egy szöveget: ")

print(f"Visszafelé: {reverse(text)}")
print(f"Szóközök száma: {count_char(text, ' ')}")

if is_palindrome(text):
    print("Visszafelé olvasva is ugyanaz.")
else:
    print("Visszafelé olvasva más.")

name: str = input("Teljes név: ")
print(f"Monogram: {initials(name)}")
```

**Minta kimenet:**

```text
Írj be egy szöveget: «Indul a görög aludni»
Visszafelé: indula görög a ludnI
Szóközök száma: 3
Visszafelé olvasva is ugyanaz.
Teljes név: «kis nagy anna»
Monogram: K. N. A.
```

> **Új elem: a hívásból kiolvasni a függvényt**
>
> A főprogramból minden kiderül, amit a hiányzó függvényekről tudni kell. Az `import` sor megadja a modul és a függvények **nevét**. A hívások megmutatják, **hány és milyen típusú argumentumot** kapnak. Abból pedig, hogy a főprogram mit kezd az eredménnyel, látszik a **visszatérési érték típusa**: amit `if` vizsgál, az `bool`; amit f-string ír ki szövegként, az `str`.
>
> | Függvény | Paraméterek | Visszaad | Mit csinál? |
> |---|---|---|---|
> | `reverse` | `text: str` | `str` | a szöveget visszafelé |
> | `count_char` | `text: str`, `char: str` | `int` | hányszor szerepel a karakter a szövegben |
> | `is_palindrome` | `text: str` | `bool` | igaz, ha a szöveg visszafelé olvasva ugyanaz; a szóköz és a kis- vagy nagybetű nem számít |
> | `initials` | `full_name: str` | `str` | a név tagjainak nagy kezdőbetűi, ponttal és szóközzel elválasztva |
>
> Mielőtt egy függvény törzsét megírnád, mindig írd le az első sorát a típusokkal: ez a függvény **szignatúrája** (signature), a megállapodás a függvény írója és használója között.

**Működés:**

1. Hozz létre egy `text_tools` nevű mappát, benne a `main.py` fájlt a fenti tartalommal.
2. Új fájl ugyanott: `text_tools.py`. Írd le a négy függvény első sorát a táblázat alapján.
3. Írd meg a törzseket. Az 5.8, az 5.9 és a 6.5 feladat megoldásai segítenek.
4. Az `is_palindrome()` használja fel a `reverse()` függvényt: ami egyszer megvan, azt ne írd meg újra.
5. Az `initials()` bontsa szavakra a nevet, és minden szó első betűjét fűzze nagybetűvel az eredményhez.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Indul a görög aludni`, `kis nagy anna` | a minta kimenet |
| `Python`, `Boglárka` | `nohtyP`, 0 szóköz, visszafelé más; monogram: `B.` |
| Mindkét kérdésre csak Entert nyomsz | a program nem áll le; a monogram üres |
| A névben több szóköz áll a tagok között | a monogram ugyanaz |
| Megnézed a `main.py` fájlt | egyetlen karaktert sem változtattál rajta |

**Továbbfejlesztési lehetőségek:**

- Bővítsd a modult egy `count_vowels(text: str) -> int` függvénnyel, és egészítsd ki a főprogramot, hogy használja.
- Cserélj modult a padtársaddal: a te főprogramodnak az ő moduljával is működnie kell, ha mindketten betartottátok a táblázatot.

---

## 7.8 Akasztófa

**Cél:** a fejezet záró feladata. A gép véletlenül választ egy szót, a játékos betűnként találgat. Minden kör előtt látszik a feladvány (a még ki nem talált betűk helyén aláhúzás) és a hibák száma. A játékos nyer, ha a hatodik hiba előtt kitalálja a szót.

**Minta kimenet:**

```text
Feladvány: _____
Hibák: 0 / 6
Tipp (egy betű): «o»

Feladvány: _o___
Hibák: 0 / 6
Tipp (egy betű): «x»
Ez a betű nincs benne.

Feladvány: _o___
Hibák: 1 / 6
Tipp (egy betű): «o»
Ezt a betűt már tippelted.
Tipp (egy betű): «12»
Egyetlen betűt írj be.
Tipp (egy betű): «v»

Feladvány: vo___
Hibák: 1 / 6
Tipp (egy betű): «n»

Feladvány: von__
Hibák: 1 / 6
Tipp (egy betű): «A»

Feladvány: vona_
Hibák: 1 / 6
Tipp (egy betű): «t»

NYERTÉL! A szó: vonat
```

> **Új elem: program függvényekből**
>
> Ez a program már túl hosszú ahhoz, hogy egyben megírd. Bontsd **részfeladatokra**, és mindegyikre írj függvényt. Mindegyik külön megírható és külön kipróbálható, a játék váza pedig néhány sorban áttekinthető lesz.
>
> | Függvény | Paraméterek | Visszaad | Mit csinál? |
> |---|---|---|---|
> | `mask_word` | `word: str`, `guessed: list[str]` | `str` | a szó, amelyben a még nem tippelt betűk helyén `_` áll |
> | `read_letter` | `guessed: list[str]` | `str` | bekér egy tippet, és addig ismétli, amíg az egyetlen, eddig nem tippelt betű nem lesz; kisbetűssé alakítva adja vissza |
> | `play` | nincs | `None` | egy teljes játék |
>
> Látod, hogy lista is lehet paraméter. A tervezés menete mindig ez: előbb a táblázat (mit, miből, mivé), utána a legegyszerűbb függvény törzse, a kipróbálása, és csak a végén a többit összefogó függvény.

> **Jó tudni: a paraméterként kapott lista nem másolat**
>
> Ha a függvényben egy paraméternek új értéket adsz, a hívó változója nem változik meg. A lista **elemeinek** módosítása más: a függvény ugyanazt a listát kapja meg, amelyet a hívó átadott, nem egy másolatát. Amit a függvény beletesz vagy kivesz belőle, az a hívónál is látszik:
>
> ```python
> def add_guess(guessed: list[str], letter: str) -> None:
>     guessed.append(letter)
>
>
> letters: list[str] = ["o"]
> add_guess(letters, "t")
> print(letters)      # ['o', 't']
> ```
>
> Ezt ki lehet használni, de könnyű meglepődni rajta. Ebben a jegyzetben a függvények a kapott listát csak olvassák; ha új lista kell, a függvény újat készít, és azt adja vissza (8.8 feladat).

**Működés:**

1. Új fájl: `hangman.py`. A szavak konstans listában legyenek (legalább tíz szó), a megengedett hibák száma (6) szintén konstans.
2. `mask_word()`: járd be a szót; ha a betű szerepel a tippek között, a betűt, különben aláhúzást fűzz az eredményhez. Próbáld ki külön: a `print(mask_word("vonat", ["o", "t"]))` sor eredménye `_o__t`.
3. `read_letter()`: a 7.5 feladat mintájára. Hibás a tipp, ha nem pontosan egy karakter, ha nem betű, vagy ha már szerepelt.
4. `play()`: sorsolj szót; a tippek listája üres, a hibák száma 0. A ciklus addig fut, amíg a feladványban van még aláhúzás (vagyis a maszkolt szó nem egyezik a szóval) **és** a hibák száma kisebb a megengedettnél.
5. A ciklusmagban írd ki az állást, kérd be a tippet, vedd fel a tippek közé, és ha nincs benne a szóban, növeld a hibák számát.
6. A ciklus után döntsd el, nyert-e a játékos, és mindkét esetben áruld el a szót.
7. A főprogram egyetlen sor: a `play()` hívása.

**Ellenőrizd:**

A 4.7 feladat módszerével dolgozz: fejlesztés közben írasd ki a kisorsolt szót.

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Csupa jó betűt tippelsz | a feladvány lépésenként kitelik, a végén `NYERTÉL!`, 0 hibával |
| Olyan betűt tippelsz, amely többször szerepel a szóban | minden előfordulása megjelenik |
| Hat rossz betűt tippelsz | a hatodik után `VESZTETTÉL!`, és megjelenik a szó |
| Ugyanazt a betűt kétszer tippeled | figyelmeztetés; a hibák száma nem nő |
| `12`, `ab` vagy üres sor a tipp | `Egyetlen betűt írj be.`; a hibák száma nem nő |
| Nagybetűvel tippelsz | ugyanúgy számít, mint a kisbetű |
| Öt hiba után eltalálod az utolsó betűt | nyertél |

**Továbbfejlesztési lehetőségek:**

- A feladvány betűi közé kerüljön szóköz (`_ o _ _ _`), így könnyebb megszámolni őket.
- Minden kör előtt írd ki az eddig tippelt betűket ábécérendben.
- A játék végén a program kérdezze meg, kérsz-e új játékot (a 7.5 feladat `read_yes_no()` függvényével).
- A három függvény kerüljön külön modulba, a főprogram pedig csak importálja és elindítja a játékot.

---

## Összefoglalás

- A `def` definiálja a függvényt; lefutni csak akkor fut le, amikor meghívod. A definíciók a fájl elején állnak, alattuk a főprogram.
- A paraméter a definícióban szereplő név, az argumentum az az érték, amelyet híváskor átadsz. A paraméternek alapértelmezett értéke is lehet (`greeting: str = "Szia"`).
- A `return` visszaadja az eredményt, és befejezi a függvényt. Ha a függvény nem ad vissza semmit, a típusjelölése `-> None`.
- Kiírni vagy visszaadni? A számoló függvény adja vissza az eredményt; hogy mi lesz vele, azt a hívó dönti el.
- A logikai függvény neve kérdés (`is_even`), az eredménye `bool`, és közvetlenül az `if` feltételébe írható.
- A függvényben létrehozott változó és a paraméter lokális: csak a függvényen belül létezik.
- Minden `.py` fájl modul: `from converter import miles_to_km`. A modulba csak konstans és definíció kerüljön.
- A paraméterként kapott lista nem másolat: amit a függvény módosít rajta, az a hívónál is látszik.

A fejezet mintái egy programban:

```python
VAT_PERCENT: int = 27
EXPENSIVE_LIMIT: int = 10000


def gross_price(net: int, vat_percent: int = VAT_PERCENT) -> int:
    vat: float = net * vat_percent / 100     # lokális változó
    return round(net + vat)                  # visszatérési érték


def is_expensive(price: int) -> bool:        # logikai függvény
    return price > EXPENSIVE_LIMIT


def print_price(name: str, net: int) -> None:
    gross: int = gross_price(net)            # függvény hív függvényt
    mark: str = ""
    if is_expensive(gross):
        mark = " (drága)"
    print(f"{name}: {gross} Ft{mark}")


print_price("füzet", 450)                    # argumentumok sorrend szerint
print_price(net=12000, name="táska")         # argumentumok név szerint
print(gross_price(1000, 5))                  # az alapértelmezés felülírva
```

## Mit ír ki?

Előbb írd le papírra, szerinted mi jelenik meg, utána futtasd le.

```python
def double(number: int) -> int:
    return number * 2


def show(text: str, times: int = 2) -> None:
    print(text * times)


def is_long(text: str) -> bool:
    return len(text) > 5


def add_tax(price: int) -> int:
    price = price + 100
    return price


print(double(4))
print(double(double(3)))
show("ha")
show("he", 3)
show(times=1, text="hi")
print(is_long("alma"), is_long("almafa"))

price: int = 500
print(add_tax(price))
print(price)

print(show("x"))
```

## Kapott program: belépőjegyek

A [`ticket_prices.py`](data/ticket_prices.py) fájl a jegyzet `data` mappájában van. Másold a `ch07` mappádba, és futtasd le néhányszor, mielőtt bármit átírsz.

```python
# Kapott program a 07. fejezethez: belépőjegyek ára.
ADULT_PRICE: int = 2400


def ticket_price(age: int) -> int:
    if age < 6:
        return 0
    elif age < 18:
        return ADULT_PRICE // 2
    else:
        return ADULT_PRICE


def print_ticket(name: str, age: int) -> None:
    print(f"{name} ({age} éves): {ticket_price(age)} Ft")


print_ticket("Dóra", 16)
print_ticket("Bence", 34)
print_ticket("Lili", 4)
```

**Előbb értsd meg:**

1. Melyik függvény hívja a másikat? Kövesd végig sorról sorra, mi történik a `print_ticket("Dóra", 16)` hívásnál.
2. Mit ad vissza a `ticket_price()` függvény az 5, a 6, a 17 és a 18 éves látogatóra? Tippelj, utána írasd ki.
3. Mit ír ki a `print(print_ticket("Lili", 4))` sor, és miért két sort (7.3 feladat)?

**Módosítsd:**

1. A 65 éves és idősebb látogatók jegye 1500 Ft. Az ár és a korhatár is konstans.
2. Hétvégén minden fizetős jegy 300 Ft-tal drágább; az ingyenes jegy ingyenes marad. A `ticket_price()` függvény kapjon `is_weekend: bool` paramétert `False` alapértelmezett értékkel, így a meglévő hívások változatlanul működnek (7.2 feladat).
3. Írj `family_total(ages: list[int], is_weekend: bool = False) -> int` függvényt, amely egy család jegyeinek összegét adja vissza. Próbáld ki a `[34, 36, 16, 4]` listával.
4. A `ticket_price()` és a `family_total()` függvény a konstansokkal együtt kerüljön a `tickets.py` modulba; a főprogram importálja őket (7.6 feladat).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `print_ticket("Margit", 70)` | `Margit (70 éves): 1500 Ft` |
| `ticket_price(64)`, `ticket_price(65)` | 2400 és 1500: a 65 éves már kedvezményes |
| `ticket_price(34, True)` | 2700 |
| `ticket_price(4, True)` | 0: az ingyenes jegyre nem kerül felár |
| `family_total([34, 36, 16, 4])` | 6000 |
| `family_total([34, 36, 16, 4], True)` | 6900: három fizetős jegy, háromszor 300 Ft felár |
| A három eredeti `print_ticket()` hívás | ugyanazt írja ki, mint a módosítás előtt |


## Gyakorló feladatok

1. **Keret.** Írj `print_boxed(text: str) -> None` függvényt, amely a szöveget csillagokból álló keretben írja ki. A keret szélessége igazodjon a szöveg hosszához.
2. **A nagyobbik.** Írj `larger(a: int, b: int) -> int` függvényt, amely a két szám közül a nagyobbat adja vissza. Használd fel egy `largest_of_three()` függvényben.
3. **Nagykorú-e?** Írj `is_adult(age: int) -> bool` függvényt, és használd egy programban, amely öt ember életkorát kéri be, és megszámolja a nagykorúakat.
4. **Érdemjegy.** A 3.5 feladat elágazásából készíts `grade_from_points(points: int) -> int` függvényt, és írd ki vele a 0, 10, 20, …, 100 pontos dolgozatok jegyét.
5. **Kockadobás.** Írj `roll_dice(count: int) -> list[int]` függvényt, amely a megadott számú dobás eredményét listában adja vissza. Dobj vele ötször, és írd ki az összeget.
6. **Számlálás.** Írj `count_long_words(sentence: str, min_length: int) -> int` függvényt, amely megszámolja, hány szó legalább adott hosszúságú egy mondatban.
7. **Jelszó.** Az 5.11 feladat alapján írj `is_valid_password(password: str) -> bool` függvényt, és egy főprogramot, amely addig kér jelszót, amíg megfelelőt nem kap.
8. **Menü.** Írj `choose(options: list[str]) -> str` függvényt: sorszámozva kiírja a lehetőségeket, bekéri a választott sorszámot (hibás válasznál újra), és a választott elemet adja vissza.
9. **Saját eszköztár.** Gyűjtsd egy `my_tools.py` modulba a fejezetben megírt, máskor is használható függvényeidet (`read_int`, `print_line`), írd meg hozzájuk a 7.5 feladat végén ajánlott `read_yes_no()` függvényt, és készíts egy rövid programot, amely importálja őket.
10. **Számológép függvényekkel.** A 3.8 feladatot írd át úgy, hogy a négy műveletet egy `calculate(a: float, b: float, operation: str) -> float` függvény végzi. A nullával osztást és az ismeretlen műveleti jelet a főprogram ellenőrizze a hívás előtt: ha a függvény egyik ága sem fut le, `None` lesz az eredmény.

> **Vizsgaszemmel.** A vizsgakövetelmények között szerepel a saját függvény és a modul használata, és kapott program kiegészítése is előfordulhat (7.7).
>
> - A 12. fejezetben és a vizsgafeladatsorok megoldásaiban ([`samples`](samples/README.md) mappa) minden program így épül fel: a három részfeladat egy-egy függvény (`task_1()`, `task_2()`, `task_3()`), és a főprogram csak meghívja őket.
> - A jó sorrend: előbb a függvény első sora a típusokkal, utána a törzse. Minden függvényt próbálj ki, mielőtt a következőbe kezdesz.
> - A 2025-ös második feladat akasztófajáték volt, ahogy a 7.8. Ha megoldottad, próbáld ki a rokonát, az E.14 kódfejtőjét.

---

# 08 – Nevezetes algoritmusok I.: összegzés, átlag, megszámlálás, kiválogatás

| | |
|---|---|
| **Témakör** | az algoritmus fogalma; összegzés; átlag és az üres lista esete; megszámlálás; arány és százalék; kiválogatás új listába; több algoritmus egymás után; párhuzamos listák bejárása indexszel; algoritmus függvényként; nyomkövetés táblázattal |
| **Előfeltétel** | 07. fejezet: függvény, paraméter, `return`, modul; 06. fejezet: lista, bejárás, `append()`; 05. fejezet: `for`, elágazás a ciklusmagban |
| **Törzsfeladatok** | 8.1, 8.2, 8.3, 8.5, 8.7, 8.8 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |
| **Forrás** | a 8.2, 8.4, 8.6 és 8.7 feladat Molnár Judit Zita feladatai alapján készült |

Az **algoritmus** (algorithm) egy feladat megoldásának lépésekre bontott, pontos leírása. Vannak feladatok, amelyek minden programban újra és újra előkerülnek: mennyi az összeg, hány darab felel meg egy feltételnek, melyek azok. Ezek megoldását nem kell minden alkalommal kitalálni: a bevált, névvel ellátott megoldásokat **nevezetes algoritmusoknak** (a magyar szakirodalomban programozási tételeknek) hívjuk.

Négyet közülük már használtál, csak nem nevezted néven (például a 4.5, az 5.5 és a 6.8 feladatban). Ebben a fejezetben rendszerezzük őket. Mind a négy ugyanarra a vázra épül:

1. **kezdőérték** az eredménynek a ciklus előtt;
2. a lista **bejárása**;
3. a ciklusmagban az eredmény **frissítése**, ha kell, feltételhez kötve;
4. a ciklus után az **eredmény** felhasználása.

Az alapvizsga harmadik részfeladata szinte kizárólag ezekből és a következő fejezet algoritmusaiból áll. Az adatok ebben a fejezetben még a programba írt listák; a 11. fejezettől fájlból érkeznek, de az algoritmusok ugyanazok maradnak.

---

## 8.1 Heti lépésszám

**Cél:** adott egy hét napi lépésszámainak listája. A program kiszámolja, hány lépést tettél meg összesen.

**Minta kimenet:**

```text
A héten összesen 66200 lépést tettél meg.
```

> **Új elem: összegzés**
>
> Az összeget egy gyűjtőváltozó tartja, amely **0-ról indul**, és a bejárás során minden elemet hozzáadunk:
>
> ```python
> total: int = 0
> for steps in STEPS:
>     total += steps
> ```
>
> A kezdőérték a ciklus **előtt** áll, az eredményt a ciklus **után** használjuk fel. A két leggyakoribb hiba éppen ez a kettő: ha a kezdőérték a ciklusmagba kerül, minden körben lenullázódik; ha a kiírás kerül a ciklusmagba, a részösszegek is megjelennek.
>
> A gyűjtőváltozó neve ne `sum` legyen: az a Python egyik beépített függvényének a neve, és ha változót nevezel el így, a függvény a programodban elérhetetlenné válik.

> **Új elem: nyomkövetés táblázattal**
>
> Ha nem vagy biztos benne, mit csinál egy ciklus, játszd le papíron: minden kör egy sor, minden változó egy oszlop. Ez a **nyomkövetés** (tracing).
>
> | Kör | `steps` | `total` a kör végén |
> |---|---|---|
> | a ciklus előtt | | 0 |
> | 1. | 8200 | 8200 |
> | 2. | 10450 | 18650 |
> | 3. | 6300 | 24950 |
> | 4. | 12100 | 37050 |
> | 5. | 9800 | 46850 |
> | 6. | 15250 | 62100 |
> | 7. | 4100 | 66200 |
>
> A fejezetvégi „Mit ír ki?” feladatokat is így érdemes megoldani.

> **Háttér: honnan jön az „algoritmus” szó?**
>
> Egy ember nevéből. Muhammad ibn Músza al-Hvárizmi a 9. században élt perzsa matematikus volt. A könyvei lépésről lépésre írták le, hogyan kell egy feladatot kiszámolni, és ezekből ismerte meg Európa a tízes számrendszert a nullával együtt. A nevét latinul *algorismus* alakban írták, ebből lett az algoritmus.
>
> A „programozási tétel” viszont magyar szakszó: a hazai informatikaoktatásban így hívják a gyakori feladattípusok bevált megoldásait. Angolul nincs rá közös név, ott az egyes algoritmusokat a saját nevükön emlegetik.

**Működés:**

1. Új fájl: `steps.py`. A lépésszámok konstans listában legyenek: `8200, 10450, 6300, 12100, 9800, 15250, 4100`.
2. A gyűjtőváltozó induljon 0-ról.
3. Járd be a listát, és minden elemet adj hozzá.
4. A ciklus után írd ki az összeget.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | 66200 |
| A listát erre cseréled: `[100, 200, 300]` | 600: kis, fejben ellenőrizhető adatokkal mindig próbáld ki az algoritmust |
| A listát üresre cseréled (`[]`) | 0, hiba nélkül |
| A `total: int = 0` sort a ciklusmag elejére teszed | 4100: csak az utolsó elem marad |
| A kiírást a ciklusmagba húzod be | hét sor a részösszegekkel, ugyanazok a számok, mint a nyomkövetési táblázatban |

**Továbbfejlesztési lehetőségek:**

- Számold ki a megtett távolságot kilométerben, ha egy lépés átlagosan 70 centiméter.
- Csak a hétköznapok (az első öt elem) lépéseit összegezd. Segít a szeletelés: az 5.8 feladatban tanultak a listára is érvényesek.
- Az adatokat a program kérje be: hét egész számot, egyenként.

*Pythonosabban: kiegészítők, D.5 (`sum()`, `min()`, `max()` és a `key` paraméter).*

---

## 8.2 Dolgozatjegyek

**Cél:** a program kiszámolja egy tanuló dolgozatjegyeinek átlagát. Ha még nincs jegye, ezt közli, és nem próbál osztani.

**Minta kimenet:**

```text
Jegyek száma: 6
Átlag: 3.83
```

> **Új elem: átlag**
>
> Az átlag az összeg és a darabszám hányadosa. Az összeget az összegzés adja, a darabszámot a `len()`:
>
> ```python
> average: float = total / len(grades)
> ```
>
> Az átlag típusa mindig `float`, akkor is, ha egész számokból számolod. Kiíráskor formázd annyi tizedesjegyre, amennyit a feladat kér.

> **Jó tudni: az üres lista**
>
> Üres lista esetén a darabszám 0, és a nullával osztás `ZeroDivisionError` hibával leállítja a programot. Ha nem a te kezedben van, hány adat érkezik (bekérés, fájl, szűrés eredménye), az átlagszámítás **előtt** mindig vizsgáld meg, van-e egyáltalán adat. Ez a határeset a legtöbb kezdő programból kimarad.

**Működés:**

1. Új fájl: `grades.py`. A jegyek listája: `4, 5, 3, 5, 2, 4`. Ez most változó, nem konstans: a naplóba kerülhet új jegy.
2. Ha a lista üres, írd ki: `Még nincs jegyed.`
3. Különben összegezd a jegyeket, számold ki az átlagot, és írd ki a jegyek számát és az átlagot két tizedesjegyre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | 6 jegy, az átlag 3.83 |
| A lista: `[5]` | 1 jegy, az átlag 5.00 |
| A lista: `[]` | `Még nincs jegyed.` |
| A lista üres, és ideiglenesen kiveszed az elágazást | `ZeroDivisionError` |
| A lista: `[2, 3]` | 2.50 |

**Továbbfejlesztési lehetőségek:**

- A jegyeket a program kérje be listába 0 végjelig, utána számoljon. A lista feltöltésének mintája a 6.3 feladat.
- Az átlag alapján írd ki a félévi jegyet is: az átlagot kerekítsd a `round()` függvénnyel. Nézz utána, mit ad a `round(2.5)` és a `round(3.5)`, és miért.
- Súlyozott átlag: a témazáró dolgozat duplán számít. Vegyél fel egy második listát a súlyokkal (1 vagy 2).

---

## 8.3 Fagyos napok

**Cél:** adott egy hét napi középhőmérsékleteinek listája. A program megszámolja, hány napon volt fagypont alatt.

**Minta kimenet:**

```text
A 7 napból 3 napon fagyott.
```

> **Új elem: megszámlálás**
>
> A megszámlálás azt adja meg, **hány elem felel meg egy feltételnek**. A számláló 0-ról indul, és a bejárás során csak akkor nő eggyel, ha az elemre igaz a feltétel:
>
> ```python
> count: int = 0
> for temperature in TEMPERATURES:
>     if temperature < 0:
>         count += 1
> ```
>
> Az összegzéstől két dologban tér el: van benne feltétel, és nem az elemet, hanem mindig 1-et adunk a gyűjtőváltozóhoz. A nyomkövetés:
>
> | Kör | `temperature` | Igaz a feltétel? | `count` a kör végén |
> |---|---|---|---|
> | a ciklus előtt | | | 0 |
> | 1. | 1.5 | nem | 0 |
> | 2. | −2.0 | igen | 1 |
> | 3. | −4.5 | igen | 2 |
> | 4. | 0.0 | nem | 2 |
> | 5. | 3.2 | nem | 2 |
> | 6. | −0.5 | igen | 3 |
> | 7. | 2.8 | nem | 3 |

**Működés:**

1. Új fájl: `frost_days.py`. A hőmérsékletek konstans listában: `1.5, -2.0, -4.5, 0.0, 3.2, -0.5, 2.8`.
2. A számláló induljon 0-ról.
3. Járd be a listát; ha az elem 0-nál kisebb, növeld a számlálót.
4. Írd ki az eredményt a napok számával együtt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | 3 nap; a 0.0 fokos nap nem számít fagyosnak |
| A feltételt `<= 0`-ra írod | 4 nap: a határeset eldöntése a feladat szövegén múlik |
| Minden hőmérsékletet pozitívra írsz | 0 nap |
| A `count += 1` helyére `count += temperature` kerül | az eredmény `-7.0`, és a típusellenőrző is jelez (`float` kerülne `int` változóba): ez már összegzés, nem megszámlálás |

**Továbbfejlesztési lehetőségek:**

- Számold meg azt is, hány napon volt 2 foknál melegebb.
- Számold meg, hány napon volt a hőmérséklet −1 és 1 fok között (a határokat is beleértve).
- Írd ki a fagyos napok átlaghőmérsékletét: ehhez a fagyos napok összege és darabszáma is kell. Mi történik, ha egy fagyos nap sincs?

---

## 8.4 Hatosok aránya

**Cél:** a program hatvanszor dob a kockával, megszámolja a hatosokat, és kiírja, a dobások hány százaléka lett hatos.

**Minta kimenet:**

```text
Dobások száma: 60
Hatosok száma: 10
Hatosok aránya: 16.7%
```

> **Új elem: arány és százalék**
>
> A megszámlálás eredményéből gyakran arányt kell számolni: a megfelelő elemek száma osztva az összes elem számával. Százalékhoz ezt 100-zal szorozzuk:
>
> ```python
> ratio: float = sixes / len(rolls) * 100
> ```
>
> A kiírásban a százalékjel közvetlenül az érték után áll: `{ratio:.1f}%`. Az üres listára itt is vigyázni kell, hiszen a darabszámmal osztunk.

**Működés:**

1. Új fájl: `six_ratio.py`. A dobások száma legyen konstans.
2. Töltsd fel a listát véletlen dobásokkal (6.4 feladat).
3. Számold meg a hatosokat.
4. Számold ki az arányt százalékban, és írd ki a három adatot; az arányt egy tizedesjegyre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod többször | a hatosok száma 10 körül ingadozik, az arány 16,7% körül |
| Fejben ellenőrzöd az egyik futás arányát | 9 hatos esetén 15.0%, 12 esetén 20.0% |
| A dobások számát 6000-re írod | az arány sokkal közelebb marad a 16,7%-hoz: sok kísérletnél a véletlen kiegyenlítődik |
| A dobások számát 1-re írod | az arány 0.0% vagy 100.0% |

**Továbbfejlesztési lehetőségek:**

- Írd ki mind a hat érték darabszámát és arányát. Ehhez a megszámlálást egy külső ciklusba kell tenned, amely 1-től 6-ig megy.
- Számold meg, a dobások hány százaléka páros.
- Érmedobás: tízezer dobásból hány százalék lett fej?

---

## 8.5 Hosszú szavak

**Cél:** a program egy mondatból kigyűjti a legalább hat karakter hosszú szavakat.

**Minta kimenet:**

```text
Írj be egy mondatot: «A programozás türelmet és gyakorlást kíván.»
Szavak száma: 6
Legalább 6 karakteres szavak száma: 4
- programozás
- türelmet
- gyakorlást
- kíván.
```

> **Új elem: kiválogatás**
>
> A kiválogatás **új listába gyűjti** azokat az elemeket, amelyek megfelelnek egy feltételnek. Az eredmény üres listaként indul, és a megfelelő elemek az `append()` metódussal kerülnek bele:
>
> ```python
> long_words: list[str] = []
> for word in words:
>     if len(word) >= MIN_LENGTH:
>         long_words.append(word)
> ```
>
> A megszámlálás testvére: ott számolunk, itt gyűjtünk. Az eredménylista hossza éppen a megszámlálás eredménye, ezért ha a kigyűjtött elemekre is szükség van, külön megszámlálást már nem kell írni. Az eredeti lista közben nem változik.
>
> Ha a feladat csak annyit kér, hogy **írd ki** a megfelelő elemeket, új lista nélkül, a ciklusmagban is kiírhatod őket (5.5 feladat). Listába akkor gyűjts, ha az eredménnyel még dolgod van.

**Működés:**

1. Új fájl: `long_words.py`. A legkisebb szóhossz legyen konstans.
2. Kérd be a mondatot, és bontsd szavakra.
3. Válogasd ki új listába a legalább hat karakteres szavakat.
4. Írd ki a szavak számát, a hosszú szavak számát, majd egymás alá a hosszú szavakat.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta mondata | 6 szóból 4; a `kíván.` a ponttal együtt hat karakter |
| `Ez itt rövid.` | 1 hosszú szó: `rövid.`, szintén a pont miatt |
| `Ma jó nap van` | 0 hosszú szó, a felsorolás üres |
| csak Entert nyomsz | 0 szó, 0 hosszú szó, hiba nélkül |
| A `MIN_LENGTH` értékét 3-ra írod | minden legalább hárombetűs szó megjelenik |

**Továbbfejlesztési lehetőségek:**

- Az írásjelek ne számítsanak bele a szó hosszába: a vizsgálat előtt a `strip(".,!?")` hívással vágd le őket a szó két végéről.
- Válogasd ki a nagybetűvel kezdődő szavakat.
- Válogasd két listába a szavakat: az egyikbe a magánhangzóval, a másikba a mássalhangzóval kezdődők kerüljenek. Ez a **szétválogatás**.

---

## 8.6 Átlag feletti napok

**Cél:** a 8.1 feladat lépésszámaiból a program kiszámolja a napi átlagot, majd megmondja, hány napon teljesítettél az átlag felett, és melyek voltak ezek az értékek.

**Minta kimenet:**

```text
Napi átlag: 9457.1 lépés
Átlag feletti napok száma: 4
Ezeken a napokon: [10450, 12100, 9800, 15250]
```

> **Új elem: több algoritmus egymás után**
>
> Az összetett kérdések egyszerű algoritmusok láncolatára bonthatók: az egyik eredménye a következő bemenete. Itt az átlaghoz **összegzés** kell, és csak utána lehet az átlaghoz hasonlítva **kiválogatni**.
>
> Ilyenkor a listát kétszer járod be, két külön ciklussal. Ne akard egyetlen ciklusba zsúfolni: amíg az első bejárás véget nem ért, az átlagot nem ismered. Egy ciklusnak egy dolga legyen, így a programod olvasható marad, és a részeit külön tudod ellenőrizni.

**Működés:**

1. Új fájl: `above_average.py`. A lista ugyanaz, mint a 8.1 feladatban.
2. Első ciklus: összegzés, utána az átlag kiszámítása.
3. Második ciklus: az átlagnál nagyobb értékek kiválogatása új listába.
4. Írd ki az átlagot egy tizedesjegyre, az átlag feletti napok számát és a kiválogatott értékeket.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | az átlag 9457.1; négy érték nagyobb nála |
| A lista: `[10, 20, 30]` | az átlag 20.0, egyetlen érték van felette: a 20 nem nagyobb önmagánál |
| A lista: `[5, 5, 5]` | az átlag 5.0, felette nincs semmi |
| Megpróbálod a kiválogatást az első ciklusba tenni | nem megy: az átlag ott még nem áll rendelkezésre |

**Továbbfejlesztési lehetőségek:**

- Írd ki azt is, hány nap maradt el az átlagtól legalább 2000 lépéssel.
- A célod napi 10 000 lépés. Hány napon teljesítetted, és átlagosan mennyivel lépted túl ezeken a napokon?
- Számold ki az átlag feletti napok lépésszámainak átlagát is. Ez már három algoritmus egymás után.

*Pythonosabban: kiegészítők, D.4 (listaértelmezés).*

---

## 8.7 Gyorshajtók

**Cél:** egy lakott területen (50 km/h) végzett sebességmérés eredménye két listában áll: az egyikben a rendszámok, a másikban ugyanabban a sorrendben a mért sebességek. A program kiírja a gyorshajtókat a túllépés mértékével, és megszámolja őket.

**Minta kimenet:**

```text
RTX-408: 67 km/h, túllépés: 17 km/h
MKZ-950: 91 km/h, túllépés: 41 km/h
ABCD-012: 53 km/h, túllépés: 3 km/h
6 autóból 3 lépte túl a megengedett sebességet.
```

> **Új elem: párhuzamos listák**
>
> Ha egy dologról több adatot tartunk nyilván, tárolhatjuk őket több listában úgy, hogy az **azonos indexű elemek tartoznak össze**: a `PLATES[2]` rendszámú autó sebessége a `SPEEDS[2]`. Ilyenkor a közvetlen bejárás nem elég, mert az csak az egyik lista elemét adja. Az **indexeken** kell végigmenni, és az index mindkét listából kiveszi az összetartozó adatot:
>
> ```python
> for i in range(len(PLATES)):
>     if SPEEDS[i] > SPEED_LIMIT:
>         print(PLATES[i], SPEEDS[i])
> ```
>
> A párhuzamos listák törékenyek: ha az egyikből kimarad egy elem, vagy csak az egyiket rendezed, az összes adat elcsúszik, és a program hibajelzés nélkül rossz eredményt ad. A 10. fejezetben megtanulod a jobb megoldást: az összetartozó adatok egyetlen objektumba kerülnek.

**Működés:**

1. Új fájl: `speeders.py`. A sebességhatár konstans. A két lista: `AAKB-123, RTX-408, AEFG-771, MKZ-950, ABCD-012, AADR-345`, illetve `48, 67, 50, 91, 53, 44`.
2. Járd be az indexeket. Ha az adott indexű sebesség nagyobb a megengedettnél, írd ki a rendszámot, a sebességet és a túllépést, és növeld a számlálót.
3. A ciklus után írd ki az összesítést.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | három gyorshajtó; az éppen 50-nel haladó autó nincs köztük |
| Összeveted a kimenetet a két listával | minden rendszám mellett a saját sebessége áll |
| A sebességek listájából kitörlöd az utolsó elemet | `IndexError` az utolsó körben: a két lista hossza eltér |
| A sebességek listájából az **első** elemet törlöd ki, és a végére írsz egy újat | a program lefut, de minden autóhoz a szomszédja sebességét rendeli: csendes hiba |

**Továbbfejlesztési lehetőségek:**

- A bírság 15 km/h túllépésig 30 000 Ft, afölött 50 000 Ft. Írd ki a bírságot is, és a végén a kiszabott bírságok összegét.
- Válogasd ki új listába a gyorshajtók rendszámát, és írd ki ábécérendben.
- Számold ki a mért sebességek átlagát, és azt, hány autó haladt az átlagnál gyorsabban.

---

## 8.8 Algoritmus függvényben

**Cél:** az eddigi algoritmusok függvénybe kerülnek, így bármelyik számlistára egyetlen hívással alkalmazhatók. A függvények külön modulban állnak, a főprogram két különböző listán használja őket.

**Minta kimenet:**

```text
Lépések összesen: 66200
Napi átlag: 9457.1
10 000 lépés feletti napok száma: 3
Ezek a napok: [10450, 12100, 15250]
Jegyek átlaga: 3.83
Hármasnál jobb jegyek száma: 4
Üres lista átlaga: 0.0
```

> **Új elem: lista a paraméterben, eredmény a visszatérési értékben**
>
> Az algoritmus akkor lesz újrafelhasználható, ha nem egy bizonyos listával dolgozik, hanem azzal, amelyet **paraméterként kap**, és az eredményt nem kiírja, hanem **visszaadja**:
>
> ```python
> def sum_of(numbers: list[int]) -> int:
>     total: int = 0
>     for number in numbers:
>         total += number
>     return total
> ```
>
> A törzs ugyanaz a három lépés, mint eddig; a negyedik (az eredmény felhasználása) a hívóra marad. A függvény lista típusú eredményt is visszaadhat (`-> list[int]`), és egy függvény hívhat másikat: az átlagot számoló függvény az összegzőt használja.
>
> | Függvény | Paraméterek | Visszaad | Mit csinál? |
> |---|---|---|---|
> | `sum_of` | `numbers: list[int]` | `int` | az elemek összege |
> | `average_of` | `numbers: list[int]` | `float` | az elemek átlaga; üres listára 0.0 |
> | `count_above` | `numbers: list[int]`, `limit: int` | `int` | hány elem nagyobb a határnál |
> | `select_above` | `numbers: list[int]`, `limit: int` | `list[int]` | a határnál nagyobb elemek listája |

**Működés:**

1. Hozz létre egy `list_tools` nevű mappát. Új fájl: `list_tools.py`.
2. Írd meg a négy függvényt a táblázat szerint. Az `average_of()` üres listára azonnal 0.0 értékkel térjen vissza, különben az összeget a `sum_of()` hívásával kapja meg.
3. Új fájl: `main.py`. Hozd be a négy függvényt, és vedd fel a 8.1 feladat lépésszámait és a 8.2 feladat jegyeit.
4. Írd ki a minta kimenet sorait. Minden adat egy függvényhívás eredménye; a főprogramban nincs ciklus.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod a `main.py` fájlt | a minta kimenet; az értékek egyeznek a 8.1, a 8.2 és a 8.6 feladat eredményeivel |
| A `count_above(STEPS, 10000)` értékét összeveted a `select_above(STEPS, 10000)` hosszával | megegyeznek |
| `average_of([])` | 0.0, hiba nélkül |
| A `sum_of()` függvényben elrontod a kezdőértéket (0 helyett 1) | az összeg és **mindkét átlag** is elromlik: az átlag az összegzőre épül |

**Továbbfejlesztési lehetőségek:**

- Írj `count_between(numbers: list[int], low: int, high: int) -> int` függvényt, amely a két határ közé eső elemeket számolja meg.
- Írj `select_even(numbers: list[int]) -> list[int]` függvényt.
- Gondold végig: jó megoldás-e, hogy az üres lista átlaga 0.0? A hívó ebből nem tudja megkülönböztetni az üres listát attól, amelyben csupa nulla áll. Milyen más megoldást választanál?

---

## 8.9 Pénztárnapló

**Cél:** a fejezet záró feladata. Egy kisbolt egy napi vásárlásainak végösszegei egy listában állnak. A program hat kérdésre válaszol, sorszámozva, ahogy a vizsgán szokás.

**Minta kimenet:**

```text
1. A vásárlások száma: 15
2. A napi bevétel: 84740 Ft
3. Az átlagos vásárlás értéke: 5649 Ft
4. Legalább 10000 Ft-os vásárlás: 3 db (20.0%)
5. 1000 Ft alatti vásárlások (5 db): [890, 560, 640, 990, 780]
6. A kis vásárlások összértéke: 3860 Ft
```

> **Új elem: a kérdésből az algoritmus**
>
> A feladat szövege ritkán nevezi meg, melyik algoritmus kell; a **kérdőszó** viszont elárulja:
>
> | A kérdés így szól | Az algoritmus | Az eredmény típusa |
> |---|---|---|
> | Mennyi összesen? Mekkora az összérték? | összegzés | szám |
> | Mennyi átlagosan? | összegzés, majd osztás a darabszámmal | `float` |
> | Hány darab olyan van, amely…? | megszámlálás | `int` |
> | Hány százaléka…? | megszámlálás, majd arány | `float` |
> | Melyek azok, amelyek…? Sorold fel! | kiválogatás | lista |
>
> Minden kérdést **külön** oldj meg, saját ciklussal és saját eredményváltozóval, és rögtön írd is ki a válaszát. Ha az egyik kérdés nem megy, a többire így is megkapod a pontot.

**Működés:**

1. Új fájl: `cash_register.py`. A nagy vásárlás határa (10 000 Ft) és a kis vásárlásé (1000 Ft) konstans. A végösszegek: `2450, 890, 12600, 3990, 560, 7480, 15900, 1290, 640, 4320, 990, 23500, 3150, 780, 6200`.
2. Válaszolj sorban a hat kérdésre: a vásárlások száma; a napi bevétel; az átlagos vásárlás értéke egész forintra; hány vásárlás érte el a nagy vásárlás határát, és ez hány százalék; melyek a kis vásárlások; mennyi a kis vásárlások összértéke.
3. A hatodik kérdéshez használd fel az ötödik eredménylistáját.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet |
| A listát erre cseréled: `[500, 1000, 10000]` | 3 vásárlás, 11500 Ft, átlag 3833 Ft; 1 nagy (33.3%); 1 kicsi: `[500]`, értéke 500 Ft. A két határérték mutatja meg, jó-e a `>=` és a `<` |
| A nagy vásárlás határát 20 000-re írod | 1 db (6.7%) |
| Olyan listát adsz meg, amelyben nincs kis vásárlás | az 5. válaszban üres lista, a 6. válasz 0 Ft |

**Továbbfejlesztési lehetőségek:**

- Írd át a programot a 8.8 feladat moduljának függvényeivel. Melyik kérdéshez kell új függvényt írnod?
- Új kérdés: hány vásárlás értéke esik az átlag fölé?
- Új kérdés: a bolt minden 5000 forint feletti vásárláshoz ajándékot ad. Hány ajándék fogyott, és a vásárlások hány százalékához járt?

---

## Összefoglalás

- Minden algoritmus ugyanarra a vázra épül: kezdőérték a ciklus előtt, a lista bejárása, frissítés a ciklusmagban, az eredmény felhasználása a ciklus után.
- Összegzés: a gyűjtőváltozó 0-ról indul, a ciklusmag hozzáadja az elemet.
- Átlag: az összeg osztva a darabszámmal. Üres listára nincs átlag, ezért előbb a `len()` értékét kell megvizsgálni.
- Megszámlálás: a számláló 0-ról indul, és csak akkor nő, ha a feltétel teljesül.
- Arány százalékban: a megszámolt darab osztva az összes elem számával, szorozva százzal.
- Kiválogatás: üres listából indulunk, és a feltételnek megfelelő elemek `append()` hívással kerülnek bele.
- Párhuzamos listákban ugyanaz az index ugyanahhoz a dologhoz tartozik, ezért indexszel járjuk be őket: `for i in range(len(…)):`.
- Az algoritmus függvénybe tehető: a lista a paraméter, az eredmény a visszatérési érték.
- Ha nem érted, mit csinál egy ciklus, vezess nyomkövetési táblázatot: körönként egy sor, változónként egy oszlop.

A fejezet mintái egy programban:

```python
PASS_LIMIT: int = 40
NAMES: list[str] = ["Dóra", "Bence", "Lili", "Máté", "Anna"]
POINTS: list[int] = [72, 38, 91, 55, 40]


def average_of(numbers: list[int]) -> float:     # algoritmus függvényben
    total: int = 0                               # összegzés
    for number in numbers:
        total += number
    return total / len(numbers)


passed: int = 0                                  # megszámlálás
for point in POINTS:
    if point >= PASS_LIMIT:
        passed += 1

if len(POINTS) == 0:                             # az üres lista esete
    print("Nincs adat.")
else:
    average: float = average_of(POINTS)
    percent: float = passed / len(POINTS) * 100  # arány
    print(f"Átlag: {average:.1f} pont, átment: {percent:.0f}%")

    above: list[str] = []                        # kiválogatás
    for i in range(len(POINTS)):                 # párhuzamos listák
        if POINTS[i] > average:
            above.append(NAMES[i])
    print("Átlag felett:", ", ".join(above))
```

## Mit ír ki?

Előbb készíts nyomkövetési táblázatot papíron, utána futtasd le.

```python
numbers: list[int] = [3, 8, 5, 12, 7]

total: int = 0
for number in numbers:
    total += number
print("A:", total)

count: int = 0
for number in numbers:
    if number > 5:
        count += 1
print("B:", count)

selected: list[int] = []
for number in numbers:
    if number % 2 == 1:
        selected.append(number)
print("C:", selected)

total = 0
for number in numbers:
    if number < 8:
        total += number
print("D:", total)

count = 0
for i in range(len(numbers)):
    if numbers[i] > i * 3:
        count += 1
print("E:", count)

total = 0
for number in numbers:
    total = number
print("F:", total)

print("G:", total / len(numbers))
```

## Kapott program: egy év csapadéka

A [`rainfall.py`](data/rainfall.py) fájl a jegyzet `data` mappájában van. Másold a `ch08` mappádba, és futtasd le néhányszor, mielőtt bármit átírsz.

```python
# Kapott program a 08. fejezethez: egy év csapadéka.
MONTHS: list[str] = [
    "január", "február", "március", "április", "május", "június",
    "július", "augusztus", "szeptember", "október", "november", "december",
]
RAINFALL: list[int] = [32, 28, 35, 47, 68, 71, 54, 49, 43, 39, 52, 41]

total: int = 0
for amount in RAINFALL:
    total += amount
print(f"Éves csapadék: {total} mm")

wet_months: int = 0
for amount in RAINFALL:
    if amount >= 50:
        wet_months += 1
print(f"Csapadékos hónapok száma: {wet_months}")
```

**Előbb értsd meg:**

1. Melyik két algoritmust látod a programban? Mi a kezdőértékük, és mi történik a ciklusmagban?
2. Készíts nyomkövetési táblázatot (8.1 feladat) a megszámlálás első hat lépéséről.
3. A két ciklus ugyanazt a listát járja be. Össze lehetne vonni őket egyetlen ciklusba? Mi szól mellette, és mi ellene?

**Módosítsd:**

1. Az 50 milliméteres határ legyen konstans.
2. Írd ki a havi átlagot egy tizedesjegyre. Gondolj az üres listára is (8.2 feladat).
3. Sorold fel név szerint az átlag feletti hónapokat. A két lista párhuzamos: indexszel járd be őket (8.7 feladat).
4. Száraz az a hónap, amelyben 40 milliméternél kevesebb eső esett; ez a határ is konstans. A hónapok hány százaléka volt száraz (8.4 feladat)?

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | éves csapadék 559 mm, csapadékos hónapok száma 4, havi átlag 46.6 mm |
| Az átlag feletti hónapok | április, május, június, július, augusztus, november |
| A száraz hónapok aránya | 33.3% (12 hónapból 4) |
| A csapadékos határt 60-ra írod | a csapadékos hónapok száma 2 |
| A `RAINFALL` listát kiüríted (`[]`) | éves csapadék 0 mm, 0 csapadékos hónap, utána `Nincs adat.`; a program nem áll le hibával |


## Gyakorló feladatok

Az 1–6. feladat adatai: egy webáruház tíz rendelésének értéke forintban: `12990, 4500, 8900, 25990, 3200, 15400, 7990, 1990, 31500, 9900`.

1. **Forgalom.** Mennyi a tíz rendelés összértéke?
2. **Átlagos kosár.** Mennyi egy rendelés átlagos értéke egész forintra?
3. **Ingyenes szállítás.** A 10 000 Ft feletti rendeléseket ingyen szállítják. Hány ilyen rendelés volt, és ez az összes hány százaléka?
4. **Kis rendelések.** Sorold fel az 5000 Ft alatti rendeléseket, és add meg az összértéküket.
5. **Szállítási díj.** A nem ingyenes szállítás díja 1490 Ft. Mennyi szállítási díjat szedett be az áruház?
6. **Átlag felett.** Hány rendelés értéke nagyobb az átlagnál, és melyek ezek?
7. **Dobókocka.** Dobj százszor, és írd ki, hány dobás volt páros, hány páratlan, és mennyi a dobások átlaga két tizedesjegyre.
8. **Nevek.** Adott egy névsor (legalább nyolc keresztnév a programban). Hány név kezdődik magánhangzóval? Melyek az öt betűnél rövidebbek?
9. **Hőmérsékletek.** Kérd be egy hét napi hőmérsékleteit, majd írd ki az átlagot, a fagyos napok számát és az átlagnál melegebb napok hőmérsékleteit.
10. **Termékek és árak.** Két párhuzamos lista: terméknevek és árak (legalább hat termék). Sorold fel az 1000 Ft-nál olcsóbb termékeket az árukkal, és írd ki a darabszámukat.
11. **Saját függvények.** Írj `count_if_shorter(words: list[str], length: int) -> int` és `select_starting_with(words: list[str], letter: str) -> list[str]` függvényt, és próbáld ki őket a 8. feladat névsorán.

> **Vizsgaszemmel.** A korábbi feladatsorok harmadik részfeladatainak leggyakoribb kérdései: hány adat van a fájlban; mennyi az összeg vagy az átlag; hány elemre igaz valami; melyek azok. Ezt a négyet most már bármilyen számlistán meg tudod oldani.
>
> - A javító nemcsak azt nézi, lefut-e a program, hanem azt is, jó-e az eredmény.
> - Próbáld ki a határeseteket: éppen a határon álló érték, üres eredmény.
> - A kiírás formáját, a tizedesjegyek számát és a mértékegységet mindig a feladatlap mintájából vedd.

---

# 09 – Nevezetes algoritmusok II.: minimum, maximum, eldöntés, keresés

| | |
|---|---|
| **Témakör** | maximum- és minimumkiválasztás: az érték és a hely (index); holtverseny; eldöntés („van-e?”, „mind?”); lineáris keresés és a „nincs ilyen” eset; különböző értékek listája; a beépített megfelelők (`sum()`, `min()`, `max()`, `count()`, `index()`); feltételes szélsőérték két algoritmusból |
| **Előfeltétel** | 08. fejezet: összegzés, megszámlálás, kiválogatás, párhuzamos listák, nyomkövetés; 07. fejezet: függvény, `return` a ciklusból; 06. fejezet: `in`, `not in`, `sort()`, `join()`; 04. fejezet: `break` |
| **Törzsfeladatok** | 9.1, 9.2, 9.3, 9.4, 9.6, 9.7 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |
| **Forrás** | a 9.4–9.6 és a 9.9 feladat, valamint a 8. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Az előző fejezet négy algoritmusa arra felelt, **mennyi** és **melyek**. Ebben a fejezetben négy újabb kérdés következik: **melyik a legnagyobb** vagy a legkisebb, **van-e** olyan, **hol van**, és **hányféle** érték fordul elő. A váz ugyanaz marad (kezdőérték, bejárás, frissítés, eredmény), de a kezdőérték már nem mindig 0: ezen múlik a legtöbb hiba, ezért minden feladatnál külön megnézzük.

A két fejezet nyolc algoritmusával az alapvizsga harmadik részfeladatának minden kérdése megoldható.

**Olvasnivaló a fejezethez:** [Built-in Functions](https://docs.python.org/3/library/functions.html) (a Python beépített függvényeinek hivatalos listája, angolul; a 9.8 feladathoz).

---

## 9.1 A legmelegebb nap

**Cél:** adott egy téli hét napi középhőmérsékleteinek listája. A program megkeresi a legmagasabb értéket.

**Minta kimenet:**

```text
A hét legmelegebb napján -0.4 fok volt.
```

> **Új elem: maximumkiválasztás**
>
> Úgy keressük a legnagyobbat, ahogy egy kupac papírból a legnagyobb számot: az elsőt a kezünkbe vesszük, és sorban összehasonlítjuk a többivel. Ha nagyobbat találunk, azt tartjuk meg.
>
> ```python
> maximum: float = TEMPERATURES[0]
> for temperature in TEMPERATURES:
>     if temperature > maximum:
>         maximum = temperature
> ```
>
> A kezdőérték **a lista első eleme**, nem 0. Ha 0-ról indulnál, és a listában csak negatív számok vannak, egyik sem lenne nagyobb a kezdőértéknél, és a program a 0-t adná eredményül: olyan számot, amely a listában nem is szerepel. Az első elemről viszont biztosan tudod, hogy az adatok közül való.
>
> A változó neve ne `max` legyen: az is egy beépített függvény neve, ahogy a `sum` (8.1 feladat) és a `min`.

> **Jó tudni: az üres lista**
>
> Üres listának nincs első eleme, így legnagyobb eleme sincs: a `TEMPERATURES[0]` kifejezés `IndexError` hibát ad. Ha a lista lehet üres, a maximumkiválasztás előtt ugyanúgy vizsgáld meg, mint az átlagszámítás előtt (8.2 feladat).

**Működés:**

1. Új fájl: `warmest.py`. A hőmérsékletek konstans listában: `-3.5, -1.2, -6.8, -0.4, -2.9, -5.1, -4.0`.
2. A kezdőérték a lista első eleme.
3. Járd be a listát; ha az elem nagyobb az eddigi legnagyobbnál, jegyezd meg.
4. A ciklus után írd ki az eredményt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | -0.4 |
| A kezdőértéket 0-ra írod | 0: hibás eredmény, ilyen hőmérséklet nem volt a héten |
| A listát erre cseréled: `[2.5, 7.1, 3.0]` | 7.1; ezzel a listával a 0-ról induló változat is jót adna, ezért a hiba sokáig rejtve maradhat |
| A lista egyetlen elemből áll: `[4.2]` | 4.2 |
| A lista üres | `IndexError` a kezdőérték soránál |

**Továbbfejlesztési lehetőségek:**

- Keresd meg a leghidegebb nap hőmérsékletét is. Mit kell megváltoztatni a kezdőértéken és a feltételen?
- Írd ki a hét hőingását: a legmagasabb és a legalacsonyabb érték különbségét.
- A ciklus az első elemet önmagával is összehasonlítja. Ez nem hiba, de elkerülhető: járd be a listát a második elemtől (szeleteléssel vagy indexszel).

---

## 9.2 Melyik napon volt?

**Cél:** a program most azt mondja meg, **hányadik** napon volt a legmelegebb, és csak ebből adja meg az értéket.

**Minta kimenet:**

```text
A legmelegebb a hét 4. napja volt.
Ekkor -0.4 fokot mértek.
```

> **Új elem: a legnagyobb elem helye**
>
> A legtöbb kérdés nem a legnagyobb értékre, hanem arra kíváncsi, **kié** vagy **mikori**. Ehhez nem az értéket, hanem a **helyét**, az indexét jegyezzük meg:
>
> ```python
> max_index: int = 0
> for i in range(1, len(TEMPERATURES)):
>     if TEMPERATURES[i] > TEMPERATURES[max_index]:
>         max_index = i
> ```
>
> A kezdőérték most a **0 index**: az első elemet tekintjük az eddigi legnagyobbnak, ezért a bejárás az 1 indextől indul. Az összehasonlítás mindig két **elem** között történik, a megjegyzett adat pedig az **index**.
>
> Ez a változat többet tud az előzőnél: az indexből az érték is megvan (`TEMPERATURES[max_index]`), fordítva viszont nem. Ha nem tudod, melyikre lesz szükség, ezt írd meg.
>
> | Kör | `i` | `TEMPERATURES[i]` | Nagyobb az eddigi legnagyobbnál? | `max_index` a kör végén |
> |---|---|---|---|---|
> | a ciklus előtt | | | | 0 |
> | 1. | 1 | −1.2 | igen (−3.5-nél) | 1 |
> | 2. | 2 | −6.8 | nem | 1 |
> | 3. | 3 | −0.4 | igen (−1.2-nél) | 3 |
> | 4. | 4 | −2.9 | nem | 3 |
> | 5. | 5 | −5.1 | nem | 3 |
> | 6. | 6 | −4.0 | nem | 3 |

> **Jó tudni: holtverseny**
>
> Ha a legnagyobb érték többször is előfordul, a `>` jellel az **első** előfordulás helyét kapod, mert az egyenlő érték már nem váltja le. A `>=` jellel az **utolsóét**. Hogy melyik kell, azt a feladat szövege dönti el; ha nem mond róla semmit, az első a szokásos.

**Működés:**

1. Új fájl: `warmest_day.py`. A lista ugyanaz, mint a 9.1 feladatban.
2. Az index kezdőértéke 0; a bejárás az 1 indextől megy a lista végéig.
3. Ha az aktuális elem nagyobb, mint a megjegyzett indexű elem, jegyezd meg az új indexet.
4. Írd ki a nap sorszámát (az index 0-tól, a napok 1-től számozódnak) és a hőmérsékletet.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a 4. nap, -0.4 fok |
| A lista: `[2.5, 7.1, 3.0, 7.1, 1.2]` | a 2. nap: az első a két egyforma közül |
| Ugyanezzel a listával a feltételben `>=` áll | a 4. nap: az utolsó |
| A legnagyobb értéket a lista elejére teszed | az 1. nap: a kezdőérték marad, a feltétel egyszer sem teljesül |
| A kiírásból kihagyod a `+ 1` részt | a 3. nap jelenik meg: a hiba a kiírásban van, nem az algoritmusban |

**Továbbfejlesztési lehetőségek:**

- Vedd fel a napok nevét a 6.2 feladat listájával, és a sorszám helyett a nap nevét írd ki. Ez már két párhuzamos lista.
- Keresd meg a leghidegebb nap helyét is.
- Írd ki, hány fokkal volt melegebb a legmelegebb nap az előző napnál. Mire kell figyelned, ha a legmelegebb éppen az első nap?

---

## 9.3 A legolcsóbb termék

**Cél:** egy bolt termékei és áraik két párhuzamos listában állnak. A program megnevezi a legolcsóbb és a legdrágább terméket, és kiírja az árkülönbséget.

**Minta kimenet:**

```text
A legolcsóbb: tej (449 Ft)
A legdrágább: kávé (2490 Ft)
A kettő közötti különbség: 2041 Ft
```

> **Új elem: minimumkiválasztás párhuzamos listákon**
>
> A minimumkiválasztás a maximum tükörképe: csak a relációs jel fordul meg.
>
> ```python
> min_index: int = 0
> for i in range(1, len(PRICES)):
>     if PRICES[i] < PRICES[min_index]:
>         min_index = i
> ```
>
> A szélsőértéket az **árak** listájában keressük, de a kérdés a **termék nevére** vonatkozik. Itt térül meg, hogy az indexet jegyeztük meg: ugyanaz az index a másik listából kiveszi az összetartozó adatot (`PRODUCTS[min_index]`), ahogy a 8.7 feladatban.
>
> A legolcsóbbat és a legdrágábbat két külön ciklus keresse: egy ciklusnak egy dolga legyen (8.6 feladat).

**Működés:**

1. Új fájl: `cheapest.py`. A két lista: `kenyér, tej, vaj, sajt, tojás, kávé, alma`, illetve `890, 449, 1290, 2190, 990, 2490, 599`.
2. Első ciklus: a legkisebb ár indexe.
3. Második ciklus: a legnagyobb ár indexe.
4. Írd ki a két terméket az árával, majd a két ár különbségét.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | tej (449 Ft), kávé (2490 Ft), a különbség 2041 Ft |
| Az alma árát is 449-re írod | a legolcsóbb továbbra is a tej: holtversenynél az első |
| A minimum feltételében véletlenül `>` marad | mindkét sorban a kávé áll, a különbség 0 Ft |
| A kiírásban `PRODUCTS[PRICES[min_index]]` szerepel | `IndexError`: az árat használtad indexnek |
| Minden ár egyforma | mindkét sorban az első termék, a különbség 0 Ft |

**Továbbfejlesztési lehetőségek:**

- Írd ki, hányszor annyiba kerül a legdrágább termék, mint a legolcsóbb, egy tizedesjegyre.
- A program kérjen be egy összeget, és írja ki a legdrágább terméket, amely még kijön belőle. Ha semmi sem jön ki, ezt közölje.
- Keresd meg a leghosszabb nevű terméket. Itt az összehasonlítás a nevek hosszára vonatkozik.

---

## 9.4 Volt-e ötös?

**Cél:** a program eldönti, volt-e ötös a dolgozatjegyek között.

**Minta kimenet:**

```text
Volt ötös dolgozat.
```

> **Új elem: eldöntés**
>
> Az eldöntés eredménye nem szám és nem lista, hanem **igen vagy nem**: van-e a listában legalább egy elem, amely megfelel a feltételnek. Az eredményt `bool` változó tartja, amely **hamisról indul** (még nem találtunk ilyet), és az első találatnál igazra vált:
>
> ```python
> has_five: bool = False
> for grade in grades:
>     if grade == 5:
>         has_five = True
>         break
> ```
>
> A `break` (4.8 feladat) itt nem a helyességhez kell, hanem a takarékossághoz: egyetlen találat eldönti a kérdést, a többi elemet fölösleges megnézni.
>
> A leggyakoribb hiba az `else` ág, amely a változót hamisra állítja vissza. Így mindig az **utolsó** megvizsgált elem dönt, a korábbi találat elvész. A változó csak egy irányba változhat: hamisról igazra.

**Működés:**

1. Új fájl: `any_five.py`. A jegyek listája: `4, 3, 5, 2, 5, 4`.
2. A logikai változó induljon hamisról.
3. Járd be a listát; az első ötösnél állítsd igazra, és lépj ki a ciklusból.
4. A ciklus után a változó alapján írd ki a választ.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | `Volt ötös dolgozat.` |
| A lista: `[4, 3, 2]` | `Nem volt ötös dolgozat.` |
| A lista üres | `Nem volt ötös dolgozat.`, hiba nélkül |
| Kiveszed a `break` sort | ugyanaz az eredmény, csak a ciklus végigmegy |
| Az eredeti listával `else:` ágat írsz az `if` mellé, benne `has_five = False`, és a `break` sincs ott | `Nem volt ötös dolgozat.`: az utolsó jegy (4) felülírta a találatot |

**Továbbfejlesztési lehetőségek:**

- Döntsd el azt is, volt-e elégtelen.
- A keresett jegyet a program kérje be.
- Döntsd el, volt-e két egymást követő ötös. Ehhez indexszel járd be a listát, és a szomszédos elemeket hasonlítsd össze; vigyázz, hogy az index ne fusson túl a lista végén.

*Pythonosabban: kiegészítők, D.6 (`any()`, `all()`).*

---

## 9.5 Mindenki átment?

**Cél:** a program két csoport vizsgapontszámairól dönti el, hogy mindenki elérte-e a 40 pontos határt. Az eldöntést függvény végzi.

**Minta kimenet:**

```text
A csoport: mindenki átment.
B csoport: volt, aki nem ment át.
```

> **Új elem: „mind” típusú eldöntés**
>
> Azt, hogy **minden** elemre igaz valami, úgy lehet eldönteni, hogy **ellenpéldát** keresünk: ha találunk egyetlen elemet, amelyre nem igaz, a válasz nem; ha a lista végére értünk, és nem volt ilyen, a válasz igen.
>
> Függvényben az eldöntés különösen rövid, mert a `return` a ciklusból is azonnal kilép (7.5 feladat):
>
> ```python
> def has_everyone_passed(points: list[int]) -> bool:
>     for point in points:
>         if point < PASS_LIMIT:
>             return False
>     return True
> ```
>
> A `return True` a ciklus **után** áll, a cikluséval egy szinten: csak akkor fut le, ha a bejárás ellenpélda nélkül véget ért. Ha a ciklusmagba kerülne `else` ágként, a függvény már az első elem után visszatérne, és a többit meg sem nézné.

**Működés:**

1. Új fájl: `all_passed.py`. A határ konstans.
2. Írd meg a `has_everyone_passed()` függvényt.
3. Írj `print_result(group: str, points: list[int]) -> None` függvényt, amely a csoport nevével együtt kiírja az eredményt.
4. A két csoport pontszámai: `62, 48, 91, 40, 75, 55`, illetve `58, 39, 84, 66, 71`. Hívd meg a kiíró függvényt mindkettőre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | az A csoportban mindenki átment (a 40 pont éppen elég), a B csoportban nem (39 pont) |
| A határt 41-re írod | egyik csoportban sem ment át mindenki |
| A B csoportban a 39-et 40-re javítod | mindkét csoportban mindenki átment |
| Üres listát adsz át | mindenki átment: ellenpélda nincs. Gondold végig, ezt várnád-e |
| A `return True` sort `else:` ágként a ciklusmagba teszed | a B csoportra is az jön ki, hogy mindenki átment: a függvény csak az első pontszámot (58) nézte meg |

**Továbbfejlesztési lehetőségek:**

- Írd meg a 9.4 feladat eldöntését is függvényként: `has_grade(grades: list[int], grade: int) -> bool`.
- A határ ne konstans, hanem a függvény második paramétere legyen.
- Írj `is_ascending(numbers: list[int]) -> bool` függvényt, amely eldönti, hogy a lista elemei növekvő sorrendben állnak-e. Az ellenpélda itt egy szomszédos pár, amelynek a második tagja kisebb.

---

## 9.6 Hányadik a sorban?

**Cél:** a pénztár előtt álló sor egy névlista. A program bekér egy nevet, és megmondja, hányadik helyen áll a sorban; ha nincs a sorban, azt közli.

**Minta kimenet:**

```text
Kit keresel? «Máté»
Máté a sor 4. helyén áll.
Előtte 3 ember van.
```

Egy másik futtatás:

```text
Kit keresel? «Zsolt»
Zsolt nem áll a sorban.
```

> **Új elem: lineáris keresés**
>
> A keresés az eldöntés folytatása: nemcsak azt mondja meg, **van-e** ilyen elem, hanem azt is, **hol**. Az elemeket sorban vizsgáljuk az elejétől, ezért lineáris a neve. Az eredmény a megtalált elem indexe:
>
> ```python
> index: int = -1
> for i in range(len(QUEUE)):
>     if QUEUE[i] == name:
>         index = i
>         break
> ```
>
> A kezdőérték a **−1**: olyan szám, amely valódi találat indexe nem lehet, mert az indexek 0-tól számozódnak. Ha a ciklus után is −1 az érték, a keresett elem nincs a listában. A `break` itt már nem csak takarékosság: nélküle több egyforma elem esetén az utolsó helyét kapnád, vele az elsőét.

> **Jó tudni: a „nincs ilyen” ág nem maradhat el**
>
> A keresés eredményét használat előtt **mindig** meg kell vizsgálni. Pythonban a −1 érvényes index, az utolsó elemet jelenti (5.7 feladat), ezért ha a vizsgálat kimarad, a program nem áll le hibával, hanem a lista utolsó elemét adja ki találatként. A vizsgán ez pontot is ér: a 2026-os feladatsor javítási útmutatója a „nincs ilyen” ág kezelésére külön 2 pontot adott.

> **Háttér: hány lépés egy keresés?**
>
> A lineáris keresés sorban nézi végig az elemeket. Ezer elemnél a legrosszabb esetben ezer összehasonlítás kell, egymilliónál egymillió: a lépések száma a lista hosszával **arányosan** nő.
>
> Ha a lista rendezett, van jobb módszer. A telefonkönyvben sem az elején kezded: középen kinyitod, és eldöntöd, melyik felében folytasd. Így egymillió elemhez legfeljebb húsz lépés elég. Ez a bináris keresés, a kiegészítők B.8 feladatában megírhatod. A programozók az algoritmusokat ilyen szempontból is összehasonlítják, nem csak azt nézik, jó-e az eredmény.

**Működés:**

1. Új fájl: `waiting_line.py`. A sor konstans lista: `Dóra, Bence, Lili, Máté, Anna, Gergő`.
2. Kérd be a keresett nevet; a fölösleges szóközöket vágd le.
3. Keresd meg a név indexét a fenti minta szerint.
4. Ha az index −1, írd ki, hogy a keresett személy nem áll a sorban; különben a helyét (index + 1) és azt, hányan állnak előtte (ez éppen az index).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Máté` | a 4. helyen áll, előtte 3 ember van |
| `Dóra` | az 1. helyen áll, előtte 0 ember van |
| `Gergő` | a 6. helyen áll, előtte 5 ember van: a lista két végét mindig próbáld ki |
| `Zsolt` | `Zsolt nem áll a sorban.` |
| `máté` | nem áll a sorban: a kis- és a nagybetű különbözik |
| Ideiglenesen kiveszed az elágazást, és a keresett név `Zsolt` | a program a 0. helyet írja ki, hiba nélkül; ha a `QUEUE[index]` értékét is kiíratod, Gergő nevét kapod |

**Továbbfejlesztési lehetőségek:**

- A keresés ne különböztesse meg a kis- és a nagybetűt.
- Tedd a keresést függvénybe: `index_of(items: list[str], item: str) -> int`. A találatnál `return i`, a ciklus után `return -1`.
- Írd meg a keresést `break` nélkül, `while` ciklussal: a ciklus addig lép tovább, amíg az index a listán belül van **és** az aktuális elem nem a keresett.
- A sor változhat: ha a keresett személy nincs a sorban, a program kérdezze meg, beálljon-e a végére.

*Pythonosabban: kiegészítők, D.11 (`None` mint a „nincs ilyen” jele).*

---

## 9.7 Csak egyszer!

**Cél:** egy webáruház rendeléseinek szállítási városai egy listában állnak; egy város többször is szerepel. A program megadja, hány **különböző** városba szállítottak, és felsorolja őket.

**Minta kimenet:**

```text
Rendelések száma: 12
Városok száma: 5
A városok: Győr, Budapest, Szeged, Pécs, Eger
```

> **Új elem: különböző értékek listája**
>
> Az ismétlődések kiszűrése a kiválogatás egy változata: az elem akkor kerül az eredménylistába, ha **még nincs benne**. A feltétel tehát nem az elemet önmagában vizsgálja, hanem az eddig összegyűlt eredményhez hasonlítja:
>
> ```python
> unique_cities: list[str] = []
> for city in CITIES:
>     if city not in unique_cities:
>         unique_cities.append(city)
> ```
>
> Az eredménylista minden értéket egyszer tartalmaz, az első előfordulások sorrendjében. A hossza megadja, **hányféle** érték van. Ha a feladat ábécérendet kér, a kiírás előtt rendezd (`sort()`).

**Működés:**

1. Új fájl: `unique.py`. A városok: `Győr, Budapest, Szeged, Győr, Pécs, Budapest, Budapest, Eger, Szeged, Győr, Budapest, Pécs`.
2. Az eredménylista üresen indul.
3. Járd be a városokat; amelyik még nincs az eredménylistában, azt add hozzá.
4. Írd ki a rendelések számát, a különböző városok számát és a városokat vesszővel elválasztva.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | 12 rendelés, 5 város, az első előfordulás sorrendjében |
| Az egyik `Győr` helyére `győr` kerül | 6 város: a két írásmód két külön érték |
| A feltételt `if city in unique_cities:` alakra rontod | 0 város: az üres listában semmi sincs benne, így soha semmi nem kerül bele |
| Minden elem ugyanaz a város | 1 város |
| A kiírás előtt rendezed a listát | `Budapest, Eger, Győr, Pécs, Szeged` |

**Továbbfejlesztési lehetőségek:**

- Írd ki minden város mellé, hány rendelés ment oda. Ehhez az egyedi városok listáját járd be, és mindegyikre futtass megszámlálást az eredeti listán.
- Az előző eredményből keresd meg, melyik városba ment a legtöbb rendelés.
- Tedd az algoritmust függvénybe: `unique_of(items: list[str]) -> list[str]`.

*Pythonosabban: kiegészítők, D.8 (halmaz: `set`).*

---

## 9.8 Egy sorban is megy

**Cél:** a 8.1 feladat lépésszámait most a Python beépített eszközeivel dolgozod fel, és megnézed, mire elég ez, és mire nem.

**Minta kimenet:**

```text
Összesen: 66200 lépés
Napi átlag: 9457.1 lépés
A legkevesebb: 4100 lépés
A legtöbb: 15250 lépés
A legjobb nap: szombat
Melyik lépésszámot keresed? «9800»
Ennyit ezen a napon léptél: péntek
```

> **Új elem: a beépített megfelelők**
>
> A leggyakoribb algoritmusokat a Python készen is adja. Eddig azért írtad meg őket kézzel, mert csak így érted, mi történik bennük, és mert a vizsgafeladatok kérdéseinek többségére a kész eszköz önmagában nem elég.
>
> | Algoritmus | Beépített megfelelő | Megjegyzés |
> |---|---|---|
> | összegzés | `sum(numbers)` | üres listára 0 |
> | maximum, minimum | `max(numbers)`, `min(numbers)` | üres listára `ValueError` |
> | megszámlálás | `numbers.count(value)` | csak egy adott értékkel **egyenlő** elemeket számol |
> | eldöntés | `value in numbers` | csak azt dönti el, szerepel-e egy adott érték |
> | keresés | `numbers.index(value)` | az első előfordulás indexe; ha nincs ilyen elem, `ValueError` |
>
> Az `index()` nem −1-et ad, ha nincs találat, hanem hibával leállítja a programot. Ezért előtte az `in` operátorral mindig vizsgáld meg, szerepel-e a keresett érték.

> **Jó tudni: mire nem elég?**
>
> A beépített eszközök adott **értéket** keresnek vagy számolnak, **feltételt** nem ismernek. „Hány nap volt 10 000 lépés felett?”, „Van-e 5000 alatti nap?”, „Melyek az átlag feletti napok?”: ezekhez továbbra is a saját ciklusod kell. Ugyanez a helyzet a 10. fejezettől, amikor a lista elemei már nem számok, hanem objektumok. A vizsgán akkor használd a beépített megfelelőt, ha a feladat szövege nem kéri az algoritmus megírását.

**Működés:**

1. Új fájl: `built_in.py`. Vedd fel a 8.1 feladat lépésszámait és a hét napjainak listáját.
2. Írd ki az összeget, az átlagot egy tizedesjegyre, a legkisebb és a legnagyobb értéket; ciklust ne írj.
3. A legjobb nap nevéhez a legnagyobb érték indexe kell: ezt az `index()` adja meg.
4. Kérj be egy lépésszámot. Ha szerepel a listában, írd ki, melyik napon volt; ha nem, írd ki: `Ilyen nap nem volt a héten.`

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A keresett érték `9800` | péntek; a többi adat egyezik a 8.1 és a 8.6 feladat eredményével |
| A keresett érték `5000` | `Ilyen nap nem volt a héten.` |
| Kiveszed az `in` vizsgálatot, és `5000`-et keresel | `ValueError` |
| A listát üresre cseréled | `ZeroDivisionError` az átlagnál; ha azt a sort kiveszed, `ValueError` a `min()` hívásánál |
| Megpróbálod a 10 000 feletti napokat a `count()` metódussal megszámolni | nem megy: a `count()` nem fogad el feltételt |

**Továbbfejlesztési lehetőségek:**

- Írd át a 9.3 feladatot a `min()`, a `max()` és az `index()` használatával, és hasonlítsd össze a két megoldás hosszát.
- Írd ki a `count()` metódussal, hányszor szerepel Budapest a 9.7 feladat listájában.
- Holtversenynél az `index()` melyik előfordulást adja? Próbáld ki a 9.2 feladat ellenőrző listájával.

*Pythonosabban: kiegészítők, D.3–D.9 (a többi beépített eszköz).*

---

## 9.9 Autókereskedés

**Cél:** a fejezet záró feladata, a két fejezet algoritmusaival. A program egy autókereskedés kínálatát kéri be (márka és ár ezer forintban, üres márkáig), majd hat kérdésre válaszol.

**Minta kimenet:**

```text
Márka (üres: vége): «Opel»
Ár (ezer Ft): «2490»
Márka (üres: vége): «Suzuki»
Ár (ezer Ft): «1850»
Márka (üres: vége): «Toyota»
Ár (ezer Ft): «4200»
Márka (üres: vége): «Opel»
Ár (ezer Ft): «1990»
Márka (üres: vége): «Ford»
Ár (ezer Ft): «3100»
Márka (üres: vége): «Suzuki»
Ár (ezer Ft): «2750»
Márka (üres: vége): «»
1. Az autók száma: 6
2. Az átlagár: 2730 ezer Ft
3. A legdrágább autó: Toyota (4200 ezer Ft)
4. Van 2000 ezer Ft-nál olcsóbb autó.
5. A legolcsóbb Opel ára: 1990 ezer Ft
6. A márkák: Ford, Opel, Suzuki, Toyota
```

> **Új elem: feltételes szélsőérték**
>
> „A legolcsóbb Opel” nem az egész lista legkisebb eleme, hanem csak a feltételnek megfelelőké. Két ismert algoritmus egymás után megoldja (8.6 feladat): előbb **kiválogatod** az Opelek árait egy új listába, utána abban keresed a **minimumot**.
>
> A kiválogatás eredménye lehet üres: ha egyetlen Opel sincs, nincs miben minimumot keresni. A „nincs ilyen” ágat itt is meg kell írni.

**Működés:**

1. Új fájl: `car_dealer.py`. Az olcsó autó határa (2000 ezer Ft) és a keresett márka (Opel) konstans.
2. A főprogram két párhuzamos listát tölt fel a 4.5 feladat mintájára: a márka bekérése áll a ciklus előtt és a ciklusmag végén, a végjel az üres szöveg.
3. Ha egyetlen autó sem érkezett, írd ki: `Nem adtál meg autót.` Különben hívd meg a `print_report(brands: list[str], prices: list[int]) -> None` függvényt.
4. A függvény sorban válaszol a hat kérdésre: az autók száma; az átlagár egész értékre; a legdrágább autó márkája és ára; van-e a határnál olcsóbb autó; a legolcsóbb Opel ára, vagy `Nincs Opel a kínálatban.`; a kínálatban szereplő márkák ábécérendben, mindegyik egyszer.
5. Minden kérdésnek saját ciklusa és saját eredményváltozója legyen.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta adatai | a minta kimenet |
| Rögtön Entert nyomsz | `Nem adtál meg autót.`, a program nem oszt nullával |
| Egyetlen autó: `Ford`, `3100` | 1 autó, az átlag 3100; a legdrágább a Ford; nincs 2000-nél olcsóbb; nincs Opel; a márkák: Ford |
| A mintából kihagyod a két Opelt | az 5. válasz: `Nincs Opel a kínálatban.` |
| Az egyik autó ára éppen `2000` | ettől még nincs olcsóbb autó: a 2000 nem kisebb a határnál |
| Két autó ára egyformán a legmagasabb | a 3. válaszban az elsőként megadott szerepel |

**Továbbfejlesztési lehetőségek:**

- A keresett márkát a program kérje be a hat kérdés előtt.
- Oldd meg az 5. kérdést egyetlen ciklussal, új lista nélkül: a megjegyzett index −1-ről indul, és akkor frissül, ha az autó a keresett márkájú, **és** vagy még nincs találat, vagy az ára kisebb az eddigi legkisebbnél.
- Új kérdés: melyik márkából van a legtöbb autó a kínálatban? (A 9.7 feladat első továbbfejlesztési ötlete segít.)
- Az árat a 7.5 feladat `read_int()` függvényével kérd be, hogy a hibás bevitel ne állítsa le a programot.

*Folytatása: 13.4 és 13.5 (ugyanez szótárral).*

---

## Összefoglalás

- Maximum és minimum értéke: a kezdőérték az első elem (soha nem a 0), a ciklusmag akkor cseréli le, ha nagyobbat, illetve kisebbet talál.
- A szélsőérték helye: az indexet jegyezzük meg (`max_index = 0`, a bejárás az 1 indextől indul). Az indexből az érték és párhuzamos listánál a hozzá tartozó másik adat is kiolvasható.
- Holtversenynél a `>` jellel az első, a `>=` jellel az utolsó legnagyobb elem marad meg.
- Eldöntés („van-e olyan?”): a jelzőváltozó `False`-ról indul, találatnál `True` lesz, és a `break` kilép.
- „Mind olyan?”: ellenpéldát keresünk. Függvényben a ciklusmagban `return False`, a ciklus után `return True` áll.
- Keresés („hol van?”): az index −1-ről indul, találatnál megkapja a helyet, és a `break` kilép. A „nincs ilyen” ágat mindig meg kell írni.
- Különböző értékek: üres listából indulunk, és csak azt az elemet vesszük fel, amely még nincs benne (`not in`).
- A beépített megfelelők (`sum()`, `min()`, `max()`, `count()`, `index()`) egyszerű kérdésre jók; feltételes kérdéshez a saját ciklus kell.

A fejezet mintái egy programban:

```python
PASS_LIMIT: int = 40
NAMES: list[str] = ["Dóra", "Bence", "Lili", "Máté", "Anna"]
POINTS: list[int] = [72, 38, 91, 55, 91]

max_index: int = 0                               # a legnagyobb elem helye
for i in range(1, len(POINTS)):
    if POINTS[i] > POINTS[max_index]:
        max_index = i
print(f"A legjobb: {NAMES[max_index]} ({POINTS[max_index]} pont)")

has_failed: bool = False                         # eldöntés: van-e olyan?
for point in POINTS:
    if point < PASS_LIMIT:
        has_failed = True
        break
print(f"Volt bukás: {has_failed}")

name: str = input("Kit keresel? ")
index: int = -1                                  # keresés: hol van?
for i in range(len(NAMES)):
    if NAMES[i] == name:
        index = i
        break

if index == -1:                                  # a „nincs ilyen” ág
    print("Nincs ilyen nevű tanuló.")
else:
    print(f"{name}: {POINTS[index]} pont")

different: list[int] = []                        # különböző értékek
for point in POINTS:
    if point not in different:
        different.append(point)
print(f"{len(different)} különböző pontszám: {different}")
```

## A nyolc algoritmus egy táblázatban

A 08. és a 09. fejezet algoritmusai egymás mellett. A vizsgán a kérdés szövegéből indulj ki: az első oszlop megmutatja, melyik algoritmus kell.

| A kérdés | Algoritmus | Kezdőérték | Frissítés a ciklusmagban |
|---|---|---|---|
| Mennyi összesen? | összegzés | `0` | hozzáadás |
| Mennyi átlagosan? | összegzés, majd osztás | `0` | hozzáadás; üres listára nincs átlag |
| Hány olyan van, amely…? | megszámlálás | `0` | feltétel esetén `+= 1` |
| Melyek azok, amelyek…? | kiválogatás | `[]` | feltétel esetén `append()` |
| Melyik a legnagyobb, a legkisebb? | maximum- és minimumkiválasztás | az első elem vagy a `0` index | ha az aktuális nagyobb (kisebb), azt jegyezzük meg |
| Van-e olyan, amely…? | eldöntés | `False` | találatnál `True` és kilépés |
| Mind olyan? | eldöntés ellenpéldával (9.5) | `True` | ha találsz olyat, amelyik nem olyan: `False` és kilépés |
| Hol van? Hányadik? | keresés | `-1` | találatnál az index és kilépés |
| Hányféle? Milyen értékek fordulnak elő? | különböző értékek | `[]` | `append()`, ha még nincs benne |

## Mit ír ki?

Előbb készíts nyomkövetési táblázatot papíron, utána futtasd le.

```python
numbers: list[int] = [7, 3, 9, 3, 12, 9]

largest: int = numbers[0]
for number in numbers:
    if number > largest:
        largest = number
print("A:", largest)

position: int = 0
for i in range(1, len(numbers)):
    if numbers[i] < numbers[position]:
        position = i
print("B:", position)

position = 0
for i in range(1, len(numbers)):
    if numbers[i] <= numbers[position]:
        position = i
print("C:", position)

found: bool = False
for number in numbers:
    if number == 3:
        found = True
    else:
        found = False
print("D:", found)

index: int = -1
for i in range(len(numbers)):
    if numbers[i] == 9:
        index = i
        break
print("E:", index)

index = -1
for i in range(len(numbers)):
    if numbers[i] == 9:
        index = i
print("F:", index)

different: list[int] = []
for number in numbers:
    if number not in different:
        different.append(number)
print("G:", different, len(different))

print("H:", max(numbers) - min(numbers), numbers.count(3))
```

## Kapott program: úszóverseny

A [`swim_race.py`](data/swim_race.py) fájl a jegyzet `data` mappájában van. Másold a `ch09` mappádba, és futtasd le néhányszor, mielőtt bármit átírsz.

```python
# Kapott program a 09. fejezethez: úszóverseny, 50 méter gyors.
NAMES: list[str] = ["Dóra", "Bence", "Lili", "Máté", "Anna", "Gergő"]
TIMES: list[float] = [31.4, 29.8, 33.1, 29.2, 30.5, 34.0]

best_index: int = 0
for i in range(1, len(TIMES)):
    if TIMES[i] < TIMES[best_index]:
        best_index = i

print(f"A győztes: {NAMES[best_index]} ({TIMES[best_index]} mp)")
```

**Előbb értsd meg:**

1. Miért az 1 indextől indul a `range()`? Mi változna, ha 0-tól indulna?
2. Ki lenne a győztes, ha Bence ideje is 29.2 másodperc volna? Miért (9.2 feladat)?
3. Miért indexet jegyez meg a program, és nem magát a legjobb időt?

**Módosítsd:**

1. Írd ki az utolsó helyezettet is, és azt, hány másodperc a különbség az első és az utolsó között, egy tizedesjegyre.
2. Volt-e 29.5 másodpercnél jobb idő? A határ konstans; az eldöntés a találatnál lépjen ki a ciklusból (9.4 feladat).
3. Kérj be egy nevet, és írd ki a versenyző idejét. Ha nincs ilyen nevű versenyző, a program ezt közölje (9.6 feladat).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod; a bekért név `Anna` | a győztes Máté (29.2 mp), az utolsó Gergő (34.0 mp), a különbség 4.8 mp; volt 29.5 mp alatti idő; Anna ideje 30.5 mp |
| A bekért név `Peti` | `Nincs ilyen nevű versenyző.` |
| A bekért név `Dóra`, majd `Gergő` | 31.4 mp, illetve 34.0 mp: a lista két vége |
| A határt 29.0-ra írod | nem volt ilyen idő |
| Máté idejét 35.0-ra írod | a győztes Bence (29.8 mp), az utolsó Máté |


## Gyakorló feladatok

Az 1–6. feladat adatai: egy futóverseny nyolc indulójának neve és ideje percben, két párhuzamos listában: `Anna, Bence, Csilla, Dávid, Emese, Ferenc, Gabi, Hanna`, illetve `52, 47, 61, 45, 58, 47, 66, 49`.

1. **A győztes.** Ki futotta a legjobb időt, és mennyi volt az?
2. **Az utolsó.** Ki ért be utolsónak, és hány perccel a győztes után?
3. **Szintidő.** Volt-e, aki 45 percnél rövidebb idő alatt ért be? Mindenki beért-e 70 percen belül?
4. **Eredménykereső.** Kérj be egy nevet, és írd ki a versenyző idejét, vagy azt, hogy ilyen nevű versenyző nem indult.
5. **Holtverseny.** Hány különböző időeredmény született? Ha ez kevesebb az indulók számánál, volt holtverseny: írd ki ezt is.
6. **Átlagnál jobbak.** Mennyi az átlagos idő egy tizedesjegyre, és kik futottak ennél jobbat?
7. **Dobókocka.** Dobj hússzor. Mi volt a legnagyobb dobás? Hányadik dobás volt az első hatos, vagy nem volt hatos? Hányféle érték fordult elő?
8. **A leghosszabb szó.** Kérj be egy mondatot, és írd ki a leghosszabb szavát. Egyforma hosszúak közül az első számít. Az írásjel ne számítson bele a szó hosszába: `strip(".,!?")`.
9. **Számjegy a jelszóban.** Írj `has_digit(text: str) -> bool` függvényt, amely eldönti, van-e a szövegben számjegy, és próbáld ki három jelszóval.
10. **Bővülő modul.** Egészítsd ki a 8.8 feladat `list_tools` modulját: `max_index_of(numbers: list[int]) -> int`, `min_index_of(numbers: list[int]) -> int`, `index_of(numbers: list[int], value: int) -> int` (−1, ha nincs ilyen elem). Az első kettő feltételezi, hogy a lista nem üres. Próbáld ki őket a futóverseny idejein.
11. **Ellenőrzés.** Az 1., a 2. és a 4. feladat eredményét ellenőrizd a beépített megfelelőkkel (`min()`, `max()`, `index()`, `in`).

> **Vizsgaszemmel.** A 2026-os feladatsor harmadik részfeladatának 18 pontjából 7 ennek a fejezetnek az anyagára járt:
>
> - a legtöbb oldalszámú könyv megkeresése 2 pont, az adatainak kiírása 1 pont;
> - a „nincs ilyen szerző” ág 2 pont;
> - az ismétlődések kiszűrése 2 pont.
>
> Az átdolgozott változatban (kiegészítők, E.15) ugyanezek a pontok szerepelnek. Három dologra figyelj:
>
> - a szélsőérték kezdőértéke az első elem legyen, ne 0;
> - a keresésnél írd meg a „nincs ilyen” ágat, és próbáld is ki;
> - ha a feladat sorszámot kér, az ember számára érthető sorszám kell (index + 1).

---

# 10 – Saját típus: osztály és objektum

| | |
|---|---|
| **Témakör** | osztály (`class`) és objektum; konstruktor (`__init__`), `self`, attribútum; példányosítás; objektumok listája (`list[Product]`); konstruktor, amely egy szöveges adatsort dolgoz fel; a nevezetes algoritmusok objektumlistán; metódus: számított adat; készen kapott osztály használata modulból |
| **Előfeltétel** | 09. és 08. fejezet: a nyolc nevezetes algoritmus, párhuzamos listák; 07. fejezet: függvény, paraméter, `return`; 06. fejezet: lista, `split(";")`, `strip()`; 02. fejezet: típuskonverzió |
| **Törzsfeladatok** | 10.1, 10.2, 10.3, 10.4, 10.5, 10.6 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |

A 8.7 és a 9.3 feladatban az összetartozó adatokat párhuzamos listákban tartottad: az egyikben a neveket, a másikban az árakat. Ez két adatnál még kezelhető, ötnél már nem, és bármikor elcsúszhat. A megoldás az, hogy az összetartozó adatokat **egyetlen egységbe** fogod: egy termék neve, ára és készlete együtt egy *termék*.

Ilyen egységet eddig is használtál: a szöveg (`str`) és a lista (`list`) a Python saját típusai. Ebben a fejezetben te készítesz új típust. Az **osztály** (class) a tervrajz: megmondja, milyen adatai vannak egy terméknek. Az **objektum** (object) a tervrajz alapján elkészült példány: egy bizonyos termék a saját adataival.

Az alapvizsga harmadik részfeladata így épül fel: a fájl minden sorából egy objektum lesz, az objektumok listába kerülnek, és a kérdésekre a 08. és a 09. fejezet algoritmusai válaszolnak. Ebben a fejezetben az adatsorok még a programba írt szövegek; a fájl a következő fejezetben jön.

**Olvasnivaló a fejezethez:** [Classes](https://docs.python.org/3/tutorial/classes.html) (a hivatalos Python-oktatóanyagból, angolul; ebből csak az osztálydefiníció és a példányosítás része kell).

---

## 10.1 Névjegy

**Cél:** a program egy névjegy adatait (név, telefonszám, város) saját típusban tárolja, két névjegyet hoz létre, és kiírja, majd módosítja az adataikat.

**Minta kimenet:**

```text
Kiss Dóra
Nagy Bence (Szeged): +36 20 555 0187
Kiss Dóra új városa: Budapest
```

> **Új elem: osztály és konstruktor**
>
> ```python
> class Contact:
>     def __init__(self, name: str, phone: str, city: str) -> None:
>         self.name: str = name
>         self.phone: str = phone
>         self.city: str = city
> ```
>
> - A `class` kulcsszó után az osztály neve áll. Az osztálynév minden szava **nagy kezdőbetűs**, aláhúzásjel nélkül (`Contact`, `BankAccount`): így első ránézésre megkülönböztethető a változóktól és a függvényektől.
> - Az `__init__` a **konstruktor** (constructor): ez a függvény fut le, amikor új objektum készül. A neve kötött, előtte és utána két-két aláhúzásjel áll.
> - A `self` maga a készülő objektum. Mindig ez az első paraméter; típust nem írunk mellé, és híváskor nem adjuk át, a Python tölti ki.
> - A `self.name` az objektum egy **attribútuma** (attribute, magyarul adattag is): olyan változó, amely az objektumhoz tartozik, és addig él, amíg az objektum. A konstruktor dolga, hogy a paraméterként kapott értékeket attribútumokba mentse.

> **Új elem: példányosítás**
>
> Az osztályból úgy lesz objektum, hogy a nevét függvényként hívod meg. Ez a **példányosítás**; az argumentumok a konstruktor paramétereibe kerülnek, a `self` utániakba, sorrendben:
>
> ```python
> first: Contact = Contact("Kiss Dóra", "+36 30 555 0142", "Győr")
> print(first.name)
> first.city = "Budapest"
> ```
>
> A változó típusa az osztály neve: a `Contact` mostantól ugyanolyan típus, mint az `int` vagy a `str`. Az attribútumokat **ponttal** éred el, és ugyanúgy olvashatod és módosíthatod őket, mint bármely változót. Minden objektumnak saját attribútumai vannak: az egyik módosítása a másikat nem érinti.

<p class="figure diagram"><img src="img/figures/class_instances.svg" alt="A Contact osztály mint tervrajz, és két belőle készült példány, a first és a second, saját adatokkal" width="520"></p>

> **Háttér: programozási stílusok**
>
> Ugyanazt a feladatot többféle szemlélettel is meg lehet oldani; ezeket **paradigmáknak** hívják. Az első kilenc fejezet stílusa az **imperatív**: utasítások sora mondja meg, mi történjen. Az **objektumorientált** programban az adatok és a rajtuk dolgozó függvények együtt, objektumokba csomagolva élnek. A **funkcionális** stílus függvények egymás után kapcsolásából építkezik.
>
> Az objektum gondolata Norvégiából jött: Ole-Johan Dahl és Kristen Nygaard Simula nevű nyelve a hatvanas években szimulációkhoz készült. A munkájukért 2001-ben Turing-díjat kaptak, ez az informatika legrangosabb elismerése. A Python mindhárom stílust támogatja, a C# is.

**Működés:**

1. Új fájl: `contact.py`. Az osztály a fájl elejére kerül (a konstansok után, a függvények és a főprogram elé); utána két üres sor következik.
2. Írd meg a `Contact` osztályt három attribútummal.
3. Hozz létre két névjegyet két külön változóban.
4. Írd ki az első nevét, majd a második minden adatát egy sorban.
5. Módosítsd az első névjegy városát, és írd ki az új értéket.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet |
| A végére beírod: `print(second.city)` | Szeged: az első objektum módosítása a másodikat nem érintette |
| `print(first)` | `<__main__.Contact object at 0x…>`: a Python nem tudja, hogyan kell egy névjegyet kiírni, az attribútumokat neked kell megnevezned |
| A példányosításból kihagyod a várost | `TypeError`: hiányzik a `city` argumentum |
| A konstruktorban a `self.city: str = city` sorból kihagyod a `self.` részt | a `first.city` sornál `AttributeError`: a város csak lokális változóba került, amely a konstruktor végén megszűnt |
| Elírod az attribútum nevét: `first.nmae` | a VS Code aláhúzza; futtatva `AttributeError` |

**Továbbfejlesztési lehetőségek:**

- Vegyél fel negyedik attribútumot: e-mail-cím.
- A névjegy adatait a program kérje be, és ezekből hozza létre az objektumot.
- Írj `print_contact(contact: Contact) -> None` függvényt, amely egy névjegyet szépen formázva kiír: az objektum ugyanúgy átadható paraméterként, mint egy szám.

---

## 10.2 Termékek

**Cél:** egy papírbolt termékei (név, ár, készlet) objektumokként kerülnek egy listába. A program kiírja a termékeket, majd néhány adatot a lista elejéről és végéről.

**Minta kimenet:**

```text
füzet: 450 Ft, készlet: 120 db
toll: 290 Ft, készlet: 300 db
radír: 180 Ft, készlet: 0 db
vonalzó: 390 Ft, készlet: 45 db
körző: 1490 Ft, készlet: 12 db
Termékek száma: 5
Az első termék: füzet
Az utolsó termék ára: 1490 Ft
```

> **Új elem: objektumok listája**
>
> A lista elemei objektumok is lehetnek. A lista típusa ilyenkor az osztály nevével írható le:
>
> ```python
> products: list[Product] = [
>     Product("füzet", 450, 120),
>     Product("toll", 290, 300),
> ]
> products.append(Product("körző", 1490, 12))
> ```
>
> Minden, amit a listáról tudsz, érvényes marad: `len()`, index, `append()`, bejárás. Az egyetlen különbség, hogy egy elem nem egyetlen érték, hanem egy objektum, ezért az adatát ponttal éred el:
>
> ```python
> for product in products:
>     print(product.name, product.price)
>
> print(products[0].name)
> ```
>
> A `products[0]` az első objektum, a `products[0].name` ennek a neve. A párhuzamos listák gondja megszűnt: egy termék adatai nem tudnak elcsúszni egymástól, mert egyetlen objektumban vannak.

**Működés:**

1. Új fájl: `products.py`. Írd meg a `Product` osztályt három attribútummal: `name`, `price`, `stock`.
2. Hozd létre a listát az első négy termékkel: füzet (450 Ft, 120 db), toll (290 Ft, 300 db), radír (180 Ft, 0 db), vonalzó (390 Ft, 45 db).
3. Az ötödiket (körző, 1490 Ft, 12 db) az `append()` metódussal add hozzá.
4. Járd be a listát, és írd ki a termékeket.
5. Írd ki a termékek számát, az első termék nevét és az utolsó termék árát.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet |
| `print(products[5].name)` | `IndexError`: öt termék van, az utolsó indexe 4 |
| `print(products.name)` | a VS Code aláhúzza, futtatva `AttributeError`: a listának nincs neve, csak az elemeinek |
| A ciklus előtt: `products[2].stock = 50` | a radír sorában 50 db áll |
| `print(products)` | öt `<__main__.Product object at 0x…>` szögletes zárójelben: a listát elemenként kell kiírni |

**Továbbfejlesztési lehetőségek:**

- Emeld meg minden termék árát 10 százalékkal egy ciklusban, és írd ki újra a listát. Az ár maradjon egész szám.
- Új terméket a program kérjen be (név, ár, készlet), és adja a listához.
- Írd ki csak azokat a termékeket, amelyekből van készleten.

---

## 10.3 Sorból objektum

**Cél:** az adatok pontosvesszővel tagolt szöveges sorokként érkeznek, ahogy a vizsgán a fájlból. A konstruktor egyetlen sort kap, és maga bontja szét. A program a sorokból objektumlistát épít, és kiírja a tanulók adatait.

**Minta kimenet:**

```text
Kiss Dóra, 9.A, 2008
    átlag: 4.25
Nagy Bence, 9.B, 2007
    átlag: 3.80
Tóth Lili, 9.A, 2008
    átlag: 4.90
Varga Máté, 9.B, 2007
    átlag: 2.75
```

> **Új elem: a konstruktor egy adatsort dolgoz fel**
>
> A 6.6 feladatban egy sort már szétszedtél a `split(";")` metódussal. Ha ez a konstruktorba kerül, az osztály lesz az **egyetlen hely**, amely ismeri a sor felépítését: melyik adat hányadik, és milyen típusú.
>
> ```python
> class Student:
>     def __init__(self, row: str) -> None:
>         parts: list[str] = row.strip().split(";")
>         self.name: str = parts[0]
>         self.birth_year: int = int(parts[1])
>         self.group: str = parts[2]
>         self.average: float = float(parts[3])
> ```
>
> Három lépés, mindig ebben a sorrendben: a `strip()` levágja a sor végéről a sortörést és a fölösleges szóközöket; a `split(";")` darabokra bontja; az attribútumok pedig sorban megkapják a darabokat, a számok **átalakítva**. A darabok mind szövegek: ha az évszám szöveg marad, később nem lehet vele számolni, és a `"2008" < "300"` összehasonlítás is mást ad, mint várnád.
>
> A `parts` lokális változó: csak a szétszedéshez kell, ezért nincs előtte `self.`.
>
> Ez egyszerűsítés: az osztály így ahhoz az egy sorformátumhoz kötődik, és másból (például bekért adatokból) nem lehet vele objektumot készíteni. A vizsgafeladathoz ez a legrövidebb út, ezért használjuk. Más megoldást a kiegészítők D.11 szakasza mutat.

> **Új elem: objektumlista felépítése sorokból**
>
> ```python
> students: list[Student] = []
> for row in ROWS:
>     students.append(Student(row))
> ```
>
> Ez a három sor a vizsgán minden évben ugyanaz lesz; a következő fejezetben csak annyi változik, hogy a sorok fájlból érkeznek.

**Működés:**

1. Új fájl: `students.py`. Írd meg a `Student` osztályt a fenti minta szerint.
2. Az adatsorok konstans listában: `"Kiss Dóra;2008;9.A;4.25"`, `"Nagy Bence;2007;9.B;3.8"`, `"Tóth Lili;2008;9.A;4.9\n"`, `"  Varga Máté;2007;9.B;2.75"`. A harmadik végén sortörés, a negyedik elején szóközök vannak: a fájlból érkező sorok is ilyenek.
3. Építsd fel az objektumlistát.
4. Írd ki minden tanuló nevét, osztályát és születési évét egy sorban, alatta behúzva az átlagát két tizedesjegyre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet; Varga Máté neve előtt nincs szóköz, Tóth Lili sora után nincs üres sor |
| Kiveszed a `strip()` hívást | a negyedik név két szóközzel beljebb kezdődik; a harmadik sor mégis jó, mert a `float()` a sortörést magától is levágja |
| `print(students[0].birth_year + 1)` | 2009: az évszám szám |
| Az `int()` átalakítást kihagyod a születési évnél | a VS Code aláhúzza a sort (`str` kerülne `int` attribútumba); az előző próba futtatva `TypeError` |
| Az egyik sorból kitörlöd az átlagot (`"Nagy Bence;2007;9.B"`) | `IndexError`: nincs negyedik darab |
| Az egyik átlagot tizedesvesszővel írod (`4,25`) | `ValueError`: a `float()` csak tizedespontot fogad el |

**Továbbfejlesztési lehetőségek:**

- Tedd alkalmassá a konstruktort a tizedesvesszős átlagra is: az átalakítás előtt a `replace(",", ".")` metódussal cseréld le a vesszőt.
- Bővítsd az adatsort ötödik mezővel (lakóhely), és vedd fel az attribútumot is.
- Írd ki csak a 9.A osztály tanulóit.

*Pythonosabban: kiegészítők, D.11 (`__str__`, `@dataclass`).*

---

## 10.4 Italautomata

**Cél:** egy italautomata kínálata adatsorokban áll: név, ár, készlet. A program a 08. fejezet algoritmusaival hat kérdésre válaszol.

**Minta kimenet:**

```text
1. Az italok száma: 8
2. Összesen 51 db ital van az automatában.
3. A készlet értéke: 21820 Ft
4. Az italok átlagára: 490 Ft
5. Elfogyott italok száma: 2
6. 400 Ft-nál olcsóbb italok:
   - ásványvíz (350 Ft)
   - szénsavas víz (350 Ft)
   - kakaó (390 Ft)
```

> **Új elem: algoritmus objektumlistán**
>
> Az algoritmusok nem változnak, csak a ciklusmagban az elem helyett az elem egy **attribútumára** hivatkozol:
>
> | Számlistán | Objektumlistán |
> |---|---|
> | `total += number` | `total += drink.stock` |
> | `if number == 0:` | `if drink.stock == 0:` |
> | `selected.append(number)` | `cheap_drinks.append(drink)` |
>
> Az összegzésnél több attribútumból is számolhatsz: a készlet értéke az ár és a darabszám szorzatainak összege (`drink.price * drink.stock`).
>
> A kiválogatás eredménye is **objektumlista** legyen (`list[Drink]`), ne csak a nevek listája: így a kiválogatott italoknak minden adata megmarad, és a kiírásnál eldöntheted, mit mutatsz belőlük.

**Működés:**

1. Új fájl: `vending_machine.py`. Az olcsó ital határa (400 Ft) konstans. Írd meg a `Drink` osztályt; a konstruktor egy sort kap.
2. Az adatsorok: `ásványvíz;350;14`, `szénsavas víz;350;9`, `narancslé;590;0`, `almalé;550;6`, `jeges tea;480;11`, `kóla;520;0`, `energiaital;690;3`, `kakaó;390;8`.
3. Építsd fel az objektumlistát.
4. Válaszolj sorban a hat kérdésre: hányféle ital van; hány darab ital van összesen; mennyi a készlet értéke; mennyi az italok átlagára egész forintra; hány ital fogyott el; melyek a határnál olcsóbb italok (név és ár).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet |
| Fejben ellenőrzöd a 3. választ az első két sorral | 350 · 14 + 350 · 9 = 8050 Ft; ha csak ez a két sor marad a listában, a program is ennyit ír |
| A kakaó árát 400-ra írod | a 6. válaszból kikerül: a 400 nem kisebb a határnál |
| Minden készletet 0-ra írsz | 2. válasz: 0 db; 3. válasz: 0 Ft; 5. válasz: 8 |
| Az adatsorok listáját üresre cseréled | `ZeroDivisionError` a 4. kérdésnél: az üres lista esetét itt is kezelni kell |

**Továbbfejlesztési lehetőségek:**

- Új kérdés: hány ital drágább az átlagárnál?
- Új kérdés: az italok hány százaléka kapható (van belőle készleten)?
- Vásárlás: a program kérje be egy ital nevét. Ha van ilyen, és van belőle készleten, csökkentse a készletét eggyel, és írja ki az új értéket; különben közölje, mi a gond.

---

## 10.5 Bolygók

**Cél:** a Naprendszer nyolc bolygójának adatai (név, típus, egyenlítői átmérő kilométerben, átlaghőmérséklet Celsius-fokban) adatsorokban állnak. A program a 09. fejezet algoritmusaival öt kérdésre válaszol.

**Minta kimenet:**

```text
1. A legnagyobb bolygó: Jupiter (142984 km)
2. A leghidegebb bolygó: Neptunusz (-200 fok)
3. Van 0 és 100 fok közötti átlaghőmérsékletű bolygó.
4. A bolygók típusai: kőzetbolygó, gázóriás, jégóriás
5. Melyik bolygót keresed? «Mars»
   Mars: kőzetbolygó, átmérője 6792 km
```

> **Új elem: a szélsőérték maga az objektum**
>
> A 9.2 feladatban azért jegyezted meg az indexet, mert abból a többi adat is elérhető volt. Objektumlistánál van egyszerűbb út: jegyezd meg **magát az objektumot**. Az összehasonlítás egy attribútum szerint történik, de a megjegyzett objektumnak minden adata kéznél van:
>
> ```python
> largest: Planet = planets[0]
> for planet in planets:
>     if planet.diameter > largest.diameter:
>         largest = planet
>
> print(largest.name, largest.diameter)
> ```
>
> Ezért kérdezheti a feladat a legnagyobb átmérőjű bolygó **nevét**: a szélsőértéket az egyik attribútum szerint keresed, a választ egy másik attribútum adja. Az indexet megjegyző változat (9.2 feladat) objektumlistán is ugyanúgy működik, a vizsgán bármelyik jó.

> **Jó tudni: a változó nem másolat**
>
> A `largest = planet` értékadás nem másolja le a bolygót: a `largest` ugyanannak az objektumnak egy **másik neve**. Ha a `largest` egyik attribútumát módosítanád, a listában lévő bolygó is megváltozna, hiszen a kettő ugyanaz.

**Működés:**

1. Új fájl: `planets.py`. Írd meg a `Planet` osztályt négy attribútummal: `name`, `kind`, `diameter`, `temperature`.
2. Az adatsorok: `Merkúr;kőzetbolygó;4879;167`, `Vénusz;kőzetbolygó;12104;464`, `Föld;kőzetbolygó;12756;15`, `Mars;kőzetbolygó;6792;-65`, `Jupiter;gázóriás;142984;-110`, `Szaturnusz;gázóriás;120536;-140`, `Uránusz;jégóriás;51118;-195`, `Neptunusz;jégóriás;49528;-200`.
3. Válaszolj sorban: melyik a legnagyobb átmérőjű bolygó; melyik a leghidegebb; van-e olyan, amelynek az átlaghőmérséklete 0 és 100 fok közé esik; milyen típusú bolygók vannak (mindegyik típus egyszer); végül kérj be egy bolygónevet, és írd ki a típusát és az átmérőjét, vagy azt, hogy nincs ilyen nevű bolygó.
4. A kereséshez a 9.6 feladat mintáját használd: az index −1-ről indul.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A keresett bolygó `Mars` | a minta kimenet |
| A keresett bolygó `Plútó` | `Nincs ilyen nevű bolygó.` |
| A keresett bolygó `Merkúr`, majd `Neptunusz` | mindkettő megvan: a lista első és utolsó eleme |
| A Föld sorát ideiglenesen kiveszed | a 3. válasz: nincs ilyen bolygó; a többi válasz nem változik |
| A 2. kérdés feltételében `>` marad | a legmelegebb bolygót kapod: Vénusz (464 fok) |
| A hőmérsékletnél kihagyod az `int()` átalakítást | a VS Code aláhúzza a sort; futtatva a 2. válasz hibás (Jupiter), mert a szövegek összehasonlítása betűrend szerint megy, a 3. kérdésnél pedig `TypeError` állítja le a programot |

**Továbbfejlesztési lehetőségek:**

- Új kérdés: melyik a legkisebb kőzetbolygó? (Feltételes szélsőérték: 9.9 feladat.)
- Új kérdés: hányszor nagyobb a legnagyobb bolygó átmérője a Földénél, egy tizedesjegyre?
- A keresés ne különböztesse meg a kis- és a nagybetűt.
- Írd ki típusonként a bolygók számát.

Az adatok forrása: [NASA Planetary Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/).

---

## 10.6 Számított adat

**Cél:** egy sportegyesület tagjainak adatsora a nevet, a születési évet és a belépés évét tartalmazza. Az életkort és a tagság hosszát az objektum maga számolja ki. A program kiírja a tagokat, megszámolja az ifjúsági (18 év alatti) tagokat, és megnevezi a legidősebbet.

**Minta kimenet:**

```text
Kiss Dóra: 16 éves, 4 éve tag
Nagy Bence: 28 éves, 7 éve tag
Tóth Lili: 17 éves, 2 éve tag
Varga Máté: 41 éves, 11 éve tag
Szabó Anna: 18 éves, 5 éve tag
Horváth Gergő: 54 éves, 11 éve tag
Ifjúsági tagok száma: 2
A legidősebb tag: Horváth Gergő (54 éves)
```

> **Új elem: metódus**
>
> Az osztályba függvényt is írhatsz: ez a **metódus** (method). Olyan, mint bármely függvény, csak az osztályon belül áll, egy szinttel beljebb, és az első paramétere a `self`, amelyen keresztül eléri az objektum attribútumait:
>
> ```python
> class Member:
>     def __init__(self, row: str) -> None:
>         parts: list[str] = row.strip().split(";")
>         self.name: str = parts[0]
>         self.birth_year: int = int(parts[1])
>         self.join_year: int = int(parts[2])
>
>     def age(self) -> int:
>         return CURRENT_YEAR - self.birth_year
> ```
>
> A metódust az objektumon hívod, ponttal és zárójelpárral: `member.age()`. A `self` helyére a Python azt az objektumot teszi, amelyiken a hívás történt, ezért minden tag a saját életkorát adja vissza.
>
> Metódust eddig is használtál: az `upper()` a szöveg, az `append()` a lista metódusa. Most a saját típusodnak írsz ilyet. Az osztályon belül a metódusok között egy üres sor áll. Metódus másik metódust is hívhat, szintén a `self` segítségével: `self.age()`.

> **Jó tudni: mit tárolj, és mit számolj?**
>
> Az életkor a születési évből **kiszámítható**, ezért nem tároljuk külön attribútumban. Ha tárolnád, jövőre minden adat elavulna; a metódus viszont mindig az aktuális évhez számol. A szabály: amit a meglévő adatokból ki lehet számolni, azt ne tárold, hanem számold.

**Működés:**

1. Új fájl: `members.py`. Két konstans: az aktuális év (2026) és a nagykorúság határa (18).
2. Írd meg a `Member` osztályt három metódussal: `age() -> int`, `membership_years() -> int` (a belépés óta eltelt évek), `is_junior() -> bool` (igaz, ha a tag fiatalabb a határnál; használja az `age()` metódust).
3. Az adatsorok: `Kiss Dóra;2010;2022`, `Nagy Bence;1998;2019`, `Tóth Lili;2009;2024`, `Varga Máté;1985;2015`, `Szabó Anna;2008;2021`, `Horváth Gergő;1972;2015`.
4. Írd ki minden tag nevét, életkorát és azt, hány éve tag.
5. Számold meg az ifjúsági tagokat, és keresd meg a legidősebb tagot.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet; Szabó Anna 18 éves, ő már nem ifjúsági tag |
| Az aktuális évet 2027-re írod | mindenki egy évvel idősebb, és már csak egy ifjúsági tag van |
| A hívásból lemarad a zárójelpár: `member.age` | a szám helyén `<bound method Member.age of …>` jelenik meg: a metódust megnevezted, de nem hívtad meg |
| A metódus fejéből kihagyod a `self` paramétert | a hívásnál `TypeError`: a metódus 0 argumentumot vár, de egyet kapott (magát az objektumot) |
| A metódusban `self.birth_year` helyett `birth_year` áll | a VS Code aláhúzza; futtatva `NameError` |

**Továbbfejlesztési lehetőségek:**

- A tagdíj az ifjúsági tagoknak havi 6000 Ft, a többieknek 9000 Ft. Írj `monthly_fee() -> int` metódust, és számold ki az egyesület havi tagdíjbevételét.
- Írj `summary() -> str` metódust, amely a kiírandó sort adja vissza, és használd a főprogramban.
- Az aktuális évet ne konstansból vedd: a `datetime` modul megadja. Nézz utána a `date.today().year` kifejezésnek.

---

## 10.7 Lejátszási lista

**Cél:** az osztályt most nem te írod: készen kapod egy külön modulban, és csak használod. A program egy lejátszási lista dalaiból objektumlistát épít, kiírja a dalokat, majd megadja a teljes játékidőt, a négy percnél hosszabb dalok számát és a leghosszabb dalt.

**Minta kimenet:**

```text
3:35  Hajnali vonat (Kék Lámpa)
3:07  Esőnap (Kék Lámpa)
4:14  Tizenhét (Zajszint)
3:21  Papírhajó (Luca és a Szél)
5:12  Nem alszom (Zajszint)
2:58  Balaton, szia (Luca és a Szél)
4:03  Utolsó busz (Kék Lámpa)
3:16  Csendes zóna (Zajszint)
Összesen: 29 perc 46 másodperc
4 percnél hosszabb: 3 dal
A leghosszabb: Nem alszom (5:12)
```

> **Új elem: készen kapott osztály használata**
>
> Az osztály ugyanúgy állhat külön modulban, mint a függvény (7.6 feladat), és ugyanúgy hozod be:
>
> ```python
> from song import Song
> ```
>
> A modul neve a fájlnév ([`song.py`](data/song.py)), kisbetűvel; az osztályé nagybetűvel kezdődik. A fájlnak a programod mappájában kell lennie.
>
> A kapott osztályt nem kell sorról sorra értened, és nem is szabad átírnod. Három dolgot olvass ki belőle, mielőtt használod:
>
> | Mit keresel? | Hol találod? | A `Song` osztályban |
> |---|---|---|
> | Mit vár a konstruktor? | az `__init__` paraméterei | egy adatsort: `cím;előadó;hossz másodpercben;megjelenés éve` |
> | Milyen adatai vannak egy objektumnak? | a `self.` kezdetű sorok | `title: str`, `artist: str`, `seconds: int`, `year: int` |
> | Mit tud az objektum? | a többi `def` sor | `length_text() -> str`: a hossz `perc:másodperc` alakban; `is_longer_than(minutes: int) -> bool` |
>
> A szerkesztő is segít: ha az objektum neve után pontot írsz (`song.`), a VS Code felsorolja az attribútumait és a metódusait.
>
> A vizsgán és a munkában is gyakori, hogy más által megírt osztállyal dolgozol. A dolgod ilyenkor ugyanaz, mint a `str` vagy a `list` esetében: tudnod kell, mit kínál, de azt nem, hogyan csinálja.

**Működés:**

1. Hozz létre egy új mappát `playlist` néven, nyisd meg a VS Code-ban, és másold bele a jegyzet `data` mappájából a `song.py` fájlt. Nyisd meg, és keresd meg benne a fenti táblázat három sorát.
2. Új fájl ugyanebben a mappában: `playlist.py`. Az első sora az `import`. A „hosszú dal” határa (4 perc) legyen konstans.
3. Az adatsorok: `Hajnali vonat;Kék Lámpa;215;2019`, `Esőnap;Kék Lámpa;187;2021`, `Tizenhét;Zajszint;254;2018`, `Papírhajó;Luca és a Szél;201;2022`, `Nem alszom;Zajszint;312;2020`, `Balaton, szia;Luca és a Szél;178;2023`, `Utolsó busz;Kék Lámpa;243;2024`, `Csendes zóna;Zajszint;196;2025`.
4. Építsd fel az objektumlistát, és írd ki a dalokat: a hossz (a `length_text()` metódussal), a cím, zárójelben az előadó.
5. Add össze a dalok hosszát, és írd ki percben és másodpercben.
6. Számold meg a határnál hosszabb dalokat az `is_longer_than()` metódussal.
7. Keresd meg a leghosszabb dalt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet; fejben: 1786 másodperc = 29 perc 46 másodperc |
| A határt 3 percre írod | 7 dal hosszabb: csak a „Balaton, szia” (2:58) nem |
| Kitörlöd az `import` sort | a VS Code aláhúzza a `Song` nevet; futtatva `NameError` |
| A `song.py` fájlt áthelyezed egy másik mappába | `ModuleNotFoundError`: a modult a program a saját mappájában keresi |
| Az egyik adatsorból kitörlöd az évszámot | `IndexError`; a hibaüzenet utolsó előtti sorai a `song.py` fájlra mutatnak, a hiba mégis a te adatodban van |
| `print(songs[0].length_text)` zárójelpár nélkül | `<bound method Song.length_text of …>`: a metódust megnevezted, de nem hívtad meg |

**Továbbfejlesztési lehetőségek:**

- Kérj be egy előadót, és írd ki a dalait; ha nincs tőle dal a listán, azt közöld.
- Melyik a legújabb dal? Használd a `year` attribútumot.
- Hányféle előadó szerepel a listán (9.7 feladat)?
- Írj saját modult `pet.py` néven egy `Pet` osztállyal, add oda a padtársadnak, és kérd el az övét: a másik osztályát csak a fenti három kérdés alapján használd.

---

## 10.8 Focicsapat

**Cél:** a fejezet záró feladata. Egy futballcsapat keretének adatsorai: mezszám, név, poszt, születési év, szerzett gólok száma. A program öt kérdésre válaszol.

**Minta kimenet:**

```text
1. A keret létszáma: 12 fő
2. Az átlagéletkor: 25.5 év
3. A legtöbb gólt szerezte: Hegedűs Noel (12)
4. A játékosok 66.7%-a szerzett gólt.
5. Mezszám: «10»
   Vincze Olivér, középpályás, 30 éves
```

> **Új elem: a harmadik vizsgafeladat váza**
>
> A fejezet elemeiből összeállt a szerkezet, amelyre a vizsgafeladat épül. A sorrend kötött, mert minden rész az előtte állóra hivatkozik:
>
> 1. **konstansok**;
> 2. **az osztály**: a konstruktor szétszedi a sort, a metódusok számolnak;
> 3. **az objektumlista felépítése** a sorokból;
> 4. **a kérdések** egyenként, sorszámozva: mindegyik egy algoritmus, saját ciklussal és eredményváltozóval.
>
> Az osztály megírása előtt nézd meg az adatsor egy sorát, és írd fel: melyik adat hányadik, és melyik szám. Ha a konstruktor hibás, minden kérdés hibás lesz, ezért az objektumlista felépítése után az első objektum adatait érdemes próbaképpen kiírni.

**Működés:**

1. Új fájl: `football_team.py`. Az aktuális év (2026) konstans.
2. Írd meg a `Player` osztályt öt attribútummal és egy `age()` metódussal.
3. Az adatsorok: `1;Fekete Áron;kapus;1997;0`, `3;Lakatos Bálint;védő;2001;1`, `4;Simon Kristóf;védő;1995;0`, `5;Balogh Dániel;védő;2003;2`, `6;Papp Zalán;középpályás;1999;4`, `8;Kocsis Márk;középpályás;2004;3`, `10;Vincze Olivér;középpályás;1996;7`, `11;Hegedűs Noel;csatár;2002;12`, `14;Sipos Barnabás;csatár;2005;5`, `17;Bodnár Ádám;védő;1998;0`, `21;Major Levente;csatár;2000;9`, `22;Orsós Milán;kapus;2006;0`.
4. Válaszolj sorban: hány játékos van a keretben; mennyi az átlagéletkor egy tizedesjegyre; ki szerezte a legtöbb gólt, és mennyit; a játékosok hány százaléka szerzett legalább egy gólt; végül kérj be egy mezszámot, és írd ki a játékos nevét, posztját és életkorát, vagy azt, hogy nincs ilyen mezszámú játékos.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A bekért mezszám `10` | a minta kimenet |
| A bekért mezszám `9` | `Nincs ilyen mezszámú játékos.` |
| A bekért mezszám `1`, majd `22` | Fekete Áron, illetve Orsós Milán: a lista két vége |
| A mezszámnál a konstruktorból kimarad az `int()` | minden mezszámra „nincs ilyen” a válasz: a `"10"` szöveg nem egyenlő a 10 számmal. A VS Code a konstruktor sorát aláhúzza |
| Fejben ellenőrzöd a 4. választ | 12 játékosból 8 szerzett gólt: 66.7% |
| Hegedűs Noel góljait 9-re írod | a 3. válasz továbbra is ő: holtversenynél az első marad |

**Továbbfejlesztési lehetőségek:**

- Új kérdés: milyen posztok vannak a keretben, és melyiken hány játékos?
- Új kérdés: ki a legfiatalabb gólszerző? Ez feltételes szélsőérték.
- Új kérdés: hány gólt szereztek összesen a védők?
- Az 5. kérdésben a mezszám bekérését a 7.5 feladat `read_int()` függvénye végezze.

---

## Összefoglalás

- Az osztály saját típus, tervrajz; az objektum a tervrajz alapján elkészült példány. Az osztály neve nagybetűvel kezdődik (`Product`).
- A konstruktor neve `__init__`, és a példányosításkor fut le. A `self` az éppen készülő objektum; a `self.name` az objektum attribútuma.
- Példányosítás: `Product("füzet", 450, 120)`. Az attribútumot ponttal éred el: `product.price`.
- A vizsgán a konstruktor egy adatsort kap: `strip()`, `split(";")`, majd az attribútumok sorban, a számok átalakítva.
- Az objektumok listába kerülnek (`list[Product]`). Az algoritmusok ugyanazok, mint a 08. és a 09. fejezetben, csak a feltételben és a számításban attribútum áll.
- Szélsőértéknél magát az objektumot jegyezzük meg, így minden adata kéznél van. A változó nem másolat: ugyanarra az objektumra mutat.
- A metódus az osztályba írt függvény, az első paramétere a `self`; a hívása: `member.age()`. Amit a meglévő adatokból ki lehet számolni, azt ne tárold, hanem számold.
- A készen kapott osztályt importálod (`from song import Song`). Elég tudnod, mit vár a konstruktor, és milyen attribútumai, metódusai vannak.
- A program felépítése: konstansok, osztály, az objektumlista felépítése, majd a kérdések egyenként.

A fejezet mintái egy programban:

```python
CURRENT_YEAR: int = 2026


class Car:
    def __init__(self, row: str) -> None:        # konstruktor
        parts: list[str] = row.strip().split(";")
        self.brand: str = parts[0]               # attribútumok
        self.year: int = int(parts[1])
        self.price: int = int(parts[2])

    def age(self) -> int:                        # metódus
        return CURRENT_YEAR - self.year


ROWS: list[str] = [
    "Opel;2014;2350",
    "Suzuki;2019;3890",
    "Ford;2011;1990",
]

cars: list[Car] = []                             # objektumlista
for row in ROWS:
    cars.append(Car(row))                        # példányosítás

for car in cars:
    print(f"{car.brand}: {car.age()} éves, {car.price} ezer Ft")

cheapest: Car = cars[0]                          # a szélsőérték objektum
for car in cars:
    if car.price < cheapest.price:
        cheapest = car
print(f"A legolcsóbb: {cheapest.brand}")
```

## Mit ír ki?

Előbb írd fel papírra, milyen adatai vannak a négy objektumnak, utána válaszolj.

```python
class Box:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.label: str = parts[0]
        self.width: int = int(parts[1])
        self.height: int = int(parts[2])

    def area(self) -> int:
        return self.width * self.height


ROWS: list[str] = ["kicsi;2;3", "lapos;10;1", " nagy;6;5\n", "kocka;4;4"]

boxes: list[Box] = []
for row in ROWS:
    boxes.append(Box(row))

print("A:", len(boxes), boxes[1].label)
print("B:", boxes[0].width + boxes[0].height)
print("C:", boxes[2].label, boxes[2].area())

total: int = 0
for box in boxes:
    total += box.area()
print("D:", total)

count: int = 0
for box in boxes:
    if box.width == box.height:
        count += 1
print("E:", count)

largest: Box = boxes[0]
for box in boxes:
    if box.area() > largest.area():
        largest = box
print("F:", largest.label)

boxes[0].width = 20
print("G:", boxes[0].area(), largest.label)

other: Box = boxes[3]
other.height = 1
print("H:", boxes[3].area())
```

## Kapott program: a panzió szobái

A [`rooms.py`](data/rooms.py) fájl a jegyzet `data` mappájában van. Másold a `ch10` mappádba, és futtasd le néhányszor, mielőtt bármit átírsz.

```python
# Kapott program a 10. fejezethez: egy panzió szobái.
class Room:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.number: int = int(parts[0])
        self.beds: int = int(parts[1])
        self.price: int = int(parts[2])


ROWS: list[str] = [
    "101;2;18000",
    "102;2;19500",
    "103;4;29000",
    "201;1;12000",
    "202;3;24000",
    "203;4;31000",
]

rooms: list[Room] = []
for row in ROWS:
    rooms.append(Room(row))

for room in rooms:
    print(f"{room.number}. szoba: {room.beds} ágy, {room.price} Ft/éj")

total_beds: int = 0
for room in rooms:
    total_beds += room.beds
print(f"Férőhelyek száma: {total_beds}")
```

**Előbb értsd meg:**

1. Hány attribútuma van egy `Room` objektumnak, és melyik milyen típusú?
2. Mit ír ki a `print(rooms[2].beds)` és a `print(rooms[-1].number)` sor? Tippelj, utána próbáld ki.
3. Mi történik, ha az egyik adatsorból kitörlöd az árat?

**Módosítsd:**

1. Az adatsorok kapjanak negyedik mezőt: van-e a szobának erkélye (`igen` vagy `nem`). Erkélyes a 102-es, a 103-as és a 203-as szoba. Az osztályban ez `has_balcony: bool` attribútum legyen. Az erkélyes szobák sorának végén jelenjen meg: `, erkélyes`.
2. Írj `price_per_bed() -> int` metódust egész osztással (10.6 feladat), és az eredményét írd ki a szobák mellé.
3. Melyik szoba a legolcsóbb egy ágyra számítva (10.5 feladat)?
4. Kérd be, hány fő érkezik, és sorold fel azokat a szobákat, amelyekben van legalább ennyi ágy. Ha nincs ilyen szoba, a program ezt közölje.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a 103-as szoba sora: `103. szoba: 4 ágy, 29000 Ft/éj (7250 Ft/ágy), erkélyes`; a 101-es sorában nincs erkély |
| Az ágyanként legolcsóbb szoba | a 103-as (7250 Ft/ágy) |
| `3` fő érkezik | megfelel a 103-as, a 202-es és a 203-as szoba |
| `5` fő érkezik | `Nincs elég nagy szoba.` |
| `1` fő érkezik | mind a hat szoba megfelel |
| Az egyik sorban az erkély mezője `Igen` (nagy kezdőbetűvel) | a szoba nem számít erkélyesnek: a két szöveg nem egyezik. Hogyan tennéd érzéketlenné a nagybetűre (3.6 feladat)? |


## Gyakorló feladatok

A feladatok egymásra épülnek: egy albérletkereső oldal hirdetéseivel dolgozol. Egy hirdetés adatai: kerület, alapterület négyzetméterben, szobák száma, havi bérleti díj ezer forintban.

1. **Osztály.** Írj `Flat` osztályt négy attribútummal; a konstruktor a négy adatot külön paraméterként kapja. Hozz létre két lakást, és írd ki az adataikat.
2. **Sorból objektum.** Írd át a konstruktort úgy, hogy egy adatsort kapjon, és építs objektumlistát ezekből a sorokból: `XI;54;2;280`, `XIII;38;1;210`, `VIII;62;3;260`, `XI;45;2;250`, `III;71;3;300`, `XIII;52;2;290`, `VIII;29;1;170`, `XIV;48;2;230`.
3. **Kínálat.** Hány hirdetés van, és mennyi az átlagos bérleti díj?
4. **A legnagyobb.** Melyik kerületben van a legnagyobb alapterületű lakás, és mennyibe kerül?
5. **Kétszobások.** Hány kétszobás lakás van, és ez a kínálat hány százaléka?
6. **Négyzetméterár.** Írj `price_per_sqm() -> float` metódust (a bérleti díj forintban, osztva az alapterülettel), és keresd meg a négyzetméterre vetítve legolcsóbb lakást.
7. **Keret.** Kérj be egy összeget (ezer forintban), és sorold fel azokat a lakásokat, amelyek beleférnek. Ha egy sem, ezt írd ki.
8. **Kerületek.** Mely kerületekben van kiadó lakás? Mindegyik egyszer szerepeljen.
9. **Keresés.** Kérj be egy kerületet, és írd ki az első ottani lakás adatait, vagy azt, hogy abban a kerületben nincs hirdetés.
10. **Saját téma.** Találj ki saját adatsort (zeneszámok, receptek, edzések, filmek): legalább négy mező, köztük legalább két szám, és legalább nyolc sor. Írj hozzá osztályt, és fogalmazz meg öt kérdést úgy, hogy legalább négy különböző algoritmus kelljen hozzájuk. Cseréld ki a feladatodat egy társaddal.

> **Vizsgaszemmel.** A 2026-os javítási útmutató a harmadik részfeladatban a sorok feldarabolására 1, az adatok megfelelő szerkezetben való tárolására 2 pontot adott. A jegyzet és a kiegészítők pontozótáblái is ezt követik.
>
> - Az útmutató más szerkezetet is elfogad, de objektumlistával minden kérdés ugyanarra a mintára megoldható.
> - A konstruktort írd meg a legnagyobb gonddal: számold meg a mezőket, alakítsd át a számokat, és ellenőrizd az első objektum kiírásával, mielőtt a kérdésekhez fogsz.
> - Az osztály és az attribútumok neve legyen beszédes, angol. A kiírás szövege pontosan az, amit a feladatlap kér.

---

# 11 – Fájlkezelés

| | |
|---|---|
| **Témakör** | szöveges fájl olvasása (`open()`, `with`, kódolás); beolvasás soronként, `readline()`, `readlines()`; fájlból objektumlista; mezők tisztítása a konstruktorban; lista egy mezőn belül; logikai adat a fájlban; írás fájlba (`"w"`, `write()`), hozzáfűzés (`"a"`); `FileNotFoundError` |
| **Előfeltétel** | 10. fejezet: osztály, sort feldolgozó konstruktor, objektumlista, metódus; 08–09. fejezet: a nyolc algoritmus; 05–06. fejezet: `strip()`, `split()`, `replace()`, szeletelés |
| **Törzsfeladatok** | 11.1, 11.2, 11.3, 11.4, 11.6, 11.8 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |
| **Forrás** | a 11.1, 11.6 és 11.7 feladat Molnár Judit Zita feladatai alapján készült |

Eddig minden adat a programba volt írva, vagy a felhasználó gépelte be. A valódi programok adatai **fájlokban** élnek: a program futása előtt is megvannak, és utána is megmaradnak. Ebben a fejezetben megtanulod beolvasni egy szöveges fájl sorait, és az eredményeidet fájlba írni.

Az osztályt és az algoritmusokat már ismered, így ezzel a fejezettel teljes az alapvizsga harmadik részfeladatához szükséges tudás. A vizsgán az adatfájlt készen kapod: UTF-8 kódolású szöveges fájl, soronként egy adatsorral, a mezők között pontosvesszővel, fejléc nélkül.

A fejezet adatfájljai a jegyzet `data` mappájában vannak. Másold őket a `ch11` mappádba, a programjaid mellé. Egyetlen kivétel a `names.txt`: ezt a 11.1 feladatban te magad írod meg, a kész változat csak ellenőrzésre van ott.

**Olvasnivaló a fejezethez:** [Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files) (a hivatalos Python-oktatóanyagból, angolul).

---

## 11.1 Névsor

**Cél:** a program beolvas egy névsort egy szöveges fájlból egy listába, majd sorszámozva kiírja.

**Minta kimenet:**

```text
A névsorban 8 név van.
1. Kiss Dóra
2. Nagy Bence
3. Tóth Lili
4. Varga Máté
5. Szabó Anna
6. Horváth Gergő
7. Molnár Zsófia
8. Balogh Ádám
```

Az adatfájlt, a `names.txt`-t ehhez a feladathoz te készíted el; a módját a „Működés” első lépése írja le.

> **Új elem: szöveges fájl olvasása**
>
> ```python
> names: list[str] = []
> with open("names.txt", encoding="utf-8") as file:
>     for line in file:
>         names.append(line.strip())
> ```
>
> - Az `open()` megnyitja a fájlt. Az első argumentum a fájl neve, az `encoding="utf-8"` a kódolása: ez mondja meg, hogyan kell az ékezetes betűket értelmezni.
> - A `with … as file:` a megnyitott fájlnak nevet ad, és **blokkot nyit**. A fájl a blokk végéig van nyitva; amikor a blokk véget ér, a Python magától **lezárja**, akkor is, ha közben hiba történt.
> - A megnyitott fájl bejárható: a `for` minden körben a következő **sort** adja, szövegként.
> - Minden sor végén ott van a sortörés (`\n`), ezért az első lépés szinte mindig a `strip()`.
>
> A `with` és a `for` sorában létrejövő változók mellé nem írunk típust; a `file` egy megnyitott fájl, a `line` egy `str`.
>
> A beolvasott adatok a listában vannak, ezért a feldolgozás már a `with` blokk **után**, a blokkon kívül áll: a fájlra addigra nincs szükség.

> **Jó tudni: hol legyen a fájl?**
>
> A fájlnevet a Python ahhoz a mappához viszonyítja, amelyben a terminál áll: ez a VS Code-ban megnyitott mappa. Ha az adatfájl ebben a mappában van a programmal együtt, elég a puszta fájlnév. Ha a program nem találja, `FileNotFoundError` hibával áll le. Ilyenkor három dolgot nézz meg: jó mappát nyitottál-e meg a VS Code-ban; pontosan egyezik-e a név; és nem lett-e a fájl neve `names.txt.txt` (a Windows alapbeállításban elrejti a kiterjesztést, a VS Code fájllistája viszont a teljes nevet mutatja).

> **Jó tudni: kódolás és a régebbi írásmód**
>
> Az `encoding="utf-8"` argumentumot mindig írd ki. Ha kimarad, a Python a rendszer beállítása szerint olvas, és Windowson, a Python régebbi verzióival az ékezetes betűk elromolhatnak: `Tóth` helyett `TĂłth` jelenik meg, vagy a program `UnicodeDecodeError` hibával leáll.
>
> Régebbi programokban a `with` nélküli alakkal is találkozol: `file = open(…)`, a végén pedig `file.close()`. Ugyanazt csinálja, de a lezárás könnyen kimarad, ezért a jegyzet mindenütt a `with` blokkot használja.

> **Háttér: mi van egy fájlban?**
>
> Minden fájl számok sorozata. A legkisebb egység a **bit** (0 vagy 1), nyolc bitből áll egy **bájt** (byte), amely 256-féle értéket vehet fel. A szöveges fájlban ezek a számok betűket jelentenek, a kódolás szabályai szerint; egy kép vagy egy PDF bájtjai mást, ezért látsz zagyvaságot, ha szövegként nyitod meg őket.
>
> UTF-8 kódolásban az angol betűk egy, a magyar ékezetes betűk két bájtot foglalnak. A `names.txt` mérete ezért nagyobb, mint a benne lévő karakterek száma.

**Működés:**

1. A VS Code-ban hozz létre új fájlt `names.txt` néven a `ch11` mappában, és írd bele a minta nyolc nevét, soronként egyet. A VS Code alapértelmezés szerint UTF-8 kódolással ment; ezt az állapotsor jobb oldalán ellenőrizheted.
2. Új fájl: `names.py`. A fájl neve legyen konstans (`FILE_NAME`).
3. Olvasd be a neveket egy listába a fenti minta szerint.
4. A `with` blokk után írd ki a nevek számát, majd a neveket sorszámozva.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet |
| A konstansban elírod a fájl nevét (`nevek.txt`) | `FileNotFoundError`; a hibaüzenet végén ott a keresett név |
| Kiveszed a `strip()` hívást | minden név után üres sor jelenik meg: a sor végi sortörés és a `print()` sortörése együtt |
| A `names.txt` végére beszúrsz egy üres sort | 9 „név”, az utolsó üres |
| A kiíró ciklust a `with` blokkon belülre húzod be | ugyanaz az eredmény; mégis a blokkon kívül a helye, mert a fájlra ott már nincs szükség |
| A `with` blokk után megpróbálsz olvasni: `file.readline()` | `ValueError`: a fájl már le van zárva |

**Továbbfejlesztési lehetőségek:**

- Az üres sorok ne kerüljenek a listába: csak azt a sort add hozzá, amely a `strip()` után nem üres szöveg.
- Írd ki a névsort ábécérendben.
- A program kérjen be egy nevet, és mondja meg, szerepel-e a névsorban, és hányadik helyen.

---

## 11.2 Mérések

**Cél:** a [`measurements.txt`](data/measurements.txt) fájl első sora a mérés leírása, a többi sorban egy-egy hőmérséklet áll. A program beolvassa a számokat, és kiírja a leírást, a mérések számát, az átlagot és a fagyos napok számát.

A fájl első négy sora:

```text
Győr, napi középhőmérséklet, 14 nap
6.5
7.2
4.8
```

**Minta kimenet:**

```text
Győr, napi középhőmérséklet, 14 nap
Mérések száma: 14
Átlag: 3.5 fok
Fagyos napok száma: 3
```

> **Új elem: `readline()` és számok beolvasása**
>
> A `readline()` metódus **egyetlen sort** olvas be, és a fájl megjegyzi, hol tart: a következő olvasás a következő sortól folytatódik. Így lehet a fájl első, eltérő sorát külön kezelni:
>
> ```python
> temperatures: list[float] = []
> with open(FILE_NAME, encoding="utf-8") as file:
>     title: str = file.readline().strip()
>     for line in file:
>         if line.strip() != "":
>             temperatures.append(float(line))
> ```
>
> A fájlból érkező adat mindig szöveg, a számokat át kell alakítani. Az `int()` és a `float()` a sor végi sortörést magától levágja, az üres sorral viszont nem tud mit kezdeni (`ValueError`), ezért az üres sorokat a feltétel kihagyja.

> **Jó tudni: négyféle olvasás**
>
> | Forma | Mit ad? | Mikor jó? |
> |---|---|---|
> | `for line in file:` | soronként egy `str` | szinte mindig: ez az alapeset |
> | `file.readline()` | a következő sor | ha egy sort (például az elsőt) külön kell kezelni |
> | `file.readlines()` | az összes hátralévő sor listája (`list[str]`) | ha a sorokra indexszel is szükséged van |
> | `file.read()` | a teljes hátralévő tartalom egyetlen `str` | ha nem sorokkal, hanem a teljes szöveggel dolgozol |
>
> Mind a négy ott folytatja, ahol az előző olvasás abbahagyta, és a sorok végén meghagyja a sortörést.

**Működés:**

1. Másold a `measurements.txt` fájlt a `ch11` mappába. Új fájl: `measurements.py`.
2. Olvasd be az első sort külön változóba, a többit számként egy listába; az üres sorokat hagyd ki.
3. A `with` blokk után számold ki az átlagot (összegzés) és a fagyos napok számát (megszámlálás).
4. Írd ki a négy adatot; az átlagot egy tizedesjegyre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet |
| Kiveszed a `readline()` sort | `ValueError`: az első sor nem szám |
| A fájl végére két üres sort szúrsz be | az eredmény nem változik |
| Ugyanezzel a fájllal kiveszed az üres sorok vizsgálatát | `ValueError` az üres sornál |
| A ciklust lecseréled erre: `lines: list[str] = file.readlines()`, és kiírod a `len(lines)` értékét | 14: a `readlines()` a fejléc utáni sorokat adja |
| A `readline()` hívást kétszer írod le egymás után | 13 mérés: a második hívás az első adatot „ette meg” |

**Továbbfejlesztési lehetőségek:**

- Írd ki a legmelegebb nap sorszámát és hőmérsékletét.
- Írd ki, hány nap telt el az első fagyos napig, vagy azt, hogy nem volt fagy.
- Olvasd be a sorokat a `readlines()` metódussal, és az átalakítást külön ciklusban végezd el.

---

## 11.3 Könyvtár

**Cél:** egy iskolai könyvtár nyilvántartása a [`library.txt`](data/library.txt) fájlban van: cím, szerző, a példányok száma és a kölcsönzések száma. A program objektumlistába olvassa a fájlt, és öt kérdésre válaszol.

A fájl első három sora:

```text
Egri csillagok;Gárdonyi Géza;6;48
A láthatatlan ember;Gárdonyi Géza;2;7
Az arany ember;Jókai Mór;5;31
```

**Minta kimenet:**

```text
1. A nyilvántartásban 18 könyv szerepel.
2. A példányok száma összesen: 73
3. A legtöbbször kölcsönzött könyv: A Pál utcai fiúk (57)
4. Ritkán kölcsönzött könyvek száma: 5
   - Gárdonyi Géza: A láthatatlan ember
   - Jókai Mór: Egy magyar nábob
   - Móricz Zsigmond: Rokonok
   - Mikszáth Kálmán: A fekete város
   - Kosztolányi Dezső: Pacsirta
5. A keresett szerző: «Jókai Mór»
   3 könyv, összesen 64 kölcsönzés
```

> **Új elem: fájlból objektumlista**
>
> A 10.3 feladat három sora alig változik: a programba írt sorok helyén a fájl áll.
>
> ```python
> books: list[Book] = []
> with open(FILE_NAME, encoding="utf-8") as file:
>     for line in file:
>         books.append(Book(line))
> ```
>
> A konstruktor ugyanaz, mint eddig: `strip()`, `split(";")`, átalakítás. A fájl minden sora egy objektum lesz, a `with` blokk végére a teljes fájl a memóriában van, a fájl pedig le van zárva. **Ez az öt sor a harmadik vizsgafeladat kezdete**, és a többi rész mind erre a listára épül.
>
> Beolvasás után rögtön ellenőrizz: a `len(books)` egyezzen a fájl sorainak számával (a VS Code a sorokat megszámozza), és az első objektum adatai az első sorral.

<p class="figure diagram"><img src="img/figures/file_to_objects.svg" alt="A library.txt első sora a split után négy darab, ezekből Book objektum készül, az objektum a books lista első eleme lesz" width="540"></p>

**Működés:**

1. Másold a `library.txt` fájlt a `ch11` mappába. Új fájl: `library.py`. Két konstans: a fájl neve és a ritka kölcsönzés határa (10).
2. Írd meg a `Book` osztályt négy attribútummal: `title`, `author`, `copies`, `loans`.
3. Olvasd be a fájlt objektumlistába.
4. Válaszolj sorban: hány könyv szerepel a nyilvántartásban; hány példány van összesen; melyik könyvet kölcsönözték a legtöbbször; melyeket kölcsönözték a határnál kevesebbszer (szerző és cím); végül kérj be egy szerzőt, és írd ki, hány könyve van, és ezeket összesen hányszor kölcsönözték, vagy azt, hogy nincs ilyen szerző a nyilvántartásban.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A keresett szerző `Jókai Mór` | a minta kimenet |
| A keresett szerző `Petőfi Sándor` | `Nincs ilyen szerző a nyilvántartásban.` |
| A keresett szerző `Ottlik Géza` | 1 könyv, összesen 11 kölcsönzés: a fájl utolsó sora is beolvasódott |
| A `library.txt` végére üres sort szúrsz be | `IndexError` a konstruktorban: az üres sorból nem lesz négy mező |
| A fájlnévből kihagyod a kiterjesztést (`library`) | `FileNotFoundError` |
| A kódolást `encoding="cp1250"` értékre írod | `UnicodeDecodeError` a beolvasás közben: a fájl UTF-8 kódolású, és az `Á` betűjét a másik kódolás nem tudja értelmezni |

**Továbbfejlesztési lehetőségek:**

- Védd ki az üres sort: a ciklusmagban csak akkor készíts objektumot, ha a sor a `strip()` után nem üres.
- Új kérdés: sorold fel a szerzőket, mindegyiket egyszer.
- Új kérdés: mely szerzőknek van legalább két könyvük a nyilvántartásban? (A 2026-os vizsgafeladatsor utolsó kérdése ilyen volt.)
- Írj `loans_per_copy() -> float` metódust, és keresd meg azt a könyvet, amelyből a kölcsönzések számához képest a legkevesebb példány van.

*Pythonosabban: kiegészítők, D.12 (`csv` modul, `pathlib`).*

---

## 11.4 Bérlista

**Cél:** egy cég bérlistája a [`payroll.txt`](data/payroll.txt) fájlban van: név, a belépés dátuma, a havi bér és a telephely. A mezők nem „tiszták”: a bérben szóköz és pénznem áll, a dátum szöveg. A program négy kérdésre válaszol.

A fájl első három sora:

```text
Kiss Dóra;2021-03-01;485 000 Ft;Győr
Nagy Bence;2018-09-15;620 000 Ft;Budapest
Tóth Lili;2023-01-10;410 000 Ft;Győr
```

**Minta kimenet:**

```text
1. A dolgozók száma: 12
2. A havi bérköltség: 6835000 Ft
   Az átlagbér: 569583 Ft
3. A legrégebbi dolgozó: Horváth Gergő (2012-02-13)
4. Melyik év belépőit keresed? «2021»
   - Kiss Dóra (Győr)
   - Szabó Anna (Szeged)
   - Vincze Olivér (Budapest)
```

> **Új elem: mezők tisztítása a konstruktorban**
>
> A fájlban az adat sokszor úgy áll, ahogy embernek szánták, és a számmá alakítás előtt meg kell tisztítani. Ez is a konstruktor dolga: a program többi része már csak tiszta, jó típusú attribútumokat lát.
>
> ```python
> salary_text: str = parts[2].replace(" Ft", "").replace(" ", "")
> self.salary: int = int(salary_text)
> self.start_date: str = parts[1]
> self.start_year: int = int(parts[1][:4])
> ```
>
> A `replace()` (5.10 feladat) a fölösleges részt üres szövegre cseréli; két hívás egymás után is írható, mert az első eredménye is szöveg. A dátumból az évet szeleteléssel veszed ki: az első négy karakter.
>
> Ugyanabból a mezőből több attribútum is készülhet: a teljes dátum szövegként megmarad a kiíráshoz, az év számként a számoláshoz.

> **Jó tudni: dátum szövegként**
>
> Az `éééé-hh-nn` alakú dátumok szövegként is helyesen hasonlíthatók össze: mivel az év áll elöl, és minden rész ugyanannyi számjegy, a betűrend szerinti sorrend megegyezik az időrenddel. A `"2012-02-13" < "2015-06-01"` feltétel igaz. Más alakú dátumoknál (például `13/02/2012`) ez nem működik: ott a részeket külön kell számmá alakítani.

**Működés:**

1. Másold a `payroll.txt` fájlt a `ch11` mappába. Új fájl: `payroll.py`.
2. Írd meg az `Employee` osztályt öt attribútummal: `name`, `start_date`, `start_year`, `salary`, `site`.
3. Olvasd be a fájlt objektumlistába.
4. Válaszolj sorban: hány dolgozó van; mennyi a havi bérköltség és az átlagbér egész forintra; ki dolgozik a legrégebben a cégnél; végül kérj be egy évszámot, és sorold fel az abban az évben belépőket a telephelyükkel, vagy írd ki, hogy abban az évben senki nem lépett be.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A bekért év `2021` | a minta kimenet |
| A bekért év `2020` | `Abban az évben senki nem lépett be.` |
| A bér tisztításából kihagyod a második `replace()` hívást | `ValueError`: a `485 000` a szóköz miatt nem alakítható számmá |
| A konstruktorban az évet így veszed ki: `parts[1][:2]` | az évszám 20 lesz mindenkinél, így egyetlen évre sincs találat |
| A 3. kérdés feltételében `>` marad | a legutóbb belépett dolgozót kapod: Balogh Ádám (2024-08-01) |

**Továbbfejlesztési lehetőségek:**

- Írj `years_at_company() -> int` metódust (az aktuális év konstans), és írd ki a 10 évnél régebben ott dolgozókat.
- Új kérdés: melyik telephelyen mennyi a bérköltség? Előbb gyűjtsd ki a telephelyeket (mindegyiket egyszer), majd mindegyikre összegezz.
- A dátumból a hónapot is vedd ki külön attribútumba, és írd ki, hányan léptek be az év első felében.

---

## 11.5 Receptek

**Cél:** a [`recipes.txt`](data/recipes.txt) fájl receptjeinek harmadik mezője maga is felsorolás: a hozzávalók vesszővel elválasztva. A program öt kérdésre válaszol, köztük arra, mit főzhetsz egy megadott hozzávalóból.

A fájl első három sora:

```text
Rántotta;10;tojás, vaj, só
Palacsinta;30;liszt, tojás, tej, só, olaj
Paprikás krumpli;45;krumpli, hagyma, paprika, kolbász, só, olaj
```

**Minta kimenet:**

```text
1. A receptek száma: 10
2. A leggyorsabb: Rántotta (10 perc)
3. A legtöbb hozzávaló: Paprikás krumpli (6 féle)
4. A különböző hozzávalók száma: 21
5. Milyen hozzávalód van? «tojás»
   - Rántotta (10 perc)
   - Palacsinta (30 perc)
   - Bundás kenyér (15 perc)
   - Rakott krumpli (75 perc)
   - Madártej (40 perc)
```

> **Új elem: lista egy mezőn belül**
>
> Ha egy mező több értéket tartalmaz, a konstruktorban egy **második** `split()` bontja szét, más elválasztóval. Az attribútum típusa ilyenkor lista:
>
> ```python
> self.ingredients: list[str] = parts[2].split(", ")
> ```
>
> Az elválasztó itt vessző **és** szóköz: nézd meg a fájlban pontosan, mi áll az értékek között. Az attribútummal ezután minden megtehető, amit a listákról tanultál:
>
> | Kifejezés | Mit ad? |
> |---|---|
> | `len(recipe.ingredients)` | hány hozzávalója van a receptnek |
> | `"tojás" in recipe.ingredients` | szerepel-e benne a tojás |
> | `for ingredient in recipe.ingredients:` | a recept hozzávalóinak bejárása |
>
> Az összes recept összes hozzávalóját **egymásba ágyazott ciklus** járja be (5.6 feladat): a külső a recepteken megy végig, a belső az éppen soron lévő recept hozzávalóin.

**Működés:**

1. Másold a `recipes.txt` fájlt a `ch11` mappába. Új fájl: `recipes.py`.
2. Írd meg a `Recipe` osztályt három attribútummal: `name`, `minutes`, `ingredients`.
3. Olvasd be a fájlt objektumlistába.
4. Válaszolj sorban: hány recept van; melyik készül el a leggyorsabban; melyikhez kell a legtöbb hozzávaló; hány különböző hozzávaló szerepel a receptekben összesen; végül kérj be egy hozzávalót, és sorold fel azokat a recepteket, amelyekben szerepel, az elkészítési idővel, vagy írd ki, hogy ezzel a hozzávalóval nincs recept.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A bekért hozzávaló `tojás` | a minta kimenet |
| A bekért hozzávaló `hal` | `Ezzel a hozzávalóval nincs recept.` |
| A bekért hozzávaló `só` | nyolc recept: a Tejbegríz és a Madártej kivételével mind |
| A második `split()` elválasztója csak vessző (`","`) | a 4. válasz 25 lesz, és a `tojás` keresésére csak a Rántotta jön ki: a többi receptben a hozzávaló neve szóközzel kezdődik (`" tojás"`) |
| A 3. kérdés feltételében `>=` áll | Gulyásleves: neki is hat hozzávalója van, és ő a későbbi |

**Továbbfejlesztési lehetőségek:**

- A második `split()` legyen érzéketlen a szóközökre: bonts vessző mentén, és minden darabról vágd le a szóközöket a `strip()` metódussal.
- Új kérdés: melyik hozzávaló szerepel a legtöbb receptben?
- Kérj be egy időt percben, és sorold fel azokat a recepteket, amelyek ennyi idő alatt elkészülnek.
- Kérj be két hozzávalót, és keresd meg azokat a recepteket, amelyekben mindkettő szerepel.

---

## 11.6 Nagybetűsítő

**Cél:** a program beolvassa a [`names.txt`](data/names.txt) névsorát, és csupa nagybetűvel egy új fájlba írja.

**Minta kimenet:**

```text
8 név kiírva ide: names_upper.txt
```

A létrejött `names_upper.txt` első három sora:

```text
KISS DÓRA
NAGY BENCE
TÓTH LILI
```

> **Új elem: írás fájlba**
>
> ```python
> with open(TARGET_FILE, "w", encoding="utf-8") as file:
>     for name in names:
>         file.write(name.upper() + "\n")
> ```
>
> - Az `open()` második argumentuma a **mód**. A `"w"` (write) írásra nyitja meg a fájlt; ha a fájl még nem létezik, létrehozza. Ha a mód kimarad, a fájl olvasásra nyílik meg, ahogy eddig.
> - A `write()` metódus **egyetlen szöveget** vár, és pontosan azt írja ki, amit kap: sortörést nem tesz a végére, ezt neked kell hozzáfűznöd (`"\n"`). Számot előbb szöveggé kell alakítani, a legegyszerűbben f-stringgel.
> - A fájl a `with` blokk végén záródik le; az adat csak ekkor kerül biztosan a lemezre.

> **Jó tudni: a `"w"` kérdés nélkül felülír**
>
> Ha a fájl már létezik, a `"w"` módú megnyitás a pillanatában **kiüríti**, figyelmeztetés nélkül. Ezért a kimeneti fájl neve soha ne egyezzen a bemenetiével, és az adatfájlodat soha ne nyisd meg `"w"` móddal.

**Működés:**

1. Új fájl: `uppercase.py`. Két konstans: a forrásfájl és a célfájl neve.
2. Olvasd be a neveket listába (11.1 feladat).
3. Nyisd meg a célfájlt írásra, és írd ki a neveket nagybetűvel, soronként egyet.
4. A képernyőre írd ki, hány név került a fájlba.
5. Nyisd meg az új fájlt a VS Code-ban, és ellenőrizd a tartalmát.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a mappában megjelenik a `names_upper.txt`, benne nyolc sor |
| Még egyszer lefuttatod | a fájlban továbbra is nyolc sor van: az új tartalom felülírta a régit |
| Kihagyod a `+ "\n"` részt | a fájlban egyetlen hosszú sor áll, a nevek egybeírva |
| `file.write(len(names))` | `TypeError`: a `write()` csak szöveget fogad el |
| A `"w"` módot kihagyod a megnyitásból | hibával áll le: az olvasásra megnyitott fájlba nem lehet írni |
| Készítesz egy másolatot a `names.txt` fájlról, és a másolatot nyitod meg `"w"` móddal, írás nélkül | a másolat üres lett |

**Továbbfejlesztési lehetőségek:**

- A célfájlba a nevek sorszámozva kerüljenek: `1. KISS DÓRA`.
- A neveket írd ki fordított sorrendben egy harmadik fájlba.
- A program kérjen be sorokat üres sorig, és mentse őket a `notes.txt` fájlba.

---

## 11.7 Továbbjutók

**Cél:** egy verseny eredményei a [`results.txt`](data/results.txt) fájlban állnak (név és pontszám). A program a legalább 60 pontot elérő versenyzőket új fájlba menti ugyanabban a formában, és minden futásáról bejegyzést ír egy naplófájl végére.

A fájl első három sora:

```text
Kiss Dóra;72
Nagy Bence;58
Tóth Lili;91
```

**Minta kimenet:**

```text
Versenyzők száma: 12
Továbbjutók száma: 8
A névsor ide került: qualified.txt
```

A létrejött `qualified.txt` első három sora:

```text
Kiss Dóra;72
Tóth Lili;91
Varga Máté;60
```

> **Új elem: objektumok mentése adatsorként**
>
> A kiválogatás eredménye objektumlista. Ha ugyanabban a formában írod ki, ahogy a forrásfájl sorai állnak, az új fájlt egy másik program (vagy ugyanez az osztály) gond nélkül be tudja olvasni:
>
> ```python
> with open(TARGET_FILE, "w", encoding="utf-8") as file:
>     for result in qualified:
>         file.write(f"{result.name};{result.points}\n")
> ```
>
> Az f-string egyszerre oldja meg az összefűzést és a szám szöveggé alakítását.

> **Új elem: hozzáfűzés**
>
> Az `"a"` (append) mód is írásra nyit, de a meglévő tartalmat **megtartja**, és a fájl végéhez ír. Naplóhoz ez kell: minden futás egy újabb sort ad hozzá.
>
> | Mód | Jelentése | Ha a fájl nem létezik | Ha a fájl létezik |
> |---|---|---|---|
> | `"r"` (alapértelmezés) | olvasás | `FileNotFoundError` | az elejétől olvas |
> | `"w"` | írás | létrehozza | **kiüríti**, és az elejétől ír |
> | `"a"` | hozzáfűzés | létrehozza | megtartja, és a végéhez ír |

**Működés:**

1. Másold a `results.txt` fájlt a `ch11` mappába. Új fájl: `qualifiers.py`. Négy konstans: a három fájlnév (`results.txt`, `qualified.txt`, `log.txt`) és a határ (60).
2. Írd meg a `Result` osztályt, és olvasd be a fájlt objektumlistába.
3. Válogasd ki új listába a határt elérő versenyzőket.
4. Írd ki őket a célfájlba, soronként `név;pontszám` alakban.
5. A naplófájl végére fűzz egy sort: `határ: 60 pont, továbbjutott: 8 fő`.
6. A képernyőre írd ki a versenyzők és a továbbjutók számát és a célfájl nevét.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a `qualified.txt` nyolc sort tartalmaz; Varga Máté és Fekete Áron éppen 60 ponttal jutott tovább |
| Még egyszer lefuttatod | a `qualified.txt` változatlan, a `log.txt` már két sorból áll |
| A határt 80-ra írod, és lefuttatod | három továbbjutó (91, 83, 88 pont); a napló harmadik sora: `határ: 80 pont, továbbjutott: 3 fő` |
| A határt 100-ra írod | a `qualified.txt` létrejön, de üres; a naplóban 0 fő |
| A naplót is `"w"` móddal nyitod meg | a naplóban mindig csak a legutóbbi futás sora marad |

**Továbbfejlesztési lehetőségek:**

- A továbbjutók pontszám szerint csökkenő sorrendben kerüljenek a fájlba. Ötlet: amíg a lista nem üres, keresd meg benne a legnagyobbat, írd ki, és vedd ki a listából (`remove()`).
- Készíts `not_qualified.txt` fájlt is a kiesőkkel; a sorok végére kerüljön oda, hány pont hiányzott a továbbjutáshoz.
- Írj második programot, amely a `qualified.txt` fájlt olvassa be ugyanazzal az osztállyal, és kiírja a továbbjutók átlagpontszámát.

---

## 11.8 Állatmenhely

**Cél:** a fejezet záró feladata: egy teljes harmadik vizsgafeladat, pontozással. Egy állatmenhely lakóinak adatai az [`animals.txt`](data/animals.txt) fájlban állnak: név, faj, születési év, testtömeg kilogrammban, és az, hogy kapott-e oltást (`igen` vagy `nem`).

A fájl első három sora:

```text
Bodri;kutya;2019;24.5;igen
Cirmi;macska;2021;4.2;igen
Morzsi;kutya;2023;8.7;nem
```

**Minta kimenet:**

```text
1. A menhelyen 16 állat él.
2. A legnehezebb állat: Rex (31.0 kg)
3. Oltásra váró állatok (6):
   - Morzsi (kutya)
   - Tapsi (nyúl)
   - Kormi (macska)
   - Pamacs (tengerimalac)
   - Buksi (kutya)
   - Vakarcs (kutya)
4. Melyik faj érdekel? «macska»
   5 állat, az átlagéletkoruk 5.0 év
5. A fajok listája elkészült: species.txt
```

A létrejött `species.txt` tartalma:

```text
kutya;6
macska;5
nyúl;3
tengerimalac;2
```

> **Új elem: logikai adat a fájlban**
>
> A fájlban az igen–nem típusú adat is szöveg (`igen`, `nem`, máskor `1`, `0` vagy `I`, `N`). Az attribútum viszont `bool` legyen, hogy a feltételekben közvetlenül használhasd. Az átalakítás egyetlen összehasonlítás:
>
> ```python
> self.is_vaccinated: bool = parts[4] == "igen"
> ```
>
> Az összehasonlítás eredménye igaz vagy hamis, és ez kerül az attribútumba. Elágazás nem kell hozzá. A feltétel ezután így olvasható: `if not animal.is_vaccinated:`.

**Működés:**

1. Másold az `animals.txt` fájlt a `ch11` mappába. Új fájl: `shelter.py`. Konstansok: a két fájlnév és az aktuális év (2026).
2. Írd meg az `Animal` osztályt öt attribútummal és egy `age()` metódussal, majd olvasd be a fájlt objektumlistába.
3. Válaszolj sorban:
   1. Hány állat él a menhelyen?
   2. Melyik a legnehezebb állat, és mennyi a testtömege?
   3. Mely állatok várnak még oltásra? Írd ki a számukat, majd a nevüket és a fajukat.
   4. Kérj be egy fajt, és írd ki, hány ilyen állat él a menhelyen, és mennyi az átlagéletkoruk egy tizedesjegyre. Ha ilyen fajú állat nincs, ezt írd ki.
   5. Készítsd el a `species.txt` fájlt: minden faj egyszer szerepeljen benne, mellette pontosvesszővel elválasztva az, hogy hány ilyen állat van.

**Pontozás** (a vizsga 18 pontos harmadik részfeladatának mintájára):

| Rész | Mit ér? | Pont |
|---|---|---|
| Beolvasás | a fájl megnyitása és soronkénti beolvasása | 1 |
| | a sorok feldarabolása a pontosvesszők mentén | 1 |
| | az adatok tárolása objektumlistában, helyes típusokkal | 2 |
| 1. kérdés | az állatok számának meghatározása és kiírása | 1 |
| 2. kérdés | a maximumkiválasztás logikája | 2 |
| | a név és a testtömeg kiírása | 1 |
| 3. kérdés | a kiválogatás és a felsorolás | 2 |
| 4. kérdés | a bekérés, a megszámlálás és az átlag | 2 |
| | a „nincs ilyen faj” ág | 2 |
| 5. kérdés | minden faj egyszer szerepel, a darabszám helyes | 2 |
| | a fájl létrejön a kért formában | 2 |

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A bekért faj `macska` | a minta kimenet és a `species.txt` |
| A bekért faj `hörcsög` | `Ilyen fajú állat nincs a menhelyen.`; a program nem oszt nullával |
| A bekért faj `Kutya` (nagy kezdőbetűvel) | 6 állat, az átlagéletkoruk 5.2 év, ha a bekért szöveget kisbetűssé alakítod |
| Összeadod a `species.txt` számait | 16: minden állat pontosan egy fajhoz tartozik |
| A logikai attribútumnál `parts[4] == "Igen"` áll | a 3. válaszban mind a 16 állat szerepel: a nagybetűs alak egyik sorral sem egyezik |
| Az `animals.txt` egyik sorában a testtömeget tizedesvesszővel írod | `ValueError` a konstruktorban |

**Továbbfejlesztési lehetőségek:**

- Új kérdés: melyik a legidősebb oltatlan állat? Ha minden állat be van oltva, ezt írd ki.
- Új kérdés: fajonként mennyi az átlagos testtömeg?
- Új állat érkezett: a program kérje be az adatait, és fűzze az `animals.txt` végére a megfelelő formában. Előtte készíts másolatot a fájlról.
- Mérd az idődet: a vizsgán a három részfeladatra együtt van időd, és ez a legnagyobb közülük.

---

## Összefoglalás

- Olvasás: `with open(FILE_NAME, encoding="utf-8") as file:`. A `with` blokk végén a fájl magától bezárul. A fájl neve konstans, a kódolást mindig kiírjuk.
- A `for line in file:` ciklus soronként olvas. A sor végén ott a sortörés: a `strip()` vágja le.
- A `readline()` egyetlen sort olvas be, például a fejlécet, mielőtt a ciklus a többit feldolgozza.
- Fájlból objektumlista: a ciklusmagban `append(Osztály(line))`. Az üres sort ki kell hagyni, különben a konstruktor hibával leáll.
- A mezők tisztítása a konstruktor dolga: `replace()`, szeletelés, a mezőn belüli felsorolásra egy második `split()`; a logikai adat összehasonlításból lesz (`parts[4] == "igen"`).
- Írás: `open(…, "w", …)` kérdés nélkül felülírja a fájlt, az `"a"` mód a végéhez fűz. A `write()` nem tesz sortörést a sor végére: neked kell (`"\n"`).
- Az objektumokat ugyanabban a formában mentsd, ahogy beolvasnád őket: mezők pontosvesszővel, soronként egy adatsor.
- `FileNotFoundError`: a fájl nincs a program mappájában, vagy elírtad a nevét.

A fejezet mintái egy programban:

```python
SOURCE_FILE: str = "results.txt"
TARGET_FILE: str = "best.txt"
LOG_FILE: str = "log.txt"
LIMIT: int = 80


class Result:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.name: str = parts[0]
        self.points: int = int(parts[1])


results: list[Result] = []
with open(SOURCE_FILE, encoding="utf-8") as file:        # olvasás
    for line in file:                                    # soronként
        if line.strip() != "":                           # üres sor ki
            results.append(Result(line))

print(f"Beolvasott sorok: {len(results)}")

with open(TARGET_FILE, "w", encoding="utf-8") as file:   # írás: felülír
    for result in results:
        if result.points >= LIMIT:
            file.write(f"{result.name};{result.points}\n")

with open(LOG_FILE, "a", encoding="utf-8") as file:      # hozzáfűzés
    file.write(f"határ: {LIMIT} pont\n")
```

## Mit ír ki?

A `quiz.txt` fájl tartalma (az utolsó sor végén is van sortörés):

```text
3
alma;120
körte;150
szilva;90
```

```python
with open("quiz.txt", encoding="utf-8") as file:
    first: str = file.readline()
    lines: list[str] = file.readlines()

print("A:", len(first), len(first.strip()))
print("B:", len(lines))
print("C:", lines[0].split(";"))
print("D:", lines[1].strip().split(";")[1])

total: int = 0
for line in lines:
    parts: list[str] = line.strip().split(";")
    total += int(parts[1])
print("E:", total)

with open("quiz_out.txt", "w", encoding="utf-8") as file:
    for line in lines:
        file.write(line.strip().upper())

with open("quiz_out.txt", encoding="utf-8") as file:
    text: list[str] = file.readlines()
print("F:", len(text), text[0][:9])
```

## Kapott program: kirándulásajánlatok

A [`trips.py`](data/trips.py) fájl a jegyzet `data` mappájában van. Másold a `ch11` mappádba, és futtasd le néhányszor, mielőtt bármit átírsz. A [`trips.txt`](data/trips.txt) adatfájl is ott van: azt is másold mellé.

```python
# Kapott program a 11. fejezethez: osztálykirándulás-ajánlatok.
FILE_NAME: str = "trips.txt"


class Trip:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.destination: str = parts[0]
        self.days: int = int(parts[1])
        self.price: int = int(parts[2])


trips: list[Trip] = []
with open(FILE_NAME, encoding="utf-8") as file:
    for line in file:
        trips.append(Trip(line))

print(f"Ajánlatok száma: {len(trips)}")
for trip in trips:
    print(f"{trip.destination}: {trip.days} nap, {trip.price} Ft")
```

**Előbb értsd meg:**

1. Nyisd meg a `trips.txt` fájlt a VS Code-ban. Melyik mező mit jelent, és melyikből lesz szám?
2. Mi történik, ha a programot olyan mappában futtatod, ahol nincs ott a `trips.txt`?
3. Szúrj be egy üres sort a `trips.txt` végére, és mentsd el. Mi történik, és miért?

**Módosítsd:**

1. Védd ki az üres sorokat: a program csak abból a sorból készítsen objektumot, amely a `strip()` után nem üres (11.3 feladat).
2. Írj `price_per_day() -> int` metódust egészre kerekítve, és az eredményét írd ki az ajánlatok mellé.
3. Melyik a legdrágább ajánlat?
4. A legfeljebb kétnapos utakat mentsd a `short_trips.txt` fájlba, ugyanabban a formában, ahogy a `trips.txt` tárolja őket (11.7 feladat). A határ és a fájlnév konstans.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | 10 ajánlat; az első sor: `Eger: 2 nap, 38000 Ft (19000 Ft/nap)` |
| A legdrágább ajánlat | Velence (134000 Ft) |
| Megnyitod a `short_trips.txt` fájlt | öt sor: Eger, Bécs, Szeged, Sopron, Debrecen; az első: `Eger;2;38000` |
| Kétszer egymás után futtatod | a `short_trips.txt` továbbra is öt soros: a `"w"` mód felülír |
| Üres sorokat szúrsz a `trips.txt` végére | az eredmény nem változik |
| A `short_trips.txt` fájlt adod meg bemenetnek (`FILE_NAME`) | a program ezt is beolvassa: 5 ajánlat. A saját kimenetedet akkor írtad jól, ha vissza tudod olvasni |


## Gyakorló feladatok

1. **Névsor.** A [`names.txt`](data/names.txt) fájlból írd ki a leghosszabb nevet, és azt, hány név hosszabb tíz karakternél.
2. **Mérések.** A [`measurements.txt`](data/measurements.txt) adataiból írd ki a leghidegebb nap sorszámát, és azt, hány nap volt az átlagnál melegebb.
3. **Vendégkönyv.** A program kérjen be neveket üres sorig, és mentse őket a `guests.txt` fájlba. Egy második program olvassa be a fájlt, és írja ki a neveket ábécérendben.
4. **Könyvtár: szerzők.** A [`library.txt`](data/library.txt) alapján írd ki a szerzőket, mindegyiket egyszer, a könyveik számával.
5. **Könyvtár: selejtezés.** Mentsd a `rare.txt` fájlba azokat a könyveket, amelyeket ötnél kevesebbszer kölcsönöztek, és azokat is, amelyekből kettőnél több példány van, de húsznál kevesebbszer kölcsönözték őket. (Három könyvnek kell a fájlba kerülnie.)
6. **Bérlista: telephelyek.** A [`payroll.txt`](data/payroll.txt) alapján készítsd el a `sites.txt` fájlt: telephelyenként egy sor a létszámmal és az egész forintra kerekített átlagbérrel, pontosvesszővel elválasztva (például `Győr;4;500000`).
7. **Bérlista: béremelés.** Mindenki 8 százalék emelést kap. Mentsd az új bérlistát a `payroll_new.txt` fájlba az eredetivel azonos formában (a bér egész forint, a pénznemmel együtt: `523 800 Ft`). A szóközhöz alakítsd a számot szöveggé egy f-stringgel, és vágd ketté szeleteléssel: `text[:-3]` és `text[-3:]`.
8. **Receptek: gyors ételek.** Mentsd a `quick.txt` fájlba a legfeljebb 30 perces recepteket az eredeti formában. Ellenőrizd úgy, hogy a programodat az új fájlra is lefuttatod.
9. **Menhely: örökbefogadás.** Kérj be egy nevet. Ha van ilyen nevű állat, írd ki az adatait, és mentsd az `animals_new.txt` fájlba a többi állatot az eredeti formában; ha nincs, közöld. Vigyázz az oltásra: a logikai értékből újra `igen` vagy `nem` legyen. Ha `True` kerül a fájlba, a következő beolvasás minden állatot oltatlannak lát.
10. **Saját téma fájlból.** A 10. fejezet utolsó gyakorló feladatának adatsorait mentsd szöveges fájlba, és írd át a programodat úgy, hogy onnan olvasson. Az egyik kérdés válasza kerüljön fájlba.

> **Vizsgaszemmel.** A 2026-os javítási útmutatóban a fájl megnyitása és beolvasása csak 1 pontot ért, de e nélkül a harmadik részfeladat többi kérdésére sem lehet válaszolni. Ezért ezzel kezdd:
>
> - nyisd meg a VS Code-ban azt a mappát, amelyben az adatfájl van, és oda mentsd a programodat;
> - olvasd be a fájlt, és írd ki az objektumlista hosszát: ha egyezik a sorok számával, mehetsz tovább;
> - a fájlnevet és a mezők sorrendjét a feladatlapról másold, ne emlékezetből írd;
> - az adatfájlt ne módosítsd, és ne nyisd meg írásra;
> - ha a feladat kimeneti fájlt kér, a neve és a sorok formája pontosan egyezzen a feladatlapéval.

---

# 12 – Vizsgafelkészítés

| | |
|---|---|
| **Témakör** | a vizsga menete és pontozása; munkamódszer: három részfeladat egy fájlban; ellenőrzőlista; a tíz leggyakoribb hiba; kapott kód kiegészítése; gyakorlás teljes feladatsorokkal |
| **Előfeltétel** | 01–11. fejezet |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) és otthoni gyakorlás |

Új nyelvi elem ebben a fejezetben már nincs. Azt gyakorlod, amit a vizsgán kell: ismeretlen feladatot, kötött idő alatt, egyedül megoldani, és a megoldást leadható állapotba hozni. A fejezet a módszert adja, a hozzá való tizenöt teljes feladatsor a kiegészítők E függelékében van. A 12.5 feladat szövege a vizsga stílusát követi, ezért magázó.

A 12.5 kapott programja, a [`ticket_office.py`](data/ticket_office.py) a jegyzet `data` mappájában van. Másold a `ch12` mappádba.

---

## 12.1 A vizsga menete

Az ágazati alapvizsga gyakorlati részét a képzési és kimeneti követelmények (KKK) 7.3 pontja írja le. A legfontosabb tudnivalók:

- A gyakorlati vizsga **három feladatból** áll: weboldal kódolása, programozás Pythonban, hálózatok. Mindhárom leírását az elején megkapod.
- Az idő egybefüggő **180 perc**. A beosztása a te döntésed; a javasolt keret feladatonként 60 perc.
- Internetkapcsolat van, de csak általános keresésre használható: mással kommunikálni vagy előre elkészített anyagot letölteni nem szabad.
- A Python-feladat **három, egymástól függetlenül megoldható részfeladat**, egyre nehezebbek: **8, 14 és 18 pont**, összesen 40. Lehet teljesen önálló program, és lehet készen kapott kód kiegészítése is.
- A részfeladatok csak akkor értékelhetők, ha a beadott fájlok között a **forráskód** is ott van.
- A **futási hibás vagy részlegesen jó megoldást is értékelni kell**. Részpont akkor jár, ha az adott értékelési elemhez tartozó kódrészlet hibátlan.
- A gyakorlati vizsga akkor eredményes, ha a megszerezhető összes pontszám (a három feladatra együtt 120 pont) legalább 40 százalékát eléred.

Ebből két dolog következik. Az egyik: **ne hagyj üresen részfeladatot**. A beolvasás, egy jól megírt osztály vagy egy helyes ciklus akkor is pontot ér, ha a program többi része nincs kész. A másik: a pontozás **elemenként** történik, tehát sok kis, biztosan jó lépés többet ér, mint egy nagy, félig kész ötlet.

---

## 12.2 Munkamódszer: három részfeladat egy fájlban

Ha a feladatlap másként nem kéri, a három részfeladatot egy fájlba, három függvénybe érdemes írni:

```python
def task_1() -> None:
    print("1. feladat")


def task_2() -> None:
    print("2. feladat")


def task_3() -> None:
    print("3. feladat")


print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
```

Ennek három előnye van:

- A függvények változói lokálisak (7.5 feladat), ezért a három részfeladat változónevei **nem zavarják egymást**.
- Ha az egyik részfeladat hibával megáll, a hívása elé írt `#` jellel ideiglenesen kikapcsolhatod, és a többin dolgozhatsz tovább. Beadás előtt kapcsold vissza.
- A javító rögtön látja, melyik kód melyik részfeladathoz tartozik.

A fájl elejére kerülnek az `import` sorok, a konstansok és a harmadik részfeladat osztálya; a segédfüggvények a részfeladat függvénye elé.

**Javasolt sorrend és időbeosztás** a Python-feladatra szánt 60 percre (ez tanács, nem előírás):

| Lépés | Mit csinálsz? | Idő |
|---|---|---|
| 1. | Végigolvasod mindhárom részfeladatot, megnyitod a mappát, létrehozod a fájlt a három függvény vázával | 5 perc |
| 2. | Megoldod az 1. részfeladatot | 8 perc |
| 3. | A 3. részfeladatból megírod az osztályt, a beolvasást és az első kérdést | 10 perc |
| 4. | Megoldod a 2. részfeladatot | 17 perc |
| 5. | Befejezed a 3. részfeladat kérdéseit | 15 perc |
| 6. | Ellenőrzöl a 12.3 pont listája szerint | 5 perc |

Ez a beosztás a begyakorlott tempó: az első két-három teljes feladatsor után érdemes hozzá mérned magad. Ha az elején lassabban haladsz, az arányokat tartsd meg, ne a perceket.

A 3. lépés azért kerül előre, mert a beolvasás és az első kérdés a legnagyobb részfeladat legbiztosabb pontjai: a 2026-os javítási útmutatóban ez 18 pontból 5 volt.

> **Háttér: hogyan készül a szoftver?**
>
> Egy igazi program nem egy ülésben születik. A lépések nagyjából mindig ugyanazok: követelmények (mit tudjon?), tervezés (hogyan épüljön fel?), megvalósítás (kódolás), tesztelés, üzembe helyezés, karbantartás. Régen ezeket egyszer, egymás után végezték el (vízesésmodell). Ma többnyire néhány hetes körökben dolgoznak, és mindegyik végén működő program áll (agilis fejlesztés).
>
> A jegyzet feladatai kicsiben ugyanezt járják be: a **Cél** a követelmény, a **Működés** a terv, az **Ellenőrizd** a teszt, a **Továbbfejlesztési lehetőségek** a következő kör. A vizsgán is így érdemes haladnod: kis, működő lépésekben.

---

## 12.3 Ellenőrzőlista beadás előtt

- A program az elejétől a végéig **lefut**. Ha egy rész hibás, és nincs idő kijavítani, tedd megjegyzésbe a hibás sorokat, hogy a többi rész futtatható maradjon; a megjegyzésbe tett kódot ne töröld ki.
- Minden részfeladat kimenetét **összevetetted a mintával**: szöveg, sorrend, tizedesjegyek, mértékegység.
- Kipróbáltad a **határeseteket**: a „nincs ilyen” választ, a határon álló értéket, a hibás bevitelt, ha a feladat kezelni kéri.
- A fájl neve és helye az, amit a feladatlap kér, és **el van mentve** (a VS Code fülén nincs pont a név mellett).
- A beadott fájlok között ott a **forráskód** (`.py`), nem csak a kimenet.
- Az **adatfájl változatlan**.
- A kódban nincs ottfelejtett próbakiírás.

---

## 12.4 A tíz leggyakoribb hiba

| # | Hiba | Mit látsz? | Javítás |
|---|---|---|---|
| 1. | Rossz mappa van megnyitva, vagy elírtad a fájl nevét | `FileNotFoundError` | azt a mappát nyisd meg, amelyben az adatfájl van; a nevet másold (11.1) |
| 2. | Kimaradt az `encoding="utf-8"` | hibás ékezetes betűk vagy `UnicodeDecodeError` | mindig írd ki (11.1) |
| 3. | Kimaradt a `strip()` | az utolsó mező végén sortörés marad, a keresés nem talál, a kiírásban üres sorok vannak | a konstruktor első lépése: `row.strip().split(";")` (10.3) |
| 4. | Kimaradt az `int()` vagy a `float()` | `TypeError`, vagy hibás eredmény, mert szövegek hasonlítódnak össze | a konstruktorban minden számot alakíts át (10.3) |
| 5. | Rossz behúzás | a kiírás a ciklus minden körében megjelenik, vagy a `return` már az első kör után kilép | a ciklus utáni sor a `for` szavával egy szinten kezdődik (8.1, 9.5) |
| 6. | Rossz kezdőérték | az összeg mindig az utolsó elem; a legnagyobb érték 0 | a kezdőérték a ciklus előtt áll; szélsőértéknél az első elem (8.1, 9.1) |
| 7. | Elírt attribútumnév vagy hiányzó `self.` | `AttributeError`; a VS Code aláhúzza | figyeld az aláhúzásokat, és használd a kódkiegészítést (10.1) |
| 8. | `=` áll `==` helyett, vagy hiányzik a kettőspont | `SyntaxError`, a program el sem indul | a hibaüzenet megadja a sort (1.5) |
| 9. | Hiányzik a „nincs ilyen” ág | üres kimenet vagy `ZeroDivisionError`, ha nincs találat | a keresés és az átlag előtt mindig vizsgáld meg, van-e találat (8.2, 9.6) |
| 10. | A kiírás eltér a feladatlaptól | a program jó, a pont mégis elvész | a szöveget és a tizedesjegyek számát a mintából másold |

---

## 12.5 Kapott kód kiegészítése

A vizsgán az is előfordulhat, hogy nem üres lapról indul, hanem egy működő, de hiányos programot kap. Ilyenkor az első lépés az **olvasás**: futtassa le a kapott kódot, nézze meg, mit csinál, és csak utána nyúljon hozzá. A meglévő neveket és a stílust tartsa meg.

A [`ticket_office.py`](data/ticket_office.py) egy múzeumi jegypénztár programja:

```python
ADULT_PRICE: int = 2400
STUDENT_PRICE: int = 1600
GROUP_SIZE: int = 10
DISCOUNT_PERCENT: int = 10


def read_count(prompt: str) -> int:
    while True:
        text: str = input(prompt).strip()
        if text.isdigit():
            return int(text)
        print("Számot adjon meg!")


def ticket_price(adults: int, students: int) -> int:
    return adults * ADULT_PRICE


adults: int = read_count("Felnőttjegyek száma: ")
students: int = read_count("Diákjegyek száma: ")
price: int = ticket_price(adults, students)
print(f"Fizetendő: {price} Ft")
```

**Feladatok:**

1. A `ticket_price()` függvény csak a felnőttjegyek árát számolja. Javítsa ki úgy, hogy a diákjegyek ára is szerepeljen az összegben.
2. Ha a jegyek száma összesen eléri a `GROUP_SIZE` értékét, a vásárló a `DISCOUNT_PERCENT` konstansban megadott százalékos kedvezményt kap. Írjon `discount(count: int, price: int) -> int` függvényt, amely a kedvezmény összegét adja vissza egész forintban (ha nem jár kedvezmény, 0-t). A főprogram írja ki a jegyek árát, a kedvezményt és a fizetendő összeget.
3. Ha a vásárló egyetlen jegyet sem kért, a program csak ennyit írjon ki: `Nem vásárolt jegyet.`
4. A program minden vásárlás adatait fűzze a `sales.txt` fájl végére ebben a formában: `felnőttjegyek;diákjegyek;fizetett összeg`.

**Minta kimenet** a kiegészítés után:

```text
Felnőttjegyek száma: «4»
Diákjegyek száma: «hat»
Számot adjon meg!
Diákjegyek száma: «6»
A jegyek ára: 19200 Ft
Csoportos kedvezmény: 1920 Ft
Fizetendő: 17280 Ft
```

Egy másik futtatás:

```text
Felnőttjegyek száma: «0»
Diákjegyek száma: «0»
Nem vásárolt jegyet.
```

**Ellenőrizze:**

| Mit csinál? | Mi az elvárt eredmény? |
|---|---|
| 2 felnőtt, 3 diák | 9600 Ft, a kedvezmény 0 Ft, a fizetendő 9600 Ft |
| 4 felnőtt, 6 diák | 19200 Ft, a kedvezmény 1920 Ft, a fizetendő 17280 Ft |
| 9 felnőtt, 0 diák | nincs kedvezmény: a kilenc jegy még nem csoport |
| 0 és 0 | `Nem vásárolt jegyet.`; a `sales.txt` nem bővül |
| A két első próba után megnyitja a `sales.txt` fájlt | két sor: `2;3;9600` és `4;6;17280` |

---

## 12.6 Gyakorlás teljes feladatsorokkal

A kiegészítők E függeléke, a *Vizsgafeladat-gyűjtemény* tizenöt teljes, 8 + 14 + 18 pontos feladatsort tartalmaz, adatfájlokkal és pontozással. A megoldásuk a jegyzet repójának [`samples`](samples/README.md) mappájában van, ugyanazzal a számmal: az E.1-é az `exam_01.py`. Az első három a jegyzet saját feladatsora, a többi a 2021–2026-os vizsgák átdolgozott változata.

**Milyen sorrendben?**

| Mikor? | Feladatsor | Hogyan? |
|---|---|---|
| ezen az alkalmon | E.1 | közösen vagy segítséggel; a cél a 12.2 munkamódszer kipróbálása |
| az első önálló próba | E.8 vagy E.15 | egyedül, a jegyzet használható, az időt csak mérd |
| utána | E.2–E.7, E.10–E.12 közül három-négy | egyedül, óra mellett, 60 perc alatt |
| a vizsga előtti héten | E.9, E.13 vagy E.14 | ezek a legnehezebbek: a második részfeladatuk több függvényt és több esetet kér |

**Hogyan értékeld magad?** A pontozótábla minden sorára adj magadnak pontot, de csak akkor, ha az a rész hibátlan. A 40-ből elért pontszám megmutatja, hol tartasz; a 0 pontos sorok megmutatják, melyik fejezetet kell átnézned. A megoldást csak ezután nyisd ki.

**Nyomtatható feladatlapok.** A jegyzet [kiadási oldalán](https://github.com/JuhaszZoltan/PythonBasics2026/releases/latest) a tizenöt feladatlap megoldás nélkül is megvan, egyetlen zipben (`PythonBasicsExams2026ByJZ` kezdetű fájl). Minden feladatsornak saját mappája van benne: a PDF mellett ott vannak a hozzá tartozó fájlok. Próbavizsgához ezt használd: így nem látsz bele a megoldásba.

**Írj saját feladatsort.** A 10. fejezet utolsó gyakorló feladata és a 11. fejezet adatfájljai jó kiindulópontok. Aki feladatot tud írni egy algoritmusra, az meg is tudja oldani.

**Ha maradt idő,** a 13. fejezet a szótárt, a 14. a kivételkezelést tanítja. A vizsgához egyik sem kell, de mindkettőt használni fogod, ha tovább programozol.

> **Vizsgaszemmel.** A vizsga nem azt méri, tudsz-e valami újat kitalálni, hanem azt, hogy a begyakorolt mintákat hibátlanul le tudod-e írni idő alatt. A három részfeladat három minta:
>
> - bekérés és számolás;
> - ciklus, elágazás és véletlen;
> - fájl, osztály, objektumlista, algoritmusok.
>
> Ha mindhármat megírtad néhányszor óra mellett, a vizsgán már csak az adatok lesznek mások.

---

# 13 – Szótár: kulcs és érték

| | |
|---|---|
| **Témakör** | szótár (`dict`): kulcs–érték párok, új pár, módosítás, `in`, `KeyError`; bejárás az `items()` metódussal; `get()`; megszámlálás, összegzés és csoportosítás kulcs szerint |
| **Előfeltétel** | 08–09. fejezet: a nevezetes algoritmusok; a 13.6 feladathoz a 10. és a 11. fejezet is |
| **Törzsfeladatok** | 13.1, 13.2, 13.3, 13.4 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |

Ez a fejezet és a következő már nem kell a vizsgához: akkor vedd elő, ha a 12 alkalomba belefért a vizsgaanyag, és maradt idő. A 09. fejezet után bármikor sorra kerülhet.

A listában egy elemet a **sorszámával** érsz el. Sokszor viszont nem sorszámod van, hanem neved, kódod, kategóriád: mennyibe kerül a *tej*, hány szavazatot kapott *Eger*. Eddig ilyenkor végig kellett keresned a listát. A **szótár** (dictionary) közvetlenül a névhez köti az adatot, ezért sok korábbi feladat megoldása rövidebb lesz vele. A C#-ban ugyanez `Dictionary` néven vár.

**Olvasnivaló a fejezethez:** [Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries) (a hivatalos Python-oktatóanyagból, angolul).

---

## 13.1 Árlista

**Cél:** egy kisbolt árlistája, amelyben a termék neve alapján azonnal megvan az ár.

**Minta kimenet:**

```text
Termékek száma: 3
A tej ára: 449 Ft
A tej új ára: 479 Ft
Termékek száma: 4
Van vaj? True
Van túró? False
{'kenyér': 890, 'tej': 479, 'sajt': 2190, 'vaj': 1290}
```

> **Új elem: szótár**
>
> A szótár **párokat** tárol: minden **kulcshoz** (key) egy **érték** (value) tartozik.
>
> ```python
> prices: dict[str, int] = {"kenyér": 890, "tej": 449, "sajt": 2190}
> print(prices["tej"])      # 449
> prices["tej"] = 479       # a meglévő kulcs értéke megváltozik
> prices["vaj"] = 1290      # új kulcs: új pár kerül a szótárba
> ```
>
> - A szótárt kapcsos zárójel fogja közre; a kulcs és az érték között kettőspont, a párok között vessző áll.
> - A típus a kulcs és az érték típusát is megadja: `dict[str, int]` szöveghez rendel egész számot. Az üres szótár: `{}`.
> - Szögletes zárójelben nem sorszám áll, hanem a **kulcs**.
> - Egy kulcs csak egyszer szerepelhet. Az értékek ismétlődhetnek.
> - A `len()` a párok számát adja, az `in` azt mondja meg, van-e ilyen **kulcs**.

> **Jó tudni: nincs ilyen kulcs**
>
> Ha olyan kulcsot olvasol ki, amely nincs a szótárban, a program `KeyError` hibával leáll. Ez a szótár megfelelője a lista `IndexError` hibájának. Védekezni az `in` vizsgálattal lehet.

**Működés:**

1. Új mappa: `ch13`, benne új fájl: `price_list.py`.
2. Hozd létre az árlistát a három termékkel.
3. Írd ki a termékek számát és a tej árát.
4. A tej ára 479 Ft lesz, és bekerül a vaj 1290 Ft-ért. Írd ki az új árat és a termékek számát.
5. Írd ki, van-e a boltban vaj és túró, végül az egész szótárt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet; a szótár megőrzi a bekerülés sorrendjét |
| Kiírod: `prices["túró"]` | `KeyError: 'túró'` |
| Kiírod: `prices[0]` | `KeyError: 0`: a szótárnak nincs sorszáma, a 0 is csak egy (nem létező) kulcs |
| A tej új árát a `prices["Tej"]` kulcshoz írod | a tej ára nem változik, és 5 termék lesz: a kis- és a nagybetű itt is számít |

**Továbbfejlesztési lehetőségek:**

- Kérj be egy terméknevet, és írd ki az árát, vagy azt, hogy ilyen termék nincs.
- A `prices.pop("sajt")` kiveszi a párt a szótárból. Próbáld ki, és nézd meg, mi történik, ha kétszer egymás után hívod.

---

## 13.2 Szótárgép

**Cél:** magyar–angol szótár, amely menet közben tanul: az ismeretlen szó jelentését megkérdezi és megjegyzi.

**Minta kimenet:**

```text
Magyar szó: «ciklus»
Angolul: loop
Magyar szó: «Lista»
Angolul: list
Magyar szó: «függvény»
Ezt a szót még nem ismerem.
Mi az angol megfelelője? «function»
Magyar szó: «függvény»
Angolul: function
Magyar szó: «»
A szótárban 4 szó van.
```

> **Új elem: bővülő szótár**
>
> A szótár futás közben is bővíthető, ahogy a lista az `append()` metódussal. Itt elég egy értékadás:
>
> ```python
> if word in words:
>     print(f"Angolul: {words[word]}")
> else:
>     words[word] = input("Mi az angol megfelelője? ")
> ```
>
> Az `in` a kulcsot közvetlenül megtalálja, ezért nem kell hozzá a 9.6 feladat kereső ciklusa. Nagy szótárnál ez sokkal gyorsabb is.

> **Háttér: hogyan találja meg ilyen gyorsan?**
>
> A szótár nem nézi végig a kulcsokat. A kulcsból egy rögzített számítással (hash) számot készít, és ez a szám mutatja meg, hol keresse a párt. Olyan, mintha a ruhatárban a neved alapján rögtön tudnák, melyik fogason van a kabátod.
>
> Ezért nem számít sokat, hogy a szótárban tíz vagy egymillió pár van: a keresés közel ugyanannyi ideig tart. Az ára az, hogy a kulcs nem változhat meg. Szöveg és szám lehet kulcs, lista nem.

**Működés:**

1. Új fájl: `translator.py`. A szótár három szóval indul: `változó` – `variable`, `ciklus` – `loop`, `lista` – `list`.
2. Kérj be egy magyar szót. A bevitelt tisztítsd meg (`strip()`), és alakítsd kisbetűssé.
3. Ha a szó szerepel a szótárban, írd ki a jelentését. Ha nem, kérd be, és tedd a szótárba.
4. Ismételd üres sorig, a végén írd ki, hány szó van a szótárban.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta bemenetei | a minta kimenet: a `függvény` másodszor már ismert |
| `CIKLUS`, majd szóközök a szó elé | mindkettőt megtalálja, mert a bevitelt megtisztítottad |
| Rögtön Entert nyomsz | `A szótárban 3 szó van.` |
| Angol szót írsz be: `loop` | ismeretlen: az `in` csak a kulcsok között keres, az értékek között nem |

**Továbbfejlesztési lehetőségek:**

- Kikérdező mód: a program véletlenszerűen kérdez a szótár szavaiból. A kulcsok listája: `list(words)`.
- Az ismeretlen szónál az üres válasz ne kerüljön a szótárba.

---

## 13.3 Raktárkészlet

**Cél:** egy papírbolt készletéből a program összesítést készít, megkeresi a legnagyobb készletet, és felsorolja, miből kell rendelni.

**Minta kimenet:**

```text
toll: 48 db
füzet: 15 db
radír: 6 db
ceruza: 52 db
vonalzó: 9 db
Összesen: 130 db
A legtöbb: ceruza (52 db)
Rendelni kell: radír, vonalzó
```

> **Új elem: a szótár bejárása**
>
> Az `items()` metódus a párokat adja sorban, ezért a ciklusnak **két változója** van:
>
> ```python
> for name, count in stock.items():
>     print(f"{name}: {count} db")
> ```
>
> Ha csak a kulcs kell, elég ennyi: `for name in stock:`.
>
> A 08–09. fejezet algoritmusai ugyanúgy működnek, mint listán: kezdőérték, bejárás, frissítés. Szélsőértéknél a **kulcsot** is meg kell jegyezni, mert ez mondja meg, melyik termékről van szó.

> **Jó tudni: mi legyen a maximum kezdőértéke?**
>
> A szótárnak nincs „első eleme”, amelyet sorszámmal kivehetnél. Darabszámnál a −1 biztonságos kezdőérték, mert minden valódi készlet nagyobb nála. Ha negatív érték is előfordulhat, indulj egy biztosan létező kulcsról, ahogy a 13.4 feladat teszi.

**Működés:**

1. Új fájl: `stock.py`. A készlet: toll 48, füzet 15, radír 6, ceruza 52, vonalzó 9. A rendelési határ (`MINIMUM`) 10.
2. Írd ki a készletet, közben számold az összes darabot.
3. Keresd meg, miből van a legtöbb.
4. Gyűjtsd listába azokat, amelyekből a határnál kevesebb van, és írd ki őket vesszővel elválasztva.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet |
| A radír készlete 10 lesz | csak a vonalzó kerül a rendelésbe: a 10 már elég |
| Az `.items()` lemarad | `ValueError`: a kulcs egyetlen szöveg, nem bontható névre és darabszámra |
| A `>` helyett `<` áll a maximumnál | üres név és −1: soha nem teljesül a feltétel |

**Továbbfejlesztési lehetőségek:**

- Add meg a termékek árát egy másik szótárban, ugyanazokkal a kulcsokkal, és számold ki a készlet értékét.
- Írj `lowest_of(stock: dict[str, int]) -> str` függvényt, amely a legkisebb készletű termék nevét adja vissza.

---

## 13.4 Osztálykirándulás

**Cél:** az osztály tíz szavazata egy listában áll. A program megszámolja, melyik város hány szavazatot kapott, és kihirdeti a győztest.

**Minta kimenet:**

```text
Eger: 4 szavazat, 40%
Pécs: 3 szavazat, 30%
Szeged: 2 szavazat, 20%
Tihany: 1 szavazat, 10%
A győztes: Eger
```

> **Új elem: megszámlálás szótárral**
>
> A 9.7 feladatban először a különböző városokat gyűjtötted ki, és mindegyikre külön megszámlálás kellett volna. Szótárral **egyetlen bejárás** elég: a kulcs a város, az érték az eddigi darabszám.
>
> ```python
> counts: dict[str, int] = {}
> for vote in VOTES:
>     if vote in counts:
>         counts[vote] += 1
>     else:
>         counts[vote] = 1
> ```
>
> Az első szavazatnál a kulcs még nem létezik, ezért 1 értékkel létre kell hozni. Utána minden újabb szavazat eggyel növeli.

**Működés:**

1. Új fájl: `trip_votes.py`. A szavazatok: `Eger, Pécs, Eger, Szeged, Pécs, Eger, Tihany, Pécs, Eger, Szeged`.
2. Számold meg a szavazatokat szótárba.
3. Írd ki városonként a szavazatok számát és az arányukat egész százalékban.
4. Keresd meg a győztest. A kezdőérték legyen az első szavazat városa: ez biztosan létező kulcs.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet; a darabszámok összege 10 |
| Az `if`–`else` helyett csak `counts[vote] += 1` áll | `KeyError: 'Eger'`: nem létező értéket nem lehet növelni |
| Pécs és Eger is 4 szavazatot kap (egy `Szeged` helyére `Pécs` kerül) | a győztes Eger: holtversenynél az marad, amelyik előbb bekerült |

**Továbbfejlesztési lehetőségek:**

- Holtversenynél írd ki az összes győztest.
- Kérj be egy mondatot, és számold meg, melyik betű hányszor szerepel benne.

---

## 13.5 Költségvetés

**Cél:** a havi kiadások sorai `kategória;összeg` alakúak. A program kategóriánként összesít és átlagol, majd egy bekért kategóriára válaszol.

**Minta kimenet:**

```text
élelmiszer: 3 tétel, 23000 Ft, átlagosan 7667 Ft
utazás: 2 tétel, 11950 Ft, átlagosan 5975 Ft
szórakozás: 2 tétel, 11000 Ft, átlagosan 5500 Ft
ruha: 1 tétel, 15990 Ft, átlagosan 15990 Ft
Melyik kategória? «utazás»
Erre 11950 Ft-ot költöttél.
```

> **Új elem: a `get()` metódus**
>
> A `get()` a kulcshoz tartozó értéket adja, de hiányzó kulcsnál nem áll le, hanem a **második argumentumot** adja vissza:
>
> ```python
> sums[category] = sums.get(category, 0) + amount
> ```
>
> Olvasd így: „az eddigi összeg, vagy 0, ha még nem volt ilyen, plusz a mostani”. Ez az egy sor kiváltja a 13.4 feladat négysoros elágazását, összegzésnél és megszámlálásnál is (`counts.get(category, 0) + 1`).

**Működés:**

1. Új fájl: `expenses.py`. A sorok: `élelmiszer;4590`, `utazás;9500`, `élelmiszer;12300`, `szórakozás;3200`, `élelmiszer;6110`, `szórakozás;7800`, `utazás;2450`, `ruha;15990`.
2. Két szótár kell: az egyik kategóriánként az összeget, a másik a tételek számát gyűjti.
3. Darabold a sorokat (6.6 feladat), és frissítsd mindkét szótárt.
4. Írd ki kategóriánként a tételek számát, az összeget és az átlagot.
5. Kérj be egy kategóriát, és írd ki, mennyit költöttél rá.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A bekért kategória `utazás` | a minta kimenet |
| A bekért kategória `sport` | `Erre 0 Ft-ot költöttél.`: a `get()` miatt nincs `KeyError` |
| Az összegek összege | 61940 Ft, ugyanannyi, mint a nyolc sor összege |

**Továbbfejlesztési lehetőségek:**

- Melyik kategória vitte el a legtöbb pénzt, és ez az összes kiadás hány százaléka?
- Adj meg kategóriánként keretet egy harmadik szótárban, és jelezd, melyiket lépted túl.

---

## 13.6 Telephelyek

**Cél:** a 11.4 feladat bérlistájából a program telephelyenként csoportosítja a dolgozókat, kiírja a létszámot és az átlagbért, majd felsorolja egy bekért telephely dolgozóit.

**Minta kimenet:**

```text
Telephelyek száma: 3
Győr: 4 fő, átlagbér: 500000 Ft
Budapest: 5 fő, átlagbér: 678000 Ft
Szeged: 3 fő, átlagbér: 481667 Ft
Melyik telephely? «Szeged»
   - Szabó Anna
   - Molnár Zsófia
   - Papp Zalán
```

> **Új elem: a szótár értéke lista is lehet**
>
> Ha a csoport tagjaira is szükség van, nem csak a számukra, az érték legyen lista:
>
> ```python
> sites: dict[str, list[Employee]] = {}
> for employee in employees:
>     if employee.site not in sites:
>         sites[employee.site] = []
>     sites[employee.site].append(employee)
> ```
>
> Új telephelynél előbb egy üres lista kerül a szótárba, és a dolgozó mindkét esetben a telephelye listájának a végére kerül. A `sites["Szeged"]` ezután egy közönséges objektumlista: minden ismert algoritmus működik rajta.

**Működés:**

1. Másold a [`payroll.txt`](data/payroll.txt) fájlt a `ch13` mappába. Új fájl: `sites.py`.
2. Az `Employee` osztályba most elég a név, a bér és a telephely. Olvasd be a fájlt objektumlistába.
3. Csoportosítsd a dolgozókat telephely szerint.
4. Írd ki a telephelyek számát, majd mindegyik létszámát és átlagbérét egész forintra.
5. Kérj be egy telephelyet, és sorold fel a dolgozóit, vagy írd ki: `Nincs ilyen telephely.`

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A bekért telephely `Szeged` | a minta kimenet; a létszámok összege 12 |
| A bekért telephely `Eger` | `Nincs ilyen telephely.` |
| Kihagyod az üres listát létrehozó két sort | `KeyError: 'Győr'` |

**Továbbfejlesztési lehetőségek:**

- Írd ki telephelyenként a legjobban kereső dolgozót.
- Csoportosítsd a dolgozókat a belépés éve szerint: a kulcs ekkor `int`.
- A kiegészítők E.4–E.15 feladatsoraiban több kérdés kér csoportonkénti számlálást. Oldd meg az E.15 utolsó kérdését szótárral.

---

## Összefoglalás

- A szótár kulcs–érték párokat tárol: `prices: dict[str, int] = {"tej": 449}`. Az értéket a kulccsal éred el: `prices["tej"]`.
- Értékadás új kulccsal: új pár. Értékadás meglévő kulccsal: az érték megváltozik.
- Az `in` a kulcsok között keres. Hiányzó kulcs kiolvasása `KeyError`.
- A `get(kulcs, alapérték)` hiányzó kulcsnál az alapértéket adja.
- Bejárás párokkal: `for name, price in prices.items():`.
- Megszámlálás és összegzés csoportonként egyetlen bejárással: `counts[x] = counts.get(x, 0) + 1`.
- Ha a csoport tagjai is kellenek, az érték lista.

A fejezet mintái egy programban:

```python
ORDERS: list[str] = ["pizza", "leves", "pizza", "saláta", "pizza", "leves"]
prices: dict[str, int] = {"pizza": 2890, "leves": 1490}

prices["saláta"] = 1990                          # új pár
prices["leves"] += 100                           # meglévő kulcs új értéke
print(f"{len(prices)} étel van az étlapon.")

counts: dict[str, int] = {}                      # megszámlálás szótárral
for order in ORDERS:
    counts[order] = counts.get(order, 0) + 1

income: int = 0
for name, count in counts.items():               # bejárás párokkal
    print(f"{name}: {count} adag, {count * prices[name]} Ft")
    income += count * prices[name]
print(f"Bevétel: {income} Ft")

name: str = input("Melyik étel érdekel? ")
if name in prices:                               # van-e ilyen kulcs?
    print(f"{name}: {prices[name]} Ft")
else:
    print("Ilyen étel nincs.")
```

## Mit ír ki?

Előbb írd le a szótár tartalmát papíron minden változás után, utána futtasd le.

```python
ages: dict[str, int] = {"Anna": 20, "Bence": 31, "Csilla": 27}

ages["Anna"] = 21
ages["Dávid"] = 40
print("A:", len(ages))
print("B:", ages["Anna"] + ages["Csilla"])
print("C:", "Bence" in ages, 31 in ages)
print("D:", ages.get("Emese", 0))

names: str = ""
for name in ages:
    names += name[0]
print("E:", names)

counts: dict[str, int] = {}
for letter in "banán":
    counts[letter] = counts.get(letter, 0) + 1
print("F:", counts)
print("G:", len(counts))

total: int = 0
for name, age in ages.items():
    if age > 25:
        total += 1
print("H:", total)
```

## Kapott program: kölcsönzések

A [`library_loans.py`](data/library_loans.py) fájl a jegyzet `data` mappájában van. Másold a `ch13` mappádba, és futtasd le, mielőtt bármit átírsz.

```python
# Kapott program a 13. fejezethez: könyvtári kölcsönzések olvasónként.
LOANS: list[str] = [
    "Kiss Dóra", "Nagy Bence", "Kiss Dóra", "Tóth Lili", "Nagy Bence", "Kiss Dóra",
    "Varga Máté", "Tóth Lili", "Kiss Dóra",
]

counts: dict[str, int] = {}
for reader in LOANS:
    counts[reader] = counts.get(reader, 0) + 1

for reader, count in counts.items():
    print(f"{reader}: {count} könyv")
```

**Előbb értsd meg:**

1. Mi a kulcs, és mi az érték a `counts` szótárban?
2. Milyen sorrendben jelennek meg az olvasók? Miért?
3. Mi történne, ha a `get()` második argumentuma 1 volna?

**Módosítsd:**

1. Írd ki az olvasók számát, és azt, ki kölcsönzött a legtöbbet.
2. Hányan vittek kettőnél több könyvet? A határ konstans legyen.
3. Kérj be egy nevet, és írd ki, hány könyvet kölcsönzött. Ha nem szerepel, ezt írd ki: `Nincs ilyen olvasó.`

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | 4 olvasó; a legtöbbet Kiss Dóra kölcsönzött; kettőnél többet 1 fő vitt |
| A bekért név `Tóth Lili` | 2 könyv |
| A bekért név `Peti` | `Nincs ilyen olvasó.` |
| A határt 1-re írod | 3 fő |

## Gyakorló feladatok

1. **Telefonkönyv.** Név–telefonszám szótár menüvel: keresés, felvétel, módosítás, kilépés. A telefonszám szöveg legyen, különben elvész az eleje.
2. **Dobókocka.** Dobj 600-szor, és számold meg szótárban, melyik szám hányszor jött ki. A kulcs most `int`.
3. **Morze.** Készíts szótárt tíz betű morzejelével (`"a": ".-"`), és fordíts le egy ezekből álló szót.
4. **Szavak hossza.** Kérj be egy mondatot, és csoportosítsd a szavait a hosszuk szerint: a kulcs a hossz, az érték a szavak listája.
5. **Könyvtár: szerzők.** Oldd meg újra a 11. fejezet 4. gyakorló feladatát szótárral, és hasonlítsd össze a két megoldást.
6. **Korcsoportok.** A [`race.txt`](data/race.txt) alapján írd ki korcsoportonként a létszámot és az átlagidőt. Az eredmény egyezzen a kiegészítők E.1 feladatsorának mintájával.
7. **Bankjegyek.** A 2.6 feladat címleteit tedd szótárba (címlet és darabszám), és járd be a kiíráshoz.

*Pythonosabban: kiegészítők, D.9 (`Counter`, szótárértelmezés).*

> **Vizsgaszemmel.**
>
> - A vizsgafeladatok a szótár nélkül is megoldhatók: a 9.7 és a 9.9 feladat mintája mindenre elég.
> - Ha biztosan megy, a „melyikből mennyi” kérdésre használhatod: rövidebb, és kevesebb benne a hibalehetőség.
> - Ha bizonytalan vagy benne, a vizsgán maradj a listáknál.

---

# 14 – Kivételkezelés: ha valami rosszul sül el

| | |
|---|---|
| **Témakör** | kivétel (exception), `try`–`except`; `ValueError`, `ZeroDivisionError`, `FileNotFoundError`, `IndexError`; bekérés negatív és tizedes számmal; hiányzó fájl; hibás sorok kihagyása; `raise`, a hiba üzenete (`as error`) |
| **Előfeltétel** | 07. fejezet: függvények; a 14.3–14.6 feladathoz a 10. és a 11. fejezet is |
| **Törzsfeladatok** | 14.1, 14.2, 14.3, 14.4 |
| **Becsült idő** | 1 alkalom (kb. 3,5 óra) |

A vizsgához ez a fejezet sem kell. A 11. fejezet után bármikor elővehető.

Eddig kétféleképp bántál a hibákkal: vagy **megelőzted** őket (`isdigit()`, `if`), vagy a program piros hibaüzenettel leállt. Van olyan hiba, amelyet nem tudsz megelőzni: a felhasználó letörli a fájlt, vagy olyat gépel be, amire nem gondoltál. Ebben a fejezetben megtanulod **elkapni** a hibát, és eldönteni, mi történjen helyette. A C#-ban ugyanez a szerkezet `try`–`catch` néven szerepel.

**Olvasnivaló a fejezethez:** [Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html) (a hivatalos Python-oktatóanyagból, angolul).

---

## 14.1 Közös számla

**Cél:** a program elosztja az éttermi számlát, és rossz adatnál sem áll le hibaüzenettel.

**Minta kimenet:**

```text
Mennyi a számla (Ft)? «12600»
Hányan fizettek? «4»
Fejenként 3150 Ft.
Viszontlátásra!
```

Rossz adatokkal:

```text
Mennyi a számla (Ft)? «12600»
Hányan fizettek? «négy»
Egész számot kell megadni.
Viszontlátásra!
```

```text
Mennyi a számla (Ft)? «12600»
Hányan fizettek? «0»
Legalább egy ember kell a fizetéshez.
Viszontlátásra!
```

> **Új elem: kivétel és `try`–`except`**
>
> Ha a Python futás közben olyasmihez ér, amit nem tud végrehajtani, **kivételt** (exception) dob. Ha senki nem kapja el, a program leáll: ezt láttad eddig piros hibaüzenetként. Az utolsó sor eleje a kivétel **típusa**, például `ValueError`.
>
> ```python
> try:
>     people: int = int(input("Hányan fizettek? "))
>     print(12600 / people)
> except ValueError:
>     print("Egész számot kell megadni.")
> except ZeroDivisionError:
>     print("Legalább egy ember kell a fizetéshez.")
> ```
>
> - A `try` blokkban az áll, ami **elromolhat**.
> - Ha hiba történik, a blokk hátralévő része kimarad, és a hiba típusához tartozó `except` ág fut le.
> - Ha nincs hiba, minden `except` ág kimarad.
> - A program mindkét esetben a szerkezet **után** folytatódik.

> **Jó tudni: mindig nevezd meg a hibát**
>
> A típus nélküli `except:` minden hibát elnyel, az elgépelt változónevet is. A program ilyenkor úgy tesz, mintha a felhasználó hibázott volna, és te hiába keresed, mi a baj. Csak azt a kivételt kapd el, amelyikre számítasz. A `try` blokk is legyen rövid.

> **Háttér: a legdrágább kezeletlen kivétel**
>
> Az európai Ariane 5 rakéta 1996. június 4-én, az első útján, alig negyven másodperccel az indítás után letért a pályájáról, és megsemmisült. A vezérlőprogram egy nagy valós számot próbált túl kicsi egész típussá alakítani, az érték nem fért bele, és kivétel keletkezett. Erre az esetre a program nem volt felkészítve, a számítógép leállt. A tartalék ugyanígy járt, mert azon is ez a program futott.
>
> A programrészt a lassabb Ariane 4-ből vették át, ahol évekig hibátlanul működött. A tanulság nem az, hogy mindent `try` blokkba kell tenni, hanem az, hogy végig kell gondolni: mi történik, ha egy adat nem olyan, amilyenre számítottál.

**Működés:**

1. Új mappa: `ch14`, benne új fájl: `division.py`.
2. A `try` blokkban kérd be a számla összegét és a létszámot, és írd ki az egy főre jutó összeget egész forintra.
3. Írd meg a két `except` ágat a minta szerint.
4. A szerkezet után a program minden esetben köszönjön el.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `12600` és `4`; `12600` és `négy`; `12600` és `0` | a három minta kimenet |
| Az összeg helyére írsz betűt | `Egész számot kell megadni.`; a létszámot már nem kérdezi meg |
| Törlöd a `ZeroDivisionError` ágat, a létszám `0` | a program leáll: a `ValueError` ág más típusú hibára való |
| A létszám `-4` | `Fejenként -3150 Ft.`: ez nem kivétel, ezt továbbra is neked kell `if`-fel kiszűrnöd |

**Továbbfejlesztési lehetőségek:**

- A negatív létszámra is a második üzenet jelenjen meg.
- A borravaló százalékát is kérd be.

---

## 14.2 Bekérés, második kiadás

**Cél:** olyan bekérő függvények, amelyek a negatív és a tizedes számot is elfogadják. A program egy nap időjárási adatait kéri be velük.

**Minta kimenet:**

```text
Hány fok volt reggel? «mínusz három»
Egész számot írj be!
Hány fok volt reggel? «-3»
Hány fok volt délben? «12»
Hány milliméter eső esett? «sok»
Számot írj be!
Hány milliméter eső esett? «4,5»
A felmelegedés: 15 fok, a csapadék: 4.5 mm
```

> **Új elem: próbáld meg, amíg nem sikerül**
>
> A 7.5 feladat `read_int()` függvénye az `isdigit()` miatt a `-3` szöveget is elutasította. Kivételkezeléssel nem kell kitalálnod, milyen a jó szöveg: az `int()` maga mondja meg.
>
> ```python
> def read_int(prompt: str) -> int:
>     while True:
>         try:
>             return int(input(prompt))
>         except ValueError:
>             print("Egész számot írj be!")
> ```
>
> Ha az átalakítás sikerül, a `return` rögtön kilép a függvényből. Ha nem, az `except` ág üzenete után a ciklus újra kérdez.

**Működés:**

1. Új fájl: `read_number.py`.
2. Írd meg a `read_int()` függvényt, és a mintájára a `read_float()` függvényt. Ez utóbbi az átalakítás előtt a tizedesvesszőt cserélje pontra (`replace()`).
3. Kérd be a reggeli és a déli hőmérsékletet egész számként, az eső mennyiségét tizedes törtként.
4. Írd ki a felmelegedést és a csapadékot egy tizedesjegyre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta bemenetei | a minta kimenet |
| Reggel `4`, délben `-2` | a felmelegedés -6 fok |
| `3.5` a hőmérsékletre | újra kérdez: az `int()` a tizedes törtet nem fogadja el |
| `4.5` és `4,5` az esőre | mindkettő jó |
| Csak Entert nyomsz | újra kérdez: az üres szöveg sem szám |

**Továbbfejlesztési lehetőségek:**

- Kapjon a `read_int()` alsó és felső határt is, ahogy a 7.5 feladatban.
- Tedd a két függvényt egy `safe_input` modulba (7.6), és használd a következő feladatokban.

---

## 14.3 Melyik fájl?

**Cél:** a program bekéri egy szöveges fájl nevét, és kiírja a sorai számát meg az első sorát. Ha nincs ilyen fájl, nem áll le, hanem új nevet kér.

**Minta kimenet:**

```text
A fájl neve: «nevek.txt»
Nem találom: nevek.txt
A fájl neve: «names»
Nem találom: names
A fájl neve: «names.txt»
8 sor van a fájlban.
Az első: Kiss Dóra
```

> **Új elem: a hívó kapja el a hibát**
>
> A kivételnek nem ott kell lekezelve lennie, ahol keletkezik. Ha a függvény nem kapja el, a kivétel **továbbmegy a hívóhoz**:
>
> ```python
> try:
>     rows = read_lines(file_name)
>     is_loaded = True
> except FileNotFoundError:
>     print(f"Nem találom: {file_name}")
> ```
>
> A `read_lines()` csak olvas. Azt, hogy hiányzó fájlnál mi történjen, a főprogram dönti el, mert ő tud új nevet kérni. Az `is_loaded = True` sor csak akkor fut le, ha a beolvasás sikerült.

**Működés:**

1. Másold a [`names.txt`](data/names.txt) fájlt a `ch14` mappába. Új fájl: `open_file.py`.
2. Írj `read_lines(file_name: str) -> list[str]` függvényt, amely a fájl megtisztított sorait adja vissza.
3. A főprogram addig kérjen fájlnevet, amíg a beolvasás nem sikerül.
4. Írd ki a sorok számát és az első sort.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta bemenetei | a minta kimenet |
| A programod nevét adod meg: `open_file.py` | működik: a programod is szöveges fájl |
| Üres fájl nevét adod meg | `IndexError` az utolsó sornál: a beolvasás sikerült, de nincs első sor. Ezt `if`-fel előzd meg |

**Továbbfejlesztési lehetőségek:**

- Három sikertelen próbálkozás után a program álljon le udvariasan.
- Ha a név végéről hiányzik a `.txt`, tedd hozzá.

---

## 14.4 Hibás sorok

**Cél:** egy időjárás-állomás naplójában néhány sor hibás. A program ezeket jelzi és kihagyja, a többiből átlagot számol.

A [`weather_log.txt`](data/weather_log.txt) első öt sora:

```text
2026-03-01;6.5
2026-03-02;8.1
2026-03-03;hiba
2026-03-04;7.4
2026-03-05
```

**Minta kimenet:**

```text
Hibás sor (3.): 2026-03-03;hiba
Hibás sor (5.): 2026-03-05
Hibás sor (7.): 2026-03-07;9,8
Hibás sor (9.): 2026-03-09;
Hibás sor (10.):
Jó sorok: 6, hibás sorok: 5
Átlaghőmérséklet: 7.1 fok
```

> **Új elem: több hiba egy ágban, soronként**
>
> Ha két hibára ugyanaz a válasz, a típusokat zárójelben sorold fel:
>
> ```python
> try:
>     measurements.append(Measurement(line))
> except (ValueError, IndexError):
>     print(f"Hibás sor ({line_number}.): {line.strip()}")
> ```
>
> A `ValueError` a számmá nem alakítható mező, az `IndexError` a hiányzó mező hibája. Mindkettő a konstruktorban keletkezik, és ott a sor feldolgozása félbeszakad: az `append()` már nem fut le, így hibás objektum nem kerülhet a listába.
>
> A `try` a cikluson **belül** áll. Ha kívülre kerülne, az első hibás sor után az egész beolvasás véget érne.

**Működés:**

1. Másold a `weather_log.txt` fájlt a `ch14` mappába. Új fájl: `weather_log.py`.
2. Írj `Measurement` osztályt a dátummal és a hőmérséklettel.
3. Olvasd be a fájlt; közben számold a sorokat, és a hibásakat írd ki a sorszámukkal.
4. Írd ki a jó és a hibás sorok számát, majd az átlagot egy tizedesjegyre.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet |
| Csak `except ValueError:` áll a programban | az 5. sornál leáll: `IndexError` |
| A `try` a `for` elé kerül | egyetlen hibaüzenet, és csak az első két sor kerül a listába |

**Továbbfejlesztési lehetőségek:**

- A `9,8` csak a tizedesvessző miatt hibás: tisztítsd meg a konstruktorban, és nézd meg, hogyan változik az átlag.
- Írd a hibás sorokat egy `bad_rows.txt` fájlba.

---

## 14.5 Bankszámla

**Cél:** olyan számla osztály, amely nem hajt végre lehetetlen műveletet, hanem szól a hívónak.

**Minta kimenet:**

```text
Az első kifizetés sikerült.
Hiba: Nincs elég pénz a számlán, az egyenleg 30000 Ft.
Kiss Dóra egyenlege: 30000 Ft
```

> **Új elem: `raise` és a hiba üzenete**
>
> Kivételt te is dobhatsz, ha a kapott adat megsérti a szabályaidat:
>
> ```python
> def withdraw(self, amount: int) -> None:
>     if amount > self.balance:
>         raise ValueError(f"Nincs elég pénz a számlán, az egyenleg {self.balance} Ft.")
>     self.balance -= amount
> ```
>
> A `raise` azonnal kilép a metódusból, ezért az egyenleg nem változik. A hívó az `as` szóval kapja meg az üzenetet:
>
> ```python
> except ValueError as error:
>     print(f"Hiba: {error}")
> ```
>
> Így az osztály nem ír a képernyőre, csak jelez. Hogy a hiba a terminálban, egy ablakban vagy egy weboldalon jelenik-e meg, az a hívó dolga.

**Működés:**

1. Új fájl: `account.py`. Az `Account` osztály a tulajdonos nevét kapja, az egyenleg 0-ról indul.
2. Írd meg a `deposit()` és a `withdraw()` metódust. Mindkettő `ValueError` kivételt dob, ha az összeg nem pozitív; a kifizetés akkor is, ha nincs rá elég pénz.
3. A főprogram fizessen be 50 000 Ft-ot, majd próbáljon kivenni 20 000, utána 45 000 forintot.
4. A végén írd ki az egyenleget.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod | a minta kimenet; a sikertelen kifizetés nem változtat az egyenlegen |
| A második kifizetés 30 000 Ft | sikerül, az egyenleg 0 Ft: a teljes összeg kivehető |
| `account.deposit(-500)` a `try` blokkban | `Hiba: Az összeg legyen pozitív.` |
| `account.deposit(-500)` a `try` blokkon kívül | a program leáll, a hibaüzenet utolsó sorában a te szöveged áll |

**Továbbfejlesztési lehetőségek:**

- Írj `transfer(source: Account, target: Account, amount: int) -> None` függvényt. Ha a kifizetés nem sikerül, a másik számlára se kerüljön pénz.
- Írj menüt, amely a felhasználótól kéri az összegeket, a 14.2 feladat `read_int()` függvényével.

---

## 14.6 Kiadásnapló

**Cél:** egy kis program, amelyet tényleg lehet használni: fájlban vezeti a kiadásaidat, és semmilyen bevitelre nem áll le.

**Minta kimenet** (első indítás, a fájl még nem létezik):

```text
Még nincs mentett adat, üres listával indulok.
Eddig 0 tétel, összesen 0 Ft.
Új tétel (név;összeg): «kenyér;890»
Mentve.
Új tétel (név;összeg): «mozijegy 2400»
A név és az összeg közé tegyél pontosvesszőt.
Új tétel (név;összeg): «mozijegy;sok»
Hibás összeg: invalid literal for int() with base 10: 'sok'
Új tétel (név;összeg): «mozijegy;-5»
Hibás összeg: Az összeg legyen pozitív.
Új tétel (név;összeg): «mozijegy;2400»
Mentve.
Új tétel (név;összeg): «»
Összesen 2 tétel, 3290 Ft.
```

Második indítás:

```text
Eddig 2 tétel, összesen 3290 Ft.
Új tétel (név;összeg): «»
Összesen 2 tétel, 3290 Ft.
```

> **Új elem: a hiányzó fájl nem mindig hiba**
>
> Az első indításkor természetes, hogy még nincs mentett adat. Ilyenkor az `except` ág nem hibát jelent, hanem egy normális kezdőállapotot: üres listát.
>
> ```python
> def load_expenses() -> list[Expense]:
>     expenses: list[Expense] = []
>     try:
>         with open(FILE_NAME, encoding="utf-8") as file:
>             for line in file:
>                 expenses.append(Expense(line))
>     except FileNotFoundError:
>         print("Még nincs mentett adat, üres listával indulok.")
>     return expenses
> ```

**Működés:**

1. Új fájl: `wallet.py`. Az `Expense` osztály a `név;összeg` alakú sort dolgozza fel; ha az összeg nem pozitív, `ValueError` kivételt dob.
2. A `load_expenses()` a `wallet.txt` fájlból tölti be a tételeket, vagy üres listát ad vissza.
3. A `save_expense()` egy tételt fűz a fájl végére (`"a"` mód).
4. A főprogram kiírja az eddigi összeget, majd üres sorig új tételeket kér, és a jókat elmenti. A hiányzó pontosvesszőre és a hibás összegre külön üzenet jár.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta bemenetei, majd újraindítás | a két minta kimenet |
| Megnyitod a `wallet.txt` fájlt | két sor: `kenyér;890` és `mozijegy;2400`; hibás sor nem került bele |
| Kézzel elrontasz egy sort a fájlban, és újraindítod | a program `ValueError` vagy `IndexError` hibával leáll: ezt a betöltés még nem kezeli |

**Továbbfejlesztési lehetőségek:**

- Az elrontott fájlt is kezeld: a hibás sorokat hagyd ki, ahogy a 14.4 feladatban.
- A `ValueError` üzenete a `sok` szóra angol. Kapd el a konstruktorban, és dobj helyette magyar szövegűt.
- Vegyél fel kategóriát harmadik mezőnek, és írd ki kategóriánként az összeget szótárral (13.5).

---

## Összefoglalás

- A futás közbeni hiba neve **kivétel**. Ha senki nem kapja el, a program leáll.
- A `try` blokkban az áll, ami elromolhat; az `except` ág a megnevezett hibára fut le. Utána a program folytatódik.
- A gyakori típusok: `ValueError` (rossz érték), `IndexError` (nincs ilyen elem), `KeyError` (nincs ilyen kulcs), `ZeroDivisionError`, `FileNotFoundError`.
- Bekérésnél a `try` egy `while True` cikluson belül áll, és siker esetén `return` lép ki belőle.
- Beolvasásnál a `try` a cikluson belül van, így egy hibás sor nem viszi magával a többit.
- A `raise ValueError("…")` saját szabály megsértését jelzi; az üzenetet az `except … as error` adja oda.
- Amit egyszerű feltétellel meg tudsz előzni, azt továbbra is `if`-fel oldd meg.

A fejezet mintái egy programban:

```python
ROWS: list[str] = ["alma;450", "körte;ötszáz", "szilva", "barack;890"]


def read_int(prompt: str) -> int:
    while True:                                  # addig kérdez, amíg nem sikerül
        try:
            return int(input(prompt))
        except ValueError:
            print("Egész számot írj be!")


def unit_price(row: str) -> int:
    price: int = int(row.split(";")[1])          # IndexError vagy ValueError is lehet
    if price > 800:
        raise ValueError("túl drága")            # saját szabály, saját üzenet
    return price


for row in ROWS:
    try:
        print(f"{row}: rendben, {unit_price(row)} Ft")
    except IndexError:
        print(f"{row}: hiányzik az ár")
    except ValueError as error:
        print(f"{row}: hiba ({error})")

try:
    with open("nincs_ilyen.txt", encoding="utf-8") as file:
        print(len(file.readlines()))
except FileNotFoundError:
    print("Nincs ilyen fájl.")

print(f"Rendben, {read_int('Darab: ')} darab.")
```

## Mit ír ki?

Figyeld meg, melyik sornál szakad meg a `try` blokk.

```python
def convert(text: str) -> int:
    try:
        number: int = int(text)
        print("jó", end=" ")
        return number
    except ValueError:
        print("rossz", end=" ")
        return -1


print("A:", convert("12"))
print("B:", convert("12.5"))
print("C:", convert(" 7 "))

numbers: list[int] = [4, 8]
try:
    print("D:", numbers[1])
    print("E:", numbers[2])
    print("F:", numbers[0])
except IndexError:
    print("G: nincs ilyen elem")

total: int = 0
for text in ["3", "x", "5", "", "2"]:
    try:
        total += int(text)
    except ValueError:
        total += 100
print("H:", total)
```

## Kapott program: valutaváltó

A [`converter.py`](data/converter.py) fájl a jegyzet `data` mappájában van. Másold a `ch14` mappádba, és futtasd le jó és rossz adattal is.

```python
# Kapott program a 14. fejezethez: valutaváltó.
EUR_RATE: float = 392.5

amount: int = int(input("Hány forintot váltasz? "))
print(f"{amount / EUR_RATE:.2f} eurót kapsz.")
```

**Előbb értsd meg:**

1. Milyen bevitelnél áll le a program, és mi a kivétel típusa?
2. Mi történik negatív összegnél? Ez is kivétel?

**Módosítsd:**

1. A program ne álljon le rossz adatnál, hanem írja ki: `Egész számot írj be!`, és kérdezzen újra.
2. Az átváltás kerüljön `to_euro(amount: int) -> float` függvénybe, amely nem pozitív összegnél `ValueError` kivételt dob ezzel az üzenettel: `Az összeg legyen pozitív.` A főprogram ezt is írja ki, és kérdezzen újra.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `sok`, `0`, `50000` | két hibaüzenet (mindkettő a saját szövegével), majd `127.39 eurót kapsz.` |
| `-100` | `Az összeg legyen pozitív.` |
| `50 000` | `Egész számot írj be!`: a szóköz miatt nem szám |

## Gyakorló feladatok

1. **Számológép.** Alakítsd át a 3.8 feladatot: a betűt és a nullával osztást is kivétel kezelje.
2. **Hőmérséklet-napló.** Kérj be hőmérsékleteket üres sorig (negatív is lehet), és írd ki az átlagot. A rossz adat ne szakítsa meg a bevitelt.
3. **Hányadik elem?** Írj ki egy ötelemű listát, kérj be egy sorszámot, és írd ki azt az elemet. A túl nagy sorszámot `IndexError` kivétellel kezeld. Mi történik a −1 bevitelnél, és miért?
4. **Fájlmásoló.** Kérd be egy szöveges fájl nevét és a másolat nevét, és másold át a sorokat. Ha nincs ilyen fájl, a program közölje.
5. **Életkor-ellenőrző.** Írj `check_age(age: int) -> None` függvényt, amely 0 alatt és 120 fölött `ValueError` kivételt dob a megfelelő üzenettel. Próbáld ki egy ciklusban öt értékkel.
6. **Bérlista, hibatűrően.** Ronts el két sort a [`payroll.txt`](data/payroll.txt) másolatában, és írd át a 11.4 programot úgy, hogy a jó sorokból így is kiszámolja az átlagbért.
7. **Árlista.** A 13.1 feladat árlistájából kérj be terméket, és a hiányzó kulcsot `KeyError` kivétellel kezeld. Melyik változat olvashatóbb: ez, az `in` vagy a `get()`?

*Pythonosabban: kiegészítők, D.10 (saját kivételtípus, `assert`).*

> **Vizsgaszemmel.**
>
> - A vizsgán az `if` és az `isdigit()` teljes értékű megoldás: ha a feladat csak pozitív egész számot kér, több nem kell.
> - A `try`–`except` akkor segít, ha negatív vagy tizedes szám is jöhet.
> - Beolvasásnál ne nyeld el a hibát: ha a fájl nincs meg, a piros hibaüzenetből tudod meg a leggyorsabban, mi a baj.

# Fogalomtár

A jegyzet legfontosabb fogalmai betűrendben. Az utolsó oszlop azt a feladatot vagy fejezetet mutatja, ahol a fogalom először szerepel: ott találod a részletes magyarázatot és a példát.

| Fogalom | Angolul | Mit jelent? | Hol? |
|---|---|---|---|
| **adatsor** | record | a fájl egy sora: egy dolog összetartozó adatai elválasztó karakterrel tagolva | 6.6, 10.3 |
| **alapértelmezett érték** | default value | a paraméter értéke, ha a hívás nem ad meg hozzá argumentumot | 7.2 |
| **algoritmus** | algorithm | egy feladat megoldásának lépései pontos sorrendben | 08 |
| **argumentum** | argument | a függvény hívásakor a zárójelek közé írt érték | 1.2, 7.2 |
| **attribútum** | attribute | az objektumhoz tartozó változó (adattag): `self.name` | 10.1 |
| **behúzás** | indentation | a sor eleji négy szóköz, amely megmutatja, mely sorok tartoznak egy blokkba | 3.1 |
| **bejárás** | traversal | a szöveg vagy a lista elemeinek sorra vétele ciklussal | 5.7, 6.1 |
| **blokk** | block | együtt végrehajtott, azonos mértékben behúzott sorok | 3.1 |
| **ciklus** | loop | utasítások ismétlése: `while` (amíg egy feltétel igaz) vagy `for` (egy sorozat elemeire) | 4.1, 5.1 |
| **ciklusmag** | loop body | a ciklus behúzott blokkja: ez ismétlődik | 4.1 |
| **ciklusváltozó** | loop variable | a ciklus menetét vezérlő változó | 4.1, 5.1 |
| **csomag** | package | több összetartozó modul egy mappában | 7.6 |
| **egész osztás** | floor division | `//`: az osztás eredményének egész része | 2.5 |
| **egész szám** | integer | tizedesjegy nélküli szám, a típusa `int` | 1.6 |
| **elágazás** | branch | a program a feltételtől függően más utasításokat hajt végre: `if`, `elif`, `else` | 3.1 |
| **eldöntés** | existence check | algoritmus: van-e a listában adott tulajdonságú elem; az eredmény logikai érték | 9.4 |
| **elem** | element | a lista egy tagja; indexszel érhető el | 6.1 |
| **elválasztó** | separator | az adatokat tagoló karakter, például `;` az adatsorban | 1.4, 6.5 |
| **értékadás** | assignment | `=`: a jobb oldal értéke a bal oldali változóba kerül | 2.1 |
| **érték (szótárban)** | value | a szótár párjának második fele, amely a kulcshoz tartozik | 13.1 |
| **értelmező** | interpreter | a program, amely a `.py` fájlt sorról sorra végrehajtja | 0.3, 1.2 |
| **escape karakter** | escape sequence | fordított perjellel kezdődő különleges jel a szövegben: `\n`, `\t` | 1.4 |
| **fájl** | file | névvel ellátott adat a lemezen | 0.2 |
| **feltétel** | condition | kifejezés, amelynek az értéke igaz vagy hamis | 3.1 |
| **főprogram** | main program | a függvények és az osztályok alatt álló utasítások: itt indul a tényleges munka | 7.1 |
| **f-string** | formatted string | `f"…{name}…"`: szöveg, amelybe a kapcsos zárójelek helyére érték kerül | 2.1 |
| **forráskód** | source code | a program szövege, ahogy az ember megírja | 0.1 |
| **függvény** | function | névvel ellátott, meghívható programrész | 1.2, 7.1 |
| **gyűjtőváltozó** | accumulator | változó, amelyben a ciklus az eredményt gyűjti (összeg, darabszám) | 4.5 |
| **hibakereső** | debugger | eszköz, amellyel a program megállítható és soronként léptethető | 4.5 |
| **hibaüzenet** | error message | a Python jelzése arról, hogy melyik sorban milyen hiba miatt állt le a program | 1.5 |
| **hívás** | call | a függvény elindítása a nevével és zárójelekkel: `greet("Anna")` | 7.1 |
| **index** | index | az elem sorszáma a szövegben vagy a listában; 0-tól indul | 5.7, 6.1 |
| **kifejezés** | expression | értékekből, változókból és műveletekből álló képlet, amelynek értéke van | 2.4 |
| **kiterjesztés** | extension | a fájlnév pont utáni része: `.py`, `.txt` | 0.2 |
| **kiválogatás** | filtering | algoritmus: a feltételnek megfelelő elemek új listába kerülnek | 5.5, 8.5 |
| **kivétel** | exception | a futás közben fellépő hiba, amely elkapható; ha senki nem kapja el, a program leáll | 14.1 |
| **kivételkezelés** | exception handling | a futás közbeni hiba elfogása `try`–`except` szerkezettel, hogy a program ne álljon le | 14.1 |
| **kódolás** | encoding | a szabály, amely szerint a karakterek a fájlban tárolódnak; a jegyzetben mindig UTF-8 | 11.1 |
| **konstans** | constant | érték, amely a program futása alatt nem változik; a neve csupa nagybetű | 2.3 |
| **konstruktor** | constructor | az `__init__` függvény: új objektum készítésekor fut le, és beállítja az attribútumokat | 10.1 |
| **kulcs** | key | a szótár párjának első fele: ezzel érhető el az érték | 13.1 |
| **kulcsszó** | keyword | a Python saját szava (`if`, `for`, `class`); névnek nem használható | 2.1 |
| **léptetés** | update | a ciklusváltozó módosítása a ciklusmagban | 4.1 |
| **lineáris keresés** | linear search | algoritmus: hol van a listában a keresett elem; ha nincs, az eredmény −1 | 9.6 |
| **lista** | list | több érték egy változóban, sorrendben, indexszel elérhetően | 6.1 |
| **logikai érték** | Boolean | `True` vagy `False`; a típusa `bool` | 3.1 |
| **logikai operátor** | logical operator | `and`, `or`, `not`: feltételek összekapcsolása és tagadása | 3.7 |
| **lokális változó** | local variable | a függvényben létrehozott változó; csak ott létezik | 7.5 |
| **mappa** | folder | fájlok és további mappák tárolója (könyvtár) | 0.2 |
| **maradék** | remainder | `%`: az egész osztás maradéka | 2.5 |
| **maximumkiválasztás** | finding the maximum | algoritmus: melyik a legnagyobb elem, és hol van | 9.1, 9.2 |
| **megjegyzés** | comment | a `#` utáni szöveg: az embernek szól, a Python átugorja | 1.3 |
| **megszámlálás** | counting | algoritmus: hány elem felel meg egy feltételnek | 5.5, 8.3 |
| **metódus** | method | egy adathoz vagy objektumhoz tartozó függvény; ponttal hívható: `text.lower()` | 3.6, 10.6 |
| **minimumkiválasztás** | finding the minimum | algoritmus: melyik a legkisebb elem, és hol van | 9.3 |
| **mód** | mode | a fájl megnyitásának célja: olvasás (`"r"`), írás (`"w"`), hozzáfűzés (`"a"`) | 11.6 |
| **modul** | module | egy `.py` fájl, amelynek a függvényei és osztályai `import` után használhatók | 3.9, 7.6 |
| **nevezetes algoritmus** | – | gyakori feladattípus bevált megoldása (programozási tétel): összegzés, megszámlálás, keresés… | 08 |
| **nyomkövetés** | tracing | a változók értékének követése lépésről lépésre, táblázatban | 8.1 |
| **objektum** | object | egy osztály alapján készült, saját adatokkal rendelkező példány | 10.1 |
| **objektumlista** | list of objects | lista, amelynek minden eleme ugyanannak az osztálynak egy objektuma | 10.2 |
| **operátor** | operator | műveleti jel: `+`, `*`, `==`, `and` | 1.6 |
| **osztály** | class | saját típus: megadja, milyen adatai és metódusai vannak az objektumainak | 10.1 |
| **összegzés** | summation | algoritmus: az elemek összege gyűjtőváltozóban | 4.5, 8.1 |
| **paraméter** | parameter | a függvény fejében megadott változó, amely híváskor megkapja az argumentum értékét | 7.2 |
| **párhuzamos listák** | parallel lists | több lista, amelyekben az azonos indexű elemek tartoznak össze | 8.7 |
| **példányosítás** | instantiation | objektum készítése az osztályból: `Contact(…)` | 10.1 |
| **programozási nyelv** | programming language | szigorú szabályú nyelv, amelyen a gépnek szóló utasításokat leírjuk | 0.1 |
| **relációs operátor** | comparison operator | összehasonlító jel: `==`, `!=`, `<`, `<=`, `>`, `>=` | 3.1 |
| **rövidített értékadás** | augmented assignment | `+=`, `-=`, `*=`…: a változó új értéke a régiből számolódik | 2.6 |
| **string** | string | szöveg (karakterlánc); a típusa `str` | 1.2 |
| **számláló** | counter | változó, amely azt számolja, hányszor történt meg valami | 4.3 |
| **szelet** | slice | a szöveg vagy a lista egy darabja: `word[1:4]` | 5.8 |
| **szemantika** | semantics | a leírt utasítások jelentése: mit csinál a program | 0.1 |
| **szignatúra** | signature | a függvény neve, paraméterei és visszatérési típusa együtt | 7.7 |
| **szintaxis** | syntax | a nyelv írásszabályai: hogyan kell helyesen leírni az utasításokat | 0.1 |
| **szöveges fájl** | text file | olvasható karaktereket tartalmazó fájl; a jegyzet adatfájljai ilyenek | 11.1 |
| **szótár** | dictionary | kulcs–érték párokat tároló adatszerkezet; a típusa `dict` | 13.1 |
| **terminál** | terminal | ablak, amelybe a program ír, és amelyben a bemenetet várja | 0.3 |
| **típus** | type | megmondja, milyen adat van a változóban, és mit lehet vele csinálni: `int`, `float`, `str`, `bool` | 1.6, 2.2 |
| **típuskonverzió** | type conversion | átalakítás egyik típusból a másikba: `int("12")`, `str(12)` | 2.2 |
| **töréspont** | breakpoint | megjelölt sor, amelynél a hibakereső megállítja a programot | 4.5 |
| **type hint** | type hint | típusjelölés: a változó neve után kettősponttal megadott típus (`age: int`) | 2.2 |
| **utasítás** | statement | a program egy lépése; általában egy sor | 01 |
| **útvonal** | path | megadja, melyik mappában van a fájl | 0.2 |
| **valós szám** | floating-point number | tizedesjegyeket is tartalmazó szám, a típusa `float` | 1.6 |
| **változó** | variable | névvel ellátott tároló a memóriában | 2.1 |
| **végjel** | sentinel value | megbeszélt érték, amely a bevitel végét jelzi | 4.5 |
| **végtelen ciklus** | infinite loop | ciklus, amelynek a feltétele soha nem válik hamissá | 4.1 |
| **véletlenszám** | random number | előre nem ismert szám a `random` modulból | 4.4 |
| **visszatérési érték** | return value | az eredmény, amelyet a függvény a `return` utasítással a hívónak átad | 7.3 |
