# Kapott program a 04. fejezethez: gyűjtés egy célra.
GOAL: int = 30000

saved: int = 0
weeks: int = 0

while saved < GOAL:
    amount: int = int(input("Mennyit teszel félre ezen a héten (Ft)? "))
    saved += amount
    weeks += 1
    print(f"Eddig {saved} Ft gyűlt össze.")

print(f"Megvan! {weeks} hét alatt {saved} Ft-ot gyűjtöttél.")
