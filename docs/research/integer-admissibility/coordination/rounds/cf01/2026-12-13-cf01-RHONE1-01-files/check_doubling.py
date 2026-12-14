"""Run D: Frobenius doubling T^2(t^2 f^2) = t^2 T(f)^2, a failing word on u = 6,
and rho_W = f_0 D recomputed from the word for small cycles (m = x^2+x+1 over F_2)."""


def step(f: int) -> int:
    return (f ^ (f << 1) ^ (f << 2) ^ 1) >> 1 if f & 1 else f >> 1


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


def phi(f: int) -> int:
    return mul(0b101, mul(f, f))


for f in range(1, 1 << 15):
    if step(step(phi(f))) != phi(step(f)):
        raise SystemExit(f"doubling fails at {f}")
print("T^2(t^2 f^2) = t^2 T(f)^2: ok on degree <= 14")

u = 6
rho = 0
for j in range(u):
    rho ^= mul(1 << j, pw(0b111, u - 1 - j))
d = (1 << (2 * u)) ^ pw(0b111, u)
q, r = divmod2(rho, d)
print("u=6, W=1^6 0^6: deg rho, deg D, quotient, remainder (bits, low first):",
      rho.bit_length() - 1, d.bit_length() - 1, bin(q)[2:][::-1], bin(r)[2:][::-1])

# rho_W = f_0 D from the word, for the cycles through these least elements (Run B)
for least in (0b1, 0b101, 0b101001, 0b1000101, 0b1001101, 0b1010101, 0b1101101, 0b100111):
    word = []
    f = least
    while True:
        word.append(f & 1)
        f = step(f)
        if f == least:
            break
    n, uu = len(word), sum(word)
    rho = 0
    i = 0
    for p, e in enumerate(word):
        if e:
            rho ^= mul(1 << p, pw(0b111, uu - 1 - i))
            i += 1
    d = (1 << n) ^ pw(0b111, uu)
    q, r = divmod2(rho, d)
    k = (uu & -uu).bit_length() - 1
    print(f"least={bin(least)} u={uu} n={n} k={k} rho=f0*D: {r == 0 and q == least}"
          f" deg rho={rho.bit_length() - 1} = 2u-2 - (2^k-2-dmin)? "
          f"{rho.bit_length() - 1 == least.bit_length() - 1 + 2 * uu - (1 << k)}"
          f" word={''.join(map(str, word))}")
