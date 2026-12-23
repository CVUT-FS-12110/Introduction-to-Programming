"""Testy pro sorting.py — část 8 (správnost, pak test s časovým limitem)."""

import random
import time

import pytest

from sorting import bubble_sort, builtin_sort


@pytest.fixture
def random_data():
    random.seed(42)  # pevný seed: pokaždé stejná data
    return [random.randint(0, 10000) for _ in range(5000)]


def test_both_sorts_give_the_same_result(random_data):
    assert bubble_sort(random_data) == builtin_sort(random_data)


def test_builtin_sort_is_fast(random_data):
    start = time.perf_counter()
    result = builtin_sort(random_data)
    elapsed = time.perf_counter() - start

    assert result == sorted(random_data)
    assert elapsed < 0.5, f"trvalo {elapsed:.3f} s, limit je 0.5 s"
