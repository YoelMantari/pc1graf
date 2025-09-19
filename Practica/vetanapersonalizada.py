import pygame


pygame.init()  # inicalizar pygame y sus eventos

ancho, alto = 500, 500

ventana = pygame.display.set_mode((ancho, alto))

pygame.display.set_caption("Mi primera ventana pygame")

azul = (0, 0, 255)
blanco = (255, 255, 255)
# ventana.fill(azul)

ejecutando = True

while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    ventana.fill(blanco)

    pygame.display.flip()