class CashRegister:

    TAXES = 0.05                                    # 5% of taxes

    def __init__(self, name):
        self.name = name
        self.buys = []
        self.subtotal = 0
        self.taxes = 0
        self.total = 0
        self.items_of_menu = [
            {"name": "Pizza", "price": 10.00},      # item 0
            {"name": "Burger", "price": 8.00},      # item 1
            {"name": "Salad", "price": 6.00},       # item 2
            {"name": "Soft drink", "price": 2.00},  # item 3
            {"name": "Dessert", "price": 4.00},     # item 4
            {"name": "Coffee", "price": 1.00} ]     # item 5


    def show_menu(self):
        """ Allows you to display menu items """
        print("Menu:")
        for i, product in enumerate(self.items_of_menu):
            print(f"{(i):2}. {product['name']:13} - ${product['price']:7.2f}")


    def calculate_subtotal(self):
        """ Allows you to calculate the subtotal """
        self.subtotal = 0
        for i in self.buys:
            self.subtotal += i['price'] * i['quantity']


    def calculate_taxes(self):
        """ Allows you to calculate taxes """
        self.taxes = self.subtotal * CashRegister.TAXES


    def calculate_total(self):
        """ Allows you to calculate the total (including subtotal plus taxes) """
        self.calculate_subtotal()
        self.calculate_taxes()
        self.total = self.subtotal + self.taxes


    def show_purchase(self):
        """ shows items purchased """
        print('LINE Quantity  PRODUCT NAME    Unit Price  SubTotal')
        line = 1
        for i in self.buys:
            print(f'{line:2}      {i['quantity']}      {i['name']:13}      {i['price']:7.2f}   {(i['price'] * i['quantity']):7.2f}')
            line += 1
        self.calculate_total()
        print(f'\nSub total: {self.subtotal:7.2f} ')
        print(f'Taxes:     {self.taxes:7.2f}')
        print('       -----------')
        print(f'TOTAL:     {self.total:7.2f}')


    def purchase_product(self, item_menu, quantity=1, new_price=-1):
        """ Allows you to buy a product """
        new_item = self.items_of_menu[item_menu]
        if new_price != -1:
            new_item['price'] = new_price 
        new_item['quantity'] = quantity
        self.buys.append(new_item)
        self.calculate_total()


    def delete_purchased_product(self):
        """ Allows you to delete one of the selected products """
        print('\n')
        print(self.show_purchase())
        lineToDelete = int(input('Please enter a line number '))
        if 1 <= lineToDelete <= len(self.buys):
            del self.buys[lineToDelete-1]
        else:
            print('Wrong line number, please enter a valid line number')
        print('---------------------------')


    def new_purchase(self):
        """ Allows you to delete all items to start a new purchase """
        self.buys = []
        print(self.buys)
       

# Creating an object
caja1 = CashRegister('Charlie')

# Show menu items 
print('MENU:\n')
print(caja1.show_menu())

# Adding products purchase (N.E. = not specified)
                                    # Item        Quantity      Price
caja1.purchase_product(0)           # 0 (Pizza)   N.E. (def=1)  N.E. (def=-1)
caja1.purchase_product(1, 5)        # 1 (Burger)  5             N.E. (def=-1)
caja1.purchase_product(2, 2, 7)     # 2 (Salad)   2             7
caja1.purchase_product(3)           # 3 (Soft Dr) N.E. (def=1)  N.E. (def=-1)
caja1.purchase_product(4, 2)        # 4 (Dessert) 2             N.E. (def=-1)
caja1.purchase_product(5, 2, 1.50)  # 5 (Coffe)   2             1.50

print('Calculating total purchased')
caja1.calculate_total()

print('Show purchases')
caja1.show_purchase()

print('Deleting a purchased product')
caja1.delete_purchased_product()
caja1.show_purchase()

print('Delete all products to start a new purchase')
caja1.new_purchase()

print('Show purchases')
caja1.show_purchase()
