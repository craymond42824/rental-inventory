from pathlib import Path
from models import InventoryItem, Book, Movie, VideoGame
from library import Library
from reader import read_json
def build_library(rows):
    library = Library()
    issues = []
    for number, row in enumerate(rows, start=1):
        try:
            if row.get("type") == "Book":
                item = Book.from_row(row)
            elif row.get("type") == "Movie":
                item = Movie.from_row(row)
            else:
                item = VideoGame.from_row(row)
            
        except ValueError as error:
            issues.append(f"Record {number}: {error}")
        else:
            library.add(item)
    return library, issues

def format_library(library):
    instock = library.instock_ids()
    rented = library.rented_ids()
    return "\n".join([
        f"In stock: {', '.join(instock)}",
        f"Rented: {', '.join(rented)}",
        f"In stock count: {len(instock)}",
        f"Rented count: {len(rented)}",
        f"Not in stock: {len(library) - len(instock) - len(rented)}",
        f"Total items: {len(library)}"
    ])

def main():
    rows = read_json(Path("data/rental_inventory.json"))
    library, issues = build_library(rows)
    cli_menu = """\nMedia Rental Library
    -------------------------------
    1. Show all items
    2. Show in stock items
    3. Search for an item by ID
    4. Rent an item by ID
    5. Return an item by ID
    6. Add a new item
    7. Exit
    """
    while True:
        print(cli_menu)
        choice = input("Enter your choice (1-7): ")
        match choice:
            case "1":
                print(str(library))
            case "2":
                print(format_library(library))
            case "3":
                search_id = input("Enter the rental ID to search: ")
                found_item = library.search(search_id)
                if found_item != None:
                    print(found_item)
                else:
                    print(f"No item found with ID {search_id}")
            case "4":
                rental_id = input("Enter the rental ID to rent: ")
                rent_item = library.search(rental_id)
                if rent_item != None:
                    try:
                        rent_item.rent()
                        print(f"Item {rental_id} has been rented.")
                    except ValueError as e:
                        print(e)
                else:
                    print(f"No item found with ID {rental_id}")
            case "5":
                rental_id = input("Enter the rental ID to return: ")
                return_item = library.search(rental_id)
                if return_item != None:
                    try:
                        return_item.return_item()
                        print(f"Item {rental_id} has been returned.")
                    except ValueError as e:
                        print(e)
                else:
                    print(f"No item found with ID {rental_id}")
            case "6":
                type = input("Enter the type of media (Book, Movie, VideoGame): ")
                rental_id = input("Enter the rental ID: ")
                title = input("Enter the title: ")
                creator = input("Enter the creator: ")
                year = int(input("Enter the year: "))
                rating = float(input("Enter the rating: "))
                status = input("Enter the status (in stock, out of stock, rented): ")
                
                if type.strip().lower() == "book":
                    pages = int(input("Enter the number of pages: "))
                    new_item = Book(rental_id, title, creator, year, rating, status, pages)
                elif type.strip().lower() == "movie":
                    duration = int(input("Enter the duration in minutes: "))
                    new_item = Movie(rental_id, title, creator, year, rating, status, duration)
                elif type.strip().lower() == "videogame":
                    platform = input("Enter the platform: ")
                    new_item = VideoGame(rental_id, title, creator, year, rating, status, platform)
                else:
                    print("Invalid media type. Please enter Book, Movie, or VideoGame.")
                    continue
                library.add(new_item)
                print(f"Item {rental_id} has been added to the library.")
            case "7":
                print("Goodbye!")
                break
            case _:
                print("Invalid choice. Please enter a number from 1 to 7.")
if __name__ == "__main__":
    main()