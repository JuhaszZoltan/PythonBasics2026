from random import choice

FUEL_PRICE: int = 615
WINNING_SCORE: int = 3
OPTIONS: list[str] = ["kő", "papír", "olló"]
FILE_NAME: str = "race.txt"


class Runner:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.number: int = int(parts[0])
        self.name: str = parts[1]
        self.category: str = parts[2]
        self.time: float = float(parts[3])


def task_1() -> None:
    distance: float = float(input("Távolság (km): "))
    consumption: float = float(input("Fogyasztás (liter/100 km): "))
    fuel: float = distance * consumption / 100
    cost: float = fuel * FUEL_PRICE
    print(f"Szükséges üzemanyag: {fuel:.1f} liter")
    print(f"Az út költsége: {cost:.0f} Ft")


def read_option() -> str:
    while True:
        answer: str = input("Kő, papír vagy olló? ").strip().lower()
        if answer in OPTIONS:
            return answer
        print("Csak ezt írhatod be: kő, papír, olló.")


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


def task_3() -> None:
    runners: list[Runner] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            runners.append(Runner(line))

    print(f"#3.1: A versenyen {len(runners)} futó indult.")

    winner: Runner = runners[0]
    for runner in runners:
        if runner.time < winner.time:
            winner = runner
    print(f"#3.2: A győztes: {winner.name} ({winner.time} perc)")

    print("#3.3: Az ifjúsági korcsoport indulói:")
    for runner in runners:
        if runner.category == "ifjúsági":
            print(f"    - {runner.name}")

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


print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
