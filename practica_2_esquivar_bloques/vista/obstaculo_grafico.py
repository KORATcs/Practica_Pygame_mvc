import pygame


class ObstaculoGrafico:
    def __init__(self, obstaculo):
        self.obstaculo = obstaculo
        self.color = (255, 0, 0)

    def get_rect(self):
        o = self.obstaculo
        return pygame.Rect(o.x, o.y, o.ancho, o.alto)

    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, self.color, self.get_rect())
