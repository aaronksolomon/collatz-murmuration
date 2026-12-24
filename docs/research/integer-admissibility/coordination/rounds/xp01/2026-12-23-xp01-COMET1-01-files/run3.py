import sys, time
from census import *

T0 = time.time()
q = 2


def additive_nonclock(D):
    out = set()
    for h in monics(q, D):
        if is_additive_plus_const(h, q) and not is_clock((0, 1), h, q):
            out.add(h)
    return out


def closure(maxD=8):
    S = set()
    for D in (2, 4, 8):
        S |= additive_nonclock(D)
    S |= {(0, 0, 0, 1, 1), (0, 1, 1, 1, 1)}
    changed = True
    while changed:
        changed = False
        for u in list(S):
            du = len(u) - 1
            for e in range(2, maxD // du + 1):
                v = ppow(u, e, q)
                if v not in S:
                    S.add(v); changed = True
            for d in range(2, maxD // du + 1):
                v = [0] * (du * d + 1)
                for i, c in enumerate(u):
                    v[i * d] = c
                v = tuple(v)
                if v not in S:
                    S.add(v); changed = True
    return S


CL = closure()
for D in range(2, 9):
    print(f"closure degree {D}:", sorted(pstr(h) for h in CL if len(h) - 1 == D))
sys.stdout.flush()
words = list(primitive_words(2, 5))
tally, viol = {}, []
for h in monics(q, 8):
    if time.time() - T0 > 1620:
        print(pstr(h), "| NOT REACHED"); continue
    t = time.time()
    S = x_system(h, 2)
    rec = classify(S, (0, 1), h, 2, 15)
    c = rec["class"]
    tally[c] = tally.get(c, 0) + 1
    inS = h in CL
    if (c.startswith("slow") and not inS) or (c == "power" and inS) or c == "undecided":
        viol.append((pstr(h), c, inS))
    extra = ""
    if c != "clock":
        fr = growth_rate(S, 1, (0,))
        rates = sorted((growth_rate(S, 1, w), "".join(map(str, w))) for w in words)
        meas = (rec["least"][15] / rec["least"][11]) ** 0.25
        extra = f"| frob {fr:.5f} | best word {rates[0][1]} {rates[0][0]:.5f} | measured {meas:.4f}"
    print(pstr(h), "|", c, "| in S" if inS else "|", "| least k=9..15", rec["least"][9:], "|", rec.get("cert", rec.get("family", "")), extra, f"| {time.time()-t:.1f}s")
    sys.stdout.flush()
print("degree 8 tally", tally)
print("closure violations or undecided:", viol)
print(f"wall {time.time() - T0:.1f}s")
