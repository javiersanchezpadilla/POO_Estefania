# Versión 02  using the @property decorator

class BouncyBall:

    def __init__(self, price, size, brand):
        self._price = price
        self._size = size
        self._brand = brand

    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self, new_price):
        if isinstance(new_price, int) and new_price > 0:
            self._price = new_price
        else:
            print('Please enter a valid price')

    @property
    def size(self):
        return self._size
    
    @size.setter
    def size(self, new_size):
        if isinstance(new_size, int) and new_size > 0:
            self._size = new_size
        else:
            print('Please enter a valid size')

    @property
    def brand(self):
        return self._brand
    
    @brand.setter
    def brand(self, new_brand):
        self._brand = new_brand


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
