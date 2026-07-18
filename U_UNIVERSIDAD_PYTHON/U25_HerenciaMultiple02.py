"""
Enunciado del problema: Sistema de gestión de empleados con habilidades especializadas

Una empresa de consultoría necesita un sistema para gestionar a sus empleados, que tienen diferentes 
habilidades especializadas. Cada empleado tiene un nombre, un número de identificación y un salario base. 

Sin embargo, existen diferentes tipos de habilidades que un empleado puede poseer:

** Habilidad de programación: Los empleados con esta habilidad pueden trabajar en diferentes lenguajes de programación.
** Habilidad de diseño: Los empleados con esta habilidad pueden trabajar en diferentes tipos de diseño (UI, UX, gráfico).
** Habilidad de gestión de proyectos: Los empleados con esta habilidad pueden gestionar proyectos y equipos.

El sistema debe permitir:

Crear empleados que puedan tener múltiples habilidades (por ejemplo, un empleado puede ser programador y diseñador).
Calcular el salario total de cada empleado, teniendo en cuenta bonificaciones por habilidades especializadas.
Mostrar la información completa de cada empleado, incluyendo sus habilidades.
Gestionar una lista de empleados de diferentes tipos con múltiples habilidades.
Mostrar los proyectos que gestiona cada empleado que tiene la habilidad de gestion de proyectos.

"""

class Empleado:

    def __init__(self, nombre, id_empleado, salario_base):
        self.nombre = nombre
        self.id_empleado = id_empleado
        self.salario_base = salario_base

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}, ID: {self.id_empleado}, Salario: {self.salario_base}")

    def calcular_salario(self):
        return self.salario_base


class HabilidadProgramacion:

    def __init__(self, lenguajes):
        self.lenguajes = lenguajes

    def mostrar_habilidad_programacion(self):
        '''join() es un método de cadena que toma un iterable (una lista es este caso) y devuelve una cadena 
           que es la concatenación de los elementos de la lista, separados por la cadena original.
           En este caso, ', '.join(self.lenguajes) toma la lista de lenguajes (self.lenguajes) y los une en una sola cadena, 
           separando cada lenguaje con una coma y un espacio.
           Ejeemplo si self.lenguajes = ["Python", "JavaScript", "C++"]
           entonces ', '.join(self.lenguajes)  devolverá la cadena "Python, JavaScript, C++"
        '''
        print(f"Lenguajes: {', '.join(self.lenguajes)}")

    def calcular_bonificacion_programacion(self):
        return 500  # Bonificación por habilidad de programación


class HabilidadDiseno:

    def __init__(self, tipos_diseno):
        self.tipos_diseno = tipos_diseno

    def mostrar_habilidad_diseno(self):
        print(f"Diseño: {', '.join(self.tipos_diseno)}")

    def calcular_bonificacion_diseno(self):
        return 700  # Bonificación por habilidad de diseño


class HabilidadGestionProyectos:

    def __init__(self, proyectos_gestionados):
        self.proyectos_gestionados = proyectos_gestionados

    def mostrar_habilidad_gestion(self):
        print(f"Proyectos gestionados: {', '.join(self.proyectos_gestionados)}")

    def calcular_bonificacion_gestion(self):
        return 1000 # Bonificación por habilidad de gestion de proyectos


class EmpleadoProgramadorDisenador(Empleado, HabilidadProgramacion, HabilidadDiseno):

    def __init__(self, nombre, id_empleado, salario_base, lenguajes, tipos_diseno):
        Empleado.__init__(self, nombre, id_empleado, salario_base)
        HabilidadProgramacion.__init__(self, lenguajes)
        HabilidadDiseno.__init__(self, tipos_diseno)

    def mostrar_info(self):
        Empleado.mostrar_info(self)
        HabilidadProgramacion.mostrar_habilidad_programacion(self)
        HabilidadDiseno.mostrar_habilidad_diseno(self)

    def calcular_salario(self):
        return Empleado.calcular_salario(self) + HabilidadProgramacion.calcular_bonificacion_programacion(self) + HabilidadDiseno.calcular_bonificacion_diseno(self)
        #return Empleado.calcular_salario() + HabilidadProgramacion.calcular_bonificacion_programacion() + HabilidadDiseno.calcular_bonificacion_diseno()



class EmpleadoGestorProyectos(Empleado, HabilidadGestionProyectos):

    def __init__(self, nombre, id_empleado, salario_base, proyectos_gestionados):
        Empleado.__init__(self, nombre, id_empleado, salario_base)
        HabilidadGestionProyectos.__init__(self, proyectos_gestionados)

    def mostrar_info(self):
        Empleado.mostrar_info(self)
        HabilidadGestionProyectos.mostrar_habilidad_gestion(self)

    def calcular_salario(self):
        return Empleado.calcular_salario(self) + HabilidadGestionProyectos.calcular_bonificacion_gestion(self)

# Ejemplo de uso
empleado1 = EmpleadoProgramadorDisenador("Ana García", "E001", 3000, ["Python", "JavaScript"], ["UI", "UX"])
empleado2 = EmpleadoGestorProyectos("Juan Perez", "E002", 4000, ["Proyecto A", "Proyecto B"])

empleado1.mostrar_info()
print(f"Salario total: {empleado1.calcular_salario()}")

empleado2.mostrar_info()
print(f"Salario total: {empleado2.calcular_salario()}")
