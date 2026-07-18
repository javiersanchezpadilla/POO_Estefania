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
            print("POR FAVOR INDIQUE UN ARTICULO VALIDO")
    
    def remove_item(self, item):
        if item in self._items:
            self._items.remove(item)
            return 1
        else:
            print("EL ARTICULO NO SE ENCUENTRA EL LA MOCHILA")
            return 0
        
    def has_item(self, item):
        return item in self._items
    

my_backpack = Backpack()
print(my_backpack.items)
# Agregamos una botella de agua a la mochila
my_backpack.add_item("Botella de agua")
print(my_backpack.items)

# Agregamos una bolsa de dormir
my_backpack.add_item("Bolsa de dormir")
print(my_backpack.items)

# Verificamos si tenemos una botella de agua en la mochila
has_water = my_backpack.has_item("Botella de agua")
print(has_water)

# Sacamos de la mochila la botella de agua
my_backpack.remove_item("Botella de agua")
print(my_backpack.items)

# Sacamos de la mochila la bolda de dormir
my_backpack.remove_item("Bolsa de dormir")
print(my_backpack.items)

# Intentamos eliminar algo que no esta en la mochila
my_backpack.remove_item("Caramelo")
print(my_backpack.items)