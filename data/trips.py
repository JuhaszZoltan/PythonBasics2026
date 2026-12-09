# Kapott program a 11. fejezethez: osztálykirándulás-ajánlatok.
FILE_NAME: str = "trips.txt"


class Trip:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.destination: str = parts[0]
        self.days: int = int(parts[1])
        self.price: int = int(parts[2])


trips: list[Trip] = []
with open(FILE_NAME, encoding="utf-8") as file:
    for line in file:
        trips.append(Trip(line))

print(f"Ajánlatok száma: {len(trips)}")
for trip in trips:
    print(f"{trip.destination}: {trip.days} nap, {trip.price} Ft")
