"""Run the ECU simulation with two channels."""

import config
from acceleration_sensor import AccelerationSensor
from ecu import ECU
from median_filter import MedianFilter
from moving_average_filter import MovingAverageFilter
from sensor_channel import SensorChannel
from temperature_sensor import TemperatureSensor


def main():
    ch_temp = SensorChannel("temperature",
                            TemperatureSensor(seed=config.SEED),
                            MedianFilter(n=5, cost=60))
    ch_acc = SensorChannel("acceleration",
                           AccelerationSensor(seed=config.SEED + 1),
                           MovingAverageFilter(n=8, cost=20))

    ecu = ECU([ch_temp, ch_acc])
    df = ecu.run()
    df.to_csv(config.LOG_FILE, index=False)

    print(f"Cycles run:        {ecu.n_cycles}")
    print(f"Log rows:          {len(df)} -> {config.LOG_FILE}")
    print(f"Max cycle cost:    {ecu.max_cycle_cost} / {config.BUDGET_PER_CYCLE}")
    print(f"Budget overruns:   {ecu.budget_overruns}")
    print(f"Error events:      temperature={ch_temp.sensor.n_error_events}, "
          f"acceleration={ch_acc.sensor.n_error_events}")


if __name__ == "__main__":
    main()
