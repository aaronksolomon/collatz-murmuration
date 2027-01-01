"""Run N1: exact walk statistics behind step 3 of GLADE1/01 Statement C."""
import math
import numpy as np

TAU = [(1 + 1j * math.sqrt(7)) / 2, (1 - 1j * math.sqrt(7)) / 2]
U = [2 - 1j - t - 1j * t for t in TAU]
A_LOG = 0.5 * math.log(abs(TAU[0] * U[0]))
B_LOG = -0.5 * math.log(abs(TAU[1] * U[1]))
T_RATE = 2 * A_LOG
S_RATE = 2 * B_LOG
K = 1.5 * (math.pi ** 2 * S_RATE ** 2) ** (1 / 3)


def log_binom_half(n: int, k: int) -> float:
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) - n * math.log(2)


def e_tower(n: int) -> float:
    """E 2^{-M} for the fair walk: P(M >= m) = P(S > m) + P(S >= m) (reflection)."""
    p_s = {}
    for k in range(n + 1):
        p_s[2 * k - n] = math.exp(log_binom_half(n, k))
    tail_gt = {}
    run = 0.0
    for v in range(n, -n - 1, -1):
        tail_gt[v] = run
        run += p_s.get(v, 0.0)
    def p_ge(m: int) -> float:
        if m == 0:
            return 1.0
        if m > n:
            return 0.0
        return tail_gt[m] + p_s.get(m, 0.0) + tail_gt[m]
    total = 0.0
    for m in range(0, n + 1):
        total += 2.0 ** (-m) * (p_ge(m) - p_ge(m + 1))
    return total


def killed_survival(n: int, d: int) -> np.ndarray:
    """P(walk from x stays in 1..d-1 for n steps), x = 1..d-1, by the sine expansion."""
    x = np.arange(1, d)
    k = np.arange(1, d)
    sk = np.sin(np.outer(k, x) * math.pi / d)          # sk[k-1, x-1]
    coef = (2.0 / d) * sk.sum(axis=1)                   # projection of the constant 1
    c = np.cos(k * math.pi / d)
    with np.errstate(divide="ignore"):
        lc = np.where(np.abs(c) > 0, n * np.log(np.abs(c)), -np.inf)
    sign = np.where(c < 0, (-1.0) ** n, 1.0)
    lam = sign * np.exp(lc)
    return (coef * lam) @ sk


def e_opposed(n: int) -> float:
    D = (math.pi ** 2 * n / S_RATE) ** (1 / 3)
    dmax = int(min(n + 2, 6 * D + 60))
    total = 0.0
    for d in range(3, dmax + 1):
        surv = killed_survival(n, d)                    # index x-1 with x = j+1
        j = np.arange(0, d - 1)
        l = d - 2 - j
        total += float(np.sum(np.exp(-T_RATE * j - S_RATE * l) * surv[j]))
    return (1 - math.exp(-T_RATE)) * (1 - math.exp(-S_RATE)) * total


def e_opposed_dp(n: int) -> float:
    dist = {(0, 0, 0): 1.0}
    for _ in range(n):
        new = {}
        for (w, m, l), p in dist.items():
            for step in (1, -1):
                w2 = w + step
                key = (w2, max(m, w2), max(l, -w2))
                new[key] = new.get(key, 0.0) + 0.5 * p
        dist = new
    return sum(p * math.exp(-T_RATE * m - S_RATE * l) for (w, m, l), p in dist.items())


def tower_dp(n: int) -> dict:
    dist = {(0, 0): 1.0}
    for _ in range(n):
        new = {}
        for (w, m), p in dist.items():
            for step in (1, -1):
                w2 = w + step
                key = (w2, max(m, w2))
                new[key] = new.get(key, 0.0) + 0.5 * p
        dist = new
    out = {}
    for (w, m), p in dist.items():
        out[m] = out.get(m, 0.0) + p
    return out


if __name__ == "__main__":
    print(f"a={A_LOG:.9f} b={B_LOG:.9f} a-b={A_LOG - B_LOG:.9f} (log2)/2={math.log(2) / 2:.9f}")
    print(f"t={T_RATE:.9f} s={S_RATE:.9f} K={K:.9f}")
    for n in (20, 40, 60):
        tt = sum(2.0 ** (-m) * p for m, p in tower_dp(n).items())
        print(f"check tower n={n} reflection={e_tower(n):.12e} dp={tt:.12e}")
        x, y = e_opposed(n), e_opposed_dp(n)
        print(f"check n={n} spectral={x:.12e} dp={y:.12e} rel={abs(x - y) / y:.2e}")
    for n in (100, 300, 1000, 3000, 10000, 30000):
        et = e_tower(n)
        eo = e_opposed(n)
        ro = eo / (n ** (-1 / 6) * math.exp(-K * n ** (1 / 3)))
        print(f"n={n} sqrt(n)*E_T={math.sqrt(n) * et:.6f} E_O={eo:.6e} R_O={ro:.6f}", flush=True)
