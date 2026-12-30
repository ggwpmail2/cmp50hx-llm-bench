import unittest
from cache import TTLCache


class Smoke(unittest.TestCase):
    def test_import(self):
        self.assertTrue(TTLCache)
