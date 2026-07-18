"""Ejemplo donde se definen el juego de caracteres para soportar acentos
    
"""

try:
    archivo = open('prueba.txt', 'w', encoding='utf8')
    archivo.write('Agregamos información al archivo\n')
    archivo.write('Adios')

except Exception as e:
    print(e)

finally:
    # Una vez cerrado el archivo ya no se puede escribir ni acdeder a el
    # nos mandaria un error ValueError: I/O operation on closed file.
    archivo.close()
    print('Fin del archivo')

