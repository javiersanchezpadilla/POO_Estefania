class Animal:

    def __init__(self, nombre):
        self._nombre = nombre

    @property
    #def get_nombre(self):
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, new_nombre):
    # def set_nombre(self, nuevo_nombre):
        if isinstance(nuevo_nombre, str) and len(nuevo_nombre) > 0:
            self._nombre = nuevo_nombre

    #nombre = property(get_nombre, set_nombre)


perro = Animal('Firulais')
# print(perro.get_nombre())
print(perro._nombre)

perro._nombre = 'Solovino'
# perro.set_nombre('Solovino')
# print(perro.get_nombre())
print(perro._nombre)