"""Carry-free laboratory over F_2[x]: rows of the map f -> f/x (f(0)=0), (m f + 1)/x (f(0)=1).

For m = x^2 + x + 1 an odd step raises the degree by one and an even step lowers it by one,
so a cycle needs n = 2u. On row (n,u) = (2u,u): D = x^n + m^u, rho_W = sum_j x^{p_j} m^{u-1-j},
and W is a cycle word exactly when D divides rho_W. Polynomials are Python ints (bit i = x^i).
"""

import sys
from itertools import combinations
from math import comb


def pmul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pmod(a: int, d: int) -> int:
    dl = d.bit_length()
    while a.bit_length() >= dl:
        a ^= d << (a.bit_length() - dl)
    return a


def is_primitive(pos: tuple[int, ...], n: int) -> bool:
    bits = sum(1 << p for p in pos)
    mask = (1 << n) - 1
    for d in range(1, n // 2 + 1):
        if n % d == 0 and ((bits >> d) | (bits << (n - d))) & mask == bits:
            return False
    return True


def main() -> None:
    m = 0b111
    u_max = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    print("u n degD N=C(n,u) N/2^degD zero_words primitive_zero_words primitive_cycles residues_hit")
    for u in range(2, u_max + 1):
        n = 2 * u
        powers = [1]
        for _ in range(u):
            powers.append(pmul(powers[-1], m))
        d = (1 << n) ^ powers[u]
        deg_d = d.bit_length() - 1
        table = [[pmod(pmul(1 << p, powers[k]), d) for k in range(u)] for p in range(n)]
        zero = 0
        primitive_zero = 0
        seen: set[int] = set()
        for pos in combinations(range(n), u):
            r = 0
            for j, p in enumerate(pos):
                r ^= table[p][u - 1 - j]
            if r == 0:
                zero += 1
                if is_primitive(pos, n):
                    primitive_zero += 1
            if u <= 9:
                seen.add(r)
        hit = f"{len(seen)}/{2**deg_d}" if u <= 9 else "-"
        total = comb(n, u)
        print(u, n, deg_d, total, f"{total / 2**deg_d:.2f}", zero, primitive_zero, primitive_zero // n, hit, flush=True)


if __name__ == "__main__":
    main()
