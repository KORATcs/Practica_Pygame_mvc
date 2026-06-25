import pygame

class JugadorGrafico:
    def __init__(self, jugador_modelo):
        self.modelo = jugador_modelo
        self.color = (0, 120, 240)

    def dibujar(self, pantalla):
        rect = pygame.Rect(self.modelo.x, self.modelo.y, self.modelo.ancho, self.modelo.alto)
        pygame.draw.rect(pantalla, self.color, rect)