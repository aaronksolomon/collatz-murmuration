"""Exact arithmetic in Q(lambda), lambda^3 = lambda + 2 (irreducible over Q: no rational root among +-1, +-2).
An element is a triple of Fractions (a, b, c) standing for a + b*lambda + c*lambda^2."""
from fractions import Fraction as F

# a rational enclosure of lambda, refined by bisection on f(t) = t^3 - t - 2 (increasing for t > 1)
_lo, _hi = F(3, 2), F(8, 5)
assert _lo ** 3 - _lo - 2 < 0 < _hi ** 3 - _hi - 2
for _ in range(200):
    _m = (_lo + _hi) / 2
    if _m ** 3 - _m - 2 < 0:
        _lo = _m
    else:
        _hi = _m
LO, HI = _lo, _hi  # width 2^-200 / 10


class Q:
    __slots__ = ("a", "b", "c")

    def __init__(self, a=0, b=0, c=0):
        self.a, self.b, self.c = F(a), F(b), F(c)

    def __add__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.a + o.a, self.b + o.b, self.c + o.c)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b, -self.c)

    def __sub__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return self + (-o)

    def __mul__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        a, b, c, d, e, f = self.a, self.b, self.c, o.a, o.b, o.c
        # (a+bL+cL^2)(d+eL+fL^2), L^3 = L+2, L^4 = L^2+2L
        k0 = a * d
        k1 = a * e + b * d
        k2 = a * f + b * e + c * d
        k3 = b * f + c * e
        k4 = c * f
        return Q(k0 + 2 * k3, k1 + k3 + 2 * k4, k2 + k4)

    __rmul__ = __mul__

    def is_zero(self):
        return self.a == 0 and self.b == 0 and self.c == 0

    def sign(self):
        if self.is_zero():
            return 0
        # interval evaluation with LO < lambda < HI, all quantities positive
        lo = self.a + min(self.b * LO, self.b * HI) + min(self.c * LO * LO, self.c * HI * HI)
        hi = self.a + max(self.b * LO, self.b * HI) + max(self.c * LO * LO, self.c * HI * HI)
        if lo > 0:
            return 1
        if hi < 0:
            return -1
        raise ArithmeticError("sign not decided at this precision")

    def __ge__(self, o):
        return (self - o).sign() >= 0

    def __eq__(self, o):
        return (self - o).is_zero()

    def __float__(self):
        l = float(LO)
        return float(self.a) + float(self.b) * l + float(self.c) * l * l

    def __repr__(self):
        return f"({self.a})+({self.b})L+({self.c})L^2"


LAM = Q(0, 1, 0)
INV = Q(F(-1, 2), 0, F(1, 2))  # 1/lambda = (lambda^2 - 1)/2
assert (LAM * INV) == Q(1)
MU = Q(-1, 0, 1)  # lambda^2 - 1 = 2/lambda
assert (MU * LAM) == Q(2)
