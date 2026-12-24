"""BI01 COPPER1 wave 4 run 1: squaring and tripling on the binary digits of 3^k, with a pseudorandom control."""
import math
import random
import numpy as np

KMAX = 10000
K0 = 100


def pc(x: int) -> int:
    return bin(x).count("1")


def runs(x: int) -> int:
    return pc(x & ~(x << 1))


def changes(x: int) -> int:
    n = x.bit_length()
    return pc((x ^ (x >> 1)) & ((1 << (n - 1)) - 1))


def phi(x: int) -> int:
    return int(bin(x)[2:], 4)


def carries(a: int, b: int) -> int:
    return pc(((a + b) ^ a ^ b) >> 1)


def measure(N: int) -> dict:
    M = N * N
    P = phi(N)
    E = (M - P) >> 1
    M2 = M * M
    E2 = (M2 - phi(M)) >> 1
    return dict(n=N.bit_length(), n2=M.bit_length(), s=pc(N), r=runs(N), D=changes(N), e=pc(E),
                s_sq=pc(M), r_sq=runs(M), D_sq=changes(M), e_sq=pc(E2),
                s_tr=pc(3 * N), r_tr=runs(3 * N), D_tr=changes(3 * N), s_sqtr=pc(3 * M),
                kap=carries(N, 2 * N), kap2=carries(P, 2 * E),
                ok1=pc(3 * N) == 2 * pc(N) - carries(N, 2 * N), ok2=pc(M) == pc(N) + pc(E) - carries(P, 2 * E),
                ok3=(M - P) % 2 == 0)


def resid(y, x):
    A = np.vstack([x, np.ones_like(x)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    return y - A @ coef


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def report(name: str, rows: list[dict]) -> None:
    ks = np.arange(1, len(rows) + 1)
    col = lambda key: np.array([r[key] for r in rows], dtype=float)
    sel = ks >= K0
    n = col("n")
    print(f"== {name} ==")
    print(f"(A) identity failures: tripling {sum(not r['ok1'] for r in rows)}, squaring {sum(not r['ok2'] for r in rows)}, parity {sum(not r['ok3'] for r in rows)}")
    gain = col("s_sq") - col("s")
    z = (gain - n / 2) / np.sqrt(n)
    print(f"    mean e/n {np.mean((col('e') / n)[sel]):.5f}  mean kappa2/n {np.mean((col('kap2') / n)[sel]):.5f}  mean gain/n {np.mean((gain / n)[sel]):.5f}"
          f"  mean kappa/n {np.mean((col('kap') / n)[sel]):.5f}  mean s/n {np.mean((col('s') / n)[sel]):.5f}")
    i_min, i_max = int(np.argmin(gain)), int(np.argmax(z))
    print(f"    least gain s(N^2)-s(N): {int(gain[i_min])} at k={i_min + 1}; least for k>=2: {int(gain[1:].min())} at k={int(np.argmin(gain[1:])) + 2}")
    zs = z[sel]
    print(f"    standardised gain (gain-n/2)/sqrt(n), k>={K0}: mean {zs.mean():.4f} sd {zs.std():.4f} least {zs.min():.3f} at k={int(ks[sel][np.argmin(zs)])} greatest {zs.max():.3f} at k={int(ks[sel][np.argmax(zs)])}")
    print("(B) defect Q(N^2)-2Q(N) over sqrt(n): mean, sd, least, greatest | corr(Q(N),Q(N^2)) | corr(Q(N),Q(3N))")
    for q in ("s", "r", "D", "e"):
        d = ((col(q + "_sq") - 2 * col(q)) / np.sqrt(n))[sel]
        c_sq = corr(resid(col(q)[sel], n[sel]), resid(col(q + "_sq")[sel], col("n2")[sel]))
        c_tr = corr(resid(col(q)[sel], n[sel]), resid(col(q + "_tr")[sel], n[sel])) if q != "e" else float("nan")
        print(f"    {q}: {d.mean():8.4f} {d.std():7.4f} {d.min():8.3f} {d.max():8.3f} | {c_sq:+.4f} | {c_tr:+.4f}")
    print("(D) least ratios from k0 on: k0, min s(3^(2k))/s(3^k) [k], min s(3^(2k+1))/s(3^k) [k]")
    ra, rb = col("s_sq") / col("s"), col("s_sqtr") / col("s")
    k0 = 1
    while k0 <= 4096:
        ia, ib = int(np.argmin(ra[k0 - 1:])) + k0, int(np.argmin(rb[k0 - 1:])) + k0
        print(f"    {k0:5d} {ra[ia - 1]:.4f} [{ia}]  {rb[ib - 1]:.4f} [{ib}]")
        k0 *= 2


def main() -> None:
    rng = random.Random(20261223)
    rows3, rowsR = [], []
    s_far3, s_farR = {}, {}
    LAGS = (1, 2, 3, 5, 10, 20, 50)
    N = 1
    pows = [1]
    for k in range(1, KMAX + 51):
        N *= 3
        pows.append(N)
    for k in range(1, KMAX + 1):
        N = pows[k]
        rows3.append(measure(N))
        R = rng.getrandbits(N.bit_length() - 2) << 1 | 1 | (1 << (N.bit_length() - 1))
        rowsR.append(measure(R))
        for t in LAGS:
            s_far3.setdefault(t, []).append((pows[k + t].bit_length(), pc(pows[k + t])))
            X = R * 3 ** t
            s_farR.setdefault(t, []).append((X.bit_length(), pc(X)))
    report("powers of 3", rows3)
    report("pseudorandom control", rowsR)
    print("(C) correlation of residuals of s at lag t (powers of 3: s(3^k), s(3^(k+t)); control: s(R), s(3^t R))")
    sel = slice(K0 - 1, None)
    for name, rows, far in (("powers of 3", rows3, s_far3), ("control", rowsR, s_farR)):
        n = np.array([r["n"] for r in rows], dtype=float)[sel]
        s = np.array([r["s"] for r in rows], dtype=float)[sel]
        out = []
        for t in LAGS:
            nt = np.array([a for a, _ in far[t]], dtype=float)[sel]
            st = np.array([b for _, b in far[t]], dtype=float)[sel]
            out.append(f"t={t}: {corr(resid(s, n), resid(st, nt)):+.4f}")
        print(f"    {name}: " + "  ".join(out))


if __name__ == "__main__":
    main()
