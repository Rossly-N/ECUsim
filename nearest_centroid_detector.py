"""Nearest-centroid detector on two integer features of the buffer."""

import numpy as np

import sim_params as sp
from detector import Detector
from ring_buffer import RingBuffer


class NearestCentroidDetector(Detector):
    """Features: (spread of last N samples, |newest - window mean|).

    Centroids are integer (feature1, feature2) pairs, each with a label
    (False = normal, True = faulty). Distance is L1, computed in int32.
    """

    DEFAULT_CENTROIDS = (
        ((300, 80), False),      # normal noisy signal
        ((0, 0), True),          # stuck-at: no spread at all
        ((2500, 2000), True),    # spike: huge spread and deviation
    )

    def __init__(self, window: int = sp.DETECTOR_WINDOW,
                 centroids=DEFAULT_CENTROIDS, cost: int = 25):
        super().__init__(cost)
        self.window = window
        self.points = np.array([c for c, _ in centroids], dtype=np.int32)
        self.labels = [lab for _, lab in centroids]

    def detect(self, buffer: RingBuffer) -> bool:
        w = buffer.last(self.window).astype(np.int32)
        spread = int(w.max() - w.min())
        dev = abs(int(w[-1]) - int(w.sum(dtype=np.int32)) // len(w))
        feat = np.array([spread, dev], dtype=np.int32)
        dist = np.abs(self.points - feat).sum(axis=1)
        return self.labels[int(np.argmin(dist))]
