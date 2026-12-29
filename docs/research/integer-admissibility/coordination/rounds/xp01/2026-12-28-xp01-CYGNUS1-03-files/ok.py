"""Exact arithmetic in O_K = Z[i] (x) Z[tau], K = Q(i, sqrt(-7)), tau^2 = tau - 2.

An element is a tuple (a, b, c, d) meaning a + b*i + c*tau + d*i*tau.
"""
import cmath
import itertools
from fractions import Fraction

Elt = tuple[int, int, int, int]


def gmul(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def gadd(*xs: tuple[int, int]) -> tuple[int, int]:
    return (sum(x[0] for x in xs), sum(x[1] for x in xs))


def mul(z: Elt, w: Elt) -> Elt:
    x0, x1 = (z[0], z[1]), (z[2], z[3])
    y0, y1 = (w[0], w[1]), (w[2], w[3])
    p00, p11 = gmul(x0, y0), gmul(x1, y1)
    lo = (p00[0] - 2 * p11[0], p00[1] - 2 * p11[1])
    hi = gadd(gmul(x0, y1), gmul(x1, y0), p11)
    return (lo[0], lo[1], hi[0], hi[1])


def add(z: Elt, w: Elt) -> Elt:
    return tuple(a + b for a, b in zip(z, w))  # type: ignore[return-value]


def conj(z: Elt) -> Elt:
    """Complex conjugation: i -> -i, tau -> 1 - tau."""
    a, b, c, d = z
    return (a + c, -b - d, -c, d)


def matrix(z: Elt) -> list[list[int]]:
    cols = [mul(z, e) for e in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))]
    return [[cols[j][i] for j in range(4)] for i in range(4)]


def det(m: list[list[Fraction]]) -> Fraction:
    m = [[Fraction(v) for v in row] for row in m]
    n, s = len(m), Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            s = -s
        s *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for k in range(c, n):
                m[r][k] -= f * m[c][k]
    return s


def norm(z: Elt) -> int:
    return int(det(matrix(z)))


def inverse(m: list[list[int]]) -> list[list[Fraction]]:
    n = len(m)
    a = [[Fraction(v) for v in row] + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(m)]
    for c in range(n):
        p = next(r for r in range(c, n) if a[r][c] != 0)
        a[c], a[p] = a[p], a[c]
        piv = a[c][c]
        a[c] = [v / piv for v in a[c]]
        for r in range(n):
            if r != c and a[r][c] != 0:
                f = a[r][c]
                a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    return [row[n:] for row in a]


class Divider:
    """Division by a fixed beta of norm +-2: z/beta and the residue of z mod beta."""

    def __init__(self, beta: Elt) -> None:
        inv = inverse(matrix(beta))
        self.adj = [[int(v * 2) for v in row] for row in inv]  # 2 * M^{-1}, integral
        assert all(Fraction(v, 2) == inv[i][j] for i, row in enumerate(self.adj) for j, v in enumerate(row))

    def twice_quot(self, z: Elt) -> list[int]:
        return [sum(r[j] * z[j] for j in range(4)) for r in self.adj]

    def odd(self, z: Elt) -> bool:
        return any(v & 1 for v in self.twice_quot(z))

    def div(self, z: Elt) -> Elt:
        w = self.twice_quot(z)
        assert not any(v & 1 for v in w)
        return tuple(v >> 1 for v in w)  # type: ignore[return-value]


def embed(z: Elt, place: str) -> complex:
    """Place A: i -> i, tau -> (1+sqrt(-7))/2. Place B: i -> i, tau -> (1-sqrt(-7))/2."""
    t = (1 + cmath.sqrt(-7)) / 2 if place == "A" else (1 - cmath.sqrt(-7)) / 2
    a, b, c, d = z
    return a + b * 1j + c * t + d * 1j * t


TAU: Elt = (0, 0, 1, 0)
ONE: Elt = (1, 0, 0, 0)
UNITS = {"1": (1, 0, 0, 0), "-1": (-1, 0, 0, 0), "i": (0, 1, 0, 0), "-i": (0, -1, 0, 0)}

if __name__ == "__main__":
    found = []
    for z in itertools.product(range(-3, 4), repeat=4):
        if abs(norm(z)) == 2:
            dv = Divider(z)
            if not dv.odd(TAU):
                found.append(z)
    found.sort(key=lambda z: (sum(abs(v) for v in z), z))
    print("generators of P1 with coordinates in [-3,3]:", len(found))
    for beta in found[:12]:
        dv = Divider(beta)
        u = dv.div(dv.div(mul(TAU, (1, 0, 0, 0)))) if False else None
        b2 = mul(beta, beta)
        # unit e = beta^2 / tau: solve via Divider for tau
        dt = Divider.__new__(Divider)
        invt = inverse(matrix(TAU))
        e = [sum(invt[i][j] * b2[j] for j in range(4)) for i in range(4)]
        assert all(v.denominator == 1 for v in e)
        e = tuple(int(v) for v in e)
        sizes = {p: abs(embed(beta, p)) for p in "AB"}
        esz = {p: abs(embed(e, p)) for p in "AB"}
        row = [f"beta={beta} N={norm(beta)} beta^2/tau={e} |unit|A,B={esz['A']:.6f},{esz['B']:.6f}",
               f"|beta|A,B={sizes['A']:.6f},{sizes['B']:.6f}"]
        for name, zeta in UNITS.items():
            mu = mul(zeta, mul(conj(beta), conj(beta)))
            ok1 = dv.odd(mu) and not dv.odd(add(mu, ONE))
            crit = [abs(abs(embed(mu, p)) - sizes[p] ** 2) < 1e-9 for p in "AB"]
            row.append(f"zeta={name}: mu={mu} N(mu)={norm(mu)} mu=1 mod beta:{ok1} critical A,B:{crit}")
        print("\n  ".join(row))
