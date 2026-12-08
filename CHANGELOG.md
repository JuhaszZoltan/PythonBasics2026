# Változásnapló

A formátum a [Keep a Changelog](https://keepachangelog.com/) ajánlását követi, a verziószámok a [Semantic Versioning](https://semver.org/lang/hu/) szerint változnak.

## [Unreleased]

### Módosítva

- README: a verziószám az aktuális kiadás (release) oldalára mutat.
- README: állandó link a legfrissebb kiadásra (`/releases/latest`).
- CHANGELOG: a verziók címsora a kiadás oldalára mutat.

## [0.1] – 2026-12-07

Az első változat.

### Hozzáadva

- Jegyzet (`python-notes.md`): tizenkét fejezet az első programtól a teljes vizsgafeladatsorokig. Minden feladat felépítése: cél, minta kimenet, új elem, működés, ellenőrzőtáblázat, továbbfejlesztési lehetőségek; a fejezetek végén „Mit ír ki?” kérdések, gyakorló feladatok és „Vizsgaszemmel” összefoglaló.
- 12. fejezet: a vizsga menete, munkamódszer, ellenőrzőlista, a tíz leggyakoribb hiba, kapott kód kiegészítése, három teljes feladatsor („A”, „B”, „C”) mintakimenettel és pontozótáblával.
- Kiegészítők (`python-appendices.md`): A – 33 kihívás pontgyűjtő lappal és jelvényekkel; B – 11 klasszikus programozási példa; C – 13 teknőcgrafikás feladat; D – 15 „pythonosabban” szakasz. A jegyzet feladatai végén utalás mutat a D függelék megfelelő szakaszára.
- Adatfájlok és kapott kódok a `data` mappában (UTF-8, pontosvesszővel tagolt, fejléc nélküli, kitalált adatok), leírásuk a `data/README.md` fájlban.
- PDF-építés: `tools/build.sh` (pandoc és Chromium), a teknőcgrafikás képekhez `tools/turtle_shot.py`.

[0.1]: https://github.com/JuhaszZoltan/PythonBasics2026/releases/tag/v0.1
