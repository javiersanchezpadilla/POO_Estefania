""" Clonamos el parametro al momento de acceder a la longitud del diccionario """

def eliminar_valores_pares(diccionario):

    # Aqui lo corregimos con diccionario.copy().items()
    # para que se cree una copia y no modifique la longitud
    for key, valor in diccionario.copy().items():
        if valor % 2 == 0:
            # modifica el diccionaario original del argumento
            del diccionario[key]


mi_diccionario = {"a":1, "b":2, "c":3, "d":4}
eliminar_valores_pares(mi_diccionario)
print(mi_diccionario)
