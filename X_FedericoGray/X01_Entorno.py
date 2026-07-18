""" PASO 1. Para iniciar tenemos que instalar pygame usaremos para instalar desde la consola
    C> pip install pygame

    Este programa permite declarar el entorno de trabajo o ventana grafica de python
"""

# PASO 2. Importamos la libreria para poder usarla dentro del código
import pygame

# PASO 3. inicializa pygame
pygame.init()

# PASO 4. Declaramos la pantalla 800 x 600, declaramos una tupla (800, 600)
pantalla = pygame.display.set_mode((800,600))

# PASO 5. Declamos una variable boleana para control del ciclo del juego
se_ejecuta = True

# PASO 6. Creamos un ciclo infinito para control del juego
while se_ejecuta:

    # PASO 7. Para controlar el evento quit get() captura el evento
    for evento in pygame.event.get():
        # PASO 8. si el evento es del tipo QUIT (cerrar ventana con X)
        # Esta parte ejecuta la ventana grafica (en color de fondo negro)
        if evento.type == pygame.QUIT:
            se_ejecuta = False
    
