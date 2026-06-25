import pygame

class Controlador:
    def __init__(self, canasta, frutas, ancho_pantalla, alto_pantalla):
        self.canasta = canasta
        self.frutas = frutas
        self.ancho_pantalla = ancho_pantalla
        self.alto_pantalla = alto_pantalla

    def manejar_eventos(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        return True

    def actualizar_logica(self):
        # Leer teclado y mover modelo
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            self.canasta.mover_izquierda()
        if teclas[pygame.K_RIGHT]:
            self.canasta.mover_derecha(self.ancho_pantalla)

        # Mover frutas y chequear colisiones manuales simples (AABB)
        for fruta in self.frutas:
            fruta.caer(self.alto_pantalla)
            
            # Verificación de colisión simple entre rectángulos sin usar pygame.Rect
            if (self.canasta.x < fruta.x + fruta.tamano and
                self.canasta.x + self.canasta.ancho > fruta.x and
                self.canasta.y < fruta.y + fruta.tamano and
                self.canasta.y + self.canasta.alto > fruta.y):
                
                self.canasta.sumar_punto()
                fruta.reiniciar()