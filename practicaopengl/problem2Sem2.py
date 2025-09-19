import math
import numpy as np
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

pygame.init()

ancho = 1000
alto = 800
ort_ancho = 640
ort_alto = 800

pantalla = pygame.display.set_mode((ancho, alto), DOUBLEBUF | OPENGL)
pygame.display.set_caption('Graficos en OpenGL')

def inicializar_Ortografica():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, ort_ancho, 0, ort_alto)

def plot_linea():
    for l in puntos:
        glBegin(GL_LINE_STRIP)
        for coords in l:
            glVertex2f(coords[0], coords[1])
        glEnd()

def map_value(current_min, current_max, new_min, new_max, value):
    current_range = current_max - current_min
    new_range = new_max - new_min
    return new_min + new_range * ((value - current_min)/current_range)

# ------------------------
# Guardar y cargar a TXT
# ------------------------
def guardar_dibujo(filename="dibujo.txt"):
    with open(filename, "w") as f:
        for linea in puntos:
            for x, y in linea:
                f.write(f"{x},{y}\n")
            f.write("---\n")  # separador entre líneas
    print("Dibujo guardado en", filename)

def cargar_dibujo(filename="dibujo.txt"):
    global puntos
    puntos = []
    linea = []
    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if line == "---":
                    puntos.append(linea)
                    linea = []
                else:
                    x, y = map(float, line.split(","))
                    linea.append((x, y))
        if linea:  # por si quedó algo pendiente
            puntos.append(linea)
        print("Dibujo cargado desde", filename)
    except FileNotFoundError:
        print("No se encontró el archivo", filename)

# ------------------------

puntos = []
line = []
mouse_down = False

Fin = False
inicializar_Ortografica()
glPointSize(4)

while not Fin:
    pos = None
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Fin = True
        elif event.type == MOUSEBUTTONDOWN:
            mouse_down = True
            line = []
            puntos.append(line)
        elif event.type == MOUSEBUTTONUP:
            mouse_down = False
        elif event.type == MOUSEMOTION and mouse_down:
            pos = pygame.mouse.get_pos()
            line.append((map_value(0, ancho, 0, ort_ancho, pos[0]),
                         map_value(0, alto, ort_alto, 0, pos[1])))
        elif event.type == KEYDOWN:
            if event.key == K_g:   # guardar con tecla G
                guardar_dibujo()
            if event.key == K_c:   # cargar con tecla C
                cargar_dibujo()

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    plot_linea()
    pygame.display.flip()
    pygame.time.wait(1)

pygame.quit()
