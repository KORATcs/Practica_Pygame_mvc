import unittest
from modelo.canasta import Canasta

class TestCanasta(unittest.TestCase):
    def test_creacion_correcta_canasta(self):
        canasta = Canasta(100, 200)
        self.assertEqual(canasta.x, 100)
        self.assertEqual(canasta.y, 200)
        self.assertEqual(canasta.puntos, 0)

    def test_suma_puntos(self):
        canasta = Canasta(100, 200)
        canasta.sumar_punto()
        self.assertEqual(canasta.get_puntos(), 1)

if __name__ == '__main__':
    unittest.main()