# Python programozási alapok

Jegyzet és feladatgyűjtemény az ágazati alapvizsga „Programozás Pythonban” feladatához. Teljesen kezdőknek szól: az első fejezet a fájlokkal, a mappákkal és a munkakörnyezettel indul, a tizenkettedik teljes vizsgafeladatsorokkal zár. Egy fejezet egy alkalom anyaga.

**Verzió:** [0.12.1](https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v0.12.1) (lásd [CHANGELOG.md](CHANGELOG.md)) · **Licenc:** [CC BY-NC-SA 4.0](LICENSE)

Legfrissebb verzió: https://github.com/JuhaszZoltan/PythonBasics2026/releases/latest

A kiadás oldaláról három fájl tölthető le (a név végén a verziószám áll):

- `PythonBasicsNotes2026ByJZv….pdf`: a jegyzet.
- `PythonBasicsExtras2026ByJZv….pdf`: a kiegészítők (A–F függelék).
- `PythonBasicsFiles2026ByJZv….zip`: a feladatok fájljai, vagyis a `data` mappa az adatfájlokkal és a kapott programokkal.

## Jegyzet

[python-notes.md](python-notes.md)

| Fejezet | Téma | Állapot |
|---|---|---|
| 01 | Első lépések: mappa, VS Code, első program | lektorálásra vár |
| 02 | Változók, bekérés, számolás | lektorálásra vár |
| 03 | Elágazások | lektorálásra vár |
| 04 | Ismétlés feltétellel: `while` és a véletlen | lektorálásra vár |
| 05 | Számlálós ciklus és szövegek: `for`, `range()`, `str` | lektorálásra vár |
| 06 | Listák | lektorálásra vár |
| 07 | Függvények és modulok | lektorálásra vár |
| 08 | Nevezetes algoritmusok I.: összegzés, átlag, megszámlálás, kiválogatás | lektorálásra vár |
| 09 | Nevezetes algoritmusok II.: minimum, maximum, eldöntés, keresés | lektorálásra vár |
| 10 | Saját típus: osztály és objektum | lektorálásra vár |
| 11 | Fájlkezelés | lektorálásra vár |
| 12 | Vizsgafelkészítés: teljes feladatsorok | lektorálásra vár |

A célokat és az alapelveket (típusjelölés mindenhol, kézzel megírt algoritmusok, kevés matematika, miért nincs mintamegoldás) a jegyzet elején „A jegyzetről: célok és elvek” rész foglalja össze.

A 01–11. fejezet fejlécében a **Törzsfeladatok** sor mutatja, mely feladatok kellenek feltétlenül a továbbhaladáshoz. Minden fejezet végén összefoglalás, „Mit ír ki?” kérdések, egy módosítandó kapott program és gyakorló feladatok állnak; a jegyzetet fogalomtár zárja.

## Kiegészítők

[python-appendices.md](python-appendices.md)

| Függelék | Tartalom | Állapot |
|---|---|---|
| A – Kihívások | 33 matekos és versenyjellegű feladat három szinten, pontgyűjtő lappal és jelvényekkel | lektorálásra vár |
| B – Klasszikus programozási példák | 11 feladat a FizzBuzztól Hanoi tornyaiig | lektorálásra vár |
| C – Teknőcgrafika | 13 rajzoló program a `turtle` modullal | lektorálásra vár |
| D – Pythonosabban | 15 szakasz: amit a jegyzet kézzel írat meg, az hogyan írható rövidebben | lektorálásra vár |
| E – A vizsgafeladatsorok megoldása | a 12.6–12.8 feladatsorok teljes megoldása részfeladatonként, megjegyzésekkel | lektorálásra vár |
| F – Vizsgafeladat-gyűjtemény | tizenkét teljes feladatsor a 2021–2026-os vizsgák nyomán, pontozással és megoldással | lektorálásra vár |

Az A–D függelék nem kell a vizsgához: gyakorlás, játék és kitekintés. A jegyzet feladatai végén „Pythonosabban” kezdetű sor mutat a D függelék megfelelő szakaszára. Az E és az F függelék megoldásai futtatható fájlként a `solutions` mappában is megvannak.

## Mappaszerkezet

```text
PythonBasics2026/
├── python-notes.md           a jegyzet (a forrás, ebből készül a PDF)
├── python-appendices.md      a kiegészítők (A–F függelék)
├── img/
│   ├── school_crest.png      iskolai címer a fedőlaphoz
│   ├── figures/              a jegyzet magyarázó ábrái (generált SVG)
│   └── turtle/               a C függelék rajzai (generált képek)
├── data/                     adatfájlok és kapott kódok (UTF-8)
│   └── README.md             melyik fájl melyik feladathoz kell, és mire jó
├── solutions/                a vizsgafeladatsorok megoldása (E és F függelék)
├── tools/
│   ├── build.sh              mindkét PDF újraépítése egy lépésben
│   ├── release.sh            a kiadás három letölthető fájlja a release mappába (két PDF, egy zip)
│   ├── figures.py            a jegyzet ábráinak elkészítése
│   ├── turtle_shot.py        a teknőcgrafikás programok képének elkészítése
│   └── pdf/
│       ├── build_collection.sh       Markdown → HTML (pandoc) → PDF (Chromium)
│       ├── collection_preprocess.py  PDF-előkészítés: fedőlap, oldaltörések, összetartozó blokkok
│       ├── build_pdf.js              HTML → PDF Playwrighttal, lábléccel
│       ├── test_sheet.css            alapstílus
│       ├── task_collection.css       fedőlap, dobozok, tördelés
│       └── notes.css                 a jegyzet saját kiegészítései
├── CHANGELOG.md
├── LICENSE                   CC BY-NC-SA 4.0, teljes szöveg
└── README.md
```

A `<!-- pdf-… -->` megjegyzések csak a PDF-építést vezérlik, a Markdown nézetben nem látszanak. A minta kimenetekben a `«…»` jelek közötti részt a felhasználó gépeli be.

## A feladatok kipróbálása

A jegyzet programjaihoz elég a Python (3.12 vagy újabb) és egy szerkesztő: semmit sem kell külön telepíteni, minden a Pythonnal együtt települő standard library eszközeivel készül. A jegyzet a Visual Studio Code-ot használja, bekapcsolt típusellenőrzéssel (1.1 feladat).

## A PDF elkészítése

Kell hozzá: Python 3, [pandoc](https://pandoc.org/), Node.js és [Playwright](https://playwright.dev/) (Chromiummal), valamint az [Inter](https://rsms.me/inter/) betűtípus.

```sh
sh tools/build.sh
```

Az eredmény a `python-notes.pdf` és a `python-appendices.pdf`, amelyeket a `.gitignore` kihagy a repóból. A kiadás letölthető fájljait a `sh tools/release.sh 0.12.1` parancs készíti el a `release` mappába.

A jegyzet ábráit a `tools/figures.py` állítja elő (`python tools/figures.py`, csak a standard library kell hozzá). A C függelék képei a feladatok programjaiból készültek a `tools/turtle_shot.py` szkripttel (Linux, képernyő nélkül: `python3-tk`, `xvfb` és Pillow kell hozzá). A használata a fájl elején olvasható.

## Verziószámozás

A verziószám az elkészült fejezetek számát mutatja:

- **0.N:** N fejezet kész. A 0.12 tehát mind a tizenkét fejezetet tartalmazza. (Az első két kiadás, a 0.1 és a 0.2 még más szabály szerint kapott számot.)
- **0.N.P:** javítás vagy bővítés ugyanennyi fejezettel (például 0.12.1).
- **1.0:** mind a tizenkét fejezet és a hat függelék kész és lektorált.

A változások részletei a [CHANGELOG.md](CHANGELOG.md) fájlban vannak.

## Közreműködők

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/). Ahol egy feladat más szerző feladatából indult ki, azt a fejezet jelzi.

Készült a [BMSZC Verebélÿ László Technikum](https://www.verebelyszki.hu/) számára.

## Licenc

[Creative Commons Nevezd meg! – Ne add el! – Így add tovább! 4.0 Nemzetközi](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu) (CC BY-NC-SA 4.0). Szabadon felhasználható és átdolgozható nem kereskedelmi célra, a szerzők megnevezésével, és az átdolgozás is csak ugyanezzel a licenccel adható tovább. A teljes szöveg a [LICENSE](LICENSE) fájlban van.
