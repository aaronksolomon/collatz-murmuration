"""FM01/06. Multiplicity modulo a dyadic width, all output columns."""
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


def check(f, g, a, j, r):
    t = r-1-a%r
    v = g
    for i in range(t):
        v = v ^ (v<<1) ^ ((v<<2) if f==7 else 0)
    wt = (v & ((1<<j)-1)).bit_count()
    loss = max(0, v.bit_length()-j)
    assert wt >= r-loss
    blocks = 0
    while v:
        blocks |= v & ((1<<r)-1)
        v >>= r
    assert blocks == (1<<r)-1
    return wt, t


def maxgap(x, j):
    prev, largest = 0, 1
    x ^= 1
    while x:
        bit = x & -x
        i = bit.bit_length()-1
        largest = max(largest, i-prev)
        prev = i
        x ^= bit
    return max(largest,j-prev)


for f in (3,7):
    total = wrapped = orbits = 0
    for j in range(1,17):
        seen = set()
        for g in range(1,1<<j,2):
            a, _ = factor(g,f)
            r = 1
            while r <= j:
                check(f,g,a,j,r)
                total += 1
                wrapped += a >= r
                r *= 2
            if f==3 and g not in seen:
                w, peak, longest = g, 0, 0
                while w not in seen:
                    seen.add(w)
                    peak = max(peak,w.bit_count())
                    longest = max(longest,maxgap(w,j))
                    w = (w ^ (w<<1)) & ((1<<j)-1)
                assert w == g and peak >= longest
                orbits += 1
    print("f",f,"checks",total,"wrapped",wrapped,"gap orbits",orbits)

total = wrapped = equals = 0
first = None
for j in range(6,25):
    D = (16*j+24)//25
    r = 1 << (D.bit_length()-1)
    for g in range(1,1 << (1+3*j//4),2):
        a, _ = factor(g,3)
        wt, t = check(3,g,a,j,r)
        assert t < D and 4*wt >= j
        total += 1
        wrapped += a>=r
        if 4*wt == j:
            equals += 1
            if first is None:
                first = (j,g,a,r,t,wt)
print("quarter checks",total,"wrapped",wrapped,"equalities for chosen row",equals,
      "first (j,g,a,r,t,wt)",first)
print("OK. RSS bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
