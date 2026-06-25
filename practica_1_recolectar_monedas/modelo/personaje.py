class Personaje:
    def __init__(self, x, y, nombre):
        self.x = x
        self.y = y
        self.nombre = nombre
        self.ancho = 40
        self.alto = 40
        self.velocidad = 5
        self.monedas = 0

    def mover(self, izquierda, derecha, arriba, abajo):
        if izquierda:
            self.x -= self.velocidad
        if derecha:
            self.x += self.velocidad
        if arriba:
            self.y -= self.velocidad
        if abajo:
            self.y += self.velocidad

    def sumar_moneda(self):
        self.monedas += 1

    def get_puntaje(self):
        return self.monedas

    def resetear(self):
        self.monedas = 0