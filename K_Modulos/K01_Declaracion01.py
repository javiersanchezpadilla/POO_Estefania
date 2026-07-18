import math
import random

class Circle:

    def __init__(self, radius):
        self.radius = radius

    def find_area_circle(self):
        return math.pi * self.radius ** 2
    
    
class Die:

    def __init__(self, value):
        self.value = value

    def roll_die(self):
        random_value = random.randint(1, 6)
        self.value = random_value