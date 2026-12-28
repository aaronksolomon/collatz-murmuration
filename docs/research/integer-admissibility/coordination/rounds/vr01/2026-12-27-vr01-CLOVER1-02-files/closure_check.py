"""CLOVER1, VR01 wave 2, item 11(c). The closure of COMET1/01 conjecture XP-C2, recomputed from its
statement only (closure.py of COMET1 not opened): over F_2, start from the seeds
  (i) additive plus constant, L(x) + c with L additive of degree 2^r >= 2;
  (ii) x (x+1)^(2^r - 1);  (iii) x^(2^r - 1) (x+1);
and close under perfect powers u -> u^e, composition on the right with x^d, and composition on the
right with additive polynomials B (B = sum_i b_i x^(2^i), monic, degree >= 2). Keep monic bases of
degree <= DMAX that are not clocks by Proposition P's test. Report the members by degree.
Usage: python3 -I closure_check.py DMAX [noclock]   (noclock: clocks removed from the seeds; members are
always filtered for clocks at the end)
"""
import math
import sys


def deg(a: int) -> int:
    return a.bit_length() - 1


def pmul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pdivmod(a: int, h: int) -> tuple[int, int]:
    q = 0
    while a and deg(a) >= deg(h):
        s = deg(a) - deg(h)
        q |= 1 << s
        a ^= h << s
    return q, a


def ppow(a: int, e: int) -> int:
    r = 1
    for _ in range(e):
        r = pmul(r, a)
    return r


def compose(A: int, B: int) -> int:
    """A(B(x))."""
    r, p = 0, 1
    for i in range(deg(A) + 1):
        if A >> i & 1:
            r ^= p
        p = pmul(p, B)
    return r


def name(a: int) -> str:
    t = []
    for e in range(deg(a), -1, -1):
        if a >> e & 1:
            t.append("1" if e == 0 else "x" if e == 1 else f"x^{e}")
    return "+".join(t)


IRR: list[int] = []
for p in range(2, 1 << 13):
    if all(pdivmod(p, q)[1] for q in IRR if 2 * deg(q) <= deg(p)):
        IRR.append(p)


def factor(h: int) -> dict[int, int]:
    f: dict[int, int] = {}
    for p in IRR:
        if deg(p) > deg(h):
            break
        while True:
            q, r = pdivmod(h, p)
            if r:
                break
            f[p] = f.get(p, 0) + 1
            h = q
    if h != 1:
        raise ValueError("factorisation incomplete")
    return f


def is_clock(h: int) -> bool:
    f = factor(h)
    e = 0
    for m in f.values():
        e = math.gcd(e, m)
    hr = 1
    for p, m in f.items():
        hr = pmul(hr, ppow(p, m // e))
    g, ds = 1 << deg(hr), []
    while g:
        g, r = pdivmod(g, hr)
        ds.append(r)
    return all(d in (0, 1) for d in ds)


def additive(maxdeg: int) -> list[int]:
    out = []
    r = 1
    while 2**r <= maxdeg:
        for low in range(1 << r):  # coefficients of x^(2^i), i < r
            B = 1 << (2**r)
            for i in range(r):
                if low >> i & 1:
                    B |= 1 << (2**i)
            out.append(B)
        r += 1
    return out


def main() -> None:
    DMAX = int(sys.argv[1])
    adds = additive(DMAX)
    seeds = set()
    for L in adds:
        seeds.add(L)
        seeds.add(L | 1)
    r = 1
    while 2**r <= DMAX:
        D = 2**r
        seeds.add(pmul(0b10, ppow(0b11, D - 1)))
        seeds.add(pmul(ppow(0b10, D - 1), 0b11))
        r += 1
    if len(sys.argv) > 2 and sys.argv[2] == "noclock":
        seeds = {h for h in seeds if not is_clock(h)}
    S = set(seeds)
    changed = True
    while changed:
        changed = False
        new = set()
        for u in S:
            for e in range(2, DMAX // deg(u) + 1):
                new.add(ppow(u, e))
            for d in range(2, DMAX // deg(u) + 1):
                new.add(compose(u, 1 << d))
            for B in adds:
                if deg(u) * deg(B) <= DMAX:
                    new.add(compose(u, B))
        new -= S
        if new:
            S |= new
            changed = True
    members = sorted((h for h in S if not is_clock(h)), key=lambda h: (deg(h), h))
    for D in range(1, DMAX + 1):
        row = [name(h) for h in members if deg(h) == D]
        print(f"degree {D}: {len(row)} {row}")


if __name__ == "__main__":
    main()
