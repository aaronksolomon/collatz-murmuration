"""CHALK1, VR01, item 6: definition check, floor map, tables against the exact baselines."""
import re
import sys
from fractions import Fraction
from math import log, sqrt

def word(n: int) -> list[int]:
    x, d = Fraction(1), []
    for _ in range(n):
        x *= Fraction(3, 2); d.append(int(x)); x -= int(x)
    return d

W = word(420)
C = [1]
for i in range(1, 300):
    C.append(1 + sum(W[j - 1] * C[i - j] for j in range(1, i + 1)))
F = [0, 1]
while len(F) < 400: F.append(F[-1] + F[-2])

def fail_index(n: int, mode: int) -> int:
    """Index of the parity that completes the first failure, straight from the definition."""
    e, i, prev = [], 0, None
    while True:
        b = n & 1
        e.append(b)
        if mode == 9:
            for s in range(i + 1):
                if sum(Fraction(2, 3) ** j * x for j, x in enumerate(e[s:]) if x) >= Fraction(3, 2): return i
        elif prev is not None and prev == b == (1 if mode == 3 else 0): return i
        prev, n, i = b, n + (n + 1) // 2, i + 1

OWN = {}

def load(path):
    al, last = {}, {}
    for ln in open(path):
        m = re.match(r"beta (\d+) (?:last (\d+)|never_fail_420 (\d+)).*?(?:own_digits_passed (\d+))? alive ?(.*)", ln)
        if m: al[int(m[1])] = [int(x) for x in m[5].split()]; last[int(m[1])] = int(m[2] or m[3]); OWN[int(m[1])] = int(m[4] or 0)
    return al, last

def table(path, w, name, ts, lo=12):
    al, last = load(path); B = max(al)
    def cnt(t): return sum(al[b][t] for b in range(lo, B + 1) if t < len(al[b]))
    def null(t): return sum(Fraction(w(b + t + 1)) * Fraction(2) ** (-t - 2) for b in range(lo, B + 1))
    print(name, "B", B);
    for t in ts: print("  t", t, "alive", cnt(t), "ratio %.5f" % float(cnt(t) / null(t)))
    xs = [t for t in range(31) if cnt(t)]; ys = [log(cnt(t)) for t in xs]; mx, my = sum(xs) / len(xs), sum(ys) / len(xs)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    print("  fitted rate t=0..30, least squares on log: %.6f; end to end: %.6f; max |ratio-1|, t<=30: %.2e" % (2.718281828459045 ** slope, (cnt(xs[-1]) / cnt(0)) ** (1 / xs[-1]), max(abs(float(cnt(t) / null(t)) - 1) for t in xs)))
    return al, last

if __name__ == "__main__":
    print("C_n", C[:13], "expansion", "".join(map(str, W[:20])))
    for mode, f in ((3, "out/run5_res3.txt"), (0, "out/run5_res0.txt"), (9, "out/run5_exact.txt")):
        al, _ = load(f); N = 10 if mode == 9 else 13; mine = {}
        for n in range(1, 1 << N):
            b = n.bit_length()
            for t in range(max(0, fail_index(n, mode) - b)): mine[b, t] = mine.get((b, t), 0) + 1
        print("mode", mode, "from the definition, starts < 2^%d:" % N, all(al[b] == [mine[b, t] for t in range(len(al[b]))] for b in range(1, N + 1)) and sum(mine.values()) == sum(sum(al[b]) for b in range(1, N + 1)))
    T = (0, 5, 10, 20, 30, 40, 50, 60)
    a3, r3 = table("out/run5_res3.txt", lambda d: F[d + 2], "residue 3 mod 4", T)
    a0, r0 = table("out/run5_res0.txt", lambda d: F[d + 2], "class 0 mod 4", T)
    a9, r9 = table("out/run5_exact.txt", lambda d: C[d], "exact test", T)
    for nm, r, bs in (("3 mod 4", r3, (16, 24, 32, 40, 44, 46)), ("0 mod 4", r0, (16, 24, 32, 40, 44)), ("exact", r9, (16, 24, 32, 40, 44, 46, 52))):
        print("records (failing index)", nm, [(b, r[b] + 1) for b in bs if b in r], "mean ratio beta>=30: %.3f" % (sum((r[b] + 1) / b for b in r if b >= 30) / max(1, sum(b >= 30 for b in r))), "overall", max(r.values()) + 1)
    # floor map: fails at n_i = 3 mod 4, i.e. parity pair 1,0
    alive, d, best = [(0, 0)], 0, {}
    counts = []
    while d < 40:
        new = []
        for r, v in alive:
            for b in (0, 1):
                m, x = r + (b << d), v + b * 3 ** d
                new.append((m, x))
        keep = []
        for m, x in new:                       # test pair needs the parity word: recompute from the start
            n, ok = m, True
            for i in range(d):
                if n % 4 == 3 and i + 1 <= d: ok = False; break
                n = 3 * n // 2
            if ok: keep.append((m, 3 * x // 2))
        for m, _ in keep:
            if m > 1 and m.bit_length() == d + 1:
                n, i = m, 0
                while n % 4 != 3: n, i = 3 * n // 2, i + 1
                best[d + 1] = max(best.get(d + 1, 0), i)
        alive, d = keep, d + 1
        counts.append(len(alive))
    print("floor map residues alive", counts[:12], "... ==d+1:", counts == [i + 2 for i in range(40)], "records: largest first index i with n_i = 3 mod 4 (failure completes at i+1)", [(b, best.get(b)) for b in (16, 24, 32, 40)])
    al, nv = load("out/run5_carryfree.txt")
    B = max(al)
    for t in (0, 2, 5, 10, 20): print("carry-free t", t, "ratio %.4f" % float(sum(al[b][t] for b in range(12, B + 1)) / sum(Fraction(F[b + t + 3]) * Fraction(2) ** (-t - 2) for b in range(12, B + 1))))
    print("carry-free never fail within 420:", [(b, nv[b], "share of those passing own digits %.4f" % (nv[b] / OWN[b]), "of those alive at t=0 %.4f" % (nv[b] / al[b][0])) for b in (12, 24, 34) if b in nv])
