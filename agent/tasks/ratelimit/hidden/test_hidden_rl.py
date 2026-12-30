import unittest
from limiter import TokenBucket


class Clock:
    def __init__(self):
        self.t = 1000.0

    def __call__(self):
        return self.t


class Hidden(unittest.TestCase):
    def test_cap_after_idle(self):
        c = Clock(); b = TokenBucket(5, 3, clock=c)
        c.t += 3600
        self.assertEqual(sum(b.allow() for _ in range(10)), 3)

    def test_slow_steady(self):
        c = Clock(); b = TokenBucket(5, 1, clock=c)
        ok = 0
        for _ in range(50):
            ok += b.allow()
            c.t += 0.3
        self.assertEqual(ok, 50)

    def test_fractional_accumulates(self):
        c = Clock(); b = TokenBucket(2, 1, clock=c)
        self.assertTrue(b.allow())
        for _ in range(2):
            c.t += 0.2
            self.assertFalse(b.allow())
        c.t += 0.2
        self.assertTrue(b.allow())

    def test_retry_after(self):
        c = Clock(); b = TokenBucket(4, 2, clock=c)
        self.assertEqual(b.retry_after(), 0)
        b.allow(); b.allow()
        self.assertAlmostEqual(b.retry_after(), 0.25, places=6)
        c.t += 0.1
        self.assertAlmostEqual(b.retry_after(), 0.15, places=6)
        self.assertAlmostEqual(b.retry_after(2), 0.4, places=6)
        c.t += 0.15
        self.assertTrue(b.allow())

    def test_cost(self):
        c = Clock(); b = TokenBucket(1, 5, clock=c)
        self.assertTrue(b.allow(5))
        self.assertFalse(b.allow(1))
        c.t += 2.5
        self.assertFalse(b.allow(3))
        self.assertTrue(b.allow(2))
