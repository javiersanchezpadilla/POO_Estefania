class Car:

    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year


my_car = Car("Porshe", "911 Carrera", 2020)

# al ser atributos oublicos podemos aceder 
# libremente a ellos

print(f'Marca {my_car.brand}')
print(f'Modelo {my_car.model}')
my_car.year = 3025
print(f'Año {my_car.year}')