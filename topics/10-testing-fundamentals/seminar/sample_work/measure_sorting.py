"""Ruční měření času pomocí time.perf_counter (část 8). Spusťte: python measure_sorting.py"""

import random
import time

from sorting import bubble_sort, builtin_sort

random.seed(42)  # pevný seed: pokaždé stejná data
data = [random.randint(0, 10000) for _ in range(5000)]

start = time.perf_counter()
result_bubble = bubble_sort(data)
bubble_time = time.perf_counter() - start

start = time.perf_counter()
result_builtin = builtin_sort(data)
builtin_time = time.perf_counter() - start

assert result_bubble == result_builtin  # oba musí dát totéž
print(f"bubble sort: {bubble_time:.3f} s, sorted(): {builtin_time:.6f} s")
