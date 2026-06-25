import unittest
from modelo.fruta import Fruta

class TestFruta(unittest.TestCase):
    def test_creacion_fruta(self):
        fruta = Fruta(600)
        self.assertEqual(fruta.y, -25) # Inicia arriba de la pantalla
        self.assertTrue(0 <= fruta.x <= 600 - fruta.tamano)

if __name__ == '__main__':
    unittest.main()