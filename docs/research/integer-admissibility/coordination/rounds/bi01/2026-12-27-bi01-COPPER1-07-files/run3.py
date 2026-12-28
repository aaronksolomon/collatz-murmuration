# BI01 COPPER1/07 run 3.  Machine checks of the statements used in the proofs (Lemma 1, Lemma 2, Theorem S with the
# term for surviving runs, Theorem P).  Exact integer arithmetic except where theta = log2(3) multiplies a count in
# Theorem S (double precision; least slack printed).
import random, math, sys
random.seed(20261227)
TH = math.log2(3)
def chg(n): return bin(n ^ (n >> 1)).count('1') + (n & 1)
def e(n, i): return ((n >> i) & 1) ^ (((n >> (i - 1)) & 1) if i > 0 else 0)
def runs(n):
    """dict top v -> bottom g; the run is the cells [g, v), all without a change; e_v = 1."""
    L = n.bit_length(); out = {}; i = 1
    while i < L:
        if e(n, i) == 0:
            g = i
            while e(n, i) == 0: i += 1
            out[i] = g
        else: i += 1
    return out
def inI(s, v): return -(1 << (v - 2)) <= s < (1 << (v - 2)) if v >= 2 else False
fail = {k: 0 for k in 'identity residue size persist step multi life birth S P'.split()}
cnt = {k: 0 for k in fail}
def seeds():
    out = [1, 3, 5, 7, 9, 11, 13, 15, 17, 21, 27, 85, 341]
    for a in (5, 9, 17, 33, 65, 97): out += [(1 << a) + 1, (1 << a) - 1, ((1 << a) + 1) // 3]
    for bits in list(range(2, 97)) * 3: out.append(random.getrandbits(bits) | 1 | (1 << (bits - 1)))
    return out
SE = seeds()
# (a) Lemma 1: residues, persistence, step of the bottom, life against length
for n in SE:
    R = runs(n); L = n.bit_length()
    cnt['identity'] += 1
    if L + 1 != chg(n) + sum(v - g for v, g in R.items()): fail['identity'] += 1
    for v, g in R.items():
        s = (n % (1 << (v + 1))) - (1 << v)
        cnt['residue'] += 1
        if not (inI(s, v) and s % 2 == 1): fail['residue'] += 1
        cnt['size'] += 1
        if not ((1 << g) <= 4 * abs(s) <= (1 << (g + 1))): fail['size'] += 1
        # follow the run
        m = n; k = 0; gk = g; sk = s
        while True:
            m3 = 3 * m; R3 = runs(m3); pred = inI(3 * sk, v)
            cnt['persist'] += 1
            if pred != (v in R3): fail['persist'] += 1
            if v not in R3: break
            g2 = R3[v]; cnt['step'] += 1
            if g2 - gk not in (1, 2): fail['step'] += 1
            k += 1; m = m3; gk = g2; sk = 3 * sk
            cnt['multi'] += 1   # g + theta k - 1 <= g_k <= g + theta k + 1, as integer comparisons
            d = gk - g
            if not ((1 << (d + 1)) >= 3 ** k and (1 << max(d - 1, 0)) <= 3 ** k * (1 if d >= 1 else 2)): fail['multi'] += 1
        r = k + 1; ell = v - g; cnt['life'] += 1   # theta (r-1) <= ell < theta r + 1
        if not (3 ** (r - 1) <= (1 << ell) and (1 << (ell - 1) if ell >= 1 else 0) < 3 ** r): fail['life'] += 1
    # (b) Lemma 2: birth from alternation
    x = n; R3 = runs(3 * x)
    for v, g in R3.items():
        if v not in R:
            cnt['birth'] += 1
            if not all(e(x, i) == 1 for i in range(g, v)): fail['birth'] += 1
# (c) Theorem S with the surviving runs
M = 40; minslack = 1e9; arg = None
for n0 in SE:
    rows = [n0 * 3 ** t for t in range(M)]; c = [chg(x) for x in rows]; tops = [set(runs(x).keys()) for x in rows]
    for k in range(M - 1):
        alive = set(tops[k])
        for m in range(k + 1, M):
            alive &= tops[m]
            acc = sum(max(0.0, c[j] - TH * (m - 1 - j)) for j in range(k, m))
            sl = c[m] + acc - (TH * (m - k) - 1 + c[k]) - len(alive) * (TH * (m - k) - 1)
            cnt['S'] += 1
            if not sl > 0: fail['S'] += 1
            if sl < minslack: minslack = sl; arg = (n0, k, m, len(alive))
# (d) Theorem P: N = 2^v u + s, the run with top v alive in rows 0..r-1
def eps(z): return 1 if z % 4 == 3 else -1
worst = 0
for trial in range(4000):
    u = random.getrandbits(random.randint(1, 48)) | 1
    a = random.getrandbits(random.randint(1, 40)) | 1
    r = random.randint(1, 30)
    v = 2
    while not 3 ** (r - 1) * a < (1 << (v - 2)): v += 1
    v += random.randint(0, 3)
    for sign in (1, -1):
        s = sign * a; N = (1 << v) * u + s; tot = 0
        for t in range(r):
            d = chg(3 ** t * N) - chg(3 ** t * u) - chg(3 ** t * a)
            want = 0 if sign == 1 else eps(3 ** t * u) + eps(3 ** t * a)
            cnt['P'] += 1
            if d != want: fail['P'] += 1
            tot += d
        worst = max(worst, abs(tot))
print("# run3: checks (count, failures)")
for k in fail: print(f"{k:9s} {cnt[k]:9d} {fail[k]:6d}")
print(f"Theorem S with surviving runs: least slack {minslack:.4f} at (seed, k, m, surviving) = {arg}")
print(f"Theorem P: largest |S_r(N) - S_r(u) - S_r(|s|)| seen = {worst}")
