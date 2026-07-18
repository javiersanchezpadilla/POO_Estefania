""" Aqui vamos a crear enemigos
    Vamos a crear una lista de enemigos para tener varios a la vez
"""

import pygame
import random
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

# ***************************************************************
# PASO 1. vamos a crear una lista para los enemigos
# Antes estaba así:
# img_enemigo = pygame.image.load("nave-espacial.png")
# enemigo_x = random.randint(0, 736)
# enemigo_y = random.randint(50, 200)
# enemigo_x_cambio = 0.05  # desplazamiento a la derecha
# enemigo_y_cambio = 50   # desplazamiento hacia abajo
# Creamos cada variable en listas vacias

img_enemigo = []
enemigo_x = []
enemigo_y = []
enemigo_x_cambio = []
enemigo_y_cambio = []
cantidad_enemigos = 8 

# creamos cada uno de los enemigos
for e in range(cantidad_enemigos):
    img_enemigo.append(pygame.image.load("nave-espacial.png"))
    enemigo_x.append(random.randint(0, 736))
    enemigo_y.append(random.randint(50, 200))
    enemigo_x_cambio.append(0.05)  # desplazamiento a la derecha
    enemigo_y_cambio.append(50)   # desplazamiento hacia abajo

# ***************************************************************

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
def enemigo(x, y, enemigo):
    pantalla.blit(img_enemigo[enemigo], (x, y))

# Funciona para control de la bala
def disparar_bala(x, y):
    global bala_visible 
    bala_visible = True
    # para que se vea al centro de la imagen a x le aumentamos 64/2
    # y al parametro y le aumentamos 10
    pantalla.blit(img_bala, (x+16, y+10))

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

# ***************************************************************
    # PASO 2. Cambiamos para que ahora revise cada uno de los enemigos
    # Antes estaba así:
    #
    # enemigo_x += enemigo_x_cambio
    # if enemigo_x <= 0:
    #     enemigo_x_cambio = 0.1
    #     enemigo_y += enemigo_y_cambio

    # if enemigo_x > 736:         # 800 -64
    #     enemigo_x_cambio = -0.1
    
    # Ahora quedara así, el objetivo es que como cambiamos de un solo enemigo
    # a varios enemigo los ingresamos a una lista, pero  para acceder a cada
    # miembro de la lista debemos referirnos a traves de un subindice, por eso 
    # a partir de ahorita la rferencia a cada variable de enemigo sera con 

    #             variable[indice]

    for e in range(cantidad_enemigos):
        enemigo_x[e] += enemigo_x_cambio[e]

        if enemigo_x[e] <= 0:
            enemigo_x_cambio[e] = 0.1
            enemigo_y[e] += enemigo_y_cambio[e]

        if enemigo_x[e] > 736:         # 800 -64
            enemigo_x_cambio[e] = -0.1
            enemigo_y[e] += enemigo_y_cambio[e]


        # PASO 3 Movemos la verificacion de las colisiones para que actue dentro del ciclo
        # detecta colisicion
        colision = hay_colision(enemigo_x[e], enemigo_y[e], bala_x, bala_y)
        if colision:
            bala_y = 500            # regresa la bala a la posicion oritinal
            bala_visible = False    # ya no sera visible la bala
            puntaje += 1
            print(puntaje)
            # desapareemos al enemigo de la pantalla y lo reseteamos para que se genere otro
            enemigo_x[e] = random.randint(0, 736)
            enemigo_y[e] = random.randint(50, 200)

        # PASO 4 tambien movemos la llamada a la funcion de despliegue del enemigo 
        # dentro del ciclo, ademas agregaremos un argumento mas para identificar el numero 
        # de imagen a usar, por loque se requier cambiar la funcion enemigo(x, y, num_img)
        enemigo(enemigo_x[e], enemigo_y[e], e)

# ***************************************************************


    if bala_y <= -64:           # para que se pierda visualmente toda la bala 64 bits es el tamaño
        bala_y = 500            # colocamos la nueva bala en una posicion inicial
        bala_visible = False    # Permitimos que se pueda realizar otro nuevo disparo


    if bala_visible:
        disparar_bala(bala_x, bala_y)
        bala_y -= bala_y_cambio


    jugador(jugador_x, jugador_y)

    pygame.display.update()
