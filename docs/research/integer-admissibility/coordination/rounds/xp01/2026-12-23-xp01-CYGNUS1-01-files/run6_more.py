import sys
from collections import Counter
import numpy as np
sys.path.insert(0, ".")
from z4 import deg, mul_lift, quotrem

STEPS, CAP, MAXDEG = 4000, 64, 7
M = 0b111

def step(X, mult):
    c = (X[0] & 1) + 2 * (X[1] & 1)
    odd = c in mult
    return quotrem(mul_lift(X, M) if odd else X, 0b10)[0], odd

for mult in ({0, 1}, {0, 2}):
    fates, first = Counter(), {}
    for a in range(1 << (MAXDEG + 1)):
        for b in range(1 << (MAXDEG + 1)):
            if a == 0 and b == 0:
                continue
            X, sdeg, seen, t, fate = (a, b), deg((a, b)), {}, 0, "undecided"
            while t < STEPS:
                if X in seen:
                    fate = "cycle"
                    break
                if deg(X) > CAP:
                    fate = "escape"
                    break
                seen[X] = t
                X = step(X, mult)[0]
                t += 1
            fates[fate] += 1
            if fate == "cycle":
                cyc, Y = [], X
                while True:
                    cyc.append(Y)
                    Y = step(Y, mult)[0]
                    if Y == X:
                        break
                key = min(cyc)
                if key not in first or first[key][0] > sdeg:
                    first[key] = (sdeg, len(cyc))
    by = [sum(1 for v in first.values() if v[0] <= l) for l in range(MAXDEG + 1)]
    print(f"multiply on {sorted(mult)}: fates {dict(fates)}; distinct cycles {len(first)}; by start degree {by}; "
          f"lengths {dict(sorted(Counter(v[1] for v in first.values()).items())[:12])}")
    sys.stdout.flush()

# (b) h = x^2 + x over Z/8
Mod, N, d = 8, 1 << 13, 2
hlow = np.array([0, 1], dtype=np.int64)
L = N // d + 4
C = np.zeros((L, d), dtype=np.int64)
C[0, 0] = 1
tot = np.zeros(N, dtype=np.int64)
for n in range(1, N):
    a = C[:, d - 1].copy()
    C[:, 1:] = C[:, :-1]
    C[:, 0] = 0
    C -= a[:, None] * hlow
    C[1:, 0] += a[:-1]
    C %= Mod
    tot[n] = C.any(axis=1).sum()
at = [int(tot[1 << k]) for k in range(13)]
least = [int(tot[1 << k: min(1 << (k + 1), N)].min()) for k in range(13)]
print("x^2+x mod 8, count at 2^k:", at)
print("least on [2^k,2^(k+1)):", least)
for name, s in (("at", at), ("least", least)):
    diffs, row = [], s
    for _ in range(4):
        row = [row[i + 1] - row[i] for i in range(len(row) - 1)]
        diffs.append(row)
    print(name, "differences 1..4:", diffs)
