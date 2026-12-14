"""TIBER1/01 run 6: independent verification of the cycles listed by the census (m = x^2+x+1 over F_2)."""
import re
import sys
from math import comb

M = 0b111
PREC = 64  # precision in z = 1/x for the product identity


def pmul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def step(f: int) -> int:
    return ((f ^ (f << 1) ^ (f << 2) ^ 1) >> 1) if f & 1 else f >> 1


def rev_series(f: int) -> int:
    """f = x^d * S(z); return S mod z^PREC as an int with bit e = coefficient of z^e."""
    d = f.bit_length() - 1
    s = 0
    for e in range(min(d, PREC - 1) + 1):
        if (f >> (d - e)) & 1:
            s |= 1 << e
    return s


def smul(a: int, b: int) -> int:
    return pmul(a, b) & ((1 << PREC) - 1)


def sinv(a: int) -> int:
    inv = 1
    for _ in range(7):  # Newton: inv <- inv * (a*inv)  in char 2: inv^2 * a
        inv = smul(smul(inv, inv), a)
    assert smul(inv, a) == 1
    return inv


def mobius(n: int) -> int:
    r, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            r = -r
        p += 1
    return -r if n > 1 else r


def primitive_necklaces(u: int) -> int:
    return sum(mobius(d) * comb(2 * u // d, u // d) for d in range(1, u + 1) if u % d == 0) // (2 * u)


def main() -> None:
    mu = 0b111  # m(x)/x^2 = 1 + z + z^2
    lines = [ln for ln in open(sys.argv[1]) if ln.startswith("CYCLE")]
    tally: dict[int, int] = {}
    for ln in lines:
        g = re.match(r"CYCLE least=0x([0-9a-f]+) d=(\d+) u=(\d+) n=(\d+) v2u=(\d+) N=(\d+)", ln)
        f0, d, u, n, k, big_n = int(g[1], 16), int(g[2]), int(g[3]), int(g[4]), int(g[5]), int(g[6])
        assert n == 2 * u and u % (1 << k) == 0 and (u >> k) & 1
        f, word, states = f0, [], []
        for i in range(n):
            assert i == 0 or f != f0, "returned early"
            states.append(f)
            word.append(f & 1)
            f = step(f)
        assert f == f0
        assert sum(word) == u
        w = "".join(map(str, word))
        assert all(w != w[:p] * (n // p) for p in range(1, n) if n % p == 0), "not primitive"
        rho, j = 0, 0
        for p, c in enumerate(word):
            if c:
                r = 1
                for _ in range(u - 1 - j):
                    r = r ^ (r << 1) ^ (r << 2)
                rho ^= r << p
                j += 1
        mpow = 1
        for _ in range(u):
            mpow = mpow ^ (mpow << 1) ^ (mpow << 2)
        det = (1 << n) ^ mpow
        assert det.bit_length() - 1 == 2 * u - (1 << k)
        assert pmul(f0, det) == rho
        degs = [s.bit_length() - 1 for s in states]
        assert min(degs) == d and degs[0] == d and degs.count(d) == big_n
        assert f0 == min(s for s in states if s.bit_length() - 1 == d)
        assert d <= (1 << k) - 2 and ((d == (1 << k) - 2) == (big_n % 2 == 1))
        prod = 1
        for s in states:
            if s & 1:
                dd = s.bit_length() - 1
                if dd + 2 < PREC:
                    term = (sinv(smul(mu, rev_series(s))) << (dd + 2)) & ((1 << PREC) - 1)
                    prod = smul(prod, 1 ^ term)
        rhs = sinv(1)
        mu_u = 1
        for _ in range(u % 64 if u % 64 else 64):  # mu^64 = 1 mod z^64
            mu_u = smul(mu_u, mu)
        if u % 64 == 0:
            mu_u = 1
        rhs = sinv(mu_u)
        assert prod == rhs, "product identity"
        tally[u] = tally.get(u, 0) + 1
        if u in (48, 80):
            print(f"u={u} least=0x{f0:x} d={d} N={big_n} word={w}")
    print("verified cycles by row:", sorted(tally.items()), "total", sum(tally.values()))
    print("uniform-model expectation on rows u = 16 j:")
    total = 0.0
    for j in range(1, 16, 2):
        u = 16 * j
        pn = primitive_necklaces(u)
        e = 2 * pn / 2 ** (2 * u - 16)
        total += e
        print(f"   u={u} primitive necklaces={pn:.6e} expectation={e:.2f} found={tally.get(u, 0)}")
    print(f"   sum of expectations for j <= 15: {total:.1f}")


if __name__ == "__main__":
    main()
