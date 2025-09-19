from pickle import TRUE
import pygame


# inicializar todos los modulos
pygame.init()


# definir tamanio de la ventana
ancho, alto = 800, 600
ventana = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Mi primer juego")

# cargar imagenes y mostrar
imagen = pygame.image.load("images.jpeg")


# definir colores 

blanco = (255, 255, 255)
rojo = (255, 0, 0)
azul = (0, 0, 255)
verde = (0, 255, 255)

# controlar fps

clock = pygame.time.Clock()

# bucle principal

ejecutando = TRUE
pintar:bool = False
while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT: # SI CIERRAS LA VENTANA
            ejecutando = False

        if evento.type == pygame.KEYUP:
            pintar = True

    ventana.fill(blanco)
    ventana.blit(imagen, (100, 100))
    if pintar:
        pygame.draw.rect(ventana, rojo, (50, 50, 200, 100))

    pygame.draw.circle(ventana, azul, (400, 300), 80)

    ventana.blit(imagen, (200, 200))

    pygame.display.flip() # actualiza la ventana de los cambios dibujados


    clock.tick(60)

pygame.quit()