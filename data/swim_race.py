# Kapott program a 09. fejezethez: úszóverseny, 50 méter gyors.
NAMES: list[str] = ["Dóra", "Bence", "Lili", "Máté", "Anna", "Gergő"]
TIMES: list[float] = [31.4, 29.8, 33.1, 29.2, 30.5, 34.0]

best_index: int = 0
for i in range(1, len(TIMES)):
    if TIMES[i] < TIMES[best_index]:
        best_index = i

print(f"A győztes: {NAMES[best_index]} ({TIMES[best_index]} mp)")
