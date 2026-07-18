"""Programa base sin modulos"""

class Poligono:

    def __init__(self, num_lados, color):
        self.num_lados = num_lados
        self.color = color

    def describe_poligono(self):
        print(f"Este poligono tiene {self.num_lados} lados y es {self.color}.")


class Triangulo(Poligono):

    NUM_LADOS = 3

    def __init__(self, base, altura, color):
        Poligono.__init__(self, Triangulo.NUM_LADOS, color)
        self.base = base
        self.altura = altura

    def encuentra_area(self):
        return (self.base * self.altura) / 2


class Cuadrado(Poligono):

    NUM_LADOS = 4

    def __init__(self, longitud_lado, color):
        Poligono.__init__(self, Cuadrado.NUM_LADOS, color)
        self.longitud_lado = longitud_lado

    def encuentra_area(self):
        return self.longitud_lado ** 2

        
mi_triangulo = Triangulo(10, 20, 'Azul')
mi_triangulo.describe_poligono()
print('El area de mi triangulo es: ', mi_triangulo.encuentra_area())

mi_cuadro = Cuadrado(4, 'Verde')
mi_cuadro.describe_poligono()
print('El area de mi cuadrado es :', mi_cuadro.encuentra_area())
