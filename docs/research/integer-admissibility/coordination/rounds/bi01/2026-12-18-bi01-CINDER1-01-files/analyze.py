"""analyze.py -- BI01 CINDER1/01.  Reads the raw outputs of runs R1 to R5 and prints the tables used in the work file.

No new computation on the integers beyond exact counting formulas (digit dynamic programming for
the ternary marginal, word counts of the 3/2-shift).  Usage: python3 analyze.py WORKDIR SECTION
"""
import math
import sys
from collections import defaultdict
from fractions import Fraction

import numpy as np
from scipy import stats

W = sys.argv[1]
SEC = sys.argv[2]
STEWARD = [3, 4, 4, 4, 5, 4, 5, 6, 6, 6, 7, 5, 5, 6, 7, 7, 7, 8, 7, 7, 9, 8, 9, 8, 7, 9, 9, 10, 11, 10]


def tern_count_below(x: int, lmax: int) -> list[int]:
    """c[j] = number of 0 <= N < x with exactly j nonzero ternary digits."""
    digs = []
    t = x
    while t:
        digs.append(t % 3)
        t //= 3
    c = [0] * (lmax + 2)
    used = 0
    for pos in range(len(digs) - 1, -1, -1):
        d = digs[pos]
        for smaller in range(d):
            u = used + (1 if smaller else 0)
            for j in range(pos + 1):          # j nonzero digits among the pos free positions
                c[u + j] += math.comb(pos, j) * 2**j
        used += 1 if d else 0
    return c


def model_min(k: int) -> tuple[int, float]:
    """Independence model: least m with predicted #{N in [2^k,2^(k+1)): s2+s3 <= m} >= 1, and that count."""
    lmax = 45
    hi, lo = tern_count_below(2 ** (k + 1), lmax), tern_count_below(2**k, lmax)
    b = [hi[j] - lo[j] for j in range(lmax + 1)]
    a = [0] + [math.comb(k, i - 1) for i in range(1, k + 2)]
    cum = Fraction(0)
    for m in range(2, 80):
        for i in range(1, min(m, k + 1) + 1):
            j = m - i
            if 0 <= j <= lmax:
                cum += Fraction(a[i] * b[j], 2**k)
        if cum >= 1:
            return m, float(cum)
    return -1, 0.0


def sec_joint() -> None:
    mins, hist = {}, defaultdict(dict)
    extra = {}
    for line in open(f"{W}/joint35.txt"):
        p = line.split()
        if p[0] == "K":
            k = int(p[1])
            mins[k] = (int(p[3]), int(p[5]), int(p[7]))
            extra[k] = dict(min24=int(p[9]), min25=int(p[13]), c25=int(p[15]), minD=int(p[19]), cD=int(p[21]), aD=int(p[23]), minDU=int(p[25]), cDU=int(p[27]), aDU=int(p[29]))
        else:
            hist[int(p[1])][(int(p[2]), int(p[3]))] = int(p[4])
    got = [mins[k][0] for k in range(4, 34)]
    print("steward line 1 reproduced for 4<=k<=33:", got == STEWARD)
    print("k min23 count argmin | min24 min25 | minD(all) minD(odd mult of 3) | corr(s2,s3) | tail ratio actual/independent at min, min+1, min+2, min+4")
    for k in sorted(mins):
        h = hist[k]
        tot = sum(h.values())
        assert tot == 2**k
        a, b = defaultdict(int), defaultdict(int)
        for (i, j), c in h.items():
            a[i] += c
            b[j] += c
        m2 = sum(i * c for i, c in a.items()) / tot
        m3 = sum(j * c for j, c in b.items()) / tot
        v2 = sum((i - m2) ** 2 * c for i, c in a.items()) / tot
        v3 = sum((j - m3) ** 2 * c for j, c in b.items()) / tot
        cov = sum((i - m2) * (j - m3) * c for (i, j), c in h.items()) / tot
        mn = mins[k][0]
        ratios = []
        for m in (mn, mn + 1, mn + 2, mn + 4):
            act = sum(c for (i, j), c in h.items() if i + j <= m)
            pred = sum(a[i] * b[j] for i in a for j in b if i + j <= m) / tot
            ratios.append(f"{act}/{pred:.2f}={act / pred:.2f}")
        e = extra[k]
        print(k, mn, mins[k][1], mins[k][2], "|", e["min24"], e["min25"], "|", e["minD"], e["minDU"], "|", f"{cov / math.sqrt(v2 * v3):+.5f}", "|", " ".join(ratios))


def sec_sparse() -> None:
    print("k min count argmin s2 s3 | model_min model_count_at_model_min | min/(k+1) | diff")
    diffs = []
    for line in open(f"{W}/sparse62.txt"):
        p = line.split()
        k, mn, cnt, arg, s2, s3 = int(p[1]), int(p[3]), int(p[5]), int(p[7]), int(p[9]), int(p[11])
        mm, mc = model_min(k)
        diffs.append(mn - mm)
        print(k, mn, cnt, arg, s2, s3, "|", mm, f"{mc:.2f}", "|", f"{mn / (k + 1):.3f}", "|", mn - mm)
    d = np.array(diffs)
    print("actual minus model: values", sorted(set(diffs)), "mean", d.mean().round(3), "counts", {v: int((d == v).sum()) for v in sorted(set(diffs))})


def sec_powers() -> None:
    data = np.loadtxt(f"{W}/powers100000.txt", comments="#")
    k = data[:, 0]

    def zbin(c0):
        length, ones = data[:, c0], data[:, c0 + 1]
        return (ones - 2 - (length - 2) / 2) / np.sqrt((length - 2) / 4)     # top and bottom bits are 1

    sel = (k >= 50) & (k <= 5000)
    share = data[:, 2] / data[:, 1]
    i = np.argmin(np.where(sel, share, 9))
    print(f"steward line 2: least share of ones of 3^k for 50<=k<=5000 is {share[i]:.4f} at k={int(k[i])}; below 0.41: {int((share[sel] < 0.41).sum())}")
    big = k >= 50
    for name, c0 in (("A 3^k base 2", 1), ("C 5^k base 2", 6), ("R N0*3^k base 2", 11)):
        z = zbin(c0)[big]
        ks = stats.kstest(z, "norm")
        ac = [np.corrcoef(z[:-l], z[l:])[0, 1] for l in (1, 2, 3)]
        r1, r0, length = data[big, c0 + 3], data[big, c0 + 4], data[big, c0]
        print(f"{name}: z mean {z.mean():+.4f} sd {z.std():.4f} min {z.min():.2f} max {z.max():.2f} (iid normal extreme {math.sqrt(2 * math.log(len(z))):.2f}) KS p {ks.pvalue:.3f} lag1-3 autocorr {ac[0]:+.4f} {ac[1]:+.4f} {ac[2]:+.4f}")
        print(f"    longest run of ones minus log2(len): mean {np.mean(r1 - np.log2(length)):+.3f}; of zeros: {np.mean(r0 - np.log2(length)):+.3f}; record run1 {int(r1.max())} at k={int(k[big][np.argmax(r1)])}, record run0 {int(r0.max())} at k={int(k[big][np.argmax(r0)])}; log2(total bits) {math.log2(length.sum()):.1f}")
        ch = data[big, c0 + 2]
        zc = (ch - (length - 1) / 2) / np.sqrt((length - 1) / 4)
        print(f"    adjacent changes: z mean {zc.mean():+.4f} sd {zc.std():.4f} min {zc.min():.2f}")
    xl, xo = data[big, 16], data[big, 17]
    print(f"X m^k base x: share of ones: median {np.median(xo / xl):.4f}, min {np.min(xo / xl):.6f} (3 ones at powers of two), max {np.max(xo / xl):.4f}; sum of ones over k<=1e5 / sum of lengths {xo.sum() / xl.sum():.4f}")
    tl, n1, n2 = data[big, 21], data[big, 22], data[big, 23]
    nz = n1 + n2
    z = (nz - 1 - (tl - 1) * 2 / 3) / np.sqrt((tl - 1) * 2 / 9)         # top digit nonzero
    ks = stats.kstest(z, "norm")
    ac = [np.corrcoef(z[:-l], z[l:])[0, 1] for l in (1, 2, 3)]
    print(f"B 2^k base 3: nonzero share min {np.min(nz / tl):.4f}; z mean {z.mean():+.4f} sd {z.std():.4f} min {z.min():.2f} max {z.max():.2f} KS p {ks.pvalue:.3f} lag1-3 {ac[0]:+.4f} {ac[1]:+.4f} {ac[2]:+.4f}")
    z2 = (n2 - tl / 3) / np.sqrt(tl * 2 / 9)
    print(f"    digit 2: z mean {z2.mean():+.4f} sd {z2.std():.4f} min {z2.min():.2f}; least count of 2s for k>=50: {int(n2.min())}")
    low2 = data[:, 28]
    print("    k<=1e5 with no digit 2:", [int(v) for v in k[low2 < 0]], "; max lowest-2 position", int(low2.max()), "at k =", int(k[np.argmax(low2)]))
    for name, col in (("run0", 25), ("run1", 26), ("run2", 27)):
        r = data[big, col]
        print(f"    longest {name} minus log3(len): mean {np.mean(r - np.log(tl) / np.log(3)):+.3f} record {int(r.max())} at k={int(k[big][np.argmax(r)])}")


def beta_shift_counts(n: int) -> list[int]:
    """Number of words of length 0..n that are not certified failures of Mahler's exact test."""
    d, r = [], Fraction(1)
    for _ in range(n):
        r *= Fraction(3, 2)
        e = int(r)          # floor
        d.append(e)
        r -= e
    cnt = [1]
    for m in range(1, n + 1):
        cnt.append(1 + sum(d[i - 1] * cnt[m - i] for i in range(1, m + 1)))
    return cnt


def sec_orbit(fname: str, kind: str) -> None:
    alive, hist, rec = {}, defaultdict(dict), {}
    head = ""
    for line in open(f"{W}/{fname}"):
        p = line.split()
        if p[0] == "#":
            head = line.strip()
        elif p[0] == "ALIVE":
            alive[int(p[1])] = int(p[2])
        elif p[0] == "REC":
            rec[int(p[1])] = (int(p[2]), int(p[3]))
        elif p[0] == "H":
            hist[int(p[1])][int(p[2])] = int(p[3])
    B = max(alive)
    smax = 421
    if kind == "fib":
        f = [0, 1]
        while len(f) < 520:
            f.append(f[-1] + f[-2])
        words = [f[d + 2] for d in range(500)]
    elif kind == "lin":
        words = [d + 1 for d in range(500)]
    else:
        words = beta_shift_counts(480)
    ok = all(alive[d] == words[d] for d in alive)
    print(head, "| exact baseline matches word counts for every depth 0..%d: %s" % (B, ok))
    print("growth rate of word counts at depth 400:", round(words[400] / words[399], 6))
    capped = sum(h.get(smax, 0) for h in hist.values())
    print("starts not failed by index 420:", capped)
    # pooled survival beyond own bit length
    print("t = L - beta | actual #starts (all beta in range) with sigma > L | null | ratio | z")
    lo_b = 12
    for t in list(range(-1, 31)) + [35, 40, 50, 60, 70, 80]:
        act, nul = 0, 0.0
        for b in range(lo_b, B + 1):
            L = b + t
            act += sum(c for s, c in hist[b].items() if s > L)
            nul += words[L + 1] * 2.0 ** (b - 1 - (L + 1))
        if nul > 0.05 or act:
            print(t, act, f"{nul:.2f}", f"{act / nul:.4f}" if nul else "-", f"{(act - nul) / math.sqrt(nul):+.2f}" if nul else "-")
    print("beta | record sigma | smallest record start | record/beta | starts recorded")
    for b in sorted(rec):
        if b >= 8 and hist[b]:
            print(b, rec[b][0], rec[b][1], f"{rec[b][0] / b:.3f}", sum(hist[b].values()))


def sec_erdos() -> None:
    alive, hist, rec = {}, defaultdict(dict), {}
    for line in open(f"{W}/erdos31.txt"):
        p = line.split()
        if p[0] == "ALIVE":
            alive[int(p[1])] = int(p[2])
        elif p[0] == "REC":
            rec[int(p[1])] = (int(p[2]), int(p[3]))
        elif p[0] == "H":
            hist[int(p[1])][int(p[2])] = int(p[3])
    D = max(alive)
    print("exact baseline alive(j) = 2^(j-1) for j = 1..%d:" % D, all(alive[j] == 2 ** (j - 1) for j in alive))
    print("t = L - c | actual #k (classes 6..%d) with f >= L | null | ratio | z" % D)
    for t in list(range(0, 41)) + [45, 50, 55, 60, 65, 70]:
        act, nul = 0, 0.0
        for c in range(6, D + 1):
            L = c + t
            act += sum(n for f, n in hist[c].items() if f >= L)
            nul += 4 * 3.0 ** (c - 2) * 0.5 * (2 / 3) ** (L - 1)
        print(t, act, f"{nul:.2f}", f"{act / nul:.4f}", f"{(act - nul) / math.sqrt(nul):+.2f}")
    print("class c | record f | smallest k | f/c | k recorded")
    for c in sorted(rec):
        if hist[c]:
            print(c, rec[c][0], rec[c][1], f"{rec[c][0] / c:.3f}", sum(hist[c].values()))


def sec_joins() -> None:
    names = ["D2(U)", "D3(U)", "D2(U2)", "D3(U2)", "D2(U2*)", "D3(U2*)"]
    H, M, fb = defaultdict(dict), {}, {}
    for line in open(f"{W}/joins30_33.txt"):
        p = line.split()
        if p[0] == "K":
            fb[int(p[1])] = int(p[3])
        elif p[0] == "H":
            H[int(p[1])][(int(p[2]), int(p[3]))] = (int(p[4]), int(p[5]))
        elif p[0] == "M":
            M[(int(p[1]), int(p[2]), int(p[3]))] = [float(v) for v in p[4:]]
    print("fallback controls (class too small to draw from):", fb)
    for key in sorted(M):
        k, e, r = key
        if k != max(fb) or e > 3 or r > 3:
            continue
        v = M[key]
        n = v[0]
        s1 = np.array(v[1:7])
        s2 = np.zeros((6, 6))
        idx = 7
        for i in range(6):
            for j in range(i, 6):
                s2[i, j] = s2[j, i] = v[idx]
                idx += 1
        mean = s1 / n
        cov = s2 / n - np.outer(mean, mean)
        sd = np.sqrt(np.diag(cov))
        cor = cov / np.outer(sd, sd)
        se = 1 / math.sqrt(n)
        print(f"k={k} e={e}{'+' if e == 4 else ''} r'={r} n={int(n)} se={se:.1e} | means " + " ".join(f"{m:.3f}" for m in mean))
        print("   corr D2(U),D2(U2) %+.5f | D2(U),D3(U2) %+.5f | D3(U),D2(U2) %+.5f | D3(U),D3(U2) %+.5f || control: %+.5f %+.5f %+.5f %+.5f || within U2: D2,D3 %+.5f ; within U: %+.5f"
              % (cor[0, 2], cor[0, 3], cor[1, 2], cor[1, 3], cor[0, 4], cor[0, 5], cor[1, 4], cor[1, 5], cor[2, 3], cor[0, 1]))
    for k in sorted(H):
        h = H[k]
        x1s = sorted({a for a, _ in h})
        n = sum(c for c, _ in h.values())
        mean2 = sum(b * c for (a, b), (c, _) in h.items()) / n
        mean2c = sum(b * c for (a, b), (_, c) in h.items()) / n
        var2 = sum((b - mean2) ** 2 * c for (a, b), (c, _) in h.items()) / n
        mn1 = x1s[0]
        mnsum = min(a + b for (a, b), (c, _) in h.items() if c)
        mnsumc = min(a + b for (a, b), (_, c) in h.items() if c)
        mn2 = min(b for (a, b), (c, _) in h.items() if c)
        mn2c = min(b for (a, b), (_, c) in h.items() if c)
        print(f"k={k} n={n} mean x(U2) {mean2:.4f} control {mean2c:.4f} diff {mean2 - mean2c:+.4f} (se {math.sqrt(2 * var2 / n):.4f}) | min x(U) {mn1} | min x(U2) {mn2} control {mn2c} | min x(U)+x(U2) {mnsum} control {mnsumc}")
        print("   x(U) <= q | n | mean x(U2) | mean control | diff | se")
        for q in (mn1 + 2, mn1 + 4, mn1 + 6, mn1 + 8, mn1 + 12):
            nn = sum(c for (a, b), (c, _) in h.items() if a <= q)
            if nn == 0:
                continue
            ma = sum(b * c for (a, b), (c, _) in h.items() if a <= q) / nn
            mc = sum(b * c for (a, b), (_, c) in h.items() if a <= q) / nn
            print("  ", q, nn, f"{ma:.3f}", f"{mc:.3f}", f"{ma - mc:+.3f}", f"{math.sqrt(2 * var2 / nn):.3f}")


if SEC == "joint":
    sec_joint()
elif SEC == "sparse":
    sec_sparse()
elif SEC == "powers":
    sec_powers()
elif SEC == "erdos":
    sec_erdos()
elif SEC == "joins":
    sec_joins()
elif SEC.startswith("orbit:"):
    _, fname, kind = SEC.split(":")
    sec_orbit(fname, kind)
