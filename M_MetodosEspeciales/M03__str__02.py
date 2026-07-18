class Estudiante:

    def __init__(self, estudiante_id, nombre, edad, carrera):
        self.estudiante_id = estudiante_id
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def __str__(self):
        return f"Estudiante {self.estudiante_id}"\
               f" | Control {self.estudiante_id}"\
               f" | Edad {self.edad}"\
               f" | carrera {self.carrera}"
    

estudiante = Estudiante("25320109", "Pedor Perez", 21, "Contador Público")
print(estudiante)


