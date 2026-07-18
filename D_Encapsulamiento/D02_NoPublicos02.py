class Automobil:

    car_id = 1

    def __init__(self, modelo, color, puertas):
        self._id = Automobil.car_id
        self.modelo = modelo
        self.color = color
        self.puertas = puertas
        Automobil.car_id += 1


mi_carro = Automobil(2020, 'Rojo', 4)
tu_carro = Automobil(2024, 'Blanco', 2)

print(mi_carro._id)
print(tu_carro._id)
