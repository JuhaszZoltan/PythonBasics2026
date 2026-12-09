# Kapott program a 02. fejezethez: mozijegy-foglalás.
TICKET_PRICE: int = 2600
POPCORN_PRICE: int = 1500

name: str = input("Név: ")
tickets: int = int(input("Jegyek száma: "))
popcorns: int = int(input("Popcorn (db): "))

ticket_total: int = tickets * TICKET_PRICE
popcorn_total: int = popcorns * POPCORN_PRICE
total: int = ticket_total + popcorn_total

print(f"Foglalás: {name}")
print(f"{'Jegy':<10}{tickets:>3} db{ticket_total:>8} Ft")
print(f"{'Popcorn':<10}{popcorns:>3} db{popcorn_total:>8} Ft")
print(f"{'Összesen':<16}{total:>8} Ft")
