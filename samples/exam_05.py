# Parkolóautomata, snackautomata
# Egy lehetséges megoldás a kiegészítők E.5 feladatsorára.
# A vending.txt fájlt a data mappából másold e mellé a program mellé.
# A megjegyzésekben zárójelben álló számok a jegyzet szakaszai (például 7.5).

PAPER_THICKNESS: float = 0.1
HOURLY_FEE: int = 450
COINS: list[int] = [10, 20, 50, 100, 200]
FULL_COUNT: int = 12
FILE_NAME: str = "vending.txt"


class Product:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        # A kiszerelést („500 ml”) egy második split() bontja szét, így a 3.3
        # kérdésnél már szám és mértékegység áll rendelkezésre.
        size_parts: list[str] = parts[2].split(" ")
        self.code: str = parts[0]
        self.name: str = parts[1]
        self.size: int = int(size_parts[0])
        self.unit: str = size_parts[1]
        self.price: int = int(parts[3])
        self.count: int = int(parts[4])


# ===== 1. feladat: papírhajtogatás =====
def task_1() -> None:
    folds: int = int(input("Hajtások száma: "))
    thickness: float = PAPER_THICKNESS
    for i in range(folds):
        thickness *= 2
        print(f"{i + 1}. hajtás: {thickness:.1f} mm")
    print(f"A végső vastagság: {thickness / 10:.2f} cm")


# ===== 2. feladat: parkolóautomata =====
def parking_fee(minutes: int) -> int:
    # A megkezdett óra: az egész osztás után megnézzük, maradt-e perc. Így 60
    # perc egy óra, 61 perc már kettő. A minutes // 60 + 1 képlet a 60 percnél
    # hibás lenne.
    hours: int = minutes // 60
    if minutes % 60 > 0:
        hours += 1
    return hours * HOURLY_FEE


def task_2() -> None:
    minutes: int = int(input("Parkolás (perc): "))
    while minutes <= 0:
        print("Pozitív számot adjon meg!")
        minutes = int(input("Parkolás (perc): "))

    fee: int = parking_fee(minutes)
    print(f"Fizetendő: {fee} Ft")
    paid: int = 0
    coin_count: int = 0
    # A feltétel a bedobott összeget figyeli, nem az érmék számát: előre nem
    # tudjuk, hány érme kell.
    while paid < fee:
        coin: int = int(input("Érme: "))
        if coin not in COINS:
            print("Ilyen érmét az automata nem fogad el.")
        else:
            paid += coin
            coin_count += 1
            if paid < fee:
                print(f"Hátravan: {fee - paid} Ft")

    print(f"Bedobott érmék száma: {coin_count}")
    if paid == fee:
        print("Nincs visszajáró.")
    else:
        print(f"Visszajáró: {paid - fee} Ft")


# ===== 3. feladat: egy ital- és snackautomata készlete =====
def task_3() -> None:
    products: list[Product] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            products.append(Product(line))

    print(f"#3.1: Az automatában {len(products)} féle termék kapható.")

    cheapest: Product = products[0]
    for product in products:
        if product.price < cheapest.price:
            cheapest = product
    print(f"#3.2: A legolcsóbb: {cheapest.name} ({cheapest.price} Ft)")

    volume: int = 0
    for product in products:
        if product.unit == "ml":
            volume += product.size * product.count
    print(f"#3.3: Az italok mennyisége: {volume / 1000:.2f} liter")

    income: int = 0
    for product in products:
        income += (FULL_COUNT - product.count) * product.price
    print(f"#3.4: A bevétel a feltöltés óta: {income} Ft")

    code: str = input("#3.5: Kód: ").strip().upper()
    index: int = -1
    for i in range(len(products)):
        if products[i].code == code:
            index = i
            break
    # 3.5: három ág van. Az index vizsgálata álljon elöl: csak meglévő
    # terméknek nézhető meg a darabszáma.
    if index == -1:
        print("      Nincs ilyen kódú termék.")
    elif products[index].count == 0:
        print(f"      {products[index].name}: elfogyott")
    else:
        print(f"      {products[index].name}: {products[index].price} Ft")


# ===== A főprogram: mindhárom részfeladat a saját függvényében van =====
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
