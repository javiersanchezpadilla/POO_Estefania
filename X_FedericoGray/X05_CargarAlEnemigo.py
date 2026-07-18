""" Vamos a cargar a los enemigos 
    Recordar que los enemigos no van aser controlados por el usuario
    Ademas queremos que aparezca en un lugar aleatorio cada vez que se
    ejecute el programa
"""

# PASO 1 Agregamos la libreia para numeros aleatorios
import pygame
import random

pygame.init()

pantalla = pygame.display.set_mode((800,600))
pygame.display.set_caption("Invasion espacial")

icono = pygame.image.load('ovni.png')
pygame.display.set_icon(icono)

img_jugador = pygame.image.load("astronave.png")
jugador_x = 368
jugador_y = 515
jugador_x_cambio = 0

# PASO 2. Declaramos las variables para el enemigo 
# (Copiamos las variables del jugador)
img_enemigo = pygame.image.load("nave-espacial.png")
# enemigo_x = 368
# enemigo_y = 515

# PASO 3. les damos cordenadas aleatorias para que aparezcan los enemigos
enemigo_x = random.randint(0, 736)
enemigo_y = random.randint(50, 200)
enemigo_x_cambio = 0


# Funcion jugador
def jugador(x, y):
    pantalla.blit(img_jugador, (x, y))

# PASO 4. declaramos la funcion del enemigo
def enemigo(x, y):
    pantalla.blit(img_enemigo, (x, y))


se_ejecuta = True
while se_ejecuta:

    pantalla.fill((205, 144, 228))

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            se_ejecuta = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_LEFT:
                jugador_x_cambio = -0.1

            if evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 0.1

        if evento.type == pygame.KEYUP:
            jugador_x_cambio = 0


    jugador_x += jugador_x_cambio

    if jugador_x <= 0:
        jugador_x = 0
    if jugador_x > 736:         # 800 -64
        jugador_x = 736

    jugador(jugador_x, jugador_y)

    # PASO 5 mostramos al enemigo
    enemigo(enemigo_x, enemigo_y)

    pygame.display.update()
