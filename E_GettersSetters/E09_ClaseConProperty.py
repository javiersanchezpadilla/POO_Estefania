# Versión 01 with property() function

class BouncyBall:

    def __init__(self, price, size, brand):
        self._price = price
        self._size = size
        self._brand = brand

    def get_price(self):
        return self._price
    
    def set_price(self, new_price):
        if isinstance(new_price, int) and new_price > 0:
            self._price = new_price
        else:
            print('Please enter a valid price')

    def get_size(self):
        return self._size
    
    def set_size(self, new_size):
        if isinstance(new_size, int) and new_size > 0:
            self._size = new_size
        else:
            print('Please enter a valid size')

    def get_brand(self):
        return self._brand
    
    def set_brand(self, new_brand):
        self._brand = new_brand

    price = property(get_price, set_price)
    size = property(get_size, set_size)
    brand = property(get_brand, set_brand)


my_bouncyball = BouncyBall(10, 10, "Gada")
print(my_bouncyball.price)
print(my_bouncyball.size)
print(my_bouncyball.brand)
my_bouncyball.price = 20
my_bouncyball.size = 20
my_bouncyball.brand = "Gadagada"
print(my_bouncyball.price)
print(my_bouncyball.size)
print(my_bouncyball.brand)
