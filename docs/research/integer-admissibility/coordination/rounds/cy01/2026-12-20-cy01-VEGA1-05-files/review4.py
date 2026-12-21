"""VEGA1/05 Run 6: RIGEL1/04 (6), (7), (10), (13)-(17)."""

import itertools
import math
import time
from fractions import Fraction
from math import comb

from qlib import T, make_Q

T0 = time.time()


def base(z):
    return 1 << (z.bit_length() - 1)


def block(x, c):
    Bz = base(x)
    if not x & 1:
        return None
    v = 3 * x + c
    k = 2 if v >= 4 * Bz else 1
    if v % (1 << k):
        return None
    y = v >> k
    return (y, k) if Bz <= y < 2 * Bz else None


def parse_exact(x, c, n):
    """Whole actions under the non-empty-visit rule, exactly n shortcuts. Returns the events or None."""
    ev, prev_ok, used = [], False, 0
    while used < n:
        b = block(x, c)
        if b is not None:
            ev.append(("S", x, b[0], b[1]))
            used += b[1]
            prev_ok, x = True, b[0]
            continue
        if not prev_ok:
            return None
        y = (3 * x + c) >> 1 if x & 1 else x >> 1
        ev.append(("U" if x & 1 else "D", x, y, 1))
        used += 1
        prev_ok, x = False, y
    return ev if used == n else None


def pred_k(z, c):
    Bz = base(z)
    if 4 * z < 6 * Bz + c:
        return 2 if (z - c) % 3 == 0 else 0
    if 2 * z >= 3 * Bz + c:
        return 1 if (z - 2 * c) % 3 == 0 else 0
    return 0


def needs_bit(z, c):
    return bool(z & 1) and (z - 2 * c) % 3 == 0 and 2 * z < 3 * base(z) + c


def decode(z, n, bits, c, Qf):
    out, bi = [z], 0
    while n > 0:
        k = pred_k(z, c)
        if k:
            y = ((1 << k) * z - c) // 3
            n -= k
        else:
            if not needs_bit(z, c):
                y = 2 * z
            else:
                bit = bits[bi]
                bi += 1
                y = 2 * z if bit == Qf(4 * z) else (2 * z - c) // 3
            n -= 1
        out.append(y)
        z = y
    return out, bi


def n_of(u):
    n = 0
    while (1 << n) < 3**u:
        n += 1
    return n


def hword(u):
    """(10): h_i = H*_i - H*_{i-1}, H*_i = ceil(i log2 3) - i."""
    Hs = [0] + [n_of(i) - i for i in range(1, u + 1)]
    return [Hs[i] - Hs[i - 1] for i in range(1, u + 1)]


def dp(u):
    """Legal schedules on the word (10). Returns (count, total H, total M, set of H values as a bitmask)."""
    h = hword(u)
    e = sum(h)
    # state: (previous site is a single success, ups - downs) -> [count, sumH, sumD1, mask]
    st = {(0, 0): [1, 0, 0, 1]}
    for i in range(u):
        new = {}

        def add(key, cnt, sH, sD, mask, dH, dD):
            t = new.setdefault(key, [0, 0, 0, 0])
            t[0] += cnt
            t[1] += sH + dH * cnt
            t[2] += sD + dD * cnt
            t[3] |= mask << dH

        for (ps, bal), (cnt, sH, sD, mask) in st.items():
            add((1, bal), cnt, sH, sD, mask, 0, 0)                       # single success
            add((0, bal - 1), cnt, sH, sD, mask, h[i], h[i])             # success then down failure
            if h[i] == 1 and ps:
                add((0, bal + 1), cnt, sH, sD, mask, 1, 0)               # up failure after a single success
        st = new
    cnt = sH = sD = mask = 0
    for (ps, bal), t in st.items():
        if bal == 0:
            cnt += t[0]
            sH += t[1]
            sD += t[2]
            mask |= t[3]
    return cnt, sH, u * cnt + sD, mask, e


# G1
small = {}
for u in (6, 8, 10, 12):
    n = n_of(u)
    e = n - u
    L = 2 * n + 10
    h10 = hword(u)
    for a in (-1, 1, 5, 7):
        Qf = make_Q(3, a)
        W = totH = 0
        for ones in itertools.combinations(range(1, n), u - 1):
            par = [0] * (n + 1)
            par[0] = par[n] = 1
            for t in ones:
                par[t] = 1
            res = 0
            for k in range(n + 1):
                y = res + (3 << (n + 2))
                for _ in range(k):
                    y = T(y, 3, a)
                if (y & 1) != par[k]:
                    res += 1 << k
            x0 = (1 << L) - (1 << (n + 1)) + res
            xs = [x0]
            for _ in range(n):
                xs.append(T(xs[-1], 3, a))
            assert [x & 1 for x in xs] == par
            odd_t = [t for t in range(n) if par[t]]
            s = [(odd_t[i + 1] if i + 1 < u else n) - odd_t[i] - 1 for i in range(u)]
            h = [1 if 3 * xs[t] + a >= 4 * base(xs[t]) else 0 for t in odd_t]
            assert h == h10, (u, a, x0)
            assert sum(1 for t in range(n) if (2 * xs[t + 1] - a) % 3 == 0) == u + sum(si // 2 for si in s)
            legal = True
            for i in range(u):
                if s[i] == h[i]:
                    continue
                if s[i] == h[i] + 1:
                    continue
                if h[i] == 1 and s[i] == 0 and i >= 1 and s[i - 1] == h[i - 1]:
                    continue
                legal = False
                break
            ev = parse_exact(x0, a, n)
            assert (ev is not None) == legal, (u, a, x0, s, h)
            if not legal:
                continue
            states = [x0] + [t[2] for t in ev]
            assert states[-1] == xs[n]
            bits = [Qf(2 * src) for kind, src, tgt, _ in ev if kind != "S" and needs_bit(tgt, a)]
            bits.reverse()
            out, used = decode(states[-1], n, bits, a, Qf)
            assert out[::-1] == states and used == len(bits)
            H7 = sum(h[i] for i in range(u) if s[i] != h[i])
            assert len(bits) == H7 == sum(h) - sum(1 for i in range(u) if h[i] == 1 and s[i] == 1) and sum(h) == e
            W += 1
            totH += H7
        small[(u, a)] = (W, totH)
    cnt, sH, sM, mask, e2 = dp(u)
    assert all(small[(u, a)] == (cnt, sH) for a in (-1, 1, 5, 7)), (u, small, cnt, sH)
    print(f"G1 u = {u}, n = {n}: growth word (10), (6), the parsing rule, the decoder and (7) on every word, a = -1, 1, 5, 7; legal paths {cnt}, total H {sH}, the same for the four maps and equal to the dynamic programme: PASS", flush=True)


# G2
def trunc7(fr):
    return str(Fraction(math.floor(fr * 10**7), 10**7).__float__())


for u in (32, 306, 512):
    n = n_of(u)
    e = n - u
    h = hword(u)
    assert h[:3] == [1, 1, 0] and "00" not in "".join(map(str, h)) and "111" not in "".join(map(str, h))
    runs = [len(r) for r in "".join(map(str, h[2:])).split("0") if r]
    A, D = runs.count(1), runs.count(2)
    assert A + D == len(runs)
    Wsum = 0
    Hsum = Fraction(0)
    Msum = Fraction(0)
    for f in (0, 1):
        for i in range(A + 1):
            for j in range(D + 1):
                k = f + i + j
                m = u - 2 * k
                if m < k or m < 0:
                    continue
                Wt = comb(A, i) * comb(D, j) * 2**j * comb(m, k)
                Wsum += Wt
                if k:
                    extra = Fraction(k, m) * (e - k - f - Fraction(j, 2))
                    Hsum += Wt * (k + extra)
                    Msum += Wt * extra
    cnt, sH, sM, mask, _ = dp(u)
    assert cnt == Wsum and sH == Hsum and sM == u * cnt + Msum, (u, cnt, Wsum)
    allM = Fraction(u, n) * sum(Fraction(comb(n - 1 - 2 * j, u - 1), comb(n - 1, u - 1)) for j in range(e // 2 + 1))
    print(f"G2 u = {u}, n = {n}: A = {A}, D = {D}; schedules {cnt.bit_length()} bits; (13) and (14) equal the dynamic programme exactly; M/n all {trunc7(allM)}, M/n conditional {trunc7(Fraction(sM, cnt * n))}, H/n conditional {trunc7(Fraction(sH, cnt * n))}", flush=True)

# G3
mu = math.log2(1.5)
a1, a2 = 2 - 3 * mu, 2 * mu - 1


def gap(q):
    t = (1 - 3 * q) ** 3 / (q * (1 - 2 * q) ** 2)
    return a1 * t / (1 + t) + 2 * a2 * t / (1 + 2 * t) - q, t


lo, hi = 1e-9, 1 / 3 - 1e-9
for _ in range(200):
    mid = (lo + hi) / 2
    if gap(mid)[0] > 0:
        lo = mid
    else:
        hi = mid
q = (lo + hi) / 2
t = gap(q)[1]
y = 2 * a2 * t / (1 + 2 * t)
rho = (q + q / (1 - 2 * q) * (mu - q - y / 2)) / (1 + mu)
assert 0.2041016 <= rho <= 0.2041277
print(f"G3 root q = {q:.7f}, rho = {rho:.7f}: inside (12): PASS")

# G4
bad = []
for u in list(range(17, 61)) + [306]:
    n = n_of(u)
    e = n - u
    cnt, sH, sM, mask, _ = dp(u)
    full = mask == (1 << (e + 1)) - 1
    cond = u - e - 1 >= -(-e // 2) + 1
    if cond and not full:
        bad.append(u)
assert not bad, bad
print("G4 the values of H are exactly 0..e whenever u - e - 1 >= ceil(e/2) + 1, for u = 17..60 and u = 306: PASS")

# G5
for a in (-1, 1, 5):
    for x0 in range(1, 5001):
        xs = [x0]
        for _ in range(60):
            xs.append(T(xs[-1], 3, a))
        if min(xs) <= 0:
            continue
        u = sum(x & 1 for x in xs[:60])
        e = 60 - u
        M = sum(1 for t in range(60) if (2 * xs[t + 1] - a) % 3 == 0)
        assert u <= M <= u + e // 2 + 1, (a, x0, u, M)
print("G5 u <= M <= u + floor(e/2) + 1 on 60 steps from every start up to 5000, a = -1, 1, 5: PASS")
print(f"wall time {time.time() - T0:.1f} s")
