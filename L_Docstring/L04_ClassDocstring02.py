import math

class Circulo:
    """Una clase que representa un circulo.

    Atributos:
        radio (float): Es la distancia del centro del circulo a su 
        circunferencia.
    color (string): Es el color del circulo.
    diametro (float): Es la distancia a traves del centro del circulo
        de un lado a otro del circulo.

    Metodos:
        find_area(self):            <-- sefl es opcional depende del equipo
            Retorna el area de un circulo.
        find_perimeter(self):
            Retorna el perimetro del circulo.
    """

    def __init__(self, radio, color):
        """Inicializa una instancia de la clase circulo.

            Argumentos:
                radio (float): Es la distania del centro del circulo a su
                    circunferencia.
                color (string): El color del circulo
        """

        self._radio = radio
        self._color = color

    @property
    def radio(self):
        """Retorna el radio del circulo.

            Este es un valor flotante que representa la distancia desde el
            centro del circulo de su circunferencia."""
        return self._radio
    
    @property
    def color(self):    # Aqui se documento el getter y el setter
        """Retorna el color de un circulo.
        
            El color es descrito por una cadena que debe capitalizarse.
            Por ejemplo: "Rojo", "Azul", "Verde", "Amarillo".
        """    

        return self.color
    
    @color.setter       # El setter quedo documentado en el getter
    def color(self, new_color):
        self._color = new_color

    @property
    def diametro(self):
        """ Retorna el diametro de un circulo.
        
        Este es un flotante que representa la distancia a traves del 
        centro del circulo desde un lado a otro del circulo.
        """

        return 2 * self._radio

    def encuentra_area(self):
        """Calcula y retorna el area de un cirulo.
        
        El area es calculada con el radio del circulo usando la formula
        Pi * (radio ** 2 )
        """
        return math.pi*(self._radio ** 2)
    
    def encuentra_perimetro(self):
        """ Calcula y encuentra el perimetro de un circulo.
        
        El perimetro es calculado usando el radio del circulo usando
        la formula (2 * pi * radio).
        """
        return 2 * math.pi * self._radio
    

help(Circulo.__doc__)