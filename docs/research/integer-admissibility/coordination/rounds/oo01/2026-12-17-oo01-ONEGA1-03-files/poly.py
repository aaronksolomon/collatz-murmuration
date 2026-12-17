"""Polynomials over F_2 as Python ints (bit i = coefficient of x^i). ONEGA1/02.
Used by the builders and finders only. check_cert.py and check_weights.py do
not import this module."""


def deg(p: int) -> int:
    return p.bit_length() - 1


def mul(a: int, b: int) -> int:
    if b > a:
        a, b = b, a
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def divmod2(a: int, b: int) -> tuple[int, int]:
    q, db = 0, deg(b)
    while a and deg(a) >= db:
        s = deg(a) - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def mod(a: int, b: int) -> int:
    return divmod2(a, b)[1]


def power(a: int, n: int) -> int:
    r = 1
    for _ in range(n):
        r = mul(r, a)
    return r


def spread(p: int, q: int) -> int:
    r, i = 0, 0
    while p:
        if p & 1:
            r |= 1 << (q * i)
        p >>= 1
        i += 1
    return r
