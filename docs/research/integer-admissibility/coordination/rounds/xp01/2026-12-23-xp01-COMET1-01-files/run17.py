"""Run 17 (wave 4 reading): exact check of the converse covering (GALENA1/06 22:08, COPPER1/09 22:19).

For B, l = ceil(theta B), L = floor(B/8), units r, every miss (d, i) with 1 <= d <= L, ceil(l/2) <= i < l:
  write 2^i r = Q 3^d + s, 0 < |s| < 3^d/4, s = 2^e u (u odd), b = i - e,
  h = min(L, nu_3(2^b r - u)), g = floor(log_3(4|u|)) + 1, w = h - g + 1, A = (2^b r - u)/3^h.
Check (1) h >= d >= g, e < theta w, b - w >= 0; (2) A odd and positive;
(3) pointwise charge: for 0 <= t < ceil(0.64 w), 1 <= k <= w, if A 3^t has a change at cell k-1 (frac(A3^t/2^k) in [1/4,3/4))
    then the dual cell (depth h-t, time b-k) is a hit, or k >= 2 and (h-t, b-k+1) is a hit,
    where a hit at (depth D, time T) means frac(2^T r / 3^D) in [1/4, 3/4).
Exact rational arithmetic (integers).
"""
import math, random, sys, time

T0 = time.time()
theta = math.log2(3)


def nu3(x):
    x = abs(x); k = 0
    while x % 3 == 0:
        x //= 3; k += 1
    return k


def mid(num, den):  # frac(num/den) in [1/4, 3/4)
    f = num % den
    return den <= 4 * f < 3 * den


def signed(x, m):
    x %= m
    return x - m if 2 * x > m else x


random.seed(20261229)
fails = {"1": 0, "2": 0, "3": 0}
nmiss = ncheck = 0
for B in range(8, 41):
    l = math.ceil(theta * B); L = B // 8
    units = [r for r in random.sample(range(1, 3 ** min(B, 12)), 60) if r % 3]
    for r in units:
        for d in range(1, L + 1):
            for i in range(math.ceil(l / 2), l):
                s = signed(pow(2, i) * r, 3 ** d)
                if not (0 < 4 * abs(s) < 3 ** d):
                    continue
                nmiss += 1
                e = 0; u = s
                while u % 2 == 0:
                    u //= 2; e += 1
                b = i - e
                h = min(L, nu3(2 ** b * r - u))
                g = 1
                while 3 ** g <= 4 * abs(u):
                    g += 1
                w = h - g + 1
                if not (h >= d >= g and e < theta * w and b - w >= 0):
                    fails["1"] += 1; continue
                A = (2 ** b * r - u) // 3 ** h
                if not (A % 2 == 1 and A > 0 and A * 3 ** h == 2 ** b * r - u):
                    fails["2"] += 1
                for t in range(math.ceil(0.64 * w)):
                    n = A * 3 ** t
                    for k in range(1, w + 1):
                        if mid(n, 2 ** k):
                            ncheck += 1
                            D = h - t
                            ok = mid(2 ** (b - k) * r, 3 ** D) or (k >= 2 and mid(2 ** (b - k + 1) * r, 3 ** D))
                            if not ok:
                                fails["3"] += 1
                                if fails["3"] <= 5:
                                    print("charge failure", B, r, d, i, t, k)
    print(f"B={B} done, misses so far {nmiss}, charges checked {ncheck}, failures {fails}", flush=True)
print(f"total misses {nmiss}, charges {ncheck}, failures {fails}, wall {time.time()-T0:.1f}s")
