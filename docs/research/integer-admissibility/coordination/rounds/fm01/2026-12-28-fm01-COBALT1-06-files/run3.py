# FM01 COBALT1/06 run 3. Square-root tower: every orbit through a strip point of height at most 2^16,
# followed in both directions until its height passes 2^60 (or it closes). Exact integers for the map.
# Per orbit: visits to each band [2^j, 2^(j+1)), and the sum of 1/s over its odd points.
import math, sys
r2 = math.sqrt(2.0); H0 = 2.0 ** 16; HMAX = 2.0 ** 60
def fwd(a, b): return (b, a // 2) if a % 2 == 0 else (a + b, (a + 1) // 2 + b)
def bwd(a, b): return (2 * b, a) if (2 * a + 1) ** 2 > 8 * b * b else (2 * a - 2 * b + 1, 2 * b - a - 1)
def instrip(a, b): return (a + 1) ** 2 >= 2 * b * b and 2 * a * a <= (2 * b + 1) ** 2
pts = []
for b in range(0, int(H0 / r2 / 2) + 3):
    c = int(b * r2)
    for a in range(max(0, c - 2), c + 3):
        if (a, b) != (0, 0) and instrip(a, b) and a + b * r2 <= H0: pts.append((a, b))
seen = set(); orbits = []
for z0 in pts:
    if z0 in seen: continue
    bands = [0] * 17; hs = 0.0; low = []; cyc = False; smin = None; nodd = 0
    def visit(z):
        global hs, smin, nodd
        s = z[0] + z[1] * r2
        if s <= H0: low.append(z); bands[min(16, int(math.log2(s)))] += 1
        if z[0] & 1: hs += 1.0 / s; nodd += 1
        if smin is None or s < smin[0]: smin = (s, z)
        return s
    visit(z0); z = z0
    while True:
        z = fwd(*z)
        if z == z0: cyc = True; break
        if visit(z) > HMAX: break
    if not cyc:
        z = z0
        while True:
            z = bwd(*z)
            if visit(z) > HMAX: break
    seen.update(low); orbits.append((cyc, bands, hs, smin, len(low), nodd))
inf = [o for o in orbits if not o[0]]
print("strip points of height <= 2^16: %d; orbits through them: %d cycles, %d not closed below 2^60" % (len(pts), len(orbits) - len(inf), len(inf)))
print("band j | strip points | orbits visiting | mean visits | largest by one orbit")
for j in range(1, 16):
    pop = sum(o[1][j] for o in orbits); vis = [o[1][j] for o in inf if o[1][j]]
    if vis: print("  %2d | %6d | %6d | %.3f | %d" % (j, pop, len(vis), sum(vis) / len(vis), max(vis)))
hs = sorted((o[2] for o in inf), reverse=True)
print("sum of 1/s over the odd points of an open orbit: largest five %s; median %.4f" % (", ".join("%.4f" % x for x in hs[:5]), hs[len(hs) // 2]))
top = sorted(inf, key=lambda o: -o[2])[:5]
for o in top: print("  sum %.4f: least point %s at height %.3f, %d points below 2^16, %d odd points in all" % (o[2], o[3][1], o[3][0], o[4], o[5]))
lowc = sorted(inf, key=lambda o: -o[4])[:5]
print("most points below 2^16 on one open orbit: %s" % ", ".join("%d (least %s)" % (o[4], o[3][1]) for o in lowc))
# least points by dyadic range
import collections
cnt = collections.Counter(min(16, int(math.log2(o[3][0]))) for o in inf)
print("open orbits by the band of their least point: %s" % ", ".join("%d:%d" % (j, cnt[j]) for j in sorted(cnt)))
