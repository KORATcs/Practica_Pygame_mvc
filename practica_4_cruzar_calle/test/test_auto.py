import unittest
from modelo.auto import Auto

class TestAuto(unittest.TestCase):
    def test_creacion_auto(self):
        auto = Auto(0, 270, 4)
        self.assertEqual(auto.x, 0)
        self.assertEqual(auto.y, 270)
        self.assertEqual(auto.velocidad, 4)

if __name__ == '__main__':
    unittest.main()