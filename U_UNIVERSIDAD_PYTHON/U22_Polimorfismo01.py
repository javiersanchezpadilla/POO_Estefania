# Polimorfismo
class Animal:
    """ Esta clase define las caractisticas de un animal"""

    def hacer_sonido(self):
        """Este método permite identificar los ruidos de un animal de forma genrerica"""
        print('Hago un ruido mu raro!!!!!')


class Perro(Animal):
    """ Esta clase permite definir las caracteristicas de un perro"""

    def hacer_sonido(self):
         print('Puedo ladrar')


class Gato(Animal):

    def hacer_sonido(self):
        print('Puedo maullar')


print('*** Ejemplo Polimorfismo ***')
print('Clase Padre Animal: ')
animal1 = Animal()
animal1.hacer_sonido()
# Definimos un objeto de la clase Perro
print('\nClase Hija Perro: ')
perro1 = Perro()
perro1.hacer_sonido()  # Polimorfismo
# Definimos un objeto de la clase Gato
print('\nClase Hija Gato: ')
gato1 = Gato()
gato1.hacer_sonido()

