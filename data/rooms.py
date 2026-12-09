# Kapott program a 10. fejezethez: egy panzió szobái.
class Room:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.number: int = int(parts[0])
        self.beds: int = int(parts[1])
        self.price: int = int(parts[2])


ROWS: list[str] = [
    "101;2;18000",
    "102;2;19500",
    "103;4;29000",
    "201;1;12000",
    "202;3;24000",
    "203;4;31000",
]

rooms: list[Room] = []
for row in ROWS:
    rooms.append(Room(row))

for room in rooms:
    print(f"{room.number}. szoba: {room.beds} ágy, {room.price} Ft/éj")

total_beds: int = 0
for room in rooms:
    total_beds += room.beds
print(f"Férőhelyek száma: {total_beds}")
