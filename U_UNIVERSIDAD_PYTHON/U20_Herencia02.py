""" En este ejemplo declaramos la clase animal y posteriormente la clase
    Perro, la cual sin declarar nada hemos crceado la clase con los procedimientos
    heredados de la clase animal """

class Animal:
    def __init__(self, especie, edad):
        self.especie = especie
        self.edad = edad

    # Método genérico pero con implementación particular
    def hablar(self):
        print('Hacer ruidos extraños')

    # Método genérico pero con implementación particular
    def moverse(self):
        print('Caminar')

    # Método genérico con la misma implementación
    def describeme(self):
        print("Soy un Animal del tipo", type(self).__name__)


# Perro hereda de Animal
class Perro(Animal):
    pass


a = Animal('Canina', 10)
a.describeme()
a.hablar()
a.moverse()

print('Directamente con la clase perro ******************')
mi_perro = Perro('mamífero', 10)
mi_perro.hablar()
mi_perro.moverse()
mi_perro.describeme()
# Soy un Animal del tipo Perro


