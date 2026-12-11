"""Central configuration for the ECU simulation."""

# --- Timing -----------------------------------------------------------
SAMPLE_RATE_HZ = 100
DT = 1.0 / SAMPLE_RATE_HZ          # 10 ms
SIM_DURATION_S = 60
N_CYCLES = SAMPLE_RATE_HZ * SIM_DURATION_S   # 6000

# --- ADC (12 bit) -----------------------------------------------------
ADC_BITS = 12
ADC_MIN = 0
ADC_MAX = 2 ** ADC_BITS - 1        # 4095

# --- Memory -----------------------------------------------------------
BUFFER_SIZE = 32                   # ring buffer length per channel (int16)

# --- Computational budget ---------------------------------------------
BUDGET_PER_CYCLE = 300             # clock cycles for all channels combined

# --- Sensor error model -----------------------------------------------
EXPECTED_ERRORS = 10               # expected error events per sensor per run
P_ERROR_START = EXPECTED_ERRORS / N_CYCLES
P_SPIKE = 0.5                      # share of spike errors (rest: stuck-at)
STUCK_MIN_S = 0.5
STUCK_MAX_S = 2.0
STUCK_MIN_CYCLES = int(round(STUCK_MIN_S * SAMPLE_RATE_HZ))   # 50
STUCK_MAX_CYCLES = int(round(STUCK_MAX_S * SAMPLE_RATE_HZ))   # 200

# --- Sensor parameters ------------------------------------------------
TEMP_RANGE = (-140.0, 150.0)       # deg C
TEMP_NOISE = (0.0, 10.3)           # (mean, std)

ACC_RANGE = (-120.0, 120.0)        # m/s^2
ACC_NOISE = (0.0, 10.5)

# --- Detector parameters ----------------------------------------------
DETECTOR_WINDOW = 8
THRESHOLD_STUCK_COUNT = 8          # identical consecutive samples -> stuck

# --- Output -----------------------------------------------------------
LOG_FILE = "ecu_log.csv"
SEED = 44
