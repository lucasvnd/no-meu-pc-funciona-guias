import unittest

from caixa import soma, troco


class TesteCaixa(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(soma(["pao", "bolo"]), 7.50)

    def test_troco(self):
        self.assertEqual(troco(7.50, 10.00), 2.50)


if __name__ == "__main__":
    unittest.main()
