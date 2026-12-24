"""BI01 COPPER1 wave 4 run 2: position-weighted counts under squaring, and the extremes of the pair term."""
import random
import numpy as np

KMAX, K0 = 10000, 100


def pc(x: int) -> int:
    return bin(x).count("1")


def mean_place(x: int) -> float:
    b = bin(x)[:1:-1]
    idx = [i for i, ch in enumerate(b) if ch == "1"]
    return sum(idx) / (len(b) * len(idx))


def measure(N: int) -> dict:
    n = N.bit_length()
    h = n // 2
    M = N * N
    n2 = M.bit_length()
    P = int(bin(N)[2:], 4)
    E = (M - P) >> 1
    kap2 = pc(((P + 2 * E) ^ P ^ (2 * E)) >> 1)
    # digit of M at place 2i against digit of N at place i: compare P (digits of N at even places) with M on even places
    mask = int("01" * n, 2)
    agree = n - pc((M ^ P) & mask)
    return dict(n=n, n2=n2, lowN=pc(N & ((1 << h) - 1)), lowM=pc(M & ((1 << h) - 1)), topN=pc(N >> (n - h)), topM=pc(M >> (n2 - h)),
                mpN=mean_place(N), mpM=mean_place(M), agree=agree, e=pc(E), kap2=kap2)


def resid(y, x):
    A = np.vstack([x, np.ones_like(x)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    return y - A @ coef


def report(name, rows):
    col = lambda key: np.array([r[key] for r in rows], dtype=float)[K0 - 1:]
    n = col("n")
    ks = np.arange(K0, len(rows) + 1)
    c = lambda a, b: float(np.corrcoef(resid(col(a), n), resid(col(b), n))[0, 1])
    print(f"== {name} ==")
    print(f"(a) low half: corr {c('lowN', 'lowM'):+.4f}   (b) top half: corr {c('topN', 'topM'):+.4f}   (c) mean place: corr {float(np.corrcoef(col('mpN'), col('mpM'))[0, 1]):+.4f}")
    z = (col("agree") - n / 2) / np.sqrt(n / 4)
    print(f"(d) agreement at places 2i, standardised by sqrt(n/4): mean {z.mean():+.4f} sd {z.std():.4f} least {z.min():.3f} greatest {z.max():.3f}; mean agreement/n {np.mean(col('agree') / n):.5f}")
    ze = (col("e") - n) / np.sqrt(n)
    zk = (col("kap2") - n / 2) / np.sqrt(n)
    print(f"(e) (e-n)/sqrt(n): mean {ze.mean():+.4f} sd {ze.std():.4f} least {ze.min():.3f} [k={int(ks[np.argmin(ze)])}] greatest {ze.max():.3f} [k={int(ks[np.argmax(ze)])}]")
    print(f"    (kappa2-n/2)/sqrt(n): mean {zk.mean():+.4f} sd {zk.std():.4f} least {zk.min():.3f} [k={int(ks[np.argmin(zk)])}] greatest {zk.max():.3f} [k={int(ks[np.argmax(zk)])}]")
    print(f"    corr(e, kappa2) residuals: {c('e', 'kap2'):+.4f}")


def main():
    rng = random.Random(20261224)
    rows3, rowsR = [], []
    N = 1
    for k in range(1, KMAX + 1):
        N *= 3
        rows3.append(measure(N))
        R = rng.getrandbits(N.bit_length() - 2) << 1 | 1 | (1 << (N.bit_length() - 1))
        rowsR.append(measure(R))
    report("powers of 3", rows3)
    report("pseudorandom control", rowsR)


if __name__ == "__main__":
    main()
