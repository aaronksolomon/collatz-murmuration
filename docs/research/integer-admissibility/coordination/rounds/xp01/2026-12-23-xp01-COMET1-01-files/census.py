"""XP01 COMET1: digit counts of g^n in a polynomial base h over a prime field F_q.

Polynomials are tuples of coefficients in range(q), lowest degree first, with no trailing zeros
(the zero polynomial is the empty tuple).  A digit (a polynomial of degree below D = deg h) is
encoded by the integer sum a_t q^t.

Two exact linear descriptions of s_h(g^n) as products of matrices indexed by the base-q digits of n:

* multiplier x: the substitution of COPPER1/03 Proposition D' on single digits (N = q^D - 1 states);
* any multiplier g with deg g <= D + 1: the pair substitution of this file (Proposition D''),
  on counts of adjacent digit pairs (N = q^(2D) - 1 states, the pair (0, 0) dropped).

In both, state(qn + b) = M_b state(n), and s_h(g^n) = f . state(n).
"""
from __future__ import annotations

import itertools
from fractions import Fraction
from math import gcd

import numpy as np
import scipy.sparse as sp

Poly = tuple[int, ...]


# ---------------------------------------------------------------- polynomials over F_q (q prime)

def trim(a: list[int]) -> Poly:
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)


def padd(a: Poly, b: Poly, q: int) -> Poly:
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % q for i in range(n)])


def pmul(a: Poly, b: Poly, q: int) -> Poly:
    if not a or not b:
        return ()
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % q
    return trim(r)


def ppow(a: Poly, n: int, q: int) -> Poly:
    r: Poly = (1,)
    while n:
        if n & 1:
            r = pmul(r, a, q)
        a = pmul(a, a, q)
        n >>= 1
    return r


def pdivmod(a: Poly, h: Poly, q: int) -> tuple[Poly, Poly]:
    """Division by a monic h."""
    if h[-1] != 1:
        raise ValueError("base must be monic")
    D = len(h) - 1
    r = list(a)
    quo = [0] * max(len(a) - D, 0)
    for s in range(len(a) - 1 - D, -1, -1):
        c = r[s + D]
        if c:
            quo[s] = c
            for t in range(D + 1):
                r[s + t] = (r[s + t] - c * h[t]) % q
    return trim(quo), trim(r[:D])


def digits(a: Poly, h: Poly, q: int) -> list[Poly]:
    out = []
    while a:
        a, r = pdivmod(a, h, q)
        out.append(r)
    return out


def enc(c: Poly, q: int) -> int:
    return sum(x * q ** t for t, x in enumerate(c))


def dec(i: int, q: int) -> Poly:
    a = []
    while i:
        a.append(i % q)
        i //= q
    return tuple(a)


def frob(c: Poly, q: int) -> Poly:
    """c^q = c(x^q) over the prime field."""
    r = [0] * (q * (len(c) - 1) + 1) if c else []
    for t, x in enumerate(c):
        r[q * t] = x
    return trim(r)


def pstr(a: Poly) -> str:
    terms = []
    for i in range(len(a) - 1, -1, -1):
        c = a[i]
        if not c:
            continue
        mon = "" if i == 0 else ("x" if i == 1 else f"x^{i}")
        terms.append((str(c) if (c != 1 or i == 0) else "") + mon)
    return "+".join(terms) if terms else "0"


def monics(q: int, D: int):
    for low in itertools.product(range(q), repeat=D):
        yield tuple(low) + (1,)


def direct_count(g: Poly, h: Poly, n: int, q: int) -> int:
    return sum(1 for c in digits(ppow(g, n, q), h, q) if c)


# ---------------------------------------------------------------- linear systems

class System:
    """state(qn+b) = mats[b] @ state(n); count(n) = f . state(n); state(1) = v1."""

    def __init__(self, q: int, mats: list[sp.csr_matrix], lead: dict[int, np.ndarray], f: np.ndarray, label: str):
        """lead[a] = state(a) for the leading digits a = 1..q-1; v1 = lead[1]."""
        self.q, self.mats, self.lead, self.f, self.label = q, mats, lead, f, label
        self.v1 = lead[1]
        self.N = len(self.v1)
        self._dense = None

    @property
    def dense(self) -> list[np.ndarray]:
        if self._dense is None:
            self._dense = [m.toarray().astype(np.int64) for m in self.mats]
        return self._dense

    def state(self, n: int) -> np.ndarray:
        ds = []
        while n >= self.q:
            ds.append(n % self.q)
            n //= self.q
        v = self.lead[n].astype(np.int64)
        for b in reversed(ds):
            v = self.mats[b] @ v
            if v.max() > 1 << 60:
                raise OverflowError("int64 range")
        return v

    def count(self, n: int) -> int:
        return int(self.f @ self.state(n))


def x_system(h: Poly, q: int) -> System:
    """Multiplier x, single-digit substitution (COPPER1/03 D')."""
    D = len(h) - 1
    N = q ** D - 1
    mats = []
    for b in range(q):
        rows, cols = [], []
        for ci in range(1, N + 1):
            img = pmul(((0,) * b) + (1,), frob(dec(ci, q), q), q)
            ds = digits(img, h, q)
            if len(ds) > q:
                raise AssertionError("image spans more than q places")
            for d in ds:
                if d:
                    rows.append(enc(d, q) - 1)
                    cols.append(ci - 1)
        mats.append(sp.csr_matrix((np.ones(len(rows), dtype=np.int64), (rows, cols)), shape=(N, N)))
    if D < 2:
        raise ValueError("D >= 2")
    lead = {}
    for a in range(1, q):
        v = np.zeros(N, dtype=np.int64)
        for d in digits(ppow((0, 1), a, q), h, q):
            if d:
                v[enc(d, q) - 1] += 1
        lead[a] = v
    return System(q, mats, lead, np.ones(N, dtype=np.int64), f"x in base {pstr(h)} over F_{q}")


def pair_system(g: Poly, h: Poly, q: int) -> System:
    """Any multiplier g with deg g <= deg h + 1: counts of adjacent digit pairs (Proposition D'').

    For a word c_0..c_L (c_{-1} = c_{L+1} = 0) the state counts the pairs (c_{j-1}, c_j), 0 <= j <= L+1,
    other than (0, 0).  Under G -> g^b G^q the digit at place qj+t is e_t(c_j) + e_{t+q}(c_{j-1}),
    where e_0..e_{2q-2} are the digits of g^b c^q; the q new pairs ending at places qj..qj+q-1
    depend on (c_{j-1}, c_j) only.
    """
    D = len(h) - 1
    Q = q ** D
    N = Q * Q - 1
    if len(g) - 1 > D + 1:
        raise ValueError("deg g <= D + 1 required")
    mats = []
    for b in range(q):
        gb = ppow(g, b, q)
        e = []
        for ci in range(Q):
            ds = digits(pmul(gb, frob(dec(ci, q), q), q), h, q)
            if len(ds) > 2 * q - 1:
                raise AssertionError("image spans more than 2q-1 places")
            e.append([enc(d, q) for d in ds] + [0] * (2 * q - 1 - len(ds)) + [0])
        rows, cols = [], []

        def add(u: int, v: int) -> int:
            return enc(padd(dec(u, q), dec(v, q), q), q)

        for a in range(Q):
            for c in range(Q):
                if a == 0 and c == 0:
                    continue
                newd = [add(e[c][t], e[a][t + q] if t + q < 2 * q else 0) for t in range(q)]
                prev = e[a][q - 1]  # digit at place qj-1: e_{q-1}(c_{j-1}) + e_{2q-1}(c_{j-2}) and e_{2q-1} = 0
                pairs = [(prev, newd[0])] + [(newd[t - 1], newd[t]) for t in range(1, q)]
                for u, v in pairs:
                    if u or v:
                        rows.append(u * Q + v - 1)
                        cols.append(a * Q + c - 1)
        mats.append(sp.csr_matrix((np.ones(len(rows), dtype=np.int64), (rows, cols)), shape=(N, N)))
    lead = {}
    for a in range(1, q):
        v1 = np.zeros(N, dtype=np.int64)
        padded = [0] + [enc(d, q) for d in digits(ppow(g, a, q), h, q)] + [0]
        for j in range(1, len(padded)):
            u, v = padded[j - 1], padded[j]
            if u or v:
                v1[u * Q + v - 1] += 1
        lead[a] = v1
    f = np.array([1 if (i + 1) % Q else 0 for i in range(N)], dtype=np.int64)
    return System(q, mats, lead, f, f"{pstr(g)} in base {pstr(h)} over F_{q}")


# ---------------------------------------------------------------- measurements

def least_counts(S: System, K: int):
    """For k = 0..K: least count over q^k <= n < q^(k+1), its least argmin, and the count at n = q^k.

    Exact while counts stay below 2^53 (float64 with integer entries); checked by the caller.
    """
    q = S.q
    MT = [m.T.tocsr().astype(np.float64) for m in S.mats]
    level = np.array([S.lead[a] for a in range(1, q)], dtype=np.float64)
    f = S.f.astype(np.float64)
    out = []
    for k in range(K + 1):
        w = level @ f
        i = int(np.argmin(w))
        # row index i <-> n = q^k + i (rows are ordered by n: leading digits 1..q-1, then lower digits)
        out.append((int(w[i]), q ** k + i, int(w[0]), float(w.max())))
        if k < K:
            nxt = np.empty((q * level.shape[0], S.N))
            for b in range(q):
                nxt[b::q] = level @ MT[b]
            level = nxt
    return out


def family_counts(S: System, prefix: int, word: tuple[int, ...], J: int, cap: int = 1 << 60):
    """Counts along n_j = (prefix, then word repeated j times), j = 0..J, exact int64; None past cap."""
    v = S.state(prefix).astype(np.int64)
    M = S.mats
    out = [int(S.f.dot(v))]
    for _ in range(J):
        for b in word:
            v = M[b] @ v
        if v.max() > cap:
            return None
        out.append(int(S.f.dot(v)))
    return out


def poly_family(seq: list[int], N: int, periods=(1, 2, 3, 4, 6), maxdeg: int = 4):
    """Least (degree, period, onset) with (E^p - 1)^(d+1) seq = 0 on N consecutive terms from onset.

    By Cayley-Hamilton (the family satisfies a linear recurrence of order at most N), this proves that
    seq is a quasi-polynomial of degree at most d and period p from the onset on.
    """
    best = None
    for p in periods:
        for d in range(maxdeg + 1):
            s = list(seq)
            for _ in range(d + 1):
                s = [s[j + p] - s[j] for j in range(len(s) - p)]
            for onset in range(0, 12):
                tail = s[onset:onset + N]
                if len(tail) == N and all(x == 0 for x in tail):
                    cand = (d, p, onset)
                    if best is None or cand < best:
                        best = cand
                    break
            if best is not None and best[1] == p:
                break
    return best


def growth_rate(S: System, prefix: int, word: tuple[int, ...], iters: int = 400) -> float:
    """Numerical growth factor per digit of the counts along prefix . word^j (power iteration)."""
    v = S.state(prefix).astype(np.float64)
    M = [S.mats[b].astype(np.float64) for b in range(S.q)]
    logs = 0.0
    hist = []
    for it in range(iters):
        for b in word:
            v = M[b] @ v
        s = float(S.f @ v)
        if s == 0:
            return 0.0
        hist.append(np.log(s) + logs)
        nv = np.abs(v).sum()
        logs += np.log(nv)
        v = v / nv
    a = iters // 2
    return float(np.exp((hist[-1] - hist[a - 1]) / ((iters - a) * len(word))))


def primitive_words(q: int, Lmax: int):
    for L in range(1, Lmax + 1):
        for w in itertools.product(range(q), repeat=L):
            if any(L % p == 0 and w == w[:p] * (L // p) for p in range(1, L)):
                continue
            if min(w[i:] + w[:i] for i in range(L)) != w:
                continue
            yield w


# ---------------------------------------------------------------- certificates

def power_certificate(S: System, p: int, r: int, scale: int = 36, cap: int = 2, max_rows: int = 6000):
    """Capped integer rows (dual form of GALENA1/03 Section 2) for count(n) >= c (p/r)^L, L = number of base-q
    digits of n after the leading one.

    Rows y >= 0 with y_0 = scale * f.  Image of y under digit b: z = y M_b; candidate w = min(cap*scale, floor(r z/p)).
    Keep w unless a stored row lies below it.  Closure is then rechecked independently: for every stored y and
    every b some stored y' satisfies p y' <= r (y M_b), exactly in integers.  It gives, for every n,
    count(n) >= (p/r)^L * min_y (y . v1) / scale.
    Returns (rows, constant) or None.
    """
    M = S.dense
    rows = [scale * S.f.astype(np.int64)]
    Y = np.array(rows)
    i = 0
    while i < len(rows):
        y = rows[i]
        for b in range(S.q):
            z = y @ M[b]
            w = np.minimum(cap * scale, (r * z) // p)
            if not np.all(Y <= w, axis=1).any():
                rows.append(w)
                Y = np.vstack([Y, w[None, :]])
                if len(rows) > max_rows:
                    return None
        i += 1
    for y in rows:
        for b in range(S.q):
            z = y @ M[b]
            if not np.all(p * Y <= r * z, axis=1).any():
                raise AssertionError("closure fails")
    c = Fraction(int(min(int(y @ S.lead[a]) for y in rows for a in S.lead)), scale)
    return Y, c


# ---------------------------------------------------------------- Proposition P (GALENA1/01 Section 8)

def perfect_root(h: Poly, q: int) -> tuple[Poly, int]:
    """h = u^e with e maximal (brute force over monic u)."""
    D = len(h) - 1
    for e in range(D, 0, -1):
        if D % e:
            continue
        for u in monics(q, D // e):
            if ppow(u, e, q) == h:
                return u, e
    return h, 1


def is_clock(g: Poly, h: Poly, q: int) -> bool:
    u, _ = perfect_root(h, q)
    Dr = len(u) - 1
    return all(len(d) <= 1 for d in digits(ppow(g, Dr, q), u, q))


def is_additive_plus_const(h: Poly, q: int) -> bool:
    """h = sum_t a_t x^(q^t) + c."""
    return all(a == 0 for i, a in enumerate(h) if i > 0 and (i & (i - 1) if q == 2 else not _is_qpow(i, q)))


def _is_qpow(i: int, q: int) -> bool:
    while i % q == 0:
        i //= q
    return i == 1


# ---------------------------------------------------------------- classification

def leading_one_prefixes(q: int, bound: int):
    for m in range(1, bound):
        t = m
        while t >= q:
            t //= q
        if t == 1:
            yield m


def find_slow(S: System, prefix_bound: int = 32, word_len: int = 3, maxdeg: int = 4, periods=(1, 2, 3, 4, 6)):
    """Least-degree polynomial family (degree, len(word), period, onset, prefix, word), proved by Cayley-Hamilton."""
    J = S.N + 12 + (maxdeg + 1) * max(periods) + 2
    best = None
    for w in primitive_words(S.q, word_len):
        for m in leading_one_prefixes(S.q, prefix_bound):
            seq = family_counts(S, m, w, J, cap=1 << 50)
            if seq is None:
                continue
            r = poly_family(seq, S.N, periods=periods, maxdeg=maxdeg)
            if r is not None:
                cand = (r[0], len(w), r[1], r[2], m, w)
                if best is None or cand < best:
                    best = cand
        if best is not None and best[0] == 0:
            break
    return best


def classify(S: System, g: Poly, h: Poly, q: int, K: int, rates=((6, 5),), max_rows: int = 6000,
             scale: int = 36, cap: int = 2):
    rec = {"label": S.label}
    rec["clock"] = is_clock(g, h, q)
    lc = least_counts(S, K)
    if max(t[3] for t in lc) >= 2 ** 53:
        raise AssertionError("float range exceeded")
    rec["least"] = [t[0] for t in lc]
    rec["argmin"] = [t[1] for t in lc]
    rec["at_qk"] = [t[2] for t in lc]
    if rec["clock"]:
        rec["class"] = "clock"
        return rec
    for p, r in rates:
        res = power_certificate(S, p, r, scale=scale, cap=cap, max_rows=max_rows)
        if res is not None and res[1] > 0:
            rec["class"] = "power"
            rec["cert"] = (f"{p}/{r}", len(res[0]), str(res[1]))
            return rec
    sl = find_slow(S)
    if sl is not None:
        rec["class"] = f"slow-{sl[0]}"
        rec["family"] = sl
        return rec
    rec["class"] = "undecided"
    return rec


# ---------------------------------------------------------------- fast direct route over F_2 (independent check)

def _toint(a: Poly) -> int:
    return sum(1 << i for i, c in enumerate(a) if c)


def _clmul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def _f2_count(a: int, h: int) -> int:
    """Number of nonzero base-h digits of a, by divide-and-conquer on powers h^(2^i) of the base."""
    pows = [h]
    while pows[-1].bit_length() <= a.bit_length():
        pows.append(_clmul(pows[-1], pows[-1]))

    def rec(a: int, i: int) -> int:
        if a == 0:
            return 0
        if i < 0:
            return 1
        m = pows[i]
        if a.bit_length() < m.bit_length():
            return rec(a, i - 1)
        qo, r = 0, a
        dm = m.bit_length() - 1
        while r.bit_length() - 1 >= dm:
            s = r.bit_length() - 1 - dm
            qo |= 1 << s
            r ^= m << s
        return rec(r, i - 1) + rec(qo, i - 1)

    return rec(a, len(pows) - 1)


def f2_direct_counts(g: Poly, h: Poly, nmax: int) -> list[int]:
    """s_h(g^n) for n = 1..nmax-1 by successive multiplication by g, over F_2."""
    gi, hi = _toint(g), _toint(h)
    out, P = [], 1
    for n in range(1, nmax):
        P = _clmul(P, gi)
        out.append(_f2_count(P, hi))
    return out
