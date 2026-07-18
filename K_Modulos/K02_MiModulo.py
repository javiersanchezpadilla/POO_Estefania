variable = "Variable de mi modulo"

def mi_funcion():
    print("Hola desde mi funcion")

class MiClase:
    def __init__(self):
        print("Hola desde mi clase")


if __name__ == '__main__':
    print(variable)
    mi_funcion()
    a = MiClase()

if __name__ == '__main__':
    print('Como modulo no queremos esta impresion')
