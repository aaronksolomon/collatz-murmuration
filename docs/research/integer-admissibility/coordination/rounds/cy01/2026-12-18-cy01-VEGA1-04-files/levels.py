"""Shared code for VEGA1/04: the itinerary pieces of a level and the native starts on them. Exact."""

from fractions import Fraction


class Level:
    """Pieces of f^m on I = [N, 2N), f(x) = (3x + c) / 2^(1 + kappa), kappa = [3x + c >= 4N]."""

    def __init__(self, ell: int, mult: int = 3, c: int = 1):
        self.ell = ell
        self.N = 1 << (ell - 1)
        self.mult = mult
        self.c = c
        self.m = 0
        self.pw = 1  # mult^m
        # piece: [a0, a1, s, b, word]; on it 2^s y = mult^m x + b
        self.pieces = [[Fraction(self.N), Fraction(2 * self.N), 0, 0, ()]]
        self.cut = Fraction(4 * self.N - c, mult)  # x >= cut  <=>  upper branch (for mult = 3)

    def step(self):
        new = []
        pw = self.pw
        for a0, a1, s, b, w in self.pieces:
            # image endpoints times 2^s
            lo = pw * a0 + b
            hi = pw * a1 + b
            cs = self.cut * (1 << s)
            if hi <= cs:  # whole piece lower
                new.append([a0, a1, s + 1, self.mult * b + self.c * (1 << s), w + (0,)])
            elif lo >= cs:  # whole piece upper
                new.append([a0, a1, s + 2, self.mult * b + self.c * (1 << s), w + (1,)])
            else:
                xc = (cs - b) / pw
                new.append([a0, xc, s + 1, self.mult * b + self.c * (1 << s), w + (0,)])
                new.append([xc, a1, s + 2, self.mult * b + self.c * (1 << s), w + (1,)])
        self.pieces = new
        self.m += 1
        self.pw *= self.mult

    def native_starts(self, limit=None):
        """Integers x in a piece with mult^m x + b = 0 mod 2^s. Returns list of (x, piece index)."""
        out = []
        for idx, (a0, a1, s, b, w) in enumerate(self.pieces):
            mod = 1 << s
            r = (-b * pow(self.pw, -1, mod)) % mod
            lo = -(-a0.numerator // a0.denominator)  # ceil
            hi = -(-a1.numerator // a1.denominator)  # first integer >= a1 (excluded)
            x = lo + ((r - lo) % mod)
            while x < hi:
                out.append((x, idx))
                if limit is not None and len(out) >= limit:
                    return out
                x += mod
        return out

    def count(self):
        tot = 0
        for a0, a1, s, b, w in self.pieces:
            mod = 1 << s
            r = (-b * pow(self.pw, -1, mod)) % mod
            lo = -(-a0.numerator // a0.denominator)
            hi = -(-a1.numerator // a1.denominator)
            x = lo + ((r - lo) % mod)
            if x < hi:
                tot += (hi - 1 - x) // mod + 1
        return tot


def native_block(x: int, N: int):
    """One native block from x in [N, 2N) for 3x+1, or None."""
    if not x & 1:
        return None
    v = 3 * x + 1
    if v >= 4 * N:
        return v >> 2 if x & 3 == 1 else None
    return v >> 1


def ceil_log3(N: int) -> int:
    h, p = 0, 1
    while p < N:
        p *= 3
        h += 1
    return h
