""" Tal vez queramos que nuestro Perro tenga un parámetro extra en el constructor, 
    como podría ser el dueño. Para realizar esto tenemos dos alternativas:

    Podemos crear un nuevo __init__ y guardar todas las variables una a una.
    O podemos usar super() para llamar al __init__ de la clase padre que ya aceptaba 
    la especie y edad, y sólo asignar la variable nueva manualmente."""

class Animal:
    def __init__(self, especie, edad):
        self.especie = especie
        self.edad = edad

    # Método genérico pero con implementación particular
    def hablar(self):
        print('Hacer ruidos extraños')

    # Método genérico pero con implementación particular
    def moverse(self):
        print('Caminar')

    # Método genérico con la misma implementación
    def describeme(self):
        print("Soy un Animal del tipo", type(self).__name__)


# Perro hereda de Animal
class Perro(Animal):
    def __init__(self, especie, edad, dueño):
        
        # Alternativa 1
        # self.especie = especie
        # self.edad = edad
        # self.dueño = dueño

        # Alternativa 2
        super().__init__(especie, edad)
        self.dueño = dueño


mi_perro = Perro('mamífero', 7, 'Luis')

print(mi_perro.especie)
print(mi_perro.edad)
print(mi_perro.dueño)

