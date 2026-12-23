"""Generate synthetic sensor measurements for the profiling examples.

Usage:
    python generate_data.py                  # 5000 rows -> measurements.csv
    python generate_data.py 50000 big.csv    # custom size and file name
    python generate_data.py 100000 big.csv 500   # ... and number of sensors
"""

import csv
import random
import sys


def generate_rows(n_rows: int, n_sensors: int = 50, seed: int = 42) -> list[dict]:
    """Return n_rows measurements as dictionaries.

    Each sensor has its own base temperature; roughly 0.2 % of readings
    are spikes several degrees above normal. A fixed seed makes the data
    identical on every run, so measurements can be compared.
    """
    rng = random.Random(seed)
    base = {f"S{i:03d}": rng.uniform(15.0, 25.0) for i in range(1, n_sensors + 1)}
    sensors = list(base)

    rows = []
    for time in range(n_rows):
        sensor = rng.choice(sensors)
        temperature = rng.gauss(base[sensor], 1.5)
        if rng.random() < 0.002:
            temperature += rng.uniform(12.0, 20.0)
        rows.append(
            {"time": time, "sensor": sensor, "temperature": round(temperature, 2)}
        )
    return rows


def write_csv(rows: list[dict], path: str) -> None:
    """Write measurements to a CSV file."""
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["time", "sensor", "temperature"])
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    n_rows = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    path = sys.argv[2] if len(sys.argv) > 2 else "measurements.csv"
    n_sensors = int(sys.argv[3]) if len(sys.argv) > 3 else 50
    write_csv(generate_rows(n_rows, n_sensors), path)
    print(f"{n_rows} rows from {n_sensors} sensors written to {path}")


if __name__ == "__main__":
    main()
