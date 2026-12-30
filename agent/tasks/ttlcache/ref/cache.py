import time
from collections import OrderedDict


class TTLCache:
    def __init__(self, max_size, ttl, clock=time.monotonic):
        if max_size < 1 or ttl <= 0:
            raise ValueError
        self.max_size, self.ttl, self.clock = max_size, ttl, clock
        self.d = OrderedDict()

    def _purge(self):
        now = self.clock()
        for k in [k for k, (_, exp) in self.d.items() if now >= exp]:
            del self.d[k]

    def set(self, key, value):
        self.d[key] = (value, self.clock() + self.ttl)
        self.d.move_to_end(key)
        self._purge()
        while len(self.d) > self.max_size:
            self.d.popitem(last=False)

    def get(self, key, default=None):
        if key in self:
            self.d.move_to_end(key)
            return self.d[key][0]
        return default

    def __contains__(self, key):
        return key in self.d and self.clock() < self.d[key][1]

    def delete(self, key):
        alive = key in self
        self.d.pop(key, None)
        return alive

    def __len__(self):
        self._purge()
        return len(self.d)
