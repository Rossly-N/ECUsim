"""Fixed-size circular buffer (int16), no growth allowed."""

import numpy as np

import config


class RingBuffer:
    """Fixed-length circular buffer holding the most recent raw values."""

    def __init__(self, size: int = config.BUFFER_SIZE):
        self.size = size
        self._data = np.zeros(size, dtype=np.int16)
        self._head = 0       # index where the next value is written
        self.count = 0       # number of valid values (<= size)

    def push(self, value: int) -> None:
        self._data[self._head] = value
        self._head = (self._head + 1) % self.size
        if self.count < self.size:
            self.count += 1

    def last(self, n: int) -> np.ndarray:
        """Return the n most recent values, oldest first (n is capped at count)."""
        n = min(n, self.count)
        idx = (self._head - n + np.arange(n)) % self.size
        return self._data[idx]

    def newest(self) -> int:
        return int(self._data[(self._head - 1) % self.size])
