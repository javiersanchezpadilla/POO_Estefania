class Backpack:

    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
        else:
            print("Este articulo no existe en la mochila")

    def __len__(self):
        return len(self.items)
            

my_backpack = Backpack()
my_backpack.add_item("Botella de agua")
my_backpack.add_item("Chocolate")
my_backpack.add_item("cuaderno")

print(len(my_backpack))
