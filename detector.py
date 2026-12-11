"""Abstract fault detector interface."""

from abc import ABC, abstractmethod

from ring_buffer import RingBuffer


class Detector(ABC):
    """Base class for fault detectors working on the channel's buffer."""

    def __init__(self, cost: int):
        self.cost = cost

    @abstractmethod
    def detect(self, buffer: RingBuffer) -> bool:
        """Return True if the buffer content indicates a sensor error."""
