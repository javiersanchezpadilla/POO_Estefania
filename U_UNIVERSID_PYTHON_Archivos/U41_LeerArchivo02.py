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
    """El metodo read lee todo el contenido del arhivo, por lo que el apuntador queda
        al final del archivo, sin tener nada mas que leer."""

    archivo = open('prueba.txt', 'r')
    print(archivo.read())

except Exception as e:
    print(e)

finally:
    archivo.close()

