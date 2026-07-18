class Alumno:
    CARRERAS = {'ISC', 'IEM', 'ARQ'}
    
    def __init__(self, matricula, nombre, carrera, semestre, edad):
        if carrera not in self.CARRERAS:
            raise ValueError("Carrera no válida. Opciones: ISC, IEM, ARQ.")
        if not (1 <= semestre <= 12):
            raise ValueError("Semestre debe estar entre 1 y 12.")
        if not (0 < edad < 50):
            raise ValueError("Edad debe estar entre 17 y 49 años.")
        
        self.matricula = matricula
        self.nombre = nombre
        self.carrera = carrera
        self.semestre = semestre
        self.edad = edad
    
    def __str__(self):
        return f"{self.matricula} - {self.nombre} - {self.carrera} - Semestre: {self.semestre} - Edad: {self.edad}"

class Universidad:
    def __init__(self, nombre):
        self.nombre = nombre
        self.estudiantes = []
    
    def agregar_estudiante(self, estudiante):
        if isinstance(estudiante, Alumno):
            self.estudiantes.append(estudiante)
        else:
            raise ValueError("Solo se pueden agregar objetos de tipo Alumno.")
    
    def listar_estudiantes(self):
        return "\n".join(str(estudiante) for estudiante in self.estudiantes)

estudiantes = [
    Alumno("A001", "Juan Pablo", "ISC", 3, 20),
    Alumno("A002", "Emir García", "IEM", 5, 22),
    Alumno("A003", "Fransheska Rayón", "ARQ", 2, 19),
    Alumno("A004", "Ian Eduardo", "ISC", 6, 21),
    Alumno("A005", "Edson Fernandez", "IEM", 4, 23)
]

universidad = Universidad("Universidad Nacional")
for estudiante in estudiantes:
    universidad.agregar_estudiante(estudiante)

print(universidad.listar_estudiantes())