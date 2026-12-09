# Kapott program a 06. fejezethez: jelentkezés a kirándulásra.
names: list[str] = ["Dóra", "Bence", "Lili", "Máté", "Anna"]

print(f"Jelentkezők száma: {len(names)}")
print("Névsor:", ", ".join(names))

new_name: str = input("Új jelentkező: ").strip()
names.append(new_name)
names.sort()

for i in range(len(names)):
    print(f"{i + 1}. {names[i]}")
