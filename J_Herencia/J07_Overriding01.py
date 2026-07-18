""" Ahora practicarás cómo llamar a un método de la superclase en la subclase.
    En el editor de código, encontrarás una clase de Professor ya definida.

    class Professor:
        
        def __init__(self, name, age, course):
            self.name = name
            self.age = age
            self.course = course
            
        def greet_students(self):
            print("Welcome to class!")

    Paso 1: definir una clase de ScienceProfessor.
    Paso 2: La clase ScienceProfessor debe ser una subclase de la clase Professor. 
            Implementar esta jerarquía.
    Paso 3: Defina un método greet_students() en la clase ScienceProfessor.
    Paso 4: implemente este método. Debería imprimir la cadena "Hi everyone! It's 
            a great day to study Science!" y luego debería llamar al método 
            greet_students() del Professor (más detalles a continuación).
    Paso 5: cree una instancia de ScienceProfessor y asígnela a una variable 
            denominada science_professor. Puede pasar cualquier argumento para sus atributos.

    EL MÉTODO GREET_STUDENTS

    El cuerpo del método greet_students() de la clase ScienceProfessor debe tener dos líneas:
    Una llamada a la función print() para imprimir la cadena 
    "Hi everyone! It's a great day to study Science!"
    Una llamada al método greet_students() de la clase Professor (la superclase).
    Si llama a este método, el resultado debería ser:

    "Hi everyone! It's a great day to study Science!"
    "Welcome to class!"
"""

class Professor:
    
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course
        
    def greet_students(self):
        print("Welcome to class!")

# Write your code below:
class ScienceProfessor(Professor):

    def __init__(self, name, age, course):
        Professor.__init__(self, name, age, course)

    def greet_students(self):
        print("Hi everyone! It's a great day to study Science!")
        Professor.greet_students(self)


science_professor =ScienceProfessor('Pedro', 25, 'Chemistry')
science_professor.greet_students()