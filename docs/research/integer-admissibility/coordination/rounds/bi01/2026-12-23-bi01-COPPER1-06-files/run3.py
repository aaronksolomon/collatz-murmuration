"""BI01 COPPER1 wave 4 run 3: the standardised tilt of the binary digits under squaring and tripling."""
import math
import random
import numpy as np

KMAX, K0 = 10000, 100


def tilt_and_mp(x: int) -> tuple[float, float]:
    b = np.frombuffer(bin(x)[:1:-1].encode(), dtype=np.uint8) - 48
    n = len(b)
    w = np.arange(n) - (n - 1) / 2
    t = float(((2.0 * b - 1.0) * w).sum() / math.sqrt(float((w * w).sum())))
    s = int(b.sum())
    mp = float((b * np.arange(n)).sum() / (n * s))
    return t, mp


def series(gen):
    T, T2, T3, P, P2 = [], [], [], [], []
    for N in gen:
        t, p = tilt_and_mp(N)
        t2, p2 = tilt_and_mp(N * N)
        t3, _ = tilt_and_mp(3 * N)
        T.append(t); T2.append(t2); T3.append(t3); P.append(p); P2.append(p2)
    return map(np.array, (T, T2, T3, P, P2))


def powers(a):
    N = 1
    for k in range(1, KMAX + 1):
        N *= a
        if k >= K0:
            yield N


def randoms(seed):
    rng = random.Random(seed)
    N = 1
    for k in range(1, KMAX + 1):
        N *= 3
        if k >= K0:
            n = N.bit_length()
            yield rng.getrandbits(n - 2) << 1 | 1 | (1 << (n - 1))


def c(a, b):
    return float(np.corrcoef(a, b)[0, 1])


for name, gen in [("3^k", powers(3)), ("5^k", powers(5)), ("7^k", powers(7))] + [(f"control seed {s}", randoms(s)) for s in (1, 2, 3, 4, 5)]:
    T, T2, T3, P, P2 = series(gen)
    q = len(T) // 4
    quarters = [c(T[i * q:(i + 1) * q], T2[i * q:(i + 1) * q]) for i in range(4)]
    print(f"{name:15s} tilt: squaring {c(T, T2):+.4f} quarters {[round(v, 4) for v in quarters]} tripling {c(T, T3):+.4f} | sd of tilt {T.std():.4f} | mean place (unstandardised) squaring {c(P, P2):+.4f}")
