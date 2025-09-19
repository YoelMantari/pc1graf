import random
import pygame


pygame.init()

ancho, alto = 800, 600

ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Control teclado")

azul = (0, 0, 255)
blanco = (255, 255, 255)


ejecutandose = True

lado = 100

vx = 5
vy = 5

posx = random.randint(1 + int(lado/2), ancho - int(lado/2))
posy = random.randint(1 - int(lado/2), alto + int(lado/2))


while ejecutandose:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutandose = False
        if evento.type == pygame.KEYDOWN:  # moverse hacia arriba
            if evento.key == pygame.K_UP:
                posy -= vy
            if evento.key == pygame.K_DOWN:  # ABAJO
                posy += vy
            if evento.key == pygame.K_RIGHT:  # DRECHA
                posx += vx
            if evento.key == pygame.K_LEFT:  # IZUIERDA
                posx -= vx

    ventana.fill(blanco)

    pygame.draw.rect(ventana, azul, (posx, posy, lado, lado))

       

    pygame.display.flip()


