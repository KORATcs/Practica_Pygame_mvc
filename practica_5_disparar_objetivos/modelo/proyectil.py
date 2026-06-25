class Proyectil:
    def __init__(self, x, y):
        self.ancho = 6
        self.alto = 12
        self.velocidad = 7
        self.x = x
        self.y = y

    def mover(self):
        self.y -= self.velocidad

    def esta_fuera(self):
        return self.y < 0