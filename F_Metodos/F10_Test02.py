""" Now you'll practice how to define and call a method on an instance.
    In the code editor, you will find a Circle class already defined.
    Step 1: Define a find_area() method in the Circle class.
    Step 2: This method should return the area of the instance that called the method. It should calculate the area using the PI class attribute and the value of the radius of the instance.
    Step 3: Call this method on the blue_circle instance. This instance is already defined in the exercise.py file.
    Step 4: Assign the value returned by the method to a variable named area.
"""

class Circle:
    
    PI = 3.1416
    
    def __init__(self, radius, color):
        self.radius = radius
        self.color = color
        
    # Define your method below:
    def find_area(self):
        return Circle.PI * self.radius * self.radius


blue_circle = Circle(15, "Blue")
# Write your code below:
area = blue_circle.find_area()
print(area)
