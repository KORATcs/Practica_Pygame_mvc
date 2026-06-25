import pygame

class PersonajeGrafico:
    def __init__(self, personaje):
        self.personaje = personaje
        self.color = (50, 100, 200)

    def get_rect(self):
        p = self.personaje
        return pygame.Rect(p.x, p.y, p.ancho, p.alto)

    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, self.color, self.get_rect())