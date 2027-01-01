"""Run 24 (wave 6 reading of GCR6/01 21:27-21:36): the combinatorial half of Pairs and of the chain formula.

Shape of 21:32: a >= 1, w = 2a+2, n = ceil(theta a)+1, p = w-a, U = 2^n 3^p mod 2^w.
A square with signed seed M (odd, mod 2^w) has, at local row t (depth h-t) and column k (time b-k), 1 <= k <= w,
a hit iff binary cell k-1 of M 3^t mod 2^w is a change (cell 0 compares bit 0 with a zero pad).
Consecutive squares: h' = h-p, b' = b+n, M' = eps (1 + U M) mod 2^w (the compulsory quotient Z = 1).
Checks, for a = 1..5:
 (1) U^2 = 0 mod 2^w; 3^(a-1) < 2^(n-2);
 (2) geometric consistency: on every shared cell of consecutive squares the two seeds give the same hit, for all odd M, eps;
 (3) the union count of m squares, computed geometrically, equals Q(M_1) + sum_{i>=2} D(M_i), where Q is the full square count
     and D(Y) = sum_{t<a} kappa_n(3^t Y) + sum_{a<=t<w} kappa_w(3^t Y);
 (4) D(-Y) = D(Y) for every odd Y;
 (5) R(a) := min over odd M_1 of Q(M_1) + D(1 + U M_1) satisfies S_a(1) - 1 <= R(a) <= 4 S_{2w}(1), S_J(1) = sum_{t<J} c(3^t),
     c = changes with both zero pads;
 (6) for m = 3, 4, 5: the minimum over odd M_1 and all sign words of the union count equals R(a) + (m-2) min{D(1+U), D(1-U)};
 (7) the worked case a = 3: X = 193, D(193) = 32, D(65) = 33, short parts 8.
Exact integers.  This checks the reduction to words, not the lift onto one unit (21:35, 21:36 step 3).
"""
import itertools
import math

theta = math.log2(3)


def kappa(x, j):  # changes among cells 0..j-1 of x (bit -1 = 0)
    prev = 0; c = 0
    for i in range(j):
        bit = (x >> i) & 1
        c += bit != prev; prev = bit
    return c


def cfull(x):
    return kappa(x, x.bit_length() + 1)


def hits(M, w):  # set of (t, k) hits of a square with seed M in local coordinates
    return {(t, k) for t in range(w) for k in range(1, w + 1) if cell(M * 3 ** t % 2 ** w, k - 1)}


def cell(x, i):
    lo = (x >> (i - 1)) & 1 if i >= 1 else 0
    return ((x >> i) & 1) != lo


for a in range(1, 6):
    w = 2 * a + 2; n = math.ceil(theta * a) + 1; p = w - a; mod = 2 ** w
    U = 2 ** n * 3 ** p % mod
    assert U * U % mod == 0 and 3 ** (a - 1) < 2 ** (n - 2)
    def D(Y):
        return sum(kappa(3 ** t * Y % mod, n) for t in range(a)) + sum(kappa(3 ** t * Y % mod, w) for t in range(a, w))
    def Q(M):
        return sum(kappa(3 ** t * M % mod, w) for t in range(w))
    odd = range(1, mod, 2)
    assert all(D(Y) == D(mod - Y) for Y in odd)
    # (2) consistency on shared cells, and (3) union count, global coordinates (depth, time) with square i at h_i = -i p, b_i = i n
    def union(words):
        cells = {}
        for i, M in enumerate(words):
            h, b = -i * p, i * n
            for t in range(w):
                for k in range(1, w + 1):
                    key = (h - t, b - k); v = cell(M * 3 ** t % mod, k - 1)
                    if key in cells:
                        assert cells[key] == v, ("inconsistent", a, words, i, t, k)
                    cells[key] = v
        return sum(cells.values())
    def chain(M1, eps):
        ws = [M1]
        for e in eps:
            ws.append(e * (1 + U * ws[-1]) % mod)
        return ws
    for M1 in odd:
        for eps in itertools.product((1, -1), repeat=3):
            ws = chain(M1, eps)
            assert union(ws) == Q(ws[0]) + sum(D(M) for M in ws[1:])
    R = min(Q(M1) + D((1 + U * M1) % mod) for M1 in odd)
    S = lambda J: sum(cfull(3 ** t) for t in range(J))
    ok5 = S(a) - 1 <= R <= 4 * S(2 * w)
    dmin = min(D((1 + U) % mod), D((1 - U) % mod))
    res6 = []
    for m in (3, 4, 5):
        best = min(Q(M1) + sum(D(M) for M in chain(M1, eps)[1:]) for M1 in odd for eps in itertools.product((1, -1), repeat=m - 1))
        res6.append((m, best, R + (m - 2) * dmin, best == R + (m - 2) * dmin))
    print(f"a={a} w={w} n={n} p={p} U={U}: (1),(2),(3),(4) pass; R(a)={R}, S_a-1={S(a)-1}, 4S_2w={4*S(2*w)}, (5) {ok5}; "
          f"D(1+U)={D((1+U)%mod)}, D(1-U)={D((1-U)%mod)}; (6) {res6}", flush=True)
    if a == 3:
        X = (1 + U) % mod
        short = lambda Y: sum(kappa(3 ** t * Y % mod, n) for t in range(a))
        print(f"  worked case: X={X}, D(193)={D(193)}, D(65)={D(65)}, short parts {short(193)}, {short(65)}", flush=True)
