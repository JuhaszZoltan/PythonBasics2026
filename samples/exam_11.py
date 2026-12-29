# Relatív prímek, gokartverseny
# Egy lehetséges megoldás a kiegészítők E.11 feladatsorára.
# A kart_race.txt fájlt a data mappából másold e mellé a program mellé.
# A megjegyzésekben zárójelben álló számok a jegyzet szakaszai (például 7.5).

VOWELS: str = "aáeéiíoóöőuúüű"
FILE_NAME: str = "kart_race.txt"


class Racer:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.name: str = parts[0]
        self.team: str = parts[1]
        self.start_position: int = int(parts[2])
        self.time: float = float(parts[3])
        self.points: int = int(parts[4])


# ===== 1. feladat: a vagy az? =====
def task_1() -> None:
    noun: str = input("Írjon be egy főnevet: ").strip().lower()
    # Az üres bemenetet a noun[0] előtt kell megvizsgálni: üres szövegnek nincs
    # 0. indexű karaktere, a program IndexError hibával leállna.
    if noun == "":
        print("Nem írt be semmit.")
    elif noun[0] in VOWELS:
        print(f"Határozott névelővel: az {noun}")
    else:
        print(f"Határozott névelővel: a {noun}")


# ===== 2. feladat: osztók és relatív prímek =====
def read_positive(prompt: str) -> int:
    number: int = int(input(prompt))
    while number <= 0:
        print("Pozitív egész számot adjon meg!")
        number = int(input(prompt))
    return number


def divisors(number: int) -> list[int]:
    result: list[int] = []
    for i in range(1, number + 1):
        if number % i == 0:
            result.append(i)
    return result


# Eldöntés: az első közös osztónál return False, a ciklus után return True
# (9.4). A bejárt listából az 1-et ki kell hagyni, mert az minden számnak
# osztója.
def are_coprime(first: int, second: int) -> bool:
    for divisor in divisors(first):
        if divisor > 1 and second % divisor == 0:
            return False
    return True


def task_2() -> None:
    first: int = read_positive("Első szám: ")
    second: int = read_positive("Második szám: ")
    print(f"{first} osztói: {divisors(first)}")
    print(f"{second} osztói: {divisors(second)}")
    if are_coprime(first, second):
        print("A két szám relatív prím.")
    else:
        print("A két szám nem relatív prím.")


# ===== 3. feladat: egy gokartverseny =====
def task_3() -> None:
    racers: list[Racer] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            racers.append(Racer(line))

    print(f"#3.1: Célba ért: {len(racers)} versenyző")

    total: int = 0
    for racer in racers:
        total += racer.points
    print(f"#3.2: Kiosztott pontok: {total}")

    winner: Racer = racers[0]
    for racer in racers:
        if racer.time < winner.time:
            winner = racer
    # 3.3: a perc egész osztással jön ki; mivel az idő valós szám, a //
    # eredménye is valós, ezért kell köré az int().
    minutes: int = int(winner.time // 60)
    seconds: float = winner.time - minutes * 60
    print(f"#3.3: A győztes: {winner.name}")
    print(f"      Rajthely: {winner.start_position}.")
    print(f"      Idő: {minutes} perc {seconds:.2f} másodperc")

    scoring_teams: list[str] = []
    for racer in racers:
        # 3.4: a kiválogatás feltétele kettős: a versenyzőnek van pontja, és a
        # csapata még nincs a listában. A Kanyar Kör mindkét versenyzője pont
        # nélkül ért célba, ezért nem szerepel.
        if racer.points > 0 and racer.team not in scoring_teams:
            scoring_teams.append(racer.team)
    print("#3.4: Pontot szerző csapatok:")
    for team in scoring_teams:
        print(f"      - {team}")

    team_name: str = input("#3.5: Csapat: ").strip()
    count: int = 0
    team_points: int = 0
    for racer in racers:
        if racer.team == team_name:
            print(f"      - {racer.name}: {racer.points} pont")
            count += 1
            team_points += racer.points
    if count == 0:
        print("      Ilyen nevű csapat nem ért célba.")
    else:
        print(f"      Összesen: {team_points} pont")


# ===== A főprogram: mindhárom részfeladat a saját függvényében van =====
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
