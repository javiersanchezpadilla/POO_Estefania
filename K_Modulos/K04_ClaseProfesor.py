class Profesor:
    """ Esta clase permitirá definir a un profesor"""
    
    def __init__(self, nombre, edad, curso):
        self.nombre = nombre
        self.edad = edad
        self.curso = curso
        
    def saludo_estudiantes(self):
        print("Bienvenidos a la clase!")


# Esta es solo una prueba local para ejecucion aislada
if __name__ == '__main__':
    prof = Profesor('Carlos', 23, 'Matematicas')
    prof.saludo_estudiantes()
    