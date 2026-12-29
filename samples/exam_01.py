# Kő–papír–olló, futóverseny
# Egy lehetséges megoldás a kiegészítők E.1 feladatsorára.
# A race.txt fájlt a data mappából másold e mellé a program mellé.
# A megjegyzésekben zárójelben álló számok a jegyzet szakaszai (például 7.5).

from random import choice

# Minden szám, amelyet a feladat szövege megad (az üzemanyag ára, a győzelemhez
# kellő három kör), konstans. A három választható szó is az: listaként a
# bemenet ellenőrzéséhez és a gép választásához egyaránt jó.
FUEL_PRICE: int = 615
WINNING_SCORE: int = 3
OPTIONS: list[str] = ["kő", "papír", "olló"]
FILE_NAME: str = "race.txt"


class Runner:
    def __init__(self, row: str) -> None:
        # A konstruktor darabolja a sort, és rögtön át is alakít: a rajtszám
        # int, az idő float. A pontozótábla „helyes típusokkal” sora ezt kéri.
        parts: list[str] = row.strip().split(";")
        self.number: int = int(parts[0])
        self.name: str = parts[1]
        self.category: str = parts[2]
        self.time: float = float(parts[3])


# ===== 1. feladat: egy autóút költsége =====
def task_1() -> None:
    # Mindkét adat lehet tört szám, ezért float() kell; az int() a 6.4
    # bemenetre hibával leállna.
    distance: float = float(input("Távolság (km): "))
    consumption: float = float(input("Fogyasztás (liter/100 km): "))
    fuel: float = distance * consumption / 100
    cost: float = fuel * FUEL_PRICE
    # A kerekítés csak a kiírásban van. A költséget a pontos mennyiségből
    # számoljuk, nem a kerekítettből: 11.84 liter × 615 Ft = 7282 Ft, a
    # kerekített 11.8 literből 7257 Ft jönne ki.
    print(f"Szükséges üzemanyag: {fuel:.1f} liter")
    print(f"Az út költsége: {cost:.0f} Ft")


# ===== 2. feladat: kő–papír–olló =====
# Addig kér, amíg érvényes választ nem kap: while True, benne return (4.8 és
# 7.5). A strip() és a lower() miatt a „Kő ” is elfogadható.
def read_option() -> str:
    while True:
        answer: str = input("Kő, papír vagy olló? ").strip().lower()
        if answer in OPTIONS:
            return answer
        print("Csak ezt írhatod be: kő, papír, olló.")


# Csak annyit mond meg, hogy az első választás üti-e a másodikat. Kétszer
# hívjuk, fordított sorrendű argumentumokkal; ha egyik hívás sem igaz, a kör
# döntetlen. Így a kilenc lehetséges párosításból csak hármat kell leírni.
def is_winner(first: str, second: str) -> bool:
    if first == "kő" and second == "olló":
        return True
    if first == "papír" and second == "kő":
        return True
    if first == "olló" and second == "papír":
        return True
    return False


def task_2() -> None:
    player_score: int = 0
    computer_score: int = 0
    # A ciklus addig fut, amíg egyik fél sem érte el a három pontot: a két
    # feltétel között and áll. Gyakori hiba ide or kapcsolatot írni: akkor a
    # játék addig tartana, amíg mindkét félnek három pontja nem lesz.
    while player_score < WINNING_SCORE and computer_score < WINNING_SCORE:
        player: str = read_option()
        computer: str = choice(OPTIONS)
        print(f"A gép választása: {computer}")
        if is_winner(player, computer):
            player_score += 1
            print("Ezt a kört te nyerted.")
        elif is_winner(computer, player):
            computer_score += 1
            print("Ezt a kört a gép nyerte.")
        else:
            print("Döntetlen.")
        print(f"Állás: te {player_score}, a gép {computer_score}")
    if player_score == WINNING_SCORE:
        print("NYERTÉL!")
    else:
        print("VESZTETTÉL!")


# ===== 3. feladat: egy futóverseny =====
def task_3() -> None:
    runners: list[Runner] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            runners.append(Runner(line))

    print(f"#3.1: A versenyen {len(runners)} futó indult.")

    # 3.2: minimumkiválasztás; a változó magát a legjobb futót jegyzi meg, így
    # a neve és az ideje is kéznél van (10.5).
    winner: Runner = runners[0]
    for runner in runners:
        if runner.time < winner.time:
            winner = runner
    print(f"#3.2: A győztes: {winner.name} ({winner.time} perc)")

    print("#3.3: Az ifjúsági korcsoport indulói:")
    for runner in runners:
        if runner.category == "ifjúsági":
            print(f"    - {runner.name}")

    # 3.4: lineáris keresés −1 kezdőértékkel (9.6). A „nincs ilyen” ág két
    # pontot ér, és csak akkor derül ki, hogy működik-e, ha nem létező
    # rajtszámmal is kipróbálod.
    number: int = int(input("#3.4: Rajtszám: "))
    index: int = -1
    for i in range(len(runners)):
        if runners[i].number == number:
            index = i
            break
    if index == -1:
        print("    Nincs ilyen rajtszámú versenyző.")
    else:
        found: Runner = runners[index]
        print(f"    {found.name}, {found.category}, {found.time} perc")

    # 3.5: két lépés. Előbb a különböző korcsoportok listája készül el (9.7),
    # utána korcsoportonként megszámlálás és összegzés (9.9). Az osztás
    # biztonságos: olyan korcsoport nem kerülhet a listába, amelynek nincs
    # indulója.
    categories: list[str] = []
    for runner in runners:
        if runner.category not in categories:
            categories.append(runner.category)
    print("#3.5: Korcsoportok és átlagidők:")
    for category in categories:
        count: int = 0
        total: float = 0
        for runner in runners:
            if runner.category == category:
                count += 1
                total += runner.time
        print(f"    - {category}: {count} fő, {total / count:.1f} perc")


# ===== A főprogram: mindhárom részfeladat a saját függvényében van =====
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
