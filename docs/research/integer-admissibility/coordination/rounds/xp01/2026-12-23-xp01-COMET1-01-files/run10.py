"""Run 10: XP-C3 on degree-5 bases over F_2, multipliers of degree 2 and 3, by the pair substitution D''."""
import re, sys, time
from multiprocessing import Pool
from census import *

T0 = time.time()
XCLS = {}
for line in open("run1.out"):
    m = re.match(r"(x\^5\S*) \| (\S+)", line)
    if m:
        XCLS[m.group(1)] = m.group(2).split("-")[0]


def translate(a):
    r = ()
    for c in reversed(a):
        r = padd(pmul(r, (1, 1), 2), (c,) if c else (), 2)
    return r


def work(pair):
    g, h = pair
    if time.time() - T0 > 1620:
        return pstr(g), pstr(h), "NOT REACHED", ""
    t = time.time()
    S = pair_system(g, h, 2)
    rec = classify(S, g, h, 2, 11, max_rows=3000)
    c = rec["class"]
    if c == "undecided":
        res = power_certificate(S, 9, 8, max_rows=3000)
        if res is not None and res[1] > 0:
            c, rec["cert"] = "power", ("9/8", len(res[0]), str(res[1]))
    return pstr(g), pstr(h), c, f"least k=6..11 {rec['least'][6:]} | {rec.get('cert', rec.get('family', ''))} | {time.time()-t:.1f}s"


if __name__ == "__main__":
    pairs, seen = [], set()
    for h in monics(2, 5):
        for dg in (2, 3):
            for g in monics(2, dg):
                key = min(((g, h), (translate(g), translate(h))))
                if key not in seen:
                    seen.add(key)
                    pairs.append(key)
    print("pairs", len(pairs)); sys.stdout.flush()
    tally, viol = {}, []
    with Pool(2) as pool:
        for gs, hs, c, info in pool.imap(work, pairs, chunksize=2):
            xc = XCLS.get(hs, "?")
            tally[(c.split("-")[0], xc)] = tally.get((c.split("-")[0], xc), 0) + 1
            if c not in ("clock",) and c.split("-")[0] != xc:
                viol.append((gs, hs, c, xc))
            print(f"g={gs} | h={hs} | {c} | x-class {xc} | {info}")
            sys.stdout.flush()
    print("tally (pair class, class of x in the same base):", tally)
    print("XP-C3 violations (non-clock pair whose class differs from x's):", viol)
    print(f"wall {time.time() - T0:.1f}s")
