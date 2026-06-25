import pygame
from modelo.canasta import Canasta
from modelo.fruta import Fruta
from vista.canasta_grafica import CanastaGrafica
from vista.fruta_grafica import FrutaGrafica
from controlador.controlador import Controlador

pygame.init()
ANCHO, ALTO = 600, 400
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Atrapar frutas")
reloj = pygame.time.Clock()
fuente = pygame.font.SysFont(None, 34)

BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

# Instanciar Modelos
canasta_modelo = Canasta(260, 360)
frutas_modelos = [Fruta(ANCHO) for _ in range(3)]

# Instanciar Vistas pasándoles sus modelos (Composición)
canasta_vista = CanastaGrafica(canasta_modelo)
frutas_vistas = [FrutaGrafica(f) for f in frutas_modelos]

# Instanciar Controlador
controlador = Controlador(canasta_modelo, frutas_modelos, ANCHO, ALTO)

corriendo = True
while corriendo:
    pantalla.fill(BLANCO)

    # El controlador maneja los eventos y la actualización del juego
    corriendo = controlador.manejar_eventos()
    if corriendo:
        controlador.actualizar_logica()

    # La vista se encarga de dibujar
    for fruta_v in frutas_vistas:
        fruta_v.dibujar(pantalla)
    canasta_vista.dibujar(pantalla)

    # Dibujar interfaz (puntos)
    texto = fuente.render(f"Puntos: {canasta_modelo.get_puntos()}", True, NEGRO)
    pantalla.blit(texto, (10, 10))

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()