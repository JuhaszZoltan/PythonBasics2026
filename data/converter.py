# Kapott program a 14. fejezethez: valutaváltó.
EUR_RATE: float = 392.5

amount: int = int(input("Hány forintot váltasz? "))
print(f"{amount / EUR_RATE:.2f} eurót kapsz.")
