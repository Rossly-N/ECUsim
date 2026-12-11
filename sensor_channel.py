"""One sensor channel: sensor + ring buffer + filter + (optional) detector."""

from ring_buffer import RingBuffer
from sensor import Sensor
from signal_filter import Filter
from detector import Detector


class SensorChannel:
    def __init__(self, name: str, sensor: Sensor, filt: Filter,
                 detector: Detector = None):
        self.name = name
        self.sensor = sensor
        self.filter = filt
        self.detector = detector
        self.buffer = RingBuffer()

    @property
    def cost(self) -> int:
        return self.filter.cost + (self.detector.cost if self.detector else 0)

    def step(self, t: float):
        """Run one cycle. Returns (true, raw, filtered, error, detected, cost)."""
        true, raw, error = self.sensor.read(t)      # 1. sampling
        self.buffer.push(raw)                       # 2. buffering
        filtered = self.filter.apply(self.buffer)   # 3. filtering (polymorphic)
        detected = -1                               # 4. evaluation (-1: no detector)
        if self.detector is not None:
            detected = int(self.detector.detect(self.buffer))
        return true, raw, filtered, int(error), detected, self.cost
