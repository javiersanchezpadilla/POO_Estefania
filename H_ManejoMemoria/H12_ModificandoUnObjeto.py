mi_list = [6, 2, 8, 4, 1, 2]

def mutiplica_lista(lista_argumento):
    print("Dentro de la funcion: ",id(lista_argumento))
    for i in range(len(lista_argumento)):
        lista_argumento[i] *= 2


print(mi_list)
print('Fuera de la funcion : ', id(mi_list))
mutiplica_lista(mi_list)
print(mi_list)

