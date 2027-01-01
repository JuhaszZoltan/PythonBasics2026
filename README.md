# Python programozási alapok

Jegyzet és feladatgyűjtemény az ágazati alapvizsga „Programozás Pythonban” feladatához. Teljesen kezdőknek szól: a 00. fejezet az alapfogalmakkal, a telepítéssel és az első beállításokkal indul, a 12. a vizsgára készít fel, a 13. és a 14. ráadás. Egy fejezet egy alkalom anyaga.

**Verzió:** [1.1.1](https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v1.1.1) (lásd [CHANGELOG.md](CHANGELOG.md)) · **Licenc:** [CC BY-NC-SA 4.0](LICENSE)

Legfrissebb verzió: https://github.com/JuhaszZoltan/PythonBasics2026/releases/latest

A kiadás oldaláról négy fájl tölthető le (a név végén a verziószám áll):

- `PythonBasicsNotes2026ByJZv….pdf`: a jegyzet.
- `PythonBasicsExtras2026ByJZv….pdf`: a kiegészítők (A–E függelék).
- `PythonBasicsFiles2026ByJZv….zip`: a feladatok fájljai: a `data` mappa az adatfájlokkal és a kapott programokkal, és a `samples` mappa a vizsgafeladatsorok megoldásával.
- `PythonBasicsExams2026ByJZv….zip`: a tizenöt gyakorló vizsgafeladatsor nyomtatható lapja, megoldás nélkül. Minden feladatsornak saját mappája van, benne a PDF és a hozzá tartozó fájlok.

## Jegyzet

[python-notes.md](python-notes.md)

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

A célokat és az alapelveket (típusjelölés mindenhol, kézzel megírt algoritmusok, kevés matematika, miért nincs mintamegoldás) a jegyzet elején „A jegyzetről: célok és elvek” rész foglalja össze.

A 01–11. fejezet fejlécében a **Törzsfeladatok** sor mutatja, mely feladatok kellenek feltétlenül a továbbhaladáshoz. Minden fejezet végén összefoglalás, „Mit ír ki?” kérdések, egy módosítandó kapott program és gyakorló feladatok állnak; a jegyzetet fogalomtár zárja.

## Kiegészítők

[python-appendices.md](python-appendices.md)

| Függelék | Tartalom | Állapot |
|---|---|---|
| A – Kihívások | 33 matekos és versenyjellegű feladat három szinten, pontgyűjtő lappal és jelvényekkel | lektorálva |
| B – Klasszikus programozási példák | 11 feladat a FizzBuzztól Hanoi tornyaiig | lektorálva |
| C – Teknőcgrafika | 13 rajzoló program a `turtle` modullal | lektorálva |
| D – Pythonosabban | 15 szakasz: amit a jegyzet kézzel írat meg, az hogyan írható rövidebben | lektorálva |
| E – Vizsgafeladat-gyűjtemény | tizenöt teljes feladatsor, tizenkettő a 2021–2026-os vizsgák nyomán, mintával és pontozással | lektorálva |

Az A–D függelék nem kell a vizsgához: gyakorlás, játék és kitekintés. A jegyzet feladatai végén „Pythonosabban” kezdetű sor mutat a D függelék megfelelő szakaszára. Az E függelék feladatsorainak megoldása futtatható, kommentelt fájlként a [`samples`](samples/README.md) mappában van.

## Mappaszerkezet

```text
PythonBasics2026/
├── python-notes.md           a jegyzet (a forrás, ebből készül a PDF)
├── python-appendices.md      a kiegészítők (A–E függelék)
├── img/
│   ├── school_crest.png      iskolai címer a fedőlaphoz
│   ├── figures/              a jegyzet magyarázó ábrái (generált SVG)
│   ├── screens/              képernyőképek a telepítéshez és a VS Code-hoz
│   └── turtle/               a C függelék rajzai (generált képek)
├── data/                     adatfájlok és kapott kódok (UTF-8)
│   └── README.md             melyik fájl melyik feladathoz kell, és mire jó
├── samples/                  az E függelék feladatsorainak megoldása, kommentelt kóddal
│   └── README.md             melyik megoldáshoz melyik fájl kell, és hogyan épülnek fel
├── tools/
│   ├── build.sh              mindkét PDF újraépítése egy lépésben
│   ├── release.sh            a kiadás négy letölthető fájlja a release mappába (két PDF, két zip)
│   ├── exam_sheets.py        a tizenöt vizsgafeladatsor nyomtatható lapja, külön PDF-ekben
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

A jegyzet programjaihoz elég a Python (3.12 vagy újabb) és egy szerkesztő: semmit sem kell külön telepíteni, minden a Pythonnal együtt települő standard library eszközeivel készül. A jegyzet a Visual Studio Code-ot használja, bekapcsolt típusellenőrzéssel (0.5 feladat).

## A PDF elkészítése

Kell hozzá: Python 3, [pandoc](https://pandoc.org/), Node.js és [Playwright](https://playwright.dev/) (Chromiummal), valamint az [Inter](https://rsms.me/inter/) betűtípus.

```sh
sh tools/build.sh
```

Az eredmény a `python-notes.pdf` és a `python-appendices.pdf`, amelyeket a `.gitignore` kihagy a repóból. A kiadás letölthető fájljait a `sh tools/release.sh 1.1.1` parancs készíti el a `release` mappába.

A jegyzet ábráit a `tools/figures.py` állítja elő (`python tools/figures.py`, csak a standard library kell hozzá). A C függelék képei a feladatok programjaiból készültek a `tools/turtle_shot.py` szkripttel (Linux, képernyő nélkül: `python3-tk`, `xvfb` és Pillow kell hozzá). A használata a fájl elején olvasható.

## Verziószámozás

- **1.0:** a jegyzet minden tervezett fejezete (00–14.) és minden függelék kész. Az egyes részek lektori állapotát a fenti táblázatok mutatják.
- **1.N:** új fejezet, függelék, nagyobb bővítés vagy átszervezés; **1.N.P:** javítás, pontosítás, rövid kiegészítés.
- A korábbi **0.N** kiadásokban az N az elkészült fejezetek száma volt. (Az első kettő, a 0.1 és a 0.2 még más szabály szerint kapott számot.)

A változások részletei a [CHANGELOG.md](CHANGELOG.md) fájlban vannak.

## Közreműködők

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/). Ahol egy feladat más szerző feladatából indult ki, azt a fejezet jelzi.

Készült a [BMSZC Verebélÿ László Technikum](https://www.verebelyszki.hu/) számára.

## Licenc

[Creative Commons Nevezd meg! – Ne add el! – Így add tovább! 4.0 Nemzetközi](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu) (CC BY-NC-SA 4.0). Szabadon felhasználható és átdolgozható nem kereskedelmi célra, a szerzők megnevezésével, és az átdolgozás is csak ugyanezzel a licenccel adható tovább. A teljes szöveg a [LICENSE](LICENSE) fájlban van.
