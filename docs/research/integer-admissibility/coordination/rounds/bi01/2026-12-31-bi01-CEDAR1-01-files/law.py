"""CEDAR1/01: attacks on the digit law of CLDC1/29-30 (bi01, wave 11).

Usage: python3 law.py R1|R2|R3
R1: character and block statistics along powers a^t, a in {3,5,7,11,13}.
R2: D along 3^t N for small, random and orderly seeds.
R3: the lowest j digits alone, orbit of 1 and random seeds, against random N.
Exact integer arithmetic throughout; floating point only for statistics.
"""
import cmath
import math
import random
import sys

import numpy as np

K = 4  # window width: statistics constant on dyadic intervals of length 2^-K


def bits_le(x: int, n: int) -> np.ndarray:
    """Little-endian bits of x, padded to length n."""
    b = np.frombuffer(x.to_bytes((n + 7) // 8, "little"), dtype=np.uint8)
    return np.unpackbits(b, bitorder="little")[:n]


def window_codes(x: int) -> np.ndarray:
    """code_i = floor(2^K {x/2^i}) for i = 1 .. L+K (bits below 0 are zero)."""
    L = x.bit_length()
    n = L + K
    b = np.zeros(n + K, dtype=np.int64)
    b[K:K + L] = bits_le(x, L)  # b[K + p] = bit p of x; b[q] = 0 for q < K
    # position i in 1..L+K: window bits b_{i-1} (MSB) ... b_{i-K} (LSB)
    codes = np.zeros(n, dtype=np.int64)
    for d in range(K):
        # bit i-1-d of x is b[K + i - 1 - d]; i runs 1..n
        codes = codes * 2 + b[K - d:K - d + n]
    return codes


def char_table(chi: dict) -> np.ndarray:
    """Step function w on 2^K windows whose odd Fourier coefficients are
    proportional to chi(m)/m and whose even ones vanish (chi on odd residues
    mod 2^K). Built from jumps J_j at j/2^K: sum_j J_j e(-mj/2^K) = F(m)."""
    M = 2 ** K
    F = [chi.get(m % M, 0) if m % 2 else 0 for m in range(M)]
    J = [sum(F[m] * cmath.exp(2j * math.pi * m * jj / M) for m in range(M)) / M
         for jj in range(M)]
    w = np.cumsum(np.array(J))
    w = w - w.mean()
    # a constant phase does not change a correlation; make real characters real
    c = w[np.argmax(np.abs(w))]
    return w * (abs(c) / c)


def pattern_table(pat: str) -> np.ndarray:
    """Indicator that the top len(pat) bits of the window equal pat (MSB first)."""
    M = 2 ** K
    p = len(pat)
    v = int(pat, 2)
    return np.array([1.0 if (c >> (K - p)) == v else 0.0 for c in range(M)])


def coin_moments(w: np.ndarray) -> tuple:
    """Mean and variance per position of sum_i w(code_i) for fair iid bits."""
    M = 2 ** K
    mu = w.mean()
    wc = w - mu
    var = 0.0
    for d in range(-(K - 1), K):
        s = 0.0
        # pairs (code_i, code_{i+d}); overlap of K-|d| bits
        for c in range(M):
            for c2 in range(M):
                if d >= 0:
                    # the low K-d bits of code_{i+d} are the high K-d bits of code_i
                    ok = (c2 & ((1 << (K - d)) - 1)) == (c >> d)
                else:
                    e = -d
                    ok = (c & ((1 << (K - e)) - 1)) == (c2 >> e)
                if ok:
                    s += wc[c] * np.conj(wc[c2])
        var += s / (M * 2 ** abs(d))
    return mu, float(np.real(var))


def fourier_A(w: np.ndarray, nmax: int = 200001) -> dict:
    """A(n) = sum_u ghat_{2^u n} for odd n, |n| <= nmax, g = w(floor(2^K x)) - mean."""
    M = 2 ** K
    wc = w - w.mean()

    def ghat(m: int) -> complex:
        # sum_j wc_j * int_{j/M}^{(j+1)/M} e(-m x) dx
        s = 0j
        for jj in range(M):
            a, b = jj / M, (jj + 1) / M
            s += wc[jj] * (cmath.exp(-2j * math.pi * m * b)
                           - cmath.exp(-2j * math.pi * m * a)) / (-2j * math.pi * m)
        return s

    # ghat_m depends on m mod M through the jump sum, times 1/m
    base = {r: ghat(r) * r for r in range(1, M)}
    base[0] = 0j

    def gh(m: int) -> complex:
        r = m % M
        if r == 0:
            # m divisible by M: jumps sum e(-m j/M) = sum of jumps = 0
            return 0j
        return base[r] / m

    A = {}
    for n in range(-nmax, nmax + 1, 2):
        s = 0j
        u = 0
        while (abs(n) << u) < 64 * M * nmax and u < 40:
            s += gh(n << u)
            u += 1
        A[n] = s
    return A


def predicted_corr(A: dict, a: int, k: int) -> complex:
    """Sum_n A(a^k n) conj A(n) / Sum_n |A(n)|^2: E[G(N) conj G(a^k N)]."""
    ak = a ** k
    num = 0j
    den = 0.0
    for n, v in A.items():
        den += abs(v) ** 2
        m = ak * n
        if m in A:
            num += A[m] * np.conj(v)
    return num / den


def lag_corr(z: np.ndarray, k: int) -> complex:
    """Mean of z_t conj z_{t+k} over t, for standardized z."""
    return complex(np.mean(z[:-k] * np.conj(z[k:])))


STATS_3 = {
    "D": "changes",
    "s2": "digit sum",
}


def stat_tables() -> dict:
    tabs = {}
    # changes: window bits (b_{i-1}, b_{i-2}) differ -> top two bits of code differ
    tabs["D"] = np.array([1.0 if ((c >> (K - 1)) & 1) != ((c >> (K - 2)) & 1) else 0.0
                          for c in range(2 ** K)])
    tabs["s2"] = np.array([1.0 if (c >> (K - 1)) & 1 else 0.0 for c in range(2 ** K)])
    # real characters mod 8 (on odd residues mod 16, extended periodically)
    chi_m4 = {r: (1 if r % 4 == 1 else -1) for r in range(1, 16, 2)}
    chi_8 = {r: (1 if r % 8 in (1, 7) else -1) for r in range(1, 16, 2)}
    chi_m8 = {r: (1 if r % 8 in (1, 3) else -1) for r in range(1, 16, 2)}
    tabs["chi-4"] = np.real(char_table(chi_m4))
    tabs["chi8"] = np.real(char_table(chi_8))
    tabs["chi-8"] = np.real(char_table(chi_m8))
    # complex characters mod 16 with chi(3) = i; chi(-1) = +1 or -1
    for eps, name in ((1, "chi16+"), (-1, "chi16-")):
        chi = {}
        for e1 in (0, 1):
            for e2 in range(4):
                r = ((-1) ** e1 * 3 ** e2) % 16
                chi[r] = (eps ** e1) * (1j ** e2)
        tabs[name] = char_table(chi)
    # block patterns (non-character mixtures)
    tabs["p111"] = pattern_table("111")
    tabs["p101"] = pattern_table("101")
    tabs["p0110"] = pattern_table("0110")
    return tabs


def run_R1() -> None:
    tabs = stat_tables()
    print("# R1: statistics along powers a^t; rows from 300; coin standardization")
    mom = {s: coin_moments(w) for s, w in tabs.items()}
    Afour = {s: fourier_A(w, 20001) for s, w in tabs.items()}
    for s in tabs:
        A = Afour[s]
        parseval = sum(abs(v) ** 2 for v in A.values())
        print(f"stat {s}: coin mean/pos {complex(mom[s][0]).real:.6f} "
              f"coin var/pos {mom[s][1]:.6f} sum|A|^2 {parseval:.6f}")
    for a, bits_max in ((3, 40000), (5, 40000), (7, 40000), (11, 40000), (13, 40000)):
        T = int(bits_max / math.log2(a))
        names = list(tabs)
        W = np.array([tabs[s] for s in names]).T  # (2^K, nstats)
        cnt = []
        Ls = []
        x = 1
        for t in range(T):
            if t >= 300:
                cnt.append(np.bincount(window_codes(x), minlength=2 ** K))
                Ls.append(x.bit_length())
            x *= a
        vals = np.array(cnt, dtype=float) @ W
        rows = {s: vals[:, i] for i, s in enumerate(names)}
        Ls = np.array(Ls, dtype=float)
        print(f"\n## a={a}, rows 300..{T - 1}")
        for s, w in tabs.items():
            mu, v = mom[s]
            npos = Ls + K
            r = np.array(rows[s]) - mu * npos
            r = r - r.mean()  # boundary constant fitted
            z = r / np.sqrt(v * npos)
            pred = [predicted_corr(Afour[s], a, k) for k in (1, 2, 3)]
            meas = [lag_corr(z, k) for k in (1, 2, 3)]
            nb = len(z) // 500
            bs = z[:nb * 500].reshape(nb, 500).sum(axis=1) / math.sqrt(500)
            r1 = pred[0]
            # block variance for geometric correlation r^k: 1 + 2 Re(r/(1-r))
            bv_pred = 1 + 2 * (r1 / (1 - r1)).real
            fmt = lambda c: (f"{c.real:+.4f}" if abs(c.imag) < 5e-4
                             else f"{c.real:+.4f}{c.imag:+.4f}i")
            print(f"{s:7s} var {np.mean(abs(z) ** 2):.3f} | pred "
                  + " ".join(fmt(c) for c in pred) + " | meas "
                  + " ".join(fmt(c) for c in meas)
                  + f" | blockvar pred {bv_pred:.3f} meas {np.mean(abs(bs) ** 2):.3f} ({nb})")
    sys.stdout.flush()


def D(x: int) -> int:
    """Changes with one zero below and above."""
    return (x ^ (x << 1)).bit_count()


def run_R2() -> None:
    random.seed(20261231)
    seeds = {
        "1": 1,
        "7": 7,
        "2^64-1": 2 ** 64 - 1,
        "rand256": random.getrandbits(256) | 1,
        "rand4096": random.getrandbits(4096) | 1,
        "2^2000-1": 2 ** 2000 - 1,
        "(4^1000-1)/3": (4 ** 1000 - 1) // 3,
        "2^2000+1": 2 ** 2000 + 1,
    }
    T = 20000
    print("# R2: z_t = (D(3^t N) - (L+1)/2) / sqrt((L-1)/4), t < 20000")
    for name, N in seeds.items():
        x = N
        z = np.zeros(T)
        for t in range(T):
            L = x.bit_length()
            z[t] = (D(x) - ((L - 1) / 2 + 2)) / math.sqrt((L - 1) / 4 + 1e-9)
            x *= 3
        # burn-in: first t after which a 50-row moving mean stays within 4/sqrt(50)
        mm = np.convolve(z, np.ones(50) / 50, mode="valid")
        bad = np.nonzero(np.abs(mm) > 4 / math.sqrt(50) * 1.0)[0]
        burn = int(bad[-1]) + 50 if len(bad) else 0
        tail = z[max(burn, 300):]
        c = [float(np.mean(tail[:-k] * tail[k:]) / np.mean(tail ** 2)) for k in (1, 2, 3)]
        S = np.cumsum(tail)
        # S over the tail against coin sd with the C73 variance 1/2
        dev = np.max(np.abs(S) / np.sqrt(np.arange(1, len(S) + 1)))
        print(f"{name:14s} log2N {N.bit_length():5d} burn-in {burn:6d} "
              f"(log2N/theta {N.bit_length() / math.log2(3):7.1f}) "
              f"z[0..3] " + " ".join(f"{v:+.1f}" for v in z[:4])
              + f" | tail mean {tail.mean():+.4f} var {tail.var():.3f} "
              f"lag1..3 {c[0]:+.3f} {c[1]:+.3f} {c[2]:+.3f} max|S|/sqrt(n) {dev:.2f}")
    sys.stdout.flush()


def Dj(x: int, j: int) -> int:
    """Changes among the lowest j digits b_0..b_{j-1} (adjacent pairs only)."""
    y = x & ((1 << j) - 1)
    return ((y ^ (y >> 1)) & ((1 << (j - 1)) - 1)).bit_count()


def run_R3() -> None:
    random.seed(1231)
    print("# R3: lowest j digits alone. corr of D_j at lag k; predicted (-1/3)^k")
    for j in (16, 32, 64):
        mask = (1 << j) - 1
        T = 400000
        lags = list(range(1, 9)) + [16, 32, 64]
        out = {}
        # orbit of 1 and of a random seed
        for name, N in (("orbit 1", 1), ("orbit rand", random.getrandbits(j) | 1)):
            v = np.zeros(T)
            x = N & mask
            for t in range(T):
                v[t] = Dj(x, j)
                x = (3 * x) & mask
            v = v - (j - 1) / 2
            s2 = np.mean(v ** 2)
            out[name] = ([float(np.mean(v[:-k] * v[k:]) / s2) for k in lags], s2, v)
        # random N against 3^k N
        R = 200000
        Ns = [random.getrandbits(j) | 1 for _ in range(R)]
        base = np.array([Dj(n, j) for n in Ns], dtype=float) - (j - 1) / 2
        s2 = np.mean(base ** 2)
        rc = []
        for k in lags:
            m = pow(3, k, 1 << j)
            other = np.array([Dj((m * n) & mask, j) for n in Ns], dtype=float) - (j - 1) / 2
            rc.append(float(np.mean(base * other) / s2))
        out["random N"] = (rc, s2, None)
        print(f"\n## j={j}; coin variance (j-1)/4 = {(j - 1) / 4}")
        print("lag      " + " ".join(f"{k:>7d}" for k in lags))
        print("pred     " + " ".join(f"{(-1 / 3) ** k:+7.4f}" for k in lags))
        print("v2(3^k-1)" + " ".join(f"{(3 ** k - 1 & -(3 ** k - 1)).bit_length() - 1:7d}" for k in lags))
        for name, (c, s2v, _) in out.items():
            print(f"{name:9s}" + " ".join(f"{x:+7.4f}" for x in c) + f"  var {s2v:.3f}")
        # block sums over the orbit of 1: variance of sums of 64 rows, standardized
        v = out["orbit 1"][2]
        for blk in (64, 1024):
            nb = T // blk
            bs = v[:nb * blk].reshape(nb, blk).sum(axis=1)
            print(f"orbit 1: var of {blk}-row sums / ({blk} * coin var) = "
                  f"{np.mean(bs ** 2) / (blk * (j - 1) / 4):.3f}  ({nb} blocks)")
    sys.stdout.flush()


def run_R4() -> None:
    """CEDAR-1: variance of J-row window sums of D_j along 3^t mod 2^j; and
    GALENA2's step function (2,0,1,0,-2,0,-1,0) on eighths along 3^t."""
    print("# R4a: var of J-row sums of D_j(3^t mod 2^j), t0 over all offsets < T,")
    print("# divided by J (j-1)/4; C73 predicts 1/2; CEDAR-1 predicts (1/2)(1 - log2 J / j)")
    T = 1 << 23
    for j in (32, 48, 64):
        mask = (1 << j) - 1
        v = np.empty(T)
        x = 1
        for t in range(T):
            v[t] = Dj(x, j)
            x = (3 * x) & mask
        v -= v.mean()
        c = np.concatenate(([0.0], np.cumsum(v)))
        for e in (6, 10, 14, 18):
            J = 1 << e
            sums = c[J:] - c[:-J]
            ratio = np.mean(sums ** 2) / (J * (j - 1) / 4)
            pred = 0.5 * (1 - e / j)
            print(f"j={j:3d} J=2^{e:<2d} ratio {ratio:.4f}  CEDAR-1 {pred:.4f}  "
                  f"(+2/j form {0.5 * (1 - (e + 2) / j):.4f})  indep blocks {T // J}")
    sys.stdout.flush()
    print("\n# R4b: GALENA2 23:23 step function along 3^t (K=4 windows, top 3 bits)")
    vals8 = [2, 0, 1, 0, -2, 0, -1, 0]
    w = np.array([float(vals8[c >> 1]) for c in range(2 ** K)])
    A = fourier_A(w, 20001)
    mu, var = coin_moments(w)
    pred = [predicted_corr(A, 3, k) for k in (1, 2, 3)]
    Tr = 20000
    cnt, Ls = [], []
    x = 1
    for t in range(Tr):
        if t >= 300:
            cnt.append(np.bincount(window_codes(x), minlength=2 ** K))
            Ls.append(x.bit_length())
        x *= 3
    r = np.array(cnt, dtype=float) @ w - mu * (np.array(Ls) + K)
    r -= r.mean()
    z = r / np.sqrt(var * (np.array(Ls) + K))
    print(f"coin var/pos {var:.6f} sum|A|^2 {sum(abs(a) ** 2 for a in A.values()):.6f}")
    print("pred " + " ".join(f"{p.real:+.4f}" for p in pred)
          + " | meas " + " ".join(f"{lag_corr(z, k).real:+.4f}" for k in (1, 2, 3))
          + f" | var {np.mean(z ** 2):.3f} rows {len(z)}")


def run_R5() -> None:
    """Dual side: 2^i mod 3^B; middle-half indicator summed over ternary
    positions (CCR2 23:30 (a)) and the ternary digit sum, as window sums over I rows."""
    print("# R5: var of I-row sums along 2^i mod 3^B, / (I * B * per-position coin var)")
    print("# pred: middle half 1*(1-(log3(I/2)+1)/B); digit sum 3*(same)")
    T = 1 << 22
    for Bt in (20, 30, 38):
        Q = 3 ** Bt
        xs = np.empty(T, dtype=np.int64)
        x = 1
        for i in range(T):
            xs[i] = x
            x = (2 * x) % Q
        mid = np.zeros(T)
        dsum = np.zeros(T)
        for d in range(Bt):
            q = 3 ** (d + 1)
            r = xs % q
            lo = -(-q // 4)
            hi = -(-3 * q // 4)
            mid += ((r >= lo) & (r < hi)).astype(float)
            dsum += ((xs // 3 ** d) % 3).astype(float)
        for name, v, pv, fac in (("middle", mid, 0.25, 1.0), ("digits", dsum, 2 / 3, 3.0)):
            v = v - v.mean()
            c = np.concatenate(([0.0], np.cumsum(v)))
            lag = [float(np.mean(v[:-k] * v[k:]) / np.mean(v ** 2)) for k in (1, 2, 3)]
            out = []
            for e in (4, 8, 12, 16):
                I = 1 << e
                sums = c[I:] - c[:-I]
                ratio = np.mean(sums ** 2) / (I * Bt * pv)
                pred = fac * (1 - (math.log(I / 2, 3) + 1) / Bt)
                out.append(f"I=2^{e}: {ratio:.3f}/{pred:.3f}")
            print(f"B={Bt} {name:6s} var/row {np.mean(v ** 2) / (Bt * pv):.3f} "
                  f"lag1..3 {lag[0]:+.4f} {lag[1]:+.4f} {lag[2]:+.4f} | " + "  ".join(out))
    sys.stdout.flush()


def run_R6() -> None:
    """CEDAR-1' at larger windows: j = 96, 128; J = 2^6, 2^10, 2^14; t < 2^23."""
    print("# R6: var of J-row sums of D_j(3^t mod 2^j) / (J (j-1)/4); CEDAR-1' (1/2)(1-(log2 J+2)/j)")
    T = 1 << 23
    for j in (96, 128):
        mask = (1 << j) - 1
        v = np.empty(T)
        x = 1
        for t in range(T):
            v[t] = Dj(x, j)
            x = (3 * x) & mask
        v -= v.mean()
        c = np.concatenate(([0.0], np.cumsum(v)))
        for e in (6, 10, 14):
            J = 1 << e
            sums = c[J:] - c[:-J]
            ratio = np.mean(sums ** 2) / (J * (j - 1) / 4)
            print(f"j={j:3d} J=2^{e:<2d} ratio {ratio:.4f}  CEDAR-1' {0.5 * (1 - (e + 2) / j):.4f}"
                  f"  GALENA2 main term {0.5 + 0.375 / J:.4f}  indep blocks {T // J}")
    sys.stdout.flush()


def run_R7() -> None:
    """COPPER1 23:37 item 4 on whole rows: seeds with periodic binary expansions
    N = (2^(pk) - 1)/b for b = 7 (001), 5 (0011), 9 (000111), 3 (01), 1 (1)."""
    print("# R7: z_t = (D(3^t N) - (L+1)/2)/sqrt((L-1)/4); mean z over rows 50..log3N-50; tail after 2 log3N")
    seeds = {
        "b=1 (2^2100-1)": (2 ** 2100 - 1),
        "b=3 (4^1050-1)/3": (4 ** 1050 - 1) // 3,
        "b=5 (16^525-1)/5": (16 ** 525 - 1) // 5,
        "b=7 (8^700-1)/7": (8 ** 700 - 1) // 7,
        "b=9 (64^350-1)/9": (64 ** 350 - 1) // 9,
        "b=21 (64^350-1)/21": (64 ** 350 - 1) // 21,
    }
    T = 6000
    for name, N in seeds.items():
        x = N
        z = np.zeros(T)
        for t in range(T):
            L = x.bit_length()
            z[t] = (D(x) - ((L - 1) / 2 + 2)) / math.sqrt((L - 1) / 4)
            x *= 3
        h = int(N.bit_length() / math.log2(3))
        mid = z[50:h - 50]
        tail = z[2 * h:]
        share = D(N) / N.bit_length()
        print(f"{name:20s} bits {N.bit_length()} log3N {h} seed share {share:.3f} | "
              f"mean z (burn-in) {mid.mean():+.2f} sd {mid.std():.2f} | "
              f"tail mean {tail.mean():+.3f} var {tail.var():.3f} lag1 "
              f"{float(np.mean(tail[:-1] * tail[1:]) / np.mean(tail ** 2)):+.3f}")
    sys.stdout.flush()


if __name__ == "__main__":
    {"R1": run_R1, "R2": run_R2, "R3": run_R3, "R4": run_R4, "R5": run_R5, "R6": run_R6, "R7": run_R7}[sys.argv[1]]()
