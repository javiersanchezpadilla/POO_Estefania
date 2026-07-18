from K04_ClaseProfesor import Profesor


class ProfesorDeCiencias(Profesor):

    def __init__(self, nombre, edad, curso):
        Profesor.__init__(self, nombre, edad, curso)

    def saludo_estudiantes(self):
        print("Hola a todos, hoy es un buen día para aprender ciencias!")
        Profesor.saludo_estudiantes(self)


science_professor =ProfesorDeCiencias('Pedro', 25, 'Quimica')
science_professor.saludo_estudiantes()
    
