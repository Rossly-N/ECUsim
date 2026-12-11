"""Rule-based detector: rail values (spike) or constant signal (stuck-at)."""

import config
from detector import Detector
from ring_buffer import RingBuffer


class ThresholdDetector(Detector):
    def __init__(self, stuck_count: int = config.THRESHOLD_STUCK_COUNT, cost: int = 10):
        super().__init__(cost)
        self.stuck_count = stuck_count

    def detect(self, buffer: RingBuffer) -> bool:
        if buffer.count == 0:
            return False
        if buffer.newest() in (config.ADC_MIN, config.ADC_MAX):    # spike at rail
            return True
        w = buffer.last(self.stuck_count)
        return len(w) == self.stuck_count and int(w.max()) == int(w.min())  # stuck
