class Vehiculo:

    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def muestra_informacion(self):
        print(f'Vehiuclo {self.marca}, modelo {self.modelo}')

        
class Coche(Vehiculo):

    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas

    def muestra_informacion(self):
        super().muestra_informacion()
        print(f'Puertas {self.puertas}')

class Moto(Vehiculo):

    def __init__(self, marca, modelo, cilindros):
        super().__init__(marca, modelo)
        self.cilindros = cilindros

       

carro01 = Vehiculo('Ford', 'GTY')
print(carro01.muestra_informacion())

cochecito = Coche('Chevrolet', 'Chevy', 4)
cochecito.muestra_informacion()
