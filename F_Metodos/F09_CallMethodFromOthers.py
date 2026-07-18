class Backpack:

    def __init__(self):
        self._items = []

    @property
    def items(self):
        return self._items

    def add_item(self, item):
        if isinstance(item, str):
            self._items.append(item)
        else:
            print("Please provide a valid item")

    def add_multiple_items(self, items):
        for item in items:
            self.add_item(item)

    
my_backpack = Backpack()
print(my_backpack.items)
my_backpack.add_multiple_items(["Water Bottle", "Sleeping  Bag", "Candy"])
print(my_backpack.items)
