from random import choice

from word_list import WORDS

VOWELS: str = "aáeéiíoóöőuúüű"
ROUNDS: int = 3
MAX_ATTEMPTS: int = 3
FILE_NAME: str = "flights.txt"


class Flight:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.code: str = parts[0]
        self.destination: str = parts[1]
        self.departure: str = parts[2]
        self.hour: int = int(parts[2].split(":")[0])
        self.passengers: int = int(parts[3])
        self.delay: int = int(parts[4])


def task_1() -> None:
    sentence: str = input("Írjon be egy mondatot: ")
    letters: int = len(sentence.replace(" ", ""))
    vowels: int = 0
    for char in sentence.lower():
        if char in VOWELS:
            vowels += 1
    print(sentence.upper())
    print(f"Karakterek száma szóközök nélkül: {letters}")
    print(f"Magánhangzók száma: {vowels}")


def mask(word: str, visible: int) -> str:
    result: str = ""
    for i in range(len(word)):
        if i < visible:
            result += word[i]
        else:
            result += "_"
    return result


def play_round(word: str) -> bool:
    for attempt in range(1, MAX_ATTEMPTS + 1):
        print(f"A szó: {mask(word, attempt)} ({len(word)} betű)")
        guess: str = input(f"{attempt}. tipp: ").strip().lower()
        if guess == word:
            return True
    return False


def task_2() -> None:
    score: int = 0
    for i in range(ROUNDS):
        word: str = choice(WORDS)
        print(f"{i + 1}. forduló")
        if play_round(word):
            score += 1
            print("Talált!")
        else:
            print(f"Nem sikerült. A szó: {word}")
    print(f"Eredmény: {score} / {ROUNDS}")
    if score >= 2:
        print("NYERTÉL!")
    else:
        print("VESZTETTÉL!")


def task_3() -> None:
    flights: list[Flight] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            flights.append(Flight(line))

    print(f"#3.1: A járatok száma: {len(flights)}")

    passengers: int = 0
    for flight in flights:
        passengers += flight.passengers
    print(f"#3.2: Az utasok száma összesen: {passengers}")

    latest: Flight = flights[0]
    for flight in flights:
        if flight.delay > latest.delay:
            latest = flight
    print(f"#3.3: A legtöbbet késő járat: {latest.code}")
    print(f"      {latest.destination}, {latest.delay} perc")

    on_time: int = 0
    for flight in flights:
        if flight.delay == 0:
            on_time += 1
    ratio: float = on_time / len(flights) * 100
    print(f"#3.4: A járatok {ratio:.1f}%-a indult pontosan.")

    morning: int = 0
    for flight in flights:
        if flight.hour < 12:
            morning += 1
    print(f"#3.5: Dél előtt {morning} járat indult.")

    destination: str = input("#3.6: Célállomás: ").strip()
    count: int = 0
    for flight in flights:
        if flight.destination == destination:
            print(f"      {flight.departure} {flight.code}")
            count += 1
    if count == 0:
        print("      Erre a célállomásra nem indult járat.")


print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
