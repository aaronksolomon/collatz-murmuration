"""Exact arithmetic in F_2[x]; a polynomial is an int bit mask (bit i = coefficient of x^i)."""

M = 0b111          # m = x^2 + x + 1
T1 = 0b11          # t = x + 1
B = 0b1110101      # b = x^6+x^5+x^4+x^2+1
A0 = 0b100011      # alpha_0 = x^5 + x + 1


def deg(p: int) -> int:
    return p.bit_length() - 1


def mul(a: int, b: int) -> int:
    r = 0
    while b:
        low = b & -b
        r ^= a << (low.bit_length() - 1)
        b ^= low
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


def power(a: int, n: int) -> int:
    r = 1
    for _ in range(n):
        r = mul(r, a)
    return r


def step_f(f: int) -> tuple[int, int]:
    """One step of T_m in the coordinate f. Returns (image, parity)."""
    if f & 1:
        return (mul(M, f) ^ 1) >> 1, 1
    return f >> 1, 0


def step_h(h: int) -> tuple[int, int]:
    """One step in h = t^2 f + 1: h -> m h / x if x | h (odd step of f), else (h + t) / x."""
    if h & 1:
        return (h ^ T1) >> 1, 0
    return mul(M, h) >> 1, 1


def to_h(f: int) -> int:
    return mul(mul(T1, T1), f) ^ 1


def components(p: int) -> list[int]:
    """p = sum_j x^j p_j(x^4); returns [p_0..p_3] as polynomials in y = x^4."""
    out = [0, 0, 0, 0]
    i = 0
    while p >> i:
        if (p >> i) & 1:
            out[i & 3] |= 1 << (i >> 2)
        i += 1
    return out


def from_components(c: list[int]) -> int:
    p = 0
    for j in range(4):
        i = 0
        while c[j] >> i:
            if (c[j] >> i) & 1:
                p |= 1 << (4 * i + j)
            i += 1
    return p


def fourth(a: int) -> int:
    """A(x) -> A(x)^4 = A(x^4)."""
    return from_components([a, 0, 0, 0])


def show(p: int) -> str:
    if p == 0:
        return "0"
    terms = []
    for i in range(deg(p), -1, -1):
        if (p >> i) & 1:
            terms.append("1" if i == 0 else ("x" if i == 1 else f"x^{i}"))
    return "+".join(terms)
