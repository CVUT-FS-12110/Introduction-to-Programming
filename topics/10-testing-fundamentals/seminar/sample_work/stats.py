"""Průměr a čtení čísel ze souboru (část 3 a 6)."""

from pathlib import Path


def average(numbers: list[float]) -> float:
    """Return the arithmetic mean of numbers.

    Raises ValueError if numbers is empty.
    """
    if not numbers:
        raise ValueError("Cannot compute average of empty list")
    return sum(numbers) / len(numbers)


def read_numbers_from_file(path: Path) -> list[float]:
    """Read numbers from a text file, one per line. Blank lines are skipped."""
    numbers = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line:
                numbers.append(float(line))
    return numbers
