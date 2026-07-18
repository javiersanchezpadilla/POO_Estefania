class Backpack:
    """ Una clase que representa una mochila.

        Atributos:
            items(list): la lista de los articulos en la mochila (inicialmente vacia).

        Metodos:
            add_item(self, item):
                Agrega un articulo a la mochila.
            remove_item(self, item):
                Elimina un articulo de la mochila.
            has_item(self, item):
                Retorna True si el articulo esta en la mochila. Else, regresa False.
    """

    def _init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append (item)

    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
        else:
            print("This item is not in the backpack")

def has_item(self, item):
    return item in self.items
