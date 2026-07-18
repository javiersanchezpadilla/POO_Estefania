a = [1, 2, 3, 4]
b = a
c = a
d = a

print(id(a))
print(id(b))
print(id(c))
print(id(d))
print(a is b is c is d)
