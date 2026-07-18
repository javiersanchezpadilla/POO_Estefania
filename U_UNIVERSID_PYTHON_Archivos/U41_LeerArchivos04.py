"""Especificando la ruta del arhcivo
    En linux o MAC se usa la diagonal normal
    /home/javier/Documentos/Programas/Python/POO_Estefania

    En el caso de windows, se usa la diagonal inversa, pero como esa diagonal tambien
    se usa para escapar caracteres, se debe cancelar mediante otra diagonal inversa
    c:\\Cursos\\Python\\Archivos\\prueba.txt

"""

try:
    archivo = open('/home/javier/Documentos/Programas/Python/POO_Estefania/prueba.txt', 'r')
    print(archivo.read())

except Exception as e:
    print(e)

finally:
    archivo.close()
