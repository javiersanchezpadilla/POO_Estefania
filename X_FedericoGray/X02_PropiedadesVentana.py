""" Este código permite asignar las propiedades de la venta como 
    titulo de la ventana, color de fondo
"""
import pygame

pygame.init()

pantalla = pygame.display.set_mode((800,600))

# PASO 1. Creamos un Titulo para la ventna grafica de pygame
pygame.display.set_caption("Invasion espacial")

# PASO 2. Asignamos un icono a la ventana, podemos descargar desde https://www.flaticon.es/
# una vez seleccionado el icono descargarlo en formato PNG a 32 bits
# una vez descargado copiarlo en la misma carpeta dentro del proyecto 
# primero cargamos el icono en una variable
icono = pygame.image.load('ovni.png')
pygame.display.set_icon(icono)

se_ejecuta = True

while se_ejecuta:

    # PASO 3. Asignmos un color de fondo para la ventana
    pantalla.fill((205, 144, 228))

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            se_ejecuta = False
    
    # PASO 4. Para que actualice la ventana en cada ciclo
    pygame.display.update()
