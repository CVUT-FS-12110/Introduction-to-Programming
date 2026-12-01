"""Testy pro bank_account.py — část 6 (stav objektu, fixture)."""

import pytest

from bank_account import BankAccount


# --- bez fixture: každý test si vytváří vlastní objekt ---


def test_create_account_negative_balance_raises():
    with pytest.raises(ValueError, match="negative"):
        BankAccount("Charlie", balance=-100)


def test_deposit_increases_balance():
    account = BankAccount("Alice", balance=100)
    account.deposit(50)
    assert account.balance == 150


def test_withdraw_more_than_balance_raises():
    account = BankAccount("Alice", balance=100)
    with pytest.raises(ValueError, match="insufficient"):
        account.withdraw(100.01)
    assert account.balance == 100  # stav se po chybě nezměnil


# --- s fixture: opakovanou přípravu píšeme jednou ---


@pytest.fixture
def funded_account():
    """Každý test dostane nový účet se zůstatkem 100."""
    return BankAccount("Alice", balance=100)


def test_deposit_increases_balance_with_fixture(funded_account):
    funded_account.deposit(50)
    assert funded_account.balance == 150


def test_withdraw_decreases_balance(funded_account):
    funded_account.withdraw(30)
    assert funded_account.balance == 70


def test_withdraw_entire_balance_leaves_zero(funded_account):
    funded_account.withdraw(100)
    assert funded_account.balance == 0


def test_deposit_zero_raises(funded_account):
    with pytest.raises(ValueError, match="positive"):
        funded_account.deposit(0)
