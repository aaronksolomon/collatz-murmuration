"""Polynomials over F_2 as Python ints (bit i = coefficient of x^i). ONEGA1, OO01.

Written from the definitions in oo01-direct.md. No code is shared with the
BAIKAL1, TAHOE1 or CLDC1 scripts.
"""

X = 0b10
T = 0b11            # t = x + 1
M = 0b111           # m = x^2 + x + 1
KAPPA = 0b1101      # kappa = x^3 + x^2 + 1


def deg(p: int) -> int:
    return p.bit_length() - 1


def mul(a: int, b: int) -> int:
    if b > a:                # loop over the shorter operand
        a, b = b, a
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def divmod2(a: int, b: int) -> tuple[int, int]:
    if b == 0:
        raise ZeroDivisionError("division by the zero polynomial")
    q = 0
    db = deg(b)
    while a and deg(a) >= db:
        s = deg(a) - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def mod(a: int, b: int) -> int:
    return divmod2(a, b)[1]


def exact_div(a: int, b: int) -> int:
    q, r = divmod2(a, b)
    if r:
        raise ValueError("inexact division")
    return q


def power(a: int, n: int) -> int:
    r = 1
    for _ in range(n):
        r = mul(r, a)
    return r


def spread(p: int, q: int) -> int:
    """p(x) -> p(x^q) = p(x)^q for q a power of two (Frobenius)."""
    r = 0
    i = 0
    while p:
        if p & 1:
            r |= 1 << (q * i)
        p >>= 1
        i += 1
    return r


def at_one(p: int) -> int:
    return bin(p).count("1") & 1


def H(h: int) -> tuple[int, int]:
    """One step of H in the coordinate h = t^2 f + 1. Returns (image, branch);
    branch 1 means x | h (a multiplying step, an odd step of f)."""
    if h & 1 == 0:
        return mul(M, h) >> 1, 1
    return (h ^ T) >> 1, 0


def Tm(f: int) -> int:
    """The map T_m on f, m = x^2+x+1."""
    if f & 1 == 0:
        return f >> 1
    return (mul(M, f) ^ 1) >> 1


def parse_tex_poly(s: str) -> int:
    """Parse 'x^7+x^6+x^4+x^2+x', '0', '1', 'x^{10}+1' into a bit mask."""
    s = s.strip().replace(" ", "")
    if s == "0":
        return 0
    p = 0
    for term in s.split("+"):
        if term == "1":
            e = 0
        elif term == "x":
            e = 1
        elif term.startswith("x^{") and term.endswith("}"):
            e = int(term[3:-1])
        elif term.startswith("x^"):
            e = int(term[2:])
        else:
            raise ValueError(f"cannot parse term {term!r}")
        if p >> e & 1:
            raise ValueError("repeated term")
        p |= 1 << e
    return p
