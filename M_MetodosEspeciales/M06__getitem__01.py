""" Entender la extracción de los valores en un arreglo,
    lista, elemeto iterable, etc"""

mi_lista = ["a", "b", "c", "d"]
mi_cadena = "Hola"

print(mi_lista[0])
print(mi_lista[1])
print(mi_lista[2])
print(mi_lista[3])

# __getitem__ se encarga de extraer el elemento de acuerdo
# a su posicion
print('--------')
print(mi_lista.__getitem__(0))
print(mi_lista.__getitem__(1))
print(mi_lista.__getitem__(2))
print(mi_lista.__getitem__(3))

# para la cadena
print(mi_cadena[0])
print(mi_cadena[1])
print(mi_cadena[2])
print(mi_cadena[3])

# __getitem__ se encarga de extraer el elemento de acuerdo
# a su posicion
print('--------')
print(mi_cadena.__getitem__(0))
print(mi_cadena.__getitem__(1))
print(mi_cadena.__getitem__(2))
print(mi_cadena.__getitem__(3))
