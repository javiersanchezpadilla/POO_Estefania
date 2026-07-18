""" Dado que la clase Triangulo no tiene metodo __init__ entonces
    de forma automatica ejecuta el metodo __init__ de la superclase
"""

class Poligono:

    def __init__(self, num_lados, color):
        self.num_lados = num_lados
        self.color = color


class Triangulo(Poligono):

    NUM_LADOS = 3

    def __init__(self, base, altura, color):
        Poligono.__init__(self, Triangulo.NUM_LADOS, color)
        self.base = base
        self.altura = altura


mi_triangulo = Triangulo(10, 20, 'Azul')
print(mi_triangulo.num_lados)       # 3
print(mi_triangulo.color)           # Azul
print(mi_triangulo.base)            # 10
print(mi_triangulo.altura)          # 20
