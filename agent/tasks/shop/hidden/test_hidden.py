import unittest
from shop.cart import Cart
from shop.money import round_money


class Hidden(unittest.TestCase):
    def test_half_up(self):
        self.assertEqual(round_money(0.125), 0.13)
        self.assertEqual(round_money(2.675), 2.68)
        self.assertEqual(round_money(1.005), 1.01)

    def test_bulk_boundary(self):
        c = Cart(); c.add("a", 10.0, 9)
        self.assertEqual(c.discounted(), 90.0)
        c = Cart(); c.add("a", 10.0, 10)
        self.assertEqual(c.discounted(), 90.0)
        c = Cart(); c.add("a", 10.0, 11)
        self.assertEqual(c.discounted(), 99.0)

    def test_vat_after_discount(self):
        c = Cart(); c.add("a", 10.0, 10)
        self.assertEqual(c.tax(), 18.0)
        self.assertEqual(c.total(), 108.0)

    def test_mixed(self):
        c = Cart(); c.add("a", 0.125, 1); c.add("b", 3.35, 10)
        self.assertEqual(c.discounted(), 30.28)
        self.assertEqual(c.tax(), 6.06)
        self.assertEqual(c.total(), 36.34)
