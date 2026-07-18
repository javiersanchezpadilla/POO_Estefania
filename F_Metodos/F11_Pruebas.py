class Alumno:

    # Definimos una variable de clase que contiene las carreras disponibles
    Carrera = ['ISC', 'IEM', 'ARG']

    # Definimos el constructor de la clase, que se llama cuando se crea un objeto

    def __init__(self, nombre, carrera, semestre, edad, matricula):
        self._nombre = nombre
        self._carrera = carrera
        self._semestre = semestre
        self._edad = edad
        self._matricula = matricula

    # Definimos métodos getter para obtener los valores de los atributos

    def __str__(self):
        return f"Nombre: {self._nombre}\nCarrera: {self._carrera}\nSemestre: {self._semestre}\nEdad: {self._edad}\nMatricula: {self._matricula}"

    def get_nombre(self):
        return self.nombre

    def get_carrera(self):
        return self.carrera

    def get_semestre(self):
        return self.semestre

    def get_edad(self):
        return self.edad

    def get_matricula(self):
        return self.matricula
    
    # Definimos métodos setter para modificar los valores de los atributos
    def set_nombre(self, nuevo_nombre):
        self.nombre = nuevo_nombre

    def set_carrera(self, nueva_carrera):
        if nueva_carrera in Alumno.Carrera:
            self.carrera = nueva_carrera
        else:
            print("Carrera no válida")

    def set_semestre(self, nuevo_semestre):
        self.semestre = nuevo_semestre

    def set_edad(self, nueva_edad):
        self.edad = nueva_edad

    def set_matricula(self, nueva_matricula):
        self.matricula = nueva_matricula
       
       

#Creamos un objeto de la clase Alumno y Imprimimos el objeto
alumno1 = Alumno("José Luis Odriozola", "ISC", 2, 18, "23024001")
print(alumno1) 

