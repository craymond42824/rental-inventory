from rentalinventory.rules import is_instock as status_instock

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

    def __str__(self):
        return f"{self.rental_id} ({self.status})"

    @classmethod
    def from_row(cls, row):
        return cls(row.get("rental_id"), row.get("status"))