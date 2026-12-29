# Kódfejtő, autóverseny-bajnokok
# Egy lehetséges megoldás a kiegészítők E.14 feladatsorára.
# A race_seasons.txt fájlt a data mappából másold e mellé a program mellé.
# A megjegyzésekben zárójelben álló számok a jegyzet szakaszai (például 7.5).

from random import randint

MILE_IN_KM: float = 1.609344
CODE_LENGTH: int = 3
MAX_ATTEMPTS: int = 8
NO_AWARD: str = "nem osztották ki"
FILE_NAME: str = "race_seasons.txt"


class Season:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.year: int = int(parts[0])
        self.race_count: int = int(parts[1])
        self.champion: str = parts[2]
        self.manufacturer: str = parts[3]


# ===== 1. feladat: mérföld és sebességhatár =====
def task_1() -> None:
    miles: float = float(input("Sebesség (mérföld/óra): "))
    limit: int = int(input("Megengedett sebesség (km/h): "))
    speed: float = miles * MILE_IN_KM
    print(f"Átváltva: {speed:.1f} km/h")
    if speed > limit:
        print(f"Túllépés: {speed - limit:.1f} km/h")
    else:
        print("A sebesség szabályos.")


# ===== 2. feladat: kódfejtő játék =====
# A kód és a tipp is szöveg, nem szám: a 015 számként 15 lenne, és elveszne az
# elején álló 0.
def create_code() -> str:
    code: str = ""
    while len(code) < CODE_LENGTH:
        digit: str = str(randint(0, 9))
        if digit not in code:
            code += digit
    return code


def is_valid(guess: str) -> bool:
    if len(guess) != CODE_LENGTH or not guess.isdigit():
        return False
    return (guess[0] != guess[1] and guess[0] != guess[2]
            and guess[1] != guess[2])


def exact_matches(code: str, guess: str) -> int:
    count: int = 0
    for i in range(CODE_LENGTH):
        if code[i] == guess[i]:
            count += 1
    return count


def common_digits(code: str, guess: str) -> int:
    count: int = 0
    for digit in guess:
        if digit in code:
            count += 1
    return count


def task_2() -> None:
    code: str = create_code()
    attempts: int = 0
    is_solved: bool = False
    # A feltételben and áll: addig megy a játék, amíg nincs megoldva, és van
    # még próbálkozás. Az attempts += 1 sor az érvényes tipp ágában van, így a
    # hibás tipp nem számít.
    while not is_solved and attempts < MAX_ATTEMPTS:
        guess: str = input(f"{attempts + 1}. tipp: ").strip()
        if not is_valid(guess):
            print("Három különböző számjegyet írjon be!")
        else:
            attempts += 1
            exact: int = exact_matches(code, guess)
            # A rossz helyen álló számjegyeket nem kell külön megkeresni: az
            # összes közös számjegyből kivonjuk azokat, amelyek jó helyen
            # vannak. Ez csak azért működik ilyen egyszerűen, mert a számjegyek
            # különbözők.
            misplaced: int = common_digits(code, guess) - exact
            print(f"Jó helyen: {exact}, rossz helyen: {misplaced}")
            is_solved = exact == CODE_LENGTH

    if is_solved:
        print(f"NYERT! Próbálkozások száma: {attempts}")
    else:
        print(f"VESZTETT! A kód: {code}")


# ===== 3. feladat: egy autóverseny-sorozat bajnokai =====
def task_3() -> None:
    seasons: list[Season] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            seasons.append(Season(line))

    print(f"#3.1: Az idények száma: {len(seasons)}")

    busiest: Season = seasons[0]
    for season in seasons:
        if season.race_count > busiest.race_count:
            busiest = season
    print(f"#3.2: A legtöbb futam: {busiest.year} ({busiest.race_count})")

    total: int = 0
    for season in seasons:
        total += season.race_count
    print(f"#3.3: Átlagosan {total / len(seasons):.1f} futam volt.")

    name: str = input("#3.4: Versenyző: ").strip()
    title_count: int = 0
    for season in seasons:
        if season.champion == name:
            print(f"      - {season.year}")
            title_count += 1
    if title_count == 0:
        print("      Ilyen nevű bajnok nem volt.")
    else:
        print(f"      Bajnoki címek száma: {title_count}")

    manufacturers: list[str] = []
    for season in seasons:
        manufacturer: str = season.manufacturer
        # 3.5: a gyűjtés feltétele két dolgot zár ki: a ki nem osztott címet és
        # azt, ami már a listában van. A sort() a ciklus után, egyszer fut le.
        if manufacturer != NO_AWARD and manufacturer not in manufacturers:
            manufacturers.append(manufacturer)
    manufacturers.sort()
    print("#3.5: Bajnok gyártók:")
    for manufacturer in manufacturers:
        print(f"      - {manufacturer}")


# ===== A főprogram: mindhárom részfeladat a saját függvényében van =====
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
