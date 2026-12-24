import sys, time
from census import *

T0 = time.time()


def compose(A, B, q):
    r = ()
    for c in reversed(A):
        r = padd(pmul(r, B, q), (c,) if c else (), q)
    return r


def closure_q(q, maxD):
    S = set()
    for D in range(2, maxD + 1):
        for h in monics(q, D):
            if is_additive_plus_const(h, q) and not is_clock((0, 1), h, q):
                S.add(h)
    k = 1
    while q ** k <= maxD:
        D = q ** k
        for a in range(1, q):
            S.add(pmul((0, 1), ppow((a, 1), D - 1, q), q))
            S.add(pmul(ppow((0, 1), D - 1, q), (a, 1), q))
        k += 1
    additive = [h for D in range(2, maxD + 1) for h in monics(q, D) if is_additive_plus_const(h, q) and h[0] == 0]
    changed = True
    while changed:
        changed = False
        for u in list(S):
            du = len(u) - 1
            new = [ppow(u, e, q) for e in range(2, maxD // du + 1)]
            new += [compose(u, tuple([0] * d + [1]), q) for d in range(2, maxD // du + 1)]
            new += [compose(u, B, q) for B in additive if du * (len(B) - 1) <= maxD]
            for v in new:
                if v not in S and len(v) - 1 <= maxD:
                    S.add(v); changed = True
    return S


print("== (a) F_3 and F_5, multiplier x")
for q, Ks in ((3, {2: 10, 3: 9, 4: 8}), (5, {2: 6, 3: 5})):
    CL = closure_q(q, max(Ks))
    for D in Ks:
        print(f"F_{q} degree {D} closure:", sorted(pstr(h) for h in CL if len(h) - 1 == D))
    sys.stdout.flush()
    wl = 3 if q == 3 else 2
    words = list(primitive_words(q, wl))
    for D, K in Ks.items():
        tally, viol = {}, []
        for h in monics(q, D):
            if time.time() - T0 > 1100:
                print(pstr(h), "| NOT REACHED"); continue
            t = time.time()
            S = x_system(h, q)
            rec = classify(S, (0, 1), h, q, K)
            c = rec["class"]
            if c == "undecided":
                sl = find_slow(S, word_len=wl)
                if sl is not None:
                    c = f"slow-{sl[0]}"; rec["family"] = sl
            tally[c] = tally.get(c, 0) + 1
            inS = h in CL
            if (c.startswith("slow") and not inS) or (c == "power" and inS) or c == "undecided":
                viol.append((pstr(h), c, inS))
            extra = ""
            if c != "clock":
                fr = growth_rate(S, 1, (0,))
                rates = sorted((growth_rate(S, 1, w), "".join(map(str, w))) for w in words)
                extra = f"| frob {fr:.5f} | best word {rates[0][1]} {rates[0][0]:.5f} | measured {(rec['least'][K] / max(rec['least'][K-2],1)) ** 0.5:.4f}"
            print(f"F_{q}", pstr(h), "|", c, "| in S" if inS else "|", f"| least k={K-5}..{K}", rec["least"][K - 5:], "|", rec.get("cert", rec.get("family", "")), extra, f"| {time.time()-t:.1f}s")
            sys.stdout.flush()
        print(f"F_{q} degree {D} tally", tally, "| closure violations or undecided:", viol)
        sys.stdout.flush()

print("== (b) degree-9 bases below the 6/5 rate")
for h in ((1, 1, 0, 0, 0, 0, 0, 0, 0, 1), (0, 1, 0, 0, 0, 0, 0, 0, 0, 1), (0, 0, 0, 0, 0, 0, 0, 0, 1, 1)):
    S = x_system(h, 2)
    done = False
    tb = time.time()
    for (p, r) in ((9, 8), (11, 10), (21, 20)):
        for scale, cap in ((36, 2), (72, 3)):
            if done or time.time() - tb > 360 or time.time() - T0 > 1620:
                continue
            res = power_certificate(S, p, r, scale=scale, cap=cap, max_rows=12000)
            if res is not None and res[1] > 0:
                print(pstr(h), f"| POWER at rate {p}/{r}, scale {scale}, cap {cap}, {len(res[0])} rows, constant {res[1]}, closure rechecked")
                done = True
            else:
                print(pstr(h), f"| no certificate at {p}/{r}, scale {scale}, cap {cap}")
            sys.stdout.flush()
print(f"wall {time.time() - T0:.1f}s")
