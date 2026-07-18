# ACCEDER AL ATRIBUTO DESDE LA CLASE
class Backpack:
    def __init__(self):
        self.items = []
        print(self.items)

my_backpack = Backpack()

# FUERA DE LA CLASE DIRECTAMENTE DESDE EL OBJETO
class Backpack:
    def __init__(self):
        self.items = []


my_backpack = Backpack()
my_backpack.items.append('Lapiz')
my_backpack.items.append('Cuaderno')
print(my_backpack.items)
