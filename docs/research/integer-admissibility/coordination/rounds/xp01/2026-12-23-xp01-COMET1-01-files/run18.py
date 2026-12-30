"""Run 18 (wave 4 reading): exact check of GALENA1/06 22:09 (second entry), the transfer for coprime bases (B, C).

tau = 1/(4BC), gamma = log_B C, L = floor(J/(4+4gamma+4/gamma)).
For each miss (d, i), 1 <= d <= L, ceil(J/2) <= i < J  (miss: ||a C^i / B^d|| < tau):
  a C^i = s mod B^d (signed), s = C^e v (C does not divide v), b = i - e,
  h = min(L, ord_B(a C^b - v)), g = least g with |v| < tau B^g, w = h - g + 1, A = (a C^b - v)/B^h.
Checks: (1) h >= d >= g, b >= L, b - w >= 0, e < w/gamma; (2) C does not divide A;
(3) for 0 <= t < w, 1 <= k <= w: if ||A B^t / C^k|| >= tau then ||a C^(b-k)/B^(h-t)|| >= tau,
    or k >= 2 and ||a C^(b-k+1)/B^(h-t)|| >= tau.
Exact integer arithmetic.
"""
import math, random

PAIRS = [(2, 3), (3, 2), (2, 5), (5, 2), (3, 4), (4, 3), (6, 5), (5, 6)]


def far(n, m, B, C):  # ||n/m|| >= 1/(4BC)
    f = n % m
    return 4 * B * C * min(f, m - f) >= m


def signed(x, m):
    x %= m
    return x - m if 2 * x > m else x


def ordB(x, B):
    k = 0
    while x % B == 0:
        x //= B; k += 1
    return k


random.seed(20261229)
grand = {}
for B, C in PAIRS:
    gam = math.log(C) / math.log(B)
    fails = {"1": 0, "2": 0, "3": 0}; nmiss = ncheck = 0
    for J in range(10, 61):
        L = math.floor(J / (4 + 4 * gam + 4 / gam))
        if L < 1:
            continue
        seeds = [a for a in random.sample(range(1, B ** 8), 40) if a % B]
        for a in seeds:
            for d in range(1, L + 1):
                for i in range(math.ceil(J / 2), J):
                    m = B ** d
                    if far(a * C ** i, m, B, C):
                        continue
                    nmiss += 1
                    s = signed(a * C ** i, m)
                    e = 0; v = s
                    while v % C == 0:
                        v //= C; e += 1
                    b = i - e
                    x = a * C ** b - v
                    h = min(L, ordB(x, B))
                    g = 0
                    while not (4 * B * C * abs(v) < B ** g):
                        g += 1
                    w = h - g + 1
                    if not (h >= d >= g and b >= L and b - w >= 0 and e < w / gam):
                        fails["1"] += 1
                        if fails["1"] <= 3:
                            print("fail1", B, C, J, a, d, i, e, b, h, g, w)
                        continue
                    A = x // B ** h
                    if A % C == 0:
                        fails["2"] += 1
                    for t in range(w):
                        for k in range(1, w + 1):
                            if far(A * B ** t, C ** k, B, C):
                                ncheck += 1
                                D = h - t
                                ok = far(a * C ** (b - k), B ** D, B, C) or (k >= 2 and far(a * C ** (b - k + 1), B ** D, B, C))
                                if not ok:
                                    fails["3"] += 1
                                    if fails["3"] <= 3:
                                        print("fail3", B, C, J, a, d, i, t, k)
    grand[(B, C)] = (nmiss, ncheck, fails)
    print((B, C), "misses", nmiss, "charges", ncheck, "failures", fails, flush=True)
print("all", grand)
