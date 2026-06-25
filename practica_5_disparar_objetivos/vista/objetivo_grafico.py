import pygame

class ObjetivoGrafico:
    def __init__(self, objetivo_modelo):
        self.modelo = objetivo_modelo
        self.color = (220, 40, 40)

    def dibujar(self, pantalla):
        rect = pygame.Rect(self.modelo.x, self.modelo.y, self.modelo.ancho, self.modelo.alto)
        pygame.draw.rect(pantalla, self.color, rect)