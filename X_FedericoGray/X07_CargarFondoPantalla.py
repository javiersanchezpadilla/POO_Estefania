""" Cargar un fondo de pantalla
    podeos buscar en www.freepik.com (buscar como espacio)
    Descargarla y modificar el tamaño a 800x600
"""

import pygame
import random

pygame.init()

pantalla = pygame.display.set_mode((800,600))
pygame.display.set_caption("Invasion espacial")

icono = pygame.image.load('ovni.png')
pygame.display.set_icon(icono)

# PASO 1 declaramos la variable para la imagen de fonfo
fondo = pygame.image.load('Fondo.jpg')

img_jugador = pygame.image.load("astronave.png")
jugador_x = 368
jugador_y = 515
jugador_x_cambio = 0

img_enemigo = pygame.image.load("nave-espacial.png")
enemigo_x = random.randint(0, 736)
enemigo_y = random.randint(50, 200)
enemigo_x_cambio = 0.3  # desplazamiento a la derecha
enemigo_y_cambio = 50   # desplazamiento hacia abajo


# Funcion del jugador
def jugador(x, y):
    pantalla.blit(img_jugador, (x, y))

# Funcion del enemigo
def enemigo(x, y):
    pantalla.blit(img_enemigo, (x, y))

se_ejecuta = True

while se_ejecuta:
    # PASO 2. ya no vamos a cargar el fondo de color, vamos a cargar la imagen
    # imagen de fonfo
    # pantalla.fill((205, 144, 228)), el problema es que ahora demora mas en ejecutar el programa
    # esto es, debido a que en cada iteración carga el fondo,por lo que debemos aumentar el desplazamiento
    pantalla.blit(fondo, (0, 0))

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            se_ejecuta = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                jugador_x_cambio = -1            # PASO 2.1 de -0.1 cambia a -1

            if evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 1            # PASO 2.2 de 0.1 cambia a 1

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
        enemigo_x_cambio = 0.3      # PASO 2.3 de 0.3 cambia a 1
        enemigo_y += enemigo_y_cambio

    if enemigo_x > 736:         # 800 -64
        enemigo_x_cambio = -0.3     # PASO 2.4 de -0.3 cambia a -1
        enemigo_y += enemigo_y_cambio

    jugador(jugador_x, jugador_y)
    enemigo(enemigo_x, enemigo_y)
    pygame.display.update()
