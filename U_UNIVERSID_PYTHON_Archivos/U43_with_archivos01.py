""" Se recomienda que al abrir un archivo al final lo cerremos,
    aunque python si el programador no indica que se cerro, python 
    lo cierra por nosotros, aunque lo recomendado es que se indique la
    operacion que cierra los archivos en uso.
    
    La ventaja de with es que abre el archivo y tambien lo cierra

    CONTEXT MANAGER O ADMINISTRADOR DE RECURSOS.
    
    El metodo with manda a llamar dos metodos
    __enter__   para abrir el archivo
    __exit__    para cerrar los recursos

    Esto nos permitira cambiar el comportamiento del metodo (sobreescribir la funcionalidad)
    """

with open('prueba.txt', 'r', encoding='utf8') as archivo:
    print(archivo.read())

