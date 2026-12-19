import math
import unittest

from formes import Forme, Cercle, Rectangle, Triangle, Carre, CercleColore


class TestFormes(unittest.TestCase):
    def test_aire_cercle(self):
        self.assertAlmostEqual(Cercle(3).aire(), math.pi * 9)

    def test_aire_rectangle(self):
        self.assertEqual(Rectangle(4, 5).aire(), 20)

    def test_aire_triangle(self):
        self.assertEqual(Triangle(6, 2).aire(), 6)

    def test_aire_carre(self):
        self.assertEqual(Carre(4, 4).aire(), 16)

    def test_carre_invalide(self):
        with self.assertRaises(ValueError):
            Carre(4, 5)

    def test_forme_est_abstraite(self):
        with self.assertRaises(TypeError):
            Forme()

    def test_affichage(self):
        self.assertEqual(str(Rectangle(4, 5)), "Rectangle – aire : 20.00")

    def test_couleur(self):
        c = CercleColore(3)
        c.definir_couleur("vert")
        self.assertEqual(c.couleur, "vert")
        with self.assertRaises(ValueError):
            c.definir_couleur("inconnue")


if __name__ == "__main__":
    unittest.main()