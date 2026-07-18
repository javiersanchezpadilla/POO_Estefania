class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def mostrar_informacion(self):
        print(f"Marca: {self.marca}, Modelo: {self.modelo}")


class Coche(Vehiculo):
    def __init__(self, marca, modelo, numero_puertas):
        super().__init__(marca, modelo)  # Llama al constructor de la superclase
        self.numero_puertas = numero_puertas

    def mostrar_informacion(self):  # Sobreescribe el método de la superclase
        super().mostrar_informacion()
        print(f"Número de puertas: {self.numero_puertas}")


class Moto(Vehiculo):
    def __init__(self, marca, modelo, cilindrada):
        super().__init__(marca, modelo)
        self.cilindrada = cilindrada

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Cilindrada: {self.cilindrada}")


# Ejemplo de uso
coche = Coche("Toyota", "Corolla", 4)
moto = Moto("Honda", "CBR", 600)

coche.mostrar_informacion()
moto.mostrar_informacion()
