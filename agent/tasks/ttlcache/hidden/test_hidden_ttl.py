import unittest
from cache import TTLCache


class Clock:
    def __init__(self):
        self.t = 100.0

    def __call__(self):
        return self.t


class Hidden(unittest.TestCase):
    def setUp(self):
        self.clk = Clock()
        self.c = TTLCache(3, 10, clock=self.clk)

    def test_basic(self):
        self.c.set("a", 1)
        self.assertEqual(self.c.get("a"), 1)
        self.assertIsNone(self.c.get("x"))
        self.assertEqual(self.c.get("x", 5), 5)

    def test_expiry_boundary(self):
        self.c.set("a", 1)
        self.clk.t = 109.999
        self.assertEqual(self.c.get("a"), 1)
        self.clk.t = 110.0
        self.assertIsNone(self.c.get("a"))
        self.assertEqual(len(self.c), 0)

    def test_get_does_not_extend(self):
        self.c.set("a", 1)
        self.clk.t = 105
        self.c.get("a")
        self.clk.t = 111
        self.assertNotIn("a", self.c)

    def test_reset_extends(self):
        self.c.set("a", 1)
        self.clk.t = 105
        self.c.set("a", 2)
        self.clk.t = 112
        self.assertEqual(self.c.get("a"), 2)

    def test_lru(self):
        for k in "abc":
            self.c.set(k, k)
        self.c.get("a")
        self.c.set("d", "d")
        self.assertIn("a", self.c)
        self.assertNotIn("b", self.c)
        self.assertEqual(len(self.c), 3)

    def test_contains_no_touch(self):
        for k in "abc":
            self.c.set(k, k)
        self.assertIn("a", self.c)
        self.c.set("d", "d")
        self.assertNotIn("a", self.c)

    def test_expired_evicted_first(self):
        self.c.set("a", 1)
        self.clk.t = 105
        self.c.set("b", 2)
        self.c.set("c", 3)
        self.c.get("a")
        self.clk.t = 111
        self.c.set("d", 4)
        self.assertEqual(len(self.c), 3)
        for k in "bcd":
            self.assertIn(k, self.c)

    def test_delete(self):
        self.c.set("a", 1)
        self.assertTrue(self.c.delete("a"))
        self.assertFalse(self.c.delete("a"))
        self.c.set("b", 1)
        self.clk.t = 200
        self.assertFalse(self.c.delete("b"))

    def test_validation(self):
        with self.assertRaises(ValueError):
            TTLCache(0, 10)
        with self.assertRaises(ValueError):
            TTLCache(1, 0)
