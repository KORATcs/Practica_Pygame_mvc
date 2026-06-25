import pygame
from modelo.personaje import Personaje
from vista.personaje_grafico import PersonajeGrafico
from controlador.controlador import Controlador

pygame.init()
ANCHO, ALTO = 600, 400
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Recolector de monedas")

jugador = Personaje(300, 200, "Jugador 1")
jugador_grafico = PersonajeGrafico(jugador)
controlador = Controlador(pantalla, jugador, jugador_grafico)

controlador.ejecutar()