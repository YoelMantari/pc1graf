import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from utils.Cube import wireCube

pygame.init()

ancho = 1000
alto = 800
fondo_color = (0, 0, 0, 1) # fondo negro
blanco_objetos = (1, 1, 1, 1) # objetos blancos

ventana = pygame.display.set_mode((ancho, alto), DOUBLEBUF | OPENGL)
pygame.display.set_caption("Opengl in python")


def initialise():
    # definir colores 
    glClearColor(*fondo_color) # color de fondo negro
    glColor(blanco_objetos) # color de los objetos blancos

    # configuracion de la proyeccion
    glMatrixMode(GL_PROJECTION) # matriz camara
    glLoadIdentity() # lo limpiamos 
    gluPerspective(60, (ancho/alto), 0.1, 100.0) # proyeccion perspectiva

    # configuracion de la vista
    # glMatrixMode(GL_MODELVIEW)
    # glTranslate(0, 0, -5)
    # glLoadIdentity()

    glViewport(0, 0, ancho, alto)
    glEnable(GL_DEPTH_TEST)
    glTranslate(0, 0, -2)


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT) # limpua la pantalla y el zbuffer antes de dibujar
    glRotatef(1, 10, 0, 1)
    glPushMatrix()
    wireCube()
    glPopMatrix()


done = True
initialise()

while done:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            done = False

    display()
    pygame.display.flip()
    pygame.time.wait(100);

pygame.quit()