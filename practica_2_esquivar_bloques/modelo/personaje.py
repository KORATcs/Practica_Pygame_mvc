class Personaje:
    def __init__(self, x, y, ancho_pantalla):
        self.x = x
        self.y = y
        self.ancho = 50
        self.alto = 50
        self.velocidad = 5
        self.ancho_pantalla = ancho_pantalla

    def mover(self, izquierda, derecha):
        if izquierda and self.x > 0:
            self.x -= self.velocidad
        if derecha and self.x + self.ancho < self.ancho_pantalla:
            self.x += self.velocidad
