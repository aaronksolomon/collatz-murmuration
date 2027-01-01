"""Run 25 (wave 6 reading of GCR6/01 21:43-21:44 and COPPER1/10 21:25): the control y = 1+x over F_2.

(A) The seed of length 1024 of COPPER1/10 run 1 (K = 16 words of 64 bits, G = sum_i x^i W_i(x^16), bit j of W_i = [x^j]W_i):
    exact maximum of wt(y^t G mod x^1024) over 0 <= t < 1024 (claimed 489 at t = 462), and the period check y^1024 G = G.
(B) The construction of 21:43: H a unit of length L (the first unit of least peak, found by exhaustion), s = 2^d, m = Ls = 2^D,
    r in {m, 2m}, q = mr, X = x^r, G = H(X^s) * sum_{j<m} X^j y^j mod x^q.  For L = 8, 16 and s = 1, 2, 4 (q <= 8192):
    exact peak over all q rows; the 21:44 bound peak(G) <= peak(H) * (s r + (2r/m) 3^D); and the rank at every phase and every
    dyadic split: the row cut into k consecutive blocks of length q/k, as a k x (q/k) matrix over F_2, for every k = 2, ..., q/2,
    compared with min(k, q/k).
Polynomials as Python ints, bit i = coefficient of x^i.
"""
import re


def mulmod(a, b, q):
    r = 0; mask = (1 << q) - 1
    while b:
        if b & 1:
            r ^= a
        a = (a << 1) & mask; b >>= 1
    return r & mask


def peak(G, q):
    best, arg, g = -1, -1, G; mask = (1 << q) - 1
    for t in range(q):
        w = bin(g).count("1")
        if w > best:
            best, arg = w, t
        g = (g ^ (g << 1)) & mask
    return best, arg, g == G


def rank(rows):
    basis = {}
    for v in rows:
        while v:
            hb = v.bit_length() - 1
            if hb in basis:
                v ^= basis[hb]
            else:
                basis[hb] = v; break
    return len(basis)


def full_rank_everywhere(G, q):
    mask = (1 << q) - 1; g = G; bad = 0; ks = [2 ** i for i in range(1, q.bit_length() - 1)]
    for t in range(q):
        for k in ks:
            blen = q // k; bm = (1 << blen) - 1
            rows = [(g >> (i * blen)) & bm for i in range(k)]
            if rank(rows) != min(k, blen):
                bad += 1
        g = (g ^ (g << 1)) & mask
    return bad


# (A)
line = [l for l in open("../../bi01/2026-12-29-bi01-COPPER1-10-files/run1.out") if l.startswith("K=16 ")][0]
words = re.findall(r"\b[0-9a-f]{16}\b", line)
assert len(words) == 16, len(words)
K, q = 16, 1024
G = 0
for i, hx in enumerate(words):
    W = int(hx, 16)
    for j in range(64):
        if (W >> j) & 1:
            G |= 1 << (i + K * j)
pk, at, per = peak(G, q)
print(f"(A) seed of length 1024: peak {pk} at t={at}, fraction {pk/q:.5f}, period check {per}, constant term {G & 1}", flush=True)

# (B)
for L in (8, 16):
    bestH = None
    for H in range(1, 1 << L, 2):
        pH = peak(H, L)[0]
        if bestH is None or pH < bestH[1]:
            bestH = (H, pH)
    H, pH = bestH
    for s in (1, 2, 4):
        m = L * s; D = m.bit_length() - 1
        for r in (m, 2 * m):
            q = m * r
            if q > 8192:
                continue
            HXs = 0
            for j in range(L):
                if (H >> j) & 1:
                    HXs |= 1 << (j * s * r)
            S = 0; yj = 1
            for j in range(m):
                S ^= (yj << (j * r)) & ((1 << q) - 1)
                yj = yj ^ (yj << 1)
            Gc = mulmod(HXs, S, q)
            pk, at, per = peak(Gc, q)
            bound = pH * (s * r + (2 * r // m) * 3 ** D)
            bad = full_rank_everywhere(Gc, q)
            print(f"(B) L={L} H={H:#x} peak(H)={pH} s={s} m={m} r={r} q={q}: peak {pk} (fraction {pk/q:.4f}, "
                  f"peak(H)/L={pH/L:.4f}), bound {bound} holds {pk <= bound}, period {per}, unit {Gc & 1}, "
                  f"rank failures over all phases and dyadic splits {bad}", flush=True)
