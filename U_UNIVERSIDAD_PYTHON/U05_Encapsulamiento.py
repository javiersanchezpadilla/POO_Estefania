# _atributo     atributo no publico
# __atributo    atributo protegido

# Definimos la clase coche
class Coche:

    def __init__(self, marca, modelo, color):
        self.marca = marca      # Atributo publico
        self._modelo = modelo   # Atributo no publico (protegido)
        self.__color = color    # Atributo privado (protegido)

    # dentro de la clase no es necesario usar los get y set
    # solo basta con referenciar con self
    def conducir(self):
        print(f'''Conduciendo el coche:
        Marca: {self.marca}
        Modelo: {self._modelo}
        Color: {self.__color}''')


# Programa principal
if __name__ == '__main__':
    # Creacion de un primer coche
    coche1 = Coche('Toyota', 'Yaris', 'Azul')
    coche1.conducir()
    # No deberiamos acceder a los atributos que no sean publicos
    coche1.marca = 'Toyota 2'
    coche1._modelo = 'Yaris 2'  # Esto no es una buena practica
    coche1.__color = 'Azul 2'  # igoro la modificacion
    coche1._Coche__color = 'Azul 3'  # Es una mala practica
    coche1.conducir()