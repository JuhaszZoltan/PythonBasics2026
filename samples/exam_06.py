# Pizzarendelés, videojátékok
# Egy lehetséges megoldás a kiegészítők E.6 feladatsorára.
# A video_games.txt fájlt a data mappából másold e mellé a program mellé.
# A megjegyzésekben zárójelben álló számok a jegyzet szakaszai (például 7.5).

MIN_LENGTH: int = 9
PIZZAS: list[str] = ["margherita", "sonkás", "négysajtos", "vegetáriánus"]
PRICES: list[int] = [2390, 2790, 3190, 2890]
FREE_DELIVERY_LIMIT: int = 8000
DELIVERY_FEE: int = 690
FILE_NAME: str = "video_games.txt"


class Game:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.title: str = parts[0]
        self.phase: int = int(parts[1])
        self.release: str = parts[2]
        self.cost: int = int(parts[3])
        self.income: int = int(parts[4])

    # 3.5: az év a dátum első darabja, számmá alakítva. Aki a dátum szövegében
    # keresi a beírt évet ("05" in release), az hónapokra és napokra is
    # találatot kap. Próbáld ki az 5 bemenettel: a helyes válasz az, hogy nem
    # jelent meg játék.
    def year(self) -> int:
        return int(self.release.split("-")[0])

    # 3.3: a hányados metódus, így a maximumkiválasztás ciklusa ugyanúgy néz
    # ki, mint egy attribútumnál (10.6).
    def ratio(self) -> float:
        return self.income / self.cost


# ===== 1. feladat: szöveg visszafelé =====
def task_1() -> None:
    text: str = input(f"Legalább {MIN_LENGTH} karakteres szöveg: ")
    if len(text) < MIN_LENGTH:
        print(f"Túl rövid, hiányzik {MIN_LENGTH - len(text)} karakter.")
    else:
        print(f"Visszafelé: {text[::-1].lower()}")


# ===== 2. feladat: pizzarendelés =====
# Keresés függvényként: az első találatnál return, a ciklus után −1. A −1 ár
# nem lehet valódi, ezért jelezheti, hogy nincs ilyen pizza.
def price_of(name: str) -> int:
    for i in range(len(PIZZAS)):
        if PIZZAS[i] == name:
            return PRICES[i]
    return -1


def wants_more() -> bool:
    while True:
        answer: str = input("Kér még valamit? ").strip().lower()
        if answer == "igen":
            return True
        if answer == "nem":
            return False
        print("Igennel vagy nemmel válaszoljon!")


def task_2() -> None:
    print("Étlap:")
    for i in range(len(PIZZAS)):
        print(f"    {PIZZAS[i]}: {PRICES[i]} Ft")

    total: int = 0
    is_ordering: bool = True
    while is_ordering:
        name: str = input("Melyik pizzát kéri? ").strip().lower()
        price: int = price_of(name)
        if price == -1:
            print("Ilyen pizzánk nincs.")
        else:
            count: int = int(input("Hány darabot? "))
            while count <= 0:
                print("Pozitív számot adjon meg!")
                count = int(input("Hány darabot? "))
            total += count * price
            print(f"Eddig összesen: {total} Ft")
        is_ordering = wants_more()

    if total == 0:
        print("Nem rendelt semmit.")
    elif total >= FREE_DELIVERY_LIMIT:
        print("A kiszállítás ingyenes.")
        print(f"Fizetendő: {total} Ft")
    else:
        print(f"Kiszállítás: {DELIVERY_FEE} Ft")
        print(f"Fizetendő: {total + DELIVERY_FEE} Ft")


# ===== 3. feladat: egy stúdió videojátékai =====
def task_3() -> None:
    games: list[Game] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            games.append(Game(line))

    print(f"#3.1: A stúdió játékainak száma: {len(games)}")

    total: int = 0
    for game in games:
        total += game.cost
    average: float = total / len(games)
    print(f"#3.2: Az átlagos költség: {average:.2f} millió dollár")

    best: Game = games[0]
    for game in games:
        if game.ratio() > best.ratio():
            best = game
    print(f"#3.3: A legjobban megtérülő játék: {best.title}")
    print(f"      A bevétel és a költség aránya: {best.ratio():.1f}")

    loss_count: int = 0
    for game in games:
        if game.income < game.cost:
            loss_count += 1
    print(f"#3.4: Veszteséges játékok száma: {loss_count}")

    year: int = int(input("#3.5: Év: "))
    count: int = 0
    for game in games:
        if game.year() == year:
            print(f"      - {game.title} ({game.release})")
            count += 1
    if count == 0:
        print("      Ebben az évben nem jelent meg játék.")


# ===== A főprogram: mindhárom részfeladat a saját függvényében van =====
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
