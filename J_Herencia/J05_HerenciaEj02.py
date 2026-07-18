""" En este ejemplo tendremos una clase personaje, jugador y enemigo

"""

class Personaje:

    def __init__(self, x, y, num_vidas):
        self.x = x
        self.y = y
        self.num_vidas = num_vidas


class Jugador(Personaje):

    INI_X = 0
    INI_Y = 0
    INI_NUM_VIDAS = 10

    def __init__(self, puntuacion=0):
        Personaje.__init__(self, Jugador.INI_X, Jugador.INI_Y, Jugador.INI_NUM_VIDAS)
        self.puntuacion = puntuacion


class Enemigo(Personaje):

    def __init__(self, x=15, y=15, num_vidas=8, es_venenoso=False):
        Personaje.__init__(self, x, y, num_vidas)
        self.es_venenoso = es_venenoso


# Podemos dejar en la definicion del jugador solo los parentesis, ya que tiene valores
# por defecto puntuacion=0
mi_jugador = Jugador()

print('Valores del jugador:')
print('Posicion en X:', mi_jugador.x)
print('Posicion en Y:', mi_jugador.y)
print('Num. de vidas:', mi_jugador.num_vidas)
print('Puntuacion   :', mi_jugador.puntuacion)

# creamos una instancia de enemigo
enemigo_facil = Enemigo(num_vidas=1)
enemigo_dificil = Enemigo(num_vidas=56, es_venenoso=True)

print('Valores del enemigo facil:')
print('Posicion en X:', enemigo_facil.x)
print('Posicion en Y:', enemigo_facil.y)
print('Num. de vidas:', enemigo_facil.num_vidas)
print('Es venenoso? :', enemigo_facil.es_venenoso)

print('Valores del enemigo dificil:')
print('Posicion en X:', enemigo_dificil.x)
print('Posicion en Y:', enemigo_dificil.y)
print('Num. de vidas:', enemigo_dificil.num_vidas)
print('Es venenoso? :', enemigo_dificil.es_venenoso)

