"""FM01 GROVE1/06. Two independent descriptions of each of the 256 rows."""
import resource
import signal
from collections import Counter


def guard(*_):
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 10**9:
        raise MemoryError


assert __debug__
signal.signal(signal.SIGALRM, guard)
signal.setitimer(signal.ITIMER_REAL, 0.5, 0.5)
assert 3**200 < 2**317


def subset_indices(k):
    i = k
    while True:
        yield i
        if not i:
            return
        i = (i-1) & k


def polynomial(g, t, n):
    r = 0
    for i in subset_indices(t):
        r ^= g << i
    return r & ((1 << n) - 1)


def evaluate(indices, n):
    # Monomials as masks of variables. No coefficient recurrence.
    return [sum((i & v) == i for i in indices) % 2 for v in range(n)]


def translate(indices, shift, n):
    return {(i + shift) % n for i in indices}


seed = int("f000c09af000669af096f06a65a6a65a000000ff0000ffff00ff00ffffffffff", 16)
q = 256
assert seed & 1 and seed.bit_length() == q
# Expand each x^n=(1+y)^n by the binary digits of n.
gamma = set()
for n in range(q):
    if seed >> n & 1:
        gamma.symmetric_difference_update(subset_indices(n))
Gamma = {(-s) % q for s in gamma}
assert len(Gamma) & 1
rows = []
for t in range(q):
    a = evaluate(translate(Gamma, -1-t, q), q)
    w = sum(bit << (q-1-v) for v, bit in enumerate(a))
    assert w == polynomial(seed, t, q)
    rows.append(w)
assert len(set(rows)) == q and polynomial(seed, q, q) == seed
counts = [x.bit_count() for x in rows]
peak = max(counts)
at = [t for t, c in enumerate(counts) if c == peak]
print("Gamma", len(Gamma), sorted(Gamma))
print("period", len(set(rows)), "max", peak, "times", at)
print("histogram", sorted(Counter(counts).items()))
assert peak == 126 and len(at) == 18 and at[0] == 0
for d in (2, 4, 8, 16):
    g = sum(((seed >> i) & 1) << (i*d) for i in range(q))
    w = g
    cap = (1 << (q*d))-1
    seq = []
    for t in range(q*d):
        u, v = divmod(t, d)
        wt = w.bit_count()
        assert wt == counts[u]*(1 << v.bit_count())
        seq.append(wt)
        w = (w ^ (w << 1)) & cap
    assert w == g and max(seq) == d*peak
    print("length", q*d, "max", max(seq), "peak count", seq.count(max(seq)))
for n in (16, 32):
    print("five terms", n, "tau 0,-2",
          [sum(evaluate(translate({0, 1, 2, 3, 12}, t, n), n)) for t in (0, -2)])


def evolve(g, j, steps, tri):
    mask = (1 << j) - 1
    for _ in range(steps):
        yield g
        g = (g ^ (g << 1) ^ ((g << 2) if tri else 0)) & mask


full = {}
windows = {}
for j in range(1, 17):
    d = (16*j+24)//25
    q = 1 << (j-1).bit_length()
    val = [j+1, j+1]
    win = val.copy()
    phi = [0] * (1 << j)
    for i in range(1, 1 << j):
        phi[i] = (i & 1) ^ ((phi[i >> 1] << 1) ^ (phi[i >> 1] << 2)) & ((1 << j)-1)
    assert len(set(phi)) == 1 << j
    for g in range(1, 1 << j, 2):
        a = list(evolve(g, j, q+1, False))
        b = list(evolve(g, j, q+1, True))
        assert phi[a[1]] == list(evolve(phi[g], j, 2, True))[1]
        for k, seq in enumerate((a, b)):
            assert len(set(seq[:-1])) == q and seq[-1] == g
            weights = [x.bit_count() for x in seq[:-1]]
            win[k] = min(win[k], max(weights[:d]))
            val[k] = min(val[k], max(weights))
            if j == q and j > 1:
                m = q//2
                for t in range(m):
                    lo = seq[t] & ((1 << m)-1)
                    assert seq[t+m] == seq[t] ^ (lo << m)
                    assert 2*max(weights[t], weights[t+m]) >= 3*lo.bit_count()
    if j == q:
        full[q] = val
    windows[j] = win
    print("j", j, "seeds", 1 << (j-1), "D", d, "window", win, "period", val)
for j, win in windows.items():
    d = (16*j+24)//25
    lo, hi = 1 << (d.bit_length()-1), 1 << (j-1).bit_length()
    for k in (0, 1):
        assert full[lo][k] <= win[k] <= full[hi][k]
print("OK. Peak RSS bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
