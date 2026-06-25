import unittest
from modelo.personaje import Personaje
from modelo.obstaculo import Obstaculo


class TestPersonaje(unittest.TestCase):
    def test_creacion(self):
        p = Personaje(275, 340, 600)
        self.assertEqual(p.x, 275)
        self.assertEqual(p.y, 340)
        self.assertEqual(p.ancho, 50)
        self.assertEqual(p.alto, 50)

    def test_mover_derecha(self):
        p = Personaje(100, 340, 600)
        p.mover(izquierda=False, derecha=True)
        self.assertEqual(p.x, 105)

    def test_mover_izquierda(self):
        p = Personaje(100, 340, 600)
        p.mover(izquierda=True, derecha=False)
        self.assertEqual(p.x, 95)

    def test_no_atraviesa_borde_derecho(self):
        p = Personaje(550, 340, 600)  # x + ancho = 600, ya en el límite
        p.mover(izquierda=False, derecha=True)
        self.assertEqual(p.x, 550)  # no debe moverse más

    def test_no_atraviesa_borde_izquierdo(self):
        p = Personaje(0, 340, 600)
        p.mover(izquierda=True, derecha=False)
        self.assertEqual(p.x, 0)  # no debe moverse más


class TestObstaculo(unittest.TestCase):
    def test_creacion(self):
        o = Obstaculo(100, -20, 600, 400)
        self.assertEqual(o.x, 100)
        self.assertEqual(o.y, -20)
        self.assertEqual(o.ancho, 20)
        self.assertEqual(o.alto, 20)

    def test_mover_hacia_abajo(self):
        o = Obstaculo(100, 0, 600, 400)
        o.mover()
        self.assertEqual(o.y, 5)

    def test_reaparece_arriba(self):
        o = Obstaculo(100, 401, 600, 400)
        o.mover()
        self.assertEqual(o.y, -20)


if __name__ == "__main__":
    unittest.main()
