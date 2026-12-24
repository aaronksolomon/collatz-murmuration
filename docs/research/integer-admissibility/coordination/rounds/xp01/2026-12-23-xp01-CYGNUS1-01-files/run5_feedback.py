import cmath
import math
import sys
from collections import Counter
sys.path.insert(0, ".")
from z4 import deg, mul_lift, quotrem

STEPS, CAP, MAXDEG, FREQ = 4000, 64, 7, 200
M = 0b111
RULES = {"T~ (no feedback, multiply on 1,3)": {1, 3},
         "T-flat (low XOR high, multiply on 1,2)": {1, 2},
         "T-natural (high bit, multiply on 2,3)": {2, 3}}

def step(X, mult):
    c = (X[0] & 1) + 2 * (X[1] & 1)
    odd = c in mult
    Y = mul_lift(X, M) if odd else X
    return quotrem(Y, 0b10)[0], odd

for name, mult in RULES.items():
    fates = Counter()
    first = {}
    odd_tot = odd_n = 0
    for a in range(1 << (MAXDEG + 1)):
        for b in range(1 << (MAXDEG + 1)):
            if a == 0 and b == 0:
                continue
            X, sdeg = (a, b), deg((a, b))
            seen, t, oc, fate = {}, 0, 0, "undecided"
            while t < STEPS:
                if X in seen:
                    fate = "cycle"
                    break
                if deg(X) > CAP:
                    fate = "escape"
                    break
                seen[X] = t
                X, o = step(X, mult)
                if t < FREQ:
                    oc += o
                t += 1
            fates[fate] += 1
            odd_tot += oc
            odd_n += min(t, FREQ)
            if fate == "cycle":
                cyc, Y = [], X
                while True:
                    cyc.append(Y)
                    Y = step(Y, mult)[0]
                    if Y == X:
                        break
                key = min(cyc)
                if key not in first or first[key][0] > sdeg:
                    first[key] = (sdeg, len(cyc), max(deg(z) for z in cyc))
    by = [sum(1 for v in first.values() if v[0] <= l) for l in range(MAXDEG + 1)]
    lens = Counter(v[1] for v in first.values())
    print(f"{name}: fates {dict(fates)}; rule frequency {odd_tot / odd_n:.4f}; distinct cycles {len(first)}; "
          f"reached from starts of degree <= l, l=0..{MAXDEG}: {by}; cycle lengths {dict(sorted(lens.items())[:14])}"
          f"{' ...' if len(lens) > 14 else ''}; largest cycle degree {max((v[2] for v in first.values()), default=None)}")
    sys.stdout.flush()

print("# (b) Archimedean growth exponents per step, rule frequency 1/2, R_j = Z[alpha], alpha^j = -2")
for j in range(1, 9):
    ex = []
    for k in range(j):
        al = 2 ** (1 / j) * cmath.exp(1j * math.pi * (2 * k + 1) / j)
        ex.append(0.5 * math.log(abs(1 + al + al * al)) - math.log(2) / j)
    print(f"j={j}: max {max(ex):+.4f}, min {min(ex):+.4f}, mean {sum(ex) / j:+.4f}")
