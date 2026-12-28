"""The doubled-row identity of GCR2/01 section 2 (VR01 CRANE1, wave 2, item 19).

Written from GCR2/01 section 2 and ledger C29a only.  A word of length m with v odd steps under
z -> z/B (even) or (Mz + 1)/B (odd) composes to (M^v z + c_W)/B^m, with c built step by step:
odd step i (0-based): c <- M c + B^i.  For a doubled word UV (U first), A = B^m, Q = M^v,
D = A^2 - Q^2 = (A - Q)(A + Q), c_UV = Q c_U + A c_V.  The claim, as ideals:
    (D, c_UV) = (A - Q, c_U + c_V) (A + Q, c_U - c_V).
Systems: (B, M) = (2, 3) over Z; (tau, +taubar^2) and (tau, -taubar^2) over Z[tau],
tau = (1 + sqrt(-7))/2, tau^2 = tau - 2.  Ideals of Z[tau] are compared by the Hermite normal
form of their Z-lattice in the basis (1, tau).

  python3 identity.py PAIRS SEED MMAX
Control: the same test with the two sign choices exchanged, which should fail when the gcd is nontrivial.
"""

import random
import sys
from math import gcd

# elements of Z[tau] as (a, b) meaning a + b*tau


def mul(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    a, b = x
    c, d = y
    return (a * c - 2 * b * d, a * d + b * c + b * d)


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def neg(x):
    return (-x[0], -x[1])


TAU = (0, 1)
TAUBAR = (1, -1)  # 1 - tau


def power(x, n):
    r = (1, 0)
    for _ in range(n):
        r = mul(r, x)
    return r


def hnf(vectors: list[tuple[int, int]]) -> tuple[int, int, int]:
    """HNF of the Z-span of 2-vectors (a, b): returns (p, r, s) with basis (p, 0), (r, s), s > 0,
    0 <= r < p; requires full rank."""
    # column b first: gcd of second coordinates
    vs = [v for v in vectors if v != (0, 0)]
    # extended Euclid on second coordinate
    g_vec = None
    rest = []
    for v in vs:
        if g_vec is None:
            g_vec = v
            continue
        a1, b1 = g_vec
        a2, b2 = v
        if b2 == 0:
            rest.append(v)
            continue
        if b1 == 0:
            rest.append(g_vec)
            g_vec = v
            continue
        # combine to make one with gcd(b1, b2) and one with b = 0
        x, y, g = egcd(b1, b2)
        new = (x * a1 + y * a2, g)
        other = ((b2 // g) * a1 - (b1 // g) * a2, 0)
        g_vec = new
        rest.append(other)
    a_s, s = g_vec
    if s < 0:
        a_s, s = -a_s, -s
    p = 0
    for a, b in rest:
        assert b == 0
        p = gcd(p, a)
    if p == 0:
        raise ValueError("not full rank")
    return (p, a_s % p, s)


def egcd(a: int, b: int) -> tuple[int, int, int]:
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        q, a, b = a // b, b, a % b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return x0, y0, a


def ideal(*gens) -> tuple[int, int, int]:
    vecs = []
    for g in gens:
        vecs.append(g)
        vecs.append(mul(g, TAU))
    return hnf(vecs)


def basis(I):
    p, r, s = I
    return [(p, 0), (r, s)]


def imul(I, J):
    return hnf([mul(x, y) for x in basis(I) for y in basis(J)])


def norm_index(I) -> int:
    p, _r, s = I
    return p * s


def word_c(word: list[int], B, M, ring: bool):
    c = (0, 0) if ring else 0
    Bi = (1, 0) if ring else 1
    for i, w in enumerate(word):
        if w:
            c = add(mul(M, c), Bi) if ring else M * c + Bi
        Bi = mul(Bi, B) if ring else Bi * B
    return c


def random_half(rng: random.Random, m: int, v: int) -> list[int]:
    pos = set(rng.sample(range(m), v))
    return [1 if i in pos else 0 for i in range(m)]


def main() -> None:
    pairs, seed, mmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    for name, B, M, ring in (("Z, (2,3)", 2, 3, False), ("Z[tau], (tau, +taubar^2)", TAU, mul(TAUBAR, TAUBAR), True),
                             ("Z[tau], (tau, -taubar^2)", TAU, neg(mul(TAUBAR, TAUBAR)), True)):
        rng = random.Random(seed)
        fails = comp_fail = compose_fail = nontriv = ctrl = 0
        first_fail = None
        for _ in range(pairs):
            m = rng.randint(2, mmax)
            v = rng.randint(1, m - 1)
            U, V = random_half(rng, m, v), random_half(rng, m, v)
            cU, cV, cUV = word_c(U, B, M, ring), word_c(V, B, M, ring), word_c(U + V, B, M, ring)
            if ring:
                A, Q = power(B, m), power(M, v)
                if cUV != add(mul(Q, cU), mul(A, cV)):
                    compose_fail += 1
                Am, Ap = add(A, neg(Q)), add(A, Q)
                D = mul(Am, Ap)
                if ideal(Am, Ap) != (1, 0, 1):
                    comp_fail += 1
                lhs = ideal(D, cUV)
                rhs = imul(ideal(Am, add(cU, cV)), ideal(Ap, add(cU, neg(cV))))
                ok = lhs == rhs
                nontriv += lhs != (1, 0, 1)
                ctrl += lhs != imul(ideal(Am, add(cU, neg(cV))), ideal(Ap, add(cU, cV)))
            else:
                A, Q = B**m, M**v
                if cUV != Q * cU + A * cV:
                    compose_fail += 1
                if gcd(A - Q, A + Q) != 1:
                    comp_fail += 1
                lhs = gcd(A * A - Q * Q, cUV)
                rhs = gcd(A - Q, cU + cV) * gcd(A + Q, cU - cV)
                ok = lhs == rhs
                nontriv += lhs != 1
                ctrl += lhs != gcd(A - Q, cU - cV) * gcd(A + Q, cU + cV)
            if not ok:
                fails += 1
                if first_fail is None:
                    first_fail = (m, v, U, V)
        print(f"{name}: {pairs} pairs, m <= {mmax}; composition failures {compose_fail}, "
              f"non-comaximal {comp_fail}, identity failures {fails}, nontrivial (D, c_UV) {nontriv}, "
              f"control (signs swapped) fails {ctrl}"
              + (f"; first failure {first_fail}" if first_fail else ""))


if __name__ == "__main__":
    main()
