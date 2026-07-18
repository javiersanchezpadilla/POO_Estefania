""" Leear el contenido de una archivo, y copiarlo en otro"""

try:
    archivo = open('prueba.txt', 'r', encoding='utf8')

    archivo2 = open('copia.txt', 'a', encoding='utf8')
    archivo2.write(archivo.read())
    
except Exception as e:
    print(e)

finally:
    archivo.close()
    archivo2.close()
    print('Se ha terminado el proceso de leer y copiar el archivo')
