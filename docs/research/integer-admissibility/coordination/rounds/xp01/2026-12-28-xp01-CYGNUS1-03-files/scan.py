import cmath
import itertools
import math
from fractions import Fraction

T = (1 + cmath.sqrt(-7)) / 2
DS = [d for d in (-1, 2, -2, 3, -5, 6, -6, 10, -10, 11, -13, 14, 15, -17, -19, 19, -21, 22, -22, 23, -23, 26, -26, 27, 30, -30, 31)
      if (d % 4 in (2, 3) or d == -1) and d % 7 != 0]


def smul(x, y, D):
    return (x[0] * y[0] + D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def norm(z, D):
    x0, x1 = (z[0], z[1]), (z[2], z[3])
    a, b, c = smul(x0, x0, D), smul(x0, x1, D), smul(x1, x1, D)
    r = (a[0] + b[0] + 2 * c[0], a[1] + b[1] + 2 * c[1])
    return r[0] * r[0] - D * r[1] * r[1]


def mul(z, w, D):
    x0, x1, y0, y1 = (z[0], z[1]), (z[2], z[3]), (w[0], w[1]), (w[2], w[3])
    p00, p11 = smul(x0, y0, D), smul(x1, y1, D)
    a, b = smul(x0, y1, D), smul(x1, y0, D)
    return (p00[0] - 2 * p11[0], p00[1] - 2 * p11[1], a[0] + b[0] + p11[0], a[1] + b[1] + p11[1])


def divides_tau(z, D):
    # tau / z integral  <=>  tau * conj-product / N integral; use: z | tau iff N(z) | coefficients of tau * z' where z' = N(z)/z
    # z' computed as product of the other three Galois conjugates: (s->-s), (tau->1-tau), both
    def g1(w):  # s -> -s
        return (w[0], -w[1], w[2], -w[3])

    def g2(w):  # tau -> 1 - tau
        return (w[0] + w[2], w[1] + w[3], -w[2], -w[3])
    zp = mul(mul(g1(z), g2(z), D), g1(g2(z)), D)
    n = norm(z, D)
    q = mul((0, 0, 1, 0), zp, D)
    return all(v % n == 0 for v in q)


def embed(z, D, place):
    s = cmath.sqrt(D)
    if D > 0 and place == "B":
        s = -s
    t = T if (D > 0 or place == "A") else T.conjugate()
    a, b, c, d = z
    return a + b * s + (c + d * s) * t


for D in DS:
    found = [z for z in itertools.product(range(-6, 7), repeat=4) if abs(norm(z, D)) == 2 and divides_tau(z, D)]
    if not found:
        print(f"D={D}: none")
        continue
    best = min(found, key=lambda z: abs(math.log(abs(embed(z, D, "A")) / abs(embed(z, D, "B")))))
    a, b = abs(embed(best, D, "A")), abs(embed(best, D, "B"))
    print(f"D={D}: {len(found)} generators; most balanced {best}: |beta|A={a:.5f} |beta|B={b:.5f} product={a * b:.5f} both>1: {a > 1 and b > 1}")
