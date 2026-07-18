""" Ejemplo de la creación de una subclase definiendo los atributos
    de clase para si misma a partir de los atrinutos de clase de
    la superclase, esto es definimos los atributos heredados de la
    superclase 
"""

class Empleado:

    def __init__(self, nombre_completo, salario):
        self.nombre_completo = nombre_completo
        self.salario = salario


class Programador(Empleado):

    def __init__(self, nombre_completo, salario, lenguajes_programacion):
        Empleado.__init__(self, nombre_completo, salario)
        self.lenguajes_programacion = lenguajes_programacion


nora = Programador("Nora Nav", 6000, "Python")

print(nora.nombre_completo)
print(nora.salario)
print(nora.lenguajes_programacion)
