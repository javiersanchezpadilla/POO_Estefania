class Building:
 
    def __init__(self, num_floors, num_apartments, has_elevators):
        self.num_floors = num_floors
        self.num_apartments = num_apartments
        self.has_elevators = has_elevators
 
		
a = Building(10, 20, True)
b = Building(15, 15, True)
 
# Output?
print(a is b)