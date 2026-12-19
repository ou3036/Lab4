
from abc import ABC, abstractmethod


# 1. CLASSE ABSTRAITE : PAIEMENT


class Paiement(ABC):

    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")

        self._montant = float(montant)

    @abstractmethod
    def payer(self):
        pass


# 2. SOUS-CLASSE : CARTE BANCAIRE


class CarteBancaire(Paiement):

    def __init__(self, montant, numero, cvv):
        super().__init__(montant)

        self.numero = numero
        self.cvv = cvv

    # Vérification Luhn
    def verifier_luhn(self):
        if not self.numero.isdigit():
            return False

        chiffres = [int(c) for c in self.numero[::-1]]

        total = 0

        for i, chiffre in enumerate(chiffres):
            if i % 2 == 1:
                chiffre *= 2

                if chiffre > 9:
                    chiffre -= 9

            total += chiffre

        return total % 10 == 0

    def payer(self):

        if not self.verifier_luhn():
            raise ValueError("Numéro de carte invalide.")

        if not self.cvv.isdigit() or len(self.cvv) not in (3, 4):
            raise ValueError("CVV invalide.")

        return (
            f"Paiement par Carte Bancaire de "
            f"{self._montant:.2f} DH effectué."
        )


# 3. SOUS-CLASSE : PAYPAL


class PayPal(Paiement):

    def __init__(self, montant, email, token):
        super().__init__(montant)

        self.email = email
        self.token = token

    def payer(self):

        if "@" not in self.email or "." not in self.email.split("@")[-1]:
            raise ValueError("Adresse email invalide.")

        if not self.token:
            raise ValueError("Token API manquant.")

        return (
            f"Paiement PayPal de "
            f"{self._montant:.2f} DH effectué."
        )


# 4. SOUS-CLASSE : CRYPTO


class Crypto(Paiement):

    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)

        self.wallet_id = wallet_id
        self.reseau = reseau

    def payer(self):

        if not self.wallet_id:
            raise ValueError("Identifiant du portefeuille manquant.")

        if self.reseau not in ["BTC", "ETH"]:
            raise ValueError("Réseau non valide.")

        return (
            f"Paiement Crypto de "
            f"{self._montant:.2f} DH effectué "
            f"sur le réseau {self.reseau}."
        )


# 5. FONCTION UTILITAIRE

def traiter_paiements(liste):

    print("\n TRAITEMENT DES PAIEMENTS \n")

    for paiement in liste:

        try:
            confirmation = paiement.payer()
            print(confirmation)

        except ValueError as erreur:
            print("Erreur :", erreur)

    print("\nFIN DU TRAITEMENT \n")


# 6. PROGRAMME PRINCIPAL

if __name__ == "__main__":

    # Création des objets

    paiement1 = CarteBancaire(
        500, "4532015112830366", "123"
    )

    paiement2 = CarteBancaire(
        250, "6011111111111117", "456"
    )

    paiement3 = PayPal(
        300, "client1@gmail.com", "TOKEN123"
    )

    paiement4 = PayPal(
        150, "client2@gmail.com", "TOKEN456"
    )

    paiement5 = Crypto(
        700, "wallet001", "BTC"
    )

    paiement6 = Crypto(
        400, "wallet002", "ETH"
    )

    # Une seule liste contenant tous les paiements

    liste_paiements = [
        paiement1,
        paiement2,
        paiement3,
        paiement4,
        paiement5,
        paiement6
    ]

    # Appel de la fonction de traitement

    traiter_paiements(liste_paiements)
