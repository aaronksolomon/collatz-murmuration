"""GROVE1 wave 3, run 1. Exact signs. Inputs and bounds in run.md."""
from collections import Counter
from math import isqrt
import json
import resource
import signal
import time


def emit(kind, **data):
    print(json.dumps(dict(kind=kind, **data), separators=(",", ":")), flush=True)


def guard(sig, frame):
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 2_000_000_000:
        raise MemoryError


def sign2(u, v):
    """Sign of u+v sqrt(2)."""
    if u == 0:
        return (v > 0) - (v < 0)
    if u < 0:
        return -sign2(-u, -v)
    return 1 if v >= 0 or u*u > 2*v*v else -1


def sign4(a, b, c, d):
    """Sign of a-bp+cp^2-dp^3, p=2^(1/4)."""
    s, t = sign2(a, c), sign2(b, d)
    if not s:
        return -t
    if s != t:
        return s
    return s*sign2(a*a+2*c*c-4*b*d, 2*a*c-b*b-2*d*d)


def strip(a, b, c, d):
    return sign4(a+1, b, c, d) > 0 and sign4(1+2*d, a, b, c) > 0


def prev4(y):
    a, b, c, d = y
    h = sign4(1+2*c, 2*d, a, b)  # 1 + p^2 w
    assert h
    if h > 0:
        x = (2*d, a, b, c)
    else:
        l = 1+2*(a-b+c-d)
        x = (l, a-l, b-a+l, c-b+a-l)
    i, j, k, l = x
    image = (i+j, j+k, k+l, l+(i+1)//2) if i % 2 else (j, k, l, i//2)
    assert image == y and strip(*x)
    return x


def v2(a, b, c, d):
    """Squared complex modulus as a quadratic integer."""
    return a*a+2*c*c-4*b*d, b*b+2*d*d-2*a*c


def test4(seed):
    a, b, c, d = seed
    low = max(0, 4*a-5)  # <= s_min
    y, odd = seed, 0
    for step in range(1, 4097):
        y = prev4(y)
        i, j, k, l = y
        odd += i % 2
        if min(y) < 0:
            return "outside", step
        if y == seed:
            emit("cycle4", minimum=seed, period=step, odd=odd)
            return "cycle", step
        if sign4(i-a, b-j, k-c, d-l) < 0:
            return "lower", step
        if i % 2:  # the ratio does not change on an even step
            u, v = v2(*y)
            top = 5*i+6*j+8*k+9*l  # >= 5s
            factor = (25*low)**2
            if sign2(factor*u-64*top**2, factor*v) >= 0:
                return "bound", step
    emit("open4", seed=seed, steps=step)
    return "open", step


def quartic(X):
    counts = Counter()
    total = depth = 0
    record = None
    # At the minimum a is odd and 4a <= X+1+16/5.
    for a in range(1, (X+5)//4+1, 2):
        if a % 32768 == 1:
            emit("progress4", a=a, counts=counts)
        b0 = isqrt(isqrt(a**4//2))
        c0 = isqrt(a*a//2)
        d0 = isqrt(isqrt(a**4//8))
        for b in range(max(0, b0-1), b0+3):
            for c in range(max(0, c0-1), c0+3):
                for d in (d0, d0+1):
                    u, v = v2(a, b, c, d)
                    if sign2(25*u-64, 25*v) >= 0 or not strip(a, b, c, d):
                        continue
                    if sign4(a-X, -b, c, -d) > 0:
                        continue
                    seed = (a, b, c, d)
                    status, steps = test4(seed)
                    counts[status] += 1
                    total += steps
                    if steps > depth:
                        depth, record = steps, seed
    emit("summary4", minimum_limit=X, candidates=sum(counts.values()),
         counts=counts, inverse_steps=total, longest=depth, seed=record)


def forward(a, b):
    return (a+b, b+(a+1)//2) if a % 2 else (b, a//2)


def quadratic(X):
    # b>=1. Candidate a is floor(b sqrt(2)) or its successor.
    seen = bytearray(2*(X+2))
    vertices = exits = loops = touched = 0
    for b in range(1, X//2+1):
        if b % 524288 == 0:
            emit("progress2", b=b, vertices=vertices, exits=exits)
        t = isqrt(2*b*b)
        if 2*t >= X:
            break
        for a in (t, t+1):
            if (2*b+1)**2 <= 2*a*a or (X-a)**2 < 2*b*b:
                continue
            vertices += 1
            if seen[2*b+a-t]:
                continue
            i, j = a, b
            steps = odd = 0
            while i <= X and (X-i)**2 >= 2*j*j:
                offset = i-isqrt(2*j*j)
                assert j > 0 and offset in (0, 1) and (2*j+1)**2 > 2*i*i
                idx = 2*j+offset
                if seen[idx]:
                    if (i, j) == (a, b):
                        emit("cycle2", seed=[i, j], period=steps, odd=odd)
                        loops += 1
                    break
                seen[idx] = 1
                touched += 1
                steps += 1
                odd += i % 2
                i, j = forward(i, j)
            else:
                exits += 1
    assert touched == vertices == seen.count(1)
    emit("summary2", maximum_limit=X, vertices=vertices, cycles=loops, exits=exits)


def mark(N):
    a, b = 7, 5
    odd = 0
    for j in range(1, N+1):
        odd += a % 2
        a, b = forward(a, b)
        if j & (j-1) == 0:
            emit("mark", step=j, odd=odd, a_bits=a.bit_length(), b_bits=b.bit_length())
        if (a, b) == (7, 5):
            emit("returned", step=j)
            return
    assert (a+1)**2 > 2*b*b and (2*b+1)**2 > 2*a*a
    emit("no_return", steps=N, a_hex=hex(a), b_hex=hex(b))


if __name__ == "__main__":
    assert __debug__
    signal.signal(signal.SIGALRM, guard)
    signal.setitimer(signal.ITIMER_REAL, 0.5, 0.5)
    start = time.monotonic()
    quartic(1 << 20)
    quadratic(1 << 23)
    mark(1 << 18)
    emit("usage", seconds=int(time.monotonic()-start),
         rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
