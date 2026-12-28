from random import choice

from dishes import DISHES

FILE_NAME: str = "paralympics.txt"


class Games:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.year: int = int(parts[0])
        self.country: str = parts[1]
        self.city: str = parts[2]
        self.gold: int = int(parts[3])
        self.silver: int = int(parts[4])
        self.bronze: int = int(parts[5])

    def medals(self) -> int:
        return self.gold + self.silver + self.bronze


def task_1() -> None:
    dividend: int = int(input("Osztandó: "))
    divisor: int = int(input("Osztó: "))
    if divisor == 0:
        print("Nullával nem lehet osztani.")
    else:
        print(f"A hányados: {dividend / divisor:.2f}")
        rest: int = dividend % divisor
        if rest == 0:
            print("Az osztás maradék nélküli.")
        else:
            print(f"A maradék: {rest}")


def read_yes_no(prompt: str) -> bool:
    while True:
        answer: str = input(prompt).strip().lower()
        if answer == "igen":
            return True
        if answer == "nem":
            return False
        print("Igennel vagy nemmel válaszoljon!")


def task_2() -> None:
    remaining: list[str] = []
    for dish in DISHES:
        remaining.append(dish)

    chosen: str = ""
    attempts: int = 0
    while chosen == "" and len(remaining) > 0:
        suggestion: str = choice(remaining)
        attempts += 1
        print(f"{attempts}. ajánlat: {suggestion}")
        if read_yes_no("Megfelel? (igen/nem) "):
            chosen = suggestion
        else:
            remaining.remove(suggestion)

    if chosen == "":
        print("Elfogytak az ötletek.")
    else:
        print(f"Jó étvágyat! A mai vacsora: {chosen}")


def task_3() -> None:
    all_games: list[Games] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            all_games.append(Games(line))

    print(f"#3.1: A nyári paralimpiák száma: {len(all_games)}")

    last: Games = all_games[-1]
    print(f"#3.2: A legutóbbi: {last.year}, {last.city} ({last.country})")

    total_gold: int = 0
    for games in all_games:
        total_gold += games.gold
    print(f"#3.3: A magyar aranyérmek száma: {total_gold}")

    no_medal_count: int = 0
    for games in all_games:
        if games.medals() == 0:
            no_medal_count += 1
    print(f"#3.4: Magyar érem nélküli játékok száma: {no_medal_count}")

    best: Games = all_games[0]
    for games in all_games:
        if games.medals() > best.medals():
            best = games
    print(f"#3.5: A legtöbb magyar érem: {best.city}, {best.medals()} db")

    year: int = int(input("#3.6: Év: "))
    index: int = -1
    for i in range(len(all_games)):
        if all_games[i].year == year:
            index = i
            break
    if index == -1:
        print("      Ebben az évben nem volt nyári paralimpia.")
    else:
        found: Games = all_games[index]
        print(f"      {found.city}: {found.gold} arany, "
              f"{found.silver} ezüst, {found.bronze} bronz")


print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
