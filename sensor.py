"""Abstract sensor: ADC conversion and error injection live here once."""

from abc import ABC, abstractmethod

import numpy as np

import config
import sim_params as sp


class Sensor(ABC):
    """Base class for all sensors.

    Subclasses only define the true signal (`true_value`) and their
    physical parameters. Noise, ADC quantization and error injection
    are inherited.
    """

    def __init__(self, meas_range, noise, seed=None):
        self.lo, self.hi = meas_range
        self.noise_mean, self.noise_std = noise
        self._rng = np.random.default_rng(seed)
        self._stuck_left = 0         # remaining cycles of a stuck-at error
        self._last_raw = 0           # last raw value returned
        self.n_error_events = 0

    @abstractmethod
    def true_value(self, t: float) -> float:
        """Noise-free physical value at time t (seconds)."""

    def _adc(self, physical: float) -> int:
        """Clip to the measuring range and map linearly to 0..ADC_MAX."""
        p = min(max(physical, self.lo), self.hi)
        frac = (p - self.lo) / (self.hi - self.lo)
        return int(round(frac * config.ADC_MAX))

    def read(self, t: float):
        """Return (true_value, raw_value, error_label) at time t."""
        true = self.true_value(t)
        noisy = true + self._rng.normal(self.noise_mean, self.noise_std)
        raw = self._adc(noisy)
        error = False

        if self._stuck_left > 0:                       # stuck-at in progress
            self._stuck_left -= 1
            raw, error = self._last_raw, True
        elif self._rng.random() < sp.P_ERROR_START:  # new error event
            self.n_error_events += 1
            if self._rng.random() < sp.P_SPIKE:      # spike: 1 sample
                raw = int(self._rng.choice([sp.ADC_MIN, config.ADC_MAX]))
            else:                                        # stuck-at: 0.5 .. 2 s
                self._stuck_left = int(self._rng.integers(
                    sp.STUCK_MIN_CYCLES, sp.STUCK_MAX_CYCLES + 1)) - 1
                raw = self._last_raw
            error = True

        self._last_raw = raw
        return true, raw, error
