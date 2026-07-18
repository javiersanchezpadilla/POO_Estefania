""" En este programa se sobrecarga el operador de suma
    se crean dos instancias de la clase Point2D y la 
    tercer instalcia se crea a partir de la suma de los
    dos objetos puntA + puntoB"""

class Point2D:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        new_x = self.x + other.x
        new_y = self.y + other.y
        return Point2D(new_x, new_y)
    
    def __str__(self):
        return f"({self.x}, {self.y})"
    

puntoA = Point2D(5, 6)
print(type(puntoA))
print(puntoA)

puntoB = Point2D(2, 3)
print(type(puntoB))
print(puntoB)

puntoC = puntoA + puntoB
print(type(puntoC))
print(puntoC)
