class MyClass:
 
    x = 5
 
    def __init__(self):
        MyClass.x += 1
 
 
obj1 = MyClass()
obj2 = MyClass()
MyClass.x = 26
obj3 = MyClass()
 
print(MyClass.x)