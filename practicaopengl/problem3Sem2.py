import math
import numpy as np
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

pygame.init()
ancho = 1000
alto = 800

pantalla = pygame.display.set_mode((ancho, alto), DOUBLEBUF | OPENGL)
pygame.display.set_caption('Graficos en OpenGL')

def inicializar_ortografica():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()