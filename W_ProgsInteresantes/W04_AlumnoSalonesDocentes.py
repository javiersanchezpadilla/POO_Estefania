class Alumno:
    Carrera = ['ISC', 'IEM', 'ARG']
    
    def __init__(self, nombre, carrera, semestre, edad, matricula):
        self._nombre = nombre 
        self._carrera = carrera
        self._semestre = semestre 
        self._edad = edad 
        self._matricula = matricula

    def get_nombre(self):
        return self._nombre

    def set_nombre(self, nuevo_nombre):
        if isinstance(nuevo_nombre, str) and nuevo_nombre.isalpha() and len(nuevo_nombre) <= 100:
            self._nombre = nuevo_nombre 
        else:
            print('Nombre no válido') 
    
    def get_carrera(self): 
        return self._carrera
    
    def set_carrera(self, nueva_carrera):
        if isinstance(nueva_carrera, str) and nueva_carrera in ['ISC', 'IEM', 'ARG']:
            self._carrera = nueva_carrera
        else:
            print('Carrera no válida. Debe ser ISC, IEM o ARG.')

    def get_semestre(self):
        return self._semestre
    
    def set_semestre(self, nuevo_semestre):
        if isinstance(nuevo_semestre, int) and 1 <= nuevo_semestre <= 12:
            self._semestre = nuevo_semestre  # Cambié de self._carrera a self._semestre
        else: 
            print('Semestre erróneo')

    def get_edad(self):
        return self._edad
    
    def set_edad(self, nueva_edad):
        if isinstance(nueva_edad, int) and 16 <= nueva_edad <= 99:
            self._edad = nueva_edad  # Cambié de self._carrera a self._edad
        else: 
            print('Edad no válida')

    def get_matricula(self):
        return self._matricula
    
    def set_matricula(self, nueva_matricula):
        if isinstance(nueva_matricula, str) and re.fullmatch(r"[A-Z]\d{7,9}", nueva_matricula):
            self._matricula = nueva_matricula
        else:
            print('Matrícula inválida: debe empezar con una letra mayúscula seguida de 7 a 9 dígitos')

#Valores válidos
alumno = Alumno('Juan', 'ISC', 3, 20, 'A1234567')
print(f'Nombre: {alumno.get_nombre()}')
print(f'Carrera: {alumno.get_carrera()}')
print(f'Semestre: {alumno.get_semestre()}')
print(f'Edad: {alumno.get_edad()}')
print(f'Matrícula: {alumno.get_matricula()}')

# Valores inválidos
alumno.set_nombre('123Juan')  
alumno.set_carrera('MEC') 
alumno.set_semestre(15)  
alumno.set_edad(120) 
alumno.set_matricula('123456789')