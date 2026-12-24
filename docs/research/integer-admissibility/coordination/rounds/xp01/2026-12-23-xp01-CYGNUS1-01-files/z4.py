"""Polynomials over Z/4 as bit planes (a, b) meaning a + 2b, a, b in F_2[x] as Python ints."""

def add(X, Y):
    a1, b1 = X
    a2, b2 = Y
    return (a1 ^ a2, b1 ^ b2 ^ (a1 & a2))

def neg(X):
    a, b = X
    return (a, a ^ b)

def scal(c: int, X):
    if c == 0:
        return (0, 0)
    if c == 1:
        return X
    if c == 2:
        return (0, X[0])
    return neg(X)

def shift(X, k: int):
    return (X[0] << k, X[1] << k)

def mul_lift(X, g: int):
    """X times iota(g), g in F_2[x]."""
    r = (0, 0)
    i = 0
    while g:
        if g & 1:
            r = add(r, shift(X, i))
        g >>= 1
        i += 1
    return r

def deg(X) -> int:
    return max(X[0].bit_length(), X[1].bit_length()) - 1

def quotrem(X, h: int):
    """Division by the monic lift of h over Z/4."""
    d = h.bit_length() - 1
    Q = (0, 0)
    R = X
    t = deg(R)
    while t >= d:
        c = ((R[0] >> t) & 1) + 2 * ((R[1] >> t) & 1)
        if c:
            Q = add(Q, scal(c, (1 << (t - d), 0)))
            R = add(R, neg(scal(c, shift((h, 0), t - d))))
        t -= 1
    return Q, R

def clmul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r

def f2_quotrem(a: int, h: int):
    d = h.bit_length() - 1
    q = 0
    while a.bit_length() - 1 >= d:
        s = a.bit_length() - 1 - d
        q |= 1 << s
        a ^= h << s
    return q, a
