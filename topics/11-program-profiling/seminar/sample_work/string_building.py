"""Is building a string with += really slow? Measure before believing it.

Usage: python string_building.py
"""

from timeit import repeat

LINES = [f"S{i % 50:03d}: n=100, mean=20.00, max=25.00\n" for i in range(1000)]


def with_plus() -> str:
    text = ""
    for line in LINES:
        text += line
    return text


def with_join() -> str:
    return "".join(LINES)


if __name__ == "__main__":
    assert with_plus() == with_join()  # correctness first
    for function in [with_plus, with_join]:
        times = repeat(function, number=1000, repeat=5)
        best = min(times) / 1000  # one call
        print(f"{function.__name__:>10}: {best * 1_000_000:.1f} us per call")
