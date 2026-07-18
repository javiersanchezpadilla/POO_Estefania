""" Este ejercicio nos permite entender como funcionan los metodos especiales en Python.
    En este caso se sobrecarga el operador de suma +, para que funcione con objetos de la clase Point2D
    y ademas se muestra como funciona el metodo especial __add__ en los tipos de datos nativos de Python"""

print(3 + 4)
print((3).__add__(4))

print("Hola " + "Mundo!!!")
print(("Hola ").__add__("Mundo!!!"))

print([1, 2, 3] + [4, 5, 6, 7])
print(([1, 2, 3]).__add__([4, 5, 6, 7]))

