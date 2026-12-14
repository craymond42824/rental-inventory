from rentalinventory.models import InventoryItem
from rentalinventory.library import Library
item = InventoryItem("O001", "book", "1984", "George Orwell", 1949, 4.8, "in stock")
libr = Library()
libr.add(item)
before = libr.instock_ids()
item.rent()
print(before)
print(libr.instock_ids())
print(len(libr), item.status)