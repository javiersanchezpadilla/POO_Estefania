""" LA funcion property nos permite acceder como si estuieramos afectando
    directamente el atributo, se debe definir asi
    nombre_accesible_desde_afuera = property (metodo_GET, metodo_SET) """

# Definimos la clase coche
class Coche:

    def __init__(self, marca, modelo, color):
        self._marca = marca # Atributo protegido
        self._modelo = modelo # Atributo protegido
        self._color = color # Atributo protegido

    def conducir(self):
        print(f'''Conduciendo el coche:
        Marca: {self._marca}
        Modelo: {self._modelo}
        Color: {self._color}''')

    def get_marca(self):
        return self._marca

    def set_marca(self, marca):
        self._marca = marca

    # esto quiere decir que accederemos desde afuera con el nombre marca
    # para imprimir la marca o modificar la marca
    marca = property(get_marca, set_marca)  

    def get_modelo(self):
        return self._modelo

    def set_modelo(self, modelo):
        self._modelo = modelo

    # esto quiere decir que accederemos desde afuera con el nombre modelo
    # para imprimir el modelo o cambiar el modelo
    modelo = property(get_modelo, set_modelo)

    def get_color(self):
        return self._color

    def set_color(self, color):
        self._color = color

    # Esto quiere decir que accederemos desde afuera con el nombre colorin_colorado
    # para consultar el color o cambiar el color, lo correcto o mas bien
    # la buena practica es nombrarlos igual que el atributo, esto es debio ser color
    color_perron = property(get_color, set_color)


# Programa principal
if __name__ == '__main__':
    # Creacion de un primer coche
    coche1 = Coche('Toyota', 'Yaris', 'Azul')
    coche1.conducir()
    
    # No deberiamos acceder a los atributos que no sean publicos
    coche1.marca = 'Toyota 2'
    coche1.modelo = 'Yaris 2'
    coche1.color_perron = 'Azul 2'

    coche1.conducir()