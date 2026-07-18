class Profesor:
    
    def __init__(self, nombre, edad, curso):
        self.nombre = nombre
        self.edad = edad
        self.curso = curso
        
    def saludo_estudiantes(self):
        print("Bienvenidos a la clase!")


class ProfesorDeCiencias(Profesor):

    def __init__(self, nombre, edad, curso):
        Profesor.__init__(self, nombre, edad, curso)

    def saludo_estudiantes(self):
        print("Hola a todos, hoy es un buen día para aprender ciencias!")
        Profesor.saludo_estudiantes(self)


science_professor =ProfesorDeCiencias('Pedro', 25, 'Quimica')
science_professor.saludo_estudiantes()