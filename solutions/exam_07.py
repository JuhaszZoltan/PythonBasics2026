REFERENCE_YEAR: int = 2026
BASE_FEE: int = 1100
KM_FEE: int = 440
CONSUMPTION: float = 6.5
FUEL_PRICE: int = 610
FILE_NAME: str = "board_games.txt"


class BoardGame:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.title: str = parts[0]
        self.min_players: int = int(parts[1])
        self.max_players: int = int(parts[2])
        self.minutes: int = int(parts[3])
        self.price: int = int(parts[4])

    def is_playable_by(self, count: int) -> bool:
        return count >= self.min_players and count <= self.max_players


def task_1() -> None:
    first: int = int(input("Az első testvér születési éve: "))
    second: int = int(input("A második testvér születési éve: "))
    if first > REFERENCE_YEAR or second > REFERENCE_YEAR:
        print("Hibás adat!")
    else:
        print(f"Életkoruk: {REFERENCE_YEAR - first} és "
              f"{REFERENCE_YEAR - second} év")
        if first < second:
            print(f"Az első testvér {second - first} évvel idősebb.")
        elif second < first:
            print(f"A második testvér {first - second} évvel idősebb.")
        else:
            print("A testvérek ugyanabban az évben születtek.")


def trip_price(distance: float) -> float:
    return BASE_FEE + distance * KM_FEE


def fuel_cost(distance: float) -> float:
    return distance * CONSUMPTION / 100 * FUEL_PRICE


def task_2() -> None:
    count: int = 0
    total_distance: float = 0
    longest: float = 0
    income: float = 0
    distance: float = float(input("Távolság (km): "))
    while distance != 0:
        if distance < 0:
            print("A távolság nem lehet negatív!")
        else:
            price: float = trip_price(distance)
            print(f"A fuvar díja: {price:.0f} Ft")
            count += 1
            total_distance += distance
            income += price
            if distance > longest:
                longest = distance
        distance = float(input("Távolság (km): "))

    if count == 0:
        print("Ma nem volt fuvar.")
    else:
        cost: float = fuel_cost(total_distance)
        print(f"Fuvarok száma: {count}")
        print(f"A leghosszabb fuvar: {longest:.1f} km")
        print(f"Bevétel: {income:.0f} Ft")
        print(f"Üzemanyagköltség: {cost:.0f} Ft")
        print(f"Eredmény: {income - cost:.0f} Ft")


def task_3() -> None:
    games: list[BoardGame] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            games.append(BoardGame(line))

    print(f"#3.1: A kínálatban {len(games)} társasjáték van.")

    total: int = 0
    for game in games:
        total += game.price
    print(f"#3.2: Az átlagos ár: {total / len(games):.0f} Ft")

    longest: BoardGame = games[0]
    for game in games:
        if game.minutes > longest.minutes:
            longest = game
    print(f"#3.3: A leghosszabb játék: {longest.title}")
    print(f"      {longest.minutes} perc, {longest.price} Ft")

    players: int = int(input("#3.4: Játékosok száma: "))
    playable_count: int = 0
    for game in games:
        if game.is_playable_by(players):
            playable_count += 1
    print(f"      Ennyien {playable_count} játékkal játszhatnak.")

    budget: int = int(input("#3.5: Keret (Ft): "))
    affordable_count: int = 0
    for game in games:
        if game.price <= budget:
            print(f"      - {game.title} ({game.price} Ft)")
            affordable_count += 1
    if affordable_count == 0:
        print("      Ennyi pénzből egyik játék sem vehető meg.")


print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
