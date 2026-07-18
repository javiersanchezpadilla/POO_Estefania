""" Dada la clase pizza definida agregra lo siguiente:

    Paso 1: Defina dos clases llamadas Margherita y Marinara.
    Paso 2: Defina la jerarquía haciendo que Margherita y Marinara hereden
            los atributos de la clase Pizza.
    Paso 3: agregue el atributo de instancia has_extra_cheese a la clase 
            Margherita.
    Paso 4: agregue el atributo de instancia has_extra_oregano a la clase 
            Marinara
    Paso 5: cree una instancia de la clase Margherita y asígnela a la variable 
            margherita.
    Paso 6: cree una instancia de la clase Marinara y asígnela a la variable 
            marinara.
"""
# Clase ya definida
class Pizza:
    
    def __init__(self, size, toppings, price, rating):
        self.size = size  # "Small", "Medium", or "Large"
        self.toppings = toppings  # A list of toppings
        self.price = price
        self.rating = rating  # On a scale from 1 to 5


# Escribir el código a partir de aquí

class Margherita(Pizza):

    def __init__(self, size, toppings, price, rating):
        Pizza.__init__(self, size, toppings, price, rating)
        self.has_extra_cheese = True
    
    
class Marinara(Pizza):

    def __init__(self, size, toppings, price, rating):
        Pizza.__init__(self, size, toppings, price, rating)
        self.has_extra_oregano = False


margherita = Margherita("Small", ["cheese", "mushrooms"], 10, 5)
marinara = Marinara("Large", ['peperami'], 15, 4)