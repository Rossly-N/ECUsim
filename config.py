ADC_BITS = 12                       # number of bits for digitized values
ADC_MAX = 2**ADC_BITS - 1           # maximum value after ADC
F_S = 100                           # sampling rate in Hz
DT = 1 / F_S                        # cycle time in s
DURATION = 60.0                     # simulation time in s
N_CYCLES = int(DURATION * F_S)      # no. cycles
BUF_LEN = 32                        # size of ring buffer
CYCLE_BUDGET = 300                  # computational budget per ECU cycle in clcok cycles



