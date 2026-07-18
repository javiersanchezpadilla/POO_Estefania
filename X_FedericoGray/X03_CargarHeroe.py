"""Aquí se carga el personaje del heroe """

import pygame

pygame.init()

pantalla = pygame.display.set_mode((800,600))

pygame.display.set_caption("Invasion espacial")

icono = pygame.image.load('ovni.png')
pygame.display.set_icon(icono)


# PASO 1. Cargamos la imagen del jugador a traves de una variable (img_jugador)
# creamos las coordenadas de posicion (jugador_x, jugador_y) (0,0) es la esquina superior izquierda
img_jugador = pygame.image.load("astronave.png")
jugador_x = 0
jugador_y = 0

# PASO 2. creamos una funcion para controlar el jugador, recordar que los 
# eventos secontrolan dentro del ciclo infinito.
def jugador():
     pantalla.blit(img_jugador, (jugador_x, jugador_y))

se_ejecuta = True

while se_ejecuta:
    pantalla.fill((205, 144, 228))
    # PASO 4. mostrando movimiento del personaje
    # En este punto se movera sin control alguno, solo se desplazara
    # jugador_x += 0.1
    # jugador_x += 0.1

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            se_ejecuta = False
    
    # PASO 3. llamamos la funcion que permite el mostrar la imagen
    jugador()
    pygame.display.update()

