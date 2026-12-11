"""Longitudinal acceleration sensor."""

import math

import config
from sensor import Sensor


class AccelerationSensor(Sensor):
    name = "acceleration"

    def __init__(self, seed=None):
        super().__init__(config.ACC_RANGE, config.ACC_NOISE, seed)

    def true_value(self, t: float) -> float:
        return 53.0 * math.sin(2.0 * math.pi * 0.5 * t)
