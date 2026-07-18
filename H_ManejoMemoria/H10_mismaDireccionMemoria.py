""" LAs cadenas son inmutables por lo que al no poder cambiar pueden 
    compartir la misma localidad de memoria"""

a = 'Hi'
print(id(a))

b = 'Hi'
print(id(b))

c = 'Hi'
print(id(c))

d = 'Hi'
print(id(d))

e = 'Hi'
print(id(e))

f = 'Hi'
print(id(f))

print(a is b and b is c and c is d and d is e and e is f)
print(a is b is c is d is e is f)