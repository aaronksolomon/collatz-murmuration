"""Carry-free laboratory, m = x^2 + x + 1: is t^(u-2), t = x + 1, a cycle point on row u = 2^k?

Also records the least period and odd-step count of the orbit of (x+1)^e for small e.
"""

M = 0b111


def pmul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def step(f: int) -> tuple[int, int]:
    if f & 1:
        return (pmul(f, M) ^ 1) >> 1, 1
    return f >> 1, 0


def tpow(e: int) -> int:
    r = 1
    for _ in range(e):
        r = pmul(r, 0b11)
    return r


def orbit_return(f0: int, cap: int) -> tuple[int, int, int] | None:
    f, odd, maxdeg = f0, 0, f0.bit_length() - 1
    for k in range(1, cap + 1):
        f, o = step(f)
        odd += o
        maxdeg = max(maxdeg, f.bit_length() - 1)
        if f == f0:
            return k, odd, maxdeg
    return None


def main() -> None:
    print("k u start=t^(u-2) returns? period odd_steps max_degree")
    for k in range(1, 11):
        u = 2**k
        res = orbit_return(tpow(u - 2), 8 * u)
        print(k, u, f"t^{u - 2}", res)
    print("orbits of t^e, e <= 40: e -> (period, odd_steps, max_degree) or None within 4000 steps")
    for e in range(0, 41):
        print(e, orbit_return(tpow(e), 4000))


if __name__ == "__main__":
    main()
