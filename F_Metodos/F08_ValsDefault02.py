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
    
    def remove_item(self, item):
        if item in self._items:
            self._items.remove(item)
            return 1
        else:
            print("This item is not in the Backpack")
            return 0
        
    def has_item(self, item):
        return item in self._items

    def show_items(self, sorted_list=False):
        if sorted_list:
            print(sorted(self._items))
        else:
            print(self._items)


my_backpack = Backpack()
print(my_backpack.items)
# Agregamos una botella de agua a la mochila
my_backpack.add_item("Water Bottle")
my_backpack.add_item("Sleeping Bag")
my_backpack.add_item("Candy")

print("Not sorted:")
my_backpack.show_items()

print("sorted:")
my_backpack.show_items(True)
my_backpack.show_items()
