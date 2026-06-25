import random


class Obstaculo:
    def __init__(self, x, y, ancho_pantalla, alto_pantalla):
        self.x = x
        self.y = y
        self.ancho = 20
        self.alto = 20
        self.velocidad = 5
        self.ancho_pantalla = ancho_pantalla
        self.alto_pantalla = alto_pantalla

    def mover(self):
        self.y += self.velocidad
        if self.y > self.alto_pantalla:
            self.y = -self.alto
            self.x = random.randint(0, self.ancho_pantalla - self.ancho)
