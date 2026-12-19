import unittest

from paiements import CarteBancaire, PayPal, Crypto


class TestPaiements(unittest.TestCase):

    def test_carte_bancaire(self):
        paiement = CarteBancaire(
            500, "4111111111111111", "123"
        )

        resultat = paiement.payer()

        self.assertIn("Carte Bancaire", resultat)
        self.assertIn("500.00", resultat)

    def test_paypal(self):
        paiement = PayPal(
            300, "test@gmail.com", "TOKEN123"
        )

        resultat = paiement.payer()

        self.assertIn("PayPal", resultat)
        self.assertIn("300.00", resultat)

    def test_crypto(self):
        paiement = Crypto(
            700, "wallet001", "BTC"
        )

        resultat = paiement.payer()

        self.assertIn("Crypto", resultat)
        self.assertIn("700.00", resultat)


if __name__ == "__main__":
    unittest.main()