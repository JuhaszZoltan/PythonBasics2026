# Csomagautomata, kézilabdacsapat
# Egy lehetséges megoldás a kiegészítők E.8 feladatsorára.
# A handball_team.txt fájlt a data mappából másold e mellé a program mellé.
# A megjegyzésekben zárójelben álló számok a jegyzet szakaszai (például 7.5).

DIVISOR: int = 7
SMALL_LIMIT: int = 35
MEDIUM_LIMIT: int = 60
LARGE_LIMIT: int = 100
REFERENCE_YEAR: int = 2026
FILE_NAME: str = "handball_team.txt"


class Player:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.number: int = int(parts[0])
        self.name: str = parts[1]
        self.position: str = parts[2]
        self.birth_year: int = int(parts[3])
        self.goals: int = int(parts[4])

    def age(self) -> int:
        return REFERENCE_YEAR - self.birth_year


# ===== 1. feladat: hét többszörösei =====
def task_1() -> None:
    first: int = int(input("Első szám: "))
    second: int = int(input("Második szám: "))
    smaller: int = first
    larger: int = second
    if first > second:
        smaller = second
        larger = first

    count: int = 0
    # A sorrendet a ciklus előtt rendeztük, így a bejárást csak egyszer kell
    # megírni. A range() záróértéke larger + 1, különben a felső határ
    # kimaradna.
    for number in range(smaller, larger + 1):
        if number % DIVISOR == 0:
            print(number)
            count += 1
    print(f"A {DIVISOR} többszöröseinek száma: {count}")


# ===== 2. feladat: csomag mérete és díja =====
def read_edge(prompt: str) -> float:
    edge: float = float(input(prompt))
    while edge <= 0:
        print("Pozitív számot adjon meg!")
        edge = float(input(prompt))
    return edge


def longest_edge(a: float, b: float, c: float) -> float:
    longest: float = a
    if b > longest:
        longest = b
    if c > longest:
        longest = c
    return longest


def task_2() -> None:
    a: float = read_edge("Hosszúság (cm): ")
    b: float = read_edge("Szélesség (cm): ")
    c: float = read_edge("Magasság (cm): ")

    volume: float = a * b * c / 1000
    surface: float = 2 * (a * b + a * c + b * c) / 10000
    print(f"Térfogat: {volume:.1f} liter")
    print(f"Felszín: {surface:.2f} négyzetméter")

    longest: float = longest_edge(a, b, c)
    # Az elágazás a legszűkebb határral indul: mire a második feltételre kerül
    # a sor, már biztos, hogy az él 35 cm-nél hosszabb.
    if longest <= SMALL_LIMIT:
        print("Méret: S, díj: 1290 Ft")
    elif longest <= MEDIUM_LIMIT:
        print("Méret: M, díj: 1690 Ft")
    elif longest <= LARGE_LIMIT:
        print("Méret: L, díj: 2290 Ft")
    else:
        print("A csomag túl nagy, automatában nem adható fel.")


# ===== 3. feladat: egy kézilabdacsapat =====
def task_3() -> None:
    players: list[Player] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            players.append(Player(line))

    print(f"#3.1: A csapat létszáma: {len(players)} fő")

    total: int = 0
    for player in players:
        total += player.age()
    print(f"#3.2: Az átlagéletkor: {total / len(players):.1f} év")

    oldest: Player = players[0]
    for player in players:
        if player.age() > oldest.age():
            oldest = player
    print(f"#3.3: A legidősebb játékos: {oldest.name} ({oldest.age()} éves)")

    count: int = 0
    for player in players:
        if player.position == "átlövő":
            count += 1
    # 3.4: a százalék a megszámolt darab osztva az összes elem számával,
    # szorozva százzal (8.4).
    percent: float = count / len(players) * 100
    print(f"#3.4: A játékosok {percent:.1f}%-a átlövő.")

    position: str = input("#3.5: Poszt: ").strip().lower()
    found_count: int = 0
    for player in players:
        if player.position == position:
            print(f"      {player.number}. {player.name}, {player.goals} gól")
            found_count += 1
    if found_count == 0:
        print("      Ezen a poszton nem játszik senki.")


# ===== A főprogram: mindhárom részfeladat a saját függvényében van =====
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
