class Alumno:

    CARRERAS = ['ISC', 'IEM', 'ARQ']

    def __init__(self, matricula, nombre, carrera, semestre, edad):
        self._matricula = matricula
        self._nombre = nombre
        self._carrera = carrera
        self._semestre = semestre
        self._edad = edad
        