import random, sys, time
from census import *

T0 = time.time()
random.seed(1)
print("== (a) substitution for multiplier x against direct computation")
for q, Ds, nmax in ((2, (2, 3, 4, 5), 512), (3, (2, 3), 200), (5, (2, 3), 200)):
    bad = tot = 0
    for D in Ds:
        for h in monics(q, D):
            S = x_system(h, q)
            for n in range(1, nmax):
                tot += 1
                if S.count(n) != direct_count((0, 1), h, n, q):
                    bad += 1
    print(f"F_{q} degrees {Ds}: {tot} comparisons, {bad} disagreements")
print("== (b) pair substitution against direct computation")
for q, Ds, nmax in ((2, (2, 3, 4), 130), (3, (2,), 60)):
    bad = tot = 0
    for D in Ds:
        for h in monics(q, D):
            for dg in range(1, D + 2):
                for g in monics(q, dg):
                    S = pair_system(g, h, q)
                    if q == 2:
                        dc = f2_direct_counts(g, h, nmax)
                        # the fast route is itself checked against the generic one on a sample
                        for n in (1, 2, 3, 7, 30):
                            assert dc[n - 1] == direct_count(g, h, n, q)
                    else:
                        dc = [direct_count(g, h, n, q) for n in range(1, nmax)]
                    for n in range(1, nmax):
                        tot += 1
                        if S.count(n) != dc[n - 1]:
                            bad += 1
    print(f"F_{q} degrees {Ds}: {tot} comparisons, {bad} disagreements")
sys.stdout.flush()
print("== (c) degree 2-5 over F_2, multiplier x")
tally = {}
for D in (2, 3, 4, 5):
    for h in monics(2, D):
        S = x_system(h, 2)
        rec = classify(S, (0, 1), h, 2, 16)
        c = rec["class"]
        tally[c] = tally.get(c, 0) + 1
        print(pstr(h), "|", c, "| least k=12..16", rec["least"][12:], "|", rec.get("cert", rec.get("family", "")))
        sys.stdout.flush()
print("tally", tally)
S = x_system((1, 1, 0, 1), 2)
print("x^3+x+1 least k=0..16:", least_counts(S, 16) and [t[0] for t in least_counts(S, 16)])
print(f"wall {time.time() - T0:.1f}s")
