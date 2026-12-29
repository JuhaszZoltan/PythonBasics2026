# Jelszógeneráló, webáruház
# Egy lehetséges megoldás a kiegészítők E.2 feladatsorára.
# Az orders.txt fájlt a data mappából másold e mellé a program mellé.
# A megjegyzésekben zárójelben álló számok a jegyzet szakaszai (például 7.5).

from random import choice

LETTERS: str = "abcdefghijklmnopqrstuvwxyz"
DIGITS: str = "0123456789"
# A jelszó hosszának határai, a jelszavak száma, a két fájlnév és a 20 000
# forintos határ mind konstans.
MIN_LENGTH: int = 6
MAX_LENGTH: int = 12
PASSWORD_COUNT: int = 3
SOURCE_FILE: str = "orders.txt"
TARGET_FILE: str = "big_orders.txt"
BIG_ORDER_LIMIT: int = 20000


class Order:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.order_id: str = parts[0]
        self.date: str = parts[1]
        self.city: str = parts[2]
        # A rendelés értéke a fájlban „12 990 Ft” alakú. Előbb eltávolítjuk a
        # pénznemet és a szóközt, és csak utána alakítunk számmá (11.4). Ha ez
        # kimarad, az int() hibával leáll.
        amount_text: str = parts[3].replace(" Ft", "").replace(" ", "")
        self.amount: int = int(amount_text)
        self.payment: str = parts[4]


# ===== 1. feladat: tanuló átlaga =====
def task_1() -> None:
    name: str = input("A tanuló neve: ")
    first: int = int(input("1. jegy: "))
    second: int = int(input("2. jegy: "))
    third: int = int(input("3. jegy: "))
    average: float = (first + second + third) / 3
    print(f"{name} átlaga: {average:.2f}")
    # A feltétel a feladat szövegének mindkét felét tartalmazza: az átlag
    # legalább 2,50, és egyik jegy sem elégtelen. Két esetet mindenképp próbálj
    # ki: az 5, 5, 1 jegyek átlaga 3,67, de az egyik elégtelen; a 2, 2, 3
    # jegyek között nincs elégtelen, de az átlaguk csak 2,33. A tanuló egyik
    # esetben sem teljesített. Az összehasonlítás a pontos átlaggal történik, a
    # két tizedesjegy csak a kiírás formája.
    if average >= 2.5 and first > 1 and second > 1 and third > 1:
        print("A tantárgyat teljesítette.")
    else:
        print("A tantárgyat nem teljesítette.")


# ===== 2. feladat: jelszógeneráló =====
# A két hibát külön kezeli, mert a feladat két külön üzenetet kér. A sorrend
# számít: előbb azt kell tudni, szám-e, mert az int() csak számjegyekből álló
# szövegre hívható.
def read_length() -> int:
    while True:
        text: str = input(f"A jelszó hossza ({MIN_LENGTH}-{MAX_LENGTH}): ")
        if not text.strip().isdigit():
            print("Számot adjon meg!")
        elif int(text) < MIN_LENGTH or int(text) > MAX_LENGTH:
            print("A megadott hossz nem megfelelő!")
        else:
            return int(text)


# Eldöntés függvényként: az első számjegynél return True, a ciklus után return
# False (9.4).
def has_digit(text: str) -> bool:
    for char in text:
        if char in DIGITS:
            return True
    return False


def generate_password(length: int) -> str:
    # A gyűjtőváltozó üres szövegről indul, és karakterenként bővül.
    password: str = ""
    for i in range(length):
        password += choice(LETTERS + DIGITS)
    return password


def task_2() -> None:
    length: int = read_length()
    for i in range(PASSWORD_COUNT):
        password: str = generate_password(length)
        # A számláló 1-ről indul, mert az első jelszó elkészítése is
        # próbálkozás.
        attempts: int = 1
        while not has_digit(password):
            password = generate_password(length)
            attempts += 1
        print(f"{i + 1}. jelszó: {password} (próbálkozások: {attempts})")


# ===== 3. feladat: egy webáruház rendelései =====
def task_3() -> None:
    orders: list[Order] = []
    with open(SOURCE_FILE, encoding="utf-8") as file:
        for line in file:
            orders.append(Order(line))

    print(f"#3.1: A rendelések száma: {len(orders)}")

    total: int = 0
    for order in orders:
        total += order.amount
    print(f"#3.2: A bevétel összesen: {total} Ft")
    # 3.2: az átlaghoz nem kell új ciklus, az összeg már megvan.
    print(f"      Az átlagos rendelés: {total / len(orders):.0f} Ft")

    largest: Order = orders[0]
    for order in orders:
        if order.amount > largest.amount:
            largest = order
    print(f"#3.3: A legnagyobb rendelés: {largest.order_id}")
    print(f"      {largest.date}, {largest.city}, {largest.amount} Ft")

    # 3.4: megszámlálás és összegzés ugyanabban a ciklusban, ugyanazzal a
    # feltétellel. A „nincs ilyen” ágat a darabszám dönti el.
    city: str = input("#3.4: Város: ").strip()
    count: int = 0
    city_total: int = 0
    for order in orders:
        if order.city == city:
            count += 1
            city_total += order.amount
    if count == 0:
        print("      Ebből a városból nem érkezett rendelés.")
    else:
        print(f"      {count} rendelés, összesen {city_total} Ft")

    big_orders: int = 0
    # 3.5: írás "w" módban (11.6). A sor végére neked kell \n jelet tenned, és
    # a sor formáját a feladat adja meg: az érték itt egész szám, pénznem
    # nélkül. A kész fájlt nyisd meg, és hasonlítsd össze a mintával.
    with open(TARGET_FILE, "w", encoding="utf-8") as file:
        for order in orders:
            if order.amount >= BIG_ORDER_LIMIT:
                file.write(f"{order.order_id};{order.city};{order.amount}\n")
                big_orders += 1
    print(f"#3.5: {big_orders} rendelés került a {TARGET_FILE} fájlba.")


# ===== A főprogram: mindhárom részfeladat a saját függvényében van =====
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
