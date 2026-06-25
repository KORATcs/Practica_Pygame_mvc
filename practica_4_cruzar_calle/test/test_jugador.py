import unittest
from modelo.jugador import Jugador

class TestJugador(unittest.TestCase):
    def test_creacion_correcta_jugador(self):
        jugador = Jugador(280, 350)
        self.assertEqual(jugador.x, 280)
        self.assertEqual(jugador.y, 350)

    def test_deteccion_llegada_a_meta(self):
        jugador = Jugador(280, 5) # y <= 10 es meta
        self.assertTrue(jugador.llego_a_meta())

if __name__ == '__main__':
    unittest.main()