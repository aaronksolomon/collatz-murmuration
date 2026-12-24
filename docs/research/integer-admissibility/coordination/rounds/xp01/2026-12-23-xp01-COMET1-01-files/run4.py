import sys, time
from census import *

T0 = time.time()
print("== (b) degree-8 additive bases left by run 3")
for h in ((0, 1, 0, 0, 1, 0, 0, 0, 1), (1, 1, 0, 0, 1, 0, 0, 0, 1), (0, 1, 1, 0, 0, 0, 0, 0, 1), (1, 1, 1, 0, 0, 0, 0, 0, 1)):
    S = x_system(h, 2)
    r = find_slow(S, prefix_bound=64, word_len=3, maxdeg=3, periods=(1, 2, 3, 4, 6, 8, 12, 16))
    print(pstr(h), "|", r); sys.stdout.flush()
print("== (a) degree 9")
words = list(primitive_words(2, 5))
tally, slow = {}, []
for h in monics(2, 9):
    if time.time() - T0 > 1620:
        print(pstr(h), "| NOT REACHED"); continue
    t = time.time()
    S = x_system(h, 2)
    rec = classify(S, (0, 1), h, 2, 14)
    c = rec["class"]
    tally[c] = tally.get(c, 0) + 1
    if c not in ("power", "clock"):
        slow.append((pstr(h), c))
    extra = ""
    if c != "clock":
        fr = growth_rate(S, 1, (0,))
        rates = sorted((growth_rate(S, 1, w), "".join(map(str, w))) for w in words)
        meas = (rec["least"][14] / rec["least"][10]) ** 0.25
        extra = f"| frob {fr:.5f} | best word {rates[0][1]} {rates[0][0]:.5f} | measured {meas:.4f}"
    print(pstr(h), "|", c, "| least k=8..14", rec["least"][8:], "|", rec.get("cert", rec.get("family", "")), extra, f"| {time.time()-t:.1f}s")
    sys.stdout.flush()
print("degree 9 tally", tally)
print("not power or clock:", slow)
print(f"wall {time.time() - T0:.1f}s")
