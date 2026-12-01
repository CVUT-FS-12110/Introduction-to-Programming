"""Testy pro palindrome.py — část 5 (regresní test a parametrizace)."""

import pytest

from palindrome import is_palindrome


def test_is_palindrome_ignores_letter_case():
    """Regresní test: původní verze velká písmena nezohlednila."""
    assert is_palindrome("Racecar") is True


@pytest.mark.parametrize(
    "text, expected",
    [
        ("racecar", True),
        ("hello", False),
        ("a", True),  # jeden znak
        ("", True),  # prázdný řetězec
        ("nurses run", True),  # mezery se ignorují
        ("A man a plan a canal Panama", True),  # velikost písmen
    ],
)
def test_is_palindrome_cases(text, expected):
    assert is_palindrome(text) is expected
