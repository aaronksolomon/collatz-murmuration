"""Replay the certificates, then check the strip construction and finite identities."""
import csv
from math import isqrt
from pathlib import Path
import resource
import signal


def replay(record):
    masks = {}
    with Path("witness.csv").open() as f:
        for row in csv.DictReader(f):
            if row["test"] == "block":
                k = int(row["k"])
                assert k not in masks
                masks[k] = int(row["mask_or_index"])
    assert sorted(masks) == list(range(5, 1765))
    t = [(5**j).bit_length()-1 for j in range(1766)]
    prefix = [283, 523, 1051, 2075]
    k = 3
    first, total = 8, 0
    for n in range(8, 4097):
        X = 1 << n
        if t[k+1] < n:
            k += 1
        assert 5**k < X < 5**(k+1)
        if n < 12:
            x = prefix[n-8]
        else:
            if n == t[k]+1:
                word = bytearray(t[k])
                for j in range(k):
                    word[t[j]+((masks[k] >> j) & 1)] = 1
                # Lift backwards by individual divisions, no accumulated numerator.
                r, step = 0, 1
                for e in reversed(word):
                    step *= 2
                    r = 2*r - e
                    if e:
                        r = (r + step*((-r*pow(step, -1, 5)) % 5)) // 5
                    assert 0 <= r < step
            x = X+r
        assert X <= x < 2*X
        hits = 0
        for i in range(n):
            if n >= 12 and i < t[k]:
                assert (x & 1) == word[i]
            hits += X <= x < 2*X
            x = (5*x+1 if x & 1 else x) >> 1
        assert hits == k+1, (n, hits, k+1)
        total += hits
        if n == 11 or n % 128 == 0:
            record("replay", first, n, n-first+1, total, hits, "-")
            first, total = n+1, 0


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def mul(x, y):
    return x[0]*y[0]+2*x[1]*y[1], x[1]*y[0]+x[0]*y[1]


def conj(x):
    return x[0], -x[1]


def scale(k, x):
    return k*x[0], k*x[1]


def floor_real(x):
    a, b = x
    return a + (isqrt(2*b*b) if b >= 0 else -1-isqrt(2*b*b))


def nearest(x, q):
    if q < 0:
        return nearest(scale(-1, x), -q)
    return (floor_real(scale(2, x)) + q) // (2*q)


p, M = (0, 1), (1, 1)


def strip(x):
    return (min(x) >= 0 and x != (0, 0) and
            floor_real(conj(x)) >= -1 and floor_real(add(p, scale(-2, conj(x)))) >= 0)


def step(x):
    a, b = x
    if a & 1:
        return a+b, b+(a+1)//2
    return b, a//2


def prescription(m, factor):
    j, power, threshold, digits = 0, (factor, 0), (5, 0), []
    for _ in range(m):
        threshold = mul(threshold, p)
        inc = floor_real(add(power, scale(-1, threshold))) < 0
        if inc:
            j += 1
            power = mul(power, M)
        digits.append(int(inc))
    return j, digits


def construct(n, record):
    m, X = n-6, 1 << n
    j, digits = prescription(m, 6)
    residue, pm = (0, 0), (1, 0)
    for e in reversed(digits):
        pm = mul(p, pm)
        residue = mul(p, residue)
        if e:
            residue = mul((-1, 1), add(residue, (-1, 0)))
    balance = (1, 0)
    while floor_real(add(balance, scale(-1, mul(pm, p)))) < 0:
        balance = mul(balance, M)
    lam = mul(pm, balance)
    norm = mul(lam, conj(lam))[0]
    # The target in the two embeddings is (13 X / 12, (p-2)/4).
    left = mul(add((13*X, 0), scale(-12, residue)), conj(lam))
    right = mul(add((-6, 3), scale(-12, conj(residue))), lam)
    u = nearest(add(left, right), 24*norm)
    v = nearest(mul(p, add(left, scale(-1, right))), 48*norm)
    start = x = add(residue, mul(lam, (u, v)))
    assert X <= floor_real(x) and floor_real(add((7*X, 0), scale(-6, x))) >= 0
    path = []
    for i in range(n):
        assert strip(x)
        if i < m:
            assert (x[0] & 1) == digits[i]
        path.append(x)
        x = step(x)
    hits = sum(X <= floor_real(z) < 2*X for z in path)
    assert len(set(path)) == n and hits >= 2*j-1
    record("tower", n, m, 2*j-1, hits, *start)
    return path


def incidence(n, m, record):
    X = 1 << n
    j, digits = prescription(m, 5)
    bad, starts, lost = 0, 0, 0
    charged = [set() for _ in range(m)]
    for a in range(X//2, 11*X//20+2):
        b0 = isqrt(a*a//2)
        for b in (b0, b0+1):
            x = (a, b)
            if not strip(x) or floor_real(x) < X or floor_real(add((11*X, 0), scale(-10, x))) < 0:
                continue
            path = []
            for _ in range(m):
                path.append(x)
                x = step(x)
            if [z[0] % 2 for z in path] != digits:
                continue
            starts += 1
            assert len(set(path)) == m
            count = 0
            for i, z in enumerate(path):
                if digits[i]:
                    assert X <= floor_real(z) < 2*X
                    if z[0] % 5 == 1:
                        assert z not in charged[i]
                        charged[i].add(z)
                        count += 1
            bad += count
            lost += (a % 5 == 1 or count*2 > j)
    assert starts > 0 and bad == sum(map(len, charged))
    distinct = len(set.union(*charged))
    assert bad <= m*distinct
    record("charge", n, m, starts, bad, distinct, lost)


def sqrt_bound(x, q, unit):
    # Enclose the positive square root of x/q by successive multiples of 1/unit.
    if q < 0:
        return sqrt_bound(scale(-1, x), -q, unit)
    k = isqrt(floor_real(scale(unit*unit, x))//q)
    assert floor_real(add(scale(unit*unit, x), (-k*k*q, 0))) >= 0
    assert floor_real(add(scale(unit*unit, x), (-(k+1)**2*q, 0))) < 0
    return k


def energy(path, record):
    u = 1 << 192
    plus, minus = sqrt_bound(p, 1, u), sqrt_bound((2, -1), 1, u)
    a = [sqrt_bound(conj(z), mul(z, conj(z))[0], u) for z in path]
    y = [-v if z[0] & 1 else v for v, z in zip(a, path)]
    # Products at scale u squared. Include both zero-padding boundaries.
    bound = (a[0]+1)*u
    for w, v, nxt in zip(y, a, a[1:]+[0]):
        c = plus if w >= 0 else minus
        bound += max(abs((nxt+1)*u-c*v), abs(nxt*u-(c+1)*(v+1)))
    assert bound < 3*u*u
    for L in (1, 2, 3, 7, 32, 64, 128, 161):
        def windows(v):
            t = [0]*L + v + [0]*L
            return [sum(t[i:i+L]) for i in range(len(t)-L+1)]
        def square(v):
            return sum(t*t for t in v)
        def triangle(v):
            return sum((L-abs(i-j))*x*z for i, x in enumerate(v)
                       for j, z in enumerate(v) if abs(i-j) < L)
        A, Y = windows(a), windows(y)
        assert square(A) == triangle(a) and square(Y) == triangle(y)
        shift = a + [0]*L
        delta = square([v-w for v, w in zip(shift, [0]*L+a)])
        assert square([v-w for v, w in zip(A[1:], A)]) == delta
        # Exact shift expansion for the rounded data, multiplier h / q.
        h, q = plus+minus, 2*u
        assert square([q*v-h*w for v, w in zip(A[1:], A)]) == (
            (q-h)**2*square(A) + h*q*delta)
        record("energy", len(path), L, (bound*1000+u*u-1)//(u*u),
               square(A), square(Y), delta)


def main():
    assert __debug__
    signal.alarm(180)
    with Path("working_data/evidence.csv").open("x", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("test", "i", "j", "value1", "value2", "value3", "value4"))

        def record(*row):
            writer.writerow(row)
            f.flush()
            print(*row[:4], flush=True)

        replay(record)
        for n in [*range(7, 65), 128, 256, 512]:
            path = construct(n, record)
            if n == 128:
                energy(path, record)
        for n, m in [(12, 4), (16, 5), (20, 5)]:
            incidence(n, m, record)
    print("completed, peak bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


if __name__ == "__main__":
    main()
