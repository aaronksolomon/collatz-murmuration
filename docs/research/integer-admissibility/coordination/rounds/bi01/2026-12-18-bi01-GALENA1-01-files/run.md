# BI01 GALENA1/01 · exact run log

## Run 1 · preregistration, 2026-12-18 Pacific

Q5, Proposition G. For each $K$ from 2 through 1024 compare all pairs of distinct length-$r$ positions across the base-$b$ words $a^1,\ldots,a^K$, overlap allowed and no external padding. Both $(a,b)=(3,2),(2,3)$. Freeze $R(K)\le\lceil5\log_b K\rceil+2$, where $R$ is the longest repeat. One violation rejects this proposed inequality. Dependent control $(4,2)$ through 32. Analytic Frobenius and independent uniform word controls in the work file. For each length find the first exponent with a match, stop at first wholly absent length. Byte keys use exact equality. Recheck witnesses arithmetically and check the final number of keys. Checkpoints at powers of two. Output appended below, no large artifacts.

Sandbox Darwin arm64, system Python 3.9.6, one process, no packages. Command after saving the following source as `work/galena_repeats.py` from the repository-independent scratch working directory is `/usr/bin/timeout 250 /usr/bin/python3 work/galena_repeats.py`. Wall limit 250 seconds, 240-second alarm, 2 GB data limit. At most 1.1 million stored keys of length at most 1624 with one location each. No other research execution.

```python
import resource
import signal

signal.alarm(240)
resource.setrlimit(resource.RLIMIT_DATA, (2000000000, 2000000000))

def digits(v, b):
    out = bytearray()
    while v:
        v, d = divmod(v, b)
        out.append(d)
    return bytes(out)

def first(words, r):
    seen = {}
    for k, word in enumerate(words, 1):
        for j in range(len(word) - r + 1):
            key = word[j:j+r]
            if key in seen:
                return seen[key], (k, j), len(seen)
            seen[key] = (k, j)
    return None, None, len(seen)

def ceiling(k, b):
    power, m = 1, 0
    while power < k**5:
        power *= b
        m += 1
    return m + 2

def scan(a, b, limit):
    words = [digits(a**k, b) for k in range(1, limit+1)]
    ends = [2**i for i in range(1, 11) if 2**i <= limit]
    best = {k: 0 for k in ends}
    record = []
    failed = []
    print(a, b, limit, sum(map(len, words)))
    for r in range(1, max(map(len, words))+2):
        left, right, unique = first(words, r)
        if left is None:
            assert unique == sum(max(0, len(w)-r+1) for w in words)
            print("no repeat", r, unique)
            break
        u, i = left
        v, j = right
        assert left != right and u <= v
        assert a**u // b**i % b**r == a**v // b**j % b**r
        record.append((r, left, right))
        if r > ceiling(max(2, v), b):
            failed.append(record[-1])
        for k in ends:
            if v <= k:
                best[k] = r
    print("records", best)
    print("longest", record[-1], "first violation", min(failed, key=lambda x:x[2]) if failed else None)
    print("onsets", [pair[2][0] for pair in record])

scan(3, 2, 1024)
scan(2, 3, 1024)
scan(4, 2, 32)
```

**Outcome 1.** The host refused the requested data limit at line 5 with ValueError before any powers or comparisons. No counters or output.

## Run 2 · preregistration

Same input, controls, hypothesis, environment, command, time limits and checkpoints as Run 1. Replace the rejected limit call by a 2 GB peak resident memory check before every word. At most 1624 additional keys per word, below the 8 GB allowance even allowing for dictionary growth. Print peak bytes at exit. Full replacement source follows.

```python
import resource
import signal

signal.alarm(240)
def check_memory():
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 2000000000:
        raise MemoryError("2 GB working set")

def digits(v, b):
    out = bytearray()
    while v:
        v, d = divmod(v, b)
        out.append(d)
    return bytes(out)

def first(words, r):
    seen = {}
    for k, word in enumerate(words, 1):
        check_memory()
        for j in range(len(word) - r + 1):
            key = word[j:j+r]
            if key in seen:
                return seen[key], (k, j), len(seen)
            seen[key] = (k, j)
    return None, None, len(seen)

def ceiling(k, b):
    power, m = 1, 0
    while power < k**5:
        power *= b
        m += 1
    return m + 2

def scan(a, b, limit):
    words = [digits(a**k, b) for k in range(1, limit+1)]
    ends = [2**i for i in range(1, 11) if 2**i <= limit]
    best = {k: 0 for k in ends}
    record = []
    failed = []
    print(a, b, limit, sum(map(len, words)))
    for r in range(1, max(map(len, words))+2):
        left, right, unique = first(words, r)
        if left is None:
            assert unique == sum(max(0, len(w)-r+1) for w in words)
            print("no repeat", r, unique)
            break
        u, i = left
        v, j = right
        assert left != right and u <= v
        assert a**u // b**i % b**r == a**v // b**j % b**r
        record.append((r, left, right))
        if r > ceiling(max(2, v), b):
            failed.append(record[-1])
        for k in ends:
            if v <= k:
                best[k] = r
    print("records", best)
    print("longest", record[-1], "first violation", min(failed, key=lambda x:x[2]) if failed else None)
    print("onsets", [pair[2][0] for pair in record])

scan(3, 2, 1024)
scan(2, 3, 1024)
scan(4, 2, 32)
print("peak bytes on Darwin", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```
