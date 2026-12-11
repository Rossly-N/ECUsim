"""Additional simulation parameters (sensors, error model, detectors).

The official course constants (timing, ADC, buffer, budget) live in config.py.
"""

import config

# --- ADC --------------------------------------------------------------
ADC_MIN = 0

# --- Sensor error model -----------------------------------------------
EXPECTED_ERRORS = 10               # expected error events per sensor per run
P_ERROR_START = EXPECTED_ERRORS / config.N_CYCLES
P_SPIKE = 0.5                      # share of spike errors (rest: stuck-at)
STUCK_MIN_S = 0.5
STUCK_MAX_S = 2.0
STUCK_MIN_CYCLES = int(round(STUCK_MIN_S * config.F_S))   # 50
STUCK_MAX_CYCLES = int(round(STUCK_MAX_S * config.F_S))   # 200

# --- Sensor parameters ------------------------------------------------
TEMP_RANGE = (-140.0, 150.0)       # deg C
TEMP_NOISE = (0.0, 10.3)           # (mean, std)

ACC_RANGE = (-120.0, 120.0)        # m/s^2
ACC_NOISE = (0.0, 10.5)

# --- Detector parameters ----------------------------------------------
DETECTOR_WINDOW = 8
THRESHOLD_STUCK_COUNT = 8          # identical consecutive samples -> stuck

# --- Output / reproducibility -----------------------------------------
LOG_FILE = "ecu_log.csv"
SEED = 44
