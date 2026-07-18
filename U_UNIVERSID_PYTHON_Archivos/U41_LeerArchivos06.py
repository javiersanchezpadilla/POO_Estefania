""" Leear el contenido de una archivo y asignarlo a una lista"""

try:
    archivo = open('prueba.txt', 'r')
    print(archivo.readlines())
    
except Exception as e:
    print(e)

finally:
    archivo.close()
    