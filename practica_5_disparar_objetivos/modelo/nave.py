class Nave:
    def __init__(self, x, y):
        self.ancho = 50
        self.alto = 30
        self.velocidad = 5
        self.puntos = 0
        self.x = x
        self.y = y

    def mover_izquierda(self):
        if self.x > 0:
            self.x -= self.velocidad

    def mover_derecha(self, limite_ancho):
        if self.x + self.ancho < limite_ancho:
            self.x += self.velocidad

    def sumar_punto(self):
        self.puntos += 1

    def get_puntos(self):
        return self.puntos