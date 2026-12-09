# Kapott program a 07. fejezethez: belépőjegyek ára.
ADULT_PRICE: int = 2400


def ticket_price(age: int) -> int:
    if age < 6:
        return 0
    elif age < 18:
        return ADULT_PRICE // 2
    else:
        return ADULT_PRICE


def print_ticket(name: str, age: int) -> None:
    print(f"{name} ({age} éves): {ticket_price(age)} Ft")


print_ticket("Dóra", 16)
print_ticket("Bence", 34)
print_ticket("Lili", 4)
