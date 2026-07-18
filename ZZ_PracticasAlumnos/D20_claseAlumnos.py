class Mochila:

    COLORES = ['Rojo', 'Azul', 'Amarillo']

    def __init__(self, color, marca):
        self._articulos = []
        self._color = color
        self._marca = marca

    def get_color(self):
        return self._color
    
    def set_color(self, new_color):
        if isinstance(new_color, str) and new_color in Mochila.COLORES:
            self._color = new_color
        else:
            print('Proporcione un color valido')

    color = property(get_color, set_color)
    
    def get_marca(self):
        return self._marca
    
    def set_marca(self, new_marca):
        if isinstance(new_marca, str):
            self._marca = new_marca



mi_bolsa = Mochila('Rojo', 'Azus')

print(mi_bolsa.color)
mi_bolsa.color = 'Cafe'
print(mi_bolsa.color)
# print(mi_bolsa.get_color())
# print(mi_bolsa.get_marca())

# print(mi_bolsa.get_color())

# mi_bolsa.set_color('morado')
# print(mi_bolsa.get_color())

