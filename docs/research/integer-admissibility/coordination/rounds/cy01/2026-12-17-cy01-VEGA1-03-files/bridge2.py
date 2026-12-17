"""VEGA1/03 Run 6: small checks for the bridge."""

import time
from fractions import Fraction

T0 = time.time()


def maj(a, b, c):
    return 1 if a + b + c >= 2 else 0


def lam(n):
    return (3 * n + 1) // 4


def c1():
    N = 1 << 20
    cnt = {4: 0, 8: 0, 12: 0}
    cnt_c = {4: 0, 8: 0, 12: 0}
    for n in range(N):
        # borrow word: w = Lambda(n) xor (n ^ n>>1 ^ n>>2)
        w = lam(n) ^ (n ^ (n >> 1) ^ (n >> 2))
        for i in cnt:
            cnt[i] += (w >> i) & 1
        if n & 1:
            # carry word of VEGA1/01 Lemma 1.1: (3n+1)/2 xor ((n xor 2n+1) >> 1)
            cw = ((3 * n + 1) >> 1) ^ ((n ^ (2 * n + 1)) >> 1)
            for i in cnt_c:
                cnt_c[i] += (cw >> i) & 1
    print("C1 share of w_i = 1 over n < 2^20:", {i: str(Fraction(v, N)) + f" = {v / N:.6f}" for i, v in cnt.items()}, "; 1/6 = 0.166667")
    print("   share of carry-word bit i = 1 over odd n < 2^20:", {i: f"{v / (N // 2):.6f}" for i, v in cnt_c.items()})


def c2():
    M = 3000
    cur = list(range(2 * M))
    worst = []
    for k in range(1, 13):
        cur = [lam(v) for v in cur]  # cur[n] = Lambda^k(n) for n < 2M
        mx = 0
        for a in range(0, M, 7):
            ca = cur[a]
            for b in range(M):
                d = cur[a + b] - ca - cur[b]
                if d > mx or -d > mx:
                    mx = abs(d)
        worst.append(mx)
    print("C2 max |Lambda^k(a+b) - Lambda^k(a) - Lambda^k(b)| for k = 1..12 (a in steps of 7, b < 3000):", worst)


def level(ell, c):
    lo, hi = 1 << (ell - 1), 1 << ell
    N = hi - lo
    img = [0] * N
    kap = bytearray(N)
    prev = None
    for n in range(lo, hi):
        v = 3 * n + c
        k = 1 if v >= (1 << (ell + 1)) else 0
        y = v >> (1 + k)
        assert lo <= y < hi, (ell, c, n)
        img[n - lo] = y - lo
        kap[n - lo] = k
        lift = y + (N if k else 0)
        assert prev is None or lift >= prev
        prev = lift
    assert prev <= img[0] + lo + N
    # periodic orbit from any start: iterate N times then walk the cycle
    x = 0
    for _ in range(N):
        x = img[x]
    q = p = 0
    y = x
    while True:
        q += 1
        p += kap[y]
        y = img[y]
        if y == x:
            break
    return q, p


def c3():
    import math
    for c in (-1, 0, 1, 2, 3):
        signs = []
        rows = []
        for ell in range(4, 19):
            q, p = level(ell, c)
            s = "+" if (1 << (q + p)) > 3**q else "-"
            signs.append(s)
            rows.append((ell, q, p))
        print(f"C3 c = {c:2d}: sign of 2^(q+p) - 3^q for ell = 4..18: {''.join(signs)}   (q, p) at ell = 12, 18: {rows[8][1:]}, {rows[14][1:]}")
    for ell in (12, 16, 20):
        lo, hi = 1 << (ell - 1), 1 << ell
        out = []
        for c in (-1, 0, 1, 2, 3):
            num = den = 0.0
            for n in range(lo, hi):
                v = 3 * n + c
                k = 2 if v >= (1 << (ell + 1)) else 1
                r = v & ((1 << k) - 1)
                wgt = 1.0 / (n * n)
                num += (c - r) * wgt
                den += wgt
            out.append(round(num / den, 4))
        print(f"   weighted mean defect A_ell(c), ell = {ell}, c = -1..3: {out}")


def c4():
    run1 = {1: [(2, 1), (2, 1), (7, 4), (7, 4), (12, 7), (12, 7), (53, 31), (53, 31), (94, 55), (253, 148), (412, 241), (665, 389), (971, 568), (665, 389), (665, 389), (665, 389), (665, 389), (665, 389), (15601, 9126), (15601, 9126), (31867, 18641)],
            0: [(2, 1), (2, 1), (2, 1), (7, 4), (7, 4), (19, 11), (12, 7), (12, 7), (89, 52), (65, 38), (171, 100), (701, 410), (53, 31), (1607, 940), (412, 241), (2925, 1711), (1742, 1019), (8498, 4971), (18473, 10806), (6344, 3711), (20974, 12269)]}
    # n/u is a convergent or an intermediate fraction of log2 3 exactly if it is a best one-sided approximation:
    # no fraction with a smaller denominator on the same side of log2 3 is at least as close.
    def is_cf(n, u):
        below = (1 << n) < 3**u  # n/u < alpha
        for u2 in range(1, u):
            # nearest fraction on the same side with denominator u2
            n2 = (3**u2).bit_length() - 1 if below else (3**u2).bit_length()
            # same side by construction; closer to alpha than n/u ?
            if below:
                if n2 * u >= n * u2:
                    return False
            else:
                if n2 * u <= n * u2:
                    return False
        return True
    for c, lst in run1.items():
        res = [(q + p, q, is_cf(q + p, q)) for q, p in sorted(set(lst))]
        print(f"C4 c = {c}: (n, u, best one-sided approximation among smaller-or-equal denominators):", res)


if __name__ == "__main__":
    c1()
    c2()
    c3()
    c4()
    print(f"wall time {time.time() - T0:.1f} s")
