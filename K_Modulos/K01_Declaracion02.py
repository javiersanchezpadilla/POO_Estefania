from math import pi


class Circle:

    def __init__(self, radius):
        self.radius = radius

    def find_area_circle(self):
        # return math.pi * self.radius ** 2
        return pi * self.radius ** 2
    
