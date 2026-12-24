import sys, time
from census import *

T0 = time.time()
words = list(primitive_words(2, 5))
for D in (6, 7):
    tally = {}
    for h in monics(2, D):
        if time.time() - T0 > 1620:
            print(pstr(h), "| NOT REACHED"); continue
        t = time.time()
        S = x_system(h, 2)
        rec = classify(S, (0, 1), h, 2, 16)
        c = rec["class"]
        tally[c] = tally.get(c, 0) + 1
        extra = ""
        if c != "clock":
            fr = growth_rate(S, 1, (0,))
            rates = sorted((growth_rate(S, 1, w), "".join(map(str, w))) for w in words)
            meas = (rec["least"][16] / rec["least"][12]) ** 0.25
            extra = f"| frob {fr:.5f} | best word {rates[0][1]} {rates[0][0]:.5f} | measured {meas:.4f} | argmin16 {bin(rec['argmin'][16])[2:]}"
        print(pstr(h), "|", c, "| least k=10..16", rec["least"][10:], "|", rec.get("cert", rec.get("family", "")), extra, f"| {time.time()-t:.1f}s")
        sys.stdout.flush()
    print(f"degree {D} tally", tally); sys.stdout.flush()
print(f"wall {time.time() - T0:.1f}s")
