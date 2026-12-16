"""Exact checks for VEGA1/01 (CY01). Standard library only. See run.md."""

from fractions import Fraction
from math import gcd
import random
import time

random.seed(20261215)
T0 = time.time()
LIMIT = 200_000


def report(name: str, ok: bool, detail: str = "") -> None:
    print(f"{name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        raise SystemExit(1)


def maj(a: int, b: int, c: int) -> int:
    return 1 if a + b + c >= 2 else 0


# ---------- C1, C2, C5: one odd step in binary ----------
def c1_c2_c5() -> None:
    n_checked = 0
    for n in range(1, LIMIT, 2):
        L = n.bit_length()
        b = [(n >> i) & 1 for i in range(L + 4)]
        bm = lambda i: 1 if i == -1 else b[i]  # noqa: E731
        c = [0] * (L + 5)
        t = [0] * (L + 5)
        t[0] = 1
        for i in range(L + 3):
            c[i + 1] = maj(b[i], bm(i - 1), c[i])
            # three-state machine on single digits: t_{i+1} = floor((3 b_i + t_i)/2)
            t[i + 1] = (3 * b[i] + t[i]) // 2
        # O1: digits of (3n+1)/2 = digits of T_{x+1}(f_n) XOR carry word
        y = (3 * n + 1) // 2
        carryfree = sum(((b[i + 1] ^ b[i]) << i) for i in range(L + 2))
        carryword = sum((c[i + 1] << i) for i in range(L + 2))
        assert y == carryfree ^ carryword, n
        # pair state collapses to the multiplication-by-3 carry
        for k in range(0, L + 3):
            assert t[k] == bm(k - 1) + c[k], (n, k)
        # RIGEL1/01 (1)
        for k in range(1, L + 3):
            a = n % (1 << k)
            d = bm(k - 1) + c[k]
            assert d == (3 * a + 1) >> k, (n, k)
            assert (3 * n + 1) >> k == 3 * (n >> k) + d, (n, k)
        # top carry = growth bit; RIGEL1/01 (2)
        kappa = y.bit_length() - L
        assert kappa in (0, 1)
        assert c[L] == kappa and c[L + 1] == kappa and c[L + 2] == 0
        assert bm(L - 1) + c[L] == 1 + kappa and b[L] + c[L + 1] == kappa and b[L + 1] + c[L + 2] == 0
        assert (kappa == 1) == (3 * n + 1 >= 1 << (L + 1))
        # C5: number of carries
        gamma = sum(c[1:])
        assert gamma == 2 * bin(n).count("1") + 1 - bin(3 * n + 1).count("1"), n
        n_checked += 1
    # distinguishability of the three states: outputs (c', t') on reading b
    table = {tt: [((1 if (tt == 2 or (tt == 1 and bb == 1)) else 0), (3 * bb + tt) // 2) for bb in (0, 1)] for tt in (0, 1, 2)}
    outs = {tt: tuple(o for o, _ in table[tt]) for tt in table}
    report("C1 O1 decomposition, 3-state machine", True, f"odd n < {LIMIT}: {n_checked} values")
    report("C1 states pairwise distinguishable by one output", len(set(outs.values())) == 3, str(outs))
    report("C2 top carry = kappa; RIGEL1/01 (1),(2)", True)
    report("C5 carry count identity", True)


# ---------- C3: O2 ----------
def floor_log2_ratio(p: int, q: int) -> int:
    """floor(log2(p/q)) for positive integers, exactly."""
    k = p.bit_length() - q.bit_length()
    if k >= 0:
        return k if p >= (q << k) else k - 1
    return k if (p << -k) >= q else k - 1


def c3() -> None:
    orbits, steps, lag1 = 3000, 200, 0
    total = 0
    for _ in range(orbits):
        x0 = random.randrange(3, 1 << 200)
        x = x0
        L0 = x0.bit_length()
        K = 0
        r = 0
        e = 0
        num, den = x0, 1  # x0 * prod (3 x_j + 1)/(2 x_j) over odd states so far
        while r < steps:
            if x & 1:
                y = (3 * x + 1) // 2
                K += y.bit_length() - x.bit_length()
                num *= 3 * x + 1
                den *= 2 * x
                x = y
                r += 1
                # floor(theta0 + r mu + Omega_r) - floor(theta0)
                rhs = floor_log2_ratio(num, den) - (L0 - 1)
                assert K == rhs, (x0, r)
                # mechanical word of slope mu and phase theta0
                M = floor_log2_ratio(x0 * 3**r, 1 << r) - (L0 - 1)
                assert K - M in (0, 1), (x0, r)
                lag1 += K - M
                total += 1
                assert x.bit_length() == L0 + K - e
            else:
                x //= 2
                e += 1
                assert x.bit_length() == L0 + K - e
    report("C3 O2 floor formula, K_r - M_r in {0,1}, bit length = L0 + K - e", True, f"{orbits} orbits x {steps} odd steps; K_r - M_r = 1 at {lag1} of {total} prefixes")


def c3b() -> None:
    steps = 200
    big = 0
    worst = 0
    for x0 in range(3, 4096):
        x = x0
        L0 = x0.bit_length()
        K = r = 0
        num, den = x0, 1
        on, od = 1, 1  # prod (3 x_j + 1)/(3 x_j) = 2^Omega_r
        while r < steps:
            if x & 1:
                y = (3 * x + 1) // 2
                K += y.bit_length() - x.bit_length()
                num *= 3 * x + 1
                den *= 2 * x
                on *= 3 * x + 1
                od *= 3 * x
                x = y
                r += 1
                assert K == floor_log2_ratio(num, den) - (L0 - 1), (x0, r)
                M = floor_log2_ratio(x0 * 3**r, 1 << r) - (L0 - 1)
                fo = floor_log2_ratio(on, od)
                assert 0 <= K - M <= fo + 1, (x0, r)
                worst = max(worst, K - M)
                big += K - M >= 1
            else:
                x //= 2
    report("C3b small starts: 0 <= K_r - M_r <= floor(Omega_r) + 1", True, f"x0 in [3, 4096); prefixes with K_r > M_r: {big}; largest K_r - M_r: {worst}")


# ---------- C4: O3 ----------
def gf2_mul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def c4() -> None:
    m = 0b111
    p = 1
    for u in range(1, 513):
        p = gf2_mul(p, m)
        k = (u & -u).bit_length() - 1
        d = p ^ (1 << (2 * u))
        assert d.bit_length() - 1 == 2 * u - (1 << k), u
        assert p.bit_length() - 1 == 2 * u
        # run of zeros after the leading coefficient
        z = 0
        i = 2 * u - 1
        while not (p >> i) & 1:
            z += 1
            i -= 1
        assert z == (1 << k) - 1, u
    report("C4 model: deg(m^u + x^(2u)) = 2u - 2^k, zero run = 2^k - 1", True, "u <= 512")
    recs_plus, recs_minus = [], []
    best_p = best_m = -1
    p3 = 1
    for u in range(1, 3001):
        p3 *= 3
        n = p3.bit_length()  # 2^(n-1) < 3^u < 2^n
        # positive detuning D = 2^n - 3^u
        D = (1 << n) - p3
        R = 0
        while R < n and (p3 >> (n - 1 - R)) & 1:
            R += 1
        if u == 1:
            # equality case: 3 = 11_2, D = 1 = 2^(n-R)
            assert (n, R, D) == (2, 2, 1)
        else:
            assert (1 << (n - R - 1)) < D < (1 << (n - R)), u
            assert R == n - D.bit_length()
        # negative detuning E = 3^u - 2^(n-1)
        E = p3 - (1 << (n - 1))
        Z = 0
        while n - 2 - Z >= 0 and not (p3 >> (n - 2 - Z)) & 1:
            Z += 1
        assert (1 << (n - 2 - Z)) <= E < (1 << (n - 1 - Z)), u
        assert Z == (n - 1) - E.bit_length()
        if R > best_p:
            best_p = R
            recs_plus.append((u, n, R))
        if Z > best_m:
            best_m = Z
            recs_minus.append((u, n - 1, Z))
    report("C4 integers: leading run of 3^u = floor(-log2|g|), both signs", True, "u <= 3000")
    print("   record leading runs of ones (u, n, R):", recs_plus)
    print("   record zero runs after the leading 1 (u, n, Z):", recs_minus)


# ---------- C6: common question ----------
def orbit_segment(x0: int, M: int, q: int, n: int):
    xs = [x0]
    for _ in range(n):
        x = xs[-1]
        xs.append((M * x + q) // 2 if x & 1 else x // 2)
    return xs


def c6_lemma_a() -> None:
    for _ in range(500):
        x0 = random.randrange(3, 1 << 80)
        n = random.randrange(5, 120)
        xs = orbit_segment(x0, 3, 1, n)
        odd_times = [i for i in range(n) if xs[i] & 1]
        u = len(odd_times)
        C = Fraction(1)
        rho = 0
        for j, p in enumerate(odd_times):
            term = 3 ** (u - 1 - j) * (1 << p)
            assert Fraction(term) == 3 ** (u - 1) * x0 * C / xs[p]
            rho += term
            C *= Fraction(3 * xs[p] + 1, 3 * xs[p])
        assert (1 << n) * xs[n] == 3**u * x0 + rho
    report("C6 Lemma A and the affine word formula", True, "500 random segments")


def necklaces(n: int):
    """Primitive binary necklaces of length n as least rotations (Lyndon words), via Duval."""
    w = [0]
    while w:
        if len(w) == n:
            yield tuple(w)
        m = len(w)
        while len(w) < n:
            w.append(w[len(w) - m])
        while w and w[-1] == 1:
            w.pop()
        if w:
            w[-1] = 1


def c6_rational() -> None:
    count = 0
    extremes = {}
    for n in range(2, 19):
        for w in necklaces(n):
            u = sum(w)
            if u == 0 or 3**u >= 1 << n:
                continue
            D = (1 << n) - 3**u
            best = None
            for s in range(n):
                v = w[s:] + w[:s]
                pos = [i for i in range(n) if v[i]]
                rho = sum(3 ** (u - 1 - j) * (1 << p) for j, p in enumerate(pos))
                if best is None or rho < best[0]:
                    best = (rho, v)
            rho, v = best
            assert v[0] == 1  # least state is odd
            g = Fraction(D, 1 << n)
            N = Fraction(3 * rho, 1 << n)
            a = Fraction(rho, D)
            assert 3 * a * g == N
            assert 1 - g <= N <= u, (v, N)
            # bit sandwich with R = number of leading ones of 3^u written with n digits
            R = n - D.bit_length()
            assert Fraction(1 << R) * N / 3 <= a < Fraction(1 << (R + 1)) * N / 3 or D == 1
            runs = sum(1 for i in range(n) if v[i] == 1 and v[i - 1] == 0)
            assert N < 3 * runs, (v, N, runs)
            key = (n, u)
            lo, hi = extremes.get(key, (N, N))
            extremes[key] = (min(lo, N), max(hi, N))
            count += 1
    report("C6 identity 3 a g = N, 1-g <= N <= u, N < 3 runs, bit sandwich", True, f"{count} primitive necklaces, n <= 18")
    for key in [(8, 5), (11, 6), (16, 10), (18, 11), (18, 9), (18, 1)]:
        lo, hi = extremes[key]
        print(f"   (n,u)={key}: min N = {float(lo):.4f}, max N = {float(hi):.4f}, u = {key[1]}")


def c6_controls() -> None:
    found = 0
    examples = []
    systems = [(3, q) for q in range(-99, 100, 2) if q % 3 != 0 and q != 1] + [(5, 1)]
    for M, q in systems:
        seen_min = set()
        for x0 in range(1, 10_001):
            x = x0
            path = {}
            ok = True
            for step in range(10_000):
                if x in path:
                    break
                if x <= 0 or x > 10**12:
                    ok = False
                    break
                path[x] = step
                x = (M * x + q) // 2 if x & 1 else x // 2
            else:
                ok = False
            if not ok:
                continue
            cyc = [y for y, s in path.items() if s >= path[x]]
            a = min(cyc)
            if a in seen_min:
                continue
            seen_min.add(a)
            i0 = cyc.index(a)
            cyc = cyc[i0:] + cyc[:i0]
            n = len(cyc)
            pos = [i for i in range(n) if cyc[i] & 1]
            u = len(pos)
            if u == 0:
                continue
            rho = sum(M ** (u - 1 - j) * (1 << p) for j, p in enumerate(pos))
            g = 1 - Fraction(M**u, 1 << n)
            N = Fraction(M * rho, 1 << n)
            assert M * a * g == q * N, (M, q, a)
            found += 1
            if (M, q) in [(3, -1), (5, 1), (3, 5), (3, 7)]:
                examples.append((M, q, a, n, u, round(float(N), 4), round(float(g), 6)))
    report("C6 controls: M a g = q N on every cycle found", True, f"{found} cycles in {len(systems)} maps")
    for ex in examples:
        print("   (M, q, least state, n, u, N, g) =", ex)


def c7() -> None:
    p3 = 1
    for u in range(1, 3001):
        p3 *= 3
        lhs = (p3 % (1 << u)) + (p3 >> u)
        n = p3.bit_length()
        R = 0
        while R < n and (p3 >> (n - 1 - R)) & 1:
            R += 1
        if u == 1:
            assert lhs == 2 and R == 2
        else:
            assert lhs < (1 << u), u
            assert R < u, u
    report("C7 Dickson-Pillai inequality and R(u) < u", True, "2 <= u <= 3000; equality at u = 1")


if __name__ == "__main__":
    c1_c2_c5()
    c3()
    c3b()
    c4()
    c6_lemma_a()
    c6_rational()
    c6_controls()
    c7()
    print(f"wall time {time.time() - T0:.1f} s")
