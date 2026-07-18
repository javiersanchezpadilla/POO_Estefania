''' Este programa permitira definir una clase y permitirá introducir
    elementos a la bolsa, para esto definir dos clases '''

class Backpack:

    max_items = 10

    def __init__(self):
        self.items = []


bolsa = Backpack()
contador = 0

while contador <= bolsa.max_items:
    articulo = input("Que desea introducir en la bolsa ")
    if articulo.lower() == 's':
        break
    else:
        bolsa.items.append(articulo)
    print(bolsa.items)

print(f'El total de articulos en la bolsa son {len(bolsa.items)}')
print(f'los cuales son:')
print(bolsa.items)
