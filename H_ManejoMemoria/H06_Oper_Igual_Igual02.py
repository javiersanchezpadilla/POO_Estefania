class Dog:
	
    def __init__(self, age):
        self.age = age
 
		
my_dog = Dog(5)
your_dog = Dog(5)
 
print(my_dog == your_dog)  # False
print(my_dog == my_dog)  # True
print(your_dog == your_dog)  # True
print(your_dog == my_dog)  # False
