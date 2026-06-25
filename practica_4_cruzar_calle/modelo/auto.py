class Auto:
    def __init__(self, x, y, velocidad):
        self.ancho = 70
        self.alto = 30
        self.velocidad = velocidad
        self.x = x
        self.y = y

    def mover(self, limite_ancho):
        self.x += self.velocidad
        if self.x > limite_ancho:
            self.x = -self.ancho