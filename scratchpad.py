from rentalinventory.models import Book, Movie, VideoGame
item = Book.from_row({"rental_id": "0099", "title": "1984", "creator": "George Orwell", "year": 1949, "rating": 4.8, "status": "in stock", "pages": 328})
print(item)
item.rent()
print(item)