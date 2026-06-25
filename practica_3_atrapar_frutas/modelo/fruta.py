import random

class Fruta:
    def __init__(self, limite_ancho):
        self.limite_ancho = limite_ancho
        self.tamano = 25
        self.velocidad = 4
        self.x = random.randint(0, self.limite_ancho - self.tamano)
        self.y = -self.tamano

    def caer(self, limite_alto):
        self.y += self.velocidad
        if self.y > limite_alto:
            self.reiniciar()

    def reiniciar(self):
        self.x = random.randint(0, self.limite_ancho - self.tamano)
        self.y = -self.tamano