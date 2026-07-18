# Esta es la tecera  version del ejemplo visto en clase
# En esta segunda version hacemos uso de decoradores

class Animal:
    '''Esta clase permite declarar instancias don debe especificar:
       el tipo de animal, el color y la edad '''

    def __init__(self, tipo, color, edad):
        self._tipo = tipo
        self._color = color
        self._edad = edad

    @property
    def tipo(self):
        return self._tipo

    @tipo.setter    
    def tipo(self, new_tipo):
        print('No se permite cambiar el tipo')

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, new_color):
        if isinstance(new_color, str) and new_color.isalpha() and len(new_color) > 3:
            self._color = new_color

    @property
    def edad(self):
        return self._edad

    # SETTER para acceder y modificar el atributo de la edad del animal
    @edad.setter
    def edad(self, new_edad):
        print('Se esta ejeutando el setter de edad')
        if isinstance(new_edad, int) and 0 < new_edad < 19:
            self._edad = new_edad


# declaramos dos instancias
can = Animal('Perro', 'Negro', 4)
min = Animal('Gato', 'Pardo', 1)

# Imprimimos los atributos de instancia de cada objeto
print(f'El primer  animal es {can.tipo} de color: {can.color} tiene {can.edad} años')
print(f'El segundo animal es {min.tipo} de color: {min.color} tiene {min.edad} años')

# Intentamos cambiar el tipo de animal (lo cual no es permitido)
can.tipo = 'Serpiente'
# se muestra que los atributos quedan exactamente iguales
print(f'El primer  animal es {can.tipo} de color: {can.color} tiene {can.edad} años')

# Cambiamos el color del perro al color del gato
can.color = min.color
print(f'El primer  animal es {can.tipo} de color: {can.color} tiene {can.edad} años')
print(f'El segundo animal es {min.tipo} de color: {min.color} tiene {min.edad} años')
