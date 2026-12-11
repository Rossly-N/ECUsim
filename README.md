# ECUsim

Simulated sensor ECU (100 Hz, 6,000 cycles). Run with:

    python main.py

This writes `ecu_log.csv` (12,000 rows: 2 channels x 6,000 cycles).
Requires Python 3.10+, NumPy and Pandas only.

## Files

| File | Class |
|---|---|
| `config.py` | official course constants (timing, ADC, buffer, budget), unchanged |
| `sim_params.py` | extra parameters: sensor ranges/noise, error model, detector settings, seed |
| `ring_buffer.py` | `RingBuffer` (np.int16, 32 values, no growth) |
| `sensor.py` | `Sensor` (abstract): noise, ADC, error injection |
| `temperature_sensor.py`, `acceleration_sensor.py` | concrete sensors |
| `signal_filter.py` | `Filter` (abstract) |
| `moving_average_filter.py`, `median_filter.py` | concrete filters |
| `detector.py` | `Detector` (abstract) |
| `threshold_detector.py`, `nearest_centroid_detector.py` | concrete detectors |
| `sensor_channel.py` | `SensorChannel` |
| `ecu_logger.py` | `Logger` (fixed-size structured array -> DataFrame) |
| `ecu.py` | `ECU` (cycle loop, budget check) |
| `main.py` | two-channel simulation |
| `UML_class_diagram.svg/.png` | part (a) diagram |

## Part (a): answers

**What are the objects to be represented?**
The ECU (cycle loop, budget control), the sensor channels it owns, and the parts of each channel: a sensor, a ring buffer, a filter and optionally a detector. The logger is a further object that stores all results in a fixed-size array.

**Where can abstraction be used? Where can inheritance be used?**
`Sensor`, `Filter` and `Detector` are abstract base classes that fix an interface (`true_value`, `apply`, `detect`) without saying how it is computed. Inheritance lets `Sensor` implement the shared behaviour once (noise, ADC quantisation, spike/stuck-at errors), so `TemperatureSensor` and `AccelerationSensor` only supply their signal waveform and parameters. Filters and detectors share their `cost` attribute in the same way.

**Where in the program do you use polymorphism?**
`SensorChannel.step()` calls `sensor.read()`, `filter.apply()` and `detector.detect()` without knowing the concrete class. A channel can therefore be configured with any sensor/filter/detector combination, and the ECU treats all channels identically.

## Design decisions / assumptions

- **ADC range:** the task text prints "0 to 24095", which is a typo; the official `config.py` has `ADC_MAX = 4095`, which is used.
- **Ring buffer holds raw values.** The task text says the filter result replaces the newest buffer value; here the filtered value is returned and logged instead, so the detector and later filter windows keep seeing true raw data (a moving average on already-filtered values would turn into a recursive filter).
- **Warm-up:** during the first N-1 cycles the filters use the samples available so far.
- **Error model:** each cycle starts an error with probability 10/6000. 50 % are spikes (0 or 4095, one sample), 50 % are stuck-at (frozen for 50..200 cycles = 0.5..2 s). Seed 44 gives 11 / 10 events.
- **Detectors** are implemented but not attached in `main.py`, as the task describes only sensor + filter channels. The log column `detector_decision` is -1 when no detector is present. To use one, pass `detector=ThresholdDetector()` to `SensorChannel`.
- **Cost per cycle** = sum of filter (+ detector) costs over all channels: 60 + 20 = 80 <= 300, no overruns.
- `config.py` is the official file as provided. All other parameters are in `sim_params.py`, so `config.py` can be swapped for another version that keeps the same constant names.
