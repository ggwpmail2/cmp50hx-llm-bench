import unittest
from shop.cart import Cart


class CartTest(unittest.TestCase):
    def test_simple(self):
        c = Cart()
        c.add("pen", 10.0, 2)
        self.assertEqual(c.total(), 24.0)

    def test_bulk_ten(self):
        c = Cart()
        c.add("pen", 10.0, 10)
        self.assertEqual(c.discounted(), 90.0)
