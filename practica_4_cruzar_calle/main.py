import pygame
from modelo.jugador import Jugador
from modelo.auto import Auto
from vista.jugador_grafico import JugadorGrafico
from vista.auto_grafico import AutoGrafico
from controlador.controlador import Controlador

pygame.init()
ANCHO, ALTO = 600, 400
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Cruzar la calle")
reloj = pygame.time.Clock()
fuente = pygame.font.SysFont(None, 36)

BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
VERDE = (0, 180, 80)

# Instanciar Modelos
jugador_modelo = Jugador(280, 350)
autos_modelos = [
    Auto(0, 270, 4),
    Auto(200, 190, 5),
    Auto(400, 110, 3),
]

# Instanciar Vistas (Composición)
jugador_vista = JugadorGrafico(jugador_modelo)
autos_vistas = [AutoGrafico(a) for a in autos_modelos]

# Instanciar Controlador
controlador = Controlador(jugador_modelo, autos_modelos, ANCHO, ALTO)

corriendo = True
while corriendo:
    pantalla.fill(BLANCO)
    
    # Dibujar la zona verde de la meta
    pygame.draw.rect(pantalla, VERDE, pygame.Rect(0, 0, ANCHO, 20))

    # Eventos y Lógica
    if controlador.manejar_eventos():
        corriendo = controlador.actualizar_logica()
    else:
        corriendo = False

    # Dibujar Elementos del juego
    for auto_v in autos_vistas:
        auto_v.dibujar(pantalla)
    jugador_vista.dibujar(pantalla)

    # Texto Interfaz
    texto = fuente.render("Meta", True, NEGRO)
    pantalla.blit(texto, (10, 25))

    pygame.display.flip()
    reloj.tick(60)

print(controlador.mensaje)
pygame.quit()