""" A traves del uso de with mediante el uso de una clase accederemos a los metodos

    CONTEXT MANAGER O ADMINISTRADOR DE RECURSOS.
    
    El metodo with manda a llamar dos metodos
    __enter__   para abrir el archivo
    __exit__    para cerrar los recursos

    Esto nos permitira cambiar el comportamiento del metodo (sobreescribir la funcionalidad)
    El metodp __exit__ requiere un numero de argumentos fijos, se requieren en caso de error
    estos argumentos se deben declarar independientemente de que use o no o de lo contrario
    el compilador nos retornara un error

    __exit__(self, tipo_excepcion, valor_excepcion, traza_error)

        traza_error = traceback (traza) toda la lista de errores si es que ocurrio alguno
    """

class ManejoArchivos:
    """Esta clase nos permitira manejar el recurso y sera llamada desde otro programa"""
    def __init__(self, nombre):
        self.nombre = nombre

    def __enter__(self):

        """Aqui obtenemos el recurso."""
        print('Obtenemos el recurso'.center(50, '-'))
        self.nombre = open(self.nombre, 'r', encoding='utf8')
        return self.nombre

    """Aqui cerramos el acceso al archivo, solamente si el atributo nombre aun esta
        apuntando a un archivo, en caso contrario lo cerramos."""    
    def __exit__(self, tipo_excepcion, valor_excepcion, traza_error):
        print('Cerramos el recurso'.center(50, '-'))
        # LA siguiente linea verifica si el recurso aun esa abierto
        if self.nombre:
            self.nombre.close()

