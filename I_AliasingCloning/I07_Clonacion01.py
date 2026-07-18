""" Para evitar los errores cometidos anteriormente ahora vamos a clonar los 
    objetos para que comiencen a tener comportamientos independientes """

# Primer version son el error
a = [1, 2, 3, 4]
b = a

b[0] = 15

print(a)    # [1, 2, 3, 4]
print(b)    # [15, 2, 3, 4]


# Segunda version ya con la corrección
a = [1, 2, 3, 4]
b = a[:]

b[0] = 15

print(a)    # [1, 2, 3, 4]
print(b)    # [15, 2, 3, 4]