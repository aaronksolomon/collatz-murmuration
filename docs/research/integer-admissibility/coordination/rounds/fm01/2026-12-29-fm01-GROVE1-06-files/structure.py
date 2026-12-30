"""FM01/06. Interleaving, two multipliers and one-time rank conditions."""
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


def interleave(g, words):
    k = len(words)
    return sum(((g+(v<<16))>>n & 1) << (n*k+i)
               for i, v in enumerate(words) for n in range(32))


g = 0x135f
R = [0x444c, 0x1e1e, 0x132f, 0xa60e, 0xfe19, 0x1357, 0x5991, 0x1346]
law = R + [x ^ g for x in R]
low = []
bias = []
for u in range(32):
    values = [polynomial(g + (v<<16), u, 32) for v in law]
    assert len({x & 65535 for x in values}) == 1
    low.append((values[0]&65535).bit_count())
    numerators = [sum(1-2*(x >> n & 1) for x in values) for n in range(16, 32)]
    assert all(x % 2 == 0 for x in numerators)
    bias.append([x//2 for x in numerators])  # eight times expected sign
aa, bb = [], []
for u in range(32):
    v = (u+1) % 32
    aa.append(8*(16-2*low[u])+sum(bias[u]))
    bb.append(8*(16-low[v])-sum(max(abs(a), abs(b)) for a, b in zip(bias[u],bias[v])))
print("8x margins", aa, bb)
assert aa == [8,10,6,16,2,2,6,16,14,2,6,4,8,4,2,4]*2
assert bb == [28,28,18,20,2,12,30,12,18,18,32,26,14,10,18,20]*2

R8 = [0x8,0x1357,0x24e,0x1111,0x99e1,0x8abe,0xaab9,0xb9e6]
R64 = []
s = 1114
for _ in range(64):
    s ^= (s<<13) & 0xffffffff
    s ^= s >> 17
    s ^= (s<<5) & 0xffffffff
    R64.append(law[s%16])
seed = interleave(g, R8)
assert seed == 0xf000c09af000669af096f06a65a6a65a000000ff0000ffff00ff00ffffffffff
assert interleave(g, law) == 0x18185151181809f652521b1b41be1be440405ea104048d72e01f50af51ae8b74000000000000ffff00000000ffffffff0000ffff0000ffffffffffffffffffff
for words in (R8, law, R64):
    K = len(words)
    q = 32*K
    h = interleave(g, words)
    rows = [polynomial(h, t, q) for t in range(q)]
    assert h&1 and polynomial(h, q, q)==h and len(set(rows))==q
    for t, x in enumerate(rows):
        u, v = divmod(t, K)
        mult = 1 << (v-1).bit_count() if v else K
        assert (x & ((1 << (16*K))-1)).bit_count() == mult*low[(u+bool(v))%32]
    peak = max(x.bit_count() for x in rows)
    at = [t for t, x in enumerate(rows) if x.bit_count() == peak]
    print("period", q, "peak", peak, "first", at[0], "off",
          max(x.bit_count() for t,x in enumerate(rows) if t%K),
          "peaks with zero top bit", [t for t in at if rows[t].bit_length()<q])
    if q == 256:
        orbit = rows


def step(w, tri):
    return w ^ (w<<1) ^ ((w<<2) if tri else 0)


def divisible(h, f):
    while h.bit_length() >= f.bit_length():
        h ^= f << (h.bit_length()-f.bit_length())
    return not h


for tri in (False,True):
    total = 0
    least = None
    for n in range(6,161):
        d = 1 << (((16*n+24)//25).bit_length()-1)
        for h in range(1, 1 << (1+n//16), 2):
            if divisible(h, 7 if tri else 3):
                continue
            x = h
            for i in range(d-1):
                x = step(x, tri)
            w = (x & ((1 << n)-1)).bit_count()
            assert 4*w > n
            total += 1
            row = (4*w-n, n, h)
            least = row if least is None else min(least,row)
    print("short reduced", 7 if tri else 3, total, "min (4w-j,j,Q)", least)


def rank(x, r, k, tri):
    pivots = {}
    for i in range(r):
        u = sum((x >> (i+r*j) & 1) << j for j in range(k))
        for l in range(1+tri):
            z = (u<<l) & ((1<<k)-1)
            while z:
                h = z.bit_length()
                if h not in pivots:
                    pivots[h] = z
                    break
                z ^= pivots[h]
    return len(pivots)


def all_columns(x, r, k, tri):
    mask = (1<<r)-1
    for t in range(r):
        union = 0
        for j in range(k):
            union |= (x >> (r*j)) & mask
        if union == mask:
            return True
        x = step(x, tri)
    return False


for tri in (False, True):
    cases = Counter()
    for r in (1,2,4,8,16):
        for k in range(1,16//r+1):
            for h in range(1,1<<(r*k),2):
                proper = rank(h,r,k,tri)<k
                active = all_columns(h,r,k,tri)
                cases[proper, active] += 1
                assert not proper or active
    print("rank (proper,all activated)",7 if tri else 3, cases)
for r in (1,2,4,8,16,32,64,128,256):
    k = 256//r
    ranks = Counter(rank(x,r,k,False) for x in orbit)
    active = sum(all_columns(x,r,k,False) for x in orbit)
    print("256 r,k",r,k,"ranks",sorted(ranks.items()),"all activated",active)
    assert active>=sum(n for h,n in ranks.items() if h<k)
print("OK. RSS bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
