"""Test a single class of starts at the first failure of the lift."""

from collections import Counter
from time import monotonic

low = 1 << 137
step = 1 << 117
power = 5**59
deadline = monotonic() + 25
j = 0
first = None
counts = Counter()
while (low + 27 + j * step) * power < low * low:
    if j % 512 == 0:
        print("checkpoint", j, dict(counts), first)
        if monotonic() > deadline:
            raise TimeoutError(j)
    x = low + 27 + j * step
    hits = 0
    for _ in range(137):
        hits += low <= x < 2 * low
        x = (5 * x + 1) // 2 if x % 2 else x // 2
    if not j:
        print("control", hits)
    if hits > 60:
        raise ValueError((j, hits))
    if hits == 60 and first is None:
        first = j
    counts[hits] += 1
    j += 1
print("finished", j, dict(counts), first)
