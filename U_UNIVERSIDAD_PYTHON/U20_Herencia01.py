""" Clases padre, clases hijas o super clase o sub clases

"""

class Animal:
    def comer(self):
        print('Como muchas veces el día')

    def dormir(self):
        print('Duermo muchas horas')

# para aplicar el concepto de herencia decimos que vamos
# a extender de una clase padre llamada Animal
class Perro(Animal):
    def hacer_sonido(self):
        print('Puedo ladrar')

# Programa principal
print('*** Ejemplo de Herencia en Python ***')
print('Clase Padre, soy un Animal')
animal1 = Animal()
animal1.comer()
animal1.dormir()

print('\nClase Hija, soy un Perro')
perro1 = Perro()
perro1.comer()
perro1.dormir()
perro1.hacer_sonido()