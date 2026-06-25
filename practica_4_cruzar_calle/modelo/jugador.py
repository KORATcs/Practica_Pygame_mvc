class Jugador:
    def __init__(self, x, y):
        self.ancho = 35
        self.alto = 35
        self.velocidad = 5
        self.x = x
        self.y = y

    def mover_izquierda(self):
        if self.x > 0:
            self.x -= self.velocidad

    def mover_derecha(self, limite_ancho):
        if self.x + self.ancho < limite_ancho:
            self.x += self.velocidad

    def mover_arriba(self):
        if self.y > 0:
            self.y -= self.velocidad

    def mover_abajo(self, limite_alto):
        if self.y + self.alto < limite_alto:
            self.y += self.velocidad

    def llego_a_meta(self):
        return self.y <= 10