"""Sensor report: the original, slow version (starting point of the walkthrough).

Kept unchanged so that the optimized version in report.py can be compared
with it, both for correctness (tests) and for speed (measurements).

Usage:
    python report_slow.py [measurements.csv]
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


def unique_sensors(rows: list[dict]) -> list[str]:
    """Return sensor names in the order of their first appearance."""
    sensors = []
    for row in rows:
        if row["sensor"] not in sensors:
            sensors.append(row["sensor"])
    return sensors


def sensor_summary(rows: list[dict], sensor: str) -> dict:
    """Return count, mean and maximum temperature of one sensor."""
    values = [row["temperature"] for row in rows if row["sensor"] == sensor]
    return {
        "sensor": sensor,
        "count": len(values),
        "mean": sum(values) / len(values),
        "max": max(values),
    }


def overall_mean(rows: list[dict]) -> float:
    """Return the mean temperature of all measurements."""
    return sum(row["temperature"] for row in rows) / len(rows)


def find_anomalies(rows: list[dict]) -> list[dict]:
    """Return measurements more than ANOMALY_THRESHOLD above the overall mean."""
    anomalies = []
    for row in rows:
        if row["temperature"] > overall_mean(rows) + ANOMALY_THRESHOLD:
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
    summaries = [sensor_summary(rows, sensor) for sensor in unique_sensors(rows)]
    anomalies = find_anomalies(rows)
    return format_report(summaries, anomalies)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "measurements.csv"
    rows = load_measurements(path)
    report = build_report(rows)
    with open("report.txt", "w", encoding="utf-8") as file:
        file.write(report)
    print(f"Report for {len(rows)} measurements written to report.txt")


if __name__ == "__main__":
    main()
