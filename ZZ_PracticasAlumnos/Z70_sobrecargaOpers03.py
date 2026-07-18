class Vector:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, otro_vector):
        return Vector(self.x + otro_vector.x, self.y + otro_vector.y)

    # sobre escritura de un método
    def __str__(self):
        return f"({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = v1 + v2  # Llama a v1.__add__(v2)
print(v3)  # Salida: (6, 8)
