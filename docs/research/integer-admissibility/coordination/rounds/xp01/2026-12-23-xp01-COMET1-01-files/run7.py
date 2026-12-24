import sys, time
from census import *

T0 = time.time()


def translate(a):
    """a(x+1) over F_2."""
    r = ()
    for c in reversed(a):
        r = padd(pmul(r, (1, 1), 2), (c,) if c else (), 2)
    return r


seen = set()
tally = {}
undec = []
for D, gdegs in ((2, (2, 3)), (3, (2, 3, 4)), (4, (2, 3, 4))):
    for h in monics(2, D):
        for dg in gdegs:
            for g in monics(2, dg):
                if not pdivmod(g, h, 2)[1]:
                    continue
                key = min(((g, h), (translate(g), translate(h))))
                if key in seen:
                    continue
                seen.add(key)
                if time.time() - T0 > 1620:
                    print(pstr(g), "|", pstr(h), "| NOT REACHED"); continue
                t = time.time()
                S = pair_system(g, h, 2)
                rec = classify(S, g, h, 2, 13, max_rows=4000)
                c = rec["class"]
                tally[(D, dg, c)] = tally.get((D, dg, c), 0) + 1
                if c == "undecided":
                    undec.append((pstr(g), pstr(h)))
                print(f"g={pstr(g)} | h={pstr(h)} | {c} | least k=8..13 {rec['least'][8:]} | {rec.get('cert', rec.get('family', ''))} | {time.time()-t:.1f}s")
                sys.stdout.flush()
for k in sorted(tally):
    print("tally", k, tally[k])
print("undecided:", undec)
print(f"wall {time.time() - T0:.1f}s")
