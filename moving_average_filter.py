"""N-point moving average filter (integer arithmetic)."""

import numpy as np

from signal_filter import Filter
from ring_buffer import RingBuffer


class MovingAverageFilter(Filter):
    def __init__(self, n: int = 8, cost: int = 20):
        super().__init__(n, cost)

    def apply(self, buffer: RingBuffer) -> int:
        window = buffer.last(self.n)                  # fewer values during warm-up
        total = int(window.sum(dtype=np.int32))       # int32 intermediate
        return total // len(window)                   # integer division
