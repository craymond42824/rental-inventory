from rentalinventory.models import InventoryItem

for value in ("IN STOCK", "  ", None, "missing"):
    try:
        item = InventoryItem("123", "book", "The Great Gatsby", "F. Scott Fitzgerald", 1925, 4.5, value)
    except ValueError as error:
        print(repr(value), str(error))
    else:
        print(repr(value), "accepted")