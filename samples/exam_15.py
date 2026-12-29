# Páros vagy páratlan, könyvek
# Egy lehetséges megoldás a kiegészítők E.15 feladatsorára.
# A books.txt fájlt a data mappából másold e mellé a program mellé.
# A megjegyzésekben zárójelben álló számok a jegyzet szakaszai (például 7.5).

from random import randint

MINUTES_PER_DAY: int = 1440
ROUND_COUNT: int = 5
WINNING_SCORE: int = 3
LIMIT_YEAR: int = 2000
FILE_NAME: str = "books.txt"


class Book:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.year: int = int(parts[0])
        self.title: str = parts[1]
        self.author: str = parts[2]
        self.pages: int = int(parts[3])


# ===== 1. feladat: busz érkezése =====
def task_1() -> None:
    hours: int = int(input("Indulás (óra): "))
    minutes: int = int(input("Indulás (perc): "))
    duration: int = int(input("Menetidő (perc): "))
    # Az egész időt percben számoljuk: indulás éjfél óta eltelt percekben,
    # plusz a menetidő. A nap 1440 perc, ezért a % MINUTES_PER_DAY maradék
    # éjfél után újra 0-ról indul. Így egyetlen elágazás sem kell.
    arrival: int = (hours * 60 + minutes + duration) % MINUTES_PER_DAY
    print(f"Érkezés: {arrival // 60} óra {arrival % 60} perc")


# ===== 2. feladat: páros vagy páratlan? =====
def read_guess() -> str:
    while True:
        guess: str = input("Páros vagy páratlan? ").strip().lower()
        if guess == "páros" or guess == "páratlan":
            return guess
        print("Csak ezt írhatja be: páros, páratlan")


def parity_of(number: int) -> str:
    if number % 2 == 0:
        return "páros"
    return "páratlan"


def task_2() -> None:
    score: int = 0
    for i in range(ROUND_COUNT):
        print(f"{i + 1}. kör")
        guess: str = read_guess()
        first: int = randint(1, 6)
        second: int = randint(1, 6)
        result: str = parity_of(first + second)
        print(f"Dobás: {first} + {second} = {first + second}, {result}")
        # A pontozás sorrendje: előbb azt nézzük, talált-e, és csak utána, hogy
        # dupla volt-e a dobás. Két egyforma kocka összege mindig páros, ezért
        # a dupla dobás csak páros tippel ér pontot.
        if guess != result:
            print("Nem talált.")
        elif first == second:
            score += 2
            print("Talált! Dupla dobás: 2 pont")
        else:
            score += 1
            print("Talált! 1 pont")

    print(f"Pontszám: {score}")
    if score >= WINNING_SCORE:
        print("NYERT!")
    else:
        print("VESZTETT!")


# ===== 3. feladat: könyvek =====
def task_3() -> None:
    books: list[Book] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            books.append(Book(line))

    print(f"#3.1: A könyvek száma: {len(books)}")

    longest: Book = books[0]
    for book in books:
        if book.pages > longest.pages:
            longest = book
    print(f"#3.2: A leghosszabb: {longest.title} ({longest.pages} oldal)")

    count: int = 0
    for book in books:
        if book.year < LIMIT_YEAR:
            count += 1
    print(f"#3.3: {LIMIT_YEAR} előtt megjelent: {count} könyv")

    author: str = input("#3.4: Szerző: ").strip()
    author_count: int = 0
    for book in books:
        if book.author == author:
            print(f"      - {book.title} ({book.year})")
            author_count += 1
    if author_count == 0:
        print("      Ettől a szerzőtől nincs könyv a listában.")

    # 3.5: ugyanaz a két lépés, mint az exam_01.py 3.5 kérdésénél: a különböző
    # szerzők listája, aztán szerzőnként megszámlálás. A feltétel most a
    # számlálás után dönti el, kiírjuk-e a szerzőt.
    authors: list[str] = []
    for book in books:
        if book.author not in authors:
            authors.append(book.author)
    print("#3.5: Legalább két könyv szerzői:")
    for name in authors:
        book_count: int = 0
        for book in books:
            if book.author == name:
                book_count += 1
        if book_count >= 2:
            print(f"      - {name}: {book_count} könyv")


# ===== A főprogram: mindhárom részfeladat a saját függvényében van =====
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
