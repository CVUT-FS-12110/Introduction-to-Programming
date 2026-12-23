"""Wall time versus CPU time.

perf_counter measures elapsed (wall) time, process_time measures the time
the CPU spent executing this process. Waiting does not consume CPU time.

Usage: python cpu_vs_wall.py
"""

import time


def wait_for_device() -> None:
    """Simulate waiting for a disk, network or sensor (I/O-bound)."""
    time.sleep(0.5)


def compute() -> int:
    """Do some pure computation (CPU-bound)."""
    return sum(i * i for i in range(3_000_000))


def measure(function) -> None:
    wall_start = time.perf_counter()
    cpu_start = time.process_time()
    function()
    wall = time.perf_counter() - wall_start
    cpu = time.process_time() - cpu_start
    print(f"{function.__name__:>16}: wall {wall:.3f} s, CPU {cpu:.3f} s")


if __name__ == "__main__":
    measure(wait_for_device)
    measure(compute)
