"""Native chains of a level, from the definitions in VEGA1/04 (header of s.0, s.2.1). CHALK1, VR01.

Level I=[N,2N), N=2^(l-1). A block from x takes (M*x+c)/2^e with e=E+[M*x+c >= 2^(E+1)*N], E=floor(log2 M);
it is native when the division is exact. C(l,m) = number of starts with m successive native blocks.
A piece is an integer interval on which the first m exponents are fixed; the starts in it are one class mod 2^s.
"""
import sys
from collections import Counter
from fractions import Fraction
from math import exp, log, sqrt
from multiprocessing import Pool
import random


def ceil_log(m: int, n: int) -> int:
    h, p = 0, 1
    while p < n:
        p *= m
        h += 1
    return h


def block(x: int, n: int, m: int, c: int) -> int | None:
    e0 = m.bit_length() - 1
    v = m * x + c
    e = e0 + (v >= (n << (e0 + 1)))
    return v >> e if v & ((1 << e) - 1) == 0 else None


def chain(x: int, n: int, m: int, c: int) -> tuple[int, int]:
    """(number of native blocks from x, end state); a repeated state stops the count at -1."""
    w, seen = 0, {x}
    while (y := block(x, n, m, c)) is not None:
        if not n <= y < 2 * n:
            raise ValueError((x, y, n))
        w, x = w + 1, y
        if x in seen:
            return -1, x
        seen.add(x)
    return w, x


def pieces(l: int, m: int, c: int, keep_from: int):
    """Yields (depth, number of starts, number of all pieces, [(lo,hi,first,step)]) until no start is left."""
    n, e0 = 1 << (l - 1), m.bit_length() - 1
    top = (n << (e0 + 1)) - c                 # exponent e0+1 iff M*y >= top
    cur = [(n, 2 * n - 1, 0, 0, 0)]           # lo, hi, s, A, value y at x=A
    p, depth = 1, 0
    while cur and depth < 4 * l:
        nxt = []
        p1 = p * m
        for lo, hi, s, a, y in cur:
            cut = a + -((((m * y - top) << s)) // p1)     # least integer x with M*y(x) >= top
            for e, u, v in ((e0, lo, min(hi, cut - 1)), (e0 + 1, max(lo, cut), hi)):
                if u > v:
                    continue
                mask = (1 << e) - 1
                t, z = 0, m * y + c
                while z & mask:
                    t += 1
                    z += p1
                a1, s1 = a + (t << s), s + e
                f = u + ((a1 - u) & ((1 << s1) - 1))
                if f <= v:
                    nxt.append((u, v, s1, a1, z >> e))
        cur, p, depth = nxt, p1, depth + 1
        cnt, rows = 0, []
        for lo, hi, s, a, _ in cur:
            f = lo + ((a - lo) & ((1 << s) - 1))
            cnt += ((hi - f) >> s) + 1
            if depth >= keep_from:
                rows.append((lo, hi, f, 1 << s))
        if cnt:
            yield depth, cnt, rows


def job(arg):
    l, m, c, detail = arg
    n = 1 << (l - 1)
    h = ceil_log(m, n)
    counts, pos, starts, w = {}, [], [], 0
    for d, cnt, rows in pieces(l, m, c, h - 3 if detail else 10**9):
        w = d
        if d >= h - 3:
            counts[d - h] = cnt
        if detail and d == h - 3:
            starts = [x for lo, hi, f, st in rows for x in range(f, hi + 1, st)]
        if detail and d >= h:
            pos += [(x - lo) / (hi - lo + 1) for lo, hi, f, st in rows for x in range(f, hi + 1, st)]
    follow = []
    if detail and l <= 300:
        rng = random.Random(1000 * l + 7)
        for x in starts:
            pred = False
            for e in (1, 2):
                q, r = divmod((x << e) - 1, 3)
                if r == 0 and n <= q < 2 * n and block(q, n, 3, 1) == x:
                    pred = True
            if pred:
                continue
            _, y = chain(x, n, 3, 1)
            even = y % 2 == 0
            z = y if even else 3 * y + 1
            z >>= (z & -z).bit_length() - 1
            b = z.bit_length()
            m2 = chain(z, 1 << (b - 1), 3, 1)[0]
            fresh = []
            for _ in range(20):
                g = z if b <= 20 else ((z >> (b - 20)) << (b - 20)) | rng.getrandbits(b - 20) | 1
                fresh.append(chain(g, 1 << (b - 1), 3, 1)[0])
            follow.append((even, m2, fresh))
    return l, h, w, counts, pos, follow


def brute(l: int, m: int, c: int) -> list[int]:
    n = 1 << (l - 1)
    cnt: Counter[int] = Counter()
    for x in range(n, 2 * n):
        w, _ = chain(x, n, m, c)
        cnt[w] += 1
    if cnt[-1]:
        return []
    return [sum(v for k, v in cnt.items() if k >= d) for d in range(1, max(cnt) + 1)]


def p_model(j: int, m: int = 3, f: float | None = None) -> float:
    f = 1 - 1 / m if f is None else f         # f = share of starts that begin a maximal chain
    k = 20000
    return sum(1 - exp(-f * m ** (-(i + .5) / k - j)) for i in range(k)) / k


def report(name, res, m, model=True, f=None):
    d = [w - h for _, h, w, *_ in res]
    k = len(d)
    obs = [sum(x <= -2 for x in d), d.count(-1), d.count(0), d.count(1), sum(x >= 2 for x in d)]
    p = [p_model(j, m, f) for j in (-1, 0, 1, 2)]
    ex = [k * q for q in (1 - p[0], p[0] - p[1], p[1] - p[2], p[2] - p[3], p[3])]
    x2 = sum((o - e) ** 2 / e for o, e in zip(obs, ex))
    print(f"{name}: levels {k} min {min(d)} max {max(d)} mean {sum(d)/k:.4f} obs {obs} model {[round(e,1) for e in ex]} "
          f"chi2 {x2:.3f} tail {exp(-x2/2)*(1+x2/2):.4f} hist {sorted(Counter(d).items())}", flush=True)
    return d


def main() -> None:
    print("BRUTE", flush=True)
    for m, c in ((3, 1), (3, -1), (3, 5), (3, 7), (5, 1)):
        good = []
        for l in range(4, 19 if (m, c) == (3, 1) else 15):
            b = brute(l, m, c)
            q = [cnt for d, cnt, _ in pieces(l, m, c, 10**9)]
            good.append(b == q if b else "cycle")
        print((m, c), good, flush=True)
    print("MODEL p_-3..4", [round(p_model(j), 4) for j in range(-3, 5)],
          "mean", round(sum(p_model(j) for j in range(0, 30)) - sum(1 - p_model(j) for j in range(-30, 0)) - 1, 4), flush=True)
    with Pool(2) as pool:
        a = pool.map(job, [(l, 3, 1, True) for l in range(30, 401)], chunksize=4)
        report("3x+1 30-400 corrected", a, 3)
        report("3x+1 30-400 first model", a, 3, f=1.0)
        print("starts h-3..h+3", [sum(r[3].get(j, 0) for r in a) for j in range(-3, 5)],
              "sum N/3^m", [round(sum(float(Fraction(2 ** (r[0] - 1)) / Fraction(3) ** (r[1] + j)) for r in a), 2) for j in range(-3, 4)])
        ps = sorted(x for r in a for x in r[4])
        k = len(ps)
        ks = max(max((i + 1) / k - x, x - i / k) for i, x in enumerate(ps))
        print("position: points", k, "KS distance", round(ks, 4), "sqrt(n)D", round(ks * sqrt(k), 3))
        fo = [t for r in a for t in r[5]]
        act, fr = [t[1] for t in fo], [v for t in fo for v in t[2]]
        for nm, s in (("actual", act), ("fresh", fr)):
            print(nm, len(s), [round(sum(v >= j for v in s) / len(s), 4) for j in (1, 2, 3)],
                  "mean", round(sum(s) / len(s), 4), "max", max(s))
        print("even end", round(sum(t[0] for t in fo) / len(fo), 4), flush=True)
        report("3x+1 30-200", [r for r in a if r[0] <= 200], 3)
        for m, c in ((3, -1), (3, 5), (3, 7), (5, 1)):
            report(f"{m}x{c:+d} 30-200", pool.map(job, [(l, m, c, False) for l in range(30, 201)], chunksize=4), m)
        for lo, hi in ((401, 700), (701, 1000), (1001, 1200)):
            r = pool.map(job, [(l, 3, 1, False) for l in range(lo, hi + 1)], chunksize=2)
            report(f"3x+1 {lo}-{hi}", r, 3)
            bad = [l for l, h, w, *_ in r if not h - 3 - log(log(l)) / log(3) <= w <= h + 2 + 2 * log(l) / log(3)]
            print("outside window of Conjecture B:", bad, flush=True)


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
