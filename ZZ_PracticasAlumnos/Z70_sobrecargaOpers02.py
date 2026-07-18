# para poder hacer esto objeto1 + objeto2 se requiere sobrecargar el operador +

class Persona:

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    # se manda a llamar de forma automatica 
    # al sobrecargar el operador de suma internamente hace lo siguiente
    # obj1 + obj2    =   obj1.__add__(obj2)
    def __add__(self, el_otro_objeto):
        return self.nombre + ' ' + el_otro_objeto.nombre
    
    def __sub__(self, el_otro_objeto):
        return self.edad - el_otro_objeto.edad
    

persona1 = Persona('Carlos', 50)
persona2 = Persona('Alicia', 10)

print(persona1 + persona2)
print(persona1 - persona2)