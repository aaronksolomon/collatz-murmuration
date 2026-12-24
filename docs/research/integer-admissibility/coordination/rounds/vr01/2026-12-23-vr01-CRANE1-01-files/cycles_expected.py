"""Expected cycle counts (primitive necklaces / |D|) for the rows of qx+r (VR01 CRANE1)."""

import sys
from math import comb


def mobius(n: int) -> int:
    m, p, res = n, 2, 1
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            res = -res
        p += 1
    return -res if m > 1 else res


def primitive_necklaces(n: int, u: int) -> int:
    total = 0
    for d in range(1, n + 1):
        if n % d == 0 and u % (n // d) == 0:
            total += mobius(n // d) * comb(d, u * d // n)
    return total // n


def row(q: int, n: int, u: int) -> tuple[int, float]:
    D = 2**n - q**u
    return D, primitive_necklaces(n, u) / abs(D)


def main() -> None:
    for q, r, n, u in [(3, 1, 2, 1), (3, 1, 8, 5), (3, 1, 5, 3), (3, -1, 1, 1), (3, -1, 3, 2),
                       (3, -1, 11, 7), (3, -1, 19, 12), (5, 1, 7, 3), (5, 1, 5, 2), (5, -1, 2, 1),
                       (7, 1, 3, 1)]:
        D, e = row(q, n, u)
        print(f"q={q} r={r:+d} row=({n},{u}) |D|={abs(D)} expected={e:.4f}")
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 21
    rows = [(n, u) for n in range(1, nmax + 1) for u in range(1, n + 1) if 7**u > 2**n]
    tot = sum(row(7, n, u)[1] for n, u in rows)
    print(f"7x-1 rows with D<0, n<={nmax}: {len(rows)} rows, min |D| {min(abs(row(7, n, u)[0]) for n, u in rows)}, expected total {tot:.4f}")
    for q, r, nm in [(3, 1, 24), (3, -1, 24), (5, 1, 22), (5, -1, 22), (7, 1, 21), (7, -1, 21)]:
        rs = [(n, u) for n in range(1, nm + 1) for u in range(1, n + 1) if (2**n - q**u > 0) == (r > 0) and 2**n != q**u]
        print(f"q={q} r={r:+d} n<={nm}: expected total over all rows {sum(row(q, n, u)[1] for n, u in rs):.3f}")


if __name__ == "__main__":
    main()
