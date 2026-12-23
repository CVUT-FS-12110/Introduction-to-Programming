"""Correctness tests: the optimized report must give the same result.

Run: python -m pytest -v
"""

import pytest

import report
import report_slow
from generate_data import generate_rows


@pytest.fixture
def small_rows():
    # Overall mean is 21.0, so the anomaly limit is 31.0.
    return [
        {"time": 0, "sensor": "S002", "temperature": 20.0},
        {"time": 1, "sensor": "S001", "temperature": 10.0},
        {"time": 2, "sensor": "S002", "temperature": 22.0},
        {"time": 3, "sensor": "S001", "temperature": 32.0},
        {"time": 4, "sensor": "S003", "temperature": 21.0},
    ]


@pytest.mark.parametrize("module", [report_slow, report])
def test_report_on_hand_made_data(module, small_rows):
    expected = (
        "S002: n=2, mean=21.00, max=22.00\n"
        "S001: n=2, mean=21.00, max=32.00\n"
        "S003: n=1, mean=21.00, max=21.00\n"
        "Anomalies: 1\n"
        "  t=3 S001 32.00\n"
    )
    assert module.build_report(small_rows) == expected


@pytest.mark.parametrize("module", [report_slow, report])
def test_value_exactly_at_limit_is_not_anomaly(module):
    rows = [
        {"time": 0, "sensor": "S001", "temperature": 0.0},
        {"time": 1, "sensor": "S001", "temperature": 20.0},
    ]
    # Mean 10.0 -> limit 20.0; 20.0 is not strictly above it.
    assert module.find_anomalies(rows) == []


def test_fast_report_equals_slow_report_on_generated_data():
    rows = generate_rows(2000, seed=7)
    assert report.build_report(rows) == report_slow.build_report(rows)
