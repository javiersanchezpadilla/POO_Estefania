"""
Por un lado tenemos dos clases Clase1 y Clase2, y por otro tenemos la Clase3 
que hereda de las dos anteriores. Por lo tanto, heredará todos los métodos y 
atributos de ambas.
"""


# Herencia Multiple
class Clase1:
    pass
class Clase2:
    pass
class Clase3(Clase1, Clase2):
    pass

# otra forma de herencia multiple


class Clase1:
    pass
class Clase2(Clase1):
    pass
class Clase3(Clase2):
    pass










