"""Open abre un arhivo y en caso de no existir lo crea.
    la badera w permite escribir
    Para evitar interrupción del metodo lo metemos dentro de un bloque try catch
    La primera vez que se ejecute al no existir el archivo lo creara, se debe
    tener cuidado ya que los acentos pueden causar ruido, por lo que se tendrá 
    que especificar el juego de caracteres.
    Esta es la versión mas sencilla de un programa para escribir un archivo 
"""

try:
    archivo = open('prueba.txt', 'w')
    archivo.write('Agregamos información al archivo\n')
    archivo.write('Adios')

except Exception as e:
    print(e)

finally:
    # independientemente de que funcione bien o no el archivo se cierra
    archivo.close()

