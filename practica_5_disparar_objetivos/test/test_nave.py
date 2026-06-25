import unittest
from modelo.nave import Nave

class TestNave(unittest.TestCase):
    def test_creacion_correcta_nave(self):
        nave = Nave(275, 350)
        self.assertEqual(nave.x, 275)
        self.assertEqual(nave.y, 350)
        self.assertEqual(nave.puntos, 0)

    def test_suma_puntaje(self):
        nave = Nave(275, 350)
        nave.sumar_point = nave.sumar_punto()
        self.assertEqual(nave.get_puntos(), 1)

if __name__ == '__main__':
    unittest.main()