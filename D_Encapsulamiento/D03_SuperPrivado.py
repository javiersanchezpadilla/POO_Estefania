class Backpack:

    def __init__(self):
        self.__items = []


my_backpack = Backpack()

#print(my_backpack.items)            # Error
#print(my_backpack._items)           # Error
#print(my_backpack.__items)          # Error
print(my_backpack._Backpack__items) # OK