# Törtek egyszerűsítése, a Naprendszer holdjai
# Egy lehetséges megoldás a kiegészítők E.7 feladatsorára.
# A moons.txt fájlt a data mappából másold e mellé a program mellé.
# A megjegyzésekben zárójelben álló számok a jegyzet szakaszai (például 7.5).

MAX_LENGTH: int = 20
FIRST_YEAR: int = 1801
LAST_YEAR: int = 1900
# Az átmérők az OpenStax Astronomy tankönyv táblázatából valók:
# https://openstax.org/books/astronomy/pages/g-selected-moons-of-the-planets
FILE_NAME: str = "moons.txt"


class Moon:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.name: str = parts[0]
        self.planet: str = parts[1]
        self.discovery_year: int = int(parts[2])
        self.diameter: int = int(parts[3])


# ===== 1. feladat: címke mondatból =====
def task_1() -> None:
    sentence: str = input("Írjon be egy rövid mondatot: ")
    tag: str = "#" + sentence.replace(" ", "").lower()
    print(f"A címke: {tag}")
    print(f"A hossza: {len(tag)} karakter")
    if len(tag) > MAX_LENGTH:
        print("Túl hosszú!")
    else:
        print("Megfelelő hosszúságú.")


# ===== 2. feladat: tört egyszerűsítése =====
def read_positive(prompt: str) -> int:
    number: int = int(input(prompt))
    while number <= 0:
        print("Pozitív egész számot adjon meg!")
        number = int(input(prompt))
    return number


# A legnagyobb közös osztót a legegyszerűbb módon keressük: 1-től indulva
# minden közös osztót megjegyzünk, a végén az utolsó, vagyis a legnagyobb marad
# meg. Gyorsabb módszer a kiegészítők A.5 feladatában van.
def greatest_common_divisor(a: int, b: int) -> int:
    result: int = 1
    for i in range(1, a + 1):
        if a % i == 0 and b % i == 0:
            result = i
    return result


def task_2() -> None:
    numerator: int = read_positive("Számláló: ")
    denominator: int = read_positive("Nevező: ")
    divisor: int = greatest_common_divisor(numerator, denominator)
    print(f"Legnagyobb közös osztó: {divisor}")

    if divisor == 1:
        print("A tört nem egyszerűsíthető.")
    else:
        # Egész osztás: a / valós számot adna, és a kiírásban 7.0/2.0 jelenne
        # meg.
        numerator //= divisor
        denominator //= divisor
        print(f"Egyszerűsítve: {numerator}/{denominator}")

    # A tört értékét az egyszerűsítés után vizsgáljuk, így a vegyes számban is
    # az egyszerűsített tört áll.
    whole: int = numerator // denominator
    rest: int = numerator % denominator
    if rest == 0:
        print(f"Az értéke egész szám: {whole}")
    elif whole > 0:
        print(f"Vegyes számként: {whole} egész {rest}/{denominator}")
    else:
        print("A tört értéke kisebb 1-nél.")


# ===== 3. feladat: a Naprendszer holdjai =====
def task_3() -> None:
    moons: list[Moon] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            moons.append(Moon(line))

    print(f"#3.1: A fájlban {len(moons)} hold adatai szerepelnek.")

    smallest: Moon = moons[0]
    for moon in moons:
        if moon.diameter < smallest.diameter:
            smallest = moon
    print(f"#3.2: A legkisebb: {smallest.name} ({smallest.diameter} km)")

    count: int = 0
    for moon in moons:
        year: int = moon.discovery_year
        if year >= FIRST_YEAR and year <= LAST_YEAR:
            count += 1
    print(f"#3.3: A 19. században felfedezett holdak száma: {count}")

    name: str = input("#3.4: A hold neve: ").strip()
    index: int = -1
    for i in range(len(moons)):
        if moons[i].name == name:
            index = i
            break
    if index == -1:
        print("      Nincs ilyen nevű hold a fájlban.")
    else:
        found: Moon = moons[index]
        print(f"      Bolygó: {found.planet}")
        print(f"      Felfedezés: {found.discovery_year}")
        print(f"      Átmérő: {found.diameter} km")

    planets: list[str] = []
    for moon in moons:
        if moon.planet not in planets:
            planets.append(moon.planet)
    print("#3.5: Holdak bolygónként:")
    for planet in planets:
        moon_count: int = 0
        for moon in moons:
            if moon.planet == planet:
                moon_count += 1
        print(f"      - {planet}: {moon_count}")


# ===== A főprogram: mindhárom részfeladat a saját függvényében van =====
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
