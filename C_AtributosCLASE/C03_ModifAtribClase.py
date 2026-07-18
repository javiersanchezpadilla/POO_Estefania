class Circle:

    radius = 5

    def __init__(self, color):
        self.color = color


my_circle = Circle("Red")
your_circle = Circle("Green")

print(Circle.radius)
print(my_circle.radius)
print(your_circle.radius)

# MOdificamos el valor del atributo de clase
Circle.radius = 10
print(Circle.radius)
print(my_circle.radius)
print(your_circle.radius)

