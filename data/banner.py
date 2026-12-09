# Kapott program az 05. fejezethez: felirat keretben.
text: str = input("Felirat: ").strip()
width: int = len(text) + 4

print("*" * width)
print(f"* {text.upper()} *")
print("*" * width)

for i in range(len(text)):
    print(f"{i + 1}. karakter: {text[i]}")

spaces: int = 0
for char in text:
    if char == " ":
        spaces += 1
print(f"Szóközök száma: {spaces}")
