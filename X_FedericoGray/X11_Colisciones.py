""" Control de las colisiones, bala --> enemigo, enemigo --> Heroe
    Para calcular la distancia de colision entre dos puntos tenemos la formula
                                 ___________________________
    DistanciaEntreDosObjetos =  V ((x2 - x1)² + (y2 - y1)²))

    Con esta version podemos destruir al enemigo, pero solo se despliega de uno en 
    uno, ademas agreamos el puntaje el cual se aprecia solo en la consola de texto
"""

import pygame
import random

# ***********************************
# PASO 1 importamos la libreria math
# ***********************************
import math


pygame.init()


pantalla = pygame.display.set_mode((800,600))
pygame.display.set_caption("Invasion espacial")

icono = pygame.image.load('ovni.png')
pygame.display.set_icon(icono)

fondo = pygame.image.load('Fondo.jpg')

img_jugador = pygame.image.load("astronave.png")
jugador_x = 368
jugador_y = 515
jugador_x_cambio = 0

img_enemigo = pygame.image.load("nave-espacial.png")
enemigo_x = random.randint(0, 736)
enemigo_y = random.randint(50, 200)
enemigo_x_cambio = 0.05  # desplazamiento a la derecha
enemigo_y_cambio = 50   # desplazamiento hacia abajo

img_bala = pygame.image.load("bala.png")

bala_x = 0
bala_y = 515            # es el valor de la nave del jugador
bala_x_cambio = 0       # no se va a mover a la derecha ni izquierda
bala_y_cambio = 1.0     # desplazamiento de la baja hacia arriba
bala_visible = False    # PAra la visibilidad de la bala

# control del puntaje
puntaje = 0


# Funcion del jugador
def jugador(x, y):
    pantalla.blit(img_jugador, (x, y))

# Funcion del enemigo
def enemigo(x, y):
    pantalla.blit(img_enemigo, (x, y))

def disparar_bala(x, y):
    global bala_visible 
    bala_visible = True
    # para que se vea al centro de la imagen a x le aumentamos 64/2
    # y al parametro y le aumentamos 10
    pantalla.blit(img_bala, (x+16, y+10))


# PASO 2 Creamos la funcion para calcular las colisicones
# Funcion para deterctar las colisiones
def hay_colision(x_1, y_1, x_2, y_2):
    distancia = math.sqrt(math.pow((x_2 - x_1),2) + math.pow((y_2 - y_1), 2))
    if distancia < 27:              # Calculamos de acuerdo al tamaño de la figura
        return True
    else:
        return False



se_ejecuta = True

while se_ejecuta:
    pantalla.blit(fondo, (0, 0))

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            se_ejecuta = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                jugador_x_cambio = -0.3

            if evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 0.3

            if evento.key == pygame.K_SPACE:
                if bala_visible == False:
                    bala_x = jugador_x
                    disparar_bala(bala_x, bala_y)

        if evento.type == pygame.KEYUP:
            jugador_x_cambio = 0

    # modificar ubicacion del jugador
    jugador_x += jugador_x_cambio

    # Mantener dentro del borde al jugador
    if jugador_x <= 0:
        jugador_x = 0
    if jugador_x > 736:         # 800 -64
        jugador_x = 736

    enemigo_x += enemigo_x_cambio

    if enemigo_x <= 0:
        enemigo_x_cambio = 0.1
        enemigo_y += enemigo_y_cambio

    if enemigo_x > 736:         # 800 -64
        enemigo_x_cambio = -0.1
        enemigo_y += enemigo_y_cambio


    if bala_y <= -64:           # para que se pierda visualmente toda la bala 64 bits es el tamaño
        bala_y = 500            # colocamos la nueva bala en una posicion inicial
        bala_visible = False    # Permitimos que se pueda realizar otro nuevo disparo


    if bala_visible:
        disparar_bala(bala_x, bala_y)
        bala_y -= bala_y_cambio

    # PASO 3. Manda a detectar la colision
    # detecta colisicion
    colision = hay_colision(enemigo_x, enemigo_y, bala_x, bala_y)
    if colision:
        bala_y = 500            # regresa la bala a la posicion oritinal
        bala_visible = False    # ya no sera visible la bala
        # ir a la parte de hasta arriba para crear la variable de puntaje
        puntaje += 1
        print(puntaje)
        # desapareemos al enemigo de la pantalla y lo reseteamos para que se genere otro
        enemigo_x = random.randint(0, 736)
        enemigo_y = random.randint(50, 200)

    jugador(jugador_x, jugador_y)
    enemigo(enemigo_x, enemigo_y)

    pygame.display.update()
