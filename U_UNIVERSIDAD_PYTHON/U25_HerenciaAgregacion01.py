"""
Enunciado del problema: Sistema de gestión de proyectos y tareas
Una empresa de desarrollo de software necesita un sistema para gestionar sus proyectos y las tareas 
asociadas a cada proyecto. El sistema debe cumplir con los siguientes requisitos:

TAREAS:
Cada tarea tiene un título, una descripción, un estado (pendiente, en progreso, completada) 
y una prioridad (baja, media, alta).

Existen diferentes tipos de tareas:
Tarea de desarrollo: Además de la información básica, tiene un lenguaje de programación asociado.
Tarea de diseño: Además de la información básica, tiene un tipo de diseño (UI, UX, gráfico).
Tarea de prueba: Además de la información básica, tiene un tipo de prueba (unitaria, integración, sistema).
Cada tarea debe tener métodos para cambiar su estado y mostrar su información completa.

PROYECTOS:
Cada proyecto tiene un nombre, una descripción y una lista de tareas asociadas.
Un proyecto puede contener tareas de diferentes tipos.
El sistema debe permitir agregar tareas a un proyecto, eliminar tareas de un proyecto y mostrar la 
información completa del proyecto, incluyendo todas sus tareas.

GESTIÓN:
El sistema debe permitir crear y gestionar proyectos y tareas de diferentes tipos.
Debe ser posible mostrar un resumen de todas las tareas pendientes en todos los proyectos.
"""

# DEFINICION DE LAS TAREAS

class Tarea:
    def __init__(self, titulo, descripcion, prioridad):
        self.titulo = titulo
        self.descripcion = descripcion
        self.prioridad = prioridad                  # baja, media, alta
        self.estado = "pendiente"                   # pendiente, en progreso, completada

    def cambiar_estado(self, nuevo_estado):
        self.estado = nuevo_estado

    def mostrar_info(self):
        print(f"Título: {self.titulo}")
        print(f"Descripción: {self.descripcion}")
        print(f"Prioridad: {self.prioridad}")
        print(f"Estado: {self.estado}")


# DEFINICION DE LOS TIPOS DE TAREAS

# Tarea de desarrollo: Además de la información básica, tiene un lenguaje de programación asociado.
# Tarea de diseño: Además de la información básica, tiene un tipo de diseño (UI, UX, gráfico).
# Tarea de prueba: Además de la información básica, tiene un tipo de prueba (unitaria, integración, sistema).
# Cada tarea debe tener métodos para cambiar su estado y mostrar su información completa.

class TareaDesarrollo(Tarea):
    """ Además de la información básica, tiene un lenguaje de programación asociado. 
        Cada tarea debe tener métodos para cambiar su estado y mostrar su información completa. """


    def __init__(self, titulo, descripcion, prioridad, lenguaje):
        super().__init__(titulo, descripcion, prioridad)
        self.lenguaje = lenguaje

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Lenguaje: {self.lenguaje}")

class TareaDiseno(Tarea):
    """ Además de la información básica, tiene un tipo de diseño (UI, UX, gráfico) 
        Cada tarea debe tener métodos para cambiar su estado y mostrar su información completa. """

    def __init__(self, titulo, descripcion, prioridad, tipo_diseno):
        super().__init__(titulo, descripcion, prioridad)
        self.tipo_diseno = tipo_diseno

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Tipo de diseño: {self.tipo_diseno}")

class TareaPrueba(Tarea):
    """ Además de la información básica, tiene un tipo de prueba (unitaria, integración, sistema)
        Cada tarea debe tener métodos para cambiar su estado y mostrar su información completa. """

    def __init__(self, titulo, descripcion, prioridad, tipo_prueba):
        super().__init__(titulo, descripcion, prioridad)
        self.tipo_prueba = tipo_prueba

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Tipo de prueba: {self.tipo_prueba}")


# DEFINICION DE LOS PROYECTOS.

# Cada proyecto tiene un nombre, una descripción y una lista de tareas asociadas.
# Un proyecto puede contener tareas de diferentes tipos.
# El sistema debe permitir agregar tareas a un proyecto, eliminar tareas de un proyecto y mostrar la 
# información completa del proyecto, incluyendo todas sus tareas.
class Proyecto:
    def __init__(self, nombre, descripcion):
        self.nombre = nombre
        self.descripcion = descripcion
        self.tareas = []

    def agregar_tarea(self, tarea):
        self.tareas.append(tarea)

    def eliminar_tarea(self, tarea):
        self.tareas.remove(tarea)

    def mostrar_info(self):
        print(f"Proyecto: {self.nombre}")
        print(f"Descripción: {self.descripcion}")
        print("Tareas:")
        for tarea in self.tareas:
            tarea.mostrar_info()
            print("-" * 20)

# DEFINICION PARA LA GESTION DE LOS PROYECTOS

# El sistema debe permitir crear y gestionar proyectos y tareas de diferentes tipos.
# Debe ser posible mostrar un resumen de todas las tareas pendientes en todos los proyectos.

class GestionProyectos:
    def __init__(self):
        self.proyectos = []

    def agregar_proyecto(self, proyecto):
        self.proyectos.append(proyecto)

    def mostrar_tareas_pendientes(self):
        print("Tareas pendientes en todos los proyectos:")
        for proyecto in self.proyectos:
            for tarea in proyecto.tareas:
                if tarea.estado == "pendiente":
                    print(f"Proyecto: {proyecto.nombre}, Tarea: {tarea.titulo}")

# Ejemplo de uso
proyecto1 = Proyecto("Desarrollo web", "Creación de un sitio web")
tarea1 = TareaDesarrollo("Backend", "Desarrollar la API", "alta", "Python")
tarea2 = TareaDiseno("UI", "Diseñar la interfaz de usuario", "media", "UI")
proyecto1.agregar_tarea(tarea1)
proyecto1.agregar_tarea(tarea2)

proyecto2 = Proyecto("Pruebas", "Realizar pruebas de la aplicación")
tarea3 = TareaPrueba("Pruebas unitarias", "Escribir pruebas unitarias", "alta", "unitaria")
proyecto2.agregar_tarea(tarea3)

gestion = GestionProyectos()
gestion.agregar_proyecto(proyecto1)
gestion.agregar_proyecto(proyecto2)

proyecto1.mostrar_info()
proyecto2.mostrar_info()

gestion.mostrar_tareas_pendientes()