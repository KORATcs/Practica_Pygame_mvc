import pygame

class NaveGrafica:
    def __init__(self, nave_modelo):
        self.modelo = nave_modelo
        self.color = (30, 80, 220)

    def dibujar(self, pantalla):
        rect = pygame.Rect(self.modelo.x, self.modelo.y, self.modelo.ancho, self.modelo.alto)
        pygame.draw.rect(pantalla, self.color, rect)