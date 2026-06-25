import pygame
import random
from modelo.moneda import Moneda
from vista.moneda_grafica import MonedaGrafico

class Controlador:
    def __init__(self, pantalla, personaje, personaje_grafico):
        self.pantalla = pantalla
        self.personaje = personaje
        self.personaje_grafico = personaje_grafico
        self.reloj = pygame.time.Clock()
        self.fuente = pygame.font.SysFont(None, 36)

        self.BLANCO = (255, 255, 255)
        self.NEGRO = (0, 0, 0)

        ancho_pantalla = pantalla.get_width()
        alto_pantalla = pantalla.get_height()
        
        # Generamos listas de modelos y vistas para las monedas de forma limpia
        self.monedas = []
        self.monedas_vistas = []
        for _ in range(5):
            x = random.randint(0, ancho_pantalla - 20)
            y = random.randint(0, alto_pantalla - 20)
            m_modelo = Moneda(x, y)
            self.monedas.append(m_modelo)
            self.monedas_vistas.append(MonedaGrafico(m_modelo))

        self.corriendo = True

    def manejar_eventos(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.corriendo = False

    def manejar_teclado(self):
        teclas = pygame.key.get_pressed()
        izquierda = teclas[pygame.K_LEFT]
        derecha = teclas[pygame.K_RIGHT]
        arriba = teclas[pygame.K_UP]
        abajo = teclas[pygame.K_DOWN]
        self.personaje.mover(izquierda, derecha, arriba, abajo)

    def controlar_colisiones(self):
        # Colisión simple manual AABB sin usar rect.colliderect directo sobre el modelo
        p = self.personaje
        for i in range(len(self.monedas) - 1, -1, -1):
            m = self.monedas[i]
            if (p.x < m.x + m.tamano and
                p.x + p.ancho > m.x and
                p.y < m.y + m.tamano and
                p.y + p.alto > m.y):
                
                self.monedas.pop(i)
                self.monedas_vistas.pop(i)
                self.personaje.sumar_moneda()

    def dibujar(self):
        self.pantalla.fill(self.BLANCO)

        # Cada vista dibuja su modelo
        for moneda_v in self.monedas_vistas:
            moneda_v.dibujar(self.pantalla)

        self.personaje_grafico.dibujar(self.pantalla)

        texto = self.fuente.render(
            f"{self.personaje.nombre} - Monedas: {self.personaje.get_puntaje()}", True, self.NEGRO
        )
        self.pantalla.blit(texto, (10, 10))

        pygame.display.flip()

    def ejecutar(self):
        while self.corriendo:
            self.manejar_eventos()
            self.manejar_teclado()
            self.controlar_colisiones()
            self.dibujar()
            self.reloj.tick(60)
        pygame.quit()