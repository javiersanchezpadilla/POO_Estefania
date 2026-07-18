from K05_ClasePoligono import *


class Cuadrado(Poligono):

    NUM_LADOS = 4

    def __init__(self, longitud_lado, color):
        Poligono.__init__(self, Cuadrado.NUM_LADOS, color)
        self.longitud_lado = longitud_lado

    def encuentra_area(self):
        return self.longitud_lado ** 2
