""" Leear el contenido de una archivo, lo asignamos a una lista
    y accedemos a un elemento directamente como si fuera una lista"""

try:
    archivo = open('prueba.txt', 'r')
    print(archivo.readlines()[0])
    
except Exception as e:
    print(e)

finally:
    archivo.close()
    