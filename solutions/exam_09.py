from math import sqrt
from random import randint

MAX_SIDE: int = 10
SOURCE_FILE: str = "observations.txt"
TARGET_FILE: str = "best_nights.txt"
BEST_VISIBILITY: int = 5


class Observation:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.date: str = parts[0]
        self.target: str = parts[1]
        self.kind: str = parts[2]
        self.minutes: int = int(parts[3])
        self.visibility: int = int(parts[4])


def task_1() -> None:
    text: str = input("Szöveg: ").lower()
    letter: str = input("Keresett betű: ").lower()
    count: int = 0
    first_place: int = 0
    for i in range(len(text)):
        if text[i] == letter:
            count += 1
            if count == 1:
                first_place = i + 1
    if count == 0:
        print("Ez a betű nem szerepel a szövegben.")
    else:
        print(f"Előfordulások száma: {count}")
        print(f"Az első előfordulás helye: {first_place}. karakter")


def is_triangle(a: int, b: int, c: int) -> bool:
    return a + b > c and a + c > b and b + c > a


def is_right_angled(a: int, b: int, c: int) -> bool:
    x: int = a * a
    y: int = b * b
    z: int = c * c
    return x + y == z or x + z == y or y + z == x


def task_2() -> None:
    a: int = randint(1, MAX_SIDE)
    b: int = randint(1, MAX_SIDE)
    c: int = randint(1, MAX_SIDE)
    attempts: int = 1
    while not is_triangle(a, b, c):
        print(f"{a}, {b}, {c}: ebből nem lesz háromszög")
        a = randint(1, MAX_SIDE)
        b = randint(1, MAX_SIDE)
        c = randint(1, MAX_SIDE)
        attempts += 1
    print(f"{a}, {b}, {c}: ez háromszög")
    print(f"Próbálkozások száma: {attempts}")

    if a == b and b == c:
        print("Egyenlő oldalú.")
    elif a == b or b == c or a == c:
        print("Egyenlő szárú.")
    else:
        print("Általános.")
    if is_right_angled(a, b, c):
        print("Derékszögű.")

    perimeter: int = a + b + c
    s: float = perimeter / 2
    area: float = sqrt(s * (s - a) * (s - b) * (s - c))
    print(f"Kerület: {perimeter}")
    print(f"Terület: {area:.2f}")


def task_3() -> None:
    observations: list[Observation] = []
    with open(SOURCE_FILE, encoding="utf-8") as file:
        for line in file:
            observations.append(Observation(line))

    print(f"#3.1: A megfigyelések száma: {len(observations)}")

    total: int = 0
    for observation in observations:
        total += observation.minutes
    average: float = total / len(observations)
    print(f"#3.2: Az átlagos időtartam: {average:.1f} perc")

    longest: Observation = observations[0]
    for observation in observations:
        if observation.minutes > longest.minutes:
            longest = observation
    print(f"#3.3: A leghosszabb: {longest.target}")
    print(f"      {longest.date}, {longest.minutes} perc")

    target: str = input("#3.4: Égitest: ").strip().lower()
    count: int = 0
    target_minutes: int = 0
    for observation in observations:
        if observation.target.lower() == target:
            count += 1
            target_minutes += observation.minutes
    if count == 0:
        print("      Ezt az égitestet nem figyelték meg.")
    else:
        print(f"      {count} alkalom, összesen {target_minutes} perc")

    best_count: int = 0
    with open(TARGET_FILE, "w", encoding="utf-8") as file:
        for observation in observations:
            if observation.visibility == BEST_VISIBILITY:
                file.write(f"{observation.date};{observation.target}\n")
                best_count += 1
    print(f"#3.5: {best_count} sor került a {TARGET_FILE} fájlba.")


print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
