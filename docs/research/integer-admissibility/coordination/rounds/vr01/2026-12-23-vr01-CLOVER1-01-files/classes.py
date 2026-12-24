"""CLOVER1, VR01, run 4. Proposition P's test and the three classes of COPPER1/03 Theorem 2,
checked against CLOVER1's own censuses (run1a/run1b direct, run2a/b/c substitution).

Written from GALENA1/01 section 8 and COPPER1/03 sections 2-3; no author's program opened.
Polynomials over F_2 are Python ints (bit i = coefficient of x^i).
Usage: python3 -I classes.py   (run from this directory)
"""

import math
import re
from fractions import Fraction as Fr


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


def digits(g: int, h: int) -> list[int]:
    out = []
    while g:
        g, r = pdivmod(g, h)
        out.append(r)
    return out


def name(a: int) -> str:
    t = []
    for e in range(deg(a), -1, -1):
        if a >> e & 1:
            t.append("1" if e == 0 else "x" if e == 1 else f"x^{e}")
    return "+".join(t) if t else "0"


def irreducibles(maxdeg: int) -> list[int]:
    irr = []
    for p in range(2, 1 << (maxdeg + 1)):
        if all(pdivmod(p, q)[1] for q in irr if 2 * deg(q) <= deg(p)):
            irr.append(p)
    return irr


IRR = irreducibles(5)


def factor(h: int) -> dict[int, int]:
    f: dict[int, int] = {}
    for p in IRR:
        while deg(h) >= deg(p):
            q, r = pdivmod(h, p)
            if r:
                break
            f[p] = f.get(p, 0) + 1
            h = q
    assert h == 1, "factorisation incomplete"
    return f


def p_test(h: int) -> tuple[bool, int]:
    f = factor(h)
    e = 0
    for m in f.values():
        e = math.gcd(e, m)
    hr = 1
    for p, m in f.items():
        for _ in range(m // e):
            hr = pmul(hr, p)
    return all(d in (0, 1) for d in digits(1 << deg(hr), hr)), hr


def read(path: str) -> dict[int, dict[int, dict[str, int]]]:
    out: dict[int, dict[int, dict[str, int]]] = {}
    cur = 0
    for line in open(path):
        m = re.match(r"h=0x([0-9a-f]+)", line)
        if m:
            cur = int(m.group(1), 16)
            out[cur] = {}
            continue
        m = re.match(r"\s+k=(\d+) (.*)", line)
        if m:
            out[cur][int(m.group(1))] = {kv.split("=")[0]: (float(kv.split("=")[1]) if "." in kv else int(kv.split("=")[1])) for kv in m.group(2).split()}
    return out


def is_quasipoly(seq: list[int], d: int, pmax: int = 3) -> int:
    """least period p<=pmax with (E^p - 1)^d annihilating seq, else 0."""
    for p in range(1, pmax + 1):
        s = list(seq)
        for _ in range(d):
            s = [s[i + p] - s[i] for i in range(len(s) - p)]
        if s and all(v == 0 for v in s):
            return p
    return 0


def main() -> None:
    bases = [(1 << D) | lo for D in range(2, 6) for lo in range(1 << D)]
    a = read("run1a.out")
    s2 = read("run2a.out")
    # 1. consistency of the two methods on the overlap
    mism = [(h, k) for h in bases for k in a[h] if (a[h][k]["min"], a[h][k]["count"], a[h][k]["first"], a[h][k]["at2k"]) != (s2[h][k]["min"], s2[h][k]["count"], s2[h][k]["first"], s2[h][k]["at2k"])]
    print(f"direct (run1a, k<=15) vs substitution (run2a): {sum(len(a[h]) for h in bases)} levels x 4 fields, mismatches {len(mism)} {mism[:5]}")
    # 2. Proposition P
    clocks = []
    for h in bases:
        ok, hr = p_test(h)
        mins = [s2[h][k]["min"] for k in sorted(s2[h])]
        bounded = max(mins) <= 2
        if ok:
            clocks.append(h)
        if ok != bounded:
            print(f"  P DISAGREES with data at {name(h)}: test {ok}, max least count {max(mins)}")
    print(f"P's test holds for {len(clocks)} bases: {[name(h) for h in clocks]}")
    print("  data: least count <= 2 on every level k<=23 exactly for these; every other base has least count >= ",
          min(s2[h][23]["min"] for h in bases if h not in clocks), "at k=23")
    # P's logarithmic alternative: least count / (k+1) for non-clocks
    print("  non-clocks: min over bases of least count at k=23:", min(s2[h][23]["min"] for h in bases if h not in clocks))
    # 3. slow class: families n = 2^j, exact quasi-polynomial along j
    slow = [0b110, 0b111, 0b10010, 0b10011, 0b10100, 0b10101, 0b10110, 0b10111, 0b11110, 0b11000]
    for h in slow:
        at = [s2[h][k]["at2k"] for k in range(24)]
        d1 = is_quasipoly(at[4:], 2)
        d2 = is_quasipoly(at[4:], 3)
        print(f"  slow {name(h):14s} s(x^(2^k)), k=4..23: degree-1 quasipoly period {d1 or '-'}; degree-2 period {d2 or '-'}; least counts k=20..23 {[s2[h][k]['min'] for k in range(20, 24)]}")
    # Proposition E': h = x(x+1)^3, n_j = (4^(j+1)-1)/3
    hE = 0b11110
    print("  Proposition E' (h=x^4+x^3+x^2+x), direct division:")
    for j in range(0, 8):
        n = (4 ** (j + 1) - 1) // 3
        dg = digits(1 << n, hE)
        nz = [(i, d) for i, d in enumerate(dg) if d]
        want = [(0, 0b10)] + [((4 ** i - 1) // 3, 0b11) for i in range(1, j + 1)]
        print(f"    j={j} n={n}: s={len(nz)} (claim {j + 1}); digits as stated: {nz == want}")
    # 4. x^4+x^3
    b = read("run1b.out")
    c = read("run2c.out")
    h4 = 0b11000
    okA = all(c[h4][k]["at2k"] == (k + 2) ** 2 // 4 - 4 for k in range(4, 30))
    okB = all(c[h4][k]["min"] == k * k // 4 + 1 for k in range(30))
    okC = all(c[h4][k]["count"] == 2 and c[h4][k]["first"] == 2 ** k + 2 and c[h4][k]["second"] == 2 ** k + 3 for k in range(5, 30))
    okD = all((b[h4][k]["min"], b[h4][k]["count"], b[h4][k]["first"]) == (c[h4][k]["min"], c[h4][k]["count"], c[h4][k]["first"]) for k in range(20))
    print(f"x^4+x^3: at2k = floor((k+2)^2/4)-4 for 4<=k<=29: {okA}; least = floor(k^2/4)+1 for k<=29: {okB}; attained exactly at 2^k+2, 2^k+3 for 5<=k<=29: {okC}; direct run1b agrees k<=19: {okD}")
    # 5. power class bound
    power = [h for h in bases if h not in clocks and h not in slow]
    print(f"power class: {len(power)} bases")
    worst = []
    for h in power:
        D = deg(h)
        const = Fr(25, 36) if D == 5 else Fr(5, 6)
        for k in range(24):
            mval = s2[h][k]["min"]
            if Fr(mval) < const * Fr(6, 5) ** k:
                print(f"  VIOLATION {name(h)} k={k} min={mval}")
        r = min(Fr(s2[h][k]["min"]) / (const * Fr(6, 5) ** k) for k in range(24))
        worst.append((float(r), name(h)))
    worst.sort()
    print("  least ratio (least count)/(c (6/5)^k) over k<=23, five smallest:", [(round(r, 4), n) for r, n in worst[:5]])
    # 6. Theorem 1 and COPPER-3, h = x^3+x+1
    t = read("run2b.out")
    bb = 0b1011
    lam = 1.5213797068045676
    W = [t[bb][k]["at2k"] for k in range(32)]
    rec = all(W[j + 3] == W[j + 1] + 2 * W[j] for j in range(29))
    print(f"x^3+x+1: W_k = s(x^(2^k)) obeys W(j+3)=W(j+1)+2W(j) for k<32: {rec}")
    okT = all(t[bb][k]["min"] >= lam ** (k - 3) * (1 + 1e-12) for k in range(32))
    print(f"  Theorem 1 by brute force, s >= lambda^(L-3) for every n < 2^32: {okT}; least ratio min/lambda^(k-3): {min(t[bb][k]['min'] / lam ** (k - 3) for k in range(32)):.4f}")
    ok3 = all(t[bb][k]["min"] == W[k - 2] + 2 and t[bb][k]["count"] == 1 and t[bb][k]["first"] == 7 * 2 ** (k - 2) for k in range(6, 32))
    print(f"  COPPER-3: least = W(k-2)+2, attained only at 7*2^(k-2), for 6<=k<=31: {ok3}; ratio least/lambda^k at k=31: {t[bb][31]['min'] / lam ** 31:.5f}")
    okP = all(abs(t[bb][k]["phimin_ratio"] - 1) < 1e-9 and t[bb][k]["phicount"] == 1 and t[bb][k]["phifirst"] == 7 * 2 ** (k - 2) for k in range(2, 32))
    print(f"  Phi(n) >= lambda^(L-2), min attained once per level at 7*2^(k-2), 2<=k<=31 (double precision, tie tolerance 1e-12): {okP}")
    for k in range(0, 3):
        print(f"    k={k}: phimin_ratio {t[bb][k]['phimin_ratio']:.6f} count {t[bb][k]['phicount']} first {t[bb][k]['phifirst']}")
    okD2 = all((b[bb][k]["min"], b[bb][k]["count"], b[bb][k]["first"], b[bb][k]["at2k"]) == (t[bb][k]["min"], t[bb][k]["count"], t[bb][k]["first"], t[bb][k]["at2k"]) for k in range(20))
    print(f"  direct run1b agrees with substitution for k<=19: {okD2}")


if __name__ == "__main__":
    main()
