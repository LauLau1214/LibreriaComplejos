import unittest
import OperacionesComplejos as OC

class TestComplejo(unittest.TestCase):

    def test_suma(self):
        self.assertEqual(OC.sumaComplejos((2,3), (1,1)), (3,4))
        self.assertEqual(OC.sumaComplejos((5,7), (12,4)), (17,11))

    def test_resta(self):
        self.assertEqual(OC.restaComplejos((2,3), (1,1)), (1,2))
        self.assertEqual(OC.restaComplejos((5,7), (12,4)), (-7,3))

    def test_producto(self):
        self.assertEqual(OC.multiComplejos((2,3), (1,1)), (-1,5))
        self.assertEqual(OC.multiComplejos((4,5), (6,2)), (14,38))

    def test_division(self):
        self.assertAlmostEqual(OC.divisionComplejos((2,3), (1,1))[0], 2.5)
        self.assertAlmostEqual(OC.divisionComplejos((2,3), (1,1))[1], 0.5)

    def test_modulo(self):
        self.assertEqual(OC.moduloComplejos((3,4)), 5)
        self.assertEqual(OC.moduloComplejos((5,12)), 13)

    def test_conjugado(self):
        self.assertEqual(OC.conjugadoComplejos((2,3)), (2,-3))
        self.assertEqual(OC.conjugadoComplejos((5,-19)), (5,19))

    def test_cart_a_polar_y_polar_a_cart(self):
        a = (3, 4)
        p = OC.cartpolarComplejos(a)
        self.assertAlmostEqual(OC.moduloComplejos(a), p[0])
        self.assertAlmostEqual(OC.faseComplejos(a), p[1])
        self.assertAlmostEqual(OC.polarcartComplejos(p)[0], 3, places=5)
        self.assertAlmostEqual(OC.polarcartComplejos(p)[1], 4, places=5)

    def test_fase(self):
        self.assertAlmostEqual(OC.faseComplejos((0,1)), 1.57079632679, places=5)
        self.assertAlmostEqual(OC.faseComplejos((1, 3**0.5)), 1.04719755, places=5)

if __name__ == "__main__":
    unittest.main()