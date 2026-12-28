# COBALT1 wave 2 runs 5, 6: exits of a norm cut captured by cycles lying wholly above it.
import sys, csv, time
eps = int(sys.argv[1]); label = "pp" if eps == 1 else "pm"
def norm(z): return z[0]*z[0] + z[0]*z[1] + 2*z[1]*z[1]
def step(z, eps):
    a, b = z
    if a & 1 == 0: return (a // 2 + b, -(a // 2))
    a2 = eps * (-a + 2 * b) + 1; b2 = eps * (-a - 2 * b)
    return (a2 // 2 + b2, -(a2 // 2))
cyc = {}
for r in csv.DictReader(open("../2026-12-27-fm01-GORGE1-02-files/cycles.csv")):
    if r["map"] == label and r["min"] not in ("", "0") and r["n"] != "": cyc[(int(r["a"]), int(r["b"]))] = (int(r["min"]), int(r["n"]))
print("eps=%+d cycles in the named list: %d" % (eps, len(cyc)))
CAP = 6 * 10 ** 6
for d in (12, 14, 16):
    C = 2 ** d; t0 = time.time(); above = {z: v for z, v in cyc.items() if v[0] > C}
    src = []
    B = int((C * 4 / 7) ** 0.5) + 2
    for b in range(-B, B + 1):
        A = int(C ** 0.5) + abs(b) + 2
        for a in range(-A, A + 1):
            if a & 1 and norm((a, b)) <= C and norm(step((a, b), eps)) > C: src.append((a, b))
    memo = {}; res = {"returned": 0, "open": 0, "unrun": 0}; cap_by = {}; longest_ret = 0
    for z in src:
        if time.time() - t0 > 540: res["unrun"] += 1; continue
        cur = step(z, eps); k = 0; marks = []; fate = None
        while k < CAP:
            if cur[0] & 255 == 0:
                f = memo.get(cur)
                if f is not None: fate = f; break
                marks.append(cur)
            if cur in above: fate = cur; break
            a, b = cur
            if a * a + a * b + 2 * b * b <= C: fate = "returned"; longest_ret = max(longest_ret, k); break
            cur = step(cur, eps); k += 1
        if fate is None: fate = "open"
        for mk in marks: memo[mk] = fate
        if isinstance(fate, tuple): cap_by[fate] = cap_by.get(fate, 0) + 1
        else: res[fate] += 1
    ncap = sum(cap_by.values())
    print("cut 2^%d: exits %d ; returned %d ; captured above the cut %d (%.5f) ; open at %d steps %d ; not run %d ; %.0f s" % (d, len(src), res["returned"], ncap, ncap / len(src), CAP, res["open"], res["unrun"], time.time() - t0))
    print("   by cycle (least point, least norm, length): exits:", sorted(((z, above[z][0], above[z][1], c) for z, c in cap_by.items()), key=lambda t: t[1]))
    print("   cycles of the list lying wholly above the cut: %d ; longest return seen directly: %d steps" % (len(above), longest_ret))
    sys.stdout.flush()
