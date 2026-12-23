"""FM01/GORGE1. Native primitive cycles, nonzero unit-at-x multipliers."""
from itertools import combinations, product
from typing import Iterator


def degree(n: int, p: int) -> int:
    if p == 2:
        return n.bit_length() - 1
    d = -1
    while n:
        n //= p
        d += 1
    return d


def add(a: int, b: int, p: int, sign: int = 1) -> int:
    if p == 2:
        return a ^ b
    value, place = 0, 1
    while b:
        value += place * ((a + sign * b) % p)
        a //= p
        b //= p
        place *= p
    return value + place * a


def mul(a: int, b: int, p: int) -> int:
    if b > a:
        a, b = b, a
    value = 0
    while b:
        digit = b % p
        if digit:
            value = add(value, a, p, 1 if digit == 1 else -1)
        a *= p
        b //= p
    return value


def divide(a: int, b: int, p: int) -> tuple[int, int]:
    if not b:
        raise ZeroDivisionError
    d = degree(b, p)
    inv = b // p**d
    q = 0
    while (k := degree(a, p)) >= d:
        c = (a // p**k * inv) % p
        q += c * p**(k - d)
        a = add(a, b * p**(k - d), p, -c)
    return q, a


def systems() -> Iterator[tuple[int, int]]:
    for p, limit in [(2, 16), (3, 27)]:
        for m in range(1, limit):
            if m % p:
                yield p, m


def step(f: int, m: int, p: int) -> int:
    return (mul(f, m, p) if f % p else f) // p


def native(p: int, m: int, u: int) -> tuple[int, int, int, int, int | None]:
    n = degree(m, p) * u
    powers = [1]
    for _ in range(u):
        powers.append(mul(powers[-1], m, p))
    det = add(p**n, powers[-1], p, -1)
    total = hits = 0
    witness = None
    # Largest cyclic rotation begins with a nonzero digit.
    for tail in combinations(range(1, n), u - 1):
        pos = (0,) + tail
        for digits in product(range(1, p), repeat=u):
            w = bytearray(n)
            for i, a in zip(pos, digits):
                w[i] = a
            if any(w[i:] + w[:i] >= w for i in tail):
                continue
            total += 1
            num = 0
            for i, a, power in zip(pos, digits, reversed(powers[:-1])):
                num = add(num, power * p**i, p, -(a * m % p))
            f, rem = divide(num, det, p)
            if rem:
                continue
            g = f
            for i, a in enumerate(w):
                if g % p != a or (i and g == f):
                    raise ValueError((p, m, u, f, w, i))
                g = step(g, m, p)
            if g != f or not f:
                raise ValueError((p, m, u, f, g))
            hits += 1
            if witness is None:
                witness = f
    return det, degree(det, p), total, hits, witness


if __name__ == "__main__":
    print("p,M,u,D,degD,primitive_necklaces,cycles,first_root")
    for p, m in systems():
        if not degree(m, p):
            continue
        for u in range(1, (8 if p == 2 else 6) + 1):
            print(p, m, u, *native(p, m, u), sep=",", flush=True)
