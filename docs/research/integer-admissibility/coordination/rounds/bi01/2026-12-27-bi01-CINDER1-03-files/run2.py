"""CINDER1 g2 run R2: independent rerun of COPPER1/06 section 3, standardised.

For N = 3^k, 100 <= k <= 10^4, and a control of random odd R with the bit length
of 3^k (seed 20261228): length-standardised statistics of N against N^2 (squaring)
and against 3N (tripling), Pearson correlation over k, with a moving-block
bootstrap standard error (blocks of 100 consecutive k) in place of the iid value.
"""
import sys
import random
import numpy as np

K0, K1 = 100, int(sys.argv[1]) if len(sys.argv) > 1 else 10000
random.seed(20261228)
rng = np.random.default_rng(20261228)


def stats(v: int) -> dict:
    s = bin(v)[2:]
    n = len(s)
    ones = s.count("1")
    changes = sum(1 for i in range(1, n) if s[i] != s[i - 1]) + 2  # zero padding
    runs1 = (changes) // 2
    low = s[n - n // 2:].count("1")  # low half = last characters
    up = s[: n - n // 2].count("1")
    b = np.frombuffer(s[::-1].encode(), dtype=np.uint8) - 48
    pos = np.arange(n) - (n - 1) / 2
    tilt = float(((2.0 * b - 1) * pos).sum() / np.sqrt((pos ** 2).sum()))
    return dict(
        ones=(ones - n / 2) / np.sqrt(n / 4),
        changes=(changes - (n + 1) / 2) / np.sqrt((n - 1) / 4),
        runs=(runs1 - (n + 3) / 4) / np.sqrt((n - 1) / 16),
        low=(low - (n // 2) / 2) / np.sqrt((n // 2) / 4),
        up=(up - (n - n // 2) / 2) / np.sqrt((n - n // 2) / 4),
        tilt=tilt,
    )


def corr_with_se(x: np.ndarray, y: np.ndarray, block: int = 100, reps: int = 2000):
    r = float(np.corrcoef(x, y)[0, 1])
    m = len(x)
    nb = m // block
    bs = []
    for _ in range(reps):
        starts = rng.integers(0, m - block + 1, nb)
        ix = (starts[:, None] + np.arange(block)[None, :]).ravel()
        bs.append(np.corrcoef(x[ix], y[ix])[0, 1])
    return r, float(np.std(bs))


def series(control: bool):
    keys = None
    A, Sq, Tr = [], [], []
    p = 3 ** K0
    for k in range(K0, K1 + 1):
        if control:
            ln = p.bit_length()
            v = random.getrandbits(ln - 1) | (1 << (ln - 1)) | 1
        else:
            v = p
        a, sq, tr = stats(v), stats(v * v), stats(3 * v)
        keys = list(a)
        A.append([a[q] for q in keys]); Sq.append([sq[q] for q in keys]); Tr.append([tr[q] for q in keys])
        p *= 3
    return keys, np.array(A), np.array(Sq), np.array(Tr)


def detrend(M: np.ndarray) -> np.ndarray:
    t = np.arange(len(M))
    X = np.vstack([np.ones_like(t), t]).T.astype(float)
    beta, *_ = np.linalg.lstsq(X, M, rcond=None)
    return M - X @ beta


for label, ctl in (("3^k", False), ("control", True)):
    keys, A, Sq, Tr = series(ctl)
    A, Sq, Tr = detrend(A), detrend(Sq), detrend(Tr)
    for j, q in enumerate(keys):
        rs, ses = corr_with_se(A[:, j], Sq[:, j])
        rt, set_ = corr_with_se(A[:, j], Tr[:, j])
        print(f"{label:8s} {q:8s} squaring r={rs:+.4f} (se {ses:.4f})  tripling r={rt:+.4f} (se {set_:.4f})"
              f"  sd(N)={A[:, j].std():.3f} sd(N^2)={Sq[:, j].std():.3f}", flush=True)
