""" Aqui vamos a agregar el puntaje en la pantalla
    recordar que ya se creo una variable en el programa, solo falta ahora mostrar
    información en la pantalla, por loue ya lo vamos a quitar para que no se muestr
    en la consola

    Pygame por defecto solo nos da la fuente freesansbold.ttf,pero si queremos 
    descargar otra fuente podemos buscar en internet por ejemplo en 

    https://www.1001freefonts.com/

    desargamos el ZIP de la fuente y lo descomprimimos donde se encuentra  
    ubicado nuestro proyecto, en mi caso descargue QuirkyRobot.ttf,
    ES MUY IMPORTANTE!!! Probar que los fonts permitan imprimir numeros y simbolos
    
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

# Crea todos los enemigos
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


img_bala = pygame.image.load("bala.png")

bala_x = 0
bala_y = 515            # es el valor de la nave del jugador
bala_x_cambio = 0       # no se va a mover a la derecha ni izquierda
bala_y_cambio = 1.0     # desplazamiento de la baja hacia arriba
bala_visible = False    # PAra la visibilidad de la bala

# control del puntaje
puntaje = 0


# PASO 1 Agregamos la fuente que vamos a utilziar, en python solo existe
#        freesansbold.ttf de forma gratuita
#        Actualmente descargue insomnia y nightmare before christmast
#        desde la página https://www.1001freefonts.com/alien-fonts.php

#        Este tipo de fuente  Nombre Fuente   Tamaño
fuente = pygame.font.Font('freesansbold.ttf', 32)
# si queremos usar el font de abajo primero se requiere descargar
#fuente = pygame.font.Font('QuirkyRobot.ttf', 32)

# PASO 2 creamos variables de control para ubicar el texto
texto_x = 10
texto_y = 10


# PASO 3 Creamos una funcion para mostrar el texto en la pantalla
#        En el caso de las fuentes no es como las imagenes, ya que no hay una
#        imagen para mostrar como tal
def mostrar_puntaje(x, y):                              # RGB
    texto = fuente.render(f"Puntaje : {puntaje}", True, (255, 255, 255))
    pantalla.blit(texto, (x, y))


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


    # Revisa cada uno de los enemigos

    for e in range(cantidad_enemigos):
        enemigo_x[e] += enemigo_x_cambio[e]

        if enemigo_x[e] <= 0:
            enemigo_x_cambio[e] = 0.1
            enemigo_y[e] += enemigo_y_cambio[e]

        if enemigo_x[e] > 736:         # 800 -64
            enemigo_x_cambio[e] = -0.1
            enemigo_y[e] += enemigo_y_cambio[e]



        # Funcion que detecta la colisicion entre la bala y la nave
        colision = hay_colision(enemigo_x[e], enemigo_y[e], bala_x, bala_y)
        if colision:
            bala_y = 500            # regresa la bala a la posicion oritinal
            bala_visible = False    # ya no sera visible la bala
            puntaje += 1
            # print(puntaje)
            # desapareemos al enemigo de la pantalla y lo reseteamos para que se genere otro
            enemigo_x[e] = random.randint(0, 736)
            enemigo_y[e] = random.randint(50, 200)

        # Funcion que despliega al enemigo
        enemigo(enemigo_x[e], enemigo_y[e], e)



    if bala_y <= -64:           # para que se pierda visualmente toda la bala 64 bits es el tamaño
        bala_y = 500            # colocamos la nueva bala en una posicion inicial
        bala_visible = False    # Permitimos que se pueda realizar otro nuevo disparo


    if bala_visible:
        disparar_bala(bala_x, bala_y)
        bala_y -= bala_y_cambio


    jugador(jugador_x, jugador_y)

    # PASO 4 Mostramos el puntaje mandando a llamar a la funcion
    mostrar_puntaje(texto_x, texto_y)

    pygame.display.update()
