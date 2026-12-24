"""CLOVER1, VR01, run 5. Item 10, CLOVER1's share: the steward's checks listed in the
BI01 wave-1 digest (bi01/2026-12-19-bi01-CLDC1-01-int.md) section 4, rerun from the
definitions in the cited sections. No author's or steward's program opened.
Usage: python3 -I item10.py
"""

import math
import random
from fractions import Fraction as Fr
from itertools import product

random.seed(20261223)


# ---------- T (GALENA1/01 section 9): s_{x-a}(P) + s_{x-b}(P) >= deg P + 2, characteristic 0
def taylor(coef: list[int], a: int) -> list[int]:
    """coefficients of P(y + a) in y; coef[i] is the coefficient of x^i."""
    out = [0] * len(coef)
    for i, c in enumerate(coef):
        if c:
            for j in range(i + 1):
                out[j] += c * math.comb(i, j) * a ** (i - j)
    return out


def weight(coef: list[int], a: int) -> int:
    return sum(1 for c in taylor(coef, a) if c)


def check_t() -> None:
    fails = 0
    tested = 0
    tight = 0
    # exhaustive: all integer polynomials of degree exactly d <= 5 with coefficients in [-2, 2], (a, b) = (0, 1)
    for d in range(0, 6):
        for cs in product(range(-2, 3), repeat=d + 1):
            if cs[-1] == 0:
                continue
            tested += 1
            s = weight(list(cs), 0) + weight(list(cs), 1)
            fails += s < d + 2
            tight += s == d + 2
    print(f"T exhaustive (deg<=5, coefficients in [-2,2], a=0, b=1): {tested} polynomials, failures {fails}, equality cases {tight}")
    fails = 0
    for _ in range(20000):
        d = random.randint(0, 9)
        cs = [random.choice([0, 0, 0, random.randint(-3, 3)]) for _ in range(d)] + [random.choice([-2, -1, 1, 2])]
        a, b = random.sample(range(-5, 6), 2)
        fails += weight(cs, a) + weight(cs, b) < d + 2
    print(f"T random sparse (20000, deg<=9, a!=b in [-5,5]): failures {fails}")
    eq2 = True
    for d in range(10):
        for a, b in [(0, 1), (2, -3), (-1, 4)]:
            p = [math.comb(d, i) * (-a) ** (d - i) for i in range(d + 1)]  # (x-a)^d
            eq2 &= weight(p, a) + weight(p, b) == d + 2
    print(f"T equality at (x-a)^d, d<=9, three pairs (a,b): {eq2}")


# ---------- H (GALENA1/01 section 5): words with every suffix value z_i < 1, beta = 3/2
def h_brute(n: int) -> tuple[int, list[int]]:
    """C_n, and for each word length the count of words first rejected at that length."""
    count = 0
    for w in range(1 << n):
        e = [(w >> i) & 1 for i in range(n)]
        ok = True
        for i in range(n):
            # z_i * 3^(n-i) = sum_{h=i}^{n-1} e_h 2^(h-i+1) 3^(n-1-h) < 3^(n-i)
            z = sum(e[h] * 2 ** (h - i + 1) * 3 ** (n - 1 - h) for h in range(i, n))
            if z >= 3 ** (n - i):
                ok = False
                break
        count += ok
    return count, []


def h_recurrence(nmax: int) -> list[int]:
    beta = Fr(3, 2)
    x = Fr(1)
    d = [0]
    for _ in range(nmax):
        y = beta * x
        di = math.floor(y)
        d.append(di)
        x = y - di
    C = [1]
    for n in range(1, nmax + 1):
        C.append(1 + sum(d[i] * C[n - i] for i in range(1, n + 1)))
    return C


def check_h() -> None:
    N = 18
    rec = h_recurrence(N)
    brute = [h_brute(n)[0] for n in range(N + 1)]
    print(f"H: brute C_n, n=0..{N}: {brute}")
    print(f"H: recurrence equal for n<={N}: {brute == rec}; digest values 2,3,5,8,12,18,27,40,60,90,134,201 for n=1..12: {rec[1:13] == [2, 3, 5, 8, 12, 18, 27, 40, 60, 90, 134, 201]}")
    beta = 1.5
    print("H: beta^n <= C_n <= sum beta^j for all n<=18:", all(beta**n <= rec[n] <= sum(beta**j for j in range(n + 1)) for n in range(N + 1)))
    # five observed parities: 13 words avoid adjacent ones; which of them is rejected
    avoid = [w for w in range(32) if not (w & (w >> 1))]
    rej = []
    for w in avoid:
        e = [(w >> i) & 1 for i in range(5)]
        if any(sum(e[h] * 2 ** (h - i + 1) * 3 ** (4 - h) for h in range(i, 5)) >= 3 ** (5 - i) for i in range(5)):
            rej.append("".join(str(b) for b in e))
    print(f"H: words of length 5 avoiding 11: {len(avoid)}; of these rejected by the beta test: {rej} (written e_0..e_4)")
    # first detection at bit n: 2 C_{n-1} - C_n
    print("H: first detections 2C_(n-1)-C_n, n=1..12:", [2 * rec[n - 1] - rec[n] for n in range(1, 13)])


# ---------- CINDER1/01 Proposition 1 (function field): Lambda(A) = xA + A + floor(A/x)
def lam(a: int) -> int:
    return (a << 1) ^ a ^ (a >> 1)


def check_cinder() -> None:
    fails = 0
    for _ in range(2000):
        a = 0
        while a == 0:
            a = sum(1 << j for j in range(1, 128, 2) if random.random() < 0.3)
        for i in range(1000):
            if i % 2 == 0 and a & 1:
                fails += 1
                break
            a = lam(a)
    print(f"CINDER Prop 1: 2000 random nonzero odd-exponent polynomials (exponents < 128), 1000 steps: failures {fails}")
    first2 = []
    for j in range(1, 40):
        a, prev, hit = 1 << j, None, None
        for i in range(4100):
            e = a & 1
            if prev == 1 and e == 1:
                hit = i
                break
            prev, a = e, lam(a)
        first2.append((j, hit))
    odd_ok = all(h is None for j, h in first2 if j % 2)
    print(f"  x^j, j odd < 40: never two consecutive odd terms in 4100 steps: {odd_ok}")
    print(f"  x^j, j even < 40: index of the second of the first two consecutive odd terms: {[(j, h) for j, h in first2 if j % 2 == 0]}")


# ---------- COPPER1/01 Proposition F (integers, shortcut map T)
def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def changes2(n: int) -> int:
    b = bin(n)[2:]
    return sum(1 for i in range(len(b) - 1) if b[i] != b[i + 1])


def check_f() -> None:
    fails = 0
    sel = 0
    worst = -99
    for n1 in range(1, 1 << 20, 2):
        r1 = v2(n1 + 1)
        a1 = (n1 + 1) >> r1
        p1 = 3**r1 * a1 - 1  # peak after r1 odd steps
        e1 = v2(p1)
        n2 = p1 >> e1
        r2 = v2(n2 + 1)
        mod = 1 << (e1 + r2)
        if (3**r1 * a1 - (1 - (1 << e1))) % mod:
            fails += 1
        if r1 == 1 and e1 % 2 == 1:
            sel += 1
            worst = max(worst, r2 - changes2(n1))
    print(f"Prop F: odd n' < 2^20: {1 << 19} valleys, congruence failures {fails}; with r'=1, e' odd: {sel}, max r''-D_2(n') = {worst}")


# ---------- repeats (GALENA1/01 section 10), K <= 128
def digits_str(n: int, b: int) -> str:
    s = []
    while n:
        s.append(str(n % b))
        n //= b
    return "".join(s)  # lowest digit first; repeats are orientation-free


def longest_repeat(words: list[str]) -> int:
    def has(L: int) -> bool:
        seen = set()
        for w in words:
            for i in range(len(w) - L + 1):
                t = w[i:i + L]
                if t in seen:
                    return True
                seen.add(t)
        return False

    lo = 0
    while has(lo + 1):
        lo += 1
    return lo


def check_repeats() -> None:
    for a, b, want in [(3, 2, [1, 3, 6, 9, 15, 19, 24]), (2, 3, [1, 1, 3, 5, 9, 11, 14])]:
        got = [longest_repeat([digits_str(a**k, b) for k in range(1, K + 1)]) for K in (2, 4, 8, 16, 32, 64, 128)]
        print(f"repeats {a}^k in base {b}, K=2..128: {got}; digest {want}: {got == want}")


# ---------- runs (COPPER1/01 section 7): worst longest-run / log2 k, 16 <= k <= 4000
def check_runs() -> None:
    best = (0.0, 0, 0)
    p = 3**15
    for k in range(16, 4001):
        p *= 3
        s = bin(p)[2:]
        run = max(len(x) for x in s.replace("01", "0 1").replace("10", "1 0").split())
        r = run / math.log2(k)
        if r > best[0]:
            best = (r, k, run)
    print(f"runs: worst ratio longest run of 3^k / log2 k over 16<=k<=4000: {best[0]:.4f} at k={best[1]} (run {best[2]})")


# ---------- CINDER1's minimisers (CINDER1/01 section 3)
def s(n: int, b: int) -> int:
    t = 0
    while n:
        t += n % b != 0
        n //= b
    return t


def check_minimisers() -> None:
    for k, n, want in [(28, 2**8 * 3**3 * 39443, 7), (54, 2**27 * 3**4 * 19 * 87211, 15), (62, 2**10 * 3**9 * 19 * 38749 * 310781, 18)]:
        print(f"minimiser k={k}: n={n}, in [2^k,2^(k+1)): {2**k <= n < 2**(k + 1)}, s2+s3 = {s(n, 2)}+{s(n, 3)} = {s(n, 2) + s(n, 3)} (digest {want})")


if __name__ == "__main__":
    check_t()
    check_h()
    check_cinder()
    check_f()
    check_repeats()
    check_runs()
    check_minimisers()
