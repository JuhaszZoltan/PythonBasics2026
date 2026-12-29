# Lottószelvény, alkalmazottak
# Egy lehetséges megoldás a kiegészítők E.4 feladatsorára.
# Az employees.txt fájlt a data mappából másold e mellé a program mellé.
# A megjegyzésekben zárójelben álló számok a jegyzet szakaszai (például 7.5).

from random import randint

TIP_COUNT: int = 5
MAX_NUMBER: int = 90
REFERENCE_YEAR: int = 2026
USD_RATE: int = 340
FILE_NAME: str = "employees.txt"


class Employee:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.name: str = parts[0]
        # A $ jelet a replace() távolítja el, az int() csak utána hívható
        # (11.4).
        self.yearly_income: int = int(parts[1].replace("$", ""))
        self.birth_year: int = int(parts[2])
        self.country: str = parts[3]

    # Metódus, mert a 3.2 és a 3.5 kérdés is használja.
    def monthly_income(self) -> float:
        return self.yearly_income / 12


# ===== 1. feladat: szöveg ismétlése =====
def task_1() -> None:
    text: str = input("Szöveg: ")
    count: int = int(input("Hányszor írja ki a program? "))
    if count <= 0:
        print("A szám legyen pozitív!")
    else:
        result: str = ""
        for i in range(count):
            result += text.upper() + " "
        print(result.strip())
        print(f"A szöveg hossza: {len(text)} karakter")


# ===== 2. feladat: lottószelvény ellenőrzése =====
def read_tips() -> list[int]:
    tips: list[int] = []
    # Nem for, hanem while: addig kell kérdezni, amíg öt elfogadott tipp nincs.
    # A sorszám (len(tips) + 1) ezért hibás tipp után nem lép tovább.
    while len(tips) < TIP_COUNT:
        tip: int = int(input(f"{len(tips) + 1}. tipp: "))
        if tip < 1 or tip > MAX_NUMBER:
            print(f"A szám 1 és {MAX_NUMBER} közé essen!")
        elif tip in tips:
            print("Ezt a számot már megadta!")
        else:
            tips.append(tip)
    return tips


def draw_numbers() -> list[int]:
    numbers: list[int] = []
    while len(numbers) < TIP_COUNT:
        number: int = randint(1, MAX_NUMBER)
        if number not in numbers:
            numbers.append(number)
    numbers.sort()
    return numbers


def common_numbers(first: list[int], second: list[int]) -> list[int]:
    result: list[int] = []
    for number in first:
        if number in second:
            result.append(number)
    return result


def task_2() -> None:
    tips: list[int] = read_tips()
    winning_numbers: list[int] = draw_numbers()
    print("A nyerőszámok:")
    for number in winning_numbers:
        print(f"    {number}")
    hits: list[int] = common_numbers(winning_numbers, tips)
    print(f"Találatok száma: {len(hits)}")
    if len(hits) == 0:
        print("Most nem nyert.")
    else:
        print("Az eltalált számok:")
        for hit in hits:
            print(f"    {hit}")


# ===== 3. feladat: egy cég alkalmazottai =====
def task_3() -> None:
    employees: list[Employee] = []
    with open(FILE_NAME, encoding="utf-8") as file:
        for line in file:
            employees.append(Employee(line))

    print(f"#3.1: Az alkalmazottak száma: {len(employees)}")

    total: float = 0
    for employee in employees:
        total += employee.monthly_income()
    print(f"#3.2: Az átlagos havi jövedelem: ${total / len(employees):.0f}")

    count: int = 0
    for employee in employees:
        if employee.country == "Hungary":
            count += 1
    print(f"#3.3: Magyarországon dolgozik: {count} fő")

    # 3.4: a legfiatalabbnak a legnagyobb a születési éve. Aki itt a
    # legkisebbet keresi, a legidősebbet találja meg.
    youngest: Employee = employees[0]
    for employee in employees:
        if employee.birth_year > youngest.birth_year:
            youngest = employee
    print(f"#3.4: A legfiatalabb: {youngest.name} ({youngest.birth_year})")

    name: str = input("#3.5: Név: ").strip()
    index: int = -1
    for i in range(len(employees)):
        if employees[i].name == name:
            index = i
            break
    if index == -1:
        print("      Nincs ilyen nevű alkalmazott.")
    else:
        found: Employee = employees[index]
        age: int = REFERENCE_YEAR - found.birth_year
        income: float = found.monthly_income() * USD_RATE
        print(f"      {age} éves, {found.country}, havonta {income:.0f} Ft")


# ===== A főprogram: mindhárom részfeladat a saját függvényében van =====
print("--- 1. feladat ---")
task_1()
print("--- 2. feladat ---")
task_2()
print("--- 3. feladat ---")
task_3()
