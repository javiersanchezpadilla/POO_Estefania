class Backpack:

    def __init__(self, color, tamanio):
        self.color = color
        self.tamanio = tamanio


a = Backpack('Amarillo', 'Grande')
b = Backpack('Blanco', 'Mediano')
c = Backpack('Rojo', 'Pequeño')
d = Backpack('Morado', 'Grande')

mis_bolsas = [a, b, c, d]

for bolsa in mis_bolsas:
    print(f'Los valores son: Color: {bolsa.color}, Tamaño: {bolsa.tamanio}')


