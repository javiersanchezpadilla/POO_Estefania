""" Los metodos constructores nos permiten crear e inicializar los
    atributos de un nuevo objeto 
    SELF apunta a la direccion de memoria del objeto a que se 
    esta llamando"""

# Creación de una clase persona
class Persona:
    
    # DEFINICION DEL MÉTODO CONSTRUCTOR
    # los metodos dunder double underscore
    # tambien se les llama metodo magicos
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

    def mostar_persona(self):
        print(f"""La pesona es 
        Nombre: {self.nombre}
        Apellido: {self.apellido}
        print(f'Direccion de memoria del objeto {id(self)}')
        print(f'Direccion Hexadecimal {hex(id(self))}')
        """)


# CReamos las instancias de la clase
if __name__ == '__main__':
    # Creación de los objetos vacios
    persona01 = Persona('Juan', 'Pedro')
    persona02 = Persona('Maria', 'Gutierrez')

    # muestra los datos de la persona
    persona01.mostar_persona()
    print(f'Direccion de memoria del objeto persona01 es  {id(persona01)}')
    print(f'Direccion Hexadecimal del objeto persona01 es  {hex(id(persona01))}\n')


    persona02.mostar_persona()
    print(f'Direccion de memoria del objeto persona02 es  {id(persona02)}')
    print(f'Direccion Hexadecimal del objeto persona02 es  {hex(id(persona02))}\n')
