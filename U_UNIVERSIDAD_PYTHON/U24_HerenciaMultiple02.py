class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_info_persona(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad}")

class Empleado:
    def __init__(self, salario, puesto):
        self.salario = salario
        self.puesto = puesto

    def mostrar_info_empleado(self):
        print(f"Salario: {self.salario}, Puesto: {self.puesto}")

class EmpleadoCompleto(Persona, Empleado):
    def __init__(self, nombre, edad, salario, puesto):
        Persona.__init__(self, nombre, edad)
        Empleado.__init__(self, salario, puesto)

    def mostrar_info_completa(self):
        self.mostrar_info_persona()
        self.mostrar_info_empleado()

# Ejemplo de uso
empleado = EmpleadoCompleto("Ana García", 30, 5000, "Desarrollador")
empleado.mostrar_info_completa()