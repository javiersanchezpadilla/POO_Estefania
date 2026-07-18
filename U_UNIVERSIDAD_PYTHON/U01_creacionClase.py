# Creación de una clase persona
class Persona:
    
    # una funcion cuando se asocia con una clase se le llama método
    def inicializar_persona(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

    def mostar_persona(self):
        print(f"""La pesona es 
        Nombre: {self.nombre}
        Apellido: {self.apellido}""")


# CReamos las instancias de la clase
if __name__ == '__main__':
    # CReación de los objetos vacios
    persona01 = Persona()
    persona02 = Persona()

    # Inicializa los valores de la instancia
    # mientras no inicialicemos los atributos no se crearan los atributo en las
    # instancias
    persona01.inicializar_persona('Juan', 'Pedro')
    persona02.inicializar_persona('Maria', 'Gutierrez')

    # muestra los datos de la persona
    persona01.mostar_persona()
    persona02.mostar_persona()