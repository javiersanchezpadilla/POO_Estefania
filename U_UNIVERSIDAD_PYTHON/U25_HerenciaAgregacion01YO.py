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


# TAREAS:
# Cada tarea tiene un título, una descripción, un estado (pendiente, en progreso, completada) 
# y una prioridad (baja, media, alta).

class Tareas:

    def __init__(self, titulo, descripcion, prioridad):
        self.titulo = titulo
        self.desripcion = descripcion
        self.prioridad = prioridad      # baja, media, alta
        self.estado = 'pendiente'       # pendiente, en progreso, completada

    def mostrar_info(self):
        print(f'Titulo:               {self.titulo}')
        print(f'Descripcion:          {self.desripcion}')
        print(f'Prioridad:            {self.prioridad}')
        print(f'Estado:               {self.estado}')

    def cambiar_estado(self, nuevo_estado):
        self.estado = nuevo_estado

# TAREAS: Existen diferentes tipos de tareas:

# Tarea de desarrollo: Además de la información básica, tiene un lenguaje de programación asociado.
# Tarea de diseño: Además de la información básica, tiene un tipo de diseño (UI, UX, gráfico).
# Tarea de prueba: Además de la información básica, tiene un tipo de prueba (unitaria, integración, sistema).
# Cada tarea debe tener métodos para cambiar su estado y mostrar su información completa.

class TareaDesarrollo(Tareas):
    def __init__(self, titulo, descripcion, prioridad, lenguaje_de_programacion):
        super().__init__(titulo, descripcion, prioridad)
        self.lenguaje_de_programacion = lenguaje_de_programacion

    def mostrar_info(self):
        super().mostrar_info()
        print(f'Lenguaje programacion {self.lenguaje_de_programacion}')


class TareaDisenio(Tareas):
    def __init__(self, titulo, descripcion, prioridad, tipo_de_disenio):
        super().__init__(titulo, descripcion, prioridad)
        self.tipo_de_disenio = tipo_de_disenio

    def mostrar_info(self):
        super().mostrar_info()
        print(f'Tipo de diseño        {self.tipo_de_disenio}')


class TareaPruebas(Tareas):
    def __init__(self, titulo, descripcion, prioridad, tipo_de_prueba):
        super().__init__(titulo, descripcion, prioridad)
        self.tipo_de_prueba = tipo_de_prueba

    def mostrar_info(self):
        super().mostrar_info()
        print(f'Tipo de prueba        {self.tipo_de_prueba}')


# ROYECTOS:
# Cada proyecto tiene un nombre, una descripción y una lista de tareas asociadas.
# Un proyecto puede contener tareas de diferentes tipos.
# El sistema debe permitir agregar tareas a un proyecto, eliminar tareas de un proyecto y mostrar la 
# información completa del proyecto, incluyendo todas sus tareas.
    
class Proyectos:

    def __init__(self, nombre, descripcion):
        self.nombre = nombre
        self.descripcion = descripcion
        self.lista_de_tareas = []

    def agregar_tarea(self, nueva_tarea):
        self.lista_de_tareas.append(nueva_tarea)

    def eliminar_tarea(self, tarea_a_borrar):
        self.lista_de_tareas.remove(tarea_a_borrar)

    def mostrar_info(self):
        print(f"Proyecto:    {self.nombre}")
        print(f"Descripción: {self.descripcion}")
        print("Tareas:")
        for tarea in self.lista_de_tareas:
            tarea.mostrar_info()
            print("-" * 20)


# GESTIÓN:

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
            for tarea in proyecto.lista_de_tareas:
                if tarea.estado == "pendiente":
                    print(f"Proyecto: {proyecto.nombre}, Tarea: {tarea.titulo}")



# Ejemplo de uso
proyecto1 = Proyectos("Desarrollo web", "Creación de un sitio web")
tarea1 = TareaDesarrollo("Backend", "Desarrollar la API", "alta", "Python")
tarea2 = TareaDisenio("UI", "Diseñar la interfaz de usuario", "media", "UI")
proyecto1.agregar_tarea(tarea1)
proyecto1.agregar_tarea(tarea2)

proyecto2 = Proyectos("Pruebas", "Realizar pruebas de la aplicación")
tarea3 = TareaPruebas("Pruebas unitarias", "Escribir pruebas unitarias", "alta", "unitaria")
proyecto2.agregar_tarea(tarea3)

gestion = GestionProyectos()
gestion.agregar_proyecto(proyecto1)
gestion.agregar_proyecto(proyecto2)

proyecto1.mostrar_info()
proyecto2.mostrar_info()

gestion.mostrar_tareas_pendientes()