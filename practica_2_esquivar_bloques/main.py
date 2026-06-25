import pygame
from modelo.personaje import Personaje
from vista.personaje_grafico import PersonajeGrafico
from controlador.controlador import Controlador

pygame.init()
ANCHO, ALTO = 600, 400
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego: Esquivar bloques")

jugador = Personaje(275, 340, ANCHO)
jugador_grafico = PersonajeGrafico(jugador)
controlador = Controlador(pantalla, jugador, jugador_grafico)

controlador.ejecutar()
