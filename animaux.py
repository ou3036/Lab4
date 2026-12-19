class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")


class Chien(Animal):
    def parler(self):
        return "Ouawwww !"


class Chat(Animal):
    def parler(self):
        return "Miaouuuu !"


# Extension : nouvel animal
class Vache(Animal):
    def parler(self):
        return "Meuhhhh !"


# Extension : duck typing (Robot n'hérite pas de Animal)
class Robot:
    def parler(self):
        return "Bip bip !"


def faire_parler(animal):
    print(animal.parler())


if __name__ == "__main__":
    print(" Exemple de l'énoncé ")
    animaux = [Chien(), Chat(), Chien()]
    for a in animaux:
        faire_parler(a)

    print(" Extensions ")
    for a in [Vache(), Robot()]:
        faire_parler(a)