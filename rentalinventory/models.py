from rules import is_instock as status_instock

class InventoryItem:
    VALID_STATUSES = ("in stock", "out of stock", "rented")

    def __init__(self, rental_id, type, title, creator, year, rating, status):
        self._rental_id = self._required_text(rental_id, "rental_id")
        self.type = type
        self.title = title
        self.creator = creator
        self.year = year
        self.rating = rating
        cleaned = self._required_text(status, "status").strip().lower()
        if cleaned not in self.VALID_STATUSES:
            raise ValueError(f"Unknown status: {cleaned}")
        self._status = cleaned

    @staticmethod
    def _required_text(value, field):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} is required")
        return value.strip()

    @property
    def rental_id(self):
        return self._rental_id
    
    @property
    def status(self):
        return self._status
    
    @property
    def is_instock(self):
        return status_instock(self.status)
    
    def rent(self):
        if not self.is_instock:
            raise ValueError("only in stock items can be rented")
        self._status = "rented"

    def return_item(self):
        if self._status != "rented":
            raise ValueError("only rented items can be returned")
        self._status = "in stock"

    def __str__(self):
        return f"ID: {self.rental_id}\nStatus: {self.status}\nType: {self.type}\nTitle: {self.title}\nCreator: {self.creator}\nYear: {self.year}\nRating: {self.rating}"

    @classmethod
    def from_row(cls, row):
        return cls(row.get("rental_id"), row.get("title"), row.get("creator"), row.get("year"), row.get("rating"), row.get("status"), row.get("pages") or row.get("runtime") or row.get("platform"))

class Book(InventoryItem):
    def __init__(self, rental_id, title, creator, year, rating, status, pages):
        super().__init__(rental_id, "Book", title, creator, year, rating, status)
        self.pages = pages
    def __str__(self):
        return f"{super().__str__()}\nNumber of pages: {self.pages}"

class Movie(InventoryItem):
    def __init__(self, rental_id, title, creator, year, rating, status, runtime):
        super().__init__(rental_id, "Movie", title, creator, year, rating, status)
        self.runtime = runtime
    def __str__(self):
        return f"{super().__str__()}\nRuntime: {self.runtime}"

class VideoGame(InventoryItem):
    def __init__(self, rental_id, title, creator, year, rating, status, platform):
        super().__init__(rental_id, "Video Game", title, creator, year, rating, status)
        self.platform = platform
    def __str__(self):
        return f"{super().__str__()}\nPlatform: {self.platform}"