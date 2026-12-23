"""Compare both report versions on several input sizes.

Data are generated in memory, so loading the file is not part of the
measurement: the question is how build_report scales with the input size.

Usage: python bench.py
"""

from timeit import repeat

import report
import report_slow
from generate_data import generate_rows


def best_time(function, rows, repeats: int = 3) -> float:
    """Return the shortest of several runs, in seconds."""
    return min(repeat(lambda: function(rows), number=1, repeat=repeats))


def main() -> None:
    print(f"{'rows':>6} {'slow [s]':>10} {'fast [s]':>10} {'speedup':>8}")
    previous_slow = None
    for n_rows in [1000, 2000, 4000, 8000]:
        rows = generate_rows(n_rows)
        assert report.build_report(rows) == report_slow.build_report(rows)

        slow = best_time(report_slow.build_report, rows)
        fast = best_time(report.build_report, rows)
        growth = f"  slow x{slow / previous_slow:.1f}" if previous_slow else ""
        print(f"{n_rows:>6} {slow:>10.4f} {fast:>10.4f} {slow / fast:>7.0f}x{growth}")
        previous_slow = slow


if __name__ == "__main__":
    main()
