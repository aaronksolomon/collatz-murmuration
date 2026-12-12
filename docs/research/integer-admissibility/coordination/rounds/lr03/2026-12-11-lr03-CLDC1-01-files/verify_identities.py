"""Spot checks of identities and controls quoted in GTRA2/01 and CRH1/02.

Exact integer/rational arithmetic only. Exits nonzero on any failed check.
"""

import random
from fractions import Fraction
from itertools import combinations
from math import gcd, log2


def rho(word: list[int]) -> int:
    """Affine numerator of a rooted shortcut parity word (1 = odd step)."""
    u = sum(word)
    total = 0
    j = 0
    for p, bit in enumerate(word):
        if bit:
            total += 3 ** (u - 1 - j) * 2**p
            j += 1
    return total


def det_word(word: list[int]) -> int:
    return 2 ** len(word) - 3 ** sum(word)


def native_word(x: int, n: int) -> tuple[list[int], int]:
    word: list[int] = []
    for _ in range(n):
        word.append(x % 2)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return word, x


def int_det(matrix: list[list[int]]) -> int:
    m = [[Fraction(v) for v in row] for row in matrix]
    size = len(m)
    d = Fraction(1)
    for c in range(size):
        pivot = next((r for r in range(c, size) if m[r][c] != 0), None)
        if pivot is None:
            return 0
        if pivot != c:
            m[c], m[pivot] = m[pivot], m[c]
            d = -d
        d *= m[c][c]
        for r in range(c + 1, size):
            f = m[r][c] / m[c][c]
            m[r] = [a - f * b for a, b in zip(m[r], m[c])]
    return int(d)


def inverse_classes(target: int, h: int) -> set[int]:
    """CRH1/02 section 5: two-edge entrance residues modulo (2^(6h) - 1) / 9."""
    period = 6 * h
    modulus = (2**period - 1) // 9
    found: set[int] = set()
    for clock in range(period):
        for first in range(period):
            entrance, remainder = divmod(2**clock * target - 2**first - 3, 9)
            if remainder == 0:
                found.add(entrance % modulus)
    return found


def main() -> None:
    rng = random.Random(1)

    # Controls of GTRA2 section 12 and VSLC1/03.
    assert rho([1, 1, 1, 0, 0]) == 19 and det_word([1, 1, 1, 0, 0]) == 5
    assert rho([1, 1, 0, 1, 0]) == 23
    x = Fraction(19, 5)
    lap = [x]
    for _ in range(5):
        x = (3 * x + 1) / 2 if x.numerator % 2 else x / 2
        lap.append(x)
    assert lap[-1] == Fraction(19, 5)
    print("rational lap:", " -> ".join(str(v) for v in lap))
    word5 = [1, 1, 1, 0, 0, 0, 0]
    rho5 = sum(5 ** (2 - j) * 2**j for j in range(3))
    assert rho5 == 39 and 2**7 - 5**3 == 3 and rho5 // 3 == 13 and len(word5) == 7
    print("5x+1 control: numerator 39, determinant 3, root 13")
    y = -17
    neg = [y]
    for _ in range(11):
        y = (3 * y + 1) // 2 if y % 2 else y // 2
        neg.append(y)
    assert neg[-1] == -17 and 2**11 - 3**7 == -139
    print("negative lap:", neg)

    # Composition law and order determinant (GTRA2 sections 5.1, 5.3).
    for _ in range(4000):
        a = [rng.randint(0, 1) for _ in range(rng.randint(1, 10))]
        b = [rng.randint(0, 1) for _ in range(rng.randint(1, 10))]
        if sum(a) == 0 or sum(b) == 0:
            continue
        assert rho(a + b) == 3 ** sum(b) * rho(a) + 2 ** len(a) * rho(b)
        assert rho(a + b) - rho(b + a) == det_word(a) * rho(b) - det_word(b) * rho(a)

    # Rooted adjacent swap 10 -> 01 changes rho by 2^i 3^v (GTRA2 section 2.2).
    for _ in range(4000):
        w = [rng.randint(0, 1) for _ in range(rng.randint(2, 16))]
        spots = [i for i in range(len(w) - 1) if w[i] == 1 and w[i + 1] == 0]
        if not spots:
            continue
        i = rng.choice(spots)
        w2 = w[:]
        w2[i], w2[i + 1] = 0, 1
        assert rho(w2) - rho(w) == 2**i * 3 ** sum(w[i + 2 :])

    # Endpoint miss and reduced denominator on native integer paths (GTRA2 section 1.3).
    for _ in range(4000):
        x0 = rng.randint(3, 10**6)
        n = rng.randint(3, 40)
        w, y0 = native_word(x0, n)
        if sum(w) == 0 or det_word(w) <= 0:
            continue
        miss = x0 - y0
        assert det_word(w) * x0 - rho(w) == 2**n * miss
        if miss:
            assert gcd(det_word(w), rho(w)) == gcd(det_word(w), abs(miss))
    print("composition, order determinant, swap and miss identities: passed")

    # Cyclic bidiagonal system 2^{a_i} x_{i+1} - 3 x_i = 1 (GTRA2 section 3.1).
    for exps in ([1, 1, 3], [2, 1, 1, 4], [1, 2, 1, 1, 5], [1, 1, 1, 1, 1, 1, 4]):
        k = len(exps)
        m = [[0] * k for _ in range(k)]
        for i in range(k):
            m[i][i] = -3
            m[i][(i + 1) % k] += 2 ** exps[i]
        g = 0
        for rows in combinations(range(k), k - 1):
            for cols in combinations(range(k), k - 1):
                g = gcd(g, int_det([[m[r][c] for c in cols] for r in rows]))
        assert abs(int_det(m)) == abs(2 ** sum(exps) - 3**k) and g == 1
    print("Smith-form diagnostic (gcd of maximal proper minors = 1): passed on 4 examples")

    # CRH1/02 corrected residue table.
    assert inverse_classes(31, 1) == {3, 4, 6}
    assert [len(inverse_classes(31, h)) for h in (1, 2, 4)] == [3, 18, 84]
    print("CRH1/02 residue table at t=31: {3,4,6}; counts 3, 18, 84")

    alpha = log2(3)
    p = 1 / alpha
    entropy = -(p * log2(p) + (1 - p) * log2(1 - p))
    print(f"1 - H_2(1/alpha) = {1 - entropy:.10f}; lambda_* = {alpha * (alpha - 1):.4f}; 1/mu = {1 / (alpha - 1):.4f}")


if __name__ == "__main__":
    main()
