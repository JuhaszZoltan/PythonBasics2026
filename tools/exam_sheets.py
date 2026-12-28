"""A vizsgafeladatsorok nyomtatható lapjai: az E függelék minden feladatsorából külön PDF készül.
A lapokon nincs utalás a megoldásra; a fejlécben hely van a névnek, a dátumnak és a pontszámnak.
használat: python3 tools/exam_sheets.py <célmappa> [--zip <zipfájl>]
A --zip kapcsolóval a lapok és a hozzájuk tartozó adatfájlok egyetlen zipbe is bekerülnek.
Kell hozzá ugyanaz, ami a jegyzet PDF-jéhez (pandoc, Node.js, Playwright)."""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "python-appendices.md"
FIELDS = (
    '<div class="sheet-fields">'
    "<span>Név:</span><span>Dátum:</span><span>Pontszám: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; / 40</span>"
    "</div>"
)
INTRO = (
    "Rendelkezésre álló idő: 60 perc. Elérhető pontszám: 8 + 14 + 18 = 40 pont. "
    "A minta kimenetben a «…» jelek közötti részt a felhasználó gépeli be."
)


def read_sheets(text: str) -> list[tuple[int, str, str]]:
    """A feladatsorok sorszáma, címe és szövege az E függelékből."""
    appendix = text[text.index("\n# E – "):text.index("\n# F – ")]
    parts = re.split(r"(?m)^## E\.(\d+) (.+)$", appendix)
    return [(int(parts[i]), parts[i + 1].strip(), parts[i + 2]) for i in range(1, len(parts), 3)]


def clean(body: str) -> str:
    """A megoldásra és a többi függelékre mutató sorok, valamint a záró elválasztó elhagyása."""
    body = re.sub(r"(?m)^\*(?:Megoldás|Pythonosabban|Eredete): .*\n", "", body)
    body = re.sub(r"\s*---\s*(?:<!-- pdf-page-break -->\s*)?\Z", "\n", body)
    return body.strip() + "\n"


def data_files(sheets: list[tuple[int, str, str]]) -> list[str]:
    """A feladatsorok szövegében említett fájlok, amelyek megvannak a data mappában."""
    names = {name for _, _, body in sheets for name in re.findall(r"`(\w+\.(?:txt|py))`", body)}
    return sorted(name for name in names if (ROOT / "data" / name).exists())


def write_zip(path: Path, target: Path, sheets: list[tuple[int, str, str]]) -> None:
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for number, _, _ in sheets:
            archive.write(target / f"exam_{number:02d}.pdf", f"exam_{number:02d}.pdf")
        for name in data_files(sheets):
            archive.write(ROOT / "data" / name, f"data/{name}")


def main() -> None:
    target = Path(sys.argv[1]).resolve()
    target.mkdir(parents=True, exist_ok=True)
    sheets = read_sheets(SOURCE.read_text(encoding="utf-8"))
    for number, title, body in sheets:
        page = target / f"exam_{number:02d}.md"
        page.write_text(
            f"# {title}\n\n## {number}. gyakorló feladatsor: {title}\n\n{FIELDS}\n\n{INTRO}\n\n{clean(body)}",
            encoding="utf-8",
        )
        subprocess.run(
            ["sh", str(ROOT / "tools/pdf/build_collection.sh"), str(page),
             f"{number}. gyakorló feladatsor", title,
             f"Python programozási alapok – {number}. gyakorló feladatsor · Juhász Zoltán · CC BY-NC-SA 4.0"],
            check=True, stderr=subprocess.DEVNULL,
        )
        page.unlink()
    if "--zip" in sys.argv:
        write_zip(Path(sys.argv[sys.argv.index("--zip") + 1]), target, sheets)
    print(f"kész: {len(sheets)} feladatlap itt: {target}")


if __name__ == "__main__":
    main()
