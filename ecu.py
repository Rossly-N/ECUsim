"""The ECU: cycle loop, budget control and logging."""

import config
from ecu_logger import Logger


class ECU:
    def __init__(self, channels, n_cycles: int = config.N_CYCLES):
        self.channels = list(channels)
        self.n_cycles = n_cycles
        self.logger = Logger(n_cycles * len(self.channels))
        self.budget_overruns = 0
        self.max_cycle_cost = 0

    def run(self):
        """Run all cycles; return the log as a DataFrame."""
        for k in range(self.n_cycles):
            t = k * config.DT
            cycle_cost = 0
            for ch in self.channels:
                true, raw, filt, err, det, cost = ch.step(t)
                cycle_cost += cost
                self.logger.write(t, ch.name, true, raw, filt, err, det, cost)
            self.max_cycle_cost = max(self.max_cycle_cost, cycle_cost)
            if cycle_cost > config.BUDGET_PER_CYCLE:
                self.budget_overruns += 1
        return self.logger.to_dataframe()
