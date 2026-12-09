# Kapott modul a 10.7 feladathoz. Ne módosítsd: a programod csak használja.


class Song:
    def __init__(self, row: str) -> None:
        parts: list[str] = row.strip().split(";")
        self.title: str = parts[0]
        self.artist: str = parts[1]
        self.seconds: int = int(parts[2])
        self.year: int = int(parts[3])

    def length_text(self) -> str:
        minutes: int = self.seconds // 60
        seconds: int = self.seconds % 60
        return f"{minutes}:{seconds:02}"

    def is_longer_than(self, minutes: int) -> bool:
        return self.seconds > minutes * 60
