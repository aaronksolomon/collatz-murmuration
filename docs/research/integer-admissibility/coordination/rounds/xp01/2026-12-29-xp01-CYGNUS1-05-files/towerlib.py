"""T(z) = z/alpha or (mu z + 1)/alpha on Z[alpha], alpha^4 = alpha^2 - 2 (alpha^2 = tau)."""
import cmath
import itertools
import math
import time

SQT = cmath.sqrt((1 + cmath.sqrt(-7)) / 2)
TAU = (1 + cmath.sqrt(-7)) / 2


def times_alpha(z):
    a0, a1, a2, a3 = z  # alpha^4 = alpha^2 - 2
    return (-2 * a3, a0, a1 + a3, a2)


def div_alpha(z):
    a0, a1, a2, a3 = z
    assert a0 % 2 == 0
    c = a0 // 2
    return (a1, a2 + c, a3, -c)


def mu_times(z, sign):
    a0, a1, a2, a3 = z  # (1 - alpha^2) z
    w = (a0 + 2 * a2, a1 + 2 * a3, -a0, -a1)
    return w if sign > 0 else tuple(-v for v in w)


def make_step(sign):
    def step(z):
        if z[0] & 1:
            w = mu_times(z, sign)
            return div_alpha((w[0] + 1, w[1], w[2], w[3])), 1
        return div_alpha(z), 0
    return step


def zt_norm(x, y):
    return x * x + x * y + 2 * y * y


def norm(z):
    a0, a1, a2, a3 = z
    # X0 = a0 + a2 tau, X1 = a1 + a3 tau; relative norm X0^2 - tau X1^2 in Z[tau] (tau^2 = tau - 2)
    def sq(x, y):
        return (x * x - 2 * y * y, 2 * x * y + y * y)
    p, q = sq(a0, a2), sq(a1, a3)
    tq = (-2 * q[1], q[0] + q[1])  # tau * (q0 + q1 tau)
    return zt_norm(p[0] - tq[0], p[1] - tq[1])


def logsize(z, place):
    k = max(max(abs(v) for v in z).bit_length() - 60, 0)
    a0, a1, a2, a3 = (v / 2 ** k if k else v for v in z)
    s = SQT if place == "A" else -SQT
    w = a0 + a1 * s + a2 * TAU + a3 * TAU * s
    return math.log(abs(w)) + k * math.log(2) if w else float("-inf")
