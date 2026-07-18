class Circle:

    VALID_COLORS = ("Red", "Blue", "Green")

    def __init__(self, radius, color):
        self._radius = radius
        self._color = color

    def get_radius(self):
        return self._radius
    
    def set_radius(self, new_radius):
        if isinstance(new_radius, int) and new_radius >0:
            self._radius = new_radius
        else:
            print("Please enter a valid radius")

    radius = property (get_radius, set_radius)

    def get_color(self):
        return self._color
    
    def set_color(self, new_color):
        if new_color in Circle.VALID_COLORS:
            self._color = new_color
        else:
            print("Please enter a valid color")

    color = property(get_color, set_color)



My_circle = Circle(10, "Blue")
print(My_circle.radius)
My_circle.radius = 20
print(My_circle.radius)
My_circle.radius = 0
print(My_circle.radius)

print(My_circle.color)
My_circle.color="Yellow"
print(My_circle.color)
My_circle.color="Green"
print(My_circle.color)

