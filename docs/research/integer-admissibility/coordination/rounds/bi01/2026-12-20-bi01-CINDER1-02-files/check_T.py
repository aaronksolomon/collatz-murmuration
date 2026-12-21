"""check_T.py -- BI01 CINDER1/02.  Exhaustive check of GALENA1/01 Proposition T for small degree.

For every support S in {0..d} containing d (d <= 9) and every set J of |S| Taylor orders at 1,
the rows (binom(i, j))_{i in S}, j in J, are reduced over the rationals and it is checked that every
vector they annihilate has coefficient 0 at x^d.  That is the statement "at most |S|-1 Taylor
coefficients at 1 vanish", in exact arithmetic.  Also checks the minor criterion used in the proof:
det(binom(a_k, b_l)) != 0 exactly when b_k <= a_k for all k, for all increasing a, b in {0..7} of
size <= 4.   Usage: python3 check_T.py
"""
from fractions import Fraction
from itertools import combinations
from math import comb


def kernel_forces_zero_at(rows: list[list[int]], col: int) -> bool:
    """True if every x with rows.x = 0 has x[col] = 0, i.e. e_col is in the row space."""
    m = [[Fraction(v) for v in r] for r in rows]
    n = len(m[0])
    target = [Fraction(int(i == col)) for i in range(n)]
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        inv = 1 / m[r][c]
        m[r] = [v * inv for v in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        piv.append(c)
        r += 1
    for k, c in enumerate(piv):
        if target[c] != 0:
            f = target[c]
            target = [a - f * b for a, b in zip(target, m[k])]
    return all(v == 0 for v in target)


def det(mat: list[list[int]]) -> Fraction:
    m = [[Fraction(v) for v in r] for r in mat]
    n = len(m)
    d = Fraction(1)
    for c in range(n):
        p = next((i for i in range(c, n) if m[i][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            d = -d
        d *= m[c][c]
        for i in range(c + 1, n):
            f = m[i][c] / m[c][c]
            m[i] = [a - f * b for a, b in zip(m[i], m[c])]
    return d


bad = cases = 0
for d in range(0, 10):
    for size in range(1, d + 2):
        for rest in combinations(range(d), size - 1):
            S = sorted(rest + (d,))
            for J in combinations(range(d + 1), size):
                cases += 1
                rows = [[comb(i, j) for i in S] for j in J]
                if not kernel_forces_zero_at(rows, len(S) - 1):
                    bad += 1
print(f"Proposition T: {cases} pairs (support, set of orders) with degree <= 9; failures: {bad}")
bad = cases = 0
for n in range(1, 5):
    for a in combinations(range(8), n):
        for b in combinations(range(8), n):
            cases += 1
            nz = det([[comb(x, y) for y in b] for x in a]) != 0
            if nz != all(y <= x for x, y in zip(a, b)):
                bad += 1
print(f"minor criterion: {cases} minors; disagreements: {bad}")
