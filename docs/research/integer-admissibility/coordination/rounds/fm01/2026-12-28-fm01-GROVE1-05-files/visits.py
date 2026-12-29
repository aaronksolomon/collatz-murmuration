"""FM01 GROVE1/05. Exact finite counts with multiplicities."""
from collections import Counter
import resource
import signal


def guard(sig, frame):
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 2_000_000_000:
        raise MemoryError


signal.signal(signal.SIGALRM, guard)
signal.setitimer(signal.ITIMER_REAL, 0.5, 0.5)
for seed in (7, 1, 13, 17):
    x, first = seed, None
    counts = Counter()
    for i in range(250001):
        j = x.bit_length() - 1
        counts[j] += 1
        if first is None and counts[j] > 16 + 4*j:
            first = (i, j)
        if i in (200000, 250000):
            assert sum(counts.values()) == i+1
            peak = max((v, k) for k, v in counts.items())
            slack = min((16+4*k-v, k) for k, v in counts.items())
            print("seed", seed, "through", i, "first excess (t,j)", first,
                  "maximum (visits,j)", peak, "min occupied (slack,j)", slack,
                  "bands", len(counts))
        x = (5*x+1)//2 if x % 2 else x//2

print("rss bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
