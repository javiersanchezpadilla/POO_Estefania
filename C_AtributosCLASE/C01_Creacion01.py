# Creación de los atributos de una clase.
class Dog:

    species = "Canis lupus"

    def __init__ (self, name, age, breed):
        self.name = name
        self.age = age
        self.breed = breed

class Backpack:

    max_num_items = 10

    def __init__(self):
        self.items = []

print(Dog.species)
print(Backpack.max_num_items)