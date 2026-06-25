import pygame
from modelo.proyectil import Proyectil
from vista.proyectil_grafico import ProyectilGrafico

class Controlador:
    def __init__(self, nave, objetivos, proyectiles, proyectiles_vistas, ancho_pantalla, alto_pantalla):
        self.nave = nave
        self.objetivos = objetivos
        self.proyectiles = proyectiles
        self.proyectiles_vistas = proyectiles_vistas
        self.ancho_pantalla = ancho_pantalla
        self.alto_pantalla = alto_pantalla

    def manejar_eventos(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    # Crear modelo del proyectil
                    x_proyectil = self.nave.x + self.nave.ancho // 2
                    y_proyectil = self.nave.y
                    nuevo_proyectil = Proyectil(x_proyectil, y_proyectil)
                    
                    self.proyectiles.append(nuevo_proyectil)
                    # Crear su vista correspondiente y guardarla
                    self.proyectiles_vistas.append(ProyectilGrafico(nuevo_proyectil))
        return True

    def actualizar_logica(self):
        # Mover nave con teclado
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            self.nave.mover_izquierda()
        if teclas[pygame.K_RIGHT]:
            self.nave.mover_derecha(self.ancho_pantalla)

        # Mover objetivos
        for objetivo in self.objetivos:
            objetivo.mover(self.alto_pantalla)

        # Actualizar proyectiles y detectar colisiones (AABB)
        for i in range(len(self.proyectiles) - 1, -1, -1):
            proyectil = self.proyectiles[i]
            proyectil.mover()

            if proyectil.esta_fuera():
                self.proyectiles.pop(i)
                self.proyectiles_vistas.pop(i)
                continue

            # Chequear colisiones contra objetivos
            colisionado = False
            for objetivo in self.objetivos:
                if (proyectil.x < objetivo.x + objetivo.ancho and
                    proyectil.x + proyectil.ancho > objetivo.x and
                    proyectil.y < objetivo.y + objetivo.alto and
                    proyectil.y + proyectil.alto > objetivo.y):
                    
                    self.nave.sumar_punto()
                    objetivo.reiniciar()
                    colisionado = True
                    break

            if colisionado:
                self.proyectiles.pop(i)
                self.proyectiles_vistas.pop(i)