import pygame
from modelo.nave import Nave
from modelo.objetivo import Objetivo
from vista.nave_grafica import NaveGrafica
from vista.objetivo_grafico import ObjetivoGrafico
from controlador.controlador import Controlador

pygame.init()
ANCHO, ALTO = 600, 400
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Disparar a objetivos")
reloj = pygame.time.Clock()
fuente = pygame.font.SysFont(None, 34)

BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

# Instanciar Modelos estáticos iniciales
nave_modelo = Nave(275, 350)
objetivos_modelos = [Objetivo(ANCHO) for _ in range(4)]
proyectiles_modelos = [] # Lista dinámica gestionada por el controlador

# Instanciar Vistas
nave_vista = NaveGrafica(nave_modelo)
objetivos_vistas = [ObjetivoGrafico(obj) for obj in objetivos_modelos]
proyectiles_vistas = [] # Lista dinámica compartida con el controlador

# Instanciar Controlador
controlador = Controlador(nave_modelo, objetivos_modelos, proyectiles_modelos, proyectiles_vistas, ANCHO, ALTO)

corriendo = True
while corriendo:
    pantalla.fill(BLANCO)

    corriendo = controlador.manejar_eventos()
    if corriendo:
        controlador.actualizar_logica()

    # Dibujar Objetivos
    for obj_v in objetivos_vistas:
        obj_v.dibujar(pantalla)

    # Dibujar Proyectiles activos
    for proj_v in proyectiles_vistas:
        proj_v.dibujar(pantalla)

    # Dibujar Nave
    nave_vista.dibujar(pantalla)

    # Dibujar Interfaz de Puntos
    texto = fuente.render(f"Puntos: {nave_modelo.get_puntos()}", True, NEGRO)
    pantalla.blit(texto, (10, 10))

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()