class SinNada:
    pass

class AntesDe:

    def imprime(self):
        return f'Hola camaron'

class MiClase:
    """ Permite enseñar el uso de la definición de una clase"""

    def __init__(self):
        pass

    def __str__(self):
        return "Estoy dentro del objeto"

class Listado:

    def __init__(self, nombre):
        self.nombre = nombre

    def imprime_nombre(self):
         return f"El nombre es {self.nombre}"

a = MiClase()
b = Listado('Javier')
c = AntesDe()
d = SinNada()

print(a)
print("El tipo dato al que pertenece el objeto es ", type(a))
print("Es a una instancia de Mi_Clase?", isinstance(a, MiClase))

print(b.imprime_nombre())
print(c.imprime())

print()
print(d)
print("El tipo dato al que pertenece el objeto es ", type(d))
print("Es a una instancia de SinNada?", isinstance(d, SinNada))
