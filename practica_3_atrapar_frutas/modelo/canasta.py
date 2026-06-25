class Canasta:
    def __init__(self, x, y):
        self.ancho = 80
        self.alto = 25
        self.velocidad = 6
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