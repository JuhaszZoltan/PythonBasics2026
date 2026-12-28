# Kapott program a 13. fejezethez: könyvtári kölcsönzések olvasónként.
LOANS: list[str] = [
    "Kiss Dóra", "Nagy Bence", "Kiss Dóra", "Tóth Lili", "Nagy Bence", "Kiss Dóra",
    "Varga Máté", "Tóth Lili", "Kiss Dóra",
]

counts: dict[str, int] = {}
for reader in LOANS:
    counts[reader] = counts.get(reader, 0) + 1

for reader, count in counts.items():
    print(f"{reader}: {count} könyv")
