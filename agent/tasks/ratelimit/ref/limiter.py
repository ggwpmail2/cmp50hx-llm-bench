import time


class TokenBucket:
    def __init__(self, rate, burst, clock=time.monotonic):
        self.rate, self.burst, self.clock = rate, burst, clock
        self.tokens = float(burst)
        self.last = clock()

    def _refill(self):
        now = self.clock()
        self.tokens = min(self.burst, self.tokens + (now - self.last) * self.rate)
        self.last = now

    def allow(self, cost=1):
        self._refill()
        if self.tokens >= cost - 1e-9:
            self.tokens -= cost
            return True
        return False

    def retry_after(self, cost=1):
        self._refill()
        if self.tokens >= cost - 1e-9:
            return 0
        return (cost - self.tokens) / self.rate
