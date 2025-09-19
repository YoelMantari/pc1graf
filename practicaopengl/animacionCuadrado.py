import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
def draw_square():
    glBegin(GL_QUADS)
    glColor3f(1,0,0)
    glVertex3f(-1,-1,0)
    glVertex3f( 1,-1,0)
    glVertex3f( 1, 1,0)
    glVertex3f(-1, 1,0)
    glEnd()
pygame.init()
display = (800,600)
pygame.display.set_mode(display, DOUBLEBUF|OPENGL)
gluPerspective(45, display[0]/display[1], 0.1, 50.0)
glTranslatef(0,0,-5)
angle = 0
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)
    glPushMatrix()
    glRotatef(angle, 0, 0, 1)   # rota sobre el eje Z
    draw_square()
    glPopMatrix()
    pygame.display.flip()
    pygame.time.wait(10)
    angle += 1  # incrementa ángulo (animación)
pygame.quit()