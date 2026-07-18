import K04_ClaseProfesor as pr


class ProfesorDeCiencias(pr.Profesor):

    def __init__(self, nombre, edad, curso):
        pr.Profesor.__init__(self, nombre, edad, curso)

    def saludo_estudiantes(self):
        print("Hola a todos, hoy es un buen día para aprender ciencias!")
        pr.Profesor.saludo_estudiantes(self)


science_professor =ProfesorDeCiencias('Pedro', 25, 'Quimica')
science_professor.saludo_estudiantes()
    