a = [1, 2, 3, 4]
b = [1, 2, 3, 4]


print(id(a))
print(id(b))

# Devolvera True si ambos objetos hacen referencia a la misma
# localidad de memoria, en otro caso será False
print(a is b)       # False

# Compara si los valores de los objetos son iguales, de ser así
# devolvera True, en otro caso será False
print(a == b)       # True