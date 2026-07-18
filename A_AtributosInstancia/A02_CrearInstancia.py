# CREACIÓN DE UNA CLASE SIN ARGUMENTOS
'''class Backpack:

    def __init__(self):
        self.items = []


my_backpack = Backpack()

print(my_backpack)'''

# INSTANCIA CON UN ARGUMENTO

'''class Circle:
    def __init__(self, radius):
        self.radius = radius


my_circle = Circle(22)
print(my_circle)'''

# INSTANCIA CON MAS ARGUMENTOS
class Rectangle:
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

my_rectangle = Rectangle(10, 3)
print (my_rectangle)
