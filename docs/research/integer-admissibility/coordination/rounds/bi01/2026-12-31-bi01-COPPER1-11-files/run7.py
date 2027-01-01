# BI01 COPPER1/11 run 7: a test of COPPER-11 (ledger, wave 9) at the seeds this wave found to be extremal.
# COPPER-11: for every j >= 6 and every odd N, among any ceil(0.64 j) consecutive numbers 3^t N some one has at least
# j/2 digit changes among its lowest j binary digits.  Convention of the wave 6 table: cells 0..j-1, cell i compares
# digit i with digit i-1, and digit -1 is 0 (so an odd number always has a change at cell 0).
# For each j in [40, 1500] and each seed in a short list: the largest count over t < D = ceil(0.64 j).
# Usage: python3 run7.py
def kappa(n, j):
    return bin((n ^ (n << 1)) & ((1 << j) - 1)).count("1")

seeds = [("1", lambda j: 1), ("-1", lambda j: (1 << j) - 1), ("3", lambda j: 3), ("-3", lambda j: (1 << j) - 3),
         ("5", lambda j: 5), ("-5", lambda j: (1 << j) - 5)]
fails = {name: [] for name, _ in seeds}
worst = (0.0, None)
for j in range(40, 1501):
    D = (16 * j + 24) // 25
    mod = 1 << j
    for name, f in seeds:
        x = f(j) % mod; best = 0
        for t in range(D):
            k = kappa(x, j)
            if k > best: best = k
            x = (3 * x) % mod
        if 2 * best < j:
            fails[name].append((j, best))
            gap = (j / 2 - best)
            if gap > worst[0]: worst = (gap, (name, j, best))
for name, _ in seeds:
    L = fails[name]
    print(f"seed {name:>2}: windows with every row below j/2: {len(L)} of 1461 values of j; first ten (j, largest row): {L[:10]}")
print("largest shortfall j/2 - (largest row):", worst)
# the check at small j against the wave 6 table: least window maximum was between j/2+1/2 and j/2+3/2 for j <= 39
for j in (16, 24, 32, 39):
    D = (16 * j + 24) // 25; mod = 1 << j; out = []
    for name, f in seeds[:2]:
        x = f(j) % mod; best = 0
        for t in range(D):
            best = max(best, kappa(x, j)); x = (3 * x) % mod
        out.append((name, best))
    print(f"j={j}: largest row for the seeds 1 and -1: {out}; j/2 = {j/2}")
