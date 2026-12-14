"""TIBER1/01 run 1: independent check of imports K1-K3 (carry-free model, m = x^2+x+1 over F_2).

Polynomials over F_2 are Python ints; bit i is the coefficient of x^i.
"""
import itertools
import random
from math import comb

M = 0b111
T_POLY = 0b11


def pmul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def ppow(a: int, e: int) -> int:
    r = 1
    for _ in range(e):
        r = pmul(r, a)
    return r


def pmod(a: int, b: int) -> int:
    db = b.bit_length()
    while a.bit_length() >= db:
        a ^= b << (a.bit_length() - db)
    return a


def step(f: int) -> int:
    if f & 1:
        return (pmul(M, f) ^ 1) >> 1
    return f >> 1


def rho(word: str) -> int:
    u = word.count("1")
    r = 0
    j = 0
    for p, c in enumerate(word):
        if c == "1":
            r ^= pmul(1 << p, ppow(M, u - 1 - j))
            j += 1
    return r


def det(n: int, u: int) -> int:
    return (1 << n) ^ ppow(M, u)


def check_word_formula() -> None:
    rng = random.Random(1)
    for _ in range(2000):
        n = rng.randint(1, 40)
        word = "".join(rng.choice("01") for _ in range(n))
        u = word.count("1")
        f = rng.getrandbits(31)
        num, den_pow = f, 0  # formal branch application: value = num / x^den_pow
        for c in word:
            if c == "1":
                num = pmul(M, num) ^ (1 << den_pow)
            den_pow += 1
        assert den_pow == n
        assert num == pmul(ppow(M, u), f) ^ rho(word), word
    print("1. word formula x^n T_W(f) = m^u f + rho_W: 2000 random words OK")


def check_k1() -> None:
    for f in range(1, 1 << 13):
        g, eps = f >> 1, f & 1
        expect = (pmul(M, g) ^ T_POLY) if eps else g
        assert step(f) == expect
    print("2. K1 normal form T(xg+e) = m^e g + e t: all f of degree <= 12 OK")


def cycle_identity(word: str, f0: int) -> bool:
    g0 = g1 = 0
    f = f0
    for c in word:
        assert (f & 1) == int(c)
        if c == "1":
            g1 ^= f >> 1
        else:
            g0 ^= f >> 1
        f = step(f)
    assert f == f0
    u = word.count("1")
    lhs = pmul(T_POLY, g0) ^ pmul(pmul(T_POLY, T_POLY), g1)
    return lhs == (0b10 if u & 1 else 0)


def check_rows(umax: int) -> None:
    print("3. rows n = 2u: u, words, Z(u), words with t | rho, cycles checked against tG0+t^2G1=ux")
    for u in range(1, umax + 1):
        n = 2 * u
        d = det(n, u)
        mpow = [ppow(M, e) for e in range(u)]
        z = tdiv = ident = 0
        for pos in itertools.combinations(range(n), u):
            r = 0
            for j, p in enumerate(pos):
                r ^= mpow[u - 1 - j] << p
            if pmod(r, T_POLY) == 0:
                tdiv += 1
            if pmod(r, d) == 0:
                z += 1
                if u <= 8:
                    word = "".join("1" if p in pos else "0" for p in range(n))
                    q, a = 0, r  # exact quotient rho / D
                    dd = d.bit_length()
                    while a.bit_length() >= dd:
                        sh = a.bit_length() - dd
                        q ^= 1 << sh
                        a ^= d << sh
                    assert a == 0
                    assert cycle_identity(word, q)
                    ident += 1
        print(f"   u={u} words={comb(n, u)} Z={z} t|rho={tdiv} identity_checked={ident}")


def check_k3() -> None:
    closing = []
    for u in range(1, 301):
        word = "1" * u + "0" * u
        if pmod(rho(word), det(2 * u, u)) == 0:
            closing.append(u)
    print("4. K3: u <= 300 with D | rho for 1^u 0^u:", closing)
    for k in range(1, 9):
        u = 1 << k
        f0 = ppow(T_POLY, u - 2)
        f, word = f0, []
        for _ in range(2 * u):
            word.append(str(f & 1))
            f = step(f)
        assert f == f0 and "".join(word) == "1" * u + "0" * u
    print("   orbit of t^(u-2) has parity word 1^u 0^u and closes: u = 2..256 OK")


if __name__ == "__main__":
    check_word_formula()
    check_k1()
    check_rows(9)
    check_k3()
