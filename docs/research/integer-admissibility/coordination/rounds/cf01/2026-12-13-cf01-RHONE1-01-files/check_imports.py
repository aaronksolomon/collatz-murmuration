"""Run A: mechanical checks of imports K1-K3 for m = x^2+x+1 over F_2.

Polynomials are ints used as bit vectors (bit i = coefficient of x^i).
"""


def mul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pw(a: int, e: int) -> int:
    r = 1
    for _ in range(e):
        r = mul(r, a)
    return r


def divmod2(a: int, b: int) -> tuple[int, int]:
    q = 0
    db = b.bit_length()
    while a.bit_length() >= db:
        s = a.bit_length() - db
        q ^= 1 << s
        a ^= b << s
    return q, a


M = 0b111
T_ = 0b11


def step(f: int) -> int:
    return (f ^ (f << 1) ^ (f << 2) ^ 1) >> 1 if f & 1 else f >> 1


def v2(u: int) -> int:
    return (u & -u).bit_length() - 1


# (i) K1: T(xg+e) = m^e g + e t
for f in range(1, 1 << 13):
    g, e = f >> 1, f & 1
    if step(f) != (mul(M, g) ^ T_ if e else g):
        raise SystemExit(f"K1 fails at {f}")
print("K1 step identity: ok on degree <= 12")

# (iii) deg D
for u in range(1, 401):
    d = (1 << (2 * u)) ^ pw(M, u)
    if d.bit_length() - 1 != 2 * u - (1 << v2(u)):
        raise SystemExit(f"deg D fails at u={u}")
print("deg D = 2u - 2^v2(u): ok for u <= 400")

# K2: rho_W = u mod t is immediate; check D = 0 mod t
for u in range(1, 401):
    d = (1 << (2 * u)) ^ pw(M, u)
    if divmod2(d, T_)[1]:
        raise SystemExit("t does not divide D")
print("t | D: ok for u <= 400")

# (ii) K3
closing = []
for u in range(1, 201):
    num = pw(M, u) ^ (1 << u)
    rho, r = divmod2(num, pw(T_, 2))
    if r:
        raise SystemExit("t^2 does not divide m^u+x^u")
    direct = 0
    for j in range(u):
        direct ^= mul(1 << j, pw(M, u - 1 - j))
    if direct != rho:
        raise SystemExit("closed form of rho fails")
    d = (1 << (2 * u)) ^ pw(M, u)
    if divmod2(rho, d)[1] == 0:
        closing.append(u)
print("u <= 200 with D | rho(1^u 0^u):", closing)

for k in range(1, 11):
    u = 1 << k
    f0 = pw(T_, u - 2)
    f = f0
    word = []
    for _ in range(2 * u):
        word.append(f & 1)
        f = step(f)
    if f != f0 or word != [1] * u + [0] * u:
        raise SystemExit(f"valley orbit fails at k={k}")
print("valley orbit from t^(u-2) has word 1^u 0^u and closes: ok for k <= 10")
