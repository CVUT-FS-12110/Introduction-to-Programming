"""Testy pro calculator.py — části 1 (první testy), 2 (AAA) a 4 (výjimky)."""

import pytest

from calculator import add, divide, multiply


# --- část 1: první testy ---


def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_add_negative_numbers():
    assert add(-1, -1) == -2


def test_add_wrong_expectation_fixed():
    assert add(2, 2) == 4  # původně úmyslně špatně, opraveno


def test_divide_basic():
    assert divide(10, 2) == 5.0


def test_divide_decimal_result():
    assert divide(7, 2) == 3.5


# --- část 2: Arrange–Act–Assert ---


def test_total_price_with_quantity():
    # Arrange: připrav data
    unit_price = 50
    quantity = 3

    # Act: zavolej testovanou funkci
    total = multiply(unit_price, quantity)

    # Assert: ověř výsledek
    assert total == 150


# --- část 4: výjimky ---


def test_divide_by_zero_raises():
    """Stačí typ výjimky."""
    with pytest.raises(ValueError):
        divide(10, 0)


def test_divide_by_zero_message():
    """match ověří i text zprávy (je to regulární výraz)."""
    with pytest.raises(ValueError, match="divide by zero"):
        divide(10, 0)


def test_divide_valid_input_no_exception():
    """Důležité je i to, že na platném vstupu výjimka NENÍ."""
    assert divide(10, 2) == 5.0
