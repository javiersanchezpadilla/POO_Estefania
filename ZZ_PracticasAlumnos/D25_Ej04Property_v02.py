# Esta es la segunda version del ejemplo visto en clase
# En esta segunda version hacemos uso de property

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

    tipo = property(get_tipo, set_tipo)

    # GETTER para extraer el atributo no publico de color
    def get_color(self):
        return self._color

    # SETTER para acceder y modificar el atributo del color del animal
    def set_color(self, new_color):
        if isinstance(new_color, str) and new_color.isalpha() and len(new_color) > 3:
            self._color = new_color

    color = property(get_color, set_color)

    # GETTER para extraer el atributo no publico de la edad
    def get_edad(self):
        return self._edad

    # SETTER para acceder y modificar el atributo de la edad del animal
    def set_edad(self, new_edad):
        if isinstance(new_edad, int) and 0 < new_edad < 19:
            self._edad = new_edad

    # le estoy asignando un nombre distinto a edad para que comprueben que si funciona,
    # aunque recuerden que por convencion lo correcto es asociar el nombre con el
    # nombre del atributo no publico de la istancia que es (edad)
    # pero como prueba lo vamos a dejar asi
    mucho_tiempo = property(get_edad, set_edad)

# declaramos dos instancias
can = Animal('Perro', 'Negro', 4)
min = Animal('Gato', 'Pardo', 1)

# Imprimimos los atributos de instancia de cada objeto
print(f'El primer  animal es {can.tipo} de color: {can.color} tiene {can.mucho_tiempo} años')
print(f'El segundo animal es {min.tipo} de color: {min.color} tiene {min.mucho_tiempo} años')

# Intentamos cambiar el tipo de animal (lo cual no es permitido)
can.tipo = 'Serpiente'
# se muestra que los atributos quedan exactamente iguales
print(f'El primer  animal es {can.tipo} de color: {can.color} tiene {can.mucho_tiempo} años')

# Cambiamos el color del perro al color del gato
can.set_color(min.color)
print(f'El primer  animal es {can.tipo} de color: {can.color} tiene {can.mucho_tiempo} años')

