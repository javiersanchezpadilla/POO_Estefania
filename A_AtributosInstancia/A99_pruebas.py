class Donut:
 
    def __init__(self, size, calories, flavor):
        self.size = size
        self.calories = calories
        self.flavor = flavor
 
my_donut = Donut("Medium", 125, "Chocolate")
 
print(my_donut.price)
