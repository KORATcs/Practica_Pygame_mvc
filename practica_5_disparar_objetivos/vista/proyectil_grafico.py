import pygame

class ProyectilGrafico:
    def __init__(self, proyectil_modelo):
        self.modelo = proyectil_modelo
        self.color = (0, 0, 0)

    def dibujar(self, pantalla):
        rect = pygame.Rect(self.modelo.x, self.modelo.y, self.modelo.ancho, self.modelo.alto)
        pygame.draw.rect(pantalla, self.color, rect)