import unittest
from limiter import TokenBucket


class Clock:
    def __init__(self):
        self.t = 0.0

    def __call__(self):
        return self.t


class LimiterTest(unittest.TestCase):
    def test_burst(self):
        b = TokenBucket(rate=1, burst=3, clock=Clock())
        self.assertEqual([b.allow() for _ in range(4)], [True, True, True, False])
