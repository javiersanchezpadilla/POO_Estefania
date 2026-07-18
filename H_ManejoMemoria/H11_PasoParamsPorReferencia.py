""" Tenemos dos tipos de pasos de parametros
    Paso de parametros por VALOR, aquí se saca una copia de los valores originales
    Paso de parametros por REFERENCIA, aqui se feriere a la misma direccion de
    memoria, por lo que cualquier cambio afecta tambien al argumento original
    ******** EN PYTHON SE MANEJA EL PASO DE PARAMETROS POR REFERENCIA *********

"""
mi_lista = [1, 2, 6, 9, 3]

def print_listas(recibo_lista):
    print('Direccion del argumento dentro de la funcion',id(recibo_lista))
    for elemento in mi_lista:
        print(elemento)


print('Direccion del argumento fuera de la funhcion',id(mi_lista))
print_listas(mi_lista)

 