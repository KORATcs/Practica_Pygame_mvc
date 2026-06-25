import pygame

class FrutaGrafica:
    def __init__(self, fruta_modelo):
        self.modelo = fruta_modelo
        self.color = (230, 40, 40)

    def dibujar(self, pantalla):
        rect = pygame.Rect(self.modelo.x, self.modelo.y, self.modelo.tamano, self.modelo.tamano)
        pygame.draw.rect(pantalla, self.color, rect)