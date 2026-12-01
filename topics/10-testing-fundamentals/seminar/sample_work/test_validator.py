"""Testy pro validator.py — část 4 (vlastní výjimka a její atributy)."""

import pytest

from validator import ValidationError, validate_age


def test_valid_age():
    assert validate_age(25) == 25


def test_negative_age_raises_validation_error():
    with pytest.raises(ValidationError):
        validate_age(-5)


def test_negative_age_exception_details():
    with pytest.raises(ValidationError) as exc_info:
        validate_age(-5)

    assert exc_info.value.field == "age"
    assert "non-negative" in exc_info.value.message


def test_boundary_ages_are_valid():
    assert validate_age(0) == 0
    assert validate_age(150) == 150
