""" Con sus conocimientos sobre alias, mutación y clonación, modifique 
    las funciones en el siguiente programa para que la lista original 
    no mute.

    Este es el código original

a = [7, 3, 6, 8, 2, 3, 7, 2, 6, 3, 6]
b = a
c = b
b = c
 
def remove_elem(data, target):
    for item in data:
        if item == target:
            data.remove(target)
    return data
 
def get_product(data):
    total = 1
    for i in range(len(data)):
        total *= data.pop()
    return total
 
remove_elem(c, 3)
print(get_product(b))
print(a)
"""

a = [7, 3, 6, 8, 2, 3, 7, 2, 6, 3, 6]
b = a
c = b
b = c
a_muting = a[:]
 
def remove_elem(data, target):
    for item in data:
        if item == target:
            data.remove(target)
    return data
 
def get_product(data):
    total = 1
    for i in range(len(data)):
        total *= data.pop()
    return total

print('Original: ', c) 
remove_elem(a_muting, 3)
print('Original: ', c) 
print('Copy:', a_muting)

print(get_product(a_muting))
print('Original: ', c) 
print('Copy:', a_muting)
