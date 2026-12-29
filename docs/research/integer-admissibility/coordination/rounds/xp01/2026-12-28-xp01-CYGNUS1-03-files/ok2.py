"""Exact arithmetic in Z[s] (x) Z[tau], s^2 = D, tau^2 = tau - 2; elements (a, b, c, d) = a + b s + (c + d s) tau."""
import cmath
import itertools
import math
import sys
sys.path.insert(0, ".")
from ok import det, inverse  # generic rational linear algebra

D = 2


def smul(x, y):
    return (x[0] * y[0] + D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def mul(z, w):
    x0, x1, y0, y1 = (z[0], z[1]), (z[2], z[3]), (w[0], w[1]), (w[2], w[3])
    p00, p11 = smul(x0, y0), smul(x1, y1)
    a, b = smul(x0, y1), smul(x1, y0)
    return (p00[0] - 2 * p11[0], p00[1] - 2 * p11[1], a[0] + b[0] + p11[0], a[1] + b[1] + p11[1])


def conj(z):
    a, b, c, d = z  # s -> s, tau -> 1 - tau
    return (a + c, b + d, -c, -d)


def matrix(z):
    cols = [mul(z, e) for e in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))]
    return [[cols[j][i] for j in range(4)] for i in range(4)]


def norm(z):
    return int(det(matrix(z)))


def divides(beta, z):
    inv = inverse(matrix(beta))
    return all(sum(inv[i][j] * z[j] for j in range(4)).denominator == 1 for i in range(4))


def embed(z, place):
    s = math.sqrt(D) if place == "A" else -math.sqrt(D)
    t = (1 + cmath.sqrt(-7)) / 2
    a, b, c, d = z
    return a + b * s + (c + d * s) * t


if __name__ == "__main__":
    TAU = (0, 0, 1, 0)
    out = []
    for z in itertools.product(range(-4, 5), repeat=4):
        if abs(norm(z)) == 2 and divides(z, TAU):
            out.append(z)
    print("generators of a prime of norm 2 dividing tau, coordinates in [-4,4]:", len(out))
    rows = []
    for z in out:
        a, b = abs(embed(z, "A")), abs(embed(z, "B"))
        mu = mul(conj(z), conj(z))
        rows.append((abs(math.log(a / b)), z, a, b, norm(mu), divides(z, tuple(m - (1 if i == 0 else 0) for i, m in enumerate(mu))),
                     abs(abs(embed(mu, "A")) - a * a) < 1e-9 and abs(abs(embed(mu, "B")) - b * b) < 1e-9))
    rows.sort()
    for r in rows[:16]:
        print(f"beta={r[1]} |beta|A'={r[2]:.6f} |beta|B'={r[3]:.6f} both>1:{r[2] > 1 and r[3] > 1} "
              f"N(conj(beta)^2)={r[4]} mu=1 mod beta:{r[5]} critical:{r[6]}")


def wide_search(lim):
    """Any element of norm +-2 with coordinates in [-lim, lim] (fast integer determinant via norms of factors)."""
    import itertools as it
    hits = []
    for z in it.product(range(-lim, lim + 1), repeat=4):
        a, b, c, d = z
        # norm = N_{Q(sqrt2)}( N_{K/Q(sqrt2)} z ), relative norm of X0 + X1 tau is X0^2 + X0 X1 + 2 X1^2
        x0, x1 = (a, b), (c, d)
        r = smul(x0, x0)
        r = (r[0] + smul(x0, x1)[0] + 2 * smul(x1, x1)[0], r[1] + smul(x0, x1)[1] + 2 * smul(x1, x1)[1])
        n = r[0] * r[0] - D * r[1] * r[1]
        if abs(n) == 2:
            hits.append(z)
    return hits


if __name__ == "__main__" and len(sys.argv) > 1:
    h = wide_search(int(sys.argv[1]))
    print(f"elements of norm +-2 with coordinates in [-{sys.argv[1]},{sys.argv[1]}]:", len(h), h[:5])
