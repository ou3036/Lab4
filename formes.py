from abc import ABC, abstractmethod
import math


class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__} – aire : {self.aire():.2f}"


class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2


class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur


class Triangle(Forme):
    def __init__(self, base, hauteur):
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur


# Extension : carré avec vérification des côtés égaux
class Carre(Rectangle):
    def __init__(self, largeur, hauteur):
        if largeur != hauteur:
            raise ValueError("Un carré doit avoir des côtés égaux.")
        super().__init__(largeur, hauteur)


# Extension : mixin qui ajoute une couleur
class ColorMixin:
    CODES = {"rouge": "\033[31m", "vert": "\033[32m", "bleu": "\033[34m"}
    couleur = "bleu"  # couleur par défaut

    def definir_couleur(self, couleur):
        if couleur not in self.CODES:
            raise ValueError("Couleur inconnue.")
        self.couleur = couleur

    def afficher_colore(self):
        print(f"{self.CODES[self.couleur]}{self}\033[0m")


class CercleColore(ColorMixin, Cercle):
    pass


if __name__ == "__main__":
    formes = [
        Cercle(3),
        Rectangle(4, 5),
        Triangle(6, 2)
    ]

    for f in formes:
        print(f)

    print("Extensions ")
    print(Carre(4, 4))

    c = CercleColore(3)
    c.definir_couleur("rouge")
    c.afficher_colore()