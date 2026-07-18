""" En el tema del manejo de la optimizacion de memoria, por regla la optimizacion
se dará en el rango de números enteros entre -5 y 256, sin embargo, depende del IDE
que en su momento estemos usando, ya que por ejemplo en pycharm o visual estudio code
el rango de optimizacion es practicamente para todos lo numeros enteros"""


a = 5
b = 5
print(a is b)           # True

a = 155678              # Visual Studio code nos permite tomar
b = 155678              # practicamente cualquier valor entero para hacer
                        # referencia hacia el mismo objeto
print(a is b)           # True

a = -5
b = -5
print(a is b)           # True

a = -169875
b = -169875
print(a is b)           # True



a = [5, 2, 1, 8, 3]
b = [6, 2, 8, 9, 3]

print(a is b)           # False

a = [5, 2, 1, 8, 3]
b = a

print(a is b)           # True
print(b is a)           # True

c = ("a", "b", "c")
d = ("e", "f")

print(c is d)           # False
print(d is c)           # False

a = 'A'
b = 'A'

print(a is b)           # True



e = "Hello, World!"
f = "Hello, World!"

# A diferencia de las definiciones anteriores, aqui si asigna
# la misma localidad de memoria, esto es debido a la optimizacion
# de memoria que lleva a cabo Python, ademas se tiene que recordar
# que las cadenas son inmutables, por lo que no se pueden cambiar

print(e is f)           # True
print(f is e)           # True