# Huszonegy kockával, filmek
# Egy lehetséges megoldás a kiegészítők E.13 feladatsorára.
# A movies.txt fájlt a data mappából másold e mellé a program mellé.
# A megjegyzésekben zárójelben álló számok a jegyzet szakaszai (például 7.5).

from random import randint

LIMIT: int = 21
COMPUTER_STOP: int = 17
CENTURY_START: int = 2001
FILE_NAME: str = "movies.txt"


class Movie:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.title: str = parts[0]
        self.year: int = int(parts[1])
        # A műfajokat egy második split() bontja listává. Így a genre in
        # movie.genres teljes műfajt keres; a nyers szövegben a „sci” is
        # találat lenne.
        self.genres: list[str] = parts[2].split(", ")


# ===== 1. feladat: ellenállások eredője =====
def task_1() -> None:
    first: float = float(input("Első ellenállás (ohm): "))
    second: float = float(input("Második ellenállás (ohm): "))
    if first <= 0 or second <= 0:
        print("Az ellenállás értéke csak pozitív lehet!")
    else:
        series: float = first + second
        parallel: float = first * second / (first + second)
        print(f"Soros kapcsolás: {series:.2f} ohm")
        print(f"Párhuzamos kapcsolás: {parallel:.2f} ohm")


# ===== 2. feladat: huszonegy kockával =====
def wants_roll() -> bool:
    while True:
        answer: str = input("Dob még? (i/n) ").strip().lower()
        if answer == "i":
            return True
        if answer == "n":
            return False
        print("Az i vagy az n betűt írja be!")


def player_turn() -> int:
    total: int = 0
    is_rolling: bool = True
    # Egy logikai változó vezérli a ciklust: 21-nél vagy fölötte kérdés nélkül
    # hamis lesz, különben a játékos válasza dönt.
    while is_rolling:
        dice: int = randint(1, 6)
        total += dice
        print(f"Dobás: {dice}, összesen: {total}")
        if total >= LIMIT:
            is_rolling = False
        else:
            is_rolling = wants_roll()
    return total


def computer_turn() -> int:
    total: int = 0
    while total < COMPUTER_STOP:
        total += randint(1, 6)
    return total


def task_2() -> None:
    player: int = player_turn()
    if player > LIMIT:
        print("Túllépte a 21-et. VESZTETT!")
    else:
        computer: int = computer_turn()
        print(f"A gép összege: {computer}")
        # A vizsgálat sorrendje számít: mire a két összeget összehasonlítjuk, a
        # játékos túllépését már kizártuk. A gép túllépése és a nagyobb összeg
        # ugyanahhoz az eredményhez vezet, ezért áll köztük or.
        if computer > LIMIT or player > computer:
            print("NYERT!")
        elif player == computer:
            print("DÖNTETLEN!")
        else:
            print("VESZTETT!")


# ===== 3. feladat: filmek és műfajok =====
def task_3() -> None:
    movies: list[Movie] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            movies.append(Movie(line))

    print(f"#3.1: A filmek száma: {len(movies)}")

    count: int = 0
    for movie in movies:
        if movie.year >= CENTURY_START:
            count += 1
    print(f"#3.2: A 21. században készült: {count} film")

    earliest: Movie = movies[0]
    for movie in movies:
        if movie.year < earliest.year:
            earliest = movie
    print(f"#3.3: A legkorábbi film: {earliest.title} ({earliest.year})")

    genre: str = input("#3.4: Műfaj: ").strip().lower()
    genre_count: int = 0
    for movie in movies:
        if genre in movie.genres:
            print(f"      - {movie.title}")
            genre_count += 1
    if genre_count == 0:
        print("      Ilyen műfajú film nincs a listában.")

    # 3.5: egymásba ágyazott ciklus kell, mert egy filmhez több műfaj tartozik.
    genres: list[str] = []
    for movie in movies:
        for movie_genre in movie.genres:
            if movie_genre not in genres:
                genres.append(movie_genre)
    genres.sort()
    print(f"#3.5: A műfajok száma: {len(genres)}")
    for name in genres:
        print(f"      - {name}")


# ===== A főprogram: mindhárom részfeladat a saját függvényében van =====
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
