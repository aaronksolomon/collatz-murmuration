"""FM01/06. Check the local rank consequence at arbitrary offsets."""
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


def dependent(x, q, r, length):
    mask = (1 << length) - 1
    for b in range(min(r, q-length+1)):
        pivots = {}
        for i in range(b, q-length+1, r):
            h = (x >> i) & mask
            relation = 1 << ((i-b)//r)
            while h:
                j = h.bit_length()
                if j not in pivots:
                    pivots[j] = h, relation
                    break
                v, c = pivots[j]
                h ^= v
                relation ^= c
            if not h:
                assert relation
                return b, relation
    return None


def longest(x, q, r):
    lo, hi = 0, r+1
    witness = None
    while hi-lo > 1:
        m = (lo+hi)//2
        w = dependent(x,q,r,m)
        if w:
            lo, witness = m, w
        else:
            hi = m
    return lo, witness


def reps(q):
    if q==256:
        yield 0xf000c09af000669af096f06a65a6a65a000000ff0000ffff00ff00ffffffffff
    elif q==32:
        yield 0xf9ca5e21
    else:
        free = (1<<q)-2
        r = 1
        while r<q:
            free ^= 1 << r
            r *= 2
        h = free
        while True:
            yield h|1
            if not h:
                break
            h=(h-1)&free


for q in (1,2,4,8,16,32,256):
    pairs = Counter()
    maxima = {}
    example = None
    for seed in reps(q):
        x, peak, span = seed, 0, 0
        for t in range(q):
            peak = max(peak, x.bit_count())
            r = 1
            while r <= q:
                length, w = longest(x,q,r)
                span = max(span,length)
                maxima[r] = max(maxima.get(r,0),length)
                if example is None or length>example[0]:
                    example = (length, hex(seed), t, r, w)
                r *= 2
            x = (x ^ (x<<1)) & ((1<<q)-1)
        assert x==seed and span<peak
        pairs[peak,span] += 1
    if q<=16:
        assert q*sum(pairs.values()) == 1<<(q-1)
    print("q",q,"(peak,L): orbits",sorted(pairs.items()))
    print("max L,seed,time,stride,(offset,relation)",example)
    print("stride maxima",maxima)
print("OK. RSS bytes",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
