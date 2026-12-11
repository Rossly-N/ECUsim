"""Run the ECU simulation with two channels."""

import config
import sim_params as sp
from acceleration_sensor import AccelerationSensor
from ecu import ECU
from median_filter import MedianFilter
from moving_average_filter import MovingAverageFilter
from sensor_channel import SensorChannel
from temperature_sensor import TemperatureSensor


def main():
    ch_temp = SensorChannel("temperature",
                            TemperatureSensor(seed=sp.SEED),
                            MedianFilter(n=5, cost=60))
    ch_acc = SensorChannel("acceleration",
                           AccelerationSensor(seed=sp.SEED + 1),
                           MovingAverageFilter(n=8, cost=20))

    ecu = ECU([ch_temp, ch_acc])
    df = ecu.run()
    df.to_csv(sp.LOG_FILE, index=False)

    print(f"Cycles run:        {ecu.n_cycles}")
    print(f"Log rows:          {len(df)} -> {sp.LOG_FILE}")
    print(f"Max cycle cost:    {ecu.max_cycle_cost} / {config.CYCLE_BUDGET}")
    print(f"Budget overruns:   {ecu.budget_overruns}")
    print(f"Error events:      temperature={ch_temp.sensor.n_error_events}, "
          f"acceleration={ch_acc.sensor.n_error_events}")


if __name__ == "__main__":
    main()
