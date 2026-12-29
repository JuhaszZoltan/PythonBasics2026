# Szókitaláló, repülőjáratok
# Egy lehetséges megoldás a kiegészítők E.3 feladatsorára.
# A flights.txt fájlt és a word_list.py modult a data mappából másold e mellé a
# program mellé.
# A megjegyzésekben zárójelben álló számok a jegyzet szakaszai (például 7.5).

from random import choice

# A kapott modulból csak a WORDS listát vesszük át; a modult nem írjuk át (7.6,
# 10.7).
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
        # Az indulás idejét szövegként is megtartjuk a kiíráshoz, az óra pedig
        # külön attribútum: ehhez a „06:15” szöveget másodszor is darabolni
        # kell, most a kettőspontnál (11.5). Az óra számként az 5. kérdéshez
        # kell.
        self.hour: int = int(parts[2].split(":")[0])
        self.passengers: int = int(parts[3])
        self.delay: int = int(parts[4])


# ===== 1. feladat: egy mondat betűi =====
def task_1() -> None:
    sentence: str = input("Írjon be egy mondatot: ")
    # A szóközök nélküli hosszhoz elég a szóközöket üres szövegre cserélni, és
    # a kapott szöveg hosszát venni.
    letters: int = len(sentence.replace(" ", ""))
    vowels: int = 0
    # A magánhangzók konstansa csak kisbetűket tartalmaz, ezért a ciklus a
    # mondat kisbetűs változatán megy végig: így a nagybetűs magánhangzók is
    # számítanak.
    for char in sentence.lower():
        if char in VOWELS:
            vowels += 1
    print(sentence.upper())
    print(f"Karakterek száma szóközök nélkül: {letters}")
    print(f"Magánhangzók száma: {vowels}")


# ===== 2. feladat: szókitaláló kapott modullal =====
# A szó megjelenítése, ahogy a feladat kéri: az első visible betű látszik, a
# többi helyén aláhúzásjel áll.
def mask(word: str, visible: int) -> str:
    result: str = ""
    for i in range(len(word)):
        if i < visible:
            result += word[i]
        else:
            result += "_"
    return result


# Egy fordulót játszik le. A próbálkozás sorszáma egyben a látható betűk száma,
# ezért a range() 1-től indul. Találatnál a return True a fordulót is befejezi;
# ha a ciklus végigfutott, nem volt találat.
def play_round(word: str) -> bool:
    for attempt in range(1, MAX_ATTEMPTS + 1):
        print(f"A szó: {mask(word, attempt)} ({len(word)} betű)")
        guess: str = input(f"{attempt}. tipp: ").strip().lower()
        if guess == word:
            return True
    return False


# A két segédfüggvény miatt rövid marad: szót választ, lejátssza a fordulót,
# számolja a pontokat.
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


# ===== 3. feladat: egy repülőtér járatai =====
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

    # 3.3: maximumkiválasztás, a változó itt is magát a járatot jegyzi meg.
    latest: Flight = flights[0]
    for flight in flights:
        if flight.delay > latest.delay:
            latest = flight
    print(f"#3.3: A legtöbbet késő járat: {latest.code}")
    print(f"      {latest.destination}, {latest.delay} perc")

    # 3.4: megszámlálás, utána arány (8.4): a darabszámot az összes járat
    # számával osztjuk, és százzal szorozzuk.
    on_time: int = 0
    for flight in flights:
        if flight.delay == 0:
            on_time += 1
    ratio: float = on_time / len(flights) * 100
    print(f"#3.4: A járatok {ratio:.1f}%-a indult pontosan.")

    # 3.5: a feltétel az óra attribútumra épül. Ha az indulás csak szövegként
    # volna meg, a feltételhez itt kellene darabolni.
    morning: int = 0
    for flight in flights:
        if flight.hour < 12:
            morning += 1
    print(f"#3.5: Dél előtt {morning} járat indult.")

    # 3.6: a felsorolás és a megszámlálás egy ciklusban történik; a számláló
    # csak arra kell, hogy a ciklus után kiderüljön, volt-e találat.
    destination: str = input("#3.6: Célállomás: ").strip()
    count: int = 0
    for flight in flights:
        if flight.destination == destination:
            print(f"      {flight.departure} {flight.code}")
            count += 1
    if count == 0:
        print("      Erre a célállomásra nem indult járat.")


# ===== A főprogram: mindhárom részfeladat a saját függvényében van =====
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
