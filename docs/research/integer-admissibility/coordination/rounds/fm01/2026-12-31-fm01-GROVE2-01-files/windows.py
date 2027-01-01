"""First integer witnesses to the ceiling on visits within one window."""

import csv
import sys
from time import monotonic


def check(q: int, n: int, deadline: float) -> list[int | str]:
    low = 1 << n
    high = 2 * low
    k = 1
    power = 1
    while power * q < low:
        power *= q
        k += 1
    end = min(high, (low * low + power - 1) // power)
    stop = min(end, low + 100_000)
    best = 0
    for start in range(low, stop):
        if (start - low) % 8192 == 0:
            print("checkpoint", q, n, start, file=sys.stderr, flush=True)
            if monotonic() > deadline:
                raise TimeoutError((q, n, start))
        x = start
        hits = 0
        for _ in range(n):
            hits += low <= x < high
            x = (q * x + 1) // 2 if x % 2 else x // 2
        if hits > k:
            raise ValueError((q, n, start, hits, k))
        if hits == k:
            return [q, n, k, end, start - low + 1, hits, "attained", start]
        best = max(best, hits)
    label = "miss" if stop == end else "open"
    return [q, n, k, end, stop - low, best, label, ""]


if __name__ == "__main__":
    deadline = monotonic() + 90
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow("q,n,k,end_exclusive,checked,best_checked,status,witness".split(","))
    count = 0
    for multiplier in (5, 7, 3):
        for size in range(1, 49):
            output.writerow(check(multiplier, size, deadline))
            sys.stdout.flush()
            count += 1
    print("completed rows", count, file=sys.stderr)
