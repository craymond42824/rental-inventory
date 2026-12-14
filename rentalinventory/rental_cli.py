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
    return "\n".join([
        f"In stock: {', '.join(instock)}",
        f"Count: {len(instock)}",
        f"Total items: {len(library)}",
        f"Not in stock: {len(library) - len(instock)}",
    ])

def main():
    rows = read_json(Path("data/rental_inventory.json"))
    library, issues = build_library(rows)
    print(str(library))
    print("------------------------------")
    print(format_library(library))
    for issue in issues:
        print(issue)
if __name__ == "__main__":
    main()