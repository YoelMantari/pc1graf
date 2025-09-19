import pygame
import random

pygame.init()

ancho, alto = 800, 600

ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Movimiento automatico")

rojo = (255, 0, 0)
blanco = (255, 255, 255)

ejecutandose = True

x = random.randint(1, ancho - 100)
y = random.randint(1, alto - 100)
radio = 80
vx = 5
while ejecutandose:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutandose = False
        
    ventana.fill(blanco)

    pygame.draw.circle(ventana, rojo, (x, y), radio)

    if(x - radio <= 1):
        vx*=-1
    if(x + radio >= ancho):
        vx*=-1
        
    x+=vx
    pygame.display.flip()

pygame.quit()