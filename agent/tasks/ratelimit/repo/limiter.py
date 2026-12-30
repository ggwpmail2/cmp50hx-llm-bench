import time


class TokenBucket:
    def __init__(self, rate, burst, clock=time.monotonic):
        self.rate = rate
        self.burst = burst
        self.clock = clock
        self.tokens = burst
        self.last = clock()

    def _refill(self):
        now = self.clock()
        elapsed = now - self.last
        added = int(elapsed * self.rate)
        if added > 0:
            self.tokens += added
            self.last = now

    def allow(self, cost=1):
        self._refill()
        if self.tokens >= cost:
            self.tokens -= cost
            return True
        return False

    def retry_after(self, cost=1):
        self._refill()
        if self.tokens >= cost:
            return 0
        return (cost - self.tokens) // self.rate
