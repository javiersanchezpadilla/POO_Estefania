class Persona:
    def __init__(self, nombre):
        self._nombre = nombre  # Atributo "privado" (convención)

    def get_nombre(self):
        return self._nombre

    def set_nombre(self, nuevo_nombre):
        if isinstance(nuevo_nombre, str) and len(nuevo_nombre) > 0:
            self._nombre = nuevo_nombre
        else:
            print("Nombre inválido")

    nombre = property(get_nombre, set_nombre)

# Uso de la clase
persona = Persona("Juan")
print(persona.nombre)  # Acceso mediante el getter
persona.nombre = "Ana"  # Acceso mediante el setter
print(persona.nombre)
persona.nombre = 123 #ejemplo de validación.
