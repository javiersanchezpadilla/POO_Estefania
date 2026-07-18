"""Leemos la información del archivo que hemos creado.

    MODOS DE OPERACION DE LOS ARCHIVOS.
    r   read, lectura abre un archivo para lectura, error si el archivo no existe.
    a   append, abre el archivo para agregar información, crea el archivo si no existe.
    w   write, abre un archivo para escritura, crea el archivo si no existe.
    x   create, crea el archivo especificado, retorna un error si el archivo no existe.
    w+  Permite escribir pero ademas leer información.
    r+  Podemos utilizarlo para leer o escribir.


    MODO DE MANEJO PARA LOS TIPOS DE ARCHIVOS.
    t   text, valor por defecto, archivo de texto
    b   binary, modo binario (Ej. imagenes, videos, audios)
"""

try:
    """Al metodo read cuando el indicamos un numero de caracteres, lee solamente ese 
        numero de caracteres, permitiendo mientras no llegue al final seguir consumiendo
        caracteres."""

    archivo = open('prueba.txt', 'r')
    print(archivo.read(5))
    print(archivo.read(4))
    print(archivo.read(2))
    print(archivo.read(1))

except Exception as e:
    print(e)

finally:
    archivo.close()

