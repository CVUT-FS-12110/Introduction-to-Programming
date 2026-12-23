"""Peak memory: loading all rows versus processing them one by one.

Usage:
    python generate_data.py 100000 big.csv
    python memory_demo.py big.csv
"""

import csv
import sys
import tracemalloc

from report import load_measurements, overall_mean


def mean_from_list(path: str) -> float:
    """Load all rows into memory, then compute the mean."""
    return overall_mean(load_measurements(path))


def mean_streaming(path: str) -> float:
    """Compute the mean while reading; only one row is in memory at a time."""
    total = 0.0
    count = 0
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            total += float(row["temperature"])
            count += 1
    return total / count


def peak_memory(function, path: str) -> None:
    tracemalloc.start()
    result = function(path)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"{function.__name__:>15}: mean {result:.4f}, peak {peak / 1_000_000:.1f} MB")


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "measurements.csv"
    peak_memory(mean_from_list, path)
    peak_memory(mean_streaming, path)
