"""Coolant temperature sensor."""

import math

import sim_params as sp
from sensor import Sensor


class TemperatureSensor(Sensor):
    name = "temperature"

    def __init__(self, seed=None):
        super().__init__(sp.TEMP_RANGE, sp.TEMP_NOISE, seed)

    def true_value(self, t: float) -> float:
        return 20.0 + 70.0 * (1.0 - math.exp(-t / 140.0))
