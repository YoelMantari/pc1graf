import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# iniciar pygame
pygame.init()

# creacion de la ventana
ancho = 1000
alto = 800

ventana = pygame.display.set_mode((ancho, alto), DOUBLEBUF | OPENGL)
pygame.display.set_caption("OpenGL in python")

# definir el plano de la camara
def init_ortho():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, 640, 0, 480)

done = True
init_ortho()

# correr el programa
while done:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            done = False
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)  # limpiar la pantalla
    glMatrixMode(GL_MODELVIEW)  # pasamos a la matriz de modelado/vista
    glLoadIdentity()  # reseteamos las transformaciones

    # dibujar
    glPointSize(5)
    glBegin(GL_POINTS)  # dibujar puntos
    glVertex2i(100, 50)
    glVertex2i(411, 450)
    glEnd()

    pygame.display.flip()
    pygame.time.wait(100)

pygame.quit()