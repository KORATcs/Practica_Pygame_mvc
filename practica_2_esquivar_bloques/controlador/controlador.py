import pygame
import random
from modelo.obstaculo import Obstaculo
from vista.obstaculo_grafico import ObstaculoGrafico


class Controlador:
    def __init__(self, pantalla, jugador, jugador_grafico):
        self.pantalla = pantalla
        self.jugador = jugador
        self.jugador_grafico = jugador_grafico
        self.reloj = pygame.time.Clock()
        self.BLANCO = (255, 255, 255)

        ancho_pantalla = pantalla.get_width()
        alto_pantalla = pantalla.get_height()

        self.obstaculos = []
        self.obstaculos_graficos = []
        for _ in range(5):
            x_random = random.randint(0, ancho_pantalla - 20)
            obstaculo = Obstaculo(x_random, -20, ancho_pantalla, alto_pantalla)
            self.obstaculos.append(obstaculo)
            self.obstaculos_graficos.append(ObstaculoGrafico(obstaculo))

        self.juego_activo = True

    def manejar_eventos(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.juego_activo = False

    def manejar_teclado(self):
        teclas = pygame.key.get_pressed()
        izquierda = teclas[pygame.K_LEFT]
        derecha = teclas[pygame.K_RIGHT]
        self.jugador.mover(izquierda, derecha)

    def mover_obstaculos(self):
        for obstaculo in self.obstaculos:
            obstaculo.mover()

    def controlar_colisiones(self):
        rect_jugador = self.jugador_grafico.get_rect()
        for obstaculo_grafico in self.obstaculos_graficos:
            if rect_jugador.colliderect(obstaculo_grafico.get_rect()):
                print("¡Colisión detectada!")
                self.juego_activo = False

    def dibujar(self):
        self.pantalla.fill(self.BLANCO)
        for obstaculo_grafico in self.obstaculos_graficos:
            obstaculo_grafico.dibujar(self.pantalla)
        self.jugador_grafico.dibujar(self.pantalla)
        pygame.display.flip()

    def ejecutar(self):
        while self.juego_activo:
            self.manejar_eventos()
            self.manejar_teclado()
            self.mover_obstaculos()
            self.controlar_colisiones()
            self.dibujar()
            self.reloj.tick(60)
        pygame.quit()
