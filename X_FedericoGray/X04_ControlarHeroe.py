""" En esta parte del código controlaremos los personales
    Para esto asociaremos las teclas con eventos, ademas
    limitara el movimiento a los limites de la pantalla
"""

import pygame

pygame.init()

pantalla = pygame.display.set_mode((800,600))
pygame.display.set_caption("Invasion espacial")

icono = pygame.image.load('ovni.png')
pygame.display.set_icon(icono)

img_jugador = pygame.image.load("astronave.png")
jugador_x = 368
jugador_y = 515

# PASO 1. agregamos una variable de cambio para el movimiento
jugador_x_cambio = 0

# PASO 2. Agegando dinamismo a nuestro juego ahora modificamos la funcion con argumentos
# anteriormente no manejaba argumentos, ahora si
def jugador(x, y):
    pantalla.blit(img_jugador, (x, y))


se_ejecuta = True

while se_ejecuta:
    pantalla.fill((205, 144, 228))

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            se_ejecuta = False

        # PASO 3. se verifica si el ususario oprimio una tecla (cualquiera) KEYDOWN
        if evento.type == pygame.KEYDOWN:
            print("Una tecla fue presinada")

            # PASO 4. detectamos e identificamos la flecha izquierda
            if evento.key == pygame.K_LEFT:
                print('Flecha izquierda presionada')

                # PASO 5 agregamos la variable y la afectamos de acuerdo a las teclas izq resta
                jugador_x_cambio = -0.1

            # PASO 6. Detectamos e identificamos la flecha derecha
            if evento.key == pygame.K_RIGHT:
                print('Flecha derecha presionada')

                # PASO 7 agregamos la variable y la afectamos de acuerdo a las teclas derecha suma
                jugador_x_cambio = 0.1

        # PASO 8. Esto permite que solo afecte el movimiento mientras la tecla este oprimida, cuando se suelta
        # se libera del movimiento
        if evento.type == pygame.KEYUP:
            # modifica la variable para que ya no avance
            jugador_x_cambio = 0

    # PASO 9 afectamos la coordenada en el eje x de acuerdo al factor "jugador_x_cambio"

    jugador_x += jugador_x_cambio

    # PASO 10. mantenemos la nave dentro de los bordes de la pantalla
    if jugador_x <= 0:
        jugador_x = 0
    if jugador_x > 736:         # 800 -64
        jugador_x = 736

    jugador(jugador_x, jugador_y)
    pygame.display.update()

