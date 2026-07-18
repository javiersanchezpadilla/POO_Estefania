
""" Defina una clase CashRegister.

    Implemente los métodos de la clase CashRegister según la funcionalidad 
    requerida.

    Requisitos:
    Métodos
        La caja registradora debería poder:
        Agregar un producto a una compra.
        El cajero debería poder especificar cuántos artículos del mismo 
        producto se comprarán.
        Por defecto, este valor debería ser 1.
        Mostrar la lista de productos en la compra actual.
        Eliminar un producto de una compra.
        Actualizar el precio de un producto después de que se haya 
        agregado a la compra.
        Encuentre el subtotal de la compra (antes de impuestos).
        Encuentre los impuestos totales para la compra (suponga que la 
        tienda cobrará el 5% del total de la compra en impuestos).
        Encuentra el monto total de una compra.
        Borre la compra anterior para comenzar una nueva.
        Cada uno de los ítems anteriores debe implementarse como un 
        método en la clase.
        Cree al menos tres productos con el formato especificado a continuación.
        Llame a cada uno de estos métodos al menos una vez con los argumentos 
        apropiados.
        Compruebe si el resultado es correcto e inclúyelo en su envío.

    Atributo:
        La caja registradora debe tener el nombre del cajero asignado a la caja 
        registradora como atributo de instancia.

    Productos:
    Un producto debe representarse como un diccionario con dos pares clave-valor 
    (un par clave-valor para el nombre del producto y otro par clave-valor para 
    su precio).
    Por ejemplo: {"nombre": "Pizza", "precio": 10,34}

    Sugerencia:
    Puede almacenar productos en un diccionario y agregarlos, eliminarlos o 
    actualizarlos. Este diccionario podría ser un atributo de instancia de la 
    caja registradora.
    Solución:
    Puede encontrar una solución de muestra en la pestaña "Ejemplo de instructor".

    Pizza, Hamburguesa, Ensalada, Refresco, Postre, Café
"""


class CashRegister:

    TAXES_DECIMAL = 0.05

    def __init__(self, cashier):
        self.cashier = cashier
        self.products = {}

    def add_product(self, new_product, quantity=1):
        # new_products is a dictionary.
        self.products[new_product["name"]] = {
            "price": new_product["price"],
            "quantity": quantity
        }

    def show_products(self):
        print(self.products)

    def remove_product(self, product):
        # product is a string with the name of the product.
        del self.products[product]
    
    def update_price(self, product, new_price):
        # product is a string with the name of the product.
        self.products[product]["price"] = new_price

    def find_subtotal(self):
        subtotal = 0
        for product_info in self.products.values():
            subtotal += product_info["price"] * product_info["quantity"]
        return subtotal

    def print_subtotal(self):
        print(self.find_subtotal())

    def find_taxes(self):
        return round(self.find_subtotal() * CashRegister.TAXES_DECIMAL, 2)

    def print_taxes(self):
        print(f"Taxes: {self.find_taxes()}")
    
    def find_total(self):
        return round(self.find_subtotal() + self.find_taxes(), 2)

    def print_total(self):
        print(f"Total: {self.find_total()}")

    def clear_purchase(self):
        self.products.clear()

# Create the instance
my_cash_register = CashRegister("Nora")

# Create the products
product_1 = {"name": "Pizza", "price": 3.54}
product_2 = {"name": "Chocolate", "price": 6.32}
product_3 = {"name": "Pasta", "price": 2.31}

# Add the products
my_cash_register.add_product(product_1)
my_cash_register.add_product(product_2, 3)
my_cash_register.add_product(product_3, 10)

my_cash_register.show_products()

# Remove a product
my_cash_register.remove_product("Pizza")
my_cash_register.show_products()

# Update the price of a product
my_cash_register.update_price("Pasta", 5.67)
my_cash_register.show_products()

# Print the subtotal, taxes, and total
my_cash_register.print_subtotal()
my_cash_register.print_taxes()
my_cash_register.print_total()

# Clear the purchase
my_cash_register.clear_purchase()
my_cash_register.show_products()
