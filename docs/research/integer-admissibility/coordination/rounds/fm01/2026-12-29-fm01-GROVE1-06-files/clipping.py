"""FM01 GROVE1/06. Test a single explicit time in each larger degree range."""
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


def factor(g, f):
    a = 0
    while True:
        p, h = g, 0
        while p.bit_length() >= f.bit_length():
            d = p.bit_length()-f.bit_length()
            p ^= f << d
            h ^= 1 << d
        if p:
            return a, g
        g = h
        a += 1


for f, limit in [(3, 50), (7, 64)]:
    s = f.bit_length()-1
    checks, maxloss, tightest = 0, (0,), (10**9,)
    for j in range(6, limit+1):
        D = (16*j+24)//25
        b = D if f == 3 else j//2
        r = 1 << (b.bit_length()-1)
        mask = (1 << j)-1
        L = 8*j//25 if f == 3 else j//4
        for g in range(1, 1 << (L+1), 2):
            a, reduced = factor(g, f)
            t = r-1-a
            assert 0 <= t < D
            y = g
            for _ in range(t):
                y = y ^ (y<<1) ^ ((y<<2) if f == 7 else 0)
            deg = s*(r-1)+reduced.bit_length()-1
            assert y.bit_length() == deg+1
            blocks, z = 0, y
            while z:
                blocks |= z & ((1 << r)-1)
                z >>= r
            assert blocks == (1 << r)-1
            w = (y & mask).bit_count()
            lost = (y >> j).bit_count()
            assert lost <= max(0,deg+1-j)
            assert w >= r-max(0,deg+1-j) and 4*w > j
            checks += 1
            tightest = min(tightest,(4*w-j,j,g,t))
            maxloss = max(maxloss,(lost,j,g,t))
    print("f", f, "checks", checks, "min (4w-j,j,g,t)", tightest,
          "max (lost,j,g,t)", maxloss)
print("OK. RSS bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
