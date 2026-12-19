"""verify.py -- BI01 CINDER1/01.  Independent checks of the C programs, written from the definitions.

  python3 verify.py census WORKDIR B     brute force over every start below 2^B, both tests, against orbit.c output
  python3 verify.py floor                the closed formula of GCR1/01 3.1 for the floor map
  python3 verify.py records WORKDIR      recompute record holders of the large runs with Python integers
  python3 verify.py cross WORKDIR        sparse.c against joint.c on their common range
"""
import subprocess
import sys
from collections import defaultdict
from fractions import Fraction


def M(n: int) -> int:
    return (3 * n + 1) // 2


def sigma_residue(n: int, cap: int = 2000) -> int:
    """Index of the parity completing the first pair 11, i.e. 1 + first i with n_i = 3 mod 4."""
    for i in range(cap):
        if n % 4 == 3:
            return i + 1
        n = M(n)
    return cap


def sigma_exact(n: int, cap: int = 2000) -> int:
    """Index T of the first parity such that some suffix i <= T has sum_{j<=T-i} e_{i+j} (2/3)^j >= 3/2."""
    sums: list[Fraction] = []      # sums[i] = partial sum for suffix i; weights[i] = (2/3)^(T-i)
    weights: list[Fraction] = []
    for t in range(cap):
        e = n & 1
        sums.append(Fraction(0))
        weights.append(Fraction(1))
        if e:
            for i in range(len(sums)):
                sums[i] += weights[i]
        if any(s >= Fraction(3, 2) for s in sums):
            return t
        # prune suffixes that can never fail from here on is not attempted: this is the definition
        weights = [w * Fraction(2, 3) for w in weights]
        n = M(n)
        if len(sums) > 80:           # a suffix older than 80 steps has weight below (2/3)^80; keep exact but bounded
            keep = [i for i in range(len(sums)) if sums[i] + 3 * weights[i] >= Fraction(3, 2)]
            sums = [sums[i] for i in keep]
            weights = [weights[i] for i in keep]
    return cap


def read_orbit(path: str):
    hist = defaultdict(dict)
    rec = {}
    for line in open(path):
        p = line.split()
        if p[0] == "H":
            hist[int(p[1])][int(p[2])] = int(p[3])
        elif p[0] == "REC":
            rec[int(p[1])] = (int(p[2]), int(p[3]))
    return hist, rec


if sys.argv[1] == "census":
    W, B = sys.argv[2], int(sys.argv[3])
    for test, fn in (("11", sigma_residue), ("Z", sigma_exact)):
        out = f"{W}/verify_{test}_{B}.txt"
        subprocess.run([f"{W}/orbit", "M", test, str(B), out], check=True)
        hist, _ = read_orbit(out)
        mine = defaultdict(lambda: defaultdict(int))
        for n0 in range(1, 2**B):
            s = fn(n0)
            if s >= n0.bit_length():
                mine[n0.bit_length()][s] += 1
        same = all(dict(mine[b]) == hist[b] for b in range(1, B + 1))
        print(f"test {test}: brute force over 0 < n0 < 2^{B} agrees with orbit.c for every (bit length, sigma): {same}; starts compared {sum(sum(v.values()) for v in mine.values())}")
elif sys.argv[1] == "floor":
    bad = 0
    for n in range(2, 1 << 17):
        a = (n & -n).bit_length() - 1
        t = n >> a
        x = 3**a * t - 1
        pred = a + ((x & -x).bit_length() - 1) - 1 if x else None
        m, i = n, 0
        while m % 4 != 3:
            m = (3 * m) // 2
            i += 1
            if i > 10000:
                break
        if pred != i:
            bad += 1
    print("floor map: first time at 3 mod 4 equals a + v2(3^a t - 1) - 1 for every 2 <= n < 2^17:", bad == 0, "(n = 1 never arrives: 1 is fixed)")
elif sys.argv[1] == "records":
    W = sys.argv[2]
    for fname, fn in (("o_M11_46.txt", sigma_residue), ("o_MZ_52.txt", sigma_exact)):
        _, rec = read_orbit(f"{W}/{fname}")
        ok = 0
        for b, (s, n0) in rec.items():
            if b >= 8 and n0:
                assert n0.bit_length() == b and fn(n0) == s, (fname, b, s, n0)
                ok += 1
        print(f"{fname}: {ok} record holders recomputed with Python integers and exact fractions: all agree")
elif sys.argv[1] == "cross":
    W = sys.argv[2]
    j = {}
    for line in open(f"{W}/joint35.txt"):
        p = line.split()
        if p[0] == "K":
            j[int(p[1])] = (int(p[3]), int(p[5]), int(p[7]))
    s = {}
    for line in open(f"{W}/sparse62.txt"):
        p = line.split()
        s[int(p[1])] = (int(p[3]), int(p[5]), int(p[7]))
    print("sparse.c and joint.c give the same (minimum, number of minimisers, smallest minimiser) for 4 <= k <= 35:", all(j[k] == s[k] for k in j))
    def s2(n): return bin(n).count("1")
    def s3(n):
        c = 0
        while n:
            c += n % 3 != 0
            n //= 3
        return c
    print("every listed minimiser has the stated digit counts:", all(s2(v[2]) + s3(v[2]) == v[0] and v[2].bit_length() == k + 1 for k, v in s.items()))
