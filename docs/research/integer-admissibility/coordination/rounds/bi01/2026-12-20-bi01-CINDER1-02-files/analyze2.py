"""analyze2.py -- BI01 CINDER1/02.  Tables from the raw outputs of wave 2.  Usage: python3 analyze2.py WORKDIR SECTION [args]"""
import math
import sys
from collections import defaultdict

import numpy as np

W, SEC = sys.argv[1], sys.argv[2]
F = [0, 1]
while len(F) < 700:
    F.append(F[-1] + F[-2])


def sec_heads(fname: str) -> None:
    H = defaultdict(dict)
    S = {}
    alive = {}
    for line in open(f"{W}/{fname}"):
        p = line.split()
        if p[0] == "H":
            H[int(p[1])][int(p[2])] = (int(p[3]), int(p[4]), int(p[5]))
        elif p[0] == "S":
            S[int(p[1])] = (float(p[2]), float(p[3]))
        elif p[0] == "ALIVE":
            alive[int(p[1])] = int(p[2])
    B = max(alive)
    print(fname, "B =", B, "| baseline F_(d+2) at every depth:", all(alive[d] == F[d + 2] for d in alive))
    print("t | all starts: count, ratio-1 (1e-4), z with segment variance, [z Poisson] | heads without predecessor: count, ratio-1 (1e-4), z | heads after a failure: count, ratio-1 (1e-4), z | all heads z")
    worst = 0.0
    for t in list(range(0, 31)) + [35, 40, 50, 60]:
        act = [0, 0, 0]
        nul = [0.0, 0.0, 0.0]
        for b in range(12, B + 1):
            L = b + t
            for s, c in H[b].items():
                if s > L:
                    for i in range(3):
                        act[i] += c[i]
            share = 2.0 ** (-t - 2)
            w_all, w_fix = F[L + 3], F[L + 1]          # words of length L+1; with first letter fixed
            nul[1] += share * w_all / 3
            nul[2] += share * w_fix / 3
            nul[0] += share * (w_all - w_all / 3 - w_fix / 3)
        tot, ntot = sum(act), sum(nul)
        s1, s2 = S.get(t, (0.0, 0.0))
        assert s1 == tot, (t, s1, tot)
        zc = (tot - ntot) / math.sqrt(s2) if s2 else float("nan")
        zp = (tot - ntot) / math.sqrt(ntot)
        z1 = (act[1] - nul[1]) / math.sqrt(nul[1])
        z2 = (act[2] - nul[2]) / math.sqrt(nul[2])
        zh = (act[1] + act[2] - nul[1] - nul[2]) / math.sqrt(nul[1] + nul[2])
        if t <= 25:
            worst = max(worst, abs(zc), abs(zh))
        print(f"{t} | {tot} {1e4 * (tot / ntot - 1):+.2f} {zc:+.2f} [{zp:+.2f}] | {act[1]} {1e4 * (act[1] / nul[1] - 1):+.2f} {z1:+.2f} | {act[2]} {1e4 * (act[2] / nul[2] - 1):+.2f} {z2:+.2f} | {zh:+.2f}")
    print("largest |z| for 0 <= t <= 25 among (all starts with segment variance, all heads):", round(worst, 2))
    print("variance inflation S2/S1 at t = 0, 10, 20:", [round(S[t][1] / S[t][0], 3) for t in (0, 10, 20)])
    rec = {}
    for b in H:
        ss = [s for s, c in H[b].items() if sum(c)]
        rec[b] = max(ss)
    print("records (bit length: sigma):", {b: rec[b] for b in sorted(rec) if b >= 44})


def sec_joins2() -> None:
    names = ["D2(U)", "D3(U)", "D2(U2)", "D3(U2)", "D2(U2*)", "D3(U2*)", "D2i(U)", "D3i(U)", "D2i(U2)", "D3i(U2)"]
    nv = 10
    H, M, fb = defaultdict(dict), {}, {}
    for line in open(f"{W}/joins2_32_33.txt"):
        p = line.split()
        if p[0] == "K":
            fb[int(p[1])] = int(p[3])
        elif p[0] == "H":
            H[int(p[1])][(int(p[2]), int(p[3]))] = (int(p[4]), int(p[5]))
        elif p[0] == "M":
            M[(int(p[1]), int(p[2]), int(p[3]))] = [float(v) for v in p[4:]]
    print("joins with no control drawn (cofactor too small):", fb)
    print("k e r' n | corr D2(U),D3(U2): real, control, diff | corr D3(U),D2(U2): real, control, diff | interior: D2i(U),D3i(U2)  D3i(U),D2i(U2) | same base: D2(U),D2(U2) real, control ; D3(U),D3(U2) real, control | interior same base: D2i,D2i ; D3i,D3i")
    verdict_top, verdict_int = True, 0.0
    for key in sorted(M):
        k, e, r = key
        v = M[key]
        n = v[0]
        if n < 1e6:
            continue
        s1 = np.array(v[1 : 1 + nv])
        s2 = np.zeros((nv, nv))
        idx = 1 + nv
        for i in range(nv):
            for j in range(i, nv):
                s2[i, j] = s2[j, i] = v[idx]
                idx += 1
        mean = s1 / n
        cov = s2 / n - np.outer(mean, mean)
        sd = np.sqrt(np.diag(cov))
        c = cov / np.outer(sd, sd)
        d1, d2 = c[0, 3] - c[0, 5], c[1, 2] - c[1, 4]
        if abs(d1) > 0.005 or abs(c[6, 9]) >= 0.01:
            verdict_top = False
        verdict_int = max(verdict_int, abs(c[6, 9]), abs(c[7, 8]))
        print(f"{k} {e}{'+' if e == 4 else ''} {r}{'+' if r == 4 else ''} {int(n)} | {c[0, 3]:+.4f} {c[0, 5]:+.4f} {d1:+.4f} | {c[1, 2]:+.4f} {c[1, 4]:+.4f} {d2:+.4f} | {c[6, 9]:+.4f} {c[7, 8]:+.4f} | {c[0, 2]:+.4f} {c[0, 4]:+.4f} ; {c[1, 3]:+.4f} {c[1, 5]:+.4f} | {c[6, 8]:+.4f} ; {c[7, 9]:+.4f}")
    print("predicate 'the cross-base term is the top' holds in every stratum with n >= 1e6:", verdict_top, "| largest interior cross-base correlation:", round(verdict_int, 4))
    for k in sorted(H):
        h = H[k]
        n = sum(c for c, _ in h.values())
        mn1 = min(a for a, _ in h)
        var2 = None
        m2 = sum(b * c for (a, b), (c, _) in h.items()) / n
        var2 = sum((b - m2) ** 2 * c for (a, b), (c, _) in h.items()) / n
        print(f"k={k} n={n} | x(U) <= q: n, mean x(U2), mean matched control, diff, se")
        for q in (mn1 + 4, mn1 + 6, mn1 + 8, mn1 + 12, 99):
            nn = sum(c for (a, b), (c, _) in h.items() if a <= q)
            ma = sum(b * c for (a, b), (c, _) in h.items() if a <= q) / nn
            mc = sum(b * c for (a, b), (_, c) in h.items() if a <= q) / nn
            print("  ", q, nn, f"{ma:.3f}", f"{mc:.3f}", f"{ma - mc:+.3f}", f"{math.sqrt(2 * var2 / nn):.3f}")


def sec_jointpow(a: str) -> None:
    d = np.loadtxt(f"{W}/jp_{a}.txt", comments="#")
    d = d[d[:, 0] >= 2000]
    k = d[:, 0]
    w, w3 = d[:, 15], d[:, 16]
    zb = (d[:, 2:6] - w[:, None] / 2) / np.sqrt(w[:, None] / 4)
    zq = (d[:, 6:10] - (w[:, None] / 2) * 0.75) / np.sqrt((w[:, None] / 2) * 0.1875)
    zt = (d[:, 11:15] - w3[:, None] * 2 / 3) / np.sqrt(w3[:, None] * 2 / 9)
    n = len(k)
    se = 1 / math.sqrt(n)
    print(f"a = {a}: exponents {int(k[0])}..{int(k[-1])}, n = {n}, nominal se {se:.4f}")
    print("  sd of the standardised counts (should be 1): binary", np.round(zb.std(axis=0), 3), "ternary", np.round(zt.std(axis=0), 3))
    cm = np.array([[np.corrcoef(zb[:, i], zt[:, j])[0, 1] for j in range(4)] for i in range(4)])
    print("  correlation, binary quarter i (rows) with ternary quarter j (columns):")
    for i in range(4):
        print("    ", " ".join(f"{v:+.4f}" for v in cm[i]))
    tb, tt = zb.sum(axis=1) / 2, zt.sum(axis=1) / 2
    lags = []
    for lag in range(-3, 4):
        if lag >= 0:
            c = np.corrcoef(tb[: n - lag], tt[lag:])[0, 1]
        else:
            c = np.corrcoef(tb[-lag:], tt[: n + lag])[0, 1]
        lags.append(c)
    print("  interior totals, binary at k against ternary at k+lag, lag -3..3:", " ".join(f"{v:+.4f}" for v in lags))
    ab = [np.corrcoef(tb[:-l], tb[l:])[0, 1] for l in (1, 2)]
    at = [np.corrcoef(tt[:-l], tt[l:])[0, 1] for l in (1, 2)]
    print(f"  one base alone: binary total at lags 1, 2: {ab[0]:+.4f} {ab[1]:+.4f}; ternary total: {at[0]:+.4f} {at[1]:+.4f}")
    big = max(np.abs(cm).max(), np.abs(lags).max())
    print(f"  largest |cross-base correlation| = {big:.4f} = {big / se:.2f} se; variance of (binary + ternary total)/sqrt2: {((tb + tt) / math.sqrt(2)).var():.4f}")
    cq = [np.corrcoef(zb[:, i], zq[:, i])[0, 1] for i in range(4)]
    print("  control, dependent pair: binary quarter with base-4 count of the same quarter:", " ".join(f"{v:+.4f}" for v in cq))


def sec_ff(g: str) -> None:
    d = np.loadtxt(f"{W}/ff_{g}.txt")
    k, wx, wm, bk = d[:, 0], d[:, 1], d[:, 2], d[:, 3]
    print(f"g mask {g}: k <= {int(k[-1])}; correlation of the two weights {np.corrcoef(wx, wm)[0, 1]:+.4f}; of their logarithms {np.corrcoef(np.log(wx), np.log(wm))[0, 1]:+.4f}; each log weight with the number of ones of k: {np.corrcoef(np.log(wx), bk)[0, 1]:+.4f} {np.corrcoef(np.log(wm), bk)[0, 1]:+.4f}")
    p2 = [int(2**j) for j in range(1, 13)]
    print("   at k = 2^j, j = 1..12: base x", [int(wx[i - 1]) for i in p2], "base m", [int(wm[i - 1]) for i in p2])


def sec_cx(fname: str, beta0: int) -> None:
    rows = [[int(v) for v in l.split()] for l in open(f"{W}/{fname}") if not l.startswith("#")]
    head = open(f"{W}/{fname}").readline().strip()
    print(head)
    print("m | P_N(m) | 2^m | r(m) first repeat | Dubickas 1.7095 (m - beta0) | 1.25 * 2^(m/2) | cover time | 2^m ln 2^m")
    for m, p, r, cov in rows:
        if m <= 20 or m % 4 == 0:
            print(m, p, 2**m if m <= 22 else "-", r, f"{1.70951 * (m - beta0):.1f}", f"{1.2533 * 2 ** (m / 2):.0f}", cov, f"{2**m * m * math.log(2):.0f}" if m <= 18 else "-")


if SEC == "heads":
    sec_heads(sys.argv[3])
elif SEC == "joins2":
    sec_joins2()
elif SEC == "jointpow":
    sec_jointpow(sys.argv[3])
elif SEC == "ff":
    sec_ff(sys.argv[3])
elif SEC == "cx":
    sec_cx(sys.argv[3], int(sys.argv[4]))
