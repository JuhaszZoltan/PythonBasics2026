# Kapott program a 08. fejezethez: egy év csapadéka.
MONTHS: list[str] = [
    "január", "február", "március", "április", "május", "június",
    "július", "augusztus", "szeptember", "október", "november", "december",
]
RAINFALL: list[int] = [32, 28, 35, 47, 68, 71, 54, 49, 43, 39, 52, 41]

total: int = 0
for amount in RAINFALL:
    total += amount
print(f"Éves csapadék: {total} mm")

wet_months: int = 0
for amount in RAINFALL:
    if amount >= 50:
        wet_months += 1
print(f"Csapadékos hónapok száma: {wet_months}")
