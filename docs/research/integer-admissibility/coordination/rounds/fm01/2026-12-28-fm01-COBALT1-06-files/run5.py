# FM01 COBALT1/06 run 5. Square-root tower: the two ends separately. For the least point z0 of each orbit
# through a strip point of height <= 2^16 that does not close below 2^60:
#   past   = sum of log(1 + 1/(M s)) over the odd points strictly before z0 (backward to height 2^60)
#   future = the same over the odd points from z0 on (forward to height 2^60)
# and the ceiling of GROVE1/05 Theorem H, (1/8) log N, N the number of points used.
import math
r2 = math.sqrt(2.0); M = 1 + r2; H0 = 2.0 ** 16; HMAX = 2.0 ** 60
def fwd(a, b): return (b, a // 2) if a % 2 == 0 else (a + b, (a + 1) // 2 + b)
def bwd(a, b): return (2 * b, a) if (2 * a + 1) ** 2 > 8 * b * b else (2 * a - 2 * b + 1, 2 * b - a - 1)
def instrip(a, b): return (a + 1) ** 2 >= 2 * b * b and 2 * a * a <= (2 * b + 1) ** 2
pts = []
for b in range(0, int(H0 / r2 / 2) + 3):
    c = int(b * r2)
    for a in range(max(0, c - 2), c + 3):
        if (a, b) != (0, 0) and instrip(a, b) and a + b * r2 <= H0: pts.append((a, b))
seen = set(); res = []
for z0 in pts:
    if z0 in seen: continue
    orb = [z0]; z = z0; cyc = False
    while True:
        z = fwd(*z)
        if z == z0: cyc = True; break
        orb.append(z)
        if z[0] + z[1] * r2 > HMAX: break
    back = []
    if not cyc:
        z = z0
        while True:
            z = bwd(*z); back.append(z)
            if z[0] + z[1] * r2 > HMAX: break
    allp = back[::-1] + orb
    seen.update(p for p in allp if p[0] + p[1] * r2 <= H0)
    if cyc: continue
    hs = [p[0] + p[1] * r2 for p in allp]; i0 = min(range(len(allp)), key=lambda i: hs[i])
    past = sum(math.log1p(1 / (M * hs[i])) for i in range(i0) if allp[i][0] & 1)
    fut = sum(math.log1p(1 / (M * hs[i])) for i in range(i0, len(allp)) if allp[i][0] & 1)
    res.append((past + fut, past, fut, allp[i0], hs[i0], len(allp)))
res.sort(reverse=True)
print("open orbits: %d" % len(res))
print("largest total: " + "; ".join("%s at %.2f: past %.5f, future %.5f, ceiling %.3f" % (r[3], r[4], r[1], r[2], math.log(r[5]) / 8) for r in res[:6]))
print("largest past part: " + "; ".join("%s: %.5f" % (r[3], r[1]) for r in sorted(res, key=lambda r: -r[1])[:5]))
print("largest future part: " + "; ".join("%s: %.5f" % (r[3], r[2]) for r in sorted(res, key=lambda r: -r[2])[:5]))
print("largest of (total) x (least height): " + "; ".join("%s: %.3f" % (r[3], r[0] * r[4]) for r in sorted(res, key=lambda r: -r[0] * r[4])[:5]))
import statistics
for lo in (4, 8, 12):
    sel = [r[0] * r[4] for r in res if 2 ** lo <= r[4] < 2 ** (lo + 4)]
    if sel: print("least height in [2^%d, 2^%d): %d orbits; total x least height: mean %.3f, largest %.3f" % (lo, lo + 4, len(sel), statistics.mean(sel), max(sel)))
