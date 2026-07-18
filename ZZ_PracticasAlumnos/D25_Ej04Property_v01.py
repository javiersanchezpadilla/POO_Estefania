# Esta es la primer version del ejemplo visto en clase

class Animal:
    '''Esta clase permite declarar instancias don debe especificar:
       el tipo de animal, el color y la edad '''

    def __init__(self, tipo, color, edad):
        self._tipo = tipo
        self._color = color
        self._edad = edad

    # GETTER para extraer el atributo del tipo de aminal
    def get_tipo(self):
        return self._tipo
    
    # SETTER para acceder al atributo del tipo de animal, NO PERMITE
    def set_tipo(self, new_tipo):
        print('No se permite cambiar el tipo')

    # GETTER para extraer el atributo no publico de color
    def get_color(self):
        return self._color

    # SETTER para acceder y modificar el atributo del color del animal
    def set_color(self, new_color):
        if isinstance(new_color, str) and new_color.isalpha() and len(new_color) > 3:
            self._color = new_color

    # GETTER para extraer el atributo no publico de la edad
    def get_edad(self):
        return self._edad

    # SETTER para acceder y modificar el atributo de la edad del animal
    def set_edad(self, new_edad):
        if isinstance(new_edad, int) and 0 < new_edad < 19:
            self._edad = new_edad


# declaramos dos instancias
can = Animal('Perro', 'Negro', 4)
min = Animal('Gato', 'Pardo', 1)

# Imprimimos los atributos de instancia de cada objeto
print(f'El primer  animal es {can.get_tipo()} de color: {can.get_color()} tiene {can.get_edad()} años')
print(f'El segundo animal es {min.get_tipo()} de color: {min.get_color()} tiene {min.get_edad()} años')

# Intentamos cambiar el tipo de animal (lo cual no es permitido)
can.set_tipo('Serpiente')
# se muestra que los atributos quedan exactamente iguales
print(f'El primer  animal es {can.get_tipo()} de color: {can.get_color()} tiene {can.get_edad()} años')

# Cambiamos el color del perro al color del gato
can.set_color(min.get_color())
print(f'El primer  animal es {can.get_tipo()} de color: {can.get_color()} tiene {can.get_edad()} años')

