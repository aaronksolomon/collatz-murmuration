#!/usr/bin/env python3
from math import gcd

N_MAX = 50
MAX_DIM = 18

def v_p(x, p):
    if x == 0:
        return 10**9
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v

def best_subset_below(weights, target):
    # exact DP, keeping one mask for each reachable sum <= target
    dp = {0: 0}
    for i, w in enumerate(weights):
        additions = {}
        bit = 1 << i
        for s, mask in dp.items():
            ns = s + w
            if ns <= target and ns not in dp and ns not in additions:
                additions[ns] = mask | bit
        dp.update(additions)
    if target in dp:
        return ("hit", target, dp[target])
    best = max(s for s in dp if s < target)
    return ("miss", best, dp[best])

rows = 0
cubes = 0
pin_compatible = 0

for n in range(3, N_MAX + 1):
    for u in range(2, n):
        z = n - u
        if not (0 < z < u) or gcd(u, z) != 1:
            continue
        D = (1 << n) - 3**u
        if D <= 1:
            continue
        U = [(t*z)//u for t in range(u+1)]
        rho = sum((1 << (t + U[t])) * 3**(u-1-t) for t in range(u))
        qmax = (rho - 1)//D
        xstar = qmax - ((qmax - 3) % 4)
        if xstar <= 0:
            continue
        num = rho - D*xstar
        if num % 4:
            raise AssertionError("ground not integral")
        G = num//4
        Wnum = rho - (3**u - 2**u)
        if Wnum % 4:
            raise AssertionError("ambient mass not integral")
        W = Wnum//4
        if not (0 < G < D):
            continue
        rows += 1

        rises = [t for t in range(1, u) if U[t] - U[t-1] == 1]
        theta = {
            t: (1 << (t + U[t] - 3)) * 3**(u-t-1)
            for t in rises
        }

        jmax = (W - G - 1)//D
        for j in range(max(-1, jmax) + 1):
            T = G + j*D
            if not (0 < T < W):
                continue
            for ip, p in enumerate(rises):
                for iq in range(ip+1, len(rises)):
                    q = rises[iq]
                    opts = rises[ip+1:iq]
                    dim = len(opts)
                    if not (2 <= dim <= MAX_DIM):
                        continue
                    cubes += 1
                    base = theta[p] + theta[q]
                    maxmass = base + sum(theta[t] for t in opts)
                    if not (base < T < maxmass):
                        continue

                    # Exact first endpoint shell: all cube members have same
                    # residue modulo 2^(v+1), not merely same valuation.
                    v = (p*n)//u - 3
                    if v < 0:
                        continue
                    mod2 = 1 << (v+1)
                    if (T - base) % mod2 != 0 or v_p(T,2) != v:
                        continue

                    # Exact rear endpoint shell for height-one last support.
                    h = u-q-1
                    if h < 0:
                        continue
                    mod3 = 3**(h+1)
                    if (T - base) % mod3 != 0 or v_p(T,3) != h:
                        continue
                    pin_compatible += 1

                    weights = [theta[t] for t in opts]
                    delta = T - base
                    status, bestsum, mask = best_subset_below(weights, delta)
                    if status == "hit":
                        continue
                    remaining = [i for i in range(dim) if not (mask >> i) & 1]
                    # At a maximal-below cube point, every remaining cover crosses.
                    r = len(remaining)
                    if r < 2:
                        continue

                    bestmass = base + bestsum
                    e = T - bestmass
                    remweights = [weights[i] for i in remaining]
                    g = 0
                    for w in remweights:
                        g = gcd(g, w)

                    chosen = [opts[i] for i in range(dim) if (mask >> i) & 1]
                    print("FOUND")
                    print(f"n={n} u={u} z={z} D={D} G={G} W={W} j={j} T={T} xstar={xstar}")
                    print(f"p={p} q={q} optional={opts} dim={dim}")
                    print(f"base={base} maxmass={maxmass} v2={v} v3={h}")
                    print(f"bestmass={bestmass} e={e} chosen={chosen}")
                    print(f"remaining={ [opts[i] for i in remaining] } remaining_weights={remweights} r={r} gcd={g}")
                    print(f"rows_checked={rows} cubes_checked={cubes} pin_compatible={pin_compatible}")
                    raise SystemExit(0)

print("NO_HIT")
print(f"rows_checked={rows} cubes_checked={cubes} pin_compatible={pin_compatible}")
