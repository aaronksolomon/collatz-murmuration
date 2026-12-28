"""Item 14: the critical system T_eps on Z[tau], tau=(1+sqrt(-7))/2, from GCR1/01 s.5 and COBALT1/02 s.2.
z = a + b tau, N(z) = a^2 + ab + 2b^2, parity = a mod 2, tau^2 = tau - 2.
T(z) = z/tau = (a/2 + b, -a/2) on even a; (eps*mu*z + 1)/tau = (h - eps(a+b), -h - eps b), h = (1 - eps a)/2, on odd a.
CHALK1, VR01 wave 2.
  census EPS R CAP   every start with 0 < N <= R; cycles, with the starts of norm <= 20000 and <= R reaching each
  survive EPS        GCR3/01 s.4 replay at the cut H = 2^16, n = 2^17
"""
import sys
from math import comb
from fractions import Fraction


def N(a, b):
    return a * a + a * b + 2 * b * b


def stepper(eps):
    def T(a, b):
        if a & 1:
            h = (1 - eps * a) >> 1
            return h - eps * (a + b), -h - eps * b
        q = a >> 1
        return q + b, -q
    return T


def disk(R):
    out = []
    bmax = int((4 * R / 7) ** 0.5) + 2
    for b in range(-bmax, bmax + 1):
        amax = int((4 * R) ** 0.5) + 2
        for a in range(-amax, amax + 1):
            n = N(a, b)
            if 0 < n <= R: out.append((n, a, b))
    out.sort()
    return out


LIM, LMAX = 1 << 13, 1 << 24          # landmarks: points of norm <= 2^24 (they have |a|, |b| < 2^13)
# Completeness. A walk stops as open only when it has gone CAP steps past its last landmark, so every landmark is
# followed for at least CAP steps by some walk. A cycle of length <= CAP through a landmark is therefore closed by the
# first walk that meets it: that walk either revisits the landmark or meets the memo of the cycle. Hence every cycle
# of least norm <= R and length <= CAP is listed.


def census(eps, R, cap):
    T = stepper(eps)
    memo, cycles, opens = {}, {}, []
    for n0, a0, b0 in disk(R):
        z = (a0, b0)
        if z in memo: continue
        local, a, b, t, fate, last = {z: 0}, a0, b0, 0, None, 0
        while True:
            a, b = T(a, b); t += 1
            if -LIM < a < LIM and -LIM < b < LIM and N(a, b) <= LMAX:
                y = (a, b)
                if y in memo: fate = memo[y]; break
                if y in local:
                    # y is on the cycle: go round it once
                    lam, odd, best, top, pts = 0, 0, None, 0, []
                    c, d = a, b
                    while True:
                        n = N(c, d)
                        if best is None or (n, c, d) < best: best = (n, c, d)
                        top = max(top, n.bit_length())
                        odd += c & 1
                        if -LIM < c < LIM and -LIM < d < LIM and n <= LMAX: pts.append((c, d))
                        c, d = T(c, d); lam += 1
                        if (c, d) == y: break
                    cid = (best[1], best[2])
                    cycles[cid] = dict(length=lam, odd=odd, least=best, top_bits=top, box=0, all=0)
                    for p in pts: memo[p] = ("cyc", cid)
                    fate = ("cyc", cid); break
                local[y] = t; last = t
            if t >= cap + last:
                fate = ("open", len(opens)); opens.append(dict(start=z, bits=max(a.bit_length(), b.bit_length()), box=0, all=0)); break
        for p in local: memo.setdefault(p, fate)
    # tally every start
    for n0, a0, b0 in disk(R):
        kind, key = memo[(a0, b0)]
        rec = cycles[key] if kind == "cyc" else opens[key]
        rec["all"] += 1
        if n0 <= 20000: rec["box"] += 1
    return cycles, opens, memo


def _unused_verify_open(eps, opens, memo, cap):
    """Completeness: re-walk without the memo every landmark of norm <= 1e5 that was filed under an open walk."""
    T = stepper(eps); bad = []
    pts = [p for p, f in memo.items() if f[0] == "open" and N(*p) <= 100000]
    for a, b in pts:
        z = (a, b); seen = {z}
        for t in range(cap):
            a, b = T(a, b)
            if -LIM < a < LIM and -LIM < b < LIM and N(a, b) <= LMAX:
                if (a, b) in seen: bad.append(z); break
                seen.add((a, b))
    return len(pts), bad


def survive(eps, H=1 << 16, n=1 << 17):
    T = stepper(eps)
    src = [(a, b) for _, a, b in disk(H) if a & 1 and N(*T(a, b)) > H]
    death, ends = [], {}
    for x in src:
        a, b = T(*x); i = 0
        while i < n:
            a, b = T(a, b); i += 1
            if N(a, b) <= H: break
        else:
            ends[x] = (a, b); death.append(None); continue
        death.append(i)                  # y_i is the first state at or below the cut
    S = lambda m: sum(1 for d in death if d is None or d > m)
    F = lambda m: Fraction(comb(m, m // 2), 2 ** m)
    print(f"T{'+' if eps > 0 else '-'}: exits {len(src)}")
    print("  S(n), y_1..y_n above:", {m: S(m) for m in (16, 32)}, " exit counted as step one, S(n-1):", {m: S(m - 1) for m in (16, 32)})
    rs = [float(S(2 ** k) / (len(src) * F(2 ** k))) for k in range(4, 18)]
    rs1 = [float(S(2 ** k - 1) / (len(src) * F(2 ** k))) for k in range(4, 18)]
    print("  ratio S(n)/(exits F_n), n=2^4..2^17: min %.6f max %.6f; other reading: min %.6f max %.6f" % (min(rs), max(rs), min(rs1), max(rs1)))
    print("  ratios", " ".join("%.6f" % r for r in rs))
    # endpoints, components, cycles inside the window
    endpts = {}
    for x, e in ends.items(): endpts.setdefault(e, []).append(x)
    par = {x: x for x in ends}
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def join(x, y): par[find(x)] = find(y)
    for xs in endpts.values():
        for x in xs[1:]: join(x, xs[0])
    oncyc, cyc_pts = {}, {}
    for x in ends:
        a, b = T(*x); seen = {(a, b): 0}
        hit_cycle = None
        for i in range(1, n + 1):
            a, b = T(a, b)
            y = (a, b)
            if y in endpts and y != ends[x]: join(x, endpts[y][0])
            if hit_cycle is None:
                if y in seen:
                    hit_cycle = (i - seen[y], y)
                else:
                    seen[y] = i
        if hit_cycle:
            lam, y = hit_cycle; c, d = y; best = None
            for _ in range(lam):
                best = min(best or (N(c, d), c, d), (N(c, d), c, d)); c, d = T(c, d)
            oncyc[x] = (lam, best)
        del seen
    comps = len({find(x) for x in ends})
    print(f"  survivors at n={n}: {len(ends)} sources, {len(endpts)} distinct endpoints, {comps} connected groups")
    by = {}
    for x, (lam, best) in oncyc.items(): by.setdefault((best[1], best[2], best[0], lam), []).append(x)
    print(f"  survivors whose window contains a whole cycle (so the cycle lies above the cut): {len(oncyc)}")
    for k, v in sorted(by.items(), key=lambda kv: kv[0][2]): print(f"    cycle with least point {k[:2]}, norm {k[2]}, length {k[3]}: {len(v)} sources")


if __name__ == "__main__" and sys.argv[1] in ("census", "survive"):
    if sys.argv[1] == "census":
        eps, R, cap = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        cycles, opens, memo = census(eps, R, cap)
        print(f"T{'+' if eps > 0 else '-'}: starts 0 < N <= {R}: {len(disk(R))} (of norm <= 20000: {len(disk(20000))}); cap {cap} steps from each start")
        for cid, c in sorted(cycles.items(), key=lambda kv: kv[1]["least"]):
            print(f"  cycle length {c['length']} odd {c['odd']} least point {cid} norm {c['least'][0]} top {c['top_bits']} bits; "
                  f"starts reaching it: {c['box']} of norm <= 20000, {c['all']} of norm <= {R}", flush=True)
        print(f"  open after {cap} steps: {len(opens)} walks; starts leading into them: {sum(o['box'] for o in opens)} of norm <= 20000, {sum(o['all'] for o in opens)} of norm <= {R}")
    else:
        survive(int(sys.argv[2]))


def depth(eps, R, cap, box=20000):
    """Exact number of steps from each start of norm <= box to its first point on a cycle (census as above)."""
    T = stepper(eps)
    memo = {}                                     # landmark -> (fate, steps to the first cycle point)
    lam_of = {}
    for n0, a0, b0 in disk(R):
        z = (a0, b0)
        if z in memo: continue
        local, a, b, t, last, fate = {z: 0}, a0, b0, 0, 0, None
        while True:
            a, b = T(a, b); t += 1
            if -LIM < a < LIM and -LIM < b < LIM and N(a, b) <= LMAX:
                y = (a, b)
                if y in memo:
                    f, dy = memo[y]; fate = f
                    for p, tp in local.items(): memo[p] = (f, None if dy is None else t - tp + dy)
                    break
                if y in local:
                    lam = t - local[y]
                    c, d, best = a, b, None
                    for _ in range(lam):
                        best = min(best or (N(c, d), c, d), (N(c, d), c, d)); c, d = T(c, d)
                    cid = (best[1], best[2]); lam_of[cid] = lam
                    # entry index e: least i with s_i = s_(i+lam)
                    p1, p2, e = (a0, b0), (a0, b0), 0
                    for _ in range(lam): p2 = T(*p2)
                    while p1 != p2: p1, p2, e = T(*p1), T(*p2), e + 1
                    for p, tp in local.items(): memo[p] = (("cyc", cid), max(0, e - tp))
                    c, d = a, b
                    for _ in range(lam):
                        if -LIM < c < LIM and -LIM < d < LIM and N(c, d) <= LMAX: memo[(c, d)] = (("cyc", cid), 0)
                        c, d = T(c, d)
                    fate = ("cyc", cid); break
                local[y] = t; last = t
            if t >= cap + last:
                for p in local: memo[p] = (("open", z), None)
                break
    hist = {}
    for n0, a0, b0 in disk(box):
        f, d = memo[(a0, b0)]
        key = f[1] if f[0] == "cyc" else "open"
        hist.setdefault(key, []).append(d)
    print(f"T{'+' if eps > 0 else '-'}: starts of norm <= {box}; steps to the first cycle point (entry), by cycle")
    tot = {"le1e6": 0, "1e6-5e6": 0, "gt5e6": 0}
    for key, ds in sorted(hist.items(), key=lambda kv: str(kv[0])):
        if key == "open": print(f"  open: {len(ds)}"); continue
        lam = lam_of.get(key)
        closes = [d + lam for d in ds] if lam else []
        a1 = sum(1 for x in closes if x <= 10**6); a5 = sum(1 for x in closes if 10**6 < x <= 5 * 10**6); a9 = sum(1 for x in closes if x > 5 * 10**6)
        tot["le1e6"] += a1; tot["1e6-5e6"] += a5; tot["gt5e6"] += a9
        print(f"  cycle {key} length {lam}: {len(ds)} starts; entry steps max {max(ds)}; entry+period <= 1e6: {a1}, in (1e6, 5e6]: {a5}, > 5e6: {a9}")
    print("  totals, entry + one period:", tot, flush=True)


if __name__ == "__main__" and sys.argv[1] == "depth":
    depth(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))


def direct(eps, picks, cyc_starts, cap):
    """Independent check: walk each start with no memo until it lands on a point of a known cycle."""
    T = stepper(eps); pts = {}
    for c in cyc_starts:
        a, b = c; lam = 0
        while True:
            pts[(a, b)] = c; a, b = T(a, b); lam += 1
            if (a, b) == c: break
    for z in picks:
        a, b = z; t = 0
        while (a, b) not in pts and t < cap: a, b = T(a, b); t += 1
        print(f"  start {z} norm {N(*z)}: " + (f"on cycle {pts[(a, b)]} after {t} steps" if (a, b) in pts else f"not on a known cycle after {cap} steps"), flush=True)


def long_entries(eps, R, cap, box, thr):
    """Starts of norm <= box whose entry exceeds thr, by the merged census (same code path as depth)."""
    import io, contextlib
    global disk_box
    out = []
    T = stepper(eps); memo = {}
    for n0, a0, b0 in disk(R):
        z = (a0, b0)
        if z in memo: continue
        local, a, b, t, last = {z: 0}, a0, b0, 0, 0
        while True:
            a, b = T(a, b); t += 1
            if -LIM < a < LIM and -LIM < b < LIM and N(a, b) <= LMAX:
                y = (a, b)
                if y in memo:
                    dy = memo[y]
                    for p, tp in local.items(): memo[p] = None if dy is None else t - tp + dy
                    break
                if y in local:
                    lam = t - local[y]; p1, p2, e = z, z, 0
                    for _ in range(lam): p2 = T(*p2)
                    while p1 != p2: p1, p2, e = T(*p1), T(*p2), e + 1
                    for p, tp in local.items(): memo[p] = max(0, e - tp)
                    c, d = a, b
                    for _ in range(lam):
                        if -LIM < c < LIM and -LIM < d < LIM and N(c, d) <= LMAX: memo[(c, d)] = 0
                        c, d = T(c, d)
                    break
                local[y] = t; last = t
            if t >= cap + last:
                for p in local: memo[p] = None
                break
    return sorted(((memo[(a, b)], (a, b)) for n0, a, b in disk(box) if memo[(a, b)] is not None and memo[(a, b)] > thr), reverse=True)


if __name__ == "__main__" and sys.argv[1] == "direct":
    import random
    eps = int(sys.argv[2])
    cyc = [(-1, 0), (5, 0), (1, 12), (21, 0), (21, 8), (-11, -24), (-127, -22), (29, -144), (133, 224), (-395, 192), (-7, -286), (-151, -262)] if eps > 0 else \
          [(-1, 0), (11, -26), (7, 24), (-17, 32), (65, -22), (135, -32), (43, 102), (-109, -66), (-117, -114), (247, 0), (229, 40), (379, -188)]
    le = long_entries(eps, 100000, 5000000, 20000, 10**6)
    print(f"T{'+' if eps > 0 else '-'}: {len(le)} starts of norm <= 20000 with entry > 1e6 by the census; longest five and a random five of the rest, walked directly:")
    rng = random.Random(7)
    rest = [z for _, z in le[5:]]
    picks = [z for _, z in le[:5]] + rng.sample(rest, min(5, len(rest)))
    for d, z in le[:5]: print(f"  census: {z} entry {d}")
    direct(eps, picks, cyc, 6000000)
    box = [(a, b) for _, a, b in disk(20000)]
    print("  and 300 random starts of norm <= 20000:");
    import collections
    T = stepper(eps); pts = {}
    for c in cyc:
        a, b = c
        while True:
            pts[(a, b)] = c; a, b = T(a, b)
            if (a, b) == c: break
    cnt = collections.Counter()
    for z in rng.sample(box, 300):
        a, b = z; t = 0
        while (a, b) not in pts and t < 6000000: a, b = T(a, b); t += 1
        cnt["on a known cycle within 1e6" if t <= 10**6 and (a, b) in pts else ("within 6e6" if (a, b) in pts else "not within 6e6")] += 1
    print("  ", dict(cnt), flush=True)
