"""A jegyzet magyarázó ábrái (SVG).

használat: python tools/figures.py
Az ábrák az img/figures mappába kerülnek. A szkript csak a Python
szabványos könyvtárát használja.
"""

from pathlib import Path

OUT_DIR: Path = Path(__file__).resolve().parent.parent / "img" / "figures"

SANS: str = "'DejaVu Sans', 'Segoe UI', Verdana, Arial, sans-serif"
MONO: str = "'DejaVu Sans Mono', Consolas, 'Courier New', monospace"

INK: str = "#1f2933"
LINE: str = "#52606d"
ACCENT: str = "#1f5fa8"
SOFT: str = "#eaf1fa"
MARK: str = "#fde7a7"
PAPER: str = "#f6f7f9"
NOTE: str = "#5d6878"


class Figure:
    """Egy ábra elemeinek gyűjtője."""

    def __init__(self, width: int, height: int) -> None:
        self.width: int = width
        self.height: int = height
        self.items: list[str] = []

    def rect(self, x: float, y: float, w: float, h: float,
             fill: str = "white", stroke: str = LINE,
             radius: float = 4, dashed: bool = False) -> None:
        dash: str = ' stroke-dasharray="5 4"' if dashed else ""
        self.items.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="1.3"{dash}/>')

    def text(self, x: float, y: float, content: str, size: int = 13,
             anchor: str = "middle", mono: bool = False, bold: bool = False,
             color: str = INK, italic: bool = False) -> None:
        family: str = MONO if mono else SANS
        weight: str = ' font-weight="700"' if bold else ""
        style: str = ' font-style="italic"' if italic else ""
        content = (content.replace("&", "&amp;").replace("<", "&lt;")
                   .replace(">", "&gt;"))
        self.items.append(
            f'<text x="{x}" y="{y}" font-family="{family}" '
            f'font-size="{size}" text-anchor="{anchor}" fill="{color}"'
            f'{weight}{style} xml:space="preserve">{content}</text>')

    def line(self, x1: float, y1: float, x2: float, y2: float,
             color: str = LINE, arrow: bool = False,
             width: float = 1.3) -> None:
        marker: str = ' marker-end="url(#arrow)"' if arrow else ""
        self.items.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{color}" stroke-width="{width}"{marker}/>')

    def path(self, d: str, color: str = LINE, arrow: bool = False,
             fill: str = "none") -> None:
        marker: str = ' marker-end="url(#arrow)"' if arrow else ""
        self.items.append(
            f'<path d="{d}" fill="{fill}" stroke="{color}" '
            f'stroke-width="1.3"{marker}/>')

    def bracket(self, x1: float, x2: float, y: float,
                color: str = ACCENT) -> None:
        self.path(f"M {x1} {y} v 7 H {x2} v -7", color=color)

    def save(self, name: str) -> None:
        head: str = (
            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}">\n'
            f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" '
            f'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{LINE}"/></marker>'
            f'</defs>\n'
            f'<rect width="{self.width}" height="{self.height}" '
            f'fill="white"/>\n')
        body: str = "\n".join(self.items)
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        path: Path = OUT_DIR / name
        path.write_text(head + body + "\n</svg>\n", encoding="utf-8",
                        newline="\n")
        print(f"kész: img/figures/{name}")


def cells(fig: Figure, x: float, y: float, values: list[str],
          cell_w: float, cell_h: float, marked: list[int],
          mono: bool = True) -> None:
    """Egymás melletti cellák; a marked indexűek kiemelve."""
    for i in range(len(values)):
        fill: str = MARK if i in marked else SOFT
        fig.rect(x + i * cell_w, y, cell_w, cell_h, fill=fill, radius=0)
        fig.text(x + i * cell_w + cell_w / 2, y + cell_h / 2 + 5,
                 values[i], size=15, mono=mono)


def variable() -> None:
    """2.1: a változó névvel ellátott tároló."""
    fig: Figure = Figure(520, 150)
    boxes: list[tuple[float, str, str]] = [
        (150, "name", '"Boglárka"'), (360, "city", '"Vác"')]
    for center, name, value in boxes:
        fig.rect(center - 62, 58, 124, 46, fill=SOFT)
        fig.text(center, 86, value, size=14, mono=True)
        fig.rect(center - 62, 34, 62, 24, fill=ACCENT, stroke=ACCENT,
                 radius=3)
        fig.text(center - 31, 51, name, size=13, mono=True, bold=True,
                 color="white")
    fig.text(20, 50, "név", size=12, anchor="start", color=NOTE)
    fig.line(46, 46, 84, 46, color=NOTE, arrow=True)
    fig.text(20, 86, "érték", size=12, anchor="start", color=NOTE)
    fig.line(58, 82, 84, 82, color=NOTE, arrow=True)
    fig.text(260, 134, "A változó tároló: a nevével hivatkozol rá, "
             "az értéke bármikor kicserélhető.", size=12, color=NOTE)
    fig.save("variable.svg")


def while_loop() -> None:
    """4.1: a while ciklus menete."""
    fig: Figure = Figure(560, 330)
    cx: float = 250
    # kezdőérték
    fig.rect(cx - 80, 16, 160, 34, fill=SOFT)
    fig.text(cx, 38, "counter = 5", mono=True)
    fig.line(cx, 50, cx, 84, arrow=True)
    # feltétel
    fig.path(f"M {cx} 86 L {cx + 100} 126 L {cx} 166 L {cx - 100} 126 z",
             fill=MARK)
    fig.text(cx, 131, "counter > 0", mono=True)
    fig.line(cx, 166, cx, 206, arrow=True)
    fig.text(cx + 8, 190, "igaz", size=12, anchor="start", color=ACCENT,
             bold=True)
    # ciklusmag
    fig.rect(cx - 90, 208, 180, 54, fill=SOFT)
    fig.text(cx, 231, "print(counter)", mono=True)
    fig.text(cx, 251, "counter -= 1", mono=True)
    # visszaugrás
    fig.path(f"M {cx - 90} 235 H {cx - 140} V 126 H {cx - 102}", arrow=True)
    fig.text(cx - 148, 185, "vissza a", size=12, anchor="end", color=NOTE)
    fig.text(cx - 148, 200, "feltételhez", size=12, anchor="end",
             color=NOTE)
    # kilépés
    fig.path(f"M {cx + 100} 126 H {cx + 190} V 288 H {cx + 92}", arrow=True)
    fig.text(cx + 118, 144, "hamis", size=12, anchor="start", color=ACCENT,
             bold=True)
    fig.rect(cx - 90, 272, 180, 34, fill="white")
    fig.text(cx, 294, 'print("Kilövés!")', mono=True)
    # jegyzetek
    fig.text(cx + 96, 38, "1. kezdőérték", size=12, anchor="start",
             color=NOTE)
    fig.text(cx + 62, 98, "2. feltétel", size=12, anchor="start",
             color=NOTE)
    fig.text(cx + 100, 251, "3. léptetés", size=12, anchor="start",
             color=NOTE)
    fig.text(cx, 324, "a ciklus utáni első sor", size=12, color=NOTE)
    fig.save("while_loop.svg")


def string_index() -> None:
    """5.7: a szöveg karaktereinek indexe."""
    fig: Figure = Figure(460, 150)
    word: str = "alma"
    x0: float = 170
    cell: float = 52
    fig.text(x0 - 16, 34, "index", size=12, anchor="end", color=NOTE)
    fig.text(x0 - 16, 76, 'word = "alma"', size=13, anchor="end",
             mono=True)
    fig.text(x0 - 16, 118, "hátulról", size=12, anchor="end", color=NOTE)
    cells(fig, x0, 46, list(word), cell, 46, [])
    for i in range(len(word)):
        center: float = x0 + i * cell + cell / 2
        fig.text(center, 34, str(i), size=14, mono=True, bold=True,
                 color=ACCENT)
        fig.text(center, 118, f"−{len(word) - i}", size=14, mono=True,
                 color=LINE)
    fig.text(x0 + 2 * cell, 142, "len(word) = 4, a legnagyobb index 3",
             size=12, color=NOTE)
    fig.save("string_index.svg")


def string_slice() -> None:
    """5.8: szeletelés."""
    fig: Figure = Figure(520, 190)
    word: str = "Python"
    x0: float = 104
    cell: float = 52
    cells(fig, x0, 34, list(word), cell, 46, [1, 2, 3])
    for i in range(len(word)):
        fig.text(x0 + i * cell + cell / 2, 24, str(i), size=14, mono=True,
                 bold=True, color=ACCENT)
    fig.text(x0 - 14, 24, "index", size=12, anchor="end", color=NOTE)
    # word[1:4]
    fig.bracket(x0 + cell + 4, x0 + 4 * cell - 4, 86)
    fig.text(x0 + 2.5 * cell, 110, 'word[1:4] → "yth"', size=13, mono=True)
    # word[:2] és word[2:]
    fig.bracket(x0 + 4, x0 + 2 * cell - 4, 128, color=LINE)
    fig.text(x0 + cell, 152, "word[:2]", size=13, mono=True)
    fig.bracket(x0 + 2 * cell + 4, x0 + 6 * cell - 4, 128, color=LINE)
    fig.text(x0 + 4 * cell, 152, "word[2:]", size=13, mono=True)
    fig.text(260, 180, "A kezdőindex beletartozik a szeletbe, "
             "a záróindex már nem.", size=12, color=NOTE)
    fig.save("string_slice.svg")


def class_instances() -> None:
    """10.1: egy osztály, több példány."""
    fig: Figure = Figure(620, 258)
    # az osztály
    fig.rect(20, 66, 170, 118, fill="white", dashed=True)
    fig.rect(20, 66, 170, 28, fill=ACCENT, stroke=ACCENT, radius=3)
    fig.text(105, 85, "class Contact", mono=True, bold=True, color="white")
    rows: list[str] = ["name: str", "phone: str", "city: str"]
    for i in range(len(rows)):
        fig.text(36, 118 + i * 24, rows[i], anchor="start", mono=True)
    fig.text(105, 204, "az osztály: tervrajz", size=12, color=NOTE)
    # a példányok
    objects: list[tuple[float, str, list[str]]] = [
        (20, "first", ['name = "Kiss Dóra"', 'phone = "+36 30 555 0142"',
                       'city = "Győr"']),
        (136, "second", ['name = "Nagy Bence"', 'phone = "+36 20 555 0187"',
                         'city = "Szeged"']),
    ]
    for top, name, values in objects:
        fig.rect(330, top, 250, 96, fill=SOFT)
        fig.rect(330, top, 80, 22, fill=LINE, stroke=LINE, radius=3)
        fig.text(370, top + 16, name, size=12, mono=True, bold=True,
                 color="white")
        for i in range(len(values)):
            fig.text(344, top + 44 + i * 20, values[i], size=12,
                     anchor="start", mono=True)
        fig.line(190, 125, 326, top + 48, arrow=True)
    fig.text(258, 70, "Contact(…)", size=12, mono=True, color=ACCENT)
    fig.text(258, 190, "Contact(…)", size=12, mono=True, color=ACCENT)
    fig.text(455, 250, "a példányok: önálló objektumok saját adatokkal",
             size=12, color=NOTE)
    fig.save("class_instances.svg")


def file_to_objects() -> None:
    """11.3: fájlsorból objektum, objektumokból lista."""
    fig: Figure = Figure(620, 400)
    # a fájl
    fig.rect(20, 14, 330, 82, fill=PAPER)
    fig.text(362, 30, "library.txt", size=12, anchor="start", mono=True,
             color=NOTE)
    fig.rect(28, 22, 314, 22, fill=MARK, stroke=MARK, radius=2)
    lines: list[str] = ["Egri csillagok;Gárdonyi Géza;6;48",
                        "A láthatatlan ember;Gárdonyi Géza;2;7",
                        "Az arany ember;Jókai Mór;5;31"]
    for i in range(len(lines)):
        fig.text(34, 38 + i * 22, lines[i], size=12, anchor="start",
                 mono=True)
    fig.line(185, 96, 185, 128, arrow=True)
    fig.text(196, 117, "for line in file:  egy sor = egy szöveg", size=12,
             anchor="start", color=NOTE)
    # a darabok
    parts: list[str] = ['"Egri csillagok"', '"Gárdonyi Géza"', '"6"', '"48"']
    widths: list[float] = [140, 136, 62, 62]
    x: float = 20
    for i in range(len(parts)):
        fig.rect(x, 130, widths[i], 34, fill=SOFT, radius=0)
        fig.text(x + widths[i] / 2, 152, parts[i], size=12, mono=True)
        fig.text(x + widths[i] / 2, 180, f"parts[{i}]", size=11, mono=True,
                 color=NOTE)
        x += widths[i]
    fig.text(432, 152, 'line.strip().split(";")', size=12, anchor="start",
             mono=True, color=ACCENT)
    fig.line(185, 188, 185, 216, arrow=True)
    fig.text(196, 207,
             "Book(line): a konstruktor szétosztja és átalakítja",
             size=12, anchor="start", color=NOTE)
    # az objektum
    fig.rect(20, 218, 330, 100, fill=SOFT)
    fig.rect(20, 218, 60, 22, fill=LINE, stroke=LINE, radius=3)
    fig.text(50, 234, "Book", size=12, mono=True, bold=True, color="white")
    values: list[str] = ['title = "Egri csillagok"',
                         'author = "Gárdonyi Géza"',
                         "copies = 6", "loans = 48"]
    fig.text(96, 240, values[0], size=12, anchor="start", mono=True)
    fig.text(96, 260, values[1], size=12, anchor="start", mono=True)
    fig.text(96, 280, values[2], size=12, anchor="start", mono=True)
    fig.text(96, 300, values[3], size=12, anchor="start", mono=True)
    fig.text(362, 285, "a számokból int lett", size=12, anchor="start",
             color=NOTE)
    fig.line(185, 318, 185, 346, arrow=True)
    fig.text(196, 337, "books.append(…)", size=12, anchor="start",
             mono=True, color=ACCENT)
    # a lista
    labels: list[str] = ["Book", "Book", "Book", "…", "Book"]
    indexes: list[str] = ["0", "1", "2", "", "17"]
    for i in range(len(labels)):
        fill: str = MARK if i == 0 else SOFT
        fig.rect(20 + i * 66, 348, 66, 30, fill=fill, radius=0)
        fig.text(53 + i * 66, 368, labels[i], size=12, mono=True)
        fig.text(53 + i * 66, 394, indexes[i], size=11, mono=True,
                 color=NOTE)
    fig.text(362, 368, "books: list[Book], 18 elem", size=12,
             anchor="start", mono=True)
    fig.save("file_to_objects.svg")


variable()
while_loop()
string_index()
string_slice()
class_instances()
file_to_objects()
