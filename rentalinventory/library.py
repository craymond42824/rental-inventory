class Library:
    def __init__(self):
        self._items = []
    def add(self, item):
        self._items.append(item)
    def instock_ids(self):
        ids = []
        for item in self._items:
            if item.is_instock:
                ids.append(item.rental_id)
        return ids
    def __len__(self):
        return len(self._items)
    def __str__(self):
        return "\n".join([str(item) for item in self._items])