class Auto:

    COLORES = ['Rojo', 'Verde', 'Amarillo']

    def __init__(self, color, modelo):
        self._color = color
        self._modelo = modelo

    @property
    def color(self):
        return self._color
    
    @color.setter
    def color(self, nuevo_color):
        if isinstance(nuevo_color, str) and nuevo_color.isalpha() and len(nuevo_color) > 4 and nuevo_color in Auto.COLORES:
            self._color = nuevo_color
        else:
            print('Proporcione un color valido')

    @property
    def modelo(self):
        return self._modelo

    @modelo.setter
    def modelo(self, nuevo_modelo):
        if isinstance(nuevo_modelo, int) and nuevo_modelo > 1900:
            self._modelo = nuevo_modelo
        else:
            print('Proporcione un modelo de auto valido debe ser una NÚMERO mayor a 1900')


mi_auto = Auto('Rojo', 2020)
print(f'Mi auto es de color {mi_auto.color}')
print(f'Modelo {mi_auto.modelo}')

mi_auto.color = 'Amarillo'
print(f'Nuevo color {mi_auto.color}')
nuevo_modelo = int(input('Indique el modelo del auto '))
mi_auto.modelo = nuevo_modelo

print(mi_auto.modelo)
