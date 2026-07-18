class Pizza:
 
   def __init__(self):
       self.toppings = []
 
   def add_topping(self, topping):
       self.toppings.append(topping.lower())
       return self
 
   def show_toppings(self):
       print("Esta pizza tiene:")
       for topping in self.toppings:
           print(topping.capitalize())


pizza = Pizza()
# Forma uno de mostrar
pizza.add_topping("Champiñones").add_topping("olivas").add_topping("pollo").show_toppings()

# Forma dos de mostrar
pizza.add_topping("mushrooms") \
   .add_topping("olives") \
   .add_topping("chicken") \
   .show_toppings()

# Forma tres de mostrar
(pizza.add_topping("mushrooms")
   .add_topping("olives")
   .add_topping("chicken")
   .show_toppings())
