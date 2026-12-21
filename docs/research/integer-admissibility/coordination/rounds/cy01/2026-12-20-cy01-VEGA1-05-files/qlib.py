"""Shared code for VEGA1/05. Integers only."""

from functools import lru_cache


def T(x, g=3, c=1):
    return (g * x + c) // 2 if x & 1 else x // 2


@lru_cache(maxsize=None)
def Q(x):
    """RIGEL1/03: parity of the non-leading ternary digits 2 of x whose higher prefix is even."""
    q = 0
    while x >= 3:
        x, d = divmod(x, 3)
        if d == 2 and not x & 1:
            q ^= 1
    return q


def cstat(v):
    """Parity of the non-leading ternary digits 1 of v whose lower suffix is below half."""
    q, low, pw = 0, 0, 1
    while v >= 3:
        v, d = divmod(v, 3)
        if d == 1 and 2 * low < pw:
            q ^= 1
        low += d * pw
        pw *= 3
    return q


def make_Q(g, c):
    """Q_{g,c}: digits in {0, c, ..., (g-1)c}; count digit 2c with even prefix above tau = max(0, -c)."""
    tau = max(0, -c)
    cinv = pow(c, -1, g)

    @lru_cache(maxsize=None)
    def Qgc(x):
        q = 0
        while x > tau:
            e = (x * cinv) % g
            x = (x - e * c) // g
            if e == 2 and x > tau and not x & 1:
                q ^= 1
        return q

    return Qgc
