class Backpack:

    def __init__(self):
        self._items = []

    def get_items(self):
        return self._items
    
    def set_items(self, new_items):
        if isinstance(new_items, list):
            self._items = new_items
        else:
            print('Please enter a valir list of items')

my_backpack = Backpack()
print(my_backpack.get_items())

my_backpack.set_items(["Botella de agua", "Bolsa de dormir", "Navaja Suiza"])

print(my_backpack.get_items())
