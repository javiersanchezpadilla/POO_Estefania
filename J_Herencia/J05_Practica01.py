""" Paso 1: Defina una clase de Carro que herede de la clase de Vehículo.
    Paso 2: agregue estos atributos de instancia a la clase Carro de modo que solo las 
            instancias de esta clase tengan estos atributos: num_doors, is_electric.
    Paso 3: agregue un atributo de clase default_speed a la clase Car.
    Paso 4: crea una instancia de Car y asígnala a la variable my_car. 
            Puede elegir cualquier valor (que tenga sentido en este contexto) como argumento.

class Vehicle:
    
    def __init__(self, color, speed, fuel_type):
        self.color = color
        self.speed = speed  # In Km/h
        self.fuel_type = fuel_type
"""

class Vehicle:
    
    def __init__(self, color, speed, fuel_type):
        self.color = color
        self.speed = speed  # In Km/h
        self.fuel_type = fuel_type


class Car(Vehicle):

    default_speed = 40

    def __init__(self, color, fuel_type, num_doors=4, is_electric=False):
        Vehicle.__init__(self, color, Car.default_speed, fuel_type)
        self.num_doors = num_doors
        self.is_electric = is_electric

    
my_car = Car('White', 'Premium')
