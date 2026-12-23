"""Print statistics from a profile saved by cProfile.

Usage:
    python -m cProfile -o profile.prof report_slow.py
    python show_profile.py profile.prof cumulative
    python show_profile.py profile.prof tottime
"""

import sys
from pstats import Stats

path = sys.argv[1] if len(sys.argv) > 1 else "profile.prof"
sort_key = sys.argv[2] if len(sys.argv) > 2 else "cumulative"

stats = Stats(path)
stats.strip_dirs()  # shorter file names in the table
stats.sort_stats(sort_key)
stats.print_stats(12)  # only the 12 most important rows
