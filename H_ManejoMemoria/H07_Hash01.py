class Dog:
	
    def __init__(self, age):
        self.age = age
 
		
my_dog = Dog(5)
your_dog = Dog(5)

print(hash(my_dog))     # -2143773140
print(hash(your_dog))   #  3710489
