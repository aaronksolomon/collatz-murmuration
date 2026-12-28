# BI01 COPPER1/08 run 1.  Proof checks: the run calculus cut off at digit j (blocks), Theorem S_j, Corollary W_j,
# and the steward's claim that no cell is the bottom of a run in both M and 3M (CLDC1/05 section 3.2).
import random, math
random.seed(20261229)
TH = math.log2(3)
def e(n, i): return ((n >> i) & 1) ^ (((n >> (i - 1)) & 1) if i > 0 else 0)
def blocks(n, j):
    """maximal blocks [g, w) of cells in [1, j) without a change; w = j means the block reaches the cutoff."""
    out = []; i = 1
    while i < j:
        if e(n, i) == 0:
            g = i
            while i < j and e(n, i) == 0: i += 1
            out.append((g, i))
        else: i += 1
    return out
def kap(n, j): return sum(e(n, i) for i in range(j))
seeds = [1, 3, 5, 7, 11, 13, 85, 341, 1365]
for a in (9, 17, 33, 65): seeds += [(1 << a) + 1, (1 << a) - 1, ((1 << a) + 1) // 3]
for bits in list(range(2, 91, 2)) * 2: seeds.append(random.getrandbits(bits) | 1 | (1 << (bits - 1)))
JS = (2, 3, 4, 6, 9, 14, 22, 35, 56); M = 44
cnt = dict(identity=0, step=0, S=0, W=0); fail = dict(identity=0, step=0, S=0, W=0); minS = 1e9; minW = 1e9
for N in seeds:
    rows = [N * 3 ** t for t in range(M)]
    for j in JS:
        K = [kap(x, j) for x in rows]; B = [blocks(x, j) for x in rows]
        birth = [dict() for _ in range(M)]          # block (g, w) -> row of birth of its lineage
        for b in B[0]: birth[0][b] = 0
        for t in range(M):
            cnt['identity'] += 1
            if j != K[t] + sum(w - g for g, w in B[t]): fail['identity'] += 1
        for t in range(1, M):
            prev = {w: g for g, w in B[t - 1]}; x = rows[t - 1]
            for g, w in B[t]:
                cnt['step'] += 1
                if w in prev:
                    if g - prev[w] not in (1, 2): fail['step'] += 1
                    birth[t][(g, w)] = birth[t - 1][(prev[w], w)]
                else:
                    if not all(e(x, i) == 1 for i in range(g, w)): fail['step'] += 1
                    birth[t][(g, w)] = t
        for k in range(M - 1):
            for m in range(k + 1, M):
                om = sum(1 for b in B[m] if birth[m][b] <= k)
                acc = sum(max(0.0, K[i] - TH * (m - 1 - i)) for i in range(k, m))
                sl = K[m] + acc - K[k] - om * (TH * (m - k) - 1)
                cnt['S'] += 1
                if sl < -1e-9: fail['S'] += 1
                minS = min(minS, sl)
                T = max(K[k:m + 1]); X = min(TH * (m - k), j)
                bound = TH * (math.sqrt(2 * X / TH + 2) - 1.5)
                cnt['W'] += 1
                if T < bound - 1e-9: fail['W'] += 1
                minW = min(minW, T - bound)
print("# run1: checks (count, failures)")
for k in cnt: print(f"{k:9s} {cnt[k]:9d} {fail[k]:6d}")
print(f"least slack of Theorem S_j: {minS:.4f}; least margin of Corollary W_j: {minW:.4f}")
bad = 0; tested = 0
for Mv in range(1, 1 << 16):
    L = (3 * Mv).bit_length()
    for g in range(1, L + 3):
        tested += 1
        if e(Mv, g - 1) == 1 and e(Mv, g) == 0 and e(3 * Mv, g - 1) == 1 and e(3 * Mv, g) == 0: bad += 1
print(f"cells that are the bottom of a block in both M and 3M, M < 2^16: {bad} of {tested} cells tested")
