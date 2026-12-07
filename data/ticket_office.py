ADULT_PRICE: int = 2400
STUDENT_PRICE: int = 1600
GROUP_SIZE: int = 10
DISCOUNT_PERCENT: int = 10


def read_count(prompt: str) -> int:
    while True:
        text: str = input(prompt).strip()
        if text.isdigit():
            return int(text)
        print("Számot adjon meg!")


def ticket_price(adults: int, students: int) -> int:
    return adults * ADULT_PRICE


adults: int = read_count("Felnőttjegyek száma: ")
students: int = read_count("Diákjegyek száma: ")
price: int = ticket_price(adults, students)
print(f"Fizetendő: {price} Ft")
