class Auto:

    COLORES = ['Rojo', 'Verde', 'Amarillo']

    def __init__(self, color, modelo):
        self._color = color
        self._modelo = modelo

    def get_color(self):
        return self._color
    
    def set_color(self, nuevo_color):
        if isinstance(nuevo_color, str) and nuevo_color.isalpha() and len(nuevo_color) > 4 and nuevo_color in Auto.COLORES:
            self._color = nuevo_color
        else:
            print('Proporcione un color valido')

    color = property(get_color, set_color)

    def get_modelo(self):
        return self._modelo

    def set_modelo(self, nuevo_modelo):
        if isinstance(nuevo_modelo, int) and nuevo_modelo > 1900:
            self._modelo = nuevo_modelo
        else:
            print('Proporcione un modelo de auto valido debe ser una NÚMERO mayor a 1900')

    modelo = property(get_modelo, set_modelo)


mi_auto = Auto('Rojo', 2020)
print(f'Mi auto es de color {mi_auto.color}')
print(f'Modelo {mi_auto.modelo}')

mi_auto.set_color('Amarillo')
print(f'Nuevo color {mi_auto.color}')
nuevo_modelo = int(input('Indique el modelo del auto '))
mi_auto.modelo = nuevo_modelo

print(mi_auto.modelo)
