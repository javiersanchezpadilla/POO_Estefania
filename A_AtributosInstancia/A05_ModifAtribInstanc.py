"""
class Backpack:

    def __init__(self, color):
        self.items = []
        self.color = color


my_backpack = Backpack("Azul")
your_backpack = Backpack("Negro")

print(my_backpack.color)
print(your_backpack.color)

# Modificamos el color de la mochila
print('Cambiando el color.....')
my_backpack.color = "Morado"

# imprimimos para darnos cuenta que los cambios no afectan a las otras
# instancias.
print(my_backpack.color)
print(your_backpack.color)
"""
class Donut:
 
    def __init__(self, size, calories, flavor):
        self.size = size
        self.calories = calories
        self.flavor = flavor
 
my_donut = Donut("Medium", 125, "Chocolate")
 
print(my_donut.price)
