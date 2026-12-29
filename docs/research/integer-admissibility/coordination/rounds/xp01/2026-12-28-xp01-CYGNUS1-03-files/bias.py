import itertools
import sys
sys.path.insert(0, ".")
from collections import Counter
from towerlib import make_step

N, TAIL = 10 ** 5, 2000
for sign in (1, -1):
    step = make_step(sign)
    groups, aper = Counter(), 0
    for z0 in itertools.product(range(-2, 3), repeat=4):
        if not any(z0):
            continue
        z, seen, word = z0, {}, []
        periodic = False
        for t in range(N):
            if z in seen:
                periodic = True
                break
            seen[z] = t
            z, o = step(z)
            if t >= N - TAIL:
                word.append(o)
        if periodic:
            continue
        w = "".join(map(str, word))
        per = next((p for p in range(1, 201) if w[p:] == w[:-p]), None)
        if per is None:
            aper += 1
            continue
        blk = w[:per]
        canon = min(blk[i:] + blk[:i] for i in range(per))
        groups[(per, canon.count("1"), canon)] += 1
    print(f"mu sign {sign:+d}: non-periodic with an eventually periodic tail word: {sum(groups.values())}, aperiodic tails: {aper}")
    for (per, ones, canon), n in groups.most_common():
        print(f"   period {per}, odd {ones}/{per} = {ones / per:.4f}, orbits {n}, word {canon if per <= 40 else canon[:40] + '...'}")
