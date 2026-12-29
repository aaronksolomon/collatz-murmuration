"""Run 14 (sampled continuation of run 13) (wave 3): conjecture H'' -- bases (x+c)^D - delta, D | q-1, over F_7 and F_13; Frobenius extremal?"""
import sys, time
from census import *

T0 = time.time()


def lift(c, D, delta, q):
    p = ppow((c, 1), D, q)
    return padd(p, ((-delta) % q,), q)


import random
for q, D, K, nsamp in ((13, 3, 3, None), (13, 4, 2, 24), (7, 6, 3, 5)):
    rate = (q - 1 + D) // D
    fam = []
    for c in range(1, q):
        for delta in range(1, q):
            fam.append(lift(c, D, delta, q))
    fam = sorted(set(fam))
    if nsamp is not None:
        random.seed(1000 * q + D)
        fam = random.sample([h for h in fam if not (q == 7 and D == 6 and h == (0, 1, 1, 1, 1, 1, 1))], nsamp)
    worst = []
    for h in fam:
        if time.time() - T0 > 1500:
            print(f"F_{q} D={D} {pstr(h)} | NOT REACHED"); continue
        S = x_system(h, q)
        if is_clock((0, 1), h, q):
            print(f"F_{q} D={D} {pstr(h)} | CLOCK (unexpected)"); continue
        lc = [t[0] for t in least_counts(S, K)]
        frob = family_counts(S, 1, (0,), K)
        ok = frob == [rate ** k for k in range(K + 1)]
        ext = lc[K] == rate ** K
        worst.append((lc[K] / rate ** K, pstr(h)))
        print(f"F_{q} D={D} {pstr(h)} | least {lc} | frob {frob} | H' {ok} | least==rate^K {ext}")
        sys.stdout.flush()
    worst.sort()
    print(f"F_{q} D={D}: {len(fam)} bases, rate {rate}; min least_K/rate^K = {worst[0]}")
    # controls: 12 other bases of degree D, seeded
    import random
    random.seed(q * 100 + D)
    ctrl = [h for h in monics(q, D) if h not in set(fam) and not is_clock((0, 1), h, q)]
    for h in random.sample(ctrl, min(12, len(ctrl))):
        S = x_system(h, q)
        frob = family_counts(S, 1, (0,), K)
        print(f"   control F_{q} D={D} {pstr(h)} | frob {frob} | Lucas law {frob == [rate ** k for k in range(K + 1)]}")
    sys.stdout.flush()
print(f"wall {time.time() - T0:.1f}s")
