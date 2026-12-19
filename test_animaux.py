import unittest

from animaux import Animal, Chien, Chat, Vache, Robot


class TestAnimaux(unittest.TestCase):
    def test_chien(self):
        self.assertEqual(Chien().parler(), "Ouawwww !")

    def test_chat(self):
        self.assertEqual(Chat().parler(), "Miaouuuu !")

    def test_vache(self):
        self.assertEqual(Vache().parler(), "Meuhhhh !")

    def test_animal_leve_une_erreur(self):
        with self.assertRaises(NotImplementedError):
            Animal().parler()

    def test_robot_duck_typing(self):
        robot = Robot()
        self.assertNotIsInstance(robot, Animal)
        self.assertEqual(robot.parler(), "Bip bip !")


if __name__ == "__main__":
    unittest.main()