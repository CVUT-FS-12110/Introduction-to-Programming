"""Sensor report: the optimized version (final state of the walkthrough).

Compared with report_slow.py, only the two measured bottlenecks changed:

1. find_anomalies computes the overall mean once, not once per row,
2. group_by_sensor groups the temperatures in a dictionary by sensor
   in a single pass over the data, and sensor_summaries computes the
   summaries from it, instead of one full pass per sensor.

format_report still builds the text with +=; the profile showed that it
is not a bottleneck, so it was left as it was.

Usage:
    python report.py [measurements.csv]
"""

import csv
import sys

ANOMALY_THRESHOLD = 10.0  # degrees above the overall mean


def load_measurements(path: str) -> list[dict]:
    """Read measurements from a CSV file and convert the column types."""
    rows = []
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            rows.append(
                {
                    "time": int(row["time"]),
                    "sensor": row["sensor"],
                    "temperature": float(row["temperature"]),
                }
            )
    return rows


def group_by_sensor(rows: list[dict]) -> dict[str, list[float]]:
    """Return the temperatures of every sensor, in one pass over the data.

    The dictionary keeps the order of the first appearance of each sensor.
    """
    values_by_sensor = {}
    for row in rows:
        sensor = row["sensor"]
        if sensor not in values_by_sensor:
            values_by_sensor[sensor] = []
        values_by_sensor[sensor].append(row["temperature"])
    return values_by_sensor


def sensor_summaries(rows: list[dict]) -> list[dict]:
    """Return count, mean and maximum temperature of every sensor.

    Sensors are listed in the order of their first appearance.
    """
    summaries = []
    for sensor, values in group_by_sensor(rows).items():
        summaries.append(
            {
                "sensor": sensor,
                "count": len(values),
                "mean": sum(values) / len(values),
                "max": max(values),
            }
        )
    return summaries


def overall_mean(rows: list[dict]) -> float:
    """Return the mean temperature of all measurements."""
    return sum(row["temperature"] for row in rows) / len(rows)


def find_anomalies(rows: list[dict]) -> list[dict]:
    """Return measurements more than ANOMALY_THRESHOLD above the overall mean."""
    limit = overall_mean(rows) + ANOMALY_THRESHOLD  # computed once
    anomalies = []
    for row in rows:
        if row["temperature"] > limit:
            anomalies.append(row)
    return anomalies


def format_report(summaries: list[dict], anomalies: list[dict]) -> str:
    """Return the report as text."""
    text = ""
    for s in summaries:
        text += (
            f"{s['sensor']}: n={s['count']}, "
            f"mean={s['mean']:.2f}, max={s['max']:.2f}\n"
        )
    text += f"Anomalies: {len(anomalies)}\n"
    for row in anomalies:
        text += f"  t={row['time']} {row['sensor']} {row['temperature']:.2f}\n"
    return text


def build_report(rows: list[dict]) -> str:
    """Compute summaries and anomalies and return the formatted report."""
    return format_report(sensor_summaries(rows), find_anomalies(rows))


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "measurements.csv"
    rows = load_measurements(path)
    report = build_report(rows)
    with open("report.txt", "w", encoding="utf-8") as file:
        file.write(report)
    print(f"Report for {len(rows)} measurements written to report.txt")


if __name__ == "__main__":
    main()
