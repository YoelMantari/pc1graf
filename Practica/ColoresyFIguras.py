import pygame

pygame.init()


ancho, alto = 800, 600
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Colores y figuras")

rojo = (255, 0, 0)
azul = (0, 0, 255)
verde = (0, 255, 0)
blanco = (255, 255, 255)

# correr juego

ejecutando = True

while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    ventana.fill(blanco)
    pygame.draw.circle(ventana, rojo, (ancho/2,alto), 80)
    pygame.draw.rect(ventana, verde, (ancho/2 - 100, alto/2 - 50, 200, 100))

    pygame.display.flip()