"""CINDER1/01 s.3: the model minimum m*(k), c*, and the printed minimisers. CHALK1, VR01."""
import re
from math import comb, log2, log


def s3(n: int) -> int:
    s = 0
    while n: s += n % 3 != 0; n //= 3
    return s


def below(x: int) -> list[int]:
    """cnt[j] = #{0<=n<x : n has j nonzero ternary digits}."""
    d = []
    while x: d.append(x % 3); x //= 3
    cnt, pre = [0] * 90, 0
    for p in range(len(d) - 1, -1, -1):
        for t in range(d[p]):
            z = pre + (t != 0)
            for j in range(p + 1): cnt[z + j] += comb(p, j) * 2 ** j
        pre += d[p] != 0
    return cnt


def mstar(k: int) -> int:
    lo, hi = below(1 << k), below(2 << k)
    b = [h - l for h, l in zip(hi, lo)]
    a = [comb(k, i - 1) if i >= 1 else 0 for i in range(k + 2)]
    m = 0
    while sum(a[i] * b[m - i] for i in range(max(0, m - 89), min(m, k + 1) + 1)) * 1 < 1 << k:
        m += 1
        if sum(a[i] * b[j] for i in range(k + 2) for j in range(90) if i + j <= m) >= 1 << k: return m
    return m


act = {int(m[1]): int(m[2]) for m in re.finditer(r"k (\d+) min (\d+)", open("out/run4.txt").read())}
ms = {k: mstar(k) for k in range(4, max(act) + 1)}
print("model m*(k), k=4..", max(act), [ms[k] for k in sorted(ms)])
d = [act[k] - ms[k] for k in range(4, 63)]
print("actual-model on 4..62:", {v: d.count(v) for v in sorted(set(d))}, "mean %.3f" % (sum(d) / len(d)))
print("k>=63:", [(k, act[k], ms[k]) for k in sorted(act) if k >= 63])
H = lambda p: -p * log2(p) - (1 - p) * log2(1 - p)
g = log(2) / log(3)
best = (9, 0, 0)
for i in range(1, 20000):
    al = i / 40000
    lo_, hi_ = 1e-9, 0.5                          # least beta with H(al)+g(H(b)+b) >= 1
    if H(al) + g * (H(.5) + .5) < 1: continue
    for _ in range(60):
        mid = (lo_ + hi_) / 2
        lo_, hi_ = (mid, hi_) if H(al) + g * (H(mid) + mid) < 1 else (lo_, mid)
    best = min(best, (al + g * hi_, al, hi_))
print("c* = %.4f at %.3f of bits one, %.3f of trits nonzero" % best)
for k, n in ((28, 2**8 * 3**3 * 39443), (54, 2**27 * 3**4 * 19 * 87211), (62, 2**10 * 3**9 * 19 * 38749 * 310781)):
    print("printed minimiser k=%d: n=%d in range %s, s2+s3=%d" % (k, n, n.bit_length() - 1 == k, bin(n).count("1") + s3(n)))
