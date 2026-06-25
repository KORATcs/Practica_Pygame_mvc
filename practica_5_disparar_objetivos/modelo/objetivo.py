import random

class Objetivo:
    def __init__(self, limite_ancho):
        self.limite_ancho = limite_ancho
        self.ancho = 35
        self.alto = 25
        self.velocidad = 2
        self.x = random.randint(0, self.limite_ancho - self.ancho)
        self.y = -self.alto

    def mover(self, limite_alto):
        self.y += self.velocidad
        if self.y > limite_alto:
            self.reiniciar()

    def reiniciar(self):
        self.x = random.randint(0, self.limite_ancho - self.ancho)
        self.y = -self.alto