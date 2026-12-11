"""Fixed-size logger: memory is reserved once before startup."""

import numpy as np
import pandas as pd

LOG_DTYPE = np.dtype([
    ("time_s", np.float64),
    ("channel", "U16"),
    ("true_value", np.float64),
    ("raw_value", np.int16),
    ("filtered_value", np.int16),
    ("error_label", np.int8),
    ("detector_decision", np.int8),
    ("cost", np.int16),
])


class Logger:
    def __init__(self, n_rows: int):
        self._log = np.zeros(n_rows, dtype=LOG_DTYPE)   # allocated once
        self._i = 0

    def write(self, t, channel, true, raw, filtered, error, detected, cost):
        self._log[self._i] = (t, channel, true, raw, filtered, error, detected, cost)
        self._i += 1

    def to_dataframe(self) -> pd.DataFrame:
        return pd.DataFrame(self._log[:self._i])
