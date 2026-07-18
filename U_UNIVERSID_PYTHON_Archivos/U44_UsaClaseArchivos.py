from U43_ClaseArchivos import ManejoArchivos


with ManejoArchivos('prueba.txt') as archivo:
    print(archivo.read())
