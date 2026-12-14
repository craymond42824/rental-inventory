from rentalinventory.rental_cli import build_library
rows = [
    {"rental_id": "0012", "title": "The Great Gatsby", "creator": "F. Scott Fitzgerald", "year": 1925, "rating": 4.2, "status": "   In stock", "pages": 180},
    {"rental_id": "0013", "title": "Home Alone", "creator": "Chris Columbus", "year": 1990, "rating": 3.9, "status": "missing", "duration": 100},
    {"rental_id": "0014", "title": "Super Mario Bros.", "creator": "Nintendo", "year": 1985, "rating": 4.5, "status": "in stock", "platform": "NES"},
]
library, issues = build_library(rows)
print(library.instock_ids(), len(library))
print(issues)