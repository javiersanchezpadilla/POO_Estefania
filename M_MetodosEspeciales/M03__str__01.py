class Point2D:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"
    
mi_punto = Point2D(10, 30)
print(mi_punto)

