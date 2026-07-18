from random import randint
  
class Die:

    def __init__(self, value):
        self.value = value

    def roll_die(self):
        random_value = randint(1, 6)
        self.value = random_value
        