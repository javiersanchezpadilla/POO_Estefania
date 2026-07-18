# Polimorfismo
class Animal:

    def hacer_sonido(self):
        print('Hago un sonido muy raro!!!!!')

class Perro(Animal):

    # pass
    def hacer_sonido(self):
        print('Puedo ladrar')

class Gato(Animal):

    def hacer_sonido(self):
        print('Puedo maullar')


# *********************************************
# Funcion polimorfica
def hacer_sonido_animal(instancia_de_una_clase_de_arriba):  # duck typing
    instancia_de_una_clase_de_arriba.hacer_sonido()
# *********************************************


print('*** Ejemplo Polimorfismo ***')
print('Clase Padre Animal: ')
animal1 = Animal()
hacer_sonido_animal(animal1)
animal1.hacer_sonido()


# Definimos un objeto de la clase Perro
print('\nClase Hija Perro: ')
perro1 = Perro()
hacer_sonido_animal(perro1)
perro1.hacer_sonido()


# Definimos un objeto de la clase Gato
print('\nClase Hija Gato: ')
gato1 = Gato()
hacer_sonido_animal(gato1)
gato1.hacer_sonido()
