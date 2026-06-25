import pygame

class CanastaGrafica:
    def __init__(self, canasta_modelo):
        self.modelo = canasta_modelo
        self.color = (120, 70, 20)

    def dibujar(self, pantalla):
        # Creamos el Rect en la vista usando los datos del modelo
        rect = pygame.Rect(self.modelo.x, self.modelo.y, self.modelo.ancho, self.modelo.alto)
        pygame.draw.rect(pantalla, self.color, rect)