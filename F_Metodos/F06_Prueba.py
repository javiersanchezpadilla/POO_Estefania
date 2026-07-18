# class SchoolBus:
 
#     def __init__(self, color):
#         self._color = color
	
#     def welcome_student(self, student_name):
#         print(f"Hello {student_name}, how are you today?")
 
        
# bus = SchoolBus("blue")
# bus.welcome_student("Gino")


class Counter:
 
    def __init__(self, start):
        self.start = start
 
    def increment(self):
        self.start += 1
 
        
my_counter = Counter(5)
 
my_counter.increment(3)