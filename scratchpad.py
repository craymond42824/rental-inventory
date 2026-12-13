from rentalinventory.models import InventoryItem
rentitem = InventoryItem("R001", "book", "The Great Gatsby", "F. Scott Fitzgerald", 1925, 4.5, "in stock")
print(rentitem.status, rentitem.is_instock)
result = rentitem.rent()
print(result, rentitem.status, rentitem.is_instock)
try:
    rentitem.rent()
except ValueError as error:
    print(error)
print(rentitem)