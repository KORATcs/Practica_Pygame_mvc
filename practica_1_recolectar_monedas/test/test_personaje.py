import unittest
from modelo.personaje import Personaje


class TestPersonaje(unittest.TestCase):
    def test_creacion(self):
        p = Personaje(10, 20, "Jugador 1")
        self.assertEqual(p.x, 10)
        self.assertEqual(p.y, 20)
        self.assertEqual(p.nombre, "Jugador 1")
        self.assertEqual(p.monedas, 0)

    def test_sumar_moneda(self):
        p = Personaje(0, 0, "Jugador 1")
        p.sumar_moneda()
        p.sumar_moneda()
        self.assertEqual(p.get_puntaje(), 2)

    def test_resetear(self):
        p = Personaje(0, 0, "Jugador 1")
        p.sumar_moneda()
        p.resetear()
        self.assertEqual(p.get_puntaje(), 0)

    def test_mover(self):
        p = Personaje(100, 100, "Jugador 1")
        p.mover(izquierda=True, derecha=False, arriba=False, abajo=False)
        self.assertEqual(p.x, 95)


if __name__ == "__main__":
    unittest.main()