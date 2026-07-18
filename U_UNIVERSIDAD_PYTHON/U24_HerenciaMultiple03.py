class Mamifero:
    def amamantar(self):
        print("Amamantando crías")

class Ave:
    def volar(self):
        print("Volando")

class Murcielago(Mamifero, Ave):
    def __init__(self, nombre):
        self.nombre = nombre

# Ejemplo de uso
murcielago = Murcielago("Batman")
murcielago.amamantar()
murcielago.volar()