import pygame

class MonedaGrafico:
    def __init__(self, moneda_modelo):
        self.modelo = moneda_modelo
        self.color = (255, 215, 0) # Dorado

    def dibujar(self, pantalla):
        rect = pygame.Rect(self.modelo.x, self.modelo.y, self.modelo.tamano, self.modelo.tamano)
        pygame.draw.rect(pantalla, self.color, rect)
