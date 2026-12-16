"""Independent exact checks of RIGEL1/01 (CY01) for the review VEGA1/02. Standard library only."""

import random
import time

random.seed(20261215)
T0 = time.time()


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def tlen(x: int) -> int:
    m = 0
    while x:
        x //= 3
        m += 1
    return m


def trits(x: int) -> list[int]:
    out = []
    while x:
        out.append(x % 3)
        x //= 3
    return out


def lead(x: int) -> int:
    return trits(x)[-1]


def orbit(x0: int, n: int) -> list[int]:
    xs = [x0]
    for _ in range(n):
        xs.append(T(xs[-1]))
    return xs


def ok(name: str, detail: str = "") -> None:
    print(f"{name}: PASS {detail}")


def v1() -> None:
    cnt = 0
    for x0 in range(1, 3000):
        xs = orbit(x0, 60)
        r = [0]
        for x in xs[:-1]:
            r.append(r[-1] + (x & 1))
        for t in range(61):
            for i in range(t + 1):
                k, a = t - i, r[t] - r[i]
                assert xs[t] // 3**a == xs[i] >> k  # (4)
                if xs[i] & 1 and t > i:
                    assert xs[t] // 3 ** (a - 1) == (3 * xs[i] + 1) >> k  # (6)
                cnt += 1
            # (11)
            tot = 3 ** r[t] * (x0 >> t)
            par = (x0 >> t) & 1
            for i in range(t):
                if xs[i] & 1:
                    k = t - i
                    a = xs[i] % (1 << k)
                    d = (3 * a + 1) >> k
                    assert 0 <= d <= 2
                    tot += 3 ** (r[t] - 1 - r[i]) * d
                    par ^= d & 1
            assert tot == xs[t] and par == xs[t] & 1
    ok("V1 (4), (6), (11)", f"{cnt} triples (x0, i, t)")


def v2() -> None:
    for x0 in range(1, 3000):
        xs = orbit(x0, 40)
        for n in range(1, 41):
            u = sum(x & 1 for x in xs[:n])
            y = xs[n]
            A, B = x0 % (1 << n), y % 3**u
            assert x0 >> n == y // 3**u
            assert orbit(A, n)[n] == B
            rho = sum((1 << i) * 3 ** (u - 1 - sum(z & 1 for z in xs[:i])) for i in range(n) if xs[i] & 1)
            assert (1 << n) * y == 3**u * x0 + rho
            assert rho == (1 << n) * B - 3**u * A
            D = (1 << n) - 3**u
            assert x0 - y == A - B + D * (x0 >> n)
            assert D * x0 - rho == (1 << n) * (x0 - y)
    ok("V2 (7) with B = T^n(A)", "x0 < 3000, n <= 40")


def v3_v4() -> None:
    starts = list(range(1, 20000)) + [random.randrange(1, 1 << 100) for _ in range(300)]
    blocks = 0
    for x0 in starts:
        L0 = x0.bit_length()
        N = L0 + 400
        xs = orbit(x0, N)
        # (10) first line and (13)
        for t in range(400):
            p, ell = xs[t] & 1, 1 if lead(xs[t]) == 1 else 0
            assert tlen(xs[t + 1]) - tlen(xs[t]) == p - ell
            ones_below = sum(1 for d in trits(xs[t])[:-1] if d == 1)
            assert (p != ell) == (ones_below % 2 == 1)
        # (9)
        code = {}
        r = 0
        for i in range(N):
            if xs[i] & 1:
                kap = xs[i + 1].bit_length() - xs[i].bit_length()
                H = i + xs[i].bit_length()
                Hn = i + 1 + xs[i + 1].bit_length()
                assert Hn - H == 1 + kap
                seq = [2, 1] if kap else [1]
                for off, tr in enumerate(seq):
                    code[H + off] = (tr, r)
                blocks += 1
                r += 1
        rt = 0
        for t in range(N):
            if L0 <= t < L0 + 400:
                assert t in code, (x0, t)
                tr, ri = code[t]
                assert lead(xs[t]) == tr, (x0, t)
                assert tlen(xs[t]) == rt - ri, (x0, t)
            rt += xs[t] & 1
    ok("V3 (9) with M_t = r_t - r_i; V4 (10) first line, (13)", f"{len(starts)} orbits, {blocks} blocks")


def v5() -> None:
    cnt = 0
    for x in range(1, 2000, 2):
        L = x.bit_length()
        succ = (3 * x + 1) // 2
        for k in range(1, L + 2):
            a = x % (1 << k)
            d = (3 * a + 1) >> k
            b = (x >> (k - 1)) & 1
            c = d - b
            assert c in (0, 1)
            delta = 1 - 2 * c
            alt = succ + delta * (1 << (k - 1))
            assert alt >= 0
            u, v = succ, alt
            odd = 0
            for _ in range(k - 1):  # times i+1 .. i+k-1
                assert (u & 1) == (v & 1)
                odd += u & 1
                u, v = T(u), T(v)
            assert v - u == delta * 3**odd  # (12): r_t - 1 - r_i = odd
            tu, tv = trits(u), trits(v)
            m = max(len(tu), len(tv), odd + 1)
            tu += [0] * (m - len(tu))
            tv += [0] * (m - len(tv))
            diff = [j for j in range(m) if tu[j] != tv[j]]
            assert diff == [odd] and tu[odd] == d and tv[odd] == b + 1 - c, (x, k)
            cnt += 1
    ok("V5 (12) carry flip: common branches, difference, single trit", f"{cnt} (x, k)")


def v6() -> None:
    rows = []
    for M in range(1, 14):
        B = 3 ** (M - 1)
        lo, hi = B, 3 * B
        best = 0
        memo = {}
        for x in range(lo, hi):
            # iterative walk with memo; in-band path length in steps
            path = []
            y = x
            seen = set()
            while lo <= y < hi and y not in memo and y not in seen:
                seen.add(y)
                path.append(y)
                y = T(y)
            if lo <= y < hi and y in memo:
                base = memo[y] + 1
            elif y in seen:
                # repeated state: distinct-source stretch ends before the repeat
                idx = path.index(y)
                cyc = len(path) - idx
                for j, z in enumerate(path[idx:]):
                    memo[z] = cyc - 1  # at most cyc - 1 steps among distinct states
                path = path[:idx]
                base = cyc
            else:
                base = 0  # y left the band: the step into y is not in the stretch
            for j, z in enumerate(reversed(path)):
                memo[z] = base + j if base or j else 0
            best = max(best, memo[x])
        bound = 2 * ((2 * B - 1).bit_length())
        assert best <= bound, (M, best, bound)
        rows.append((M, best, bound))
    ok("V6 (14) exhaustive in-band stretches", "M <= 13")
    print("   (M, longest stretch w, bound 2*ceil(log2(2B))):", rows)


def v7() -> None:
    ALPHA = 1.584962
    cnt = 0
    worst = None
    for x0 in range(3, 5000):
        xs = [x0]
        h = 0
        mstar = x0
        M0 = tlen(x0)
        for n in range(1, 301):
            x = xs[-1]
            y = T(x)
            if y <= 2:
                break
            h += abs(tlen(y) - tlen(x))
            xs.append(y)
            mstar = min(mstar, y)
            d = abs(tlen(y) - M0)
            rhs = h + (h + 1) * (2 * (mstar.bit_length() - 1) + 4) + 2 * ALPHA * ((h + d) ** 2 / 4 + h)
            assert n <= rhs, (x0, n, h, d, mstar)
            ratio = n / rhs
            if worst is None or ratio > worst[0]:
                worst = (ratio, x0, n, h, d, mstar)
            cnt += 1
    ok("V7 (15) with lower bounds for log2 m* and alpha", f"{cnt} segments; largest n/rhs = {worst[0]:.3f} at (x0, n, h, d, m*) = {worst[1:]}")


def v8() -> None:
    lst = [242, 121, 182, 91, 137, 206, 103, 155, 233, 350, 175, 263, 395, 593, 890, 445, 668, 334, 167, 251, 377, 566, 283, 425, 638, 319, 479, 719, 1079, 1619, 2429, 3644, 1822, 911, 1367, 2051, 3077, 4616, 2308, 1154, 577, 866, 433, 650, 325, 488, 244]
    xs = orbit(242, 46)
    assert xs == lst
    assert sum(x & 1 for x in xs[:46]) == 29
    assert sum(1 for x in xs[:46] if lead(x) == 1) == 28
    assert 3**29 < 2**46 < 3**30
    assert orbit(27, 8) == [27, 41, 62, 31, 47, 71, 107, 161, 242] and (27).bit_length() == 5
    big = orbit(27 * 2**65, 119)
    assert big[65] == 27 and big[73] == 242 and big[119] == 244
    assert sum(1 for x in big[:46] if lead(x) == 1) == 30
    assert sum(1 for x in big[73:119] if lead(x) == 1) == 28
    p = orbit(23, 9)
    assert p[:6] == [23, 35, 53, 80, 40, 20] and p[5:] == [20, 10, 5, 8, 4]
    H = [i + p[i].bit_length() for i in range(6)]
    assert [H[0], H[1], H[2]] == [5, 7, 8] and H[5] == 10
    assert [p[i + 1].bit_length() - p[i].bit_length() for i in range(3)] == [1, 0, 1]
    assert [trits(x)[::-1] for x in p[5:]] == [[2, 0, 2], [1, 0, 1], [1, 2], [2, 2], [1, 1]]
    assert orbit(55, 5)[5] == 47 and trits(47)[::-1] == [1, 2, 0, 2]
    ok("V8 worked examples", "242, 27, 27*2^65, 23, 55")


if __name__ == "__main__":
    v1()
    v2()
    v3_v4()
    v5()
    v6()
    v7()
    v8()
    print(f"wall time {time.time() - T0:.1f} s")
