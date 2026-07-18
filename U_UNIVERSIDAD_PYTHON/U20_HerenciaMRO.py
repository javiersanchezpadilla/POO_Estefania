# MRO Method ORder Resolution

class Clase1:
    pass
class Clase2:
    pass
class Clase3(Clase1, Clase2):
    pass

print(Clase3.__mro__)
# SALIDA -->   (<class '__main__.Clase3'>, <class '__main__.Clase1'>, 
#               <class '__main__.Clase2'>, <class 'object'>)


"""
Una curiosidad es que al final del todo vemos la clase object. Aunque pueda parecer 
raro, es correcto ya que en realidad todas las clases en Python heredan de una clase 
genérica object, aunque no lo especifiquemos explícitamente.

"""

# Ejemplo 02

class Clase1:
    pass

class Clase2:
    pass

class Clase3:
    pass

class Clase4(Clase1, Clase3, Clase2):
    pass

print(Clase4.__mro__)
# SALIDA: --> (<class '__main__.Clase4'>, <class '__main__.Clase1'>, 
#              <class '__main__.Clase3'>, <class '__main__.Clase2'>, <class 'object'>)
# el MRO depende del orden en el que las clases son pasadas: 1, 3, 2.

