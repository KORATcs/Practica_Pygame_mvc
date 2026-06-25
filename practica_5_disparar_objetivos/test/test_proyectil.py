import unittest
from modelo.proyectil import Proyectil

class TestProyectil(unittest.TestCase):
    def test_creacion_proyectil(self):
        proyectil = Proyectil(100, 200)
        self.assertEqual(proyectil.x, 100)
        self.assertEqual(proyectil.y, 200)

    def test_mover_disminuye_y(self):
        proyectil = Proyectil(100, 200)
        proyectil.mover()
        self.assertTrue(proyectil.y < 200)

if __name__ == '__main__':
    unittest.main()