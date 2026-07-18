""" Es este ejemplo tenemos tres alias que hacen referencia al mismo objeto
    Veamos las consecuencias que esto puede tener, si introducimos articulos
    a una de las bolsas, automaticamente se refleja el cambio para todos, esto,
    debido a que es una referencia al mismo objeto.
    Aliasing puede convertirse en una potencial fuente de errores, por lo que 
    se recomienda tratar de evitarlo
"""

class Backpack:

    def __init__(self):
        self._items = []

    @property
    def items(self):
        return self._items
    
    def add_item(self, item):
        self._items.append(item)

    def remove_item(self, item):
        if item in self._items:
            self._items.remove(item)
        else:
            print('El articulo no existe en la mochila')
        

my_backpack = Backpack()
your_backpack = my_backpack
her_backpack = your_backpack

print(my_backpack is your_backpack is her_backpack)

# Agregamos articulos a una de las instancias.
# se tiene que ser cuidadoso, ya que los resultados pueden ser 
# distintos a los esperados
my_backpack.add_item('Botella de agua')
my_backpack.add_item('Dulce')
my_backpack.add_item('Lapiz')

print(my_backpack.items)
print(your_backpack.items)
print(her_backpack.items)