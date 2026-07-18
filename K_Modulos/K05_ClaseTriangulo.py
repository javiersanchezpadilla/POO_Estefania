from K05_ClaseCuadrado import *


class Triangulo(Poligono):

    NUM_LADOS = 3

    def __init__(self, base, altura, color):
        Poligono.__init__(self, Triangulo.NUM_LADOS, color)
        self.base = base
        self.altura = altura

    def encuentra_area(self):
        return (self.base * self.altura) / 2
