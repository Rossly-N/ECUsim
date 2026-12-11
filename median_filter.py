"""N-size median filter (integer arithmetic)."""

import numpy as np

from signal_filter import Filter
from ring_buffer import RingBuffer


class MedianFilter(Filter):
    def __init__(self, n: int = 5, cost: int = 60):
        super().__init__(n, cost)

    def apply(self, buffer: RingBuffer) -> int:
        window = np.sort(buffer.last(self.n).astype(np.int32))
        m = len(window)
        if m % 2:                                     # odd: middle element
            return int(window[m // 2])
        return int((window[m // 2 - 1] + window[m // 2]) // 2)   # even: int mean
