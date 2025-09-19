import pygame

pygame.init()  # inicializamos pygame los eventos ... etc

ancho, alto = 800, 600  # el tamanio de la ventana

ventana = pygame.display.set_mode((ancho, alto))  # creamos la ventana

pygame.display.set_caption("mover cuadrado")  # colocar nombre a la ventana

clock = pygame.time.Clock()  # manejar los fps

blanco = (255, 255, 255)
rojo = (255, 0, 0)

x, y = 100, 100
vel = 5

ejecutando = True

while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT: # cuando cierras la ventana deja de ejecutarse
            ejecutando = False

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        x -= vel

    if teclas[pygame.K_RIGHT]:
        x += vel
    if teclas[pygame.K_UP]:
        y -= vel
    if teclas[pygame.K_DOWN]:
        y += vel

    ventana.fill(blanco)
    pygame.draw.rect(ventana, rojo, (x, y, 50, 50))
    pygame.display.flip()
    clock.tick(50)