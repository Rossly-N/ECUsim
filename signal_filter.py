"""Abstract filter interface."""

from abc import ABC, abstractmethod

from ring_buffer import RingBuffer


class Filter(ABC):
    """Base class for integer-only filters with a computational cost."""

    def __init__(self, n: int, cost: int):
        self.n = n          # window length
        self.cost = cost    # clock cycles per call

    @abstractmethod
    def apply(self, buffer: RingBuffer) -> int:
        """Filter the newest sample using the channel's buffer; return int."""
