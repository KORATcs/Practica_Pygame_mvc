import pygame

class Controlador:
    def __init__(self, jugador, autos, ancho_pantalla, alto_pantalla):
        self.jugador = jugador
        self.autos = autos
        self.ancho_pantalla = ancho_pantalla
        self.alto_pantalla = alto_pantalla
        self.mensaje = ""

    def manejar_eventos(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        return True

    def actualizar_logica(self):
        # Leer teclado
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            self.jugador.mover_izquierda()
        if teclas[pygame.K_RIGHT]:
            self.jugador.mover_derecha(self.ancho_pantalla)
        if teclas[pygame.K_UP]:
            self.jugador.mover_arriba()
        if teclas[pygame.K_DOWN]:
            self.jugador.mover_abajo(self.alto_pantalla)

        # Mover autos y chequear colisiones manuales simples
        for auto in self.autos:
            auto.mover(self.ancho_pantalla)
            
            # Verificación de colisión manual (AABB)
            if (self.jugador.x < auto.x + auto.ancho and
                self.jugador.x + self.jugador.ancho > auto.x and
                self.jugador.y < auto.y + auto.alto and
                self.jugador.y + self.jugador.alto > auto.y):
                self.mensaje = "Perdiste"
                return False

        # Chequear victoria
        if self.jugador.llego_a_meta():
            self.mensaje = "Ganaste"
            return False

        return True