import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from utils.Cube import wireCube   # función para dibujar el cubo

pygame.init()

# configuración del proyecto
ancho = 1000
alto = 800
color_fondo = (0, 0, 0, 1)    # negro, con alpha = 1 (opaco)
blanco_objeto = (1, 1, 1, 1)       # blanco para dibujar

screen = pygame.display.set_mode((ancho, alto), DOUBLEBUF | OPENGL)
pygame.display.set_caption('OpenGL en Python')


rotacion = [0, 0, 0]
translation = [0, 0, -5]
scale = 1.5

translacion_ve = 0.05
rotacion_ve = 2
scala_ve = 0.02

def initialise():
    glClearColor(*color_fondo)   # color de fondo
    glColor(blanco_objeto)            # color de dibujo (cubo)

    # PROYECCIÓN
    glMatrixMode(GL_PROJECTION)       # activamos matriz de proyección (cámara)
    glLoadIdentity()                  # limpiamos proyección anterior
    gluPerspective(60, (ancho / alto), 0.1, 100.0)
    # - 60 → FOV (campo de visión en grados)
    # - aspect ratio = ancho/alto
    # - 0.1 → plano cercano
    # - 100.0 → plano lejano

    # MODELVIEW
    # glMatrixMode(GL_MODELVIEW)        # activamos matriz de modelo/vista
    # glTranslate(0, 0, 0)              # no mueve nada (sobrante)
    # glLoadIdentity()                  # reseteamos transformaciones
    glViewport(0, 0, screen.get_width(), screen.get_height())  # viewport = ventana completa
    glEnable(GL_DEPTH_TEST)           # habilita buffer de profundidad
    glTranslate(0, 0, -2)             # aleja un poco el cubo en Z


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)   # limpiar pantalla y profundidad
    glPushMatrix()   # guardar estado actual de la matriz

    # aplicar transformaciones: TRASLACIÓN → ROTACIÓN → ESCALA
    glTranslatef(*translation)        # mover cubo
    glRotatef(rotacion[0], 1, 0, 0)   # rotar en eje X
    glRotatef(rotacion[1], 0, 1, 0)   # rotar en eje Y
    glRotatef(rotacion[2], 0, 0, 1)   # rotar en eje Z
    glScalef(scale, scale, scale)     # escalar el cubo

    wireCube()   # dibujar el cubo

    glPopMatrix()  # restaurar estado

done = False
clock = pygame.time.Clock()
initialise()
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    keys = pygame.key.get_pressed()

    # TRASLACIÓN (WASD + Q/E)
    if keys[K_w]: translation[1] += translacion_ve   # subir
    if keys[K_s]: translation[1] -= translacion_ve   # bajar
    if keys[K_a]: translation[0] -= translacion_ve   # izquierda
    if keys[K_d]: translation[0] += translacion_ve   # derecha
    if keys[K_q]: translation[2] += translacion_ve   # acercar
    if keys[K_e]: translation[2] -= translacion_ve   # al
    # ROTACIÓN (flechas + Z/X)
    if keys[K_LEFT]:  rotacion[1] -= rotacion_ve
    if keys[K_RIGHT]: rotacion[1] += rotacion_ve
    if keys[K_UP]:    rotacion[0] -= rotacion_ve
    if keys[K_DOWN]:  rotacion[0] += rotacion_ve
    if keys[K_z]:     rotacion[2] += rotacion_ve
    if keys[K_x]:     rotacion[2] -= rotacio
    # ESCALA (+ y -)
    if keys[K_PLUS] or keys[K_EQUALS]: scale += scala_ve
    if keys[K_MINUS]: scale = max(0.1, scale - scala_ve)
    display()                # dibujar la escena
    pygame.display.flip()    # actualizar ventana
    clock.tick(60)           # limitar a 60 FPS
pygame.quit()
