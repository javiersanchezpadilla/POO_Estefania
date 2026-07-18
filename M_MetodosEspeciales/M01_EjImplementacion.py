class Coordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def add_(self, other):
        """Add two Coordinate objects. """
        return Coordinate(self.x + other.x, self.y + other.y)
    
    def __str__(self):
        return f"({self.x}, {self.y})"
    