import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *


vertices_cuadrado = [
    [-1, -1, 0],
    [ 1, -1, 0],
    [ 1,  1, 0],
    [-1,  1, 0],
]


def dibujar_cuadrado():
    glBegin(GL_QUADS)
    glColor3f(1, 0, 0)
    for v in vertices_cuadrado:
        glVertex3fv(v)
    glEnd()

def dibujar_punto():
    glPointSize(10)
    glBegin(GL_POINTS)
    glColor3f(1, 1, 0)
    glVertex3f(0, 0, 0)
    glEnd()

def dibujar_linea():
    glLineWidth(3)
    glBegin(GL_LINES)
    glColor3f(0, 1, 0)
    glVertex3f(-1.0, 0.0, 0.0)
    glVertex3f(1.0, 0.0, 0.0)
    glEnd()

def dibujar_triangulo():
    glBegin(GL_TRIANGLE_STRIP)
    glVertex3f(-1, -1, 0)
    glVertex3f(-1,  1, 0)
    glVertex3f( 0, -1, 0)
    glVertex3f( 0,  1, 0)
    glVertex3f( 1, -1, 0)
    glVertex3f( 1,  1, 0)
    glEnd()

# inicializar pygame y opengl
pygame.init()

display = (800, 600)

pygame.display.set_mode(display, DOUBLEBUF | OPENGL)


gluPerspective(45, display[0]/display[1], 0.1, 50.0)
glTranslatef(0.0, 0.0, -5)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    dibujar_punto()
    dibujar_linea()
    dibujar_triangulo()


    glPushMatrix()
    glTranslatef(1.5, 0, 0)
    dibujar_punto()
    dibujar_linea()
    dibujar_triangulo()
    glPopMatrix()
    pygame.display.flip()
    pygame.time.wait(10)

pygame.quit()



