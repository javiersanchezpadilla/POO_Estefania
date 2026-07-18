class Polygon:

    def __init__(self, num_sides, color):
        self.num_sides = num_sides
        self.color = color


class Triangle(Polygon):
    def __init__(self):
        pass

mi_triangulo = Triangle(3, 'Azul')
print(mi_triangulo.num_sides)
print(mi_triangulo.color)
