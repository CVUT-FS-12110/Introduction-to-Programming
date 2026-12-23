"""Testy pro stats.py — část 3 (hraniční případy, desetinná čísla) a 6 (tmp_path)."""

import pytest

from stats import average, read_numbers_from_file


# --- běžné případy ---


def test_average_basic():
    assert average([1, 2, 3, 4, 5]) == 3.0


# --- hraniční případy ---


def test_average_single_element():
    assert average([42]) == 42.0


def test_average_negative_numbers():
    assert average([-1, -2, -3]) == -2.0


def test_average_with_zeros():
    assert average([0, 0, 0]) == 0.0


# --- chybové případy ---


def test_average_empty_list_raises():
    with pytest.raises(ValueError, match="empty"):
        average([])


# --- desetinná čísla ---


def test_average_float_inputs():
    assert average([0.1, 0.2, 0.3]) == pytest.approx(0.2)


# --- část 6: vestavěná fixture tmp_path ---


def test_read_numbers_from_file(tmp_path):
    data_file = tmp_path / "numbers.txt"
    data_file.write_text("1\n2\n\n3\n", encoding="utf-8")

    assert read_numbers_from_file(data_file) == [1, 2, 3]
