import sys
from itertools import product
import numpy as np
sys.path.insert(0, ".")
from polyz import digits, from_bits, trim

# ---------- F_2 helpers on ints ----------
def clmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r

def qr(a, h):
    d = h.bit_length() - 1
    q = 0
    while a and a.bit_length() - 1 >= d:
        s = a.bit_length() - 1 - d
        q |= 1 << s
        a ^= h << s
    return q, a

def dig2(a, h):
    out = []
    while a:
        a, r = qr(a, h)
        out.append(r)
    return out

def s2(a, h):
    return sum(1 for c in dig2(a, h) if c)

def gcd2(a, b):
    while b:
        a, b = b, qr(a, b)[1]
    return a

def pw(a, e):
    r = 1
    while e:
        if e & 1:
            r = clmul(r, a)
        a = clmul(a, a)
        e >>= 1
    return r

# ---------- (a) Theorem 2 ----------
def maps():
    yield "model", 0b10, {1: 0b111}
    h = 0b1011
    G, used = {}, set()
    for r in range(1, 8):
        e = 4 if r in (1, 2, 4) else 3
        for c in range(1 << e):
            g = (1 << e) | c
            if g != h and gcd2(g, h) == 1 and g not in used:
                G[r] = g
                used.add(g)
                break
    yield "M_star", h, G

for name, h, G in maps():
    d = h.bit_length() - 1
    def T(a):
        q, r = qr(a, h)
        return q if r == 0 else qr(clmul(G[r], a), h)[0]
    cycles = {}
    for a0 in range(1, 1 << 11):
        x, seen = a0, set()
        while x not in seen and x.bit_length() <= 80:
            seen.add(x)
            x = T(x)
        if x in seen and x:
            cyc, y = [], x
            while True:
                cyc.append(y)
                y = T(y)
                if y == x:
                    break
            cycles[min(cyc)] = cyc
    bad = eq = 0
    for cyc in cycles.values():
        k = len(cyc)
        m = min(c.bit_length() - 1 for c in cyc)
        Gp = 1
        for c in cyc:
            r = qr(c, h)[1]
            if r:
                Gp = clmul(Gp, G[r])
        diff = pw(h, k) ^ Gp
        dg = diff.bit_length() - 1
        if dg > k * d - m - 1:
            bad += 1
        if dg == k * d - m - 1:
            eq += 1
    print(flush=True, *[], sep='', end='') or print(f"(a) {name}: G={G if name != 'model' else ''} cycles {len(cycles)}, violations {bad}, equality in {eq}")

# ---------- (b) D'' over F_2 ----------
def pair_counts(Gpoly, h):
    ds = [0] + dig2(Gpoly, h) + [0]
    cnt = {}
    for j in range(1, len(ds)):
        p = (ds[j - 1], ds[j])
        if p != (0, 0):
            cnt[p] = cnt.get(p, 0) + 1
    return cnt

def build_T(g, h, b):
    D = h.bit_length() - 1
    q = 2
    T = {}
    for c1 in range(1 << D):
        for c2 in range(1 << D):
            if (c1, c2) == (0, 0):
                continue
            def e(c):
                ds = dig2(clmul(pw(g, b), clmul(c, c)), h)
                ds += [0] * (2 * q - len(ds))
                assert len(ds) <= 2 * q
                return ds
            ep, ej = e(c1), e(c2)
            new = [(ep[q - 1], ej[0] ^ ep[q])]
            for t in range(1, q):
                new.append((ej[t - 1] ^ ep[t - 1 + q], ej[t] ^ (ep[t + q] if t + q < 2 * q else 0)))
            T[(c1, c2)] = [p for p in new if p != (0, 0)]
    return T

def apply_T(T, cnt):
    out = {}
    for p, n in cnt.items():
        for p2 in T[p]:
            out[p2] = out.get(p2, 0) + n
    return out

comp = fails = 0
for D in (2, 3):
    for low in range(1 << D):
        h = (1 << D) | low
        for eg in range(1, D + 2):
            for c in range(1 << eg):
                g = (1 << eg) | c
                Ts = {b: build_T(g, h, b) for b in (0, 1)}
                for n in range(1, 64):
                    bits = bin(n)[2:]
                    cnt = pair_counts(pw(g, int(bits[0])), h)
                    for b in bits[1:]:
                        cnt = apply_T(Ts[int(b)], cnt)
                    via = sum(v for (a1, a2), v in cnt.items() if a2)
                    comp += 1
                    if via != s2(pw(g, n), h):
                        fails += 1
print(flush=True, *[], sep='', end='') or print(f"(b) D'': comparisons {comp}, disagreements {fails}")

# ---------- (c) E'' ----------
def poly_pow(a, e, p):
    r = np.array([1], dtype=np.int64)
    b = a.copy()
    while e:
        if e & 1:
            r = trim(np.convolve(r, b) % p)
        b = trim(np.convolve(b, b) % p)
        e >>= 1
    return r

res = []
for p, Ds, avals, J in ((2, (2, 4, 8), (1,), 6), (3, (3, 9), (1, 2), 4), (5, (5,), (1, 2, 3, 4), 3)):
    for D in Ds:
        for a in avals:
            xa = np.array([a, 1], dtype=np.int64)
            h = trim(np.convolve(np.array([0, 1], dtype=np.int64), poly_pow(xa, D - 1, p)) % p)
            n, ok = 1, True
            for j in range(J + 1):
                xn = np.zeros(n + 1, dtype=np.int64)
                xn[n] = 1
                w = sum(1 for c in digits(xn, h, p) if np.any(c))
                ok &= (w == j + 1)
                n = D * n + 1
            res.append((p, D, a, ok))
print(flush=True, *[], sep='', end='') or print("(c) E'' all as stated:", all(r[3] for r in res), res)

# ---------- (d) Proposition F ----------
from math import comb
worst = []
for h in (0b110, 0b11000):
    bad = 0
    for eg in (2, 3):
        for c in range(1 << eg):
            g = (1 << eg) | c
            if qr(g, h)[1] == 0:
                continue
            for j in range(11):
                B = s2(pw(0b10, 2 ** j), h)
                bound = sum(i * comb(B + i - 1, i) for i in range(1, eg + 1)) + 1
                s = s2(pw(g, 2 ** j), h)
                bad += s > bound
                worst.append(s / bound)
    print(flush=True, *[], sep='', end='') or print(f"(d) F: h={bin(h)} violations {bad}")
print(flush=True, *[], sep='', end='') or print(f"(d) largest ratio count/bound {max(worst):.3f}")
