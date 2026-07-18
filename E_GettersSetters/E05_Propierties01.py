class Dog:

    def __init__(self, age):
        self._age = age

    def get_age(self):
        print('Calling the Getter')
        return self._age
    
    def set_age(self, new_age):
        print('Calling the Setter')
        if isinstance(new_age, int) and 0 < new_age < 30:
            self._age = new_age
        else:
            print("Por favor introduzca una edad valida")
            
    # Dentro de la funcion property primero se define el getter y despues el setter
    age = property (get_age, set_age)

    def __str__(self):
        return f'Instancia de la clase perro con edad {self._age}'

my_dog = Dog(20)
print(f'LA edad de mi perro es {my_dog.age}')

print('Y dentro de un año mi perro tendrá:')
my_dog.age += 1

print(f'Esta nueva edad {my_dog.age} años')
print(my_dog)
