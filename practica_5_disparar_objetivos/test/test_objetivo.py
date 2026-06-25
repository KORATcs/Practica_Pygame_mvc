import unittest
from modelo.objetivo import Objetivo

class TestObjetivo(unittest.TestCase):
    def test_creacion_objetivo(self):
        objetivo = Objetivo(600)
        self.assertEqual(objetivo.y, -25)
        self.assertTrue(0 <= objetivo.x <= 600 - objetivo.ancho)

if __name__ == '__main__':
    unittest.main()